# Devirtualized pseudocode — chain bdll_1803ea848

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ea848` |
| seed | `0xdf501cd112ea7f82` |
| insns_emulated | `1135` |
| expected_insns | `1943` |
| halt_reason | `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18000fc0a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1010 |
| raw mem_writes | 1302 |
| stmts after lifting | 2312 |
| constant-only writes before fold | 1214 |
| constant-only writes after fold  | 1214 |
| byte-stores coalesced | 124 |
| stmts killed by DCE | 625 |
| CSE duplicate RHS avoided | 30 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.06 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0xffff9ffffffffc00
   rsp = 0x7fff001fef40
   rip = 0x18000fc0a
```

## CSE common sub-expressions

```
    t1 = (v2938 + v2818)
    t2 = (v2957 ^ v2955)
    t3 = (v2961 * v2955)
    t4 = (v2972 >> 0x3c)
    t5 = (v2981 >> 0x20)
    t6 = (v2983 >> (zext<64>(extract<7:0>(v2974)) & 0x3f))
    t7 = (v2990 ^ v2968)
    t8 = (v3006 ^ v3004)
    t9 = (v3010 * v3004)
   t10 = (v3021 >> 0x3c)
   t11 = (v3030 >> 0x20)
   t12 = (v3032 >> (zext<64>(extract<7:0>(v3023)) & 0x3f))
   t13 = (v2997 * v2955)
   t14 = (v3039 ^ v3017)
   t15 = (v3050 * v3004)
   t16 = (v3063 ^ v3061)
   t17 = (v3065 * v3061)
   t18 = (v3076 >> 0x3c)
   t19 = (v3085 >> 0x20)
   t20 = (v3087 >> (zext<64>(extract<7:0>(v3078)) & 0x3f))
   t21 = (v3094 ^ v3072)
   t22 = (v3101 * v3061)
   t23 = (v3057 ^ v3046)
   t24 = (v3206 + v3188)
   t25 = (v3108 ^ v3046)
   t26 = (v3223 ^ v3216)
   t27 = concat(0x0, ((v3237 == 0) ? 0x1 : 0x0))
   t28 = (v3008 ^ v3252)
   t29 = (v3267 * v3252)
   t30 = (v3278 >> 0x3c)
   t31 = (v3287 >> 0x20)
   t32 = (v3289 >> (zext<64>(extract<7:0>(v3280)) & 0x3f))
   t33 = (v3296 ^ v3274)
   t34 = (v3303 * v3252)
   t35 = (v3310 ^ v3046)
   t36 = (v3321 ^ v3314)
   t37 = concat(0x0, ((v3335 == 0) ? 0x1 : 0x0))
   t38 = (v3330 | v3232)
   t39 = concat(0x0, ((v3362 == 1) ? 0x1 : 0x0))
   t40 = (v3368 ^ v3366)
   t41 = (v3370 * v3366)
   t42 = (v3381 >> 0x3c)
   t43 = (v3390 >> 0x20)
   t44 = (v3392 >> (zext<64>(extract<7:0>(v3383)) & 0x3f))
   t45 = (v3399 ^ v3377)
   t46 = (v3406 * v3366)
   t47 = (v3413 ^ v3046)
   t48 = concat(0x0, ((v3439 == 0) ? 0x1 : 0x0))
   t49 = concat(0x0, ((v3439 == 1) ? 0x1 : 0x0))
   t50 = zext<?>(v3458)
   t51 = (v3481 ^ v3479)
   t52 = (v3483 * v3479)
   t53 = (v3494 >> 0x3c)
   t54 = (v3503 >> 0x20)
   t55 = (v3505 >> (zext<64>(extract<7:0>(v3496)) & 0x3f))
   t56 = (v3512 ^ v3490)
   t57 = (v3528 ^ v3526)
   t58 = (v3530 * v3526)
   t59 = (v3541 >> 0x3c)
   t60 = (v3550 >> 0x20)
   t61 = (v3552 >> (zext<64>(extract<7:0>(v3543)) & 0x3f))
   t62 = (v3519 * v3479)
   t63 = (v3559 ^ v3537)
   t64 = (v3570 * v3526)
   t65 = (v3208 * v3459)
   t66 = (v3577 ^ v3566)
   t67 = concat(extract<63:8>(v2055), ((v3600 == 1) ? 0x1 : 0x0))
   t68 = (v3610 ^ v3608)
   t69 = (v3612 * v3608)
   t70 = (v3623 >> 0x3c)
   t71 = (v3632 >> 0x20)
   t72 = (v3634 >> (zext<64>(extract<7:0>(v3625)) & 0x3f))
   t73 = (v3641 ^ v3619)
   t74 = (v3648 * v3608)
   t75 = (v3655 ^ v3566)
   t76 = concat(0x0, ((v3681 == 1) ? 0x1 : 0x0))
   t77 = (v3694 ^ v3692)
   t78 = (v3696 * v3692)
   t79 = (v3707 >> 0x3c)
   t80 = (v3716 >> 0x20)
   t81 = (v3718 >> (zext<64>(extract<7:0>(v3709)) & 0x3f))
   t82 = (v3725 ^ v3703)
   t83 = (v3732 * v3692)
   t84 = zext<?>(v3743)
   t85 = concat(extract<63:8>(v3744), (((v3681 == 1) ? 0x1 : 0x0) & ((v3600 == 1) ? 0x1 : 0x0)))
   t86 = (v3739 ^ v3566)
   t87 = concat(0x0, ((v3775 == 1) ? 0x1 : 0x0))
   t88 = zext<?>(v3779)
   t89 = (v3477 ^ v3789)
   t90 = (v3791 * v3789)
   t91 = (v3802 >> 0x3c)
   t92 = (v3811 >> 0x20)
   t93 = (v3813 >> (zext<64>(extract<7:0>(v3804)) & 0x3f))
   t94 = (v3820 ^ v3798)
   t95 = (v3827 * v3789)
   t96 = (v3834 ^ v3566)
   t97 = (v3838 - v3581)
   t98 = (v3853 + v3845)
   t99 = zext<?>(v3864)
  t100 = zext<?>(v3867)
  t101 = (v3855 * v3868)
  t102 = (v3917 ^ v3915)
  t103 = (v3919 * v3915)
  t104 = (v3930 >> 0x3c)
  t105 = (v3939 >> 0x20)
  t106 = (v3941 >> (zext<64>(extract<7:0>(v3932)) & 0x3f))
  t107 = (v3886 + v3581)
  t108 = (v3948 ^ v3926)
  t109 = (v3963 * v3915)
  t110 = (v3976 ^ v3974)
  t111 = (v3978 * v3974)
  t112 = (v3989 >> 0x3c)
  t113 = (v3998 >> 0x20)
  t114 = (v4000 >> (zext<64>(extract<7:0>(v3991)) & 0x3f))
  t115 = (v4007 ^ v3985)
  t116 = (v4014 * v3974)
  t117 = (v4065 - v3955)
  t118 = (v4021 ^ v3970)
  t119 = concat(0x0, ((v4103 == 1) ? 0x1 : 0x0))
  t120 = zext<?>(v4107)
  t121 = (v4119 ^ v4117)
  t122 = (v4121 * v4117)
  t123 = (v4132 >> 0x3c)
  t124 = (v4141 >> 0x20)
  t125 = (v4143 >> (zext<64>(extract<7:0>(v4134)) & 0x3f))
  t126 = (v4150 ^ v4128)
  t127 = (v4157 * v4117)
  t128 = (v4164 ^ v3970)
  t129 = concat(0x0, ((v4190 == 1) ? 0x1 : 0x0))
  t130 = zext<?>(v4194)
  t131 = (v4206 ^ v4204)
  t132 = (v4208 * v4204)
  t133 = (v4219 >> 0x3c)
  t134 = (v4228 >> 0x20)
  t135 = (v4230 >> (zext<64>(extract<7:0>(v4221)) & 0x3f))
  t136 = (v4237 ^ v4215)
  t137 = (v4244 * v4204)
  t138 = (v4251 ^ v3970)
  t139 = concat(0x0, ((v4277 == 1) ? 0x1 : 0x0))
  t140 = zext<?>(v4281)
  t141 = (v3913 ^ v4291)
  t142 = (v4293 * v4291)
  t143 = (v4304 >> 0x3c)
  t144 = (v4313 >> 0x20)
  t145 = (v4315 >> (zext<64>(extract<7:0>(v4306)) & 0x3f))
  t146 = (v4322 ^ v4300)
  t147 = (v4329 * v4291)
  t148 = (v4336 ^ v3970)
  t149 = (v4358 - v3955)
  t150 = (v4389 + v4381)
  t151 = concat(extract<63:8>(v4399), (((v4190 == 1) ? 0x1 : 0x0) & ((v4103 == 1) ? 0x1 : 0x0)))
  t152 = zext<?>(v4418)
  t153 = (v4465 - v3955)
  t154 = (v4485 ^ v4483)
  t155 = (v4487 * v4483)
  t156 = (v4498 >> 0x3c)
  t157 = (v4507 >> 0x20)
  t158 = (v4509 >> (zext<64>(extract<7:0>(v4500)) & 0x3f))
  t159 = (v4527 ^ v4525)
  t160 = (v4529 * v4525)
  t161 = (v4540 >> 0x3c)
  t162 = (v4549 >> 0x20)
  t163 = (v4551 >> (zext<64>(extract<7:0>(v4542)) & 0x3f))
  t164 = (v4516 ^ v4494)
  t165 = (v4565 * v4483)
  t166 = (v4558 ^ v4536)
  t167 = (v4576 * v4525)
  t168 = (v4572 ^ v4583)
  t169 = (v4620 ^ v4613)
  t170 = (v4646 ^ v4644)
  t171 = (v4648 * v4644)
  t172 = (v4659 >> 0x3c)
  t173 = (v4668 >> 0x20)
  t174 = (v4670 >> (zext<64>(extract<7:0>(v4661)) & 0x3f))
  t175 = (v4677 ^ v4655)
  t176 = (v4684 * v4644)
  t177 = (v4691 ^ v4583)
  t178 = (v4702 ^ v4695)
  t179 = concat(0x3ab228e3b29459, ((v4709 == 1) ? 0x1 : 0x0))
  t180 = (v4730 ^ v4728)
  t181 = (v4732 * v4728)
  t182 = (v4743 >> 0x3c)
  t183 = (v4752 >> 0x20)
  t184 = (v4754 >> (zext<64>(extract<7:0>(v4745)) & 0x3f))
  t185 = (v4761 ^ v4739)
  t186 = (v4850 * v4728)
  t187 = (v4857 ^ v4583)
  t188 = (v4868 ^ v4861)
  t189 = concat(0xab963a6e6ee9d9, ((v4875 == 1) ? 0x1 : 0x0))
  t190 = (v4896 ^ v4894)
  t191 = (v4898 * v4894)
  t192 = (v4909 >> 0x3c)
  t193 = (v4918 >> 0x20)
  t194 = (v4920 >> (zext<64>(extract<7:0>(v4911)) & 0x3f))
  t195 = (v4927 ^ v4905)
  t196 = (v4934 * v4894)
  t197 = (v4941 ^ v4583)
  t198 = (v4963 - v3955)
  t199 = (v5037 + v4989)
  t200 = zext<?>(v5111)
  t201 = concat(extract<63:8>(v5112), (((v4709 == 1) ? 0x1 : 0x0) & ((v4627 == 1) ? 0x1 : 0x0)))
  t202 = concat(extract<63:8>(v5112), ((((v4709 == 1) ? 0x1 : 0x0) & ((v4627 == 1) ? 0x1 : 0x0)) & ((v4875 == 1) ? 0x1 : 0x0)))
  t203 = zext<?>(v5129)
  t204 = (v5454 - v3955)
  t205 = (v5496 + v5488)
  t206 = (v3955 + v4779)
  t207 = (v5538 + v5530)
  t208 = (v4481 - v5575)
  t209 = (v5590 + v5582)
  t210 = (v5677 | v5668)
  t211 = (v5592 * v5679)
  t212 = (v5602 + v5686)
  t213 = (v5698 - v2818)
  t214 = (v5700 - v5708)
  t215 = (v5710 * v5679)
  t216 = concat(0x0, (((v3237 == 0) ? 0x1 : 0x0) | v3347))
  t217 = concat(0x0, ((((v3237 == 0) ? 0x1 : 0x0) | v3347) | v3451))
  t218 = zext<?>(v5799)
  t219 = (v5668 | v5800)
  t220 = (v5809 * v5802)
  t221 = (v5815 + v5811)
  t222 = (v5800 | v5666)
  t223 = (v5891 ^ v5887)
  t224 = (v5893 * v5887)
  t225 = (v5904 >> 0x3c)
  t226 = (v5913 >> 0x20)
  t227 = (v5915 >> (zext<64>(extract<7:0>(v5906)) & 0x3f))
  t228 = (v5922 ^ v5900)
  t229 = (v5937 * v5887)
  t230 = (v5950 ^ v5948)
  t231 = (v5952 * v5948)
  t232 = (v5963 >> 0x3c)
  t233 = (v5972 >> 0x20)
  t234 = (v5974 >> (zext<64>(extract<7:0>(v5965)) & 0x3f))
  t235 = (v5981 ^ v5959)
  t236 = (v5988 * v5948)
  t237 = (v5995 ^ v5944)
  t238 = (v6006 ^ v5999)
  t239 = (v6015 + v6008)
  t240 = (v5817 * v6025)
  t241 = (v6017 * v6025)
  t242 = (v6037 * v6035)
  t243 = (v6039 - v5708)
  t244 = (v6051 * v6031)
  t245 = (v6058 + v6043)
  t246 = (v6070 + v5889)
  t247 = (v6062 * v5675)
  t248 = (v5889 + v6080)
  t249 = (v6080 + v5708)
  t250 = (v6031 - v6092)
  t251 = (v6100 * v5842)
  t252 = (v6084 + v6108)
  t253 = (v6108 + v6092)
  t254 = -(v6120)
  t255 = (v6148 | v4704)
  t256 = concat(extract<63:8>(v6043), 0x1)
  t257 = (v6150 | v4622)
  t258 = concat(extract<63:8>(v6193), ((v6189 == 0) ? 0x1 : 0x0))
  t259 = concat(extract<63:8>(v6193), (((v6189 == 0) ? 0x1 : 0x0) | 0x1))
  t260 = concat(extract<63:8>(v6193), ((((v6189 == 0) ? 0x1 : 0x0) | 0x1) & 0x7d))
  t261 = zext<?>(v6291)
  t262 = zext<?>(v6324)
  t263 = concat(extract<63:8>(v6325), (((v3775 == 1) ? 0x1 : 0x0) & ((v3600 == 1) ? 0x1 : 0x0)))
  t264 = zext<?>(v6335)
  t265 = zext<?>(v6338)
  t266 = zext<?>(v6341)
  t267 = zext<?>(v6349)
  t268 = concat(extract<63:8>(v6352), (((v4277 == 1) ? 0x1 : 0x0) & v4425))
  t269 = zext<?>(v6386)
  t270 = concat(extract<63:8>(v6352), ((v4627 == 1) ? 0x1 : 0x0))
  t271 = concat(extract<63:8>(v6352), (((v4627 == 1) ? 0x1 : 0x0) & ((v4875 == 1) ? 0x1 : 0x0)))
  t272 = concat(extract<63:8>(v6352), ((((v4627 == 1) ? 0x1 : 0x0) & ((v4875 == 1) ? 0x1 : 0x0)) & ((v4709 == 1) ? 0x1 : 0x0)))
  t273 = zext<?>(v6420)
  t274 = (v6444 | v3441)
  t275 = (v6437 | v3337)
  t276 = (v6453 | v6446)
  t277 = (v6501 * v6494)
  t278 = (v6494 * v6507)
  t279 = extract<127:64>((zext<?>(v6494) * 0x339fc7d8661e1bca))
  t280 = (v6510 + v6503)
  t281 = (v6514 + v6524)
  t282 = ((v6534 + v6516) + zext<?>(v6528))
  t283 = zext<?>(v6632)
  t284 = zext<?>(v6635)
  t285 = zext<?>(v6643)
  t286 = (v6666 + v4340)
  t287 = zext<?>(v6744)
  t288 = (v6674 >> 0x20)
  t289 = zext<?>(v6809)
  t290 = (v6831 + v4945)
  t291 = (v6849 + v3188)
  t292 = zext<?>(v6894)
  t293 = zext<?>(v6926)
  t294 = (v6839 >> 0x20)
  t295 = zext<?>(v6946)
  t296 = zext<?>(v7323)
  t297 = (v6857 >> 0x20)
  t298 = (v7353 * v7355)
  t299 = (v7361 * v7355)
  t300 = (v7367 + v7363)
  t301 = (v7369 * v3868)
  t302 = (v7363 - v7377)
  t303 = (v7398 + v7390)
  t304 = (v7420 + v7412)
  t305 = (v7442 + v7434)
  t306 = (v7357 + v2792)
  t307 = (v7456 + v7377)
  t308 = (v7496 + v7488)
  t309 = (v7498 + v5554)
  t310 = (v7654 * v7652)
  t311 = (v7660 >> 0x20)
  t312 = (v7669 >> 0x3c)
  t313 = (v7662 >> (zext<64>(extract<7:0>(v7671)) & 0x3f))
  t314 = (v7656 ^ v7678)
  t315 = (v7693 * v7652)
  t316 = (v7700 ^ v7650)
  t317 = (v7717 * v7704)
  t318 = (v7723 ^ v7719)
  t319 = (v7741 * v7704)
  t320 = (v7747 ^ v7743)
  t321 = (v7556 + v7749)
  t322 = (v7713 * v7704)
  t323 = (v7650 ^ v7711)
  t324 = (v7768 ^ v7764)
  t325 = (v7715 * v7704)
  t326 = (v7786 - v7782)
  t327 = (v7896 * v7894)
  t328 = (v7902 >> 0x20)
  t329 = (v7911 >> 0x3c)
  t330 = (v7904 >> (zext<64>(extract<7:0>(v7913)) & 0x3f))
  t331 = (v7920 ^ v7898)
  t332 = (v7927 * v7894)
  t333 = (v7934 ^ v7892)
  t334 = (v7945 * v7938)
  t335 = -(v7947)
  t336 = (v7963 * v7938)
  t337 = -(v7965)
  t338 = (v7981 * v7938)
  t339 = -(v7983)
  t340 = (v7999 * v7938)
  t341 = -(v8001)
  t342 = (v8017 * v7938)
  t343 = (v8023 ^ v7892)
  t344 = (v8025 ^ v8019)
  t345 = (v8039 * v7938)
  t346 = (v8045 - v8041)
  t347 = (v8109 * v8107)
  t348 = (v8115 >> 0x20)
  t349 = (v8124 >> 0x3c)
  t350 = (v8117 >> (zext<64>(extract<7:0>(v8126)) & 0x3f))
  t351 = (v8133 ^ v8111)
  t352 = (v8140 * v8107)
  t353 = (v8147 ^ v8032)
  t354 = (v8158 * v8151)
  t355 = (v8164 ^ v8160)
  t356 = (v8173 * v8151)
  t357 = (v8179 ^ v8175)
  t358 = (v8188 * v8151)
  t359 = (v8194 ^ v8190)
  t360 = extract<63:56>(v2059)
  t361 = extract<55:48>(v2059)
  t362 = extract<47:40>(v2059)
  t363 = extract<39:32>(v2059)
  t364 = extract<31:24>(v2059)
  t365 = extract<23:16>(v2059)
  t366 = extract<15:8>(v2059)
  t367 = extract<63:56>(v2050)
  t368 = extract<55:48>(v2050)
  t369 = extract<47:40>(v2050)
  t370 = extract<39:32>(v2050)
  t371 = extract<31:24>(v2050)
  t372 = extract<23:16>(v2050)
  t373 = extract<15:8>(v2050)
  t374 = extract<63:56>(v2056)
  t375 = extract<55:48>(v2056)
  t376 = extract<47:40>(v2056)
  t377 = extract<39:32>(v2056)
  t378 = extract<31:24>(v2056)
  t379 = extract<23:16>(v2056)
  t380 = extract<15:8>(v2056)
  t381 = extract<63:56>(v2048)
  t382 = extract<55:48>(v2048)
  t383 = extract<47:40>(v2048)
  t384 = extract<39:32>(v2048)
  t385 = extract<31:24>(v2048)
  t386 = extract<23:16>(v2048)
  t387 = extract<15:8>(v2048)
  t388 = extract<63:56>(v2049)
  t389 = extract<55:48>(v2049)
  t390 = extract<47:40>(v2049)
  t391 = extract<39:32>(v2049)
  t392 = extract<31:24>(v2049)
  t393 = extract<23:16>(v2049)
  t394 = extract<15:8>(v2049)
  t395 = extract<63:56>(v2055)
  t396 = extract<55:48>(v2055)
  t397 = extract<47:40>(v2055)
  t398 = extract<39:32>(v2055)
  t399 = extract<31:24>(v2055)
  t400 = extract<23:16>(v2055)
  t401 = extract<15:8>(v2055)
  t402 = extract<63:56>(v2054)
  t403 = extract<55:48>(v2054)
  t404 = extract<47:40>(v2054)
  t405 = extract<39:32>(v2054)
  t406 = extract<31:24>(v2054)
  t407 = extract<23:16>(v2054)
  t408 = extract<15:8>(v2054)
  t409 = extract<63:56>(v2051)
  t410 = extract<55:48>(v2051)
  t411 = extract<47:40>(v2051)
  t412 = extract<39:32>(v2051)
  t413 = extract<31:24>(v2051)
  t414 = extract<23:16>(v2051)
  t415 = extract<15:8>(v2051)
  t416 = extract<63:56>(v2247)
  t417 = extract<55:48>(v2247)
  t418 = extract<47:40>(v2247)
  t419 = extract<39:32>(v2247)
  t420 = extract<31:24>(v2247)
  t421 = extract<23:16>(v2247)
  t422 = extract<15:8>(v2247)
  t423 = extract<63:56>(v2058)
  t424 = extract<55:48>(v2058)
  t425 = extract<47:40>(v2058)
  t426 = extract<39:32>(v2058)
  t427 = extract<31:24>(v2058)
  t428 = extract<23:16>(v2058)
  t429 = extract<15:8>(v2058)
  t430 = extract<63:56>(v2053)
  t431 = extract<55:48>(v2053)
  t432 = extract<47:40>(v2053)
  t433 = extract<39:32>(v2053)
  t434 = extract<31:24>(v2053)
  t435 = extract<23:16>(v2053)
  t436 = extract<15:8>(v2053)
  t437 = extract<63:56>(v2057)
  t438 = extract<55:48>(v2057)
  t439 = extract<47:40>(v2057)
  t440 = extract<39:32>(v2057)
  t441 = extract<31:24>(v2057)
  t442 = extract<23:16>(v2057)
  t443 = extract<15:8>(v2057)
  t444 = extract<63:56>(v2818)
  t445 = extract<55:48>(v2818)
  t446 = extract<47:40>(v2818)
  t447 = extract<39:32>(v2818)
  t448 = extract<31:24>(v2818)
  t449 = extract<23:16>(v2818)
  t450 = extract<15:8>(v2818)
  t451 = extract<63:56>(v3169)
  t452 = extract<55:48>(v3169)
  t453 = extract<47:40>(v3169)
  t454 = extract<39:32>(v3169)
  t455 = extract<31:24>(v3169)
  t456 = extract<23:16>(v3169)
  t457 = extract<15:8>(v3169)
  t458 = extract<63:56>(v3188)
  t459 = extract<55:48>(v3188)
  t460 = extract<47:40>(v3188)
  t461 = extract<39:32>(v3188)
  t462 = extract<31:24>(v3188)
  t463 = extract<23:16>(v3188)
  t464 = extract<15:8>(v3188)
  t465 = extract<63:56>(v3008)
  t466 = extract<55:48>(v3008)
  t467 = extract<47:40>(v3008)
  t468 = extract<39:32>(v3008)
  t469 = extract<31:24>(v3008)
  t470 = extract<23:16>(v3008)
  t471 = extract<15:8>(v3008)
  t472 = (v3417 - v3424)
  t473 = (extract<31:0>(v3456) & extract<31:0>(v3364))
  t474 = extract<63:56>(v3459)
  t475 = extract<55:48>(v3459)
  t476 = extract<47:40>(v3459)
  t477 = extract<39:32>(v3459)
  t478 = extract<31:24>(v3458)
  t479 = extract<23:16>(v3458)
  t480 = extract<15:8>(v3458)
  t481 = (v3585 - v3592)
  t482 = ((v3600 == 1) ? 0x1 : 0x0)
  t483 = (v3659 - v3666)
  t484 = ((v3681 == 1) ? 0x1 : 0x0)
  t485 = extract<31:0>(v3683)
  t486 = (v3753 - v3760)
  t487 = extract<31:0>(v3777)
  t488 = ((v3775 == 1) ? 0x1 : 0x0)
  t489 = (((v3681 == 1) ? 0x1 : 0x0) & ((v3600 == 1) ? 0x1 : 0x0))
  t490 = zext<?>(v3863)
  t491 = (v3864 & v3779)
  t492 = extract<63:56>(v3868)
  t493 = extract<55:48>(v3868)
  t494 = extract<47:40>(v3868)
  t495 = extract<39:32>(v3868)
  t496 = extract<31:24>(v3867)
  t497 = extract<23:16>(v3867)
  t498 = extract<15:8>(v3867)
  t499 = (v4081 - v4088)
  t500 = extract<31:0>(v4105)
  t501 = ((v4103 == 1) ? 0x1 : 0x0)
  t502 = (v4168 - v4175)
  t503 = extract<31:0>(v4192)
  t504 = ((v4190 == 1) ? 0x1 : 0x0)
  t505 = (v4255 - v4262)
  t506 = extract<31:0>(v4279)
  t507 = ((v4277 == 1) ? 0x1 : 0x0)
  t508 = extract<63:56>(v4340)
  t509 = extract<55:48>(v4340)
  t510 = extract<47:40>(v4340)
  t511 = extract<39:32>(v4340)
  t512 = extract<31:24>(v4340)
  t513 = extract<23:16>(v4340)
  t514 = extract<15:8>(v4340)
  t515 = (((v4190 == 1) ? 0x1 : 0x0) & ((v4103 == 1) ? 0x1 : 0x0))
  t516 = zext<?>(v4417)
  t517 = extract<31:24>(v4418)
  t518 = extract<23:16>(v4418)
  t519 = extract<15:8>(v4418)
  t520 = extract<63:56>(v4622)
  t521 = extract<55:48>(v4622)
  t522 = extract<47:40>(v4622)
  t523 = extract<39:32>(v4622)
  t524 = extract<31:24>(v4622)
  t525 = extract<23:16>(v4622)
  t526 = extract<15:8>(v4622)
  t527 = ((v4627 == 1) ? 0x1 : 0x0)
  t528 = extract<63:56>(v4704)
  t529 = extract<55:48>(v4704)
  t530 = extract<47:40>(v4704)
  t531 = extract<39:32>(v4704)
  t532 = extract<31:24>(v4704)
  t533 = extract<23:16>(v4704)
  t534 = extract<15:8>(v4704)
  t535 = ((v4709 == 1) ? 0x1 : 0x0)
  t536 = extract<63:56>(v4792)
  t537 = extract<55:48>(v4792)
  t538 = extract<47:40>(v4792)
  t539 = extract<39:32>(v4792)
  t540 = extract<31:24>(v4792)
  t541 = extract<23:16>(v4792)
  t542 = extract<15:8>(v4792)
  t543 = extract<63:56>(v4870)
  t544 = extract<55:48>(v4870)
  t545 = extract<47:40>(v4870)
  t546 = extract<39:32>(v4870)
  t547 = extract<31:24>(v4870)
  t548 = extract<23:16>(v4870)
  t549 = extract<15:8>(v4870)
  t550 = ((v4875 == 1) ? 0x1 : 0x0)
  t551 = extract<63:56>(v4945)
  t552 = extract<55:48>(v4945)
  t553 = extract<47:40>(v4945)
  t554 = extract<39:32>(v4945)
  t555 = extract<31:24>(v4945)
  t556 = extract<23:16>(v4945)
  t557 = extract<15:8>(v4945)
  t558 = extract<31:0>(v4722)
  t559 = ((((v4709 == 1) ? 0x1 : 0x0) & ((v4627 == 1) ? 0x1 : 0x0)) & ((v4875 == 1) ? 0x1 : 0x0))
  t560 = zext<?>(v5128)
  t561 = extract<63:56>(v5554)
  t562 = extract<55:48>(v5554)
  t563 = extract<47:40>(v5554)
  t564 = extract<39:32>(v5554)
  t565 = extract<31:24>(v5554)
  t566 = extract<23:16>(v5554)
  t567 = extract<15:8>(v5554)
  t568 = extract<63:56>(v5718)
  t569 = extract<55:48>(v5718)
  t570 = extract<47:40>(v5718)
  t571 = extract<39:32>(v5718)
  t572 = extract<31:24>(v5718)
  t573 = extract<23:16>(v5718)
  t574 = extract<15:8>(v5718)
  t575 = ((((v3237 == 0) ? 0x1 : 0x0) | v3347) | v3451)
  t576 = zext<?>(v5798)
  t577 = extract<63:56>(v6193)
  t578 = extract<55:48>(v6193)
  t579 = extract<47:40>(v6193)
  t580 = extract<39:32>(v6193)
  t581 = extract<31:24>(v6193)
  t582 = extract<23:16>(v6193)
  t583 = extract<15:8>(v6193)
  t584 = extract<63:56>(v5690)
  t585 = extract<55:48>(v5690)
  t586 = extract<47:40>(v5690)
  t587 = extract<39:32>(v5690)
  t588 = extract<31:24>(v5690)
  t589 = extract<23:16>(v5690)
  t590 = extract<15:8>(v5690)
  t591 = extract<63:56>(v6072)
  t592 = extract<55:48>(v6072)
  t593 = extract<47:40>(v6072)
  t594 = extract<39:32>(v6072)
  t595 = extract<31:24>(v6072)
  t596 = extract<23:16>(v6072)
  t597 = extract<15:8>(v6072)
  t598 = extract<63:56>(v6027)
  t599 = extract<55:48>(v6027)
  t600 = extract<47:40>(v6027)
  t601 = extract<39:32>(v6027)
  t602 = extract<31:24>(v6027)
  t603 = extract<23:16>(v6027)
  t604 = extract<15:8>(v6027)
  t605 = extract<63:56>(v6140)
  t606 = extract<55:48>(v6140)
  t607 = extract<47:40>(v6140)
  t608 = extract<39:32>(v6140)
  t609 = extract<31:24>(v6140)
  t610 = extract<23:16>(v6140)
  t611 = extract<15:8>(v6140)
  t612 = ((((v6189 == 0) ? 0x1 : 0x0) | 0x1) & 0x7d)
  t613 = zext<?>(v6290)
  t614 = (((v3775 == 1) ? 0x1 : 0x0) & ((v3600 == 1) ? 0x1 : 0x0))
  t615 = zext<?>(v6334)
  t616 = (v6338 & v6335)
  t617 = (((v4277 == 1) ? 0x1 : 0x0) & v4425)
  t618 = zext<?>(v6385)
  t619 = ((((v4627 == 1) ? 0x1 : 0x0) & ((v4875 == 1) ? 0x1 : 0x0)) & ((v4709 == 1) ? 0x1 : 0x0))
  t620 = zext<?>(v6419)
  t621 = (v6632 & v6349)
  t622 = extract<31:0>((v6725 + v6674))
  t623 = (extract<31:0>(v6794) + 0x496fc09b)
  t624 = extract<31:0>((v6839 + v6801))
  t625 = (0x1 - extract<31:0>(v6857))
  t626 = (extract<31:0>(v6939) - extract<31:0>(v6857))
  t627 = extract<31:0>(v6857)
  t628 = extract<31:24>(v6857)
  t629 = extract<23:16>(v6857)
  t630 = extract<15:8>(v6857)
  t631 = extract<31:24>(v7339)
  t632 = extract<23:16>(v7339)
  t633 = extract<15:8>(v7339)
  t634 = extract<7:0>(v7339)
  t635 = extract<31:0>(v7339)
  t636 = extract<63:56>(v7540)
  t637 = extract<55:48>(v7540)
  t638 = extract<47:40>(v7540)
  t639 = extract<39:32>(v7540)
  t640 = extract<31:24>(v7540)
  t641 = extract<23:16>(v7540)
  t642 = extract<15:8>(v7540)
  t643 = (v7556 - v7725)
  t644 = extract<63:56>(v7562)
  t645 = extract<55:48>(v7562)
  t646 = extract<47:40>(v7562)
  t647 = extract<39:32>(v7562)
  t648 = extract<31:24>(v7562)
  t649 = extract<23:16>(v7562)
  t650 = extract<15:8>(v7562)
  t651 = extract<63:56>(v7566)
  t652 = extract<55:48>(v7566)
  t653 = extract<47:40>(v7566)
  t654 = extract<39:32>(v7566)
  t655 = extract<31:24>(v7566)
  t656 = extract<23:16>(v7566)
  t657 = extract<15:8>(v7566)
  t658 = extract<63:56>(v7576)
  t659 = extract<55:48>(v7576)
  t660 = extract<47:40>(v7576)
  t661 = extract<39:32>(v7576)
  t662 = extract<31:24>(v7576)
  t663 = extract<23:16>(v7576)
  t664 = extract<15:8>(v7576)
  t665 = extract<63:56>(v7704)
  t666 = extract<55:48>(v7704)
  t667 = extract<47:40>(v7704)
  t668 = extract<39:32>(v7704)
  t669 = extract<31:24>(v7704)
  t670 = extract<23:16>(v7704)
  t671 = extract<15:8>(v7704)
  t672 = extract<63:56>(v7749)
  t673 = extract<55:48>(v7749)
  t674 = extract<47:40>(v7749)
  t675 = extract<39:32>(v7749)
  t676 = extract<31:24>(v7749)
  t677 = extract<23:16>(v7749)
  t678 = extract<15:8>(v7749)
  t679 = extract<63:56>(v7574)
  t680 = extract<55:48>(v7574)
  t681 = extract<47:40>(v7574)
  t682 = extract<39:32>(v7574)
  t683 = extract<31:24>(v7574)
  t684 = extract<23:16>(v7574)
  t685 = extract<15:8>(v7574)
  t686 = extract<63:56>(v7890)
  t687 = extract<55:48>(v7890)
  t688 = extract<47:40>(v7890)
  t689 = extract<39:32>(v7890)
  t690 = extract<31:24>(v7890)
  t691 = extract<23:16>(v7890)
  t692 = extract<15:8>(v7890)
  t693 = extract<63:56>(v7892)
  t694 = extract<55:48>(v7892)
  t695 = extract<47:40>(v7892)
  t696 = extract<39:32>(v7892)
  t697 = extract<31:24>(v7892)
  t698 = extract<23:16>(v7892)
  t699 = extract<15:8>(v7892)
  t700 = (v8181 & v8166)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18178c155: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1811f40df: mov rbp, rsp
    rbp = v2770;

    // 0x1811f40e9: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2234;

    // 0x1811f4104: mov rdi, qword ptr [r12 + 0x138]
    rdi = v2053;

    // 0x1811f4113: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1811f413e: mov r11, rcx
    r11 = v2864;

    // 0x1811f4162: mov r8, rcx
    r8 = v2898;

    // 0x1811f4191: lea rsi, [rcx + rdi]
    rsi = t1;

    // 0x1811f419f: mov rdx, rsi
    rdx = v2953;

    // 0x1811f41a2: mov r9, rsi
    r9 = v2953;

    // 0x1811f41a5: xor rdx, rax
    rdx = t2;

    // 0x1811f41a8: imul rdx, rax
    rdx = t3;

    // 0x1811f41ac: mov rcx, rdx
    rcx = v2968;

    // 0x1811f41af: shr rcx, 0x3c
    rcx = t4;

    // 0x1811f41b3: mov rsi, rdx
    rsi = v2968;

    // 0x1811f41b6: shr rsi, 0x20
    rsi = t5;

    // 0x1811f41ba: shr rsi, cl
    rsi = t6;

    // 0x1811f41bd: xor rsi, rdx
    rsi = t7;

    // 0x1811f41ca: mov rdi, r9
    rdi = v2959;

    // 0x1811f41cd: mov r10, r9
    r10 = v2959;

    // 0x1811f41d0: xor rdi, rdx
    rdi = t8;

    // 0x1811f41d3: imul rdi, rdx
    rdi = t9;

    // 0x1811f41d7: mov rcx, rdi
    rcx = v3017;

    // 0x1811f41da: shr rcx, 0x3c
    rcx = t10;

    // 0x1811f41de: mov r9, rdi
    r9 = v3017;

    // 0x1811f41e1: shr r9, 0x20
    r9 = t11;

    // 0x1811f41e5: shr r9, cl
    r9 = t12;

    // 0x1811f41e8: imul rsi, rax
    rsi = t13;

    // 0x1811f41ec: xor r9, rdi
    r9 = t14;

    // 0x1811f41ef: imul r9, rdx
    r9 = t15;

    // 0x1811f41fd: mov rdx, r10
    rdx = v3008;

    // 0x1811f4200: xor rdx, rax
    rdx = t16;

    // 0x1811f4203: imul rdx, rax
    rdx = t17;

    // 0x1811f4207: mov rcx, rdx
    rcx = v3072;

    // 0x1811f420a: shr rcx, 0x3c
    rcx = t18;

    // 0x1811f420e: mov rdi, rdx
    rdi = v3072;

    // 0x1811f4211: shr rdi, 0x20
    rdi = t19;

    // 0x1811f4215: shr rdi, cl
    rdi = t20;

    // 0x1811f4218: xor rdi, rdx
    rdi = t21;

    // 0x1811f421b: imul rdi, rax
    rdi = t22;

    // 0x1811f422e: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x1811f4254: add rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x1811f4263: xor r9, rsi
    r9 = t23;

    // 0x1811f4277: add r8, r9
    r8 = t24;

    // 0x1811f427a: xor rdi, rsi
    rdi = t25;

    // 0x1811f4289: xor r9, rdi
    r9 = t26;

    // 0x1811f428c: setne al
    rax = t27;

    // 0x1811f429d: mov rbx, r10
    rbx = v3008;

    // 0x1811f42a7: xor r10, rdi
    r10 = t28;

    // 0x1811f42aa: imul r10, rdi
    r10 = t29;

    // 0x1811f42ae: mov rcx, r10
    rcx = v3274;

    // 0x1811f42b1: shr rcx, 0x3c
    rcx = t30;

    // 0x1811f42b5: mov r11, r10
    r11 = v3274;

    // 0x1811f42b8: shr r11, 0x20
    r11 = t31;

    // 0x1811f42bc: shr r11, cl
    r11 = t32;

    // 0x1811f42bf: xor r11, r10
    r11 = t33;

    // 0x1811f42c2: imul r11, rdi
    r11 = t34;

    // 0x1811f42c6: xor r11, rsi
    r11 = t35;

    // 0x1811f42d5: xor rcx, r11
    rcx = t36;

    // 0x1811f42d8: setne al
    rax = t37;

    // 0x1811f42e1: or rcx, r9
    rcx = t38;

    // 0x1811f42e4: sete dil
    rdi = t39;

    // 0x1811f42f2: mov r10, rbx
    r10 = v3254;

    // 0x1811f42f5: xor r10, r9
    r10 = t40;

    // 0x1811f42f8: imul r10, r9
    r10 = t41;

    // 0x1811f42fc: mov rcx, r10
    rcx = v3377;

    // 0x1811f42ff: shr rcx, 0x3c
    rcx = t42;

    // 0x1811f4303: mov r11, r10
    r11 = v3377;

    // 0x1811f4306: shr r11, 0x20
    r11 = t43;

    // 0x1811f430a: shr r11, cl
    r11 = t44;

    // 0x1811f430d: xor r11, r10
    r11 = t45;

    // 0x1811f4310: imul r11, r9
    r11 = t46;

    // 0x1811f4314: xor r11, rsi
    r11 = t47;

    // 0x1811f4326: setne al
    rax = t48;

    // 0x1811f4332: sete al
    rax = t49;

    // 0x1811f4335: and eax, edi
    rax = t50;

    // 0x1811f433e: mov rsi, qword ptr [r12 + 0x178]
    rsi = v2057;

    // 0x1811f4350: mov r10, rsi
    r10 = v3477;

    // 0x1811f4353: xor r10, r9
    r10 = t51;

    // 0x1811f4356: imul r10, r9
    r10 = t52;

    // 0x1811f435a: mov rcx, r10
    rcx = v3490;

    // 0x1811f435d: shr rcx, 0x3c
    rcx = t53;

    // 0x1811f4361: mov rdi, r10
    rdi = v3490;

    // 0x1811f4364: shr rdi, 0x20
    rdi = t54;

    // 0x1811f4368: shr rdi, cl
    rdi = t55;

    // 0x1811f436b: xor rdi, r10
    rdi = t56;

    // 0x1811f4378: mov r11, rsi
    r11 = v3477;

    // 0x1811f437b: xor r11, r10
    r11 = t57;

    // 0x1811f437e: imul r11, r10
    r11 = t58;

    // 0x1811f4382: mov rcx, r11
    rcx = v3537;

    // 0x1811f4385: shr rcx, 0x3c
    rcx = t59;

    // 0x1811f4389: mov rbx, r11
    rbx = v3537;

    // 0x1811f438c: shr rbx, 0x20
    rbx = t60;

    // 0x1811f4390: shr rbx, cl
    rbx = t61;

    // 0x1811f4393: imul rdi, r9
    rdi = t62;

    // 0x1811f4397: xor rbx, r11
    rbx = t63;

    // 0x1811f439a: imul rbx, r10
    rbx = t64;

    // 0x1811f439e: imul r8, rax
    r8 = t65;

    // 0x1811f43a2: xor rbx, rdi
    rbx = t66;

    // 0x1811f43b2: sete r15b
    r15 = t67;

    // 0x1811f43c4: mov r10, rsi
    r10 = v3477;

    // 0x1811f43c7: xor r10, r9
    r10 = t68;

    // 0x1811f43ca: imul r10, r9
    r10 = t69;

    // 0x1811f43ce: mov rcx, r10
    rcx = v3619;

    // 0x1811f43d1: shr rcx, 0x3c
    rcx = t70;

    // 0x1811f43d5: mov r11, r10
    r11 = v3619;

    // 0x1811f43d8: shr r11, 0x20
    r11 = t71;

    // 0x1811f43dc: shr r11, cl
    r11 = t72;

    // 0x1811f43df: xor r11, r10
    r11 = t73;

    // 0x1811f43e2: imul r11, r9
    r11 = t74;

    // 0x1811f43e6: xor r11, rdi
    r11 = t75;

    // 0x1811f43f8: sete al
    rax = t76;

    // 0x1811f4408: mov r10, rsi
    r10 = v3477;

    // 0x1811f440b: xor r10, r9
    r10 = t77;

    // 0x1811f440e: imul r10, r9
    r10 = t78;

    // 0x1811f4412: mov rcx, r10
    rcx = v3703;

    // 0x1811f4415: shr rcx, 0x3c
    rcx = t79;

    // 0x1811f4419: mov r11, r10
    r11 = v3703;

    // 0x1811f441c: shr r11, 0x20
    r11 = t80;

    // 0x1811f4420: shr r11, cl
    r11 = t81;

    // 0x1811f4423: xor r11, r10
    r11 = t82;

    // 0x1811f4426: imul r11, r9
    r11 = t83;

    // 0x1811f442a: mov ebx, eax
    rbx = t84;

    // 0x1811f442c: and bl, r15b
    rbx = t85;

    // 0x1811f442f: xor r11, rdi
    r11 = t86;

    // 0x1811f4441: sete al
    rax = t87;

    // 0x1811f4444: mov r11d, eax
    r11 = t88;

    // 0x1811f4454: xor rsi, r9
    rsi = t89;

    // 0x1811f4457: imul rsi, r9
    rsi = t90;

    // 0x1811f445b: mov rcx, rsi
    rcx = v3798;

    // 0x1811f445e: shr rcx, 0x3c
    rcx = t91;

    // 0x1811f4462: mov r10, rsi
    r10 = v3798;

    // 0x1811f4465: shr r10, 0x20
    r10 = t92;

    // 0x1811f4469: shr r10, cl
    r10 = t93;

    // 0x1811f446c: xor r10, rsi
    r10 = t94;

    // 0x1811f446f: imul r10, r9
    r10 = t95;

    // 0x1811f4473: xor r10, rdi
    r10 = t96;

    // 0x1811f4476: sub r10, r8
    r10 = t97;

    // 0x1811f4483: add r13, r10
    r13 = t98;

    // 0x1811f4486: movzx eax, bl
    rax = t99;

    // 0x1811f4489: and eax, r11d
    rax = t100;

    // 0x1811f4493: imul r13, rax
    r13 = t101;

    // 0x1811f44a3: mov rdx, r14
    rdx = v2831;

    // 0x1811f44ae: mov rdi, qword ptr [r12 + 8]
    rdi = v2059;

    // 0x1811f44bd: mov r11, rdi
    r11 = v3913;

    // 0x1811f44c0: xor r11, r10
    r11 = t102;

    // 0x1811f44c3: imul r11, r10
    r11 = t103;

    // 0x1811f44c7: mov rcx, r11
    rcx = v3926;

    // 0x1811f44ca: shr rcx, 0x3c
    rcx = t104;

    // 0x1811f44ce: mov r9, r11
    r9 = v3926;

    // 0x1811f44d1: shr r9, 0x20
    r9 = t105;

    // 0x1811f44d5: shr r9, cl
    r9 = t106;

    // 0x1811f44d8: add r13, r8
    r13 = t107;

    // 0x1811f44db: xor r9, r11
    r9 = t108;

    // 0x1811f44de: imul r9, r10
    r9 = t109;

    // 0x1811f44ec: mov r10, rdi
    r10 = v3913;

    // 0x1811f44ef: xor r10, r8
    r10 = t110;

    // 0x1811f44f2: imul r10, r8
    r10 = t111;

    // 0x1811f44f6: mov rcx, r10
    rcx = v3985;

    // 0x1811f44f9: shr rcx, 0x3c
    rcx = t112;

    // 0x1811f44fd: mov rbx, r10
    rbx = v3985;

    // 0x1811f4500: shr rbx, 0x20
    rbx = t113;

    // 0x1811f4504: shr rbx, cl
    rbx = t114;

    // 0x1811f4507: xor rbx, r10
    rbx = t115;

    // 0x1811f450a: imul rbx, r8
    rbx = t116;

    // 0x1811f4530: sub rcx, r13
    rcx = t117;

    // 0x1811f4537: mov r11, rcx
    r11 = v4075;

    // 0x1811f453a: xor rbx, r9
    rbx = t118;

    // 0x1811f454c: sete al
    rax = t119;

    // 0x1811f454f: mov esi, eax
    rsi = t120;

    // 0x1811f455e: mov r10, rdi
    r10 = v3913;

    // 0x1811f4561: xor r10, r8
    r10 = t121;

    // 0x1811f4564: imul r10, r8
    r10 = t122;

    // 0x1811f4568: mov rcx, r10
    rcx = v4128;

    // 0x1811f456b: shr rcx, 0x3c
    rcx = t123;

    // 0x1811f456f: mov rbx, r10
    rbx = v4128;

    // 0x1811f4572: shr rbx, 0x20
    rbx = t124;

    // 0x1811f4576: shr rbx, cl
    rbx = t125;

    // 0x1811f4579: xor rbx, r10
    rbx = t126;

    // 0x1811f457c: imul rbx, r8
    rbx = t127;

    // 0x1811f4580: xor rbx, r9
    rbx = t128;

    // 0x1811f4592: sete al
    rax = t129;

    // 0x1811f4595: mov r14d, eax
    r14 = t130;

    // 0x1811f45a5: mov r10, rdi
    r10 = v3913;

    // 0x1811f45a8: xor r10, r8
    r10 = t131;

    // 0x1811f45ab: imul r10, r8
    r10 = t132;

    // 0x1811f45af: mov rcx, r10
    rcx = v4215;

    // 0x1811f45b2: shr rcx, 0x3c
    rcx = t133;

    // 0x1811f45b6: mov rbx, r10
    rbx = v4215;

    // 0x1811f45b9: shr rbx, 0x20
    rbx = t134;

    // 0x1811f45bd: shr rbx, cl
    rbx = t135;

    // 0x1811f45c0: xor rbx, r10
    rbx = t136;

    // 0x1811f45c3: imul rbx, r8
    rbx = t137;

    // 0x1811f45c7: xor rbx, r9
    rbx = t138;

    // 0x1811f45d9: sete al
    rax = t139;

    // 0x1811f45dc: mov ebx, eax
    rbx = t140;

    // 0x1811f45eb: xor rdi, r8
    rdi = t141;

    // 0x1811f45ee: imul rdi, r8
    rdi = t142;

    // 0x1811f45f2: mov rcx, rdi
    rcx = v4300;

    // 0x1811f45f5: shr rcx, 0x3c
    rcx = t143;

    // 0x1811f45f9: mov rax, rdi
    rax = v4300;

    // 0x1811f45fc: shr rax, 0x20
    rax = t144;

    // 0x1811f4600: shr rax, cl
    rax = t145;

    // 0x1811f4603: xor rax, rdi
    rax = t146;

    // 0x1811f4606: imul rax, r8
    rax = t147;

    // 0x1811f460a: xor rax, r9
    rax = t148;

    // 0x1811f4614: mov rcx, rax
    rcx = v4340;

    // 0x1811f4617: sub rcx, r13
    rcx = t149;

    // 0x1811f461a: mov rdi, r11
    rdi = v4079;

    // 0x1811f4621: sub rcx, r11
    rcx = v4360;

    // 0x1811f462e: add r11, rcx
    r11 = t150;

    // 0x1811f4631: mov ecx, r14d
    rcx = t130;

    // 0x1811f4634: and cl, sil
    rcx = t151;

    // 0x1811f4637: mov eax, ebx
    rax = t140;

    // 0x1811f463c: movzx ecx, cl
    rcx = t152;

    // 0x1811f4664: sub r9, rax
    r9 = v4463;

    // 0x1811f4667: sub r9, r13
    r9 = t153;

    // 0x1811f466a: mov r8, qword ptr [r12 + 0x78]
    r8 = v2048;

    // 0x1811f4679: mov r15, r8
    r15 = v4481;

    // 0x1811f467c: xor r15, rbx
    r15 = t154;

    // 0x1811f467f: imul r15, rbx
    r15 = t155;

    // 0x1811f4683: mov rcx, r15
    rcx = v4494;

    // 0x1811f4686: shr rcx, 0x3c
    rcx = t156;

    // 0x1811f468a: mov r10, r15
    r10 = v4494;

    // 0x1811f468d: shr r10, 0x20
    r10 = t157;

    // 0x1811f4691: shr r10, cl
    r10 = t158;

    // 0x1811f4694: mov rsi, r12
    rsi = v2673;

    // 0x1811f46a1: mov r14, r8
    r14 = v4481;

    // 0x1811f46a4: xor r14, r12
    r14 = t159;

    // 0x1811f46a7: imul r14, r12
    r14 = t160;

    // 0x1811f46ab: mov rcx, r14
    rcx = v4536;

    // 0x1811f46ae: shr rcx, 0x3c
    rcx = t161;

    // 0x1811f46b2: mov rax, r14
    rax = v4536;

    // 0x1811f46b5: shr rax, 0x20
    rax = t162;

    // 0x1811f46b9: shr rax, cl
    rax = t163;

    // 0x1811f46bc: xor r10, r15
    r10 = t164;

    // 0x1811f46bf: imul r10, rbx
    r10 = t165;

    // 0x1811f46c3: xor rax, r14
    rax = t166;

    // 0x1811f46c6: imul rax, r12
    rax = t167;

    // 0x1811f46da: xor r10, rax
    r10 = t168;

    // 0x1811f46e7: xor rcx, r10
    rcx = t169;

    // 0x1811f46ff: mov rbx, r8
    rbx = v4481;

    // 0x1811f4702: xor rbx, r10
    rbx = t170;

    // 0x1811f4705: imul rbx, r10
    rbx = t171;

    // 0x1811f4709: mov rcx, rbx
    rcx = v4655;

    // 0x1811f470c: shr rcx, 0x3c
    rcx = t172;

    // 0x1811f4710: mov r14, rbx
    r14 = v4655;

    // 0x1811f4713: shr r14, 0x20
    r14 = t173;

    // 0x1811f4717: shr r14, cl
    r14 = t174;

    // 0x1811f471a: xor r14, rbx
    r14 = t175;

    // 0x1811f471d: imul r14, r10
    r14 = t176;

    // 0x1811f4721: xor r14, rax
    r14 = t177;

    // 0x1811f472e: xor rcx, r14
    rcx = t178;

    // 0x1811f4738: sete r10b
    r10 = t179;

    // 0x1811f474a: mov r14, r8
    r14 = v4481;

    // 0x1811f474d: xor r14, rbx
    r14 = t180;

    // 0x1811f4750: imul r14, rbx
    r14 = t181;

    // 0x1811f4754: mov rcx, r14
    rcx = v4739;

    // 0x1811f4757: shr rcx, 0x3c
    rcx = t182;

    // 0x1811f475b: mov r15, r14
    r15 = v4739;

    // 0x1811f475e: shr r15, 0x20
    r15 = t183;

    // 0x1811f4762: shr r15, cl
    r15 = t184;

    // 0x1811f4769: mov rcx, qword ptr [rsi]
    rcx = v2710;

    // 0x1811f4773: mov rcx, qword ptr [rsi + 0x80]
    rcx = v2049;

    // 0x1811f477e: mov rcx, qword ptr [rsi + 0xc0]
    rcx = v2398;

    // 0x1811f47ac: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3122;

    // 0x1811f47b3: xor r15, r14
    r15 = t185;

    // 0x1811f47b6: imul r15, rbx
    r15 = t186;

    // 0x1811f47ba: xor r15, rax
    r15 = t187;

    // 0x1811f47c7: xor rcx, r15
    rcx = t188;

    // 0x1811f47d1: sete bl
    rbx = t189;

    // 0x1811f47e1: mov r14, r8
    r14 = v4481;

    // 0x1811f47e4: xor r14, rdx
    r14 = t190;

    // 0x1811f47e7: imul r14, rdx
    r14 = t191;

    // 0x1811f47eb: mov rcx, r14
    rcx = v4905;

    // 0x1811f47ee: shr rcx, 0x3c
    rcx = t192;

    // 0x1811f47f2: mov rdi, r14
    rdi = v4905;

    // 0x1811f47f5: shr rdi, 0x20
    rdi = t193;

    // 0x1811f47f9: shr rdi, cl
    rdi = t194;

    // 0x1811f47fc: xor rdi, r14
    rdi = t195;

    // 0x1811f47ff: imul rdi, rdx
    rdi = t196;

    // 0x1811f4803: xor rdi, rax
    rdi = t197;

    // 0x1811f480d: mov r14, rdi
    r14 = v4945;

    // 0x1811f4810: sub r14, r13
    r14 = t198;

    // 0x1811f4813: sub r14, qword ptr [rbp - 0x10]
    r14 = v4965;

    // 0x1811f4817: sub r14, r11
    r14 = v4973;

    // 0x1811f481a: sub r14, r9
    r14 = v4981;

    // 0x1811f4827: mov rax, rsi
    rax = v4848;

    // 0x1811f482a: xor rax, r12
    rax = v4997;

    // 0x1811f4831: mov rcx, rax
    rcx = v5008;

    // 0x1811f4838: mov rdx, rax
    rdx = v5008;

    // 0x1811f484c: add rdi, r14
    rdi = t199;

    // 0x1811f4860: mov r14, rsi
    r14 = v4848;

    // 0x1811f4863: mov r15, rsi
    r15 = v4848;

    // 0x1811f4866: xor r14, rax
    r14 = v5058;

    // 0x1811f486d: mov rcx, r14
    rcx = v5071;

    // 0x1811f4874: mov r12, r14
    r12 = v5071;

    // 0x1811f4885: mov eax, r10d
    rax = t200;

    // 0x1811f4888: and al, byte ptr [rbp - 1]
    rax = t201;

    // 0x1811f488b: and al, bl
    rax = t202;

    // 0x1811f488d: movzx eax, al
    rax = t203;

    // 0x1811f4890: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2864;

    // 0x1811f489a: mov rbx, rax
    rbx = v5134;

    // 0x1811f48c2: mov r14, r15
    r14 = v5062;

    // 0x1811f48c5: xor r14, rax
    r14 = v5182;

    // 0x1811f48cc: mov rcx, r14
    rcx = v5193;

    // 0x1811f48d3: mov r12, r14
    r12 = v5193;

    // 0x1811f490f: mov rax, r15
    rax = v5062;

    // 0x1811f4916: xor rax, rsi
    rax = v5277;

    // 0x1811f491d: mov rcx, rax
    rcx = v5299;

    // 0x1811f4924: mov r12, rax
    r12 = v5299;

    // 0x1811f4955: mov r10, rax
    r10 = v5369;

    // 0x1811f4962: mov rsi, r15
    rsi = v5062;

    // 0x1811f4965: xor rsi, rax
    rsi = v5378;

    // 0x1811f496c: mov rcx, rsi
    rcx = v5389;

    // 0x1811f4973: mov r15, rsi
    r15 = v5389;

    // 0x1811f4991: mov rax, r15
    rax = v5436;

    // 0x1811f4994: sub rax, r13
    rax = t204;

    // 0x1811f4997: sub rax, qword ptr [rbp - 0x10]
    rax = v5456;

    // 0x1811f499b: sub rax, r11
    rax = v5464;

    // 0x1811f499e: sub rax, r9
    rax = v5472;

    // 0x1811f49a1: sub rax, rdi
    rax = v5480;

    // 0x1811f49ae: add rcx, rax
    rcx = t205;

    // 0x1811f49b1: add r13, qword ptr [rbp - 0x98]
    r13 = t206;

    // 0x1811f49b8: add r13, qword ptr [rbp - 0xd8]
    r13 = v5506;

    // 0x1811f49bf: add r13, r9
    r13 = v5514;

    // 0x1811f49c2: add r13, rdi
    r13 = v5522;

    // 0x1811f49cf: add rdx, r13
    rdx = t207;

    // 0x1811f49d2: mov rax, r10
    rax = v5418;

    // 0x1811f49d9: add rdx, rcx
    rdx = v5540;

    // 0x1811f49f1: sub r8, rcx
    r8 = t208;

    // 0x1811f49fe: add rsi, r8
    rsi = t209;

    // 0x1811f4a0e: mov r8, qword ptr [rbp - 0x50]
    r8 = v4596;

    // 0x1811f4a12: mov rdx, r8
    rdx = v5610;

    // 0x1811f4a15: or rdx, qword ptr [rbp - 0xc0]
    rdx = v4038;

    // 0x1811f4a1c: or rdx, qword ptr [rbp - 0xb8]
    rdx = v4428;

    // 0x1811f4a2a: or rdx, rbx
    rdx = v5145;

    // 0x1811f4a2d: or rdx, rax
    rdx = v5548;

    // 0x1811f4a37: mov rcx, rdx
    rcx = v5646;

    // 0x1811f4a3a: mov r11, qword ptr [rbp - 0x90]
    r11 = v3868;

    // 0x1811f4a41: or rcx, r11
    rcx = v5666;

    // 0x1811f4a44: mov r13, qword ptr [rbp - 0xa0]
    r13 = v3459;

    // 0x1811f4a4b: mov rdi, r13
    rdi = v5675;

    // 0x1811f4a4e: or rdi, rcx
    rdi = t210;

    // 0x1811f4a51: imul rsi, rdi
    rsi = t211;

    // 0x1811f4a55: add r10, rsi
    r10 = t212;

    // 0x1811f4a58: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4792;

    // 0x1811f4a5c: sub rsi, qword ptr [rbp - 0xb0]
    rsi = t213;

    // 0x1811f4a63: mov r15, qword ptr [rbp - 0x140]
    r15 = v2938;

    // 0x1811f4a6a: sub rsi, r15
    rsi = t214;

    // 0x1811f4a6d: imul rsi, rdi
    rsi = t215;

    // 0x1811f4a75: mov rsi, r8
    rsi = v5610;

    // 0x1811f4a78: or rsi, rbx
    rsi = v5145;

    // 0x1811f4a7f: mov rdi, rax
    rdi = v5548;

    // 0x1811f4a82: or rdi, rsi
    rdi = v5735;

    // 0x1811f4a8f: mov rax, qword ptr [rbp - 0xd0]
    rax = v4805;

    // 0x1811f4a9e: add rsi, rax
    rsi = v5764;

    // 0x1811f4aa1: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3239;

    // 0x1811f4aa5: or dil, byte ptr [rbp - 0x38]
    rdi = t216;

    // 0x1811f4aa9: or dil, byte ptr [rbp - 0x30]
    rdi = t217;

    // 0x1811f4aad: movzx edi, dil
    rdi = t218;

    // 0x1811f4ab1: or rcx, rdi
    rcx = t219;

    // 0x1811f4abe: imul r9, rcx
    r9 = t220;

    // 0x1811f4acc: add r8, r9
    r8 = t221;

    // 0x1811f4add: mov rax, qword ptr [rbp - 0x128]
    rax = v3150;

    // 0x1811f4ae8: or rdi, r11
    rdi = t222;

    // 0x1811f4aeb: mov rbx, r11
    rbx = v5666;

    // 0x1811f4b03: add rax, r9
    rax = v5831;

    // 0x1811f4b06: mov r12, rax
    r12 = v5861;

    // 0x1811f4b0d: add rdi, qword ptr [rbp - 0x130]
    rdi = v3169;

    // 0x1811f4b22: mov rax, qword ptr [rbp - 0x120]
    rax = v3008;

    // 0x1811f4b29: mov r14, rax
    r14 = v5889;

    // 0x1811f4b2c: xor r14, r11
    r14 = t223;

    // 0x1811f4b2f: imul r14, r11
    r14 = t224;

    // 0x1811f4b33: mov rcx, r14
    rcx = v5900;

    // 0x1811f4b36: shr rcx, 0x3c
    rcx = t225;

    // 0x1811f4b3a: mov r9, r14
    r9 = v5900;

    // 0x1811f4b3d: shr r9, 0x20
    r9 = t226;

    // 0x1811f4b41: shr r9, cl
    r9 = t227;

    // 0x1811f4b44: add rdi, r12
    rdi = v5869;

    // 0x1811f4b47: xor r9, r14
    r9 = t228;

    // 0x1811f4b4a: imul r9, r11
    r9 = t229;

    // 0x1811f4b58: mov r14, rax
    r14 = v5889;

    // 0x1811f4b5b: xor r14, r11
    r14 = t230;

    // 0x1811f4b5e: imul r14, r11
    r14 = t231;

    // 0x1811f4b62: mov rcx, r14
    rcx = v5959;

    // 0x1811f4b65: shr rcx, 0x3c
    rcx = t232;

    // 0x1811f4b69: mov r12, r14
    r12 = v5959;

    // 0x1811f4b6c: shr r12, 0x20
    r12 = t233;

    // 0x1811f4b70: shr r12, cl
    r12 = t234;

    // 0x1811f4b73: xor r12, r14
    r12 = t235;

    // 0x1811f4b76: imul r12, r11
    r12 = t236;

    // 0x1811f4b7a: xor r12, r9
    r12 = t237;

    // 0x1811f4b87: xor r9, r12
    r9 = t238;

    // 0x1811f4b94: add rcx, r9
    rcx = t239;

    // 0x1811f4b97: mov r9, qword ptr [rbp - 0x150]
    r9 = v2805;

    // 0x1811f4b9e: imul r8, r9
    r8 = t240;

    // 0x1811f4ba2: imul rcx, r9
    rcx = t241;

    // 0x1811f4bb0: mov r11, qword ptr [rbp - 0xb0]
    r11 = v2818;

    // 0x1811f4bb7: imul r11, r9
    r11 = t242;

    // 0x1811f4bbb: sub r11, r15
    r11 = t243;

    // 0x1811f4bc1: imul r9, rcx
    r9 = t244;

    // 0x1811f4bc5: add r9, r11
    r9 = t245;

    // 0x1811f4bc8: mov r12, qword ptr [rbp - 0x18]
    r12 = v5718;

    // 0x1811f4bcc: add r12, rax
    r12 = t246;

    // 0x1811f4bcf: imul r9, r13
    r9 = t247;

    // 0x1811f4bd3: add rax, r9
    rax = t248;

    // 0x1811f4bd6: add r9, r15
    r9 = t249;

    // 0x1811f4bd9: sub rcx, r9
    rcx = t250;

    // 0x1811f4bdc: imul rcx, rbx
    rcx = t251;

    // 0x1811f4be0: add rax, rcx
    rax = t252;

    // 0x1811f4be3: add rcx, r9
    rcx = t253;

    // 0x1811f4be6: neg rcx
    rcx = t254;

    // 0x1811f4bed: add rcx, rax
    rcx = v6112;

    // 0x1811f4bf0: mov rax, qword ptr [rbp - 0xe0]
    rax = v4870;

    // 0x1811f4bf7: or rax, qword ptr [rbp - 0xe8]
    rax = t255;

    // 0x1811f4bfe: mov r9, qword ptr [rbp - 0x88]
    r9 = v2831;

    // 0x1811f4c0a: mov r14, qword ptr [rbp - 0x148]
    r14 = v3137;

    // 0x1811f4c11: mov r15, qword ptr [rbp - 0x78]
    r15 = v5062;

    // 0x1811f4c15: sub r14, r15
    r14 = v6163;

    // 0x1811f4c18: mov r11b, byte ptr [rbp - 5]
    r11 = t256;

    // 0x1811f4c1f: or rax, qword ptr [rbp - 0xf0]
    rax = t257;

    // 0x1811f4c26: mov rbx, qword ptr [rbp - 0x80]
    rbx = v4523;

    // 0x1811f4c2a: mov rax, qword ptr [rbp - 0x10]
    rax = v5554;

    // 0x1811f4c58: mov r12, rbx
    r12 = v6191;

    // 0x1811f4c5b: setne al
    rax = t258;

    // 0x1811f4c5e: or al, r11b
    rax = t259;

    // 0x1811f4c61: and al, dl
    rax = t260;

    // 0x1811f4c63: movzx eax, al
    rax = t261;

    // 0x1811f4c66: or eax, dword ptr [rbp - 0xa8]
    rax = t261;

    // 0x1811f4c70: add rax, r15
    rax = v6165;

    // 0x1811f4c7a: mov eax, dword ptr [rbp - 0x68]
    rax = t262;

    // 0x1811f4c7d: and al, byte ptr [rbp - 4]
    rax = t263;

    // 0x1811f4c80: movzx eax, al
    rax = t264;

    // 0x1811f4c83: mov edi, dword ptr [rbp - 0x6c]
    rdi = t265;

    // 0x1811f4c86: and edi, eax
    rdi = t266;

    // 0x1811f4c88: mov r10d, dword ptr [rbp - 0x58]
    r10 = t267;

    // 0x1811f4c8c: mov eax, r10d
    rax = t267;

    // 0x1811f4c8f: and al, byte ptr [rbp - 0x54]
    rax = t268;

    // 0x1811f4c97: mov r14, qword ptr [rbp - 0x48]
    r14 = v2864;

    // 0x1811f4ca4: mov r8, r9
    r8 = v6157;

    // 0x1811f4ca7: movzx edx, al
    rdx = t269;

    // 0x1811f4cae: mov al, byte ptr [rbp - 1]
    rax = t270;

    // 0x1811f4cb1: and al, byte ptr [rbp - 2]
    rax = t271;

    // 0x1811f4cb4: and al, byte ptr [rbp - 3]
    rax = t272;

    // 0x1811f4cb7: movzx eax, al
    rax = t273;

    // 0x1811f4cbd: or eax, edi
    rax = t266;

    // 0x1811f4cbf: or eax, edx
    rax = t266;

    // 0x1811f4cc1: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3239;

    // 0x1811f4cc5: or rcx, qword ptr [rbp - 0x30]
    rcx = t274;

    // 0x1811f4cc9: or rax, qword ptr [rbp - 0x38]
    rax = t275;

    // 0x1811f4ccd: or rax, rcx
    rax = t276;

    // 0x1811f4ce1: or rax, rcx
    rax = v6460;

    // 0x1811f4cee: imul rsi, rax
    rsi = t277;

    // 0x1811f4cfc: mul rcx
    rax = t278;
    rdx = t279;

    // 0x1811f4cff: mov rcx, rax
    rcx = v6509;

    // 0x1811f4d02: add rdx, rsi
    rdx = t280;

    // 0x1811f4d0f: add rcx, rax
    rcx = t281;

    // 0x1811f4d1c: adc rsi, rdx
    rsi = t282;

    // 0x1811f4d1f: mov rdx, qword ptr [rbp - 0x100]
    rdx = v4831;

    // 0x1811f4d2a: mov rax, rcx
    rax = v6526;

    // 0x1811f4d30: mov rdi, qword ptr [rbp - 0x108]
    rdi = v4818;

    // 0x1811f4d3b: add rdx, rdi
    rdx = v6559;

    // 0x1811f4d3e: add rdx, rsi
    rdx = v6546;

    // 0x1811f4d68: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v2792;

    // 0x1811f4d75: mov rsi, rdx
    rsi = v6622;

    // 0x1811f4d78: mov eax, dword ptr [rbp - 0x60]
    rax = t283;

    // 0x1811f4d7b: and eax, r10d
    rax = t284;

    // 0x1811f4d7e: mov r12d, dword ptr [rbp - 0x64]
    r12 = t285;

    // 0x1811f4d88: mov rdx, qword ptr [rbp - 0x98]
    rdx = v4779;

    // 0x1811f4da0: add rdi, qword ptr [rbp - 0x138]
    rdi = t286;

    // 0x1811f4da7: mov rcx, r8
    rcx = v6383;

    // 0x1811f4ddb: lea eax, [r10 + rdi]
    rax = t287;

    // 0x1811f4dfb: shr rdi, 0x20
    rdi = t288;

    // 0x1811f4e02: add edi, eax
    rdi = t289;

    // 0x1811f4e18: add r10, qword ptr [rbp - 0x118]
    r10 = t290;

    // 0x1811f4e2c: add r15, qword ptr [rbp - 0x158]
    r15 = t291;

    // 0x1811f4e44: lea r8d, [r10 + rax]
    r8 = t292;

    // 0x1811f4e48: sub r8d, edi
    r8 = t292;

    // 0x1811f4e4b: sub r8d, r13d
    r8 = t292;

    // 0x1811f4e4e: mov rax, qword ptr [rbp - 0xf8]
    rax = v5145;

    // 0x1811f4e5d: sub r11d, r15d
    r11 = t293;

    // 0x1811f4e64: shr r10, 0x20
    r10 = t294;

    // 0x1811f4e68: sub r10d, r15d
    r10 = t295;

    // 0x1811f4e6b: sub r10d, r11d
    r10 = t295;

    // 0x1811f4ea0: mov r9, rsi
    r9 = v6630;

    // 0x1811f4eab: mov rcx, qword ptr [rbp - 0x78]
    rcx = v5062;

    // 0x1811f4ec8: mov rsi, qword ptr [rbp - 0x80]
    rsi = v4523;

    // 0x1811f4eeb: mov rdx, qword ptr [rbp - 0x160]
    rdx = v2898;

    // 0x1811f4f07: mov r12, rsi
    r12 = v7108;

    // 0x1811f4f10: mov rax, rdx
    rax = v7161;

    // 0x1811f4f1a: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6747;

    // 0x1811f4f4b: add r10d, r15d
    r10 = t296;

    // 0x1811f4f55: shr r15, 0x20
    r15 = t297;

    // 0x1811f4f6a: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3459;

    // 0x1811f4f71: imul rax, rcx
    rax = t298;

    // 0x1811f4f7f: imul rdx, rcx
    rdx = t299;

    // 0x1811f4f8d: add rcx, rdx
    rcx = t300;

    // 0x1811f4f90: imul rcx, qword ptr [rbp - 0x90]
    rcx = t301;

    // 0x1811f4f98: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v4428;

    // 0x1811f4f9f: or rdi, qword ptr [rbp - 0xc0]
    rdi = v4038;

    // 0x1811f4fa6: sub rdx, rcx
    rdx = t302;

    // 0x1811f4fb3: add rsi, rdx
    rsi = t303;

    // 0x1811f4fba: sub rdx, rsi
    rdx = v7390;

    // 0x1811f4fc7: add rdi, rdx
    rdi = t304;

    // 0x1811f4fcf: sub rdx, rdi
    rdx = v7412;

    // 0x1811f4fdc: add r8, rdx
    r8 = t305;

    // 0x1811f4fe7: add rax, qword ptr [rbp - 0xc8]
    rax = t306;

    // 0x1811f4fee: add rax, rcx
    rax = t307;

    // 0x1811f4ff1: add rax, rsi
    rax = v7464;

    // 0x1811f4ff4: add rax, rdi
    rax = v7472;

    // 0x1811f4ff7: add rax, r8
    rax = v7480;

    // 0x1811f5004: add rcx, rax
    rcx = t308;

    // 0x1811f5007: add rcx, qword ptr [rbp - 0x10]
    rcx = t309;

    // 0x1811f5012: pop rbp
    rbp = v2057;

    // 0x1803b6cdc: mov rsp, r12
    rsp = v7211;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5690;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6072;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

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

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v6027;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v5929;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v6140;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v6305;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x180005711: mov rax, rcx
    rax = v7554;

    // 0x18000571e: mov rsi, rcx
    rsi = v7554;

    // 0x180005721: imul rsi, r8
    rsi = t310;

    // 0x180005725: mov r9, rsi
    r9 = v7656;

    // 0x180005728: shr r9, 0x20
    r9 = t311;

    // 0x18000572c: mov rcx, rsi
    rcx = v7656;

    // 0x18000572f: shr rcx, 0x3c
    rcx = t312;

    // 0x180005733: shr r9, cl
    r9 = t313;

    // 0x18000573f: xor rsi, r9
    rsi = t314;

    // 0x180005742: imul rsi, r8
    rsi = t315;

    // 0x180005746: xor rsi, rax
    rsi = t316;

    // 0x180005771: imul r10, rsi
    r10 = t317;

    // 0x18000577f: xor r11, r10
    r11 = t318;

    // 0x180005791: imul r10, rsi
    r10 = t319;

    // 0x18000579f: xor rdi, r10
    rdi = t320;

    // 0x1800057a2: add rdx, rdi
    rdx = t321;

    // 0x1800057a5: imul r8, rsi
    r8 = t322;

    // 0x1800057a9: xor rax, r9
    rax = t323;

    // 0x1800057ac: xor rax, r8
    rax = t324;

    // 0x1800057af: imul rcx, rsi
    rcx = t325;

    // 0x1800057ba: sub r8, rcx
    r8 = t326;

    // 0x1800057bd: mov rcx, rax
    rcx = v7775;

    // 0x180185a9d: mov rsi, rdx
    rsi = v7756;

    // 0x180185aa0: mov rbx, rcx
    rbx = v7796;

    // 0x180185aad: mov rdx, rcx
    rdx = v7796;

    // 0x180185ab0: imul rdx, rax
    rdx = t327;

    // 0x180185ab4: mov r15, rdx
    r15 = v7898;

    // 0x180185ab7: shr r15, 0x20
    r15 = t328;

    // 0x180185abb: mov rcx, rdx
    rcx = v7898;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t329;

    // 0x180185ac2: shr r15, cl
    r15 = t330;

    // 0x180185ac5: xor r15, rdx
    r15 = t331;

    // 0x180185ac8: imul r15, rax
    r15 = t332;

    // 0x180185acc: xor r15, rbx
    r15 = t333;

    // 0x180185ad9: imul rax, r15
    rax = t334;

    // 0x180185ae4: neg rax
    rax = t335;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t336;

    // 0x180185b00: neg rax
    rax = t337;

    // 0x180185b11: imul rax, r15
    rax = t338;

    // 0x180185b1c: neg rax
    rax = t339;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t340;

    // 0x180185b38: neg rax
    rax = t341;

    // 0x180185b49: imul rax, r15
    rax = t342;

    // 0x180185b57: xor r8, rbx
    r8 = t343;

    // 0x180185b5a: xor r8, rax
    r8 = t344;

    // 0x180185b67: imul rax, r15
    rax = t345;

    // 0x180185b72: sub r9, rax
    r9 = t346;

    // 0x18000fb78: push rbx
    rsp = 0x7fff001fef40;

    // 0x18000fb79: mov r11, rdx
    r11 = v8015;

    // 0x18000fb7c: mov r9, rcx
    r9 = v7979;

    // 0x18000fb89: mov rdx, r8
    rdx = v8032;

    // 0x18000fb8c: imul rdx, rax
    rdx = t347;

    // 0x18000fb90: mov r10, rdx
    r10 = v8111;

    // 0x18000fb93: shr r10, 0x20
    r10 = t348;

    // 0x18000fb97: mov rcx, rdx
    rcx = v8111;

    // 0x18000fb9a: shr rcx, 0x3c
    rcx = t349;

    // 0x18000fb9e: shr r10, cl
    r10 = t350;

    // 0x18000fba1: xor r10, rdx
    r10 = t351;

    // 0x18000fba4: imul r10, rax
    r10 = t352;

    // 0x18000fba8: xor r10, r8
    r10 = t353;

    // 0x18000fbb5: imul rax, r10
    rax = t354;

    // 0x18000fbc3: xor rcx, rax
    rcx = t355;

    // 0x18000fbd0: imul rax, r10
    rax = t356;

    // 0x18000fbde: xor r8, rax
    r8 = t357;

    // 0x18000fbeb: imul rax, r10
    rax = t358;

    // 0x18000fbf9: xor rsi, rax
    rsi = t359;

    // 0x18000fbfc: mov r10, rcx
    r10 = v8166;

    // 0x18000fc04: mov rax, r10
    rax = v8203;

    // 0x18000fc0a: div r11
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t360;
    *(uint8_t*)0x7fff001fee4e = t361;
    *(uint8_t*)0x7fff001fee4d = t362;
    *(uint8_t*)0x7fff001fee4c = t363;
    *(uint8_t*)0x7fff001fee4b = t364;
    *(uint8_t*)0x7fff001fee4a = t365;
    *(uint8_t*)0x7fff001fee49 = t366;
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
    *(uint8_t*)0x7fff001fee7f = t367;
    *(uint8_t*)0x7fff001fee7e = t368;
    *(uint8_t*)0x7fff001fee7d = t369;
    *(uint8_t*)0x7fff001fee7c = t370;
    *(uint8_t*)0x7fff001fee7b = t371;
    *(uint8_t*)0x7fff001fee7a = t372;
    *(uint8_t*)0x7fff001fee79 = t373;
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
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t374;
    *(uint8_t*)0x7fff001fee26 = t375;
    *(uint8_t*)0x7fff001fee25 = t376;
    *(uint8_t*)0x7fff001fee24 = t377;
    *(uint8_t*)0x7fff001fee23 = t378;
    *(uint8_t*)0x7fff001fee22 = t379;
    *(uint8_t*)0x7fff001fee21 = t380;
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
    *(uint8_t*)0x7fff001feebf = t381;
    *(uint8_t*)0x7fff001feebe = t382;
    *(uint8_t*)0x7fff001feebd = t383;
    *(uint8_t*)0x7fff001feebc = t384;
    *(uint8_t*)0x7fff001feebb = t385;
    *(uint8_t*)0x7fff001feeba = t386;
    *(uint8_t*)0x7fff001feeb9 = t387;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t388;
    *(uint8_t*)0x7fff001feec6 = t389;
    *(uint8_t*)0x7fff001feec5 = t390;
    *(uint8_t*)0x7fff001feec4 = t391;
    *(uint8_t*)0x7fff001feec3 = t392;
    *(uint8_t*)0x7fff001feec2 = t393;
    *(uint8_t*)0x7fff001feec1 = t394;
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
    *(uint8_t*)0x7fff001feee7 = t395;
    *(uint8_t*)0x7fff001feee6 = t396;
    *(uint8_t*)0x7fff001feee5 = t397;
    *(uint8_t*)0x7fff001feee4 = t398;
    *(uint8_t*)0x7fff001feee3 = t399;
    *(uint8_t*)0x7fff001feee2 = t400;
    *(uint8_t*)0x7fff001feee1 = t401;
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
    *(uint8_t*)0x7fff001feeff = t402;
    *(uint8_t*)0x7fff001feefe = t403;
    *(uint8_t*)0x7fff001feefd = t404;
    *(uint8_t*)0x7fff001feefc = t405;
    *(uint8_t*)0x7fff001feefb = t406;
    *(uint8_t*)0x7fff001feefa = t407;
    *(uint8_t*)0x7fff001feef9 = t408;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t409;
    *(uint8_t*)0x7fff001fef0e = t410;
    *(uint8_t*)0x7fff001fef0d = t411;
    *(uint8_t*)0x7fff001fef0c = t412;
    *(uint8_t*)0x7fff001fef0b = t413;
    *(uint8_t*)0x7fff001fef0a = t414;
    *(uint8_t*)0x7fff001fef09 = t415;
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
    *(uint8_t*)0x7fff001fef37 = t416;
    *(uint8_t*)0x7fff001fef36 = t417;
    *(uint8_t*)0x7fff001fef35 = t418;
    *(uint8_t*)0x7fff001fef34 = t419;
    *(uint8_t*)0x7fff001fef33 = t420;
    *(uint8_t*)0x7fff001fef32 = t421;
    *(uint8_t*)0x7fff001fef31 = t422;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t423;
    *(uint8_t*)0x7fff001fef66 = t424;
    *(uint8_t*)0x7fff001fef65 = t425;
    *(uint8_t*)0x7fff001fef64 = t426;
    *(uint8_t*)0x7fff001fef63 = t427;
    *(uint8_t*)0x7fff001fef62 = t428;
    *(uint8_t*)0x7fff001fef61 = t429;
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
    *(uint8_t*)0x7fff001fef7f = t430;
    *(uint8_t*)0x7fff001fef7e = t431;
    *(uint8_t*)0x7fff001fef7d = t432;
    *(uint8_t*)0x7fff001fef7c = t433;
    *(uint8_t*)0x7fff001fef7b = t434;
    *(uint8_t*)0x7fff001fef7a = t435;
    *(uint8_t*)0x7fff001fef79 = t436;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t437;
    *(uint8_t*)0x7fff001fefbe = t438;
    *(uint8_t*)0x7fff001fefbd = t439;
    *(uint8_t*)0x7fff001fefbc = t440;
    *(uint8_t*)0x7fff001fefbb = t441;
    *(uint8_t*)0x7fff001fefba = t442;
    *(uint8_t*)0x7fff001fefb9 = t443;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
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

    // 0x1803ea85f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18178c166: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18178c177: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1811f40de: push rbp
    *(uint8_t*)0x7fff001fee37 = t437;
    *(uint8_t*)0x7fff001fee36 = t438;
    *(uint8_t*)0x7fff001fee35 = t439;
    *(uint8_t*)0x7fff001fee34 = t440;
    *(uint8_t*)0x7fff001fee33 = t441;
    *(uint8_t*)0x7fff001fee32 = t442;
    *(uint8_t*)0x7fff001fee31 = t443;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1811f40ee: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x7f;
    *(uint8_t*)0x7fff001fed6a = 0xff;
    *(uint8_t*)0x7fff001fed69 = 0xb6;
    *(uint64_t*)0x7fff001fed68 = v2792;

    // 0x1811f40fd: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x60;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x4;
    *(uint64_t*)0x7fff001fece0 = v2805;

    // 0x1811f410c: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t444;
    *(uint8_t*)0x7fff001fed86 = t445;
    *(uint8_t*)0x7fff001fed85 = t446;
    *(uint8_t*)0x7fff001fed84 = t447;
    *(uint8_t*)0x7fff001fed83 = t448;
    *(uint8_t*)0x7fff001fed82 = t449;
    *(uint8_t*)0x7fff001fed81 = t450;
    *(uint64_t*)0x7fff001fed80 = v2818;

    // 0x1811f4125: cmp r14, rax
    *(bytes<0>*)<sym> = 0x58b79aebbdd62933;

    // 0x1811f4128: setb byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = 0x1;

    // 0x1811f4138: cmp r14, rax
    *(bytes<0>*)<sym> = 0x58b79aebbdd62934;

    // 0x1811f4141: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v2864;

    // 0x1811f4165: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x28;
    *(uint8_t*)0x7fff001fecd6 = 0xd0;
    *(uint8_t*)0x7fff001fecd5 = 0x21;
    *(uint8_t*)0x7fff001fecd4 = 0x3;
    *(uint8_t*)0x7fff001fecd3 = 0xf7;
    *(uint8_t*)0x7fff001fecd2 = 0x6e;
    *(uint8_t*)0x7fff001fecd1 = 0xde;
    *(uint64_t*)0x7fff001fecd0 = v2898;

    // 0x1811f418a: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0xff;
    *(uint8_t*)0x7fff001fecf6 = 0xff;
    *(uint8_t*)0x7fff001fecf5 = 0x9f;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0xff;
    *(uint8_t*)0x7fff001fecf2 = 0xff;
    *(uint8_t*)0x7fff001fecf1 = 0xfc;
    *(uint64_t*)0x7fff001fecf0 = v2938;

    // 0x1811f422a: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint64_t*)0x7fff001fee08 = v3122;

    // 0x1811f4236: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3137;

    // 0x1811f423f: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3150;

    // 0x1811f425c: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t451;
    *(uint8_t*)0x7fff001fed06 = t452;
    *(uint8_t*)0x7fff001fed05 = t453;
    *(uint8_t*)0x7fff001fed04 = t454;
    *(uint8_t*)0x7fff001fed03 = t455;
    *(uint8_t*)0x7fff001fed02 = t456;
    *(uint8_t*)0x7fff001fed01 = t457;
    *(uint64_t*)0x7fff001fed00 = v3169;

    // 0x1811f4266: mov qword ptr [rbp - 0x158], r9
    *(uint8_t*)0x7fff001fecdf = t458;
    *(uint8_t*)0x7fff001fecde = t459;
    *(uint8_t*)0x7fff001fecdd = t460;
    *(uint8_t*)0x7fff001fecdc = t461;
    *(uint8_t*)0x7fff001fecdb = t462;
    *(uint8_t*)0x7fff001fecda = t463;
    *(uint8_t*)0x7fff001fecd9 = t464;
    *(uint64_t*)0x7fff001fecd8 = v3188;

    // 0x1811f428f: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3239;

    // 0x1811f42a0: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = t465;
    *(uint8_t*)0x7fff001fed16 = t466;
    *(uint8_t*)0x7fff001fed15 = t467;
    *(uint8_t*)0x7fff001fed14 = t468;
    *(uint8_t*)0x7fff001fed13 = t469;
    *(uint8_t*)0x7fff001fed12 = t470;
    *(uint8_t*)0x7fff001fed11 = t471;
    *(uint64_t*)0x7fff001fed10 = v3008;

    // 0x1811f42db: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3337;

    // 0x1811f4323: cmp r11, rcx
    *(bytes<0>*)<sym> = t472;

    // 0x1811f4329: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3441;

    // 0x1811f4335: and eax, edi
    *(bytes<0>*)<sym> = t473;

    // 0x1811f4337: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t474;
    *(uint8_t*)0x7fff001fed96 = t475;
    *(uint8_t*)0x7fff001fed95 = t476;
    *(uint8_t*)0x7fff001fed94 = t477;
    *(uint8_t*)0x7fff001fed93 = t478;
    *(uint8_t*)0x7fff001fed92 = t479;
    *(uint8_t*)0x7fff001fed91 = t480;
    *(uint64_t*)0x7fff001fed90 = v3459;

    // 0x1811f43af: cmp rbx, rcx
    *(bytes<0>*)<sym> = t481;

    // 0x1811f43b6: mov byte ptr [rbp - 4], r15b
    *(uint8_t*)0x7fff001fee2c = t482;
    *(uint8_t*)0x7fff001fee2c = t482;

    // 0x1811f43f5: cmp r11, rcx
    *(bytes<0>*)<sym> = t483;

    // 0x1811f43fb: mov dword ptr [rbp - 0x6c], eax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = t484;
    *(uint32_t*)0x7fff001fedc4 = t485;

    // 0x1811f442a: mov ebx, eax
    *(bytes<0>*)<sym> = t485;

    // 0x1811f443e: cmp r11, rcx
    *(bytes<0>*)<sym> = t486;

    // 0x1811f4444: mov r11d, eax
    *(bytes<0>*)<sym> = t487;

    // 0x1811f4447: mov dword ptr [rbp - 0x68], eax
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint8_t*)0x7fff001fedc8 = t488;
    *(uint32_t*)0x7fff001fedc8 = t487;

    // 0x1811f4486: movzx eax, bl
    *(bytes<0>*)<sym> = t489;
    *(bytes<0>*)<sym> = t490;

    // 0x1811f4489: and eax, r11d
    *(bytes<0>*)<sym> = t491;

    // 0x1811f448c: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t492;
    *(uint8_t*)0x7fff001feda6 = t493;
    *(uint8_t*)0x7fff001feda5 = t494;
    *(uint8_t*)0x7fff001feda4 = t495;
    *(uint8_t*)0x7fff001feda3 = t496;
    *(uint8_t*)0x7fff001feda2 = t497;
    *(uint8_t*)0x7fff001feda1 = t498;
    *(uint64_t*)0x7fff001feda0 = v3868;

    // 0x1811f44a6: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xce6c3f15b4e84a0a;

    // 0x1811f4510: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = 0x11;
    *(uint8_t*)0x7fff001fedae = 0xce;
    *(uint8_t*)0x7fff001fedad = 0x45;
    *(uint8_t*)0x7fff001fedac = 0x92;
    *(uint8_t*)0x7fff001fedab = 0xa7;
    *(uint8_t*)0x7fff001fedaa = 0x7b;
    *(uint8_t*)0x7fff001feda9 = 0x40;
    *(uint64_t*)0x7fff001feda8 = v2831;

    // 0x1811f451c: mov dword ptr [rbp - 0x5c], esi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint32_t*)0x7fff001fedd4 = 0x0;

    // 0x1811f451f: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4038;

    // 0x1811f4549: cmp rbx, rcx
    *(bytes<0>*)<sym> = t499;

    // 0x1811f454f: mov esi, eax
    *(bytes<0>*)<sym> = t500;

    // 0x1811f4551: mov dword ptr [rbp - 0x64], eax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = t501;
    *(uint32_t*)0x7fff001fedcc = t500;

    // 0x1811f458f: cmp rbx, rcx
    *(bytes<0>*)<sym> = t502;

    // 0x1811f4595: mov r14d, eax
    *(bytes<0>*)<sym> = t503;

    // 0x1811f4598: mov dword ptr [rbp - 0x60], eax
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint8_t*)0x7fff001fedd0 = t504;
    *(uint32_t*)0x7fff001fedd0 = t503;

    // 0x1811f45d6: cmp rbx, rcx
    *(bytes<0>*)<sym> = t505;

    // 0x1811f45dc: mov ebx, eax
    *(bytes<0>*)<sym> = t506;

    // 0x1811f45de: mov dword ptr [rbp - 0x58], eax
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint8_t*)0x7fff001fedd8 = t507;
    *(uint32_t*)0x7fff001fedd8 = t506;

    // 0x1811f460d: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t508;
    *(uint8_t*)0x7fff001fecfe = t509;
    *(uint8_t*)0x7fff001fecfd = t510;
    *(uint8_t*)0x7fff001fecfc = t511;
    *(uint8_t*)0x7fff001fecfb = t512;
    *(uint8_t*)0x7fff001fecfa = t513;
    *(uint8_t*)0x7fff001fecf9 = t514;
    *(uint64_t*)0x7fff001fecf8 = v4340;

    // 0x1811f461d: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v4079;

    // 0x1811f463c: movzx ecx, cl
    *(bytes<0>*)<sym> = t515;
    *(bytes<0>*)<sym> = t516;

    // 0x1811f463f: mov dword ptr [rbp - 0x54], ecx
    *(uint8_t*)0x7fff001feddf = t517;
    *(uint8_t*)0x7fff001fedde = t518;
    *(uint8_t*)0x7fff001feddd = t519;
    *(uint8_t*)0x7fff001feddc = v4417;
    *(uint32_t*)0x7fff001feddc = v4418;

    // 0x1811f4644: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4428;

    // 0x1811f4653: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4450;

    // 0x1811f46d2: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v4596;

    // 0x1811f46ea: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t520;
    *(uint8_t*)0x7fff001fed46 = t521;
    *(uint8_t*)0x7fff001fed45 = t522;
    *(uint8_t*)0x7fff001fed44 = t523;
    *(uint8_t*)0x7fff001fed43 = t524;
    *(uint8_t*)0x7fff001fed42 = t525;
    *(uint8_t*)0x7fff001fed41 = t526;
    *(uint64_t*)0x7fff001fed40 = v4622;

    // 0x1811f46f1: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t527;
    *(uint8_t*)0x7fff001fee2f = t527;

    // 0x1811f4731: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t528;
    *(uint8_t*)0x7fff001fed4e = t529;
    *(uint8_t*)0x7fff001fed4d = t530;
    *(uint8_t*)0x7fff001fed4c = t531;
    *(uint8_t*)0x7fff001fed4b = t532;
    *(uint8_t*)0x7fff001fed4a = t533;
    *(uint8_t*)0x7fff001fed49 = t534;
    *(uint64_t*)0x7fff001fed48 = v4704;

    // 0x1811f473c: mov byte ptr [rbp - 3], r10b
    *(uint8_t*)0x7fff001fee2d = t535;
    *(uint8_t*)0x7fff001fee2d = t535;

    // 0x1811f4765: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v4523;

    // 0x1811f476c: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x9f;
    *(uint8_t*)0x7fff001fed9e = 0xae;
    *(uint8_t*)0x7fff001fed9d = 0xb2;
    *(uint8_t*)0x7fff001fed9c = 0x73;
    *(uint8_t*)0x7fff001fed9b = 0x8d;
    *(uint8_t*)0x7fff001fed9a = 0xfe;
    *(uint8_t*)0x7fff001fed99 = 0xa8;
    *(uint64_t*)0x7fff001fed98 = v4779;

    // 0x1811f477a: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t536;
    *(uint8_t*)0x7fff001fee1e = t537;
    *(uint8_t*)0x7fff001fee1d = t538;
    *(uint8_t*)0x7fff001fee1c = t539;
    *(uint8_t*)0x7fff001fee1b = t540;
    *(uint8_t*)0x7fff001fee1a = t541;
    *(uint8_t*)0x7fff001fee19 = t542;
    *(uint64_t*)0x7fff001fee18 = v4792;

    // 0x1811f4785: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xf0;
    *(uint64_t*)0x7fff001fed60 = v4805;

    // 0x1811f4793: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4818;

    // 0x1811f47a1: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4831;

    // 0x1811f47ca: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t543;
    *(uint8_t*)0x7fff001fed56 = t544;
    *(uint8_t*)0x7fff001fed55 = t545;
    *(uint8_t*)0x7fff001fed54 = t546;
    *(uint8_t*)0x7fff001fed53 = t547;
    *(uint8_t*)0x7fff001fed52 = t548;
    *(uint8_t*)0x7fff001fed51 = t549;
    *(uint64_t*)0x7fff001fed50 = v4870;

    // 0x1811f47d4: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = t550;
    *(uint8_t*)0x7fff001fee2e = t550;

    // 0x1811f4806: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = t551;
    *(uint8_t*)0x7fff001fed1e = t552;
    *(uint8_t*)0x7fff001fed1d = t553;
    *(uint8_t*)0x7fff001fed1c = t554;
    *(uint8_t*)0x7fff001fed1b = t555;
    *(uint8_t*)0x7fff001fed1a = t556;
    *(uint8_t*)0x7fff001fed19 = t557;
    *(uint64_t*)0x7fff001fed18 = v4945;

    // 0x1811f4885: mov eax, r10d
    *(bytes<0>*)<sym> = t558;

    // 0x1811f488d: movzx eax, al
    *(bytes<0>*)<sym> = t559;
    *(bytes<0>*)<sym> = t560;

    // 0x1811f48ac: cmp r12, rax
    *(bytes<0>*)<sym> = 0x28bda0c646c478c;

    // 0x1811f48b5: mov dword ptr [rbp - 0x1c], ecx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint32_t*)0x7fff001fee14 = 0x0;

    // 0x1811f48f9: cmp r12, rax
    *(bytes<0>*)<sym> = 0x2affdc306b9dfe27;

    // 0x1811f4902: mov dword ptr [rbp - 0x20], ecx
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint8_t*)0x7fff001fee10 = 0x0;
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x1811f4912: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5062;

    // 0x1811f4942: cmp r12, rax
    *(bytes<0>*)<sym> = 0x41c7fc2c484d0f96;

    // 0x1811f494d: mov dword ptr [rbp - 0x28], ecx
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x1811f498a: mov qword ptr [rbp - 0x110], r15
    *(uint8_t*)0x7fff001fed27 = 0x14;
    *(uint8_t*)0x7fff001fed26 = 0xb1;
    *(uint8_t*)0x7fff001fed25 = 0xea;
    *(uint8_t*)0x7fff001fed24 = 0x60;
    *(uint8_t*)0x7fff001fed23 = 0x3a;
    *(uint8_t*)0x7fff001fed22 = 0xd9;
    *(uint8_t*)0x7fff001fed21 = 0x78;
    *(uint64_t*)0x7fff001fed20 = v5436;

    // 0x1811f49dc: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t561;
    *(uint8_t*)0x7fff001fee26 = t562;
    *(uint8_t*)0x7fff001fee25 = t563;
    *(uint8_t*)0x7fff001fee24 = t564;
    *(uint8_t*)0x7fff001fee23 = t565;
    *(uint8_t*)0x7fff001fee22 = t566;
    *(uint8_t*)0x7fff001fee21 = t567;
    *(uint64_t*)0x7fff001fee20 = v5554;

    // 0x1811f4a23: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5145;

    // 0x1811f4a30: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5548;

    // 0x1811f4a71: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t568;
    *(uint8_t*)0x7fff001fee1e = t569;
    *(uint8_t*)0x7fff001fee1d = t570;
    *(uint8_t*)0x7fff001fee1c = t571;
    *(uint8_t*)0x7fff001fee1b = t572;
    *(uint8_t*)0x7fff001fee1a = t573;
    *(uint8_t*)0x7fff001fee19 = t574;
    *(uint64_t*)0x7fff001fee18 = v5718;

    // 0x1811f4a7b: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5735;

    // 0x1811f4aad: movzx edi, dil
    *(bytes<0>*)<sym> = t575;
    *(bytes<0>*)<sym> = t576;

    // 0x1811f4c2e: mov qword ptr [rbx], rax
    *(uint8_t*)0x7fff001fee47 = t577;
    *(uint8_t*)0x7fff001fee46 = t578;
    *(uint8_t*)0x7fff001fee45 = t579;
    *(uint8_t*)0x7fff001fee44 = t580;
    *(uint8_t*)0x7fff001fee43 = t581;
    *(uint8_t*)0x7fff001fee42 = t582;
    *(uint8_t*)0x7fff001fee41 = t583;
    *(uint64_t*)0x7fff001fee40 = v6193;

    // 0x1811f4c31: mov qword ptr [rbx + 0x78], r10
    *(uint8_t*)0x7fff001feebf = t584;
    *(uint8_t*)0x7fff001feebe = t585;
    *(uint8_t*)0x7fff001feebd = t586;
    *(uint8_t*)0x7fff001feebc = t587;
    *(uint8_t*)0x7fff001feebb = t588;
    *(uint8_t*)0x7fff001feeba = t589;
    *(uint8_t*)0x7fff001feeb9 = t590;
    *(uint64_t*)0x7fff001feeb8 = v5690;

    // 0x1811f4c35: mov qword ptr [rbx + 0x80], r12
    *(uint8_t*)0x7fff001feec7 = t591;
    *(uint8_t*)0x7fff001feec6 = t592;
    *(uint8_t*)0x7fff001feec5 = t593;
    *(uint8_t*)0x7fff001feec4 = t594;
    *(uint8_t*)0x7fff001feec3 = t595;
    *(uint8_t*)0x7fff001feec2 = t596;
    *(uint8_t*)0x7fff001feec1 = t597;
    *(uint64_t*)0x7fff001feec0 = v6072;

    // 0x1811f4c3c: mov qword ptr [rbx + 0xc0], rsi
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v5774;

    // 0x1811f4c43: mov qword ptr [rbx + 0xf8], r8
    *(uint8_t*)0x7fff001fef3f = t598;
    *(uint8_t*)0x7fff001fef3e = t599;
    *(uint8_t*)0x7fff001fef3d = t600;
    *(uint8_t*)0x7fff001fef3c = t601;
    *(uint8_t*)0x7fff001fef3b = t602;
    *(uint8_t*)0x7fff001fef3a = t603;
    *(uint8_t*)0x7fff001fef39 = t604;
    *(uint64_t*)0x7fff001fef38 = v6027;

    // 0x1811f4c4a: mov qword ptr [rbx + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v5929;

    // 0x1811f4c51: mov qword ptr [rbx + 0x138], rcx
    *(uint8_t*)0x7fff001fef7f = t605;
    *(uint8_t*)0x7fff001fef7e = t606;
    *(uint8_t*)0x7fff001fef7d = t607;
    *(uint8_t*)0x7fff001fef7c = t608;
    *(uint8_t*)0x7fff001fef7b = t609;
    *(uint8_t*)0x7fff001fef7a = t610;
    *(uint8_t*)0x7fff001fef79 = t611;
    *(uint64_t*)0x7fff001fef78 = v6140;

    // 0x1811f4c63: movzx eax, al
    *(bytes<0>*)<sym> = t612;
    *(bytes<0>*)<sym> = t613;

    // 0x1811f4c73: mov qword ptr [rbx + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v6305;

    // 0x1811f4c7a: mov eax, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = t487;

    // 0x1811f4c80: movzx eax, al
    *(bytes<0>*)<sym> = t614;
    *(bytes<0>*)<sym> = t615;

    // 0x1811f4c83: mov edi, dword ptr [rbp - 0x6c]
    *(bytes<0>*)<sym> = t485;

    // 0x1811f4c86: and edi, eax
    *(bytes<0>*)<sym> = t616;

    // 0x1811f4c88: mov r10d, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t506;

    // 0x1811f4ca7: movzx edx, al
    *(bytes<0>*)<sym> = t617;
    *(bytes<0>*)<sym> = t618;

    // 0x1811f4cb7: movzx eax, al
    *(bytes<0>*)<sym> = t619;
    *(bytes<0>*)<sym> = t620;

    // 0x1811f4d41: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v6552;

    // 0x1811f4d49: mov qword ptr [r12 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v6571;

    // 0x1811f4d78: mov eax, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t503;

    // 0x1811f4d7b: and eax, r10d
    *(bytes<0>*)<sym> = t621;

    // 0x1811f4d7e: mov r12d, dword ptr [rbp - 0x64]
    *(bytes<0>*)<sym> = t500;

    // 0x1811f4dd1: mov dword ptr [rbp - 0x18], eax
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x1811f4dd7: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x3d;
    *(uint8_t*)0x7fff001fedf2 = 0xb8;
    *(uint8_t*)0x7fff001fedf1 = 0xf;
    *(uint64_t*)0x7fff001fedf0 = v6725;

    // 0x1811f4ddb: lea eax, [r10 + rdi]
    *(bytes<0>*)<sym> = t622;

    // 0x1811f4de3: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6747;

    // 0x1811f4df7: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6779;

    // 0x1811f4e02: add edi, eax
    *(bytes<0>*)<sym> = t623;

    // 0x1811f4e44: lea r8d, [r10 + rax]
    *(bytes<0>*)<sym> = t624;

    // 0x1811f4e5d: sub r11d, r15d
    *(bytes<0>*)<sym> = t625;

    // 0x1811f4e68: sub r10d, r15d
    *(bytes<0>*)<sym> = t626;

    // 0x1811f4ecc: mov dword ptr [rsi + 0x198], ecx
    *(uint8_t*)0x7fff001fefdb = 0xfb;
    *(uint8_t*)0x7fff001fefda = 0x75;
    *(uint8_t*)0x7fff001fefd9 = 0x10;
    *(uint32_t*)0x7fff001fefd8 = 0xfb75105e;

    // 0x1811f4f0a: mov dword ptr [rsi + 0x19c], eax
    *(uint8_t*)0x7fff001fefdf = 0xaa;
    *(uint8_t*)0x7fff001fefde = 0x4c;
    *(uint8_t*)0x7fff001fefdd = 0x64;
    *(uint8_t*)0x7fff001fefdc = 0xc8;
    *(uint32_t*)0x7fff001fefdc = 0xaa4c64c8;

    // 0x1811f4f2d: mov dword ptr [rsi + 0x1a0], eax
    *(uint8_t*)0x7fff001fefe3 = 0xc2;
    *(uint8_t*)0x7fff001fefe2 = 0x47;
    *(uint8_t*)0x7fff001fefe1 = 0xf0;
    *(uint8_t*)0x7fff001fefe0 = 0x4e;
    *(uint32_t*)0x7fff001fefe0 = 0xc247f04e;

    // 0x1811f4f42: mov dword ptr [rsi + 0x1a4], eax
    *(uint8_t*)0x7fff001fefe7 = 0xb6;
    *(uint8_t*)0x7fff001fefe6 = 0x90;
    *(uint8_t*)0x7fff001fefe5 = 0x3f;
    *(uint8_t*)0x7fff001fefe4 = 0x65;
    *(uint32_t*)0x7fff001fefe4 = 0xb6903f65;

    // 0x1811f4f4b: add r10d, r15d
    *(bytes<0>*)<sym> = t627;

    // 0x1811f4f4e: mov dword ptr [rsi + 0x1a8], r10d
    *(uint8_t*)0x7fff001fefeb = t628;
    *(uint8_t*)0x7fff001fefea = t629;
    *(uint8_t*)0x7fff001fefe9 = t630;
    *(uint32_t*)0x7fff001fefe8 = v7323;

    // 0x1811f4f59: mov dword ptr [rsi + 0x1ac], r15d
    *(uint8_t*)0x7fff001fefef = t631;
    *(uint8_t*)0x7fff001fefee = t632;
    *(uint8_t*)0x7fff001fefed = t633;
    *(uint8_t*)0x7fff001fefec = t634;
    *(uint32_t*)0x7fff001fefec = t635;

    // 0x1803b6cdf: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x6c;
    *(uint64_t*)0x7fff001fee38 = 0x1803b6ce4;

    // 0x1803b6cec: call 0x18000570b
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x6c;
    *(uint64_t*)0x7fff001feff8 = 0x1803b6cf1;

    // 0x18000570b: push rsi
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint64_t*)0x7fff001feff0 = v7582;

    // 0x18000570c: push rdi
    *(uint8_t*)0x7fff001fefef = t636;
    *(uint8_t*)0x7fff001fefee = t637;
    *(uint8_t*)0x7fff001fefed = t638;
    *(uint8_t*)0x7fff001fefec = t639;
    *(uint8_t*)0x7fff001fefeb = t640;
    *(uint8_t*)0x7fff001fefea = t641;
    *(uint8_t*)0x7fff001fefe9 = t642;
    *(uint64_t*)0x7fff001fefe8 = v7540;

    // 0x180005736: test rdx, rdx
    *(bytes<0>*)<sym> = v7556;

    // 0x180005782: cmp rdx, r11
    *(bytes<0>*)<sym> = t643;

    // 0x1800057c0: call r8
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x80;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x57;
    *(uint64_t*)0x7fff001fefb8 = 0x1800057c3;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001fefb7 = t644;
    *(uint8_t*)0x7fff001fefb6 = t645;
    *(uint8_t*)0x7fff001fefb5 = t646;
    *(uint8_t*)0x7fff001fefb4 = t647;
    *(uint8_t*)0x7fff001fefb3 = t648;
    *(uint8_t*)0x7fff001fefb2 = t649;
    *(uint8_t*)0x7fff001fefb1 = t650;
    *(uint64_t*)0x7fff001fefb0 = v7562;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefaf = t651;
    *(uint8_t*)0x7fff001fefae = t652;
    *(uint8_t*)0x7fff001fefad = t653;
    *(uint8_t*)0x7fff001fefac = t654;
    *(uint8_t*)0x7fff001fefab = t655;
    *(uint8_t*)0x7fff001fefaa = t656;
    *(uint8_t*)0x7fff001fefa9 = t657;
    *(uint64_t*)0x7fff001fefa8 = v7566;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefa7 = t658;
    *(uint8_t*)0x7fff001fefa6 = t659;
    *(uint8_t*)0x7fff001fefa5 = t660;
    *(uint8_t*)0x7fff001fefa4 = t661;
    *(uint8_t*)0x7fff001fefa3 = t662;
    *(uint8_t*)0x7fff001fefa2 = t663;
    *(uint8_t*)0x7fff001fefa1 = t664;
    *(uint64_t*)0x7fff001fefa0 = v7576;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fef9f = t665;
    *(uint8_t*)0x7fff001fef9e = t666;
    *(uint8_t*)0x7fff001fef9d = t667;
    *(uint8_t*)0x7fff001fef9c = t668;
    *(uint8_t*)0x7fff001fef9b = t669;
    *(uint8_t*)0x7fff001fef9a = t670;
    *(uint8_t*)0x7fff001fef99 = t671;
    *(uint64_t*)0x7fff001fef98 = v7704;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fef97 = t672;
    *(uint8_t*)0x7fff001fef96 = t673;
    *(uint8_t*)0x7fff001fef95 = t674;
    *(uint8_t*)0x7fff001fef94 = t675;
    *(uint8_t*)0x7fff001fef93 = t676;
    *(uint8_t*)0x7fff001fef92 = t677;
    *(uint8_t*)0x7fff001fef91 = t678;
    *(uint64_t*)0x7fff001fef90 = v7749;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fef8f = t679;
    *(uint8_t*)0x7fff001fef8e = t680;
    *(uint8_t*)0x7fff001fef8d = t681;
    *(uint8_t*)0x7fff001fef8c = t682;
    *(uint8_t*)0x7fff001fef8b = t683;
    *(uint8_t*)0x7fff001fef8a = t684;
    *(uint8_t*)0x7fff001fef89 = t685;
    *(uint64_t*)0x7fff001fef88 = v7574;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x1;
    *(uint8_t*)0x7fff001fef5b = 0x80;
    *(uint8_t*)0x7fff001fef5a = 0x18;
    *(uint8_t*)0x7fff001fef59 = 0x5b;
    *(uint64_t*)0x7fff001fef58 = 0x180185b78;

    // 0x18000fb76: push rsi
    *(uint8_t*)0x7fff001fef57 = t686;
    *(uint8_t*)0x7fff001fef56 = t687;
    *(uint8_t*)0x7fff001fef55 = t688;
    *(uint8_t*)0x7fff001fef54 = t689;
    *(uint8_t*)0x7fff001fef53 = t690;
    *(uint8_t*)0x7fff001fef52 = t691;
    *(uint8_t*)0x7fff001fef51 = t692;
    *(uint64_t*)0x7fff001fef50 = v7890;

    // 0x18000fb77: push rdi
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v7961;

    // 0x18000fb78: push rbx
    *(uint8_t*)0x7fff001fef47 = t693;
    *(uint8_t*)0x7fff001fef46 = t694;
    *(uint8_t*)0x7fff001fef45 = t695;
    *(uint8_t*)0x7fff001fef44 = t696;
    *(uint8_t*)0x7fff001fef43 = t697;
    *(uint8_t*)0x7fff001fef42 = t698;
    *(uint8_t*)0x7fff001fef41 = t699;
    *(uint64_t*)0x7fff001fef40 = v7892;

    // 0x18000fbff: test r8, rcx
    *(bytes<0>*)<sym> = t700;
```
