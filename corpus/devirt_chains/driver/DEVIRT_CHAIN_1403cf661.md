# Devirtualized pseudocode — chain driver_1403cf661

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403cf661` |
| seed | `0xf6eb4518c64af6d1` |
| insns_emulated | `3598` |
| expected_insns | `1129` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x843e059925cd9332` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1051 |
| raw mem_writes | 6038 |
| stmts after lifting | 2359 |
| constant-only writes before fold | 1262 |
| constant-only writes after fold  | 1262 |
| byte-stores coalesced | 112 |
| stmts killed by DCE | 680 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.68 |

## Final register state (meta.final_regs)

```
   rax = 0x843e059925cd8064
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x843e059925cd9334
```

## CSE common sub-expressions

```
    t1 = (v2818 - v2805)
    t2 = (v2820 - v2811)
    t3 = (v2847 + v2839)
    t4 = (v2811 + v2805)
    t5 = (v2953 + v2949)
    t6 = (v3734 ^ v3732)
    t7 = (v3736 * v3732)
    t8 = (v3747 >> 0x3c)
    t9 = (v3756 >> 0x20)
   t10 = (v3758 >> (zext<64>(extract<7:0>(v3749)) & 0x3f))
   t11 = (v3765 ^ v3743)
   t12 = (v3772 * v3732)
   t13 = (v3785 ^ v3783)
   t14 = (v3787 * v3783)
   t15 = (v3798 >> 0x3c)
   t16 = (v3807 >> 0x20)
   t17 = (v3809 >> (zext<64>(extract<7:0>(v3800)) & 0x3f))
   t18 = (v3816 ^ v3794)
   t19 = (v3823 * v3783)
   t20 = (v3830 ^ v3779)
   t21 = (v3841 ^ v3834)
   t22 = (v3852 ^ v3850)
   t23 = (v3854 * v3850)
   t24 = (v3865 >> 0x3c)
   t25 = (v3874 >> 0x20)
   t26 = (v3876 >> (zext<64>(extract<7:0>(v3867)) & 0x3f))
   t27 = (v3883 ^ v3861)
   t28 = (v3890 * v3850)
   t29 = (v3897 ^ v3779)
   t30 = (v3921 ^ v3919)
   t31 = (v3934 * v3919)
   t32 = (v3945 >> 0x3c)
   t33 = (v3954 >> 0x20)
   t34 = (v3956 >> (zext<64>(extract<7:0>(v3947)) & 0x3f))
   t35 = (v3970 ^ v3901)
   t36 = (v3972 | v3843)
   t37 = (v3963 ^ v3941)
   t38 = (v3986 * v3919)
   t39 = (v3993 ^ v3779)
   t40 = (v4004 ^ v3997)
   t41 = (v4006 | v3979)
   t42 = concat(0x0, ((v4056 == 1) ? 0x1 : 0x0))
   t43 = zext<?>(v4062)
   t44 = (v4132 | v4063)
   t45 = (v4165 | v4114)
   t46 = (v4190 * v4172)
   t47 = (v4196 + v4192)
   t48 = (v4198 * v2055)
   t49 = (v4320 - v2805)
   t50 = (v4312 + v4322)
   t51 = (v4439 * v3730)
   t52 = (v4458 & v4456)
   t53 = (0x540 + v4441)
   t54 = (v4467 & v4456)
   t55 = (v4441 >> 0x22)
   t56 = zext<?>(v4491)
   t57 = (v4492 << 0x22)
   t58 = (v4500 | v4469)
   t59 = (v4524 - v4507)
   t60 = (v4421 - v4507)
   t61 = (v4606 - v4574)
   t62 = (v4769 & v4522)
   t63 = (v4938 + v4284)
   t64 = (v4984 - v4965)
   t65 = (v4994 + v4986)
   t66 = (v5004 + v4986)
   t67 = (v4954 & v5006)
   t68 = (v5025 + v5025)
   t69 = (v4996 - v5032)
   t70 = (v5006 & v4771)
   t71 = (v5040 & v4771)
   t72 = (v5095 & v4771)
   t73 = zext<?>(v5104)
   t74 = zext<?>(v5107)
   t75 = zext<?>(v5115)
   t76 = zext<?>(v5124)
   t77 = (v5132 >> 0x19)
   t78 = (v5152 >> 0x27)
   t79 = zext<?>(v5168)
   t80 = zext<?>(v5282)
   t81 = concat(0x0, (((~(v5320) & ~(v5324)) == 1) ? 0x1 : 0x0))
   t82 = (v5316 >> 0x26)
   t83 = zext<?>(v5369)
   t84 = zext<?>(v5378)
   t85 = zext<?>(v5381)
   t86 = zext<?>(v5390)
   t87 = zext<?>(v5395)
   t88 = zext<?>(v5404)
   t89 = zext<?>(v5424)
   t90 = zext<?>(v5433)
   t91 = (v4574 + v4507)
   t92 = zext<?>(v5456)
   t93 = zext<?>(v5459)
   t94 = zext<?>(v5468)
   t95 = (v5469 << 0xe)
   t96 = (v5477 + v5134)
   t97 = (v5484 + v5492)
   t98 = zext<?>(v5502)
   t99 = (v5494 & v5510)
  t100 = zext<?>(v5527)
  t101 = (v5528 << 0x27)
  t102 = (v5536 | v5512)
  t103 = (v4946 + v5632)
  t104 = (v5764 + v5757)
  t105 = (v5772 - v4965)
  t106 = (v5780 + v5788)
  t107 = (v5805 & v5798)
  t108 = (v5807 + v5807)
  t109 = (v5790 - v5822)
  t110 = (v5824 & v5510)
  t111 = zext<?>(v5885)
  t112 = zext<?>(v5895)
  t113 = zext<?>(v5912)
  t114 = zext<?>(v5929)
  t115 = zext<?>(v5946)
  t116 = zext<?>(v5955)
  t117 = (v5826 & v5510)
  t118 = zext<?>(v5979)
  t119 = zext<?>(v5988)
  t120 = (v5989 << 0x27)
  t121 = (v5997 | v5964)
  t122 = (v6013 ^ v6011)
  t123 = (v6015 * v6011)
  t124 = (v6026 >> 0x3c)
  t125 = (v6035 >> 0x20)
  t126 = (v6037 >> (zext<64>(extract<7:0>(v6028)) & 0x3f))
  t127 = (v6044 ^ v6022)
  t128 = (v6051 * v6011)
  t129 = (v6064 ^ v6062)
  t130 = (v6066 * v6062)
  t131 = (v6077 >> 0x3c)
  t132 = (v6086 >> 0x20)
  t133 = (v6088 >> (zext<64>(extract<7:0>(v6079)) & 0x3f))
  t134 = (v6095 ^ v6073)
  t135 = (v6102 * v6062)
  t136 = (v6109 ^ v6058)
  t137 = (v6120 ^ v6113)
  t138 = (v6131 ^ v6129)
  t139 = (v6133 * v6129)
  t140 = (v6144 >> 0x3c)
  t141 = (v6153 >> 0x20)
  t142 = (v6155 >> (zext<64>(extract<7:0>(v6146)) & 0x3f))
  t143 = (v6162 ^ v6140)
  t144 = (v6169 * v6129)
  t145 = (v6176 ^ v6058)
  t146 = (v6187 ^ v6180)
  t147 = (v6189 | v6122)
  t148 = concat(0x0, ((v6208 == 1) ? 0x1 : 0x0))
  t149 = (v6004 ^ v6212)
  t150 = (v6214 * v6212)
  t151 = (v6225 >> 0x3c)
  t152 = (v6234 >> 0x20)
  t153 = (v6236 >> (zext<64>(extract<7:0>(v6227)) & 0x3f))
  t154 = (v6243 ^ v6221)
  t155 = (v6250 * v6212)
  t156 = (v6257 ^ v6058)
  t157 = concat(0x0, ((v6283 == 1) ? 0x1 : 0x0))
  t158 = zext<?>(v6287)
  t159 = (v6297 - v5550)
  t160 = (v6323 + v6315)
  t161 = (v6325 * v6288)
  t162 = (v6350 + v5550)
  t163 = (v6358 + v6333)
  t164 = (v6925 - v6368)
  t165 = (v6368 + v4750)
  t166 = (v6953 + v6945)
  t167 = (v6955 + v6941)
  t168 = (v7559 ^ v7557)
  t169 = (v7561 * v7557)
  t170 = (v7572 >> 0x3c)
  t171 = (v7581 >> 0x20)
  t172 = (v7583 >> (zext<64>(extract<7:0>(v7574)) & 0x3f))
  t173 = (v7590 ^ v7568)
  t174 = (v7597 * v7557)
  t175 = (v7604 ^ v3779)
  t176 = (v7608 - v7491)
  t177 = (v7631 - v7527)
  t178 = (v7647 - v7665)
  t179 = (v7677 + v7669)
  t180 = (v7679 * v4063)
  t181 = (v7705 + v7713)
  t182 = zext<?>(v7740)
  t183 = zext<?>(v7743)
  t184 = (v7744 + v7744)
  t185 = (v7759 + v7738)
  t186 = (v7761 - v7751)
  t187 = (v7779 & v7781)
  t188 = (v7769 & v7781)
  t189 = (v7797 >> 0x22)
  t190 = (v7806 >> 0x21)
  t191 = zext<?>(v7815)
  t192 = zext<?>(v7831)
  t193 = (v7771 & v7781)
  t194 = zext<?>(v7855)
  t195 = zext<?>(v7864)
  t196 = (v7865 << 0x22)
  t197 = (v7873 | v7840)
  t198 = (v7908 - v7880)
  t199 = -(v7880)
  t200 = (v7946 - v7929)
  t201 = (v7929 + v7880)
  t202 = (v7954 * v7970)
  t203 = (v7972 + v7962)
  t204 = (v8017 - v8010)
  t205 = (v8031 + v7738)
  t206 = (v8033 - v8010)
  t207 = (v8041 - v8027)
  t208 = (v8010 + v8057)
  t209 = (v8059 + v8027)
  t210 = (v8075 + v8067)
  t211 = (v8049 * v7970)
  t212 = (v8077 + v8085)
  t213 = (v8108 * v3730)
  t214 = (v8110 * v8114)
  t215 = (v8116 + v4441)
  t216 = (v8139 + v5550)
  t217 = (v8149 * v8141)
  t218 = (v8151 + v8175)
  t219 = (v8193 - v8211)
  t220 = (v8201 - v8211)
  t221 = (v8211 + v8166)
  t222 = (v8223 - v8239)
  t223 = (v8231 + v8239)
  t224 = (v8261 + v8253)
  t225 = (v8245 * v8271)
  t226 = (v8263 + v8273)
  t227 = concat(extract<63:8>(v8273), 0x1)
  t228 = concat(extract<63:8>(v8273), 0x0)
  t229 = zext<?>(v8338)
  t230 = (v8341 - v8343)
  t231 = (v8355 * v8345)
  t232 = (v8362 + v8343)
  t233 = (v8385 - v7880)
  t234 = (v8387 * v8114)
  t235 = (v8395 + v7880)
  t236 = (v8485 - v8478)
  t237 = (v8499 - v8495)
  t238 = (v8507 * v8271)
  t239 = (v8515 + v8495)
  t240 = (v8519 + v8478)
  t241 = (v8653 * v4063)
  t242 = (v8681 + v8661)
  t243 = (v8697 + v8689)
  t244 = (v8699 + v7717)
  t245 = extract<63:56>(v2048)
  t246 = extract<55:48>(v2048)
  t247 = extract<47:40>(v2048)
  t248 = extract<39:32>(v2048)
  t249 = extract<31:24>(v2048)
  t250 = extract<23:16>(v2048)
  t251 = extract<15:8>(v2048)
  t252 = extract<63:56>(v2050)
  t253 = extract<55:48>(v2050)
  t254 = extract<47:40>(v2050)
  t255 = extract<39:32>(v2050)
  t256 = extract<31:24>(v2050)
  t257 = extract<23:16>(v2050)
  t258 = extract<15:8>(v2050)
  t259 = extract<63:56>(v2054)
  t260 = extract<55:48>(v2054)
  t261 = extract<47:40>(v2054)
  t262 = extract<39:32>(v2054)
  t263 = extract<31:24>(v2054)
  t264 = extract<23:16>(v2054)
  t265 = extract<15:8>(v2054)
  t266 = extract<63:56>(v2058)
  t267 = extract<55:48>(v2058)
  t268 = extract<47:40>(v2058)
  t269 = extract<39:32>(v2058)
  t270 = extract<31:24>(v2058)
  t271 = extract<23:16>(v2058)
  t272 = extract<15:8>(v2058)
  t273 = extract<63:56>(v2056)
  t274 = extract<55:48>(v2056)
  t275 = extract<47:40>(v2056)
  t276 = extract<39:32>(v2056)
  t277 = extract<31:24>(v2056)
  t278 = extract<23:16>(v2056)
  t279 = extract<15:8>(v2056)
  t280 = extract<63:56>(v2051)
  t281 = extract<55:48>(v2051)
  t282 = extract<47:40>(v2051)
  t283 = extract<39:32>(v2051)
  t284 = extract<31:24>(v2051)
  t285 = extract<23:16>(v2051)
  t286 = extract<15:8>(v2051)
  t287 = extract<63:56>(v2053)
  t288 = extract<55:48>(v2053)
  t289 = extract<47:40>(v2053)
  t290 = extract<39:32>(v2053)
  t291 = extract<31:24>(v2053)
  t292 = extract<23:16>(v2053)
  t293 = extract<15:8>(v2053)
  t294 = extract<63:56>(v2055)
  t295 = extract<55:48>(v2055)
  t296 = extract<47:40>(v2055)
  t297 = extract<39:32>(v2055)
  t298 = extract<31:24>(v2055)
  t299 = extract<23:16>(v2055)
  t300 = extract<15:8>(v2055)
  t301 = extract<63:56>(v2057)
  t302 = extract<55:48>(v2057)
  t303 = extract<47:40>(v2057)
  t304 = extract<39:32>(v2057)
  t305 = extract<31:24>(v2057)
  t306 = extract<23:16>(v2057)
  t307 = extract<15:8>(v2057)
  t308 = extract<63:56>(v2403)
  t309 = extract<55:48>(v2403)
  t310 = extract<47:40>(v2403)
  t311 = extract<39:32>(v2403)
  t312 = extract<31:24>(v2403)
  t313 = extract<23:16>(v2403)
  t314 = extract<15:8>(v2403)
  t315 = extract<63:56>(v2059)
  t316 = extract<55:48>(v2059)
  t317 = extract<47:40>(v2059)
  t318 = extract<39:32>(v2059)
  t319 = extract<31:24>(v2059)
  t320 = extract<23:16>(v2059)
  t321 = extract<15:8>(v2059)
  t322 = extract<63:56>(v2049)
  t323 = extract<55:48>(v2049)
  t324 = extract<47:40>(v2049)
  t325 = extract<39:32>(v2049)
  t326 = extract<31:24>(v2049)
  t327 = extract<23:16>(v2049)
  t328 = extract<15:8>(v2049)
  t329 = extract<63:56>(v2805)
  t330 = extract<55:48>(v2805)
  t331 = extract<47:40>(v2805)
  t332 = extract<39:32>(v2805)
  t333 = extract<31:24>(v2805)
  t334 = extract<23:16>(v2805)
  t335 = extract<15:8>(v2805)
  t336 = extract<63:56>(v2961)
  t337 = extract<55:48>(v2961)
  t338 = extract<47:40>(v2961)
  t339 = extract<39:32>(v2961)
  t340 = extract<31:24>(v2961)
  t341 = extract<23:16>(v2961)
  t342 = extract<15:8>(v2961)
  t343 = extract<63:56>(v3779)
  t344 = extract<55:48>(v3779)
  t345 = extract<47:40>(v3779)
  t346 = extract<39:32>(v3779)
  t347 = extract<31:24>(v3779)
  t348 = extract<23:16>(v3779)
  t349 = extract<15:8>(v3779)
  t350 = extract<63:56>(v3730)
  t351 = extract<55:48>(v3730)
  t352 = extract<47:40>(v3730)
  t353 = extract<39:32>(v3730)
  t354 = extract<31:24>(v3730)
  t355 = extract<23:16>(v3730)
  t356 = extract<15:8>(v3730)
  t357 = (extract<31:0>(v4060) & 0x1)
  t358 = extract<63:56>(v4063)
  t359 = extract<55:48>(v4063)
  t360 = extract<47:40>(v4063)
  t361 = extract<39:32>(v4063)
  t362 = extract<31:24>(v4062)
  t363 = extract<23:16>(v4062)
  t364 = extract<15:8>(v4062)
  t365 = extract<63:56>(v4145)
  t366 = extract<55:48>(v4145)
  t367 = extract<47:40>(v4145)
  t368 = extract<39:32>(v4145)
  t369 = extract<31:24>(v4145)
  t370 = extract<23:16>(v4145)
  t371 = extract<15:8>(v4145)
  t372 = extract<63:56>(v4172)
  t373 = extract<55:48>(v4172)
  t374 = extract<47:40>(v4172)
  t375 = extract<39:32>(v4172)
  t376 = extract<31:24>(v4172)
  t377 = extract<23:16>(v4172)
  t378 = extract<15:8>(v4172)
  t379 = extract<63:56>(v4217)
  t380 = extract<55:48>(v4217)
  t381 = extract<47:40>(v4217)
  t382 = extract<39:32>(v4217)
  t383 = extract<31:24>(v4217)
  t384 = extract<23:16>(v4217)
  t385 = extract<15:8>(v4217)
  t386 = extract<63:56>(v4245)
  t387 = extract<55:48>(v4245)
  t388 = extract<47:40>(v4245)
  t389 = extract<39:32>(v4245)
  t390 = extract<31:24>(v4245)
  t391 = extract<23:16>(v4245)
  t392 = extract<15:8>(v4245)
  t393 = extract<63:56>(v4271)
  t394 = extract<55:48>(v4271)
  t395 = extract<47:40>(v4271)
  t396 = extract<39:32>(v4271)
  t397 = extract<31:24>(v4271)
  t398 = extract<23:16>(v4271)
  t399 = extract<15:8>(v4271)
  t400 = extract<63:56>(v4286)
  t401 = extract<55:48>(v4286)
  t402 = extract<47:40>(v4286)
  t403 = extract<39:32>(v4286)
  t404 = extract<31:24>(v4286)
  t405 = extract<23:16>(v4286)
  t406 = extract<15:8>(v4286)
  t407 = extract<63:56>(v4322)
  t408 = extract<55:48>(v4322)
  t409 = extract<47:40>(v4322)
  t410 = extract<39:32>(v4322)
  t411 = extract<31:24>(v4322)
  t412 = extract<23:16>(v4322)
  t413 = extract<15:8>(v4322)
  t414 = extract<63:56>(v4341)
  t415 = extract<55:48>(v4341)
  t416 = extract<47:40>(v4341)
  t417 = extract<39:32>(v4341)
  t418 = extract<31:24>(v4341)
  t419 = extract<23:16>(v4341)
  t420 = extract<15:8>(v4341)
  t421 = extract<63:56>(v4441)
  t422 = extract<55:48>(v4441)
  t423 = extract<47:40>(v4441)
  t424 = extract<39:32>(v4441)
  t425 = extract<31:24>(v4441)
  t426 = extract<23:16>(v4441)
  t427 = extract<15:8>(v4441)
  t428 = (v4469 - v4460)
  t429 = (extract<31:0>(v4476) + zext<?>(v4485))
  t430 = extract<63:56>(v4624)
  t431 = extract<55:48>(v4624)
  t432 = extract<47:40>(v4624)
  t433 = extract<39:32>(v4624)
  t434 = extract<31:24>(v4624)
  t435 = extract<23:16>(v4624)
  t436 = extract<15:8>(v4624)
  t437 = extract<63:56>(v4773)
  t438 = extract<55:48>(v4773)
  t439 = extract<47:40>(v4773)
  t440 = extract<39:32>(v4773)
  t441 = extract<31:24>(v4773)
  t442 = extract<23:16>(v4773)
  t443 = extract<15:8>(v4773)
  t444 = extract<63:56>(v5006)
  t445 = extract<55:48>(v5006)
  t446 = extract<47:40>(v5006)
  t447 = extract<39:32>(v5006)
  t448 = extract<31:24>(v5006)
  t449 = extract<23:16>(v5006)
  t450 = extract<15:8>(v5006)
  t451 = extract<63:56>(v5059)
  t452 = extract<55:48>(v5059)
  t453 = extract<47:40>(v5059)
  t454 = extract<39:32>(v5059)
  t455 = extract<31:24>(v5059)
  t456 = extract<23:16>(v5059)
  t457 = extract<15:8>(v5059)
  t458 = extract<63:56>(v5077)
  t459 = extract<55:48>(v5077)
  t460 = extract<47:40>(v5077)
  t461 = extract<39:32>(v5077)
  t462 = extract<31:24>(v5077)
  t463 = extract<23:16>(v5077)
  t464 = extract<15:8>(v5077)
  t465 = extract<31:0>(v5042)
  t466 = (v5104 & 0x7ffff)
  t467 = (v5107 + v5107)
  t468 = (extract<31:0>(v5042) & 0xfff80000)
  t469 = extract<63:56>(v5134)
  t470 = extract<55:48>(v5134)
  t471 = extract<47:40>(v5134)
  t472 = extract<39:32>(v5134)
  t473 = extract<31:24>(v5134)
  t474 = extract<23:16>(v5134)
  t475 = extract<15:8>(v5134)
  t476 = (extract<31:0>(v5154) + 0x1f6af4a2)
  t477 = extract<63:56>(v5169)
  t478 = extract<55:48>(v5169)
  t479 = extract<47:40>(v5169)
  t480 = extract<39:32>(v5169)
  t481 = extract<31:24>(v5168)
  t482 = extract<23:16>(v5168)
  t483 = extract<15:8>(v5168)
  t484 = (v5168 + 0x1)
  t485 = (v4773 - v5316)
  t486 = (v5282 - 0x914000)
  t487 = extract<31:0>((v5370 + v5326))
  t488 = (v5378 - 0x1)
  t489 = extract<31:0>((v5362 + (v5382 * 0x2)))
  t490 = (v5390 + 0x1994220)
  t491 = (0x1994221 & v5395)
  t492 = (v5414 - v5412)
  t493 = ((v5369 + extract<31:0>(v5326)) + zext<?>(v5418))
  t494 = (v5424 - 0x1)
  t495 = (v5414 - v5097)
  t496 = extract<31:0>((v5116 + (v5125 * 0x2)))
  t497 = (v5433 - (v5404 + zext<?>(v5444)))
  t498 = (v5459 + 0x1994220)
  t499 = (v5456 >> 0x1)
  t500 = (v5512 - v5492)
  t501 = ((v5502 + 0x1cf13f0) + zext<?>(v5521))
  t502 = (0x5bfba52b & v5395)
  t503 = (v5168 + 0xadfdd295)
  t504 = (v5895 + 0x1)
  t505 = (v5912 - 0x914000)
  t506 = (v5841 - v5059)
  t507 = ((v5929 + extract<31:0>(v5326)) + zext<?>(v5940))
  t508 = (v5946 - 0x1)
  t509 = (v5841 - v5964)
  t510 = (v5955 - (v5885 + zext<?>(v5973)))
  t511 = (v5979 + 0x1cca110)
  t512 = (v6261 - v6268)
  t513 = (extract<31:0>(v6285) & extract<31:0>(v6210))
  t514 = extract<63:56>(v5550)
  t515 = extract<55:48>(v5550)
  t516 = extract<47:40>(v5550)
  t517 = extract<39:32>(v5550)
  t518 = extract<31:24>(v5550)
  t519 = extract<23:16>(v5550)
  t520 = extract<15:8>(v5550)
  t521 = extract<63:56>(v6333)
  t522 = extract<55:48>(v6333)
  t523 = extract<47:40>(v6333)
  t524 = extract<39:32>(v6333)
  t525 = extract<31:24>(v6333)
  t526 = extract<23:16>(v6333)
  t527 = extract<15:8>(v6333)
  t528 = extract<63:56>(v6963)
  t529 = extract<55:48>(v6963)
  t530 = extract<47:40>(v6963)
  t531 = extract<39:32>(v6963)
  t532 = extract<31:24>(v6963)
  t533 = extract<23:16>(v6963)
  t534 = extract<15:8>(v6963)
  t535 = extract<63:56>(v7717)
  t536 = extract<55:48>(v7717)
  t537 = extract<47:40>(v7717)
  t538 = extract<39:32>(v7717)
  t539 = extract<31:24>(v7717)
  t540 = extract<23:16>(v7717)
  t541 = extract<15:8>(v7717)
  t542 = extract<31:0>(v7738)
  t543 = (v7740 & 0xefeaa17c)
  t544 = (extract<31:0>(v7808) & 0x368a8b91)
  t545 = (v7790 - v7783)
  t546 = (extract<31:0>(v7799) + zext<?>(v7825))
  t547 = (v7790 - v7840)
  t548 = (v7831 - (v7815 + zext<?>(v7849)))
  t549 = (v7855 + 0x3b4545c8)
  t550 = extract<63:56>(v7725)
  t551 = extract<55:48>(v7725)
  t552 = extract<47:40>(v7725)
  t553 = extract<39:32>(v7725)
  t554 = extract<31:24>(v7725)
  t555 = extract<23:16>(v7725)
  t556 = extract<15:8>(v7725)
  t557 = extract<63:56>(v7976)
  t558 = extract<55:48>(v7976)
  t559 = extract<47:40>(v7976)
  t560 = extract<39:32>(v7976)
  t561 = extract<31:24>(v7976)
  t562 = extract<23:16>(v7976)
  t563 = extract<15:8>(v7976)
  t564 = extract<63:56>(v8089)
  t565 = extract<55:48>(v8089)
  t566 = extract<47:40>(v8089)
  t567 = extract<39:32>(v8089)
  t568 = extract<31:24>(v8089)
  t569 = extract<23:16>(v8089)
  t570 = extract<15:8>(v8089)
  t571 = extract<63:56>(v8120)
  t572 = extract<55:48>(v8120)
  t573 = extract<47:40>(v8120)
  t574 = extract<39:32>(v8120)
  t575 = extract<31:24>(v8120)
  t576 = extract<23:16>(v8120)
  t577 = extract<15:8>(v8120)
  t578 = extract<63:56>(v8277)
  t579 = extract<55:48>(v8277)
  t580 = extract<47:40>(v8277)
  t581 = extract<39:32>(v8277)
  t582 = extract<31:24>(v8277)
  t583 = extract<23:16>(v8277)
  t584 = extract<15:8>(v8277)
  t585 = extract<63:56>(v8296)
  t586 = extract<55:48>(v8296)
  t587 = extract<47:40>(v8296)
  t588 = extract<39:32>(v8296)
  t589 = extract<31:24>(v8296)
  t590 = extract<23:16>(v8296)
  t591 = extract<15:8>(v8296)
  t592 = extract<31:0>(v8331)
  t593 = extract<63:56>(v8366)
  t594 = extract<55:48>(v8366)
  t595 = extract<47:40>(v8366)
  t596 = extract<39:32>(v8366)
  t597 = extract<31:24>(v8366)
  t598 = extract<23:16>(v8366)
  t599 = extract<15:8>(v8366)
  t600 = extract<63:56>(v8399)
  t601 = extract<55:48>(v8399)
  t602 = extract<47:40>(v8399)
  t603 = extract<39:32>(v8399)
  t604 = extract<31:24>(v8399)
  t605 = extract<23:16>(v8399)
  t606 = extract<15:8>(v8399)
  t607 = extract<63:56>(v8527)
  t608 = extract<55:48>(v8527)
  t609 = extract<47:40>(v8527)
  t610 = extract<39:32>(v8527)
  t611 = extract<31:24>(v8527)
  t612 = extract<23:16>(v8527)
  t613 = extract<15:8>(v8527)
  t614 = extract<7:0>(v8773)
  t615 = (0x2 * extract<7:0>(v8773))
  t616 = (0x3 * extract<7:0>(v8773))
  t617 = (0x4 * extract<7:0>(v8773))
  t618 = (0x5 * extract<7:0>(v8773))
  t619 = (0x6 * extract<7:0>(v8773))
  t620 = (0x7 * extract<7:0>(v8773))
  t621 = (0x8 * extract<7:0>(v8773))
  t622 = (0x9 * extract<7:0>(v8773))
  t623 = (0xa * extract<7:0>(v8773))
  t624 = (0xb * extract<7:0>(v8773))
  t625 = (0xc * extract<7:0>(v8773))
  t626 = (0xd * extract<7:0>(v8773))
  t627 = (0xe * extract<7:0>(v8773))
  t628 = (0xf * extract<7:0>(v8773))
  t629 = (0x10 * extract<7:0>(v8773))
  t630 = (0x11 * extract<7:0>(v8773))
  t631 = (0x12 * extract<7:0>(v8773))
  t632 = (0x13 * extract<7:0>(v8773))
  t633 = (0x14 * extract<7:0>(v8773))
  t634 = (0x15 * extract<7:0>(v8773))
  t635 = (0x16 * extract<7:0>(v8773))
  t636 = (0x17 * extract<7:0>(v8773))
  t637 = (0x18 * extract<7:0>(v8773))
  t638 = (0x19 * extract<7:0>(v8773))
  t639 = (0x1a * extract<7:0>(v8773))
  t640 = (0x1b * extract<7:0>(v8773))
  t641 = (0x1c * extract<7:0>(v8773))
  t642 = (0x1d * extract<7:0>(v8773))
  t643 = (0x1e * extract<7:0>(v8773))
  t644 = (0x1f * extract<7:0>(v8773))
  t645 = (0x20 * extract<7:0>(v8773))
  t646 = (0x21 * extract<7:0>(v8773))
  t647 = (0x22 * extract<7:0>(v8773))
  t648 = (0x23 * extract<7:0>(v8773))
  t649 = (0x24 * extract<7:0>(v8773))
  t650 = (0x25 * extract<7:0>(v8773))
  t651 = (0x26 * extract<7:0>(v8773))
  t652 = (0x27 * extract<7:0>(v8773))
  t653 = (0x28 * extract<7:0>(v8773))
  t654 = (0x29 * extract<7:0>(v8773))
  t655 = (0x2a * extract<7:0>(v8773))
  t656 = (0x2b * extract<7:0>(v8773))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141c28632: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140594c1f: mov rbp, rsp
    rbp = v2783;

    // 0x140594c29: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x140594c31: mov r11, qword ptr [r12 + 0x1a0]
    r11 = v2744;

    // 0x140594c4d: sub rdx, rsi
    rdx = t1;

    // 0x140594c57: sub rdx, rax
    rdx = t2;

    // 0x140594c64: add rcx, rdx
    rcx = t3;

    // 0x140594c8b: mov r10, rdi
    r10 = v2888;

    // 0x140594ca1: mov r14, rdi
    r14 = v2909;

    // 0x140594ca4: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x140594cbf: mov rbx, r10
    rbx = v2890;

    // 0x140594cc9: imul rcx, rdx
    rcx = v2849;

    // 0x140594ccd: add rax, rsi
    rax = t4;

    // 0x140594cd0: add rax, rcx
    rax = t5;

    // 0x140594d06: mov rsi, r8
    rsi = v2913;

    // 0x140594d09: xor rsi, rdx
    rsi = v3019;

    // 0x140594d10: mov rcx, rsi
    rcx = v3030;

    // 0x140594d17: mov rdi, rsi
    rdi = v3030;

    // 0x140594d32: mov rsi, r8
    rsi = v2913;

    // 0x140594d35: xor rsi, rdx
    rsi = v3070;

    // 0x140594d3c: mov rcx, rsi
    rcx = v3081;

    // 0x140594d43: mov r9, rsi
    r9 = v3081;

    // 0x140594d4a: shr r9, cl
    r9 = v3096;

    // 0x140594d6e: mov r9, r8
    r9 = v2913;

    // 0x140594d75: xor r9, rsi
    r9 = v3137;

    // 0x140594d7c: mov rcx, r9
    rcx = v3159;

    // 0x140594d83: mov r10, r9
    r10 = v3159;

    // 0x140594dab: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x140594dbd: mov r9, r11
    r9 = v2807;

    // 0x140594ddb: mov r10, r8
    r10 = v2913;

    // 0x140594dde: xor r10, rsi
    r10 = v3289;

    // 0x140594de5: mov rcx, r10
    rcx = v3300;

    // 0x140594dec: mov r11, r10
    r11 = v3300;

    // 0x140594e32: mov r10, rcx
    r10 = v3390;

    // 0x140594e35: mov rdi, rcx
    rdi = v3390;

    // 0x140594e3f: mov rcx, r10
    rcx = v3405;

    // 0x140594e46: mov rdx, r10
    rdx = v3405;

    // 0x140594e4d: shr rdx, cl
    rdx = v3420;

    // 0x140594e5d: mov r11, rdi
    r11 = v3396;

    // 0x140594e60: mov r8, rdi
    r8 = v3396;

    // 0x140594e6a: mov rcx, r11
    rcx = v3454;

    // 0x140594e71: mov rdi, r11
    rdi = v3454;

    // 0x140594e93: mov r10, r8
    r10 = v3445;

    // 0x140594ea4: mov rcx, r10
    rcx = v3527;

    // 0x140594eab: mov r11, r10
    r11 = v3527;

    // 0x140594eed: mov r10, r8
    r10 = v3445;

    // 0x140594ef7: mov rcx, r10
    rcx = v3621;

    // 0x140594efe: mov r11, r10
    r11 = v3621;

    // 0x140594f26: mov rax, rbx
    rax = v2934;

    // 0x140594f3c: mov r15, qword ptr [r12 + 0x50]
    r15 = v2054;

    // 0x140594f4b: mov r10, r15
    r10 = v3730;

    // 0x140594f4e: xor r10, rsi
    r10 = t6;

    // 0x140594f51: imul r10, rsi
    r10 = t7;

    // 0x140594f55: mov rcx, r10
    rcx = v3743;

    // 0x140594f58: shr rcx, 0x3c
    rcx = t8;

    // 0x140594f5c: mov r8, r10
    r8 = v3743;

    // 0x140594f5f: shr r8, 0x20
    r8 = t9;

    // 0x140594f63: shr r8, cl
    r8 = t10;

    // 0x140594f66: xor r8, r10
    r8 = t11;

    // 0x140594f69: imul r8, rsi
    r8 = t12;

    // 0x140594f77: mov r10, r15
    r10 = v3730;

    // 0x140594f7a: xor r10, rsi
    r10 = t13;

    // 0x140594f7d: imul r10, rsi
    r10 = t14;

    // 0x140594f81: mov rcx, r10
    rcx = v3794;

    // 0x140594f84: shr rcx, 0x3c
    rcx = t15;

    // 0x140594f88: mov r11, r10
    r11 = v3794;

    // 0x140594f8b: shr r11, 0x20
    r11 = t16;

    // 0x140594f8f: shr r11, cl
    r11 = t17;

    // 0x140594f92: xor r11, r10
    r11 = t18;

    // 0x140594f95: imul r11, rsi
    r11 = t19;

    // 0x140594f99: xor r11, r8
    r11 = t20;

    // 0x140594fa6: xor rsi, r11
    rsi = t21;

    // 0x140594fb3: mov rbx, r15
    rbx = v3730;

    // 0x140594fb6: xor rbx, r11
    rbx = t22;

    // 0x140594fb9: imul rbx, r11
    rbx = t23;

    // 0x140594fbd: mov rcx, rbx
    rcx = v3861;

    // 0x140594fc0: shr rcx, 0x3c
    rcx = t24;

    // 0x140594fc4: mov r10, rbx
    r10 = v3861;

    // 0x140594fc7: shr r10, 0x20
    r10 = t25;

    // 0x140594fcb: shr r10, cl
    r10 = t26;

    // 0x140594fce: xor r10, rbx
    r10 = t27;

    // 0x140594fd1: imul r10, r11
    r10 = t28;

    // 0x140594fd5: xor r10, r8
    r10 = t29;

    // 0x140594fe9: mov rbx, r15
    rbx = v3730;

    // 0x140594ff0: xor rbx, r11
    rbx = t30;

    // 0x140594ff3: imul rbx, r11
    rbx = t31;

    // 0x140594ff7: mov rcx, rbx
    rcx = v3941;

    // 0x140594ffa: shr rcx, 0x3c
    rcx = t32;

    // 0x140594ffe: mov r14, rbx
    r14 = v3941;

    // 0x140595001: shr r14, 0x20
    r14 = t33;

    // 0x140595005: shr r14, cl
    r14 = t34;

    // 0x140595012: xor rcx, r10
    rcx = t35;

    // 0x140595015: or rcx, rsi
    rcx = t36;

    // 0x140595018: xor r14, rbx
    r14 = t37;

    // 0x14059501b: imul r14, r11
    r14 = t38;

    // 0x14059501f: xor r14, r8
    r14 = t39;

    // 0x14059502c: xor rsi, r14
    rsi = t40;

    // 0x140595042: or rsi, rcx
    rsi = t41;

    // 0x14059504a: sete cl
    rcx = t42;

    // 0x14059504d: and ecx, r13d
    rcx = t43;

    // 0x140595057: mov r9, qword ptr [rbp - 0x68]
    r9 = v3372;

    // 0x14059505b: or r9, qword ptr [rbp - 0x38]
    r9 = v3262;

    // 0x140595081: or rdx, rcx
    rdx = t44;

    // 0x14059508b: mov rsi, rdx
    rsi = v4145;

    // 0x14059508e: or rsi, rdi
    rsi = v4163;

    // 0x140595091: or rsi, r9
    rsi = t45;

    // 0x1405950a5: imul rcx, rsi
    rcx = t46;

    // 0x1405950b3: add rdx, rcx
    rdx = t47;

    // 0x1405950bd: imul rdx, qword ptr [r12 + 0x100]
    rdx = t48;

    // 0x1405950cd: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1405950d8: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x1405950e4: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x1405950f3: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x140595102: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x14059510a: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x140595119: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x140595128: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x140595137: mov rax, qword ptr [rbp - 0x10]
    rax = v2961;

    // 0x140595149: sub rax, qword ptr [rbp - 0xb8]
    rax = t49;

    // 0x140595157: add rdx, rax
    rdx = t50;

    // 0x14059516b: mov rcx, r10
    rcx = v4318;

    // 0x14059517b: mov rax, r10
    rax = v4318;

    // 0x140595190: or r8, rdx
    r8 = v4373;

    // 0x14059519a: mov rdx, r13
    rdx = v4421;

    // 0x1405951a0: mov r9, r8
    r9 = v4414;

    // 0x1405951a3: imul rdx, qword ptr [rbp - 0x30]
    rdx = v4425;

    // 0x1405951b2: imul r12, r15
    r12 = t51;

    // 0x1405951c7: mov r11, r12
    r11 = v4441;

    // 0x1405951ca: and r11, r8
    r11 = t52;

    // 0x1405951cd: lea rbx, [r12 + 0x540]
    rbx = t53;

    // 0x1405951d5: and rbx, r8
    rbx = t54;

    // 0x1405951d8: shr r12, 0x22
    r12 = t55;

    // 0x1405951df: adc r12d, 0
    r12 = t56;

    // 0x1405951e3: shl r12, 0x22
    r12 = t57;

    // 0x1405951e7: or r12, rbx
    r12 = t58;

    // 0x140595208: sub r10, r12
    r10 = t59;

    // 0x14059520b: add r10, rax
    r10 = v4554;

    // 0x140595212: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2911;

    // 0x140595216: imul r10, rcx
    r10 = v4562;

    // 0x140595224: mov rbx, qword ptr [rbp - 0x20]
    rbx = v3228;

    // 0x140595231: sub r13, r12
    r13 = t60;

    // 0x140595234: sub r13, r10
    r13 = t61;

    // 0x140595237: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2934;

    // 0x14059523b: imul r13, rdx
    r13 = v4614;

    // 0x140595243: imul r9, rcx
    r9 = v4590;

    // 0x14059524a: imul rax, rdx
    rax = v4643;

    // 0x140595258: mov r8, qword ptr [rbp - 0x58]
    r8 = v3249;

    // 0x14059525f: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2982;

    // 0x14059527f: imul rdx, qword ptr [rbp - 0x78]
    rdx = v4694;

    // 0x14059529f: mov rax, rsi
    rax = v4284;

    // 0x1405952a2: mov rbx, r14
    rbx = v4522;

    // 0x1405952a5: and rax, r14
    rax = t62;

    // 0x1405952ac: mov rax, r11
    rax = v4570;

    // 0x1405952bd: add r11, rcx
    r11 = v4800;

    // 0x1405952c0: mov rdx, r11
    rdx = v4802;

    // 0x1405952ce: mov rcx, r11
    rcx = v4802;

    // 0x1405952fa: mov rcx, r15
    rcx = v4892;

    // 0x14059531b: add r11, rsi
    r11 = t63;

    // 0x140595328: mov r8, rdi
    r8 = v4936;

    // 0x140595335: mov rdx, r11
    rdx = v4946;

    // 0x140595338: sub rdx, r8
    rdx = t64;

    // 0x140595345: add r9, rdx
    r9 = t65;

    // 0x140595352: add r8, rdx
    r8 = t66;

    // 0x14059535c: and rcx, r8
    rcx = t67;

    // 0x14059535f: add rcx, rcx
    rcx = t68;

    // 0x140595362: mov r13, r9
    r13 = v4996;

    // 0x140595365: sub r9, rcx
    r9 = t69;

    // 0x140595368: mov rcx, rdi
    rcx = v4936;

    // 0x14059536e: and r8, rbx
    r8 = t70;

    // 0x140595375: and r13, rbx
    r13 = t71;

    // 0x14059537f: mov r13, r9
    r13 = v5042;

    // 0x140595382: and r13, rbx
    r13 = t72;

    // 0x140595385: mov ebx, r9d
    rbx = t73;

    // 0x140595388: and ebx, 0x7ffff
    rbx = t74;

    // 0x14059538e: add ebx, ebx
    rbx = t75;

    // 0x140595390: and r9d, 0xfff80000
    r9 = t76;

    // 0x140595397: mov rdx, r13
    rdx = v5097;

    // 0x14059539a: shr rdx, 0x19
    rdx = t77;

    // 0x1405953a5: mov r8, rsi
    r8 = v4284;

    // 0x1405953a8: shr r8, 0x27
    r8 = t78;

    // 0x1405953af: add r8d, r15d
    r8 = t79;

    // 0x1405953d5: mov rcx, rdi
    rcx = v5218;

    // 0x1405953fd: lea eax, [rdx + r8]
    rax = t79;

    // 0x140595401: add eax, esi
    rax = t80;

    // 0x140595415: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5059;

    // 0x14059541d: seta r15b
    r15 = t81;

    // 0x14059543c: shr rdx, 0x26
    rdx = t82;

    // 0x140595440: sub eax, r8d
    rax = t83;

    // 0x140595443: lea edi, [rax + r15]
    rdi = t84;

    // 0x140595447: sub edi, r14d
    rdi = t85;

    // 0x14059544a: lea edi, [rdx + rdi*2]
    rdi = t86;

    // 0x140595452: add edi, ecx
    rdi = t87;

    // 0x140595454: and esi, edi
    rsi = t88;

    // 0x140595460: mov r8, qword ptr [rbp - 0xc0]
    r8 = v5077;

    // 0x14059546a: adc eax, r15d
    rax = t89;

    // 0x14059546d: sub eax, r14d
    rax = t90;

    // 0x140595473: lea r10, [r10 + r12]
    r10 = t91;

    // 0x140595477: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4624;

    // 0x14059547f: lea r8d, [rbx + r9*2]
    r8 = t92;

    // 0x140595483: sbb eax, esi
    rax = t93;

    // 0x140595485: add eax, ecx
    rax = t94;

    // 0x140595487: shl rax, 0xe
    rax = t95;

    // 0x14059548b: add rax, qword ptr [rbp - 0xc8]
    rax = t96;

    // 0x14059549c: add rax, rcx
    rax = t97;

    // 0x14059549f: shr r8d, 1
    r8 = t98;

    // 0x1405954ac: and rax, r12
    rax = t99;

    // 0x1405954b2: adc r8d, 0x1cf13f0
    r8 = t100;

    // 0x1405954b9: shl r8, 0x27
    r8 = t101;

    // 0x1405954bd: or r8, rax
    r8 = t102;

    // 0x1405954c0: mov rbx, r8
    rbx = v5543;

    // 0x1405954c7: mov rcx, r10
    rcx = v5454;

    // 0x1405954ce: mov r8, r10
    r8 = v5454;

    // 0x1405954de: add rdx, r10
    rdx = v5581;

    // 0x1405954e1: mov rax, rdx
    rax = v5583;

    // 0x140595506: mov r9, rdx
    r9 = v5583;

    // 0x140595546: mov r8, rax
    r8 = v5740;

    // 0x140595550: add r11, rcx
    r11 = t103;

    // 0x140595553: add r11, r8
    r11 = t104;

    // 0x140595556: sub r11, qword ptr [rbp - 0x10]
    r11 = t105;

    // 0x140595564: add r11, rdx
    r11 = t106;

    // 0x14059556a: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v5006;

    // 0x140595571: and rdx, r8
    rdx = t107;

    // 0x140595574: add rdx, rdx
    rdx = t108;

    // 0x140595577: mov rsi, rdx
    rsi = v5814;

    // 0x14059557a: mov rdx, r11
    rdx = v5790;

    // 0x14059557d: sub r11, rsi
    r11 = t109;

    // 0x140595583: and rdx, r12
    rdx = t110;

    // 0x140595586: mov r9, rax
    r9 = v5740;

    // 0x1405955a0: and eax, edi
    rax = t111;

    // 0x1405955a2: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v5169;

    // 0x1405955a9: add esi, r9d
    rsi = t112;

    // 0x1405955ac: add esi, dword ptr [rbp - 0xd8]
    rsi = t112;

    // 0x1405955b2: add esi, dword ptr [rbp - 0x70]
    rsi = t113;

    // 0x1405955b5: add esi, r10d
    rsi = t113;

    // 0x1405955b8: sub esi, dword ptr [rbp - 0x6c]
    rsi = t114;

    // 0x1405955bf: adc esi, r15d
    rsi = t115;

    // 0x1405955c2: sub esi, r14d
    rsi = t116;

    // 0x1405955c5: and r11, r12
    r11 = t117;

    // 0x1405955cb: sbb esi, eax
    rsi = t118;

    // 0x1405955cd: add esi, 0x1cca110
    rsi = t119;

    // 0x1405955d3: shl rsi, 0x27
    rsi = t120;

    // 0x1405955d7: or rsi, r11
    rsi = t121;

    // 0x1405955e4: mov rdi, rsi
    rdi = v6004;

    // 0x1405955e7: xor rdi, rdx
    rdi = t122;

    // 0x1405955ea: imul rdi, rdx
    rdi = t123;

    // 0x1405955ee: mov rcx, rdi
    rcx = v6022;

    // 0x1405955f1: shr rcx, 0x3c
    rcx = t124;

    // 0x1405955f5: mov rax, rdi
    rax = v6022;

    // 0x1405955f8: shr rax, 0x20
    rax = t125;

    // 0x1405955fc: shr rax, cl
    rax = t126;

    // 0x1405955ff: xor rax, rdi
    rax = t127;

    // 0x140595602: imul rax, rdx
    rax = t128;

    // 0x140595610: mov rdi, rsi
    rdi = v6004;

    // 0x140595613: xor rdi, rdx
    rdi = t129;

    // 0x140595616: imul rdi, rdx
    rdi = t130;

    // 0x14059561a: mov rcx, rdi
    rcx = v6073;

    // 0x14059561d: shr rcx, 0x3c
    rcx = t131;

    // 0x140595621: mov r8, rdi
    r8 = v6073;

    // 0x140595624: shr r8, 0x20
    r8 = t132;

    // 0x140595628: shr r8, cl
    r8 = t133;

    // 0x14059562b: xor r8, rdi
    r8 = t134;

    // 0x14059562e: imul r8, rdx
    r8 = t135;

    // 0x140595632: xor r8, rax
    r8 = t136;

    // 0x14059563f: xor rdi, r8
    rdi = t137;

    // 0x14059564c: mov r8, rsi
    r8 = v6004;

    // 0x14059564f: xor r8, rdx
    r8 = t138;

    // 0x140595652: imul r8, rdx
    r8 = t139;

    // 0x140595656: mov rcx, r8
    rcx = v6140;

    // 0x140595659: shr rcx, 0x3c
    rcx = t140;

    // 0x14059565d: mov r9, r8
    r9 = v6140;

    // 0x140595660: shr r9, 0x20
    r9 = t141;

    // 0x140595664: shr r9, cl
    r9 = t142;

    // 0x140595667: xor r9, r8
    r9 = t143;

    // 0x14059566a: imul r9, rdx
    r9 = t144;

    // 0x14059566e: xor r9, rax
    r9 = t145;

    // 0x14059567b: xor rcx, r9
    rcx = t146;

    // 0x140595680: or rcx, rdi
    rcx = t147;

    // 0x140595683: sete dl
    rdx = t148;

    // 0x140595690: xor rsi, rdi
    rsi = t149;

    // 0x140595693: imul rsi, rdi
    rsi = t150;

    // 0x140595697: mov rcx, rsi
    rcx = v6221;

    // 0x14059569a: shr rcx, 0x3c
    rcx = t151;

    // 0x14059569e: mov r8, rsi
    r8 = v6221;

    // 0x1405956a1: shr r8, 0x20
    r8 = t152;

    // 0x1405956a5: shr r8, cl
    r8 = t153;

    // 0x1405956a8: xor r8, rsi
    r8 = t154;

    // 0x1405956ab: imul r8, rdi
    r8 = t155;

    // 0x1405956af: xor r8, rax
    r8 = t156;

    // 0x1405956c1: sete cl
    rcx = t157;

    // 0x1405956c4: and ecx, edx
    rcx = t158;

    // 0x1405956d8: sub rax, rbx
    rax = t159;

    // 0x1405956e5: add rdx, rax
    rdx = t160;

    // 0x1405956e8: imul rdx, rcx
    rdx = t161;

    // 0x1405956fe: lea rsi, [rcx + rbx]
    rsi = t162;

    // 0x140595702: add rsi, rdx
    rsi = t163;

    // 0x140595705: imul rsi, qword ptr [rbp - 0x28]
    rsi = v6360;

    // 0x14059570f: mov rbx, qword ptr [rbp - 0x50]
    rbx = v2913;

    // 0x140595713: mov r13, rbx
    r13 = v6374;

    // 0x140595719: mov r9, rbx
    r9 = v6374;

    // 0x14059572a: mov rdi, r14
    rdi = v6401;

    // 0x140595738: mov rax, r8
    rax = v6414;

    // 0x140595746: add rax, r15
    rax = v6427;

    // 0x140595749: mov r12, rax
    r12 = v6431;

    // 0x14059574c: add rax, rdi
    rax = v6407;

    // 0x14059575c: mov r11, rax
    r11 = v6441;

    // 0x1405957c3: mov rax, r11
    rax = v6460;

    // 0x14059587c: sub rcx, rsi
    rcx = t164;

    // 0x14059587f: imul rcx, qword ptr [rbp - 0x78]
    rcx = v6933;

    // 0x140595884: add rsi, qword ptr [rbp - 0x30]
    rsi = t165;

    // 0x140595892: add rdx, rsi
    rdx = t166;

    // 0x140595895: add rdx, rcx
    rdx = t167;

    // 0x1405958a2: mov rax, qword ptr [rbp - 0x48]
    rax = v4722;

    // 0x1405958b4: mov rax, qword ptr [rbp - 0x18]
    rax = v5454;

    // 0x1405958b8: mov r9, rax
    r9 = v6988;

    // 0x1405958bb: xor r9, rdi
    r9 = v6986;

    // 0x1405958c2: mov rcx, r9
    rcx = v6999;

    // 0x1405958c9: mov r8, r9
    r8 = v6999;

    // 0x1405958dd: mov r10, rax
    r10 = v6988;

    // 0x1405958e0: xor r10, rsi
    r10 = v7028;

    // 0x1405958e7: mov rcx, r10
    rcx = v7039;

    // 0x1405958ee: mov rdx, r10
    rdx = v7039;

    // 0x140595920: mov r8, rax
    r8 = v6988;

    // 0x140595923: xor r8, rsi
    r8 = v7107;

    // 0x14059592a: mov rcx, r8
    rcx = v7118;

    // 0x140595931: mov r9, r8
    r9 = v7118;

    // 0x140595938: shr r9, cl
    r9 = v7133;

    // 0x14059595c: mov r9, rax
    r9 = v6988;

    // 0x14059595f: xor r9, r8
    r9 = v7174;

    // 0x140595966: mov rcx, r9
    rcx = v7185;

    // 0x14059596d: mov r10, r9
    r10 = v7185;

    // 0x1405959a0: mov r8, rax
    r8 = v6988;

    // 0x1405959a3: xor r8, rsi
    r8 = v7257;

    // 0x1405959aa: mov rcx, r8
    rcx = v7268;

    // 0x1405959b1: mov r10, r8
    r10 = v7268;

    // 0x1405959ea: mov r8, r13
    r8 = v7345;

    // 0x1405959ed: sub r8, r9
    r8 = v7347;

    // 0x1405959fa: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2913;

    // 0x1405959fe: xor rdi, rsi
    rdi = v7357;

    // 0x140595a05: mov rcx, rdi
    rcx = v7368;

    // 0x140595a0c: mov r15, rdi
    r15 = v7368;

    // 0x140595a16: imul r8, qword ptr [rbp - 0x38]
    r8 = v7349;

    // 0x140595a29: add r8, r9
    r8 = v7397;

    // 0x140595a2c: mov rcx, r15
    rcx = v7412;

    // 0x140595a49: mov rax, qword ptr [rbp - 0x120]
    rax = v3445;

    // 0x140595a57: mov rcx, rax
    rcx = v7458;

    // 0x140595a5e: mov r10, rax
    r10 = v7458;

    // 0x140595a6d: add rdi, r8
    rdi = v7419;

    // 0x140595a8b: imul r8, qword ptr [rbp - 0x98]
    r8 = v7519;

    // 0x140595ab0: mov r10, qword ptr [rbp - 0x80]
    r10 = v3730;

    // 0x140595ab4: xor r10, rsi
    r10 = t168;

    // 0x140595ab7: imul r10, rsi
    r10 = t169;

    // 0x140595abb: mov rcx, r10
    rcx = v7568;

    // 0x140595abe: shr rcx, 0x3c
    rcx = t170;

    // 0x140595ac2: mov r11, r10
    r11 = v7568;

    // 0x140595ac5: shr r11, 0x20
    r11 = t171;

    // 0x140595ac9: shr r11, cl
    r11 = t172;

    // 0x140595acc: xor r11, r10
    r11 = t173;

    // 0x140595acf: imul r11, rsi
    r11 = t174;

    // 0x140595ad3: xor r11, qword ptr [rbp - 0xf8]
    r11 = t175;

    // 0x140595ada: mov r12, qword ptr [rbp - 0xf0]
    r12 = v4013;

    // 0x140595ae5: lea rsi, [r8 + r9]
    rsi = v7527;

    // 0x140595aec: sub r11, rdi
    r11 = t176;

    // 0x140595aef: sub r11, r8
    r11 = t177;

    // 0x140595af2: sub r11, r9
    r11 = v7639;

    // 0x140595b02: imul rcx, qword ptr [rbp - 0xb0]
    rcx = v7657;

    // 0x140595b0a: sub r11, rcx
    r11 = t178;

    // 0x140595b17: add rdi, r11
    rdi = t179;

    // 0x140595b31: imul rdi, qword ptr [rbp - 0xa8]
    rdi = t180;

    // 0x140595b39: add rax, rdi
    rax = t181;

    // 0x140595b3c: mov r11, rax
    r11 = v7717;

    // 0x140595b43: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4271;

    // 0x140595b4a: mov esi, edx
    rsi = t182;

    // 0x140595b4c: and esi, 0xefeaa17c
    rsi = t183;

    // 0x140595b52: add rsi, rsi
    rsi = t184;

    // 0x140595b5f: add rdi, rdx
    rdi = t185;

    // 0x140595b62: mov r9, rdi
    r9 = v7761;

    // 0x140595b65: sub rdi, rsi
    rdi = t186;

    // 0x140595b68: mov rsi, rdx
    rsi = v7738;

    // 0x140595b75: and rsi, rcx
    rsi = t187;

    // 0x140595b78: and r9, rcx
    r9 = t188;

    // 0x140595b7b: mov r8, rdx
    r8 = v7738;

    // 0x140595b7e: shr r8, 0x22
    r8 = t189;

    // 0x140595b82: mov r10, rdx
    r10 = v7738;

    // 0x140595b85: shr r10, 0x21
    r10 = t190;

    // 0x140595b89: and r10d, 0x368a8b91
    r10 = t191;

    // 0x140595b93: adc r8d, 0
    r8 = t192;

    // 0x140595b97: and rdi, rcx
    rdi = t193;

    // 0x140595b9d: sbb r8d, r10d
    r8 = t194;

    // 0x140595ba0: add r8d, 0x3b4545c8
    r8 = t195;

    // 0x140595ba7: shl r8, 0x22
    r8 = t196;

    // 0x140595bab: or r8, rdi
    r8 = t197;

    // 0x140595bb8: mov rbx, qword ptr [rbp - 0x58]
    rbx = v3249;

    // 0x140595bcc: mov rcx, qword ptr [rbp - 0x100]
    rcx = v4245;

    // 0x140595bd3: sub rcx, r8
    rcx = t198;

    // 0x140595bd6: mov rax, qword ptr [rbp - 0x60]
    rax = v4114;

    // 0x140595bda: mov r10, r12
    r10 = v7615;

    // 0x140595bdd: or rax, r12
    rax = v7918;

    // 0x140595be0: imul rcx, rax
    rcx = v7910;

    // 0x140595be8: mov rsi, rdi
    rsi = v7900;

    // 0x140595beb: sub rsi, r8
    rsi = t199;

    // 0x140595bee: sub rsi, rcx
    rsi = t200;

    // 0x140595bf1: add rcx, r8
    rcx = t201;

    // 0x140595bf4: mov r14, qword ptr [rbp - 0x90]
    r14 = v4145;

    // 0x140595bfb: imul rsi, r14
    rsi = t202;

    // 0x140595bff: add rsi, rcx
    rsi = t203;

    // 0x140595c02: mov r12, qword ptr [rbp - 0xe8]
    r12 = v2673;

    // 0x140595c1f: mov r9, qword ptr [rbp - 0x110]
    r9 = v4341;

    // 0x140595c26: sub r9, rsi
    r9 = t204;

    // 0x140595c29: imul r9, rax
    r9 = v8019;

    // 0x140595c2d: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4322;

    // 0x140595c34: add rcx, rdx
    rcx = t205;

    // 0x140595c37: sub rcx, rsi
    rcx = t206;

    // 0x140595c3a: sub rcx, r9
    rcx = t207;

    // 0x140595c3d: mov r11, qword ptr [rbp - 0xb8]
    r11 = v2805;

    // 0x140595c44: add rsi, r11
    rsi = t208;

    // 0x140595c47: add rsi, r9
    rsi = t209;

    // 0x140595c54: add r9, rsi
    r9 = t210;

    // 0x140595c57: imul rcx, r14
    rcx = t211;

    // 0x140595c5b: add r9, rcx
    r9 = t212;

    // 0x140595c6d: imul rsi, qword ptr [rbp - 0x80]
    rsi = t213;

    // 0x140595c72: mov r14, qword ptr [rbp - 0x130]
    r14 = v4172;

    // 0x140595c79: imul rsi, r14
    rsi = t214;

    // 0x140595c7d: add rsi, qword ptr [rbp - 0x108]
    rsi = t215;

    // 0x140595c89: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6333;

    // 0x140595c8d: add rcx, qword ptr [rbp - 0x40]
    rcx = t216;

    // 0x140595c9b: imul r9, rcx
    r9 = t217;

    // 0x140595c9f: mov rcx, r10
    rcx = v7920;

    // 0x140595ca2: or rcx, qword ptr [rbp - 0x98]
    rcx = v4101;

    // 0x140595cc3: add r9, rsi
    r9 = t218;

    // 0x140595cc6: mov rax, qword ptr [rbp - 0x50]
    rax = v2913;

    // 0x140595cca: add rax, rsi
    rax = v8175;

    // 0x140595cd1: mov rdx, qword ptr [rbp - 0x150]
    rdx = v4083;

    // 0x140595cd8: imul r9, rdx
    r9 = v8183;

    // 0x140595cdc: sub rax, r9
    rax = t219;

    // 0x140595cdf: sub rsi, r9
    rsi = t220;

    // 0x140595ce2: add r9, r10
    r9 = t221;

    // 0x140595ce5: imul rax, rcx
    rax = v8215;

    // 0x140595ce9: mov r10, rcx
    r10 = v8157;

    // 0x140595cec: sub rsi, rax
    rsi = t222;

    // 0x140595cef: add r9, rax
    r9 = t223;

    // 0x140595cfc: add rax, r9
    rax = t224;

    // 0x140595cff: mov r9, qword ptr [rbp - 0x90]
    r9 = v4145;

    // 0x140595d06: imul rsi, r9
    rsi = t225;

    // 0x140595d0a: add rax, rsi
    rax = t226;

    // 0x140595d15: mov rax, qword ptr [rbp - 0x148]
    rax = v4217;

    // 0x140595d2d: mov sil, byte ptr [rbp - 1]
    rsi = t227;

    // 0x140595d31: or sil, bl
    rsi = t227;

    // 0x140595d34: and sil, al
    rsi = t228;

    // 0x140595d37: mov eax, esi
    rax = t229;

    // 0x140595d39: mov rsi, r11
    rsi = v8057;

    // 0x140595d3c: mov r11, qword ptr [rbp - 0x158]
    r11 = v4299;

    // 0x140595d43: sub rsi, r11
    rsi = t230;

    // 0x140595d49: or rax, r9
    rax = v8271;

    // 0x140595d4c: imul rax, rsi
    rax = t231;

    // 0x140595d50: add rax, r11
    rax = t232;

    // 0x140595d5b: mov rax, qword ptr [rbp - 0x88]
    rax = v4271;

    // 0x140595d62: sub rax, r8
    rax = t233;

    // 0x140595d65: imul rax, r14
    rax = t234;

    // 0x140595d69: add rax, r8
    rax = t235;

    // 0x140595d74: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5454;

    // 0x140595d78: mov rax, rcx
    rax = v8418;

    // 0x140595d92: add rsi, rcx
    rsi = v8431;

    // 0x140595dac: mov rsi, qword ptr [rbp - 0x160]
    rsi = v4286;

    // 0x140595db3: sub rsi, rcx
    rsi = t236;

    // 0x140595db6: imul rsi, qword ptr [rbp - 0x60]
    rsi = v8487;

    // 0x140595dbe: sub rdi, rsi
    rdi = t237;

    // 0x140595dc1: imul rdi, r9
    rdi = t238;

    // 0x140595dc5: add rdi, rsi
    rdi = t239;

    // 0x140595dc8: add rdi, rcx
    rdi = t240;

    // 0x140595df6: add rsi, rax
    rsi = v8562;

    // 0x140595e0b: imul rax, rdx
    rax = v8589;

    // 0x140595e16: imul r13, rdx
    r13 = v8595;

    // 0x140595e27: imul rsi, r10
    rsi = v8609;

    // 0x140595e3b: imul rdi, qword ptr [rbp - 0xb0]
    rdi = v8631;

    // 0x140595e53: imul r8, qword ptr [rbp - 0xa8]
    r8 = t241;

    // 0x140595e68: add rax, r8
    rax = t242;

    // 0x140595e75: add rdx, rax
    rdx = t243;

    // 0x140595e78: add rdx, qword ptr [rbp - 0x38]
    rdx = t244;

    // 0x140595e83: pop rbp
    rbp = v2057;

    // 0x140497d20: mov rsp, r12
    rsp = v7984;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7976;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8089;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8120;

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
    rax = v8277;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8296;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8366;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8399;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8527;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140497d30: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t245;
    *(uint8_t*)0x7fff001fee4e = t246;
    *(uint8_t*)0x7fff001fee4d = t247;
    *(uint8_t*)0x7fff001fee4c = t248;
    *(uint8_t*)0x7fff001fee4b = t249;
    *(uint8_t*)0x7fff001fee4a = t250;
    *(uint8_t*)0x7fff001fee49 = t251;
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
    *(uint8_t*)0x7fff001fee77 = t252;
    *(uint8_t*)0x7fff001fee76 = t253;
    *(uint8_t*)0x7fff001fee75 = t254;
    *(uint8_t*)0x7fff001fee74 = t255;
    *(uint8_t*)0x7fff001fee73 = t256;
    *(uint8_t*)0x7fff001fee72 = t257;
    *(uint8_t*)0x7fff001fee71 = t258;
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
    *(uint8_t*)0x7fff001fee97 = t259;
    *(uint8_t*)0x7fff001fee96 = t260;
    *(uint8_t*)0x7fff001fee95 = t261;
    *(uint8_t*)0x7fff001fee94 = t262;
    *(uint8_t*)0x7fff001fee93 = t263;
    *(uint8_t*)0x7fff001fee92 = t264;
    *(uint8_t*)0x7fff001fee91 = t265;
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
    *(uint8_t*)0x7fff001feecf = t266;
    *(uint8_t*)0x7fff001feece = t267;
    *(uint8_t*)0x7fff001feecd = t268;
    *(uint8_t*)0x7fff001feecc = t269;
    *(uint8_t*)0x7fff001feecb = t270;
    *(uint8_t*)0x7fff001feeca = t271;
    *(uint8_t*)0x7fff001feec9 = t272;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t273;
    *(uint8_t*)0x7fff001fee26 = t274;
    *(uint8_t*)0x7fff001fee25 = t275;
    *(uint8_t*)0x7fff001fee24 = t276;
    *(uint8_t*)0x7fff001fee23 = t277;
    *(uint8_t*)0x7fff001fee22 = t278;
    *(uint8_t*)0x7fff001fee21 = t279;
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
    *(uint8_t*)0x7fff001fef2f = t280;
    *(uint8_t*)0x7fff001fef2e = t281;
    *(uint8_t*)0x7fff001fef2d = t282;
    *(uint8_t*)0x7fff001fef2c = t283;
    *(uint8_t*)0x7fff001fef2b = t284;
    *(uint8_t*)0x7fff001fef2a = t285;
    *(uint8_t*)0x7fff001fef29 = t286;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t287;
    *(uint8_t*)0x7fff001fef3e = t288;
    *(uint8_t*)0x7fff001fef3d = t289;
    *(uint8_t*)0x7fff001fef3c = t290;
    *(uint8_t*)0x7fff001fef3b = t291;
    *(uint8_t*)0x7fff001fef3a = t292;
    *(uint8_t*)0x7fff001fef39 = t293;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t294;
    *(uint8_t*)0x7fff001fef46 = t295;
    *(uint8_t*)0x7fff001fef45 = t296;
    *(uint8_t*)0x7fff001fef44 = t297;
    *(uint8_t*)0x7fff001fef43 = t298;
    *(uint8_t*)0x7fff001fef42 = t299;
    *(uint8_t*)0x7fff001fef41 = t300;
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
    *(uint8_t*)0x7fff001fef67 = t301;
    *(uint8_t*)0x7fff001fef66 = t302;
    *(uint8_t*)0x7fff001fef65 = t303;
    *(uint8_t*)0x7fff001fef64 = t304;
    *(uint8_t*)0x7fff001fef63 = t305;
    *(uint8_t*)0x7fff001fef62 = t306;
    *(uint8_t*)0x7fff001fef61 = t307;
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
    *(uint8_t*)0x7fff001fef97 = t308;
    *(uint8_t*)0x7fff001fef96 = t309;
    *(uint8_t*)0x7fff001fef95 = t310;
    *(uint8_t*)0x7fff001fef94 = t311;
    *(uint8_t*)0x7fff001fef93 = t312;
    *(uint8_t*)0x7fff001fef92 = t313;
    *(uint8_t*)0x7fff001fef91 = t314;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t315;
    *(uint8_t*)0x7fff001fef9e = t316;
    *(uint8_t*)0x7fff001fef9d = t317;
    *(uint8_t*)0x7fff001fef9c = t318;
    *(uint8_t*)0x7fff001fef9b = t319;
    *(uint8_t*)0x7fff001fef9a = t320;
    *(uint8_t*)0x7fff001fef99 = t321;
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
    *(uint8_t*)0x7fff001fefb7 = t322;
    *(uint8_t*)0x7fff001fefb6 = t323;
    *(uint8_t*)0x7fff001fefb5 = t324;
    *(uint8_t*)0x7fff001fefb4 = t325;
    *(uint8_t*)0x7fff001fefb3 = t326;
    *(uint8_t*)0x7fff001fefb2 = t327;
    *(uint8_t*)0x7fff001fefb1 = t328;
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

    // 0x1403cf678: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141c28643: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141c28651: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141c28666: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0xf3;
    *(uint8_t*)0x7fff001fefe6 = 0x2b;
    *(uint8_t*)0x7fff001fefe5 = 0x24;
    *(uint8_t*)0x7fff001fefe4 = 0xc;
    *(uint8_t*)0x7fff001fefe3 = 0xed;
    *(uint8_t*)0x7fff001fefe2 = 0xcf;
    *(uint8_t*)0x7fff001fefe1 = 0xd8;
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x140594c1e: push rbp
    *(uint8_t*)0x7fff001fee37 = t301;
    *(uint8_t*)0x7fff001fee36 = t302;
    *(uint8_t*)0x7fff001fee35 = t303;
    *(uint8_t*)0x7fff001fee34 = t304;
    *(uint8_t*)0x7fff001fee33 = t305;
    *(uint8_t*)0x7fff001fee32 = t306;
    *(uint8_t*)0x7fff001fee31 = t307;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140594c50: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t329;
    *(uint8_t*)0x7fff001fed7e = t330;
    *(uint8_t*)0x7fff001fed7d = t331;
    *(uint8_t*)0x7fff001fed7c = t332;
    *(uint8_t*)0x7fff001fed7b = t333;
    *(uint8_t*)0x7fff001fed7a = t334;
    *(uint8_t*)0x7fff001fed79 = t335;
    *(uint64_t*)0x7fff001fed78 = v2805;

    // 0x140594c71: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x46627f0df32fd447;

    // 0x140594c74: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x140594c84: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x46627f0df32fd448;

    // 0x140594c9a: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x8c8d63f219428f7e;

    // 0x140594cb6: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x8c8d63f219428f7d;

    // 0x140594cc5: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2936;

    // 0x140594cd3: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t336;
    *(uint8_t*)0x7fff001fee26 = t337;
    *(uint8_t*)0x7fff001fee25 = t338;
    *(uint8_t*)0x7fff001fee24 = t339;
    *(uint8_t*)0x7fff001fee23 = t340;
    *(uint8_t*)0x7fff001fee22 = t341;
    *(uint8_t*)0x7fff001fee21 = t342;
    *(uint64_t*)0x7fff001fee20 = v2961;

    // 0x140594ce4: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2982;

    // 0x140594cf5: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x10038441ea0383b6;

    // 0x140594d71: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v2913;

    // 0x140594d94: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x11;
    *(uint8_t*)0x7fff001fecf6 = 0x47;
    *(uint8_t*)0x7fff001fecf5 = 0xf8;
    *(uint8_t*)0x7fff001fecf4 = 0xf;
    *(uint8_t*)0x7fff001fecf3 = 0x3e;
    *(uint8_t*)0x7fff001fecf2 = 0xce;
    *(uint8_t*)0x7fff001fecf1 = 0xd7;
    *(uint64_t*)0x7fff001fecf0 = v3066;

    // 0x140594db6: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3228;

    // 0x140594dc0: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v2911;

    // 0x140594dc7: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3262;

    // 0x140594e0f: cmp r11, rdx
    *(bytes<0>*)<sym> = 0xeaafed82a9e4799b;

    // 0x140594e1f: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3372;

    // 0x140594e96: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x60;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x4;
    *(uint64_t*)0x7fff001fed10 = v3445;

    // 0x140594ecc: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0xc0;
    *(uint8_t*)0x7fff001fed0e = 0x1f;
    *(uint8_t*)0x7fff001fed0d = 0x77;
    *(uint8_t*)0x7fff001fed0c = 0x88;
    *(uint8_t*)0x7fff001fed0b = 0xa0;
    *(uint8_t*)0x7fff001fed0a = 0x5f;
    *(uint8_t*)0x7fff001fed09 = 0x87;
    *(uint64_t*)0x7fff001fed08 = v3494;

    // 0x140594f22: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0xf3;
    *(uint8_t*)0x7fff001fedde = 0x2b;
    *(uint8_t*)0x7fff001feddd = 0x24;
    *(uint8_t*)0x7fff001feddc = 0xc;
    *(uint8_t*)0x7fff001feddb = 0xed;
    *(uint8_t*)0x7fff001fedda = 0xcf;
    *(uint8_t*)0x7fff001fedd9 = 0xd8;
    *(uint64_t*)0x7fff001fedd8 = v3249;

    // 0x140594f29: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v2934;

    // 0x140594f38: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x140594fd8: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = t343;
    *(uint8_t*)0x7fff001fed3e = t344;
    *(uint8_t*)0x7fff001fed3d = t345;
    *(uint8_t*)0x7fff001fed3c = t346;
    *(uint8_t*)0x7fff001fed3b = t347;
    *(uint8_t*)0x7fff001fed3a = t348;
    *(uint8_t*)0x7fff001fed39 = t349;
    *(uint64_t*)0x7fff001fed38 = v3779;

    // 0x140594fec: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = t350;
    *(uint8_t*)0x7fff001fedb6 = t351;
    *(uint8_t*)0x7fff001fedb5 = t352;
    *(uint8_t*)0x7fff001fedb4 = t353;
    *(uint8_t*)0x7fff001fedb3 = t354;
    *(uint8_t*)0x7fff001fedb2 = t355;
    *(uint8_t*)0x7fff001fedb1 = t356;
    *(uint64_t*)0x7fff001fedb0 = v3730;

    // 0x140595031: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4013;

    // 0x140595038: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3017;

    // 0x14059504d: and ecx, r13d
    *(bytes<0>*)<sym> = t357;

    // 0x140595050: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t358;
    *(uint8_t*)0x7fff001fed8e = t359;
    *(uint8_t*)0x7fff001fed8d = t360;
    *(uint8_t*)0x7fff001fed8c = t361;
    *(uint8_t*)0x7fff001fed8b = t362;
    *(uint8_t*)0x7fff001fed8a = t363;
    *(uint8_t*)0x7fff001fed89 = t364;
    *(uint64_t*)0x7fff001fed88 = v4063;

    // 0x14059505f: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4083;

    // 0x140595069: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4101;

    // 0x140595073: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v4114;

    // 0x14059507a: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4132;

    // 0x140595084: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t365;
    *(uint8_t*)0x7fff001feda6 = t366;
    *(uint8_t*)0x7fff001feda5 = t367;
    *(uint8_t*)0x7fff001feda4 = t368;
    *(uint8_t*)0x7fff001feda3 = t369;
    *(uint8_t*)0x7fff001feda2 = t370;
    *(uint8_t*)0x7fff001feda1 = t371;
    *(uint64_t*)0x7fff001feda0 = v4145;

    // 0x140595094: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = t372;
    *(uint8_t*)0x7fff001fed06 = t373;
    *(uint8_t*)0x7fff001fed05 = t374;
    *(uint8_t*)0x7fff001fed04 = t375;
    *(uint8_t*)0x7fff001fed03 = t376;
    *(uint8_t*)0x7fff001fed02 = t377;
    *(uint8_t*)0x7fff001fed01 = t378;
    *(uint64_t*)0x7fff001fed00 = v4172;

    // 0x1405950b6: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v2673;

    // 0x1405950c6: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t379;
    *(uint8_t*)0x7fff001fecee = t380;
    *(uint8_t*)0x7fff001feced = t381;
    *(uint8_t*)0x7fff001fecec = t382;
    *(uint8_t*)0x7fff001feceb = t383;
    *(uint8_t*)0x7fff001fecea = t384;
    *(uint8_t*)0x7fff001fece9 = t385;
    *(uint64_t*)0x7fff001fece8 = v4217;

    // 0x1405950d1: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0xae;
    *(uint8_t*)0x7fff001fed96 = 0xed;
    *(uint8_t*)0x7fff001fed95 = 0x57;
    *(uint8_t*)0x7fff001fed94 = 0x60;
    *(uint8_t*)0x7fff001fed93 = 0x22;
    *(uint8_t*)0x7fff001fed92 = 0x5e;
    *(uint8_t*)0x7fff001fed91 = 0xca;
    *(uint64_t*)0x7fff001fed90 = v4232;

    // 0x1405950dd: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t386;
    *(uint8_t*)0x7fff001fed36 = t387;
    *(uint8_t*)0x7fff001fed35 = t388;
    *(uint8_t*)0x7fff001fed34 = t389;
    *(uint8_t*)0x7fff001fed33 = t390;
    *(uint8_t*)0x7fff001fed32 = t391;
    *(uint8_t*)0x7fff001fed31 = t392;
    *(uint64_t*)0x7fff001fed30 = v4245;

    // 0x1405950ec: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x40;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x3d;
    *(uint64_t*)0x7fff001fecf8 = v4258;

    // 0x1405950fb: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t393;
    *(uint8_t*)0x7fff001fedae = t394;
    *(uint8_t*)0x7fff001fedad = t395;
    *(uint8_t*)0x7fff001fedac = t396;
    *(uint8_t*)0x7fff001fedab = t397;
    *(uint8_t*)0x7fff001fedaa = t398;
    *(uint8_t*)0x7fff001feda9 = t399;
    *(uint64_t*)0x7fff001feda8 = v4271;

    // 0x140595112: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t400;
    *(uint8_t*)0x7fff001fecd6 = t401;
    *(uint8_t*)0x7fff001fecd5 = t402;
    *(uint8_t*)0x7fff001fecd4 = t403;
    *(uint8_t*)0x7fff001fecd3 = t404;
    *(uint8_t*)0x7fff001fecd2 = t405;
    *(uint8_t*)0x7fff001fecd1 = t406;
    *(uint64_t*)0x7fff001fecd0 = v4286;

    // 0x140595121: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0xc1;
    *(uint8_t*)0x7fff001fecde = 0xb3;
    *(uint8_t*)0x7fff001fecdd = 0x47;
    *(uint8_t*)0x7fff001fecdc = 0x17;
    *(uint8_t*)0x7fff001fecdb = 0x97;
    *(uint8_t*)0x7fff001fecda = 0x17;
    *(uint8_t*)0x7fff001fecd9 = 0x99;
    *(uint64_t*)0x7fff001fecd8 = v4299;

    // 0x140595150: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t407;
    *(uint8_t*)0x7fff001fed1e = t408;
    *(uint8_t*)0x7fff001fed1d = t409;
    *(uint8_t*)0x7fff001fed1c = t410;
    *(uint8_t*)0x7fff001fed1b = t411;
    *(uint8_t*)0x7fff001fed1a = t412;
    *(uint8_t*)0x7fff001fed19 = t413;
    *(uint64_t*)0x7fff001fed18 = v4322;

    // 0x14059515a: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t414;
    *(uint8_t*)0x7fff001fed26 = t415;
    *(uint8_t*)0x7fff001fed25 = t416;
    *(uint8_t*)0x7fff001fed24 = t417;
    *(uint8_t*)0x7fff001fed23 = t418;
    *(uint8_t*)0x7fff001fed22 = t419;
    *(uint8_t*)0x7fff001fed21 = t420;
    *(uint64_t*)0x7fff001fed20 = v4341;

    // 0x140595182: cmp rdx, rcx
    *(bytes<0>*)<sym> = v4373;

    // 0x1405951b6: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = t421;
    *(uint8_t*)0x7fff001fed2e = t422;
    *(uint8_t*)0x7fff001fed2d = t423;
    *(uint8_t*)0x7fff001fed2c = t424;
    *(uint8_t*)0x7fff001fed2b = t425;
    *(uint8_t*)0x7fff001fed2a = t426;
    *(uint8_t*)0x7fff001fed29 = t427;
    *(uint64_t*)0x7fff001fed28 = v4441;

    // 0x1405951dc: cmp rbx, r11
    *(bytes<0>*)<sym> = t428;

    // 0x1405951df: adc r12d, 0
    *(bytes<0>*)<sym> = t429;

    // 0x1405951fe: cmp r10, rcx
    *(bytes<0>*)<sym> = v4524;

    // 0x14059523f: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = t430;
    *(uint8_t*)0x7fff001fedf6 = t431;
    *(uint8_t*)0x7fff001fedf5 = t432;
    *(uint8_t*)0x7fff001fedf4 = t433;
    *(uint8_t*)0x7fff001fedf3 = t434;
    *(uint8_t*)0x7fff001fedf2 = t435;
    *(uint8_t*)0x7fff001fedf1 = t436;
    *(uint64_t*)0x7fff001fedf0 = v4624;

    // 0x140595287: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x86;
    *(uint8_t*)0x7fff001fedee = 0x35;
    *(uint8_t*)0x7fff001feded = 0x6c;
    *(uint8_t*)0x7fff001fedec = 0xbc;
    *(uint8_t*)0x7fff001fedeb = 0xcd;
    *(uint8_t*)0x7fff001fedea = 0xd8;
    *(uint8_t*)0x7fff001fede9 = 0x12;
    *(uint64_t*)0x7fff001fede8 = v4722;

    // 0x14059529b: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x4f;
    *(uint8_t*)0x7fff001fee06 = 0x4a;
    *(uint8_t*)0x7fff001fee05 = 0xf0;
    *(uint8_t*)0x7fff001fee04 = 0x6a;
    *(uint8_t*)0x7fff001fee03 = 0xd4;
    *(uint8_t*)0x7fff001fee02 = 0x8a;
    *(uint8_t*)0x7fff001fee01 = 0xc6;
    *(uint64_t*)0x7fff001fee00 = v4750;

    // 0x1405952a8: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t437;
    *(uint8_t*)0x7fff001fee1e = t438;
    *(uint8_t*)0x7fff001fee1d = t439;
    *(uint8_t*)0x7fff001fee1c = t440;
    *(uint8_t*)0x7fff001fee1b = t441;
    *(uint8_t*)0x7fff001fee1a = t442;
    *(uint8_t*)0x7fff001fee19 = t443;
    *(uint64_t*)0x7fff001fee18 = v4773;

    // 0x1405952c6: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140595331: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v4965;

    // 0x140595355: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t444;
    *(uint8_t*)0x7fff001fed56 = t445;
    *(uint8_t*)0x7fff001fed55 = t446;
    *(uint8_t*)0x7fff001fed54 = t447;
    *(uint8_t*)0x7fff001fed53 = t448;
    *(uint8_t*)0x7fff001fed52 = t449;
    *(uint8_t*)0x7fff001fed51 = t450;
    *(uint64_t*)0x7fff001fed50 = v5006;

    // 0x140595371: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t451;
    *(uint8_t*)0x7fff001fee16 = t452;
    *(uint8_t*)0x7fff001fee15 = t453;
    *(uint8_t*)0x7fff001fee14 = t454;
    *(uint8_t*)0x7fff001fee13 = t455;
    *(uint8_t*)0x7fff001fee12 = t456;
    *(uint8_t*)0x7fff001fee11 = t457;
    *(uint64_t*)0x7fff001fee10 = v5059;

    // 0x140595378: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = t458;
    *(uint8_t*)0x7fff001fed76 = t459;
    *(uint8_t*)0x7fff001fed75 = t460;
    *(uint8_t*)0x7fff001fed74 = t461;
    *(uint8_t*)0x7fff001fed73 = t462;
    *(uint8_t*)0x7fff001fed72 = t463;
    *(uint8_t*)0x7fff001fed71 = t464;
    *(uint64_t*)0x7fff001fed70 = v5077;

    // 0x140595385: mov ebx, r9d
    *(bytes<0>*)<sym> = t465;

    // 0x140595388: and ebx, 0x7ffff
    *(bytes<0>*)<sym> = t466;

    // 0x14059538e: add ebx, ebx
    *(bytes<0>*)<sym> = t467;

    // 0x140595390: and r9d, 0xfff80000
    *(bytes<0>*)<sym> = t468;

    // 0x14059539e: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t469;
    *(uint8_t*)0x7fff001fed6e = t470;
    *(uint8_t*)0x7fff001fed6d = t471;
    *(uint8_t*)0x7fff001fed6c = t472;
    *(uint8_t*)0x7fff001fed6b = t473;
    *(uint8_t*)0x7fff001fed6a = t474;
    *(uint8_t*)0x7fff001fed69 = t475;
    *(uint64_t*)0x7fff001fed68 = v5134;

    // 0x1405953af: add r8d, r15d
    *(bytes<0>*)<sym> = t476;

    // 0x1405953b2: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t477;
    *(uint8_t*)0x7fff001fed66 = t478;
    *(uint8_t*)0x7fff001fed65 = t479;
    *(uint8_t*)0x7fff001fed64 = t480;
    *(uint8_t*)0x7fff001fed63 = t481;
    *(uint8_t*)0x7fff001fed62 = t482;
    *(uint8_t*)0x7fff001fed61 = t483;
    *(uint64_t*)0x7fff001fed60 = v5169;

    // 0x1405953bb: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xffffffca1a000000;

    // 0x1405953c1: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5203;

    // 0x1405953e7: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0xffffffb5e630ec0f;

    // 0x1405953ef: mov dword ptr [rbp - 0x70], eax
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint8_t*)0x7fff001fedc0 = 0x1;
    *(uint32_t*)0x7fff001fedc0 = 0x1;

    // 0x140595401: add eax, esi
    *(bytes<0>*)<sym> = t484;

    // 0x14059540e: mov dword ptr [rbp - 0x6c], r14d
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x91;
    *(uint8_t*)0x7fff001fedc5 = 0x40;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint32_t*)0x7fff001fedc4 = 0x914000;

    // 0x140595419: cmp qword ptr [rbp - 0x18], rdx
    *(bytes<0>*)<sym> = t485;

    // 0x140595435: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x373bff77fe;

    // 0x140595440: sub eax, r8d
    *(bytes<0>*)<sym> = t486;

    // 0x140595443: lea edi, [rax + r15]
    *(bytes<0>*)<sym> = t487;

    // 0x140595447: sub edi, r14d
    *(bytes<0>*)<sym> = t488;

    // 0x14059544a: lea edi, [rdx + rdi*2]
    *(bytes<0>*)<sym> = t489;

    // 0x140595452: add edi, ecx
    *(bytes<0>*)<sym> = t490;

    // 0x140595454: and esi, edi
    *(bytes<0>*)<sym> = t491;

    // 0x140595467: cmp r8, rdx
    *(bytes<0>*)<sym> = t492;

    // 0x14059546a: adc eax, r15d
    *(bytes<0>*)<sym> = t493;

    // 0x14059546d: sub eax, r14d
    *(bytes<0>*)<sym> = t494;

    // 0x140595470: cmp r8, r13
    *(bytes<0>*)<sym> = t495;

    // 0x14059547f: lea r8d, [rbx + r9*2]
    *(bytes<0>*)<sym> = t496;

    // 0x140595483: sbb eax, esi
    *(bytes<0>*)<sym> = t497;

    // 0x140595485: add eax, ecx
    *(bytes<0>*)<sym> = t498;

    // 0x14059549f: shr r8d, 1
    *(bytes<0>*)<sym> = t499;

    // 0x1405954af: cmp rax, rcx
    *(bytes<0>*)<sym> = t500;

    // 0x1405954b2: adc r8d, 0x1cf13f0
    *(bytes<0>*)<sym> = t501;

    // 0x1405954c3: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5454;

    // 0x1405954e7: cmp rax, r8
    *(bytes<0>*)<sym> = v5593;

    // 0x140595531: cmp r10, r9
    *(bytes<0>*)<sym> = 0x1000000000;

    // 0x14059558f: cmp rcx, r8
    *(bytes<0>*)<sym> = 0xffffffaa8e560000;

    // 0x1405955a0: and eax, edi
    *(bytes<0>*)<sym> = t502;

    // 0x1405955a9: add esi, r9d
    *(bytes<0>*)<sym> = t503;

    // 0x1405955b2: add esi, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t504;

    // 0x1405955b8: sub esi, dword ptr [rbp - 0x6c]
    *(bytes<0>*)<sym> = t505;

    // 0x1405955bb: cmp rdx, qword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t506;

    // 0x1405955bf: adc esi, r15d
    *(bytes<0>*)<sym> = t507;

    // 0x1405955c2: sub esi, r14d
    *(bytes<0>*)<sym> = t508;

    // 0x1405955c8: cmp rdx, r11
    *(bytes<0>*)<sym> = t509;

    // 0x1405955cb: sbb esi, eax
    *(bytes<0>*)<sym> = t510;

    // 0x1405955cd: add esi, 0x1cca110
    *(bytes<0>*)<sym> = t511;

    // 0x1405956be: cmp r8, rax
    *(bytes<0>*)<sym> = t512;

    // 0x1405956c4: and ecx, edx
    *(bytes<0>*)<sym> = t513;

    // 0x1405956d4: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = t514;
    *(uint8_t*)0x7fff001fedf6 = t515;
    *(uint8_t*)0x7fff001fedf5 = t516;
    *(uint8_t*)0x7fff001fedf4 = t517;
    *(uint8_t*)0x7fff001fedf3 = t518;
    *(uint8_t*)0x7fff001fedf2 = t519;
    *(uint8_t*)0x7fff001fedf1 = t520;
    *(uint64_t*)0x7fff001fedf0 = v5550;

    // 0x1405956ec: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t521;
    *(uint8_t*)0x7fff001fee26 = t522;
    *(uint8_t*)0x7fff001fee25 = t523;
    *(uint8_t*)0x7fff001fee24 = t524;
    *(uint8_t*)0x7fff001fee23 = t525;
    *(uint8_t*)0x7fff001fee22 = t526;
    *(uint8_t*)0x7fff001fee21 = t527;
    *(uint64_t*)0x7fff001fee20 = v6333;

    // 0x140595788: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140595790: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405957cd: cmp r15, r12
    *(bytes<0>*)<sym> = v6427;

    // 0x1405957d4: cmp r11, r12
    *(bytes<0>*)<sym> = v6460;

    // 0x14059582d: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140595833: test r15d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140595843: test r9d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14059584b: cmp r11d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140595875: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x84;
    *(uint8_t*)0x7fff001fee0e = 0x3e;
    *(uint8_t*)0x7fff001fee0d = 0x5;
    *(uint8_t*)0x7fff001fee0c = 0x99;
    *(uint8_t*)0x7fff001fee0b = 0x25;
    *(uint8_t*)0x7fff001fee0a = 0xcd;
    *(uint8_t*)0x7fff001fee09 = 0x80;
    *(uint64_t*)0x7fff001fee08 = v6907;

    // 0x1405958a6: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001ff00f = t528;
    *(uint8_t*)0x7fff001ff00e = t529;
    *(uint8_t*)0x7fff001ff00d = t530;
    *(uint8_t*)0x7fff001ff00c = t531;
    *(uint8_t*)0x7fff001ff00b = t532;
    *(uint8_t*)0x7fff001ff00a = t533;
    *(uint8_t*)0x7fff001ff009 = t534;
    *(uint64_t*)0x7fff001ff008 = v6963;

    // 0x1405959d2: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x268616ef2ff558c4;

    // 0x140595b3f: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t535;
    *(uint8_t*)0x7fff001fedfe = t536;
    *(uint8_t*)0x7fff001fedfd = t537;
    *(uint8_t*)0x7fff001fedfc = t538;
    *(uint8_t*)0x7fff001fedfb = t539;
    *(uint8_t*)0x7fff001fedfa = t540;
    *(uint8_t*)0x7fff001fedf9 = t541;
    *(uint64_t*)0x7fff001fedf8 = v7717;

    // 0x140595b4a: mov esi, edx
    *(bytes<0>*)<sym> = t542;

    // 0x140595b4c: and esi, 0xefeaa17c
    *(bytes<0>*)<sym> = t543;

    // 0x140595b89: and r10d, 0x368a8b91
    *(bytes<0>*)<sym> = t544;

    // 0x140595b90: cmp r9, rsi
    *(bytes<0>*)<sym> = t545;

    // 0x140595b93: adc r8d, 0
    *(bytes<0>*)<sym> = t546;

    // 0x140595b9a: cmp r9, rdi
    *(bytes<0>*)<sym> = t547;

    // 0x140595b9d: sbb r8d, r10d
    *(bytes<0>*)<sym> = t548;

    // 0x140595ba0: add r8d, 0x3b4545c8
    *(bytes<0>*)<sym> = t549;

    // 0x140595be4: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7922;

    // 0x140595c09: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = t550;
    *(uint8_t*)0x7fff001fee46 = t551;
    *(uint8_t*)0x7fff001fee45 = t552;
    *(uint8_t*)0x7fff001fee44 = t553;
    *(uint8_t*)0x7fff001fee43 = t554;
    *(uint8_t*)0x7fff001fee42 = t555;
    *(uint8_t*)0x7fff001fee41 = t556;
    *(uint64_t*)0x7fff001fee40 = v7725;

    // 0x140595c0d: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t557;
    *(uint8_t*)0x7fff001fee4e = t558;
    *(uint8_t*)0x7fff001fee4d = t559;
    *(uint8_t*)0x7fff001fee4c = t560;
    *(uint8_t*)0x7fff001fee4b = t561;
    *(uint8_t*)0x7fff001fee4a = t562;
    *(uint8_t*)0x7fff001fee49 = t563;
    *(uint64_t*)0x7fff001fee48 = v7976;

    // 0x140595c5e: mov qword ptr [r12 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t564;
    *(uint8_t*)0x7fff001fee76 = t565;
    *(uint8_t*)0x7fff001fee75 = t566;
    *(uint8_t*)0x7fff001fee74 = t567;
    *(uint8_t*)0x7fff001fee73 = t568;
    *(uint8_t*)0x7fff001fee72 = t569;
    *(uint8_t*)0x7fff001fee71 = t570;
    *(uint64_t*)0x7fff001fee70 = v8089;

    // 0x140595c84: mov qword ptr [r12 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t571;
    *(uint8_t*)0x7fff001fee96 = t572;
    *(uint8_t*)0x7fff001fee95 = t573;
    *(uint8_t*)0x7fff001fee94 = t574;
    *(uint8_t*)0x7fff001fee93 = t575;
    *(uint8_t*)0x7fff001fee92 = t576;
    *(uint8_t*)0x7fff001fee91 = t577;
    *(uint64_t*)0x7fff001fee90 = v8120;

    // 0x140595d0d: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t578;
    *(uint8_t*)0x7fff001fef36 = t579;
    *(uint8_t*)0x7fff001fef35 = t580;
    *(uint8_t*)0x7fff001fef34 = t581;
    *(uint8_t*)0x7fff001fef33 = t582;
    *(uint8_t*)0x7fff001fef32 = t583;
    *(uint8_t*)0x7fff001fef31 = t584;
    *(uint64_t*)0x7fff001fef30 = v8277;

    // 0x140595d1c: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t585;
    *(uint8_t*)0x7fff001fef46 = t586;
    *(uint8_t*)0x7fff001fef45 = t587;
    *(uint8_t*)0x7fff001fef44 = t588;
    *(uint8_t*)0x7fff001fef43 = t589;
    *(uint8_t*)0x7fff001fef42 = t590;
    *(uint8_t*)0x7fff001fef41 = t591;
    *(uint64_t*)0x7fff001fef40 = v8296;

    // 0x140595d37: mov eax, esi
    *(bytes<0>*)<sym> = t592;

    // 0x140595d53: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t593;
    *(uint8_t*)0x7fff001fef66 = t594;
    *(uint8_t*)0x7fff001fef65 = t595;
    *(uint8_t*)0x7fff001fef64 = t596;
    *(uint8_t*)0x7fff001fef63 = t597;
    *(uint8_t*)0x7fff001fef62 = t598;
    *(uint8_t*)0x7fff001fef61 = t599;
    *(uint64_t*)0x7fff001fef60 = v8366;

    // 0x140595d6c: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t600;
    *(uint8_t*)0x7fff001fef96 = t601;
    *(uint8_t*)0x7fff001fef95 = t602;
    *(uint8_t*)0x7fff001fef94 = t603;
    *(uint8_t*)0x7fff001fef93 = t604;
    *(uint8_t*)0x7fff001fef92 = t605;
    *(uint8_t*)0x7fff001fef91 = t606;
    *(uint64_t*)0x7fff001fef90 = v8399;

    // 0x140595d9c: cmp rsi, rax
    *(bytes<0>*)<sym> = v8441;

    // 0x140595dcb: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t607;
    *(uint8_t*)0x7fff001fefb6 = t608;
    *(uint8_t*)0x7fff001fefb5 = t609;
    *(uint8_t*)0x7fff001fefb4 = t610;
    *(uint8_t*)0x7fff001fefb3 = t611;
    *(uint8_t*)0x7fff001fefb2 = t612;
    *(uint8_t*)0x7fff001fefb1 = t613;
    *(uint64_t*)0x7fff001fefb0 = v8527;

    // 0x140595df9: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = 0x7d;
    *(uint8_t*)0x7fff001fefde = 0xb2;
    *(uint8_t*)0x7fff001fefdd = 0xc4;
    *(uint8_t*)0x7fff001fefdc = 0xb0;
    *(uint8_t*)0x7fff001fefdb = 0xbc;
    *(uint8_t*)0x7fff001fefda = 0xa3;
    *(uint8_t*)0x7fff001fefd9 = 0xe9;
    *(uint64_t*)0x7fff001fefd8 = v8570;

    // 0x140497d23: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0x7d;
    *(uint64_t*)0x7fff001fee38 = 0x140497d28;

    // 0x140497d30: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0x7d;
    *(uint64_t*)0x7fff001feff8 = 0x140497d34;

    // 0x843e059925cd8064: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t614;
    *(uint8_t*)0x843e059925cd8064 = t614;

    // 0x843e059925cd8066: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t615;
    *(uint8_t*)0x843e059925cd8064 = t615;

    // 0x843e059925cd8068: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t616;
    *(uint8_t*)0x843e059925cd8064 = t616;

    // 0x843e059925cd806a: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t617;
    *(uint8_t*)0x843e059925cd8064 = t617;

    // 0x843e059925cd806c: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t618;
    *(uint8_t*)0x843e059925cd8064 = t618;

    // 0x843e059925cd806e: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t619;
    *(uint8_t*)0x843e059925cd8064 = t619;

    // 0x843e059925cd8070: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t620;
    *(uint8_t*)0x843e059925cd8064 = t620;

    // 0x843e059925cd8072: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t621;
    *(uint8_t*)0x843e059925cd8064 = t621;

    // 0x843e059925cd8074: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t622;
    *(uint8_t*)0x843e059925cd8064 = t622;

    // 0x843e059925cd8076: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t623;
    *(uint8_t*)0x843e059925cd8064 = t623;

    // 0x843e059925cd8078: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t624;
    *(uint8_t*)0x843e059925cd8064 = t624;

    // 0x843e059925cd807a: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t625;
    *(uint8_t*)0x843e059925cd8064 = t625;

    // 0x843e059925cd807c: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t626;
    *(uint8_t*)0x843e059925cd8064 = t626;

    // 0x843e059925cd807e: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t627;
    *(uint8_t*)0x843e059925cd8064 = t627;

    // 0x843e059925cd8080: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t628;
    *(uint8_t*)0x843e059925cd8064 = t628;

    // 0x843e059925cd8082: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t629;
    *(uint8_t*)0x843e059925cd8064 = t629;

    // 0x843e059925cd8084: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t630;
    *(uint8_t*)0x843e059925cd8064 = t630;

    // 0x843e059925cd8086: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t631;
    *(uint8_t*)0x843e059925cd8064 = t631;

    // 0x843e059925cd8088: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t632;
    *(uint8_t*)0x843e059925cd8064 = t632;

    // 0x843e059925cd808a: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t633;
    *(uint8_t*)0x843e059925cd8064 = t633;

    // 0x843e059925cd808c: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t634;
    *(uint8_t*)0x843e059925cd8064 = t634;

    // 0x843e059925cd808e: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t635;
    *(uint8_t*)0x843e059925cd8064 = t635;

    // 0x843e059925cd8090: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t636;
    *(uint8_t*)0x843e059925cd8064 = t636;

    // 0x843e059925cd8092: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t637;
    *(uint8_t*)0x843e059925cd8064 = t637;

    // 0x843e059925cd8094: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t638;
    *(uint8_t*)0x843e059925cd8064 = t638;

    // 0x843e059925cd8096: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t639;
    *(uint8_t*)0x843e059925cd8064 = t639;

    // 0x843e059925cd8098: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t640;
    *(uint8_t*)0x843e059925cd8064 = t640;

    // 0x843e059925cd809a: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t641;
    *(uint8_t*)0x843e059925cd8064 = t641;

    // 0x843e059925cd809c: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t642;
    *(uint8_t*)0x843e059925cd8064 = t642;

    // 0x843e059925cd809e: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t643;
    *(uint8_t*)0x843e059925cd8064 = t643;

    // 0x843e059925cd80a0: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t644;
    *(uint8_t*)0x843e059925cd8064 = t644;

    // 0x843e059925cd80a2: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t645;
    *(uint8_t*)0x843e059925cd8064 = t645;

    // 0x843e059925cd80a4: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t646;
    *(uint8_t*)0x843e059925cd8064 = t646;

    // 0x843e059925cd80a6: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t647;
    *(uint8_t*)0x843e059925cd8064 = t647;

    // 0x843e059925cd80a8: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t648;
    *(uint8_t*)0x843e059925cd8064 = t648;

    // 0x843e059925cd80aa: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t649;
    *(uint8_t*)0x843e059925cd8064 = t649;

    // 0x843e059925cd80ac: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t650;
    *(uint8_t*)0x843e059925cd8064 = t650;

    // 0x843e059925cd80ae: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t651;
    *(uint8_t*)0x843e059925cd8064 = t651;

    // 0x843e059925cd80b0: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t652;
    *(uint8_t*)0x843e059925cd8064 = t652;

    // 0x843e059925cd80b2: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t653;
    *(uint8_t*)0x843e059925cd8064 = t653;

    // 0x843e059925cd80b4: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t654;
    *(uint8_t*)0x843e059925cd8064 = t654;

    // 0x843e059925cd80b6: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t655;
    *(uint8_t*)0x843e059925cd8064 = t655;

    // 0x843e059925cd80b8: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t656;
    *(uint8_t*)0x843e059925cd8064 = t656;
```
