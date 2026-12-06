# Devirtualized pseudocode — chain bdll_1803cd5b8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803cd5b8` |
| seed | `0x4904f6773943fd7` |
| insns_emulated | `948` |
| expected_insns | `856` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 846 |
| raw mem_writes | 1079 |
| stmts after lifting | 1925 |
| constant-only writes before fold | 1074 |
| constant-only writes after fold  | 1074 |
| byte-stores coalesced | 103 |
| stmts killed by DCE | 494 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.04 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0x75726c0b2eaa13a3
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v2886 - v2884)
    t2 = (v2846 - v2884)
    t3 = (v3259 - v2882)
    t4 = (v3252 + v3261)
    t5 = (v3277 + v3269)
    t6 = (v3323 + v3261)
    t7 = (v3330 - v3287)
    t8 = (v3346 + v3338)
    t9 = (v3358 + v3261)
   t10 = (v3365 - v3287)
   t11 = (v3287 + v2882)
   t12 = (v3381 + v3383)
   t13 = (v3373 - v3383)
   t14 = (v3414 + v3406)
   t15 = (v3652 - v3650)
   t16 = (v3683 + v3668)
   t17 = (v3702 ^ v3700)
   t18 = (v3704 * v3700)
   t19 = (v3715 >> 0x3c)
   t20 = (v3724 >> 0x20)
   t21 = (v3726 >> (zext<64>(extract<7:0>(v3717)) & 0x3f))
   t22 = (v3740 + v3692)
   t23 = (v3733 ^ v3711)
   t24 = (v3750 * v3700)
   t25 = (v3763 ^ v3761)
   t26 = (v3765 * v3761)
   t27 = (v3776 >> 0x3c)
   t28 = (v3785 >> 0x20)
   t29 = (v3787 >> (zext<64>(extract<7:0>(v3778)) & 0x3f))
   t30 = (v3794 ^ v3772)
   t31 = (v3810 ^ v3808)
   t32 = (v3812 * v3808)
   t33 = (v3823 >> 0x3c)
   t34 = (v3832 >> 0x20)
   t35 = (v3834 >> (zext<64>(extract<7:0>(v3825)) & 0x3f))
   t36 = (v3801 * v3761)
   t37 = (v3841 ^ v3819)
   t38 = (v3852 * v3808)
   t39 = (v3757 ^ v3848)
   t40 = (v3929 + v3911)
   t41 = (v3859 ^ v3848)
   t42 = (v3946 ^ v3939)
   t43 = concat(0x0, ((v3960 == 0) ? 0x1 : 0x0))
   t44 = (v3977 ^ v3975)
   t45 = (v3979 * v3975)
   t46 = (v3990 >> 0x3c)
   t47 = (v3999 >> 0x20)
   t48 = (v4001 >> (zext<64>(extract<7:0>(v3992)) & 0x3f))
   t49 = (v4008 ^ v3986)
   t50 = (v4015 * v3975)
   t51 = (v4022 ^ v3848)
   t52 = (v4033 ^ v4026)
   t53 = concat(0x0, ((v4047 == 0) ? 0x1 : 0x0))
   t54 = (v4042 | v3955)
   t55 = concat(0x0, ((v4074 == 1) ? 0x1 : 0x0))
   t56 = (v2882 ^ v4078)
   t57 = (v4080 * v4078)
   t58 = (v4091 >> 0x3c)
   t59 = (v4100 >> 0x20)
   t60 = (v4102 >> (zext<64>(extract<7:0>(v4093)) & 0x3f))
   t61 = (v4109 ^ v4087)
   t62 = (v4116 * v4078)
   t63 = (v4123 ^ v3848)
   t64 = concat(0x0, ((v4149 == 0) ? 0x1 : 0x0))
   t65 = concat(0x0, ((v4149 == 1) ? 0x1 : 0x0))
   t66 = zext<?>(v4170)
   t67 = (v3931 * v4178)
   t68 = (v4395 - v4378)
   t69 = (v4418 + v4378)
   t70 = (v4583 - v4590)
   t71 = (v4606 + v4598)
   t72 = (v4826 - v4620)
   t73 = (v5050 - v4620)
   t74 = (v5052 - v4849)
   t75 = (v5110 + v5060)
   t76 = (v5293 + v4620)
   t77 = (v5303 - v5295)
   t78 = (v5486 - v4620)
   t79 = (v5493 - v4849)
   t80 = (v5509 - v5313)
   t81 = (v5525 + v5517)
   t82 = (v5295 + v2792)
   t83 = (v5535 + v5313)
   t84 = (v5551 + v5543)
   t85 = (v5597 * v2833)
   t86 = (v5603 * v5605)
   t87 = zext<?>(v5611)
   t88 = (v5607 - v5612)
   t89 = (v5614 * v4171)
   t90 = (v5622 + v5612)
   t91 = (v5634 - v5626)
   t92 = -(v5626)
   t93 = (v5605 - v5626)
   t94 = (v5626 + v5682)
   t95 = (v5686 - v5682)
   t96 = (v5694 - v5682)
   t97 = (v5702 + v5728)
   t98 = (v5718 - v5728)
   t99 = (v5773 | v5599)
  t100 = (v5771 + v5599)
  t101 = (v5782 - v5775)
  t102 = (v5786 + v5612)
  t103 = zext<?>(v5798)
  t104 = (v5796 - v5799)
  t105 = (v5816 & v5818)
  t106 = (v5784 & v5818)
  t107 = (v5794 & v5818)
  t108 = (v5806 & v5818)
  t109 = (v5848 >> 0x23)
  t110 = (v5857 >> 0x23)
  t111 = zext<?>(v5866)
  t112 = zext<?>(v5869)
  t113 = concat(0x0, (((~(v5886) & ~(v5890)) == 1) ? 0x1 : 0x0))
  t114 = concat(0x0, (((~(v5903) & ~(v5907)) == 1) ? 0x1 : 0x0))
  t115 = (v5808 & v5818)
  t116 = zext<?>(v5926)
  t117 = zext<?>(v5935)
  t118 = zext<?>(v5980)
  t119 = zext<?>(v5989)
  t120 = (v5990 << 0x23)
  t121 = (v5998 | v5911)
  t122 = (v6012 | v3962)
  t123 = (v6021 | v6014)
  t124 = (v6023 | v6030)
  t125 = (v6067 - v6005)
  t126 = (v6077 * v6079)
  t127 = (v6085 - v6005)
  t128 = (v6087 - v6081)
  t129 = (v6005 + v6081)
  t130 = (v6069 - v6081)
  t131 = (v6107 + v6103)
  t132 = (v6115 - v6103)
  t133 = (v6162 * v6164)
  t134 = (v6170 * v6166)
  t135 = (v6172 + v5599)
  t136 = (v6184 * v6166)
  t137 = (v6192 * v6190)
  t138 = (v6194 + v3195)
  t139 = (v6216 * v6164)
  t140 = (v6200 + v6186)
  t141 = (v6176 + v6237)
  t142 = (v6208 + v6186)
  t143 = (v6249 - v6237)
  t144 = (v6186 - v6237)
  t145 = (v6265 + v6223)
  t146 = (v6241 + v6281)
  t147 = (v6273 - v6281)
  t148 = (v6324 * v6053)
  t149 = (v6330 + v6326)
  t150 = (v6332 * v2900)
  t151 = (v6357 - v6355)
  t152 = (v6355 + v6380)
  t153 = (v6403 - v6384)
  t154 = (v6417 - v6384)
  t155 = (v6384 + v6413)
  t156 = (v6419 - v6413)
  t157 = (v6413 + v6380)
  t158 = (v6427 + v6451)
  t159 = (v6443 + v6451)
  t160 = -(v6465)
  t161 = (v6709 + v3911)
  t162 = (v6717 * v6079)
  t163 = (v6688 + v6725)
  t164 = (v6699 - v6725)
  t165 = (v6745 + v6737)
  t166 = (v6747 + v5032)
  t167 = (v6817 * v6079)
  t168 = (v6823 * v6079)
  t169 = (v6829 + v6825)
  t170 = (v6825 - v6839)
  t171 = (v6851 + v6843)
  t172 = (v6873 + v6865)
  t173 = (v6865 - v6883)
  t174 = (v6895 + v6887)
  t175 = (v6917 + v6909)
  t176 = (v6909 - v6927)
  t177 = (v6939 + v6931)
  t178 = (v6819 + v6656)
  t179 = (v6953 + v6839)
  t180 = (v6969 + v6883)
  t181 = (v6985 + v6927)
  t182 = (v7009 + v7001)
  t183 = (v7011 + v5578)
  t184 = (v7175 * v7173)
  t185 = (v7181 >> 0x20)
  t186 = (v7190 >> 0x3c)
  t187 = (v7183 >> (zext<64>(extract<7:0>(v7192)) & 0x3f))
  t188 = (v7199 ^ v7177)
  t189 = (v7206 * v7173)
  t190 = (v7213 ^ v7171)
  t191 = (v7224 * v7217)
  t192 = (v7230 ^ v7226)
  t193 = (v7217 * v7247)
  t194 = (v7253 ^ v7249)
  t195 = (v7272 * v7169)
  t196 = extract<127:64>((zext<?>(v7272) * zext<?>(v7169)))
  t197 = extract<63:0>(bvudiv(concat(v7275, v7274), zext<?>(v7061)))
  t198 = extract<63:0>(bvurem(concat(v7275, v7274), zext<?>(v7061)))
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
  t283 = extract<63:56>(v2805)
  t284 = extract<55:48>(v2805)
  t285 = extract<47:40>(v2805)
  t286 = extract<39:32>(v2805)
  t287 = extract<31:24>(v2805)
  t288 = extract<23:16>(v2805)
  t289 = extract<15:8>(v2805)
  t290 = extract<63:56>(v2820)
  t291 = extract<55:48>(v2820)
  t292 = extract<47:40>(v2820)
  t293 = extract<39:32>(v2820)
  t294 = extract<31:24>(v2820)
  t295 = extract<23:16>(v2820)
  t296 = extract<15:8>(v2820)
  t297 = extract<63:56>(v2833)
  t298 = extract<55:48>(v2833)
  t299 = extract<47:40>(v2833)
  t300 = extract<39:32>(v2833)
  t301 = extract<31:24>(v2833)
  t302 = extract<23:16>(v2833)
  t303 = extract<15:8>(v2833)
  t304 = extract<63:56>(v2848)
  t305 = extract<55:48>(v2848)
  t306 = extract<47:40>(v2848)
  t307 = extract<39:32>(v2848)
  t308 = extract<31:24>(v2848)
  t309 = extract<23:16>(v2848)
  t310 = extract<15:8>(v2848)
  t311 = extract<63:56>(v2913)
  t312 = extract<55:48>(v2913)
  t313 = extract<47:40>(v2913)
  t314 = extract<39:32>(v2913)
  t315 = extract<31:24>(v2913)
  t316 = extract<23:16>(v2913)
  t317 = extract<15:8>(v2913)
  t318 = extract<63:56>(v2939)
  t319 = extract<55:48>(v2939)
  t320 = extract<47:40>(v2939)
  t321 = extract<39:32>(v2939)
  t322 = extract<31:24>(v2939)
  t323 = extract<23:16>(v2939)
  t324 = extract<15:8>(v2939)
  t325 = extract<63:56>(v2952)
  t326 = extract<55:48>(v2952)
  t327 = extract<47:40>(v2952)
  t328 = extract<39:32>(v2952)
  t329 = extract<31:24>(v2952)
  t330 = extract<23:16>(v2952)
  t331 = extract<15:8>(v2952)
  t332 = extract<63:56>(v2967)
  t333 = extract<55:48>(v2967)
  t334 = extract<47:40>(v2967)
  t335 = extract<39:32>(v2967)
  t336 = extract<31:24>(v2967)
  t337 = extract<23:16>(v2967)
  t338 = extract<15:8>(v2967)
  t339 = extract<63:56>(v3664)
  t340 = extract<55:48>(v3664)
  t341 = extract<47:40>(v3664)
  t342 = extract<39:32>(v3664)
  t343 = extract<31:24>(v3664)
  t344 = extract<23:16>(v3664)
  t345 = extract<15:8>(v3664)
  t346 = extract<63:56>(v3896)
  t347 = extract<55:48>(v3896)
  t348 = extract<47:40>(v3896)
  t349 = extract<39:32>(v3896)
  t350 = extract<31:24>(v3896)
  t351 = extract<23:16>(v3896)
  t352 = extract<15:8>(v3896)
  t353 = extract<63:56>(v3911)
  t354 = extract<55:48>(v3911)
  t355 = extract<47:40>(v3911)
  t356 = extract<39:32>(v3911)
  t357 = extract<31:24>(v3911)
  t358 = extract<23:16>(v3911)
  t359 = extract<15:8>(v3911)
  t360 = (v4127 - v4134)
  t361 = (extract<31:0>(v4168) & extract<31:0>(v4076))
  t362 = extract<63:56>(v4171)
  t363 = extract<55:48>(v4171)
  t364 = extract<47:40>(v4171)
  t365 = extract<39:32>(v4171)
  t366 = extract<31:24>(v4170)
  t367 = extract<23:16>(v4170)
  t368 = extract<15:8>(v4170)
  t369 = extract<63:56>(v5578)
  t370 = extract<55:48>(v5578)
  t371 = extract<47:40>(v5578)
  t372 = extract<39:32>(v5578)
  t373 = extract<31:24>(v5578)
  t374 = extract<23:16>(v5578)
  t375 = extract<15:8>(v5578)
  t376 = extract<31:0>((0x1 + v5599))
  t377 = extract<63:56>(v5752)
  t378 = extract<55:48>(v5752)
  t379 = extract<47:40>(v5752)
  t380 = extract<39:32>(v5752)
  t381 = extract<31:24>(v5752)
  t382 = extract<23:16>(v5752)
  t383 = extract<15:8>(v5752)
  t384 = (extract<31:0>(v5786) & v5611)
  t385 = extract<31:0>(v5850)
  t386 = (v5866 | extract<31:0>(v5859))
  t387 = (v5820 - v5827)
  t388 = (v5834 - v5827)
  t389 = (v5841 - v5911)
  t390 = ((extract<31:0>(v5909) + v5869) + zext<?>(v5920))
  t391 = (extract<31:0>(v5850) + extract<31:0>(v5859))
  t392 = (v5841 - v5834)
  t393 = extract<63:56>(v5954)
  t394 = extract<55:48>(v5954)
  t395 = extract<47:40>(v5954)
  t396 = extract<39:32>(v5954)
  t397 = extract<31:24>(v5954)
  t398 = extract<23:16>(v5954)
  t399 = extract<15:8>(v5954)
  t400 = extract<63:56>(v5967)
  t401 = extract<55:48>(v5967)
  t402 = extract<47:40>(v5967)
  t403 = extract<39:32>(v5967)
  t404 = extract<31:24>(v5967)
  t405 = extract<23:16>(v5967)
  t406 = extract<15:8>(v5967)
  t407 = ((v5935 + extract<31:0>(v5892)) + zext<?>(v5946))
  t408 = (v5980 - v5926)
  t409 = extract<63:56>(v6143)
  t410 = extract<55:48>(v6143)
  t411 = extract<47:40>(v6143)
  t412 = extract<39:32>(v6143)
  t413 = extract<31:24>(v6143)
  t414 = extract<23:16>(v6143)
  t415 = extract<15:8>(v6143)
  t416 = extract<63:56>(v6305)
  t417 = extract<55:48>(v6305)
  t418 = extract<47:40>(v6305)
  t419 = extract<39:32>(v6305)
  t420 = extract<31:24>(v6305)
  t421 = extract<23:16>(v6305)
  t422 = extract<15:8>(v6305)
  t423 = extract<63:56>(v6340)
  t424 = extract<55:48>(v6340)
  t425 = extract<47:40>(v6340)
  t426 = extract<39:32>(v6340)
  t427 = extract<31:24>(v6340)
  t428 = extract<23:16>(v6340)
  t429 = extract<15:8>(v6340)
  t430 = extract<63:56>(v6485)
  t431 = extract<55:48>(v6485)
  t432 = extract<47:40>(v6485)
  t433 = extract<39:32>(v6485)
  t434 = extract<31:24>(v6485)
  t435 = extract<23:16>(v6485)
  t436 = extract<15:8>(v6485)
  t437 = extract<63:56>(v6767)
  t438 = extract<55:48>(v6767)
  t439 = extract<47:40>(v6767)
  t440 = extract<39:32>(v6767)
  t441 = extract<31:24>(v6767)
  t442 = extract<23:16>(v6767)
  t443 = extract<15:8>(v6767)
  t444 = extract<63:56>(v7097)
  t445 = extract<55:48>(v7097)
  t446 = extract<47:40>(v7097)
  t447 = extract<39:32>(v7097)
  t448 = extract<31:24>(v7097)
  t449 = extract<23:16>(v7097)
  t450 = extract<15:8>(v7097)
  t451 = extract<63:56>(v7055)
  t452 = extract<55:48>(v7055)
  t453 = extract<47:40>(v7055)
  t454 = extract<39:32>(v7055)
  t455 = extract<31:24>(v7055)
  t456 = extract<23:16>(v7055)
  t457 = extract<15:8>(v7055)
  t458 = extract<63:56>(v7089)
  t459 = extract<55:48>(v7089)
  t460 = extract<47:40>(v7089)
  t461 = extract<39:32>(v7089)
  t462 = extract<31:24>(v7089)
  t463 = extract<23:16>(v7089)
  t464 = extract<15:8>(v7089)
  t465 = (v7083 & v7232)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1812479d0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18144f510: mov rbp, rsp
    rbp = v2770;

    // 0x18144f51a: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18144f522: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x18144f52b: mov r11, qword ptr [r12 + 0x50]
    r11 = v2234;

    // 0x18144f530: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x18144f53c: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x18144f548: mov rdx, qword ptr [r12 + 0xa0]
    rdx = v2055;

    // 0x18144f550: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x18144f55c: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x18144f578: mov r14, qword ptr [r12 + 0xf0]
    r14 = v2247;

    // 0x18144f584: mov rsi, r14
    rsi = v2882;

    // 0x18144f587: sub rsi, r15
    rsi = t1;

    // 0x18144f58a: imul rsi, r10
    rsi = v2888;

    // 0x18144f58e: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x18144f59d: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x18144f5b8: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x18144f5c7: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x18144f5d6: mov r13, qword ptr [r12 + 0x170]
    r13 = v2411;

    // 0x18144f5de: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x18144f611: add rdi, rsi
    rdi = v3023;

    // 0x18144f631: imul rdi, r10
    rdi = v3031;

    // 0x18144f65a: sub rdx, r15
    rdx = t2;

    // 0x18144f65d: imul rdx, r10
    rdx = v3111;

    // 0x18144f665: mov r8, r11
    r8 = v2818;

    // 0x18144f66f: mov rsi, r11
    rsi = v2818;

    // 0x18144f6ac: mov rcx, r11
    rcx = v3195;

    // 0x18144f6b6: imul rdx, r10
    rdx = v3176;

    // 0x18144f6dd: mov rdi, r8
    rdi = v3134;

    // 0x18144f6e0: sub rdi, r14
    rdi = t3;

    // 0x18144f6e3: add rbx, rdi
    rbx = t4;

    // 0x18144f6f0: add r8, rbx
    r8 = t5;

    // 0x18144f6f3: imul r8, rax
    r8 = v3279;

    // 0x18144f71c: add rdx, rdi
    rdx = t6;

    // 0x18144f71f: sub rdx, r8
    rdx = t7;

    // 0x18144f72c: add rbx, rdx
    rbx = t8;

    // 0x18144f73c: add r15, rdi
    r15 = t9;

    // 0x18144f73f: sub r15, r8
    r15 = t10;

    // 0x18144f742: lea rdx, [r8 + r14]
    rdx = t11;

    // 0x18144f746: imul rbx, r11
    rbx = v3348;

    // 0x18144f74e: add rdx, rbx
    rdx = t12;

    // 0x18144f751: sub r15, rbx
    r15 = t13;

    // 0x18144f75e: add rdi, r15
    rdi = t14;

    // 0x18144f787: add r8, rbx
    r8 = v3426;

    // 0x18144f797: mov r15, qword ptr [rbp - 8]
    r15 = v3237;

    // 0x18144f79b: mov r8, r15
    r8 = v3470;

    // 0x18144f7b7: mov r12, r8
    r12 = v3474;

    // 0x18144f7be: add rbx, r8
    rbx = v3462;

    // 0x18144f7d4: add r12, r8
    r12 = v3518;

    // 0x18144f7d7: imul rbx, r10
    rbx = v3508;

    // 0x18144f7db: add rbx, r12
    rbx = v3545;

    // 0x18144f7de: imul rdi, r10
    rdi = v3416;

    // 0x18144f813: imul rdi, r15
    rdi = v3591;

    // 0x18144f827: imul rsi, r11
    rsi = v3630;

    // 0x18144f832: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2967;

    // 0x18144f836: sub rdx, rax
    rdx = t15;

    // 0x18144f839: mov rax, r10
    rax = v2880;

    // 0x18144f83c: imul rax, rdx
    rax = v3654;

    // 0x18144f840: mov rdi, rdx
    rdi = v3654;

    // 0x18144f854: mov r11, r9
    r11 = v2861;

    // 0x18144f857: add rdx, rdi
    rdx = t16;

    // 0x18144f864: mov r8, r14
    r8 = v2882;

    // 0x18144f867: xor r8, rdi
    r8 = t17;

    // 0x18144f86a: imul r8, rdi
    r8 = t18;

    // 0x18144f86e: mov rcx, r8
    rcx = v3711;

    // 0x18144f871: shr rcx, 0x3c
    rcx = t19;

    // 0x18144f875: mov r9, r8
    r9 = v3711;

    // 0x18144f878: shr r9, 0x20
    r9 = t20;

    // 0x18144f87c: shr r9, cl
    r9 = t21;

    // 0x18144f889: add rax, rdx
    rax = t22;

    // 0x18144f88c: xor r9, r8
    r9 = t23;

    // 0x18144f88f: imul r9, rdi
    r9 = t24;

    // 0x18144f89d: mov r8, r14
    r8 = v2882;

    // 0x18144f8a0: xor r8, rdi
    r8 = t25;

    // 0x18144f8a3: imul r8, rdi
    r8 = t26;

    // 0x18144f8a7: mov rcx, r8
    rcx = v3772;

    // 0x18144f8aa: shr rcx, 0x3c
    rcx = t27;

    // 0x18144f8ae: mov rdx, r8
    rdx = v3772;

    // 0x18144f8b1: shr rdx, 0x20
    rdx = t28;

    // 0x18144f8b5: shr rdx, cl
    rdx = t29;

    // 0x18144f8b8: xor rdx, r8
    rdx = t30;

    // 0x18144f8c5: mov rbx, r14
    rbx = v2882;

    // 0x18144f8c8: xor rbx, r8
    rbx = t31;

    // 0x18144f8cb: imul rbx, r8
    rbx = t32;

    // 0x18144f8cf: mov rcx, rbx
    rcx = v3819;

    // 0x18144f8d2: shr rcx, 0x3c
    rcx = t33;

    // 0x18144f8d6: mov r15, rbx
    r15 = v3819;

    // 0x18144f8d9: shr r15, 0x20
    r15 = t34;

    // 0x18144f8dd: shr r15, cl
    r15 = t35;

    // 0x18144f8e0: imul rdx, rdi
    rdx = t36;

    // 0x18144f8e4: xor r15, rbx
    r15 = t37;

    // 0x18144f8e7: imul r15, r8
    r15 = t38;

    // 0x18144f8fa: imul rsi, r10
    rsi = v3873;

    // 0x18144f8fe: imul rax, r10
    rax = v3742;

    // 0x18144f906: xor r9, rdx
    r9 = t39;

    // 0x18144f91a: add rdi, r9
    rdi = t40;

    // 0x18144f91d: xor r15, rdx
    r15 = t41;

    // 0x18144f92c: xor rbx, r15
    rbx = t42;

    // 0x18144f92f: setne al
    rax = t43;

    // 0x18144f943: mov r12, r14
    r12 = v2882;

    // 0x18144f946: xor r12, r15
    r12 = t44;

    // 0x18144f949: imul r12, r15
    r12 = t45;

    // 0x18144f94d: mov rcx, r12
    rcx = v3986;

    // 0x18144f950: shr rcx, 0x3c
    rcx = t46;

    // 0x18144f954: mov r13, r12
    r13 = v3986;

    // 0x18144f957: shr r13, 0x20
    r13 = t47;

    // 0x18144f95b: shr r13, cl
    r13 = t48;

    // 0x18144f95e: xor r13, r12
    r13 = t49;

    // 0x18144f961: imul r13, r15
    r13 = t50;

    // 0x18144f965: xor r13, rdx
    r13 = t51;

    // 0x18144f974: xor rcx, r13
    rcx = t52;

    // 0x18144f977: setne al
    rax = t53;

    // 0x18144f984: or rcx, rbx
    rcx = t54;

    // 0x18144f987: sete r13b
    r13 = t55;

    // 0x18144f995: xor r14, rbx
    r14 = t56;

    // 0x18144f998: imul r14, rbx
    r14 = t57;

    // 0x18144f99c: mov rcx, r14
    rcx = v4087;

    // 0x18144f99f: shr rcx, 0x3c
    rcx = t58;

    // 0x18144f9a3: mov r15, r14
    r15 = v4087;

    // 0x18144f9a6: shr r15, 0x20
    r15 = t59;

    // 0x18144f9aa: shr r15, cl
    r15 = t60;

    // 0x18144f9ad: xor r15, r14
    r15 = t61;

    // 0x18144f9b0: imul r15, rbx
    r15 = t62;

    // 0x18144f9b4: xor r15, rdx
    r15 = t63;

    // 0x18144f9ca: setne cl
    rcx = t64;

    // 0x18144f9d9: sete al
    rax = t65;

    // 0x18144f9dc: and eax, r13d
    rax = t66;

    // 0x18144f9df: mov r10, rax
    r10 = v4171;

    // 0x18144f9f0: mov rax, r9
    rax = v4151;

    // 0x18144f9f3: xor rax, rsi
    rax = v4191;

    // 0x18144f9fa: mov rcx, rax
    rcx = v4202;

    // 0x18144fa01: mov rdx, rax
    rdx = v4202;

    // 0x18144fa18: mov r15, r9
    r15 = v4151;

    // 0x18144fa1b: mov r14, r9
    r14 = v4151;

    // 0x18144fa1e: xor r15, r8
    r15 = v4238;

    // 0x18144fa25: mov rcx, r15
    rcx = v4251;

    // 0x18144fa2c: mov rax, r15
    rax = v4251;

    // 0x18144fa4e: mov r8, r9
    r8 = v4151;

    // 0x18144fa51: xor r8, rsi
    r8 = v4302;

    // 0x18144fa58: mov rcx, r8
    rcx = v4313;

    // 0x18144fa5f: mov r15, r8
    r15 = v4313;

    // 0x18144fa8d: imul rdi, r10
    rdi = t67;

    // 0x18144fa91: mov r9, qword ptr [rbp - 8]
    r9 = v3237;

    // 0x18144fa98: mov r10, r11
    r10 = v3690;

    // 0x18144faa8: sub rdx, rdi
    rdx = t68;

    // 0x18144fab3: imul rdx, r8
    rdx = v4397;

    // 0x18144fac8: mov r15, r14
    r15 = v4242;

    // 0x18144facb: xor r15, r8
    r15 = v4431;

    // 0x18144fad2: mov rcx, r15
    rcx = v4442;

    // 0x18144fad9: mov r12, r15
    r12 = v4442;

    // 0x18144fb0e: mov r9, r8
    r9 = v4512;

    // 0x18144fb1f: mov r8, r14
    r8 = v4242;

    // 0x18144fb22: xor r8, rsi
    r8 = v4532;

    // 0x18144fb29: mov rcx, r8
    rcx = v4543;

    // 0x18144fb30: mov r11, r8
    r11 = v4543;

    // 0x18144fb44: add rdx, rdi
    rdx = t69;

    // 0x18144fb47: sub r11, rdx
    r11 = t70;

    // 0x18144fb54: add r12, r11
    r12 = t71;

    // 0x18144fb5b: add r12, rdx
    r12 = v4590;

    // 0x18144fb68: mov rdx, r14
    rdx = v4242;

    // 0x18144fb6b: xor rdx, rax
    rdx = v4628;

    // 0x18144fb72: mov rcx, rdx
    rcx = v4639;

    // 0x18144fb79: mov rsi, rdx
    rsi = v4639;

    // 0x18144fb8d: mov r11, r14
    r11 = v4242;

    // 0x18144fb90: xor r11, rdi
    r11 = v4668;

    // 0x18144fb97: mov rcx, r11
    rcx = v4679;

    // 0x18144fb9e: mov r15, r11
    r15 = v4679;

    // 0x18144fbd0: mov rdi, r14
    rdi = v4242;

    // 0x18144fbd3: xor rdi, rdx
    rdi = v4746;

    // 0x18144fbda: mov rcx, rdi
    rcx = v4757;

    // 0x18144fbe1: mov r11, rdi
    r11 = v4757;

    // 0x18144fc05: mov r15, r10
    r15 = v4386;

    // 0x18144fc08: mov r9, qword ptr [rbp - 0x10]
    r9 = v3308;

    // 0x18144fc19: sub r13, r12
    r13 = t72;

    // 0x18144fc23: imul r13, rdx
    r13 = v4828;

    // 0x18144fc37: mov rdi, r14
    rdi = v4242;

    // 0x18144fc41: xor rdi, rdx
    rdi = v4862;

    // 0x18144fc48: mov rcx, rdi
    rcx = v4884;

    // 0x18144fc4f: mov r11, rdi
    r11 = v4884;

    // 0x18144fc78: mov r8, rdx
    r8 = v4955;

    // 0x18144fc85: mov rdi, r14
    rdi = v4242;

    // 0x18144fc88: xor rdi, rdx
    rdi = v4959;

    // 0x18144fc8f: mov rcx, rdi
    rcx = v4970;

    // 0x18144fc96: mov r9, rdi
    r9 = v4970;

    // 0x18144fca6: mov r10, r8
    r10 = v5001;

    // 0x18144fcbe: mov rdx, r9
    rdx = v5032;

    // 0x18144fcc1: sub rdx, r12
    rdx = t73;

    // 0x18144fcc4: sub rdx, r13
    rdx = t74;

    // 0x18144fcd1: mov r8, qword ptr [rbp - 0x50]
    r8 = v2965;

    // 0x18144fcd5: mov r11, r8
    r11 = v5070;

    // 0x18144fcd8: xor r11, rsi
    r11 = v5068;

    // 0x18144fcdf: mov rcx, r11
    rcx = v5081;

    // 0x18144fce6: mov rax, r11
    rax = v5081;

    // 0x18144fcfa: add rbx, rdx
    rbx = t75;

    // 0x18144fd0e: mov rsi, r8
    rsi = v5070;

    // 0x18144fd11: xor rsi, rdx
    rsi = v5131;

    // 0x18144fd18: mov rcx, rsi
    rcx = v5142;

    // 0x18144fd1f: mov r11, rsi
    r11 = v5142;

    // 0x18144fd3d: mov rsi, r8
    rsi = v5070;

    // 0x18144fd40: xor rsi, rdx
    rsi = v5189;

    // 0x18144fd47: mov rcx, rsi
    rcx = v5200;

    // 0x18144fd4e: mov r14, rsi
    r14 = v5200;

    // 0x18144fd80: mov rax, r15
    rax = v4815;

    // 0x18144fd83: mov r9, qword ptr [rbp - 0x28]
    r9 = v2880;

    // 0x18144fd91: lea rsi, [rbx + r13]
    rsi = v4849;

    // 0x18144fd95: add rsi, r12
    rsi = t76;

    // 0x18144fda2: sub rdi, rsi
    rdi = t77;

    // 0x18144fda5: imul rdi, rax
    rdi = v5305;

    // 0x18144fdba: mov r14, r8
    r14 = v5070;

    // 0x18144fdbd: xor r14, rdx
    r14 = v5326;

    // 0x18144fdc4: mov rcx, r14
    rcx = v5337;

    // 0x18144fdcb: mov r15, r14
    r15 = v5337;

    // 0x18144fdf3: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3664;

    // 0x18144fdf7: mov rcx, qword ptr [rcx + rax]
    rcx = v3092;

    // 0x18144fdff: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3896;

    // 0x18144fe15: mov r14, rax
    r14 = v5428;

    // 0x18144fe22: xor r8, r9
    r8 = v5437;

    // 0x18144fe29: mov rcx, r8
    rcx = v5446;

    // 0x18144fe30: mov r10, r8
    r10 = v5446;

    // 0x18144fe44: sub r10, r12
    r10 = t78;

    // 0x18144fe47: sub r10, r13
    r10 = t79;

    // 0x18144fe4a: sub r10, rbx
    r10 = v5501;

    // 0x18144fe4d: sub r10, rdi
    r10 = t80;

    // 0x18144fe5a: add rax, r10
    rax = t81;

    // 0x18144fe5d: add rsi, qword ptr [rbp - 0x78]
    rsi = t82;

    // 0x18144fe61: add rsi, rdi
    rsi = t83;

    // 0x18144fe6e: add rcx, rsi
    rcx = t84;

    // 0x18144fe71: mov r9, r14
    r9 = v5435;

    // 0x18144fe7c: add rcx, rax
    rcx = v5553;

    // 0x18144fe8d: imul r15, qword ptr [rbp - 0x70]
    r15 = t85;

    // 0x18144fe9c: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2805;

    // 0x18144fea0: imul rcx, rsi
    rcx = t86;

    // 0x18144fea4: lea eax, [r15 + 1]
    rax = t87;

    // 0x18144fea8: sub rcx, rax
    rcx = t88;

    // 0x18144feab: imul rcx, qword ptr [rbp - 0x60]
    rcx = t89;

    // 0x18144feb0: add rcx, rax
    rcx = t90;

    // 0x18144feb3: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2848;

    // 0x18144feb7: sub rdi, rcx
    rdi = t91;

    // 0x18144feba: mov r14, qword ptr [rbp - 8]
    r14 = v4836;

    // 0x18144fec2: mov r12, qword ptr [rbp - 0x10]
    r12 = v5001;

    // 0x18144fec6: or r12, qword ptr [rbp - 0x58]
    r12 = v4512;

    // 0x18144feca: mov r8, r12
    r8 = v5655;

    // 0x18144fecd: or r8, r14
    r8 = v5646;

    // 0x18144fed4: imul rdi, r8
    rdi = v5636;

    // 0x18144fed8: sub rdx, rcx
    rdx = t92;

    // 0x18144fedb: sub rsi, rcx
    rsi = t93;

    // 0x18144fede: add rcx, rdi
    rcx = t94;

    // 0x18144fee1: sub rdx, rdi
    rdx = t95;

    // 0x18144fee4: sub rsi, rdi
    rsi = t96;

    // 0x18144fee7: mov r11, qword ptr [rbp - 0x80]
    r11 = v5280;

    // 0x18144feeb: imul rdx, r11
    rdx = v5710;

    // 0x18144feef: add rcx, rdx
    rcx = t97;

    // 0x18144fef2: sub rsi, rdx
    rsi = t98;

    // 0x18144fef9: add rsi, rcx
    rsi = v5732;

    // 0x18144ff00: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2913;

    // 0x18144ff04: mov rdx, rcx
    rdx = v5771;

    // 0x18144ff07: or rdx, r15
    rdx = t99;

    // 0x18144ff0a: lea rbx, [rcx + r15]
    rbx = t100;

    // 0x18144ff0e: mov rdi, rbx
    rdi = v5782;

    // 0x18144ff11: sub rbx, rdx
    rbx = t101;

    // 0x18144ff14: mov r10, rbx
    r10 = v5786;

    // 0x18144ff17: lea rdx, [rbx + rax]
    rdx = t102;

    // 0x18144ff1b: and ebx, eax
    rbx = t103;

    // 0x18144ff1d: mov r8, rdx
    r8 = v5796;

    // 0x18144ff20: sub rdx, rbx
    rdx = t104;

    // 0x18144ff23: mov rbx, rcx
    rbx = v5771;

    // 0x18144ff30: and rbx, r13
    rbx = t105;

    // 0x18144ff33: and rdi, r13
    rdi = t106;

    // 0x18144ff36: and r10, r13
    r10 = t107;

    // 0x18144ff39: and r8, r13
    r8 = t108;

    // 0x18144ff3c: mov rax, rcx
    rax = v5771;

    // 0x18144ff3f: shr rax, 0x23
    rax = t109;

    // 0x18144ff43: mov r9, r15
    r9 = v5599;

    // 0x18144ff46: shr r9, 0x23
    r9 = t110;

    // 0x18144ff4a: mov ecx, eax
    rcx = t111;

    // 0x18144ff4c: or ecx, r9d
    rcx = t112;

    // 0x18144ff54: seta sil
    rsi = t113;

    // 0x18144ff5d: seta bl
    rbx = t114;

    // 0x18144ff60: and rdx, r13
    rdx = t115;

    // 0x18144ff66: adc ebx, ecx
    rbx = t116;

    // 0x18144ff68: add eax, r9d
    rax = t117;

    // 0x18144ff6e: mov r13, qword ptr [rbp - 0xb0]
    r13 = v2673;

    // 0x18144ff75: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5578;

    // 0x18144ff7d: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5752;

    // 0x18144ff85: adc eax, esi
    rax = t118;

    // 0x18144ff87: sub eax, ebx
    rax = t119;

    // 0x18144ff89: shl rax, 0x23
    rax = t120;

    // 0x18144ff8d: or rax, rdx
    rax = t121;

    // 0x18144ff90: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4049;

    // 0x18144ff97: or rcx, qword ptr [rbp - 0xa8]
    rcx = t122;

    // 0x18144ff9e: mov r9, qword ptr [rbp - 0x98]
    r9 = v4153;

    // 0x18144ffa5: or r9, rcx
    r9 = t123;

    // 0x18144ffab: or r9, r14
    r9 = t124;

    // 0x18144ffae: mov rbx, qword ptr [rbp - 0x30]
    rbx = v5435;

    // 0x18144ffb2: or r9, rbx
    r9 = v6037;

    // 0x18144ffb5: or r9, r12
    r9 = v6046;

    // 0x18144ffb8: or r12, r14
    r12 = v6030;

    // 0x18144ffbb: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v2820;

    // 0x18144ffc2: sub rdx, rax
    rdx = t125;

    // 0x18144ffc5: mov rcx, rdx
    rcx = v6069;

    // 0x18144ffc8: mov r8, qword ptr [rbp - 0x60]
    r8 = v4171;

    // 0x18144ffcc: imul rcx, r8
    rcx = t126;

    // 0x18144ffd0: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v2952;

    // 0x18144ffd7: sub rsi, rax
    rsi = t127;

    // 0x18144ffda: sub rsi, rcx
    rsi = t128;

    // 0x18144ffdd: imul rsi, r12
    rsi = v6095;

    // 0x18144ffe1: add rax, rcx
    rax = t129;

    // 0x18144ffe4: sub rdx, rcx
    rdx = t130;

    // 0x18144ffe7: add rax, rsi
    rax = t131;

    // 0x18144ffea: sub rdx, rsi
    rdx = t132;

    // 0x18144fff1: add rdx, rax
    rdx = v6123;

    // 0x18144fff8: mov rax, r8
    rax = v6079;

    // 0x18144fffb: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2833;

    // 0x18144ffff: imul rax, rdi
    rax = t133;

    // 0x18145000d: imul rcx, rax
    rcx = t134;

    // 0x181450011: add rcx, r15
    rcx = t135;

    // 0x18145001e: imul rdx, rax
    rdx = t136;

    // 0x18145002c: mov rsi, rdi
    rsi = v6164;

    // 0x18145002f: imul rsi, rax
    rsi = t137;

    // 0x181450033: mov r10, qword ptr [rbp - 0x88]
    r10 = v4242;

    // 0x18145003a: add r10, rsi
    r10 = v6194;

    // 0x18145003d: add rsi, qword ptr [rbp - 0xc8]
    rsi = t138;

    // 0x181450047: imul rax, rdi
    rax = t139;

    // 0x18145004b: add r10, rdx
    r10 = t140;

    // 0x18145004e: mov r15, qword ptr [rbp - 0x38]
    r15 = v5664;

    // 0x181450052: imul r10, r15
    r10 = v6227;

    // 0x181450056: add rcx, r10
    rcx = t141;

    // 0x181450059: add rsi, rdx
    rsi = t142;

    // 0x18145005c: sub rsi, r10
    rsi = t143;

    // 0x18145005f: sub rdx, r10
    rdx = t144;

    // 0x181450062: add rdx, rax
    rdx = t145;

    // 0x181450065: imul rsi, r11
    rsi = v6257;

    // 0x181450069: add rcx, rsi
    rcx = t146;

    // 0x18145006c: sub rdx, rsi
    rdx = t147;

    // 0x181450073: add rdx, rcx
    rdx = v6285;

    // 0x181450087: imul rax, r9
    rax = t148;

    // 0x181450095: add rcx, rax
    rcx = t149;

    // 0x181450098: imul rcx, qword ptr [rbp - 0xe8]
    rcx = t150;

    // 0x1814500a7: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2913;

    // 0x1814500ab: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v2926;

    // 0x1814500b2: sub rcx, rdx
    rcx = t151;

    // 0x1814500b5: mov r10, qword ptr [rbp - 0x58]
    r10 = v4512;

    // 0x1814500b9: mov rax, r10
    rax = v6367;

    // 0x1814500bc: mov r9, qword ptr [rbp - 0x20]
    r9 = v4405;

    // 0x1814500c0: or rax, r9
    rax = v6371;

    // 0x1814500c3: imul rax, rcx
    rax = v6359;

    // 0x1814500c7: add rdx, rax
    rdx = t152;

    // 0x1814500ca: mov r14, qword ptr [rbp - 0x10]
    r14 = v5001;

    // 0x1814500ce: mov rcx, r14
    rcx = v6392;

    // 0x1814500d1: or rcx, qword ptr [rbp - 8]
    rcx = v4836;

    // 0x1814500d5: mov rsi, qword ptr [rbp - 0x108]
    rsi = v2939;

    // 0x1814500dc: sub rsi, rdx
    rsi = t153;

    // 0x1814500df: imul rsi, rcx
    rsi = v6405;

    // 0x1814500e3: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5405;

    // 0x1814500e7: sub rcx, rdx
    rcx = t154;

    // 0x1814500ea: add rdx, rsi
    rdx = t155;

    // 0x1814500ed: sub rcx, rsi
    rcx = t156;

    // 0x1814500f0: add rsi, rax
    rsi = t157;

    // 0x1814500f3: imul rcx, r11
    rcx = v6435;

    // 0x1814500f7: mov r12, r11
    r12 = v5726;

    // 0x1814500fa: add rdx, rcx
    rdx = t158;

    // 0x1814500fd: add rsi, rcx
    rsi = t159;

    // 0x181450100: neg rsi
    rsi = t160;

    // 0x181450107: add rsi, rdx
    rsi = v6457;

    // 0x181450111: mov rcx, r8
    rcx = v6079;

    // 0x181450114: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2965;

    // 0x18145012a: add rax, qword ptr [rbp - 0xc0]
    rax = v3518;

    // 0x18145014d: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3437;

    // 0x181450154: add rdi, qword ptr [rbp - 0x100]
    rdi = v3092;

    // 0x18145015b: mov rcx, rsi
    rcx = v6528;

    // 0x18145015e: add rcx, rdx
    rcx = v6534;

    // 0x181450161: add rdi, rdx
    rdi = v6540;

    // 0x181450164: mov rdx, r15
    rdx = v6235;

    // 0x18145016b: add rax, rdx
    rax = v6568;

    // 0x18145016e: sub rdi, rdx
    rdi = v6558;

    // 0x181450171: sub rcx, rdx
    rcx = v6550;

    // 0x181450174: imul rdi, r11
    rdi = v6580;

    // 0x181450178: add rax, rdi
    rax = v6596;

    // 0x181450182: add rcx, rax
    rcx = v6600;

    // 0x181450191: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v2818;

    // 0x1814501a9: mov rax, rsi
    rax = v6641;

    // 0x1814501ac: mov r11, rsi
    r11 = v6641;

    // 0x1814501bd: or rax, rdx
    rax = v6647;

    // 0x1814501c0: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2792;

    // 0x1814501c4: mov rcx, rsi
    rcx = v6695;

    // 0x1814501d7: add rdx, qword ptr [rbp - 0xb8]
    rdx = t161;

    // 0x1814501de: imul rdx, r8
    rdx = t162;

    // 0x1814501e2: add rax, rdx
    rax = t163;

    // 0x1814501e5: sub rcx, rdx
    rcx = t164;

    // 0x1814501f2: add rdx, rcx
    rdx = t165;

    // 0x1814501f5: add rdx, qword ptr [rbp - 0x90]
    rdx = t166;

    // 0x181450200: add rdx, rax
    rdx = v6729;

    // 0x18145020a: mov rcx, rsi
    rcx = v6695;

    // 0x18145022e: imul rax, r8
    rax = t167;

    // 0x18145023c: imul rdx, r8
    rdx = t168;

    // 0x18145024a: add rcx, rdx
    rcx = t169;

    // 0x18145024d: imul rcx, r9
    rcx = v6831;

    // 0x181450251: sub rdx, rcx
    rdx = t170;

    // 0x18145025e: add rsi, rdx
    rsi = t171;

    // 0x181450265: sub rdx, rsi
    rdx = v6843;

    // 0x181450272: add rdi, rdx
    rdi = t172;

    // 0x181450275: imul rdi, qword ptr [rbp - 8]
    rdi = v6875;

    // 0x18145027a: sub rdx, rdi
    rdx = t173;

    // 0x181450287: add r8, rdx
    r8 = t174;

    // 0x18145028e: sub rdx, r8
    rdx = v6887;

    // 0x18145029b: add r9, rdx
    r9 = t175;

    // 0x18145029e: imul r9, r12
    r9 = v6919;

    // 0x1814502a2: sub rdx, r9
    rdx = t176;

    // 0x1814502af: add r10, rdx
    r10 = t177;

    // 0x1814502b6: add rax, r11
    rax = t178;

    // 0x1814502b9: add rax, rcx
    rax = t179;

    // 0x1814502bc: add rax, rsi
    rax = v6961;

    // 0x1814502bf: add rax, rdi
    rax = t180;

    // 0x1814502c2: add rax, r8
    rax = v6977;

    // 0x1814502c5: add rax, r9
    rax = t181;

    // 0x1814502c8: add rax, r10
    rax = v6993;

    // 0x1814502d5: add rcx, rax
    rcx = t182;

    // 0x1814502d8: add rcx, qword ptr [rbp - 0x18]
    rcx = t183;

    // 0x1814502dc: mov r12, r13
    r12 = v5952;

    // 0x1814502e6: pop rbp
    rbp = v2057;

    // 0x1803ae7a0: mov rsp, r12
    rsp = v7027;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5967;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6143;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6305;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6485;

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
    rax = v6620;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v7071;

    // 0x18014a178: mov rax, rcx
    rax = v7069;

    // 0x18014a185: mov rsi, rcx
    rsi = v7069;

    // 0x18014a188: imul rsi, r11
    rsi = t184;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7177;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t185;

    // 0x18014a193: mov rcx, rsi
    rcx = v7177;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t186;

    // 0x18014a19a: shr rdx, cl
    rdx = t187;

    // 0x18014a19d: xor rdx, rsi
    rdx = t188;

    // 0x18014a1a0: imul rdx, r11
    rdx = t189;

    // 0x18014a1a4: xor rdx, rax
    rdx = t190;

    // 0x18014a1b1: imul rax, rdx
    rax = t191;

    // 0x18014a1bf: xor rcx, rax
    rcx = t192;

    // 0x18014a1d1: imul rdx, rax
    rdx = t193;

    // 0x18014a1df: xor rsi, rdx
    rsi = t194;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7232;

    // 0x18014a1ea: mov rax, r11
    rax = v7262;

    // 0x18014a1ed: mul r10
    rax = t195;
    rdx = t196;

    // 0x18014a1f0: div r8
    rax = t197;
    rdx = t198;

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
    *(uint8_t*)0x7fff001fefbf = t276;
    *(uint8_t*)0x7fff001fefbe = t277;
    *(uint8_t*)0x7fff001fefbd = t278;
    *(uint8_t*)0x7fff001fefbc = t279;
    *(uint8_t*)0x7fff001fefbb = t280;
    *(uint8_t*)0x7fff001fefba = t281;
    *(uint8_t*)0x7fff001fefb9 = t282;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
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

    // 0x1803cd5cf: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1812479e1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1812479f2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18144f50f: push rbp
    *(uint8_t*)0x7fff001fee37 = t276;
    *(uint8_t*)0x7fff001fee36 = t277;
    *(uint8_t*)0x7fff001fee35 = t278;
    *(uint8_t*)0x7fff001fee34 = t279;
    *(uint8_t*)0x7fff001fee33 = t280;
    *(uint8_t*)0x7fff001fee32 = t281;
    *(uint8_t*)0x7fff001fee31 = t282;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18144f51e: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x30;
    *(uint8_t*)0x7fff001fedbe = 0xa4;
    *(uint8_t*)0x7fff001fedbd = 0x8f;
    *(uint8_t*)0x7fff001fedbc = 0x3e;
    *(uint8_t*)0x7fff001fedbb = 0x61;
    *(uint8_t*)0x7fff001fedba = 0xe2;
    *(uint8_t*)0x7fff001fedb9 = 0x52;
    *(uint64_t*)0x7fff001fedb8 = v2792;

    // 0x18144f527: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t283;
    *(uint8_t*)0x7fff001fedf6 = t284;
    *(uint8_t*)0x7fff001fedf5 = t285;
    *(uint8_t*)0x7fff001fedf4 = t286;
    *(uint8_t*)0x7fff001fedf3 = t287;
    *(uint8_t*)0x7fff001fedf2 = t288;
    *(uint8_t*)0x7fff001fedf1 = t289;
    *(uint64_t*)0x7fff001fedf0 = v2805;

    // 0x18144f535: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t290;
    *(uint8_t*)0x7fff001fed56 = t291;
    *(uint8_t*)0x7fff001fed55 = t292;
    *(uint8_t*)0x7fff001fed54 = t293;
    *(uint8_t*)0x7fff001fed53 = t294;
    *(uint8_t*)0x7fff001fed52 = t295;
    *(uint8_t*)0x7fff001fed51 = t296;
    *(uint64_t*)0x7fff001fed50 = v2820;

    // 0x18144f544: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t297;
    *(uint8_t*)0x7fff001fedc6 = t298;
    *(uint8_t*)0x7fff001fedc5 = t299;
    *(uint8_t*)0x7fff001fedc4 = t300;
    *(uint8_t*)0x7fff001fedc3 = t301;
    *(uint8_t*)0x7fff001fedc2 = t302;
    *(uint8_t*)0x7fff001fedc1 = t303;
    *(uint64_t*)0x7fff001fedc0 = v2833;

    // 0x18144f558: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t304;
    *(uint8_t*)0x7fff001fedfe = t305;
    *(uint8_t*)0x7fff001fedfd = t306;
    *(uint8_t*)0x7fff001fedfc = t307;
    *(uint8_t*)0x7fff001fedfb = t308;
    *(uint8_t*)0x7fff001fedfa = t309;
    *(uint8_t*)0x7fff001fedf9 = t310;
    *(uint64_t*)0x7fff001fedf8 = v2848;

    // 0x18144f571: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x3702f679a5986e86;

    // 0x18144f596: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xf0;
    *(uint64_t*)0x7fff001fed48 = v2900;

    // 0x18144f5a5: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t311;
    *(uint8_t*)0x7fff001fedce = t312;
    *(uint8_t*)0x7fff001fedcd = t313;
    *(uint8_t*)0x7fff001fedcc = t314;
    *(uint8_t*)0x7fff001fedcb = t315;
    *(uint8_t*)0x7fff001fedca = t316;
    *(uint8_t*)0x7fff001fedc9 = t317;
    *(uint64_t*)0x7fff001fedc8 = v2913;

    // 0x18144f5b1: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x60;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x4;
    *(uint64_t*)0x7fff001fed40 = v2926;

    // 0x18144f5c0: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t318;
    *(uint8_t*)0x7fff001fed2e = t319;
    *(uint8_t*)0x7fff001fed2d = t320;
    *(uint8_t*)0x7fff001fed2c = t321;
    *(uint8_t*)0x7fff001fed2b = t322;
    *(uint8_t*)0x7fff001fed2a = t323;
    *(uint8_t*)0x7fff001fed29 = t324;
    *(uint64_t*)0x7fff001fed28 = v2939;

    // 0x18144f5cf: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t325;
    *(uint8_t*)0x7fff001fed5e = t326;
    *(uint8_t*)0x7fff001fed5d = t327;
    *(uint8_t*)0x7fff001fed5c = t328;
    *(uint8_t*)0x7fff001fed5b = t329;
    *(uint8_t*)0x7fff001fed5a = t330;
    *(uint8_t*)0x7fff001fed59 = t331;
    *(uint64_t*)0x7fff001fed58 = v2952;

    // 0x18144f5e6: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t332;
    *(uint8_t*)0x7fff001fee16 = t333;
    *(uint8_t*)0x7fff001fee15 = t334;
    *(uint8_t*)0x7fff001fee14 = t335;
    *(uint8_t*)0x7fff001fee13 = t336;
    *(uint8_t*)0x7fff001fee12 = t337;
    *(uint8_t*)0x7fff001fee11 = t338;
    *(uint64_t*)0x7fff001fee10 = v2967;

    // 0x18144f603: cmp rdi, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x18144f635: mov qword ptr [rdi + r15], r8
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x80;
    *(uint8_t*)0x1a = 0x32;
    *(uint8_t*)0x19 = 0x9;
    *(uint64_t*)0x18 = v3058;

    // 0x18144f653: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0xc9;
    *(uint8_t*)0x7fff001fed36 = 0xcd;
    *(uint8_t*)0x7fff001fed35 = 0xd6;
    *(uint8_t*)0x7fff001fed34 = 0x4a;
    *(uint8_t*)0x7fff001fed33 = 0x63;
    *(uint8_t*)0x7fff001fed32 = 0xd;
    *(uint8_t*)0x7fff001fed31 = 0xda;
    *(uint64_t*)0x7fff001fed30 = v3092;

    // 0x18144f661: mov qword ptr [rdx + r15], rdi
    *(uint8_t*)0x7 = 0xc9;
    *(uint8_t*)0x6 = 0xcd;
    *(uint8_t*)0x5 = 0xd6;
    *(uint8_t*)0x4 = 0x4a;
    *(uint8_t*)0x3 = 0x63;
    *(uint8_t*)0x2 = 0xd;
    *(uint8_t*)0x1 = 0xda;
    *(uint64_t*)0x0 = v3092;

    // 0x18144f668: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x7f;
    *(uint8_t*)0x7fff001fed3a = 0xff;
    *(uint8_t*)0x7fff001fed39 = 0xb6;
    *(uint64_t*)0x7fff001fed38 = v2818;

    // 0x18144f6af: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x42;
    *(uint8_t*)0x7fff001fed6a = 0xba;
    *(uint8_t*)0x7fff001fed69 = 0x80;
    *(uint64_t*)0x7fff001fed68 = v3195;

    // 0x18144f6c6: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x958cb845e2384b9a;

    // 0x18144f6cc: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3237;

    // 0x18144f704: cmp r9, rbx
    *(bytes<0>*)<sym> = 0x6ec3e54aaef159f8;

    // 0x18144f70b: mov qword ptr [rdx + r15], rcx
    *(uint8_t*)0x180320bbf = 0x0;
    *(uint8_t*)0x180320bbe = 0x0;
    *(uint8_t*)0x180320bbd = 0x0;
    *(uint8_t*)0x180320bbc = 0x0;
    *(uint8_t*)0x180320bbb = 0x42;
    *(uint8_t*)0x180320bba = 0xba;
    *(uint8_t*)0x180320bb9 = 0x80;
    *(uint64_t*)0x180320bb8 = v3203;

    // 0x18144f74a: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v3308;

    // 0x18144f780: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3437;

    // 0x18144f7a2: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v2965;

    // 0x18144f7b0: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x18144f7c9: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3518;

    // 0x18144f7e2: mov qword ptr [rdi + rdx], rbx
    *(uint8_t*)0x180320bc7 = 0x0;
    *(uint8_t*)0x180320bc6 = 0x0;
    *(uint8_t*)0x180320bc5 = 0x0;
    *(uint8_t*)0x180320bc4 = 0x0;
    *(uint8_t*)0x180320bc3 = 0x2d;
    *(uint8_t*)0x180320bc2 = 0x3c;
    *(uint8_t*)0x180320bc1 = 0x8a;
    *(uint64_t*)0x180320bc0 = v3549;

    // 0x18144f843: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t339;
    *(uint8_t*)0x7fff001fee1e = t340;
    *(uint8_t*)0x7fff001fee1d = t341;
    *(uint8_t*)0x7fff001fee1c = t342;
    *(uint8_t*)0x7fff001fee1b = t343;
    *(uint8_t*)0x7fff001fee1a = t344;
    *(uint8_t*)0x7fff001fee19 = t345;
    *(uint64_t*)0x7fff001fee18 = v3664;

    // 0x18144f8f6: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v2880;

    // 0x18144f902: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t346;
    *(uint8_t*)0x7fff001fee06 = t347;
    *(uint8_t*)0x7fff001fee05 = t348;
    *(uint8_t*)0x7fff001fee04 = t349;
    *(uint8_t*)0x7fff001fee03 = t350;
    *(uint8_t*)0x7fff001fee02 = t351;
    *(uint8_t*)0x7fff001fee01 = t352;
    *(uint64_t*)0x7fff001fee00 = v3896;

    // 0x18144f909: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = t353;
    *(uint8_t*)0x7fff001fed7e = t354;
    *(uint8_t*)0x7fff001fed7d = t355;
    *(uint8_t*)0x7fff001fed7c = t356;
    *(uint8_t*)0x7fff001fed7b = t357;
    *(uint8_t*)0x7fff001fed7a = t358;
    *(uint8_t*)0x7fff001fed79 = t359;
    *(uint64_t*)0x7fff001fed78 = v3911;

    // 0x18144f932: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3962;

    // 0x18144f97a: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4049;

    // 0x18144f9c3: cmp r15, rax
    *(bytes<0>*)<sym> = t360;

    // 0x18144f9cd: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4153;

    // 0x18144f9dc: and eax, r13d
    *(bytes<0>*)<sym> = t361;

    // 0x18144f9e2: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t362;
    *(uint8_t*)0x7fff001fedd6 = t363;
    *(uint8_t*)0x7fff001fedd5 = t364;
    *(uint8_t*)0x7fff001fedd4 = t365;
    *(uint8_t*)0x7fff001fedd3 = t366;
    *(uint8_t*)0x7fff001fedd2 = t367;
    *(uint8_t*)0x7fff001fedd1 = t368;
    *(uint64_t*)0x7fff001fedd0 = v4171;

    // 0x18144faaf: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4405;

    // 0x18144fafa: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x40bec2fa4cac0ad9;

    // 0x18144fb11: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4512;

    // 0x18144fc1f: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4836;

    // 0x18144fc3a: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4242;

    // 0x18144fc72: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xe9920ea9f6f40b5;

    // 0x18144fca9: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5001;

    // 0x18144fcb7: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x50;
    *(uint8_t*)0x7fff001feda6 = 0xa1;
    *(uint8_t*)0x7fff001feda5 = 0xc8;
    *(uint8_t*)0x7fff001feda4 = 0x86;
    *(uint8_t*)0x7fff001feda3 = 0xce;
    *(uint8_t*)0x7fff001feda2 = 0x4c;
    *(uint8_t*)0x7fff001feda1 = 0x1b;
    *(uint64_t*)0x7fff001feda0 = v5032;

    // 0x18144fd8d: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5280;

    // 0x18144fdec: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x7e8533fa82d4f96f;

    // 0x18144fdfb: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0xc9;
    *(uint8_t*)0x7fff001fee0e = 0xcd;
    *(uint8_t*)0x7fff001fee0d = 0xd6;
    *(uint8_t*)0x7fff001fee0c = 0x4a;
    *(uint8_t*)0x7fff001fee0b = 0x63;
    *(uint8_t*)0x7fff001fee0a = 0xd;
    *(uint8_t*)0x7fff001fee09 = 0xda;
    *(uint64_t*)0x7fff001fee08 = v5405;

    // 0x18144fe74: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5435;

    // 0x18144fe7f: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t369;
    *(uint8_t*)0x7fff001fee1e = t370;
    *(uint8_t*)0x7fff001fee1d = t371;
    *(uint8_t*)0x7fff001fee1c = t372;
    *(uint8_t*)0x7fff001fee1b = t373;
    *(uint8_t*)0x7fff001fee1a = t374;
    *(uint8_t*)0x7fff001fee19 = t375;
    *(uint64_t*)0x7fff001fee18 = v5578;

    // 0x18144fea4: lea eax, [r15 + 1]
    *(bytes<0>*)<sym> = t376;

    // 0x18144fed0: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5664;

    // 0x18144fefc: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t377;
    *(uint8_t*)0x7fff001fedf6 = t378;
    *(uint8_t*)0x7fff001fedf5 = t379;
    *(uint8_t*)0x7fff001fedf4 = t380;
    *(uint8_t*)0x7fff001fedf3 = t381;
    *(uint8_t*)0x7fff001fedf2 = t382;
    *(uint8_t*)0x7fff001fedf1 = t383;
    *(uint64_t*)0x7fff001fedf0 = v5752;

    // 0x18144ff1b: and ebx, eax
    *(bytes<0>*)<sym> = t384;

    // 0x18144ff4a: mov ecx, eax
    *(bytes<0>*)<sym> = t385;

    // 0x18144ff4c: or ecx, r9d
    *(bytes<0>*)<sym> = t386;

    // 0x18144ff51: cmp rbx, rdi
    *(bytes<0>*)<sym> = t387;

    // 0x18144ff5a: cmp r10, rdi
    *(bytes<0>*)<sym> = t388;

    // 0x18144ff63: cmp r8, rdx
    *(bytes<0>*)<sym> = t389;

    // 0x18144ff66: adc ebx, ecx
    *(bytes<0>*)<sym> = t390;

    // 0x18144ff68: add eax, r9d
    *(bytes<0>*)<sym> = t391;

    // 0x18144ff6b: cmp r8, r10
    *(bytes<0>*)<sym> = t392;

    // 0x18144ff79: mov qword ptr [r13], rcx
    *(uint8_t*)0x7fff001fee47 = t393;
    *(uint8_t*)0x7fff001fee46 = t394;
    *(uint8_t*)0x7fff001fee45 = t395;
    *(uint8_t*)0x7fff001fee44 = t396;
    *(uint8_t*)0x7fff001fee43 = t397;
    *(uint8_t*)0x7fff001fee42 = t398;
    *(uint8_t*)0x7fff001fee41 = t399;
    *(uint64_t*)0x7fff001fee40 = v5954;

    // 0x18144ff81: mov qword ptr [r13 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t400;
    *(uint8_t*)0x7fff001fee7e = t401;
    *(uint8_t*)0x7fff001fee7d = t402;
    *(uint8_t*)0x7fff001fee7c = t403;
    *(uint8_t*)0x7fff001fee7b = t404;
    *(uint8_t*)0x7fff001fee7a = t405;
    *(uint8_t*)0x7fff001fee79 = t406;
    *(uint64_t*)0x7fff001fee78 = v5967;

    // 0x18144ff85: adc eax, esi
    *(bytes<0>*)<sym> = t407;

    // 0x18144ff87: sub eax, ebx
    *(bytes<0>*)<sym> = t408;

    // 0x18144fff4: mov qword ptr [r13 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t409;
    *(uint8_t*)0x7fff001feebe = t410;
    *(uint8_t*)0x7fff001feebd = t411;
    *(uint8_t*)0x7fff001feebc = t412;
    *(uint8_t*)0x7fff001feebb = t413;
    *(uint8_t*)0x7fff001feeba = t414;
    *(uint8_t*)0x7fff001feeb9 = t415;
    *(uint64_t*)0x7fff001feeb8 = v6143;

    // 0x181450076: mov qword ptr [r13 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t416;
    *(uint8_t*)0x7fff001feec6 = t417;
    *(uint8_t*)0x7fff001feec5 = t418;
    *(uint8_t*)0x7fff001feec4 = t419;
    *(uint8_t*)0x7fff001feec3 = t420;
    *(uint8_t*)0x7fff001feec2 = t421;
    *(uint8_t*)0x7fff001feec1 = t422;
    *(uint64_t*)0x7fff001feec0 = v6305;

    // 0x1814500a0: mov qword ptr [r13 + 0xc0], rcx
    *(uint8_t*)0x7fff001fef07 = t423;
    *(uint8_t*)0x7fff001fef06 = t424;
    *(uint8_t*)0x7fff001fef05 = t425;
    *(uint8_t*)0x7fff001fef04 = t426;
    *(uint8_t*)0x7fff001fef03 = t427;
    *(uint8_t*)0x7fff001fef02 = t428;
    *(uint8_t*)0x7fff001fef01 = t429;
    *(uint64_t*)0x7fff001fef00 = v6340;

    // 0x18145010a: mov qword ptr [r13 + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = t430;
    *(uint8_t*)0x7fff001fef0e = t431;
    *(uint8_t*)0x7fff001fef0d = t432;
    *(uint8_t*)0x7fff001fef0c = t433;
    *(uint8_t*)0x7fff001fef0b = t434;
    *(uint8_t*)0x7fff001fef0a = t435;
    *(uint8_t*)0x7fff001fef09 = t436;
    *(uint64_t*)0x7fff001fef08 = v6485;

    // 0x181450185: mov qword ptr [r13 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0xc9;
    *(uint8_t*)0x7fff001fefb6 = 0xcd;
    *(uint8_t*)0x7fff001fefb5 = 0xd6;
    *(uint8_t*)0x7fff001fefb4 = 0x4a;
    *(uint8_t*)0x7fff001fefb3 = 0x63;
    *(uint8_t*)0x7fff001fefb2 = 0xd;
    *(uint8_t*)0x7fff001fefb1 = 0xda;
    *(uint64_t*)0x7fff001fefb0 = v6620;

    // 0x1814501b3: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x17fffb669;

    // 0x181450203: mov qword ptr [r13 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t437;
    *(uint8_t*)0x7fff001fefde = t438;
    *(uint8_t*)0x7fff001fefdd = t439;
    *(uint8_t*)0x7fff001fefdc = t440;
    *(uint8_t*)0x7fff001fefdb = t441;
    *(uint8_t*)0x7fff001fefda = t442;
    *(uint8_t*)0x7fff001fefd9 = t443;
    *(uint64_t*)0x7fff001fefd8 = v6767;

    // 0x18145021d: mov qword ptr [r13 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v6798;

    // 0x1803ae7a3: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xe7;
    *(uint64_t*)0x7fff001fee38 = 0x1803ae7a8;

    // 0x1803ae7b0: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xe7;
    *(uint64_t*)0x7fff001feff8 = 0x1803ae7b5;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t444;
    *(uint8_t*)0x7fff001feff6 = t445;
    *(uint8_t*)0x7fff001feff5 = t446;
    *(uint8_t*)0x7fff001feff4 = t447;
    *(uint8_t*)0x7fff001feff3 = t448;
    *(uint8_t*)0x7fff001feff2 = t449;
    *(uint8_t*)0x7fff001feff1 = t450;
    *(uint64_t*)0x7fff001feff0 = v7097;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t451;
    *(uint8_t*)0x7fff001fefee = t452;
    *(uint8_t*)0x7fff001fefed = t453;
    *(uint8_t*)0x7fff001fefec = t454;
    *(uint8_t*)0x7fff001fefeb = t455;
    *(uint8_t*)0x7fff001fefea = t456;
    *(uint8_t*)0x7fff001fefe9 = t457;
    *(uint64_t*)0x7fff001fefe8 = v7055;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t458;
    *(uint8_t*)0x7fff001fefe6 = t459;
    *(uint8_t*)0x7fff001fefe5 = t460;
    *(uint8_t*)0x7fff001fefe4 = t461;
    *(uint8_t*)0x7fff001fefe3 = t462;
    *(uint8_t*)0x7fff001fefe2 = t463;
    *(uint8_t*)0x7fff001fefe1 = t464;
    *(uint64_t*)0x7fff001fefe0 = v7089;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v7083;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t465;
```
