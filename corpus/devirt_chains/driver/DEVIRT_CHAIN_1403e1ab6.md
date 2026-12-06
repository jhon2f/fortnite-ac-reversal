# Devirtualized pseudocode — chain driver_1403e1ab6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e1ab6` |
| seed | `0xea23bba97d5277e9` |
| insns_emulated | `4000` |
| expected_insns | `879` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x4650545b62923364` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 835 |
| raw mem_writes | 7105 |
| stmts after lifting | 7940 |
| constant-only writes before fold | 7219 |
| constant-only writes after fold  | 7219 |
| byte-stores coalesced | 96 |
| stmts killed by DCE | 6641 |
| CSE duplicate RHS avoided | 15 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.26 |

## Final register state (meta.final_regs)

```
   rax = 0x4650545b62921b7e
   rcx = 0x14015f011
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x4650545b62923366
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x0)
    t2 = (v3931 ^ v3927)
    t3 = (v3933 * v3927)
    t4 = (v3944 >> 0x3c)
    t5 = (v3953 >> 0x20)
    t6 = (v3955 >> (zext<64>(extract<7:0>(v3946)) & 0x3f))
    t7 = (v3962 ^ v3940)
    t8 = (v3979 * v3927)
    t9 = (v3992 ^ v3990)
   t10 = (v3996 * v3990)
   t11 = (v4007 >> 0x3c)
   t12 = (v4016 >> 0x20)
   t13 = (v4018 >> (zext<64>(extract<7:0>(v4009)) & 0x3f))
   t14 = (v4034 ^ v4032)
   t15 = (v4036 * v4032)
   t16 = (v4047 >> 0x3c)
   t17 = (v4056 >> 0x20)
   t18 = (v4058 >> (zext<64>(extract<7:0>(v4049)) & 0x3f))
   t19 = (v4025 ^ v4003)
   t20 = (v4072 * v3990)
   t21 = (v4065 ^ v4043)
   t22 = (v4083 * v4032)
   t23 = (v4090 ^ v3986)
   t24 = (v4101 ^ v4094)
   t25 = (v4112 ^ v4110)
   t26 = (v4114 * v4110)
   t27 = (v4125 >> 0x3c)
   t28 = (v4134 >> 0x20)
   t29 = (v4136 >> (zext<64>(extract<7:0>(v4127)) & 0x3f))
   t30 = (v4143 ^ v4121)
   t31 = (v4150 * v4110)
   t32 = (v4157 ^ v3986)
   t33 = (v4168 ^ v4161)
   t34 = (v4079 ^ v3986)
   t35 = (v4220 + v4202)
   t36 = (v4170 | v4103)
   t37 = concat(0x0, ((v4242 == 1) ? 0x1 : 0x0))
   t38 = (v4248 ^ v4246)
   t39 = (v4250 * v4246)
   t40 = (v4261 >> 0x3c)
   t41 = (v4270 >> 0x20)
   t42 = (v4272 >> (zext<64>(extract<7:0>(v4263)) & 0x3f))
   t43 = (v4279 ^ v4257)
   t44 = (v4286 * v4246)
   t45 = (v4293 ^ v3986)
   t46 = concat(0x0, ((v4319 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v4367)
   t48 = (v4222 * v4375)
   t49 = (v4561 - v4533)
   t50 = (v4571 + v4533)
   t51 = (v4785 - v4777)
   t52 = (v4795 + v4787)
   t53 = (v4809 ^ v4805)
   t54 = (v4811 * v4805)
   t55 = (v4822 >> 0x3c)
   t56 = (v4831 >> 0x20)
   t57 = (v4833 >> (zext<64>(extract<7:0>(v4824)) & 0x3f))
   t58 = (v4840 ^ v4818)
   t59 = (v4861 * v4805)
   t60 = (v4874 ^ v4872)
   t61 = (v4876 * v4872)
   t62 = (v4887 >> 0x3c)
   t63 = (v4896 >> 0x20)
   t64 = (v4898 >> (zext<64>(extract<7:0>(v4889)) & 0x3f))
   t65 = (v4905 ^ v4883)
   t66 = (v4912 * v4872)
   t67 = (v4868 ^ v4919)
   t68 = (v4932 ^ v4930)
   t69 = (v4934 * v4930)
   t70 = (v4945 >> 0x3c)
   t71 = (v4954 >> 0x20)
   t72 = (v4956 >> (zext<64>(extract<7:0>(v4947)) & 0x3f))
   t73 = (v4970 ^ v4923)
   t74 = (v4963 ^ v4941)
   t75 = (v4979 * v4930)
   t76 = (v4986 ^ v4919)
   t77 = (v4997 ^ v4990)
   t78 = concat(extract<63:8>(v4851), 0x0)
   t79 = (v5041 - v4859)
   t80 = (v4999 | v4972)
   t81 = concat(0x0, ((v5075 == 1) ? 0x1 : 0x0))
   t82 = (v5092 ^ v5090)
   t83 = (v5094 * v5090)
   t84 = (v5105 >> 0x3c)
   t85 = (v5114 >> 0x20)
   t86 = (v5116 >> (zext<64>(extract<7:0>(v5107)) & 0x3f))
   t87 = (v5123 ^ v5101)
   t88 = (v5130 * v5090)
   t89 = (v5137 ^ v4919)
   t90 = (v5155 ^ v5148)
   t91 = concat(0x0, ((v5169 == 1) ? 0x1 : 0x0))
   t92 = (v5188 ^ v5186)
   t93 = (v5190 * v5186)
   t94 = (v5201 >> 0x3c)
   t95 = (v5210 >> 0x20)
   t96 = (v5212 >> (zext<64>(extract<7:0>(v5203)) & 0x3f))
   t97 = (v5219 ^ v5197)
   t98 = (v5248 * v5186)
   t99 = (v5255 ^ v4919)
  t100 = (v5277 - v5043)
  t101 = (v5310 ^ v5308)
  t102 = (v5312 * v5308)
  t103 = (v5323 >> 0x3c)
  t104 = (v5332 >> 0x20)
  t105 = (v5334 >> (zext<64>(extract<7:0>(v5325)) & 0x3f))
  t106 = (v5348 + v5300)
  t107 = (v5341 ^ v5319)
  t108 = (v5358 * v5308)
  t109 = (v5371 ^ v5369)
  t110 = (v5373 * v5369)
  t111 = (v5384 >> 0x3c)
  t112 = (v5393 >> 0x20)
  t113 = (v5395 >> (zext<64>(extract<7:0>(v5386)) & 0x3f))
  t114 = (v5402 ^ v5380)
  t115 = (v5409 * v5369)
  t116 = (v5416 ^ v5365)
  t117 = (v5429 ^ v5427)
  t118 = (v5431 * v5427)
  t119 = (v5442 >> 0x3c)
  t120 = (v5451 >> 0x20)
  t121 = (v5453 >> (zext<64>(extract<7:0>(v5444)) & 0x3f))
  t122 = (v5467 ^ v5420)
  t123 = (v5460 ^ v5438)
  t124 = (v5476 * v5427)
  t125 = (v5483 ^ v5365)
  t126 = (v5494 ^ v5487)
  t127 = (v5528 - v5520)
  t128 = (v5496 | v5469)
  t129 = concat(extract<63:8>(v5555), ((v5560 == 1) ? 0x1 : 0x0))
  t130 = (v5583 ^ v5581)
  t131 = (v5585 * v5581)
  t132 = (v5596 >> 0x3c)
  t133 = (v5605 >> 0x20)
  t134 = (v5607 >> (zext<64>(extract<7:0>(v5598)) & 0x3f))
  t135 = concat(extract<63:8>(v5555), 0x0)
  t136 = (v5614 ^ v5592)
  t137 = (v5645 * v5581)
  t138 = (v5652 ^ v5365)
  t139 = concat(0x0, ((v5678 == 1) ? 0x1 : 0x0))
  t140 = (v4807 ^ v5682)
  t141 = (v5684 * v5682)
  t142 = (v5695 >> 0x3c)
  t143 = (v5704 >> 0x20)
  t144 = (v5706 >> (zext<64>(extract<7:0>(v5697)) & 0x3f))
  t145 = (v5713 ^ v5691)
  t146 = (v5729 * v5682)
  t147 = (v5736 ^ v5365)
  t148 = (v5740 - v5043)
  t149 = (v5779 + v5771)
  t150 = (v5520 + v2792)
  t151 = (v5828 - v5830)
  t152 = (v5832 + v5821)
  t153 = (v5848 + v5840)
  t154 = (v5880 * v5830)
  t155 = (v5882 - v5867)
  t156 = (v5902 + v5886)
  t157 = -(v5902)
  t158 = (v6057 - v5886)
  t159 = (v6082 + v6059)
  t160 = (v6169 | v5070)
  t161 = concat(0x0, ((v6176 == 0) ? 0x1 : 0x0))
  t162 = concat(0x0, (((v6176 == 0) ? 0x1 : 0x0) | 0x1))
  t163 = concat(0x0, ((((v6176 == 0) ? 0x1 : 0x0) | 0x1) & 0x1b))
  t164 = zext<?>(v6195)
  t165 = (v6205 * v6198)
  t166 = (v6211 + v6207)
  t167 = (v6213 * v2844)
  t168 = (0x863b6 + (v6245 + v5809))
  t169 = concat(extract<63:8>(v6124), 0x1)
  t170 = concat(extract<63:8>(v6124), 0x0)
  t171 = (v6643 * v6637)
  t172 = (v6645 + v6629)
  t173 = (v6637 * v6625)
  t174 = (v6661 + v6657)
  t175 = (v6673 * v6675)
  t176 = (v6675 + v6665)
  t177 = (v6677 + v6665)
  t178 = (v6649 + v6697)
  t179 = (v6689 - v6697)
  t180 = (v6681 - v6697)
  t181 = (v6839 + v4202)
  t182 = (v6841 * v6635)
  t183 = (v6853 + v6849)
  t184 = (v6857 - v6855)
  t185 = (v6881 - v6873)
  t186 = (v6895 - v6873)
  t187 = (v6913 + v6905)
  t188 = (v6943 + v6935)
  t189 = (v6245 * v6635)
  t190 = (v7005 * v6635)
  t191 = (v7011 + v7007)
  t192 = (v7007 - v7021)
  t193 = (v7033 + v7025)
  t194 = (v7055 + v7047)
  t195 = (v7077 + v7069)
  t196 = (v7001 + v2883)
  t197 = (v7091 + v7021)
  t198 = (v7131 + v7123)
  t199 = (v7133 + v6247)
  t200 = extract<63:56>(v2048)
  t201 = extract<55:48>(v2048)
  t202 = extract<47:40>(v2048)
  t203 = extract<39:32>(v2048)
  t204 = extract<31:24>(v2048)
  t205 = extract<23:16>(v2048)
  t206 = extract<15:8>(v2048)
  t207 = extract<63:56>(v2050)
  t208 = extract<55:48>(v2050)
  t209 = extract<47:40>(v2050)
  t210 = extract<39:32>(v2050)
  t211 = extract<31:24>(v2050)
  t212 = extract<23:16>(v2050)
  t213 = extract<15:8>(v2050)
  t214 = extract<63:56>(v2054)
  t215 = extract<55:48>(v2054)
  t216 = extract<47:40>(v2054)
  t217 = extract<39:32>(v2054)
  t218 = extract<31:24>(v2054)
  t219 = extract<23:16>(v2054)
  t220 = extract<15:8>(v2054)
  t221 = extract<63:56>(v2058)
  t222 = extract<55:48>(v2058)
  t223 = extract<47:40>(v2058)
  t224 = extract<39:32>(v2058)
  t225 = extract<31:24>(v2058)
  t226 = extract<23:16>(v2058)
  t227 = extract<15:8>(v2058)
  t228 = extract<63:56>(v2056)
  t229 = extract<55:48>(v2056)
  t230 = extract<47:40>(v2056)
  t231 = extract<39:32>(v2056)
  t232 = extract<31:24>(v2056)
  t233 = extract<23:16>(v2056)
  t234 = extract<15:8>(v2056)
  t235 = extract<63:56>(v2051)
  t236 = extract<55:48>(v2051)
  t237 = extract<47:40>(v2051)
  t238 = extract<39:32>(v2051)
  t239 = extract<31:24>(v2051)
  t240 = extract<23:16>(v2051)
  t241 = extract<15:8>(v2051)
  t242 = extract<63:56>(v2053)
  t243 = extract<55:48>(v2053)
  t244 = extract<47:40>(v2053)
  t245 = extract<39:32>(v2053)
  t246 = extract<31:24>(v2053)
  t247 = extract<23:16>(v2053)
  t248 = extract<15:8>(v2053)
  t249 = extract<63:56>(v2055)
  t250 = extract<55:48>(v2055)
  t251 = extract<47:40>(v2055)
  t252 = extract<39:32>(v2055)
  t253 = extract<31:24>(v2055)
  t254 = extract<23:16>(v2055)
  t255 = extract<15:8>(v2055)
  t256 = extract<63:56>(v2057)
  t257 = extract<55:48>(v2057)
  t258 = extract<47:40>(v2057)
  t259 = extract<39:32>(v2057)
  t260 = extract<31:24>(v2057)
  t261 = extract<23:16>(v2057)
  t262 = extract<15:8>(v2057)
  t263 = extract<63:56>(v2403)
  t264 = extract<55:48>(v2403)
  t265 = extract<47:40>(v2403)
  t266 = extract<39:32>(v2403)
  t267 = extract<31:24>(v2403)
  t268 = extract<23:16>(v2403)
  t269 = extract<15:8>(v2403)
  t270 = extract<63:56>(v2059)
  t271 = extract<55:48>(v2059)
  t272 = extract<47:40>(v2059)
  t273 = extract<39:32>(v2059)
  t274 = extract<31:24>(v2059)
  t275 = extract<23:16>(v2059)
  t276 = extract<15:8>(v2059)
  t277 = extract<63:56>(v2049)
  t278 = extract<55:48>(v2049)
  t279 = extract<47:40>(v2049)
  t280 = extract<39:32>(v2049)
  t281 = extract<31:24>(v2049)
  t282 = extract<23:16>(v2049)
  t283 = extract<15:8>(v2049)
  t284 = extract<63:56>(v2805)
  t285 = extract<55:48>(v2805)
  t286 = extract<47:40>(v2805)
  t287 = extract<39:32>(v2805)
  t288 = extract<31:24>(v2805)
  t289 = extract<23:16>(v2805)
  t290 = extract<15:8>(v2805)
  t291 = extract<63:56>(v2831)
  t292 = extract<55:48>(v2831)
  t293 = extract<47:40>(v2831)
  t294 = extract<39:32>(v2831)
  t295 = extract<31:24>(v2831)
  t296 = extract<23:16>(v2831)
  t297 = extract<15:8>(v2831)
  t298 = extract<63:56>(v2943)
  t299 = extract<55:48>(v2943)
  t300 = extract<47:40>(v2943)
  t301 = extract<39:32>(v2943)
  t302 = extract<31:24>(v2943)
  t303 = extract<23:16>(v2943)
  t304 = extract<15:8>(v2943)
  t305 = extract<63:56>(v2956)
  t306 = extract<55:48>(v2956)
  t307 = extract<47:40>(v2956)
  t308 = extract<39:32>(v2956)
  t309 = extract<31:24>(v2956)
  t310 = extract<23:16>(v2956)
  t311 = extract<15:8>(v2956)
  t312 = extract<63:56>(v4202)
  t313 = extract<55:48>(v4202)
  t314 = extract<47:40>(v4202)
  t315 = extract<39:32>(v4202)
  t316 = extract<31:24>(v4202)
  t317 = extract<23:16>(v4202)
  t318 = extract<15:8>(v4202)
  t319 = (v4297 - v4304)
  t320 = (extract<31:0>(v4323) & extract<31:0>(v4244))
  t321 = extract<63:56>(v4368)
  t322 = extract<55:48>(v4368)
  t323 = extract<47:40>(v4368)
  t324 = extract<39:32>(v4368)
  t325 = extract<31:24>(v4367)
  t326 = extract<23:16>(v4367)
  t327 = extract<15:8>(v4367)
  t328 = extract<63:56>(v5070)
  t329 = extract<55:48>(v5070)
  t330 = extract<47:40>(v5070)
  t331 = extract<39:32>(v5070)
  t332 = extract<31:24>(v5070)
  t333 = extract<23:16>(v5070)
  t334 = extract<15:8>(v5070)
  t335 = extract<63:56>(v5164)
  t336 = extract<55:48>(v5164)
  t337 = extract<47:40>(v5164)
  t338 = extract<39:32>(v5164)
  t339 = extract<31:24>(v5164)
  t340 = extract<23:16>(v5164)
  t341 = extract<15:8>(v5164)
  t342 = extract<63:56>(v5259)
  t343 = extract<55:48>(v5259)
  t344 = extract<47:40>(v5259)
  t345 = extract<39:32>(v5259)
  t346 = extract<31:24>(v5259)
  t347 = extract<23:16>(v5259)
  t348 = extract<15:8>(v5259)
  t349 = extract<63:56>(v5043)
  t350 = extract<55:48>(v5043)
  t351 = extract<47:40>(v5043)
  t352 = extract<39:32>(v5043)
  t353 = extract<31:24>(v5043)
  t354 = extract<23:16>(v5043)
  t355 = extract<15:8>(v5043)
  t356 = (v5656 - v5663)
  t357 = ((((v6176 == 0) ? 0x1 : 0x0) | 0x1) & 0x1b)
  t358 = zext<?>(v6194)
  t359 = extract<63:56>(v6247)
  t360 = extract<55:48>(v6247)
  t361 = extract<47:40>(v6247)
  t362 = extract<39:32>(v6247)
  t363 = extract<31:24>(v6247)
  t364 = extract<23:16>(v6247)
  t365 = extract<15:8>(v6247)
  t366 = extract<63:56>(v6124)
  t367 = extract<55:48>(v6124)
  t368 = extract<47:40>(v6124)
  t369 = extract<39:32>(v6124)
  t370 = extract<31:24>(v6124)
  t371 = extract<23:16>(v6124)
  t372 = extract<15:8>(v6124)
  t373 = extract<63:56>(v6221)
  t374 = extract<55:48>(v6221)
  t375 = extract<47:40>(v6221)
  t376 = extract<39:32>(v6221)
  t377 = extract<31:24>(v6221)
  t378 = extract<23:16>(v6221)
  t379 = extract<15:8>(v6221)
  t380 = extract<63:56>(v6753)
  t381 = extract<55:48>(v6753)
  t382 = extract<47:40>(v6753)
  t383 = extract<39:32>(v6753)
  t384 = extract<31:24>(v6753)
  t385 = extract<23:16>(v6753)
  t386 = extract<15:8>(v6753)
  t387 = extract<63:56>(v6953)
  t388 = extract<55:48>(v6953)
  t389 = extract<47:40>(v6953)
  t390 = extract<39:32>(v6953)
  t391 = extract<31:24>(v6953)
  t392 = extract<23:16>(v6953)
  t393 = extract<15:8>(v6953)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14005da87: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1413bb7e3: mov rbp, rsp
    rbp = v2770;

    // 0x1413bb7ed: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1413bb7f5: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1413bb807: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1413bb813: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x1413bb81b: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1413bb846: mov rsi, rcx
    rsi = v2879;

    // 0x1413bb849: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1413bb869: mov rdx, r9
    rdx = v2844;

    // 0x1413bb87f: mov r14, qword ptr [r12 + 0xf0]
    r14 = v2406;

    // 0x1413bb88b: mov r10, rsi
    r10 = v2881;

    // 0x1413bb88e: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x1413bb89d: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x1413bb8c7: mov rdx, rax
    rdx = v2991;

    // 0x1413bb8f8: seta bl
    rbx = t1;

    // 0x1413bb940: sub rsi, rcx
    rsi = v3113;

    // 0x1413bb95a: add r11, rcx
    r11 = v3150;

    // 0x1413bb965: add r11, rdi
    r11 = v3158;

    // 0x1413bb99d: sub rax, rcx
    rax = v3240;

    // 0x1413bb9b0: add rsi, rcx
    rsi = v3266;

    // 0x1413bb9b7: add rsi, rdx
    rsi = v3274;

    // 0x1413bb9ca: mov rcx, r14
    rcx = v2935;

    // 0x1413bb9e9: mov rax, r13
    rax = v3356;

    // 0x1413bb9f7: mov rcx, rdx
    rcx = v3369;

    // 0x1413bb9fe: add rcx, rsi
    rcx = v3341;

    // 0x1413bba08: mov r12, rcx
    r12 = v3382;

    // 0x1413bba0b: add rcx, rax
    rcx = v3362;

    // 0x1413bba49: mov r8, rcx
    r8 = v3403;

    // 0x1413bba8f: mov r14, qword ptr [rbp - 0x50]
    r14 = v2935;

    // 0x1413bbaa8: mov rax, r14
    rax = v3614;

    // 0x1413bbabc: mov rax, rsi
    rax = v3420;

    // 0x1413bbb3d: mov r11, rcx
    r11 = v3882;

    // 0x1413bbb51: mov r12, qword ptr [rbp - 0x80]
    r12 = v2831;

    // 0x1413bbb55: mov rsi, r12
    rsi = v3929;

    // 0x1413bbb58: xor rsi, rdx
    rsi = t2;

    // 0x1413bbb5b: imul rsi, rdx
    rsi = t3;

    // 0x1413bbb5f: mov rcx, rsi
    rcx = v3940;

    // 0x1413bbb62: shr rcx, 0x3c
    rcx = t4;

    // 0x1413bbb66: mov rdi, rsi
    rdi = v3940;

    // 0x1413bbb69: shr rdi, 0x20
    rdi = t5;

    // 0x1413bbb6d: shr rdi, cl
    rdi = t6;

    // 0x1413bbb7d: xor rdi, rsi
    rdi = t7;

    // 0x1413bbb80: imul rdi, rdx
    rdi = t8;

    // 0x1413bbb8e: mov rdx, r12
    rdx = v3929;

    // 0x1413bbb91: mov r14, r12
    r14 = v3929;

    // 0x1413bbb94: xor rdx, rax
    rdx = t9;

    // 0x1413bbb97: imul rdx, rax
    rdx = t10;

    // 0x1413bbb9b: mov rcx, rdx
    rcx = v4003;

    // 0x1413bbb9e: shr rcx, 0x3c
    rcx = t11;

    // 0x1413bbba2: mov r10, rdx
    r10 = v4003;

    // 0x1413bbba5: shr r10, 0x20
    r10 = t12;

    // 0x1413bbba9: shr r10, cl
    r10 = t13;

    // 0x1413bbbb6: mov r8, r12
    r8 = v3929;

    // 0x1413bbbb9: xor r8, rsi
    r8 = t14;

    // 0x1413bbbbc: imul r8, rsi
    r8 = t15;

    // 0x1413bbbc0: mov rcx, r8
    rcx = v4043;

    // 0x1413bbbc3: shr rcx, 0x3c
    rcx = t16;

    // 0x1413bbbc7: mov r9, r8
    r9 = v4043;

    // 0x1413bbbca: shr r9, 0x20
    r9 = t17;

    // 0x1413bbbce: shr r9, cl
    r9 = t18;

    // 0x1413bbbd1: xor r10, rdx
    r10 = t19;

    // 0x1413bbbd4: imul r10, rax
    r10 = t20;

    // 0x1413bbbd8: xor r9, r8
    r9 = t21;

    // 0x1413bbbdb: imul r9, rsi
    r9 = t22;

    // 0x1413bbbdf: xor r9, rdi
    r9 = t23;

    // 0x1413bbbec: xor rdx, r9
    rdx = t24;

    // 0x1413bbbf9: mov rsi, r12
    rsi = v3929;

    // 0x1413bbbfc: xor rsi, rax
    rsi = t25;

    // 0x1413bbbff: imul rsi, rax
    rsi = t26;

    // 0x1413bbc03: mov rcx, rsi
    rcx = v4121;

    // 0x1413bbc06: shr rcx, 0x3c
    rcx = t27;

    // 0x1413bbc0a: mov r8, rsi
    r8 = v4121;

    // 0x1413bbc0d: shr r8, 0x20
    r8 = t28;

    // 0x1413bbc11: shr r8, cl
    r8 = t29;

    // 0x1413bbc14: xor r8, rsi
    r8 = t30;

    // 0x1413bbc17: imul r8, rax
    r8 = t31;

    // 0x1413bbc1b: xor r8, rdi
    r8 = t32;

    // 0x1413bbc28: xor rcx, r8
    rcx = t33;

    // 0x1413bbc2b: mov r12, qword ptr [rbp - 0x78]
    r12 = v2941;

    // 0x1413bbc33: add rbx, r11
    rbx = v3914;

    // 0x1413bbc3d: xor r10, rdi
    r10 = t34;

    // 0x1413bbc51: add rsi, r10
    rsi = t35;

    // 0x1413bbc56: or rcx, rdx
    rcx = t36;

    // 0x1413bbc59: sete al
    rax = t37;

    // 0x1413bbc66: mov r8, r14
    r8 = v3994;

    // 0x1413bbc69: xor r8, rdx
    r8 = t38;

    // 0x1413bbc6c: imul r8, rdx
    r8 = t39;

    // 0x1413bbc70: mov rcx, r8
    rcx = v4257;

    // 0x1413bbc73: shr rcx, 0x3c
    rcx = t40;

    // 0x1413bbc77: mov r9, r8
    r9 = v4257;

    // 0x1413bbc7a: shr r9, 0x20
    r9 = t41;

    // 0x1413bbc7e: shr r9, cl
    r9 = t42;

    // 0x1413bbc81: xor r9, r8
    r9 = t43;

    // 0x1413bbc84: imul r9, rdx
    r9 = t44;

    // 0x1413bbc88: xor r9, rdi
    r9 = t45;

    // 0x1413bbc9a: sete dl
    rdx = t46;

    // 0x1413bbc9d: mov r9, rdx
    r9 = v4321;

    // 0x1413bbcaa: mov r11, qword ptr [rbp - 0x18]
    r11 = v2818;

    // 0x1413bbcae: mov r8, r11
    r8 = v4327;

    // 0x1413bbcb8: mov rcx, r8
    rcx = v4338;

    // 0x1413bbcbf: mov rdi, r8
    rdi = v4338;

    // 0x1413bbcc6: shr rdi, cl
    rdi = v4353;

    // 0x1413bbcc9: and r9d, eax
    r9 = t47;

    // 0x1413bbccc: mov r10, r9
    r10 = v4368;

    // 0x1413bbce7: mov r8, r11
    r8 = v4327;

    // 0x1413bbcf1: mov rcx, r8
    rcx = v4410;

    // 0x1413bbcf8: mov rax, r8
    rax = v4410;

    // 0x1413bbd16: mov r8, r11
    r8 = v4327;

    // 0x1413bbd20: mov rcx, r8
    rcx = v4468;

    // 0x1413bbd27: mov r9, r8
    r9 = v4468;

    // 0x1413bbd55: imul rsi, r10
    rsi = t48;

    // 0x1413bbd72: sub r8, rsi
    r8 = t49;

    // 0x1413bbd75: imul r8, rax
    r8 = v4563;

    // 0x1413bbd90: mov r9, r11
    r9 = v4327;

    // 0x1413bbd9a: mov rcx, r9
    rcx = v4606;

    // 0x1413bbda1: mov r10, r9
    r10 = v4606;

    // 0x1413bbdda: mov r9, rcx
    r9 = v4688;

    // 0x1413bbdeb: mov r10, r11
    r10 = v4327;

    // 0x1413bbdf5: mov rcx, r10
    rcx = v4719;

    // 0x1413bbdfc: mov rdx, r10
    rdx = v4719;

    // 0x1413bbe17: add r8, rsi
    r8 = t50;

    // 0x1413bbe1a: mov rax, rdx
    rax = v4759;

    // 0x1413bbe1d: sub rax, r8
    rax = t51;

    // 0x1413bbe2a: add rdi, rax
    rdi = t52;

    // 0x1413bbe37: mov rbx, r14
    rbx = v3994;

    // 0x1413bbe3a: mov rsi, r14
    rsi = v3994;

    // 0x1413bbe3d: xor rsi, rax
    rsi = t53;

    // 0x1413bbe40: imul rsi, rax
    rsi = t54;

    // 0x1413bbe44: mov rcx, rsi
    rcx = v4818;

    // 0x1413bbe47: shr rcx, 0x3c
    rcx = t55;

    // 0x1413bbe4b: mov rdx, rsi
    rdx = v4818;

    // 0x1413bbe4e: shr rdx, 0x20
    rdx = t56;

    // 0x1413bbe52: shr rdx, cl
    rdx = t57;

    // 0x1413bbe59: add rdi, r8
    rdi = v4777;

    // 0x1413bbe5c: mov r10, rdi
    r10 = v4851;

    // 0x1413bbe5f: xor rdx, rsi
    rdx = t58;

    // 0x1413bbe62: imul rdx, rax
    rdx = t59;

    // 0x1413bbe70: mov r8, r14
    r8 = v3994;

    // 0x1413bbe73: xor r8, rsi
    r8 = t60;

    // 0x1413bbe76: imul r8, rsi
    r8 = t61;

    // 0x1413bbe7a: mov rcx, r8
    rcx = v4883;

    // 0x1413bbe7d: shr rcx, 0x3c
    rcx = t62;

    // 0x1413bbe81: mov rax, r8
    rax = v4883;

    // 0x1413bbe84: shr rax, 0x20
    rax = t63;

    // 0x1413bbe88: shr rax, cl
    rax = t64;

    // 0x1413bbe8b: xor rax, r8
    rax = t65;

    // 0x1413bbe8e: imul rax, rsi
    rax = t66;

    // 0x1413bbe92: xor rdx, rax
    rdx = t67;

    // 0x1413bbe9f: mov r8, r14
    r8 = v3994;

    // 0x1413bbea2: xor r8, rsi
    r8 = t68;

    // 0x1413bbea5: imul r8, rsi
    r8 = t69;

    // 0x1413bbea9: mov rcx, r8
    rcx = v4941;

    // 0x1413bbeac: shr rcx, 0x3c
    rcx = t70;

    // 0x1413bbeb0: mov r9, r8
    r9 = v4941;

    // 0x1413bbeb3: shr r9, 0x20
    r9 = t71;

    // 0x1413bbeb7: shr r9, cl
    r9 = t72;

    // 0x1413bbec4: xor rcx, rdx
    rcx = t73;

    // 0x1413bbec7: xor r9, r8
    r9 = t74;

    // 0x1413bbeca: imul r9, rsi
    r9 = t75;

    // 0x1413bbece: xor r9, rax
    r9 = t76;

    // 0x1413bbedb: xor rsi, r9
    rsi = t77;

    // 0x1413bbeee: mov dil, byte ptr [rbp - 0x10]
    rdi = t78;

    // 0x1413bbeff: mov r11, r10
    r11 = v4859;

    // 0x1413bbf02: sub r8, r10
    r8 = t79;

    // 0x1413bbf10: or rsi, rcx
    rsi = t80;

    // 0x1413bbf1a: sete dl
    rdx = t81;

    // 0x1413bbf27: mov r9, r14
    r9 = v3994;

    // 0x1413bbf2a: xor r9, rsi
    r9 = t82;

    // 0x1413bbf2d: imul r9, rsi
    r9 = t83;

    // 0x1413bbf31: mov rcx, r9
    rcx = v5101;

    // 0x1413bbf34: shr rcx, 0x3c
    rcx = t84;

    // 0x1413bbf38: mov r10, r9
    r10 = v5101;

    // 0x1413bbf3b: shr r10, 0x20
    r10 = t85;

    // 0x1413bbf3f: shr r10, cl
    r10 = t86;

    // 0x1413bbf42: xor r10, r9
    r10 = t87;

    // 0x1413bbf45: imul r10, rsi
    r10 = t88;

    // 0x1413bbf4c: xor r10, rax
    r10 = t89;

    // 0x1413bbf5b: xor rsi, r10
    rsi = t90;

    // 0x1413bbf65: sete cl
    rcx = t91;

    // 0x1413bbf68: mov rdi, rcx
    rdi = v5182;

    // 0x1413bbf75: mov r10, r14
    r10 = v3994;

    // 0x1413bbf78: xor r10, rsi
    r10 = t92;

    // 0x1413bbf7b: imul r10, rsi
    r10 = t93;

    // 0x1413bbf7f: mov rcx, r10
    rcx = v5197;

    // 0x1413bbf82: shr rcx, 0x3c
    rcx = t94;

    // 0x1413bbf86: mov r9, r10
    r9 = v5197;

    // 0x1413bbf89: shr r9, 0x20
    r9 = t95;

    // 0x1413bbf8d: shr r9, cl
    r9 = t96;

    // 0x1413bbf95: mov rdx, rdi
    rdx = v5228;

    // 0x1413bbf9c: xor r9, r10
    r9 = t97;

    // 0x1413bbf9f: imul r9, rsi
    r9 = t98;

    // 0x1413bbfa3: xor r9, rax
    r9 = t99;

    // 0x1413bbfad: mov rax, r9
    rax = v5259;

    // 0x1413bbfb0: sub rax, r11
    rax = t100;

    // 0x1413bbfb3: mov r14, r11
    r14 = v5043;

    // 0x1413bbfba: sub rax, r8
    rax = v5279;

    // 0x1413bbfc7: mov r10, rbx
    r10 = v4807;

    // 0x1413bbfca: xor r10, rsi
    r10 = t101;

    // 0x1413bbfcd: imul r10, rsi
    r10 = t102;

    // 0x1413bbfd1: mov rcx, r10
    rcx = v5319;

    // 0x1413bbfd4: shr rcx, 0x3c
    rcx = t103;

    // 0x1413bbfd8: mov r13, r10
    r13 = v5319;

    // 0x1413bbfdb: shr r13, 0x20
    r13 = t104;

    // 0x1413bbfdf: shr r13, cl
    r13 = t105;

    // 0x1413bbfec: add rdi, rax
    rdi = t106;

    // 0x1413bbfef: xor r13, r10
    r13 = t107;

    // 0x1413bbff2: imul r13, rsi
    r13 = t108;

    // 0x1413bc000: mov r10, rbx
    r10 = v4807;

    // 0x1413bc003: xor r10, rsi
    r10 = t109;

    // 0x1413bc006: imul r10, rsi
    r10 = t110;

    // 0x1413bc00a: mov rcx, r10
    rcx = v5380;

    // 0x1413bc00d: shr rcx, 0x3c
    rcx = t111;

    // 0x1413bc011: mov rax, r10
    rax = v5380;

    // 0x1413bc014: shr rax, 0x20
    rax = t112;

    // 0x1413bc018: shr rax, cl
    rax = t113;

    // 0x1413bc01b: xor rax, r10
    rax = t114;

    // 0x1413bc01e: imul rax, rsi
    rax = t115;

    // 0x1413bc022: xor rax, r13
    rax = t116;

    // 0x1413bc02f: mov r10, rbx
    r10 = v4807;

    // 0x1413bc032: xor r10, rsi
    r10 = t117;

    // 0x1413bc035: imul r10, rsi
    r10 = t118;

    // 0x1413bc039: mov rcx, r10
    rcx = v5438;

    // 0x1413bc03c: shr rcx, 0x3c
    rcx = t119;

    // 0x1413bc040: mov r11, r10
    r11 = v5438;

    // 0x1413bc043: shr r11, 0x20
    r11 = t120;

    // 0x1413bc047: shr r11, cl
    r11 = t121;

    // 0x1413bc054: xor rcx, rax
    rcx = t122;

    // 0x1413bc057: xor r11, r10
    r11 = t123;

    // 0x1413bc05a: imul r11, rsi
    r11 = t124;

    // 0x1413bc05e: xor r11, r13
    r11 = t125;

    // 0x1413bc06b: xor r10, r11
    r10 = t126;

    // 0x1413bc072: mov rsi, r12
    rsi = v4177;

    // 0x1413bc07f: add r9, r14
    r9 = v5287;

    // 0x1413bc08c: sub rdx, r9
    rdx = t127;

    // 0x1413bc09b: or r10, rcx
    r10 = t128;

    // 0x1413bc0a8: mov rax, qword ptr [rbp - 0x30]
    rax = v3181;

    // 0x1413bc0b4: sete r10b
    r10 = t129;

    // 0x1413bc0c2: mov rax, rbx
    rax = v4807;

    // 0x1413bc0c5: xor rax, r11
    rax = t130;

    // 0x1413bc0c8: imul rax, r11
    rax = t131;

    // 0x1413bc0cc: mov rcx, rax
    rcx = v5592;

    // 0x1413bc0cf: shr rcx, 0x3c
    rcx = t132;

    // 0x1413bc0d3: mov r15, rax
    r15 = v5592;

    // 0x1413bc0d6: shr r15, 0x20
    r15 = t133;

    // 0x1413bc0da: shr r15, cl
    r15 = t134;

    // 0x1413bc0e7: mov r12, qword ptr [rbp - 0xd0]
    r12 = v3286;

    // 0x1413bc0ee: mov r14, qword ptr [rbp - 0xa0]
    r14 = v4183;

    // 0x1413bc0f9: and r10b, sil
    r10 = t135;

    // 0x1413bc0fc: xor r15, rax
    r15 = t136;

    // 0x1413bc0ff: imul r15, r11
    r15 = t137;

    // 0x1413bc103: xor r15, r13
    r15 = t138;

    // 0x1413bc116: sete r11b
    r11 = t139;

    // 0x1413bc124: xor rbx, rsi
    rbx = t140;

    // 0x1413bc127: imul rbx, rsi
    rbx = t141;

    // 0x1413bc12b: mov rcx, rbx
    rcx = v5691;

    // 0x1413bc12e: shr rcx, 0x3c
    rcx = t142;

    // 0x1413bc132: mov r15, rbx
    r15 = v5691;

    // 0x1413bc135: shr r15, 0x20
    r15 = t143;

    // 0x1413bc139: shr r15, cl
    r15 = t144;

    // 0x1413bc143: xor r15, rbx
    r15 = t145;

    // 0x1413bc146: imul r15, rsi
    r15 = t146;

    // 0x1413bc14a: xor r15, r13
    r15 = t147;

    // 0x1413bc14d: sub r15, qword ptr [rbp - 0x60]
    r15 = t148;

    // 0x1413bc151: sub r15, r8
    r15 = v5747;

    // 0x1413bc154: sub r15, rdi
    r15 = v5755;

    // 0x1413bc157: sub r15, rdx
    r15 = v5763;

    // 0x1413bc164: add rax, r15
    rax = t149;

    // 0x1413bc167: add r9, qword ptr [rbp - 0x58]
    r9 = t150;

    // 0x1413bc16b: add r9, rdx
    r9 = v5789;

    // 0x1413bc172: add r9, rax
    r9 = v5797;

    // 0x1413bc17f: mov r14, qword ptr [rbp - 0x68]
    r14 = v2846;

    // 0x1413bc186: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2883;

    // 0x1413bc18a: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2805;

    // 0x1413bc18e: sub rcx, rdi
    rcx = t151;

    // 0x1413bc191: add rcx, rax
    rcx = t152;

    // 0x1413bc19e: add rdx, rcx
    rdx = t153;

    // 0x1413bc1a1: mov r15, qword ptr [rbp - 0x20]
    r15 = v4688;

    // 0x1413bc1a5: or r15, qword ptr [rbp - 0x28]
    r15 = v4548;

    // 0x1413bc1a9: imul rdx, r15
    rdx = v5850;

    // 0x1413bc1ad: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5228;

    // 0x1413bc1b1: or rsi, qword ptr [rbp - 0x18]
    rsi = v5053;

    // 0x1413bc1bf: imul rax, rdi
    rax = t154;

    // 0x1413bc1c3: mov rcx, rdi
    rcx = v5830;

    // 0x1413bc1c6: sub rax, rdx
    rax = t155;

    // 0x1413bc1cd: mov r12, rsi
    r12 = v5873;

    // 0x1413bc1d0: add rax, rdx
    rax = v5867;

    // 0x1413bc1dd: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v2969;

    // 0x1413bc1e4: mov rdi, rbx
    rdi = v5912;

    // 0x1413bc1ea: add rdi, rdi
    rdi = v5916;

    // 0x1413bc1ed: add rdx, rbx
    rdx = v5910;

    // 0x1413bc1f0: mov r8, rdx
    r8 = v5931;

    // 0x1413bc1f3: sub rdx, rdi
    rdx = v5931;

    // 0x1413bc200: mov r10, rbx
    r10 = v5912;

    // 0x1413bc20c: mov rdi, rbx
    rdi = v5912;

    // 0x1413bc21d: mov r13, rbx
    r13 = v5990;

    // 0x1413bc233: lea r8, [rax + rcx]
    r8 = t156;

    // 0x1413bc237: neg rax
    rax = t157;

    // 0x1413bc23a: mov r10, rax
    r10 = v6049;

    // 0x1413bc23d: sub r10, rcx
    r10 = t158;

    // 0x1413bc24d: add rdi, r10
    rdi = t159;

    // 0x1413bc250: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5538;

    // 0x1413bc258: add r8, rdi
    r8 = v6047;

    // 0x1413bc25b: sub rax, rdi
    rax = v6049;

    // 0x1413bc262: add rax, r8
    rax = v6104;

    // 0x1413bc265: mov rdx, r11
    rdx = v5722;

    // 0x1413bc268: or rdx, rcx
    rdx = v6098;

    // 0x1413bc26b: mov r10, rdx
    r10 = v6134;

    // 0x1413bc272: mov rdi, rcx
    rdi = v6098;

    // 0x1413bc280: mov r8, qword ptr [rbp - 0x88]
    r8 = v5164;

    // 0x1413bc287: or r8, qword ptr [rbp - 0x90]
    r8 = t160;

    // 0x1413bc28e: setne bl
    rbx = t161;

    // 0x1413bc291: or bl, cl
    rbx = t162;

    // 0x1413bc293: and bl, dl
    rbx = t163;

    // 0x1413bc295: movzx edx, bl
    rdx = t164;

    // 0x1413bc298: or rdx, r10
    rdx = v6196;

    // 0x1413bc2a5: imul r8, rdx
    r8 = t165;

    // 0x1413bc2b3: add rbx, r8
    rbx = t166;

    // 0x1413bc2b6: imul rbx, qword ptr [rbp - 0xf0]
    rbx = t167;

    // 0x1413bc2c7: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4664;

    // 0x1413bc2df: lea rsi, [r10 + r9 + 0x863b6]
    rsi = t168;

    // 0x1413bc2eb: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v2673;

    // 0x1413bc300: setne al
    rax = t169;

    // 0x1413bc310: or al, cl
    rax = t169;

    // 0x1413bc312: and al, r8b
    rax = t170;

    // 0x1413bc318: mov r14, r12
    r14 = v5900;

    // 0x1413bc31b: or rcx, r12
    rcx = v5900;

    // 0x1413bc31e: mov rax, qword ptr [rbp - 0x50]
    rax = v2935;

    // 0x1413bc322: mov r8, rax
    r8 = v6331;

    // 0x1413bc325: mov r9, qword ptr [rbp - 0xc0]
    r9 = v3882;

    // 0x1413bc32f: mov rbx, r8
    rbx = v6337;

    // 0x1413bc339: sub rsi, rbx
    rsi = v6351;

    // 0x1413bc34d: lea rsi, [rbx + r9]
    rsi = v6335;

    // 0x1413bc351: sub r8, rbx
    r8 = v6337;

    // 0x1413bc354: add rsi, r13
    rsi = v6381;

    // 0x1413bc357: sub r8, r13
    r8 = v6383;

    // 0x1413bc35e: add r8, rsi
    r8 = v6391;

    // 0x1413bc3d4: or r8, rax
    r8 = v6616;

    // 0x1413bc3e5: imul r12, r8
    r12 = v6627;

    // 0x1413bc3e9: mov r13, r8
    r13 = v6618;

    // 0x1413bc3ec: mov r9, qword ptr [rbp - 0xb8]
    r9 = v4368;

    // 0x1413bc3f3: imul r13, r9
    r13 = v6635;

    // 0x1413bc405: imul rsi, r13
    rsi = t171;

    // 0x1413bc409: add rsi, r12
    rsi = t172;

    // 0x1413bc40c: imul r8, rax
    r8 = v6641;

    // 0x1413bc410: imul r13, rbx
    r13 = t173;

    // 0x1413bc414: add r13, r8
    r13 = t174;

    // 0x1413bc421: mov r8, qword ptr [rbp - 0xf8]
    r8 = v2943;

    // 0x1413bc428: imul rax, r8
    rax = t175;

    // 0x1413bc42c: add r8, r13
    r8 = t176;

    // 0x1413bc42f: add rax, r13
    rax = t177;

    // 0x1413bc432: imul r15, r8
    r15 = v6681;

    // 0x1413bc436: add rsi, r15
    rsi = t178;

    // 0x1413bc439: sub rax, r15
    rax = t179;

    // 0x1413bc43c: sub r8, r15
    r8 = t180;

    // 0x1413bc443: mov r15, r14
    r15 = v6322;

    // 0x1413bc446: add rsi, rax
    rsi = v6701;

    // 0x1413bc449: sub r8, rax
    r8 = v6717;

    // 0x1413bc44c: mov rdi, qword ptr [rbp - 0x38]
    rdi = v6134;

    // 0x1413bc454: add r8, rsi
    r8 = v6731;

    // 0x1413bc46f: mov rcx, qword ptr [rbp - 0x100]
    rcx = v2956;

    // 0x1413bc476: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5566;

    // 0x1413bc47a: sub rcx, rsi
    rcx = v6804;

    // 0x1413bc481: add rax, rsi
    rax = v6806;

    // 0x1413bc495: add rax, qword ptr [rbp - 0xd8]
    rax = t181;

    // 0x1413bc49c: imul rax, r9
    rax = t182;

    // 0x1413bc4a0: mov r11, qword ptr [rbp - 0x58]
    r11 = v2792;

    // 0x1413bc4a4: lea rcx, [r11 + rax]
    rcx = t183;

    // 0x1413bc4b2: sub rsi, rcx
    rsi = t184;

    // 0x1413bc4b5: mov rbx, qword ptr [rbp - 0x20]
    rbx = v4688;

    // 0x1413bc4bd: add rax, rsi
    rax = v6849;

    // 0x1413bc4ca: sub r8, rax
    r8 = t185;

    // 0x1413bc4d2: mov r14, qword ptr [rbp - 0x98]
    r14 = v5259;

    // 0x1413bc4d9: sub r14, rax
    r14 = t186;

    // 0x1413bc4dc: sub r14, r8
    r14 = v6897;

    // 0x1413bc4e9: add rax, r14
    rax = t187;

    // 0x1413bc4f1: add rsi, rcx
    rsi = v6855;

    // 0x1413bc4f4: add rsi, r8
    rsi = v6927;

    // 0x1413bc501: add rcx, rsi
    rcx = t188;

    // 0x1413bc504: add rcx, rax
    rcx = v6945;

    // 0x1413bc529: imul r10, r9
    r10 = t189;

    // 0x1413bc537: imul rcx, r9
    rcx = t190;

    // 0x1413bc545: add rax, rcx
    rax = t191;

    // 0x1413bc548: imul rax, qword ptr [rbp - 0x28]
    rax = v7013;

    // 0x1413bc54d: sub rcx, rax
    rcx = t192;

    // 0x1413bc55a: add rsi, rcx
    rsi = t193;

    // 0x1413bc561: sub rcx, rsi
    rcx = v7025;

    // 0x1413bc56e: add r8, rcx
    r8 = t194;

    // 0x1413bc575: sub rcx, r8
    rcx = v7047;

    // 0x1413bc582: add r9, rcx
    r9 = t195;

    // 0x1413bc589: add r10, qword ptr [rbp - 0x48]
    r10 = t196;

    // 0x1413bc58d: add r10, rax
    r10 = t197;

    // 0x1413bc590: add r10, rsi
    r10 = v7099;

    // 0x1413bc593: add r10, r8
    r10 = v7107;

    // 0x1413bc596: add r10, r9
    r10 = v7115;

    // 0x1413bc5a3: add rax, r10
    rax = t198;

    // 0x1413bc5a6: add rax, qword ptr [rbp - 0x40]
    rax = t199;

    // 0x1413bc5aa: mov r12, rdx
    r12 = v6260;

    // 0x1413bc5b4: pop rbp
    rbp = v2057;

    // 0x140409e7b: mov rsp, r12
    rsp = v7149;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6124;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6411;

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
    rdi = v6753;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6820;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140409e8b: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t200;
    *(uint8_t*)0x7fff001fee4e = t201;
    *(uint8_t*)0x7fff001fee4d = t202;
    *(uint8_t*)0x7fff001fee4c = t203;
    *(uint8_t*)0x7fff001fee4b = t204;
    *(uint8_t*)0x7fff001fee4a = t205;
    *(uint8_t*)0x7fff001fee49 = t206;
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
    *(uint8_t*)0x7fff001fee77 = t207;
    *(uint8_t*)0x7fff001fee76 = t208;
    *(uint8_t*)0x7fff001fee75 = t209;
    *(uint8_t*)0x7fff001fee74 = t210;
    *(uint8_t*)0x7fff001fee73 = t211;
    *(uint8_t*)0x7fff001fee72 = t212;
    *(uint8_t*)0x7fff001fee71 = t213;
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
    *(uint8_t*)0x7fff001fee97 = t214;
    *(uint8_t*)0x7fff001fee96 = t215;
    *(uint8_t*)0x7fff001fee95 = t216;
    *(uint8_t*)0x7fff001fee94 = t217;
    *(uint8_t*)0x7fff001fee93 = t218;
    *(uint8_t*)0x7fff001fee92 = t219;
    *(uint8_t*)0x7fff001fee91 = t220;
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
    *(uint8_t*)0x7fff001feecf = t221;
    *(uint8_t*)0x7fff001feece = t222;
    *(uint8_t*)0x7fff001feecd = t223;
    *(uint8_t*)0x7fff001feecc = t224;
    *(uint8_t*)0x7fff001feecb = t225;
    *(uint8_t*)0x7fff001feeca = t226;
    *(uint8_t*)0x7fff001feec9 = t227;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t228;
    *(uint8_t*)0x7fff001fee26 = t229;
    *(uint8_t*)0x7fff001fee25 = t230;
    *(uint8_t*)0x7fff001fee24 = t231;
    *(uint8_t*)0x7fff001fee23 = t232;
    *(uint8_t*)0x7fff001fee22 = t233;
    *(uint8_t*)0x7fff001fee21 = t234;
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
    *(uint8_t*)0x7fff001fef2f = t235;
    *(uint8_t*)0x7fff001fef2e = t236;
    *(uint8_t*)0x7fff001fef2d = t237;
    *(uint8_t*)0x7fff001fef2c = t238;
    *(uint8_t*)0x7fff001fef2b = t239;
    *(uint8_t*)0x7fff001fef2a = t240;
    *(uint8_t*)0x7fff001fef29 = t241;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t242;
    *(uint8_t*)0x7fff001fef3e = t243;
    *(uint8_t*)0x7fff001fef3d = t244;
    *(uint8_t*)0x7fff001fef3c = t245;
    *(uint8_t*)0x7fff001fef3b = t246;
    *(uint8_t*)0x7fff001fef3a = t247;
    *(uint8_t*)0x7fff001fef39 = t248;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t249;
    *(uint8_t*)0x7fff001fef46 = t250;
    *(uint8_t*)0x7fff001fef45 = t251;
    *(uint8_t*)0x7fff001fef44 = t252;
    *(uint8_t*)0x7fff001fef43 = t253;
    *(uint8_t*)0x7fff001fef42 = t254;
    *(uint8_t*)0x7fff001fef41 = t255;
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
    *(uint8_t*)0x7fff001fef67 = t256;
    *(uint8_t*)0x7fff001fef66 = t257;
    *(uint8_t*)0x7fff001fef65 = t258;
    *(uint8_t*)0x7fff001fef64 = t259;
    *(uint8_t*)0x7fff001fef63 = t260;
    *(uint8_t*)0x7fff001fef62 = t261;
    *(uint8_t*)0x7fff001fef61 = t262;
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
    *(uint8_t*)0x7fff001fef97 = t263;
    *(uint8_t*)0x7fff001fef96 = t264;
    *(uint8_t*)0x7fff001fef95 = t265;
    *(uint8_t*)0x7fff001fef94 = t266;
    *(uint8_t*)0x7fff001fef93 = t267;
    *(uint8_t*)0x7fff001fef92 = t268;
    *(uint8_t*)0x7fff001fef91 = t269;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t270;
    *(uint8_t*)0x7fff001fef9e = t271;
    *(uint8_t*)0x7fff001fef9d = t272;
    *(uint8_t*)0x7fff001fef9c = t273;
    *(uint8_t*)0x7fff001fef9b = t274;
    *(uint8_t*)0x7fff001fef9a = t275;
    *(uint8_t*)0x7fff001fef99 = t276;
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
    *(uint8_t*)0x7fff001fefb7 = t277;
    *(uint8_t*)0x7fff001fefb6 = t278;
    *(uint8_t*)0x7fff001fefb5 = t279;
    *(uint8_t*)0x7fff001fefb4 = t280;
    *(uint8_t*)0x7fff001fefb3 = t281;
    *(uint8_t*)0x7fff001fefb2 = t282;
    *(uint8_t*)0x7fff001fefb1 = t283;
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

    // 0x1403e1acd: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14005da98: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14005daa9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1413bb7e2: push rbp
    *(uint8_t*)0x7fff001fee37 = t256;
    *(uint8_t*)0x7fff001fee36 = t257;
    *(uint8_t*)0x7fff001fee35 = t258;
    *(uint8_t*)0x7fff001fee34 = t259;
    *(uint8_t*)0x7fff001fee33 = t260;
    *(uint8_t*)0x7fff001fee32 = t261;
    *(uint8_t*)0x7fff001fee31 = t262;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1413bb7f1: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x9a;
    *(uint8_t*)0x7fff001fedde = 0x66;
    *(uint8_t*)0x7fff001feddd = 0x57;
    *(uint8_t*)0x7fff001feddc = 0xc9;
    *(uint8_t*)0x7fff001feddb = 0xa7;
    *(uint8_t*)0x7fff001fedda = 0xb6;
    *(uint8_t*)0x7fff001fedd9 = 0xc2;
    *(uint64_t*)0x7fff001fedd8 = v2792;

    // 0x1413bb7fa: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t284;
    *(uint8_t*)0x7fff001fedfe = t285;
    *(uint8_t*)0x7fff001fedfd = t286;
    *(uint8_t*)0x7fff001fedfc = t287;
    *(uint8_t*)0x7fff001fedfb = t288;
    *(uint8_t*)0x7fff001fedfa = t289;
    *(uint8_t*)0x7fff001fedf9 = t290;
    *(uint64_t*)0x7fff001fedf8 = v2805;

    // 0x1413bb803: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2818;

    // 0x1413bb80f: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t291;
    *(uint8_t*)0x7fff001fedb6 = t292;
    *(uint8_t*)0x7fff001fedb5 = t293;
    *(uint8_t*)0x7fff001fedb4 = t294;
    *(uint8_t*)0x7fff001fedb3 = t295;
    *(uint8_t*)0x7fff001fedb2 = t296;
    *(uint8_t*)0x7fff001fedb1 = t297;
    *(uint64_t*)0x7fff001fedb0 = v2831;

    // 0x1413bb82d: cmp r15, rax
    *(bytes<0>*)<sym> = 0x9d49af021b6cd0f1;

    // 0x1413bb830: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x1413bb840: cmp r15, rax
    *(bytes<0>*)<sym> = 0x9d49af021b6cd0f2;

    // 0x1413bb851: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint8_t*)0x7fff001fedeb = 0x40;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x3d;
    *(uint64_t*)0x7fff001fede8 = v2883;

    // 0x1413bb896: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t298;
    *(uint8_t*)0x7fff001fed3e = t299;
    *(uint8_t*)0x7fff001fed3d = t300;
    *(uint8_t*)0x7fff001fed3c = t301;
    *(uint8_t*)0x7fff001fed3b = t302;
    *(uint8_t*)0x7fff001fed3a = t303;
    *(uint8_t*)0x7fff001fed39 = t304;
    *(uint64_t*)0x7fff001fed38 = v2943;

    // 0x1413bb8a5: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t305;
    *(uint8_t*)0x7fff001fed36 = t306;
    *(uint8_t*)0x7fff001fed35 = t307;
    *(uint8_t*)0x7fff001fed34 = t308;
    *(uint8_t*)0x7fff001fed33 = t309;
    *(uint8_t*)0x7fff001fed32 = t310;
    *(uint8_t*)0x7fff001fed31 = t311;
    *(uint64_t*)0x7fff001fed30 = v2956;

    // 0x1413bb8b0: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v2969;

    // 0x1413bb8e4: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xe3df9ce40fe26311;

    // 0x1413bb8f5: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xe3df9ce40fe26312;

    // 0x1413bb90a: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x4861d43d27584fa;

    // 0x1413bb911: mov dword ptr [rbp - 0x20], esi
    *(uint32_t*)0x7fff001fee10 = 0x1;

    // 0x1413bb91e: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x4861d43d27584f9;

    // 0x1413bb924: mov byte ptr [rbp - 2], dl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1413bb950: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xf0;
    *(uint64_t*)0x7fff001fed40 = v2844;

    // 0x1413bb95d: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v2941;

    // 0x1413bb968: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v3181;

    // 0x1413bb9ba: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x8e;
    *(uint8_t*)0x7fff001fed66 = 0x76;
    *(uint8_t*)0x7fff001fed65 = 0x32;
    *(uint8_t*)0x7fff001fed64 = 0x81;
    *(uint8_t*)0x7fff001fed63 = 0xf4;
    *(uint8_t*)0x7fff001fed62 = 0xc4;
    *(uint8_t*)0x7fff001fed61 = 0x10;
    *(uint64_t*)0x7fff001fed60 = v3286;

    // 0x1413bb9c6: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v2935;

    // 0x1413bb9de: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3341;

    // 0x1413bba01: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v2673;

    // 0x1413bba62: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413bba69: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x121b7e;

    // 0x1413bbac5: cmp qword ptr [rbp - 0x28], r12
    *(bytes<0>*)<sym> = v3341;

    // 0x1413bbacc: cmp rsi, r12
    *(bytes<0>*)<sym> = v3420;

    // 0x1413bbaea: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413bbaf6: test ecx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413bbb08: cmp r8d, r11d
    *(bytes<0>*)<sym> = 0x116d8a;

    // 0x1413bbb40: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x46;
    *(uint8_t*)0x7fff001fed76 = 0x50;
    *(uint8_t*)0x7fff001fed75 = 0x54;
    *(uint8_t*)0x7fff001fed74 = 0x5b;
    *(uint8_t*)0x7fff001fed73 = 0x62;
    *(uint8_t*)0x7fff001fed72 = 0x92;
    *(uint8_t*)0x7fff001fed71 = 0x1b;
    *(uint64_t*)0x7fff001fed70 = v3882;

    // 0x1413bbc36: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = 0x46;
    *(uint8_t*)0x7fff001fed96 = 0x50;
    *(uint8_t*)0x7fff001fed95 = 0x54;
    *(uint8_t*)0x7fff001fed94 = 0x5b;
    *(uint8_t*)0x7fff001fed93 = 0x62;
    *(uint8_t*)0x7fff001fed92 = 0x92;
    *(uint8_t*)0x7fff001fed91 = 0x1b;
    *(uint64_t*)0x7fff001fed90 = v4183;

    // 0x1413bbc40: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t312;
    *(uint8_t*)0x7fff001fed5e = t313;
    *(uint8_t*)0x7fff001fed5d = t314;
    *(uint8_t*)0x7fff001fed5c = t315;
    *(uint8_t*)0x7fff001fed5b = t316;
    *(uint8_t*)0x7fff001fed5a = t317;
    *(uint8_t*)0x7fff001fed59 = t318;
    *(uint64_t*)0x7fff001fed58 = v4202;

    // 0x1413bbc97: cmp r9, rcx
    *(bytes<0>*)<sym> = t319;

    // 0x1413bbcc9: and r9d, eax
    *(bytes<0>*)<sym> = t320;

    // 0x1413bbccf: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = t321;
    *(uint8_t*)0x7fff001fed7e = t322;
    *(uint8_t*)0x7fff001fed7d = t323;
    *(uint8_t*)0x7fff001fed7c = t324;
    *(uint8_t*)0x7fff001fed7b = t325;
    *(uint8_t*)0x7fff001fed7a = t326;
    *(uint8_t*)0x7fff001fed79 = t327;
    *(uint64_t*)0x7fff001fed78 = v4368;

    // 0x1413bbd64: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4548;

    // 0x1413bbd7c: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0xb6;
    *(uint8_t*)0x7fff001fed86 = 0xe9;
    *(uint8_t*)0x7fff001fed85 = 0xf7;
    *(uint8_t*)0x7fff001fed84 = 0xf7;
    *(uint8_t*)0x7fff001fed83 = 0xef;
    *(uint8_t*)0x7fff001fed82 = 0xb5;
    *(uint8_t*)0x7fff001fed81 = 0xd9;
    *(uint64_t*)0x7fff001fed80 = v4575;

    // 0x1413bbdc6: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x23;
    *(uint8_t*)0x7fff001fed8e = 0x14;
    *(uint8_t*)0x7fff001fed8d = 0x2a;
    *(uint8_t*)0x7fff001fed8c = 0x12;
    *(uint8_t*)0x7fff001fed8b = 0xf;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0x3f;
    *(uint64_t*)0x7fff001fed88 = v4664;

    // 0x1413bbddd: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4688;

    // 0x1413bbe10: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x8f;
    *(uint8_t*)0x7fff001fed6e = 0x5;
    *(uint8_t*)0x7fff001fed6d = 0x54;
    *(uint8_t*)0x7fff001fed6c = 0xfb;
    *(uint8_t*)0x7fff001fed6b = 0x7f;
    *(uint8_t*)0x7fff001fed6a = 0x99;
    *(uint8_t*)0x7fff001fed69 = 0xf4;
    *(uint64_t*)0x7fff001fed68 = v4759;

    // 0x1413bbee4: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x1a;

    // 0x1413bbeea: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = 0x6c;
    *(uint8_t*)0x7fff001fedce = 0x7f;
    *(uint8_t*)0x7fff001fedcd = 0x57;
    *(uint8_t*)0x7fff001fedcc = 0x9e;
    *(uint8_t*)0x7fff001fedcb = 0xd7;
    *(uint8_t*)0x7fff001fedca = 0x4d;
    *(uint8_t*)0x7fff001fedc9 = 0xb7;
    *(uint64_t*)0x7fff001fedc8 = v2846;

    // 0x1413bbf08: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5053;

    // 0x1413bbf13: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t328;
    *(uint8_t*)0x7fff001feda6 = t329;
    *(uint8_t*)0x7fff001feda5 = t330;
    *(uint8_t*)0x7fff001feda4 = t331;
    *(uint8_t*)0x7fff001feda3 = t332;
    *(uint8_t*)0x7fff001feda2 = t333;
    *(uint8_t*)0x7fff001feda1 = t334;
    *(uint64_t*)0x7fff001feda0 = v5070;

    // 0x1413bbf5e: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t335;
    *(uint8_t*)0x7fff001fedae = t336;
    *(uint8_t*)0x7fff001fedad = t337;
    *(uint8_t*)0x7fff001fedac = t338;
    *(uint8_t*)0x7fff001fedab = t339;
    *(uint8_t*)0x7fff001fedaa = t340;
    *(uint8_t*)0x7fff001feda9 = t341;
    *(uint64_t*)0x7fff001feda8 = v5164;

    // 0x1413bbf98: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5228;

    // 0x1413bbfa6: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t342;
    *(uint8_t*)0x7fff001fed9e = t343;
    *(uint8_t*)0x7fff001fed9d = t344;
    *(uint8_t*)0x7fff001fed9c = t345;
    *(uint8_t*)0x7fff001fed9b = t346;
    *(uint8_t*)0x7fff001fed9a = t347;
    *(uint8_t*)0x7fff001fed99 = t348;
    *(uint64_t*)0x7fff001fed98 = v5259;

    // 0x1413bbfb6: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t349;
    *(uint8_t*)0x7fff001fedd6 = t350;
    *(uint8_t*)0x7fff001fedd5 = t351;
    *(uint8_t*)0x7fff001fedd4 = t352;
    *(uint8_t*)0x7fff001fedd3 = t353;
    *(uint8_t*)0x7fff001fedd2 = t354;
    *(uint8_t*)0x7fff001fedd1 = t355;
    *(uint64_t*)0x7fff001fedd0 = v5043;

    // 0x1413bc093: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5538;

    // 0x1413bc0b0: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5566;

    // 0x1413bc0f5: mov qword ptr [rcx + r12], r14
    *(uint8_t*)0x7fff001ff00f = 0x46;
    *(uint8_t*)0x7fff001ff00e = 0x50;
    *(uint8_t*)0x7fff001ff00d = 0x54;
    *(uint8_t*)0x7fff001ff00c = 0x5b;
    *(uint8_t*)0x7fff001ff00b = 0x62;
    *(uint8_t*)0x7fff001ff00a = 0x92;
    *(uint8_t*)0x7fff001ff009 = 0x1b;
    *(uint64_t*)0x7fff001ff008 = v5625;

    // 0x1413bc113: cmp r15, rax
    *(bytes<0>*)<sym> = t356;

    // 0x1413bc222: cmp rdx, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413bc22b: cmp r8, r10
    *(bytes<0>*)<sym> = v5960;

    // 0x1413bc26e: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6134;

    // 0x1413bc295: movzx edx, bl
    *(bytes<0>*)<sym> = t357;
    *(bytes<0>*)<sym> = t358;

    // 0x1413bc2e7: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t359;
    *(uint8_t*)0x7fff001fedf6 = t360;
    *(uint8_t*)0x7fff001fedf5 = t361;
    *(uint8_t*)0x7fff001fedf4 = t362;
    *(uint8_t*)0x7fff001fedf3 = t363;
    *(uint8_t*)0x7fff001fedf2 = t364;
    *(uint8_t*)0x7fff001fedf1 = t365;
    *(uint64_t*)0x7fff001fedf0 = v6247;

    // 0x1413bc2f2: mov qword ptr [rdx], rsi
    *(uint8_t*)0x7fff001fee47 = t359;
    *(uint8_t*)0x7fff001fee46 = t360;
    *(uint8_t*)0x7fff001fee45 = t361;
    *(uint8_t*)0x7fff001fee44 = t362;
    *(uint8_t*)0x7fff001fee43 = t363;
    *(uint8_t*)0x7fff001fee42 = t364;
    *(uint8_t*)0x7fff001fee41 = t365;
    *(uint64_t*)0x7fff001fee40 = v6247;

    // 0x1413bc2f5: mov qword ptr [rdx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t366;
    *(uint8_t*)0x7fff001fee4e = t367;
    *(uint8_t*)0x7fff001fee4d = t368;
    *(uint8_t*)0x7fff001fee4c = t369;
    *(uint8_t*)0x7fff001fee4b = t370;
    *(uint8_t*)0x7fff001fee4a = t371;
    *(uint8_t*)0x7fff001fee49 = t372;
    *(uint64_t*)0x7fff001fee48 = v6124;

    // 0x1413bc2f9: mov qword ptr [rdx + 0xa8], rbx
    *(uint8_t*)0x7fff001feeef = t373;
    *(uint8_t*)0x7fff001feeee = t374;
    *(uint8_t*)0x7fff001feeed = t375;
    *(uint8_t*)0x7fff001feeec = t376;
    *(uint8_t*)0x7fff001feeeb = t377;
    *(uint8_t*)0x7fff001feeea = t378;
    *(uint8_t*)0x7fff001feee9 = t379;
    *(uint64_t*)0x7fff001feee8 = v6221;

    // 0x1413bc361: mov qword ptr [rdx + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = 0x46;
    *(uint8_t*)0x7fff001fef36 = 0x50;
    *(uint8_t*)0x7fff001fef35 = 0x54;
    *(uint8_t*)0x7fff001fef34 = 0x5b;
    *(uint8_t*)0x7fff001fef33 = 0x62;
    *(uint8_t*)0x7fff001fef32 = 0x92;
    *(uint8_t*)0x7fff001fef31 = 0x1b;
    *(uint64_t*)0x7fff001fef30 = v6411;

    // 0x1413bc382: cmp r12b, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413bc393: cmp r12b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413bc3b9: cmp bl, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413bc457: mov qword ptr [rdx + 0x158], r8
    *(uint8_t*)0x7fff001fef9f = t380;
    *(uint8_t*)0x7fff001fef9e = t381;
    *(uint8_t*)0x7fff001fef9d = t382;
    *(uint8_t*)0x7fff001fef9c = t383;
    *(uint8_t*)0x7fff001fef9b = t384;
    *(uint8_t*)0x7fff001fef9a = t385;
    *(uint8_t*)0x7fff001fef99 = t386;
    *(uint64_t*)0x7fff001fef98 = v6753;

    // 0x1413bc484: mov qword ptr [rdx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6820;

    // 0x1413bc507: mov qword ptr [rdx + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t387;
    *(uint8_t*)0x7fff001fefde = t388;
    *(uint8_t*)0x7fff001fefdd = t389;
    *(uint8_t*)0x7fff001fefdc = t390;
    *(uint8_t*)0x7fff001fefdb = t391;
    *(uint8_t*)0x7fff001fefda = t392;
    *(uint8_t*)0x7fff001fefd9 = t393;
    *(uint64_t*)0x7fff001fefd8 = v6953;

    // 0x1413bc522: mov qword ptr [rdx + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x4b;
    *(uint8_t*)0x7fff001fefe6 = 0x70;
    *(uint8_t*)0x7fff001fefe5 = 0x68;
    *(uint8_t*)0x7fff001fefe4 = 0x43;
    *(uint8_t*)0x7fff001fefe3 = 0x6d;
    *(uint8_t*)0x7fff001fefe2 = 0x98;
    *(uint8_t*)0x7fff001fefe1 = 0x74;
    *(uint64_t*)0x7fff001fefe0 = v6982;

    // 0x140409e7e: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x9e;
    *(uint64_t*)0x7fff001fee38 = 0x140409e83;

    // 0x140409e8b: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x9e;
    *(uint64_t*)0x7fff001feff8 = 0x140409e8f;

    // 0x4650545b62923364: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = 0x18;
```
