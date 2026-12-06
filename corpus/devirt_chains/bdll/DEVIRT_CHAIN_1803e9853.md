# Devirtualized pseudocode — chain bdll_1803e9853

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e9853` |
| seed | `0x13e974ccc936367e` |
| insns_emulated | `965` |
| expected_insns | `873` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 849 |
| raw mem_writes | 1220 |
| stmts after lifting | 2069 |
| constant-only writes before fold | 1367 |
| constant-only writes after fold  | 1367 |
| byte-stores coalesced | 120 |
| stmts killed by DCE | 686 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0x2d236fb0fa4412e3
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v2798 - v2792)
    t2 = (v2998 + v2968)
    t3 = (v3019 + v2968)
    t4 = (v3079 + v3060)
    t5 = concat(extract<63:8>(v2247), 0x1)
    t6 = (v3482 - v3141)
    t7 = (v2796 - v3798)
    t8 = (v3800 - v3827)
    t9 = (v3842 + v3834)
   t10 = (v3827 + v3798)
   t11 = (v6006 - v6008)
   t12 = (v6008 + v6038)
   t13 = -(v6042)
   t14 = (v6038 + v6058)
   t15 = (v6070 - v6042)
   t16 = (v6072 - v6058)
   t17 = (v6058 + v6042)
   t18 = -(v6062)
   t19 = (v6252 - v6246)
   t20 = (v6217 - v6268)
   t21 = (v6330 - v6326)
   t22 = (v6348 - v6326)
   t23 = (v6364 + v6326)
   t24 = (v6384 + v6400)
   t25 = (v6476 + v6474)
   t26 = (v6478 - v6542)
   t27 = (v6591 - v6587)
   t28 = (v6694 - v6696)
   t29 = (v6714 - v6696)
   t30 = (v6716 - v6708)
   t31 = (v6732 + v6708)
   t32 = (v6696 + v6736)
   t33 = (v6712 - v6736)
   t34 = -(v6736)
   t35 = (v6845 + v3141)
   t36 = (v6847 - v6857)
   t37 = (v6861 + v6869)
   t38 = (v6883 - v6879)
   t39 = (v6891 + v6899)
   t40 = (v6909 + v6879)
   t41 = (v6999 + v2792)
   t42 = (v7001 - v6995)
   t43 = (v7021 - v7017)
   t44 = (v7029 + v7037)
   t45 = (v7047 + v7017)
   t46 = (v7377 * v7375)
   t47 = (v7383 >> 0x20)
   t48 = (v7392 >> 0x3c)
   t49 = (v7385 >> (zext<64>(extract<7:0>(v7394)) & 0x3f))
   t50 = (v7401 ^ v7379)
   t51 = (v7408 * v7375)
   t52 = (v7415 ^ v7373)
   t53 = (v7426 * v7419)
   t54 = (v7432 ^ v7428)
   t55 = (v7419 * v7449)
   t56 = (v7455 ^ v7451)
   t57 = (v7474 * v7371)
   t58 = extract<127:64>((zext<?>(v7474) * 0x85d34fa3))
   t59 = extract<63:0>(bvudiv(concat(v7477, v7476), zext<?>(v7263)))
   t60 = extract<63:0>(bvurem(concat(v7477, v7476), zext<?>(v7263)))
   t61 = extract<63:56>(v2059)
   t62 = extract<55:48>(v2059)
   t63 = extract<47:40>(v2059)
   t64 = extract<39:32>(v2059)
   t65 = extract<31:24>(v2059)
   t66 = extract<23:16>(v2059)
   t67 = extract<15:8>(v2059)
   t68 = extract<63:56>(v2050)
   t69 = extract<55:48>(v2050)
   t70 = extract<47:40>(v2050)
   t71 = extract<39:32>(v2050)
   t72 = extract<31:24>(v2050)
   t73 = extract<23:16>(v2050)
   t74 = extract<15:8>(v2050)
   t75 = extract<63:56>(v2056)
   t76 = extract<55:48>(v2056)
   t77 = extract<47:40>(v2056)
   t78 = extract<39:32>(v2056)
   t79 = extract<31:24>(v2056)
   t80 = extract<23:16>(v2056)
   t81 = extract<15:8>(v2056)
   t82 = extract<63:56>(v2048)
   t83 = extract<55:48>(v2048)
   t84 = extract<47:40>(v2048)
   t85 = extract<39:32>(v2048)
   t86 = extract<31:24>(v2048)
   t87 = extract<23:16>(v2048)
   t88 = extract<15:8>(v2048)
   t89 = extract<63:56>(v2049)
   t90 = extract<55:48>(v2049)
   t91 = extract<47:40>(v2049)
   t92 = extract<39:32>(v2049)
   t93 = extract<31:24>(v2049)
   t94 = extract<23:16>(v2049)
   t95 = extract<15:8>(v2049)
   t96 = extract<63:56>(v2055)
   t97 = extract<55:48>(v2055)
   t98 = extract<47:40>(v2055)
   t99 = extract<39:32>(v2055)
  t100 = extract<31:24>(v2055)
  t101 = extract<23:16>(v2055)
  t102 = extract<15:8>(v2055)
  t103 = extract<63:56>(v2054)
  t104 = extract<55:48>(v2054)
  t105 = extract<47:40>(v2054)
  t106 = extract<39:32>(v2054)
  t107 = extract<31:24>(v2054)
  t108 = extract<23:16>(v2054)
  t109 = extract<15:8>(v2054)
  t110 = extract<63:56>(v2051)
  t111 = extract<55:48>(v2051)
  t112 = extract<47:40>(v2051)
  t113 = extract<39:32>(v2051)
  t114 = extract<31:24>(v2051)
  t115 = extract<23:16>(v2051)
  t116 = extract<15:8>(v2051)
  t117 = extract<63:56>(v2247)
  t118 = extract<55:48>(v2247)
  t119 = extract<47:40>(v2247)
  t120 = extract<39:32>(v2247)
  t121 = extract<31:24>(v2247)
  t122 = extract<23:16>(v2247)
  t123 = extract<15:8>(v2247)
  t124 = extract<63:56>(v2058)
  t125 = extract<55:48>(v2058)
  t126 = extract<47:40>(v2058)
  t127 = extract<39:32>(v2058)
  t128 = extract<31:24>(v2058)
  t129 = extract<23:16>(v2058)
  t130 = extract<15:8>(v2058)
  t131 = extract<63:56>(v2053)
  t132 = extract<55:48>(v2053)
  t133 = extract<47:40>(v2053)
  t134 = extract<39:32>(v2053)
  t135 = extract<31:24>(v2053)
  t136 = extract<23:16>(v2053)
  t137 = extract<15:8>(v2053)
  t138 = extract<63:56>(v2057)
  t139 = extract<55:48>(v2057)
  t140 = extract<47:40>(v2057)
  t141 = extract<39:32>(v2057)
  t142 = extract<31:24>(v2057)
  t143 = extract<23:16>(v2057)
  t144 = extract<15:8>(v2057)
  t145 = extract<63:56>(v2792)
  t146 = extract<55:48>(v2792)
  t147 = extract<47:40>(v2792)
  t148 = extract<39:32>(v2792)
  t149 = extract<31:24>(v2792)
  t150 = extract<23:16>(v2792)
  t151 = extract<15:8>(v2792)
  t152 = extract<63:56>(v3000)
  t153 = extract<55:48>(v3000)
  t154 = extract<47:40>(v3000)
  t155 = extract<39:32>(v3000)
  t156 = extract<31:24>(v3000)
  t157 = extract<23:16>(v3000)
  t158 = extract<15:8>(v3000)
  t159 = extract<63:56>(v3021)
  t160 = extract<55:48>(v3021)
  t161 = extract<47:40>(v3021)
  t162 = extract<39:32>(v3021)
  t163 = extract<31:24>(v3021)
  t164 = extract<23:16>(v3021)
  t165 = extract<15:8>(v3021)
  t166 = extract<63:56>(v3081)
  t167 = extract<55:48>(v3081)
  t168 = extract<47:40>(v3081)
  t169 = extract<39:32>(v3081)
  t170 = extract<31:24>(v3081)
  t171 = extract<23:16>(v3081)
  t172 = extract<15:8>(v3081)
  t173 = extract<63:56>(v3113)
  t174 = extract<55:48>(v3113)
  t175 = extract<47:40>(v3113)
  t176 = extract<39:32>(v3113)
  t177 = extract<31:24>(v3113)
  t178 = extract<23:16>(v3113)
  t179 = extract<15:8>(v3113)
  t180 = extract<63:56>(v3126)
  t181 = extract<55:48>(v3126)
  t182 = extract<47:40>(v3126)
  t183 = extract<39:32>(v3126)
  t184 = extract<31:24>(v3126)
  t185 = extract<23:16>(v3126)
  t186 = extract<15:8>(v3126)
  t187 = extract<63:56>(v3141)
  t188 = extract<55:48>(v3141)
  t189 = extract<47:40>(v3141)
  t190 = extract<39:32>(v3141)
  t191 = extract<31:24>(v3141)
  t192 = extract<23:16>(v3141)
  t193 = extract<15:8>(v3141)
  t194 = extract<63:56>(v3154)
  t195 = extract<55:48>(v3154)
  t196 = extract<47:40>(v3154)
  t197 = extract<39:32>(v3154)
  t198 = extract<31:24>(v3154)
  t199 = extract<23:16>(v3154)
  t200 = extract<15:8>(v3154)
  t201 = extract<63:56>(v3180)
  t202 = extract<55:48>(v3180)
  t203 = extract<47:40>(v3180)
  t204 = extract<39:32>(v3180)
  t205 = extract<31:24>(v3180)
  t206 = extract<23:16>(v3180)
  t207 = extract<15:8>(v3180)
  t208 = extract<63:56>(v3195)
  t209 = extract<55:48>(v3195)
  t210 = extract<47:40>(v3195)
  t211 = extract<39:32>(v3195)
  t212 = extract<31:24>(v3195)
  t213 = extract<23:16>(v3195)
  t214 = extract<15:8>(v3195)
  t215 = extract<63:56>(v3864)
  t216 = extract<55:48>(v3864)
  t217 = extract<47:40>(v3864)
  t218 = extract<39:32>(v3864)
  t219 = extract<31:24>(v3864)
  t220 = extract<23:16>(v3864)
  t221 = extract<15:8>(v3864)
  t222 = extract<63:56>(v6152)
  t223 = extract<55:48>(v6152)
  t224 = extract<47:40>(v6152)
  t225 = extract<39:32>(v6152)
  t226 = extract<31:24>(v6152)
  t227 = extract<23:16>(v6152)
  t228 = extract<15:8>(v6152)
  t229 = extract<63:56>(v6414)
  t230 = extract<55:48>(v6414)
  t231 = extract<47:40>(v6414)
  t232 = extract<39:32>(v6414)
  t233 = extract<31:24>(v6414)
  t234 = extract<23:16>(v6414)
  t235 = extract<15:8>(v6414)
  t236 = extract<63:56>(v6792)
  t237 = extract<55:48>(v6792)
  t238 = extract<47:40>(v6792)
  t239 = extract<39:32>(v6792)
  t240 = extract<31:24>(v6792)
  t241 = extract<23:16>(v6792)
  t242 = extract<15:8>(v6792)
  t243 = extract<63:56>(v6931)
  t244 = extract<55:48>(v6931)
  t245 = extract<47:40>(v6931)
  t246 = extract<39:32>(v6931)
  t247 = extract<31:24>(v6931)
  t248 = extract<23:16>(v6931)
  t249 = extract<15:8>(v6931)
  t250 = extract<63:56>(v6974)
  t251 = extract<55:48>(v6974)
  t252 = extract<47:40>(v6974)
  t253 = extract<39:32>(v6974)
  t254 = extract<31:24>(v6974)
  t255 = extract<23:16>(v6974)
  t256 = extract<15:8>(v6974)
  t257 = extract<63:56>(v7067)
  t258 = extract<55:48>(v7067)
  t259 = extract<47:40>(v7067)
  t260 = extract<39:32>(v7067)
  t261 = extract<31:24>(v7067)
  t262 = extract<23:16>(v7067)
  t263 = extract<15:8>(v7067)
  t264 = extract<63:56>(v7299)
  t265 = extract<55:48>(v7299)
  t266 = extract<47:40>(v7299)
  t267 = extract<39:32>(v7299)
  t268 = extract<31:24>(v7299)
  t269 = extract<23:16>(v7299)
  t270 = extract<15:8>(v7299)
  t271 = extract<63:56>(v7257)
  t272 = extract<55:48>(v7257)
  t273 = extract<47:40>(v7257)
  t274 = extract<39:32>(v7257)
  t275 = extract<31:24>(v7257)
  t276 = extract<23:16>(v7257)
  t277 = extract<15:8>(v7257)
  t278 = extract<63:56>(v7291)
  t279 = extract<55:48>(v7291)
  t280 = extract<47:40>(v7291)
  t281 = extract<39:32>(v7291)
  t282 = extract<31:24>(v7291)
  t283 = extract<23:16>(v7291)
  t284 = extract<15:8>(v7291)
  t285 = (v7285 & v7434)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180b18bb7: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1812da29b: mov rbp, rsp
    rbp = v2770;

    // 0x1812da2a5: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2247;

    // 0x1812da2ad: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x1812da2bc: mov rsi, rcx
    rsi = v2796;

    // 0x1812da2bf: sub rsi, rdx
    rsi = t1;

    // 0x1812da2dd: mov r10, r8
    r10 = v2836;

    // 0x1812da2fc: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2398;

    // 0x1812da31f: mov r14, r8
    r14 = v2911;

    // 0x1812da33d: mov rax, rdi
    rax = v2946;

    // 0x1812da340: mov r9, rdi
    r9 = v2946;

    // 0x1812da35a: or r14, r10
    r14 = v2838;

    // 0x1812da361: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x1812da366: add rax, rdi
    rax = t2;

    // 0x1812da370: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x1812da378: add rax, rdi
    rax = t3;

    // 0x1812da3a0: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x1812da3a8: add rax, r9
    rax = t4;

    // 0x1812da3b2: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1812da3bd: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1812da3c6: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1812da3d2: mov r10, qword ptr [r12 + 0x50]
    r10 = v2234;

    // 0x1812da3d7: mov r13, qword ptr [r12 + 0xa0]
    r13 = v2055;

    // 0x1812da3e6: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x1812da404: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x1812da413: mov r15, qword ptr [r12 + 0x170]
    r15 = v2411;

    // 0x1812da41b: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x1812da434: mov r8, rax
    r8 = v3208;

    // 0x1812da447: mov r9, r8
    r9 = v3245;

    // 0x1812da44e: or rsi, r9
    rsi = v3212;

    // 0x1812da45c: sete bl
    rbx = t5;

    // 0x1812da47a: or rdx, rax
    rdx = v3302;

    // 0x1812da47d: mov rsi, rdx
    rsi = v3318;

    // 0x1812da4d3: mov rdx, r10
    rdx = v3139;

    // 0x1812da4dd: mov rdi, rcx
    rdi = v2796;

    // 0x1812da4f4: add rbx, rax
    rbx = v3415;

    // 0x1812da4f7: mov r9, rcx
    r9 = v2796;

    // 0x1812da501: mov rdi, rcx
    rdi = v2796;

    // 0x1812da504: sub rdi, r13
    rdi = t6;

    // 0x1812da571: imul r8, rsi
    r8 = v3595;

    // 0x1812da595: imul r10, qword ptr [rbp - 0x18]
    r10 = v3634;

    // 0x1812da5cc: add r8, r12
    r8 = v3700;

    // 0x1812da5d9: mov rsi, r11
    rsi = v2794;

    // 0x1812da5e3: mov r11, r15
    r11 = v3193;

    // 0x1812da5e6: mov r10, r15
    r10 = v3193;

    // 0x1812da60d: mov r13, rdx
    r13 = v3777;

    // 0x1812da617: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3195;

    // 0x1812da61b: sub rcx, rdx
    rcx = t7;

    // 0x1812da61e: mov rax, r14
    rax = v2987;

    // 0x1812da636: sub rcx, r10
    rcx = t8;

    // 0x1812da643: add rax, rcx
    rax = t9;

    // 0x1812da64a: add r10, rdx
    r10 = t10;

    // 0x1812da64d: add r10, rax
    r10 = v3856;

    // 0x1812da65e: mov r10, r15
    r10 = v3193;

    // 0x1812da661: xor r10, rsi
    r10 = v3883;

    // 0x1812da668: mov rcx, r10
    rcx = v3894;

    // 0x1812da66f: mov rax, r10
    rax = v3894;

    // 0x1812da686: mov r12, r15
    r12 = v3193;

    // 0x1812da689: xor r12, r10
    r12 = v3930;

    // 0x1812da690: mov rcx, r12
    rcx = v3941;

    // 0x1812da697: mov rdx, r12
    rdx = v3941;

    // 0x1812da6b6: mov r12, r15
    r12 = v3193;

    // 0x1812da6b9: xor r12, rsi
    r12 = v3985;

    // 0x1812da6c0: mov rcx, r12
    rcx = v3996;

    // 0x1812da6c7: mov r10, r12
    r10 = v3996;

    // 0x1812da6e0: add r14, r13
    r14 = v3785;

    // 0x1812da71d: mov rax, r11
    rax = v3742;

    // 0x1812da720: xor rax, r10
    rax = v4112;

    // 0x1812da727: mov rcx, rax
    rcx = v4123;

    // 0x1812da72e: mov r13, rax
    r13 = v4123;

    // 0x1812da738: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3357;

    // 0x1812da73c: mov rsi, qword ptr [rbp - 8]
    rsi = v3318;

    // 0x1812da744: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3141;

    // 0x1812da74b: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3387;

    // 0x1812da786: mov r9, r11
    r9 = v3742;

    // 0x1812da789: xor r9, rax
    r9 = v4245;

    // 0x1812da790: mov rcx, r9
    rcx = v4256;

    // 0x1812da797: mov r10, r9
    r10 = v4256;

    // 0x1812da7ab: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3518;

    // 0x1812da7d8: mov rsi, rcx
    rsi = v4355;

    // 0x1812da7e5: mov rdx, r11
    rdx = v3742;

    // 0x1812da7e8: xor rdx, rax
    rdx = v4359;

    // 0x1812da7ef: mov rcx, rdx
    rcx = v4370;

    // 0x1812da7f6: mov r9, rdx
    r9 = v4370;

    // 0x1812da80e: mov r8, rsi
    r8 = v4357;

    // 0x1812da829: mov rdx, r11
    rdx = v3742;

    // 0x1812da82c: xor rdx, rax
    rdx = v4443;

    // 0x1812da833: mov rcx, rdx
    rcx = v4454;

    // 0x1812da83a: mov rsi, rdx
    rsi = v4454;

    // 0x1812da858: mov rdx, r11
    rdx = v3742;

    // 0x1812da85b: xor rdx, rax
    rdx = v4501;

    // 0x1812da862: mov rcx, rdx
    rcx = v4512;

    // 0x1812da869: mov rdi, rdx
    rdi = v4512;

    // 0x1812da89b: mov r9, qword ptr [rbp - 0x28]
    r9 = v3563;

    // 0x1812da8a2: mov r13, qword ptr [rbp - 0x80]
    r13 = v2794;

    // 0x1812da8b3: sub rdi, r15
    rdi = v4594;

    // 0x1812da8bd: imul rdi, rdx
    rdi = v4596;

    // 0x1812da8d5: mov rdx, r11
    rdx = v3742;

    // 0x1812da8d8: xor rdx, rax
    rdx = v4637;

    // 0x1812da8df: mov rcx, rdx
    rcx = v4648;

    // 0x1812da8e6: mov r9, rdx
    r9 = v4648;

    // 0x1812da90c: mov r10, rcx
    r10 = v4712;

    // 0x1812da919: mov rdx, r11
    rdx = v3742;

    // 0x1812da91c: xor rdx, rax
    rdx = v4716;

    // 0x1812da923: mov rcx, rdx
    rcx = v4727;

    // 0x1812da92a: mov r9, rdx
    r9 = v4727;

    // 0x1812da93b: mov rbx, r10
    rbx = v4758;

    // 0x1812da94c: add rdi, r15
    rdi = v4617;

    // 0x1812da969: mov r8, r11
    r8 = v3742;

    // 0x1812da96c: xor r8, rdx
    r8 = v4822;

    // 0x1812da973: mov rcx, r8
    rcx = v4833;

    // 0x1812da97a: mov rsi, r8
    rsi = v4833;

    // 0x1812da988: add r10, rdi
    r10 = v4796;

    // 0x1812da99c: mov r8, r11
    r8 = v3742;

    // 0x1812da99f: mov rax, r11
    rax = v3742;

    // 0x1812da9a2: xor r8, rdx
    r8 = v4885;

    // 0x1812da9a9: mov rcx, r8
    rcx = v4898;

    // 0x1812da9b0: mov rdi, r8
    rdi = v4898;

    // 0x1812da9ce: mov r8, r11
    r8 = v3742;

    // 0x1812da9d1: xor r8, rdx
    r8 = v4945;

    // 0x1812da9d8: mov rcx, r8
    rcx = v4956;

    // 0x1812da9df: mov r9, r8
    r9 = v4956;

    // 0x1812da9e6: shr r9, cl
    r9 = v4971;

    // 0x1812daa10: mov r14, r13
    r14 = v4585;

    // 0x1812daa13: mov r8, qword ptr [rbp - 0x18]
    r8 = v2868;

    // 0x1812daa2f: imul rbx, rdi
    rbx = v5036;

    // 0x1812daa46: mov r8, r11
    r8 = v3742;

    // 0x1812daa49: xor r8, rdi
    r8 = v5077;

    // 0x1812daa50: mov rcx, r8
    rcx = v5088;

    // 0x1812daa57: mov r9, r8
    r9 = v5088;

    // 0x1812daa92: mov rdi, r11
    rdi = v3742;

    // 0x1812daa95: xor rdi, rdx
    rdi = v5158;

    // 0x1812daa9c: mov rcx, rdi
    rcx = v5169;

    // 0x1812daaa3: mov r8, rdi
    r8 = v5169;

    // 0x1812daabb: mov rcx, r8
    rcx = v5209;

    // 0x1812daadb: mov rdi, rax
    rdi = v4889;

    // 0x1812daade: xor rdi, rsi
    rdi = v5255;

    // 0x1812daae5: mov rcx, rdi
    rcx = v5266;

    // 0x1812daaec: mov r15, rdi
    r15 = v5266;

    // 0x1812dab00: mov r8, rax
    r8 = v4889;

    // 0x1812dab03: xor r8, rdx
    r8 = v5295;

    // 0x1812dab0a: mov rcx, r8
    rcx = v5306;

    // 0x1812dab11: mov r9, r8
    r9 = v5306;

    // 0x1812dab43: mov rsi, rax
    rsi = v4889;

    // 0x1812dab46: xor rsi, rdx
    rsi = v5373;

    // 0x1812dab4d: mov rcx, rsi
    rcx = v5384;

    // 0x1812dab54: mov rdi, rsi
    rdi = v5384;

    // 0x1812dab79: mov r9, qword ptr [rbp - 0x20]
    r9 = v2836;

    // 0x1812dab83: lea rsi, [rbx + r11]
    rsi = v5057;

    // 0x1812dabb9: mov r9, rax
    r9 = v4889;

    // 0x1812dabbc: xor r9, rdx
    r9 = v5508;

    // 0x1812dabc3: mov rcx, r9
    rcx = v5519;

    // 0x1812dabca: mov r14, r9
    r14 = v5519;

    // 0x1812dabee: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3810;

    // 0x1812dabf2: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3195;

    // 0x1812dabf6: mov rcx, qword ptr [rcx + rdx]
    rcx = v4169;

    // 0x1812dac08: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3864;

    // 0x1812dac25: xor rax, rdx
    rax = v5617;

    // 0x1812dac2c: mov rcx, rax
    rcx = v5626;

    // 0x1812dac33: mov r8, rax
    r8 = v5626;

    // 0x1812dac4d: sub r8, r11
    r8 = v5681;

    // 0x1812dac50: sub r8, rdi
    r8 = v5689;

    // 0x1812dac67: add rsi, rdi
    rsi = v5715;

    // 0x1812dac7b: add rcx, rax
    rcx = v5733;

    // 0x1812dac7e: mov rbx, rcx
    rbx = v5745;

    // 0x1812dac88: mov rax, qword ptr [rbp - 0x48]
    rax = v4216;

    // 0x1812dac90: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4099;

    // 0x1812daca1: mov rdi, qword ptr [rbp - 0x38]
    rdi = v4414;

    // 0x1812dacb3: add rdx, rax
    rdx = v5792;

    // 0x1812dacb6: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4604;

    // 0x1812dacba: imul rdx, rcx
    rdx = v5794;

    // 0x1812dacd2: mov rdx, qword ptr [rbp - 8]
    rdx = v4758;

    // 0x1812dacde: or rdx, rcx
    rdx = v5802;

    // 0x1812dace1: mov r11, rdx
    r11 = v5854;

    // 0x1812dace4: sub rax, r8
    rax = v5819;

    // 0x1812dacf4: mov r10, qword ptr [rbp - 0x28]
    r10 = v5044;

    // 0x1812dacf8: imul rcx, r10
    rcx = v5873;

    // 0x1812dad18: sub rax, rcx
    rax = v5898;

    // 0x1812dad28: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v5475;

    // 0x1812dad37: sub rax, rdx
    rax = v5931;

    // 0x1812dad4f: or r12, rcx
    r12 = v5949;

    // 0x1812dad52: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3167;

    // 0x1812dad59: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3126;

    // 0x1812dad60: sub rcx, rdx
    rcx = t11;

    // 0x1812dad63: mov rax, rsi
    rax = v5777;

    // 0x1812dad6d: imul rcx, rax
    rcx = v6010;

    // 0x1812dad71: add rdx, rcx
    rdx = t12;

    // 0x1812dad74: sub r9, rdx
    r9 = t13;

    // 0x1812dad77: imul r9, r10
    r9 = v6050;

    // 0x1812dad7b: add rcx, r9
    rcx = t14;

    // 0x1812dad7e: mov rax, qword ptr [rbp - 0xf0]
    rax = v3180;

    // 0x1812dad85: sub rax, rdx
    rax = t15;

    // 0x1812dad88: sub rax, r9
    rax = t16;

    // 0x1812dad8b: add r9, rdx
    r9 = t17;

    // 0x1812dad8e: neg rcx
    rcx = t18;

    // 0x1812dad95: mov r15, r13
    r15 = v5151;

    // 0x1812dad9c: sub rax, rcx
    rax = v6080;

    // 0x1812dad9f: add r9, rcx
    r9 = v6088;

    // 0x1812dadaa: add r9, rax
    r9 = v6129;

    // 0x1812dadad: mov r14, qword ptr [rbp - 0x88]
    r14 = v2673;

    // 0x1812dadc5: mov r9, qword ptr [rbp - 0x80]
    r9 = v2794;

    // 0x1812dadcc: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2928;

    // 0x1812dade0: mov rax, rdi
    rax = v5786;

    // 0x1812dade3: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3000;

    // 0x1812dadee: mov rcx, rbx
    rcx = v6207;

    // 0x1812dadf1: sub rcx, rax
    rcx = v6223;

    // 0x1812dadf4: mov r8, r11
    r8 = v5861;

    // 0x1812dadfe: imul rcx, r11
    rcx = v6225;

    // 0x1812dae02: mov rdi, qword ptr [rbp - 0x108]
    rdi = v3021;

    // 0x1812dae09: sub rdi, rax
    rdi = v6250;

    // 0x1812dae0c: sub rdi, rcx
    rdi = t19;

    // 0x1812dae0f: add rcx, rax
    rcx = v6246;

    // 0x1812dae1f: mov rax, rdx
    rax = v6195;

    // 0x1812dae2f: mov rdx, qword ptr [rbp - 0x110]
    rdx = v2881;

    // 0x1812dae40: imul rdi, r10
    rdi = v6260;

    // 0x1812dae44: sub rsi, rcx
    rsi = t20;

    // 0x1812dae47: sub rsi, rdi
    rsi = t21;

    // 0x1812dae4a: mov rax, r11
    rax = v6287;

    // 0x1812dae50: sub rax, rdi
    rax = t22;

    // 0x1812dae56: add rcx, rdi
    rcx = t23;

    // 0x1812dae5d: sub rax, rsi
    rax = v6356;

    // 0x1812dae60: add rcx, rsi
    rcx = v6372;

    // 0x1812dae6d: add rax, rsi
    rax = t24;

    // 0x1812dae74: add rcx, rax
    rcx = v6392;

    // 0x1812dae77: mov r13, r14
    r13 = v6160;

    // 0x1812dae8b: mov r12, r9
    r12 = v6186;

    // 0x1812dae8e: mov r14, qword ptr [rbp - 0x118]
    r14 = v3042;

    // 0x1812daeaf: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4414;

    // 0x1812daec1: mov r9, qword ptr [rbp - 0x120]
    r9 = v3081;

    // 0x1812daec8: add r9, rax
    r9 = t25;

    // 0x1812daecf: mov rax, rsi
    rax = v6458;

    // 0x1812daed2: sub rax, rcx
    rax = v6490;

    // 0x1812daed5: imul rax, r8
    rax = v6492;

    // 0x1812daed9: mov r10, qword ptr [rbp - 0xd8]
    r10 = v3498;

    // 0x1812daee7: sub r10, rcx
    r10 = v6506;

    // 0x1812daeed: mov r8, r10
    r8 = v6522;

    // 0x1812daefd: add rax, rcx
    rax = v6500;

    // 0x1812daf20: mov r8, qword ptr [rbp - 0x28]
    r8 = v5044;

    // 0x1812daf24: imul r10, r8
    r10 = v6534;

    // 0x1812daf28: sub r9, rax
    r9 = t26;

    // 0x1812daf2b: sub r9, r10
    r9 = t27;

    // 0x1812daf2e: mov rcx, rdx
    rcx = v6569;

    // 0x1812daf42: sub rcx, r9
    rcx = v6617;

    // 0x1812daf45: add rax, r9
    rax = v6633;

    // 0x1812daf5a: add rax, rcx
    rax = v6653;

    // 0x1812daf64: mov r14, qword ptr [rbp - 0x78]
    r14 = v3113;

    // 0x1812daf68: mov r10, qword ptr [rbp - 0x128]
    r10 = v3154;

    // 0x1812daf6f: sub r14, r10
    r14 = t28;

    // 0x1812daf72: mov rax, qword ptr [rbp - 0x70]
    rax = v6020;

    // 0x1812daf76: imul rax, r14
    rax = v6698;

    // 0x1812daf7a: mov r13, r14
    r13 = v6698;

    // 0x1812daf7d: mov r9, qword ptr [rbp - 0x30]
    r9 = v5587;

    // 0x1812daf81: sub r9, r10
    r9 = t29;

    // 0x1812daf84: sub r9, rax
    r9 = t30;

    // 0x1812daf87: imul r9, r8
    r9 = v6724;

    // 0x1812daf8b: add r9, rax
    r9 = t31;

    // 0x1812daf99: or rcx, qword ptr [rbp - 0x130]
    rcx = v2911;

    // 0x1812dafa0: mov rax, qword ptr [rbp - 0x60]
    rax = v5209;

    // 0x1812dafb8: add r10, r9
    r10 = t32;

    // 0x1812dafbb: sub r13, r9
    r13 = t33;

    // 0x1812dafc2: neg r9
    r9 = t34;

    // 0x1812dafc5: mov r8, r9
    r8 = v6811;

    // 0x1812dafc8: mov r9, qword ptr [rbp - 0x18]
    r9 = v5151;

    // 0x1812dafd0: or rcx, r9
    rcx = v6821;

    // 0x1812dafd7: or r9, qword ptr [rbp - 0x28]
    r9 = v5044;

    // 0x1812dafdb: mov rax, qword ptr [rbp - 0xa8]
    rax = v3060;

    // 0x1812dafe2: add rax, qword ptr [rbp - 0xa0]
    rax = t35;

    // 0x1812dafe9: mov r12, qword ptr [rbp - 0xb8]
    r12 = v5861;

    // 0x1812daff0: imul rsi, r12
    rsi = v6458;

    // 0x1812daff4: sub rax, rsi
    rax = t36;

    // 0x1812db001: add rax, r13
    rax = t37;

    // 0x1812db004: imul rax, r9
    rax = v6871;

    // 0x1812db00b: sub rdx, rax
    rdx = t38;

    // 0x1812db018: add rdx, r13
    rdx = t39;

    // 0x1812db01e: add rsi, rax
    rsi = t40;

    // 0x1812db021: mov r15, qword ptr [rbp - 0x20]
    r15 = v5999;

    // 0x1812db029: add rsi, rdx
    rsi = v6917;

    // 0x1812db02c: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2673;

    // 0x1812db03a: add r10, r8
    r10 = v6784;

    // 0x1812db03d: mov rax, qword ptr [rbp - 0x78]
    rax = v6792;

    // 0x1812db041: sub rax, r8
    rax = v6960;

    // 0x1812db048: add rax, r10
    rax = v6952;

    // 0x1812db052: mov rsi, rdx
    rsi = v6939;

    // 0x1812db055: imul rbx, r12
    rbx = v6207;

    // 0x1812db059: mov rdx, qword ptr [rbp - 0x140]
    rdx = v2968;

    // 0x1812db060: add rdx, qword ptr [rbp - 0x138]
    rdx = t41;

    // 0x1812db067: sub rdx, rbx
    rdx = t42;

    // 0x1812db06a: imul rdx, r9
    rdx = v7009;

    // 0x1812db071: sub r11, rdx
    r11 = t43;

    // 0x1812db07e: add r11, rax
    r11 = t44;

    // 0x1812db085: add rbx, rdx
    rbx = t45;

    // 0x1812db08c: add rbx, r11
    rbx = v7055;

    // 0x1812db08f: mov r12, rsi
    r12 = v6993;

    // 0x1812db099: or rcx, r15
    rcx = v6925;

    // 0x1812db0a4: add rcx, qword ptr [rbp - 0xd0]
    rcx = v3777;

    // 0x1812db0b2: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4048;

    // 0x1812db0cd: add rax, r14
    rax = v7130;

    // 0x1812db0d7: add rdi, qword ptr [rbp - 0xf8]
    rdi = v3139;

    // 0x1812db0e2: add rdi, qword ptr [rbp - 0x50]
    rdi = v7165;

    // 0x1812db0ea: add rdi, qword ptr [rbp - 8]
    rdi = v7181;

    // 0x1812db0ee: add rdi, qword ptr [rbp - 0x48]
    rdi = v7189;

    // 0x1812db0f2: add rdi, qword ptr [rbp - 0x40]
    rdi = v7197;

    // 0x1812db111: pop rbp
    rbp = v2057;

    // 0x1803e2346: mov rsp, r12
    rsp = v7075;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6152;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6414;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6675;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6931;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6974;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7067;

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
    rax = v7099;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v7273;

    // 0x18014a178: mov rax, rcx
    rax = v7271;

    // 0x18014a185: mov rsi, rcx
    rsi = v7271;

    // 0x18014a188: imul rsi, r11
    rsi = t46;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7379;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t47;

    // 0x18014a193: mov rcx, rsi
    rcx = v7379;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t48;

    // 0x18014a19a: shr rdx, cl
    rdx = t49;

    // 0x18014a19d: xor rdx, rsi
    rdx = t50;

    // 0x18014a1a0: imul rdx, r11
    rdx = t51;

    // 0x18014a1a4: xor rdx, rax
    rdx = t52;

    // 0x18014a1b1: imul rax, rdx
    rax = t53;

    // 0x18014a1bf: xor rcx, rax
    rcx = t54;

    // 0x18014a1d1: imul rdx, rax
    rdx = t55;

    // 0x18014a1df: xor rsi, rdx
    rsi = t56;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7434;

    // 0x18014a1ea: mov rax, r11
    rax = v7464;

    // 0x18014a1ed: mul r10
    rax = t57;
    rdx = t58;

    // 0x18014a1f0: div r8
    rax = t59;
    rdx = t60;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t61;
    *(uint8_t*)0x7fff001fee4e = t62;
    *(uint8_t*)0x7fff001fee4d = t63;
    *(uint8_t*)0x7fff001fee4c = t64;
    *(uint8_t*)0x7fff001fee4b = t65;
    *(uint8_t*)0x7fff001fee4a = t66;
    *(uint8_t*)0x7fff001fee49 = t67;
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
    *(uint8_t*)0x7fff001fee7f = t68;
    *(uint8_t*)0x7fff001fee7e = t69;
    *(uint8_t*)0x7fff001fee7d = t70;
    *(uint8_t*)0x7fff001fee7c = t71;
    *(uint8_t*)0x7fff001fee7b = t72;
    *(uint8_t*)0x7fff001fee7a = t73;
    *(uint8_t*)0x7fff001fee79 = t74;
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
    *(uint8_t*)0x7fff001fee27 = t75;
    *(uint8_t*)0x7fff001fee26 = t76;
    *(uint8_t*)0x7fff001fee25 = t77;
    *(uint8_t*)0x7fff001fee24 = t78;
    *(uint8_t*)0x7fff001fee23 = t79;
    *(uint8_t*)0x7fff001fee22 = t80;
    *(uint8_t*)0x7fff001fee21 = t81;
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
    *(uint8_t*)0x7fff001feebf = t82;
    *(uint8_t*)0x7fff001feebe = t83;
    *(uint8_t*)0x7fff001feebd = t84;
    *(uint8_t*)0x7fff001feebc = t85;
    *(uint8_t*)0x7fff001feebb = t86;
    *(uint8_t*)0x7fff001feeba = t87;
    *(uint8_t*)0x7fff001feeb9 = t88;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t89;
    *(uint8_t*)0x7fff001feec6 = t90;
    *(uint8_t*)0x7fff001feec5 = t91;
    *(uint8_t*)0x7fff001feec4 = t92;
    *(uint8_t*)0x7fff001feec3 = t93;
    *(uint8_t*)0x7fff001feec2 = t94;
    *(uint8_t*)0x7fff001feec1 = t95;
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
    *(uint8_t*)0x7fff001feee7 = t96;
    *(uint8_t*)0x7fff001feee6 = t97;
    *(uint8_t*)0x7fff001feee5 = t98;
    *(uint8_t*)0x7fff001feee4 = t99;
    *(uint8_t*)0x7fff001feee3 = t100;
    *(uint8_t*)0x7fff001feee2 = t101;
    *(uint8_t*)0x7fff001feee1 = t102;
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
    *(uint8_t*)0x7fff001feeff = t103;
    *(uint8_t*)0x7fff001feefe = t104;
    *(uint8_t*)0x7fff001feefd = t105;
    *(uint8_t*)0x7fff001feefc = t106;
    *(uint8_t*)0x7fff001feefb = t107;
    *(uint8_t*)0x7fff001feefa = t108;
    *(uint8_t*)0x7fff001feef9 = t109;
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
    *(uint8_t*)0x7fff001fef0f = t110;
    *(uint8_t*)0x7fff001fef0e = t111;
    *(uint8_t*)0x7fff001fef0d = t112;
    *(uint8_t*)0x7fff001fef0c = t113;
    *(uint8_t*)0x7fff001fef0b = t114;
    *(uint8_t*)0x7fff001fef0a = t115;
    *(uint8_t*)0x7fff001fef09 = t116;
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
    *(uint8_t*)0x7fff001fef37 = t117;
    *(uint8_t*)0x7fff001fef36 = t118;
    *(uint8_t*)0x7fff001fef35 = t119;
    *(uint8_t*)0x7fff001fef34 = t120;
    *(uint8_t*)0x7fff001fef33 = t121;
    *(uint8_t*)0x7fff001fef32 = t122;
    *(uint8_t*)0x7fff001fef31 = t123;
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
    *(uint8_t*)0x7fff001fef67 = t124;
    *(uint8_t*)0x7fff001fef66 = t125;
    *(uint8_t*)0x7fff001fef65 = t126;
    *(uint8_t*)0x7fff001fef64 = t127;
    *(uint8_t*)0x7fff001fef63 = t128;
    *(uint8_t*)0x7fff001fef62 = t129;
    *(uint8_t*)0x7fff001fef61 = t130;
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
    *(uint8_t*)0x7fff001fef7f = t131;
    *(uint8_t*)0x7fff001fef7e = t132;
    *(uint8_t*)0x7fff001fef7d = t133;
    *(uint8_t*)0x7fff001fef7c = t134;
    *(uint8_t*)0x7fff001fef7b = t135;
    *(uint8_t*)0x7fff001fef7a = t136;
    *(uint8_t*)0x7fff001fef79 = t137;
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
    *(uint8_t*)0x7fff001fefbf = t138;
    *(uint8_t*)0x7fff001fefbe = t139;
    *(uint8_t*)0x7fff001fefbd = t140;
    *(uint8_t*)0x7fff001fefbc = t141;
    *(uint8_t*)0x7fff001fefbb = t142;
    *(uint8_t*)0x7fff001fefba = t143;
    *(uint8_t*)0x7fff001fefb9 = t144;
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

    // 0x1803e986a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180b18bc8: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180b18bd9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1812da29a: push rbp
    *(uint8_t*)0x7fff001fee37 = t138;
    *(uint8_t*)0x7fff001fee36 = t139;
    *(uint8_t*)0x7fff001fee35 = t140;
    *(uint8_t*)0x7fff001fee34 = t141;
    *(uint8_t*)0x7fff001fee33 = t142;
    *(uint8_t*)0x7fff001fee32 = t143;
    *(uint8_t*)0x7fff001fee31 = t144;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1812da2c2: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t145;
    *(uint8_t*)0x7fff001fecfe = t146;
    *(uint8_t*)0x7fff001fecfd = t147;
    *(uint8_t*)0x7fff001fecfc = t148;
    *(uint8_t*)0x7fff001fecfb = t149;
    *(uint8_t*)0x7fff001fecfa = t150;
    *(uint8_t*)0x7fff001fecf9 = t151;
    *(uint64_t*)0x7fff001fecf8 = v2792;

    // 0x1812da2d6: cmp r11, rax
    *(bytes<0>*)<sym> = 0xf70bee952a43836e;

    // 0x1812da2e0: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2836;

    // 0x1812da2f1: cmp r11, rax
    *(bytes<0>*)<sym> = 0x19e19efc9462030c;

    // 0x1812da2f8: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2868;

    // 0x1812da304: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xf0;
    *(uint64_t*)0x7fff001fed20 = v2881;

    // 0x1812da318: cmp r11, rax
    *(bytes<0>*)<sym> = 0x19e19efc9462030b;

    // 0x1812da322: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v2911;

    // 0x1812da336: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v2928;

    // 0x1812da353: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0xa0;
    *(uint8_t*)0x7fff001fecf6 = 0x4e;
    *(uint8_t*)0x7fff001fecf5 = 0xb3;
    *(uint8_t*)0x7fff001fecf4 = 0x98;
    *(uint8_t*)0x7fff001fecf3 = 0x5b;
    *(uint8_t*)0x7fff001fecf2 = 0x15;
    *(uint8_t*)0x7fff001fecf1 = 0x71;
    *(uint64_t*)0x7fff001fecf0 = v2968;

    // 0x1812da369: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t152;
    *(uint8_t*)0x7fff001fed36 = t153;
    *(uint8_t*)0x7fff001fed35 = t154;
    *(uint8_t*)0x7fff001fed34 = t155;
    *(uint8_t*)0x7fff001fed33 = t156;
    *(uint8_t*)0x7fff001fed32 = t157;
    *(uint8_t*)0x7fff001fed31 = t158;
    *(uint64_t*)0x7fff001fed30 = v3000;

    // 0x1812da37b: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t159;
    *(uint8_t*)0x7fff001fed2e = t160;
    *(uint8_t*)0x7fff001fed2d = t161;
    *(uint8_t*)0x7fff001fed2c = t162;
    *(uint8_t*)0x7fff001fed2b = t163;
    *(uint8_t*)0x7fff001fed2a = t164;
    *(uint8_t*)0x7fff001fed29 = t165;
    *(uint64_t*)0x7fff001fed28 = v3021;

    // 0x1812da38f: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x8d;
    *(uint8_t*)0x7fff001fed1e = 0xdc;
    *(uint8_t*)0x7fff001fed1d = 0xe3;
    *(uint8_t*)0x7fff001fed1c = 0xd5;
    *(uint8_t*)0x7fff001fed1b = 0x27;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0xae;
    *(uint64_t*)0x7fff001fed18 = v3042;

    // 0x1812da399: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0x72;
    *(uint8_t*)0x7fff001fed8e = 0x22;
    *(uint8_t*)0x7fff001fed8d = 0x9c;
    *(uint8_t*)0x7fff001fed8c = 0x2b;
    *(uint8_t*)0x7fff001fed8b = 0xd8;
    *(uint8_t*)0x7fff001fed8a = 0xdf;
    *(uint8_t*)0x7fff001fed89 = 0x61;
    *(uint64_t*)0x7fff001fed88 = v3060;

    // 0x1812da3ab: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t166;
    *(uint8_t*)0x7fff001fed16 = t167;
    *(uint8_t*)0x7fff001fed15 = t168;
    *(uint8_t*)0x7fff001fed14 = t169;
    *(uint8_t*)0x7fff001fed13 = t170;
    *(uint8_t*)0x7fff001fed12 = t171;
    *(uint8_t*)0x7fff001fed11 = t172;
    *(uint64_t*)0x7fff001fed10 = v3081;

    // 0x1812da3b6: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x6b;
    *(uint8_t*)0x7fff001fed86 = 0x57;
    *(uint8_t*)0x7fff001fed85 = 0xf4;
    *(uint8_t*)0x7fff001fed84 = 0x44;
    *(uint8_t*)0x7fff001fed83 = 0x28;
    *(uint8_t*)0x7fff001fed82 = 0x29;
    *(uint8_t*)0x7fff001fed81 = 0xf9;
    *(uint64_t*)0x7fff001fed80 = v3100;

    // 0x1812da3c2: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t173;
    *(uint8_t*)0x7fff001fedbe = t174;
    *(uint8_t*)0x7fff001fedbd = t175;
    *(uint8_t*)0x7fff001fedbc = t176;
    *(uint8_t*)0x7fff001fedbb = t177;
    *(uint8_t*)0x7fff001fedba = t178;
    *(uint8_t*)0x7fff001fedb9 = t179;
    *(uint64_t*)0x7fff001fedb8 = v3113;

    // 0x1812da3cb: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t180;
    *(uint8_t*)0x7fff001fed4e = t181;
    *(uint8_t*)0x7fff001fed4d = t182;
    *(uint8_t*)0x7fff001fed4c = t183;
    *(uint8_t*)0x7fff001fed4b = t184;
    *(uint8_t*)0x7fff001fed4a = t185;
    *(uint8_t*)0x7fff001fed49 = t186;
    *(uint64_t*)0x7fff001fed48 = v3126;

    // 0x1812da3df: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = t187;
    *(uint8_t*)0x7fff001fed96 = t188;
    *(uint8_t*)0x7fff001fed95 = t189;
    *(uint8_t*)0x7fff001fed94 = t190;
    *(uint8_t*)0x7fff001fed93 = t191;
    *(uint8_t*)0x7fff001fed92 = t192;
    *(uint8_t*)0x7fff001fed91 = t193;
    *(uint64_t*)0x7fff001fed90 = v3141;

    // 0x1812da3ee: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t194;
    *(uint8_t*)0x7fff001fed0e = t195;
    *(uint8_t*)0x7fff001fed0d = t196;
    *(uint8_t*)0x7fff001fed0c = t197;
    *(uint8_t*)0x7fff001fed0b = t198;
    *(uint8_t*)0x7fff001fed0a = t199;
    *(uint8_t*)0x7fff001fed09 = t200;
    *(uint64_t*)0x7fff001fed08 = v3154;

    // 0x1812da3fd: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x60;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x4;
    *(uint64_t*)0x7fff001fed50 = v3167;

    // 0x1812da40c: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t201;
    *(uint8_t*)0x7fff001fed46 = t202;
    *(uint8_t*)0x7fff001fed45 = t203;
    *(uint8_t*)0x7fff001fed44 = t204;
    *(uint8_t*)0x7fff001fed43 = t205;
    *(uint8_t*)0x7fff001fed42 = t206;
    *(uint8_t*)0x7fff001fed41 = t207;
    *(uint64_t*)0x7fff001fed40 = v3180;

    // 0x1812da423: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t208;
    *(uint8_t*)0x7fff001fee06 = t209;
    *(uint8_t*)0x7fff001fee05 = t210;
    *(uint8_t*)0x7fff001fee04 = t211;
    *(uint8_t*)0x7fff001fee03 = t212;
    *(uint8_t*)0x7fff001fee02 = t213;
    *(uint8_t*)0x7fff001fee01 = t214;
    *(uint64_t*)0x7fff001fee00 = v3195;

    // 0x1812da43d: cmp esi, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812da455: test r8d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812da480: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v3318;

    // 0x1812da4a1: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3357;

    // 0x1812da4bf: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v3387;

    // 0x1812da4d6: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x7f;
    *(uint8_t*)0x7fff001fed3a = 0xff;
    *(uint8_t*)0x7fff001fed39 = 0xb6;
    *(uint64_t*)0x7fff001fed38 = v3139;

    // 0x1812da518: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x86;
    *(uint8_t*)0x7fff001fed5e = 0x49;
    *(uint8_t*)0x7fff001fed5d = 0x79;
    *(uint8_t*)0x7fff001fed5c = 0xa4;
    *(uint8_t*)0x7fff001fed5b = 0x92;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0xac;
    *(uint64_t*)0x7fff001fed58 = v3498;

    // 0x1812da52c: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3518;

    // 0x1812da549: cmp r11, r8
    *(bytes<0>*)<sym> = 0x3cc4d96ef954fb72;

    // 0x1812da550: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3563;

    // 0x1812da5ad: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x1812da5dc: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0x92;
    *(uint8_t*)0x7fff001fedb6 = 0x32;
    *(uint8_t*)0x7fff001fedb5 = 0x4;
    *(uint8_t*)0x7fff001fedb4 = 0xf2;
    *(uint8_t*)0x7fff001fedb3 = 0x75;
    *(uint8_t*)0x7fff001fedb2 = 0xd4;
    *(uint8_t*)0x7fff001fedb1 = 0xcc;
    *(uint64_t*)0x7fff001fedb0 = v2794;

    // 0x1812da5f9: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0xff;
    *(uint8_t*)0x7fff001fed9e = 0xff;
    *(uint8_t*)0x7fff001fed9d = 0xff;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x34;
    *(uint8_t*)0x7fff001fed9a = 0x71;
    *(uint8_t*)0x7fff001fed99 = 0x4c;
    *(uint64_t*)0x7fff001fed98 = v3756;

    // 0x1812da610: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0xcb;
    *(uint8_t*)0x7fff001fed62 = 0x8e;
    *(uint8_t*)0x7fff001fed61 = 0xb3;
    *(uint64_t*)0x7fff001fed60 = v3777;

    // 0x1812da625: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3810;

    // 0x1812da650: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t215;
    *(uint8_t*)0x7fff001fede6 = t216;
    *(uint8_t*)0x7fff001fede5 = t217;
    *(uint8_t*)0x7fff001fede4 = t218;
    *(uint8_t*)0x7fff001fede3 = t219;
    *(uint8_t*)0x7fff001fede2 = t220;
    *(uint8_t*)0x7fff001fede1 = t221;
    *(uint64_t*)0x7fff001fede0 = v3864;

    // 0x1812da6e6: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x15;
    *(uint8_t*)0x7fff001feda6 = 0xe0;
    *(uint8_t*)0x7fff001feda5 = 0x93;
    *(uint8_t*)0x7fff001feda4 = 0x35;
    *(uint8_t*)0x7fff001feda3 = 0xc;
    *(uint8_t*)0x7fff001feda2 = 0x7d;
    *(uint8_t*)0x7fff001feda1 = 0x89;
    *(uint64_t*)0x7fff001feda0 = v4048;

    // 0x1812da70f: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v4099;

    // 0x1812da740: mov qword ptr [r9 + rsi], rcx
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x80;
    *(uint8_t*)0x1a = 0x31;
    *(uint8_t*)0x19 = 0xfc;
    *(uint64_t*)0x18 = v4152;

    // 0x1812da74f: mov qword ptr [rdi + rcx], rsi
    *(uint8_t*)0x7 = 0x2f;
    *(uint8_t*)0x6 = 0x84;
    *(uint8_t*)0x5 = 0x89;
    *(uint8_t*)0x4 = 0xcd;
    *(uint8_t*)0x3 = 0x83;
    *(uint8_t*)0x2 = 0x59;
    *(uint8_t*)0x1 = 0xee;
    *(uint64_t*)0x0 = v4169;

    // 0x1812da76f: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4216;

    // 0x1812da7af: mov qword ptr [rcx + rbx], rsi
    *(uint8_t*)0x180320adf = 0x0;
    *(uint8_t*)0x180320ade = 0x0;
    *(uint8_t*)0x180320add = 0x0;
    *(uint8_t*)0x180320adc = 0x0;
    *(uint8_t*)0x180320adb = 0x85;
    *(uint8_t*)0x180320ada = 0xd3;
    *(uint8_t*)0x180320ad9 = 0x4f;
    *(uint64_t*)0x180320ad8 = v4287;

    // 0x1812da7cb: cmp r10, rax
    *(bytes<0>*)<sym> = 0xb5bcf90b1f20a294;

    // 0x1812da7d1: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v4342;

    // 0x1812da80a: mov qword ptr [rcx + r8], r14
    *(uint8_t*)0x180320ae7 = 0x0;
    *(uint8_t*)0x180320ae6 = 0x0;
    *(uint8_t*)0x180320ae5 = 0x0;
    *(uint8_t*)0x180320ae4 = 0x0;
    *(uint8_t*)0x180320ae3 = 0xcb;
    *(uint8_t*)0x180320ae2 = 0x8e;
    *(uint8_t*)0x180320ae1 = 0xb3;
    *(uint64_t*)0x180320ae0 = v4040;

    // 0x1812da814: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4414;

    // 0x1812da8b9: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4604;

    // 0x1812da906: cmp r9, rax
    *(bytes<0>*)<sym> = 0xb454ab4808473ea7;

    // 0x1812da93e: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v4758;

    // 0x1812daa2b: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5044;

    // 0x1812daa75: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x29a1f5d2604da237;

    // 0x1812daab7: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x9e;
    *(uint8_t*)0x7fff001fedd6 = 0x24;
    *(uint8_t*)0x7fff001fedd5 = 0x66;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0xf3;
    *(uint8_t*)0x7fff001fedd2 = 0x23;
    *(uint8_t*)0x7fff001fedd1 = 0x4;
    *(uint64_t*)0x7fff001fedd0 = v5209;

    // 0x1812dab9a: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5475;

    // 0x1812dabeb: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x92232ea0013ffa0;

    // 0x1812dabfa: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x2f;
    *(uint8_t*)0x7fff001fee06 = 0x84;
    *(uint8_t*)0x7fff001fee05 = 0x89;
    *(uint8_t*)0x7fff001fee04 = 0xcd;
    *(uint8_t*)0x7fff001fee03 = 0x83;
    *(uint8_t*)0x7fff001fee02 = 0x59;
    *(uint8_t*)0x7fff001fee01 = 0xee;
    *(uint64_t*)0x7fff001fee00 = v5587;

    // 0x1812dac81: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x15;
    *(uint8_t*)0x7fff001fed76 = 0xe6;
    *(uint8_t*)0x7fff001fed75 = 0xe2;
    *(uint8_t*)0x7fff001fed74 = 0xad;
    *(uint8_t*)0x7fff001fed73 = 0x21;
    *(uint8_t*)0x7fff001fed72 = 0xaa;
    *(uint8_t*)0x7fff001fed71 = 0xa8;
    *(uint64_t*)0x7fff001fed70 = v5745;

    // 0x1812dacbe: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x65;
    *(uint8_t*)0x7fff001fedde = 0x87;
    *(uint8_t*)0x7fff001feddd = 0x21;
    *(uint8_t*)0x7fff001feddc = 0xd3;
    *(uint8_t*)0x7fff001feddb = 0x4c;
    *(uint8_t*)0x7fff001fedda = 0x21;
    *(uint8_t*)0x7fff001fedd9 = 0x2d;
    *(uint64_t*)0x7fff001fedd8 = v5804;

    // 0x1812dacda: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5839;

    // 0x1812dacfc: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x22;
    *(uint8_t*)0x7fff001fee26 = 0x80;
    *(uint8_t*)0x7fff001fee25 = 0xd7;
    *(uint8_t*)0x7fff001fee24 = 0x2b;
    *(uint8_t*)0x7fff001fee23 = 0x78;
    *(uint8_t*)0x7fff001fee22 = 0xbc;
    *(uint8_t*)0x7fff001fee21 = 0x33;
    *(uint64_t*)0x7fff001fee20 = v5883;

    // 0x1812dad14: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5916;

    // 0x1812dad33: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5951;

    // 0x1812dad4b: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5984;

    // 0x1812dad69: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6020;

    // 0x1812dad98: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5151;

    // 0x1812dada6: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5999;

    // 0x1812dadb4: mov qword ptr [r14], rbx
    *(uint8_t*)0x7fff001fee47 = 0x15;
    *(uint8_t*)0x7fff001fee46 = 0xe6;
    *(uint8_t*)0x7fff001fee45 = 0xe2;
    *(uint8_t*)0x7fff001fee44 = 0xad;
    *(uint8_t*)0x7fff001fee43 = 0x21;
    *(uint8_t*)0x7fff001fee42 = 0xaa;
    *(uint8_t*)0x7fff001fee41 = 0xa8;
    *(uint64_t*)0x7fff001fee40 = v5753;

    // 0x1812dadb7: mov qword ptr [r14 + 0x38], r9
    *(uint8_t*)0x7fff001fee7f = t222;
    *(uint8_t*)0x7fff001fee7e = t223;
    *(uint8_t*)0x7fff001fee7d = t224;
    *(uint8_t*)0x7fff001fee7c = t225;
    *(uint8_t*)0x7fff001fee7b = t226;
    *(uint8_t*)0x7fff001fee7a = t227;
    *(uint8_t*)0x7fff001fee79 = t228;
    *(uint64_t*)0x7fff001fee78 = v6152;

    // 0x1812dadf7: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5861;

    // 0x1812dae3c: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = 0x5f;
    *(uint8_t*)0x7fff001fedce = 0xb1;
    *(uint8_t*)0x7fff001fedcd = 0x4c;
    *(uint8_t*)0x7fff001fedcc = 0x67;
    *(uint8_t*)0x7fff001fedcb = 0xa4;
    *(uint8_t*)0x7fff001fedca = 0xea;
    *(uint8_t*)0x7fff001fedc9 = 0x8e;
    *(uint64_t*)0x7fff001fedc8 = v6307;

    // 0x1812dae7a: mov qword ptr [r14 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t229;
    *(uint8_t*)0x7fff001feebe = t230;
    *(uint8_t*)0x7fff001feebd = t231;
    *(uint8_t*)0x7fff001feebc = t232;
    *(uint8_t*)0x7fff001feebb = t233;
    *(uint8_t*)0x7fff001feeba = t234;
    *(uint8_t*)0x7fff001feeb9 = t235;
    *(uint64_t*)0x7fff001feeb8 = v6414;

    // 0x1812daf5d: mov qword ptr [r13 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x85;
    *(uint8_t*)0x7fff001feec2 = 0xd3;
    *(uint8_t*)0x7fff001feec1 = 0x4f;
    *(uint64_t*)0x7fff001feec0 = v6675;

    // 0x1812dafbe: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = t236;
    *(uint8_t*)0x7fff001fedbe = t237;
    *(uint8_t*)0x7fff001fedbd = t238;
    *(uint8_t*)0x7fff001fedbc = t239;
    *(uint8_t*)0x7fff001fedbb = t240;
    *(uint8_t*)0x7fff001fedba = t241;
    *(uint8_t*)0x7fff001fedb9 = t242;
    *(uint64_t*)0x7fff001fedb8 = v6792;

    // 0x1812db033: mov qword ptr [rdx + 0xa0], rsi
    *(uint8_t*)0x7fff001feee7 = t243;
    *(uint8_t*)0x7fff001feee6 = t244;
    *(uint8_t*)0x7fff001feee5 = t245;
    *(uint8_t*)0x7fff001feee4 = t246;
    *(uint8_t*)0x7fff001feee3 = t247;
    *(uint8_t*)0x7fff001feee2 = t248;
    *(uint8_t*)0x7fff001feee1 = t249;
    *(uint64_t*)0x7fff001feee0 = v6931;

    // 0x1812db04b: mov qword ptr [rdx + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t250;
    *(uint8_t*)0x7fff001fef0e = t251;
    *(uint8_t*)0x7fff001fef0d = t252;
    *(uint8_t*)0x7fff001fef0c = t253;
    *(uint8_t*)0x7fff001fef0b = t254;
    *(uint8_t*)0x7fff001fef0a = t255;
    *(uint8_t*)0x7fff001fef09 = t256;
    *(uint64_t*)0x7fff001fef08 = v6974;

    // 0x1812db092: mov qword ptr [rsi + 0xf0], rbx
    *(uint8_t*)0x7fff001fef37 = t257;
    *(uint8_t*)0x7fff001fef36 = t258;
    *(uint8_t*)0x7fff001fef35 = t259;
    *(uint8_t*)0x7fff001fef34 = t260;
    *(uint8_t*)0x7fff001fef33 = t261;
    *(uint8_t*)0x7fff001fef32 = t262;
    *(uint8_t*)0x7fff001fef31 = t263;
    *(uint64_t*)0x7fff001fef30 = v7067;

    // 0x1812db0ab: mov qword ptr [rsi + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0xcb;
    *(uint8_t*)0x7fff001fefb2 = 0x8e;
    *(uint8_t*)0x7fff001fefb1 = 0xb3;
    *(uint64_t*)0x7fff001fefb0 = v7099;

    // 0x1812db0d0: mov qword ptr [rsi + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xe0;
    *(uint8_t*)0x7fff001fefde = 0xfc;
    *(uint8_t*)0x7fff001fefdd = 0xd3;
    *(uint8_t*)0x7fff001fefdc = 0xea;
    *(uint8_t*)0x7fff001fefdb = 0x26;
    *(uint8_t*)0x7fff001fefda = 0x35;
    *(uint8_t*)0x7fff001fefd9 = 0x19;
    *(uint64_t*)0x7fff001fefd8 = v7138;

    // 0x1803e2349: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x23;
    *(uint64_t*)0x7fff001fee38 = 0x1803e234e;

    // 0x1803e2356: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x23;
    *(uint64_t*)0x7fff001feff8 = 0x1803e235b;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t264;
    *(uint8_t*)0x7fff001feff6 = t265;
    *(uint8_t*)0x7fff001feff5 = t266;
    *(uint8_t*)0x7fff001feff4 = t267;
    *(uint8_t*)0x7fff001feff3 = t268;
    *(uint8_t*)0x7fff001feff2 = t269;
    *(uint8_t*)0x7fff001feff1 = t270;
    *(uint64_t*)0x7fff001feff0 = v7299;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t271;
    *(uint8_t*)0x7fff001fefee = t272;
    *(uint8_t*)0x7fff001fefed = t273;
    *(uint8_t*)0x7fff001fefec = t274;
    *(uint8_t*)0x7fff001fefeb = t275;
    *(uint8_t*)0x7fff001fefea = t276;
    *(uint8_t*)0x7fff001fefe9 = t277;
    *(uint64_t*)0x7fff001fefe8 = v7257;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t278;
    *(uint8_t*)0x7fff001fefe6 = t279;
    *(uint8_t*)0x7fff001fefe5 = t280;
    *(uint8_t*)0x7fff001fefe4 = t281;
    *(uint8_t*)0x7fff001fefe3 = t282;
    *(uint8_t*)0x7fff001fefe2 = t283;
    *(uint8_t*)0x7fff001fefe1 = t284;
    *(uint64_t*)0x7fff001fefe0 = v7291;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v7285;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t285;
```
