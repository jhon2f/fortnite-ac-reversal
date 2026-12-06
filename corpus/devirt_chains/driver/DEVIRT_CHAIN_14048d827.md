# Devirtualized pseudocode — chain driver_14048d827

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14048d827` |
| seed | `0x677c0a0eff5582a0` |
| insns_emulated | `3579` |
| expected_insns | `811` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1524` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 774 |
| raw mem_writes | 6410 |
| stmts after lifting | 1856 |
| constant-only writes before fold | 987 |
| constant-only writes after fold  | 987 |
| byte-stores coalesced | 94 |
| stmts killed by DCE | 501 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.33 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1526
```

## CSE common sub-expressions

```
    t1 = (v2828 - v2826)
    t2 = (v2843 + v2819)
    t3 = (v2859 + v2851)
    t4 = (v2914 + v2895)
    t5 = (v3029 - v2830)
    t6 = (v3031 - v2937)
    t7 = (v3047 + v3039)
    t8 = (v3090 - v3077)
    t9 = (v3106 + v3098)
   t10 = (v2937 + v2830)
   t11 = (v3116 + v3077)
   t12 = (v3124 + v3132)
   t13 = (v3914 ^ v3912)
   t14 = (v3916 * v3912)
   t15 = (v3927 >> 0x3c)
   t16 = (v3936 >> 0x20)
   t17 = (v3938 >> (zext<64>(extract<7:0>(v3929)) & 0x3f))
   t18 = (v3945 ^ v3923)
   t19 = (v3960 * v3912)
   t20 = (v3973 ^ v3971)
   t21 = (v3975 * v3971)
   t22 = (v3986 >> 0x3c)
   t23 = (v3995 >> 0x20)
   t24 = (v3997 >> (zext<64>(extract<7:0>(v3988)) & 0x3f))
   t25 = (v4004 ^ v3982)
   t26 = (v4011 * v3971)
   t27 = (v4018 ^ v3967)
   t28 = (v4029 + v4022)
   t29 = (v4041 ^ v4039)
   t30 = (v4043 * v4039)
   t31 = (v4054 >> 0x3c)
   t32 = (v4063 >> 0x20)
   t33 = (v4065 >> (zext<64>(extract<7:0>(v4056)) & 0x3f))
   t34 = (v4072 ^ v4050)
   t35 = (v4079 * v4039)
   t36 = (v4086 ^ v3967)
   t37 = (v4099 ^ v4097)
   t38 = (v4101 * v4097)
   t39 = (v4112 >> 0x3c)
   t40 = (v4121 >> 0x20)
   t41 = (v4123 >> (zext<64>(extract<7:0>(v4114)) & 0x3f))
   t42 = (v4137 ^ v4090)
   t43 = (v4130 ^ v4108)
   t44 = (v4146 * v4097)
   t45 = (v4153 ^ v3967)
   t46 = (v4164 ^ v4157)
   t47 = (v4166 | v4139)
   t48 = concat(0x0, ((v4185 == 1) ? 0x1 : 0x0))
   t49 = (v3285 ^ v4189)
   t50 = (v4191 * v4189)
   t51 = (v4202 >> 0x3c)
   t52 = (v4211 >> 0x20)
   t53 = (v4213 >> (zext<64>(extract<7:0>(v4204)) & 0x3f))
   t54 = (v4220 ^ v4198)
   t55 = (v4227 * v4189)
   t56 = (v4234 ^ v3967)
   t57 = concat(0x0, ((v4260 == 1) ? 0x1 : 0x0))
   t58 = zext<?>(v4319)
   t59 = (v4031 * v4320)
   t60 = (v4509 - v4483)
   t61 = (v4511 + 0x29848)
   t62 = (v4527 + v4483)
   t63 = (v4736 - v4728)
   t64 = (v4746 + v4738)
   t65 = (v4772 ^ v4768)
   t66 = (v4774 * v4768)
   t67 = (v4785 >> 0x3c)
   t68 = (v4794 >> 0x20)
   t69 = (v4796 >> (zext<64>(extract<7:0>(v4787)) & 0x3f))
   t70 = (v4812 ^ v4810)
   t71 = (v4814 * v4810)
   t72 = (v4825 >> 0x3c)
   t73 = (v4834 >> 0x20)
   t74 = (v4836 >> (zext<64>(extract<7:0>(v4827)) & 0x3f))
   t75 = (v4803 ^ v4781)
   t76 = (v4850 * v4768)
   t77 = (v4843 ^ v4821)
   t78 = (v4861 * v4810)
   t79 = (v4857 ^ v4868)
   t80 = (v4879 ^ v4872)
   t81 = (v4890 ^ v4888)
   t82 = (v4892 * v4888)
   t83 = (v4903 >> 0x3c)
   t84 = (v4912 >> 0x20)
   t85 = (v4914 >> (zext<64>(extract<7:0>(v4905)) & 0x3f))
   t86 = (v4921 ^ v4899)
   t87 = (v4928 * v4888)
   t88 = (v4935 ^ v4868)
   t89 = (v4946 ^ v4939)
   t90 = (v4968 - v4760)
   t91 = (v4948 | v4881)
   t92 = concat(extract<63:8>(v4881), ((v5000 == 1) ? 0x1 : 0x0))
   t93 = (v5006 ^ v5004)
   t94 = (v5008 * v5004)
   t95 = (v5019 >> 0x3c)
   t96 = (v5028 >> 0x20)
   t97 = (v5030 >> (zext<64>(extract<7:0>(v5021)) & 0x3f))
   t98 = concat(extract<63:8>(v4881), (((v5000 == 1) ? 0x1 : 0x0) & 0x1))
   t99 = (v5037 ^ v5015)
  t100 = (v5051 * v5004)
  t101 = (v5058 ^ v4868)
  t102 = concat(0x0, ((v5084 == 1) ? 0x1 : 0x0))
  t103 = (v5092 ^ v5090)
  t104 = (v5094 * v5090)
  t105 = (v5105 >> 0x3c)
  t106 = (v5114 >> 0x20)
  t107 = (v5116 >> (zext<64>(extract<7:0>(v5107)) & 0x3f))
  t108 = zext<?>(v5131)
  t109 = zext<?>(v5134)
  t110 = (v5123 ^ v5101)
  t111 = (v5155 * v5090)
  t112 = (v5162 ^ v4868)
  t113 = (v5184 - v4760)
  t114 = (v5186 - v4991)
  t115 = (v5244 + v5194)
  t116 = (v5246 * v5142)
  t117 = (v4991 + v5401)
  t118 = (v5416 + v4760)
  t119 = (v5426 - v5418)
  t120 = (v5626 - v4760)
  t121 = (v5628 - v4991)
  t122 = (v5636 - v5401)
  t123 = (v5644 - v5449)
  t124 = (v5660 + v5652)
  t125 = (v5418 + v3216)
  t126 = (v5670 + v5449)
  t127 = (v5686 + v5678)
  t128 = (v5723 * v5725)
  t129 = (v5735 & v5731)
  t130 = (v5733 >> 0x24)
  t131 = zext<?>(v5780)
  t132 = (v5757 & v5731)
  t133 = zext<?>(v5804)
  t134 = (v5805 << 0x24)
  t135 = (v5813 | v5789)
  t136 = (v5827 + v5820)
  t137 = (v5827 + v2815)
  t138 = (v5829 - v5727)
  t139 = (v5831 - v5727)
  t140 = (v5727 + v5849)
  t141 = (v5853 - v5849)
  t142 = (v5725 - v5861)
  t143 = (v6011 * v6003)
  t144 = (v6028 - v6013)
  t145 = (v6086 | v5135)
  t146 = (v6102 | v6104)
  t147 = (v6131 | v6104)
  t148 = (v6182 * v6189)
  t149 = (v6195 - v6191)
  t150 = (v6189 - v6191)
  t151 = (v2875 + v5861)
  t152 = (v6213 + v6191)
  t153 = (v6205 - v6223)
  t154 = (v6215 + v6223)
  t155 = (v6243 + v6235)
  t156 = (v6291 - v6293)
  t157 = (v6303 + v6295)
  t158 = (v6305 * v6124)
  t159 = (v6315 + v6323)
  t160 = (v6346 - v5820)
  t161 = (v6348 * v6124)
  t162 = (v6356 + v5820)
  t163 = (v6379 + v6381)
  t164 = (v6003 - v6381)
  t165 = (v6383 + v6399)
  t166 = (v6391 - v6399)
  t167 = (v6409 * v6160)
  t168 = (v6417 + v6401)
  t169 = (v6167 * v6446)
  t170 = -(v6454)
  t171 = (v6446 - v6454)
  t172 = (v6468 + v6492)
  t173 = (v6484 - v6492)
  t174 = (v6557 * v6565)
  t175 = (v6573 - v6567)
  t176 = (v6591 + v6589)
  t177 = (v6601 + v6567)
  t178 = (v6617 + v6609)
  t179 = (v6650 + v5166)
  t180 = (v6652 * v5135)
  t181 = (v6676 + v6660)
  t182 = (v6715 * v6565)
  t183 = (v6705 - v6723)
  t184 = (v6735 + v6727)
  t185 = (v6727 - v6745)
  t186 = (v6749 + v6757)
  t187 = (v6779 + v6723)
  t188 = (v6787 + v6745)
  t189 = (v6811 + v6803)
  t190 = (v6813 + v5702)
  t191 = extract<63:56>(v2048)
  t192 = extract<55:48>(v2048)
  t193 = extract<47:40>(v2048)
  t194 = extract<39:32>(v2048)
  t195 = extract<31:24>(v2048)
  t196 = extract<23:16>(v2048)
  t197 = extract<15:8>(v2048)
  t198 = extract<63:56>(v2050)
  t199 = extract<55:48>(v2050)
  t200 = extract<47:40>(v2050)
  t201 = extract<39:32>(v2050)
  t202 = extract<31:24>(v2050)
  t203 = extract<23:16>(v2050)
  t204 = extract<15:8>(v2050)
  t205 = extract<63:56>(v2054)
  t206 = extract<55:48>(v2054)
  t207 = extract<47:40>(v2054)
  t208 = extract<39:32>(v2054)
  t209 = extract<31:24>(v2054)
  t210 = extract<23:16>(v2054)
  t211 = extract<15:8>(v2054)
  t212 = extract<63:56>(v2058)
  t213 = extract<55:48>(v2058)
  t214 = extract<47:40>(v2058)
  t215 = extract<39:32>(v2058)
  t216 = extract<31:24>(v2058)
  t217 = extract<23:16>(v2058)
  t218 = extract<15:8>(v2058)
  t219 = extract<63:56>(v2056)
  t220 = extract<55:48>(v2056)
  t221 = extract<47:40>(v2056)
  t222 = extract<39:32>(v2056)
  t223 = extract<31:24>(v2056)
  t224 = extract<23:16>(v2056)
  t225 = extract<15:8>(v2056)
  t226 = extract<63:56>(v2051)
  t227 = extract<55:48>(v2051)
  t228 = extract<47:40>(v2051)
  t229 = extract<39:32>(v2051)
  t230 = extract<31:24>(v2051)
  t231 = extract<23:16>(v2051)
  t232 = extract<15:8>(v2051)
  t233 = extract<63:56>(v2053)
  t234 = extract<55:48>(v2053)
  t235 = extract<47:40>(v2053)
  t236 = extract<39:32>(v2053)
  t237 = extract<31:24>(v2053)
  t238 = extract<23:16>(v2053)
  t239 = extract<15:8>(v2053)
  t240 = extract<63:56>(v2055)
  t241 = extract<55:48>(v2055)
  t242 = extract<47:40>(v2055)
  t243 = extract<39:32>(v2055)
  t244 = extract<31:24>(v2055)
  t245 = extract<23:16>(v2055)
  t246 = extract<15:8>(v2055)
  t247 = extract<63:56>(v2057)
  t248 = extract<55:48>(v2057)
  t249 = extract<47:40>(v2057)
  t250 = extract<39:32>(v2057)
  t251 = extract<31:24>(v2057)
  t252 = extract<23:16>(v2057)
  t253 = extract<15:8>(v2057)
  t254 = extract<63:56>(v2403)
  t255 = extract<55:48>(v2403)
  t256 = extract<47:40>(v2403)
  t257 = extract<39:32>(v2403)
  t258 = extract<31:24>(v2403)
  t259 = extract<23:16>(v2403)
  t260 = extract<15:8>(v2403)
  t261 = extract<63:56>(v2059)
  t262 = extract<55:48>(v2059)
  t263 = extract<47:40>(v2059)
  t264 = extract<39:32>(v2059)
  t265 = extract<31:24>(v2059)
  t266 = extract<23:16>(v2059)
  t267 = extract<15:8>(v2059)
  t268 = extract<63:56>(v2049)
  t269 = extract<55:48>(v2049)
  t270 = extract<47:40>(v2049)
  t271 = extract<39:32>(v2049)
  t272 = extract<31:24>(v2049)
  t273 = extract<23:16>(v2049)
  t274 = extract<15:8>(v2049)
  t275 = extract<63:56>(v2815)
  t276 = extract<55:48>(v2815)
  t277 = extract<47:40>(v2815)
  t278 = extract<39:32>(v2815)
  t279 = extract<31:24>(v2815)
  t280 = extract<23:16>(v2815)
  t281 = extract<15:8>(v2815)
  t282 = extract<63:56>(v2916)
  t283 = extract<55:48>(v2916)
  t284 = extract<47:40>(v2916)
  t285 = extract<39:32>(v2916)
  t286 = extract<31:24>(v2916)
  t287 = extract<23:16>(v2916)
  t288 = extract<15:8>(v2916)
  t289 = extract<63:56>(v3229)
  t290 = extract<55:48>(v3229)
  t291 = extract<47:40>(v3229)
  t292 = extract<39:32>(v3229)
  t293 = extract<31:24>(v3229)
  t294 = extract<23:16>(v3229)
  t295 = extract<15:8>(v3229)
  t296 = extract<63:56>(v3242)
  t297 = extract<55:48>(v3242)
  t298 = extract<47:40>(v3242)
  t299 = extract<39:32>(v3242)
  t300 = extract<31:24>(v3242)
  t301 = extract<23:16>(v3242)
  t302 = extract<15:8>(v3242)
  t303 = extract<63:56>(v3270)
  t304 = extract<55:48>(v3270)
  t305 = extract<47:40>(v3270)
  t306 = extract<39:32>(v3270)
  t307 = extract<31:24>(v3270)
  t308 = extract<23:16>(v3270)
  t309 = extract<15:8>(v3270)
  t310 = extract<63:56>(v3287)
  t311 = extract<55:48>(v3287)
  t312 = extract<47:40>(v3287)
  t313 = extract<39:32>(v3287)
  t314 = extract<31:24>(v3287)
  t315 = extract<23:16>(v3287)
  t316 = extract<15:8>(v3287)
  t317 = (v4238 - v4245)
  t318 = (extract<31:0>(v4264) & extract<31:0>(v4187))
  t319 = extract<63:56>(v4320)
  t320 = extract<55:48>(v4320)
  t321 = extract<47:40>(v4320)
  t322 = extract<39:32>(v4320)
  t323 = extract<31:24>(v4319)
  t324 = extract<23:16>(v4319)
  t325 = extract<15:8>(v4319)
  t326 = (v5062 - v5069)
  t327 = (((v5000 == 1) ? 0x1 : 0x0) & 0x1)
  t328 = zext<?>(v5130)
  t329 = (extract<31:0>(v5088) & v5131)
  t330 = extract<63:56>(v5135)
  t331 = extract<55:48>(v5135)
  t332 = extract<47:40>(v5135)
  t333 = extract<39:32>(v5135)
  t334 = extract<31:24>(v5134)
  t335 = extract<23:16>(v5134)
  t336 = extract<15:8>(v5134)
  t337 = extract<63:56>(v5166)
  t338 = extract<55:48>(v5166)
  t339 = extract<47:40>(v5166)
  t340 = extract<39:32>(v5166)
  t341 = extract<31:24>(v5166)
  t342 = extract<23:16>(v5166)
  t343 = extract<15:8>(v5166)
  t344 = extract<63:56>(v5702)
  t345 = extract<55:48>(v5702)
  t346 = extract<47:40>(v5702)
  t347 = extract<39:32>(v5702)
  t348 = extract<31:24>(v5702)
  t349 = extract<23:16>(v5702)
  t350 = extract<15:8>(v5702)
  t351 = ((extract<31:0>(v5765) + 0xffffffff) + 0x1)
  t352 = (v5789 - v5737)
  t353 = (v5780 + zext<?>(v5798))
  t354 = extract<63:56>(v5869)
  t355 = extract<55:48>(v5869)
  t356 = extract<47:40>(v5869)
  t357 = extract<39:32>(v5869)
  t358 = extract<31:24>(v5869)
  t359 = extract<23:16>(v5869)
  t360 = extract<15:8>(v5869)
  t361 = extract<63:56>(v5888)
  t362 = extract<55:48>(v5888)
  t363 = extract<47:40>(v5888)
  t364 = extract<39:32>(v5888)
  t365 = extract<31:24>(v5888)
  t366 = extract<23:16>(v5888)
  t367 = extract<15:8>(v5888)
  t368 = extract<63:56>((v2875 + v5861))
  t369 = extract<55:48>((v2875 + v5861))
  t370 = extract<47:40>((v2875 + v5861))
  t371 = extract<39:32>((v2875 + v5861))
  t372 = extract<31:24>((v2875 + v5861))
  t373 = extract<23:16>((v2875 + v5861))
  t374 = extract<15:8>((v2875 + v5861))
  t375 = extract<63:56>(v6013)
  t376 = extract<55:48>(v6013)
  t377 = extract<47:40>(v6013)
  t378 = extract<39:32>(v6013)
  t379 = extract<31:24>(v6013)
  t380 = extract<23:16>(v6013)
  t381 = extract<15:8>(v6013)
  t382 = extract<63:56>(v6046)
  t383 = extract<55:48>(v6046)
  t384 = extract<47:40>(v6046)
  t385 = extract<39:32>(v6046)
  t386 = extract<31:24>(v6046)
  t387 = extract<23:16>(v6046)
  t388 = extract<15:8>(v6046)
  t389 = extract<63:56>(v6088)
  t390 = extract<55:48>(v6088)
  t391 = extract<47:40>(v6088)
  t392 = extract<39:32>(v6088)
  t393 = extract<31:24>(v6088)
  t394 = extract<23:16>(v6088)
  t395 = extract<15:8>(v6088)
  t396 = extract<63:56>(v6267)
  t397 = extract<55:48>(v6267)
  t398 = extract<47:40>(v6267)
  t399 = extract<39:32>(v6267)
  t400 = extract<31:24>(v6267)
  t401 = extract<23:16>(v6267)
  t402 = extract<15:8>(v6267)
  t403 = extract<63:56>(v6257)
  t404 = extract<55:48>(v6257)
  t405 = extract<47:40>(v6257)
  t406 = extract<39:32>(v6257)
  t407 = extract<31:24>(v6257)
  t408 = extract<23:16>(v6257)
  t409 = extract<15:8>(v6257)
  t410 = extract<63:56>(v6327)
  t411 = extract<55:48>(v6327)
  t412 = extract<47:40>(v6327)
  t413 = extract<39:32>(v6327)
  t414 = extract<31:24>(v6327)
  t415 = extract<23:16>(v6327)
  t416 = extract<15:8>(v6327)
  t417 = extract<63:56>(v6360)
  t418 = extract<55:48>(v6360)
  t419 = extract<47:40>(v6360)
  t420 = extract<39:32>(v6360)
  t421 = extract<31:24>(v6360)
  t422 = extract<23:16>(v6360)
  t423 = extract<15:8>(v6360)
  t424 = extract<63:56>(v6421)
  t425 = extract<55:48>(v6421)
  t426 = extract<47:40>(v6421)
  t427 = extract<39:32>(v6421)
  t428 = extract<31:24>(v6421)
  t429 = extract<23:16>(v6421)
  t430 = extract<15:8>(v6421)
  t431 = extract<63:56>(v6516)
  t432 = extract<55:48>(v6516)
  t433 = extract<47:40>(v6516)
  t434 = extract<39:32>(v6516)
  t435 = extract<31:24>(v6516)
  t436 = extract<23:16>(v6516)
  t437 = extract<15:8>(v6516)
  t438 = extract<63:56>(v6631)
  t439 = extract<55:48>(v6631)
  t440 = extract<47:40>(v6631)
  t441 = extract<39:32>(v6631)
  t442 = extract<31:24>(v6631)
  t443 = extract<23:16>(v6631)
  t444 = extract<15:8>(v6631)
  t445 = extract<63:56>(v6684)
  t446 = extract<55:48>(v6684)
  t447 = extract<47:40>(v6684)
  t448 = extract<39:32>(v6684)
  t449 = extract<31:24>(v6684)
  t450 = extract<23:16>(v6684)
  t451 = extract<15:8>(v6684)
  t452 = extract<7:0>(v6889)
  t453 = (0x2 * extract<7:0>(v6889))
  t454 = (0x3 * extract<7:0>(v6889))
  t455 = (0x4 * extract<7:0>(v6889))
  t456 = (0x5 * extract<7:0>(v6889))
  t457 = (0x6 * extract<7:0>(v6889))
  t458 = (0x7 * extract<7:0>(v6889))
  t459 = (0x8 * extract<7:0>(v6889))
  t460 = (0x9 * extract<7:0>(v6889))
  t461 = (0xa * extract<7:0>(v6889))
  t462 = (0xb * extract<7:0>(v6889))
  t463 = (0xc * extract<7:0>(v6889))
  t464 = (0xd * extract<7:0>(v6889))
  t465 = (0xe * extract<7:0>(v6889))
  t466 = (0xf * extract<7:0>(v6889))
  t467 = (0x10 * extract<7:0>(v6889))
  t468 = (0x11 * extract<7:0>(v6889))
  t469 = (0x12 * extract<7:0>(v6889))
  t470 = (0x13 * extract<7:0>(v6889))
  t471 = (0x14 * extract<7:0>(v6889))
  t472 = (0x15 * extract<7:0>(v6889))
  t473 = (0x16 * extract<7:0>(v6889))
  t474 = (0x17 * extract<7:0>(v6889))
  t475 = (0x18 * extract<7:0>(v6889))
  t476 = (0x19 * extract<7:0>(v6889))
  t477 = (0x1a * extract<7:0>(v6889))
  t478 = (0x1b * extract<7:0>(v6889))
  t479 = (0x1c * extract<7:0>(v6889))
  t480 = (0x1d * extract<7:0>(v6889))
  t481 = (0x1e * extract<7:0>(v6889))
  t482 = (0x1f * extract<7:0>(v6889))
  t483 = (0x20 * extract<7:0>(v6889))
  t484 = (0x21 * extract<7:0>(v6889))
  t485 = (0x22 * extract<7:0>(v6889))
  t486 = (0x23 * extract<7:0>(v6889))
  t487 = (0x24 * extract<7:0>(v6889))
  t488 = (0x25 * extract<7:0>(v6889))
  t489 = (0x26 * extract<7:0>(v6889))
  t490 = (0x27 * extract<7:0>(v6889))
  t491 = (0x28 * extract<7:0>(v6889))
  t492 = (0x29 * extract<7:0>(v6889))
  t493 = (0x2a * extract<7:0>(v6889))
  t494 = (0x2b * extract<7:0>(v6889))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14113b64e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14266b541: mov rbp, rsp
    rbp = v2770;

    // 0x14266b54b: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x14266b565: mov r10, rcx
    r10 = v2811;

    // 0x14266b568: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x14266b584: mov rcx, rsi
    rcx = v2815;

    // 0x14266b587: mov r9, rsi
    r9 = v2815;

    // 0x14266b591: sub rcx, rdi
    rcx = t1;

    // 0x14266b594: add rcx, rax
    rcx = t2;

    // 0x14266b5a1: add r8, rcx
    r8 = t3;

    // 0x14266b5a4: imul r8, r10
    r8 = v2861;

    // 0x14266b5ca: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14266b5cf: add rax, rcx
    rax = t4;

    // 0x14266b5f5: mov r11, rcx
    r11 = v2961;

    // 0x14266b60a: mov rbx, rcx
    rbx = v2982;

    // 0x14266b620: mov rcx, rdx
    rcx = v2792;

    // 0x14266b62b: mov rax, rdi
    rax = v2826;

    // 0x14266b62e: sub rax, r9
    rax = t5;

    // 0x14266b631: sub rax, r14
    rax = t6;

    // 0x14266b63e: add rdx, rax
    rdx = t7;

    // 0x14266b641: mov rax, rsi
    rax = v3016;

    // 0x14266b644: or rax, r11
    rax = v2963;

    // 0x14266b64b: imul rdx, rax
    rdx = v3049;

    // 0x14266b65f: sub rax, rdx
    rax = t8;

    // 0x14266b66c: add rsi, rax
    rsi = t9;

    // 0x14266b66f: add r14, r9
    r14 = t10;

    // 0x14266b672: add r14, rdx
    r14 = t11;

    // 0x14266b675: imul rsi, r10
    rsi = v3108;

    // 0x14266b67d: add r14, rsi
    r14 = t12;

    // 0x14266b69a: mov r9, rcx
    r9 = v3014;

    // 0x14266b6b4: imul rsi, rbx
    rsi = v3196;

    // 0x14266b6bb: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14266b6c3: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14266b6cf: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x14266b6d8: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x14266b6e0: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x14266b6ec: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x14266b6f8: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x14266b700: mov r15, qword ptr [r12 + 0x158]
    r15 = v2059;

    // 0x14266b708: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x14266b732: imul r8, r11
    r8 = v3331;

    // 0x14266b75c: imul r9, r10
    r9 = v3370;

    // 0x14266b767: mov rax, rdx
    rax = v3283;

    // 0x14266b797: add rdi, r8
    rdi = v3428;

    // 0x14266b7c9: mov rax, rdi
    rax = v3447;

    // 0x14266b7d0: mov r9, rdi
    r9 = v3447;

    // 0x14266b81b: mov rcx, rdi
    rcx = v3447;

    // 0x14266b8a9: mov r13, qword ptr [rbp - 0x88]
    r13 = v3014;

    // 0x14266b8c7: mov r12, qword ptr [rbp - 0x10]
    r12 = v2982;

    // 0x14266b8cb: imul rax, r12
    rax = v3868;

    // 0x14266b8cf: mov rdi, r14
    rdi = v3762;

    // 0x14266b8db: imul rdi, qword ptr [rbp - 8]
    rdi = v3892;

    // 0x14266b8ea: mov r8, r15
    r8 = v3285;

    // 0x14266b8ed: xor r8, rdx
    r8 = t13;

    // 0x14266b8f0: imul r8, rdx
    r8 = t14;

    // 0x14266b8f4: mov rcx, r8
    rcx = v3923;

    // 0x14266b8f7: shr rcx, 0x3c
    rcx = t15;

    // 0x14266b8fb: mov r9, r8
    r9 = v3923;

    // 0x14266b8fe: shr r9, 0x20
    r9 = t16;

    // 0x14266b902: shr r9, cl
    r9 = t17;

    // 0x14266b908: xor r9, r8
    r9 = t18;

    // 0x14266b90b: imul r9, rdx
    r9 = t19;

    // 0x14266b919: mov rdx, r15
    rdx = v3285;

    // 0x14266b91c: xor rdx, rax
    rdx = t20;

    // 0x14266b91f: imul rdx, rax
    rdx = t21;

    // 0x14266b923: mov rcx, rdx
    rcx = v3982;

    // 0x14266b926: shr rcx, 0x3c
    rcx = t22;

    // 0x14266b92a: mov r10, rdx
    r10 = v3982;

    // 0x14266b92d: shr r10, 0x20
    r10 = t23;

    // 0x14266b931: shr r10, cl
    r10 = t24;

    // 0x14266b934: xor r10, rdx
    r10 = t25;

    // 0x14266b937: imul r10, rax
    r10 = t26;

    // 0x14266b93b: xor r10, r9
    r10 = t27;

    // 0x14266b948: add r8, r10
    r8 = t28;

    // 0x14266b955: mov r10, r15
    r10 = v3285;

    // 0x14266b958: xor r10, rdx
    r10 = t29;

    // 0x14266b95b: imul r10, rdx
    r10 = t30;

    // 0x14266b95f: mov rcx, r10
    rcx = v4050;

    // 0x14266b962: shr rcx, 0x3c
    rcx = t31;

    // 0x14266b966: mov rax, r10
    rax = v4050;

    // 0x14266b969: shr rax, 0x20
    rax = t32;

    // 0x14266b96d: shr rax, cl
    rax = t33;

    // 0x14266b970: xor rax, r10
    rax = t34;

    // 0x14266b973: imul rax, rdx
    rax = t35;

    // 0x14266b977: xor rax, r9
    rax = t36;

    // 0x14266b984: mov r10, r15
    r10 = v3285;

    // 0x14266b987: xor r10, rdx
    r10 = t37;

    // 0x14266b98a: imul r10, rdx
    r10 = t38;

    // 0x14266b98e: mov rcx, r10
    rcx = v4108;

    // 0x14266b991: shr rcx, 0x3c
    rcx = t39;

    // 0x14266b995: mov r11, r10
    r11 = v4108;

    // 0x14266b998: shr r11, 0x20
    r11 = t40;

    // 0x14266b99c: shr r11, cl
    r11 = t41;

    // 0x14266b9a9: xor rcx, rax
    rcx = t42;

    // 0x14266b9ac: xor r11, r10
    r11 = t43;

    // 0x14266b9af: imul r11, rdx
    r11 = t44;

    // 0x14266b9b3: xor r11, r9
    r11 = t45;

    // 0x14266b9c0: xor rax, r11
    rax = t46;

    // 0x14266b9c5: or rax, rcx
    rax = t47;

    // 0x14266b9c8: sete bl
    rbx = t48;

    // 0x14266b9d5: xor r15, rax
    r15 = t49;

    // 0x14266b9d8: imul r15, rax
    r15 = t50;

    // 0x14266b9dc: mov rcx, r15
    rcx = v4198;

    // 0x14266b9df: shr rcx, 0x3c
    rcx = t51;

    // 0x14266b9e3: mov rdx, r15
    rdx = v4198;

    // 0x14266b9e6: shr rdx, 0x20
    rdx = t52;

    // 0x14266b9ea: shr rdx, cl
    rdx = t53;

    // 0x14266b9ed: xor rdx, r15
    rdx = t54;

    // 0x14266b9f0: imul rdx, rax
    rdx = t55;

    // 0x14266b9f4: xor rdx, r9
    rdx = t56;

    // 0x14266ba06: sete cl
    rcx = t57;

    // 0x14266ba09: mov r10, rcx
    r10 = v4262;

    // 0x14266ba16: mov r9, r14
    r9 = v3762;

    // 0x14266ba19: xor r9, rax
    r9 = v4266;

    // 0x14266ba20: mov rcx, r9
    rcx = v4277;

    // 0x14266ba27: mov rdx, r9
    rdx = v4277;

    // 0x14266ba3f: and r10d, ebx
    r10 = t58;

    // 0x14266ba57: mov rdi, r14
    rdi = v3762;

    // 0x14266ba5a: xor rdi, rsi
    rdi = v4349;

    // 0x14266ba61: mov rcx, rdi
    rcx = v4360;

    // 0x14266ba68: mov rax, rdi
    rax = v4360;

    // 0x14266ba86: mov rdi, r14
    rdi = v3762;

    // 0x14266ba89: xor rdi, rsi
    rdi = v4407;

    // 0x14266ba90: mov rcx, rdi
    rcx = v4418;

    // 0x14266ba97: mov r9, rdi
    r9 = v4418;

    // 0x14266bac5: imul r8, r10
    r8 = t59;

    // 0x14266bacc: mov r11, r12
    r11 = v3876;

    // 0x14266bae0: sub rdx, r8
    rdx = t60;

    // 0x14266bae3: add rdx, 0x29848
    rdx = t61;

    // 0x14266baea: imul rdx, rdi
    rdx = v4519;

    // 0x14266bafe: mov rdi, r14
    rdi = v3762;

    // 0x14266bb08: xor rdi, rsi
    rdi = v4540;

    // 0x14266bb0f: mov rcx, rdi
    rcx = v4562;

    // 0x14266bb16: mov r9, rdi
    r9 = v4562;

    // 0x14266bb2a: mov rbx, r11
    rbx = v4602;

    // 0x14266bb43: mov r11, rsi
    r11 = v4635;

    // 0x14266bb50: mov rdi, r14
    rdi = v3762;

    // 0x14266bb53: xor rdi, rsi
    rdi = v4639;

    // 0x14266bb5a: mov rcx, rdi
    rcx = v4650;

    // 0x14266bb61: mov r9, rdi
    r9 = v4650;

    // 0x14266bb89: add rdx, r8
    rdx = t62;

    // 0x14266bb8c: mov rax, r9
    rax = v4710;

    // 0x14266bb8f: sub rax, rdx
    rax = t63;

    // 0x14266bb9c: add rdi, rax
    rdi = t64;

    // 0x14266bba3: add rdi, rdx
    rdi = v4728;

    // 0x14266bbb0: mov r11, qword ptr [rbp - 0x20]
    r11 = v3270;

    // 0x14266bbb4: mov r8, r11
    r8 = v4770;

    // 0x14266bbb7: xor r8, rsi
    r8 = t65;

    // 0x14266bbba: imul r8, rsi
    r8 = t66;

    // 0x14266bbbe: mov rcx, r8
    rcx = v4781;

    // 0x14266bbc1: shr rcx, 0x3c
    rcx = t67;

    // 0x14266bbc5: mov rax, r8
    rax = v4781;

    // 0x14266bbc8: shr rax, 0x20
    rax = t68;

    // 0x14266bbcc: shr rax, cl
    rax = t69;

    // 0x14266bbd9: mov rbx, r11
    rbx = v4770;

    // 0x14266bbdc: xor rbx, r9
    rbx = t70;

    // 0x14266bbdf: imul rbx, r9
    rbx = t71;

    // 0x14266bbe3: mov rcx, rbx
    rcx = v4821;

    // 0x14266bbe6: shr rcx, 0x3c
    rcx = t72;

    // 0x14266bbea: mov rdx, rbx
    rdx = v4821;

    // 0x14266bbed: shr rdx, 0x20
    rdx = t73;

    // 0x14266bbf1: shr rdx, cl
    rdx = t74;

    // 0x14266bbf4: xor rax, r8
    rax = t75;

    // 0x14266bbf7: imul rax, rsi
    rax = t76;

    // 0x14266bbfb: xor rdx, rbx
    rdx = t77;

    // 0x14266bbfe: imul rdx, r9
    rdx = t78;

    // 0x14266bc02: xor rax, rdx
    rax = t79;

    // 0x14266bc0f: xor rsi, rax
    rsi = t80;

    // 0x14266bc1c: mov r8, r11
    r8 = v4770;

    // 0x14266bc1f: xor r8, rax
    r8 = t81;

    // 0x14266bc22: imul r8, rax
    r8 = t82;

    // 0x14266bc26: mov rcx, r8
    rcx = v4899;

    // 0x14266bc29: shr rcx, 0x3c
    rcx = t83;

    // 0x14266bc2d: mov r9, r8
    r9 = v4899;

    // 0x14266bc30: shr r9, 0x20
    r9 = t84;

    // 0x14266bc34: shr r9, cl
    r9 = t85;

    // 0x14266bc37: xor r9, r8
    r9 = t86;

    // 0x14266bc3a: imul r9, rax
    r9 = t87;

    // 0x14266bc3e: xor r9, rdx
    r9 = t88;

    // 0x14266bc4b: xor rax, r9
    rax = t89;

    // 0x14266bc51: mov r12, r13
    r12 = v3841;

    // 0x14266bc54: mov r10, qword ptr [rbp - 0x18]
    r10 = v2963;

    // 0x14266bc65: sub r9, rdi
    r9 = t90;

    // 0x14266bc6f: imul r9, rcx
    r9 = v4970;

    // 0x14266bc73: or rax, rsi
    rax = t91;

    // 0x14266bc76: sete sil
    rsi = t92;

    // 0x14266bc84: mov r8, r11
    r8 = v4770;

    // 0x14266bc87: xor r8, rax
    r8 = t93;

    // 0x14266bc8a: imul r8, rax
    r8 = t94;

    // 0x14266bc8e: mov rcx, r8
    rcx = v5015;

    // 0x14266bc91: shr rcx, 0x3c
    rcx = t95;

    // 0x14266bc95: mov rbx, r8
    rbx = v5015;

    // 0x14266bc98: shr rbx, 0x20
    rbx = t96;

    // 0x14266bc9c: shr rbx, cl
    rbx = t97;

    // 0x14266bc9f: and sil, r10b
    rsi = t98;

    // 0x14266bca2: xor rbx, r8
    rbx = t99;

    // 0x14266bca5: imul rbx, rax
    rbx = t100;

    // 0x14266bca9: xor rbx, rdx
    rbx = t101;

    // 0x14266bcbb: sete cl
    rcx = t102;

    // 0x14266bcbe: mov r10, rcx
    r10 = v5086;

    // 0x14266bccb: mov r8, r11
    r8 = v4770;

    // 0x14266bcce: xor r8, rax
    r8 = t103;

    // 0x14266bcd1: imul r8, rax
    r8 = t104;

    // 0x14266bcd5: mov rcx, r8
    rcx = v5101;

    // 0x14266bcd8: shr rcx, 0x3c
    rcx = t105;

    // 0x14266bcdc: mov r11, r8
    r11 = v5101;

    // 0x14266bcdf: shr r11, 0x20
    r11 = t106;

    // 0x14266bce3: shr r11, cl
    r11 = t107;

    // 0x14266bce6: movzx ecx, sil
    rcx = t108;

    // 0x14266bcea: and r10d, ecx
    r10 = t109;

    // 0x14266bced: mov r15, r10
    r15 = v5135;

    // 0x14266bcf4: xor r11, r8
    r11 = t110;

    // 0x14266bcf7: imul r11, rax
    r11 = t111;

    // 0x14266bcfb: xor r11, rdx
    r11 = t112;

    // 0x14266bd02: mov rax, r11
    rax = v5166;

    // 0x14266bd05: sub rax, rdi
    rax = t113;

    // 0x14266bd08: sub rax, r9
    rax = t114;

    // 0x14266bd15: mov r10, qword ptr [rbp - 0x58]
    r10 = v3300;

    // 0x14266bd19: mov rbx, r10
    rbx = v5204;

    // 0x14266bd1c: xor rbx, rsi
    rbx = v5202;

    // 0x14266bd23: mov rcx, rbx
    rcx = v5215;

    // 0x14266bd2a: mov r8, rbx
    r8 = v5215;

    // 0x14266bd3e: add rdx, rax
    rdx = t115;

    // 0x14266bd52: mov rbx, r10
    rbx = v5204;

    // 0x14266bd55: xor rbx, rax
    rbx = v5265;

    // 0x14266bd5c: mov rcx, rbx
    rcx = v5276;

    // 0x14266bd63: mov rsi, rbx
    rsi = v5276;

    // 0x14266bd6a: shr rsi, cl
    rsi = v5291;

    // 0x14266bd8e: mov rbx, r10
    rbx = v5204;

    // 0x14266bd91: mov r11, r10
    r11 = v5204;

    // 0x14266bd94: xor rbx, r8
    rbx = v5332;

    // 0x14266bd9b: mov rcx, rbx
    rcx = v5345;

    // 0x14266bda2: mov r14, rbx
    r14 = v5345;

    // 0x14266bdc3: imul rdx, r15
    rdx = t116;

    // 0x14266bdc7: mov r10, qword ptr [rbp - 8]
    r10 = v2813;

    // 0x14266bdd1: lea r13, [r9 + rdx]
    r13 = t117;

    // 0x14266bdd5: add r13, rdi
    r13 = t118;

    // 0x14266bde2: sub r14, r13
    r14 = t119;

    // 0x14266bdf0: imul r14, r8
    r14 = v5428;

    // 0x14266be04: mov rbx, r11
    rbx = v5336;

    // 0x14266be07: xor rbx, r8
    rbx = v5462;

    // 0x14266be0e: mov rcx, rbx
    rcx = v5473;

    // 0x14266be15: mov r15, rbx
    r15 = v5473;

    // 0x14266be40: mov r10, r8
    r10 = v5544;

    // 0x14266be4d: mov r8, r11
    r8 = v5336;

    // 0x14266be50: xor r8, r15
    r8 = v5548;

    // 0x14266be57: mov rcx, r8
    rcx = v5559;

    // 0x14266be5e: mov r11, r8
    r11 = v5559;

    // 0x14266be7f: mov rax, r11
    rax = v5608;

    // 0x14266be82: sub rax, rdi
    rax = t120;

    // 0x14266be85: sub rax, r9
    rax = t121;

    // 0x14266be88: sub rax, rdx
    rax = t122;

    // 0x14266be8b: sub rax, r14
    rax = t123;

    // 0x14266be98: add rcx, rax
    rcx = t124;

    // 0x14266be9b: add r13, qword ptr [rbp - 0x70]
    r13 = t125;

    // 0x14266be9f: add r13, r14
    r13 = t126;

    // 0x14266beac: add rax, r13
    rax = t127;

    // 0x14266beb3: mov r9, r10
    r9 = v5590;

    // 0x14266beb6: add rax, rcx
    rax = v5688;

    // 0x14266bebd: mov r13, qword ptr [rbp - 0x38]
    r13 = v4320;

    // 0x14266bec1: mov rax, r13
    rax = v5721;

    // 0x14266bec4: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2916;

    // 0x14266bec8: imul rax, rdi
    rax = t128;

    // 0x14266bed6: mov rbx, qword ptr [rbp - 0x68]
    rbx = v3242;

    // 0x14266beda: mov rdx, rbx
    rdx = v5733;

    // 0x14266bedd: and rdx, rcx
    rdx = t129;

    // 0x14266bee0: mov r14, qword ptr [rbp - 0x40]
    r14 = v3283;

    // 0x14266bee4: mov rsi, r14
    rsi = v5744;

    // 0x14266beeb: mov r8, rbx
    r8 = v5733;

    // 0x14266beee: sub r8, rsi
    r8 = v5755;

    // 0x14266bef1: shr rbx, 0x24
    rbx = t130;

    // 0x14266bef9: adc ebx, -1
    rbx = t131;

    // 0x14266befc: and r8, rcx
    r8 = t132;

    // 0x14266bf02: adc ebx, 0
    rbx = t133;

    // 0x14266bf05: shl rbx, 0x24
    rbx = t134;

    // 0x14266bf09: or rbx, r8
    rbx = t135;

    // 0x14266bf0c: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2895;

    // 0x14266bf10: lea rcx, [rdx + rbx]
    rcx = t136;

    // 0x14266bf14: add rdx, qword ptr [rbp - 0xb8]
    rdx = t137;

    // 0x14266bf1b: sub rcx, rax
    rcx = t138;

    // 0x14266bf1e: mov rsi, qword ptr [rbp - 0x30]
    rsi = v4491;

    // 0x14266bf22: imul rcx, rsi
    rcx = v5839;

    // 0x14266bf26: sub rdx, rax
    rdx = t139;

    // 0x14266bf29: add rax, rcx
    rax = t140;

    // 0x14266bf2c: sub rdx, rcx
    rdx = t141;

    // 0x14266bf33: sub rdi, rax
    rdi = t142;

    // 0x14266bf49: or rdi, qword ptr [rbp - 0x28]
    rdi = v3016;

    // 0x14266bf74: mov rax, r14
    rax = v5744;

    // 0x14266bf77: mov r15, r14
    r15 = v5744;

    // 0x14266bf7d: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3821;

    // 0x14266bf84: mov rdx, r13
    rdx = v5721;

    // 0x14266bf87: imul rdx, r15
    rdx = t143;

    // 0x14266bf92: sub rax, rdx
    rax = t144;

    // 0x14266bf95: mov r12, rsi
    r12 = v5847;

    // 0x14266bf98: imul rax, rsi
    rax = v6036;

    // 0x14266bfaa: imul r10, rsi
    r10 = v6061;

    // 0x14266bfb8: imul r12, rax
    r12 = v6067;

    // 0x14266bfbc: mov rcx, r12
    rcx = v6069;

    // 0x14266bfc3: mov rax, qword ptr [rbp - 0x10]
    rax = v4978;

    // 0x14266bfc7: or rax, qword ptr [rbp - 0x18]
    rax = t145;

    // 0x14266bfcb: or rdi, rax
    rdi = v6088;

    // 0x14266bfce: mov rdx, rdi
    rdx = v6095;

    // 0x14266bfd1: mov r12, qword ptr [rbp - 0x98]
    r12 = v5436;

    // 0x14266bfd8: or rdx, r12
    rdx = t146;

    // 0x14266bfdb: mov r14, r9
    r14 = v5700;

    // 0x14266bfde: or rdx, r9
    rdx = v6106;

    // 0x14266bfe1: mov r8, qword ptr [rbp - 0xa0]
    r8 = v4681;

    // 0x14266bfe8: or rdx, r8
    rdx = v6115;

    // 0x14266bfeb: mov r9, rax
    r9 = v6088;

    // 0x14266bfee: mov rsi, rax
    rsi = v6088;

    // 0x14266bff5: or r9, r12
    r9 = t147;

    // 0x14266bff8: or r9, r14
    r9 = v6146;

    // 0x14266bffb: or r9, r8
    r9 = v6153;

    // 0x14266bffe: or rdi, r8
    rdi = v6095;

    // 0x14266c013: or r8, rsi
    r8 = v6133;

    // 0x14266c016: mov rax, qword ptr [rbp - 0x48]
    rax = v5888;

    // 0x14266c01a: imul r8, rax
    r8 = t148;

    // 0x14266c01e: mov rsi, qword ptr [rbp - 0x50]
    rsi = v5869;

    // 0x14266c022: sub rsi, r8
    rsi = t149;

    // 0x14266c025: sub rax, r8
    rax = t150;

    // 0x14266c028: mov rcx, qword ptr [rbp - 0x80]
    rcx = t151;

    // 0x14266c02c: add rcx, r8
    rcx = t152;

    // 0x14266c02f: imul rsi, r12
    rsi = v6197;

    // 0x14266c033: sub rax, rsi
    rax = t153;

    // 0x14266c036: add rcx, rsi
    rcx = t154;

    // 0x14266c043: add r8, rcx
    r8 = t155;

    // 0x14266c04a: add r8, rax
    r8 = v6245;

    // 0x14266c04d: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v2673;

    // 0x14266c054: mov rax, qword ptr [rbp - 8]
    rax = v5702;

    // 0x14266c05f: mov rax, qword ptr [rbp - 0xc8]
    rax = v3229;

    // 0x14266c066: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5946;

    // 0x14266c06a: sub rax, rsi
    rax = t156;

    // 0x14266c077: add r8, rax
    r8 = t157;

    // 0x14266c087: imul r8, rdx
    r8 = t158;

    // 0x14266c08b: add rax, r8
    rax = t159;

    // 0x14266c092: mov rax, qword ptr [rbp - 0x68]
    rax = v3242;

    // 0x14266c096: sub rax, rbx
    rax = t160;

    // 0x14266c099: imul rax, rdx
    rax = t161;

    // 0x14266c09d: add rax, rbx
    rax = t162;

    // 0x14266c0a4: mov rax, qword ptr [rbp - 0x60]
    rax = v3821;

    // 0x14266c0a8: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6013;

    // 0x14266c0ac: add rax, rdx
    rax = t163;

    // 0x14266c0af: sub r15, rdx
    r15 = t164;

    // 0x14266c0b2: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6046;

    // 0x14266c0b6: add rax, rdx
    rax = t165;

    // 0x14266c0b9: sub r15, rdx
    r15 = t166;

    // 0x14266c0bc: imul r15, r9
    r15 = t167;

    // 0x14266c0c0: add r15, rax
    r15 = t168;

    // 0x14266c0ca: mov r8, rcx
    r8 = v6265;

    // 0x14266c0cd: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3287;

    // 0x14266c0d4: mov rax, qword ptr [rbp - 0xb0]
    rax = v3762;

    // 0x14266c0db: sub rcx, rax
    rcx = v6442;

    // 0x14266c0de: imul rdi, rcx
    rdi = t169;

    // 0x14266c0e2: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3300;

    // 0x14266c0e6: sub rdx, rax
    rdx = v6458;

    // 0x14266c0e9: add rax, rdi
    rax = v6454;

    // 0x14266c0ec: sub rdx, rdi
    rdx = t170;

    // 0x14266c0ef: sub rcx, rdi
    rcx = t171;

    // 0x14266c0f2: imul rdx, r12
    rdx = v6476;

    // 0x14266c0f6: add rax, rdx
    rax = t172;

    // 0x14266c0f9: sub rcx, rdx
    rcx = t173;

    // 0x14266c100: add rcx, rax
    rcx = v6496;

    // 0x14266c10a: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3216;

    // 0x14266c111: mov r9, qword ptr [rbp - 0xa8]
    r9 = v4710;

    // 0x14266c128: mov r11, qword ptr [rbp - 0x10]
    r11 = v6088;

    // 0x14266c12c: imul rax, r11
    rax = t174;

    // 0x14266c130: mov rdx, qword ptr [rbp - 0x90]
    rdx = v5608;

    // 0x14266c13a: sub rdx, rax
    rdx = t175;

    // 0x14266c13d: mov rsi, rdx
    rsi = v6581;

    // 0x14266c14a: add rdx, rsi
    rdx = t176;

    // 0x14266c150: add r9, rax
    r9 = t177;

    // 0x14266c15d: add rax, r9
    rax = t178;

    // 0x14266c164: add rax, rdx
    rax = v6619;

    // 0x14266c178: add rax, qword ptr [rbp - 0x20]
    rax = t179;

    // 0x14266c17c: imul rax, qword ptr [rbp - 0x18]
    rax = t180;

    // 0x14266c181: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3257;

    // 0x14266c195: add rdx, rax
    rdx = t181;

    // 0x14266c19f: mov rdi, qword ptr [rbp - 0x30]
    rdi = v6069;

    // 0x14266c1a3: sub rdi, r13
    rdi = v6703;

    // 0x14266c1b3: imul rax, r11
    rax = t182;

    // 0x14266c1b7: sub rdi, rax
    rdi = t183;

    // 0x14266c1c4: add rdx, rdi
    rdx = t184;

    // 0x14266c1c7: imul rdx, r12
    rdx = v6737;

    // 0x14266c1cb: sub rdi, rdx
    rdi = t185;

    // 0x14266c1d8: add rdi, rsi
    rdi = t186;

    // 0x14266c1e2: add r10, r13
    r10 = v6771;

    // 0x14266c1e5: add r10, rax
    r10 = t187;

    // 0x14266c1e8: add r10, rdx
    r10 = t188;

    // 0x14266c1eb: add r10, rdi
    r10 = v6795;

    // 0x14266c1f8: add rax, r10
    rax = t189;

    // 0x14266c1fb: add rax, qword ptr [rbp - 8]
    rax = t190;

    // 0x14266c1ff: mov r12, r8
    r12 = v6440;

    // 0x14266c209: pop rbp
    rbp = v2057;

    // 0x14042ff38: mov rsp, r12
    rsp = v6829;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6257;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6327;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6360;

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
    rax = v6421;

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
    rdx = v6516;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14042ff48: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t191;
    *(uint8_t*)0x7fff001fee4e = t192;
    *(uint8_t*)0x7fff001fee4d = t193;
    *(uint8_t*)0x7fff001fee4c = t194;
    *(uint8_t*)0x7fff001fee4b = t195;
    *(uint8_t*)0x7fff001fee4a = t196;
    *(uint8_t*)0x7fff001fee49 = t197;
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
    *(uint8_t*)0x7fff001fee77 = t198;
    *(uint8_t*)0x7fff001fee76 = t199;
    *(uint8_t*)0x7fff001fee75 = t200;
    *(uint8_t*)0x7fff001fee74 = t201;
    *(uint8_t*)0x7fff001fee73 = t202;
    *(uint8_t*)0x7fff001fee72 = t203;
    *(uint8_t*)0x7fff001fee71 = t204;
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
    *(uint8_t*)0x7fff001fee97 = t205;
    *(uint8_t*)0x7fff001fee96 = t206;
    *(uint8_t*)0x7fff001fee95 = t207;
    *(uint8_t*)0x7fff001fee94 = t208;
    *(uint8_t*)0x7fff001fee93 = t209;
    *(uint8_t*)0x7fff001fee92 = t210;
    *(uint8_t*)0x7fff001fee91 = t211;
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
    *(uint8_t*)0x7fff001feecf = t212;
    *(uint8_t*)0x7fff001feece = t213;
    *(uint8_t*)0x7fff001feecd = t214;
    *(uint8_t*)0x7fff001feecc = t215;
    *(uint8_t*)0x7fff001feecb = t216;
    *(uint8_t*)0x7fff001feeca = t217;
    *(uint8_t*)0x7fff001feec9 = t218;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t219;
    *(uint8_t*)0x7fff001fee26 = t220;
    *(uint8_t*)0x7fff001fee25 = t221;
    *(uint8_t*)0x7fff001fee24 = t222;
    *(uint8_t*)0x7fff001fee23 = t223;
    *(uint8_t*)0x7fff001fee22 = t224;
    *(uint8_t*)0x7fff001fee21 = t225;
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
    *(uint8_t*)0x7fff001fef2f = t226;
    *(uint8_t*)0x7fff001fef2e = t227;
    *(uint8_t*)0x7fff001fef2d = t228;
    *(uint8_t*)0x7fff001fef2c = t229;
    *(uint8_t*)0x7fff001fef2b = t230;
    *(uint8_t*)0x7fff001fef2a = t231;
    *(uint8_t*)0x7fff001fef29 = t232;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t233;
    *(uint8_t*)0x7fff001fef3e = t234;
    *(uint8_t*)0x7fff001fef3d = t235;
    *(uint8_t*)0x7fff001fef3c = t236;
    *(uint8_t*)0x7fff001fef3b = t237;
    *(uint8_t*)0x7fff001fef3a = t238;
    *(uint8_t*)0x7fff001fef39 = t239;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t240;
    *(uint8_t*)0x7fff001fef46 = t241;
    *(uint8_t*)0x7fff001fef45 = t242;
    *(uint8_t*)0x7fff001fef44 = t243;
    *(uint8_t*)0x7fff001fef43 = t244;
    *(uint8_t*)0x7fff001fef42 = t245;
    *(uint8_t*)0x7fff001fef41 = t246;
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
    *(uint8_t*)0x7fff001fef67 = t247;
    *(uint8_t*)0x7fff001fef66 = t248;
    *(uint8_t*)0x7fff001fef65 = t249;
    *(uint8_t*)0x7fff001fef64 = t250;
    *(uint8_t*)0x7fff001fef63 = t251;
    *(uint8_t*)0x7fff001fef62 = t252;
    *(uint8_t*)0x7fff001fef61 = t253;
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
    *(uint8_t*)0x7fff001fef97 = t254;
    *(uint8_t*)0x7fff001fef96 = t255;
    *(uint8_t*)0x7fff001fef95 = t256;
    *(uint8_t*)0x7fff001fef94 = t257;
    *(uint8_t*)0x7fff001fef93 = t258;
    *(uint8_t*)0x7fff001fef92 = t259;
    *(uint8_t*)0x7fff001fef91 = t260;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t261;
    *(uint8_t*)0x7fff001fef9e = t262;
    *(uint8_t*)0x7fff001fef9d = t263;
    *(uint8_t*)0x7fff001fef9c = t264;
    *(uint8_t*)0x7fff001fef9b = t265;
    *(uint8_t*)0x7fff001fef9a = t266;
    *(uint8_t*)0x7fff001fef99 = t267;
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
    *(uint8_t*)0x7fff001fefb7 = t268;
    *(uint8_t*)0x7fff001fefb6 = t269;
    *(uint8_t*)0x7fff001fefb5 = t270;
    *(uint8_t*)0x7fff001fefb4 = t271;
    *(uint8_t*)0x7fff001fefb3 = t272;
    *(uint8_t*)0x7fff001fefb2 = t273;
    *(uint8_t*)0x7fff001fefb1 = t274;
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

    // 0x14048d83e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14113b65f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14113b670: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14266b540: push rbp
    *(uint8_t*)0x7fff001fee37 = t247;
    *(uint8_t*)0x7fff001fee36 = t248;
    *(uint8_t*)0x7fff001fee35 = t249;
    *(uint8_t*)0x7fff001fee34 = t250;
    *(uint8_t*)0x7fff001fee33 = t251;
    *(uint8_t*)0x7fff001fee32 = t252;
    *(uint8_t*)0x7fff001fee31 = t253;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14266b55f: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x30cd7b399e23a0f0;

    // 0x14266b58a: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t275;
    *(uint8_t*)0x7fff001fed7e = t276;
    *(uint8_t*)0x7fff001fed7d = t277;
    *(uint8_t*)0x7fff001fed7c = t278;
    *(uint8_t*)0x7fff001fed7b = t279;
    *(uint8_t*)0x7fff001fed7a = t280;
    *(uint8_t*)0x7fff001fed79 = t281;
    *(uint64_t*)0x7fff001fed78 = v2815;

    // 0x14266b5b5: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v2875;

    // 0x14266b5c6: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v2895;

    // 0x14266b5d2: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t282;
    *(uint8_t*)0x7fff001fedee = t283;
    *(uint8_t*)0x7fff001feded = t284;
    *(uint8_t*)0x7fff001fedec = t285;
    *(uint8_t*)0x7fff001fedeb = t286;
    *(uint8_t*)0x7fff001fedea = t287;
    *(uint8_t*)0x7fff001fede9 = t288;
    *(uint64_t*)0x7fff001fede8 = v2916;

    // 0x14266b5ef: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x7a2edcd58f5ee92e;

    // 0x14266b604: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xa87dcef8b685643a;

    // 0x14266b60d: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2982;

    // 0x14266b61d: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xa87dcef8b6856439;

    // 0x14266b627: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3016;

    // 0x14266b647: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v2963;

    // 0x14266b679: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v2813;

    // 0x14266b69d: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0xef;
    *(uint8_t*)0x7fff001fedae = 0xbe;
    *(uint8_t*)0x7fff001fedad = 0x16;
    *(uint8_t*)0x7fff001fedac = 0x87;
    *(uint8_t*)0x7fff001fedab = 0x75;
    *(uint8_t*)0x7fff001fedaa = 0xa0;
    *(uint8_t*)0x7fff001feda9 = 0x83;
    *(uint64_t*)0x7fff001feda8 = v3014;

    // 0x14266b6bf: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x86;
    *(uint8_t*)0x7fff001fedc6 = 0x15;
    *(uint8_t*)0x7fff001fedc5 = 0x5b;
    *(uint8_t*)0x7fff001fedc4 = 0xe5;
    *(uint8_t*)0x7fff001fedc3 = 0x1c;
    *(uint8_t*)0x7fff001fedc2 = 0xca;
    *(uint8_t*)0x7fff001fedc1 = 0x6a;
    *(uint64_t*)0x7fff001fedc0 = v3216;

    // 0x14266b6c8: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t289;
    *(uint8_t*)0x7fff001fed6e = t290;
    *(uint8_t*)0x7fff001fed6d = t291;
    *(uint8_t*)0x7fff001fed6c = t292;
    *(uint8_t*)0x7fff001fed6b = t293;
    *(uint8_t*)0x7fff001fed6a = t294;
    *(uint8_t*)0x7fff001fed69 = t295;
    *(uint64_t*)0x7fff001fed68 = v3229;

    // 0x14266b6d4: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t296;
    *(uint8_t*)0x7fff001fedce = t297;
    *(uint8_t*)0x7fff001fedcd = t298;
    *(uint8_t*)0x7fff001fedcc = t299;
    *(uint8_t*)0x7fff001fedcb = t300;
    *(uint8_t*)0x7fff001fedca = t301;
    *(uint8_t*)0x7fff001fedc9 = t302;
    *(uint64_t*)0x7fff001fedc8 = v3242;

    // 0x14266b6e8: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x3d;
    *(uint64_t*)0x7fff001fedb8 = v3257;

    // 0x14266b6f4: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t303;
    *(uint8_t*)0x7fff001fee16 = t304;
    *(uint8_t*)0x7fff001fee15 = t305;
    *(uint8_t*)0x7fff001fee14 = t306;
    *(uint8_t*)0x7fff001fee13 = t307;
    *(uint8_t*)0x7fff001fee12 = t308;
    *(uint8_t*)0x7fff001fee11 = t309;
    *(uint64_t*)0x7fff001fee10 = v3270;

    // 0x14266b710: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t310;
    *(uint8_t*)0x7fff001fed66 = t311;
    *(uint8_t*)0x7fff001fed65 = t312;
    *(uint8_t*)0x7fff001fed64 = t313;
    *(uint8_t*)0x7fff001fed63 = t314;
    *(uint8_t*)0x7fff001fed62 = t315;
    *(uint8_t*)0x7fff001fed61 = t316;
    *(uint64_t*)0x7fff001fed60 = v3287;

    // 0x14266b71b: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3300;

    // 0x14266b763: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3283;

    // 0x14266b7a3: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v2673;

    // 0x14266b7e1: cmp r12d, 0xd23bf0
    *(bytes<0>*)<sym> = 0x0;

    // 0x14266b7ef: cmp r8d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14266b82e: cmp r12d, 0xa03001
    *(bytes<0>*)<sym> = 0x0;

    // 0x14266b83b: test edx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14266b853: test r9d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14266b862: cmp ebx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14266b89b: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x53;
    *(uint8_t*)0x7fff001fedd6 = 0xa6;
    *(uint8_t*)0x7fff001fedd5 = 0xa0;
    *(uint8_t*)0x7fff001fedd4 = 0x30;
    *(uint8_t*)0x7fff001fedd3 = 0x1;
    *(uint8_t*)0x7fff001fedd2 = 0xd2;
    *(uint8_t*)0x7fff001fedd1 = 0x3b;
    *(uint64_t*)0x7fff001fedd0 = v3821;

    // 0x14266ba03: cmp rdx, rax
    *(bytes<0>*)<sym> = t317;

    // 0x14266ba3b: mov qword ptr [rcx + rsi], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v3952;

    // 0x14266ba3f: and r10d, ebx
    *(bytes<0>*)<sym> = t318;

    // 0x14266ba42: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t319;
    *(uint8_t*)0x7fff001fedfe = t320;
    *(uint8_t*)0x7fff001fedfd = t321;
    *(uint8_t*)0x7fff001fedfc = t322;
    *(uint8_t*)0x7fff001fedfb = t323;
    *(uint8_t*)0x7fff001fedfa = t324;
    *(uint8_t*)0x7fff001fedf9 = t325;
    *(uint64_t*)0x7fff001fedf8 = v4320;

    // 0x14266bad2: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v4491;

    // 0x14266bb01: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3762;

    // 0x14266bb3c: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x75a1840d288890a3;

    // 0x14266bb71: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4681;

    // 0x14266bb82: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0x7;
    *(uint8_t*)0x7fff001fed8e = 0x16;
    *(uint8_t*)0x7fff001fed8d = 0x8d;
    *(uint8_t*)0x7fff001fed8c = 0x9;
    *(uint8_t*)0x7fff001fed8b = 0x93;
    *(uint8_t*)0x7fff001fed8a = 0xfc;
    *(uint8_t*)0x7fff001fed89 = 0xd3;
    *(uint64_t*)0x7fff001fed88 = v4710;

    // 0x14266bc6b: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4978;

    // 0x14266bcb8: cmp rbx, rax
    *(bytes<0>*)<sym> = t326;

    // 0x14266bce6: movzx ecx, sil
    *(bytes<0>*)<sym> = t327;
    *(bytes<0>*)<sym> = t328;

    // 0x14266bcea: and r10d, ecx
    *(bytes<0>*)<sym> = t329;

    // 0x14266bcf0: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t330;
    *(uint8_t*)0x7fff001fee1e = t331;
    *(uint8_t*)0x7fff001fee1d = t332;
    *(uint8_t*)0x7fff001fee1c = t333;
    *(uint8_t*)0x7fff001fee1b = t334;
    *(uint8_t*)0x7fff001fee1a = t335;
    *(uint8_t*)0x7fff001fee19 = t336;
    *(uint64_t*)0x7fff001fee18 = v5135;

    // 0x14266bcfe: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = t337;
    *(uint8_t*)0x7fff001fee16 = t338;
    *(uint8_t*)0x7fff001fee15 = t339;
    *(uint8_t*)0x7fff001fee14 = t340;
    *(uint8_t*)0x7fff001fee13 = t341;
    *(uint8_t*)0x7fff001fee12 = t342;
    *(uint8_t*)0x7fff001fee11 = t343;
    *(uint64_t*)0x7fff001fee10 = v5166;

    // 0x14266bde9: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5436;

    // 0x14266be39: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x4d184179b3a3bfe1;

    // 0x14266be78: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0xc8;
    *(uint8_t*)0x7fff001feda6 = 0xd6;
    *(uint8_t*)0x7fff001feda5 = 0xb2;
    *(uint8_t*)0x7fff001feda4 = 0x68;
    *(uint8_t*)0x7fff001feda3 = 0x88;
    *(uint8_t*)0x7fff001feda2 = 0xeb;
    *(uint8_t*)0x7fff001feda1 = 0xdb;
    *(uint64_t*)0x7fff001feda0 = v5608;

    // 0x14266beb9: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t344;
    *(uint8_t*)0x7fff001fee2e = t345;
    *(uint8_t*)0x7fff001fee2d = t346;
    *(uint8_t*)0x7fff001fee2c = t347;
    *(uint8_t*)0x7fff001fee2b = t348;
    *(uint8_t*)0x7fff001fee2a = t349;
    *(uint8_t*)0x7fff001fee29 = t350;
    *(uint64_t*)0x7fff001fee28 = v5702;

    // 0x14266bef5: cmp rsi, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x14266bef9: adc ebx, -1
    *(bytes<0>*)<sym> = t351;

    // 0x14266beff: cmp r8, rdx
    *(bytes<0>*)<sym> = t352;

    // 0x14266bf02: adc ebx, 0
    *(bytes<0>*)<sym> = t353;

    // 0x14266bf2f: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t354;
    *(uint8_t*)0x7fff001fede6 = t355;
    *(uint8_t*)0x7fff001fede5 = t356;
    *(uint8_t*)0x7fff001fede4 = t357;
    *(uint8_t*)0x7fff001fede3 = t358;
    *(uint8_t*)0x7fff001fede2 = t359;
    *(uint8_t*)0x7fff001fede1 = t360;
    *(uint64_t*)0x7fff001fede0 = v5869;

    // 0x14266bf36: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t361;
    *(uint8_t*)0x7fff001fedee = t362;
    *(uint8_t*)0x7fff001feded = t363;
    *(uint8_t*)0x7fff001fedec = t364;
    *(uint8_t*)0x7fff001fedeb = t365;
    *(uint8_t*)0x7fff001fedea = t366;
    *(uint8_t*)0x7fff001fede9 = t367;
    *(uint64_t*)0x7fff001fede8 = v5888;

    // 0x14266bf3a: add qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t368;
    *(uint8_t*)0x7fff001fedb6 = t369;
    *(uint8_t*)0x7fff001fedb5 = t370;
    *(uint8_t*)0x7fff001fedb4 = t371;
    *(uint8_t*)0x7fff001fedb3 = t372;
    *(uint8_t*)0x7fff001fedb2 = t373;
    *(uint8_t*)0x7fff001fedb1 = t374;
    *(uint64_t*)0x7fff001fedb0 = t151;

    // 0x14266bf5a: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x11;
    *(uint8_t*)0x7fff001fee0e = 0x6f;
    *(uint8_t*)0x7fff001fee0d = 0xe5;
    *(uint8_t*)0x7fff001fee0c = 0x67;
    *(uint8_t*)0x7fff001fee0b = 0x27;
    *(uint8_t*)0x7fff001fee0a = 0x3f;
    *(uint8_t*)0x7fff001fee09 = 0x4e;
    *(uint64_t*)0x7fff001fee08 = v5946;

    // 0x14266bf8b: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t375;
    *(uint8_t*)0x7fff001fedfe = t376;
    *(uint8_t*)0x7fff001fedfd = t377;
    *(uint8_t*)0x7fff001fedfc = t378;
    *(uint8_t*)0x7fff001fedfb = t379;
    *(uint8_t*)0x7fff001fedfa = t380;
    *(uint8_t*)0x7fff001fedf9 = t381;
    *(uint64_t*)0x7fff001fedf8 = v6013;

    // 0x14266bf9c: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t382;
    *(uint8_t*)0x7fff001fedf6 = t383;
    *(uint8_t*)0x7fff001fedf5 = t384;
    *(uint8_t*)0x7fff001fedf4 = t385;
    *(uint8_t*)0x7fff001fedf3 = t386;
    *(uint8_t*)0x7fff001fedf2 = t387;
    *(uint8_t*)0x7fff001fedf1 = t388;
    *(uint64_t*)0x7fff001fedf0 = v6046;

    // 0x14266bfbf: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0xee;
    *(uint8_t*)0x7fff001fee06 = 0x3c;
    *(uint8_t*)0x7fff001fee05 = 0xfd;
    *(uint8_t*)0x7fff001fee04 = 0x71;
    *(uint8_t*)0x7fff001fee03 = 0xb4;
    *(uint8_t*)0x7fff001fee02 = 0x36;
    *(uint8_t*)0x7fff001fee01 = 0x12;
    *(uint64_t*)0x7fff001fee00 = v6069;

    // 0x14266bff1: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t389;
    *(uint8_t*)0x7fff001fee26 = t390;
    *(uint8_t*)0x7fff001fee25 = t391;
    *(uint8_t*)0x7fff001fee24 = t392;
    *(uint8_t*)0x7fff001fee23 = t393;
    *(uint8_t*)0x7fff001fee22 = t394;
    *(uint8_t*)0x7fff001fee21 = t395;
    *(uint64_t*)0x7fff001fee20 = v6088;

    // 0x14266c058: mov qword ptr [rcx], rax
    *(uint8_t*)0x7fff001fee47 = t396;
    *(uint8_t*)0x7fff001fee46 = t397;
    *(uint8_t*)0x7fff001fee45 = t398;
    *(uint8_t*)0x7fff001fee44 = t399;
    *(uint8_t*)0x7fff001fee43 = t400;
    *(uint8_t*)0x7fff001fee42 = t401;
    *(uint8_t*)0x7fff001fee41 = t402;
    *(uint64_t*)0x7fff001fee40 = v6267;

    // 0x14266c05b: mov qword ptr [rcx + 8], r8
    *(uint8_t*)0x7fff001fee4f = t403;
    *(uint8_t*)0x7fff001fee4e = t404;
    *(uint8_t*)0x7fff001fee4d = t405;
    *(uint8_t*)0x7fff001fee4c = t406;
    *(uint8_t*)0x7fff001fee4b = t407;
    *(uint8_t*)0x7fff001fee4a = t408;
    *(uint8_t*)0x7fff001fee49 = t409;
    *(uint64_t*)0x7fff001fee48 = v6257;

    // 0x14266c08e: mov qword ptr [rcx + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t410;
    *(uint8_t*)0x7fff001fee76 = t411;
    *(uint8_t*)0x7fff001fee75 = t412;
    *(uint8_t*)0x7fff001fee74 = t413;
    *(uint8_t*)0x7fff001fee73 = t414;
    *(uint8_t*)0x7fff001fee72 = t415;
    *(uint8_t*)0x7fff001fee71 = t416;
    *(uint64_t*)0x7fff001fee70 = v6327;

    // 0x14266c0a0: mov qword ptr [rcx + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t417;
    *(uint8_t*)0x7fff001fee96 = t418;
    *(uint8_t*)0x7fff001fee95 = t419;
    *(uint8_t*)0x7fff001fee94 = t420;
    *(uint8_t*)0x7fff001fee93 = t421;
    *(uint8_t*)0x7fff001fee92 = t422;
    *(uint8_t*)0x7fff001fee91 = t423;
    *(uint64_t*)0x7fff001fee90 = v6360;

    // 0x14266c0c3: mov qword ptr [rcx + 0xf0], r15
    *(uint8_t*)0x7fff001fef37 = t424;
    *(uint8_t*)0x7fff001fef36 = t425;
    *(uint8_t*)0x7fff001fef35 = t426;
    *(uint8_t*)0x7fff001fef34 = t427;
    *(uint8_t*)0x7fff001fef33 = t428;
    *(uint8_t*)0x7fff001fef32 = t429;
    *(uint8_t*)0x7fff001fef31 = t430;
    *(uint64_t*)0x7fff001fef30 = v6421;

    // 0x14266c103: mov qword ptr [r8 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t431;
    *(uint8_t*)0x7fff001fefb6 = t432;
    *(uint8_t*)0x7fff001fefb5 = t433;
    *(uint8_t*)0x7fff001fefb4 = t434;
    *(uint8_t*)0x7fff001fefb3 = t435;
    *(uint8_t*)0x7fff001fefb2 = t436;
    *(uint8_t*)0x7fff001fefb1 = t437;
    *(uint64_t*)0x7fff001fefb0 = v6516;

    // 0x14266c167: mov qword ptr [r8 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t438;
    *(uint8_t*)0x7fff001fefde = t439;
    *(uint8_t*)0x7fff001fefdd = t440;
    *(uint8_t*)0x7fff001fefdc = t441;
    *(uint8_t*)0x7fff001fefdb = t442;
    *(uint8_t*)0x7fff001fefda = t443;
    *(uint8_t*)0x7fff001fefd9 = t444;
    *(uint64_t*)0x7fff001fefd8 = v6631;

    // 0x14266c198: mov qword ptr [r8 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t445;
    *(uint8_t*)0x7fff001fefe6 = t446;
    *(uint8_t*)0x7fff001fefe5 = t447;
    *(uint8_t*)0x7fff001fefe4 = t448;
    *(uint8_t*)0x7fff001fefe3 = t449;
    *(uint8_t*)0x7fff001fefe2 = t450;
    *(uint8_t*)0x7fff001fefe1 = t451;
    *(uint64_t*)0x7fff001fefe0 = v6684;

    // 0x14042ff3b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0xff;
    *(uint64_t*)0x7fff001fee38 = 0x14042ff40;

    // 0x14042ff48: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0xff;
    *(uint64_t*)0x7fff001feff8 = 0x14042ff4c;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t452;
    *(uint8_t*)0x0 = t452;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t453;
    *(uint8_t*)0x0 = t453;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t454;
    *(uint8_t*)0x0 = t454;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t455;
    *(uint8_t*)0x0 = t455;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t456;
    *(uint8_t*)0x0 = t456;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t457;
    *(uint8_t*)0x0 = t457;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t458;
    *(uint8_t*)0x0 = t458;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t459;
    *(uint8_t*)0x0 = t459;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t460;
    *(uint8_t*)0x0 = t460;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t461;
    *(uint8_t*)0x0 = t461;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t462;
    *(uint8_t*)0x0 = t462;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t463;
    *(uint8_t*)0x0 = t463;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t464;
    *(uint8_t*)0x0 = t464;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t465;
    *(uint8_t*)0x0 = t465;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t466;
    *(uint8_t*)0x0 = t466;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t467;
    *(uint8_t*)0x0 = t467;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t468;
    *(uint8_t*)0x0 = t468;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t469;
    *(uint8_t*)0x0 = t469;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t470;
    *(uint8_t*)0x0 = t470;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t471;
    *(uint8_t*)0x0 = t471;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t472;
    *(uint8_t*)0x0 = t472;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t473;
    *(uint8_t*)0x0 = t473;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t474;
    *(uint8_t*)0x0 = t474;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t475;
    *(uint8_t*)0x0 = t475;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t476;
    *(uint8_t*)0x0 = t476;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t477;
    *(uint8_t*)0x0 = t477;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t478;
    *(uint8_t*)0x0 = t478;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t479;
    *(uint8_t*)0x0 = t479;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t480;
    *(uint8_t*)0x0 = t480;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t481;
    *(uint8_t*)0x0 = t481;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t482;
    *(uint8_t*)0x0 = t482;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t483;
    *(uint8_t*)0x0 = t483;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t484;
    *(uint8_t*)0x0 = t484;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t485;
    *(uint8_t*)0x0 = t485;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t486;
    *(uint8_t*)0x0 = t486;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t487;
    *(uint8_t*)0x0 = t487;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t488;
    *(uint8_t*)0x0 = t488;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t489;
    *(uint8_t*)0x0 = t489;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t490;
    *(uint8_t*)0x0 = t490;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t491;
    *(uint8_t*)0x0 = t491;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t492;
    *(uint8_t*)0x0 = t492;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t493;
    *(uint8_t*)0x0 = t493;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t494;
    *(uint8_t*)0x0 = t494;
```
