# Devirtualized pseudocode — chain driver_1404934ce

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404934ce` |
| seed | `0x9d8060604c4ad9fa` |
| insns_emulated | `3850` |
| expected_insns | `970` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x3f2f58633fec5a49` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 927 |
| raw mem_writes | 6662 |
| stmts after lifting | 2037 |
| constant-only writes before fold | 1224 |
| constant-only writes after fold  | 1224 |
| byte-stores coalesced | 99 |
| stmts killed by DCE | 680 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.87 |

## Final register state (meta.final_regs)

```
   rax = 0x3f2f58633fec4445
   rcx = 0x2
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x3f2f58633fec5a4b
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x1)
    t2 = (v3021 + v2973)
    t3 = zext<?>(v3075)
    t4 = concat(extract<63:8>(v3076), 0x1)
    t5 = (v4519 ^ v4517)
    t6 = (v4521 * v4517)
    t7 = (v4532 >> 0x3c)
    t8 = (v4541 >> 0x20)
    t9 = (v4543 >> (zext<64>(extract<7:0>(v4534)) & 0x3f))
   t10 = (v4550 ^ v4528)
   t11 = (v4566 ^ v4564)
   t12 = (v4568 * v4564)
   t13 = (v4579 >> 0x3c)
   t14 = (v4588 >> 0x20)
   t15 = (v4590 >> (zext<64>(extract<7:0>(v4581)) & 0x3f))
   t16 = (v4557 * v4517)
   t17 = (v4597 ^ v4575)
   t18 = (v4608 * v4564)
   t19 = (v4615 ^ v4604)
   t20 = (v4628 ^ v4626)
   t21 = (v4630 * v4626)
   t22 = (v4641 >> 0x3c)
   t23 = (v4650 >> 0x20)
   t24 = (v4652 >> (zext<64>(extract<7:0>(v4643)) & 0x3f))
   t25 = (v4666 + v4619)
   t26 = (v4659 ^ v4637)
   t27 = (v4676 * v4626)
   t28 = (v4683 ^ v4604)
   t29 = (v4694 ^ v4687)
   t30 = (v4705 ^ v4703)
   t31 = (v4707 * v4703)
   t32 = (v4718 >> 0x3c)
   t33 = (v4727 >> 0x20)
   t34 = (v4729 >> (zext<64>(extract<7:0>(v4720)) & 0x3f))
   t35 = (v4736 ^ v4714)
   t36 = (v4743 * v4703)
   t37 = (v4750 ^ v4604)
   t38 = (v4761 ^ v4754)
   t39 = (v4763 | v4696)
   t40 = concat(0x0, ((v4782 == 1) ? 0x1 : 0x0))
   t41 = (v4788 ^ v4786)
   t42 = (v4790 * v4786)
   t43 = (v4801 >> 0x3c)
   t44 = (v4810 >> 0x20)
   t45 = (v4812 >> (zext<64>(extract<7:0>(v4803)) & 0x3f))
   t46 = (v4819 ^ v4797)
   t47 = (v4843 * v4786)
   t48 = (v4850 ^ v4604)
   t49 = concat(0x0, ((v4876 == 1) ? 0x1 : 0x0))
   t50 = (v4911 ^ v4909)
   t51 = (v4913 * v4909)
   t52 = (v4924 >> 0x3c)
   t53 = (v4933 >> 0x20)
   t54 = (v4935 >> (zext<64>(extract<7:0>(v4926)) & 0x3f))
   t55 = zext<?>(v4962)
   t56 = (v4942 ^ v4920)
   t57 = (v4981 * v4909)
   t58 = (v4994 ^ v4992)
   t59 = (v4996 * v4992)
   t60 = (v5007 >> 0x3c)
   t61 = (v5016 >> 0x20)
   t62 = (v5018 >> (zext<64>(extract<7:0>(v5009)) & 0x3f))
   t63 = (v5025 ^ v5003)
   t64 = (v5032 * v4992)
   t65 = (v5039 ^ v4988)
   t66 = (v5052 ^ v5050)
   t67 = (v5054 * v5050)
   t68 = (v5065 >> 0x3c)
   t69 = (v5074 >> 0x20)
   t70 = (v5076 >> (zext<64>(extract<7:0>(v5067)) & 0x3f))
   t71 = (v5090 ^ v5043)
   t72 = (v5083 ^ v5061)
   t73 = (v5099 * v5050)
   t74 = (v5106 ^ v4988)
   t75 = (v5117 ^ v5110)
   t76 = (v4668 * v4963)
   t77 = (v5165 - v5126)
   t78 = (v5119 | v5092)
   t79 = concat(extract<63:8>(v5179), ((v5184 == 1) ? 0x1 : 0x0))
   t80 = (v5190 ^ v5188)
   t81 = (v5192 * v5188)
   t82 = (v5203 >> 0x3c)
   t83 = (v5212 >> 0x20)
   t84 = (v5214 >> (zext<64>(extract<7:0>(v5205)) & 0x3f))
   t85 = (v5221 ^ v5199)
   t86 = (v5228 * v5188)
   t87 = (v5235 ^ v4988)
   t88 = concat(0x0, ((v5270 == 1) ? 0x1 : 0x0))
   t89 = (v4229 ^ v5278)
   t90 = (v5280 * v5278)
   t91 = (v5291 >> 0x3c)
   t92 = (v5300 >> 0x20)
   t93 = (v5302 >> (zext<64>(extract<7:0>(v5293)) & 0x3f))
   t94 = (v5309 ^ v5287)
   t95 = (v5334 * v5278)
   t96 = (v5341 ^ v4988)
   t97 = (v5371 - v5363)
   t98 = (v5381 + v5373)
   t99 = (v5614 - v5395)
  t100 = (v5807 - v5395)
  t101 = (v5841 + v5822)
  t102 = (v6063 - v6055)
  t103 = (v6236 - v5853)
  t104 = (v6298 + v5853)
  t105 = (v6379 - v5395)
  t106 = (v6413 + v6405)
  t107 = (v6055 + v4203)
  t108 = (v6559 * v6561)
  t109 = (v6483 - v6563)
  t110 = (v6517 - v6563)
  t111 = (v6551 - v6563)
  t112 = (v6561 - v6595)
  t113 = (v6669 + v6595)
  t114 = (v6747 + v6745)
  t115 = (v6771 + v6473)
  t116 = (v6773 + 0xfffffffffff18820)
  t117 = (v6896 - v6889)
  t118 = (v6906 + v6889)
  t119 = -(v6906)
  t120 = (v7099 * v7101)
  t121 = (v7089 + v7103)
  t122 = (v7119 - v7107)
  t123 = (v7134 + v7126)
  t124 = (v7091 - v7148)
  t125 = (v7172 - v7107)
  t126 = (v7203 + v7195)
  t127 = (v7241 - v7107)
  t128 = (v7296 + v7288)
  t129 = (v6372 - v7367)
  t130 = (v7377 + v7369)
  t131 = (v7387 * v7101)
  t132 = (v7393 + v7389)
  t133 = (v7407 + v7415)
  t134 = (v7431 + v7423)
  t135 = (v7453 + v7445)
  t136 = (v7475 + v7467)
  t137 = (v7489 + v7415)
  t138 = (v7520 * v7522)
  t139 = (v7553 - v7555)
  t140 = (v7565 + v7555)
  t141 = (v7588 + v4203)
  t142 = (v7598 + v7590)
  t143 = (v7627 * v7101)
  t144 = (v7629 + v3148)
  t145 = (v7689 + v7681)
  t146 = (v7691 + v6781)
  t147 = extract<63:56>(v2048)
  t148 = extract<55:48>(v2048)
  t149 = extract<47:40>(v2048)
  t150 = extract<39:32>(v2048)
  t151 = extract<31:24>(v2048)
  t152 = extract<23:16>(v2048)
  t153 = extract<15:8>(v2048)
  t154 = extract<63:56>(v2050)
  t155 = extract<55:48>(v2050)
  t156 = extract<47:40>(v2050)
  t157 = extract<39:32>(v2050)
  t158 = extract<31:24>(v2050)
  t159 = extract<23:16>(v2050)
  t160 = extract<15:8>(v2050)
  t161 = extract<63:56>(v2054)
  t162 = extract<55:48>(v2054)
  t163 = extract<47:40>(v2054)
  t164 = extract<39:32>(v2054)
  t165 = extract<31:24>(v2054)
  t166 = extract<23:16>(v2054)
  t167 = extract<15:8>(v2054)
  t168 = extract<63:56>(v2058)
  t169 = extract<55:48>(v2058)
  t170 = extract<47:40>(v2058)
  t171 = extract<39:32>(v2058)
  t172 = extract<31:24>(v2058)
  t173 = extract<23:16>(v2058)
  t174 = extract<15:8>(v2058)
  t175 = extract<63:56>(v2056)
  t176 = extract<55:48>(v2056)
  t177 = extract<47:40>(v2056)
  t178 = extract<39:32>(v2056)
  t179 = extract<31:24>(v2056)
  t180 = extract<23:16>(v2056)
  t181 = extract<15:8>(v2056)
  t182 = extract<63:56>(v2051)
  t183 = extract<55:48>(v2051)
  t184 = extract<47:40>(v2051)
  t185 = extract<39:32>(v2051)
  t186 = extract<31:24>(v2051)
  t187 = extract<23:16>(v2051)
  t188 = extract<15:8>(v2051)
  t189 = extract<63:56>(v2053)
  t190 = extract<55:48>(v2053)
  t191 = extract<47:40>(v2053)
  t192 = extract<39:32>(v2053)
  t193 = extract<31:24>(v2053)
  t194 = extract<23:16>(v2053)
  t195 = extract<15:8>(v2053)
  t196 = extract<63:56>(v2055)
  t197 = extract<55:48>(v2055)
  t198 = extract<47:40>(v2055)
  t199 = extract<39:32>(v2055)
  t200 = extract<31:24>(v2055)
  t201 = extract<23:16>(v2055)
  t202 = extract<15:8>(v2055)
  t203 = extract<63:56>(v2057)
  t204 = extract<55:48>(v2057)
  t205 = extract<47:40>(v2057)
  t206 = extract<39:32>(v2057)
  t207 = extract<31:24>(v2057)
  t208 = extract<23:16>(v2057)
  t209 = extract<15:8>(v2057)
  t210 = extract<63:56>(v2403)
  t211 = extract<55:48>(v2403)
  t212 = extract<47:40>(v2403)
  t213 = extract<39:32>(v2403)
  t214 = extract<31:24>(v2403)
  t215 = extract<23:16>(v2403)
  t216 = extract<15:8>(v2403)
  t217 = extract<63:56>(v2059)
  t218 = extract<55:48>(v2059)
  t219 = extract<47:40>(v2059)
  t220 = extract<39:32>(v2059)
  t221 = extract<31:24>(v2059)
  t222 = extract<23:16>(v2059)
  t223 = extract<15:8>(v2059)
  t224 = extract<63:56>(v2049)
  t225 = extract<55:48>(v2049)
  t226 = extract<47:40>(v2049)
  t227 = extract<39:32>(v2049)
  t228 = extract<31:24>(v2049)
  t229 = extract<23:16>(v2049)
  t230 = extract<15:8>(v2049)
  t231 = extract<63:56>(v3023)
  t232 = extract<55:48>(v3023)
  t233 = extract<47:40>(v3023)
  t234 = extract<39:32>(v3023)
  t235 = extract<31:24>(v3023)
  t236 = extract<23:16>(v3023)
  t237 = extract<15:8>(v3023)
  t238 = extract<31:0>(v2849)
  t239 = extract<63:56>(v4216)
  t240 = extract<55:48>(v4216)
  t241 = extract<47:40>(v4216)
  t242 = extract<39:32>(v4216)
  t243 = extract<31:24>(v4216)
  t244 = extract<23:16>(v4216)
  t245 = extract<15:8>(v4216)
  t246 = extract<63:56>(v4231)
  t247 = extract<55:48>(v4231)
  t248 = extract<47:40>(v4231)
  t249 = extract<39:32>(v4231)
  t250 = extract<31:24>(v4231)
  t251 = extract<23:16>(v4231)
  t252 = extract<15:8>(v4231)
  t253 = extract<63:56>(v4244)
  t254 = extract<55:48>(v4244)
  t255 = extract<47:40>(v4244)
  t256 = extract<39:32>(v4244)
  t257 = extract<31:24>(v4244)
  t258 = extract<23:16>(v4244)
  t259 = extract<15:8>(v4244)
  t260 = extract<63:56>(v4257)
  t261 = extract<55:48>(v4257)
  t262 = extract<47:40>(v4257)
  t263 = extract<39:32>(v4257)
  t264 = extract<31:24>(v4257)
  t265 = extract<23:16>(v4257)
  t266 = extract<15:8>(v4257)
  t267 = extract<31:24>(v4229)
  t268 = extract<23:16>(v4229)
  t269 = extract<15:8>(v4229)
  t270 = extract<31:0>(v4229)
  t271 = (v4854 - v4861)
  t272 = (extract<31:0>(v4907) & extract<31:0>(v4784))
  t273 = extract<63:56>(v4963)
  t274 = extract<55:48>(v4963)
  t275 = extract<47:40>(v4963)
  t276 = extract<39:32>(v4963)
  t277 = extract<31:24>(v4962)
  t278 = extract<23:16>(v4962)
  t279 = extract<15:8>(v4962)
  t280 = (v5248 - v5255)
  t281 = extract<63:56>(v5345)
  t282 = extract<55:48>(v5345)
  t283 = extract<47:40>(v5345)
  t284 = extract<39:32>(v5345)
  t285 = extract<31:24>(v5345)
  t286 = extract<23:16>(v5345)
  t287 = extract<15:8>(v5345)
  t288 = extract<63:56>(v6304)
  t289 = extract<55:48>(v6304)
  t290 = extract<47:40>(v6304)
  t291 = extract<39:32>(v6304)
  t292 = extract<31:24>(v6304)
  t293 = extract<23:16>(v6304)
  t294 = extract<15:8>(v6304)
  t295 = extract<63:56>(v6781)
  t296 = extract<55:48>(v6781)
  t297 = extract<47:40>(v6781)
  t298 = extract<39:32>(v6781)
  t299 = extract<31:24>(v6781)
  t300 = extract<23:16>(v6781)
  t301 = extract<15:8>(v6781)
  t302 = extract<63:56>(v6763)
  t303 = extract<55:48>(v6763)
  t304 = extract<47:40>(v6763)
  t305 = extract<39:32>(v6763)
  t306 = extract<31:24>(v6763)
  t307 = extract<23:16>(v6763)
  t308 = extract<15:8>(v6763)
  t309 = extract<63:56>(v6824)
  t310 = extract<55:48>(v6824)
  t311 = extract<47:40>(v6824)
  t312 = extract<39:32>(v6824)
  t313 = extract<31:24>(v6824)
  t314 = extract<23:16>(v6824)
  t315 = extract<15:8>(v6824)
  t316 = extract<63:56>(v7066)
  t317 = extract<55:48>(v7066)
  t318 = extract<47:40>(v7066)
  t319 = extract<39:32>(v7066)
  t320 = extract<31:24>(v7066)
  t321 = extract<23:16>(v7066)
  t322 = extract<15:8>(v7066)
  t323 = extract<63:56>(v7348)
  t324 = extract<55:48>(v7348)
  t325 = extract<47:40>(v7348)
  t326 = extract<39:32>(v7348)
  t327 = extract<31:24>(v7348)
  t328 = extract<23:16>(v7348)
  t329 = extract<15:8>(v7348)
  t330 = extract<63:56>(v7532)
  t331 = extract<55:48>(v7532)
  t332 = extract<47:40>(v7532)
  t333 = extract<39:32>(v7532)
  t334 = extract<31:24>(v7532)
  t335 = extract<23:16>(v7532)
  t336 = extract<15:8>(v7532)
  t337 = extract<63:56>(v7569)
  t338 = extract<55:48>(v7569)
  t339 = extract<47:40>(v7569)
  t340 = extract<39:32>(v7569)
  t341 = extract<31:24>(v7569)
  t342 = extract<23:16>(v7569)
  t343 = extract<15:8>(v7569)
  t344 = extract<63:56>(v7608)
  t345 = extract<55:48>(v7608)
  t346 = extract<47:40>(v7608)
  t347 = extract<39:32>(v7608)
  t348 = extract<31:24>(v7608)
  t349 = extract<23:16>(v7608)
  t350 = extract<15:8>(v7608)
  t351 = extract<7:0>(v7765)
  t352 = (0x2 * extract<7:0>(v7765))
  t353 = (0x3 * extract<7:0>(v7765))
  t354 = (0x4 * extract<7:0>(v7765))
  t355 = (0x5 * extract<7:0>(v7765))
  t356 = (0x6 * extract<7:0>(v7765))
  t357 = (0x7 * extract<7:0>(v7765))
  t358 = (0x8 * extract<7:0>(v7765))
  t359 = (0x9 * extract<7:0>(v7765))
  t360 = (0xa * extract<7:0>(v7765))
  t361 = (0xb * extract<7:0>(v7765))
  t362 = (0xc * extract<7:0>(v7765))
  t363 = (0xd * extract<7:0>(v7765))
  t364 = (0xe * extract<7:0>(v7765))
  t365 = (0xf * extract<7:0>(v7765))
  t366 = (0x10 * extract<7:0>(v7765))
  t367 = (0x11 * extract<7:0>(v7765))
  t368 = (0x12 * extract<7:0>(v7765))
  t369 = (0x13 * extract<7:0>(v7765))
  t370 = (0x14 * extract<7:0>(v7765))
  t371 = (0x15 * extract<7:0>(v7765))
  t372 = (0x16 * extract<7:0>(v7765))
  t373 = (0x17 * extract<7:0>(v7765))
  t374 = (0x18 * extract<7:0>(v7765))
  t375 = (0x19 * extract<7:0>(v7765))
  t376 = (0x1a * extract<7:0>(v7765))
  t377 = (0x1b * extract<7:0>(v7765))
  t378 = (0x1c * extract<7:0>(v7765))
  t379 = (0x1d * extract<7:0>(v7765))
  t380 = (0x1e * extract<7:0>(v7765))
  t381 = (0x1f * extract<7:0>(v7765))
  t382 = (0x20 * extract<7:0>(v7765))
  t383 = (0x21 * extract<7:0>(v7765))
  t384 = (0x22 * extract<7:0>(v7765))
  t385 = (0x23 * extract<7:0>(v7765))
  t386 = (0x24 * extract<7:0>(v7765))
  t387 = (0x25 * extract<7:0>(v7765))
  t388 = (0x26 * extract<7:0>(v7765))
  t389 = (0x27 * extract<7:0>(v7765))
  t390 = (0x28 * extract<7:0>(v7765))
  t391 = (0x29 * extract<7:0>(v7765))
  t392 = (0x2a * extract<7:0>(v7765))
  t393 = (0x2b * extract<7:0>(v7765))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1414e58f3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14280d2d3: mov rbp, rsp
    rbp = v2770;

    // 0x14280d2dd: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x14280d2e5: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x14280d301: mov rcx, rdx
    rcx = v2805;

    // 0x14280d304: mov r11, rdx
    r11 = v2805;

    // 0x14280d30a: mov rdx, rcx
    rdx = v2811;

    // 0x14280d32a: setb bl
    rbx = t1;

    // 0x14280d357: mov r9, rdi
    r9 = v2891;

    // 0x14280d373: imul rdx, rsi
    rdx = v2831;

    // 0x14280d3b9: mov rdi, rdx
    rdi = v2994;

    // 0x14280d3c9: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x14280d3ce: add rcx, rsi
    rcx = t2;

    // 0x14280d3fd: mov ecx, ebx
    rcx = t3;

    // 0x14280d3ff: or cl, r10b
    rcx = t4;

    // 0x14280d405: imul rcx, rdx
    rcx = v3013;

    // 0x14280d431: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x14280d47a: mov rbx, r9
    rbx = v2893;

    // 0x14280d4b1: sub rcx, r13
    rcx = v3161;

    // 0x14280d4c7: add r13, r11
    r13 = v2809;

    // 0x14280d4ce: add r13, rdx
    r13 = v3305;

    // 0x14280d4d1: sub r9, rdx
    r9 = v3297;

    // 0x14280d4f6: sub rdi, rcx
    rdi = v3247;

    // 0x14280d506: sub r8, rcx
    r8 = v3264;

    // 0x14280d509: add rcx, r11
    rcx = v2809;

    // 0x14280d50c: mov r9, r11
    r9 = v2809;

    // 0x14280d513: add rcx, rdx
    rcx = v3394;

    // 0x14280d51a: sub r8, rdx
    r8 = v3386;

    // 0x14280d560: add r11, rcx
    r11 = v3458;

    // 0x14280d5aa: add r9, rdi
    r9 = v3402;

    // 0x14280d5ad: sub rax, rdi
    rax = v3557;

    // 0x14280d5e5: add r9, rdi
    r9 = v3596;

    // 0x14280d5ec: sub rsi, rdi
    rsi = v3648;

    // 0x14280d5fc: mov r9, rax
    r9 = v3700;

    // 0x14280d610: sub rdx, rax
    rdx = v3541;

    // 0x14280d620: add r11, rax
    r11 = v3549;

    // 0x14280d627: add r11, rcx
    r11 = v3742;

    // 0x14280d62a: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x14280d632: mov rsi, r8
    rsi = v3762;

    // 0x14280d643: mov rax, rsi
    rax = v3766;

    // 0x14280d649: mov rdi, rax
    rdi = v3777;

    // 0x14280d67e: mov rsi, rax
    rsi = v3835;

    // 0x14280d681: mov r8, rdx
    r8 = v3836;

    // 0x14280d68b: mov rax, qword ptr [rbp - 0x18]
    rax = v3335;

    // 0x14280d697: mov rax, qword ptr [rbp - 0x10]
    rax = v3437;

    // 0x14280d6ab: add rsi, rdi
    rsi = v3782;

    // 0x14280d6c5: mov r14, r12
    r14 = v2673;

    // 0x14280d6de: mov rdx, rsi
    rdx = v3912;

    // 0x14280d6eb: mov rcx, rsi
    rcx = v3912;

    // 0x14280d721: mov rax, rsi
    rax = v3912;

    // 0x14280d752: mov r8, qword ptr [r14]
    r8 = v2710;

    // 0x14280d759: mov r8, qword ptr [r14 + 0x30]
    r8 = v2050;

    // 0x14280d761: mov r10, qword ptr [r14 + 0x88]
    r10 = v2058;

    // 0x14280d768: mov r8, qword ptr [r14 + 0xe8]
    r8 = v2051;

    // 0x14280d776: mov r8, qword ptr [r14 + 0x158]
    r8 = v2059;

    // 0x14280d784: mov r8, qword ptr [r14 + 0x170]
    r8 = v2049;

    // 0x14280d79c: mov rbx, qword ptr [rbp - 0x60]
    rbx = v2932;

    // 0x14280d7e4: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3148;

    // 0x14280d7ee: mov rdi, rdx
    rdi = v4346;

    // 0x14280d80d: sub rdx, rax
    rdx = v4416;

    // 0x14280d82d: sub rdx, rax
    rdx = v4451;

    // 0x14280d830: add rax, rdi
    rax = v4382;

    // 0x14280d838: add rax, rsi
    rax = v4467;

    // 0x14280d83b: sub rdx, rsi
    rdx = v4459;

    // 0x14280d850: add rsi, rax
    rsi = v4479;

    // 0x14280d85d: mov rdx, r10
    rdx = v4229;

    // 0x14280d860: xor rdx, rax
    rdx = t5;

    // 0x14280d863: imul rdx, rax
    rdx = t6;

    // 0x14280d867: mov rcx, rdx
    rcx = v4528;

    // 0x14280d86a: shr rcx, 0x3c
    rcx = t7;

    // 0x14280d86e: mov r9, rdx
    r9 = v4528;

    // 0x14280d871: shr r9, 0x20
    r9 = t8;

    // 0x14280d875: shr r9, cl
    r9 = t9;

    // 0x14280d878: xor r9, rdx
    r9 = t10;

    // 0x14280d885: mov r8, r10
    r8 = v4229;

    // 0x14280d888: xor r8, rdi
    r8 = t11;

    // 0x14280d88b: imul r8, rdi
    r8 = t12;

    // 0x14280d88f: mov rcx, r8
    rcx = v4575;

    // 0x14280d892: shr rcx, 0x3c
    rcx = t13;

    // 0x14280d896: mov rdx, r8
    rdx = v4575;

    // 0x14280d899: shr rdx, 0x20
    rdx = t14;

    // 0x14280d89d: shr rdx, cl
    rdx = t15;

    // 0x14280d8a0: imul r9, rax
    r9 = t16;

    // 0x14280d8a4: xor rdx, r8
    rdx = t17;

    // 0x14280d8a7: imul rdx, rdi
    rdx = t18;

    // 0x14280d8ab: xor rdx, r9
    rdx = t19;

    // 0x14280d8b8: mov r8, r10
    r8 = v4229;

    // 0x14280d8bb: xor r8, rdi
    r8 = t20;

    // 0x14280d8be: imul r8, rdi
    r8 = t21;

    // 0x14280d8c2: mov rcx, r8
    rcx = v4637;

    // 0x14280d8c5: shr rcx, 0x3c
    rcx = t22;

    // 0x14280d8c9: mov rbx, r8
    rbx = v4637;

    // 0x14280d8cc: shr rbx, 0x20
    rbx = t23;

    // 0x14280d8d0: shr rbx, cl
    rbx = t24;

    // 0x14280d8dd: add rax, rdx
    rax = t25;

    // 0x14280d8e0: xor rbx, r8
    rbx = t26;

    // 0x14280d8e3: imul rbx, rdi
    rbx = t27;

    // 0x14280d8e7: xor rbx, r9
    rbx = t28;

    // 0x14280d8f4: xor rdx, rbx
    rdx = t29;

    // 0x14280d901: mov r8, r10
    r8 = v4229;

    // 0x14280d904: xor r8, rdi
    r8 = t30;

    // 0x14280d907: imul r8, rdi
    r8 = t31;

    // 0x14280d90b: mov rcx, r8
    rcx = v4714;

    // 0x14280d90e: shr rcx, 0x3c
    rcx = t32;

    // 0x14280d912: mov rbx, r8
    rbx = v4714;

    // 0x14280d915: shr rbx, 0x20
    rbx = t33;

    // 0x14280d919: shr rbx, cl
    rbx = t34;

    // 0x14280d91c: xor rbx, r8
    rbx = t35;

    // 0x14280d91f: imul rbx, rdi
    rbx = t36;

    // 0x14280d923: xor rbx, r9
    rbx = t37;

    // 0x14280d930: xor rcx, rbx
    rcx = t38;

    // 0x14280d936: or rcx, rdx
    rcx = t39;

    // 0x14280d939: sete r12b
    r12 = t40;

    // 0x14280d947: mov rdi, r10
    rdi = v4229;

    // 0x14280d94a: xor rdi, rdx
    rdi = t41;

    // 0x14280d94d: imul rdi, rdx
    rdi = t42;

    // 0x14280d951: mov rcx, rdi
    rcx = v4797;

    // 0x14280d954: shr rcx, 0x3c
    rcx = t43;

    // 0x14280d958: mov r8, rdi
    r8 = v4797;

    // 0x14280d95b: shr r8, 0x20
    r8 = t44;

    // 0x14280d95f: shr r8, cl
    r8 = t45;

    // 0x14280d96c: mov rbx, qword ptr [rbp - 0x30]
    rbx = v3099;

    // 0x14280d970: mov r14, qword ptr [rbp - 0x58]
    r14 = v3129;

    // 0x14280d978: xor r8, rdi
    r8 = t46;

    // 0x14280d97b: imul r8, rdx
    r8 = t47;

    // 0x14280d97f: xor r8, r9
    r8 = t48;

    // 0x14280d991: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3865;

    // 0x14280d995: mov r13, qword ptr [rcx + r13]
    r13 = v4830;

    // 0x14280d999: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3408;

    // 0x14280d99d: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3882;

    // 0x14280d9a1: mov r14, qword ptr [rdi + rcx]
    r14 = v4830;

    // 0x14280d9a5: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3671;

    // 0x14280d9a9: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3897;

    // 0x14280d9ad: mov rcx, qword ptr [rdi + rcx]
    rcx = v4830;

    // 0x14280d9b5: sete dl
    rdx = t49;

    // 0x14280d9b8: mov r9, rdx
    r9 = v4905;

    // 0x14280d9c5: mov rdi, r10
    rdi = v4229;

    // 0x14280d9c8: xor rdi, rdx
    rdi = t50;

    // 0x14280d9cb: imul rdi, rdx
    rdi = t51;

    // 0x14280d9cf: mov rcx, rdi
    rcx = v4920;

    // 0x14280d9d2: shr rcx, 0x3c
    rcx = t52;

    // 0x14280d9d6: mov r8, rdi
    r8 = v4920;

    // 0x14280d9d9: shr r8, 0x20
    r8 = t53;

    // 0x14280d9dd: shr r8, cl
    r8 = t54;

    // 0x14280d9ee: and r9d, r12d
    r9 = t55;

    // 0x14280d9f5: xor r8, rdi
    r8 = t56;

    // 0x14280d9f8: imul r8, rdx
    r8 = t57;

    // 0x14280da06: mov rdi, r10
    rdi = v4229;

    // 0x14280da09: xor rdi, rsi
    rdi = t58;

    // 0x14280da0c: imul rdi, rsi
    rdi = t59;

    // 0x14280da10: mov rcx, rdi
    rcx = v5003;

    // 0x14280da13: shr rcx, 0x3c
    rcx = t60;

    // 0x14280da17: mov rdx, rdi
    rdx = v5003;

    // 0x14280da1a: shr rdx, 0x20
    rdx = t61;

    // 0x14280da1e: shr rdx, cl
    rdx = t62;

    // 0x14280da21: xor rdx, rdi
    rdx = t63;

    // 0x14280da24: imul rdx, rsi
    rdx = t64;

    // 0x14280da28: xor rdx, r8
    rdx = t65;

    // 0x14280da35: mov rdi, r10
    rdi = v4229;

    // 0x14280da38: xor rdi, rsi
    rdi = t66;

    // 0x14280da3b: imul rdi, rsi
    rdi = t67;

    // 0x14280da3f: mov rcx, rdi
    rcx = v5061;

    // 0x14280da42: shr rcx, 0x3c
    rcx = t68;

    // 0x14280da46: mov r11, rdi
    r11 = v5061;

    // 0x14280da49: shr r11, 0x20
    r11 = t69;

    // 0x14280da4d: shr r11, cl
    r11 = t70;

    // 0x14280da5a: xor rcx, rdx
    rcx = t71;

    // 0x14280da5d: xor r11, rdi
    r11 = t72;

    // 0x14280da60: imul r11, rsi
    r11 = t73;

    // 0x14280da64: xor r11, r8
    r11 = t74;

    // 0x14280da71: xor rdx, r11
    rdx = t75;

    // 0x14280da74: imul rax, r9
    rax = t76;

    // 0x14280da84: mov r9, qword ptr [rbp - 0x20]
    r9 = v3215;

    // 0x14280da99: sub rsi, rax
    rsi = t77;

    // 0x14280daa0: or rdx, rcx
    rdx = t78;

    // 0x14280daa3: sete dl
    rdx = t79;

    // 0x14280dab0: mov r11, r10
    r11 = v4229;

    // 0x14280dab3: xor r11, rdi
    r11 = t80;

    // 0x14280dab6: imul r11, rdi
    r11 = t81;

    // 0x14280daba: mov rcx, r11
    rcx = v5199;

    // 0x14280dabd: shr rcx, 0x3c
    rcx = t82;

    // 0x14280dac1: mov rbx, r11
    rbx = v5199;

    // 0x14280dac4: shr rbx, 0x20
    rbx = t83;

    // 0x14280dac8: shr rbx, cl
    rbx = t84;

    // 0x14280dacb: xor rbx, r11
    rbx = t85;

    // 0x14280dace: imul rbx, rdi
    rbx = t86;

    // 0x14280dad2: mov rdi, r9
    rdi = v5145;

    // 0x14280dad8: xor rbx, r8
    rbx = t87;

    // 0x14280daea: sete dl
    rdx = t88;

    // 0x14280daed: mov r11, rdx
    r11 = v5272;

    // 0x14280dafe: xor r10, rdi
    r10 = t89;

    // 0x14280db01: imul r10, rdi
    r10 = t90;

    // 0x14280db05: mov rcx, r10
    rcx = v5287;

    // 0x14280db08: shr rcx, 0x3c
    rcx = t91;

    // 0x14280db0c: mov r9, r10
    r9 = v5287;

    // 0x14280db0f: shr r9, 0x20
    r9 = t92;

    // 0x14280db13: shr r9, cl
    r9 = t93;

    // 0x14280db1d: xor r9, r10
    r9 = t94;

    // 0x14280db20: imul r9, rdi
    r9 = t95;

    // 0x14280db24: xor r9, r8
    r9 = t96;

    // 0x14280db2b: add rsi, rax
    rsi = v5126;

    // 0x14280db2e: mov rax, r9
    rax = v5345;

    // 0x14280db31: sub rax, rsi
    rax = t97;

    // 0x14280db3e: add r10, rax
    r10 = t98;

    // 0x14280db45: add r10, rsi
    r10 = v5363;

    // 0x14280db52: mov r9, r14
    r9 = v4886;

    // 0x14280db55: mov rax, r14
    rax = v4886;

    // 0x14280db5f: mov rcx, rax
    rcx = v5416;

    // 0x14280db66: mov rdx, rax
    rdx = v5416;

    // 0x14280db6d: shr rdx, cl
    rdx = v5431;

    // 0x14280db7d: mov r8, r14
    r8 = v4886;

    // 0x14280db87: mov rcx, r8
    rcx = v5463;

    // 0x14280db8e: mov rax, r8
    rax = v5463;

    // 0x14280dbb0: mov rdi, r14
    rdi = v4886;

    // 0x14280dbba: mov rcx, rdi
    rcx = v5525;

    // 0x14280dbc1: mov r8, rdi
    r8 = v5525;

    // 0x14280dbef: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2872;

    // 0x14280dbf8: mov r14, r15
    r14 = v2794;

    // 0x14280dc09: sub r8, r10
    r8 = t99;

    // 0x14280dc17: mov rbx, r8
    rbx = v5637;

    // 0x14280dc31: mov rdi, r9
    rdi = v5405;

    // 0x14280dc3b: mov rcx, rdi
    rcx = v5681;

    // 0x14280dc42: mov r8, rdi
    r8 = v5681;

    // 0x14280dc74: mov rdi, r9
    rdi = v5405;

    // 0x14280dc7e: mov rcx, rdi
    rcx = v5758;

    // 0x14280dc85: mov r8, rdi
    r8 = v5758;

    // 0x14280dc8c: shr r8, cl
    r8 = v5773;

    // 0x14280dc9f: sub r8, r10
    r8 = t100;

    // 0x14280dca2: sub r8, rbx
    r8 = v5814;

    // 0x14280dcb6: add r12, r8
    r12 = t101;

    // 0x14280dcc3: mov r9, qword ptr [rbp - 0x40]
    r9 = v4892;

    // 0x14280dcc7: mov rdi, r9
    rdi = v5853;

    // 0x14280dcd1: mov rcx, rdi
    rcx = v5864;

    // 0x14280dcd8: mov rdx, rdi
    rdx = v5864;

    // 0x14280dcec: mov r15, r9
    r15 = v5853;

    // 0x14280dcf6: mov rcx, r15
    rcx = v5904;

    // 0x14280dcfd: mov rsi, r15
    rsi = v5904;

    // 0x14280dd2f: mov rdi, r9
    rdi = v5853;

    // 0x14280dd39: mov rcx, rdi
    rcx = v5982;

    // 0x14280dd40: mov r8, rdi
    r8 = v5982;

    // 0x14280dd65: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3073;

    // 0x14280dd72: add r14, r10
    r14 = v5395;

    // 0x14280dd7f: sub r8, r14
    r8 = t102;

    // 0x14280dda3: mov rbx, r9
    rbx = v5853;

    // 0x14280ddad: mov rcx, rbx
    rcx = v6117;

    // 0x14280ddb4: mov r15, rbx
    r15 = v6117;

    // 0x14280dde2: mov rbx, rcx
    rbx = v6180;

    // 0x14280ddf8: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5316;

    // 0x14280de03: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4216;

    // 0x14280de07: sub rcx, r9
    rcx = t103;

    // 0x14280de22: imul rcx, rdx
    rcx = v6238;

    // 0x14280de26: mov r15, r9
    r15 = v5853;

    // 0x14280de29: add rcx, r9
    rcx = t104;

    // 0x14280de41: mov rcx, r15
    rcx = v6332;

    // 0x14280de48: mov r9, r15
    r9 = v6332;

    // 0x14280de5c: mov rcx, r9
    rcx = v6372;

    // 0x14280de5f: sub rcx, r10
    rcx = t105;

    // 0x14280de62: sub rcx, qword ptr [rbp - 0x98]
    rcx = v6381;

    // 0x14280de69: sub rcx, r12
    rcx = v6389;

    // 0x14280de6c: sub rcx, r8
    rcx = v6397;

    // 0x14280de79: add rdx, rcx
    rdx = t106;

    // 0x14280de7c: add r14, qword ptr [rbp - 0x80]
    r14 = t107;

    // 0x14280de80: add r14, r8
    r14 = v6423;

    // 0x14280de83: mov r15, qword ptr [rbp - 0x70]
    r15 = v2794;

    // 0x14280de90: mov r8, r13
    r8 = v4880;

    // 0x14280de9a: mov r12, rbx
    r12 = v6187;

    // 0x14280de9d: add r14, rdx
    r14 = v6431;

    // 0x14280dea0: mov r10, qword ptr [rbp - 0xc8]
    r10 = v2973;

    // 0x14280deb3: mov rdx, r13
    rdx = v4880;

    // 0x14280dec5: mov rsi, r13
    rsi = v4880;

    // 0x14280dece: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4963;

    // 0x14280ded2: mov r10, qword ptr [rbp - 0xd0]
    r10 = v3023;

    // 0x14280ded9: imul rcx, r10
    rcx = t108;

    // 0x14280dedd: sub r8, rcx
    r8 = t109;

    // 0x14280dee5: sub rdx, rcx
    rdx = t110;

    // 0x14280dee8: sub rsi, rcx
    rsi = t111;

    // 0x14280deeb: add rcx, r8
    rcx = v6563;

    // 0x14280deee: sub rdx, r8
    rdx = v6579;

    // 0x14280def1: sub rsi, r8
    rsi = v6587;

    // 0x14280def4: sub r10, rcx
    r10 = t112;

    // 0x14280def7: mov r8, r10
    r8 = v6619;

    // 0x14280defe: sub rdx, r8
    rdx = v6603;

    // 0x14280df06: sub rsi, r8
    rsi = v6611;

    // 0x14280df09: add r8, rdx
    r8 = v6641;

    // 0x14280df0c: sub rsi, rdx
    rsi = v6645;

    // 0x14280df0f: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v2953;

    // 0x14280df16: add rdx, rcx
    rdx = t113;

    // 0x14280df19: sub r10, r8
    r10 = v6619;

    // 0x14280df1c: add rdx, r8
    rdx = v6671;

    // 0x14280df23: sub rsi, r11
    rsi = v6661;

    // 0x14280df26: sub r10, r11
    r10 = v6679;

    // 0x14280df29: add rdx, r11
    rdx = v6687;

    // 0x14280df2c: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v6073;

    // 0x14280df37: sub r10, rsi
    r10 = v6707;

    // 0x14280df3a: add rdx, rsi
    rdx = v6715;

    // 0x14280df3d: mov rcx, rdx
    rcx = v6737;

    // 0x14280df4a: add rdx, rcx
    rdx = t114;

    // 0x14280df51: mov rsi, r12
    rsi = v6471;

    // 0x14280df54: add rdx, r10
    rdx = v6749;

    // 0x14280df61: add rcx, r14
    rcx = t115;

    // 0x14280df64: add rcx, -0xe77e0
    rcx = t116;

    // 0x14280df6f: mov r12, qword ptr [rbp - 0x78]
    r12 = v3956;

    // 0x14280df7c: mov rcx, qword ptr [rbp - 0x68]
    rcx = v6304;

    // 0x14280df85: mov rdx, r13
    rdx = v4880;

    // 0x14280dfb0: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4231;

    // 0x14280dfb7: sub rcx, rdi
    rcx = t117;

    // 0x14280dfba: imul rax, rcx
    rax = v6898;

    // 0x14280dfbe: mov rdx, r13
    rdx = v4880;

    // 0x14280e001: lea rdx, [rax + rdi]
    rdx = t118;

    // 0x14280e005: sub r13, rax
    r13 = t119;

    // 0x14280e008: mov rdi, rcx
    rdi = v6898;

    // 0x14280e00e: mov rcx, rbx
    rcx = v6723;

    // 0x14280e015: add rdx, r13
    rdx = v7018;

    // 0x14280e018: sub rdi, r13
    rdi = v7030;

    // 0x14280e01b: mov rbx, rsi
    rbx = v6761;

    // 0x14280e022: add rdi, rdx
    rdi = v7044;

    // 0x14280e025: mov rsi, r12
    rsi = v6800;

    // 0x14280e030: mov r11, qword ptr [rbp - 0xb0]
    r11 = v3762;

    // 0x14280e037: mov r14, qword ptr [rbp - 0x60]
    r14 = v4346;

    // 0x14280e03e: mov rdx, r11
    rdx = v7091;

    // 0x14280e041: mov r15, qword ptr [rbp - 0x30]
    r15 = v4963;

    // 0x14280e045: imul rdx, r15
    rdx = t120;

    // 0x14280e049: add r14, rdx
    r14 = t121;

    // 0x14280e056: mov r13, qword ptr [rbp - 0x70]
    r13 = v2794;

    // 0x14280e05d: sub rdi, r14
    rdi = t122;

    // 0x14280e06a: add rax, rdi
    rax = t123;

    // 0x14280e072: add rdx, rax
    rdx = v7103;

    // 0x14280e075: sub r11, rdx
    r11 = t124;

    // 0x14280e078: mov r8, r11
    r8 = v7156;

    // 0x14280e08d: sub rdx, r14
    rdx = t125;

    // 0x14280e090: sub rdx, rax
    rdx = v7179;

    // 0x14280e093: sub rdx, r8
    rdx = v7187;

    // 0x14280e0a0: add r10, rdx
    r10 = t126;

    // 0x14280e0a3: mov r12, qword ptr [rbp - 0x20]
    r12 = v5624;

    // 0x14280e0ab: lea rdi, [r14 + rax]
    rdi = v7107;

    // 0x14280e0b3: add rdi, rdx
    rdi = v7219;

    // 0x14280e0b6: sub r11, rdx
    r11 = v7156;

    // 0x14280e0c6: sub rdx, r14
    rdx = t127;

    // 0x14280e0c9: sub rdx, rax
    rdx = v7248;

    // 0x14280e0cc: sub rdx, r8
    rdx = v7256;

    // 0x14280e0cf: sub rdx, r10
    rdx = v7264;

    // 0x14280e0d2: mov rax, r11
    rax = v7231;

    // 0x14280e0d5: mov r14, qword ptr [rbp - 0x90]
    r14 = v5789;

    // 0x14280e0e0: sub rdx, rax
    rdx = v7272;

    // 0x14280e0ed: add r8, rdx
    r8 = t128;

    // 0x14280e0f0: add rdi, rax
    rdi = v7223;

    // 0x14280e0f3: mov rdx, r11
    rdx = v7231;

    // 0x14280e0f6: sub rdx, rax
    rdx = v7314;

    // 0x14280e0fd: add rdi, r8
    rdi = v7306;

    // 0x14280e100: sub rdx, r8
    rdx = v7316;

    // 0x14280e107: add rdx, rdi
    rdx = v7328;

    // 0x14280e111: mov r13, qword ptr [rbp - 0x58]
    r13 = v5345;

    // 0x14280e115: sub r9, r13
    r9 = t129;

    // 0x14280e122: add rdi, r9
    rdi = t130;

    // 0x14280e12f: imul rax, r15
    rax = t131;

    // 0x14280e13d: add rdx, rax
    rdx = t132;

    // 0x14280e145: sub rax, rdx
    rax = v7389;

    // 0x14280e152: lea r8, [rax + rsi]
    r8 = t133;

    // 0x14280e15b: sub rax, r8
    rax = v7407;

    // 0x14280e168: add r9, rax
    r9 = t134;

    // 0x14280e16f: sub rax, r9
    rax = v7423;

    // 0x14280e17c: add r10, rax
    r10 = t135;

    // 0x14280e183: sub rax, r10
    rax = v7445;

    // 0x14280e190: add r11, rax
    r11 = t136;

    // 0x14280e197: sub rax, r11
    rax = v7467;

    // 0x14280e19a: add rax, rsi
    rax = t137;

    // 0x14280e1a5: or rbx, rcx
    rbx = v7038;

    // 0x14280e1b2: mov r14, qword ptr [rbp - 0xb8]
    r14 = v4244;

    // 0x14280e1b9: imul rsi, r14
    rsi = t138;

    // 0x14280e1c1: add rsi, r14
    rsi = v7522;

    // 0x14280e1c4: mov r12, qword ptr [rbp - 0x78]
    r12 = v3956;

    // 0x14280e1d0: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v4257;

    // 0x14280e1d7: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5405;

    // 0x14280e1db: sub rsi, rcx
    rsi = t139;

    // 0x14280e1de: imul rsi, qword ptr [rbp - 0x38]
    rsi = v7557;

    // 0x14280e1e3: add rsi, rcx
    rsi = t140;

    // 0x14280e1ee: mov rcx, r13
    rcx = v7367;

    // 0x14280e1f1: add rcx, qword ptr [rbp - 0x80]
    rcx = t141;

    // 0x14280e1ff: add rsi, rcx
    rsi = t142;

    // 0x14280e202: add rsi, rdi
    rsi = v7600;

    // 0x14280e217: imul rsi, r15
    rsi = t143;

    // 0x14280e21b: add rsi, qword ptr [rbp - 0x88]
    rsi = t144;

    // 0x14280e222: add rsi, rdx
    rsi = v7633;

    // 0x14280e225: add rsi, r8
    rsi = v7641;

    // 0x14280e228: add rsi, r9
    rsi = v7649;

    // 0x14280e22b: add rsi, r10
    rsi = v7657;

    // 0x14280e22e: add rsi, r11
    rsi = v7665;

    // 0x14280e231: add rsi, rax
    rsi = v7673;

    // 0x14280e23e: add rax, rsi
    rax = t145;

    // 0x14280e241: add rax, qword ptr [rbp - 0x28]
    rax = t146;

    // 0x14280e24c: pop rbp
    rbp = v2057;

    // 0x14039de39: mov rsp, r12
    rsp = v7540;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6763;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6824;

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
    r9 = v7066;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7348;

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
    rdi = v7532;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7569;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14039de49: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t147;
    *(uint8_t*)0x7fff001fee4e = t148;
    *(uint8_t*)0x7fff001fee4d = t149;
    *(uint8_t*)0x7fff001fee4c = t150;
    *(uint8_t*)0x7fff001fee4b = t151;
    *(uint8_t*)0x7fff001fee4a = t152;
    *(uint8_t*)0x7fff001fee49 = t153;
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
    *(uint8_t*)0x7fff001fee77 = t154;
    *(uint8_t*)0x7fff001fee76 = t155;
    *(uint8_t*)0x7fff001fee75 = t156;
    *(uint8_t*)0x7fff001fee74 = t157;
    *(uint8_t*)0x7fff001fee73 = t158;
    *(uint8_t*)0x7fff001fee72 = t159;
    *(uint8_t*)0x7fff001fee71 = t160;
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
    *(uint8_t*)0x7fff001fee97 = t161;
    *(uint8_t*)0x7fff001fee96 = t162;
    *(uint8_t*)0x7fff001fee95 = t163;
    *(uint8_t*)0x7fff001fee94 = t164;
    *(uint8_t*)0x7fff001fee93 = t165;
    *(uint8_t*)0x7fff001fee92 = t166;
    *(uint8_t*)0x7fff001fee91 = t167;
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
    *(uint8_t*)0x7fff001feecf = t168;
    *(uint8_t*)0x7fff001feece = t169;
    *(uint8_t*)0x7fff001feecd = t170;
    *(uint8_t*)0x7fff001feecc = t171;
    *(uint8_t*)0x7fff001feecb = t172;
    *(uint8_t*)0x7fff001feeca = t173;
    *(uint8_t*)0x7fff001feec9 = t174;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t175;
    *(uint8_t*)0x7fff001fee26 = t176;
    *(uint8_t*)0x7fff001fee25 = t177;
    *(uint8_t*)0x7fff001fee24 = t178;
    *(uint8_t*)0x7fff001fee23 = t179;
    *(uint8_t*)0x7fff001fee22 = t180;
    *(uint8_t*)0x7fff001fee21 = t181;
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
    *(uint8_t*)0x7fff001fef2f = t182;
    *(uint8_t*)0x7fff001fef2e = t183;
    *(uint8_t*)0x7fff001fef2d = t184;
    *(uint8_t*)0x7fff001fef2c = t185;
    *(uint8_t*)0x7fff001fef2b = t186;
    *(uint8_t*)0x7fff001fef2a = t187;
    *(uint8_t*)0x7fff001fef29 = t188;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t189;
    *(uint8_t*)0x7fff001fef3e = t190;
    *(uint8_t*)0x7fff001fef3d = t191;
    *(uint8_t*)0x7fff001fef3c = t192;
    *(uint8_t*)0x7fff001fef3b = t193;
    *(uint8_t*)0x7fff001fef3a = t194;
    *(uint8_t*)0x7fff001fef39 = t195;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t196;
    *(uint8_t*)0x7fff001fef46 = t197;
    *(uint8_t*)0x7fff001fef45 = t198;
    *(uint8_t*)0x7fff001fef44 = t199;
    *(uint8_t*)0x7fff001fef43 = t200;
    *(uint8_t*)0x7fff001fef42 = t201;
    *(uint8_t*)0x7fff001fef41 = t202;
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
    *(uint8_t*)0x7fff001fef67 = t203;
    *(uint8_t*)0x7fff001fef66 = t204;
    *(uint8_t*)0x7fff001fef65 = t205;
    *(uint8_t*)0x7fff001fef64 = t206;
    *(uint8_t*)0x7fff001fef63 = t207;
    *(uint8_t*)0x7fff001fef62 = t208;
    *(uint8_t*)0x7fff001fef61 = t209;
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
    *(uint8_t*)0x7fff001fef97 = t210;
    *(uint8_t*)0x7fff001fef96 = t211;
    *(uint8_t*)0x7fff001fef95 = t212;
    *(uint8_t*)0x7fff001fef94 = t213;
    *(uint8_t*)0x7fff001fef93 = t214;
    *(uint8_t*)0x7fff001fef92 = t215;
    *(uint8_t*)0x7fff001fef91 = t216;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t217;
    *(uint8_t*)0x7fff001fef9e = t218;
    *(uint8_t*)0x7fff001fef9d = t219;
    *(uint8_t*)0x7fff001fef9c = t220;
    *(uint8_t*)0x7fff001fef9b = t221;
    *(uint8_t*)0x7fff001fef9a = t222;
    *(uint8_t*)0x7fff001fef99 = t223;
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
    *(uint8_t*)0x7fff001fefb7 = t224;
    *(uint8_t*)0x7fff001fefb6 = t225;
    *(uint8_t*)0x7fff001fefb5 = t226;
    *(uint8_t*)0x7fff001fefb4 = t227;
    *(uint8_t*)0x7fff001fefb3 = t228;
    *(uint8_t*)0x7fff001fefb2 = t229;
    *(uint8_t*)0x7fff001fefb1 = t230;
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

    // 0x1404934e5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1414e5904: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1414e5915: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14280d2d2: push rbp
    *(uint8_t*)0x7fff001fee37 = t203;
    *(uint8_t*)0x7fff001fee36 = t204;
    *(uint8_t*)0x7fff001fee35 = t205;
    *(uint8_t*)0x7fff001fee34 = t206;
    *(uint8_t*)0x7fff001fee33 = t207;
    *(uint8_t*)0x7fff001fee32 = t208;
    *(uint8_t*)0x7fff001fee31 = t209;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14280d327: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xc2e1d5867f4f3c93;

    // 0x14280d32d: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x14280d33d: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xc2e1d5867f4f3c94;

    // 0x14280d350: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xdaee3ad289f4c4e4;

    // 0x14280d364: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xdaee3ad289f4c4e3;

    // 0x14280d36a: mov byte ptr [rbp - 3], dl
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x14280d37d: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v2932;

    // 0x14280d38e: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0xff;
    *(uint8_t*)0x7fff001fed5e = 0x6b;
    *(uint8_t*)0x7fff001fed5d = 0xce;
    *(uint8_t*)0x7fff001fed5c = 0x3a;
    *(uint8_t*)0x7fff001fed5b = 0x19;
    *(uint8_t*)0x7fff001fed5a = 0x3a;
    *(uint8_t*)0x7fff001fed59 = 0x2f;
    *(uint64_t*)0x7fff001fed58 = v2953;

    // 0x14280d3a2: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0xff;
    *(uint8_t*)0x7fff001fed6e = 0xff;
    *(uint8_t*)0x7fff001fed6d = 0xff;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0xff;
    *(uint8_t*)0x7fff001fed6a = 0xff;
    *(uint8_t*)0x7fff001fed69 = 0xff;
    *(uint64_t*)0x7fff001fed68 = v2973;

    // 0x14280d3d1: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t231;
    *(uint8_t*)0x7fff001fed66 = t232;
    *(uint8_t*)0x7fff001fed65 = t233;
    *(uint8_t*)0x7fff001fed64 = t234;
    *(uint8_t*)0x7fff001fed63 = t235;
    *(uint8_t*)0x7fff001fed62 = t236;
    *(uint8_t*)0x7fff001fed61 = t237;
    *(uint64_t*)0x7fff001fed60 = v3023;

    // 0x14280d3e2: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x9f492f287ee91b9d;

    // 0x14280d3e5: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x14280d3f6: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x9f492f287ee91b9e;

    // 0x14280d3fd: mov ecx, ebx
    *(bytes<0>*)<sym> = t238;

    // 0x14280d40f: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v3099;

    // 0x14280d42d: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3129;

    // 0x14280d439: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v3148;

    // 0x14280d4e1: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3335;

    // 0x14280d516: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3408;

    // 0x14280d52a: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3437;

    // 0x14280d558: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v3215;

    // 0x14280d5dd: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v2872;

    // 0x14280d5e8: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xed;
    *(uint64_t*)0x7fff001fede8 = v3671;

    // 0x14280d65e: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3762;

    // 0x14280d687: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v3073;

    // 0x14280d693: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3865;

    // 0x14280d69f: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3882;

    // 0x14280d6a7: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v3897;

    // 0x14280d6fa: cmp eax, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14280d701: cmp r12d, ebx
    *(bytes<0>*)<sym> = 0x3fec4445;

    // 0x14280d73d: test ecx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14280d749: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14280d74e: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v3956;

    // 0x14280d755: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0xbc;
    *(uint8_t*)0x7fff001fedb6 = 0xf7;
    *(uint8_t*)0x7fff001fedb5 = 0x99;
    *(uint8_t*)0x7fff001fedb4 = 0x3d;
    *(uint8_t*)0x7fff001fedb3 = 0xe1;
    *(uint8_t*)0x7fff001fedb2 = 0x74;
    *(uint8_t*)0x7fff001fedb1 = 0x97;
    *(uint64_t*)0x7fff001fedb0 = v4203;

    // 0x14280d75d: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t239;
    *(uint8_t*)0x7fff001fedce = t240;
    *(uint8_t*)0x7fff001fedcd = t241;
    *(uint8_t*)0x7fff001fedcc = t242;
    *(uint8_t*)0x7fff001fedcb = t243;
    *(uint8_t*)0x7fff001fedca = t244;
    *(uint8_t*)0x7fff001fedc9 = t245;
    *(uint64_t*)0x7fff001fedc8 = v4216;

    // 0x14280d76f: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t246;
    *(uint8_t*)0x7fff001fed8e = t247;
    *(uint8_t*)0x7fff001fed8d = t248;
    *(uint8_t*)0x7fff001fed8c = t249;
    *(uint8_t*)0x7fff001fed8b = t250;
    *(uint8_t*)0x7fff001fed8a = t251;
    *(uint8_t*)0x7fff001fed89 = t252;
    *(uint64_t*)0x7fff001fed88 = v4231;

    // 0x14280d77d: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t253;
    *(uint8_t*)0x7fff001fed7e = t254;
    *(uint8_t*)0x7fff001fed7d = t255;
    *(uint8_t*)0x7fff001fed7c = t256;
    *(uint8_t*)0x7fff001fed7b = t257;
    *(uint8_t*)0x7fff001fed7a = t258;
    *(uint8_t*)0x7fff001fed79 = t259;
    *(uint64_t*)0x7fff001fed78 = v4244;

    // 0x14280d78b: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t260;
    *(uint8_t*)0x7fff001fed76 = t261;
    *(uint8_t*)0x7fff001fed75 = t262;
    *(uint8_t*)0x7fff001fed74 = t263;
    *(uint8_t*)0x7fff001fed73 = t264;
    *(uint8_t*)0x7fff001fed72 = t265;
    *(uint8_t*)0x7fff001fed71 = t266;
    *(uint64_t*)0x7fff001fed70 = v4257;

    // 0x14280d7a0: mov dword ptr [r8 + rbx], r10d
    *(uint8_t*)0x7fff001fed53 = t267;
    *(uint8_t*)0x7fff001fed52 = t268;
    *(uint8_t*)0x7fff001fed51 = t269;
    *(uint32_t*)0x7fff001fed50 = t270;

    // 0x14280d7aa: cmp edx, r9d
    *(bytes<0>*)<sym> = 0x3cbd618c;

    // 0x14280d7f1: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x3f;
    *(uint8_t*)0x7fff001fedd6 = 0x2f;
    *(uint8_t*)0x7fff001fedd5 = 0x58;
    *(uint8_t*)0x7fff001fedd4 = 0x63;
    *(uint8_t*)0x7fff001fedd3 = 0x3f;
    *(uint8_t*)0x7fff001fedd2 = 0xec;
    *(uint8_t*)0x7fff001fedd1 = 0x44;
    *(uint64_t*)0x7fff001fedd0 = v4346;

    // 0x14280d974: mov qword ptr [rcx + rbx], r14
    *(uint8_t*)0x7fff001fed57 = 0x65;
    *(uint8_t*)0x7fff001fed56 = 0x25;
    *(uint8_t*)0x7fff001fed55 = 0x99;
    *(uint8_t*)0x7fff001fed54 = 0x21;
    *(uint8_t*)0x7fff001fed53 = 0x5e;
    *(uint8_t*)0x7fff001fed52 = 0x44;
    *(uint8_t*)0x7fff001fed51 = 0x27;
    *(uint64_t*)0x7fff001fed50 = v4830;

    // 0x14280d98e: cmp r8, rcx
    *(bytes<0>*)<sym> = t271;

    // 0x14280d9b1: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x65;
    *(uint8_t*)0x7fff001fedf6 = 0x25;
    *(uint8_t*)0x7fff001fedf5 = 0x99;
    *(uint8_t*)0x7fff001fedf4 = 0x21;
    *(uint8_t*)0x7fff001fedf3 = 0x5e;
    *(uint8_t*)0x7fff001fedf2 = 0x44;
    *(uint8_t*)0x7fff001fedf1 = 0x27;
    *(uint64_t*)0x7fff001fedf0 = v4892;

    // 0x14280d9ea: mov qword ptr [rcx + r11], rsi
    *(uint8_t*)0x7fff001ff00f = 0x3f;
    *(uint8_t*)0x7fff001ff00e = 0x2f;
    *(uint8_t*)0x7fff001ff00d = 0x58;
    *(uint8_t*)0x7fff001ff00c = 0x63;
    *(uint8_t*)0x7fff001ff00b = 0x3f;
    *(uint8_t*)0x7fff001ff00a = 0xec;
    *(uint8_t*)0x7fff001ff009 = 0x44;
    *(uint64_t*)0x7fff001ff008 = v4509;

    // 0x14280d9ee: and r9d, r12d
    *(bytes<0>*)<sym> = t272;

    // 0x14280d9f1: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = t273;
    *(uint8_t*)0x7fff001fee06 = t274;
    *(uint8_t*)0x7fff001fee05 = t275;
    *(uint8_t*)0x7fff001fee04 = t276;
    *(uint8_t*)0x7fff001fee03 = t277;
    *(uint8_t*)0x7fff001fee02 = t278;
    *(uint8_t*)0x7fff001fee01 = t279;
    *(uint64_t*)0x7fff001fee00 = v4963;

    // 0x14280da8b: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5147;

    // 0x14280dae7: cmp rbx, rcx
    *(bytes<0>*)<sym> = t280;

    // 0x14280db19: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5316;

    // 0x14280db27: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t281;
    *(uint8_t*)0x7fff001fedde = t282;
    *(uint8_t*)0x7fff001feddd = t283;
    *(uint8_t*)0x7fff001feddc = t284;
    *(uint8_t*)0x7fff001feddb = t285;
    *(uint8_t*)0x7fff001fedda = t286;
    *(uint8_t*)0x7fff001fedd9 = t287;
    *(uint64_t*)0x7fff001fedd8 = v5345;

    // 0x14280dbfb: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = 0x29;
    *(uint8_t*)0x7fff001fedc6 = 0xf3;
    *(uint8_t*)0x7fff001fedc5 = 0x55;
    *(uint8_t*)0x7fff001fedc4 = 0xb0;
    *(uint8_t*)0x7fff001fedc3 = 0x76;
    *(uint8_t*)0x7fff001fedc2 = 0x2c;
    *(uint8_t*)0x7fff001fedc1 = 0xdb;
    *(uint64_t*)0x7fff001fedc0 = v2794;

    // 0x14280dc0f: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5624;

    // 0x14280dc2d: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x65;
    *(uint8_t*)0x7fff001fede6 = 0x25;
    *(uint8_t*)0x7fff001fede5 = 0x99;
    *(uint8_t*)0x7fff001fede4 = 0x21;
    *(uint8_t*)0x7fff001fede3 = 0x5e;
    *(uint8_t*)0x7fff001fede2 = 0x44;
    *(uint8_t*)0x7fff001fede1 = 0x27;
    *(uint64_t*)0x7fff001fede0 = v5405;

    // 0x14280dc63: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x7efe9913359e19b;

    // 0x14280dca5: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5641;

    // 0x14280dd85: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6073;

    // 0x14280ddd2: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x7f461ba5fdff26b8;

    // 0x14280de0d: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5789;

    // 0x14280de1e: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6280;

    // 0x14280de2c: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t288;
    *(uint8_t*)0x7fff001fedce = t289;
    *(uint8_t*)0x7fff001fedcd = t290;
    *(uint8_t*)0x7fff001fedcc = t291;
    *(uint8_t*)0x7fff001fedcb = t292;
    *(uint8_t*)0x7fff001fedca = t293;
    *(uint8_t*)0x7fff001fedc9 = t294;
    *(uint64_t*)0x7fff001fedc8 = v6304;

    // 0x14280df6b: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t295;
    *(uint8_t*)0x7fff001fee0e = t296;
    *(uint8_t*)0x7fff001fee0d = t297;
    *(uint8_t*)0x7fff001fee0c = t298;
    *(uint8_t*)0x7fff001fee0b = t299;
    *(uint8_t*)0x7fff001fee0a = t300;
    *(uint8_t*)0x7fff001fee09 = t301;
    *(uint64_t*)0x7fff001fee08 = v6781;

    // 0x14280df73: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t295;
    *(uint8_t*)0x7fff001fee46 = t296;
    *(uint8_t*)0x7fff001fee45 = t297;
    *(uint8_t*)0x7fff001fee44 = t298;
    *(uint8_t*)0x7fff001fee43 = t299;
    *(uint8_t*)0x7fff001fee42 = t300;
    *(uint8_t*)0x7fff001fee41 = t301;
    *(uint64_t*)0x7fff001fee40 = v6781;

    // 0x14280df77: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t302;
    *(uint8_t*)0x7fff001fee4e = t303;
    *(uint8_t*)0x7fff001fee4d = t304;
    *(uint8_t*)0x7fff001fee4c = t305;
    *(uint8_t*)0x7fff001fee4b = t306;
    *(uint8_t*)0x7fff001fee4a = t307;
    *(uint8_t*)0x7fff001fee49 = t308;
    *(uint64_t*)0x7fff001fee48 = v6763;

    // 0x14280df80: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t309;
    *(uint8_t*)0x7fff001fee76 = t310;
    *(uint8_t*)0x7fff001fee75 = t311;
    *(uint8_t*)0x7fff001fee74 = t312;
    *(uint8_t*)0x7fff001fee73 = t313;
    *(uint8_t*)0x7fff001fee72 = t314;
    *(uint8_t*)0x7fff001fee71 = t315;
    *(uint64_t*)0x7fff001fee70 = v6824;

    // 0x14280dfe0: cmp r10, r11
    *(bytes<0>*)<sym> = 0xffffff215e44272a;

    // 0x14280dfed: cmp r10, r13
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x14280e028: mov qword ptr [r12 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t316;
    *(uint8_t*)0x7fff001fef2e = t317;
    *(uint8_t*)0x7fff001fef2d = t318;
    *(uint8_t*)0x7fff001fef2c = t319;
    *(uint8_t*)0x7fff001fef2b = t320;
    *(uint8_t*)0x7fff001fef2a = t321;
    *(uint8_t*)0x7fff001fef29 = t322;
    *(uint64_t*)0x7fff001fef28 = v7066;

    // 0x14280e10a: mov qword ptr [rsi + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t323;
    *(uint8_t*)0x7fff001fef36 = t324;
    *(uint8_t*)0x7fff001fef35 = t325;
    *(uint8_t*)0x7fff001fef34 = t326;
    *(uint8_t*)0x7fff001fef33 = t327;
    *(uint8_t*)0x7fff001fef32 = t328;
    *(uint8_t*)0x7fff001fef31 = t329;
    *(uint64_t*)0x7fff001fef30 = v7348;

    // 0x14280e1c8: mov qword ptr [r12 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t330;
    *(uint8_t*)0x7fff001fef9e = t331;
    *(uint8_t*)0x7fff001fef9d = t332;
    *(uint8_t*)0x7fff001fef9c = t333;
    *(uint8_t*)0x7fff001fef9b = t334;
    *(uint8_t*)0x7fff001fef9a = t335;
    *(uint8_t*)0x7fff001fef99 = t336;
    *(uint64_t*)0x7fff001fef98 = v7532;

    // 0x14280e1e6: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t337;
    *(uint8_t*)0x7fff001fefb6 = t338;
    *(uint8_t*)0x7fff001fefb5 = t339;
    *(uint8_t*)0x7fff001fefb4 = t340;
    *(uint8_t*)0x7fff001fefb3 = t341;
    *(uint8_t*)0x7fff001fefb2 = t342;
    *(uint8_t*)0x7fff001fefb1 = t343;
    *(uint64_t*)0x7fff001fefb0 = v7569;

    // 0x14280e205: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t344;
    *(uint8_t*)0x7fff001fefde = t345;
    *(uint8_t*)0x7fff001fefdd = t346;
    *(uint8_t*)0x7fff001fefdc = t347;
    *(uint8_t*)0x7fff001fefdb = t348;
    *(uint8_t*)0x7fff001fefda = t349;
    *(uint8_t*)0x7fff001fefd9 = t350;
    *(uint64_t*)0x7fff001fefd8 = v7608;

    // 0x14039de3c: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xde;
    *(uint64_t*)0x7fff001fee38 = 0x14039de41;

    // 0x14039de49: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xde;
    *(uint64_t*)0x7fff001feff8 = 0x14039de4d;

    // 0x3f2f58633fec4445: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t351;
    *(uint8_t*)0x3f2f58633fec4445 = t351;

    // 0x3f2f58633fec4447: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t352;
    *(uint8_t*)0x3f2f58633fec4445 = t352;

    // 0x3f2f58633fec4449: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t353;
    *(uint8_t*)0x3f2f58633fec4445 = t353;

    // 0x3f2f58633fec444b: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t354;
    *(uint8_t*)0x3f2f58633fec4445 = t354;

    // 0x3f2f58633fec444d: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t355;
    *(uint8_t*)0x3f2f58633fec4445 = t355;

    // 0x3f2f58633fec444f: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t356;
    *(uint8_t*)0x3f2f58633fec4445 = t356;

    // 0x3f2f58633fec4451: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t357;
    *(uint8_t*)0x3f2f58633fec4445 = t357;

    // 0x3f2f58633fec4453: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t358;
    *(uint8_t*)0x3f2f58633fec4445 = t358;

    // 0x3f2f58633fec4455: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t359;
    *(uint8_t*)0x3f2f58633fec4445 = t359;

    // 0x3f2f58633fec4457: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t360;
    *(uint8_t*)0x3f2f58633fec4445 = t360;

    // 0x3f2f58633fec4459: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t361;
    *(uint8_t*)0x3f2f58633fec4445 = t361;

    // 0x3f2f58633fec445b: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t362;
    *(uint8_t*)0x3f2f58633fec4445 = t362;

    // 0x3f2f58633fec445d: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t363;
    *(uint8_t*)0x3f2f58633fec4445 = t363;

    // 0x3f2f58633fec445f: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t364;
    *(uint8_t*)0x3f2f58633fec4445 = t364;

    // 0x3f2f58633fec4461: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t365;
    *(uint8_t*)0x3f2f58633fec4445 = t365;

    // 0x3f2f58633fec4463: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t366;
    *(uint8_t*)0x3f2f58633fec4445 = t366;

    // 0x3f2f58633fec4465: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t367;
    *(uint8_t*)0x3f2f58633fec4445 = t367;

    // 0x3f2f58633fec4467: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t368;
    *(uint8_t*)0x3f2f58633fec4445 = t368;

    // 0x3f2f58633fec4469: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t369;
    *(uint8_t*)0x3f2f58633fec4445 = t369;

    // 0x3f2f58633fec446b: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t370;
    *(uint8_t*)0x3f2f58633fec4445 = t370;

    // 0x3f2f58633fec446d: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t371;
    *(uint8_t*)0x3f2f58633fec4445 = t371;

    // 0x3f2f58633fec446f: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t372;
    *(uint8_t*)0x3f2f58633fec4445 = t372;

    // 0x3f2f58633fec4471: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t373;
    *(uint8_t*)0x3f2f58633fec4445 = t373;

    // 0x3f2f58633fec4473: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t374;
    *(uint8_t*)0x3f2f58633fec4445 = t374;

    // 0x3f2f58633fec4475: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t375;
    *(uint8_t*)0x3f2f58633fec4445 = t375;

    // 0x3f2f58633fec4477: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t376;
    *(uint8_t*)0x3f2f58633fec4445 = t376;

    // 0x3f2f58633fec4479: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t377;
    *(uint8_t*)0x3f2f58633fec4445 = t377;

    // 0x3f2f58633fec447b: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t378;
    *(uint8_t*)0x3f2f58633fec4445 = t378;

    // 0x3f2f58633fec447d: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t379;
    *(uint8_t*)0x3f2f58633fec4445 = t379;

    // 0x3f2f58633fec447f: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t380;
    *(uint8_t*)0x3f2f58633fec4445 = t380;

    // 0x3f2f58633fec4481: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t381;
    *(uint8_t*)0x3f2f58633fec4445 = t381;

    // 0x3f2f58633fec4483: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t382;
    *(uint8_t*)0x3f2f58633fec4445 = t382;

    // 0x3f2f58633fec4485: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t383;
    *(uint8_t*)0x3f2f58633fec4445 = t383;

    // 0x3f2f58633fec4487: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t384;
    *(uint8_t*)0x3f2f58633fec4445 = t384;

    // 0x3f2f58633fec4489: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t385;
    *(uint8_t*)0x3f2f58633fec4445 = t385;

    // 0x3f2f58633fec448b: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t386;
    *(uint8_t*)0x3f2f58633fec4445 = t386;

    // 0x3f2f58633fec448d: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t387;
    *(uint8_t*)0x3f2f58633fec4445 = t387;

    // 0x3f2f58633fec448f: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t388;
    *(uint8_t*)0x3f2f58633fec4445 = t388;

    // 0x3f2f58633fec4491: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t389;
    *(uint8_t*)0x3f2f58633fec4445 = t389;

    // 0x3f2f58633fec4493: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t390;
    *(uint8_t*)0x3f2f58633fec4445 = t390;

    // 0x3f2f58633fec4495: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t391;
    *(uint8_t*)0x3f2f58633fec4445 = t391;

    // 0x3f2f58633fec4497: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t392;
    *(uint8_t*)0x3f2f58633fec4445 = t392;

    // 0x3f2f58633fec4499: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t393;
    *(uint8_t*)0x3f2f58633fec4445 = t393;
```
