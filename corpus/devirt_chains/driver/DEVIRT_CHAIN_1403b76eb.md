# Devirtualized pseudocode — chain driver_1403b76eb

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b76eb` |
| seed | `0xdfd7a538fea9116e` |
| insns_emulated | `3304` |
| expected_insns | `985` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1bbe7af43e09509b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 929 |
| raw mem_writes | 5661 |
| stmts after lifting | 2160 |
| constant-only writes before fold | 1083 |
| constant-only writes after fold  | 1083 |
| byte-stores coalesced | 110 |
| stmts killed by DCE | 528 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 5.08 |

## Final register state (meta.final_regs)

```
   rax = 0x1bbe7af43e093ef9
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1bbe7af43e09509d
```

## CSE common sub-expressions

```
    t1 = (v2798 & v2796)
    t2 = (0x34 + v2792)
    t3 = (v2807 & v2796)
    t4 = (v2816 >> 0x24)
    t5 = zext<?>(v2844)
    t6 = zext<?>(v2847)
    t7 = (v2848 << 0x24)
    t8 = (v2856 | v2809)
    t9 = (v2957 - v2863)
   t10 = (0x48 + v2792)
   t11 = (v3237 & v3239)
   t12 = zext<?>(v3256)
   t13 = (v3257 << 0x24)
   t14 = (v3265 | v3241)
   t15 = (v3279 - v3272)
   t16 = (v3289 + v3272)
   t17 = (v3436 - v3293)
   t18 = (v4413 - v4363)
   t19 = (v4477 ^ v4473)
   t20 = (v4479 * v4473)
   t21 = (v4490 >> 0x3c)
   t22 = (v4499 >> 0x20)
   t23 = (v4501 >> (zext<64>(extract<7:0>(v4492)) & 0x3f))
   t24 = (v4517 ^ v4515)
   t25 = (v4521 * v4515)
   t26 = (v4532 >> 0x3c)
   t27 = (v4541 >> 0x20)
   t28 = (v4543 >> (zext<64>(extract<7:0>(v4534)) & 0x3f))
   t29 = (v4508 ^ v4486)
   t30 = (v4557 * v4473)
   t31 = (v4550 ^ v4528)
   t32 = (v4568 * v4515)
   t33 = (v4581 ^ v4579)
   t34 = (v4583 * v4579)
   t35 = (v4594 >> 0x3c)
   t36 = (v4603 >> 0x20)
   t37 = (v4605 >> (zext<64>(extract<7:0>(v4596)) & 0x3f))
   t38 = (v4612 ^ v4590)
   t39 = (v4619 * v4579)
   t40 = (v4626 ^ v4575)
   t41 = (v4639 ^ v4637)
   t42 = (v4641 * v4637)
   t43 = (v4652 >> 0x3c)
   t44 = (v4661 >> 0x20)
   t45 = (v4663 >> (zext<64>(extract<7:0>(v4654)) & 0x3f))
   t46 = (v4677 ^ v4630)
   t47 = (v4670 ^ v4648)
   t48 = (v4686 * v4637)
   t49 = (v4693 ^ v4575)
   t50 = (v4704 ^ v4697)
   t51 = (v4564 ^ v4575)
   t52 = (v4731 + v4713)
   t53 = (v4706 | v4679)
   t54 = concat(0x0, ((v4753 == 1) ? 0x1 : 0x0))
   t55 = (v4759 ^ v4757)
   t56 = (v4761 * v4757)
   t57 = (v4772 >> 0x3c)
   t58 = (v4781 >> 0x20)
   t59 = (v4783 >> (zext<64>(extract<7:0>(v4774)) & 0x3f))
   t60 = (v4790 ^ v4768)
   t61 = (v4797 * v4757)
   t62 = (v4804 ^ v4575)
   t63 = concat(0x0, ((v4823 == 1) ? 0x1 : 0x0))
   t64 = zext<?>(v4829)
   t65 = (v4854 ^ v4850)
   t66 = (v4856 * v4850)
   t67 = (v4867 >> 0x3c)
   t68 = (v4876 >> 0x20)
   t69 = (v4878 >> (zext<64>(extract<7:0>(v4869)) & 0x3f))
   t70 = (v4894 ^ v4892)
   t71 = (v4898 * v4892)
   t72 = (v4909 >> 0x3c)
   t73 = (v4918 >> 0x20)
   t74 = (v4920 >> (zext<64>(extract<7:0>(v4911)) & 0x3f))
   t75 = (v4885 ^ v4863)
   t76 = (v4934 * v4850)
   t77 = (v4927 ^ v4905)
   t78 = (v4945 * v4892)
   t79 = (v4941 ^ v4952)
   t80 = (v4963 ^ v4956)
   t81 = (v4987 ^ v4985)
   t82 = (v4989 * v4985)
   t83 = (v5000 >> 0x3c)
   t84 = (v5009 >> 0x20)
   t85 = (v5011 >> (zext<64>(extract<7:0>(v5002)) & 0x3f))
   t86 = (v5018 ^ v4996)
   t87 = (v5025 * v4985)
   t88 = (v5032 ^ v4952)
   t89 = (v5043 ^ v5036)
   t90 = (v5065 ^ v5063)
   t91 = (v5067 * v5063)
   t92 = (v5078 >> 0x3c)
   t93 = (v5087 >> 0x20)
   t94 = (v5089 >> (zext<64>(extract<7:0>(v5080)) & 0x3f))
   t95 = (v5096 ^ v5074)
   t96 = (v5103 * v5063)
   t97 = (v5110 ^ v4952)
   t98 = (v5121 ^ v5114)
   t99 = (v4733 * v4837)
  t100 = (v5171 - v5143)
  t101 = (v5045 | v4972)
  t102 = (v5185 | v5130)
  t103 = concat(0x0, ((v5204 == 1) ? 0x1 : 0x0))
  t104 = (v5212 ^ v5210)
  t105 = (v5214 * v5210)
  t106 = (v5225 >> 0x3c)
  t107 = (v5234 >> 0x20)
  t108 = (v5236 >> (zext<64>(extract<7:0>(v5227)) & 0x3f))
  t109 = (v5243 ^ v5221)
  t110 = (v5268 * v5210)
  t111 = (v5275 ^ v4952)
  t112 = (v5305 - v5297)
  t113 = (v5315 + v5307)
  t114 = (v5341 ^ v5337)
  t115 = (v5343 * v5337)
  t116 = (v5354 >> 0x3c)
  t117 = (v5363 >> 0x20)
  t118 = (v5365 >> (zext<64>(extract<7:0>(v5356)) & 0x3f))
  t119 = (v5372 ^ v5350)
  t120 = (v5388 ^ v5386)
  t121 = (v5390 * v5386)
  t122 = (v5401 >> 0x3c)
  t123 = (v5410 >> 0x20)
  t124 = (v5412 >> (zext<64>(extract<7:0>(v5403)) & 0x3f))
  t125 = (v5379 * v5337)
  t126 = (v5419 ^ v5397)
  t127 = (v5430 * v5386)
  t128 = (v5426 ^ v5437)
  t129 = (v5450 ^ v5448)
  t130 = (v5452 * v5448)
  t131 = (v5463 >> 0x3c)
  t132 = (v5472 >> 0x20)
  t133 = (v5474 >> (zext<64>(extract<7:0>(v5465)) & 0x3f))
  t134 = (v5488 ^ v5441)
  t135 = (v5481 ^ v5459)
  t136 = (v5497 * v5448)
  t137 = (v5504 ^ v5437)
  t138 = (v5515 ^ v5508)
  t139 = (v5517 | v5490)
  t140 = (v5533 ^ v5531)
  t141 = (v5537 * v5531)
  t142 = (v5548 >> 0x3c)
  t143 = (v5557 >> 0x20)
  t144 = (v5559 >> (zext<64>(extract<7:0>(v5550)) & 0x3f))
  t145 = (v5566 ^ v5544)
  t146 = (v5573 * v5531)
  t147 = (v5580 ^ v5437)
  t148 = (v5591 ^ v5584)
  t149 = (v5611 - v5329)
  t150 = (v5593 | v5524)
  t151 = concat(0x0, ((v5652 == 1) ? 0x1 : 0x0))
  t152 = (v5658 ^ v5656)
  t153 = (v5660 * v5656)
  t154 = (v5671 >> 0x3c)
  t155 = (v5680 >> 0x20)
  t156 = (v5682 >> (zext<64>(extract<7:0>(v5673)) & 0x3f))
  t157 = (v5689 ^ v5667)
  t158 = (v5718 * v5656)
  t159 = (v5725 ^ v5437)
  t160 = (v5747 - v5329)
  t161 = (v5807 + v5757)
  t162 = (v6176 - v5329)
  t163 = (v6210 + v6202)
  t164 = (v5329 + v3001)
  t165 = (v6268 - v6270)
  t166 = (v6272 * v4830)
  t167 = (v6280 + v6270)
  t168 = -(v6284)
  t169 = (v6365 * v6363)
  t170 = (v6367 - v6284)
  t171 = (v6493 & v6491)
  t172 = (v6495 + v6495)
  t173 = (v6491 + v6266)
  t174 = (v6510 - v6502)
  t175 = (v6528 & v6532)
  t176 = (v6518 & v6532)
  t177 = (v6548 >> 0x24)
  t178 = (v6530 >> 0x23)
  t179 = zext<?>(v6564)
  t180 = (v6520 & v6532)
  t181 = concat(0x0, (((~(v6588) & ~(v6592)) == 1) ? 0x1 : 0x0))
  t182 = zext<?>(v6596)
  t183 = zext<?>(v6612)
  t184 = zext<?>(v6621)
  t185 = zext<?>(v6630)
  t186 = (v6631 << 0x24)
  t187 = (v6639 | v6572)
  t188 = (v6653 | v5045)
  t189 = (v6668 - v6646)
  t190 = concat(extract<63:8>(v6541), 0x1)
  t191 = (v6655 | v4965)
  t192 = (0x5dfbd + (v6710 + v6258))
  t193 = concat(extract<63:8>(v6712), ((v6708 == 0) ? 0x1 : 0x0))
  t194 = concat(extract<63:8>(v6712), (((v6708 == 0) ? 0x1 : 0x0) | 0x1))
  t195 = concat(extract<63:8>(v6712), ((((v6708 == 0) ? 0x1 : 0x0) | 0x1) & 0xdf))
  t196 = zext<?>(v6766)
  t197 = (v6670 * v6769)
  t198 = (v6776 + v6646)
  t199 = (v6968 - v6646)
  t200 = (v6970 * v6769)
  t201 = (v6978 + v6646)
  t202 = (v7001 * v6769)
  t203 = (v7007 + v7003)
  t204 = (v7009 * v3066)
  t205 = (v7032 * v6769)
  t206 = (v7034 + v7038)
  t207 = (v7040 + 0x1)
  t208 = (v7048 * v3079)
  t209 = (v7135 * v6769)
  t210 = (v7178 * v7180)
  t211 = (v7168 + v7182)
  t212 = (v7188 - v7182)
  t213 = (v7170 - v7182)
  t214 = (v7267 * v6769)
  t215 = (v7298 - v6875)
  t216 = (v7308 + v7300)
  t217 = (v7310 * v6769)
  t218 = (v7320 + v7328)
  t219 = (v7355 * v6769)
  t220 = (v7386 - v7388)
  t221 = (v6710 * v7180)
  t222 = (v7404 * v7180)
  t223 = (v7398 * v7390)
  t224 = -(v7388)
  t225 = (v7416 - v7410)
  t226 = (v7388 + v7410)
  t227 = (v7390 - v7410)
  t228 = (v7493 + v7495)
  t229 = (v7499 - v7497)
  t230 = (v7523 - v7515)
  t231 = (v7539 - v7515)
  t232 = (v7559 + v7557)
  t233 = (v6169 - v7515)
  t234 = (v7627 + v7619)
  t235 = (v7673 + v7665)
  t236 = (v7704 + v5279)
  t237 = (v7731 + v7406)
  t238 = (v7753 + v7745)
  t239 = (v7775 + v7767)
  t240 = (v7400 + v3092)
  t241 = (v7821 + v7813)
  t242 = (v7823 + v6712)
  t243 = extract<63:56>(v2048)
  t244 = extract<55:48>(v2048)
  t245 = extract<47:40>(v2048)
  t246 = extract<39:32>(v2048)
  t247 = extract<31:24>(v2048)
  t248 = extract<23:16>(v2048)
  t249 = extract<15:8>(v2048)
  t250 = extract<63:56>(v2050)
  t251 = extract<55:48>(v2050)
  t252 = extract<47:40>(v2050)
  t253 = extract<39:32>(v2050)
  t254 = extract<31:24>(v2050)
  t255 = extract<23:16>(v2050)
  t256 = extract<15:8>(v2050)
  t257 = extract<63:56>(v2054)
  t258 = extract<55:48>(v2054)
  t259 = extract<47:40>(v2054)
  t260 = extract<39:32>(v2054)
  t261 = extract<31:24>(v2054)
  t262 = extract<23:16>(v2054)
  t263 = extract<15:8>(v2054)
  t264 = extract<63:56>(v2058)
  t265 = extract<55:48>(v2058)
  t266 = extract<47:40>(v2058)
  t267 = extract<39:32>(v2058)
  t268 = extract<31:24>(v2058)
  t269 = extract<23:16>(v2058)
  t270 = extract<15:8>(v2058)
  t271 = extract<63:56>(v2056)
  t272 = extract<55:48>(v2056)
  t273 = extract<47:40>(v2056)
  t274 = extract<39:32>(v2056)
  t275 = extract<31:24>(v2056)
  t276 = extract<23:16>(v2056)
  t277 = extract<15:8>(v2056)
  t278 = extract<63:56>(v2051)
  t279 = extract<55:48>(v2051)
  t280 = extract<47:40>(v2051)
  t281 = extract<39:32>(v2051)
  t282 = extract<31:24>(v2051)
  t283 = extract<23:16>(v2051)
  t284 = extract<15:8>(v2051)
  t285 = extract<63:56>(v2053)
  t286 = extract<55:48>(v2053)
  t287 = extract<47:40>(v2053)
  t288 = extract<39:32>(v2053)
  t289 = extract<31:24>(v2053)
  t290 = extract<23:16>(v2053)
  t291 = extract<15:8>(v2053)
  t292 = extract<63:56>(v2055)
  t293 = extract<55:48>(v2055)
  t294 = extract<47:40>(v2055)
  t295 = extract<39:32>(v2055)
  t296 = extract<31:24>(v2055)
  t297 = extract<23:16>(v2055)
  t298 = extract<15:8>(v2055)
  t299 = extract<63:56>(v2057)
  t300 = extract<55:48>(v2057)
  t301 = extract<47:40>(v2057)
  t302 = extract<39:32>(v2057)
  t303 = extract<31:24>(v2057)
  t304 = extract<23:16>(v2057)
  t305 = extract<15:8>(v2057)
  t306 = extract<63:56>(v2403)
  t307 = extract<55:48>(v2403)
  t308 = extract<47:40>(v2403)
  t309 = extract<39:32>(v2403)
  t310 = extract<31:24>(v2403)
  t311 = extract<23:16>(v2403)
  t312 = extract<15:8>(v2403)
  t313 = extract<63:56>(v2059)
  t314 = extract<55:48>(v2059)
  t315 = extract<47:40>(v2059)
  t316 = extract<39:32>(v2059)
  t317 = extract<31:24>(v2059)
  t318 = extract<23:16>(v2059)
  t319 = extract<15:8>(v2059)
  t320 = extract<63:56>(v2049)
  t321 = extract<55:48>(v2049)
  t322 = extract<47:40>(v2049)
  t323 = extract<39:32>(v2049)
  t324 = extract<31:24>(v2049)
  t325 = extract<23:16>(v2049)
  t326 = extract<15:8>(v2049)
  t327 = extract<63:56>(v2792)
  t328 = extract<55:48>(v2792)
  t329 = extract<47:40>(v2792)
  t330 = extract<39:32>(v2792)
  t331 = extract<31:24>(v2792)
  t332 = extract<23:16>(v2792)
  t333 = extract<15:8>(v2792)
  t334 = (v2809 - v2800)
  t335 = extract<31:0>(v2829)
  t336 = (v2844 + zext<?>(v2838))
  t337 = extract<63:56>(v3014)
  t338 = extract<55:48>(v3014)
  t339 = extract<47:40>(v3014)
  t340 = extract<39:32>(v3014)
  t341 = extract<31:24>(v3014)
  t342 = extract<23:16>(v3014)
  t343 = extract<15:8>(v3014)
  t344 = extract<63:56>(v3027)
  t345 = extract<55:48>(v3027)
  t346 = extract<47:40>(v3027)
  t347 = extract<39:32>(v3027)
  t348 = extract<31:24>(v3027)
  t349 = extract<23:16>(v3027)
  t350 = extract<15:8>(v3027)
  t351 = extract<63:56>(v3053)
  t352 = extract<55:48>(v3053)
  t353 = extract<47:40>(v3053)
  t354 = extract<39:32>(v3053)
  t355 = extract<31:24>(v3053)
  t356 = extract<23:16>(v3053)
  t357 = extract<15:8>(v3053)
  t358 = extract<63:56>(v3066)
  t359 = extract<55:48>(v3066)
  t360 = extract<47:40>(v3066)
  t361 = extract<39:32>(v3066)
  t362 = extract<31:24>(v3066)
  t363 = extract<23:16>(v3066)
  t364 = extract<15:8>(v3066)
  t365 = extract<63:56>(v3094)
  t366 = extract<55:48>(v3094)
  t367 = extract<47:40>(v3094)
  t368 = extract<39:32>(v3094)
  t369 = extract<31:24>(v3094)
  t370 = extract<23:16>(v3094)
  t371 = extract<15:8>(v3094)
  t372 = extract<63:56>(v3120)
  t373 = extract<55:48>(v3120)
  t374 = extract<47:40>(v3120)
  t375 = extract<39:32>(v3120)
  t376 = extract<31:24>(v3120)
  t377 = extract<23:16>(v3120)
  t378 = extract<15:8>(v3120)
  t379 = extract<63:56>(v3133)
  t380 = extract<55:48>(v3133)
  t381 = extract<47:40>(v3133)
  t382 = extract<39:32>(v3133)
  t383 = extract<31:24>(v3133)
  t384 = extract<23:16>(v3133)
  t385 = extract<15:8>(v3133)
  t386 = extract<63:56>(v3146)
  t387 = extract<55:48>(v3146)
  t388 = extract<47:40>(v3146)
  t389 = extract<39:32>(v3146)
  t390 = extract<31:24>(v3146)
  t391 = extract<23:16>(v3146)
  t392 = extract<15:8>(v3146)
  t393 = extract<63:56>(v3159)
  t394 = extract<55:48>(v3159)
  t395 = extract<47:40>(v3159)
  t396 = extract<39:32>(v3159)
  t397 = extract<31:24>(v3159)
  t398 = extract<23:16>(v3159)
  t399 = extract<15:8>(v3159)
  t400 = extract<63:56>(v3172)
  t401 = extract<55:48>(v3172)
  t402 = extract<47:40>(v3172)
  t403 = extract<39:32>(v3172)
  t404 = extract<31:24>(v3172)
  t405 = extract<23:16>(v3172)
  t406 = extract<15:8>(v3172)
  t407 = (v3241 - v2800)
  t408 = (extract<31:0>(v2829) + zext<?>(v3250))
  t409 = extract<63:56>(v4713)
  t410 = extract<55:48>(v4713)
  t411 = extract<47:40>(v4713)
  t412 = extract<39:32>(v4713)
  t413 = extract<31:24>(v4713)
  t414 = extract<23:16>(v4713)
  t415 = extract<15:8>(v4713)
  t416 = (v4808 - v4815)
  t417 = (extract<31:0>(v4827) & extract<31:0>(v4755))
  t418 = extract<63:56>(v4830)
  t419 = extract<55:48>(v4830)
  t420 = extract<47:40>(v4830)
  t421 = extract<39:32>(v4830)
  t422 = extract<31:24>(v4829)
  t423 = extract<23:16>(v4829)
  t424 = extract<15:8>(v4829)
  t425 = extract<63:56>(v4965)
  t426 = extract<55:48>(v4965)
  t427 = extract<47:40>(v4965)
  t428 = extract<39:32>(v4965)
  t429 = extract<31:24>(v4965)
  t430 = extract<23:16>(v4965)
  t431 = extract<15:8>(v4965)
  t432 = extract<63:56>(v5045)
  t433 = extract<55:48>(v5045)
  t434 = extract<47:40>(v5045)
  t435 = extract<39:32>(v5045)
  t436 = extract<31:24>(v5045)
  t437 = extract<23:16>(v5045)
  t438 = extract<15:8>(v5045)
  t439 = extract<63:56>(v5123)
  t440 = extract<55:48>(v5123)
  t441 = extract<47:40>(v5123)
  t442 = extract<39:32>(v5123)
  t443 = extract<31:24>(v5123)
  t444 = extract<23:16>(v5123)
  t445 = extract<15:8>(v5123)
  t446 = extract<63:56>(v5279)
  t447 = extract<55:48>(v5279)
  t448 = extract<47:40>(v5279)
  t449 = extract<39:32>(v5279)
  t450 = extract<31:24>(v5279)
  t451 = extract<23:16>(v5279)
  t452 = extract<15:8>(v5279)
  t453 = extract<63:56>(v5729)
  t454 = extract<55:48>(v5729)
  t455 = extract<47:40>(v5729)
  t456 = extract<39:32>(v5729)
  t457 = extract<31:24>(v5729)
  t458 = extract<23:16>(v5729)
  t459 = extract<15:8>(v5729)
  t460 = (extract<31:0>(v6557) & 0x56e766c)
  t461 = (v6572 - v6541)
  t462 = (extract<31:0>(v6594) | v6564)
  t463 = (v6541 - v6534)
  t464 = (extract<31:0>(v6550) + zext<?>(v6606))
  t465 = (v6612 - v6596)
  t466 = (v6621 + 0x2b73b36)
  t467 = extract<63:56>(v6712)
  t468 = extract<55:48>(v6712)
  t469 = extract<47:40>(v6712)
  t470 = extract<39:32>(v6712)
  t471 = extract<31:24>(v6712)
  t472 = extract<23:16>(v6712)
  t473 = extract<15:8>(v6712)
  t474 = extract<63:56>(v6483)
  t475 = extract<55:48>(v6483)
  t476 = extract<47:40>(v6483)
  t477 = extract<39:32>(v6483)
  t478 = extract<31:24>(v6483)
  t479 = extract<23:16>(v6483)
  t480 = extract<15:8>(v6483)
  t481 = ((((v6708 == 0) ? 0x1 : 0x0) | 0x1) & 0xdf)
  t482 = zext<?>(v6765)
  t483 = extract<63:56>(v6780)
  t484 = extract<55:48>(v6780)
  t485 = extract<47:40>(v6780)
  t486 = extract<39:32>(v6780)
  t487 = extract<31:24>(v6780)
  t488 = extract<23:16>(v6780)
  t489 = extract<15:8>(v6780)
  t490 = extract<63:56>(v6982)
  t491 = extract<55:48>(v6982)
  t492 = extract<47:40>(v6982)
  t493 = extract<39:32>(v6982)
  t494 = extract<31:24>(v6982)
  t495 = extract<23:16>(v6982)
  t496 = extract<15:8>(v6982)
  t497 = extract<63:56>(v7017)
  t498 = extract<55:48>(v7017)
  t499 = extract<47:40>(v7017)
  t500 = extract<39:32>(v7017)
  t501 = extract<31:24>(v7017)
  t502 = extract<23:16>(v7017)
  t503 = extract<15:8>(v7017)
  t504 = extract<63:56>(v7055)
  t505 = extract<55:48>(v7055)
  t506 = extract<47:40>(v7055)
  t507 = extract<39:32>(v7055)
  t508 = extract<31:24>(v7055)
  t509 = extract<23:16>(v7055)
  t510 = extract<15:8>(v7055)
  t511 = extract<63:56>(v7147)
  t512 = extract<55:48>(v7147)
  t513 = extract<47:40>(v7147)
  t514 = extract<39:32>(v7147)
  t515 = extract<31:24>(v7147)
  t516 = extract<23:16>(v7147)
  t517 = extract<15:8>(v7147)
  t518 = extract<63:56>(v7244)
  t519 = extract<55:48>(v7244)
  t520 = extract<47:40>(v7244)
  t521 = extract<39:32>(v7244)
  t522 = extract<31:24>(v7244)
  t523 = extract<23:16>(v7244)
  t524 = extract<15:8>(v7244)
  t525 = extract<63:56>(v7279)
  t526 = extract<55:48>(v7279)
  t527 = extract<47:40>(v7279)
  t528 = extract<39:32>(v7279)
  t529 = extract<31:24>(v7279)
  t530 = extract<23:16>(v7279)
  t531 = extract<15:8>(v7279)
  t532 = extract<63:56>(v7332)
  t533 = extract<55:48>(v7332)
  t534 = extract<47:40>(v7332)
  t535 = extract<39:32>(v7332)
  t536 = extract<31:24>(v7332)
  t537 = extract<23:16>(v7332)
  t538 = extract<15:8>(v7332)
  t539 = extract<63:56>(v7367)
  t540 = extract<55:48>(v7367)
  t541 = extract<47:40>(v7367)
  t542 = extract<39:32>(v7367)
  t543 = extract<31:24>(v7367)
  t544 = extract<23:16>(v7367)
  t545 = extract<15:8>(v7367)
  t546 = extract<63:56>(v7474)
  t547 = extract<55:48>(v7474)
  t548 = extract<47:40>(v7474)
  t549 = extract<39:32>(v7474)
  t550 = extract<31:24>(v7474)
  t551 = extract<23:16>(v7474)
  t552 = extract<15:8>(v7474)
  t553 = extract<63:56>(v7683)
  t554 = extract<55:48>(v7683)
  t555 = extract<47:40>(v7683)
  t556 = extract<39:32>(v7683)
  t557 = extract<31:24>(v7683)
  t558 = extract<23:16>(v7683)
  t559 = extract<15:8>(v7683)
  t560 = extract<63:56>(v7712)
  t561 = extract<55:48>(v7712)
  t562 = extract<47:40>(v7712)
  t563 = extract<39:32>(v7712)
  t564 = extract<31:24>(v7712)
  t565 = extract<23:16>(v7712)
  t566 = extract<15:8>(v7712)
  t567 = extract<7:0>(v7897)
  t568 = (0x2 * extract<7:0>(v7897))
  t569 = (0x3 * extract<7:0>(v7897))
  t570 = (0x4 * extract<7:0>(v7897))
  t571 = (0x5 * extract<7:0>(v7897))
  t572 = (0x6 * extract<7:0>(v7897))
  t573 = (0x7 * extract<7:0>(v7897))
  t574 = (0x8 * extract<7:0>(v7897))
  t575 = (0x9 * extract<7:0>(v7897))
  t576 = (0xa * extract<7:0>(v7897))
  t577 = (0xb * extract<7:0>(v7897))
  t578 = (0xc * extract<7:0>(v7897))
  t579 = (0xd * extract<7:0>(v7897))
  t580 = (0xe * extract<7:0>(v7897))
  t581 = (0xf * extract<7:0>(v7897))
  t582 = (0x10 * extract<7:0>(v7897))
  t583 = (0x11 * extract<7:0>(v7897))
  t584 = (0x12 * extract<7:0>(v7897))
  t585 = (0x13 * extract<7:0>(v7897))
  t586 = (0x14 * extract<7:0>(v7897))
  t587 = (0x15 * extract<7:0>(v7897))
  t588 = (0x16 * extract<7:0>(v7897))
  t589 = (0x17 * extract<7:0>(v7897))
  t590 = (0x18 * extract<7:0>(v7897))
  t591 = (0x19 * extract<7:0>(v7897))
  t592 = (0x1a * extract<7:0>(v7897))
  t593 = (0x1b * extract<7:0>(v7897))
  t594 = (0x1c * extract<7:0>(v7897))
  t595 = (0x1d * extract<7:0>(v7897))
  t596 = (0x1e * extract<7:0>(v7897))
  t597 = (0x1f * extract<7:0>(v7897))
  t598 = (0x20 * extract<7:0>(v7897))
  t599 = (0x21 * extract<7:0>(v7897))
  t600 = (0x22 * extract<7:0>(v7897))
  t601 = (0x23 * extract<7:0>(v7897))
  t602 = (0x24 * extract<7:0>(v7897))
  t603 = (0x25 * extract<7:0>(v7897))
  t604 = (0x26 * extract<7:0>(v7897))
  t605 = (0x27 * extract<7:0>(v7897))
  t606 = (0x28 * extract<7:0>(v7897))
  t607 = (0x29 * extract<7:0>(v7897))
  t608 = (0x2a * extract<7:0>(v7897))
  t609 = (0x2b * extract<7:0>(v7897))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1425f8382: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140dd6daa: mov rbp, rsp
    rbp = v2770;

    // 0x140dd6db4: mov rbx, qword ptr [r12 + 0x100]
    rbx = v2055;

    // 0x140dd6dbc: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x140dd6dce: mov r10, rbx
    r10 = v2792;

    // 0x140dd6dd1: and r10, rdx
    r10 = t1;

    // 0x140dd6dd4: lea rax, [rbx + 0x34]
    rax = t2;

    // 0x140dd6dd8: and rax, rdx
    rax = t3;

    // 0x140dd6ddb: mov rdx, rbx
    rdx = v2792;

    // 0x140dd6de5: shr rdx, 0x24
    rdx = t4;

    // 0x140dd6dec: mov r8d, edx
    r8 = t5;

    // 0x140dd6def: adc r8d, 0
    r8 = t6;

    // 0x140dd6df3: shl r8, 0x24
    r8 = t7;

    // 0x140dd6df7: or r8, rax
    r8 = t8;

    // 0x140dd6e48: mov rax, r15
    rax = v2955;

    // 0x140dd6e4b: sub rax, r8
    rax = t9;

    // 0x140dd6e4e: imul rax, r13
    rax = v2959;

    // 0x140dd6e6d: mov rdi, qword ptr [r12]
    rdi = v2710;

    // 0x140dd6e78: mov rdi, qword ptr [r12 + 8]
    rdi = v2048;

    // 0x140dd6e84: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x140dd6e99: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x140dd6ea5: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x140dd6eb1: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x140dd6ebd: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x140dd6ec5: mov r9, qword ptr [r12 + 0xe8]
    r9 = v2051;

    // 0x140dd6ed4: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x140dd6ee0: mov r9, qword ptr [r12 + 0xf8]
    r9 = v2053;

    // 0x140dd6eec: mov r9, qword ptr [r12 + 0x120]
    r9 = v2057;

    // 0x140dd6efb: mov r9, qword ptr [r12 + 0x150]
    r9 = v2403;

    // 0x140dd6f0a: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x140dd6f16: mov r9, qword ptr [r12 + 0x170]
    r9 = v2049;

    // 0x140dd6f54: lea r8, [rbx + 0x48]
    r8 = t10;

    // 0x140dd6f62: and r8, rcx
    r8 = t11;

    // 0x140dd6f68: adc edx, 0
    rdx = t12;

    // 0x140dd6f6b: shl rdx, 0x24
    rdx = t13;

    // 0x140dd6f6f: or rdx, r8
    rdx = t14;

    // 0x140dd6f72: mov rsi, r15
    rsi = v2955;

    // 0x140dd6f75: sub rsi, rdx
    rsi = t15;

    // 0x140dd6f78: imul rsi, r13
    rsi = v3281;

    // 0x140dd6f7c: add rsi, rdx
    rsi = t16;

    // 0x140dd6f8d: mov rdx, r12
    rdx = v3301;

    // 0x140dd6f9e: mov r8, rdx
    r8 = v3338;

    // 0x140dd6fa5: or rax, r8
    rax = v3305;

    // 0x140dd6fa8: mov r8, r12
    r8 = v3301;

    // 0x140dd6fd7: or rdx, r10
    rdx = v3415;

    // 0x140dd6fda: mov rax, rdx
    rax = v3429;

    // 0x140dd6fdd: sub rax, rsi
    rax = t17;

    // 0x140dd6fe0: mov rcx, r11
    rcx = v2988;

    // 0x140dd704a: mov rdx, r15
    rdx = v2955;

    // 0x140dd7050: mov rsi, rdx
    rsi = v3589;

    // 0x140dd7063: imul r8, r13
    r8 = v3609;

    // 0x140dd7067: mov rbx, qword ptr [rbp - 0x80]
    rbx = v3079;

    // 0x140dd706b: mov rsi, rbx
    rsi = v3621;

    // 0x140dd70a1: mov r9, rcx
    r9 = v3446;

    // 0x140dd70a8: add rax, r11
    rax = v3695;

    // 0x140dd70e5: imul r8, r13
    r8 = v3774;

    // 0x140dd7116: add rax, rdx
    rax = v3837;

    // 0x140dd7123: mov rsi, qword ptr [rcx + rax]
    rsi = v3301;

    // 0x140dd7138: mov rax, rbx
    rax = v3621;

    // 0x140dd7173: mov r12, qword ptr [rbp - 0x20]
    r12 = v2917;

    // 0x140dd717e: add rax, rdx
    rax = v3941;

    // 0x140dd7196: add rcx, rsi
    rcx = v3959;

    // 0x140dd7199: sub rcx, r15
    rcx = v3979;

    // 0x140dd719c: add r15, rax
    r15 = v3949;

    // 0x140dd71a7: add r15, rcx
    r15 = v3995;

    // 0x140dd71af: mov r8, qword ptr [rbp - 0x78]
    r8 = v3107;

    // 0x140dd71b3: mov r14, r8
    r14 = v4028;

    // 0x140dd71b9: mov rsi, r8
    rsi = v4028;

    // 0x140dd71ca: mov r11, rbx
    r11 = v4055;

    // 0x140dd71d8: add r11, r10
    r11 = v4068;

    // 0x140dd71e2: mov rcx, r13
    rcx = v4080;

    // 0x140dd71e9: add rcx, r11
    rcx = v4072;

    // 0x140dd7209: add rax, rax
    rax = v4119;

    // 0x140dd7216: add rcx, rdi
    rcx = v4134;

    // 0x140dd7219: mov rdi, rcx
    rdi = v4136;

    // 0x140dd721c: sub rcx, rax
    rcx = v4136;

    // 0x140dd7256: mov r8, rdx
    r8 = v4110;

    // 0x140dd72b5: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v2794;

    // 0x140dd72da: mov r14, r12
    r14 = v3935;

    // 0x140dd72dd: mov rax, qword ptr [rbp - 0x90]
    rax = v2792;

    // 0x140dd72eb: sub rax, r8
    rax = t18;

    // 0x140dd72ee: sub rax, rcx
    rax = v4426;

    // 0x140dd72f1: add rcx, r8
    rcx = v4363;

    // 0x140dd72f8: add rax, rcx
    rax = v4442;

    // 0x140dd7309: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3159;

    // 0x140dd730d: mov rdx, rsi
    rdx = v4475;

    // 0x140dd7310: xor rdx, rax
    rdx = t19;

    // 0x140dd7313: imul rdx, rax
    rdx = t20;

    // 0x140dd7317: mov rcx, rdx
    rcx = v4486;

    // 0x140dd731a: shr rcx, 0x3c
    rcx = t21;

    // 0x140dd731e: mov r9, rdx
    r9 = v4486;

    // 0x140dd7321: shr r9, 0x20
    r9 = t22;

    // 0x140dd7325: shr r9, cl
    r9 = t23;

    // 0x140dd7332: mov r8, rsi
    r8 = v4475;

    // 0x140dd7335: mov r10, rsi
    r10 = v4475;

    // 0x140dd7338: xor r8, rdi
    r8 = t24;

    // 0x140dd733b: imul r8, rdi
    r8 = t25;

    // 0x140dd733f: mov rcx, r8
    rcx = v4528;

    // 0x140dd7342: shr rcx, 0x3c
    rcx = t26;

    // 0x140dd7346: mov rsi, r8
    rsi = v4528;

    // 0x140dd7349: shr rsi, 0x20
    rsi = t27;

    // 0x140dd734d: shr rsi, cl
    rsi = t28;

    // 0x140dd7350: xor r9, rdx
    r9 = t29;

    // 0x140dd7353: imul r9, rax
    r9 = t30;

    // 0x140dd7357: xor rsi, r8
    rsi = t31;

    // 0x140dd735a: imul rsi, rdi
    rsi = t32;

    // 0x140dd7368: mov rdi, r10
    rdi = v4519;

    // 0x140dd736b: xor rdi, rdx
    rdi = t33;

    // 0x140dd736e: imul rdi, rdx
    rdi = t34;

    // 0x140dd7372: mov rcx, rdi
    rcx = v4590;

    // 0x140dd7375: shr rcx, 0x3c
    rcx = t35;

    // 0x140dd7379: mov rax, rdi
    rax = v4590;

    // 0x140dd737c: shr rax, 0x20
    rax = t36;

    // 0x140dd7380: shr rax, cl
    rax = t37;

    // 0x140dd7383: xor rax, rdi
    rax = t38;

    // 0x140dd7386: imul rax, rdx
    rax = t39;

    // 0x140dd738a: xor rax, rsi
    rax = t40;

    // 0x140dd7397: mov rdi, r10
    rdi = v4519;

    // 0x140dd739a: xor rdi, rdx
    rdi = t41;

    // 0x140dd739d: imul rdi, rdx
    rdi = t42;

    // 0x140dd73a1: mov rcx, rdi
    rcx = v4648;

    // 0x140dd73a4: shr rcx, 0x3c
    rcx = t43;

    // 0x140dd73a8: mov r8, rdi
    r8 = v4648;

    // 0x140dd73ab: shr r8, 0x20
    r8 = t44;

    // 0x140dd73af: shr r8, cl
    r8 = t45;

    // 0x140dd73bc: xor rcx, rax
    rcx = t46;

    // 0x140dd73bf: xor r8, rdi
    r8 = t47;

    // 0x140dd73c2: imul r8, rdx
    r8 = t48;

    // 0x140dd73c6: xor r8, rsi
    r8 = t49;

    // 0x140dd73d3: xor rdi, r8
    rdi = t50;

    // 0x140dd73d6: xor r9, rsi
    r9 = t51;

    // 0x140dd73ea: add r11, r9
    r11 = t52;

    // 0x140dd73ef: or rdi, rcx
    rdi = t53;

    // 0x140dd73f2: sete al
    rax = t54;

    // 0x140dd73ff: mov r8, r10
    r8 = v4519;

    // 0x140dd7402: xor r8, rdi
    r8 = t55;

    // 0x140dd7405: imul r8, rdi
    r8 = t56;

    // 0x140dd7409: mov rcx, r8
    rcx = v4768;

    // 0x140dd740c: shr rcx, 0x3c
    rcx = t57;

    // 0x140dd7410: mov r10, r8
    r10 = v4768;

    // 0x140dd7413: shr r10, 0x20
    r10 = t58;

    // 0x140dd7417: shr r10, cl
    r10 = t59;

    // 0x140dd741a: xor r10, r8
    r10 = t60;

    // 0x140dd741d: imul r10, rdi
    r10 = t61;

    // 0x140dd7421: xor r10, rsi
    r10 = t62;

    // 0x140dd7436: sete cl
    rcx = t63;

    // 0x140dd7439: and ecx, eax
    rcx = t64;

    // 0x140dd743b: mov r9, rcx
    r9 = v4830;

    // 0x140dd744c: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3027;

    // 0x140dd7450: mov r10, rsi
    r10 = v4852;

    // 0x140dd7453: xor r10, r8
    r10 = t65;

    // 0x140dd7456: imul r10, r8
    r10 = t66;

    // 0x140dd745a: mov rcx, r10
    rcx = v4863;

    // 0x140dd745d: shr rcx, 0x3c
    rcx = t67;

    // 0x140dd7461: mov rax, r10
    rax = v4863;

    // 0x140dd7464: shr rax, 0x20
    rax = t68;

    // 0x140dd7468: shr rax, cl
    rax = t69;

    // 0x140dd7475: mov r13, rsi
    r13 = v4852;

    // 0x140dd7478: mov r12, rsi
    r12 = v4852;

    // 0x140dd747b: xor r13, rdi
    r13 = t70;

    // 0x140dd747e: imul r13, rdi
    r13 = t71;

    // 0x140dd7482: mov rcx, r13
    rcx = v4905;

    // 0x140dd7485: shr rcx, 0x3c
    rcx = t72;

    // 0x140dd7489: mov rsi, r13
    rsi = v4905;

    // 0x140dd748c: shr rsi, 0x20
    rsi = t73;

    // 0x140dd7490: shr rsi, cl
    rsi = t74;

    // 0x140dd7493: xor rax, r10
    rax = t75;

    // 0x140dd7496: imul rax, r8
    rax = t76;

    // 0x140dd749a: xor rsi, r13
    rsi = t77;

    // 0x140dd749d: imul rsi, rdi
    rsi = t78;

    // 0x140dd74a1: xor rax, rsi
    rax = t79;

    // 0x140dd74ae: xor rcx, rax
    rcx = t80;

    // 0x140dd74b1: mov r10, rcx
    r10 = v4965;

    // 0x140dd74c5: mov rdi, r12
    rdi = v4896;

    // 0x140dd74c8: xor rdi, rax
    rdi = t81;

    // 0x140dd74cb: imul rdi, rax
    rdi = t82;

    // 0x140dd74cf: mov rcx, rdi
    rcx = v4996;

    // 0x140dd74d2: shr rcx, 0x3c
    rcx = t83;

    // 0x140dd74d6: mov r8, rdi
    r8 = v4996;

    // 0x140dd74d9: shr r8, 0x20
    r8 = t84;

    // 0x140dd74dd: shr r8, cl
    r8 = t85;

    // 0x140dd74e0: xor r8, rdi
    r8 = t86;

    // 0x140dd74e3: imul r8, rax
    r8 = t87;

    // 0x140dd74e7: xor r8, rsi
    r8 = t88;

    // 0x140dd74f4: xor rdx, r8
    rdx = t89;

    // 0x140dd7508: mov rdi, r12
    rdi = v4896;

    // 0x140dd750b: xor rdi, rax
    rdi = t90;

    // 0x140dd750e: imul rdi, rax
    rdi = t91;

    // 0x140dd7512: mov rcx, rdi
    rcx = v5074;

    // 0x140dd7515: shr rcx, 0x3c
    rcx = t92;

    // 0x140dd7519: mov r8, rdi
    r8 = v5074;

    // 0x140dd751c: shr r8, 0x20
    r8 = t93;

    // 0x140dd7520: shr r8, cl
    r8 = t94;

    // 0x140dd7523: xor r8, rdi
    r8 = t95;

    // 0x140dd7526: imul r8, rax
    r8 = t96;

    // 0x140dd752a: xor r8, rsi
    r8 = t97;

    // 0x140dd7537: xor rax, r8
    rax = t98;

    // 0x140dd753a: mov rdi, rax
    rdi = v5123;

    // 0x140dd7544: imul r11, r9
    r11 = t99;

    // 0x140dd754a: mov r13, rbx
    r13 = v4372;

    // 0x140dd754d: mov rbx, r14
    rbx = v4411;

    // 0x140dd7560: sub r8, r11
    r8 = t100;

    // 0x140dd7567: or rdx, r10
    rdx = t101;

    // 0x140dd756c: or rdx, rdi
    rdx = t102;

    // 0x140dd756f: sete cl
    rcx = t103;

    // 0x140dd7572: mov r9, rcx
    r9 = v5206;

    // 0x140dd757f: mov rdi, r12
    rdi = v4896;

    // 0x140dd7582: xor rdi, rax
    rdi = t104;

    // 0x140dd7585: imul rdi, rax
    rdi = t105;

    // 0x140dd7589: mov rcx, rdi
    rcx = v5221;

    // 0x140dd758c: shr rcx, 0x3c
    rcx = t106;

    // 0x140dd7590: mov r10, rdi
    r10 = v5221;

    // 0x140dd7593: shr r10, 0x20
    r10 = t107;

    // 0x140dd7597: shr r10, cl
    r10 = t108;

    // 0x140dd75a1: xor r10, rdi
    r10 = t109;

    // 0x140dd75a4: imul r10, rax
    r10 = t110;

    // 0x140dd75a8: xor r10, rsi
    r10 = t111;

    // 0x140dd75b2: add r8, r11
    r8 = v5143;

    // 0x140dd75b5: mov rax, r10
    rax = v5279;

    // 0x140dd75b8: sub rax, r8
    rax = t112;

    // 0x140dd75c5: add r14, rax
    r14 = t113;

    // 0x140dd75cc: add r14, r8
    r14 = v5297;

    // 0x140dd75d9: mov r9, qword ptr [rbp - 0x58]
    r9 = v3066;

    // 0x140dd75dd: mov rdi, r9
    rdi = v5339;

    // 0x140dd75e0: xor rdi, rsi
    rdi = t114;

    // 0x140dd75e3: imul rdi, rsi
    rdi = t115;

    // 0x140dd75e7: mov rcx, rdi
    rcx = v5350;

    // 0x140dd75ea: shr rcx, 0x3c
    rcx = t116;

    // 0x140dd75ee: mov rax, rdi
    rax = v5350;

    // 0x140dd75f1: shr rax, 0x20
    rax = t117;

    // 0x140dd75f5: shr rax, cl
    rax = t118;

    // 0x140dd75f8: xor rax, rdi
    rax = t119;

    // 0x140dd7605: mov r8, r9
    r8 = v5339;

    // 0x140dd7608: xor r8, rdi
    r8 = t120;

    // 0x140dd760b: imul r8, rdi
    r8 = t121;

    // 0x140dd760f: mov rcx, r8
    rcx = v5397;

    // 0x140dd7612: shr rcx, 0x3c
    rcx = t122;

    // 0x140dd7616: mov r10, r8
    r10 = v5397;

    // 0x140dd7619: shr r10, 0x20
    r10 = t123;

    // 0x140dd761d: shr r10, cl
    r10 = t124;

    // 0x140dd7620: imul rax, rsi
    rax = t125;

    // 0x140dd7624: xor r10, r8
    r10 = t126;

    // 0x140dd7627: imul r10, rdi
    r10 = t127;

    // 0x140dd762b: xor rax, r10
    rax = t128;

    // 0x140dd7638: mov r8, r9
    r8 = v5339;

    // 0x140dd763b: xor r8, rsi
    r8 = t129;

    // 0x140dd763e: imul r8, rsi
    r8 = t130;

    // 0x140dd7642: mov rcx, r8
    rcx = v5459;

    // 0x140dd7645: shr rcx, 0x3c
    rcx = t131;

    // 0x140dd7649: mov rdi, r8
    rdi = v5459;

    // 0x140dd764c: shr rdi, 0x20
    rdi = t132;

    // 0x140dd7650: shr rdi, cl
    rdi = t133;

    // 0x140dd765d: xor rcx, rax
    rcx = t134;

    // 0x140dd7660: xor rdi, r8
    rdi = t135;

    // 0x140dd7663: imul rdi, rsi
    rdi = t136;

    // 0x140dd7667: xor rdi, r10
    rdi = t137;

    // 0x140dd7674: xor r8, rdi
    r8 = t138;

    // 0x140dd7677: or r8, rcx
    r8 = t139;

    // 0x140dd7684: mov rsi, r9
    rsi = v5339;

    // 0x140dd7687: mov r11, r9
    r11 = v5339;

    // 0x140dd768a: xor rsi, rax
    rsi = t140;

    // 0x140dd768d: imul rsi, rax
    rsi = t141;

    // 0x140dd7691: mov rcx, rsi
    rcx = v5544;

    // 0x140dd7694: shr rcx, 0x3c
    rcx = t142;

    // 0x140dd7698: mov rdi, rsi
    rdi = v5544;

    // 0x140dd769b: shr rdi, 0x20
    rdi = t143;

    // 0x140dd769f: shr rdi, cl
    rdi = t144;

    // 0x140dd76a2: xor rdi, rsi
    rdi = t145;

    // 0x140dd76a5: imul rdi, rax
    rdi = t146;

    // 0x140dd76a9: xor rdi, r10
    rdi = t147;

    // 0x140dd76b6: xor rcx, rdi
    rcx = t148;

    // 0x140dd76bc: mov r9, qword ptr [rbp - 0x10]
    r9 = v2887;

    // 0x140dd76cd: sub rdx, r14
    rdx = t149;

    // 0x140dd76d8: mov rsi, rdx
    rsi = v5613;

    // 0x140dd76e2: or rcx, r8
    rcx = t150;

    // 0x140dd76e5: sete r12b
    r12 = t151;

    // 0x140dd76f3: mov rax, r11
    rax = v5535;

    // 0x140dd76f6: xor rax, rdi
    rax = t152;

    // 0x140dd76f9: imul rax, rdi
    rax = t153;

    // 0x140dd76fd: mov rcx, rax
    rcx = v5667;

    // 0x140dd7700: shr rcx, 0x3c
    rcx = t154;

    // 0x140dd7704: mov r8, rax
    r8 = v5667;

    // 0x140dd7707: shr r8, 0x20
    r8 = t155;

    // 0x140dd770b: shr r8, cl
    r8 = t156;

    // 0x140dd7718: mov r11, qword ptr [rbp - 0x30]
    r11 = v4454;

    // 0x140dd7723: xor r8, rax
    r8 = t157;

    // 0x140dd7726: imul r8, rdi
    r8 = t158;

    // 0x140dd772a: xor r8, r10
    r8 = t159;

    // 0x140dd7731: mov r10, r8
    r10 = v5729;

    // 0x140dd7734: sub r10, r14
    r10 = t160;

    // 0x140dd7737: sub r10, rsi
    r10 = v5749;

    // 0x140dd7744: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3301;

    // 0x140dd7748: mov r15, rbx
    r15 = v5767;

    // 0x140dd774b: xor r15, r8
    r15 = v5765;

    // 0x140dd7752: mov rcx, r15
    rcx = v5778;

    // 0x140dd7759: mov rdi, r15
    rdi = v5778;

    // 0x140dd776d: add r11, r10
    r11 = t161;

    // 0x140dd7781: mov r15, rbx
    r15 = v5767;

    // 0x140dd7784: xor r15, r8
    r15 = v5828;

    // 0x140dd778b: mov rcx, r15
    rcx = v5839;

    // 0x140dd7792: mov r10, r15
    r10 = v5839;

    // 0x140dd77b0: mov r9, rbx
    r9 = v5767;

    // 0x140dd77b3: xor r9, r8
    r9 = v5886;

    // 0x140dd77ba: mov rcx, r9
    rcx = v5897;

    // 0x140dd77c1: mov r15, r9
    r15 = v5897;

    // 0x140dd77fd: mov r9, qword ptr [rbp - 0x28]
    r9 = v3703;

    // 0x140dd7804: sub rdx, rsi
    rdx = v5613;

    // 0x140dd7807: sub rdx, r11
    rdx = v5988;

    // 0x140dd782a: mov r9, rbx
    r9 = v5767;

    // 0x140dd782d: xor r9, r8
    r9 = v6037;

    // 0x140dd7834: mov rcx, r9
    rcx = v6048;

    // 0x140dd783b: mov r15, r9
    r15 = v6048;

    // 0x140dd7874: mov rdi, rbx
    rdi = v5767;

    // 0x140dd7877: xor rdi, r8
    rdi = v6118;

    // 0x140dd787e: mov rcx, rdi
    rcx = v6129;

    // 0x140dd7885: mov rbx, rdi
    rbx = v6129;

    // 0x140dd7899: mov rcx, rbx
    rcx = v6169;

    // 0x140dd789c: sub rcx, r14
    rcx = t162;

    // 0x140dd789f: sub rcx, rsi
    rcx = v6178;

    // 0x140dd78a2: sub rcx, r11
    rcx = v6186;

    // 0x140dd78a5: sub rcx, rdx
    rcx = v6194;

    // 0x140dd78b2: add r8, rcx
    r8 = t163;

    // 0x140dd78b5: add r14, qword ptr [rbp - 0x98]
    r14 = t164;

    // 0x140dd78bc: add r14, rsi
    r14 = v6220;

    // 0x140dd78bf: add r14, r11
    r14 = v6228;

    // 0x140dd78c2: add r14, rdx
    r14 = v6236;

    // 0x140dd78c9: mov rdx, rax
    rdx = v6111;

    // 0x140dd78cc: add r14, r8
    r14 = v6244;

    // 0x140dd78cf: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v3014;

    // 0x140dd78d6: mov r9, rdi
    r9 = v6266;

    // 0x140dd78d9: mov rax, qword ptr [rbp - 0x40]
    rax = v3120;

    // 0x140dd78dd: sub r9, rax
    r9 = t165;

    // 0x140dd78e0: imul r9, qword ptr [rbp - 0x50]
    r9 = t166;

    // 0x140dd78e5: add r9, rax
    r9 = t167;

    // 0x140dd78f1: mov rax, qword ptr [rbp - 0x68]
    rax = v3719;

    // 0x140dd78f5: mov rsi, rax
    rsi = v6309;

    // 0x140dd78ff: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5250;

    // 0x140dd7903: or rcx, qword ptr [rbp - 0x60]
    rcx = v5153;

    // 0x140dd790e: sub rsi, r9
    rsi = t168;

    // 0x140dd791f: mov r8, rdi
    r8 = v6266;

    // 0x140dd7922: imul r8, rcx
    r8 = t169;

    // 0x140dd7926: sub r8, r9
    r8 = t170;

    // 0x140dd7929: sub r8, rsi
    r8 = v6371;

    // 0x140dd7930: sub rcx, r9
    rcx = t168;

    // 0x140dd7933: sub rcx, rsi
    rcx = v6391;

    // 0x140dd7936: add rsi, r9
    rsi = v6284;

    // 0x140dd7939: mov r15, r12
    r15 = v5711;

    // 0x140dd793c: or r15, qword ptr [rbp - 0x48]
    r15 = v5621;

    // 0x140dd7944: sub rcx, r8
    rcx = v6399;

    // 0x140dd7947: add rsi, r8
    rsi = v6407;

    // 0x140dd794a: mov rax, rdx
    rax = v6256;

    // 0x140dd794d: mov r12, rdx
    r12 = v6256;

    // 0x140dd7954: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6004;

    // 0x140dd7958: or rax, rdx
    rax = v6459;

    // 0x140dd7963: add rsi, rcx
    rsi = v6436;

    // 0x140dd7970: mov rcx, rdi
    rcx = v6266;

    // 0x140dd7973: and rcx, r9
    rcx = t171;

    // 0x140dd7976: add rcx, rcx
    rcx = t172;

    // 0x140dd7979: add r9, rdi
    r9 = t173;

    // 0x140dd797c: mov r8, r9
    r8 = v6510;

    // 0x140dd797f: sub r9, rcx
    r9 = t174;

    // 0x140dd7982: mov r10, rdi
    r10 = v6266;

    // 0x140dd7985: mov rcx, rdi
    rcx = v6266;

    // 0x140dd7992: and r10, rax
    r10 = t175;

    // 0x140dd7995: and r8, rax
    r8 = t176;

    // 0x140dd7998: mov r11, rdi
    r11 = v6266;

    // 0x140dd799b: shr r11, 0x24
    r11 = t177;

    // 0x140dd799f: shr rcx, 0x23
    rcx = t178;

    // 0x140dd79a3: and ecx, 0x56e766c
    rcx = t179;

    // 0x140dd79a9: and r9, rax
    r9 = t180;

    // 0x140dd79b1: seta al
    rax = t181;

    // 0x140dd79b4: or eax, ecx
    rax = t182;

    // 0x140dd79b9: adc r11d, 0
    r11 = t183;

    // 0x140dd79bd: sub r11d, eax
    r11 = t184;

    // 0x140dd79c0: add r11d, 0x2b73b36
    r11 = t185;

    // 0x140dd79c7: shl r11, 0x24
    r11 = t186;

    // 0x140dd79cb: or r11, r9
    r11 = t187;

    // 0x140dd79ce: mov r9, qword ptr [rbp - 0xb8]
    r9 = v5123;

    // 0x140dd79d5: or r9, qword ptr [rbp - 0xc0]
    r9 = t188;

    // 0x140dd79dc: mov rdi, r13
    rdi = v5149;

    // 0x140dd79e3: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3027;

    // 0x140dd79e7: sub rcx, r11
    rcx = t189;

    // 0x140dd79ea: mov r10, r15
    r10 = v6417;

    // 0x140dd79ed: or r10, rdx
    r10 = v6459;

    // 0x140dd79f0: or r10, r12
    r10 = v6446;

    // 0x140dd79f3: mov r8b, byte ptr [rbp - 1]
    r8 = t190;

    // 0x140dd79fa: or r9, qword ptr [rbp - 0xc8]
    r9 = t191;

    // 0x140dd7a0b: lea rdx, [r9 + r14 + 0x5dfbd]
    rdx = t192;

    // 0x140dd7a17: mov r12, qword ptr [rbp - 0xd0]
    r12 = v2673;

    // 0x140dd7a27: setne dl
    rdx = t193;

    // 0x140dd7a2a: or dl, r8b
    rdx = t194;

    // 0x140dd7a2d: and dl, al
    rdx = t195;

    // 0x140dd7a2f: movzx r13d, dl
    r13 = t196;

    // 0x140dd7a33: or r13, r10
    r13 = v6767;

    // 0x140dd7a36: imul rcx, r13
    rcx = t197;

    // 0x140dd7a3a: add rcx, r11
    rcx = t198;

    // 0x140dd7a4f: mov r8, qword ptr [rbp - 0xf8]
    r8 = v3040;

    // 0x140dd7a66: mov r14, qword ptr [rbp - 0xa0]
    r14 = v6333;

    // 0x140dd7a71: add rax, r8
    rax = v6808;

    // 0x140dd7acb: add rax, rdx
    rax = v6834;

    // 0x140dd7ace: sub r8, rdx
    r8 = v6921;

    // 0x140dd7ad6: add r8, rax
    r8 = v6929;

    // 0x140dd7ade: mov rax, qword ptr [rbp - 0x110]
    rax = v3053;

    // 0x140dd7ae5: sub rax, r11
    rax = t199;

    // 0x140dd7ae8: imul rax, r13
    rax = t200;

    // 0x140dd7aec: add rax, r11
    rax = t201;

    // 0x140dd7afe: imul rax, r13
    rax = t202;

    // 0x140dd7b0c: add rcx, rax
    rcx = t203;

    // 0x140dd7b0f: imul rcx, qword ptr [rbp - 0x58]
    rcx = t204;

    // 0x140dd7b26: imul rax, r13
    rax = t205;

    // 0x140dd7b34: add rax, rcx
    rax = t206;

    // 0x140dd7b37: inc rax
    rax = t207;

    // 0x140dd7b3a: imul rax, qword ptr [rbp - 0x80]
    rax = t208;

    // 0x140dd7b47: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3719;

    // 0x140dd7b4b: mov rax, rsi
    rax = v7070;

    // 0x140dd7b5f: mov rcx, rsi
    rcx = v7070;

    // 0x140dd7b73: or rcx, rax
    rcx = v7119;

    // 0x140dd7b76: mov rax, qword ptr [rbp - 0x118]
    rax = v3094;

    // 0x140dd7b7d: sub rax, rcx
    rax = v7133;

    // 0x140dd7b80: imul rax, r13
    rax = t209;

    // 0x140dd7b84: add rax, rcx
    rax = v7143;

    // 0x140dd7b8f: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3107;

    // 0x140dd7b93: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4363;

    // 0x140dd7b9d: mov rax, rdx
    rax = v7170;

    // 0x140dd7ba0: mov rdi, qword ptr [rbp - 0x50]
    rdi = v4830;

    // 0x140dd7ba4: imul rax, rdi
    rax = t210;

    // 0x140dd7ba8: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6313;

    // 0x140dd7baf: add rcx, rax
    rcx = t211;

    // 0x140dd7bb2: sub rsi, rax
    rsi = t212;

    // 0x140dd7bb5: sub rdx, rax
    rdx = t213;

    // 0x140dd7bbc: add rcx, rsi
    rcx = v7196;

    // 0x140dd7bbf: sub rdx, rsi
    rdx = v7212;

    // 0x140dd7bc6: add rdx, rcx
    rdx = v7224;

    // 0x140dd7bd1: mov rax, qword ptr [rbp - 0x120]
    rax = v3133;

    // 0x140dd7bd8: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3452;

    // 0x140dd7bdf: sub rax, rcx
    rax = v7263;

    // 0x140dd7be2: imul rax, r13
    rax = t214;

    // 0x140dd7be6: add rax, rcx
    rax = v7275;

    // 0x140dd7bf1: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3146;

    // 0x140dd7bf8: sub rcx, r15
    rcx = t215;

    // 0x140dd7c05: add rax, rcx
    rax = t216;

    // 0x140dd7c15: imul rax, r13
    rax = t217;

    // 0x140dd7c19: add rcx, rax
    rcx = t218;

    // 0x140dd7c24: mov rax, qword ptr [rbp - 0x70]
    rax = v3159;

    // 0x140dd7c28: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3185;

    // 0x140dd7c2f: sub rax, rcx
    rax = v7351;

    // 0x140dd7c32: imul rax, r13
    rax = t219;

    // 0x140dd7c36: add rax, rcx
    rax = v7363;

    // 0x140dd7c41: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3172;

    // 0x140dd7c48: mov rdx, qword ptr [rbp - 0x90]
    rdx = v2792;

    // 0x140dd7c4f: sub rsi, rdx
    rsi = t220;

    // 0x140dd7c52: mov rcx, rdi
    rcx = v7180;

    // 0x140dd7c55: imul r9, rdi
    r9 = t221;

    // 0x140dd7c63: imul rax, rdi
    rax = t222;

    // 0x140dd7c67: imul rcx, rsi
    rcx = t223;

    // 0x140dd7c6b: mov r8, qword ptr [rbp - 0x100]
    r8 = v3859;

    // 0x140dd7c72: sub r8, rdx
    r8 = t224;

    // 0x140dd7c75: sub r8, rcx
    r8 = t225;

    // 0x140dd7c7c: add rdx, rcx
    rdx = t226;

    // 0x140dd7c7f: sub rsi, rcx
    rsi = t227;

    // 0x140dd7c82: mov rcx, rsi
    rcx = v7444;

    // 0x140dd7c85: add rdx, r8
    rdx = v7436;

    // 0x140dd7c88: sub rcx, r8
    rcx = v7452;

    // 0x140dd7c8f: add rcx, rdx
    rcx = v7454;

    // 0x140dd7c9a: mov r14, qword ptr [rbp - 0x98]
    r14 = v3001;

    // 0x140dd7ca1: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v4713;

    // 0x140dd7ca8: lea rcx, [r14 + rdi]
    rcx = t228;

    // 0x140dd7cb6: sub rdx, rcx
    rdx = t229;

    // 0x140dd7cb9: mov r15, qword ptr [rbp - 0x20]
    r15 = v5250;

    // 0x140dd7cc1: add rdi, rdx
    rdi = v7495;

    // 0x140dd7cce: sub rsi, rdi
    rsi = t230;

    // 0x140dd7cd1: mov r11, qword ptr [rbp - 0x48]
    r11 = v5621;

    // 0x140dd7cd9: mov r8, qword ptr [rbp - 0x30]
    r8 = v5729;

    // 0x140dd7cdd: sub r8, rdi
    r8 = t231;

    // 0x140dd7ce0: sub r8, r11
    r8 = v7541;

    // 0x140dd7ce3: mov r13, r8
    r13 = v7549;

    // 0x140dd7cf0: add r8, r13
    r8 = t232;

    // 0x140dd7cfb: sub rsi, r11
    rsi = v7525;

    // 0x140dd7cfe: sub rsi, r8
    rsi = v7573;

    // 0x140dd7d06: sub rbx, rdi
    rbx = t233;

    // 0x140dd7d09: sub rbx, r11
    rbx = v7593;

    // 0x140dd7d0c: mov rdi, r11
    rdi = v7535;

    // 0x140dd7d0f: sub rbx, r8
    rbx = v7601;

    // 0x140dd7d12: sub rbx, rsi
    rbx = v7611;

    // 0x140dd7d1f: add r11, rbx
    r11 = t234;

    // 0x140dd7d27: add rdx, rcx
    rdx = v7497;

    // 0x140dd7d2a: add rdx, rdi
    rdx = v7641;

    // 0x140dd7d2d: add rdx, r8
    rdx = v7649;

    // 0x140dd7d30: add rdx, rsi
    rdx = v7657;

    // 0x140dd7d3d: add rcx, rdx
    rcx = t235;

    // 0x140dd7d40: add rcx, r11
    rcx = v7675;

    // 0x140dd7d58: add rcx, qword ptr [rbp - 0xd8]
    rcx = t236;

    // 0x140dd7d71: add rcx, rax
    rcx = t237;

    // 0x140dd7d79: sub rax, rcx
    rax = v7406;

    // 0x140dd7d86: add rdx, rax
    rdx = t238;

    // 0x140dd7d8d: sub rax, rdx
    rax = v7745;

    // 0x140dd7d9a: add rsi, rax
    rsi = t239;

    // 0x140dd7da1: add r9, qword ptr [rbp - 0x88]
    r9 = t240;

    // 0x140dd7da8: add r9, rcx
    r9 = v7789;

    // 0x140dd7dab: add r9, rdx
    r9 = v7797;

    // 0x140dd7dae: add r9, rsi
    r9 = v7805;

    // 0x140dd7dbb: add rax, r9
    rax = t241;

    // 0x140dd7dbe: add rax, qword ptr [rbp - 0x18]
    rax = t242;

    // 0x140dd7dc9: pop rbp
    rbp = v2057;

    // 0x140430f9e: mov rsp, r12
    rsp = v6725;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6483;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6780;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6949;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6982;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7017;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7147;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7244;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7279;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7332;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7367;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7474;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140430fae: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t243;
    *(uint8_t*)0x7fff001fee4e = t244;
    *(uint8_t*)0x7fff001fee4d = t245;
    *(uint8_t*)0x7fff001fee4c = t246;
    *(uint8_t*)0x7fff001fee4b = t247;
    *(uint8_t*)0x7fff001fee4a = t248;
    *(uint8_t*)0x7fff001fee49 = t249;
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
    *(uint8_t*)0x7fff001fee77 = t250;
    *(uint8_t*)0x7fff001fee76 = t251;
    *(uint8_t*)0x7fff001fee75 = t252;
    *(uint8_t*)0x7fff001fee74 = t253;
    *(uint8_t*)0x7fff001fee73 = t254;
    *(uint8_t*)0x7fff001fee72 = t255;
    *(uint8_t*)0x7fff001fee71 = t256;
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
    *(uint8_t*)0x7fff001fee97 = t257;
    *(uint8_t*)0x7fff001fee96 = t258;
    *(uint8_t*)0x7fff001fee95 = t259;
    *(uint8_t*)0x7fff001fee94 = t260;
    *(uint8_t*)0x7fff001fee93 = t261;
    *(uint8_t*)0x7fff001fee92 = t262;
    *(uint8_t*)0x7fff001fee91 = t263;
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
    *(uint8_t*)0x7fff001feecf = t264;
    *(uint8_t*)0x7fff001feece = t265;
    *(uint8_t*)0x7fff001feecd = t266;
    *(uint8_t*)0x7fff001feecc = t267;
    *(uint8_t*)0x7fff001feecb = t268;
    *(uint8_t*)0x7fff001feeca = t269;
    *(uint8_t*)0x7fff001feec9 = t270;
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
    *(uint8_t*)0x7fff001fee27 = t271;
    *(uint8_t*)0x7fff001fee26 = t272;
    *(uint8_t*)0x7fff001fee25 = t273;
    *(uint8_t*)0x7fff001fee24 = t274;
    *(uint8_t*)0x7fff001fee23 = t275;
    *(uint8_t*)0x7fff001fee22 = t276;
    *(uint8_t*)0x7fff001fee21 = t277;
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
    *(uint8_t*)0x7fff001fef2f = t278;
    *(uint8_t*)0x7fff001fef2e = t279;
    *(uint8_t*)0x7fff001fef2d = t280;
    *(uint8_t*)0x7fff001fef2c = t281;
    *(uint8_t*)0x7fff001fef2b = t282;
    *(uint8_t*)0x7fff001fef2a = t283;
    *(uint8_t*)0x7fff001fef29 = t284;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t285;
    *(uint8_t*)0x7fff001fef3e = t286;
    *(uint8_t*)0x7fff001fef3d = t287;
    *(uint8_t*)0x7fff001fef3c = t288;
    *(uint8_t*)0x7fff001fef3b = t289;
    *(uint8_t*)0x7fff001fef3a = t290;
    *(uint8_t*)0x7fff001fef39 = t291;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t292;
    *(uint8_t*)0x7fff001fef46 = t293;
    *(uint8_t*)0x7fff001fef45 = t294;
    *(uint8_t*)0x7fff001fef44 = t295;
    *(uint8_t*)0x7fff001fef43 = t296;
    *(uint8_t*)0x7fff001fef42 = t297;
    *(uint8_t*)0x7fff001fef41 = t298;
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
    *(uint8_t*)0x7fff001fef67 = t299;
    *(uint8_t*)0x7fff001fef66 = t300;
    *(uint8_t*)0x7fff001fef65 = t301;
    *(uint8_t*)0x7fff001fef64 = t302;
    *(uint8_t*)0x7fff001fef63 = t303;
    *(uint8_t*)0x7fff001fef62 = t304;
    *(uint8_t*)0x7fff001fef61 = t305;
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
    *(uint8_t*)0x7fff001fef97 = t306;
    *(uint8_t*)0x7fff001fef96 = t307;
    *(uint8_t*)0x7fff001fef95 = t308;
    *(uint8_t*)0x7fff001fef94 = t309;
    *(uint8_t*)0x7fff001fef93 = t310;
    *(uint8_t*)0x7fff001fef92 = t311;
    *(uint8_t*)0x7fff001fef91 = t312;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t313;
    *(uint8_t*)0x7fff001fef9e = t314;
    *(uint8_t*)0x7fff001fef9d = t315;
    *(uint8_t*)0x7fff001fef9c = t316;
    *(uint8_t*)0x7fff001fef9b = t317;
    *(uint8_t*)0x7fff001fef9a = t318;
    *(uint8_t*)0x7fff001fef99 = t319;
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
    *(uint8_t*)0x7fff001fefb7 = t320;
    *(uint8_t*)0x7fff001fefb6 = t321;
    *(uint8_t*)0x7fff001fefb5 = t322;
    *(uint8_t*)0x7fff001fefb4 = t323;
    *(uint8_t*)0x7fff001fefb3 = t324;
    *(uint8_t*)0x7fff001fefb2 = t325;
    *(uint8_t*)0x7fff001fefb1 = t326;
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

    // 0x1403b7702: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1425f8393: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1425f83a4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140dd6da9: push rbp
    *(uint8_t*)0x7fff001fee37 = t299;
    *(uint8_t*)0x7fff001fee36 = t300;
    *(uint8_t*)0x7fff001fee35 = t301;
    *(uint8_t*)0x7fff001fee34 = t302;
    *(uint8_t*)0x7fff001fee33 = t303;
    *(uint8_t*)0x7fff001fee32 = t304;
    *(uint8_t*)0x7fff001fee31 = t305;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140dd6dde: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = t327;
    *(uint8_t*)0x7fff001feda6 = t328;
    *(uint8_t*)0x7fff001feda5 = t329;
    *(uint8_t*)0x7fff001feda4 = t330;
    *(uint8_t*)0x7fff001feda3 = t331;
    *(uint8_t*)0x7fff001feda2 = t332;
    *(uint8_t*)0x7fff001feda1 = t333;
    *(uint64_t*)0x7fff001feda0 = v2792;

    // 0x140dd6de9: cmp rax, r10
    *(bytes<0>*)<sym> = t334;

    // 0x140dd6dec: mov r8d, edx
    *(bytes<0>*)<sym> = t335;

    // 0x140dd6def: adc r8d, 0
    *(bytes<0>*)<sym> = t336;

    // 0x140dd6e06: cmp r14, rax
    *(bytes<0>*)<sym> = 0x9d9595750e473656;

    // 0x140dd6e0c: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2887;

    // 0x140dd6e1d: cmp r14, rax
    *(bytes<0>*)<sym> = 0xfc27f04f23ff71c2;

    // 0x140dd6e24: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v2917;

    // 0x140dd6e32: cmp r14, rax
    *(bytes<0>*)<sym> = 0xfc27f04f23ff71c1;

    // 0x140dd6e38: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x140dd6e5f: cmp r14, r9
    *(bytes<0>*)<sym> = 0x68b59408fd658e94;

    // 0x140dd6e66: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v2673;

    // 0x140dd6e71: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0xb;
    *(uint8_t*)0x7fff001fed9e = 0x66;
    *(uint8_t*)0x7fff001fed9d = 0xb0;
    *(uint8_t*)0x7fff001fed9c = 0xcb;
    *(uint8_t*)0x7fff001fed9b = 0xbb;
    *(uint8_t*)0x7fff001fed9a = 0x67;
    *(uint8_t*)0x7fff001fed99 = 0xd0;
    *(uint64_t*)0x7fff001fed98 = v3001;

    // 0x140dd6e7d: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t337;
    *(uint8_t*)0x7fff001fed46 = t338;
    *(uint8_t*)0x7fff001fed45 = t339;
    *(uint8_t*)0x7fff001fed44 = t340;
    *(uint8_t*)0x7fff001fed43 = t341;
    *(uint8_t*)0x7fff001fed42 = t342;
    *(uint8_t*)0x7fff001fed41 = t343;
    *(uint64_t*)0x7fff001fed40 = v3014;

    // 0x140dd6e89: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t344;
    *(uint8_t*)0x7fff001fee1e = t345;
    *(uint8_t*)0x7fff001fee1d = t346;
    *(uint8_t*)0x7fff001fee1c = t347;
    *(uint8_t*)0x7fff001fee1b = t348;
    *(uint8_t*)0x7fff001fee1a = t349;
    *(uint8_t*)0x7fff001fee19 = t350;
    *(uint64_t*)0x7fff001fee18 = v3027;

    // 0x140dd6e92: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x60;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x4;
    *(uint64_t*)0x7fff001fed38 = v3040;

    // 0x140dd6e9e: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t351;
    *(uint8_t*)0x7fff001fed26 = t352;
    *(uint8_t*)0x7fff001fed25 = t353;
    *(uint8_t*)0x7fff001fed24 = t354;
    *(uint8_t*)0x7fff001fed23 = t355;
    *(uint8_t*)0x7fff001fed22 = t356;
    *(uint8_t*)0x7fff001fed21 = t357;
    *(uint64_t*)0x7fff001fed20 = v3053;

    // 0x140dd6ead: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t358;
    *(uint8_t*)0x7fff001fedde = t359;
    *(uint8_t*)0x7fff001feddd = t360;
    *(uint8_t*)0x7fff001feddc = t361;
    *(uint8_t*)0x7fff001feddb = t362;
    *(uint8_t*)0x7fff001fedda = t363;
    *(uint8_t*)0x7fff001fedd9 = t364;
    *(uint64_t*)0x7fff001fedd8 = v3066;

    // 0x140dd6eb9: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xf0;
    *(uint64_t*)0x7fff001fedb0 = v3079;

    // 0x140dd6ecd: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = t365;
    *(uint8_t*)0x7fff001fed1e = t366;
    *(uint8_t*)0x7fff001fed1d = t367;
    *(uint8_t*)0x7fff001fed1c = t368;
    *(uint8_t*)0x7fff001fed1b = t369;
    *(uint8_t*)0x7fff001fed1a = t370;
    *(uint8_t*)0x7fff001fed19 = t371;
    *(uint64_t*)0x7fff001fed18 = v3094;

    // 0x140dd6edc: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3107;

    // 0x140dd6ee8: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t372;
    *(uint8_t*)0x7fff001fedf6 = t373;
    *(uint8_t*)0x7fff001fedf5 = t374;
    *(uint8_t*)0x7fff001fedf4 = t375;
    *(uint8_t*)0x7fff001fedf3 = t376;
    *(uint8_t*)0x7fff001fedf2 = t377;
    *(uint8_t*)0x7fff001fedf1 = t378;
    *(uint64_t*)0x7fff001fedf0 = v3120;

    // 0x140dd6ef4: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = t379;
    *(uint8_t*)0x7fff001fed16 = t380;
    *(uint8_t*)0x7fff001fed15 = t381;
    *(uint8_t*)0x7fff001fed14 = t382;
    *(uint8_t*)0x7fff001fed13 = t383;
    *(uint8_t*)0x7fff001fed12 = t384;
    *(uint8_t*)0x7fff001fed11 = t385;
    *(uint64_t*)0x7fff001fed10 = v3133;

    // 0x140dd6f03: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = t386;
    *(uint8_t*)0x7fff001fed0e = t387;
    *(uint8_t*)0x7fff001fed0d = t388;
    *(uint8_t*)0x7fff001fed0c = t389;
    *(uint8_t*)0x7fff001fed0b = t390;
    *(uint8_t*)0x7fff001fed0a = t391;
    *(uint8_t*)0x7fff001fed09 = t392;
    *(uint64_t*)0x7fff001fed08 = v3146;

    // 0x140dd6f12: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t393;
    *(uint8_t*)0x7fff001fedc6 = t394;
    *(uint8_t*)0x7fff001fedc5 = t395;
    *(uint8_t*)0x7fff001fedc4 = t396;
    *(uint8_t*)0x7fff001fedc3 = t397;
    *(uint8_t*)0x7fff001fedc2 = t398;
    *(uint8_t*)0x7fff001fedc1 = t399;
    *(uint64_t*)0x7fff001fedc0 = v3159;

    // 0x140dd6f1e: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = t400;
    *(uint8_t*)0x7fff001fecfe = t401;
    *(uint8_t*)0x7fff001fecfd = t402;
    *(uint8_t*)0x7fff001fecfc = t403;
    *(uint8_t*)0x7fff001fecfb = t404;
    *(uint8_t*)0x7fff001fecfa = t405;
    *(uint8_t*)0x7fff001fecf9 = t406;
    *(uint64_t*)0x7fff001fecf8 = v3172;

    // 0x140dd6f29: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3185;

    // 0x140dd6f65: cmp r8, r10
    *(bytes<0>*)<sym> = t407;

    // 0x140dd6f68: adc edx, 0
    *(bytes<0>*)<sym> = t408;

    // 0x140dd6f96: cmp eax, 0x30
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dd6fab: mov qword ptr [rbp - 0x38], r12
    *(uint64_t*)0x7fff001fedf8 = v3301;

    // 0x140dd6fb6: test edx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dd6feb: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3452;

    // 0x140dd7019: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dd702b: cmp ebx, eax
    *(bytes<0>*)<sym> = 0xfff7f;

    // 0x140dd7039: mov dword ptr [rdx + r15], r10d
    *(uint32_t*)0x7fff001fecf0 = 0x0;

    // 0x140dd7097: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v3092;

    // 0x140dd70b9: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3719;

    // 0x140dd70c4: mov qword ptr [rax + r15], r12
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3301;

    // 0x140dd7127: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3859;

    // 0x140dd7149: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = 0x44;
    *(uint8_t*)0x7fff001fed8e = 0x44;
    *(uint8_t*)0x7fff001fed8d = 0xb;
    *(uint8_t*)0x7fff001fed8c = 0x83;
    *(uint8_t*)0x7fff001fed8b = 0xfe;
    *(uint8_t*)0x7fff001fed8a = 0x4c;
    *(uint8_t*)0x7fff001fed89 = 0xad;
    *(uint64_t*)0x7fff001fed88 = v2794;

    // 0x140dd71a3: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v3703;

    // 0x140dd7260: cmp r10, r11
    *(bytes<0>*)<sym> = v4068;

    // 0x140dd7267: cmp rdx, r11
    *(bytes<0>*)<sym> = v4110;

    // 0x140dd728e: cmp rdi, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dd7297: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dd72e4: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x1b;
    *(uint8_t*)0x7fff001fed56 = 0xbe;
    *(uint8_t*)0x7fff001fed55 = 0x7a;
    *(uint8_t*)0x7fff001fed54 = 0xf4;
    *(uint8_t*)0x7fff001fed53 = 0x3e;
    *(uint8_t*)0x7fff001fed52 = 0x9;
    *(uint8_t*)0x7fff001fed51 = 0x3e;
    *(uint64_t*)0x7fff001fed50 = v4363;

    // 0x140dd72fb: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4454;

    // 0x140dd73d9: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t409;
    *(uint8_t*)0x7fff001fed4e = t410;
    *(uint8_t*)0x7fff001fed4d = t411;
    *(uint8_t*)0x7fff001fed4c = t412;
    *(uint8_t*)0x7fff001fed4b = t413;
    *(uint8_t*)0x7fff001fed4a = t414;
    *(uint8_t*)0x7fff001fed49 = t415;
    *(uint64_t*)0x7fff001fed48 = v4713;

    // 0x140dd742e: cmp r10, rcx
    *(bytes<0>*)<sym> = t416;

    // 0x140dd7439: and ecx, eax
    *(bytes<0>*)<sym> = t417;

    // 0x140dd743e: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t418;
    *(uint8_t*)0x7fff001fede6 = t419;
    *(uint8_t*)0x7fff001fede5 = t420;
    *(uint8_t*)0x7fff001fede4 = t421;
    *(uint8_t*)0x7fff001fede3 = t422;
    *(uint8_t*)0x7fff001fede2 = t423;
    *(uint8_t*)0x7fff001fede1 = t424;
    *(uint64_t*)0x7fff001fede0 = v4830;

    // 0x140dd74b4: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t425;
    *(uint8_t*)0x7fff001fed6e = t426;
    *(uint8_t*)0x7fff001fed6d = t427;
    *(uint8_t*)0x7fff001fed6c = t428;
    *(uint8_t*)0x7fff001fed6b = t429;
    *(uint8_t*)0x7fff001fed6a = t430;
    *(uint8_t*)0x7fff001fed69 = t431;
    *(uint64_t*)0x7fff001fed68 = v4965;

    // 0x140dd74f7: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t432;
    *(uint8_t*)0x7fff001fed76 = t433;
    *(uint8_t*)0x7fff001fed75 = t434;
    *(uint8_t*)0x7fff001fed74 = t435;
    *(uint8_t*)0x7fff001fed73 = t436;
    *(uint8_t*)0x7fff001fed72 = t437;
    *(uint8_t*)0x7fff001fed71 = t438;
    *(uint64_t*)0x7fff001fed70 = v5045;

    // 0x140dd753d: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t439;
    *(uint8_t*)0x7fff001fed7e = t440;
    *(uint8_t*)0x7fff001fed7d = t441;
    *(uint8_t*)0x7fff001fed7c = t442;
    *(uint8_t*)0x7fff001fed7b = t443;
    *(uint8_t*)0x7fff001fed7a = t444;
    *(uint8_t*)0x7fff001fed79 = t445;
    *(uint64_t*)0x7fff001fed78 = v5123;

    // 0x140dd7552: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5153;

    // 0x140dd759d: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5250;

    // 0x140dd75ab: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t446;
    *(uint8_t*)0x7fff001fed5e = t447;
    *(uint8_t*)0x7fff001fed5d = t448;
    *(uint8_t*)0x7fff001fed5c = t449;
    *(uint8_t*)0x7fff001fed5b = t450;
    *(uint8_t*)0x7fff001fed5a = t451;
    *(uint8_t*)0x7fff001fed59 = t452;
    *(uint64_t*)0x7fff001fed58 = v5279;

    // 0x140dd76d4: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5621;

    // 0x140dd771c: mov qword ptr [rcx + r15], r11
    *(uint8_t*)0x7fff001ff00f = 0x1b;
    *(uint8_t*)0x7fff001ff00e = 0xbe;
    *(uint8_t*)0x7fff001ff00d = 0x7a;
    *(uint8_t*)0x7fff001ff00c = 0xf4;
    *(uint8_t*)0x7fff001ff00b = 0x3e;
    *(uint8_t*)0x7fff001ff00a = 0x9;
    *(uint8_t*)0x7fff001ff009 = 0x3e;
    *(uint64_t*)0x7fff001ff008 = v5698;

    // 0x140dd772d: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t453;
    *(uint8_t*)0x7fff001fee06 = t454;
    *(uint8_t*)0x7fff001fee05 = t455;
    *(uint8_t*)0x7fff001fee04 = t456;
    *(uint8_t*)0x7fff001fee03 = t457;
    *(uint8_t*)0x7fff001fee02 = t458;
    *(uint8_t*)0x7fff001fee01 = t459;
    *(uint64_t*)0x7fff001fee00 = v5729;

    // 0x140dd77f3: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5711;

    // 0x140dd780e: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6004;

    // 0x140dd7859: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x92b49e8df4753bc5;

    // 0x140dd78fb: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6313;

    // 0x140dd7907: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6333;

    // 0x140dd7950: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6256;

    // 0x140dd795b: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6461;

    // 0x140dd79a3: and ecx, 0x56e766c
    *(bytes<0>*)<sym> = t460;

    // 0x140dd79ae: cmp r9, r8
    *(bytes<0>*)<sym> = t461;

    // 0x140dd79b4: or eax, ecx
    *(bytes<0>*)<sym> = t462;

    // 0x140dd79b6: cmp r8, r10
    *(bytes<0>*)<sym> = t463;

    // 0x140dd79b9: adc r11d, 0
    *(bytes<0>*)<sym> = t464;

    // 0x140dd79bd: sub r11d, eax
    *(bytes<0>*)<sym> = t465;

    // 0x140dd79c0: add r11d, 0x2b73b36
    *(bytes<0>*)<sym> = t466;

    // 0x140dd7a13: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t467;
    *(uint8_t*)0x7fff001fee1e = t468;
    *(uint8_t*)0x7fff001fee1d = t469;
    *(uint8_t*)0x7fff001fee1c = t470;
    *(uint8_t*)0x7fff001fee1b = t471;
    *(uint8_t*)0x7fff001fee1a = t472;
    *(uint8_t*)0x7fff001fee19 = t473;
    *(uint64_t*)0x7fff001fee18 = v6712;

    // 0x140dd7a1e: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = t467;
    *(uint8_t*)0x7fff001fee46 = t468;
    *(uint8_t*)0x7fff001fee45 = t469;
    *(uint8_t*)0x7fff001fee44 = t470;
    *(uint8_t*)0x7fff001fee43 = t471;
    *(uint8_t*)0x7fff001fee42 = t472;
    *(uint8_t*)0x7fff001fee41 = t473;
    *(uint64_t*)0x7fff001fee40 = v6712;

    // 0x140dd7a22: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t474;
    *(uint8_t*)0x7fff001fee4e = t475;
    *(uint8_t*)0x7fff001fee4d = t476;
    *(uint8_t*)0x7fff001fee4c = t477;
    *(uint8_t*)0x7fff001fee4b = t478;
    *(uint8_t*)0x7fff001fee4a = t479;
    *(uint8_t*)0x7fff001fee49 = t480;
    *(uint64_t*)0x7fff001fee48 = v6483;

    // 0x140dd7a2f: movzx r13d, dl
    *(bytes<0>*)<sym> = t481;
    *(bytes<0>*)<sym> = t482;

    // 0x140dd7a3d: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t483;
    *(uint8_t*)0x7fff001fee76 = t484;
    *(uint8_t*)0x7fff001fee75 = t485;
    *(uint8_t*)0x7fff001fee74 = t486;
    *(uint8_t*)0x7fff001fee73 = t487;
    *(uint8_t*)0x7fff001fee72 = t488;
    *(uint8_t*)0x7fff001fee71 = t489;
    *(uint64_t*)0x7fff001fee70 = v6780;

    // 0x140dd7ad9: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v6949;

    // 0x140dd7aef: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t490;
    *(uint8_t*)0x7fff001fee96 = t491;
    *(uint8_t*)0x7fff001fee95 = t492;
    *(uint8_t*)0x7fff001fee94 = t493;
    *(uint8_t*)0x7fff001fee93 = t494;
    *(uint8_t*)0x7fff001fee92 = t495;
    *(uint8_t*)0x7fff001fee91 = t496;
    *(uint64_t*)0x7fff001fee90 = v6982;

    // 0x140dd7b14: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t497;
    *(uint8_t*)0x7fff001feece = t498;
    *(uint8_t*)0x7fff001feecd = t499;
    *(uint8_t*)0x7fff001feecc = t500;
    *(uint8_t*)0x7fff001feecb = t501;
    *(uint8_t*)0x7fff001feeca = t502;
    *(uint8_t*)0x7fff001feec9 = t503;
    *(uint64_t*)0x7fff001feec8 = v7017;

    // 0x140dd7b3f: mov qword ptr [r12 + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = t504;
    *(uint8_t*)0x7fff001feeee = t505;
    *(uint8_t*)0x7fff001feeed = t506;
    *(uint8_t*)0x7fff001feeec = t507;
    *(uint8_t*)0x7fff001feeeb = t508;
    *(uint8_t*)0x7fff001feeea = t509;
    *(uint8_t*)0x7fff001feee9 = t510;
    *(uint64_t*)0x7fff001feee8 = v7055;

    // 0x140dd7b87: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t511;
    *(uint8_t*)0x7fff001fef2e = t512;
    *(uint8_t*)0x7fff001fef2d = t513;
    *(uint8_t*)0x7fff001fef2c = t514;
    *(uint8_t*)0x7fff001fef2b = t515;
    *(uint8_t*)0x7fff001fef2a = t516;
    *(uint8_t*)0x7fff001fef29 = t517;
    *(uint64_t*)0x7fff001fef28 = v7147;

    // 0x140dd7bc9: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t518;
    *(uint8_t*)0x7fff001fef36 = t519;
    *(uint8_t*)0x7fff001fef35 = t520;
    *(uint8_t*)0x7fff001fef34 = t521;
    *(uint8_t*)0x7fff001fef33 = t522;
    *(uint8_t*)0x7fff001fef32 = t523;
    *(uint8_t*)0x7fff001fef31 = t524;
    *(uint64_t*)0x7fff001fef30 = v7244;

    // 0x140dd7be9: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t525;
    *(uint8_t*)0x7fff001fef66 = t526;
    *(uint8_t*)0x7fff001fef65 = t527;
    *(uint8_t*)0x7fff001fef64 = t528;
    *(uint8_t*)0x7fff001fef63 = t529;
    *(uint8_t*)0x7fff001fef62 = t530;
    *(uint8_t*)0x7fff001fef61 = t531;
    *(uint64_t*)0x7fff001fef60 = v7279;

    // 0x140dd7c1c: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t532;
    *(uint8_t*)0x7fff001fef96 = t533;
    *(uint8_t*)0x7fff001fef95 = t534;
    *(uint8_t*)0x7fff001fef94 = t535;
    *(uint8_t*)0x7fff001fef93 = t536;
    *(uint8_t*)0x7fff001fef92 = t537;
    *(uint8_t*)0x7fff001fef91 = t538;
    *(uint64_t*)0x7fff001fef90 = v7332;

    // 0x140dd7c39: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t539;
    *(uint8_t*)0x7fff001fef9e = t540;
    *(uint8_t*)0x7fff001fef9d = t541;
    *(uint8_t*)0x7fff001fef9c = t542;
    *(uint8_t*)0x7fff001fef9b = t543;
    *(uint8_t*)0x7fff001fef9a = t544;
    *(uint8_t*)0x7fff001fef99 = t545;
    *(uint64_t*)0x7fff001fef98 = v7367;

    // 0x140dd7c92: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t546;
    *(uint8_t*)0x7fff001fefb6 = t547;
    *(uint8_t*)0x7fff001fefb5 = t548;
    *(uint8_t*)0x7fff001fefb4 = t549;
    *(uint8_t*)0x7fff001fefb3 = t550;
    *(uint8_t*)0x7fff001fefb2 = t551;
    *(uint8_t*)0x7fff001fefb1 = t552;
    *(uint64_t*)0x7fff001fefb0 = v7474;

    // 0x140dd7d43: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t553;
    *(uint8_t*)0x7fff001fefde = t554;
    *(uint8_t*)0x7fff001fefdd = t555;
    *(uint8_t*)0x7fff001fefdc = t556;
    *(uint8_t*)0x7fff001fefdb = t557;
    *(uint8_t*)0x7fff001fefda = t558;
    *(uint8_t*)0x7fff001fefd9 = t559;
    *(uint64_t*)0x7fff001fefd8 = v7683;

    // 0x140dd7d5f: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t560;
    *(uint8_t*)0x7fff001fefe6 = t561;
    *(uint8_t*)0x7fff001fefe5 = t562;
    *(uint8_t*)0x7fff001fefe4 = t563;
    *(uint8_t*)0x7fff001fefe3 = t564;
    *(uint8_t*)0x7fff001fefe2 = t565;
    *(uint8_t*)0x7fff001fefe1 = t566;
    *(uint64_t*)0x7fff001fefe0 = v7712;

    // 0x140430fa1: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0xf;
    *(uint64_t*)0x7fff001fee38 = 0x140430fa6;

    // 0x140430fae: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0xf;
    *(uint64_t*)0x7fff001feff8 = 0x140430fb2;

    // 0x1bbe7af43e093ef9: add byte ptr [rax], al
    *(uint8_t*)0x1bbe7af43e093ef9 = t567;
    *(uint8_t*)0x1bbe7af43e093ef9 = t567;

    // 0x1bbe7af43e093efb: add byte ptr [rax], al
    *(uint8_t*)0x1bbe7af43e093ef9 = t568;
    *(uint8_t*)0x1bbe7af43e093ef9 = t568;

    // 0x1bbe7af43e093efd: add byte ptr [rax], al
    *(uint8_t*)0x1bbe7af43e093ef9 = t569;
    *(uint8_t*)0x1bbe7af43e093ef9 = t569;

    // 0x1bbe7af43e093eff: add byte ptr [rax], al
    *(uint8_t*)0x1bbe7af43e093ef9 = t570;
    *(uint8_t*)0x1bbe7af43e093ef9 = t570;

    // 0x1bbe7af43e093f01: add byte ptr [rax], al
    *(uint8_t*)0x1bbe7af43e093ef9 = t571;
    *(uint8_t*)0x1bbe7af43e093ef9 = t571;

    // 0x1bbe7af43e093f03: add byte ptr [rax], al
    *(uint8_t*)0x1bbe7af43e093ef9 = t572;
    *(uint8_t*)0x1bbe7af43e093ef9 = t572;

    // 0x1bbe7af43e093f05: add byte ptr [rax], al
    *(uint8_t*)0x1bbe7af43e093ef9 = t573;
    *(uint8_t*)0x1bbe7af43e093ef9 = t573;

    // 0x1bbe7af43e093f07: add byte ptr [rax], al
    *(uint8_t*)0x1bbe7af43e093ef9 = t574;
    *(uint8_t*)0x1bbe7af43e093ef9 = t574;

    // 0x1bbe7af43e093f09: add byte ptr [rax], al
    *(uint8_t*)0x1bbe7af43e093ef9 = t575;
    *(uint8_t*)0x1bbe7af43e093ef9 = t575;

    // 0x1bbe7af43e093f0b: add byte ptr [rax], al
    *(uint8_t*)0x1bbe7af43e093ef9 = t576;
    *(uint8_t*)0x1bbe7af43e093ef9 = t576;

    // 0x1bbe7af43e093f0d: add byte ptr [rax], al
    *(uint8_t*)0x1bbe7af43e093ef9 = t577;
    *(uint8_t*)0x1bbe7af43e093ef9 = t577;

    // 0x1bbe7af43e093f0f: add byte ptr [rax], al
    *(uint8_t*)0x1bbe7af43e093ef9 = t578;
    *(uint8_t*)0x1bbe7af43e093ef9 = t578;

    // 0x1bbe7af43e093f11: add byte ptr [rax], al
    *(uint8_t*)0x1bbe7af43e093ef9 = t579;
    *(uint8_t*)0x1bbe7af43e093ef9 = t579;

    // 0x1bbe7af43e093f13: add byte ptr [rax], al
    *(uint8_t*)0x1bbe7af43e093ef9 = t580;
    *(uint8_t*)0x1bbe7af43e093ef9 = t580;

    // 0x1bbe7af43e093f15: add byte ptr [rax], al
    *(uint8_t*)0x1bbe7af43e093ef9 = t581;
    *(uint8_t*)0x1bbe7af43e093ef9 = t581;

    // 0x1bbe7af43e093f17: add byte ptr [rax], al
    *(uint8_t*)0x1bbe7af43e093ef9 = t582;
    *(uint8_t*)0x1bbe7af43e093ef9 = t582;

    // 0x1bbe7af43e093f19: add byte ptr [rax], al
    *(uint8_t*)0x1bbe7af43e093ef9 = t583;
    *(uint8_t*)0x1bbe7af43e093ef9 = t583;

    // 0x1bbe7af43e093f1b: add byte ptr [rax], al
    *(uint8_t*)0x1bbe7af43e093ef9 = t584;
    *(uint8_t*)0x1bbe7af43e093ef9 = t584;

    // 0x1bbe7af43e093f1d: add byte ptr [rax], al
    *(uint8_t*)0x1bbe7af43e093ef9 = t585;
    *(uint8_t*)0x1bbe7af43e093ef9 = t585;

    // 0x1bbe7af43e093f1f: add byte ptr [rax], al
    *(uint8_t*)0x1bbe7af43e093ef9 = t586;
    *(uint8_t*)0x1bbe7af43e093ef9 = t586;

    // 0x1bbe7af43e093f21: add byte ptr [rax], al
    *(uint8_t*)0x1bbe7af43e093ef9 = t587;
    *(uint8_t*)0x1bbe7af43e093ef9 = t587;

    // 0x1bbe7af43e093f23: add byte ptr [rax], al
    *(uint8_t*)0x1bbe7af43e093ef9 = t588;
    *(uint8_t*)0x1bbe7af43e093ef9 = t588;

    // 0x1bbe7af43e093f25: add byte ptr [rax], al
    *(uint8_t*)0x1bbe7af43e093ef9 = t589;
    *(uint8_t*)0x1bbe7af43e093ef9 = t589;

    // 0x1bbe7af43e093f27: add byte ptr [rax], al
    *(uint8_t*)0x1bbe7af43e093ef9 = t590;
    *(uint8_t*)0x1bbe7af43e093ef9 = t590;

    // 0x1bbe7af43e093f29: add byte ptr [rax], al
    *(uint8_t*)0x1bbe7af43e093ef9 = t591;
    *(uint8_t*)0x1bbe7af43e093ef9 = t591;

    // 0x1bbe7af43e093f2b: add byte ptr [rax], al
    *(uint8_t*)0x1bbe7af43e093ef9 = t592;
    *(uint8_t*)0x1bbe7af43e093ef9 = t592;

    // 0x1bbe7af43e093f2d: add byte ptr [rax], al
    *(uint8_t*)0x1bbe7af43e093ef9 = t593;
    *(uint8_t*)0x1bbe7af43e093ef9 = t593;

    // 0x1bbe7af43e093f2f: add byte ptr [rax], al
    *(uint8_t*)0x1bbe7af43e093ef9 = t594;
    *(uint8_t*)0x1bbe7af43e093ef9 = t594;

    // 0x1bbe7af43e093f31: add byte ptr [rax], al
    *(uint8_t*)0x1bbe7af43e093ef9 = t595;
    *(uint8_t*)0x1bbe7af43e093ef9 = t595;

    // 0x1bbe7af43e093f33: add byte ptr [rax], al
    *(uint8_t*)0x1bbe7af43e093ef9 = t596;
    *(uint8_t*)0x1bbe7af43e093ef9 = t596;

    // 0x1bbe7af43e093f35: add byte ptr [rax], al
    *(uint8_t*)0x1bbe7af43e093ef9 = t597;
    *(uint8_t*)0x1bbe7af43e093ef9 = t597;

    // 0x1bbe7af43e093f37: add byte ptr [rax], al
    *(uint8_t*)0x1bbe7af43e093ef9 = t598;
    *(uint8_t*)0x1bbe7af43e093ef9 = t598;

    // 0x1bbe7af43e093f39: add byte ptr [rax], al
    *(uint8_t*)0x1bbe7af43e093ef9 = t599;
    *(uint8_t*)0x1bbe7af43e093ef9 = t599;

    // 0x1bbe7af43e093f3b: add byte ptr [rax], al
    *(uint8_t*)0x1bbe7af43e093ef9 = t600;
    *(uint8_t*)0x1bbe7af43e093ef9 = t600;

    // 0x1bbe7af43e093f3d: add byte ptr [rax], al
    *(uint8_t*)0x1bbe7af43e093ef9 = t601;
    *(uint8_t*)0x1bbe7af43e093ef9 = t601;

    // 0x1bbe7af43e093f3f: add byte ptr [rax], al
    *(uint8_t*)0x1bbe7af43e093ef9 = t602;
    *(uint8_t*)0x1bbe7af43e093ef9 = t602;

    // 0x1bbe7af43e093f41: add byte ptr [rax], al
    *(uint8_t*)0x1bbe7af43e093ef9 = t603;
    *(uint8_t*)0x1bbe7af43e093ef9 = t603;

    // 0x1bbe7af43e093f43: add byte ptr [rax], al
    *(uint8_t*)0x1bbe7af43e093ef9 = t604;
    *(uint8_t*)0x1bbe7af43e093ef9 = t604;

    // 0x1bbe7af43e093f45: add byte ptr [rax], al
    *(uint8_t*)0x1bbe7af43e093ef9 = t605;
    *(uint8_t*)0x1bbe7af43e093ef9 = t605;

    // 0x1bbe7af43e093f47: add byte ptr [rax], al
    *(uint8_t*)0x1bbe7af43e093ef9 = t606;
    *(uint8_t*)0x1bbe7af43e093ef9 = t606;

    // 0x1bbe7af43e093f49: add byte ptr [rax], al
    *(uint8_t*)0x1bbe7af43e093ef9 = t607;
    *(uint8_t*)0x1bbe7af43e093ef9 = t607;

    // 0x1bbe7af43e093f4b: add byte ptr [rax], al
    *(uint8_t*)0x1bbe7af43e093ef9 = t608;
    *(uint8_t*)0x1bbe7af43e093ef9 = t608;

    // 0x1bbe7af43e093f4d: add byte ptr [rax], al
    *(uint8_t*)0x1bbe7af43e093ef9 = t609;
    *(uint8_t*)0x1bbe7af43e093ef9 = t609;
```
