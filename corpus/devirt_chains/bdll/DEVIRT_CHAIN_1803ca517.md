# Devirtualized pseudocode — chain bdll_1803ca517

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ca517` |
| seed | `0x83b4fce892db0d6b` |
| insns_emulated | `4000` |
| expected_insns | `1257` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14f2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1104 |
| raw mem_writes | 7133 |
| stmts after lifting | 8237 |
| constant-only writes before fold | 6633 |
| constant-only writes after fold  | 6633 |
| byte-stores coalesced | 181 |
| stmts killed by DCE | 6161 |
| CSE duplicate RHS avoided | 30 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x88638390776fb0ff
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef80
   rip = 0x14f4
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2050), 0x0)
    t2 = concat(extract<63:8>(v2247), 0x1)
    t3 = (v3047 ^ v3045)
    t4 = (v3049 * v3045)
    t5 = (v3060 >> 0x3c)
    t6 = (v3069 >> 0x20)
    t7 = (v3071 >> (zext<64>(extract<7:0>(v3062)) & 0x3f))
    t8 = (v3078 ^ v3056)
    t9 = (v3104 * v3045)
   t10 = (v3117 ^ v3115)
   t11 = (v3119 * v3115)
   t12 = (v3130 >> 0x3c)
   t13 = (v3139 >> 0x20)
   t14 = (v3141 >> (zext<64>(extract<7:0>(v3132)) & 0x3f))
   t15 = (v3148 ^ v3126)
   t16 = (v3155 * v3115)
   t17 = (v3162 ^ v3111)
   t18 = (v3173 + v3166)
   t19 = (v3185 ^ v3183)
   t20 = (v3187 * v3183)
   t21 = (v3198 >> 0x3c)
   t22 = (v3207 >> 0x20)
   t23 = (v3209 >> (zext<64>(extract<7:0>(v3200)) & 0x3f))
   t24 = (v3216 ^ v3194)
   t25 = (v3223 * v3183)
   t26 = (v3230 ^ v3111)
   t27 = (v3243 ^ v3241)
   t28 = (v3245 * v3241)
   t29 = (v3256 >> 0x3c)
   t30 = (v3265 >> 0x20)
   t31 = (v3267 >> (zext<64>(extract<7:0>(v3258)) & 0x3f))
   t32 = (v3281 ^ v3234)
   t33 = (v3274 ^ v3252)
   t34 = (v3290 * v3241)
   t35 = (v3297 ^ v3111)
   t36 = (v3308 ^ v3301)
   t37 = (v3310 | v3283)
   t38 = concat(0x0, ((v3329 == 1) ? 0x1 : 0x0))
   t39 = (v2805 ^ v3333)
   t40 = (v3335 * v3333)
   t41 = (v3346 >> 0x3c)
   t42 = (v3355 >> 0x20)
   t43 = (v3357 >> (zext<64>(extract<7:0>(v3348)) & 0x3f))
   t44 = (v3364 ^ v3342)
   t45 = (v3371 * v3333)
   t46 = (v3378 ^ v3111)
   t47 = concat(0x0, ((v3397 == 1) ? 0x1 : 0x0))
   t48 = zext<?>(v3405)
   t49 = (v3406 * v3175)
   t50 = (v3454 ^ v3452)
   t51 = (v3456 * v3452)
   t52 = (v3467 >> 0x3c)
   t53 = (v3476 >> 0x20)
   t54 = (v3478 >> (zext<64>(extract<7:0>(v3469)) & 0x3f))
   t55 = (v3485 ^ v3463)
   t56 = (v3559 * v3452)
   t57 = (v3572 ^ v3570)
   t58 = (v3574 * v3570)
   t59 = (v3585 >> 0x3c)
   t60 = (v3594 >> 0x20)
   t61 = (v3596 >> (zext<64>(extract<7:0>(v3587)) & 0x3f))
   t62 = (v3603 ^ v3581)
   t63 = (v3610 * v3570)
   t64 = (v3566 ^ v3617)
   t65 = (v3628 ^ v3621)
   t66 = (v3639 ^ v3637)
   t67 = (v3641 * v3637)
   t68 = (v3652 >> 0x3c)
   t69 = (v3661 >> 0x20)
   t70 = (v3663 >> (zext<64>(extract<7:0>(v3654)) & 0x3f))
   t71 = (v3670 ^ v3648)
   t72 = (v3677 * v3637)
   t73 = (v3684 ^ v3617)
   t74 = (v3695 ^ v3688)
   t75 = (v3739 - v3417)
   t76 = (v3752 + 0x6224d)
   t77 = (v3704 | v3630)
   t78 = concat(0x0, ((v3777 == 1) ? 0x1 : 0x0))
   t79 = (v3794 ^ v3792)
   t80 = (v3796 * v3792)
   t81 = (v3807 >> 0x3c)
   t82 = (v3816 >> 0x20)
   t83 = (v3818 >> (zext<64>(extract<7:0>(v3809)) & 0x3f))
   t84 = (v3825 ^ v3803)
   t85 = (v3832 * v3792)
   t86 = (v3839 ^ v3617)
   t87 = (v3857 ^ v3850)
   t88 = concat(0x0, ((v3882 == 1) ? 0x1 : 0x0))
   t89 = (v3901 ^ v3899)
   t90 = (v3903 * v3899)
   t91 = (v3914 >> 0x3c)
   t92 = (v3923 >> 0x20)
   t93 = (v3925 >> (zext<64>(extract<7:0>(v3916)) & 0x3f))
   t94 = (v3932 ^ v3910)
   t95 = (v3959 * v3899)
   t96 = (v3966 ^ v3617)
   t97 = (v3970 - v3977)
   t98 = (v3993 + v3985)
   t99 = (v4017 ^ v4015)
  t100 = (v4019 * v4015)
  t101 = (v4030 >> 0x3c)
  t102 = (v4039 >> 0x20)
  t103 = (v4041 >> (zext<64>(extract<7:0>(v4032)) & 0x3f))
  t104 = (v4048 ^ v4026)
  t105 = (v4064 ^ v4062)
  t106 = (v4066 * v4062)
  t107 = (v4077 >> 0x3c)
  t108 = (v4086 >> 0x20)
  t109 = (v4088 >> (zext<64>(extract<7:0>(v4079)) & 0x3f))
  t110 = (v4055 * v4015)
  t111 = (v4095 ^ v4073)
  t112 = (v4106 * v4062)
  t113 = (v4113 ^ v4102)
  t114 = (v4126 ^ v4124)
  t115 = (v4128 * v4124)
  t116 = (v4139 >> 0x3c)
  t117 = (v4148 >> 0x20)
  t118 = (v4150 >> (zext<64>(extract<7:0>(v4141)) & 0x3f))
  t119 = (v4164 ^ v4117)
  t120 = (v4157 ^ v4135)
  t121 = (v4186 * v4124)
  t122 = (v4193 ^ v4102)
  t123 = (v4204 ^ v4197)
  t124 = concat(extract<63:8>(v4197), 0x0)
  t125 = (v4248 - v4007)
  t126 = (v4275 | v4206)
  t127 = concat(extract<63:8>(v4206), ((v4282 == 1) ? 0x1 : 0x0))
  t128 = (v4288 ^ v4286)
  t129 = (v4290 * v4286)
  t130 = (v4301 >> 0x3c)
  t131 = (v4310 >> 0x20)
  t132 = (v4312 >> (zext<64>(extract<7:0>(v4303)) & 0x3f))
  t133 = (v4319 ^ v4297)
  t134 = (v4326 * v4286)
  t135 = concat(extract<63:8>(v4206), 0x0)
  t136 = (v4333 ^ v4102)
  t137 = (v4351 ^ v4344)
  t138 = concat(0x0, ((v4365 == 1) ? 0x1 : 0x0))
  t139 = (v3399 ^ v4382)
  t140 = (v4384 * v4382)
  t141 = (v4395 >> 0x3c)
  t142 = (v4404 >> 0x20)
  t143 = (v4406 >> (zext<64>(extract<7:0>(v4397)) & 0x3f))
  t144 = (v4413 ^ v4391)
  t145 = (v4442 * v4382)
  t146 = (v4449 ^ v4102)
  t147 = (v4471 - v4007)
  t148 = (v4491 ^ v4489)
  t149 = (v4493 * v4489)
  t150 = (v4504 >> 0x3c)
  t151 = (v4513 >> 0x20)
  t152 = (v4515 >> (zext<64>(extract<7:0>(v4506)) & 0x3f))
  t153 = (v4529 + v4481)
  t154 = (v4522 ^ v4500)
  t155 = (v4539 * v4489)
  t156 = (v4552 ^ v4550)
  t157 = (v4556 * v4550)
  t158 = (v4567 >> 0x3c)
  t159 = (v4576 >> 0x20)
  t160 = (v4578 >> (zext<64>(extract<7:0>(v4569)) & 0x3f))
  t161 = (v4585 ^ v4563)
  t162 = (v4592 * v4550)
  t163 = (v4599 ^ v4546)
  t164 = (v4610 ^ v4603)
  t165 = (v4621 ^ v4619)
  t166 = (v4623 * v4619)
  t167 = (v4634 >> 0x3c)
  t168 = (v4643 >> 0x20)
  t169 = (v4645 >> (zext<64>(extract<7:0>(v4636)) & 0x3f))
  t170 = (v4652 ^ v4630)
  t171 = (v4659 * v4619)
  t172 = (v4666 ^ v4546)
  t173 = (v4677 ^ v4670)
  t174 = (v4711 - v4703)
  t175 = (v4679 | v4612)
  t176 = concat(extract<63:8>(v4612), ((v4745 == 1) ? 0x1 : 0x0))
  t177 = (v4751 ^ v4749)
  t178 = (v4753 * v4749)
  t179 = (v4764 >> 0x3c)
  t180 = (v4773 >> 0x20)
  t181 = (v4775 >> (zext<64>(extract<7:0>(v4766)) & 0x3f))
  t182 = (v4782 ^ v4760)
  t183 = (v4789 * v4749)
  t184 = concat(extract<63:8>(v4612), 0x0)
  t185 = (v4796 ^ v4546)
  t186 = concat(0x0, ((v4822 == 1) ? 0x1 : 0x0))
  t187 = (v4847 ^ v4845)
  t188 = (v4849 * v4845)
  t189 = (v4860 >> 0x3c)
  t190 = (v4869 >> 0x20)
  t191 = (v4871 >> (zext<64>(extract<7:0>(v4862)) & 0x3f))
  t192 = (v4878 ^ v4856)
  t193 = (v4885 * v4845)
  t194 = (v4892 ^ v4546)
  t195 = (v4903 - v4007)
  t196 = (v4937 + v4929)
  t197 = (v4703 + v3492)
  t198 = (v4963 + v4955)
  t199 = (v5011 | v4166)
  t200 = (v4554 - v4828)
  t201 = concat(extract<63:8>(v4990), 0xb4)
  t202 = zext<?>(v5037)
  t203 = concat(extract<63:8>(v5038), 0xb5)
  t204 = (v5013 | v4206)
  t205 = concat(extract<63:8>(v4007), ((v5054 == 0) ? 0x1 : 0x0))
  t206 = concat(extract<63:8>(v4007), (((v5054 == 0) ? 0x1 : 0x0) | 0x1))
  t207 = concat(extract<63:8>(v4007), ((((v5054 == 0) ? 0x1 : 0x0) | 0x1) & 0xb5))
  t208 = zext<?>(v5073)
  t209 = (v5076 * v5020)
  t210 = (v5083 + v4828)
  t211 = (v5095 - v3533)
  t212 = concat(extract<63:8>(v4990), 0xb5)
  t213 = zext<?>(v5114)
  t214 = (v5117 | v3772)
  t215 = concat(extract<63:8>(v4007), ((v5124 == 0) ? 0x1 : 0x0))
  t216 = concat(extract<63:8>(v4007), (((v5124 == 0) ? 0x1 : 0x0) | 0x1))
  t217 = concat(extract<63:8>(v4007), ((((v5124 == 0) ? 0x1 : 0x0) | 0x1) & 0xb5))
  t218 = zext<?>(v5248)
  t219 = (v5251 * v5097)
  t220 = (v5258 + v3533)
  t221 = (v5326 + v4896)
  t222 = (v5364 + v5356)
  t223 = (v5444 - v5452)
  t224 = (v5462 + v5454)
  t225 = (v5452 + v5427)
  t226 = (v5492 + v5484)
  t227 = (v5494 + 0x28b34)
  t228 = (v5515 + v4453)
  t229 = (v5582 + v4990)
  t230 = zext<?>(v5645)
  t231 = zext<?>(v5760)
  t232 = zext<?>(v5913)
  t233 = zext<?>(v5952)
  t234 = zext<?>(v6029)
  t235 = zext<?>(v6068)
  t236 = zext<?>(v6107)
  t237 = zext<?>(v6222)
  t238 = zext<?>(v6337)
  t239 = zext<?>(v6376)
  t240 = zext<?>(v6529)
  t241 = (v6665 + v6663)
  t242 = (v6686 + v6663)
  t243 = (v6667 + 0x17fffb669)
  t244 = (v6715 + v6707)
  t245 = concat(0x0, (((~(v6818) & ~(v6822)) == 1) ? 0x1 : 0x0))
  t246 = (v6851 ^ v6805)
  t247 = (v6853 + v6843)
  t248 = (v6868 + v6860)
  t249 = (v6870 * v6824)
  t250 = (v6949 ^ v6805)
  t251 = (v6951 + v6843)
  t252 = (v6966 + v6958)
  t253 = (v6968 * v6824)
  t254 = (v6991 ^ v6805)
  t255 = (v7000 + v6993)
  t256 = (v7010 ^ v6805)
  t257 = (v7019 + v7012)
  t258 = (v7002 + v6843)
  t259 = (v7029 * v6824)
  t260 = (v7046 ^ v6805)
  t261 = (v7057 + v7048)
  t262 = (v7073 + v7065)
  t263 = (v7083 ^ v6805)
  t264 = (v7092 + v7085)
  t265 = (v7075 * v6824)
  t266 = (v7002 + v6830)
  t267 = (v7094 + v6843)
  t268 = (v7125 * v6824)
  t269 = (v7131 ^ v6805)
  t270 = (v7140 + v7133)
  t271 = (0xffffffffffffffff + zext<?>(v7144))
  t272 = zext<?>(v7193)
  t273 = zext<?>(v7196)
  t274 = zext<?>(v7199)
  t275 = (v7221 ^ v6805)
  t276 = (v7223 + v6843)
  t277 = (v7238 + v7230)
  t278 = (v7248 ^ v6805)
  t279 = (v7257 + v7250)
  t280 = (v7240 * v6824)
  t281 = (0x10 + v6878)
  t282 = (v7295 & v7293)
  t283 = (v7304 >> 0x23)
  t284 = zext<?>(v7321)
  t285 = (v7322 << 0x23)
  t286 = (v7297 - v6826)
  t287 = (v7337 + v7330)
  t288 = (v7355 ^ v7353)
  t289 = (v7357 * v7353)
  t290 = (v7368 >> 0x3c)
  t291 = (v7377 >> 0x20)
  t292 = (v7379 >> (zext<64>(extract<7:0>(v7370)) & 0x3f))
  t293 = (v7386 ^ v7364)
  t294 = (v7402 ^ v7400)
  t295 = (v7404 * v7400)
  t296 = (v7415 >> 0x3c)
  t297 = (v7424 >> 0x20)
  t298 = (v7426 >> (zext<64>(extract<7:0>(v7417)) & 0x3f))
  t299 = (v7393 * v7353)
  t300 = (v7433 ^ v7411)
  t301 = (v7444 * v7400)
  t302 = (v7440 ^ v7451)
  t303 = (v7464 ^ v7462)
  t304 = (v7468 * v7462)
  t305 = (v7479 >> 0x3c)
  t306 = (v7488 >> 0x20)
  t307 = (v7490 >> (zext<64>(extract<7:0>(v7481)) & 0x3f))
  t308 = (v7504 + v7455)
  t309 = (v7497 ^ v7475)
  t310 = (v7514 * v7462)
  t311 = (v7521 ^ v7451)
  t312 = (v7532 ^ v7525)
  t313 = (v7543 ^ v7541)
  t314 = (v7556 * v7541)
  t315 = (v7567 >> 0x3c)
  t316 = (v7576 >> 0x20)
  t317 = (v7578 >> (zext<64>(extract<7:0>(v7569)) & 0x3f))
  t318 = (v7585 ^ v7563)
  t319 = (v7592 * v7541)
  t320 = (v7599 ^ v7451)
  t321 = (v7610 ^ v7603)
  t322 = (v7345 * v6824)
  t323 = (v7647 * v6824)
  t324 = (v7612 | v7534)
  t325 = concat(0x0, ((v7682 == 1) ? 0x1 : 0x0))
  t326 = (v7688 ^ v7686)
  t327 = (v7690 * v7686)
  t328 = (v7701 >> 0x3c)
  t329 = (v7710 >> 0x20)
  t330 = (v7712 >> (zext<64>(extract<7:0>(v7703)) & 0x3f))
  t331 = (v7719 ^ v7697)
  t332 = (v7726 * v7686)
  t333 = (v7733 ^ v7451)
  t334 = concat(0x0, ((v7759 == 1) ? 0x1 : 0x0))
  t335 = zext<?>(v7763)
  t336 = (v7764 * v7506)
  t337 = concat(0x0, (((~(v7797) & ~(v7801)) == 1) ? 0x1 : 0x0))
  t338 = (v7807 ^ v7805)
  t339 = (v7809 * v7805)
  t340 = (v7820 >> 0x3c)
  t341 = (v7829 >> 0x20)
  t342 = (v7831 >> (zext<64>(extract<7:0>(v7822)) & 0x3f))
  t343 = (v7838 ^ v7816)
  t344 = (v7845 * v7805)
  t345 = (v7858 ^ v7856)
  t346 = (v7860 * v7856)
  t347 = (v7871 >> 0x3c)
  t348 = (v7880 >> 0x20)
  t349 = (v7882 >> (zext<64>(extract<7:0>(v7873)) & 0x3f))
  t350 = (v7889 ^ v7867)
  t351 = (v7896 * v7856)
  t352 = (v7903 ^ v7852)
  t353 = (v7916 ^ v7914)
  t354 = (v7918 * v7914)
  t355 = (v7929 >> 0x3c)
  t356 = (v7938 >> 0x20)
  t357 = (v7940 >> (zext<64>(extract<7:0>(v7931)) & 0x3f))
  t358 = (v7954 ^ v7907)
  t359 = (v7947 ^ v7925)
  t360 = (v7963 * v7914)
  t361 = (v7970 ^ v7852)
  t362 = (v7981 ^ v7974)
  t363 = zext<?>(v7990)
  t364 = zext<?>(v7993)
  t365 = (v8012 - v7771)
  t366 = (v8022 + v7771)
  t367 = -(v7771)
  t368 = (v8014 * v7994)
  t369 = (v7983 | v7956)
  t370 = concat(extract<63:8>(v6805), ((v8071 == 1) ? 0x1 : 0x0))
  t371 = (v8077 ^ v8075)
  t372 = (v8079 * v8075)
  t373 = (v8090 >> 0x3c)
  t374 = (v8099 >> 0x20)
  t375 = (v8101 >> (zext<64>(extract<7:0>(v8092)) & 0x3f))
  t376 = (v8108 ^ v8086)
  t377 = (v8115 * v8075)
  t378 = concat(0x0, ((((~(v7797) & ~(v7801)) == 1) ? 0x1 : 0x0) & ((v8071 == 1) ? 0x1 : 0x0)))
  t379 = (v8122 ^ v7852)
  t380 = concat(0x0, ((v8148 == 1) ? 0x1 : 0x0))
  t381 = zext<?>(v8155)
  t382 = zext<?>(v8158)
  t383 = (v6884 ^ v8177)
  t384 = (v8179 * v8177)
  t385 = (v8190 >> 0x3c)
  t386 = (v8210 >> 0x20)
  t387 = (v8212 >> (zext<64>(extract<7:0>(v8192)) & 0x3f))
  t388 = (v8219 ^ v8186)
  t389 = (v8226 * v8177)
  t390 = (v8233 ^ v7852)
  t391 = (v8244 - v8062)
  t392 = (v8265 + v8237)
  t393 = (v8267 + v8246)
  t394 = (v8275 * v8159)
  t395 = (v8246 - v8283)
  t396 = (v8295 + v8287)
  t397 = (v8309 ^ v8305)
  t398 = (v8311 * v8305)
  t399 = (v8322 >> 0x3c)
  t400 = (v8331 >> 0x20)
  t401 = (v8333 >> (zext<64>(extract<7:0>(v8324)) & 0x3f))
  t402 = (v8349 ^ v8347)
  t403 = (v8353 * v8347)
  t404 = (v8364 >> 0x3c)
  t405 = (v8373 >> 0x20)
  t406 = (v8375 >> (zext<64>(extract<7:0>(v8366)) & 0x3f))
  t407 = (v8340 ^ v8318)
  t408 = (v8389 * v8305)
  t409 = (v8382 ^ v8360)
  t410 = (v8400 * v8347)
  t411 = concat(extract<63:8>(v8411), (extract<7:0>(v8411) & (((~(v6818) & ~(v6822)) == 1) ? 0x1 : 0x0)))
  t412 = zext<?>(v8423)
  t413 = (v8297 * v8424)
  t414 = (v8407 ^ v8396)
  t415 = concat(0xcb318a364bb3b2, ((v8456 == 1) ? 0x1 : 0x0))
  t416 = (v8466 ^ v8464)
  t417 = (v8470 * v8464)
  t418 = (v8481 >> 0x3c)
  t419 = (v8490 >> 0x20)
  t420 = (v8492 >> (zext<64>(extract<7:0>(v8483)) & 0x3f))
  t421 = (v8499 ^ v8477)
  t422 = (v8506 * v8464)
  t423 = (v8513 ^ v8396)
  t424 = concat(0x0, ((v8539 == 1) ? 0x1 : 0x0))
  t425 = (v8545 ^ v8543)
  t426 = (v8547 * v8543)
  t427 = (v8558 >> 0x3c)
  t428 = (v8567 >> 0x20)
  t429 = (v8569 >> (zext<64>(extract<7:0>(v8560)) & 0x3f))
  t430 = (v8576 ^ v8554)
  t431 = (v8583 * v8543)
  t432 = concat(0xcb318a364bb3b2, (((v8456 == 1) ? 0x1 : 0x0) & ((v8539 == 1) ? 0x1 : 0x0)))
  t433 = concat(0xcb318a364bb3b2, ((((v8456 == 1) ? 0x1 : 0x0) & ((v8539 == 1) ? 0x1 : 0x0)) & (((~(v6818) & ~(v6822)) == 1) ? 0x1 : 0x0)))
  t434 = (v8590 ^ v8396)
  t435 = concat(0x0, ((v8630 == 1) ? 0x1 : 0x0))
  t436 = (v8642 ^ v8640)
  t437 = (v8644 * v8640)
  t438 = (v8655 >> 0x3c)
  t439 = (v8664 >> 0x20)
  t440 = (v8666 >> (zext<64>(extract<7:0>(v8657)) & 0x3f))
  t441 = (v8673 ^ v8651)
  t442 = (v8680 * v8640)
  t443 = (v8687 ^ v8396)
  t444 = (v8691 + v8246)
  t445 = (v8698 - v8283)
  t446 = (v8706 - v8437)
  t447 = (v8722 + v8714)
  t448 = (v8062 + v8024)
  t449 = (v8732 + v8283)
  t450 = (v8740 + v8437)
  t451 = (v8756 + v8748)
  t452 = zext<?>(v8767)
  t453 = zext<?>(v8770)
  t454 = (v8724 * v8771)
  t455 = (v8758 + v8778)
  t456 = -(v8790)
  t457 = (v8802 | v8804)
  t458 = (v8794 * v8806)
  t459 = (v8813 + v8790)
  t460 = (v8790 - v8827)
  t461 = (v8829 * v8806)
  t462 = (v8837 + v8827)
  t463 = (v8875 - v8873)
  t464 = (v8877 + v6803)
  t465 = (v8885 * v8806)
  t466 = (v8893 + v8873)
  t467 = (v8916 ^ v8918)
  t468 = (v8920 - v8927)
  t469 = (v8937 + v8929)
  t470 = (v8939 * v8806)
  t471 = (v8947 + v8927)
  t472 = (v8927 - v8981)
  t473 = (v8983 * v8806)
  t474 = (v8991 + v8981)
  t475 = (v9061 - zext<?>(v9053))
  t476 = concat(0x0, (((v8630 == 1) ? 0x1 : 0x0) & ((v8456 == 1) ? 0x1 : 0x0)))
  t477 = concat(0x0, ((((v8630 == 1) ? 0x1 : 0x0) & ((v8456 == 1) ? 0x1 : 0x0)) & (((~(v6818) & ~(v6822)) == 1) ? 0x1 : 0x0)))
  t478 = zext<?>(v9087)
  t479 = zext<?>(v9096)
  t480 = zext<?>(v9099)
  t481 = zext<?>(v9107)
  t482 = (v9115 * v9108)
  t483 = (v9121 * v9108)
  t484 = (v9117 + zext<?>(v9129))
  t485 = (v9167 - v9165)
  t486 = (v9177 + v9169)
  t487 = (v9187 + v8024)
  t488 = (v9197 | v9199)
  t489 = (v9179 * v9201)
  t490 = (v9189 + v9208)
  t491 = (v9231 + v8237)
  t492 = (v9233 * v9199)
  t493 = (v9245 + v9165)
  t494 = (v9247 + v9241)
  t495 = (v9274 * v9201)
  t496 = (v9282 * v9201)
  t497 = (v9294 + v9290)
  t498 = (v9296 * v8804)
  t499 = (v9290 - v9304)
  t500 = (v9318 + v9316)
  t501 = (v9320 * v8771)
  t502 = (v9276 + v6777)
  t503 = (v9332 + v9304)
  t504 = (v9340 + v9328)
  t505 = (v9356 + v9348)
  t506 = (v9358 + v8782)
  t507 = zext<?>(v9460)
  t508 = extract<63:56>(v2059)
  t509 = extract<55:48>(v2059)
  t510 = extract<47:40>(v2059)
  t511 = extract<39:32>(v2059)
  t512 = extract<31:24>(v2059)
  t513 = extract<23:16>(v2059)
  t514 = extract<15:8>(v2059)
  t515 = extract<63:56>(v2050)
  t516 = extract<55:48>(v2050)
  t517 = extract<47:40>(v2050)
  t518 = extract<39:32>(v2050)
  t519 = extract<31:24>(v2050)
  t520 = extract<23:16>(v2050)
  t521 = extract<15:8>(v2050)
  t522 = extract<63:56>(v2056)
  t523 = extract<55:48>(v2056)
  t524 = extract<47:40>(v2056)
  t525 = extract<39:32>(v2056)
  t526 = extract<31:24>(v2056)
  t527 = extract<23:16>(v2056)
  t528 = extract<15:8>(v2056)
  t529 = extract<63:56>(v2048)
  t530 = extract<55:48>(v2048)
  t531 = extract<47:40>(v2048)
  t532 = extract<39:32>(v2048)
  t533 = extract<31:24>(v2048)
  t534 = extract<23:16>(v2048)
  t535 = extract<15:8>(v2048)
  t536 = extract<63:56>(v2049)
  t537 = extract<55:48>(v2049)
  t538 = extract<47:40>(v2049)
  t539 = extract<39:32>(v2049)
  t540 = extract<31:24>(v2049)
  t541 = extract<23:16>(v2049)
  t542 = extract<15:8>(v2049)
  t543 = extract<63:56>(v2055)
  t544 = extract<55:48>(v2055)
  t545 = extract<47:40>(v2055)
  t546 = extract<39:32>(v2055)
  t547 = extract<31:24>(v2055)
  t548 = extract<23:16>(v2055)
  t549 = extract<15:8>(v2055)
  t550 = extract<63:56>(v2054)
  t551 = extract<55:48>(v2054)
  t552 = extract<47:40>(v2054)
  t553 = extract<39:32>(v2054)
  t554 = extract<31:24>(v2054)
  t555 = extract<23:16>(v2054)
  t556 = extract<15:8>(v2054)
  t557 = extract<63:56>(v2051)
  t558 = extract<55:48>(v2051)
  t559 = extract<47:40>(v2051)
  t560 = extract<39:32>(v2051)
  t561 = extract<31:24>(v2051)
  t562 = extract<23:16>(v2051)
  t563 = extract<15:8>(v2051)
  t564 = extract<63:56>(v2247)
  t565 = extract<55:48>(v2247)
  t566 = extract<47:40>(v2247)
  t567 = extract<39:32>(v2247)
  t568 = extract<31:24>(v2247)
  t569 = extract<23:16>(v2247)
  t570 = extract<15:8>(v2247)
  t571 = extract<63:56>(v2058)
  t572 = extract<55:48>(v2058)
  t573 = extract<47:40>(v2058)
  t574 = extract<39:32>(v2058)
  t575 = extract<31:24>(v2058)
  t576 = extract<23:16>(v2058)
  t577 = extract<15:8>(v2058)
  t578 = extract<63:56>(v2053)
  t579 = extract<55:48>(v2053)
  t580 = extract<47:40>(v2053)
  t581 = extract<39:32>(v2053)
  t582 = extract<31:24>(v2053)
  t583 = extract<23:16>(v2053)
  t584 = extract<15:8>(v2053)
  t585 = extract<63:56>(v2057)
  t586 = extract<55:48>(v2057)
  t587 = extract<47:40>(v2057)
  t588 = extract<39:32>(v2057)
  t589 = extract<31:24>(v2057)
  t590 = extract<23:16>(v2057)
  t591 = extract<15:8>(v2057)
  t592 = (v3382 - v3389)
  t593 = (extract<31:0>(v3403) & extract<31:0>(v3331))
  t594 = extract<63:56>(v3520)
  t595 = extract<55:48>(v3520)
  t596 = extract<47:40>(v3520)
  t597 = extract<39:32>(v3520)
  t598 = extract<31:24>(v3520)
  t599 = extract<23:16>(v3520)
  t600 = extract<15:8>(v3520)
  t601 = extract<63:56>(v3417)
  t602 = extract<55:48>(v3417)
  t603 = extract<47:40>(v3417)
  t604 = extract<39:32>(v3417)
  t605 = extract<31:24>(v3417)
  t606 = extract<23:16>(v3417)
  t607 = extract<15:8>(v3417)
  t608 = extract<63:56>(v3772)
  t609 = extract<55:48>(v3772)
  t610 = extract<47:40>(v3772)
  t611 = extract<39:32>(v3772)
  t612 = extract<31:24>(v3772)
  t613 = extract<23:16>(v3772)
  t614 = extract<15:8>(v3772)
  t615 = extract<63:56>(v3877)
  t616 = extract<55:48>(v3877)
  t617 = extract<47:40>(v3877)
  t618 = extract<39:32>(v3877)
  t619 = extract<31:24>(v3877)
  t620 = extract<23:16>(v3877)
  t621 = extract<15:8>(v3877)
  t622 = extract<63:56>(v4166)
  t623 = extract<55:48>(v4166)
  t624 = extract<47:40>(v4166)
  t625 = extract<39:32>(v4166)
  t626 = extract<31:24>(v4166)
  t627 = extract<23:16>(v4166)
  t628 = extract<15:8>(v4166)
  t629 = extract<63:56>(v4206)
  t630 = extract<55:48>(v4206)
  t631 = extract<47:40>(v4206)
  t632 = extract<39:32>(v4206)
  t633 = extract<31:24>(v4206)
  t634 = extract<23:16>(v4206)
  t635 = extract<15:8>(v4206)
  t636 = extract<63:56>(v4360)
  t637 = extract<55:48>(v4360)
  t638 = extract<47:40>(v4360)
  t639 = extract<39:32>(v4360)
  t640 = extract<31:24>(v4360)
  t641 = extract<23:16>(v4360)
  t642 = extract<15:8>(v4360)
  t643 = extract<63:56>(v4453)
  t644 = extract<55:48>(v4453)
  t645 = extract<47:40>(v4453)
  t646 = extract<39:32>(v4453)
  t647 = extract<31:24>(v4453)
  t648 = extract<23:16>(v4453)
  t649 = extract<15:8>(v4453)
  t650 = (v4807 - v4814)
  t651 = extract<63:56>(v4990)
  t652 = extract<55:48>(v4990)
  t653 = extract<47:40>(v4990)
  t654 = extract<39:32>(v4990)
  t655 = extract<31:24>(v4990)
  t656 = extract<23:16>(v4990)
  t657 = extract<15:8>(v4990)
  t658 = extract<31:0>(v5035)
  t659 = ((((v5054 == 0) ? 0x1 : 0x0) | 0x1) & 0xb5)
  t660 = zext<?>(v5072)
  t661 = extract<31:0>(v5107)
  t662 = extract<63:56>(v4998)
  t663 = extract<55:48>(v4998)
  t664 = extract<47:40>(v4998)
  t665 = extract<39:32>(v4998)
  t666 = extract<31:24>(v4998)
  t667 = extract<23:16>(v4998)
  t668 = extract<15:8>(v4998)
  t669 = extract<63:56>(v5087)
  t670 = extract<55:48>(v5087)
  t671 = extract<47:40>(v5087)
  t672 = extract<39:32>(v5087)
  t673 = extract<31:24>(v5087)
  t674 = extract<23:16>(v5087)
  t675 = extract<15:8>(v5087)
  t676 = ((((v5124 == 0) ? 0x1 : 0x0) | 0x1) & 0xb5)
  t677 = zext<?>(v5247)
  t678 = extract<63:56>(v5262)
  t679 = extract<55:48>(v5262)
  t680 = extract<47:40>(v5262)
  t681 = extract<39:32>(v5262)
  t682 = extract<31:24>(v5262)
  t683 = extract<23:16>(v5262)
  t684 = extract<15:8>(v5262)
  t685 = extract<63:56>(v5496)
  t686 = extract<55:48>(v5496)
  t687 = extract<47:40>(v5496)
  t688 = extract<39:32>(v5496)
  t689 = extract<31:24>(v5496)
  t690 = extract<23:16>(v5496)
  t691 = extract<15:8>(v5496)
  t692 = concat(v5146, v5147, v5148, v5149, v5150, v5151, v5152, v5153, v5135, v5136, v5137, v5138, v5139, v5140, v5141, v5142)
  t693 = concat(v2165, v2166, v2167, v2168, v2169, v2170, v2171, v2172, v2146, v2147, v2148, v2149, v2150, v2151, v2152, v2153)
  t694 = concat(v2294, v2295, v2296, v2297, v2298, v2299, v2300, v2301, v2275, v2276, v2277, v2278, v2279, v2280, v2281, v2282)
  t695 = concat(v2316, v2317, v2318, v2319, v2320, v2321, v2322, v2323, v2305, v2306, v2307, v2308, v2309, v2310, v2311, v2312)
  t696 = concat(v2365, v2366, v2367, v2368, v2369, v2370, v2371, v2372, v2346, v2347, v2348, v2349, v2350, v2351, v2352, v2353)
  t697 = concat(v2376, v2377, v2378, v2379, v2380, v2381, v2382, v2383, v2357, v2358, v2359, v2360, v2361, v2362, v2363, v2364)
  t698 = concat(v2415, v2416, v2417, v2418, v2419, v2420, v2421, v2422, v2401, v2402, v2403, v2404, v2405, v2406, v2407, v2408)
  t699 = concat(v2475, v2476, v2477, v2478, v2479, v2480, v2481, v2482, v2464, v2465, v2466, v2467, v2468, v2469, v2470, v2471)
  t700 = concat(v2543, v2544, v2545, v2546, v2547, v2548, v2549, v2550, v5271, v5272, v5273, v5274, v5275, v5276, v5277, v5278)
  t701 = concat(v2554, v2555, v2556, v2557, v2558, v2559, v2560, v2561, v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542)
  t702 = concat(v2633, v2634, v2635, v2636, v2637, v2638, v2639, v2640, v2622, v2623, v2624, v2625, v2626, v2627, v2628, v2629)
  t703 = extract<63:56>(v6667)
  t704 = extract<55:48>(v6667)
  t705 = extract<47:40>(v6667)
  t706 = extract<39:32>(v6667)
  t707 = extract<31:24>(v6667)
  t708 = extract<23:16>(v6667)
  t709 = extract<15:8>(v6667)
  t710 = extract<63:56>(v6688)
  t711 = extract<55:48>(v6688)
  t712 = extract<47:40>(v6688)
  t713 = extract<39:32>(v6688)
  t714 = extract<31:24>(v6688)
  t715 = extract<23:16>(v6688)
  t716 = extract<15:8>(v6688)
  t717 = extract<63:56>(v5608)
  t718 = extract<55:48>(v5608)
  t719 = extract<47:40>(v5608)
  t720 = extract<39:32>(v5608)
  t721 = extract<31:24>(v5608)
  t722 = extract<23:16>(v5608)
  t723 = extract<15:8>(v5608)
  t724 = extract<63:56>(v6749)
  t725 = extract<55:48>(v6749)
  t726 = extract<47:40>(v6749)
  t727 = extract<39:32>(v6749)
  t728 = extract<31:24>(v6749)
  t729 = extract<23:16>(v6749)
  t730 = extract<15:8>(v6749)
  t731 = extract<63:56>(v6764)
  t732 = extract<55:48>(v6764)
  t733 = extract<47:40>(v6764)
  t734 = extract<39:32>(v6764)
  t735 = extract<31:24>(v6764)
  t736 = extract<23:16>(v6764)
  t737 = extract<15:8>(v6764)
  t738 = extract<63:56>(v6790)
  t739 = extract<55:48>(v6790)
  t740 = extract<47:40>(v6790)
  t741 = extract<39:32>(v6790)
  t742 = extract<31:24>(v6790)
  t743 = extract<23:16>(v6790)
  t744 = extract<15:8>(v6790)
  t745 = (v6805 - v6807)
  t746 = extract<63:56>(v6886)
  t747 = extract<55:48>(v6886)
  t748 = extract<47:40>(v6886)
  t749 = extract<39:32>(v6886)
  t750 = extract<31:24>(v6886)
  t751 = extract<23:16>(v6886)
  t752 = extract<15:8>(v6886)
  t753 = extract<63:56>(v6762)
  t754 = extract<55:48>(v6762)
  t755 = extract<47:40>(v6762)
  t756 = extract<39:32>(v6762)
  t757 = extract<31:24>(v6762)
  t758 = extract<23:16>(v6762)
  t759 = extract<15:8>(v6762)
  t760 = extract<63:56>(v7021)
  t761 = extract<55:48>(v7021)
  t762 = extract<47:40>(v7021)
  t763 = extract<39:32>(v7021)
  t764 = extract<31:24>(v7021)
  t765 = extract<23:16>(v7021)
  t766 = extract<15:8>(v7021)
  t767 = extract<63:56>(v7094)
  t768 = extract<55:48>(v7094)
  t769 = extract<47:40>(v7094)
  t770 = extract<39:32>(v7094)
  t771 = extract<31:24>(v7094)
  t772 = extract<23:16>(v7094)
  t773 = extract<15:8>(v7094)
  t774 = extract<63:56>(v7142)
  t775 = extract<55:48>(v7142)
  t776 = extract<47:40>(v7142)
  t777 = extract<39:32>(v7142)
  t778 = extract<31:24>(v7142)
  t779 = extract<23:16>(v7142)
  t780 = extract<15:8>(v7142)
  t781 = extract<63:56>(v7163)
  t782 = extract<55:48>(v7163)
  t783 = extract<47:40>(v7163)
  t784 = extract<39:32>(v7163)
  t785 = extract<31:24>(v7163)
  t786 = extract<23:16>(v7163)
  t787 = extract<15:8>(v7163)
  t788 = extract<63:56>(v7117)
  t789 = extract<55:48>(v7117)
  t790 = extract<47:40>(v7117)
  t791 = extract<39:32>(v7117)
  t792 = extract<31:24>(v7117)
  t793 = extract<23:16>(v7117)
  t794 = extract<15:8>(v7117)
  t795 = zext<?>(v7142)
  t796 = zext<?>(v7163)
  t797 = concat(v7163, v7142)
  t798 = extract<63:56>(v7259)
  t799 = extract<55:48>(v7259)
  t800 = extract<47:40>(v7259)
  t801 = extract<39:32>(v7259)
  t802 = extract<31:24>(v7259)
  t803 = extract<23:16>(v7259)
  t804 = extract<15:8>(v7259)
  t805 = extract<63:56>(v6878)
  t806 = extract<55:48>(v6878)
  t807 = extract<47:40>(v6878)
  t808 = extract<39:32>(v6878)
  t809 = extract<31:24>(v6878)
  t810 = extract<23:16>(v6878)
  t811 = extract<15:8>(v6878)
  t812 = (v7297 - 0x10)
  t813 = (extract<31:0>(v7306) + zext<?>(v7315))
  t814 = extract<63:56>(v7466)
  t815 = extract<55:48>(v7466)
  t816 = extract<47:40>(v7466)
  t817 = extract<39:32>(v7466)
  t818 = extract<31:24>(v7466)
  t819 = extract<23:16>(v7466)
  t820 = extract<15:8>(v7466)
  t821 = extract<63:56>(v7655)
  t822 = extract<55:48>(v7655)
  t823 = extract<47:40>(v7655)
  t824 = extract<39:32>(v7655)
  t825 = extract<31:24>(v7655)
  t826 = extract<23:16>(v7655)
  t827 = extract<15:8>(v7655)
  t828 = (v7737 - v7744)
  t829 = (extract<31:0>(v7761) & extract<31:0>(v7684))
  t830 = extract<63:56>(v6805)
  t831 = extract<55:48>(v6805)
  t832 = extract<47:40>(v6805)
  t833 = extract<39:32>(v6805)
  t834 = extract<31:24>(v6805)
  t835 = extract<23:16>(v6805)
  t836 = extract<15:8>(v6805)
  t837 = (v6805 - v7775)
  t838 = extract<31:0>(v6805)
  t839 = (v7990 & extract<31:0>(v7803))
  t840 = extract<63:56>(v7994)
  t841 = extract<55:48>(v7994)
  t842 = extract<47:40>(v7994)
  t843 = extract<39:32>(v7994)
  t844 = extract<31:24>(v7993)
  t845 = extract<23:16>(v7993)
  t846 = extract<15:8>(v7993)
  t847 = extract<63:56>(v8024)
  t848 = extract<55:48>(v8024)
  t849 = extract<47:40>(v8024)
  t850 = extract<39:32>(v8024)
  t851 = extract<31:24>(v8024)
  t852 = extract<23:16>(v8024)
  t853 = extract<15:8>(v8024)
  t854 = extract<63:56>(v8043)
  t855 = extract<55:48>(v8043)
  t856 = extract<47:40>(v8043)
  t857 = extract<39:32>(v8043)
  t858 = extract<31:24>(v8043)
  t859 = extract<23:16>(v8043)
  t860 = extract<15:8>(v8043)
  t861 = (v8133 - v8140)
  t862 = ((((~(v7797) & ~(v7801)) == 1) ? 0x1 : 0x0) & ((v8071 == 1) ? 0x1 : 0x0))
  t863 = zext<?>(v8154)
  t864 = (extract<31:0>(v8152) & v8155)
  t865 = extract<63:56>(v8159)
  t866 = extract<55:48>(v8159)
  t867 = extract<47:40>(v8159)
  t868 = extract<39:32>(v8159)
  t869 = extract<31:24>(v8158)
  t870 = extract<23:16>(v8158)
  t871 = extract<15:8>(v8158)
  t872 = extract<63:56>(v8246)
  t873 = extract<55:48>(v8246)
  t874 = extract<47:40>(v8246)
  t875 = extract<39:32>(v8246)
  t876 = extract<31:24>(v8246)
  t877 = extract<23:16>(v8246)
  t878 = extract<15:8>(v8246)
  t879 = (extract<7:0>(v8411) & (((~(v6818) & ~(v6822)) == 1) ? 0x1 : 0x0))
  t880 = zext<?>(v8422)
  t881 = extract<63:56>(v8424)
  t882 = extract<55:48>(v8424)
  t883 = extract<47:40>(v8424)
  t884 = extract<39:32>(v8424)
  t885 = extract<31:24>(v8423)
  t886 = extract<23:16>(v8423)
  t887 = extract<15:8>(v8423)
  t888 = (v8441 - v8448)
  t889 = ((v8456 == 1) ? 0x1 : 0x0)
  t890 = (v8517 - v8524)
  t891 = (v8608 - v8615)
  t892 = ((((v8456 == 1) ? 0x1 : 0x0) & ((v8539 == 1) ? 0x1 : 0x0)) & (((~(v6818) & ~(v6822)) == 1) ? 0x1 : 0x0))
  t893 = zext<?>(v8766)
  t894 = (v8767 & extract<31:0>(v8638))
  t895 = extract<63:56>(v8782)
  t896 = extract<55:48>(v8782)
  t897 = extract<47:40>(v8782)
  t898 = extract<39:32>(v8782)
  t899 = extract<31:24>(v8782)
  t900 = extract<23:16>(v8782)
  t901 = extract<15:8>(v8782)
  t902 = extract<63:56>(v8841)
  t903 = extract<55:48>(v8841)
  t904 = extract<47:40>(v8841)
  t905 = extract<39:32>(v8841)
  t906 = extract<31:24>(v8841)
  t907 = extract<23:16>(v8841)
  t908 = extract<15:8>(v8841)
  t909 = extract<63:56>(v8897)
  t910 = extract<55:48>(v8897)
  t911 = extract<47:40>(v8897)
  t912 = extract<39:32>(v8897)
  t913 = extract<31:24>(v8897)
  t914 = extract<23:16>(v8897)
  t915 = extract<15:8>(v8897)
  t916 = extract<63:56>(v8951)
  t917 = extract<55:48>(v8951)
  t918 = extract<47:40>(v8951)
  t919 = extract<39:32>(v8951)
  t920 = extract<31:24>(v8951)
  t921 = extract<23:16>(v8951)
  t922 = extract<15:8>(v8951)
  t923 = extract<63:56>(v8825)
  t924 = extract<55:48>(v8825)
  t925 = extract<47:40>(v8825)
  t926 = extract<39:32>(v8825)
  t927 = extract<31:24>(v8825)
  t928 = extract<23:16>(v8825)
  t929 = extract<15:8>(v8825)
  t930 = extract<63:56>(v8995)
  t931 = extract<55:48>(v8995)
  t932 = extract<47:40>(v8995)
  t933 = extract<39:32>(v8995)
  t934 = extract<31:24>(v8995)
  t935 = extract<23:16>(v8995)
  t936 = extract<15:8>(v8995)
  t937 = (extract<31:0>(v9078) & extract<31:0>(v8918))
  t938 = ((((v8630 == 1) ? 0x1 : 0x0) & ((v8456 == 1) ? 0x1 : 0x0)) & (((~(v6818) & ~(v6822)) == 1) ? 0x1 : 0x0))
  t939 = zext<?>(v9095)
  t940 = (extract<31:0>(v8541) & v9096)
  t941 = (v9099 | v9087)
  t942 = extract<63:56>(v9127)
  t943 = extract<55:48>(v9127)
  t944 = extract<47:40>(v9127)
  t945 = extract<39:32>(v9127)
  t946 = extract<31:24>(v9127)
  t947 = extract<23:16>(v9127)
  t948 = extract<15:8>(v9127)
  t949 = extract<63:56>(v9135)
  t950 = extract<55:48>(v9135)
  t951 = extract<47:40>(v9135)
  t952 = extract<39:32>(v9135)
  t953 = extract<31:24>(v9135)
  t954 = extract<23:16>(v9135)
  t955 = extract<15:8>(v9135)
  t956 = extract<63:56>(v9212)
  t957 = extract<55:48>(v9212)
  t958 = extract<47:40>(v9212)
  t959 = extract<39:32>(v9212)
  t960 = extract<31:24>(v9212)
  t961 = extract<23:16>(v9212)
  t962 = extract<15:8>(v9212)
  t963 = extract<63:56>(v9255)
  t964 = extract<55:48>(v9255)
  t965 = extract<47:40>(v9255)
  t966 = extract<39:32>(v9255)
  t967 = extract<31:24>(v9255)
  t968 = extract<23:16>(v9255)
  t969 = extract<15:8>(v9255)
  t970 = concat(v9155, v9156, v9157, v9158, v9159, v9160, v9161, v9162, v9144, v9145, v9146, v9147, v9148, v9149, v9150, v9151)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180cf5435: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180e99e7d: mov rbp, rsp
    rbp = v2783;

    // 0x180e99e87: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180e99e8c: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x180e99e94: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v2744;

    // 0x180e99eb3: mov rsi, rdi
    rsi = v2822;

    // 0x180e99ed3: seta r8b
    r8 = t1;

    // 0x180e99ef9: setb bl
    rbx = t2;

    // 0x180e99eff: or bl, r8b
    rbx = t2;

    // 0x180e99f06: imul r9, r8
    r9 = v2842;

    // 0x180e99f37: mov r9, rdi
    r9 = v2822;

    // 0x180e99f4a: imul r10, r8
    r10 = v2965;

    // 0x180e99f75: imul r9, r8
    r9 = v3023;

    // 0x180e99f7c: mov r11, r10
    r11 = v3035;

    // 0x180e99f89: mov r10, rax
    r10 = v2805;

    // 0x180e99f8c: xor r10, r8
    r10 = t3;

    // 0x180e99f8f: imul r10, r8
    r10 = t4;

    // 0x180e99f93: mov rcx, r10
    rcx = v3056;

    // 0x180e99f96: shr rcx, 0x3c
    rcx = t5;

    // 0x180e99f9a: mov rdi, r10
    rdi = v3056;

    // 0x180e99f9d: shr rdi, 0x20
    rdi = t6;

    // 0x180e99fa1: shr rdi, cl
    rdi = t7;

    // 0x180e99fae: xor rdi, r10
    rdi = t8;

    // 0x180e99fb1: imul rdi, r8
    rdi = t9;

    // 0x180e99fbf: mov r9, rax
    r9 = v2805;

    // 0x180e99fc2: xor r9, r8
    r9 = t10;

    // 0x180e99fc5: imul r9, r8
    r9 = t11;

    // 0x180e99fc9: mov rcx, r9
    rcx = v3126;

    // 0x180e99fcc: shr rcx, 0x3c
    rcx = t12;

    // 0x180e99fd0: mov r10, r9
    r10 = v3126;

    // 0x180e99fd3: shr r10, 0x20
    r10 = t13;

    // 0x180e99fd7: shr r10, cl
    r10 = t14;

    // 0x180e99fda: xor r10, r9
    r10 = t15;

    // 0x180e99fdd: imul r10, r8
    r10 = t16;

    // 0x180e99fe1: xor r10, rdi
    r10 = t17;

    // 0x180e99fee: add r8, r10
    r8 = t18;

    // 0x180e99ffb: mov r11, rax
    r11 = v2805;

    // 0x180e99ffe: xor r11, r10
    r11 = t19;

    // 0x180e9a001: imul r11, r10
    r11 = t20;

    // 0x180e9a005: mov rcx, r11
    rcx = v3194;

    // 0x180e9a008: shr rcx, 0x3c
    rcx = t21;

    // 0x180e9a00c: mov r9, r11
    r9 = v3194;

    // 0x180e9a00f: shr r9, 0x20
    r9 = t22;

    // 0x180e9a013: shr r9, cl
    r9 = t23;

    // 0x180e9a016: xor r9, r11
    r9 = t24;

    // 0x180e9a019: imul r9, r10
    r9 = t25;

    // 0x180e9a01d: xor r9, rdi
    r9 = t26;

    // 0x180e9a02a: mov r11, rax
    r11 = v2805;

    // 0x180e9a02d: xor r11, r10
    r11 = t27;

    // 0x180e9a030: imul r11, r10
    r11 = t28;

    // 0x180e9a034: mov rcx, r11
    rcx = v3252;

    // 0x180e9a037: shr rcx, 0x3c
    rcx = t29;

    // 0x180e9a03b: mov rbx, r11
    rbx = v3252;

    // 0x180e9a03e: shr rbx, 0x20
    rbx = t30;

    // 0x180e9a042: shr rbx, cl
    rbx = t31;

    // 0x180e9a04f: xor rcx, r9
    rcx = t32;

    // 0x180e9a052: xor rbx, r11
    rbx = t33;

    // 0x180e9a055: imul rbx, r10
    rbx = t34;

    // 0x180e9a059: xor rbx, rdi
    rbx = t35;

    // 0x180e9a066: xor r9, rbx
    r9 = t36;

    // 0x180e9a06b: or r9, rcx
    r9 = t37;

    // 0x180e9a06e: sete bl
    rbx = t38;

    // 0x180e9a07b: xor rax, r9
    rax = t39;

    // 0x180e9a07e: imul rax, r9
    rax = t40;

    // 0x180e9a082: mov rcx, rax
    rcx = v3342;

    // 0x180e9a085: shr rcx, 0x3c
    rcx = t41;

    // 0x180e9a089: mov r10, rax
    r10 = v3342;

    // 0x180e9a08c: shr r10, 0x20
    r10 = t42;

    // 0x180e9a090: shr r10, cl
    r10 = t43;

    // 0x180e9a093: xor r10, rax
    r10 = t44;

    // 0x180e9a096: imul r10, r9
    r10 = t45;

    // 0x180e9a09a: xor r10, rdi
    r10 = t46;

    // 0x180e9a0aa: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x180e9a0b7: sete cl
    rcx = t47;

    // 0x180e9a0ba: and ecx, ebx
    rcx = t48;

    // 0x180e9a0bc: imul rcx, r8
    rcx = t49;

    // 0x180e9a0c0: mov r11, rcx
    r11 = v3413;

    // 0x180e9a0f1: mov r10, rax
    r10 = v3399;

    // 0x180e9a0f4: xor r10, r9
    r10 = t50;

    // 0x180e9a0f7: imul r10, r9
    r10 = t51;

    // 0x180e9a0fb: mov rcx, r10
    rcx = v3463;

    // 0x180e9a0fe: shr rcx, 0x3c
    rcx = t52;

    // 0x180e9a102: mov r8, r10
    r8 = v3463;

    // 0x180e9a105: shr r8, 0x20
    r8 = t53;

    // 0x180e9a109: shr r8, cl
    r8 = t54;

    // 0x180e9a10c: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x180e9a114: mov r13, qword ptr [r12 + 8]
    r13 = v2059;

    // 0x180e9a119: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x180e9a125: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x180e9a134: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x180e9a14e: xor r8, r10
    r8 = t55;

    // 0x180e9a151: imul r8, r9
    r8 = t56;

    // 0x180e9a15f: mov r9, rax
    r9 = v3399;

    // 0x180e9a162: xor r9, rsi
    r9 = t57;

    // 0x180e9a165: imul r9, rsi
    r9 = t58;

    // 0x180e9a169: mov rcx, r9
    rcx = v3581;

    // 0x180e9a16c: shr rcx, 0x3c
    rcx = t59;

    // 0x180e9a170: mov rdx, r9
    rdx = v3581;

    // 0x180e9a173: shr rdx, 0x20
    rdx = t60;

    // 0x180e9a177: shr rdx, cl
    rdx = t61;

    // 0x180e9a17a: xor rdx, r9
    rdx = t62;

    // 0x180e9a17d: imul rdx, rsi
    rdx = t63;

    // 0x180e9a181: xor r8, rdx
    r8 = t64;

    // 0x180e9a18e: xor r9, r8
    r9 = t65;

    // 0x180e9a19b: mov r8, rax
    r8 = v3399;

    // 0x180e9a19e: xor r8, rsi
    r8 = t66;

    // 0x180e9a1a1: imul r8, rsi
    r8 = t67;

    // 0x180e9a1a5: mov rcx, r8
    rcx = v3648;

    // 0x180e9a1a8: shr rcx, 0x3c
    rcx = t68;

    // 0x180e9a1ac: mov r10, r8
    r10 = v3648;

    // 0x180e9a1af: shr r10, 0x20
    r10 = t69;

    // 0x180e9a1b3: shr r10, cl
    r10 = t70;

    // 0x180e9a1b6: xor r10, r8
    r10 = t71;

    // 0x180e9a1b9: imul r10, rsi
    r10 = t72;

    // 0x180e9a1bd: xor r10, rdx
    r10 = t73;

    // 0x180e9a1ca: xor rcx, r10
    rcx = t74;

    // 0x180e9a1cd: mov r8, rcx
    r8 = v3697;

    // 0x180e9a1f6: sub rsi, r11
    rsi = t75;

    // 0x180e9a1f9: add rsi, 0x6224d
    rsi = t76;

    // 0x180e9a204: or r8, r9
    r8 = t77;

    // 0x180e9a20b: sete bl
    rbx = t78;

    // 0x180e9a218: mov r9, rax
    r9 = v3399;

    // 0x180e9a21b: xor r9, r8
    r9 = t79;

    // 0x180e9a21e: imul r9, r8
    r9 = t80;

    // 0x180e9a222: mov rcx, r9
    rcx = v3803;

    // 0x180e9a225: shr rcx, 0x3c
    rcx = t81;

    // 0x180e9a229: mov r10, r9
    r10 = v3803;

    // 0x180e9a22c: shr r10, 0x20
    r10 = t82;

    // 0x180e9a230: shr r10, cl
    r10 = t83;

    // 0x180e9a233: xor r10, r9
    r10 = t84;

    // 0x180e9a236: imul r10, r8
    r10 = t85;

    // 0x180e9a23d: xor r10, rdx
    r10 = t86;

    // 0x180e9a250: xor r8, r10
    r8 = t87;

    // 0x180e9a257: sete cl
    rcx = t88;

    // 0x180e9a25a: mov r15, rcx
    r15 = v3895;

    // 0x180e9a267: mov r9, rax
    r9 = v3399;

    // 0x180e9a26a: xor r9, r8
    r9 = t89;

    // 0x180e9a26d: imul r9, r8
    r9 = t90;

    // 0x180e9a271: mov rcx, r9
    rcx = v3910;

    // 0x180e9a274: shr rcx, 0x3c
    rcx = t91;

    // 0x180e9a278: mov r10, r9
    r10 = v3910;

    // 0x180e9a27b: shr r10, 0x20
    r10 = t92;

    // 0x180e9a27f: shr r10, cl
    r10 = t93;

    // 0x180e9a290: xor r10, r9
    r10 = t94;

    // 0x180e9a293: imul r10, r8
    r10 = t95;

    // 0x180e9a297: xor r10, rdx
    r10 = t96;

    // 0x180e9a29a: add rsi, r11
    rsi = v3417;

    // 0x180e9a29d: sub r10, rsi
    r10 = t97;

    // 0x180e9a2aa: add rbx, r10
    rbx = t98;

    // 0x180e9a2b1: add rbx, rsi
    rbx = v3977;

    // 0x180e9a2be: mov rdi, rax
    rdi = v3399;

    // 0x180e9a2c1: xor rdi, rsi
    rdi = t99;

    // 0x180e9a2c4: imul rdi, rsi
    rdi = t100;

    // 0x180e9a2c8: mov rcx, rdi
    rcx = v4026;

    // 0x180e9a2cb: shr rcx, 0x3c
    rcx = t101;

    // 0x180e9a2cf: mov rdx, rdi
    rdx = v4026;

    // 0x180e9a2d2: shr rdx, 0x20
    rdx = t102;

    // 0x180e9a2d6: shr rdx, cl
    rdx = t103;

    // 0x180e9a2d9: xor rdx, rdi
    rdx = t104;

    // 0x180e9a2e6: mov r10, rax
    r10 = v3399;

    // 0x180e9a2e9: xor r10, r8
    r10 = t105;

    // 0x180e9a2ec: imul r10, r8
    r10 = t106;

    // 0x180e9a2f0: mov rcx, r10
    rcx = v4073;

    // 0x180e9a2f3: shr rcx, 0x3c
    rcx = t107;

    // 0x180e9a2f7: mov rdi, r10
    rdi = v4073;

    // 0x180e9a2fa: shr rdi, 0x20
    rdi = t108;

    // 0x180e9a2fe: shr rdi, cl
    rdi = t109;

    // 0x180e9a301: imul rdx, rsi
    rdx = t110;

    // 0x180e9a305: xor rdi, r10
    rdi = t111;

    // 0x180e9a308: imul rdi, r8
    rdi = t112;

    // 0x180e9a30c: xor rdi, rdx
    rdi = t113;

    // 0x180e9a319: mov r8, rax
    r8 = v3399;

    // 0x180e9a31c: xor r8, rsi
    r8 = t114;

    // 0x180e9a31f: imul r8, rsi
    r8 = t115;

    // 0x180e9a323: mov rcx, r8
    rcx = v4135;

    // 0x180e9a326: shr rcx, 0x3c
    rcx = t116;

    // 0x180e9a32a: mov r10, r8
    r10 = v4135;

    // 0x180e9a32d: shr r10, 0x20
    r10 = t117;

    // 0x180e9a331: shr r10, cl
    r10 = t118;

    // 0x180e9a33e: xor rcx, rdi
    rcx = t119;

    // 0x180e9a341: mov rdi, rcx
    rdi = v4166;

    // 0x180e9a348: xor r10, r8
    r10 = t120;

    // 0x180e9a34b: imul r10, rsi
    r10 = t121;

    // 0x180e9a34f: xor r10, rdx
    r10 = t122;

    // 0x180e9a35c: xor rsi, r10
    rsi = t123;

    // 0x180e9a363: mov r9, r14
    r9 = v2809;

    // 0x180e9a36d: mov r10b, byte ptr [rbp - 0x10]
    r10 = t124;

    // 0x180e9a37e: sub r15, rbx
    r15 = t125;

    // 0x180e9a38c: mov rcx, rdi
    rcx = v4173;

    // 0x180e9a38f: or rcx, rsi
    rcx = t126;

    // 0x180e9a392: sete sil
    rsi = t127;

    // 0x180e9a3a0: mov r8, rax
    r8 = v3399;

    // 0x180e9a3a3: xor r8, rdi
    r8 = t128;

    // 0x180e9a3a6: imul r8, rdi
    r8 = t129;

    // 0x180e9a3aa: mov rcx, r8
    rcx = v4297;

    // 0x180e9a3ad: shr rcx, 0x3c
    rcx = t130;

    // 0x180e9a3b1: mov r11, r8
    r11 = v4297;

    // 0x180e9a3b4: shr r11, 0x20
    r11 = t131;

    // 0x180e9a3b8: shr r11, cl
    r11 = t132;

    // 0x180e9a3bb: xor r11, r8
    r11 = t133;

    // 0x180e9a3be: imul r11, rdi
    r11 = t134;

    // 0x180e9a3c2: and sil, r10b
    rsi = t135;

    // 0x180e9a3c5: xor r11, rdx
    r11 = t136;

    // 0x180e9a3d4: xor rdi, r11
    rdi = t137;

    // 0x180e9a3db: sete cl
    rcx = t138;

    // 0x180e9a3de: mov r8, rcx
    r8 = v4378;

    // 0x180e9a3eb: xor rax, rdi
    rax = t139;

    // 0x180e9a3ee: imul rax, rdi
    rax = t140;

    // 0x180e9a3f2: mov rcx, rax
    rcx = v4391;

    // 0x180e9a3f5: shr rcx, 0x3c
    rcx = t141;

    // 0x180e9a3f9: mov r10, rax
    r10 = v4391;

    // 0x180e9a3fc: shr r10, 0x20
    r10 = t142;

    // 0x180e9a400: shr r10, cl
    r10 = t143;

    // 0x180e9a40a: mov r11, r8
    r11 = v4422;

    // 0x180e9a411: xor r10, rax
    r10 = t144;

    // 0x180e9a414: imul r10, rdi
    r10 = t145;

    // 0x180e9a418: xor r10, rdx
    r10 = t146;

    // 0x180e9a41f: mov rdx, r10
    rdx = v4453;

    // 0x180e9a422: sub rdx, rbx
    rdx = t147;

    // 0x180e9a425: sub rdx, r15
    rdx = v4473;

    // 0x180e9a432: mov r8, r13
    r8 = v3505;

    // 0x180e9a435: xor r8, rsi
    r8 = t148;

    // 0x180e9a438: imul r8, rsi
    r8 = t149;

    // 0x180e9a43c: mov rcx, r8
    rcx = v4500;

    // 0x180e9a43f: shr rcx, 0x3c
    rcx = t150;

    // 0x180e9a443: mov rdi, r8
    rdi = v4500;

    // 0x180e9a446: shr rdi, 0x20
    rdi = t151;

    // 0x180e9a44a: shr rdi, cl
    rdi = t152;

    // 0x180e9a457: add r10, rdx
    r10 = t153;

    // 0x180e9a45a: xor rdi, r8
    rdi = t154;

    // 0x180e9a45d: imul rdi, rsi
    rdi = t155;

    // 0x180e9a46b: mov rsi, r13
    rsi = v3505;

    // 0x180e9a46e: mov r12, r13
    r12 = v3505;

    // 0x180e9a471: xor rsi, rdx
    rsi = t156;

    // 0x180e9a474: imul rsi, rdx
    rsi = t157;

    // 0x180e9a478: mov rcx, rsi
    rcx = v4563;

    // 0x180e9a47b: shr rcx, 0x3c
    rcx = t158;

    // 0x180e9a47f: mov r14, rsi
    r14 = v4563;

    // 0x180e9a482: shr r14, 0x20
    r14 = t159;

    // 0x180e9a486: shr r14, cl
    r14 = t160;

    // 0x180e9a489: xor r14, rsi
    r14 = t161;

    // 0x180e9a48c: imul r14, rdx
    r14 = t162;

    // 0x180e9a490: xor r14, rdi
    r14 = t163;

    // 0x180e9a49d: xor r8, r14
    r8 = t164;

    // 0x180e9a4aa: mov rsi, r13
    rsi = v3505;

    // 0x180e9a4ad: xor rsi, rdx
    rsi = t165;

    // 0x180e9a4b0: imul rsi, rdx
    rsi = t166;

    // 0x180e9a4b4: mov rcx, rsi
    rcx = v4630;

    // 0x180e9a4b7: shr rcx, 0x3c
    rcx = t167;

    // 0x180e9a4bb: mov r14, rsi
    r14 = v4630;

    // 0x180e9a4be: shr r14, 0x20
    r14 = t168;

    // 0x180e9a4c2: shr r14, cl
    r14 = t169;

    // 0x180e9a4c5: xor r14, rsi
    r14 = t170;

    // 0x180e9a4c8: imul r14, rdx
    r14 = t171;

    // 0x180e9a4cc: xor r14, rdi
    r14 = t172;

    // 0x180e9a4d9: xor rcx, r14
    rcx = t173;

    // 0x180e9a4ee: add rdx, rbx
    rdx = v4007;

    // 0x180e9a4fb: sub rsi, rdx
    rsi = t174;

    // 0x180e9a506: mov r11, rax
    r11 = v4721;

    // 0x180e9a50d: or rcx, r8
    rcx = t175;

    // 0x180e9a510: sete r8b
    r8 = t176;

    // 0x180e9a51e: mov rax, r13
    rax = v3505;

    // 0x180e9a521: xor rax, r14
    rax = t177;

    // 0x180e9a524: imul rax, r14
    rax = t178;

    // 0x180e9a528: mov rcx, rax
    rcx = v4760;

    // 0x180e9a52b: shr rcx, 0x3c
    rcx = t179;

    // 0x180e9a52f: mov r13, rax
    r13 = v4760;

    // 0x180e9a532: shr r13, 0x20
    r13 = t180;

    // 0x180e9a536: shr r13, cl
    r13 = t181;

    // 0x180e9a539: xor r13, rax
    r13 = t182;

    // 0x180e9a53c: imul r13, r14
    r13 = t183;

    // 0x180e9a540: and r8b, r9b
    r8 = t184;

    // 0x180e9a543: xor r13, rdi
    r13 = t185;

    // 0x180e9a55d: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2985;

    // 0x180e9a561: mov r13, qword ptr [rax + rcx]
    r13 = v2936;

    // 0x180e9a56a: sete cl
    rcx = t186;

    // 0x180e9a573: mov r14, rcx
    r14 = v4836;

    // 0x180e9a580: mov r8, r12
    r8 = v4554;

    // 0x180e9a583: xor r8, r9
    r8 = t187;

    // 0x180e9a586: imul r8, r9
    r8 = t188;

    // 0x180e9a58a: mov rcx, r8
    rcx = v4856;

    // 0x180e9a58d: shr rcx, 0x3c
    rcx = t189;

    // 0x180e9a591: mov rax, r8
    rax = v4856;

    // 0x180e9a594: shr rax, 0x20
    rax = t190;

    // 0x180e9a598: shr rax, cl
    rax = t191;

    // 0x180e9a59b: xor rax, r8
    rax = t192;

    // 0x180e9a59e: imul rax, r9
    rax = t193;

    // 0x180e9a5a2: xor rax, rdi
    rax = t194;

    // 0x180e9a5a5: mov rcx, rax
    rcx = v4896;

    // 0x180e9a5a8: sub rcx, rbx
    rcx = t195;

    // 0x180e9a5ab: sub rcx, r15
    rcx = v4905;

    // 0x180e9a5ae: sub rcx, r10
    rcx = v4913;

    // 0x180e9a5b1: sub rcx, rsi
    rcx = v4921;

    // 0x180e9a5be: add rdi, rcx
    rdi = t196;

    // 0x180e9a5c1: add rdx, qword ptr [rbp - 0x30]
    rdx = t197;

    // 0x180e9a5c5: add rdx, rsi
    rdx = v4947;

    // 0x180e9a5d2: add rcx, rdx
    rcx = t198;

    // 0x180e9a5d5: mov r8, r14
    r8 = v4843;

    // 0x180e9a5e0: add rcx, rdi
    rcx = v4965;

    // 0x180e9a5e3: mov r9, rcx
    r9 = v4990;

    // 0x180e9a5ea: mov rdi, qword ptr [rbp - 0x40]
    rdi = v4360;

    // 0x180e9a5ee: or rdi, qword ptr [rbp - 0x50]
    rdi = t199;

    // 0x180e9a5f2: sub r12, r13
    r12 = t200;

    // 0x180e9a5f5: or r8, r11
    r8 = v4727;

    // 0x180e9a5f8: mov cl, byte ptr [rbp - 1]
    rcx = t201;

    // 0x180e9a5fb: mov edx, ecx
    rdx = t202;

    // 0x180e9a601: or dl, sil
    rdx = t203;

    // 0x180e9a604: or rdi, qword ptr [rbp - 0x58]
    rdi = t204;

    // 0x180e9a608: setne bl
    rbx = t205;

    // 0x180e9a60b: or bl, sil
    rbx = t206;

    // 0x180e9a60e: and bl, dl
    rbx = t207;

    // 0x180e9a610: movzx esi, bl
    rsi = t208;

    // 0x180e9a613: or rsi, r8
    rsi = v5074;

    // 0x180e9a616: imul rsi, r12
    rsi = t209;

    // 0x180e9a61a: add rsi, r13
    rsi = t210;

    // 0x180e9a61d: mov r15, qword ptr [rbp - 0x90]
    r15 = v3520;

    // 0x180e9a624: sub r15, qword ptr [rbp - 0x28]
    r15 = t211;

    // 0x180e9a62c: or cl, r10b
    rcx = t212;

    // 0x180e9a62f: mov r12d, ecx
    r12 = t213;

    // 0x180e9a632: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3877;

    // 0x180e9a636: or rcx, qword ptr [rbp - 0x80]
    rcx = t214;

    // 0x180e9a644: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v3085;

    // 0x180e9a64b: mov rdx, qword ptr [rdx + rdi]
    rdx = v2936;

    // 0x180e9a64f: mov r13, qword ptr [rbp - 0x78]
    r13 = v2673;

    // 0x180e9a65b: setne bl
    rbx = t215;

    // 0x180e9a65e: mov r9, qword ptr [rbp - 0x88]
    r9 = v3941;

    // 0x180e9a665: or r9, qword ptr [rbp - 0xa0]
    r9 = v3721;

    // 0x180e9a688: mov r11, qword ptr [rbp - 0x68]
    r11 = v4258;

    // 0x180e9a68c: mov r14, qword ptr [rbp - 0x48]
    r14 = v4422;

    // 0x180e9a690: or r11, r14
    r11 = v5181;

    // 0x180e9a69d: add rsi, r9
    rsi = v5190;

    // 0x180e9a6a4: sub r9, rsi
    r9 = v5175;

    // 0x180e9a6b1: add rcx, r9
    rcx = v5212;

    // 0x180e9a6b4: or bl, r10b
    rbx = t216;

    // 0x180e9a6b7: and bl, r12b
    rbx = t217;

    // 0x180e9a6be: or r8, r11
    r8 = v5183;

    // 0x180e9a6c1: movzx r10d, bl
    r10 = t218;

    // 0x180e9a6c5: or r8, r10
    r8 = v5249;

    // 0x180e9a6c8: imul r8, r15
    r8 = t219;

    // 0x180e9a6cc: add r8, qword ptr [rbp - 0x28]
    r8 = t220;

    // 0x180e9a6e1: mov r12, qword ptr [rbp - 0x60]
    r12 = v2809;

    // 0x180e9a6fc: mov r15, qword ptr [rbp - 0x30]
    r15 = v3492;

    // 0x180e9a700: mov rdx, r15
    rdx = v5314;

    // 0x180e9a706: sub rdx, r10
    rdx = v5318;

    // 0x180e9a71b: add rdx, rax
    rdx = t221;

    // 0x180e9a71e: sub rdx, rbx
    rdx = v5348;

    // 0x180e9a72b: add rax, rdx
    rax = t222;

    // 0x180e9a733: add r10, r8
    r10 = v5285;

    // 0x180e9a736: add r10, rbx
    r10 = v5378;

    // 0x180e9a746: add rdx, rax
    rdx = v5396;

    // 0x180e9a750: mov r10, qword ptr [rbp - 0xa8]
    r10 = v3507;

    // 0x180e9a757: mov rbx, r15
    rbx = v5314;

    // 0x180e9a76d: mov r8, qword ptr [rbp - 0x98]
    r8 = v3417;

    // 0x180e9a774: sub rax, r8
    rax = t223;

    // 0x180e9a781: add rdx, rax
    rdx = t224;

    // 0x180e9a788: add r8, rbx
    r8 = t225;

    // 0x180e9a78b: add r8, rdx
    r8 = v5476;

    // 0x180e9a798: lea rdx, [rax + r8]
    rdx = t226;

    // 0x180e9a79c: add rdx, 0x28b34
    rdx = t227;

    // 0x180e9a7b4: add rdx, qword ptr [rbp - 0x10]
    rdx = t228;

    // 0x180e9a7bf: add rbx, rdx
    rbx = v5529;

    // 0x180e9a7c9: add rdi, r10
    rdi = v5423;

    // 0x180e9a7cc: add rdi, rsi
    rdi = v5556;

    // 0x180e9a7cf: add rdi, rcx
    rdi = v5564;

    // 0x180e9a7df: add rax, qword ptr [rbp - 0x20]
    rax = t229;

    // 0x180e9a7e3: mov r12, r13
    r12 = v5132;

    // 0x180e9a7ed: pop rbp
    rbp = v2057;

    // 0x180390588: mov rax, qword ptr [r12 + 0x198]
    rax = v5404;

    // 0x180390590: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v5496;

    // 0x18039059f: mov rsp, r12
    rsp = v5598;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t230;
    zmm0 = t231;
    zmm0 = t232;
    zmm0 = t233;
    zmm0 = t234;
    zmm0 = t235;
    zmm0 = t236;
    zmm0 = t237;
    zmm0 = t238;
    zmm0 = t239;
    zmm0 = t240;

    // 0x1803905d6: mov r12, rsp
    r12 = v5630;

    // 0x180f6b603: mov rax, qword ptr [r12]
    rax = v4998;

    // 0x180f6b611: add rcx, rax
    rcx = t241;

    // 0x180f6b622: add rdx, rax
    rdx = t242;

    // 0x180f6b62d: add rcx, qword ptr [r12 + 0x50]
    rcx = t243;

    // 0x180f6b63c: add rax, rcx
    rax = t244;

    // 0x180fd89df: mov rbp, rsp
    rbp = v6727;

    // 0x180fd89e9: mov rax, qword ptr [r12]
    rax = v6667;

    // 0x180fd89f1: mov r11, qword ptr [r12 + 8]
    r11 = v5087;

    // 0x180fd89f6: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180fd8a0e: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180fd8a22: mov rbx, qword ptr [r12 + 0x198]
    rbx = v6688;

    // 0x180fd8a3a: seta r14b
    r14 = t245;

    // 0x180fd8a45: mov rcx, rdx
    rcx = v6803;

    // 0x180fd8a48: mov r10, rdx
    r10 = v6803;

    // 0x180fd8a5f: xor rax, rbx
    rax = t246;

    // 0x180fd8a62: add rax, rcx
    rax = t247;

    // 0x180fd8a6f: add rdx, rax
    rdx = t248;

    // 0x180fd8a72: mov r15, qword ptr [r12 + 0x80]
    r15 = v2049;

    // 0x180fd8a7a: imul rdx, r14
    rdx = t249;

    // 0x180fd8a7e: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x180fd8a86: mov rdi, qword ptr [r12 + 0x120]
    rdi = v5262;

    // 0x180fd8ad0: xor rdx, rbx
    rdx = t250;

    // 0x180fd8ad3: add rdx, rcx
    rdx = t251;

    // 0x180fd8ae0: add rsi, rdx
    rsi = t252;

    // 0x180fd8ae3: imul rsi, r14
    rsi = t253;

    // 0x180fd8af5: xor rsi, rbx
    rsi = t254;

    // 0x180fd8b02: add rdx, rsi
    rdx = t255;

    // 0x180fd8b0f: xor rsi, rbx
    rsi = t256;

    // 0x180fd8b1c: add rdi, rsi
    rdi = t257;

    // 0x180fd8b1f: lea rsi, [rdx + rcx]
    rsi = t258;

    // 0x180fd8b23: imul rsi, r14
    rsi = t259;

    // 0x180fd8b35: xor rsi, rbx
    rsi = t260;

    // 0x180fd8b38: mov rdi, r8
    rdi = v6777;

    // 0x180fd8b3e: add rdi, rsi
    rdi = t261;

    // 0x180fd8b4b: add rsi, rdi
    rsi = t262;

    // 0x180fd8b58: xor rdi, rbx
    rdi = t263;

    // 0x180fd8b65: add r8, rdi
    r8 = t264;

    // 0x180fd8b6c: imul rsi, r14
    rsi = t265;

    // 0x180fd8b70: add rdx, r10
    rdx = t266;

    // 0x180fd8b73: lea rdi, [r8 + rcx]
    rdi = t267;

    // 0x180fd8b77: imul rdi, r14
    rdi = t268;

    // 0x180fd8b85: xor r8, rbx
    r8 = t269;

    // 0x180fd8b92: add r10, r8
    r10 = t270;

    // 0x180fd8ba2: adc r8, -1
    r8 = t271;

    // 0x180fd8bb1: movq xmm0, r10
    zmm0 = t272;

    // 0x180fd8bb6: movq xmm1, r8
    zmm1 = t273;

    // 0x180fd8bbb: punpcklqdq xmm0, xmm1
    zmm0 = t274;

    // 0x180fd8bcf: xor rdx, rbx
    rdx = t275;

    // 0x180fd8bd2: add rdx, rcx
    rdx = t276;

    // 0x180fd8bdf: add rcx, rdx
    rcx = t277;

    // 0x180fd8bec: xor rdx, rbx
    rdx = t278;

    // 0x180fd8bf9: add rsi, rdx
    rsi = t279;

    // 0x180fd8bfc: imul rcx, r14
    rcx = t280;

    // 0x180fd8c08: lea rcx, [r15 + 0x10]
    rcx = t281;

    // 0x180fd8c16: and rdx, rcx
    rdx = t282;

    // 0x180fd8c19: mov rcx, r15
    rcx = v6878;

    // 0x180fd8c1c: shr rcx, 0x23
    rcx = t283;

    // 0x180fd8c24: adc ecx, 0
    rcx = t284;

    // 0x180fd8c27: shl rcx, 0x23
    rcx = t285;

    // 0x180fd8c2b: sub rdx, r13
    rdx = t286;

    // 0x180fd8c2e: add rdx, rcx
    rdx = t287;

    // 0x180fd8c3b: mov rsi, r11
    rsi = v6762;

    // 0x180fd8c3e: xor rsi, rdi
    rsi = t288;

    // 0x180fd8c41: imul rsi, rdi
    rsi = t289;

    // 0x180fd8c45: mov rcx, rsi
    rcx = v7364;

    // 0x180fd8c48: shr rcx, 0x3c
    rcx = t290;

    // 0x180fd8c4c: mov r8, rsi
    r8 = v7364;

    // 0x180fd8c4f: shr r8, 0x20
    r8 = t291;

    // 0x180fd8c53: shr r8, cl
    r8 = t292;

    // 0x180fd8c56: xor r8, rsi
    r8 = t293;

    // 0x180fd8c63: mov r10, r11
    r10 = v6762;

    // 0x180fd8c66: xor r10, r9
    r10 = t294;

    // 0x180fd8c69: imul r10, r9
    r10 = t295;

    // 0x180fd8c6d: mov rcx, r10
    rcx = v7411;

    // 0x180fd8c70: shr rcx, 0x3c
    rcx = t296;

    // 0x180fd8c74: mov rsi, r10
    rsi = v7411;

    // 0x180fd8c77: shr rsi, 0x20
    rsi = t297;

    // 0x180fd8c7b: shr rsi, cl
    rsi = t298;

    // 0x180fd8c7e: imul r8, rdi
    r8 = t299;

    // 0x180fd8c82: xor rsi, r10
    rsi = t300;

    // 0x180fd8c85: imul rsi, r9
    rsi = t301;

    // 0x180fd8c89: xor r8, rsi
    r8 = t302;

    // 0x180fd8c96: mov r10, r11
    r10 = v6762;

    // 0x180fd8c99: mov r15, r11
    r15 = v6762;

    // 0x180fd8c9c: xor r10, r9
    r10 = t303;

    // 0x180fd8c9f: imul r10, r9
    r10 = t304;

    // 0x180fd8ca3: mov rcx, r10
    rcx = v7475;

    // 0x180fd8ca6: shr rcx, 0x3c
    rcx = t305;

    // 0x180fd8caa: mov r11, r10
    r11 = v7475;

    // 0x180fd8cad: shr r11, 0x20
    r11 = t306;

    // 0x180fd8cb1: shr r11, cl
    r11 = t307;

    // 0x180fd8cbe: add rdi, r8
    rdi = t308;

    // 0x180fd8cc1: xor r11, r10
    r11 = t309;

    // 0x180fd8cc4: imul r11, r9
    r11 = t310;

    // 0x180fd8cc8: xor r11, rsi
    r11 = t311;

    // 0x180fd8cd5: xor r8, r11
    r8 = t312;

    // 0x180fd8ce2: mov r10, r15
    r10 = v7466;

    // 0x180fd8ce9: xor r10, r9
    r10 = t313;

    // 0x180fd8cec: imul r10, r9
    r10 = t314;

    // 0x180fd8cf0: mov rcx, r10
    rcx = v7563;

    // 0x180fd8cf3: shr rcx, 0x3c
    rcx = t315;

    // 0x180fd8cf7: mov r11, r10
    r11 = v7563;

    // 0x180fd8cfa: shr r11, 0x20
    r11 = t316;

    // 0x180fd8cfe: shr r11, cl
    r11 = t317;

    // 0x180fd8d01: xor r11, r10
    r11 = t318;

    // 0x180fd8d04: imul r11, r9
    r11 = t319;

    // 0x180fd8d08: xor r11, rsi
    r11 = t320;

    // 0x180fd8d15: xor rcx, r11
    rcx = t321;

    // 0x180fd8d1c: imul rdx, r14
    rdx = t322;

    // 0x180fd8d2b: imul rdx, r14
    rdx = t323;

    // 0x180fd8d35: or rcx, r8
    rcx = t324;

    // 0x180fd8d38: sete dl
    rdx = t325;

    // 0x180fd8d45: mov r9, r15
    r9 = v7466;

    // 0x180fd8d48: xor r9, r8
    r9 = t326;

    // 0x180fd8d4b: imul r9, r8
    r9 = t327;

    // 0x180fd8d4f: mov rcx, r9
    rcx = v7697;

    // 0x180fd8d52: shr rcx, 0x3c
    rcx = t328;

    // 0x180fd8d56: mov r10, r9
    r10 = v7697;

    // 0x180fd8d59: shr r10, 0x20
    r10 = t329;

    // 0x180fd8d5d: shr r10, cl
    r10 = t330;

    // 0x180fd8d60: xor r10, r9
    r10 = t331;

    // 0x180fd8d63: imul r10, r8
    r10 = t332;

    // 0x180fd8d67: xor r10, rsi
    r10 = t333;

    // 0x180fd8d7a: sete r11b
    r11 = t334;

    // 0x180fd8d7e: and r11d, edx
    r11 = t335;

    // 0x180fd8d81: imul r11, rdi
    r11 = t336;

    // 0x180fd8d98: seta dl
    rdx = t337;

    // 0x180fd8da5: mov r8, rax
    r8 = v6884;

    // 0x180fd8da8: xor r8, rdi
    r8 = t338;

    // 0x180fd8dab: imul r8, rdi
    r8 = t339;

    // 0x180fd8daf: mov rcx, r8
    rcx = v7816;

    // 0x180fd8db2: shr rcx, 0x3c
    rcx = t340;

    // 0x180fd8db6: mov rsi, r8
    rsi = v7816;

    // 0x180fd8db9: shr rsi, 0x20
    rsi = t341;

    // 0x180fd8dbd: shr rsi, cl
    rsi = t342;

    // 0x180fd8dc0: xor rsi, r8
    rsi = t343;

    // 0x180fd8dc3: imul rsi, rdi
    rsi = t344;

    // 0x180fd8dd1: mov r9, rax
    r9 = v6884;

    // 0x180fd8dd4: xor r9, r8
    r9 = t345;

    // 0x180fd8dd7: imul r9, r8
    r9 = t346;

    // 0x180fd8ddb: mov rcx, r9
    rcx = v7867;

    // 0x180fd8dde: shr rcx, 0x3c
    rcx = t347;

    // 0x180fd8de2: mov rdi, r9
    rdi = v7867;

    // 0x180fd8de5: shr rdi, 0x20
    rdi = t348;

    // 0x180fd8de9: shr rdi, cl
    rdi = t349;

    // 0x180fd8dec: xor rdi, r9
    rdi = t350;

    // 0x180fd8def: imul rdi, r8
    rdi = t351;

    // 0x180fd8df3: xor rdi, rsi
    rdi = t352;

    // 0x180fd8e00: mov r9, rax
    r9 = v6884;

    // 0x180fd8e03: xor r9, r8
    r9 = t353;

    // 0x180fd8e06: imul r9, r8
    r9 = t354;

    // 0x180fd8e0a: mov rcx, r9
    rcx = v7925;

    // 0x180fd8e0d: shr rcx, 0x3c
    rcx = t355;

    // 0x180fd8e11: mov r10, r9
    r10 = v7925;

    // 0x180fd8e14: shr r10, 0x20
    r10 = t356;

    // 0x180fd8e18: shr r10, cl
    r10 = t357;

    // 0x180fd8e25: xor rcx, rdi
    rcx = t358;

    // 0x180fd8e28: xor r10, r9
    r10 = t359;

    // 0x180fd8e2b: imul r10, r8
    r10 = t360;

    // 0x180fd8e2f: xor r10, rsi
    r10 = t361;

    // 0x180fd8e3c: xor rdi, r10
    rdi = t362;

    // 0x180fd8e3f: mov r9d, ebx
    r9 = t363;

    // 0x180fd8e42: and r9d, edx
    r9 = t364;

    // 0x180fd8e53: sub r14, r11
    r14 = t365;

    // 0x180fd8e56: mov r8, qword ptr [rbp - 0x28]
    r8 = v6749;

    // 0x180fd8e5a: add r8, r11
    r8 = t366;

    // 0x180fd8e61: neg r11
    r11 = t367;

    // 0x180fd8e68: imul r14, r9
    r14 = t368;

    // 0x180fd8e6c: or rdi, rcx
    rdi = t369;

    // 0x180fd8e6f: sete bl
    rbx = t370;

    // 0x180fd8e7c: mov r8, rax
    r8 = v6884;

    // 0x180fd8e7f: xor r8, rdi
    r8 = t371;

    // 0x180fd8e82: imul r8, rdi
    r8 = t372;

    // 0x180fd8e86: mov rcx, r8
    rcx = v8086;

    // 0x180fd8e89: shr rcx, 0x3c
    rcx = t373;

    // 0x180fd8e8d: mov r9, r8
    r9 = v8086;

    // 0x180fd8e90: shr r9, 0x20
    r9 = t374;

    // 0x180fd8e94: shr r9, cl
    r9 = t375;

    // 0x180fd8e97: xor r9, r8
    r9 = t376;

    // 0x180fd8e9a: imul r9, rdi
    r9 = t377;

    // 0x180fd8e9e: and dl, bl
    rdx = t378;

    // 0x180fd8ea0: xor r9, rsi
    r9 = t379;

    // 0x180fd8eb5: sete dil
    rdi = t380;

    // 0x180fd8eb9: movzx ecx, dl
    rcx = t381;

    // 0x180fd8ebc: and edi, ecx
    rdi = t382;

    // 0x180fd8ecc: xor rax, rdx
    rax = t383;

    // 0x180fd8ecf: imul rax, rdx
    rax = t384;

    // 0x180fd8ed3: mov rcx, rax
    rcx = v8186;

    // 0x180fd8ed6: shr rcx, 0x3c
    rcx = t385;

    // 0x180fd8ede: mov r13, rax
    r13 = v8186;

    // 0x180fd8ee1: shr r13, 0x20
    r13 = t386;

    // 0x180fd8ee5: shr r13, cl
    r13 = t387;

    // 0x180fd8ee8: xor r13, rax
    r13 = t388;

    // 0x180fd8eeb: imul r13, rdx
    r13 = t389;

    // 0x180fd8eef: xor r13, rsi
    r13 = t390;

    // 0x180fd8ef2: mov rax, r11
    rax = v8043;

    // 0x180fd8ef5: sub rax, r14
    rax = t391;

    // 0x180fd8f06: add r10, r13
    r10 = t392;

    // 0x180fd8f09: add r10, rax
    r10 = t393;

    // 0x180fd8f0c: imul r10, rdi
    r10 = t394;

    // 0x180fd8f10: sub rax, r10
    rax = t395;

    // 0x180fd8f1d: add r15, rax
    r15 = t396;

    // 0x180fd8f2a: mov rdx, qword ptr [rbp - 0x60]
    rdx = v6878;

    // 0x180fd8f2e: mov rdi, rdx
    rdi = v8307;

    // 0x180fd8f31: xor rdi, rbx
    rdi = t397;

    // 0x180fd8f34: imul rdi, rbx
    rdi = t398;

    // 0x180fd8f38: mov rcx, rdi
    rcx = v8318;

    // 0x180fd8f3b: shr rcx, 0x3c
    rcx = t399;

    // 0x180fd8f3f: mov rsi, rdi
    rsi = v8318;

    // 0x180fd8f42: shr rsi, 0x20
    rsi = t400;

    // 0x180fd8f46: shr rsi, cl
    rsi = t401;

    // 0x180fd8f53: mov rax, rdx
    rax = v8307;

    // 0x180fd8f56: mov r11, rdx
    r11 = v8307;

    // 0x180fd8f59: xor rax, r8
    rax = t402;

    // 0x180fd8f5c: imul rax, r8
    rax = t403;

    // 0x180fd8f60: mov rcx, rax
    rcx = v8360;

    // 0x180fd8f63: shr rcx, 0x3c
    rcx = t404;

    // 0x180fd8f67: mov r9, rax
    r9 = v8360;

    // 0x180fd8f6a: shr r9, 0x20
    r9 = t405;

    // 0x180fd8f6e: shr r9, cl
    r9 = t406;

    // 0x180fd8f71: xor rsi, rdi
    rsi = t407;

    // 0x180fd8f74: imul rsi, rbx
    rsi = t408;

    // 0x180fd8f78: xor r9, rax
    r9 = t409;

    // 0x180fd8f7b: imul r9, r8
    r9 = t410;

    // 0x180fd8f7f: mov rax, qword ptr [rbp - 0x20]
    rax = v6805;

    // 0x180fd8f83: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6824;

    // 0x180fd8f87: and al, dl
    rax = t411;

    // 0x180fd8f89: movzx eax, al
    rax = t412;

    // 0x180fd8f90: imul r15, rax
    r15 = t413;

    // 0x180fd8f94: xor r9, rsi
    r9 = t414;

    // 0x180fd8fa4: sete bl
    rbx = t415;

    // 0x180fd8fb4: mov rdi, r11
    rdi = v8351;

    // 0x180fd8fb7: mov r9, r11
    r9 = v8351;

    // 0x180fd8fba: xor rdi, rax
    rdi = t416;

    // 0x180fd8fbd: imul rdi, rax
    rdi = t417;

    // 0x180fd8fc1: mov rcx, rdi
    rcx = v8477;

    // 0x180fd8fc4: shr rcx, 0x3c
    rcx = t418;

    // 0x180fd8fc8: mov r8, rdi
    r8 = v8477;

    // 0x180fd8fcb: shr r8, 0x20
    r8 = t419;

    // 0x180fd8fcf: shr r8, cl
    r8 = t420;

    // 0x180fd8fd2: xor r8, rdi
    r8 = t421;

    // 0x180fd8fd5: imul r8, rax
    r8 = t422;

    // 0x180fd8fd9: xor r8, rsi
    r8 = t423;

    // 0x180fd8fec: sete r12b
    r12 = t424;

    // 0x180fd8ffa: mov rdi, r11
    rdi = v8351;

    // 0x180fd8ffd: xor rdi, rax
    rdi = t425;

    // 0x180fd9000: imul rdi, rax
    rdi = t426;

    // 0x180fd9004: mov rcx, rdi
    rcx = v8554;

    // 0x180fd9007: shr rcx, 0x3c
    rcx = t427;

    // 0x180fd900b: mov r8, rdi
    r8 = v8554;

    // 0x180fd900e: shr r8, 0x20
    r8 = t428;

    // 0x180fd9012: shr r8, cl
    r8 = t429;

    // 0x180fd9015: xor r8, rdi
    r8 = t430;

    // 0x180fd9018: imul r8, rax
    r8 = t431;

    // 0x180fd901c: and bl, r12b
    rbx = t432;

    // 0x180fd901f: and bl, dl
    rbx = t433;

    // 0x180fd9021: xor r8, rsi
    r8 = t434;

    // 0x180fd903a: mov rcx, qword ptr [rbp - 0x58]
    rcx = v7655;

    // 0x180fd9042: sete dil
    rdi = t435;

    // 0x180fd9050: mov rdx, r9
    rdx = v8468;

    // 0x180fd9053: xor rdx, r11
    rdx = t436;

    // 0x180fd9056: imul rdx, r11
    rdx = t437;

    // 0x180fd905a: mov rcx, rdx
    rcx = v8651;

    // 0x180fd905d: shr rcx, 0x3c
    rcx = t438;

    // 0x180fd9061: mov rax, rdx
    rax = v8651;

    // 0x180fd9064: shr rax, 0x20
    rax = t439;

    // 0x180fd9068: shr rax, cl
    rax = t440;

    // 0x180fd906b: xor rax, rdx
    rax = t441;

    // 0x180fd906e: imul rax, r11
    rax = t442;

    // 0x180fd9072: xor rax, rsi
    rax = t443;

    // 0x180fd9075: add rax, qword ptr [rbp - 0x30]
    rax = t444;

    // 0x180fd9079: sub rax, r10
    rax = t445;

    // 0x180fd907c: sub rax, r15
    rax = t446;

    // 0x180fd9089: add rdx, rax
    rdx = t447;

    // 0x180fd908c: add r14, qword ptr [rbp - 0x18]
    r14 = t448;

    // 0x180fd9090: add r14, r10
    r14 = t449;

    // 0x180fd9093: add r14, r15
    r14 = t450;

    // 0x180fd90a0: add rcx, r14
    rcx = t451;

    // 0x180fd90a3: movzx eax, bl
    rax = t452;

    // 0x180fd90a6: and eax, edi
    rax = t453;

    // 0x180fd90a8: imul rdx, rax
    rdx = t454;

    // 0x180fd90ac: add rcx, rdx
    rcx = t455;

    // 0x180fd90af: mov rsi, r9
    rsi = v8468;

    // 0x180fd90b2: mov r9, qword ptr [rbp - 0x78]
    r9 = v7634;

    // 0x180fd90b6: sub r9, rsi
    r9 = t456;

    // 0x180fd90b9: mov rdx, rax
    rdx = v8771;

    // 0x180fd90bc: mov r11, qword ptr [rbp - 0x38]
    r11 = v8424;

    // 0x180fd90c0: or rdx, r11
    rdx = t457;

    // 0x180fd90c3: imul r9, rdx
    r9 = t458;

    // 0x180fd90c7: add r9, rsi
    r9 = t459;

    // 0x180fd90ca: mov rbx, r9
    rbx = v8817;

    // 0x180fd90cd: mov r9, qword ptr [rbp - 0x70]
    r9 = v7466;

    // 0x180fd90d1: sub rsi, r9
    rsi = t460;

    // 0x180fd90d4: imul rsi, rdx
    rsi = t461;

    // 0x180fd90d8: add rsi, r9
    rsi = t462;

    // 0x180fd90db: mov r15, qword ptr [rbp - 0x40]
    r15 = v6644;

    // 0x180fd90e6: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v6764;

    // 0x180fd90ed: mov r9, qword ptr [rbp - 0x80]
    r9 = v7094;

    // 0x180fd90f1: sub r9, rsi
    r9 = t463;

    // 0x180fd90f4: add r9, qword ptr [rbp - 0x88]
    r9 = t464;

    // 0x180fd90fb: imul r9, rdx
    r9 = t465;

    // 0x180fd90ff: add r9, rsi
    r9 = t466;

    // 0x180fd9110: mov r14, qword ptr [rbp - 0x20]
    r14 = v6805;

    // 0x180fd9114: xor rsi, r14
    rsi = t467;

    // 0x180fd9117: mov r10, qword ptr [rbp - 0xc8]
    r10 = v6790;

    // 0x180fd911e: sub rsi, r10
    rsi = t468;

    // 0x180fd912b: add r9, rsi
    r9 = t469;

    // 0x180fd912e: imul r9, rdx
    r9 = t470;

    // 0x180fd9132: add r9, r10
    r9 = t471;

    // 0x180fd9140: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v6886;

    // 0x180fd9147: sub r10, rsi
    r10 = t472;

    // 0x180fd914a: imul r10, rdx
    r10 = t473;

    // 0x180fd914e: add r10, rsi
    r10 = t474;

    // 0x180fd9158: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v6899;

    // 0x180fd915f: sub r8, rsi
    r8 = v8636;

    // 0x180fd9166: add r8, rsi
    r8 = v9014;

    // 0x180fd9170: mov r9, qword ptr [rbp - 0xb0]
    r9 = v6925;

    // 0x180fd9177: mov r10, qword ptr [rbp - 0x90]
    r10 = v7142;

    // 0x180fd917e: sub r10, r9
    r10 = v9049;

    // 0x180fd9181: mov r8, qword ptr [rbp - 0xb8]
    r8 = v6912;

    // 0x180fd9188: mov rbx, qword ptr [rbp - 0x98]
    rbx = v7163;

    // 0x180fd918f: sbb rbx, r8
    rbx = t475;

    // 0x180fd9192: and dil, byte ptr [rbp - 1]
    rdi = t476;

    // 0x180fd9196: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6824;

    // 0x180fd919a: and dil, dl
    rdi = t477;

    // 0x180fd919d: and edx, r14d
    rdx = t478;

    // 0x180fd91a0: movzx esi, dil
    rsi = t479;

    // 0x180fd91a4: and r12d, esi
    r12 = t480;

    // 0x180fd91a7: or r12d, edx
    r12 = t481;

    // 0x180fd91aa: mov rsi, rbx
    rsi = v9063;

    // 0x180fd91ad: imul rsi, r12
    rsi = t482;

    // 0x180fd91b1: mov rdx, r10
    rdx = v9051;

    // 0x180fd91b4: imul rdx, r12
    rdx = t483;

    // 0x180fd91b8: add rdx, r9
    rdx = v9123;

    // 0x180fd91bb: adc rsi, r8
    rsi = t484;

    // 0x180fd91cc: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6749;

    // 0x180fd91d0: mov rsi, qword ptr [rbp - 0x48]
    rsi = v8043;

    // 0x180fd91d4: sub rsi, rdi
    rsi = t485;

    // 0x180fd91e1: add rdx, rsi
    rdx = t486;

    // 0x180fd91ee: add rsi, qword ptr [rbp - 0x18]
    rsi = t487;

    // 0x180fd91f2: mov r8, qword ptr [rbp - 0x68]
    r8 = v7994;

    // 0x180fd91f6: mov r9, qword ptr [rbp - 0x50]
    r9 = v8159;

    // 0x180fd91fa: or r8, r9
    r8 = t488;

    // 0x180fd91fd: imul rdx, r8
    rdx = t489;

    // 0x180fd9201: add rsi, rdx
    rsi = t490;

    // 0x180fd9215: add rdx, r13
    rdx = t491;

    // 0x180fd9218: imul rdx, r9
    rdx = t492;

    // 0x180fd9226: add rsi, rdi
    rsi = t493;

    // 0x180fd9229: add rsi, rdx
    rsi = t494;

    // 0x180fd923d: imul rdx, r8
    rdx = t495;

    // 0x180fd9252: imul rdi, r8
    rdi = t496;

    // 0x180fd9260: add rsi, rdi
    rsi = t497;

    // 0x180fd9263: imul rsi, r11
    rsi = t498;

    // 0x180fd9267: sub rdi, rsi
    rdi = t499;

    // 0x180fd926a: mov r8, rdi
    r8 = v9308;

    // 0x180fd9277: add rdi, r8
    rdi = t500;

    // 0x180fd927a: imul rdi, rax
    rdi = t501;

    // 0x180fd927e: add rdx, qword ptr [rbp - 0xd0]
    rdx = t502;

    // 0x180fd9285: add rdx, rsi
    rdx = t503;

    // 0x180fd9288: add rdx, rdi
    rdx = t504;

    // 0x180fd9295: add rax, rdx
    rax = t505;

    // 0x180fd9298: add rax, rcx
    rax = t506;

    // 0x180fd929b: mov r12, r15
    r12 = v8849;

    // 0x180fd92a5: pop rbp
    rbp = v5608;

    // 0x1803a555b: mov rsp, r12
    rsp = v9374;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v8841;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8897;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8951;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8825;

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
    r9 = v2051;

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
    rsi = v8995;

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
    rax = v9028;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = t507;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803a556b: call qword ptr [rax + 0x50]
    rsp = 0x7fff001fef80;

    // 0x1803ca51f: call 0x180390136
    *(uint64_t*)0x7fff001fee38 = 0x1803ca524;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t508;
    *(uint8_t*)0x7fff001fee4e = t509;
    *(uint8_t*)0x7fff001fee4d = t510;
    *(uint8_t*)0x7fff001fee4c = t511;
    *(uint8_t*)0x7fff001fee4b = t512;
    *(uint8_t*)0x7fff001fee4a = t513;
    *(uint8_t*)0x7fff001fee49 = t514;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t515;
    *(uint8_t*)0x7fff001fee7e = t516;
    *(uint8_t*)0x7fff001fee7d = t517;
    *(uint8_t*)0x7fff001fee7c = t518;
    *(uint8_t*)0x7fff001fee7b = t519;
    *(uint8_t*)0x7fff001fee7a = t520;
    *(uint8_t*)0x7fff001fee79 = t521;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t522;
    *(uint8_t*)0x7fff001fee26 = t523;
    *(uint8_t*)0x7fff001fee25 = t524;
    *(uint8_t*)0x7fff001fee24 = t525;
    *(uint8_t*)0x7fff001fee23 = t526;
    *(uint8_t*)0x7fff001fee22 = t527;
    *(uint8_t*)0x7fff001fee21 = t528;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t529;
    *(uint8_t*)0x7fff001feebe = t530;
    *(uint8_t*)0x7fff001feebd = t531;
    *(uint8_t*)0x7fff001feebc = t532;
    *(uint8_t*)0x7fff001feebb = t533;
    *(uint8_t*)0x7fff001feeba = t534;
    *(uint8_t*)0x7fff001feeb9 = t535;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t536;
    *(uint8_t*)0x7fff001feec6 = t537;
    *(uint8_t*)0x7fff001feec5 = t538;
    *(uint8_t*)0x7fff001feec4 = t539;
    *(uint8_t*)0x7fff001feec3 = t540;
    *(uint8_t*)0x7fff001feec2 = t541;
    *(uint8_t*)0x7fff001feec1 = t542;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t543;
    *(uint8_t*)0x7fff001feee6 = t544;
    *(uint8_t*)0x7fff001feee5 = t545;
    *(uint8_t*)0x7fff001feee4 = t546;
    *(uint8_t*)0x7fff001feee3 = t547;
    *(uint8_t*)0x7fff001feee2 = t548;
    *(uint8_t*)0x7fff001feee1 = t549;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t550;
    *(uint8_t*)0x7fff001feefe = t551;
    *(uint8_t*)0x7fff001feefd = t552;
    *(uint8_t*)0x7fff001feefc = t553;
    *(uint8_t*)0x7fff001feefb = t554;
    *(uint8_t*)0x7fff001feefa = t555;
    *(uint8_t*)0x7fff001feef9 = t556;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t557;
    *(uint8_t*)0x7fff001fef0e = t558;
    *(uint8_t*)0x7fff001fef0d = t559;
    *(uint8_t*)0x7fff001fef0c = t560;
    *(uint8_t*)0x7fff001fef0b = t561;
    *(uint8_t*)0x7fff001fef0a = t562;
    *(uint8_t*)0x7fff001fef09 = t563;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t564;
    *(uint8_t*)0x7fff001fef36 = t565;
    *(uint8_t*)0x7fff001fef35 = t566;
    *(uint8_t*)0x7fff001fef34 = t567;
    *(uint8_t*)0x7fff001fef33 = t568;
    *(uint8_t*)0x7fff001fef32 = t569;
    *(uint8_t*)0x7fff001fef31 = t570;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t571;
    *(uint8_t*)0x7fff001fef66 = t572;
    *(uint8_t*)0x7fff001fef65 = t573;
    *(uint8_t*)0x7fff001fef64 = t574;
    *(uint8_t*)0x7fff001fef63 = t575;
    *(uint8_t*)0x7fff001fef62 = t576;
    *(uint8_t*)0x7fff001fef61 = t577;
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
    *(uint8_t*)0x7fff001fef7f = t578;
    *(uint8_t*)0x7fff001fef7e = t579;
    *(uint8_t*)0x7fff001fef7d = t580;
    *(uint8_t*)0x7fff001fef7c = t581;
    *(uint8_t*)0x7fff001fef7b = t582;
    *(uint8_t*)0x7fff001fef7a = t583;
    *(uint8_t*)0x7fff001fef79 = t584;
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
    *(uint8_t*)0x7fff001fefbf = t585;
    *(uint8_t*)0x7fff001fefbe = t586;
    *(uint8_t*)0x7fff001fefbd = t587;
    *(uint8_t*)0x7fff001fefbc = t588;
    *(uint8_t*)0x7fff001fefbb = t589;
    *(uint8_t*)0x7fff001fefba = t590;
    *(uint8_t*)0x7fff001fefb9 = t591;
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

    // 0x1803ca52e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180cf5446: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180cf5454: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x180cf5469: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x180e99e7c: push rbp
    *(uint8_t*)0x7fff001fee37 = t585;
    *(uint8_t*)0x7fff001fee36 = t586;
    *(uint8_t*)0x7fff001fee35 = t587;
    *(uint8_t*)0x7fff001fee34 = t588;
    *(uint8_t*)0x7fff001fee33 = t589;
    *(uint8_t*)0x7fff001fee32 = t590;
    *(uint8_t*)0x7fff001fee31 = t591;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180e99ed0: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x5eabe0cd27b43d82;

    // 0x180e99ee5: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x8a453c3bdf4deeb8;

    // 0x180e99ef6: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x8a453c3bdf4deeb7;

    // 0x180e99f54: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v2985;

    // 0x180e99fa7: mov qword ptr [rbp - 0xb0], r11
    *(uint64_t*)0x7fff001fed80 = v3085;

    // 0x180e9a0a7: cmp r10, rax
    *(bytes<0>*)<sym> = t592;

    // 0x180e9a0ba: and ecx, ebx
    *(bytes<0>*)<sym> = t593;

    // 0x180e9a0cd: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xa539cc39e0c2f297;

    // 0x180e9a0e0: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xa539cc39e0c2f298;

    // 0x180e9a110: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3492;

    // 0x180e9a11e: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v3507;

    // 0x180e9a12d: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t594;
    *(uint8_t*)0x7fff001feda6 = t595;
    *(uint8_t*)0x7fff001feda5 = t596;
    *(uint8_t*)0x7fff001feda4 = t597;
    *(uint8_t*)0x7fff001feda3 = t598;
    *(uint8_t*)0x7fff001feda2 = t599;
    *(uint8_t*)0x7fff001feda1 = t600;
    *(uint64_t*)0x7fff001feda0 = v3520;

    // 0x180e9a13c: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3533;

    // 0x180e9a14a: mov qword ptr [rcx + rdx], rsi
    *(uint64_t*)0x7fff001fed78 = v2936;

    // 0x180e9a1de: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v3721;

    // 0x180e9a1ef: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = t601;
    *(uint8_t*)0x7fff001fed9e = t602;
    *(uint8_t*)0x7fff001fed9d = t603;
    *(uint8_t*)0x7fff001fed9c = t604;
    *(uint8_t*)0x7fff001fed9b = t605;
    *(uint8_t*)0x7fff001fed9a = t606;
    *(uint8_t*)0x7fff001fed99 = t607;
    *(uint64_t*)0x7fff001fed98 = v3417;

    // 0x180e9a207: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = t608;
    *(uint8_t*)0x7fff001fedb6 = t609;
    *(uint8_t*)0x7fff001fedb5 = t610;
    *(uint8_t*)0x7fff001fedb4 = t611;
    *(uint8_t*)0x7fff001fedb3 = t612;
    *(uint8_t*)0x7fff001fedb2 = t613;
    *(uint8_t*)0x7fff001fedb1 = t614;
    *(uint64_t*)0x7fff001fedb0 = v3772;

    // 0x180e9a24a: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x180e9a253: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t615;
    *(uint8_t*)0x7fff001fedc6 = t616;
    *(uint8_t*)0x7fff001fedc5 = t617;
    *(uint8_t*)0x7fff001fedc4 = t618;
    *(uint8_t*)0x7fff001fedc3 = t619;
    *(uint8_t*)0x7fff001fedc2 = t620;
    *(uint8_t*)0x7fff001fedc1 = t621;
    *(uint64_t*)0x7fff001fedc0 = v3877;

    // 0x180e9a289: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3941;

    // 0x180e9a344: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t622;
    *(uint8_t*)0x7fff001fede6 = t623;
    *(uint8_t*)0x7fff001fede5 = t624;
    *(uint8_t*)0x7fff001fede4 = t625;
    *(uint8_t*)0x7fff001fede3 = t626;
    *(uint8_t*)0x7fff001fede2 = t627;
    *(uint8_t*)0x7fff001fede1 = t628;
    *(uint64_t*)0x7fff001fede0 = v4166;

    // 0x180e9a35f: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t629;
    *(uint8_t*)0x7fff001fedde = t630;
    *(uint8_t*)0x7fff001feddd = t631;
    *(uint8_t*)0x7fff001feddc = t632;
    *(uint8_t*)0x7fff001feddb = t633;
    *(uint8_t*)0x7fff001fedda = t634;
    *(uint8_t*)0x7fff001fedd9 = t635;
    *(uint64_t*)0x7fff001fedd8 = v4206;

    // 0x180e9a366: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v2809;

    // 0x180e9a384: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v4258;

    // 0x180e9a3d7: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t636;
    *(uint8_t*)0x7fff001fedf6 = t637;
    *(uint8_t*)0x7fff001fedf5 = t638;
    *(uint8_t*)0x7fff001fedf4 = t639;
    *(uint8_t*)0x7fff001fedf3 = t640;
    *(uint8_t*)0x7fff001fedf2 = t641;
    *(uint8_t*)0x7fff001fedf1 = t642;
    *(uint64_t*)0x7fff001fedf0 = v4360;

    // 0x180e9a40d: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v4422;

    // 0x180e9a41b: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = t643;
    *(uint8_t*)0x7fff001fee26 = t644;
    *(uint8_t*)0x7fff001fee25 = t645;
    *(uint8_t*)0x7fff001fee24 = t646;
    *(uint8_t*)0x7fff001fee23 = t647;
    *(uint8_t*)0x7fff001fee22 = t648;
    *(uint8_t*)0x7fff001fee21 = t649;
    *(uint64_t*)0x7fff001fee20 = v4453;

    // 0x180e9a509: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4721;

    // 0x180e9a550: cmp r13, rax
    *(bytes<0>*)<sym> = t650;

    // 0x180e9a5d8: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v4843;

    // 0x180e9a5e6: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t651;
    *(uint8_t*)0x7fff001fee16 = t652;
    *(uint8_t*)0x7fff001fee15 = t653;
    *(uint8_t*)0x7fff001fee14 = t654;
    *(uint8_t*)0x7fff001fee13 = t655;
    *(uint8_t*)0x7fff001fee12 = t656;
    *(uint8_t*)0x7fff001fee11 = t657;
    *(uint64_t*)0x7fff001fee10 = v4990;

    // 0x180e9a5fb: mov edx, ecx
    *(bytes<0>*)<sym> = t658;

    // 0x180e9a610: movzx esi, bl
    *(bytes<0>*)<sym> = t659;
    *(bytes<0>*)<sym> = t660;

    // 0x180e9a62f: mov r12d, ecx
    *(bytes<0>*)<sym> = t661;

    // 0x180e9a653: mov qword ptr [r13], r9
    *(uint8_t*)0x7fff001fee47 = t662;
    *(uint8_t*)0x7fff001fee46 = t663;
    *(uint8_t*)0x7fff001fee45 = t664;
    *(uint8_t*)0x7fff001fee44 = t665;
    *(uint8_t*)0x7fff001fee43 = t666;
    *(uint8_t*)0x7fff001fee42 = t667;
    *(uint8_t*)0x7fff001fee41 = t668;
    *(uint64_t*)0x7fff001fee40 = v4998;

    // 0x180e9a657: mov qword ptr [r13 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t669;
    *(uint8_t*)0x7fff001fee4e = t670;
    *(uint8_t*)0x7fff001fee4d = t671;
    *(uint8_t*)0x7fff001fee4c = t672;
    *(uint8_t*)0x7fff001fee4b = t673;
    *(uint8_t*)0x7fff001fee4a = t674;
    *(uint8_t*)0x7fff001fee49 = t675;
    *(uint64_t*)0x7fff001fee48 = v5087;

    // 0x180e9a6c1: movzx r10d, bl
    *(bytes<0>*)<sym> = t676;
    *(bytes<0>*)<sym> = t677;

    // 0x180e9a6d0: mov qword ptr [r13 + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t678;
    *(uint8_t*)0x7fff001fef66 = t679;
    *(uint8_t*)0x7fff001fef65 = t680;
    *(uint8_t*)0x7fff001fef64 = t681;
    *(uint8_t*)0x7fff001fef63 = t682;
    *(uint8_t*)0x7fff001fef62 = t683;
    *(uint8_t*)0x7fff001fef61 = t684;
    *(uint64_t*)0x7fff001fef60 = v5262;

    // 0x180e9a749: mov qword ptr [r13 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xff;
    *(uint8_t*)0x7fff001fefde = 0xff;
    *(uint8_t*)0x7fff001fefdd = 0xff;
    *(uint8_t*)0x7fff001fefdc = 0xff;
    *(uint8_t*)0x7fff001fefdb = 0xff;
    *(uint8_t*)0x7fff001fefda = 0xff;
    *(uint8_t*)0x7fff001fefd9 = 0xff;
    *(uint64_t*)0x7fff001fefd8 = v5404;

    // 0x180e9a7a3: mov qword ptr [r13 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t685;
    *(uint8_t*)0x7fff001fefe6 = t686;
    *(uint8_t*)0x7fff001fefe5 = t687;
    *(uint8_t*)0x7fff001fefe4 = t688;
    *(uint8_t*)0x7fff001fefe3 = t689;
    *(uint8_t*)0x7fff001fefe2 = t690;
    *(uint8_t*)0x7fff001fefe1 = t691;
    *(uint64_t*)0x7fff001fefe0 = v5496;

    // 0x180e9a7c2: mov qword ptr [r13 + 0x1a8], rbx
    *(uint64_t*)0x7fff001fefe8 = v5537;

    // 0x1803905a6: test rax, rax
    *(bytes<0>*)<sym> = v5612;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t692;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedd7 = v5146;
    *(uint8_t*)0x7fff001fedd6 = v5147;
    *(uint8_t*)0x7fff001fedd5 = v5148;
    *(uint8_t*)0x7fff001fedd4 = v5149;
    *(uint8_t*)0x7fff001fedd3 = v5150;
    *(uint8_t*)0x7fff001fedd2 = v5151;
    *(uint8_t*)0x7fff001fedd1 = v5152;
    *(uint8_t*)0x7fff001fedcf = v5135;
    *(uint8_t*)0x7fff001fedce = v5136;
    *(uint8_t*)0x7fff001fedcd = v5137;
    *(uint8_t*)0x7fff001fedcc = v5138;
    *(uint8_t*)0x7fff001fedcb = v5139;
    *(uint8_t*)0x7fff001fedca = v5140;
    *(uint8_t*)0x7fff001fedc9 = v5141;
    *(uint128_t*)0x7fff001fedc8 = v5645;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe70;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint128_t*)0x7fff001fedd8 = 0x2;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint128_t*)0x7fff001fede8 = 0x0;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t693;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee07 = v2165;
    *(uint8_t*)0x7fff001fee06 = v2166;
    *(uint8_t*)0x7fff001fee05 = v2167;
    *(uint8_t*)0x7fff001fee04 = v2168;
    *(uint8_t*)0x7fff001fee03 = v2169;
    *(uint8_t*)0x7fff001fee02 = v2170;
    *(uint8_t*)0x7fff001fee01 = v2171;
    *(uint8_t*)0x7fff001fedff = v2146;
    *(uint8_t*)0x7fff001fedfe = v2147;
    *(uint8_t*)0x7fff001fedfd = v2148;
    *(uint8_t*)0x7fff001fedfc = v2149;
    *(uint8_t*)0x7fff001fedfb = v2150;
    *(uint8_t*)0x7fff001fedfa = v2151;
    *(uint8_t*)0x7fff001fedf9 = v2152;
    *(uint128_t*)0x7fff001fedf8 = v5760;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint128_t*)0x7fff001fee08 = 0x0;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x1;
    *(uint8_t*)0x7fff001fee1b = 0x7f;
    *(uint8_t*)0x7fff001fee1a = 0xff;
    *(uint8_t*)0x7fff001fee19 = 0xb6;
    *(uint128_t*)0x7fff001fee18 = 0x17fffb669;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint128_t*)0x7fff001fee28 = 0x0;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t694;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee47 = v2294;
    *(uint8_t*)0x7fff001fee46 = v2295;
    *(uint8_t*)0x7fff001fee45 = v2296;
    *(uint8_t*)0x7fff001fee44 = v2297;
    *(uint8_t*)0x7fff001fee43 = v2298;
    *(uint8_t*)0x7fff001fee42 = v2299;
    *(uint8_t*)0x7fff001fee41 = v2300;
    *(uint8_t*)0x7fff001fee3f = v2275;
    *(uint8_t*)0x7fff001fee3e = v2276;
    *(uint8_t*)0x7fff001fee3d = v2277;
    *(uint8_t*)0x7fff001fee3c = v2278;
    *(uint8_t*)0x7fff001fee3b = v2279;
    *(uint8_t*)0x7fff001fee3a = v2280;
    *(uint8_t*)0x7fff001fee39 = v2281;
    *(uint128_t*)0x7fff001fee38 = v5913;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t695;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee57 = v2316;
    *(uint8_t*)0x7fff001fee56 = v2317;
    *(uint8_t*)0x7fff001fee55 = v2318;
    *(uint8_t*)0x7fff001fee54 = v2319;
    *(uint8_t*)0x7fff001fee53 = v2320;
    *(uint8_t*)0x7fff001fee52 = v2321;
    *(uint8_t*)0x7fff001fee51 = v2322;
    *(uint8_t*)0x7fff001fee4f = v2305;
    *(uint8_t*)0x7fff001fee4e = v2306;
    *(uint8_t*)0x7fff001fee4d = v2307;
    *(uint8_t*)0x7fff001fee4c = v2308;
    *(uint8_t*)0x7fff001fee4b = v2309;
    *(uint8_t*)0x7fff001fee4a = v2310;
    *(uint8_t*)0x7fff001fee49 = v2311;
    *(uint128_t*)0x7fff001fee48 = v5952;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t696;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee77 = v2365;
    *(uint8_t*)0x7fff001fee76 = v2366;
    *(uint8_t*)0x7fff001fee75 = v2367;
    *(uint8_t*)0x7fff001fee74 = v2368;
    *(uint8_t*)0x7fff001fee73 = v2369;
    *(uint8_t*)0x7fff001fee72 = v2370;
    *(uint8_t*)0x7fff001fee71 = v2371;
    *(uint8_t*)0x7fff001fee70 = v2372;
    *(uint8_t*)0x7fff001fee6f = v2346;
    *(uint8_t*)0x7fff001fee6e = v2347;
    *(uint8_t*)0x7fff001fee6d = v2348;
    *(uint8_t*)0x7fff001fee6c = v2349;
    *(uint8_t*)0x7fff001fee6b = v2350;
    *(uint8_t*)0x7fff001fee6a = v2351;
    *(uint8_t*)0x7fff001fee69 = v2352;
    *(uint128_t*)0x7fff001fee68 = v6029;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t697;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee87 = v2376;
    *(uint8_t*)0x7fff001fee86 = v2377;
    *(uint8_t*)0x7fff001fee85 = v2378;
    *(uint8_t*)0x7fff001fee84 = v2379;
    *(uint8_t*)0x7fff001fee83 = v2380;
    *(uint8_t*)0x7fff001fee82 = v2381;
    *(uint8_t*)0x7fff001fee81 = v2382;
    *(uint8_t*)0x7fff001fee7f = v2357;
    *(uint8_t*)0x7fff001fee7e = v2358;
    *(uint8_t*)0x7fff001fee7d = v2359;
    *(uint8_t*)0x7fff001fee7c = v2360;
    *(uint8_t*)0x7fff001fee7b = v2361;
    *(uint8_t*)0x7fff001fee7a = v2362;
    *(uint8_t*)0x7fff001fee79 = v2363;
    *(uint128_t*)0x7fff001fee78 = v6068;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t698;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee97 = v2415;
    *(uint8_t*)0x7fff001fee96 = v2416;
    *(uint8_t*)0x7fff001fee95 = v2417;
    *(uint8_t*)0x7fff001fee94 = v2418;
    *(uint8_t*)0x7fff001fee93 = v2419;
    *(uint8_t*)0x7fff001fee92 = v2420;
    *(uint8_t*)0x7fff001fee91 = v2421;
    *(uint8_t*)0x7fff001fee8f = v2401;
    *(uint8_t*)0x7fff001fee8e = v2402;
    *(uint8_t*)0x7fff001fee8d = v2403;
    *(uint8_t*)0x7fff001fee8c = v2404;
    *(uint8_t*)0x7fff001fee8b = v2405;
    *(uint8_t*)0x7fff001fee8a = v2406;
    *(uint8_t*)0x7fff001fee89 = v2407;
    *(uint128_t*)0x7fff001fee88 = v6107;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t699;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feec7 = v2475;
    *(uint8_t*)0x7fff001feec6 = v2476;
    *(uint8_t*)0x7fff001feec5 = v2477;
    *(uint8_t*)0x7fff001feec4 = v2478;
    *(uint8_t*)0x7fff001feec3 = v2479;
    *(uint8_t*)0x7fff001feec2 = v2480;
    *(uint8_t*)0x7fff001feec1 = v2481;
    *(uint8_t*)0x7fff001feebf = v2464;
    *(uint8_t*)0x7fff001feebe = v2465;
    *(uint8_t*)0x7fff001feebd = v2466;
    *(uint8_t*)0x7fff001feebc = v2467;
    *(uint8_t*)0x7fff001feebb = v2468;
    *(uint8_t*)0x7fff001feeba = v2469;
    *(uint8_t*)0x7fff001feeb9 = v2470;
    *(uint128_t*)0x7fff001feeb8 = v6222;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t700;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feef7 = v2543;
    *(uint8_t*)0x7fff001feef6 = v2544;
    *(uint8_t*)0x7fff001feef5 = v2545;
    *(uint8_t*)0x7fff001feef4 = v2546;
    *(uint8_t*)0x7fff001feef3 = v2547;
    *(uint8_t*)0x7fff001feef2 = v2548;
    *(uint8_t*)0x7fff001feef1 = v2549;
    *(uint8_t*)0x7fff001feef0 = v2550;
    *(uint8_t*)0x7fff001feeef = v5271;
    *(uint8_t*)0x7fff001feeee = v5272;
    *(uint8_t*)0x7fff001feeed = v5273;
    *(uint8_t*)0x7fff001feeec = v5274;
    *(uint8_t*)0x7fff001feeeb = v5275;
    *(uint8_t*)0x7fff001feeea = v5276;
    *(uint8_t*)0x7fff001feee9 = v5277;
    *(uint128_t*)0x7fff001feee8 = v6337;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t701;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef07 = v2554;
    *(uint8_t*)0x7fff001fef06 = v2555;
    *(uint8_t*)0x7fff001fef05 = v2556;
    *(uint8_t*)0x7fff001fef04 = v2557;
    *(uint8_t*)0x7fff001fef03 = v2558;
    *(uint8_t*)0x7fff001fef02 = v2559;
    *(uint8_t*)0x7fff001fef01 = v2560;
    *(uint8_t*)0x7fff001feeff = v2535;
    *(uint8_t*)0x7fff001feefe = v2536;
    *(uint8_t*)0x7fff001feefd = v2537;
    *(uint8_t*)0x7fff001feefc = v2538;
    *(uint8_t*)0x7fff001feefb = v2539;
    *(uint8_t*)0x7fff001feefa = v2540;
    *(uint8_t*)0x7fff001feef9 = v2541;
    *(uint128_t*)0x7fff001feef8 = v6376;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint128_t*)0x7fff001fef28 = 0x0;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t702;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef47 = v2633;
    *(uint8_t*)0x7fff001fef46 = v2634;
    *(uint8_t*)0x7fff001fef45 = v2635;
    *(uint8_t*)0x7fff001fef44 = v2636;
    *(uint8_t*)0x7fff001fef43 = v2637;
    *(uint8_t*)0x7fff001fef42 = v2638;
    *(uint8_t*)0x7fff001fef41 = v2639;
    *(uint8_t*)0x7fff001fef3f = v2622;
    *(uint8_t*)0x7fff001fef3e = v2623;
    *(uint8_t*)0x7fff001fef3d = v2624;
    *(uint8_t*)0x7fff001fef3c = v2625;
    *(uint8_t*)0x7fff001fef3b = v2626;
    *(uint8_t*)0x7fff001fef3a = v2627;
    *(uint8_t*)0x7fff001fef39 = v2628;
    *(uint128_t*)0x7fff001fef38 = v6529;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fef48 = 0x0;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint128_t*)0x7fff001fef58 = 0xffffffffffffff880000000000000000;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f6b614: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fedcf = t703;
    *(uint8_t*)0x7fff001fedce = t704;
    *(uint8_t*)0x7fff001fedcd = t705;
    *(uint8_t*)0x7fff001fedcc = t706;
    *(uint8_t*)0x7fff001fedcb = t707;
    *(uint8_t*)0x7fff001fedca = t708;
    *(uint8_t*)0x7fff001fedc9 = t709;
    *(uint64_t*)0x7fff001fedc8 = v6667;

    // 0x180f6b625: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fef67 = t710;
    *(uint8_t*)0x7fff001fef66 = t711;
    *(uint8_t*)0x7fff001fef65 = t712;
    *(uint8_t*)0x7fff001fef64 = t713;
    *(uint8_t*)0x7fff001fef63 = t714;
    *(uint8_t*)0x7fff001fef62 = t715;
    *(uint8_t*)0x7fff001fef61 = t716;
    *(uint64_t*)0x7fff001fef60 = v6688;

    // 0x180fd89de: push rbp
    *(uint8_t*)0x7fff001fedb7 = t717;
    *(uint8_t*)0x7fff001fedb6 = t718;
    *(uint8_t*)0x7fff001fedb5 = t719;
    *(uint8_t*)0x7fff001fedb4 = t720;
    *(uint8_t*)0x7fff001fedb3 = t721;
    *(uint8_t*)0x7fff001fedb2 = t722;
    *(uint8_t*)0x7fff001fedb1 = t723;
    *(uint64_t*)0x7fff001fedb0 = v5608;

    // 0x180fd89ed: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fed8f = t724;
    *(uint8_t*)0x7fff001fed8e = t725;
    *(uint8_t*)0x7fff001fed8d = t726;
    *(uint8_t*)0x7fff001fed8c = t727;
    *(uint8_t*)0x7fff001fed8b = t728;
    *(uint8_t*)0x7fff001fed8a = t729;
    *(uint8_t*)0x7fff001fed89 = t730;
    *(uint64_t*)0x7fff001fed88 = v6749;

    // 0x180fd89fb: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fecf7 = t731;
    *(uint8_t*)0x7fff001fecf6 = t732;
    *(uint8_t*)0x7fff001fecf5 = t733;
    *(uint8_t*)0x7fff001fecf4 = t734;
    *(uint8_t*)0x7fff001fecf3 = t735;
    *(uint8_t*)0x7fff001fecf2 = t736;
    *(uint8_t*)0x7fff001fecf1 = t737;
    *(uint64_t*)0x7fff001fecf0 = v6764;

    // 0x180fd8a07: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x1;
    *(uint8_t*)0x7fff001fece3 = 0x7f;
    *(uint8_t*)0x7fff001fece2 = 0xff;
    *(uint8_t*)0x7fff001fece1 = 0xb6;
    *(uint64_t*)0x7fff001fece0 = v6777;

    // 0x180fd8a13: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fecef = t738;
    *(uint8_t*)0x7fff001fecee = t739;
    *(uint8_t*)0x7fff001feced = t740;
    *(uint8_t*)0x7fff001fecec = t741;
    *(uint8_t*)0x7fff001feceb = t742;
    *(uint8_t*)0x7fff001fecea = t743;
    *(uint8_t*)0x7fff001fece9 = t744;
    *(uint64_t*)0x7fff001fece8 = v6790;

    // 0x180fd8a37: cmp rbx, rax
    *(bytes<0>*)<sym> = t745;

    // 0x180fd8a4b: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xf0;
    *(uint64_t*)0x7fff001fed28 = v6803;

    // 0x180fd8a8e: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed17 = t746;
    *(uint8_t*)0x7fff001fed16 = t747;
    *(uint8_t*)0x7fff001fed15 = t748;
    *(uint8_t*)0x7fff001fed14 = t749;
    *(uint8_t*)0x7fff001fed13 = t750;
    *(uint8_t*)0x7fff001fed12 = t751;
    *(uint8_t*)0x7fff001fed11 = t752;
    *(uint64_t*)0x7fff001fed10 = v6886;

    // 0x180fd8a9d: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v6899;

    // 0x180fd8aac: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v6912;

    // 0x180fd8abb: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v6925;

    // 0x180fd8ac2: mov qword ptr [rdx + r13], rdi
    *(uint8_t*)0x7fff001fefff = t746;
    *(uint8_t*)0x7fff001feffe = t747;
    *(uint8_t*)0x7fff001feffd = t748;
    *(uint8_t*)0x7fff001feffc = t749;
    *(uint8_t*)0x7fff001feffb = t750;
    *(uint8_t*)0x7fff001feffa = t751;
    *(uint8_t*)0x7fff001feff9 = t752;
    *(uint64_t*)0x7fff001feff8 = v6886;

    // 0x180fd8ae7: mov qword ptr [rsi + r13], r11
    *(uint8_t*)0x7fff001feff7 = t753;
    *(uint8_t*)0x7fff001feff6 = t754;
    *(uint8_t*)0x7fff001feff5 = t755;
    *(uint8_t*)0x7fff001feff4 = t756;
    *(uint8_t*)0x7fff001feff3 = t757;
    *(uint8_t*)0x7fff001feff2 = t758;
    *(uint8_t*)0x7fff001feff1 = t759;
    *(uint64_t*)0x7fff001feff0 = v6762;

    // 0x180fd8b27: mov qword ptr [rsi + r13], rdi
    *(uint8_t*)0x7fff001fefef = t760;
    *(uint8_t*)0x7fff001fefee = t761;
    *(uint8_t*)0x7fff001fefed = t762;
    *(uint8_t*)0x7fff001fefec = t763;
    *(uint8_t*)0x7fff001fefeb = t764;
    *(uint8_t*)0x7fff001fefea = t765;
    *(uint8_t*)0x7fff001fefe9 = t766;
    *(uint64_t*)0x7fff001fefe8 = v7021;

    // 0x180fd8b68: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fed37 = t767;
    *(uint8_t*)0x7fff001fed36 = t768;
    *(uint8_t*)0x7fff001fed35 = t769;
    *(uint8_t*)0x7fff001fed34 = t770;
    *(uint8_t*)0x7fff001fed33 = t771;
    *(uint8_t*)0x7fff001fed32 = t772;
    *(uint8_t*)0x7fff001fed31 = t773;
    *(uint64_t*)0x7fff001fed30 = v7094;

    // 0x180fd8b95: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001fed27 = t774;
    *(uint8_t*)0x7fff001fed26 = t775;
    *(uint8_t*)0x7fff001fed25 = t776;
    *(uint8_t*)0x7fff001fed24 = t777;
    *(uint8_t*)0x7fff001fed23 = t778;
    *(uint8_t*)0x7fff001fed22 = t779;
    *(uint8_t*)0x7fff001fed21 = t780;
    *(uint64_t*)0x7fff001fed20 = v7142;

    // 0x180fd8ba6: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed1f = t781;
    *(uint8_t*)0x7fff001fed1e = t782;
    *(uint8_t*)0x7fff001fed1d = t783;
    *(uint8_t*)0x7fff001fed1c = t784;
    *(uint8_t*)0x7fff001fed1b = t785;
    *(uint8_t*)0x7fff001fed1a = t786;
    *(uint8_t*)0x7fff001fed19 = t787;
    *(uint64_t*)0x7fff001fed18 = v7163;

    // 0x180fd8bad: mov qword ptr [rsi + r13], rdx
    *(uint8_t*)0x180340f77 = t788;
    *(uint8_t*)0x180340f76 = t789;
    *(uint8_t*)0x180340f75 = t790;
    *(uint8_t*)0x180340f74 = t791;
    *(uint8_t*)0x180340f73 = t792;
    *(uint8_t*)0x180340f72 = t793;
    *(uint8_t*)0x180340f71 = t794;
    *(uint64_t*)0x180340f70 = v7117;

    // 0x180fd8bb1: movq xmm0, r10
    *(bytes<0>*)<sym> = t795;

    // 0x180fd8bb6: movq xmm1, r8
    *(bytes<0>*)<sym> = t796;

    // 0x180fd8bbb: punpcklqdq xmm0, xmm1
    *(bytes<0>*)<sym> = t797;

    // 0x180fd8bbf: movdqu xmmword ptr [rdi + r13], xmm0
    *(uint8_t*)0x7fff001fefb7 = t781;
    *(uint8_t*)0x7fff001fefb6 = t782;
    *(uint8_t*)0x7fff001fefb5 = t783;
    *(uint8_t*)0x7fff001fefb4 = t784;
    *(uint8_t*)0x7fff001fefb3 = t785;
    *(uint8_t*)0x7fff001fefb2 = t786;
    *(uint8_t*)0x7fff001fefb1 = t787;
    *(uint8_t*)0x7fff001fefaf = t774;
    *(uint8_t*)0x7fff001fefae = t775;
    *(uint8_t*)0x7fff001fefad = t776;
    *(uint8_t*)0x7fff001fefac = t777;
    *(uint8_t*)0x7fff001fefab = t778;
    *(uint8_t*)0x7fff001fefaa = t779;
    *(uint8_t*)0x7fff001fefa9 = t780;
    *(uint128_t*)0x7fff001fefa8 = v7199;

    // 0x180fd8c00: mov qword ptr [rcx + r13], rsi
    *(uint8_t*)0x7fff001fefbf = t798;
    *(uint8_t*)0x7fff001fefbe = t799;
    *(uint8_t*)0x7fff001fefbd = t800;
    *(uint8_t*)0x7fff001fefbc = t801;
    *(uint8_t*)0x7fff001fefbb = t802;
    *(uint8_t*)0x7fff001fefba = t803;
    *(uint8_t*)0x7fff001fefb9 = t804;
    *(uint64_t*)0x7fff001fefb8 = v7259;

    // 0x180fd8c04: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fed57 = t805;
    *(uint8_t*)0x7fff001fed56 = t806;
    *(uint8_t*)0x7fff001fed55 = t807;
    *(uint8_t*)0x7fff001fed54 = t808;
    *(uint8_t*)0x7fff001fed53 = t809;
    *(uint8_t*)0x7fff001fed52 = t810;
    *(uint8_t*)0x7fff001fed51 = t811;
    *(uint64_t*)0x7fff001fed50 = v6878;

    // 0x180fd8c20: cmp rdx, 0x10
    *(bytes<0>*)<sym> = t812;

    // 0x180fd8c24: adc ecx, 0
    *(bytes<0>*)<sym> = t813;

    // 0x180fd8ce5: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fed47 = t814;
    *(uint8_t*)0x7fff001fed46 = t815;
    *(uint8_t*)0x7fff001fed45 = t816;
    *(uint8_t*)0x7fff001fed44 = t817;
    *(uint8_t*)0x7fff001fed43 = t818;
    *(uint8_t*)0x7fff001fed42 = t819;
    *(uint8_t*)0x7fff001fed41 = t820;
    *(uint64_t*)0x7fff001fed40 = v7466;

    // 0x180fd8d18: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6824;

    // 0x180fd8d24: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v7634;

    // 0x180fd8d2f: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001fed5f = t821;
    *(uint8_t*)0x7fff001fed5e = t822;
    *(uint8_t*)0x7fff001fed5d = t823;
    *(uint8_t*)0x7fff001fed5c = t824;
    *(uint8_t*)0x7fff001fed5b = t825;
    *(uint8_t*)0x7fff001fed5a = t826;
    *(uint8_t*)0x7fff001fed59 = t827;
    *(uint64_t*)0x7fff001fed58 = v7655;

    // 0x180fd8d77: cmp r10, rcx
    *(bytes<0>*)<sym> = t828;

    // 0x180fd8d7e: and r11d, edx
    *(bytes<0>*)<sym> = t829;

    // 0x180fd8d91: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fed97 = t830;
    *(uint8_t*)0x7fff001fed96 = t831;
    *(uint8_t*)0x7fff001fed95 = t832;
    *(uint8_t*)0x7fff001fed94 = t833;
    *(uint8_t*)0x7fff001fed93 = t834;
    *(uint8_t*)0x7fff001fed92 = t835;
    *(uint8_t*)0x7fff001fed91 = t836;
    *(uint64_t*)0x7fff001fed90 = v6805;

    // 0x180fd8d95: cmp rbx, rcx
    *(bytes<0>*)<sym> = t837;

    // 0x180fd8e3f: mov r9d, ebx
    *(bytes<0>*)<sym> = t838;

    // 0x180fd8e42: and r9d, edx
    *(bytes<0>*)<sym> = t839;

    // 0x180fd8e45: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fed4f = t840;
    *(uint8_t*)0x7fff001fed4e = t841;
    *(uint8_t*)0x7fff001fed4d = t842;
    *(uint8_t*)0x7fff001fed4c = t843;
    *(uint8_t*)0x7fff001fed4b = t844;
    *(uint8_t*)0x7fff001fed4a = t845;
    *(uint8_t*)0x7fff001fed49 = t846;
    *(uint64_t*)0x7fff001fed48 = v7994;

    // 0x180fd8e5d: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fed9f = t847;
    *(uint8_t*)0x7fff001fed9e = t848;
    *(uint8_t*)0x7fff001fed9d = t849;
    *(uint8_t*)0x7fff001fed9c = t850;
    *(uint8_t*)0x7fff001fed9b = t851;
    *(uint8_t*)0x7fff001fed9a = t852;
    *(uint8_t*)0x7fff001fed99 = t853;
    *(uint64_t*)0x7fff001fed98 = v8024;

    // 0x180fd8e64: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fed6f = t854;
    *(uint8_t*)0x7fff001fed6e = t855;
    *(uint8_t*)0x7fff001fed6d = t856;
    *(uint8_t*)0x7fff001fed6c = t857;
    *(uint8_t*)0x7fff001fed6b = t858;
    *(uint8_t*)0x7fff001fed6a = t859;
    *(uint8_t*)0x7fff001fed69 = t860;
    *(uint64_t*)0x7fff001fed68 = v8043;

    // 0x180fd8ead: cmp r9, rcx
    *(bytes<0>*)<sym> = t861;

    // 0x180fd8eb9: movzx ecx, dl
    *(bytes<0>*)<sym> = t862;
    *(bytes<0>*)<sym> = t863;

    // 0x180fd8ebc: and edi, ecx
    *(bytes<0>*)<sym> = t864;

    // 0x180fd8ebe: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fed67 = t865;
    *(uint8_t*)0x7fff001fed66 = t866;
    *(uint8_t*)0x7fff001fed65 = t867;
    *(uint8_t*)0x7fff001fed64 = t868;
    *(uint8_t*)0x7fff001fed63 = t869;
    *(uint8_t*)0x7fff001fed62 = t870;
    *(uint8_t*)0x7fff001fed61 = t871;
    *(uint64_t*)0x7fff001fed60 = v8159;

    // 0x180fd8eda: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xed;
    *(uint64_t*)0x7fff001fed70 = v6644;

    // 0x180fd8ef8: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fed87 = t872;
    *(uint8_t*)0x7fff001fed86 = t873;
    *(uint8_t*)0x7fff001fed85 = t874;
    *(uint8_t*)0x7fff001fed84 = t875;
    *(uint8_t*)0x7fff001fed83 = t876;
    *(uint8_t*)0x7fff001fed82 = t877;
    *(uint8_t*)0x7fff001fed81 = t878;
    *(uint64_t*)0x7fff001fed80 = v8246;

    // 0x180fd8f89: movzx eax, al
    *(bytes<0>*)<sym> = t879;
    *(bytes<0>*)<sym> = t880;

    // 0x180fd8f8c: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fed7f = t881;
    *(uint8_t*)0x7fff001fed7e = t882;
    *(uint8_t*)0x7fff001fed7d = t883;
    *(uint8_t*)0x7fff001fed7c = t884;
    *(uint8_t*)0x7fff001fed7b = t885;
    *(uint8_t*)0x7fff001fed7a = t886;
    *(uint8_t*)0x7fff001fed79 = t887;
    *(uint64_t*)0x7fff001fed78 = v8424;

    // 0x180fd8fa1: cmp r9, rax
    *(bytes<0>*)<sym> = t888;

    // 0x180fd8fa7: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fedaf = t889;
    *(uint8_t*)0x7fff001fedaf = t889;

    // 0x180fd8fe9: cmp r8, rax
    *(bytes<0>*)<sym> = t890;

    // 0x180fd9030: cmp r8, rcx
    *(bytes<0>*)<sym> = t891;

    // 0x180fd90a3: movzx eax, bl
    *(bytes<0>*)<sym> = t892;
    *(bytes<0>*)<sym> = t893;

    // 0x180fd90a6: and eax, edi
    *(bytes<0>*)<sym> = t894;

    // 0x180fd90df: mov qword ptr [r15], rcx
    *(uint8_t*)0x7fff001fedcf = t895;
    *(uint8_t*)0x7fff001fedce = t896;
    *(uint8_t*)0x7fff001fedcd = t897;
    *(uint8_t*)0x7fff001fedcc = t898;
    *(uint8_t*)0x7fff001fedcb = t899;
    *(uint8_t*)0x7fff001fedca = t900;
    *(uint8_t*)0x7fff001fedc9 = t901;
    *(uint64_t*)0x7fff001fedc8 = v8782;

    // 0x180fd90e2: mov qword ptr [r15 + 8], rsi
    *(uint8_t*)0x7fff001fedd7 = t902;
    *(uint8_t*)0x7fff001fedd6 = t903;
    *(uint8_t*)0x7fff001fedd5 = t904;
    *(uint8_t*)0x7fff001fedd4 = t905;
    *(uint8_t*)0x7fff001fedd3 = t906;
    *(uint8_t*)0x7fff001fedd2 = t907;
    *(uint8_t*)0x7fff001fedd1 = t908;
    *(uint64_t*)0x7fff001fedd0 = v8841;

    // 0x180fd9102: mov qword ptr [r15 + 0x38], r9
    *(uint8_t*)0x7fff001fee07 = t909;
    *(uint8_t*)0x7fff001fee06 = t910;
    *(uint8_t*)0x7fff001fee05 = t911;
    *(uint8_t*)0x7fff001fee04 = t912;
    *(uint8_t*)0x7fff001fee03 = t913;
    *(uint8_t*)0x7fff001fee02 = t914;
    *(uint8_t*)0x7fff001fee01 = t915;
    *(uint64_t*)0x7fff001fee00 = v8897;

    // 0x180fd9135: mov qword ptr [r15 + 0x78], r9
    *(uint8_t*)0x7fff001fee47 = t916;
    *(uint8_t*)0x7fff001fee46 = t917;
    *(uint8_t*)0x7fff001fee45 = t918;
    *(uint8_t*)0x7fff001fee44 = t919;
    *(uint8_t*)0x7fff001fee43 = t920;
    *(uint8_t*)0x7fff001fee42 = t921;
    *(uint8_t*)0x7fff001fee41 = t922;
    *(uint64_t*)0x7fff001fee40 = v8951;

    // 0x180fd9139: mov qword ptr [r15 + 0x80], rbx
    *(uint8_t*)0x7fff001fee4f = t923;
    *(uint8_t*)0x7fff001fee4e = t924;
    *(uint8_t*)0x7fff001fee4d = t925;
    *(uint8_t*)0x7fff001fee4c = t926;
    *(uint8_t*)0x7fff001fee4b = t927;
    *(uint8_t*)0x7fff001fee4a = t928;
    *(uint8_t*)0x7fff001fee49 = t929;
    *(uint64_t*)0x7fff001fee48 = v8825;

    // 0x180fd9151: mov qword ptr [r15 + 0x120], r10
    *(uint8_t*)0x7fff001feeef = t930;
    *(uint8_t*)0x7fff001feeee = t931;
    *(uint8_t*)0x7fff001feeed = t932;
    *(uint8_t*)0x7fff001feeec = t933;
    *(uint8_t*)0x7fff001feeeb = t934;
    *(uint8_t*)0x7fff001feeea = t935;
    *(uint8_t*)0x7fff001feee9 = t936;
    *(uint64_t*)0x7fff001feee8 = v8995;

    // 0x180fd9169: mov qword ptr [r15 + 0x170], r8
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v9028;

    // 0x180fd919d: and edx, r14d
    *(bytes<0>*)<sym> = t937;

    // 0x180fd91a0: movzx esi, dil
    *(bytes<0>*)<sym> = t938;
    *(bytes<0>*)<sym> = t939;

    // 0x180fd91a4: and r12d, esi
    *(bytes<0>*)<sym> = t940;

    // 0x180fd91a7: or r12d, edx
    *(bytes<0>*)<sym> = t941;

    // 0x180fd91be: mov qword ptr [r15 + 0x180], rdx
    *(uint8_t*)0x7fff001fef4f = t942;
    *(uint8_t*)0x7fff001fef4e = t943;
    *(uint8_t*)0x7fff001fef4d = t944;
    *(uint8_t*)0x7fff001fef4c = t945;
    *(uint8_t*)0x7fff001fef4b = t946;
    *(uint8_t*)0x7fff001fef4a = t947;
    *(uint8_t*)0x7fff001fef49 = t948;
    *(uint64_t*)0x7fff001fef48 = v9127;

    // 0x180fd91c5: mov qword ptr [r15 + 0x188], rsi
    *(uint8_t*)0x7fff001fef57 = t949;
    *(uint8_t*)0x7fff001fef56 = t950;
    *(uint8_t*)0x7fff001fef55 = t951;
    *(uint8_t*)0x7fff001fef54 = t952;
    *(uint8_t*)0x7fff001fef53 = t953;
    *(uint8_t*)0x7fff001fef52 = t954;
    *(uint8_t*)0x7fff001fef51 = t955;
    *(uint64_t*)0x7fff001fef50 = v9135;

    // 0x180fd9204: mov qword ptr [r15 + 0x198], rsi
    *(uint8_t*)0x7fff001fef67 = t956;
    *(uint8_t*)0x7fff001fef66 = t957;
    *(uint8_t*)0x7fff001fef65 = t958;
    *(uint8_t*)0x7fff001fef64 = t959;
    *(uint8_t*)0x7fff001fef63 = t960;
    *(uint8_t*)0x7fff001fef62 = t961;
    *(uint8_t*)0x7fff001fef61 = t962;
    *(uint64_t*)0x7fff001fef60 = v9212;

    // 0x180fd922c: mov qword ptr [r15 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fef6f = t963;
    *(uint8_t*)0x7fff001fef6e = t964;
    *(uint8_t*)0x7fff001fef6d = t965;
    *(uint8_t*)0x7fff001fef6c = t966;
    *(uint8_t*)0x7fff001fef6b = t967;
    *(uint8_t*)0x7fff001fef6a = t968;
    *(uint8_t*)0x7fff001fef69 = t969;
    *(uint64_t*)0x7fff001fef68 = v9255;

    // 0x1803a555e: call 0x180390039
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x80;
    *(uint8_t*)0x7fff001fedc2 = 0x3a;
    *(uint8_t*)0x7fff001fedc1 = 0x55;
    *(uint64_t*)0x7fff001fedc0 = 0x1803a5563;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    *(bytes<0>*)<sym> = t970;

    // 0x1803a556b: call qword ptr [rax + 0x50]
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x1;
    *(uint8_t*)0x7fff001fef83 = 0x80;
    *(uint8_t*)0x7fff001fef82 = 0x3a;
    *(uint8_t*)0x7fff001fef81 = 0x55;
    *(uint64_t*)0x7fff001fef80 = 0x1803a556e;

    // 0x14f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
