# Devirtualized pseudocode — chain bdll_1803ef799

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ef799` |
| seed | `0x79e19cab80999837` |
| insns_emulated | `4000` |
| expected_insns | `1679` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb0298e54db6817f3` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1630 |
| raw mem_writes | 6007 |
| stmts after lifting | 3341 |
| constant-only writes before fold | 1580 |
| constant-only writes after fold  | 1580 |
| byte-stores coalesced | 164 |
| stmts killed by DCE | 1099 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.99 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x1076e07c237d7c81
   rdx = 0x4
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef48
   rip = 0xb0298e54db6817f5
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2247), 0x0)
    t2 = concat(extract<63:8>(v2247), 0x1)
    t3 = zext<?>(v3013)
    t4 = zext<?>(v3016)
    t5 = zext<?>(v3024)
    t6 = zext<?>(v3027)
    t7 = (v3035 >> 0x1d)
    t8 = zext<?>(v3057)
    t9 = zext<?>(v3060)
   t10 = zext<?>(v3076)
   t11 = (v3077 << 0x1d)
   t12 = (v3028 | v3087)
   t13 = zext<?>(v3101)
   t14 = (v3109 >> 0x3a)
   t15 = concat(extract<63:8>(v3111), (extract<7:0>(v3111) + zext<?>(v3120)))
   t16 = zext<?>(v3273)
   t17 = (v3274 << 0x3a)
   t18 = (v3094 & v3283)
   t19 = (v3285 | v3276)
   t20 = (v3326 - v3292)
   t21 = (v3667 ^ v3663)
   t22 = (v3669 * v3663)
   t23 = (v3680 >> 0x3c)
   t24 = (v3689 >> 0x20)
   t25 = (v3691 >> (zext<64>(extract<7:0>(v3682)) & 0x3f))
   t26 = (v3707 ^ v3705)
   t27 = (v3711 * v3705)
   t28 = (v3722 >> 0x3c)
   t29 = (v3731 >> 0x20)
   t30 = (v3733 >> (zext<64>(extract<7:0>(v3724)) & 0x3f))
   t31 = (v3698 ^ v3676)
   t32 = (v3747 * v3663)
   t33 = (v3740 ^ v3718)
   t34 = (v3758 * v3705)
   t35 = (v3765 ^ v3754)
   t36 = (v3776 + v3769)
   t37 = (v3788 ^ v3786)
   t38 = (v3790 * v3786)
   t39 = (v3801 >> 0x3c)
   t40 = (v3810 >> 0x20)
   t41 = (v3812 >> (zext<64>(extract<7:0>(v3803)) & 0x3f))
   t42 = (v3819 ^ v3797)
   t43 = (v3826 * v3786)
   t44 = (v3833 ^ v3754)
   t45 = (v3844 ^ v3837)
   t46 = (v3855 ^ v3853)
   t47 = (v3857 * v3853)
   t48 = (v3868 >> 0x3c)
   t49 = (v3877 >> 0x20)
   t50 = (v3879 >> (zext<64>(extract<7:0>(v3870)) & 0x3f))
   t51 = (v3886 ^ v3864)
   t52 = (v3893 * v3853)
   t53 = (v3900 ^ v3754)
   t54 = (v3911 ^ v3904)
   t55 = (v3913 | v3846)
   t56 = concat(0x0, ((v3932 == 1) ? 0x1 : 0x0))
   t57 = (v3938 ^ v3936)
   t58 = (v3940 * v3936)
   t59 = (v3951 >> 0x3c)
   t60 = (v3960 >> 0x20)
   t61 = (v3962 >> (zext<64>(extract<7:0>(v3953)) & 0x3f))
   t62 = (v3969 ^ v3947)
   t63 = (v3976 * v3936)
   t64 = (v3983 ^ v3754)
   t65 = concat(0x0, ((v4009 == 1) ? 0x1 : 0x0))
   t66 = zext<?>(v4015)
   t67 = (v4016 * v3778)
   t68 = (v4238 - v4023)
   t69 = (v4240 + 0x1d661)
   t70 = (v4489 + v4023)
   t71 = (v4023 + v4256)
   t72 = (v4518 - v4510)
   t73 = (v4528 + v4520)
   t74 = (v4542 ^ v4538)
   t75 = (v4544 * v4538)
   t76 = (v4555 >> 0x3c)
   t77 = (v4564 >> 0x20)
   t78 = (v4566 >> (zext<64>(extract<7:0>(v4557)) & 0x3f))
   t79 = (v4573 ^ v4551)
   t80 = (v4589 ^ v4587)
   t81 = (v4591 * v4587)
   t82 = (v4602 >> 0x3c)
   t83 = (v4611 >> 0x20)
   t84 = (v4613 >> (zext<64>(extract<7:0>(v4604)) & 0x3f))
   t85 = (v4580 * v4538)
   t86 = (v4620 ^ v4598)
   t87 = (v4631 * v4587)
   t88 = (v4638 ^ v4627)
   t89 = (v4651 ^ v4649)
   t90 = (v4653 * v4649)
   t91 = (v4664 >> 0x3c)
   t92 = (v4673 >> 0x20)
   t93 = (v4675 >> (zext<64>(extract<7:0>(v4666)) & 0x3f))
   t94 = (v4689 ^ v4642)
   t95 = (v4682 ^ v4660)
   t96 = (v4698 * v4649)
   t97 = (v4705 ^ v4627)
   t98 = (v4716 ^ v4709)
   t99 = (v4718 | v4691)
  t100 = (v4734 ^ v4732)
  t101 = (v4736 * v4732)
  t102 = (v4747 >> 0x3c)
  t103 = (v4756 >> 0x20)
  t104 = (v4758 >> (zext<64>(extract<7:0>(v4749)) & 0x3f))
  t105 = (v4765 ^ v4743)
  t106 = (v4772 * v4732)
  t107 = (v4779 ^ v4627)
  t108 = (v4790 ^ v4783)
  t109 = (v4848 - v4840)
  t110 = (v4792 | v4725)
  t111 = concat(0x0, ((v4889 == 1) ? 0x1 : 0x0))
  t112 = zext<?>(v4893)
  t113 = (v4914 ^ v4912)
  t114 = (v4916 * v4912)
  t115 = (v4927 >> 0x3c)
  t116 = (v4936 >> 0x20)
  t117 = (v4938 >> (zext<64>(extract<7:0>(v4929)) & 0x3f))
  t118 = (v4945 ^ v4923)
  t119 = (v4952 * v4912)
  t120 = (v4959 ^ v4627)
  t121 = (v4970 - v4858)
  t122 = (v4983 - v4873)
  t123 = (v5012 + v5004)
  t124 = (v5014 * v4894)
  t125 = (v5044 ^ v5040)
  t126 = (v5046 * v5040)
  t127 = (v5057 >> 0x3c)
  t128 = (v5066 >> 0x20)
  t129 = (v5068 >> (zext<64>(extract<7:0>(v5059)) & 0x3f))
  t130 = (v4991 + v5022)
  t131 = (v5082 + v4858)
  t132 = (v5103 - v5095)
  t133 = (v5075 ^ v5053)
  t134 = (v5113 * v5040)
  t135 = (v5126 ^ v5124)
  t136 = (v5130 * v5124)
  t137 = (v5141 >> 0x3c)
  t138 = (v5150 >> 0x20)
  t139 = (v5152 >> (zext<64>(extract<7:0>(v5143)) & 0x3f))
  t140 = (v5159 ^ v5137)
  t141 = (v5166 * v5124)
  t142 = (v5173 ^ v5120)
  t143 = (v5184 ^ v5177)
  t144 = (v5195 ^ v5193)
  t145 = (v5197 * v5193)
  t146 = (v5208 >> 0x3c)
  t147 = (v5217 >> 0x20)
  t148 = (v5219 >> (zext<64>(extract<7:0>(v5210)) & 0x3f))
  t149 = (v5226 ^ v5204)
  t150 = (v5233 * v5193)
  t151 = (v5240 ^ v5120)
  t152 = (v5251 ^ v5244)
  t153 = (v5253 | v5186)
  t154 = concat(0xdf7203174f1009, ((v5291 == 1) ? 0x1 : 0x0))
  t155 = (v5297 ^ v5295)
  t156 = (v5301 * v5295)
  t157 = (v5312 >> 0x3c)
  t158 = (v5321 >> 0x20)
  t159 = (v5323 >> (zext<64>(extract<7:0>(v5314)) & 0x3f))
  t160 = (v5330 ^ v5308)
  t161 = (v5354 * v5295)
  t162 = (v5361 ^ v5120)
  t163 = concat(0x0, ((v5394 == 1) ? 0x1 : 0x0))
  t164 = (v5299 ^ v5407)
  t165 = (v5409 * v5407)
  t166 = (v5420 >> 0x3c)
  t167 = (v5429 >> 0x20)
  t168 = (v5431 >> (zext<64>(extract<7:0>(v5422)) & 0x3f))
  t169 = (v5438 ^ v5416)
  t170 = (v5445 * v5407)
  t171 = (v5452 ^ v5120)
  t172 = (v5456 - v4858)
  t173 = (v5463 - v4873)
  t174 = (v5471 - v5022)
  t175 = (v5495 + v5487)
  t176 = (v4256 + v4491)
  t177 = (v5513 + v5082)
  t178 = (v5537 + v5529)
  t179 = (v5566 - v5568)
  t180 = (v5580 | v5582)
  t181 = concat(extract<63:8>(v5120), 0x40)
  t182 = concat(extract<63:8>(v5487), 0x1)
  t183 = (v5654 * v5647)
  t184 = (v5656 + v5568)
  t185 = (v5696 * v5647)
  t186 = (v5731 * v5647)
  t187 = (v5764 - v5762)
  t188 = (v5799 - v5797)
  t189 = (v5818 * v5801)
  t190 = (v5825 + v5797)
  t191 = (v5980 + v4963)
  t192 = (v5998 - v6006)
  t193 = (v6020 + v6018)
  t194 = (v6022 * v5582)
  t195 = (v6048 + v6056)
  t196 = (v6083 + v4491)
  t197 = (v6159 * v5582)
  t198 = (v6147 - v6167)
  t199 = (v6181 + v6179)
  t200 = (v6203 + v6167)
  t201 = (v6227 + v6219)
  t202 = (v6229 + v5551)
  t203 = (v6295 ^ v6293)
  t204 = concat(0x0, (((~(v6315) & ~(v6319)) == 1) ? 0x1 : 0x0))
  t205 = (v6349 ^ v6293)
  t206 = (v6351 - v6297)
  t207 = (v6366 + v6358)
  t208 = (v6368 * v6323)
  t209 = concat(0x0, (((~(v6391) & ~(v6395)) == 1) ? 0x1 : 0x0))
  t210 = (v6435 - v6297)
  t211 = (v6437 - v6376)
  t212 = (v6453 + v6445)
  t213 = (v6297 + v6412)
  t214 = (v6476 + v6376)
  t215 = (v6455 * v6399)
  t216 = (v6497 + v6518)
  t217 = (v6530 ^ 0x600000000400)
  t218 = (v6860 ^ v6293)
  t219 = (v6892 - v6875)
  t220 = (v7008 ^ v6862)
  t221 = (v6894 + v6884)
  t222 = (v6884 - v7010)
  t223 = (v7049 + v7041)
  t224 = zext<?>(v7491)
  t225 = concat(extract<63:8>(v7492), (extract<7:0>(v7489) ^ 0x1))
  t226 = zext<?>(v7501)
  t227 = concat(extract<63:8>(v7502), ((extract<7:0>(v7489) ^ 0x1) ^ 0x1))
  t228 = concat(extract<63:8>(v7502), 0x0)
  t229 = (v6875 + v7518)
  t230 = (v7528 - v7520)
  t231 = (v7538 + v7530)
  t232 = concat(extract<63:8>(v7502), 0x1)
  t233 = (v7540 + v7568)
  t234 = (v6894 + v6416)
  t235 = (v7580 - v7518)
  t236 = (v7572 * v6321)
  t237 = (v7588 - v7596)
  t238 = (v7520 + v7608)
  t239 = (v7610 + v7596)
  t240 = (v7600 * v6397)
  t241 = (v7618 + v7626)
  t242 = concat(extract<63:8>(v7492), ((extract<7:0>(v7489) ^ 0x1) ^ 0x1))
  t243 = concat(extract<63:8>(v7492), 0x0)
  t244 = concat(extract<63:8>(v7492), 0x1)
  t245 = (v8335 & v8337)
  t246 = (0x8 + v8333)
  t247 = (v8346 & v8337)
  t248 = (v8355 >> 0x23)
  t249 = zext<?>(v8372)
  t250 = (v8373 << 0x23)
  t251 = (v8348 - v8381)
  t252 = (v8396 + v8389)
  t253 = (v8404 * v8412)
  t254 = zext<?>(v8418)
  t255 = zext<?>(v8421)
  t256 = (v8429 >> 0x1d)
  t257 = concat(0x0, ((v8449 == 1) ? 0x1 : 0x0))
  t258 = zext<?>(v8457)
  t259 = (v8466 << 0x1d)
  t260 = (v8422 | v8468)
  t261 = (v8482 >> 0x3a)
  t262 = concat(0xbd60b1b1b7bca8, ((v8496 == 1) ? 0x1 : 0x0))
  t263 = concat(0x0, (((v8449 == 1) ? 0x1 : 0x0) & ((v8496 == 1) ? 0x1 : 0x0)))
  t264 = concat(0x0, ((((v8449 == 1) ? 0x1 : 0x0) & ((v8496 == 1) ? 0x1 : 0x0)) + extract<7:0>(v8484)))
  t265 = (v8515 & v8475)
  t266 = zext<?>(v8525)
  t267 = (v8526 << 0x3a)
  t268 = (v8517 - v8381)
  t269 = (v8535 + v8528)
  t270 = (v8543 - v8414)
  t271 = (v8414 + v8381)
  t272 = (v8551 * v8567)
  t273 = (v8598 ^ v8600)
  t274 = (v8602 + v8590)
  t275 = (v8617 + v8609)
  t276 = (v8627 ^ v8600)
  t277 = (v8629 + v8590)
  t278 = (v8619 * v8412)
  t279 = (v8588 + v8644)
  t280 = (v8636 - v8644)
  t281 = (v8675 + v8667)
  t282 = (v8685 ^ v8600)
  t283 = (v8734 + v8687)
  t284 = (v8677 * v8567)
  t285 = (v8990 * v8567)
  t286 = zext<?>(v9036)
  t287 = concat(0x0, (0x1 & (((~(v6315) & ~(v6319)) == 1) ? 0x1 : 0x0)))
  t288 = zext<?>(v9067)
  t289 = (v9068 | v9037)
  t290 = (v9026 * v9081)
  t291 = concat(extract<63:8>(v8973), 0x0)
  t292 = (v9020 + v9099)
  t293 = (v9262 - v9269)
  t294 = (v9279 + v9271)
  t295 = (v9333 - v9269)
  t296 = zext<?>(v9498)
  t297 = concat(extract<63:8>(v9499), ((((~(v6391) & ~(v6395)) == 1) ? 0x1 : 0x0) & v6872))
  t298 = zext<?>(v9509)
  t299 = (v9343 * v9510)
  t300 = concat(extract<63:8>(v9499), 0x0)
  t301 = (v9680 - v9269)
  t302 = (v9695 - v9523)
  t303 = (v9711 + v9703)
  t304 = (v9020 + v6280)
  t305 = (v9721 + v9099)
  t306 = (v9737 + v9523)
  t307 = (v9753 + v9745)
  t308 = (v10336 - v10330)
  t309 = (v10344 * v10352)
  t310 = (v10326 - v10330)
  t311 = (v10358 - v10354)
  t312 = (v10376 - v10330)
  t313 = (v10414 - v10354)
  t314 = (v10400 + v10354)
  t315 = (v10422 * v10446)
  t316 = (v10438 + v10453)
  t317 = (v10493 - v10491)
  t318 = (v10491 + v10507)
  t319 = (v10519 - v10511)
  t320 = (v10521 * v10352)
  t321 = (v10507 + v10529)
  t322 = (v10495 - v10533)
  t323 = -(v10511)
  t324 = (v10565 - v10529)
  t325 = (v10529 + v10511)
  t326 = (v10573 * v10446)
  t327 = (v10589 + v10597)
  t328 = -(v10733)
  t329 = (v10747 * v9037)
  t330 = (v10769 + v10761)
  t331 = (v10771 - v10733)
  t332 = (v10781 - v10755)
  t333 = (v10797 + v10789)
  t334 = (v10799 * v9068)
  t335 = (v10811 ^ v10813)
  t336 = (v10815 + v10779)
  t337 = (v10822 - v10733)
  t338 = (v10733 + v10755)
  t339 = (v10830 - v10755)
  t340 = (v10848 - v10838)
  t341 = (v10850 - v10807)
  t342 = (v10840 - v10807)
  t343 = (v10888 + v10878)
  t344 = (v10898 + v10807)
  t345 = (v10890 * v10446)
  t346 = concat(extract<63:8>(v10926), (extract<7:0>(v10926) ^ 0x9f))
  t347 = concat(extract<63:8>(v10926), ((extract<7:0>(v10926) ^ 0x9f) + 0xa1))
  t348 = (v10914 + v10922)
  t349 = (v11042 - v11036)
  t350 = (v11050 * v11058)
  t351 = (v11014 - v11036)
  t352 = (v11064 - v11060)
  t353 = (v11082 - v11036)
  t354 = (v11120 - v11060)
  t355 = (v11106 + v11060)
  t356 = (v11128 * v11152)
  t357 = (v11144 + v11154)
  t358 = (v11179 - v11177)
  t359 = (v11181 * v11152)
  t360 = (v11189 + v11177)
  t361 = (v11279 + v6280)
  t362 = (v11281 + v8808)
  t363 = (v11318 * v11058)
  t364 = (v11032 - v11326)
  t365 = (v11338 + v11330)
  t366 = (v11360 + v11352)
  t367 = (v11362 * v9510)
  t368 = (v11352 - v11370)
  t369 = (v11382 + v11374)
  t370 = (v11326 + v11308)
  t371 = (v11404 + v11370)
  t372 = (v11420 + v9780)
  t373 = (v11436 + v11428)
  t374 = (v11666 * v11664)
  t375 = (v11672 >> 0x20)
  t376 = (v11681 >> 0x3c)
  t377 = (v11674 >> (zext<64>(extract<7:0>(v11683)) & 0x3f))
  t378 = (v11668 ^ v11690)
  t379 = (v11728 * v11664)
  t380 = (v11735 ^ v11502)
  t381 = (v11790 * v11739)
  t382 = (v11796 ^ v11792)
  t383 = zext<?>(v11818)
  t384 = (v11828 * v11739)
  t385 = (v11834 ^ v11830)
  t386 = (((v11862 | v11866) == 1) ? v11780 : v11852)
  t387 = (((~(v11883) & ~(v11887)) == 1) ? v11836 : v11879)
  t388 = (v11891 * v11739)
  t389 = (v11897 ^ v11502)
  t390 = (v11910 ^ v11893)
  t391 = (v11924 * v11739)
  t392 = (v11930 - v11926)
  t393 = extract<63:56>(v2059)
  t394 = extract<55:48>(v2059)
  t395 = extract<47:40>(v2059)
  t396 = extract<39:32>(v2059)
  t397 = extract<31:24>(v2059)
  t398 = extract<23:16>(v2059)
  t399 = extract<15:8>(v2059)
  t400 = extract<63:56>(v2050)
  t401 = extract<55:48>(v2050)
  t402 = extract<47:40>(v2050)
  t403 = extract<39:32>(v2050)
  t404 = extract<31:24>(v2050)
  t405 = extract<23:16>(v2050)
  t406 = extract<15:8>(v2050)
  t407 = extract<63:56>(v2056)
  t408 = extract<55:48>(v2056)
  t409 = extract<47:40>(v2056)
  t410 = extract<39:32>(v2056)
  t411 = extract<31:24>(v2056)
  t412 = extract<23:16>(v2056)
  t413 = extract<15:8>(v2056)
  t414 = extract<63:56>(v2048)
  t415 = extract<55:48>(v2048)
  t416 = extract<47:40>(v2048)
  t417 = extract<39:32>(v2048)
  t418 = extract<31:24>(v2048)
  t419 = extract<23:16>(v2048)
  t420 = extract<15:8>(v2048)
  t421 = extract<63:56>(v2049)
  t422 = extract<55:48>(v2049)
  t423 = extract<47:40>(v2049)
  t424 = extract<39:32>(v2049)
  t425 = extract<31:24>(v2049)
  t426 = extract<23:16>(v2049)
  t427 = extract<15:8>(v2049)
  t428 = extract<63:56>(v2055)
  t429 = extract<55:48>(v2055)
  t430 = extract<47:40>(v2055)
  t431 = extract<39:32>(v2055)
  t432 = extract<31:24>(v2055)
  t433 = extract<23:16>(v2055)
  t434 = extract<15:8>(v2055)
  t435 = extract<63:56>(v2054)
  t436 = extract<55:48>(v2054)
  t437 = extract<47:40>(v2054)
  t438 = extract<39:32>(v2054)
  t439 = extract<31:24>(v2054)
  t440 = extract<23:16>(v2054)
  t441 = extract<15:8>(v2054)
  t442 = extract<63:56>(v2051)
  t443 = extract<55:48>(v2051)
  t444 = extract<47:40>(v2051)
  t445 = extract<39:32>(v2051)
  t446 = extract<31:24>(v2051)
  t447 = extract<23:16>(v2051)
  t448 = extract<15:8>(v2051)
  t449 = extract<63:56>(v2247)
  t450 = extract<55:48>(v2247)
  t451 = extract<47:40>(v2247)
  t452 = extract<39:32>(v2247)
  t453 = extract<31:24>(v2247)
  t454 = extract<23:16>(v2247)
  t455 = extract<15:8>(v2247)
  t456 = extract<63:56>(v2058)
  t457 = extract<55:48>(v2058)
  t458 = extract<47:40>(v2058)
  t459 = extract<39:32>(v2058)
  t460 = extract<31:24>(v2058)
  t461 = extract<23:16>(v2058)
  t462 = extract<15:8>(v2058)
  t463 = extract<63:56>(v2053)
  t464 = extract<55:48>(v2053)
  t465 = extract<47:40>(v2053)
  t466 = extract<39:32>(v2053)
  t467 = extract<31:24>(v2053)
  t468 = extract<23:16>(v2053)
  t469 = extract<15:8>(v2053)
  t470 = extract<63:56>(v2057)
  t471 = extract<55:48>(v2057)
  t472 = extract<47:40>(v2057)
  t473 = extract<39:32>(v2057)
  t474 = extract<31:24>(v2057)
  t475 = extract<23:16>(v2057)
  t476 = extract<15:8>(v2057)
  t477 = extract<31:0>(v2989)
  t478 = (v3013 & 0x1fffffff)
  t479 = extract<31:0>((0x8 + v2989))
  t480 = (v3024 & 0x1fffffff)
  t481 = extract<63:56>(v2989)
  t482 = extract<55:48>(v2989)
  t483 = extract<47:40>(v2989)
  t484 = extract<39:32>(v2989)
  t485 = extract<31:24>(v2989)
  t486 = extract<23:16>(v2989)
  t487 = extract<15:8>(v2989)
  t488 = extract<31:0>(v3050)
  t489 = (v3057 & 0x1fffffff)
  t490 = (v3027 - v3016)
  t491 = (extract<31:0>(v3050) + zext<?>(v3070))
  t492 = (v3076 & 0x1fffffff)
  t493 = (v3101 - v3060)
  t494 = extract<63:56>(v3139)
  t495 = extract<55:48>(v3139)
  t496 = extract<47:40>(v3139)
  t497 = extract<39:32>(v3139)
  t498 = extract<31:24>(v3139)
  t499 = extract<23:16>(v3139)
  t500 = extract<15:8>(v3139)
  t501 = extract<63:56>(v3165)
  t502 = extract<55:48>(v3165)
  t503 = extract<47:40>(v3165)
  t504 = extract<39:32>(v3165)
  t505 = extract<31:24>(v3165)
  t506 = extract<23:16>(v3165)
  t507 = extract<15:8>(v3165)
  t508 = extract<63:56>(v3178)
  t509 = extract<55:48>(v3178)
  t510 = extract<47:40>(v3178)
  t511 = extract<39:32>(v3178)
  t512 = extract<31:24>(v3178)
  t513 = extract<23:16>(v3178)
  t514 = extract<15:8>(v3178)
  t515 = extract<63:56>(v3191)
  t516 = extract<55:48>(v3191)
  t517 = extract<47:40>(v3191)
  t518 = extract<39:32>(v3191)
  t519 = extract<31:24>(v3191)
  t520 = extract<23:16>(v3191)
  t521 = extract<15:8>(v3191)
  t522 = extract<63:56>(v3204)
  t523 = extract<55:48>(v3204)
  t524 = extract<47:40>(v3204)
  t525 = extract<39:32>(v3204)
  t526 = extract<31:24>(v3204)
  t527 = extract<23:16>(v3204)
  t528 = extract<15:8>(v3204)
  t529 = extract<63:56>(v3217)
  t530 = extract<55:48>(v3217)
  t531 = extract<47:40>(v3217)
  t532 = extract<39:32>(v3217)
  t533 = extract<31:24>(v3217)
  t534 = extract<23:16>(v3217)
  t535 = extract<15:8>(v3217)
  t536 = (extract<7:0>(v3111) + zext<?>(v3120))
  t537 = zext<?>(v3272)
  t538 = (v3987 - v3994)
  t539 = (extract<31:0>(v4013) & extract<31:0>(v3934))
  t540 = extract<63:56>(v4491)
  t541 = extract<55:48>(v4491)
  t542 = extract<47:40>(v4491)
  t543 = extract<39:32>(v4491)
  t544 = extract<31:24>(v4491)
  t545 = extract<23:16>(v4491)
  t546 = extract<15:8>(v4491)
  t547 = (0x1 & extract<31:0>(v4891))
  t548 = extract<63:56>(v4894)
  t549 = extract<55:48>(v4894)
  t550 = extract<47:40>(v4894)
  t551 = extract<39:32>(v4894)
  t552 = extract<31:24>(v4893)
  t553 = extract<23:16>(v4893)
  t554 = extract<15:8>(v4893)
  t555 = extract<63:56>(v4858)
  t556 = extract<55:48>(v4858)
  t557 = extract<47:40>(v4858)
  t558 = extract<39:32>(v4858)
  t559 = extract<31:24>(v4858)
  t560 = extract<23:16>(v4858)
  t561 = extract<15:8>(v4858)
  t562 = extract<63:56>(v4873)
  t563 = extract<55:48>(v4873)
  t564 = extract<47:40>(v4873)
  t565 = extract<39:32>(v4873)
  t566 = extract<31:24>(v4873)
  t567 = extract<23:16>(v4873)
  t568 = extract<15:8>(v4873)
  t569 = extract<63:56>(v5082)
  t570 = extract<55:48>(v5082)
  t571 = extract<47:40>(v5082)
  t572 = extract<39:32>(v5082)
  t573 = extract<31:24>(v5082)
  t574 = extract<23:16>(v5082)
  t575 = extract<15:8>(v5082)
  t576 = (v5372 - v5379)
  t577 = extract<63:56>(v5551)
  t578 = extract<55:48>(v5551)
  t579 = extract<47:40>(v5551)
  t580 = extract<39:32>(v5551)
  t581 = extract<31:24>(v5551)
  t582 = extract<23:16>(v5551)
  t583 = extract<15:8>(v5551)
  t584 = extract<63:56>(v5660)
  t585 = extract<55:48>(v5660)
  t586 = extract<47:40>(v5660)
  t587 = extract<39:32>(v5660)
  t588 = extract<31:24>(v5660)
  t589 = extract<23:16>(v5660)
  t590 = extract<15:8>(v5660)
  t591 = extract<63:56>(v5708)
  t592 = extract<55:48>(v5708)
  t593 = extract<47:40>(v5708)
  t594 = extract<39:32>(v5708)
  t595 = extract<31:24>(v5708)
  t596 = extract<23:16>(v5708)
  t597 = extract<15:8>(v5708)
  t598 = extract<63:56>(v5743)
  t599 = extract<55:48>(v5743)
  t600 = extract<47:40>(v5743)
  t601 = extract<39:32>(v5743)
  t602 = extract<31:24>(v5743)
  t603 = extract<23:16>(v5743)
  t604 = extract<15:8>(v5743)
  t605 = extract<63:56>(v5778)
  t606 = extract<55:48>(v5778)
  t607 = extract<47:40>(v5778)
  t608 = extract<39:32>(v5778)
  t609 = extract<31:24>(v5778)
  t610 = extract<23:16>(v5778)
  t611 = extract<15:8>(v5778)
  t612 = extract<63:56>(v5829)
  t613 = extract<55:48>(v5829)
  t614 = extract<47:40>(v5829)
  t615 = extract<39:32>(v5829)
  t616 = extract<31:24>(v5829)
  t617 = extract<23:16>(v5829)
  t618 = extract<15:8>(v5829)
  t619 = extract<63:56>(v6060)
  t620 = extract<55:48>(v6060)
  t621 = extract<47:40>(v6060)
  t622 = extract<39:32>(v6060)
  t623 = extract<31:24>(v6060)
  t624 = extract<23:16>(v6060)
  t625 = extract<15:8>(v6060)
  t626 = extract<63:56>(v6091)
  t627 = extract<55:48>(v6091)
  t628 = extract<47:40>(v6091)
  t629 = extract<39:32>(v6091)
  t630 = extract<31:24>(v6091)
  t631 = extract<23:16>(v6091)
  t632 = extract<15:8>(v6091)
  t633 = extract<63:56>(v6253)
  t634 = extract<55:48>(v6253)
  t635 = extract<47:40>(v6253)
  t636 = extract<39:32>(v6253)
  t637 = extract<31:24>(v6253)
  t638 = extract<23:16>(v6253)
  t639 = extract<15:8>(v6253)
  t640 = extract<63:56>(v6280)
  t641 = extract<55:48>(v6280)
  t642 = extract<47:40>(v6280)
  t643 = extract<39:32>(v6280)
  t644 = extract<31:24>(v6280)
  t645 = extract<23:16>(v6280)
  t646 = extract<15:8>(v6280)
  t647 = (v6293 - v6304)
  t648 = extract<63:56>(v6336)
  t649 = extract<55:48>(v6336)
  t650 = extract<47:40>(v6336)
  t651 = extract<39:32>(v6336)
  t652 = extract<31:24>(v6336)
  t653 = extract<23:16>(v6336)
  t654 = extract<15:8>(v6336)
  t655 = (v6293 - v6380)
  t656 = extract<63:56>(v6463)
  t657 = extract<55:48>(v6463)
  t658 = extract<47:40>(v6463)
  t659 = extract<39:32>(v6463)
  t660 = extract<31:24>(v6463)
  t661 = extract<23:16>(v6463)
  t662 = extract<15:8>(v6463)
  t663 = extract<63:56>(v6532)
  t664 = extract<55:48>(v6532)
  t665 = extract<47:40>(v6532)
  t666 = extract<39:32>(v6532)
  t667 = extract<31:24>(v6532)
  t668 = extract<23:16>(v6532)
  t669 = extract<15:8>(v6532)
  t670 = extract<63:56>(v6550)
  t671 = extract<55:48>(v6550)
  t672 = extract<47:40>(v6550)
  t673 = extract<39:32>(v6550)
  t674 = extract<31:24>(v6550)
  t675 = extract<23:16>(v6550)
  t676 = extract<15:8>(v6550)
  t677 = extract<63:56>(v6563)
  t678 = extract<55:48>(v6563)
  t679 = extract<47:40>(v6563)
  t680 = extract<39:32>(v6563)
  t681 = extract<31:24>(v6563)
  t682 = extract<23:16>(v6563)
  t683 = extract<15:8>(v6563)
  t684 = extract<63:56>(v6576)
  t685 = extract<55:48>(v6576)
  t686 = extract<47:40>(v6576)
  t687 = extract<39:32>(v6576)
  t688 = extract<31:24>(v6576)
  t689 = extract<23:16>(v6576)
  t690 = extract<15:8>(v6576)
  t691 = extract<63:56>(v6589)
  t692 = extract<55:48>(v6589)
  t693 = extract<47:40>(v6589)
  t694 = extract<39:32>(v6589)
  t695 = extract<31:24>(v6589)
  t696 = extract<23:16>(v6589)
  t697 = extract<15:8>(v6589)
  t698 = extract<63:56>(v6602)
  t699 = extract<55:48>(v6602)
  t700 = extract<47:40>(v6602)
  t701 = extract<39:32>(v6602)
  t702 = extract<31:24>(v6602)
  t703 = extract<23:16>(v6602)
  t704 = extract<15:8>(v6602)
  t705 = extract<63:56>(v6615)
  t706 = extract<55:48>(v6615)
  t707 = extract<47:40>(v6615)
  t708 = extract<39:32>(v6615)
  t709 = extract<31:24>(v6615)
  t710 = extract<23:16>(v6615)
  t711 = extract<15:8>(v6615)
  t712 = extract<63:56>(v6628)
  t713 = extract<55:48>(v6628)
  t714 = extract<47:40>(v6628)
  t715 = extract<39:32>(v6628)
  t716 = extract<31:24>(v6628)
  t717 = extract<23:16>(v6628)
  t718 = extract<15:8>(v6628)
  t719 = extract<63:56>(v6293)
  t720 = extract<55:48>(v6293)
  t721 = extract<47:40>(v6293)
  t722 = extract<39:32>(v6293)
  t723 = extract<31:24>(v6293)
  t724 = extract<23:16>(v6293)
  t725 = extract<15:8>(v6293)
  t726 = extract<63:56>(v7010)
  t727 = extract<55:48>(v7010)
  t728 = extract<47:40>(v7010)
  t729 = extract<39:32>(v7010)
  t730 = extract<31:24>(v7010)
  t731 = extract<23:16>(v7010)
  t732 = extract<15:8>(v7010)
  t733 = extract<63:56>(v7059)
  t734 = extract<55:48>(v7059)
  t735 = extract<47:40>(v7059)
  t736 = extract<39:32>(v7059)
  t737 = extract<31:24>(v7059)
  t738 = extract<23:16>(v7059)
  t739 = extract<15:8>(v7059)
  t740 = extract<31:0>(v7489)
  t741 = extract<31:0>(v7494)
  t742 = (v8348 - v8339)
  t743 = (extract<31:0>(v8357) + zext<?>(v8366))
  t744 = extract<31:0>((0x8 + v8333))
  t745 = (v8418 & 0x1fffffff)
  t746 = (v8421 - 0x8)
  t747 = (extract<31:0>(v8433) + extract<31:0>(v8455))
  t748 = (v8457 & 0x1fffffff)
  t749 = ((((v8449 == 1) ? 0x1 : 0x0) & ((v8496 == 1) ? 0x1 : 0x0)) + extract<7:0>(v8484))
  t750 = zext<?>(v8524)
  t751 = extract<63:56>(v8648)
  t752 = extract<55:48>(v8648)
  t753 = extract<47:40>(v8648)
  t754 = extract<39:32>(v8648)
  t755 = extract<31:24>(v8648)
  t756 = extract<23:16>(v8648)
  t757 = extract<15:8>(v8648)
  t758 = extract<63:56>(v8736)
  t759 = extract<55:48>(v8736)
  t760 = extract<47:40>(v8736)
  t761 = extract<39:32>(v8736)
  t762 = extract<31:24>(v8736)
  t763 = extract<23:16>(v8736)
  t764 = extract<15:8>(v8736)
  t765 = extract<63:56>(v8973)
  t766 = extract<55:48>(v8973)
  t767 = extract<47:40>(v8973)
  t768 = extract<39:32>(v8973)
  t769 = extract<31:24>(v8973)
  t770 = extract<23:16>(v8973)
  t771 = extract<15:8>(v8973)
  t772 = (extract<31:0>(v8600) & extract<31:0>(v9034))
  t773 = extract<63:56>(v9037)
  t774 = extract<55:48>(v9037)
  t775 = extract<47:40>(v9037)
  t776 = extract<39:32>(v9037)
  t777 = extract<31:24>(v9036)
  t778 = extract<23:16>(v9036)
  t779 = extract<15:8>(v9036)
  t780 = (0x1 & (((~(v6315) & ~(v6319)) == 1) ? 0x1 : 0x0))
  t781 = zext<?>(v9066)
  t782 = extract<63:56>(v9068)
  t783 = extract<55:48>(v9068)
  t784 = extract<47:40>(v9068)
  t785 = extract<39:32>(v9068)
  t786 = extract<31:24>(v9067)
  t787 = extract<23:16>(v9067)
  t788 = extract<15:8>(v9067)
  t789 = extract<63:56>(v9081)
  t790 = extract<55:48>(v9081)
  t791 = extract<47:40>(v9081)
  t792 = extract<39:32>(v9081)
  t793 = extract<31:24>(v9081)
  t794 = extract<23:16>(v9081)
  t795 = extract<15:8>(v9081)
  t796 = extract<31:0>(v9496)
  t797 = ((((~(v6391) & ~(v6395)) == 1) ? 0x1 : 0x0) & v6872)
  t798 = zext<?>(v9508)
  t799 = extract<63:56>(v9510)
  t800 = extract<55:48>(v9510)
  t801 = extract<47:40>(v9510)
  t802 = extract<39:32>(v9510)
  t803 = extract<31:24>(v9509)
  t804 = extract<23:16>(v9509)
  t805 = extract<15:8>(v9509)
  t806 = extract<63:56>(v9780)
  t807 = extract<55:48>(v9780)
  t808 = extract<47:40>(v9780)
  t809 = extract<39:32>(v9780)
  t810 = extract<31:24>(v9780)
  t811 = extract<23:16>(v9780)
  t812 = extract<15:8>(v9780)
  t813 = extract<63:56>(v9002)
  t814 = extract<55:48>(v9002)
  t815 = extract<47:40>(v9002)
  t816 = extract<39:32>(v9002)
  t817 = extract<31:24>(v9002)
  t818 = extract<23:16>(v9002)
  t819 = extract<15:8>(v9002)
  t820 = extract<63:56>(v10467)
  t821 = extract<55:48>(v10467)
  t822 = extract<47:40>(v10467)
  t823 = extract<39:32>(v10467)
  t824 = extract<31:24>(v10467)
  t825 = extract<23:16>(v10467)
  t826 = extract<15:8>(v10467)
  t827 = extract<63:56>(v10457)
  t828 = extract<55:48>(v10457)
  t829 = extract<47:40>(v10457)
  t830 = extract<39:32>(v10457)
  t831 = extract<31:24>(v10457)
  t832 = extract<23:16>(v10457)
  t833 = extract<15:8>(v10457)
  t834 = extract<63:56>(v10446)
  t835 = extract<55:48>(v10446)
  t836 = extract<47:40>(v10446)
  t837 = extract<39:32>(v10446)
  t838 = extract<63:56>(v10612)
  t839 = extract<55:48>(v10612)
  t840 = extract<47:40>(v10612)
  t841 = extract<39:32>(v10612)
  t842 = extract<31:24>(v10612)
  t843 = extract<23:16>(v10612)
  t844 = extract<15:8>(v10612)
  t845 = extract<63:56>(v10979)
  t846 = extract<55:48>(v10979)
  t847 = extract<47:40>(v10979)
  t848 = extract<39:32>(v10979)
  t849 = extract<31:24>(v10979)
  t850 = extract<23:16>(v10979)
  t851 = extract<15:8>(v10979)
  t852 = extract<63:56>(v11158)
  t853 = extract<55:48>(v11158)
  t854 = extract<47:40>(v11158)
  t855 = extract<39:32>(v11158)
  t856 = extract<31:24>(v11158)
  t857 = extract<23:16>(v11158)
  t858 = extract<15:8>(v11158)
  t859 = extract<63:56>(v11193)
  t860 = extract<55:48>(v11193)
  t861 = extract<47:40>(v11193)
  t862 = extract<39:32>(v11193)
  t863 = extract<31:24>(v11193)
  t864 = extract<23:16>(v11193)
  t865 = extract<15:8>(v11193)
  t866 = extract<63:56>(v11289)
  t867 = extract<55:48>(v11289)
  t868 = extract<47:40>(v11289)
  t869 = extract<39:32>(v11289)
  t870 = extract<31:24>(v11289)
  t871 = extract<23:16>(v11289)
  t872 = extract<15:8>(v11289)
  t873 = extract<63:56>(v11496)
  t874 = extract<55:48>(v11496)
  t875 = extract<47:40>(v11496)
  t876 = extract<39:32>(v11496)
  t877 = extract<31:24>(v11496)
  t878 = extract<23:16>(v11496)
  t879 = extract<15:8>(v11496)
  t880 = extract<63:56>(v11500)
  t881 = extract<55:48>(v11500)
  t882 = extract<47:40>(v11500)
  t883 = extract<39:32>(v11500)
  t884 = extract<31:24>(v11500)
  t885 = extract<23:16>(v11500)
  t886 = extract<15:8>(v11500)
  t887 = extract<63:56>(v11520)
  t888 = extract<55:48>(v11520)
  t889 = extract<47:40>(v11520)
  t890 = extract<39:32>(v11520)
  t891 = extract<31:24>(v11520)
  t892 = extract<23:16>(v11520)
  t893 = extract<15:8>(v11520)
  t894 = extract<63:56>(v11516)
  t895 = extract<55:48>(v11516)
  t896 = extract<47:40>(v11516)
  t897 = extract<39:32>(v11516)
  t898 = extract<31:24>(v11516)
  t899 = extract<23:16>(v11516)
  t900 = extract<15:8>(v11516)
  t901 = extract<63:56>(v11474)
  t902 = extract<55:48>(v11474)
  t903 = extract<47:40>(v11474)
  t904 = extract<39:32>(v11474)
  t905 = extract<31:24>(v11474)
  t906 = extract<23:16>(v11474)
  t907 = extract<15:8>(v11474)
  t908 = extract<63:56>(v11530)
  t909 = extract<55:48>(v11530)
  t910 = extract<47:40>(v11530)
  t911 = extract<39:32>(v11530)
  t912 = extract<31:24>(v11530)
  t913 = extract<23:16>(v11530)
  t914 = extract<15:8>(v11530)
  t915 = extract<63:56>(v11508)
  t916 = extract<55:48>(v11508)
  t917 = extract<47:40>(v11508)
  t918 = extract<39:32>(v11508)
  t919 = extract<31:24>(v11508)
  t920 = extract<23:16>(v11508)
  t921 = extract<15:8>(v11508)
  t922 = extract<63:56>(v11656)
  t923 = extract<55:48>(v11656)
  t924 = extract<47:40>(v11656)
  t925 = extract<39:32>(v11656)
  t926 = extract<31:24>(v11656)
  t927 = extract<23:16>(v11656)
  t928 = extract<15:8>(v11656)
  t929 = extract<63:56>(v11658)
  t930 = extract<55:48>(v11658)
  t931 = extract<47:40>(v11658)
  t932 = extract<39:32>(v11658)
  t933 = extract<31:24>(v11658)
  t934 = extract<23:16>(v11658)
  t935 = extract<15:8>(v11658)
  t936 = extract<31:0>(v11798)
  t937 = -(v11780)
  t938 = extract<63:56>(v11780)
  t939 = extract<55:48>(v11780)
  t940 = extract<47:40>(v11780)
  t941 = extract<39:32>(v11780)
  t942 = extract<31:24>(v11780)
  t943 = extract<23:16>(v11780)
  t944 = extract<15:8>(v11780)
  t945 = -(v11845)
  t946 = extract<63:56>(v11502)
  t947 = extract<55:48>(v11502)
  t948 = extract<47:40>(v11502)
  t949 = extract<39:32>(v11502)
  t950 = extract<31:24>(v11502)
  t951 = extract<23:16>(v11502)
  t952 = extract<15:8>(v11502)
  t953 = extract<7:0>(v11926)
  t954 = (0x2 * extract<7:0>(v11926))
  t955 = (0x3 * extract<7:0>(v11926))
  t956 = (0x4 * extract<7:0>(v11926))
  t957 = (0x5 * extract<7:0>(v11926))
  t958 = (0x6 * extract<7:0>(v11926))
  t959 = (0x7 * extract<7:0>(v11926))
  t960 = (0x8 * extract<7:0>(v11926))
  t961 = (0x9 * extract<7:0>(v11926))
  t962 = (0xa * extract<7:0>(v11926))
  t963 = (0xb * extract<7:0>(v11926))
  t964 = (0xc * extract<7:0>(v11926))
  t965 = (0xd * extract<7:0>(v11926))
  t966 = (0xe * extract<7:0>(v11926))
  t967 = (0xf * extract<7:0>(v11926))
  t968 = (0x10 * extract<7:0>(v11926))
  t969 = (0x11 * extract<7:0>(v11926))
  t970 = (0x12 * extract<7:0>(v11926))
  t971 = (0x13 * extract<7:0>(v11926))
  t972 = (0x14 * extract<7:0>(v11926))
  t973 = (0x15 * extract<7:0>(v11926))
  t974 = (0x16 * extract<7:0>(v11926))
  t975 = (0x17 * extract<7:0>(v11926))
  t976 = (0x18 * extract<7:0>(v11926))
  t977 = (0x19 * extract<7:0>(v11926))
  t978 = (0x1a * extract<7:0>(v11926))
  t979 = (0x1b * extract<7:0>(v11926))
  t980 = (0x1c * extract<7:0>(v11926))
  t981 = (0x1d * extract<7:0>(v11926))
  t982 = (0x1e * extract<7:0>(v11926))
  t983 = (0x1f * extract<7:0>(v11926))
  t984 = (0x20 * extract<7:0>(v11926))
  t985 = (0x21 * extract<7:0>(v11926))
  t986 = (0x22 * extract<7:0>(v11926))
  t987 = (0x23 * extract<7:0>(v11926))
  t988 = (0x24 * extract<7:0>(v11926))
  t989 = (0x25 * extract<7:0>(v11926))
  t990 = (0x26 * extract<7:0>(v11926))
  t991 = (0x27 * extract<7:0>(v11926))
  t992 = (0x28 * extract<7:0>(v11926))
  t993 = (0x29 * extract<7:0>(v11926))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1808b63c0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18083b2ce: mov rbp, rsp
    rbp = v2783;

    // 0x18083b2d8: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x18083b2e0: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v2744;

    // 0x18083b2ff: mov rdx, r8
    rdx = v2820;

    // 0x18083b34c: setb bl
    rbx = t1;

    // 0x18083b352: or bl, r10b
    rbx = t2;

    // 0x18083b359: imul rsi, r11
    rsi = v2840;

    // 0x18083b374: mov rsi, r8
    rsi = v2820;

    // 0x18083b387: mov r15, qword ptr [r12 + 8]
    r15 = v2059;

    // 0x18083b38c: imul rdi, r11
    rdi = v2981;

    // 0x18083b39b: mov ebx, r15d
    rbx = t3;

    // 0x18083b39e: and ebx, esi
    rbx = t4;

    // 0x18083b3a0: lea edi, [r15 + 8]
    rdi = t5;

    // 0x18083b3a4: and edi, esi
    rdi = t6;

    // 0x18083b3a6: mov r14, r15
    r14 = v2989;

    // 0x18083b3a9: mov rax, r15
    rax = v2989;

    // 0x18083b3b0: shr r14, 0x1d
    r14 = t7;

    // 0x18083b3b4: mov r15d, r14d
    r15 = t8;

    // 0x18083b3b7: and r15d, esi
    r15 = t9;

    // 0x18083b3bc: adc r14d, 0
    r14 = t10;

    // 0x18083b3c0: mov ebx, r14d
    rbx = t10;

    // 0x18083b3c3: shl r14, 0x1d
    r14 = t11;

    // 0x18083b3c7: or rdi, r14
    rdi = t12;

    // 0x18083b3ca: and ebx, esi
    rbx = t13;

    // 0x18083b3cc: mov r14, rax
    r14 = v3037;

    // 0x18083b3cf: shr r14, 0x3a
    r14 = t14;

    // 0x18083b3d6: mov rbx, qword ptr [r12]
    rbx = v2710;

    // 0x18083b3de: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x18083b3ea: mov rbx, qword ptr [r12 + 0x50]
    rbx = v2234;

    // 0x18083b3f6: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x18083b3ff: mov rbx, qword ptr [r12 + 0x80]
    rbx = v2049;

    // 0x18083b40e: mov rbx, qword ptr [r12 + 0xa0]
    rbx = v2055;

    // 0x18083b41d: mov rbx, qword ptr [r12 + 0xc8]
    rbx = v2051;

    // 0x18083b42c: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x18083b438: mov rbx, qword ptr [r12 + 0x170]
    rbx = v2411;

    // 0x18083b447: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2729;

    // 0x18083b472: adc r14b, 0
    r14 = t15;

    // 0x18083b476: movzx ebx, r14b
    rbx = t16;

    // 0x18083b47a: shl rbx, 0x3a
    rbx = t17;

    // 0x18083b488: and rdi, r9
    rdi = t18;

    // 0x18083b48b: or rdi, rbx
    rdi = t19;

    // 0x18083b4b2: sub r13, rdi
    r13 = t20;

    // 0x18083b4b5: imul r13, r11
    r13 = v3328;

    // 0x18083b4b9: imul rbx, r11
    rbx = v3318;

    // 0x18083b4d1: mov rdx, r15
    rdx = v3258;

    // 0x18083b4dd: mov r14, rax
    r14 = v3262;

    // 0x18083b4ea: mov r8, rdx
    r8 = v3382;

    // 0x18083b51f: or r10, r14
    r10 = v3511;

    // 0x18083b56a: or r10, rcx
    r10 = v3638;

    // 0x18083b57b: mov rbx, qword ptr [rbp - 0x30]
    rbx = v3165;

    // 0x18083b57f: mov r9, rbx
    r9 = v3665;

    // 0x18083b582: xor r9, r8
    r9 = t21;

    // 0x18083b585: imul r9, r8
    r9 = t22;

    // 0x18083b589: mov rcx, r9
    rcx = v3676;

    // 0x18083b58c: shr rcx, 0x3c
    rcx = t23;

    // 0x18083b590: mov rsi, r9
    rsi = v3676;

    // 0x18083b593: shr rsi, 0x20
    rsi = t24;

    // 0x18083b597: shr rsi, cl
    rsi = t25;

    // 0x18083b5a4: mov r11, rbx
    r11 = v3665;

    // 0x18083b5a7: mov rax, rbx
    rax = v3665;

    // 0x18083b5aa: xor r11, r10
    r11 = t26;

    // 0x18083b5ad: imul r11, r10
    r11 = t27;

    // 0x18083b5b1: mov rcx, r11
    rcx = v3718;

    // 0x18083b5b4: shr rcx, 0x3c
    rcx = t28;

    // 0x18083b5b8: mov rbx, r11
    rbx = v3718;

    // 0x18083b5bb: shr rbx, 0x20
    rbx = t29;

    // 0x18083b5bf: shr rbx, cl
    rbx = t30;

    // 0x18083b5c2: xor rsi, r9
    rsi = t31;

    // 0x18083b5c5: imul rsi, r8
    rsi = t32;

    // 0x18083b5c9: xor rbx, r11
    rbx = t33;

    // 0x18083b5cc: imul rbx, r10
    rbx = t34;

    // 0x18083b5d0: xor rbx, rsi
    rbx = t35;

    // 0x18083b5dd: add r8, rbx
    r8 = t36;

    // 0x18083b5ea: mov r10, rax
    r10 = v3709;

    // 0x18083b5ed: xor r10, r9
    r10 = t37;

    // 0x18083b5f0: imul r10, r9
    r10 = t38;

    // 0x18083b5f4: mov rcx, r10
    rcx = v3797;

    // 0x18083b5f7: shr rcx, 0x3c
    rcx = t39;

    // 0x18083b5fb: mov r11, r10
    r11 = v3797;

    // 0x18083b5fe: shr r11, 0x20
    r11 = t40;

    // 0x18083b602: shr r11, cl
    r11 = t41;

    // 0x18083b605: xor r11, r10
    r11 = t42;

    // 0x18083b608: imul r11, r9
    r11 = t43;

    // 0x18083b60c: xor r11, rsi
    r11 = t44;

    // 0x18083b619: xor r9, r11
    r9 = t45;

    // 0x18083b626: mov r11, rax
    r11 = v3709;

    // 0x18083b629: xor r11, r10
    r11 = t46;

    // 0x18083b62c: imul r11, r10
    r11 = t47;

    // 0x18083b630: mov rcx, r11
    rcx = v3864;

    // 0x18083b633: shr rcx, 0x3c
    rcx = t48;

    // 0x18083b637: mov rbx, r11
    rbx = v3864;

    // 0x18083b63a: shr rbx, 0x20
    rbx = t49;

    // 0x18083b63e: shr rbx, cl
    rbx = t50;

    // 0x18083b641: xor rbx, r11
    rbx = t51;

    // 0x18083b644: imul rbx, r10
    rbx = t52;

    // 0x18083b648: xor rbx, rsi
    rbx = t53;

    // 0x18083b655: xor rcx, rbx
    rcx = t54;

    // 0x18083b65a: or rcx, r9
    rcx = t55;

    // 0x18083b65d: sete bl
    rbx = t56;

    // 0x18083b66a: mov r10, rax
    r10 = v3709;

    // 0x18083b66d: xor r10, r9
    r10 = t57;

    // 0x18083b670: imul r10, r9
    r10 = t58;

    // 0x18083b674: mov rcx, r10
    rcx = v3947;

    // 0x18083b677: shr rcx, 0x3c
    rcx = t59;

    // 0x18083b67b: mov r11, r10
    r11 = v3947;

    // 0x18083b67e: shr r11, 0x20
    r11 = t60;

    // 0x18083b682: shr r11, cl
    r11 = t61;

    // 0x18083b685: xor r11, r10
    r11 = t62;

    // 0x18083b688: imul r11, r9
    r11 = t63;

    // 0x18083b68c: xor r11, rsi
    r11 = t64;

    // 0x18083b6a4: sete r14b
    r14 = t65;

    // 0x18083b6a8: and r14d, ebx
    r14 = t66;

    // 0x18083b6ab: imul r14, r8
    r14 = t67;

    // 0x18083b6b9: mov rdi, rdx
    rdi = v4011;

    // 0x18083b6bc: xor rdi, rsi
    rdi = v4027;

    // 0x18083b6c3: mov rcx, rdi
    rcx = v4038;

    // 0x18083b6ca: mov rax, rdi
    rax = v4038;

    // 0x18083b6e1: mov r9, rdx
    r9 = v4011;

    // 0x18083b6e4: xor r9, r8
    r9 = v4074;

    // 0x18083b6eb: mov rcx, r9
    rcx = v4085;

    // 0x18083b6f2: mov rdi, r9
    rdi = v4085;

    // 0x18083b6f9: shr rdi, cl
    rdi = v4100;

    // 0x18083b714: mov r8, rdx
    r8 = v4011;

    // 0x18083b717: xor r8, rsi
    r8 = v4136;

    // 0x18083b71e: mov rcx, r8
    rcx = v4147;

    // 0x18083b725: mov r9, r8
    r9 = v4147;

    // 0x18083b72c: shr r9, cl
    r9 = v4162;

    // 0x18083b753: mov rdi, rsi
    rdi = v4205;

    // 0x18083b756: mov r13, qword ptr [rbp - 0x20]
    r13 = v2807;

    // 0x18083b775: sub r10, r14
    r10 = t68;

    // 0x18083b778: add r10, 0x1d661
    r10 = t69;

    // 0x18083b77f: imul r10, rsi
    r10 = v4248;

    // 0x18083b7a1: mov rdi, rdx
    rdi = v4011;

    // 0x18083b7a4: xor rdi, rsi
    rdi = v4280;

    // 0x18083b7ab: mov rcx, rdi
    rcx = v4302;

    // 0x18083b7b2: mov r9, rdi
    r9 = v4302;

    // 0x18083b7e2: mov r9, rcx
    r9 = v4383;

    // 0x18083b7ef: mov rdi, rdx
    rdi = v4011;

    // 0x18083b7f2: xor rdi, rsi
    rdi = v4387;

    // 0x18083b7f9: mov rcx, rdi
    rcx = v4398;

    // 0x18083b807: mov rdx, rdi
    rdx = v4398;

    // 0x18083b818: mov r11, r9
    r11 = v4440;

    // 0x18083b830: mov rax, qword ptr [rbp - 0x48]
    rax = v3126;

    // 0x18083b834: add rax, r14
    rax = t70;

    // 0x18083b83b: add r14, r10
    r14 = t71;

    // 0x18083b83e: mov rax, rdx
    rax = v4471;

    // 0x18083b841: sub rax, r14
    rax = t72;

    // 0x18083b84e: add rbx, rax
    rbx = t73;

    // 0x18083b85b: mov r8, qword ptr [rbp - 0x28]
    r8 = v2989;

    // 0x18083b85f: mov rsi, r8
    rsi = v4540;

    // 0x18083b862: xor rsi, rdx
    rsi = t74;

    // 0x18083b865: imul rsi, rdx
    rsi = t75;

    // 0x18083b869: mov rcx, rsi
    rcx = v4551;

    // 0x18083b86c: shr rcx, 0x3c
    rcx = t76;

    // 0x18083b870: mov rax, rsi
    rax = v4551;

    // 0x18083b873: shr rax, 0x20
    rax = t77;

    // 0x18083b877: shr rax, cl
    rax = t78;

    // 0x18083b87a: xor rax, rsi
    rax = t79;

    // 0x18083b887: mov r9, r8
    r9 = v4540;

    // 0x18083b88a: xor r9, rdi
    r9 = t80;

    // 0x18083b88d: imul r9, rdi
    r9 = t81;

    // 0x18083b891: mov rcx, r9
    rcx = v4598;

    // 0x18083b894: shr rcx, 0x3c
    rcx = t82;

    // 0x18083b898: mov rsi, r9
    rsi = v4598;

    // 0x18083b89b: shr rsi, 0x20
    rsi = t83;

    // 0x18083b89f: shr rsi, cl
    rsi = t84;

    // 0x18083b8a2: imul rax, rdx
    rax = t85;

    // 0x18083b8a6: xor rsi, r9
    rsi = t86;

    // 0x18083b8a9: imul rsi, rdi
    rsi = t87;

    // 0x18083b8ad: xor rsi, rax
    rsi = t88;

    // 0x18083b8ba: mov rdi, r8
    rdi = v4540;

    // 0x18083b8bd: xor rdi, rdx
    rdi = t89;

    // 0x18083b8c0: imul rdi, rdx
    rdi = t90;

    // 0x18083b8c4: mov rcx, rdi
    rcx = v4660;

    // 0x18083b8c7: shr rcx, 0x3c
    rcx = t91;

    // 0x18083b8cb: mov r9, rdi
    r9 = v4660;

    // 0x18083b8ce: shr r9, 0x20
    r9 = t92;

    // 0x18083b8d2: shr r9, cl
    r9 = t93;

    // 0x18083b8df: xor rcx, rsi
    rcx = t94;

    // 0x18083b8e2: xor r9, rdi
    r9 = t95;

    // 0x18083b8e5: imul r9, rdx
    r9 = t96;

    // 0x18083b8e9: xor r9, rax
    r9 = t97;

    // 0x18083b8f6: xor rdx, r9
    rdx = t98;

    // 0x18083b8f9: or rdx, rcx
    rdx = t99;

    // 0x18083b906: mov rdi, r8
    rdi = v4540;

    // 0x18083b909: xor rdi, rsi
    rdi = t100;

    // 0x18083b90c: imul rdi, rsi
    rdi = t101;

    // 0x18083b910: mov rcx, rdi
    rcx = v4743;

    // 0x18083b913: shr rcx, 0x3c
    rcx = t102;

    // 0x18083b917: mov r9, rdi
    r9 = v4743;

    // 0x18083b91a: shr r9, 0x20
    r9 = t103;

    // 0x18083b91e: shr r9, cl
    r9 = t104;

    // 0x18083b921: xor r9, rdi
    r9 = t105;

    // 0x18083b924: imul r9, rsi
    r9 = t106;

    // 0x18083b928: xor r9, rax
    r9 = t107;

    // 0x18083b935: xor rcx, r9
    rcx = t108;

    // 0x18083b94e: mov rdi, r13
    rdi = v4214;

    // 0x18083b951: mov r13, qword ptr [rbp - 0x18]
    r13 = v2865;

    // 0x18083b958: add r14, rbx
    r14 = v4510;

    // 0x18083b965: sub r11, r14
    r11 = t109;

    // 0x18083b968: mov r9, r14
    r9 = v4840;

    // 0x18083b973: imul r11, rsi
    r11 = v4850;

    // 0x18083b979: or rcx, rdx
    rcx = t110;

    // 0x18083b97c: sete sil
    rsi = t111;

    // 0x18083b980: and r13d, esi
    r13 = t112;

    // 0x18083b991: mov rsi, r8
    rsi = v4540;

    // 0x18083b994: xor rsi, rdx
    rsi = t113;

    // 0x18083b997: imul rsi, rdx
    rsi = t114;

    // 0x18083b99b: mov rcx, rsi
    rcx = v4923;

    // 0x18083b99e: shr rcx, 0x3c
    rcx = t115;

    // 0x18083b9a2: mov r14, rsi
    r14 = v4923;

    // 0x18083b9a5: shr r14, 0x20
    r14 = t116;

    // 0x18083b9a9: shr r14, cl
    r14 = t117;

    // 0x18083b9ac: xor r14, rsi
    r14 = t118;

    // 0x18083b9af: imul r14, rdx
    r14 = t119;

    // 0x18083b9b3: xor r14, rax
    r14 = t120;

    // 0x18083b9b6: mov rax, r14
    rax = v4963;

    // 0x18083b9bd: sub rax, r9
    rax = t121;

    // 0x18083b9c0: mov rsi, r11
    rsi = v4873;

    // 0x18083b9c7: sub rax, r11
    rax = t122;

    // 0x18083b9d4: add r11, rax
    r11 = t123;

    // 0x18083b9d7: imul r11, r13
    r11 = t124;

    // 0x18083b9e8: mov rbx, rdi
    rbx = v4829;

    // 0x18083b9f9: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3217;

    // 0x18083b9fd: mov r13, rdi
    r13 = v5042;

    // 0x18083ba00: xor r13, rax
    r13 = t125;

    // 0x18083ba03: imul r13, rax
    r13 = t126;

    // 0x18083ba07: mov rcx, r13
    rcx = v5053;

    // 0x18083ba0a: shr rcx, 0x3c
    rcx = t127;

    // 0x18083ba0e: mov rdx, r13
    rdx = v5053;

    // 0x18083ba11: shr rdx, 0x20
    rdx = t128;

    // 0x18083ba15: shr rdx, cl
    rdx = t129;

    // 0x18083ba18: lea rcx, [rsi + r11]
    rcx = t130;

    // 0x18083ba20: add rcx, r9
    rcx = t131;

    // 0x18083ba2d: sub r9, rcx
    r9 = t132;

    // 0x18083ba30: xor rdx, r13
    rdx = t133;

    // 0x18083ba33: imul rdx, rax
    rdx = t134;

    // 0x18083ba41: mov rax, rdi
    rax = v5042;

    // 0x18083ba44: mov r12, rdi
    r12 = v5042;

    // 0x18083ba47: xor rax, rsi
    rax = t135;

    // 0x18083ba4a: imul rax, rsi
    rax = t136;

    // 0x18083ba4e: mov rcx, rax
    rcx = v5137;

    // 0x18083ba51: shr rcx, 0x3c
    rcx = t137;

    // 0x18083ba55: mov r13, rax
    r13 = v5137;

    // 0x18083ba58: shr r13, 0x20
    r13 = t138;

    // 0x18083ba5c: shr r13, cl
    r13 = t139;

    // 0x18083ba5f: xor r13, rax
    r13 = t140;

    // 0x18083ba62: imul r13, rsi
    r13 = t141;

    // 0x18083ba66: xor r13, rdx
    r13 = t142;

    // 0x18083ba73: xor rsi, r13
    rsi = t143;

    // 0x18083ba80: mov rax, r12
    rax = v5128;

    // 0x18083ba83: xor rax, rdi
    rax = t144;

    // 0x18083ba86: imul rax, rdi
    rax = t145;

    // 0x18083ba8a: mov rcx, rax
    rcx = v5204;

    // 0x18083ba8d: shr rcx, 0x3c
    rcx = t146;

    // 0x18083ba91: mov r13, rax
    r13 = v5204;

    // 0x18083ba94: shr r13, 0x20
    r13 = t147;

    // 0x18083ba98: shr r13, cl
    r13 = t148;

    // 0x18083ba9b: xor r13, rax
    r13 = t149;

    // 0x18083ba9e: imul r13, rdi
    r13 = t150;

    // 0x18083baa2: xor r13, rdx
    r13 = t151;

    // 0x18083baaf: xor rax, r13
    rax = t152;

    // 0x18083bac2: or rax, rsi
    rax = t153;

    // 0x18083bac5: sete bl
    rbx = t154;

    // 0x18083bad2: mov rax, r12
    rax = v5128;

    // 0x18083bad5: mov rsi, r12
    rsi = v5128;

    // 0x18083bad8: xor rax, r8
    rax = t155;

    // 0x18083badb: imul rax, r8
    rax = t156;

    // 0x18083badf: mov rcx, rax
    rcx = v5308;

    // 0x18083bae2: shr rcx, 0x3c
    rcx = t157;

    // 0x18083bae6: mov rdi, rax
    rdi = v5308;

    // 0x18083bae9: shr rdi, 0x20
    rdi = t158;

    // 0x18083baed: shr rdi, cl
    rdi = t159;

    // 0x18083bafa: mov r13, qword ptr [rbp - 0x40]
    r13 = v3645;

    // 0x18083bafe: mov r12, qword ptr [rbp - 0xb8]
    r12 = v3352;

    // 0x18083bb09: xor rdi, rax
    rdi = t160;

    // 0x18083bb0c: imul rdi, r8
    rdi = t161;

    // 0x18083bb13: xor rdi, rdx
    rdi = t162;

    // 0x18083bb26: sete r13b
    r13 = t163;

    // 0x18083bb3a: xor rsi, rax
    rsi = t164;

    // 0x18083bb3d: imul rsi, rax
    rsi = t165;

    // 0x18083bb41: mov rcx, rsi
    rcx = v5416;

    // 0x18083bb44: shr rcx, 0x3c
    rcx = t166;

    // 0x18083bb48: mov rbx, rsi
    rbx = v5416;

    // 0x18083bb4b: shr rbx, 0x20
    rbx = t167;

    // 0x18083bb4f: shr rbx, cl
    rbx = t168;

    // 0x18083bb52: xor rbx, rsi
    rbx = t169;

    // 0x18083bb55: imul rbx, rax
    rbx = t170;

    // 0x18083bb59: xor rbx, rdx
    rbx = t171;

    // 0x18083bb5c: sub rbx, qword ptr [rbp - 0x60]
    rbx = t172;

    // 0x18083bb60: sub rbx, qword ptr [rbp - 0x58]
    rbx = t173;

    // 0x18083bb64: sub rbx, r11
    rbx = t174;

    // 0x18083bb67: sub rbx, r9
    rbx = v5479;

    // 0x18083bb74: add rax, rbx
    rax = t175;

    // 0x18083bb77: add r10, qword ptr [rbp - 0x10]
    r10 = t176;

    // 0x18083bb7b: add r10, qword ptr [rbp - 0x70]
    r10 = v5505;

    // 0x18083bb7f: add r10, qword ptr [rbp - 0x68]
    r10 = t177;

    // 0x18083bb83: add r10, r9
    r10 = v5521;

    // 0x18083bb90: add rcx, r10
    rcx = t178;

    // 0x18083bb97: add rcx, rax
    rcx = v5539;

    // 0x18083bb9a: or r13, qword ptr [rbp - 0x50]
    r13 = v5269;

    // 0x18083bb9e: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3139;

    // 0x18083bba5: mov r12, qword ptr [rbp - 0x28]
    r12 = v2989;

    // 0x18083bba9: sub r9, r12
    r9 = t179;

    // 0x18083bbac: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4860;

    // 0x18083bbb0: mov rax, rsi
    rax = v5578;

    // 0x18083bbb3: mov r15, qword ptr [rbp - 0x18]
    r15 = v4894;

    // 0x18083bbb7: or rax, r15
    rax = t180;

    // 0x18083bbba: or rax, r13
    rax = v5584;

    // 0x18083bbc1: mov dl, byte ptr [rbp - 1]
    rdx = t181;

    // 0x18083bbc4: or dl, r8b
    rdx = t181;

    // 0x18083bbcf: mov r10, qword ptr [rbp - 0x88]
    r10 = v4365;

    // 0x18083bbdd: setne bl
    rbx = t182;

    // 0x18083bbe0: or bl, r8b
    rbx = t182;

    // 0x18083bbea: or rdi, rax
    rdi = v5591;

    // 0x18083bbed: mov r8, r9
    r8 = v5570;

    // 0x18083bbf0: imul r8, rdi
    r8 = t183;

    // 0x18083bbf4: add r8, r12
    r8 = t184;

    // 0x18083bbf7: mov r12, qword ptr [rbp - 0x90]
    r12 = v2673;

    // 0x18083bc07: mov r8, qword ptr [rbp - 0x30]
    r8 = v3165;

    // 0x18083bc0b: mov r9, qword ptr [rbp - 0x98]
    r9 = v4011;

    // 0x18083bc12: sub r8, r9
    r8 = v5692;

    // 0x18083bc15: imul r8, rdi
    r8 = t185;

    // 0x18083bc19: add r8, r9
    r8 = v5704;

    // 0x18083bc21: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3178;

    // 0x18083bc28: mov r9, qword ptr [rbp - 0xc0]
    r9 = v3382;

    // 0x18083bc2f: sub r8, r9
    r8 = v5727;

    // 0x18083bc32: imul r8, rdi
    r8 = t186;

    // 0x18083bc36: add r8, r9
    r8 = v5739;

    // 0x18083bc41: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v3191;

    // 0x18083bc48: mov r8, qword ptr [rbp - 0xd8]
    r8 = v3243;

    // 0x18083bc4f: sub r8, rdi
    r8 = t187;

    // 0x18083bc56: add r8, rdi
    r8 = v5762;

    // 0x18083bc61: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3217;

    // 0x18083bc65: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3204;

    // 0x18083bc6c: sub r8, rdi
    r8 = t188;

    // 0x18083bc6f: or rdx, rax
    rdx = v5591;

    // 0x18083bc72: mov rbx, qword ptr [rbp - 0x80]
    rbx = v4440;

    // 0x18083bc76: or rdx, rbx
    rdx = v5809;

    // 0x18083bc79: imul rdx, r8
    rdx = t189;

    // 0x18083bc7d: add rdx, rdi
    rdx = t190;

    // 0x18083bc92: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3645;

    // 0x18083bc9a: mov r8, qword ptr [rbp - 0xf0]
    r8 = v3230;

    // 0x18083bca1: sub rdi, r8
    rdi = v5850;

    // 0x18083bca4: mov r10, qword ptr [rbp - 0xb0]
    r10 = v4220;

    // 0x18083bcaf: sub rdx, r8
    rdx = v5852;

    // 0x18083bcb2: sub rdx, rdi
    rdx = v5872;

    // 0x18083bcb9: add rdx, rdi
    rdx = v5868;

    // 0x18083bcbc: add r8, rdx
    r8 = v5892;

    // 0x18083bcc6: add rdx, r8
    rdx = v5900;

    // 0x18083bcdf: mov r8, qword ptr [rbp - 0x48]
    r8 = v3126;

    // 0x18083bcfe: sub r8, rdx
    r8 = v5950;

    // 0x18083bd0e: add r8, r14
    r8 = t191;

    // 0x18083bd11: imul rdi, rsi
    rdi = v5990;

    // 0x18083bd15: sub r8, rdi
    r8 = t192;

    // 0x18083bd18: mov r9, r8
    r9 = v6010;

    // 0x18083bd25: add r8, r9
    r8 = t193;

    // 0x18083bd28: add rdx, rax
    rdx = v5941;

    // 0x18083bd3b: imul r8, r15
    r8 = t194;

    // 0x18083bd3f: add rax, r8
    rax = t195;

    // 0x18083bd54: mov r8, qword ptr [rbp - 0xf8]
    r8 = v3152;

    // 0x18083bd5e: add rax, qword ptr [rbp - 0x10]
    rax = t196;

    // 0x18083bd74: mov rdi, r10
    rdi = v5866;

    // 0x18083bd77: imul rax, r10
    rax = v6110;

    // 0x18083bd85: imul rdi, rdx
    rdi = v6118;

    // 0x18083bd89: mov r9, rbx
    r9 = v5816;

    // 0x18083bd8c: or r9, rsi
    r9 = v5578;

    // 0x18083bd9c: imul r9, rdx
    r9 = v6135;

    // 0x18083bda3: mov r10, r9
    r10 = v6143;

    // 0x18083bdb3: imul rdx, r15
    rdx = t197;

    // 0x18083bdb7: sub rdi, rdx
    rdi = t198;

    // 0x18083bdba: mov r9, rdi
    r9 = v6171;

    // 0x18083bdc7: add rdi, r9
    rdi = t199;

    // 0x18083bdd4: add rax, rdx
    rax = t200;

    // 0x18083bdd7: add rax, rdi
    rax = v6211;

    // 0x18083bde4: add rdx, rax
    rdx = t201;

    // 0x18083bde7: add rdx, rcx
    rdx = t202;

    // 0x18083bdf1: pop rbp
    rbp = v2057;

    // 0x180c24141: mov rbp, rsp
    rbp = v6258;

    // 0x180c2414b: mov rax, qword ptr [r12]
    rax = v5551;

    // 0x180c24153: mov r10, qword ptr [r12 + 0x198]
    r10 = v6060;

    // 0x180c24165: xor rcx, r10
    rcx = t203;

    // 0x180c24177: seta dl
    rdx = t204;

    // 0x180c2417a: mov rdi, rdx
    rdi = v6321;

    // 0x180c24181: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180c24194: xor rdx, r10
    rdx = t205;

    // 0x180c24197: sub rdx, rcx
    rdx = t206;

    // 0x180c241a4: add rax, rdx
    rax = t207;

    // 0x180c241a7: imul rax, rdi
    rax = t208;

    // 0x180c241ba: seta sil
    rsi = t209;

    // 0x180c241be: mov r9, rsi
    r9 = v6397;

    // 0x180c241c5: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2398;

    // 0x180c241db: mov rdx, rsi
    rdx = v6416;

    // 0x180c241de: sub rdx, rcx
    rdx = t210;

    // 0x180c241e1: sub rdx, rax
    rdx = t211;

    // 0x180c241ee: add rsi, rdx
    rsi = t212;

    // 0x180c241f1: mov rdx, qword ptr [r12 + 0x38]
    rdx = v5660;

    // 0x180c241fa: add rcx, rdi
    rcx = t213;

    // 0x180c241fd: mov r8, rdi
    r8 = v6412;

    // 0x180c24204: add rcx, rax
    rcx = t214;

    // 0x180c24207: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180c24213: imul rsi, r9
    rsi = t215;

    // 0x180c24217: add rcx, rsi
    rcx = t216;

    // 0x180c2421a: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x180c24222: xor rax, qword ptr [r12 + 0xf8]
    rax = t217;

    // 0x180c24231: mov rax, qword ptr [r12 + 0x78]
    rax = v5708;

    // 0x180c2423d: mov rax, qword ptr [r12 + 0x80]
    rax = v5743;

    // 0x180c2424c: mov rax, qword ptr [r12 + 0xa0]
    rax = v5778;

    // 0x180c2425b: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x180c2426a: mov rax, qword ptr [r12 + 0xc8]
    rax = v5829;

    // 0x180c24279: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x180c24288: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x180c24297: mov rax, qword ptr [r12 + 0x170]
    rax = v5920;

    // 0x180c242bb: mov rdx, r11
    rdx = v6656;

    // 0x180c242be: xor rdx, rax
    rdx = v6658;

    // 0x180c242c5: mov rcx, rdx
    rcx = v6669;

    // 0x180c242cc: mov rsi, rdx
    rsi = v6669;

    // 0x180c242dd: mov rdi, rsi
    rdi = v6705;

    // 0x180c242ea: mov rdx, r11
    rdx = v6656;

    // 0x180c242ed: xor rdx, rax
    rdx = v6711;

    // 0x180c242f4: mov rcx, rdx
    rcx = v6722;

    // 0x180c242fb: mov rsi, rdx
    rsi = v6722;

    // 0x180c2430f: mov r9, rdi
    r9 = v6709;

    // 0x180c24329: mov rdx, r11
    rdx = v6656;

    // 0x180c2432c: xor rdx, rax
    rdx = v6780;

    // 0x180c24333: mov rcx, rdx
    rcx = v6791;

    // 0x180c2433a: mov rsi, rdx
    rsi = v6791;

    // 0x180c2434e: mov r14, r9
    r14 = v6769;

    // 0x180c2436c: mov rsi, r10
    rsi = v6293;

    // 0x180c24373: xor r9, r10
    r9 = t218;

    // 0x180c2438a: sub r10, r9
    r10 = t219;

    // 0x180c2438f: or rcx, rdi
    rcx = v6773;

    // 0x180c2439f: mov rdi, r11
    rdi = v6656;

    // 0x180c243a2: xor rdi, rdx
    rdi = v6918;

    // 0x180c243a9: mov rcx, rdi
    rcx = v6929;

    // 0x180c243b0: mov r8, rdi
    r8 = v6929;

    // 0x180c243e9: xor rdx, rsi
    rdx = t220;

    // 0x180c243f7: lea rsi, [r10 + rax]
    rsi = t221;

    // 0x180c243fb: sub rax, rdx
    rax = t222;

    // 0x180c24408: add r14, rax
    r14 = t223;

    // 0x180c2440b: imul rsi, rcx
    rsi = v7039;

    // 0x180c24413: mov r12, r11
    r12 = v6656;

    // 0x180c24416: mov r8, r11
    r8 = v6656;

    // 0x180c2441d: mov rax, r11
    rax = v6656;

    // 0x180c24444: sub rax, r11
    rax = v7129;

    // 0x180c24471: mov rdx, r12
    rdx = v7074;

    // 0x180c24474: xor rdx, rbx
    rdx = v7200;

    // 0x180c2447b: mov rcx, rdx
    rcx = v7211;

    // 0x180c24482: mov rax, rdx
    rax = v7211;

    // 0x180c24489: shr rax, cl
    rax = v7226;

    // 0x180c244a0: mov r13, r12
    r13 = v7074;

    // 0x180c244a3: xor r13, rbx
    r13 = v7258;

    // 0x180c244aa: mov rcx, r13
    rcx = v7269;

    // 0x180c244b1: mov rsi, r13
    rsi = v7269;

    // 0x180c244dc: mov rdx, r12
    rdx = v7074;

    // 0x180c244df: xor rdx, r13
    rdx = v7325;

    // 0x180c244e6: mov rcx, rdx
    rcx = v7336;

    // 0x180c244ed: mov rax, rdx
    rax = v7336;

    // 0x180c2450b: mov rdx, r12
    rdx = v7074;

    // 0x180c2450e: xor rdx, rdi
    rdx = v7383;

    // 0x180c24515: mov rcx, rdx
    rcx = v7394;

    // 0x180c2451c: mov r13, rdx
    r13 = v7394;

    // 0x180c2455a: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6293;

    // 0x180c2455e: mov r15d, ecx
    r15 = t224;

    // 0x180c24561: xor r15b, 1
    r15 = t225;

    // 0x180c24565: mov ecx, r15d
    rcx = t226;

    // 0x180c24568: xor cl, al
    rcx = t227;

    // 0x180c2456a: and cl, r11b
    rcx = t228;

    // 0x180c2456d: mov rdi, qword ptr [rbp - 0x48]
    rdi = v7059;

    // 0x180c24571: add r9, rdi
    r9 = t229;

    // 0x180c24574: mov rdx, qword ptr [rbp - 0x78]
    rdx = v7010;

    // 0x180c24578: sub rdx, r9
    rdx = t230;

    // 0x180c24585: add rsi, rdx
    rsi = t231;

    // 0x180c24588: xor cl, al
    rcx = t232;

    // 0x180c24591: imul r14, rax
    r14 = v7051;

    // 0x180c24595: add rsi, r14
    rsi = t233;

    // 0x180c24598: add r10, qword ptr [rbp - 0x18]
    r10 = t234;

    // 0x180c2459c: sub r10, rdi
    r10 = t235;

    // 0x180c2459f: imul rsi, qword ptr [rbp - 8]
    rsi = t236;

    // 0x180c245a4: sub r10, rsi
    r10 = t237;

    // 0x180c245a7: mov rax, qword ptr [rbp - 0x58]
    rax = v6412;

    // 0x180c245ab: add r9, rax
    r9 = t238;

    // 0x180c245ae: add r9, rsi
    r9 = t239;

    // 0x180c245b1: imul r10, qword ptr [rbp - 0x10]
    r10 = t240;

    // 0x180c245b6: add r9, r10
    r9 = t241;

    // 0x180c245d1: lea rcx, [r12 + rax]
    rcx = v7642;

    // 0x180c245fc: mov rcx, rdx
    rcx = v7640;

    // 0x180c24603: mov r10, rdx
    r10 = v7699;

    // 0x180c24606: mov rdx, rcx
    rdx = v7697;

    // 0x180c2460c: mov rsi, rcx
    rsi = v7697;

    // 0x180c24615: mov rdi, r12
    rdi = v7074;

    // 0x180c24618: sub rdi, rcx
    rdi = v7734;

    // 0x180c2461b: mov r9, rcx
    r9 = v7697;

    // 0x180c24625: mov rcx, rdi
    rcx = v7736;

    // 0x180c24642: add rdi, rsi
    rdi = v7806;

    // 0x180c2465a: mov rsi, r9
    rsi = v7744;

    // 0x180c2465d: sub rsi, r12
    rsi = v7855;

    // 0x180c24667: mov r9, r12
    r9 = v7074;

    // 0x180c24694: or r8, rcx
    r8 = v7759;

    // 0x180c246b1: mov rbx, r8
    rbx = v7961;

    // 0x180c246b4: xor rbx, r10
    rbx = v7997;

    // 0x180c246bb: mov rcx, rbx
    rcx = v8008;

    // 0x180c246c2: mov rdi, rbx
    rdi = v8008;

    // 0x180c246e5: mov r14, r8
    r14 = v7961;

    // 0x180c246e8: xor r14, rbx
    r14 = v8064;

    // 0x180c246ef: mov rcx, r14
    rcx = v8075;

    // 0x180c246f6: mov r10, r14
    r10 = v8075;

    // 0x180c24714: mov r12, r8
    r12 = v7961;

    // 0x180c24717: xor r12, r14
    r12 = v8122;

    // 0x180c2471e: mov rcx, r12
    rcx = v8133;

    // 0x180c24725: mov rbx, r12
    rbx = v8133;

    // 0x180c24750: xor r8, r10
    r8 = v8189;

    // 0x180c24757: mov rcx, r8
    rcx = v8198;

    // 0x180c2475e: mov r14, r8
    r14 = v8198;

    // 0x180c2479b: xor r15b, cl
    r15 = t242;

    // 0x180c2479e: and r15b, dl
    r15 = t243;

    // 0x180c247a1: xor r15b, cl
    r15 = t244;

    // 0x180c247af: or rcx, qword ptr [rbp - 0x30]
    rcx = v8309;

    // 0x180c247b3: imul rcx, r11
    rcx = v7689;

    // 0x180c247b7: mov r8, qword ptr [rbp - 0x60]
    r8 = v6336;

    // 0x180c247bb: mov rsi, r8
    rsi = v8333;

    // 0x180c247c8: and rsi, rdi
    rsi = t245;

    // 0x180c247cb: lea rdx, [r8 + 8]
    rdx = t246;

    // 0x180c247cf: and rdx, rdi
    rdx = t247;

    // 0x180c247d2: mov rdi, r8
    rdi = v8333;

    // 0x180c247d5: shr rdi, 0x23
    rdi = t248;

    // 0x180c247dc: adc edi, 0
    rdi = t249;

    // 0x180c247e2: shl rdi, 0x23
    rdi = t250;

    // 0x180c247e6: sub rdx, rcx
    rdx = t251;

    // 0x180c247e9: add rdx, rdi
    rdx = t252;

    // 0x180c247ec: mov r11, qword ptr [rbp - 8]
    r11 = v6321;

    // 0x180c247f0: imul rdx, r11
    rdx = t253;

    // 0x180c247f4: lea eax, [r8 + 8]
    rax = t254;

    // 0x180c247f8: and eax, 0x1fffffff
    rax = t255;

    // 0x180c247fd: mov rdi, r8
    rdi = v8333;

    // 0x180c24800: mov r10, r8
    r10 = v8333;

    // 0x180c24803: shr rdi, 0x1d
    rdi = t256;

    // 0x180c2480c: setb sil
    rsi = t257;

    // 0x180c24810: add edi, esi
    rdi = t258;

    // 0x180c24812: mov r8, rdi
    r8 = v8458;

    // 0x180c24815: shl r8, 0x1d
    r8 = t259;

    // 0x180c24819: or rax, r8
    rax = t260;

    // 0x180c2481c: mov r8, r10
    r8 = v8431;

    // 0x180c2481f: shr r8, 0x3a
    r8 = t261;

    // 0x180c24829: sete bl
    rbx = t262;

    // 0x180c2482c: and sil, bl
    rsi = t263;

    // 0x180c2482f: add sil, r8b
    rsi = t264;

    // 0x180c2483c: and rdi, rax
    rdi = t265;

    // 0x180c2483f: movzx eax, sil
    rax = t266;

    // 0x180c24843: shl rax, 0x3a
    rax = t267;

    // 0x180c24847: sub rdi, rcx
    rdi = t268;

    // 0x180c2484a: add rdi, rax
    rdi = t269;

    // 0x180c2484d: sub rdi, rdx
    rdi = t270;

    // 0x180c24850: add rdx, rcx
    rdx = t271;

    // 0x180c24853: mov r12, qword ptr [rbp - 0x10]
    r12 = v6397;

    // 0x180c24857: imul rdi, r12
    rdi = t272;

    // 0x180c24863: mov rax, qword ptr [rbp - 0x58]
    rax = v6412;

    // 0x180c2487b: mov r15, qword ptr [rbp - 0x38]
    r15 = v6293;

    // 0x180c2487f: xor rcx, r15
    rcx = t273;

    // 0x180c24882: add rcx, rax
    rcx = t274;

    // 0x180c2488f: add rdx, rcx
    rdx = t275;

    // 0x180c2489c: xor rcx, r15
    rcx = t276;

    // 0x180c2489f: add rcx, rax
    rcx = t277;

    // 0x180c248a2: imul rdx, r11
    rdx = t278;

    // 0x180c248a6: add rdi, rdx
    rdi = t279;

    // 0x180c248b0: sub rcx, rdx
    rcx = t280;

    // 0x180c248bd: add rbx, rcx
    rbx = t281;

    // 0x180c248ca: xor rax, r15
    rax = t282;

    // 0x180c248d7: mov rsi, r9
    rsi = v7876;

    // 0x180c248da: xor rsi, rdx
    rsi = v8694;

    // 0x180c248e1: mov rcx, rsi
    rcx = v8705;

    // 0x180c248e8: mov rdi, rsi
    rdi = v8705;

    // 0x180c248fc: add r13, rax
    r13 = t283;

    // 0x180c24917: mov r9, qword ptr [rbp - 0x70]
    r9 = v6641;

    // 0x180c2491b: mov rsi, r9
    rsi = v8768;

    // 0x180c2491e: xor rsi, rax
    rsi = v8766;

    // 0x180c24925: mov rcx, rsi
    rcx = v8779;

    // 0x180c2492c: mov rdx, rsi
    rdx = v8779;

    // 0x180c2493a: mov r11, rdi
    r11 = v8808;

    // 0x180c24955: mov rdi, r9
    rdi = v8768;

    // 0x180c24958: xor rdi, rsi
    rdi = v8839;

    // 0x180c2495f: mov rcx, rdi
    rcx = v8850;

    // 0x180c24966: mov rax, rdi
    rax = v8850;

    // 0x180c24991: mov rdi, r9
    rdi = v8768;

    // 0x180c24994: xor rdi, rdx
    rdi = v8906;

    // 0x180c2499b: mov rcx, rdi
    rcx = v8917;

    // 0x180c249a2: mov r8, rdi
    r8 = v8917;

    // 0x180c249a9: shr r8, cl
    r8 = v8932;

    // 0x180c249c3: imul rbx, r12
    rbx = t284;

    // 0x180c249ce: mov r14, qword ptr [rbp - 0x18]
    r14 = v8573;

    // 0x180c249d2: sub r13, r14
    r13 = v8736;

    // 0x180c249d5: imul r13, r12
    r13 = t285;

    // 0x180c249d9: add r13, r14
    r13 = v8998;

    // 0x180c249e9: imul rsi, qword ptr [rbp - 0x30]
    rsi = v9012;

    // 0x180c249fb: mov rdx, qword ptr [rbp - 8]
    rdx = v6321;

    // 0x180c249ff: and r15d, edx
    r15 = t286;

    // 0x180c24a09: mov rdi, qword ptr [rbp - 0x20]
    rdi = v7555;

    // 0x180c24a0d: and dil, dl
    rdi = t287;

    // 0x180c24a10: mov r8, rdx
    r8 = v9034;

    // 0x180c24a13: movzx edx, dil
    rdx = t288;

    // 0x180c24a1e: or rdx, r15
    rdx = t289;

    // 0x180c24a25: imul r11, rdx
    r11 = t290;

    // 0x180c24a2c: sete bl
    rbx = t291;

    // 0x180c24a39: mov rdi, r9
    rdi = v8768;

    // 0x180c24a3c: xor rdi, rdx
    rdi = v9112;

    // 0x180c24a43: mov rcx, rdi
    rcx = v9123;

    // 0x180c24a4a: mov r10, rdi
    r10 = v9123;

    // 0x180c24a54: and bl, r8b
    rbx = t291;

    // 0x180c24a7b: mov r8, rdx
    r8 = v9193;

    // 0x180c24a8c: xor r9, rdx
    r9 = v9213;

    // 0x180c24a93: mov rcx, r9
    rcx = v9222;

    // 0x180c24a9a: mov rbx, r9
    rbx = v9222;

    // 0x180c24aae: lea r15, [rsi + r11]
    r15 = t292;

    // 0x180c24ab2: sub rbx, r15
    rbx = t293;

    // 0x180c24abf: add r10, rbx
    r10 = t294;

    // 0x180c24ad0: mov r12, r14
    r12 = v8988;

    // 0x180c24ad3: xor r12, rbx
    r12 = v9293;

    // 0x180c24ada: mov rcx, r12
    rcx = v9304;

    // 0x180c24ae1: mov rdx, r12
    rdx = v9304;

    // 0x180c24af5: sub r8, r15
    r8 = t295;

    // 0x180c24af8: sub r8, r10
    r8 = v9335;

    // 0x180c24b0c: mov rax, r14
    rax = v8988;

    // 0x180c24b0f: xor rax, r12
    rax = v9362;

    // 0x180c24b16: mov rcx, rax
    rcx = v9373;

    // 0x180c24b1d: mov rbx, rax
    rbx = v9373;

    // 0x180c24b3b: mov rax, r14
    rax = v8988;

    // 0x180c24b3e: xor rax, rdi
    rax = v9420;

    // 0x180c24b45: mov rcx, rax
    rcx = v9431;

    // 0x180c24b4c: mov r12, rax
    r12 = v9431;

    // 0x180c24b7a: mov r9, qword ptr [rbp - 0x10]
    r9 = v6397;

    // 0x180c24b7e: mov ebx, r9d
    rbx = t296;

    // 0x180c24b81: and bl, byte ptr [rbp - 0x38]
    rbx = t297;

    // 0x180c24b84: movzx edi, bl
    rdi = t298;

    // 0x180c24b8b: imul r8, rdi
    r8 = t299;

    // 0x180c24b92: sete bl
    rbx = t300;

    // 0x180c24b9f: mov rdi, r14
    rdi = v8988;

    // 0x180c24ba2: xor rdi, rax
    rdi = v9536;

    // 0x180c24ba9: mov rcx, rdi
    rcx = v9547;

    // 0x180c24bb0: mov r12, rdi
    r12 = v9547;

    // 0x180c24bba: and bl, r9b
    rbx = t300;

    // 0x180c24be5: mov rdi, r14
    rdi = v8988;

    // 0x180c24be8: xor rdi, rax
    rdi = v9620;

    // 0x180c24bef: mov rcx, rdi
    rcx = v9631;

    // 0x180c24bf6: mov r12, rdi
    r12 = v9631;

    // 0x180c24c10: sub r12, r15
    r12 = t301;

    // 0x180c24c13: sub r12, r10
    r12 = v9687;

    // 0x180c24c16: sub r12, r8
    r12 = t302;

    // 0x180c24c23: add rax, r12
    rax = t303;

    // 0x180c24c26: add rsi, qword ptr [rbp - 0x80]
    rsi = t304;

    // 0x180c24c2a: add rsi, r11
    rsi = t305;

    // 0x180c24c2d: add rsi, r10
    rsi = v9729;

    // 0x180c24c30: add rsi, r8
    rsi = t306;

    // 0x180c24c3d: add rcx, rsi
    rcx = t307;

    // 0x180c24c44: mov r12, r9
    r12 = v9662;

    // 0x180c24c4e: add rcx, rax
    rcx = v9755;

    // 0x180c24c5d: mov rdx, rcx
    rdx = v9799;

    // 0x180c24c60: or rdx, rax
    rdx = v9801;

    // 0x180c24c66: lea rsi, [rcx + rax]
    rsi = v9801;

    // 0x180c24c73: add rdx, rcx
    rdx = v9812;

    // 0x180c24c94: or rdx, rdi
    rdx = v9871;

    // 0x180c24c9a: mov rsi, rcx
    rsi = v9894;

    // 0x180c24c9d: or rsi, rax
    rsi = v9801;

    // 0x180c24ca0: add rax, rcx
    rax = v9801;

    // 0x180c24caf: add rsi, rcx
    rsi = v9913;

    // 0x180c24cc6: or rsi, rdi
    rsi = v9970;

    // 0x180c24cd3: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v7697;

    // 0x180c24cda: mov r10, rbx
    r10 = v9993;

    // 0x180c24cdd: xor r10, r8
    r10 = v9991;

    // 0x180c24ce4: mov rcx, r10
    rcx = v10004;

    // 0x180c24ceb: mov rdi, r10
    rdi = v10004;

    // 0x180c24cff: mov r11, rbx
    r11 = v9993;

    // 0x180c24d02: xor r11, r9
    r11 = v10033;

    // 0x180c24d09: mov rcx, r11
    rcx = v10044;

    // 0x180c24d10: mov rax, r11
    rax = v10044;

    // 0x180c24d42: mov r9, rbx
    r9 = v9993;

    // 0x180c24d45: xor r9, rdi
    r9 = v10111;

    // 0x180c24d4c: mov rcx, r9
    rcx = v10122;

    // 0x180c24d53: mov r10, r9
    r10 = v10122;

    // 0x180c24d74: sub rsi, rdx
    rsi = v9984;

    // 0x180c24d8a: mov r9, rbx
    r9 = v9993;

    // 0x180c24d8d: xor r9, r8
    r9 = v10202;

    // 0x180c24d94: mov rcx, r9
    rcx = v10213;

    // 0x180c24d9b: mov r10, r9
    r10 = v10213;

    // 0x180c24da5: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v8648;

    // 0x180c24dac: mov r11, qword ptr [rbp - 0x90]
    r11 = v8973;

    // 0x180c24dd5: or rax, qword ptr [rbp - 0xb0]
    rax = v8309;

    // 0x180c24de4: mov r8, qword ptr [rbp - 0x50]
    r8 = v6463;

    // 0x180c24de8: sub r8, rdi
    r8 = v10314;

    // 0x180c24deb: mov rcx, r8
    rcx = v10316;

    // 0x180c24dee: mov r10, r8
    r10 = v10316;

    // 0x180c24df1: mov r9, qword ptr [rbp - 0x30]
    r9 = v6990;

    // 0x180c24df5: imul rcx, r9
    rcx = v10324;

    // 0x180c24df9: mov r11, qword ptr [rbp - 0xf0]
    r11 = v6576;

    // 0x180c24e00: sub r11, rdi
    r11 = v10334;

    // 0x180c24e03: sub r11, rcx
    r11 = t308;

    // 0x180c24e06: mov r13, qword ptr [rbp - 0x28]
    r13 = v9081;

    // 0x180c24e0a: imul r11, r13
    r11 = t309;

    // 0x180c24e0e: sub r10, rcx
    r10 = t310;

    // 0x180c24e11: sub r10, r11
    r10 = t311;

    // 0x180c24e14: mov r8, qword ptr [rbp - 0x60]
    r8 = v6336;

    // 0x180c24e18: sub r8, rdi
    r8 = v10374;

    // 0x180c24e1b: sub r8, rcx
    r8 = t312;

    // 0x180c24e1e: add rcx, rdx
    rcx = v10330;

    // 0x180c24e21: add rcx, rsi
    rcx = v10392;

    // 0x180c24e24: mov r15, qword ptr [rbp - 0x20]
    r15 = v9193;

    // 0x180c24e2c: sub r8, r10
    r8 = v10384;

    // 0x180c24e2f: sub r8, r11
    r8 = t313;

    // 0x180c24e32: add rcx, r11
    rcx = t314;

    // 0x180c24e35: add rcx, r10
    rcx = v10430;

    // 0x180c24e38: or r12, qword ptr [rbp - 8]
    r12 = v9510;

    // 0x180c24e3c: imul r8, r12
    r8 = t315;

    // 0x180c24e40: add rcx, r8
    rcx = t316;

    // 0x180c24e43: mov r14, qword ptr [rbp - 0xe8]
    r14 = v5668;

    // 0x180c24e4a: mov rdx, qword ptr [rbp - 0x10]
    rdx = v9780;

    // 0x180c24e55: mov rdx, qword ptr [rbp - 0x100]
    rdx = v6532;

    // 0x180c24e5c: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v6550;

    // 0x180c24e63: sub rdi, rdx
    rdi = t317;

    // 0x180c24e66: mov rcx, r9
    rcx = v10328;

    // 0x180c24e69: mov r11, r9
    r11 = v10328;

    // 0x180c24e6c: imul rcx, rdi
    rcx = v10495;

    // 0x180c24e70: add rdx, rcx
    rdx = t318;

    // 0x180c24e73: mov rsi, qword ptr [rbp - 0x108]
    rsi = v6589;

    // 0x180c24e7a: sub rsi, rdx
    rsi = t319;

    // 0x180c24e7d: imul rsi, r13
    rsi = t320;

    // 0x180c24e81: add rcx, rsi
    rcx = t321;

    // 0x180c24e84: sub rdi, rcx
    rdi = t322;

    // 0x180c24e8b: mov r9, qword ptr [rbp - 0x18]
    r9 = v8573;

    // 0x180c24e8f: mov rcx, r9
    rcx = v10553;

    // 0x180c24e92: sub rcx, rdx
    rcx = t323;

    // 0x180c24e95: sub rcx, rdi
    rcx = v10557;

    // 0x180c24e98: sub rcx, rsi
    rcx = t324;

    // 0x180c24e9b: add rsi, rdx
    rsi = t325;

    // 0x180c24e9e: add rsi, rdi
    rsi = v10581;

    // 0x180c24ea1: imul rcx, r12
    rcx = t326;

    // 0x180c24ea9: add rsi, rcx
    rsi = t327;

    // 0x180c24eb0: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v7857;

    // 0x180c24ecc: mov rdx, rcx
    rdx = v10643;

    // 0x180c24ecf: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v7935;

    // 0x180c24ee0: or rcx, rdx
    rcx = v10658;

    // 0x180c24ee3: mov r10, qword ptr [rbp - 0x40]
    r10 = v7968;

    // 0x180c24eeb: add r10, qword ptr [rbp - 0x48]
    r10 = v7889;

    // 0x180c24ef2: imul r10, rax
    r10 = v10701;

    // 0x180c24ef9: mov r8, qword ptr [rbp - 0x110]
    r8 = v6563;

    // 0x180c24f00: sub r8, r10
    r8 = v10721;

    // 0x180c24f03: mov rdx, r8
    rdx = v10723;

    // 0x180c24f06: imul rdx, r11
    rdx = v10731;

    // 0x180c24f0a: mov r11, rbx
    r11 = v9993;

    // 0x180c24f0d: sub r11, r10
    r11 = v10737;

    // 0x180c24f10: sub r11, rdx
    r11 = t328;

    // 0x180c24f13: imul r11, qword ptr [rbp - 0x98]
    r11 = t329;

    // 0x180c24f1b: mov rcx, qword ptr [rbp - 0x58]
    rcx = v6412;

    // 0x180c24f1f: sub rcx, r10
    rcx = v10759;

    // 0x180c24f22: mov rsi, qword ptr [rbp - 0x78]
    rsi = v7010;

    // 0x180c24f26: add rsi, rcx
    rsi = t330;

    // 0x180c24f29: mov rdi, rcx
    rdi = v10761;

    // 0x180c24f2c: sub rsi, rdx
    rsi = t331;

    // 0x180c24f2f: sub rsi, r11
    rsi = t332;

    // 0x180c24f3c: add rcx, rsi
    rcx = t333;

    // 0x180c24f3f: imul rcx, qword ptr [rbp - 0xa8]
    rcx = t334;

    // 0x180c24f51: mov rbx, qword ptr [rbp - 0x38]
    rbx = v6293;

    // 0x180c24f55: xor rsi, rbx
    rsi = t335;

    // 0x180c24f58: add rsi, rdi
    rsi = t336;

    // 0x180c24f5b: sub rsi, rdx
    rsi = t337;

    // 0x180c24f5e: lea rdi, [rdx + r11]
    rdi = t338;

    // 0x180c24f62: sub rsi, r11
    rsi = t339;

    // 0x180c24f65: mov rdx, r8
    rdx = v10723;

    // 0x180c24f68: sub rdx, rdi
    rdx = t340;

    // 0x180c24f6b: sub rdx, rcx
    rdx = t341;

    // 0x180c24f72: sub rsi, rcx
    rsi = t342;

    // 0x180c24f75: sub rsi, rdx
    rsi = v10870;

    // 0x180c24f78: mov r8, rdx
    r8 = v10866;

    // 0x180c24f85: add rdx, rsi
    rdx = t343;

    // 0x180c24f88: add r10, rdi
    r10 = v10838;

    // 0x180c24f8b: add r10, rcx
    r10 = t344;

    // 0x180c24f8e: add r10, r8
    r10 = v10906;

    // 0x180c24f91: imul rdx, r12
    rdx = t345;

    // 0x180c24f95: mov rcx, rbx
    rcx = v10813;

    // 0x180c24f98: xor cl, 0x9f
    rcx = t346;

    // 0x180c24f9b: add cl, 0xa1
    rcx = t347;

    // 0x180c24fa8: mov r13, qword ptr [rbp - 0x70]
    r13 = v6641;

    // 0x180c24fac: mov rdi, r13
    rdi = v10945;

    // 0x180c24fb3: add rdi, r9
    rdi = v10553;

    // 0x180c24fb6: mov r8, r9
    r8 = v10553;

    // 0x180c24fbc: mov rbx, qword ptr [rbp - 0x68]
    rbx = v7074;

    // 0x180c24fc3: add r10, rdx
    r10 = t348;

    // 0x180c24fcd: sub rbx, r8
    rbx = v10972;

    // 0x180c24fd8: mov r12, qword ptr [rbp - 0x118]
    r12 = v6602;

    // 0x180c24fdf: sub r12, rdx
    r12 = v11012;

    // 0x180c24fec: mov r9, qword ptr [rbp - 0x30]
    r9 = v6990;

    // 0x180c24ff0: imul rax, r9
    rax = v11022;

    // 0x180c24ffe: imul rcx, r9
    rcx = v11030;

    // 0x180c25002: imul r9, r12
    r9 = v11014;

    // 0x180c25006: mov r11, qword ptr [rbp - 0x60]
    r11 = v6336;

    // 0x180c2500a: sub r11, rdx
    r11 = v11040;

    // 0x180c2500d: sub r11, r9
    r11 = t349;

    // 0x180c25010: mov r15, qword ptr [rbp - 0x28]
    r15 = v9081;

    // 0x180c25014: imul r11, r15
    r11 = t350;

    // 0x180c25018: sub r12, r9
    r12 = t351;

    // 0x180c2501b: sub r12, r11
    r12 = t352;

    // 0x180c2501e: mov r10, qword ptr [rbp - 0x120]
    r10 = v6615;

    // 0x180c25025: sub r10, rdx
    r10 = v11080;

    // 0x180c25028: sub r10, r9
    r10 = t353;

    // 0x180c2502b: add r9, r8
    r9 = v11036;

    // 0x180c2502e: add r9, rbx
    r9 = v11098;

    // 0x180c25031: mov rbx, qword ptr [rbp - 0x20]
    rbx = v9193;

    // 0x180c25039: sub r10, r12
    r10 = v11090;

    // 0x180c2503c: sub r10, r11
    r10 = t354;

    // 0x180c2503f: add r9, r11
    r9 = t355;

    // 0x180c25042: add r9, r12
    r9 = v11136;

    // 0x180c25045: mov r11, qword ptr [rbp - 0x50]
    r11 = v10446;

    // 0x180c25049: imul r10, r11
    r10 = t356;

    // 0x180c2504d: add r9, r10
    r9 = t357;

    // 0x180c25057: mov rdx, qword ptr [rbp - 0x128]
    rdx = v6628;

    // 0x180c2505e: mov r8, qword ptr [rbp - 0xc0]
    r8 = v8736;

    // 0x180c25065: sub r8, rdx
    r8 = t358;

    // 0x180c25068: imul r8, r11
    r8 = t359;

    // 0x180c2506c: add r8, rdx
    r8 = t360;

    // 0x180c2508f: add rdx, rdi
    rdx = v11229;

    // 0x180c25092: sub rsi, rdi
    rsi = v11225;

    // 0x180c25095: or r11, rbx
    r11 = v11152;

    // 0x180c2509c: add rsi, rdx
    rsi = v11233;

    // 0x180c250b0: add rdx, qword ptr [rbp - 0x80]
    rdx = t361;

    // 0x180c250b4: add rdx, qword ptr [rbp - 0xc8]
    rdx = t362;

    // 0x180c250d6: imul rdx, r15
    rdx = t363;

    // 0x180c250da: sub rcx, rdx
    rcx = t364;

    // 0x180c250e7: add rsi, rcx
    rsi = t365;

    // 0x180c250ee: sub rcx, rsi
    rcx = v11330;

    // 0x180c250fb: add rdi, rcx
    rdi = t366;

    // 0x180c250fe: imul rdi, qword ptr [rbp - 8]
    rdi = t367;

    // 0x180c25103: sub rcx, rdi
    rcx = t368;

    // 0x180c25110: add r8, rcx
    r8 = t369;

    // 0x180c2511b: add rdx, rax
    rdx = t370;

    // 0x180c2511e: add rdx, rsi
    rdx = v11396;

    // 0x180c25121: add rdx, rdi
    rdx = t371;

    // 0x180c25124: add rdx, r8
    rdx = v11412;

    // 0x180c25127: add rdx, qword ptr [rbp - 0x10]
    rdx = t372;

    // 0x180c25135: add rax, rdx
    rax = t373;

    // 0x180c25138: mov r12, r14
    r12 = v10465;

    // 0x180c25142: pop rbp
    rbp = v6253;

    // 0x18039607b: mov rsp, r12
    rsp = v11446;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v10457;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v10612;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v10979;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v5778;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v11158;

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
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v11193;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v11260;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180019c50: mov r15, r8
    r15 = v11480;

    // 0x180019c53: mov rbp, rdx
    rbp = v11490;

    // 0x180019c56: mov rsi, rcx
    rsi = v11488;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v9002;

    // 0x180019c6b: mov rdi, r9
    rdi = v11502;

    // 0x180019c6e: imul rdi, rdx
    rdi = t374;

    // 0x180019c72: mov r8, rdi
    r8 = v11668;

    // 0x180019c75: shr r8, 0x20
    r8 = t375;

    // 0x180019c79: mov rcx, rdi
    rcx = v11668;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t376;

    // 0x180019c80: shr r8, cl
    r8 = t377;

    // 0x180019c8c: mov r12, qword ptr [r15 + 8]
    r12 = 0x0;

    // 0x180019c94: mov rcx, rax
    rcx = v11707;

    // 0x180019c97: sub rcx, r12
    rcx = v11709;

    // 0x180019ca3: xor rdi, r8
    rdi = t378;

    // 0x180019ca6: imul rdi, rdx
    rdi = t379;

    // 0x180019caa: xor rdi, r9
    rdi = t380;

    // 0x180019cb2: mov r13, qword ptr [r15]
    r13 = 0x0;

    // 0x180019cb5: mov rcx, r12
    rcx = v11705;

    // 0x180019cb8: sub rcx, r13
    rcx = v11759;

    // 0x180019cc0: lea r8, [rcx + r14]
    r8 = v11662;

    // 0x180019cc4: sub rax, r13
    rax = v11707;

    // 0x180019cd1: imul rcx, rdi
    rcx = t381;

    // 0x180019cdf: xor r15, rcx
    r15 = t382;

    // 0x180019ce7: mov rbp, rax
    rbp = v11782;

    // 0x180019cea: mov ecx, r15d
    rcx = t383;

    // 0x180019cfa: imul rcx, rdi
    rcx = t384;

    // 0x180019d08: xor rdx, rcx
    rdx = t385;

    // 0x180019d0b: mov rcx, rdx
    rcx = v11836;

    // 0x180019d0e: xor rcx, rbp
    rcx = v11843;

    // 0x180019d11: add rbp, rax
    rbp = v11782;

    // 0x180019d1c: cmovbe rbp, r8
    rbp = t386;

    // 0x180019d23: cmova rbp, rdx
    rbp = t387;

    // 0x180019d31: imul rax, rdi
    rax = t388;

    // 0x180019d44: xor rcx, r9
    rcx = t389;

    // 0x180019d47: xor rcx, rax
    rcx = t390;

    // 0x180019d54: imul rax, rdi
    rax = t391;

    // 0x180019d5f: sub r8, rax
    r8 = t392;

    // 0x180019d62: mov rdx, rbp
    rdx = v11889;

    // 0x180019d65: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t393;
    *(uint8_t*)0x7fff001fee4e = t394;
    *(uint8_t*)0x7fff001fee4d = t395;
    *(uint8_t*)0x7fff001fee4c = t396;
    *(uint8_t*)0x7fff001fee4b = t397;
    *(uint8_t*)0x7fff001fee4a = t398;
    *(uint8_t*)0x7fff001fee49 = t399;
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
    *(uint8_t*)0x7fff001fee7f = t400;
    *(uint8_t*)0x7fff001fee7e = t401;
    *(uint8_t*)0x7fff001fee7d = t402;
    *(uint8_t*)0x7fff001fee7c = t403;
    *(uint8_t*)0x7fff001fee7b = t404;
    *(uint8_t*)0x7fff001fee7a = t405;
    *(uint8_t*)0x7fff001fee79 = t406;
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
    *(uint8_t*)0x7fff001fee27 = t407;
    *(uint8_t*)0x7fff001fee26 = t408;
    *(uint8_t*)0x7fff001fee25 = t409;
    *(uint8_t*)0x7fff001fee24 = t410;
    *(uint8_t*)0x7fff001fee23 = t411;
    *(uint8_t*)0x7fff001fee22 = t412;
    *(uint8_t*)0x7fff001fee21 = t413;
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
    *(uint8_t*)0x7fff001feebf = t414;
    *(uint8_t*)0x7fff001feebe = t415;
    *(uint8_t*)0x7fff001feebd = t416;
    *(uint8_t*)0x7fff001feebc = t417;
    *(uint8_t*)0x7fff001feebb = t418;
    *(uint8_t*)0x7fff001feeba = t419;
    *(uint8_t*)0x7fff001feeb9 = t420;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t421;
    *(uint8_t*)0x7fff001feec6 = t422;
    *(uint8_t*)0x7fff001feec5 = t423;
    *(uint8_t*)0x7fff001feec4 = t424;
    *(uint8_t*)0x7fff001feec3 = t425;
    *(uint8_t*)0x7fff001feec2 = t426;
    *(uint8_t*)0x7fff001feec1 = t427;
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
    *(uint8_t*)0x7fff001feee7 = t428;
    *(uint8_t*)0x7fff001feee6 = t429;
    *(uint8_t*)0x7fff001feee5 = t430;
    *(uint8_t*)0x7fff001feee4 = t431;
    *(uint8_t*)0x7fff001feee3 = t432;
    *(uint8_t*)0x7fff001feee2 = t433;
    *(uint8_t*)0x7fff001feee1 = t434;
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
    *(uint8_t*)0x7fff001feeff = t435;
    *(uint8_t*)0x7fff001feefe = t436;
    *(uint8_t*)0x7fff001feefd = t437;
    *(uint8_t*)0x7fff001feefc = t438;
    *(uint8_t*)0x7fff001feefb = t439;
    *(uint8_t*)0x7fff001feefa = t440;
    *(uint8_t*)0x7fff001feef9 = t441;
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
    *(uint8_t*)0x7fff001fef0f = t442;
    *(uint8_t*)0x7fff001fef0e = t443;
    *(uint8_t*)0x7fff001fef0d = t444;
    *(uint8_t*)0x7fff001fef0c = t445;
    *(uint8_t*)0x7fff001fef0b = t446;
    *(uint8_t*)0x7fff001fef0a = t447;
    *(uint8_t*)0x7fff001fef09 = t448;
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
    *(uint8_t*)0x7fff001fef37 = t449;
    *(uint8_t*)0x7fff001fef36 = t450;
    *(uint8_t*)0x7fff001fef35 = t451;
    *(uint8_t*)0x7fff001fef34 = t452;
    *(uint8_t*)0x7fff001fef33 = t453;
    *(uint8_t*)0x7fff001fef32 = t454;
    *(uint8_t*)0x7fff001fef31 = t455;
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
    *(uint8_t*)0x7fff001fef67 = t456;
    *(uint8_t*)0x7fff001fef66 = t457;
    *(uint8_t*)0x7fff001fef65 = t458;
    *(uint8_t*)0x7fff001fef64 = t459;
    *(uint8_t*)0x7fff001fef63 = t460;
    *(uint8_t*)0x7fff001fef62 = t461;
    *(uint8_t*)0x7fff001fef61 = t462;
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
    *(uint8_t*)0x7fff001fef7f = t463;
    *(uint8_t*)0x7fff001fef7e = t464;
    *(uint8_t*)0x7fff001fef7d = t465;
    *(uint8_t*)0x7fff001fef7c = t466;
    *(uint8_t*)0x7fff001fef7b = t467;
    *(uint8_t*)0x7fff001fef7a = t468;
    *(uint8_t*)0x7fff001fef79 = t469;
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
    *(uint8_t*)0x7fff001fefbf = t470;
    *(uint8_t*)0x7fff001fefbe = t471;
    *(uint8_t*)0x7fff001fefbd = t472;
    *(uint8_t*)0x7fff001fefbc = t473;
    *(uint8_t*)0x7fff001fefbb = t474;
    *(uint8_t*)0x7fff001fefba = t475;
    *(uint8_t*)0x7fff001fefb9 = t476;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803ef7b0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1808b63d1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1808b63df: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1808b63f4: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x18083b2cd: push rbp
    *(uint8_t*)0x7fff001fee37 = t470;
    *(uint8_t*)0x7fff001fee36 = t471;
    *(uint8_t*)0x7fff001fee35 = t472;
    *(uint8_t*)0x7fff001fee34 = t473;
    *(uint8_t*)0x7fff001fee33 = t474;
    *(uint8_t*)0x7fff001fee32 = t475;
    *(uint8_t*)0x7fff001fee31 = t476;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18083b31f: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x34526be525f5abbc;

    // 0x18083b326: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v2865;

    // 0x18083b336: cmp r13, rdi
    *(bytes<0>*)<sym> = 0x7b8066d9b8f69226;

    // 0x18083b33c: mov dword ptr [rbp - 0x10], edx
    *(uint32_t*)0x7fff001fee20 = 0x1;

    // 0x18083b349: cmp r13, rdi
    *(bytes<0>*)<sym> = 0x7b8066d9b8f69225;

    // 0x18083b370: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v2807;

    // 0x18083b39b: mov ebx, r15d
    *(bytes<0>*)<sym> = t477;

    // 0x18083b39e: and ebx, esi
    *(bytes<0>*)<sym> = t478;

    // 0x18083b3a0: lea edi, [r15 + 8]
    *(bytes<0>*)<sym> = t479;

    // 0x18083b3a4: and edi, esi
    *(bytes<0>*)<sym> = t480;

    // 0x18083b3ac: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = t481;
    *(uint8_t*)0x7fff001fee0e = t482;
    *(uint8_t*)0x7fff001fee0d = t483;
    *(uint8_t*)0x7fff001fee0c = t484;
    *(uint8_t*)0x7fff001fee0b = t485;
    *(uint8_t*)0x7fff001fee0a = t486;
    *(uint8_t*)0x7fff001fee09 = t487;
    *(uint64_t*)0x7fff001fee08 = v2989;

    // 0x18083b3b4: mov r15d, r14d
    *(bytes<0>*)<sym> = t488;

    // 0x18083b3b7: and r15d, esi
    *(bytes<0>*)<sym> = t489;

    // 0x18083b3ba: cmp edi, ebx
    *(bytes<0>*)<sym> = t490;

    // 0x18083b3bc: adc r14d, 0
    *(bytes<0>*)<sym> = t491;

    // 0x18083b3ca: and ebx, esi
    *(bytes<0>*)<sym> = t492;

    // 0x18083b3d3: cmp ebx, r15d
    *(bytes<0>*)<sym> = t493;

    // 0x18083b3da: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v3126;

    // 0x18083b3e3: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t494;
    *(uint8_t*)0x7fff001fed6e = t495;
    *(uint8_t*)0x7fff001fed6d = t496;
    *(uint8_t*)0x7fff001fed6c = t497;
    *(uint8_t*)0x7fff001fed6b = t498;
    *(uint8_t*)0x7fff001fed6a = t499;
    *(uint8_t*)0x7fff001fed69 = t500;
    *(uint64_t*)0x7fff001fed68 = v3139;

    // 0x18083b3ef: mov qword ptr [rbp - 0xf8], rbx
    *(uint64_t*)0x7fff001fed38 = v3152;

    // 0x18083b3fb: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t501;
    *(uint8_t*)0x7fff001fee06 = t502;
    *(uint8_t*)0x7fff001fee05 = t503;
    *(uint8_t*)0x7fff001fee04 = t504;
    *(uint8_t*)0x7fff001fee03 = t505;
    *(uint8_t*)0x7fff001fee02 = t506;
    *(uint8_t*)0x7fff001fee01 = t507;
    *(uint64_t*)0x7fff001fee00 = v3165;

    // 0x18083b407: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = t508;
    *(uint8_t*)0x7fff001fed66 = t509;
    *(uint8_t*)0x7fff001fed65 = t510;
    *(uint8_t*)0x7fff001fed64 = t511;
    *(uint8_t*)0x7fff001fed63 = t512;
    *(uint8_t*)0x7fff001fed62 = t513;
    *(uint8_t*)0x7fff001fed61 = t514;
    *(uint64_t*)0x7fff001fed60 = v3178;

    // 0x18083b416: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = t515;
    *(uint8_t*)0x7fff001fed56 = t516;
    *(uint8_t*)0x7fff001fed55 = t517;
    *(uint8_t*)0x7fff001fed54 = t518;
    *(uint8_t*)0x7fff001fed53 = t519;
    *(uint8_t*)0x7fff001fed52 = t520;
    *(uint8_t*)0x7fff001fed51 = t521;
    *(uint64_t*)0x7fff001fed50 = v3191;

    // 0x18083b425: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = t522;
    *(uint8_t*)0x7fff001fed4e = t523;
    *(uint8_t*)0x7fff001fed4d = t524;
    *(uint8_t*)0x7fff001fed4c = t525;
    *(uint8_t*)0x7fff001fed4b = t526;
    *(uint8_t*)0x7fff001fed4a = t527;
    *(uint8_t*)0x7fff001fed49 = t528;
    *(uint64_t*)0x7fff001fed48 = v3204;

    // 0x18083b434: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t529;
    *(uint8_t*)0x7fff001fedfe = t530;
    *(uint8_t*)0x7fff001fedfd = t531;
    *(uint8_t*)0x7fff001fedfc = t532;
    *(uint8_t*)0x7fff001fedfb = t533;
    *(uint8_t*)0x7fff001fedfa = t534;
    *(uint8_t*)0x7fff001fedf9 = t535;
    *(uint64_t*)0x7fff001fedf8 = v3217;

    // 0x18083b440: mov qword ptr [rbp - 0xf0], rbx
    *(uint64_t*)0x7fff001fed40 = v3230;

    // 0x18083b44f: mov qword ptr [rbp - 0xd8], rbx
    *(uint64_t*)0x7fff001fed58 = v3243;

    // 0x18083b476: movzx ebx, r14b
    *(bytes<0>*)<sym> = t536;
    *(bytes<0>*)<sym> = t537;

    // 0x18083b4c3: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v3352;

    // 0x18083b4ed: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v3382;

    // 0x18083b4fa: cmp ebx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18083b502: test r15d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18083b52d: cmp r11d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18083b534: test r15d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18083b545: test r8d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18083b56d: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v3645;

    // 0x18083b69c: cmp r11, rcx
    *(bytes<0>*)<sym> = t538;

    // 0x18083b6a8: and r14d, ebx
    *(bytes<0>*)<sym> = t539;

    // 0x18083b764: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v4220;

    // 0x18083b786: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v4260;

    // 0x18083b79a: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v4011;

    // 0x18083b7d8: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v4365;

    // 0x18083b800: mov qword ptr [rbp - 0x90], r12
    *(uint64_t*)0x7fff001feda0 = v2673;

    // 0x18083b81b: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v4440;

    // 0x18083b829: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v4471;

    // 0x18083b837: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t540;
    *(uint8_t*)0x7fff001fee26 = t541;
    *(uint8_t*)0x7fff001fee25 = t542;
    *(uint8_t*)0x7fff001fee24 = t543;
    *(uint8_t*)0x7fff001fee23 = t544;
    *(uint8_t*)0x7fff001fee22 = t545;
    *(uint8_t*)0x7fff001fee21 = t546;
    *(uint64_t*)0x7fff001fee20 = v4491;

    // 0x18083b93c: mov qword ptr [rbp - 0x70], rbx
    *(uint64_t*)0x7fff001fedc0 = v4799;

    // 0x18083b96f: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v4860;

    // 0x18083b980: and r13d, esi
    *(bytes<0>*)<sym> = t547;

    // 0x18083b983: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = t548;
    *(uint8_t*)0x7fff001fee1e = t549;
    *(uint8_t*)0x7fff001fee1d = t550;
    *(uint8_t*)0x7fff001fee1c = t551;
    *(uint8_t*)0x7fff001fee1b = t552;
    *(uint8_t*)0x7fff001fee1a = t553;
    *(uint8_t*)0x7fff001fee19 = t554;
    *(uint64_t*)0x7fff001fee18 = v4894;

    // 0x18083b9b9: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = t555;
    *(uint8_t*)0x7fff001fedd6 = t556;
    *(uint8_t*)0x7fff001fedd5 = t557;
    *(uint8_t*)0x7fff001fedd4 = t558;
    *(uint8_t*)0x7fff001fedd3 = t559;
    *(uint8_t*)0x7fff001fedd2 = t560;
    *(uint8_t*)0x7fff001fedd1 = t561;
    *(uint64_t*)0x7fff001fedd0 = v4858;

    // 0x18083b9c3: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = t562;
    *(uint8_t*)0x7fff001fedde = t563;
    *(uint8_t*)0x7fff001feddd = t564;
    *(uint8_t*)0x7fff001feddc = t565;
    *(uint8_t*)0x7fff001feddb = t566;
    *(uint8_t*)0x7fff001fedda = t567;
    *(uint8_t*)0x7fff001fedd9 = t568;
    *(uint64_t*)0x7fff001fedd8 = v4873;

    // 0x18083b9e5: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xfbe45af69be1e9d8;

    // 0x18083ba1c: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t569;
    *(uint8_t*)0x7fff001fedce = t570;
    *(uint8_t*)0x7fff001fedcd = t571;
    *(uint8_t*)0x7fff001fedcc = t572;
    *(uint8_t*)0x7fff001fedcb = t573;
    *(uint8_t*)0x7fff001fedca = t574;
    *(uint8_t*)0x7fff001fedc9 = t575;
    *(uint64_t*)0x7fff001fedc8 = v5082;

    // 0x18083baba: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v5269;

    // 0x18083bb05: mov qword ptr [rcx + r12], r13
    *(uint64_t*)0x7fff001fed30 = v5339;

    // 0x18083bb23: cmp rdi, rax
    *(bytes<0>*)<sym> = t576;

    // 0x18083bbfe: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t577;
    *(uint8_t*)0x7fff001fee46 = t578;
    *(uint8_t*)0x7fff001fee45 = t579;
    *(uint8_t*)0x7fff001fee44 = t580;
    *(uint8_t*)0x7fff001fee43 = t581;
    *(uint8_t*)0x7fff001fee42 = t582;
    *(uint8_t*)0x7fff001fee41 = t583;
    *(uint64_t*)0x7fff001fee40 = v5551;

    // 0x18083bc02: mov qword ptr [r12 + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t584;
    *(uint8_t*)0x7fff001fee7e = t585;
    *(uint8_t*)0x7fff001fee7d = t586;
    *(uint8_t*)0x7fff001fee7c = t587;
    *(uint8_t*)0x7fff001fee7b = t588;
    *(uint8_t*)0x7fff001fee7a = t589;
    *(uint8_t*)0x7fff001fee79 = t590;
    *(uint64_t*)0x7fff001fee78 = v5660;

    // 0x18083bc1c: mov qword ptr [r12 + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t591;
    *(uint8_t*)0x7fff001feebe = t592;
    *(uint8_t*)0x7fff001feebd = t593;
    *(uint8_t*)0x7fff001feebc = t594;
    *(uint8_t*)0x7fff001feebb = t595;
    *(uint8_t*)0x7fff001feeba = t596;
    *(uint8_t*)0x7fff001feeb9 = t597;
    *(uint64_t*)0x7fff001feeb8 = v5708;

    // 0x18083bc39: mov qword ptr [r12 + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t598;
    *(uint8_t*)0x7fff001feec6 = t599;
    *(uint8_t*)0x7fff001feec5 = t600;
    *(uint8_t*)0x7fff001feec4 = t601;
    *(uint8_t*)0x7fff001feec3 = t602;
    *(uint8_t*)0x7fff001feec2 = t603;
    *(uint8_t*)0x7fff001feec1 = t604;
    *(uint64_t*)0x7fff001feec0 = v5743;

    // 0x18083bc59: mov qword ptr [r12 + 0xa0], r8
    *(uint8_t*)0x7fff001feee7 = t605;
    *(uint8_t*)0x7fff001feee6 = t606;
    *(uint8_t*)0x7fff001feee5 = t607;
    *(uint8_t*)0x7fff001feee4 = t608;
    *(uint8_t*)0x7fff001feee3 = t609;
    *(uint8_t*)0x7fff001feee2 = t610;
    *(uint8_t*)0x7fff001feee1 = t611;
    *(uint64_t*)0x7fff001feee0 = v5778;

    // 0x18083bc80: mov qword ptr [r12 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t612;
    *(uint8_t*)0x7fff001fef0e = t613;
    *(uint8_t*)0x7fff001fef0d = t614;
    *(uint8_t*)0x7fff001fef0c = t615;
    *(uint8_t*)0x7fff001fef0b = t616;
    *(uint8_t*)0x7fff001fef0a = t617;
    *(uint8_t*)0x7fff001fef09 = t618;
    *(uint64_t*)0x7fff001fef08 = v5829;

    // 0x18083bcc9: mov qword ptr [r12 + 0x170], rdx
    *(uint64_t*)0x7fff001fefb0 = v5920;

    // 0x18083bd42: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t619;
    *(uint8_t*)0x7fff001fefde = t620;
    *(uint8_t*)0x7fff001fefdd = t621;
    *(uint8_t*)0x7fff001fefdc = t622;
    *(uint8_t*)0x7fff001fefdb = t623;
    *(uint8_t*)0x7fff001fefda = t624;
    *(uint8_t*)0x7fff001fefd9 = t625;
    *(uint64_t*)0x7fff001fefd8 = v6060;

    // 0x18083bd62: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t626;
    *(uint8_t*)0x7fff001fefe6 = t627;
    *(uint8_t*)0x7fff001fefe5 = t628;
    *(uint8_t*)0x7fff001fefe4 = t629;
    *(uint8_t*)0x7fff001fefe3 = t630;
    *(uint8_t*)0x7fff001fefe2 = t631;
    *(uint8_t*)0x7fff001fefe1 = t632;
    *(uint64_t*)0x7fff001fefe0 = v6091;

    // 0x180c24140: push rbp
    *(uint8_t*)0x7fff001fee37 = t633;
    *(uint8_t*)0x7fff001fee36 = t634;
    *(uint8_t*)0x7fff001fee35 = t635;
    *(uint8_t*)0x7fff001fee34 = t636;
    *(uint8_t*)0x7fff001fee33 = t637;
    *(uint8_t*)0x7fff001fee32 = t638;
    *(uint8_t*)0x7fff001fee31 = t639;
    *(uint64_t*)0x7fff001fee30 = v6253;

    // 0x180c2414f: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t640;
    *(uint8_t*)0x7fff001fedb6 = t641;
    *(uint8_t*)0x7fff001fedb5 = t642;
    *(uint8_t*)0x7fff001fedb4 = t643;
    *(uint8_t*)0x7fff001fedb3 = t644;
    *(uint8_t*)0x7fff001fedb2 = t645;
    *(uint8_t*)0x7fff001fedb1 = t646;
    *(uint64_t*)0x7fff001fedb0 = v6280;

    // 0x180c24174: cmp r10, rax
    *(bytes<0>*)<sym> = t647;

    // 0x180c2417d: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v6321;

    // 0x180c24186: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t648;
    *(uint8_t*)0x7fff001fedd6 = t649;
    *(uint8_t*)0x7fff001fedd5 = t650;
    *(uint8_t*)0x7fff001fedd4 = t651;
    *(uint8_t*)0x7fff001fedd3 = t652;
    *(uint8_t*)0x7fff001fedd2 = t653;
    *(uint8_t*)0x7fff001fedd1 = t654;
    *(uint64_t*)0x7fff001fedd0 = v6336;

    // 0x180c241b7: cmp r10, rdx
    *(bytes<0>*)<sym> = t655;

    // 0x180c241c1: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v6397;

    // 0x180c241d7: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v6416;

    // 0x180c241f6: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t656;
    *(uint8_t*)0x7fff001fede6 = t657;
    *(uint8_t*)0x7fff001fede5 = t658;
    *(uint8_t*)0x7fff001fede4 = t659;
    *(uint8_t*)0x7fff001fede3 = t660;
    *(uint8_t*)0x7fff001fede2 = t661;
    *(uint8_t*)0x7fff001fede1 = t662;
    *(uint64_t*)0x7fff001fede0 = v6463;

    // 0x180c24200: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xf0;
    *(uint64_t*)0x7fff001fedd8 = v6412;

    // 0x180c2420c: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x7f;
    *(uint8_t*)0x7fff001fed02 = 0xff;
    *(uint8_t*)0x7fff001fed01 = 0xb6;
    *(uint64_t*)0x7fff001fed00 = v6505;

    // 0x180c2422a: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t663;
    *(uint8_t*)0x7fff001fed36 = t664;
    *(uint8_t*)0x7fff001fed35 = t665;
    *(uint8_t*)0x7fff001fed34 = t666;
    *(uint8_t*)0x7fff001fed33 = t667;
    *(uint8_t*)0x7fff001fed32 = t668;
    *(uint8_t*)0x7fff001fed31 = t669;
    *(uint64_t*)0x7fff001fed30 = v6532;

    // 0x180c24236: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t670;
    *(uint8_t*)0x7fff001fed3e = t671;
    *(uint8_t*)0x7fff001fed3d = t672;
    *(uint8_t*)0x7fff001fed3c = t673;
    *(uint8_t*)0x7fff001fed3b = t674;
    *(uint8_t*)0x7fff001fed3a = t675;
    *(uint8_t*)0x7fff001fed39 = t676;
    *(uint64_t*)0x7fff001fed38 = v6550;

    // 0x180c24245: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t677;
    *(uint8_t*)0x7fff001fed26 = t678;
    *(uint8_t*)0x7fff001fed25 = t679;
    *(uint8_t*)0x7fff001fed24 = t680;
    *(uint8_t*)0x7fff001fed23 = t681;
    *(uint8_t*)0x7fff001fed22 = t682;
    *(uint8_t*)0x7fff001fed21 = t683;
    *(uint64_t*)0x7fff001fed20 = v6563;

    // 0x180c24254: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t684;
    *(uint8_t*)0x7fff001fed46 = t685;
    *(uint8_t*)0x7fff001fed45 = t686;
    *(uint8_t*)0x7fff001fed44 = t687;
    *(uint8_t*)0x7fff001fed43 = t688;
    *(uint8_t*)0x7fff001fed42 = t689;
    *(uint8_t*)0x7fff001fed41 = t690;
    *(uint64_t*)0x7fff001fed40 = v6576;

    // 0x180c24263: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t691;
    *(uint8_t*)0x7fff001fed2e = t692;
    *(uint8_t*)0x7fff001fed2d = t693;
    *(uint8_t*)0x7fff001fed2c = t694;
    *(uint8_t*)0x7fff001fed2b = t695;
    *(uint8_t*)0x7fff001fed2a = t696;
    *(uint8_t*)0x7fff001fed29 = t697;
    *(uint64_t*)0x7fff001fed28 = v6589;

    // 0x180c24272: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t698;
    *(uint8_t*)0x7fff001fed1e = t699;
    *(uint8_t*)0x7fff001fed1d = t700;
    *(uint8_t*)0x7fff001fed1c = t701;
    *(uint8_t*)0x7fff001fed1b = t702;
    *(uint8_t*)0x7fff001fed1a = t703;
    *(uint8_t*)0x7fff001fed19 = t704;
    *(uint64_t*)0x7fff001fed18 = v6602;

    // 0x180c24281: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t705;
    *(uint8_t*)0x7fff001fed16 = t706;
    *(uint8_t*)0x7fff001fed15 = t707;
    *(uint8_t*)0x7fff001fed14 = t708;
    *(uint8_t*)0x7fff001fed13 = t709;
    *(uint8_t*)0x7fff001fed12 = t710;
    *(uint8_t*)0x7fff001fed11 = t711;
    *(uint64_t*)0x7fff001fed10 = v6615;

    // 0x180c24290: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t712;
    *(uint8_t*)0x7fff001fed0e = t713;
    *(uint8_t*)0x7fff001fed0d = t714;
    *(uint8_t*)0x7fff001fed0c = t715;
    *(uint8_t*)0x7fff001fed0b = t716;
    *(uint8_t*)0x7fff001fed0a = t717;
    *(uint8_t*)0x7fff001fed09 = t718;
    *(uint64_t*)0x7fff001fed08 = v6628;

    // 0x180c2429f: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6641;

    // 0x180c24351: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v6769;

    // 0x180c2436f: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t719;
    *(uint8_t*)0x7fff001fedfe = t720;
    *(uint8_t*)0x7fff001fedfd = t721;
    *(uint8_t*)0x7fff001fedfc = t722;
    *(uint8_t*)0x7fff001fedfb = t723;
    *(uint8_t*)0x7fff001fedfa = t724;
    *(uint8_t*)0x7fff001fedf9 = t725;
    *(uint64_t*)0x7fff001fedf8 = v6293;

    // 0x180c243ce: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c243db: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6990;

    // 0x180c243ec: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t726;
    *(uint8_t*)0x7fff001fedbe = t727;
    *(uint8_t*)0x7fff001fedbd = t728;
    *(uint8_t*)0x7fff001fedbc = t729;
    *(uint8_t*)0x7fff001fedbb = t730;
    *(uint8_t*)0x7fff001fedba = t731;
    *(uint8_t*)0x7fff001fedb9 = t732;
    *(uint64_t*)0x7fff001fedb8 = v7010;

    // 0x180c243f0: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v5668;

    // 0x180c2440f: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t733;
    *(uint8_t*)0x7fff001fedee = t734;
    *(uint8_t*)0x7fff001feded = t735;
    *(uint8_t*)0x7fff001fedec = t736;
    *(uint8_t*)0x7fff001fedeb = t737;
    *(uint8_t*)0x7fff001fedea = t738;
    *(uint8_t*)0x7fff001fede9 = t739;
    *(uint64_t*)0x7fff001fede8 = v7059;

    // 0x180c24430: cmp rax, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180c2443b: mov dword ptr [rbp - 0x40], r13d
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x180c2444a: cmp rax, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c2455e: mov r15d, ecx
    *(bytes<0>*)<sym> = t740;

    // 0x180c24565: mov ecx, r15d
    *(bytes<0>*)<sym> = t741;

    // 0x180c2458d: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v7555;

    // 0x180c245e2: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c2461e: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v7697;

    // 0x180c2462b: cmp rcx, rsi
    *(bytes<0>*)<sym> = v7759;

    // 0x180c24632: cmp rsi, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180c24648: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c24660: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v7857;

    // 0x180c2466a: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7074;

    // 0x180c24671: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7889;

    // 0x180c24677: cmp rdx, rsi
    *(bytes<0>*)<sym> = v7710;

    // 0x180c2467e: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v7922;

    // 0x180c24689: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v7935;

    // 0x180c2469b: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7968;

    // 0x180c247a8: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v8309;

    // 0x180c247d9: cmp rdx, rsi
    *(bytes<0>*)<sym> = t742;

    // 0x180c247dc: adc edi, 0
    *(bytes<0>*)<sym> = t743;

    // 0x180c247f4: lea eax, [r8 + 8]
    *(bytes<0>*)<sym> = t744;

    // 0x180c247f8: and eax, 0x1fffffff
    *(bytes<0>*)<sym> = t745;

    // 0x180c24809: cmp eax, 8
    *(bytes<0>*)<sym> = t746;

    // 0x180c24810: add edi, esi
    *(bytes<0>*)<sym> = t747;

    // 0x180c24823: test edi, 0x1fffffff
    *(bytes<0>*)<sym> = t748;

    // 0x180c2483f: movzx eax, sil
    *(bytes<0>*)<sym> = t749;
    *(bytes<0>*)<sym> = t750;

    // 0x180c2485f: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8573;

    // 0x180c248a9: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t751;
    *(uint8_t*)0x7fff001fed96 = t752;
    *(uint8_t*)0x7fff001fed95 = t753;
    *(uint8_t*)0x7fff001fed94 = t754;
    *(uint8_t*)0x7fff001fed93 = t755;
    *(uint8_t*)0x7fff001fed92 = t756;
    *(uint8_t*)0x7fff001fed91 = t757;
    *(uint64_t*)0x7fff001fed90 = v8648;

    // 0x180c248ff: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = t758;
    *(uint8_t*)0x7fff001fed76 = t759;
    *(uint8_t*)0x7fff001fed75 = t760;
    *(uint8_t*)0x7fff001fed74 = t761;
    *(uint8_t*)0x7fff001fed73 = t762;
    *(uint8_t*)0x7fff001fed72 = t763;
    *(uint8_t*)0x7fff001fed71 = t764;
    *(uint64_t*)0x7fff001fed70 = v8736;

    // 0x180c2493d: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x7d;
    *(uint8_t*)0x7fff001fed6e = 0x92;
    *(uint8_t*)0x7fff001fed6d = 0x4c;
    *(uint8_t*)0x7fff001fed6c = 0x45;
    *(uint8_t*)0x7fff001fed6b = 0x76;
    *(uint8_t*)0x7fff001fed6a = 0xd6;
    *(uint8_t*)0x7fff001fed69 = 0xf8;
    *(uint64_t*)0x7fff001fed68 = v8808;

    // 0x180c249c7: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = t765;
    *(uint8_t*)0x7fff001feda6 = t766;
    *(uint8_t*)0x7fff001feda5 = t767;
    *(uint8_t*)0x7fff001feda4 = t768;
    *(uint8_t*)0x7fff001feda3 = t769;
    *(uint8_t*)0x7fff001feda2 = t770;
    *(uint8_t*)0x7fff001feda1 = t771;
    *(uint64_t*)0x7fff001feda0 = v8973;

    // 0x180c249ff: and r15d, edx
    *(bytes<0>*)<sym> = t772;

    // 0x180c24a02: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = t773;
    *(uint8_t*)0x7fff001fed9e = t774;
    *(uint8_t*)0x7fff001fed9d = t775;
    *(uint8_t*)0x7fff001fed9c = t776;
    *(uint8_t*)0x7fff001fed9b = t777;
    *(uint8_t*)0x7fff001fed9a = t778;
    *(uint8_t*)0x7fff001fed99 = t779;
    *(uint64_t*)0x7fff001fed98 = v9037;

    // 0x180c24a13: movzx edx, dil
    *(bytes<0>*)<sym> = t780;
    *(bytes<0>*)<sym> = t781;

    // 0x180c24a17: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t782;
    *(uint8_t*)0x7fff001fed8e = t783;
    *(uint8_t*)0x7fff001fed8d = t784;
    *(uint8_t*)0x7fff001fed8c = t785;
    *(uint8_t*)0x7fff001fed8b = t786;
    *(uint8_t*)0x7fff001fed8a = t787;
    *(uint8_t*)0x7fff001fed89 = t788;
    *(uint64_t*)0x7fff001fed88 = v9068;

    // 0x180c24a21: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t789;
    *(uint8_t*)0x7fff001fee0e = t790;
    *(uint8_t*)0x7fff001fee0d = t791;
    *(uint8_t*)0x7fff001fee0c = t792;
    *(uint8_t*)0x7fff001fee0b = t793;
    *(uint8_t*)0x7fff001fee0a = t794;
    *(uint8_t*)0x7fff001fee09 = t795;
    *(uint64_t*)0x7fff001fee08 = v9081;

    // 0x180c24a6b: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x3455129be86b5470;

    // 0x180c24a7e: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v9193;

    // 0x180c24b7e: mov ebx, r9d
    *(bytes<0>*)<sym> = t796;

    // 0x180c24b84: movzx edi, bl
    *(bytes<0>*)<sym> = t797;
    *(bytes<0>*)<sym> = t798;

    // 0x180c24b87: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = t799;
    *(uint8_t*)0x7fff001fee2e = t800;
    *(uint8_t*)0x7fff001fee2d = t801;
    *(uint8_t*)0x7fff001fee2c = t802;
    *(uint8_t*)0x7fff001fee2b = t803;
    *(uint8_t*)0x7fff001fee2a = t804;
    *(uint8_t*)0x7fff001fee29 = t805;
    *(uint64_t*)0x7fff001fee28 = v9510;

    // 0x180c24bd4: cmp r12, rax
    *(bytes<0>*)<sym> = 0xec7f9ab4b80caece;

    // 0x180c24c47: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v9662;

    // 0x180c24c51: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t806;
    *(uint8_t*)0x7fff001fee26 = t807;
    *(uint8_t*)0x7fff001fee25 = t808;
    *(uint8_t*)0x7fff001fee24 = t809;
    *(uint8_t*)0x7fff001fee23 = t810;
    *(uint8_t*)0x7fff001fee22 = t811;
    *(uint8_t*)0x7fff001fee21 = t812;
    *(uint64_t*)0x7fff001fee20 = v9780;

    // 0x180c24c6c: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0xfffffffffffffe01;

    // 0x180c24c7d: cmp rsi, rdx
    *(bytes<0>*)<sym> = v9820;

    // 0x180c24ca8: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xfffffffffffffe01;

    // 0x180c24cb9: cmp rax, rsi
    *(bytes<0>*)<sym> = v9905;

    // 0x180c24db3: mov qword ptr [r11 + rcx], r13
    *(uint8_t*)0x7fff001ff027 = t813;
    *(uint8_t*)0x7fff001ff026 = t814;
    *(uint8_t*)0x7fff001ff025 = t815;
    *(uint8_t*)0x7fff001ff024 = t816;
    *(uint8_t*)0x7fff001ff023 = t817;
    *(uint8_t*)0x7fff001ff022 = t818;
    *(uint8_t*)0x7fff001ff021 = t819;
    *(uint64_t*)0x7fff001ff020 = v9002;

    // 0x180c24dcd: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xae40c5b5593b88ee;

    // 0x180c24e4e: mov qword ptr [r14], rdx
    *(uint8_t*)0x7fff001fee47 = t820;
    *(uint8_t*)0x7fff001fee46 = t821;
    *(uint8_t*)0x7fff001fee45 = t822;
    *(uint8_t*)0x7fff001fee44 = t823;
    *(uint8_t*)0x7fff001fee43 = t824;
    *(uint8_t*)0x7fff001fee42 = t825;
    *(uint8_t*)0x7fff001fee41 = t826;
    *(uint64_t*)0x7fff001fee40 = v10467;

    // 0x180c24e51: mov qword ptr [r14 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t827;
    *(uint8_t*)0x7fff001fee7e = t828;
    *(uint8_t*)0x7fff001fee7d = t829;
    *(uint8_t*)0x7fff001fee7c = t830;
    *(uint8_t*)0x7fff001fee7b = t831;
    *(uint8_t*)0x7fff001fee7a = t832;
    *(uint8_t*)0x7fff001fee79 = t833;
    *(uint64_t*)0x7fff001fee78 = v10457;

    // 0x180c24ea5: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = t834;
    *(uint8_t*)0x7fff001fede6 = t835;
    *(uint8_t*)0x7fff001fede5 = t836;
    *(uint8_t*)0x7fff001fede4 = t837;
    *(uint8_t*)0x7fff001fede3 = t803;
    *(uint8_t*)0x7fff001fede2 = t804;
    *(uint8_t*)0x7fff001fede1 = t805;
    *(uint64_t*)0x7fff001fede0 = v10446;

    // 0x180c24eac: mov qword ptr [r14 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t838;
    *(uint8_t*)0x7fff001feebe = t839;
    *(uint8_t*)0x7fff001feebd = t840;
    *(uint8_t*)0x7fff001feebc = t841;
    *(uint8_t*)0x7fff001feebb = t842;
    *(uint8_t*)0x7fff001feeba = t843;
    *(uint8_t*)0x7fff001feeb9 = t844;
    *(uint64_t*)0x7fff001feeb8 = v10612;

    // 0x180c24ec8: cmp rcx, 0x27
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c24fc6: mov qword ptr [r14 + 0x80], r10
    *(uint8_t*)0x7fff001feec7 = t845;
    *(uint8_t*)0x7fff001feec6 = t846;
    *(uint8_t*)0x7fff001feec5 = t847;
    *(uint8_t*)0x7fff001feec4 = t848;
    *(uint8_t*)0x7fff001feec3 = t849;
    *(uint8_t*)0x7fff001feec2 = t850;
    *(uint8_t*)0x7fff001feec1 = t851;
    *(uint64_t*)0x7fff001feec0 = v10979;

    // 0x180c25050: mov qword ptr [r14 + 0xc8], r9
    *(uint8_t*)0x7fff001fef0f = t852;
    *(uint8_t*)0x7fff001fef0e = t853;
    *(uint8_t*)0x7fff001fef0d = t854;
    *(uint8_t*)0x7fff001fef0c = t855;
    *(uint8_t*)0x7fff001fef0b = t856;
    *(uint8_t*)0x7fff001fef0a = t857;
    *(uint8_t*)0x7fff001fef09 = t858;
    *(uint64_t*)0x7fff001fef08 = v11158;

    // 0x180c2506f: mov qword ptr [r14 + 0x138], r8
    *(uint8_t*)0x7fff001fef7f = t859;
    *(uint8_t*)0x7fff001fef7e = t860;
    *(uint8_t*)0x7fff001fef7d = t861;
    *(uint8_t*)0x7fff001fef7c = t862;
    *(uint8_t*)0x7fff001fef7b = t863;
    *(uint8_t*)0x7fff001fef7a = t864;
    *(uint8_t*)0x7fff001fef79 = t865;
    *(uint64_t*)0x7fff001fef78 = v11193;

    // 0x180c2509f: mov qword ptr [r14 + 0x170], rsi
    *(uint64_t*)0x7fff001fefb0 = v11260;

    // 0x180c250bb: mov qword ptr [r14 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t866;
    *(uint8_t*)0x7fff001fefde = t867;
    *(uint8_t*)0x7fff001fefdd = t868;
    *(uint8_t*)0x7fff001fefdc = t869;
    *(uint8_t*)0x7fff001fefdb = t870;
    *(uint8_t*)0x7fff001fefda = t871;
    *(uint8_t*)0x7fff001fefd9 = t872;
    *(uint64_t*)0x7fff001fefd8 = v11289;

    // 0x18039607e: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x60;
    *(uint64_t*)0x7fff001fee38 = 0x180396083;

    // 0x18039608b: call 0x180019c40
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x60;
    *(uint64_t*)0x7fff001feff8 = 0x180396090;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = t873;
    *(uint8_t*)0x7fff001feff6 = t874;
    *(uint8_t*)0x7fff001feff5 = t875;
    *(uint8_t*)0x7fff001feff4 = t876;
    *(uint8_t*)0x7fff001feff3 = t877;
    *(uint8_t*)0x7fff001feff2 = t878;
    *(uint8_t*)0x7fff001feff1 = t879;
    *(uint64_t*)0x7fff001feff0 = v11496;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t880;
    *(uint8_t*)0x7fff001fefee = t881;
    *(uint8_t*)0x7fff001fefed = t882;
    *(uint8_t*)0x7fff001fefec = t883;
    *(uint8_t*)0x7fff001fefeb = t884;
    *(uint8_t*)0x7fff001fefea = t885;
    *(uint8_t*)0x7fff001fefe9 = t886;
    *(uint64_t*)0x7fff001fefe8 = v11500;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t887;
    *(uint8_t*)0x7fff001fefe6 = t888;
    *(uint8_t*)0x7fff001fefe5 = t889;
    *(uint8_t*)0x7fff001fefe4 = t890;
    *(uint8_t*)0x7fff001fefe3 = t891;
    *(uint8_t*)0x7fff001fefe2 = t892;
    *(uint8_t*)0x7fff001fefe1 = t893;
    *(uint64_t*)0x7fff001fefe0 = v11520;

    // 0x180019c46: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v11510;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = t894;
    *(uint8_t*)0x7fff001fefd6 = t895;
    *(uint8_t*)0x7fff001fefd5 = t896;
    *(uint8_t*)0x7fff001fefd4 = t897;
    *(uint8_t*)0x7fff001fefd3 = t898;
    *(uint8_t*)0x7fff001fefd2 = t899;
    *(uint8_t*)0x7fff001fefd1 = t900;
    *(uint64_t*)0x7fff001fefd0 = v11516;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t901;
    *(uint8_t*)0x7fff001fefce = t902;
    *(uint8_t*)0x7fff001fefcd = t903;
    *(uint8_t*)0x7fff001fefcc = t904;
    *(uint8_t*)0x7fff001fefcb = t905;
    *(uint8_t*)0x7fff001fefca = t906;
    *(uint8_t*)0x7fff001fefc9 = t907;
    *(uint64_t*)0x7fff001fefc8 = v11474;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t908;
    *(uint8_t*)0x7fff001fefc6 = t909;
    *(uint8_t*)0x7fff001fefc5 = t910;
    *(uint8_t*)0x7fff001fefc4 = t911;
    *(uint8_t*)0x7fff001fefc3 = t912;
    *(uint8_t*)0x7fff001fefc2 = t913;
    *(uint8_t*)0x7fff001fefc1 = t914;
    *(uint64_t*)0x7fff001fefc0 = v11530;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t915;
    *(uint8_t*)0x7fff001fefbe = t916;
    *(uint8_t*)0x7fff001fefbd = t917;
    *(uint8_t*)0x7fff001fefbc = t918;
    *(uint8_t*)0x7fff001fefbb = t919;
    *(uint8_t*)0x7fff001fefba = t920;
    *(uint8_t*)0x7fff001fefb9 = t921;
    *(uint64_t*)0x7fff001fefb8 = v11508;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = v11662;

    // 0x180019c9a: cmp r14, rcx
    *(bytes<0>*)<sym> = v11662;

    // 0x180019cad: mov qword ptr [rsp + 0x60], r15
    *(uint8_t*)0x7fff001fefb7 = t922;
    *(uint8_t*)0x7fff001fefb6 = t923;
    *(uint8_t*)0x7fff001fefb5 = t924;
    *(uint8_t*)0x7fff001fefb4 = t925;
    *(uint8_t*)0x7fff001fefb3 = t926;
    *(uint8_t*)0x7fff001fefb2 = t927;
    *(uint8_t*)0x7fff001fefb1 = t928;
    *(uint64_t*)0x7fff001fefb0 = v11656;

    // 0x180019cbb: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v11761;

    // 0x180019ce2: mov qword ptr [rsp + 0x30], rbp
    *(uint8_t*)0x7fff001fef87 = t929;
    *(uint8_t*)0x7fff001fef86 = t930;
    *(uint8_t*)0x7fff001fef85 = t931;
    *(uint8_t*)0x7fff001fef84 = t932;
    *(uint8_t*)0x7fff001fef83 = t933;
    *(uint8_t*)0x7fff001fef82 = t934;
    *(uint8_t*)0x7fff001fef81 = t935;
    *(uint64_t*)0x7fff001fef80 = v11658;

    // 0x180019cea: mov ecx, r15d
    *(bytes<0>*)<sym> = t936;

    // 0x180019d14: cmp rbp, r8
    *(bytes<0>*)<sym> = t937;

    // 0x180019d17: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = t938;
    *(uint8_t*)0x7fff001fefae = t939;
    *(uint8_t*)0x7fff001fefad = t940;
    *(uint8_t*)0x7fff001fefac = t941;
    *(uint8_t*)0x7fff001fefab = t942;
    *(uint8_t*)0x7fff001fefaa = t943;
    *(uint8_t*)0x7fff001fefa9 = t944;
    *(uint64_t*)0x7fff001fefa8 = v11780;

    // 0x180019d20: cmp rax, rcx
    *(bytes<0>*)<sym> = t945;

    // 0x180019d3f: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = t946;
    *(uint8_t*)0x7fff001fefa6 = t947;
    *(uint8_t*)0x7fff001fefa5 = t948;
    *(uint8_t*)0x7fff001fefa4 = t949;
    *(uint8_t*)0x7fff001fefa3 = t950;
    *(uint8_t*)0x7fff001fefa2 = t951;
    *(uint8_t*)0x7fff001fefa1 = t952;
    *(uint64_t*)0x7fff001fefa0 = v11502;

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
    *(uint8_t*)0x0 = t953;
    *(uint8_t*)0x0 = t953;

    // 0xb0298e54db6806dd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t954;
    *(uint8_t*)0x0 = t954;

    // 0xb0298e54db6806df: add byte ptr [rax], al
    *(uint8_t*)0x0 = t955;
    *(uint8_t*)0x0 = t955;

    // 0xb0298e54db6806e1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t956;
    *(uint8_t*)0x0 = t956;

    // 0xb0298e54db6806e3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t957;
    *(uint8_t*)0x0 = t957;

    // 0xb0298e54db6806e5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t958;
    *(uint8_t*)0x0 = t958;

    // 0xb0298e54db6806e7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t959;
    *(uint8_t*)0x0 = t959;

    // 0xb0298e54db6806e9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t960;
    *(uint8_t*)0x0 = t960;

    // 0xb0298e54db6806eb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t961;
    *(uint8_t*)0x0 = t961;

    // 0xb0298e54db6806ed: add byte ptr [rax], al
    *(uint8_t*)0x0 = t962;
    *(uint8_t*)0x0 = t962;

    // 0xb0298e54db6806ef: add byte ptr [rax], al
    *(uint8_t*)0x0 = t963;
    *(uint8_t*)0x0 = t963;

    // 0xb0298e54db6806f1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t964;
    *(uint8_t*)0x0 = t964;

    // 0xb0298e54db6806f3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t965;
    *(uint8_t*)0x0 = t965;

    // 0xb0298e54db6806f5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t966;
    *(uint8_t*)0x0 = t966;

    // 0xb0298e54db6806f7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t967;
    *(uint8_t*)0x0 = t967;

    // 0xb0298e54db6806f9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t968;
    *(uint8_t*)0x0 = t968;

    // 0xb0298e54db6806fb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t969;
    *(uint8_t*)0x0 = t969;

    // 0xb0298e54db6806fd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t970;
    *(uint8_t*)0x0 = t970;

    // 0xb0298e54db6806ff: add byte ptr [rax], al
    *(uint8_t*)0x0 = t971;
    *(uint8_t*)0x0 = t971;

    // 0xb0298e54db680701: add byte ptr [rax], al
    *(uint8_t*)0x0 = t972;
    *(uint8_t*)0x0 = t972;

    // 0xb0298e54db680703: add byte ptr [rax], al
    *(uint8_t*)0x0 = t973;
    *(uint8_t*)0x0 = t973;

    // 0xb0298e54db680705: add byte ptr [rax], al
    *(uint8_t*)0x0 = t974;
    *(uint8_t*)0x0 = t974;

    // 0xb0298e54db680707: add byte ptr [rax], al
    *(uint8_t*)0x0 = t975;
    *(uint8_t*)0x0 = t975;

    // 0xb0298e54db680709: add byte ptr [rax], al
    *(uint8_t*)0x0 = t976;
    *(uint8_t*)0x0 = t976;

    // 0xb0298e54db68070b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t977;
    *(uint8_t*)0x0 = t977;

    // 0xb0298e54db68070d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t978;
    *(uint8_t*)0x0 = t978;

    // 0xb0298e54db68070f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t979;
    *(uint8_t*)0x0 = t979;

    // 0xb0298e54db680711: add byte ptr [rax], al
    *(uint8_t*)0x0 = t980;
    *(uint8_t*)0x0 = t980;

    // 0xb0298e54db680713: add byte ptr [rax], al
    *(uint8_t*)0x0 = t981;
    *(uint8_t*)0x0 = t981;

    // 0xb0298e54db680715: add byte ptr [rax], al
    *(uint8_t*)0x0 = t982;
    *(uint8_t*)0x0 = t982;

    // 0xb0298e54db680717: add byte ptr [rax], al
    *(uint8_t*)0x0 = t983;
    *(uint8_t*)0x0 = t983;

    // 0xb0298e54db680719: add byte ptr [rax], al
    *(uint8_t*)0x0 = t984;
    *(uint8_t*)0x0 = t984;

    // 0xb0298e54db68071b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t985;
    *(uint8_t*)0x0 = t985;

    // 0xb0298e54db68071d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t986;
    *(uint8_t*)0x0 = t986;

    // 0xb0298e54db68071f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t987;
    *(uint8_t*)0x0 = t987;

    // 0xb0298e54db680721: add byte ptr [rax], al
    *(uint8_t*)0x0 = t988;
    *(uint8_t*)0x0 = t988;

    // 0xb0298e54db680723: add byte ptr [rax], al
    *(uint8_t*)0x0 = t989;
    *(uint8_t*)0x0 = t989;

    // 0xb0298e54db680725: add byte ptr [rax], al
    *(uint8_t*)0x0 = t990;
    *(uint8_t*)0x0 = t990;

    // 0xb0298e54db680727: add byte ptr [rax], al
    *(uint8_t*)0x0 = t991;
    *(uint8_t*)0x0 = t991;

    // 0xb0298e54db680729: add byte ptr [rax], al
    *(uint8_t*)0x0 = t992;
    *(uint8_t*)0x0 = t992;

    // 0xb0298e54db68072b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t993;
    *(uint8_t*)0x0 = t993;
```
