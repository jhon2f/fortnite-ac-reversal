# Devirtualized pseudocode — chain driver_140497ad6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140497ad6` |
| seed | `0x7057e396426a8abf` |
| insns_emulated | `4000` |
| expected_insns | `1209` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xbb7ba0adc37bbf72` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1132 |
| raw mem_writes | 6772 |
| stmts after lifting | 7904 |
| constant-only writes before fold | 6970 |
| constant-only writes after fold  | 6970 |
| byte-stores coalesced | 126 |
| stmts killed by DCE | 6240 |
| CSE duplicate RHS avoided | 23 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.14 |

## Final register state (meta.final_regs)

```
   rax = 0xbb7ba0adc37baa20
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xbb7ba0adc37bbf74
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3870)
    t2 = (v3877 ^ v3875)
    t3 = (v3892 * v3875)
    t4 = (v3903 >> 0x3c)
    t5 = (v3912 >> 0x20)
    t6 = (v3914 >> (zext<64>(extract<7:0>(v3905)) & 0x3f))
    t7 = (v3879 ^ v3928)
    t8 = (v3930 * v3928)
    t9 = (v3941 >> 0x3c)
   t10 = (v3961 >> 0x20)
   t11 = (v3963 >> (zext<64>(extract<7:0>(v3943)) & 0x3f))
   t12 = zext<?>(v3977)
   t13 = zext<?>(v3985)
   t14 = zext<?>(v3990)
   t15 = zext<?>(v3998)
   t16 = zext<?>(v4003)
   t17 = concat(extract<63:8>(v4004), (extract<7:0>(v4003) ^ 0x6a))
   t18 = concat(extract<63:8>(v4004), ((extract<7:0>(v4003) ^ 0x6a) + 0xb1))
   t19 = (v4026 & 0xffffffffffffff00)
   t20 = zext<?>(v4036)
   t21 = (v4037 | v4028)
   t22 = (v4398 * v4039)
   t23 = (v5019 ^ v5015)
   t24 = (v5021 * v5015)
   t25 = (v5032 >> 0x3c)
   t26 = (v5041 >> 0x20)
   t27 = (v5043 >> (zext<64>(extract<7:0>(v5034)) & 0x3f))
   t28 = (v5050 ^ v5028)
   t29 = (v5075 * v5015)
   t30 = (v5088 ^ v5086)
   t31 = (v5090 * v5086)
   t32 = (v5101 >> 0x3c)
   t33 = (v5110 >> 0x20)
   t34 = (v5112 >> (zext<64>(extract<7:0>(v5103)) & 0x3f))
   t35 = (v5119 ^ v5097)
   t36 = (v5126 * v5086)
   t37 = (v5133 ^ v5082)
   t38 = (v5186 ^ v5179)
   t39 = concat(0x0, ((v5200 == 0) ? 0x1 : 0x0))
   t40 = (v5217 ^ v5215)
   t41 = (v5219 * v5215)
   t42 = (v5230 >> 0x3c)
   t43 = (v5239 >> 0x20)
   t44 = (v5241 >> (zext<64>(extract<7:0>(v5232)) & 0x3f))
   t45 = (v5248 ^ v5226)
   t46 = (v5255 * v5215)
   t47 = (v5262 ^ v5082)
   t48 = (v5273 ^ v5266)
   t49 = concat(0x0, ((v5287 == 0) ? 0x1 : 0x0))
   t50 = (v5282 | v5195)
   t51 = concat(extract<63:8>(v5226), ((v5307 == 1) ? 0x1 : 0x0))
   t52 = (v5313 ^ v5311)
   t53 = (v5315 * v5311)
   t54 = (v5326 >> 0x3c)
   t55 = (v5335 >> 0x20)
   t56 = (v5337 >> (zext<64>(extract<7:0>(v5328)) & 0x3f))
   t57 = (v5344 ^ v5322)
   t58 = (v5351 * v5311)
   t59 = concat(extract<63:8>(v5226), 0x0)
   t60 = (v5358 ^ v5082)
   t61 = concat(0x0, ((v5400 == 0) ? 0x1 : 0x0))
   t62 = concat(0x0, ((v5400 == 1) ? 0x1 : 0x0))
   t63 = (v5419 ^ v5417)
   t64 = (v5421 * v5417)
   t65 = (v5432 >> 0x3c)
   t66 = (v5441 >> 0x20)
   t67 = (v5443 >> (zext<64>(extract<7:0>(v5434)) & 0x3f))
   t68 = (v5450 ^ v5428)
   t69 = (v5477 * v5417)
   t70 = (v5484 ^ v5082)
   t71 = (v5564 + v5516)
   t72 = (v6675 * v6677)
   t73 = (v6699 * v6677)
   t74 = (v6739 * v6677)
   t75 = (v6761 * v6677)
   t76 = (v7104 | v7048)
   t77 = (v7120 | v7122)
   t78 = (v7124 | v7111)
   t79 = (v7156 * v7138)
   t80 = (v7138 * v7162)
   t81 = extract<127:64>((zext<?>(v7138) * 0xd10d52c4b7015548))
   t82 = (v7165 + v7158)
   t83 = (v7164 + v7177)
   t84 = ((v7187 + v7169) + zext<?>(v7181))
   t85 = (v7457 | v7118)
   t86 = (v7459 | v7468)
   t87 = (v7475 | v7122)
   t88 = (v7502 * v7509)
   t89 = (v7482 * v7509)
   t90 = (v7532 * v7530)
   t91 = (v7534 + v7511)
   t92 = zext<?>(v7563)
   t93 = zext<?>(v7571)
   t94 = (v7584 * v7509)
   t95 = zext<?>(v7592)
   t96 = zext<?>(v7595)
   t97 = zext<?>(v7603)
   t98 = (v7627 >> 0x1f)
   t99 = zext<?>(v7636)
  t100 = zext<?>(v7639)
  t101 = zext<?>(v7647)
  t102 = zext<?>(v7650)
  t103 = concat(0x0, (((~(v7684) & ~(v7688)) == 1) ? 0x1 : 0x0))
  t104 = zext<?>(v7702)
  t105 = zext<?>(v7718)
  t106 = zext<?>(v7727)
  t107 = (v7719 << 0x1f)
  t108 = (v7561 >> 0x3e)
  t109 = concat(0x0, extract<7:0>(v7756))
  t110 = concat(extract<63:8>(v7640), 0x0)
  t111 = concat(0x0, (((~(v7815) & ~(v7819)) == 1) ? 0x1 : 0x0))
  t112 = zext<?>(v7899)
  t113 = zext<?>(v7908)
  t114 = concat(extract<63:8>(v7909), ((v7922 == 1) ? 0x1 : 0x0))
  t115 = concat(0x0, ((((~(v7684) & ~(v7688)) == 1) ? 0x1 : 0x0) & ((v7922 == 1) ? 0x1 : 0x0)))
  t116 = concat(0x0, (((((~(v7684) & ~(v7688)) == 1) ? 0x1 : 0x0) & ((v7922 == 1) ? 0x1 : 0x0)) | (((~(v7815) & ~(v7819)) == 1) ? 0x1 : 0x0)))
  t117 = concat(0x0, ((((((~(v7684) & ~(v7688)) == 1) ? 0x1 : 0x0) & ((v7922 == 1) ? 0x1 : 0x0)) | (((~(v7815) & ~(v7819)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7756)))
  t118 = concat(0x0, (extract<7:0>(v7756) - ((((((~(v7684) & ~(v7688)) == 1) ? 0x1 : 0x0) & ((v7922 == 1) ? 0x1 : 0x0)) | (((~(v7815) & ~(v7819)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7756))))
  t119 = (v7972 & v7742)
  t120 = (v7981 * v7983)
  t121 = (v7586 + v7985)
  t122 = (v7989 + v7974)
  t123 = zext<?>(v8006)
  t124 = (v8007 << 0x3e)
  t125 = (v7997 + v8009)
  t126 = (v8024 * v8026)
  t127 = (v8028 + v7985)
  t128 = (v8328 * v8308)
  t129 = (v8391 * v8393)
  t130 = (v8393 * v8399)
  t131 = extract<127:64>((zext<?>(v8393) * 0xdb82504382181d0c))
  t132 = (v8402 + v8395)
  t133 = (v8401 + v8414)
  t134 = ((v8424 + v8406) + zext<?>(v8418))
  t135 = (v8500 * v4039)
  t136 = (v8506 + v3068)
  t137 = (v8516 * v8508)
  t138 = (v8502 + v8518)
  t139 = (v8530 - v8518)
  t140 = (v8508 - v8518)
  t141 = (v8615 - v8607)
  t142 = (v8625 + v8617)
  t143 = extract<63:56>(v2048)
  t144 = extract<55:48>(v2048)
  t145 = extract<47:40>(v2048)
  t146 = extract<39:32>(v2048)
  t147 = extract<31:24>(v2048)
  t148 = extract<23:16>(v2048)
  t149 = extract<15:8>(v2048)
  t150 = extract<63:56>(v2050)
  t151 = extract<55:48>(v2050)
  t152 = extract<47:40>(v2050)
  t153 = extract<39:32>(v2050)
  t154 = extract<31:24>(v2050)
  t155 = extract<23:16>(v2050)
  t156 = extract<15:8>(v2050)
  t157 = extract<63:56>(v2054)
  t158 = extract<55:48>(v2054)
  t159 = extract<47:40>(v2054)
  t160 = extract<39:32>(v2054)
  t161 = extract<31:24>(v2054)
  t162 = extract<23:16>(v2054)
  t163 = extract<15:8>(v2054)
  t164 = extract<63:56>(v2058)
  t165 = extract<55:48>(v2058)
  t166 = extract<47:40>(v2058)
  t167 = extract<39:32>(v2058)
  t168 = extract<31:24>(v2058)
  t169 = extract<23:16>(v2058)
  t170 = extract<15:8>(v2058)
  t171 = extract<63:56>(v2056)
  t172 = extract<55:48>(v2056)
  t173 = extract<47:40>(v2056)
  t174 = extract<39:32>(v2056)
  t175 = extract<31:24>(v2056)
  t176 = extract<23:16>(v2056)
  t177 = extract<15:8>(v2056)
  t178 = extract<63:56>(v2051)
  t179 = extract<55:48>(v2051)
  t180 = extract<47:40>(v2051)
  t181 = extract<39:32>(v2051)
  t182 = extract<31:24>(v2051)
  t183 = extract<23:16>(v2051)
  t184 = extract<15:8>(v2051)
  t185 = extract<63:56>(v2053)
  t186 = extract<55:48>(v2053)
  t187 = extract<47:40>(v2053)
  t188 = extract<39:32>(v2053)
  t189 = extract<31:24>(v2053)
  t190 = extract<23:16>(v2053)
  t191 = extract<15:8>(v2053)
  t192 = extract<63:56>(v2055)
  t193 = extract<55:48>(v2055)
  t194 = extract<47:40>(v2055)
  t195 = extract<39:32>(v2055)
  t196 = extract<31:24>(v2055)
  t197 = extract<23:16>(v2055)
  t198 = extract<15:8>(v2055)
  t199 = extract<63:56>(v2057)
  t200 = extract<55:48>(v2057)
  t201 = extract<47:40>(v2057)
  t202 = extract<39:32>(v2057)
  t203 = extract<31:24>(v2057)
  t204 = extract<23:16>(v2057)
  t205 = extract<15:8>(v2057)
  t206 = extract<63:56>(v2403)
  t207 = extract<55:48>(v2403)
  t208 = extract<47:40>(v2403)
  t209 = extract<39:32>(v2403)
  t210 = extract<31:24>(v2403)
  t211 = extract<23:16>(v2403)
  t212 = extract<15:8>(v2403)
  t213 = extract<63:56>(v2059)
  t214 = extract<55:48>(v2059)
  t215 = extract<47:40>(v2059)
  t216 = extract<39:32>(v2059)
  t217 = extract<31:24>(v2059)
  t218 = extract<23:16>(v2059)
  t219 = extract<15:8>(v2059)
  t220 = extract<63:56>(v2049)
  t221 = extract<55:48>(v2049)
  t222 = extract<47:40>(v2049)
  t223 = extract<39:32>(v2049)
  t224 = extract<31:24>(v2049)
  t225 = extract<23:16>(v2049)
  t226 = extract<15:8>(v2049)
  t227 = extract<63:56>(v2805)
  t228 = extract<55:48>(v2805)
  t229 = extract<47:40>(v2805)
  t230 = extract<39:32>(v2805)
  t231 = extract<31:24>(v2805)
  t232 = extract<23:16>(v2805)
  t233 = extract<15:8>(v2805)
  t234 = extract<63:56>(v2844)
  t235 = extract<55:48>(v2844)
  t236 = extract<47:40>(v2844)
  t237 = extract<39:32>(v2844)
  t238 = extract<31:24>(v2844)
  t239 = extract<23:16>(v2844)
  t240 = extract<15:8>(v2844)
  t241 = extract<63:56>(v2971)
  t242 = extract<55:48>(v2971)
  t243 = extract<47:40>(v2971)
  t244 = extract<39:32>(v2971)
  t245 = extract<31:24>(v2971)
  t246 = extract<23:16>(v2971)
  t247 = extract<15:8>(v2971)
  t248 = extract<63:56>(v2988)
  t249 = extract<55:48>(v2988)
  t250 = extract<47:40>(v2988)
  t251 = extract<39:32>(v2988)
  t252 = extract<31:24>(v2988)
  t253 = extract<23:16>(v2988)
  t254 = extract<15:8>(v2988)
  t255 = extract<63:56>(v3003)
  t256 = extract<55:48>(v3003)
  t257 = extract<47:40>(v3003)
  t258 = extract<39:32>(v3003)
  t259 = extract<31:24>(v3003)
  t260 = extract<23:16>(v3003)
  t261 = extract<15:8>(v3003)
  t262 = extract<63:56>(v3029)
  t263 = extract<55:48>(v3029)
  t264 = extract<47:40>(v3029)
  t265 = extract<39:32>(v3029)
  t266 = extract<31:24>(v3029)
  t267 = extract<23:16>(v3029)
  t268 = extract<15:8>(v3029)
  t269 = extract<63:56>(v3068)
  t270 = extract<55:48>(v3068)
  t271 = extract<47:40>(v3068)
  t272 = extract<39:32>(v3068)
  t273 = extract<31:24>(v3068)
  t274 = extract<23:16>(v3068)
  t275 = extract<15:8>(v3068)
  t276 = (extract<31:0>(v3029) * 0x16840d3f)
  t277 = extract<63:56>(v3871)
  t278 = extract<55:48>(v3871)
  t279 = extract<47:40>(v3871)
  t280 = extract<39:32>(v3871)
  t281 = extract<31:24>(v3870)
  t282 = extract<23:16>(v3870)
  t283 = extract<15:8>(v3870)
  t284 = (extract<31:0>(v3899) ^ extract<31:0>(v3921))
  t285 = (0x48d719d9 * v3977)
  t286 = (extract<31:0>(v3937) ^ extract<31:0>(v3970))
  t287 = (0x5354d8b1 * v3990)
  t288 = (v3998 ^ v3985)
  t289 = ((extract<7:0>(v4003) ^ 0x6a) + 0xb1)
  t290 = zext<?>(v4035)
  t291 = extract<63:56>(v4039)
  t292 = extract<55:48>(v4039)
  t293 = extract<47:40>(v4039)
  t294 = extract<39:32>(v4039)
  t295 = extract<31:24>(v4039)
  t296 = extract<23:16>(v4039)
  t297 = extract<15:8>(v4039)
  t298 = extract<63:56>(v4400)
  t299 = extract<55:48>(v4400)
  t300 = extract<47:40>(v4400)
  t301 = extract<39:32>(v4400)
  t302 = extract<31:24>(v4400)
  t303 = extract<23:16>(v4400)
  t304 = extract<15:8>(v4400)
  t305 = (v5371 - v5378)
  t306 = extract<63:56>(v5488)
  t307 = extract<55:48>(v5488)
  t308 = extract<47:40>(v5488)
  t309 = extract<39:32>(v5488)
  t310 = extract<31:24>(v5488)
  t311 = extract<23:16>(v5488)
  t312 = extract<15:8>(v5488)
  t313 = extract<63:56>(v7138)
  t314 = extract<55:48>(v7138)
  t315 = extract<47:40>(v7138)
  t316 = extract<39:32>(v7138)
  t317 = extract<31:24>(v7138)
  t318 = extract<23:16>(v7138)
  t319 = extract<15:8>(v7138)
  t320 = extract<63:56>(v7482)
  t321 = extract<55:48>(v7482)
  t322 = extract<47:40>(v7482)
  t323 = extract<39:32>(v7482)
  t324 = extract<31:24>(v7482)
  t325 = extract<23:16>(v7482)
  t326 = extract<15:8>(v7482)
  t327 = extract<63:56>(v7515)
  t328 = extract<55:48>(v7515)
  t329 = extract<47:40>(v7515)
  t330 = extract<39:32>(v7515)
  t331 = extract<31:24>(v7515)
  t332 = extract<23:16>(v7515)
  t333 = extract<15:8>(v7515)
  t334 = extract<63:56>(v7538)
  t335 = extract<55:48>(v7538)
  t336 = extract<47:40>(v7538)
  t337 = extract<39:32>(v7538)
  t338 = extract<31:24>(v7538)
  t339 = extract<23:16>(v7538)
  t340 = extract<15:8>(v7538)
  t341 = extract<31:0>(v7561)
  t342 = (v7592 & 0x7fffffff)
  t343 = (v7571 & 0x7fffffff)
  t344 = extract<31:0>(v7629)
  t345 = (v7636 & 0x7fffffff)
  t346 = -(v7603)
  t347 = (v7647 & 0x7fffffff)
  t348 = -(extract<31:0>(v7690))
  t349 = (0x7fffffff & v7718)
  t350 = (v7727 - v7702)
  t351 = extract<63:56>(v7326)
  t352 = extract<55:48>(v7326)
  t353 = extract<47:40>(v7326)
  t354 = extract<39:32>(v7326)
  t355 = extract<31:24>(v7326)
  t356 = extract<23:16>(v7326)
  t357 = extract<15:8>(v7326)
  t358 = (v7650 + extract<31:0>(v7690))
  t359 = -(v7899)
  t360 = (v7908 & 0x7fffffff)
  t361 = (extract<7:0>(v7756) - ((((((~(v7684) & ~(v7688)) == 1) ? 0x1 : 0x0) & ((v7922 == 1) ? 0x1 : 0x0)) | (((~(v7815) & ~(v7819)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7756)))
  t362 = zext<?>(v8005)
  t363 = extract<63:56>(v8070)
  t364 = extract<55:48>(v8070)
  t365 = extract<47:40>(v8070)
  t366 = extract<39:32>(v8070)
  t367 = extract<31:24>(v8070)
  t368 = extract<23:16>(v8070)
  t369 = extract<15:8>(v8070)
  t370 = extract<63:56>(v8383)
  t371 = extract<55:48>(v8383)
  t372 = extract<47:40>(v8383)
  t373 = extract<39:32>(v8383)
  t374 = extract<31:24>(v8383)
  t375 = extract<23:16>(v8383)
  t376 = extract<15:8>(v8383)
  t377 = extract<63:56>(v8572)
  t378 = extract<55:48>(v8572)
  t379 = extract<47:40>(v8572)
  t380 = extract<39:32>(v8572)
  t381 = extract<31:24>(v8572)
  t382 = extract<23:16>(v8572)
  t383 = extract<15:8>(v8572)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14155fe93: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14238860e: mov rbp, rsp
    rbp = v2770;

    // 0x142388618: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x142388623: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x142388644: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14238864d: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x142388659: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x14238868c: mov r8, rcx
    r8 = v2919;

    // 0x1423886ba: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x1423886ca: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x1423886d6: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2390;

    // 0x1423886de: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x1423886ed: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1423886fc: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x142388729: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x14238876c: mov r11, r8
    r11 = v3119;

    // 0x14238877c: mov rsi, rcx
    rsi = v3106;

    // 0x14238877f: mov r14, rcx
    r14 = v3106;

    // 0x142388782: xor r14, rbx
    r14 = v3148;

    // 0x142388789: mov rcx, r14
    rcx = v3161;

    // 0x142388790: mov rax, r14
    rax = v3161;

    // 0x1423887b8: mov rbx, rsi
    rbx = v3150;

    // 0x1423887bb: xor rbx, r11
    rbx = v3211;

    // 0x1423887c2: mov rcx, rbx
    rcx = v3222;

    // 0x1423887c9: mov r14, rbx
    r14 = v3222;

    // 0x1423887da: mov r11, r15
    r11 = v3001;

    // 0x142388802: mov r14, rsi
    r14 = v3150;

    // 0x142388809: xor r14, rbx
    r14 = v3295;

    // 0x142388810: mov rcx, r14
    rcx = v3317;

    // 0x142388817: mov r15, r14
    r15 = v3317;

    // 0x14238881e: shr r15, cl
    r15 = v3332;

    // 0x142388852: mov r14, rsi
    r14 = v3150;

    // 0x142388855: xor r14, rdx
    r14 = v3405;

    // 0x14238885c: mov rcx, r14
    rcx = v3416;

    // 0x142388863: mov r15, r14
    r15 = v3416;

    // 0x1423888a9: imul r10, rcx
    r10 = v3192;

    // 0x1423888ad: mov rax, rcx
    rax = v3518;

    // 0x1423888e0: imul r10, rax
    r10 = v3558;

    // 0x1423888e4: mov r14, rax
    r14 = v3529;

    // 0x1423888ea: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2919;

    // 0x14238893d: mov rdx, rax
    rdx = v3679;

    // 0x14238894b: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2857;

    // 0x142388952: mov rax, r8
    rax = v3698;

    // 0x14238897c: mov r9, r10
    r9 = v3737;

    // 0x14238899a: sub rax, rcx
    rax = v3780;

    // 0x1423889aa: mov rax, r14
    rax = v3588;

    // 0x1423889b1: imul r11, r14
    r11 = v3757;

    // 0x1423889bb: add rsi, rcx
    rsi = v3831;

    // 0x1423889c2: add rsi, r9
    rsi = v3839;

    // 0x1423889c9: imul ecx, dword ptr [rbp - 0xc0], 0x16840d3f
    rcx = t1;

    // 0x1423889dd: mov r11, rcx
    r11 = v3871;

    // 0x1423889e0: mov r15, rcx
    r15 = v3871;

    // 0x1423889e7: xor r11, r9
    r11 = t2;

    // 0x1423889ea: imul r11, r9
    r11 = t3;

    // 0x1423889ee: mov rcx, r11
    rcx = v3899;

    // 0x1423889f1: shr rcx, 0x3c
    rcx = t4;

    // 0x1423889f5: mov rbx, r11
    rbx = v3899;

    // 0x1423889f8: shr rbx, 0x20
    rbx = t5;

    // 0x1423889fc: shr rbx, cl
    rbx = t6;

    // 0x142388a09: xor r15, r14
    r15 = t7;

    // 0x142388a0c: imul r15, r14
    r15 = t8;

    // 0x142388a10: mov rcx, r15
    rcx = v3937;

    // 0x142388a13: shr rcx, 0x3c
    rcx = t9;

    // 0x142388a1e: mov r12, r15
    r12 = v3937;

    // 0x142388a21: shr r12, 0x20
    r12 = t10;

    // 0x142388a25: shr r12, cl
    r12 = t11;

    // 0x142388a28: xor r11d, ebx
    r11 = t12;

    // 0x142388a2b: imul r9d, r11d
    r9 = t13;

    // 0x142388a2f: xor r15d, r12d
    r15 = t14;

    // 0x142388a32: imul r14d, r15d
    r14 = t15;

    // 0x142388a36: xor r14d, r9d
    r14 = t16;

    // 0x142388a39: xor r14b, 0x6a
    r14 = t17;

    // 0x142388a3d: add r14b, 0xb1
    r14 = t18;

    // 0x142388a41: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3068;

    // 0x142388a48: and rcx, 0xffffffffffffff00
    rcx = t19;

    // 0x142388a4f: movzx esi, r14b
    rsi = t20;

    // 0x142388a53: or rsi, rcx
    rsi = t21;

    // 0x142388aa2: sub r8, rcx
    r8 = v4126;

    // 0x142388ab2: imul r9, rax
    r9 = v4114;

    // 0x142388abd: add rdi, rcx
    rdi = v4164;

    // 0x142388ac5: add rdi, rdx
    rdi = v4172;

    // 0x142388ad4: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3016;

    // 0x142388adb: mov r14, r9
    r14 = v4205;

    // 0x142388ae1: mov r12, r9
    r12 = v4205;

    // 0x142388af2: mov rbx, r15
    rbx = v4232;

    // 0x142388b00: add rbx, r11
    rbx = v4245;

    // 0x142388b0a: mov rcx, r8
    rcx = v4257;

    // 0x142388b11: add rcx, rbx
    rcx = v4249;

    // 0x142388b31: add r13, r13
    r13 = v4296;

    // 0x142388b3e: add rcx, rax
    rcx = v4311;

    // 0x142388b41: mov rdi, rcx
    rdi = v4313;

    // 0x142388b44: sub rcx, r13
    rcx = v4313;

    // 0x142388b59: mov r14, r9
    r14 = v4205;

    // 0x142388b7e: imul r14, rsi
    r14 = t22;

    // 0x142388b9d: mov rsi, rdx
    rsi = v4287;

    // 0x142388bef: mov r14, qword ptr [rbp - 0x20]
    r14 = v2870;

    // 0x142388c00: mov r10, rsi
    r10 = v4574;

    // 0x142388c14: mov rsi, r9
    rsi = v4205;

    // 0x142388c17: xor r9, r8
    r9 = v4621;

    // 0x142388c1e: mov rcx, r9
    rcx = v4632;

    // 0x142388c25: mov rdx, r9
    rdx = v4632;

    // 0x142388c4d: mov r8, rsi
    r8 = v4623;

    // 0x142388c50: mov r12, rsi
    r12 = v4623;

    // 0x142388c53: xor r8, rdi
    r8 = v4682;

    // 0x142388c5a: mov rcx, r8
    rcx = v4695;

    // 0x142388c61: mov rsi, r8
    rsi = v4695;

    // 0x142388c75: mov r11, r12
    r11 = v4686;

    // 0x142388c78: xor r11, r9
    r11 = v4724;

    // 0x142388c7f: mov rcx, r11
    rcx = v4735;

    // 0x142388c86: mov rbx, r11
    rbx = v4735;

    // 0x142388cb8: mov r9, r12
    r9 = v4686;

    // 0x142388cbb: xor r9, rdi
    r9 = v4802;

    // 0x142388cc2: mov rcx, r9
    rcx = v4813;

    // 0x142388cc9: mov r11, r9
    r11 = v4813;

    // 0x142388cef: add rax, r10
    rax = v4608;

    // 0x142388d22: mov r9, r12
    r9 = v4686;

    // 0x142388d25: xor r9, r8
    r9 = v4936;

    // 0x142388d2c: mov rcx, r9
    rcx = v4947;

    // 0x142388d33: mov r11, r9
    r11 = v4947;

    // 0x142388d59: mov rsi, rdx
    rsi = v5011;

    // 0x142388d66: mov r10, qword ptr [rbp - 0x38]
    r10 = v3871;

    // 0x142388d6a: mov r9, r10
    r9 = v5017;

    // 0x142388d6d: xor r9, rdx
    r9 = t23;

    // 0x142388d70: imul r9, rdx
    r9 = t24;

    // 0x142388d74: mov rcx, r9
    rcx = v5028;

    // 0x142388d77: shr rcx, 0x3c
    rcx = t25;

    // 0x142388d7b: mov r8, r9
    r8 = v5028;

    // 0x142388d7e: shr r8, 0x20
    r8 = t26;

    // 0x142388d82: shr r8, cl
    r8 = t27;

    // 0x142388d8b: xor r8, r9
    r8 = t28;

    // 0x142388d8e: imul r8, rdx
    r8 = t29;

    // 0x142388d9c: mov r9, r10
    r9 = v5017;

    // 0x142388d9f: xor r9, rdx
    r9 = t30;

    // 0x142388da2: imul r9, rdx
    r9 = t31;

    // 0x142388da6: mov rcx, r9
    rcx = v5097;

    // 0x142388da9: shr rcx, 0x3c
    rcx = t32;

    // 0x142388dad: mov r11, r9
    r11 = v5097;

    // 0x142388db0: shr r11, 0x20
    r11 = t33;

    // 0x142388db4: shr r11, cl
    r11 = t34;

    // 0x142388db7: xor r11, r9
    r11 = t35;

    // 0x142388dba: imul r11, rdx
    r11 = t36;

    // 0x142388dc5: mov r13, r14
    r13 = v4583;

    // 0x142388dc8: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3681;

    // 0x142388ddf: sub rdx, rdi
    rdx = v5165;

    // 0x142388de6: xor r11, r8
    r11 = t37;

    // 0x142388df5: xor r9, r11
    r9 = t38;

    // 0x142388df8: setne al
    rax = t39;

    // 0x142388e0c: mov rbx, r10
    rbx = v5017;

    // 0x142388e0f: xor rbx, r11
    rbx = t40;

    // 0x142388e12: imul rbx, r11
    rbx = t41;

    // 0x142388e16: mov rcx, rbx
    rcx = v5226;

    // 0x142388e19: shr rcx, 0x3c
    rcx = t42;

    // 0x142388e1d: mov r14, rbx
    r14 = v5226;

    // 0x142388e20: shr r14, 0x20
    r14 = t43;

    // 0x142388e24: shr r14, cl
    r14 = t44;

    // 0x142388e27: xor r14, rbx
    r14 = t45;

    // 0x142388e2a: imul r14, r11
    r14 = t46;

    // 0x142388e2e: xor r14, r8
    r14 = t47;

    // 0x142388e3d: xor rcx, r14
    rcx = t48;

    // 0x142388e40: setne al
    rax = t49;

    // 0x142388e47: or rcx, r9
    rcx = t50;

    // 0x142388e4a: sete bl
    rbx = t51;

    // 0x142388e57: mov r11, r10
    r11 = v5017;

    // 0x142388e5a: xor r11, r9
    r11 = t52;

    // 0x142388e5d: imul r11, r9
    r11 = t53;

    // 0x142388e61: mov rcx, r11
    rcx = v5322;

    // 0x142388e64: shr rcx, 0x3c
    rcx = t54;

    // 0x142388e68: mov r14, r11
    r14 = v5322;

    // 0x142388e6b: shr r14, 0x20
    r14 = t55;

    // 0x142388e6f: shr r14, cl
    r14 = t56;

    // 0x142388e72: xor r14, r11
    r14 = t57;

    // 0x142388e75: imul r14, r9
    r14 = t58;

    // 0x142388e79: and bl, sil
    rbx = t59;

    // 0x142388e7c: mov r15, rsi
    r15 = v5145;

    // 0x142388e7f: xor r14, r8
    r14 = t60;

    // 0x142388e93: setne al
    rax = t61;

    // 0x142388e9d: sete sil
    rsi = t62;

    // 0x142388eab: mov rax, r10
    rax = v5017;

    // 0x142388eae: xor rax, r9
    rax = t63;

    // 0x142388eb1: imul rax, r9
    rax = t64;

    // 0x142388eb5: mov rcx, rax
    rcx = v5428;

    // 0x142388eb8: shr rcx, 0x3c
    rcx = t65;

    // 0x142388ebc: mov r10, rax
    r10 = v5428;

    // 0x142388ebf: shr r10, 0x20
    r10 = t66;

    // 0x142388ec3: shr r10, cl
    r10 = t67;

    // 0x142388ed2: xor r10, rax
    r10 = t68;

    // 0x142388ed5: imul r10, r9
    r10 = t69;

    // 0x142388ed9: xor r10, r8
    r10 = t70;

    // 0x142388ee3: add rdx, rdi
    rdx = v5137;

    // 0x142388ee6: mov rdi, r10
    rdi = v5488;

    // 0x142388ee9: sub rdi, rdx
    rdi = v5514;

    // 0x142388ef6: mov r11, r12
    r11 = v4686;

    // 0x142388ef9: xor r11, r8
    r11 = v5524;

    // 0x142388f00: mov rcx, r11
    rcx = v5535;

    // 0x142388f07: mov rax, r11
    rax = v5535;

    // 0x142388f1b: add r14, rdi
    r14 = t71;

    // 0x142388f2f: mov r8, r12
    r8 = v4686;

    // 0x142388f32: xor r8, rdi
    r8 = v5585;

    // 0x142388f39: mov rcx, r8
    rcx = v5596;

    // 0x142388f40: mov r11, r8
    r11 = v5596;

    // 0x142388f7c: mov r8, r12
    r8 = v4686;

    // 0x142388f7f: xor r8, rdi
    r8 = v5677;

    // 0x142388f86: mov rcx, r8
    rcx = v5688;

    // 0x142388f8d: mov r11, r8
    r11 = v5688;

    // 0x142388fc0: mov r8, r12
    r8 = v4686;

    // 0x142388fc3: xor r8, rdi
    r8 = v5751;

    // 0x142388fca: mov rcx, r8
    rcx = v5762;

    // 0x142388fd1: mov r11, r8
    r11 = v5762;

    // 0x142389013: mov r8, r12
    r8 = v4686;

    // 0x142389016: xor r8, rdi
    r8 = v5853;

    // 0x14238901d: mov rcx, r8
    rcx = v5864;

    // 0x142389024: mov rsi, r8
    rsi = v5864;

    // 0x14238903f: add r14, rdx
    r14 = v5506;

    // 0x142389042: mov rax, rsi
    rax = v5904;

    // 0x142389045: sub rax, r14
    rax = v5930;

    // 0x142389052: mov r8, qword ptr [rbp - 0x50]
    r8 = v3150;

    // 0x142389056: xor r8, rdx
    r8 = v5940;

    // 0x14238905d: mov rcx, r8
    rcx = v5951;

    // 0x142389064: mov rsi, r8
    rsi = v5951;

    // 0x14238909e: mov r10, qword ptr [rbp - 0x10]
    r10 = v2919;

    // 0x1423890ba: sub r8, rdi
    r8 = v6067;

    // 0x1423890c8: mov rax, rsi
    rax = v6001;

    // 0x1423890cb: sub rax, r14
    rax = v6094;

    // 0x1423890ce: sub rax, r9
    rax = v6096;

    // 0x1423890d1: sub rax, r8
    rax = v6104;

    // 0x1423890eb: mov rax, r12
    rax = v4686;

    // 0x1423890ee: mov rbx, r12
    rbx = v4686;

    // 0x1423890f1: xor rbx, r11
    rbx = v6130;

    // 0x1423890f8: mov rcx, rbx
    rcx = v6143;

    // 0x1423890ff: mov rdx, rbx
    rdx = v6143;

    // 0x142389113: xor r12, r14
    r12 = v6172;

    // 0x14238911a: mov rcx, r12
    rcx = v6181;

    // 0x142389121: mov r13, r12
    r13 = v6181;

    // 0x142389139: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3588;

    // 0x14238913d: mov rsi, r10
    rsi = v6045;

    // 0x142389169: mov r14, rax
    r14 = v6132;

    // 0x14238916c: xor r14, r11
    r14 = v6284;

    // 0x142389173: mov rcx, r14
    rcx = v6295;

    // 0x14238917a: mov r12, r14
    r12 = v6295;

    // 0x1423891b7: mov r13, rax
    r13 = v6132;

    // 0x1423891ba: xor r13, r14
    r13 = v6377;

    // 0x1423891c1: mov rcx, r13
    rcx = v6388;

    // 0x1423891c8: mov r12, r13
    r12 = v6388;

    // 0x1423891f6: mov r10, qword ptr [rbp - 0x40]
    r10 = v3851;

    // 0x14238920a: mov r12, rcx
    r12 = v6469;

    // 0x142389217: xor rax, r11
    rax = v6478;

    // 0x14238921e: mov rcx, rax
    rcx = v6487;

    // 0x142389225: mov r14, rax
    r14 = v6487;

    // 0x14238922c: shr r14, cl
    r14 = v6502;

    // 0x142389240: sub r14, qword ptr [rbp - 0xe8]
    r14 = v6527;

    // 0x142389247: sub r14, r9
    r14 = v6545;

    // 0x14238924a: sub r14, r8
    r14 = v6553;

    // 0x14238924d: sub r14, r15
    r14 = v6561;

    // 0x14238925d: add rdi, qword ptr [rbp - 0xe0]
    rdi = v2792;

    // 0x142389264: add rdi, r8
    rdi = v6587;

    // 0x142389267: add rdi, r15
    rdi = v6595;

    // 0x14238927b: mov r11, r12
    r11 = v6476;

    // 0x142389282: add rax, rcx
    rax = v6613;

    // 0x142389289: mov rax, qword ptr [rbp - 0x70]
    rax = v5057;

    // 0x1423892b7: mov r9, qword ptr [rbp - 0x148]
    r9 = v2805;

    // 0x1423892be: imul rdx, r9
    rdx = t72;

    // 0x1423892c2: sub rdi, r10
    rdi = v6665;

    // 0x1423892c5: add rdx, rdi
    rdx = v6679;

    // 0x1423892d2: imul r8, r9
    r8 = t73;

    // 0x1423892d6: add r8, rdi
    r8 = v6701;

    // 0x1423892d9: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2870;

    // 0x1423892e3: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3666;

    // 0x1423892f7: imul rcx, r9
    rcx = t74;

    // 0x1423892fb: add rcx, rdi
    rcx = v6741;

    // 0x1423892fe: add rsi, rdi
    rsi = v6683;

    // 0x142389304: imul r15, r9
    r15 = t75;

    // 0x142389308: add r9, rdi
    r9 = v6677;

    // 0x14238930b: add r15, rdi
    r15 = v6768;

    // 0x14238930e: add rax, r10
    rax = v6456;

    // 0x142389311: mov r12, qword ptr [rbp - 0xa8]
    r12 = v5147;

    // 0x14238931c: add rax, rdx
    rax = v6798;

    // 0x14238931f: sub r8, rdx
    r8 = v6705;

    // 0x142389322: sub rcx, rdx
    rcx = v6745;

    // 0x142389325: sub rsi, rdx
    rsi = v6753;

    // 0x142389328: sub r9, rdx
    r9 = v6772;

    // 0x14238932b: sub r15, rdx
    r15 = v6780;

    // 0x14238932e: mov r14, qword ptr [rbp - 0x98]
    r14 = v5459;

    // 0x142389339: add rax, r8
    rax = v6852;

    // 0x14238933c: sub rcx, r8
    rcx = v6818;

    // 0x14238933f: sub rsi, r8
    rsi = v6826;

    // 0x142389342: sub r9, r8
    r9 = v6834;

    // 0x142389345: sub r15, r8
    r15 = v6842;

    // 0x14238934d: add rax, rcx
    rax = v6896;

    // 0x142389350: sub rsi, rcx
    rsi = v6872;

    // 0x142389353: sub r9, rcx
    r9 = v6880;

    // 0x142389356: sub r15, rcx
    r15 = v6888;

    // 0x14238935e: add rax, rsi
    rax = v6932;

    // 0x142389361: sub r9, rsi
    r9 = v6916;

    // 0x142389364: sub r15, rsi
    r15 = v6924;

    // 0x142389367: mov r8, qword ptr [rbp - 0x58]
    r8 = v6236;

    // 0x14238936f: add rax, r9
    rax = v6962;

    // 0x142389372: sub r15, r9
    r15 = v6952;

    // 0x142389379: add r15, rax
    r15 = v6966;

    // 0x14238938b: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v5664;

    // 0x142389394: mov rax, qword ptr [rbp - 0x20]
    rax = v2870;

    // 0x14238939a: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2919;

    // 0x1423893a0: or rax, qword ptr [rbp - 0x48]
    rax = v3634;

    // 0x1423893a4: or rdx, rax
    rdx = v7034;

    // 0x1423893a7: mov rsi, rdx
    rsi = v7041;

    // 0x1423893ac: mov rdx, rcx
    rdx = v7025;

    // 0x1423893cb: mov rdx, qword ptr [rbp - 0x150]
    rdx = v3392;

    // 0x1423893d4: mov r13, qword ptr [rbp - 0x78]
    r13 = v5289;

    // 0x1423893d8: or r9, r13
    r9 = v7102;

    // 0x1423893db: or r9, rsi
    r9 = t76;

    // 0x1423893de: mov rbx, qword ptr [rbp - 0x100]
    rbx = v5202;

    // 0x1423893e5: mov rax, rbx
    rax = v7118;

    // 0x1423893e8: mov r11, qword ptr [rbp - 0xf8]
    r11 = v5402;

    // 0x1423893ef: or rax, r11
    rax = t77;

    // 0x1423893f2: or rax, r9
    rax = t78;

    // 0x1423893f5: or rax, rdx
    rax = v7131;

    // 0x142389406: imul rcx, rax
    rcx = t79;

    // 0x142389414: mul rdx
    rax = t80;
    rdx = t81;

    // 0x142389417: add rdx, rcx
    rdx = t82;

    // 0x142389424: add rax, rcx
    rax = t83;

    // 0x142389431: adc rcx, rdx
    rcx = t84;

    // 0x14238943e: mov rsi, qword ptr [rbp - 0x128]
    rsi = v4184;

    // 0x142389445: mov r9, qword ptr [rbp - 0x110]
    r9 = v4873;

    // 0x142389450: mov rdx, qword ptr [rbp - 0x170]
    rdx = v2831;

    // 0x14238945b: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2818;

    // 0x14238946a: add rdx, rsi
    rdx = v7222;

    // 0x14238946d: add rdx, rcx
    rdx = v7216;

    // 0x14238947f: or r9, qword ptr [rbp - 0x178]
    r9 = v2889;

    // 0x142389486: mov rax, qword ptr [rbp - 0x68]
    rax = v2844;

    // 0x14238948a: sub rax, r10
    rax = v7287;

    // 0x14238948d: or r8, qword ptr [rbp - 0x38]
    r8 = v6476;

    // 0x142389491: or r9, r8
    r9 = v7280;

    // 0x142389498: imul r9, rax
    r9 = v7289;

    // 0x14238949c: add r9, r10
    r9 = v7322;

    // 0x14238949f: mov rdx, qword ptr [rbp - 0x80]
    rdx = v2988;

    // 0x1423894a3: sub rdx, r10
    rdx = v7334;

    // 0x1423894a6: mov rcx, r14
    rcx = v6850;

    // 0x1423894a9: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6021;

    // 0x1423894ad: or rcx, rdi
    rcx = v7346;

    // 0x1423894b4: or r12, qword ptr [rbp - 0x70]
    r12 = v5057;

    // 0x1423894b8: or r12, rcx
    r12 = v7348;

    // 0x1423894bf: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3150;

    // 0x1423894c3: sub rsi, r10
    rsi = v7384;

    // 0x1423894ca: sub rsi, r12
    rsi = v7386;

    // 0x1423894cd: sub rdx, r12
    rdx = v7336;

    // 0x1423894d5: add rcx, rsi
    rcx = v7412;

    // 0x1423894d8: mov rax, rdx
    rax = v7404;

    // 0x1423894db: sub rax, rsi
    rax = v7424;

    // 0x1423894e2: add rax, rcx
    rax = v7416;

    // 0x1423894e9: mov rdx, r13
    rdx = v7102;

    // 0x1423894ec: or rdx, rbx
    rdx = t85;

    // 0x1423894ef: mov rax, qword ptr [rbp - 0x48]
    rax = v3634;

    // 0x1423894f3: or rax, rdi
    rax = v7466;

    // 0x1423894f6: or rdx, rax
    rdx = t86;

    // 0x1423894f9: or rdx, r11
    rdx = t87;

    // 0x14238950d: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3003;

    // 0x142389514: imul rax, rdi
    rax = t88;

    // 0x142389518: imul rdx, rdi
    rdx = t89;

    // 0x14238952a: mov rcx, rdx
    rcx = v7515;

    // 0x14238952d: imul rcx, rsi
    rcx = t90;

    // 0x142389531: add rcx, rax
    rcx = t91;

    // 0x142389538: mov r12, qword ptr [rbp - 0xb0]
    r12 = v3666;

    // 0x142389542: mov r14, qword ptr [rbp - 0x180]
    r14 = v2971;

    // 0x142389549: or eax, r14d
    rax = t92;

    // 0x14238954c: lea r8d, [r12 + r14]
    r8 = t93;

    // 0x142389550: mov ebx, r8d
    rbx = t93;

    // 0x14238955a: imul r13, rdi
    r13 = t94;

    // 0x142389563: mov ecx, r14d
    rcx = t95;

    // 0x142389566: and ecx, edi
    rcx = t96;

    // 0x142389568: and ebx, edi
    rbx = t97;

    // 0x14238956d: mov rdx, r12
    rdx = v7557;

    // 0x142389574: mov rax, r14
    rax = v7561;

    // 0x142389577: shr rax, 0x1f
    rax = t98;

    // 0x14238957b: mov r11d, eax
    r11 = t99;

    // 0x14238957e: and r11d, edi
    r11 = t100;

    // 0x142389581: lea r10d, [rdx + rax]
    r10 = t101;

    // 0x142389585: or eax, edx
    rax = t102;

    // 0x142389594: seta cl
    rcx = t103;

    // 0x142389597: add r10d, esi
    r10 = t101;

    // 0x14238959a: mov ebx, r10d
    rbx = t101;

    // 0x14238959d: and ebx, edi
    rbx = t104;

    // 0x1423895a2: sub r10d, ecx
    r10 = t105;

    // 0x1423895a5: and edi, r10d
    rdi = t106;

    // 0x1423895a8: shl r10, 0x1f
    r10 = t107;

    // 0x1423895ac: or r8, r10
    r8 = v7735;

    // 0x1423895b3: shr r14, 0x3e
    r14 = t108;

    // 0x1423895ba: or r10b, r14b
    r10 = t109;

    // 0x1423895c0: seta r11b
    r11 = t110;

    // 0x1423895d7: mov r11, qword ptr [rbp - 0x158]
    r11 = v2673;

    // 0x1423895de: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6638;

    // 0x1423895e9: mov rdx, qword ptr [rbp - 0x60]
    rdx = v7250;

    // 0x1423895f1: mov rdx, qword ptr [rbp - 0x30]
    rdx = v7226;

    // 0x1423895fd: mov rdx, qword ptr [rbp - 0x80]
    rdx = v7438;

    // 0x142389608: seta dl
    rdx = t111;

    // 0x14238960b: add eax, ecx
    rax = t112;

    // 0x14238960d: neg eax
    rax = t113;

    // 0x142389614: sete al
    rax = t114;

    // 0x142389617: add r12b, r14b
    r12 = t109;

    // 0x14238961a: add r12b, sil
    r12 = t109;

    // 0x14238961d: and cl, al
    rcx = t115;

    // 0x14238961f: or cl, dl
    rcx = t116;

    // 0x142389621: add cl, r10b
    rcx = t117;

    // 0x142389624: sub r12b, cl
    r12 = t118;

    // 0x142389631: and rax, r8
    rax = t119;

    // 0x142389634: mov rcx, qword ptr [rbp - 0x48]
    rcx = v7515;

    // 0x142389642: imul rcx, rdx
    rcx = t120;

    // 0x142389646: add r13, rcx
    r13 = t121;

    // 0x142389649: add r13, rax
    r13 = t122;

    // 0x14238964c: movzx eax, r12b
    rax = t123;

    // 0x142389650: shl rax, 0x3e
    rax = t124;

    // 0x142389654: add r13, rax
    r13 = t125;

    // 0x142389657: mov rax, qword ptr [rbp - 0xc8]
    rax = v3003;

    // 0x142389668: imul rax, rdx
    rax = t126;

    // 0x14238966c: add rax, rcx
    rax = t127;

    // 0x14238966f: mov r10, qword ptr [rbp - 0x18]
    r10 = v6077;

    // 0x142389677: mov rcx, qword ptr [rbp - 0x50]
    rcx = v7538;

    // 0x14238967b: add rcx, r13
    rcx = v8046;

    // 0x14238967e: sub rax, r13
    rax = v8032;

    // 0x142389681: mov r15, qword ptr [rbp - 0x68]
    r15 = v7297;

    // 0x142389689: add rax, rcx
    rax = v8048;

    // 0x14238969d: mov rax, qword ptr [rbp - 0xa0]
    rax = v3016;

    // 0x1423896b6: mov rdi, qword ptr [rbp - 0x138]
    rdi = v4574;

    // 0x1423896c0: mov rsi, rax
    rsi = v8105;

    // 0x1423896c3: mov r12, qword ptr [rbp - 0x70]
    r12 = v5057;

    // 0x1423896cb: add rdi, rsi
    rdi = v8103;

    // 0x1423896d1: mov r8, rdi
    r8 = v8121;

    // 0x1423896d4: mov r9, qword ptr [rbp - 0xa8]
    r9 = v5147;

    // 0x1423896df: add rsi, rcx
    rsi = v8141;

    // 0x1423896e2: sub rax, rsi
    rax = v8105;

    // 0x1423896e8: mov rdi, qword ptr [rbp - 0x188]
    rdi = v3081;

    // 0x1423896f2: lea rsi, [r8 + rcx]
    rsi = v8137;

    // 0x1423896f6: sub rdx, rcx
    rdx = v8161;

    // 0x1423896f9: sub rdi, rcx
    rdi = v8171;

    // 0x1423896fc: mov rbx, qword ptr [rbp - 0x98]
    rbx = v5459;

    // 0x142389707: add rsi, rdx
    rsi = v8179;

    // 0x14238970a: sub rax, rdx
    rax = v8153;

    // 0x14238970d: sub rdi, rdx
    rdi = v8189;

    // 0x142389710: mov rcx, rax
    rcx = v8211;

    // 0x142389713: mov r14, qword ptr [rbp - 0x28]
    r14 = v6021;

    // 0x14238971b: add rsi, rcx
    rsi = v8203;

    // 0x14238971e: sub rdi, rcx
    rdi = v8219;

    // 0x142389721: sub rax, rcx
    rax = v8211;

    // 0x142389728: add rsi, rdi
    rsi = v8235;

    // 0x14238972b: sub rax, rdi
    rax = v8251;

    // 0x14238972e: mov rdi, r15
    rdi = v8064;

    // 0x142389735: add rax, rsi
    rax = v8263;

    // 0x14238973f: mov rax, r9
    rax = v8139;

    // 0x142389742: mov r8, r9
    r8 = v8139;

    // 0x142389745: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3029;

    // 0x14238975e: add rdx, rcx
    rdx = v8308;

    // 0x14238976b: imul rsi, rcx
    rsi = t128;

    // 0x14238977d: add rsi, rcx
    rsi = v8330;

    // 0x142389780: mov r15, qword ptr [rbp - 0x20]
    r15 = v7348;

    // 0x142389788: add rdx, rsi
    rdx = v8320;

    // 0x14238978b: sub rcx, rsi
    rcx = v8336;

    // 0x14238978e: mov rax, rdi
    rax = v8279;

    // 0x142389791: or rax, r10
    rax = v8040;

    // 0x142389798: add rcx, rdx
    rcx = v8354;

    // 0x1423897a5: mov rax, qword ptr [rbp - 0x10]
    rax = v7138;

    // 0x1423897a9: imul rsi, rax
    rsi = t129;

    // 0x1423897b7: mul rdx
    rax = t130;
    rdx = t131;

    // 0x1423897ba: add rdx, rsi
    rdx = t132;

    // 0x1423897c7: add rax, rsi
    rax = t133;

    // 0x1423897d4: adc rsi, rdx
    rsi = t134;

    // 0x1423897de: mov rdx, qword ptr [rbp - 0x190]
    rdx = v3055;

    // 0x1423897e9: mov rcx, qword ptr [rbp - 0x198]
    rcx = v3042;

    // 0x1423897f7: add rdx, rcx
    rdx = v8453;

    // 0x1423897fa: add rdx, rsi
    rdx = v8447;

    // 0x142389815: imul rax, qword ptr [rbp - 0x160]
    rax = t135;

    // 0x14238981d: mov rdx, qword ptr [rbp - 0x168]
    rdx = v4400;

    // 0x142389824: add rdx, qword ptr [rbp - 0xd0]
    rdx = t136;

    // 0x14238982b: mov rsi, qword ptr [rbp - 0x78]
    rsi = v7482;

    // 0x14238982f: imul rsi, rdx
    rsi = t137;

    // 0x142389833: add rax, rsi
    rax = t138;

    // 0x142389836: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4400;

    // 0x14238983d: sub rcx, rsi
    rcx = t139;

    // 0x142389840: sub rdx, rsi
    rdx = t140;

    // 0x142389847: add rax, rcx
    rax = v8522;

    // 0x14238984a: sub rdx, rcx
    rdx = v8540;

    // 0x142389851: add rdx, rax
    rdx = v8552;

    // 0x142389865: mov rcx, qword ptr [rbp - 0x140]
    rcx = v4892;

    // 0x142389873: add rax, rcx
    rax = v8593;

    // 0x142389876: mov rdx, qword ptr [rbp - 0x130]
    rdx = v5488;

    // 0x14238987d: sub rdx, rax
    rdx = t141;

    // 0x14238988a: add rcx, rdx
    rcx = t142;

    // 0x142389891: mov rdx, qword ptr [rbp - 0x120]
    rdx = v5904;

    // 0x14238989b: sub rdx, rcx
    rdx = v8641;

    // 0x14238989e: mov rsi, rdx
    rsi = v8649;

    // 0x1423898b2: mov rsi, qword ptr [rbp - 0x118]
    rsi = v6001;

    // 0x1423898bc: sub rsi, rcx
    rsi = v8675;

    // 0x1423898bf: sub rsi, rdx
    rsi = v8683;

    // 0x1423898c2: mov rdi, rsi
    rdi = v8691;

    // 0x1423898d2: mov rbx, qword ptr [rbp - 0x58]
    rbx = v6236;

    // 0x1423898da: mov rdi, qword ptr [rbp - 0x108]
    rdi = v6527;

    // 0x1423898e4: sub rdi, rcx
    rdi = v8719;

    // 0x1423898e7: sub rdi, rdx
    rdi = v8727;

    // 0x1423898ea: sub rdi, rsi
    rdi = v8735;

    // 0x1423898ed: mov r9, rdi
    r9 = v8743;

    // 0x142389904: add rax, rcx
    rax = v8763;

    // 0x142389907: add rax, rdx
    rax = v8771;

    // 0x14238990a: add rax, rsi
    rax = v8779;

    // 0x14238991a: mov r14, qword ptr [rbp - 0x38]
    r14 = v6476;

    // 0x142389922: add rcx, rdi
    rcx = v8797;

    // 0x142389936: mov r9, r12
    r9 = v8115;

    // 0x142389947: add rcx, rax
    rcx = v8838;

    // 0x14238994e: sub rax, rcx
    rax = v8834;

    // 0x14238995b: add rdx, rax
    rdx = v8860;

    // 0x142389962: sub rax, rdx
    rax = v8852;

    // 0x14238996f: add rsi, rax
    rsi = v8882;

    // 0x142389976: sub rax, rsi
    rax = v8874;

    // 0x142389983: add rdi, rax
    rdi = v8904;

    // 0x142389998: sub rax, rdi
    rax = v8896;

    // 0x14238999b: add rax, r8
    rax = v8918;

    // 0x1423899a2: add r9, qword ptr [rbp - 0xd8]
    r9 = v3001;

    // 0x1423899a9: add r9, rcx
    r9 = v8944;

    // 0x1423899ac: add r9, rdx
    r9 = v8952;

    // 0x1423899af: add r9, rsi
    r9 = v8960;

    // 0x1423899b2: add r9, rdi
    r9 = v8968;

    // 0x1423899b5: add r9, rax
    r9 = v8976;

    // 0x1423899c9: mov r12, r11
    r12 = v7821;

    // 0x1423899d3: pop rbp
    rbp = v2057;

    // 0x1403aa6ea: mov rsp, r12
    rsp = v9010;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6986;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7326;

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
    rsi = v7884;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8070;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8285;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8383;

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
    rdx = v8572;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403aa6fa: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t143;
    *(uint8_t*)0x7fff001fee4e = t144;
    *(uint8_t*)0x7fff001fee4d = t145;
    *(uint8_t*)0x7fff001fee4c = t146;
    *(uint8_t*)0x7fff001fee4b = t147;
    *(uint8_t*)0x7fff001fee4a = t148;
    *(uint8_t*)0x7fff001fee49 = t149;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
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
    *(uint8_t*)0x7fff001fee77 = t150;
    *(uint8_t*)0x7fff001fee76 = t151;
    *(uint8_t*)0x7fff001fee75 = t152;
    *(uint8_t*)0x7fff001fee74 = t153;
    *(uint8_t*)0x7fff001fee73 = t154;
    *(uint8_t*)0x7fff001fee72 = t155;
    *(uint8_t*)0x7fff001fee71 = t156;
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
    *(uint8_t*)0x7fff001fee97 = t157;
    *(uint8_t*)0x7fff001fee96 = t158;
    *(uint8_t*)0x7fff001fee95 = t159;
    *(uint8_t*)0x7fff001fee94 = t160;
    *(uint8_t*)0x7fff001fee93 = t161;
    *(uint8_t*)0x7fff001fee92 = t162;
    *(uint8_t*)0x7fff001fee91 = t163;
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
    *(uint8_t*)0x7fff001feecf = t164;
    *(uint8_t*)0x7fff001feece = t165;
    *(uint8_t*)0x7fff001feecd = t166;
    *(uint8_t*)0x7fff001feecc = t167;
    *(uint8_t*)0x7fff001feecb = t168;
    *(uint8_t*)0x7fff001feeca = t169;
    *(uint8_t*)0x7fff001feec9 = t170;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t171;
    *(uint8_t*)0x7fff001fee26 = t172;
    *(uint8_t*)0x7fff001fee25 = t173;
    *(uint8_t*)0x7fff001fee24 = t174;
    *(uint8_t*)0x7fff001fee23 = t175;
    *(uint8_t*)0x7fff001fee22 = t176;
    *(uint8_t*)0x7fff001fee21 = t177;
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
    *(uint8_t*)0x7fff001fef2f = t178;
    *(uint8_t*)0x7fff001fef2e = t179;
    *(uint8_t*)0x7fff001fef2d = t180;
    *(uint8_t*)0x7fff001fef2c = t181;
    *(uint8_t*)0x7fff001fef2b = t182;
    *(uint8_t*)0x7fff001fef2a = t183;
    *(uint8_t*)0x7fff001fef29 = t184;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t185;
    *(uint8_t*)0x7fff001fef3e = t186;
    *(uint8_t*)0x7fff001fef3d = t187;
    *(uint8_t*)0x7fff001fef3c = t188;
    *(uint8_t*)0x7fff001fef3b = t189;
    *(uint8_t*)0x7fff001fef3a = t190;
    *(uint8_t*)0x7fff001fef39 = t191;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t192;
    *(uint8_t*)0x7fff001fef46 = t193;
    *(uint8_t*)0x7fff001fef45 = t194;
    *(uint8_t*)0x7fff001fef44 = t195;
    *(uint8_t*)0x7fff001fef43 = t196;
    *(uint8_t*)0x7fff001fef42 = t197;
    *(uint8_t*)0x7fff001fef41 = t198;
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
    *(uint8_t*)0x7fff001fef67 = t199;
    *(uint8_t*)0x7fff001fef66 = t200;
    *(uint8_t*)0x7fff001fef65 = t201;
    *(uint8_t*)0x7fff001fef64 = t202;
    *(uint8_t*)0x7fff001fef63 = t203;
    *(uint8_t*)0x7fff001fef62 = t204;
    *(uint8_t*)0x7fff001fef61 = t205;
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
    *(uint8_t*)0x7fff001fef97 = t206;
    *(uint8_t*)0x7fff001fef96 = t207;
    *(uint8_t*)0x7fff001fef95 = t208;
    *(uint8_t*)0x7fff001fef94 = t209;
    *(uint8_t*)0x7fff001fef93 = t210;
    *(uint8_t*)0x7fff001fef92 = t211;
    *(uint8_t*)0x7fff001fef91 = t212;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t213;
    *(uint8_t*)0x7fff001fef9e = t214;
    *(uint8_t*)0x7fff001fef9d = t215;
    *(uint8_t*)0x7fff001fef9c = t216;
    *(uint8_t*)0x7fff001fef9b = t217;
    *(uint8_t*)0x7fff001fef9a = t218;
    *(uint8_t*)0x7fff001fef99 = t219;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t220;
    *(uint8_t*)0x7fff001fefb6 = t221;
    *(uint8_t*)0x7fff001fefb5 = t222;
    *(uint8_t*)0x7fff001fefb4 = t223;
    *(uint8_t*)0x7fff001fefb3 = t224;
    *(uint8_t*)0x7fff001fefb2 = t225;
    *(uint8_t*)0x7fff001fefb1 = t226;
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

    // 0x140497aed: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14155fea4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14155feb5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14238860d: push rbp
    *(uint8_t*)0x7fff001fee37 = t199;
    *(uint8_t*)0x7fff001fee36 = t200;
    *(uint8_t*)0x7fff001fee35 = t201;
    *(uint8_t*)0x7fff001fee34 = t202;
    *(uint8_t*)0x7fff001fee33 = t203;
    *(uint8_t*)0x7fff001fee32 = t204;
    *(uint8_t*)0x7fff001fee31 = t205;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14238861c: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0xf0;
    *(uint8_t*)0x7fff001fed56 = 0x82;
    *(uint8_t*)0x7fff001fed55 = 0x42;
    *(uint8_t*)0x7fff001fed54 = 0x5d;
    *(uint8_t*)0x7fff001fed53 = 0xa6;
    *(uint8_t*)0x7fff001fed52 = 0x14;
    *(uint8_t*)0x7fff001fed51 = 0x9d;
    *(uint64_t*)0x7fff001fed50 = v2792;

    // 0x142388628: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t227;
    *(uint8_t*)0x7fff001fecee = t228;
    *(uint8_t*)0x7fff001feced = t229;
    *(uint8_t*)0x7fff001fecec = t230;
    *(uint8_t*)0x7fff001feceb = t231;
    *(uint8_t*)0x7fff001fecea = t232;
    *(uint8_t*)0x7fff001fece9 = t233;
    *(uint64_t*)0x7fff001fece8 = v2805;

    // 0x142388634: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v2818;

    // 0x14238863d: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v2831;

    // 0x142388649: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t234;
    *(uint8_t*)0x7fff001fedce = t235;
    *(uint8_t*)0x7fff001fedcd = t236;
    *(uint8_t*)0x7fff001fedcc = t237;
    *(uint8_t*)0x7fff001fedcb = t238;
    *(uint8_t*)0x7fff001fedca = t239;
    *(uint8_t*)0x7fff001fedc9 = t240;
    *(uint64_t*)0x7fff001fedc8 = v2844;

    // 0x142388655: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2857;

    // 0x14238866d: cmp r13, rax
    *(bytes<0>*)<sym> = 0xbe93bb5505a1252d;

    // 0x142388673: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v2889;

    // 0x142388686: cmp r13, rax
    *(bytes<0>*)<sym> = 0xbe93bb5505a1252e;

    // 0x14238868f: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2919;

    // 0x1423886bf: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = t241;
    *(uint8_t*)0x7fff001fecb6 = t242;
    *(uint8_t*)0x7fff001fecb5 = t243;
    *(uint8_t*)0x7fff001fecb4 = t244;
    *(uint8_t*)0x7fff001fecb3 = t245;
    *(uint8_t*)0x7fff001fecb2 = t246;
    *(uint8_t*)0x7fff001fecb1 = t247;
    *(uint64_t*)0x7fff001fecb0 = v2971;

    // 0x1423886d2: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t248;
    *(uint8_t*)0x7fff001fedb6 = t249;
    *(uint8_t*)0x7fff001fedb5 = t250;
    *(uint8_t*)0x7fff001fedb4 = t251;
    *(uint8_t*)0x7fff001fedb3 = t252;
    *(uint8_t*)0x7fff001fedb2 = t253;
    *(uint8_t*)0x7fff001fedb1 = t254;
    *(uint64_t*)0x7fff001fedb0 = v2988;

    // 0x1423886e6: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t255;
    *(uint8_t*)0x7fff001fed6e = t256;
    *(uint8_t*)0x7fff001fed6d = t257;
    *(uint8_t*)0x7fff001fed6c = t258;
    *(uint8_t*)0x7fff001fed6b = t259;
    *(uint8_t*)0x7fff001fed6a = t260;
    *(uint8_t*)0x7fff001fed69 = t261;
    *(uint64_t*)0x7fff001fed68 = v3003;

    // 0x1423886f5: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3016;

    // 0x142388704: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t262;
    *(uint8_t*)0x7fff001fed76 = t263;
    *(uint8_t*)0x7fff001fed75 = t264;
    *(uint8_t*)0x7fff001fed74 = t265;
    *(uint8_t*)0x7fff001fed73 = t266;
    *(uint8_t*)0x7fff001fed72 = t267;
    *(uint8_t*)0x7fff001fed71 = t268;
    *(uint64_t*)0x7fff001fed70 = v3029;

    // 0x142388713: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3042;

    // 0x142388722: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3055;

    // 0x142388731: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t269;
    *(uint8_t*)0x7fff001fed66 = t270;
    *(uint8_t*)0x7fff001fed65 = t271;
    *(uint8_t*)0x7fff001fed64 = t272;
    *(uint8_t*)0x7fff001fed63 = t273;
    *(uint8_t*)0x7fff001fed62 = t274;
    *(uint8_t*)0x7fff001fed61 = t275;
    *(uint64_t*)0x7fff001fed60 = v3068;

    // 0x14238873c: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v3081;

    // 0x142388765: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v3001;

    // 0x1423887ed: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423887f4: mov byte ptr [rbp - 2], dil
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x142388805: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v3150;

    // 0x14238882b: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3207;

    // 0x14238883b: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142388841: mov qword ptr [rbp - 0x150], rbx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3392;

    // 0x142388888: cmp r15, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14238888e: mov dword ptr [rbp - 0x8c], eax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint32_t*)0x7fff001feda4 = 0x1;

    // 0x14238890f: cmp r13, r8
    *(bytes<0>*)<sym> = 0xe5aba9a25b9a55f9;

    // 0x142388915: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3634;

    // 0x142388925: cmp r13, r8
    *(bytes<0>*)<sym> = 0xe5aba9a25b9a55fa;

    // 0x142388933: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3666;

    // 0x142388944: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v3683;

    // 0x142388993: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3681;

    // 0x1423889ad: mov qword ptr [rbp - 0x58], r14
    *(uint64_t*)0x7fff001fedd8 = v3588;

    // 0x1423889c5: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v3851;

    // 0x1423889c9: imul ecx, dword ptr [rbp - 0xc0], 0x16840d3f
    *(bytes<0>*)<sym> = t276;

    // 0x1423889e3: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t277;
    *(uint8_t*)0x7fff001fedfe = t278;
    *(uint8_t*)0x7fff001fedfd = t279;
    *(uint8_t*)0x7fff001fedfc = t280;
    *(uint8_t*)0x7fff001fedfb = t281;
    *(uint8_t*)0x7fff001fedfa = t282;
    *(uint8_t*)0x7fff001fedf9 = t283;
    *(uint64_t*)0x7fff001fedf8 = v3871;

    // 0x142388a17: mov qword ptr [rbp - 0x158], r12
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x7f;
    *(uint8_t*)0x7fff001fecdc = 0xff;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x1f;
    *(uint8_t*)0x7fff001fecd9 = 0xee;
    *(uint64_t*)0x7fff001fecd8 = v2673;

    // 0x142388a28: xor r11d, ebx
    *(bytes<0>*)<sym> = t284;

    // 0x142388a2b: imul r9d, r11d
    *(bytes<0>*)<sym> = t285;

    // 0x142388a2f: xor r15d, r12d
    *(bytes<0>*)<sym> = t286;

    // 0x142388a32: imul r14d, r15d
    *(bytes<0>*)<sym> = t287;

    // 0x142388a36: xor r14d, r9d
    *(bytes<0>*)<sym> = t288;

    // 0x142388a4f: movzx esi, r14b
    *(bytes<0>*)<sym> = t289;
    *(bytes<0>*)<sym> = t290;

    // 0x142388a56: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = t291;
    *(uint8_t*)0x7fff001fecd6 = t292;
    *(uint8_t*)0x7fff001fecd5 = t293;
    *(uint8_t*)0x7fff001fecd4 = t294;
    *(uint8_t*)0x7fff001fecd3 = t295;
    *(uint8_t*)0x7fff001fecd2 = t296;
    *(uint8_t*)0x7fff001fecd1 = t297;
    *(uint64_t*)0x7fff001fecd0 = v4039;

    // 0x142388a67: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v2870;

    // 0x142388ac8: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0xf6;
    *(uint8_t*)0x7fff001fed0e = 0x9d;
    *(uint8_t*)0x7fff001fed0d = 0x9a;
    *(uint8_t*)0x7fff001fed0c = 0x5a;
    *(uint8_t*)0x7fff001fed0b = 0x82;
    *(uint8_t*)0x7fff001fed0a = 0x34;
    *(uint8_t*)0x7fff001fed09 = 0xd9;
    *(uint64_t*)0x7fff001fed08 = v4184;

    // 0x142388b82: mov qword ptr [rbp - 0x168], r14
    *(uint8_t*)0x7fff001feccf = t298;
    *(uint8_t*)0x7fff001fecce = t299;
    *(uint8_t*)0x7fff001feccd = t300;
    *(uint8_t*)0x7fff001feccc = t301;
    *(uint8_t*)0x7fff001feccb = t302;
    *(uint8_t*)0x7fff001fecca = t303;
    *(uint8_t*)0x7fff001fecc9 = t304;
    *(uint64_t*)0x7fff001fecc8 = v4400;

    // 0x142388b89: add qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = t298;
    *(uint8_t*)0x7fff001fed7e = t299;
    *(uint8_t*)0x7fff001fed7d = t300;
    *(uint8_t*)0x7fff001fed7c = t301;
    *(uint8_t*)0x7fff001fed7b = t302;
    *(uint8_t*)0x7fff001fed7a = t303;
    *(uint8_t*)0x7fff001fed79 = t304;
    *(uint64_t*)0x7fff001fed78 = v4400;

    // 0x142388ba7: cmp r11, rbx
    *(bytes<0>*)<sym> = v4245;

    // 0x142388bae: cmp rdx, rbx
    *(bytes<0>*)<sym> = v4287;

    // 0x142388bcb: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142388bd3: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142388c03: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0xbb;
    *(uint8_t*)0x7fff001fecfe = 0x7b;
    *(uint8_t*)0x7fff001fecfd = 0xa0;
    *(uint8_t*)0x7fff001fecfc = 0xad;
    *(uint8_t*)0x7fff001fecfb = 0xc3;
    *(uint8_t*)0x7fff001fecfa = 0x7b;
    *(uint8_t*)0x7fff001fecf9 = 0xaa;
    *(uint64_t*)0x7fff001fecf8 = v4574;

    // 0x142388cf2: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0xbb;
    *(uint8_t*)0x7fff001fed26 = 0x7b;
    *(uint8_t*)0x7fff001fed25 = 0xa0;
    *(uint8_t*)0x7fff001fed24 = 0xad;
    *(uint8_t*)0x7fff001fed23 = 0xc3;
    *(uint8_t*)0x7fff001fed22 = 0x7b;
    *(uint8_t*)0x7fff001fed21 = 0xaa;
    *(uint64_t*)0x7fff001fed20 = v4873;

    // 0x142388cfc: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x29;
    *(uint8_t*)0x7fff001fecf6 = 0x1;
    *(uint8_t*)0x7fff001fecf5 = 0xbe;
    *(uint8_t*)0x7fff001fecf4 = 0xd2;
    *(uint8_t*)0x7fff001fecf3 = 0xd7;
    *(uint8_t*)0x7fff001fecf2 = 0xda;
    *(uint8_t*)0x7fff001fecf1 = 0x76;
    *(uint64_t*)0x7fff001fecf0 = v4892;

    // 0x142388d53: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x57e275642a00b447;

    // 0x142388d87: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5057;

    // 0x142388dce: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5147;

    // 0x142388dfb: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5202;

    // 0x142388e43: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v5289;

    // 0x142388e90: cmp r14, rcx
    *(bytes<0>*)<sym> = t305;

    // 0x142388e96: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5402;

    // 0x142388ecb: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5459;

    // 0x142388edc: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = t306;
    *(uint8_t*)0x7fff001fed06 = t307;
    *(uint8_t*)0x7fff001fed05 = t308;
    *(uint8_t*)0x7fff001fed04 = t309;
    *(uint8_t*)0x7fff001fed03 = t310;
    *(uint8_t*)0x7fff001fed02 = t311;
    *(uint8_t*)0x7fff001fed01 = t312;
    *(uint64_t*)0x7fff001fed00 = v5488;

    // 0x142388f64: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xf4762ae7a3699017;

    // 0x142388f6b: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5664;

    // 0x142388fab: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x87ca1c27d763c83f;

    // 0x142388fb2: mov byte ptr [rbp - 1], r9b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x142388ff9: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x5d679be523c4a28f;

    // 0x142389003: mov dword ptr [rbp - 0x88], esi
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001feda8 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x142389038: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x75;
    *(uint8_t*)0x7fff001fed16 = 0x63;
    *(uint8_t*)0x7fff001fed15 = 0xbf;
    *(uint8_t*)0x7fff001fed14 = 0x28;
    *(uint8_t*)0x7fff001fed13 = 0xc6;
    *(uint8_t*)0x7fff001fed12 = 0xbe;
    *(uint8_t*)0x7fff001fed11 = 0x96;
    *(uint64_t*)0x7fff001fed10 = v5904;

    // 0x142389086: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x95;
    *(uint8_t*)0x7fff001fed1e = 0x5c;
    *(uint8_t*)0x7fff001fed1d = 0x1f;
    *(uint8_t*)0x7fff001fed1c = 0xa2;
    *(uint8_t*)0x7fff001fed1b = 0xcc;
    *(uint8_t*)0x7fff001fed1a = 0x6c;
    *(uint8_t*)0x7fff001fed19 = 0x64;
    *(uint64_t*)0x7fff001fed18 = v6001;

    // 0x142389093: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6021;

    // 0x1423890a5: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5922;

    // 0x1423890c0: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6077;

    // 0x142389142: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6236;

    // 0x142389159: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xfab5925c2553d4ee;

    // 0x1423891a0: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xa049061d1b8d9bc;

    // 0x1423891a7: mov dword ptr [rbp - 0x84], esi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint32_t*)0x7fff001fedac = 0x0;

    // 0x1423891e9: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x679e19c6fa0cb2b3;

    // 0x142389239: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = 0x4d;
    *(uint8_t*)0x7fff001fed2e = 0x46;
    *(uint8_t*)0x7fff001fed2d = 0x3b;
    *(uint8_t*)0x7fff001fed2c = 0x64;
    *(uint8_t*)0x7fff001fed2b = 0x15;
    *(uint8_t*)0x7fff001fed2a = 0x19;
    *(uint8_t*)0x7fff001fed29 = 0x44;
    *(uint64_t*)0x7fff001fed28 = v6527;

    // 0x14238927e: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6476;

    // 0x142389285: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0xd6;
    *(uint8_t*)0x7fff001fedf6 = 0xda;
    *(uint8_t*)0x7fff001fedf5 = 0x16;
    *(uint8_t*)0x7fff001fedf4 = 0x4d;
    *(uint8_t*)0x7fff001fedf3 = 0x78;
    *(uint8_t*)0x7fff001fedf2 = 0x2a;
    *(uint8_t*)0x7fff001fedf1 = 0xc2;
    *(uint64_t*)0x7fff001fedf0 = v6638;

    // 0x1423893f8: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t313;
    *(uint8_t*)0x7fff001fee26 = t314;
    *(uint8_t*)0x7fff001fee25 = t315;
    *(uint8_t*)0x7fff001fee24 = t316;
    *(uint8_t*)0x7fff001fee23 = t317;
    *(uint8_t*)0x7fff001fee22 = t318;
    *(uint8_t*)0x7fff001fee21 = t319;
    *(uint64_t*)0x7fff001fee20 = v7138;

    // 0x14238944c: mov qword ptr [rdx + rsi], r9
    *(uint8_t*)0x7fff001ff00f = 0xbb;
    *(uint8_t*)0x7fff001ff00e = 0x7b;
    *(uint8_t*)0x7fff001ff00d = 0xa0;
    *(uint8_t*)0x7fff001ff00c = 0xad;
    *(uint8_t*)0x7fff001ff00b = 0xc3;
    *(uint8_t*)0x7fff001ff00a = 0x7b;
    *(uint8_t*)0x7fff001ff009 = 0xaa;
    *(uint64_t*)0x7fff001ff008 = v7201;

    // 0x142389466: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7226;

    // 0x142389470: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7250;

    // 0x142389494: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7297;

    // 0x1423894b0: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7348;

    // 0x1423894e5: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7438;

    // 0x1423894fc: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t320;
    *(uint8_t*)0x7fff001fedbe = t321;
    *(uint8_t*)0x7fff001fedbd = t322;
    *(uint8_t*)0x7fff001fedbc = t323;
    *(uint8_t*)0x7fff001fedbb = t324;
    *(uint8_t*)0x7fff001fedba = t325;
    *(uint8_t*)0x7fff001fedb9 = t326;
    *(uint64_t*)0x7fff001fedb8 = v7482;

    // 0x14238951c: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t327;
    *(uint8_t*)0x7fff001fedee = t328;
    *(uint8_t*)0x7fff001feded = t329;
    *(uint8_t*)0x7fff001fedec = t330;
    *(uint8_t*)0x7fff001fedeb = t331;
    *(uint8_t*)0x7fff001fedea = t332;
    *(uint8_t*)0x7fff001fede9 = t333;
    *(uint64_t*)0x7fff001fede8 = v7515;

    // 0x142389534: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t334;
    *(uint8_t*)0x7fff001fede6 = t335;
    *(uint8_t*)0x7fff001fede5 = t336;
    *(uint8_t*)0x7fff001fede4 = t337;
    *(uint8_t*)0x7fff001fede3 = t338;
    *(uint8_t*)0x7fff001fede2 = t339;
    *(uint8_t*)0x7fff001fede1 = t340;
    *(uint64_t*)0x7fff001fede0 = v7538;

    // 0x142389549: or eax, r14d
    *(bytes<0>*)<sym> = t341;

    // 0x14238954c: lea r8d, [r12 + r14]
    *(bytes<0>*)<sym> = t341;

    // 0x142389563: mov ecx, r14d
    *(bytes<0>*)<sym> = t341;

    // 0x142389566: and ecx, edi
    *(bytes<0>*)<sym> = t342;

    // 0x142389568: and ebx, edi
    *(bytes<0>*)<sym> = t343;

    // 0x14238957b: mov r11d, eax
    *(bytes<0>*)<sym> = t344;

    // 0x14238957e: and r11d, edi
    *(bytes<0>*)<sym> = t345;

    // 0x142389581: lea r10d, [rdx + rax]
    *(bytes<0>*)<sym> = t344;

    // 0x142389585: or eax, edx
    *(bytes<0>*)<sym> = t344;

    // 0x142389589: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142389591: cmp r8d, ebx
    *(bytes<0>*)<sym> = t346;

    // 0x14238959d: and ebx, edi
    *(bytes<0>*)<sym> = t347;

    // 0x1423895a2: sub r10d, ecx
    *(bytes<0>*)<sym> = t348;

    // 0x1423895a5: and edi, r10d
    *(bytes<0>*)<sym> = t349;

    // 0x1423895bd: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423895c6: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423895d5: cmp edi, ebx
    *(bytes<0>*)<sym> = t350;

    // 0x1423895e2: mov qword ptr [r11], rdx
    *(uint8_t*)0x7fff001fee47 = 0xd6;
    *(uint8_t*)0x7fff001fee46 = 0xda;
    *(uint8_t*)0x7fff001fee45 = 0x16;
    *(uint8_t*)0x7fff001fee44 = 0x4d;
    *(uint8_t*)0x7fff001fee43 = 0x78;
    *(uint8_t*)0x7fff001fee42 = 0x2a;
    *(uint8_t*)0x7fff001fee41 = 0xc2;
    *(uint64_t*)0x7fff001fee40 = v7823;

    // 0x1423895e5: mov qword ptr [r11 + 8], r15
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v6986;

    // 0x1423895ed: mov qword ptr [r11 + 0x18], rdx
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v7847;

    // 0x1423895f5: mov qword ptr [r11 + 0x10], rdx
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v7860;

    // 0x1423895f9: mov qword ptr [r11 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t351;
    *(uint8_t*)0x7fff001fee76 = t352;
    *(uint8_t*)0x7fff001fee75 = t353;
    *(uint8_t*)0x7fff001fee74 = t354;
    *(uint8_t*)0x7fff001fee73 = t355;
    *(uint8_t*)0x7fff001fee72 = t356;
    *(uint8_t*)0x7fff001fee71 = t357;
    *(uint64_t*)0x7fff001fee70 = v7326;

    // 0x142389601: mov qword ptr [r11 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v7884;

    // 0x14238960b: add eax, ecx
    *(bytes<0>*)<sym> = t358;

    // 0x14238960d: neg eax
    *(bytes<0>*)<sym> = t359;

    // 0x14238960f: test eax, 0x7fffffff
    *(bytes<0>*)<sym> = t360;

    // 0x14238964c: movzx eax, r12b
    *(bytes<0>*)<sym> = t361;
    *(bytes<0>*)<sym> = t362;

    // 0x14238968c: mov qword ptr [r11 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t363;
    *(uint8_t*)0x7fff001fef2e = t364;
    *(uint8_t*)0x7fff001fef2d = t365;
    *(uint8_t*)0x7fff001fef2c = t366;
    *(uint8_t*)0x7fff001fef2b = t367;
    *(uint8_t*)0x7fff001fef2a = t368;
    *(uint8_t*)0x7fff001fef29 = t369;
    *(uint64_t*)0x7fff001fef28 = v8070;

    // 0x142389738: mov qword ptr [r11 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0xbb;
    *(uint8_t*)0x7fff001fef36 = 0x7b;
    *(uint8_t*)0x7fff001fef35 = 0xa0;
    *(uint8_t*)0x7fff001fef34 = 0xad;
    *(uint8_t*)0x7fff001fef33 = 0xc3;
    *(uint8_t*)0x7fff001fef32 = 0x7b;
    *(uint8_t*)0x7fff001fef31 = 0xaa;
    *(uint64_t*)0x7fff001fef30 = v8285;

    // 0x1423897d7: mov qword ptr [r11 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t370;
    *(uint8_t*)0x7fff001fef66 = t371;
    *(uint8_t*)0x7fff001fef65 = t372;
    *(uint8_t*)0x7fff001fef64 = t373;
    *(uint8_t*)0x7fff001fef63 = t374;
    *(uint8_t*)0x7fff001fef62 = t375;
    *(uint8_t*)0x7fff001fef61 = t376;
    *(uint64_t*)0x7fff001fef60 = v8383;

    // 0x1423897fd: mov qword ptr [r11 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v8470;

    // 0x142389804: mov qword ptr [r11 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v8457;

    // 0x142389854: mov qword ptr [r11 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t377;
    *(uint8_t*)0x7fff001fefb6 = t378;
    *(uint8_t*)0x7fff001fefb5 = t379;
    *(uint8_t*)0x7fff001fefb4 = t380;
    *(uint8_t*)0x7fff001fefb3 = t381;
    *(uint8_t*)0x7fff001fefb2 = t382;
    *(uint8_t*)0x7fff001fefb1 = t383;
    *(uint64_t*)0x7fff001fefb0 = v8572;

    // 0x142389925: mov qword ptr [r11 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xd8;
    *(uint8_t*)0x7fff001fefde = 0xd0;
    *(uint8_t*)0x7fff001fefdd = 0xd3;
    *(uint8_t*)0x7fff001fefdc = 0x10;
    *(uint8_t*)0x7fff001fefdb = 0xf5;
    *(uint8_t*)0x7fff001fefda = 0x84;
    *(uint8_t*)0x7fff001fefd9 = 0xcf;
    *(uint64_t*)0x7fff001fefd8 = v8811;

    // 0x1403aa6ed: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xa6;
    *(uint64_t*)0x7fff001fee38 = 0x1403aa6f2;

    // 0x1403aa6fa: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xa6;
    *(uint64_t*)0x7fff001feff8 = 0x1403aa6fe;

    // 0xbb7ba0adc37bbf72: add byte ptr [rax], al
    *(uint8_t*)0xbb7ba0adc37baa20 = 0x40;
```
