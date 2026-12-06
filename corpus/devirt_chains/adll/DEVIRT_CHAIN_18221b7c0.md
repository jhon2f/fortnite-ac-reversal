# Devirtualized pseudocode — chain adll_18221b7c0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18221b7c0` |
| seed | `0xfef22f4e16286ecf` |
| insns_emulated | `1091` |
| expected_insns | `1000` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18005c69d)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18005c69d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 959 |
| raw mem_writes | 1356 |
| stmts after lifting | 2315 |
| constant-only writes before fold | 1404 |
| constant-only writes after fold  | 1404 |
| byte-stores coalesced | 135 |
| stmts killed by DCE | 672 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.04 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x8b49c41cd1dd4635
   rdx = 0xa7caf5fbe425127f
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18005c69d
```

## CSE common sub-expressions

```
    t1 = (v2811 - v2805)
    t2 = (v3468 - v3470)
    t3 = (v4044 - v4046)
    t4 = (v4048 - v4075)
    t5 = (v4090 + v4082)
    t6 = (v4075 + v4046)
    t7 = (v4686 ^ v4682)
    t8 = (v4688 * v4682)
    t9 = (v4699 >> 0x3c)
   t10 = (v4708 >> 0x20)
   t11 = (v4710 >> (zext<64>(extract<7:0>(v4701)) & 0x3f))
   t12 = (v4717 ^ v4695)
   t13 = (v4755 * v4682)
   t14 = (v4768 ^ v4766)
   t15 = (v4770 * v4766)
   t16 = (v4781 >> 0x3c)
   t17 = (v4790 >> 0x20)
   t18 = (v4792 >> (zext<64>(extract<7:0>(v4783)) & 0x3f))
   t19 = (v4799 ^ v4777)
   t20 = (v4806 * v4766)
   t21 = (v4762 ^ v4813)
   t22 = (v4826 ^ v4824)
   t23 = (v4830 * v4824)
   t24 = (v4841 >> 0x3c)
   t25 = (v4850 >> 0x20)
   t26 = (v4852 >> (zext<64>(extract<7:0>(v4843)) & 0x3f))
   t27 = (v4866 ^ v4817)
   t28 = (v4859 ^ v4837)
   t29 = (v4875 * v4824)
   t30 = (v4882 ^ v4813)
   t31 = (v4893 ^ v4886)
   t32 = (v4895 | v4868)
   t33 = concat(extract<63:8>(v4946), ((v4951 == 1) ? 0x1 : 0x0))
   t34 = (v4957 ^ v4955)
   t35 = (v4961 * v4955)
   t36 = (v4972 >> 0x3c)
   t37 = (v4981 >> 0x20)
   t38 = (v4983 >> (zext<64>(extract<7:0>(v4974)) & 0x3f))
   t39 = concat(extract<63:8>(v4946), 0x0)
   t40 = (v4990 ^ v4968)
   t41 = (v5019 * v4955)
   t42 = (v5026 ^ v4813)
   t43 = concat(0x0, ((v5052 == 1) ? 0x1 : 0x0))
   t44 = (v5081 ^ v5079)
   t45 = (v5083 * v5079)
   t46 = (v5094 >> 0x3c)
   t47 = (v5103 >> 0x20)
   t48 = (v5105 >> (zext<64>(extract<7:0>(v5096)) & 0x3f))
   t49 = (v5112 ^ v5090)
   t50 = (v5139 * v5079)
   t51 = (v5146 ^ v4813)
   t52 = (v5186 + v5178)
   t53 = (v5642 ^ v5638)
   t54 = (v5644 * v5638)
   t55 = (v5655 >> 0x3c)
   t56 = (v5664 >> 0x20)
   t57 = (v5666 >> (zext<64>(extract<7:0>(v5657)) & 0x3f))
   t58 = (v5673 ^ v5651)
   t59 = (v5689 ^ v5687)
   t60 = (v5691 * v5687)
   t61 = (v5702 >> 0x3c)
   t62 = (v5711 >> 0x20)
   t63 = (v5713 >> (zext<64>(extract<7:0>(v5704)) & 0x3f))
   t64 = (v5680 * v5638)
   t65 = (v5720 ^ v5698)
   t66 = (v5731 * v5687)
   t67 = (v5738 ^ v5727)
   t68 = (v5751 ^ v5749)
   t69 = (v5753 * v5749)
   t70 = (v5764 >> 0x3c)
   t71 = (v5773 >> 0x20)
   t72 = (v5775 >> (zext<64>(extract<7:0>(v5766)) & 0x3f))
   t73 = (v5789 ^ v5742)
   t74 = (v5782 ^ v5760)
   t75 = (v5798 * v5749)
   t76 = (v5805 ^ v5727)
   t77 = (v5816 ^ v5809)
   t78 = (v5818 | v5791)
   t79 = concat(0x0, ((v5882 == 1) ? 0x1 : 0x0))
   t80 = (v5895 ^ v5893)
   t81 = (v5897 * v5893)
   t82 = (v5908 >> 0x3c)
   t83 = (v5917 >> 0x20)
   t84 = (v5919 >> (zext<64>(extract<7:0>(v5910)) & 0x3f))
   t85 = (v5926 ^ v5904)
   t86 = (v5933 * v5893)
   t87 = (v5940 ^ v5727)
   t88 = concat(0x0, ((v5966 == 1) ? 0x1 : 0x0))
   t89 = (v5640 ^ v5989)
   t90 = (v5991 * v5989)
   t91 = (v6002 >> 0x3c)
   t92 = (v6011 >> 0x20)
   t93 = (v6013 >> (zext<64>(extract<7:0>(v6004)) & 0x3f))
   t94 = (v6020 ^ v5998)
   t95 = (v6036 * v5989)
   t96 = (v6043 ^ v5727)
   t97 = (v6099 + v6091)
   t98 = (v6186 - v6184)
   t99 = (v6188 - v6177)
  t100 = (v6204 + v6196)
  t101 = (v6256 - v6254)
  t102 = (v6266 + v6258)
  t103 = (v6545 + v6539)
  t104 = (v6587 - v6585)
  t105 = (v6616 - v6585)
  t106 = (v6646 - v6501)
  t107 = (v6650 - v6658)
  t108 = (v6668 + v6660)
  t109 = (v6678 + v6692)
  t110 = (v6776 - v6778)
  t111 = (v6780 + v6788)
  t112 = (v6878 - v6880)
  t113 = (v6909 - v6896)
  t114 = (v7554 - v5058)
  t115 = (v7673 - v7675)
  t116 = (v7695 + v7687)
  t117 = extract<63:56>(v2056)
  t118 = extract<55:48>(v2056)
  t119 = extract<47:40>(v2056)
  t120 = extract<39:32>(v2056)
  t121 = extract<31:24>(v2056)
  t122 = extract<23:16>(v2056)
  t123 = extract<15:8>(v2056)
  t124 = extract<63:56>(v2055)
  t125 = extract<55:48>(v2055)
  t126 = extract<47:40>(v2055)
  t127 = extract<39:32>(v2055)
  t128 = extract<31:24>(v2055)
  t129 = extract<23:16>(v2055)
  t130 = extract<15:8>(v2055)
  t131 = extract<63:56>(v2049)
  t132 = extract<55:48>(v2049)
  t133 = extract<47:40>(v2049)
  t134 = extract<39:32>(v2049)
  t135 = extract<31:24>(v2049)
  t136 = extract<23:16>(v2049)
  t137 = extract<15:8>(v2049)
  t138 = extract<63:56>(v2053)
  t139 = extract<55:48>(v2053)
  t140 = extract<47:40>(v2053)
  t141 = extract<39:32>(v2053)
  t142 = extract<31:24>(v2053)
  t143 = extract<23:16>(v2053)
  t144 = extract<15:8>(v2053)
  t145 = extract<63:56>(v2054)
  t146 = extract<55:48>(v2054)
  t147 = extract<47:40>(v2054)
  t148 = extract<39:32>(v2054)
  t149 = extract<31:24>(v2054)
  t150 = extract<23:16>(v2054)
  t151 = extract<15:8>(v2054)
  t152 = extract<63:56>(v2050)
  t153 = extract<55:48>(v2050)
  t154 = extract<47:40>(v2050)
  t155 = extract<39:32>(v2050)
  t156 = extract<31:24>(v2050)
  t157 = extract<23:16>(v2050)
  t158 = extract<15:8>(v2050)
  t159 = extract<63:56>(v2059)
  t160 = extract<55:48>(v2059)
  t161 = extract<47:40>(v2059)
  t162 = extract<39:32>(v2059)
  t163 = extract<31:24>(v2059)
  t164 = extract<23:16>(v2059)
  t165 = extract<15:8>(v2059)
  t166 = extract<63:56>(v2058)
  t167 = extract<55:48>(v2058)
  t168 = extract<47:40>(v2058)
  t169 = extract<39:32>(v2058)
  t170 = extract<31:24>(v2058)
  t171 = extract<23:16>(v2058)
  t172 = extract<15:8>(v2058)
  t173 = extract<63:56>(v2057)
  t174 = extract<55:48>(v2057)
  t175 = extract<47:40>(v2057)
  t176 = extract<39:32>(v2057)
  t177 = extract<31:24>(v2057)
  t178 = extract<23:16>(v2057)
  t179 = extract<15:8>(v2057)
  t180 = extract<63:56>(v2048)
  t181 = extract<55:48>(v2048)
  t182 = extract<47:40>(v2048)
  t183 = extract<39:32>(v2048)
  t184 = extract<31:24>(v2048)
  t185 = extract<23:16>(v2048)
  t186 = extract<15:8>(v2048)
  t187 = extract<63:56>(v2051)
  t188 = extract<55:48>(v2051)
  t189 = extract<47:40>(v2051)
  t190 = extract<39:32>(v2051)
  t191 = extract<31:24>(v2051)
  t192 = extract<23:16>(v2051)
  t193 = extract<15:8>(v2051)
  t194 = extract<63:56>(v2805)
  t195 = extract<55:48>(v2805)
  t196 = extract<47:40>(v2805)
  t197 = extract<39:32>(v2805)
  t198 = extract<31:24>(v2805)
  t199 = extract<23:16>(v2805)
  t200 = extract<15:8>(v2805)
  t201 = extract<63:56>(v2851)
  t202 = extract<55:48>(v2851)
  t203 = extract<47:40>(v2851)
  t204 = extract<39:32>(v2851)
  t205 = extract<31:24>(v2851)
  t206 = extract<23:16>(v2851)
  t207 = extract<15:8>(v2851)
  t208 = extract<63:56>(v2992)
  t209 = extract<55:48>(v2992)
  t210 = extract<47:40>(v2992)
  t211 = extract<39:32>(v2992)
  t212 = extract<31:24>(v2992)
  t213 = extract<23:16>(v2992)
  t214 = extract<15:8>(v2992)
  t215 = extract<63:56>(v3005)
  t216 = extract<55:48>(v3005)
  t217 = extract<47:40>(v3005)
  t218 = extract<39:32>(v3005)
  t219 = extract<31:24>(v3005)
  t220 = extract<23:16>(v3005)
  t221 = extract<15:8>(v3005)
  t222 = extract<63:56>(v3018)
  t223 = extract<55:48>(v3018)
  t224 = extract<47:40>(v3018)
  t225 = extract<39:32>(v3018)
  t226 = extract<31:24>(v3018)
  t227 = extract<23:16>(v3018)
  t228 = extract<15:8>(v3018)
  t229 = extract<63:56>(v3031)
  t230 = extract<55:48>(v3031)
  t231 = extract<47:40>(v3031)
  t232 = extract<39:32>(v3031)
  t233 = extract<31:24>(v3031)
  t234 = extract<23:16>(v3031)
  t235 = extract<15:8>(v3031)
  t236 = extract<63:56>(v3044)
  t237 = extract<55:48>(v3044)
  t238 = extract<47:40>(v3044)
  t239 = extract<39:32>(v3044)
  t240 = extract<31:24>(v3044)
  t241 = extract<23:16>(v3044)
  t242 = extract<15:8>(v3044)
  t243 = extract<63:56>(v3057)
  t244 = extract<55:48>(v3057)
  t245 = extract<47:40>(v3057)
  t246 = extract<39:32>(v3057)
  t247 = extract<31:24>(v3057)
  t248 = extract<23:16>(v3057)
  t249 = extract<15:8>(v3057)
  t250 = extract<63:56>(v3070)
  t251 = extract<55:48>(v3070)
  t252 = extract<47:40>(v3070)
  t253 = extract<39:32>(v3070)
  t254 = extract<31:24>(v3070)
  t255 = extract<23:16>(v3070)
  t256 = extract<15:8>(v3070)
  t257 = extract<63:56>(v3096)
  t258 = extract<55:48>(v3096)
  t259 = extract<47:40>(v3096)
  t260 = extract<39:32>(v3096)
  t261 = extract<31:24>(v3096)
  t262 = extract<23:16>(v3096)
  t263 = extract<15:8>(v3096)
  t264 = extract<63:56>(v3109)
  t265 = extract<55:48>(v3109)
  t266 = extract<47:40>(v3109)
  t267 = extract<39:32>(v3109)
  t268 = extract<31:24>(v3109)
  t269 = extract<23:16>(v3109)
  t270 = extract<15:8>(v3109)
  t271 = (v5030 - v5037)
  t272 = extract<63:56>(v5150)
  t273 = extract<55:48>(v5150)
  t274 = extract<47:40>(v5150)
  t275 = extract<39:32>(v5150)
  t276 = extract<31:24>(v5150)
  t277 = extract<23:16>(v5150)
  t278 = extract<15:8>(v5150)
  t279 = (v5944 - v5951)
  t280 = extract<63:56>(v6047)
  t281 = extract<55:48>(v6047)
  t282 = extract<47:40>(v6047)
  t283 = extract<39:32>(v6047)
  t284 = extract<31:24>(v6047)
  t285 = extract<23:16>(v6047)
  t286 = extract<15:8>(v6047)
  t287 = extract<63:56>(v6553)
  t288 = extract<55:48>(v6553)
  t289 = extract<47:40>(v6553)
  t290 = extract<39:32>(v6553)
  t291 = extract<31:24>(v6553)
  t292 = extract<23:16>(v6553)
  t293 = extract<15:8>(v6553)
  t294 = extract<63:56>(v6589)
  t295 = extract<55:48>(v6589)
  t296 = extract<47:40>(v6589)
  t297 = extract<39:32>(v6589)
  t298 = extract<31:24>(v6589)
  t299 = extract<23:16>(v6589)
  t300 = extract<15:8>(v6589)
  t301 = extract<63:56>(v6700)
  t302 = extract<55:48>(v6700)
  t303 = extract<47:40>(v6700)
  t304 = extract<39:32>(v6700)
  t305 = extract<31:24>(v6700)
  t306 = extract<23:16>(v6700)
  t307 = extract<15:8>(v6700)
  t308 = extract<63:56>(v6723)
  t309 = extract<55:48>(v6723)
  t310 = extract<47:40>(v6723)
  t311 = extract<39:32>(v6723)
  t312 = extract<31:24>(v6723)
  t313 = extract<23:16>(v6723)
  t314 = extract<15:8>(v6723)
  t315 = extract<63:56>(v6790)
  t316 = extract<55:48>(v6790)
  t317 = extract<47:40>(v6790)
  t318 = extract<39:32>(v6790)
  t319 = extract<31:24>(v6790)
  t320 = extract<23:16>(v6790)
  t321 = extract<15:8>(v6790)
  t322 = extract<63:56>(v6954)
  t323 = extract<55:48>(v6954)
  t324 = extract<47:40>(v6954)
  t325 = extract<39:32>(v6954)
  t326 = extract<31:24>(v6954)
  t327 = extract<23:16>(v6954)
  t328 = extract<15:8>(v6954)
  t329 = extract<63:56>(v6994)
  t330 = extract<55:48>(v6994)
  t331 = extract<47:40>(v6994)
  t332 = extract<39:32>(v6994)
  t333 = extract<31:24>(v6994)
  t334 = extract<23:16>(v6994)
  t335 = extract<15:8>(v6994)
  t336 = extract<63:56>(v7025)
  t337 = extract<55:48>(v7025)
  t338 = extract<47:40>(v7025)
  t339 = extract<39:32>(v7025)
  t340 = extract<31:24>(v7025)
  t341 = extract<23:16>(v7025)
  t342 = extract<15:8>(v7025)
  t343 = extract<63:56>(v7287)
  t344 = extract<55:48>(v7287)
  t345 = extract<47:40>(v7287)
  t346 = extract<39:32>(v7287)
  t347 = extract<31:24>(v7287)
  t348 = extract<23:16>(v7287)
  t349 = extract<15:8>(v7287)
  t350 = extract<63:56>(v8018)
  t351 = extract<55:48>(v8018)
  t352 = extract<47:40>(v8018)
  t353 = extract<39:32>(v8018)
  t354 = extract<31:24>(v8018)
  t355 = extract<23:16>(v8018)
  t356 = extract<15:8>(v8018)
  t357 = extract<63:56>(v8008)
  t358 = extract<55:48>(v8008)
  t359 = extract<47:40>(v8008)
  t360 = extract<39:32>(v8008)
  t361 = extract<31:24>(v8008)
  t362 = extract<23:16>(v8008)
  t363 = extract<15:8>(v8008)
  t364 = extract<63:56>(v7974)
  t365 = extract<55:48>(v7974)
  t366 = extract<47:40>(v7974)
  t367 = extract<39:32>(v7974)
  t368 = extract<31:24>(v7974)
  t369 = extract<23:16>(v7974)
  t370 = extract<15:8>(v7974)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18221a0f4: pop rax
    rax = v2497;

    // 0x18221a122: pop rbx
    rbx = v2056;

    // 0x18221a123: pop rax
    rax = v2598;

    // 0x1822f1cbe: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18225a59b: mov rbp, rsp
    rbp = v2770;

    // 0x18225a5a5: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18225a5b0: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x18225a5b5: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x18225a5c4: mov rax, r13
    rax = v2809;

    // 0x18225a5c7: sub rax, rdx
    rax = t1;

    // 0x18225a5e5: mov rcx, qword ptr [r12 + 8]
    rcx = v2056;

    // 0x18225a61b: mov r8, rsi
    r8 = v2911;

    // 0x18225a656: mov rbx, rsi
    rbx = v2911;

    // 0x18225a659: or rcx, r15
    rcx = v2849;

    // 0x18225a664: mov rcx, qword ptr [r12 + 0x28]
    rcx = v2055;

    // 0x18225a670: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2049;

    // 0x18225a679: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2053;

    // 0x18225a682: mov rcx, qword ptr [r12 + 0x68]
    rcx = v2050;

    // 0x18225a68b: mov rcx, qword ptr [r12 + 0xd8]
    rcx = v2059;

    // 0x18225a69a: mov rcx, qword ptr [r12 + 0x118]
    rcx = v2058;

    // 0x18225a6a9: mov rcx, qword ptr [r12 + 0x130]
    rcx = v2057;

    // 0x18225a6b5: mov rcx, qword ptr [r12 + 0x148]
    rcx = v2484;

    // 0x18225a6c4: mov rcx, qword ptr [r12 + 0x160]
    rcx = v2048;

    // 0x18225a6d0: mov rcx, qword ptr [r12 + 0x168]
    rcx = v2051;

    // 0x18225a6df: mov rcx, qword ptr [r12 + 0x188]
    rcx = v2598;

    // 0x18225a6eb: mov rdi, qword ptr [r12 + 0x190]
    rdi = v2652;

    // 0x18225a6f7: mov r8, rsi
    r8 = v3137;

    // 0x18225a71b: or r8, rax
    r8 = v3152;

    // 0x18225a728: mov rdx, rsi
    rdx = v3137;

    // 0x18225a731: mov rax, r13
    rax = v2809;

    // 0x18225a737: mov r10, rax
    r10 = v3209;

    // 0x18225a73e: mov rcx, rbx
    rcx = v2968;

    // 0x18225a741: mov rbx, rsi
    rbx = v3137;

    // 0x18225a752: or rbx, r9
    rbx = v3200;

    // 0x18225a758: add r8, r10
    r8 = v3182;

    // 0x18225a75b: sub rbx, r10
    rbx = v3264;

    // 0x18225a75e: sub rax, r10
    rax = v3209;

    // 0x18225a765: add r8, rbx
    r8 = v3272;

    // 0x18225a768: sub rax, rbx
    rax = v3288;

    // 0x18225a7a9: add r9, r10
    r9 = v3362;

    // 0x18225a7ac: mov rbx, r15
    rbx = v2849;

    // 0x18225a7f9: add rdx, r8
    rdx = v3448;

    // 0x18225a7fc: mov rax, r13
    rax = v2809;

    // 0x18225a7ff: mov r15, qword ptr [rbp - 0x18]
    r15 = v2851;

    // 0x18225a803: sub rax, r15
    rax = t2;

    // 0x18225a81c: mov rdx, r13
    rdx = v2809;

    // 0x18225a832: mov rdx, rax
    rdx = v3524;

    // 0x18225a849: sub r8, rdx
    r8 = v3547;

    // 0x18225a859: sub rax, rdx
    rax = v3524;

    // 0x18225a866: add r9, rdx
    r9 = v3581;

    // 0x18225a86d: sub rax, r10
    rax = v3573;

    // 0x18225a870: add r9, r10
    r9 = v3600;

    // 0x18225a877: add r9, rax
    r9 = v3620;

    // 0x18225a8d9: mov r8, rcx
    r8 = v3223;

    // 0x18225a8e0: add r15, rax
    r15 = v3700;

    // 0x18225a918: sub rax, rdx
    rax = v3799;

    // 0x18225a92b: add r15, rdx
    r15 = v3825;

    // 0x18225a932: add r15, r10
    r15 = v3833;

    // 0x18225a946: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3122;

    // 0x18225a94d: mov r10, rax
    r10 = v3866;

    // 0x18225a95d: mov r15, rax
    r15 = v3887;

    // 0x18225a960: mov rdx, rax
    rdx = v3887;

    // 0x18225a989: sub rax, r15
    rax = v3934;

    // 0x18225a99d: mov rax, rdx
    rax = v3897;

    // 0x18225a9a0: sub rax, r15
    rax = v3975;

    // 0x18225a9a3: sub rax, rcx
    rax = v3977;

    // 0x18225a9ba: add r15, rdx
    r15 = v3995;

    // 0x18225a9bd: add r15, rcx
    r15 = v4014;

    // 0x18225a9c4: add r15, rax
    r15 = v4022;

    // 0x18225a9c7: mov rdi, r13
    rdi = v2809;

    // 0x18225a9ca: mov rcx, r13
    rcx = v2809;

    // 0x18225a9cd: mov r14, qword ptr [rbp - 0x28]
    r14 = v3018;

    // 0x18225a9d1: sub rcx, r14
    rcx = t3;

    // 0x18225a9d4: mov rax, qword ptr [rbp - 8]
    rax = v2970;

    // 0x18225a9ed: sub rcx, r13
    rcx = t4;

    // 0x18225a9fa: add rax, rcx
    rax = t5;

    // 0x18225a9fd: mov rcx, rax
    rcx = v4092;

    // 0x18225aa11: mov r8, r11
    r8 = v2807;

    // 0x18225aa1b: sub rdx, rcx
    rdx = v4128;

    // 0x18225aa2b: sub rax, rcx
    rax = v4092;

    // 0x18225aa2e: add r13, r14
    r13 = t6;

    // 0x18225aa31: add r13, rcx
    r13 = v4162;

    // 0x18225aa34: mov r11, qword ptr [rbp - 0x10]
    r11 = v2932;

    // 0x18225aa3c: sub rax, r10
    rax = v4154;

    // 0x18225aa3f: add r13, r10
    r13 = v4170;

    // 0x18225aa46: mov r14, rbx
    r14 = v3382;

    // 0x18225aa4d: add r13, rax
    r13 = v4192;

    // 0x18225aa5d: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3135;

    // 0x18225aa77: mov r8, rax
    r8 = v4254;

    // 0x18225aa84: mov rdx, rsi
    rdx = v3137;

    // 0x18225aa87: xor rdx, rax
    rdx = v4264;

    // 0x18225aa8e: mov rcx, rdx
    rcx = v4275;

    // 0x18225aa95: mov rbx, rdx
    rbx = v4275;

    // 0x18225aaac: mov r10, rsi
    r10 = v3137;

    // 0x18225aaaf: xor r10, rdx
    r10 = v4311;

    // 0x18225aab6: mov rcx, r10
    rcx = v4322;

    // 0x18225aabd: mov rdi, r10
    rdi = v4322;

    // 0x18225aadc: mov rdx, rsi
    rdx = v3137;

    // 0x18225aadf: xor rdx, rax
    rdx = v4366;

    // 0x18225aae6: mov rcx, rdx
    rcx = v4377;

    // 0x18225aaed: mov r10, rdx
    r10 = v4377;

    // 0x18225ab18: mov r10, rsi
    r10 = v3137;

    // 0x18225ab1b: xor r10, rdx
    r10 = v4433;

    // 0x18225ab22: mov rcx, r10
    rcx = v4444;

    // 0x18225ab30: mov r12, r10
    r12 = v4444;

    // 0x18225ab51: mov r12, qword ptr [rbp - 0x60]
    r12 = v3679;

    // 0x18225ab71: add r12, rdx
    r12 = v4519;

    // 0x18225aba5: xor rsi, rax
    rsi = v4605;

    // 0x18225abac: mov rcx, rsi
    rcx = v4614;

    // 0x18225abb3: mov rdi, rsi
    rdi = v4614;

    // 0x18225abd9: mov rbx, rcx
    rbx = v4678;

    // 0x18225abe6: mov r8, qword ptr [rbp - 0x30]
    r8 = v3070;

    // 0x18225abea: mov rsi, r8
    rsi = v4684;

    // 0x18225abed: xor rsi, rax
    rsi = t7;

    // 0x18225abf0: imul rsi, rax
    rsi = t8;

    // 0x18225abf4: mov rcx, rsi
    rcx = v4695;

    // 0x18225abf7: shr rcx, 0x3c
    rcx = t9;

    // 0x18225abfb: mov rdi, rsi
    rdi = v4695;

    // 0x18225abfe: shr rdi, 0x20
    rdi = t10;

    // 0x18225ac02: shr rdi, cl
    rdi = t11;

    // 0x18225ac1c: xor rdi, rsi
    rdi = t12;

    // 0x18225ac1f: imul rdi, rax
    rdi = t13;

    // 0x18225ac2d: mov rdx, r8
    rdx = v4684;

    // 0x18225ac30: xor rdx, rax
    rdx = t14;

    // 0x18225ac33: imul rdx, rax
    rdx = t15;

    // 0x18225ac37: mov rcx, rdx
    rcx = v4777;

    // 0x18225ac3a: shr rcx, 0x3c
    rcx = t16;

    // 0x18225ac3e: mov r9, rdx
    r9 = v4777;

    // 0x18225ac41: shr r9, 0x20
    r9 = t17;

    // 0x18225ac45: shr r9, cl
    r9 = t18;

    // 0x18225ac48: xor r9, rdx
    r9 = t19;

    // 0x18225ac4b: imul r9, rax
    r9 = t20;

    // 0x18225ac4f: xor rdi, r9
    rdi = t21;

    // 0x18225ac5c: mov rdx, r8
    rdx = v4684;

    // 0x18225ac5f: mov r11, r8
    r11 = v4684;

    // 0x18225ac62: xor rdx, rax
    rdx = t22;

    // 0x18225ac65: imul rdx, rax
    rdx = t23;

    // 0x18225ac69: mov rcx, rdx
    rcx = v4837;

    // 0x18225ac6c: shr rcx, 0x3c
    rcx = t24;

    // 0x18225ac70: mov rsi, rdx
    rsi = v4837;

    // 0x18225ac73: shr rsi, 0x20
    rsi = t25;

    // 0x18225ac77: shr rsi, cl
    rsi = t26;

    // 0x18225ac84: xor rcx, rdi
    rcx = t27;

    // 0x18225ac87: xor rsi, rdx
    rsi = t28;

    // 0x18225ac8a: imul rsi, rax
    rsi = t29;

    // 0x18225ac8e: xor rsi, r9
    rsi = t30;

    // 0x18225ac9b: xor rax, rsi
    rax = t31;

    // 0x18225aca2: mov r8, qword ptr [rbp - 0x88]
    r8 = v3734;

    // 0x18225acac: mov r12, qword ptr [rbp - 0x48]
    r12 = v2807;

    // 0x18225acbd: sub rdi, r10
    rdi = v4919;

    // 0x18225acce: or rax, rcx
    rax = t32;

    // 0x18225acd1: sete al
    rax = t33;

    // 0x18225acde: mov rsi, r11
    rsi = v4828;

    // 0x18225ace1: mov r14, r11
    r14 = v4828;

    // 0x18225ace4: xor rsi, rdx
    rsi = t34;

    // 0x18225ace7: imul rsi, rdx
    rsi = t35;

    // 0x18225aceb: mov rcx, rsi
    rcx = v4968;

    // 0x18225acee: shr rcx, 0x3c
    rcx = t36;

    // 0x18225acf2: mov rbx, rsi
    rbx = v4968;

    // 0x18225acf5: shr rbx, 0x20
    rbx = t37;

    // 0x18225acf9: shr rbx, cl
    rbx = t38;

    // 0x18225ad06: mov r11, qword ptr [rbp - 0x50]
    r11 = v3845;

    // 0x18225ad0e: and al, r8b
    rax = t39;

    // 0x18225ad11: xor rbx, rsi
    rbx = t40;

    // 0x18225ad14: imul rbx, rdx
    rbx = t41;

    // 0x18225ad18: xor rbx, r9
    rbx = t42;

    // 0x18225ad2a: mov rcx, qword ptr [rbp - 8]
    rcx = v4058;

    // 0x18225ad2e: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3018;

    // 0x18225ad32: mov rcx, qword ptr [rcx + rsi]
    rcx = v3460;

    // 0x18225ad48: sete dl
    rdx = t43;

    // 0x18225ad4b: mov rbx, rdx
    rbx = v5075;

    // 0x18225ad58: mov r8, r14
    r8 = v4959;

    // 0x18225ad5b: xor r8, rsi
    r8 = t44;

    // 0x18225ad5e: imul r8, rsi
    r8 = t45;

    // 0x18225ad62: mov rcx, r8
    rcx = v5090;

    // 0x18225ad65: shr rcx, 0x3c
    rcx = t46;

    // 0x18225ad69: mov rdx, r8
    rdx = v5090;

    // 0x18225ad6c: shr rdx, 0x20
    rdx = t47;

    // 0x18225ad70: shr rdx, cl
    rdx = t48;

    // 0x18225ad7f: xor rdx, r8
    rdx = t49;

    // 0x18225ad82: imul rdx, rsi
    rdx = t50;

    // 0x18225ad86: xor rdx, r9
    rdx = t51;

    // 0x18225ad8d: add rdi, r10
    rdi = v4902;

    // 0x18225ad90: mov rax, rdx
    rax = v5150;

    // 0x18225ad93: sub rax, rdi
    rax = v5176;

    // 0x18225ada0: add r14, rax
    r14 = t52;

    // 0x18225ada7: add r14, rdi
    r14 = v5168;

    // 0x18225adb4: mov rdi, r15
    rdi = v5073;

    // 0x18225adb7: xor rdi, rax
    rdi = v5208;

    // 0x18225adbe: mov rcx, rdi
    rcx = v5219;

    // 0x18225adc5: mov r8, rdi
    r8 = v5219;

    // 0x18225adcc: shr r8, cl
    r8 = v5234;

    // 0x18225add9: mov r9, r15
    r9 = v5073;

    // 0x18225addc: xor r9, rsi
    r9 = v5248;

    // 0x18225ade3: mov rcx, r9
    rcx = v5259;

    // 0x18225adea: mov r10, r9
    r10 = v5259;

    // 0x18225ae1c: mov rdi, r15
    rdi = v5073;

    // 0x18225ae1f: xor rdi, rsi
    rdi = v5326;

    // 0x18225ae26: mov rcx, rdi
    rcx = v5337;

    // 0x18225ae2d: mov r9, rdi
    r9 = v5337;

    // 0x18225ae51: mov rdx, r12
    rdx = v4910;

    // 0x18225ae54: mov r10, qword ptr [rbp - 0x10]
    r10 = v2932;

    // 0x18225ae65: sub r13, r14
    r13 = v5406;

    // 0x18225ae87: mov rdi, r15
    rdi = v5073;

    // 0x18225ae8a: xor rdi, rsi
    rdi = v5442;

    // 0x18225ae91: mov rcx, rdi
    rcx = v5464;

    // 0x18225ae98: mov r9, rdi
    r9 = v5464;

    // 0x18225aed7: mov rsi, r15
    rsi = v5073;

    // 0x18225aeda: xor rsi, rax
    rsi = v5552;

    // 0x18225aee1: mov rcx, rsi
    rcx = v5563;

    // 0x18225aee8: mov r11, rsi
    r11 = v5563;

    // 0x18225aefc: mov rcx, r11
    rcx = v5603;

    // 0x18225aeff: sub rcx, r14
    rcx = v5610;

    // 0x18225af02: sub rcx, r13
    rcx = v5612;

    // 0x18225af1c: mov rax, qword ptr [rbp - 0x30]
    rax = v3070;

    // 0x18225af20: mov rsi, rax
    rsi = v5640;

    // 0x18225af23: xor rsi, rdi
    rsi = t53;

    // 0x18225af26: imul rsi, rdi
    rsi = t54;

    // 0x18225af2a: mov rcx, rsi
    rcx = v5651;

    // 0x18225af2d: shr rcx, 0x3c
    rcx = t55;

    // 0x18225af31: mov r8, rsi
    r8 = v5651;

    // 0x18225af34: shr r8, 0x20
    r8 = t56;

    // 0x18225af38: shr r8, cl
    r8 = t57;

    // 0x18225af3b: xor r8, rsi
    r8 = t58;

    // 0x18225af48: mov rbx, rax
    rbx = v5640;

    // 0x18225af4b: xor rbx, rsi
    rbx = t59;

    // 0x18225af4e: imul rbx, rsi
    rbx = t60;

    // 0x18225af52: mov rcx, rbx
    rcx = v5698;

    // 0x18225af55: shr rcx, 0x3c
    rcx = t61;

    // 0x18225af59: mov r10, rbx
    r10 = v5698;

    // 0x18225af5c: shr r10, 0x20
    r10 = t62;

    // 0x18225af60: shr r10, cl
    r10 = t63;

    // 0x18225af63: imul r8, rdi
    r8 = t64;

    // 0x18225af67: xor r10, rbx
    r10 = t65;

    // 0x18225af6a: imul r10, rsi
    r10 = t66;

    // 0x18225af6e: xor r10, r8
    r10 = t67;

    // 0x18225af7b: mov rdi, rax
    rdi = v5640;

    // 0x18225af7e: xor rdi, rsi
    rdi = t68;

    // 0x18225af81: imul rdi, rsi
    rdi = t69;

    // 0x18225af85: mov rcx, rdi
    rcx = v5760;

    // 0x18225af88: shr rcx, 0x3c
    rcx = t70;

    // 0x18225af8c: mov rbx, rdi
    rbx = v5760;

    // 0x18225af8f: shr rbx, 0x20
    rbx = t71;

    // 0x18225af93: shr rbx, cl
    rbx = t72;

    // 0x18225afa0: xor rcx, r10
    rcx = t73;

    // 0x18225afa3: xor rbx, rdi
    rbx = t74;

    // 0x18225afa6: imul rbx, rsi
    rbx = t75;

    // 0x18225afaa: xor rbx, r8
    rbx = t76;

    // 0x18225afb7: xor rsi, rbx
    rsi = t77;

    // 0x18225afc1: mov r15, qword ptr [rbp - 0x70]
    r15 = v3382;

    // 0x18225afcc: add rdi, r14
    rdi = v5200;

    // 0x18225afd9: sub r10, rdi
    r10 = v5850;

    // 0x18225afe7: or rsi, rcx
    rsi = t78;

    // 0x18225afea: sete bl
    rbx = t79;

    // 0x18225affa: mov r15, rax
    r15 = v5640;

    // 0x18225affd: xor r15, rsi
    r15 = t80;

    // 0x18225b000: imul r15, rsi
    r15 = t81;

    // 0x18225b004: mov rcx, r15
    rcx = v5904;

    // 0x18225b007: shr rcx, 0x3c
    rcx = t82;

    // 0x18225b00b: mov r12, r15
    r12 = v5904;

    // 0x18225b00e: shr r12, 0x20
    r12 = t83;

    // 0x18225b012: shr r12, cl
    r12 = t84;

    // 0x18225b015: xor r12, r15
    r12 = t85;

    // 0x18225b018: imul r12, rsi
    r12 = t86;

    // 0x18225b01c: xor r12, r8
    r12 = t87;

    // 0x18225b035: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4546;

    // 0x18225b040: sete sil
    rsi = t88;

    // 0x18225b044: mov rdx, rsi
    rdx = v5985;

    // 0x18225b051: xor rax, rsi
    rax = t89;

    // 0x18225b054: imul rax, rsi
    rax = t90;

    // 0x18225b058: mov rcx, rax
    rcx = v5998;

    // 0x18225b05b: shr rcx, 0x3c
    rcx = t91;

    // 0x18225b05f: mov r12, rax
    r12 = v5998;

    // 0x18225b062: shr r12, 0x20
    r12 = t92;

    // 0x18225b066: shr r12, cl
    r12 = t93;

    // 0x18225b06e: xor r12, rax
    r12 = t94;

    // 0x18225b071: imul r12, rsi
    r12 = t95;

    // 0x18225b075: xor r12, r8
    r12 = t96;

    // 0x18225b07c: mov rcx, r12
    rcx = v6047;

    // 0x18225b07f: sub rcx, r14
    rcx = v6065;

    // 0x18225b082: sub rcx, r13
    rcx = v6067;

    // 0x18225b085: sub rcx, r9
    rcx = v6075;

    // 0x18225b088: sub rcx, r10
    rcx = v6083;

    // 0x18225b095: add rax, rcx
    rax = t97;

    // 0x18225b098: add rdi, qword ptr [rbp - 0xe0]
    rdi = v2792;

    // 0x18225b09f: add rdi, r10
    rdi = v6109;

    // 0x18225b0b3: mov r9, rdx
    r9 = v6029;

    // 0x18225b0bd: add rcx, rax
    rcx = v6127;

    // 0x18225b0c0: mov r8, rcx
    r8 = v6152;

    // 0x18225b0d4: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2807;

    // 0x18225b0db: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3083;

    // 0x18225b0e2: mov rax, qword ptr [rbp - 0x18]
    rax = v2851;

    // 0x18225b0e6: sub rax, rcx
    rax = t98;

    // 0x18225b0e9: sub rax, r14
    rax = t99;

    // 0x18225b0f6: add r13, rax
    r13 = t100;

    // 0x18225b103: mov rax, rsi
    rax = v6175;

    // 0x18225b115: or rsi, qword ptr [rbp - 0xa0]
    rsi = v2881;

    // 0x18225b11c: mov rax, qword ptr [rbp - 0x90]
    rax = v4561;

    // 0x18225b123: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5150;

    // 0x18225b127: sub rdx, rax
    rdx = t101;

    // 0x18225b134: add rdi, rdx
    rdi = t102;

    // 0x18225b137: mov rbx, qword ptr [rbp - 0x88]
    rbx = v5121;

    // 0x18225b142: add rdi, rax
    rdi = v6254;

    // 0x18225b15c: mov r15, qword ptr [rbp - 0x10]
    r15 = v5534;

    // 0x18225b175: mov rdi, qword ptr [rbp - 0x118]
    rdi = v4737;

    // 0x18225b18a: add rax, r10
    rax = v6344;

    // 0x18225b18d: mov r11, qword ptr [rbp - 0x110]
    r11 = v4929;

    // 0x18225b19c: sub r10, rax
    r10 = v6340;

    // 0x18225b1a9: add rax, r10
    rax = v6379;

    // 0x18225b1b4: sub r10, rax
    r10 = v6371;

    // 0x18225b1c1: add rdx, r10
    rdx = v6412;

    // 0x18225b1c4: mov rax, qword ptr [rbp - 0x80]
    rax = v5416;

    // 0x18225b1d3: sub r10, rdx
    r10 = v6404;

    // 0x18225b1e7: add rdx, r10
    rdx = v6458;

    // 0x18225b1f5: or r15, rax
    r15 = v6422;

    // 0x18225b1fc: mov rdx, rcx
    rdx = v6184;

    // 0x18225b202: or rsi, qword ptr [rbp - 8]
    rsi = v6247;

    // 0x18225b206: or rsi, rbx
    rsi = v6511;

    // 0x18225b209: or rsi, r9
    rsi = v6518;

    // 0x18225b20c: or rsi, r15
    rsi = v6525;

    // 0x18225b20f: imul r13, rsi
    r13 = v6206;

    // 0x18225b220: add rax, r13
    rax = t103;

    // 0x18225b223: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v2673;

    // 0x18225b231: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v2944;

    // 0x18225b238: mov r8, qword ptr [rbp - 0x20]
    r8 = v3005;

    // 0x18225b23c: sub r8, rcx
    r8 = t104;

    // 0x18225b243: mov rax, rdi
    rax = v6338;

    // 0x18225b246: mov r13, rdi
    r13 = v6338;

    // 0x18225b24d: mov r10, qword ptr [rbp - 0xb0]
    r10 = v3044;

    // 0x18225b254: sub r10, rcx
    r10 = t105;

    // 0x18225b257: sub r10, rax
    r10 = v6618;

    // 0x18225b25e: add r10, rax
    r10 = v6612;

    // 0x18225b261: mov rax, qword ptr [rbp - 0xa8]
    rax = v2805;

    // 0x18225b268: mov rcx, rdx
    rcx = v6501;

    // 0x18225b26b: sub rax, rdx
    rax = t106;

    // 0x18225b26e: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6218;

    // 0x18225b272: sub rax, rdx
    rax = t107;

    // 0x18225b27f: add rdi, rax
    rdi = t108;

    // 0x18225b282: imul rdi, rsi
    rdi = v6670;

    // 0x18225b296: add rdi, rax
    rdi = t109;

    // 0x18225b2a0: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3031;

    // 0x18225b2a4: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5073;

    // 0x18225b2a8: sub rsi, rdx
    rsi = v6719;

    // 0x18225b2af: mov rcx, r13
    rcx = v6610;

    // 0x18225b2b6: sub rax, rdx
    rax = v6692;

    // 0x18225b2b9: sub rax, rcx
    rax = v6748;

    // 0x18225b2c0: add rax, rcx
    rax = v6744;

    // 0x18225b2c3: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3096;

    // 0x18225b2c7: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3642;

    // 0x18225b2ce: sub rdx, rsi
    rdx = t110;

    // 0x18225b2db: add rdx, rcx
    rdx = t111;

    // 0x18225b2e2: mov rcx, r13
    rcx = v6610;

    // 0x18225b2ec: sub r14, rcx
    r14 = v6815;

    // 0x18225b2fc: mov r14, rbx
    r14 = v6276;

    // 0x18225b2ff: or r14, r11
    r14 = v6354;

    // 0x18225b302: or r14, r13
    r14 = v6610;

    // 0x18225b31e: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3109;

    // 0x18225b325: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5058;

    // 0x18225b329: sub rdx, rsi
    rdx = t112;

    // 0x18225b330: mov r15, rdx
    r15 = v6882;

    // 0x18225b333: lea rdi, [rsi + r13]
    rdi = v6880;

    // 0x18225b33b: mov r8, qword ptr [rbp - 0x30]
    r8 = v3070;

    // 0x18225b33f: sub r8, rdi
    r8 = t113;

    // 0x18225b34a: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6589;

    // 0x18225b34e: sub rsi, r10
    rsi = v6934;

    // 0x18225b351: mov r11, rsi
    r11 = v6936;

    // 0x18225b354: mov rdi, rbx
    rdi = v6276;

    // 0x18225b35b: mov rbx, qword ptr [rbp - 0x38]
    rbx = v6723;

    // 0x18225b35f: sub rbx, rax
    rbx = v6952;

    // 0x18225b366: mov rdx, rdi
    rdx = v6946;

    // 0x18225b375: mov r12, qword ptr [rbp - 0x40]
    r12 = v6790;

    // 0x18225b379: sub r12, rdi
    r12 = v6992;

    // 0x18225b384: add r13, r8
    r13 = v6919;

    // 0x18225b387: sub r15, r13
    r15 = v6894;

    // 0x18225b39c: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3410;

    // 0x18225b3af: sub rdx, r14
    rdx = v7061;

    // 0x18225b3d1: mov r8, qword ptr [rbp - 0x80]
    r8 = v6483;

    // 0x18225b3d9: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3679;

    // 0x18225b3dd: sub rdi, qword ptr [rbp - 0x18]
    rdi = v7135;

    // 0x18225b3e1: sub rdi, r12
    rdi = v7137;

    // 0x18225b3f7: mov r15, qword ptr [rbp - 0x20]
    r15 = v7083;

    // 0x18225b403: or r8, qword ptr [rbp - 8]
    r8 = v5860;

    // 0x18225b407: add r10, r11
    r10 = v6948;

    // 0x18225b411: mov r15, qword ptr [rbp - 0xc0]
    r15 = v2944;

    // 0x18225b418: add r15, r11
    r15 = v7226;

    // 0x18225b41b: sub rsi, r11
    rsi = v6936;

    // 0x18225b41e: add r15, r10
    r15 = v7228;

    // 0x18225b421: sub rsi, r10
    rsi = v7236;

    // 0x18225b424: mov r10, qword ptr [rbp - 0xf0]
    r10 = v6029;

    // 0x18225b42f: add rsi, r15
    rsi = v7244;

    // 0x18225b432: mov r11, qword ptr [rbp - 0xd0]
    r11 = v2673;

    // 0x18225b43d: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v6700;

    // 0x18225b448: mov r15, qword ptr [rbp - 0x140]
    r15 = v3057;

    // 0x18225b44f: sub r15, rax
    r15 = v7300;

    // 0x18225b452: mov rsi, qword ptr [rbp - 0x50]
    rsi = v5073;

    // 0x18225b456: add rax, rsi
    rax = v7310;

    // 0x18225b459: sub r15, rsi
    r15 = v7302;

    // 0x18225b45c: sub r15, rbx
    r15 = v7320;

    // 0x18225b463: sub r15, rdx
    r15 = v7328;

    // 0x18225b466: add rax, r8
    rax = v7336;

    // 0x18225b469: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6954;

    // 0x18225b46d: sub rdx, r8
    rdx = v7354;

    // 0x18225b470: mov rsi, qword ptr [rbp - 8]
    rsi = v5860;

    // 0x18225b478: add rax, r15
    rax = v7366;

    // 0x18225b47b: sub rdx, r15
    rdx = v7356;

    // 0x18225b482: mov r8, r10
    r8 = v7260;

    // 0x18225b485: add rdx, rax
    rdx = v7370;

    // 0x18225b48c: mov rax, qword ptr [rbp - 0xb8]
    rax = v3642;

    // 0x18225b493: add rax, qword ptr [rbp - 0x18]
    rax = v7411;

    // 0x18225b497: mov rdx, qword ptr [rbp - 0x70]
    rdx = v5972;

    // 0x18225b49e: sub rdx, r12
    rdx = v7423;

    // 0x18225b4a1: mov r10, qword ptr [rbp - 0x60]
    r10 = v7153;

    // 0x18225b4a5: sub rdx, r10
    rdx = v7431;

    // 0x18225b4b5: add rcx, qword ptr [rbp - 0x120]
    rcx = v4519;

    // 0x18225b4bc: add rcx, qword ptr [rbp - 0xa8]
    rcx = v7459;

    // 0x18225b4c3: mov rax, qword ptr [rbp - 0x40]
    rax = v6994;

    // 0x18225b4c7: sub rax, r12
    rax = v7475;

    // 0x18225b4ca: add rcx, r12
    rcx = v7467;

    // 0x18225b4cd: sub rax, r10
    rax = v7477;

    // 0x18225b4d0: add rcx, r10
    rcx = v7485;

    // 0x18225b4d7: sub rax, rdx
    rax = v7493;

    // 0x18225b4da: add rcx, rdx
    rcx = v7501;

    // 0x18225b4e1: add rcx, rax
    rcx = v7521;

    // 0x18225b4eb: mov rax, qword ptr [rbp - 0x148]
    rax = v2992;

    // 0x18225b4f2: sub rax, r13
    rax = v7552;

    // 0x18225b4f5: sub rax, qword ptr [rbp - 0x28]
    rax = t114;

    // 0x18225b4f9: mov rcx, qword ptr [rbp - 0x98]
    rcx = v7044;

    // 0x18225b500: sub rax, rcx
    rax = v7562;

    // 0x18225b503: sub rax, rdi
    rax = v7572;

    // 0x18225b506: add rdi, rcx
    rdi = v7570;

    // 0x18225b509: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6919;

    // 0x18225b50d: add rcx, qword ptr [rbp - 0x10]
    rcx = v6896;

    // 0x18225b511: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v7025;

    // 0x18225b518: sub rdx, rdi
    rdx = v7606;

    // 0x18225b51b: add rcx, rdi
    rcx = v7598;

    // 0x18225b522: mov rdi, rsi
    rdi = v7364;

    // 0x18225b525: sub rdx, rax
    rdx = v7608;

    // 0x18225b528: add rcx, rax
    rcx = v7616;

    // 0x18225b52f: mov rsi, r8
    rsi = v7390;

    // 0x18225b532: add rcx, rdx
    rcx = v7638;

    // 0x18225b53c: mov r12, r11
    r12 = v7274;

    // 0x18225b53f: mov rax, qword ptr [rbp - 0x78]
    rax = v6047;

    // 0x18225b543: mov r8, qword ptr [rbp - 0xa0]
    r8 = v6282;

    // 0x18225b54a: sub rax, r8
    rax = t115;

    // 0x18225b54d: mov r10, qword ptr [rbp - 0x90]
    r10 = v6321;

    // 0x18225b554: sub rax, r10
    rax = v7677;

    // 0x18225b561: add rdx, rax
    rdx = t116;

    // 0x18225b564: mov r11, qword ptr [rbp - 0xf8]
    r11 = v6468;

    // 0x18225b56b: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v6439;

    // 0x18225b572: sub rcx, r11
    rcx = v7707;

    // 0x18225b57f: add rax, rcx
    rax = v7717;

    // 0x18225b586: sub rcx, rax
    rcx = v7709;

    // 0x18225b589: mov rbx, rcx
    rbx = v7731;

    // 0x18225b596: add rcx, rbx
    rcx = v7741;

    // 0x18225b5a1: or rsi, rdi
    rsi = v7628;

    // 0x18225b5a4: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3887;

    // 0x18225b5a8: sub rdi, r14
    rdi = v7766;

    // 0x18225b5ab: mov rbx, qword ptr [rbp - 0x20]
    rbx = v7184;

    // 0x18225b5af: sub rdi, rbx
    rdi = v7768;

    // 0x18225b5b6: add r14, qword ptr [rbp - 0x130]
    r14 = v3995;

    // 0x18225b5bd: add r14, rbx
    r14 = v7790;

    // 0x18225b5c0: add r14, rdi
    r14 = v7798;

    // 0x18225b5cb: mov rsi, r8
    rsi = v7675;

    // 0x18225b5d5: add rsi, r10
    rsi = v7827;

    // 0x18225b5d8: mov rdi, rsi
    rdi = v7835;

    // 0x18225b5e8: add rsi, rdx
    rsi = v7847;

    // 0x18225b5f3: add r9, qword ptr [rbp - 0xd8]
    r9 = v3135;

    // 0x18225b5fa: add r9, qword ptr [rbp - 0x48]
    r9 = v7874;

    // 0x18225b5fe: add r9, qword ptr [rbp - 0x68]
    r9 = v7882;

    // 0x18225b602: add r9, qword ptr [rbp - 0x108]
    r9 = v7890;

    // 0x18225b609: add r9, r11
    r9 = v7898;

    // 0x18225b60c: add r9, rax
    r9 = v7906;

    // 0x18225b60f: add r9, rcx
    r9 = v7914;

    // 0x18225b62d: pop rbp
    rbp = v2057;

    // 0x18221ad47: mov rsp, r12
    rsp = v7671;

    // 0x18221a20d: mov rbx, qword ptr [rsp + 0x10]
    rbx = v6553;

    // 0x18221a212: mov r12, qword ptr [rsp + 0x18]
    r12 = 0x600000000400;

    // 0x18221a217: movups xmm7, xmmword ptr [rsp + 0x20]
    zmm7 = 0x0;

    // 0x18221a21c: mov r15, qword ptr [rsp + 0x30]
    r15 = v2055;

    // 0x18221a221: mov rdx, qword ptr [rsp + 0x38]
    rdx = v7266;

    // 0x18221a226: mov r13, qword ptr [rsp + 0x40]
    r13 = v2053;

    // 0x18221a22b: movups xmm0, xmmword ptr [rsp + 0x48]
    zmm0 = 0x0;

    // 0x18221a230: mov r14, qword ptr [rsp + 0x58]
    r14 = v7287;

    // 0x18221a235: movups xmm14, xmmword ptr [rsp + 0x60]
    zmm14 = 0x0;

    // 0x18221a23b: mov r8, qword ptr [rsp + 0x70]
    r8 = v7392;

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
    rcx = v7533;

    // 0x18221a2d4: mov r9, qword ptr [rsp + 0x170]
    r9 = v7652;

    // 0x18221a2dc: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x18221a2e4: mov rax, qword ptr [rsp + 0x190]
    rax = v7806;

    // 0x18005c624: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18005c625: mov r10, rcx
    r10 = v8028;

    // 0x18005c632: mov rsi, rdx
    rsi = v7982;

    // 0x18005c639: mov rax, rsi
    rax = v8094;

    // 0x18005c640: mov rcx, rsi
    rcx = v8094;

    // 0x18005c66c: xor rcx, rdx
    rcx = 0x8b49c41cd1dd4635;

    // 0x18005c68c: xor rsi, rax
    rsi = 0xeb31db55338c69c6;

    // 0x18005c68f: mov r11, rcx
    r11 = v8149;

    // 0x18005c697: mov rax, r11
    rax = v8179;

    // 0x18005c69d: div r8
    rax = 0xffffffffffffffff;
    rdx = 0xa7caf5fbe425127f;

    // 0x18221a000: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fee4f = t117;
    *(uint8_t*)0x7fff001fee4e = t118;
    *(uint8_t*)0x7fff001fee4d = t119;
    *(uint8_t*)0x7fff001fee4c = t120;
    *(uint8_t*)0x7fff001fee4b = t121;
    *(uint8_t*)0x7fff001fee4a = t122;
    *(uint8_t*)0x7fff001fee49 = t123;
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
    *(uint8_t*)0x7fff001fee6f = t124;
    *(uint8_t*)0x7fff001fee6e = t125;
    *(uint8_t*)0x7fff001fee6d = t126;
    *(uint8_t*)0x7fff001fee6c = t127;
    *(uint8_t*)0x7fff001fee6b = t128;
    *(uint8_t*)0x7fff001fee6a = t129;
    *(uint8_t*)0x7fff001fee69 = t130;
    *(uint64_t*)0x7fff001fee68 = v2055;

    // 0x18221a014: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fee77 = t131;
    *(uint8_t*)0x7fff001fee76 = t132;
    *(uint8_t*)0x7fff001fee75 = t133;
    *(uint8_t*)0x7fff001fee74 = t134;
    *(uint8_t*)0x7fff001fee73 = t135;
    *(uint8_t*)0x7fff001fee72 = t136;
    *(uint8_t*)0x7fff001fee71 = t137;
    *(uint64_t*)0x7fff001fee70 = v2049;

    // 0x18221a019: mov qword ptr [rsp + 0x40], r13
    *(uint8_t*)0x7fff001fee7f = t138;
    *(uint8_t*)0x7fff001fee7e = t139;
    *(uint8_t*)0x7fff001fee7d = t140;
    *(uint8_t*)0x7fff001fee7c = t141;
    *(uint8_t*)0x7fff001fee7b = t142;
    *(uint8_t*)0x7fff001fee7a = t143;
    *(uint8_t*)0x7fff001fee79 = t144;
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
    *(uint8_t*)0x7fff001fee97 = t145;
    *(uint8_t*)0x7fff001fee96 = t146;
    *(uint8_t*)0x7fff001fee95 = t147;
    *(uint8_t*)0x7fff001fee94 = t148;
    *(uint8_t*)0x7fff001fee93 = t149;
    *(uint8_t*)0x7fff001fee92 = t150;
    *(uint8_t*)0x7fff001fee91 = t151;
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
    *(uint8_t*)0x7fff001feeaf = t152;
    *(uint8_t*)0x7fff001feeae = t153;
    *(uint8_t*)0x7fff001feead = t154;
    *(uint8_t*)0x7fff001feeac = t155;
    *(uint8_t*)0x7fff001feeab = t156;
    *(uint8_t*)0x7fff001feeaa = t157;
    *(uint8_t*)0x7fff001feea9 = t158;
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
    *(uint8_t*)0x7fff001fef1f = t159;
    *(uint8_t*)0x7fff001fef1e = t160;
    *(uint8_t*)0x7fff001fef1d = t161;
    *(uint8_t*)0x7fff001fef1c = t162;
    *(uint8_t*)0x7fff001fef1b = t163;
    *(uint8_t*)0x7fff001fef1a = t164;
    *(uint8_t*)0x7fff001fef19 = t165;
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
    *(uint8_t*)0x7fff001fef5f = t166;
    *(uint8_t*)0x7fff001fef5e = t167;
    *(uint8_t*)0x7fff001fef5d = t168;
    *(uint8_t*)0x7fff001fef5c = t169;
    *(uint8_t*)0x7fff001fef5b = t170;
    *(uint8_t*)0x7fff001fef5a = t171;
    *(uint8_t*)0x7fff001fef59 = t172;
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
    *(uint8_t*)0x7fff001fef77 = t173;
    *(uint8_t*)0x7fff001fef76 = t174;
    *(uint8_t*)0x7fff001fef75 = t175;
    *(uint8_t*)0x7fff001fef74 = t176;
    *(uint8_t*)0x7fff001fef73 = t177;
    *(uint8_t*)0x7fff001fef72 = t178;
    *(uint8_t*)0x7fff001fef71 = t179;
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
    *(uint8_t*)0x7fff001fefa7 = t180;
    *(uint8_t*)0x7fff001fefa6 = t181;
    *(uint8_t*)0x7fff001fefa5 = t182;
    *(uint8_t*)0x7fff001fefa4 = t183;
    *(uint8_t*)0x7fff001fefa3 = t184;
    *(uint8_t*)0x7fff001fefa2 = t185;
    *(uint8_t*)0x7fff001fefa1 = t186;
    *(uint64_t*)0x7fff001fefa0 = v2048;

    // 0x18221a0d9: mov qword ptr [rsp + 0x170], r9
    *(uint8_t*)0x7fff001fefaf = t187;
    *(uint8_t*)0x7fff001fefae = t188;
    *(uint8_t*)0x7fff001fefad = t189;
    *(uint8_t*)0x7fff001fefac = t190;
    *(uint8_t*)0x7fff001fefab = t191;
    *(uint8_t*)0x7fff001fefaa = t192;
    *(uint8_t*)0x7fff001fefa9 = t193;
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
    *(uint8_t*)0x7fff001fee27 = t117;
    *(uint8_t*)0x7fff001fee26 = t118;
    *(uint8_t*)0x7fff001fee25 = t119;
    *(uint8_t*)0x7fff001fee24 = t120;
    *(uint8_t*)0x7fff001fee23 = t121;
    *(uint8_t*)0x7fff001fee22 = t122;
    *(uint8_t*)0x7fff001fee21 = t123;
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

    // 0x18221b7d7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1822f1ccf: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1822f1ce0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18225a59a: push rbp
    *(uint8_t*)0x7fff001fee37 = t173;
    *(uint8_t*)0x7fff001fee36 = t174;
    *(uint8_t*)0x7fff001fee35 = t175;
    *(uint8_t*)0x7fff001fee34 = t176;
    *(uint8_t*)0x7fff001fee33 = t177;
    *(uint8_t*)0x7fff001fee32 = t178;
    *(uint8_t*)0x7fff001fee31 = t179;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18225a5a9: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0xa5;
    *(uint8_t*)0x7fff001fed56 = 0x3e;
    *(uint8_t*)0x7fff001fed55 = 0x1b;
    *(uint8_t*)0x7fff001fed54 = 0xd3;
    *(uint8_t*)0x7fff001fed53 = 0xc4;
    *(uint8_t*)0x7fff001fed52 = 0x81;
    *(uint8_t*)0x7fff001fed51 = 0xd5;
    *(uint64_t*)0x7fff001fed50 = v2792;

    // 0x18225a5ca: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t194;
    *(uint8_t*)0x7fff001fed8e = t195;
    *(uint8_t*)0x7fff001fed8d = t196;
    *(uint8_t*)0x7fff001fed8c = t197;
    *(uint8_t*)0x7fff001fed8b = t198;
    *(uint8_t*)0x7fff001fed8a = t199;
    *(uint8_t*)0x7fff001fed89 = t200;
    *(uint64_t*)0x7fff001fed88 = v2805;

    // 0x18225a5de: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x79fd52c631a15dc6;

    // 0x18225a5ea: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t201;
    *(uint8_t*)0x7fff001fee1e = t202;
    *(uint8_t*)0x7fff001fee1d = t203;
    *(uint8_t*)0x7fff001fee1c = t204;
    *(uint8_t*)0x7fff001fee1b = t205;
    *(uint8_t*)0x7fff001fee1a = t206;
    *(uint8_t*)0x7fff001fee19 = t207;
    *(uint64_t*)0x7fff001fee18 = v2851;

    // 0x18225a5fa: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xbdfb7a72fc5571fb;

    // 0x18225a601: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v2881;

    // 0x18225a614: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xbdfb7a72fc5571fc;

    // 0x18225a62b: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x8ae661b642089fe6;

    // 0x18225a63c: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x8ae661b642089fe5;

    // 0x18225a644: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v2944;

    // 0x18225a65c: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v2970;

    // 0x18225a669: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t208;
    *(uint8_t*)0x7fff001fecee = t209;
    *(uint8_t*)0x7fff001feced = t210;
    *(uint8_t*)0x7fff001fecec = t211;
    *(uint8_t*)0x7fff001feceb = t212;
    *(uint8_t*)0x7fff001fecea = t213;
    *(uint8_t*)0x7fff001fece9 = t214;
    *(uint64_t*)0x7fff001fece8 = v2992;

    // 0x18225a675: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t215;
    *(uint8_t*)0x7fff001fee16 = t216;
    *(uint8_t*)0x7fff001fee15 = t217;
    *(uint8_t*)0x7fff001fee14 = t218;
    *(uint8_t*)0x7fff001fee13 = t219;
    *(uint8_t*)0x7fff001fee12 = t220;
    *(uint8_t*)0x7fff001fee11 = t221;
    *(uint64_t*)0x7fff001fee10 = v3005;

    // 0x18225a67e: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t222;
    *(uint8_t*)0x7fff001fee0e = t223;
    *(uint8_t*)0x7fff001fee0d = t224;
    *(uint8_t*)0x7fff001fee0c = t225;
    *(uint8_t*)0x7fff001fee0b = t226;
    *(uint8_t*)0x7fff001fee0a = t227;
    *(uint8_t*)0x7fff001fee09 = t228;
    *(uint64_t*)0x7fff001fee08 = v3018;

    // 0x18225a687: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t229;
    *(uint8_t*)0x7fff001fedfe = t230;
    *(uint8_t*)0x7fff001fedfd = t231;
    *(uint8_t*)0x7fff001fedfc = t232;
    *(uint8_t*)0x7fff001fedfb = t233;
    *(uint8_t*)0x7fff001fedfa = t234;
    *(uint8_t*)0x7fff001fedf9 = t235;
    *(uint64_t*)0x7fff001fedf8 = v3031;

    // 0x18225a693: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t236;
    *(uint8_t*)0x7fff001fed86 = t237;
    *(uint8_t*)0x7fff001fed85 = t238;
    *(uint8_t*)0x7fff001fed84 = t239;
    *(uint8_t*)0x7fff001fed83 = t240;
    *(uint8_t*)0x7fff001fed82 = t241;
    *(uint8_t*)0x7fff001fed81 = t242;
    *(uint64_t*)0x7fff001fed80 = v3044;

    // 0x18225a6a2: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t243;
    *(uint8_t*)0x7fff001fecf6 = t244;
    *(uint8_t*)0x7fff001fecf5 = t245;
    *(uint8_t*)0x7fff001fecf4 = t246;
    *(uint8_t*)0x7fff001fecf3 = t247;
    *(uint8_t*)0x7fff001fecf2 = t248;
    *(uint8_t*)0x7fff001fecf1 = t249;
    *(uint64_t*)0x7fff001fecf0 = v3057;

    // 0x18225a6b1: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t250;
    *(uint8_t*)0x7fff001fee06 = t251;
    *(uint8_t*)0x7fff001fee05 = t252;
    *(uint8_t*)0x7fff001fee04 = t253;
    *(uint8_t*)0x7fff001fee03 = t254;
    *(uint8_t*)0x7fff001fee02 = t255;
    *(uint8_t*)0x7fff001fee01 = t256;
    *(uint64_t*)0x7fff001fee00 = v3070;

    // 0x18225a6bd: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v3083;

    // 0x18225a6cc: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t257;
    *(uint8_t*)0x7fff001fedf6 = t258;
    *(uint8_t*)0x7fff001fedf5 = t259;
    *(uint8_t*)0x7fff001fedf4 = t260;
    *(uint8_t*)0x7fff001fedf3 = t261;
    *(uint8_t*)0x7fff001fedf2 = t262;
    *(uint8_t*)0x7fff001fedf1 = t263;
    *(uint64_t*)0x7fff001fedf0 = v3096;

    // 0x18225a6d8: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t264;
    *(uint8_t*)0x7fff001fed6e = t265;
    *(uint8_t*)0x7fff001fed6d = t266;
    *(uint8_t*)0x7fff001fed6c = t267;
    *(uint8_t*)0x7fff001fed6b = t268;
    *(uint8_t*)0x7fff001fed6a = t269;
    *(uint8_t*)0x7fff001fed69 = t270;
    *(uint64_t*)0x7fff001fed68 = v3109;

    // 0x18225a6e7: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3122;

    // 0x18225a70f: cmp rax, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x18225a748: cmp r9, rdx
    *(bytes<0>*)<sym> = v3200;

    // 0x18225a7b3: mov qword ptr [rax + r8], r9
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x82;
    *(uint8_t*)0x1a = 0x1d;
    *(uint8_t*)0x19 = 0x39;
    *(uint64_t*)0x18 = v3374;

    // 0x18225a7d1: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x2c;
    *(uint8_t*)0x7fff001fecfe = 0xc9;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x7b;
    *(uint8_t*)0x7fff001fecfb = 0x78;
    *(uint8_t*)0x7fff001fecfa = 0xc0;
    *(uint8_t*)0x7fff001fecf9 = 0xee;
    *(uint64_t*)0x7fff001fecf8 = v3410;

    // 0x18225a80b: mov qword ptr [rax + r15], rdx
    *(uint8_t*)0x7 = 0x37;
    *(uint8_t*)0x6 = 0x13;
    *(uint8_t*)0x5 = 0xba;
    *(uint8_t*)0x4 = 0x60;
    *(uint8_t*)0x3 = 0xe5;
    *(uint8_t*)0x2 = 0xe2;
    *(uint8_t*)0x1 = 0x5d;
    *(uint64_t*)0x0 = v3460;

    // 0x18225a85f: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x7f;
    *(uint8_t*)0x7fff001fed5a = 0xff;
    *(uint8_t*)0x7fff001fed59 = 0xbd;
    *(uint64_t*)0x7fff001fed58 = v3135;

    // 0x18225a887: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x3b;
    *(uint8_t*)0x7fff001fed7e = 0x2d;
    *(uint8_t*)0x7fff001fed7d = 0x49;
    *(uint8_t*)0x7fff001fed7c = 0x99;
    *(uint8_t*)0x7fff001fed7b = 0x73;
    *(uint8_t*)0x7fff001fed7a = 0x70;
    *(uint8_t*)0x7fff001fed79 = 0x1c;
    *(uint64_t*)0x7fff001fed78 = v3642;

    // 0x18225a8ab: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v3679;

    // 0x18225a904: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v2932;

    // 0x18225a935: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v3845;

    // 0x18225a963: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0xff;
    *(uint8_t*)0x7fff001fedde = 0xff;
    *(uint8_t*)0x7fff001feddd = 0xff;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0xe;
    *(uint8_t*)0x7fff001fedda = 0xe8;
    *(uint8_t*)0x7fff001fedd9 = 0x87;
    *(uint64_t*)0x7fff001fedd8 = v3887;

    // 0x18225a96b: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v3734;

    // 0x18225a982: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = 0x46;
    *(uint8_t*)0x7fff001fed0e = 0x4f;
    *(uint8_t*)0x7fff001fed0d = 0xcd;
    *(uint8_t*)0x7fff001fed0c = 0xde;
    *(uint8_t*)0x7fff001fed0b = 0x34;
    *(uint8_t*)0x7fff001fed0a = 0x38;
    *(uint8_t*)0x7fff001fed09 = 0x8a;
    *(uint64_t*)0x7fff001fed08 = v3883;

    // 0x18225a9b3: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0xf1;
    *(uint8_t*)0x7fff001fed02 = 0x17;
    *(uint8_t*)0x7fff001fed01 = 0x78;
    *(uint64_t*)0x7fff001fed00 = v3995;

    // 0x18225a9dc: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v4058;

    // 0x18225aa14: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v2807;

    // 0x18225aa49: mov qword ptr [rbp - 0x70], rbx
    *(uint64_t*)0x7fff001fedc0 = v3382;

    // 0x18225ab29: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v2673;

    // 0x18225ab6a: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x3c;
    *(uint8_t*)0x7fff001fed12 = 0x74;
    *(uint8_t*)0x7fff001fed11 = 0xbc;
    *(uint64_t*)0x7fff001fed10 = v4519;

    // 0x18225ab78: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v4546;

    // 0x18225ab7f: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v4561;

    // 0x18225abd3: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xc653b2e4d74c76f9;

    // 0x18225ac0f: mov qword ptr [rcx + r9], r12
    *(uint8_t*)0x1821d3947 = 0x0;
    *(uint8_t*)0x1821d3946 = 0x0;
    *(uint8_t*)0x1821d3945 = 0x0;
    *(uint8_t*)0x1821d3944 = 0x0;
    *(uint8_t*)0x1821d3943 = 0x3c;
    *(uint8_t*)0x1821d3942 = 0x74;
    *(uint8_t*)0x1821d3941 = 0xbc;
    *(uint64_t*)0x1821d3940 = v4538;

    // 0x18225ac15: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4737;

    // 0x18225acc3: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4929;

    // 0x18225ad0a: mov qword ptr [rcx + r11], r15
    *(uint8_t*)0x1821d394f = 0x0;
    *(uint8_t*)0x1821d394e = 0x0;
    *(uint8_t*)0x1821d394d = 0x0;
    *(uint8_t*)0x1821d394c = 0x0;
    *(uint8_t*)0x1821d394b = 0xf1;
    *(uint8_t*)0x1821d394a = 0x17;
    *(uint8_t*)0x1821d3949 = 0x78;
    *(uint64_t*)0x1821d3948 = v4034;

    // 0x18225ad27: cmp rbx, rcx
    *(bytes<0>*)<sym> = t271;

    // 0x18225ad36: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x37;
    *(uint8_t*)0x7fff001fee0e = 0x13;
    *(uint8_t*)0x7fff001fee0d = 0xba;
    *(uint8_t*)0x7fff001fee0c = 0x60;
    *(uint8_t*)0x7fff001fee0b = 0xe5;
    *(uint8_t*)0x7fff001fee0a = 0xe2;
    *(uint8_t*)0x7fff001fee09 = 0x5d;
    *(uint64_t*)0x7fff001fee08 = v5058;

    // 0x18225ad78: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5121;

    // 0x18225ad89: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t272;
    *(uint8_t*)0x7fff001fedce = t273;
    *(uint8_t*)0x7fff001fedcd = t274;
    *(uint8_t*)0x7fff001fedcc = t275;
    *(uint8_t*)0x7fff001fedcb = t276;
    *(uint8_t*)0x7fff001fedca = t277;
    *(uint8_t*)0x7fff001fedc9 = t278;
    *(uint64_t*)0x7fff001fedc8 = v5150;

    // 0x18225ae6b: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v5416;

    // 0x18225ae83: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5073;

    // 0x18225aeb9: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xddd3a75f0367b497;

    // 0x18225aec9: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5534;

    // 0x18225afdf: mov qword ptr [rbp - 8], rbx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5860;

    // 0x18225b02b: cmp r12, rcx
    *(bytes<0>*)<sym> = t279;

    // 0x18225b03c: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5972;

    // 0x18225b078: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = t280;
    *(uint8_t*)0x7fff001fedbe = t281;
    *(uint8_t*)0x7fff001fedbd = t282;
    *(uint8_t*)0x7fff001fedbc = t283;
    *(uint8_t*)0x7fff001fedbb = t284;
    *(uint8_t*)0x7fff001fedba = t285;
    *(uint8_t*)0x7fff001fedb9 = t286;
    *(uint64_t*)0x7fff001fedb8 = v6047;

    // 0x18225b0b6: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v6029;

    // 0x18225b0c3: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x8;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0xbb;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x6a;
    *(uint8_t*)0x7fff001fed32 = 0x2f;
    *(uint8_t*)0x7fff001fed31 = 0x8;
    *(uint64_t*)0x7fff001fed30 = v6152;

    // 0x18225b109: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v6218;

    // 0x18225b145: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x2;
    *(uint8_t*)0x7fff001fed96 = 0xd4;
    *(uint8_t*)0x7fff001fed95 = 0xa9;
    *(uint8_t*)0x7fff001fed94 = 0xf1;
    *(uint8_t*)0x7fff001fed93 = 0x9b;
    *(uint8_t*)0x7fff001fed92 = 0x93;
    *(uint8_t*)0x7fff001fed91 = 0xd1;
    *(uint64_t*)0x7fff001fed90 = v6282;

    // 0x18225b164: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6321;

    // 0x18225b198: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6356;

    // 0x18225b1b0: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6389;

    // 0x18225b1cc: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v6424;

    // 0x18225b1d6: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v6439;

    // 0x18225b1ee: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6468;

    // 0x18225b1f8: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6483;

    // 0x18225b22a: mov qword ptr [rcx], r8
    *(uint8_t*)0x7fff001fee47 = 0x8;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0xbb;
    *(uint8_t*)0x7fff001fee44 = 0xff;
    *(uint8_t*)0x7fff001fee43 = 0x6a;
    *(uint8_t*)0x7fff001fee42 = 0x2f;
    *(uint8_t*)0x7fff001fee41 = 0x8;
    *(uint64_t*)0x7fff001fee40 = v6160;

    // 0x18225b22d: mov qword ptr [rcx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t287;
    *(uint8_t*)0x7fff001fee4e = t288;
    *(uint8_t*)0x7fff001fee4d = t289;
    *(uint8_t*)0x7fff001fee4c = t290;
    *(uint8_t*)0x7fff001fee4b = t291;
    *(uint8_t*)0x7fff001fee4a = t292;
    *(uint8_t*)0x7fff001fee49 = t293;
    *(uint64_t*)0x7fff001fee48 = v6553;

    // 0x18225b23f: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t294;
    *(uint8_t*)0x7fff001fee16 = t295;
    *(uint8_t*)0x7fff001fee15 = t296;
    *(uint8_t*)0x7fff001fee14 = t297;
    *(uint8_t*)0x7fff001fee13 = t298;
    *(uint8_t*)0x7fff001fee12 = t299;
    *(uint8_t*)0x7fff001fee11 = t300;
    *(uint64_t*)0x7fff001fee10 = v6589;

    // 0x18225b299: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t301;
    *(uint8_t*)0x7fff001fed86 = t302;
    *(uint8_t*)0x7fff001fed85 = t303;
    *(uint8_t*)0x7fff001fed84 = t304;
    *(uint8_t*)0x7fff001fed83 = t305;
    *(uint8_t*)0x7fff001fed82 = t306;
    *(uint8_t*)0x7fff001fed81 = t307;
    *(uint64_t*)0x7fff001fed80 = v6700;

    // 0x18225b2ab: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t308;
    *(uint8_t*)0x7fff001fedfe = t309;
    *(uint8_t*)0x7fff001fedfd = t310;
    *(uint8_t*)0x7fff001fedfc = t311;
    *(uint8_t*)0x7fff001fedfb = t312;
    *(uint8_t*)0x7fff001fedfa = t313;
    *(uint8_t*)0x7fff001fedf9 = t314;
    *(uint64_t*)0x7fff001fedf8 = v6723;

    // 0x18225b2de: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t315;
    *(uint8_t*)0x7fff001fedf6 = t316;
    *(uint8_t*)0x7fff001fedf5 = t317;
    *(uint8_t*)0x7fff001fedf4 = t318;
    *(uint8_t*)0x7fff001fedf3 = t319;
    *(uint8_t*)0x7fff001fedf2 = t320;
    *(uint8_t*)0x7fff001fedf1 = t321;
    *(uint64_t*)0x7fff001fedf0 = v6790;

    // 0x18225b317: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6863;

    // 0x18225b337: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x37;
    *(uint8_t*)0x7fff001fee26 = 0x13;
    *(uint8_t*)0x7fff001fee25 = 0xba;
    *(uint8_t*)0x7fff001fee24 = 0x60;
    *(uint8_t*)0x7fff001fee23 = 0xe5;
    *(uint8_t*)0x7fff001fee22 = 0xe2;
    *(uint8_t*)0x7fff001fee21 = 0x5d;
    *(uint64_t*)0x7fff001fee20 = v6896;

    // 0x18225b346: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6919;

    // 0x18225b362: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t322;
    *(uint8_t*)0x7fff001fedfe = t323;
    *(uint8_t*)0x7fff001fedfd = t324;
    *(uint8_t*)0x7fff001fedfc = t325;
    *(uint8_t*)0x7fff001fedfb = t326;
    *(uint8_t*)0x7fff001fedfa = t327;
    *(uint8_t*)0x7fff001fedf9 = t328;
    *(uint64_t*)0x7fff001fedf8 = v6954;

    // 0x18225b371: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6979;

    // 0x18225b37c: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = t329;
    *(uint8_t*)0x7fff001fedf6 = t330;
    *(uint8_t*)0x7fff001fedf5 = t331;
    *(uint8_t*)0x7fff001fedf4 = t332;
    *(uint8_t*)0x7fff001fedf3 = t333;
    *(uint8_t*)0x7fff001fedf2 = t334;
    *(uint8_t*)0x7fff001fedf1 = t335;
    *(uint64_t*)0x7fff001fedf0 = v6994;

    // 0x18225b38a: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = t336;
    *(uint8_t*)0x7fff001fed6e = t337;
    *(uint8_t*)0x7fff001fed6d = t338;
    *(uint8_t*)0x7fff001fed6c = t339;
    *(uint8_t*)0x7fff001fed6b = t340;
    *(uint8_t*)0x7fff001fed6a = t341;
    *(uint8_t*)0x7fff001fed69 = t342;
    *(uint64_t*)0x7fff001fed68 = v7025;

    // 0x18225b395: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7044;

    // 0x18225b3bf: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v7083;

    // 0x18225b3c3: add qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x60;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x4;
    *(uint64_t*)0x7fff001fed70 = v2944;

    // 0x18225b3e8: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7153;

    // 0x18225b3ff: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7184;

    // 0x18225b439: mov qword ptr [r11 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x60;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x4;
    *(uint64_t*)0x7fff001fee70 = v7266;

    // 0x18225b444: mov qword ptr [r11 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t343;
    *(uint8_t*)0x7fff001fee96 = t344;
    *(uint8_t*)0x7fff001fee95 = t345;
    *(uint8_t*)0x7fff001fee94 = t346;
    *(uint8_t*)0x7fff001fee93 = t347;
    *(uint8_t*)0x7fff001fee92 = t348;
    *(uint8_t*)0x7fff001fee91 = t349;
    *(uint64_t*)0x7fff001fee90 = v7287;

    // 0x18225b488: mov qword ptr [r11 + 0x68], rdx
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v7392;

    // 0x18225b4e4: mov qword ptr [r11 + 0x160], rcx
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x3c;
    *(uint8_t*)0x7fff001fefa2 = 0x74;
    *(uint8_t*)0x7fff001fefa1 = 0xbc;
    *(uint64_t*)0x7fff001fefa0 = v7533;

    // 0x18225b535: mov qword ptr [r11 + 0x168], rcx
    *(uint8_t*)0x7fff001fefaf = 0x37;
    *(uint8_t*)0x7fff001fefae = 0x13;
    *(uint8_t*)0x7fff001fefad = 0xba;
    *(uint8_t*)0x7fff001fefac = 0x60;
    *(uint8_t*)0x7fff001fefab = 0xe5;
    *(uint8_t*)0x7fff001fefaa = 0xe2;
    *(uint8_t*)0x7fff001fefa9 = 0x5d;
    *(uint64_t*)0x7fff001fefa8 = v7652;

    // 0x18225b5c3: mov qword ptr [r12 + 0x188], r14
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0xf1;
    *(uint8_t*)0x7fff001fefca = 0x17;
    *(uint8_t*)0x7fff001fefc9 = 0x78;
    *(uint64_t*)0x7fff001fefc8 = v7806;

    // 0x18225b5eb: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = 0xab;
    *(uint8_t*)0x7fff001fefde = 0x3f;
    *(uint8_t*)0x7fff001fefdd = 0xe9;
    *(uint8_t*)0x7fff001fefdc = 0xea;
    *(uint8_t*)0x7fff001fefdb = 0x8b;
    *(uint8_t*)0x7fff001fefda = 0xf0;
    *(uint8_t*)0x7fff001fefd9 = 0x5a;
    *(uint64_t*)0x7fff001fefd8 = v7855;

    // 0x18221ad4a: call 0x18221a20d
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x82;
    *(uint8_t*)0x7fff001fee3a = 0x21;
    *(uint8_t*)0x7fff001fee39 = 0xad;
    *(uint64_t*)0x7fff001fee38 = 0x18221ad4f;

    // 0x18221ad57: call 0x18005c622
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x82;
    *(uint8_t*)0x7fff001feffa = 0x21;
    *(uint8_t*)0x7fff001feff9 = 0xad;
    *(uint64_t*)0x7fff001feff8 = 0x18221ad5c;

    // 0x18005c622: push rsi
    *(uint8_t*)0x7fff001feff7 = t350;
    *(uint8_t*)0x7fff001feff6 = t351;
    *(uint8_t*)0x7fff001feff5 = t352;
    *(uint8_t*)0x7fff001feff4 = t353;
    *(uint8_t*)0x7fff001feff3 = t354;
    *(uint8_t*)0x7fff001feff2 = t355;
    *(uint8_t*)0x7fff001feff1 = t356;
    *(uint64_t*)0x7fff001feff0 = v8018;

    // 0x18005c623: push rdi
    *(uint8_t*)0x7fff001fefef = t357;
    *(uint8_t*)0x7fff001fefee = t358;
    *(uint8_t*)0x7fff001fefed = t359;
    *(uint8_t*)0x7fff001fefec = t360;
    *(uint8_t*)0x7fff001fefeb = t361;
    *(uint8_t*)0x7fff001fefea = t362;
    *(uint8_t*)0x7fff001fefe9 = t363;
    *(uint64_t*)0x7fff001fefe8 = v8008;

    // 0x18005c624: push rbx
    *(uint8_t*)0x7fff001fefe7 = t364;
    *(uint8_t*)0x7fff001fefe6 = t365;
    *(uint8_t*)0x7fff001fefe5 = t366;
    *(uint8_t*)0x7fff001fefe4 = t367;
    *(uint8_t*)0x7fff001fefe3 = t368;
    *(uint8_t*)0x7fff001fefe2 = t369;
    *(uint8_t*)0x7fff001fefe1 = t370;
    *(uint64_t*)0x7fff001fefe0 = v7974;

    // 0x18005c66f: test r9, r9
    *(bytes<0>*)<sym> = v8030;

    // 0x18005c692: test r9, rcx
    *(bytes<0>*)<sym> = 0x3018000c1c04424;
```
