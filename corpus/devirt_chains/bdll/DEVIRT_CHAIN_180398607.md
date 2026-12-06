# Devirtualized pseudocode — chain bdll_180398607

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180398607` |
| seed | `0xe7a6571d72e5f698` |
| insns_emulated | `874` |
| expected_insns | `782` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 779 |
| raw mem_writes | 1033 |
| stmts after lifting | 1812 |
| constant-only writes before fold | 1021 |
| constant-only writes after fold  | 1021 |
| byte-stores coalesced | 100 |
| stmts killed by DCE | 451 |
| CSE duplicate RHS avoided | 19 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0x594bbee31dd11ae6
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v2839 - v2833)
    t2 = (v3154 - v2940)
    t3 = (v2837 - v3677)
    t4 = (v3679 - v3706)
    t5 = (v3721 + v3713)
    t6 = (v3739 ^ v3735)
    t7 = (v3741 * v3735)
    t8 = (v3752 >> 0x3c)
    t9 = (v3761 >> 0x20)
   t10 = (v3763 >> (zext<64>(extract<7:0>(v3754)) & 0x3f))
   t11 = (v3706 + v3677)
   t12 = (v3770 ^ v3748)
   t13 = (v3804 * v3735)
   t14 = (v3817 ^ v3815)
   t15 = (v3819 * v3815)
   t16 = (v3830 >> 0x3c)
   t17 = (v3839 >> 0x20)
   t18 = (v3841 >> (zext<64>(extract<7:0>(v3832)) & 0x3f))
   t19 = (v3848 ^ v3826)
   t20 = (v3855 * v3815)
   t21 = (v3862 ^ v3811)
   t22 = (v3875 ^ v3873)
   t23 = (v3877 * v3873)
   t24 = (v3888 >> 0x3c)
   t25 = (v3897 >> 0x20)
   t26 = (v3899 >> (zext<64>(extract<7:0>(v3890)) & 0x3f))
   t27 = (v3913 + v3866)
   t28 = (v3906 ^ v3884)
   t29 = (v3923 * v3873)
   t30 = (v3930 ^ v3811)
   t31 = (v3943 ^ v3941)
   t32 = (v3945 * v3941)
   t33 = (v3956 >> 0x3c)
   t34 = (v3965 >> 0x20)
   t35 = (v3967 >> (zext<64>(extract<7:0>(v3958)) & 0x3f))
   t36 = (v3981 ^ v3934)
   t37 = (v3974 ^ v3952)
   t38 = (v4001 * v3941)
   t39 = (v4008 ^ v3811)
   t40 = (v4019 ^ v4012)
   t41 = (v4021 | v3983)
   t42 = concat(0x0, ((v4051 == 1) ? 0x1 : 0x0))
   t43 = (v4057 ^ v4055)
   t44 = (v4059 * v4055)
   t45 = (v4070 >> 0x3c)
   t46 = (v4079 >> 0x20)
   t47 = (v4081 >> (zext<64>(extract<7:0>(v4072)) & 0x3f))
   t48 = (v4088 ^ v4066)
   t49 = (v4108 * v4055)
   t50 = (v4115 ^ v3811)
   t51 = (v4126 ^ v4119)
   t52 = concat(0x0, ((v4140 == 1) ? 0x1 : 0x0))
   t53 = (v4159 ^ v4157)
   t54 = (v4161 * v4157)
   t55 = (v4172 >> 0x3c)
   t56 = (v4181 >> 0x20)
   t57 = (v4183 >> (zext<64>(extract<7:0>(v4174)) & 0x3f))
   t58 = zext<?>(v4197)
   t59 = (v4190 ^ v4168)
   t60 = (v4218 * v4157)
   t61 = (v4231 ^ v4229)
   t62 = (v4233 * v4229)
   t63 = (v4244 >> 0x3c)
   t64 = (v4253 >> 0x20)
   t65 = (v4255 >> (zext<64>(extract<7:0>(v4246)) & 0x3f))
   t66 = (v4262 ^ v4240)
   t67 = (v4269 * v4229)
   t68 = (v4276 ^ v4225)
   t69 = (v4287 ^ v4280)
   t70 = (v4298 ^ v4296)
   t71 = (v4300 * v4296)
   t72 = (v4311 >> 0x3c)
   t73 = (v4320 >> 0x20)
   t74 = (v4322 >> (zext<64>(extract<7:0>(v4313)) & 0x3f))
   t75 = (v4329 ^ v4307)
   t76 = (v4336 * v4296)
   t77 = (v4343 ^ v4225)
   t78 = (v4356 ^ v4354)
   t79 = (v4358 * v4354)
   t80 = (v4369 >> 0x3c)
   t81 = (v4378 >> 0x20)
   t82 = (v4380 >> (zext<64>(extract<7:0>(v4371)) & 0x3f))
   t83 = (v4394 ^ v4347)
   t84 = (v4396 | v4289)
   t85 = (v4387 ^ v4365)
   t86 = (v4410 * v4354)
   t87 = (v4417 ^ v4225)
   t88 = (v4428 ^ v4421)
   t89 = (v3915 * v4205)
   t90 = (v4463 - v4437)
   t91 = (v4430 | v4403)
   t92 = concat(0x0, ((v4482 == 1) ? 0x1 : 0x0))
   t93 = zext<?>(v4496)
   t94 = (v4519 ^ v4517)
   t95 = (v4521 * v4517)
   t96 = (v4532 >> 0x3c)
   t97 = (v4541 >> 0x20)
   t98 = (v4543 >> (zext<64>(extract<7:0>(v4534)) & 0x3f))
   t99 = (v4550 ^ v4528)
  t100 = (v4557 * v4517)
  t101 = (v4564 ^ v4225)
  t102 = (v4473 + v4437)
  t103 = (v4568 - v4575)
  t104 = (v4591 + v4583)
  t105 = (v4593 * v4504)
  t106 = (v4601 + v4575)
  t107 = (v4837 - v4647)
  t108 = (v5073 - v4647)
  t109 = (v5075 - v4864)
  t110 = (v5131 + v5083)
  t111 = (v5303 + v4647)
  t112 = (v5315 - v5307)
  t113 = (v5549 - v4647)
  t114 = (v5551 - v5305)
  t115 = (v5583 + v5575)
  t116 = (v5307 + v2792)
  t117 = (v5609 + v5601)
  t118 = (v5655 - v5657)
  t119 = zext<?>(v5680)
  t120 = zext<?>(v5688)
  t121 = (v5696 * v5659)
  t122 = -(v5657)
  t123 = (v5702 - v5698)
  t124 = (v5720 + v5698)
  t125 = (v5732 + v5724)
  t126 = (v5659 - v5724)
  t127 = -(v5764)
  t128 = (v5801 - v5799)
  t129 = concat(extract<63:8>(v5756), 0x1)
  t130 = (v5822 | v3983)
  t131 = concat(0xf779ffffebf7f6, ((v4482 == 0) ? 0x1 : 0x0))
  t132 = (v5824 | v4021)
  t133 = concat(0x0, ((v5859 == 0) ? 0x1 : 0x0))
  t134 = zext<?>(v5889)
  t135 = zext<?>(v5898)
  t136 = zext<?>(v5901)
  t137 = zext<?>(v5911)
  t138 = zext<?>(v5928)
  t139 = (v5936 * v5803)
  t140 = (v5943 + v5799)
  t141 = (v5689 * v5970)
  t142 = (v5984 - v5978)
  t143 = (v6000 + v5978)
  t144 = (v5970 - v6004)
  t145 = -(v6040)
  t146 = (v6081 - v6079)
  t147 = (v6091 * v6093)
  t148 = (v6099 * v6093)
  t149 = (v6093 * v6083)
  t150 = (v6079 + v6105)
  t151 = (v6117 - v6109)
  t152 = (v6127 + v6101)
  t153 = (v6105 + v6143)
  t154 = (v6083 - v6147)
  t155 = (v6109 + v6143)
  t156 = (v6171 * v6173)
  t157 = (v6179 - v6163)
  t158 = (v6181 - v6175)
  t159 = (v6175 + v6197)
  t160 = (v6163 + v6201)
  t161 = (v6155 - v6201)
  t162 = (v6175 + v6143)
  t163 = (v6119 - v6219)
  t164 = (v6227 - v6197)
  t165 = concat(extract<63:8>(v6251), 0x4)
  t166 = (v6101 - v6137)
  t167 = (v6454 + v6446)
  t168 = (v6456 * v6173)
  t169 = (v6446 - v6464)
  t170 = (v6476 + v6468)
  t171 = (v6468 - v6486)
  t172 = (v6498 + v6490)
  t173 = (v6520 + v6512)
  t174 = (v6542 + v6534)
  t175 = (v6095 + v2818)
  t176 = (v6556 + v6137)
  t177 = (v6564 + v6464)
  t178 = (v6572 + v6486)
  t179 = (v6612 + v6604)
  t180 = (v6614 + v5636)
  t181 = (v6778 * v6776)
  t182 = (v6784 >> 0x20)
  t183 = (v6793 >> 0x3c)
  t184 = (v6786 >> (zext<64>(extract<7:0>(v6795)) & 0x3f))
  t185 = (v6802 ^ v6780)
  t186 = (v6809 * v6776)
  t187 = (v6816 ^ v6774)
  t188 = (v6827 * v6820)
  t189 = (v6833 ^ v6829)
  t190 = (v6820 * v6850)
  t191 = (v6856 ^ v6852)
  t192 = (v6875 * v6772)
  t193 = extract<127:64>((zext<?>(v6875) * zext<?>(v6772)))
  t194 = extract<63:0>(bvudiv(concat(v6878, v6877), zext<?>(v6664)))
  t195 = extract<63:0>(bvurem(concat(v6878, v6877), zext<?>(v6664)))
  t196 = extract<63:56>(v2059)
  t197 = extract<55:48>(v2059)
  t198 = extract<47:40>(v2059)
  t199 = extract<39:32>(v2059)
  t200 = extract<31:24>(v2059)
  t201 = extract<23:16>(v2059)
  t202 = extract<15:8>(v2059)
  t203 = extract<63:56>(v2050)
  t204 = extract<55:48>(v2050)
  t205 = extract<47:40>(v2050)
  t206 = extract<39:32>(v2050)
  t207 = extract<31:24>(v2050)
  t208 = extract<23:16>(v2050)
  t209 = extract<15:8>(v2050)
  t210 = extract<63:56>(v2056)
  t211 = extract<55:48>(v2056)
  t212 = extract<47:40>(v2056)
  t213 = extract<39:32>(v2056)
  t214 = extract<31:24>(v2056)
  t215 = extract<23:16>(v2056)
  t216 = extract<15:8>(v2056)
  t217 = extract<63:56>(v2048)
  t218 = extract<55:48>(v2048)
  t219 = extract<47:40>(v2048)
  t220 = extract<39:32>(v2048)
  t221 = extract<31:24>(v2048)
  t222 = extract<23:16>(v2048)
  t223 = extract<15:8>(v2048)
  t224 = extract<63:56>(v2049)
  t225 = extract<55:48>(v2049)
  t226 = extract<47:40>(v2049)
  t227 = extract<39:32>(v2049)
  t228 = extract<31:24>(v2049)
  t229 = extract<23:16>(v2049)
  t230 = extract<15:8>(v2049)
  t231 = extract<63:56>(v2055)
  t232 = extract<55:48>(v2055)
  t233 = extract<47:40>(v2055)
  t234 = extract<39:32>(v2055)
  t235 = extract<31:24>(v2055)
  t236 = extract<23:16>(v2055)
  t237 = extract<15:8>(v2055)
  t238 = extract<63:56>(v2054)
  t239 = extract<55:48>(v2054)
  t240 = extract<47:40>(v2054)
  t241 = extract<39:32>(v2054)
  t242 = extract<31:24>(v2054)
  t243 = extract<23:16>(v2054)
  t244 = extract<15:8>(v2054)
  t245 = extract<63:56>(v2051)
  t246 = extract<55:48>(v2051)
  t247 = extract<47:40>(v2051)
  t248 = extract<39:32>(v2051)
  t249 = extract<31:24>(v2051)
  t250 = extract<23:16>(v2051)
  t251 = extract<15:8>(v2051)
  t252 = extract<63:56>(v2247)
  t253 = extract<55:48>(v2247)
  t254 = extract<47:40>(v2247)
  t255 = extract<39:32>(v2247)
  t256 = extract<31:24>(v2247)
  t257 = extract<23:16>(v2247)
  t258 = extract<15:8>(v2247)
  t259 = extract<63:56>(v2058)
  t260 = extract<55:48>(v2058)
  t261 = extract<47:40>(v2058)
  t262 = extract<39:32>(v2058)
  t263 = extract<31:24>(v2058)
  t264 = extract<23:16>(v2058)
  t265 = extract<15:8>(v2058)
  t266 = extract<63:56>(v2053)
  t267 = extract<55:48>(v2053)
  t268 = extract<47:40>(v2053)
  t269 = extract<39:32>(v2053)
  t270 = extract<31:24>(v2053)
  t271 = extract<23:16>(v2053)
  t272 = extract<15:8>(v2053)
  t273 = extract<63:56>(v2057)
  t274 = extract<55:48>(v2057)
  t275 = extract<47:40>(v2057)
  t276 = extract<39:32>(v2057)
  t277 = extract<31:24>(v2057)
  t278 = extract<23:16>(v2057)
  t279 = extract<15:8>(v2057)
  t280 = extract<63:56>(v2805)
  t281 = extract<55:48>(v2805)
  t282 = extract<47:40>(v2805)
  t283 = extract<39:32>(v2805)
  t284 = extract<31:24>(v2805)
  t285 = extract<23:16>(v2805)
  t286 = extract<15:8>(v2805)
  t287 = extract<63:56>(v2820)
  t288 = extract<55:48>(v2820)
  t289 = extract<47:40>(v2820)
  t290 = extract<39:32>(v2820)
  t291 = extract<31:24>(v2820)
  t292 = extract<23:16>(v2820)
  t293 = extract<15:8>(v2820)
  t294 = extract<63:56>(v2927)
  t295 = extract<55:48>(v2927)
  t296 = extract<47:40>(v2927)
  t297 = extract<39:32>(v2927)
  t298 = extract<31:24>(v2927)
  t299 = extract<23:16>(v2927)
  t300 = extract<15:8>(v2927)
  t301 = extract<63:56>(v2942)
  t302 = extract<55:48>(v2942)
  t303 = extract<47:40>(v2942)
  t304 = extract<39:32>(v2942)
  t305 = extract<31:24>(v2942)
  t306 = extract<23:16>(v2942)
  t307 = extract<15:8>(v2942)
  t308 = extract<63:56>(v2955)
  t309 = extract<55:48>(v2955)
  t310 = extract<47:40>(v2955)
  t311 = extract<39:32>(v2955)
  t312 = extract<31:24>(v2955)
  t313 = extract<23:16>(v2955)
  t314 = extract<15:8>(v2955)
  t315 = extract<63:56>(v2981)
  t316 = extract<55:48>(v2981)
  t317 = extract<47:40>(v2981)
  t318 = extract<39:32>(v2981)
  t319 = extract<31:24>(v2981)
  t320 = extract<23:16>(v2981)
  t321 = extract<15:8>(v2981)
  t322 = extract<63:56>(v2994)
  t323 = extract<55:48>(v2994)
  t324 = extract<47:40>(v2994)
  t325 = extract<39:32>(v2994)
  t326 = extract<31:24>(v2994)
  t327 = extract<23:16>(v2994)
  t328 = extract<15:8>(v2994)
  t329 = extract<63:56>(v3020)
  t330 = extract<55:48>(v3020)
  t331 = extract<47:40>(v3020)
  t332 = extract<39:32>(v3020)
  t333 = extract<31:24>(v3020)
  t334 = extract<23:16>(v3020)
  t335 = extract<15:8>(v3020)
  t336 = extract<63:56>(v3785)
  t337 = extract<55:48>(v3785)
  t338 = extract<47:40>(v3785)
  t339 = extract<39:32>(v3785)
  t340 = extract<31:24>(v3785)
  t341 = extract<23:16>(v3785)
  t342 = extract<15:8>(v3785)
  t343 = extract<63:56>(v3983)
  t344 = extract<55:48>(v3983)
  t345 = extract<47:40>(v3983)
  t346 = extract<39:32>(v3983)
  t347 = extract<31:24>(v3983)
  t348 = extract<23:16>(v3983)
  t349 = extract<15:8>(v3983)
  t350 = extract<63:56>(v4021)
  t351 = extract<55:48>(v4021)
  t352 = extract<47:40>(v4021)
  t353 = extract<39:32>(v4021)
  t354 = extract<31:24>(v4021)
  t355 = extract<23:16>(v4021)
  t356 = extract<15:8>(v4021)
  t357 = extract<63:56>(v4135)
  t358 = extract<55:48>(v4135)
  t359 = extract<47:40>(v4135)
  t360 = extract<39:32>(v4135)
  t361 = extract<31:24>(v4135)
  t362 = extract<23:16>(v4135)
  t363 = extract<15:8>(v4135)
  t364 = (extract<31:0>(v4155) & extract<31:0>(v4053))
  t365 = extract<63:56>(v4198)
  t366 = extract<55:48>(v4198)
  t367 = extract<47:40>(v4198)
  t368 = extract<39:32>(v4198)
  t369 = extract<31:24>(v4197)
  t370 = extract<23:16>(v4197)
  t371 = extract<15:8>(v4197)
  t372 = ((v4482 == 0) ? 0x1 : 0x0)
  t373 = (extract<31:0>(v4490) & 0x1)
  t374 = extract<63:56>(v4497)
  t375 = extract<55:48>(v4497)
  t376 = extract<47:40>(v4497)
  t377 = extract<39:32>(v4497)
  t378 = extract<31:24>(v4496)
  t379 = extract<23:16>(v4496)
  t380 = extract<15:8>(v4496)
  t381 = extract<63:56>(v5636)
  t382 = extract<55:48>(v5636)
  t383 = extract<47:40>(v5636)
  t384 = extract<39:32>(v5636)
  t385 = extract<31:24>(v5636)
  t386 = extract<23:16>(v5636)
  t387 = extract<15:8>(v5636)
  t388 = (0x4 & v4197)
  t389 = (v5680 | v4496)
  t390 = extract<63:56>(v5791)
  t391 = extract<55:48>(v5791)
  t392 = extract<47:40>(v5791)
  t393 = extract<39:32>(v5791)
  t394 = extract<31:24>(v5791)
  t395 = extract<23:16>(v5791)
  t396 = extract<15:8>(v5791)
  t397 = (extract<31:0>(v5885) | 0x1)
  t398 = zext<?>(v5897)
  t399 = (v5898 & v5889)
  t400 = (v5901 | 0x1)
  t401 = (v5911 & 0x1)
  t402 = extract<63:56>(v5947)
  t403 = extract<55:48>(v5947)
  t404 = extract<47:40>(v5947)
  t405 = extract<39:32>(v5947)
  t406 = extract<31:24>(v5947)
  t407 = extract<23:16>(v5947)
  t408 = extract<15:8>(v5947)
  t409 = extract<63:56>(v6060)
  t410 = extract<55:48>(v6060)
  t411 = extract<47:40>(v6060)
  t412 = extract<39:32>(v6060)
  t413 = extract<31:24>(v6060)
  t414 = extract<23:16>(v6060)
  t415 = extract<15:8>(v6060)
  t416 = extract<63:56>(v6271)
  t417 = extract<55:48>(v6271)
  t418 = extract<47:40>(v6271)
  t419 = extract<39:32>(v6271)
  t420 = extract<31:24>(v6271)
  t421 = extract<23:16>(v6271)
  t422 = extract<15:8>(v6271)
  t423 = extract<63:56>(v6700)
  t424 = extract<55:48>(v6700)
  t425 = extract<47:40>(v6700)
  t426 = extract<39:32>(v6700)
  t427 = extract<31:24>(v6700)
  t428 = extract<23:16>(v6700)
  t429 = extract<15:8>(v6700)
  t430 = extract<63:56>(v6658)
  t431 = extract<55:48>(v6658)
  t432 = extract<47:40>(v6658)
  t433 = extract<39:32>(v6658)
  t434 = extract<31:24>(v6658)
  t435 = extract<23:16>(v6658)
  t436 = extract<15:8>(v6658)
  t437 = extract<63:56>(v6692)
  t438 = extract<55:48>(v6692)
  t439 = extract<47:40>(v6692)
  t440 = extract<39:32>(v6692)
  t441 = extract<31:24>(v6692)
  t442 = extract<23:16>(v6692)
  t443 = extract<15:8>(v6692)
  t444 = (v6686 & v6835)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180940658: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1809eadb3: mov rbp, rsp
    rbp = v2770;

    // 0x1809eadbd: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1809eadc5: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1809eadd1: mov rbx, qword ptr [r12 + 0x50]
    rbx = v2234;

    // 0x1809eadd6: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x1809eade2: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2247;

    // 0x1809eadea: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1809eadf9: mov rsi, rcx
    rsi = v2837;

    // 0x1809eadfc: sub rsi, rdx
    rsi = t1;

    // 0x1809eae47: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x1809eae56: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x1809eae5e: mov r8, qword ptr [r12 + 0xb8]
    r8 = v2054;

    // 0x1809eae6a: mov r8, qword ptr [r12 + 0xc8]
    r8 = v2051;

    // 0x1809eae88: mov r8, qword ptr [r12 + 0x120]
    r8 = v2058;

    // 0x1809eae97: mov r8, qword ptr [r12 + 0x138]
    r8 = v2053;

    // 0x1809eaea6: mov r8, qword ptr [r12 + 0x170]
    r8 = v2411;

    // 0x1809eaeb2: mov r8, qword ptr [r12 + 0x178]
    r8 = v2057;

    // 0x1809eaee2: or rdx, r8
    rdx = v3039;

    // 0x1809eaf02: mov rsi, rcx
    rsi = v2837;

    // 0x1809eaf2a: mov rdx, rcx
    rdx = v2837;

    // 0x1809eaf2d: sub rdx, rax
    rdx = t2;

    // 0x1809eaf45: mov r9, rcx
    r9 = v2837;

    // 0x1809eaf4b: mov rdx, r9
    rdx = v3190;

    // 0x1809eaf65: add rax, rsi
    rax = v3222;

    // 0x1809eafe6: imul rsi, r15
    rsi = v3342;

    // 0x1809eb00e: mov rax, r14
    rax = v2896;

    // 0x1809eb015: imul r8, r14
    r8 = v3392;

    // 0x1809eb046: mov r14, qword ptr [rbp - 0x30]
    r14 = v2866;

    // 0x1809eb04e: add rsi, r10
    rsi = v3471;

    // 0x1809eb05e: mov r8, qword ptr [rbp - 0x40]
    r8 = v3007;

    // 0x1809eb083: add r8, r10
    r8 = v3524;

    // 0x1809eb0b0: imul rdx, r15
    rdx = v3572;

    // 0x1809eb0c7: imul r10, rax
    r10 = v3602;

    // 0x1809eb0f5: add rdx, r11
    rdx = v3657;

    // 0x1809eb0f8: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3020;

    // 0x1809eb0fc: sub rcx, rbx
    rcx = t3;

    // 0x1809eb0ff: mov rax, rdi
    rax = v2921;

    // 0x1809eb117: sub rcx, rax
    rcx = t4;

    // 0x1809eb124: add r10, rcx
    r10 = t5;

    // 0x1809eb135: mov r15, qword ptr [rbp - 0x18]
    r15 = v2942;

    // 0x1809eb139: mov r11, r15
    r11 = v3737;

    // 0x1809eb13c: xor r11, rdi
    r11 = t6;

    // 0x1809eb13f: imul r11, rdi
    r11 = t7;

    // 0x1809eb143: mov rcx, r11
    rcx = v3748;

    // 0x1809eb146: shr rcx, 0x3c
    rcx = t8;

    // 0x1809eb14a: mov r9, r11
    r9 = v3748;

    // 0x1809eb14d: shr r9, 0x20
    r9 = t9;

    // 0x1809eb151: shr r9, cl
    r9 = t10;

    // 0x1809eb154: add rax, rbx
    rax = t11;

    // 0x1809eb157: add rax, r10
    rax = v3777;

    // 0x1809eb161: xor r9, r11
    r9 = t12;

    // 0x1809eb164: imul r9, rdi
    r9 = t13;

    // 0x1809eb172: mov r10, r15
    r10 = v3737;

    // 0x1809eb175: xor r10, rdi
    r10 = t14;

    // 0x1809eb178: imul r10, rdi
    r10 = t15;

    // 0x1809eb17c: mov rcx, r10
    rcx = v3826;

    // 0x1809eb17f: shr rcx, 0x3c
    rcx = t16;

    // 0x1809eb183: mov r11, r10
    r11 = v3826;

    // 0x1809eb186: shr r11, 0x20
    r11 = t17;

    // 0x1809eb18a: shr r11, cl
    r11 = t18;

    // 0x1809eb18d: xor r11, r10
    r11 = t19;

    // 0x1809eb190: imul r11, rdi
    r11 = t20;

    // 0x1809eb194: xor r11, r9
    r11 = t21;

    // 0x1809eb1a1: mov r14, r15
    r14 = v3737;

    // 0x1809eb1a4: xor r14, rbx
    r14 = t22;

    // 0x1809eb1a7: imul r14, rbx
    r14 = t23;

    // 0x1809eb1ab: mov rcx, r14
    rcx = v3884;

    // 0x1809eb1ae: shr rcx, 0x3c
    rcx = t24;

    // 0x1809eb1b2: mov r10, r14
    r10 = v3884;

    // 0x1809eb1b5: shr r10, 0x20
    r10 = t25;

    // 0x1809eb1b9: shr r10, cl
    r10 = t26;

    // 0x1809eb1c6: add rdi, r11
    rdi = t27;

    // 0x1809eb1c9: xor r10, r14
    r10 = t28;

    // 0x1809eb1cc: imul r10, rbx
    r10 = t29;

    // 0x1809eb1d0: xor r10, r9
    r10 = t30;

    // 0x1809eb1dd: mov rbx, r15
    rbx = v3737;

    // 0x1809eb1e0: xor rbx, r11
    rbx = t31;

    // 0x1809eb1e3: imul rbx, r11
    rbx = t32;

    // 0x1809eb1e7: mov rcx, rbx
    rcx = v3952;

    // 0x1809eb1ea: shr rcx, 0x3c
    rcx = t33;

    // 0x1809eb1ee: mov r14, rbx
    r14 = v3952;

    // 0x1809eb1f1: shr r14, 0x20
    r14 = t34;

    // 0x1809eb1f5: shr r14, cl
    r14 = t35;

    // 0x1809eb202: xor rax, r10
    rax = t36;

    // 0x1809eb20c: xor r14, rbx
    r14 = t37;

    // 0x1809eb20f: imul r14, r11
    r14 = t38;

    // 0x1809eb213: xor r14, r9
    r14 = t39;

    // 0x1809eb220: xor rcx, r14
    rcx = t40;

    // 0x1809eb22c: or rcx, rax
    rcx = t41;

    // 0x1809eb22f: sete bl
    rbx = t42;

    // 0x1809eb23c: mov r11, r15
    r11 = v3737;

    // 0x1809eb23f: xor r11, r10
    r11 = t43;

    // 0x1809eb242: imul r11, r10
    r11 = t44;

    // 0x1809eb246: mov rcx, r11
    rcx = v4066;

    // 0x1809eb249: shr rcx, 0x3c
    rcx = t45;

    // 0x1809eb24d: mov r14, r11
    r14 = v4066;

    // 0x1809eb250: shr r14, 0x20
    r14 = t46;

    // 0x1809eb254: shr r14, cl
    r14 = t47;

    // 0x1809eb265: xor r14, r11
    r14 = t48;

    // 0x1809eb268: imul r14, r10
    r14 = t49;

    // 0x1809eb26c: xor r14, r9
    r14 = t50;

    // 0x1809eb27b: xor rax, r14
    rax = t51;

    // 0x1809eb285: sete cl
    rcx = t52;

    // 0x1809eb288: mov r10, rcx
    r10 = v4153;

    // 0x1809eb295: mov r9, r15
    r9 = v3737;

    // 0x1809eb298: xor r9, r8
    r9 = t53;

    // 0x1809eb29b: imul r9, r8
    r9 = t54;

    // 0x1809eb29f: mov rcx, r9
    rcx = v4168;

    // 0x1809eb2a2: shr rcx, 0x3c
    rcx = t55;

    // 0x1809eb2a6: mov rsi, r9
    rsi = v4168;

    // 0x1809eb2a9: shr rsi, 0x20
    rsi = t56;

    // 0x1809eb2ad: shr rsi, cl
    rsi = t57;

    // 0x1809eb2b0: and r10d, ebx
    r10 = t58;

    // 0x1809eb2b3: mov rax, r10
    rax = v4198;

    // 0x1809eb2ba: xor rsi, r9
    rsi = t59;

    // 0x1809eb2bd: imul rsi, r8
    rsi = t60;

    // 0x1809eb2cb: mov r9, r15
    r9 = v3737;

    // 0x1809eb2ce: xor r9, r8
    r9 = t61;

    // 0x1809eb2d1: imul r9, r8
    r9 = t62;

    // 0x1809eb2d5: mov rcx, r9
    rcx = v4240;

    // 0x1809eb2d8: shr rcx, 0x3c
    rcx = t63;

    // 0x1809eb2dc: mov r10, r9
    r10 = v4240;

    // 0x1809eb2df: shr r10, 0x20
    r10 = t64;

    // 0x1809eb2e3: shr r10, cl
    r10 = t65;

    // 0x1809eb2e6: xor r10, r9
    r10 = t66;

    // 0x1809eb2e9: imul r10, r8
    r10 = t67;

    // 0x1809eb2ed: xor r10, rsi
    r10 = t68;

    // 0x1809eb2fa: xor r8, r10
    r8 = t69;

    // 0x1809eb307: mov r11, r15
    r11 = v3737;

    // 0x1809eb30a: xor r11, r10
    r11 = t70;

    // 0x1809eb30d: imul r11, r10
    r11 = t71;

    // 0x1809eb311: mov rcx, r11
    rcx = v4307;

    // 0x1809eb314: shr rcx, 0x3c
    rcx = t72;

    // 0x1809eb318: mov r9, r11
    r9 = v4307;

    // 0x1809eb31b: shr r9, 0x20
    r9 = t73;

    // 0x1809eb31f: shr r9, cl
    r9 = t74;

    // 0x1809eb322: xor r9, r11
    r9 = t75;

    // 0x1809eb325: imul r9, r10
    r9 = t76;

    // 0x1809eb329: xor r9, rsi
    r9 = t77;

    // 0x1809eb336: mov r11, r15
    r11 = v3737;

    // 0x1809eb339: xor r11, r10
    r11 = t78;

    // 0x1809eb33c: imul r11, r10
    r11 = t79;

    // 0x1809eb340: mov rcx, r11
    rcx = v4365;

    // 0x1809eb343: shr rcx, 0x3c
    rcx = t80;

    // 0x1809eb347: mov rbx, r11
    rbx = v4365;

    // 0x1809eb34a: shr rbx, 0x20
    rbx = t81;

    // 0x1809eb34e: shr rbx, cl
    rbx = t82;

    // 0x1809eb35b: xor rcx, r9
    rcx = t83;

    // 0x1809eb35e: or rcx, r8
    rcx = t84;

    // 0x1809eb361: xor rbx, r11
    rbx = t85;

    // 0x1809eb364: imul rbx, r10
    rbx = t86;

    // 0x1809eb368: xor rbx, rsi
    rbx = t87;

    // 0x1809eb375: xor r9, rbx
    r9 = t88;

    // 0x1809eb378: imul rdi, rax
    rdi = t89;

    // 0x1809eb37f: mov r10, qword ptr [rbp - 0x20]
    r10 = v3321;

    // 0x1809eb397: sub r8, rdi
    r8 = t90;

    // 0x1809eb39a: imul r8, rax
    r8 = v4465;

    // 0x1809eb39e: or r9, rcx
    r9 = t91;

    // 0x1809eb3b3: sete cl
    rcx = t92;

    // 0x1809eb3ba: and ecx, r10d
    rcx = t93;

    // 0x1809eb3bd: mov r10, rcx
    r10 = v4497;

    // 0x1809eb3ce: mov rdx, r15
    rdx = v3737;

    // 0x1809eb3d1: xor rdx, rax
    rdx = t94;

    // 0x1809eb3d4: imul rdx, rax
    rdx = t95;

    // 0x1809eb3d8: mov rcx, rdx
    rcx = v4528;

    // 0x1809eb3db: shr rcx, 0x3c
    rcx = t96;

    // 0x1809eb3df: mov r9, rdx
    r9 = v4528;

    // 0x1809eb3e2: shr r9, 0x20
    r9 = t97;

    // 0x1809eb3e6: shr r9, cl
    r9 = t98;

    // 0x1809eb3e9: xor r9, rdx
    r9 = t99;

    // 0x1809eb3ec: imul r9, rax
    r9 = t100;

    // 0x1809eb3f0: xor r9, rsi
    r9 = t101;

    // 0x1809eb3f3: add r8, rdi
    r8 = t102;

    // 0x1809eb3f6: sub r9, r8
    r9 = t103;

    // 0x1809eb403: add r15, r9
    r15 = t104;

    // 0x1809eb406: imul r15, r10
    r15 = t105;

    // 0x1809eb414: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3007;

    // 0x1809eb418: mov rsi, rdi
    rsi = v4607;

    // 0x1809eb41b: xor rsi, rdx
    rsi = v4605;

    // 0x1809eb422: mov rcx, rsi
    rcx = v4618;

    // 0x1809eb429: mov rax, rsi
    rax = v4618;

    // 0x1809eb433: add r15, r8
    r15 = t106;

    // 0x1809eb447: mov rsi, rdi
    rsi = v4607;

    // 0x1809eb44a: mov r9, rdi
    r9 = v4607;

    // 0x1809eb44d: xor rsi, rdx
    rsi = v4666;

    // 0x1809eb454: mov rcx, rsi
    rcx = v4679;

    // 0x1809eb45b: mov rdi, rsi
    rdi = v4679;

    // 0x1809eb486: mov rdi, r9
    rdi = v4670;

    // 0x1809eb489: xor rdi, rsi
    rdi = v4735;

    // 0x1809eb490: mov rcx, rdi
    rcx = v4746;

    // 0x1809eb497: mov r8, rdi
    r8 = v4746;

    // 0x1809eb4cb: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2896;

    // 0x1809eb4dc: sub r8, r15
    r8 = t107;

    // 0x1809eb4e6: imul r8, rcx
    r8 = v4839;

    // 0x1809eb4ea: mov r10, r8
    r10 = v4860;

    // 0x1809eb507: mov rdi, r9
    rdi = v4670;

    // 0x1809eb50a: xor rdi, rsi
    rdi = v4893;

    // 0x1809eb511: mov rcx, rdi
    rcx = v4904;

    // 0x1809eb518: mov r8, rdi
    r8 = v4904;

    // 0x1809eb542: mov r8, rcx
    r8 = v4978;

    // 0x1809eb54f: mov rdi, r9
    rdi = v4670;

    // 0x1809eb552: xor rdi, rsi
    rdi = v4982;

    // 0x1809eb559: mov rcx, rdi
    rcx = v4993;

    // 0x1809eb560: mov r9, rdi
    r9 = v4993;

    // 0x1809eb570: mov r11, r8
    r11 = v5024;

    // 0x1809eb588: mov rax, r9
    rax = v5055;

    // 0x1809eb58b: sub rax, r15
    rax = t108;

    // 0x1809eb58e: sub rax, r10
    rax = t109;

    // 0x1809eb59b: mov rdi, rbx
    rdi = v4486;

    // 0x1809eb59e: xor rdi, rsi
    rdi = v5091;

    // 0x1809eb5a5: mov rcx, rdi
    rcx = v5102;

    // 0x1809eb5ac: mov rdx, rdi
    rdx = v5102;

    // 0x1809eb5c0: add r8, rax
    r8 = t110;

    // 0x1809eb5d4: mov rsi, rbx
    rsi = v4486;

    // 0x1809eb5d7: xor rsi, rax
    rsi = v5152;

    // 0x1809eb5de: mov rcx, rsi
    rcx = v5163;

    // 0x1809eb5e5: mov rdi, rsi
    rdi = v5163;

    // 0x1809eb610: mov rdi, rbx
    rdi = v4486;

    // 0x1809eb613: mov r14, rbx
    r14 = v4486;

    // 0x1809eb616: xor rdi, rsi
    rdi = v5219;

    // 0x1809eb61d: mov rcx, rdi
    rcx = v5232;

    // 0x1809eb624: mov rbx, rdi
    rbx = v5232;

    // 0x1809eb64c: mov r9, qword ptr [rbp - 0x30]
    r9 = v2866;

    // 0x1809eb653: lea rsi, [r10 + r8]
    rsi = v4864;

    // 0x1809eb657: mov r11, r10
    r11 = v4864;

    // 0x1809eb65a: add rsi, r15
    rsi = t111;

    // 0x1809eb667: sub rdi, rsi
    rdi = t112;

    // 0x1809eb68a: mov r12, r14
    r12 = v5223;

    // 0x1809eb68d: mov r13, r14
    r13 = v5223;

    // 0x1809eb694: xor r12, rax
    r12 = v5351;

    // 0x1809eb69b: mov rcx, r12
    rcx = v5386;

    // 0x1809eb6a2: mov r14, r12
    r14 = v5386;

    // 0x1809eb6c9: mov rax, qword ptr [rbp - 0x38]
    rax = v3689;

    // 0x1809eb6cd: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3020;

    // 0x1809eb6d1: mov rax, qword ptr [rax + rcx]
    rax = v3146;

    // 0x1809eb6e3: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3785;

    // 0x1809eb6f2: mov r14, r9
    r14 = v5480;

    // 0x1809eb6ff: xor r13, r12
    r13 = v5484;

    // 0x1809eb706: mov rcx, r13
    rcx = v5493;

    // 0x1809eb70d: mov r9, r13
    r9 = v5493;

    // 0x1809eb727: mov rcx, r9
    rcx = v5542;

    // 0x1809eb72a: sub rcx, r15
    rcx = t113;

    // 0x1809eb72d: sub rcx, r11
    rcx = t114;

    // 0x1809eb730: sub rcx, r8
    rcx = v5559;

    // 0x1809eb733: sub rcx, rdi
    rcx = v5567;

    // 0x1809eb740: add rdx, rcx
    rdx = t115;

    // 0x1809eb743: add rsi, qword ptr [rbp - 0x68]
    rsi = t116;

    // 0x1809eb747: add rsi, rdi
    rsi = v5593;

    // 0x1809eb754: add r12, rsi
    r12 = t117;

    // 0x1809eb75b: mov r13, r14
    r13 = v5524;

    // 0x1809eb762: add r12, rdx
    r12 = v5611;

    // 0x1809eb769: mov r11, qword ptr [rbp - 0xd8]
    r11 = v2805;

    // 0x1809eb770: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2942;

    // 0x1809eb774: sub r11, rsi
    r11 = t118;

    // 0x1809eb784: and edi, dword ptr [rbp - 0x60]
    rdi = t119;

    // 0x1809eb787: or edi, dword ptr [rbp - 0x58]
    rdi = t120;

    // 0x1809eb78a: mov rdx, rdi
    rdx = v5689;

    // 0x1809eb78d: imul rdx, r11
    rdx = t121;

    // 0x1809eb791: sub rax, rsi
    rax = t122;

    // 0x1809eb794: sub rax, rdx
    rax = t123;

    // 0x1809eb797: mov r15, qword ptr [rbp - 0x80]
    r15 = v4847;

    // 0x1809eb79b: imul rax, r15
    rax = v5710;

    // 0x1809eb79f: add rax, rdx
    rax = t124;

    // 0x1809eb7a2: mov rdx, rsi
    rdx = v5657;

    // 0x1809eb7a5: add rdx, rax
    rdx = t125;

    // 0x1809eb7a8: sub r11, rax
    r11 = t126;

    // 0x1809eb7ab: mov rbx, qword ptr [rbp - 0x48]
    rbx = v5024;

    // 0x1809eb7b3: add rdx, r11
    rdx = v5734;

    // 0x1809eb7b6: add r11, rax
    r11 = v5724;

    // 0x1809eb7b9: or r13, qword ptr [rbp - 0x10]
    r13 = v5325;

    // 0x1809eb7bd: neg r11
    r11 = t127;

    // 0x1809eb7c4: add r11, rdx
    r11 = v5756;

    // 0x1809eb7c7: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v2820;

    // 0x1809eb7ce: mov r10, qword ptr [rbp - 0xd0]
    r10 = v2994;

    // 0x1809eb7d5: sub r10, rcx
    r10 = t128;

    // 0x1809eb7d8: mov rax, qword ptr [rbp - 0x78]
    rax = v4960;

    // 0x1809eb7e3: setne dl
    rdx = t129;

    // 0x1809eb7e6: mov r8, qword ptr [rbp - 0xb0]
    r8 = v4135;

    // 0x1809eb7ed: or r8, qword ptr [rbp - 0xb8]
    r8 = t130;

    // 0x1809eb7f4: mov al, byte ptr [rbp - 2]
    rax = t131;

    // 0x1809eb7f7: or al, r14b
    rax = t131;

    // 0x1809eb7fa: or dl, byte ptr [rbp - 1]
    rdx = t129;

    // 0x1809eb7ff: or r8, qword ptr [rbp - 0xc0]
    r8 = t132;

    // 0x1809eb806: mov r14, qword ptr [rbp - 0x50]
    r14 = v2673;

    // 0x1809eb811: setne sil
    rsi = t133;

    // 0x1809eb815: mov r11, qword ptr [rbp - 0xa0]
    r11 = v4445;

    // 0x1809eb81c: or esi, r11d
    rsi = t134;

    // 0x1809eb81f: movzx r8d, al
    r8 = t135;

    // 0x1809eb823: and r8d, esi
    r8 = t136;

    // 0x1809eb826: mov r12, r15
    r12 = v5718;

    // 0x1809eb829: or r8d, r12d
    r8 = t137;

    // 0x1809eb832: and r8d, eax
    r8 = t138;

    // 0x1809eb835: or r8, r13
    r8 = v5929;

    // 0x1809eb838: imul r8, r10
    r8 = t139;

    // 0x1809eb83c: add r8, rcx
    r8 = t140;

    // 0x1809eb843: mov rax, qword ptr [rbp - 0xe8]
    rax = v2927;

    // 0x1809eb84a: mov rdx, qword ptr [rbp - 0x70]
    rdx = v5223;

    // 0x1809eb84e: sub rax, rdx
    rax = v5966;

    // 0x1809eb851: imul rdi, rax
    rdi = t141;

    // 0x1809eb855: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3249;

    // 0x1809eb85c: sub rcx, rdx
    rcx = v5982;

    // 0x1809eb85f: sub rcx, rdi
    rcx = t142;

    // 0x1809eb862: imul rcx, r15
    rcx = v5992;

    // 0x1809eb866: add rcx, rdi
    rcx = t143;

    // 0x1809eb869: add rdx, rcx
    rdx = v6004;

    // 0x1809eb86c: sub rax, rcx
    rax = t144;

    // 0x1809eb873: add rdx, rax
    rdx = v6012;

    // 0x1809eb876: add rax, rcx
    rax = v6004;

    // 0x1809eb879: neg rax
    rax = t145;

    // 0x1809eb880: add rax, rdx
    rax = v6032;

    // 0x1809eb88a: mov rax, qword ptr [rbp - 0xf8]
    rax = v2968;

    // 0x1809eb891: mov rcx, qword ptr [rbp - 0x100]
    rcx = v2955;

    // 0x1809eb898: sub rcx, rax
    rcx = t146;

    // 0x1809eb8a5: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4198;

    // 0x1809eb8a9: imul rdi, rsi
    rdi = t147;

    // 0x1809eb8b7: imul r8, rsi
    r8 = t148;

    // 0x1809eb8bb: imul rsi, rcx
    rsi = t149;

    // 0x1809eb8bf: add rax, rsi
    rax = t150;

    // 0x1809eb8c2: mov rdx, qword ptr [rbp - 0x108]
    rdx = v2981;

    // 0x1809eb8c9: sub rdx, rax
    rdx = t151;

    // 0x1809eb8d6: add r10, r8
    r10 = t152;

    // 0x1809eb8d9: imul r10, r11
    r10 = v6129;

    // 0x1809eb8dd: mov rbx, r11
    rbx = v5887;

    // 0x1809eb8e0: imul rbx, rdx
    rbx = v6119;

    // 0x1809eb8e4: add rsi, rbx
    rsi = t153;

    // 0x1809eb8e7: sub rcx, rsi
    rcx = t154;

    // 0x1809eb8ea: add rax, rbx
    rax = t155;

    // 0x1809eb8ed: mov rsi, rcx
    rsi = v6155;

    // 0x1809eb8f0: mov r11, qword ptr [rbp - 0x58]
    r11 = v4497;

    // 0x1809eb8f4: imul rsi, r11
    rsi = t156;

    // 0x1809eb8f8: mov r14, qword ptr [rbp - 0x30]
    r14 = v5461;

    // 0x1809eb8fc: sub r14, rax
    r14 = t157;

    // 0x1809eb8ff: sub r14, rsi
    r14 = t158;

    // 0x1809eb902: imul r14, r15
    r14 = v6189;

    // 0x1809eb906: lea r15, [rsi + r14]
    r15 = t159;

    // 0x1809eb90a: add rax, r15
    rax = t160;

    // 0x1809eb90d: sub rcx, r15
    rcx = t161;

    // 0x1809eb910: add rsi, rbx
    rsi = t162;

    // 0x1809eb913: sub rdx, rsi
    rdx = t163;

    // 0x1809eb916: sub rdx, r14
    rdx = t164;

    // 0x1809eb919: mov rsi, rcx
    rsi = v6211;

    // 0x1809eb91c: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5024;

    // 0x1809eb924: add rax, rsi
    rax = v6203;

    // 0x1809eb927: sub rdx, rsi
    rdx = v6235;

    // 0x1809eb92e: add rdx, rax
    rdx = v6251;

    // 0x1809eb931: mov r15, qword ptr [rbp - 0x50]
    r15 = v2673;

    // 0x1809eb94d: mov r14, qword ptr [rbp - 0x40]
    r14 = v3007;

    // 0x1809eb961: mov al, byte ptr [rbp - 0x20]
    rax = t165;

    // 0x1809eb964: or al, byte ptr [rbp - 1]
    rax = t165;

    // 0x1809eb96f: or rdx, r13
    rdx = v5772;

    // 0x1809eb983: add rax, rdx
    rax = v6354;

    // 0x1809eb98d: mov rdx, qword ptr [rbp - 0x98]
    rdx = v5055;

    // 0x1809eb9a8: mov rsi, rdx
    rsi = v6401;

    // 0x1809eb9b8: mov rbx, qword ptr [rbp - 0x38]
    rbx = v5524;

    // 0x1809eb9c0: add rdx, rax
    rdx = v6413;

    // 0x1809eb9ca: sub r8, r10
    r8 = t166;

    // 0x1809eb9d7: add rax, r8
    rax = t167;

    // 0x1809eb9da: imul rax, r11
    rax = t168;

    // 0x1809eb9de: sub r8, rax
    r8 = t169;

    // 0x1809eb9eb: add rdx, r8
    rdx = t170;

    // 0x1809eb9ee: imul rdx, r12
    rdx = v6478;

    // 0x1809eb9f2: sub r8, rdx
    r8 = t171;

    // 0x1809eb9ff: add rsi, r8
    rsi = t172;

    // 0x1809eba06: sub r8, rsi
    r8 = v6490;

    // 0x1809eba13: add r9, r8
    r9 = t173;

    // 0x1809eba1b: sub r8, r9
    r8 = v6512;

    // 0x1809eba28: add r11, r8
    r11 = t174;

    // 0x1809eba2f: add rdi, qword ptr [rbp - 0xf0]
    rdi = t175;

    // 0x1809eba36: add rdi, r10
    rdi = t176;

    // 0x1809eba39: add rdi, rax
    rdi = t177;

    // 0x1809eba3c: add rdi, rdx
    rdi = t178;

    // 0x1809eba3f: add rdi, rsi
    rdi = v6580;

    // 0x1809eba42: add rdi, r9
    rdi = v6588;

    // 0x1809eba45: add rdi, r11
    rdi = v6596;

    // 0x1809eba52: add rax, rdi
    rax = t179;

    // 0x1809eba55: add rax, qword ptr [rbp - 0x28]
    rax = t180;

    // 0x1809eba59: mov r12, r15
    r12 = v6279;

    // 0x1809eba63: pop rbp
    rbp = v2057;

    // 0x1803a8b3a: mov rsp, r12
    rsp = v6630;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5791;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5947;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6060;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6271;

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
    rsi = v2058;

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
    rax = v6362;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v6674;

    // 0x18014a178: mov rax, rcx
    rax = v6672;

    // 0x18014a185: mov rsi, rcx
    rsi = v6672;

    // 0x18014a188: imul rsi, r11
    rsi = t181;

    // 0x18014a18c: mov rdx, rsi
    rdx = v6780;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t182;

    // 0x18014a193: mov rcx, rsi
    rcx = v6780;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t183;

    // 0x18014a19a: shr rdx, cl
    rdx = t184;

    // 0x18014a19d: xor rdx, rsi
    rdx = t185;

    // 0x18014a1a0: imul rdx, r11
    rdx = t186;

    // 0x18014a1a4: xor rdx, rax
    rdx = t187;

    // 0x18014a1b1: imul rax, rdx
    rax = t188;

    // 0x18014a1bf: xor rcx, rax
    rcx = t189;

    // 0x18014a1d1: imul rdx, rax
    rdx = t190;

    // 0x18014a1df: xor rsi, rdx
    rsi = t191;

    // 0x18014a1e2: mov r11, rcx
    r11 = v6835;

    // 0x18014a1ea: mov rax, r11
    rax = v6865;

    // 0x18014a1ed: mul r10
    rax = t192;
    rdx = t193;

    // 0x18014a1f0: div r8
    rax = t194;
    rdx = t195;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t196;
    *(uint8_t*)0x7fff001fee4e = t197;
    *(uint8_t*)0x7fff001fee4d = t198;
    *(uint8_t*)0x7fff001fee4c = t199;
    *(uint8_t*)0x7fff001fee4b = t200;
    *(uint8_t*)0x7fff001fee4a = t201;
    *(uint8_t*)0x7fff001fee49 = t202;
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
    *(uint8_t*)0x7fff001fee7f = t203;
    *(uint8_t*)0x7fff001fee7e = t204;
    *(uint8_t*)0x7fff001fee7d = t205;
    *(uint8_t*)0x7fff001fee7c = t206;
    *(uint8_t*)0x7fff001fee7b = t207;
    *(uint8_t*)0x7fff001fee7a = t208;
    *(uint8_t*)0x7fff001fee79 = t209;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t210;
    *(uint8_t*)0x7fff001fee26 = t211;
    *(uint8_t*)0x7fff001fee25 = t212;
    *(uint8_t*)0x7fff001fee24 = t213;
    *(uint8_t*)0x7fff001fee23 = t214;
    *(uint8_t*)0x7fff001fee22 = t215;
    *(uint8_t*)0x7fff001fee21 = t216;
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
    *(uint8_t*)0x7fff001feebf = t217;
    *(uint8_t*)0x7fff001feebe = t218;
    *(uint8_t*)0x7fff001feebd = t219;
    *(uint8_t*)0x7fff001feebc = t220;
    *(uint8_t*)0x7fff001feebb = t221;
    *(uint8_t*)0x7fff001feeba = t222;
    *(uint8_t*)0x7fff001feeb9 = t223;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t224;
    *(uint8_t*)0x7fff001feec6 = t225;
    *(uint8_t*)0x7fff001feec5 = t226;
    *(uint8_t*)0x7fff001feec4 = t227;
    *(uint8_t*)0x7fff001feec3 = t228;
    *(uint8_t*)0x7fff001feec2 = t229;
    *(uint8_t*)0x7fff001feec1 = t230;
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
    *(uint8_t*)0x7fff001feee7 = t231;
    *(uint8_t*)0x7fff001feee6 = t232;
    *(uint8_t*)0x7fff001feee5 = t233;
    *(uint8_t*)0x7fff001feee4 = t234;
    *(uint8_t*)0x7fff001feee3 = t235;
    *(uint8_t*)0x7fff001feee2 = t236;
    *(uint8_t*)0x7fff001feee1 = t237;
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
    *(uint8_t*)0x7fff001feeff = t238;
    *(uint8_t*)0x7fff001feefe = t239;
    *(uint8_t*)0x7fff001feefd = t240;
    *(uint8_t*)0x7fff001feefc = t241;
    *(uint8_t*)0x7fff001feefb = t242;
    *(uint8_t*)0x7fff001feefa = t243;
    *(uint8_t*)0x7fff001feef9 = t244;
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
    *(uint8_t*)0x7fff001fef0f = t245;
    *(uint8_t*)0x7fff001fef0e = t246;
    *(uint8_t*)0x7fff001fef0d = t247;
    *(uint8_t*)0x7fff001fef0c = t248;
    *(uint8_t*)0x7fff001fef0b = t249;
    *(uint8_t*)0x7fff001fef0a = t250;
    *(uint8_t*)0x7fff001fef09 = t251;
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
    *(uint8_t*)0x7fff001fef37 = t252;
    *(uint8_t*)0x7fff001fef36 = t253;
    *(uint8_t*)0x7fff001fef35 = t254;
    *(uint8_t*)0x7fff001fef34 = t255;
    *(uint8_t*)0x7fff001fef33 = t256;
    *(uint8_t*)0x7fff001fef32 = t257;
    *(uint8_t*)0x7fff001fef31 = t258;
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
    *(uint8_t*)0x7fff001fef67 = t259;
    *(uint8_t*)0x7fff001fef66 = t260;
    *(uint8_t*)0x7fff001fef65 = t261;
    *(uint8_t*)0x7fff001fef64 = t262;
    *(uint8_t*)0x7fff001fef63 = t263;
    *(uint8_t*)0x7fff001fef62 = t264;
    *(uint8_t*)0x7fff001fef61 = t265;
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
    *(uint8_t*)0x7fff001fef7f = t266;
    *(uint8_t*)0x7fff001fef7e = t267;
    *(uint8_t*)0x7fff001fef7d = t268;
    *(uint8_t*)0x7fff001fef7c = t269;
    *(uint8_t*)0x7fff001fef7b = t270;
    *(uint8_t*)0x7fff001fef7a = t271;
    *(uint8_t*)0x7fff001fef79 = t272;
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
    *(uint8_t*)0x7fff001fefbf = t273;
    *(uint8_t*)0x7fff001fefbe = t274;
    *(uint8_t*)0x7fff001fefbd = t275;
    *(uint8_t*)0x7fff001fefbc = t276;
    *(uint8_t*)0x7fff001fefbb = t277;
    *(uint8_t*)0x7fff001fefba = t278;
    *(uint8_t*)0x7fff001fefb9 = t279;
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

    // 0x18039861e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180940669: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18094067a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1809eadb2: push rbp
    *(uint8_t*)0x7fff001fee37 = t273;
    *(uint8_t*)0x7fff001fee36 = t274;
    *(uint8_t*)0x7fff001fee35 = t275;
    *(uint8_t*)0x7fff001fee34 = t276;
    *(uint8_t*)0x7fff001fee33 = t277;
    *(uint8_t*)0x7fff001fee32 = t278;
    *(uint8_t*)0x7fff001fee31 = t279;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1809eadc1: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x8;
    *(uint8_t*)0x7fff001fedce = 0x26;
    *(uint8_t*)0x7fff001fedcd = 0x3e;
    *(uint8_t*)0x7fff001fedcc = 0x3b;
    *(uint8_t*)0x7fff001fedcb = 0xc4;
    *(uint8_t*)0x7fff001fedca = 0x5b;
    *(uint8_t*)0x7fff001fedc9 = 0xcd;
    *(uint64_t*)0x7fff001fedc8 = v2792;

    // 0x1809eadca: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t280;
    *(uint8_t*)0x7fff001fed5e = t281;
    *(uint8_t*)0x7fff001fed5d = t282;
    *(uint8_t*)0x7fff001fed5c = t283;
    *(uint8_t*)0x7fff001fed5b = t284;
    *(uint8_t*)0x7fff001fed5a = t285;
    *(uint8_t*)0x7fff001fed59 = t286;
    *(uint64_t*)0x7fff001fed58 = v2805;

    // 0x1809eaddb: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t287;
    *(uint8_t*)0x7fff001fed56 = t288;
    *(uint8_t*)0x7fff001fed55 = t289;
    *(uint8_t*)0x7fff001fed54 = t290;
    *(uint8_t*)0x7fff001fed53 = t291;
    *(uint8_t*)0x7fff001fed52 = t292;
    *(uint8_t*)0x7fff001fed51 = t293;
    *(uint64_t*)0x7fff001fed50 = v2820;

    // 0x1809eae0b: cmp r13, rax
    *(bytes<0>*)<sym> = 0xdccf252d5df84500;

    // 0x1809eae12: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v2866;

    // 0x1809eae23: cmp r13, rax
    *(bytes<0>*)<sym> = 0x395cbefb2aa91ae8;

    // 0x1809eae34: cmp r13, rax
    *(bytes<0>*)<sym> = 0x395cbefb2aa91ae7;

    // 0x1809eae3a: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1809eae4f: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t294;
    *(uint8_t*)0x7fff001fed4e = t295;
    *(uint8_t*)0x7fff001fed4d = t296;
    *(uint8_t*)0x7fff001fed4c = t297;
    *(uint8_t*)0x7fff001fed4b = t298;
    *(uint8_t*)0x7fff001fed4a = t299;
    *(uint8_t*)0x7fff001fed49 = t300;
    *(uint64_t*)0x7fff001fed48 = v2927;

    // 0x1809eae66: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t301;
    *(uint8_t*)0x7fff001fee1e = t302;
    *(uint8_t*)0x7fff001fee1d = t303;
    *(uint8_t*)0x7fff001fee1c = t304;
    *(uint8_t*)0x7fff001fee1b = t305;
    *(uint8_t*)0x7fff001fee1a = t306;
    *(uint8_t*)0x7fff001fee19 = t307;
    *(uint64_t*)0x7fff001fee18 = v2942;

    // 0x1809eae72: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t308;
    *(uint8_t*)0x7fff001fed36 = t309;
    *(uint8_t*)0x7fff001fed35 = t310;
    *(uint8_t*)0x7fff001fed34 = t311;
    *(uint8_t*)0x7fff001fed33 = t312;
    *(uint8_t*)0x7fff001fed32 = t313;
    *(uint8_t*)0x7fff001fed31 = t314;
    *(uint64_t*)0x7fff001fed30 = v2955;

    // 0x1809eae81: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x60;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x4;
    *(uint64_t*)0x7fff001fed38 = v2968;

    // 0x1809eae90: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = t315;
    *(uint8_t*)0x7fff001fed2e = t316;
    *(uint8_t*)0x7fff001fed2d = t317;
    *(uint8_t*)0x7fff001fed2c = t318;
    *(uint8_t*)0x7fff001fed2b = t319;
    *(uint8_t*)0x7fff001fed2a = t320;
    *(uint8_t*)0x7fff001fed29 = t321;
    *(uint64_t*)0x7fff001fed28 = v2981;

    // 0x1809eae9f: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t322;
    *(uint8_t*)0x7fff001fed66 = t323;
    *(uint8_t*)0x7fff001fed65 = t324;
    *(uint8_t*)0x7fff001fed64 = t325;
    *(uint8_t*)0x7fff001fed63 = t326;
    *(uint8_t*)0x7fff001fed62 = t327;
    *(uint8_t*)0x7fff001fed61 = t328;
    *(uint64_t*)0x7fff001fed60 = v2994;

    // 0x1809eaeae: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3007;

    // 0x1809eaeba: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t329;
    *(uint8_t*)0x7fff001fee0e = t330;
    *(uint8_t*)0x7fff001fee0d = t331;
    *(uint8_t*)0x7fff001fee0c = t332;
    *(uint8_t*)0x7fff001fee0b = t333;
    *(uint8_t*)0x7fff001fee0a = t334;
    *(uint8_t*)0x7fff001fee09 = t335;
    *(uint64_t*)0x7fff001fee08 = v3020;

    // 0x1809eaed7: cmp r8, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809eaf0c: mov qword ptr [rsi + rdx], r8
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x80;
    *(uint8_t*)0x1a = 0x31;
    *(uint8_t*)0x19 = 0xfc;
    *(uint64_t*)0x18 = v3102;

    // 0x1809eaf34: mov qword ptr [rdx + rax], rsi
    *(uint8_t*)0x7 = 0xe8;
    *(uint8_t*)0x6 = 0x9e;
    *(uint8_t*)0x5 = 0x12;
    *(uint8_t*)0x4 = 0x19;
    *(uint8_t*)0x3 = 0xca;
    *(uint8_t*)0x2 = 0x38;
    *(uint8_t*)0x1 = 0xec;
    *(uint64_t*)0x0 = v3146;

    // 0x1809eaf82: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0xfd;
    *(uint8_t*)0x7fff001fed6a = 0x9e;
    *(uint8_t*)0x7fff001fed69 = 0x5c;
    *(uint64_t*)0x7fff001fed68 = v3249;

    // 0x1809eaf93: mov qword ptr [rdx + rax], rsi
    *(uint8_t*)0x180320bff = 0x0;
    *(uint8_t*)0x180320bfe = 0x0;
    *(uint8_t*)0x180320bfd = 0x0;
    *(uint8_t*)0x180320bfc = 0x0;
    *(uint8_t*)0x180320bfb = 0xfd;
    *(uint8_t*)0x180320bfa = 0x9e;
    *(uint8_t*)0x180320bf9 = 0x5c;
    *(uint64_t*)0x180320bf8 = v3249;

    // 0x1809eafae: cmp r13, rax
    *(bytes<0>*)<sym> = 0x58e9cba6f93ca82d;

    // 0x1809eafb1: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x1809eafc2: cmp r13, rsi
    *(bytes<0>*)<sym> = 0x58e9cba6f93ca82e;

    // 0x1809eafea: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v3321;

    // 0x1809eb011: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v2896;

    // 0x1809eb03c: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x7f;
    *(uint8_t*)0x7fff001fed42 = 0xff;
    *(uint8_t*)0x7fff001fed41 = 0xb6;
    *(uint64_t*)0x7fff001fed40 = v2818;

    // 0x1809eb106: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3689;

    // 0x1809eb15a: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t336;
    *(uint8_t*)0x7fff001fed8e = t337;
    *(uint8_t*)0x7fff001fed8d = t338;
    *(uint8_t*)0x7fff001fed8c = t339;
    *(uint8_t*)0x7fff001fed8b = t340;
    *(uint8_t*)0x7fff001fed8a = t341;
    *(uint8_t*)0x7fff001fed89 = t342;
    *(uint64_t*)0x7fff001fed88 = v3785;

    // 0x1809eb205: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t343;
    *(uint8_t*)0x7fff001fed7e = t344;
    *(uint8_t*)0x7fff001fed7d = t345;
    *(uint8_t*)0x7fff001fed7c = t346;
    *(uint8_t*)0x7fff001fed7b = t347;
    *(uint8_t*)0x7fff001fed7a = t348;
    *(uint8_t*)0x7fff001fed79 = t349;
    *(uint64_t*)0x7fff001fed78 = v3983;

    // 0x1809eb223: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t350;
    *(uint8_t*)0x7fff001fed76 = t351;
    *(uint8_t*)0x7fff001fed75 = t352;
    *(uint8_t*)0x7fff001fed74 = t353;
    *(uint8_t*)0x7fff001fed73 = t354;
    *(uint8_t*)0x7fff001fed72 = t355;
    *(uint8_t*)0x7fff001fed71 = t356;
    *(uint64_t*)0x7fff001fed70 = v4021;

    // 0x1809eb261: mov qword ptr [rcx + rsi], r8
    *(uint8_t*)0x180320c07 = 0x0;
    *(uint8_t*)0x180320c06 = 0x0;
    *(uint8_t*)0x180320c05 = 0x0;
    *(uint8_t*)0x180320c04 = 0x0;
    *(uint8_t*)0x180320c03 = 0x79;
    *(uint8_t*)0x180320c02 = 0x17;
    *(uint8_t*)0x180320c01 = 0x59;
    *(uint64_t*)0x180320c00 = v3536;

    // 0x1809eb27e: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t357;
    *(uint8_t*)0x7fff001fed86 = t358;
    *(uint8_t*)0x7fff001fed85 = t359;
    *(uint8_t*)0x7fff001fed84 = t360;
    *(uint8_t*)0x7fff001fed83 = t361;
    *(uint8_t*)0x7fff001fed82 = t362;
    *(uint8_t*)0x7fff001fed81 = t363;
    *(uint64_t*)0x7fff001fed80 = v4135;

    // 0x1809eb2b0: and r10d, ebx
    *(bytes<0>*)<sym> = t364;

    // 0x1809eb2b6: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = t365;
    *(uint8_t*)0x7fff001fedd6 = t366;
    *(uint8_t*)0x7fff001fedd5 = t367;
    *(uint8_t*)0x7fff001fedd4 = t368;
    *(uint8_t*)0x7fff001fedd3 = t369;
    *(uint8_t*)0x7fff001fedd2 = t370;
    *(uint8_t*)0x7fff001fedd1 = t371;
    *(uint64_t*)0x7fff001fedd0 = v4198;

    // 0x1809eb386: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4445;

    // 0x1809eb3b6: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t372;
    *(uint8_t*)0x7fff001fee2e = t372;

    // 0x1809eb3ba: and ecx, r10d
    *(bytes<0>*)<sym> = t373;

    // 0x1809eb3c0: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t374;
    *(uint8_t*)0x7fff001fedde = t375;
    *(uint8_t*)0x7fff001feddd = t376;
    *(uint8_t*)0x7fff001feddc = t377;
    *(uint8_t*)0x7fff001feddb = t378;
    *(uint8_t*)0x7fff001fedda = t379;
    *(uint8_t*)0x7fff001fedd9 = t380;
    *(uint64_t*)0x7fff001fedd8 = v4497;

    // 0x1809eb4c4: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = 0xba;
    *(uint8_t*)0x7fff001feda6 = 0xea;
    *(uint8_t*)0x7fff001feda5 = 0xc2;
    *(uint8_t*)0x7fff001feda4 = 0xc4;
    *(uint8_t*)0x7fff001feda3 = 0xeb;
    *(uint8_t*)0x7fff001feda2 = 0x66;
    *(uint8_t*)0x7fff001feda1 = 0x76;
    *(uint64_t*)0x7fff001feda0 = v2835;

    // 0x1809eb4e2: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4847;

    // 0x1809eb4f0: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0xf7;
    *(uint8_t*)0x7fff001fedae = 0x70;
    *(uint8_t*)0x7fff001fedad = 0xff;
    *(uint8_t*)0x7fff001fedac = 0xfd;
    *(uint8_t*)0x7fff001fedab = 0xcb;
    *(uint8_t*)0x7fff001fedaa = 0x73;
    *(uint8_t*)0x7fff001feda9 = 0x72;
    *(uint64_t*)0x7fff001feda8 = v4866;

    // 0x1809eb53b: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x55;
    *(uint8_t*)0x7fff001fedbe = 0x79;
    *(uint8_t*)0x7fff001fedbd = 0x79;
    *(uint8_t*)0x7fff001fedbc = 0x72;
    *(uint8_t*)0x7fff001fedbb = 0x2b;
    *(uint8_t*)0x7fff001fedba = 0x86;
    *(uint8_t*)0x7fff001fedb9 = 0xe4;
    *(uint64_t*)0x7fff001fedb8 = v4960;

    // 0x1809eb573: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5024;

    // 0x1809eb581: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x7b;
    *(uint8_t*)0x7fff001fed9e = 0x55;
    *(uint8_t*)0x7fff001fed9d = 0x56;
    *(uint8_t*)0x7fff001fed9c = 0xf8;
    *(uint8_t*)0x7fff001fed9b = 0xf0;
    *(uint8_t*)0x7fff001fed9a = 0xc0;
    *(uint8_t*)0x7fff001fed99 = 0x65;
    *(uint64_t*)0x7fff001fed98 = v5055;

    // 0x1809eb66e: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5325;

    // 0x1809eb686: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xee;
    *(uint64_t*)0x7fff001fede0 = v2673;

    // 0x1809eb690: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5223;

    // 0x1809eb6c6: cmp r14, rax
    *(bytes<0>*)<sym> = 0x402e51bf97fc14af;

    // 0x1809eb6d5: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0xe8;
    *(uint8_t*)0x7fff001fee06 = 0x9e;
    *(uint8_t*)0x7fff001fee05 = 0x12;
    *(uint8_t*)0x7fff001fee04 = 0x19;
    *(uint8_t*)0x7fff001fee03 = 0xca;
    *(uint8_t*)0x7fff001fee02 = 0x38;
    *(uint8_t*)0x7fff001fee01 = 0xec;
    *(uint64_t*)0x7fff001fee00 = v5461;

    // 0x1809eb75e: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5524;

    // 0x1809eb765: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = t381;
    *(uint8_t*)0x7fff001fee0e = t382;
    *(uint8_t*)0x7fff001fee0d = t383;
    *(uint8_t*)0x7fff001fee0c = t384;
    *(uint8_t*)0x7fff001fee0b = t385;
    *(uint8_t*)0x7fff001fee0a = t386;
    *(uint8_t*)0x7fff001fee09 = t387;
    *(uint64_t*)0x7fff001fee08 = v5636;

    // 0x1809eb784: and edi, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t388;

    // 0x1809eb787: or edi, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t389;

    // 0x1809eb80a: mov qword ptr [r14], r12
    *(uint8_t*)0x7fff001fee47 = t381;
    *(uint8_t*)0x7fff001fee46 = t382;
    *(uint8_t*)0x7fff001fee45 = t383;
    *(uint8_t*)0x7fff001fee44 = t384;
    *(uint8_t*)0x7fff001fee43 = t385;
    *(uint8_t*)0x7fff001fee42 = t386;
    *(uint8_t*)0x7fff001fee41 = t387;
    *(uint64_t*)0x7fff001fee40 = v5636;

    // 0x1809eb80d: mov qword ptr [r14 + 0x38], r11
    *(uint8_t*)0x7fff001fee7f = t390;
    *(uint8_t*)0x7fff001fee7e = t391;
    *(uint8_t*)0x7fff001fee7d = t392;
    *(uint8_t*)0x7fff001fee7c = t393;
    *(uint8_t*)0x7fff001fee7b = t394;
    *(uint8_t*)0x7fff001fee7a = t395;
    *(uint8_t*)0x7fff001fee79 = t396;
    *(uint64_t*)0x7fff001fee78 = v5791;

    // 0x1809eb81c: or esi, r11d
    *(bytes<0>*)<sym> = t397;

    // 0x1809eb81f: movzx r8d, al
    *(bytes<0>*)<sym> = t372;
    *(bytes<0>*)<sym> = t398;

    // 0x1809eb823: and r8d, esi
    *(bytes<0>*)<sym> = t399;

    // 0x1809eb829: or r8d, r12d
    *(bytes<0>*)<sym> = t400;

    // 0x1809eb82f: mov dword ptr [rbp - 0x18], eax
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint32_t*)0x7fff001fee18 = 0x1;

    // 0x1809eb832: and r8d, eax
    *(bytes<0>*)<sym> = t401;

    // 0x1809eb83f: mov qword ptr [r14 + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t402;
    *(uint8_t*)0x7fff001feebe = t403;
    *(uint8_t*)0x7fff001feebd = t404;
    *(uint8_t*)0x7fff001feebc = t405;
    *(uint8_t*)0x7fff001feebb = t406;
    *(uint8_t*)0x7fff001feeba = t407;
    *(uint8_t*)0x7fff001feeb9 = t408;
    *(uint64_t*)0x7fff001feeb8 = v5947;

    // 0x1809eb883: mov qword ptr [r14 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t409;
    *(uint8_t*)0x7fff001feec6 = t410;
    *(uint8_t*)0x7fff001feec5 = t411;
    *(uint8_t*)0x7fff001feec4 = t412;
    *(uint8_t*)0x7fff001feec3 = t413;
    *(uint8_t*)0x7fff001feec2 = t414;
    *(uint8_t*)0x7fff001feec1 = t415;
    *(uint64_t*)0x7fff001feec0 = v6060;

    // 0x1809eb935: mov qword ptr [r15 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t416;
    *(uint8_t*)0x7fff001fef0e = t417;
    *(uint8_t*)0x7fff001fef0d = t418;
    *(uint8_t*)0x7fff001fef0c = t419;
    *(uint8_t*)0x7fff001fef0b = t420;
    *(uint8_t*)0x7fff001fef0a = t421;
    *(uint8_t*)0x7fff001fef09 = t422;
    *(uint64_t*)0x7fff001fef08 = v6271;

    // 0x1809eb986: mov qword ptr [r15 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x80;
    *(uint8_t*)0x7fff001fefb2 = 0xb6;
    *(uint8_t*)0x7fff001fefb1 = 0x46;
    *(uint64_t*)0x7fff001fefb0 = v6362;

    // 0x1809eb9c3: mov qword ptr [r15 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xc7;
    *(uint8_t*)0x7fff001fefde = 0x6d;
    *(uint8_t*)0x7fff001fefdd = 0x1b;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0xc0;
    *(uint8_t*)0x7fff001fefda = 0x1a;
    *(uint8_t*)0x7fff001fefd9 = 0x1a;
    *(uint64_t*)0x7fff001fefd8 = v6427;

    // 0x1803a8b3d: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x8b;
    *(uint64_t*)0x7fff001fee38 = 0x1803a8b42;

    // 0x1803a8b4a: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x8b;
    *(uint64_t*)0x7fff001feff8 = 0x1803a8b4f;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t423;
    *(uint8_t*)0x7fff001feff6 = t424;
    *(uint8_t*)0x7fff001feff5 = t425;
    *(uint8_t*)0x7fff001feff4 = t426;
    *(uint8_t*)0x7fff001feff3 = t427;
    *(uint8_t*)0x7fff001feff2 = t428;
    *(uint8_t*)0x7fff001feff1 = t429;
    *(uint64_t*)0x7fff001feff0 = v6700;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t430;
    *(uint8_t*)0x7fff001fefee = t431;
    *(uint8_t*)0x7fff001fefed = t432;
    *(uint8_t*)0x7fff001fefec = t433;
    *(uint8_t*)0x7fff001fefeb = t434;
    *(uint8_t*)0x7fff001fefea = t435;
    *(uint8_t*)0x7fff001fefe9 = t436;
    *(uint64_t*)0x7fff001fefe8 = v6658;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t437;
    *(uint8_t*)0x7fff001fefe6 = t438;
    *(uint8_t*)0x7fff001fefe5 = t439;
    *(uint8_t*)0x7fff001fefe4 = t440;
    *(uint8_t*)0x7fff001fefe3 = t441;
    *(uint8_t*)0x7fff001fefe2 = t442;
    *(uint8_t*)0x7fff001fefe1 = t443;
    *(uint64_t*)0x7fff001fefe0 = v6692;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v6686;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t444;
```
