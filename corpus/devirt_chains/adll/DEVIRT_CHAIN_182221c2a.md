# Devirtualized pseudocode — chain adll_182221c2a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x182221c2a` |
| seed | `0x6bf8748a6ee9f6be` |
| insns_emulated | `901` |
| expected_insns | `810` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18005c69d)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18005c69d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 788 |
| raw mem_writes | 1209 |
| stmts after lifting | 1997 |
| constant-only writes before fold | 1190 |
| constant-only writes after fold  | 1190 |
| byte-stores coalesced | 119 |
| stmts killed by DCE | 525 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x8b49c41cd1dd4635
   rdx = 0x1601cd75a14229bf
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18005c69d
```

## CSE common sub-expressions

```
    t1 = (v2928 - v2820)
    t2 = (v3061 + v3141)
    t3 = (v3397 - v2805)
    t4 = (v3623 + v2994)
    t5 = -(v3630)
    t6 = (v3648 + v3640)
    t7 = (v3669 + v3630)
    t8 = (v3690 - v3692)
    t9 = (v3694 - v3732)
   t10 = (v3747 + v3739)
   t11 = (v3732 + v3692)
   t12 = (v4245 ^ v4241)
   t13 = (v4247 * v4241)
   t14 = (v4258 >> 0x3c)
   t15 = (v4267 >> 0x20)
   t16 = (v4269 >> (zext<64>(extract<7:0>(v4260)) & 0x3f))
   t17 = (v4276 ^ v4254)
   t18 = (v4301 * v4241)
   t19 = (v4314 ^ v4312)
   t20 = (v4316 * v4312)
   t21 = (v4327 >> 0x3c)
   t22 = (v4336 >> 0x20)
   t23 = (v4338 >> (zext<64>(extract<7:0>(v4329)) & 0x3f))
   t24 = (v4345 ^ v4323)
   t25 = (v4352 * v4312)
   t26 = (v4308 ^ v4359)
   t27 = (v4370 ^ v4363)
   t28 = (v4381 ^ v4379)
   t29 = (v4383 * v4379)
   t30 = (v4394 >> 0x3c)
   t31 = (v4403 >> 0x20)
   t32 = (v4405 >> (zext<64>(extract<7:0>(v4396)) & 0x3f))
   t33 = (v4412 ^ v4390)
   t34 = (v4419 * v4379)
   t35 = (v4426 ^ v4359)
   t36 = (v4437 ^ v4430)
   t37 = (v4439 | v4372)
   t38 = concat(extract<63:8>(v4430), ((v4469 == 1) ? 0x1 : 0x0))
   t39 = (v4475 ^ v4473)
   t40 = (v4477 * v4473)
   t41 = (v4488 >> 0x3c)
   t42 = (v4497 >> 0x20)
   t43 = (v4499 >> (zext<64>(extract<7:0>(v4490)) & 0x3f))
   t44 = (v4506 ^ v4484)
   t45 = (v4513 * v4473)
   t46 = (v4520 ^ v4359)
   t47 = concat(0x0, ((v4553 == 1) ? 0x1 : 0x0))
   t48 = (v4563 ^ v4561)
   t49 = (v4565 * v4561)
   t50 = (v4576 >> 0x3c)
   t51 = (v4585 >> 0x20)
   t52 = (v4587 >> (zext<64>(extract<7:0>(v4578)) & 0x3f))
   t53 = (v4594 ^ v4572)
   t54 = (v4619 * v4561)
   t55 = (v4626 ^ v4359)
   t56 = (v4666 + v4658)
   t57 = (v4690 ^ v4688)
   t58 = (v4692 * v4688)
   t59 = (v4703 >> 0x3c)
   t60 = (v4712 >> 0x20)
   t61 = (v4714 >> (zext<64>(extract<7:0>(v4705)) & 0x3f))
   t62 = (v4721 ^ v4699)
   t63 = (v4737 ^ v4735)
   t64 = (v4739 * v4735)
   t65 = (v4750 >> 0x3c)
   t66 = (v4759 >> 0x20)
   t67 = (v4761 >> (zext<64>(extract<7:0>(v4752)) & 0x3f))
   t68 = (v4728 * v4688)
   t69 = (v4768 ^ v4746)
   t70 = (v4779 * v4735)
   t71 = (v4775 ^ v4786)
   t72 = (v4799 ^ v4797)
   t73 = (v4801 * v4797)
   t74 = (v4812 >> 0x3c)
   t75 = (v4821 >> 0x20)
   t76 = (v4823 >> (zext<64>(extract<7:0>(v4814)) & 0x3f))
   t77 = (v4837 ^ v4790)
   t78 = (v4830 ^ v4808)
   t79 = (v4846 * v4797)
   t80 = (v4853 ^ v4786)
   t81 = (v4864 ^ v4857)
   t82 = (v4866 | v4839)
   t83 = concat(0x44871c, ((v4920 == 1) ? 0x1 : 0x0))
   t84 = (v4933 ^ v4931)
   t85 = (v4935 * v4931)
   t86 = (v4946 >> 0x3c)
   t87 = (v4955 >> 0x20)
   t88 = (v4957 >> (zext<64>(extract<7:0>(v4948)) & 0x3f))
   t89 = (v4964 ^ v4942)
   t90 = (v4971 * v4931)
   t91 = (v4978 ^ v4786)
   t92 = concat(0x0, ((v5004 == 1) ? 0x1 : 0x0))
   t93 = (v5010 ^ v5008)
   t94 = (v5012 * v5008)
   t95 = (v5023 >> 0x3c)
   t96 = (v5032 >> 0x20)
   t97 = (v5034 >> (zext<64>(extract<7:0>(v5025)) & 0x3f))
   t98 = (v5041 ^ v5019)
   t99 = (v5068 * v5008)
  t100 = (v5075 ^ v4786)
  t101 = (v5113 + v5094)
  t102 = (v5674 - v5672)
  t103 = (v5684 + v5676)
  t104 = (v5717 - v2820)
  t105 = (v5707 + v5719)
  t106 = (v5772 - v5770)
  t107 = (v5810 - v5770)
  t108 = (v5887 - v5474)
  t109 = (v5942 - v5923)
  t110 = (v6143 - v5672)
  t111 = (v6163 + v6155)
  t112 = (v5719 + v6406)
  t113 = (v6713 - v6715)
  t114 = (v6805 + v4630)
  t115 = extract<63:56>(v2056)
  t116 = extract<55:48>(v2056)
  t117 = extract<47:40>(v2056)
  t118 = extract<39:32>(v2056)
  t119 = extract<31:24>(v2056)
  t120 = extract<23:16>(v2056)
  t121 = extract<15:8>(v2056)
  t122 = extract<63:56>(v2055)
  t123 = extract<55:48>(v2055)
  t124 = extract<47:40>(v2055)
  t125 = extract<39:32>(v2055)
  t126 = extract<31:24>(v2055)
  t127 = extract<23:16>(v2055)
  t128 = extract<15:8>(v2055)
  t129 = extract<63:56>(v2049)
  t130 = extract<55:48>(v2049)
  t131 = extract<47:40>(v2049)
  t132 = extract<39:32>(v2049)
  t133 = extract<31:24>(v2049)
  t134 = extract<23:16>(v2049)
  t135 = extract<15:8>(v2049)
  t136 = extract<63:56>(v2053)
  t137 = extract<55:48>(v2053)
  t138 = extract<47:40>(v2053)
  t139 = extract<39:32>(v2053)
  t140 = extract<31:24>(v2053)
  t141 = extract<23:16>(v2053)
  t142 = extract<15:8>(v2053)
  t143 = extract<63:56>(v2054)
  t144 = extract<55:48>(v2054)
  t145 = extract<47:40>(v2054)
  t146 = extract<39:32>(v2054)
  t147 = extract<31:24>(v2054)
  t148 = extract<23:16>(v2054)
  t149 = extract<15:8>(v2054)
  t150 = extract<63:56>(v2050)
  t151 = extract<55:48>(v2050)
  t152 = extract<47:40>(v2050)
  t153 = extract<39:32>(v2050)
  t154 = extract<31:24>(v2050)
  t155 = extract<23:16>(v2050)
  t156 = extract<15:8>(v2050)
  t157 = extract<63:56>(v2059)
  t158 = extract<55:48>(v2059)
  t159 = extract<47:40>(v2059)
  t160 = extract<39:32>(v2059)
  t161 = extract<31:24>(v2059)
  t162 = extract<23:16>(v2059)
  t163 = extract<15:8>(v2059)
  t164 = extract<63:56>(v2058)
  t165 = extract<55:48>(v2058)
  t166 = extract<47:40>(v2058)
  t167 = extract<39:32>(v2058)
  t168 = extract<31:24>(v2058)
  t169 = extract<23:16>(v2058)
  t170 = extract<15:8>(v2058)
  t171 = extract<63:56>(v2057)
  t172 = extract<55:48>(v2057)
  t173 = extract<47:40>(v2057)
  t174 = extract<39:32>(v2057)
  t175 = extract<31:24>(v2057)
  t176 = extract<23:16>(v2057)
  t177 = extract<15:8>(v2057)
  t178 = extract<63:56>(v2048)
  t179 = extract<55:48>(v2048)
  t180 = extract<47:40>(v2048)
  t181 = extract<39:32>(v2048)
  t182 = extract<31:24>(v2048)
  t183 = extract<23:16>(v2048)
  t184 = extract<15:8>(v2048)
  t185 = extract<63:56>(v2051)
  t186 = extract<55:48>(v2051)
  t187 = extract<47:40>(v2051)
  t188 = extract<39:32>(v2051)
  t189 = extract<31:24>(v2051)
  t190 = extract<23:16>(v2051)
  t191 = extract<15:8>(v2051)
  t192 = extract<63:56>(v2820)
  t193 = extract<55:48>(v2820)
  t194 = extract<47:40>(v2820)
  t195 = extract<39:32>(v2820)
  t196 = extract<31:24>(v2820)
  t197 = extract<23:16>(v2820)
  t198 = extract<15:8>(v2820)
  t199 = extract<63:56>(v2942)
  t200 = extract<55:48>(v2942)
  t201 = extract<47:40>(v2942)
  t202 = extract<39:32>(v2942)
  t203 = extract<31:24>(v2942)
  t204 = extract<23:16>(v2942)
  t205 = extract<15:8>(v2942)
  t206 = extract<63:56>(v2955)
  t207 = extract<55:48>(v2955)
  t208 = extract<47:40>(v2955)
  t209 = extract<39:32>(v2955)
  t210 = extract<31:24>(v2955)
  t211 = extract<23:16>(v2955)
  t212 = extract<15:8>(v2955)
  t213 = extract<63:56>(v2968)
  t214 = extract<55:48>(v2968)
  t215 = extract<47:40>(v2968)
  t216 = extract<39:32>(v2968)
  t217 = extract<31:24>(v2968)
  t218 = extract<23:16>(v2968)
  t219 = extract<15:8>(v2968)
  t220 = extract<63:56>(v2981)
  t221 = extract<55:48>(v2981)
  t222 = extract<47:40>(v2981)
  t223 = extract<39:32>(v2981)
  t224 = extract<31:24>(v2981)
  t225 = extract<23:16>(v2981)
  t226 = extract<15:8>(v2981)
  t227 = extract<63:56>(v2994)
  t228 = extract<55:48>(v2994)
  t229 = extract<47:40>(v2994)
  t230 = extract<39:32>(v2994)
  t231 = extract<31:24>(v2994)
  t232 = extract<23:16>(v2994)
  t233 = extract<15:8>(v2994)
  t234 = extract<63:56>(v3007)
  t235 = extract<55:48>(v3007)
  t236 = extract<47:40>(v3007)
  t237 = extract<39:32>(v3007)
  t238 = extract<31:24>(v3007)
  t239 = extract<23:16>(v3007)
  t240 = extract<15:8>(v3007)
  t241 = extract<63:56>(v3020)
  t242 = extract<55:48>(v3020)
  t243 = extract<47:40>(v3020)
  t244 = extract<39:32>(v3020)
  t245 = extract<31:24>(v3020)
  t246 = extract<23:16>(v3020)
  t247 = extract<15:8>(v3020)
  t248 = extract<63:56>(v3033)
  t249 = extract<55:48>(v3033)
  t250 = extract<47:40>(v3033)
  t251 = extract<39:32>(v3033)
  t252 = extract<31:24>(v3033)
  t253 = extract<23:16>(v3033)
  t254 = extract<15:8>(v3033)
  t255 = extract<63:56>(v3160)
  t256 = extract<55:48>(v3160)
  t257 = extract<47:40>(v3160)
  t258 = extract<39:32>(v3160)
  t259 = extract<31:24>(v3160)
  t260 = extract<23:16>(v3160)
  t261 = extract<15:8>(v3160)
  t262 = extract<63:56>(v2805)
  t263 = extract<55:48>(v2805)
  t264 = extract<47:40>(v2805)
  t265 = extract<39:32>(v2805)
  t266 = extract<31:24>(v2805)
  t267 = extract<23:16>(v2805)
  t268 = extract<15:8>(v2805)
  t269 = extract<63:56>(v3650)
  t270 = extract<55:48>(v3650)
  t271 = extract<47:40>(v3650)
  t272 = extract<39:32>(v3650)
  t273 = extract<31:24>(v3650)
  t274 = extract<23:16>(v3650)
  t275 = extract<15:8>(v3650)
  t276 = extract<63:56>(v3671)
  t277 = extract<55:48>(v3671)
  t278 = extract<47:40>(v3671)
  t279 = extract<39:32>(v3671)
  t280 = extract<31:24>(v3671)
  t281 = extract<23:16>(v3671)
  t282 = extract<15:8>(v3671)
  t283 = extract<63:56>(v3769)
  t284 = extract<55:48>(v3769)
  t285 = extract<47:40>(v3769)
  t286 = extract<39:32>(v3769)
  t287 = extract<31:24>(v3769)
  t288 = extract<23:16>(v3769)
  t289 = extract<15:8>(v3769)
  t290 = extract<63:56>(v4086)
  t291 = extract<55:48>(v4086)
  t292 = extract<47:40>(v4086)
  t293 = extract<39:32>(v4086)
  t294 = extract<31:24>(v4086)
  t295 = extract<23:16>(v4086)
  t296 = extract<15:8>(v4086)
  t297 = (v4531 - v4538)
  t298 = extract<63:56>(v4630)
  t299 = extract<55:48>(v4630)
  t300 = extract<47:40>(v4630)
  t301 = extract<39:32>(v4630)
  t302 = extract<31:24>(v4630)
  t303 = extract<23:16>(v4630)
  t304 = extract<15:8>(v4630)
  t305 = (v4982 - v4989)
  t306 = extract<63:56>(v5415)
  t307 = extract<55:48>(v5415)
  t308 = extract<47:40>(v5415)
  t309 = extract<39:32>(v5415)
  t310 = extract<31:24>(v5415)
  t311 = extract<23:16>(v5415)
  t312 = extract<15:8>(v5415)
  t313 = extract<63:56>(v5727)
  t314 = extract<55:48>(v5727)
  t315 = extract<47:40>(v5727)
  t316 = extract<39:32>(v5727)
  t317 = extract<31:24>(v5727)
  t318 = extract<23:16>(v5727)
  t319 = extract<15:8>(v5727)
  t320 = extract<63:56>(v5774)
  t321 = extract<55:48>(v5774)
  t322 = extract<47:40>(v5774)
  t323 = extract<39:32>(v5774)
  t324 = extract<31:24>(v5774)
  t325 = extract<23:16>(v5774)
  t326 = extract<15:8>(v5774)
  t327 = extract<63:56>(v5889)
  t328 = extract<55:48>(v5889)
  t329 = extract<47:40>(v5889)
  t330 = extract<39:32>(v5889)
  t331 = extract<31:24>(v5889)
  t332 = extract<23:16>(v5889)
  t333 = extract<15:8>(v5889)
  t334 = extract<63:56>(v6274)
  t335 = extract<55:48>(v6274)
  t336 = extract<47:40>(v6274)
  t337 = extract<39:32>(v6274)
  t338 = extract<31:24>(v6274)
  t339 = extract<23:16>(v6274)
  t340 = extract<15:8>(v6274)
  t341 = extract<63:56>(v6464)
  t342 = extract<55:48>(v6464)
  t343 = extract<47:40>(v6464)
  t344 = extract<39:32>(v6464)
  t345 = extract<31:24>(v6464)
  t346 = extract<23:16>(v6464)
  t347 = extract<15:8>(v6464)
  t348 = extract<63:56>(v6784)
  t349 = extract<55:48>(v6784)
  t350 = extract<47:40>(v6784)
  t351 = extract<39:32>(v6784)
  t352 = extract<31:24>(v6784)
  t353 = extract<23:16>(v6784)
  t354 = extract<15:8>(v6784)
  t355 = extract<63:56>(v6813)
  t356 = extract<55:48>(v6813)
  t357 = extract<47:40>(v6813)
  t358 = extract<39:32>(v6813)
  t359 = extract<31:24>(v6813)
  t360 = extract<23:16>(v6813)
  t361 = extract<15:8>(v6813)
  t362 = extract<63:56>(v6984)
  t363 = extract<55:48>(v6984)
  t364 = extract<47:40>(v6984)
  t365 = extract<39:32>(v6984)
  t366 = extract<31:24>(v6984)
  t367 = extract<23:16>(v6984)
  t368 = extract<15:8>(v6984)
  t369 = extract<63:56>(v6974)
  t370 = extract<55:48>(v6974)
  t371 = extract<47:40>(v6974)
  t372 = extract<39:32>(v6974)
  t373 = extract<31:24>(v6974)
  t374 = extract<23:16>(v6974)
  t375 = extract<15:8>(v6974)
  t376 = extract<63:56>(v6940)
  t377 = extract<55:48>(v6940)
  t378 = extract<47:40>(v6940)
  t379 = extract<39:32>(v6940)
  t380 = extract<31:24>(v6940)
  t381 = extract<23:16>(v6940)
  t382 = extract<15:8>(v6940)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18221a0f4: pop rax
    rax = v2497;

    // 0x18221a122: pop rbx
    rbx = v2056;

    // 0x18221a123: pop rax
    rax = v2598;

    // 0x1800c13a5: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18224881d: mov rbp, rsp
    rbp = v2770;

    // 0x182248827: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x182248832: mov rbx, qword ptr [r12 + 8]
    rbx = v2056;

    // 0x182248840: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x18224884c: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x182248867: mov rax, qword ptr [r12 + 0x148]
    rax = v2484;

    // 0x18224889e: mov rax, rdi
    rax = v2887;

    // 0x1822488b1: mov r11, rdi
    r11 = v2918;

    // 0x1822488b4: mov rax, r15
    rax = v2867;

    // 0x1822488b7: sub rax, rdx
    rax = t1;

    // 0x1822488be: mov rdi, qword ptr [r12 + 0x28]
    rdi = v2055;

    // 0x1822488ca: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2049;

    // 0x1822488d3: mov rdi, qword ptr [r12 + 0x38]
    rdi = v2053;

    // 0x1822488dc: mov rdi, qword ptr [r12 + 0x68]
    rdi = v2050;

    // 0x1822488e8: mov r13, qword ptr [r12 + 0xd8]
    r13 = v2059;

    // 0x1822488f4: mov rdi, qword ptr [r12 + 0x118]
    rdi = v2058;

    // 0x182248903: mov rdi, qword ptr [r12 + 0x130]
    rdi = v2057;

    // 0x18224890f: mov rdi, qword ptr [r12 + 0x168]
    rdi = v2051;

    // 0x18224891e: mov rdi, qword ptr [r12 + 0x188]
    rdi = v2598;

    // 0x18224892a: mov r9, qword ptr [r12 + 0x190]
    r9 = v2652;

    // 0x182248932: mov r14, qword ptr [r12 + 0x160]
    r14 = v2048;

    // 0x182248948: mov rdi, rax
    rdi = v3063;

    // 0x182248969: add r11, rcx
    r11 = v2871;

    // 0x182248987: add r14, rdx
    r14 = t2;

    // 0x18224899f: or rax, r8
    rax = v3078;

    // 0x1822489bf: mov rdx, r15
    rdx = v2867;

    // 0x1822489f7: mov r8, r15
    r8 = v2867;

    // 0x1822489fa: mov r14, r15
    r14 = v2867;

    // 0x182248a11: add rax, rdi
    rax = v3296;

    // 0x182248a42: mov r11, r10
    r11 = v2833;

    // 0x182248a55: mov rcx, r14
    rcx = v3306;

    // 0x182248a5f: sub rcx, rbx
    rcx = t3;

    // 0x182248a82: add r15, rdi
    r15 = v3361;

    // 0x182248ad2: sub rcx, r8
    rcx = v3545;

    // 0x182248aec: add r15, r8
    r15 = v3582;

    // 0x182248af3: add r15, rdx
    r15 = v3590;

    // 0x182248b07: add rcx, r13
    rcx = t4;

    // 0x182248b0a: mov rdx, qword ptr [rbp - 8]
    rdx = v3046;

    // 0x182248b0e: sub rdx, rcx
    rdx = t5;

    // 0x182248b1b: add r13, rdx
    r13 = t6;

    // 0x182248b2f: add r10, rcx
    r10 = t7;

    // 0x182248b39: mov rcx, r14
    rcx = v3306;

    // 0x182248b3c: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2968;

    // 0x182248b40: sub rcx, rdi
    rcx = t8;

    // 0x182248b43: mov rdx, rsi
    rdx = v2852;

    // 0x182248b5f: sub rcx, r8
    rcx = t9;

    // 0x182248b6c: add rdx, rcx
    rdx = t10;

    // 0x182248b73: add r8, rdi
    r8 = t11;

    // 0x182248b76: add r8, rdx
    r8 = v3761;

    // 0x182248b8a: mov rdx, r9
    rdx = v3059;

    // 0x182248ba0: mov r15, rcx
    r15 = v3817;

    // 0x182248bad: mov r9, qword ptr [rbp - 0x70]
    r9 = v2807;

    // 0x182248bb1: mov r8, r9
    r8 = v3829;

    // 0x182248bbb: mov rcx, r8
    rcx = v3840;

    // 0x182248bc2: mov rdi, r8
    rdi = v3840;

    // 0x182248bd9: mov rbx, r9
    rbx = v3829;

    // 0x182248be3: mov rcx, rbx
    rcx = v3887;

    // 0x182248bea: mov r8, rbx
    r8 = v3887;

    // 0x182248c0c: mov rbx, r9
    rbx = v3829;

    // 0x182248c16: mov rcx, rbx
    rcx = v3949;

    // 0x182248c1d: mov r14, rbx
    r14 = v3949;

    // 0x182248c55: mov rbx, r9
    rbx = v3829;

    // 0x182248c5f: mov rcx, rbx
    rcx = v4026;

    // 0x182248c66: mov r14, rbx
    r14 = v4026;

    // 0x182248c8b: add r13, r10
    r13 = v3671;

    // 0x182248cad: mov r11, r9
    r11 = v3829;

    // 0x182248cb7: mov rcx, r11
    rcx = v4147;

    // 0x182248cc5: mov r12, r11
    r12 = v4147;

    // 0x182248cd9: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3340;

    // 0x182248d00: mov r10, rcx
    r10 = v4237;

    // 0x182248d0d: mov r9, qword ptr [rbp - 0x28]
    r9 = v3020;

    // 0x182248d11: mov r8, r9
    r8 = v4243;

    // 0x182248d14: xor r8, rax
    r8 = t12;

    // 0x182248d17: imul r8, rax
    r8 = t13;

    // 0x182248d1b: mov rcx, r8
    rcx = v4254;

    // 0x182248d1e: shr rcx, 0x3c
    rcx = t14;

    // 0x182248d22: mov rdi, r8
    rdi = v4254;

    // 0x182248d25: shr rdi, 0x20
    rdi = t15;

    // 0x182248d29: shr rdi, cl
    rdi = t16;

    // 0x182248d36: xor rdi, r8
    rdi = t17;

    // 0x182248d39: imul rdi, rax
    rdi = t18;

    // 0x182248d47: mov r11, r9
    r11 = v4243;

    // 0x182248d4a: xor r11, r8
    r11 = t19;

    // 0x182248d4d: imul r11, r8
    r11 = t20;

    // 0x182248d51: mov rcx, r11
    rcx = v4323;

    // 0x182248d54: shr rcx, 0x3c
    rcx = t21;

    // 0x182248d58: mov rax, r11
    rax = v4323;

    // 0x182248d5b: shr rax, 0x20
    rax = t22;

    // 0x182248d5f: shr rax, cl
    rax = t23;

    // 0x182248d62: xor rax, r11
    rax = t24;

    // 0x182248d65: imul rax, r8
    rax = t25;

    // 0x182248d69: xor rdi, rax
    rdi = t26;

    // 0x182248d76: xor r8, rdi
    r8 = t27;

    // 0x182248d83: mov r11, r9
    r11 = v4243;

    // 0x182248d86: xor r11, rdi
    r11 = t28;

    // 0x182248d89: imul r11, rdi
    r11 = t29;

    // 0x182248d8d: mov rcx, r11
    rcx = v4390;

    // 0x182248d90: shr rcx, 0x3c
    rcx = t30;

    // 0x182248d94: mov rbx, r11
    rbx = v4390;

    // 0x182248d97: shr rbx, 0x20
    rbx = t31;

    // 0x182248d9b: shr rbx, cl
    rbx = t32;

    // 0x182248d9e: xor rbx, r11
    rbx = t33;

    // 0x182248da1: imul rbx, rdi
    rbx = t34;

    // 0x182248da5: xor rbx, rax
    rbx = t35;

    // 0x182248db2: xor rcx, rbx
    rcx = t36;

    // 0x182248dc3: sub rdi, rdx
    rdi = v4450;

    // 0x182248dcb: or rcx, r8
    rcx = t37;

    // 0x182248dce: sete bl
    rbx = t38;

    // 0x182248ddb: mov r11, r9
    r11 = v4243;

    // 0x182248dde: xor r11, r8
    r11 = t39;

    // 0x182248de1: imul r11, r8
    r11 = t40;

    // 0x182248de5: mov rcx, r11
    rcx = v4484;

    // 0x182248de8: shr rcx, 0x3c
    rcx = t41;

    // 0x182248dec: mov r12, r11
    r12 = v4484;

    // 0x182248def: shr r12, 0x20
    r12 = t42;

    // 0x182248df3: shr r12, cl
    r12 = t43;

    // 0x182248df6: xor r12, r11
    r12 = t44;

    // 0x182248df9: imul r12, r8
    r12 = t45;

    // 0x182248e00: xor r12, rax
    r12 = t46;

    // 0x182248e13: sete r8b
    r8 = t47;

    // 0x182248e17: mov r10, r8
    r10 = v4555;

    // 0x182248e28: mov rbx, r9
    rbx = v4243;

    // 0x182248e2b: xor rbx, r11
    rbx = t48;

    // 0x182248e2e: imul rbx, r11
    rbx = t49;

    // 0x182248e32: mov rcx, rbx
    rcx = v4572;

    // 0x182248e35: shr rcx, 0x3c
    rcx = t50;

    // 0x182248e39: mov r8, rbx
    r8 = v4572;

    // 0x182248e3c: shr r8, 0x20
    r8 = t51;

    // 0x182248e40: shr r8, cl
    r8 = t52;

    // 0x182248e4d: xor r8, rbx
    r8 = t53;

    // 0x182248e50: imul r8, r11
    r8 = t54;

    // 0x182248e54: xor r8, rax
    r8 = t55;

    // 0x182248e5e: add rdi, rdx
    rdi = v4446;

    // 0x182248e61: mov rax, r8
    rax = v4630;

    // 0x182248e64: sub rax, rdi
    rax = v4656;

    // 0x182248e71: add r15, rax
    r15 = t56;

    // 0x182248e78: add r15, rdi
    r15 = v4648;

    // 0x182248e85: mov rax, r9
    rax = v4243;

    // 0x182248e88: xor rax, rdi
    rax = t57;

    // 0x182248e8b: imul rax, rdi
    rax = t58;

    // 0x182248e8f: mov rcx, rax
    rcx = v4699;

    // 0x182248e92: shr rcx, 0x3c
    rcx = t59;

    // 0x182248e96: mov rsi, rax
    rsi = v4699;

    // 0x182248e99: shr rsi, 0x20
    rsi = t60;

    // 0x182248e9d: shr rsi, cl
    rsi = t61;

    // 0x182248ea0: xor rsi, rax
    rsi = t62;

    // 0x182248ead: mov rbx, r9
    rbx = v4243;

    // 0x182248eb0: xor rbx, r11
    rbx = t63;

    // 0x182248eb3: imul rbx, r11
    rbx = t64;

    // 0x182248eb7: mov rcx, rbx
    rcx = v4746;

    // 0x182248eba: shr rcx, 0x3c
    rcx = t65;

    // 0x182248ebe: mov rax, rbx
    rax = v4746;

    // 0x182248ec1: shr rax, 0x20
    rax = t66;

    // 0x182248ec5: shr rax, cl
    rax = t67;

    // 0x182248ec8: imul rsi, rdi
    rsi = t68;

    // 0x182248ecc: xor rax, rbx
    rax = t69;

    // 0x182248ecf: imul rax, r11
    rax = t70;

    // 0x182248ed3: xor rsi, rax
    rsi = t71;

    // 0x182248ee0: mov r11, r9
    r11 = v4243;

    // 0x182248ee3: xor r11, rdi
    r11 = t72;

    // 0x182248ee6: imul r11, rdi
    r11 = t73;

    // 0x182248eea: mov rcx, r11
    rcx = v4808;

    // 0x182248eed: shr rcx, 0x3c
    rcx = t74;

    // 0x182248ef1: mov rbx, r11
    rbx = v4808;

    // 0x182248ef4: shr rbx, 0x20
    rbx = t75;

    // 0x182248ef8: shr rbx, cl
    rbx = t76;

    // 0x182248f05: xor rcx, rsi
    rcx = t77;

    // 0x182248f08: xor rbx, r11
    rbx = t78;

    // 0x182248f0b: imul rbx, rdi
    rbx = t79;

    // 0x182248f0f: xor rbx, rax
    rbx = t80;

    // 0x182248f1c: xor rdi, rbx
    rdi = t81;

    // 0x182248f1f: mov r13, qword ptr [rbp - 0x68]
    r13 = v3377;

    // 0x182248f26: mov r8, qword ptr [rbp - 0x30]
    r8 = v3443;

    // 0x182248f37: sub rsi, r15
    rsi = v4886;

    // 0x182248f48: mov r14, rsi
    r14 = v4909;

    // 0x182248f4b: or rdi, rcx
    rdi = t82;

    // 0x182248f4e: sete bl
    rbx = t83;

    // 0x182248f5e: mov r10, r9
    r10 = v4243;

    // 0x182248f61: xor r10, rdi
    r10 = t84;

    // 0x182248f64: imul r10, rdi
    r10 = t85;

    // 0x182248f68: mov rcx, r10
    rcx = v4942;

    // 0x182248f6b: shr rcx, 0x3c
    rcx = t86;

    // 0x182248f6f: mov r11, r10
    r11 = v4942;

    // 0x182248f72: shr r11, 0x20
    r11 = t87;

    // 0x182248f76: shr r11, cl
    r11 = t88;

    // 0x182248f79: xor r11, r10
    r11 = t89;

    // 0x182248f7c: imul r11, rdi
    r11 = t90;

    // 0x182248f80: xor r11, rax
    r11 = t91;

    // 0x182248f92: sete sil
    rsi = t92;

    // 0x182248fa0: mov r10, r9
    r10 = v4243;

    // 0x182248fa3: xor r10, rdi
    r10 = t93;

    // 0x182248fa6: imul r10, rdi
    r10 = t94;

    // 0x182248faa: mov rcx, r10
    rcx = v5019;

    // 0x182248fad: shr rcx, 0x3c
    rcx = t95;

    // 0x182248fb1: mov r11, r10
    r11 = v5019;

    // 0x182248fb4: shr r11, 0x20
    r11 = t96;

    // 0x182248fb8: shr r11, cl
    r11 = t97;

    // 0x182248fc4: xor r11, r10
    r11 = t98;

    // 0x182248fc7: imul r11, rdi
    r11 = t99;

    // 0x182248fcb: xor r11, rax
    r11 = t100;

    // 0x182248fce: sub r11, r15
    r11 = v5079;

    // 0x182248fd1: sub r11, r14
    r11 = v5086;

    // 0x182248fe5: add rdx, r11
    rdx = t101;

    // 0x182248ff2: mov r8, qword ptr [rbp - 8]
    r8 = v3046;

    // 0x182248ff6: mov r11, r8
    r11 = v5125;

    // 0x182248ff9: xor r11, r10
    r11 = v5123;

    // 0x182249000: mov rcx, r11
    rcx = v5136;

    // 0x182249007: mov rdi, r11
    rdi = v5136;

    // 0x18224901b: mov r9, r8
    r9 = v5125;

    // 0x18224901e: xor r9, rbx
    r9 = v5165;

    // 0x182249025: mov rcx, r9
    rcx = v5176;

    // 0x18224902c: mov r12, r9
    r12 = v5176;

    // 0x18224905e: mov r11, r8
    r11 = v5125;

    // 0x182249061: xor r11, r9
    r11 = v5243;

    // 0x182249068: mov rcx, r11
    rcx = v5254;

    // 0x18224906f: mov rbx, r11
    rbx = v5254;

    // 0x182249094: mov rax, qword ptr [rbp - 0x10]
    rax = v3512;

    // 0x1822490a2: add r11, r15
    r11 = v4680;

    // 0x1822490af: sub rbx, r11
    rbx = v5335;

    // 0x1822490d2: mov r13, r8
    r13 = v5125;

    // 0x1822490d5: xor r13, r9
    r13 = v5371;

    // 0x1822490dc: mov rcx, r13
    rcx = v5382;

    // 0x1822490e3: mov r10, r13
    r10 = v5382;

    // 0x1822490f7: mov r14, qword ptr [rbp - 0x58]
    r14 = v3602;

    // 0x1822490fb: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4086;

    // 0x182249120: mov rax, qword ptr [rbp - 0x50]
    rax = v3704;

    // 0x182249124: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2968;

    // 0x182249128: mov rsi, qword ptr [rax + rcx]
    rsi = v3279;

    // 0x182249136: mov rax, qword ptr [rbp - 0x48]
    rax = v3769;

    // 0x182249145: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4105;

    // 0x182249154: mov rax, r9
    rax = v5499;

    // 0x182249161: xor r8, r9
    r8 = v5503;

    // 0x182249168: mov rcx, r8
    rcx = v5512;

    // 0x18224916f: mov r14, r8
    r14 = v5512;

    // 0x18224917f: mov r12, rax
    r12 = v5543;

    // 0x182249190: sub r14, r15
    r14 = v5574;

    // 0x182249193: sub r14, qword ptr [rbp - 0xc8]
    r14 = v5581;

    // 0x18224919a: sub r14, rdx
    r14 = v5589;

    // 0x18224919d: sub r14, rbx
    r14 = v5597;

    // 0x1822491ad: add r11, qword ptr [rbp - 0xc0]
    r11 = v2792;

    // 0x1822491b4: add r11, rbx
    r11 = v5623;

    // 0x1822491c8: add rcx, rax
    rcx = v5641;

    // 0x1822491cf: mov r15, qword ptr [rbp - 0xe8]
    r15 = v2805;

    // 0x1822491d6: mov rax, qword ptr [rbp - 0x60]
    rax = v2887;

    // 0x1822491da: sub rax, r15
    rax = t102;

    // 0x1822491e7: add rbx, rax
    rbx = t103;

    // 0x1822491f4: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3377;

    // 0x182249208: mov r9, qword ptr [rbp - 0xa8]
    r9 = v2854;

    // 0x18224920f: mov r13, r9
    r13 = v5715;

    // 0x182249212: sub r13, qword ptr [rbp - 0xb8]
    r13 = t104;

    // 0x182249219: lea rcx, [r11 + r13]
    rcx = t105;

    // 0x182249224: sub r11, r10
    r11 = v5740;

    // 0x182249227: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3087;

    // 0x18224922f: add r11, r10
    r11 = v5480;

    // 0x182249232: mov rax, qword ptr [rbp - 0x70]
    rax = v2807;

    // 0x182249236: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2994;

    // 0x18224923a: sub rcx, rax
    rcx = t106;

    // 0x182249241: mov r8, rdx
    r8 = v5756;

    // 0x18224924c: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2955;

    // 0x182249250: sub rcx, rax
    rcx = t107;

    // 0x182249253: sub rcx, r8
    rcx = v5812;

    // 0x182249256: mov r10, qword ptr [rbp - 0xd8]
    r10 = v4601;

    // 0x182249265: mov rax, qword ptr [rbp - 0x88]
    rax = v2981;

    // 0x18224926c: sub rax, r11
    rax = v5845;

    // 0x18224927a: mov rax, qword ptr [rbp - 0x98]
    rax = v3160;

    // 0x18224928c: mov rax, qword ptr [rbp - 0x28]
    rax = v3020;

    // 0x182249290: sub rax, rsi
    rax = t108;

    // 0x18224929f: add rsi, rax
    rsi = v5474;

    // 0x1822492a6: mov rax, qword ptr [rbp - 0x90]
    rax = v3033;

    // 0x1822492ad: sub rax, rsi
    rax = t109;

    // 0x1822492bb: mov r14, qword ptr [rbp - 0xd0]
    r14 = v5345;

    // 0x1822492c2: mov r8, r14
    r8 = v5967;

    // 0x1822492c5: or r8, rdx
    r8 = v5756;

    // 0x1822492c8: or r8, r10
    r8 = v5828;

    // 0x1822492e7: add rax, rcx
    rax = v5991;

    // 0x1822492f2: sub rcx, rax
    rcx = v5987;

    // 0x1822492ff: add rax, rcx
    rax = v6024;

    // 0x18224930a: or r10, rdx
    r10 = v5756;

    // 0x18224930d: sub rcx, rax
    rcx = v6016;

    // 0x18224931a: add rdx, rcx
    rdx = v6064;

    // 0x18224931d: mov rax, qword ptr [rbp - 0xe0]
    rax = v4896;

    // 0x18224932c: sub rcx, rdx
    rcx = v6056;

    // 0x182249339: add r12, rcx
    r12 = v6099;

    // 0x18224933c: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5050;

    // 0x182249344: or rsi, rax
    rsi = v6074;

    // 0x18224935b: mov rdi, rdx
    rdi = v6135;

    // 0x18224935e: mov r9, r15
    r9 = v5672;

    // 0x182249361: sub rdi, r15
    rdi = t110;

    // 0x182249364: sub rdi, rbx
    rdi = v6147;

    // 0x182249371: add rax, rdi
    rax = t111;

    // 0x182249378: add rax, rbx
    rax = v6122;

    // 0x18224937b: sub rcx, r12
    rcx = v6091;

    // 0x182249388: add rbx, rcx
    rbx = v6193;

    // 0x18224938b: mov rdi, r14
    rdi = v5967;

    // 0x182249392: sub rcx, rbx
    rcx = v6185;

    // 0x18224939f: add r14, rcx
    r14 = v6217;

    // 0x1822493a2: or r8, rsi
    r8 = v6115;

    // 0x1822493a5: mov r15, qword ptr [rbp - 0x58]
    r15 = v5543;

    // 0x1822493a9: or r8, r15
    r8 = v6234;

    // 0x1822493b0: or r15, rdi
    r15 = v6203;

    // 0x1822493b3: add r9, rax
    r9 = v6145;

    // 0x1822493bd: add rax, r9
    rax = v6254;

    // 0x1822493c0: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v2673;

    // 0x1822493c7: mov rcx, qword ptr [rbp - 8]
    rcx = v5653;

    // 0x1822493d2: mov r9, qword ptr [rbp - 0x80]
    r9 = v5830;

    // 0x1822493d6: add r9, qword ptr [rbp - 0x60]
    r9 = v5795;

    // 0x1822493da: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2807;

    // 0x1822493de: add rcx, r9
    rcx = v6318;

    // 0x1822493e1: mov rax, qword ptr [rbp - 0x78]
    rax = v5774;

    // 0x1822493e5: sub rax, r9
    rax = v6328;

    // 0x1822493ec: add rcx, rax
    rcx = v6320;

    // 0x1822493ef: add rax, r9
    rax = v6310;

    // 0x1822493f9: add rax, rcx
    rax = v6342;

    // 0x182249400: mov r9, qword ptr [rbp - 0x10]
    r9 = v5727;

    // 0x182249423: add r13, rcx
    r13 = t112;

    // 0x182249426: sub r13, r9
    r13 = v6414;

    // 0x18224942d: add r13, r9
    r13 = v6391;

    // 0x182249430: mov rax, qword ptr [rbp - 0xb8]
    rax = v2820;

    // 0x182249437: add rax, r13
    rax = v6442;

    // 0x182249441: add r13, rax
    r13 = v6444;

    // 0x182249448: mov rax, qword ptr [rbp - 0xa8]
    rax = v2854;

    // 0x18224944f: sub rax, r11
    rax = v6483;

    // 0x182249455: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5855;

    // 0x18224945c: sub rax, rcx
    rax = v6493;

    // 0x18224945f: mov r10, qword ptr [rbp - 0x130]
    r10 = v3007;

    // 0x182249466: sub r10, r11
    r10 = v6511;

    // 0x182249469: sub r10, rcx
    r10 = v6513;

    // 0x18224946c: add rcx, r11
    rcx = v5762;

    // 0x182249473: sub r10, rax
    r10 = v6521;

    // 0x182249476: add rcx, rax
    rcx = v6537;

    // 0x18224947d: add rcx, r10
    rcx = v6557;

    // 0x18224948b: mov rcx, qword ptr [rbp - 0x98]
    rcx = v5872;

    // 0x182249492: sub rdx, rcx
    rdx = v6580;

    // 0x1822494a2: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3141;

    // 0x1822494a9: sub rdx, rcx
    rdx = v6608;

    // 0x1822494ac: add rdx, qword ptr [rbp - 0x18]
    rdx = v6610;

    // 0x1822494b0: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3340;

    // 0x1822494b7: add r9, qword ptr [rbp - 0x128]
    r9 = v6626;

    // 0x1822494be: add r9, rcx
    r9 = v6628;

    // 0x1822494c5: sub rdx, rax
    rdx = v6618;

    // 0x1822494c8: add r9, rax
    r9 = v6636;

    // 0x1822494cf: add r9, rdx
    r9 = v6656;

    // 0x1822494d9: mov r9, qword ptr [rbp - 0x90]
    r9 = v5952;

    // 0x1822494e0: mov rax, qword ptr [rbp - 0x48]
    rax = v5908;

    // 0x1822494e4: add rax, r9
    rax = v6687;

    // 0x1822494e7: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5889;

    // 0x1822494eb: sub rdx, rax
    rdx = v6699;

    // 0x1822494f2: mov rcx, qword ptr [rbp - 0x138]
    rcx = v2942;

    // 0x1822494f9: mov rax, qword ptr [rbp - 0x50]
    rax = v5923;

    // 0x1822494fd: sub rcx, rax
    rcx = t113;

    // 0x182249500: add rax, r9
    rax = v6715;

    // 0x182249503: sub rcx, r9
    rcx = v6717;

    // 0x182249506: add rax, rdx
    rax = v6725;

    // 0x182249509: sub rcx, rdx
    rcx = v6733;

    // 0x182249510: add rcx, rax
    rcx = v6741;

    // 0x182249522: add r8, qword ptr [rbp - 0x100]
    r8 = v3671;

    // 0x182249541: add rax, qword ptr [rbp - 0xf0]
    rax = t114;

    // 0x182249561: add rax, qword ptr [rbp - 0x110]
    rax = v3059;

    // 0x182249568: add rax, qword ptr [rbp - 0x40]
    rax = v6838;

    // 0x18224956c: add rax, qword ptr [rbp - 0x38]
    rax = v6846;

    // 0x182249570: add rax, qword ptr [rbp - 0x20]
    rax = v6854;

    // 0x182249574: add rax, r12
    rax = v6862;

    // 0x182249577: add rax, rbx
    rax = v6870;

    // 0x18224957a: add rax, r14
    rax = v6878;

    // 0x18224958e: mov r12, rdi
    r12 = v6282;

    // 0x182249598: pop rbp
    rbp = v2057;

    // 0x182224fcf: mov rsp, r12
    rsp = v6912;

    // 0x18221a20d: mov rbx, qword ptr [rsp + 0x10]
    rbx = v6274;

    // 0x18221a212: mov r12, qword ptr [rsp + 0x18]
    r12 = 0x600000000400;

    // 0x18221a217: movups xmm7, xmmword ptr [rsp + 0x20]
    zmm7 = 0x0;

    // 0x18221a21c: mov r15, qword ptr [rsp + 0x30]
    r15 = v2055;

    // 0x18221a221: mov rdx, qword ptr [rsp + 0x38]
    rdx = v6370;

    // 0x18221a226: mov r13, qword ptr [rsp + 0x40]
    r13 = v2053;

    // 0x18221a22b: movups xmm0, xmmword ptr [rsp + 0x48]
    zmm0 = 0x0;

    // 0x18221a230: mov r14, qword ptr [rsp + 0x58]
    r14 = v6464;

    // 0x18221a235: movups xmm14, xmmword ptr [rsp + 0x60]
    zmm14 = 0x0;

    // 0x18221a23b: mov r8, qword ptr [rsp + 0x70]
    r8 = v6561;

    // 0x18221a240: movups xmm6, xmmword ptr [rsp + 0x78]
    zmm6 = 0x0;

    // 0x18221a245: movups xmm12, xmmword ptr [rsp + 0x88]
    zmm12 = 0x0;

    // 0x18221a256: movups xmm8, xmmword ptr [rsp + 0xa0]
    zmm8 = 0x0;

    // 0x18221a25f: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x18221a268: movups xmm9, xmmword ptr [rsp + 0xc0]
    zmm9 = 0x0;

    // 0x18221a271: movups xmm11, xmmword ptr [rsp + 0xd0]
    zmm11 = 0x0;

    // 0x18221a27a: mov rdi, qword ptr [rsp + 0xe0]
    rdi = v2059;

    // 0x18221a282: movups xmm15, xmmword ptr [rsp + 0xe8]
    zmm15 = 0x0;

    // 0x18221a28b: movups xmm5, xmmword ptr [rsp + 0xf8]
    zmm5 = 0x0;

    // 0x18221a293: movups xmm3, xmmword ptr [rsp + 0x108]
    zmm3 = 0x0;

    // 0x18221a2a3: mov rsi, qword ptr [rsp + 0x120]
    rsi = v2058;

    // 0x18221a2ab: movups xmm10, xmmword ptr [rsp + 0x128]
    zmm10 = 0x0;

    // 0x18221a2b4: mov rbp, qword ptr [rsp + 0x138]
    rbp = v2057;

    // 0x18221a2bc: movups xmm4, xmmword ptr [rsp + 0x140]
    zmm4 = 0x0;

    // 0x18221a2c4: movups xmm2, xmmword ptr [rsp + 0x158]
    zmm2 = 0x0;

    // 0x18221a2cc: mov rcx, qword ptr [rsp + 0x168]
    rcx = v6668;

    // 0x18221a2d4: mov r9, qword ptr [rsp + 0x170]
    r9 = v6761;

    // 0x18221a2dc: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x18221a2e4: mov rax, qword ptr [rsp + 0x190]
    rax = v6784;

    // 0x18005c624: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18005c625: mov r10, rcx
    r10 = v6994;

    // 0x18005c632: mov rsi, rdx
    rsi = v6948;

    // 0x18005c639: mov rax, rsi
    rax = v7060;

    // 0x18005c640: mov rcx, rsi
    rcx = v7060;

    // 0x18005c66c: xor rcx, rdx
    rcx = 0x8b49c41cd1dd4635;

    // 0x18005c68c: xor rsi, rax
    rsi = 0xeb31db55338c69c6;

    // 0x18005c68f: mov r11, rcx
    r11 = v7115;

    // 0x18005c697: mov rax, r11
    rax = v7145;

    // 0x18005c69d: div r8
    rax = 0xffffffffffffffff;
    rdx = 0x1601cd75a14229bf;

    // 0x18221a000: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fee4f = t115;
    *(uint8_t*)0x7fff001fee4e = t116;
    *(uint8_t*)0x7fff001fee4d = t117;
    *(uint8_t*)0x7fff001fee4c = t118;
    *(uint8_t*)0x7fff001fee4b = t119;
    *(uint8_t*)0x7fff001fee4a = t120;
    *(uint8_t*)0x7fff001fee49 = t121;
    *(uint64_t*)0x7fff001fee48 = v2056;

    // 0x18221a005: mov qword ptr [rsp + 0x18], r12
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x60;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x4;
    *(uint64_t*)0x7fff001fee50 = 0x600000000400;

    // 0x18221a00a: movups xmmword ptr [rsp + 0x20], xmm7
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

    // 0x18221a00f: mov qword ptr [rsp + 0x30], r15
    *(uint8_t*)0x7fff001fee6f = t122;
    *(uint8_t*)0x7fff001fee6e = t123;
    *(uint8_t*)0x7fff001fee6d = t124;
    *(uint8_t*)0x7fff001fee6c = t125;
    *(uint8_t*)0x7fff001fee6b = t126;
    *(uint8_t*)0x7fff001fee6a = t127;
    *(uint8_t*)0x7fff001fee69 = t128;
    *(uint64_t*)0x7fff001fee68 = v2055;

    // 0x18221a014: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fee77 = t129;
    *(uint8_t*)0x7fff001fee76 = t130;
    *(uint8_t*)0x7fff001fee75 = t131;
    *(uint8_t*)0x7fff001fee74 = t132;
    *(uint8_t*)0x7fff001fee73 = t133;
    *(uint8_t*)0x7fff001fee72 = t134;
    *(uint8_t*)0x7fff001fee71 = t135;
    *(uint64_t*)0x7fff001fee70 = v2049;

    // 0x18221a019: mov qword ptr [rsp + 0x40], r13
    *(uint8_t*)0x7fff001fee7f = t136;
    *(uint8_t*)0x7fff001fee7e = t137;
    *(uint8_t*)0x7fff001fee7d = t138;
    *(uint8_t*)0x7fff001fee7c = t139;
    *(uint8_t*)0x7fff001fee7b = t140;
    *(uint8_t*)0x7fff001fee7a = t141;
    *(uint8_t*)0x7fff001fee79 = t142;
    *(uint64_t*)0x7fff001fee78 = v2053;

    // 0x18221a01e: movups xmmword ptr [rsp + 0x48], xmm0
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

    // 0x18221a023: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t143;
    *(uint8_t*)0x7fff001fee96 = t144;
    *(uint8_t*)0x7fff001fee95 = t145;
    *(uint8_t*)0x7fff001fee94 = t146;
    *(uint8_t*)0x7fff001fee93 = t147;
    *(uint8_t*)0x7fff001fee92 = t148;
    *(uint8_t*)0x7fff001fee91 = t149;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x18221a028: movups xmmword ptr [rsp + 0x60], xmm14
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

    // 0x18221a02e: mov qword ptr [rsp + 0x70], r8
    *(uint8_t*)0x7fff001feeaf = t150;
    *(uint8_t*)0x7fff001feeae = t151;
    *(uint8_t*)0x7fff001feead = t152;
    *(uint8_t*)0x7fff001feeac = t153;
    *(uint8_t*)0x7fff001feeab = t154;
    *(uint8_t*)0x7fff001feeaa = t155;
    *(uint8_t*)0x7fff001feea9 = t156;
    *(uint64_t*)0x7fff001feea8 = v2050;

    // 0x18221a033: movups xmmword ptr [rsp + 0x78], xmm6
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint8_t*)0x7fff001feeb8 = 0x0;
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint128_t*)0x7fff001feeb0 = 0x0;

    // 0x18221a038: movups xmmword ptr [rsp + 0x88], xmm12
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint8_t*)0x7fff001feec8 = 0x0;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x18221a041: mov qword ptr [rsp + 0x98], r10
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = 0x0;

    // 0x18221a049: movups xmmword ptr [rsp + 0xa0], xmm8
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

    // 0x18221a052: movups xmmword ptr [rsp + 0xb0], xmm13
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

    // 0x18221a05b: movups xmmword ptr [rsp + 0xc0], xmm9
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001fef00 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x18221a064: movups xmmword ptr [rsp + 0xd0], xmm11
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

    // 0x18221a06d: mov qword ptr [rsp + 0xe0], rdi
    *(uint8_t*)0x7fff001fef1f = t157;
    *(uint8_t*)0x7fff001fef1e = t158;
    *(uint8_t*)0x7fff001fef1d = t159;
    *(uint8_t*)0x7fff001fef1c = t160;
    *(uint8_t*)0x7fff001fef1b = t161;
    *(uint8_t*)0x7fff001fef1a = t162;
    *(uint8_t*)0x7fff001fef19 = t163;
    *(uint64_t*)0x7fff001fef18 = v2059;

    // 0x18221a075: movups xmmword ptr [rsp + 0xe8], xmm15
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

    // 0x18221a07e: movups xmmword ptr [rsp + 0xf8], xmm5
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint8_t*)0x7fff001fef38 = 0x0;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint128_t*)0x7fff001fef30 = 0x0;

    // 0x18221a086: movups xmmword ptr [rsp + 0x108], xmm3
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

    // 0x18221a08e: mov qword ptr [rsp + 0x118], r11
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint64_t*)0x7fff001fef50 = 0x0;

    // 0x18221a096: mov qword ptr [rsp + 0x120], rsi
    *(uint8_t*)0x7fff001fef5f = t164;
    *(uint8_t*)0x7fff001fef5e = t165;
    *(uint8_t*)0x7fff001fef5d = t166;
    *(uint8_t*)0x7fff001fef5c = t167;
    *(uint8_t*)0x7fff001fef5b = t168;
    *(uint8_t*)0x7fff001fef5a = t169;
    *(uint8_t*)0x7fff001fef59 = t170;
    *(uint64_t*)0x7fff001fef58 = v2058;

    // 0x18221a09e: movups xmmword ptr [rsp + 0x128], xmm10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef68 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x18221a0a7: mov qword ptr [rsp + 0x138], rbp
    *(uint8_t*)0x7fff001fef77 = t171;
    *(uint8_t*)0x7fff001fef76 = t172;
    *(uint8_t*)0x7fff001fef75 = t173;
    *(uint8_t*)0x7fff001fef74 = t174;
    *(uint8_t*)0x7fff001fef73 = t175;
    *(uint8_t*)0x7fff001fef72 = t176;
    *(uint8_t*)0x7fff001fef71 = t177;
    *(uint64_t*)0x7fff001fef70 = v2057;

    // 0x18221a0af: movups xmmword ptr [rsp + 0x140], xmm4
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef80 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;

    // 0x18221a0c0: mov qword ptr [rsp + 0x158], rax
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x7f;
    *(uint8_t*)0x7fff001fef8c = 0xff;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x1f;
    *(uint8_t*)0x7fff001fef89 = 0xf0;
    *(uint64_t*)0x7fff001fef88 = v2484;

    // 0x18221a0c9: movups xmmword ptr [rsp + 0x158], xmm2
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

    // 0x18221a0d1: mov qword ptr [rsp + 0x168], rcx
    *(uint8_t*)0x7fff001fefa7 = t178;
    *(uint8_t*)0x7fff001fefa6 = t179;
    *(uint8_t*)0x7fff001fefa5 = t180;
    *(uint8_t*)0x7fff001fefa4 = t181;
    *(uint8_t*)0x7fff001fefa3 = t182;
    *(uint8_t*)0x7fff001fefa2 = t183;
    *(uint8_t*)0x7fff001fefa1 = t184;
    *(uint64_t*)0x7fff001fefa0 = v2048;

    // 0x18221a0d9: mov qword ptr [rsp + 0x170], r9
    *(uint8_t*)0x7fff001fefaf = t185;
    *(uint8_t*)0x7fff001fefae = t186;
    *(uint8_t*)0x7fff001fefad = t187;
    *(uint8_t*)0x7fff001fefac = t188;
    *(uint8_t*)0x7fff001fefab = t189;
    *(uint8_t*)0x7fff001fefaa = t190;
    *(uint8_t*)0x7fff001fefa9 = t191;
    *(uint64_t*)0x7fff001fefa8 = v2051;

    // 0x18221a0e1: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb8 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x18221a0e9: push rax
    *(uint64_t*)0x7fff001fee30 = v2497;

    // 0x18221a0ec: mov qword ptr [rsp + 0x190], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v2584;

    // 0x18221a0f5: mov qword ptr [rsp + 0x190], rax
    *(uint64_t*)0x7fff001fefc8 = v2598;

    // 0x18221a108: push rax
    *(uint64_t*)0x7fff001fee28 = v2598;

    // 0x18221a109: push rbx
    *(uint8_t*)0x7fff001fee27 = t115;
    *(uint8_t*)0x7fff001fee26 = t116;
    *(uint8_t*)0x7fff001fee25 = t117;
    *(uint8_t*)0x7fff001fee24 = t118;
    *(uint8_t*)0x7fff001fee23 = t119;
    *(uint8_t*)0x7fff001fee22 = t120;
    *(uint8_t*)0x7fff001fee21 = t121;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x18221a11a: mov qword ptr [rsp + 0x1b0], rbx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x1;
    *(uint8_t*)0x7fff001fefd3 = 0x7f;
    *(uint8_t*)0x7fff001fefd2 = 0xff;
    *(uint8_t*)0x7fff001fefd1 = 0xbd;
    *(uint64_t*)0x7fff001fefd0 = v2652;

    // 0x182221c41: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1800c13b6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1800c13c7: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18224881c: push rbp
    *(uint8_t*)0x7fff001fee37 = t171;
    *(uint8_t*)0x7fff001fee36 = t172;
    *(uint8_t*)0x7fff001fee35 = t173;
    *(uint8_t*)0x7fff001fee34 = t174;
    *(uint8_t*)0x7fff001fee33 = t175;
    *(uint8_t*)0x7fff001fee32 = t176;
    *(uint8_t*)0x7fff001fee31 = t177;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18224882b: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0xc5;
    *(uint8_t*)0x7fff001fed76 = 0xe4;
    *(uint8_t*)0x7fff001fed75 = 0xb4;
    *(uint8_t*)0x7fff001fed74 = 0x8;
    *(uint8_t*)0x7fff001fed73 = 0x17;
    *(uint8_t*)0x7fff001fed72 = 0xa8;
    *(uint8_t*)0x7fff001fed71 = 0xae;
    *(uint64_t*)0x7fff001fed70 = v2792;

    // 0x18224883c: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x60;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x4;
    *(uint64_t*)0x7fff001fedc0 = v2807;

    // 0x182248845: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t192;
    *(uint8_t*)0x7fff001fed7e = t193;
    *(uint8_t*)0x7fff001fed7d = t194;
    *(uint8_t*)0x7fff001fed7c = t195;
    *(uint8_t*)0x7fff001fed7b = t196;
    *(uint8_t*)0x7fff001fed7a = t197;
    *(uint8_t*)0x7fff001fed79 = t198;
    *(uint64_t*)0x7fff001fed78 = v2820;

    // 0x182248860: cmp r10, rax
    *(bytes<0>*)<sym> = 0xb2841dbcbdc566ce;

    // 0x18224886f: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xf0;
    *(uint64_t*)0x7fff001fed88 = v2854;

    // 0x18224889a: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v2887;

    // 0x1822488c3: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = t199;
    *(uint8_t*)0x7fff001fecfe = t200;
    *(uint8_t*)0x7fff001fecfd = t201;
    *(uint8_t*)0x7fff001fecfc = t202;
    *(uint8_t*)0x7fff001fecfb = t203;
    *(uint8_t*)0x7fff001fecfa = t204;
    *(uint8_t*)0x7fff001fecf9 = t205;
    *(uint64_t*)0x7fff001fecf8 = v2942;

    // 0x1822488cf: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t206;
    *(uint8_t*)0x7fff001fedb6 = t207;
    *(uint8_t*)0x7fff001fedb5 = t208;
    *(uint8_t*)0x7fff001fedb4 = t209;
    *(uint8_t*)0x7fff001fedb3 = t210;
    *(uint8_t*)0x7fff001fedb2 = t211;
    *(uint8_t*)0x7fff001fedb1 = t212;
    *(uint64_t*)0x7fff001fedb0 = v2955;

    // 0x1822488d8: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t213;
    *(uint8_t*)0x7fff001fee1e = t214;
    *(uint8_t*)0x7fff001fee1d = t215;
    *(uint8_t*)0x7fff001fee1c = t216;
    *(uint8_t*)0x7fff001fee1b = t217;
    *(uint8_t*)0x7fff001fee1a = t218;
    *(uint8_t*)0x7fff001fee19 = t219;
    *(uint64_t*)0x7fff001fee18 = v2968;

    // 0x1822488e1: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t220;
    *(uint8_t*)0x7fff001fedae = t221;
    *(uint8_t*)0x7fff001fedad = t222;
    *(uint8_t*)0x7fff001fedac = t223;
    *(uint8_t*)0x7fff001fedab = t224;
    *(uint8_t*)0x7fff001fedaa = t225;
    *(uint8_t*)0x7fff001feda9 = t226;
    *(uint64_t*)0x7fff001feda8 = v2981;

    // 0x1822488f0: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = t227;
    *(uint8_t*)0x7fff001fedbe = t228;
    *(uint8_t*)0x7fff001fedbd = t229;
    *(uint8_t*)0x7fff001fedbc = t230;
    *(uint8_t*)0x7fff001fedbb = t231;
    *(uint8_t*)0x7fff001fedba = t232;
    *(uint8_t*)0x7fff001fedb9 = t233;
    *(uint64_t*)0x7fff001fedb8 = v2994;

    // 0x1822488fc: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = t234;
    *(uint8_t*)0x7fff001fed06 = t235;
    *(uint8_t*)0x7fff001fed05 = t236;
    *(uint8_t*)0x7fff001fed04 = t237;
    *(uint8_t*)0x7fff001fed03 = t238;
    *(uint8_t*)0x7fff001fed02 = t239;
    *(uint8_t*)0x7fff001fed01 = t240;
    *(uint64_t*)0x7fff001fed00 = v3007;

    // 0x18224890b: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t241;
    *(uint8_t*)0x7fff001fee0e = t242;
    *(uint8_t*)0x7fff001fee0d = t243;
    *(uint8_t*)0x7fff001fee0c = t244;
    *(uint8_t*)0x7fff001fee0b = t245;
    *(uint8_t*)0x7fff001fee0a = t246;
    *(uint8_t*)0x7fff001fee09 = t247;
    *(uint64_t*)0x7fff001fee08 = v3020;

    // 0x182248917: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t248;
    *(uint8_t*)0x7fff001feda6 = t249;
    *(uint8_t*)0x7fff001feda5 = t250;
    *(uint8_t*)0x7fff001feda4 = t251;
    *(uint8_t*)0x7fff001feda3 = t252;
    *(uint8_t*)0x7fff001feda2 = t253;
    *(uint8_t*)0x7fff001feda1 = t254;
    *(uint64_t*)0x7fff001feda0 = v3033;

    // 0x182248926: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v3046;

    // 0x18224895a: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3087;

    // 0x182248962: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3105;

    // 0x18224896c: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = 0x35;
    *(uint8_t*)0x7fff001fed1e = 0xd1;
    *(uint8_t*)0x7fff001fed1d = 0x72;
    *(uint8_t*)0x7fff001fed1c = 0xda;
    *(uint8_t*)0x7fff001fed1b = 0x12;
    *(uint8_t*)0x7fff001fed1a = 0xa3;
    *(uint8_t*)0x7fff001fed19 = 0x79;
    *(uint64_t*)0x7fff001fed18 = v3120;

    // 0x182248980: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0xff;
    *(uint8_t*)0x7fff001fed16 = 0xff;
    *(uint8_t*)0x7fff001fed15 = 0xff;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0xcd;
    *(uint8_t*)0x7fff001fed12 = 0xe4;
    *(uint8_t*)0x7fff001fed11 = 0xa1;
    *(uint64_t*)0x7fff001fed10 = v3141;

    // 0x18224898a: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = t255;
    *(uint8_t*)0x7fff001fed9e = t256;
    *(uint8_t*)0x7fff001fed9d = t257;
    *(uint8_t*)0x7fff001fed9c = t258;
    *(uint8_t*)0x7fff001fed9b = t259;
    *(uint8_t*)0x7fff001fed9a = t260;
    *(uint8_t*)0x7fff001fed99 = t261;
    *(uint64_t*)0x7fff001fed98 = v3160;

    // 0x182248995: cmp r8, rdi
    *(bytes<0>*)<sym> = v3078;

    // 0x1822489c9: mov qword ptr [rdx + rax], rdi
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x82;
    *(uint8_t*)0x1a = 0x1d;
    *(uint8_t*)0x19 = 0x3b;
    *(uint64_t*)0x18 = v3235;

    // 0x182248a21: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x32;
    *(uint8_t*)0x7fff001fed82 = 0x1b;
    *(uint8_t*)0x7fff001fed81 = 0x5e;
    *(uint64_t*)0x7fff001fed80 = v3340;

    // 0x182248a58: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = t262;
    *(uint8_t*)0x7fff001fed4e = t263;
    *(uint8_t*)0x7fff001fed4d = t264;
    *(uint8_t*)0x7fff001fed4c = t265;
    *(uint8_t*)0x7fff001fed4b = t266;
    *(uint8_t*)0x7fff001fed4a = t267;
    *(uint8_t*)0x7fff001fed49 = t268;
    *(uint64_t*)0x7fff001fed48 = v2805;

    // 0x182248a77: cmp r11, r8
    *(bytes<0>*)<sym> = 0x8248ffa80355ad80;

    // 0x182248a7e: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v3443;

    // 0x182248ab3: cmp r11, rdi
    *(bytes<0>*)<sym> = 0x4092d8c12ac289ec;

    // 0x182248aba: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v3512;

    // 0x182248abe: mov qword ptr [rcx + rbx], rdx
    *(uint8_t*)0x7 = 0x65;
    *(uint8_t*)0x6 = 0x1d;
    *(uint8_t*)0x5 = 0x14;
    *(uint8_t*)0x4 = 0x82;
    *(uint8_t*)0x3 = 0xa4;
    *(uint8_t*)0x2 = 0xae;
    *(uint8_t*)0x1 = 0x53;
    *(uint64_t*)0x0 = v3279;

    // 0x182248ae2: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x7f;
    *(uint8_t*)0x7fff001fed22 = 0xff;
    *(uint8_t*)0x7fff001fed21 = 0xbd;
    *(uint64_t*)0x7fff001fed20 = v3059;

    // 0x182248af6: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v3602;

    // 0x182248b1e: mov qword ptr [rbp - 0x108], r13
    *(uint8_t*)0x7fff001fed2f = t269;
    *(uint8_t*)0x7fff001fed2e = t270;
    *(uint8_t*)0x7fff001fed2d = t271;
    *(uint8_t*)0x7fff001fed2c = t272;
    *(uint8_t*)0x7fff001fed2b = t273;
    *(uint8_t*)0x7fff001fed2a = t274;
    *(uint8_t*)0x7fff001fed29 = t275;
    *(uint64_t*)0x7fff001fed28 = v3650;

    // 0x182248b32: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = t276;
    *(uint8_t*)0x7fff001fed36 = t277;
    *(uint8_t*)0x7fff001fed35 = t278;
    *(uint8_t*)0x7fff001fed34 = t279;
    *(uint8_t*)0x7fff001fed33 = t280;
    *(uint8_t*)0x7fff001fed32 = t281;
    *(uint8_t*)0x7fff001fed31 = t282;
    *(uint64_t*)0x7fff001fed30 = v3671;

    // 0x182248b4a: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3704;

    // 0x182248b58: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0x32;
    *(uint8_t*)0x7fff001fedce = 0xa5;
    *(uint8_t*)0x7fff001fedcd = 0x5a;
    *(uint8_t*)0x7fff001fedcc = 0xb6;
    *(uint8_t*)0x7fff001fedcb = 0x44;
    *(uint8_t*)0x7fff001fedca = 0x87;
    *(uint8_t*)0x7fff001fedc9 = 0x1c;
    *(uint64_t*)0x7fff001fedc8 = v3377;

    // 0x182248b79: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t283;
    *(uint8_t*)0x7fff001fedee = t284;
    *(uint8_t*)0x7fff001feded = t285;
    *(uint8_t*)0x7fff001fedec = t286;
    *(uint8_t*)0x7fff001fedeb = t287;
    *(uint8_t*)0x7fff001fedea = t288;
    *(uint8_t*)0x7fff001fede9 = t289;
    *(uint64_t*)0x7fff001fede8 = v3769;

    // 0x182248c8e: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = t290;
    *(uint8_t*)0x7fff001fedfe = t291;
    *(uint8_t*)0x7fff001fedfd = t292;
    *(uint8_t*)0x7fff001fedfc = t293;
    *(uint8_t*)0x7fff001fedfb = t294;
    *(uint8_t*)0x7fff001fedfa = t295;
    *(uint8_t*)0x7fff001fedf9 = t296;
    *(uint64_t*)0x7fff001fedf8 = v4086;

    // 0x182248c97: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v4105;

    // 0x182248cbe: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xee;
    *(uint64_t*)0x7fff001fed38 = v2673;

    // 0x182248ce0: mov qword ptr [rcx + rax], r9
    *(uint8_t*)0x1821d3bb7 = 0x0;
    *(uint8_t*)0x1821d3bb6 = 0x0;
    *(uint8_t*)0x1821d3bb5 = 0x0;
    *(uint8_t*)0x1821d3bb4 = 0x0;
    *(uint8_t*)0x1821d3bb3 = 0x32;
    *(uint8_t*)0x1821d3bb2 = 0x1b;
    *(uint8_t*)0x1821d3bb1 = 0x5e;
    *(uint64_t*)0x1821d3bb0 = v4189;

    // 0x182248cfa: cmp r12, rax
    *(bytes<0>*)<sym> = 0x54805b90cb4e688e;

    // 0x182248d2f: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4283;

    // 0x182248e10: cmp r12, rcx
    *(bytes<0>*)<sym> = t297;

    // 0x182248e46: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4601;

    // 0x182248e57: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = t298;
    *(uint8_t*)0x7fff001fed46 = t299;
    *(uint8_t*)0x7fff001fed45 = t300;
    *(uint8_t*)0x7fff001fed44 = t301;
    *(uint8_t*)0x7fff001fed43 = t302;
    *(uint8_t*)0x7fff001fed42 = t303;
    *(uint8_t*)0x7fff001fed41 = t304;
    *(uint64_t*)0x7fff001fed40 = v4630;

    // 0x182248f3d: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4896;

    // 0x182248f8f: cmp r11, rcx
    *(bytes<0>*)<sym> = t305;

    // 0x182248fc0: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5050;

    // 0x182248fd4: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4913;

    // 0x1822490b6: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5345;

    // 0x1822490ff: mov qword ptr [rcx + r14], rsi
    *(uint8_t*)0x1821d3bbf = t306;
    *(uint8_t*)0x1821d3bbe = t307;
    *(uint8_t*)0x1821d3bbd = t308;
    *(uint8_t*)0x1821d3bbc = t309;
    *(uint8_t*)0x1821d3bbb = t310;
    *(uint8_t*)0x1821d3bba = t311;
    *(uint8_t*)0x1821d3bb9 = t312;
    *(uint64_t*)0x1821d3bb8 = v5415;

    // 0x18224911d: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xb0d8b82af690bc42;

    // 0x18224914c: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5486;

    // 0x182249182: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5543;

    // 0x1822491cb: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x93;
    *(uint8_t*)0x7fff001fee2e = 0x7b;
    *(uint8_t*)0x7fff001fee2d = 0x98;
    *(uint8_t*)0x7fff001fee2c = 0xd2;
    *(uint8_t*)0x7fff001fee2b = 0x53;
    *(uint8_t*)0x7fff001fee2a = 0x92;
    *(uint8_t*)0x7fff001fee29 = 0x24;
    *(uint64_t*)0x7fff001fee28 = v5653;

    // 0x18224921d: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t313;
    *(uint8_t*)0x7fff001fee26 = t314;
    *(uint8_t*)0x7fff001fee25 = t315;
    *(uint8_t*)0x7fff001fee24 = t316;
    *(uint8_t*)0x7fff001fee23 = t317;
    *(uint8_t*)0x7fff001fee22 = t318;
    *(uint8_t*)0x7fff001fee21 = t319;
    *(uint64_t*)0x7fff001fee20 = v5727;

    // 0x18224923d: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t320;
    *(uint8_t*)0x7fff001fedbe = t321;
    *(uint8_t*)0x7fff001fedbd = t322;
    *(uint8_t*)0x7fff001fedbc = t323;
    *(uint8_t*)0x7fff001fedbb = t324;
    *(uint8_t*)0x7fff001fedba = t325;
    *(uint8_t*)0x7fff001fedb9 = t326;
    *(uint64_t*)0x7fff001fedb8 = v5774;

    // 0x182249248: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5795;

    // 0x182249261: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5830;

    // 0x182249273: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5855;

    // 0x182249285: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5872;

    // 0x182249293: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t327;
    *(uint8_t*)0x7fff001fee0e = t328;
    *(uint8_t*)0x7fff001fee0d = t329;
    *(uint8_t*)0x7fff001fee0c = t330;
    *(uint8_t*)0x7fff001fee0b = t331;
    *(uint8_t*)0x7fff001fee0a = t332;
    *(uint8_t*)0x7fff001fee09 = t333;
    *(uint64_t*)0x7fff001fee08 = v5889;

    // 0x18224929b: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5908;

    // 0x1822492a2: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x65;
    *(uint8_t*)0x7fff001fede6 = 0x1d;
    *(uint8_t*)0x7fff001fede5 = 0x14;
    *(uint8_t*)0x7fff001fede4 = 0x82;
    *(uint8_t*)0x7fff001fede3 = 0xa4;
    *(uint8_t*)0x7fff001fede2 = 0xae;
    *(uint8_t*)0x7fff001fede1 = 0x53;
    *(uint64_t*)0x7fff001fede0 = v5923;

    // 0x1822492b4: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5952;

    // 0x1822492ee: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6001;

    // 0x182249306: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6034;

    // 0x182249328: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6076;

    // 0x1822493cb: mov qword ptr [rdi], rcx
    *(uint8_t*)0x7fff001fee47 = 0x93;
    *(uint8_t*)0x7fff001fee46 = 0x7b;
    *(uint8_t*)0x7fff001fee45 = 0x98;
    *(uint8_t*)0x7fff001fee44 = 0xd2;
    *(uint8_t*)0x7fff001fee43 = 0x53;
    *(uint8_t*)0x7fff001fee42 = 0x92;
    *(uint8_t*)0x7fff001fee41 = 0x24;
    *(uint64_t*)0x7fff001fee40 = v6284;

    // 0x1822493ce: mov qword ptr [rdi + 8], rax
    *(uint8_t*)0x7fff001fee4f = t334;
    *(uint8_t*)0x7fff001fee4e = t335;
    *(uint8_t*)0x7fff001fee4d = t336;
    *(uint8_t*)0x7fff001fee4c = t337;
    *(uint8_t*)0x7fff001fee4b = t338;
    *(uint8_t*)0x7fff001fee4a = t339;
    *(uint8_t*)0x7fff001fee49 = t340;
    *(uint64_t*)0x7fff001fee48 = v6274;

    // 0x1822493fc: mov qword ptr [rdi + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x60;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x4;
    *(uint64_t*)0x7fff001fee70 = v6370;

    // 0x182249444: mov qword ptr [rdi + 0x50], r13
    *(uint8_t*)0x7fff001fee97 = t341;
    *(uint8_t*)0x7fff001fee96 = t342;
    *(uint8_t*)0x7fff001fee95 = t343;
    *(uint8_t*)0x7fff001fee94 = t344;
    *(uint8_t*)0x7fff001fee93 = t345;
    *(uint8_t*)0x7fff001fee92 = t346;
    *(uint8_t*)0x7fff001fee91 = t347;
    *(uint64_t*)0x7fff001fee90 = v6464;

    // 0x182249480: mov qword ptr [rdi + 0x68], rcx
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v6561;

    // 0x1822494d2: mov qword ptr [rdi + 0x160], r9
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x32;
    *(uint8_t*)0x7fff001fefa2 = 0x1b;
    *(uint8_t*)0x7fff001fefa1 = 0x5e;
    *(uint64_t*)0x7fff001fefa0 = v6668;

    // 0x182249513: mov qword ptr [rdi + 0x168], rcx
    *(uint8_t*)0x7fff001fefaf = 0x65;
    *(uint8_t*)0x7fff001fefae = 0x1d;
    *(uint8_t*)0x7fff001fefad = 0x14;
    *(uint8_t*)0x7fff001fefac = 0x82;
    *(uint8_t*)0x7fff001fefab = 0xa4;
    *(uint8_t*)0x7fff001fefaa = 0xae;
    *(uint8_t*)0x7fff001fefa9 = 0x53;
    *(uint64_t*)0x7fff001fefa8 = v6761;

    // 0x182249529: mov qword ptr [rdi + 0x188], r8
    *(uint8_t*)0x7fff001fefcf = t348;
    *(uint8_t*)0x7fff001fefce = t349;
    *(uint8_t*)0x7fff001fefcd = t350;
    *(uint8_t*)0x7fff001fefcc = t351;
    *(uint8_t*)0x7fff001fefcb = t352;
    *(uint8_t*)0x7fff001fefca = t353;
    *(uint8_t*)0x7fff001fefc9 = t354;
    *(uint64_t*)0x7fff001fefc8 = v6784;

    // 0x182249548: mov qword ptr [rdi + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t355;
    *(uint8_t*)0x7fff001fefde = t356;
    *(uint8_t*)0x7fff001fefdd = t357;
    *(uint8_t*)0x7fff001fefdc = t358;
    *(uint8_t*)0x7fff001fefdb = t359;
    *(uint8_t*)0x7fff001fefda = t360;
    *(uint8_t*)0x7fff001fefd9 = t361;
    *(uint64_t*)0x7fff001fefd8 = v6813;

    // 0x182224fd2: call 0x18221a20d
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x82;
    *(uint8_t*)0x7fff001fee3a = 0x22;
    *(uint8_t*)0x7fff001fee39 = 0x4f;
    *(uint64_t*)0x7fff001fee38 = 0x182224fd7;

    // 0x182224fdf: call 0x18005c622
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x82;
    *(uint8_t*)0x7fff001feffa = 0x22;
    *(uint8_t*)0x7fff001feff9 = 0x4f;
    *(uint64_t*)0x7fff001feff8 = 0x182224fe4;

    // 0x18005c622: push rsi
    *(uint8_t*)0x7fff001feff7 = t362;
    *(uint8_t*)0x7fff001feff6 = t363;
    *(uint8_t*)0x7fff001feff5 = t364;
    *(uint8_t*)0x7fff001feff4 = t365;
    *(uint8_t*)0x7fff001feff3 = t366;
    *(uint8_t*)0x7fff001feff2 = t367;
    *(uint8_t*)0x7fff001feff1 = t368;
    *(uint64_t*)0x7fff001feff0 = v6984;

    // 0x18005c623: push rdi
    *(uint8_t*)0x7fff001fefef = t369;
    *(uint8_t*)0x7fff001fefee = t370;
    *(uint8_t*)0x7fff001fefed = t371;
    *(uint8_t*)0x7fff001fefec = t372;
    *(uint8_t*)0x7fff001fefeb = t373;
    *(uint8_t*)0x7fff001fefea = t374;
    *(uint8_t*)0x7fff001fefe9 = t375;
    *(uint64_t*)0x7fff001fefe8 = v6974;

    // 0x18005c624: push rbx
    *(uint8_t*)0x7fff001fefe7 = t376;
    *(uint8_t*)0x7fff001fefe6 = t377;
    *(uint8_t*)0x7fff001fefe5 = t378;
    *(uint8_t*)0x7fff001fefe4 = t379;
    *(uint8_t*)0x7fff001fefe3 = t380;
    *(uint8_t*)0x7fff001fefe2 = t381;
    *(uint8_t*)0x7fff001fefe1 = t382;
    *(uint64_t*)0x7fff001fefe0 = v6940;

    // 0x18005c66f: test r9, r9
    *(bytes<0>*)<sym> = v6996;

    // 0x18005c692: test r9, rcx
    *(bytes<0>*)<sym> = 0x1090400808c4234;
```
