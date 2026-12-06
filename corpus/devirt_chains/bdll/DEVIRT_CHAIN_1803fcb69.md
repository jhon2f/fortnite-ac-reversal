# Devirtualized pseudocode — chain bdll_1803fcb69

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803fcb69` |
| seed | `0x6184894c54aae368` |
| insns_emulated | `967` |
| expected_insns | `875` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 856 |
| raw mem_writes | 1168 |
| stmts after lifting | 2024 |
| constant-only writes before fold | 1267 |
| constant-only writes after fold  | 1267 |
| byte-stores coalesced | 116 |
| stmts killed by DCE | 589 |
| CSE duplicate RHS avoided | 7 |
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
    t1 = (v2818 - v2833)
    t2 = (v2907 + v2888)
    t3 = (v2928 + v2888)
    t4 = (v2949 + v2888)
    t5 = concat(extract<63:8>(v2247), 0x1)
    t6 = (v3356 - v2833)
    t7 = (v3087 - v2833)
    t8 = (v3847 + v3820)
    t9 = (v3923 + v3854)
   t10 = (v4335 ^ v4331)
   t11 = (v4337 * v4331)
   t12 = (v4348 >> 0x3c)
   t13 = (v4357 >> 0x20)
   t14 = (v4359 >> (zext<64>(extract<7:0>(v4350)) & 0x3f))
   t15 = (v4366 ^ v4344)
   t16 = (v4382 ^ v4380)
   t17 = (v4386 * v4380)
   t18 = (v4397 >> 0x3c)
   t19 = (v4406 >> 0x20)
   t20 = (v4408 >> (zext<64>(extract<7:0>(v4399)) & 0x3f))
   t21 = (v4373 * v4331)
   t22 = (v4415 ^ v4393)
   t23 = (v4426 * v4380)
   t24 = (v4422 ^ v4433)
   t25 = (v4506 ^ v4499)
   t26 = concat(0x0, ((v4520 == 0) ? 0x1 : 0x0))
   t27 = (v4537 ^ v4535)
   t28 = (v4539 * v4535)
   t29 = (v4550 >> 0x3c)
   t30 = (v4559 >> 0x20)
   t31 = (v4561 >> (zext<64>(extract<7:0>(v4552)) & 0x3f))
   t32 = (v4568 ^ v4546)
   t33 = (v4575 * v4535)
   t34 = (v4582 ^ v4433)
   t35 = (v4593 ^ v4586)
   t36 = concat(0x0, ((v4607 == 0) ? 0x1 : 0x0))
   t37 = (v4624 ^ v4622)
   t38 = (v4628 * v4622)
   t39 = (v4639 >> 0x3c)
   t40 = (v4648 >> 0x20)
   t41 = (v4650 >> (zext<64>(extract<7:0>(v4641)) & 0x3f))
   t42 = (v4657 ^ v4635)
   t43 = (v4664 * v4622)
   t44 = (v4671 ^ v4433)
   t45 = (v4682 ^ v4675)
   t46 = concat(0x0, ((v4696 == 0) ? 0x1 : 0x0))
   t47 = (v4602 | v4515)
   t48 = (v4711 | v4691)
   t49 = concat(0x0, ((v4730 == 1) ? 0x1 : 0x0))
   t50 = (v4738 ^ v4736)
   t51 = (v4740 * v4736)
   t52 = (v4751 >> 0x3c)
   t53 = (v4760 >> 0x20)
   t54 = (v4762 >> (zext<64>(extract<7:0>(v4753)) & 0x3f))
   t55 = (v4769 ^ v4747)
   t56 = (v4794 * v4736)
   t57 = (v4801 ^ v4433)
   t58 = (v4841 + v4833)
   t59 = (v5783 - v5785)
   t60 = (v5853 - v5845)
   t61 = (v5619 - v6098)
   t62 = (v6219 - v6201)
   t63 = (v6221 - v6192)
   t64 = (v6237 + v6229)
   t65 = (v6247 - v6249)
   t66 = (v6290 + v6211)
   t67 = (v6211 - v6249)
   t68 = -(v6422)
   t69 = (v6438 * v6422)
   t70 = (v6440 - v6434)
   t71 = (v6456 + v6422)
   t72 = -(v6456)
   t73 = (v6474 - v6422)
   t74 = (v6476 + v6503)
   t75 = (v6476 + v3337)
   t76 = (v6592 - v6201)
   t77 = (v6594 - v6486)
   t78 = (v6612 + v6610)
   t79 = (v6622 + v6503)
   t80 = (v6645 | v4609)
   t81 = (v6647 | v4522)
   t82 = (v6654 | v6661)
   t83 = (v6691 * v6684)
   t84 = (v6697 + v6693)
   t85 = (v6699 * v6201)
   t86 = (v7043 | v4609)
   t87 = (v7050 | v4522)
   t88 = (v7064 | v3400)
   t89 = (v7157 + v4805)
   t90 = (v7406 * v7404)
   t91 = (v7412 >> 0x20)
   t92 = (v7421 >> 0x3c)
   t93 = (v7414 >> (zext<64>(extract<7:0>(v7423)) & 0x3f))
   t94 = (v7430 ^ v7408)
   t95 = (v7437 * v7404)
   t96 = (v7444 ^ v7402)
   t97 = (v7455 * v7448)
   t98 = (v7461 ^ v7457)
   t99 = (v7448 * v7478)
  t100 = (v7484 ^ v7480)
  t101 = (v7503 * v7400)
  t102 = extract<127:64>((zext<?>(v7503) * zext<?>(v7400)))
  t103 = extract<63:0>(bvudiv(concat(v7506, v7505), zext<?>(v7292)))
  t104 = extract<63:0>(bvurem(concat(v7506, v7505), zext<?>(v7292)))
  t105 = extract<63:56>(v2059)
  t106 = extract<55:48>(v2059)
  t107 = extract<47:40>(v2059)
  t108 = extract<39:32>(v2059)
  t109 = extract<31:24>(v2059)
  t110 = extract<23:16>(v2059)
  t111 = extract<15:8>(v2059)
  t112 = extract<63:56>(v2050)
  t113 = extract<55:48>(v2050)
  t114 = extract<47:40>(v2050)
  t115 = extract<39:32>(v2050)
  t116 = extract<31:24>(v2050)
  t117 = extract<23:16>(v2050)
  t118 = extract<15:8>(v2050)
  t119 = extract<63:56>(v2056)
  t120 = extract<55:48>(v2056)
  t121 = extract<47:40>(v2056)
  t122 = extract<39:32>(v2056)
  t123 = extract<31:24>(v2056)
  t124 = extract<23:16>(v2056)
  t125 = extract<15:8>(v2056)
  t126 = extract<63:56>(v2048)
  t127 = extract<55:48>(v2048)
  t128 = extract<47:40>(v2048)
  t129 = extract<39:32>(v2048)
  t130 = extract<31:24>(v2048)
  t131 = extract<23:16>(v2048)
  t132 = extract<15:8>(v2048)
  t133 = extract<63:56>(v2049)
  t134 = extract<55:48>(v2049)
  t135 = extract<47:40>(v2049)
  t136 = extract<39:32>(v2049)
  t137 = extract<31:24>(v2049)
  t138 = extract<23:16>(v2049)
  t139 = extract<15:8>(v2049)
  t140 = extract<63:56>(v2055)
  t141 = extract<55:48>(v2055)
  t142 = extract<47:40>(v2055)
  t143 = extract<39:32>(v2055)
  t144 = extract<31:24>(v2055)
  t145 = extract<23:16>(v2055)
  t146 = extract<15:8>(v2055)
  t147 = extract<63:56>(v2054)
  t148 = extract<55:48>(v2054)
  t149 = extract<47:40>(v2054)
  t150 = extract<39:32>(v2054)
  t151 = extract<31:24>(v2054)
  t152 = extract<23:16>(v2054)
  t153 = extract<15:8>(v2054)
  t154 = extract<63:56>(v2051)
  t155 = extract<55:48>(v2051)
  t156 = extract<47:40>(v2051)
  t157 = extract<39:32>(v2051)
  t158 = extract<31:24>(v2051)
  t159 = extract<23:16>(v2051)
  t160 = extract<15:8>(v2051)
  t161 = extract<63:56>(v2247)
  t162 = extract<55:48>(v2247)
  t163 = extract<47:40>(v2247)
  t164 = extract<39:32>(v2247)
  t165 = extract<31:24>(v2247)
  t166 = extract<23:16>(v2247)
  t167 = extract<15:8>(v2247)
  t168 = extract<63:56>(v2058)
  t169 = extract<55:48>(v2058)
  t170 = extract<47:40>(v2058)
  t171 = extract<39:32>(v2058)
  t172 = extract<31:24>(v2058)
  t173 = extract<23:16>(v2058)
  t174 = extract<15:8>(v2058)
  t175 = extract<63:56>(v2053)
  t176 = extract<55:48>(v2053)
  t177 = extract<47:40>(v2053)
  t178 = extract<39:32>(v2053)
  t179 = extract<31:24>(v2053)
  t180 = extract<23:16>(v2053)
  t181 = extract<15:8>(v2053)
  t182 = extract<63:56>(v2057)
  t183 = extract<55:48>(v2057)
  t184 = extract<47:40>(v2057)
  t185 = extract<39:32>(v2057)
  t186 = extract<31:24>(v2057)
  t187 = extract<23:16>(v2057)
  t188 = extract<15:8>(v2057)
  t189 = extract<63:56>(v2805)
  t190 = extract<55:48>(v2805)
  t191 = extract<47:40>(v2805)
  t192 = extract<39:32>(v2805)
  t193 = extract<31:24>(v2805)
  t194 = extract<23:16>(v2805)
  t195 = extract<15:8>(v2805)
  t196 = extract<63:56>(v2818)
  t197 = extract<55:48>(v2818)
  t198 = extract<47:40>(v2818)
  t199 = extract<39:32>(v2818)
  t200 = extract<31:24>(v2818)
  t201 = extract<23:16>(v2818)
  t202 = extract<15:8>(v2818)
  t203 = extract<63:56>(v2909)
  t204 = extract<55:48>(v2909)
  t205 = extract<47:40>(v2909)
  t206 = extract<39:32>(v2909)
  t207 = extract<31:24>(v2909)
  t208 = extract<23:16>(v2909)
  t209 = extract<15:8>(v2909)
  t210 = extract<63:56>(v2930)
  t211 = extract<55:48>(v2930)
  t212 = extract<47:40>(v2930)
  t213 = extract<39:32>(v2930)
  t214 = extract<31:24>(v2930)
  t215 = extract<23:16>(v2930)
  t216 = extract<15:8>(v2930)
  t217 = extract<63:56>(v2951)
  t218 = extract<55:48>(v2951)
  t219 = extract<47:40>(v2951)
  t220 = extract<39:32>(v2951)
  t221 = extract<31:24>(v2951)
  t222 = extract<23:16>(v2951)
  t223 = extract<15:8>(v2951)
  t224 = extract<63:56>(v2983)
  t225 = extract<55:48>(v2983)
  t226 = extract<47:40>(v2983)
  t227 = extract<39:32>(v2983)
  t228 = extract<31:24>(v2983)
  t229 = extract<23:16>(v2983)
  t230 = extract<15:8>(v2983)
  t231 = extract<63:56>(v2996)
  t232 = extract<55:48>(v2996)
  t233 = extract<47:40>(v2996)
  t234 = extract<39:32>(v2996)
  t235 = extract<31:24>(v2996)
  t236 = extract<23:16>(v2996)
  t237 = extract<15:8>(v2996)
  t238 = extract<63:56>(v3009)
  t239 = extract<55:48>(v3009)
  t240 = extract<47:40>(v3009)
  t241 = extract<39:32>(v3009)
  t242 = extract<31:24>(v3009)
  t243 = extract<23:16>(v3009)
  t244 = extract<15:8>(v3009)
  t245 = extract<63:56>(v3022)
  t246 = extract<55:48>(v3022)
  t247 = extract<47:40>(v3022)
  t248 = extract<39:32>(v3022)
  t249 = extract<31:24>(v3022)
  t250 = extract<23:16>(v3022)
  t251 = extract<15:8>(v3022)
  t252 = extract<63:56>(v3061)
  t253 = extract<55:48>(v3061)
  t254 = extract<47:40>(v3061)
  t255 = extract<39:32>(v3061)
  t256 = extract<31:24>(v3061)
  t257 = extract<23:16>(v3061)
  t258 = extract<15:8>(v3061)
  t259 = extract<63:56>(v4805)
  t260 = extract<55:48>(v4805)
  t261 = extract<47:40>(v4805)
  t262 = extract<39:32>(v4805)
  t263 = extract<31:24>(v4805)
  t264 = extract<23:16>(v4805)
  t265 = extract<15:8>(v4805)
  t266 = extract<63:56>(v6138)
  t267 = extract<55:48>(v6138)
  t268 = extract<47:40>(v6138)
  t269 = extract<39:32>(v6138)
  t270 = extract<31:24>(v6138)
  t271 = extract<23:16>(v6138)
  t272 = extract<15:8>(v6138)
  t273 = extract<63:56>(v6378)
  t274 = extract<55:48>(v6378)
  t275 = extract<47:40>(v6378)
  t276 = extract<39:32>(v6378)
  t277 = extract<31:24>(v6378)
  t278 = extract<23:16>(v6378)
  t279 = extract<15:8>(v6378)
  t280 = extract<63:56>(v6573)
  t281 = extract<55:48>(v6573)
  t282 = extract<47:40>(v6573)
  t283 = extract<39:32>(v6573)
  t284 = extract<31:24>(v6573)
  t285 = extract<23:16>(v6573)
  t286 = extract<15:8>(v6573)
  t287 = extract<63:56>(v6626)
  t288 = extract<55:48>(v6626)
  t289 = extract<47:40>(v6626)
  t290 = extract<39:32>(v6626)
  t291 = extract<31:24>(v6626)
  t292 = extract<23:16>(v6626)
  t293 = extract<15:8>(v6626)
  t294 = extract<63:56>(v6707)
  t295 = extract<55:48>(v6707)
  t296 = extract<47:40>(v6707)
  t297 = extract<39:32>(v6707)
  t298 = extract<31:24>(v6707)
  t299 = extract<23:16>(v6707)
  t300 = extract<15:8>(v6707)
  t301 = extract<63:56>(v6294)
  t302 = extract<55:48>(v6294)
  t303 = extract<47:40>(v6294)
  t304 = extract<39:32>(v6294)
  t305 = extract<31:24>(v6294)
  t306 = extract<23:16>(v6294)
  t307 = extract<15:8>(v6294)
  t308 = extract<63:56>(v7165)
  t309 = extract<55:48>(v7165)
  t310 = extract<47:40>(v7165)
  t311 = extract<39:32>(v7165)
  t312 = extract<31:24>(v7165)
  t313 = extract<23:16>(v7165)
  t314 = extract<15:8>(v7165)
  t315 = extract<63:56>(v7286)
  t316 = extract<55:48>(v7286)
  t317 = extract<47:40>(v7286)
  t318 = extract<39:32>(v7286)
  t319 = extract<31:24>(v7286)
  t320 = extract<23:16>(v7286)
  t321 = extract<15:8>(v7286)
  t322 = extract<63:56>(v7320)
  t323 = extract<55:48>(v7320)
  t324 = extract<47:40>(v7320)
  t325 = extract<39:32>(v7320)
  t326 = extract<31:24>(v7320)
  t327 = extract<23:16>(v7320)
  t328 = extract<15:8>(v7320)
  t329 = (v7314 & v7463)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18011e96d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1815f5400: mov rbp, rsp
    rbp = v2770;

    // 0x1815f540a: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1815f5415: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1815f541e: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x1815f542d: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x1815f543c: sub rcx, r14
    rcx = t1;

    // 0x1815f547c: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x1815f5484: add rax, rdx
    rax = t2;

    // 0x1815f548e: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1815f5493: add rax, rdx
    rax = t3;

    // 0x1815f549d: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x1815f54a5: add rax, rdx
    rax = t4;

    // 0x1815f54b6: mov r9, qword ptr [r12 + 0x50]
    r9 = v2234;

    // 0x1815f54bb: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x1815f54c7: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x1815f54d6: mov r15, qword ptr [r12 + 0xa0]
    r15 = v2055;

    // 0x1815f54e5: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x1815f54f1: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x1815f550c: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x1815f551b: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x1815f5527: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x1815f553c: mov rdi, rdx
    rdi = v3089;

    // 0x1815f554e: mov r8, rdi
    r8 = v3126;

    // 0x1815f5555: or rcx, r8
    rcx = v3093;

    // 0x1815f5562: sete bl
    rbx = t5;

    // 0x1815f5583: add rdx, rcx
    rdx = v3199;

    // 0x1815f55c5: mov rbx, rdx
    rbx = v3268;

    // 0x1815f55dc: mov rdx, r9
    rdx = v2981;

    // 0x1815f5613: mov rcx, r15
    rcx = v3009;

    // 0x1815f5616: sub rcx, r14
    rcx = t6;

    // 0x1815f56ad: add rcx, rdi
    rcx = v3376;

    // 0x1815f56e1: sub rsi, rdi
    rsi = v3582;

    // 0x1815f56f4: add rcx, rdi
    rcx = v3608;

    // 0x1815f56fb: add rcx, r8
    rcx = v3616;

    // 0x1815f570b: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3074;

    // 0x1815f570f: sub rsi, rdx
    rsi = v3638;

    // 0x1815f5723: add rdi, rdx
    rdi = v3645;

    // 0x1815f5762: mov rsi, r14
    rsi = v2833;

    // 0x1815f576f: sub rsi, rdi
    rsi = v3732;

    // 0x1815f5785: add rcx, rdi
    rcx = v3777;

    // 0x1815f578c: add rcx, r8
    rcx = v3785;

    // 0x1815f57a3: sub rax, r14
    rax = t7;

    // 0x1815f57a6: mov rcx, r13
    rcx = v2860;

    // 0x1815f57be: add rsi, rax
    rsi = t8;

    // 0x1815f57c1: mov rax, qword ptr [rbp - 0x40]
    rax = v2888;

    // 0x1815f57d7: mov r8, rdx
    r8 = v3645;

    // 0x1815f57da: xor r8, rax
    r8 = v3883;

    // 0x1815f57e1: mov rcx, r8
    rcx = v3894;

    // 0x1815f57e8: mov rdi, r8
    rdi = v3894;

    // 0x1815f57fc: add rcx, rsi
    rcx = t9;

    // 0x1815f57ff: mov r10, rcx
    r10 = v3925;

    // 0x1815f5813: mov rsi, rdx
    rsi = v3645;

    // 0x1815f5816: xor rsi, rax
    rsi = v3946;

    // 0x1815f581d: mov rcx, rsi
    rcx = v3957;

    // 0x1815f5824: mov r8, rsi
    r8 = v3957;

    // 0x1815f582b: shr r8, cl
    r8 = v3972;

    // 0x1815f584f: mov r8, rdx
    r8 = v3645;

    // 0x1815f5852: xor r8, rsi
    r8 = v4014;

    // 0x1815f5859: mov rcx, r8
    rcx = v4025;

    // 0x1815f5860: mov r9, r8
    r9 = v4025;

    // 0x1815f5867: shr r9, cl
    r9 = v4040;

    // 0x1815f589f: mov r9, rdx
    r9 = v3645;

    // 0x1815f58a2: xor r9, rsi
    r9 = v4116;

    // 0x1815f58a9: mov rcx, r9
    rcx = v4127;

    // 0x1815f58b0: mov r10, r9
    r10 = v4127;

    // 0x1815f58f1: mov r9, rdx
    r9 = v3645;

    // 0x1815f58f4: xor r9, r8
    r9 = v4219;

    // 0x1815f58fb: mov rcx, r9
    rcx = v4230;

    // 0x1815f5902: mov r10, r9
    r10 = v4230;

    // 0x1815f593a: mov rbx, rcx
    rbx = v4311;

    // 0x1815f594b: mov r8, qword ptr [rbp - 8]
    r8 = v3022;

    // 0x1815f594f: mov rdi, r8
    rdi = v4333;

    // 0x1815f5952: xor rdi, rsi
    rdi = t10;

    // 0x1815f5955: imul rdi, rsi
    rdi = t11;

    // 0x1815f5959: mov rcx, rdi
    rcx = v4344;

    // 0x1815f595c: shr rcx, 0x3c
    rcx = t12;

    // 0x1815f5960: mov r9, rdi
    r9 = v4344;

    // 0x1815f5963: shr r9, 0x20
    r9 = t13;

    // 0x1815f5967: shr r9, cl
    r9 = t14;

    // 0x1815f596a: xor r9, rdi
    r9 = t15;

    // 0x1815f5977: mov r10, r8
    r10 = v4333;

    // 0x1815f597a: mov r14, r8
    r14 = v4333;

    // 0x1815f597d: xor r10, rdi
    r10 = t16;

    // 0x1815f5980: imul r10, rdi
    r10 = t17;

    // 0x1815f5984: mov rcx, r10
    rcx = v4393;

    // 0x1815f5987: shr rcx, 0x3c
    rcx = t18;

    // 0x1815f598b: mov r8, r10
    r8 = v4393;

    // 0x1815f598e: shr r8, 0x20
    r8 = t19;

    // 0x1815f5992: shr r8, cl
    r8 = t20;

    // 0x1815f5995: imul r9, rsi
    r9 = t21;

    // 0x1815f5999: xor r8, r10
    r8 = t22;

    // 0x1815f599c: imul r8, rdi
    r8 = t23;

    // 0x1815f59c5: sub rdi, rax
    rdi = v4485;

    // 0x1815f59cc: xor r9, r8
    r9 = t24;

    // 0x1815f59db: xor rsi, r9
    rsi = t25;

    // 0x1815f59de: setne cl
    rcx = t26;

    // 0x1815f59f2: mov r10, r14
    r10 = v4384;

    // 0x1815f59f5: xor r10, r9
    r10 = t27;

    // 0x1815f59f8: imul r10, r9
    r10 = t28;

    // 0x1815f59fc: mov rcx, r10
    rcx = v4546;

    // 0x1815f59ff: shr rcx, 0x3c
    rcx = t29;

    // 0x1815f5a03: mov rbx, r10
    rbx = v4546;

    // 0x1815f5a06: shr rbx, 0x20
    rbx = t30;

    // 0x1815f5a0a: shr rbx, cl
    rbx = t31;

    // 0x1815f5a0d: xor rbx, r10
    rbx = t32;

    // 0x1815f5a10: imul rbx, r9
    rbx = t33;

    // 0x1815f5a14: xor rbx, r8
    rbx = t34;

    // 0x1815f5a23: xor r9, rbx
    r9 = t35;

    // 0x1815f5a26: setne cl
    rcx = t36;

    // 0x1815f5a37: mov rbx, r14
    rbx = v4384;

    // 0x1815f5a3a: mov r13, r14
    r13 = v4384;

    // 0x1815f5a3d: xor rbx, r10
    rbx = t37;

    // 0x1815f5a40: imul rbx, r10
    rbx = t38;

    // 0x1815f5a44: mov rcx, rbx
    rcx = v4635;

    // 0x1815f5a47: shr rcx, 0x3c
    rcx = t39;

    // 0x1815f5a4b: mov r14, rbx
    r14 = v4635;

    // 0x1815f5a4e: shr r14, 0x20
    r14 = t40;

    // 0x1815f5a52: shr r14, cl
    r14 = t41;

    // 0x1815f5a55: xor r14, rbx
    r14 = t42;

    // 0x1815f5a58: imul r14, r10
    r14 = t43;

    // 0x1815f5a5c: xor r14, r8
    r14 = t44;

    // 0x1815f5a6c: xor rcx, r14
    rcx = t45;

    // 0x1815f5a6f: setne r10b
    r10 = t46;

    // 0x1815f5a77: or r9, rsi
    r9 = t47;

    // 0x1815f5a7c: or r9, rcx
    r9 = t48;

    // 0x1815f5a7f: sete sil
    rsi = t49;

    // 0x1815f5a83: mov r11, rsi
    r11 = v4732;

    // 0x1815f5a90: mov r9, r13
    r9 = v4626;

    // 0x1815f5a93: xor r9, rsi
    r9 = t50;

    // 0x1815f5a96: imul r9, rsi
    r9 = t51;

    // 0x1815f5a9a: mov rcx, r9
    rcx = v4747;

    // 0x1815f5a9d: shr rcx, 0x3c
    rcx = t52;

    // 0x1815f5aa1: mov r10, r9
    r10 = v4747;

    // 0x1815f5aa4: shr r10, 0x20
    r10 = t53;

    // 0x1815f5aa8: shr r10, cl
    r10 = t54;

    // 0x1815f5ab2: xor r10, r9
    r10 = t55;

    // 0x1815f5ab5: imul r10, rsi
    r10 = t56;

    // 0x1815f5ab9: xor r10, r8
    r10 = t57;

    // 0x1815f5ac3: add rdi, rax
    rdi = v4437;

    // 0x1815f5ac6: mov rax, r10
    rax = v4805;

    // 0x1815f5ac9: sub rax, rdi
    rax = v4831;

    // 0x1815f5ad6: add rbx, rax
    rbx = t58;

    // 0x1815f5add: add rbx, rdi
    rbx = v4823;

    // 0x1815f5aea: mov rsi, rdx
    rsi = v3645;

    // 0x1815f5aed: xor rsi, rax
    rsi = v4863;

    // 0x1815f5af4: mov rcx, rsi
    rcx = v4874;

    // 0x1815f5afb: mov rdi, rsi
    rdi = v4874;

    // 0x1815f5b12: mov r9, rdx
    r9 = v3645;

    // 0x1815f5b15: xor r9, r8
    r9 = v4910;

    // 0x1815f5b1c: mov rcx, r9
    rcx = v4921;

    // 0x1815f5b23: mov rsi, r9
    rsi = v4921;

    // 0x1815f5b45: mov r8, rdx
    r8 = v3645;

    // 0x1815f5b48: xor r8, rax
    r8 = v4972;

    // 0x1815f5b4f: mov rcx, r8
    rcx = v4983;

    // 0x1815f5b56: mov r9, r8
    r9 = v4983;

    // 0x1815f5b84: mov r13, qword ptr [rbp - 0x60]
    r13 = v2831;

    // 0x1815f5b98: sub r14, rbx
    r14 = v5059;

    // 0x1815f5bbd: mov r8, rdx
    r8 = v3645;

    // 0x1815f5bc0: xor r8, rsi
    r8 = v5102;

    // 0x1815f5bc7: mov rcx, r8
    rcx = v5113;

    // 0x1815f5bce: mov r9, r8
    r9 = v5113;

    // 0x1815f5c00: mov r8, rdx
    r8 = v3645;

    // 0x1815f5c03: xor r8, rsi
    r8 = v5179;

    // 0x1815f5c0a: mov rcx, r8
    rcx = v5190;

    // 0x1815f5c11: mov r9, r8
    r9 = v5190;

    // 0x1815f5c32: sub r9, rbx
    r9 = v5250;

    // 0x1815f5c35: sub r9, r14
    r9 = v5257;

    // 0x1815f5c4f: mov rdi, rdx
    rdi = v3645;

    // 0x1815f5c52: mov rsi, rdx
    rsi = v3645;

    // 0x1815f5c55: xor rsi, rax
    rsi = v5283;

    // 0x1815f5c5c: mov rcx, rsi
    rcx = v5296;

    // 0x1815f5c63: mov r8, rsi
    r8 = v5296;

    // 0x1815f5c77: mov r11, rdx
    r11 = v3645;

    // 0x1815f5c7a: xor r11, r9
    r11 = v5325;

    // 0x1815f5c81: mov rcx, r11
    rcx = v5336;

    // 0x1815f5c88: mov r15, r11
    r15 = v5336;

    // 0x1815f5c8f: shr r15, cl
    r15 = v5351;

    // 0x1815f5cba: mov r9, rdx
    r9 = v3645;

    // 0x1815f5cbd: xor r9, rsi
    r9 = v5403;

    // 0x1815f5cc4: mov rcx, r9
    rcx = v5414;

    // 0x1815f5ccb: mov r11, r9
    r11 = v5414;

    // 0x1815f5cf3: mov r15, qword ptr [rbp - 0x18]
    r15 = v2860;

    // 0x1815f5cfe: add r9, rbx
    r9 = v4855;

    // 0x1815f5d0b: sub rsi, r9
    rsi = v5495;

    // 0x1815f5d30: mov r15, rdi
    r15 = v5285;

    // 0x1815f5d33: mov rax, rdi
    rax = v5285;

    // 0x1815f5d36: xor r15, r11
    r15 = v5538;

    // 0x1815f5d3d: mov rcx, r15
    rcx = v5551;

    // 0x1815f5d44: mov r13, r15
    r13 = v5551;

    // 0x1815f5d6f: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4065;

    // 0x1815f5d73: mov r13, qword ptr [rdi + rcx]
    r13 = v3337;

    // 0x1815f5d85: xor rax, r11
    rax = v5623;

    // 0x1815f5d8c: mov rcx, rax
    rcx = v5632;

    // 0x1815f5d93: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v2673;

    // 0x1815f5d9a: mov r12, rax
    r12 = v5632;

    // 0x1815f5db4: sub r12, rbx
    r12 = v5683;

    // 0x1815f5db7: sub r12, r14
    r12 = v5690;

    // 0x1815f5dba: sub r12, r10
    r12 = v5698;

    // 0x1815f5dbd: sub r12, rsi
    r12 = v5706;

    // 0x1815f5dcd: add r9, qword ptr [rbp - 0x90]
    r9 = v2792;

    // 0x1815f5dd4: add r9, rsi
    r9 = v5732;

    // 0x1815f5de8: add rcx, rax
    rcx = v5750;

    // 0x1815f5deb: mov rbx, rcx
    rbx = v5762;

    // 0x1815f5df5: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2805;

    // 0x1815f5df9: mov rdx, qword ptr [rbp - 8]
    rdx = v3022;

    // 0x1815f5dfd: sub rcx, rdx
    rcx = t59;

    // 0x1815f5e11: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4311;

    // 0x1815f5e18: mov rax, qword ptr [rbp - 0x38]
    rax = v4776;

    // 0x1815f5e1f: mov r8, rax
    r8 = v5828;

    // 0x1815f5e22: mov rax, r9
    rax = v5830;

    // 0x1815f5e29: add rdx, rax
    rdx = v5785;

    // 0x1815f5e2c: mov r11, qword ptr [rbp - 0x28]
    r11 = v3048;

    // 0x1815f5e30: sub r11, rdx
    r11 = t60;

    // 0x1815f5e33: mov r14, qword ptr [rbp - 0xa8]
    r14 = v5069;

    // 0x1815f5e3e: add rax, r11
    rax = v5865;

    // 0x1815f5e41: sub rcx, rax
    rcx = v5787;

    // 0x1815f5e44: mov rax, rcx
    rax = v5877;

    // 0x1815f5e5f: add rcx, r10
    rcx = v5893;

    // 0x1815f5e62: mov r12, qword ptr [rbp - 0x70]
    r12 = v4467;

    // 0x1815f5e6e: sub r10, rcx
    r10 = v5889;

    // 0x1815f5e7b: add rcx, r10
    rcx = v5928;

    // 0x1815f5e86: sub r10, rcx
    r10 = v5920;

    // 0x1815f5e93: add rcx, r10
    rcx = v5961;

    // 0x1815f5e9e: sub r10, rcx
    r10 = v5953;

    // 0x1815f5eab: add rcx, r10
    rcx = v5994;

    // 0x1815f5eae: mov r8, qword ptr [rbp - 0xb8]
    r8 = v5221;

    // 0x1815f5ebd: sub r10, rcx
    r10 = v5986;

    // 0x1815f5eca: add rsi, r10
    rsi = v6029;

    // 0x1815f5ecd: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v5505;

    // 0x1815f5edc: sub r10, rsi
    r10 = v6021;

    // 0x1815f5ee9: add rsi, r10
    rsi = v6064;

    // 0x1815f5ef7: or r15, rcx
    r15 = v6039;

    // 0x1815f5efa: mov rcx, r11
    rcx = v5865;

    // 0x1815f5efd: add rcx, rdx
    rcx = v5845;

    // 0x1815f5f04: sub r13, rcx
    r13 = t61;

    // 0x1815f5f07: sub r13, rax
    r13 = v6110;

    // 0x1815f5f0a: add rcx, rax
    rcx = v6098;

    // 0x1815f5f11: add rcx, r13
    rcx = v6126;

    // 0x1815f5f14: mov rsi, rdi
    rsi = v5645;

    // 0x1815f5f1e: mov rax, qword ptr [rbp - 0x30]
    rax = v5797;

    // 0x1815f5f25: mov rbx, qword ptr [rbp - 0x48]
    rbx = v3491;

    // 0x1815f5f29: or rbx, rax
    rbx = v6179;

    // 0x1815f5f36: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2831;

    // 0x1815f5f47: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3035;

    // 0x1815f5f54: mov rax, qword ptr [rbp - 0x128]
    rax = v2818;

    // 0x1815f5f5b: sub rax, rcx
    rax = t62;

    // 0x1815f5f5e: sub rax, r10
    rax = t63;

    // 0x1815f5f6b: add r13, rax
    r13 = t64;

    // 0x1815f5f6e: mov rax, qword ptr [rbp - 0x118]
    rax = v2983;

    // 0x1815f5f75: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3061;

    // 0x1815f5f7c: sub rax, rdx
    rax = t65;

    // 0x1815f5f83: mov r10, rbx
    r10 = v6181;

    // 0x1815f5f86: or r10, r8
    r10 = v6263;

    // 0x1815f5f89: or r10, r15
    r10 = v6265;

    // 0x1815f5f90: imul r13, r10
    r13 = v6239;

    // 0x1815f5f94: add r13, r11
    r13 = t66;

    // 0x1815f5f97: sub r11, rdx
    r11 = t67;

    // 0x1815f5f9a: sub r11, r9
    r11 = v6302;

    // 0x1815f5fa1: add r11, r9
    r11 = v6259;

    // 0x1815f5fa4: add rdx, r11
    rdx = v6249;

    // 0x1815f5fa7: sub rax, r11
    rax = v6251;

    // 0x1815f5fae: add rdx, rax
    rdx = v6330;

    // 0x1815f5fb1: add rax, r11
    rax = v6322;

    // 0x1815f5fbb: add rax, rdx
    rax = v6350;

    // 0x1815f5fc2: mov r10, qword ptr [rbp - 0xd0]
    r10 = v4294;

    // 0x1815f5fd0: mov rax, qword ptr [rbp - 0xd8]
    rax = v4190;

    // 0x1815f5fd7: or rax, r12
    rax = v6406;

    // 0x1815f5fdd: mov rax, qword ptr [rbp - 0x120]
    rax = v2996;

    // 0x1815f5fe4: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3807;

    // 0x1815f5feb: sub rdx, rax
    rdx = t68;

    // 0x1815f5fee: imul r10, rdx
    r10 = v6426;

    // 0x1815f5ffc: imul r9, rax
    r9 = t69;

    // 0x1815f6000: sub r9, r10
    r9 = t70;

    // 0x1815f6008: add r9, r10
    r9 = v6434;

    // 0x1815f600b: lea r10, [r9 + rax]
    r10 = t71;

    // 0x1815f600f: neg r9
    r9 = t72;

    // 0x1815f6012: mov r11, r9
    r11 = v6466;

    // 0x1815f6015: sub r11, rax
    r11 = t73;

    // 0x1815f6035: lea r12, [r11 + rax]
    r12 = t74;

    // 0x1815f6039: add r11, qword ptr [rbp - 0xf0]
    r11 = t75;

    // 0x1815f6044: add r10, r12
    r10 = v6464;

    // 0x1815f6047: sub r9, r12
    r9 = v6466;

    // 0x1815f604a: sub r11, r12
    r11 = v6513;

    // 0x1815f6051: add r10, r9
    r10 = v6525;

    // 0x1815f6054: sub r11, r9
    r11 = v6541;

    // 0x1815f605b: add r11, r10
    r11 = v6553;

    // 0x1815f6065: mov r9, qword ptr [rbp - 0x100]
    r9 = v3009;

    // 0x1815f606c: sub r9, rcx
    r9 = t76;

    // 0x1815f606f: sub r9, rbx
    r9 = t77;

    // 0x1815f6072: mov r10, r9
    r10 = v6602;

    // 0x1815f607f: add r9, r10
    r9 = t78;

    // 0x1815f6082: imul r9, qword ptr [rbp - 0x48]
    r9 = v6614;

    // 0x1815f6087: add r9, rax
    r9 = t79;

    // 0x1815f6091: mov rax, qword ptr [rbp - 0x78]
    rax = v4698;

    // 0x1815f6095: or rax, qword ptr [rbp - 0x80]
    rax = t80;

    // 0x1815f6099: or rax, qword ptr [rbp - 0x88]
    rax = t81;

    // 0x1815f60a0: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3400;

    // 0x1815f60a4: or rax, rdx
    rax = t82;

    // 0x1815f60a7: or rax, r14
    rax = v6663;

    // 0x1815f60aa: or rax, r15
    rax = v6670;

    // 0x1815f60ad: or rax, r8
    rax = v6677;

    // 0x1815f60ba: imul r9, rax
    r9 = t83;

    // 0x1815f60c8: add rax, r9
    rax = t84;

    // 0x1815f60cb: imul rax, rcx
    rax = t85;

    // 0x1815f60e3: mov rdi, qword ptr [rbp - 0x58]
    rdi = v4311;

    // 0x1815f60e7: mov r9, rdi
    r9 = v6731;

    // 0x1815f60ea: mov rbx, qword ptr [rbp - 0x138]
    rbx = v2909;

    // 0x1815f60f5: mov r12, qword ptr [rbp - 0x140]
    r12 = v2868;

    // 0x1815f60ff: sub rax, r9
    rax = v6743;

    // 0x1815f610f: mov rdx, qword ptr [rbp - 0x70]
    rdx = v4467;

    // 0x1815f6117: sub rbx, r9
    rbx = v6735;

    // 0x1815f611a: sub rbx, r11
    rbx = v6775;

    // 0x1815f611d: mov rax, rbx
    rax = v6783;

    // 0x1815f612d: mov r12, qword ptr [rbp - 0x148]
    r12 = v2930;

    // 0x1815f6134: sub r12, r11
    r12 = v6803;

    // 0x1815f6137: sub r12, r9
    r12 = v6805;

    // 0x1815f613a: mov rbx, qword ptr [rbp - 0x40]
    rbx = v3864;

    // 0x1815f613e: sub rbx, r11
    rbx = v6821;

    // 0x1815f6141: sub rbx, r9
    rbx = v6823;

    // 0x1815f6144: add r9, r10
    r9 = v6795;

    // 0x1815f6147: add r9, r11
    r9 = v6839;

    // 0x1815f614a: mov r11, rax
    r11 = v6791;

    // 0x1815f614d: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4776;

    // 0x1815f6155: sub r12, rax
    r12 = v6813;

    // 0x1815f6158: sub r11, rax
    r11 = v6855;

    // 0x1815f615b: sub rbx, rax
    rbx = v6831;

    // 0x1815f615e: add r9, rax
    r9 = v6847;

    // 0x1815f6165: sub r11, r12
    r11 = v6871;

    // 0x1815f6168: sub rbx, r12
    rbx = v6879;

    // 0x1815f616b: add r9, r12
    r9 = v6887;

    // 0x1815f6172: sub rbx, r11
    rbx = v6907;

    // 0x1815f6175: add r9, r11
    r9 = v6915;

    // 0x1815f617c: add r9, rbx
    r9 = v6935;

    // 0x1815f618d: or rdx, r14
    rdx = v5863;

    // 0x1815f6190: or rdx, rcx
    rdx = v6857;

    // 0x1815f61a1: or rdx, r15
    rdx = v6089;

    // 0x1815f61a4: or rdi, r8
    rdi = v6004;

    // 0x1815f61a7: or rdi, rdx
    rdi = v6997;

    // 0x1815f61b2: add rdi, r10
    rdi = v6795;

    // 0x1815f61bc: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4698;

    // 0x1815f61c0: or rcx, r14
    rcx = v7041;

    // 0x1815f61c3: or rcx, qword ptr [rbp - 0x80]
    rcx = t86;

    // 0x1815f61c7: or rcx, qword ptr [rbp - 0x88]
    rcx = t87;

    // 0x1815f61ce: or rcx, r8
    rcx = v7057;

    // 0x1815f61d1: or rcx, qword ptr [rbp - 0x50]
    rcx = t88;

    // 0x1815f61e3: mov r12, qword ptr [rbp - 0x68]
    r12 = v3074;

    // 0x1815f6201: add rbx, r10
    rbx = v7084;

    // 0x1815f620c: add r12, qword ptr [rbp - 0x130]
    r12 = v3268;

    // 0x1815f6213: add r12, rcx
    r12 = v7116;

    // 0x1815f621a: add r12, rbx
    r12 = v7100;

    // 0x1815f6235: add rax, qword ptr [rbp - 0xc8]
    rax = t89;

    // 0x1815f6243: add r9, qword ptr [rbp - 0xf8]
    r9 = v2981;

    // 0x1815f624a: add r9, qword ptr [rbp - 8]
    r9 = v7184;

    // 0x1815f624e: add r9, qword ptr [rbp - 0x28]
    r9 = v7192;

    // 0x1815f6252: add r9, qword ptr [rbp - 0x20]
    r9 = v7200;

    // 0x1815f6256: add r9, qword ptr [rbp - 0x18]
    r9 = v7208;

    // 0x1815f625a: add r9, qword ptr [rbp - 0x10]
    r9 = v7216;

    // 0x1815f625e: add r9, qword ptr [rbp - 0xa0]
    r9 = v7224;

    // 0x1815f6279: mov r12, rsi
    r12 = v6146;

    // 0x1815f6283: pop rbp
    rbp = v2057;

    // 0x1803bfb14: mov rsp, r12
    rsp = v7258;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6138;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6378;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6573;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6626;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6947;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6294;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7022;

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
    rax = v7136;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v7302;

    // 0x18014a178: mov rax, rcx
    rax = v7300;

    // 0x18014a185: mov rsi, rcx
    rsi = v7300;

    // 0x18014a188: imul rsi, r11
    rsi = t90;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7408;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t91;

    // 0x18014a193: mov rcx, rsi
    rcx = v7408;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t92;

    // 0x18014a19a: shr rdx, cl
    rdx = t93;

    // 0x18014a19d: xor rdx, rsi
    rdx = t94;

    // 0x18014a1a0: imul rdx, r11
    rdx = t95;

    // 0x18014a1a4: xor rdx, rax
    rdx = t96;

    // 0x18014a1b1: imul rax, rdx
    rax = t97;

    // 0x18014a1bf: xor rcx, rax
    rcx = t98;

    // 0x18014a1d1: imul rdx, rax
    rdx = t99;

    // 0x18014a1df: xor rsi, rdx
    rsi = t100;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7463;

    // 0x18014a1ea: mov rax, r11
    rax = v7493;

    // 0x18014a1ed: mul r10
    rax = t101;
    rdx = t102;

    // 0x18014a1f0: div r8
    rax = t103;
    rdx = t104;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t105;
    *(uint8_t*)0x7fff001fee4e = t106;
    *(uint8_t*)0x7fff001fee4d = t107;
    *(uint8_t*)0x7fff001fee4c = t108;
    *(uint8_t*)0x7fff001fee4b = t109;
    *(uint8_t*)0x7fff001fee4a = t110;
    *(uint8_t*)0x7fff001fee49 = t111;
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
    *(uint8_t*)0x7fff001fee7f = t112;
    *(uint8_t*)0x7fff001fee7e = t113;
    *(uint8_t*)0x7fff001fee7d = t114;
    *(uint8_t*)0x7fff001fee7c = t115;
    *(uint8_t*)0x7fff001fee7b = t116;
    *(uint8_t*)0x7fff001fee7a = t117;
    *(uint8_t*)0x7fff001fee79 = t118;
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
    *(uint8_t*)0x7fff001fee27 = t119;
    *(uint8_t*)0x7fff001fee26 = t120;
    *(uint8_t*)0x7fff001fee25 = t121;
    *(uint8_t*)0x7fff001fee24 = t122;
    *(uint8_t*)0x7fff001fee23 = t123;
    *(uint8_t*)0x7fff001fee22 = t124;
    *(uint8_t*)0x7fff001fee21 = t125;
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
    *(uint8_t*)0x7fff001feebf = t126;
    *(uint8_t*)0x7fff001feebe = t127;
    *(uint8_t*)0x7fff001feebd = t128;
    *(uint8_t*)0x7fff001feebc = t129;
    *(uint8_t*)0x7fff001feebb = t130;
    *(uint8_t*)0x7fff001feeba = t131;
    *(uint8_t*)0x7fff001feeb9 = t132;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t133;
    *(uint8_t*)0x7fff001feec6 = t134;
    *(uint8_t*)0x7fff001feec5 = t135;
    *(uint8_t*)0x7fff001feec4 = t136;
    *(uint8_t*)0x7fff001feec3 = t137;
    *(uint8_t*)0x7fff001feec2 = t138;
    *(uint8_t*)0x7fff001feec1 = t139;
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
    *(uint8_t*)0x7fff001feee7 = t140;
    *(uint8_t*)0x7fff001feee6 = t141;
    *(uint8_t*)0x7fff001feee5 = t142;
    *(uint8_t*)0x7fff001feee4 = t143;
    *(uint8_t*)0x7fff001feee3 = t144;
    *(uint8_t*)0x7fff001feee2 = t145;
    *(uint8_t*)0x7fff001feee1 = t146;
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
    *(uint8_t*)0x7fff001feeff = t147;
    *(uint8_t*)0x7fff001feefe = t148;
    *(uint8_t*)0x7fff001feefd = t149;
    *(uint8_t*)0x7fff001feefc = t150;
    *(uint8_t*)0x7fff001feefb = t151;
    *(uint8_t*)0x7fff001feefa = t152;
    *(uint8_t*)0x7fff001feef9 = t153;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t154;
    *(uint8_t*)0x7fff001fef0e = t155;
    *(uint8_t*)0x7fff001fef0d = t156;
    *(uint8_t*)0x7fff001fef0c = t157;
    *(uint8_t*)0x7fff001fef0b = t158;
    *(uint8_t*)0x7fff001fef0a = t159;
    *(uint8_t*)0x7fff001fef09 = t160;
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
    *(uint8_t*)0x7fff001fef37 = t161;
    *(uint8_t*)0x7fff001fef36 = t162;
    *(uint8_t*)0x7fff001fef35 = t163;
    *(uint8_t*)0x7fff001fef34 = t164;
    *(uint8_t*)0x7fff001fef33 = t165;
    *(uint8_t*)0x7fff001fef32 = t166;
    *(uint8_t*)0x7fff001fef31 = t167;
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
    *(uint8_t*)0x7fff001fef67 = t168;
    *(uint8_t*)0x7fff001fef66 = t169;
    *(uint8_t*)0x7fff001fef65 = t170;
    *(uint8_t*)0x7fff001fef64 = t171;
    *(uint8_t*)0x7fff001fef63 = t172;
    *(uint8_t*)0x7fff001fef62 = t173;
    *(uint8_t*)0x7fff001fef61 = t174;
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
    *(uint8_t*)0x7fff001fef7f = t175;
    *(uint8_t*)0x7fff001fef7e = t176;
    *(uint8_t*)0x7fff001fef7d = t177;
    *(uint8_t*)0x7fff001fef7c = t178;
    *(uint8_t*)0x7fff001fef7b = t179;
    *(uint8_t*)0x7fff001fef7a = t180;
    *(uint8_t*)0x7fff001fef79 = t181;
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
    *(uint8_t*)0x7fff001fefbf = t182;
    *(uint8_t*)0x7fff001fefbe = t183;
    *(uint8_t*)0x7fff001fefbd = t184;
    *(uint8_t*)0x7fff001fefbc = t185;
    *(uint8_t*)0x7fff001fefbb = t186;
    *(uint8_t*)0x7fff001fefba = t187;
    *(uint8_t*)0x7fff001fefb9 = t188;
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

    // 0x1803fcb80: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18011e97e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18011e98f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1815f53ff: push rbp
    *(uint8_t*)0x7fff001fee37 = t182;
    *(uint8_t*)0x7fff001fee36 = t183;
    *(uint8_t*)0x7fff001fee35 = t184;
    *(uint8_t*)0x7fff001fee34 = t185;
    *(uint8_t*)0x7fff001fee33 = t186;
    *(uint8_t*)0x7fff001fee32 = t187;
    *(uint8_t*)0x7fff001fee31 = t188;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1815f540e: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x2c;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0xdf;
    *(uint8_t*)0x7fff001feda4 = 0xd8;
    *(uint8_t*)0x7fff001feda3 = 0xaf;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0x9f;
    *(uint64_t*)0x7fff001feda0 = v2792;

    // 0x1815f541a: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t189;
    *(uint8_t*)0x7fff001fee06 = t190;
    *(uint8_t*)0x7fff001fee05 = t191;
    *(uint8_t*)0x7fff001fee04 = t192;
    *(uint8_t*)0x7fff001fee03 = t193;
    *(uint8_t*)0x7fff001fee02 = t194;
    *(uint8_t*)0x7fff001fee01 = t195;
    *(uint64_t*)0x7fff001fee00 = v2805;

    // 0x1815f5426: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t196;
    *(uint8_t*)0x7fff001fed0e = t197;
    *(uint8_t*)0x7fff001fed0d = t198;
    *(uint8_t*)0x7fff001fed0c = t199;
    *(uint8_t*)0x7fff001fed0b = t200;
    *(uint8_t*)0x7fff001fed0a = t201;
    *(uint8_t*)0x7fff001fed09 = t202;
    *(uint64_t*)0x7fff001fed08 = v2818;

    // 0x1815f544c: cmp r11, rax
    *(bytes<0>*)<sym> = 0x5a31751fa7654634;

    // 0x1815f5464: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0xe2;
    *(uint8_t*)0x7fff001fecf6 = 0x7;
    *(uint8_t*)0x7fff001fecf5 = 0x44;
    *(uint8_t*)0x7fff001fecf4 = 0xc2;
    *(uint8_t*)0x7fff001fecf3 = 0x53;
    *(uint8_t*)0x7fff001fecf2 = 0x50;
    *(uint8_t*)0x7fff001fecf1 = 0xee;
    *(uint64_t*)0x7fff001fecf0 = v2868;

    // 0x1815f5478: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v2888;

    // 0x1815f5487: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t203;
    *(uint8_t*)0x7fff001fecfe = t204;
    *(uint8_t*)0x7fff001fecfd = t205;
    *(uint8_t*)0x7fff001fecfc = t206;
    *(uint8_t*)0x7fff001fecfb = t207;
    *(uint8_t*)0x7fff001fecfa = t208;
    *(uint8_t*)0x7fff001fecf9 = t209;
    *(uint64_t*)0x7fff001fecf8 = v2909;

    // 0x1815f5496: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t210;
    *(uint8_t*)0x7fff001fecee = t211;
    *(uint8_t*)0x7fff001feced = t212;
    *(uint8_t*)0x7fff001fecec = t213;
    *(uint8_t*)0x7fff001feceb = t214;
    *(uint8_t*)0x7fff001fecea = t215;
    *(uint8_t*)0x7fff001fece9 = t216;
    *(uint64_t*)0x7fff001fece8 = v2930;

    // 0x1815f54a8: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t217;
    *(uint8_t*)0x7fff001fece6 = t218;
    *(uint8_t*)0x7fff001fece5 = t219;
    *(uint8_t*)0x7fff001fece4 = t220;
    *(uint8_t*)0x7fff001fece3 = t221;
    *(uint8_t*)0x7fff001fece2 = t222;
    *(uint8_t*)0x7fff001fece1 = t223;
    *(uint64_t*)0x7fff001fece0 = v2951;

    // 0x1815f54af: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v2673;

    // 0x1815f54c0: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t224;
    *(uint8_t*)0x7fff001fed1e = t225;
    *(uint8_t*)0x7fff001fed1d = t226;
    *(uint8_t*)0x7fff001fed1c = t227;
    *(uint8_t*)0x7fff001fed1b = t228;
    *(uint8_t*)0x7fff001fed1a = t229;
    *(uint8_t*)0x7fff001fed19 = t230;
    *(uint64_t*)0x7fff001fed18 = v2983;

    // 0x1815f54cf: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t231;
    *(uint8_t*)0x7fff001fed16 = t232;
    *(uint8_t*)0x7fff001fed15 = t233;
    *(uint8_t*)0x7fff001fed14 = t234;
    *(uint8_t*)0x7fff001fed13 = t235;
    *(uint8_t*)0x7fff001fed12 = t236;
    *(uint8_t*)0x7fff001fed11 = t237;
    *(uint64_t*)0x7fff001fed10 = v2996;

    // 0x1815f54de: mov qword ptr [rbp - 0x100], r15
    *(uint8_t*)0x7fff001fed37 = t238;
    *(uint8_t*)0x7fff001fed36 = t239;
    *(uint8_t*)0x7fff001fed35 = t240;
    *(uint8_t*)0x7fff001fed34 = t241;
    *(uint8_t*)0x7fff001fed33 = t242;
    *(uint8_t*)0x7fff001fed32 = t243;
    *(uint8_t*)0x7fff001fed31 = t244;
    *(uint64_t*)0x7fff001fed30 = v3009;

    // 0x1815f54ed: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t245;
    *(uint8_t*)0x7fff001fee2e = t246;
    *(uint8_t*)0x7fff001fee2d = t247;
    *(uint8_t*)0x7fff001fee2c = t248;
    *(uint8_t*)0x7fff001fee2b = t249;
    *(uint8_t*)0x7fff001fee2a = t250;
    *(uint8_t*)0x7fff001fee29 = t251;
    *(uint64_t*)0x7fff001fee28 = v3022;

    // 0x1815f54f9: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xf0;
    *(uint64_t*)0x7fff001fed28 = v3035;

    // 0x1815f5508: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3048;

    // 0x1815f5514: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t252;
    *(uint8_t*)0x7fff001fed26 = t253;
    *(uint8_t*)0x7fff001fed25 = t254;
    *(uint8_t*)0x7fff001fed24 = t255;
    *(uint8_t*)0x7fff001fed23 = t256;
    *(uint8_t*)0x7fff001fed22 = t257;
    *(uint8_t*)0x7fff001fed21 = t258;
    *(uint64_t*)0x7fff001fed20 = v3061;

    // 0x1815f5523: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3074;

    // 0x1815f5545: cmp ecx, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815f555c: test edi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815f55a7: mov qword ptr [rdx + r14], rsi
    *(uint64_t*)0x7fff001fecd8 = v3234;

    // 0x1815f55c8: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x11;
    *(uint8_t*)0x7fff001fed06 = 0xb4;
    *(uint8_t*)0x7fff001fed05 = 0x5c;
    *(uint8_t*)0x7fff001fed04 = 0xbe;
    *(uint8_t*)0x7fff001fed03 = 0x1f;
    *(uint8_t*)0x7fff001fed02 = 0xfd;
    *(uint8_t*)0x7fff001fed01 = 0xcd;
    *(uint64_t*)0x7fff001fed00 = v3268;

    // 0x1815f560c: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x68;
    *(uint8_t*)0x7fff001fed46 = 0x85;
    *(uint8_t*)0x7fff001fed45 = 0x39;
    *(uint8_t*)0x7fff001fed44 = 0xf8;
    *(uint8_t*)0x7fff001fed43 = 0x57;
    *(uint8_t*)0x7fff001fed42 = 0xc9;
    *(uint8_t*)0x7fff001fed41 = 0x7;
    *(uint64_t*)0x7fff001fed40 = v3337;

    // 0x1815f563b: cmp r11, r15
    *(bytes<0>*)<sym> = 0xef3e14ced5c64f99;

    // 0x1815f5642: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3400;

    // 0x1815f5653: cmp r11, r8
    *(bytes<0>*)<sym> = 0xef3e14ced5c64f9a;

    // 0x1815f565a: mov qword ptr [rcx + r14], rbx
    *(uint64_t*)0x7fff001fecd8 = v3276;

    // 0x1815f568b: cmp r11, r8
    *(bytes<0>*)<sym> = 0x8b6a0ea11aa85831;

    // 0x1815f5691: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v3491;

    // 0x1815f56a2: cmp r11, r8
    *(bytes<0>*)<sym> = 0x8b6a0ea11aa85832;

    // 0x1815f56a9: mov qword ptr [rsi + r14], rdx
    *(uint8_t*)0x7fff001fecdf = 0x68;
    *(uint8_t*)0x7fff001fecde = 0x85;
    *(uint8_t*)0x7fff001fecdd = 0x39;
    *(uint8_t*)0x7fff001fecdc = 0xf8;
    *(uint8_t*)0x7fff001fecdb = 0x57;
    *(uint8_t*)0x7fff001fecda = 0xc9;
    *(uint8_t*)0x7fff001fecd9 = 0x7;
    *(uint64_t*)0x7fff001fecd8 = v3337;

    // 0x1815f5730: mov qword ptr [rsi + rcx], rdi
    *(uint8_t*)0x18033104f = 0x0;
    *(uint8_t*)0x18033104e = 0x0;
    *(uint8_t*)0x18033104d = 0x0;
    *(uint8_t*)0x18033104c = 0x0;
    *(uint8_t*)0x18033104b = 0x0;
    *(uint8_t*)0x18033104a = 0x0;
    *(uint8_t*)0x180331049 = 0x0;
    *(uint64_t*)0x180331048 = v3669;

    // 0x1815f5768: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x7f;
    *(uint8_t*)0x7fff001fed3a = 0xff;
    *(uint8_t*)0x7fff001fed39 = 0xb6;
    *(uint64_t*)0x7fff001fed38 = v2981;

    // 0x1815f579c: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3807;

    // 0x1815f57a9: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v2860;

    // 0x1815f57c9: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x65;
    *(uint8_t*)0x7fff001fedf6 = 0x25;
    *(uint8_t*)0x7fff001fedf5 = 0x4e;
    *(uint8_t*)0x7fff001fedf4 = 0x8e;
    *(uint8_t*)0x7fff001fedf3 = 0xeb;
    *(uint8_t*)0x7fff001fedf2 = 0x98;
    *(uint8_t*)0x7fff001fedf1 = 0x68;
    *(uint64_t*)0x7fff001fedf0 = v3864;

    // 0x1815f5875: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v4065;

    // 0x1815f588e: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4103;

    // 0x1815f58d7: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4190;

    // 0x1815f5922: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x7daa8323b45eeba1;

    // 0x1815f5929: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4294;

    // 0x1815f593d: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4311;

    // 0x1815f59a4: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x45;
    *(uint8_t*)0x7fff001fedd6 = 0xc6;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0x36;
    *(uint8_t*)0x7fff001fedd3 = 0xe8;
    *(uint8_t*)0x7fff001fedd2 = 0x9;
    *(uint8_t*)0x7fff001fedd1 = 0xee;
    *(uint64_t*)0x7fff001fedd0 = v2831;

    // 0x1815f59b7: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4467;

    // 0x1815f59e1: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4522;

    // 0x1815f5a29: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4609;

    // 0x1815f5a73: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4698;

    // 0x1815f5aae: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4776;

    // 0x1815f5abc: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = t259;
    *(uint8_t*)0x7fff001fed6e = t260;
    *(uint8_t*)0x7fff001fed6d = t261;
    *(uint8_t*)0x7fff001fed6c = t262;
    *(uint8_t*)0x7fff001fed6b = t263;
    *(uint8_t*)0x7fff001fed6a = t264;
    *(uint8_t*)0x7fff001fed69 = t265;
    *(uint64_t*)0x7fff001fed68 = v4805;

    // 0x1815f5b9f: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5069;

    // 0x1815f5bef: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xc88fe4cdecd51875;

    // 0x1815f5c21: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5221;

    // 0x1815f5d12: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5505;

    // 0x1815f5d65: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xc9c2f5ff69959f56;

    // 0x1815f5dee: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x2e;
    *(uint8_t*)0x7fff001fed9e = 0xe3;
    *(uint8_t*)0x7fff001fed9d = 0x93;
    *(uint8_t*)0x7fff001fed9c = 0x9a;
    *(uint8_t*)0x7fff001fed9b = 0xe6;
    *(uint8_t*)0x7fff001fed9a = 0x11;
    *(uint8_t*)0x7fff001fed99 = 0x5b;
    *(uint64_t*)0x7fff001fed98 = v5762;

    // 0x1815f5e06: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5797;

    // 0x1815f5e6a: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5905;

    // 0x1815f5e82: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5938;

    // 0x1815f5e9a: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5971;

    // 0x1815f5eb9: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6006;

    // 0x1815f5ed8: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6041;

    // 0x1815f5ef0: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6074;

    // 0x1815f5f17: mov qword ptr [rdi], rbx
    *(uint8_t*)0x7fff001fee47 = 0x2e;
    *(uint8_t*)0x7fff001fee46 = 0xe3;
    *(uint8_t*)0x7fff001fee45 = 0x93;
    *(uint8_t*)0x7fff001fee44 = 0x9a;
    *(uint8_t*)0x7fff001fee43 = 0xe6;
    *(uint8_t*)0x7fff001fee42 = 0x11;
    *(uint8_t*)0x7fff001fee41 = 0x5b;
    *(uint64_t*)0x7fff001fee40 = v5770;

    // 0x1815f5f1a: mov qword ptr [rdi + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t266;
    *(uint8_t*)0x7fff001fee7e = t267;
    *(uint8_t*)0x7fff001fee7d = t268;
    *(uint8_t*)0x7fff001fee7c = t269;
    *(uint8_t*)0x7fff001fee7b = t270;
    *(uint8_t*)0x7fff001fee7a = t271;
    *(uint8_t*)0x7fff001fee79 = t272;
    *(uint64_t*)0x7fff001fee78 = v6138;

    // 0x1815f5f8c: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6272;

    // 0x1815f5fbe: mov qword ptr [rsi + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t273;
    *(uint8_t*)0x7fff001feebe = t274;
    *(uint8_t*)0x7fff001feebd = t275;
    *(uint8_t*)0x7fff001feebc = t276;
    *(uint8_t*)0x7fff001feebb = t277;
    *(uint8_t*)0x7fff001feeba = t278;
    *(uint8_t*)0x7fff001feeb9 = t279;
    *(uint64_t*)0x7fff001feeb8 = v6378;

    // 0x1815f605e: mov qword ptr [rsi + 0x80], r11
    *(uint8_t*)0x7fff001feec7 = t280;
    *(uint8_t*)0x7fff001feec6 = t281;
    *(uint8_t*)0x7fff001feec5 = t282;
    *(uint8_t*)0x7fff001feec4 = t283;
    *(uint8_t*)0x7fff001feec3 = t284;
    *(uint8_t*)0x7fff001feec2 = t285;
    *(uint8_t*)0x7fff001feec1 = t286;
    *(uint64_t*)0x7fff001feec0 = v6573;

    // 0x1815f608a: mov qword ptr [rsi + 0xa0], r9
    *(uint8_t*)0x7fff001feee7 = t287;
    *(uint8_t*)0x7fff001feee6 = t288;
    *(uint8_t*)0x7fff001feee5 = t289;
    *(uint8_t*)0x7fff001feee4 = t290;
    *(uint8_t*)0x7fff001feee3 = t291;
    *(uint8_t*)0x7fff001feee2 = t292;
    *(uint8_t*)0x7fff001feee1 = t293;
    *(uint64_t*)0x7fff001feee0 = v6626;

    // 0x1815f60cf: mov qword ptr [rsi + 0xc0], rax
    *(uint8_t*)0x7fff001fef07 = t294;
    *(uint8_t*)0x7fff001fef06 = t295;
    *(uint8_t*)0x7fff001fef05 = t296;
    *(uint8_t*)0x7fff001fef04 = t297;
    *(uint8_t*)0x7fff001fef03 = t298;
    *(uint8_t*)0x7fff001fef02 = t299;
    *(uint8_t*)0x7fff001fef01 = t300;
    *(uint64_t*)0x7fff001fef00 = v6707;

    // 0x1815f617f: mov qword ptr [rsi + 0xc8], r9
    *(uint8_t*)0x7fff001fef0f = 0x3;
    *(uint8_t*)0x7fff001fef0e = 0x5f;
    *(uint8_t*)0x7fff001fef0d = 0xeb;
    *(uint8_t*)0x7fff001fef0c = 0x69;
    *(uint8_t*)0x7fff001fef0b = 0x6c;
    *(uint8_t*)0x7fff001fef0a = 0x30;
    *(uint8_t*)0x7fff001fef09 = 0x9e;
    *(uint64_t*)0x7fff001fef08 = v6947;

    // 0x1815f6186: mov qword ptr [rsi + 0xf0], r13
    *(uint8_t*)0x7fff001fef37 = t301;
    *(uint8_t*)0x7fff001fef36 = t302;
    *(uint8_t*)0x7fff001fef35 = t303;
    *(uint8_t*)0x7fff001fef34 = t304;
    *(uint8_t*)0x7fff001fef33 = t305;
    *(uint8_t*)0x7fff001fef32 = t306;
    *(uint8_t*)0x7fff001fef31 = t307;
    *(uint64_t*)0x7fff001fef30 = v6294;

    // 0x1815f61b5: mov qword ptr [rsi + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = 0x3;
    *(uint8_t*)0x7fff001fef66 = 0x5f;
    *(uint8_t*)0x7fff001fef65 = 0xeb;
    *(uint8_t*)0x7fff001fef64 = 0x69;
    *(uint8_t*)0x7fff001fef63 = 0x6c;
    *(uint8_t*)0x7fff001fef62 = 0x30;
    *(uint8_t*)0x7fff001fef61 = 0x9e;
    *(uint64_t*)0x7fff001fef60 = v7022;

    // 0x1815f621d: mov qword ptr [rsi + 0x170], r12
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7136;

    // 0x1815f623c: mov qword ptr [rsi + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t308;
    *(uint8_t*)0x7fff001fefde = t309;
    *(uint8_t*)0x7fff001fefdd = t310;
    *(uint8_t*)0x7fff001fefdc = t311;
    *(uint8_t*)0x7fff001fefdb = t312;
    *(uint8_t*)0x7fff001fefda = t313;
    *(uint8_t*)0x7fff001fefd9 = t314;
    *(uint64_t*)0x7fff001fefd8 = v7165;

    // 0x1803bfb17: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xfb;
    *(uint64_t*)0x7fff001fee38 = 0x1803bfb1c;

    // 0x1803bfb24: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xfb;
    *(uint64_t*)0x7fff001feff8 = 0x1803bfb29;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = 0x3;
    *(uint8_t*)0x7fff001feff6 = 0x5f;
    *(uint8_t*)0x7fff001feff5 = 0xeb;
    *(uint8_t*)0x7fff001feff4 = 0x69;
    *(uint8_t*)0x7fff001feff3 = 0x6c;
    *(uint8_t*)0x7fff001feff2 = 0x30;
    *(uint8_t*)0x7fff001feff1 = 0x9e;
    *(uint64_t*)0x7fff001feff0 = v7328;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t315;
    *(uint8_t*)0x7fff001fefee = t316;
    *(uint8_t*)0x7fff001fefed = t317;
    *(uint8_t*)0x7fff001fefec = t318;
    *(uint8_t*)0x7fff001fefeb = t319;
    *(uint8_t*)0x7fff001fefea = t320;
    *(uint8_t*)0x7fff001fefe9 = t321;
    *(uint64_t*)0x7fff001fefe8 = v7286;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t322;
    *(uint8_t*)0x7fff001fefe6 = t323;
    *(uint8_t*)0x7fff001fefe5 = t324;
    *(uint8_t*)0x7fff001fefe4 = t325;
    *(uint8_t*)0x7fff001fefe3 = t326;
    *(uint8_t*)0x7fff001fefe2 = t327;
    *(uint8_t*)0x7fff001fefe1 = t328;
    *(uint64_t*)0x7fff001fefe0 = v7320;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v7314;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t329;
```
