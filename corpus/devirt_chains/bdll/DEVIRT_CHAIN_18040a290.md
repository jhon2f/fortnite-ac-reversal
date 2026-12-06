# Devirtualized pseudocode — chain bdll_18040a290

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18040a290` |
| seed | `0x62583adcb6a018db` |
| insns_emulated | `874` |
| expected_insns | `782` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 779 |
| raw mem_writes | 1030 |
| stmts after lifting | 1809 |
| constant-only writes before fold | 1027 |
| constant-only writes after fold  | 1027 |
| byte-stores coalesced | 100 |
| stmts killed by DCE | 465 |
| CSE duplicate RHS avoided | 18 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.04 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0x0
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
   t12 = (v3777 + v3731)
   t13 = (v3770 ^ v3748)
   t14 = (v3804 * v3735)
   t15 = (v3817 ^ v3815)
   t16 = (v3819 * v3815)
   t17 = (v3830 >> 0x3c)
   t18 = (v3839 >> 0x20)
   t19 = (v3841 >> (zext<64>(extract<7:0>(v3832)) & 0x3f))
   t20 = (v3848 ^ v3826)
   t21 = (v3855 * v3815)
   t22 = (v3862 ^ v3811)
   t23 = (v3875 ^ v3873)
   t24 = (v3877 * v3873)
   t25 = (v3888 >> 0x3c)
   t26 = (v3897 >> 0x20)
   t27 = (v3899 >> (zext<64>(extract<7:0>(v3890)) & 0x3f))
   t28 = (v3913 + v3866)
   t29 = (v3906 ^ v3884)
   t30 = (v3923 * v3873)
   t31 = (v3930 ^ v3811)
   t32 = (v3943 ^ v3941)
   t33 = (v3945 * v3941)
   t34 = (v3956 >> 0x3c)
   t35 = (v3965 >> 0x20)
   t36 = (v3967 >> (zext<64>(extract<7:0>(v3958)) & 0x3f))
   t37 = (v3981 ^ v3934)
   t38 = (v3974 ^ v3952)
   t39 = (v4001 * v3941)
   t40 = (v4008 ^ v3811)
   t41 = (v4019 ^ v4012)
   t42 = (v4021 | v3983)
   t43 = concat(0x0, ((v4051 == 1) ? 0x1 : 0x0))
   t44 = (v4057 ^ v4055)
   t45 = (v4059 * v4055)
   t46 = (v4070 >> 0x3c)
   t47 = (v4079 >> 0x20)
   t48 = (v4081 >> (zext<64>(extract<7:0>(v4072)) & 0x3f))
   t49 = (v4088 ^ v4066)
   t50 = (v4108 * v4055)
   t51 = (v4115 ^ v3811)
   t52 = (v4126 ^ v4119)
   t53 = concat(0x0, ((v4140 == 1) ? 0x1 : 0x0))
   t54 = (v4159 ^ v4157)
   t55 = (v4161 * v4157)
   t56 = (v4172 >> 0x3c)
   t57 = (v4181 >> 0x20)
   t58 = (v4183 >> (zext<64>(extract<7:0>(v4174)) & 0x3f))
   t59 = zext<?>(v4197)
   t60 = (v4190 ^ v4168)
   t61 = (v4218 * v4157)
   t62 = (v4231 ^ v4229)
   t63 = (v4233 * v4229)
   t64 = (v4244 >> 0x3c)
   t65 = (v4253 >> 0x20)
   t66 = (v4255 >> (zext<64>(extract<7:0>(v4246)) & 0x3f))
   t67 = (v4262 ^ v4240)
   t68 = (v4269 * v4229)
   t69 = (v4276 ^ v4225)
   t70 = (v4287 ^ v4280)
   t71 = (v4298 ^ v4296)
   t72 = (v4300 * v4296)
   t73 = (v4311 >> 0x3c)
   t74 = (v4320 >> 0x20)
   t75 = (v4322 >> (zext<64>(extract<7:0>(v4313)) & 0x3f))
   t76 = (v4329 ^ v4307)
   t77 = (v4336 * v4296)
   t78 = (v4343 ^ v4225)
   t79 = (v4356 ^ v4354)
   t80 = (v4358 * v4354)
   t81 = (v4369 >> 0x3c)
   t82 = (v4378 >> 0x20)
   t83 = (v4380 >> (zext<64>(extract<7:0>(v4371)) & 0x3f))
   t84 = (v4394 ^ v4347)
   t85 = (v4396 | v4289)
   t86 = (v4387 ^ v4365)
   t87 = (v4410 * v4354)
   t88 = (v4417 ^ v4225)
   t89 = (v4428 ^ v4421)
   t90 = (v3915 * v4205)
   t91 = (v4463 - v4437)
   t92 = (v4430 | v4403)
   t93 = concat(0x0, ((v4482 == 1) ? 0x1 : 0x0))
   t94 = (v4518 ^ v4516)
   t95 = (v4520 * v4516)
   t96 = (v4531 >> 0x3c)
   t97 = (v4540 >> 0x20)
   t98 = (v4542 >> (zext<64>(extract<7:0>(v4533)) & 0x3f))
   t99 = (v4549 ^ v4527)
  t100 = (v4556 * v4516)
  t101 = (v4563 ^ v4225)
  t102 = (v4567 - v4574)
  t103 = (v4590 + v4582)
  t104 = (v4836 - v4646)
  t105 = (v5072 - v4646)
  t106 = (v5130 + v5082)
  t107 = (v5314 - v5306)
  t108 = (v5548 - v4646)
  t109 = (v5582 + v5574)
  t110 = (v5306 + v2792)
  t111 = (v5608 + v5600)
  t112 = (v5654 - v5656)
  t113 = zext<?>(v5679)
  t114 = (v5694 * v5658)
  t115 = (v5477 - v5656)
  t116 = (v5700 - v5696)
  t117 = (v5730 + v5722)
  t118 = (v5658 - v5722)
  t119 = -(v5762)
  t120 = (v5799 - v5797)
  t121 = concat(extract<63:8>(v5754), 0x1)
  t122 = (v5820 | v3983)
  t123 = concat(0xf779ffffebf7f6, ((v4482 == 0) ? 0x1 : 0x0))
  t124 = concat(0xf779ffffebf7f6, (((v4482 == 0) ? 0x1 : 0x0) | 0x1))
  t125 = (v5822 | v4021)
  t126 = concat(0x0, ((v5857 == 0) ? 0x1 : 0x0))
  t127 = zext<?>(v5887)
  t128 = zext<?>(v5896)
  t129 = zext<?>(v5899)
  t130 = zext<?>(v5925)
  t131 = (v5933 * v5801)
  t132 = (v5940 + v5797)
  t133 = (v5687 * v5967)
  t134 = (v5981 - v5975)
  t135 = (v5967 - v6001)
  t136 = -(v6037)
  t137 = (v6078 - v6076)
  t138 = (v6088 * v6090)
  t139 = (v6096 * v6090)
  t140 = (v6090 * v6080)
  t141 = (v6076 + v6102)
  t142 = (v6114 - v6106)
  t143 = (v6124 + v6098)
  t144 = (v6080 - v6144)
  t145 = (v6176 - v6160)
  t146 = concat(extract<63:8>(v6248), 0x34)
  t147 = concat(extract<63:8>(v6248), 0x35)
  t148 = (v6451 + v6443)
  t149 = (v6473 + v6465)
  t150 = (v6495 + v6487)
  t151 = (v6517 + v6509)
  t152 = (v6539 + v6531)
  t153 = (v6092 + v2818)
  t154 = (v6609 + v6601)
  t155 = (v6611 + v5635)
  t156 = (v6775 * v6773)
  t157 = (v6781 >> 0x20)
  t158 = (v6790 >> 0x3c)
  t159 = (v6783 >> (zext<64>(extract<7:0>(v6792)) & 0x3f))
  t160 = (v6799 ^ v6777)
  t161 = (v6806 * v6773)
  t162 = (v6813 ^ v6771)
  t163 = (v6824 * v6817)
  t164 = (v6830 ^ v6826)
  t165 = (v6817 * v6847)
  t166 = (v6853 ^ v6849)
  t167 = (v6872 * v6769)
  t168 = extract<127:64>((zext<?>(v6872) * zext<?>(v6769)))
  t169 = extract<63:0>(bvudiv(concat(v6875, v6874), zext<?>(v6661)))
  t170 = extract<63:0>(bvurem(concat(v6875, v6874), zext<?>(v6661)))
  t171 = extract<63:56>(v2059)
  t172 = extract<55:48>(v2059)
  t173 = extract<47:40>(v2059)
  t174 = extract<39:32>(v2059)
  t175 = extract<31:24>(v2059)
  t176 = extract<23:16>(v2059)
  t177 = extract<15:8>(v2059)
  t178 = extract<63:56>(v2050)
  t179 = extract<55:48>(v2050)
  t180 = extract<47:40>(v2050)
  t181 = extract<39:32>(v2050)
  t182 = extract<31:24>(v2050)
  t183 = extract<23:16>(v2050)
  t184 = extract<15:8>(v2050)
  t185 = extract<63:56>(v2056)
  t186 = extract<55:48>(v2056)
  t187 = extract<47:40>(v2056)
  t188 = extract<39:32>(v2056)
  t189 = extract<31:24>(v2056)
  t190 = extract<23:16>(v2056)
  t191 = extract<15:8>(v2056)
  t192 = extract<63:56>(v2048)
  t193 = extract<55:48>(v2048)
  t194 = extract<47:40>(v2048)
  t195 = extract<39:32>(v2048)
  t196 = extract<31:24>(v2048)
  t197 = extract<23:16>(v2048)
  t198 = extract<15:8>(v2048)
  t199 = extract<63:56>(v2049)
  t200 = extract<55:48>(v2049)
  t201 = extract<47:40>(v2049)
  t202 = extract<39:32>(v2049)
  t203 = extract<31:24>(v2049)
  t204 = extract<23:16>(v2049)
  t205 = extract<15:8>(v2049)
  t206 = extract<63:56>(v2055)
  t207 = extract<55:48>(v2055)
  t208 = extract<47:40>(v2055)
  t209 = extract<39:32>(v2055)
  t210 = extract<31:24>(v2055)
  t211 = extract<23:16>(v2055)
  t212 = extract<15:8>(v2055)
  t213 = extract<63:56>(v2054)
  t214 = extract<55:48>(v2054)
  t215 = extract<47:40>(v2054)
  t216 = extract<39:32>(v2054)
  t217 = extract<31:24>(v2054)
  t218 = extract<23:16>(v2054)
  t219 = extract<15:8>(v2054)
  t220 = extract<63:56>(v2051)
  t221 = extract<55:48>(v2051)
  t222 = extract<47:40>(v2051)
  t223 = extract<39:32>(v2051)
  t224 = extract<31:24>(v2051)
  t225 = extract<23:16>(v2051)
  t226 = extract<15:8>(v2051)
  t227 = extract<63:56>(v2247)
  t228 = extract<55:48>(v2247)
  t229 = extract<47:40>(v2247)
  t230 = extract<39:32>(v2247)
  t231 = extract<31:24>(v2247)
  t232 = extract<23:16>(v2247)
  t233 = extract<15:8>(v2247)
  t234 = extract<63:56>(v2058)
  t235 = extract<55:48>(v2058)
  t236 = extract<47:40>(v2058)
  t237 = extract<39:32>(v2058)
  t238 = extract<31:24>(v2058)
  t239 = extract<23:16>(v2058)
  t240 = extract<15:8>(v2058)
  t241 = extract<63:56>(v2053)
  t242 = extract<55:48>(v2053)
  t243 = extract<47:40>(v2053)
  t244 = extract<39:32>(v2053)
  t245 = extract<31:24>(v2053)
  t246 = extract<23:16>(v2053)
  t247 = extract<15:8>(v2053)
  t248 = extract<63:56>(v2057)
  t249 = extract<55:48>(v2057)
  t250 = extract<47:40>(v2057)
  t251 = extract<39:32>(v2057)
  t252 = extract<31:24>(v2057)
  t253 = extract<23:16>(v2057)
  t254 = extract<15:8>(v2057)
  t255 = extract<63:56>(v2805)
  t256 = extract<55:48>(v2805)
  t257 = extract<47:40>(v2805)
  t258 = extract<39:32>(v2805)
  t259 = extract<31:24>(v2805)
  t260 = extract<23:16>(v2805)
  t261 = extract<15:8>(v2805)
  t262 = extract<63:56>(v2820)
  t263 = extract<55:48>(v2820)
  t264 = extract<47:40>(v2820)
  t265 = extract<39:32>(v2820)
  t266 = extract<31:24>(v2820)
  t267 = extract<23:16>(v2820)
  t268 = extract<15:8>(v2820)
  t269 = extract<63:56>(v2927)
  t270 = extract<55:48>(v2927)
  t271 = extract<47:40>(v2927)
  t272 = extract<39:32>(v2927)
  t273 = extract<31:24>(v2927)
  t274 = extract<23:16>(v2927)
  t275 = extract<15:8>(v2927)
  t276 = extract<63:56>(v2942)
  t277 = extract<55:48>(v2942)
  t278 = extract<47:40>(v2942)
  t279 = extract<39:32>(v2942)
  t280 = extract<31:24>(v2942)
  t281 = extract<23:16>(v2942)
  t282 = extract<15:8>(v2942)
  t283 = extract<63:56>(v2955)
  t284 = extract<55:48>(v2955)
  t285 = extract<47:40>(v2955)
  t286 = extract<39:32>(v2955)
  t287 = extract<31:24>(v2955)
  t288 = extract<23:16>(v2955)
  t289 = extract<15:8>(v2955)
  t290 = extract<63:56>(v2981)
  t291 = extract<55:48>(v2981)
  t292 = extract<47:40>(v2981)
  t293 = extract<39:32>(v2981)
  t294 = extract<31:24>(v2981)
  t295 = extract<23:16>(v2981)
  t296 = extract<15:8>(v2981)
  t297 = extract<63:56>(v2994)
  t298 = extract<55:48>(v2994)
  t299 = extract<47:40>(v2994)
  t300 = extract<39:32>(v2994)
  t301 = extract<31:24>(v2994)
  t302 = extract<23:16>(v2994)
  t303 = extract<15:8>(v2994)
  t304 = extract<63:56>(v3020)
  t305 = extract<55:48>(v3020)
  t306 = extract<47:40>(v3020)
  t307 = extract<39:32>(v3020)
  t308 = extract<31:24>(v3020)
  t309 = extract<23:16>(v3020)
  t310 = extract<15:8>(v3020)
  t311 = extract<63:56>(v3689)
  t312 = extract<55:48>(v3689)
  t313 = extract<47:40>(v3689)
  t314 = extract<39:32>(v3689)
  t315 = extract<31:24>(v3689)
  t316 = extract<23:16>(v3689)
  t317 = extract<15:8>(v3689)
  t318 = extract<63:56>(v3785)
  t319 = extract<55:48>(v3785)
  t320 = extract<47:40>(v3785)
  t321 = extract<39:32>(v3785)
  t322 = extract<31:24>(v3785)
  t323 = extract<23:16>(v3785)
  t324 = extract<15:8>(v3785)
  t325 = extract<63:56>(v3983)
  t326 = extract<55:48>(v3983)
  t327 = extract<47:40>(v3983)
  t328 = extract<39:32>(v3983)
  t329 = extract<31:24>(v3983)
  t330 = extract<23:16>(v3983)
  t331 = extract<15:8>(v3983)
  t332 = extract<63:56>(v4021)
  t333 = extract<55:48>(v4021)
  t334 = extract<47:40>(v4021)
  t335 = extract<39:32>(v4021)
  t336 = extract<31:24>(v4021)
  t337 = extract<23:16>(v4021)
  t338 = extract<15:8>(v4021)
  t339 = extract<63:56>(v4135)
  t340 = extract<55:48>(v4135)
  t341 = extract<47:40>(v4135)
  t342 = extract<39:32>(v4135)
  t343 = extract<31:24>(v4135)
  t344 = extract<23:16>(v4135)
  t345 = extract<15:8>(v4135)
  t346 = (extract<31:0>(v4155) & extract<31:0>(v4053))
  t347 = extract<63:56>(v4198)
  t348 = extract<55:48>(v4198)
  t349 = extract<47:40>(v4198)
  t350 = extract<39:32>(v4198)
  t351 = extract<31:24>(v4197)
  t352 = extract<23:16>(v4197)
  t353 = extract<15:8>(v4197)
  t354 = ((v4482 == 0) ? 0x1 : 0x0)
  t355 = extract<63:56>(v5635)
  t356 = extract<55:48>(v5635)
  t357 = extract<47:40>(v5635)
  t358 = extract<39:32>(v5635)
  t359 = extract<31:24>(v5635)
  t360 = extract<23:16>(v5635)
  t361 = extract<15:8>(v5635)
  t362 = (0x35 & v4197)
  t363 = extract<63:56>(v5789)
  t364 = extract<55:48>(v5789)
  t365 = extract<47:40>(v5789)
  t366 = extract<39:32>(v5789)
  t367 = extract<31:24>(v5789)
  t368 = extract<23:16>(v5789)
  t369 = extract<15:8>(v5789)
  t370 = extract<31:0>(v5883)
  t371 = (((v4482 == 0) ? 0x1 : 0x0) | 0x1)
  t372 = zext<?>(v5895)
  t373 = (v5896 & v5887)
  t374 = (v5899 & 0x1)
  t375 = extract<63:56>(v5944)
  t376 = extract<55:48>(v5944)
  t377 = extract<47:40>(v5944)
  t378 = extract<39:32>(v5944)
  t379 = extract<31:24>(v5944)
  t380 = extract<23:16>(v5944)
  t381 = extract<15:8>(v5944)
  t382 = extract<63:56>(v6057)
  t383 = extract<55:48>(v6057)
  t384 = extract<47:40>(v6057)
  t385 = extract<39:32>(v6057)
  t386 = extract<31:24>(v6057)
  t387 = extract<23:16>(v6057)
  t388 = extract<15:8>(v6057)
  t389 = extract<63:56>(v6268)
  t390 = extract<55:48>(v6268)
  t391 = extract<47:40>(v6268)
  t392 = extract<39:32>(v6268)
  t393 = extract<31:24>(v6268)
  t394 = extract<23:16>(v6268)
  t395 = extract<15:8>(v6268)
  t396 = extract<63:56>(v6697)
  t397 = extract<55:48>(v6697)
  t398 = extract<47:40>(v6697)
  t399 = extract<39:32>(v6697)
  t400 = extract<31:24>(v6697)
  t401 = extract<23:16>(v6697)
  t402 = extract<15:8>(v6697)
  t403 = extract<63:56>(v6655)
  t404 = extract<55:48>(v6655)
  t405 = extract<47:40>(v6655)
  t406 = extract<39:32>(v6655)
  t407 = extract<31:24>(v6655)
  t408 = extract<23:16>(v6655)
  t409 = extract<15:8>(v6655)
  t410 = extract<63:56>(v6689)
  t411 = extract<55:48>(v6689)
  t412 = extract<47:40>(v6689)
  t413 = extract<39:32>(v6689)
  t414 = extract<31:24>(v6689)
  t415 = extract<23:16>(v6689)
  t416 = extract<15:8>(v6689)
  t417 = (v6683 & v6832)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180bf3719: mov rax, qword ptr [r12]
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

    // 0x1809eae43: imul rsi, rdi
    rsi = v2841;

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

    // 0x1809eaf08: imul rsi, rdi
    rsi = v3112;

    // 0x1809eaf2a: mov rdx, rcx
    rdx = v2837;

    // 0x1809eaf2d: sub rdx, rax
    rdx = t2;

    // 0x1809eaf30: imul rdx, rdi
    rdx = v3156;

    // 0x1809eaf45: mov r9, rcx
    r9 = v2837;

    // 0x1809eaf4b: mov rdx, r9
    rdx = v3190;

    // 0x1809eaf5e: imul rsi, rdi
    rsi = v3210;

    // 0x1809eafee: add rsi, rdx
    rsi = v3283;

    // 0x1809eb00e: mov rax, r14
    rax = v2896;

    // 0x1809eb029: sub rdx, r8
    rdx = v3426;

    // 0x1809eb043: add rsi, r8
    rsi = v3452;

    // 0x1809eb046: mov r14, qword ptr [rbp - 0x30]
    r14 = v2866;

    // 0x1809eb04e: add rsi, r10
    rsi = v3471;

    // 0x1809eb05e: mov r8, qword ptr [rbp - 0x40]
    r8 = v3007;

    // 0x1809eb07f: imul r10, rdi
    r10 = v3514;

    // 0x1809eb0b4: add rdx, r10
    rdx = v3546;

    // 0x1809eb0db: sub r9, r10
    r9 = v3623;

    // 0x1809eb0ee: add rdx, r10
    rdx = v3649;

    // 0x1809eb0f5: add rdx, r11
    rdx = v3657;

    // 0x1809eb0f8: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3020;

    // 0x1809eb0fc: sub rcx, rbx
    rcx = t3;

    // 0x1809eb0ff: mov rax, rdi
    rax = v2921;

    // 0x1809eb102: imul rax, rcx
    rax = v3679;

    // 0x1809eb117: sub rcx, rax
    rcx = t4;

    // 0x1809eb124: add r10, rcx
    r10 = t5;

    // 0x1809eb127: imul r10, rdi
    r10 = v3723;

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
    rax = t12;

    // 0x1809eb161: xor r9, r11
    r9 = t13;

    // 0x1809eb164: imul r9, rdi
    r9 = t14;

    // 0x1809eb172: mov r10, r15
    r10 = v3737;

    // 0x1809eb175: xor r10, rdi
    r10 = t15;

    // 0x1809eb178: imul r10, rdi
    r10 = t16;

    // 0x1809eb17c: mov rcx, r10
    rcx = v3826;

    // 0x1809eb17f: shr rcx, 0x3c
    rcx = t17;

    // 0x1809eb183: mov r11, r10
    r11 = v3826;

    // 0x1809eb186: shr r11, 0x20
    r11 = t18;

    // 0x1809eb18a: shr r11, cl
    r11 = t19;

    // 0x1809eb18d: xor r11, r10
    r11 = t20;

    // 0x1809eb190: imul r11, rdi
    r11 = t21;

    // 0x1809eb194: xor r11, r9
    r11 = t22;

    // 0x1809eb1a1: mov r14, r15
    r14 = v3737;

    // 0x1809eb1a4: xor r14, rbx
    r14 = t23;

    // 0x1809eb1a7: imul r14, rbx
    r14 = t24;

    // 0x1809eb1ab: mov rcx, r14
    rcx = v3884;

    // 0x1809eb1ae: shr rcx, 0x3c
    rcx = t25;

    // 0x1809eb1b2: mov r10, r14
    r10 = v3884;

    // 0x1809eb1b5: shr r10, 0x20
    r10 = t26;

    // 0x1809eb1b9: shr r10, cl
    r10 = t27;

    // 0x1809eb1c6: add rdi, r11
    rdi = t28;

    // 0x1809eb1c9: xor r10, r14
    r10 = t29;

    // 0x1809eb1cc: imul r10, rbx
    r10 = t30;

    // 0x1809eb1d0: xor r10, r9
    r10 = t31;

    // 0x1809eb1dd: mov rbx, r15
    rbx = v3737;

    // 0x1809eb1e0: xor rbx, r11
    rbx = t32;

    // 0x1809eb1e3: imul rbx, r11
    rbx = t33;

    // 0x1809eb1e7: mov rcx, rbx
    rcx = v3952;

    // 0x1809eb1ea: shr rcx, 0x3c
    rcx = t34;

    // 0x1809eb1ee: mov r14, rbx
    r14 = v3952;

    // 0x1809eb1f1: shr r14, 0x20
    r14 = t35;

    // 0x1809eb1f5: shr r14, cl
    r14 = t36;

    // 0x1809eb202: xor rax, r10
    rax = t37;

    // 0x1809eb20c: xor r14, rbx
    r14 = t38;

    // 0x1809eb20f: imul r14, r11
    r14 = t39;

    // 0x1809eb213: xor r14, r9
    r14 = t40;

    // 0x1809eb220: xor rcx, r14
    rcx = t41;

    // 0x1809eb22c: or rcx, rax
    rcx = t42;

    // 0x1809eb22f: sete bl
    rbx = t43;

    // 0x1809eb23c: mov r11, r15
    r11 = v3737;

    // 0x1809eb23f: xor r11, r10
    r11 = t44;

    // 0x1809eb242: imul r11, r10
    r11 = t45;

    // 0x1809eb246: mov rcx, r11
    rcx = v4066;

    // 0x1809eb249: shr rcx, 0x3c
    rcx = t46;

    // 0x1809eb24d: mov r14, r11
    r14 = v4066;

    // 0x1809eb250: shr r14, 0x20
    r14 = t47;

    // 0x1809eb254: shr r14, cl
    r14 = t48;

    // 0x1809eb265: xor r14, r11
    r14 = t49;

    // 0x1809eb268: imul r14, r10
    r14 = t50;

    // 0x1809eb26c: xor r14, r9
    r14 = t51;

    // 0x1809eb27b: xor rax, r14
    rax = t52;

    // 0x1809eb285: sete cl
    rcx = t53;

    // 0x1809eb288: mov r10, rcx
    r10 = v4153;

    // 0x1809eb295: mov r9, r15
    r9 = v3737;

    // 0x1809eb298: xor r9, r8
    r9 = t54;

    // 0x1809eb29b: imul r9, r8
    r9 = t55;

    // 0x1809eb29f: mov rcx, r9
    rcx = v4168;

    // 0x1809eb2a2: shr rcx, 0x3c
    rcx = t56;

    // 0x1809eb2a6: mov rsi, r9
    rsi = v4168;

    // 0x1809eb2a9: shr rsi, 0x20
    rsi = t57;

    // 0x1809eb2ad: shr rsi, cl
    rsi = t58;

    // 0x1809eb2b0: and r10d, ebx
    r10 = t59;

    // 0x1809eb2b3: mov rax, r10
    rax = v4198;

    // 0x1809eb2ba: xor rsi, r9
    rsi = t60;

    // 0x1809eb2bd: imul rsi, r8
    rsi = t61;

    // 0x1809eb2cb: mov r9, r15
    r9 = v3737;

    // 0x1809eb2ce: xor r9, r8
    r9 = t62;

    // 0x1809eb2d1: imul r9, r8
    r9 = t63;

    // 0x1809eb2d5: mov rcx, r9
    rcx = v4240;

    // 0x1809eb2d8: shr rcx, 0x3c
    rcx = t64;

    // 0x1809eb2dc: mov r10, r9
    r10 = v4240;

    // 0x1809eb2df: shr r10, 0x20
    r10 = t65;

    // 0x1809eb2e3: shr r10, cl
    r10 = t66;

    // 0x1809eb2e6: xor r10, r9
    r10 = t67;

    // 0x1809eb2e9: imul r10, r8
    r10 = t68;

    // 0x1809eb2ed: xor r10, rsi
    r10 = t69;

    // 0x1809eb2fa: xor r8, r10
    r8 = t70;

    // 0x1809eb307: mov r11, r15
    r11 = v3737;

    // 0x1809eb30a: xor r11, r10
    r11 = t71;

    // 0x1809eb30d: imul r11, r10
    r11 = t72;

    // 0x1809eb311: mov rcx, r11
    rcx = v4307;

    // 0x1809eb314: shr rcx, 0x3c
    rcx = t73;

    // 0x1809eb318: mov r9, r11
    r9 = v4307;

    // 0x1809eb31b: shr r9, 0x20
    r9 = t74;

    // 0x1809eb31f: shr r9, cl
    r9 = t75;

    // 0x1809eb322: xor r9, r11
    r9 = t76;

    // 0x1809eb325: imul r9, r10
    r9 = t77;

    // 0x1809eb329: xor r9, rsi
    r9 = t78;

    // 0x1809eb336: mov r11, r15
    r11 = v3737;

    // 0x1809eb339: xor r11, r10
    r11 = t79;

    // 0x1809eb33c: imul r11, r10
    r11 = t80;

    // 0x1809eb340: mov rcx, r11
    rcx = v4365;

    // 0x1809eb343: shr rcx, 0x3c
    rcx = t81;

    // 0x1809eb347: mov rbx, r11
    rbx = v4365;

    // 0x1809eb34a: shr rbx, 0x20
    rbx = t82;

    // 0x1809eb34e: shr rbx, cl
    rbx = t83;

    // 0x1809eb35b: xor rcx, r9
    rcx = t84;

    // 0x1809eb35e: or rcx, r8
    rcx = t85;

    // 0x1809eb361: xor rbx, r11
    rbx = t86;

    // 0x1809eb364: imul rbx, r10
    rbx = t87;

    // 0x1809eb368: xor rbx, rsi
    rbx = t88;

    // 0x1809eb375: xor r9, rbx
    r9 = t89;

    // 0x1809eb378: imul rdi, rax
    rdi = t90;

    // 0x1809eb37f: mov r10, qword ptr [rbp - 0x20]
    r10 = v3321;

    // 0x1809eb397: sub r8, rdi
    r8 = t91;

    // 0x1809eb39e: or r9, rcx
    r9 = t92;

    // 0x1809eb3b3: sete cl
    rcx = t93;

    // 0x1809eb3bd: mov r10, rcx
    r10 = v4496;

    // 0x1809eb3ce: mov rdx, r15
    rdx = v3737;

    // 0x1809eb3d1: xor rdx, rax
    rdx = t94;

    // 0x1809eb3d4: imul rdx, rax
    rdx = t95;

    // 0x1809eb3d8: mov rcx, rdx
    rcx = v4527;

    // 0x1809eb3db: shr rcx, 0x3c
    rcx = t96;

    // 0x1809eb3df: mov r9, rdx
    r9 = v4527;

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
    r8 = v4437;

    // 0x1809eb3f6: sub r9, r8
    r9 = t102;

    // 0x1809eb403: add r15, r9
    r15 = t103;

    // 0x1809eb414: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3007;

    // 0x1809eb418: mov rsi, rdi
    rsi = v4606;

    // 0x1809eb41b: xor rsi, rdx
    rsi = v4604;

    // 0x1809eb422: mov rcx, rsi
    rcx = v4617;

    // 0x1809eb429: mov rax, rsi
    rax = v4617;

    // 0x1809eb433: add r15, r8
    r15 = v4574;

    // 0x1809eb447: mov rsi, rdi
    rsi = v4606;

    // 0x1809eb44a: mov r9, rdi
    r9 = v4606;

    // 0x1809eb44d: xor rsi, rdx
    rsi = v4665;

    // 0x1809eb454: mov rcx, rsi
    rcx = v4678;

    // 0x1809eb45b: mov rdi, rsi
    rdi = v4678;

    // 0x1809eb486: mov rdi, r9
    rdi = v4669;

    // 0x1809eb489: xor rdi, rsi
    rdi = v4734;

    // 0x1809eb490: mov rcx, rdi
    rcx = v4745;

    // 0x1809eb497: mov r8, rdi
    r8 = v4745;

    // 0x1809eb4cb: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2896;

    // 0x1809eb4dc: sub r8, r15
    r8 = t104;

    // 0x1809eb4ea: mov r10, r8
    r10 = v4859;

    // 0x1809eb507: mov rdi, r9
    rdi = v4669;

    // 0x1809eb50a: xor rdi, rsi
    rdi = v4892;

    // 0x1809eb511: mov rcx, rdi
    rcx = v4903;

    // 0x1809eb518: mov r8, rdi
    r8 = v4903;

    // 0x1809eb542: mov r8, rcx
    r8 = v4977;

    // 0x1809eb54f: mov rdi, r9
    rdi = v4669;

    // 0x1809eb552: xor rdi, rsi
    rdi = v4981;

    // 0x1809eb559: mov rcx, rdi
    rcx = v4992;

    // 0x1809eb560: mov r9, rdi
    r9 = v4992;

    // 0x1809eb570: mov r11, r8
    r11 = v5023;

    // 0x1809eb588: mov rax, r9
    rax = v5054;

    // 0x1809eb58b: sub rax, r15
    rax = t105;

    // 0x1809eb58e: sub rax, r10
    rax = v5074;

    // 0x1809eb59b: mov rdi, rbx
    rdi = v4486;

    // 0x1809eb59e: xor rdi, rsi
    rdi = v5090;

    // 0x1809eb5a5: mov rcx, rdi
    rcx = v5101;

    // 0x1809eb5ac: mov rdx, rdi
    rdx = v5101;

    // 0x1809eb5c0: add r8, rax
    r8 = t106;

    // 0x1809eb5d4: mov rsi, rbx
    rsi = v4486;

    // 0x1809eb5d7: xor rsi, rax
    rsi = v5151;

    // 0x1809eb5de: mov rcx, rsi
    rcx = v5162;

    // 0x1809eb5e5: mov rdi, rsi
    rdi = v5162;

    // 0x1809eb610: mov rdi, rbx
    rdi = v4486;

    // 0x1809eb613: mov r14, rbx
    r14 = v4486;

    // 0x1809eb616: xor rdi, rsi
    rdi = v5218;

    // 0x1809eb61d: mov rcx, rdi
    rcx = v5231;

    // 0x1809eb624: mov rbx, rdi
    rbx = v5231;

    // 0x1809eb64c: mov r9, qword ptr [rbp - 0x30]
    r9 = v2866;

    // 0x1809eb657: mov r11, r10
    r11 = v4863;

    // 0x1809eb65a: add rsi, r15
    rsi = v4646;

    // 0x1809eb667: sub rdi, rsi
    rdi = t107;

    // 0x1809eb68a: mov r12, r14
    r12 = v5222;

    // 0x1809eb68d: mov r13, r14
    r13 = v5222;

    // 0x1809eb694: xor r12, rax
    r12 = v5350;

    // 0x1809eb69b: mov rcx, r12
    rcx = v5385;

    // 0x1809eb6a2: mov r14, r12
    r14 = v5385;

    // 0x1809eb6c9: mov rax, qword ptr [rbp - 0x38]
    rax = v3689;

    // 0x1809eb6cd: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3020;

    // 0x1809eb6d1: mov rax, qword ptr [rax + rcx]
    rax = v3249;

    // 0x1809eb6e3: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3785;

    // 0x1809eb6ea: mov rax, qword ptr [rax + rcx]
    rax = v3249;

    // 0x1809eb6f2: mov r14, r9
    r14 = v5479;

    // 0x1809eb6ff: xor r13, r12
    r13 = v5483;

    // 0x1809eb706: mov rcx, r13
    rcx = v5492;

    // 0x1809eb70d: mov r9, r13
    r9 = v5492;

    // 0x1809eb727: mov rcx, r9
    rcx = v5541;

    // 0x1809eb72a: sub rcx, r15
    rcx = t108;

    // 0x1809eb72d: sub rcx, r11
    rcx = v5550;

    // 0x1809eb730: sub rcx, r8
    rcx = v5558;

    // 0x1809eb733: sub rcx, rdi
    rcx = v5566;

    // 0x1809eb740: add rdx, rcx
    rdx = t109;

    // 0x1809eb743: add rsi, qword ptr [rbp - 0x68]
    rsi = t110;

    // 0x1809eb747: add rsi, rdi
    rsi = v5592;

    // 0x1809eb754: add r12, rsi
    r12 = t111;

    // 0x1809eb75b: mov r13, r14
    r13 = v5523;

    // 0x1809eb762: add r12, rdx
    r12 = v5610;

    // 0x1809eb769: mov r11, qword ptr [rbp - 0xd8]
    r11 = v2805;

    // 0x1809eb770: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2942;

    // 0x1809eb774: sub r11, rsi
    r11 = t112;

    // 0x1809eb784: and edi, dword ptr [rbp - 0x60]
    rdi = t113;

    // 0x1809eb787: or edi, dword ptr [rbp - 0x58]
    rdi = t113;

    // 0x1809eb78a: mov rdx, rdi
    rdx = v5687;

    // 0x1809eb78d: imul rdx, r11
    rdx = t114;

    // 0x1809eb791: sub rax, rsi
    rax = t115;

    // 0x1809eb794: sub rax, rdx
    rax = t116;

    // 0x1809eb797: mov r15, qword ptr [rbp - 0x80]
    r15 = v4846;

    // 0x1809eb79f: add rax, rdx
    rax = v5696;

    // 0x1809eb7a2: mov rdx, rsi
    rdx = v5656;

    // 0x1809eb7a5: add rdx, rax
    rdx = t117;

    // 0x1809eb7a8: sub r11, rax
    r11 = t118;

    // 0x1809eb7ab: mov rbx, qword ptr [rbp - 0x48]
    rbx = v5023;

    // 0x1809eb7b3: add rdx, r11
    rdx = v5732;

    // 0x1809eb7b6: add r11, rax
    r11 = v5722;

    // 0x1809eb7b9: or r13, qword ptr [rbp - 0x10]
    r13 = v5324;

    // 0x1809eb7bd: neg r11
    r11 = t119;

    // 0x1809eb7c4: add r11, rdx
    r11 = v5754;

    // 0x1809eb7c7: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v2820;

    // 0x1809eb7ce: mov r10, qword ptr [rbp - 0xd0]
    r10 = v2994;

    // 0x1809eb7d5: sub r10, rcx
    r10 = t120;

    // 0x1809eb7d8: mov rax, qword ptr [rbp - 0x78]
    rax = v4959;

    // 0x1809eb7e3: setne dl
    rdx = t121;

    // 0x1809eb7e6: mov r8, qword ptr [rbp - 0xb0]
    r8 = v4135;

    // 0x1809eb7ed: or r8, qword ptr [rbp - 0xb8]
    r8 = t122;

    // 0x1809eb7f4: mov al, byte ptr [rbp - 2]
    rax = t123;

    // 0x1809eb7f7: or al, r14b
    rax = t124;

    // 0x1809eb7fa: or dl, byte ptr [rbp - 1]
    rdx = t121;

    // 0x1809eb7ff: or r8, qword ptr [rbp - 0xc0]
    r8 = t125;

    // 0x1809eb806: mov r14, qword ptr [rbp - 0x50]
    r14 = v2673;

    // 0x1809eb811: setne sil
    rsi = t126;

    // 0x1809eb815: mov r11, qword ptr [rbp - 0xa0]
    r11 = v4445;

    // 0x1809eb81c: or esi, r11d
    rsi = t127;

    // 0x1809eb81f: movzx r8d, al
    r8 = t128;

    // 0x1809eb823: and r8d, esi
    r8 = t129;

    // 0x1809eb826: mov r12, r15
    r12 = v5716;

    // 0x1809eb829: or r8d, r12d
    r8 = t129;

    // 0x1809eb832: and r8d, eax
    r8 = t130;

    // 0x1809eb835: or r8, r13
    r8 = v5926;

    // 0x1809eb838: imul r8, r10
    r8 = t131;

    // 0x1809eb83c: add r8, rcx
    r8 = t132;

    // 0x1809eb843: mov rax, qword ptr [rbp - 0xe8]
    rax = v2927;

    // 0x1809eb84a: mov rdx, qword ptr [rbp - 0x70]
    rdx = v5222;

    // 0x1809eb84e: sub rax, rdx
    rax = v5963;

    // 0x1809eb851: imul rdi, rax
    rdi = t133;

    // 0x1809eb855: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3249;

    // 0x1809eb85c: sub rcx, rdx
    rcx = v5979;

    // 0x1809eb85f: sub rcx, rdi
    rcx = t134;

    // 0x1809eb866: add rcx, rdi
    rcx = v5975;

    // 0x1809eb869: add rdx, rcx
    rdx = v6001;

    // 0x1809eb86c: sub rax, rcx
    rax = t135;

    // 0x1809eb873: add rdx, rax
    rdx = v6009;

    // 0x1809eb876: add rax, rcx
    rax = v6001;

    // 0x1809eb879: neg rax
    rax = t136;

    // 0x1809eb880: add rax, rdx
    rax = v6029;

    // 0x1809eb88a: mov rax, qword ptr [rbp - 0xf8]
    rax = v2968;

    // 0x1809eb891: mov rcx, qword ptr [rbp - 0x100]
    rcx = v2955;

    // 0x1809eb898: sub rcx, rax
    rcx = t137;

    // 0x1809eb8a5: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4198;

    // 0x1809eb8a9: imul rdi, rsi
    rdi = t138;

    // 0x1809eb8b7: imul r8, rsi
    r8 = t139;

    // 0x1809eb8bb: imul rsi, rcx
    rsi = t140;

    // 0x1809eb8bf: add rax, rsi
    rax = t141;

    // 0x1809eb8c2: mov rdx, qword ptr [rbp - 0x108]
    rdx = v2981;

    // 0x1809eb8c9: sub rdx, rax
    rdx = t142;

    // 0x1809eb8d6: add r10, r8
    r10 = t143;

    // 0x1809eb8dd: mov rbx, r11
    rbx = v5885;

    // 0x1809eb8e4: add rsi, rbx
    rsi = v6102;

    // 0x1809eb8e7: sub rcx, rsi
    rcx = t144;

    // 0x1809eb8ea: add rax, rbx
    rax = v6106;

    // 0x1809eb8ed: mov rsi, rcx
    rsi = v6152;

    // 0x1809eb8f0: mov r11, qword ptr [rbp - 0x58]
    r11 = v4496;

    // 0x1809eb8f8: mov r14, qword ptr [rbp - 0x30]
    r14 = v5460;

    // 0x1809eb8fc: sub r14, rax
    r14 = t145;

    // 0x1809eb8ff: sub r14, rsi
    r14 = v6178;

    // 0x1809eb90a: add rax, r15
    rax = v6160;

    // 0x1809eb90d: sub rcx, r15
    rcx = v6152;

    // 0x1809eb910: add rsi, rbx
    rsi = v6140;

    // 0x1809eb913: sub rdx, rsi
    rdx = v6116;

    // 0x1809eb916: sub rdx, r14
    rdx = v6224;

    // 0x1809eb919: mov rsi, rcx
    rsi = v6208;

    // 0x1809eb91c: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5023;

    // 0x1809eb924: add rax, rsi
    rax = v6200;

    // 0x1809eb927: sub rdx, rsi
    rdx = v6232;

    // 0x1809eb92e: add rdx, rax
    rdx = v6248;

    // 0x1809eb931: mov r15, qword ptr [rbp - 0x50]
    r15 = v2673;

    // 0x1809eb94d: mov r14, qword ptr [rbp - 0x40]
    r14 = v3007;

    // 0x1809eb961: mov al, byte ptr [rbp - 0x20]
    rax = t146;

    // 0x1809eb964: or al, byte ptr [rbp - 1]
    rax = t147;

    // 0x1809eb96f: or rdx, r13
    rdx = v6336;

    // 0x1809eb972: imul rdx, rbx
    rdx = v6310;

    // 0x1809eb98d: mov rdx, qword ptr [rbp - 0x98]
    rdx = v5054;

    // 0x1809eb9a8: mov rsi, rdx
    rsi = v6398;

    // 0x1809eb9b8: mov rbx, qword ptr [rbp - 0x38]
    rbx = v5523;

    // 0x1809eb9c0: add rdx, rax
    rdx = v6410;

    // 0x1809eb9ca: sub r8, r10
    r8 = v6098;

    // 0x1809eb9d7: add rax, r8
    rax = t148;

    // 0x1809eb9de: sub r8, rax
    r8 = v6443;

    // 0x1809eb9eb: add rdx, r8
    rdx = t149;

    // 0x1809eb9f2: sub r8, rdx
    r8 = v6465;

    // 0x1809eb9ff: add rsi, r8
    rsi = t150;

    // 0x1809eba06: sub r8, rsi
    r8 = v6487;

    // 0x1809eba13: add r9, r8
    r9 = t151;

    // 0x1809eba1b: sub r8, r9
    r8 = v6509;

    // 0x1809eba28: add r11, r8
    r11 = t152;

    // 0x1809eba2f: add rdi, qword ptr [rbp - 0xf0]
    rdi = t153;

    // 0x1809eba36: add rdi, r10
    rdi = v6553;

    // 0x1809eba39: add rdi, rax
    rdi = v6561;

    // 0x1809eba3c: add rdi, rdx
    rdi = v6569;

    // 0x1809eba3f: add rdi, rsi
    rdi = v6577;

    // 0x1809eba42: add rdi, r9
    rdi = v6585;

    // 0x1809eba45: add rdi, r11
    rdi = v6593;

    // 0x1809eba52: add rax, rdi
    rax = t154;

    // 0x1809eba55: add rax, qword ptr [rbp - 0x28]
    rax = t155;

    // 0x1809eba59: mov r12, r15
    r12 = v6276;

    // 0x1809eba63: pop rbp
    rbp = v2057;

    // 0x1803e5f0d: mov rsp, r12
    rsp = v6627;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5789;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5944;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6057;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6268;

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
    rax = v6359;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v6671;

    // 0x18014a178: mov rax, rcx
    rax = v6669;

    // 0x18014a185: mov rsi, rcx
    rsi = v6669;

    // 0x18014a188: imul rsi, r11
    rsi = t156;

    // 0x18014a18c: mov rdx, rsi
    rdx = v6777;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t157;

    // 0x18014a193: mov rcx, rsi
    rcx = v6777;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t158;

    // 0x18014a19a: shr rdx, cl
    rdx = t159;

    // 0x18014a19d: xor rdx, rsi
    rdx = t160;

    // 0x18014a1a0: imul rdx, r11
    rdx = t161;

    // 0x18014a1a4: xor rdx, rax
    rdx = t162;

    // 0x18014a1b1: imul rax, rdx
    rax = t163;

    // 0x18014a1bf: xor rcx, rax
    rcx = t164;

    // 0x18014a1d1: imul rdx, rax
    rdx = t165;

    // 0x18014a1df: xor rsi, rdx
    rsi = t166;

    // 0x18014a1e2: mov r11, rcx
    r11 = v6832;

    // 0x18014a1ea: mov rax, r11
    rax = v6862;

    // 0x18014a1ed: mul r10
    rax = t167;
    rdx = t168;

    // 0x18014a1f0: div r8
    rax = t169;
    rdx = t170;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t171;
    *(uint8_t*)0x7fff001fee4e = t172;
    *(uint8_t*)0x7fff001fee4d = t173;
    *(uint8_t*)0x7fff001fee4c = t174;
    *(uint8_t*)0x7fff001fee4b = t175;
    *(uint8_t*)0x7fff001fee4a = t176;
    *(uint8_t*)0x7fff001fee49 = t177;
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
    *(uint8_t*)0x7fff001fee7f = t178;
    *(uint8_t*)0x7fff001fee7e = t179;
    *(uint8_t*)0x7fff001fee7d = t180;
    *(uint8_t*)0x7fff001fee7c = t181;
    *(uint8_t*)0x7fff001fee7b = t182;
    *(uint8_t*)0x7fff001fee7a = t183;
    *(uint8_t*)0x7fff001fee79 = t184;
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
    *(uint8_t*)0x7fff001fee27 = t185;
    *(uint8_t*)0x7fff001fee26 = t186;
    *(uint8_t*)0x7fff001fee25 = t187;
    *(uint8_t*)0x7fff001fee24 = t188;
    *(uint8_t*)0x7fff001fee23 = t189;
    *(uint8_t*)0x7fff001fee22 = t190;
    *(uint8_t*)0x7fff001fee21 = t191;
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
    *(uint8_t*)0x7fff001feebf = t192;
    *(uint8_t*)0x7fff001feebe = t193;
    *(uint8_t*)0x7fff001feebd = t194;
    *(uint8_t*)0x7fff001feebc = t195;
    *(uint8_t*)0x7fff001feebb = t196;
    *(uint8_t*)0x7fff001feeba = t197;
    *(uint8_t*)0x7fff001feeb9 = t198;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t199;
    *(uint8_t*)0x7fff001feec6 = t200;
    *(uint8_t*)0x7fff001feec5 = t201;
    *(uint8_t*)0x7fff001feec4 = t202;
    *(uint8_t*)0x7fff001feec3 = t203;
    *(uint8_t*)0x7fff001feec2 = t204;
    *(uint8_t*)0x7fff001feec1 = t205;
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
    *(uint8_t*)0x7fff001feee7 = t206;
    *(uint8_t*)0x7fff001feee6 = t207;
    *(uint8_t*)0x7fff001feee5 = t208;
    *(uint8_t*)0x7fff001feee4 = t209;
    *(uint8_t*)0x7fff001feee3 = t210;
    *(uint8_t*)0x7fff001feee2 = t211;
    *(uint8_t*)0x7fff001feee1 = t212;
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
    *(uint8_t*)0x7fff001feeff = t213;
    *(uint8_t*)0x7fff001feefe = t214;
    *(uint8_t*)0x7fff001feefd = t215;
    *(uint8_t*)0x7fff001feefc = t216;
    *(uint8_t*)0x7fff001feefb = t217;
    *(uint8_t*)0x7fff001feefa = t218;
    *(uint8_t*)0x7fff001feef9 = t219;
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
    *(uint8_t*)0x7fff001fef0f = t220;
    *(uint8_t*)0x7fff001fef0e = t221;
    *(uint8_t*)0x7fff001fef0d = t222;
    *(uint8_t*)0x7fff001fef0c = t223;
    *(uint8_t*)0x7fff001fef0b = t224;
    *(uint8_t*)0x7fff001fef0a = t225;
    *(uint8_t*)0x7fff001fef09 = t226;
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
    *(uint8_t*)0x7fff001fef37 = t227;
    *(uint8_t*)0x7fff001fef36 = t228;
    *(uint8_t*)0x7fff001fef35 = t229;
    *(uint8_t*)0x7fff001fef34 = t230;
    *(uint8_t*)0x7fff001fef33 = t231;
    *(uint8_t*)0x7fff001fef32 = t232;
    *(uint8_t*)0x7fff001fef31 = t233;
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
    *(uint8_t*)0x7fff001fef67 = t234;
    *(uint8_t*)0x7fff001fef66 = t235;
    *(uint8_t*)0x7fff001fef65 = t236;
    *(uint8_t*)0x7fff001fef64 = t237;
    *(uint8_t*)0x7fff001fef63 = t238;
    *(uint8_t*)0x7fff001fef62 = t239;
    *(uint8_t*)0x7fff001fef61 = t240;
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
    *(uint8_t*)0x7fff001fef7f = t241;
    *(uint8_t*)0x7fff001fef7e = t242;
    *(uint8_t*)0x7fff001fef7d = t243;
    *(uint8_t*)0x7fff001fef7c = t244;
    *(uint8_t*)0x7fff001fef7b = t245;
    *(uint8_t*)0x7fff001fef7a = t246;
    *(uint8_t*)0x7fff001fef79 = t247;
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
    *(uint8_t*)0x7fff001fefbf = t248;
    *(uint8_t*)0x7fff001fefbe = t249;
    *(uint8_t*)0x7fff001fefbd = t250;
    *(uint8_t*)0x7fff001fefbc = t251;
    *(uint8_t*)0x7fff001fefbb = t252;
    *(uint8_t*)0x7fff001fefba = t253;
    *(uint8_t*)0x7fff001fefb9 = t254;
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

    // 0x18040a2a7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180bf372a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180bf373b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1809eadb2: push rbp
    *(uint8_t*)0x7fff001fee37 = t248;
    *(uint8_t*)0x7fff001fee36 = t249;
    *(uint8_t*)0x7fff001fee35 = t250;
    *(uint8_t*)0x7fff001fee34 = t251;
    *(uint8_t*)0x7fff001fee33 = t252;
    *(uint8_t*)0x7fff001fee32 = t253;
    *(uint8_t*)0x7fff001fee31 = t254;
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
    *(uint8_t*)0x7fff001fed5f = t255;
    *(uint8_t*)0x7fff001fed5e = t256;
    *(uint8_t*)0x7fff001fed5d = t257;
    *(uint8_t*)0x7fff001fed5c = t258;
    *(uint8_t*)0x7fff001fed5b = t259;
    *(uint8_t*)0x7fff001fed5a = t260;
    *(uint8_t*)0x7fff001fed59 = t261;
    *(uint64_t*)0x7fff001fed58 = v2805;

    // 0x1809eaddb: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t262;
    *(uint8_t*)0x7fff001fed56 = t263;
    *(uint8_t*)0x7fff001fed55 = t264;
    *(uint8_t*)0x7fff001fed54 = t265;
    *(uint8_t*)0x7fff001fed53 = t266;
    *(uint8_t*)0x7fff001fed52 = t267;
    *(uint8_t*)0x7fff001fed51 = t268;
    *(uint64_t*)0x7fff001fed50 = v2820;

    // 0x1809eae0b: cmp r13, rax
    *(bytes<0>*)<sym> = 0x490f74e7c2a9e930;

    // 0x1809eae12: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v2866;

    // 0x1809eae23: cmp r13, rax
    *(bytes<0>*)<sym> = 0xa59d0eb58f5abf18;

    // 0x1809eae34: cmp r13, rax
    *(bytes<0>*)<sym> = 0xa59d0eb58f5abf17;

    // 0x1809eae3a: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1809eae4f: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t269;
    *(uint8_t*)0x7fff001fed4e = t270;
    *(uint8_t*)0x7fff001fed4d = t271;
    *(uint8_t*)0x7fff001fed4c = t272;
    *(uint8_t*)0x7fff001fed4b = t273;
    *(uint8_t*)0x7fff001fed4a = t274;
    *(uint8_t*)0x7fff001fed49 = t275;
    *(uint64_t*)0x7fff001fed48 = v2927;

    // 0x1809eae66: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t276;
    *(uint8_t*)0x7fff001fee1e = t277;
    *(uint8_t*)0x7fff001fee1d = t278;
    *(uint8_t*)0x7fff001fee1c = t279;
    *(uint8_t*)0x7fff001fee1b = t280;
    *(uint8_t*)0x7fff001fee1a = t281;
    *(uint8_t*)0x7fff001fee19 = t282;
    *(uint64_t*)0x7fff001fee18 = v2942;

    // 0x1809eae72: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t283;
    *(uint8_t*)0x7fff001fed36 = t284;
    *(uint8_t*)0x7fff001fed35 = t285;
    *(uint8_t*)0x7fff001fed34 = t286;
    *(uint8_t*)0x7fff001fed33 = t287;
    *(uint8_t*)0x7fff001fed32 = t288;
    *(uint8_t*)0x7fff001fed31 = t289;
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
    *(uint8_t*)0x7fff001fed2f = t290;
    *(uint8_t*)0x7fff001fed2e = t291;
    *(uint8_t*)0x7fff001fed2d = t292;
    *(uint8_t*)0x7fff001fed2c = t293;
    *(uint8_t*)0x7fff001fed2b = t294;
    *(uint8_t*)0x7fff001fed2a = t295;
    *(uint8_t*)0x7fff001fed29 = t296;
    *(uint64_t*)0x7fff001fed28 = v2981;

    // 0x1809eae9f: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t297;
    *(uint8_t*)0x7fff001fed66 = t298;
    *(uint8_t*)0x7fff001fed65 = t299;
    *(uint8_t*)0x7fff001fed64 = t300;
    *(uint8_t*)0x7fff001fed63 = t301;
    *(uint8_t*)0x7fff001fed62 = t302;
    *(uint8_t*)0x7fff001fed61 = t303;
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
    *(uint8_t*)0x7fff001fee0f = t304;
    *(uint8_t*)0x7fff001fee0e = t305;
    *(uint8_t*)0x7fff001fee0d = t306;
    *(uint8_t*)0x7fff001fee0c = t307;
    *(uint8_t*)0x7fff001fee0b = t308;
    *(uint8_t*)0x7fff001fee0a = t309;
    *(uint8_t*)0x7fff001fee09 = t310;
    *(uint64_t*)0x7fff001fee08 = v3020;

    // 0x1809eaed7: cmp r8, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809eaf0c: mov qword ptr [rsi + rdx], r8
    *(uint64_t*)0x7fff001fed20 = v3102;

    // 0x1809eaf34: mov qword ptr [rdx + rax], rsi
    *(uint64_t*)0x7fff001fed20 = v3146;

    // 0x1809eaf82: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x8a;
    *(uint8_t*)0x7fff001fed6e = 0x3e;
    *(uint8_t*)0x7fff001fed6d = 0xb0;
    *(uint8_t*)0x7fff001fed6c = 0x55;
    *(uint8_t*)0x7fff001fed6b = 0x65;
    *(uint8_t*)0x7fff001fed6a = 0x18;
    *(uint8_t*)0x7fff001fed69 = 0x38;
    *(uint64_t*)0x7fff001fed68 = v3249;

    // 0x1809eaf93: mov qword ptr [rdx + rax], rsi
    *(uint8_t*)0x7fff001fed27 = 0x8a;
    *(uint8_t*)0x7fff001fed26 = 0x3e;
    *(uint8_t*)0x7fff001fed25 = 0xb0;
    *(uint8_t*)0x7fff001fed24 = 0x55;
    *(uint8_t*)0x7fff001fed23 = 0x65;
    *(uint8_t*)0x7fff001fed22 = 0x18;
    *(uint8_t*)0x7fff001fed21 = 0x38;
    *(uint64_t*)0x7fff001fed20 = v3249;

    // 0x1809eafae: cmp r13, rax
    *(bytes<0>*)<sym> = 0xc52a1b615dee4c5d;

    // 0x1809eafb1: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x1809eafc2: cmp r13, rsi
    *(bytes<0>*)<sym> = 0xc52a1b615dee4c5e;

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
    *(uint8_t*)0x7fff001fedff = t311;
    *(uint8_t*)0x7fff001fedfe = t312;
    *(uint8_t*)0x7fff001fedfd = t313;
    *(uint8_t*)0x7fff001fedfc = t314;
    *(uint8_t*)0x7fff001fedfb = t315;
    *(uint8_t*)0x7fff001fedfa = t316;
    *(uint8_t*)0x7fff001fedf9 = t317;
    *(uint64_t*)0x7fff001fedf8 = v3689;

    // 0x1809eb15a: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t318;
    *(uint8_t*)0x7fff001fed8e = t319;
    *(uint8_t*)0x7fff001fed8d = t320;
    *(uint8_t*)0x7fff001fed8c = t321;
    *(uint8_t*)0x7fff001fed8b = t322;
    *(uint8_t*)0x7fff001fed8a = t323;
    *(uint8_t*)0x7fff001fed89 = t324;
    *(uint64_t*)0x7fff001fed88 = v3785;

    // 0x1809eb205: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t325;
    *(uint8_t*)0x7fff001fed7e = t326;
    *(uint8_t*)0x7fff001fed7d = t327;
    *(uint8_t*)0x7fff001fed7c = t328;
    *(uint8_t*)0x7fff001fed7b = t329;
    *(uint8_t*)0x7fff001fed7a = t330;
    *(uint8_t*)0x7fff001fed79 = t331;
    *(uint64_t*)0x7fff001fed78 = v3983;

    // 0x1809eb223: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t332;
    *(uint8_t*)0x7fff001fed76 = t333;
    *(uint8_t*)0x7fff001fed75 = t334;
    *(uint8_t*)0x7fff001fed74 = t335;
    *(uint8_t*)0x7fff001fed73 = t336;
    *(uint8_t*)0x7fff001fed72 = t337;
    *(uint8_t*)0x7fff001fed71 = t338;
    *(uint64_t*)0x7fff001fed70 = v4021;

    // 0x1809eb261: mov qword ptr [rcx + rsi], r8
    *(uint8_t*)0x18031fc8f = 0x0;
    *(uint8_t*)0x18031fc8e = 0x0;
    *(uint8_t*)0x18031fc8d = 0x0;
    *(uint8_t*)0x18031fc8c = 0x0;
    *(uint8_t*)0x18031fc8b = 0x0;
    *(uint8_t*)0x18031fc8a = 0x0;
    *(uint8_t*)0x18031fc89 = 0x0;
    *(uint64_t*)0x18031fc88 = v3536;

    // 0x1809eb27e: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t339;
    *(uint8_t*)0x7fff001fed86 = t340;
    *(uint8_t*)0x7fff001fed85 = t341;
    *(uint8_t*)0x7fff001fed84 = t342;
    *(uint8_t*)0x7fff001fed83 = t343;
    *(uint8_t*)0x7fff001fed82 = t344;
    *(uint8_t*)0x7fff001fed81 = t345;
    *(uint64_t*)0x7fff001fed80 = v4135;

    // 0x1809eb2b0: and r10d, ebx
    *(bytes<0>*)<sym> = t346;

    // 0x1809eb2b6: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = t347;
    *(uint8_t*)0x7fff001fedd6 = t348;
    *(uint8_t*)0x7fff001fedd5 = t349;
    *(uint8_t*)0x7fff001fedd4 = t350;
    *(uint8_t*)0x7fff001fedd3 = t351;
    *(uint8_t*)0x7fff001fedd2 = t352;
    *(uint8_t*)0x7fff001fedd1 = t353;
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
    *(uint8_t*)0x7fff001fee2e = t354;
    *(uint8_t*)0x7fff001fee2e = t354;

    // 0x1809eb3c0: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4496;

    // 0x1809eb4c4: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = 0x27;
    *(uint8_t*)0x7fff001feda6 = 0x2b;
    *(uint8_t*)0x7fff001feda5 = 0x12;
    *(uint8_t*)0x7fff001feda4 = 0x7f;
    *(uint8_t*)0x7fff001feda3 = 0x50;
    *(uint8_t*)0x7fff001feda2 = 0x18;
    *(uint8_t*)0x7fff001feda1 = 0x1a;
    *(uint64_t*)0x7fff001feda0 = v2835;

    // 0x1809eb4e2: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4846;

    // 0x1809eb4f0: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0xf7;
    *(uint8_t*)0x7fff001fedae = 0x70;
    *(uint8_t*)0x7fff001fedad = 0xff;
    *(uint8_t*)0x7fff001fedac = 0xfd;
    *(uint8_t*)0x7fff001fedab = 0xcb;
    *(uint8_t*)0x7fff001fedaa = 0x73;
    *(uint8_t*)0x7fff001feda9 = 0x72;
    *(uint64_t*)0x7fff001feda8 = v4865;

    // 0x1809eb53b: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x55;
    *(uint8_t*)0x7fff001fedbe = 0x79;
    *(uint8_t*)0x7fff001fedbd = 0x79;
    *(uint8_t*)0x7fff001fedbc = 0x72;
    *(uint8_t*)0x7fff001fedbb = 0x2b;
    *(uint8_t*)0x7fff001fedba = 0x86;
    *(uint8_t*)0x7fff001fedb9 = 0xe4;
    *(uint64_t*)0x7fff001fedb8 = v4959;

    // 0x1809eb573: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5023;

    // 0x1809eb581: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x7b;
    *(uint8_t*)0x7fff001fed9e = 0x55;
    *(uint8_t*)0x7fff001fed9d = 0x56;
    *(uint8_t*)0x7fff001fed9c = 0xf8;
    *(uint8_t*)0x7fff001fed9b = 0xf0;
    *(uint8_t*)0x7fff001fed9a = 0xc0;
    *(uint8_t*)0x7fff001fed99 = 0x65;
    *(uint64_t*)0x7fff001fed98 = v5054;

    // 0x1809eb66e: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5324;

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
    *(uint64_t*)0x7fff001fedc0 = v5222;

    // 0x1809eb6c6: cmp r14, rax
    *(bytes<0>*)<sym> = 0x402e51bf97fc14af;

    // 0x1809eb6d5: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x8a;
    *(uint8_t*)0x7fff001fee06 = 0x3e;
    *(uint8_t*)0x7fff001fee05 = 0xb0;
    *(uint8_t*)0x7fff001fee04 = 0x55;
    *(uint8_t*)0x7fff001fee03 = 0x65;
    *(uint8_t*)0x7fff001fee02 = 0x18;
    *(uint8_t*)0x7fff001fee01 = 0x38;
    *(uint64_t*)0x7fff001fee00 = v5460;

    // 0x1809eb75e: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5523;

    // 0x1809eb765: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = t355;
    *(uint8_t*)0x7fff001fee0e = t356;
    *(uint8_t*)0x7fff001fee0d = t357;
    *(uint8_t*)0x7fff001fee0c = t358;
    *(uint8_t*)0x7fff001fee0b = t359;
    *(uint8_t*)0x7fff001fee0a = t360;
    *(uint8_t*)0x7fff001fee09 = t361;
    *(uint64_t*)0x7fff001fee08 = v5635;

    // 0x1809eb784: and edi, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t362;

    // 0x1809eb80a: mov qword ptr [r14], r12
    *(uint8_t*)0x7fff001fee47 = t355;
    *(uint8_t*)0x7fff001fee46 = t356;
    *(uint8_t*)0x7fff001fee45 = t357;
    *(uint8_t*)0x7fff001fee44 = t358;
    *(uint8_t*)0x7fff001fee43 = t359;
    *(uint8_t*)0x7fff001fee42 = t360;
    *(uint8_t*)0x7fff001fee41 = t361;
    *(uint64_t*)0x7fff001fee40 = v5635;

    // 0x1809eb80d: mov qword ptr [r14 + 0x38], r11
    *(uint8_t*)0x7fff001fee7f = t363;
    *(uint8_t*)0x7fff001fee7e = t364;
    *(uint8_t*)0x7fff001fee7d = t365;
    *(uint8_t*)0x7fff001fee7c = t366;
    *(uint8_t*)0x7fff001fee7b = t367;
    *(uint8_t*)0x7fff001fee7a = t368;
    *(uint8_t*)0x7fff001fee79 = t369;
    *(uint64_t*)0x7fff001fee78 = v5789;

    // 0x1809eb81c: or esi, r11d
    *(bytes<0>*)<sym> = t370;

    // 0x1809eb81f: movzx r8d, al
    *(bytes<0>*)<sym> = t371;
    *(bytes<0>*)<sym> = t372;

    // 0x1809eb823: and r8d, esi
    *(bytes<0>*)<sym> = t373;

    // 0x1809eb82f: mov dword ptr [rbp - 0x18], eax
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint32_t*)0x7fff001fee18 = 0x1;

    // 0x1809eb832: and r8d, eax
    *(bytes<0>*)<sym> = t374;

    // 0x1809eb83f: mov qword ptr [r14 + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t375;
    *(uint8_t*)0x7fff001feebe = t376;
    *(uint8_t*)0x7fff001feebd = t377;
    *(uint8_t*)0x7fff001feebc = t378;
    *(uint8_t*)0x7fff001feebb = t379;
    *(uint8_t*)0x7fff001feeba = t380;
    *(uint8_t*)0x7fff001feeb9 = t381;
    *(uint64_t*)0x7fff001feeb8 = v5944;

    // 0x1809eb883: mov qword ptr [r14 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t382;
    *(uint8_t*)0x7fff001feec6 = t383;
    *(uint8_t*)0x7fff001feec5 = t384;
    *(uint8_t*)0x7fff001feec4 = t385;
    *(uint8_t*)0x7fff001feec3 = t386;
    *(uint8_t*)0x7fff001feec2 = t387;
    *(uint8_t*)0x7fff001feec1 = t388;
    *(uint64_t*)0x7fff001feec0 = v6057;

    // 0x1809eb935: mov qword ptr [r15 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t389;
    *(uint8_t*)0x7fff001fef0e = t390;
    *(uint8_t*)0x7fff001fef0d = t391;
    *(uint8_t*)0x7fff001fef0c = t392;
    *(uint8_t*)0x7fff001fef0b = t393;
    *(uint8_t*)0x7fff001fef0a = t394;
    *(uint8_t*)0x7fff001fef09 = t395;
    *(uint64_t*)0x7fff001fef08 = v6268;

    // 0x1809eb986: mov qword ptr [r15 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6359;

    // 0x1809eb9c3: mov qword ptr [r15 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xc7;
    *(uint8_t*)0x7fff001fefde = 0x6d;
    *(uint8_t*)0x7fff001fefdd = 0x1b;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0xc0;
    *(uint8_t*)0x7fff001fefda = 0x1a;
    *(uint8_t*)0x7fff001fefd9 = 0x1a;
    *(uint64_t*)0x7fff001fefd8 = v6424;

    // 0x1803e5f10: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x5f;
    *(uint64_t*)0x7fff001fee38 = 0x1803e5f15;

    // 0x1803e5f1d: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x5f;
    *(uint64_t*)0x7fff001feff8 = 0x1803e5f22;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t396;
    *(uint8_t*)0x7fff001feff6 = t397;
    *(uint8_t*)0x7fff001feff5 = t398;
    *(uint8_t*)0x7fff001feff4 = t399;
    *(uint8_t*)0x7fff001feff3 = t400;
    *(uint8_t*)0x7fff001feff2 = t401;
    *(uint8_t*)0x7fff001feff1 = t402;
    *(uint64_t*)0x7fff001feff0 = v6697;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t403;
    *(uint8_t*)0x7fff001fefee = t404;
    *(uint8_t*)0x7fff001fefed = t405;
    *(uint8_t*)0x7fff001fefec = t406;
    *(uint8_t*)0x7fff001fefeb = t407;
    *(uint8_t*)0x7fff001fefea = t408;
    *(uint8_t*)0x7fff001fefe9 = t409;
    *(uint64_t*)0x7fff001fefe8 = v6655;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t410;
    *(uint8_t*)0x7fff001fefe6 = t411;
    *(uint8_t*)0x7fff001fefe5 = t412;
    *(uint8_t*)0x7fff001fefe4 = t413;
    *(uint8_t*)0x7fff001fefe3 = t414;
    *(uint8_t*)0x7fff001fefe2 = t415;
    *(uint8_t*)0x7fff001fefe1 = t416;
    *(uint64_t*)0x7fff001fefe0 = v6689;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v6683;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t417;
```
