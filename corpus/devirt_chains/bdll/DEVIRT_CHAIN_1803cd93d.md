# Devirtualized pseudocode — chain bdll_1803cd93d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803cd93d` |
| seed | `0xaa4769b72b4210a1` |
| insns_emulated | `3413` |
| expected_insns | `714` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xe37cbe5425a628ce` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 743 |
| raw mem_writes | 6169 |
| stmts after lifting | 1824 |
| constant-only writes before fold | 763 |
| constant-only writes after fold  | 763 |
| byte-stores coalesced | 95 |
| stmts killed by DCE | 334 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.44 |

## Final register state (meta.final_regs)

```
   rax = 0xe37cbe5425a6149a
   rcx = 0x0
   rdx = 0x0
   r12 = 0xb24ed861324edbb3
   r13 = 0x9a7c23dacd3030c6
   rsp = 0x7fff001fef68
   rip = 0xe37cbe5425a628d0
```

## CSE common sub-expressions

```
    t1 = (v2794 ^ v2792)
    t2 = (v2796 * v2792)
    t3 = (v2807 >> 0x3c)
    t4 = (v2816 >> 0x20)
    t5 = (v2818 >> (zext<64>(extract<7:0>(v2809)) & 0x3f))
    t6 = (v2834 ^ v2832)
    t7 = (v2836 * v2832)
    t8 = (v2847 >> 0x3c)
    t9 = (v2856 >> 0x20)
   t10 = (v2858 >> (zext<64>(extract<7:0>(v2849)) & 0x3f))
   t11 = (v2825 ^ v2803)
   t12 = (v2872 * v2792)
   t13 = (v2865 ^ v2843)
   t14 = (v2883 * v2832)
   t15 = (v2890 ^ v2879)
   t16 = (v2901 + v2894)
   t17 = (v2913 ^ v2911)
   t18 = (v2915 * v2911)
   t19 = (v2926 >> 0x3c)
   t20 = (v2935 >> 0x20)
   t21 = (v2937 >> (zext<64>(extract<7:0>(v2928)) & 0x3f))
   t22 = (v2944 ^ v2922)
   t23 = (v2951 * v2911)
   t24 = (v2958 ^ v2879)
   t25 = (v2969 ^ v2962)
   t26 = (v2980 ^ v2978)
   t27 = (v2982 * v2978)
   t28 = (v2993 >> 0x3c)
   t29 = (v3002 >> 0x20)
   t30 = (v3004 >> (zext<64>(extract<7:0>(v2995)) & 0x3f))
   t31 = (v3011 ^ v2989)
   t32 = (v3018 * v2978)
   t33 = (v3025 ^ v2879)
   t34 = (v3036 ^ v3029)
   t35 = (v3038 | v2971)
   t36 = concat(0x0, ((v3057 == 1) ? 0x1 : 0x0))
   t37 = (v3063 ^ v3061)
   t38 = (v3065 * v3061)
   t39 = (v3076 >> 0x3c)
   t40 = (v3085 >> 0x20)
   t41 = (v3087 >> (zext<64>(extract<7:0>(v3078)) & 0x3f))
   t42 = (v3094 ^ v3072)
   t43 = (v3103 * v3061)
   t44 = (v3110 ^ v2879)
   t45 = concat(0x0, ((v3129 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3135)
   t47 = (v2903 * v3136)
   t48 = (v3229 - v3154)
   t49 = (v3245 ^ v3243)
   t50 = (v3247 * v3243)
   t51 = (v3258 >> 0x3c)
   t52 = (v3267 >> 0x20)
   t53 = (v3269 >> (zext<64>(extract<7:0>(v3260)) & 0x3f))
   t54 = (v3276 ^ v3254)
   t55 = (v3292 ^ v3290)
   t56 = (v3294 * v3290)
   t57 = (v3305 >> 0x3c)
   t58 = (v3314 >> 0x20)
   t59 = (v3316 >> (zext<64>(extract<7:0>(v3307)) & 0x3f))
   t60 = (v3283 * v3243)
   t61 = (v3323 ^ v3301)
   t62 = (v3334 * v3290)
   t63 = (v3330 ^ v3341)
   t64 = (v3352 ^ v3345)
   t65 = concat(0x0, ((v3366 == 0) ? 0x1 : 0x0))
   t66 = (v3383 ^ v3381)
   t67 = (v3385 * v3381)
   t68 = (v3396 >> 0x3c)
   t69 = (v3405 >> 0x20)
   t70 = (v3407 >> (zext<64>(extract<7:0>(v3398)) & 0x3f))
   t71 = (v3414 ^ v3392)
   t72 = (v3421 * v3381)
   t73 = (v3428 ^ v3341)
   t74 = (v3439 ^ v3432)
   t75 = concat(0x0, ((v3453 == 0) ? 0x1 : 0x0))
   t76 = (v3470 ^ v3468)
   t77 = (v3472 * v3468)
   t78 = (v3483 >> 0x3c)
   t79 = (v3492 >> 0x20)
   t80 = (v3494 >> (zext<64>(extract<7:0>(v3485)) & 0x3f))
   t81 = (v3501 ^ v3479)
   t82 = (v3508 * v3468)
   t83 = (v3515 ^ v3341)
   t84 = (v3526 ^ v3519)
   t85 = concat(0x0, ((v3540 == 0) ? 0x1 : 0x0))
   t86 = (v3448 | v3361)
   t87 = (v3555 | v3535)
   t88 = concat(0x0, ((v3574 == 1) ? 0x1 : 0x0))
   t89 = (v3582 ^ v3580)
   t90 = (v3584 * v3580)
   t91 = (v3595 >> 0x3c)
   t92 = (v3604 >> 0x20)
   t93 = (v3606 >> (zext<64>(extract<7:0>(v3597)) & 0x3f))
   t94 = zext<?>(v3620)
   t95 = (v3613 ^ v3591)
   t96 = (v3639 * v3580)
   t97 = (v3646 ^ v3341)
   t98 = (v3239 + v3154)
   t99 = (v3676 - v3668)
  t100 = (v3686 + v3678)
  t101 = (v3688 * v3621)
  t102 = (v3753 ^ v3751)
  t103 = (v3755 * v3751)
  t104 = (v3766 >> 0x3c)
  t105 = (v3775 >> 0x20)
  t106 = (v3777 >> (zext<64>(extract<7:0>(v3768)) & 0x3f))
  t107 = (v3696 + v3668)
  t108 = (v3784 ^ v3762)
  t109 = (v3799 * v3751)
  t110 = (v3812 ^ v3810)
  t111 = (v3814 * v3810)
  t112 = (v3825 >> 0x3c)
  t113 = (v3834 >> 0x20)
  t114 = (v3836 >> (zext<64>(extract<7:0>(v3827)) & 0x3f))
  t115 = (v3843 ^ v3821)
  t116 = (v3850 * v3810)
  t117 = (v3857 ^ v3806)
  t118 = (v3868 ^ v3861)
  t119 = (v3879 ^ v3877)
  t120 = (v3881 * v3877)
  t121 = (v3892 >> 0x3c)
  t122 = (v3901 >> 0x20)
  t123 = (v3903 >> (zext<64>(extract<7:0>(v3894)) & 0x3f))
  t124 = (v3910 ^ v3888)
  t125 = (v3917 * v3877)
  t126 = (v3924 ^ v3806)
  t127 = (v3937 ^ v3935)
  t128 = (v3950 * v3935)
  t129 = (v3961 >> 0x3c)
  t130 = (v3970 >> 0x20)
  t131 = (v3972 >> (zext<64>(extract<7:0>(v3963)) & 0x3f))
  t132 = (v3986 ^ v3928)
  t133 = (v3988 | v3870)
  t134 = (v3979 ^ v3957)
  t135 = (v4002 * v3935)
  t136 = (v4009 ^ v3806)
  t137 = (v4020 ^ v4013)
  t138 = (v4038 - v3791)
  t139 = (v4022 | v3995)
  t140 = concat(0x0, ((v4077 == 1) ? 0x1 : 0x0))
  t141 = (v4083 ^ v4081)
  t142 = (v4085 * v4081)
  t143 = (v4096 >> 0x3c)
  t144 = (v4105 >> 0x20)
  t145 = (v4107 >> (zext<64>(extract<7:0>(v4098)) & 0x3f))
  t146 = zext<?>(v4121)
  t147 = (v4114 ^ v4092)
  t148 = (v4140 * v4081)
  t149 = (v4147 ^ v3806)
  t150 = (v4158 - v3791)
  t151 = (v4160 - v4061)
  t152 = (v4176 + v4168)
  t153 = (v4178 * v4122)
  t154 = concat(extract<63:8>(v4013), 0x1)
  t155 = (v4206 ^ v4204)
  t156 = (v4208 * v4204)
  t157 = (v4219 >> 0x3c)
  t158 = (v4228 >> 0x20)
  t159 = (v4230 >> (zext<64>(extract<7:0>(v4221)) & 0x3f))
  t160 = (v4237 ^ v4215)
  t161 = (v4244 * v4204)
  t162 = (v4257 ^ v4255)
  t163 = (v4259 * v4255)
  t164 = (v4270 >> 0x3c)
  t165 = (v4279 >> 0x20)
  t166 = (v4281 >> (zext<64>(extract<7:0>(v4272)) & 0x3f))
  t167 = (v4288 ^ v4266)
  t168 = (v4295 * v4255)
  t169 = (v4302 ^ v4251)
  t170 = (v4313 ^ v4306)
  t171 = (v4324 ^ v4322)
  t172 = (v4326 * v4322)
  t173 = (v4337 >> 0x3c)
  t174 = (v4357 >> 0x20)
  t175 = (v4359 >> (zext<64>(extract<7:0>(v4339)) & 0x3f))
  t176 = (v4366 ^ v4333)
  t177 = (v4373 * v4322)
  t178 = (v4380 ^ v4251)
  t179 = (v4391 ^ v4384)
  t180 = (v4061 + v4186)
  t181 = (v4420 + v3791)
  t182 = (v4430 - v4422)
  t183 = (v4393 | v4315)
  t184 = concat(extract<63:8>(v4315), ((v4462 == 1) ? 0x1 : 0x0))
  t185 = (v4468 ^ v4466)
  t186 = (v4470 * v4466)
  t187 = (v4481 >> 0x3c)
  t188 = (v4490 >> 0x20)
  t189 = (v4492 >> (zext<64>(extract<7:0>(v4483)) & 0x3f))
  t190 = (v4499 ^ v4477)
  t191 = (v4506 * v4466)
  t192 = concat(extract<63:8>(v4315), (((v4462 == 1) ? 0x1 : 0x0) & 0x1))
  t193 = (v4513 ^ v4251)
  t194 = concat(0x0, ((v4539 == 1) ? 0x1 : 0x0))
  t195 = zext<?>(v4546)
  t196 = zext<?>(v4549)
  t197 = (v4202 ^ v4559)
  t198 = (v4561 * v4559)
  t199 = (v4572 >> 0x3c)
  t200 = (v4581 >> 0x20)
  t201 = (v4583 >> (zext<64>(extract<7:0>(v4574)) & 0x3f))
  t202 = (v4590 ^ v4568)
  t203 = (v4597 * v4559)
  t204 = (v4604 ^ v4251)
  t205 = (v4608 - v3791)
  t206 = (v4615 - v4061)
  t207 = (v4623 - v4186)
  t208 = (v4631 - v4453)
  t209 = (v4647 + v4639)
  t210 = (v4422 + v4659)
  t211 = (v4672 + v4453)
  t212 = (v4688 + v4680)
  t213 = (v4649 * v4557)
  t214 = (v4690 + v4709)
  t215 = (v4743 - v4736)
  t216 = (v4745 + v4753)
  t217 = (v4763 | v4765)
  t218 = (v4767 | v4774)
  t219 = (v4783 | v3621)
  t220 = (v4776 | v4785)
  t221 = (v4792 * v4755)
  t222 = (v4814 - v4810)
  t223 = (v4816 - v4736)
  t224 = (v4824 + v4753)
  t225 = (v4755 - v4840)
  t226 = (v4844 - v4810)
  t227 = (v4810 + v4736)
  t228 = (v4860 + v4840)
  t229 = (v4876 + v4868)
  t230 = (v4852 * v4557)
  t231 = (v4878 + v4886)
  t232 = (v4902 & v4898)
  t233 = (v4904 + v4904)
  t234 = (v4898 + v4900)
  t235 = (v4919 - v4911)
  t236 = (v4939 & v4937)
  t237 = (v4927 & v4937)
  t238 = (v4929 & v4937)
  t239 = (v4962 >> 0x23)
  t240 = (v4971 >> 0x22)
  t241 = zext<?>(v4980)
  t242 = zext<?>(v4983)
  t243 = concat(0x0, (((~(v5000) & ~(v5004)) == 1) ? 0x1 : 0x0))
  t244 = zext<?>(v5008)
  t245 = zext<?>(v5104)
  t246 = zext<?>(v5113)
  t247 = zext<?>(v5122)
  t248 = (v5123 << 0x23)
  t249 = (v5131 | v4955)
  t250 = (v5145 * v5026)
  t251 = (v5151 - v5138)
  t252 = (v5161 * v4765)
  t253 = (v5138 + v5163)
  t254 = (v5054 - v5167)
  t255 = (v5175 * v4785)
  t256 = (v5163 + v5183)
  t257 = (v5153 - v5187)
  t258 = zext<?>(v5203)
  t259 = zext<?>(v5206)
  t260 = zext<?>(v5214)
  t261 = (v5223 + v4900)
  t262 = (v5225 - v5215)
  t263 = (v5147 - v5167)
  t264 = (v5237 - v5183)
  t265 = (v5167 + v5183)
  t266 = (v5259 + v5255)
  t267 = (v5195 - v5255)
  t268 = (v5277 * v4774)
  t269 = (v5261 + v5279)
  t270 = (v5227 & v5291)
  t271 = (v4900 >> 0x21)
  t272 = zext<?>(v5307)
  t273 = zext<?>(v5323)
  t274 = (v5229 & v5291)
  t275 = zext<?>(v5347)
  t276 = (v5332 - v5167)
  t277 = zext<?>(v5364)
  t278 = (v5365 << 0x22)
  t279 = (v5356 + v5373)
  t280 = (v5380 - v5183)
  t281 = (v5388 - v5255)
  t282 = (v5396 - v5279)
  t283 = (v5269 - v5279)
  t284 = (v5283 + v5422)
  t285 = (v5412 - v5422)
  t286 = (v5434 * v5442)
  t287 = (v5444 + v5426)
  t288 = (v5480 * v5482)
  t289 = (v5482 - v5473)
  t290 = (v5488 + v5496)
  t291 = (v5498 * v3136)
  t292 = (v5473 + v5500)
  t293 = (v5512 - v5504)
  t294 = (v5522 + v5514)
  t295 = (v5524 * v4785)
  t296 = (v5484 + v5514)
  t297 = (v5500 + v5532)
  t298 = (v5488 - v5544)
  t299 = (v5536 - v5532)
  t300 = (v5552 - v5568)
  t301 = (v5572 + v5496)
  t302 = (v5588 * v5590)
  t303 = (v5598 - v5504)
  t304 = (v5605 - v5532)
  t305 = (v5613 - v5568)
  t306 = (v5621 - v5592)
  t307 = (v5637 + v5629)
  t308 = (v5532 + v5504)
  t309 = (v5647 + v5568)
  t310 = (v5580 - v5592)
  t311 = (v5655 + v5592)
  t312 = (v5663 - v5679)
  t313 = (v5671 + v5679)
  t314 = (v5699 + v5691)
  t315 = (v5683 * v5442)
  t316 = (v5701 + v5709)
  t317 = (v5734 | v3455)
  t318 = (v5743 | v5736)
  t319 = (v4151 - v5759)
  t320 = (v5759 + v5769)
  t321 = (v5790 - v5771)
  t322 = (v5761 - v5802)
  t323 = (v5814 + v5806)
  t324 = (v5816 * v5590)
  t325 = (v5839 * v3136)
  t326 = (v5845 + v5841)
  t327 = (v5841 - v5855)
  t328 = (v5867 + v5859)
  t329 = (v5869 * v5877)
  t330 = (v5859 - v5879)
  t331 = (v5891 + v5883)
  t332 = (v5883 - v5901)
  t333 = (v5913 + v5905)
  t334 = (v5915 * v5590)
  t335 = (v5590 | v4440)
  t336 = (v5752 | v5800)
  t337 = (v5934 | v5927)
  t338 = (v5941 | v5713)
  t339 = (v5955 * v5948)
  t340 = (v5961 + v5957)
  t341 = (v5963 * v5041)
  t342 = -(v5998)
  t343 = (v6012 - v6008)
  t344 = (v6020 * v5877)
  t345 = (v6028 + v6008)
  t346 = (v5998 + v6032)
  t347 = (v5800 | v5713)
  t348 = (v6048 | v5927)
  t349 = -(v6032)
  t350 = (v6062 * v6055)
  t351 = (v6070 + v6040)
  t352 = (v6115 | v5927)
  t353 = (v6129 * v6122)
  t354 = (v6135 + v6131)
  t355 = (v5802 + v5771)
  t356 = (v6170 + v6162)
  t357 = (v6172 + v5824)
  t358 = (v6220 * v3136)
  t359 = (v5905 - v5923)
  t360 = (v6234 + v6226)
  t361 = (v6226 - v6244)
  t362 = (v6256 + v6248)
  t363 = (v6258 * v5713)
  t364 = (v6222 + v2234)
  t365 = (v6270 + v5855)
  t366 = (v6278 + v5879)
  t367 = (v6286 + v5901)
  t368 = (v6294 + v5923)
  t369 = (v6302 + v6244)
  t370 = (v6310 + v6266)
  t371 = (v6326 + v6318)
  t372 = (v6328 + v4713)
  t373 = (v6584 * v6582)
  t374 = (v6590 >> 0x20)
  t375 = (v6599 >> 0x3c)
  t376 = (v6592 >> (zext<64>(extract<7:0>(v6601)) & 0x3f))
  t377 = (v6608 ^ v6586)
  t378 = (v6615 * v6582)
  t379 = (v6622 ^ v6574)
  t380 = (v6633 * v6626)
  t381 = -(v6635)
  t382 = (v6651 * v6626)
  t383 = -(v6653)
  t384 = (v6580 * v6626)
  t385 = -(v6680)
  t386 = (v6696 * v6626)
  t387 = (v6702 ^ v6574)
  t388 = (v6704 ^ v6698)
  t389 = (v6576 * v6626)
  t390 = (v6722 - v6718)
  t391 = extract<63:56>(v2059)
  t392 = extract<55:48>(v2059)
  t393 = extract<47:40>(v2059)
  t394 = extract<39:32>(v2059)
  t395 = extract<31:24>(v2059)
  t396 = extract<23:16>(v2059)
  t397 = extract<15:8>(v2059)
  t398 = extract<63:56>(v2050)
  t399 = extract<55:48>(v2050)
  t400 = extract<47:40>(v2050)
  t401 = extract<39:32>(v2050)
  t402 = extract<31:24>(v2050)
  t403 = extract<23:16>(v2050)
  t404 = extract<15:8>(v2050)
  t405 = extract<63:56>(v2056)
  t406 = extract<55:48>(v2056)
  t407 = extract<47:40>(v2056)
  t408 = extract<39:32>(v2056)
  t409 = extract<31:24>(v2056)
  t410 = extract<23:16>(v2056)
  t411 = extract<15:8>(v2056)
  t412 = extract<63:56>(v2048)
  t413 = extract<55:48>(v2048)
  t414 = extract<47:40>(v2048)
  t415 = extract<39:32>(v2048)
  t416 = extract<31:24>(v2048)
  t417 = extract<23:16>(v2048)
  t418 = extract<15:8>(v2048)
  t419 = extract<63:56>(v2049)
  t420 = extract<55:48>(v2049)
  t421 = extract<47:40>(v2049)
  t422 = extract<39:32>(v2049)
  t423 = extract<31:24>(v2049)
  t424 = extract<23:16>(v2049)
  t425 = extract<15:8>(v2049)
  t426 = extract<63:56>(v2055)
  t427 = extract<55:48>(v2055)
  t428 = extract<47:40>(v2055)
  t429 = extract<39:32>(v2055)
  t430 = extract<31:24>(v2055)
  t431 = extract<23:16>(v2055)
  t432 = extract<15:8>(v2055)
  t433 = extract<63:56>(v2054)
  t434 = extract<55:48>(v2054)
  t435 = extract<47:40>(v2054)
  t436 = extract<39:32>(v2054)
  t437 = extract<31:24>(v2054)
  t438 = extract<23:16>(v2054)
  t439 = extract<15:8>(v2054)
  t440 = extract<63:56>(v2051)
  t441 = extract<55:48>(v2051)
  t442 = extract<47:40>(v2051)
  t443 = extract<39:32>(v2051)
  t444 = extract<31:24>(v2051)
  t445 = extract<23:16>(v2051)
  t446 = extract<15:8>(v2051)
  t447 = extract<63:56>(v2247)
  t448 = extract<55:48>(v2247)
  t449 = extract<47:40>(v2247)
  t450 = extract<39:32>(v2247)
  t451 = extract<31:24>(v2247)
  t452 = extract<23:16>(v2247)
  t453 = extract<15:8>(v2247)
  t454 = extract<63:56>(v2058)
  t455 = extract<55:48>(v2058)
  t456 = extract<47:40>(v2058)
  t457 = extract<39:32>(v2058)
  t458 = extract<31:24>(v2058)
  t459 = extract<23:16>(v2058)
  t460 = extract<15:8>(v2058)
  t461 = extract<63:56>(v2053)
  t462 = extract<55:48>(v2053)
  t463 = extract<47:40>(v2053)
  t464 = extract<39:32>(v2053)
  t465 = extract<31:24>(v2053)
  t466 = extract<23:16>(v2053)
  t467 = extract<15:8>(v2053)
  t468 = extract<63:56>(v2057)
  t469 = extract<55:48>(v2057)
  t470 = extract<47:40>(v2057)
  t471 = extract<39:32>(v2057)
  t472 = extract<31:24>(v2057)
  t473 = extract<23:16>(v2057)
  t474 = extract<15:8>(v2057)
  t475 = (v3114 - v3121)
  t476 = (extract<31:0>(v3133) & extract<31:0>(v3059))
  t477 = extract<63:56>(v3136)
  t478 = extract<55:48>(v3136)
  t479 = extract<47:40>(v3136)
  t480 = extract<39:32>(v3136)
  t481 = extract<31:24>(v3135)
  t482 = extract<23:16>(v3135)
  t483 = extract<15:8>(v3135)
  t484 = (extract<31:0>(v3578) & 0x1)
  t485 = extract<63:56>(v3621)
  t486 = extract<55:48>(v3621)
  t487 = extract<47:40>(v3621)
  t488 = extract<39:32>(v3621)
  t489 = extract<31:24>(v3620)
  t490 = extract<23:16>(v3620)
  t491 = extract<15:8>(v3620)
  t492 = extract<63:56>(v3650)
  t493 = extract<55:48>(v3650)
  t494 = extract<47:40>(v3650)
  t495 = extract<39:32>(v3650)
  t496 = extract<31:24>(v3650)
  t497 = extract<23:16>(v3650)
  t498 = extract<15:8>(v3650)
  t499 = extract<63:56>(v2790)
  t500 = extract<55:48>(v2790)
  t501 = extract<47:40>(v2790)
  t502 = extract<39:32>(v2790)
  t503 = extract<31:24>(v2790)
  t504 = extract<23:16>(v2790)
  t505 = extract<15:8>(v2790)
  t506 = (0x1 & extract<31:0>(v4079))
  t507 = extract<63:56>(v4122)
  t508 = extract<55:48>(v4122)
  t509 = extract<47:40>(v4122)
  t510 = extract<39:32>(v4122)
  t511 = extract<31:24>(v4121)
  t512 = extract<23:16>(v4121)
  t513 = extract<15:8>(v4121)
  t514 = (v4524 - v4531)
  t515 = (((v4462 == 1) ? 0x1 : 0x0) & 0x1)
  t516 = zext<?>(v4545)
  t517 = (extract<31:0>(v4543) & v4546)
  t518 = extract<63:56>(v4557)
  t519 = extract<55:48>(v4557)
  t520 = extract<47:40>(v4557)
  t521 = extract<39:32>(v4557)
  t522 = extract<31:24>(v4549)
  t523 = extract<23:16>(v4549)
  t524 = extract<15:8>(v4549)
  t525 = extract<63:56>(v4713)
  t526 = extract<55:48>(v4713)
  t527 = extract<47:40>(v4713)
  t528 = extract<39:32>(v4713)
  t529 = extract<31:24>(v4713)
  t530 = extract<23:16>(v4713)
  t531 = extract<15:8>(v4713)
  t532 = extract<63:56>(v4785)
  t533 = extract<55:48>(v4785)
  t534 = extract<47:40>(v4785)
  t535 = extract<39:32>(v4785)
  t536 = extract<31:24>(v4785)
  t537 = extract<23:16>(v4785)
  t538 = extract<15:8>(v4785)
  t539 = extract<31:0>(v4973)
  t540 = (v4980 & 0x7af012)
  t541 = (v4955 - v4948)
  t542 = (extract<31:0>(v5006) | v4983)
  t543 = (v4948 - v4941)
  t544 = extract<63:56>(v5028)
  t545 = extract<55:48>(v5028)
  t546 = extract<47:40>(v5028)
  t547 = extract<39:32>(v5028)
  t548 = extract<31:24>(v5028)
  t549 = extract<23:16>(v5028)
  t550 = extract<15:8>(v5028)
  t551 = extract<63:56>(v5041)
  t552 = extract<55:48>(v5041)
  t553 = extract<47:40>(v5041)
  t554 = extract<39:32>(v5041)
  t555 = extract<31:24>(v5041)
  t556 = extract<23:16>(v5041)
  t557 = extract<15:8>(v5041)
  t558 = extract<63:56>(v5056)
  t559 = extract<55:48>(v5056)
  t560 = extract<47:40>(v5056)
  t561 = extract<39:32>(v5056)
  t562 = extract<31:24>(v5056)
  t563 = extract<23:16>(v5056)
  t564 = extract<15:8>(v5056)
  t565 = extract<63:56>(v4721)
  t566 = extract<55:48>(v4721)
  t567 = extract<47:40>(v4721)
  t568 = extract<39:32>(v4721)
  t569 = extract<31:24>(v4721)
  t570 = extract<23:16>(v4721)
  t571 = extract<15:8>(v4721)
  t572 = extract<63:56>(v4890)
  t573 = extract<55:48>(v4890)
  t574 = extract<47:40>(v4890)
  t575 = extract<39:32>(v4890)
  t576 = extract<31:24>(v4890)
  t577 = extract<23:16>(v4890)
  t578 = extract<15:8>(v4890)
  t579 = (extract<31:0>(v4964) + zext<?>(v5018))
  t580 = (v5104 - v5008)
  t581 = (v5113 + 0x103d7809)
  t582 = extract<31:0>(v4900)
  t583 = (v5203 & 0x10b6839c)
  t584 = (v5206 + v5206)
  t585 = (extract<31:0>(v5300) & 0x2e1d9343)
  t586 = (v5293 - v5223)
  t587 = (extract<31:0>(v4973) + zext<?>(v5317))
  t588 = (v5293 - v5332)
  t589 = (v5323 - (v5307 + zext<?>(v5341)))
  t590 = (v5347 + 0x370ec9a1)
  t591 = extract<63:56>(v5448)
  t592 = extract<55:48>(v5448)
  t593 = extract<47:40>(v5448)
  t594 = extract<39:32>(v5448)
  t595 = extract<31:24>(v5448)
  t596 = extract<23:16>(v5448)
  t597 = extract<15:8>(v5448)
  t598 = extract<63:56>(v5715)
  t599 = extract<55:48>(v5715)
  t600 = extract<47:40>(v5715)
  t601 = extract<39:32>(v5715)
  t602 = extract<31:24>(v5715)
  t603 = extract<23:16>(v5715)
  t604 = extract<15:8>(v5715)
  t605 = extract<63:56>(v5771)
  t606 = extract<55:48>(v5771)
  t607 = extract<47:40>(v5771)
  t608 = extract<39:32>(v5771)
  t609 = extract<31:24>(v5771)
  t610 = extract<23:16>(v5771)
  t611 = extract<15:8>(v5771)
  t612 = extract<63:56>(v5824)
  t613 = extract<55:48>(v5824)
  t614 = extract<47:40>(v5824)
  t615 = extract<39:32>(v5824)
  t616 = extract<31:24>(v5824)
  t617 = extract<23:16>(v5824)
  t618 = extract<15:8>(v5824)
  t619 = extract<63:56>(v5971)
  t620 = extract<55:48>(v5971)
  t621 = extract<47:40>(v5971)
  t622 = extract<39:32>(v5971)
  t623 = extract<31:24>(v5971)
  t624 = extract<23:16>(v5971)
  t625 = extract<15:8>(v5971)
  t626 = extract<63:56>(v6074)
  t627 = extract<55:48>(v6074)
  t628 = extract<47:40>(v6074)
  t629 = extract<39:32>(v6074)
  t630 = extract<31:24>(v6074)
  t631 = extract<23:16>(v6074)
  t632 = extract<15:8>(v6074)
  t633 = extract<63:56>(v6180)
  t634 = extract<55:48>(v6180)
  t635 = extract<47:40>(v6180)
  t636 = extract<39:32>(v6180)
  t637 = extract<31:24>(v6180)
  t638 = extract<23:16>(v6180)
  t639 = extract<15:8>(v6180)
  t640 = extract<63:56>(v6392)
  t641 = extract<55:48>(v6392)
  t642 = extract<47:40>(v6392)
  t643 = extract<39:32>(v6392)
  t644 = extract<31:24>(v6392)
  t645 = extract<23:16>(v6392)
  t646 = extract<15:8>(v6392)
  t647 = extract<63:56>(v6396)
  t648 = extract<55:48>(v6396)
  t649 = extract<47:40>(v6396)
  t650 = extract<39:32>(v6396)
  t651 = extract<31:24>(v6396)
  t652 = extract<23:16>(v6396)
  t653 = extract<15:8>(v6396)
  t654 = extract<63:56>(v6416)
  t655 = extract<55:48>(v6416)
  t656 = extract<47:40>(v6416)
  t657 = extract<39:32>(v6416)
  t658 = extract<31:24>(v6416)
  t659 = extract<23:16>(v6416)
  t660 = extract<15:8>(v6416)
  t661 = extract<63:56>(v6412)
  t662 = extract<55:48>(v6412)
  t663 = extract<47:40>(v6412)
  t664 = extract<39:32>(v6412)
  t665 = extract<31:24>(v6412)
  t666 = extract<23:16>(v6412)
  t667 = extract<15:8>(v6412)
  t668 = extract<63:56>(v6370)
  t669 = extract<55:48>(v6370)
  t670 = extract<47:40>(v6370)
  t671 = extract<39:32>(v6370)
  t672 = extract<31:24>(v6370)
  t673 = extract<23:16>(v6370)
  t674 = extract<15:8>(v6370)
  t675 = extract<63:56>(v6426)
  t676 = extract<55:48>(v6426)
  t677 = extract<47:40>(v6426)
  t678 = extract<39:32>(v6426)
  t679 = extract<31:24>(v6426)
  t680 = extract<23:16>(v6426)
  t681 = extract<15:8>(v6426)
  t682 = extract<63:56>(v6404)
  t683 = extract<55:48>(v6404)
  t684 = extract<47:40>(v6404)
  t685 = extract<39:32>(v6404)
  t686 = extract<31:24>(v6404)
  t687 = extract<23:16>(v6404)
  t688 = extract<15:8>(v6404)
  t689 = extract<63:56>(v6376)
  t690 = extract<55:48>(v6376)
  t691 = extract<47:40>(v6376)
  t692 = extract<39:32>(v6376)
  t693 = extract<31:24>(v6376)
  t694 = extract<23:16>(v6376)
  t695 = extract<15:8>(v6376)
  t696 = extract<63:56>(v6386)
  t697 = extract<55:48>(v6386)
  t698 = extract<47:40>(v6386)
  t699 = extract<39:32>(v6386)
  t700 = extract<31:24>(v6386)
  t701 = extract<23:16>(v6386)
  t702 = extract<15:8>(v6386)
  t703 = extract<7:0>(v6724)
  t704 = (0x2 * extract<7:0>(v6724))
  t705 = (0x3 * extract<7:0>(v6724))
  t706 = (0x4 * extract<7:0>(v6724))
  t707 = (0x5 * extract<7:0>(v6724))
  t708 = (0x6 * extract<7:0>(v6724))
  t709 = (0x7 * extract<7:0>(v6724))
  t710 = (0x8 * extract<7:0>(v6724))
  t711 = (0x9 * extract<7:0>(v6724))
  t712 = (0xa * extract<7:0>(v6724))
  t713 = (0xb * extract<7:0>(v6724))
  t714 = (0xc * extract<7:0>(v6724))
  t715 = (0xd * extract<7:0>(v6724))
  t716 = (0xe * extract<7:0>(v6724))
  t717 = (0xf * extract<7:0>(v6724))
  t718 = (0x10 * extract<7:0>(v6724))
  t719 = (0x11 * extract<7:0>(v6724))
  t720 = (0x12 * extract<7:0>(v6724))
  t721 = (0x13 * extract<7:0>(v6724))
  t722 = (0x14 * extract<7:0>(v6724))
  t723 = (0x15 * extract<7:0>(v6724))
  t724 = (0x16 * extract<7:0>(v6724))
  t725 = (0x17 * extract<7:0>(v6724))
  t726 = (0x18 * extract<7:0>(v6724))
  t727 = (0x19 * extract<7:0>(v6724))
  t728 = (0x1a * extract<7:0>(v6724))
  t729 = (0x1b * extract<7:0>(v6724))
  t730 = (0x1c * extract<7:0>(v6724))
  t731 = (0x1d * extract<7:0>(v6724))
  t732 = (0x1e * extract<7:0>(v6724))
  t733 = (0x1f * extract<7:0>(v6724))
  t734 = (0x20 * extract<7:0>(v6724))
  t735 = (0x21 * extract<7:0>(v6724))
  t736 = (0x22 * extract<7:0>(v6724))
  t737 = (0x23 * extract<7:0>(v6724))
  t738 = (0x24 * extract<7:0>(v6724))
  t739 = (0x25 * extract<7:0>(v6724))
  t740 = (0x26 * extract<7:0>(v6724))
  t741 = (0x27 * extract<7:0>(v6724))
  t742 = (0x28 * extract<7:0>(v6724))
  t743 = (0x29 * extract<7:0>(v6724))
  t744 = (0x2a * extract<7:0>(v6724))
  t745 = (0x2b * extract<7:0>(v6724))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180f6b68f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1816c773d: mov r13, qword ptr [r12 + 8]
    r13 = v2059;

    // 0x1816c774c: mov rsi, r13
    rsi = v2790;

    // 0x1816c774f: xor rsi, rax
    rsi = t1;

    // 0x1816c7752: imul rsi, rax
    rsi = t2;

    // 0x1816c7756: mov rcx, rsi
    rcx = v2803;

    // 0x1816c7759: shr rcx, 0x3c
    rcx = t3;

    // 0x1816c775d: mov rdx, rsi
    rdx = v2803;

    // 0x1816c7760: shr rdx, 0x20
    rdx = t4;

    // 0x1816c7764: shr rdx, cl
    rdx = t5;

    // 0x1816c7771: mov r8, r13
    r8 = v2790;

    // 0x1816c7774: xor r8, rdi
    r8 = t6;

    // 0x1816c7777: imul r8, rdi
    r8 = t7;

    // 0x1816c777b: mov rcx, r8
    rcx = v2843;

    // 0x1816c777e: shr rcx, 0x3c
    rcx = t8;

    // 0x1816c7782: mov r9, r8
    r9 = v2843;

    // 0x1816c7785: shr r9, 0x20
    r9 = t9;

    // 0x1816c7789: shr r9, cl
    r9 = t10;

    // 0x1816c778c: xor rdx, rsi
    rdx = t11;

    // 0x1816c778f: imul rdx, rax
    rdx = t12;

    // 0x1816c7793: xor r9, r8
    r9 = t13;

    // 0x1816c7796: imul r9, rdi
    r9 = t14;

    // 0x1816c779a: xor r9, rdx
    r9 = t15;

    // 0x1816c77a7: add rax, r9
    rax = t16;

    // 0x1816c77b4: mov rdi, r13
    rdi = v2790;

    // 0x1816c77b7: xor rdi, rsi
    rdi = t17;

    // 0x1816c77ba: imul rdi, rsi
    rdi = t18;

    // 0x1816c77be: mov rcx, rdi
    rcx = v2922;

    // 0x1816c77c1: shr rcx, 0x3c
    rcx = t19;

    // 0x1816c77c5: mov r8, rdi
    r8 = v2922;

    // 0x1816c77c8: shr r8, 0x20
    r8 = t20;

    // 0x1816c77cc: shr r8, cl
    r8 = t21;

    // 0x1816c77cf: xor r8, rdi
    r8 = t22;

    // 0x1816c77d2: imul r8, rsi
    r8 = t23;

    // 0x1816c77d6: xor r8, rdx
    r8 = t24;

    // 0x1816c77e3: xor rdi, r8
    rdi = t25;

    // 0x1816c77f0: mov r8, r13
    r8 = v2790;

    // 0x1816c77f3: xor r8, rsi
    r8 = t26;

    // 0x1816c77f6: imul r8, rsi
    r8 = t27;

    // 0x1816c77fa: mov rcx, r8
    rcx = v2989;

    // 0x1816c77fd: shr rcx, 0x3c
    rcx = t28;

    // 0x1816c7801: mov r9, r8
    r9 = v2989;

    // 0x1816c7804: shr r9, 0x20
    r9 = t29;

    // 0x1816c7808: shr r9, cl
    r9 = t30;

    // 0x1816c780b: xor r9, r8
    r9 = t31;

    // 0x1816c780e: imul r9, rsi
    r9 = t32;

    // 0x1816c7812: xor r9, rdx
    r9 = t33;

    // 0x1816c781f: xor rcx, r9
    rcx = t34;

    // 0x1816c7824: or rcx, rdi
    rcx = t35;

    // 0x1816c7827: sete sil
    rsi = t36;

    // 0x1816c7835: mov r8, r13
    r8 = v2790;

    // 0x1816c7838: xor r8, rdi
    r8 = t37;

    // 0x1816c783b: imul r8, rdi
    r8 = t38;

    // 0x1816c783f: mov rcx, r8
    rcx = v3072;

    // 0x1816c7842: shr rcx, 0x3c
    rcx = t39;

    // 0x1816c7846: mov r9, r8
    r9 = v3072;

    // 0x1816c7849: shr r9, 0x20
    r9 = t40;

    // 0x1816c784d: shr r9, cl
    r9 = t41;

    // 0x1816c7850: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x1816c7858: xor r9, r8
    r9 = t42;

    // 0x1816c785b: imul r9, rdi
    r9 = t43;

    // 0x1816c785f: xor r9, rdx
    r9 = t44;

    // 0x1816c7874: sete cl
    rcx = t45;

    // 0x1816c7877: and ecx, esi
    rcx = t46;

    // 0x1816c787e: imul rax, rcx
    rax = t47;

    // 0x1816c78c3: sub rdx, rax
    rdx = t48;

    // 0x1816c78c6: imul rdx, rcx
    rdx = v3231;

    // 0x1816c78d4: mov rdi, r13
    rdi = v2790;

    // 0x1816c78d7: xor rdi, r8
    rdi = t49;

    // 0x1816c78da: imul rdi, r8
    rdi = t50;

    // 0x1816c78de: mov rcx, rdi
    rcx = v3254;

    // 0x1816c78e1: shr rcx, 0x3c
    rcx = t51;

    // 0x1816c78e5: mov r9, rdi
    r9 = v3254;

    // 0x1816c78e8: shr r9, 0x20
    r9 = t52;

    // 0x1816c78ec: shr r9, cl
    r9 = t53;

    // 0x1816c78ef: xor r9, rdi
    r9 = t54;

    // 0x1816c78fc: mov rbx, r13
    rbx = v2790;

    // 0x1816c78ff: xor rbx, r11
    rbx = t55;

    // 0x1816c7902: imul rbx, r11
    rbx = t56;

    // 0x1816c7906: mov rcx, rbx
    rcx = v3301;

    // 0x1816c7909: shr rcx, 0x3c
    rcx = t57;

    // 0x1816c790d: mov rdi, rbx
    rdi = v3301;

    // 0x1816c7910: shr rdi, 0x20
    rdi = t58;

    // 0x1816c7914: shr rdi, cl
    rdi = t59;

    // 0x1816c7917: imul r9, r8
    r9 = t60;

    // 0x1816c791b: xor rdi, rbx
    rdi = t61;

    // 0x1816c791e: imul rdi, r11
    rdi = t62;

    // 0x1816c7922: xor r9, rdi
    r9 = t63;

    // 0x1816c7931: xor r8, r9
    r8 = t64;

    // 0x1816c7934: setne cl
    rcx = t65;

    // 0x1816c7949: mov r11, r13
    r11 = v2790;

    // 0x1816c794c: xor r11, r9
    r11 = t66;

    // 0x1816c794f: imul r11, r9
    r11 = t67;

    // 0x1816c7953: mov rcx, r11
    rcx = v3392;

    // 0x1816c7956: shr rcx, 0x3c
    rcx = t68;

    // 0x1816c795a: mov rbx, r11
    rbx = v3392;

    // 0x1816c795d: shr rbx, 0x20
    rbx = t69;

    // 0x1816c7961: shr rbx, cl
    rbx = t70;

    // 0x1816c7964: xor rbx, r11
    rbx = t71;

    // 0x1816c7967: imul rbx, r9
    rbx = t72;

    // 0x1816c796b: xor rbx, rdi
    rbx = t73;

    // 0x1816c797a: xor r9, rbx
    r9 = t74;

    // 0x1816c797d: setne cl
    rcx = t75;

    // 0x1816c7992: mov rbx, r13
    rbx = v2790;

    // 0x1816c7995: xor rbx, r11
    rbx = t76;

    // 0x1816c7998: imul rbx, r11
    rbx = t77;

    // 0x1816c799c: mov rcx, rbx
    rcx = v3479;

    // 0x1816c799f: shr rcx, 0x3c
    rcx = t78;

    // 0x1816c79a3: mov r14, rbx
    r14 = v3479;

    // 0x1816c79a6: shr r14, 0x20
    r14 = t79;

    // 0x1816c79aa: shr r14, cl
    r14 = t80;

    // 0x1816c79ad: xor r14, rbx
    r14 = t81;

    // 0x1816c79b0: imul r14, r11
    r14 = t82;

    // 0x1816c79b4: xor r14, rdi
    r14 = t83;

    // 0x1816c79c4: xor rcx, r14
    rcx = t84;

    // 0x1816c79c7: setne r11b
    r11 = t85;

    // 0x1816c79d3: or r9, r8
    r9 = t86;

    // 0x1816c79d9: or r9, rcx
    r9 = t87;

    // 0x1816c79dc: sete r8b
    r8 = t88;

    // 0x1816c79e0: mov r11, r8
    r11 = v3576;

    // 0x1816c79ed: mov r9, r13
    r9 = v2790;

    // 0x1816c79f0: xor r9, r8
    r9 = t89;

    // 0x1816c79f3: imul r9, r8
    r9 = t90;

    // 0x1816c79f7: mov rcx, r9
    rcx = v3591;

    // 0x1816c79fa: shr rcx, 0x3c
    rcx = t91;

    // 0x1816c79fe: mov rbx, r9
    rbx = v3591;

    // 0x1816c7a01: shr rbx, 0x20
    rbx = t92;

    // 0x1816c7a05: shr rbx, cl
    rbx = t93;

    // 0x1816c7a08: and r11d, esi
    r11 = t94;

    // 0x1816c7a10: xor rbx, r9
    rbx = t95;

    // 0x1816c7a13: imul rbx, r8
    rbx = t96;

    // 0x1816c7a17: xor rbx, rdi
    rbx = t97;

    // 0x1816c7a1f: add rdx, rax
    rdx = t98;

    // 0x1816c7a22: mov rax, rbx
    rax = v3650;

    // 0x1816c7a25: sub rax, rdx
    rax = t99;

    // 0x1816c7a32: add r8, rax
    r8 = t100;

    // 0x1816c7a35: imul r8, r11
    r8 = t101;

    // 0x1816c7a65: mov r15, rcx
    r15 = v3747;

    // 0x1816c7a72: mov rdi, r13
    rdi = v2790;

    // 0x1816c7a75: xor rdi, rsi
    rdi = t102;

    // 0x1816c7a78: imul rdi, rsi
    rdi = t103;

    // 0x1816c7a7c: mov rcx, rdi
    rcx = v3762;

    // 0x1816c7a7f: shr rcx, 0x3c
    rcx = t104;

    // 0x1816c7a83: mov rax, rdi
    rax = v3762;

    // 0x1816c7a86: shr rax, 0x20
    rax = t105;

    // 0x1816c7a8a: shr rax, cl
    rax = t106;

    // 0x1816c7a8d: add r8, rdx
    r8 = t107;

    // 0x1816c7a90: xor rax, rdi
    rax = t108;

    // 0x1816c7a93: imul rax, rsi
    rax = t109;

    // 0x1816c7aa1: mov rsi, r13
    rsi = v2790;

    // 0x1816c7aa4: xor rsi, rdx
    rsi = t110;

    // 0x1816c7aa7: imul rsi, rdx
    rsi = t111;

    // 0x1816c7aab: mov rcx, rsi
    rcx = v3821;

    // 0x1816c7aae: shr rcx, 0x3c
    rcx = t112;

    // 0x1816c7ab2: mov rdi, rsi
    rdi = v3821;

    // 0x1816c7ab5: shr rdi, 0x20
    rdi = t113;

    // 0x1816c7ab9: shr rdi, cl
    rdi = t114;

    // 0x1816c7abc: xor rdi, rsi
    rdi = t115;

    // 0x1816c7abf: imul rdi, rdx
    rdi = t116;

    // 0x1816c7ac3: xor rdi, rax
    rdi = t117;

    // 0x1816c7ad0: xor rdx, rdi
    rdx = t118;

    // 0x1816c7add: mov r9, r13
    r9 = v2790;

    // 0x1816c7ae0: xor r9, rdi
    r9 = t119;

    // 0x1816c7ae3: imul r9, rdi
    r9 = t120;

    // 0x1816c7ae7: mov rcx, r9
    rcx = v3888;

    // 0x1816c7aea: shr rcx, 0x3c
    rcx = t121;

    // 0x1816c7aee: mov rsi, r9
    rsi = v3888;

    // 0x1816c7af1: shr rsi, 0x20
    rsi = t122;

    // 0x1816c7af5: shr rsi, cl
    rsi = t123;

    // 0x1816c7af8: xor rsi, r9
    rsi = t124;

    // 0x1816c7afb: imul rsi, rdi
    rsi = t125;

    // 0x1816c7aff: xor rsi, rax
    rsi = t126;

    // 0x1816c7b0c: mov r9, r13
    r9 = v2790;

    // 0x1816c7b14: xor r9, rdi
    r9 = t127;

    // 0x1816c7b17: imul r9, rdi
    r9 = t128;

    // 0x1816c7b1b: mov rcx, r9
    rcx = v3957;

    // 0x1816c7b1e: shr rcx, 0x3c
    rcx = t129;

    // 0x1816c7b22: mov r11, r9
    r11 = v3957;

    // 0x1816c7b25: shr r11, 0x20
    r11 = t130;

    // 0x1816c7b29: shr r11, cl
    r11 = t131;

    // 0x1816c7b36: xor rcx, rsi
    rcx = t132;

    // 0x1816c7b39: or rcx, rdx
    rcx = t133;

    // 0x1816c7b3c: xor r11, r9
    r11 = t134;

    // 0x1816c7b3f: imul r11, rdi
    r11 = t135;

    // 0x1816c7b43: xor r11, rax
    r11 = t136;

    // 0x1816c7b50: xor rdx, r11
    rdx = t137;

    // 0x1816c7b63: sub rdi, r8
    rdi = t138;

    // 0x1816c7b6e: imul rdi, rsi
    rdi = v4040;

    // 0x1816c7b74: or rdx, rcx
    rdx = t139;

    // 0x1816c7b77: sete sil
    rsi = t140;

    // 0x1816c7b85: mov r9, r13
    r9 = v2790;

    // 0x1816c7b88: xor r9, rdx
    r9 = t141;

    // 0x1816c7b8b: imul r9, rdx
    r9 = t142;

    // 0x1816c7b8f: mov rcx, r9
    rcx = v4092;

    // 0x1816c7b92: shr rcx, 0x3c
    rcx = t143;

    // 0x1816c7b96: mov r14, r9
    r14 = v4092;

    // 0x1816c7b99: shr r14, 0x20
    r14 = t144;

    // 0x1816c7b9d: shr r14, cl
    r14 = t145;

    // 0x1816c7ba0: and r15d, esi
    r15 = t146;

    // 0x1816c7ba8: xor r14, r9
    r14 = t147;

    // 0x1816c7bab: imul r14, rdx
    r14 = t148;

    // 0x1816c7baf: xor r14, rax
    r14 = t149;

    // 0x1816c7bb2: mov rax, r14
    rax = v4151;

    // 0x1816c7bb5: sub rax, r8
    rax = t150;

    // 0x1816c7bb8: sub rax, rdi
    rax = t151;

    // 0x1816c7bc5: add rsi, rax
    rsi = t152;

    // 0x1816c7bc8: imul rsi, r15
    rsi = t153;

    // 0x1816c7bd9: seta r11b
    r11 = t154;

    // 0x1816c7bdd: mov rbp, qword ptr [r12 + 0xb8]
    rbp = v2054;

    // 0x1816c7bef: mov rbx, rbp
    rbx = v4202;

    // 0x1816c7bf2: xor rbx, r9
    rbx = t155;

    // 0x1816c7bf5: imul rbx, r9
    rbx = t156;

    // 0x1816c7bf9: mov rcx, rbx
    rcx = v4215;

    // 0x1816c7bfc: shr rcx, 0x3c
    rcx = t157;

    // 0x1816c7c00: mov rax, rbx
    rax = v4215;

    // 0x1816c7c03: shr rax, 0x20
    rax = t158;

    // 0x1816c7c07: shr rax, cl
    rax = t159;

    // 0x1816c7c0a: xor rax, rbx
    rax = t160;

    // 0x1816c7c0d: imul rax, r9
    rax = t161;

    // 0x1816c7c1b: mov rbx, rbp
    rbx = v4202;

    // 0x1816c7c1e: xor rbx, r9
    rbx = t162;

    // 0x1816c7c21: imul rbx, r9
    rbx = t163;

    // 0x1816c7c25: mov rcx, rbx
    rcx = v4266;

    // 0x1816c7c28: shr rcx, 0x3c
    rcx = t164;

    // 0x1816c7c2c: mov r15, rbx
    r15 = v4266;

    // 0x1816c7c2f: shr r15, 0x20
    r15 = t165;

    // 0x1816c7c33: shr r15, cl
    r15 = t166;

    // 0x1816c7c36: xor r15, rbx
    r15 = t167;

    // 0x1816c7c39: imul r15, r9
    r15 = t168;

    // 0x1816c7c3d: xor r15, rax
    r15 = t169;

    // 0x1816c7c4a: xor r9, r15
    r9 = t170;

    // 0x1816c7c57: mov r15, rbp
    r15 = v4202;

    // 0x1816c7c5a: xor r15, rbx
    r15 = t171;

    // 0x1816c7c5d: imul r15, rbx
    r15 = t172;

    // 0x1816c7c61: mov rcx, r15
    rcx = v4333;

    // 0x1816c7c64: shr rcx, 0x3c
    rcx = t173;

    // 0x1816c7c6d: mov r12, r15
    r12 = v4333;

    // 0x1816c7c70: shr r12, 0x20
    r12 = t174;

    // 0x1816c7c74: shr r12, cl
    r12 = t175;

    // 0x1816c7c77: xor r12, r15
    r12 = t176;

    // 0x1816c7c7a: imul r12, rbx
    r12 = t177;

    // 0x1816c7c7e: xor r12, rax
    r12 = t178;

    // 0x1816c7c8b: xor rcx, r12
    rcx = t179;

    // 0x1816c7c99: lea r13, [rdi + rsi]
    r13 = t180;

    // 0x1816c7c9d: add r13, r8
    r13 = t181;

    // 0x1816c7caa: sub rbx, r13
    rbx = t182;

    // 0x1816c7cb5: imul rbx, rdx
    rbx = v4432;

    // 0x1816c7cb9: or rcx, r9
    rcx = t183;

    // 0x1816c7cbc: sete r9b
    r9 = t184;

    // 0x1816c7cca: mov rdx, rbp
    rdx = v4202;

    // 0x1816c7ccd: xor rdx, r15
    rdx = t185;

    // 0x1816c7cd0: imul rdx, r15
    rdx = t186;

    // 0x1816c7cd4: mov rcx, rdx
    rcx = v4477;

    // 0x1816c7cd7: shr rcx, 0x3c
    rcx = t187;

    // 0x1816c7cdb: mov r12, rdx
    r12 = v4477;

    // 0x1816c7cde: shr r12, 0x20
    r12 = t188;

    // 0x1816c7ce2: shr r12, cl
    r12 = t189;

    // 0x1816c7ce5: xor r12, rdx
    r12 = t190;

    // 0x1816c7ce8: imul r12, r15
    r12 = t191;

    // 0x1816c7cec: and r9b, r11b
    r9 = t192;

    // 0x1816c7cef: xor r12, rax
    r12 = t193;

    // 0x1816c7d04: sete dl
    rdx = t194;

    // 0x1816c7d07: movzx ecx, r9b
    rcx = t195;

    // 0x1816c7d0b: and edx, ecx
    rdx = t196;

    // 0x1816c7d0d: mov r11, rdx
    r11 = v4550;

    // 0x1816c7d1a: xor rbp, rdx
    rbp = t197;

    // 0x1816c7d1d: imul rbp, rdx
    rbp = t198;

    // 0x1816c7d21: mov rcx, rbp
    rcx = v4568;

    // 0x1816c7d24: shr rcx, 0x3c
    rcx = t199;

    // 0x1816c7d28: mov r9, rbp
    r9 = v4568;

    // 0x1816c7d2b: shr r9, 0x20
    r9 = t200;

    // 0x1816c7d2f: shr r9, cl
    r9 = t201;

    // 0x1816c7d32: xor r9, rbp
    r9 = t202;

    // 0x1816c7d35: imul r9, rdx
    r9 = t203;

    // 0x1816c7d39: xor r9, rax
    r9 = t204;

    // 0x1816c7d3c: sub r9, r8
    r9 = t205;

    // 0x1816c7d3f: sub r9, rdi
    r9 = t206;

    // 0x1816c7d42: sub r9, rsi
    r9 = t207;

    // 0x1816c7d45: sub r9, rbx
    r9 = t208;

    // 0x1816c7d52: add rax, r9
    rax = t209;

    // 0x1816c7d55: mov r9, qword ptr [rsp + 0x20]
    r9 = v2673;

    // 0x1816c7d5a: mov rcx, qword ptr [r9]
    rcx = v2710;

    // 0x1816c7d62: add r13, rcx
    r13 = t210;

    // 0x1816c7d65: add r13, rbx
    r13 = t211;

    // 0x1816c7d72: add rcx, r13
    rcx = t212;

    // 0x1816c7d7a: imul rax, r11
    rax = t213;

    // 0x1816c7d7e: add rcx, rax
    rcx = t214;

    // 0x1816c7d81: mov rbp, rcx
    rbp = v4713;

    // 0x1816c7d99: mov rax, qword ptr [r9 + 0x38]
    rax = v2050;

    // 0x1816c7d9d: sub rax, rcx
    rax = t215;

    // 0x1816c7daa: add rax, rsi
    rax = t216;

    // 0x1816c7dad: mov rdx, qword ptr [rsp + 0x38]
    rdx = v4048;

    // 0x1816c7db2: mov r10, qword ptr [rsp + 8]
    r10 = v3136;

    // 0x1816c7db7: or rdx, r10
    rdx = t217;

    // 0x1816c7dba: mov rbx, qword ptr [rsp + 0x30]
    rbx = v4122;

    // 0x1816c7dbf: or rdx, rbx
    rdx = t218;

    // 0x1816c7dc2: mov r15, qword ptr [rsp + 0x28]
    r15 = v3216;

    // 0x1816c7dc7: or r15, qword ptr [rsp + 0x58]
    r15 = t219;

    // 0x1816c7dcc: or rdx, r15
    rdx = t220;

    // 0x1816c7dd4: imul rdx, rax
    rdx = t221;

    // 0x1816c7dd8: mov rdi, qword ptr [r9 + 0xf0]
    rdi = v2247;

    // 0x1816c7ddf: sub rdi, rdx
    rdi = t222;

    // 0x1816c7de2: sub rdi, rcx
    rdi = t223;

    // 0x1816c7de5: add rdi, rsi
    rdi = t224;

    // 0x1816c7de8: imul rdi, qword ptr [rsp]
    rdi = v4832;

    // 0x1816c7ded: sub rax, rdi
    rax = t225;

    // 0x1816c7df0: sub rax, rdx
    rax = t226;

    // 0x1816c7df3: add rdx, rcx
    rdx = t227;

    // 0x1816c7df6: add rdx, rdi
    rdx = t228;

    // 0x1816c7e03: add rcx, rdx
    rcx = t229;

    // 0x1816c7e06: imul rax, r11
    rax = t230;

    // 0x1816c7e0a: add rcx, rax
    rcx = t231;

    // 0x1816c7e17: mov r13, qword ptr [rsp + 0x78]
    r13 = v2790;

    // 0x1816c7e1c: mov rsi, r13
    rsi = v4900;

    // 0x1816c7e1f: and rsi, rax
    rsi = t232;

    // 0x1816c7e22: add rsi, rsi
    rsi = t233;

    // 0x1816c7e25: add rax, r13
    rax = t234;

    // 0x1816c7e28: mov rdx, rax
    rdx = v4919;

    // 0x1816c7e2b: sub rax, rsi
    rax = t235;

    // 0x1816c7e38: mov rdi, r13
    rdi = v4900;

    // 0x1816c7e3b: and rdi, rsi
    rdi = t236;

    // 0x1816c7e3e: and rdx, rsi
    rdx = t237;

    // 0x1816c7e41: and rax, rsi
    rax = t238;

    // 0x1816c7e44: mov r8, r13
    r8 = v4900;

    // 0x1816c7e47: shr r8, 0x23
    r8 = t239;

    // 0x1816c7e4b: mov r11, r13
    r11 = v4900;

    // 0x1816c7e4e: shr r11, 0x22
    r11 = t240;

    // 0x1816c7e52: mov esi, r11d
    rsi = t241;

    // 0x1816c7e55: and esi, 0x7af012
    rsi = t242;

    // 0x1816c7e61: seta r12b
    r12 = t243;

    // 0x1816c7e65: or r12d, esi
    r12 = t244;

    // 0x1816c7e6b: mov rdx, r9
    rdx = v4657;

    // 0x1816c7e6e: mov rsi, qword ptr [r9 + 0x78]
    rsi = v2048;

    // 0x1816c7e72: mov rdi, qword ptr [r9 + 0x80]
    rdi = v2049;

    // 0x1816c7e7e: mov rdi, qword ptr [r9 + 0xa0]
    rdi = v2055;

    // 0x1816c7e91: mov rdi, qword ptr [rdx + 0x120]
    rdi = v2058;

    // 0x1816c7ea0: mov rdi, qword ptr [rdx + 0x170]
    rdi = v2411;

    // 0x1816c7eb6: adc r8d, 0
    r8 = t245;

    // 0x1816c7eba: sub r8d, r12d
    r8 = t246;

    // 0x1816c7ebd: add r8d, 0x103d7809
    r8 = t247;

    // 0x1816c7ec4: shl r8, 0x23
    r8 = t248;

    // 0x1816c7ec8: or r8, rax
    r8 = t249;

    // 0x1816c7ed5: imul rdx, rsi
    rdx = t250;

    // 0x1816c7ed9: mov rcx, rsi
    rcx = v5026;

    // 0x1816c7edc: sub rcx, r8
    rcx = t251;

    // 0x1816c7edf: mov rax, rcx
    rax = v5153;

    // 0x1816c7ee2: imul rax, r10
    rax = t252;

    // 0x1816c7ee6: add r8, rax
    r8 = t253;

    // 0x1816c7ee9: sub r9, r8
    r9 = t254;

    // 0x1816c7eec: imul r9, r15
    r9 = t255;

    // 0x1816c7ef0: add rax, r9
    rax = t256;

    // 0x1816c7ef3: sub rcx, rax
    rcx = t257;

    // 0x1816c7ef6: mov esi, r13d
    rsi = t258;

    // 0x1816c7ef9: and esi, 0x10b6839c
    rsi = t259;

    // 0x1816c7eff: add esi, esi
    rsi = t260;

    // 0x1816c7f0b: lea rax, [r12 + r13]
    rax = t261;

    // 0x1816c7f0f: mov rbp, rax
    rbp = v5225;

    // 0x1816c7f12: sub rax, rsi
    rax = t262;

    // 0x1816c7f15: sub rdx, r8
    rdx = t263;

    // 0x1816c7f18: sub rdx, r9
    rdx = t264;

    // 0x1816c7f1b: mov r15, qword ptr [rsp + 0x38]
    r15 = v4048;

    // 0x1816c7f20: imul rdx, r15
    rdx = v5245;

    // 0x1816c7f24: lea rsi, [r8 + r9]
    rsi = t265;

    // 0x1816c7f28: add rsi, rdx
    rsi = t266;

    // 0x1816c7f2b: sub rcx, rdx
    rcx = t267;

    // 0x1816c7f2e: mov rdi, rcx
    rdi = v5269;

    // 0x1816c7f31: imul rdi, rbx
    rdi = t268;

    // 0x1816c7f35: add rsi, rdi
    rsi = t269;

    // 0x1816c7f42: and rbp, r10
    rbp = t270;

    // 0x1816c7f45: shr r13, 0x21
    r13 = t271;

    // 0x1816c7f49: and r13d, 0x2e1d9343
    r13 = t272;

    // 0x1816c7f53: adc r11d, 0
    r11 = t273;

    // 0x1816c7f57: and rax, r10
    rax = t274;

    // 0x1816c7f5d: sbb r11d, r13d
    r11 = t275;

    // 0x1816c7f60: sub rax, r8
    rax = t276;

    // 0x1816c7f63: add r11d, 0x370ec9a1
    r11 = t277;

    // 0x1816c7f6a: shl r11, 0x22
    r11 = t278;

    // 0x1816c7f6e: add rax, r11
    rax = t279;

    // 0x1816c7f71: sub rax, r9
    rax = t280;

    // 0x1816c7f74: sub rax, rdx
    rax = t281;

    // 0x1816c7f77: sub rax, rdi
    rax = t282;

    // 0x1816c7f7a: sub rcx, rdi
    rcx = t283;

    // 0x1816c7f7d: mov r9, qword ptr [rsp]
    r9 = v4440;

    // 0x1816c7f81: imul rax, r9
    rax = v5404;

    // 0x1816c7f85: add rsi, rax
    rsi = t284;

    // 0x1816c7f88: sub rcx, rax
    rcx = t285;

    // 0x1816c7f8b: mov r11, qword ptr [rsp + 0x70]
    r11 = v4557;

    // 0x1816c7f90: imul rcx, r11
    rcx = t286;

    // 0x1816c7f94: add rcx, rsi
    rcx = t287;

    // 0x1816c7f97: mov r12, qword ptr [rsp + 0x20]
    r12 = v2673;

    // 0x1816c7fab: mov rbp, qword ptr [rsp + 0x40]
    rbp = v3101;

    // 0x1816c7fbd: mov rbx, qword ptr [rsp + 0x68]
    rbx = v5028;

    // 0x1816c7fc2: imul rcx, rbx
    rcx = t288;

    // 0x1816c7fc6: sub rbx, rax
    rbx = t289;

    // 0x1816c7fd3: lea rdi, [rbx + rsi]
    rdi = t290;

    // 0x1816c7fd7: imul rdi, qword ptr [rsp + 8]
    rdi = t291;

    // 0x1816c7fdd: add rax, rdi
    rax = t292;

    // 0x1816c7fe0: mov r8, rsi
    r8 = v5496;

    // 0x1816c7fe3: sub r8, rax
    r8 = t293;

    // 0x1816c7fe6: mov rdx, qword ptr [rsp + 0x48]
    rdx = v5041;

    // 0x1816c7feb: add rdx, r8
    rdx = t294;

    // 0x1816c7fee: imul rdx, qword ptr [rsp + 0x60]
    rdx = t295;

    // 0x1816c7ff4: add rcx, r8
    rcx = t296;

    // 0x1816c7ff7: add rdi, rdx
    rdi = t297;

    // 0x1816c7ffa: sub rbx, rdi
    rbx = t298;

    // 0x1816c7ffd: sub rcx, rdx
    rcx = t299;

    // 0x1816c8000: imul rcx, r15
    rcx = v5560;

    // 0x1816c8004: sub rbx, rcx
    rbx = t300;

    // 0x1816c8007: add rbx, rsi
    rbx = t301;

    // 0x1816c800a: mov rsi, rbx
    rsi = v5580;

    // 0x1816c800d: mov r10, qword ptr [rsp + 0x30]
    r10 = v4122;

    // 0x1816c8012: imul rsi, r10
    rsi = t302;

    // 0x1816c8023: sub rdi, rax
    rdi = t303;

    // 0x1816c8026: sub rdi, rdx
    rdi = t304;

    // 0x1816c8029: sub rdi, rcx
    rdi = t305;

    // 0x1816c802c: sub rdi, rsi
    rdi = t306;

    // 0x1816c8039: add r8, rdi
    r8 = t307;

    // 0x1816c803c: add rdx, rax
    rdx = t308;

    // 0x1816c803f: add rdx, rcx
    rdx = t309;

    // 0x1816c8042: sub rbx, rsi
    rbx = t310;

    // 0x1816c8045: add rdx, rsi
    rdx = t311;

    // 0x1816c8048: imul r8, r9
    r8 = v5639;

    // 0x1816c804c: sub rbx, r8
    rbx = t312;

    // 0x1816c804f: add rdx, r8
    rdx = t313;

    // 0x1816c805c: add rax, rdx
    rax = t314;

    // 0x1816c805f: imul rbx, r11
    rbx = t315;

    // 0x1816c8063: mov rdx, r11
    rdx = v5442;

    // 0x1816c8066: add rax, rbx
    rax = t316;

    // 0x1816c8071: mov rax, qword ptr [rsp + 0xa8]
    rax = v3368;

    // 0x1816c8079: or rax, qword ptr [rsp + 0xa0]
    rax = t317;

    // 0x1816c8081: mov r12, qword ptr [rsp + 0x98]
    r12 = v3542;

    // 0x1816c8089: or r12, rax
    r12 = t318;

    // 0x1816c808c: or r12, qword ptr [rsp + 0x18]
    r12 = v5745;

    // 0x1816c8091: mov rax, qword ptr [rsp + 0x10]
    rax = v3650;

    // 0x1816c8096: sub r14, rax
    r14 = t319;

    // 0x1816c8099: mov rcx, qword ptr [rsp + 0x50]
    rcx = v4659;

    // 0x1816c809e: add rax, rcx
    rax = t320;

    // 0x1816c80b0: sub rsi, rax
    rsi = t321;

    // 0x1816c80b3: mov r13, r15
    r13 = v5253;

    // 0x1816c80b6: imul rsi, r15
    rsi = v5792;

    // 0x1816c80ba: sub r14, rsi
    r14 = t322;

    // 0x1816c80c7: add rax, r14
    rax = t323;

    // 0x1816c80ca: imul rax, r10
    rax = t324;

    // 0x1816c80dd: imul rdi, qword ptr [rsp + 8]
    rdi = t325;

    // 0x1816c80ed: add r15, rdi
    r15 = t326;

    // 0x1816c80f0: imul r15, qword ptr [rsp + 0x28]
    r15 = v5847;

    // 0x1816c80f6: sub rdi, r15
    rdi = t327;

    // 0x1816c8103: add r8, rdi
    r8 = t328;

    // 0x1816c8106: mov rbp, qword ptr [rsp + 0x58]
    rbp = v3621;

    // 0x1816c810b: imul r8, rbp
    r8 = t329;

    // 0x1816c810f: sub rdi, r8
    rdi = t330;

    // 0x1816c811c: add r9, rdi
    r9 = t331;

    // 0x1816c811f: imul r9, r13
    r9 = v5893;

    // 0x1816c8123: sub rdi, r9
    rdi = t332;

    // 0x1816c8130: add r11, rdi
    r11 = t333;

    // 0x1816c8133: imul r11, r10
    r11 = t334;

    // 0x1816c8137: or r10, qword ptr [rsp]
    r10 = t335;

    // 0x1816c813b: or r12, r13
    r12 = t336;

    // 0x1816c813e: or r12, r10
    r12 = t337;

    // 0x1816c8141: or r12, rdx
    r12 = t338;

    // 0x1816c814e: imul rbx, r12
    rbx = t339;

    // 0x1816c815c: add r14, rbx
    r14 = t340;

    // 0x1816c815f: imul r14, qword ptr [rsp + 0x48]
    r14 = t341;

    // 0x1816c8165: mov rcx, qword ptr [rsp + 0x20]
    rcx = v2673;

    // 0x1816c8171: mov r12, qword ptr [rsp + 0x80]
    r12 = v5069;

    // 0x1816c818a: mov rax, qword ptr [rsp + 0x88]
    rax = v5056;

    // 0x1816c8192: sub rbx, rax
    rbx = t342;

    // 0x1816c8195: imul rbx, qword ptr [rsp + 0x28]
    rbx = v6000;

    // 0x1816c819b: sub r14, rax
    r14 = t342;

    // 0x1816c819e: sub r14, rbx
    r14 = t343;

    // 0x1816c81a1: imul r14, rbp
    r14 = t344;

    // 0x1816c81a5: add r14, rbx
    r14 = t345;

    // 0x1816c81a8: add rax, r14
    rax = t346;

    // 0x1816c81ab: or r13, rdx
    r13 = t347;

    // 0x1816c81ae: or r13, r10
    r13 = t348;

    // 0x1816c81b1: neg r14
    r14 = t349;

    // 0x1816c81b4: imul r14, r13
    r14 = t350;

    // 0x1816c81b8: add r14, rax
    r14 = t351;

    // 0x1816c81c2: mov rax, qword ptr [rsp + 0x40]
    rax = v3101;

    // 0x1816c81d1: or rbx, qword ptr [rsp + 0xb0]
    rbx = v3717;

    // 0x1816c81d9: or rbx, rdx
    rbx = v5713;

    // 0x1816c81dc: or rbx, r10
    rbx = t352;

    // 0x1816c81e9: imul r10, rbx
    r10 = t353;

    // 0x1816c81f7: add rbx, r10
    rbx = t354;

    // 0x1816c81fe: mov r12, rcx
    r12 = v5975;

    // 0x1816c8208: add rsi, qword ptr [rsp + 0x18]
    rsi = t355;

    // 0x1816c8217: add rcx, rsi
    rcx = t356;

    // 0x1816c821a: add rcx, qword ptr [rsp + 0x10]
    rcx = t357;

    // 0x1816c8248: imul rax, qword ptr [rsp + 8]
    rax = t358;

    // 0x1816c824e: sub rdi, r11
    rdi = t359;

    // 0x1816c825b: add rcx, rdi
    rcx = t360;

    // 0x1816c825e: imul rcx, qword ptr [rsp]
    rcx = v6236;

    // 0x1816c8263: sub rdi, rcx
    rdi = t361;

    // 0x1816c8270: add rsi, rdi
    rsi = t362;

    // 0x1816c8273: imul rsi, rdx
    rsi = t363;

    // 0x1816c8277: add rax, qword ptr [r12 + 0x50]
    rax = t364;

    // 0x1816c827c: add rax, r15
    rax = t365;

    // 0x1816c827f: add rax, r8
    rax = t366;

    // 0x1816c8282: add rax, r9
    rax = t367;

    // 0x1816c8285: add rax, r11
    rax = t368;

    // 0x1816c8288: add rax, rcx
    rax = t369;

    // 0x1816c828b: add rax, rsi
    rax = t370;

    // 0x1816c8298: add rcx, rax
    rcx = t371;

    // 0x1816c829b: add rcx, qword ptr [rsp + 0x90]
    rcx = t372;

    // 0x1816c82aa: pop rbp
    rbp = v2057;

    // 0x1803bcb3a: mov rsp, r12
    rsp = v6149;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v4890;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5448;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5715;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v5971;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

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
    rsi = v6074;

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
    rax = v6145;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1801975d8: mov r15, rcx
    r15 = v6384;

    // 0x1801975e5: movabs r12, 0xb24ed861324edbb3
    r12 = 0xb24ed861324edbb3;

    // 0x180197603: mov rdx, rcx
    rdx = v6384;

    // 0x180197606: imul rdx, rax
    rdx = t373;

    // 0x18019760a: mov r13, rdx
    r13 = v6586;

    // 0x18019760d: shr r13, 0x20
    r13 = t374;

    // 0x180197611: mov rcx, rdx
    rcx = v6586;

    // 0x180197614: shr rcx, 0x3c
    rcx = t375;

    // 0x180197618: shr r13, cl
    r13 = t376;

    // 0x18019761b: xor r13, rdx
    r13 = t377;

    // 0x18019761e: imul r13, rax
    r13 = t378;

    // 0x180197622: xor r13, r15
    r13 = t379;

    // 0x18019762f: imul rax, r13
    rax = t380;

    // 0x18019763a: neg rax
    rax = t381;

    // 0x18019763d: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x18019764b: imul rax, r13
    rax = t382;

    // 0x180197656: neg rax
    rax = t383;

    // 0x180197662: imul rdi, r13
    rdi = t384;

    // 0x18019766d: neg rdi
    rdi = t385;

    // 0x180197670: mov rdx, qword ptr [rax + rdi]
    rdx = 0x0;

    // 0x18019767e: imul rax, r13
    rax = t386;

    // 0x18019768c: xor rbx, r15
    rbx = t387;

    // 0x18019768f: xor rbx, rax
    rbx = t388;

    // 0x180197692: imul rsi, r13
    rsi = t389;

    // 0x18019769d: sub rax, rsi
    rax = t390;

    // 0x1801976a0: mov r8, rbx
    r8 = v6711;

    // 0x1801976a3: call rax
    rsp = 0x7fff001fef68;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t391;
    *(uint8_t*)0x7fff001fee4e = t392;
    *(uint8_t*)0x7fff001fee4d = t393;
    *(uint8_t*)0x7fff001fee4c = t394;
    *(uint8_t*)0x7fff001fee4b = t395;
    *(uint8_t*)0x7fff001fee4a = t396;
    *(uint8_t*)0x7fff001fee49 = t397;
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
    *(uint8_t*)0x7fff001fee7f = t398;
    *(uint8_t*)0x7fff001fee7e = t399;
    *(uint8_t*)0x7fff001fee7d = t400;
    *(uint8_t*)0x7fff001fee7c = t401;
    *(uint8_t*)0x7fff001fee7b = t402;
    *(uint8_t*)0x7fff001fee7a = t403;
    *(uint8_t*)0x7fff001fee79 = t404;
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
    *(uint8_t*)0x7fff001fee27 = t405;
    *(uint8_t*)0x7fff001fee26 = t406;
    *(uint8_t*)0x7fff001fee25 = t407;
    *(uint8_t*)0x7fff001fee24 = t408;
    *(uint8_t*)0x7fff001fee23 = t409;
    *(uint8_t*)0x7fff001fee22 = t410;
    *(uint8_t*)0x7fff001fee21 = t411;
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
    *(uint8_t*)0x7fff001feebf = t412;
    *(uint8_t*)0x7fff001feebe = t413;
    *(uint8_t*)0x7fff001feebd = t414;
    *(uint8_t*)0x7fff001feebc = t415;
    *(uint8_t*)0x7fff001feebb = t416;
    *(uint8_t*)0x7fff001feeba = t417;
    *(uint8_t*)0x7fff001feeb9 = t418;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t419;
    *(uint8_t*)0x7fff001feec6 = t420;
    *(uint8_t*)0x7fff001feec5 = t421;
    *(uint8_t*)0x7fff001feec4 = t422;
    *(uint8_t*)0x7fff001feec3 = t423;
    *(uint8_t*)0x7fff001feec2 = t424;
    *(uint8_t*)0x7fff001feec1 = t425;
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
    *(uint8_t*)0x7fff001feee7 = t426;
    *(uint8_t*)0x7fff001feee6 = t427;
    *(uint8_t*)0x7fff001feee5 = t428;
    *(uint8_t*)0x7fff001feee4 = t429;
    *(uint8_t*)0x7fff001feee3 = t430;
    *(uint8_t*)0x7fff001feee2 = t431;
    *(uint8_t*)0x7fff001feee1 = t432;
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
    *(uint8_t*)0x7fff001feeff = t433;
    *(uint8_t*)0x7fff001feefe = t434;
    *(uint8_t*)0x7fff001feefd = t435;
    *(uint8_t*)0x7fff001feefc = t436;
    *(uint8_t*)0x7fff001feefb = t437;
    *(uint8_t*)0x7fff001feefa = t438;
    *(uint8_t*)0x7fff001feef9 = t439;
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
    *(uint8_t*)0x7fff001fef0f = t440;
    *(uint8_t*)0x7fff001fef0e = t441;
    *(uint8_t*)0x7fff001fef0d = t442;
    *(uint8_t*)0x7fff001fef0c = t443;
    *(uint8_t*)0x7fff001fef0b = t444;
    *(uint8_t*)0x7fff001fef0a = t445;
    *(uint8_t*)0x7fff001fef09 = t446;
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
    *(uint8_t*)0x7fff001fef37 = t447;
    *(uint8_t*)0x7fff001fef36 = t448;
    *(uint8_t*)0x7fff001fef35 = t449;
    *(uint8_t*)0x7fff001fef34 = t450;
    *(uint8_t*)0x7fff001fef33 = t451;
    *(uint8_t*)0x7fff001fef32 = t452;
    *(uint8_t*)0x7fff001fef31 = t453;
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
    *(uint8_t*)0x7fff001fef67 = t454;
    *(uint8_t*)0x7fff001fef66 = t455;
    *(uint8_t*)0x7fff001fef65 = t456;
    *(uint8_t*)0x7fff001fef64 = t457;
    *(uint8_t*)0x7fff001fef63 = t458;
    *(uint8_t*)0x7fff001fef62 = t459;
    *(uint8_t*)0x7fff001fef61 = t460;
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
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t461;
    *(uint8_t*)0x7fff001fef7e = t462;
    *(uint8_t*)0x7fff001fef7d = t463;
    *(uint8_t*)0x7fff001fef7c = t464;
    *(uint8_t*)0x7fff001fef7b = t465;
    *(uint8_t*)0x7fff001fef7a = t466;
    *(uint8_t*)0x7fff001fef79 = t467;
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
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t468;
    *(uint8_t*)0x7fff001fefbe = t469;
    *(uint8_t*)0x7fff001fefbd = t470;
    *(uint8_t*)0x7fff001fefbc = t471;
    *(uint8_t*)0x7fff001fefbb = t472;
    *(uint8_t*)0x7fff001fefba = t473;
    *(uint8_t*)0x7fff001fefb9 = t474;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803cd954: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180f6b6a0: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180f6b6b1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1816c7735: push rbp
    *(uint8_t*)0x7fff001fee37 = t468;
    *(uint8_t*)0x7fff001fee36 = t469;
    *(uint8_t*)0x7fff001fee35 = t470;
    *(uint8_t*)0x7fff001fee34 = t471;
    *(uint8_t*)0x7fff001fee33 = t472;
    *(uint8_t*)0x7fff001fee32 = t473;
    *(uint8_t*)0x7fff001fee31 = t474;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1816c786c: cmp r9, rcx
    *(bytes<0>*)<sym> = t475;

    // 0x1816c7877: and ecx, esi
    *(bytes<0>*)<sym> = t476;

    // 0x1816c7879: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fed87 = t477;
    *(uint8_t*)0x7fff001fed86 = t478;
    *(uint8_t*)0x7fff001fed85 = t479;
    *(uint8_t*)0x7fff001fed84 = t480;
    *(uint8_t*)0x7fff001fed83 = t481;
    *(uint8_t*)0x7fff001fed82 = t482;
    *(uint8_t*)0x7fff001fed81 = t483;
    *(uint64_t*)0x7fff001fed80 = v3136;

    // 0x1816c788e: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x953c94e1916c490d;

    // 0x1816c7894: mov qword ptr [rsp + 0x18], rdx
    *(uint64_t*)0x7fff001fed90 = v3175;

    // 0x1816c78a5: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x953c94e1916c490e;

    // 0x1816c78b4: mov qword ptr [rsp + 0x28], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3216;

    // 0x1816c7937: mov qword ptr [rsp + 0xa8], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v3368;

    // 0x1816c7980: mov qword ptr [rsp + 0xa0], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v3455;

    // 0x1816c79cb: mov qword ptr [rsp + 0x98], r11
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v3542;

    // 0x1816c7a08: and r11d, esi
    *(bytes<0>*)<sym> = t484;

    // 0x1816c7a0b: mov qword ptr [rsp + 0x58], r11
    *(uint8_t*)0x7fff001fedd7 = t485;
    *(uint8_t*)0x7fff001fedd6 = t486;
    *(uint8_t*)0x7fff001fedd5 = t487;
    *(uint8_t*)0x7fff001fedd4 = t488;
    *(uint8_t*)0x7fff001fedd3 = t489;
    *(uint8_t*)0x7fff001fedd2 = t490;
    *(uint8_t*)0x7fff001fedd1 = t491;
    *(uint64_t*)0x7fff001fedd0 = v3621;

    // 0x1816c7a1a: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fed8f = t492;
    *(uint8_t*)0x7fff001fed8e = t493;
    *(uint8_t*)0x7fff001fed8d = t494;
    *(uint8_t*)0x7fff001fed8c = t495;
    *(uint8_t*)0x7fff001fed8b = t496;
    *(uint8_t*)0x7fff001fed8a = t497;
    *(uint8_t*)0x7fff001fed89 = t498;
    *(uint64_t*)0x7fff001fed88 = v3650;

    // 0x1816c7a45: cmp r10, rax
    *(bytes<0>*)<sym> = 0x61a506aa70e9b963;

    // 0x1816c7a4b: mov qword ptr [rsp + 0xb0], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v3717;

    // 0x1816c7a5f: cmp r10, rax
    *(bytes<0>*)<sym> = 0x61a506aa70e9b964;

    // 0x1816c7b0f: mov qword ptr [rsp + 0x78], r13
    *(uint8_t*)0x7fff001fedf7 = t499;
    *(uint8_t*)0x7fff001fedf6 = t500;
    *(uint8_t*)0x7fff001fedf5 = t501;
    *(uint8_t*)0x7fff001fedf4 = t502;
    *(uint8_t*)0x7fff001fedf3 = t503;
    *(uint8_t*)0x7fff001fedf2 = t504;
    *(uint8_t*)0x7fff001fedf1 = t505;
    *(uint64_t*)0x7fff001fedf0 = v2790;

    // 0x1816c7b69: mov qword ptr [rsp + 0x38], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4048;

    // 0x1816c7ba0: and r15d, esi
    *(bytes<0>*)<sym> = t506;

    // 0x1816c7ba3: mov qword ptr [rsp + 0x30], r15
    *(uint8_t*)0x7fff001fedaf = t507;
    *(uint8_t*)0x7fff001fedae = t508;
    *(uint8_t*)0x7fff001fedad = t509;
    *(uint8_t*)0x7fff001fedac = t510;
    *(uint8_t*)0x7fff001fedab = t511;
    *(uint8_t*)0x7fff001fedaa = t512;
    *(uint8_t*)0x7fff001feda9 = t513;
    *(uint64_t*)0x7fff001feda8 = v4122;

    // 0x1816c7bd6: cmp r10, rax
    *(bytes<0>*)<sym> = 0x39356ba3b1e645a6;

    // 0x1816c7c68: mov qword ptr [rsp + 0x20], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v2673;

    // 0x1816c7c91: mov qword ptr [rsp + 0x40], r10
    *(uint8_t*)0x7fff001fedbf = 0xcf;
    *(uint8_t*)0x7fff001fedbe = 0x3c;
    *(uint8_t*)0x7fff001fedbd = 0xf6;
    *(uint8_t*)0x7fff001fedbc = 0xd9;
    *(uint8_t*)0x7fff001fedbb = 0xba;
    *(uint8_t*)0x7fff001fedba = 0x1c;
    *(uint8_t*)0x7fff001fedb9 = 0xb3;
    *(uint64_t*)0x7fff001fedb8 = v3101;

    // 0x1816c7cb1: mov qword ptr [rsp], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4440;

    // 0x1816c7cfc: cmp r12, rcx
    *(bytes<0>*)<sym> = t514;

    // 0x1816c7d07: movzx ecx, r9b
    *(bytes<0>*)<sym> = t515;
    *(bytes<0>*)<sym> = t516;

    // 0x1816c7d0b: and edx, ecx
    *(bytes<0>*)<sym> = t517;

    // 0x1816c7d5d: mov qword ptr [rsp + 0x50], rcx
    *(uint8_t*)0x7fff001fedcf = 0x88;
    *(uint8_t*)0x7fff001fedce = 0xdc;
    *(uint8_t*)0x7fff001fedcd = 0xc3;
    *(uint8_t*)0x7fff001fedcc = 0xf7;
    *(uint8_t*)0x7fff001fedcb = 0x7a;
    *(uint8_t*)0x7fff001fedca = 0xed;
    *(uint8_t*)0x7fff001fedc9 = 0x3c;
    *(uint64_t*)0x7fff001fedc8 = v4659;

    // 0x1816c7d75: mov qword ptr [rsp + 0x70], r11
    *(uint8_t*)0x7fff001fedef = t518;
    *(uint8_t*)0x7fff001fedee = t519;
    *(uint8_t*)0x7fff001feded = t520;
    *(uint8_t*)0x7fff001fedec = t521;
    *(uint8_t*)0x7fff001fedeb = t522;
    *(uint8_t*)0x7fff001fedea = t523;
    *(uint8_t*)0x7fff001fede9 = t524;
    *(uint64_t*)0x7fff001fede8 = v4557;

    // 0x1816c7d84: mov qword ptr [rsp + 0x90], rcx
    *(uint8_t*)0x7fff001fee0f = t525;
    *(uint8_t*)0x7fff001fee0e = t526;
    *(uint8_t*)0x7fff001fee0d = t527;
    *(uint8_t*)0x7fff001fee0c = t528;
    *(uint8_t*)0x7fff001fee0b = t529;
    *(uint8_t*)0x7fff001fee0a = t530;
    *(uint8_t*)0x7fff001fee09 = t531;
    *(uint64_t*)0x7fff001fee08 = v4713;

    // 0x1816c7dcf: mov qword ptr [rsp + 0x60], r15
    *(uint8_t*)0x7fff001feddf = t532;
    *(uint8_t*)0x7fff001fedde = t533;
    *(uint8_t*)0x7fff001feddd = t534;
    *(uint8_t*)0x7fff001feddc = t535;
    *(uint8_t*)0x7fff001feddb = t536;
    *(uint8_t*)0x7fff001fedda = t537;
    *(uint8_t*)0x7fff001fedd9 = t538;
    *(uint64_t*)0x7fff001fedd8 = v4785;

    // 0x1816c7e52: mov esi, r11d
    *(bytes<0>*)<sym> = t539;

    // 0x1816c7e55: and esi, 0x7af012
    *(bytes<0>*)<sym> = t540;

    // 0x1816c7e5e: cmp rax, rdx
    *(bytes<0>*)<sym> = t541;

    // 0x1816c7e65: or r12d, esi
    *(bytes<0>*)<sym> = t542;

    // 0x1816c7e68: cmp rdx, rdi
    *(bytes<0>*)<sym> = t543;

    // 0x1816c7e79: mov qword ptr [rsp + 0x68], rdi
    *(uint8_t*)0x7fff001fede7 = t544;
    *(uint8_t*)0x7fff001fede6 = t545;
    *(uint8_t*)0x7fff001fede5 = t546;
    *(uint8_t*)0x7fff001fede4 = t547;
    *(uint8_t*)0x7fff001fede3 = t548;
    *(uint8_t*)0x7fff001fede2 = t549;
    *(uint8_t*)0x7fff001fede1 = t550;
    *(uint64_t*)0x7fff001fede0 = v5028;

    // 0x1816c7e85: mov qword ptr [rsp + 0x48], rdi
    *(uint8_t*)0x7fff001fedc7 = t551;
    *(uint8_t*)0x7fff001fedc6 = t552;
    *(uint8_t*)0x7fff001fedc5 = t553;
    *(uint8_t*)0x7fff001fedc4 = t554;
    *(uint8_t*)0x7fff001fedc3 = t555;
    *(uint8_t*)0x7fff001fedc2 = t556;
    *(uint8_t*)0x7fff001fedc1 = t557;
    *(uint64_t*)0x7fff001fedc0 = v5041;

    // 0x1816c7e98: mov qword ptr [rsp + 0x88], rdi
    *(uint8_t*)0x7fff001fee07 = t558;
    *(uint8_t*)0x7fff001fee06 = t559;
    *(uint8_t*)0x7fff001fee05 = t560;
    *(uint8_t*)0x7fff001fee04 = t561;
    *(uint8_t*)0x7fff001fee03 = t562;
    *(uint8_t*)0x7fff001fee02 = t563;
    *(uint8_t*)0x7fff001fee01 = t564;
    *(uint64_t*)0x7fff001fee00 = v5056;

    // 0x1816c7ea7: mov qword ptr [rsp + 0x80], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5069;

    // 0x1816c7eaf: mov qword ptr [rdx], rbp
    *(uint8_t*)0x7fff001fee47 = t565;
    *(uint8_t*)0x7fff001fee46 = t566;
    *(uint8_t*)0x7fff001fee45 = t567;
    *(uint8_t*)0x7fff001fee44 = t568;
    *(uint8_t*)0x7fff001fee43 = t569;
    *(uint8_t*)0x7fff001fee42 = t570;
    *(uint8_t*)0x7fff001fee41 = t571;
    *(uint64_t*)0x7fff001fee40 = v4721;

    // 0x1816c7eb2: mov qword ptr [rdx + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t572;
    *(uint8_t*)0x7fff001fee7e = t573;
    *(uint8_t*)0x7fff001fee7d = t574;
    *(uint8_t*)0x7fff001fee7c = t575;
    *(uint8_t*)0x7fff001fee7b = t576;
    *(uint8_t*)0x7fff001fee7a = t577;
    *(uint8_t*)0x7fff001fee79 = t578;
    *(uint64_t*)0x7fff001fee78 = v4890;

    // 0x1816c7eb6: adc r8d, 0
    *(bytes<0>*)<sym> = t579;

    // 0x1816c7eba: sub r8d, r12d
    *(bytes<0>*)<sym> = t580;

    // 0x1816c7ebd: add r8d, 0x103d7809
    *(bytes<0>*)<sym> = t581;

    // 0x1816c7ef6: mov esi, r13d
    *(bytes<0>*)<sym> = t582;

    // 0x1816c7ef9: and esi, 0x10b6839c
    *(bytes<0>*)<sym> = t583;

    // 0x1816c7eff: add esi, esi
    *(bytes<0>*)<sym> = t584;

    // 0x1816c7f49: and r13d, 0x2e1d9343
    *(bytes<0>*)<sym> = t585;

    // 0x1816c7f50: cmp rbp, r12
    *(bytes<0>*)<sym> = t586;

    // 0x1816c7f53: adc r11d, 0
    *(bytes<0>*)<sym> = t587;

    // 0x1816c7f5a: cmp rbp, rax
    *(bytes<0>*)<sym> = t588;

    // 0x1816c7f5d: sbb r11d, r13d
    *(bytes<0>*)<sym> = t589;

    // 0x1816c7f63: add r11d, 0x370ec9a1
    *(bytes<0>*)<sym> = t590;

    // 0x1816c7f9c: mov qword ptr [r12 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t591;
    *(uint8_t*)0x7fff001feebe = t592;
    *(uint8_t*)0x7fff001feebd = t593;
    *(uint8_t*)0x7fff001feebc = t594;
    *(uint8_t*)0x7fff001feebb = t595;
    *(uint8_t*)0x7fff001feeba = t596;
    *(uint8_t*)0x7fff001feeb9 = t597;
    *(uint64_t*)0x7fff001feeb8 = v5448;

    // 0x1816c8069: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t598;
    *(uint8_t*)0x7fff001feec6 = t599;
    *(uint8_t*)0x7fff001feec5 = t600;
    *(uint8_t*)0x7fff001feec4 = t601;
    *(uint8_t*)0x7fff001feec3 = t602;
    *(uint8_t*)0x7fff001feec2 = t603;
    *(uint8_t*)0x7fff001feec1 = t604;
    *(uint64_t*)0x7fff001feec0 = v5715;

    // 0x1816c80a1: mov qword ptr [rsp + 0x18], rax
    *(uint8_t*)0x7fff001fed97 = t605;
    *(uint8_t*)0x7fff001fed96 = t606;
    *(uint8_t*)0x7fff001fed95 = t607;
    *(uint8_t*)0x7fff001fed94 = t608;
    *(uint8_t*)0x7fff001fed93 = t609;
    *(uint8_t*)0x7fff001fed92 = t610;
    *(uint8_t*)0x7fff001fed91 = t611;
    *(uint64_t*)0x7fff001fed90 = v5771;

    // 0x1816c80ce: mov qword ptr [rsp + 0x10], rax
    *(uint8_t*)0x7fff001fed8f = t612;
    *(uint8_t*)0x7fff001fed8e = t613;
    *(uint8_t*)0x7fff001fed8d = t614;
    *(uint8_t*)0x7fff001fed8c = t615;
    *(uint8_t*)0x7fff001fed8b = t616;
    *(uint8_t*)0x7fff001fed8a = t617;
    *(uint8_t*)0x7fff001fed89 = t618;
    *(uint64_t*)0x7fff001fed88 = v5824;

    // 0x1816c816a: mov qword ptr [rcx + 0xa0], r14
    *(uint8_t*)0x7fff001feee7 = t619;
    *(uint8_t*)0x7fff001feee6 = t620;
    *(uint8_t*)0x7fff001feee5 = t621;
    *(uint8_t*)0x7fff001feee4 = t622;
    *(uint8_t*)0x7fff001feee3 = t623;
    *(uint8_t*)0x7fff001feee2 = t624;
    *(uint8_t*)0x7fff001feee1 = t625;
    *(uint64_t*)0x7fff001feee0 = v5971;

    // 0x1816c81bb: mov qword ptr [rcx + 0x120], r14
    *(uint8_t*)0x7fff001fef67 = t626;
    *(uint8_t*)0x7fff001fef66 = t627;
    *(uint8_t*)0x7fff001fef65 = t628;
    *(uint8_t*)0x7fff001fef64 = t629;
    *(uint8_t*)0x7fff001fef63 = t630;
    *(uint8_t*)0x7fff001fef62 = t631;
    *(uint8_t*)0x7fff001fef61 = t632;
    *(uint64_t*)0x7fff001fef60 = v6074;

    // 0x1816c8201: mov qword ptr [rcx + 0x170], rbx
    *(uint64_t*)0x7fff001fefb0 = v6145;

    // 0x1816c821f: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t633;
    *(uint8_t*)0x7fff001fefde = t634;
    *(uint8_t*)0x7fff001fefdd = t635;
    *(uint8_t*)0x7fff001fefdc = t636;
    *(uint8_t*)0x7fff001fefdb = t637;
    *(uint8_t*)0x7fff001fefda = t638;
    *(uint8_t*)0x7fff001fefd9 = t639;
    *(uint64_t*)0x7fff001fefd8 = v6180;

    // 0x1816c8236: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v6201;

    // 0x1803bcb3d: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xcb;
    *(uint64_t*)0x7fff001fee38 = 0x1803bcb42;

    // 0x1803bcb4a: call 0x1801975be
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xcb;
    *(uint64_t*)0x7fff001feff8 = 0x1803bcb4f;

    // 0x1801975be: push r15
    *(uint8_t*)0x7fff001feff7 = t640;
    *(uint8_t*)0x7fff001feff6 = t641;
    *(uint8_t*)0x7fff001feff5 = t642;
    *(uint8_t*)0x7fff001feff4 = t643;
    *(uint8_t*)0x7fff001feff3 = t644;
    *(uint8_t*)0x7fff001feff2 = t645;
    *(uint8_t*)0x7fff001feff1 = t646;
    *(uint64_t*)0x7fff001feff0 = v6392;

    // 0x1801975c0: push r14
    *(uint8_t*)0x7fff001fefef = t647;
    *(uint8_t*)0x7fff001fefee = t648;
    *(uint8_t*)0x7fff001fefed = t649;
    *(uint8_t*)0x7fff001fefec = t650;
    *(uint8_t*)0x7fff001fefeb = t651;
    *(uint8_t*)0x7fff001fefea = t652;
    *(uint8_t*)0x7fff001fefe9 = t653;
    *(uint64_t*)0x7fff001fefe8 = v6396;

    // 0x1801975c2: push r13
    *(uint8_t*)0x7fff001fefe7 = t654;
    *(uint8_t*)0x7fff001fefe6 = t655;
    *(uint8_t*)0x7fff001fefe5 = t656;
    *(uint8_t*)0x7fff001fefe4 = t657;
    *(uint8_t*)0x7fff001fefe3 = t658;
    *(uint8_t*)0x7fff001fefe2 = t659;
    *(uint8_t*)0x7fff001fefe1 = t660;
    *(uint64_t*)0x7fff001fefe0 = v6416;

    // 0x1801975c4: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v6406;

    // 0x1801975c6: push rsi
    *(uint8_t*)0x7fff001fefd7 = t661;
    *(uint8_t*)0x7fff001fefd6 = t662;
    *(uint8_t*)0x7fff001fefd5 = t663;
    *(uint8_t*)0x7fff001fefd4 = t664;
    *(uint8_t*)0x7fff001fefd3 = t665;
    *(uint8_t*)0x7fff001fefd2 = t666;
    *(uint8_t*)0x7fff001fefd1 = t667;
    *(uint64_t*)0x7fff001fefd0 = v6412;

    // 0x1801975c7: push rdi
    *(uint8_t*)0x7fff001fefcf = t668;
    *(uint8_t*)0x7fff001fefce = t669;
    *(uint8_t*)0x7fff001fefcd = t670;
    *(uint8_t*)0x7fff001fefcc = t671;
    *(uint8_t*)0x7fff001fefcb = t672;
    *(uint8_t*)0x7fff001fefca = t673;
    *(uint8_t*)0x7fff001fefc9 = t674;
    *(uint64_t*)0x7fff001fefc8 = v6370;

    // 0x1801975c8: push rbp
    *(uint8_t*)0x7fff001fefc7 = t675;
    *(uint8_t*)0x7fff001fefc6 = t676;
    *(uint8_t*)0x7fff001fefc5 = t677;
    *(uint8_t*)0x7fff001fefc4 = t678;
    *(uint8_t*)0x7fff001fefc3 = t679;
    *(uint8_t*)0x7fff001fefc2 = t680;
    *(uint8_t*)0x7fff001fefc1 = t681;
    *(uint64_t*)0x7fff001fefc0 = v6426;

    // 0x1801975c9: push rbx
    *(uint8_t*)0x7fff001fefbf = t682;
    *(uint8_t*)0x7fff001fefbe = t683;
    *(uint8_t*)0x7fff001fefbd = t684;
    *(uint8_t*)0x7fff001fefbc = t685;
    *(uint8_t*)0x7fff001fefbb = t686;
    *(uint8_t*)0x7fff001fefba = t687;
    *(uint8_t*)0x7fff001fefb9 = t688;
    *(uint64_t*)0x7fff001fefb8 = v6404;

    // 0x1801975ce: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fefb7 = t689;
    *(uint8_t*)0x7fff001fefb6 = t690;
    *(uint8_t*)0x7fff001fefb5 = t691;
    *(uint8_t*)0x7fff001fefb4 = t692;
    *(uint8_t*)0x7fff001fefb3 = t693;
    *(uint8_t*)0x7fff001fefb2 = t694;
    *(uint8_t*)0x7fff001fefb1 = t695;
    *(uint64_t*)0x7fff001fefb0 = v6376;

    // 0x1801975d3: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fefaf = t696;
    *(uint8_t*)0x7fff001fefae = t697;
    *(uint8_t*)0x7fff001fefad = t698;
    *(uint8_t*)0x7fff001fefac = t699;
    *(uint8_t*)0x7fff001fefab = t700;
    *(uint8_t*)0x7fff001fefaa = t701;
    *(uint8_t*)0x7fff001fefa9 = t702;
    *(uint64_t*)0x7fff001fefa8 = v6386;

    // 0x18019765d: mov qword ptr [rsp + 0x30], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v6667;

    // 0x1801976a3: call rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x1;
    *(uint8_t*)0x7fff001fef6b = 0x80;
    *(uint8_t*)0x7fff001fef6a = 0x19;
    *(uint8_t*)0x7fff001fef69 = 0x76;
    *(uint64_t*)0x7fff001fef68 = 0x1801976a5;

    // 0xe37cbe5425a6149a: add byte ptr [rax], al
    *(uint8_t*)0xe37cbe5425a6149a = t703;
    *(uint8_t*)0xe37cbe5425a6149a = t703;

    // 0xe37cbe5425a6149c: add byte ptr [rax], al
    *(uint8_t*)0xe37cbe5425a6149a = t704;
    *(uint8_t*)0xe37cbe5425a6149a = t704;

    // 0xe37cbe5425a6149e: add byte ptr [rax], al
    *(uint8_t*)0xe37cbe5425a6149a = t705;
    *(uint8_t*)0xe37cbe5425a6149a = t705;

    // 0xe37cbe5425a614a0: add byte ptr [rax], al
    *(uint8_t*)0xe37cbe5425a6149a = t706;
    *(uint8_t*)0xe37cbe5425a6149a = t706;

    // 0xe37cbe5425a614a2: add byte ptr [rax], al
    *(uint8_t*)0xe37cbe5425a6149a = t707;
    *(uint8_t*)0xe37cbe5425a6149a = t707;

    // 0xe37cbe5425a614a4: add byte ptr [rax], al
    *(uint8_t*)0xe37cbe5425a6149a = t708;
    *(uint8_t*)0xe37cbe5425a6149a = t708;

    // 0xe37cbe5425a614a6: add byte ptr [rax], al
    *(uint8_t*)0xe37cbe5425a6149a = t709;
    *(uint8_t*)0xe37cbe5425a6149a = t709;

    // 0xe37cbe5425a614a8: add byte ptr [rax], al
    *(uint8_t*)0xe37cbe5425a6149a = t710;
    *(uint8_t*)0xe37cbe5425a6149a = t710;

    // 0xe37cbe5425a614aa: add byte ptr [rax], al
    *(uint8_t*)0xe37cbe5425a6149a = t711;
    *(uint8_t*)0xe37cbe5425a6149a = t711;

    // 0xe37cbe5425a614ac: add byte ptr [rax], al
    *(uint8_t*)0xe37cbe5425a6149a = t712;
    *(uint8_t*)0xe37cbe5425a6149a = t712;

    // 0xe37cbe5425a614ae: add byte ptr [rax], al
    *(uint8_t*)0xe37cbe5425a6149a = t713;
    *(uint8_t*)0xe37cbe5425a6149a = t713;

    // 0xe37cbe5425a614b0: add byte ptr [rax], al
    *(uint8_t*)0xe37cbe5425a6149a = t714;
    *(uint8_t*)0xe37cbe5425a6149a = t714;

    // 0xe37cbe5425a614b2: add byte ptr [rax], al
    *(uint8_t*)0xe37cbe5425a6149a = t715;
    *(uint8_t*)0xe37cbe5425a6149a = t715;

    // 0xe37cbe5425a614b4: add byte ptr [rax], al
    *(uint8_t*)0xe37cbe5425a6149a = t716;
    *(uint8_t*)0xe37cbe5425a6149a = t716;

    // 0xe37cbe5425a614b6: add byte ptr [rax], al
    *(uint8_t*)0xe37cbe5425a6149a = t717;
    *(uint8_t*)0xe37cbe5425a6149a = t717;

    // 0xe37cbe5425a614b8: add byte ptr [rax], al
    *(uint8_t*)0xe37cbe5425a6149a = t718;
    *(uint8_t*)0xe37cbe5425a6149a = t718;

    // 0xe37cbe5425a614ba: add byte ptr [rax], al
    *(uint8_t*)0xe37cbe5425a6149a = t719;
    *(uint8_t*)0xe37cbe5425a6149a = t719;

    // 0xe37cbe5425a614bc: add byte ptr [rax], al
    *(uint8_t*)0xe37cbe5425a6149a = t720;
    *(uint8_t*)0xe37cbe5425a6149a = t720;

    // 0xe37cbe5425a614be: add byte ptr [rax], al
    *(uint8_t*)0xe37cbe5425a6149a = t721;
    *(uint8_t*)0xe37cbe5425a6149a = t721;

    // 0xe37cbe5425a614c0: add byte ptr [rax], al
    *(uint8_t*)0xe37cbe5425a6149a = t722;
    *(uint8_t*)0xe37cbe5425a6149a = t722;

    // 0xe37cbe5425a614c2: add byte ptr [rax], al
    *(uint8_t*)0xe37cbe5425a6149a = t723;
    *(uint8_t*)0xe37cbe5425a6149a = t723;

    // 0xe37cbe5425a614c4: add byte ptr [rax], al
    *(uint8_t*)0xe37cbe5425a6149a = t724;
    *(uint8_t*)0xe37cbe5425a6149a = t724;

    // 0xe37cbe5425a614c6: add byte ptr [rax], al
    *(uint8_t*)0xe37cbe5425a6149a = t725;
    *(uint8_t*)0xe37cbe5425a6149a = t725;

    // 0xe37cbe5425a614c8: add byte ptr [rax], al
    *(uint8_t*)0xe37cbe5425a6149a = t726;
    *(uint8_t*)0xe37cbe5425a6149a = t726;

    // 0xe37cbe5425a614ca: add byte ptr [rax], al
    *(uint8_t*)0xe37cbe5425a6149a = t727;
    *(uint8_t*)0xe37cbe5425a6149a = t727;

    // 0xe37cbe5425a614cc: add byte ptr [rax], al
    *(uint8_t*)0xe37cbe5425a6149a = t728;
    *(uint8_t*)0xe37cbe5425a6149a = t728;

    // 0xe37cbe5425a614ce: add byte ptr [rax], al
    *(uint8_t*)0xe37cbe5425a6149a = t729;
    *(uint8_t*)0xe37cbe5425a6149a = t729;

    // 0xe37cbe5425a614d0: add byte ptr [rax], al
    *(uint8_t*)0xe37cbe5425a6149a = t730;
    *(uint8_t*)0xe37cbe5425a6149a = t730;

    // 0xe37cbe5425a614d2: add byte ptr [rax], al
    *(uint8_t*)0xe37cbe5425a6149a = t731;
    *(uint8_t*)0xe37cbe5425a6149a = t731;

    // 0xe37cbe5425a614d4: add byte ptr [rax], al
    *(uint8_t*)0xe37cbe5425a6149a = t732;
    *(uint8_t*)0xe37cbe5425a6149a = t732;

    // 0xe37cbe5425a614d6: add byte ptr [rax], al
    *(uint8_t*)0xe37cbe5425a6149a = t733;
    *(uint8_t*)0xe37cbe5425a6149a = t733;

    // 0xe37cbe5425a614d8: add byte ptr [rax], al
    *(uint8_t*)0xe37cbe5425a6149a = t734;
    *(uint8_t*)0xe37cbe5425a6149a = t734;

    // 0xe37cbe5425a614da: add byte ptr [rax], al
    *(uint8_t*)0xe37cbe5425a6149a = t735;
    *(uint8_t*)0xe37cbe5425a6149a = t735;

    // 0xe37cbe5425a614dc: add byte ptr [rax], al
    *(uint8_t*)0xe37cbe5425a6149a = t736;
    *(uint8_t*)0xe37cbe5425a6149a = t736;

    // 0xe37cbe5425a614de: add byte ptr [rax], al
    *(uint8_t*)0xe37cbe5425a6149a = t737;
    *(uint8_t*)0xe37cbe5425a6149a = t737;

    // 0xe37cbe5425a614e0: add byte ptr [rax], al
    *(uint8_t*)0xe37cbe5425a6149a = t738;
    *(uint8_t*)0xe37cbe5425a6149a = t738;

    // 0xe37cbe5425a614e2: add byte ptr [rax], al
    *(uint8_t*)0xe37cbe5425a6149a = t739;
    *(uint8_t*)0xe37cbe5425a6149a = t739;

    // 0xe37cbe5425a614e4: add byte ptr [rax], al
    *(uint8_t*)0xe37cbe5425a6149a = t740;
    *(uint8_t*)0xe37cbe5425a6149a = t740;

    // 0xe37cbe5425a614e6: add byte ptr [rax], al
    *(uint8_t*)0xe37cbe5425a6149a = t741;
    *(uint8_t*)0xe37cbe5425a6149a = t741;

    // 0xe37cbe5425a614e8: add byte ptr [rax], al
    *(uint8_t*)0xe37cbe5425a6149a = t742;
    *(uint8_t*)0xe37cbe5425a6149a = t742;

    // 0xe37cbe5425a614ea: add byte ptr [rax], al
    *(uint8_t*)0xe37cbe5425a6149a = t743;
    *(uint8_t*)0xe37cbe5425a6149a = t743;

    // 0xe37cbe5425a614ec: add byte ptr [rax], al
    *(uint8_t*)0xe37cbe5425a6149a = t744;
    *(uint8_t*)0xe37cbe5425a6149a = t744;

    // 0xe37cbe5425a614ee: add byte ptr [rax], al
    *(uint8_t*)0xe37cbe5425a6149a = t745;
    *(uint8_t*)0xe37cbe5425a6149a = t745;
```
