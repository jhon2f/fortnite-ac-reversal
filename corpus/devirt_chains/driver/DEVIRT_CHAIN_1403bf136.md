# Devirtualized pseudocode — chain driver_1403bf136

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403bf136` |
| seed | `0x6c3aaa8eb20addec` |
| insns_emulated | `1189` |
| expected_insns | `1025` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1053 |
| raw mem_writes | 1334 |
| stmts after lifting | 2387 |
| constant-only writes before fold | 1315 |
| constant-only writes after fold  | 1315 |
| byte-stores coalesced | 129 |
| stmts killed by DCE | 764 |
| CSE duplicate RHS avoided | 20 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.07 |

## Final register state (meta.final_regs)

```
   rax = 0x306a9
   rcx = 0x0
   rdx = 0xbfebfbff
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef20
   rip = 0x140272053
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2824)
    t2 = zext<?>(v2827)
    t3 = zext<?>(v2835)
    t4 = zext<?>(v2838)
    t5 = (v2846 >> 0x1c)
    t6 = zext<?>(v2866)
    t7 = zext<?>(v2869)
    t8 = zext<?>(v2885)
    t9 = zext<?>(v2888)
   t10 = zext<?>(v2899)
   t11 = (v2889 << 0x1c)
   t12 = (v2839 | v2907)
   t13 = (v2818 >> 0x38)
   t14 = zext<?>(v2936)
   t15 = concat(extract<63:8>(v2937), (extract<7:0>(v2921) + zext<?>(v2930)))
   t16 = zext<?>(v2948)
   t17 = (v2949 << 0x38)
   t18 = (v2914 & v2958)
   t19 = (v2960 | v2951)
   t20 = (v3008 - v2967)
   t21 = zext<?>(v3361)
   t22 = zext<?>(v3366)
   t23 = concat(0x0, ((v3383 == 1) ? 0x1 : 0x0))
   t24 = zext<?>(v3391)
   t25 = (v3400 << 0x1c)
   t26 = (v3367 | v3402)
   t27 = concat(extract<63:8>(v3402), ((v3421 == 1) ? 0x1 : 0x0))
   t28 = concat(0x0, (((v3383 == 1) ? 0x1 : 0x0) & ((v3421 == 1) ? 0x1 : 0x0)))
   t29 = concat(0x0, ((((v3383 == 1) ? 0x1 : 0x0) & ((v3421 == 1) ? 0x1 : 0x0)) + extract<7:0>(v2921)))
   t30 = zext<?>(v3441)
   t31 = (v3442 << 0x38)
   t32 = (v3409 & v3451)
   t33 = (v3453 | v3444)
   t34 = (v3467 - v3460)
   t35 = zext<?>(v3507)
   t36 = zext<?>(v3528)
   t37 = zext<?>(v3531)
   t38 = zext<?>(v3539)
   t39 = zext<?>(v3547)
   t40 = zext<?>(v3555)
   t41 = zext<?>(v3558)
   t42 = concat(0x0, extract<15:0>(v3558))
   t43 = zext<?>(v3612)
   t44 = zext<?>(v3621)
   t45 = zext<?>(v3629)
   t46 = (v3646 - v3648)
   t47 = (v3658 - v3639)
   t48 = (v3668 + v3660)
   t49 = (v3716 - v3680)
   t50 = (v3732 + v3724)
   t51 = (v3670 - v3680)
   t52 = (v3639 + v3648)
   t53 = (v3775 + v3680)
   t54 = (v3765 - v3742)
   t55 = (v3783 + v3742)
   t56 = (v3650 - v3832)
   t57 = (v3847 + v3839)
   t58 = (v3832 + v3773)
   t59 = (v3857 + v3878)
   t60 = (v4127 ^ v4123)
   t61 = (v4129 * v4123)
   t62 = (v4140 >> 0x3c)
   t63 = (v4149 >> 0x20)
   t64 = (v4151 >> (zext<64>(extract<7:0>(v4142)) & 0x3f))
   t65 = (v4167 ^ v4165)
   t66 = (v4169 * v4165)
   t67 = (v4180 >> 0x3c)
   t68 = (v4189 >> 0x20)
   t69 = (v4191 >> (zext<64>(extract<7:0>(v4182)) & 0x3f))
   t70 = (v4158 ^ v4136)
   t71 = (v4205 * v4123)
   t72 = (v4198 ^ v4176)
   t73 = (v4216 * v4165)
   t74 = (v4231 ^ v4227)
   t75 = (v4233 * v4227)
   t76 = (v4244 >> 0x3c)
   t77 = (v4253 >> 0x20)
   t78 = (v4255 >> (zext<64>(extract<7:0>(v4246)) & 0x3f))
   t79 = (v4262 ^ v4240)
   t80 = (v4269 * v4227)
   t81 = (v4276 ^ v4223)
   t82 = (v4289 ^ v4287)
   t83 = (v4293 * v4287)
   t84 = (v4304 >> 0x3c)
   t85 = (v4313 >> 0x20)
   t86 = (v4315 >> (zext<64>(extract<7:0>(v4306)) & 0x3f))
   t87 = (v4329 ^ v4280)
   t88 = (v4322 ^ v4300)
   t89 = (v4338 * v4287)
   t90 = (v4345 ^ v4223)
   t91 = (v4356 ^ v4349)
   t92 = (v4212 ^ v4223)
   t93 = (v4383 + v4365)
   t94 = (v4358 | v4331)
   t95 = concat(0x0, ((v4405 == 1) ? 0x1 : 0x0))
   t96 = (v4411 ^ v4409)
   t97 = (v4413 * v4409)
   t98 = (v4424 >> 0x3c)
   t99 = (v4433 >> 0x20)
  t100 = (v4435 >> (zext<64>(extract<7:0>(v4426)) & 0x3f))
  t101 = (v4442 ^ v4420)
  t102 = (v4458 * v4409)
  t103 = (v4465 ^ v4223)
  t104 = concat(0x0, ((v4491 == 1) ? 0x1 : 0x0))
  t105 = (v4501 ^ v4497)
  t106 = (v4503 * v4497)
  t107 = (v4514 >> 0x3c)
  t108 = (v4523 >> 0x20)
  t109 = (v4525 >> (zext<64>(extract<7:0>(v4516)) & 0x3f))
  t110 = zext<?>(v4539)
  t111 = (v4532 ^ v4510)
  t112 = (v4560 * v4497)
  t113 = (v4573 ^ v4571)
  t114 = (v4575 * v4571)
  t115 = (v4586 >> 0x3c)
  t116 = (v4595 >> 0x20)
  t117 = (v4597 >> (zext<64>(extract<7:0>(v4588)) & 0x3f))
  t118 = (v4604 ^ v4582)
  t119 = (v4611 * v4571)
  t120 = (v4567 ^ v4618)
  t121 = (v4629 ^ v4622)
  t122 = (v4640 ^ v4638)
  t123 = (v4642 * v4638)
  t124 = (v4653 >> 0x3c)
  t125 = (v4662 >> 0x20)
  t126 = (v4664 >> (zext<64>(extract<7:0>(v4655)) & 0x3f))
  t127 = (v4671 ^ v4649)
  t128 = (v4678 * v4638)
  t129 = (v4685 ^ v4618)
  t130 = (v4698 ^ v4696)
  t131 = (v4700 * v4696)
  t132 = (v4711 >> 0x3c)
  t133 = (v4720 >> 0x20)
  t134 = (v4722 >> (zext<64>(extract<7:0>(v4713)) & 0x3f))
  t135 = (v4736 ^ v4689)
  t136 = (v4738 | v4631)
  t137 = (v4729 ^ v4707)
  t138 = (v4752 * v4696)
  t139 = (v4759 ^ v4618)
  t140 = (v4770 ^ v4763)
  t141 = (v4385 * v4547)
  t142 = (v4807 - v4779)
  t143 = (v4772 | v4745)
  t144 = concat(0x0, ((v4833 == 1) ? 0x1 : 0x0))
  t145 = (v4858 ^ v4856)
  t146 = (v4860 * v4856)
  t147 = (v4871 >> 0x3c)
  t148 = (v4880 >> 0x20)
  t149 = (v4882 >> (zext<64>(extract<7:0>(v4873)) & 0x3f))
  t150 = zext<?>(v4911)
  t151 = (v4889 ^ v4867)
  t152 = (v4930 * v4856)
  t153 = (v4937 ^ v4618)
  t154 = (v4817 + v4779)
  t155 = (v4967 - v4959)
  t156 = (v4977 + v4969)
  t157 = (v4979 * v4912)
  t158 = (v4987 + v4959)
  t159 = (v5199 - v4991)
  t160 = (v5423 - v4991)
  t161 = (v5425 - v5222)
  t162 = (v5441 + v5433)
  t163 = (v5729 + v4991)
  t164 = (v5739 - v5731)
  t165 = (v5779 ^ v5775)
  t166 = (v5781 * v5775)
  t167 = (v5792 >> 0x3c)
  t168 = (v5801 >> 0x20)
  t169 = (v5803 >> (zext<64>(extract<7:0>(v5794)) & 0x3f))
  t170 = (v5810 ^ v5788)
  t171 = (v5826 ^ v5824)
  t172 = (v5828 * v5824)
  t173 = (v5839 >> 0x3c)
  t174 = (v5848 >> 0x20)
  t175 = (v5850 >> (zext<64>(extract<7:0>(v5841)) & 0x3f))
  t176 = (v5817 * v5775)
  t177 = (v5857 ^ v5835)
  t178 = (v5868 * v5824)
  t179 = (v5864 ^ v5875)
  t180 = (v5888 ^ v5886)
  t181 = (v5890 * v5886)
  t182 = (v5901 >> 0x3c)
  t183 = (v5910 >> 0x20)
  t184 = (v5912 >> (zext<64>(extract<7:0>(v5903)) & 0x3f))
  t185 = (v5926 ^ v5879)
  t186 = (v5919 ^ v5897)
  t187 = (v5935 * v5886)
  t188 = (v5942 ^ v5875)
  t189 = (v5953 ^ v5946)
  t190 = (v5955 | v5928)
  t191 = (v5971 ^ v5969)
  t192 = (v5973 * v5969)
  t193 = (v5984 >> 0x3c)
  t194 = (v5993 >> 0x20)
  t195 = (v5995 >> (zext<64>(extract<7:0>(v5986)) & 0x3f))
  t196 = (v6002 ^ v5980)
  t197 = (v6009 * v5969)
  t198 = (v6016 ^ v5875)
  t199 = (v6027 ^ v6020)
  t200 = (v6029 | v5962)
  t201 = concat(extract<63:8>(v5875), ((v6041 == 1) ? 0x1 : 0x0))
  t202 = zext<?>(v6093)
  t203 = (v6145 - v4991)
  t204 = (v6147 - v5222)
  t205 = (v6179 + v6171)
  t206 = (v5731 + v3028)
  t207 = (v6205 + v6197)
  t208 = (v6238 * v6240)
  t209 = zext<?>(v6246)
  t210 = (v6240 - v6247)
  t211 = (v6257 * v6249)
  t212 = (v6247 + v6259)
  t213 = (v6282 | v4789)
  t214 = (v6242 - v6274)
  t215 = (v6302 * v6284)
  t216 = (v6274 + v6310)
  t217 = (v6635 - v6314)
  t218 = (v6659 + v6652)
  t219 = (v6310 + v6259)
  t220 = (v6249 - v6675)
  t221 = (v6314 + v6693)
  t222 = (v6683 - v6693)
  t223 = (v7103 * v7105)
  t224 = (v7111 + v7107)
  t225 = (v7113 * v7121)
  t226 = (v7107 - v7123)
  t227 = (v7146 + v7138)
  t228 = (v7138 - v7156)
  t229 = (v7179 + v7171)
  t230 = (v7212 + v7204)
  t231 = (v7235 | v4912)
  t232 = (v7258 * v7105)
  t233 = (v7264 - v7256)
  t234 = (v7274 * v7260)
  t235 = (v7276 + v7266)
  t236 = (v7280 * v7249)
  t237 = (v7292 * v7249)
  t238 = (v7298 * v7249)
  t239 = (v7249 | v7105)
  t240 = (v7311 - v7096)
  t241 = (v7313 * v7304)
  t242 = (v7321 + v7096)
  t243 = (v7346 * v7260)
  t244 = (v7348 + v7256)
  t245 = (v7288 + v7352)
  t246 = (v7381 | v7105)
  t247 = (v7392 * v7105)
  t248 = (v7444 - v7442)
  t249 = (v7385 * v7446)
  t250 = (v7458 - v7442)
  t251 = (v7460 - v7454)
  t252 = (v7446 - v7454)
  t253 = (v7482 - v7478)
  t254 = (v7566 + v7294)
  t255 = (v7591 + v7300)
  t256 = (v7454 + v7616)
  t257 = (v7618 + v7478)
  t258 = (v7663 + v7649)
  t259 = (v7693 + v4941)
  t260 = (v7701 * v4912)
  t261 = (v7683 - v7709)
  t262 = (v7721 + v7713)
  t263 = (v7723 + v5405)
  t264 = (v7709 + v7659)
  t265 = (v7759 - v7751)
  t266 = (v7769 + v7751)
  t267 = (v7831 - v7665)
  t268 = (v7841 + v7665)
  t269 = (v7901 + v7893)
  t270 = (v7394 + v3106)
  t271 = (v7915 + v7123)
  t272 = (v7923 + v7156)
  t273 = (v7963 + v7955)
  t274 = (v7965 + v6219)
  t275 = (v8157 * v8155)
  t276 = (v8163 >> 0x20)
  t277 = (v8172 >> 0x3c)
  t278 = (v8181 >> (zext<64>(extract<7:0>(v8174)) & 0x3f))
  t279 = (v8183 ^ v8159)
  t280 = (v8198 * v8155)
  t281 = (v8205 ^ v8153)
  t282 = (v8165 >> (zext<64>(extract<7:0>(v8174)) & 0x3f))
  t283 = (v8216 ^ v8159)
  t284 = (v8223 * v8155)
  t285 = (v8230 ^ v8153)
  t286 = (v8241 * v8234)
  t287 = (v8247 ^ v8243)
  t288 = (v8273 * v8209)
  t289 = -(v8275)
  t290 = (v8306 * v8234)
  t291 = (v8312 ^ v8308)
  t292 = (v8321 * v8209)
  t293 = -(v8323)
  t294 = (v8249 + v8063)
  t295 = (v8358 * v8234)
  t296 = (v8364 ^ v8360)
  t297 = concat(extract<63:8>(v8373), 0x0)
  t298 = concat(extract<63:8>(v8373), 0x8)
  t299 = extract<63:56>(v2048)
  t300 = extract<55:48>(v2048)
  t301 = extract<47:40>(v2048)
  t302 = extract<39:32>(v2048)
  t303 = extract<31:24>(v2048)
  t304 = extract<23:16>(v2048)
  t305 = extract<15:8>(v2048)
  t306 = extract<63:56>(v2050)
  t307 = extract<55:48>(v2050)
  t308 = extract<47:40>(v2050)
  t309 = extract<39:32>(v2050)
  t310 = extract<31:24>(v2050)
  t311 = extract<23:16>(v2050)
  t312 = extract<15:8>(v2050)
  t313 = extract<63:56>(v2054)
  t314 = extract<55:48>(v2054)
  t315 = extract<47:40>(v2054)
  t316 = extract<39:32>(v2054)
  t317 = extract<31:24>(v2054)
  t318 = extract<23:16>(v2054)
  t319 = extract<15:8>(v2054)
  t320 = extract<63:56>(v2058)
  t321 = extract<55:48>(v2058)
  t322 = extract<47:40>(v2058)
  t323 = extract<39:32>(v2058)
  t324 = extract<31:24>(v2058)
  t325 = extract<23:16>(v2058)
  t326 = extract<15:8>(v2058)
  t327 = extract<63:56>(v2056)
  t328 = extract<55:48>(v2056)
  t329 = extract<47:40>(v2056)
  t330 = extract<39:32>(v2056)
  t331 = extract<31:24>(v2056)
  t332 = extract<23:16>(v2056)
  t333 = extract<15:8>(v2056)
  t334 = extract<63:56>(v2051)
  t335 = extract<55:48>(v2051)
  t336 = extract<47:40>(v2051)
  t337 = extract<39:32>(v2051)
  t338 = extract<31:24>(v2051)
  t339 = extract<23:16>(v2051)
  t340 = extract<15:8>(v2051)
  t341 = extract<63:56>(v2053)
  t342 = extract<55:48>(v2053)
  t343 = extract<47:40>(v2053)
  t344 = extract<39:32>(v2053)
  t345 = extract<31:24>(v2053)
  t346 = extract<23:16>(v2053)
  t347 = extract<15:8>(v2053)
  t348 = extract<63:56>(v2055)
  t349 = extract<55:48>(v2055)
  t350 = extract<47:40>(v2055)
  t351 = extract<39:32>(v2055)
  t352 = extract<31:24>(v2055)
  t353 = extract<23:16>(v2055)
  t354 = extract<15:8>(v2055)
  t355 = extract<63:56>(v2057)
  t356 = extract<55:48>(v2057)
  t357 = extract<47:40>(v2057)
  t358 = extract<39:32>(v2057)
  t359 = extract<31:24>(v2057)
  t360 = extract<23:16>(v2057)
  t361 = extract<15:8>(v2057)
  t362 = extract<63:56>(v2403)
  t363 = extract<55:48>(v2403)
  t364 = extract<47:40>(v2403)
  t365 = extract<39:32>(v2403)
  t366 = extract<31:24>(v2403)
  t367 = extract<23:16>(v2403)
  t368 = extract<15:8>(v2403)
  t369 = extract<63:56>(v2059)
  t370 = extract<55:48>(v2059)
  t371 = extract<47:40>(v2059)
  t372 = extract<39:32>(v2059)
  t373 = extract<31:24>(v2059)
  t374 = extract<23:16>(v2059)
  t375 = extract<15:8>(v2059)
  t376 = extract<63:56>(v2049)
  t377 = extract<55:48>(v2049)
  t378 = extract<47:40>(v2049)
  t379 = extract<39:32>(v2049)
  t380 = extract<31:24>(v2049)
  t381 = extract<23:16>(v2049)
  t382 = extract<15:8>(v2049)
  t383 = extract<31:0>(v2818)
  t384 = (v2824 & 0xfffffff)
  t385 = extract<31:0>((0x1c + v2818))
  t386 = (v2835 & 0xfffffff)
  t387 = extract<63:56>(v2818)
  t388 = extract<55:48>(v2818)
  t389 = extract<47:40>(v2818)
  t390 = extract<39:32>(v2818)
  t391 = extract<31:24>(v2818)
  t392 = extract<23:16>(v2818)
  t393 = extract<15:8>(v2818)
  t394 = extract<31:0>(v2859)
  t395 = (v2866 & 0xfffffff)
  t396 = (v2838 - v2827)
  t397 = (v2885 + zext<?>(v2879))
  t398 = (v2888 & 0xfffffff)
  t399 = (v2899 - v2869)
  t400 = extract<31:0>(v2921)
  t401 = (extract<7:0>(v2921) + zext<?>(v2930))
  t402 = zext<?>(v2947)
  t403 = extract<63:56>(v3041)
  t404 = extract<55:48>(v3041)
  t405 = extract<47:40>(v3041)
  t406 = extract<39:32>(v3041)
  t407 = extract<31:24>(v3041)
  t408 = extract<23:16>(v3041)
  t409 = extract<15:8>(v3041)
  t410 = extract<63:56>(v3054)
  t411 = extract<55:48>(v3054)
  t412 = extract<47:40>(v3054)
  t413 = extract<39:32>(v3054)
  t414 = extract<31:24>(v3054)
  t415 = extract<23:16>(v3054)
  t416 = extract<15:8>(v3054)
  t417 = extract<63:56>(v3080)
  t418 = extract<55:48>(v3080)
  t419 = extract<47:40>(v3080)
  t420 = extract<39:32>(v3080)
  t421 = extract<31:24>(v3080)
  t422 = extract<23:16>(v3080)
  t423 = extract<15:8>(v3080)
  t424 = extract<63:56>(v3119)
  t425 = extract<55:48>(v3119)
  t426 = extract<47:40>(v3119)
  t427 = extract<39:32>(v3119)
  t428 = extract<31:24>(v3119)
  t429 = extract<23:16>(v3119)
  t430 = extract<15:8>(v3119)
  t431 = extract<63:56>(v3145)
  t432 = extract<55:48>(v3145)
  t433 = extract<47:40>(v3145)
  t434 = extract<39:32>(v3145)
  t435 = extract<31:24>(v3145)
  t436 = extract<23:16>(v3145)
  t437 = extract<15:8>(v3145)
  t438 = extract<63:56>(v3171)
  t439 = extract<55:48>(v3171)
  t440 = extract<47:40>(v3171)
  t441 = extract<39:32>(v3171)
  t442 = extract<31:24>(v3171)
  t443 = extract<23:16>(v3171)
  t444 = extract<15:8>(v3171)
  t445 = extract<31:0>((0x20 + v3359))
  t446 = (v3361 & 0xfffffff)
  t447 = (v3366 - 0x20)
  t448 = (extract<31:0>(v2859) + extract<31:0>(v3389))
  t449 = (v3391 & 0xfffffff)
  t450 = ((((v3383 == 1) ? 0x1 : 0x0) & ((v3421 == 1) ? 0x1 : 0x0)) + extract<7:0>(v2921))
  t451 = zext<?>(v3440)
  t452 = extract<63:56>(v3479)
  t453 = extract<55:48>(v3479)
  t454 = extract<47:40>(v3479)
  t455 = extract<39:32>(v3479)
  t456 = extract<31:24>(v3479)
  t457 = extract<23:16>(v3479)
  t458 = extract<15:8>(v3479)
  t459 = extract<31:0>(v3498)
  t460 = (v3528 & 0x1fffff)
  t461 = (v3507 & 0x1fffff)
  t462 = (v3555 >> 0x15)
  t463 = extract<31:0>(v3604)
  t464 = (v3612 << 0x15)
  t465 = (v3621 | v3547)
  t466 = extract<63:56>(v4365)
  t467 = extract<55:48>(v4365)
  t468 = extract<47:40>(v4365)
  t469 = extract<39:32>(v4365)
  t470 = extract<31:24>(v4365)
  t471 = extract<23:16>(v4365)
  t472 = extract<15:8>(v4365)
  t473 = extract<31:24>(v3629)
  t474 = extract<23:16>(v3629)
  t475 = extract<15:8>(v3629)
  t476 = extract<7:0>(v3629)
  t477 = (v4469 - v4476)
  t478 = (extract<31:0>(v4495) & extract<31:0>(v4407))
  t479 = extract<63:56>(v4540)
  t480 = extract<55:48>(v4540)
  t481 = extract<47:40>(v4540)
  t482 = extract<39:32>(v4540)
  t483 = extract<31:24>(v4539)
  t484 = extract<23:16>(v4539)
  t485 = extract<15:8>(v4539)
  t486 = extract<63:56>(v4841)
  t487 = extract<55:48>(v4841)
  t488 = extract<47:40>(v4841)
  t489 = extract<39:32>(v4841)
  t490 = (extract<31:0>(v4854) & 0x1)
  t491 = extract<63:56>(v4912)
  t492 = extract<55:48>(v4912)
  t493 = extract<47:40>(v4912)
  t494 = extract<39:32>(v4912)
  t495 = extract<31:24>(v4911)
  t496 = extract<23:16>(v4911)
  t497 = extract<15:8>(v4911)
  t498 = extract<63:56>(v4941)
  t499 = extract<55:48>(v4941)
  t500 = extract<47:40>(v4941)
  t501 = extract<39:32>(v4941)
  t502 = extract<31:24>(v4941)
  t503 = extract<23:16>(v4941)
  t504 = extract<15:8>(v4941)
  t505 = ((v6041 == 1) ? 0x1 : 0x0)
  t506 = zext<?>(v6092)
  t507 = extract<63:56>(v6219)
  t508 = extract<55:48>(v6219)
  t509 = extract<47:40>(v6219)
  t510 = extract<39:32>(v6219)
  t511 = extract<31:24>(v6219)
  t512 = extract<23:16>(v6219)
  t513 = extract<15:8>(v6219)
  t514 = extract<31:0>(v3119)
  t515 = extract<63:56>(v6259)
  t516 = extract<55:48>(v6259)
  t517 = extract<47:40>(v6259)
  t518 = extract<39:32>(v6259)
  t519 = extract<31:24>(v6259)
  t520 = extract<23:16>(v6259)
  t521 = extract<15:8>(v6259)
  t522 = extract<63:56>(v6284)
  t523 = extract<55:48>(v6284)
  t524 = extract<47:40>(v6284)
  t525 = extract<39:32>(v6284)
  t526 = extract<31:24>(v6284)
  t527 = extract<23:16>(v6284)
  t528 = extract<15:8>(v6284)
  t529 = extract<63:56>(v7014)
  t530 = extract<55:48>(v7014)
  t531 = extract<47:40>(v7014)
  t532 = extract<39:32>(v7014)
  t533 = extract<31:24>(v7014)
  t534 = extract<23:16>(v7014)
  t535 = extract<15:8>(v7014)
  t536 = extract<63:56>(v6748)
  t537 = extract<55:48>(v6748)
  t538 = extract<47:40>(v6748)
  t539 = extract<39:32>(v6748)
  t540 = extract<31:24>(v6748)
  t541 = extract<23:16>(v6748)
  t542 = extract<15:8>(v6748)
  t543 = extract<63:56>(v7123)
  t544 = extract<55:48>(v7123)
  t545 = extract<47:40>(v7123)
  t546 = extract<39:32>(v7123)
  t547 = extract<31:24>(v7123)
  t548 = extract<23:16>(v7123)
  t549 = extract<15:8>(v7123)
  t550 = extract<63:56>(v7156)
  t551 = extract<55:48>(v7156)
  t552 = extract<47:40>(v7156)
  t553 = extract<39:32>(v7156)
  t554 = extract<31:24>(v7156)
  t555 = extract<23:16>(v7156)
  t556 = extract<15:8>(v7156)
  t557 = extract<63:56>(v7325)
  t558 = extract<55:48>(v7325)
  t559 = extract<47:40>(v7325)
  t560 = extract<39:32>(v7325)
  t561 = extract<31:24>(v7325)
  t562 = extract<23:16>(v7325)
  t563 = extract<15:8>(v7325)
  t564 = extract<63:56>(v7360)
  t565 = extract<55:48>(v7360)
  t566 = extract<47:40>(v7360)
  t567 = extract<39:32>(v7360)
  t568 = extract<31:24>(v7360)
  t569 = extract<23:16>(v7360)
  t570 = extract<15:8>(v7360)
  t571 = extract<63:56>(v7628)
  t572 = extract<55:48>(v7628)
  t573 = extract<47:40>(v7628)
  t574 = extract<39:32>(v7628)
  t575 = extract<31:24>(v7628)
  t576 = extract<23:16>(v7628)
  t577 = extract<15:8>(v7628)
  t578 = extract<63:56>(v7785)
  t579 = extract<55:48>(v7785)
  t580 = extract<47:40>(v7785)
  t581 = extract<39:32>(v7785)
  t582 = extract<31:24>(v7785)
  t583 = extract<23:16>(v7785)
  t584 = extract<15:8>(v7785)
  t585 = extract<63:56>(v7855)
  t586 = extract<55:48>(v7855)
  t587 = extract<47:40>(v7855)
  t588 = extract<39:32>(v7855)
  t589 = extract<31:24>(v7855)
  t590 = extract<23:16>(v7855)
  t591 = extract<15:8>(v7855)
  t592 = extract<63:56>(v8043)
  t593 = extract<55:48>(v8043)
  t594 = extract<47:40>(v8043)
  t595 = extract<39:32>(v8043)
  t596 = extract<31:24>(v8043)
  t597 = extract<23:16>(v8043)
  t598 = extract<15:8>(v8043)
  t599 = extract<63:56>(v8019)
  t600 = extract<55:48>(v8019)
  t601 = extract<47:40>(v8019)
  t602 = extract<39:32>(v8019)
  t603 = extract<31:24>(v8019)
  t604 = extract<23:16>(v8019)
  t605 = extract<15:8>(v8019)
  t606 = extract<63:56>(v8027)
  t607 = extract<55:48>(v8027)
  t608 = extract<47:40>(v8027)
  t609 = extract<39:32>(v8027)
  t610 = extract<31:24>(v8027)
  t611 = extract<23:16>(v8027)
  t612 = extract<15:8>(v8027)
  t613 = extract<63:56>(v8059)
  t614 = extract<55:48>(v8059)
  t615 = extract<47:40>(v8059)
  t616 = extract<39:32>(v8059)
  t617 = extract<31:24>(v8059)
  t618 = extract<23:16>(v8059)
  t619 = extract<15:8>(v8059)
  t620 = extract<63:56>(v8057)
  t621 = extract<55:48>(v8057)
  t622 = extract<47:40>(v8057)
  t623 = extract<39:32>(v8057)
  t624 = extract<31:24>(v8057)
  t625 = extract<23:16>(v8057)
  t626 = extract<15:8>(v8057)
  t627 = extract<63:56>(-(v8314))
  t628 = extract<55:48>(-(v8314))
  t629 = extract<47:40>(-(v8314))
  t630 = extract<39:32>(-(v8314))
  t631 = extract<31:24>(-(v8314))
  t632 = extract<23:16>(-(v8314))
  t633 = extract<15:8>(-(v8314))
  t634 = -(v8314)
  t635 = (v8373 - 0x40)
  t636 = (v8373 - 0x320)
  t637 = extract<63:56>(v8354)
  t638 = extract<55:48>(v8354)
  t639 = extract<47:40>(v8354)
  t640 = extract<39:32>(v8354)
  t641 = extract<31:24>(v8354)
  t642 = extract<23:16>(v8354)
  t643 = extract<15:8>(v8354)
  t644 = extract<63:56>(v8373)
  t645 = extract<55:48>(v8373)
  t646 = extract<47:40>(v8373)
  t647 = extract<39:32>(v8373)
  t648 = extract<31:24>(v8373)
  t649 = extract<23:16>(v8373)
  t650 = extract<15:8>(v8373)
  t651 = extract<63:56>(v8381)
  t652 = extract<55:48>(v8381)
  t653 = extract<47:40>(v8381)
  t654 = extract<39:32>(v8381)
  t655 = extract<31:24>(v8381)
  t656 = extract<23:16>(v8381)
  t657 = extract<15:8>(v8381)
  t658 = extract<63:56>(v8402)
  t659 = extract<55:48>(v8402)
  t660 = extract<47:40>(v8402)
  t661 = extract<39:32>(v8402)
  t662 = extract<31:24>(v8402)
  t663 = extract<23:16>(v8402)
  t664 = extract<15:8>(v8402)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1412d7aca: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140555bc5: mov rbp, rsp
    rbp = v2796;

    // 0x140555bcf: mov r14, qword ptr [r12 + 0x100]
    r14 = v2055;

    // 0x140555bd7: mov r15, qword ptr [r12 + 0x1a8]
    r15 = v2757;

    // 0x140555be5: mov ecx, r14d
    rcx = t1;

    // 0x140555be8: and ecx, r8d
    rcx = t2;

    // 0x140555beb: lea esi, [r14 + 0x1c]
    rsi = t3;

    // 0x140555bef: and esi, r8d
    rsi = t4;

    // 0x140555bf2: mov rdi, r14
    rdi = v2818;

    // 0x140555bf9: shr rdi, 0x1c
    rdi = t5;

    // 0x140555bfd: mov edx, edi
    rdx = t6;

    // 0x140555bff: and edx, r8d
    rdx = t7;

    // 0x140555c04: mov ecx, edi
    rcx = t8;

    // 0x140555c06: adc ecx, 0
    rcx = t9;

    // 0x140555c09: mov ebx, ecx
    rbx = t9;

    // 0x140555c0b: and ebx, r8d
    rbx = t10;

    // 0x140555c0e: shl rcx, 0x1c
    rcx = t11;

    // 0x140555c12: or rsi, rcx
    rsi = t12;

    // 0x140555c15: shr r14, 0x38
    r14 = t13;

    // 0x140555c1b: mov ecx, r14d
    rcx = t14;

    // 0x140555c1e: adc cl, 0
    rcx = t15;

    // 0x140555c21: movzx ecx, cl
    rcx = t16;

    // 0x140555c24: shl rcx, 0x38
    rcx = t17;

    // 0x140555c32: and rsi, rax
    rsi = t18;

    // 0x140555c35: or rsi, rcx
    rsi = t19;

    // 0x140555c4a: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x140555c60: mov rdx, rcx
    rdx = v3006;

    // 0x140555c63: sub rdx, rsi
    rdx = t20;

    // 0x140555c66: imul rdx, rbx
    rdx = v3010;

    // 0x140555c78: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140555c83: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140555c8c: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140555ca4: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x140555cad: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x140555cb9: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x140555cc8: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x140555ce6: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x140555d01: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x140555d0d: mov rax, qword ptr [r12 + 0x1a0]
    rax = v2742;

    // 0x140555d27: mov rax, r9
    rax = v3024;

    // 0x140555d76: mov rax, qword ptr [rbp - 0x40]
    rax = v2818;

    // 0x140555d7a: lea r10d, [rax + 0x20]
    r10 = t21;

    // 0x140555d83: and r10d, eax
    r10 = t22;

    // 0x140555d8c: setb al
    rax = t23;

    // 0x140555d8f: add edi, eax
    rdi = t24;

    // 0x140555d91: mov rdx, rdi
    rdx = v3392;

    // 0x140555d94: shl rdx, 0x1c
    rdx = t25;

    // 0x140555d98: or r10, rdx
    r10 = t26;

    // 0x140555da1: sete dl
    rdx = t27;

    // 0x140555da4: and al, dl
    rax = t28;

    // 0x140555da6: add al, r14b
    rax = t29;

    // 0x140555da9: movzx eax, al
    rax = t30;

    // 0x140555dac: shl rax, 0x38
    rax = t31;

    // 0x140555dba: and r10, rdx
    r10 = t32;

    // 0x140555dbd: or r10, rax
    r10 = t33;

    // 0x140555dc0: mov rax, rcx
    rax = v3006;

    // 0x140555dc3: sub rax, r10
    rax = t34;

    // 0x140555dc6: mov rsi, rbx
    rsi = v2991;

    // 0x140555dc9: imul rax, rbx
    rax = v3469;

    // 0x140555dd8: mov rbx, qword ptr [rbp - 0x88]
    rbx = v3054;

    // 0x140555de1: lea eax, [r8 + rbx]
    rax = t35;

    // 0x140555de5: mov edi, eax
    rdi = t35;

    // 0x140555de7: sub eax, edx
    rax = t35;

    // 0x140555de9: sub eax, edx
    rax = t35;

    // 0x140555deb: mov r11d, ebx
    r11 = t36;

    // 0x140555dee: and r11d, r9d
    r11 = t37;

    // 0x140555df1: and edi, r9d
    rdi = t38;

    // 0x140555df4: and eax, r9d
    rax = t39;

    // 0x140555df7: mov r9d, ebx
    r9 = t40;

    // 0x140555dfa: shr r9d, 0x15
    r9 = t41;

    // 0x140555e0e: adc r8w, r9w
    r8 = t42;

    // 0x140555e12: sub r8d, edx
    r8 = t43;

    // 0x140555e15: shl r8d, 0x15
    r8 = t44;

    // 0x140555e19: or r8d, eax
    r8 = t45;

    // 0x140555e29: mov rax, rcx
    rax = v3006;

    // 0x140555e2c: mov r12, qword ptr [rbp - 0x70]
    r12 = v3145;

    // 0x140555e30: sub rax, r12
    rax = t46;

    // 0x140555e33: mov rdi, rax
    rdi = v3650;

    // 0x140555e36: sub rdi, rbx
    rdi = t47;

    // 0x140555e43: add rdx, rdi
    rdx = t48;

    // 0x140555e46: mov rdi, rdx
    rdi = v3670;

    // 0x140555e49: imul rdi, rsi
    rdi = v3678;

    // 0x140555e4d: mov r9, rsi
    r9 = v3477;

    // 0x140555e63: mov r13, rsi
    r13 = v3703;

    // 0x140555e76: sub r11, rdi
    r11 = t49;

    // 0x140555e83: add r14, r11
    r14 = t50;

    // 0x140555e86: imul r14, rsi
    r14 = v3734;

    // 0x140555e9d: sub rdx, rdi
    rdx = t51;

    // 0x140555ea0: mov r11, r12
    r11 = v3648;

    // 0x140555ea3: add rbx, r12
    rbx = t52;

    // 0x140555ea6: add rbx, rdi
    rbx = t53;

    // 0x140555ea9: sub rdx, r14
    rdx = t54;

    // 0x140555eac: add rbx, r14
    rbx = t55;

    // 0x140555eb7: add rbx, rdx
    rbx = v3799;

    // 0x140555ec7: sub rax, r12
    rax = t56;

    // 0x140555ed4: add rdx, rax
    rdx = t57;

    // 0x140555ed7: add r12, r11
    r12 = t58;

    // 0x140555eda: mov rdi, r9
    rdi = v3684;

    // 0x140555ee1: imul rdx, r9
    rdx = v3849;

    // 0x140555ee5: add r12, rdx
    r12 = t59;

    // 0x140555ef5: mov r14, qword ptr [rbp - 0x38]
    r14 = v3093;

    // 0x140555f0c: mov rcx, rax
    rcx = v3919;

    // 0x140555f0f: imul rcx, rdi
    rcx = v3927;

    // 0x140555f40: imul r11, r13
    r11 = v3960;

    // 0x140555f4e: add r9, rax
    r9 = v4015;

    // 0x140555f93: imul rdx, r13
    rdx = v4074;

    // 0x140555fa8: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2818;

    // 0x140555fac: mov r14, rdx
    r14 = v4125;

    // 0x140555faf: xor r14, r11
    r14 = t60;

    // 0x140555fb2: imul r14, r11
    r14 = t61;

    // 0x140555fb6: mov rcx, r14
    rcx = v4136;

    // 0x140555fb9: shr rcx, 0x3c
    rcx = t62;

    // 0x140555fbd: mov rdi, r14
    rdi = v4136;

    // 0x140555fc0: shr rdi, 0x20
    rdi = t63;

    // 0x140555fc4: shr rdi, cl
    rdi = t64;

    // 0x140555fd1: mov rax, rdx
    rax = v4125;

    // 0x140555fd4: xor rax, r13
    rax = t65;

    // 0x140555fd7: imul rax, r13
    rax = t66;

    // 0x140555fdb: mov rcx, rax
    rcx = v4176;

    // 0x140555fde: shr rcx, 0x3c
    rcx = t67;

    // 0x140555fe2: mov rsi, rax
    rsi = v4176;

    // 0x140555fe5: shr rsi, 0x20
    rsi = t68;

    // 0x140555fe9: shr rsi, cl
    rsi = t69;

    // 0x140555fec: xor rdi, r14
    rdi = t70;

    // 0x140555fef: imul rdi, r11
    rdi = t71;

    // 0x140555ff3: xor rsi, rax
    rsi = t72;

    // 0x140555ff6: imul rsi, r13
    rsi = t73;

    // 0x140556004: mov r13, rdx
    r13 = v4125;

    // 0x140556007: mov r14, rdx
    r14 = v4125;

    // 0x14055600a: xor r14, rax
    r14 = t74;

    // 0x14055600d: imul r14, rax
    r14 = t75;

    // 0x140556011: mov rcx, r14
    rcx = v4240;

    // 0x140556014: shr rcx, 0x3c
    rcx = t76;

    // 0x140556018: mov rdx, r14
    rdx = v4240;

    // 0x14055601b: shr rdx, 0x20
    rdx = t77;

    // 0x14055601f: shr rdx, cl
    rdx = t78;

    // 0x140556022: xor rdx, r14
    rdx = t79;

    // 0x140556025: imul rdx, rax
    rdx = t80;

    // 0x140556029: xor rdx, rsi
    rdx = t81;

    // 0x140556036: mov r14, r13
    r14 = v4229;

    // 0x140556039: mov r11, r13
    r11 = v4229;

    // 0x14055603c: xor r14, rax
    r14 = t82;

    // 0x14055603f: imul r14, rax
    r14 = t83;

    // 0x140556043: mov rcx, r14
    rcx = v4300;

    // 0x140556046: shr rcx, 0x3c
    rcx = t84;

    // 0x14055604a: mov r13, r14
    r13 = v4300;

    // 0x14055604d: shr r13, 0x20
    r13 = t85;

    // 0x140556051: shr r13, cl
    r13 = t86;

    // 0x14055605e: xor rcx, rdx
    rcx = t87;

    // 0x140556061: xor r13, r14
    r13 = t88;

    // 0x140556064: imul r13, rax
    r13 = t89;

    // 0x140556068: xor r13, rsi
    r13 = t90;

    // 0x140556075: xor rax, r13
    rax = t91;

    // 0x140556078: xor rdi, rsi
    rdi = t92;

    // 0x140556089: add r14, rdi
    r14 = t93;

    // 0x14055608e: or rax, rcx
    rax = t94;

    // 0x140556091: sete dil
    rdi = t95;

    // 0x14055609f: mov rax, r11
    rax = v4291;

    // 0x1405560a2: xor rax, rdx
    rax = t96;

    // 0x1405560a5: imul rax, rdx
    rax = t97;

    // 0x1405560a9: mov rcx, rax
    rcx = v4420;

    // 0x1405560ac: shr rcx, 0x3c
    rcx = t98;

    // 0x1405560b0: mov r13, rax
    r13 = v4420;

    // 0x1405560b3: shr r13, 0x20
    r13 = t99;

    // 0x1405560b7: shr r13, cl
    r13 = t100;

    // 0x1405560ba: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3479;

    // 0x1405560c2: xor r13, rax
    r13 = t101;

    // 0x1405560c5: imul r13, rdx
    r13 = t102;

    // 0x1405560c9: xor r13, rsi
    r13 = t103;

    // 0x1405560db: sete cl
    rcx = t104;

    // 0x1405560de: mov r8, rcx
    r8 = v4493;

    // 0x1405560eb: mov r15, qword ptr [rbp - 0x18]
    r15 = v3080;

    // 0x1405560ef: mov rdx, r15
    rdx = v4499;

    // 0x1405560f2: xor rdx, rax
    rdx = t105;

    // 0x1405560f5: imul rdx, rax
    rdx = t106;

    // 0x1405560f9: mov rcx, rdx
    rcx = v4510;

    // 0x1405560fc: shr rcx, 0x3c
    rcx = t107;

    // 0x140556100: mov rsi, rdx
    rsi = v4510;

    // 0x140556103: shr rsi, 0x20
    rsi = t108;

    // 0x140556107: shr rsi, cl
    rsi = t109;

    // 0x14055610a: and r8d, edi
    r8 = t110;

    // 0x14055610d: mov r11, r8
    r11 = v4540;

    // 0x140556114: xor rsi, rdx
    rsi = t111;

    // 0x140556117: imul rsi, rax
    rsi = t112;

    // 0x140556125: mov rdi, r15
    rdi = v4499;

    // 0x140556128: xor rdi, rdx
    rdi = t113;

    // 0x14055612b: imul rdi, rdx
    rdi = t114;

    // 0x14055612f: mov rcx, rdi
    rcx = v4582;

    // 0x140556132: shr rcx, 0x3c
    rcx = t115;

    // 0x140556136: mov rax, rdi
    rax = v4582;

    // 0x140556139: shr rax, 0x20
    rax = t116;

    // 0x14055613d: shr rax, cl
    rax = t117;

    // 0x140556140: xor rax, rdi
    rax = t118;

    // 0x140556143: imul rax, rdx
    rax = t119;

    // 0x140556147: xor rsi, rax
    rsi = t120;

    // 0x140556154: xor rdx, rsi
    rdx = t121;

    // 0x140556161: mov r8, r15
    r8 = v4499;

    // 0x140556164: xor r8, rdi
    r8 = t122;

    // 0x140556167: imul r8, rdi
    r8 = t123;

    // 0x14055616b: mov rcx, r8
    rcx = v4649;

    // 0x14055616e: shr rcx, 0x3c
    rcx = t124;

    // 0x140556172: mov rsi, r8
    rsi = v4649;

    // 0x140556175: shr rsi, 0x20
    rsi = t125;

    // 0x140556179: shr rsi, cl
    rsi = t126;

    // 0x14055617c: xor rsi, r8
    rsi = t127;

    // 0x14055617f: imul rsi, rdi
    rsi = t128;

    // 0x140556183: xor rsi, rax
    rsi = t129;

    // 0x140556190: mov r8, r15
    r8 = v4499;

    // 0x140556193: xor r8, rdi
    r8 = t130;

    // 0x140556196: imul r8, rdi
    r8 = t131;

    // 0x14055619a: mov rcx, r8
    rcx = v4707;

    // 0x14055619d: shr rcx, 0x3c
    rcx = t132;

    // 0x1405561a1: mov r10, r8
    r10 = v4707;

    // 0x1405561a4: shr r10, 0x20
    r10 = t133;

    // 0x1405561a8: shr r10, cl
    r10 = t134;

    // 0x1405561b5: xor rcx, rsi
    rcx = t135;

    // 0x1405561b8: or rcx, rdx
    rcx = t136;

    // 0x1405561bb: xor r10, r8
    r10 = t137;

    // 0x1405561be: imul r10, rdi
    r10 = t138;

    // 0x1405561c2: xor r10, rax
    r10 = t139;

    // 0x1405561cf: xor rsi, r10
    rsi = t140;

    // 0x1405561d2: imul r14, r11
    r14 = t141;

    // 0x1405561d6: mov r13, qword ptr [rbp - 0x58]
    r13 = v2820;

    // 0x1405561dd: mov r11, qword ptr [rbp - 0x28]
    r11 = v3684;

    // 0x1405561f2: sub rdx, r14
    rdx = t142;

    // 0x1405561f5: imul rdx, rdi
    rdx = v4809;

    // 0x1405561fb: or rsi, rcx
    rsi = t143;

    // 0x140556216: mov ecx, dword ptr [rcx + r12]
    rcx = t45;

    // 0x140556221: sete dil
    rdi = t144;

    // 0x14055622f: mov r10, r15
    r10 = v4499;

    // 0x140556232: xor r10, rsi
    r10 = t145;

    // 0x140556235: imul r10, rsi
    r10 = t146;

    // 0x140556239: mov rcx, r10
    rcx = v4867;

    // 0x14055623c: shr rcx, 0x3c
    rcx = t147;

    // 0x140556240: mov r8, r10
    r8 = v4867;

    // 0x140556243: shr r8, 0x20
    r8 = t148;

    // 0x140556247: shr r8, cl
    r8 = t149;

    // 0x140556254: mov r15, qword ptr [rbp - 0x60]
    r15 = v4104;

    // 0x14055625c: and edi, r11d
    rdi = t150;

    // 0x140556263: xor r8, r10
    r8 = t151;

    // 0x140556266: imul r8, rsi
    r8 = t152;

    // 0x14055626a: xor r8, rax
    r8 = t153;

    // 0x140556271: add rdx, r14
    rdx = t154;

    // 0x140556274: mov rcx, r8
    rcx = v4941;

    // 0x140556277: sub rcx, rdx
    rcx = t155;

    // 0x140556284: add rax, rcx
    rax = t156;

    // 0x140556287: imul rax, rdi
    rax = t157;

    // 0x14055628b: add rax, rdx
    rax = t158;

    // 0x140556298: mov rdi, rbx
    rdi = v4837;

    // 0x14055629b: xor rdi, rsi
    rdi = v4999;

    // 0x1405562a2: mov rcx, rdi
    rcx = v5010;

    // 0x1405562a9: mov rdx, rdi
    rdx = v5010;

    // 0x1405562bd: mov r9, rbx
    r9 = v4837;

    // 0x1405562c0: xor r9, r8
    r9 = v5039;

    // 0x1405562c7: mov rcx, r9
    rcx = v5050;

    // 0x1405562ce: mov r10, r9
    r10 = v5050;

    // 0x140556300: mov r10, rbx
    r10 = v4837;

    // 0x140556303: mov r8, rbx
    r8 = v4837;

    // 0x140556306: xor r8, rdi
    r8 = v5117;

    // 0x14055630d: mov rcx, r8
    rcx = v5130;

    // 0x140556314: mov r9, r8
    r9 = v5130;

    // 0x140556335: mov r14, qword ptr [rbp - 0x30]
    r14 = v3705;

    // 0x14055633c: mov r11, r13
    r11 = v4783;

    // 0x14055634c: sub rbx, rax
    rbx = t159;

    // 0x14055635a: imul rbx, rdi
    rbx = v5201;

    // 0x14055636f: mov r8, r10
    r8 = v5119;

    // 0x140556376: xor r8, rdi
    r8 = v5235;

    // 0x14055637d: mov rcx, r8
    rcx = v5257;

    // 0x140556384: mov r9, r8
    r9 = v5257;

    // 0x1405563ae: mov r9, rdi
    r9 = v5328;

    // 0x1405563bb: mov r8, r10
    r8 = v5119;

    // 0x1405563be: xor r8, rdi
    r8 = v5332;

    // 0x1405563c5: mov rcx, r8
    rcx = v5343;

    // 0x1405563cc: mov r10, r8
    r10 = v5343;

    // 0x1405563dd: mov r15, r9
    r15 = v5374;

    // 0x1405563f5: mov rcx, r10
    rcx = v5405;

    // 0x1405563f8: sub rcx, rax
    rcx = t160;

    // 0x1405563fb: sub rcx, rbx
    rcx = t161;

    // 0x140556408: add rdi, rcx
    rdi = t162;

    // 0x14055640b: mov rcx, qword ptr [rbp - 8]
    rcx = v3763;

    // 0x14055641e: mov r14, qword ptr [rbp - 0x10]
    r14 = v3184;

    // 0x140556422: mov r8, r14
    r8 = v5464;

    // 0x14055642c: mov rcx, r8
    rcx = v5475;

    // 0x140556433: mov r10, r8
    r10 = v5475;

    // 0x140556447: mov r11, r14
    r11 = v5464;

    // 0x14055644a: mov r12, r14
    r12 = v5464;

    // 0x140556454: mov rcx, r11
    rcx = v5517;

    // 0x14055645b: mov r14, r11
    r14 = v5517;

    // 0x14055648d: mov r9, r12
    r9 = v5508;

    // 0x140556497: mov rcx, r9
    rcx = v5595;

    // 0x14055649e: mov r11, r9
    r11 = v5595;

    // 0x1405564c9: mov r11, r12
    r11 = v5508;

    // 0x1405564d3: mov rcx, r11
    rcx = v5662;

    // 0x1405564da: mov r14, r11
    r14 = v5662;

    // 0x140556502: lea r11, [rbx + rdi]
    r11 = v5222;

    // 0x140556506: add r11, rax
    r11 = t163;

    // 0x140556513: sub r15, r11
    r15 = t164;

    // 0x140556531: mov r13, qword ptr [rbp - 0x80]
    r13 = v3171;

    // 0x140556535: mov rsi, r13
    rsi = v5777;

    // 0x140556538: xor rsi, r9
    rsi = t165;

    // 0x14055653b: imul rsi, r9
    rsi = t166;

    // 0x14055653f: mov rcx, rsi
    rcx = v5788;

    // 0x140556542: shr rcx, 0x3c
    rcx = t167;

    // 0x140556546: mov r8, rsi
    r8 = v5788;

    // 0x140556549: shr r8, 0x20
    r8 = t168;

    // 0x14055654d: shr r8, cl
    r8 = t169;

    // 0x140556550: xor r8, rsi
    r8 = t170;

    // 0x14055655d: mov r12, r13
    r12 = v5777;

    // 0x140556560: xor r12, r14
    r12 = t171;

    // 0x140556563: imul r12, r14
    r12 = t172;

    // 0x140556567: mov rcx, r12
    rcx = v5835;

    // 0x14055656a: shr rcx, 0x3c
    rcx = t173;

    // 0x14055656e: mov rsi, r12
    rsi = v5835;

    // 0x140556571: shr rsi, 0x20
    rsi = t174;

    // 0x140556575: shr rsi, cl
    rsi = t175;

    // 0x140556578: imul r8, r9
    r8 = t176;

    // 0x14055657c: xor rsi, r12
    rsi = t177;

    // 0x14055657f: imul rsi, r14
    rsi = t178;

    // 0x140556583: xor r8, rsi
    r8 = t179;

    // 0x140556590: mov r14, r13
    r14 = v5777;

    // 0x140556593: xor r14, r9
    r14 = t180;

    // 0x140556596: imul r14, r9
    r14 = t181;

    // 0x14055659a: mov rcx, r14
    rcx = v5897;

    // 0x14055659d: shr rcx, 0x3c
    rcx = t182;

    // 0x1405565a1: mov r12, r14
    r12 = v5897;

    // 0x1405565a4: shr r12, 0x20
    r12 = t183;

    // 0x1405565a8: shr r12, cl
    r12 = t184;

    // 0x1405565b5: xor rcx, r8
    rcx = t185;

    // 0x1405565b8: xor r12, r14
    r12 = t186;

    // 0x1405565bb: imul r12, r9
    r12 = t187;

    // 0x1405565bf: xor r12, rsi
    r12 = t188;

    // 0x1405565cc: xor r8, r12
    r8 = t189;

    // 0x1405565cf: or r8, rcx
    r8 = t190;

    // 0x1405565dc: mov r14, r13
    r14 = v5777;

    // 0x1405565df: xor r14, r9
    r14 = t191;

    // 0x1405565e2: imul r14, r9
    r14 = t192;

    // 0x1405565e6: mov rcx, r14
    rcx = v5980;

    // 0x1405565e9: shr rcx, 0x3c
    rcx = t193;

    // 0x1405565ed: mov r12, r14
    r12 = v5980;

    // 0x1405565f0: shr r12, 0x20
    r12 = t194;

    // 0x1405565f4: shr r12, cl
    r12 = t195;

    // 0x1405565f7: xor r12, r14
    r12 = t196;

    // 0x1405565fa: imul r12, r9
    r12 = t197;

    // 0x1405565fe: xor r12, rsi
    r12 = t198;

    // 0x14055660b: xor rcx, r12
    rcx = t199;

    // 0x14055660e: or rcx, r8
    rcx = t200;

    // 0x140556611: sete sil
    rsi = t201;

    // 0x140556615: or sil, dl
    rsi = t201;

    // 0x140556622: mov r8, qword ptr [rbp - 0x10]
    r8 = v3184;

    // 0x14055662d: mov rcx, r8
    rcx = v6063;

    // 0x140556634: mov r9, r8
    r9 = v6063;

    // 0x14055663e: movzx ecx, sil
    rcx = t202;

    // 0x140556645: mov rsi, rcx
    rsi = v6096;

    // 0x14055665a: mov rcx, r9
    rcx = v6127;

    // 0x14055665d: sub rcx, rax
    rcx = t203;

    // 0x140556660: sub rcx, rbx
    rcx = t204;

    // 0x140556663: sub rcx, rdi
    rcx = v6155;

    // 0x140556666: sub rcx, r15
    rcx = v6163;

    // 0x140556673: add rax, rcx
    rax = t205;

    // 0x140556676: add r11, qword ptr [rbp - 0x98]
    r11 = t206;

    // 0x14055667d: add r11, r15
    r11 = v6189;

    // 0x14055668a: add rcx, r11
    rcx = t207;

    // 0x140556691: add rcx, rax
    rcx = v6207;

    // 0x1405566a2: mov r11, qword ptr [rbp - 0x68]
    r11 = v3041;

    // 0x1405566a6: imul rdx, r11
    rdx = t208;

    // 0x1405566aa: mov edi, dword ptr [rbp - 0x90]
    rdi = t209;

    // 0x1405566b0: sub r11, rdi
    r11 = t210;

    // 0x1405566b3: mov rax, qword ptr [rbp - 0x38]
    rax = v4540;

    // 0x1405566b7: imul rax, r11
    rax = t211;

    // 0x1405566bf: add rdi, rax
    rdi = t212;

    // 0x1405566c2: mov rax, qword ptr [rbp - 0x18]
    rax = v4912;

    // 0x1405566c6: or rax, qword ptr [rbp - 0x20]
    rax = t213;

    // 0x1405566ce: sub rdx, rdi
    rdx = t214;

    // 0x1405566d1: imul rdx, rax
    rdx = t215;

    // 0x1405566d5: add rdi, rdx
    rdi = t216;

    // 0x1405566dd: mov rbx, qword ptr [rbp - 0x48]
    rbx = v5119;

    // 0x140556701: mov r9, rbx
    r9 = v6324;

    // 0x140556708: mov r8, rbx
    r8 = v6324;

    // 0x14055670b: mov r13, rbx
    r13 = v6324;

    // 0x14055674e: mov r12, r13
    r12 = v6396;

    // 0x140556751: mov rcx, r13
    rcx = v6396;

    // 0x1405567b4: sub rax, rdi
    rax = t217;

    // 0x1405567b7: add rax, rsi
    rax = t218;

    // 0x1405567ba: add rdx, qword ptr [rbp - 0x50]
    rdx = t219;

    // 0x1405567be: sub r11, rdx
    r11 = t220;

    // 0x1405567c1: mov r10, qword ptr [rbp - 0xb8]
    r10 = v5209;

    // 0x1405567c8: imul rax, r10
    rax = v6667;

    // 0x1405567cc: add rdi, rax
    rdi = t221;

    // 0x1405567cf: sub r11, rax
    r11 = t222;

    // 0x1405567d2: mov r13, qword ptr [rbp - 0x28]
    r13 = v5374;

    // 0x1405567d6: mov rbx, r13
    rbx = v6713;

    // 0x1405567d9: or rbx, qword ptr [rbp - 8]
    rbx = v6096;

    // 0x1405567dd: mov rax, rbx
    rax = v6717;

    // 0x1405567e0: or rax, qword ptr [rbp - 0x30]
    rax = v5749;

    // 0x1405567ec: add r11, rdi
    r11 = v6697;

    // 0x1405567f4: mov r15, r12
    r15 = v6504;

    // 0x14055681d: mov r8, r15
    r8 = v6758;

    // 0x140556824: mov rax, r15
    rax = v6758;

    // 0x140556861: mov r14, r15
    r14 = v6758;

    // 0x140556892: mov rax, qword ptr [rbp - 0x78]
    rax = v2673;

    // 0x140556896: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6219;

    // 0x1405568d5: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4540;

    // 0x1405568d9: imul r11, rcx
    r11 = t223;

    // 0x1405568e7: add rax, r11
    rax = t224;

    // 0x1405568ea: mov r12, qword ptr [rbp - 0x68]
    r12 = v6284;

    // 0x1405568ee: imul rax, r12
    rax = t225;

    // 0x1405568f6: sub r11, rax
    r11 = t226;

    // 0x140556903: add rax, r11
    rax = t227;

    // 0x140556906: imul rax, r10
    rax = v7148;

    // 0x140556911: sub r11, rax
    r11 = t228;

    // 0x14055691e: add rax, r11
    rax = t229;

    // 0x14055692c: sub r11, rax
    r11 = v7171;

    // 0x140556939: add r15, r11
    r15 = t230;

    // 0x14055693c: mov rdi, qword ptr [rbp - 0x30]
    rdi = v5749;

    // 0x140556944: or rdi, r10
    rdi = v6691;

    // 0x14055694b: or rdi, qword ptr [rbp - 0x18]
    rdi = t231;

    // 0x14055694f: or rdi, rbx
    rdi = v7242;

    // 0x140556952: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4841;

    // 0x140556959: mov rbx, rsi
    rbx = v7256;

    // 0x14055695c: imul rbx, rcx
    rbx = t232;

    // 0x140556960: mov rax, qword ptr [rbp - 0x90]
    rax = v3119;

    // 0x140556967: sub rax, rsi
    rax = t233;

    // 0x140556974: imul r14, rbx
    r14 = t234;

    // 0x140556978: add r14, rax
    r14 = t235;

    // 0x14055697b: imul r14, rdi
    r14 = t236;

    // 0x140556989: imul r9, rdi
    r9 = t237;

    // 0x140556997: imul r8, rdi
    r8 = t238;

    // 0x14055699b: or rdi, rcx
    rdi = t239;

    // 0x14055699e: mov rax, qword ptr [rbp - 0x88]
    rax = v3054;

    // 0x1405569a5: sub rax, rdx
    rax = t240;

    // 0x1405569a8: imul rax, rdi
    rax = t241;

    // 0x1405569ac: add rax, rdx
    rax = t242;

    // 0x1405569af: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2673;

    // 0x1405569c1: imul rdx, rbx
    rdx = t243;

    // 0x1405569c5: add rdx, rsi
    rdx = t244;

    // 0x1405569c8: add r14, rdx
    r14 = t245;

    // 0x1405569d2: mov rax, r12
    rax = v7121;

    // 0x1405569d5: mov rbx, r12
    rbx = v7121;

    // 0x1405569d8: mov rdi, rcx
    rdi = v7105;

    // 0x1405569db: or rbx, rcx
    rbx = t246;

    // 0x1405569e8: imul rdx, rcx
    rdx = t247;

    // 0x1405569ec: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v2993;

    // 0x140556a05: add r14, qword ptr [rbp - 0xd0]
    r14 = v3024;

    // 0x140556a28: add rdi, r12
    rdi = v7420;

    // 0x140556a2f: mov r13, qword ptr [rbp - 0x40]
    r13 = v2818;

    // 0x140556a33: mov rax, qword ptr [rbp - 0x80]
    rax = v3171;

    // 0x140556a37: sub rax, r13
    rax = t248;

    // 0x140556a3a: imul rbx, rax
    rbx = t249;

    // 0x140556a3e: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3067;

    // 0x140556a45: sub rcx, r13
    rcx = t250;

    // 0x140556a48: sub rcx, rbx
    rcx = t251;

    // 0x140556a4b: mov r13, r10
    r13 = v6691;

    // 0x140556a4e: imul rcx, r10
    rcx = v7468;

    // 0x140556a52: sub rax, rbx
    rax = t252;

    // 0x140556a55: sub rax, rcx
    rax = t253;

    // 0x140556a58: mov r10, qword ptr [rbp - 0x50]
    r10 = v6726;

    // 0x140556a60: or r10, r13
    r10 = v7476;

    // 0x140556a71: add r13, r12
    r13 = v7420;

    // 0x140556a74: add r14, rdi
    r14 = v7438;

    // 0x140556a77: sub r13, rdi
    r13 = v7517;

    // 0x140556a7e: add r13, r14
    r13 = v7525;

    // 0x140556a81: mov r12, qword ptr [rbp - 0x78]
    r12 = v2673;

    // 0x140556a97: add rdi, r9
    rdi = t254;

    // 0x140556ab4: add rdi, r8
    rdi = t255;

    // 0x140556ac7: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2818;

    // 0x140556acb: lea rdi, [rbx + rsi]
    rdi = t256;

    // 0x140556acf: add rdi, rcx
    rdi = t257;

    // 0x140556ad2: add rax, rdi
    rax = v7620;

    // 0x140556ae7: mov r9, qword ptr [rbp - 0x98]
    r9 = v3028;

    // 0x140556af1: imul r8, qword ptr [rbp - 0x20]
    r8 = v7651;

    // 0x140556af6: mov rax, qword ptr [rbp - 0x70]
    rax = v4365;

    // 0x140556afa: add rax, r9
    rax = t258;

    // 0x140556b1a: add r10, qword ptr [rbp - 0x60]
    r10 = t259;

    // 0x140556b1e: imul r10, qword ptr [rbp - 0x18]
    r10 = t260;

    // 0x140556b23: sub r9, r10
    r9 = t261;

    // 0x140556b30: add rbx, r9
    rbx = t262;

    // 0x140556b33: add rbx, qword ptr [rbp - 0xc0]
    rbx = t263;

    // 0x140556b3f: add r10, r8
    r10 = t264;

    // 0x140556b42: add r10, rbx
    r10 = v7743;

    // 0x140556b4f: sub r8, r10
    r8 = t265;

    // 0x140556b5c: add r9, r10
    r9 = t266;

    // 0x140556b5f: mov rcx, qword ptr [rbp - 8]
    rcx = v6096;

    // 0x140556b67: add r9, r8
    r9 = v7771;

    // 0x140556b8a: add r9, r8
    r9 = v7810;

    // 0x140556b9f: sub r8, rax
    r8 = t267;

    // 0x140556bac: add r9, rax
    r9 = t268;

    // 0x140556bb3: add r9, r8
    r9 = v7843;

    // 0x140556bca: sub r11, r15
    r11 = v7204;

    // 0x140556bd7: add rdi, r11
    rdi = t269;

    // 0x140556bde: add rdx, qword ptr [rbp - 0xa0]
    rdx = t270;

    // 0x140556be5: add rdx, qword ptr [rbp - 0x48]
    rdx = t271;

    // 0x140556be9: add rdx, qword ptr [rbp - 0xb0]
    rdx = t272;

    // 0x140556bf0: add rdx, qword ptr [rbp - 0xa8]
    rdx = v7931;

    // 0x140556bf7: add rdx, r15
    rdx = v7939;

    // 0x140556bfa: add rdx, rdi
    rdx = v7947;

    // 0x140556c07: add rax, rdx
    rax = t273;

    // 0x140556c0a: add rax, qword ptr [rbp - 0x10]
    rax = t274;

    // 0x140556c15: pop rbp
    rbp = v2057;

    // 0x14048329a: mov rsp, r12
    rsp = v7553;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6748;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7325;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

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
    r9 = v7360;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7545;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v7576;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7601;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7628;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0de6: mov rsi, rcx
    rsi = v8007;

    // 0x1401b0df3: mov r8, rcx
    r8 = v8007;

    // 0x1401b0df6: imul r8, rax
    r8 = t275;

    // 0x1401b0dfa: mov r14, r8
    r14 = v8159;

    // 0x1401b0dfd: shr r14, 0x20
    r14 = t276;

    // 0x1401b0e01: mov rcx, r8
    rcx = v8159;

    // 0x1401b0e04: shr rcx, 0x3c
    rcx = t277;

    // 0x1401b0e08: mov r15, r14
    r15 = v8165;

    // 0x1401b0e0b: shr r15, cl
    r15 = t278;

    // 0x1401b0e17: xor r15, r8
    r15 = t279;

    // 0x1401b0e1a: imul r15, rax
    r15 = t280;

    // 0x1401b0e1e: xor r15, rsi
    r15 = t281;

    // 0x1401b0e21: shr r14, cl
    r14 = t282;

    // 0x1401b0e24: xor r14, r8
    r14 = t283;

    // 0x1401b0e27: imul r14, rax
    r14 = t284;

    // 0x1401b0e2b: xor r14, rsi
    r14 = t285;

    // 0x1401b0e38: imul rcx, r14
    rcx = t286;

    // 0x1401b0e46: xor rax, rcx
    rax = t287;

    // 0x1401b0e51: sub r8, rcx
    r8 = v8258;

    // 0x1401b0e5e: imul rcx, r15
    rcx = t288;

    // 0x1401b0e69: neg rcx
    rcx = t289;

    // 0x1401b0e7b: imul rcx, r14
    rcx = t290;

    // 0x1401b0e89: xor r8, rcx
    r8 = t291;

    // 0x1401b0e96: imul rcx, r15
    rcx = t292;

    // 0x1401b0ea1: neg rcx
    rcx = t293;

    // 0x1401b0ea9: lea rdi, [rax + rdx]
    rdi = t294;

    // 0x1401b0eba: imul rcx, r14
    rcx = t295;

    // 0x1401b0ec8: xor r8, rcx
    r8 = t296;

    // 0x1401b0ecb: add r8, qword ptr [rax + rdx + 8]
    r8 = v8366;

    // 0x1401b0ed0: mov rcx, rdi
    rcx = v8354;

    // 0x14027c200: mov rax, rcx
    rax = v8381;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fef20;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272026: xor r8b, r8b
    r8 = t297;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = t298;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t299;
    *(uint8_t*)0x7fff001fee4e = t300;
    *(uint8_t*)0x7fff001fee4d = t301;
    *(uint8_t*)0x7fff001fee4c = t302;
    *(uint8_t*)0x7fff001fee4b = t303;
    *(uint8_t*)0x7fff001fee4a = t304;
    *(uint8_t*)0x7fff001fee49 = t305;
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
    *(uint8_t*)0x7fff001fee77 = t306;
    *(uint8_t*)0x7fff001fee76 = t307;
    *(uint8_t*)0x7fff001fee75 = t308;
    *(uint8_t*)0x7fff001fee74 = t309;
    *(uint8_t*)0x7fff001fee73 = t310;
    *(uint8_t*)0x7fff001fee72 = t311;
    *(uint8_t*)0x7fff001fee71 = t312;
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
    *(uint8_t*)0x7fff001fee97 = t313;
    *(uint8_t*)0x7fff001fee96 = t314;
    *(uint8_t*)0x7fff001fee95 = t315;
    *(uint8_t*)0x7fff001fee94 = t316;
    *(uint8_t*)0x7fff001fee93 = t317;
    *(uint8_t*)0x7fff001fee92 = t318;
    *(uint8_t*)0x7fff001fee91 = t319;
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
    *(uint8_t*)0x7fff001feecf = t320;
    *(uint8_t*)0x7fff001feece = t321;
    *(uint8_t*)0x7fff001feecd = t322;
    *(uint8_t*)0x7fff001feecc = t323;
    *(uint8_t*)0x7fff001feecb = t324;
    *(uint8_t*)0x7fff001feeca = t325;
    *(uint8_t*)0x7fff001feec9 = t326;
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
    *(uint8_t*)0x7fff001fee27 = t327;
    *(uint8_t*)0x7fff001fee26 = t328;
    *(uint8_t*)0x7fff001fee25 = t329;
    *(uint8_t*)0x7fff001fee24 = t330;
    *(uint8_t*)0x7fff001fee23 = t331;
    *(uint8_t*)0x7fff001fee22 = t332;
    *(uint8_t*)0x7fff001fee21 = t333;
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
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t334;
    *(uint8_t*)0x7fff001fef2e = t335;
    *(uint8_t*)0x7fff001fef2d = t336;
    *(uint8_t*)0x7fff001fef2c = t337;
    *(uint8_t*)0x7fff001fef2b = t338;
    *(uint8_t*)0x7fff001fef2a = t339;
    *(uint8_t*)0x7fff001fef29 = t340;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t341;
    *(uint8_t*)0x7fff001fef3e = t342;
    *(uint8_t*)0x7fff001fef3d = t343;
    *(uint8_t*)0x7fff001fef3c = t344;
    *(uint8_t*)0x7fff001fef3b = t345;
    *(uint8_t*)0x7fff001fef3a = t346;
    *(uint8_t*)0x7fff001fef39 = t347;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t348;
    *(uint8_t*)0x7fff001fef46 = t349;
    *(uint8_t*)0x7fff001fef45 = t350;
    *(uint8_t*)0x7fff001fef44 = t351;
    *(uint8_t*)0x7fff001fef43 = t352;
    *(uint8_t*)0x7fff001fef42 = t353;
    *(uint8_t*)0x7fff001fef41 = t354;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t355;
    *(uint8_t*)0x7fff001fef66 = t356;
    *(uint8_t*)0x7fff001fef65 = t357;
    *(uint8_t*)0x7fff001fef64 = t358;
    *(uint8_t*)0x7fff001fef63 = t359;
    *(uint8_t*)0x7fff001fef62 = t360;
    *(uint8_t*)0x7fff001fef61 = t361;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t362;
    *(uint8_t*)0x7fff001fef96 = t363;
    *(uint8_t*)0x7fff001fef95 = t364;
    *(uint8_t*)0x7fff001fef94 = t365;
    *(uint8_t*)0x7fff001fef93 = t366;
    *(uint8_t*)0x7fff001fef92 = t367;
    *(uint8_t*)0x7fff001fef91 = t368;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t369;
    *(uint8_t*)0x7fff001fef9e = t370;
    *(uint8_t*)0x7fff001fef9d = t371;
    *(uint8_t*)0x7fff001fef9c = t372;
    *(uint8_t*)0x7fff001fef9b = t373;
    *(uint8_t*)0x7fff001fef9a = t374;
    *(uint8_t*)0x7fff001fef99 = t375;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t376;
    *(uint8_t*)0x7fff001fefb6 = t377;
    *(uint8_t*)0x7fff001fefb5 = t378;
    *(uint8_t*)0x7fff001fefb4 = t379;
    *(uint8_t*)0x7fff001fefb3 = t380;
    *(uint8_t*)0x7fff001fefb2 = t381;
    *(uint8_t*)0x7fff001fefb1 = t382;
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
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403bf14d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1412d7adb: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1412d7ae9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1412d7afb: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x1412d7b10: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2757;

    // 0x140555bc4: push rbp
    *(uint8_t*)0x7fff001fee37 = t355;
    *(uint8_t*)0x7fff001fee36 = t356;
    *(uint8_t*)0x7fff001fee35 = t357;
    *(uint8_t*)0x7fff001fee34 = t358;
    *(uint8_t*)0x7fff001fee33 = t359;
    *(uint8_t*)0x7fff001fee32 = t360;
    *(uint8_t*)0x7fff001fee31 = t361;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140555be5: mov ecx, r14d
    *(bytes<0>*)<sym> = t383;

    // 0x140555be8: and ecx, r8d
    *(bytes<0>*)<sym> = t384;

    // 0x140555beb: lea esi, [r14 + 0x1c]
    *(bytes<0>*)<sym> = t385;

    // 0x140555bef: and esi, r8d
    *(bytes<0>*)<sym> = t386;

    // 0x140555bf5: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = t387;
    *(uint8_t*)0x7fff001fedf6 = t388;
    *(uint8_t*)0x7fff001fedf5 = t389;
    *(uint8_t*)0x7fff001fedf4 = t390;
    *(uint8_t*)0x7fff001fedf3 = t391;
    *(uint8_t*)0x7fff001fedf2 = t392;
    *(uint8_t*)0x7fff001fedf1 = t393;
    *(uint64_t*)0x7fff001fedf0 = v2818;

    // 0x140555bfd: mov edx, edi
    *(bytes<0>*)<sym> = t394;

    // 0x140555bff: and edx, r8d
    *(bytes<0>*)<sym> = t395;

    // 0x140555c02: cmp esi, ecx
    *(bytes<0>*)<sym> = t396;

    // 0x140555c04: mov ecx, edi
    *(bytes<0>*)<sym> = t394;

    // 0x140555c06: adc ecx, 0
    *(bytes<0>*)<sym> = t397;

    // 0x140555c0b: and ebx, r8d
    *(bytes<0>*)<sym> = t398;

    // 0x140555c19: cmp ebx, edx
    *(bytes<0>*)<sym> = t399;

    // 0x140555c1b: mov ecx, r14d
    *(bytes<0>*)<sym> = t400;

    // 0x140555c21: movzx ecx, cl
    *(bytes<0>*)<sym> = t401;
    *(bytes<0>*)<sym> = t402;

    // 0x140555c44: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x4556d35144f2b1a8;

    // 0x140555c52: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v2993;

    // 0x140555c7c: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0xb6;
    *(uint8_t*)0x7fff001fed9e = 0xfa;
    *(uint8_t*)0x7fff001fed9d = 0x46;
    *(uint8_t*)0x7fff001fed9c = 0x66;
    *(uint8_t*)0x7fff001fed9b = 0xf;
    *(uint8_t*)0x7fff001fed9a = 0x19;
    *(uint8_t*)0x7fff001fed99 = 0x4;
    *(uint64_t*)0x7fff001fed98 = v3028;

    // 0x140555c88: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t403;
    *(uint8_t*)0x7fff001fedce = t404;
    *(uint8_t*)0x7fff001fedcd = t405;
    *(uint8_t*)0x7fff001fedcc = t406;
    *(uint8_t*)0x7fff001fedcb = t407;
    *(uint8_t*)0x7fff001fedca = t408;
    *(uint8_t*)0x7fff001fedc9 = t409;
    *(uint64_t*)0x7fff001fedc8 = v3041;

    // 0x140555c91: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t410;
    *(uint8_t*)0x7fff001fedae = t411;
    *(uint8_t*)0x7fff001fedad = t412;
    *(uint8_t*)0x7fff001fedac = t413;
    *(uint8_t*)0x7fff001fedab = t414;
    *(uint8_t*)0x7fff001fedaa = t415;
    *(uint8_t*)0x7fff001feda9 = t416;
    *(uint64_t*)0x7fff001feda8 = v3054;

    // 0x140555c9d: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x60;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x4;
    *(uint64_t*)0x7fff001fed50 = v3067;

    // 0x140555ca9: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t417;
    *(uint8_t*)0x7fff001fee1e = t418;
    *(uint8_t*)0x7fff001fee1d = t419;
    *(uint8_t*)0x7fff001fee1c = t420;
    *(uint8_t*)0x7fff001fee1b = t421;
    *(uint8_t*)0x7fff001fee1a = t422;
    *(uint8_t*)0x7fff001fee19 = t423;
    *(uint64_t*)0x7fff001fee18 = v3080;

    // 0x140555cb5: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3093;

    // 0x140555cc1: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v3106;

    // 0x140555cd0: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t424;
    *(uint8_t*)0x7fff001feda6 = t425;
    *(uint8_t*)0x7fff001feda5 = t426;
    *(uint8_t*)0x7fff001feda4 = t427;
    *(uint8_t*)0x7fff001feda3 = t428;
    *(uint8_t*)0x7fff001feda2 = t429;
    *(uint8_t*)0x7fff001feda1 = t430;
    *(uint64_t*)0x7fff001feda0 = v3119;

    // 0x140555cdf: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3132;

    // 0x140555cee: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t431;
    *(uint8_t*)0x7fff001fedc6 = t432;
    *(uint8_t*)0x7fff001fedc5 = t433;
    *(uint8_t*)0x7fff001fedc4 = t434;
    *(uint8_t*)0x7fff001fedc3 = t435;
    *(uint8_t*)0x7fff001fedc2 = t436;
    *(uint8_t*)0x7fff001fedc1 = t437;
    *(uint64_t*)0x7fff001fedc0 = v3145;

    // 0x140555cfa: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3158;

    // 0x140555d09: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t438;
    *(uint8_t*)0x7fff001fedb6 = t439;
    *(uint8_t*)0x7fff001fedb5 = t440;
    *(uint8_t*)0x7fff001fedb4 = t441;
    *(uint8_t*)0x7fff001fedb3 = t442;
    *(uint8_t*)0x7fff001fedb2 = t443;
    *(uint8_t*)0x7fff001fedb1 = t444;
    *(uint64_t*)0x7fff001fedb0 = v3171;

    // 0x140555d15: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3184;

    // 0x140555d2a: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3024;

    // 0x140555d31: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x140555d5b: cmp r12d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140555d63: cmp r12d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140555d7a: lea r10d, [rax + 0x20]
    *(bytes<0>*)<sym> = t445;

    // 0x140555d83: and r10d, eax
    *(bytes<0>*)<sym> = t446;

    // 0x140555d88: cmp r10d, 0x20
    *(bytes<0>*)<sym> = t447;

    // 0x140555d8f: add edi, eax
    *(bytes<0>*)<sym> = t448;

    // 0x140555d9b: test edi, 0xfffffff
    *(bytes<0>*)<sym> = t449;

    // 0x140555da9: movzx eax, al
    *(bytes<0>*)<sym> = t450;
    *(bytes<0>*)<sym> = t451;

    // 0x140555dcd: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t452;
    *(uint8_t*)0x7fff001fee16 = t453;
    *(uint8_t*)0x7fff001fee15 = t454;
    *(uint8_t*)0x7fff001fee14 = t455;
    *(uint8_t*)0x7fff001fee13 = t456;
    *(uint8_t*)0x7fff001fee12 = t457;
    *(uint8_t*)0x7fff001fee11 = t458;
    *(uint64_t*)0x7fff001fee10 = v3479;

    // 0x140555de1: lea eax, [r8 + rbx]
    *(bytes<0>*)<sym> = t459;

    // 0x140555deb: mov r11d, ebx
    *(bytes<0>*)<sym> = t459;

    // 0x140555dee: and r11d, r9d
    *(bytes<0>*)<sym> = t460;

    // 0x140555df1: and edi, r9d
    *(bytes<0>*)<sym> = t461;

    // 0x140555df4: and eax, r9d
    *(bytes<0>*)<sym> = t461;

    // 0x140555df7: mov r9d, ebx
    *(bytes<0>*)<sym> = t459;

    // 0x140555dfa: shr r9d, 0x15
    *(bytes<0>*)<sym> = t462;

    // 0x140555e05: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140555e0b: cmp edi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140555e12: sub r8d, edx
    *(bytes<0>*)<sym> = t463;

    // 0x140555e15: shl r8d, 0x15
    *(bytes<0>*)<sym> = t464;

    // 0x140555e19: or r8d, eax
    *(bytes<0>*)<sym> = t465;

    // 0x140555e5c: cmp r15, r11
    *(bytes<0>*)<sym> = 0x38f81e0ee5ec0986;

    // 0x140555e96: cmp r15, r11
    *(bytes<0>*)<sym> = 0xf0fa87c54a6f5a8a;

    // 0x140555eb3: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v3763;

    // 0x140555edd: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v3684;

    // 0x140555f3c: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v3705;

    // 0x140555f5b: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v2820;

    // 0x140555f9a: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v4104;

    // 0x14055607b: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t466;
    *(uint8_t*)0x7fff001fedc6 = t467;
    *(uint8_t*)0x7fff001fedc5 = t468;
    *(uint8_t*)0x7fff001fedc4 = t469;
    *(uint8_t*)0x7fff001fedc3 = t470;
    *(uint8_t*)0x7fff001fedc2 = t471;
    *(uint8_t*)0x7fff001fedc1 = t472;
    *(uint64_t*)0x7fff001fedc0 = v4365;

    // 0x1405560be: mov dword ptr [rcx + r10], r8d
    *(uint8_t*)0x7fff001fed3b = t473;
    *(uint8_t*)0x7fff001fed3a = t474;
    *(uint8_t*)0x7fff001fed39 = t475;
    *(uint8_t*)0x7fff001fed38 = t476;
    *(uint32_t*)0x7fff001fed38 = v3629;

    // 0x1405560d8: cmp r13, rax
    *(bytes<0>*)<sym> = t477;

    // 0x14055610a: and r8d, edi
    *(bytes<0>*)<sym> = t478;

    // 0x140556110: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t479;
    *(uint8_t*)0x7fff001fedfe = t480;
    *(uint8_t*)0x7fff001fedfd = t481;
    *(uint8_t*)0x7fff001fedfc = t482;
    *(uint8_t*)0x7fff001fedfb = t483;
    *(uint8_t*)0x7fff001fedfa = t484;
    *(uint8_t*)0x7fff001fedf9 = t485;
    *(uint64_t*)0x7fff001fedf8 = v4540;

    // 0x1405561e4: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4789;

    // 0x14055621a: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t486;
    *(uint8_t*)0x7fff001fed6e = t487;
    *(uint8_t*)0x7fff001fed6d = t488;
    *(uint8_t*)0x7fff001fed6c = t489;
    *(uint8_t*)0x7fff001fed6b = t473;
    *(uint8_t*)0x7fff001fed6a = t474;
    *(uint8_t*)0x7fff001fed69 = t475;
    *(uint64_t*)0x7fff001fed68 = v4841;

    // 0x140556258: mov qword ptr [rcx + r9], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0xd;
    *(uint64_t*)0x7fff001ff008 = v4898;

    // 0x14055625c: and edi, r11d
    *(bytes<0>*)<sym> = t490;

    // 0x14055625f: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t491;
    *(uint8_t*)0x7fff001fee1e = t492;
    *(uint8_t*)0x7fff001fee1d = t493;
    *(uint8_t*)0x7fff001fee1c = t494;
    *(uint8_t*)0x7fff001fee1b = t495;
    *(uint8_t*)0x7fff001fee1a = t496;
    *(uint8_t*)0x7fff001fee19 = t497;
    *(uint64_t*)0x7fff001fee18 = v4912;

    // 0x14055626d: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t498;
    *(uint8_t*)0x7fff001fedd6 = t499;
    *(uint8_t*)0x7fff001fedd5 = t500;
    *(uint8_t*)0x7fff001fedd4 = t501;
    *(uint8_t*)0x7fff001fedd3 = t502;
    *(uint8_t*)0x7fff001fedd2 = t503;
    *(uint8_t*)0x7fff001fedd1 = t504;
    *(uint64_t*)0x7fff001fedd0 = v4941;

    // 0x140556353: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5209;

    // 0x140556372: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v5119;

    // 0x1405563a7: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x7562d35787cb2973;

    // 0x1405563e0: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5374;

    // 0x1405563ee: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x58;
    *(uint8_t*)0x7fff001fed76 = 0x8d;
    *(uint8_t*)0x7fff001fed75 = 0xed;
    *(uint8_t*)0x7fff001fed74 = 0x9a;
    *(uint8_t*)0x7fff001fed73 = 0xbe;
    *(uint8_t*)0x7fff001fed72 = 0xe1;
    *(uint8_t*)0x7fff001fed71 = 0x3e;
    *(uint64_t*)0x7fff001fed70 = v5405;

    // 0x140556519: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5749;

    // 0x14055663e: movzx ecx, sil
    *(bytes<0>*)<sym> = t505;
    *(bytes<0>*)<sym> = t506;

    // 0x140556648: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6096;

    // 0x140556656: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x73;
    *(uint8_t*)0x7fff001fedde = 0xa3;
    *(uint8_t*)0x7fff001feddd = 0x88;
    *(uint8_t*)0x7fff001feddc = 0xf4;
    *(uint8_t*)0x7fff001feddb = 0xb4;
    *(uint8_t*)0x7fff001fedda = 0x96;
    *(uint8_t*)0x7fff001fedd9 = 0xa7;
    *(uint64_t*)0x7fff001fedd8 = v6127;

    // 0x140556694: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t507;
    *(uint8_t*)0x7fff001fee26 = t508;
    *(uint8_t*)0x7fff001fee25 = t509;
    *(uint8_t*)0x7fff001fee24 = t510;
    *(uint8_t*)0x7fff001fee23 = t511;
    *(uint8_t*)0x7fff001fee22 = t512;
    *(uint8_t*)0x7fff001fee21 = t513;
    *(uint64_t*)0x7fff001fee20 = v6219;

    // 0x1405566aa: mov edi, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t514;

    // 0x1405566bb: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t515;
    *(uint8_t*)0x7fff001fede6 = t516;
    *(uint8_t*)0x7fff001fede5 = t517;
    *(uint8_t*)0x7fff001fede4 = t518;
    *(uint8_t*)0x7fff001fede3 = t519;
    *(uint8_t*)0x7fff001fede2 = t520;
    *(uint8_t*)0x7fff001fede1 = t521;
    *(uint64_t*)0x7fff001fede0 = v6259;

    // 0x1405566ca: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t522;
    *(uint8_t*)0x7fff001fedce = t523;
    *(uint8_t*)0x7fff001fedcd = t524;
    *(uint8_t*)0x7fff001fedcc = t525;
    *(uint8_t*)0x7fff001fedcb = t526;
    *(uint8_t*)0x7fff001fedca = t527;
    *(uint8_t*)0x7fff001fedc9 = t528;
    *(uint64_t*)0x7fff001fedc8 = v6284;

    // 0x14055671b: cmp r12d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140556724: cmp esi, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140556760: cmp eax, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140556767: test r9d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140556778: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140556784: test r8d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405567e4: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6726;

    // 0x140556832: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14055683a: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140556870: test r8d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14055687e: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14055688f: cmp r12d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14055689a: mov qword ptr [rax], rsi
    *(uint8_t*)0x7fff001fee47 = t529;
    *(uint8_t*)0x7fff001fee46 = t530;
    *(uint8_t*)0x7fff001fee45 = t531;
    *(uint8_t*)0x7fff001fee44 = t532;
    *(uint8_t*)0x7fff001fee43 = t533;
    *(uint8_t*)0x7fff001fee42 = t534;
    *(uint8_t*)0x7fff001fee41 = t535;
    *(uint64_t*)0x7fff001fee40 = v7014;

    // 0x14055689d: mov qword ptr [rax + 8], r11
    *(uint8_t*)0x7fff001fee4f = t536;
    *(uint8_t*)0x7fff001fee4e = t537;
    *(uint8_t*)0x7fff001fee4d = t538;
    *(uint8_t*)0x7fff001fee4c = t539;
    *(uint8_t*)0x7fff001fee4b = t540;
    *(uint8_t*)0x7fff001fee4a = t541;
    *(uint8_t*)0x7fff001fee49 = t542;
    *(uint64_t*)0x7fff001fee48 = v6748;

    // 0x1405568f2: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t543;
    *(uint8_t*)0x7fff001fedee = t544;
    *(uint8_t*)0x7fff001feded = t545;
    *(uint8_t*)0x7fff001fedec = t546;
    *(uint8_t*)0x7fff001fedeb = t547;
    *(uint8_t*)0x7fff001fedea = t548;
    *(uint8_t*)0x7fff001fede9 = t549;
    *(uint64_t*)0x7fff001fede8 = v7123;

    // 0x14055690a: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t550;
    *(uint8_t*)0x7fff001fed86 = t551;
    *(uint8_t*)0x7fff001fed85 = t552;
    *(uint8_t*)0x7fff001fed84 = t553;
    *(uint8_t*)0x7fff001fed83 = t554;
    *(uint8_t*)0x7fff001fed82 = t555;
    *(uint8_t*)0x7fff001fed81 = t556;
    *(uint64_t*)0x7fff001fed80 = v7156;

    // 0x140556925: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7189;

    // 0x1405569b3: mov qword ptr [rdi + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t557;
    *(uint8_t*)0x7fff001fee76 = t558;
    *(uint8_t*)0x7fff001fee75 = t559;
    *(uint8_t*)0x7fff001fee74 = t560;
    *(uint8_t*)0x7fff001fee73 = t561;
    *(uint8_t*)0x7fff001fee72 = t562;
    *(uint8_t*)0x7fff001fee71 = t563;
    *(uint64_t*)0x7fff001fee70 = v7325;

    // 0x1405569cb: mov qword ptr [rdi + 0xe8], r14
    *(uint8_t*)0x7fff001fef2f = t564;
    *(uint8_t*)0x7fff001fef2e = t565;
    *(uint8_t*)0x7fff001fef2d = t566;
    *(uint8_t*)0x7fff001fef2c = t567;
    *(uint8_t*)0x7fff001fef2b = t568;
    *(uint8_t*)0x7fff001fef2a = t569;
    *(uint8_t*)0x7fff001fef29 = t570;
    *(uint64_t*)0x7fff001fef28 = v7360;

    // 0x140556a85: mov qword ptr [r12 + 0xf0], r13
    *(uint64_t*)0x7fff001fef30 = v7545;

    // 0x140556aa2: mov qword ptr [r12 + 0x108], rdi
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v7576;

    // 0x140556abf: mov qword ptr [r12 + 0x128], rdi
    *(uint64_t*)0x7fff001fef68 = v7601;

    // 0x140556ad5: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t571;
    *(uint8_t*)0x7fff001fefb6 = t572;
    *(uint8_t*)0x7fff001fefb5 = t573;
    *(uint8_t*)0x7fff001fefb4 = t574;
    *(uint8_t*)0x7fff001fefb3 = t575;
    *(uint8_t*)0x7fff001fefb2 = t576;
    *(uint8_t*)0x7fff001fefb1 = t577;
    *(uint64_t*)0x7fff001fefb0 = v7628;

    // 0x140556b6a: mov qword ptr [r12 + 0x198], r9
    *(uint8_t*)0x7fff001fefdf = t578;
    *(uint8_t*)0x7fff001fefde = t579;
    *(uint8_t*)0x7fff001fefdd = t580;
    *(uint8_t*)0x7fff001fefdc = t581;
    *(uint8_t*)0x7fff001fefdb = t582;
    *(uint8_t*)0x7fff001fefda = t583;
    *(uint8_t*)0x7fff001fefd9 = t584;
    *(uint64_t*)0x7fff001fefd8 = v7785;

    // 0x140556b8d: mov qword ptr [r12 + 0x1a0], r9
    *(uint64_t*)0x7fff001fefe0 = v7812;

    // 0x140556bb6: mov qword ptr [r12 + 0x1a8], r9
    *(uint8_t*)0x7fff001fefef = t585;
    *(uint8_t*)0x7fff001fefee = t586;
    *(uint8_t*)0x7fff001fefed = t587;
    *(uint8_t*)0x7fff001fefec = t588;
    *(uint8_t*)0x7fff001fefeb = t589;
    *(uint8_t*)0x7fff001fefea = t590;
    *(uint8_t*)0x7fff001fefe9 = t591;
    *(uint64_t*)0x7fff001fefe8 = v7855;

    // 0x140556bc2: mov qword ptr [r12 + 0x1b0], rdi
    *(uint64_t*)0x7fff001feff0 = v7874;

    // 0x14048329d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0x32;
    *(uint64_t*)0x7fff001fee38 = 0x1404832a2;

    // 0x1404832aa: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0x32;
    *(uint64_t*)0x7fff001feff8 = 0x1404832ae;

    // 0x1401b0ddb: push r15
    *(uint8_t*)0x7fff001feff7 = t592;
    *(uint8_t*)0x7fff001feff6 = t593;
    *(uint8_t*)0x7fff001feff5 = t594;
    *(uint8_t*)0x7fff001feff4 = t595;
    *(uint8_t*)0x7fff001feff3 = t596;
    *(uint8_t*)0x7fff001feff2 = t597;
    *(uint8_t*)0x7fff001feff1 = t598;
    *(uint64_t*)0x7fff001feff0 = v8043;

    // 0x1401b0ddd: push r14
    *(uint8_t*)0x7fff001fefef = t599;
    *(uint8_t*)0x7fff001fefee = t600;
    *(uint8_t*)0x7fff001fefed = t601;
    *(uint8_t*)0x7fff001fefec = t602;
    *(uint8_t*)0x7fff001fefeb = t603;
    *(uint8_t*)0x7fff001fefea = t604;
    *(uint8_t*)0x7fff001fefe9 = t605;
    *(uint64_t*)0x7fff001fefe8 = v8019;

    // 0x1401b0ddf: push rsi
    *(uint8_t*)0x7fff001fefe7 = t606;
    *(uint8_t*)0x7fff001fefe6 = t607;
    *(uint8_t*)0x7fff001fefe5 = t608;
    *(uint8_t*)0x7fff001fefe4 = t609;
    *(uint8_t*)0x7fff001fefe3 = t610;
    *(uint8_t*)0x7fff001fefe2 = t611;
    *(uint8_t*)0x7fff001fefe1 = t612;
    *(uint64_t*)0x7fff001fefe0 = v8027;

    // 0x1401b0de0: push rdi
    *(uint8_t*)0x7fff001fefdf = t613;
    *(uint8_t*)0x7fff001fefde = t614;
    *(uint8_t*)0x7fff001fefdd = t615;
    *(uint8_t*)0x7fff001fefdc = t616;
    *(uint8_t*)0x7fff001fefdb = t617;
    *(uint8_t*)0x7fff001fefda = t618;
    *(uint8_t*)0x7fff001fefd9 = t619;
    *(uint64_t*)0x7fff001fefd8 = v8059;

    // 0x1401b0de1: push rbx
    *(uint8_t*)0x7fff001fefd7 = t620;
    *(uint8_t*)0x7fff001fefd6 = t621;
    *(uint8_t*)0x7fff001fefd5 = t622;
    *(uint8_t*)0x7fff001fefd4 = t623;
    *(uint8_t*)0x7fff001fefd3 = t624;
    *(uint8_t*)0x7fff001fefd2 = t625;
    *(uint8_t*)0x7fff001fefd1 = t626;
    *(uint64_t*)0x7fff001fefd0 = v8057;

    // 0x1401b0e0e: test rdx, rdx
    *(bytes<0>*)<sym> = v8063;

    // 0x1401b0e6c: lock add qword ptr [r9 + rcx], r8
    *(uint8_t*)0x7cea9d71d4139577 = 0x0;
    *(uint8_t*)0x7cea9d71d4139576 = 0x0;
    *(uint8_t*)0x7cea9d71d4139575 = 0x0;
    *(uint8_t*)0x7cea9d71d4139574 = 0x0;
    *(uint8_t*)0x7cea9d71d4139573 = 0x0;
    *(uint8_t*)0x7cea9d71d4139572 = 0x0;
    *(uint8_t*)0x7cea9d71d4139571 = 0x0;
    *(uint64_t*)0x7cea9d71d4139570 = v8265;

    // 0x1401b0ea4: lock sub qword ptr [r9 + rcx], r8
    *(uint8_t*)0x79439bf2ca1542f = t627;
    *(uint8_t*)0x79439bf2ca1542e = t628;
    *(uint8_t*)0x79439bf2ca1542d = t629;
    *(uint8_t*)0x79439bf2ca1542c = t630;
    *(uint8_t*)0x79439bf2ca1542b = t631;
    *(uint8_t*)0x79439bf2ca1542a = t632;
    *(uint8_t*)0x79439bf2ca15429 = t633;
    *(uint64_t*)0x79439bf2ca15428 = t634;

    // 0x1401b0ed5: call 0x14027c200
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x1b;
    *(uint8_t*)0x7fff001fefa9 = 0xe;
    *(uint64_t*)0x7fff001fefa8 = 0x1401b0eda;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = t635;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = t636;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001fefa7 = t637;
    *(uint8_t*)0x7fff001fefa6 = t638;
    *(uint8_t*)0x7fff001fefa5 = t639;
    *(uint8_t*)0x7fff001fefa4 = t640;
    *(uint8_t*)0x7fff001fefa3 = t641;
    *(uint8_t*)0x7fff001fefa2 = t642;
    *(uint8_t*)0x7fff001fefa1 = t643;
    *(uint64_t*)0x7fff001fefa0 = v8354;

    // 0x14027c341: test byte ptr [rip + 0xaaef8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027c37c: call 0x14027c3c0
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x40;
    *(uint8_t*)0x7fff001fef9a = 0x27;
    *(uint8_t*)0x7fff001fef99 = 0xc3;
    *(uint64_t*)0x7fff001fef98 = 0x14027c381;

    // 0x14027c3c0: push r9
    *(uint8_t*)0x7fff001fef97 = 0x1;
    *(uint8_t*)0x7fff001fef96 = 0x1;
    *(uint8_t*)0x7fff001fef95 = 0x1;
    *(uint8_t*)0x7fff001fef94 = 0x1;
    *(uint8_t*)0x7fff001fef93 = 0x1;
    *(uint8_t*)0x7fff001fef92 = 0x1;
    *(uint8_t*)0x7fff001fef91 = 0x1;
    *(uint64_t*)0x7fff001fef90 = v8406;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fef8f = t644;
    *(uint8_t*)0x7fff001fef8e = t645;
    *(uint8_t*)0x7fff001fef8d = t646;
    *(uint8_t*)0x7fff001fef8c = t647;
    *(uint8_t*)0x7fff001fef8b = t648;
    *(uint8_t*)0x7fff001fef8a = t649;
    *(uint8_t*)0x7fff001fef89 = t650;
    *(uint64_t*)0x7fff001fef88 = v8373;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v8408;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fef7f = t651;
    *(uint8_t*)0x7fff001fef7e = t652;
    *(uint8_t*)0x7fff001fef7d = t653;
    *(uint8_t*)0x7fff001fef7c = t654;
    *(uint8_t*)0x7fff001fef7b = t655;
    *(uint8_t*)0x7fff001fef7a = t656;
    *(uint8_t*)0x7fff001fef79 = t657;
    *(uint64_t*)0x7fff001fef78 = v8381;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fef77 = t658;
    *(uint8_t*)0x7fff001fef76 = t659;
    *(uint8_t*)0x7fff001fef75 = t660;
    *(uint8_t*)0x7fff001fef74 = t661;
    *(uint8_t*)0x7fff001fef73 = t662;
    *(uint8_t*)0x7fff001fef72 = t663;
    *(uint8_t*)0x7fff001fef71 = t664;
    *(uint64_t*)0x7fff001fef70 = v8402;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x14027c3d0: call 0x140272010
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x1;
    *(uint8_t*)0x7fff001fef3b = 0x40;
    *(uint8_t*)0x7fff001fef3a = 0x27;
    *(uint8_t*)0x7fff001fef39 = 0xc3;
    *(uint64_t*)0x7fff001fef38 = 0x14027c3d5;

    // 0x140272010: push rbx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8356;

    // 0x14027202b: mov dword ptr [rsp], eax
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x3;
    *(uint8_t*)0x7fff001fef21 = 0x6;
    *(uint8_t*)0x7fff001fef20 = 0xa9;
    *(uint32_t*)0x7fff001fef20 = 0x306a9;

    // 0x14027202e: mov dword ptr [rsp + 4], ebx
    *(uint8_t*)0x7fff001fef27 = 0x2;
    *(uint8_t*)0x7fff001fef26 = 0x10;
    *(uint8_t*)0x7fff001fef25 = 0x8;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint32_t*)0x7fff001fef24 = 0x2100800;

    // 0x140272032: mov dword ptr [rsp + 8], ecx
    *(uint8_t*)0x7fff001fef2b = 0x7f;
    *(uint8_t*)0x7fff001fef2a = 0xba;
    *(uint8_t*)0x7fff001fef29 = 0xe3;
    *(uint32_t*)0x7fff001fef28 = 0x7fbae3ff;

    // 0x140272036: mov dword ptr [rsp + 0xc], edx
    *(uint8_t*)0x7fff001fef2f = 0xbf;
    *(uint8_t*)0x7fff001fef2e = 0xeb;
    *(uint8_t*)0x7fff001fef2d = 0xfb;
    *(uint8_t*)0x7fff001fef2c = 0xff;
    *(uint32_t*)0x7fff001fef2c = 0xbfebfbff;
```
