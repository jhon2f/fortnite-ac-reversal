# Devirtualized pseudocode — chain bdll_18040c2bb

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18040c2bb` |
| seed | `0xc7823a51fe30a782` |
| insns_emulated | `1039` |
| expected_insns | `8537` |
| halt_reason | `cpu_fault=3 (disasm='cvtsi2ss xmm0, rax' va=0x1803ff599)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803ff599` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 916 |
| raw mem_writes | 1125 |
| stmts after lifting | 2041 |
| constant-only writes before fold | 1326 |
| constant-only writes after fold  | 1326 |
| byte-stores coalesced | 110 |
| stmts killed by DCE | 687 |
| CSE duplicate RHS avoided | 9 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0x1
   rcx = 0x1803ff589
   rdx = 0xec8fdcb78af7ae35
   r12 = 0x7fff001fee40
   r13 = 0x0
   rsp = 0x7fff001fee38
   rip = 0x1803ff599
```

## CSE common sub-expressions

```
    t1 = (v2887 - v2885)
    t2 = (v2878 + v2889)
    t3 = (v2905 + v2897)
    t4 = (v3236 + v2889)
    t5 = (v3251 + v3243)
    t6 = (v3269 + v2889)
    t7 = (v3295 + v3287)
    t8 = (v3480 >> 0x22)
    t9 = (v2807 + v3489)
   t10 = (v3491 & v3493)
   t11 = zext<?>(v3510)
   t12 = (v3511 << 0x22)
   t13 = (v3495 - v2885)
   t14 = (v3526 + v3519)
   t15 = (v3544 + v2889)
   t16 = (v2885 + v3559)
   t17 = (v3551 - v3559)
   t18 = (v3579 + v3571)
   t19 = (v4375 ^ v4373)
   t20 = (v4377 * v4373)
   t21 = (v4388 >> 0x3c)
   t22 = (v4397 >> 0x20)
   t23 = (v4399 >> (zext<64>(extract<7:0>(v4390)) & 0x3f))
   t24 = (v4406 ^ v4384)
   t25 = (v4425 * v4373)
   t26 = (v4438 ^ v4436)
   t27 = (v4440 * v4436)
   t28 = (v4451 >> 0x3c)
   t29 = (v4460 >> 0x20)
   t30 = (v4462 >> (zext<64>(extract<7:0>(v4453)) & 0x3f))
   t31 = (v4469 ^ v4447)
   t32 = (v4476 * v4436)
   t33 = (v4483 ^ v4432)
   t34 = (v4496 ^ v4494)
   t35 = (v4498 * v4494)
   t36 = (v4509 >> 0x3c)
   t37 = (v4518 >> 0x20)
   t38 = (v4520 >> (zext<64>(extract<7:0>(v4511)) & 0x3f))
   t39 = (v4534 ^ v4487)
   t40 = (v4527 ^ v4505)
   t41 = (v4543 * v4494)
   t42 = (v4550 ^ v4432)
   t43 = (v4561 ^ v4554)
   t44 = (v4563 | v4536)
   t45 = (v4579 ^ v4577)
   t46 = (v4581 * v4577)
   t47 = (v4592 >> 0x3c)
   t48 = (v4601 >> 0x20)
   t49 = (v4603 >> (zext<64>(extract<7:0>(v4594)) & 0x3f))
   t50 = (v4610 ^ v4588)
   t51 = (v4617 * v4577)
   t52 = (v4624 ^ v4432)
   t53 = (v4635 ^ v4628)
   t54 = (v4637 | v4570)
   t55 = concat(0x0, ((v4707 == 1) ? 0x1 : 0x0))
   t56 = (v3113 ^ v4717)
   t57 = (v4719 * v4717)
   t58 = (v4730 >> 0x3c)
   t59 = (v4739 >> 0x20)
   t60 = (v4741 >> (zext<64>(extract<7:0>(v4732)) & 0x3f))
   t61 = (v4748 ^ v4726)
   t62 = (v4755 * v4717)
   t63 = (v4762 ^ v4432)
   t64 = (v4766 - v4773)
   t65 = (v4783 + v4775)
   t66 = zext<?>(v4793)
   t67 = (v4785 * v4794)
   t68 = (v4773 + v4812)
   t69 = (v5363 - v5355)
   t70 = (v5373 + v5365)
   t71 = (v4812 + v4691)
   t72 = (v5418 - v5410)
   t73 = (v5410 + v5441)
   t74 = (v5561 - v5553)
   t75 = (v5587 + v5383)
   t76 = (v5603 + v5441)
   t77 = (v5619 + v5611)
   t78 = -(v5715)
   t79 = (v5755 + v5715)
   t80 = -(v5759)
   t81 = concat(extract<63:8>(v5611), 0x0)
   t82 = concat(extract<63:8>(v5779), ((v4707 == 0) ? 0x1 : 0x0))
   t83 = concat(0x0, (0x6c & ((v4707 == 0) ? 0x1 : 0x0)))
   t84 = (v5854 * v5861)
   t85 = concat(extract<63:8>(v5553), 0x1)
   t86 = zext<?>(v5904)
   t87 = zext<?>(v5909)
   t88 = (v5910 | v5753)
   t89 = (v5928 * v5861)
   t90 = (v5943 * v5937)
   t91 = (v5945 + v5863)
   t92 = (v5935 * v5941)
   t93 = (v6552 + v5968)
   t94 = (v5937 * v6582)
   t95 = (v6584 + v6574)
   t96 = (v6628 | v6621)
   t97 = (v6637 * v6630)
   t98 = (v6643 + v6639)
   t99 = (v6645 * v3115)
  t100 = (v6668 * v6630)
  t101 = (v6674 + v6670)
  t102 = (v6676 * v3128)
  t103 = (v6911 * v6890)
  t104 = (v6748 + v6918)
  t105 = (v6754 - v6918)
  t106 = (v6977 + v6930)
  t107 = (v6890 - v6918)
  t108 = (v7019 + v7003)
  t109 = (v7042 | v7044)
  t110 = (v7224 * v6630)
  t111 = (v7230 + v7226)
  t112 = (v7248 & v7244)
  t113 = (0xf8 + v7246)
  t114 = (v7257 & v7244)
  t115 = (v7246 >> 0x26)
  t116 = zext<?>(v7281)
  t117 = (v7282 << 0x26)
  t118 = (v7301 | v7259)
  t119 = (v7315 - v7308)
  t120 = (v7339 - v7331)
  t121 = (v7357 - v7355)
  t122 = (v7373 - v7331)
  t123 = (v7383 - v7367)
  t124 = (v7399 + v7391)
  t125 = (v7401 + v5337)
  t126 = (v7473 - v7331)
  t127 = (v7355 + v7367)
  t128 = (v7497 - v7367)
  t129 = (v7535 + v7543)
  t130 = (v7545 + 0x427c)
  t131 = (v7527 + v7557)
  t132 = (v7535 - v7557)
  t133 = (v7569 + v7543)
  t134 = (v7770 * v4794)
  t135 = (v7760 - v7778)
  t136 = (v7790 + v7782)
  t137 = (v7812 + v7804)
  t138 = (v7804 - v7822)
  t139 = (v7836 + v7834)
  t140 = (v7866 + v7778)
  t141 = (v7882 + v7822)
  t142 = (v7898 + v5644)
  t143 = (v7914 + v7906)
  t144 = extract<63:56>(v2059)
  t145 = extract<55:48>(v2059)
  t146 = extract<47:40>(v2059)
  t147 = extract<39:32>(v2059)
  t148 = extract<31:24>(v2059)
  t149 = extract<23:16>(v2059)
  t150 = extract<15:8>(v2059)
  t151 = extract<63:56>(v2050)
  t152 = extract<55:48>(v2050)
  t153 = extract<47:40>(v2050)
  t154 = extract<39:32>(v2050)
  t155 = extract<31:24>(v2050)
  t156 = extract<23:16>(v2050)
  t157 = extract<15:8>(v2050)
  t158 = extract<63:56>(v2056)
  t159 = extract<55:48>(v2056)
  t160 = extract<47:40>(v2056)
  t161 = extract<39:32>(v2056)
  t162 = extract<31:24>(v2056)
  t163 = extract<23:16>(v2056)
  t164 = extract<15:8>(v2056)
  t165 = extract<63:56>(v2048)
  t166 = extract<55:48>(v2048)
  t167 = extract<47:40>(v2048)
  t168 = extract<39:32>(v2048)
  t169 = extract<31:24>(v2048)
  t170 = extract<23:16>(v2048)
  t171 = extract<15:8>(v2048)
  t172 = extract<63:56>(v2049)
  t173 = extract<55:48>(v2049)
  t174 = extract<47:40>(v2049)
  t175 = extract<39:32>(v2049)
  t176 = extract<31:24>(v2049)
  t177 = extract<23:16>(v2049)
  t178 = extract<15:8>(v2049)
  t179 = extract<63:56>(v2055)
  t180 = extract<55:48>(v2055)
  t181 = extract<47:40>(v2055)
  t182 = extract<39:32>(v2055)
  t183 = extract<31:24>(v2055)
  t184 = extract<23:16>(v2055)
  t185 = extract<15:8>(v2055)
  t186 = extract<63:56>(v2054)
  t187 = extract<55:48>(v2054)
  t188 = extract<47:40>(v2054)
  t189 = extract<39:32>(v2054)
  t190 = extract<31:24>(v2054)
  t191 = extract<23:16>(v2054)
  t192 = extract<15:8>(v2054)
  t193 = extract<63:56>(v2051)
  t194 = extract<55:48>(v2051)
  t195 = extract<47:40>(v2051)
  t196 = extract<39:32>(v2051)
  t197 = extract<31:24>(v2051)
  t198 = extract<23:16>(v2051)
  t199 = extract<15:8>(v2051)
  t200 = extract<63:56>(v2247)
  t201 = extract<55:48>(v2247)
  t202 = extract<47:40>(v2247)
  t203 = extract<39:32>(v2247)
  t204 = extract<31:24>(v2247)
  t205 = extract<23:16>(v2247)
  t206 = extract<15:8>(v2247)
  t207 = extract<63:56>(v2058)
  t208 = extract<55:48>(v2058)
  t209 = extract<47:40>(v2058)
  t210 = extract<39:32>(v2058)
  t211 = extract<31:24>(v2058)
  t212 = extract<23:16>(v2058)
  t213 = extract<15:8>(v2058)
  t214 = extract<63:56>(v2053)
  t215 = extract<55:48>(v2053)
  t216 = extract<47:40>(v2053)
  t217 = extract<39:32>(v2053)
  t218 = extract<31:24>(v2053)
  t219 = extract<23:16>(v2053)
  t220 = extract<15:8>(v2053)
  t221 = extract<63:56>(v2057)
  t222 = extract<55:48>(v2057)
  t223 = extract<47:40>(v2057)
  t224 = extract<39:32>(v2057)
  t225 = extract<31:24>(v2057)
  t226 = extract<23:16>(v2057)
  t227 = extract<15:8>(v2057)
  t228 = extract<63:56>(v3087)
  t229 = extract<55:48>(v3087)
  t230 = extract<47:40>(v3087)
  t231 = extract<39:32>(v3087)
  t232 = extract<31:24>(v3087)
  t233 = extract<23:16>(v3087)
  t234 = extract<15:8>(v3087)
  t235 = extract<63:56>(v3100)
  t236 = extract<55:48>(v3100)
  t237 = extract<47:40>(v3100)
  t238 = extract<39:32>(v3100)
  t239 = extract<31:24>(v3100)
  t240 = extract<23:16>(v3100)
  t241 = extract<15:8>(v3100)
  t242 = extract<63:56>(v3115)
  t243 = extract<55:48>(v3115)
  t244 = extract<47:40>(v3115)
  t245 = extract<39:32>(v3115)
  t246 = extract<31:24>(v3115)
  t247 = extract<23:16>(v3115)
  t248 = extract<15:8>(v3115)
  t249 = extract<63:56>(v3128)
  t250 = extract<55:48>(v3128)
  t251 = extract<47:40>(v3128)
  t252 = extract<39:32>(v3128)
  t253 = extract<31:24>(v3128)
  t254 = extract<23:16>(v3128)
  t255 = extract<15:8>(v3128)
  t256 = extract<63:56>(v2807)
  t257 = extract<55:48>(v2807)
  t258 = extract<47:40>(v2807)
  t259 = extract<39:32>(v2807)
  t260 = extract<31:24>(v2807)
  t261 = extract<23:16>(v2807)
  t262 = extract<15:8>(v2807)
  t263 = (v3495 - v3489)
  t264 = (extract<31:0>(v3482) + zext<?>(v3504))
  t265 = (extract<31:0>(v4711) & 0x1)
  t266 = extract<63:56>(v4794)
  t267 = extract<55:48>(v4794)
  t268 = extract<47:40>(v4794)
  t269 = extract<39:32>(v4794)
  t270 = extract<31:24>(v4793)
  t271 = extract<23:16>(v4793)
  t272 = extract<15:8>(v4793)
  t273 = extract<63:56>(v5644)
  t274 = extract<55:48>(v5644)
  t275 = extract<47:40>(v5644)
  t276 = extract<39:32>(v5644)
  t277 = extract<31:24>(v5644)
  t278 = extract<23:16>(v5644)
  t279 = extract<15:8>(v5644)
  t280 = extract<63:56>(v5779)
  t281 = extract<55:48>(v5779)
  t282 = extract<47:40>(v5779)
  t283 = extract<39:32>(v5779)
  t284 = extract<31:24>(v5779)
  t285 = extract<23:16>(v5779)
  t286 = extract<15:8>(v5779)
  t287 = (0x6c & ((v4707 == 0) ? 0x1 : 0x0))
  t288 = zext<?>(v5903)
  t289 = (0x1 & v5904)
  t290 = extract<63:56>(v5910)
  t291 = extract<55:48>(v5910)
  t292 = extract<47:40>(v5910)
  t293 = extract<39:32>(v5910)
  t294 = extract<31:24>(v5909)
  t295 = extract<23:16>(v5909)
  t296 = extract<15:8>(v5909)
  t297 = extract<63:56>(v5949)
  t298 = extract<55:48>(v5949)
  t299 = extract<47:40>(v5949)
  t300 = extract<39:32>(v5949)
  t301 = extract<31:24>(v5949)
  t302 = extract<23:16>(v5949)
  t303 = extract<15:8>(v5949)
  t304 = extract<63:56>(v5968)
  t305 = extract<55:48>(v5968)
  t306 = extract<47:40>(v5968)
  t307 = extract<39:32>(v5968)
  t308 = extract<31:24>(v5968)
  t309 = extract<23:16>(v5968)
  t310 = extract<15:8>(v5968)
  t311 = extract<63:56>(v6483)
  t312 = extract<55:48>(v6483)
  t313 = extract<47:40>(v6483)
  t314 = extract<39:32>(v6483)
  t315 = extract<31:24>(v6483)
  t316 = extract<23:16>(v6483)
  t317 = extract<15:8>(v6483)
  t318 = extract<63:56>(v6496)
  t319 = extract<55:48>(v6496)
  t320 = extract<47:40>(v6496)
  t321 = extract<39:32>(v6496)
  t322 = extract<31:24>(v6496)
  t323 = extract<23:16>(v6496)
  t324 = extract<15:8>(v6496)
  t325 = extract<63:56>(v6602)
  t326 = extract<55:48>(v6602)
  t327 = extract<47:40>(v6602)
  t328 = extract<39:32>(v6602)
  t329 = extract<31:24>(v6602)
  t330 = extract<23:16>(v6602)
  t331 = extract<15:8>(v6602)
  t332 = extract<63:56>(v6653)
  t333 = extract<55:48>(v6653)
  t334 = extract<47:40>(v6653)
  t335 = extract<39:32>(v6653)
  t336 = extract<31:24>(v6653)
  t337 = extract<23:16>(v6653)
  t338 = extract<15:8>(v6653)
  t339 = extract<63:56>(v6684)
  t340 = extract<55:48>(v6684)
  t341 = extract<47:40>(v6684)
  t342 = extract<39:32>(v6684)
  t343 = extract<31:24>(v6684)
  t344 = extract<23:16>(v6684)
  t345 = extract<15:8>(v6684)
  t346 = extract<63:56>(v7023)
  t347 = extract<55:48>(v7023)
  t348 = extract<47:40>(v7023)
  t349 = extract<39:32>(v7023)
  t350 = extract<31:24>(v7023)
  t351 = extract<23:16>(v7023)
  t352 = extract<15:8>(v7023)
  t353 = (v7259 - v7250)
  t354 = (extract<31:0>(v7266) + zext<?>(v7275))
  t355 = extract<63:56>(v7591)
  t356 = extract<55:48>(v7591)
  t357 = extract<47:40>(v7591)
  t358 = extract<39:32>(v7591)
  t359 = extract<31:24>(v7591)
  t360 = extract<23:16>(v7591)
  t361 = extract<15:8>(v7591)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180013bd1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1806c13c5: mov rbp, rsp
    rbp = v2783;

    // 0x1806c13cf: mov r14, qword ptr [r12 + 0x170]
    r14 = v2411;

    // 0x1806c13d7: mov r11, qword ptr [r12 + 0x178]
    r11 = v2057;

    // 0x1806c13df: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v2744;

    // 0x1806c1420: mov r13, rcx
    r13 = v2872;

    // 0x1806c1437: mov rax, r11
    rax = v2807;

    // 0x1806c143a: sub rax, rdx
    rax = t1;

    // 0x1806c143d: add rcx, rax
    rcx = t2;

    // 0x1806c144a: add r8, rcx
    r8 = t3;

    // 0x1806c144d: imul r8, r13
    r8 = v2907;

    // 0x1806c1462: mov rcx, r14
    rcx = v2805;

    // 0x1806c1481: or r10, rsi
    r10 = v2932;

    // 0x1806c1487: mov rsi, r14
    rsi = v2805;

    // 0x1806c14ad: add r10, rdi
    r10 = v3045;

    // 0x1806c14b0: mov rdi, qword ptr [r12]
    rdi = v2710;

    // 0x1806c14bb: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2234;

    // 0x1806c14c7: mov rdi, qword ptr [r12 + 0x78]
    rdi = v2048;

    // 0x1806c14d0: mov rdi, qword ptr [r12 + 0x80]
    rdi = v2049;

    // 0x1806c14dc: mov rdi, qword ptr [r12 + 0xa0]
    rdi = v2055;

    // 0x1806c14e4: mov rbx, qword ptr [r12 + 0xb8]
    rbx = v2054;

    // 0x1806c14f3: mov rbx, qword ptr [r12 + 0xc8]
    rbx = v2051;

    // 0x1806c153b: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2729;

    // 0x1806c1552: imul r10, r13
    r10 = v3053;

    // 0x1806c1567: add r8, rax
    r8 = t4;

    // 0x1806c1574: add r10, r8
    r10 = t5;

    // 0x1806c1577: imul r10, r13
    r10 = v3253;

    // 0x1806c157b: movups xmm0, xmmword ptr [r10 + rdx]
    zmm0 = 0x0;

    // 0x1806c1591: add r8, rax
    r8 = t6;

    // 0x1806c159e: add r10, r8
    r10 = t7;

    // 0x1806c15a1: imul r10, r13
    r10 = v3297;

    // 0x1806c15bb: mov r10, rcx
    r10 = v3346;

    // 0x1806c15c2: or r8, r10
    r8 = v3322;

    // 0x1806c15ec: add r8, r10
    r8 = v3417;

    // 0x1806c15ef: imul r8, r13
    r8 = v3425;

    // 0x1806c15f3: mov r9, r13
    r9 = v2874;

    // 0x1806c1606: mov rcx, r11
    rcx = v2807;

    // 0x1806c1609: shr rcx, 0x22
    rcx = t8;

    // 0x1806c1612: lea r8, [r11 + rsi]
    r8 = t9;

    // 0x1806c1620: and r8, r10
    r8 = t10;

    // 0x1806c1626: adc ecx, 0
    rcx = t11;

    // 0x1806c1629: shl rcx, 0x22
    rcx = t12;

    // 0x1806c162d: sub r8, rdx
    r8 = t13;

    // 0x1806c1630: add r8, rcx
    r8 = t14;

    // 0x1806c1640: add rcx, rax
    rcx = t15;

    // 0x1806c1643: imul r8, qword ptr [rbp - 8]
    r8 = v3534;

    // 0x1806c1648: add rdx, r8
    rdx = t16;

    // 0x1806c164b: sub rcx, r8
    rcx = t17;

    // 0x1806c1658: add r13, rcx
    r13 = t18;

    // 0x1806c1665: mov rbx, r14
    rbx = v2805;

    // 0x1806c1668: mov rsi, r14
    rsi = v2805;

    // 0x1806c166b: xor rsi, r8
    rsi = v3589;

    // 0x1806c1672: mov rcx, rsi
    rcx = v3602;

    // 0x1806c1679: mov r10, rsi
    r10 = v3602;

    // 0x1806c1686: mov r14, r10
    r14 = v3631;

    // 0x1806c1693: mov r11, rbx
    r11 = v3591;

    // 0x1806c1696: xor r11, r10
    r11 = v3640;

    // 0x1806c169d: mov rcx, r11
    rcx = v3651;

    // 0x1806c16a4: mov rsi, r11
    rsi = v3651;

    // 0x1806c16c3: mov r10, rbx
    r10 = v3591;

    // 0x1806c16c6: xor r10, r8
    r10 = v3695;

    // 0x1806c16cd: mov rcx, r10
    rcx = v3706;

    // 0x1806c16d4: mov r11, r10
    r11 = v3706;

    // 0x1806c16ff: mov r11, rbx
    r11 = v3591;

    // 0x1806c1702: mov rax, rbx
    rax = v3591;

    // 0x1806c170c: xor r11, r8
    r11 = v3762;

    // 0x1806c1713: mov rcx, r11
    rcx = v3786;

    // 0x1806c171a: mov rbx, r11
    rbx = v3786;

    // 0x1806c173b: imul r13, r9
    r13 = v3581;

    // 0x1806c1768: mov r11, rax
    r11 = v3766;

    // 0x1806c176b: xor r11, r10
    r11 = v3890;

    // 0x1806c1772: mov rcx, r11
    rcx = v3901;

    // 0x1806c1779: mov r14, r11
    r14 = v3901;

    // 0x1806c17a4: mov r9, rcx
    r9 = v3962;

    // 0x1806c17b8: mov rax, qword ptr [rbp - 0x88]
    rax = v3193;

    // 0x1806c17bf: mov rbx, rax
    rbx = v3984;

    // 0x1806c17c9: mov rcx, rbx
    rcx = v3995;

    // 0x1806c17d0: mov r10, rbx
    r10 = v3995;

    // 0x1806c17e4: mov r15, rax
    r15 = v3984;

    // 0x1806c17ee: mov rcx, r15
    rcx = v4035;

    // 0x1806c17f5: mov rsi, r15
    rsi = v4035;

    // 0x1806c1827: mov rbx, rax
    rbx = v3984;

    // 0x1806c1831: mov rcx, rbx
    rcx = v4113;

    // 0x1806c1838: mov r14, rbx
    r14 = v4113;

    // 0x1806c186f: mov r11, rax
    r11 = v3984;

    // 0x1806c1879: mov rcx, r11
    rcx = v4200;

    // 0x1806c1880: mov r14, r11
    r14 = v4200;

    // 0x1806c18a8: mov r14, r10
    r14 = v4264;

    // 0x1806c18bc: mov rcx, rax
    rcx = v4277;

    // 0x1806c18c3: mov r9, rax
    r9 = v4277;

    // 0x1806c18e8: mov rcx, r9
    rcx = v4335;

    // 0x1806c18eb: sub rcx, r8
    rcx = v4353;

    // 0x1806c1905: mov rbx, rdi
    rbx = v3113;

    // 0x1806c1908: xor rbx, r11
    rbx = t19;

    // 0x1806c190b: imul rbx, r11
    rbx = t20;

    // 0x1806c190f: mov rcx, rbx
    rcx = v4384;

    // 0x1806c1912: shr rcx, 0x3c
    rcx = t21;

    // 0x1806c1916: mov r10, rbx
    r10 = v4384;

    // 0x1806c1919: shr r10, 0x20
    r10 = t22;

    // 0x1806c191d: shr r10, cl
    r10 = t23;

    // 0x1806c1924: add rsi, r8
    rsi = v4169;

    // 0x1806c1927: xor r10, rbx
    r10 = t24;

    // 0x1806c192a: imul r10, r11
    r10 = t25;

    // 0x1806c1938: mov rbx, rdi
    rbx = v3113;

    // 0x1806c193b: xor rbx, r11
    rbx = t26;

    // 0x1806c193e: imul rbx, r11
    rbx = t27;

    // 0x1806c1942: mov rcx, rbx
    rcx = v4447;

    // 0x1806c1945: shr rcx, 0x3c
    rcx = t28;

    // 0x1806c1949: mov r8, rbx
    r8 = v4447;

    // 0x1806c194c: shr r8, 0x20
    r8 = t29;

    // 0x1806c1950: shr r8, cl
    r8 = t30;

    // 0x1806c1953: xor r8, rbx
    r8 = t31;

    // 0x1806c1956: imul r8, r11
    r8 = t32;

    // 0x1806c195a: xor r8, r10
    r8 = t33;

    // 0x1806c1967: mov rbx, rdi
    rbx = v3113;

    // 0x1806c196a: xor rbx, r11
    rbx = t34;

    // 0x1806c196d: imul rbx, r11
    rbx = t35;

    // 0x1806c1971: mov rcx, rbx
    rcx = v4505;

    // 0x1806c1974: shr rcx, 0x3c
    rcx = t36;

    // 0x1806c1978: mov r14, rbx
    r14 = v4505;

    // 0x1806c197b: shr r14, 0x20
    r14 = t37;

    // 0x1806c197f: shr r14, cl
    r14 = t38;

    // 0x1806c198c: xor rcx, r8
    rcx = t39;

    // 0x1806c198f: xor r14, rbx
    r14 = t40;

    // 0x1806c1992: imul r14, r11
    r14 = t41;

    // 0x1806c1996: xor r14, r10
    r14 = t42;

    // 0x1806c19a3: xor r8, r14
    r8 = t43;

    // 0x1806c19a6: or r8, rcx
    r8 = t44;

    // 0x1806c19b3: mov rbx, rdi
    rbx = v3113;

    // 0x1806c19b6: xor rbx, r11
    rbx = t45;

    // 0x1806c19b9: imul rbx, r11
    rbx = t46;

    // 0x1806c19bd: mov rcx, rbx
    rcx = v4588;

    // 0x1806c19c0: shr rcx, 0x3c
    rcx = t47;

    // 0x1806c19c4: mov r14, rbx
    r14 = v4588;

    // 0x1806c19c7: shr r14, 0x20
    r14 = t48;

    // 0x1806c19cb: shr r14, cl
    r14 = t49;

    // 0x1806c19ce: xor r14, rbx
    r14 = t50;

    // 0x1806c19d1: imul r14, r11
    r14 = t51;

    // 0x1806c19d5: xor r14, r10
    r14 = t52;

    // 0x1806c19e2: xor rcx, r14
    rcx = t53;

    // 0x1806c19e5: mov r14, qword ptr [rbp - 8]
    r14 = v2842;

    // 0x1806c1a00: mov r12, rax
    r12 = v4655;

    // 0x1806c1a03: sub r12, rsi
    r12 = v4668;

    // 0x1806c1a0d: imul r12, rax
    r12 = v4670;

    // 0x1806c1a14: or rcx, r8
    rcx = t54;

    // 0x1806c1a1c: sete r9b
    r9 = t55;

    // 0x1806c1a2e: xor rdi, rax
    rdi = t56;

    // 0x1806c1a31: imul rdi, rax
    rdi = t57;

    // 0x1806c1a35: mov rcx, rdi
    rcx = v4726;

    // 0x1806c1a38: shr rcx, 0x3c
    rcx = t58;

    // 0x1806c1a3c: mov rdx, rdi
    rdx = v4726;

    // 0x1806c1a3f: shr rdx, 0x20
    rdx = t59;

    // 0x1806c1a43: shr rdx, cl
    rdx = t60;

    // 0x1806c1a46: xor rdx, rdi
    rdx = t61;

    // 0x1806c1a49: imul rdx, rax
    rdx = t62;

    // 0x1806c1a4d: xor rdx, r10
    rdx = t63;

    // 0x1806c1a50: lea rdi, [rsi + r12]
    rdi = v4691;

    // 0x1806c1a54: sub rdx, rdi
    rdx = t64;

    // 0x1806c1a61: add r11, rdx
    r11 = t65;

    // 0x1806c1a64: and r9d, r14d
    r9 = t66;

    // 0x1806c1a6b: imul r11, r9
    r11 = t67;

    // 0x1806c1a6f: mov rax, qword ptr [rbp - 0x70]
    rax = v3141;

    // 0x1806c1a73: mov rcx, rax
    rcx = v4816;

    // 0x1806c1a83: mov r9, rcx
    r9 = v4822;

    // 0x1806c1a8d: mov rcx, r13
    rcx = v4709;

    // 0x1806c1a96: mov rdx, rax
    rdx = v4816;

    // 0x1806c1a99: sub rdx, r13
    rdx = v4859;

    // 0x1806c1aa7: mov r8, r13
    r8 = v4709;

    // 0x1806c1ad2: mov r10, rax
    r10 = v4950;

    // 0x1806c1adc: mov rcx, r10
    rcx = v4968;

    // 0x1806c1ae3: mov r8, r10
    r8 = v4968;

    // 0x1806c1af7: mov r14, rax
    r14 = v4950;

    // 0x1806c1b01: mov rcx, r14
    rcx = v5008;

    // 0x1806c1b08: mov r15, r14
    r15 = v5008;

    // 0x1806c1b3a: mov rbx, rax
    rbx = v4950;

    // 0x1806c1b44: mov rcx, rbx
    rcx = v5086;

    // 0x1806c1b4b: mov r14, rbx
    r14 = v5086;

    // 0x1806c1b52: shr r14, cl
    r14 = v5101;

    // 0x1806c1b83: mov r9, rax
    r9 = v4950;

    // 0x1806c1b86: mov r10, rax
    r10 = v4950;

    // 0x1806c1b97: mov rcx, r9
    rcx = v5193;

    // 0x1806c1b9e: mov r14, r9
    r14 = v5193;

    // 0x1806c1bd3: mov rdx, rax
    rdx = v5266;

    // 0x1806c1be4: mov rbx, r10
    rbx = v5173;

    // 0x1806c1bee: mov rcx, rbx
    rcx = v5297;

    // 0x1806c1bf5: mov rax, rbx
    rax = v5297;

    // 0x1806c1c10: add rdi, r11
    rdi = t68;

    // 0x1806c1c13: mov r8, rax
    r8 = v5337;

    // 0x1806c1c16: sub r8, rdi
    r8 = t69;

    // 0x1806c1c23: add rcx, r8
    rcx = t70;

    // 0x1806c1c26: add r11, r12
    r11 = t71;

    // 0x1806c1c2d: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2874;

    // 0x1806c1c34: mov r10, qword ptr [rbp - 0x48]
    r10 = v2809;

    // 0x1806c1c3b: lea rbx, [r11 + rsi]
    rbx = v5383;

    // 0x1806c1c3f: add rbx, rcx
    rbx = v5408;

    // 0x1806c1c4c: sub rdi, rbx
    rdi = t72;

    // 0x1806c1c57: imul rdi, rax
    rdi = v5420;

    // 0x1806c1c5b: mov rax, r13
    rax = v4709;

    // 0x1806c1c65: mov r12, r13
    r12 = v4709;

    // 0x1806c1ca3: add rbx, rdi
    rbx = t73;

    // 0x1806c1cb0: sub rax, rbx
    rax = t74;

    // 0x1806c1cbd: add rsi, qword ptr [rbp - 0x98]
    rsi = v3061;

    // 0x1806c1cc4: add rsi, r11
    rsi = t75;

    // 0x1806c1cc7: add rsi, rcx
    rsi = v5595;

    // 0x1806c1cca: add rsi, rdi
    rsi = t76;

    // 0x1806c1cd7: add rcx, rsi
    rcx = t77;

    // 0x1806c1ce2: add rcx, rax
    rcx = v5621;

    // 0x1806c1ce9: mov rdx, r13
    rdx = v5505;

    // 0x1806c1cf0: or rdx, r8
    rdx = v5496;

    // 0x1806c1cf3: mov rax, r14
    rax = v5545;

    // 0x1806c1d07: or rdx, rax
    rdx = v5690;

    // 0x1806c1d11: mov rax, qword ptr [rbp - 0x38]
    rax = v3087;

    // 0x1806c1d15: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3206;

    // 0x1806c1d19: sub rdi, rax
    rdi = t78;

    // 0x1806c1d28: mov rcx, rdi
    rcx = v5719;

    // 0x1806c1d2b: mov r15, qword ptr [rbp - 8]
    r15 = v5428;

    // 0x1806c1d2f: imul rcx, r15
    rcx = v5751;

    // 0x1806c1d33: add rcx, rax
    rcx = t79;

    // 0x1806c1d36: sub rdx, rcx
    rdx = t80;

    // 0x1806c1d3d: add rdx, rcx
    rdx = v5759;

    // 0x1806c1d49: mov sil, byte ptr [rbp - 0x40]
    rsi = t81;

    // 0x1806c1d50: mov dl, byte ptr [rbp - 0x28]
    rdx = t82;

    // 0x1806c1d53: or dl, sil
    rdx = t82;

    // 0x1806c1d5c: and al, dl
    rax = t83;

    // 0x1806c1d77: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3100;

    // 0x1806c1d7b: imul rcx, rdi
    rcx = t84;

    // 0x1806c1d87: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v5242;

    // 0x1806c1d92: setne bl
    rbx = t85;

    // 0x1806c1d95: or bl, sil
    rbx = t85;

    // 0x1806c1d98: movzx eax, al
    rax = t86;

    // 0x1806c1d9f: and r10d, eax
    r10 = t87;

    // 0x1806c1da6: or r10, r15
    r10 = t88;

    // 0x1806c1da9: mov rsi, rdi
    rsi = v5861;

    // 0x1806c1dac: imul r10, rdi
    r10 = t89;

    // 0x1806c1dbe: imul rdx, r10
    rdx = t90;

    // 0x1806c1dc2: add rdx, rcx
    rdx = t91;

    // 0x1806c1dc9: imul rsi, rax
    rsi = t92;

    // 0x1806c1ddd: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v5474;

    // 0x1806c1de9: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4709;

    // 0x1806c1e41: mov r11, r14
    r11 = v5545;

    // 0x1806c1e79: or rax, r14
    rax = v6078;

    // 0x1806c1ee6: mov r12, qword ptr [rbp - 0xd8]
    r12 = v2673;

    // 0x1806c1eed: mov r8, qword ptr [rbp - 0x18]
    r8 = v5644;

    // 0x1806c1ef5: mov r8, qword ptr [rbp - 0x30]
    r8 = v5779;

    // 0x1806c1f1c: add rax, qword ptr [rbp - 0x50]
    rax = t93;

    // 0x1806c1f24: add rax, r14
    rax = v6559;

    // 0x1806c1f31: imul r10, rcx
    r10 = t94;

    // 0x1806c1f35: add r10, rax
    r10 = t95;

    // 0x1806c1f38: mov rax, qword ptr [rbp - 0x60]
    rax = v5580;

    // 0x1806c1f40: add r10, qword ptr [rbp - 0x28]
    r10 = v5949;

    // 0x1806c1f4c: or rax, qword ptr [rbp - 8]
    rax = v5428;

    // 0x1806c1f50: mov r15, qword ptr [rbp - 0x40]
    r15 = v5910;

    // 0x1806c1f54: or r15, rax
    r15 = t96;

    // 0x1806c1f61: imul rcx, r15
    rcx = t97;

    // 0x1806c1f6f: add rdx, rcx
    rdx = t98;

    // 0x1806c1f72: imul rdx, qword ptr [rbp - 0x108]
    rdx = t99;

    // 0x1806c1f8c: imul rcx, r15
    rcx = t100;

    // 0x1806c1f9a: add rdx, rcx
    rdx = t101;

    // 0x1806c1f9d: imul rdx, qword ptr [rbp - 0x110]
    rdx = t102;

    // 0x1806c1fa5: mov r11, qword ptr [rbp - 0x70]
    r11 = v3141;

    // 0x1806c1fbe: mov r10, qword ptr [rbp - 0xd0]
    r10 = v4869;

    // 0x1806c2001: mov r14, qword ptr [rbp - 0xc8]
    r14 = v4950;

    // 0x1806c2008: mov r8, r14
    r8 = v6760;

    // 0x1806c2012: mov rcx, r8
    rcx = v6771;

    // 0x1806c2019: mov r9, r8
    r9 = v6771;

    // 0x1806c2034: mov r8, r14
    r8 = v6760;

    // 0x1806c203e: mov rcx, r8
    rcx = v6822;

    // 0x1806c2041: mov r14, r8
    r14 = v6822;

    // 0x1806c2073: mov r8, r11
    r8 = v6688;

    // 0x1806c2080: mov r9, qword ptr [rbp - 0x78]
    r9 = v4794;

    // 0x1806c2084: mov r11, qword ptr [rbp - 0x38]
    r11 = v5867;

    // 0x1806c2088: or r11, r9
    r11 = v6907;

    // 0x1806c208b: imul r11, rcx
    r11 = t103;

    // 0x1806c208f: add rsi, r11
    rsi = t104;

    // 0x1806c2092: sub rdi, r11
    rdi = t105;

    // 0x1806c20b8: add r8, rdi
    r8 = t106;

    // 0x1806c20bb: sub rcx, r11
    rcx = t107;

    // 0x1806c20be: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5266;

    // 0x1806c20c6: add rsi, r8
    rsi = v6922;

    // 0x1806c20c9: sub rcx, r8
    rcx = v6989;

    // 0x1806c20cc: imul rcx, rax
    rcx = v7011;

    // 0x1806c20d0: add rcx, rsi
    rcx = t108;

    // 0x1806c20db: mov rcx, r9
    rcx = v6907;

    // 0x1806c20de: mov r9, qword ptr [rbp - 0x80]
    r9 = v4678;

    // 0x1806c20e2: or rcx, r9
    rcx = t109;

    // 0x1806c20e5: or rcx, rdx
    rcx = v7046;

    // 0x1806c20e8: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3591;

    // 0x1806c2101: add rdx, rsi
    rdx = v7060;

    // 0x1806c2104: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v5697;

    // 0x1806c210b: sub rdi, rsi
    rdi = v7080;

    // 0x1806c211c: add rsi, rdi
    rsi = v7082;

    // 0x1806c211f: imul rsi, rax
    rsi = v6621;

    // 0x1806c2123: add rsi, rdx
    rsi = v7104;

    // 0x1806c213c: mov r8, qword ptr [rbp - 0x128]
    r8 = v3167;

    // 0x1806c2143: sub rcx, r8
    rcx = v7129;

    // 0x1806c2150: mov rdi, qword ptr [rbp - 0x130]
    rdi = v3154;

    // 0x1806c2157: sbb rdx, rdi
    rdx = v7146;

    // 0x1806c217c: add rsi, r8
    rsi = v7136;

    // 0x1806c219c: imul rax, r15
    rax = t110;

    // 0x1806c21aa: add rcx, rax
    rcx = t111;

    // 0x1806c21bf: mov rdi, qword ptr [rbp - 0x120]
    rdi = v2807;

    // 0x1806c21c6: mov rdx, rdi
    rdx = v7246;

    // 0x1806c21c9: and rdx, rax
    rdx = t112;

    // 0x1806c21cc: lea rsi, [rdi + 0xf8]
    rsi = t113;

    // 0x1806c21d3: and rsi, rax
    rsi = t114;

    // 0x1806c21d6: shr rdi, 0x26
    rdi = t115;

    // 0x1806c21dd: adc edi, 0
    rdi = t116;

    // 0x1806c21e8: shl rdi, 0x26
    rdi = t117;

    // 0x1806c21ec: or rdi, rsi
    rdi = t118;

    // 0x1806c21ef: mov r14, qword ptr [rbp - 0x88]
    r14 = v3193;

    // 0x1806c21f6: sub r14, rdi
    r14 = t119;

    // 0x1806c21f9: mov r10, qword ptr [rbp - 0x90]
    r10 = v3962;

    // 0x1806c2204: add r14, rdi
    r14 = v7308;

    // 0x1806c2211: sub rcx, r14
    rcx = t120;

    // 0x1806c2214: mov r13, qword ptr [rbp - 0xf0]
    r13 = v4306;

    // 0x1806c221f: lea rax, [r14 + rcx]
    rax = v7331;

    // 0x1806c222d: sub rdx, rax
    rdx = t121;

    // 0x1806c2230: imul rdx, r9
    rdx = v7359;

    // 0x1806c2234: mov r11, qword ptr [rbp - 0x98]
    r11 = v3061;

    // 0x1806c223b: mov rdi, r11
    rdi = v7371;

    // 0x1806c223e: sub rdi, r14
    rdi = t122;

    // 0x1806c2241: sub rdi, rcx
    rdi = v7375;

    // 0x1806c2244: sub rdi, rdx
    rdi = t123;

    // 0x1806c2251: add rsi, rdi
    rsi = t124;

    // 0x1806c2254: add rsi, qword ptr [rbp - 0xe0]
    rsi = t125;

    // 0x1806c225b: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v3074;

    // 0x1806c2262: mov r8, qword ptr [rbp - 0x118]
    r8 = v3846;

    // 0x1806c227d: lea r8, [rbx + rdi]
    r8 = v7417;

    // 0x1806c2284: mov r9, r8
    r9 = v7445;

    // 0x1806c229a: add rdi, r11
    rdi = v7473;

    // 0x1806c229d: sub r11, r14
    r11 = t126;

    // 0x1806c22a0: sub r11, rcx
    r11 = v7489;

    // 0x1806c22a3: add rax, rdx
    rax = t127;

    // 0x1806c22a6: sub r11, rdx
    r11 = t128;

    // 0x1806c22a9: mov rbx, qword ptr [rbp - 0x68]
    rbx = v5266;

    // 0x1806c22b1: add rax, rsi
    rax = v7505;

    // 0x1806c22b4: sub r11, rsi
    r11 = v7513;

    // 0x1806c22c1: lea rdx, [r11 + rcx]
    rdx = t129;

    // 0x1806c22c5: add rdx, 0x427c
    rdx = t130;

    // 0x1806c22cc: mov r14, qword ptr [rbp - 8]
    r14 = v5428;

    // 0x1806c22d0: imul rdx, r14
    rdx = v7547;

    // 0x1806c22d4: add rax, rdx
    rax = t131;

    // 0x1806c22d7: sub r11, rdx
    r11 = t132;

    // 0x1806c22da: add r11, rcx
    r11 = t133;

    // 0x1806c22dd: mov r15, qword ptr [rbp - 0x60]
    r15 = v5580;

    // 0x1806c22e5: add r11, rax
    r11 = v7561;

    // 0x1806c2301: sub r8, rax
    r8 = v7445;

    // 0x1806c2311: add rdi, rax
    rdi = v7481;

    // 0x1806c2314: mov r8, qword ptr [rbp - 0x80]
    r8 = v4678;

    // 0x1806c2318: imul rdx, r8
    rdx = v7634;

    // 0x1806c2351: mov rax, qword ptr [rbp - 0x90]
    rax = v3962;

    // 0x1806c2366: add rcx, r9
    rcx = v7720;

    // 0x1806c237b: sub r9, rcx
    r9 = v7716;

    // 0x1806c237e: add rdx, r9
    rdx = v7734;

    // 0x1806c2381: imul rdx, r8
    rdx = v7748;

    // 0x1806c2395: imul rsi, qword ptr [rbp - 0x78]
    rsi = t134;

    // 0x1806c239a: sub r9, rsi
    r9 = t135;

    // 0x1806c23a7: add rdi, r9
    rdi = t136;

    // 0x1806c23aa: imul rdi, rbx
    rdi = 0x0;

    // 0x1806c23ae: sub r9, rdi
    r9 = v7782;

    // 0x1806c23bb: add r8, r9
    r8 = t137;

    // 0x1806c23be: imul r8, r14
    r8 = v7814;

    // 0x1806c23c2: sub r9, r8
    r9 = t138;

    // 0x1806c23c5: mov r10, r9
    r10 = v7826;

    // 0x1806c23d2: add r9, r10
    r9 = t139;

    // 0x1806c23d5: imul r9, r15
    r9 = 0x0;

    // 0x1806c23d9: add rax, qword ptr [rbp - 0xa0]
    rax = v3074;

    // 0x1806c23e0: add rax, rcx
    rax = v7850;

    // 0x1806c23e6: add rax, rsi
    rax = t140;

    // 0x1806c23e9: add rax, rdi
    rax = v7874;

    // 0x1806c23ec: add rax, r8
    rax = t141;

    // 0x1806c23ef: add rax, r9
    rax = v7890;

    // 0x1806c23f2: add rax, qword ptr [rbp - 0x18]
    rax = t142;

    // 0x1806c2400: add rcx, rax
    rcx = t143;

    // 0x1806c240a: pop rbp
    rbp = v2057;
    rsp = 0x7fff001fee38;

    // 0x1803ff589: mov rbp, qword ptr [r12 + 0x198]
    rbp = v7591;

    // 0x1803ff591: mov rax, qword ptr [r12 + 0x170]
    rax = v7108;

    // 0x18040c2c3: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xc2;
    *(uint64_t*)0x7fff001fee38 = 0x18040c2c8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t144;
    *(uint8_t*)0x7fff001fee4e = t145;
    *(uint8_t*)0x7fff001fee4d = t146;
    *(uint8_t*)0x7fff001fee4c = t147;
    *(uint8_t*)0x7fff001fee4b = t148;
    *(uint8_t*)0x7fff001fee4a = t149;
    *(uint8_t*)0x7fff001fee49 = t150;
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
    *(uint8_t*)0x7fff001fee7f = t151;
    *(uint8_t*)0x7fff001fee7e = t152;
    *(uint8_t*)0x7fff001fee7d = t153;
    *(uint8_t*)0x7fff001fee7c = t154;
    *(uint8_t*)0x7fff001fee7b = t155;
    *(uint8_t*)0x7fff001fee7a = t156;
    *(uint8_t*)0x7fff001fee79 = t157;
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
    *(uint8_t*)0x7fff001fee27 = t158;
    *(uint8_t*)0x7fff001fee26 = t159;
    *(uint8_t*)0x7fff001fee25 = t160;
    *(uint8_t*)0x7fff001fee24 = t161;
    *(uint8_t*)0x7fff001fee23 = t162;
    *(uint8_t*)0x7fff001fee22 = t163;
    *(uint8_t*)0x7fff001fee21 = t164;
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
    *(uint8_t*)0x7fff001feebf = t165;
    *(uint8_t*)0x7fff001feebe = t166;
    *(uint8_t*)0x7fff001feebd = t167;
    *(uint8_t*)0x7fff001feebc = t168;
    *(uint8_t*)0x7fff001feebb = t169;
    *(uint8_t*)0x7fff001feeba = t170;
    *(uint8_t*)0x7fff001feeb9 = t171;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t172;
    *(uint8_t*)0x7fff001feec6 = t173;
    *(uint8_t*)0x7fff001feec5 = t174;
    *(uint8_t*)0x7fff001feec4 = t175;
    *(uint8_t*)0x7fff001feec3 = t176;
    *(uint8_t*)0x7fff001feec2 = t177;
    *(uint8_t*)0x7fff001feec1 = t178;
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
    *(uint8_t*)0x7fff001feee7 = t179;
    *(uint8_t*)0x7fff001feee6 = t180;
    *(uint8_t*)0x7fff001feee5 = t181;
    *(uint8_t*)0x7fff001feee4 = t182;
    *(uint8_t*)0x7fff001feee3 = t183;
    *(uint8_t*)0x7fff001feee2 = t184;
    *(uint8_t*)0x7fff001feee1 = t185;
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
    *(uint8_t*)0x7fff001feeff = t186;
    *(uint8_t*)0x7fff001feefe = t187;
    *(uint8_t*)0x7fff001feefd = t188;
    *(uint8_t*)0x7fff001feefc = t189;
    *(uint8_t*)0x7fff001feefb = t190;
    *(uint8_t*)0x7fff001feefa = t191;
    *(uint8_t*)0x7fff001feef9 = t192;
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
    *(uint8_t*)0x7fff001fef0f = t193;
    *(uint8_t*)0x7fff001fef0e = t194;
    *(uint8_t*)0x7fff001fef0d = t195;
    *(uint8_t*)0x7fff001fef0c = t196;
    *(uint8_t*)0x7fff001fef0b = t197;
    *(uint8_t*)0x7fff001fef0a = t198;
    *(uint8_t*)0x7fff001fef09 = t199;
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
    *(uint8_t*)0x7fff001fef37 = t200;
    *(uint8_t*)0x7fff001fef36 = t201;
    *(uint8_t*)0x7fff001fef35 = t202;
    *(uint8_t*)0x7fff001fef34 = t203;
    *(uint8_t*)0x7fff001fef33 = t204;
    *(uint8_t*)0x7fff001fef32 = t205;
    *(uint8_t*)0x7fff001fef31 = t206;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t207;
    *(uint8_t*)0x7fff001fef66 = t208;
    *(uint8_t*)0x7fff001fef65 = t209;
    *(uint8_t*)0x7fff001fef64 = t210;
    *(uint8_t*)0x7fff001fef63 = t211;
    *(uint8_t*)0x7fff001fef62 = t212;
    *(uint8_t*)0x7fff001fef61 = t213;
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
    *(uint8_t*)0x7fff001fef7f = t214;
    *(uint8_t*)0x7fff001fef7e = t215;
    *(uint8_t*)0x7fff001fef7d = t216;
    *(uint8_t*)0x7fff001fef7c = t217;
    *(uint8_t*)0x7fff001fef7b = t218;
    *(uint8_t*)0x7fff001fef7a = t219;
    *(uint8_t*)0x7fff001fef79 = t220;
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
    *(uint8_t*)0x7fff001fefbf = t221;
    *(uint8_t*)0x7fff001fefbe = t222;
    *(uint8_t*)0x7fff001fefbd = t223;
    *(uint8_t*)0x7fff001fefbc = t224;
    *(uint8_t*)0x7fff001fefbb = t225;
    *(uint8_t*)0x7fff001fefba = t226;
    *(uint8_t*)0x7fff001fefb9 = t227;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x18040c2d2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180013be2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180013bf0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x180013c05: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1806c13c4: push rbp
    *(uint8_t*)0x7fff001fee37 = t221;
    *(uint8_t*)0x7fff001fee36 = t222;
    *(uint8_t*)0x7fff001fee35 = t223;
    *(uint8_t*)0x7fff001fee34 = t224;
    *(uint8_t*)0x7fff001fee33 = t225;
    *(uint8_t*)0x7fff001fee32 = t226;
    *(uint8_t*)0x7fff001fee31 = t227;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1806c13f1: cmp r15, rax
    *(bytes<0>*)<sym> = 0x2afff47d2de5d6a9;

    // 0x1806c1404: cmp r15, rax
    *(bytes<0>*)<sym> = 0x2afff47d2de5d6aa;

    // 0x1806c140a: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v2842;

    // 0x1806c141a: cmp r15, rax
    *(bytes<0>*)<sym> = 0x114f9c5f76178c48;

    // 0x1806c1473: cmp r10d, esi
    *(bytes<0>*)<sym> = 0x20;

    // 0x1806c148e: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806c14b4: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x1c;
    *(uint8_t*)0x7fff001fed9e = 0x13;
    *(uint8_t*)0x7fff001fed9d = 0xbf;
    *(uint8_t*)0x7fff001fed9c = 0x29;
    *(uint8_t*)0x7fff001fed9b = 0x97;
    *(uint8_t*)0x7fff001fed9a = 0x83;
    *(uint8_t*)0x7fff001fed99 = 0x82;
    *(uint64_t*)0x7fff001fed98 = v3061;

    // 0x1806c14c0: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x7f;
    *(uint8_t*)0x7fff001fed92 = 0xff;
    *(uint8_t*)0x7fff001fed91 = 0xb6;
    *(uint64_t*)0x7fff001fed90 = v3074;

    // 0x1806c14cc: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t228;
    *(uint8_t*)0x7fff001fedfe = t229;
    *(uint8_t*)0x7fff001fedfd = t230;
    *(uint8_t*)0x7fff001fedfc = t231;
    *(uint8_t*)0x7fff001fedfb = t232;
    *(uint8_t*)0x7fff001fedfa = t233;
    *(uint8_t*)0x7fff001fedf9 = t234;
    *(uint64_t*)0x7fff001fedf8 = v3087;

    // 0x1806c14d8: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t235;
    *(uint8_t*)0x7fff001fede6 = t236;
    *(uint8_t*)0x7fff001fede5 = t237;
    *(uint8_t*)0x7fff001fede4 = t238;
    *(uint8_t*)0x7fff001fede3 = t239;
    *(uint8_t*)0x7fff001fede2 = t240;
    *(uint8_t*)0x7fff001fede1 = t241;
    *(uint64_t*)0x7fff001fede0 = v3100;

    // 0x1806c14ec: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = t242;
    *(uint8_t*)0x7fff001fed2e = t243;
    *(uint8_t*)0x7fff001fed2d = t244;
    *(uint8_t*)0x7fff001fed2c = t245;
    *(uint8_t*)0x7fff001fed2b = t246;
    *(uint8_t*)0x7fff001fed2a = t247;
    *(uint8_t*)0x7fff001fed29 = t248;
    *(uint64_t*)0x7fff001fed28 = v3115;

    // 0x1806c14fb: mov qword ptr [rbp - 0x110], rbx
    *(uint8_t*)0x7fff001fed27 = t249;
    *(uint8_t*)0x7fff001fed26 = t250;
    *(uint8_t*)0x7fff001fed25 = t251;
    *(uint8_t*)0x7fff001fed24 = t252;
    *(uint8_t*)0x7fff001fed23 = t253;
    *(uint8_t*)0x7fff001fed22 = t254;
    *(uint8_t*)0x7fff001fed21 = t255;
    *(uint64_t*)0x7fff001fed20 = v3128;

    // 0x1806c150a: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x60;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x4;
    *(uint64_t*)0x7fff001fedc0 = v3141;

    // 0x1806c1516: mov qword ptr [rbp - 0x130], rbx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3154;

    // 0x1806c1525: mov qword ptr [rbp - 0x128], rbx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3167;

    // 0x1806c1534: mov qword ptr [rbp - 0x138], rbx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3180;

    // 0x1806c1543: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = 0xbc;
    *(uint8_t*)0x7fff001fedae = 0xf6;
    *(uint8_t*)0x7fff001fedad = 0xe8;
    *(uint8_t*)0x7fff001fedac = 0xa4;
    *(uint8_t*)0x7fff001fedab = 0x19;
    *(uint8_t*)0x7fff001fedaa = 0xf3;
    *(uint8_t*)0x7fff001feda9 = 0xfe;
    *(uint64_t*)0x7fff001feda8 = v3193;

    // 0x1806c154e: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v3206;

    // 0x1806c1556: mov qword ptr [r10 + rdx], r8
    *(uint8_t*)0x27 = 0x0;
    *(uint8_t*)0x26 = 0x0;
    *(uint8_t*)0x25 = 0x0;
    *(uint8_t*)0x24 = 0x0;
    *(uint8_t*)0x23 = 0x0;
    *(uint8_t*)0x22 = 0x0;
    *(uint8_t*)0x21 = 0x0;
    *(uint64_t*)0x20 = v3206;

    // 0x1806c158d: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0xac;
    *(uint8_t*)0x7fff001fedee = 0x3d;
    *(uint8_t*)0x7fff001feded = 0xc7;
    *(uint8_t*)0x7fff001fedec = 0xa9;
    *(uint8_t*)0x7fff001fedeb = 0x6f;
    *(uint8_t*)0x7fff001fedea = 0x56;
    *(uint8_t*)0x7fff001fede9 = 0x10;
    *(uint64_t*)0x7fff001fede8 = v2809;

    // 0x1806c15a5: mov qword ptr [r10 + rdx], r14
    *(uint8_t*)0x13f = 0x0;
    *(uint8_t*)0x13e = 0x0;
    *(uint8_t*)0x13d = 0x0;
    *(uint8_t*)0x13c = 0x0;
    *(uint8_t*)0x13b = 0x0;
    *(uint8_t*)0x13a = 0x0;
    *(uint8_t*)0x139 = 0x0;
    *(uint64_t*)0x138 = v2805;

    // 0x1806c15b2: cmp r8d, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806c15c8: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806c15f6: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v2874;

    // 0x1806c15fa: movups xmmword ptr [r8 + rdx], xmm0
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x0;
    *(uint8_t*)0x1b = 0x0;
    *(uint8_t*)0x1a = 0x0;
    *(uint8_t*)0x19 = 0x0;
    *(uint8_t*)0x18 = 0x0;
    *(uint8_t*)0x17 = 0x0;
    *(uint8_t*)0x16 = 0x0;
    *(uint8_t*)0x15 = 0x0;
    *(uint8_t*)0x14 = 0x0;
    *(uint8_t*)0x13 = 0x0;
    *(uint8_t*)0x12 = 0x0;
    *(uint8_t*)0x11 = 0x0;
    *(uint128_t*)0x10 = 0x0;

    // 0x1806c15ff: mov qword ptr [rbp - 0x120], r11
    *(uint8_t*)0x7fff001fed17 = t256;
    *(uint8_t*)0x7fff001fed16 = t257;
    *(uint8_t*)0x7fff001fed15 = t258;
    *(uint8_t*)0x7fff001fed14 = t259;
    *(uint8_t*)0x7fff001fed13 = t260;
    *(uint8_t*)0x7fff001fed12 = t261;
    *(uint8_t*)0x7fff001fed11 = t262;
    *(uint64_t*)0x7fff001fed10 = v2807;

    // 0x1806c1623: cmp r8, rsi
    *(bytes<0>*)<sym> = t263;

    // 0x1806c1626: adc ecx, 0
    *(bytes<0>*)<sym> = t264;

    // 0x1806c1705: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3591;

    // 0x1806c1742: mov qword ptr [rbp - 0x118], r14
    *(uint8_t*)0x7fff001fed1f = 0x8d;
    *(uint8_t*)0x7fff001fed1e = 0x78;
    *(uint8_t*)0x7fff001fed1d = 0xec;
    *(uint8_t*)0x7fff001fed1c = 0x8c;
    *(uint8_t*)0x7fff001fed1b = 0x69;
    *(uint8_t*)0x7fff001fed1a = 0x43;
    *(uint8_t*)0x7fff001fed19 = 0x8b;
    *(uint64_t*)0x7fff001fed18 = v3846;

    // 0x1806c1797: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x3e136400563634c8;

    // 0x1806c17a7: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3962;

    // 0x1806c18a1: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xdc1fdf3f1e4096f0;

    // 0x1806c18d0: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4306;

    // 0x1806c18e1: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0x94;
    *(uint8_t*)0x7fff001fed36 = 0x2d;
    *(uint8_t*)0x7fff001fed35 = 0xa0;
    *(uint8_t*)0x7fff001fed34 = 0x2;
    *(uint8_t*)0x7fff001fed33 = 0x37;
    *(uint8_t*)0x7fff001fed32 = 0xb6;
    *(uint8_t*)0x7fff001fed31 = 0xc6;
    *(uint64_t*)0x7fff001fed30 = v4335;

    // 0x1806c19f9: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v2673;

    // 0x1806c1a09: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4678;

    // 0x1806c1a64: and r9d, r14d
    *(bytes<0>*)<sym> = t265;

    // 0x1806c1a67: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = t266;
    *(uint8_t*)0x7fff001fedbe = t267;
    *(uint8_t*)0x7fff001fedbd = t268;
    *(uint8_t*)0x7fff001fedbc = t269;
    *(uint8_t*)0x7fff001fedbb = t270;
    *(uint8_t*)0x7fff001fedba = t271;
    *(uint8_t*)0x7fff001fedb9 = t272;
    *(uint64_t*)0x7fff001fedb8 = v4794;

    // 0x1806c1a86: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x4;
    *(uint64_t*)0x7fff001fed48 = v4822;

    // 0x1806c1aa0: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x18;
    *(uint64_t*)0x7fff001fed60 = v4869;

    // 0x1806c1ab1: cmp rdx, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806c1ab7: cmp rcx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1806c1b6f: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0xfd;
    *(uint8_t*)0x7fff001fee16 = 0xbd;
    *(uint8_t*)0x7fff001fee15 = 0x9f;
    *(uint8_t*)0x7fff001fee14 = 0xb3;
    *(uint64_t*)0x7fff001fee10 = v5142;

    // 0x1806c1b89: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x60;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x4;
    *(uint64_t*)0x7fff001fed68 = v4950;

    // 0x1806c1bbf: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0xed;
    *(uint8_t*)0x7fff001fed7e = 0xa6;
    *(uint8_t*)0x7fff001fed7d = 0x1e;
    *(uint8_t*)0x7fff001fed7c = 0xdf;
    *(uint8_t*)0x7fff001fed7b = 0x2c;
    *(uint8_t*)0x7fff001fed7a = 0x98;
    *(uint8_t*)0x7fff001fed79 = 0xb;
    *(uint64_t*)0x7fff001fed78 = v5242;

    // 0x1806c1bd6: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5266;

    // 0x1806c1c09: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x7c;
    *(uint8_t*)0x7fff001fed56 = 0x45;
    *(uint8_t*)0x7fff001fed55 = 0x4e;
    *(uint8_t*)0x7fff001fed54 = 0xc5;
    *(uint8_t*)0x7fff001fed53 = 0xe2;
    *(uint8_t*)0x7fff001fed52 = 0xa0;
    *(uint8_t*)0x7fff001fed51 = 0xd0;
    *(uint64_t*)0x7fff001fed50 = v5337;

    // 0x1806c1c53: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5428;

    // 0x1806c1c5e: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4709;

    // 0x1806c1c74: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5474;

    // 0x1806c1cde: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5580;

    // 0x1806c1ce5: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t273;
    *(uint8_t*)0x7fff001fee1e = t274;
    *(uint8_t*)0x7fff001fee1d = t275;
    *(uint8_t*)0x7fff001fee1c = t276;
    *(uint8_t*)0x7fff001fee1b = t277;
    *(uint8_t*)0x7fff001fee1a = t278;
    *(uint8_t*)0x7fff001fee19 = t279;
    *(uint64_t*)0x7fff001fee18 = v5644;

    // 0x1806c1d0a: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5697;

    // 0x1806c1d40: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t280;
    *(uint8_t*)0x7fff001fee06 = t281;
    *(uint8_t*)0x7fff001fee05 = t282;
    *(uint8_t*)0x7fff001fee04 = t283;
    *(uint8_t*)0x7fff001fee03 = t284;
    *(uint8_t*)0x7fff001fee02 = t285;
    *(uint8_t*)0x7fff001fee01 = t286;
    *(uint64_t*)0x7fff001fee00 = v5779;

    // 0x1806c1d67: mov dword ptr [rbp - 0x54], ecx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint32_t*)0x7fff001feddc = 0x0;

    // 0x1806c1d83: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5867;

    // 0x1806c1d98: movzx eax, al
    *(bytes<0>*)<sym> = t287;
    *(bytes<0>*)<sym> = t288;

    // 0x1806c1d9f: and r10d, eax
    *(bytes<0>*)<sym> = t289;

    // 0x1806c1da2: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = t290;
    *(uint8_t*)0x7fff001fedf6 = t291;
    *(uint8_t*)0x7fff001fedf5 = t292;
    *(uint8_t*)0x7fff001fedf4 = t293;
    *(uint8_t*)0x7fff001fedf3 = t294;
    *(uint8_t*)0x7fff001fedf2 = t295;
    *(uint8_t*)0x7fff001fedf1 = t296;
    *(uint64_t*)0x7fff001fedf0 = v5910;

    // 0x1806c1dc5: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t297;
    *(uint8_t*)0x7fff001fee0e = t298;
    *(uint8_t*)0x7fff001fee0d = t299;
    *(uint8_t*)0x7fff001fee0c = t300;
    *(uint8_t*)0x7fff001fee0b = t301;
    *(uint8_t*)0x7fff001fee0a = t302;
    *(uint8_t*)0x7fff001fee09 = t303;
    *(uint64_t*)0x7fff001fee08 = v5949;

    // 0x1806c1dcd: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t304;
    *(uint8_t*)0x7fff001fede6 = t305;
    *(uint8_t*)0x7fff001fede5 = t306;
    *(uint8_t*)0x7fff001fede4 = t307;
    *(uint8_t*)0x7fff001fede3 = t308;
    *(uint8_t*)0x7fff001fede2 = t309;
    *(uint8_t*)0x7fff001fede1 = t310;
    *(uint64_t*)0x7fff001fede0 = v5968;

    // 0x1806c1e20: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x1806c1e2f: mov dword ptr [rbp - 0x20], ecx
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x1806c1e35: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806c1e5f: cmp eax, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806c1e72: mov dword ptr [rbp - 0xc], ecx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint32_t*)0x7fff001fee24 = 0x0;

    // 0x1806c1e98: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806c1ead: cmp dword ptr [rbp - 0x20], r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806c1eba: test r11d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806c1ed4: test esi, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806c1ee2: cmp dword ptr [rbp - 0xc], r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806c1ef1: mov qword ptr [r12], r8
    *(uint8_t*)0x7fff001fee47 = t311;
    *(uint8_t*)0x7fff001fee46 = t312;
    *(uint8_t*)0x7fff001fee45 = t313;
    *(uint8_t*)0x7fff001fee44 = t314;
    *(uint8_t*)0x7fff001fee43 = t315;
    *(uint8_t*)0x7fff001fee42 = t316;
    *(uint8_t*)0x7fff001fee41 = t317;
    *(uint64_t*)0x7fff001fee40 = v6483;

    // 0x1806c1ef9: mov qword ptr [r12 + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t318;
    *(uint8_t*)0x7fff001feebe = t319;
    *(uint8_t*)0x7fff001feebd = t320;
    *(uint8_t*)0x7fff001feebc = t321;
    *(uint8_t*)0x7fff001feebb = t322;
    *(uint8_t*)0x7fff001feeba = t323;
    *(uint8_t*)0x7fff001feeb9 = t324;
    *(uint64_t*)0x7fff001feeb8 = v6496;

    // 0x1806c1f44: mov qword ptr [r12 + 0x80], r10
    *(uint8_t*)0x7fff001feec7 = t325;
    *(uint8_t*)0x7fff001feec6 = t326;
    *(uint8_t*)0x7fff001feec5 = t327;
    *(uint8_t*)0x7fff001feec4 = t328;
    *(uint8_t*)0x7fff001feec3 = t329;
    *(uint8_t*)0x7fff001feec2 = t330;
    *(uint8_t*)0x7fff001feec1 = t331;
    *(uint64_t*)0x7fff001feec0 = v6602;

    // 0x1806c1f7a: mov qword ptr [r12 + 0xb8], rdx
    *(uint8_t*)0x7fff001feeff = t332;
    *(uint8_t*)0x7fff001feefe = t333;
    *(uint8_t*)0x7fff001feefd = t334;
    *(uint8_t*)0x7fff001feefc = t335;
    *(uint8_t*)0x7fff001feefb = t336;
    *(uint8_t*)0x7fff001feefa = t337;
    *(uint8_t*)0x7fff001feef9 = t338;
    *(uint64_t*)0x7fff001feef8 = v6653;

    // 0x1806c1fba: cmp rcx, 8
    *(bytes<0>*)<sym> = 0x400;

    // 0x1806c1fcc: mov qword ptr [r12 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t339;
    *(uint8_t*)0x7fff001fef0e = t340;
    *(uint8_t*)0x7fff001fef0d = t341;
    *(uint8_t*)0x7fff001fef0c = t342;
    *(uint8_t*)0x7fff001fef0b = t343;
    *(uint8_t*)0x7fff001fef0a = t344;
    *(uint8_t*)0x7fff001fef09 = t345;
    *(uint64_t*)0x7fff001fef08 = v6684;

    // 0x1806c2099: cmp r8, qword ptr [rbp - 0xe8]
    *(bytes<0>*)<sym> = 0x1de29f06d;

    // 0x1806c20d3: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t346;
    *(uint8_t*)0x7fff001fef3e = t347;
    *(uint8_t*)0x7fff001fef3d = t348;
    *(uint8_t*)0x7fff001fef3c = t349;
    *(uint8_t*)0x7fff001fef3b = t350;
    *(uint8_t*)0x7fff001fef3a = t351;
    *(uint8_t*)0x7fff001fef39 = t352;
    *(uint64_t*)0x7fff001fef38 = v7023;

    // 0x1806c2126: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7108;

    // 0x1806c2182: mov qword ptr [r12 + 0x180], rsi
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v7186;

    // 0x1806c218a: mov qword ptr [r12 + 0x188], rcx
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v7194;

    // 0x1806c21da: cmp rsi, rdx
    *(bytes<0>*)<sym> = t353;

    // 0x1806c21dd: adc edi, 0
    *(bytes<0>*)<sym> = t354;

    // 0x1806c21e0: mov qword ptr [r12 + 0x190], rcx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v7240;

    // 0x1806c22e8: mov qword ptr [r12 + 0x198], r11
    *(uint8_t*)0x7fff001fefdf = t355;
    *(uint8_t*)0x7fff001fefde = t356;
    *(uint8_t*)0x7fff001fefdd = t357;
    *(uint8_t*)0x7fff001fefdc = t358;
    *(uint8_t*)0x7fff001fefdb = t359;
    *(uint8_t*)0x7fff001fefda = t360;
    *(uint8_t*)0x7fff001fefd9 = t361;
    *(uint64_t*)0x7fff001fefd8 = v7591;

    // 0x1806c2329: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x3b;
    *(uint8_t*)0x7fff001fefe6 = 0x8a;
    *(uint8_t*)0x7fff001fefe5 = 0x75;
    *(uint8_t*)0x7fff001fefe4 = 0x6c;
    *(uint8_t*)0x7fff001fefe3 = 0xa0;
    *(uint8_t*)0x7fff001fefe2 = 0xe;
    *(uint8_t*)0x7fff001fefe1 = 0xec;
    *(uint64_t*)0x7fff001fefe0 = v7666;

    // 0x1806c2338: mov qword ptr [r12 + 0x1a8], r10
    *(uint8_t*)0x7fff001fefef = 0x15;
    *(uint8_t*)0x7fff001fefee = 0x6b;
    *(uint8_t*)0x7fff001fefed = 0x68;
    *(uint8_t*)0x7fff001fefec = 0xa3;
    *(uint8_t*)0x7fff001fefeb = 0xc3;
    *(uint8_t*)0x7fff001fefea = 0x1f;
    *(uint8_t*)0x7fff001fefe9 = 0xe8;
    *(uint64_t*)0x7fff001fefe8 = v7685;
```
