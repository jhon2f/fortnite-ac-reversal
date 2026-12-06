# Devirtualized pseudocode — chain bdll_1803c82eb

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c82eb` |
| seed | `0x86410bca40d39601` |
| insns_emulated | `3764` |
| expected_insns | `1045` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc132cf3fcc1c756e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1047 |
| raw mem_writes | 6382 |
| stmts after lifting | 2301 |
| constant-only writes before fold | 1392 |
| constant-only writes after fold  | 1392 |
| byte-stores coalesced | 116 |
| stmts killed by DCE | 744 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.55 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x335a4293e1549e1b
   rdx = 0x20
   r12 = 0x335a4293e1549e1b
   r13 = 0xc132cf3fcc1c6112
   rsp = 0x7fff001fef58
   rip = 0xc132cf3fcc1c7570
```

## CSE common sub-expressions

```
    t1 = (v3325 + v3306)
    t2 = (v3346 + v3306)
    t3 = (v3642 - v3619)
    t4 = (v3950 + v4439)
    t5 = (v4705 ^ v4701)
    t6 = (v4707 * v4701)
    t7 = (v4718 >> 0x3c)
    t8 = (v4727 >> 0x20)
    t9 = (v4729 >> (zext<64>(extract<7:0>(v4720)) & 0x3f))
   t10 = (v4745 ^ v4743)
   t11 = (v4747 * v4743)
   t12 = (v4758 >> 0x3c)
   t13 = (v4767 >> 0x20)
   t14 = (v4769 >> (zext<64>(extract<7:0>(v4760)) & 0x3f))
   t15 = (v4736 ^ v4714)
   t16 = (v4783 * v4701)
   t17 = (v4776 ^ v4754)
   t18 = (v4794 * v4743)
   t19 = (v4790 ^ v4801)
   t20 = (v4812 ^ v4805)
   t21 = (v4823 ^ v4821)
   t22 = (v4825 * v4821)
   t23 = (v4836 >> 0x3c)
   t24 = (v4845 >> 0x20)
   t25 = (v4847 >> (zext<64>(extract<7:0>(v4838)) & 0x3f))
   t26 = (v4854 ^ v4832)
   t27 = (v4861 * v4821)
   t28 = (v4868 ^ v4801)
   t29 = (v4879 ^ v4872)
   t30 = (v4881 | v4814)
   t31 = concat(extract<63:8>(v4814), ((v4933 == 1) ? 0x1 : 0x0))
   t32 = (v4939 ^ v4937)
   t33 = (v4941 * v4937)
   t34 = (v4952 >> 0x3c)
   t35 = (v4961 >> 0x20)
   t36 = (v4963 >> (zext<64>(extract<7:0>(v4954)) & 0x3f))
   t37 = (v4970 ^ v4948)
   t38 = (v4977 * v4937)
   t39 = (v4984 ^ v4801)
   t40 = concat(0x0, ((v5017 == 1) ? 0x1 : 0x0))
   t41 = (v5027 ^ v5025)
   t42 = (v5029 * v5025)
   t43 = (v5040 >> 0x3c)
   t44 = (v5049 >> 0x20)
   t45 = (v5051 >> (zext<64>(extract<7:0>(v5042)) & 0x3f))
   t46 = (v5058 ^ v5036)
   t47 = (v5085 * v5025)
   t48 = (v5092 ^ v4801)
   t49 = (v5114 - v4693)
   t50 = (v5187 + v5124)
   t51 = (v6260 - v6262)
   t52 = (v6322 - v6326)
   t53 = (v6342 + v6334)
   t54 = (v6383 - v6326)
   t55 = (v6385 + v6376)
   t56 = (v6401 + v6409)
   t57 = (v6444 * v6258)
   t58 = (v6446 - v6326)
   t59 = (v6649 & v6651)
   t60 = (v6660 + 0x1)
   t61 = (v6662 & v6651)
   t62 = (v6685 >> 0x28)
   t63 = zext<?>(v6694)
   t64 = zext<?>(v6727)
   t65 = (v6728 << 0x28)
   t66 = (v6736 | v6669)
   t67 = (v6752 * v6750)
   t68 = (v6901 + v6947)
   t69 = (v6947 & 0xffffffffffffff00)
   t70 = (v6958 | v6951)
   t71 = (v6967 * v6960)
   t72 = (v6969 + v6901)
   t73 = (v7247 + v7245)
   t74 = (v7420 + v7245)
   t75 = (v7484 + v7508)
   t76 = (v7516 * v7508)
   t77 = (v7518 + v7484)
   t78 = (v7522 - v7512)
   t79 = (v7512 + v7475)
   t80 = (v7546 + v7538)
   t81 = (v7640 + v7632)
   t82 = (v8281 * v8279)
   t83 = (v8287 >> 0x20)
   t84 = (v8296 >> 0x3c)
   t85 = (v8289 >> (zext<64>(extract<7:0>(v8298)) & 0x3f))
   t86 = (v8305 ^ v8283)
   t87 = (v8312 * v8279)
   t88 = (v8319 ^ v8273)
   t89 = (v8380 * v8323)
   t90 = (v8386 ^ v8273)
   t91 = (v8388 ^ v8382)
   t92 = zext<?>(v8402)
   t93 = (v8407 * v8323)
   t94 = (v8413 - v8409)
   t95 = extract<63:56>(v2059)
   t96 = extract<55:48>(v2059)
   t97 = extract<47:40>(v2059)
   t98 = extract<39:32>(v2059)
   t99 = extract<31:24>(v2059)
  t100 = extract<23:16>(v2059)
  t101 = extract<15:8>(v2059)
  t102 = extract<63:56>(v2050)
  t103 = extract<55:48>(v2050)
  t104 = extract<47:40>(v2050)
  t105 = extract<39:32>(v2050)
  t106 = extract<31:24>(v2050)
  t107 = extract<23:16>(v2050)
  t108 = extract<15:8>(v2050)
  t109 = extract<63:56>(v2056)
  t110 = extract<55:48>(v2056)
  t111 = extract<47:40>(v2056)
  t112 = extract<39:32>(v2056)
  t113 = extract<31:24>(v2056)
  t114 = extract<23:16>(v2056)
  t115 = extract<15:8>(v2056)
  t116 = extract<63:56>(v2048)
  t117 = extract<55:48>(v2048)
  t118 = extract<47:40>(v2048)
  t119 = extract<39:32>(v2048)
  t120 = extract<31:24>(v2048)
  t121 = extract<23:16>(v2048)
  t122 = extract<15:8>(v2048)
  t123 = extract<63:56>(v2049)
  t124 = extract<55:48>(v2049)
  t125 = extract<47:40>(v2049)
  t126 = extract<39:32>(v2049)
  t127 = extract<31:24>(v2049)
  t128 = extract<23:16>(v2049)
  t129 = extract<15:8>(v2049)
  t130 = extract<63:56>(v2055)
  t131 = extract<55:48>(v2055)
  t132 = extract<47:40>(v2055)
  t133 = extract<39:32>(v2055)
  t134 = extract<31:24>(v2055)
  t135 = extract<23:16>(v2055)
  t136 = extract<15:8>(v2055)
  t137 = extract<63:56>(v2054)
  t138 = extract<55:48>(v2054)
  t139 = extract<47:40>(v2054)
  t140 = extract<39:32>(v2054)
  t141 = extract<31:24>(v2054)
  t142 = extract<23:16>(v2054)
  t143 = extract<15:8>(v2054)
  t144 = extract<63:56>(v2051)
  t145 = extract<55:48>(v2051)
  t146 = extract<47:40>(v2051)
  t147 = extract<39:32>(v2051)
  t148 = extract<31:24>(v2051)
  t149 = extract<23:16>(v2051)
  t150 = extract<15:8>(v2051)
  t151 = extract<63:56>(v2247)
  t152 = extract<55:48>(v2247)
  t153 = extract<47:40>(v2247)
  t154 = extract<39:32>(v2247)
  t155 = extract<31:24>(v2247)
  t156 = extract<23:16>(v2247)
  t157 = extract<15:8>(v2247)
  t158 = extract<63:56>(v2058)
  t159 = extract<55:48>(v2058)
  t160 = extract<47:40>(v2058)
  t161 = extract<39:32>(v2058)
  t162 = extract<31:24>(v2058)
  t163 = extract<23:16>(v2058)
  t164 = extract<15:8>(v2058)
  t165 = extract<63:56>(v2053)
  t166 = extract<55:48>(v2053)
  t167 = extract<47:40>(v2053)
  t168 = extract<39:32>(v2053)
  t169 = extract<31:24>(v2053)
  t170 = extract<23:16>(v2053)
  t171 = extract<15:8>(v2053)
  t172 = extract<63:56>(v2057)
  t173 = extract<55:48>(v2057)
  t174 = extract<47:40>(v2057)
  t175 = extract<39:32>(v2057)
  t176 = extract<31:24>(v2057)
  t177 = extract<23:16>(v2057)
  t178 = extract<15:8>(v2057)
  t179 = extract<63:56>(v3327)
  t180 = extract<55:48>(v3327)
  t181 = extract<47:40>(v3327)
  t182 = extract<39:32>(v3327)
  t183 = extract<31:24>(v3327)
  t184 = extract<23:16>(v3327)
  t185 = extract<15:8>(v3327)
  t186 = extract<63:56>(v3348)
  t187 = extract<55:48>(v3348)
  t188 = extract<47:40>(v3348)
  t189 = extract<39:32>(v3348)
  t190 = extract<31:24>(v3348)
  t191 = extract<23:16>(v3348)
  t192 = extract<15:8>(v3348)
  t193 = extract<63:56>(v3554)
  t194 = extract<55:48>(v3554)
  t195 = extract<47:40>(v3554)
  t196 = extract<39:32>(v3554)
  t197 = extract<31:24>(v3554)
  t198 = extract<23:16>(v3554)
  t199 = extract<15:8>(v3554)
  t200 = extract<63:56>(v3567)
  t201 = extract<55:48>(v3567)
  t202 = extract<47:40>(v3567)
  t203 = extract<39:32>(v3567)
  t204 = extract<31:24>(v3567)
  t205 = extract<23:16>(v3567)
  t206 = extract<15:8>(v3567)
  t207 = extract<63:56>(v3580)
  t208 = extract<55:48>(v3580)
  t209 = extract<47:40>(v3580)
  t210 = extract<39:32>(v3580)
  t211 = extract<31:24>(v3580)
  t212 = extract<23:16>(v3580)
  t213 = extract<15:8>(v3580)
  t214 = extract<63:56>(v3593)
  t215 = extract<55:48>(v3593)
  t216 = extract<47:40>(v3593)
  t217 = extract<39:32>(v3593)
  t218 = extract<31:24>(v3593)
  t219 = extract<23:16>(v3593)
  t220 = extract<15:8>(v3593)
  t221 = extract<63:56>(v3606)
  t222 = extract<55:48>(v3606)
  t223 = extract<47:40>(v3606)
  t224 = extract<39:32>(v3606)
  t225 = extract<31:24>(v3606)
  t226 = extract<23:16>(v3606)
  t227 = extract<15:8>(v3606)
  t228 = extract<63:56>(v3619)
  t229 = extract<55:48>(v3619)
  t230 = extract<47:40>(v3619)
  t231 = extract<39:32>(v3619)
  t232 = extract<31:24>(v3619)
  t233 = extract<23:16>(v3619)
  t234 = extract<15:8>(v3619)
  t235 = extract<63:56>(v3661)
  t236 = extract<55:48>(v3661)
  t237 = extract<47:40>(v3661)
  t238 = extract<39:32>(v3661)
  t239 = extract<31:24>(v3661)
  t240 = extract<23:16>(v3661)
  t241 = extract<15:8>(v3661)
  t242 = extract<63:56>(v4439)
  t243 = extract<55:48>(v4439)
  t244 = extract<47:40>(v4439)
  t245 = extract<39:32>(v4439)
  t246 = extract<31:24>(v4439)
  t247 = extract<23:16>(v4439)
  t248 = extract<15:8>(v4439)
  t249 = (v4995 - v5002)
  t250 = extract<63:56>(v5096)
  t251 = extract<55:48>(v5096)
  t252 = extract<47:40>(v5096)
  t253 = extract<39:32>(v5096)
  t254 = extract<31:24>(v5096)
  t255 = extract<23:16>(v5096)
  t256 = extract<15:8>(v5096)
  t257 = extract<63:56>(v6521)
  t258 = extract<55:48>(v6521)
  t259 = extract<47:40>(v6521)
  t260 = extract<39:32>(v6521)
  t261 = extract<31:24>(v6521)
  t262 = extract<23:16>(v6521)
  t263 = extract<15:8>(v6521)
  t264 = extract<31:0>(v6687)
  t265 = (v6669 - v6653)
  t266 = (v6694 + zext<?>(v6721))
  t267 = extract<63:56>(v7560)
  t268 = extract<55:48>(v7560)
  t269 = extract<47:40>(v7560)
  t270 = extract<39:32>(v7560)
  t271 = extract<31:24>(v7560)
  t272 = extract<23:16>(v7560)
  t273 = extract<15:8>(v7560)
  t274 = extract<63:56>(v8111)
  t275 = extract<55:48>(v8111)
  t276 = extract<47:40>(v8111)
  t277 = extract<39:32>(v8111)
  t278 = extract<31:24>(v8111)
  t279 = extract<23:16>(v8111)
  t280 = extract<15:8>(v8111)
  t281 = extract<63:56>(v8115)
  t282 = extract<55:48>(v8115)
  t283 = extract<47:40>(v8115)
  t284 = extract<39:32>(v8115)
  t285 = extract<31:24>(v8115)
  t286 = extract<23:16>(v8115)
  t287 = extract<15:8>(v8115)
  t288 = extract<63:56>(v8135)
  t289 = extract<55:48>(v8135)
  t290 = extract<47:40>(v8135)
  t291 = extract<39:32>(v8135)
  t292 = extract<31:24>(v8135)
  t293 = extract<23:16>(v8135)
  t294 = extract<15:8>(v8135)
  t295 = extract<63:56>(v8089)
  t296 = extract<55:48>(v8089)
  t297 = extract<47:40>(v8089)
  t298 = extract<39:32>(v8089)
  t299 = extract<31:24>(v8089)
  t300 = extract<23:16>(v8089)
  t301 = extract<15:8>(v8089)
  t302 = extract<63:56>(v8145)
  t303 = extract<55:48>(v8145)
  t304 = extract<47:40>(v8145)
  t305 = extract<39:32>(v8145)
  t306 = extract<31:24>(v8145)
  t307 = extract<23:16>(v8145)
  t308 = extract<15:8>(v8145)
  t309 = extract<63:56>(v8123)
  t310 = extract<55:48>(v8123)
  t311 = extract<47:40>(v8123)
  t312 = extract<39:32>(v8123)
  t313 = extract<31:24>(v8123)
  t314 = extract<23:16>(v8123)
  t315 = extract<15:8>(v8123)
  t316 = extract<63:56>(v8273)
  t317 = extract<55:48>(v8273)
  t318 = extract<47:40>(v8273)
  t319 = extract<39:32>(v8273)
  t320 = extract<31:24>(v8273)
  t321 = extract<23:16>(v8273)
  t322 = extract<15:8>(v8273)
  t323 = (extract<31:0>(v8323) * 0x19c81bb3)
  t324 = extract<7:0>(v8409)
  t325 = (0x2 * extract<7:0>(v8409))
  t326 = (0x3 * extract<7:0>(v8409))
  t327 = (0x4 * extract<7:0>(v8409))
  t328 = (0x5 * extract<7:0>(v8409))
  t329 = (0x6 * extract<7:0>(v8409))
  t330 = (0x7 * extract<7:0>(v8409))
  t331 = (0x8 * extract<7:0>(v8409))
  t332 = (0x9 * extract<7:0>(v8409))
  t333 = (0xa * extract<7:0>(v8409))
  t334 = (0xb * extract<7:0>(v8409))
  t335 = (0xc * extract<7:0>(v8409))
  t336 = (0xd * extract<7:0>(v8409))
  t337 = (0xe * extract<7:0>(v8409))
  t338 = (0xf * extract<7:0>(v8409))
  t339 = (0x10 * extract<7:0>(v8409))
  t340 = (0x11 * extract<7:0>(v8409))
  t341 = (0x12 * extract<7:0>(v8409))
  t342 = (0x13 * extract<7:0>(v8409))
  t343 = (0x14 * extract<7:0>(v8409))
  t344 = (0x15 * extract<7:0>(v8409))
  t345 = (0x16 * extract<7:0>(v8409))
  t346 = (0x17 * extract<7:0>(v8409))
  t347 = (0x18 * extract<7:0>(v8409))
  t348 = (0x19 * extract<7:0>(v8409))
  t349 = (0x1a * extract<7:0>(v8409))
  t350 = (0x1b * extract<7:0>(v8409))
  t351 = (0x1c * extract<7:0>(v8409))
  t352 = (0x1d * extract<7:0>(v8409))
  t353 = (0x1e * extract<7:0>(v8409))
  t354 = (0x1f * extract<7:0>(v8409))
  t355 = (0x20 * extract<7:0>(v8409))
  t356 = (0x21 * extract<7:0>(v8409))
  t357 = (0x22 * extract<7:0>(v8409))
  t358 = (0x23 * extract<7:0>(v8409))
  t359 = (0x24 * extract<7:0>(v8409))
  t360 = (0x25 * extract<7:0>(v8409))
  t361 = (0x26 * extract<7:0>(v8409))
  t362 = (0x27 * extract<7:0>(v8409))
  t363 = (0x28 * extract<7:0>(v8409))
  t364 = (0x29 * extract<7:0>(v8409))
  t365 = (0x2a * extract<7:0>(v8409))
  t366 = (0x2b * extract<7:0>(v8409))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180c1ee5c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180fb8b30: mov rbp, rsp
    rbp = v2770;

    // 0x180fb8b3a: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2398;

    // 0x180fb8b42: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x180fb8b6f: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2411;

    // 0x180fb8b8f: mov rdx, r14
    rdx = v2792;

    // 0x180fb8ba6: mov r9, rax
    r9 = v2871;

    // 0x180fb8ba9: xor r9, r8
    r9 = v2873;

    // 0x180fb8bb0: mov rcx, r9
    rcx = v2884;

    // 0x180fb8bb7: mov rsi, r9
    rsi = v2884;

    // 0x180fb8bdf: mov r9, rax
    r9 = v2871;

    // 0x180fb8be2: xor r9, r8
    r9 = v2934;

    // 0x180fb8be9: mov rcx, r9
    rcx = v2945;

    // 0x180fb8bf0: mov rdx, r9
    rdx = v2945;

    // 0x180fb8c0e: mov r9, rax
    r9 = v2871;

    // 0x180fb8c11: xor r9, r8
    r9 = v2992;

    // 0x180fb8c18: mov rcx, r9
    rcx = v3003;

    // 0x180fb8c1f: mov r10, r9
    r10 = v3003;

    // 0x180fb8c36: mov rbx, rcx
    rbx = v3034;

    // 0x180fb8c66: or rcx, rbx
    rcx = v3041;

    // 0x180fb8c76: mov r9, rax
    r9 = v2871;

    // 0x180fb8c79: xor r9, r8
    r9 = v3121;

    // 0x180fb8c80: mov rcx, r9
    rcx = v3132;

    // 0x180fb8c87: mov r10, r9
    r10 = v3132;

    // 0x180fb8cc4: mov r8, r14
    r8 = v2792;

    // 0x180fb8ce7: mov r10, r14
    r10 = v2792;

    // 0x180fb8d12: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v2051;

    // 0x180fb8d1a: add rdx, r10
    rdx = t1;

    // 0x180fb8d24: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2058;

    // 0x180fb8d2c: add rdx, r10
    rdx = t2;

    // 0x180fb8d47: imul rdx, rbx
    rdx = v3367;

    // 0x180fb8d57: imul r9, rbx
    r9 = v3257;

    // 0x180fb8d95: mov r8, r13
    r8 = v2851;

    // 0x180fb8da8: add rcx, r8
    rcx = v3487;

    // 0x180fb8dab: sub r10, r8
    r10 = v3503;

    // 0x180fb8dbb: mov r9, qword ptr [r12]
    r9 = v2710;

    // 0x180fb8dc6: mov rdx, qword ptr [r12 + 8]
    rdx = v2059;

    // 0x180fb8dd2: mov rdx, qword ptr [r12 + 0x38]
    rdx = v2050;

    // 0x180fb8dde: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x180fb8dea: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x180fb8df9: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2247;

    // 0x180fb8e08: mov r9, qword ptr [r12 + 0x138]
    r9 = v2053;

    // 0x180fb8e14: mov r10, r13
    r10 = v2851;

    // 0x180fb8e23: mov rcx, r10
    rcx = v3632;

    // 0x180fb8e26: sub rcx, r9
    rcx = t3;

    // 0x180fb8e2f: imul rdi, rcx
    rdi = v3644;

    // 0x180fb8e41: mov rdi, r14
    rdi = v3640;

    // 0x180fb8e44: xor rdi, r9
    rdi = v3676;

    // 0x180fb8e4b: mov rcx, rdi
    rcx = v3687;

    // 0x180fb8e52: mov r8, rdi
    r8 = v3687;

    // 0x180fb8e69: mov r11, r14
    r11 = v3640;

    // 0x180fb8e6c: xor r11, r10
    r11 = v3723;

    // 0x180fb8e73: mov rcx, r11
    rcx = v3734;

    // 0x180fb8e7a: mov rdi, r11
    rdi = v3734;

    // 0x180fb8e9c: mov r10, r14
    r10 = v3640;

    // 0x180fb8e9f: xor r10, r9
    r10 = v3785;

    // 0x180fb8ea6: mov rcx, r10
    rcx = v3796;

    // 0x180fb8ead: mov r11, r10
    r11 = v3796;

    // 0x180fb8ee8: mov r10, r14
    r10 = v3640;

    // 0x180fb8eeb: xor r10, r9
    r10 = v3868;

    // 0x180fb8ef2: mov rcx, r10
    rcx = v3879;

    // 0x180fb8ef9: mov r11, r10
    r11 = v3879;

    // 0x180fb8f1e: mov rbx, r13
    rbx = v3634;

    // 0x180fb8f2b: mov r11, rdx
    r11 = v3606;

    // 0x180fb8f2e: sub r11, r13
    r11 = v3958;

    // 0x180fb8f37: mov r8, r14
    r8 = v3640;

    // 0x180fb8f3e: mov rdi, r14
    rdi = v3640;

    // 0x180fb8f5e: sub r9, r14
    r9 = v4016;

    // 0x180fb8f7e: mov r9, r14
    r9 = v3640;

    // 0x180fb8f81: mov rdx, r14
    rdx = v3640;

    // 0x180fb8f98: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2794;

    // 0x180fb8fb4: xor rax, r10
    rax = v4150;

    // 0x180fb8fbb: mov rcx, rax
    rcx = v4159;

    // 0x180fb8fc2: mov r14, rax
    r14 = v4159;

    // 0x180fb8fe3: mov r10, rdx
    r10 = v4089;

    // 0x180fb8fe6: xor r10, rsi
    r10 = v4213;

    // 0x180fb8fed: mov rcx, r10
    rcx = v4224;

    // 0x180fb8ff4: mov r9, r10
    r9 = v4224;

    // 0x180fb901c: mov r14, rdx
    r14 = v4089;

    // 0x180fb901f: xor r14, r10
    r14 = v4274;

    // 0x180fb9026: mov rcx, r14
    rcx = v4285;

    // 0x180fb902d: mov rsi, r14
    rsi = v4285;

    // 0x180fb904b: mov r14, rdx
    r14 = v4089;

    // 0x180fb904e: xor r14, r10
    r14 = v4332;

    // 0x180fb9055: mov rcx, r14
    rcx = v4343;

    // 0x180fb9060: mov r12, r14
    r12 = v4343;

    // 0x180fb909c: imul r11, rdi
    r11 = v3960;

    // 0x180fb90a7: add rbx, r11
    rbx = t4;

    // 0x180fb90b2: imul rax, qword ptr [rbp - 0x90]
    rax = v4255;

    // 0x180fb90d1: mov r9, rdx
    r9 = v4089;

    // 0x180fb90d4: xor r9, r8
    r9 = v4497;

    // 0x180fb90db: mov rcx, r9
    rcx = v4519;

    // 0x180fb90e2: mov r10, r9
    r10 = v4519;

    // 0x180fb90e9: shr r10, cl
    r10 = v4534;

    // 0x180fb910d: mov r9, rcx
    r9 = v4580;

    // 0x180fb911e: mov r8, rdx
    r8 = v4089;

    // 0x180fb9121: xor r8, rdi
    r8 = v4600;

    // 0x180fb9128: mov rcx, r8
    rcx = v4611;

    // 0x180fb912f: mov rdx, r8
    rdx = v4611;

    // 0x180fb914a: mov rcx, rdx
    rcx = v4651;

    // 0x180fb9161: add r13, rax
    r13 = v4477;

    // 0x180fb916e: mov rbx, qword ptr [rbp - 0x68]
    rbx = v3619;

    // 0x180fb9172: mov r8, rbx
    r8 = v4703;

    // 0x180fb9175: xor r8, rdi
    r8 = t5;

    // 0x180fb9178: imul r8, rdi
    r8 = t6;

    // 0x180fb917c: mov rcx, r8
    rcx = v4714;

    // 0x180fb917f: shr rcx, 0x3c
    rcx = t7;

    // 0x180fb9183: mov rax, r8
    rax = v4714;

    // 0x180fb9186: shr rax, 0x20
    rax = t8;

    // 0x180fb918a: shr rax, cl
    rax = t9;

    // 0x180fb9197: mov r10, rbx
    r10 = v4703;

    // 0x180fb919a: xor r10, r9
    r10 = t10;

    // 0x180fb919d: imul r10, r9
    r10 = t11;

    // 0x180fb91a1: mov rcx, r10
    rcx = v4754;

    // 0x180fb91a4: shr rcx, 0x3c
    rcx = t12;

    // 0x180fb91a8: mov rsi, r10
    rsi = v4754;

    // 0x180fb91ab: shr rsi, 0x20
    rsi = t13;

    // 0x180fb91af: shr rsi, cl
    rsi = t14;

    // 0x180fb91b2: xor rax, r8
    rax = t15;

    // 0x180fb91b5: imul rax, rdi
    rax = t16;

    // 0x180fb91b9: xor rsi, r10
    rsi = t17;

    // 0x180fb91bc: imul rsi, r9
    rsi = t18;

    // 0x180fb91c0: xor rax, rsi
    rax = t19;

    // 0x180fb91cd: xor rdi, rax
    rdi = t20;

    // 0x180fb91da: mov r8, rbx
    r8 = v4703;

    // 0x180fb91dd: xor r8, rax
    r8 = t21;

    // 0x180fb91e0: imul r8, rax
    r8 = t22;

    // 0x180fb91e4: mov rcx, r8
    rcx = v4832;

    // 0x180fb91e7: shr rcx, 0x3c
    rcx = t23;

    // 0x180fb91eb: mov r9, r8
    r9 = v4832;

    // 0x180fb91ee: shr r9, 0x20
    r9 = t24;

    // 0x180fb91f2: shr r9, cl
    r9 = t25;

    // 0x180fb91f5: xor r9, r8
    r9 = t26;

    // 0x180fb91f8: imul r9, rax
    r9 = t27;

    // 0x180fb91fc: xor r9, rsi
    r9 = t28;

    // 0x180fb9209: xor rcx, r9
    rcx = t29;

    // 0x180fb920c: mov r14, qword ptr [rbp - 0x18]
    r14 = v2794;

    // 0x180fb9213: mov rax, qword ptr [rbp - 0x10]
    rax = v3447;

    // 0x180fb922e: mov r12, r8
    r12 = v4922;

    // 0x180fb9231: or rcx, rdi
    rcx = t30;

    // 0x180fb9234: sete dil
    rdi = t31;

    // 0x180fb9242: mov r9, rbx
    r9 = v4703;

    // 0x180fb9245: xor r9, r8
    r9 = t32;

    // 0x180fb9248: imul r9, r8
    r9 = t33;

    // 0x180fb924c: mov rcx, r9
    rcx = v4948;

    // 0x180fb924f: shr rcx, 0x3c
    rcx = t34;

    // 0x180fb9253: mov r10, r9
    r10 = v4948;

    // 0x180fb9256: shr r10, 0x20
    r10 = t35;

    // 0x180fb925a: shr r10, cl
    r10 = t36;

    // 0x180fb925d: xor r10, r9
    r10 = t37;

    // 0x180fb9260: imul r10, r8
    r10 = t38;

    // 0x180fb9267: xor r10, rsi
    r10 = t39;

    // 0x180fb9279: sete dl
    rdx = t40;

    // 0x180fb927c: mov r10, rdx
    r10 = v5019;

    // 0x180fb928c: mov r8, rbx
    r8 = v4703;

    // 0x180fb928f: xor r8, rdi
    r8 = t41;

    // 0x180fb9292: imul r8, rdi
    r8 = t42;

    // 0x180fb9296: mov rcx, r8
    rcx = v5036;

    // 0x180fb9299: shr rcx, 0x3c
    rcx = t43;

    // 0x180fb929d: mov r9, r8
    r9 = v5036;

    // 0x180fb92a0: shr r9, 0x20
    r9 = t44;

    // 0x180fb92a4: shr r9, cl
    r9 = t45;

    // 0x180fb92aa: mov rax, r10
    rax = v5065;

    // 0x180fb92b1: xor r9, r8
    r9 = t46;

    // 0x180fb92b4: imul r9, rdi
    r9 = t47;

    // 0x180fb92b8: xor r9, rsi
    r9 = t48;

    // 0x180fb92c2: mov rsi, r9
    rsi = v5096;

    // 0x180fb92c5: sub rsi, r13
    rsi = t49;

    // 0x180fb92c8: sub rsi, r12
    rsi = v5116;

    // 0x180fb92cb: mov r11, r12
    r11 = v4926;

    // 0x180fb92dc: mov r9, qword ptr [rbp - 0x70]
    r9 = v2829;

    // 0x180fb92e0: mov r8, r9
    r8 = v5147;

    // 0x180fb92e3: xor r8, rdi
    r8 = v5145;

    // 0x180fb92ea: mov rcx, r8
    rcx = v5158;

    // 0x180fb92f1: mov r12, r8
    r12 = v5158;

    // 0x180fb9305: add rdx, rsi
    rdx = t50;

    // 0x180fb9319: mov rdi, r9
    rdi = v5147;

    // 0x180fb931c: mov r10, r9
    r10 = v5147;

    // 0x180fb931f: xor rdi, rsi
    rdi = v5208;

    // 0x180fb9326: mov rcx, rdi
    rcx = v5221;

    // 0x180fb932d: mov r9, rdi
    r9 = v5221;

    // 0x180fb9358: mov rdi, r10
    rdi = v5212;

    // 0x180fb935b: xor rdi, rsi
    rdi = v5277;

    // 0x180fb9362: mov rcx, rdi
    rcx = v5288;

    // 0x180fb9369: mov r9, rdi
    r9 = v5288;

    // 0x180fb9391: mov rax, r15
    rax = v2827;

    // 0x180fb93a6: lea rdi, [rsi + r13]
    rdi = v4693;

    // 0x180fb93d4: mov r14, r10
    r14 = v5212;

    // 0x180fb93d7: mov r15, r10
    r15 = v5212;

    // 0x180fb93da: xor r14, r8
    r14 = v5421;

    // 0x180fb93e1: mov rcx, r14
    rcx = v5434;

    // 0x180fb93e8: mov r10, r14
    r10 = v5434;

    // 0x180fb93ef: shr r10, cl
    r10 = v5449;

    // 0x180fb940c: mov rax, qword ptr [rbp - 0x30]
    rax = v3661;

    // 0x180fb9421: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4462;

    // 0x180fb943b: mov r10, r8
    r10 = v5525;

    // 0x180fb944c: mov rbx, r15
    rbx = v5425;

    // 0x180fb944f: xor rbx, r9
    rbx = v5545;

    // 0x180fb9456: mov rcx, rbx
    rcx = v5556;

    // 0x180fb945d: mov rax, rbx
    rax = v5556;

    // 0x180fb9478: mov r9, rax
    r9 = v5596;

    // 0x180fb947e: sub r9, qword ptr [rbp - 0x38]
    r9 = v5616;

    // 0x180fb9482: sub r9, rdx
    r9 = v5624;

    // 0x180fb9485: sub r9, rsi
    r9 = v5632;

    // 0x180fb9492: mov r12, r11
    r12 = v5517;

    // 0x180fb9495: xor r12, rbx
    r12 = v5648;

    // 0x180fb949c: mov rcx, r12
    rcx = v5659;

    // 0x180fb94a3: mov rax, r12
    rax = v5659;

    // 0x180fb94cb: mov r12, r11
    r12 = v5517;

    // 0x180fb94ce: xor r12, rbx
    r12 = v5709;

    // 0x180fb94d5: mov rcx, r12
    rcx = v5720;

    // 0x180fb94dc: mov r9, r12
    r9 = v5720;

    // 0x180fb94fa: mov r8, r11
    r8 = v5517;

    // 0x180fb94fd: xor r8, rbx
    r8 = v5767;

    // 0x180fb9504: mov rcx, r8
    rcx = v5778;

    // 0x180fb950b: mov r12, r8
    r12 = v5778;

    // 0x180fb9546: mov rbx, r11
    rbx = v5517;

    // 0x180fb9549: xor rbx, r8
    rbx = v5850;

    // 0x180fb9550: mov rcx, rbx
    rcx = v5861;

    // 0x180fb9557: mov r12, rbx
    r12 = v5861;

    // 0x180fb9607: mov r8, rax
    r8 = v6156;

    // 0x180fb960a: add rdi, rsi
    rdi = v5383;

    // 0x180fb960d: add rdi, rdx
    rdi = v6165;

    // 0x180fb9624: add r13, qword ptr [rbp - 0xb0]
    r13 = v6191;

    // 0x180fb962b: add r13, rsi
    r13 = v6199;

    // 0x180fb962e: add r13, rdx
    r13 = v6207;

    // 0x180fb9642: mov r12, r8
    r12 = v6163;

    // 0x180fb9645: add rcx, rax
    rcx = v6225;

    // 0x180fb964c: mov r11, qword ptr [rbp - 0xe0]
    r11 = v3567;

    // 0x180fb9653: mov rsi, r11
    rsi = v6258;

    // 0x180fb9656: mov r9, qword ptr [rbp - 0xe8]
    r9 = v3554;

    // 0x180fb965d: sub rsi, r9
    rsi = t51;

    // 0x180fb9660: mov rax, qword ptr [rbp - 0x108]
    rax = v3188;

    // 0x180fb9667: or rax, qword ptr [rbp - 0x40]
    rax = v3034;

    // 0x180fb9679: or r13, qword ptr [rbp - 0x98]
    r13 = v3092;

    // 0x180fb9680: mov rbx, r13
    rbx = v6296;

    // 0x180fb9683: or rbx, qword ptr [rbp - 0x80]
    rbx = v4580;

    // 0x180fb9687: mov rdx, rbx
    rdx = v6305;

    // 0x180fb9698: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2792;

    // 0x180fb96a3: add r9, rdx
    r9 = v6262;

    // 0x180fb96a6: sub rax, r9
    rax = t52;

    // 0x180fb96b3: add rdi, rax
    rdi = t53;

    // 0x180fb96b6: mov r15, qword ptr [rbp - 0x58]
    r15 = v4894;

    // 0x180fb96be: add rdx, rdi
    rdx = v6354;

    // 0x180fb96c1: sub rsi, rdx
    rsi = v6264;

    // 0x180fb96d2: mov rax, rcx
    rax = v6320;

    // 0x180fb96d5: sub rax, r9
    rax = t54;

    // 0x180fb96d8: add rax, r10
    rax = t55;

    // 0x180fb96db: sub rax, rdi
    rax = v6393;

    // 0x180fb96e8: add rax, rdx
    rax = t56;

    // 0x180fb96f0: mov r8, qword ptr [rbp - 0x28]
    r8 = v5525;

    // 0x180fb96f4: or r8, qword ptr [rbp - 0x10]
    r8 = v5395;

    // 0x180fb96f8: sub rsi, rax
    rsi = v6366;

    // 0x180fb9709: imul r8, r11
    r8 = t57;

    // 0x180fb970d: sub r8, r9
    r8 = t58;

    // 0x180fb9710: sub r8, rdi
    r8 = v6450;

    // 0x180fb9713: add rdi, r9
    rdi = v6326;

    // 0x180fb9716: sub r8, rax
    r8 = v6458;

    // 0x180fb9719: add rdi, rax
    rdi = v6466;

    // 0x180fb971c: sub r8, rsi
    r8 = v6474;

    // 0x180fb971f: add rdi, rsi
    rdi = v6482;

    // 0x180fb972a: add rdi, r8
    rdi = v6498;

    // 0x180fb972d: mov rax, qword ptr [rbp - 0x50]
    rax = v2673;

    // 0x180fb9731: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6239;

    // 0x180fb9757: mov r12, qword ptr [rbp - 0x60]
    r12 = v4089;

    // 0x180fb975b: mov r11, qword ptr [rbp - 0x110]
    r11 = v3580;

    // 0x180fb9762: sub r11, r12
    r11 = v6573;

    // 0x180fb9765: mov rdi, rbx
    rdi = v6305;

    // 0x180fb976c: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3988;

    // 0x180fb9773: sub rdx, rdi
    rdx = v6589;

    // 0x180fb9776: add r8, rdx
    r8 = v6563;

    // 0x180fb9780: add r10, rdx
    r10 = v6611;

    // 0x180fb9783: sub r10, r8
    r10 = v6619;

    // 0x180fb9793: mov rax, qword ptr [rbp - 0x78]
    rax = v3634;

    // 0x180fb9797: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v4439;

    // 0x180fb979e: lea r15, [rsi + rax]
    r15 = v6647;

    // 0x180fb97ac: and r15, rcx
    r15 = t59;

    // 0x180fb97af: lea r9, [rsi + rax]
    r9 = v6647;

    // 0x180fb97b3: inc r9
    r9 = t60;

    // 0x180fb97b6: and r9, rcx
    r9 = t61;

    // 0x180fb97b9: mov rcx, rax
    rcx = v6645;

    // 0x180fb97c0: mov rax, qword ptr [rbp - 0xf0]
    rax = v3606;

    // 0x180fb97c7: shr rax, 0x28
    rax = t62;

    // 0x180fb97cb: sub eax, ecx
    rax = t63;

    // 0x180fb97cd: imul eax, dword ptr [rbp - 0xc8]
    rax = t63;

    // 0x180fb97d9: sub rdx, r8
    rdx = v6591;

    // 0x180fb97df: adc eax, ecx
    rax = t64;

    // 0x180fb97e1: shl rax, 0x28
    rax = t65;

    // 0x180fb97e5: or rax, r9
    rax = t66;

    // 0x180fb97e8: mov rcx, rax
    rcx = v6743;

    // 0x180fb97f5: imul rax, rcx
    rax = t67;

    // 0x180fb97f9: sub rdx, r10
    rdx = v6711;

    // 0x180fb97fc: add rdx, rax
    rdx = v6754;

    // 0x180fb97ff: sub r11, rdi
    r11 = v6575;

    // 0x180fb9802: sub r11, r8
    r11 = v6774;

    // 0x180fb9805: add rdi, r12
    rdi = v6571;

    // 0x180fb9808: add rdi, r8
    rdi = v6607;

    // 0x180fb980b: sub r11, r10
    r11 = v6782;

    // 0x180fb980e: add rdi, r10
    rdi = v6707;

    // 0x180fb9811: mov r15, qword ptr [rbp - 0x10]
    r15 = v5395;

    // 0x180fb9819: sub r11, rdx
    r11 = v6806;

    // 0x180fb981c: add rdi, rdx
    rdi = v6824;

    // 0x180fb981f: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6237;

    // 0x180fb9823: mov r12, qword ptr [rbp - 0x28]
    r12 = v5525;

    // 0x180fb9827: or rsi, r12
    rsi = v6846;

    // 0x180fb982e: add rdi, r11
    rdi = v6855;

    // 0x180fb9831: mov r9, qword ptr [rbp - 0x50]
    r9 = v2673;

    // 0x180fb9847: mov rax, qword ptr [rbp - 0x120]
    rax = v3267;

    // 0x180fb9873: mov rax, qword ptr [rbp - 0x118]
    rax = v3593;

    // 0x180fb987a: lea rdi, [r11 + rax]
    rdi = t68;

    // 0x180fb987e: and rax, 0xffffffffffffff00
    rax = t69;

    // 0x180fb9888: or rcx, rax
    rcx = t70;

    // 0x180fb9895: imul rax, rcx
    rax = t71;

    // 0x180fb98a3: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v5500;

    // 0x180fb98ae: add r8, r11
    r8 = v6901;

    // 0x180fb98b1: add rcx, r11
    rcx = v6901;

    // 0x180fb98b4: add rax, r11
    rax = t72;

    // 0x180fb98bb: sub r8, rbx
    r8 = v6981;

    // 0x180fb98be: mov r10, qword ptr [rbp - 0x58]
    r10 = v4894;

    // 0x180fb98c6: sub rcx, rbx
    rcx = v6989;

    // 0x180fb98c9: sub rcx, r8
    rcx = v7023;

    // 0x180fb98cc: mov r11, qword ptr [rbp - 0x48]
    r11 = v5065;

    // 0x180fb98d4: sub rax, rbx
    rax = v6997;

    // 0x180fb98d7: sub rax, r8
    rax = v7045;

    // 0x180fb98da: sub rax, rcx
    rax = v7053;

    // 0x180fb98e1: sub rdi, rbx
    rdi = v6949;

    // 0x180fb98e4: sub rdi, r8
    rdi = v7073;

    // 0x180fb98e7: sub rdi, rcx
    rdi = v7081;

    // 0x180fb98ea: sub rdi, rax
    rdi = v7089;

    // 0x180fb98f1: mov rsi, qword ptr [rbp - 0x88]
    rsi = v2792;

    // 0x180fb98fb: add rdx, rbx
    rdx = v7111;

    // 0x180fb98fe: add rdx, r8
    rdx = v7119;

    // 0x180fb9901: add rdx, rcx
    rdx = v7127;

    // 0x180fb9904: add rdx, rax
    rdx = v7135;

    // 0x180fb9914: add rax, rdi
    rax = v7153;

    // 0x180fb991e: mov r9, qword ptr [rbp - 0x128]
    r9 = v3306;

    // 0x180fb9925: add r9, qword ptr [rbp - 0x78]
    r9 = v7180;

    // 0x180fb993d: mov rcx, r15
    rcx = v6822;

    // 0x180fb9940: mov rbx, r15
    rbx = v6822;

    // 0x180fb9943: or rcx, r10
    rcx = v7017;

    // 0x180fb9946: mov r15, r10
    r15 = v7017;

    // 0x180fb9949: or rcx, qword ptr [rbp - 0x98]
    rcx = v3092;

    // 0x180fb9950: or rcx, qword ptr [rbp - 0x40]
    rcx = v6283;

    // 0x180fb996f: mov r10, qword ptr [rbp - 0x138]
    r10 = v3327;

    // 0x180fb9976: add r10, rdi
    r10 = t73;

    // 0x180fb9979: or rcx, r11
    rcx = v7039;

    // 0x180fb997c: or rcx, r12
    rcx = v6846;

    // 0x180fb997f: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4580;

    // 0x180fb9983: or rcx, rdx
    rcx = v7271;

    // 0x180fb998a: or rdx, r15
    rdx = v7219;

    // 0x180fb998d: or r13, r11
    r13 = v7039;

    // 0x180fb9990: or r13, rdx
    r13 = v7284;

    // 0x180fb9997: sub r9, r13
    r9 = v7182;

    // 0x180fb999d: mov r8, r9
    r8 = v7317;

    // 0x180fb99a4: sub r10, r13
    r10 = v7249;

    // 0x180fb99a7: sub r10, r8
    r10 = v7331;

    // 0x180fb99aa: sub r9, r8
    r9 = v7317;

    // 0x180fb99ad: add r13, rax
    r13 = v7200;

    // 0x180fb99b0: add r13, r8
    r13 = v7355;

    // 0x180fb99b7: mov r14, r12
    r14 = v6846;

    // 0x180fb99ba: sub r9, r10
    r9 = v7347;

    // 0x180fb99bd: add r13, r10
    r13 = v7363;

    // 0x180fb99c0: mov r12, qword ptr [rbp - 0x20]
    r12 = v6237;

    // 0x180fb99c8: add r13, r9
    r13 = v7385;

    // 0x180fb99cb: mov r9, qword ptr [rbp - 0x50]
    r9 = v2673;

    // 0x180fb99d6: mov r8, qword ptr [rbp - 0x140]
    r8 = v3348;

    // 0x180fb99dd: add r8, rdi
    r8 = t74;

    // 0x180fb99e0: or rcx, r12
    rcx = v7393;

    // 0x180fb99e7: add rcx, rax
    rcx = v7200;

    // 0x180fb99f1: mov r13, r9
    r13 = v7407;

    // 0x180fb9a04: mov r9, qword ptr [rbp - 0x18]
    r9 = v2794;

    // 0x180fb9a1e: or rdi, r14
    rdi = v7494;

    // 0x180fb9a21: mov r10, qword ptr [rbp - 0x68]
    r10 = v3619;

    // 0x180fb9a25: lea r8, [rcx + r10]
    r8 = t75;

    // 0x180fb9a29: imul rdi, r8
    rdi = v7510;

    // 0x180fb9a37: imul r8, r10
    r8 = t76;

    // 0x180fb9a3b: add r8, rcx
    r8 = t77;

    // 0x180fb9a3e: sub r8, rdi
    r8 = t78;

    // 0x180fb9a41: add rdi, rax
    rdi = t79;

    // 0x180fb9a4e: add rax, rdi
    rax = t80;

    // 0x180fb9a55: add rax, r8
    rax = v7548;

    // 0x180fb9a6c: mov rbx, qword ptr [rbp - 0x70]
    rbx = v2829;

    // 0x180fb9a70: sub rax, rbx
    rax = v7581;

    // 0x180fb9a8a: sub rcx, rsi
    rcx = v7608;

    // 0x180fb9a91: add rcx, rsi
    rcx = v7280;

    // 0x180fb9a94: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v5096;

    // 0x180fb9a9b: sub rsi, rcx
    rsi = v7630;

    // 0x180fb9aa8: add rax, rsi
    rax = t81;

    // 0x180fb9ab5: imul r8, qword ptr [rbp - 0x90]
    r8 = v7650;

    // 0x180fb9ace: mov r9, r11
    r9 = v7039;

    // 0x180fb9ad5: sub r8, rsi
    r8 = v7652;

    // 0x180fb9ae9: or r9, r15
    r9 = v7219;

    // 0x180fb9af0: mov r10, qword ptr [rbp - 0x60]
    r10 = v4089;

    // 0x180fb9af4: sub r10, rbx
    r10 = v7709;

    // 0x180fb9af7: sub r10, r9
    r10 = v7711;

    // 0x180fb9afa: mov rdi, r10
    rdi = v7719;

    // 0x180fb9afd: mov r11, qword ptr [rbp - 0x10]
    r11 = v5395;

    // 0x180fb9b05: add r9, rdi
    r9 = v7731;

    // 0x180fb9b08: sub r10, rdi
    r10 = v7719;

    // 0x180fb9b0b: mov rdi, rbx
    rdi = v7588;

    // 0x180fb9b0e: add rdi, r9
    rdi = v7735;

    // 0x180fb9b18: add rdi, r9
    rdi = v7769;

    // 0x180fb9b1b: sub r10, r9
    r10 = v7743;

    // 0x180fb9b22: add r10, rdi
    r10 = v7773;

    // 0x180fb9b2c: add rax, rcx
    rax = v7622;

    // 0x180fb9b39: sub rcx, rax
    rcx = v7820;

    // 0x180fb9b44: mov r10, qword ptr [rbp - 0xd0]
    r10 = v5596;

    // 0x180fb9b4b: sub r10, rdi
    r10 = v7836;

    // 0x180fb9b62: sub rdi, r9
    rdi = v7860;

    // 0x180fb9b6f: add r10, rdi
    r10 = v7876;

    // 0x180fb9b72: add rax, qword ptr [rbp - 0xa0]
    rax = v3541;

    // 0x180fb9b79: add rax, rcx
    rax = v7886;

    // 0x180fb9b7c: add rax, r9
    rax = v7894;

    // 0x180fb9b90: add rcx, r10
    rcx = v7912;

    // 0x180fb9b9a: sub r8, rdx
    r8 = v7676;

    // 0x180fb9bae: sub r8, rax
    r8 = v7943;

    // 0x180fb9bb1: mov rcx, r14
    rcx = v7375;

    // 0x180fb9bb8: sub r8, rcx
    r8 = v7965;

    // 0x180fb9bbb: mov rdi, rcx
    rdi = v7975;

    // 0x180fb9bcf: add rsi, qword ptr [rbp - 0x148]
    rsi = v3384;

    // 0x180fb9bd6: add rsi, rdx
    rsi = v8003;

    // 0x180fb9bd9: add rsi, rax
    rsi = v8011;

    // 0x180fb9bdc: add rsi, rdi
    rsi = v8019;

    // 0x180fb9bdf: add rsi, rcx
    rsi = v8027;

    // 0x180fb9bf3: mov r12, r13
    r12 = v7460;

    // 0x180fb9bfd: pop rbp
    rbp = v2057;

    // 0x1803ddcca: mov rsp, r12
    rsp = v8061;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6521;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6859;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7161;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7399;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7441;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v7560;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7793;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18005dc72: mov rbx, r9
    rbx = v8117;

    // 0x18005dc75: mov r14, r8
    r14 = v8095;

    // 0x18005dc78: mov r15, rdx
    r15 = v8105;

    // 0x18005dc7b: mov r8, rcx
    r8 = v8103;

    // 0x18005dc88: mov rdx, r14
    rdx = v8273;

    // 0x18005dc8b: imul rdx, rax
    rdx = t82;

    // 0x18005dc8f: mov rbp, rdx
    rbp = v8283;

    // 0x18005dc92: shr rbp, 0x20
    rbp = t83;

    // 0x18005dc96: mov rcx, rdx
    rcx = v8283;

    // 0x18005dc99: shr rcx, 0x3c
    rcx = t84;

    // 0x18005dc9d: shr rbp, cl
    rbp = t85;

    // 0x18005dca0: xor rbp, rdx
    rbp = t86;

    // 0x18005dca3: imul rbp, rax
    rbp = t87;

    // 0x18005dca7: xor rbp, r14
    rbp = t88;

    // 0x18005dcaf: mov rdi, qword ptr [r8]
    rdi = 0x0;

    // 0x18005dcd1: movabs rbx, 0x7fffffffff
    rbx = 0x7fffffffff;

    // 0x18005dce5: imul rax, rbp
    rax = t89;

    // 0x18005dcf3: xor r12, r14
    r12 = t90;

    // 0x18005dcf6: xor r12, rax
    r12 = t91;

    // 0x18005dcf9: imul r14d, ebp, 0x19c81bb3
    r14 = t92;

    // 0x18005dd0a: imul rax, rbp
    rax = t93;

    // 0x18005dd15: sub r13, rax
    r13 = t94;

    // 0x18005dd18: mov rsi, rcx
    rsi = v8343;

    // 0x18005dd1b: lea rdx, [rcx + 0x20]
    rdx = 0x20;

    // 0x18005dd1f: mov r8, r15
    r8 = v8275;

    // 0x18005dd22: mov r9, r8
    r9 = v8427;

    // 0x18005dd25: and r9, rbx
    r9 = 0x7f001ff080;

    // 0x18005dd28: shr r8, 0x27
    r8 = 0xff;

    // 0x18005dd2c: mov rcx, r12
    rcx = v8395;

    // 0x18005dd2f: call r13
    rsp = 0x7fff001fef58;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t95;
    *(uint8_t*)0x7fff001fee4e = t96;
    *(uint8_t*)0x7fff001fee4d = t97;
    *(uint8_t*)0x7fff001fee4c = t98;
    *(uint8_t*)0x7fff001fee4b = t99;
    *(uint8_t*)0x7fff001fee4a = t100;
    *(uint8_t*)0x7fff001fee49 = t101;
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
    *(uint8_t*)0x7fff001fee7f = t102;
    *(uint8_t*)0x7fff001fee7e = t103;
    *(uint8_t*)0x7fff001fee7d = t104;
    *(uint8_t*)0x7fff001fee7c = t105;
    *(uint8_t*)0x7fff001fee7b = t106;
    *(uint8_t*)0x7fff001fee7a = t107;
    *(uint8_t*)0x7fff001fee79 = t108;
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
    *(uint8_t*)0x7fff001fee27 = t109;
    *(uint8_t*)0x7fff001fee26 = t110;
    *(uint8_t*)0x7fff001fee25 = t111;
    *(uint8_t*)0x7fff001fee24 = t112;
    *(uint8_t*)0x7fff001fee23 = t113;
    *(uint8_t*)0x7fff001fee22 = t114;
    *(uint8_t*)0x7fff001fee21 = t115;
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
    *(uint8_t*)0x7fff001feebf = t116;
    *(uint8_t*)0x7fff001feebe = t117;
    *(uint8_t*)0x7fff001feebd = t118;
    *(uint8_t*)0x7fff001feebc = t119;
    *(uint8_t*)0x7fff001feebb = t120;
    *(uint8_t*)0x7fff001feeba = t121;
    *(uint8_t*)0x7fff001feeb9 = t122;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t123;
    *(uint8_t*)0x7fff001feec6 = t124;
    *(uint8_t*)0x7fff001feec5 = t125;
    *(uint8_t*)0x7fff001feec4 = t126;
    *(uint8_t*)0x7fff001feec3 = t127;
    *(uint8_t*)0x7fff001feec2 = t128;
    *(uint8_t*)0x7fff001feec1 = t129;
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
    *(uint8_t*)0x7fff001feee7 = t130;
    *(uint8_t*)0x7fff001feee6 = t131;
    *(uint8_t*)0x7fff001feee5 = t132;
    *(uint8_t*)0x7fff001feee4 = t133;
    *(uint8_t*)0x7fff001feee3 = t134;
    *(uint8_t*)0x7fff001feee2 = t135;
    *(uint8_t*)0x7fff001feee1 = t136;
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
    *(uint8_t*)0x7fff001feeff = t137;
    *(uint8_t*)0x7fff001feefe = t138;
    *(uint8_t*)0x7fff001feefd = t139;
    *(uint8_t*)0x7fff001feefc = t140;
    *(uint8_t*)0x7fff001feefb = t141;
    *(uint8_t*)0x7fff001feefa = t142;
    *(uint8_t*)0x7fff001feef9 = t143;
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
    *(uint8_t*)0x7fff001fef0f = t144;
    *(uint8_t*)0x7fff001fef0e = t145;
    *(uint8_t*)0x7fff001fef0d = t146;
    *(uint8_t*)0x7fff001fef0c = t147;
    *(uint8_t*)0x7fff001fef0b = t148;
    *(uint8_t*)0x7fff001fef0a = t149;
    *(uint8_t*)0x7fff001fef09 = t150;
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
    *(uint8_t*)0x7fff001fef37 = t151;
    *(uint8_t*)0x7fff001fef36 = t152;
    *(uint8_t*)0x7fff001fef35 = t153;
    *(uint8_t*)0x7fff001fef34 = t154;
    *(uint8_t*)0x7fff001fef33 = t155;
    *(uint8_t*)0x7fff001fef32 = t156;
    *(uint8_t*)0x7fff001fef31 = t157;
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
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t158;
    *(uint8_t*)0x7fff001fef66 = t159;
    *(uint8_t*)0x7fff001fef65 = t160;
    *(uint8_t*)0x7fff001fef64 = t161;
    *(uint8_t*)0x7fff001fef63 = t162;
    *(uint8_t*)0x7fff001fef62 = t163;
    *(uint8_t*)0x7fff001fef61 = t164;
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
    *(uint8_t*)0x7fff001fef7f = t165;
    *(uint8_t*)0x7fff001fef7e = t166;
    *(uint8_t*)0x7fff001fef7d = t167;
    *(uint8_t*)0x7fff001fef7c = t168;
    *(uint8_t*)0x7fff001fef7b = t169;
    *(uint8_t*)0x7fff001fef7a = t170;
    *(uint8_t*)0x7fff001fef79 = t171;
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
    *(uint8_t*)0x7fff001fefbf = t172;
    *(uint8_t*)0x7fff001fefbe = t173;
    *(uint8_t*)0x7fff001fefbd = t174;
    *(uint8_t*)0x7fff001fefbc = t175;
    *(uint8_t*)0x7fff001fefbb = t176;
    *(uint8_t*)0x7fff001fefba = t177;
    *(uint8_t*)0x7fff001fefb9 = t178;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803c8302: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180c1ee6d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180c1ee7e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180fb8b2f: push rbp
    *(uint8_t*)0x7fff001fee37 = t172;
    *(uint8_t*)0x7fff001fee36 = t173;
    *(uint8_t*)0x7fff001fee35 = t174;
    *(uint8_t*)0x7fff001fee34 = t175;
    *(uint8_t*)0x7fff001fee33 = t176;
    *(uint8_t*)0x7fff001fee32 = t177;
    *(uint8_t*)0x7fff001fee31 = t178;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180fb8b54: cmp r11, rax
    *(bytes<0>*)<sym> = 0x9eb46550097da26b;

    // 0x180fb8b57: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x180fb8b68: cmp r11, rax
    *(bytes<0>*)<sym> = 0x9eb46550097da26c;

    // 0x180fb8b77: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v2829;

    // 0x180fb8c39: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3034;

    // 0x180fb8c5d: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3092;

    // 0x180fb8caa: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3188;

    // 0x180fb8cbd: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xf0;
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x180fb8ced: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = 0xff;
    *(uint8_t*)0x7fff001fed16 = 0xff;
    *(uint8_t*)0x7fff001fed15 = 0x80;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0xff;
    *(uint8_t*)0x7fff001fed12 = 0xe0;
    *(uint8_t*)0x7fff001fed11 = 0x10;
    *(uint64_t*)0x7fff001fed10 = v3267;

    // 0x180fb8d01: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0xc5;
    *(uint8_t*)0x7fff001fed06 = 0x8b;
    *(uint8_t*)0x7fff001fed05 = 0xe3;
    *(uint8_t*)0x7fff001fed04 = 0x3;
    *(uint8_t*)0x7fff001fed03 = 0x1b;
    *(uint8_t*)0x7fff001fed02 = 0xad;
    *(uint8_t*)0x7fff001fed01 = 0x21;
    *(uint64_t*)0x7fff001fed00 = v3288;

    // 0x180fb8d0b: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = 0x3a;
    *(uint8_t*)0x7fff001fed0e = 0x73;
    *(uint8_t*)0x7fff001fed0d = 0x9c;
    *(uint8_t*)0x7fff001fed0c = 0xfd;
    *(uint8_t*)0x7fff001fed0b = 0xe4;
    *(uint8_t*)0x7fff001fed0a = 0x32;
    *(uint8_t*)0x7fff001fed09 = 0xee;
    *(uint64_t*)0x7fff001fed08 = v3306;

    // 0x180fb8d1d: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t179;
    *(uint8_t*)0x7fff001fecfe = t180;
    *(uint8_t*)0x7fff001fecfd = t181;
    *(uint8_t*)0x7fff001fecfc = t182;
    *(uint8_t*)0x7fff001fecfb = t183;
    *(uint8_t*)0x7fff001fecfa = t184;
    *(uint8_t*)0x7fff001fecf9 = t185;
    *(uint64_t*)0x7fff001fecf8 = v3327;

    // 0x180fb8d2f: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t186;
    *(uint8_t*)0x7fff001fecf6 = t187;
    *(uint8_t*)0x7fff001fecf5 = t188;
    *(uint8_t*)0x7fff001fecf4 = t189;
    *(uint8_t*)0x7fff001fecf3 = t190;
    *(uint8_t*)0x7fff001fecf2 = t191;
    *(uint8_t*)0x7fff001fecf1 = t192;
    *(uint64_t*)0x7fff001fecf0 = v3348;

    // 0x180fb8d40: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3208;

    // 0x180fb8d50: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0xa6;
    *(uint8_t*)0x7fff001fecee = 0xf5;
    *(uint8_t*)0x7fff001feced = 0x1e;
    *(uint8_t*)0x7fff001fecec = 0x58;
    *(uint8_t*)0x7fff001feceb = 0x34;
    *(uint8_t*)0x7fff001fecea = 0xda;
    *(uint8_t*)0x7fff001fece9 = 0x5e;
    *(uint64_t*)0x7fff001fece8 = v3384;

    // 0x180fb8d65: cmp r11, rdx
    *(bytes<0>*)<sym> = 0xad1263694755aea9;

    // 0x180fb8d77: cmp r11, r10
    *(bytes<0>*)<sym> = 0xad1263694755aeaa;

    // 0x180fb8d7a: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x12;
    *(uint8_t*)0x7fff001fee1e = 0x7;
    *(uint8_t*)0x7fff001fee1d = 0x34;
    *(uint8_t*)0x7fff001fee1c = 0xb;
    *(uint8_t*)0x7fff001fee1b = 0xfb;
    *(uint8_t*)0x7fff001fee1a = 0xd0;
    *(uint8_t*)0x7fff001fee19 = 0x2;
    *(uint64_t*)0x7fff001fee18 = v2794;

    // 0x180fb8d81: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3447;

    // 0x180fb8dbf: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x26;
    *(uint8_t*)0x7fff001fed96 = 0x1c;
    *(uint8_t*)0x7fff001fed95 = 0x2a;
    *(uint8_t*)0x7fff001fed94 = 0x18;
    *(uint8_t*)0x7fff001fed93 = 0xcb;
    *(uint8_t*)0x7fff001fed92 = 0xb7;
    *(uint8_t*)0x7fff001fed91 = 0xa4;
    *(uint64_t*)0x7fff001fed90 = v3541;

    // 0x180fb8dcb: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t193;
    *(uint8_t*)0x7fff001fed4e = t194;
    *(uint8_t*)0x7fff001fed4d = t195;
    *(uint8_t*)0x7fff001fed4c = t196;
    *(uint8_t*)0x7fff001fed4b = t197;
    *(uint8_t*)0x7fff001fed4a = t198;
    *(uint8_t*)0x7fff001fed49 = t199;
    *(uint64_t*)0x7fff001fed48 = v3554;

    // 0x180fb8dd7: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t200;
    *(uint8_t*)0x7fff001fed56 = t201;
    *(uint8_t*)0x7fff001fed55 = t202;
    *(uint8_t*)0x7fff001fed54 = t203;
    *(uint8_t*)0x7fff001fed53 = t204;
    *(uint8_t*)0x7fff001fed52 = t205;
    *(uint8_t*)0x7fff001fed51 = t206;
    *(uint64_t*)0x7fff001fed50 = v3567;

    // 0x180fb8de3: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t207;
    *(uint8_t*)0x7fff001fed26 = t208;
    *(uint8_t*)0x7fff001fed25 = t209;
    *(uint8_t*)0x7fff001fed24 = t210;
    *(uint8_t*)0x7fff001fed23 = t211;
    *(uint8_t*)0x7fff001fed22 = t212;
    *(uint8_t*)0x7fff001fed21 = t213;
    *(uint64_t*)0x7fff001fed20 = v3580;

    // 0x180fb8df2: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t214;
    *(uint8_t*)0x7fff001fed1e = t215;
    *(uint8_t*)0x7fff001fed1d = t216;
    *(uint8_t*)0x7fff001fed1c = t217;
    *(uint8_t*)0x7fff001fed1b = t218;
    *(uint8_t*)0x7fff001fed1a = t219;
    *(uint8_t*)0x7fff001fed19 = t220;
    *(uint64_t*)0x7fff001fed18 = v3593;

    // 0x180fb8e01: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t221;
    *(uint8_t*)0x7fff001fed46 = t222;
    *(uint8_t*)0x7fff001fed45 = t223;
    *(uint8_t*)0x7fff001fed44 = t224;
    *(uint8_t*)0x7fff001fed43 = t225;
    *(uint8_t*)0x7fff001fed42 = t226;
    *(uint8_t*)0x7fff001fed41 = t227;
    *(uint64_t*)0x7fff001fed40 = v3606;

    // 0x180fb8e10: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = t228;
    *(uint8_t*)0x7fff001fedce = t229;
    *(uint8_t*)0x7fff001fedcd = t230;
    *(uint8_t*)0x7fff001fedcc = t231;
    *(uint8_t*)0x7fff001fedcb = t232;
    *(uint8_t*)0x7fff001fedca = t233;
    *(uint8_t*)0x7fff001fedc9 = t234;
    *(uint64_t*)0x7fff001fedc8 = v3619;

    // 0x180fb8e33: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t235;
    *(uint8_t*)0x7fff001fee06 = t236;
    *(uint8_t*)0x7fff001fee05 = t237;
    *(uint8_t*)0x7fff001fee04 = t238;
    *(uint8_t*)0x7fff001fee03 = t239;
    *(uint8_t*)0x7fff001fee02 = t240;
    *(uint8_t*)0x7fff001fee01 = t241;
    *(uint64_t*)0x7fff001fee00 = v3661;

    // 0x180fb8f1a: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3634;

    // 0x180fb8f44: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3988;

    // 0x180fb8f64: cmp rdi, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180fb8f6c: cmp r9, rdi
    *(bytes<0>*)<sym> = v4026;

    // 0x180fb8fa3: mov byte ptr [rbp - 2], r8b
    *(uint8_t*)0x7fff001fee2e = 0x36;

    // 0x180fb905c: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xee;
    *(uint64_t*)0x7fff001fede0 = v2673;

    // 0x180fb9095: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4426;

    // 0x180fb90a0: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = t242;
    *(uint8_t*)0x7fff001fed76 = t243;
    *(uint8_t*)0x7fff001fed75 = t244;
    *(uint8_t*)0x7fff001fed74 = t245;
    *(uint8_t*)0x7fff001fed73 = t246;
    *(uint8_t*)0x7fff001fed72 = t247;
    *(uint8_t*)0x7fff001fed71 = t248;
    *(uint64_t*)0x7fff001fed70 = v4439;

    // 0x180fb90ae: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v4462;

    // 0x180fb90cd: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4089;

    // 0x180fb9100: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xbe1037b20a4a37a7;

    // 0x180fb9110: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4580;

    // 0x180fb9143: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0xb1;
    *(uint8_t*)0x7fff001fed36 = 0xc5;
    *(uint8_t*)0x7fff001fed35 = 0x7b;
    *(uint8_t*)0x7fff001fed34 = 0x77;
    *(uint8_t*)0x7fff001fed33 = 0x8c;
    *(uint8_t*)0x7fff001fed32 = 0x52;
    *(uint8_t*)0x7fff001fed31 = 0xd3;
    *(uint64_t*)0x7fff001fed30 = v4651;

    // 0x180fb9219: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4894;

    // 0x180fb9276: cmp r10, rcx
    *(bytes<0>*)<sym> = t249;

    // 0x180fb92ad: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5065;

    // 0x180fb92bb: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = t250;
    *(uint8_t*)0x7fff001fed3e = t251;
    *(uint8_t*)0x7fff001fed3d = t252;
    *(uint8_t*)0x7fff001fed3c = t253;
    *(uint8_t*)0x7fff001fed3b = t254;
    *(uint8_t*)0x7fff001fed3a = t255;
    *(uint8_t*)0x7fff001fed39 = t256;
    *(uint64_t*)0x7fff001fed38 = v5096;

    // 0x180fb92ce: mov qword ptr [rbp - 0x38], r12
    *(uint64_t*)0x7fff001fedf8 = v4926;

    // 0x180fb9394: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v2827;

    // 0x180fb939f: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5370;

    // 0x180fb93bb: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5395;

    // 0x180fb9409: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xcade22092b8e0066;

    // 0x180fb9413: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5500;

    // 0x180fb943e: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5525;

    // 0x180fb9471: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x9b;
    *(uint8_t*)0x7fff001fed66 = 0xee;
    *(uint8_t*)0x7fff001fed65 = 0x7;
    *(uint8_t*)0x7fff001fed64 = 0x17;
    *(uint8_t*)0x7fff001fed63 = 0x4b;
    *(uint8_t*)0x7fff001fed62 = 0x8a;
    *(uint8_t*)0x7fff001fed61 = 0xf0;
    *(uint64_t*)0x7fff001fed60 = v5596;

    // 0x180fb95a2: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5966;

    // 0x180fb95a6: cmp bl, r11b
    *(bytes<0>*)<sym> = 0x7;

    // 0x180fb95be: cmp bl, 2
    *(bytes<0>*)<sym> = 0x0;

    // 0x180fb95c7: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x3;

    // 0x180fb95ca: cmp r9b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180fb9648: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x45;
    *(uint8_t*)0x7fff001fee06 = 0xe0;
    *(uint8_t*)0x7fff001fee05 = 0x6d;
    *(uint8_t*)0x7fff001fee04 = 0xd7;
    *(uint8_t*)0x7fff001fee03 = 0xa8;
    *(uint8_t*)0x7fff001fee02 = 0x49;
    *(uint8_t*)0x7fff001fee01 = 0x94;
    *(uint64_t*)0x7fff001fee00 = v6239;

    // 0x180fb9675: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6283;

    // 0x180fb9722: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6237;

    // 0x180fb9735: mov qword ptr [rax], rdx
    *(uint8_t*)0x7fff001fee47 = 0x45;
    *(uint8_t*)0x7fff001fee46 = 0xe0;
    *(uint8_t*)0x7fff001fee45 = 0x6d;
    *(uint8_t*)0x7fff001fee44 = 0xd7;
    *(uint8_t*)0x7fff001fee43 = 0xa8;
    *(uint8_t*)0x7fff001fee42 = 0x49;
    *(uint8_t*)0x7fff001fee41 = 0x94;
    *(uint64_t*)0x7fff001fee40 = v6531;

    // 0x180fb9738: mov qword ptr [rax + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = t257;
    *(uint8_t*)0x7fff001fee7e = t258;
    *(uint8_t*)0x7fff001fee7d = t259;
    *(uint8_t*)0x7fff001fee7c = t260;
    *(uint8_t*)0x7fff001fee7b = t261;
    *(uint8_t*)0x7fff001fee7a = t262;
    *(uint8_t*)0x7fff001fee79 = t263;
    *(uint64_t*)0x7fff001fee78 = v6521;

    // 0x180fb97cb: sub eax, ecx
    *(bytes<0>*)<sym> = t264;

    // 0x180fb97dc: cmp r9, r15
    *(bytes<0>*)<sym> = t265;

    // 0x180fb97df: adc eax, ecx
    *(bytes<0>*)<sym> = t266;

    // 0x180fb9835: mov qword ptr [r9 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v6859;

    // 0x180fb9917: mov qword ptr [r9 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x7f;
    *(uint8_t*)0x7fff001feec4 = 0xff;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x1f;
    *(uint8_t*)0x7fff001feec1 = 0xf0;
    *(uint64_t*)0x7fff001feec0 = v7161;

    // 0x180fb99cf: mov qword ptr [r9 + 0xc8], r13
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x7f;
    *(uint8_t*)0x7fff001fef0c = 0xff;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x1f;
    *(uint8_t*)0x7fff001fef09 = 0xf0;
    *(uint64_t*)0x7fff001fef08 = v7399;

    // 0x180fb99ea: mov qword ptr [r9 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x7f;
    *(uint8_t*)0x7fff001fef64 = 0xff;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x1f;
    *(uint8_t*)0x7fff001fef61 = 0xf0;
    *(uint64_t*)0x7fff001fef60 = v7441;

    // 0x180fb9a58: mov qword ptr [r13 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t267;
    *(uint8_t*)0x7fff001fef7e = t268;
    *(uint8_t*)0x7fff001fef7d = t269;
    *(uint8_t*)0x7fff001fef7c = t270;
    *(uint8_t*)0x7fff001fef7b = t271;
    *(uint8_t*)0x7fff001fef7a = t272;
    *(uint8_t*)0x7fff001fef79 = t273;
    *(uint64_t*)0x7fff001fef78 = v7560;

    // 0x180fb9b25: mov qword ptr [r13 + 0x170], r10
    *(uint64_t*)0x7fff001fefb0 = v7793;

    // 0x180fb9b93: mov qword ptr [r13 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7924;

    // 0x1803ddccd: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xdc;
    *(uint64_t*)0x7fff001fee38 = 0x1803ddcd2;

    // 0x1803ddcda: call 0x18005dc62
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xdc;
    *(uint64_t*)0x7fff001feff8 = 0x1803ddcdf;

    // 0x18005dc62: push r15
    *(uint8_t*)0x7fff001feff7 = t274;
    *(uint8_t*)0x7fff001feff6 = t275;
    *(uint8_t*)0x7fff001feff5 = t276;
    *(uint8_t*)0x7fff001feff4 = t277;
    *(uint8_t*)0x7fff001feff3 = t278;
    *(uint8_t*)0x7fff001feff2 = t279;
    *(uint8_t*)0x7fff001feff1 = t280;
    *(uint64_t*)0x7fff001feff0 = v8111;

    // 0x18005dc64: push r14
    *(uint8_t*)0x7fff001fefef = t281;
    *(uint8_t*)0x7fff001fefee = t282;
    *(uint8_t*)0x7fff001fefed = t283;
    *(uint8_t*)0x7fff001fefec = t284;
    *(uint8_t*)0x7fff001fefeb = t285;
    *(uint8_t*)0x7fff001fefea = t286;
    *(uint8_t*)0x7fff001fefe9 = t287;
    *(uint64_t*)0x7fff001fefe8 = v8115;

    // 0x18005dc66: push r13
    *(uint8_t*)0x7fff001fefe7 = t288;
    *(uint8_t*)0x7fff001fefe6 = t289;
    *(uint8_t*)0x7fff001fefe5 = t290;
    *(uint8_t*)0x7fff001fefe4 = t291;
    *(uint8_t*)0x7fff001fefe3 = t292;
    *(uint8_t*)0x7fff001fefe2 = t293;
    *(uint8_t*)0x7fff001fefe1 = t294;
    *(uint64_t*)0x7fff001fefe0 = v8135;

    // 0x18005dc68: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8125;

    // 0x18005dc6a: push rsi
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x7f;
    *(uint8_t*)0x7fff001fefd4 = 0xff;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x1f;
    *(uint8_t*)0x7fff001fefd1 = 0xf0;
    *(uint64_t*)0x7fff001fefd0 = v8131;

    // 0x18005dc6b: push rdi
    *(uint8_t*)0x7fff001fefcf = t295;
    *(uint8_t*)0x7fff001fefce = t296;
    *(uint8_t*)0x7fff001fefcd = t297;
    *(uint8_t*)0x7fff001fefcc = t298;
    *(uint8_t*)0x7fff001fefcb = t299;
    *(uint8_t*)0x7fff001fefca = t300;
    *(uint8_t*)0x7fff001fefc9 = t301;
    *(uint64_t*)0x7fff001fefc8 = v8089;

    // 0x18005dc6c: push rbp
    *(uint8_t*)0x7fff001fefc7 = t302;
    *(uint8_t*)0x7fff001fefc6 = t303;
    *(uint8_t*)0x7fff001fefc5 = t304;
    *(uint8_t*)0x7fff001fefc4 = t305;
    *(uint8_t*)0x7fff001fefc3 = t306;
    *(uint8_t*)0x7fff001fefc2 = t307;
    *(uint8_t*)0x7fff001fefc1 = t308;
    *(uint64_t*)0x7fff001fefc0 = v8145;

    // 0x18005dc6d: push rbx
    *(uint8_t*)0x7fff001fefbf = t309;
    *(uint8_t*)0x7fff001fefbe = t310;
    *(uint8_t*)0x7fff001fefbd = t311;
    *(uint8_t*)0x7fff001fefbc = t312;
    *(uint8_t*)0x7fff001fefbb = t313;
    *(uint8_t*)0x7fff001fefba = t314;
    *(uint8_t*)0x7fff001fefb9 = t315;
    *(uint64_t*)0x7fff001fefb8 = v8123;

    // 0x18005dcaa: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v8277;

    // 0x18005dcb9: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x18005dcbd: mov qword ptr [rsp + 0x38], r14
    *(uint8_t*)0x7fff001fef9f = t316;
    *(uint8_t*)0x7fff001fef9e = t317;
    *(uint8_t*)0x7fff001fef9d = t318;
    *(uint8_t*)0x7fff001fef9c = t319;
    *(uint8_t*)0x7fff001fef9b = t320;
    *(uint8_t*)0x7fff001fef9a = t321;
    *(uint8_t*)0x7fff001fef99 = t322;
    *(uint64_t*)0x7fff001fef98 = v8273;

    // 0x18005dccc: mov qword ptr [rsp + 0x50], rbx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x7f;
    *(uint8_t*)0x7fff001fefb4 = 0xff;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x1f;
    *(uint8_t*)0x7fff001fefb1 = 0xf0;
    *(uint64_t*)0x7fff001fefb0 = v8271;

    // 0x18005dcf9: imul r14d, ebp, 0x19c81bb3
    *(bytes<0>*)<sym> = t323;

    // 0x18005dd2f: call r13
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x1;
    *(uint8_t*)0x7fff001fef5b = 0x80;
    *(uint8_t*)0x7fff001fef5a = 0x5;
    *(uint8_t*)0x7fff001fef59 = 0xdd;
    *(uint64_t*)0x7fff001fef58 = 0x18005dd32;

    // 0xc132cf3fcc1c6112: add byte ptr [rax], al
    *(uint8_t*)0x0 = t324;
    *(uint8_t*)0x0 = t324;

    // 0xc132cf3fcc1c6114: add byte ptr [rax], al
    *(uint8_t*)0x0 = t325;
    *(uint8_t*)0x0 = t325;

    // 0xc132cf3fcc1c6116: add byte ptr [rax], al
    *(uint8_t*)0x0 = t326;
    *(uint8_t*)0x0 = t326;

    // 0xc132cf3fcc1c6118: add byte ptr [rax], al
    *(uint8_t*)0x0 = t327;
    *(uint8_t*)0x0 = t327;

    // 0xc132cf3fcc1c611a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t328;
    *(uint8_t*)0x0 = t328;

    // 0xc132cf3fcc1c611c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t329;
    *(uint8_t*)0x0 = t329;

    // 0xc132cf3fcc1c611e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t330;
    *(uint8_t*)0x0 = t330;

    // 0xc132cf3fcc1c6120: add byte ptr [rax], al
    *(uint8_t*)0x0 = t331;
    *(uint8_t*)0x0 = t331;

    // 0xc132cf3fcc1c6122: add byte ptr [rax], al
    *(uint8_t*)0x0 = t332;
    *(uint8_t*)0x0 = t332;

    // 0xc132cf3fcc1c6124: add byte ptr [rax], al
    *(uint8_t*)0x0 = t333;
    *(uint8_t*)0x0 = t333;

    // 0xc132cf3fcc1c6126: add byte ptr [rax], al
    *(uint8_t*)0x0 = t334;
    *(uint8_t*)0x0 = t334;

    // 0xc132cf3fcc1c6128: add byte ptr [rax], al
    *(uint8_t*)0x0 = t335;
    *(uint8_t*)0x0 = t335;

    // 0xc132cf3fcc1c612a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t336;
    *(uint8_t*)0x0 = t336;

    // 0xc132cf3fcc1c612c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t337;
    *(uint8_t*)0x0 = t337;

    // 0xc132cf3fcc1c612e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t338;
    *(uint8_t*)0x0 = t338;

    // 0xc132cf3fcc1c6130: add byte ptr [rax], al
    *(uint8_t*)0x0 = t339;
    *(uint8_t*)0x0 = t339;

    // 0xc132cf3fcc1c6132: add byte ptr [rax], al
    *(uint8_t*)0x0 = t340;
    *(uint8_t*)0x0 = t340;

    // 0xc132cf3fcc1c6134: add byte ptr [rax], al
    *(uint8_t*)0x0 = t341;
    *(uint8_t*)0x0 = t341;

    // 0xc132cf3fcc1c6136: add byte ptr [rax], al
    *(uint8_t*)0x0 = t342;
    *(uint8_t*)0x0 = t342;

    // 0xc132cf3fcc1c6138: add byte ptr [rax], al
    *(uint8_t*)0x0 = t343;
    *(uint8_t*)0x0 = t343;

    // 0xc132cf3fcc1c613a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t344;
    *(uint8_t*)0x0 = t344;

    // 0xc132cf3fcc1c613c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t345;
    *(uint8_t*)0x0 = t345;

    // 0xc132cf3fcc1c613e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t346;
    *(uint8_t*)0x0 = t346;

    // 0xc132cf3fcc1c6140: add byte ptr [rax], al
    *(uint8_t*)0x0 = t347;
    *(uint8_t*)0x0 = t347;

    // 0xc132cf3fcc1c6142: add byte ptr [rax], al
    *(uint8_t*)0x0 = t348;
    *(uint8_t*)0x0 = t348;

    // 0xc132cf3fcc1c6144: add byte ptr [rax], al
    *(uint8_t*)0x0 = t349;
    *(uint8_t*)0x0 = t349;

    // 0xc132cf3fcc1c6146: add byte ptr [rax], al
    *(uint8_t*)0x0 = t350;
    *(uint8_t*)0x0 = t350;

    // 0xc132cf3fcc1c6148: add byte ptr [rax], al
    *(uint8_t*)0x0 = t351;
    *(uint8_t*)0x0 = t351;

    // 0xc132cf3fcc1c614a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t352;
    *(uint8_t*)0x0 = t352;

    // 0xc132cf3fcc1c614c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t353;
    *(uint8_t*)0x0 = t353;

    // 0xc132cf3fcc1c614e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t354;
    *(uint8_t*)0x0 = t354;

    // 0xc132cf3fcc1c6150: add byte ptr [rax], al
    *(uint8_t*)0x0 = t355;
    *(uint8_t*)0x0 = t355;

    // 0xc132cf3fcc1c6152: add byte ptr [rax], al
    *(uint8_t*)0x0 = t356;
    *(uint8_t*)0x0 = t356;

    // 0xc132cf3fcc1c6154: add byte ptr [rax], al
    *(uint8_t*)0x0 = t357;
    *(uint8_t*)0x0 = t357;

    // 0xc132cf3fcc1c6156: add byte ptr [rax], al
    *(uint8_t*)0x0 = t358;
    *(uint8_t*)0x0 = t358;

    // 0xc132cf3fcc1c6158: add byte ptr [rax], al
    *(uint8_t*)0x0 = t359;
    *(uint8_t*)0x0 = t359;

    // 0xc132cf3fcc1c615a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t360;
    *(uint8_t*)0x0 = t360;

    // 0xc132cf3fcc1c615c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t361;
    *(uint8_t*)0x0 = t361;

    // 0xc132cf3fcc1c615e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t362;
    *(uint8_t*)0x0 = t362;

    // 0xc132cf3fcc1c6160: add byte ptr [rax], al
    *(uint8_t*)0x0 = t363;
    *(uint8_t*)0x0 = t363;

    // 0xc132cf3fcc1c6162: add byte ptr [rax], al
    *(uint8_t*)0x0 = t364;
    *(uint8_t*)0x0 = t364;

    // 0xc132cf3fcc1c6164: add byte ptr [rax], al
    *(uint8_t*)0x0 = t365;
    *(uint8_t*)0x0 = t365;

    // 0xc132cf3fcc1c6166: add byte ptr [rax], al
    *(uint8_t*)0x0 = t366;
    *(uint8_t*)0x0 = t366;
```
