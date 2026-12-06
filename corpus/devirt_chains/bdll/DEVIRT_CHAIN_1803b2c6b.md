# Devirtualized pseudocode — chain bdll_1803b2c6b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803b2c6b` |
| seed | `0x59ee7e1df3d9cf21` |
| insns_emulated | `961` |
| expected_insns | `869` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 859 |
| raw mem_writes | 1103 |
| stmts after lifting | 1962 |
| constant-only writes before fold | 1164 |
| constant-only writes after fold  | 1164 |
| byte-stores coalesced | 107 |
| stmts killed by DCE | 564 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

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
    t1 = (v2914 - v2910)
    t2 = (v3234 - v2943)
    t3 = (v3654 - v3036)
    t4 = (v3656 - v3672)
    t5 = (v3687 + v3679)
    t6 = (v3672 + v3036)
    t7 = (v3699 + v3707)
    t8 = (v4678 ^ v4674)
    t9 = (v4680 * v4674)
   t10 = (v4691 >> 0x3c)
   t11 = (v4700 >> 0x20)
   t12 = (v4702 >> (zext<64>(extract<7:0>(v4693)) & 0x3f))
   t13 = (v4709 ^ v4687)
   t14 = (v4725 ^ v4723)
   t15 = (v4727 * v4723)
   t16 = (v4738 >> 0x3c)
   t17 = (v4747 >> 0x20)
   t18 = (v4749 >> (zext<64>(extract<7:0>(v4740)) & 0x3f))
   t19 = (v4716 * v4674)
   t20 = (v4756 ^ v4734)
   t21 = (v4767 * v4723)
   t22 = (v4774 ^ v4763)
   t23 = (v4787 ^ v4785)
   t24 = (v4789 * v4785)
   t25 = (v4800 >> 0x3c)
   t26 = (v4809 >> 0x20)
   t27 = (v4811 >> (zext<64>(extract<7:0>(v4802)) & 0x3f))
   t28 = (v4825 ^ v4778)
   t29 = (v4818 ^ v4796)
   t30 = (v4834 * v4785)
   t31 = (v4841 ^ v4763)
   t32 = (v4852 ^ v4845)
   t33 = (v4854 | v4827)
   t34 = (v4870 ^ v4868)
   t35 = (v4872 * v4868)
   t36 = (v4883 >> 0x3c)
   t37 = (v4892 >> 0x20)
   t38 = (v4894 >> (zext<64>(extract<7:0>(v4885)) & 0x3f))
   t39 = (v4901 ^ v4879)
   t40 = (v4908 * v4868)
   t41 = (v4915 ^ v4763)
   t42 = (v4926 ^ v4919)
   t43 = (v4928 | v4861)
   t44 = concat(0x0, ((v4987 == 1) ? 0x1 : 0x0))
   t45 = (v5010 ^ v5008)
   t46 = (v5012 * v5008)
   t47 = (v5023 >> 0x3c)
   t48 = (v5032 >> 0x20)
   t49 = (v5034 >> (zext<64>(extract<7:0>(v5025)) & 0x3f))
   t50 = zext<?>(v5052)
   t51 = (v5041 ^ v5019)
   t52 = (v5073 * v5008)
   t53 = (v5080 ^ v4763)
   t54 = (v5084 - v4666)
   t55 = (v5091 - v4971)
   t56 = (v5147 + v5099)
   t57 = (v5149 * v5060)
   t58 = (v4971 + v5304)
   t59 = (v5319 + v4666)
   t60 = (v5329 - v5321)
   t61 = (v5524 - v5304)
   t62 = (v5548 + v5540)
   t63 = (v5321 + v2792)
   t64 = (v5574 + v5566)
   t65 = (v5609 - v5611)
   t66 = (v5637 - v5629)
   t67 = (v5613 - v5653)
   t68 = (v5849 * v5857)
   t69 = (v5839 - v5859)
   t70 = (v5882 + v5874)
   t71 = (v5915 + v5907)
   t72 = (v5962 - v5629)
   t73 = (v5964 - v5649)
   t74 = (v5649 + v5629)
   t75 = (v6002 - v6020)
   t76 = (v5994 - v6020)
   t77 = (v6010 + v6020)
   t78 = (v6024 * v5857)
   t79 = (v6032 - v6048)
   t80 = (v6040 + v6048)
   t81 = (v6193 - v6175)
   t82 = (v6195 - v6108)
   t83 = (v6211 + v6203)
   t84 = (v6221 - v6223)
   t85 = (v6239 | v5857)
   t86 = (v6213 * v6262)
   t87 = (v6269 + v6185)
   t88 = (v6185 - v6223)
   t89 = (v6223 + v6303)
   t90 = (v6225 - v6303)
   t91 = -(v6341)
   t92 = (v6333 + v6367)
   t93 = (v6349 - v6367)
   t94 = (v6357 - v6367)
   t95 = (v6379 * v5857)
   t96 = (v6371 + v6395)
   t97 = (v6387 - v6395)
   t98 = (v6440 - v6442)
   t99 = (v6444 + v6452)
  t100 = (v6516 - v6512)
  t101 = (v6590 - v6610)
  t102 = (v6614 * v6638)
  t103 = -(v6640)
  t104 = (v6683 - v6476)
  t105 = (v6685 - v6478)
  t106 = (v6703 + v6701)
  t107 = (v6705 * v6262)
  t108 = (v6484 + v6713)
  t109 = (v6740 | v6638)
  t110 = (v6780 - v6782)
  t111 = (v6804 - v6796)
  t112 = (v6784 - v6818)
  t113 = (v6842 - v6814)
  t114 = (v6826 - v6872)
  t115 = (v6876 * v6638)
  t116 = (v6888 - v6850)
  t117 = (v6890 - v6814)
  t118 = (v6906 - v6874)
  t119 = (v6814 + v6850)
  t120 = (v6922 + v6872)
  t121 = (v6914 - v6884)
  t122 = (v6930 + v6884)
  t123 = (v7010 * v7002)
  t124 = (v7023 + v7017)
  t125 = (v7123 + v5859)
  t126 = (v7155 + v7147)
  t127 = (v7157 + v5588)
  t128 = (v7319 * v7317)
  t129 = (v7325 >> 0x20)
  t130 = (v7334 >> 0x3c)
  t131 = (v7327 >> (zext<64>(extract<7:0>(v7336)) & 0x3f))
  t132 = (v7343 ^ v7321)
  t133 = (v7350 * v7317)
  t134 = (v7357 ^ v7315)
  t135 = (v7368 * v7361)
  t136 = (v7374 ^ v7370)
  t137 = (v7361 * v7391)
  t138 = (v7397 ^ v7393)
  t139 = (v7416 * v7313)
  t140 = extract<127:64>((zext<?>(v7416) * zext<?>(v7313)))
  t141 = extract<63:0>(bvudiv(concat(v7419, v7418), zext<?>(v7205)))
  t142 = extract<63:0>(bvurem(concat(v7419, v7418), zext<?>(v7205)))
  t143 = extract<63:56>(v2059)
  t144 = extract<55:48>(v2059)
  t145 = extract<47:40>(v2059)
  t146 = extract<39:32>(v2059)
  t147 = extract<31:24>(v2059)
  t148 = extract<23:16>(v2059)
  t149 = extract<15:8>(v2059)
  t150 = extract<63:56>(v2050)
  t151 = extract<55:48>(v2050)
  t152 = extract<47:40>(v2050)
  t153 = extract<39:32>(v2050)
  t154 = extract<31:24>(v2050)
  t155 = extract<23:16>(v2050)
  t156 = extract<15:8>(v2050)
  t157 = extract<63:56>(v2056)
  t158 = extract<55:48>(v2056)
  t159 = extract<47:40>(v2056)
  t160 = extract<39:32>(v2056)
  t161 = extract<31:24>(v2056)
  t162 = extract<23:16>(v2056)
  t163 = extract<15:8>(v2056)
  t164 = extract<63:56>(v2048)
  t165 = extract<55:48>(v2048)
  t166 = extract<47:40>(v2048)
  t167 = extract<39:32>(v2048)
  t168 = extract<31:24>(v2048)
  t169 = extract<23:16>(v2048)
  t170 = extract<15:8>(v2048)
  t171 = extract<63:56>(v2049)
  t172 = extract<55:48>(v2049)
  t173 = extract<47:40>(v2049)
  t174 = extract<39:32>(v2049)
  t175 = extract<31:24>(v2049)
  t176 = extract<23:16>(v2049)
  t177 = extract<15:8>(v2049)
  t178 = extract<63:56>(v2055)
  t179 = extract<55:48>(v2055)
  t180 = extract<47:40>(v2055)
  t181 = extract<39:32>(v2055)
  t182 = extract<31:24>(v2055)
  t183 = extract<23:16>(v2055)
  t184 = extract<15:8>(v2055)
  t185 = extract<63:56>(v2054)
  t186 = extract<55:48>(v2054)
  t187 = extract<47:40>(v2054)
  t188 = extract<39:32>(v2054)
  t189 = extract<31:24>(v2054)
  t190 = extract<23:16>(v2054)
  t191 = extract<15:8>(v2054)
  t192 = extract<63:56>(v2051)
  t193 = extract<55:48>(v2051)
  t194 = extract<47:40>(v2051)
  t195 = extract<39:32>(v2051)
  t196 = extract<31:24>(v2051)
  t197 = extract<23:16>(v2051)
  t198 = extract<15:8>(v2051)
  t199 = extract<63:56>(v2247)
  t200 = extract<55:48>(v2247)
  t201 = extract<47:40>(v2247)
  t202 = extract<39:32>(v2247)
  t203 = extract<31:24>(v2247)
  t204 = extract<23:16>(v2247)
  t205 = extract<15:8>(v2247)
  t206 = extract<63:56>(v2058)
  t207 = extract<55:48>(v2058)
  t208 = extract<47:40>(v2058)
  t209 = extract<39:32>(v2058)
  t210 = extract<31:24>(v2058)
  t211 = extract<23:16>(v2058)
  t212 = extract<15:8>(v2058)
  t213 = extract<63:56>(v2053)
  t214 = extract<55:48>(v2053)
  t215 = extract<47:40>(v2053)
  t216 = extract<39:32>(v2053)
  t217 = extract<31:24>(v2053)
  t218 = extract<23:16>(v2053)
  t219 = extract<15:8>(v2053)
  t220 = extract<63:56>(v2057)
  t221 = extract<55:48>(v2057)
  t222 = extract<47:40>(v2057)
  t223 = extract<39:32>(v2057)
  t224 = extract<31:24>(v2057)
  t225 = extract<23:16>(v2057)
  t226 = extract<15:8>(v2057)
  t227 = extract<63:56>(v2805)
  t228 = extract<55:48>(v2805)
  t229 = extract<47:40>(v2805)
  t230 = extract<39:32>(v2805)
  t231 = extract<31:24>(v2805)
  t232 = extract<23:16>(v2805)
  t233 = extract<15:8>(v2805)
  t234 = extract<63:56>(v2818)
  t235 = extract<55:48>(v2818)
  t236 = extract<47:40>(v2818)
  t237 = extract<39:32>(v2818)
  t238 = extract<31:24>(v2818)
  t239 = extract<23:16>(v2818)
  t240 = extract<15:8>(v2818)
  t241 = extract<63:56>(v2833)
  t242 = extract<55:48>(v2833)
  t243 = extract<47:40>(v2833)
  t244 = extract<39:32>(v2833)
  t245 = extract<31:24>(v2833)
  t246 = extract<23:16>(v2833)
  t247 = extract<15:8>(v2833)
  t248 = extract<63:56>(v2846)
  t249 = extract<55:48>(v2846)
  t250 = extract<47:40>(v2846)
  t251 = extract<39:32>(v2846)
  t252 = extract<31:24>(v2846)
  t253 = extract<23:16>(v2846)
  t254 = extract<15:8>(v2846)
  t255 = extract<63:56>(v2910)
  t256 = extract<55:48>(v2910)
  t257 = extract<47:40>(v2910)
  t258 = extract<39:32>(v2910)
  t259 = extract<31:24>(v2910)
  t260 = extract<23:16>(v2910)
  t261 = extract<15:8>(v2910)
  t262 = extract<63:56>(v2945)
  t263 = extract<55:48>(v2945)
  t264 = extract<47:40>(v2945)
  t265 = extract<39:32>(v2945)
  t266 = extract<31:24>(v2945)
  t267 = extract<23:16>(v2945)
  t268 = extract<15:8>(v2945)
  t269 = extract<63:56>(v2971)
  t270 = extract<55:48>(v2971)
  t271 = extract<47:40>(v2971)
  t272 = extract<39:32>(v2971)
  t273 = extract<31:24>(v2971)
  t274 = extract<23:16>(v2971)
  t275 = extract<15:8>(v2971)
  t276 = extract<63:56>(v2997)
  t277 = extract<55:48>(v2997)
  t278 = extract<47:40>(v2997)
  t279 = extract<39:32>(v2997)
  t280 = extract<31:24>(v2997)
  t281 = extract<23:16>(v2997)
  t282 = extract<15:8>(v2997)
  t283 = extract<63:56>(v3010)
  t284 = extract<55:48>(v3010)
  t285 = extract<47:40>(v3010)
  t286 = extract<39:32>(v3010)
  t287 = extract<31:24>(v3010)
  t288 = extract<23:16>(v3010)
  t289 = extract<15:8>(v3010)
  t290 = extract<63:56>(v2943)
  t291 = extract<55:48>(v2943)
  t292 = extract<47:40>(v2943)
  t293 = extract<39:32>(v2943)
  t294 = extract<31:24>(v2943)
  t295 = extract<23:16>(v2943)
  t296 = extract<15:8>(v2943)
  t297 = (extract<31:0>(v5006) & 0x1)
  t298 = extract<63:56>(v5053)
  t299 = extract<55:48>(v5053)
  t300 = extract<47:40>(v5053)
  t301 = extract<39:32>(v5053)
  t302 = extract<31:24>(v5052)
  t303 = extract<23:16>(v5052)
  t304 = extract<15:8>(v5052)
  t305 = extract<63:56>(v5588)
  t306 = extract<55:48>(v5588)
  t307 = extract<47:40>(v5588)
  t308 = extract<39:32>(v5588)
  t309 = extract<31:24>(v5588)
  t310 = extract<23:16>(v5588)
  t311 = extract<15:8>(v5588)
  t312 = extract<63:56>(v5859)
  t313 = extract<55:48>(v5859)
  t314 = extract<47:40>(v5859)
  t315 = extract<39:32>(v5859)
  t316 = extract<31:24>(v5859)
  t317 = extract<23:16>(v5859)
  t318 = extract<15:8>(v5859)
  t319 = extract<63:56>(v5596)
  t320 = extract<55:48>(v5596)
  t321 = extract<47:40>(v5596)
  t322 = extract<39:32>(v5596)
  t323 = extract<31:24>(v5596)
  t324 = extract<23:16>(v5596)
  t325 = extract<15:8>(v5596)
  t326 = extract<63:56>(v6072)
  t327 = extract<55:48>(v6072)
  t328 = extract<47:40>(v6072)
  t329 = extract<39:32>(v6072)
  t330 = extract<31:24>(v6072)
  t331 = extract<23:16>(v6072)
  t332 = extract<15:8>(v6072)
  t333 = extract<63:56>(v6419)
  t334 = extract<55:48>(v6419)
  t335 = extract<47:40>(v6419)
  t336 = extract<39:32>(v6419)
  t337 = extract<31:24>(v6419)
  t338 = extract<23:16>(v6419)
  t339 = extract<15:8>(v6419)
  t340 = extract<63:56>(v6664)
  t341 = extract<55:48>(v6664)
  t342 = extract<47:40>(v6664)
  t343 = extract<39:32>(v6664)
  t344 = extract<31:24>(v6664)
  t345 = extract<23:16>(v6664)
  t346 = extract<15:8>(v6664)
  t347 = extract<63:56>(v6717)
  t348 = extract<55:48>(v6717)
  t349 = extract<47:40>(v6717)
  t350 = extract<39:32>(v6717)
  t351 = extract<31:24>(v6717)
  t352 = extract<23:16>(v6717)
  t353 = extract<15:8>(v6717)
  t354 = extract<63:56>(v6958)
  t355 = extract<55:48>(v6958)
  t356 = extract<47:40>(v6958)
  t357 = extract<39:32>(v6958)
  t358 = extract<31:24>(v6958)
  t359 = extract<23:16>(v6958)
  t360 = extract<15:8>(v6958)
  t361 = extract<63:56>(v6273)
  t362 = extract<55:48>(v6273)
  t363 = extract<47:40>(v6273)
  t364 = extract<39:32>(v6273)
  t365 = extract<31:24>(v6273)
  t366 = extract<23:16>(v6273)
  t367 = extract<15:8>(v6273)
  t368 = extract<63:56>(v7031)
  t369 = extract<55:48>(v7031)
  t370 = extract<47:40>(v7031)
  t371 = extract<39:32>(v7031)
  t372 = extract<31:24>(v7031)
  t373 = extract<23:16>(v7031)
  t374 = extract<15:8>(v7031)
  t375 = extract<63:56>(v7241)
  t376 = extract<55:48>(v7241)
  t377 = extract<47:40>(v7241)
  t378 = extract<39:32>(v7241)
  t379 = extract<31:24>(v7241)
  t380 = extract<23:16>(v7241)
  t381 = extract<15:8>(v7241)
  t382 = extract<63:56>(v7199)
  t383 = extract<55:48>(v7199)
  t384 = extract<47:40>(v7199)
  t385 = extract<39:32>(v7199)
  t386 = extract<31:24>(v7199)
  t387 = extract<23:16>(v7199)
  t388 = extract<15:8>(v7199)
  t389 = extract<63:56>(v7233)
  t390 = extract<55:48>(v7233)
  t391 = extract<47:40>(v7233)
  t392 = extract<39:32>(v7233)
  t393 = extract<31:24>(v7233)
  t394 = extract<23:16>(v7233)
  t395 = extract<15:8>(v7233)
  t396 = (v7227 & v7376)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181725ea3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180eb2ead: mov rbp, rsp
    rbp = v2770;

    // 0x180eb2eb7: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180eb2ec2: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180eb2ece: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180eb2ed7: mov r11, qword ptr [r12 + 0x50]
    r11 = v2234;

    // 0x180eb2edc: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180eb2ee8: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180eb2ef7: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x180eb2f2a: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x180eb2f39: mov rax, rsi
    rax = v2912;

    // 0x180eb2f3c: mov rbx, rsi
    rbx = v2912;

    // 0x180eb2f3f: sub rax, rcx
    rax = t1;

    // 0x180eb2f42: mov rsi, rcx
    rsi = v2910;

    // 0x180eb2f4c: imul rax, rdx
    rax = v2918;

    // 0x180eb2f50: mov r14, qword ptr [r12 + 0xa0]
    r14 = v2055;

    // 0x180eb2f58: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x180eb2f64: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x180eb2f70: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x180eb2f8e: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x180eb2f9a: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x180eb2fa9: mov r13, qword ptr [r12 + 0x170]
    r13 = v2411;

    // 0x180eb2fb5: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x180eb2fd1: mov r9, rax
    r9 = v3038;

    // 0x180eb2fec: or rsi, r9
    rsi = v3053;

    // 0x180eb300e: or rdi, rax
    rdi = v3140;

    // 0x180eb302e: mov rax, rbx
    rax = v2916;

    // 0x180eb3034: imul rax, rdx
    rax = v3192;

    // 0x180eb3056: mov rax, rbx
    rax = v2916;

    // 0x180eb3060: sub rax, r14
    rax = t2;

    // 0x180eb3063: imul rax, rdx
    rax = v3247;

    // 0x180eb307b: mov rsi, rbx
    rsi = v2916;

    // 0x180eb308e: imul rdi, rdx
    rdi = v3299;

    // 0x180eb30e5: mov r9, r15
    r9 = v2859;

    // 0x180eb30f8: imul rax, rdx
    rax = v3403;

    // 0x180eb3130: imul rdi, r8
    rdi = v3461;

    // 0x180eb3134: mov r15, r8
    r15 = v3432;

    // 0x180eb3184: add rax, r8
    rax = v3559;

    // 0x180eb31b1: imul r8, rdx
    r8 = v3609;

    // 0x180eb31c6: mov r13, rbx
    r13 = v2916;

    // 0x180eb31c9: mov rsi, rbx
    rsi = v2916;

    // 0x180eb31cc: sub rsi, rcx
    rsi = t3;

    // 0x180eb31cf: mov rdi, rdx
    rdi = v2908;

    // 0x180eb31d2: imul rdi, rsi
    rdi = v3656;

    // 0x180eb31e3: sub rsi, rbx
    rsi = t4;

    // 0x180eb31f0: add r8, rsi
    r8 = t5;

    // 0x180eb31f3: mov rax, qword ptr [rdi + rcx]
    rax = v3341;

    // 0x180eb31f7: add rbx, rcx
    rbx = t6;

    // 0x180eb31fa: imul r8, rdx
    r8 = v3689;

    // 0x180eb31fe: add rbx, r8
    rbx = t7;

    // 0x180eb3201: mov rcx, r11
    rcx = v2831;

    // 0x180eb3238: imul rdi, r15
    rdi = v3759;

    // 0x180eb3250: mov r8, rax
    r8 = v3697;

    // 0x180eb325a: mov rcx, r8
    rcx = v3826;

    // 0x180eb3261: mov r9, r8
    r9 = v3826;

    // 0x180eb327f: mov r11, r9
    r11 = v3872;

    // 0x180eb328c: mov r8, rax
    r8 = v3697;

    // 0x180eb3296: mov rcx, r8
    rcx = v3889;

    // 0x180eb329d: mov rsi, r8
    rsi = v3889;

    // 0x180eb32b1: mov r10, rax
    r10 = v3697;

    // 0x180eb32bb: mov rcx, r10
    rcx = v3929;

    // 0x180eb32c9: mov r12, r10
    r12 = v3929;

    // 0x180eb3302: mov r8, rax
    r8 = v3697;

    // 0x180eb330c: mov rcx, r8
    rcx = v4029;

    // 0x180eb3313: mov r10, r8
    r10 = v4029;

    // 0x180eb3367: mov rcx, rax
    rcx = v4142;

    // 0x180eb336e: mov r12, rax
    r12 = v4142;

    // 0x180eb33a8: mov r13, qword ptr [rbp - 0x70]
    r13 = v3023;

    // 0x180eb33ac: mov r9, r13
    r9 = v4223;

    // 0x180eb33af: xor r9, rsi
    r9 = v4221;

    // 0x180eb33b6: mov rcx, r9
    rcx = v4234;

    // 0x180eb33bd: mov r8, r9
    r8 = v4234;

    // 0x180eb33d4: mov r12, r13
    r12 = v4223;

    // 0x180eb33d7: xor r12, r10
    r12 = v4270;

    // 0x180eb33de: mov rcx, r12
    rcx = v4281;

    // 0x180eb33e5: mov r9, r12
    r9 = v4281;

    // 0x180eb3407: mov r10, r13
    r10 = v4223;

    // 0x180eb340a: xor r10, rsi
    r10 = v4332;

    // 0x180eb3411: mov rcx, r10
    rcx = v4343;

    // 0x180eb3418: mov r12, r10
    r12 = v4343;

    // 0x180eb344a: mov r14, qword ptr [rbp - 0x50]
    r14 = v3391;

    // 0x180eb3461: sub r9, rdi
    r9 = v4434;

    // 0x180eb3464: imul r9, rax
    r9 = v4436;

    // 0x180eb3479: mov r12, r13
    r12 = v4223;

    // 0x180eb347c: mov rax, r13
    rax = v4223;

    // 0x180eb347f: xor r12, r10
    r12 = v4457;

    // 0x180eb3486: mov rcx, r12
    rcx = v4470;

    // 0x180eb348d: mov r13, r12
    r13 = v4470;

    // 0x180eb34b7: mov r13, rsi
    r13 = v4541;

    // 0x180eb34c7: mov r12, rax
    r12 = v4461;

    // 0x180eb34ca: xor r12, r10
    r12 = v4547;

    // 0x180eb34d1: mov rcx, r12
    rcx = v4558;

    // 0x180eb34d8: mov rax, r12
    rax = v4558;

    // 0x180eb34f7: add r9, rdi
    r9 = v4444;

    // 0x180eb34fa: mov rcx, rax
    rcx = v4616;

    // 0x180eb3511: add r11, r9
    r11 = v4634;

    // 0x180eb351e: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2945;

    // 0x180eb3522: mov r9, rdx
    r9 = v4676;

    // 0x180eb3525: xor r9, rdi
    r9 = t8;

    // 0x180eb3528: imul r9, rdi
    r9 = t9;

    // 0x180eb352c: mov rcx, r9
    rcx = v4687;

    // 0x180eb352f: shr rcx, 0x3c
    rcx = t10;

    // 0x180eb3533: mov r8, r9
    r8 = v4687;

    // 0x180eb3536: shr r8, 0x20
    r8 = t11;

    // 0x180eb353a: shr r8, cl
    r8 = t12;

    // 0x180eb353d: xor r8, r9
    r8 = t13;

    // 0x180eb354a: mov r12, rdx
    r12 = v4676;

    // 0x180eb354d: xor r12, r10
    r12 = t14;

    // 0x180eb3550: imul r12, r10
    r12 = t15;

    // 0x180eb3554: mov rcx, r12
    rcx = v4734;

    // 0x180eb3557: shr rcx, 0x3c
    rcx = t16;

    // 0x180eb355b: mov r9, r12
    r9 = v4734;

    // 0x180eb355e: shr r9, 0x20
    r9 = t17;

    // 0x180eb3562: shr r9, cl
    r9 = t18;

    // 0x180eb3565: imul r8, rdi
    r8 = t19;

    // 0x180eb3569: xor r9, r12
    r9 = t20;

    // 0x180eb356c: imul r9, r10
    r9 = t21;

    // 0x180eb3570: xor r9, r8
    r9 = t22;

    // 0x180eb357d: mov r10, rdx
    r10 = v4676;

    // 0x180eb3580: xor r10, rdi
    r10 = t23;

    // 0x180eb3583: imul r10, rdi
    r10 = t24;

    // 0x180eb3587: mov rcx, r10
    rcx = v4796;

    // 0x180eb358a: shr rcx, 0x3c
    rcx = t25;

    // 0x180eb358e: mov r12, r10
    r12 = v4796;

    // 0x180eb3591: shr r12, 0x20
    r12 = t26;

    // 0x180eb3595: shr r12, cl
    r12 = t27;

    // 0x180eb35a2: xor rcx, r9
    rcx = t28;

    // 0x180eb35a5: xor r12, r10
    r12 = t29;

    // 0x180eb35a8: imul r12, rdi
    r12 = t30;

    // 0x180eb35ac: xor r12, r8
    r12 = t31;

    // 0x180eb35b9: xor r9, r12
    r9 = t32;

    // 0x180eb35bc: or r9, rcx
    r9 = t33;

    // 0x180eb35c9: mov r10, rdx
    r10 = v4676;

    // 0x180eb35cc: xor r10, rdi
    r10 = t34;

    // 0x180eb35cf: imul r10, rdi
    r10 = t35;

    // 0x180eb35d3: mov rcx, r10
    rcx = v4879;

    // 0x180eb35d6: shr rcx, 0x3c
    rcx = t36;

    // 0x180eb35da: mov r12, r10
    r12 = v4879;

    // 0x180eb35dd: shr r12, 0x20
    r12 = t37;

    // 0x180eb35e1: shr r12, cl
    r12 = t38;

    // 0x180eb35e4: xor r12, r10
    r12 = t39;

    // 0x180eb35e7: imul r12, rdi
    r12 = t40;

    // 0x180eb35eb: xor r12, r8
    r12 = t41;

    // 0x180eb35f8: xor rcx, r12
    rcx = t42;

    // 0x180eb35fb: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3432;

    // 0x180eb3602: mov r12, r14
    r12 = v4412;

    // 0x180eb361d: imul rdi, rax
    rdi = v4950;

    // 0x180eb3623: or rcx, r9
    rcx = t43;

    // 0x180eb3630: mov rcx, qword ptr [rcx + rbx]
    rcx = v3341;

    // 0x180eb3638: sete al
    rax = t44;

    // 0x180eb363b: mov rbx, rax
    rbx = v5004;

    // 0x180eb3648: mov r10, rdx
    r10 = v4676;

    // 0x180eb364b: xor r10, r9
    r10 = t45;

    // 0x180eb364e: imul r10, r9
    r10 = t46;

    // 0x180eb3652: mov rcx, r10
    rcx = v5019;

    // 0x180eb3655: shr rcx, 0x3c
    rcx = t47;

    // 0x180eb3659: mov rax, r10
    rax = v5019;

    // 0x180eb365c: shr rax, 0x20
    rax = t48;

    // 0x180eb3660: shr rax, cl
    rax = t49;

    // 0x180eb3663: mov rcx, qword ptr [rbp - 8]
    rcx = v3788;

    // 0x180eb366b: and ebx, esi
    rbx = t50;

    // 0x180eb366d: mov rdx, rbx
    rdx = v5053;

    // 0x180eb3674: xor rax, r10
    rax = t51;

    // 0x180eb3677: imul rax, r9
    rax = t52;

    // 0x180eb367b: xor rax, r8
    rax = t53;

    // 0x180eb367e: sub rax, r11
    rax = t54;

    // 0x180eb3681: sub rax, rdi
    rax = t55;

    // 0x180eb368e: mov rbx, r14
    rbx = v5050;

    // 0x180eb3691: xor rbx, r10
    rbx = v5107;

    // 0x180eb3698: mov rcx, rbx
    rcx = v5118;

    // 0x180eb369f: mov r9, rbx
    r9 = v5118;

    // 0x180eb36b3: add r8, rax
    r8 = t56;

    // 0x180eb36c7: mov r10, r14
    r10 = v5050;

    // 0x180eb36ca: mov rsi, r14
    rsi = v5050;

    // 0x180eb36cd: xor r10, rax
    r10 = v5168;

    // 0x180eb36d4: mov rcx, r10
    rcx = v5181;

    // 0x180eb36db: mov rbx, r10
    rbx = v5181;

    // 0x180eb3706: mov rbx, r14
    rbx = v5050;

    // 0x180eb3709: xor rbx, r10
    rbx = v5237;

    // 0x180eb3710: mov rcx, rbx
    rcx = v5248;

    // 0x180eb3717: mov r15, rbx
    r15 = v5248;

    // 0x180eb3738: imul r8, rdx
    r8 = t57;

    // 0x180eb373c: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3503;

    // 0x180eb3746: lea r10, [rdi + r8]
    r10 = t58;

    // 0x180eb374a: add r10, r11
    r10 = t59;

    // 0x180eb3757: sub rbx, r10
    rbx = t60;

    // 0x180eb3773: mov r15, rsi
    r15 = v5172;

    // 0x180eb377d: xor r15, rax
    r15 = v5354;

    // 0x180eb3784: mov rcx, r15
    rcx = v5376;

    // 0x180eb378b: mov r13, r15
    r13 = v5376;

    // 0x180eb37c0: xor rsi, r13
    rsi = v5449;

    // 0x180eb37c7: mov rcx, rsi
    rcx = v5458;

    // 0x180eb37ce: mov rdx, rsi
    rdx = v5458;

    // 0x180eb37e9: mov rax, rdx
    rax = v5507;

    // 0x180eb37f2: sub rax, r8
    rax = t61;

    // 0x180eb37f5: sub rax, rbx
    rax = v5532;

    // 0x180eb3802: add rcx, rax
    rcx = t62;

    // 0x180eb3805: add r10, qword ptr [rbp - 0x88]
    r10 = t63;

    // 0x180eb380c: add r10, rbx
    r10 = v5558;

    // 0x180eb3819: add rax, r10
    rax = t64;

    // 0x180eb3820: add rax, rcx
    rax = v5576;

    // 0x180eb3823: mov r13, rax
    r13 = v5588;

    // 0x180eb382d: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2818;

    // 0x180eb3831: mov r9, qword ptr [rbp - 0x18]
    r9 = v4991;

    // 0x180eb3835: sub rcx, r9
    rcx = t65;

    // 0x180eb3838: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4203;

    // 0x180eb383c: mov rax, rsi
    rax = v5621;

    // 0x180eb3843: add r9, rax
    r9 = v5611;

    // 0x180eb3846: mov rbx, qword ptr [rbp - 0x80]
    rbx = v2997;

    // 0x180eb384a: sub rbx, r9
    rbx = t66;

    // 0x180eb384d: mov r10, qword ptr [rbp - 0x48]
    r10 = v4416;

    // 0x180eb3851: imul rbx, r10
    rbx = v5639;

    // 0x180eb3855: add rax, rbx
    rax = v5649;

    // 0x180eb3858: sub rcx, rax
    rcx = t67;

    // 0x180eb385b: mov rax, qword ptr [rbp - 0x68]
    rax = v4089;

    // 0x180eb385f: mov rdi, qword ptr [rbp - 0x30]
    rdi = v4616;

    // 0x180eb3873: mov r8, qword ptr [rbp - 0x60]
    r8 = v4587;

    // 0x180eb3882: sub rdx, r11
    rdx = v5708;

    // 0x180eb3892: mov rdx, rax
    rdx = v5726;

    // 0x180eb38a3: mov rdi, rsi
    rdi = v5621;

    // 0x180eb38b0: add rsi, rax
    rsi = v5744;

    // 0x180eb38b3: imul rsi, r10
    rsi = v5746;

    // 0x180eb38d3: mov r10, r8
    r10 = v5691;

    // 0x180eb38d6: sub rax, rsi
    rax = v5769;

    // 0x180eb38e6: mov r8, qword ptr [rbp - 0x58]
    r8 = v4958;

    // 0x180eb38ea: imul rsi, r8
    rsi = v5814;

    // 0x180eb3902: mov r12, qword ptr [rbp - 8]
    r12 = v5053;

    // 0x180eb3906: imul rsi, r12
    rsi = t68;

    // 0x180eb390e: sub rax, rsi
    rax = t69;

    // 0x180eb391b: add rsi, rax
    rsi = t70;

    // 0x180eb3929: sub rax, rsi
    rax = v5874;

    // 0x180eb3936: add rsi, rax
    rsi = t71;

    // 0x180eb394f: or r15, r14
    r15 = v5339;

    // 0x180eb3952: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2945;

    // 0x180eb3956: sub rdx, r9
    rdx = t72;

    // 0x180eb3959: sub rdx, rbx
    rdx = t73;

    // 0x180eb395c: add rbx, r9
    rbx = t74;

    // 0x180eb395f: mov rax, rcx
    rax = v5661;

    // 0x180eb3966: sub rdx, rax
    rdx = v5972;

    // 0x180eb3969: sub rcx, rax
    rcx = v5661;

    // 0x180eb396c: add rbx, rax
    rbx = v5980;

    // 0x180eb396f: mov rax, rdx
    rax = v5994;

    // 0x180eb3972: imul rax, r8
    rax = v6018;

    // 0x180eb3976: sub rcx, rax
    rcx = t75;

    // 0x180eb3979: sub rdx, rax
    rdx = t76;

    // 0x180eb397c: add rbx, rax
    rbx = t77;

    // 0x180eb397f: imul rcx, r12
    rcx = t78;

    // 0x180eb3983: sub rdx, rcx
    rdx = t79;

    // 0x180eb3986: add rbx, rcx
    rbx = t80;

    // 0x180eb398d: add rbx, rdx
    rbx = v6060;

    // 0x180eb3990: mov r9, qword ptr [rbp - 0xc0]
    r9 = v2673;

    // 0x180eb39a8: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3391;

    // 0x180eb39de: or r13, qword ptr [rbp - 0x100]
    r13 = v2878;

    // 0x180eb39ef: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2958;

    // 0x180eb39f9: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v2910;

    // 0x180eb3a00: sub rdx, rsi
    rdx = t81;

    // 0x180eb3a03: sub rdx, rax
    rdx = t82;

    // 0x180eb3a10: add r11, rdx
    r11 = t83;

    // 0x180eb3a13: mov rdx, qword ptr [rbp - 0x108]
    rdx = v2833;

    // 0x180eb3a1a: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3010;

    // 0x180eb3a21: sub rdx, rsi
    rdx = t84;

    // 0x180eb3a24: mov rax, rdi
    rax = v5742;

    // 0x180eb3a2b: or r13, r8
    r13 = v5822;

    // 0x180eb3a2e: or r13, r12
    r13 = t85;

    // 0x180eb3a31: mov rbx, r10
    rbx = v5802;

    // 0x180eb3a34: or r13, r10
    r13 = v6246;

    // 0x180eb3a37: or r13, r15
    r13 = v6255;

    // 0x180eb3a3a: imul r11, r13
    r11 = t86;

    // 0x180eb3a3e: add r11, rcx
    r11 = t87;

    // 0x180eb3a41: sub rcx, rsi
    rcx = t88;

    // 0x180eb3a44: sub rcx, rax
    rcx = v6281;

    // 0x180eb3a47: mov r10, qword ptr [rbp - 0x48]
    r10 = v4416;

    // 0x180eb3a4b: imul rcx, r10
    rcx = v6289;

    // 0x180eb3a4f: add rcx, rax
    rcx = v6299;

    // 0x180eb3a52: add rsi, rcx
    rsi = t89;

    // 0x180eb3a55: sub rdx, rcx
    rdx = t90;

    // 0x180eb3a58: mov rax, rdx
    rax = v6319;

    // 0x180eb3a5f: add rsi, rax
    rsi = v6311;

    // 0x180eb3a62: add rcx, rax
    rcx = v6303;

    // 0x180eb3a65: sub rdx, rax
    rdx = v6319;

    // 0x180eb3a68: neg rcx
    rcx = t91;

    // 0x180eb3a6b: mov rax, rcx
    rax = v6357;

    // 0x180eb3a6e: imul rax, r8
    rax = v6365;

    // 0x180eb3a72: add rsi, rax
    rsi = t92;

    // 0x180eb3a75: sub rdx, rax
    rdx = t93;

    // 0x180eb3a78: sub rcx, rax
    rcx = t94;

    // 0x180eb3a7b: imul rdx, r12
    rdx = t95;

    // 0x180eb3a7f: add rsi, rdx
    rsi = t96;

    // 0x180eb3a82: sub rcx, rdx
    rcx = t97;

    // 0x180eb3a89: add rcx, rsi
    rcx = v6399;

    // 0x180eb3a8c: mov r12, r9
    r12 = v6080;

    // 0x180eb3a93: mov rcx, qword ptr [rbp - 0x110]
    rcx = v2846;

    // 0x180eb3a9a: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3321;

    // 0x180eb3aa1: sub rcx, rsi
    rcx = t98;

    // 0x180eb3aae: add rcx, rax
    rcx = t99;

    // 0x180eb3ab1: mov rax, rdi
    rax = v5742;

    // 0x180eb3ab8: add rsi, rax
    rsi = v6442;

    // 0x180eb3abb: mov r9, qword ptr [rbp - 0x78]
    r9 = v2958;

    // 0x180eb3abf: mov r14, qword ptr [rbp - 0x90]
    r14 = v6117;

    // 0x180eb3ada: mov rdi, rsi
    rdi = v6468;

    // 0x180eb3aea: imul rsi, r10
    rsi = v6504;

    // 0x180eb3aee: sub rcx, rax
    rcx = v6454;

    // 0x180eb3af1: sub rcx, rsi
    rcx = t100;

    // 0x180eb3af7: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v5172;

    // 0x180eb3b01: mov rdi, rcx
    rdi = v6524;

    // 0x180eb3b08: sub rdx, rdi
    rdx = v6542;

    // 0x180eb3b18: add rax, qword ptr [rbp - 0xe0]
    rax = v3341;

    // 0x180eb3b22: sub rcx, rdi
    rcx = v6524;

    // 0x180eb3b25: add rax, rdi
    rax = v6582;

    // 0x180eb3b28: mov rdi, rdx
    rdi = v6566;

    // 0x180eb3b2b: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4958;

    // 0x180eb3b2f: imul rdi, rsi
    rdi = v6606;

    // 0x180eb3b33: sub rcx, rdi
    rcx = t101;

    // 0x180eb3b3c: mov rbx, qword ptr [rbp - 8]
    rbx = v5053;

    // 0x180eb3b40: imul rcx, rbx
    rcx = t102;

    // 0x180eb3b44: sub rdx, rcx
    rdx = t103;

    // 0x180eb3b47: add rax, rcx
    rax = v6640;

    // 0x180eb3b4e: add rax, rdx
    rax = v6652;

    // 0x180eb3b59: mov rax, qword ptr [rbp - 0xf0]
    rax = v2943;

    // 0x180eb3b60: sub rax, r9
    rax = t104;

    // 0x180eb3b63: sub rax, r14
    rax = t105;

    // 0x180eb3b66: mov rcx, rax
    rcx = v6693;

    // 0x180eb3b73: add rax, rcx
    rax = t106;

    // 0x180eb3b76: imul rax, r13
    rax = t107;

    // 0x180eb3b7a: add r8, rax
    r8 = t108;

    // 0x180eb3b85: mov r8, r10
    r8 = v6297;

    // 0x180eb3b88: mov r14, r10
    r14 = v6297;

    // 0x180eb3b8e: mov r10, rsi
    r10 = v6608;

    // 0x180eb3b91: or r14, rbx
    r14 = t109;

    // 0x180eb3b94: mov r9, qword ptr [rbp - 0x60]
    r9 = v4587;

    // 0x180eb3b98: or r14, r9
    r14 = v6749;

    // 0x180eb3b9b: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4203;

    // 0x180eb3b9f: or r14, rcx
    r14 = v6758;

    // 0x180eb3bb0: mov rdi, qword ptr [rbp - 0x118]
    rdi = v2971;

    // 0x180eb3bb7: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3697;

    // 0x180eb3bbe: sub rdi, rdx
    rdi = t110;

    // 0x180eb3bc5: add rdx, rcx
    rdx = v6782;

    // 0x180eb3bc8: mov rsi, qword ptr [rbp - 0x128]
    rsi = v2805;

    // 0x180eb3bcf: sub rsi, rdx
    rsi = t111;

    // 0x180eb3bd2: imul rsi, r8
    rsi = v6806;

    // 0x180eb3bd6: add rcx, rsi
    rcx = v6814;

    // 0x180eb3bd9: sub rdi, rcx
    rdi = t112;

    // 0x180eb3bdc: mov rcx, rdi
    rcx = v6826;

    // 0x180eb3be3: mov r8, qword ptr [rbp - 0x120]
    r8 = v2984;

    // 0x180eb3bed: mov r9, rdx
    r9 = v6796;

    // 0x180eb3bf0: sub r8, rsi
    r8 = t113;

    // 0x180eb3bf3: sub r8, rcx
    r8 = v6852;

    // 0x180eb3bf6: imul r8, r10
    r8 = v6860;

    // 0x180eb3bfa: lea rdx, [rcx + r8]
    rdx = v6868;

    // 0x180eb3bfe: mov r13, r8
    r13 = v6868;

    // 0x180eb3c01: sub rdi, rdx
    rdi = t114;

    // 0x180eb3c04: imul rdi, rbx
    rdi = t115;

    // 0x180eb3c08: mov r8, qword ptr [rbp - 0x80]
    r8 = v2997;

    // 0x180eb3c0c: sub r8, r9
    r8 = t116;

    // 0x180eb3c0f: sub r8, rsi
    r8 = t117;

    // 0x180eb3c12: sub r8, rcx
    r8 = v6898;

    // 0x180eb3c15: sub r8, r13
    r8 = t118;

    // 0x180eb3c18: add rsi, r9
    rsi = t119;

    // 0x180eb3c1b: add rsi, rdx
    rsi = t120;

    // 0x180eb3c1e: sub r8, rdi
    r8 = t121;

    // 0x180eb3c21: add rsi, rdi
    rsi = t122;

    // 0x180eb3c28: add rsi, r8
    rsi = v6946;

    // 0x180eb3c3b: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3023;

    // 0x180eb3c3f: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6137;

    // 0x180eb3c53: or r14, r15
    r14 = v6767;

    // 0x180eb3c56: imul r14, rcx
    r14 = t123;

    // 0x180eb3c67: add rcx, r14
    rcx = t124;

    // 0x180eb3c72: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4089;

    // 0x180eb3c7d: add rcx, qword ptr [rbp - 0x38]
    rcx = v7052;

    // 0x180eb3c81: mov rdx, rcx
    rdx = v7060;

    // 0x180eb3c91: add rcx, qword ptr [rbp - 0xa0]
    rcx = v7072;

    // 0x180eb3ca0: add rax, qword ptr [rbp - 0xd0]
    rax = v2831;

    // 0x180eb3cab: add rax, qword ptr [rbp - 0x28]
    rax = v7107;

    // 0x180eb3cb3: add rax, qword ptr [rbp - 0x18]
    rax = t125;

    // 0x180eb3cb7: add rax, qword ptr [rbp - 0xb0]
    rax = v7131;

    // 0x180eb3cbe: add rax, qword ptr [rbp - 0xa8]
    rax = v7139;

    // 0x180eb3ccf: add rcx, rax
    rcx = t126;

    // 0x180eb3cd2: add rcx, qword ptr [rbp - 0x98]
    rcx = t127;

    // 0x180eb3ce0: pop rbp
    rbp = v2057;

    // 0x18040766b: mov rsp, r12
    rsp = v6427;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6072;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6419;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6664;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6717;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6958;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6273;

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
    rax = v7031;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v7215;

    // 0x18014a178: mov rax, rcx
    rax = v7213;

    // 0x18014a185: mov rsi, rcx
    rsi = v7213;

    // 0x18014a188: imul rsi, r11
    rsi = t128;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7321;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t129;

    // 0x18014a193: mov rcx, rsi
    rcx = v7321;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t130;

    // 0x18014a19a: shr rdx, cl
    rdx = t131;

    // 0x18014a19d: xor rdx, rsi
    rdx = t132;

    // 0x18014a1a0: imul rdx, r11
    rdx = t133;

    // 0x18014a1a4: xor rdx, rax
    rdx = t134;

    // 0x18014a1b1: imul rax, rdx
    rax = t135;

    // 0x18014a1bf: xor rcx, rax
    rcx = t136;

    // 0x18014a1d1: imul rdx, rax
    rdx = t137;

    // 0x18014a1df: xor rsi, rdx
    rsi = t138;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7376;

    // 0x18014a1ea: mov rax, r11
    rax = v7406;

    // 0x18014a1ed: mul r10
    rax = t139;
    rdx = t140;

    // 0x18014a1f0: div r8
    rax = t141;
    rdx = t142;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t143;
    *(uint8_t*)0x7fff001fee4e = t144;
    *(uint8_t*)0x7fff001fee4d = t145;
    *(uint8_t*)0x7fff001fee4c = t146;
    *(uint8_t*)0x7fff001fee4b = t147;
    *(uint8_t*)0x7fff001fee4a = t148;
    *(uint8_t*)0x7fff001fee49 = t149;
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
    *(uint8_t*)0x7fff001fee7f = t150;
    *(uint8_t*)0x7fff001fee7e = t151;
    *(uint8_t*)0x7fff001fee7d = t152;
    *(uint8_t*)0x7fff001fee7c = t153;
    *(uint8_t*)0x7fff001fee7b = t154;
    *(uint8_t*)0x7fff001fee7a = t155;
    *(uint8_t*)0x7fff001fee79 = t156;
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
    *(uint8_t*)0x7fff001fee27 = t157;
    *(uint8_t*)0x7fff001fee26 = t158;
    *(uint8_t*)0x7fff001fee25 = t159;
    *(uint8_t*)0x7fff001fee24 = t160;
    *(uint8_t*)0x7fff001fee23 = t161;
    *(uint8_t*)0x7fff001fee22 = t162;
    *(uint8_t*)0x7fff001fee21 = t163;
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
    *(uint8_t*)0x7fff001feebf = t164;
    *(uint8_t*)0x7fff001feebe = t165;
    *(uint8_t*)0x7fff001feebd = t166;
    *(uint8_t*)0x7fff001feebc = t167;
    *(uint8_t*)0x7fff001feebb = t168;
    *(uint8_t*)0x7fff001feeba = t169;
    *(uint8_t*)0x7fff001feeb9 = t170;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t171;
    *(uint8_t*)0x7fff001feec6 = t172;
    *(uint8_t*)0x7fff001feec5 = t173;
    *(uint8_t*)0x7fff001feec4 = t174;
    *(uint8_t*)0x7fff001feec3 = t175;
    *(uint8_t*)0x7fff001feec2 = t176;
    *(uint8_t*)0x7fff001feec1 = t177;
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
    *(uint8_t*)0x7fff001feee7 = t178;
    *(uint8_t*)0x7fff001feee6 = t179;
    *(uint8_t*)0x7fff001feee5 = t180;
    *(uint8_t*)0x7fff001feee4 = t181;
    *(uint8_t*)0x7fff001feee3 = t182;
    *(uint8_t*)0x7fff001feee2 = t183;
    *(uint8_t*)0x7fff001feee1 = t184;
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
    *(uint8_t*)0x7fff001feeff = t185;
    *(uint8_t*)0x7fff001feefe = t186;
    *(uint8_t*)0x7fff001feefd = t187;
    *(uint8_t*)0x7fff001feefc = t188;
    *(uint8_t*)0x7fff001feefb = t189;
    *(uint8_t*)0x7fff001feefa = t190;
    *(uint8_t*)0x7fff001feef9 = t191;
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
    *(uint8_t*)0x7fff001fef0f = t192;
    *(uint8_t*)0x7fff001fef0e = t193;
    *(uint8_t*)0x7fff001fef0d = t194;
    *(uint8_t*)0x7fff001fef0c = t195;
    *(uint8_t*)0x7fff001fef0b = t196;
    *(uint8_t*)0x7fff001fef0a = t197;
    *(uint8_t*)0x7fff001fef09 = t198;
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
    *(uint8_t*)0x7fff001fef37 = t199;
    *(uint8_t*)0x7fff001fef36 = t200;
    *(uint8_t*)0x7fff001fef35 = t201;
    *(uint8_t*)0x7fff001fef34 = t202;
    *(uint8_t*)0x7fff001fef33 = t203;
    *(uint8_t*)0x7fff001fef32 = t204;
    *(uint8_t*)0x7fff001fef31 = t205;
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
    *(uint8_t*)0x7fff001fef67 = t206;
    *(uint8_t*)0x7fff001fef66 = t207;
    *(uint8_t*)0x7fff001fef65 = t208;
    *(uint8_t*)0x7fff001fef64 = t209;
    *(uint8_t*)0x7fff001fef63 = t210;
    *(uint8_t*)0x7fff001fef62 = t211;
    *(uint8_t*)0x7fff001fef61 = t212;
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
    *(uint8_t*)0x7fff001fef7f = t213;
    *(uint8_t*)0x7fff001fef7e = t214;
    *(uint8_t*)0x7fff001fef7d = t215;
    *(uint8_t*)0x7fff001fef7c = t216;
    *(uint8_t*)0x7fff001fef7b = t217;
    *(uint8_t*)0x7fff001fef7a = t218;
    *(uint8_t*)0x7fff001fef79 = t219;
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
    *(uint8_t*)0x7fff001fefbf = t220;
    *(uint8_t*)0x7fff001fefbe = t221;
    *(uint8_t*)0x7fff001fefbd = t222;
    *(uint8_t*)0x7fff001fefbc = t223;
    *(uint8_t*)0x7fff001fefbb = t224;
    *(uint8_t*)0x7fff001fefba = t225;
    *(uint8_t*)0x7fff001fefb9 = t226;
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

    // 0x1803b2c82: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181725eb4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181725ec5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180eb2eac: push rbp
    *(uint8_t*)0x7fff001fee37 = t220;
    *(uint8_t*)0x7fff001fee36 = t221;
    *(uint8_t*)0x7fff001fee35 = t222;
    *(uint8_t*)0x7fff001fee34 = t223;
    *(uint8_t*)0x7fff001fee33 = t224;
    *(uint8_t*)0x7fff001fee32 = t225;
    *(uint8_t*)0x7fff001fee31 = t226;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180eb2ebb: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0xb;
    *(uint8_t*)0x7fff001fedae = 0xda;
    *(uint8_t*)0x7fff001fedad = 0xbf;
    *(uint8_t*)0x7fff001fedac = 0x56;
    *(uint8_t*)0x7fff001fedab = 0xfb;
    *(uint8_t*)0x7fff001fedaa = 0xc7;
    *(uint8_t*)0x7fff001feda9 = 0xd7;
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x180eb2ec7: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t227;
    *(uint8_t*)0x7fff001fed0e = t228;
    *(uint8_t*)0x7fff001fed0d = t229;
    *(uint8_t*)0x7fff001fed0c = t230;
    *(uint8_t*)0x7fff001fed0b = t231;
    *(uint8_t*)0x7fff001fed0a = t232;
    *(uint8_t*)0x7fff001fed09 = t233;
    *(uint64_t*)0x7fff001fed08 = v2805;

    // 0x180eb2ed3: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t234;
    *(uint8_t*)0x7fff001fedfe = t235;
    *(uint8_t*)0x7fff001fedfd = t236;
    *(uint8_t*)0x7fff001fedfc = t237;
    *(uint8_t*)0x7fff001fedfb = t238;
    *(uint8_t*)0x7fff001fedfa = t239;
    *(uint8_t*)0x7fff001fedf9 = t240;
    *(uint64_t*)0x7fff001fedf8 = v2818;

    // 0x180eb2ee1: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t241;
    *(uint8_t*)0x7fff001fed2e = t242;
    *(uint8_t*)0x7fff001fed2d = t243;
    *(uint8_t*)0x7fff001fed2c = t244;
    *(uint8_t*)0x7fff001fed2b = t245;
    *(uint8_t*)0x7fff001fed2a = t246;
    *(uint8_t*)0x7fff001fed29 = t247;
    *(uint64_t*)0x7fff001fed28 = v2833;

    // 0x180eb2ef0: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t248;
    *(uint8_t*)0x7fff001fed26 = t249;
    *(uint8_t*)0x7fff001fed25 = t250;
    *(uint8_t*)0x7fff001fed24 = t251;
    *(uint8_t*)0x7fff001fed23 = t252;
    *(uint8_t*)0x7fff001fed22 = t253;
    *(uint8_t*)0x7fff001fed21 = t254;
    *(uint64_t*)0x7fff001fed20 = v2846;

    // 0x180eb2f0b: cmp r15, rax
    *(bytes<0>*)<sym> = 0x36cb240799c77c87;

    // 0x180eb2f11: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v2878;

    // 0x180eb2f24: cmp r15, rax
    *(bytes<0>*)<sym> = 0x36cb240799c77c88;

    // 0x180eb2f45: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t255;
    *(uint8_t*)0x7fff001fed4e = t256;
    *(uint8_t*)0x7fff001fed4d = t257;
    *(uint8_t*)0x7fff001fed4c = t258;
    *(uint8_t*)0x7fff001fed4b = t259;
    *(uint8_t*)0x7fff001fed4a = t260;
    *(uint8_t*)0x7fff001fed49 = t261;
    *(uint64_t*)0x7fff001fed48 = v2910;

    // 0x180eb2f60: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t262;
    *(uint8_t*)0x7fff001fee26 = t263;
    *(uint8_t*)0x7fff001fee25 = t264;
    *(uint8_t*)0x7fff001fee24 = t265;
    *(uint8_t*)0x7fff001fee23 = t266;
    *(uint8_t*)0x7fff001fee22 = t267;
    *(uint8_t*)0x7fff001fee21 = t268;
    *(uint64_t*)0x7fff001fee20 = v2945;

    // 0x180eb2f6c: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xf0;
    *(uint64_t*)0x7fff001fedb8 = v2958;

    // 0x180eb2f78: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t269;
    *(uint8_t*)0x7fff001fed1e = t270;
    *(uint8_t*)0x7fff001fed1d = t271;
    *(uint8_t*)0x7fff001fed1c = t272;
    *(uint8_t*)0x7fff001fed1b = t273;
    *(uint8_t*)0x7fff001fed1a = t274;
    *(uint8_t*)0x7fff001fed19 = t275;
    *(uint64_t*)0x7fff001fed18 = v2971;

    // 0x180eb2f87: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x60;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x4;
    *(uint64_t*)0x7fff001fed10 = v2984;

    // 0x180eb2f96: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t276;
    *(uint8_t*)0x7fff001fedb6 = t277;
    *(uint8_t*)0x7fff001fedb5 = t278;
    *(uint8_t*)0x7fff001fedb4 = t279;
    *(uint8_t*)0x7fff001fedb3 = t280;
    *(uint8_t*)0x7fff001fedb2 = t281;
    *(uint8_t*)0x7fff001fedb1 = t282;
    *(uint64_t*)0x7fff001fedb0 = v2997;

    // 0x180eb2fa2: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t283;
    *(uint8_t*)0x7fff001fed3e = t284;
    *(uint8_t*)0x7fff001fed3d = t285;
    *(uint8_t*)0x7fff001fed3c = t286;
    *(uint8_t*)0x7fff001fed3b = t287;
    *(uint8_t*)0x7fff001fed3a = t288;
    *(uint8_t*)0x7fff001fed39 = t289;
    *(uint64_t*)0x7fff001fed38 = v3010;

    // 0x180eb2fb1: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3023;

    // 0x180eb2fde: cmp esi, r8d
    *(bytes<0>*)<sym> = 0x18;

    // 0x180eb2ff3: cmp edi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180eb3038: mov qword ptr [rax + rdi], rsi
    *(uint64_t*)0x7fff001fed00 = v3182;

    // 0x180eb3059: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = t290;
    *(uint8_t*)0x7fff001fed46 = t291;
    *(uint8_t*)0x7fff001fed45 = t292;
    *(uint8_t*)0x7fff001fed44 = t293;
    *(uint8_t*)0x7fff001fed43 = t294;
    *(uint8_t*)0x7fff001fed42 = t295;
    *(uint8_t*)0x7fff001fed41 = t296;
    *(uint64_t*)0x7fff001fed40 = v2943;

    // 0x180eb3067: mov qword ptr [rax + r14], rsi
    *(uint64_t*)0x7fff001fed00 = v3226;

    // 0x180eb30a2: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0xb6;
    *(uint8_t*)0x7fff001fed5e = 0xdd;
    *(uint8_t*)0x7fff001fed5d = 0xaf;
    *(uint8_t*)0x7fff001fed5c = 0x2d;
    *(uint8_t*)0x7fff001fed5b = 0xcd;
    *(uint8_t*)0x7fff001fed5a = 0xad;
    *(uint8_t*)0x7fff001fed59 = 0x84;
    *(uint64_t*)0x7fff001fed58 = v3321;

    // 0x180eb30b6: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x2e;
    *(uint8_t*)0x7fff001fed56 = 0x2;
    *(uint8_t*)0x7fff001fed55 = 0xb4;
    *(uint8_t*)0x7fff001fed54 = 0x17;
    *(uint8_t*)0x7fff001fed53 = 0xd4;
    *(uint8_t*)0x7fff001fed52 = 0x92;
    *(uint8_t*)0x7fff001fed51 = 0xf5;
    *(uint64_t*)0x7fff001fed50 = v3341;

    // 0x180eb30c7: mov qword ptr [rax + rdi], rsi
    *(uint8_t*)0x7fff001fed07 = 0x2e;
    *(uint8_t*)0x7fff001fed06 = 0x2;
    *(uint8_t*)0x7fff001fed05 = 0xb4;
    *(uint8_t*)0x7fff001fed04 = 0x17;
    *(uint8_t*)0x7fff001fed03 = 0xd4;
    *(uint8_t*)0x7fff001fed02 = 0x92;
    *(uint8_t*)0x7fff001fed01 = 0xf5;
    *(uint64_t*)0x7fff001fed00 = v3341;

    // 0x180eb3109: cmp r15, rdi
    *(bytes<0>*)<sym> = 0x14c7651f5db3b236;

    // 0x180eb3137: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v3432;

    // 0x180eb3148: cmp r9, rsi
    *(bytes<0>*)<sym> = 0xea4089324c2a5322;

    // 0x180eb3172: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x7f;
    *(uint8_t*)0x7fff001fed62 = 0xff;
    *(uint8_t*)0x7fff001fed61 = 0xb6;
    *(uint64_t*)0x7fff001fed60 = v2831;

    // 0x180eb3180: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v3503;

    // 0x180eb31c2: mov qword ptr [rsi + rax], rdi
    *(uint8_t*)0x18032082f = 0x0;
    *(uint8_t*)0x18032082e = 0x0;
    *(uint8_t*)0x18032082d = 0x0;
    *(uint8_t*)0x18032082c = 0x0;
    *(uint8_t*)0x18032082b = 0x0;
    *(uint8_t*)0x18032082a = 0x0;
    *(uint8_t*)0x180320829 = 0x0;
    *(uint64_t*)0x180320828 = v3631;

    // 0x180eb3211: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x3c;
    *(uint8_t*)0x7fff001fede6 = 0xcb;
    *(uint8_t*)0x7fff001fede5 = 0xa6;
    *(uint8_t*)0x7fff001fede4 = 0xbe;
    *(uint8_t*)0x7fff001fede3 = 0x63;
    *(uint8_t*)0x7fff001fede2 = 0xe1;
    *(uint8_t*)0x7fff001fede1 = 0x7f;
    *(uint64_t*)0x7fff001fede0 = v3391;

    // 0x180eb323f: mov qword ptr [rbp - 8], r13
    *(uint64_t*)0x7fff001fee28 = v3788;

    // 0x180eb32c2: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v2673;

    // 0x180eb32fb: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x2e;
    *(uint8_t*)0x7fff001fed6e = 0x2;
    *(uint8_t*)0x7fff001fed6d = 0xb4;
    *(uint8_t*)0x7fff001fed6c = 0x17;
    *(uint8_t*)0x7fff001fed6b = 0xd4;
    *(uint8_t*)0x7fff001fed6a = 0x92;
    *(uint8_t*)0x7fff001fed69 = 0xf5;
    *(uint64_t*)0x7fff001fed68 = v3697;

    // 0x180eb333b: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0xc1;
    *(uint8_t*)0x7fff001fedce = 0x2d;
    *(uint8_t*)0x7fff001fedcd = 0xb3;
    *(uint8_t*)0x7fff001fedcc = 0x7f;
    *(uint8_t*)0x7fff001fedcb = 0x93;
    *(uint8_t*)0x7fff001fedca = 0x5e;
    *(uint8_t*)0x7fff001fedc9 = 0x2;
    *(uint64_t*)0x7fff001fedc8 = v4089;

    // 0x180eb338c: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x851128c93016341c;

    // 0x180eb339a: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4203;

    // 0x180eb3453: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4416;

    // 0x180eb34b0: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x2bc80a1f91a3bd06;

    // 0x180eb34e5: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4587;

    // 0x180eb34f3: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4616;

    // 0x180eb3619: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4958;

    // 0x180eb3634: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4991;

    // 0x180eb366b: and ebx, esi
    *(bytes<0>*)<sym> = t297;

    // 0x180eb3670: mov qword ptr [rbp - 8], rbx
    *(uint8_t*)0x7fff001fee2f = t298;
    *(uint8_t*)0x7fff001fee2e = t299;
    *(uint8_t*)0x7fff001fee2d = t300;
    *(uint8_t*)0x7fff001fee2c = t301;
    *(uint8_t*)0x7fff001fee2b = t302;
    *(uint8_t*)0x7fff001fee2a = t303;
    *(uint8_t*)0x7fff001fee29 = t304;
    *(uint64_t*)0x7fff001fee28 = v5053;

    // 0x180eb3776: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5172;

    // 0x180eb37af: cmp r13, rax
    *(bytes<0>*)<sym> = 0x146fbe2712927d09;

    // 0x180eb3826: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t305;
    *(uint8_t*)0x7fff001fed9e = t306;
    *(uint8_t*)0x7fff001fed9d = t307;
    *(uint8_t*)0x7fff001fed9c = t308;
    *(uint8_t*)0x7fff001fed9b = t309;
    *(uint8_t*)0x7fff001fed9a = t310;
    *(uint8_t*)0x7fff001fed99 = t311;
    *(uint64_t*)0x7fff001fed98 = v5588;

    // 0x180eb387b: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5693;

    // 0x180eb38b7: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0xf4;
    *(uint8_t*)0x7fff001fee06 = 0xba;
    *(uint8_t*)0x7fff001fee05 = 0xcf;
    *(uint8_t*)0x7fff001fee04 = 0x7c;
    *(uint8_t*)0x7fff001fee03 = 0xda;
    *(uint8_t*)0x7fff001fee02 = 0x1d;
    *(uint8_t*)0x7fff001fee01 = 0x2b;
    *(uint64_t*)0x7fff001fee00 = v5754;

    // 0x180eb38cf: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5787;

    // 0x180eb38ee: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0xd;
    *(uint8_t*)0x7fff001fee16 = 0x9e;
    *(uint8_t*)0x7fff001fee15 = 0xa6;
    *(uint8_t*)0x7fff001fee14 = 0xda;
    *(uint8_t*)0x7fff001fee13 = 0x42;
    *(uint8_t*)0x7fff001fee12 = 0xf6;
    *(uint8_t*)0x7fff001fee11 = 0x65;
    *(uint64_t*)0x7fff001fee10 = v5824;

    // 0x180eb390a: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t312;
    *(uint8_t*)0x7fff001fee1e = t313;
    *(uint8_t*)0x7fff001fee1d = t314;
    *(uint8_t*)0x7fff001fee1c = t315;
    *(uint8_t*)0x7fff001fee1b = t316;
    *(uint8_t*)0x7fff001fee1a = t317;
    *(uint8_t*)0x7fff001fee19 = t318;
    *(uint64_t*)0x7fff001fee18 = v5859;

    // 0x180eb3922: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5892;

    // 0x180eb393d: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5925;

    // 0x180eb3948: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5940;

    // 0x180eb3997: mov qword ptr [r9], r13
    *(uint8_t*)0x7fff001fee47 = t319;
    *(uint8_t*)0x7fff001fee46 = t320;
    *(uint8_t*)0x7fff001fee45 = t321;
    *(uint8_t*)0x7fff001fee44 = t322;
    *(uint8_t*)0x7fff001fee43 = t323;
    *(uint8_t*)0x7fff001fee42 = t324;
    *(uint8_t*)0x7fff001fee41 = t325;
    *(uint64_t*)0x7fff001fee40 = v5596;

    // 0x180eb399a: mov qword ptr [r9 + 0x38], rbx
    *(uint8_t*)0x7fff001fee7f = t326;
    *(uint8_t*)0x7fff001fee7e = t327;
    *(uint8_t*)0x7fff001fee7d = t328;
    *(uint8_t*)0x7fff001fee7c = t329;
    *(uint8_t*)0x7fff001fee7b = t330;
    *(uint8_t*)0x7fff001fee7a = t331;
    *(uint8_t*)0x7fff001fee79 = t332;
    *(uint64_t*)0x7fff001fee78 = v6072;

    // 0x180eb39bc: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x5c;
    *(uint8_t*)0x7fff001feda6 = 0x4b;
    *(uint8_t*)0x7fff001feda5 = 0xf1;
    *(uint8_t*)0x7fff001feda4 = 0xc7;
    *(uint8_t*)0x7fff001feda3 = 0xd;
    *(uint8_t*)0x7fff001feda2 = 0x99;
    *(uint8_t*)0x7fff001feda1 = 0x16;
    *(uint64_t*)0x7fff001feda0 = v6117;

    // 0x180eb39d0: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x70;
    *(uint8_t*)0x7fff001fee26 = 0xf1;
    *(uint8_t*)0x7fff001fee25 = 0xf8;
    *(uint8_t*)0x7fff001fee24 = 0x13;
    *(uint8_t*)0x7fff001fee23 = 0x14;
    *(uint8_t*)0x7fff001fee22 = 0xae;
    *(uint8_t*)0x7fff001fee21 = 0xcf;
    *(uint64_t*)0x7fff001fee20 = v6137;

    // 0x180eb3a8f: mov qword ptr [r9 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t333;
    *(uint8_t*)0x7fff001feebe = t334;
    *(uint8_t*)0x7fff001feebd = t335;
    *(uint8_t*)0x7fff001feebc = t336;
    *(uint8_t*)0x7fff001feebb = t337;
    *(uint8_t*)0x7fff001feeba = t338;
    *(uint8_t*)0x7fff001feeb9 = t339;
    *(uint64_t*)0x7fff001feeb8 = v6419;

    // 0x180eb3b51: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t340;
    *(uint8_t*)0x7fff001feec6 = t341;
    *(uint8_t*)0x7fff001feec5 = t342;
    *(uint8_t*)0x7fff001feec4 = t343;
    *(uint8_t*)0x7fff001feec3 = t344;
    *(uint8_t*)0x7fff001feec2 = t345;
    *(uint8_t*)0x7fff001feec1 = t346;
    *(uint64_t*)0x7fff001feec0 = v6664;

    // 0x180eb3b7d: mov qword ptr [r12 + 0xa0], r8
    *(uint8_t*)0x7fff001feee7 = t347;
    *(uint8_t*)0x7fff001feee6 = t348;
    *(uint8_t*)0x7fff001feee5 = t349;
    *(uint8_t*)0x7fff001feee4 = t350;
    *(uint8_t*)0x7fff001feee3 = t351;
    *(uint8_t*)0x7fff001feee2 = t352;
    *(uint8_t*)0x7fff001feee1 = t353;
    *(uint64_t*)0x7fff001feee0 = v6717;

    // 0x180eb3c2b: mov qword ptr [r12 + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = t354;
    *(uint8_t*)0x7fff001fef0e = t355;
    *(uint8_t*)0x7fff001fef0d = t356;
    *(uint8_t*)0x7fff001fef0c = t357;
    *(uint8_t*)0x7fff001fef0b = t358;
    *(uint8_t*)0x7fff001fef0a = t359;
    *(uint8_t*)0x7fff001fef09 = t360;
    *(uint64_t*)0x7fff001fef08 = v6958;

    // 0x180eb3c33: mov qword ptr [r12 + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = t361;
    *(uint8_t*)0x7fff001fef36 = t362;
    *(uint8_t*)0x7fff001fef35 = t363;
    *(uint8_t*)0x7fff001fef34 = t364;
    *(uint8_t*)0x7fff001fef33 = t365;
    *(uint8_t*)0x7fff001fef32 = t366;
    *(uint8_t*)0x7fff001fef31 = t367;
    *(uint64_t*)0x7fff001fef30 = v6273;

    // 0x180eb3c6a: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t368;
    *(uint8_t*)0x7fff001fefb6 = t369;
    *(uint8_t*)0x7fff001fefb5 = t370;
    *(uint8_t*)0x7fff001fefb4 = t371;
    *(uint8_t*)0x7fff001fefb3 = t372;
    *(uint8_t*)0x7fff001fefb2 = t373;
    *(uint8_t*)0x7fff001fefb1 = t374;
    *(uint64_t*)0x7fff001fefb0 = v7031;

    // 0x180eb3c98: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xa1;
    *(uint8_t*)0x7fff001fefde = 0x4f;
    *(uint8_t*)0x7fff001fefdd = 0xdc;
    *(uint8_t*)0x7fff001fefdc = 0x69;
    *(uint8_t*)0x7fff001fefdb = 0x34;
    *(uint8_t*)0x7fff001fefda = 0x4d;
    *(uint8_t*)0x7fff001fefd9 = 0x54;
    *(uint64_t*)0x7fff001fefd8 = v7080;

    // 0x18040766e: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x76;
    *(uint64_t*)0x7fff001fee38 = 0x180407673;

    // 0x18040767b: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x76;
    *(uint64_t*)0x7fff001feff8 = 0x180407680;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t375;
    *(uint8_t*)0x7fff001feff6 = t376;
    *(uint8_t*)0x7fff001feff5 = t377;
    *(uint8_t*)0x7fff001feff4 = t378;
    *(uint8_t*)0x7fff001feff3 = t379;
    *(uint8_t*)0x7fff001feff2 = t380;
    *(uint8_t*)0x7fff001feff1 = t381;
    *(uint64_t*)0x7fff001feff0 = v7241;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t382;
    *(uint8_t*)0x7fff001fefee = t383;
    *(uint8_t*)0x7fff001fefed = t384;
    *(uint8_t*)0x7fff001fefec = t385;
    *(uint8_t*)0x7fff001fefeb = t386;
    *(uint8_t*)0x7fff001fefea = t387;
    *(uint8_t*)0x7fff001fefe9 = t388;
    *(uint64_t*)0x7fff001fefe8 = v7199;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t389;
    *(uint8_t*)0x7fff001fefe6 = t390;
    *(uint8_t*)0x7fff001fefe5 = t391;
    *(uint8_t*)0x7fff001fefe4 = t392;
    *(uint8_t*)0x7fff001fefe3 = t393;
    *(uint8_t*)0x7fff001fefe2 = t394;
    *(uint8_t*)0x7fff001fefe1 = t395;
    *(uint64_t*)0x7fff001fefe0 = v7233;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v7227;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t396;
```
