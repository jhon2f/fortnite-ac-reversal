# Devirtualized pseudocode — chain bdll_1803a51c3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803a51c3` |
| seed | `0x3867b9d89a630a67` |
| insns_emulated | `925` |
| expected_insns | `833` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 816 |
| raw mem_writes | 1150 |
| stmts after lifting | 1966 |
| constant-only writes before fold | 1265 |
| constant-only writes after fold  | 1265 |
| byte-stores coalesced | 112 |
| stmts killed by DCE | 618 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.06 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0x3963ab3b67663423
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v2800 - v2794)
    t2 = (v2937 + v2918)
    t3 = (v2958 + v2918)
    t4 = (v3033 + v3014)
    t5 = (v3368 - v3095)
    t6 = (v2798 - v3844)
    t7 = (v3846 - v3862)
    t8 = (v3877 + v3869)
    t9 = (v3862 + v3844)
   t10 = (v5768 - v5766)
   t11 = (v5816 - v5808)
   t12 = -(v5808)
   t13 = (v5808 + v5826)
   t14 = (v5830 - v5826)
   t15 = (v5838 + v5875)
   t16 = (v5854 + v5875)
   t17 = -(v5887)
   t18 = (v5981 - v5937)
   t19 = (v6031 - v5937)
   t20 = (v6055 - v6049)
   t21 = (v6079 + v6049)
   t22 = (v6124 + v3095)
   t23 = (v6205 - v6306)
   t24 = (v6306 + v6215)
   t25 = (v6351 - v6349)
   t26 = (v6377 - v6365)
   t27 = (v6391 - v6365)
   t28 = (v6393 - v6387)
   t29 = (v6365 + v6387)
   t30 = (v6413 + v6409)
   t31 = (v6421 + v6409)
   t32 = -(v6437)
   t33 = (v6465 + v2794)
   t34 = (v6467 - v5937)
   t35 = (v5963 - v6483)
   t36 = (v6483 + v6071)
   t37 = (v6375 - v6564)
   t38 = (v6574 + v6564)
   t39 = concat(extract<63:8>(v6564), 0x0)
   t40 = concat(extract<63:8>(v6578), 0x1)
   t41 = concat(extract<63:8>(v6578), 0x0)
   t42 = (v7146 * v7144)
   t43 = (v7152 >> 0x20)
   t44 = (v7161 >> 0x3c)
   t45 = (v7154 >> (zext<64>(extract<7:0>(v7163)) & 0x3f))
   t46 = (v7170 ^ v7148)
   t47 = (v7177 * v7144)
   t48 = (v7184 ^ v7142)
   t49 = (v7195 * v7188)
   t50 = (v7201 ^ v7197)
   t51 = (v7188 * v7218)
   t52 = (v7224 ^ v7220)
   t53 = (v7243 * v7140)
   t54 = extract<127:64>((zext<?>(v7243) * 0xbf54c0e3))
   t55 = extract<63:0>(bvudiv(concat(v7246, v7245), zext<?>(v7032)))
   t56 = extract<63:0>(bvurem(concat(v7246, v7245), zext<?>(v7032)))
   t57 = extract<63:56>(v2059)
   t58 = extract<55:48>(v2059)
   t59 = extract<47:40>(v2059)
   t60 = extract<39:32>(v2059)
   t61 = extract<31:24>(v2059)
   t62 = extract<23:16>(v2059)
   t63 = extract<15:8>(v2059)
   t64 = extract<63:56>(v2050)
   t65 = extract<55:48>(v2050)
   t66 = extract<47:40>(v2050)
   t67 = extract<39:32>(v2050)
   t68 = extract<31:24>(v2050)
   t69 = extract<23:16>(v2050)
   t70 = extract<15:8>(v2050)
   t71 = extract<63:56>(v2056)
   t72 = extract<55:48>(v2056)
   t73 = extract<47:40>(v2056)
   t74 = extract<39:32>(v2056)
   t75 = extract<31:24>(v2056)
   t76 = extract<23:16>(v2056)
   t77 = extract<15:8>(v2056)
   t78 = extract<63:56>(v2048)
   t79 = extract<55:48>(v2048)
   t80 = extract<47:40>(v2048)
   t81 = extract<39:32>(v2048)
   t82 = extract<31:24>(v2048)
   t83 = extract<23:16>(v2048)
   t84 = extract<15:8>(v2048)
   t85 = extract<63:56>(v2049)
   t86 = extract<55:48>(v2049)
   t87 = extract<47:40>(v2049)
   t88 = extract<39:32>(v2049)
   t89 = extract<31:24>(v2049)
   t90 = extract<23:16>(v2049)
   t91 = extract<15:8>(v2049)
   t92 = extract<63:56>(v2055)
   t93 = extract<55:48>(v2055)
   t94 = extract<47:40>(v2055)
   t95 = extract<39:32>(v2055)
   t96 = extract<31:24>(v2055)
   t97 = extract<23:16>(v2055)
   t98 = extract<15:8>(v2055)
   t99 = extract<63:56>(v2054)
  t100 = extract<55:48>(v2054)
  t101 = extract<47:40>(v2054)
  t102 = extract<39:32>(v2054)
  t103 = extract<31:24>(v2054)
  t104 = extract<23:16>(v2054)
  t105 = extract<15:8>(v2054)
  t106 = extract<63:56>(v2051)
  t107 = extract<55:48>(v2051)
  t108 = extract<47:40>(v2051)
  t109 = extract<39:32>(v2051)
  t110 = extract<31:24>(v2051)
  t111 = extract<23:16>(v2051)
  t112 = extract<15:8>(v2051)
  t113 = extract<63:56>(v2247)
  t114 = extract<55:48>(v2247)
  t115 = extract<47:40>(v2247)
  t116 = extract<39:32>(v2247)
  t117 = extract<31:24>(v2247)
  t118 = extract<23:16>(v2247)
  t119 = extract<15:8>(v2247)
  t120 = extract<63:56>(v2058)
  t121 = extract<55:48>(v2058)
  t122 = extract<47:40>(v2058)
  t123 = extract<39:32>(v2058)
  t124 = extract<31:24>(v2058)
  t125 = extract<23:16>(v2058)
  t126 = extract<15:8>(v2058)
  t127 = extract<63:56>(v2053)
  t128 = extract<55:48>(v2053)
  t129 = extract<47:40>(v2053)
  t130 = extract<39:32>(v2053)
  t131 = extract<31:24>(v2053)
  t132 = extract<23:16>(v2053)
  t133 = extract<15:8>(v2053)
  t134 = extract<63:56>(v2057)
  t135 = extract<55:48>(v2057)
  t136 = extract<47:40>(v2057)
  t137 = extract<39:32>(v2057)
  t138 = extract<31:24>(v2057)
  t139 = extract<23:16>(v2057)
  t140 = extract<15:8>(v2057)
  t141 = extract<63:56>(v2794)
  t142 = extract<55:48>(v2794)
  t143 = extract<47:40>(v2794)
  t144 = extract<39:32>(v2794)
  t145 = extract<31:24>(v2794)
  t146 = extract<23:16>(v2794)
  t147 = extract<15:8>(v2794)
  t148 = extract<63:56>(v2939)
  t149 = extract<55:48>(v2939)
  t150 = extract<47:40>(v2939)
  t151 = extract<39:32>(v2939)
  t152 = extract<31:24>(v2939)
  t153 = extract<23:16>(v2939)
  t154 = extract<15:8>(v2939)
  t155 = extract<63:56>(v2960)
  t156 = extract<55:48>(v2960)
  t157 = extract<47:40>(v2960)
  t158 = extract<39:32>(v2960)
  t159 = extract<31:24>(v2960)
  t160 = extract<23:16>(v2960)
  t161 = extract<15:8>(v2960)
  t162 = extract<63:56>(v3035)
  t163 = extract<55:48>(v3035)
  t164 = extract<47:40>(v3035)
  t165 = extract<39:32>(v3035)
  t166 = extract<31:24>(v3035)
  t167 = extract<23:16>(v3035)
  t168 = extract<15:8>(v3035)
  t169 = extract<63:56>(v3067)
  t170 = extract<55:48>(v3067)
  t171 = extract<47:40>(v3067)
  t172 = extract<39:32>(v3067)
  t173 = extract<31:24>(v3067)
  t174 = extract<23:16>(v3067)
  t175 = extract<15:8>(v3067)
  t176 = extract<63:56>(v3080)
  t177 = extract<55:48>(v3080)
  t178 = extract<47:40>(v3080)
  t179 = extract<39:32>(v3080)
  t180 = extract<31:24>(v3080)
  t181 = extract<23:16>(v3080)
  t182 = extract<15:8>(v3080)
  t183 = extract<63:56>(v3097)
  t184 = extract<55:48>(v3097)
  t185 = extract<47:40>(v3097)
  t186 = extract<39:32>(v3097)
  t187 = extract<31:24>(v3097)
  t188 = extract<23:16>(v3097)
  t189 = extract<15:8>(v3097)
  t190 = extract<63:56>(v3110)
  t191 = extract<55:48>(v3110)
  t192 = extract<47:40>(v3110)
  t193 = extract<39:32>(v3110)
  t194 = extract<31:24>(v3110)
  t195 = extract<23:16>(v3110)
  t196 = extract<15:8>(v3110)
  t197 = extract<63:56>(v3136)
  t198 = extract<55:48>(v3136)
  t199 = extract<47:40>(v3136)
  t200 = extract<39:32>(v3136)
  t201 = extract<31:24>(v3136)
  t202 = extract<23:16>(v3136)
  t203 = extract<15:8>(v3136)
  t204 = extract<63:56>(v3162)
  t205 = extract<55:48>(v3162)
  t206 = extract<47:40>(v3162)
  t207 = extract<39:32>(v3162)
  t208 = extract<31:24>(v3162)
  t209 = extract<23:16>(v3162)
  t210 = extract<15:8>(v3162)
  t211 = extract<63:56>(v3095)
  t212 = extract<55:48>(v3095)
  t213 = extract<47:40>(v3095)
  t214 = extract<39:32>(v3095)
  t215 = extract<31:24>(v3095)
  t216 = extract<23:16>(v3095)
  t217 = extract<15:8>(v3095)
  t218 = extract<63:56>(v5914)
  t219 = extract<55:48>(v5914)
  t220 = extract<47:40>(v5914)
  t221 = extract<39:32>(v5914)
  t222 = extract<31:24>(v5914)
  t223 = extract<23:16>(v5914)
  t224 = extract<15:8>(v5914)
  t225 = extract<63:56>(v6099)
  t226 = extract<55:48>(v6099)
  t227 = extract<47:40>(v6099)
  t228 = extract<39:32>(v6099)
  t229 = extract<31:24>(v6099)
  t230 = extract<23:16>(v6099)
  t231 = extract<15:8>(v6099)
  t232 = extract<63:56>(v6330)
  t233 = extract<55:48>(v6330)
  t234 = extract<47:40>(v6330)
  t235 = extract<39:32>(v6330)
  t236 = extract<31:24>(v6330)
  t237 = extract<23:16>(v6330)
  t238 = extract<15:8>(v6330)
  t239 = extract<63:56>(v6630)
  t240 = extract<55:48>(v6630)
  t241 = extract<47:40>(v6630)
  t242 = extract<39:32>(v6630)
  t243 = extract<31:24>(v6630)
  t244 = extract<23:16>(v6630)
  t245 = extract<15:8>(v6630)
  t246 = extract<63:56>(v6643)
  t247 = extract<55:48>(v6643)
  t248 = extract<47:40>(v6643)
  t249 = extract<39:32>(v6643)
  t250 = extract<31:24>(v6643)
  t251 = extract<23:16>(v6643)
  t252 = extract<15:8>(v6643)
  t253 = extract<63:56>(v6667)
  t254 = extract<55:48>(v6667)
  t255 = extract<47:40>(v6667)
  t256 = extract<39:32>(v6667)
  t257 = extract<31:24>(v6667)
  t258 = extract<23:16>(v6667)
  t259 = extract<15:8>(v6667)
  t260 = extract<63:56>(v6457)
  t261 = extract<55:48>(v6457)
  t262 = extract<47:40>(v6457)
  t263 = extract<39:32>(v6457)
  t264 = extract<31:24>(v6457)
  t265 = extract<23:16>(v6457)
  t266 = extract<15:8>(v6457)
  t267 = extract<63:56>(v6515)
  t268 = extract<55:48>(v6515)
  t269 = extract<47:40>(v6515)
  t270 = extract<39:32>(v6515)
  t271 = extract<31:24>(v6515)
  t272 = extract<23:16>(v6515)
  t273 = extract<15:8>(v6515)
  t274 = extract<63:56>(v6578)
  t275 = extract<55:48>(v6578)
  t276 = extract<47:40>(v6578)
  t277 = extract<39:32>(v6578)
  t278 = extract<31:24>(v6578)
  t279 = extract<23:16>(v6578)
  t280 = extract<15:8>(v6578)
  t281 = extract<63:56>(v7068)
  t282 = extract<55:48>(v7068)
  t283 = extract<47:40>(v7068)
  t284 = extract<39:32>(v7068)
  t285 = extract<31:24>(v7068)
  t286 = extract<23:16>(v7068)
  t287 = extract<15:8>(v7068)
  t288 = extract<63:56>(v7026)
  t289 = extract<55:48>(v7026)
  t290 = extract<47:40>(v7026)
  t291 = extract<39:32>(v7026)
  t292 = extract<31:24>(v7026)
  t293 = extract<23:16>(v7026)
  t294 = extract<15:8>(v7026)
  t295 = extract<63:56>(v7060)
  t296 = extract<55:48>(v7060)
  t297 = extract<47:40>(v7060)
  t298 = extract<39:32>(v7060)
  t299 = extract<31:24>(v7060)
  t300 = extract<23:16>(v7060)
  t301 = extract<15:8>(v7060)
  t302 = (v7054 & v7203)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1808c0d83: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18071861e: mov rbp, rsp
    rbp = v2770;

    // 0x180718628: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2398;

    // 0x180718630: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2247;

    // 0x180718638: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x180718647: mov rax, r15
    rax = v2798;

    // 0x18071864a: sub rax, rdi
    rax = t1;

    // 0x18071867b: mov r14, r9
    r14 = v2857;

    // 0x180718694: mov r13, rsi
    r13 = v2838;

    // 0x1807186ac: mov r9, r8
    r9 = v2792;

    // 0x1807186bd: mov r8, qword ptr [r12 + 0x78]
    r8 = v2048;

    // 0x1807186c2: add r8, rsi
    r8 = t2;

    // 0x1807186c9: mov r8, qword ptr [r12 + 0x138]
    r8 = v2053;

    // 0x1807186d1: add r8, rsi
    r8 = t3;

    // 0x18071870b: mov r8, qword ptr [r12 + 0x80]
    r8 = v2049;

    // 0x180718713: add r8, rsi
    r8 = t4;

    // 0x18071871d: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x180718728: mov rsi, qword ptr [r12 + 8]
    rsi = v2059;

    // 0x180718734: mov rsi, qword ptr [r12 + 0x38]
    rsi = v2050;

    // 0x18071873d: mov r9, qword ptr [r12 + 0x50]
    r9 = v2234;

    // 0x180718742: mov r11, qword ptr [r12 + 0xa0]
    r11 = v2055;

    // 0x18071874a: mov rsi, qword ptr [r12 + 0xb8]
    rsi = v2054;

    // 0x180718756: mov rsi, qword ptr [r12 + 0xc8]
    rsi = v2051;

    // 0x180718774: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2058;

    // 0x180718780: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x18071878c: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x1807187a4: mov rdi, rsi
    rdi = v3175;

    // 0x1807187b5: mov r8, rdi
    r8 = v3212;

    // 0x1807187bc: or rax, r8
    rax = v3179;

    // 0x1807187e7: or rsi, r8
    rsi = v3276;

    // 0x180718807: mov rax, r15
    rax = v2798;

    // 0x18071882f: mov rax, r15
    rax = v2798;

    // 0x180718839: sub rax, r11
    rax = t5;

    // 0x180718851: mov rcx, r15
    rcx = v2798;

    // 0x180718857: mov rdi, rcx
    rdi = v3415;

    // 0x180718871: add rsi, r8
    rsi = v3447;

    // 0x1807188f4: imul rbx, rax
    rbx = v3576;

    // 0x180718918: mov rax, r14
    rax = v2859;

    // 0x18071891f: imul r11, r14
    r11 = v3615;

    // 0x180718954: add rbx, r14
    rbx = v3694;

    // 0x180718964: mov r13, qword ptr [rbp - 0x40]
    r13 = v3149;

    // 0x180718968: mov r11, r13
    r11 = v3723;

    // 0x1807189ba: imul r11, rax
    r11 = v3796;

    // 0x1807189c8: mov rax, qword ptr [rbp - 0x10]
    rax = v3162;

    // 0x1807189cc: sub r15, rax
    r15 = t6;

    // 0x1807189cf: mov r9, rdx
    r9 = v2897;

    // 0x1807189e3: sub r15, r8
    r15 = t7;

    // 0x1807189f0: add r11, r15
    r11 = t8;

    // 0x1807189f7: add r8, rax
    r8 = t9;

    // 0x1807189fa: add r8, r11
    r8 = v3891;

    // 0x180718a07: mov rsi, r13
    rsi = v3723;

    // 0x180718a0a: xor r13, r14
    r13 = v3907;

    // 0x180718a11: mov rcx, r13
    rcx = v3918;

    // 0x180718a18: mov r15, r13
    r15 = v3918;

    // 0x180718a33: mov r11, rsi
    r11 = v3909;

    // 0x180718a36: xor r11, r12
    r11 = v3958;

    // 0x180718a3d: mov rcx, r11
    rcx = v3969;

    // 0x180718a44: mov rax, r11
    rax = v3969;

    // 0x180718a76: mov r15, rsi
    r15 = v3909;

    // 0x180718a79: xor r15, r11
    r15 = v4037;

    // 0x180718a80: mov rcx, r15
    rcx = v4048;

    // 0x180718a87: mov r12, r15
    r12 = v4048;

    // 0x180718ab2: mov r12, rsi
    r12 = v3909;

    // 0x180718ab5: xor r12, r11
    r12 = v4104;

    // 0x180718abc: mov rcx, r12
    rcx = v4115;

    // 0x180718ac3: mov r13, r12
    r13 = v4115;

    // 0x180718ae8: add rdx, qword ptr [rbp - 0x88]
    rdx = v3758;

    // 0x180718b03: mov r15, rsi
    r15 = v3909;

    // 0x180718b06: xor r15, r11
    r15 = v4199;

    // 0x180718b0d: mov rcx, r15
    rcx = v4210;

    // 0x180718b14: mov r12, r15
    r12 = v4210;

    // 0x180718b48: mov rdi, rcx
    rdi = v4287;

    // 0x180718b55: mov r11, rsi
    r11 = v3909;

    // 0x180718b58: xor r11, rax
    r11 = v4291;

    // 0x180718b5f: mov rcx, r11
    rcx = v4302;

    // 0x180718b66: mov rdx, r11
    rdx = v4302;

    // 0x180718b88: mov r11, rsi
    r11 = v3909;

    // 0x180718b8b: mov r12, rsi
    r12 = v3909;

    // 0x180718b8e: xor r11, rax
    r11 = v4360;

    // 0x180718b95: mov rcx, r11
    rcx = v4373;

    // 0x180718b9c: mov r15, r11
    r15 = v4373;

    // 0x180718bc7: mov r11, rsi
    r11 = v3909;

    // 0x180718bca: xor r11, rax
    r11 = v4429;

    // 0x180718bd1: mov rcx, r11
    rcx = v4440;

    // 0x180718bd8: mov r15, r11
    r15 = v4440;

    // 0x180718bfd: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3544;

    // 0x180718c10: sub r11, r14
    r11 = v4511;

    // 0x180718c1a: imul r11, rcx
    r11 = v4513;

    // 0x180718c32: mov rdi, r12
    rdi = v4364;

    // 0x180718c35: xor rdi, rax
    rdi = v4554;

    // 0x180718c3c: mov rcx, rdi
    rcx = v4565;

    // 0x180718c43: mov rbx, rdi
    rbx = v4565;

    // 0x180718c70: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3825;

    // 0x180718c7e: mov rax, qword ptr [rbp - 0x10]
    rax = v3162;

    // 0x180718c82: mov rax, qword ptr [r9 + rax]
    rax = v3360;

    // 0x180718c9e: mov r9, rcx
    r9 = v4665;

    // 0x180718cab: mov rsi, r12
    rsi = v4364;

    // 0x180718cae: xor rsi, rax
    rsi = v4669;

    // 0x180718cb5: mov rcx, rsi
    rcx = v4680;

    // 0x180718cbc: mov r8, rsi
    r8 = v4680;

    // 0x180718cdb: add r11, r14
    r11 = v4534;

    // 0x180718cf8: mov r8, rdi
    r8 = v4663;

    // 0x180718cfb: xor r8, rax
    r8 = v4773;

    // 0x180718d02: mov rcx, r8
    rcx = v4784;

    // 0x180718d09: mov rsi, r8
    rsi = v4784;

    // 0x180718d17: add rdx, r11
    rdx = v4747;

    // 0x180718d2b: mov r9, rdi
    r9 = v4663;

    // 0x180718d2e: xor r9, rax
    r9 = v4836;

    // 0x180718d35: mov rcx, r9
    rcx = v4847;

    // 0x180718d3c: mov r8, r9
    r8 = v4847;

    // 0x180718d5a: mov r9, rdi
    r9 = v4663;

    // 0x180718d5d: xor r9, rax
    r9 = v4894;

    // 0x180718d64: mov rcx, r9
    rcx = v4905;

    // 0x180718d6b: mov r11, r9
    r11 = v4905;

    // 0x180718d82: mov rbx, rcx
    rbx = v4936;

    // 0x180718db1: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2859;

    // 0x180718dcb: imul rsi, rax
    rsi = v5018;

    // 0x180718dcf: mov rax, rbx
    rax = v4943;

    // 0x180718de6: mov r11, rdi
    r11 = v4663;

    // 0x180718de9: xor r11, rax
    r11 = v5061;

    // 0x180718df0: mov rcx, r11
    rcx = v5072;

    // 0x180718df7: mov r14, r11
    r14 = v5072;

    // 0x180718e24: mov rbx, rax
    rbx = v5146;

    // 0x180718e31: mov r11, rdi
    r11 = v4663;

    // 0x180718e34: xor r11, rax
    r11 = v5150;

    // 0x180718e3b: mov rcx, r11
    rcx = v5161;

    // 0x180718e42: mov r14, r11
    r14 = v5161;

    // 0x180718e67: mov rax, r14
    rax = v5221;

    // 0x180718e7a: mov r14, r12
    r14 = v4364;

    // 0x180718e7d: xor r14, r11
    r14 = v5257;

    // 0x180718e84: mov rcx, r14
    rcx = v5268;

    // 0x180718e8b: mov r9, r14
    r9 = v5268;

    // 0x180718eb3: mov r11, r12
    r11 = v4364;

    // 0x180718eb6: xor r11, rax
    r11 = v5318;

    // 0x180718ebd: mov rcx, r11
    rcx = v5329;

    // 0x180718ec4: mov r14, r11
    r14 = v5329;

    // 0x180718eef: mov r14, r12
    r14 = v4364;

    // 0x180718ef2: xor r14, r11
    r14 = v5385;

    // 0x180718ef9: mov rcx, r14
    rcx = v5396;

    // 0x180718f00: mov r15, r14
    r15 = v5396;

    // 0x180718f25: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2838;

    // 0x180718f2f: lea r14, [rsi + r8]
    r14 = v5039;

    // 0x180718f5f: mov r10, r12
    r10 = v4364;

    // 0x180718f62: xor r10, r11
    r10 = v5513;

    // 0x180718f69: mov rcx, r10
    rcx = v5524;

    // 0x180718f70: mov r15, r10
    r15 = v5524;

    // 0x180718f9a: mov r15, r10
    r15 = v5595;

    // 0x180718fa7: xor r12, r10
    r12 = v5599;

    // 0x180718fae: mov rcx, r12
    rcx = v5608;

    // 0x180718fb5: mov r11, r12
    r11 = v5608;

    // 0x180718fd5: sub r11, r8
    r11 = v5672;

    // 0x180718fd8: sub r11, r13
    r11 = v5680;

    // 0x180718fef: add r14, r13
    r14 = v5706;

    // 0x180719007: add rcx, rax
    rcx = v5724;

    // 0x18071900e: mov rax, qword ptr [rbp - 0x80]
    rax = v3136;

    // 0x180719012: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3080;

    // 0x180719016: sub rdx, rax
    rdx = t10;

    // 0x180719019: mov r8, qword ptr [rbp - 0x78]
    r8 = v4331;

    // 0x180719021: mov rbx, qword ptr [rbp - 0x38]
    rbx = v4711;

    // 0x180719025: mov r9, rbx
    r9 = v5784;

    // 0x180719028: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4521;

    // 0x18071902c: or r9, rsi
    r9 = v5788;

    // 0x180719033: add rax, rdx
    rax = v5766;

    // 0x180719036: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3097;

    // 0x18071903a: sub rcx, rax
    rcx = t11;

    // 0x18071903d: imul rcx, r9
    rcx = v5818;

    // 0x180719041: sub rdi, rax
    rdi = t12;

    // 0x180719044: add rax, rcx
    rax = t13;

    // 0x180719047: sub rdi, rcx
    rdi = t14;

    // 0x18071904a: add rcx, rdx
    rcx = v5826;

    // 0x18071904d: mov r9, qword ptr [rbp - 0x20]
    r9 = v5192;

    // 0x180719051: mov r13, r9
    r13 = v5862;

    // 0x180719054: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5026;

    // 0x180719058: or r13, rdx
    r13 = v5866;

    // 0x18071905b: imul rdi, r13
    rdi = v5846;

    // 0x18071905f: add rax, rdi
    rax = t15;

    // 0x180719062: add rcx, rdi
    rcx = t16;

    // 0x180719065: or r15, qword ptr [rbp - 0x10]
    r15 = v5487;

    // 0x180719069: neg rcx
    rcx = t17;

    // 0x180719070: add rcx, rax
    rcx = v5879;

    // 0x180719081: mov r12, qword ptr [rbp - 0x68]
    r12 = v2796;

    // 0x1807190b3: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2939;

    // 0x1807190b7: sub rcx, r14
    rcx = t18;

    // 0x1807190ba: mov rdi, r8
    rdi = v5778;

    // 0x1807190c1: mov r8, rdx
    r8 = v5866;

    // 0x1807190c7: or r9, rbx
    r9 = v5784;

    // 0x1807190ce: or r8, r9
    r8 = v5999;

    // 0x1807190d1: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v2960;

    // 0x1807190d8: sub rdx, r14
    rdx = t19;

    // 0x1807190db: sub rdx, rcx
    rdx = v6033;

    // 0x1807190de: imul rdx, r8
    rdx = v6041;

    // 0x1807190e2: mov rax, r10
    rax = v5963;

    // 0x1807190e5: sub rax, rcx
    rax = v6053;

    // 0x1807190e8: sub rax, rdx
    rax = t20;

    // 0x1807190ee: add rcx, r11
    rcx = v6071;

    // 0x1807190f1: add rcx, rdx
    rcx = t21;

    // 0x1807190f8: add rcx, rax
    rcx = v6087;

    // 0x1807190ff: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v3035;

    // 0x18071910a: mov rbx, qword ptr [rbp - 0x60]
    rbx = v3014;

    // 0x18071910e: mov r9, qword ptr [rbp - 0xa8]
    r9 = v4633;

    // 0x180719115: add r9, rbx
    r9 = v6124;

    // 0x180719118: sub r9, rsi
    r9 = v6128;

    // 0x18071911b: imul r9, qword ptr [rbp - 0x18]
    r9 = v6136;

    // 0x180719120: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v2999;

    // 0x180719127: mov rax, qword ptr [rbp - 0xd8]
    rax = v3465;

    // 0x180719131: sub rax, rsi
    rax = v6152;

    // 0x180719172: mov rdi, rax
    rdi = v6205;

    // 0x180719175: sub rdi, rsi
    rdi = v6223;

    // 0x18071917b: add rsi, rcx
    rsi = v6215;

    // 0x180719181: imul rdx, r13
    rdx = v6178;

    // 0x180719188: add rsi, rdx
    rsi = v6257;

    // 0x18071918f: add rsi, rdi
    rsi = v6269;

    // 0x180719192: add rbx, qword ptr [rbp - 0xe0]
    rbx = t22;

    // 0x180719199: mov r9, qword ptr [rbp - 0x78]
    r9 = v4331;

    // 0x18071919d: or r8, r9
    r8 = v6024;

    // 0x1807191a0: imul rbx, r8
    rbx = v6289;

    // 0x1807191a4: sub rax, rbx
    rax = t23;

    // 0x1807191a7: add rbx, rcx
    rbx = t24;

    // 0x1807191ae: add rbx, rax
    rbx = v6318;

    // 0x1807191b5: mov rax, qword ptr [rbp - 0x120]
    rax = v3067;

    // 0x1807191bc: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3110;

    // 0x1807191c3: sub rcx, rax
    rcx = t25;

    // 0x1807191ca: add rax, rcx
    rax = v6349;

    // 0x1807191cd: mov rdx, rcx
    rdx = v6361;

    // 0x1807191d0: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3123;

    // 0x1807191d7: mov rbx, rcx
    rbx = v6375;

    // 0x1807191da: sub rbx, rax
    rbx = t26;

    // 0x1807191dd: imul rbx, qword ptr [rbp - 0x18]
    rbx = v6379;

    // 0x1807191e2: mov r12, qword ptr [rbp - 0xc0]
    r12 = v4648;

    // 0x1807191e9: sub r12, rax
    r12 = t27;

    // 0x1807191ec: sub r12, rbx
    r12 = t28;

    // 0x1807191ef: imul r12, r13
    r12 = v6401;

    // 0x1807191f3: add rax, rbx
    rax = t29;

    // 0x1807191f6: add rbx, rdx
    rbx = v6387;

    // 0x1807191f9: add rax, r12
    rax = t30;

    // 0x1807191fc: add rbx, r12
    rbx = t31;

    // 0x1807191ff: neg rbx
    rbx = t32;

    // 0x180719206: add rbx, rax
    rbx = v6429;

    // 0x180719209: mov rax, qword ptr [rbp - 0x130]
    rax = v2918;

    // 0x180719210: add rax, qword ptr [rbp - 0x128]
    rax = t33;

    // 0x180719217: sub rax, r14
    rax = t34;

    // 0x18071921a: imul rax, r8
    rax = v6475;

    // 0x18071921e: sub r10, rax
    r10 = t35;

    // 0x180719221: add rax, r11
    rax = t36;

    // 0x180719228: add rax, r10
    rax = v6495;

    // 0x18071922b: mov r8, rax
    r8 = v6507;

    // 0x18071922e: mov r11, qword ptr [rbp - 0x10]
    r11 = v5487;

    // 0x180719232: mov rax, r11
    rax = v6517;

    // 0x180719235: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4521;

    // 0x180719239: or rax, rdi
    rax = v6521;

    // 0x18071923c: mov r13, qword ptr [rbp - 0x30]
    r13 = v5026;

    // 0x180719243: or rax, r9
    rax = v6532;

    // 0x180719246: mov r10, r9
    r10 = v6297;

    // 0x180719249: mov r14, qword ptr [rbp - 0x40]
    r14 = v5639;

    // 0x18071924d: or rax, r14
    rax = v6539;

    // 0x180719250: or rax, qword ptr [rbp - 0x48]
    rax = v6550;

    // 0x180719254: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3136;

    // 0x180719258: sub rcx, rdx
    rcx = t37;

    // 0x18071925b: imul rax, rcx
    rax = v6566;

    // 0x18071925f: add rax, rdx
    rax = t38;

    // 0x180719262: mov r9, qword ptr [rbp - 0x98]
    r9 = v5128;

    // 0x180719270: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2796;

    // 0x180719276: mov dl, byte ptr [rbp - 1]
    rdx = t39;

    // 0x180719282: mov r12, qword ptr [rbp - 0xd0]
    r12 = v2673;

    // 0x180719289: mov r9, qword ptr [rbp - 0x28]
    r9 = v5747;

    // 0x180719291: mov r9, qword ptr [rbp - 0x50]
    r9 = v5914;

    // 0x18071929a: mov r9, qword ptr [rbp - 0x58]
    r9 = v6099;

    // 0x1807192ab: mov rsi, qword ptr [rbp - 0x60]
    rsi = v6330;

    // 0x1807192cf: setne al
    rax = t40;

    // 0x1807192d2: or al, dl
    rax = t40;

    // 0x1807192d4: and al, cl
    rax = t41;

    // 0x1807192d9: or rax, r15
    rax = v5895;

    // 0x1807192e4: add rax, qword ptr [rbp - 0x88]
    rax = v3758;

    // 0x180719339: add rcx, rdx
    rcx = v6802;

    // 0x18071933c: imul rcx, rdi
    rcx = v6804;

    // 0x180719355: sub rdx, rsi
    rdx = v6816;

    // 0x180719365: imul rdi, r13
    rdi = v6848;

    // 0x18071937e: sub rdx, r8
    rdx = v6860;

    // 0x180719392: sub rdx, r9
    rdx = v6882;

    // 0x1807193a6: add rax, qword ptr [rbp - 0x100]
    rax = v3093;

    // 0x1807193b0: add rax, rsi
    rax = v6934;

    // 0x1807193b6: add rax, r8
    rax = v6950;

    // 0x1807193b9: add rax, r9
    rax = v6958;

    // 0x1807193bc: add rax, r10
    rax = v6966;

    // 0x1807193d7: pop rbp
    rbp = v2057;

    // 0x1803c6c84: mov rsp, r12
    rsp = v6615;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6630;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6643;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6281;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6667;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6457;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6515;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v6578;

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
    rax = v6742;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v7042;

    // 0x18014a178: mov rax, rcx
    rax = v7040;

    // 0x18014a185: mov rsi, rcx
    rsi = v7040;

    // 0x18014a188: imul rsi, r11
    rsi = t42;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7148;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t43;

    // 0x18014a193: mov rcx, rsi
    rcx = v7148;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t44;

    // 0x18014a19a: shr rdx, cl
    rdx = t45;

    // 0x18014a19d: xor rdx, rsi
    rdx = t46;

    // 0x18014a1a0: imul rdx, r11
    rdx = t47;

    // 0x18014a1a4: xor rdx, rax
    rdx = t48;

    // 0x18014a1b1: imul rax, rdx
    rax = t49;

    // 0x18014a1bf: xor rcx, rax
    rcx = t50;

    // 0x18014a1d1: imul rdx, rax
    rdx = t51;

    // 0x18014a1df: xor rsi, rdx
    rsi = t52;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7203;

    // 0x18014a1ea: mov rax, r11
    rax = v7233;

    // 0x18014a1ed: mul r10
    rax = t53;
    rdx = t54;

    // 0x18014a1f0: div r8
    rax = t55;
    rdx = t56;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t57;
    *(uint8_t*)0x7fff001fee4e = t58;
    *(uint8_t*)0x7fff001fee4d = t59;
    *(uint8_t*)0x7fff001fee4c = t60;
    *(uint8_t*)0x7fff001fee4b = t61;
    *(uint8_t*)0x7fff001fee4a = t62;
    *(uint8_t*)0x7fff001fee49 = t63;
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
    *(uint8_t*)0x7fff001fee7f = t64;
    *(uint8_t*)0x7fff001fee7e = t65;
    *(uint8_t*)0x7fff001fee7d = t66;
    *(uint8_t*)0x7fff001fee7c = t67;
    *(uint8_t*)0x7fff001fee7b = t68;
    *(uint8_t*)0x7fff001fee7a = t69;
    *(uint8_t*)0x7fff001fee79 = t70;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t71;
    *(uint8_t*)0x7fff001fee26 = t72;
    *(uint8_t*)0x7fff001fee25 = t73;
    *(uint8_t*)0x7fff001fee24 = t74;
    *(uint8_t*)0x7fff001fee23 = t75;
    *(uint8_t*)0x7fff001fee22 = t76;
    *(uint8_t*)0x7fff001fee21 = t77;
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
    *(uint8_t*)0x7fff001feebf = t78;
    *(uint8_t*)0x7fff001feebe = t79;
    *(uint8_t*)0x7fff001feebd = t80;
    *(uint8_t*)0x7fff001feebc = t81;
    *(uint8_t*)0x7fff001feebb = t82;
    *(uint8_t*)0x7fff001feeba = t83;
    *(uint8_t*)0x7fff001feeb9 = t84;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t85;
    *(uint8_t*)0x7fff001feec6 = t86;
    *(uint8_t*)0x7fff001feec5 = t87;
    *(uint8_t*)0x7fff001feec4 = t88;
    *(uint8_t*)0x7fff001feec3 = t89;
    *(uint8_t*)0x7fff001feec2 = t90;
    *(uint8_t*)0x7fff001feec1 = t91;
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
    *(uint8_t*)0x7fff001feee7 = t92;
    *(uint8_t*)0x7fff001feee6 = t93;
    *(uint8_t*)0x7fff001feee5 = t94;
    *(uint8_t*)0x7fff001feee4 = t95;
    *(uint8_t*)0x7fff001feee3 = t96;
    *(uint8_t*)0x7fff001feee2 = t97;
    *(uint8_t*)0x7fff001feee1 = t98;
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
    *(uint8_t*)0x7fff001feeff = t99;
    *(uint8_t*)0x7fff001feefe = t100;
    *(uint8_t*)0x7fff001feefd = t101;
    *(uint8_t*)0x7fff001feefc = t102;
    *(uint8_t*)0x7fff001feefb = t103;
    *(uint8_t*)0x7fff001feefa = t104;
    *(uint8_t*)0x7fff001feef9 = t105;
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
    *(uint8_t*)0x7fff001fef0f = t106;
    *(uint8_t*)0x7fff001fef0e = t107;
    *(uint8_t*)0x7fff001fef0d = t108;
    *(uint8_t*)0x7fff001fef0c = t109;
    *(uint8_t*)0x7fff001fef0b = t110;
    *(uint8_t*)0x7fff001fef0a = t111;
    *(uint8_t*)0x7fff001fef09 = t112;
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
    *(uint8_t*)0x7fff001fef37 = t113;
    *(uint8_t*)0x7fff001fef36 = t114;
    *(uint8_t*)0x7fff001fef35 = t115;
    *(uint8_t*)0x7fff001fef34 = t116;
    *(uint8_t*)0x7fff001fef33 = t117;
    *(uint8_t*)0x7fff001fef32 = t118;
    *(uint8_t*)0x7fff001fef31 = t119;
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
    *(uint8_t*)0x7fff001fef67 = t120;
    *(uint8_t*)0x7fff001fef66 = t121;
    *(uint8_t*)0x7fff001fef65 = t122;
    *(uint8_t*)0x7fff001fef64 = t123;
    *(uint8_t*)0x7fff001fef63 = t124;
    *(uint8_t*)0x7fff001fef62 = t125;
    *(uint8_t*)0x7fff001fef61 = t126;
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
    *(uint8_t*)0x7fff001fef7f = t127;
    *(uint8_t*)0x7fff001fef7e = t128;
    *(uint8_t*)0x7fff001fef7d = t129;
    *(uint8_t*)0x7fff001fef7c = t130;
    *(uint8_t*)0x7fff001fef7b = t131;
    *(uint8_t*)0x7fff001fef7a = t132;
    *(uint8_t*)0x7fff001fef79 = t133;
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
    *(uint8_t*)0x7fff001fefbf = t134;
    *(uint8_t*)0x7fff001fefbe = t135;
    *(uint8_t*)0x7fff001fefbd = t136;
    *(uint8_t*)0x7fff001fefbc = t137;
    *(uint8_t*)0x7fff001fefbb = t138;
    *(uint8_t*)0x7fff001fefba = t139;
    *(uint8_t*)0x7fff001fefb9 = t140;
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

    // 0x1803a51da: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1808c0d94: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1808c0da5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18071861d: push rbp
    *(uint8_t*)0x7fff001fee37 = t134;
    *(uint8_t*)0x7fff001fee36 = t135;
    *(uint8_t*)0x7fff001fee35 = t136;
    *(uint8_t*)0x7fff001fee34 = t137;
    *(uint8_t*)0x7fff001fee33 = t138;
    *(uint8_t*)0x7fff001fee32 = t139;
    *(uint8_t*)0x7fff001fee31 = t140;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18071864d: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = t141;
    *(uint8_t*)0x7fff001fed0e = t142;
    *(uint8_t*)0x7fff001fed0d = t143;
    *(uint8_t*)0x7fff001fed0c = t144;
    *(uint8_t*)0x7fff001fed0b = t145;
    *(uint8_t*)0x7fff001fed0a = t146;
    *(uint8_t*)0x7fff001fed09 = t147;
    *(uint64_t*)0x7fff001fed08 = v2794;

    // 0x180718660: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xf06e769b08dc931e;

    // 0x180718674: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x3d04446254cc4626;

    // 0x180718688: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x3d04446254cc4625;

    // 0x18071868e: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x180718697: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2838;

    // 0x1807186af: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v2792;

    // 0x1807186b6: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x5b;
    *(uint8_t*)0x7fff001fed06 = 0x2e;
    *(uint8_t*)0x7fff001fed05 = 0x4d;
    *(uint8_t*)0x7fff001fed04 = 0x61;
    *(uint8_t*)0x7fff001fed03 = 0xfd;
    *(uint8_t*)0x7fff001fed02 = 0x31;
    *(uint8_t*)0x7fff001fed01 = 0xb9;
    *(uint64_t*)0x7fff001fed00 = v2918;

    // 0x1807186c5: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t148;
    *(uint8_t*)0x7fff001fedde = t149;
    *(uint8_t*)0x7fff001feddd = t150;
    *(uint8_t*)0x7fff001feddc = t151;
    *(uint8_t*)0x7fff001feddb = t152;
    *(uint8_t*)0x7fff001fedda = t153;
    *(uint8_t*)0x7fff001fedd9 = t154;
    *(uint64_t*)0x7fff001fedd8 = v2939;

    // 0x1807186d4: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t155;
    *(uint8_t*)0x7fff001fed4e = t156;
    *(uint8_t*)0x7fff001fed4d = t157;
    *(uint8_t*)0x7fff001fed4c = t158;
    *(uint8_t*)0x7fff001fed4b = t159;
    *(uint8_t*)0x7fff001fed4a = t160;
    *(uint8_t*)0x7fff001fed49 = t161;
    *(uint64_t*)0x7fff001fed48 = v2960;

    // 0x1807186e8: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x9c;
    *(uint8_t*)0x7fff001fed2e = 0x7d;
    *(uint8_t*)0x7fff001fed2d = 0x5d;
    *(uint8_t*)0x7fff001fed2c = 0x1d;
    *(uint8_t*)0x7fff001fed2b = 0xde;
    *(uint8_t*)0x7fff001fed2a = 0x5b;
    *(uint8_t*)0x7fff001fed29 = 0x9b;
    *(uint64_t*)0x7fff001fed28 = v2981;

    // 0x1807186f3: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x9c;
    *(uint8_t*)0x7fff001fed3e = 0x7d;
    *(uint8_t*)0x7fff001fed3d = 0xdd;
    *(uint8_t*)0x7fff001fed3c = 0x1c;
    *(uint8_t*)0x7fff001fed3b = 0xde;
    *(uint8_t*)0x7fff001fed3a = 0x7b;
    *(uint8_t*)0x7fff001fed39 = 0x8b;
    *(uint64_t*)0x7fff001fed38 = v2999;

    // 0x180718707: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v3014;

    // 0x180718716: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = t162;
    *(uint8_t*)0x7fff001fed46 = t163;
    *(uint8_t*)0x7fff001fed45 = t164;
    *(uint8_t*)0x7fff001fed44 = t165;
    *(uint8_t*)0x7fff001fed43 = t166;
    *(uint8_t*)0x7fff001fed42 = t167;
    *(uint8_t*)0x7fff001fed41 = t168;
    *(uint64_t*)0x7fff001fed40 = v3035;

    // 0x180718721: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x25;
    *(uint8_t*)0x7fff001feda6 = 0xcb;
    *(uint8_t*)0x7fff001feda5 = 0x3e;
    *(uint8_t*)0x7fff001feda4 = 0xc2;
    *(uint8_t*)0x7fff001feda3 = 0x15;
    *(uint8_t*)0x7fff001feda2 = 0x4f;
    *(uint8_t*)0x7fff001feda1 = 0xc3;
    *(uint64_t*)0x7fff001feda0 = v3054;

    // 0x18071872d: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t169;
    *(uint8_t*)0x7fff001fed16 = t170;
    *(uint8_t*)0x7fff001fed15 = t171;
    *(uint8_t*)0x7fff001fed14 = t172;
    *(uint8_t*)0x7fff001fed13 = t173;
    *(uint8_t*)0x7fff001fed12 = t174;
    *(uint8_t*)0x7fff001fed11 = t175;
    *(uint64_t*)0x7fff001fed10 = v3067;

    // 0x180718739: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t176;
    *(uint8_t*)0x7fff001fee1e = t177;
    *(uint8_t*)0x7fff001fee1d = t178;
    *(uint8_t*)0x7fff001fee1c = t179;
    *(uint8_t*)0x7fff001fee1b = t180;
    *(uint8_t*)0x7fff001fee1a = t181;
    *(uint8_t*)0x7fff001fee19 = t182;
    *(uint64_t*)0x7fff001fee18 = v3080;

    // 0x180718752: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t183;
    *(uint8_t*)0x7fff001fede6 = t184;
    *(uint8_t*)0x7fff001fede5 = t185;
    *(uint8_t*)0x7fff001fede4 = t186;
    *(uint8_t*)0x7fff001fede3 = t187;
    *(uint8_t*)0x7fff001fede2 = t188;
    *(uint8_t*)0x7fff001fede1 = t189;
    *(uint64_t*)0x7fff001fede0 = v3097;

    // 0x18071875e: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t190;
    *(uint8_t*)0x7fff001fed26 = t191;
    *(uint8_t*)0x7fff001fed25 = t192;
    *(uint8_t*)0x7fff001fed24 = t193;
    *(uint8_t*)0x7fff001fed23 = t194;
    *(uint8_t*)0x7fff001fed22 = t195;
    *(uint8_t*)0x7fff001fed21 = t196;
    *(uint64_t*)0x7fff001fed20 = v3110;

    // 0x18071876d: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x60;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x4;
    *(uint64_t*)0x7fff001fed18 = v3123;

    // 0x18071877c: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t197;
    *(uint8_t*)0x7fff001fedb6 = t198;
    *(uint8_t*)0x7fff001fedb5 = t199;
    *(uint8_t*)0x7fff001fedb4 = t200;
    *(uint8_t*)0x7fff001fedb3 = t201;
    *(uint8_t*)0x7fff001fedb2 = t202;
    *(uint8_t*)0x7fff001fedb1 = t203;
    *(uint64_t*)0x7fff001fedb0 = v3136;

    // 0x180718788: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3149;

    // 0x180718794: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t204;
    *(uint8_t*)0x7fff001fee26 = t205;
    *(uint8_t*)0x7fff001fee25 = t206;
    *(uint8_t*)0x7fff001fee24 = t207;
    *(uint8_t*)0x7fff001fee23 = t208;
    *(uint8_t*)0x7fff001fee22 = t209;
    *(uint8_t*)0x7fff001fee21 = t210;
    *(uint64_t*)0x7fff001fee20 = v3162;

    // 0x1807187ad: cmp eax, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807187c6: test edi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180718811: mov qword ptr [rax + rsi], rdi
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x80;
    *(uint8_t*)0x1a = 0x31;
    *(uint8_t*)0x19 = 0xfc;
    *(uint64_t*)0x18 = v3316;

    // 0x180718832: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = t211;
    *(uint8_t*)0x7fff001fed56 = t212;
    *(uint8_t*)0x7fff001fed55 = t213;
    *(uint8_t*)0x7fff001fed54 = t214;
    *(uint8_t*)0x7fff001fed53 = t215;
    *(uint8_t*)0x7fff001fed52 = t216;
    *(uint8_t*)0x7fff001fed51 = t217;
    *(uint64_t*)0x7fff001fed50 = v3095;

    // 0x180718840: mov qword ptr [rax + r11], rsi
    *(uint8_t*)0x7 = 0x25;
    *(uint8_t*)0x6 = 0xe0;
    *(uint8_t*)0x5 = 0xbd;
    *(uint8_t*)0x4 = 0x41;
    *(uint8_t*)0x3 = 0x7e;
    *(uint8_t*)0x2 = 0x23;
    *(uint8_t*)0x1 = 0xf3;
    *(uint64_t*)0x0 = v3360;

    // 0x180718881: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x93;
    *(uint8_t*)0x7fff001fed5e = 0x63;
    *(uint8_t*)0x7fff001fed5d = 0x1;
    *(uint8_t*)0x7fff001fed5c = 0x25;
    *(uint8_t*)0x7fff001fed5b = 0x3b;
    *(uint8_t*)0x7fff001fed5a = 0xbf;
    *(uint8_t*)0x7fff001fed59 = 0xeb;
    *(uint64_t*)0x7fff001fed58 = v3465;

    // 0x18071889f: mov qword ptr [r8 + rsi], rdi
    *(uint8_t*)0x180320aff = 0x0;
    *(uint8_t*)0x180320afe = 0x0;
    *(uint8_t*)0x180320afd = 0x0;
    *(uint8_t*)0x180320afc = 0x0;
    *(uint8_t*)0x180320afb = 0xbf;
    *(uint8_t*)0x180320afa = 0x54;
    *(uint8_t*)0x180320af9 = 0xc0;
    *(uint64_t*)0x180320af8 = v3485;

    // 0x1807188ba: cmp r10, rsi
    *(bytes<0>*)<sym> = 0x6614442eb4c785e9;

    // 0x1807188cd: cmp r10, r11
    *(bytes<0>*)<sym> = 0x6614442eb4c785ea;

    // 0x1807188d3: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3544;

    // 0x18071891b: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v2859;

    // 0x180718943: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x7f;
    *(uint8_t*)0x7fff001fed32 = 0xff;
    *(uint8_t*)0x7fff001fed31 = 0xb6;
    *(uint64_t*)0x7fff001fed30 = v3093;

    // 0x18071897b: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0xff;
    *(uint8_t*)0x7fff001fed6e = 0xff;
    *(uint8_t*)0x7fff001fed6d = 0xff;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x1;
    *(uint8_t*)0x7fff001fed6a = 0x23;
    *(uint8_t*)0x7fff001fed69 = 0xb;
    *(uint64_t*)0x7fff001fed68 = v3737;

    // 0x18071898f: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0xfe;
    *(uint8_t*)0x7fff001fedaa = 0xdc;
    *(uint8_t*)0x7fff001feda9 = 0xf4;
    *(uint64_t*)0x7fff001feda8 = v3758;

    // 0x1807189c4: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v3825;

    // 0x180718a22: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v2673;

    // 0x180718b28: mov qword ptr [rcx + rbx], rdx
    *(uint8_t*)0x180320b07 = 0x0;
    *(uint8_t*)0x180320b06 = 0x0;
    *(uint8_t*)0x180320b05 = 0x0;
    *(uint8_t*)0x180320b04 = 0x0;
    *(uint8_t*)0x180320b03 = 0xfe;
    *(uint8_t*)0x180320b02 = 0xdc;
    *(uint8_t*)0x180320b01 = 0xf4;
    *(uint64_t*)0x180320b00 = v4175;

    // 0x180718b42: cmp r12, rax
    *(bytes<0>*)<sym> = 0x940e4726610d4fe3;

    // 0x180718b73: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4331;

    // 0x180718c16: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4521;

    // 0x180718c63: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x87dab3f69731c278;

    // 0x180718c77: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4633;

    // 0x180718c86: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x25;
    *(uint8_t*)0x7fff001fed76 = 0xe0;
    *(uint8_t*)0x7fff001fed75 = 0xbd;
    *(uint8_t*)0x7fff001fed74 = 0x41;
    *(uint8_t*)0x7fff001fed73 = 0x7e;
    *(uint8_t*)0x7fff001fed72 = 0x23;
    *(uint8_t*)0x7fff001fed71 = 0xf3;
    *(uint64_t*)0x7fff001fed70 = v4648;

    // 0x180718ccd: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4711;

    // 0x180718d85: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x22;
    *(uint8_t*)0x7fff001fed86 = 0x52;
    *(uint8_t*)0x7fff001fed85 = 0x9e;
    *(uint8_t*)0x7fff001fed84 = 0x3e;
    *(uint8_t*)0x7fff001fed83 = 0x8c;
    *(uint8_t*)0x7fff001fed82 = 0xba;
    *(uint8_t*)0x7fff001fed81 = 0x8a;
    *(uint64_t*)0x7fff001fed80 = v4936;

    // 0x180718da3: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x77;
    *(uint8_t*)0x7fff001fed7e = 0x51;
    *(uint8_t*)0x7fff001fed7d = 0x13;
    *(uint8_t*)0x7fff001fed7c = 0xf7;
    *(uint8_t*)0x7fff001fed7b = 0x1a;
    *(uint8_t*)0x7fff001fed7a = 0xdd;
    *(uint8_t*)0x7fff001fed79 = 0x75;
    *(uint64_t*)0x7fff001fed78 = v4976;

    // 0x180718daa: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0xaa;
    *(uint8_t*)0x7fff001fedce = 0xb7;
    *(uint8_t*)0x7fff001fedcd = 0x2a;
    *(uint8_t*)0x7fff001fedcc = 0x4b;
    *(uint8_t*)0x7fff001fedcb = 0x16;
    *(uint8_t*)0x7fff001fedca = 0x8e;
    *(uint8_t*)0x7fff001fedc9 = 0xd;
    *(uint64_t*)0x7fff001fedc8 = v2796;

    // 0x180718dc7: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5026;

    // 0x180718e1a: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x73;
    *(uint8_t*)0x7fff001fed9e = 0x22;
    *(uint8_t*)0x7fff001fed9d = 0xad;
    *(uint8_t*)0x7fff001fed9c = 0x58;
    *(uint8_t*)0x7fff001fed9b = 0x9;
    *(uint8_t*)0x7fff001fed9a = 0x2f;
    *(uint8_t*)0x7fff001fed99 = 0xdf;
    *(uint64_t*)0x7fff001fed98 = v5128;

    // 0x180718e52: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5192;

    // 0x180718e60: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = 0xea;
    *(uint8_t*)0x7fff001fed96 = 0xea;
    *(uint8_t*)0x7fff001fed95 = 0x66;
    *(uint8_t*)0x7fff001fed94 = 0x95;
    *(uint8_t*)0x7fff001fed93 = 0x4d;
    *(uint8_t*)0x7fff001fed92 = 0x1a;
    *(uint8_t*)0x7fff001fed91 = 0x8c;
    *(uint64_t*)0x7fff001fed90 = v5221;

    // 0x180718f47: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5487;

    // 0x180718f93: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xe607973513ee3744;

    // 0x180719003: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5639;

    // 0x18071900a: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x55;
    *(uint8_t*)0x7fff001fee0e = 0xdc;
    *(uint8_t*)0x7fff001fee0d = 0x88;
    *(uint8_t*)0x7fff001fee0c = 0xb;
    *(uint8_t*)0x7fff001fee0b = 0x6a;
    *(uint8_t*)0x7fff001fee0a = 0xff;
    *(uint8_t*)0x7fff001fee09 = 0xba;
    *(uint64_t*)0x7fff001fee08 = v5747;

    // 0x18071902f: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5790;

    // 0x180719073: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t218;
    *(uint8_t*)0x7fff001fede6 = t219;
    *(uint8_t*)0x7fff001fede5 = t220;
    *(uint8_t*)0x7fff001fede4 = t221;
    *(uint8_t*)0x7fff001fede3 = t222;
    *(uint8_t*)0x7fff001fede2 = t223;
    *(uint8_t*)0x7fff001fede1 = t224;
    *(uint64_t*)0x7fff001fede0 = v5914;

    // 0x1807190ca: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6006;

    // 0x1807190fb: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t225;
    *(uint8_t*)0x7fff001fedde = t226;
    *(uint8_t*)0x7fff001feddd = t227;
    *(uint8_t*)0x7fff001feddc = t228;
    *(uint8_t*)0x7fff001feddb = t229;
    *(uint8_t*)0x7fff001fedda = t230;
    *(uint8_t*)0x7fff001fedd9 = t231;
    *(uint64_t*)0x7fff001fedd8 = v6099;

    // 0x1807191b1: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = t232;
    *(uint8_t*)0x7fff001fedd6 = t233;
    *(uint8_t*)0x7fff001fedd5 = t234;
    *(uint8_t*)0x7fff001fedd4 = t235;
    *(uint8_t*)0x7fff001fedd3 = t236;
    *(uint8_t*)0x7fff001fedd2 = t237;
    *(uint8_t*)0x7fff001fedd1 = t238;
    *(uint64_t*)0x7fff001fedd0 = v6330;

    // 0x18071928d: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = 0x55;
    *(uint8_t*)0x7fff001fee46 = 0xdc;
    *(uint8_t*)0x7fff001fee45 = 0x88;
    *(uint8_t*)0x7fff001fee44 = 0xb;
    *(uint8_t*)0x7fff001fee43 = 0x6a;
    *(uint8_t*)0x7fff001fee42 = 0xff;
    *(uint8_t*)0x7fff001fee41 = 0xba;
    *(uint64_t*)0x7fff001fee40 = v6617;

    // 0x180719295: mov qword ptr [r12 + 0x38], r9
    *(uint8_t*)0x7fff001fee7f = t239;
    *(uint8_t*)0x7fff001fee7e = t240;
    *(uint8_t*)0x7fff001fee7d = t241;
    *(uint8_t*)0x7fff001fee7c = t242;
    *(uint8_t*)0x7fff001fee7b = t243;
    *(uint8_t*)0x7fff001fee7a = t244;
    *(uint8_t*)0x7fff001fee79 = t245;
    *(uint64_t*)0x7fff001fee78 = v6630;

    // 0x18071929e: mov qword ptr [r12 + 0x78], r9
    *(uint8_t*)0x7fff001feebf = t246;
    *(uint8_t*)0x7fff001feebe = t247;
    *(uint8_t*)0x7fff001feebd = t248;
    *(uint8_t*)0x7fff001feebc = t249;
    *(uint8_t*)0x7fff001feebb = t250;
    *(uint8_t*)0x7fff001feeba = t251;
    *(uint8_t*)0x7fff001feeb9 = t252;
    *(uint64_t*)0x7fff001feeb8 = v6643;

    // 0x1807192a3: mov qword ptr [r12 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0xbf;
    *(uint8_t*)0x7fff001feec2 = 0x54;
    *(uint8_t*)0x7fff001feec1 = 0xc0;
    *(uint64_t*)0x7fff001feec0 = v6281;

    // 0x1807192af: mov qword ptr [r12 + 0xa0], rsi
    *(uint8_t*)0x7fff001feee7 = t253;
    *(uint8_t*)0x7fff001feee6 = t254;
    *(uint8_t*)0x7fff001feee5 = t255;
    *(uint8_t*)0x7fff001feee4 = t256;
    *(uint8_t*)0x7fff001feee3 = t257;
    *(uint8_t*)0x7fff001feee2 = t258;
    *(uint8_t*)0x7fff001feee1 = t259;
    *(uint64_t*)0x7fff001feee0 = v6667;

    // 0x1807192b7: mov qword ptr [r12 + 0xc8], rbx
    *(uint8_t*)0x7fff001fef0f = t260;
    *(uint8_t*)0x7fff001fef0e = t261;
    *(uint8_t*)0x7fff001fef0d = t262;
    *(uint8_t*)0x7fff001fef0c = t263;
    *(uint8_t*)0x7fff001fef0b = t264;
    *(uint8_t*)0x7fff001fef0a = t265;
    *(uint8_t*)0x7fff001fef09 = t266;
    *(uint64_t*)0x7fff001fef08 = v6457;

    // 0x1807192bf: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t267;
    *(uint8_t*)0x7fff001fef36 = t268;
    *(uint8_t*)0x7fff001fef35 = t269;
    *(uint8_t*)0x7fff001fef34 = t270;
    *(uint8_t*)0x7fff001fef33 = t271;
    *(uint8_t*)0x7fff001fef32 = t272;
    *(uint8_t*)0x7fff001fef31 = t273;
    *(uint64_t*)0x7fff001fef30 = v6515;

    // 0x1807192c7: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t274;
    *(uint8_t*)0x7fff001fef3e = t275;
    *(uint8_t*)0x7fff001fef3d = t276;
    *(uint8_t*)0x7fff001fef3c = t277;
    *(uint8_t*)0x7fff001fef3b = t278;
    *(uint8_t*)0x7fff001fef3a = t279;
    *(uint8_t*)0x7fff001fef39 = t280;
    *(uint64_t*)0x7fff001fef38 = v6578;

    // 0x1807192eb: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0xfe;
    *(uint8_t*)0x7fff001fefb2 = 0xdc;
    *(uint8_t*)0x7fff001fefb1 = 0xf4;
    *(uint64_t*)0x7fff001fefb0 = v6742;

    // 0x18071930b: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xac;
    *(uint8_t*)0x7fff001fefde = 0x52;
    *(uint8_t*)0x7fff001fefdd = 0x1a;
    *(uint8_t*)0x7fff001fefdc = 0x52;
    *(uint8_t*)0x7fff001fefdb = 0x37;
    *(uint8_t*)0x7fff001fefda = 0x85;
    *(uint8_t*)0x7fff001fefd9 = 0x13;
    *(uint64_t*)0x7fff001fefd8 = v6771;

    // 0x1803c6c87: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x6c;
    *(uint64_t*)0x7fff001fee38 = 0x1803c6c8c;

    // 0x1803c6c94: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x6c;
    *(uint64_t*)0x7fff001feff8 = 0x1803c6c99;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t281;
    *(uint8_t*)0x7fff001feff6 = t282;
    *(uint8_t*)0x7fff001feff5 = t283;
    *(uint8_t*)0x7fff001feff4 = t284;
    *(uint8_t*)0x7fff001feff3 = t285;
    *(uint8_t*)0x7fff001feff2 = t286;
    *(uint8_t*)0x7fff001feff1 = t287;
    *(uint64_t*)0x7fff001feff0 = v7068;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t288;
    *(uint8_t*)0x7fff001fefee = t289;
    *(uint8_t*)0x7fff001fefed = t290;
    *(uint8_t*)0x7fff001fefec = t291;
    *(uint8_t*)0x7fff001fefeb = t292;
    *(uint8_t*)0x7fff001fefea = t293;
    *(uint8_t*)0x7fff001fefe9 = t294;
    *(uint64_t*)0x7fff001fefe8 = v7026;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t295;
    *(uint8_t*)0x7fff001fefe6 = t296;
    *(uint8_t*)0x7fff001fefe5 = t297;
    *(uint8_t*)0x7fff001fefe4 = t298;
    *(uint8_t*)0x7fff001fefe3 = t299;
    *(uint8_t*)0x7fff001fefe2 = t300;
    *(uint8_t*)0x7fff001fefe1 = t301;
    *(uint64_t*)0x7fff001fefe0 = v7060;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v7054;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t302;
```
