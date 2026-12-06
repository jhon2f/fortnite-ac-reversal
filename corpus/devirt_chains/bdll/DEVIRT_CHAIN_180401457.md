# Devirtualized pseudocode — chain bdll_180401457

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180401457` |
| seed | `0x28cf1c2db6e60e81` |
| insns_emulated | `3621` |
| expected_insns | `891` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf8d9d311a5808b24` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 899 |
| raw mem_writes | 6461 |
| stmts after lifting | 2230 |
| constant-only writes before fold | 1118 |
| constant-only writes after fold  | 1118 |
| byte-stores coalesced | 122 |
| stmts killed by DCE | 562 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.59 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xf8d9d311a5808b26
```

## CSE common sub-expressions

```
    t1 = (v3516 ^ v3514)
    t2 = (v3518 * v3514)
    t3 = (v3529 >> 0x3c)
    t4 = (v3538 >> 0x20)
    t5 = (v3540 >> (zext<64>(extract<7:0>(v3531)) & 0x3f))
    t6 = (v3547 ^ v3525)
    t7 = (v3572 * v3514)
    t8 = (v3585 ^ v3583)
    t9 = (v3587 * v3583)
   t10 = (v3598 >> 0x3c)
   t11 = (v3607 >> 0x20)
   t12 = (v3609 >> (zext<64>(extract<7:0>(v3600)) & 0x3f))
   t13 = (v3616 ^ v3594)
   t14 = (v3623 * v3583)
   t15 = (v3630 ^ v3579)
   t16 = (v3679 ^ v3672)
   t17 = concat(0x0, ((v3693 == 0) ? 0x1 : 0x0))
   t18 = (v3710 ^ v3708)
   t19 = (v3712 * v3708)
   t20 = (v3723 >> 0x3c)
   t21 = (v3732 >> 0x20)
   t22 = (v3734 >> (zext<64>(extract<7:0>(v3725)) & 0x3f))
   t23 = (v3741 ^ v3719)
   t24 = (v3748 * v3708)
   t25 = (v3755 ^ v3579)
   t26 = (v3766 ^ v3759)
   t27 = concat(0x0, ((v3780 == 0) ? 0x1 : 0x0))
   t28 = (v3797 ^ v3795)
   t29 = (v3810 * v3795)
   t30 = (v3821 >> 0x3c)
   t31 = (v3830 >> 0x20)
   t32 = (v3832 >> (zext<64>(extract<7:0>(v3823)) & 0x3f))
   t33 = (v3839 ^ v3817)
   t34 = (v3846 * v3795)
   t35 = (v3853 ^ v3579)
   t36 = (v3864 ^ v3857)
   t37 = concat(0x0, ((v3878 == 0) ? 0x1 : 0x0))
   t38 = (v3775 | v3688)
   t39 = (v3893 | v3873)
   t40 = concat(0x0, ((v3905 == 1) ? 0x1 : 0x0))
   t41 = (v3512 ^ v4134)
   t42 = (v4136 * v4134)
   t43 = (v4147 >> 0x3c)
   t44 = (v4156 >> 0x20)
   t45 = (v4158 >> (zext<64>(extract<7:0>(v4149)) & 0x3f))
   t46 = zext<?>(v4172)
   t47 = (v4165 ^ v4143)
   t48 = (v4191 * v4134)
   t49 = (v4198 ^ v3579)
   t50 = (v4228 - v4220)
   t51 = (v4238 + v4230)
   t52 = (v4240 * v4173)
   t53 = (v4248 + v4220)
   t54 = (v4469 - v4252)
   t55 = (v4675 - v4252)
   t56 = (v4682 - v4496)
   t57 = (v4711 + v4690)
   t58 = (v4725 ^ v4721)
   t59 = (v4727 * v4721)
   t60 = (v4738 >> 0x3c)
   t61 = (v4747 >> 0x20)
   t62 = (v4749 >> (zext<64>(extract<7:0>(v4740)) & 0x3f))
   t63 = (v4765 ^ v4763)
   t64 = (v4767 * v4763)
   t65 = (v4778 >> 0x3c)
   t66 = (v4787 >> 0x20)
   t67 = (v4789 >> (zext<64>(extract<7:0>(v4780)) & 0x3f))
   t68 = (v4756 ^ v4734)
   t69 = (v4803 * v4721)
   t70 = (v4796 ^ v4774)
   t71 = (v4814 * v4763)
   t72 = (v4821 ^ v4810)
   t73 = (v4832 ^ v4825)
   t74 = (v4843 ^ v4841)
   t75 = (v4845 * v4841)
   t76 = (v4856 >> 0x3c)
   t77 = (v4865 >> 0x20)
   t78 = (v4867 >> (zext<64>(extract<7:0>(v4858)) & 0x3f))
   t79 = (v4874 ^ v4852)
   t80 = (v4881 * v4841)
   t81 = (v4888 ^ v4810)
   t82 = (v4899 ^ v4892)
   t83 = (v4923 + v4252)
   t84 = (v4933 - v4925)
   t85 = (v4901 | v4834)
   t86 = concat(0xcba226, ((v4965 == 1) ? 0x1 : 0x0))
   t87 = (v4971 ^ v4969)
   t88 = (v4973 * v4969)
   t89 = (v4984 >> 0x3c)
   t90 = (v4993 >> 0x20)
   t91 = (v4995 >> (zext<64>(extract<7:0>(v4986)) & 0x3f))
   t92 = (v5002 ^ v4980)
   t93 = (v5033 * v4969)
   t94 = (v5040 ^ v4810)
   t95 = concat(0x0, ((v5059 == 1) ? 0x1 : 0x0))
   t96 = (v4723 ^ v5076)
   t97 = (v5078 * v5076)
   t98 = (v5089 >> 0x3c)
   t99 = (v5098 >> 0x20)
  t100 = (v5100 >> (zext<64>(extract<7:0>(v5091)) & 0x3f))
  t101 = (v5107 ^ v5085)
  t102 = (v5114 * v5076)
  t103 = (v5121 ^ v4810)
  t104 = (v5143 - v4252)
  t105 = (v5145 - v4496)
  t106 = (v5177 + v5169)
  t107 = (v4925 + v3918)
  t108 = (v5203 + v5195)
  t109 = (v5251 - v5255)
  t110 = (v5265 + v5257)
  t111 = (v5283 - v5255)
  t112 = (v5287 - v5277)
  t113 = (v5303 + v5295)
  t114 = (v5305 * v5313)
  t115 = (v5315 + v5277)
  t116 = (v5319 + v5255)
  t117 = -(v5319)
  t118 = (v5386 + v5376)
  t119 = zext<?>(v5404)
  t120 = zext<?>(v5412)
  t121 = (v5425 - v5255)
  t122 = (v5439 | v5313)
  t123 = (v5446 * v5429)
  t124 = (v5427 + v5464)
  t125 = zext<?>(v5509)
  t126 = zext<?>(v5512)
  t127 = zext<?>(v5520)
  t128 = (v5507 >> 0x1d)
  t129 = zext<?>(v5542)
  t130 = zext<?>(v5545)
  t131 = zext<?>(v5562)
  t132 = zext<?>(v5565)
  t133 = concat(0x0, (((~(v5582) & ~(v5586)) == 1) ? 0x1 : 0x0))
  t134 = concat(0x0, (((~(v5599) & ~(v5603)) == 1) ? 0x1 : 0x0))
  t135 = zext<?>(v5607)
  t136 = zext<?>(v5618)
  t137 = zext<?>(v5626)
  t138 = zext<?>(v5635)
  t139 = zext<?>(v5644)
  t140 = (v5636 << 0x1d)
  t141 = (v5666 >> 0x3a)
  t142 = concat(0x0, extract<7:0>(v5668))
  t143 = concat(extract<63:8>(v5546), (((~(v5695) & ~(v5699)) == 1) ? 0x1 : 0x0))
  t144 = zext<?>(v5703)
  t145 = concat(extract<63:8>(v5704), ((v5717 == 1) ? 0x1 : 0x0))
  t146 = concat(0x0, ((((~(v5582) & ~(v5586)) == 1) ? 0x1 : 0x0) & ((v5717 == 1) ? 0x1 : 0x0)))
  t147 = concat(0x0, (((((~(v5582) & ~(v5586)) == 1) ? 0x1 : 0x0) & ((v5717 == 1) ? 0x1 : 0x0)) | (((~(v5695) & ~(v5699)) == 1) ? 0x1 : 0x0)))
  t148 = concat(extract<63:8>(v5743), (((~(v5737) & ~(v5741)) == 1) ? 0x1 : 0x0))
  t149 = zext<?>(v5771)
  t150 = zext<?>(v5780)
  t151 = concat(extract<63:8>(v5619), ((v5794 == 1) ? 0x1 : 0x0))
  t152 = concat(0x0, (extract<7:0>(v5668) + (((((~(v5582) & ~(v5586)) == 1) ? 0x1 : 0x0) & ((v5717 == 1) ? 0x1 : 0x0)) | (((~(v5695) & ~(v5699)) == 1) ? 0x1 : 0x0))))
  t153 = concat(0x0, ((((~(v5599) & ~(v5603)) == 1) ? 0x1 : 0x0) & ((v5794 == 1) ? 0x1 : 0x0)))
  t154 = concat(0x0, (((((~(v5599) & ~(v5603)) == 1) ? 0x1 : 0x0) & ((v5794 == 1) ? 0x1 : 0x0)) | (((~(v5737) & ~(v5741)) == 1) ? 0x1 : 0x0)))
  t155 = concat(0x0, ((((((~(v5599) & ~(v5603)) == 1) ? 0x1 : 0x0) & ((v5794 == 1) ? 0x1 : 0x0)) | (((~(v5737) & ~(v5741)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v5668)))
  t156 = concat(0x0, ((extract<7:0>(v5668) + (((((~(v5582) & ~(v5586)) == 1) ? 0x1 : 0x0) & ((v5717 == 1) ? 0x1 : 0x0)) | (((~(v5695) & ~(v5699)) == 1) ? 0x1 : 0x0))) - ((((((~(v5599) & ~(v5603)) == 1) ? 0x1 : 0x0) & ((v5794 == 1) ? 0x1 : 0x0)) | (((~(v5737) & ~(v5741)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v5668))))
  t157 = (v5844 & v5659)
  t158 = zext<?>(v5854)
  t159 = (v5855 << 0x3a)
  t160 = (v5846 - v5864)
  t161 = (v5866 + v5857)
  t162 = (v5464 + v5884)
  t163 = (v5429 - v5888)
  t164 = (v5904 * v3512)
  t165 = (v5906 - v5864)
  t166 = (v5922 - v5884)
  t167 = (v5884 + v5864)
  t168 = (v5989 * v5981)
  t169 = (v5997 - v5991)
  t170 = (v5981 - v5991)
  t171 = (v6021 + v6029)
  t172 = (v6013 - v6029)
  t173 = (v6101 - v6105)
  t174 = (v6115 + v6105)
  t175 = (v6127 * v6119)
  t176 = (v6133 * v6119)
  t177 = (v6103 - v6139)
  t178 = (v6129 - v6167)
  t179 = (v6135 - v6167)
  t180 = (v6189 - v6185)
  t181 = (v6197 * v6205)
  t182 = (v6215 - v6167)
  t183 = (v6222 - v6185)
  t184 = (v6232 - v6207)
  t185 = (v6248 + v6240)
  t186 = (v6230 + v6185)
  t187 = (v6141 - v6260)
  t188 = (v6258 + v6207)
  t189 = (v6268 - v6207)
  t190 = (v6276 + v6294)
  t191 = (v6284 - v6294)
  t192 = (v6370 * v6372)
  t193 = (v6372 - v6406)
  t194 = (v6416 * v6408)
  t195 = (v6418 + v6406)
  t196 = -(v6422)
  t197 = (v6418 + v6432)
  t198 = (v6408 - v6436)
  t199 = (v6374 - v6422)
  t200 = (v6464 - v6432)
  t201 = (v6432 + v6422)
  t202 = (v6519 * v6406)
  t203 = (v6680 - v6673)
  t204 = (v6690 + v6682)
  t205 = (v6702 | v6704)
  t206 = (v6715 | v6706)
  t207 = concat(0x0, (((v3780 == 0) ? 0x1 : 0x0) | ((v3693 == 0) ? 0x1 : 0x0)))
  t208 = concat(0x0, (((v3878 == 0) ? 0x1 : 0x0) | (((v3780 == 0) ? 0x1 : 0x0) | ((v3693 == 0) ? 0x1 : 0x0))))
  t209 = concat(0x0, ((((v3878 == 0) ? 0x1 : 0x0) | (((v3780 == 0) ? 0x1 : 0x0) | ((v3693 == 0) ? 0x1 : 0x0))) & 0x32))
  t210 = zext<?>(v6773)
  t211 = (v6774 | v6646)
  t212 = (v6776 * v6692)
  t213 = (v6789 + v6783)
  t214 = (v6744 | v6816)
  t215 = (v6839 * v6832)
  t216 = (v6845 + v6841)
  t217 = (v6900 - v6892)
  t218 = (v6910 + v6902)
  t219 = (v6912 * v6920)
  t220 = (v6892 + v6922)
  t221 = (v6930 - v6926)
  t222 = (v6940 - v6928)
  t223 = (v6942 - v6922)
  t224 = (v6974 + v6972)
  t225 = (v6984 + v6922)
  t226 = (v7008 + v7000)
  t227 = (v7114 * v6920)
  t228 = (v7104 - v7122)
  t229 = (v7134 + v7126)
  t230 = (v7126 - v7144)
  t231 = (v7156 + v7148)
  t232 = (v7178 + v7170)
  t233 = (v7200 + v7192)
  t234 = (v7222 + v7122)
  t235 = (v7230 + v7144)
  t236 = (v7270 + v7262)
  t237 = (v7272 + v5228)
  t238 = (v7490 * v7488)
  t239 = (v7496 >> 0x20)
  t240 = (v7505 >> 0x3c)
  t241 = zext<?>(v7516)
  t242 = (v7514 >> (zext<64>(extract<7:0>(v7507)) & 0x3f))
  t243 = (v7519 ^ v7492)
  t244 = (v7526 * v7488)
  t245 = (v7533 ^ v7486)
  t246 = (v7484 << 0x9)
  t247 = (v7544 | v7320)
  t248 = zext<?>(v7559)
  t249 = (v7498 >> (zext<64>(extract<7:0>(v7507)) & 0x3f))
  t250 = (v7492 ^ v7562)
  t251 = (v7569 * v7488)
  t252 = (v7576 ^ v7486)
  t253 = (v7587 * v7537)
  t254 = -(v7589)
  t255 = (v7605 * v7537)
  t256 = -(v7607)
  t257 = (v7623 * v7537)
  t258 = -(v7625)
  t259 = (v7641 * v7537)
  t260 = -(v7643)
  t261 = (v7659 * v7580)
  t262 = (v7665 ^ v7486)
  t263 = (v7667 ^ v7661)
  t264 = (v7681 * v7537)
  t265 = (v7687 - v7683)
  t266 = extract<63:56>(v2059)
  t267 = extract<55:48>(v2059)
  t268 = extract<47:40>(v2059)
  t269 = extract<39:32>(v2059)
  t270 = extract<31:24>(v2059)
  t271 = extract<23:16>(v2059)
  t272 = extract<15:8>(v2059)
  t273 = extract<63:56>(v2050)
  t274 = extract<55:48>(v2050)
  t275 = extract<47:40>(v2050)
  t276 = extract<39:32>(v2050)
  t277 = extract<31:24>(v2050)
  t278 = extract<23:16>(v2050)
  t279 = extract<15:8>(v2050)
  t280 = extract<63:56>(v2056)
  t281 = extract<55:48>(v2056)
  t282 = extract<47:40>(v2056)
  t283 = extract<39:32>(v2056)
  t284 = extract<31:24>(v2056)
  t285 = extract<23:16>(v2056)
  t286 = extract<15:8>(v2056)
  t287 = extract<63:56>(v2048)
  t288 = extract<55:48>(v2048)
  t289 = extract<47:40>(v2048)
  t290 = extract<39:32>(v2048)
  t291 = extract<31:24>(v2048)
  t292 = extract<23:16>(v2048)
  t293 = extract<15:8>(v2048)
  t294 = extract<63:56>(v2049)
  t295 = extract<55:48>(v2049)
  t296 = extract<47:40>(v2049)
  t297 = extract<39:32>(v2049)
  t298 = extract<31:24>(v2049)
  t299 = extract<23:16>(v2049)
  t300 = extract<15:8>(v2049)
  t301 = extract<63:56>(v2055)
  t302 = extract<55:48>(v2055)
  t303 = extract<47:40>(v2055)
  t304 = extract<39:32>(v2055)
  t305 = extract<31:24>(v2055)
  t306 = extract<23:16>(v2055)
  t307 = extract<15:8>(v2055)
  t308 = extract<63:56>(v2054)
  t309 = extract<55:48>(v2054)
  t310 = extract<47:40>(v2054)
  t311 = extract<39:32>(v2054)
  t312 = extract<31:24>(v2054)
  t313 = extract<23:16>(v2054)
  t314 = extract<15:8>(v2054)
  t315 = extract<63:56>(v2051)
  t316 = extract<55:48>(v2051)
  t317 = extract<47:40>(v2051)
  t318 = extract<39:32>(v2051)
  t319 = extract<31:24>(v2051)
  t320 = extract<23:16>(v2051)
  t321 = extract<15:8>(v2051)
  t322 = extract<63:56>(v2247)
  t323 = extract<55:48>(v2247)
  t324 = extract<47:40>(v2247)
  t325 = extract<39:32>(v2247)
  t326 = extract<31:24>(v2247)
  t327 = extract<23:16>(v2247)
  t328 = extract<15:8>(v2247)
  t329 = extract<63:56>(v2058)
  t330 = extract<55:48>(v2058)
  t331 = extract<47:40>(v2058)
  t332 = extract<39:32>(v2058)
  t333 = extract<31:24>(v2058)
  t334 = extract<23:16>(v2058)
  t335 = extract<15:8>(v2058)
  t336 = extract<63:56>(v2053)
  t337 = extract<55:48>(v2053)
  t338 = extract<47:40>(v2053)
  t339 = extract<39:32>(v2053)
  t340 = extract<31:24>(v2053)
  t341 = extract<23:16>(v2053)
  t342 = extract<15:8>(v2053)
  t343 = extract<63:56>(v2057)
  t344 = extract<55:48>(v2057)
  t345 = extract<47:40>(v2057)
  t346 = extract<39:32>(v2057)
  t347 = extract<31:24>(v2057)
  t348 = extract<23:16>(v2057)
  t349 = extract<15:8>(v2057)
  t350 = extract<63:56>(v3512)
  t351 = extract<55:48>(v3512)
  t352 = extract<47:40>(v3512)
  t353 = extract<39:32>(v3512)
  t354 = extract<31:24>(v3512)
  t355 = extract<23:16>(v3512)
  t356 = extract<15:8>(v3512)
  t357 = extract<63:56>(v3931)
  t358 = extract<55:48>(v3931)
  t359 = extract<47:40>(v3931)
  t360 = extract<39:32>(v3931)
  t361 = extract<31:24>(v3931)
  t362 = extract<23:16>(v3931)
  t363 = extract<15:8>(v3931)
  t364 = extract<63:56>(v3957)
  t365 = extract<55:48>(v3957)
  t366 = extract<47:40>(v3957)
  t367 = extract<39:32>(v3957)
  t368 = extract<31:24>(v3957)
  t369 = extract<23:16>(v3957)
  t370 = extract<15:8>(v3957)
  t371 = extract<63:56>(v3970)
  t372 = extract<55:48>(v3970)
  t373 = extract<47:40>(v3970)
  t374 = extract<39:32>(v3970)
  t375 = extract<31:24>(v3970)
  t376 = extract<23:16>(v3970)
  t377 = extract<15:8>(v3970)
  t378 = extract<63:56>(v3996)
  t379 = extract<55:48>(v3996)
  t380 = extract<47:40>(v3996)
  t381 = extract<39:32>(v3996)
  t382 = extract<31:24>(v3996)
  t383 = extract<23:16>(v3996)
  t384 = extract<15:8>(v3996)
  t385 = extract<63:56>(v4009)
  t386 = extract<55:48>(v4009)
  t387 = extract<47:40>(v4009)
  t388 = extract<39:32>(v4009)
  t389 = extract<31:24>(v4009)
  t390 = extract<23:16>(v4009)
  t391 = extract<15:8>(v4009)
  t392 = extract<63:56>(v4022)
  t393 = extract<55:48>(v4022)
  t394 = extract<47:40>(v4022)
  t395 = extract<39:32>(v4022)
  t396 = extract<31:24>(v4022)
  t397 = extract<23:16>(v4022)
  t398 = extract<15:8>(v4022)
  t399 = extract<63:56>(v4035)
  t400 = extract<55:48>(v4035)
  t401 = extract<47:40>(v4035)
  t402 = extract<39:32>(v4035)
  t403 = extract<31:24>(v4035)
  t404 = extract<23:16>(v4035)
  t405 = extract<15:8>(v4035)
  t406 = extract<63:56>(v4048)
  t407 = extract<55:48>(v4048)
  t408 = extract<47:40>(v4048)
  t409 = extract<39:32>(v4048)
  t410 = extract<31:24>(v4048)
  t411 = extract<23:16>(v4048)
  t412 = extract<15:8>(v4048)
  t413 = extract<63:56>(v4061)
  t414 = extract<55:48>(v4061)
  t415 = extract<47:40>(v4061)
  t416 = extract<39:32>(v4061)
  t417 = extract<31:24>(v4061)
  t418 = extract<23:16>(v4061)
  t419 = extract<15:8>(v4061)
  t420 = (extract<31:0>(v4132) & 0x1)
  t421 = extract<63:56>(v4173)
  t422 = extract<55:48>(v4173)
  t423 = extract<47:40>(v4173)
  t424 = extract<39:32>(v4173)
  t425 = extract<31:24>(v4172)
  t426 = extract<23:16>(v4172)
  t427 = extract<15:8>(v4172)
  t428 = extract<63:56>(v4202)
  t429 = extract<55:48>(v4202)
  t430 = extract<47:40>(v4202)
  t431 = extract<39:32>(v4202)
  t432 = extract<31:24>(v4202)
  t433 = extract<23:16>(v4202)
  t434 = extract<15:8>(v4202)
  t435 = extract<63:56>(v4496)
  t436 = extract<55:48>(v4496)
  t437 = extract<47:40>(v4496)
  t438 = extract<39:32>(v4496)
  t439 = extract<31:24>(v4496)
  t440 = extract<23:16>(v4496)
  t441 = extract<15:8>(v4496)
  t442 = extract<63:56>(v5013)
  t443 = extract<55:48>(v5013)
  t444 = extract<47:40>(v5013)
  t445 = extract<39:32>(v5013)
  t446 = extract<31:24>(v5013)
  t447 = extract<23:16>(v5013)
  t448 = extract<15:8>(v5013)
  t449 = (v5044 - v5051)
  t450 = extract<63:56>(v5125)
  t451 = extract<55:48>(v5125)
  t452 = extract<47:40>(v5125)
  t453 = extract<39:32>(v5125)
  t454 = extract<31:24>(v5125)
  t455 = extract<23:16>(v5125)
  t456 = extract<15:8>(v5125)
  t457 = extract<63:56>(v5228)
  t458 = extract<55:48>(v5228)
  t459 = extract<47:40>(v5228)
  t460 = extract<39:32>(v5228)
  t461 = extract<31:24>(v5228)
  t462 = extract<23:16>(v5228)
  t463 = extract<15:8>(v5228)
  t464 = extract<31:0>(v5402)
  t465 = extract<63:56>(v5446)
  t466 = extract<55:48>(v5446)
  t467 = extract<47:40>(v5446)
  t468 = extract<39:32>(v5446)
  t469 = extract<31:24>(v5446)
  t470 = extract<23:16>(v5446)
  t471 = extract<15:8>(v5446)
  t472 = extract<63:56>(v5468)
  t473 = extract<55:48>(v5468)
  t474 = extract<47:40>(v5468)
  t475 = extract<39:32>(v5468)
  t476 = extract<31:24>(v5468)
  t477 = extract<23:16>(v5468)
  t478 = extract<15:8>(v5468)
  t479 = extract<31:0>(v5507)
  t480 = (v5509 & 0x1fffffff)
  t481 = (v5412 & 0x1fffffff)
  t482 = extract<31:0>(v5535)
  t483 = (v5542 & 0x1fffffff)
  t484 = (v5512 - v5520)
  t485 = -(v5520)
  t486 = (v5562 + extract<31:0>(v5588))
  t487 = (v5607 & 0x1fffffff)
  t488 = (v5607 - v5565)
  t489 = (v5626 - extract<31:0>(v5605))
  t490 = (0x1fffffff & v5635)
  t491 = (v5545 - v5618)
  t492 = extract<31:0>(v5588)
  t493 = (v5703 & 0x1fffffff)
  t494 = (v5644 - v5618)
  t495 = extract<63:56>(v5743)
  t496 = extract<55:48>(v5743)
  t497 = extract<47:40>(v5743)
  t498 = extract<39:32>(v5743)
  t499 = extract<31:24>(v5743)
  t500 = extract<23:16>(v5743)
  t501 = extract<15:8>(v5743)
  t502 = extract<63:56>(v5390)
  t503 = extract<55:48>(v5390)
  t504 = extract<47:40>(v5390)
  t505 = extract<39:32>(v5390)
  t506 = extract<31:24>(v5390)
  t507 = extract<23:16>(v5390)
  t508 = extract<15:8>(v5390)
  t509 = (v5565 + extract<31:0>(v5605))
  t510 = -(v5771)
  t511 = (v5780 & 0x1fffffff)
  t512 = ((extract<7:0>(v5668) + (((((~(v5582) & ~(v5586)) == 1) ? 0x1 : 0x0) & ((v5717 == 1) ? 0x1 : 0x0)) | (((~(v5695) & ~(v5699)) == 1) ? 0x1 : 0x0))) - ((((((~(v5599) & ~(v5603)) == 1) ? 0x1 : 0x0) & ((v5794 == 1) ? 0x1 : 0x0)) | (((~(v5737) & ~(v5741)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v5668)))
  t513 = zext<?>(v5853)
  t514 = extract<63:56>(v5958)
  t515 = extract<55:48>(v5958)
  t516 = extract<47:40>(v5958)
  t517 = extract<39:32>(v5958)
  t518 = extract<31:24>(v5958)
  t519 = extract<23:16>(v5958)
  t520 = extract<15:8>(v5958)
  t521 = extract<63:56>(v6055)
  t522 = extract<55:48>(v6055)
  t523 = extract<47:40>(v6055)
  t524 = extract<39:32>(v6055)
  t525 = extract<31:24>(v6055)
  t526 = extract<23:16>(v6055)
  t527 = extract<15:8>(v6055)
  t528 = extract<63:56>(v6318)
  t529 = extract<55:48>(v6318)
  t530 = extract<47:40>(v6318)
  t531 = extract<39:32>(v6318)
  t532 = extract<31:24>(v6318)
  t533 = extract<23:16>(v6318)
  t534 = extract<15:8>(v6318)
  t535 = extract<63:56>(v6500)
  t536 = extract<55:48>(v6500)
  t537 = extract<47:40>(v6500)
  t538 = extract<39:32>(v6500)
  t539 = extract<31:24>(v6500)
  t540 = extract<23:16>(v6500)
  t541 = extract<15:8>(v6500)
  t542 = extract<63:56>(v6529)
  t543 = extract<55:48>(v6529)
  t544 = extract<47:40>(v6529)
  t545 = extract<39:32>(v6529)
  t546 = extract<31:24>(v6529)
  t547 = extract<23:16>(v6529)
  t548 = extract<15:8>(v6529)
  t549 = ((((v3878 == 0) ? 0x1 : 0x0) | (((v3780 == 0) ? 0x1 : 0x0) | ((v3693 == 0) ? 0x1 : 0x0))) & 0x32)
  t550 = zext<?>(v6772)
  t551 = extract<63:56>(v6797)
  t552 = extract<55:48>(v6797)
  t553 = extract<47:40>(v6797)
  t554 = extract<39:32>(v6797)
  t555 = extract<31:24>(v6797)
  t556 = extract<23:16>(v6797)
  t557 = extract<15:8>(v6797)
  t558 = extract<63:56>(v7024)
  t559 = extract<55:48>(v7024)
  t560 = extract<47:40>(v7024)
  t561 = extract<39:32>(v7024)
  t562 = extract<31:24>(v7024)
  t563 = extract<23:16>(v7024)
  t564 = extract<15:8>(v7024)
  t565 = extract<63:56>(v7336)
  t566 = extract<55:48>(v7336)
  t567 = extract<47:40>(v7336)
  t568 = extract<39:32>(v7336)
  t569 = extract<31:24>(v7336)
  t570 = extract<23:16>(v7336)
  t571 = extract<15:8>(v7336)
  t572 = extract<63:56>(v7340)
  t573 = extract<55:48>(v7340)
  t574 = extract<47:40>(v7340)
  t575 = extract<39:32>(v7340)
  t576 = extract<31:24>(v7340)
  t577 = extract<23:16>(v7340)
  t578 = extract<15:8>(v7340)
  t579 = extract<63:56>(v7360)
  t580 = extract<55:48>(v7360)
  t581 = extract<47:40>(v7360)
  t582 = extract<39:32>(v7360)
  t583 = extract<31:24>(v7360)
  t584 = extract<23:16>(v7360)
  t585 = extract<15:8>(v7360)
  t586 = extract<63:56>(v7356)
  t587 = extract<55:48>(v7356)
  t588 = extract<47:40>(v7356)
  t589 = extract<39:32>(v7356)
  t590 = extract<31:24>(v7356)
  t591 = extract<23:16>(v7356)
  t592 = extract<15:8>(v7356)
  t593 = extract<63:56>(v7314)
  t594 = extract<55:48>(v7314)
  t595 = extract<47:40>(v7314)
  t596 = extract<39:32>(v7314)
  t597 = extract<31:24>(v7314)
  t598 = extract<23:16>(v7314)
  t599 = extract<15:8>(v7314)
  t600 = extract<63:56>(v7348)
  t601 = extract<55:48>(v7348)
  t602 = extract<47:40>(v7348)
  t603 = extract<39:32>(v7348)
  t604 = extract<31:24>(v7348)
  t605 = extract<23:16>(v7348)
  t606 = extract<15:8>(v7348)
  t607 = extract<31:0>(v7507)
  t608 = extract<7:0>(v7683)
  t609 = (0x2 * extract<7:0>(v7683))
  t610 = (0x3 * extract<7:0>(v7683))
  t611 = (0x4 * extract<7:0>(v7683))
  t612 = (0x5 * extract<7:0>(v7683))
  t613 = (0x6 * extract<7:0>(v7683))
  t614 = (0x7 * extract<7:0>(v7683))
  t615 = (0x8 * extract<7:0>(v7683))
  t616 = (0x9 * extract<7:0>(v7683))
  t617 = (0xa * extract<7:0>(v7683))
  t618 = (0xb * extract<7:0>(v7683))
  t619 = (0xc * extract<7:0>(v7683))
  t620 = (0xd * extract<7:0>(v7683))
  t621 = (0xe * extract<7:0>(v7683))
  t622 = (0xf * extract<7:0>(v7683))
  t623 = (0x10 * extract<7:0>(v7683))
  t624 = (0x11 * extract<7:0>(v7683))
  t625 = (0x12 * extract<7:0>(v7683))
  t626 = (0x13 * extract<7:0>(v7683))
  t627 = (0x14 * extract<7:0>(v7683))
  t628 = (0x15 * extract<7:0>(v7683))
  t629 = (0x16 * extract<7:0>(v7683))
  t630 = (0x17 * extract<7:0>(v7683))
  t631 = (0x18 * extract<7:0>(v7683))
  t632 = (0x19 * extract<7:0>(v7683))
  t633 = (0x1a * extract<7:0>(v7683))
  t634 = (0x1b * extract<7:0>(v7683))
  t635 = (0x1c * extract<7:0>(v7683))
  t636 = (0x1d * extract<7:0>(v7683))
  t637 = (0x1e * extract<7:0>(v7683))
  t638 = (0x1f * extract<7:0>(v7683))
  t639 = (0x20 * extract<7:0>(v7683))
  t640 = (0x21 * extract<7:0>(v7683))
  t641 = (0x22 * extract<7:0>(v7683))
  t642 = (0x23 * extract<7:0>(v7683))
  t643 = (0x24 * extract<7:0>(v7683))
  t644 = (0x25 * extract<7:0>(v7683))
  t645 = (0x26 * extract<7:0>(v7683))
  t646 = (0x27 * extract<7:0>(v7683))
  t647 = (0x28 * extract<7:0>(v7683))
  t648 = (0x29 * extract<7:0>(v7683))
  t649 = (0x2a * extract<7:0>(v7683))
  t650 = (0x2b * extract<7:0>(v7683))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180ddc023: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181575374: mov rbp, rsp
    rbp = v2809;

    // 0x18157537e: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x181575386: mov r15, qword ptr [r12 + 0x1b0]
    r15 = v2770;

    // 0x1815753d3: mov rdi, rcx
    rdi = v2895;

    // 0x1815753e6: mov rdi, rdx
    rdi = v2915;

    // 0x1815753e9: imul rdi, r13
    rdi = v2923;

    // 0x181575401: mov r11, r9
    r11 = v2946;

    // 0x181575428: imul r9, r11
    r9 = v2988;

    // 0x181575444: mov rbx, qword ptr [r12 + 0x170]
    rbx = v2411;

    // 0x18157545f: add rsi, rdx
    rsi = v3068;

    // 0x18157547f: imul rdx, r13
    rdx = v3103;

    // 0x181575497: mov rdi, rbx
    rdi = v3030;

    // 0x18157549a: xor rdi, rdx
    rdi = v3142;

    // 0x1815754a1: mov rcx, rdi
    rcx = v3153;

    // 0x1815754a8: mov r11, rdi
    r11 = v3153;

    // 0x1815754bc: mov r10, rbx
    r10 = v3030;

    // 0x1815754bf: xor r10, r9
    r10 = v3182;

    // 0x1815754c6: mov rcx, r10
    rcx = v3193;

    // 0x1815754cd: mov rax, r10
    rax = v3193;

    // 0x1815754ef: mov r9, rbx
    r9 = v3030;

    // 0x1815754f2: xor r9, rdi
    r9 = v3244;

    // 0x1815754f9: mov rcx, r9
    rcx = v3255;

    // 0x181575500: mov rdx, r9
    rdx = v3255;

    // 0x18157551e: mov r9, rbx
    r9 = v3030;

    // 0x181575528: xor r9, rdi
    r9 = v3302;

    // 0x18157552f: mov rcx, r9
    rcx = v3324;

    // 0x181575536: mov r10, r9
    r10 = v3324;

    // 0x18157558e: mov r10, rbx
    r10 = v3030;

    // 0x181575591: xor r10, r9
    r10 = v3433;

    // 0x181575598: mov rcx, r10
    rcx = v3444;

    // 0x18157559f: mov r11, r10
    r11 = v3444;

    // 0x1815755c5: mov r11, rcx
    r11 = v3508;

    // 0x1815755c8: mov rdx, qword ptr [r12 + 0x38]
    rdx = v2050;

    // 0x1815755d7: mov r10, rdx
    r10 = v3512;

    // 0x1815755da: xor r10, rax
    r10 = t1;

    // 0x1815755dd: imul r10, rax
    r10 = t2;

    // 0x1815755e1: mov rcx, r10
    rcx = v3525;

    // 0x1815755e4: shr rcx, 0x3c
    rcx = t3;

    // 0x1815755e8: mov r9, r10
    r9 = v3525;

    // 0x1815755eb: shr r9, 0x20
    r9 = t4;

    // 0x1815755ef: shr r9, cl
    r9 = t5;

    // 0x1815755fc: xor r9, r10
    r9 = t6;

    // 0x1815755ff: imul r9, rax
    r9 = t7;

    // 0x18157560d: mov rdi, rdx
    rdi = v3512;

    // 0x181575610: xor rdi, rax
    rdi = t8;

    // 0x181575613: imul rdi, rax
    rdi = t9;

    // 0x181575617: mov rcx, rdi
    rcx = v3594;

    // 0x18157561a: shr rcx, 0x3c
    rcx = t10;

    // 0x18157561e: mov r10, rdi
    r10 = v3594;

    // 0x181575621: shr r10, 0x20
    r10 = t11;

    // 0x181575625: shr r10, cl
    r10 = t12;

    // 0x181575628: xor r10, rdi
    r10 = t13;

    // 0x18157562b: imul r10, rax
    r10 = t14;

    // 0x181575647: sub rax, r8
    rax = v3658;

    // 0x18157564a: imul rax, rcx
    rax = v3660;

    // 0x18157564e: xor r10, r9
    r10 = t15;

    // 0x18157565d: xor rdi, r10
    rdi = t16;

    // 0x181575660: setne cl
    rcx = t17;

    // 0x181575674: mov r11, rdx
    r11 = v3512;

    // 0x181575677: xor r11, r10
    r11 = t18;

    // 0x18157567a: imul r11, r10
    r11 = t19;

    // 0x18157567e: mov rcx, r11
    rcx = v3719;

    // 0x181575681: shr rcx, 0x3c
    rcx = t20;

    // 0x181575685: mov rbx, r11
    rbx = v3719;

    // 0x181575688: shr rbx, 0x20
    rbx = t21;

    // 0x18157568c: shr rbx, cl
    rbx = t22;

    // 0x18157568f: xor rbx, r11
    rbx = t23;

    // 0x181575692: imul rbx, r10
    rbx = t24;

    // 0x181575696: xor rbx, r9
    rbx = t25;

    // 0x1815756a5: xor r10, rbx
    r10 = t26;

    // 0x1815756a8: setne cl
    rcx = t27;

    // 0x1815756bc: mov rbx, rdx
    rbx = v3512;

    // 0x1815756c3: xor rbx, r11
    rbx = t28;

    // 0x1815756c6: imul rbx, r11
    rbx = t29;

    // 0x1815756ca: mov rcx, rbx
    rcx = v3817;

    // 0x1815756cd: shr rcx, 0x3c
    rcx = t30;

    // 0x1815756d1: mov r14, rbx
    r14 = v3817;

    // 0x1815756d4: shr r14, 0x20
    r14 = t31;

    // 0x1815756d8: shr r14, cl
    r14 = t32;

    // 0x1815756db: xor r14, rbx
    r14 = t33;

    // 0x1815756de: imul r14, r11
    r14 = t34;

    // 0x1815756e2: xor r14, r9
    r14 = t35;

    // 0x1815756f2: xor rcx, r14
    rcx = t36;

    // 0x1815756f5: setne r11b
    r11 = t37;

    // 0x181575700: or r10, rdi
    r10 = t38;

    // 0x181575703: or r10, rcx
    r10 = t39;

    // 0x18157570d: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x181575718: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x181575721: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x18157572a: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x181575736: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x181575754: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x181575763: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x18157576f: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x18157577e: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x18157578d: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x181575799: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x1815757b7: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x1815757c6: mov rcx, qword ptr [r12 + 0x1a0]
    rcx = v2742;

    // 0x1815757f5: sete r10b
    r10 = t40;

    // 0x181575803: xor rdx, rsi
    rdx = t41;

    // 0x181575806: imul rdx, rsi
    rdx = t42;

    // 0x18157580a: mov rcx, rdx
    rcx = v4143;

    // 0x18157580d: shr rcx, 0x3c
    rcx = t43;

    // 0x181575811: mov r11, rdx
    r11 = v4143;

    // 0x181575814: shr r11, 0x20
    r11 = t44;

    // 0x181575818: shr r11, cl
    r11 = t45;

    // 0x18157581b: and r10d, r13d
    r10 = t46;

    // 0x181575822: xor r11, rdx
    r11 = t47;

    // 0x181575825: imul r11, rsi
    r11 = t48;

    // 0x181575829: xor r11, r9
    r11 = t49;

    // 0x181575833: add rax, r8
    rax = v3668;

    // 0x181575836: mov rcx, r11
    rcx = v4202;

    // 0x181575839: sub rcx, rax
    rcx = t50;

    // 0x181575846: add r13, rcx
    r13 = t51;

    // 0x181575849: imul r13, r10
    r13 = t52;

    // 0x18157584d: add r13, rax
    r13 = t53;

    // 0x18157585a: mov rax, rbx
    rax = v4128;

    // 0x18157585d: xor rax, rsi
    rax = v4260;

    // 0x181575864: mov rcx, rax
    rcx = v4271;

    // 0x18157586b: mov rdx, rax
    rdx = v4271;

    // 0x181575872: shr rdx, cl
    rdx = v4286;

    // 0x181575882: mov r9, rbx
    r9 = v4128;

    // 0x181575885: mov r10, rbx
    r10 = v4128;

    // 0x181575888: xor r9, rdi
    r9 = v4307;

    // 0x18157588f: mov rcx, r9
    rcx = v4320;

    // 0x181575896: mov rax, r9
    rax = v4320;

    // 0x1815758b8: mov rdi, rbx
    rdi = v4128;

    // 0x1815758bb: xor rdi, rsi
    rdi = v4371;

    // 0x1815758c2: mov rcx, rdi
    rcx = v4382;

    // 0x1815758c9: mov r9, rdi
    r9 = v4382;

    // 0x1815758f7: mov r8, qword ptr [rbp - 8]
    r8 = v2946;

    // 0x181575912: sub rdi, r13
    rdi = t54;

    // 0x18157591c: imul rdi, rsi
    rdi = v4471;

    // 0x181575920: mov rbx, rdi
    rbx = v4492;

    // 0x181575936: mov rdi, r10
    rdi = v4311;

    // 0x18157593d: mov r9, r10
    r9 = v4311;

    // 0x181575940: xor r9, rsi
    r9 = v4514;

    // 0x181575947: mov rcx, r9
    rcx = v4538;

    // 0x18157594e: mov r10, r9
    r10 = v4538;

    // 0x181575980: mov r9, rdi
    r9 = v4516;

    // 0x181575983: xor r9, rsi
    r9 = v4604;

    // 0x18157598a: mov rcx, r9
    rcx = v4615;

    // 0x181575991: mov r10, r9
    r10 = v4615;

    // 0x1815759af: sub r10, r13
    r10 = t55;

    // 0x1815759b2: sub r10, rbx
    r10 = t56;

    // 0x1815759b5: mov rdi, rbx
    rdi = v4496;

    // 0x1815759c6: add r12, r10
    r12 = t57;

    // 0x1815759d3: mov rsi, qword ptr [rbp - 0x30]
    rsi = v4048;

    // 0x1815759d7: mov r9, rsi
    r9 = v4723;

    // 0x1815759da: xor r9, rdx
    r9 = t58;

    // 0x1815759dd: imul r9, rdx
    r9 = t59;

    // 0x1815759e1: mov rcx, r9
    rcx = v4734;

    // 0x1815759e4: shr rcx, 0x3c
    rcx = t60;

    // 0x1815759e8: mov rax, r9
    rax = v4734;

    // 0x1815759eb: shr rax, 0x20
    rax = t61;

    // 0x1815759ef: shr rax, cl
    rax = t62;

    // 0x1815759fc: mov r11, rsi
    r11 = v4723;

    // 0x1815759ff: xor r11, r10
    r11 = t63;

    // 0x181575a02: imul r11, r10
    r11 = t64;

    // 0x181575a06: mov rcx, r11
    rcx = v4774;

    // 0x181575a09: shr rcx, 0x3c
    rcx = t65;

    // 0x181575a0d: mov rbx, r11
    rbx = v4774;

    // 0x181575a10: shr rbx, 0x20
    rbx = t66;

    // 0x181575a14: shr rbx, cl
    rbx = t67;

    // 0x181575a17: xor rax, r9
    rax = t68;

    // 0x181575a1a: imul rax, rdx
    rax = t69;

    // 0x181575a1e: xor rbx, r11
    rbx = t70;

    // 0x181575a21: imul rbx, r10
    rbx = t71;

    // 0x181575a25: xor rbx, rax
    rbx = t72;

    // 0x181575a32: xor r9, rbx
    r9 = t73;

    // 0x181575a3f: mov r10, rsi
    r10 = v4723;

    // 0x181575a42: xor r10, rdx
    r10 = t74;

    // 0x181575a45: imul r10, rdx
    r10 = t75;

    // 0x181575a49: mov rcx, r10
    rcx = v4852;

    // 0x181575a4c: shr rcx, 0x3c
    rcx = t76;

    // 0x181575a50: mov r11, r10
    r11 = v4852;

    // 0x181575a53: shr r11, 0x20
    r11 = t77;

    // 0x181575a57: shr r11, cl
    r11 = t78;

    // 0x181575a5a: xor r11, r10
    r11 = t79;

    // 0x181575a5d: imul r11, rdx
    r11 = t80;

    // 0x181575a61: xor r11, rax
    r11 = t81;

    // 0x181575a6e: xor rcx, r11
    rcx = t82;

    // 0x181575a78: mov r8, qword ptr [rbp - 0x28]
    r8 = v3017;

    // 0x181575a7f: lea r14, [rdi + r12]
    r14 = v4698;

    // 0x181575a83: add r14, r13
    r14 = t83;

    // 0x181575a90: sub rdx, r14
    rdx = t84;

    // 0x181575a9e: or rcx, r9
    rcx = t85;

    // 0x181575aa1: sete bl
    rbx = t86;

    // 0x181575aae: mov r10, rsi
    r10 = v4723;

    // 0x181575ab1: xor r10, r9
    r10 = t87;

    // 0x181575ab4: imul r10, r9
    r10 = t88;

    // 0x181575ab8: mov rcx, r10
    rcx = v4980;

    // 0x181575abb: shr rcx, 0x3c
    rcx = t89;

    // 0x181575abf: mov r11, r10
    r11 = v4980;

    // 0x181575ac2: shr r11, 0x20
    r11 = t90;

    // 0x181575ac6: shr r11, cl
    r11 = t91;

    // 0x181575ad3: mov r15, qword ptr [rbp - 0x10]
    r15 = v3123;

    // 0x181575ad7: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4009;

    // 0x181575ae2: xor r11, r10
    r11 = t92;

    // 0x181575ae5: imul r11, r9
    r11 = t93;

    // 0x181575ae9: xor r11, rax
    r11 = t94;

    // 0x181575aff: sete r8b
    r8 = t95;

    // 0x181575b09: mov r11, r8
    r11 = v5067;

    // 0x181575b16: xor rsi, r8
    rsi = t96;

    // 0x181575b19: imul rsi, r8
    rsi = t97;

    // 0x181575b1d: mov rcx, rsi
    rcx = v5085;

    // 0x181575b20: shr rcx, 0x3c
    rcx = t98;

    // 0x181575b24: mov r10, rsi
    r10 = v5085;

    // 0x181575b27: shr r10, 0x20
    r10 = t99;

    // 0x181575b2b: shr r10, cl
    r10 = t100;

    // 0x181575b2e: xor r10, rsi
    r10 = t101;

    // 0x181575b31: imul r10, r8
    r10 = t102;

    // 0x181575b35: xor r10, rax
    r10 = t103;

    // 0x181575b3f: mov rax, r10
    rax = v5125;

    // 0x181575b42: sub rax, r13
    rax = t104;

    // 0x181575b45: sub rax, qword ptr [rbp - 0x18]
    rax = t105;

    // 0x181575b49: sub rax, r12
    rax = v5153;

    // 0x181575b4c: sub rax, rdx
    rax = v5161;

    // 0x181575b59: add rcx, rax
    rcx = t106;

    // 0x181575b5c: add r14, qword ptr [rbp - 0x90]
    r14 = t107;

    // 0x181575b63: add r14, rdx
    r14 = v5187;

    // 0x181575b70: add rax, r14
    rax = t108;

    // 0x181575b7b: add rax, rcx
    rax = v5205;

    // 0x181575b8c: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3944;

    // 0x181575b94: mov r12, qword ptr [rbp - 0x40]
    r12 = v3931;

    // 0x181575b98: sub rax, r12
    rax = t109;

    // 0x181575ba5: add rcx, rax
    rcx = t110;

    // 0x181575ba8: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3640;

    // 0x181575bac: imul rcx, rdi
    rcx = v5267;

    // 0x181575bbe: sub rax, r12
    rax = t111;

    // 0x181575bc1: sub rax, rcx
    rax = t112;

    // 0x181575bce: add rsi, rax
    rsi = t113;

    // 0x181575bd1: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4173;

    // 0x181575bd5: imul rsi, rdx
    rsi = t114;

    // 0x181575bd9: add rsi, rcx
    rsi = t115;

    // 0x181575bdc: or r11, qword ptr [rbp - 8]
    r11 = v4943;

    // 0x181575be4: mov rcx, r11
    rcx = v5327;

    // 0x181575be7: mov r8, qword ptr [rbp - 0x78]
    r8 = v4479;

    // 0x181575beb: or rcx, r8
    rcx = v5347;

    // 0x181575bee: mov rbx, qword ptr [rbp - 0x50]
    rbx = v4646;

    // 0x181575bf2: or rcx, rbx
    rcx = v5349;

    // 0x181575bfc: lea rax, [rsi + r12]
    rax = t116;

    // 0x181575c00: neg rsi
    rsi = t117;

    // 0x181575c03: imul rsi, rcx
    rsi = v5378;

    // 0x181575c07: add rsi, rax
    rsi = t118;

    // 0x181575c0a: mov r15, qword ptr [rbp - 0x38]
    r15 = v4311;

    // 0x181575c11: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4048;

    // 0x181575c15: or eax, ecx
    rax = t119;

    // 0x181575c17: lea r9d, [r15 + rcx]
    r9 = t120;

    // 0x181575c1b: mov r11d, r9d
    r11 = t120;

    // 0x181575c21: mov r14, qword ptr [rbp - 0x70]
    r14 = v3512;

    // 0x181575c25: mov rax, r12
    rax = v5255;

    // 0x181575c28: sub r14, r12
    r14 = t121;

    // 0x181575c2b: mov r13, qword ptr [rbp - 0x88]
    r13 = v3554;

    // 0x181575c32: or r13, rdi
    r13 = v5275;

    // 0x181575c35: or r13, rdx
    r13 = t122;

    // 0x181575c3c: imul r13, r14
    r13 = t123;

    // 0x181575c40: add rax, r13
    rax = t124;

    // 0x181575c47: or rbx, r8
    rbx = v5347;

    // 0x181575c53: mov rdi, rcx
    rdi = v5402;

    // 0x181575c56: mov eax, edi
    rax = t125;

    // 0x181575c58: and eax, edx
    rax = t126;

    // 0x181575c5a: and r11d, edx
    r11 = t127;

    // 0x181575c60: shr rdi, 0x1d
    rdi = t128;

    // 0x181575c64: mov r12d, edi
    r12 = t129;

    // 0x181575c67: and r12d, edx
    r12 = t130;

    // 0x181575c6a: mov r10, r15
    r10 = v5398;

    // 0x181575c71: lea r8d, [r15 + rdi]
    r8 = t131;

    // 0x181575c75: or edi, r15d
    rdi = t132;

    // 0x181575c7d: seta cl
    rcx = t133;

    // 0x181575c85: seta al
    rax = t134;

    // 0x181575c88: add r8d, ecx
    r8 = t135;

    // 0x181575c8b: mov ebx, r8d
    rbx = t135;

    // 0x181575c8e: and ebx, edx
    rbx = t136;

    // 0x181575c90: sub r8d, edi
    r8 = t137;

    // 0x181575c93: sub r8d, eax
    r8 = t138;

    // 0x181575c96: and edx, r8d
    rdx = t139;

    // 0x181575c99: shl r8, 0x1d
    r8 = t140;

    // 0x181575c9d: or r9, r8
    r9 = v5652;

    // 0x181575ca0: mov r8, qword ptr [rbp - 0x30]
    r8 = v4048;

    // 0x181575ca4: shr r8, 0x3a
    r8 = t141;

    // 0x181575ca8: mov r11, r10
    r11 = v5553;

    // 0x181575cb2: or r10b, r8b
    r10 = t142;

    // 0x181575cb8: seta r12b
    r12 = t143;

    // 0x181575cbc: add r15d, ecx
    r15 = t144;

    // 0x181575cc6: sete r15b
    r15 = t145;

    // 0x181575cca: and cl, r15b
    rcx = t146;

    // 0x181575ccd: or cl, r12b
    rcx = t147;

    // 0x181575cd2: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5228;

    // 0x181575cd6: mov r12, qword ptr [rbp - 0x98]
    r12 = v2673;

    // 0x181575ce1: seta dl
    rdx = t148;

    // 0x181575ce9: add edi, eax
    rdi = t149;

    // 0x181575ceb: neg edi
    rdi = t150;

    // 0x181575cf3: sete bl
    rbx = t151;

    // 0x181575cf6: add r11b, r8b
    r11 = t142;

    // 0x181575cf9: add r11b, cl
    r11 = t152;

    // 0x181575cfc: and al, bl
    rax = t153;

    // 0x181575cfe: or al, dl
    rax = t154;

    // 0x181575d00: add al, r10b
    rax = t155;

    // 0x181575d03: sub r11b, al
    r11 = t156;

    // 0x181575d10: and rax, r9
    rax = t157;

    // 0x181575d13: movzx ecx, r11b
    rcx = t158;

    // 0x181575d17: shl rcx, 0x3a
    rcx = t159;

    // 0x181575d1b: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5468;

    // 0x181575d1f: sub rax, rdx
    rax = t160;

    // 0x181575d22: add rax, rcx
    rax = t161;

    // 0x181575d25: mov r8, qword ptr [rbp - 0x18]
    r8 = v5487;

    // 0x181575d29: imul rax, r8
    rax = v5874;

    // 0x181575d2d: add r13, rax
    r13 = t162;

    // 0x181575d30: sub r14, r13
    r14 = t163;

    // 0x181575d3d: imul rcx, qword ptr [rbp - 0x70]
    rcx = t164;

    // 0x181575d47: sub rcx, rdx
    rcx = t165;

    // 0x181575d4a: sub rcx, r14
    rcx = v5914;

    // 0x181575d4d: sub rcx, rax
    rcx = t166;

    // 0x181575d50: add rax, rdx
    rax = t167;

    // 0x181575d53: add rax, r14
    rax = v5938;

    // 0x181575d5b: add rax, rcx
    rax = v5946;

    // 0x181575d63: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3957;

    // 0x181575d6a: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4311;

    // 0x181575d6e: sub rcx, rsi
    rcx = v5977;

    // 0x181575d71: mov rax, qword ptr [rbp - 0x20]
    rax = v5446;

    // 0x181575d75: imul rax, rcx
    rax = t168;

    // 0x181575d79: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3996;

    // 0x181575d80: sub rdx, rsi
    rdx = v5995;

    // 0x181575d83: sub rdx, rax
    rdx = t169;

    // 0x181575d86: sub rcx, rax
    rcx = t170;

    // 0x181575d89: add rax, rsi
    rax = v5991;

    // 0x181575d8c: imul rdx, r8
    rdx = v6005;

    // 0x181575d90: add rax, rdx
    rax = t171;

    // 0x181575d93: sub rcx, rdx
    rcx = t172;

    // 0x181575d96: mov r15, qword ptr [rbp - 0x60]
    r15 = v5327;

    // 0x181575d9e: add rcx, rax
    rcx = v6033;

    // 0x181575da6: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4113;

    // 0x181575db4: mov rax, qword ptr [rbp - 0xc0]
    rax = v3970;

    // 0x181575dbb: mov rcx, rax
    rcx = v6101;

    // 0x181575dbe: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4100;

    // 0x181575dc5: sub rax, rdx
    rax = t173;

    // 0x181575dc8: imul rax, rsi
    rax = v6107;

    // 0x181575dcc: add rax, rdx
    rax = t174;

    // 0x181575dd9: imul rdi, rax
    rdi = t175;

    // 0x181575de7: imul r8, rax
    r8 = t176;

    // 0x181575deb: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v4035;

    // 0x181575df2: sub rcx, rsi
    rcx = t177;

    // 0x181575dff: mov rax, qword ptr [rbp - 0x88]
    rax = v3554;

    // 0x181575e1c: add rsi, rax
    rsi = v6139;

    // 0x181575e1f: sub rdi, rsi
    rdi = t178;

    // 0x181575e22: mov r11, qword ptr [rbp - 0x68]
    r11 = v3640;

    // 0x181575e26: imul rdi, r11
    rdi = v6175;

    // 0x181575e2a: sub r8, rsi
    r8 = t179;

    // 0x181575e2d: sub r8, rdi
    r8 = t180;

    // 0x181575e30: mov r13, qword ptr [rbp - 0x48]
    r13 = v4173;

    // 0x181575e34: imul r8, r13
    r8 = t181;

    // 0x181575e42: mov r9, qword ptr [rbp - 0xc8]
    r9 = v2833;

    // 0x181575e4c: sub rdx, rsi
    rdx = t182;

    // 0x181575e4f: mov r14, rsi
    r14 = v6167;

    // 0x181575e52: sub rdx, rdi
    rdx = t183;

    // 0x181575e55: sub rdx, r8
    rdx = t184;

    // 0x181575e62: add rsi, rdx
    rsi = t185;

    // 0x181575e65: lea rdx, [r14 + rdi]
    rdx = t186;

    // 0x181575e69: add rdi, rax
    rdi = v6185;

    // 0x181575e6c: sub rcx, rdi
    rcx = t187;

    // 0x181575e6f: add rdx, r8
    rdx = t188;

    // 0x181575e72: sub rcx, r8
    rcx = t189;

    // 0x181575e75: mov r14, qword ptr [rbp - 0x18]
    r14 = v5487;

    // 0x181575e79: imul rsi, r14
    rsi = v6250;

    // 0x181575e7d: add rdx, rsi
    rdx = t190;

    // 0x181575e80: sub rcx, rsi
    rcx = t191;

    // 0x181575e87: add rcx, rdx
    rcx = v6298;

    // 0x181575e9c: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3983;

    // 0x181575ea7: mov r15, qword ptr [rbp - 0x10]
    r15 = v5074;

    // 0x181575eaf: add rax, rcx
    rax = v6339;

    // 0x181575ec4: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4022;

    // 0x181575ecb: imul rax, rdx
    rax = t192;

    // 0x181575ed2: mov rdi, r9
    rdi = v6213;

    // 0x181575edb: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4311;

    // 0x181575ee2: mov r8, qword ptr [rbp - 0x30]
    r8 = v4048;

    // 0x181575ee6: sub rdx, r8
    rdx = t193;

    // 0x181575ee9: mov r9, qword ptr [rbp - 0x20]
    r9 = v5446;

    // 0x181575eed: imul r9, rdx
    r9 = t194;

    // 0x181575ef1: lea rcx, [r9 + r8]
    rcx = t195;

    // 0x181575ef5: sub rsi, rcx
    rsi = t196;

    // 0x181575ef8: imul rsi, r14
    rsi = v6424;

    // 0x181575efc: add r9, rsi
    r9 = t197;

    // 0x181575eff: sub rdx, r9
    rdx = t198;

    // 0x181575f07: sub rax, rcx
    rax = t199;

    // 0x181575f0a: sub rax, rdx
    rax = v6456;

    // 0x181575f0d: sub rax, rsi
    rax = t200;

    // 0x181575f10: add rsi, rcx
    rsi = t201;

    // 0x181575f13: add rsi, rdx
    rsi = v6480;

    // 0x181575f1a: add rsi, rax
    rsi = v6488;

    // 0x181575f2f: imul rax, r8
    rax = t202;

    // 0x181575f37: add rax, r8
    rax = v6406;

    // 0x181575f42: mov rsi, qword ptr [rbp - 0x128]
    rsi = v3030;

    // 0x181575f49: mov rax, rsi
    rax = v6548;

    // 0x181575f4c: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4087;

    // 0x181575f56: imul rax, qword ptr [rbp - 0x58]
    rax = v6554;

    // 0x181575f7a: mov rax, rsi
    rax = v6548;

    // 0x181575f7d: sub rcx, rsi
    rcx = v6576;

    // 0x181575f80: mov r8, r11
    r8 = v6183;

    // 0x181575f87: sub rdx, rsi
    rdx = v6582;

    // 0x181575f8a: sub rdx, rcx
    rdx = v6602;

    // 0x181575f91: add rdx, rcx
    rdx = v6598;

    // 0x181575f94: add rax, rdx
    rax = v6622;

    // 0x181575f9a: mov r15, qword ptr [rbp - 0xa0]
    r15 = v5358;

    // 0x181575fa5: add rdx, rax
    rdx = v6630;

    // 0x181575fbd: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4061;

    // 0x181575fc4: sub rdx, rax
    rdx = t203;

    // 0x181575fd1: add rcx, rdx
    rcx = t204;

    // 0x181575fd4: mov r11, qword ptr [rbp - 0x118]
    r11 = v3782;

    // 0x181575fdb: mov rdx, r11
    rdx = v6700;

    // 0x181575fde: mov r9, qword ptr [rbp - 0x120]
    r9 = v3695;

    // 0x181575fe5: or rdx, r9
    rdx = t205;

    // 0x181575fe8: mov r14, qword ptr [rbp - 0x108]
    r14 = v3880;

    // 0x181575fef: mov rsi, r14
    rsi = v6713;

    // 0x181575ff2: or rsi, rdx
    rsi = t206;

    // 0x181575ff5: or r11b, r9b
    r11 = t207;

    // 0x181575ffc: mov rdi, qword ptr [rbp - 0x138]
    rdi = v2861;

    // 0x181576006: or rsi, rdi
    rsi = v6717;

    // 0x181576009: or r14b, dil
    r14 = t37;

    // 0x18157600c: or r14b, r11b
    r14 = t208;

    // 0x18157600f: and r14b, dl
    r14 = t209;

    // 0x181576012: movzx edx, r14b
    rdx = t210;

    // 0x181576016: or rdx, r15
    rdx = t211;

    // 0x181576019: imul rdx, rcx
    rdx = t212;

    // 0x18157602a: add rcx, rdx
    rcx = t213;

    // 0x181576035: mov r15, qword ptr [rbp - 0x78]
    r15 = v4479;

    // 0x181576039: or rsi, r15
    rsi = t214;

    // 0x18157603c: or rsi, qword ptr [rbp - 0x60]
    rsi = v6818;

    // 0x181576040: or rsi, qword ptr [rbp - 0x50]
    rsi = v6825;

    // 0x18157604e: imul rax, rsi
    rax = t215;

    // 0x18157605c: add rcx, rax
    rcx = t216;

    // 0x18157606f: mov rdi, qword ptr [rbp - 0x130]
    rdi = v3389;

    // 0x181576076: mov r11, qword ptr [rbp - 0x90]
    r11 = v3918;

    // 0x18157608e: imul rcx, r8
    rcx = v6878;

    // 0x181576092: mov r13, r8
    r13 = v6596;

    // 0x181576098: mov rsi, qword ptr [rbp - 0x100]
    rsi = v4202;

    // 0x18157609f: sub rsi, rdi
    rsi = t217;

    // 0x1815760ac: add rdx, rsi
    rdx = t218;

    // 0x1815760af: mov r9, qword ptr [rbp - 0x48]
    r9 = v4173;

    // 0x1815760b3: imul rdx, r9
    rdx = t219;

    // 0x1815760b7: lea rsi, [rdi + rdx]
    rsi = t220;

    // 0x1815760bb: mov r8, rdi
    r8 = v6892;

    // 0x1815760c8: sub rdi, rsi
    rdi = t221;

    // 0x1815760cb: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v5125;

    // 0x1815760d2: sub rsi, r8
    rsi = t222;

    // 0x1815760d5: mov r8, qword ptr [rbp - 8]
    r8 = v4943;

    // 0x1815760dd: sub rsi, rdx
    rsi = t223;

    // 0x1815760e0: sub rsi, rdi
    rsi = v6956;

    // 0x1815760e3: mov r14, rsi
    r14 = v6964;

    // 0x1815760f0: add rsi, r14
    rsi = t224;

    // 0x1815760f6: add rcx, rdx
    rcx = t225;

    // 0x1815760f9: add rcx, rdi
    rcx = v6992;

    // 0x181576106: add rax, rcx
    rax = t226;

    // 0x181576109: mov r14, qword ptr [rbp - 0x10]
    r14 = v5074;

    // 0x181576111: add rax, rsi
    rax = v7010;

    // 0x18157615f: add rax, rbx
    rax = v7090;

    // 0x181576162: imul rax, r13
    rax = v7092;

    // 0x181576176: imul rcx, r9
    rcx = t227;

    // 0x18157617a: sub rbx, rcx
    rbx = t228;

    // 0x181576187: add rdx, rbx
    rdx = t229;

    // 0x18157618a: imul rdx, r15
    rdx = v7136;

    // 0x18157618e: sub rbx, rdx
    rbx = t230;

    // 0x18157619b: add rsi, rbx
    rsi = t231;

    // 0x1815761a3: sub rbx, rsi
    rbx = v7148;

    // 0x1815761b0: add rdi, rbx
    rdi = t232;

    // 0x1815761b7: sub rbx, rdi
    rbx = v7170;

    // 0x1815761c4: add r8, rbx
    r8 = t233;

    // 0x1815761cb: add r10, qword ptr [rbp - 0x80]
    r10 = v3944;

    // 0x1815761d2: add r10, rcx
    r10 = t234;

    // 0x1815761d5: add r10, rdx
    r10 = t235;

    // 0x1815761d8: add r10, rsi
    r10 = v7238;

    // 0x1815761db: add r10, rdi
    r10 = v7246;

    // 0x1815761de: add r10, r8
    r10 = v7254;

    // 0x1815761eb: add rax, r10
    rax = t236;

    // 0x1815761ee: add rax, qword ptr [rbp - 0x28]
    rax = t237;

    // 0x1815761f9: pop rbp
    rbp = v2057;

    // 0x1803f63cc: mov rsp, r12
    rsp = v5745;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v5390;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5958;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6055;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6318;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v6351;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6500;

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
    rsi = v6529;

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
    rax = v6652;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v6797;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v6855;

    // 0x180185f47: mov rsi, r9
    rsi = v7342;

    // 0x180185f4a: mov rdi, rcx
    rdi = v7328;

    // 0x180185f57: mov r15, rcx
    r15 = v7328;

    // 0x180185f5a: imul r15, r14
    r15 = t238;

    // 0x180185f5e: mov r13, r15
    r13 = v7492;

    // 0x180185f61: shr r13, 0x20
    r13 = t239;

    // 0x180185f65: mov rbx, r15
    rbx = v7492;

    // 0x180185f68: shr rbx, 0x3c
    rbx = t240;

    // 0x180185f6c: mov r12, r13
    r12 = v7498;

    // 0x180185f6f: mov ecx, ebx
    rcx = t241;

    // 0x180185f71: shr r12, cl
    r12 = t242;

    // 0x180185f74: xor r12, r15
    r12 = t243;

    // 0x180185f77: imul r12, r14
    r12 = t244;

    // 0x180185f7b: xor r12, rdi
    r12 = t245;

    // 0x180185f7e: shl rsi, 9
    rsi = t246;

    // 0x180185f82: or rsi, r8
    rsi = t247;

    // 0x180185f97: mov ecx, ebx
    rcx = t248;

    // 0x180185f99: shr r13, cl
    r13 = t249;

    // 0x180185f9c: xor r15, r13
    r15 = t250;

    // 0x180185f9f: imul r15, r14
    r15 = t251;

    // 0x180185fa3: xor r15, rdi
    r15 = t252;

    // 0x180185fb0: imul rax, r12
    rax = t253;

    // 0x180185fbb: neg rax
    rax = t254;

    // 0x180185fbe: mov rbx, qword ptr [rcx + rax]
    rbx = 0x0;

    // 0x180185fcc: imul rax, r12
    rax = t255;

    // 0x180185fd7: neg rax
    rax = t256;

    // 0x180185fda: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185fe8: imul rax, r12
    rax = t257;

    // 0x180185ff3: neg rax
    rax = t258;

    // 0x180185ff6: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180186004: imul rax, r12
    rax = t259;

    // 0x18018600f: neg rax
    rax = t260;

    // 0x180186012: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180186020: imul rax, r15
    rax = t261;

    // 0x18018602e: xor r8, rdi
    r8 = t262;

    // 0x180186031: xor r8, rax
    r8 = t263;

    // 0x18018603e: imul rax, r12
    rax = t264;

    // 0x180186049: sub r9, rax
    r9 = t265;

    // 0x18018604c: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t266;
    *(uint8_t*)0x7fff001fee4e = t267;
    *(uint8_t*)0x7fff001fee4d = t268;
    *(uint8_t*)0x7fff001fee4c = t269;
    *(uint8_t*)0x7fff001fee4b = t270;
    *(uint8_t*)0x7fff001fee4a = t271;
    *(uint8_t*)0x7fff001fee49 = t272;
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
    *(uint8_t*)0x7fff001fee7f = t273;
    *(uint8_t*)0x7fff001fee7e = t274;
    *(uint8_t*)0x7fff001fee7d = t275;
    *(uint8_t*)0x7fff001fee7c = t276;
    *(uint8_t*)0x7fff001fee7b = t277;
    *(uint8_t*)0x7fff001fee7a = t278;
    *(uint8_t*)0x7fff001fee79 = t279;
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
    *(uint8_t*)0x7fff001fee27 = t280;
    *(uint8_t*)0x7fff001fee26 = t281;
    *(uint8_t*)0x7fff001fee25 = t282;
    *(uint8_t*)0x7fff001fee24 = t283;
    *(uint8_t*)0x7fff001fee23 = t284;
    *(uint8_t*)0x7fff001fee22 = t285;
    *(uint8_t*)0x7fff001fee21 = t286;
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
    *(uint8_t*)0x7fff001feebf = t287;
    *(uint8_t*)0x7fff001feebe = t288;
    *(uint8_t*)0x7fff001feebd = t289;
    *(uint8_t*)0x7fff001feebc = t290;
    *(uint8_t*)0x7fff001feebb = t291;
    *(uint8_t*)0x7fff001feeba = t292;
    *(uint8_t*)0x7fff001feeb9 = t293;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t294;
    *(uint8_t*)0x7fff001feec6 = t295;
    *(uint8_t*)0x7fff001feec5 = t296;
    *(uint8_t*)0x7fff001feec4 = t297;
    *(uint8_t*)0x7fff001feec3 = t298;
    *(uint8_t*)0x7fff001feec2 = t299;
    *(uint8_t*)0x7fff001feec1 = t300;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t301;
    *(uint8_t*)0x7fff001feee6 = t302;
    *(uint8_t*)0x7fff001feee5 = t303;
    *(uint8_t*)0x7fff001feee4 = t304;
    *(uint8_t*)0x7fff001feee3 = t305;
    *(uint8_t*)0x7fff001feee2 = t306;
    *(uint8_t*)0x7fff001feee1 = t307;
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
    *(uint8_t*)0x7fff001feeff = t308;
    *(uint8_t*)0x7fff001feefe = t309;
    *(uint8_t*)0x7fff001feefd = t310;
    *(uint8_t*)0x7fff001feefc = t311;
    *(uint8_t*)0x7fff001feefb = t312;
    *(uint8_t*)0x7fff001feefa = t313;
    *(uint8_t*)0x7fff001feef9 = t314;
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
    *(uint8_t*)0x7fff001fef0f = t315;
    *(uint8_t*)0x7fff001fef0e = t316;
    *(uint8_t*)0x7fff001fef0d = t317;
    *(uint8_t*)0x7fff001fef0c = t318;
    *(uint8_t*)0x7fff001fef0b = t319;
    *(uint8_t*)0x7fff001fef0a = t320;
    *(uint8_t*)0x7fff001fef09 = t321;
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
    *(uint8_t*)0x7fff001fef37 = t322;
    *(uint8_t*)0x7fff001fef36 = t323;
    *(uint8_t*)0x7fff001fef35 = t324;
    *(uint8_t*)0x7fff001fef34 = t325;
    *(uint8_t*)0x7fff001fef33 = t326;
    *(uint8_t*)0x7fff001fef32 = t327;
    *(uint8_t*)0x7fff001fef31 = t328;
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
    *(uint8_t*)0x7fff001fef67 = t329;
    *(uint8_t*)0x7fff001fef66 = t330;
    *(uint8_t*)0x7fff001fef65 = t331;
    *(uint8_t*)0x7fff001fef64 = t332;
    *(uint8_t*)0x7fff001fef63 = t333;
    *(uint8_t*)0x7fff001fef62 = t334;
    *(uint8_t*)0x7fff001fef61 = t335;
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
    *(uint8_t*)0x7fff001fef7f = t336;
    *(uint8_t*)0x7fff001fef7e = t337;
    *(uint8_t*)0x7fff001fef7d = t338;
    *(uint8_t*)0x7fff001fef7c = t339;
    *(uint8_t*)0x7fff001fef7b = t340;
    *(uint8_t*)0x7fff001fef7a = t341;
    *(uint8_t*)0x7fff001fef79 = t342;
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
    *(uint8_t*)0x7fff001fefbf = t343;
    *(uint8_t*)0x7fff001fefbe = t344;
    *(uint8_t*)0x7fff001fefbd = t345;
    *(uint8_t*)0x7fff001fefbc = t346;
    *(uint8_t*)0x7fff001fefbb = t347;
    *(uint8_t*)0x7fff001fefba = t348;
    *(uint8_t*)0x7fff001fefb9 = t349;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x18040146e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180ddc034: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180ddc042: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x180ddc054: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x180ddc066: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x180ddc07b: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x181575373: push rbp
    *(uint8_t*)0x7fff001fee37 = t343;
    *(uint8_t*)0x7fff001fee36 = t344;
    *(uint8_t*)0x7fff001fee35 = t345;
    *(uint8_t*)0x7fff001fee34 = t346;
    *(uint8_t*)0x7fff001fee33 = t347;
    *(uint8_t*)0x7fff001fee32 = t348;
    *(uint8_t*)0x7fff001fee31 = t349;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1815753a7: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x91f5eaa97eea827b;

    // 0x1815753ae: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v2861;

    // 0x1815753c2: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x91f5eaa97eea827c;

    // 0x1815753fa: cmp r15, r8
    *(bytes<0>*)<sym> = 0x37596337ef3517a;

    // 0x181575404: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v2946;

    // 0x181575439: cmp r15, r8
    *(bytes<0>*)<sym> = 0xfaf7433447b01cb6;

    // 0x181575440: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v3017;

    // 0x181575489: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3123;

    // 0x181575521: mov qword ptr [rbp - 0x128], rbx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3030;

    // 0x181575567: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = 0x87;
    *(uint8_t*)0x7fff001fed06 = 0x61;
    *(uint8_t*)0x7fff001fed05 = 0x68;
    *(uint8_t*)0x7fff001fed04 = 0xa4;
    *(uint8_t*)0x7fff001fed03 = 0xe1;
    *(uint8_t*)0x7fff001fed02 = 0xc5;
    *(uint8_t*)0x7fff001fed01 = 0x4d;
    *(uint64_t*)0x7fff001fed00 = v3389;

    // 0x1815755bf: cmp r11, rax
    *(bytes<0>*)<sym> = 0x270cab15e8fa1c92;

    // 0x1815755f5: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3554;

    // 0x181575639: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3640;

    // 0x181575663: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3695;

    // 0x1815756ab: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3782;

    // 0x1815756bf: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t350;
    *(uint8_t*)0x7fff001fedc6 = t351;
    *(uint8_t*)0x7fff001fedc5 = t352;
    *(uint8_t*)0x7fff001fedc4 = t353;
    *(uint8_t*)0x7fff001fedc3 = t354;
    *(uint8_t*)0x7fff001fedc2 = t355;
    *(uint8_t*)0x7fff001fedc1 = t356;
    *(uint64_t*)0x7fff001fedc0 = v3512;

    // 0x1815756f9: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3880;

    // 0x181575706: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v2673;

    // 0x181575711: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x37;
    *(uint8_t*)0x7fff001feda6 = 0xab;
    *(uint8_t*)0x7fff001feda5 = 0x23;
    *(uint8_t*)0x7fff001feda4 = 0xee;
    *(uint8_t*)0x7fff001feda3 = 0x5d;
    *(uint8_t*)0x7fff001feda2 = 0x72;
    *(uint8_t*)0x7fff001feda1 = 0x10;
    *(uint64_t*)0x7fff001feda0 = v3918;

    // 0x18157571d: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t357;
    *(uint8_t*)0x7fff001fedf6 = t358;
    *(uint8_t*)0x7fff001fedf5 = t359;
    *(uint8_t*)0x7fff001fedf4 = t360;
    *(uint8_t*)0x7fff001fedf3 = t361;
    *(uint8_t*)0x7fff001fedf2 = t362;
    *(uint8_t*)0x7fff001fedf1 = t363;
    *(uint64_t*)0x7fff001fedf0 = v3931;

    // 0x181575726: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x7f;
    *(uint8_t*)0x7fff001fedb2 = 0xff;
    *(uint8_t*)0x7fff001fedb1 = 0xb6;
    *(uint64_t*)0x7fff001fedb0 = v3944;

    // 0x18157572f: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t364;
    *(uint8_t*)0x7fff001fed8e = t365;
    *(uint8_t*)0x7fff001fed8d = t366;
    *(uint8_t*)0x7fff001fed8c = t367;
    *(uint8_t*)0x7fff001fed8b = t368;
    *(uint8_t*)0x7fff001fed8a = t369;
    *(uint8_t*)0x7fff001fed89 = t370;
    *(uint64_t*)0x7fff001fed88 = v3957;

    // 0x18157573e: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t371;
    *(uint8_t*)0x7fff001fed76 = t372;
    *(uint8_t*)0x7fff001fed75 = t373;
    *(uint8_t*)0x7fff001fed74 = t374;
    *(uint8_t*)0x7fff001fed73 = t375;
    *(uint8_t*)0x7fff001fed72 = t376;
    *(uint8_t*)0x7fff001fed71 = t377;
    *(uint64_t*)0x7fff001fed70 = v3970;

    // 0x18157574d: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3983;

    // 0x18157575c: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t378;
    *(uint8_t*)0x7fff001fed86 = t379;
    *(uint8_t*)0x7fff001fed85 = t380;
    *(uint8_t*)0x7fff001fed84 = t381;
    *(uint8_t*)0x7fff001fed83 = t382;
    *(uint8_t*)0x7fff001fed82 = t383;
    *(uint8_t*)0x7fff001fed81 = t384;
    *(uint64_t*)0x7fff001fed80 = v3996;

    // 0x18157576b: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t385;
    *(uint8_t*)0x7fff001fee16 = t386;
    *(uint8_t*)0x7fff001fee15 = t387;
    *(uint8_t*)0x7fff001fee14 = t388;
    *(uint8_t*)0x7fff001fee13 = t389;
    *(uint8_t*)0x7fff001fee12 = t390;
    *(uint8_t*)0x7fff001fee11 = t391;
    *(uint64_t*)0x7fff001fee10 = v4009;

    // 0x181575777: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t392;
    *(uint8_t*)0x7fff001fed4e = t393;
    *(uint8_t*)0x7fff001fed4d = t394;
    *(uint8_t*)0x7fff001fed4c = t395;
    *(uint8_t*)0x7fff001fed4b = t396;
    *(uint8_t*)0x7fff001fed4a = t397;
    *(uint8_t*)0x7fff001fed49 = t398;
    *(uint64_t*)0x7fff001fed48 = v4022;

    // 0x181575786: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t399;
    *(uint8_t*)0x7fff001fed66 = t400;
    *(uint8_t*)0x7fff001fed65 = t401;
    *(uint8_t*)0x7fff001fed64 = t402;
    *(uint8_t*)0x7fff001fed63 = t403;
    *(uint8_t*)0x7fff001fed62 = t404;
    *(uint8_t*)0x7fff001fed61 = t405;
    *(uint64_t*)0x7fff001fed60 = v4035;

    // 0x181575795: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t406;
    *(uint8_t*)0x7fff001fee06 = t407;
    *(uint8_t*)0x7fff001fee05 = t408;
    *(uint8_t*)0x7fff001fee04 = t409;
    *(uint8_t*)0x7fff001fee03 = t410;
    *(uint8_t*)0x7fff001fee02 = t411;
    *(uint8_t*)0x7fff001fee01 = t412;
    *(uint64_t*)0x7fff001fee00 = v4048;

    // 0x1815757a1: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t413;
    *(uint8_t*)0x7fff001fed3e = t414;
    *(uint8_t*)0x7fff001fed3d = t415;
    *(uint8_t*)0x7fff001fed3c = t416;
    *(uint8_t*)0x7fff001fed3b = t417;
    *(uint8_t*)0x7fff001fed3a = t418;
    *(uint8_t*)0x7fff001fed39 = t419;
    *(uint64_t*)0x7fff001fed38 = v4061;

    // 0x1815757b0: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4074;

    // 0x1815757bf: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0xb4;
    *(uint8_t*)0x7fff001fed46 = 0xb7;
    *(uint8_t*)0x7fff001fed45 = 0x24;
    *(uint8_t*)0x7fff001fed44 = 0x4b;
    *(uint8_t*)0x7fff001fed43 = 0x8b;
    *(uint8_t*)0x7fff001fed42 = 0x63;
    *(uint8_t*)0x7fff001fed41 = 0xef;
    *(uint64_t*)0x7fff001fed40 = v4087;

    // 0x1815757ce: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x72;
    *(uint8_t*)0x7fff001fed7e = 0x45;
    *(uint8_t*)0x7fff001fed7d = 0x79;
    *(uint8_t*)0x7fff001fed7c = 0x63;
    *(uint8_t*)0x7fff001fed7b = 0x9b;
    *(uint8_t*)0x7fff001fed7a = 0xd4;
    *(uint8_t*)0x7fff001fed79 = 0x98;
    *(uint64_t*)0x7fff001fed78 = v4100;

    // 0x1815757dd: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4113;

    // 0x18157581b: and r10d, r13d
    *(bytes<0>*)<sym> = t420;

    // 0x18157581e: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t421;
    *(uint8_t*)0x7fff001fedee = t422;
    *(uint8_t*)0x7fff001feded = t423;
    *(uint8_t*)0x7fff001fedec = t424;
    *(uint8_t*)0x7fff001fedeb = t425;
    *(uint8_t*)0x7fff001fedea = t426;
    *(uint8_t*)0x7fff001fede9 = t427;
    *(uint64_t*)0x7fff001fede8 = v4173;

    // 0x18157582c: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = t428;
    *(uint8_t*)0x7fff001fed36 = t429;
    *(uint8_t*)0x7fff001fed35 = t430;
    *(uint8_t*)0x7fff001fed34 = t431;
    *(uint8_t*)0x7fff001fed33 = t432;
    *(uint8_t*)0x7fff001fed32 = t433;
    *(uint8_t*)0x7fff001fed31 = t434;
    *(uint64_t*)0x7fff001fed30 = v4202;

    // 0x1815758fe: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = 0xbf;
    *(uint8_t*)0x7fff001fed6e = 0xd7;
    *(uint8_t*)0x7fff001fed6d = 0x3;
    *(uint8_t*)0x7fff001fed6c = 0xb9;
    *(uint8_t*)0x7fff001fed6b = 0xcb;
    *(uint8_t*)0x7fff001fed6a = 0xa2;
    *(uint8_t*)0x7fff001fed69 = 0x26;
    *(uint64_t*)0x7fff001fed68 = v2833;

    // 0x181575918: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4479;

    // 0x181575939: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4311;

    // 0x18157596f: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xe4841871f43de5aa;

    // 0x1815759a1: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4646;

    // 0x1815759b8: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = t435;
    *(uint8_t*)0x7fff001fee1e = t436;
    *(uint8_t*)0x7fff001fee1d = t437;
    *(uint8_t*)0x7fff001fee1c = t438;
    *(uint8_t*)0x7fff001fee1b = t439;
    *(uint8_t*)0x7fff001fee1a = t440;
    *(uint8_t*)0x7fff001fee19 = t441;
    *(uint64_t*)0x7fff001fee18 = v4496;

    // 0x181575a96: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4943;

    // 0x181575adb: mov qword ptr [rcx + r15], rdi
    *(uint8_t*)0x7fff001fecf7 = t442;
    *(uint8_t*)0x7fff001fecf6 = t443;
    *(uint8_t*)0x7fff001fecf5 = t444;
    *(uint8_t*)0x7fff001fecf4 = t445;
    *(uint8_t*)0x7fff001fecf3 = t446;
    *(uint8_t*)0x7fff001fecf2 = t447;
    *(uint8_t*)0x7fff001fecf1 = t448;
    *(uint64_t*)0x7fff001fecf0 = v5013;

    // 0x181575af6: cmp r11, rcx
    *(bytes<0>*)<sym> = t449;

    // 0x181575b38: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t450;
    *(uint8_t*)0x7fff001fed5e = t451;
    *(uint8_t*)0x7fff001fed5d = t452;
    *(uint8_t*)0x7fff001fed5c = t453;
    *(uint8_t*)0x7fff001fed5b = t454;
    *(uint8_t*)0x7fff001fed5a = t455;
    *(uint8_t*)0x7fff001fed59 = t456;
    *(uint64_t*)0x7fff001fed58 = v5125;

    // 0x181575b73: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5074;

    // 0x181575b7e: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t457;
    *(uint8_t*)0x7fff001fee0e = t458;
    *(uint8_t*)0x7fff001fee0d = t459;
    *(uint8_t*)0x7fff001fee0c = t460;
    *(uint8_t*)0x7fff001fee0b = t461;
    *(uint8_t*)0x7fff001fee0a = t462;
    *(uint8_t*)0x7fff001fee09 = t463;
    *(uint64_t*)0x7fff001fee08 = v5228;

    // 0x181575be0: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5327;

    // 0x181575bf5: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5358;

    // 0x181575c15: or eax, ecx
    *(bytes<0>*)<sym> = t464;

    // 0x181575c17: lea r9d, [r15 + rcx]
    *(bytes<0>*)<sym> = t464;

    // 0x181575c38: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = t465;
    *(uint8_t*)0x7fff001fee16 = t466;
    *(uint8_t*)0x7fff001fee15 = t467;
    *(uint8_t*)0x7fff001fee14 = t468;
    *(uint8_t*)0x7fff001fee13 = t469;
    *(uint8_t*)0x7fff001fee12 = t470;
    *(uint8_t*)0x7fff001fee11 = t471;
    *(uint64_t*)0x7fff001fee10 = v5446;

    // 0x181575c43: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t472;
    *(uint8_t*)0x7fff001fedf6 = t473;
    *(uint8_t*)0x7fff001fedf5 = t474;
    *(uint8_t*)0x7fff001fedf4 = t475;
    *(uint8_t*)0x7fff001fedf3 = t476;
    *(uint8_t*)0x7fff001fedf2 = t477;
    *(uint8_t*)0x7fff001fedf1 = t478;
    *(uint64_t*)0x7fff001fedf0 = v5468;

    // 0x181575c4a: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5487;

    // 0x181575c56: mov eax, edi
    *(bytes<0>*)<sym> = t479;

    // 0x181575c58: and eax, edx
    *(bytes<0>*)<sym> = t480;

    // 0x181575c5a: and r11d, edx
    *(bytes<0>*)<sym> = t481;

    // 0x181575c64: mov r12d, edi
    *(bytes<0>*)<sym> = t482;

    // 0x181575c67: and r12d, edx
    *(bytes<0>*)<sym> = t483;

    // 0x181575c71: lea r8d, [r15 + rdi]
    *(bytes<0>*)<sym> = t482;

    // 0x181575c75: or edi, r15d
    *(bytes<0>*)<sym> = t482;

    // 0x181575c7a: cmp eax, r11d
    *(bytes<0>*)<sym> = t484;

    // 0x181575c82: cmp r9d, r11d
    *(bytes<0>*)<sym> = t485;

    // 0x181575c88: add r8d, ecx
    *(bytes<0>*)<sym> = t486;

    // 0x181575c8e: and ebx, edx
    *(bytes<0>*)<sym> = t487;

    // 0x181575c90: sub r8d, edi
    *(bytes<0>*)<sym> = t488;

    // 0x181575c93: sub r8d, eax
    *(bytes<0>*)<sym> = t489;

    // 0x181575c96: and edx, r8d
    *(bytes<0>*)<sym> = t490;

    // 0x181575cb5: cmp r12d, ebx
    *(bytes<0>*)<sym> = t491;

    // 0x181575cbc: add r15d, ecx
    *(bytes<0>*)<sym> = t492;

    // 0x181575cbf: test r15d, 0x1fffffff
    *(bytes<0>*)<sym> = t493;

    // 0x181575cd0: cmp edx, ebx
    *(bytes<0>*)<sym> = t494;

    // 0x181575cdd: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = t495;
    *(uint8_t*)0x7fff001fee46 = t496;
    *(uint8_t*)0x7fff001fee45 = t497;
    *(uint8_t*)0x7fff001fee44 = t498;
    *(uint8_t*)0x7fff001fee43 = t499;
    *(uint8_t*)0x7fff001fee42 = t500;
    *(uint8_t*)0x7fff001fee41 = t501;
    *(uint64_t*)0x7fff001fee40 = v5743;

    // 0x181575ce4: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t502;
    *(uint8_t*)0x7fff001fee4e = t503;
    *(uint8_t*)0x7fff001fee4d = t504;
    *(uint8_t*)0x7fff001fee4c = t505;
    *(uint8_t*)0x7fff001fee4b = t506;
    *(uint8_t*)0x7fff001fee4a = t507;
    *(uint8_t*)0x7fff001fee49 = t508;
    *(uint64_t*)0x7fff001fee48 = v5390;

    // 0x181575ce9: add edi, eax
    *(bytes<0>*)<sym> = t509;

    // 0x181575ceb: neg edi
    *(bytes<0>*)<sym> = t510;

    // 0x181575ced: test edi, 0x1fffffff
    *(bytes<0>*)<sym> = t511;

    // 0x181575d13: movzx ecx, r11b
    *(bytes<0>*)<sym> = t512;
    *(bytes<0>*)<sym> = t513;

    // 0x181575d5e: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t514;
    *(uint8_t*)0x7fff001fee7e = t515;
    *(uint8_t*)0x7fff001fee7d = t516;
    *(uint8_t*)0x7fff001fee7c = t517;
    *(uint8_t*)0x7fff001fee7b = t518;
    *(uint8_t*)0x7fff001fee7a = t519;
    *(uint8_t*)0x7fff001fee79 = t520;
    *(uint64_t*)0x7fff001fee78 = v5958;

    // 0x181575da1: mov qword ptr [r12 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t521;
    *(uint8_t*)0x7fff001feebe = t522;
    *(uint8_t*)0x7fff001feebd = t523;
    *(uint8_t*)0x7fff001feebc = t524;
    *(uint8_t*)0x7fff001feebb = t525;
    *(uint8_t*)0x7fff001feeba = t526;
    *(uint8_t*)0x7fff001feeb9 = t527;
    *(uint64_t*)0x7fff001feeb8 = v6055;

    // 0x181575db0: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6083;

    // 0x181575e8a: mov qword ptr [r12 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t528;
    *(uint8_t*)0x7fff001feec6 = t529;
    *(uint8_t*)0x7fff001feec5 = t530;
    *(uint8_t*)0x7fff001feec4 = t531;
    *(uint8_t*)0x7fff001feec3 = t532;
    *(uint8_t*)0x7fff001feec2 = t533;
    *(uint8_t*)0x7fff001feec1 = t534;
    *(uint64_t*)0x7fff001feec0 = v6318;

    // 0x181575eb2: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v6351;

    // 0x181575f1d: mov qword ptr [r12 + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = t535;
    *(uint8_t*)0x7fff001fef0e = t536;
    *(uint8_t*)0x7fff001fef0d = t537;
    *(uint8_t*)0x7fff001fef0c = t538;
    *(uint8_t*)0x7fff001fef0b = t539;
    *(uint8_t*)0x7fff001fef0a = t540;
    *(uint8_t*)0x7fff001fef09 = t541;
    *(uint64_t*)0x7fff001fef08 = v6500;

    // 0x181575f3a: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t542;
    *(uint8_t*)0x7fff001fef66 = t543;
    *(uint8_t*)0x7fff001fef65 = t544;
    *(uint8_t*)0x7fff001fef64 = t545;
    *(uint8_t*)0x7fff001fef63 = t546;
    *(uint8_t*)0x7fff001fef62 = t547;
    *(uint8_t*)0x7fff001fef61 = t548;
    *(uint64_t*)0x7fff001fef60 = v6529;

    // 0x181575fa8: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6652;

    // 0x181576012: movzx edx, r14b
    *(bytes<0>*)<sym> = t549;
    *(bytes<0>*)<sym> = t550;

    // 0x18157602d: mov qword ptr [r12 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t551;
    *(uint8_t*)0x7fff001fefbe = t552;
    *(uint8_t*)0x7fff001fefbd = t553;
    *(uint8_t*)0x7fff001fefbc = t554;
    *(uint8_t*)0x7fff001fefbb = t555;
    *(uint8_t*)0x7fff001fefba = t556;
    *(uint8_t*)0x7fff001fefb9 = t557;
    *(uint64_t*)0x7fff001fefb8 = v6797;

    // 0x181576067: mov qword ptr [r12 + 0x190], rcx
    *(uint64_t*)0x7fff001fefd0 = v6855;

    // 0x181576114: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t558;
    *(uint8_t*)0x7fff001fefde = t559;
    *(uint8_t*)0x7fff001fefdd = t560;
    *(uint8_t*)0x7fff001fefdc = t561;
    *(uint8_t*)0x7fff001fefdb = t562;
    *(uint8_t*)0x7fff001fefda = t563;
    *(uint8_t*)0x7fff001fefd9 = t564;
    *(uint64_t*)0x7fff001fefd8 = v7024;

    // 0x181576126: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7043;

    // 0x181576138: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v7056;

    // 0x18157614d: mov qword ptr [r12 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v7071;

    // 0x1803f63cf: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x63;
    *(uint64_t*)0x7fff001fee38 = 0x1803f63d4;

    // 0x1803f63dc: call 0x180185f38
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x63;
    *(uint64_t*)0x7fff001feff8 = 0x1803f63e1;

    // 0x180185f38: push r15
    *(uint8_t*)0x7fff001feff7 = t565;
    *(uint8_t*)0x7fff001feff6 = t566;
    *(uint8_t*)0x7fff001feff5 = t567;
    *(uint8_t*)0x7fff001feff4 = t568;
    *(uint8_t*)0x7fff001feff3 = t569;
    *(uint8_t*)0x7fff001feff2 = t570;
    *(uint8_t*)0x7fff001feff1 = t571;
    *(uint64_t*)0x7fff001feff0 = v7336;

    // 0x180185f3a: push r14
    *(uint8_t*)0x7fff001fefef = t572;
    *(uint8_t*)0x7fff001fefee = t573;
    *(uint8_t*)0x7fff001fefed = t574;
    *(uint8_t*)0x7fff001fefec = t575;
    *(uint8_t*)0x7fff001fefeb = t576;
    *(uint8_t*)0x7fff001fefea = t577;
    *(uint8_t*)0x7fff001fefe9 = t578;
    *(uint64_t*)0x7fff001fefe8 = v7340;

    // 0x180185f3c: push r13
    *(uint8_t*)0x7fff001fefe7 = t579;
    *(uint8_t*)0x7fff001fefe6 = t580;
    *(uint8_t*)0x7fff001fefe5 = t581;
    *(uint8_t*)0x7fff001fefe4 = t582;
    *(uint8_t*)0x7fff001fefe3 = t583;
    *(uint8_t*)0x7fff001fefe2 = t584;
    *(uint8_t*)0x7fff001fefe1 = t585;
    *(uint64_t*)0x7fff001fefe0 = v7360;

    // 0x180185f3e: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7350;

    // 0x180185f40: push rsi
    *(uint8_t*)0x7fff001fefd7 = t586;
    *(uint8_t*)0x7fff001fefd6 = t587;
    *(uint8_t*)0x7fff001fefd5 = t588;
    *(uint8_t*)0x7fff001fefd4 = t589;
    *(uint8_t*)0x7fff001fefd3 = t590;
    *(uint8_t*)0x7fff001fefd2 = t591;
    *(uint8_t*)0x7fff001fefd1 = t592;
    *(uint64_t*)0x7fff001fefd0 = v7356;

    // 0x180185f41: push rdi
    *(uint8_t*)0x7fff001fefcf = t593;
    *(uint8_t*)0x7fff001fefce = t594;
    *(uint8_t*)0x7fff001fefcd = t595;
    *(uint8_t*)0x7fff001fefcc = t596;
    *(uint8_t*)0x7fff001fefcb = t597;
    *(uint8_t*)0x7fff001fefca = t598;
    *(uint8_t*)0x7fff001fefc9 = t599;
    *(uint64_t*)0x7fff001fefc8 = v7314;

    // 0x180185f42: push rbx
    *(uint8_t*)0x7fff001fefc7 = t600;
    *(uint8_t*)0x7fff001fefc6 = t601;
    *(uint8_t*)0x7fff001fefc5 = t602;
    *(uint8_t*)0x7fff001fefc4 = t603;
    *(uint8_t*)0x7fff001fefc3 = t604;
    *(uint8_t*)0x7fff001fefc2 = t605;
    *(uint8_t*)0x7fff001fefc1 = t606;
    *(uint64_t*)0x7fff001fefc0 = v7348;

    // 0x180185f6f: mov ecx, ebx
    *(bytes<0>*)<sym> = t607;

    // 0x180185f97: mov ecx, ebx
    *(bytes<0>*)<sym> = t607;

    // 0x18018604c: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x60;
    *(uint64_t*)0x7fff001fef98 = 0x18018604f;

    // 0xf8d9d311a58076c6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t608;
    *(uint8_t*)0x0 = t608;

    // 0xf8d9d311a58076c8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t609;
    *(uint8_t*)0x0 = t609;

    // 0xf8d9d311a58076ca: add byte ptr [rax], al
    *(uint8_t*)0x0 = t610;
    *(uint8_t*)0x0 = t610;

    // 0xf8d9d311a58076cc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t611;
    *(uint8_t*)0x0 = t611;

    // 0xf8d9d311a58076ce: add byte ptr [rax], al
    *(uint8_t*)0x0 = t612;
    *(uint8_t*)0x0 = t612;

    // 0xf8d9d311a58076d0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t613;
    *(uint8_t*)0x0 = t613;

    // 0xf8d9d311a58076d2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t614;
    *(uint8_t*)0x0 = t614;

    // 0xf8d9d311a58076d4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t615;
    *(uint8_t*)0x0 = t615;

    // 0xf8d9d311a58076d6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t616;
    *(uint8_t*)0x0 = t616;

    // 0xf8d9d311a58076d8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t617;
    *(uint8_t*)0x0 = t617;

    // 0xf8d9d311a58076da: add byte ptr [rax], al
    *(uint8_t*)0x0 = t618;
    *(uint8_t*)0x0 = t618;

    // 0xf8d9d311a58076dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t619;
    *(uint8_t*)0x0 = t619;

    // 0xf8d9d311a58076de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t620;
    *(uint8_t*)0x0 = t620;

    // 0xf8d9d311a58076e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t621;
    *(uint8_t*)0x0 = t621;

    // 0xf8d9d311a58076e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t622;
    *(uint8_t*)0x0 = t622;

    // 0xf8d9d311a58076e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t623;
    *(uint8_t*)0x0 = t623;

    // 0xf8d9d311a58076e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t624;
    *(uint8_t*)0x0 = t624;

    // 0xf8d9d311a58076e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t625;
    *(uint8_t*)0x0 = t625;

    // 0xf8d9d311a58076ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t626;
    *(uint8_t*)0x0 = t626;

    // 0xf8d9d311a58076ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t627;
    *(uint8_t*)0x0 = t627;

    // 0xf8d9d311a58076ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t628;
    *(uint8_t*)0x0 = t628;

    // 0xf8d9d311a58076f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t629;
    *(uint8_t*)0x0 = t629;

    // 0xf8d9d311a58076f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t630;
    *(uint8_t*)0x0 = t630;

    // 0xf8d9d311a58076f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t631;
    *(uint8_t*)0x0 = t631;

    // 0xf8d9d311a58076f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t632;
    *(uint8_t*)0x0 = t632;

    // 0xf8d9d311a58076f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t633;
    *(uint8_t*)0x0 = t633;

    // 0xf8d9d311a58076fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t634;
    *(uint8_t*)0x0 = t634;

    // 0xf8d9d311a58076fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t635;
    *(uint8_t*)0x0 = t635;

    // 0xf8d9d311a58076fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t636;
    *(uint8_t*)0x0 = t636;

    // 0xf8d9d311a5807700: add byte ptr [rax], al
    *(uint8_t*)0x0 = t637;
    *(uint8_t*)0x0 = t637;

    // 0xf8d9d311a5807702: add byte ptr [rax], al
    *(uint8_t*)0x0 = t638;
    *(uint8_t*)0x0 = t638;

    // 0xf8d9d311a5807704: add byte ptr [rax], al
    *(uint8_t*)0x0 = t639;
    *(uint8_t*)0x0 = t639;

    // 0xf8d9d311a5807706: add byte ptr [rax], al
    *(uint8_t*)0x0 = t640;
    *(uint8_t*)0x0 = t640;

    // 0xf8d9d311a5807708: add byte ptr [rax], al
    *(uint8_t*)0x0 = t641;
    *(uint8_t*)0x0 = t641;

    // 0xf8d9d311a580770a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t642;
    *(uint8_t*)0x0 = t642;

    // 0xf8d9d311a580770c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t643;
    *(uint8_t*)0x0 = t643;

    // 0xf8d9d311a580770e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t644;
    *(uint8_t*)0x0 = t644;

    // 0xf8d9d311a5807710: add byte ptr [rax], al
    *(uint8_t*)0x0 = t645;
    *(uint8_t*)0x0 = t645;

    // 0xf8d9d311a5807712: add byte ptr [rax], al
    *(uint8_t*)0x0 = t646;
    *(uint8_t*)0x0 = t646;

    // 0xf8d9d311a5807714: add byte ptr [rax], al
    *(uint8_t*)0x0 = t647;
    *(uint8_t*)0x0 = t647;

    // 0xf8d9d311a5807716: add byte ptr [rax], al
    *(uint8_t*)0x0 = t648;
    *(uint8_t*)0x0 = t648;

    // 0xf8d9d311a5807718: add byte ptr [rax], al
    *(uint8_t*)0x0 = t649;
    *(uint8_t*)0x0 = t649;

    // 0xf8d9d311a580771a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t650;
    *(uint8_t*)0x0 = t650;
```
