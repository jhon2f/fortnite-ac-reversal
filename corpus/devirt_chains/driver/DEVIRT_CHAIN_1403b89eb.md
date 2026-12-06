# Devirtualized pseudocode — chain driver_1403b89eb

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b89eb` |
| seed | `0x82dc1fb2d2489ece` |
| insns_emulated | `1165` |
| expected_insns | `978` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1068 |
| raw mem_writes | 1163 |
| stmts after lifting | 2231 |
| constant-only writes before fold | 1387 |
| constant-only writes after fold  | 1387 |
| byte-stores coalesced | 120 |
| stmts killed by DCE | 863 |
| CSE duplicate RHS avoided | 27 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0xc7ac1462e6ef78ba
   r13 = 0x8681c1b2370bded3
   rsp = 0x7fff001fee70
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = (v2963 - v3134)
    t2 = (v3149 + v3141)
    t3 = (v3288 >> 0xb)
    t4 = (v3299 - v3290)
    t5 = (v3327 + v3306)
    t6 = zext<?>(v3521)
    t7 = (v3540 - v3522)
    t8 = (v5752 ^ v5748)
    t9 = (v5754 * v5748)
   t10 = (v5765 >> 0x3c)
   t11 = (v5774 >> 0x20)
   t12 = (v5776 >> (zext<64>(extract<7:0>(v5767)) & 0x3f))
   t13 = (v5783 ^ v5761)
   t14 = (v5800 * v5748)
   t15 = (v5813 ^ v5811)
   t16 = (v5815 * v5811)
   t17 = (v5826 >> 0x3c)
   t18 = (v5835 >> 0x20)
   t19 = (v5837 >> (zext<64>(extract<7:0>(v5828)) & 0x3f))
   t20 = (v5844 ^ v5822)
   t21 = (v5851 * v5811)
   t22 = (v5858 ^ v5807)
   t23 = (v5871 ^ v5869)
   t24 = (v5873 * v5869)
   t25 = (v5884 >> 0x3c)
   t26 = (v5893 >> 0x20)
   t27 = (v5895 >> (zext<64>(extract<7:0>(v5886)) & 0x3f))
   t28 = (v5909 ^ v5862)
   t29 = (v5902 ^ v5880)
   t30 = (v5918 * v5869)
   t31 = (v5925 ^ v5807)
   t32 = (v5936 ^ v5929)
   t33 = (v5938 | v5911)
   t34 = (v5954 ^ v5952)
   t35 = (v5956 * v5952)
   t36 = (v5967 >> 0x3c)
   t37 = (v5976 >> 0x20)
   t38 = (v5978 >> (zext<64>(extract<7:0>(v5969)) & 0x3f))
   t39 = (v5985 ^ v5963)
   t40 = (v5992 * v5952)
   t41 = (v5999 ^ v5807)
   t42 = (v6010 ^ v6003)
   t43 = (v6012 | v5945)
   t44 = concat(0x0, ((v6094 == 1) ? 0x1 : 0x0))
   t45 = (v5750 ^ v6098)
   t46 = (v6100 * v6098)
   t47 = (v6111 >> 0x3c)
   t48 = (v6120 >> 0x20)
   t49 = (v6122 >> (zext<64>(extract<7:0>(v6113)) & 0x3f))
   t50 = (v6129 ^ v6107)
   t51 = (v6143 * v6098)
   t52 = (v6150 ^ v5807)
   t53 = (v6154 - v5325)
   t54 = (v6161 - v5556)
   t55 = (v6193 + v6185)
   t56 = (v6277 - v6279)
   t57 = (v6295 - v6279)
   t58 = (v6281 - v6332)
   t59 = (v6332 + v6279)
   t60 = -(v6332)
   t61 = (v6350 - v6279)
   t62 = (v6369 + v6360)
   t63 = (v6348 + v6387)
   t64 = (v6340 - v6387)
   t65 = (v6377 - v6387)
   t66 = (v6429 + v6421)
   t67 = (v6528 - v6538)
   t68 = (v6540 + v6515)
   t69 = (v6556 - v6538)
   t70 = (v6548 - v6568)
   t71 = (v6580 + v6572)
   t72 = (v6592 + v6568)
   t73 = (v6538 + v6596)
   t74 = -(v6596)
   t75 = (v6752 - v6750)
   t76 = (v6778 + v6750)
   t77 = (v6678 - v6801)
   t78 = (v6811 + v6803)
   t79 = (v6687 - v6801)
   t80 = (v6825 - v6821)
   t81 = (v6841 + v6833)
   t82 = (v6851 + v6821)
   t83 = (v6801 + v6855)
   t84 = -(v6855)
   t85 = (v6962 - v6978)
   t86 = -(v6978)
   t87 = (v7107 - v7105)
   t88 = (v7123 - v7105)
   t89 = (v7125 - v7119)
   t90 = (v7141 + v7119)
   t91 = (v7145 + v7105)
   t92 = -(v7145)
   t93 = (v7188 - v7105)
   t94 = (v7198 + v7190)
   t95 = (v7210 + v7105)
   t96 = (v7263 - v7214)
   t97 = (v6716 - v7214)
   t98 = (v7293 + v7285)
   t99 = (v6725 - v7214)
  t100 = (v7317 - v7303)
  t101 = (v7333 + v7325)
  t102 = (v7265 - v7343)
  t103 = (v7343 + v7214)
  t104 = (v6734 - v7214)
  t105 = (v7369 - v7303)
  t106 = (v7353 + v7387)
  t107 = (v7399 - v7387)
  t108 = (v7377 - v7387)
  t109 = (v7433 + v7425)
  t110 = extract<63:56>(v2048)
  t111 = extract<55:48>(v2048)
  t112 = extract<47:40>(v2048)
  t113 = extract<39:32>(v2048)
  t114 = extract<31:24>(v2048)
  t115 = extract<23:16>(v2048)
  t116 = extract<15:8>(v2048)
  t117 = extract<63:56>(v2050)
  t118 = extract<55:48>(v2050)
  t119 = extract<47:40>(v2050)
  t120 = extract<39:32>(v2050)
  t121 = extract<31:24>(v2050)
  t122 = extract<23:16>(v2050)
  t123 = extract<15:8>(v2050)
  t124 = extract<63:56>(v2054)
  t125 = extract<55:48>(v2054)
  t126 = extract<47:40>(v2054)
  t127 = extract<39:32>(v2054)
  t128 = extract<31:24>(v2054)
  t129 = extract<23:16>(v2054)
  t130 = extract<15:8>(v2054)
  t131 = extract<63:56>(v2058)
  t132 = extract<55:48>(v2058)
  t133 = extract<47:40>(v2058)
  t134 = extract<39:32>(v2058)
  t135 = extract<31:24>(v2058)
  t136 = extract<23:16>(v2058)
  t137 = extract<15:8>(v2058)
  t138 = extract<63:56>(v2056)
  t139 = extract<55:48>(v2056)
  t140 = extract<47:40>(v2056)
  t141 = extract<39:32>(v2056)
  t142 = extract<31:24>(v2056)
  t143 = extract<23:16>(v2056)
  t144 = extract<15:8>(v2056)
  t145 = extract<63:56>(v2051)
  t146 = extract<55:48>(v2051)
  t147 = extract<47:40>(v2051)
  t148 = extract<39:32>(v2051)
  t149 = extract<31:24>(v2051)
  t150 = extract<23:16>(v2051)
  t151 = extract<15:8>(v2051)
  t152 = extract<63:56>(v2053)
  t153 = extract<55:48>(v2053)
  t154 = extract<47:40>(v2053)
  t155 = extract<39:32>(v2053)
  t156 = extract<31:24>(v2053)
  t157 = extract<23:16>(v2053)
  t158 = extract<15:8>(v2053)
  t159 = extract<63:56>(v2055)
  t160 = extract<55:48>(v2055)
  t161 = extract<47:40>(v2055)
  t162 = extract<39:32>(v2055)
  t163 = extract<31:24>(v2055)
  t164 = extract<23:16>(v2055)
  t165 = extract<15:8>(v2055)
  t166 = extract<63:56>(v2057)
  t167 = extract<55:48>(v2057)
  t168 = extract<47:40>(v2057)
  t169 = extract<39:32>(v2057)
  t170 = extract<31:24>(v2057)
  t171 = extract<23:16>(v2057)
  t172 = extract<15:8>(v2057)
  t173 = extract<63:56>(v2403)
  t174 = extract<55:48>(v2403)
  t175 = extract<47:40>(v2403)
  t176 = extract<39:32>(v2403)
  t177 = extract<31:24>(v2403)
  t178 = extract<23:16>(v2403)
  t179 = extract<15:8>(v2403)
  t180 = extract<63:56>(v2059)
  t181 = extract<55:48>(v2059)
  t182 = extract<47:40>(v2059)
  t183 = extract<39:32>(v2059)
  t184 = extract<31:24>(v2059)
  t185 = extract<23:16>(v2059)
  t186 = extract<15:8>(v2059)
  t187 = extract<63:56>(v2049)
  t188 = extract<55:48>(v2049)
  t189 = extract<47:40>(v2049)
  t190 = extract<39:32>(v2049)
  t191 = extract<31:24>(v2049)
  t192 = extract<23:16>(v2049)
  t193 = extract<15:8>(v2049)
  t194 = extract<63:56>(v2805)
  t195 = extract<55:48>(v2805)
  t196 = extract<47:40>(v2805)
  t197 = extract<39:32>(v2805)
  t198 = extract<31:24>(v2805)
  t199 = extract<23:16>(v2805)
  t200 = extract<15:8>(v2805)
  t201 = extract<63:56>(v2818)
  t202 = extract<55:48>(v2818)
  t203 = extract<47:40>(v2818)
  t204 = extract<39:32>(v2818)
  t205 = extract<31:24>(v2818)
  t206 = extract<23:16>(v2818)
  t207 = extract<15:8>(v2818)
  t208 = extract<63:56>(v2831)
  t209 = extract<55:48>(v2831)
  t210 = extract<47:40>(v2831)
  t211 = extract<39:32>(v2831)
  t212 = extract<31:24>(v2831)
  t213 = extract<23:16>(v2831)
  t214 = extract<15:8>(v2831)
  t215 = extract<63:56>(v2937)
  t216 = extract<55:48>(v2937)
  t217 = extract<47:40>(v2937)
  t218 = extract<39:32>(v2937)
  t219 = extract<31:24>(v2937)
  t220 = extract<23:16>(v2937)
  t221 = extract<15:8>(v2937)
  t222 = extract<63:56>(v2967)
  t223 = extract<55:48>(v2967)
  t224 = extract<47:40>(v2967)
  t225 = extract<39:32>(v2967)
  t226 = extract<31:24>(v2967)
  t227 = extract<23:16>(v2967)
  t228 = extract<15:8>(v2967)
  t229 = extract<63:56>(v2965)
  t230 = extract<55:48>(v2965)
  t231 = extract<47:40>(v2965)
  t232 = extract<39:32>(v2965)
  t233 = extract<31:24>(v2965)
  t234 = extract<23:16>(v2965)
  t235 = extract<15:8>(v2965)
  t236 = extract<63:56>(v3290)
  t237 = extract<55:48>(v3290)
  t238 = extract<47:40>(v3290)
  t239 = extract<39:32>(v3290)
  t240 = extract<31:24>(v3290)
  t241 = extract<23:16>(v3290)
  t242 = extract<15:8>(v3290)
  t243 = extract<63:56>(v3386)
  t244 = extract<55:48>(v3386)
  t245 = extract<47:40>(v3386)
  t246 = extract<39:32>(v3386)
  t247 = extract<31:24>(v3386)
  t248 = extract<23:16>(v3386)
  t249 = extract<15:8>(v3386)
  t250 = (0x7ff & extract<31:0>(v2965))
  t251 = extract<63:56>(v3522)
  t252 = extract<55:48>(v3522)
  t253 = extract<47:40>(v3522)
  t254 = extract<39:32>(v3522)
  t255 = extract<31:24>(v3521)
  t256 = extract<23:16>(v3521)
  t257 = extract<15:8>(v3521)
  t258 = extract<63:56>(v3554)
  t259 = extract<55:48>(v3554)
  t260 = extract<47:40>(v3554)
  t261 = extract<39:32>(v3554)
  t262 = extract<63:56>(v6481)
  t263 = extract<55:48>(v6481)
  t264 = extract<47:40>(v6481)
  t265 = extract<39:32>(v6481)
  t266 = extract<31:24>(v6481)
  t267 = extract<23:16>(v6481)
  t268 = extract<15:8>(v6481)
  t269 = extract<63:56>(v6655)
  t270 = extract<55:48>(v6655)
  t271 = extract<47:40>(v6655)
  t272 = extract<39:32>(v6655)
  t273 = extract<31:24>(v6655)
  t274 = extract<23:16>(v6655)
  t275 = extract<15:8>(v6655)
  t276 = extract<63:56>(v6782)
  t277 = extract<55:48>(v6782)
  t278 = extract<47:40>(v6782)
  t279 = extract<39:32>(v6782)
  t280 = extract<31:24>(v6782)
  t281 = extract<23:16>(v6782)
  t282 = extract<15:8>(v6782)
  t283 = extract<63:56>(v6883)
  t284 = extract<55:48>(v6883)
  t285 = extract<47:40>(v6883)
  t286 = extract<39:32>(v6883)
  t287 = extract<31:24>(v6883)
  t288 = extract<23:16>(v6883)
  t289 = extract<15:8>(v6883)
  t290 = extract<63:56>(v7086)
  t291 = extract<55:48>(v7086)
  t292 = extract<47:40>(v7086)
  t293 = extract<39:32>(v7086)
  t294 = extract<63:56>(v7167)
  t295 = extract<55:48>(v7167)
  t296 = extract<47:40>(v7167)
  t297 = extract<39:32>(v7167)
  t298 = extract<31:24>(v7167)
  t299 = extract<23:16>(v7167)
  t300 = extract<15:8>(v7167)
  t301 = extract<63:56>(v7485)
  t302 = extract<55:48>(v7485)
  t303 = extract<47:40>(v7485)
  t304 = extract<39:32>(v7485)
  t305 = extract<31:24>(v7485)
  t306 = extract<23:16>(v7485)
  t307 = extract<15:8>(v7485)
  t308 = extract<63:56>(v7746)
  t309 = extract<55:48>(v7746)
  t310 = extract<47:40>(v7746)
  t311 = extract<39:32>(v7746)
  t312 = extract<31:24>(v7746)
  t313 = extract<23:16>(v7746)
  t314 = extract<15:8>(v7746)
  t315 = extract<63:56>(v7722)
  t316 = extract<55:48>(v7722)
  t317 = extract<47:40>(v7722)
  t318 = extract<39:32>(v7722)
  t319 = extract<31:24>(v7722)
  t320 = extract<23:16>(v7722)
  t321 = extract<15:8>(v7722)
  t322 = extract<63:56>(v7744)
  t323 = extract<55:48>(v7744)
  t324 = extract<47:40>(v7744)
  t325 = extract<39:32>(v7744)
  t326 = extract<31:24>(v7744)
  t327 = extract<23:16>(v7744)
  t328 = extract<15:8>(v7744)
  t329 = extract<63:56>(v7730)
  t330 = extract<55:48>(v7730)
  t331 = extract<47:40>(v7730)
  t332 = extract<39:32>(v7730)
  t333 = extract<31:24>(v7730)
  t334 = extract<23:16>(v7730)
  t335 = extract<15:8>(v7730)
  t336 = extract<63:56>(v7762)
  t337 = extract<55:48>(v7762)
  t338 = extract<47:40>(v7762)
  t339 = extract<39:32>(v7762)
  t340 = extract<31:24>(v7762)
  t341 = extract<23:16>(v7762)
  t342 = extract<15:8>(v7762)
  t343 = extract<63:56>(v7752)
  t344 = extract<55:48>(v7752)
  t345 = extract<47:40>(v7752)
  t346 = extract<39:32>(v7752)
  t347 = extract<31:24>(v7752)
  t348 = extract<23:16>(v7752)
  t349 = extract<15:8>(v7752)
  t350 = extract<63:56>(v7760)
  t351 = extract<55:48>(v7760)
  t352 = extract<47:40>(v7760)
  t353 = extract<39:32>(v7760)
  t354 = extract<31:24>(v7760)
  t355 = extract<23:16>(v7760)
  t356 = extract<15:8>(v7760)
  t357 = extract<63:56>(v7766)
  t358 = extract<55:48>(v7766)
  t359 = extract<47:40>(v7766)
  t360 = extract<39:32>(v7766)
  t361 = extract<31:24>(v7766)
  t362 = extract<23:16>(v7766)
  t363 = extract<15:8>(v7766)
  t364 = extract<63:56>(v7894)
  t365 = extract<55:48>(v7894)
  t366 = extract<47:40>(v7894)
  t367 = extract<39:32>(v7894)
  t368 = extract<31:24>(v7894)
  t369 = extract<23:16>(v7894)
  t370 = extract<15:8>(v7894)
  t371 = extract<63:56>(v7892)
  t372 = extract<55:48>(v7892)
  t373 = extract<47:40>(v7892)
  t374 = extract<39:32>(v7892)
  t375 = extract<31:24>(v7892)
  t376 = extract<23:16>(v7892)
  t377 = extract<15:8>(v7892)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1421a3fde: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142ae399e: mov rbp, rsp
    rbp = v2770;

    // 0x142ae39a8: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x142ae39b0: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x142ae39b9: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x142ae39c2: mov r11, qword ptr [r12 + 0x88]
    r11 = v2058;

    // 0x142ae39ce: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x142ae39d6: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x142ae3a0a: mov rsi, rbx
    rsi = v2844;

    // 0x142ae3a2d: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2390;

    // 0x142ae3a3d: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x142ae3a4c: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x142ae3a58: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x142ae3a60: mov r14, qword ptr [r12 + 0x158]
    r14 = v2059;

    // 0x142ae3a68: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x142ae3ae0: imul rdi, rax
    rdi = v3085;

    // 0x142ae3b11: sub rcx, r8
    rcx = t1;

    // 0x142ae3b1e: add r11, rcx
    r11 = t2;

    // 0x142ae3b32: add rcx, r11
    rcx = v3161;

    // 0x142ae3b7a: mov r11, r8
    r11 = v3250;

    // 0x142ae3b8d: mov r8, r14
    r8 = v2965;

    // 0x142ae3b90: shr r8, cl
    r8 = t3;

    // 0x142ae3ba0: sub rcx, r8
    rcx = t4;

    // 0x142ae3ba3: mov r9, r8
    r9 = v3290;

    // 0x142ae3bb7: add r8, rcx
    r8 = t5;

    // 0x142ae3bba: imul rdi, rax
    rdi = v3223;

    // 0x142ae3bbe: mov rcx, r11
    rcx = v3258;

    // 0x142ae3bd9: add r8, r9
    r8 = v3314;

    // 0x142ae3c0a: mov rdi, r15
    rdi = v2920;

    // 0x142ae3c13: imul rcx, rax
    rcx = v3424;

    // 0x142ae3c43: and r8d, r14d
    r8 = t6;

    // 0x142ae3c4d: mov rdi, r11
    rdi = v3258;

    // 0x142ae3c50: sub rdi, r8
    rdi = t7;

    // 0x142ae3c57: add rdi, r8
    rdi = v3522;

    // 0x142ae3c84: mov r8, r13
    r8 = v2879;

    // 0x142ae3c92: add r15, rcx
    r15 = v3582;

    // 0x142ae3ce7: imul r13, rdx
    r13 = v3726;

    // 0x142ae3d0b: imul rsi, rax
    rsi = v3765;

    // 0x142ae3d39: add r13, rdi
    r13 = v3820;

    // 0x142ae3d59: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2950;

    // 0x142ae3d72: mov rdi, r14
    rdi = v3868;

    // 0x142ae3d75: xor rdi, r12
    rdi = v3881;

    // 0x142ae3d7c: mov rcx, rdi
    rcx = v3892;

    // 0x142ae3d83: mov r8, rdi
    r8 = v3892;

    // 0x142ae3dab: mov r12, r14
    r12 = v3868;

    // 0x142ae3dae: xor r12, rdi
    r12 = v3942;

    // 0x142ae3db5: mov rcx, r12
    rcx = v3953;

    // 0x142ae3dbc: mov rbx, r12
    rbx = v3953;

    // 0x142ae3dda: mov r9, r14
    r9 = v3868;

    // 0x142ae3ddd: xor r9, rdi
    r9 = v4000;

    // 0x142ae3de4: mov rcx, r9
    rcx = v4011;

    // 0x142ae3deb: mov r12, r9
    r12 = v4011;

    // 0x142ae3e29: or rdi, rcx
    rdi = v4042;

    // 0x142ae3e3a: mov r11, r14
    r11 = v3868;

    // 0x142ae3e3d: xor r11, rdi
    r11 = v4101;

    // 0x142ae3e44: mov rcx, r11
    rcx = v4112;

    // 0x142ae3e4b: mov r9, r11
    r9 = v4112;

    // 0x142ae3e77: mov rdi, rcx
    rdi = v4173;

    // 0x142ae3e8e: imul rsi, rdi
    rsi = v3923;

    // 0x142ae3e95: imul rcx, qword ptr [rbp - 0x20]
    rcx = v4215;

    // 0x142ae3ecf: imul rdi, qword ptr [rbp - 0x18]
    rdi = v4259;

    // 0x142ae3f00: add rax, rsi
    rax = v4332;

    // 0x142ae3f14: mov r10, rdx
    r10 = v3866;

    // 0x142ae3f25: mov rbx, rax
    rbx = v4374;

    // 0x142ae3f28: mov rdx, rax
    rdx = v4374;

    // 0x142ae3f2b: xor rbx, rsi
    rbx = v4378;

    // 0x142ae3f32: mov rcx, rbx
    rcx = v4391;

    // 0x142ae3f39: mov rax, rbx
    rax = v4391;

    // 0x142ae3f4d: mov r9, rdx
    r9 = v4382;

    // 0x142ae3f50: xor r9, rdi
    r9 = v4420;

    // 0x142ae3f57: mov rcx, r9
    rcx = v4431;

    // 0x142ae3f5e: mov r11, r9
    r11 = v4431;

    // 0x142ae3f90: mov rdi, rdx
    rdi = v4382;

    // 0x142ae3f93: xor rdi, rsi
    rdi = v4499;

    // 0x142ae3f9a: mov rcx, rdi
    rcx = v4510;

    // 0x142ae3fa1: mov r9, rdi
    r9 = v4510;

    // 0x142ae3fcc: mov r9, rdx
    r9 = v4382;

    // 0x142ae3fd6: xor r9, rdi
    r9 = v4566;

    // 0x142ae3fdd: mov rcx, r9
    rcx = v4588;

    // 0x142ae3fe4: mov r11, r9
    r11 = v4588;

    // 0x142ae4019: mov rdi, rdx
    rdi = v4382;

    // 0x142ae401c: xor rdi, rsi
    rdi = v4660;

    // 0x142ae4023: mov rcx, rdi
    rcx = v4671;

    // 0x142ae402a: mov r9, rdi
    r9 = v4671;

    // 0x142ae4073: mov rdi, r10
    rdi = v4372;

    // 0x142ae4076: xor rdi, rdx
    rdi = v4759;

    // 0x142ae407d: mov rcx, rdi
    rcx = v4770;

    // 0x142ae4084: mov rax, rdi
    rax = v4770;

    // 0x142ae409b: mov r9, r10
    r9 = v4372;

    // 0x142ae409e: mov rbx, r10
    rbx = v4372;

    // 0x142ae40a1: xor r9, rdi
    r9 = v4806;

    // 0x142ae40a8: mov rcx, r9
    rcx = v4819;

    // 0x142ae40af: mov r11, r9
    r11 = v4819;

    // 0x142ae40c4: mov r10, qword ptr [rbp - 0x20]
    r10 = v3694;

    // 0x142ae40d8: sub rdx, rsi
    rdx = v4874;

    // 0x142ae40e9: imul rdx, rcx
    rdx = v4884;

    // 0x142ae410e: mov r9, rbx
    r9 = v4810;

    // 0x142ae4111: xor r9, rdi
    r9 = v4935;

    // 0x142ae4118: mov rcx, r9
    rcx = v4946;

    // 0x142ae411f: mov r11, r9
    r11 = v4946;

    // 0x142ae4154: mov r9, rbx
    r9 = v4810;

    // 0x142ae4157: xor r9, rdi
    r9 = v5019;

    // 0x142ae415e: mov rcx, r9
    rcx = v5030;

    // 0x142ae4165: mov r11, r9
    r11 = v5030;

    // 0x142ae4191: mov r12, rcx
    r12 = v5091;

    // 0x142ae419e: mov r9, rbx
    r9 = v4810;

    // 0x142ae41a1: xor r9, rdi
    r9 = v5100;

    // 0x142ae41a8: mov rcx, r9
    rcx = v5111;

    // 0x142ae41af: mov r11, r9
    r11 = v5111;

    // 0x142ae41d1: add rdx, rsi
    rdx = v4905;

    // 0x142ae41d4: mov rcx, r11
    rcx = v5169;

    // 0x142ae41f1: xor r14, rsi
    r14 = v5215;

    // 0x142ae41f8: mov rcx, r14
    rcx = v5224;

    // 0x142ae41ff: mov rdi, r14
    rdi = v5224;

    // 0x142ae4209: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4173;

    // 0x142ae4222: add rax, rdx
    rax = v5187;

    // 0x142ae4235: imul r10, rcx
    r10 = v5313;

    // 0x142ae4246: mov rsi, rbx
    rsi = v4810;

    // 0x142ae4249: xor rsi, rax
    rsi = v5333;

    // 0x142ae4250: mov rcx, rsi
    rcx = v5344;

    // 0x142ae4257: mov rdx, rsi
    rdx = v5344;

    // 0x142ae426e: mov r8, rbx
    r8 = v4810;

    // 0x142ae4271: xor r8, rdi
    r8 = v5380;

    // 0x142ae4278: mov rcx, r8
    rcx = v5391;

    // 0x142ae427f: mov rsi, r8
    rsi = v5391;

    // 0x142ae42a1: mov rdi, rbx
    rdi = v4810;

    // 0x142ae42a4: mov r11, rbx
    r11 = v4810;

    // 0x142ae42a7: xor rdi, rax
    rdi = v5442;

    // 0x142ae42ae: mov rcx, rdi
    rcx = v5455;

    // 0x142ae42b5: mov r8, rdi
    r8 = v5455;

    // 0x142ae42e3: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3064;

    // 0x142ae42e9: mov r9, qword ptr [rbp - 0x48]
    r9 = v2846;

    // 0x142ae4305: imul r15, rsi
    r15 = v5535;

    // 0x142ae4319: mov rdi, r11
    rdi = v5446;

    // 0x142ae431c: mov r14, r11
    r14 = v5446;

    // 0x142ae431f: xor rdi, rsi
    rdi = v5569;

    // 0x142ae4326: mov rcx, rdi
    rcx = v5582;

    // 0x142ae432d: mov r11, rdi
    r11 = v5582;

    // 0x142ae4341: mov r8, qword ptr [rbp - 0x30]
    r8 = v4344;

    // 0x142ae437c: mov rdi, r14
    rdi = v5573;

    // 0x142ae437f: xor rdi, rax
    rdi = v5674;

    // 0x142ae4386: mov rcx, rdi
    rcx = v5685;

    // 0x142ae438d: mov rsi, rdi
    rsi = v5685;

    // 0x142ae43b1: mov rbx, qword ptr [rbp - 0x60]
    rbx = v2818;

    // 0x142ae43b5: mov rdx, rbx
    rdx = v5750;

    // 0x142ae43b8: xor rdx, rax
    rdx = t8;

    // 0x142ae43bb: imul rdx, rax
    rdx = t9;

    // 0x142ae43bf: mov rcx, rdx
    rcx = v5761;

    // 0x142ae43c2: shr rcx, 0x3c
    rcx = t10;

    // 0x142ae43c6: mov r11, rdx
    r11 = v5761;

    // 0x142ae43c9: shr r11, 0x20
    r11 = t11;

    // 0x142ae43cd: shr r11, cl
    r11 = t12;

    // 0x142ae43dd: xor r11, rdx
    r11 = t13;

    // 0x142ae43e0: imul r11, rax
    r11 = t14;

    // 0x142ae43ee: mov rsi, rbx
    rsi = v5750;

    // 0x142ae43f1: xor rsi, rdx
    rsi = t15;

    // 0x142ae43f4: imul rsi, rdx
    rsi = t16;

    // 0x142ae43f8: mov rcx, rsi
    rcx = v5822;

    // 0x142ae43fb: shr rcx, 0x3c
    rcx = t17;

    // 0x142ae43ff: mov rax, rsi
    rax = v5822;

    // 0x142ae4402: shr rax, 0x20
    rax = t18;

    // 0x142ae4406: shr rax, cl
    rax = t19;

    // 0x142ae4409: xor rax, rsi
    rax = t20;

    // 0x142ae440c: imul rax, rdx
    rax = t21;

    // 0x142ae4410: xor rax, r11
    rax = t22;

    // 0x142ae441d: mov rsi, rbx
    rsi = v5750;

    // 0x142ae4420: xor rsi, rdx
    rsi = t23;

    // 0x142ae4423: imul rsi, rdx
    rsi = t24;

    // 0x142ae4427: mov rcx, rsi
    rcx = v5880;

    // 0x142ae442a: shr rcx, 0x3c
    rcx = t25;

    // 0x142ae442e: mov r14, rsi
    r14 = v5880;

    // 0x142ae4431: shr r14, 0x20
    r14 = t26;

    // 0x142ae4435: shr r14, cl
    r14 = t27;

    // 0x142ae4442: xor rcx, rax
    rcx = t28;

    // 0x142ae4445: xor r14, rsi
    r14 = t29;

    // 0x142ae4448: imul r14, rdx
    r14 = t30;

    // 0x142ae444c: xor r14, r11
    r14 = t31;

    // 0x142ae4459: xor rax, r14
    rax = t32;

    // 0x142ae445c: or rax, rcx
    rax = t33;

    // 0x142ae4469: mov rsi, rbx
    rsi = v5750;

    // 0x142ae446c: xor rsi, rdx
    rsi = t34;

    // 0x142ae446f: imul rsi, rdx
    rsi = t35;

    // 0x142ae4473: mov rcx, rsi
    rcx = v5963;

    // 0x142ae4476: shr rcx, 0x3c
    rcx = t36;

    // 0x142ae447a: mov r14, rsi
    r14 = v5963;

    // 0x142ae447d: shr r14, 0x20
    r14 = t37;

    // 0x142ae4481: shr r14, cl
    r14 = t38;

    // 0x142ae4484: xor r14, rsi
    r14 = t39;

    // 0x142ae4487: imul r14, rdx
    r14 = t40;

    // 0x142ae448b: xor r14, r11
    r14 = t41;

    // 0x142ae4498: xor rcx, r14
    rcx = t42;

    // 0x142ae44a3: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2879;

    // 0x142ae44ad: lea rsi, [r15 + r8]
    rsi = v5556;

    // 0x142ae44d0: or rcx, rax
    rcx = t43;

    // 0x142ae44d3: sete r9b
    r9 = t44;

    // 0x142ae44e1: xor rbx, rax
    rbx = t45;

    // 0x142ae44e4: imul rbx, rax
    rbx = t46;

    // 0x142ae44e8: mov rcx, rbx
    rcx = v6107;

    // 0x142ae44eb: shr rcx, 0x3c
    rcx = t47;

    // 0x142ae44ef: mov r13, rbx
    r13 = v6107;

    // 0x142ae44f2: shr r13, 0x20
    r13 = t48;

    // 0x142ae44f6: shr r13, cl
    r13 = t49;

    // 0x142ae44fc: xor r13, rbx
    r13 = t50;

    // 0x142ae44ff: imul r13, rax
    r13 = t51;

    // 0x142ae4503: xor r13, r11
    r13 = t52;

    // 0x142ae4506: sub r13, r10
    r13 = t53;

    // 0x142ae4509: sub r13, r15
    r13 = t54;

    // 0x142ae450c: sub r13, r8
    r13 = v6169;

    // 0x142ae450f: sub r13, rdx
    r13 = v6177;

    // 0x142ae451c: add rax, r13
    rax = t55;

    // 0x142ae4523: add rsi, rdx
    rsi = v6203;

    // 0x142ae452a: mov r13, r9
    r13 = v6136;

    // 0x142ae453a: add rsi, rax
    rsi = v6227;

    // 0x142ae453d: mov r14, rsi
    r14 = v6235;

    // 0x142ae4551: mov r10, qword ptr [rbp - 0x48]
    r10 = v2846;

    // 0x142ae4565: mov rax, qword ptr [rbp - 0x70]
    rax = v2805;

    // 0x142ae4569: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2831;

    // 0x142ae456d: sub rax, rsi
    rax = t56;

    // 0x142ae4570: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5140;

    // 0x142ae4578: mov rdx, rdi
    rdx = v6269;

    // 0x142ae457b: mov r15, rdi
    r15 = v6269;

    // 0x142ae4582: sub rdx, rsi
    rdx = t57;

    // 0x142ae4585: sub rdx, rcx
    rdx = v6310;

    // 0x142ae4588: mov r11, qword ptr [rbp - 0x40]
    r11 = v5255;

    // 0x142ae458c: imul rdx, r11
    rdx = v6318;

    // 0x142ae4590: add rdx, rcx
    rdx = v6328;

    // 0x142ae4593: sub rax, rdx
    rax = t58;

    // 0x142ae4596: lea rcx, [rdx + rsi]
    rcx = t59;

    // 0x142ae459a: neg rdx
    rdx = t60;

    // 0x142ae45aa: mov r9, rdx
    r9 = v6350;

    // 0x142ae45ad: sub rdx, rsi
    rdx = t61;

    // 0x142ae45b0: add rdx, r8
    rdx = t62;

    // 0x142ae45b3: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5543;

    // 0x142ae45b7: imul r9, rsi
    r9 = v6367;

    // 0x142ae45bb: add rcx, r9
    rcx = t63;

    // 0x142ae45be: sub rax, r9
    rax = t64;

    // 0x142ae45c1: sub rdx, r9
    rdx = t65;

    // 0x142ae45c4: mov r8, rax
    r8 = v6399;

    // 0x142ae45cb: sub rdx, r8
    rdx = v6407;

    // 0x142ae45d8: add r9, rdx
    r9 = t66;

    // 0x142ae45db: add rcx, r8
    rcx = v6391;

    // 0x142ae45de: sub rax, r8
    rax = v6399;

    // 0x142ae45e1: mov rdi, qword ptr [rbp - 0x30]
    rdi = v6065;

    // 0x142ae45e9: add rcx, r9
    rcx = v6439;

    // 0x142ae45ec: sub rax, r9
    rax = v6447;

    // 0x142ae45f3: add rax, rcx
    rax = v6461;

    // 0x142ae45f6: mov r9, qword ptr [rbp - 0x90]
    r9 = v2673;

    // 0x142ae461b: imul rbx, qword ptr [rbp - 0x10]
    rbx = v6522;

    // 0x142ae4620: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2920;

    // 0x142ae4627: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2818;

    // 0x142ae462b: sub rcx, rdx
    rcx = t67;

    // 0x142ae462e: add rcx, rax
    rcx = t68;

    // 0x142ae4631: mov rax, r15
    rax = v6297;

    // 0x142ae4634: sub rax, rdx
    rax = t69;

    // 0x142ae4637: mov r15, r11
    r15 = v6326;

    // 0x142ae463a: imul rax, r11
    rax = v6558;

    // 0x142ae463e: sub rcx, rax
    rcx = t70;

    // 0x142ae464b: add r8, rcx
    r8 = t71;

    // 0x142ae464e: mov r12, rsi
    r12 = v6385;

    // 0x142ae4651: imul r8, rsi
    r8 = v6582;

    // 0x142ae4655: add r8, rax
    r8 = t72;

    // 0x142ae4658: add rdx, r8
    rdx = t73;

    // 0x142ae465b: mov rax, rdx
    rax = v6604;

    // 0x142ae465e: mov rdx, r13
    rdx = v6223;

    // 0x142ae4665: mov rsi, r13
    rsi = v6223;

    // 0x142ae4668: or rsi, rdi
    rsi = v6455;

    // 0x142ae466b: or rsi, qword ptr [rbp - 0x18]
    rsi = v5667;

    // 0x142ae466f: neg r8
    r8 = t74;

    // 0x142ae4676: add r8, rax
    r8 = v6612;

    // 0x142ae4679: mov rdi, r9
    rdi = v6489;

    // 0x142ae46d9: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2805;

    // 0x142ae46dd: mov rax, qword ptr [rbp - 0x68]
    rax = v2831;

    // 0x142ae46e1: sub rax, rcx
    rax = t75;

    // 0x142ae46ec: or r10, rdx
    r10 = v6764;

    // 0x142ae46ef: imul r10, rax
    r10 = v6754;

    // 0x142ae46f3: add r10, rcx
    r10 = t76;

    // 0x142ae46fd: mov rax, qword ptr [rbp - 0xc8]
    rax = v2937;

    // 0x142ae4704: sub r8, rax
    r8 = t77;

    // 0x142ae4711: add r10, r8
    r10 = t78;

    // 0x142ae4714: imul r10, r15
    r10 = v6813;

    // 0x142ae4718: sub r13, rax
    r13 = t79;

    // 0x142ae471b: sub r13, r10
    r13 = t80;

    // 0x142ae4728: add r8, r13
    r8 = t81;

    // 0x142ae472b: imul r8, r12
    r8 = v6843;

    // 0x142ae472f: add r8, r10
    r8 = t82;

    // 0x142ae4732: add rax, r8
    rax = t83;

    // 0x142ae4735: neg r8
    r8 = t84;

    // 0x142ae473c: add r8, rax
    r8 = v6863;

    // 0x142ae4746: mov rdx, rdi
    rdx = v6663;

    // 0x142ae4749: mov r8, qword ptr [rbp - 0x50]
    r8 = v5140;

    // 0x142ae474d: or r8, qword ptr [rbp - 0x10]
    r8 = v4892;

    // 0x142ae4754: mov rdi, r15
    rdi = v6566;

    // 0x142ae4757: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2950;

    // 0x142ae475f: mov r10, r8
    r10 = v6924;

    // 0x142ae478a: mov r13, qword ptr [rbp - 0xa8]
    r13 = v3522;

    // 0x142ae4791: add r13, rax
    r13 = v6952;

    // 0x142ae4794: add rax, qword ptr [rbp - 0xb0]
    rax = v3258;

    // 0x142ae479b: add r13, r8
    r13 = v6954;

    // 0x142ae479e: imul r13, r12
    r13 = v6970;

    // 0x142ae47a2: sub rax, r13
    rax = t85;

    // 0x142ae47a5: add rax, r8
    rax = v6982;

    // 0x142ae47a8: sub r8, r13
    r8 = t86;

    // 0x142ae47ab: add r8, rcx
    r8 = v6998;

    // 0x142ae47ae: add r10, qword ptr [rbp - 0xa0]
    r10 = v4382;

    // 0x142ae47b5: add r10, r13
    r10 = v6978;

    // 0x142ae47b8: mov r13, r8
    r13 = v7006;

    // 0x142ae47c0: sub rax, r13
    rax = v6990;

    // 0x142ae47c3: sub r8, r13
    r8 = v7006;

    // 0x142ae47c6: add r10, r13
    r10 = v7022;

    // 0x142ae47c9: mov r15, qword ptr [rbp - 0x30]
    r15 = v6065;

    // 0x142ae47d1: sub r8, rax
    r8 = v7044;

    // 0x142ae47d4: add r10, rax
    r10 = v7052;

    // 0x142ae47dc: add r10, r8
    r10 = v7074;

    // 0x142ae47e6: mov r8, qword ptr [rbp - 0xb8]
    r8 = v2965;

    // 0x142ae47ed: mov rax, qword ptr [rbp - 0x80]
    rax = v6269;

    // 0x142ae47f1: sub rax, r8
    rax = t87;

    // 0x142ae47f4: mov r10, rdi
    r10 = v6920;

    // 0x142ae47f7: imul rax, rdi
    rax = v7109;

    // 0x142ae47fb: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3290;

    // 0x142ae4802: sub rcx, r8
    rcx = t88;

    // 0x142ae4805: sub rcx, rax
    rcx = t89;

    // 0x142ae4808: imul rcx, r12
    rcx = v7133;

    // 0x142ae480c: add rcx, rax
    rcx = t90;

    // 0x142ae480f: lea rax, [rcx + r8]
    rax = t91;

    // 0x142ae4813: neg rcx
    rcx = t92;

    // 0x142ae481a: add rcx, rax
    rcx = v7153;

    // 0x142ae4824: mov rcx, rdx
    rcx = v6902;

    // 0x142ae4827: mov rax, qword ptr [rbp - 0x38]
    rax = v6696;

    // 0x142ae482b: sub rax, r8
    rax = t93;

    // 0x142ae4838: add rdx, rax
    rdx = t94;

    // 0x142ae483b: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4892;

    // 0x142ae483f: imul rdx, rsi
    rdx = v7200;

    // 0x142ae4843: add rdx, r8
    rdx = t95;

    // 0x142ae4850: imul rsi, rax
    rsi = v7222;

    // 0x142ae486b: mov rsi, qword ptr [rbp - 0x50]
    rsi = v5140;

    // 0x142ae4873: mov r13, qword ptr [rbp - 0xd0]
    r13 = v2967;

    // 0x142ae487a: sub r13, rdx
    r13 = t96;

    // 0x142ae4881: sub r14, rdx
    r14 = t97;

    // 0x142ae4884: sub r14, rsi
    r14 = v7277;

    // 0x142ae4891: add rdi, r14
    rdi = t98;

    // 0x142ae4894: imul rdi, r10
    rdi = v7295;

    // 0x142ae4898: mov r12, r10
    r12 = v7117;

    // 0x142ae489b: sub r11, rdx
    r11 = t99;

    // 0x142ae489e: sub r11, rsi
    r11 = v7309;

    // 0x142ae48a1: sub r11, rdi
    r11 = t100;

    // 0x142ae48ae: add r8, r11
    r8 = t101;

    // 0x142ae48b1: lea r10, [rsi + rdi]
    r10 = v7303;

    // 0x142ae48b5: sub r13, r10
    r13 = t102;

    // 0x142ae48b8: add r10, rdx
    r10 = t103;

    // 0x142ae48bb: sub r9, rdx
    r9 = t104;

    // 0x142ae48be: sub r9, rsi
    r9 = v7361;

    // 0x142ae48c1: sub r9, rdi
    r9 = t105;

    // 0x142ae48c4: mov r11, qword ptr [rbp - 0x20]
    r11 = v5543;

    // 0x142ae48c8: imul r8, r11
    r8 = v7335;

    // 0x142ae48cc: add r10, r8
    r10 = t106;

    // 0x142ae48cf: mov rdi, r13
    rdi = v7345;

    // 0x142ae48d2: sub rdi, r8
    rdi = t107;

    // 0x142ae48d5: sub r9, r8
    r9 = t108;

    // 0x142ae48d8: mov rdx, rdi
    rdx = v7401;

    // 0x142ae48db: mov r8, qword ptr [rbp - 0x18]
    r8 = v5667;

    // 0x142ae48e3: sub r9, rdx
    r9 = v7409;

    // 0x142ae48f0: add rsi, r9
    rsi = t109;

    // 0x142ae48f3: add r10, rdx
    r10 = v7391;

    // 0x142ae48f6: sub rdi, rdx
    rdi = v7401;

    // 0x142ae48fd: add r10, rsi
    r10 = v7443;

    // 0x142ae4900: sub rdi, rsi
    rdi = v7451;

    // 0x142ae4903: mov r14, qword ptr [rbp - 0x28]
    r14 = v6223;

    // 0x142ae490b: add rdi, r10
    rdi = v7463;

    // 0x142ae490e: mov r10, rcx
    r10 = v7186;

    // 0x142ae4934: mov rdi, qword ptr [rbp - 0x10]
    rdi = v7224;

    // 0x142ae4938: sub rdi, rax
    rdi = v7535;

    // 0x142ae4948: imul rcx, r12
    rcx = v7547;

    // 0x142ae494c: mov rsi, r8
    rsi = v7419;

    // 0x142ae494f: or rsi, r11
    rsi = v7385;

    // 0x142ae4962: imul rdx, rsi
    rdx = v7578;

    // 0x142ae497a: sub rdi, rsi
    rdi = v7590;

    // 0x142ae4981: add rbx, rax
    rbx = v6530;

    // 0x142ae498a: add rbx, rsi
    rbx = v7640;

    // 0x142ae498d: add rbx, rdi
    rbx = v7648;

    // 0x142ae49a4: mov r12, r10
    r12 = v7493;

    // 0x142ae49ae: pop rbp
    rbp = v2057;

    // 0x14043ce8c: mov rsp, r12
    rsp = v7682;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6481;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6655;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6782;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6883;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7086;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7167;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7485;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401c07e9: mov rdi, r9
    rdi = v7740;

    // 0x1401c07ec: mov rsi, r8
    rsi = v7716;

    // 0x1401c07f4: mov r15, rcx
    r15 = v7710;

    // 0x1401c07fe: mov rbx, qword ptr [rsp + 0x158]
    rbx = v3173;

    // 0x1401c0824: mov r8, rbx
    r8 = v7911;

    // 0x1401c082b: mov r13, r8
    r13 = v7921;

    // 0x1401c0832: mov rcx, r8
    rcx = v7921;

    // 0x1401c0843: xor r13, rbx
    r13 = 0x8681c1b2370bded3;

    // 0x1401c0861: imul r14, rax
    r14 = 0x989680;

    // 0x1401c08b8: xor rbp, rax
    rbp = 0x6e0ef6515c7010d0;

    // 0x1401c08bb: mov r9, rcx
    r9 = v8003;

    // 0x1401c08c5: imul r12, r13
    r12 = 0xc7ac1462e6ef78ba;

    // 0x1401c08d3: mov r8, rbp
    r8 = v8038;

    // 0x14014ff78: mov rsi, r8
    rsi = v8075;

    // 0x14014ff7b: mov rax, rcx
    rax = v8054;

    // 0x14014ff88: mov r10, rsi
    r10 = v8145;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8153;

    // 0x14014ff96: mov rcx, r10
    rcx = v8153;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8021;

    // 0x14014ffaa: xor rbx, rsi
    rbx = 0x16e1723a0c476b42;

    // 0x14014ffb1: or rax, r9
    rax = v8047;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x140150006: mov rdx, rax
    rdx = v8209;

    // 0x140097d90: push rbx
    rsp = 0x7fff001fee70;

    // 0x140097d91: mov r9, rdx
    r9 = v8272;

    // 0x140097d94: mov rax, rcx
    rax = v8249;

    // 0x140097da1: mov r10, rcx
    r10 = v8249;

    // 0x140097da8: mov rsi, r10
    rsi = v8330;

    // 0x140097daf: mov rcx, r10
    rcx = v8330;

    // 0x140097db6: shr rsi, cl
    rsi = v8336;

    // 0x140097ddb: xor rcx, rax
    rcx = 0x1;

    // 0x140097df6: xor r11, rax
    r11 = 0x3;

    // 0x140097e11: xor rsi, rax
    rsi = 0x2;

    // 0x140097e14: mov r10, rcx
    r10 = v8385;

    // 0x140097e1c: mov rax, r10
    rax = v8422;

    // 0x140097e22: div r8
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t110;
    *(uint8_t*)0x7fff001fee4e = t111;
    *(uint8_t*)0x7fff001fee4d = t112;
    *(uint8_t*)0x7fff001fee4c = t113;
    *(uint8_t*)0x7fff001fee4b = t114;
    *(uint8_t*)0x7fff001fee4a = t115;
    *(uint8_t*)0x7fff001fee49 = t116;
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
    *(uint8_t*)0x7fff001fee77 = t117;
    *(uint8_t*)0x7fff001fee76 = t118;
    *(uint8_t*)0x7fff001fee75 = t119;
    *(uint8_t*)0x7fff001fee74 = t120;
    *(uint8_t*)0x7fff001fee73 = t121;
    *(uint8_t*)0x7fff001fee72 = t122;
    *(uint8_t*)0x7fff001fee71 = t123;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t124;
    *(uint8_t*)0x7fff001fee96 = t125;
    *(uint8_t*)0x7fff001fee95 = t126;
    *(uint8_t*)0x7fff001fee94 = t127;
    *(uint8_t*)0x7fff001fee93 = t128;
    *(uint8_t*)0x7fff001fee92 = t129;
    *(uint8_t*)0x7fff001fee91 = t130;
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
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t131;
    *(uint8_t*)0x7fff001feece = t132;
    *(uint8_t*)0x7fff001feecd = t133;
    *(uint8_t*)0x7fff001feecc = t134;
    *(uint8_t*)0x7fff001feecb = t135;
    *(uint8_t*)0x7fff001feeca = t136;
    *(uint8_t*)0x7fff001feec9 = t137;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t138;
    *(uint8_t*)0x7fff001fee26 = t139;
    *(uint8_t*)0x7fff001fee25 = t140;
    *(uint8_t*)0x7fff001fee24 = t141;
    *(uint8_t*)0x7fff001fee23 = t142;
    *(uint8_t*)0x7fff001fee22 = t143;
    *(uint8_t*)0x7fff001fee21 = t144;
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
    *(uint8_t*)0x7fff001fef2f = t145;
    *(uint8_t*)0x7fff001fef2e = t146;
    *(uint8_t*)0x7fff001fef2d = t147;
    *(uint8_t*)0x7fff001fef2c = t148;
    *(uint8_t*)0x7fff001fef2b = t149;
    *(uint8_t*)0x7fff001fef2a = t150;
    *(uint8_t*)0x7fff001fef29 = t151;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t152;
    *(uint8_t*)0x7fff001fef3e = t153;
    *(uint8_t*)0x7fff001fef3d = t154;
    *(uint8_t*)0x7fff001fef3c = t155;
    *(uint8_t*)0x7fff001fef3b = t156;
    *(uint8_t*)0x7fff001fef3a = t157;
    *(uint8_t*)0x7fff001fef39 = t158;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t159;
    *(uint8_t*)0x7fff001fef46 = t160;
    *(uint8_t*)0x7fff001fef45 = t161;
    *(uint8_t*)0x7fff001fef44 = t162;
    *(uint8_t*)0x7fff001fef43 = t163;
    *(uint8_t*)0x7fff001fef42 = t164;
    *(uint8_t*)0x7fff001fef41 = t165;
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
    *(uint8_t*)0x7fff001fef67 = t166;
    *(uint8_t*)0x7fff001fef66 = t167;
    *(uint8_t*)0x7fff001fef65 = t168;
    *(uint8_t*)0x7fff001fef64 = t169;
    *(uint8_t*)0x7fff001fef63 = t170;
    *(uint8_t*)0x7fff001fef62 = t171;
    *(uint8_t*)0x7fff001fef61 = t172;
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
    *(uint8_t*)0x7fff001fef97 = t173;
    *(uint8_t*)0x7fff001fef96 = t174;
    *(uint8_t*)0x7fff001fef95 = t175;
    *(uint8_t*)0x7fff001fef94 = t176;
    *(uint8_t*)0x7fff001fef93 = t177;
    *(uint8_t*)0x7fff001fef92 = t178;
    *(uint8_t*)0x7fff001fef91 = t179;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t180;
    *(uint8_t*)0x7fff001fef9e = t181;
    *(uint8_t*)0x7fff001fef9d = t182;
    *(uint8_t*)0x7fff001fef9c = t183;
    *(uint8_t*)0x7fff001fef9b = t184;
    *(uint8_t*)0x7fff001fef9a = t185;
    *(uint8_t*)0x7fff001fef99 = t186;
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
    *(uint8_t*)0x7fff001fefb7 = t187;
    *(uint8_t*)0x7fff001fefb6 = t188;
    *(uint8_t*)0x7fff001fefb5 = t189;
    *(uint8_t*)0x7fff001fefb4 = t190;
    *(uint8_t*)0x7fff001fefb3 = t191;
    *(uint8_t*)0x7fff001fefb2 = t192;
    *(uint8_t*)0x7fff001fefb1 = t193;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403b8a02: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1421a3fef: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1421a4000: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142ae399d: push rbp
    *(uint8_t*)0x7fff001fee37 = t166;
    *(uint8_t*)0x7fff001fee36 = t167;
    *(uint8_t*)0x7fff001fee35 = t168;
    *(uint8_t*)0x7fff001fee34 = t169;
    *(uint8_t*)0x7fff001fee33 = t170;
    *(uint8_t*)0x7fff001fee32 = t171;
    *(uint8_t*)0x7fff001fee31 = t172;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142ae39ac: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x74;
    *(uint8_t*)0x7fff001fedbe = 0xb1;
    *(uint8_t*)0x7fff001fedbd = 0xff;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x8e;
    *(uint8_t*)0x7fff001fedba = 0xe8;
    *(uint8_t*)0x7fff001fedb9 = 0xfa;
    *(uint64_t*)0x7fff001fedb8 = v2792;

    // 0x142ae39b5: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t194;
    *(uint8_t*)0x7fff001fedc6 = t195;
    *(uint8_t*)0x7fff001fedc5 = t196;
    *(uint8_t*)0x7fff001fedc4 = t197;
    *(uint8_t*)0x7fff001fedc3 = t198;
    *(uint8_t*)0x7fff001fedc2 = t199;
    *(uint8_t*)0x7fff001fedc1 = t200;
    *(uint64_t*)0x7fff001fedc0 = v2805;

    // 0x142ae39be: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t201;
    *(uint8_t*)0x7fff001fedd6 = t202;
    *(uint8_t*)0x7fff001fedd5 = t203;
    *(uint8_t*)0x7fff001fedd4 = t204;
    *(uint8_t*)0x7fff001fedd3 = t205;
    *(uint8_t*)0x7fff001fedd2 = t206;
    *(uint8_t*)0x7fff001fedd1 = t207;
    *(uint64_t*)0x7fff001fedd0 = v2818;

    // 0x142ae39ca: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = t208;
    *(uint8_t*)0x7fff001fedce = t209;
    *(uint8_t*)0x7fff001fedcd = t210;
    *(uint8_t*)0x7fff001fedcc = t211;
    *(uint8_t*)0x7fff001fedcb = t212;
    *(uint8_t*)0x7fff001fedca = t213;
    *(uint8_t*)0x7fff001fedc9 = t214;
    *(uint64_t*)0x7fff001fedc8 = v2831;

    // 0x142ae39e8: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xfb13994ea153e859;

    // 0x142ae39eb: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x142ae39fc: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xfb13994ea153e85a;

    // 0x142ae3a35: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v2920;

    // 0x142ae3a45: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t215;
    *(uint8_t*)0x7fff001fed6e = t216;
    *(uint8_t*)0x7fff001fed6d = t217;
    *(uint8_t*)0x7fff001fed6c = t218;
    *(uint8_t*)0x7fff001fed6b = t219;
    *(uint8_t*)0x7fff001fed6a = t220;
    *(uint8_t*)0x7fff001fed69 = t221;
    *(uint64_t*)0x7fff001fed68 = v2937;

    // 0x142ae3a54: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v2950;

    // 0x142ae3a70: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t222;
    *(uint8_t*)0x7fff001fed66 = t223;
    *(uint8_t*)0x7fff001fed65 = t224;
    *(uint8_t*)0x7fff001fed64 = t225;
    *(uint8_t*)0x7fff001fed63 = t226;
    *(uint8_t*)0x7fff001fed62 = t227;
    *(uint8_t*)0x7fff001fed61 = t228;
    *(uint64_t*)0x7fff001fed60 = v2967;

    // 0x142ae3a77: mov qword ptr [rdi + rdx], r11
    *(uint8_t*)0x7fff001fed5f = t208;
    *(uint8_t*)0x7fff001fed5e = t209;
    *(uint8_t*)0x7fff001fed5d = t210;
    *(uint8_t*)0x7fff001fed5c = t211;
    *(uint8_t*)0x7fff001fed5b = t212;
    *(uint8_t*)0x7fff001fed5a = t213;
    *(uint8_t*)0x7fff001fed59 = t214;
    *(uint64_t*)0x7fff001fed58 = v2831;

    // 0x142ae3a9c: mov qword ptr [r8 + rdx], r14
    *(uint8_t*)0x7fff001fed5f = t229;
    *(uint8_t*)0x7fff001fed5e = t230;
    *(uint8_t*)0x7fff001fed5d = t231;
    *(uint8_t*)0x7fff001fed5c = t232;
    *(uint8_t*)0x7fff001fed5b = t233;
    *(uint8_t*)0x7fff001fed5a = t234;
    *(uint8_t*)0x7fff001fed59 = t235;
    *(uint64_t*)0x7fff001fed58 = v2965;

    // 0x142ae3aaa: cmp r10, rdi
    *(bytes<0>*)<sym> = 0x49ebf9c380e6077;

    // 0x142ae3abd: cmp r10, rdi
    *(bytes<0>*)<sym> = 0x49ebf9c380e6078;

    // 0x142ae3b3c: mov qword ptr [r9 + rdi], rcx
    *(uint8_t*)0x7fff001ff03f = 0xc;
    *(uint8_t*)0x7fff001ff03e = 0x3c;
    *(uint8_t*)0x7fff001ff03d = 0xf7;
    *(uint8_t*)0x7fff001ff03c = 0xb1;
    *(uint8_t*)0x7fff001ff03b = 0x36;
    *(uint8_t*)0x7fff001ff03a = 0x9b;
    *(uint8_t*)0x7fff001ff039 = 0xd7;
    *(uint64_t*)0x7fff001ff038 = v3173;

    // 0x142ae3b86: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = t229;
    *(uint8_t*)0x7fff001fed7e = t230;
    *(uint8_t*)0x7fff001fed7d = t231;
    *(uint8_t*)0x7fff001fed7c = t232;
    *(uint8_t*)0x7fff001fed7b = t233;
    *(uint8_t*)0x7fff001fed7a = t234;
    *(uint8_t*)0x7fff001fed79 = t235;
    *(uint64_t*)0x7fff001fed78 = v2965;

    // 0x142ae3ba6: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t236;
    *(uint8_t*)0x7fff001fed76 = t237;
    *(uint8_t*)0x7fff001fed75 = t238;
    *(uint8_t*)0x7fff001fed74 = t239;
    *(uint8_t*)0x7fff001fed73 = t240;
    *(uint8_t*)0x7fff001fed72 = t241;
    *(uint8_t*)0x7fff001fed71 = t242;
    *(uint64_t*)0x7fff001fed70 = v3290;

    // 0x142ae3bc1: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0xf9;
    *(uint8_t*)0x7fff001fed86 = 0x24;
    *(uint8_t*)0x7fff001fed85 = 0x2b;
    *(uint8_t*)0x7fff001fed84 = 0xa2;
    *(uint8_t*)0x7fff001fed83 = 0x20;
    *(uint8_t*)0x7fff001fed82 = 0x37;
    *(uint8_t*)0x7fff001fed81 = 0xdf;
    *(uint64_t*)0x7fff001fed80 = v3258;

    // 0x142ae3bdc: mov qword ptr [rcx + rdi], r8
    *(uint8_t*)0x7fff001ff02f = t243;
    *(uint8_t*)0x7fff001ff02e = t244;
    *(uint8_t*)0x7fff001ff02d = t245;
    *(uint8_t*)0x7fff001ff02c = t246;
    *(uint8_t*)0x7fff001ff02b = t247;
    *(uint8_t*)0x7fff001ff02a = t248;
    *(uint8_t*)0x7fff001ff029 = t249;
    *(uint64_t*)0x7fff001ff028 = v3386;

    // 0x142ae3c17: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3064;

    // 0x142ae3c43: and r8d, r14d
    *(bytes<0>*)<sym> = t250;

    // 0x142ae3c46: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t251;
    *(uint8_t*)0x7fff001fed8e = t252;
    *(uint8_t*)0x7fff001fed8d = t253;
    *(uint8_t*)0x7fff001fed8c = t254;
    *(uint8_t*)0x7fff001fed8b = t255;
    *(uint8_t*)0x7fff001fed8a = t256;
    *(uint8_t*)0x7fff001fed89 = t257;
    *(uint64_t*)0x7fff001fed88 = v3522;

    // 0x142ae3c5a: mov qword ptr [rsi + rcx], rdi
    *(uint8_t*)0x7fff001ff037 = t258;
    *(uint8_t*)0x7fff001ff036 = t259;
    *(uint8_t*)0x7fff001ff035 = t260;
    *(uint8_t*)0x7fff001ff034 = t261;
    *(uint8_t*)0x7fff001ff033 = t255;
    *(uint8_t*)0x7fff001ff032 = t256;
    *(uint8_t*)0x7fff001ff031 = t257;
    *(uint64_t*)0x7fff001ff030 = v3554;

    // 0x142ae3c87: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v2879;

    // 0x142ae3ca4: mov dword ptr [rbp - 0x10], ecx
    *(uint32_t*)0x7fff001fee20 = 0x3e8;

    // 0x142ae3cc0: cmp r10, rsi
    *(bytes<0>*)<sym> = 0x799ee2fcbc8a119a;

    // 0x142ae3cc6: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3694;

    // 0x142ae3d61: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xee;
    *(uint64_t*)0x7fff001feda0 = v2673;

    // 0x142ae3e69: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ae3e7a: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4173;

    // 0x142ae3ea4: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0xe0;
    *(uint8_t*)0x7fff001fedee = 0xfa;
    *(uint8_t*)0x7fff001feded = 0x30;
    *(uint8_t*)0x7fff001fedec = 0x97;
    *(uint8_t*)0x7fff001fedeb = 0x8b;
    *(uint8_t*)0x7fff001fedea = 0x2b;
    *(uint8_t*)0x7fff001fede9 = 0x9c;
    *(uint64_t*)0x7fff001fede8 = v2846;

    // 0x142ae3f03: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4344;

    // 0x142ae3fcf: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4382;

    // 0x142ae4041: mov dword ptr [rcx + r15], edx
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x3;
    *(uint8_t*)0x7fff001ff020 = 0xe8;
    *(uint32_t*)0x7fff001ff020 = 0x3e8;

    // 0x142ae405b: cmp r9, rax
    *(bytes<0>*)<sym> = 0xc333100907d7d998;

    // 0x142ae40e5: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4892;

    // 0x142ae40fd: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x3705892800e5d96c;

    // 0x142ae4143: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xeab7488a8701e022;

    // 0x142ae4183: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x3a0f9eb21809962;

    // 0x142ae41bc: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5140;

    // 0x142ae41ca: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0xe7;
    *(uint8_t*)0x7fff001fed9e = 0x25;
    *(uint8_t*)0x7fff001fed9d = 0x9a;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0xb5;
    *(uint8_t*)0x7fff001fed9a = 0xe9;
    *(uint8_t*)0x7fff001fed99 = 0x3e;
    *(uint64_t*)0x7fff001fed98 = v5169;

    // 0x142ae4210: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5255;

    // 0x142ae4301: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5543;

    // 0x142ae4345: mov qword ptr [rcx + r13], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1c;
    *(uint8_t*)0x7fff001ff009 = 0x7;
    *(uint64_t*)0x7fff001ff008 = v5613;

    // 0x142ae435f: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xe9da13bff17a1775;

    // 0x142ae449b: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5667;

    // 0x142ae44c5: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6065;

    // 0x142ae4540: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0xa4;
    *(uint8_t*)0x7fff001fedae = 0x5e;
    *(uint8_t*)0x7fff001fedad = 0x4e;
    *(uint8_t*)0x7fff001fedac = 0xa6;
    *(uint8_t*)0x7fff001fedab = 0xfa;
    *(uint8_t*)0x7fff001fedaa = 0x77;
    *(uint8_t*)0x7fff001feda9 = 0xaa;
    *(uint64_t*)0x7fff001feda8 = v6235;

    // 0x142ae457e: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0xea;
    *(uint8_t*)0x7fff001fedb6 = 0x78;
    *(uint8_t*)0x7fff001fedb5 = 0x26;
    *(uint8_t*)0x7fff001fedb4 = 0x5e;
    *(uint8_t*)0x7fff001fedb3 = 0xc0;
    *(uint8_t*)0x7fff001fedb2 = 0x6d;
    *(uint8_t*)0x7fff001fedb1 = 0xf6;
    *(uint64_t*)0x7fff001fedb0 = v6269;

    // 0x142ae45fd: mov qword ptr [r9], r14
    *(uint8_t*)0x7fff001fee47 = 0xa4;
    *(uint8_t*)0x7fff001fee46 = 0x5e;
    *(uint8_t*)0x7fff001fee45 = 0x4e;
    *(uint8_t*)0x7fff001fee44 = 0xa6;
    *(uint8_t*)0x7fff001fee43 = 0xfa;
    *(uint8_t*)0x7fff001fee42 = 0x77;
    *(uint8_t*)0x7fff001fee41 = 0xaa;
    *(uint64_t*)0x7fff001fee40 = v6243;

    // 0x142ae4600: mov qword ptr [r9 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t262;
    *(uint8_t*)0x7fff001fee4e = t263;
    *(uint8_t*)0x7fff001fee4d = t264;
    *(uint8_t*)0x7fff001fee4c = t265;
    *(uint8_t*)0x7fff001fee4b = t266;
    *(uint8_t*)0x7fff001fee4a = t267;
    *(uint8_t*)0x7fff001fee49 = t268;
    *(uint64_t*)0x7fff001fee48 = v6481;

    // 0x142ae4661: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6223;

    // 0x142ae467c: mov qword ptr [r9 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t269;
    *(uint8_t*)0x7fff001fee76 = t270;
    *(uint8_t*)0x7fff001fee75 = t271;
    *(uint8_t*)0x7fff001fee74 = t272;
    *(uint8_t*)0x7fff001fee73 = t273;
    *(uint8_t*)0x7fff001fee72 = t274;
    *(uint8_t*)0x7fff001fee71 = t275;
    *(uint64_t*)0x7fff001fee70 = v6655;

    // 0x142ae46a7: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x56;
    *(uint8_t*)0x7fff001fedfe = 0x6f;
    *(uint8_t*)0x7fff001fedfd = 0xbe;
    *(uint8_t*)0x7fff001fedfc = 0xf6;
    *(uint8_t*)0x7fff001fedfb = 0xff;
    *(uint8_t*)0x7fff001fedfa = 0x8f;
    *(uint8_t*)0x7fff001fedf9 = 0xe6;
    *(uint64_t*)0x7fff001fedf8 = v6696;

    // 0x142ae46f6: mov qword ptr [rdi + 0x88], r10
    *(uint8_t*)0x7fff001feecf = t276;
    *(uint8_t*)0x7fff001feece = t277;
    *(uint8_t*)0x7fff001feecd = t278;
    *(uint8_t*)0x7fff001feecc = t279;
    *(uint8_t*)0x7fff001feecb = t280;
    *(uint8_t*)0x7fff001feeca = t281;
    *(uint8_t*)0x7fff001feec9 = t282;
    *(uint64_t*)0x7fff001feec8 = v6782;

    // 0x142ae473f: mov qword ptr [rdi + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t283;
    *(uint8_t*)0x7fff001fef2e = t284;
    *(uint8_t*)0x7fff001fef2d = t285;
    *(uint8_t*)0x7fff001fef2c = t286;
    *(uint8_t*)0x7fff001fef2b = t287;
    *(uint8_t*)0x7fff001fef2a = t288;
    *(uint8_t*)0x7fff001fef29 = t289;
    *(uint64_t*)0x7fff001fef28 = v6883;

    // 0x142ae47df: mov qword ptr [rdx + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = t290;
    *(uint8_t*)0x7fff001fef36 = t291;
    *(uint8_t*)0x7fff001fef35 = t292;
    *(uint8_t*)0x7fff001fef34 = t293;
    *(uint8_t*)0x7fff001fef33 = t255;
    *(uint8_t*)0x7fff001fef32 = t256;
    *(uint8_t*)0x7fff001fef31 = t257;
    *(uint64_t*)0x7fff001fef30 = v7086;

    // 0x142ae481d: mov qword ptr [rdx + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t294;
    *(uint8_t*)0x7fff001fef9e = t295;
    *(uint8_t*)0x7fff001fef9d = t296;
    *(uint8_t*)0x7fff001fef9c = t297;
    *(uint8_t*)0x7fff001fef9b = t298;
    *(uint8_t*)0x7fff001fef9a = t299;
    *(uint8_t*)0x7fff001fef99 = t300;
    *(uint64_t*)0x7fff001fef98 = v7167;

    // 0x142ae4854: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x70;
    *(uint8_t*)0x7fff001fee26 = 0xc6;
    *(uint8_t*)0x7fff001fee25 = 0x60;
    *(uint8_t*)0x7fff001fee24 = 0x55;
    *(uint8_t*)0x7fff001fee23 = 0xbf;
    *(uint8_t*)0x7fff001fee22 = 0xaa;
    *(uint8_t*)0x7fff001fee21 = 0x76;
    *(uint64_t*)0x7fff001fee20 = v7224;

    // 0x142ae4911: mov qword ptr [rcx + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t301;
    *(uint8_t*)0x7fff001fefb6 = t302;
    *(uint8_t*)0x7fff001fefb5 = t303;
    *(uint8_t*)0x7fff001fefb4 = t304;
    *(uint8_t*)0x7fff001fefb3 = t305;
    *(uint8_t*)0x7fff001fefb2 = t306;
    *(uint8_t*)0x7fff001fefb1 = t307;
    *(uint64_t*)0x7fff001fefb0 = v7485;

    // 0x142ae492d: mov qword ptr [r10 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7516;

    // 0x14043ce8f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0xce;
    *(uint64_t*)0x7fff001fee38 = 0x14043ce94;

    // 0x14043ce9c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0xce;
    *(uint64_t*)0x7fff001feff8 = 0x14043cea0;

    // 0x1401c07d6: push r15
    *(uint8_t*)0x7fff001feff7 = t308;
    *(uint8_t*)0x7fff001feff6 = t309;
    *(uint8_t*)0x7fff001feff5 = t310;
    *(uint8_t*)0x7fff001feff4 = t311;
    *(uint8_t*)0x7fff001feff3 = t312;
    *(uint8_t*)0x7fff001feff2 = t313;
    *(uint8_t*)0x7fff001feff1 = t314;
    *(uint64_t*)0x7fff001feff0 = v7746;

    // 0x1401c07d8: push r14
    *(uint8_t*)0x7fff001fefef = t315;
    *(uint8_t*)0x7fff001fefee = t316;
    *(uint8_t*)0x7fff001fefed = t317;
    *(uint8_t*)0x7fff001fefec = t318;
    *(uint8_t*)0x7fff001fefeb = t319;
    *(uint8_t*)0x7fff001fefea = t320;
    *(uint8_t*)0x7fff001fefe9 = t321;
    *(uint64_t*)0x7fff001fefe8 = v7722;

    // 0x1401c07da: push r13
    *(uint8_t*)0x7fff001fefe7 = t322;
    *(uint8_t*)0x7fff001fefe6 = t323;
    *(uint8_t*)0x7fff001fefe5 = t324;
    *(uint8_t*)0x7fff001fefe4 = t325;
    *(uint8_t*)0x7fff001fefe3 = t326;
    *(uint8_t*)0x7fff001fefe2 = t327;
    *(uint8_t*)0x7fff001fefe1 = t328;
    *(uint64_t*)0x7fff001fefe0 = v7744;

    // 0x1401c07dc: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7720;

    // 0x1401c07de: push rsi
    *(uint8_t*)0x7fff001fefd7 = t329;
    *(uint8_t*)0x7fff001fefd6 = t330;
    *(uint8_t*)0x7fff001fefd5 = t331;
    *(uint8_t*)0x7fff001fefd4 = t332;
    *(uint8_t*)0x7fff001fefd3 = t333;
    *(uint8_t*)0x7fff001fefd2 = t334;
    *(uint8_t*)0x7fff001fefd1 = t335;
    *(uint64_t*)0x7fff001fefd0 = v7730;

    // 0x1401c07df: push rdi
    *(uint8_t*)0x7fff001fefcf = t336;
    *(uint8_t*)0x7fff001fefce = t337;
    *(uint8_t*)0x7fff001fefcd = t338;
    *(uint8_t*)0x7fff001fefcc = t339;
    *(uint8_t*)0x7fff001fefcb = t340;
    *(uint8_t*)0x7fff001fefca = t341;
    *(uint8_t*)0x7fff001fefc9 = t342;
    *(uint64_t*)0x7fff001fefc8 = v7762;

    // 0x1401c07e0: push rbp
    *(uint8_t*)0x7fff001fefc7 = t343;
    *(uint8_t*)0x7fff001fefc6 = t344;
    *(uint8_t*)0x7fff001fefc5 = t345;
    *(uint8_t*)0x7fff001fefc4 = t346;
    *(uint8_t*)0x7fff001fefc3 = t347;
    *(uint8_t*)0x7fff001fefc2 = t348;
    *(uint8_t*)0x7fff001fefc1 = t349;
    *(uint64_t*)0x7fff001fefc0 = v7752;

    // 0x1401c07e1: push rbx
    *(uint8_t*)0x7fff001fefbf = t350;
    *(uint8_t*)0x7fff001fefbe = t351;
    *(uint8_t*)0x7fff001fefbd = t352;
    *(uint8_t*)0x7fff001fefbc = t353;
    *(uint8_t*)0x7fff001fefbb = t354;
    *(uint8_t*)0x7fff001fefba = t355;
    *(uint8_t*)0x7fff001fefb9 = t356;
    *(uint64_t*)0x7fff001fefb8 = v7760;

    // 0x1401c07ef: mov qword ptr [rsp + 0x30], rdx
    *(uint8_t*)0x7fff001fef17 = t357;
    *(uint8_t*)0x7fff001fef16 = t358;
    *(uint8_t*)0x7fff001fef15 = t359;
    *(uint8_t*)0x7fff001fef14 = t360;
    *(uint8_t*)0x7fff001fef13 = t361;
    *(uint8_t*)0x7fff001fef12 = t362;
    *(uint8_t*)0x7fff001fef11 = t363;
    *(uint64_t*)0x7fff001fef10 = v7766;

    // 0x1401c08d6: call rax
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x1;
    *(uint8_t*)0x7fff001feedb = 0x40;
    *(uint8_t*)0x7fff001feeda = 0x1c;
    *(uint8_t*)0x7fff001feed9 = 0x8;
    *(uint64_t*)0x7fff001feed8 = 0x1401c08d8;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x98;
    *(uint8_t*)0x7fff001feed1 = 0x96;
    *(uint64_t*)0x7fff001feed0 = v7983;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001feecf = t364;
    *(uint8_t*)0x7fff001feece = t365;
    *(uint8_t*)0x7fff001feecd = t366;
    *(uint8_t*)0x7fff001feecc = t367;
    *(uint8_t*)0x7fff001feecb = t368;
    *(uint8_t*)0x7fff001feeca = t369;
    *(uint8_t*)0x7fff001feec9 = t370;
    *(uint64_t*)0x7fff001feec8 = v7894;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001feec7 = t371;
    *(uint8_t*)0x7fff001feec6 = t372;
    *(uint8_t*)0x7fff001feec5 = t373;
    *(uint8_t*)0x7fff001feec4 = t374;
    *(uint8_t*)0x7fff001feec3 = t375;
    *(uint8_t*)0x7fff001feec2 = t376;
    *(uint8_t*)0x7fff001feec1 = t377;
    *(uint64_t*)0x7fff001feec0 = v7892;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001feebf = 0xc;
    *(uint8_t*)0x7fff001feebe = 0x3c;
    *(uint8_t*)0x7fff001feebd = 0xf7;
    *(uint8_t*)0x7fff001feebc = 0xb1;
    *(uint8_t*)0x7fff001feebb = 0x36;
    *(uint8_t*)0x7fff001feeba = 0x9b;
    *(uint8_t*)0x7fff001feeb9 = 0xd7;
    *(uint64_t*)0x7fff001feeb8 = v7911;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0x15;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001fee87 = 0x6e;
    *(uint8_t*)0x7fff001fee86 = 0xe;
    *(uint8_t*)0x7fff001fee85 = 0xf6;
    *(uint8_t*)0x7fff001fee84 = 0x51;
    *(uint8_t*)0x7fff001fee83 = 0x5c;
    *(uint8_t*)0x7fff001fee82 = 0x70;
    *(uint8_t*)0x7fff001fee81 = 0x10;
    *(uint64_t*)0x7fff001fee80 = v8145;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v8182;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001fee77 = 0x16;
    *(uint8_t*)0x7fff001fee76 = 0xe1;
    *(uint8_t*)0x7fff001fee75 = 0x72;
    *(uint8_t*)0x7fff001fee74 = 0x3a;
    *(uint8_t*)0x7fff001fee73 = 0xc;
    *(uint8_t*)0x7fff001fee72 = 0x47;
    *(uint8_t*)0x7fff001fee71 = 0x6b;
    *(uint64_t*)0x7fff001fee70 = v8195;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = 0x1;
```
