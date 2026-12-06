# Devirtualized pseudocode — chain driver_1404104ba

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404104ba` |
| seed | `0x65a47ae41fc953c6` |
| insns_emulated | `3506` |
| expected_insns | `826` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x2c5243c9acf74ad6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 787 |
| raw mem_writes | 6207 |
| stmts after lifting | 1842 |
| constant-only writes before fold | 898 |
| constant-only writes after fold  | 898 |
| byte-stores coalesced | 90 |
| stmts killed by DCE | 408 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.42 |

## Final register state (meta.final_regs)

```
   rax = 0x2c5243c9acf73662
   rcx = 0x0
   rdx = 0x600000000400
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x2c5243c9acf74ad8
```

## CSE common sub-expressions

```
    t1 = (v2811 - v2794)
    t2 = (v2860 ^ v2858)
    t3 = (v2862 * v2858)
    t4 = (v2873 >> 0x3c)
    t5 = (v2882 >> 0x20)
    t6 = (v2884 >> (zext<64>(extract<7:0>(v2875)) & 0x3f))
    t7 = (v2891 ^ v2869)
    t8 = (v2926 * v2858)
    t9 = (v2939 ^ v2937)
   t10 = (v2943 * v2937)
   t11 = (v2954 >> 0x3c)
   t12 = (v2963 >> 0x20)
   t13 = (v2965 >> (zext<64>(extract<7:0>(v2956)) & 0x3f))
   t14 = (v2972 ^ v2950)
   t15 = (v2979 * v2937)
   t16 = (v2986 ^ v2933)
   t17 = (v2999 ^ v2990)
   t18 = (v3010 ^ v3008)
   t19 = (v3025 * v3008)
   t20 = (v3036 >> 0x3c)
   t21 = (v3045 >> 0x20)
   t22 = (v3047 >> (zext<64>(extract<7:0>(v3038)) & 0x3f))
   t23 = (v3054 ^ v3032)
   t24 = (v3061 * v3008)
   t25 = (v3068 ^ v2997)
   t26 = (v3090 ^ v3072)
   t27 = (v3092 | v3001)
   t28 = concat(0x0, ((v3111 == 1) ? 0x1 : 0x0))
   t29 = (v3117 ^ v3115)
   t30 = (v3119 * v3115)
   t31 = (v3130 >> 0x3c)
   t32 = (v3139 >> 0x20)
   t33 = (v3141 >> (zext<64>(extract<7:0>(v3132)) & 0x3f))
   t34 = (v3148 ^ v3126)
   t35 = (v3155 * v3115)
   t36 = (v3162 ^ v2997)
   t37 = concat(0x0, ((v3181 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v3189)
   t39 = (v3267 * v3197)
   t40 = (v3269 + v2390)
   t41 = (v4643 ^ v4641)
   t42 = (v4645 * v4641)
   t43 = (v4656 >> 0x3c)
   t44 = (v4665 >> 0x20)
   t45 = (v4667 >> (zext<64>(extract<7:0>(v4658)) & 0x3f))
   t46 = (v4674 ^ v4652)
   t47 = (v4681 * v4641)
   t48 = (v4688 ^ v2997)
   t49 = (v4714 ^ v4712)
   t50 = (v4716 * v4712)
   t51 = (v4727 >> 0x3c)
   t52 = (v4736 >> 0x20)
   t53 = (v4738 >> (zext<64>(extract<7:0>(v4729)) & 0x3f))
   t54 = (v4745 ^ v4723)
   t55 = (v4761 ^ v4759)
   t56 = (v4763 * v4759)
   t57 = (v4774 >> 0x3c)
   t58 = (v4783 >> 0x20)
   t59 = (v4785 >> (zext<64>(extract<7:0>(v4776)) & 0x3f))
   t60 = (v4752 * v4712)
   t61 = (v4792 ^ v4770)
   t62 = (v4803 * v4759)
   t63 = (v4810 ^ v4799)
   t64 = (v4823 ^ v4821)
   t65 = (v4825 * v4821)
   t66 = (v4836 >> 0x3c)
   t67 = (v4845 >> 0x20)
   t68 = (v4847 >> (zext<64>(extract<7:0>(v4838)) & 0x3f))
   t69 = (v4861 ^ v4814)
   t70 = (v4854 ^ v4832)
   t71 = (v4870 * v4821)
   t72 = (v4877 ^ v4799)
   t73 = (v4888 ^ v4881)
   t74 = (v4897 + v4699)
   t75 = (v4899 * v3190)
   t76 = (v4924 - v4907)
   t77 = (v4890 | v4863)
   t78 = concat(0x0, ((v4956 == 1) ? 0x1 : 0x0))
   t79 = concat(0x0, (((v4956 == 1) ? 0x1 : 0x0) & 0x1))
   t80 = (v4969 ^ v4967)
   t81 = (v4971 * v4967)
   t82 = (v4982 >> 0x3c)
   t83 = (v4991 >> 0x20)
   t84 = (v4993 >> (zext<64>(extract<7:0>(v4984)) & 0x3f))
   t85 = (v5000 ^ v4978)
   t86 = (v5007 * v4967)
   t87 = (v5014 ^ v4799)
   t88 = concat(0x0, ((v5033 == 1) ? 0x1 : 0x0))
   t89 = zext<?>(v5040)
   t90 = zext<?>(v5043)
   t91 = (v5066 ^ v5064)
   t92 = (v5068 * v5064)
   t93 = (v5079 >> 0x3c)
   t94 = (v5088 >> 0x20)
   t95 = (v5090 >> (zext<64>(extract<7:0>(v5081)) & 0x3f))
   t96 = (v5097 ^ v5075)
   t97 = (v5104 * v5064)
   t98 = (v5111 ^ v4799)
   t99 = (v4947 + v4907)
  t100 = (v5115 - v5122)
  t101 = (v5138 + v5130)
  t102 = (v5140 * v5051)
  t103 = (v5154 ^ v5152)
  t104 = (v5156 * v5152)
  t105 = (v5167 >> 0x3c)
  t106 = (v5176 >> 0x20)
  t107 = (v5178 >> (zext<64>(extract<7:0>(v5169)) & 0x3f))
  t108 = (v5148 + v5122)
  t109 = (v5185 ^ v5163)
  t110 = (v5200 * v5152)
  t111 = (v5213 ^ v5211)
  t112 = (v5215 * v5211)
  t113 = (v5226 >> 0x3c)
  t114 = (v5235 >> 0x20)
  t115 = (v5237 >> (zext<64>(extract<7:0>(v5228)) & 0x3f))
  t116 = (v5244 ^ v5222)
  t117 = (v5251 * v5211)
  t118 = (v5258 ^ v5207)
  t119 = (v5269 ^ v5262)
  t120 = (v5293 ^ v5291)
  t121 = (v5295 * v5291)
  t122 = (v5306 >> 0x3c)
  t123 = (v5315 >> 0x20)
  t124 = (v5317 >> (zext<64>(extract<7:0>(v5308)) & 0x3f))
  t125 = (v5324 ^ v5302)
  t126 = (v5331 * v5291)
  t127 = (v5338 ^ v5207)
  t128 = (v5349 ^ v5342)
  t129 = (v5380 - v5192)
  t130 = (v5407 | v5351)
  t131 = concat(extract<63:8>(v5351), ((v5414 == 1) ? 0x1 : 0x0))
  t132 = concat(extract<63:8>(v5351), (((v5414 == 1) ? 0x1 : 0x0) & 0x1))
  t133 = (v5427 ^ v5425)
  t134 = (v5429 * v5425)
  t135 = (v5440 >> 0x3c)
  t136 = (v5449 >> 0x20)
  t137 = (v5451 >> (zext<64>(extract<7:0>(v5442)) & 0x3f))
  t138 = (v5458 ^ v5436)
  t139 = (v5465 * v5425)
  t140 = (v5472 ^ v5207)
  t141 = (v5483 ^ v5476)
  t142 = concat(0x0, ((v5490 == 1) ? 0x1 : 0x0))
  t143 = zext<?>(v5508)
  t144 = zext<?>(v5511)
  t145 = (v4221 ^ v5519)
  t146 = (v5521 * v5519)
  t147 = (v5532 >> 0x3c)
  t148 = (v5541 >> 0x20)
  t149 = (v5543 >> (zext<64>(extract<7:0>(v5534)) & 0x3f))
  t150 = (v5550 ^ v5528)
  t151 = (v5557 * v5519)
  t152 = (v5564 ^ v5207)
  t153 = (v5568 - v5192)
  t154 = (v5575 - v5403)
  t155 = (v5595 ^ v5591)
  t156 = (v5597 * v5591)
  t157 = (v5608 >> 0x3c)
  t158 = (v5617 >> 0x20)
  t159 = (v5619 >> (zext<64>(extract<7:0>(v5610)) & 0x3f))
  t160 = (v5633 + v5583)
  t161 = (v5626 ^ v5604)
  t162 = (v5643 * v5591)
  t163 = (v5656 ^ v5654)
  t164 = (v5658 * v5654)
  t165 = (v5669 >> 0x3c)
  t166 = (v5678 >> 0x20)
  t167 = (v5680 >> (zext<64>(extract<7:0>(v5671)) & 0x3f))
  t168 = (v5687 ^ v5665)
  t169 = (v5694 * v5654)
  t170 = (v5650 ^ v5701)
  t171 = (v5714 ^ v5712)
  t172 = (v5716 * v5712)
  t173 = (v5727 >> 0x3c)
  t174 = (v5736 >> 0x20)
  t175 = (v5738 >> (zext<64>(extract<7:0>(v5729)) & 0x3f))
  t176 = (v5752 ^ v5705)
  t177 = (v5745 ^ v5723)
  t178 = (v5761 * v5712)
  t179 = (v5768 ^ v5701)
  t180 = (v5779 ^ v5772)
  t181 = (v5781 | v5754)
  t182 = (v5797 ^ v5795)
  t183 = (v5799 * v5795)
  t184 = (v5810 >> 0x3c)
  t185 = (v5819 >> 0x20)
  t186 = (v5821 >> (zext<64>(extract<7:0>(v5812)) & 0x3f))
  t187 = (v5828 ^ v5806)
  t188 = (v5835 * v5795)
  t189 = (v5842 ^ v5701)
  t190 = (v5853 ^ v5846)
  t191 = (v5635 * v5512)
  t192 = (v5403 + v5862)
  t193 = (v5899 + v5192)
  t194 = (v5909 - v5901)
  t195 = (v5855 | v5788)
  t196 = concat(0x0, ((v5948 == 1) ? 0x1 : 0x0))
  t197 = (v5961 ^ v5959)
  t198 = (v5963 * v5959)
  t199 = (v5974 >> 0x3c)
  t200 = (v5983 >> 0x20)
  t201 = (v5985 >> (zext<64>(extract<7:0>(v5976)) & 0x3f))
  t202 = (v5992 ^ v5970)
  t203 = (v5999 * v5959)
  t204 = (v6006 ^ v5701)
  t205 = (v6017 - v5192)
  t206 = (v6019 - v5403)
  t207 = (v6027 - v5862)
  t208 = (v6051 + v6043)
  t209 = (v5901 + v4117)
  t210 = (v6077 + v6069)
  t211 = (v6099 - v6101)
  t212 = (v6113 | v4934)
  t213 = (v6115 * v6103)
  t214 = (v6122 + v6101)
  t215 = (v6134 | v5390)
  t216 = (v6143 - v6126)
  t217 = (v6145 * v6136)
  t218 = (v6157 - v6126)
  t219 = (v6126 + v6153)
  t220 = (v6159 - v6153)
  t221 = (v6204 | v5271)
  t222 = zext<?>(v6213)
  t223 = (v6216 - v6214)
  t224 = concat(extract<63:8>(v5192), 0x0)
  t225 = zext<?>(v6228)
  t226 = concat(extract<63:8>(v6229), 0x5e)
  t227 = (v6206 | v5351)
  t228 = concat(extract<63:8>(v6196), ((v6243 == 0) ? 0x1 : 0x0))
  t229 = concat(extract<63:8>(v6196), (((v6243 == 0) ? 0x1 : 0x0) & 0x5e))
  t230 = zext<?>(v6286)
  t231 = (v6296 * v6289)
  t232 = (v6298 + v6214)
  t233 = (v6330 * v5593)
  t234 = (v6345 * v5593)
  t235 = (v6358 * v6356)
  t236 = (v6360 + v6332)
  t237 = (v6352 * v6328)
  t238 = (v6385 * v5593)
  t239 = (v5593 * v6356)
  t240 = (v6387 + v6407)
  t241 = (v6415 + v6381)
  t242 = (v6391 + v6381)
  t243 = (v6423 * v6136)
  t244 = (v6364 + v6439)
  t245 = (v6431 - v6439)
  t246 = (v6482 - v6397)
  t247 = (v6484 - v6374)
  t248 = (v6502 + v6500)
  t249 = (v6504 * v6289)
  t250 = (v6512 + v6407)
  t251 = (v6539 * v6136)
  t252 = (v6553 - v6547)
  t253 = -(v6575)
  t254 = (v6624 - v6622)
  t255 = (v6626 * v6289)
  t256 = (v6634 + v6622)
  t257 = (v6657 - v6659)
  t258 = (v6010 - v6659)
  t259 = (v6675 - v6671)
  t260 = (v6691 + v6683)
  t261 = (v6659 + v4117)
  t262 = (v6701 + v6671)
  t263 = (v6717 + v6709)
  t264 = (v6750 * v3190)
  t265 = (v6752 + v6756)
  t266 = (v6752 - v6760)
  t267 = (v6772 + v6764)
  t268 = (v6774 * v5044)
  t269 = (v6764 - v6782)
  t270 = (v6794 + v6786)
  t271 = (v6786 - v6804)
  t272 = (v6825 + v6817)
  t273 = (v6827 * v6810)
  t274 = (v6817 - v6835)
  t275 = (v6839 + v6756)
  t276 = (v6760 + v3273)
  t277 = (v6859 + v6782)
  t278 = (v6867 + v6804)
  t279 = (v6875 + v6835)
  t280 = (v6899 + v6891)
  t281 = (v6901 + v6091)
  t282 = extract<63:56>(v2048)
  t283 = extract<55:48>(v2048)
  t284 = extract<47:40>(v2048)
  t285 = extract<39:32>(v2048)
  t286 = extract<31:24>(v2048)
  t287 = extract<23:16>(v2048)
  t288 = extract<15:8>(v2048)
  t289 = extract<63:56>(v2050)
  t290 = extract<55:48>(v2050)
  t291 = extract<47:40>(v2050)
  t292 = extract<39:32>(v2050)
  t293 = extract<31:24>(v2050)
  t294 = extract<23:16>(v2050)
  t295 = extract<15:8>(v2050)
  t296 = extract<63:56>(v2054)
  t297 = extract<55:48>(v2054)
  t298 = extract<47:40>(v2054)
  t299 = extract<39:32>(v2054)
  t300 = extract<31:24>(v2054)
  t301 = extract<23:16>(v2054)
  t302 = extract<15:8>(v2054)
  t303 = extract<63:56>(v2058)
  t304 = extract<55:48>(v2058)
  t305 = extract<47:40>(v2058)
  t306 = extract<39:32>(v2058)
  t307 = extract<31:24>(v2058)
  t308 = extract<23:16>(v2058)
  t309 = extract<15:8>(v2058)
  t310 = extract<63:56>(v2056)
  t311 = extract<55:48>(v2056)
  t312 = extract<47:40>(v2056)
  t313 = extract<39:32>(v2056)
  t314 = extract<31:24>(v2056)
  t315 = extract<23:16>(v2056)
  t316 = extract<15:8>(v2056)
  t317 = extract<63:56>(v2051)
  t318 = extract<55:48>(v2051)
  t319 = extract<47:40>(v2051)
  t320 = extract<39:32>(v2051)
  t321 = extract<31:24>(v2051)
  t322 = extract<23:16>(v2051)
  t323 = extract<15:8>(v2051)
  t324 = extract<63:56>(v2053)
  t325 = extract<55:48>(v2053)
  t326 = extract<47:40>(v2053)
  t327 = extract<39:32>(v2053)
  t328 = extract<31:24>(v2053)
  t329 = extract<23:16>(v2053)
  t330 = extract<15:8>(v2053)
  t331 = extract<63:56>(v2055)
  t332 = extract<55:48>(v2055)
  t333 = extract<47:40>(v2055)
  t334 = extract<39:32>(v2055)
  t335 = extract<31:24>(v2055)
  t336 = extract<23:16>(v2055)
  t337 = extract<15:8>(v2055)
  t338 = extract<63:56>(v2057)
  t339 = extract<55:48>(v2057)
  t340 = extract<47:40>(v2057)
  t341 = extract<39:32>(v2057)
  t342 = extract<31:24>(v2057)
  t343 = extract<23:16>(v2057)
  t344 = extract<15:8>(v2057)
  t345 = extract<63:56>(v2403)
  t346 = extract<55:48>(v2403)
  t347 = extract<47:40>(v2403)
  t348 = extract<39:32>(v2403)
  t349 = extract<31:24>(v2403)
  t350 = extract<23:16>(v2403)
  t351 = extract<15:8>(v2403)
  t352 = extract<63:56>(v2059)
  t353 = extract<55:48>(v2059)
  t354 = extract<47:40>(v2059)
  t355 = extract<39:32>(v2059)
  t356 = extract<31:24>(v2059)
  t357 = extract<23:16>(v2059)
  t358 = extract<15:8>(v2059)
  t359 = extract<63:56>(v2049)
  t360 = extract<55:48>(v2049)
  t361 = extract<47:40>(v2049)
  t362 = extract<39:32>(v2049)
  t363 = extract<31:24>(v2049)
  t364 = extract<23:16>(v2049)
  t365 = extract<15:8>(v2049)
  t366 = extract<63:56>(v2794)
  t367 = extract<55:48>(v2794)
  t368 = extract<47:40>(v2794)
  t369 = extract<39:32>(v2794)
  t370 = extract<31:24>(v2794)
  t371 = extract<23:16>(v2794)
  t372 = extract<15:8>(v2794)
  t373 = extract<63:56>(v2898)
  t374 = extract<55:48>(v2898)
  t375 = extract<47:40>(v2898)
  t376 = extract<39:32>(v2898)
  t377 = extract<31:24>(v2898)
  t378 = extract<23:16>(v2898)
  t379 = extract<15:8>(v2898)
  t380 = extract<63:56>(v2941)
  t381 = extract<55:48>(v2941)
  t382 = extract<47:40>(v2941)
  t383 = extract<39:32>(v2941)
  t384 = extract<31:24>(v2941)
  t385 = extract<23:16>(v2941)
  t386 = extract<15:8>(v2941)
  t387 = extract<63:56>(v2997)
  t388 = extract<55:48>(v2997)
  t389 = extract<47:40>(v2997)
  t390 = extract<39:32>(v2997)
  t391 = extract<31:24>(v2997)
  t392 = extract<23:16>(v2997)
  t393 = extract<15:8>(v2997)
  t394 = (v3166 - v3173)
  t395 = (extract<31:0>(v3187) & extract<31:0>(v3113))
  t396 = extract<63:56>(v3190)
  t397 = extract<55:48>(v3190)
  t398 = extract<47:40>(v3190)
  t399 = extract<39:32>(v3190)
  t400 = extract<31:24>(v3189)
  t401 = extract<23:16>(v3189)
  t402 = extract<15:8>(v3189)
  t403 = extract<63:56>(v3273)
  t404 = extract<55:48>(v3273)
  t405 = extract<47:40>(v3273)
  t406 = extract<39:32>(v3273)
  t407 = extract<31:24>(v3273)
  t408 = extract<23:16>(v3273)
  t409 = extract<15:8>(v3273)
  t410 = extract<63:56>(v4130)
  t411 = extract<55:48>(v4130)
  t412 = extract<47:40>(v4130)
  t413 = extract<39:32>(v4130)
  t414 = extract<31:24>(v4130)
  t415 = extract<23:16>(v4130)
  t416 = extract<15:8>(v4130)
  t417 = extract<63:56>(v4143)
  t418 = extract<55:48>(v4143)
  t419 = extract<47:40>(v4143)
  t420 = extract<39:32>(v4143)
  t421 = extract<31:24>(v4143)
  t422 = extract<23:16>(v4143)
  t423 = extract<15:8>(v4143)
  t424 = extract<63:56>(v4169)
  t425 = extract<55:48>(v4169)
  t426 = extract<47:40>(v4169)
  t427 = extract<39:32>(v4169)
  t428 = extract<31:24>(v4169)
  t429 = extract<23:16>(v4169)
  t430 = extract<15:8>(v4169)
  t431 = extract<63:56>(v4182)
  t432 = extract<55:48>(v4182)
  t433 = extract<47:40>(v4182)
  t434 = extract<39:32>(v4182)
  t435 = extract<31:24>(v4182)
  t436 = extract<23:16>(v4182)
  t437 = extract<15:8>(v4182)
  t438 = extract<63:56>(v4195)
  t439 = extract<55:48>(v4195)
  t440 = extract<47:40>(v4195)
  t441 = extract<39:32>(v4195)
  t442 = extract<31:24>(v4195)
  t443 = extract<23:16>(v4195)
  t444 = extract<15:8>(v4195)
  t445 = extract<63:56>(v4208)
  t446 = extract<55:48>(v4208)
  t447 = extract<47:40>(v4208)
  t448 = extract<39:32>(v4208)
  t449 = extract<31:24>(v4208)
  t450 = extract<23:16>(v4208)
  t451 = extract<15:8>(v4208)
  t452 = extract<63:56>(v4692)
  t453 = extract<55:48>(v4692)
  t454 = extract<47:40>(v4692)
  t455 = extract<39:32>(v4692)
  t456 = extract<31:24>(v4692)
  t457 = extract<23:16>(v4692)
  t458 = extract<15:8>(v4692)
  t459 = (v5018 - v5025)
  t460 = (((v4956 == 1) ? 0x1 : 0x0) & 0x1)
  t461 = zext<?>(v5039)
  t462 = (extract<31:0>(v5037) & v5040)
  t463 = extract<63:56>(v5044)
  t464 = extract<55:48>(v5044)
  t465 = extract<47:40>(v5044)
  t466 = extract<39:32>(v5044)
  t467 = extract<31:24>(v5043)
  t468 = extract<23:16>(v5043)
  t469 = extract<15:8>(v5043)
  t470 = extract<63:56>(v5271)
  t471 = extract<55:48>(v5271)
  t472 = extract<47:40>(v5271)
  t473 = extract<39:32>(v5271)
  t474 = extract<31:24>(v5271)
  t475 = extract<23:16>(v5271)
  t476 = extract<15:8>(v5271)
  t477 = extract<63:56>(v5351)
  t478 = extract<55:48>(v5351)
  t479 = extract<47:40>(v5351)
  t480 = extract<39:32>(v5351)
  t481 = extract<31:24>(v5351)
  t482 = extract<23:16>(v5351)
  t483 = extract<15:8>(v5351)
  t484 = extract<63:56>(v5485)
  t485 = extract<55:48>(v5485)
  t486 = extract<47:40>(v5485)
  t487 = extract<39:32>(v5485)
  t488 = extract<31:24>(v5485)
  t489 = extract<23:16>(v5485)
  t490 = extract<15:8>(v5485)
  t491 = (((v5414 == 1) ? 0x1 : 0x0) & 0x1)
  t492 = zext<?>(v5507)
  t493 = (extract<31:0>(v5505) & v5508)
  t494 = extract<63:56>(v5512)
  t495 = extract<55:48>(v5512)
  t496 = extract<47:40>(v5512)
  t497 = extract<39:32>(v5512)
  t498 = extract<31:24>(v5511)
  t499 = extract<23:16>(v5511)
  t500 = extract<15:8>(v5511)
  t501 = extract<31:0>(v5593)
  t502 = extract<31:0>(v6226)
  t503 = extract<63:56>(v6091)
  t504 = extract<55:48>(v6091)
  t505 = extract<47:40>(v6091)
  t506 = extract<39:32>(v6091)
  t507 = extract<31:24>(v6091)
  t508 = extract<23:16>(v6091)
  t509 = extract<15:8>(v6091)
  t510 = extract<63:56>(v6196)
  t511 = extract<55:48>(v6196)
  t512 = extract<47:40>(v6196)
  t513 = extract<39:32>(v6196)
  t514 = extract<31:24>(v6196)
  t515 = extract<23:16>(v6196)
  t516 = extract<15:8>(v6196)
  t517 = (((v6243 == 0) ? 0x1 : 0x0) & 0x5e)
  t518 = zext<?>(v6285)
  t519 = extract<63:56>(v6302)
  t520 = extract<55:48>(v6302)
  t521 = extract<47:40>(v6302)
  t522 = extract<39:32>(v6302)
  t523 = extract<31:24>(v6302)
  t524 = extract<23:16>(v6302)
  t525 = extract<15:8>(v6302)
  t526 = extract<63:56>(v6463)
  t527 = extract<55:48>(v6463)
  t528 = extract<47:40>(v6463)
  t529 = extract<39:32>(v6463)
  t530 = extract<31:24>(v6463)
  t531 = extract<23:16>(v6463)
  t532 = extract<15:8>(v6463)
  t533 = extract<63:56>(v6516)
  t534 = extract<55:48>(v6516)
  t535 = extract<47:40>(v6516)
  t536 = extract<39:32>(v6516)
  t537 = extract<31:24>(v6516)
  t538 = extract<23:16>(v6516)
  t539 = extract<15:8>(v6516)
  t540 = extract<63:56>(v6603)
  t541 = extract<55:48>(v6603)
  t542 = extract<47:40>(v6603)
  t543 = extract<39:32>(v6603)
  t544 = extract<31:24>(v6603)
  t545 = extract<23:16>(v6603)
  t546 = extract<15:8>(v6603)
  t547 = extract<63:56>(v6638)
  t548 = extract<55:48>(v6638)
  t549 = extract<47:40>(v6638)
  t550 = extract<39:32>(v6638)
  t551 = extract<31:24>(v6638)
  t552 = extract<23:16>(v6638)
  t553 = extract<15:8>(v6638)
  t554 = extract<63:56>(v6731)
  t555 = extract<55:48>(v6731)
  t556 = extract<47:40>(v6731)
  t557 = extract<39:32>(v6731)
  t558 = extract<31:24>(v6731)
  t559 = extract<23:16>(v6731)
  t560 = extract<15:8>(v6731)
  t561 = extract<7:0>(v6975)
  t562 = (0x2 * extract<7:0>(v6975))
  t563 = (0x3 * extract<7:0>(v6975))
  t564 = (0x4 * extract<7:0>(v6975))
  t565 = (0x5 * extract<7:0>(v6975))
  t566 = (0x6 * extract<7:0>(v6975))
  t567 = (0x7 * extract<7:0>(v6975))
  t568 = (0x8 * extract<7:0>(v6975))
  t569 = (0x9 * extract<7:0>(v6975))
  t570 = (0xa * extract<7:0>(v6975))
  t571 = (0xb * extract<7:0>(v6975))
  t572 = (0xc * extract<7:0>(v6975))
  t573 = (0xd * extract<7:0>(v6975))
  t574 = (0xe * extract<7:0>(v6975))
  t575 = (0xf * extract<7:0>(v6975))
  t576 = (0x10 * extract<7:0>(v6975))
  t577 = (0x11 * extract<7:0>(v6975))
  t578 = (0x12 * extract<7:0>(v6975))
  t579 = (0x13 * extract<7:0>(v6975))
  t580 = (0x14 * extract<7:0>(v6975))
  t581 = (0x15 * extract<7:0>(v6975))
  t582 = (0x16 * extract<7:0>(v6975))
  t583 = (0x17 * extract<7:0>(v6975))
  t584 = (0x18 * extract<7:0>(v6975))
  t585 = (0x19 * extract<7:0>(v6975))
  t586 = (0x1a * extract<7:0>(v6975))
  t587 = (0x1b * extract<7:0>(v6975))
  t588 = (0x1c * extract<7:0>(v6975))
  t589 = (0x1d * extract<7:0>(v6975))
  t590 = (0x1e * extract<7:0>(v6975))
  t591 = (0x1f * extract<7:0>(v6975))
  t592 = (0x20 * extract<7:0>(v6975))
  t593 = (0x21 * extract<7:0>(v6975))
  t594 = (0x22 * extract<7:0>(v6975))
  t595 = (0x23 * extract<7:0>(v6975))
  t596 = (0x24 * extract<7:0>(v6975))
  t597 = (0x25 * extract<7:0>(v6975))
  t598 = (0x26 * extract<7:0>(v6975))
  t599 = (0x27 * extract<7:0>(v6975))
  t600 = (0x28 * extract<7:0>(v6975))
  t601 = (0x29 * extract<7:0>(v6975))
  t602 = (0x2a * extract<7:0>(v6975))
  t603 = (0x2b * extract<7:0>(v6975))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1415727af: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1414a4d8c: mov rbp, rsp
    rbp = v2770;

    // 0x1414a4d96: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x1414a4d9b: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x1414a4daa: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x1414a4db9: mov rdx, rdi
    rdx = v2809;

    // 0x1414a4dbc: sub rdx, rax
    rdx = t1;

    // 0x1414a4dbf: mov r11, rdx
    r11 = v2813;

    // 0x1414a4de5: mov r8, rdx
    r8 = v2854;

    // 0x1414a4df2: mov rdx, rsi
    rdx = v2792;

    // 0x1414a4df5: xor rdx, rax
    rdx = t2;

    // 0x1414a4df8: imul rdx, rax
    rdx = t3;

    // 0x1414a4dfc: mov rcx, rdx
    rcx = v2869;

    // 0x1414a4dff: shr rcx, 0x3c
    rcx = t4;

    // 0x1414a4e03: mov r10, rdx
    r10 = v2869;

    // 0x1414a4e06: shr r10, 0x20
    r10 = t5;

    // 0x1414a4e0a: shr r10, cl
    r10 = t6;

    // 0x1414a4e0d: imul r11, r8
    r11 = v2821;

    // 0x1414a4e15: mov r11, r8
    r11 = v2856;

    // 0x1414a4e1c: xor r10, rdx
    r10 = t7;

    // 0x1414a4e1f: imul r10, rax
    r10 = t8;

    // 0x1414a4e2d: mov rdx, rsi
    rdx = v2792;

    // 0x1414a4e30: mov r8, rsi
    r8 = v2792;

    // 0x1414a4e33: xor rdx, rax
    rdx = t9;

    // 0x1414a4e36: imul rdx, rax
    rdx = t10;

    // 0x1414a4e3a: mov rcx, rdx
    rcx = v2950;

    // 0x1414a4e3d: shr rcx, 0x3c
    rcx = t11;

    // 0x1414a4e41: mov rsi, rdx
    rsi = v2950;

    // 0x1414a4e44: shr rsi, 0x20
    rsi = t12;

    // 0x1414a4e48: shr rsi, cl
    rsi = t13;

    // 0x1414a4e4b: xor rsi, rdx
    rsi = t14;

    // 0x1414a4e4e: imul rsi, rax
    rsi = t15;

    // 0x1414a4e52: xor rsi, r10
    rsi = t16;

    // 0x1414a4e55: mov rbx, r10
    rbx = v2933;

    // 0x1414a4e62: xor rdx, rsi
    rdx = t17;

    // 0x1414a4e6f: mov rsi, r8
    rsi = v2941;

    // 0x1414a4e72: mov r10, r8
    r10 = v2941;

    // 0x1414a4e79: xor rsi, rax
    rsi = t18;

    // 0x1414a4e7c: imul rsi, rax
    rsi = t19;

    // 0x1414a4e80: mov rcx, rsi
    rcx = v3032;

    // 0x1414a4e83: shr rcx, 0x3c
    rcx = t20;

    // 0x1414a4e87: mov r8, rsi
    r8 = v3032;

    // 0x1414a4e8a: shr r8, 0x20
    r8 = t21;

    // 0x1414a4e8e: shr r8, cl
    r8 = t22;

    // 0x1414a4e91: xor r8, rsi
    r8 = t23;

    // 0x1414a4e94: imul r8, rax
    r8 = t24;

    // 0x1414a4e98: xor r8, rbx
    r8 = t25;

    // 0x1414a4ea9: xor rcx, r8
    rcx = t26;

    // 0x1414a4eae: or rcx, rdx
    rcx = t27;

    // 0x1414a4eb1: sete al
    rax = t28;

    // 0x1414a4ebe: mov rsi, r10
    rsi = v3012;

    // 0x1414a4ec1: xor rsi, rdx
    rsi = t29;

    // 0x1414a4ec4: imul rsi, rdx
    rsi = t30;

    // 0x1414a4ec8: mov rcx, rsi
    rcx = v3126;

    // 0x1414a4ecb: shr rcx, 0x3c
    rcx = t31;

    // 0x1414a4ecf: mov r8, rsi
    r8 = v3126;

    // 0x1414a4ed2: shr r8, 0x20
    r8 = t32;

    // 0x1414a4ed6: shr r8, cl
    r8 = t33;

    // 0x1414a4ed9: xor r8, rsi
    r8 = t34;

    // 0x1414a4edc: imul r8, rdx
    r8 = t35;

    // 0x1414a4ee0: xor r8, rbx
    r8 = t36;

    // 0x1414a4ef0: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x1414a4efd: sete cl
    rcx = t37;

    // 0x1414a4f00: and ecx, eax
    rcx = t38;

    // 0x1414a4f02: mov rdx, rcx
    rdx = v3190;

    // 0x1414a4f3e: imul rcx, rdx
    rcx = t39;

    // 0x1414a4f42: add rcx, qword ptr [r12 + 0xc0]
    rcx = t40;

    // 0x1414a4f51: imul r13, r11
    r13 = v3259;

    // 0x1414a4f9c: imul rcx, rdx
    rcx = v3367;

    // 0x1414a4fb2: mov rdi, rdx
    rdi = v3396;

    // 0x1414a4fe3: add r13, rdx
    r13 = v3454;

    // 0x1414a4fe6: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x1414a4ff7: mov rcx, rdx
    rcx = v3474;

    // 0x1414a500f: mov r14, r12
    r14 = v3523;

    // 0x1414a5021: add r14, rax
    r14 = v3536;

    // 0x1414a502b: mov r9, r8
    r9 = v3559;

    // 0x1414a5032: add r9, r14
    r9 = v3551;

    // 0x1414a5076: mov rbx, r9
    rbx = v3572;

    // 0x1414a50d1: mov r11, qword ptr [rbp - 0x60]
    r11 = v3474;

    // 0x1414a50d5: mov rax, r11
    rax = v3822;

    // 0x1414a50e8: mov rax, rdi
    rax = v3589;

    // 0x1414a5156: mov rsi, rcx
    rsi = v4057;

    // 0x1414a5160: mov rax, r11
    rax = v3822;

    // 0x1414a5190: add r8, rcx
    r8 = v4088;

    // 0x1414a5193: mov rax, qword ptr [rbp - 0x58]
    rax = v2673;

    // 0x1414a5197: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x1414a519e: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x1414a51a9: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x1414a51bc: mov rcx, qword ptr [rax + 0xe8]
    rcx = v2051;

    // 0x1414a51ca: mov rcx, qword ptr [rax + 0xf8]
    rcx = v2053;

    // 0x1414a51d8: mov rcx, qword ptr [rax + 0x150]
    rcx = v2403;

    // 0x1414a51e6: mov rcx, qword ptr [rax + 0x170]
    rcx = v2049;

    // 0x1414a51f4: mov r12, qword ptr [rbp - 0x90]
    r12 = v2794;

    // 0x1414a51fb: mov rax, qword ptr [rbp - 0x18]
    rax = v2898;

    // 0x1414a5203: mov rdx, rsi
    rdx = v4064;

    // 0x1414a5206: sub rdx, rdi
    rdx = v4227;

    // 0x1414a5209: imul rdx, qword ptr [rbp - 0x10]
    rdx = v4229;

    // 0x1414a5234: mov r10, r8
    r10 = v4107;

    // 0x1414a523b: mov r9, r8
    r9 = v4107;

    // 0x1414a527c: mov r14, r8
    r14 = v4107;

    // 0x1414a52eb: mov rax, r8
    rax = v4572;

    // 0x1414a52ee: sub rax, rdi
    rax = v4590;

    // 0x1414a52f9: add rax, rdx
    rax = v4237;

    // 0x1414a52fc: add rax, rdi
    rax = v4612;

    // 0x1414a5317: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2941;

    // 0x1414a531b: xor rdx, rax
    rdx = t41;

    // 0x1414a531e: imul rdx, rax
    rdx = t42;

    // 0x1414a5322: mov rcx, rdx
    rcx = v4652;

    // 0x1414a5325: shr rcx, 0x3c
    rcx = t43;

    // 0x1414a5329: mov rsi, rdx
    rsi = v4652;

    // 0x1414a532c: shr rsi, 0x20
    rsi = t44;

    // 0x1414a5330: shr rsi, cl
    rsi = t45;

    // 0x1414a5333: xor rsi, rdx
    rsi = t46;

    // 0x1414a5336: imul rsi, rax
    rsi = t47;

    // 0x1414a533a: xor rsi, qword ptr [rbp - 0x28]
    rsi = t48;

    // 0x1414a533e: mov r9, rsi
    r9 = v4692;

    // 0x1414a5352: mov rsi, r12
    rsi = v4221;

    // 0x1414a5355: xor rsi, rdx
    rsi = t49;

    // 0x1414a5358: imul rsi, rdx
    rsi = t50;

    // 0x1414a535c: mov rcx, rsi
    rcx = v4723;

    // 0x1414a535f: shr rcx, 0x3c
    rcx = t51;

    // 0x1414a5363: mov rax, rsi
    rax = v4723;

    // 0x1414a5366: shr rax, 0x20
    rax = t52;

    // 0x1414a536a: shr rax, cl
    rax = t53;

    // 0x1414a536d: xor rax, rsi
    rax = t54;

    // 0x1414a537a: mov r8, r12
    r8 = v4221;

    // 0x1414a537d: xor r8, rdi
    r8 = t55;

    // 0x1414a5380: imul r8, rdi
    r8 = t56;

    // 0x1414a5384: mov rcx, r8
    rcx = v4770;

    // 0x1414a5387: shr rcx, 0x3c
    rcx = t57;

    // 0x1414a538b: mov rsi, r8
    rsi = v4770;

    // 0x1414a538e: shr rsi, 0x20
    rsi = t58;

    // 0x1414a5392: shr rsi, cl
    rsi = t59;

    // 0x1414a5395: imul rax, rdx
    rax = t60;

    // 0x1414a5399: xor rsi, r8
    rsi = t61;

    // 0x1414a539c: imul rsi, rdi
    rsi = t62;

    // 0x1414a53a0: xor rsi, rax
    rsi = t63;

    // 0x1414a53ad: mov rdi, r12
    rdi = v4221;

    // 0x1414a53b0: xor rdi, rdx
    rdi = t64;

    // 0x1414a53b3: imul rdi, rdx
    rdi = t65;

    // 0x1414a53b7: mov rcx, rdi
    rcx = v4832;

    // 0x1414a53ba: shr rcx, 0x3c
    rcx = t66;

    // 0x1414a53be: mov r8, rdi
    r8 = v4832;

    // 0x1414a53c1: shr r8, 0x20
    r8 = t67;

    // 0x1414a53c5: shr r8, cl
    r8 = t68;

    // 0x1414a53d2: xor rcx, rsi
    rcx = t69;

    // 0x1414a53d5: xor r8, rdi
    r8 = t70;

    // 0x1414a53d8: imul r8, rdx
    r8 = t71;

    // 0x1414a53dc: xor r8, rax
    r8 = t72;

    // 0x1414a53e9: xor rdi, r8
    rdi = t73;

    // 0x1414a53f6: add rsi, r9
    rsi = t74;

    // 0x1414a53f9: imul rsi, qword ptr [rbp - 0x68]
    rsi = t75;

    // 0x1414a53fe: mov r8, qword ptr [rbp - 0x20]
    r8 = v2856;

    // 0x1414a5405: mov r13, qword ptr [rbp - 0x48]
    r13 = v2807;

    // 0x1414a5416: sub rdx, rsi
    rdx = t76;

    // 0x1414a5421: imul rdx, r9
    rdx = v4926;

    // 0x1414a5425: or rdi, rcx
    rdi = t77;

    // 0x1414a5428: sete bl
    rbx = t78;

    // 0x1414a542b: and bl, r8b
    rbx = t79;

    // 0x1414a5438: mov r8, r12
    r8 = v4221;

    // 0x1414a543b: xor r8, rdi
    r8 = t80;

    // 0x1414a543e: imul r8, rdi
    r8 = t81;

    // 0x1414a5442: mov rcx, r8
    rcx = v4978;

    // 0x1414a5445: shr rcx, 0x3c
    rcx = t82;

    // 0x1414a5449: mov r9, r8
    r9 = v4978;

    // 0x1414a544c: shr r9, 0x20
    r9 = t83;

    // 0x1414a5450: shr r9, cl
    r9 = t84;

    // 0x1414a5453: xor r9, r8
    r9 = t85;

    // 0x1414a5456: imul r9, rdi
    r9 = t86;

    // 0x1414a545a: xor r9, rax
    r9 = t87;

    // 0x1414a546f: sete dil
    rdi = t88;

    // 0x1414a5473: movzx ecx, bl
    rcx = t89;

    // 0x1414a5476: and edi, ecx
    rdi = t90;

    // 0x1414a5478: mov rbx, rdi
    rbx = v5044;

    // 0x1414a5489: mov r8, r12
    r8 = v4221;

    // 0x1414a548c: xor r8, rdi
    r8 = t91;

    // 0x1414a548f: imul r8, rdi
    r8 = t92;

    // 0x1414a5493: mov rcx, r8
    rcx = v5075;

    // 0x1414a5496: shr rcx, 0x3c
    rcx = t93;

    // 0x1414a549a: mov r9, r8
    r9 = v5075;

    // 0x1414a549d: shr r9, 0x20
    r9 = t94;

    // 0x1414a54a1: shr r9, cl
    r9 = t95;

    // 0x1414a54a4: xor r9, r8
    r9 = t96;

    // 0x1414a54a7: imul r9, rdi
    r9 = t97;

    // 0x1414a54ab: xor r9, rax
    r9 = t98;

    // 0x1414a54ae: add rdx, rsi
    rdx = t99;

    // 0x1414a54b1: sub r9, rdx
    r9 = t100;

    // 0x1414a54be: add r10, r9
    r10 = t101;

    // 0x1414a54c1: imul r10, rbx
    r10 = t102;

    // 0x1414a54cf: mov rdi, r12
    rdi = v4221;

    // 0x1414a54d2: xor rdi, rsi
    rdi = t103;

    // 0x1414a54d5: imul rdi, rsi
    rdi = t104;

    // 0x1414a54d9: mov rcx, rdi
    rcx = v5163;

    // 0x1414a54dc: shr rcx, 0x3c
    rcx = t105;

    // 0x1414a54e0: mov rax, rdi
    rax = v5163;

    // 0x1414a54e3: shr rax, 0x20
    rax = t106;

    // 0x1414a54e7: shr rax, cl
    rax = t107;

    // 0x1414a54ea: add r10, rdx
    r10 = t108;

    // 0x1414a54ed: xor rax, rdi
    rax = t109;

    // 0x1414a54f0: imul rax, rsi
    rax = t110;

    // 0x1414a54fe: mov rsi, r12
    rsi = v4221;

    // 0x1414a5501: xor rsi, rdx
    rsi = t111;

    // 0x1414a5504: imul rsi, rdx
    rsi = t112;

    // 0x1414a5508: mov rcx, rsi
    rcx = v5222;

    // 0x1414a550b: shr rcx, 0x3c
    rcx = t113;

    // 0x1414a550f: mov rdi, rsi
    rdi = v5222;

    // 0x1414a5512: shr rdi, 0x20
    rdi = t114;

    // 0x1414a5516: shr rdi, cl
    rdi = t115;

    // 0x1414a5519: xor rdi, rsi
    rdi = t116;

    // 0x1414a551c: imul rdi, rdx
    rdi = t117;

    // 0x1414a5520: xor rdi, rax
    rdi = t118;

    // 0x1414a552d: xor rcx, rdi
    rcx = t119;

    // 0x1414a5530: mov r8, rcx
    r8 = v5271;

    // 0x1414a5541: mov rsi, r12
    rsi = v4221;

    // 0x1414a5544: xor rsi, rdx
    rsi = t120;

    // 0x1414a5547: imul rsi, rdx
    rsi = t121;

    // 0x1414a554b: mov rcx, rsi
    rcx = v5302;

    // 0x1414a554e: shr rcx, 0x3c
    rcx = t122;

    // 0x1414a5552: mov rdi, rsi
    rdi = v5302;

    // 0x1414a5555: shr rdi, 0x20
    rdi = t123;

    // 0x1414a5559: shr rdi, cl
    rdi = t124;

    // 0x1414a555c: xor rdi, rsi
    rdi = t125;

    // 0x1414a555f: imul rdi, rdx
    rdi = t126;

    // 0x1414a5563: xor rdi, rax
    rdi = t127;

    // 0x1414a5570: xor rdx, rdi
    rdx = t128;

    // 0x1414a557a: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3327;

    // 0x1414a558d: sub r14, r10
    r14 = t129;

    // 0x1414a5597: imul r14, rcx
    r14 = v5382;

    // 0x1414a559b: mov rcx, r8
    rcx = v5278;

    // 0x1414a559e: or rcx, rdx
    rcx = t130;

    // 0x1414a55a1: sete dl
    rdx = t131;

    // 0x1414a55a4: and dl, sil
    rdx = t132;

    // 0x1414a55b1: mov rdi, r12
    rdi = v4221;

    // 0x1414a55b4: xor rdi, rsi
    rdi = t133;

    // 0x1414a55b7: imul rdi, rsi
    rdi = t134;

    // 0x1414a55bb: mov rcx, rdi
    rcx = v5436;

    // 0x1414a55be: shr rcx, 0x3c
    rcx = t135;

    // 0x1414a55c2: mov r11, rdi
    r11 = v5436;

    // 0x1414a55c5: shr r11, 0x20
    r11 = t136;

    // 0x1414a55c9: shr r11, cl
    r11 = t137;

    // 0x1414a55cc: xor r11, rdi
    r11 = t138;

    // 0x1414a55cf: imul r11, rsi
    r11 = t139;

    // 0x1414a55d3: xor r11, rax
    r11 = t140;

    // 0x1414a55e0: xor rcx, r11
    rcx = t141;

    // 0x1414a55ed: sete r8b
    r8 = t142;

    // 0x1414a55f1: movzx ecx, dl
    rcx = t143;

    // 0x1414a55f4: and r8d, ecx
    r8 = t144;

    // 0x1414a5601: xor r12, rsi
    r12 = t145;

    // 0x1414a5604: imul r12, rsi
    r12 = t146;

    // 0x1414a5608: mov rcx, r12
    rcx = v5528;

    // 0x1414a560b: shr rcx, 0x3c
    rcx = t147;

    // 0x1414a560f: mov rdx, r12
    rdx = v5528;

    // 0x1414a5612: shr rdx, 0x20
    rdx = t148;

    // 0x1414a5616: shr rdx, cl
    rdx = t149;

    // 0x1414a5619: xor rdx, r12
    rdx = t150;

    // 0x1414a561c: imul rdx, rsi
    rdx = t151;

    // 0x1414a5620: xor rdx, rax
    rdx = t152;

    // 0x1414a5623: sub rdx, r10
    rdx = t153;

    // 0x1414a5626: sub rdx, r14
    rdx = t154;

    // 0x1414a5633: mov r15, qword ptr [rbp - 0x40]
    r15 = v2941;

    // 0x1414a5637: mov r11, r15
    r11 = v5593;

    // 0x1414a563a: xor r11, rax
    r11 = t155;

    // 0x1414a563d: imul r11, rax
    r11 = t156;

    // 0x1414a5641: mov rcx, r11
    rcx = v5604;

    // 0x1414a5644: shr rcx, 0x3c
    rcx = t157;

    // 0x1414a5648: mov rsi, r11
    rsi = v5604;

    // 0x1414a564b: shr rsi, 0x20
    rsi = t158;

    // 0x1414a564f: shr rsi, cl
    rsi = t159;

    // 0x1414a565c: add r9, rdx
    r9 = t160;

    // 0x1414a565f: xor rsi, r11
    rsi = t161;

    // 0x1414a5662: imul rsi, rax
    rsi = t162;

    // 0x1414a5670: mov r11, r15
    r11 = v5593;

    // 0x1414a5673: xor r11, rdx
    r11 = t163;

    // 0x1414a5676: imul r11, rdx
    r11 = t164;

    // 0x1414a567a: mov rcx, r11
    rcx = v5665;

    // 0x1414a567d: shr rcx, 0x3c
    rcx = t165;

    // 0x1414a5681: mov rax, r11
    rax = v5665;

    // 0x1414a5684: shr rax, 0x20
    rax = t166;

    // 0x1414a5688: shr rax, cl
    rax = t167;

    // 0x1414a568b: xor rax, r11
    rax = t168;

    // 0x1414a568e: imul rax, rdx
    rax = t169;

    // 0x1414a5692: xor rsi, rax
    rsi = t170;

    // 0x1414a569f: mov r11, r15
    r11 = v5593;

    // 0x1414a56a2: xor r11, rdx
    r11 = t171;

    // 0x1414a56a5: imul r11, rdx
    r11 = t172;

    // 0x1414a56a9: mov rcx, r11
    rcx = v5723;

    // 0x1414a56ac: shr rcx, 0x3c
    rcx = t173;

    // 0x1414a56b0: mov rbx, r11
    rbx = v5723;

    // 0x1414a56b3: shr rbx, 0x20
    rbx = t174;

    // 0x1414a56b7: shr rbx, cl
    rbx = t175;

    // 0x1414a56c4: xor rcx, rsi
    rcx = t176;

    // 0x1414a56c7: xor rbx, r11
    rbx = t177;

    // 0x1414a56ca: imul rbx, rdx
    rbx = t178;

    // 0x1414a56ce: xor rbx, rax
    rbx = t179;

    // 0x1414a56db: xor rsi, rbx
    rsi = t180;

    // 0x1414a56de: or rsi, rcx
    rsi = t181;

    // 0x1414a56eb: mov r11, r15
    r11 = v5593;

    // 0x1414a56ee: xor r11, rdx
    r11 = t182;

    // 0x1414a56f1: imul r11, rdx
    r11 = t183;

    // 0x1414a56f5: mov rcx, r11
    rcx = v5806;

    // 0x1414a56f8: shr rcx, 0x3c
    rcx = t184;

    // 0x1414a56fc: mov rbx, r11
    rbx = v5806;

    // 0x1414a56ff: shr rbx, 0x20
    rbx = t185;

    // 0x1414a5703: shr rbx, cl
    rbx = t186;

    // 0x1414a5706: xor rbx, r11
    rbx = t187;

    // 0x1414a5709: imul rbx, rdx
    rbx = t188;

    // 0x1414a570d: xor rbx, rax
    rbx = t189;

    // 0x1414a571a: xor rcx, rbx
    rcx = t190;

    // 0x1414a571d: imul r9, r8
    r9 = t191;

    // 0x1414a5721: mov r12, r8
    r12 = v5512;

    // 0x1414a572e: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3396;

    // 0x1414a5738: lea r13, [r14 + r9]
    r13 = t192;

    // 0x1414a573c: add r13, r10
    r13 = t193;

    // 0x1414a5749: sub rdx, r13
    rdx = t194;

    // 0x1414a575b: or rcx, rsi
    rcx = t195;

    // 0x1414a575e: sete r11b
    r11 = t196;

    // 0x1414a576f: mov rsi, r15
    rsi = v5593;

    // 0x1414a5772: xor rsi, r8
    rsi = t197;

    // 0x1414a5775: imul rsi, r8
    rsi = t198;

    // 0x1414a5779: mov rcx, rsi
    rcx = v5970;

    // 0x1414a577c: shr rcx, 0x3c
    rcx = t199;

    // 0x1414a5780: mov rdi, rsi
    rdi = v5970;

    // 0x1414a5783: shr rdi, 0x20
    rdi = t200;

    // 0x1414a5787: shr rdi, cl
    rdi = t201;

    // 0x1414a578a: xor rdi, rsi
    rdi = t202;

    // 0x1414a578d: imul rdi, r8
    rdi = t203;

    // 0x1414a5791: xor rdi, rax
    rdi = t204;

    // 0x1414a5794: mov rax, rdi
    rax = v6010;

    // 0x1414a5797: sub rax, r10
    rax = t205;

    // 0x1414a579a: sub rax, r14
    rax = t206;

    // 0x1414a579d: sub rax, r9
    rax = t207;

    // 0x1414a57a0: sub rax, rdx
    rax = v6035;

    // 0x1414a57ad: add rsi, rax
    rsi = t208;

    // 0x1414a57b0: add r13, qword ptr [rbp - 0x30]
    r13 = t209;

    // 0x1414a57b4: add r13, rdx
    r13 = v6061;

    // 0x1414a57c1: add rcx, r13
    rcx = t210;

    // 0x1414a57c8: add rcx, rsi
    rcx = v6079;

    // 0x1414a57cb: mov rax, qword ptr [rbp - 0xa8]
    rax = v4130;

    // 0x1414a57d2: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4195;

    // 0x1414a57d9: sub rax, rdx
    rax = t211;

    // 0x1414a57dc: mov r13, qword ptr [rbp - 0x20]
    r13 = v5044;

    // 0x1414a57e0: mov r8, r13
    r8 = v6111;

    // 0x1414a57e3: or r8, qword ptr [rbp - 0x28]
    r8 = t212;

    // 0x1414a57e7: imul r8, rax
    r8 = t213;

    // 0x1414a57eb: add r8, rdx
    r8 = t214;

    // 0x1414a57ee: mov rdx, r12
    rdx = v5866;

    // 0x1414a57f1: or rdx, qword ptr [rbp - 0x18]
    rdx = t215;

    // 0x1414a57f5: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v4182;

    // 0x1414a57fc: sub rsi, r8
    rsi = t216;

    // 0x1414a57ff: imul rsi, rdx
    rsi = t217;

    // 0x1414a5803: mov rax, r15
    rax = v5593;

    // 0x1414a5806: sub rax, r8
    rax = t218;

    // 0x1414a5809: add r8, rsi
    r8 = t219;

    // 0x1414a580c: sub rax, rsi
    rax = t220;

    // 0x1414a580f: mov rsi, r11
    rsi = v5952;

    // 0x1414a5812: or rsi, qword ptr [rbp - 0x10]
    rsi = v5919;

    // 0x1414a581a: add rax, r8
    rax = v6167;

    // 0x1414a581d: mov r12, qword ptr [rbp - 0x78]
    r12 = v5485;

    // 0x1414a5821: or r12, qword ptr [rbp - 0x80]
    r12 = t221;

    // 0x1414a5825: mov r8d, r15d
    r8 = t222;

    // 0x1414a5828: mov r14, qword ptr [rbp - 0xc0]
    r14 = v4143;

    // 0x1414a582f: sub r14, r8
    r14 = t223;

    // 0x1414a5832: mov r10b, byte ptr [rbp - 1]
    r10 = t224;

    // 0x1414a5836: mov r9d, r10d
    r9 = t225;

    // 0x1414a5839: or r9b, bl
    r9 = t226;

    // 0x1414a583c: or r12, qword ptr [rbp - 0x88]
    r12 = t227;

    // 0x1414a5843: mov r12, qword ptr [rbp - 0x58]
    r12 = v2673;

    // 0x1414a5850: setne al
    rax = t228;

    // 0x1414a5853: or al, r10b
    rax = t228;

    // 0x1414a5856: and al, r9b
    rax = t229;

    // 0x1414a5859: movzx eax, al
    rax = t230;

    // 0x1414a585c: or rax, rsi
    rax = v6287;

    // 0x1414a585f: mov r9, r14
    r9 = v6218;

    // 0x1414a5862: imul r9, rax
    r9 = t231;

    // 0x1414a5866: add r9, r8
    r9 = t232;

    // 0x1414a587f: imul r9, r15
    r9 = t233;

    // 0x1414a588b: or r8, r13
    r8 = v6111;

    // 0x1414a588e: imul r8, r15
    r8 = t234;

    // 0x1414a589c: mov rbx, r8
    rbx = v6352;

    // 0x1414a589f: imul rbx, r14
    rbx = t235;

    // 0x1414a58a3: add rbx, r9
    rbx = t236;

    // 0x1414a58b4: imul r8, r10
    r8 = t237;

    // 0x1414a58bc: imul r10, r15
    r10 = t238;

    // 0x1414a58c0: imul r15, r14
    r15 = t239;

    // 0x1414a58ce: mov r13, qword ptr [rbp - 0xe0]
    r13 = v3183;

    // 0x1414a58db: add r10, r14
    r10 = t240;

    // 0x1414a58de: add r10, r8
    r10 = t241;

    // 0x1414a58e1: add r15, r8
    r15 = t242;

    // 0x1414a58e4: imul r10, rdx
    r10 = t243;

    // 0x1414a58e8: add rbx, r10
    rbx = t244;

    // 0x1414a58eb: sub r15, r10
    r15 = t245;

    // 0x1414a58f2: add r15, rbx
    r15 = v6443;

    // 0x1414a58fa: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4169;

    // 0x1414a5901: sub rsi, r13
    rsi = t246;

    // 0x1414a5904: sub rsi, r9
    rsi = t247;

    // 0x1414a5907: mov r8, rsi
    r8 = v6492;

    // 0x1414a5914: add rsi, r8
    rsi = t248;

    // 0x1414a5917: imul rsi, rax
    rsi = t249;

    // 0x1414a591b: add rsi, r14
    rsi = t250;

    // 0x1414a5926: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3474;

    // 0x1414a592a: mov r8, qword ptr [rbp - 0xd0]
    r8 = v4057;

    // 0x1414a5931: sub r8, rsi
    r8 = v6537;

    // 0x1414a5934: imul r8, rdx
    r8 = t251;

    // 0x1414a5938: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4572;

    // 0x1414a593f: sub rdx, rsi
    rdx = v6551;

    // 0x1414a5942: sub rdx, r8
    rdx = t252;

    // 0x1414a5945: mov r9, qword ptr [rbp - 0x10]
    r9 = v5919;

    // 0x1414a594d: add rdx, r8
    rdx = v6547;

    // 0x1414a5950: add rsi, rdx
    rsi = v6575;

    // 0x1414a5953: neg rdx
    rdx = t253;

    // 0x1414a595a: add rdx, rsi
    rdx = v6583;

    // 0x1414a5965: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4156;

    // 0x1414a5969: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v4208;

    // 0x1414a5970: sub rsi, rdx
    rsi = t254;

    // 0x1414a5973: imul rsi, rax
    rsi = t255;

    // 0x1414a5977: add rsi, rdx
    rsi = t256;

    // 0x1414a598c: mov rsi, qword ptr [rbp - 0x98]
    rsi = v4692;

    // 0x1414a5993: sub rax, rsi
    rax = t257;

    // 0x1414a5996: mov r8, qword ptr [rbp - 0x28]
    r8 = v4934;

    // 0x1414a599a: imul rax, r8
    rax = v6661;

    // 0x1414a599e: sub rdi, rsi
    rdi = t258;

    // 0x1414a59a1: sub rdi, rax
    rdi = t259;

    // 0x1414a59ae: add rdx, rdi
    rdx = t260;

    // 0x1414a59b1: add rsi, qword ptr [rbp - 0x30]
    rsi = t261;

    // 0x1414a59b5: add rsi, rax
    rsi = t262;

    // 0x1414a59c2: add rax, rsi
    rax = t263;

    // 0x1414a59c9: add rax, rdx
    rax = v6719;

    // 0x1414a59de: imul rax, qword ptr [rbp - 0x68]
    rax = t264;

    // 0x1414a59ed: lea rdx, [rax + rsi]
    rdx = t265;

    // 0x1414a59f1: imul rdx, r8
    rdx = v6758;

    // 0x1414a59f5: sub rax, rdx
    rax = t266;

    // 0x1414a5a02: add rdi, rax
    rdi = t267;

    // 0x1414a5a05: imul rdi, qword ptr [rbp - 0x20]
    rdi = t268;

    // 0x1414a5a0a: sub rax, rdi
    rax = t269;

    // 0x1414a5a17: add r8, rax
    r8 = t270;

    // 0x1414a5a1a: imul r8, qword ptr [rbp - 0x18]
    r8 = v6796;

    // 0x1414a5a1f: mov r10, qword ptr [rbp - 0x70]
    r10 = v5512;

    // 0x1414a5a23: or r10, r9
    r10 = v6808;

    // 0x1414a5a26: sub rax, r8
    rax = t271;

    // 0x1414a5a33: add r9, rax
    r9 = t272;

    // 0x1414a5a36: imul r9, r10
    r9 = t273;

    // 0x1414a5a3a: sub rax, r9
    rax = t274;

    // 0x1414a5a3d: add rax, rsi
    rax = t275;

    // 0x1414a5a44: add rdx, qword ptr [rbp - 0xe8]
    rdx = t276;

    // 0x1414a5a4b: add rdx, rdi
    rdx = t277;

    // 0x1414a5a4e: add rdx, r8
    rdx = t278;

    // 0x1414a5a51: add rdx, r9
    rdx = t279;

    // 0x1414a5a54: add rdx, rax
    rdx = v6883;

    // 0x1414a5a61: add rax, rdx
    rax = t280;

    // 0x1414a5a64: add rax, rcx
    rax = t281;

    // 0x1414a5a6e: pop rbp
    rbp = v2057;

    // 0x14040189f: mov rsp, r12
    rsp = v6245;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6196;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6302;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6463;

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
    r9 = v6516;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6603;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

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
    rdx = v6638;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404018af: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t282;
    *(uint8_t*)0x7fff001fee4e = t283;
    *(uint8_t*)0x7fff001fee4d = t284;
    *(uint8_t*)0x7fff001fee4c = t285;
    *(uint8_t*)0x7fff001fee4b = t286;
    *(uint8_t*)0x7fff001fee4a = t287;
    *(uint8_t*)0x7fff001fee49 = t288;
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
    *(uint8_t*)0x7fff001fee77 = t289;
    *(uint8_t*)0x7fff001fee76 = t290;
    *(uint8_t*)0x7fff001fee75 = t291;
    *(uint8_t*)0x7fff001fee74 = t292;
    *(uint8_t*)0x7fff001fee73 = t293;
    *(uint8_t*)0x7fff001fee72 = t294;
    *(uint8_t*)0x7fff001fee71 = t295;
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
    *(uint8_t*)0x7fff001fee97 = t296;
    *(uint8_t*)0x7fff001fee96 = t297;
    *(uint8_t*)0x7fff001fee95 = t298;
    *(uint8_t*)0x7fff001fee94 = t299;
    *(uint8_t*)0x7fff001fee93 = t300;
    *(uint8_t*)0x7fff001fee92 = t301;
    *(uint8_t*)0x7fff001fee91 = t302;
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
    *(uint8_t*)0x7fff001feecf = t303;
    *(uint8_t*)0x7fff001feece = t304;
    *(uint8_t*)0x7fff001feecd = t305;
    *(uint8_t*)0x7fff001feecc = t306;
    *(uint8_t*)0x7fff001feecb = t307;
    *(uint8_t*)0x7fff001feeca = t308;
    *(uint8_t*)0x7fff001feec9 = t309;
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
    *(uint8_t*)0x7fff001fee27 = t310;
    *(uint8_t*)0x7fff001fee26 = t311;
    *(uint8_t*)0x7fff001fee25 = t312;
    *(uint8_t*)0x7fff001fee24 = t313;
    *(uint8_t*)0x7fff001fee23 = t314;
    *(uint8_t*)0x7fff001fee22 = t315;
    *(uint8_t*)0x7fff001fee21 = t316;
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
    *(uint8_t*)0x7fff001fef2f = t317;
    *(uint8_t*)0x7fff001fef2e = t318;
    *(uint8_t*)0x7fff001fef2d = t319;
    *(uint8_t*)0x7fff001fef2c = t320;
    *(uint8_t*)0x7fff001fef2b = t321;
    *(uint8_t*)0x7fff001fef2a = t322;
    *(uint8_t*)0x7fff001fef29 = t323;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t324;
    *(uint8_t*)0x7fff001fef3e = t325;
    *(uint8_t*)0x7fff001fef3d = t326;
    *(uint8_t*)0x7fff001fef3c = t327;
    *(uint8_t*)0x7fff001fef3b = t328;
    *(uint8_t*)0x7fff001fef3a = t329;
    *(uint8_t*)0x7fff001fef39 = t330;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t331;
    *(uint8_t*)0x7fff001fef46 = t332;
    *(uint8_t*)0x7fff001fef45 = t333;
    *(uint8_t*)0x7fff001fef44 = t334;
    *(uint8_t*)0x7fff001fef43 = t335;
    *(uint8_t*)0x7fff001fef42 = t336;
    *(uint8_t*)0x7fff001fef41 = t337;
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
    *(uint8_t*)0x7fff001fef67 = t338;
    *(uint8_t*)0x7fff001fef66 = t339;
    *(uint8_t*)0x7fff001fef65 = t340;
    *(uint8_t*)0x7fff001fef64 = t341;
    *(uint8_t*)0x7fff001fef63 = t342;
    *(uint8_t*)0x7fff001fef62 = t343;
    *(uint8_t*)0x7fff001fef61 = t344;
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
    *(uint8_t*)0x7fff001fef97 = t345;
    *(uint8_t*)0x7fff001fef96 = t346;
    *(uint8_t*)0x7fff001fef95 = t347;
    *(uint8_t*)0x7fff001fef94 = t348;
    *(uint8_t*)0x7fff001fef93 = t349;
    *(uint8_t*)0x7fff001fef92 = t350;
    *(uint8_t*)0x7fff001fef91 = t351;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t352;
    *(uint8_t*)0x7fff001fef9e = t353;
    *(uint8_t*)0x7fff001fef9d = t354;
    *(uint8_t*)0x7fff001fef9c = t355;
    *(uint8_t*)0x7fff001fef9b = t356;
    *(uint8_t*)0x7fff001fef9a = t357;
    *(uint8_t*)0x7fff001fef99 = t358;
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
    *(uint8_t*)0x7fff001fefb7 = t359;
    *(uint8_t*)0x7fff001fefb6 = t360;
    *(uint8_t*)0x7fff001fefb5 = t361;
    *(uint8_t*)0x7fff001fefb4 = t362;
    *(uint8_t*)0x7fff001fefb3 = t363;
    *(uint8_t*)0x7fff001fefb2 = t364;
    *(uint8_t*)0x7fff001fefb1 = t365;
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

    // 0x1404104d1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1415727c0: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1415727d1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1414a4d8b: push rbp
    *(uint8_t*)0x7fff001fee37 = t338;
    *(uint8_t*)0x7fff001fee36 = t339;
    *(uint8_t*)0x7fff001fee35 = t340;
    *(uint8_t*)0x7fff001fee34 = t341;
    *(uint8_t*)0x7fff001fee33 = t342;
    *(uint8_t*)0x7fff001fee32 = t343;
    *(uint8_t*)0x7fff001fee31 = t344;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1414a4da3: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t366;
    *(uint8_t*)0x7fff001feda6 = t367;
    *(uint8_t*)0x7fff001feda5 = t368;
    *(uint8_t*)0x7fff001feda4 = t369;
    *(uint8_t*)0x7fff001feda3 = t370;
    *(uint8_t*)0x7fff001feda2 = t371;
    *(uint8_t*)0x7fff001feda1 = t372;
    *(uint64_t*)0x7fff001feda0 = v2794;

    // 0x1414a4dcc: cmp r9, rax
    *(bytes<0>*)<sym> = 0x7c0a7728488520e9;

    // 0x1414a4dcf: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1414a4ddf: cmp r9, rax
    *(bytes<0>*)<sym> = 0x7c0a7728488520ea;

    // 0x1414a4e11: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t373;
    *(uint8_t*)0x7fff001fee1e = t374;
    *(uint8_t*)0x7fff001fee1d = t375;
    *(uint8_t*)0x7fff001fee1c = t376;
    *(uint8_t*)0x7fff001fee1b = t377;
    *(uint8_t*)0x7fff001fee1a = t378;
    *(uint8_t*)0x7fff001fee19 = t379;
    *(uint64_t*)0x7fff001fee18 = v2898;

    // 0x1414a4e18: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2856;

    // 0x1414a4e75: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t380;
    *(uint8_t*)0x7fff001fedf6 = t381;
    *(uint8_t*)0x7fff001fedf5 = t382;
    *(uint8_t*)0x7fff001fedf4 = t383;
    *(uint8_t*)0x7fff001fedf3 = t384;
    *(uint8_t*)0x7fff001fedf2 = t385;
    *(uint8_t*)0x7fff001fedf1 = t386;
    *(uint64_t*)0x7fff001fedf0 = v2941;

    // 0x1414a4e9b: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = t387;
    *(uint8_t*)0x7fff001fee0e = t388;
    *(uint8_t*)0x7fff001fee0d = t389;
    *(uint8_t*)0x7fff001fee0c = t390;
    *(uint8_t*)0x7fff001fee0b = t391;
    *(uint8_t*)0x7fff001fee0a = t392;
    *(uint8_t*)0x7fff001fee09 = t393;
    *(uint64_t*)0x7fff001fee08 = v2997;

    // 0x1414a4eed: cmp r8, rcx
    *(bytes<0>*)<sym> = t394;

    // 0x1414a4f00: and ecx, eax
    *(bytes<0>*)<sym> = t395;

    // 0x1414a4f05: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t396;
    *(uint8_t*)0x7fff001fedce = t397;
    *(uint8_t*)0x7fff001fedcd = t398;
    *(uint8_t*)0x7fff001fedcc = t399;
    *(uint8_t*)0x7fff001fedcb = t400;
    *(uint8_t*)0x7fff001fedca = t401;
    *(uint8_t*)0x7fff001fedc9 = t402;
    *(uint64_t*)0x7fff001fedc8 = v3190;

    // 0x1414a4f13: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0xb0;
    *(uint8_t*)0x7fff001fedee = 0x5e;
    *(uint8_t*)0x7fff001feded = 0x8;
    *(uint8_t*)0x7fff001fedec = 0x7a;
    *(uint8_t*)0x7fff001fedeb = 0x45;
    *(uint8_t*)0x7fff001fedea = 0x75;
    *(uint8_t*)0x7fff001fede9 = 0x9d;
    *(uint64_t*)0x7fff001fede8 = v2807;

    // 0x1414a4f1d: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xf0;
    *(uint64_t*)0x7fff001fed50 = v3183;

    // 0x1414a4f4a: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t403;
    *(uint8_t*)0x7fff001fed4e = t404;
    *(uint8_t*)0x7fff001fed4d = t405;
    *(uint8_t*)0x7fff001fed4c = t406;
    *(uint8_t*)0x7fff001fed4b = t407;
    *(uint8_t*)0x7fff001fed4a = t408;
    *(uint8_t*)0x7fff001fed49 = t409;
    *(uint64_t*)0x7fff001fed48 = v3273;

    // 0x1414a4f5f: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x374eed735979189;

    // 0x1414a4f62: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1414a4f72: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x374eed73597918a;

    // 0x1414a4f78: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3327;

    // 0x1414a4fac: cmp r9, rax
    *(bytes<0>*)<sym> = 0xb91e122aab739134;

    // 0x1414a4fb5: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3396;

    // 0x1414a4fee: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3474;

    // 0x1414a5004: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xee;
    *(uint64_t*)0x7fff001fedd8 = v2673;

    // 0x1414a501d: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3536;

    // 0x1414a5082: mov dword ptr [rbp - 0x30], esi
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x1414a5092: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414a5099: cmp eax, r15d
    *(bytes<0>*)<sym> = 0xf73662;

    // 0x1414a50f1: cmp qword ptr [rbp - 0x38], r14
    *(bytes<0>*)<sym> = v3536;

    // 0x1414a50f8: cmp rdi, r14
    *(bytes<0>*)<sym> = v3589;

    // 0x1414a5119: test r9d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414a5127: cmp r15d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414a5134: cmp ebx, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = 0x43c9ac;

    // 0x1414a5159: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x2c;
    *(uint8_t*)0x7fff001fed66 = 0x52;
    *(uint8_t*)0x7fff001fed65 = 0x43;
    *(uint8_t*)0x7fff001fed64 = 0xc9;
    *(uint8_t*)0x7fff001fed63 = 0xac;
    *(uint8_t*)0x7fff001fed62 = 0xf7;
    *(uint8_t*)0x7fff001fed61 = 0x36;
    *(uint64_t*)0x7fff001fed60 = v4057;

    // 0x1414a519a: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x10;
    *(uint8_t*)0x7fff001fee06 = 0x95;
    *(uint8_t*)0x7fff001fee05 = 0x29;
    *(uint8_t*)0x7fff001fee04 = 0xb1;
    *(uint8_t*)0x7fff001fee03 = 0x8e;
    *(uint8_t*)0x7fff001fee02 = 0x55;
    *(uint8_t*)0x7fff001fee01 = 0xa7;
    *(uint64_t*)0x7fff001fee00 = v4117;

    // 0x1414a51a2: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t410;
    *(uint8_t*)0x7fff001fed8e = t411;
    *(uint8_t*)0x7fff001fed8d = t412;
    *(uint8_t*)0x7fff001fed8c = t413;
    *(uint8_t*)0x7fff001fed8b = t414;
    *(uint8_t*)0x7fff001fed8a = t415;
    *(uint8_t*)0x7fff001fed89 = t416;
    *(uint64_t*)0x7fff001fed88 = v4130;

    // 0x1414a51ad: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t417;
    *(uint8_t*)0x7fff001fed76 = t418;
    *(uint8_t*)0x7fff001fed75 = t419;
    *(uint8_t*)0x7fff001fed74 = t420;
    *(uint8_t*)0x7fff001fed73 = t421;
    *(uint8_t*)0x7fff001fed72 = t422;
    *(uint8_t*)0x7fff001fed71 = t423;
    *(uint64_t*)0x7fff001fed70 = v4143;

    // 0x1414a51b8: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x60;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x4;
    *(uint64_t*)0x7fff001fedf8 = v4156;

    // 0x1414a51c3: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t424;
    *(uint8_t*)0x7fff001fed6e = t425;
    *(uint8_t*)0x7fff001fed6d = t426;
    *(uint8_t*)0x7fff001fed6c = t427;
    *(uint8_t*)0x7fff001fed6b = t428;
    *(uint8_t*)0x7fff001fed6a = t429;
    *(uint8_t*)0x7fff001fed69 = t430;
    *(uint64_t*)0x7fff001fed68 = v4169;

    // 0x1414a51d1: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t431;
    *(uint8_t*)0x7fff001fed86 = t432;
    *(uint8_t*)0x7fff001fed85 = t433;
    *(uint8_t*)0x7fff001fed84 = t434;
    *(uint8_t*)0x7fff001fed83 = t435;
    *(uint8_t*)0x7fff001fed82 = t436;
    *(uint8_t*)0x7fff001fed81 = t437;
    *(uint64_t*)0x7fff001fed80 = v4182;

    // 0x1414a51df: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t438;
    *(uint8_t*)0x7fff001fed96 = t439;
    *(uint8_t*)0x7fff001fed95 = t440;
    *(uint8_t*)0x7fff001fed94 = t441;
    *(uint8_t*)0x7fff001fed93 = t442;
    *(uint8_t*)0x7fff001fed92 = t443;
    *(uint8_t*)0x7fff001fed91 = t444;
    *(uint64_t*)0x7fff001fed90 = v4195;

    // 0x1414a51ed: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t445;
    *(uint8_t*)0x7fff001fed5e = t446;
    *(uint8_t*)0x7fff001fed5d = t447;
    *(uint8_t*)0x7fff001fed5c = t448;
    *(uint8_t*)0x7fff001fed5b = t449;
    *(uint8_t*)0x7fff001fed5a = t450;
    *(uint8_t*)0x7fff001fed59 = t451;
    *(uint64_t*)0x7fff001fed58 = v4208;

    // 0x1414a524b: cmp r14d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414a5253: cmp eax, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414a528b: cmp r11d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414a5292: test r10d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414a52a9: test r9d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414a52b7: cmp esi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414a52e4: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0xb4;
    *(uint8_t*)0x7fff001fed7e = 0x73;
    *(uint8_t*)0x7fff001fed7d = 0xee;
    *(uint8_t*)0x7fff001fed7c = 0x7a;
    *(uint8_t*)0x7fff001fed7b = 0xc7;
    *(uint8_t*)0x7fff001fed7a = 0xc8;
    *(uint8_t*)0x7fff001fed79 = 0xba;
    *(uint64_t*)0x7fff001fed78 = v4572;

    // 0x1414a5309: mov qword ptr [rcx + r13], rax
    *(uint8_t*)0x7fff001ff00f = 0x2c;
    *(uint8_t*)0x7fff001ff00e = 0x52;
    *(uint8_t*)0x7fff001ff00d = 0x43;
    *(uint8_t*)0x7fff001ff00c = 0xc9;
    *(uint8_t*)0x7fff001ff00b = 0xac;
    *(uint8_t*)0x7fff001ff00a = 0xf7;
    *(uint8_t*)0x7fff001ff009 = 0x36;
    *(uint64_t*)0x7fff001ff008 = v4620;

    // 0x1414a5341: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t452;
    *(uint8_t*)0x7fff001fed9e = t453;
    *(uint8_t*)0x7fff001fed9d = t454;
    *(uint8_t*)0x7fff001fed9c = t455;
    *(uint8_t*)0x7fff001fed9b = t456;
    *(uint8_t*)0x7fff001fed9a = t457;
    *(uint8_t*)0x7fff001fed99 = t458;
    *(uint64_t*)0x7fff001fed98 = v4692;

    // 0x1414a541d: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4934;

    // 0x1414a5467: cmp r9, rcx
    *(bytes<0>*)<sym> = t459;

    // 0x1414a5473: movzx ecx, bl
    *(bytes<0>*)<sym> = t460;
    *(bytes<0>*)<sym> = t461;

    // 0x1414a5476: and edi, ecx
    *(bytes<0>*)<sym> = t462;

    // 0x1414a547b: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t463;
    *(uint8_t*)0x7fff001fee16 = t464;
    *(uint8_t*)0x7fff001fee15 = t465;
    *(uint8_t*)0x7fff001fee14 = t466;
    *(uint8_t*)0x7fff001fee13 = t467;
    *(uint8_t*)0x7fff001fee12 = t468;
    *(uint8_t*)0x7fff001fee11 = t469;
    *(uint64_t*)0x7fff001fee10 = v5044;

    // 0x1414a5533: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t470;
    *(uint8_t*)0x7fff001fedb6 = t471;
    *(uint8_t*)0x7fff001fedb5 = t472;
    *(uint8_t*)0x7fff001fedb4 = t473;
    *(uint8_t*)0x7fff001fedb3 = t474;
    *(uint8_t*)0x7fff001fedb2 = t475;
    *(uint8_t*)0x7fff001fedb1 = t476;
    *(uint64_t*)0x7fff001fedb0 = v5271;

    // 0x1414a5573: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t477;
    *(uint8_t*)0x7fff001fedae = t478;
    *(uint8_t*)0x7fff001fedad = t479;
    *(uint8_t*)0x7fff001fedac = t480;
    *(uint8_t*)0x7fff001fedab = t481;
    *(uint8_t*)0x7fff001fedaa = t482;
    *(uint8_t*)0x7fff001feda9 = t483;
    *(uint64_t*)0x7fff001feda8 = v5351;

    // 0x1414a5593: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5390;

    // 0x1414a55e3: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t484;
    *(uint8_t*)0x7fff001fedbe = t485;
    *(uint8_t*)0x7fff001fedbd = t486;
    *(uint8_t*)0x7fff001fedbc = t487;
    *(uint8_t*)0x7fff001fedbb = t488;
    *(uint8_t*)0x7fff001fedba = t489;
    *(uint8_t*)0x7fff001fedb9 = t490;
    *(uint64_t*)0x7fff001fedb8 = v5485;

    // 0x1414a55f1: movzx ecx, dl
    *(bytes<0>*)<sym> = t491;
    *(bytes<0>*)<sym> = t492;

    // 0x1414a55f4: and r8d, ecx
    *(bytes<0>*)<sym> = t493;

    // 0x1414a5724: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t494;
    *(uint8_t*)0x7fff001fedc6 = t495;
    *(uint8_t*)0x7fff001fedc5 = t496;
    *(uint8_t*)0x7fff001fedc4 = t497;
    *(uint8_t*)0x7fff001fedc3 = t498;
    *(uint8_t*)0x7fff001fedc2 = t499;
    *(uint8_t*)0x7fff001fedc1 = t500;
    *(uint64_t*)0x7fff001fedc0 = v5512;

    // 0x1414a5750: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5919;

    // 0x1414a5825: mov r8d, r15d
    *(bytes<0>*)<sym> = t501;

    // 0x1414a5836: mov r9d, r10d
    *(bytes<0>*)<sym> = t502;

    // 0x1414a5847: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t503;
    *(uint8_t*)0x7fff001fee46 = t504;
    *(uint8_t*)0x7fff001fee45 = t505;
    *(uint8_t*)0x7fff001fee44 = t506;
    *(uint8_t*)0x7fff001fee43 = t507;
    *(uint8_t*)0x7fff001fee42 = t508;
    *(uint8_t*)0x7fff001fee41 = t509;
    *(uint64_t*)0x7fff001fee40 = v6091;

    // 0x1414a584b: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t510;
    *(uint8_t*)0x7fff001fee4e = t511;
    *(uint8_t*)0x7fff001fee4d = t512;
    *(uint8_t*)0x7fff001fee4c = t513;
    *(uint8_t*)0x7fff001fee4b = t514;
    *(uint8_t*)0x7fff001fee4a = t515;
    *(uint8_t*)0x7fff001fee49 = t516;
    *(uint64_t*)0x7fff001fee48 = v6196;

    // 0x1414a5859: movzx eax, al
    *(bytes<0>*)<sym> = t517;
    *(bytes<0>*)<sym> = t518;

    // 0x1414a5869: mov qword ptr [r12 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t519;
    *(uint8_t*)0x7fff001fee76 = t520;
    *(uint8_t*)0x7fff001fee75 = t521;
    *(uint8_t*)0x7fff001fee74 = t522;
    *(uint8_t*)0x7fff001fee73 = t523;
    *(uint8_t*)0x7fff001fee72 = t524;
    *(uint8_t*)0x7fff001fee71 = t525;
    *(uint64_t*)0x7fff001fee70 = v6302;

    // 0x1414a58f5: mov qword ptr [r12 + 0x50], r15
    *(uint8_t*)0x7fff001fee97 = t526;
    *(uint8_t*)0x7fff001fee96 = t527;
    *(uint8_t*)0x7fff001fee95 = t528;
    *(uint8_t*)0x7fff001fee94 = t529;
    *(uint8_t*)0x7fff001fee93 = t530;
    *(uint8_t*)0x7fff001fee92 = t531;
    *(uint8_t*)0x7fff001fee91 = t532;
    *(uint64_t*)0x7fff001fee90 = v6463;

    // 0x1414a591e: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t533;
    *(uint8_t*)0x7fff001fef2e = t534;
    *(uint8_t*)0x7fff001fef2d = t535;
    *(uint8_t*)0x7fff001fef2c = t536;
    *(uint8_t*)0x7fff001fef2b = t537;
    *(uint8_t*)0x7fff001fef2a = t538;
    *(uint8_t*)0x7fff001fef29 = t539;
    *(uint64_t*)0x7fff001fef28 = v6516;

    // 0x1414a595d: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t540;
    *(uint8_t*)0x7fff001fef36 = t541;
    *(uint8_t*)0x7fff001fef35 = t542;
    *(uint8_t*)0x7fff001fef34 = t543;
    *(uint8_t*)0x7fff001fef33 = t544;
    *(uint8_t*)0x7fff001fef32 = t545;
    *(uint8_t*)0x7fff001fef31 = t546;
    *(uint64_t*)0x7fff001fef30 = v6603;

    // 0x1414a597a: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t547;
    *(uint8_t*)0x7fff001fefb6 = t548;
    *(uint8_t*)0x7fff001fefb5 = t549;
    *(uint8_t*)0x7fff001fefb4 = t550;
    *(uint8_t*)0x7fff001fefb3 = t551;
    *(uint8_t*)0x7fff001fefb2 = t552;
    *(uint8_t*)0x7fff001fefb1 = t553;
    *(uint64_t*)0x7fff001fefb0 = v6638;

    // 0x1414a59cc: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t554;
    *(uint8_t*)0x7fff001fefde = t555;
    *(uint8_t*)0x7fff001fefdd = t556;
    *(uint8_t*)0x7fff001fefdc = t557;
    *(uint8_t*)0x7fff001fefdb = t558;
    *(uint8_t*)0x7fff001fefda = t559;
    *(uint8_t*)0x7fff001fefd9 = t560;
    *(uint64_t*)0x7fff001fefd8 = v6731;

    // 0x1404018a2: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x18;
    *(uint64_t*)0x7fff001fee38 = 0x1404018a7;

    // 0x1404018af: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x18;
    *(uint64_t*)0x7fff001feff8 = 0x1404018b3;

    // 0x2c5243c9acf73662: add byte ptr [rax], al
    *(uint8_t*)0x2c5243c9acf73662 = t561;
    *(uint8_t*)0x2c5243c9acf73662 = t561;

    // 0x2c5243c9acf73664: add byte ptr [rax], al
    *(uint8_t*)0x2c5243c9acf73662 = t562;
    *(uint8_t*)0x2c5243c9acf73662 = t562;

    // 0x2c5243c9acf73666: add byte ptr [rax], al
    *(uint8_t*)0x2c5243c9acf73662 = t563;
    *(uint8_t*)0x2c5243c9acf73662 = t563;

    // 0x2c5243c9acf73668: add byte ptr [rax], al
    *(uint8_t*)0x2c5243c9acf73662 = t564;
    *(uint8_t*)0x2c5243c9acf73662 = t564;

    // 0x2c5243c9acf7366a: add byte ptr [rax], al
    *(uint8_t*)0x2c5243c9acf73662 = t565;
    *(uint8_t*)0x2c5243c9acf73662 = t565;

    // 0x2c5243c9acf7366c: add byte ptr [rax], al
    *(uint8_t*)0x2c5243c9acf73662 = t566;
    *(uint8_t*)0x2c5243c9acf73662 = t566;

    // 0x2c5243c9acf7366e: add byte ptr [rax], al
    *(uint8_t*)0x2c5243c9acf73662 = t567;
    *(uint8_t*)0x2c5243c9acf73662 = t567;

    // 0x2c5243c9acf73670: add byte ptr [rax], al
    *(uint8_t*)0x2c5243c9acf73662 = t568;
    *(uint8_t*)0x2c5243c9acf73662 = t568;

    // 0x2c5243c9acf73672: add byte ptr [rax], al
    *(uint8_t*)0x2c5243c9acf73662 = t569;
    *(uint8_t*)0x2c5243c9acf73662 = t569;

    // 0x2c5243c9acf73674: add byte ptr [rax], al
    *(uint8_t*)0x2c5243c9acf73662 = t570;
    *(uint8_t*)0x2c5243c9acf73662 = t570;

    // 0x2c5243c9acf73676: add byte ptr [rax], al
    *(uint8_t*)0x2c5243c9acf73662 = t571;
    *(uint8_t*)0x2c5243c9acf73662 = t571;

    // 0x2c5243c9acf73678: add byte ptr [rax], al
    *(uint8_t*)0x2c5243c9acf73662 = t572;
    *(uint8_t*)0x2c5243c9acf73662 = t572;

    // 0x2c5243c9acf7367a: add byte ptr [rax], al
    *(uint8_t*)0x2c5243c9acf73662 = t573;
    *(uint8_t*)0x2c5243c9acf73662 = t573;

    // 0x2c5243c9acf7367c: add byte ptr [rax], al
    *(uint8_t*)0x2c5243c9acf73662 = t574;
    *(uint8_t*)0x2c5243c9acf73662 = t574;

    // 0x2c5243c9acf7367e: add byte ptr [rax], al
    *(uint8_t*)0x2c5243c9acf73662 = t575;
    *(uint8_t*)0x2c5243c9acf73662 = t575;

    // 0x2c5243c9acf73680: add byte ptr [rax], al
    *(uint8_t*)0x2c5243c9acf73662 = t576;
    *(uint8_t*)0x2c5243c9acf73662 = t576;

    // 0x2c5243c9acf73682: add byte ptr [rax], al
    *(uint8_t*)0x2c5243c9acf73662 = t577;
    *(uint8_t*)0x2c5243c9acf73662 = t577;

    // 0x2c5243c9acf73684: add byte ptr [rax], al
    *(uint8_t*)0x2c5243c9acf73662 = t578;
    *(uint8_t*)0x2c5243c9acf73662 = t578;

    // 0x2c5243c9acf73686: add byte ptr [rax], al
    *(uint8_t*)0x2c5243c9acf73662 = t579;
    *(uint8_t*)0x2c5243c9acf73662 = t579;

    // 0x2c5243c9acf73688: add byte ptr [rax], al
    *(uint8_t*)0x2c5243c9acf73662 = t580;
    *(uint8_t*)0x2c5243c9acf73662 = t580;

    // 0x2c5243c9acf7368a: add byte ptr [rax], al
    *(uint8_t*)0x2c5243c9acf73662 = t581;
    *(uint8_t*)0x2c5243c9acf73662 = t581;

    // 0x2c5243c9acf7368c: add byte ptr [rax], al
    *(uint8_t*)0x2c5243c9acf73662 = t582;
    *(uint8_t*)0x2c5243c9acf73662 = t582;

    // 0x2c5243c9acf7368e: add byte ptr [rax], al
    *(uint8_t*)0x2c5243c9acf73662 = t583;
    *(uint8_t*)0x2c5243c9acf73662 = t583;

    // 0x2c5243c9acf73690: add byte ptr [rax], al
    *(uint8_t*)0x2c5243c9acf73662 = t584;
    *(uint8_t*)0x2c5243c9acf73662 = t584;

    // 0x2c5243c9acf73692: add byte ptr [rax], al
    *(uint8_t*)0x2c5243c9acf73662 = t585;
    *(uint8_t*)0x2c5243c9acf73662 = t585;

    // 0x2c5243c9acf73694: add byte ptr [rax], al
    *(uint8_t*)0x2c5243c9acf73662 = t586;
    *(uint8_t*)0x2c5243c9acf73662 = t586;

    // 0x2c5243c9acf73696: add byte ptr [rax], al
    *(uint8_t*)0x2c5243c9acf73662 = t587;
    *(uint8_t*)0x2c5243c9acf73662 = t587;

    // 0x2c5243c9acf73698: add byte ptr [rax], al
    *(uint8_t*)0x2c5243c9acf73662 = t588;
    *(uint8_t*)0x2c5243c9acf73662 = t588;

    // 0x2c5243c9acf7369a: add byte ptr [rax], al
    *(uint8_t*)0x2c5243c9acf73662 = t589;
    *(uint8_t*)0x2c5243c9acf73662 = t589;

    // 0x2c5243c9acf7369c: add byte ptr [rax], al
    *(uint8_t*)0x2c5243c9acf73662 = t590;
    *(uint8_t*)0x2c5243c9acf73662 = t590;

    // 0x2c5243c9acf7369e: add byte ptr [rax], al
    *(uint8_t*)0x2c5243c9acf73662 = t591;
    *(uint8_t*)0x2c5243c9acf73662 = t591;

    // 0x2c5243c9acf736a0: add byte ptr [rax], al
    *(uint8_t*)0x2c5243c9acf73662 = t592;
    *(uint8_t*)0x2c5243c9acf73662 = t592;

    // 0x2c5243c9acf736a2: add byte ptr [rax], al
    *(uint8_t*)0x2c5243c9acf73662 = t593;
    *(uint8_t*)0x2c5243c9acf73662 = t593;

    // 0x2c5243c9acf736a4: add byte ptr [rax], al
    *(uint8_t*)0x2c5243c9acf73662 = t594;
    *(uint8_t*)0x2c5243c9acf73662 = t594;

    // 0x2c5243c9acf736a6: add byte ptr [rax], al
    *(uint8_t*)0x2c5243c9acf73662 = t595;
    *(uint8_t*)0x2c5243c9acf73662 = t595;

    // 0x2c5243c9acf736a8: add byte ptr [rax], al
    *(uint8_t*)0x2c5243c9acf73662 = t596;
    *(uint8_t*)0x2c5243c9acf73662 = t596;

    // 0x2c5243c9acf736aa: add byte ptr [rax], al
    *(uint8_t*)0x2c5243c9acf73662 = t597;
    *(uint8_t*)0x2c5243c9acf73662 = t597;

    // 0x2c5243c9acf736ac: add byte ptr [rax], al
    *(uint8_t*)0x2c5243c9acf73662 = t598;
    *(uint8_t*)0x2c5243c9acf73662 = t598;

    // 0x2c5243c9acf736ae: add byte ptr [rax], al
    *(uint8_t*)0x2c5243c9acf73662 = t599;
    *(uint8_t*)0x2c5243c9acf73662 = t599;

    // 0x2c5243c9acf736b0: add byte ptr [rax], al
    *(uint8_t*)0x2c5243c9acf73662 = t600;
    *(uint8_t*)0x2c5243c9acf73662 = t600;

    // 0x2c5243c9acf736b2: add byte ptr [rax], al
    *(uint8_t*)0x2c5243c9acf73662 = t601;
    *(uint8_t*)0x2c5243c9acf73662 = t601;

    // 0x2c5243c9acf736b4: add byte ptr [rax], al
    *(uint8_t*)0x2c5243c9acf73662 = t602;
    *(uint8_t*)0x2c5243c9acf73662 = t602;

    // 0x2c5243c9acf736b6: add byte ptr [rax], al
    *(uint8_t*)0x2c5243c9acf73662 = t603;
    *(uint8_t*)0x2c5243c9acf73662 = t603;
```
