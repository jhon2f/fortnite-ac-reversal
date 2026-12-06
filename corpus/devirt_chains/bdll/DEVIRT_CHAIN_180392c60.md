# Devirtualized pseudocode — chain bdll_180392c60

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180392c60` |
| seed | `0x18fe7372f15940f1` |
| insns_emulated | `1026` |
| expected_insns | `934` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 921 |
| raw mem_writes | 1083 |
| stmts after lifting | 2004 |
| constant-only writes before fold | 1288 |
| constant-only writes after fold  | 1288 |
| byte-stores coalesced | 104 |
| stmts killed by DCE | 636 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.03 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0xce99258e98fe81c3
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v2831 - v2846)
    t2 = (v3484 - v2846)
    t3 = (v4064 - v2846)
    t4 = (v2846 - v4062)
    t5 = (v4100 - v4093)
    t6 = (v4118 + v4110)
    t7 = (v4141 - v4128)
    t8 = (v4157 + v4149)
    t9 = (v4093 + v4108)
   t10 = (v4167 + v4128)
   t11 = (v4175 + v4183)
   t12 = (v6091 - v6083)
   t13 = (v6051 - v6083)
   t14 = (v6109 - v6137)
   t15 = (v6083 + v6137)
   t16 = (v6145 + v6137)
   t17 = -(v6185)
   t18 = (v6193 - v6219)
   t19 = (v6201 + v6219)
   t20 = (v6304 - v6286)
   t21 = (v6306 - v6277)
   t22 = (v6322 + v6314)
   t23 = (v6375 - v6377)
   t24 = (v6427 + v6296)
   t25 = (v6296 - v6377)
   t26 = (v6377 + v6472)
   t27 = (v6379 - v6472)
   t28 = -(v6510)
   t29 = (v6502 + v6534)
   t30 = (v6518 - v6534)
   t31 = (v6577 - v6579)
   t32 = (v6581 + v6589)
   t33 = (v6591 - v6637)
   t34 = (v6682 - v6738)
   t35 = (v6788 - v6804)
   t36 = (v6847 - v6286)
   t37 = (v6849 - v6647)
   t38 = (v6865 + v6857)
   t39 = (v6658 + v6875)
   t40 = (v6900 - v6898)
   t41 = (v6910 + v6898)
   t42 = (v6972 - v6974)
   t43 = (v7010 - v7002)
   t44 = (v7012 - v6974)
   t45 = (v6976 - v7002)
   t46 = (v7073 - v7097)
   t47 = (v7002 + v7097)
   t48 = (v7105 + v7097)
   t49 = -(v7143)
   t50 = (v7151 - v7177)
   t51 = (v7159 + v7177)
   t52 = (v7701 * v7699)
   t53 = (v7707 >> 0x20)
   t54 = (v7716 >> 0x3c)
   t55 = (v7709 >> (zext<64>(extract<7:0>(v7718)) & 0x3f))
   t56 = (v7725 ^ v7703)
   t57 = (v7732 * v7699)
   t58 = (v7739 ^ v7697)
   t59 = (v7750 * v7743)
   t60 = (v7756 ^ v7752)
   t61 = (v7743 * v7773)
   t62 = (v7779 ^ v7775)
   t63 = (v7798 * v7695)
   t64 = extract<127:64>((zext<?>(v7798) * 0x5be7f683))
   t65 = extract<63:0>(bvudiv(concat(v7801, v7800), zext<?>(v7587)))
   t66 = extract<63:0>(bvurem(concat(v7801, v7800), zext<?>(v7587)))
   t67 = extract<63:56>(v2059)
   t68 = extract<55:48>(v2059)
   t69 = extract<47:40>(v2059)
   t70 = extract<39:32>(v2059)
   t71 = extract<31:24>(v2059)
   t72 = extract<23:16>(v2059)
   t73 = extract<15:8>(v2059)
   t74 = extract<63:56>(v2050)
   t75 = extract<55:48>(v2050)
   t76 = extract<47:40>(v2050)
   t77 = extract<39:32>(v2050)
   t78 = extract<31:24>(v2050)
   t79 = extract<23:16>(v2050)
   t80 = extract<15:8>(v2050)
   t81 = extract<63:56>(v2056)
   t82 = extract<55:48>(v2056)
   t83 = extract<47:40>(v2056)
   t84 = extract<39:32>(v2056)
   t85 = extract<31:24>(v2056)
   t86 = extract<23:16>(v2056)
   t87 = extract<15:8>(v2056)
   t88 = extract<63:56>(v2048)
   t89 = extract<55:48>(v2048)
   t90 = extract<47:40>(v2048)
   t91 = extract<39:32>(v2048)
   t92 = extract<31:24>(v2048)
   t93 = extract<23:16>(v2048)
   t94 = extract<15:8>(v2048)
   t95 = extract<63:56>(v2049)
   t96 = extract<55:48>(v2049)
   t97 = extract<47:40>(v2049)
   t98 = extract<39:32>(v2049)
   t99 = extract<31:24>(v2049)
  t100 = extract<23:16>(v2049)
  t101 = extract<15:8>(v2049)
  t102 = extract<63:56>(v2055)
  t103 = extract<55:48>(v2055)
  t104 = extract<47:40>(v2055)
  t105 = extract<39:32>(v2055)
  t106 = extract<31:24>(v2055)
  t107 = extract<23:16>(v2055)
  t108 = extract<15:8>(v2055)
  t109 = extract<63:56>(v2054)
  t110 = extract<55:48>(v2054)
  t111 = extract<47:40>(v2054)
  t112 = extract<39:32>(v2054)
  t113 = extract<31:24>(v2054)
  t114 = extract<23:16>(v2054)
  t115 = extract<15:8>(v2054)
  t116 = extract<63:56>(v2051)
  t117 = extract<55:48>(v2051)
  t118 = extract<47:40>(v2051)
  t119 = extract<39:32>(v2051)
  t120 = extract<31:24>(v2051)
  t121 = extract<23:16>(v2051)
  t122 = extract<15:8>(v2051)
  t123 = extract<63:56>(v2247)
  t124 = extract<55:48>(v2247)
  t125 = extract<47:40>(v2247)
  t126 = extract<39:32>(v2247)
  t127 = extract<31:24>(v2247)
  t128 = extract<23:16>(v2247)
  t129 = extract<15:8>(v2247)
  t130 = extract<63:56>(v2058)
  t131 = extract<55:48>(v2058)
  t132 = extract<47:40>(v2058)
  t133 = extract<39:32>(v2058)
  t134 = extract<31:24>(v2058)
  t135 = extract<23:16>(v2058)
  t136 = extract<15:8>(v2058)
  t137 = extract<63:56>(v2053)
  t138 = extract<55:48>(v2053)
  t139 = extract<47:40>(v2053)
  t140 = extract<39:32>(v2053)
  t141 = extract<31:24>(v2053)
  t142 = extract<23:16>(v2053)
  t143 = extract<15:8>(v2053)
  t144 = extract<63:56>(v2057)
  t145 = extract<55:48>(v2057)
  t146 = extract<47:40>(v2057)
  t147 = extract<39:32>(v2057)
  t148 = extract<31:24>(v2057)
  t149 = extract<23:16>(v2057)
  t150 = extract<15:8>(v2057)
  t151 = extract<63:56>(v2805)
  t152 = extract<55:48>(v2805)
  t153 = extract<47:40>(v2805)
  t154 = extract<39:32>(v2805)
  t155 = extract<31:24>(v2805)
  t156 = extract<23:16>(v2805)
  t157 = extract<15:8>(v2805)
  t158 = extract<63:56>(v2818)
  t159 = extract<55:48>(v2818)
  t160 = extract<47:40>(v2818)
  t161 = extract<39:32>(v2818)
  t162 = extract<31:24>(v2818)
  t163 = extract<23:16>(v2818)
  t164 = extract<15:8>(v2818)
  t165 = extract<63:56>(v2831)
  t166 = extract<55:48>(v2831)
  t167 = extract<47:40>(v2831)
  t168 = extract<39:32>(v2831)
  t169 = extract<31:24>(v2831)
  t170 = extract<23:16>(v2831)
  t171 = extract<15:8>(v2831)
  t172 = extract<63:56>(v2937)
  t173 = extract<55:48>(v2937)
  t174 = extract<47:40>(v2937)
  t175 = extract<39:32>(v2937)
  t176 = extract<31:24>(v2937)
  t177 = extract<23:16>(v2937)
  t178 = extract<15:8>(v2937)
  t179 = extract<63:56>(v2950)
  t180 = extract<55:48>(v2950)
  t181 = extract<47:40>(v2950)
  t182 = extract<39:32>(v2950)
  t183 = extract<31:24>(v2950)
  t184 = extract<23:16>(v2950)
  t185 = extract<15:8>(v2950)
  t186 = extract<63:56>(v2963)
  t187 = extract<55:48>(v2963)
  t188 = extract<47:40>(v2963)
  t189 = extract<39:32>(v2963)
  t190 = extract<31:24>(v2963)
  t191 = extract<23:16>(v2963)
  t192 = extract<15:8>(v2963)
  t193 = extract<63:56>(v2976)
  t194 = extract<55:48>(v2976)
  t195 = extract<47:40>(v2976)
  t196 = extract<39:32>(v2976)
  t197 = extract<31:24>(v2976)
  t198 = extract<23:16>(v2976)
  t199 = extract<15:8>(v2976)
  t200 = extract<63:56>(v3002)
  t201 = extract<55:48>(v3002)
  t202 = extract<47:40>(v3002)
  t203 = extract<39:32>(v3002)
  t204 = extract<31:24>(v3002)
  t205 = extract<23:16>(v3002)
  t206 = extract<15:8>(v3002)
  t207 = extract<63:56>(v3028)
  t208 = extract<55:48>(v3028)
  t209 = extract<47:40>(v3028)
  t210 = extract<39:32>(v3028)
  t211 = extract<31:24>(v3028)
  t212 = extract<23:16>(v3028)
  t213 = extract<15:8>(v3028)
  t214 = extract<63:56>(v3054)
  t215 = extract<55:48>(v3054)
  t216 = extract<47:40>(v3054)
  t217 = extract<39:32>(v3054)
  t218 = extract<31:24>(v3054)
  t219 = extract<23:16>(v3054)
  t220 = extract<15:8>(v3054)
  t221 = extract<63:56>(v6243)
  t222 = extract<55:48>(v6243)
  t223 = extract<47:40>(v6243)
  t224 = extract<39:32>(v6243)
  t225 = extract<31:24>(v6243)
  t226 = extract<23:16>(v6243)
  t227 = extract<15:8>(v6243)
  t228 = extract<63:56>(v6431)
  t229 = extract<55:48>(v6431)
  t230 = extract<47:40>(v6431)
  t231 = extract<39:32>(v6431)
  t232 = extract<31:24>(v6431)
  t233 = extract<23:16>(v6431)
  t234 = extract<15:8>(v6431)
  t235 = extract<63:56>(v6558)
  t236 = extract<55:48>(v6558)
  t237 = extract<47:40>(v6558)
  t238 = extract<39:32>(v6558)
  t239 = extract<31:24>(v6558)
  t240 = extract<23:16>(v6558)
  t241 = extract<15:8>(v6558)
  t242 = extract<63:56>(v6879)
  t243 = extract<55:48>(v6879)
  t244 = extract<47:40>(v6879)
  t245 = extract<39:32>(v6879)
  t246 = extract<31:24>(v6879)
  t247 = extract<23:16>(v6879)
  t248 = extract<15:8>(v6879)
  t249 = extract<63:56>(v6914)
  t250 = extract<55:48>(v6914)
  t251 = extract<47:40>(v6914)
  t252 = extract<39:32>(v6914)
  t253 = extract<31:24>(v6914)
  t254 = extract<23:16>(v6914)
  t255 = extract<15:8>(v6914)
  t256 = extract<63:56>(v7203)
  t257 = extract<55:48>(v7203)
  t258 = extract<47:40>(v7203)
  t259 = extract<39:32>(v7203)
  t260 = extract<31:24>(v7203)
  t261 = extract<23:16>(v7203)
  t262 = extract<15:8>(v7203)
  t263 = extract<63:56>(v7224)
  t264 = extract<55:48>(v7224)
  t265 = extract<47:40>(v7224)
  t266 = extract<39:32>(v7224)
  t267 = extract<31:24>(v7224)
  t268 = extract<23:16>(v7224)
  t269 = extract<15:8>(v7224)
  t270 = extract<63:56>(v7623)
  t271 = extract<55:48>(v7623)
  t272 = extract<47:40>(v7623)
  t273 = extract<39:32>(v7623)
  t274 = extract<31:24>(v7623)
  t275 = extract<23:16>(v7623)
  t276 = extract<15:8>(v7623)
  t277 = extract<63:56>(v7581)
  t278 = extract<55:48>(v7581)
  t279 = extract<47:40>(v7581)
  t280 = extract<39:32>(v7581)
  t281 = extract<31:24>(v7581)
  t282 = extract<23:16>(v7581)
  t283 = extract<15:8>(v7581)
  t284 = extract<63:56>(v7615)
  t285 = extract<55:48>(v7615)
  t286 = extract<47:40>(v7615)
  t287 = extract<39:32>(v7615)
  t288 = extract<31:24>(v7615)
  t289 = extract<23:16>(v7615)
  t290 = extract<15:8>(v7615)
  t291 = (v7609 & v7758)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1800dc70d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1816f3aeb: mov rbp, rsp
    rbp = v2770;

    // 0x1816f3af5: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1816f3b00: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1816f3b0c: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1816f3b18: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2247;

    // 0x1816f3b27: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1816f3b36: sub rsi, rcx
    rsi = t1;

    // 0x1816f3b4b: mov r11, qword ptr [r12 + 0x50]
    r11 = v2234;

    // 0x1816f3b7c: or r10, rdx
    r10 = v2873;

    // 0x1816f3b7f: imul rsi, r10
    rsi = v2848;

    // 0x1816f3b83: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x1816f3b8f: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x1816f3b9e: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x1816f3baa: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x1816f3bb6: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x1816f3bc5: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x1816f3be0: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x1816f3bef: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x1816f3bfb: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x1816f3c20: mov r8, rax
    r8 = v3078;

    // 0x1816f3c33: or r8, rdi
    r8 = v3084;

    // 0x1816f3c36: mov rsi, rcx
    rsi = v2846;

    // 0x1816f3c3c: imul rsi, r15
    rsi = v3132;

    // 0x1816f3c4e: mov r8, rax
    r8 = v3078;

    // 0x1816f3c51: mov r12, rax
    r12 = v3078;

    // 0x1816f3c64: mov rdi, r8
    rdi = v3189;

    // 0x1816f3c6b: or r9, rdi
    r9 = v3154;

    // 0x1816f3c6e: mov rdi, rax
    rdi = v3078;

    // 0x1816f3c9d: or rdi, r14
    rdi = v3255;

    // 0x1816f3ca0: mov r9, rax
    r9 = v3078;

    // 0x1816f3cc0: btr rdi, 0x3f
    rdi = v3276;

    // 0x1816f3cc8: add rdi, r8
    rdi = v3327;

    // 0x1816f3d05: imul rbx, rdx
    rbx = v3371;

    // 0x1816f3d0c: imul rdi, rdx
    rdi = v3335;

    // 0x1816f3d31: mov r8, rax
    r8 = v3426;

    // 0x1816f3d4f: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2963;

    // 0x1816f3d53: sub rsi, rcx
    rsi = t2;

    // 0x1816f3d56: imul rsi, r10
    rsi = v3486;

    // 0x1816f3d5a: imul rdi, rdx
    rdi = v3465;

    // 0x1816f3d86: mov rsi, rcx
    rsi = v2846;

    // 0x1816f3d8c: mov r8, rsi
    r8 = v3553;

    // 0x1816f3d9f: imul r9, r15
    r9 = v3573;

    // 0x1816f3dc9: imul rbx, rdx
    rbx = v3612;

    // 0x1816f3e08: mov r8, rax
    r8 = v3687;

    // 0x1816f3e0b: imul r8, rdx
    r8 = v3706;

    // 0x1816f3e5e: imul rdi, r15
    rdi = v3782;

    // 0x1816f3ea5: imul r9, rbx
    r9 = v3854;

    // 0x1816f3ed6: imul r14, rdx
    r14 = v3893;

    // 0x1816f3eea: mov r9, qword ptr [rbp - 0x30]
    r9 = v3041;

    // 0x1816f3efe: imul r14, r15
    r14 = v3961;

    // 0x1816f3f36: imul rax, rdx
    rax = v4000;

    // 0x1816f3f3a: add r8, rax
    r8 = v4037;

    // 0x1816f3f4b: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3054;

    // 0x1816f3f4f: mov rax, rdi
    rax = v4062;

    // 0x1816f3f52: sub rax, rcx
    rax = t3;

    // 0x1816f3f55: imul rax, r10
    rax = v4066;

    // 0x1816f3f59: mov rax, qword ptr [rax + rcx]
    rax = v3523;

    // 0x1816f3f71: sub rcx, rdi
    rcx = t4;

    // 0x1816f3f74: mov r8, rdi
    r8 = v4062;

    // 0x1816f3f77: sub rcx, r10
    rcx = t5;

    // 0x1816f3f84: add rax, rcx
    rax = t6;

    // 0x1816f3f87: imul rax, r15
    rax = v4120;

    // 0x1816f3f9b: sub rcx, rax
    rcx = t7;

    // 0x1816f3fa8: add rdi, rcx
    rdi = t8;

    // 0x1816f3fab: add r10, r8
    r10 = t9;

    // 0x1816f3fae: add r10, rax
    r10 = t10;

    // 0x1816f3fb1: imul rdi, rdx
    rdi = v4159;

    // 0x1816f3fb5: add r10, rdi
    r10 = t11;

    // 0x1816f3fd5: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2913;

    // 0x1816f3fd9: or rcx, rbx
    rcx = v3825;

    // 0x1816f3fdc: imul rcx, rax
    rcx = v4214;

    // 0x1816f3ff0: mov r8, r12
    r8 = v3163;

    // 0x1816f3ff3: xor r8, rax
    r8 = v4251;

    // 0x1816f3ffa: mov rcx, r8
    rcx = v4262;

    // 0x1816f4001: mov r11, r8
    r11 = v4262;

    // 0x1816f4008: shr r11, cl
    r11 = v4277;

    // 0x1816f4015: mov r14, r12
    r14 = v3163;

    // 0x1816f4018: xor r14, r9
    r14 = v4291;

    // 0x1816f401f: mov rcx, r14
    rcx = v4302;

    // 0x1816f4026: mov rsi, r14
    rsi = v4302;

    // 0x1816f4048: mov r9, r12
    r9 = v3163;

    // 0x1816f404b: xor r9, r8
    r9 = v4353;

    // 0x1816f4052: mov rcx, r9
    rcx = v4364;

    // 0x1816f4059: mov rax, r9
    rax = v4364;

    // 0x1816f4077: mov r9, r12
    r9 = v3163;

    // 0x1816f407e: xor r9, r8
    r9 = v4411;

    // 0x1816f4085: mov rcx, r9
    rcx = v4433;

    // 0x1816f408c: mov r14, r9
    r14 = v4433;

    // 0x1816f40e5: mov r11, r12
    r11 = v3163;

    // 0x1816f40e8: xor r11, r9
    r11 = v4542;

    // 0x1816f40ef: mov rcx, r11
    rcx = v4553;

    // 0x1816f40f6: mov r14, r11
    r14 = v4553;

    // 0x1816f4144: mov rdx, rcx
    rdx = v4633;

    // 0x1816f4155: mov r9, rsi
    r9 = v4627;

    // 0x1816f4158: xor r9, r8
    r9 = v4653;

    // 0x1816f415f: mov rcx, r9
    rcx = v4664;

    // 0x1816f4166: mov rdi, r9
    rdi = v4664;

    // 0x1816f417a: mov r14, rsi
    r14 = v4627;

    // 0x1816f417d: mov r10, rsi
    r10 = v4627;

    // 0x1816f4180: xor r14, r11
    r14 = v4693;

    // 0x1816f4187: mov rcx, r14
    rcx = v4706;

    // 0x1816f418e: mov rsi, r14
    rsi = v4706;

    // 0x1816f41c0: mov r9, r10
    r9 = v4697;

    // 0x1816f41c3: xor r9, rdi
    r9 = v4773;

    // 0x1816f41ca: mov rcx, r9
    rcx = v4784;

    // 0x1816f41d1: mov r11, r9
    r11 = v4784;

    // 0x1816f420a: sub rdi, rax
    rdi = v4864;

    // 0x1816f420d: imul rdi, rdx
    rdi = v4866;

    // 0x1816f4222: mov r11, r10
    r11 = v4697;

    // 0x1816f4225: mov r12, r10
    r12 = v4697;

    // 0x1816f422f: xor r11, r9
    r11 = v4887;

    // 0x1816f4236: mov rcx, r11
    rcx = v4911;

    // 0x1816f423d: mov r14, r11
    r14 = v4911;

    // 0x1816f426f: mov r10, rdx
    r10 = v4981;

    // 0x1816f4280: mov r8, r12
    r8 = v4891;

    // 0x1816f4283: xor r8, rdx
    r8 = v5001;

    // 0x1816f428a: mov rcx, r8
    rcx = v5012;

    // 0x1816f4291: mov r9, r8
    r9 = v5012;

    // 0x1816f42a5: add rdi, rax
    rdi = v4874;

    // 0x1816f42c6: mov r15, qword ptr [rbp - 0x30]
    r15 = v3041;

    // 0x1816f42ca: mov rdx, r15
    rdx = v5091;

    // 0x1816f42cd: xor rdx, rax
    rdx = v5089;

    // 0x1816f42d4: mov rcx, rdx
    rcx = v5102;

    // 0x1816f42db: mov rsi, rdx
    rsi = v5102;

    // 0x1816f42e5: add r14, rdi
    r14 = v5059;

    // 0x1816f42f9: mov rdi, r15
    rdi = v5091;

    // 0x1816f42fc: xor rdi, rdx
    rdi = v5150;

    // 0x1816f4303: mov rcx, rdi
    rcx = v5161;

    // 0x1816f430a: mov rax, rdi
    rax = v5161;

    // 0x1816f4335: mov rdi, r15
    rdi = v5091;

    // 0x1816f4338: xor rdi, rsi
    rdi = v5217;

    // 0x1816f433f: mov rcx, rdi
    rcx = v5228;

    // 0x1816f4346: mov r9, rdi
    r9 = v5228;

    // 0x1816f4391: imul r9, rsi
    r9 = v5319;

    // 0x1816f43a7: mov rdi, r15
    rdi = v5091;

    // 0x1816f43aa: xor rdi, rsi
    rdi = v5360;

    // 0x1816f43b1: mov rcx, rdi
    rcx = v5371;

    // 0x1816f43b8: mov r11, rdi
    r11 = v5371;

    // 0x1816f43df: mov r8, rsi
    r8 = v5435;

    // 0x1816f43ec: mov rdi, r15
    rdi = v5091;

    // 0x1816f43ef: xor rdi, rsi
    rdi = v5439;

    // 0x1816f43f6: mov rcx, rdi
    rcx = v5450;

    // 0x1816f43fd: mov r11, rdi
    r11 = v5450;

    // 0x1816f440d: mov r10, r8
    r10 = v5481;

    // 0x1816f443b: mov r8, qword ptr [rbp - 0x28]
    r8 = v3163;

    // 0x1816f443f: mov rsi, r8
    rsi = v5547;

    // 0x1816f4442: xor rsi, rdx
    rsi = v5545;

    // 0x1816f4449: mov rcx, rsi
    rcx = v5558;

    // 0x1816f4450: mov rax, rsi
    rax = v5558;

    // 0x1816f4464: mov r15, r8
    r15 = v5547;

    // 0x1816f4467: xor r15, r11
    r15 = v5587;

    // 0x1816f446e: mov rcx, r15
    rcx = v5598;

    // 0x1816f4475: mov rbx, r15
    rbx = v5598;

    // 0x1816f44a7: mov rsi, r8
    rsi = v5547;

    // 0x1816f44aa: xor rsi, rdx
    rsi = v5665;

    // 0x1816f44b1: mov rcx, rsi
    rcx = v5676;

    // 0x1816f44b8: mov rbx, rsi
    rbx = v5676;

    // 0x1816f44dd: mov r10, qword ptr [rbp - 0x18]
    r10 = v2873;

    // 0x1816f44e7: lea rdx, [r9 + rdi]
    rdx = v5340;

    // 0x1816f4502: imul rsi, rbx
    rsi = v5759;

    // 0x1816f4519: mov r13, r8
    r13 = v5547;

    // 0x1816f451c: xor r13, r11
    r13 = v5800;

    // 0x1816f4523: mov rcx, r13
    rcx = v5811;

    // 0x1816f452a: mov r15, r13
    r15 = v5811;

    // 0x1816f455b: mov r12, r10
    r12 = v5874;

    // 0x1816f4568: mov r10, r8
    r10 = v5547;

    // 0x1816f456b: xor r10, r11
    r10 = v5883;

    // 0x1816f4572: mov rcx, r10
    rcx = v5894;

    // 0x1816f4579: mov r8, r10
    r8 = v5894;

    // 0x1816f4591: mov rax, r8
    rax = v5934;

    // 0x1816f459a: sub rax, rdi
    rax = v5962;

    // 0x1816f45c8: add rax, rdi
    rax = v6014;

    // 0x1816f45cb: mov r9, rax
    r9 = v6026;

    // 0x1816f45d5: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2818;

    // 0x1816f45dc: mov r8, qword ptr [rbp - 0x98]
    r8 = v4612;

    // 0x1816f45e3: sub rcx, r8
    rcx = v6047;

    // 0x1816f45e6: mov r15, qword ptr [rbp - 0x48]
    r15 = v4633;

    // 0x1816f45ea: mov rdx, r15
    rdx = v6059;

    // 0x1816f45f5: mov rax, qword ptr [rbp - 0x78]
    rax = v2976;

    // 0x1816f45f9: sub rax, rsi
    rax = v6069;

    // 0x1816f45fc: imul rax, qword ptr [rbp - 0x58]
    rax = v6071;

    // 0x1816f4601: add rdx, rax
    rdx = v6079;

    // 0x1816f4604: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3015;

    // 0x1816f4608: sub rdi, rdx
    rdi = t12;

    // 0x1816f460b: sub rdi, r8
    rdi = v6093;

    // 0x1816f460e: sub rcx, rdx
    rcx = t13;

    // 0x1816f4611: mov r14, qword ptr [rbp - 0x40]
    r14 = v4981;

    // 0x1816f4615: mov r8, r14
    r8 = v6117;

    // 0x1816f461c: sub rdi, r8
    rdi = v6101;

    // 0x1816f461f: imul rdi, qword ptr [rbp - 0x60]
    rdi = v6125;

    // 0x1816f4624: add rdi, r8
    rdi = v6133;

    // 0x1816f4627: add rax, rsi
    rax = v6079;

    // 0x1816f462a: sub rcx, rdi
    rcx = t14;

    // 0x1816f462d: add rdx, rdi
    rdx = t15;

    // 0x1816f4630: add rax, rdi
    rax = t16;

    // 0x1816f4633: mov rsi, rcx
    rsi = v6153;

    // 0x1816f4636: mov r8, qword ptr [rbp - 0x38]
    r8 = v5481;

    // 0x1816f463e: add rdx, rsi
    rdx = v6161;

    // 0x1816f4641: sub rcx, rsi
    rcx = v6153;

    // 0x1816f4644: add rax, rsi
    rax = v6169;

    // 0x1816f4647: neg rdx
    rdx = t17;

    // 0x1816f464a: mov r11, qword ptr [rbp - 0x10]
    r11 = v5767;

    // 0x1816f464e: imul rdx, r11
    rdx = v6209;

    // 0x1816f4652: sub rcx, rdx
    rcx = t18;

    // 0x1816f4655: add rax, rdx
    rax = t19;

    // 0x1816f465c: add rax, rcx
    rax = v6231;

    // 0x1816f465f: mov r13, qword ptr [rbp - 0x70]
    r13 = v2673;

    // 0x1816f4683: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v2989;

    // 0x1816f4690: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v2831;

    // 0x1816f4697: sub rcx, rbx
    rcx = t20;

    // 0x1816f469a: sub rcx, rdx
    rcx = t21;

    // 0x1816f46a7: add r9, rcx
    r9 = t22;

    // 0x1816f46aa: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2913;

    // 0x1816f46c5: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v2937;

    // 0x1816f46cc: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3028;

    // 0x1816f46d3: sub rcx, rdx
    rcx = t23;

    // 0x1816f46e2: or r10, r8
    r10 = v6393;

    // 0x1816f46e5: mov rsi, r12
    rsi = v5881;

    // 0x1816f46ec: or r10, r12
    r10 = v6400;

    // 0x1816f46ef: imul r9, r10
    r9 = v6324;

    // 0x1816f46f3: add r9, rax
    r9 = t24;

    // 0x1816f46fa: sub rax, rdx
    rax = t25;

    // 0x1816f46fd: sub rax, rdi
    rax = v6450;

    // 0x1816f4700: mov r12, qword ptr [rbp - 0x60]
    r12 = v5327;

    // 0x1816f4704: imul rax, r12
    rax = v6458;

    // 0x1816f4708: add rax, rdi
    rax = v6468;

    // 0x1816f470b: add rdx, rax
    rdx = t26;

    // 0x1816f470e: sub rcx, rax
    rcx = t27;

    // 0x1816f4711: mov rdi, rcx
    rdi = v6488;

    // 0x1816f4718: add rdx, rdi
    rdx = v6480;

    // 0x1816f471b: add rax, rdi
    rax = v6472;

    // 0x1816f471e: sub rcx, rdi
    rcx = v6488;

    // 0x1816f4721: neg rax
    rax = t28;

    // 0x1816f4724: imul rax, r11
    rax = v6526;

    // 0x1816f4728: add rdx, rax
    rdx = t29;

    // 0x1816f472b: sub rcx, rax
    rcx = t30;

    // 0x1816f4732: add rcx, rdx
    rcx = v6538;

    // 0x1816f4739: mov rsi, qword ptr [rbp - 0x100]
    rsi = v2950;

    // 0x1816f4740: mov r11, qword ptr [rbp - 0xc0]
    r11 = v3650;

    // 0x1816f4747: sub rsi, r11
    rsi = t31;

    // 0x1816f4754: add rsi, rax
    rsi = t32;

    // 0x1816f4757: mov rdi, r15
    rdi = v6059;

    // 0x1816f475e: mov r9, qword ptr [rbp - 0x90]
    r9 = v4697;

    // 0x1816f4768: sub r9, rdi
    r9 = v6607;

    // 0x1816f476e: mov r15, qword ptr [rbp - 0x58]
    r15 = v4846;

    // 0x1816f4772: imul r9, r15
    r9 = v6623;

    // 0x1816f4776: add r9, rdi
    r9 = v6633;

    // 0x1816f479e: sub rsi, r9
    rsi = t33;

    // 0x1816f47a1: mov rcx, r14
    rcx = v6117;

    // 0x1816f47a8: sub r8, rcx
    r8 = v6674;

    // 0x1816f47b8: mov r14, r12
    r14 = v6466;

    // 0x1816f47bb: imul r11, r12
    r11 = v6706;

    // 0x1816f47bf: mov rax, qword ptr [rbp - 0xd8]
    rax = v3687;

    // 0x1816f47c9: sub rax, rcx
    rax = v6722;

    // 0x1816f47cc: lea r8, [rcx + r11]
    r8 = v6716;

    // 0x1816f47da: sub rsi, r8
    rsi = t34;

    // 0x1816f47dd: add r9, r8
    r9 = v6738;

    // 0x1816f47e0: mov r8, rsi
    r8 = v6756;

    // 0x1816f47e3: mov r12, qword ptr [rbp - 0x38]
    r12 = v5481;

    // 0x1816f47eb: sub rax, r8
    rax = v6740;

    // 0x1816f47ee: sub rsi, r8
    rsi = v6756;

    // 0x1816f47f1: add r9, r8
    r9 = v6764;

    // 0x1816f47f4: imul rax, qword ptr [rbp - 0x10]
    rax = v6780;

    // 0x1816f47f9: sub rsi, rax
    rsi = t35;

    // 0x1816f4804: add r9, rsi
    r9 = v6816;

    // 0x1816f480e: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2963;

    // 0x1816f4812: sub rcx, rbx
    rcx = t36;

    // 0x1816f4815: sub rcx, rdi
    rcx = t37;

    // 0x1816f4822: add rdi, rcx
    rdi = t38;

    // 0x1816f4825: imul rdi, r10
    rdi = v6867;

    // 0x1816f4829: add rdx, rdi
    rdx = t39;

    // 0x1816f4833: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3015;

    // 0x1816f4837: mov rax, qword ptr [rbp - 0x78]
    rax = v2976;

    // 0x1816f483b: sub rax, rdx
    rax = t40;

    // 0x1816f483e: imul rax, r10
    rax = v6902;

    // 0x1816f4842: add rax, rdx
    rax = t41;

    // 0x1816f484c: mov rsi, r14
    rsi = v6714;

    // 0x1816f4852: or rsi, r12
    rsi = v6935;

    // 0x1816f4855: mov r13, r12
    r13 = v6774;

    // 0x1816f4858: mov r9, qword ptr [rbp - 0x48]
    r9 = v4633;

    // 0x1816f485c: or rsi, r9
    rsi = v6942;

    // 0x1816f487b: mov rax, qword ptr [rbp - 0x120]
    rax = v3002;

    // 0x1816f4882: mov r8, qword ptr [rbp - 0xc8]
    r8 = v4078;

    // 0x1816f4889: sub rax, r8
    rax = t42;

    // 0x1816f4890: lea r10, [r8 + r9]
    r10 = v6974;

    // 0x1816f4897: imul rdx, r15
    rdx = v6990;

    // 0x1816f489b: add r9, rdx
    r9 = v6998;

    // 0x1816f489e: mov r12, qword ptr [rbp - 0x128]
    r12 = v2805;

    // 0x1816f48a5: sub r12, r9
    r12 = t43;

    // 0x1816f48a8: sub r12, r8
    r12 = t44;

    // 0x1816f48b5: add r8, rdi
    r8 = v7028;

    // 0x1816f48b8: imul r8, r15
    r8 = v7030;

    // 0x1816f48bc: mov r15, qword ptr [rbp - 0x40]
    r15 = v4981;

    // 0x1816f48c0: or rsi, r15
    rsi = v6953;

    // 0x1816f48d7: sub rax, r9
    rax = t45;

    // 0x1816f48de: sub r12, r15
    r12 = v7020;

    // 0x1816f48e1: imul r12, r14
    r12 = v7085;

    // 0x1816f48e5: add r12, r15
    r12 = v7093;

    // 0x1816f48eb: sub rax, r12
    rax = t46;

    // 0x1816f48ee: add r9, r12
    r9 = t47;

    // 0x1816f48f1: add rdx, r12
    rdx = t48;

    // 0x1816f48f4: mov r10, rax
    r10 = v7113;

    // 0x1816f48fb: add r9, r10
    r9 = v7121;

    // 0x1816f48fe: sub rax, r10
    rax = v7113;

    // 0x1816f4901: add rdx, r10
    rdx = v7129;

    // 0x1816f4904: neg r9
    r9 = t49;

    // 0x1816f4907: mov r10, qword ptr [rbp - 0x10]
    r10 = v5767;

    // 0x1816f490b: imul r9, r10
    r9 = v7167;

    // 0x1816f490f: sub rax, r9
    rax = t50;

    // 0x1816f4912: add rdx, r9
    rdx = t51;

    // 0x1816f4915: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5881;

    // 0x1816f491d: add rdx, rax
    rdx = v7189;

    // 0x1816f4920: mov r12, qword ptr [rbp - 0x70]
    r12 = v2673;

    // 0x1816f492c: mov rax, qword ptr [rbp - 0x20]
    rax = v6431;

    // 0x1816f4938: mov r9, qword ptr [rbp - 0x30]
    r9 = v3041;

    // 0x1816f4950: imul rsi, rdx
    rsi = v7249;

    // 0x1816f4954: mov rax, qword ptr [rbp - 0x118]
    rax = v3465;

    // 0x1816f4968: imul rax, r10
    rax = v7263;

    // 0x1816f496f: add rsi, rax
    rsi = v7287;

    // 0x1816f4976: add rsi, rdx
    rsi = v7299;

    // 0x1816f4981: mov rax, qword ptr [rbp - 0xb0]
    rax = v4498;

    // 0x1816f4988: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5934;

    // 0x1816f49b4: add rsi, rdx
    rsi = v7362;

    // 0x1816f49bf: sub rdi, r11
    rdi = v7051;

    // 0x1816f49cf: imul rdx, r14
    rdx = v7403;

    // 0x1816f49e7: sub rdi, rsi
    rdi = v7415;

    // 0x1816f49f7: imul r9, r10
    r9 = v7447;

    // 0x1816f4a0f: add rcx, qword ptr [rbp - 0xe0]
    rcx = v2875;

    // 0x1816f4a19: add rcx, r11
    rcx = v7489;

    // 0x1816f4a1f: add rcx, rsi
    rcx = v7505;

    // 0x1816f4a25: add rcx, r10
    rcx = v7521;

    // 0x1816f4a43: pop rbp
    rbp = v2057;

    // 0x1803eb3f6: mov rsp, r12
    rsp = v7211;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6243;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6558;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6828;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6879;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v6914;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7203;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7224;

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
    rax = v7311;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v7597;

    // 0x18014a178: mov rax, rcx
    rax = v7595;

    // 0x18014a185: mov rsi, rcx
    rsi = v7595;

    // 0x18014a188: imul rsi, r11
    rsi = t52;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7703;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t53;

    // 0x18014a193: mov rcx, rsi
    rcx = v7703;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t54;

    // 0x18014a19a: shr rdx, cl
    rdx = t55;

    // 0x18014a19d: xor rdx, rsi
    rdx = t56;

    // 0x18014a1a0: imul rdx, r11
    rdx = t57;

    // 0x18014a1a4: xor rdx, rax
    rdx = t58;

    // 0x18014a1b1: imul rax, rdx
    rax = t59;

    // 0x18014a1bf: xor rcx, rax
    rcx = t60;

    // 0x18014a1d1: imul rdx, rax
    rdx = t61;

    // 0x18014a1df: xor rsi, rdx
    rsi = t62;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7758;

    // 0x18014a1ea: mov rax, r11
    rax = v7788;

    // 0x18014a1ed: mul r10
    rax = t63;
    rdx = t64;

    // 0x18014a1f0: div r8
    rax = t65;
    rdx = t66;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t67;
    *(uint8_t*)0x7fff001fee4e = t68;
    *(uint8_t*)0x7fff001fee4d = t69;
    *(uint8_t*)0x7fff001fee4c = t70;
    *(uint8_t*)0x7fff001fee4b = t71;
    *(uint8_t*)0x7fff001fee4a = t72;
    *(uint8_t*)0x7fff001fee49 = t73;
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
    *(uint8_t*)0x7fff001fee7f = t74;
    *(uint8_t*)0x7fff001fee7e = t75;
    *(uint8_t*)0x7fff001fee7d = t76;
    *(uint8_t*)0x7fff001fee7c = t77;
    *(uint8_t*)0x7fff001fee7b = t78;
    *(uint8_t*)0x7fff001fee7a = t79;
    *(uint8_t*)0x7fff001fee79 = t80;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t81;
    *(uint8_t*)0x7fff001fee26 = t82;
    *(uint8_t*)0x7fff001fee25 = t83;
    *(uint8_t*)0x7fff001fee24 = t84;
    *(uint8_t*)0x7fff001fee23 = t85;
    *(uint8_t*)0x7fff001fee22 = t86;
    *(uint8_t*)0x7fff001fee21 = t87;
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
    *(uint8_t*)0x7fff001feebf = t88;
    *(uint8_t*)0x7fff001feebe = t89;
    *(uint8_t*)0x7fff001feebd = t90;
    *(uint8_t*)0x7fff001feebc = t91;
    *(uint8_t*)0x7fff001feebb = t92;
    *(uint8_t*)0x7fff001feeba = t93;
    *(uint8_t*)0x7fff001feeb9 = t94;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t95;
    *(uint8_t*)0x7fff001feec6 = t96;
    *(uint8_t*)0x7fff001feec5 = t97;
    *(uint8_t*)0x7fff001feec4 = t98;
    *(uint8_t*)0x7fff001feec3 = t99;
    *(uint8_t*)0x7fff001feec2 = t100;
    *(uint8_t*)0x7fff001feec1 = t101;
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
    *(uint8_t*)0x7fff001feee7 = t102;
    *(uint8_t*)0x7fff001feee6 = t103;
    *(uint8_t*)0x7fff001feee5 = t104;
    *(uint8_t*)0x7fff001feee4 = t105;
    *(uint8_t*)0x7fff001feee3 = t106;
    *(uint8_t*)0x7fff001feee2 = t107;
    *(uint8_t*)0x7fff001feee1 = t108;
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
    *(uint8_t*)0x7fff001feeff = t109;
    *(uint8_t*)0x7fff001feefe = t110;
    *(uint8_t*)0x7fff001feefd = t111;
    *(uint8_t*)0x7fff001feefc = t112;
    *(uint8_t*)0x7fff001feefb = t113;
    *(uint8_t*)0x7fff001feefa = t114;
    *(uint8_t*)0x7fff001feef9 = t115;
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
    *(uint8_t*)0x7fff001fef0f = t116;
    *(uint8_t*)0x7fff001fef0e = t117;
    *(uint8_t*)0x7fff001fef0d = t118;
    *(uint8_t*)0x7fff001fef0c = t119;
    *(uint8_t*)0x7fff001fef0b = t120;
    *(uint8_t*)0x7fff001fef0a = t121;
    *(uint8_t*)0x7fff001fef09 = t122;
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
    *(uint8_t*)0x7fff001fef37 = t123;
    *(uint8_t*)0x7fff001fef36 = t124;
    *(uint8_t*)0x7fff001fef35 = t125;
    *(uint8_t*)0x7fff001fef34 = t126;
    *(uint8_t*)0x7fff001fef33 = t127;
    *(uint8_t*)0x7fff001fef32 = t128;
    *(uint8_t*)0x7fff001fef31 = t129;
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
    *(uint8_t*)0x7fff001fef67 = t130;
    *(uint8_t*)0x7fff001fef66 = t131;
    *(uint8_t*)0x7fff001fef65 = t132;
    *(uint8_t*)0x7fff001fef64 = t133;
    *(uint8_t*)0x7fff001fef63 = t134;
    *(uint8_t*)0x7fff001fef62 = t135;
    *(uint8_t*)0x7fff001fef61 = t136;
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
    *(uint8_t*)0x7fff001fef7f = t137;
    *(uint8_t*)0x7fff001fef7e = t138;
    *(uint8_t*)0x7fff001fef7d = t139;
    *(uint8_t*)0x7fff001fef7c = t140;
    *(uint8_t*)0x7fff001fef7b = t141;
    *(uint8_t*)0x7fff001fef7a = t142;
    *(uint8_t*)0x7fff001fef79 = t143;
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
    *(uint8_t*)0x7fff001fefbf = t144;
    *(uint8_t*)0x7fff001fefbe = t145;
    *(uint8_t*)0x7fff001fefbd = t146;
    *(uint8_t*)0x7fff001fefbc = t147;
    *(uint8_t*)0x7fff001fefbb = t148;
    *(uint8_t*)0x7fff001fefba = t149;
    *(uint8_t*)0x7fff001fefb9 = t150;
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

    // 0x180392c77: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1800dc71e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1800dc72f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1816f3aea: push rbp
    *(uint8_t*)0x7fff001fee37 = t144;
    *(uint8_t*)0x7fff001fee36 = t145;
    *(uint8_t*)0x7fff001fee35 = t146;
    *(uint8_t*)0x7fff001fee34 = t147;
    *(uint8_t*)0x7fff001fee33 = t148;
    *(uint8_t*)0x7fff001fee32 = t149;
    *(uint8_t*)0x7fff001fee31 = t150;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1816f3af9: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0xea;
    *(uint8_t*)0x7fff001fedae = 0xe9;
    *(uint8_t*)0x7fff001fedad = 0x49;
    *(uint8_t*)0x7fff001fedac = 0x4e;
    *(uint8_t*)0x7fff001fedab = 0x60;
    *(uint8_t*)0x7fff001fedaa = 0xb9;
    *(uint8_t*)0x7fff001feda9 = 0xb;
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x1816f3b05: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t151;
    *(uint8_t*)0x7fff001fed0e = t152;
    *(uint8_t*)0x7fff001fed0d = t153;
    *(uint8_t*)0x7fff001fed0c = t154;
    *(uint8_t*)0x7fff001fed0b = t155;
    *(uint8_t*)0x7fff001fed0a = t156;
    *(uint8_t*)0x7fff001fed09 = t157;
    *(uint64_t*)0x7fff001fed08 = v2805;

    // 0x1816f3b11: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t158;
    *(uint8_t*)0x7fff001fed8e = t159;
    *(uint8_t*)0x7fff001fed8d = t160;
    *(uint8_t*)0x7fff001fed8c = t161;
    *(uint8_t*)0x7fff001fed8b = t162;
    *(uint8_t*)0x7fff001fed8a = t163;
    *(uint8_t*)0x7fff001fed89 = t164;
    *(uint64_t*)0x7fff001fed88 = v2818;

    // 0x1816f3b20: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t165;
    *(uint8_t*)0x7fff001fed3e = t166;
    *(uint8_t*)0x7fff001fed3d = t167;
    *(uint8_t*)0x7fff001fed3c = t168;
    *(uint8_t*)0x7fff001fed3b = t169;
    *(uint8_t*)0x7fff001fed3a = t170;
    *(uint8_t*)0x7fff001fed39 = t171;
    *(uint64_t*)0x7fff001fed38 = v2831;

    // 0x1816f3b45: cmp r13, rax
    *(bytes<0>*)<sym> = 0x1f26035f3ea5aeb4;

    // 0x1816f3b5d: cmp r13, rax
    *(bytes<0>*)<sym> = 0x6e185d9a373bd18c;

    // 0x1816f3b71: cmp r13, rax
    *(bytes<0>*)<sym> = 0x6e185d9a373bd18b;

    // 0x1816f3b78: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v2913;

    // 0x1816f3b88: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t172;
    *(uint8_t*)0x7fff001fed46 = t173;
    *(uint8_t*)0x7fff001fed45 = t174;
    *(uint8_t*)0x7fff001fed44 = t175;
    *(uint8_t*)0x7fff001fed43 = t176;
    *(uint8_t*)0x7fff001fed42 = t177;
    *(uint8_t*)0x7fff001fed41 = t178;
    *(uint64_t*)0x7fff001fed40 = v2937;

    // 0x1816f3b97: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t179;
    *(uint8_t*)0x7fff001fed36 = t180;
    *(uint8_t*)0x7fff001fed35 = t181;
    *(uint8_t*)0x7fff001fed34 = t182;
    *(uint8_t*)0x7fff001fed33 = t183;
    *(uint8_t*)0x7fff001fed32 = t184;
    *(uint8_t*)0x7fff001fed31 = t185;
    *(uint64_t*)0x7fff001fed30 = v2950;

    // 0x1816f3ba6: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t186;
    *(uint8_t*)0x7fff001fedb6 = t187;
    *(uint8_t*)0x7fff001fedb5 = t188;
    *(uint8_t*)0x7fff001fedb4 = t189;
    *(uint8_t*)0x7fff001fedb3 = t190;
    *(uint8_t*)0x7fff001fedb2 = t191;
    *(uint8_t*)0x7fff001fedb1 = t192;
    *(uint64_t*)0x7fff001fedb0 = v2963;

    // 0x1816f3bb2: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t193;
    *(uint8_t*)0x7fff001fedbe = t194;
    *(uint8_t*)0x7fff001fedbd = t195;
    *(uint8_t*)0x7fff001fedbc = t196;
    *(uint8_t*)0x7fff001fedbb = t197;
    *(uint8_t*)0x7fff001fedba = t198;
    *(uint8_t*)0x7fff001fedb9 = t199;
    *(uint64_t*)0x7fff001fedb8 = v2976;

    // 0x1816f3bbe: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xf0;
    *(uint64_t*)0x7fff001fed78 = v2989;

    // 0x1816f3bcd: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t200;
    *(uint8_t*)0x7fff001fed16 = t201;
    *(uint8_t*)0x7fff001fed15 = t202;
    *(uint8_t*)0x7fff001fed14 = t203;
    *(uint8_t*)0x7fff001fed13 = t204;
    *(uint8_t*)0x7fff001fed12 = t205;
    *(uint8_t*)0x7fff001fed11 = t206;
    *(uint64_t*)0x7fff001fed10 = v3002;

    // 0x1816f3bdc: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x60;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x4;
    *(uint64_t*)0x7fff001fedc8 = v3015;

    // 0x1816f3be8: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t207;
    *(uint8_t*)0x7fff001fed4e = t208;
    *(uint8_t*)0x7fff001fed4d = t209;
    *(uint8_t*)0x7fff001fed4c = t210;
    *(uint8_t*)0x7fff001fed4b = t211;
    *(uint8_t*)0x7fff001fed4a = t212;
    *(uint8_t*)0x7fff001fed49 = t213;
    *(uint64_t*)0x7fff001fed48 = v3028;

    // 0x1816f3bf7: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3041;

    // 0x1816f3c03: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t214;
    *(uint8_t*)0x7fff001fee26 = t215;
    *(uint8_t*)0x7fff001fee25 = t216;
    *(uint8_t*)0x7fff001fee24 = t217;
    *(uint8_t*)0x7fff001fee23 = t218;
    *(uint8_t*)0x7fff001fee22 = t219;
    *(uint8_t*)0x7fff001fee21 = t220;
    *(uint64_t*)0x7fff001fee20 = v3054;

    // 0x1816f3c07: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v2673;

    // 0x1816f3c27: cmp rdi, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816f3c5a: cmp r9d, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816f3c78: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816f3ca7: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816f3d10: mov qword ptr [rdi + rsi], r9
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x80;
    *(uint8_t*)0x1a = 0x33;
    *(uint8_t*)0x19 = 0x10;
    *(uint64_t*)0x18 = v3401;

    // 0x1816f3d34: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x29;
    *(uint8_t*)0x7fff001fed2e = 0xcc;
    *(uint8_t*)0x7fff001fed2d = 0xc3;
    *(uint8_t*)0x7fff001fed2c = 0x1f;
    *(uint8_t*)0x7fff001fed2b = 0x2f;
    *(uint8_t*)0x7fff001fed2a = 0x61;
    *(uint8_t*)0x7fff001fed29 = 0x61;
    *(uint64_t*)0x7fff001fed28 = v3426;

    // 0x1816f3d48: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x56;
    *(uint8_t*)0x7fff001fed1e = 0xa8;
    *(uint8_t*)0x7fff001fed1d = 0xff;
    *(uint8_t*)0x7fff001fed1c = 0x4a;
    *(uint8_t*)0x7fff001fed1b = 0x3;
    *(uint8_t*)0x7fff001fed1a = 0xc1;
    *(uint8_t*)0x7fff001fed19 = 0x7;
    *(uint64_t*)0x7fff001fed18 = v3465;

    // 0x1816f3d6b: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0xb5;
    *(uint8_t*)0x7fff001fed26 = 0x55;
    *(uint8_t*)0x7fff001fed25 = 0x2e;
    *(uint8_t*)0x7fff001fed24 = 0xf3;
    *(uint8_t*)0x7fff001fed23 = 0xf9;
    *(uint8_t*)0x7fff001fed22 = 0x53;
    *(uint8_t*)0x7fff001fed21 = 0xd5;
    *(uint64_t*)0x7fff001fed20 = v3504;

    // 0x1816f3d75: mov qword ptr [rsi + rcx], rdi
    *(uint8_t*)0x7 = 0xb;
    *(uint8_t*)0x6 = 0xfe;
    *(uint8_t*)0x5 = 0x2e;
    *(uint8_t*)0x4 = 0x3d;
    *(uint8_t*)0x3 = 0xfd;
    *(uint8_t*)0x2 = 0x14;
    *(uint8_t*)0x1 = 0xdd;
    *(uint64_t*)0x0 = v3523;

    // 0x1816f3ddd: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x40;
    *(uint8_t*)0x7fff001fed76 = 0x69;
    *(uint8_t*)0x7fff001fed75 = 0x21;
    *(uint8_t*)0x7fff001fed74 = 0x9d;
    *(uint8_t*)0x7fff001fed73 = 0x8;
    *(uint8_t*)0x7fff001fed72 = 0x90;
    *(uint8_t*)0x7fff001fed71 = 0xa9;
    *(uint64_t*)0x7fff001fed70 = v3650;

    // 0x1816f3e01: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x85;
    *(uint8_t*)0x7fff001fed5e = 0x20;
    *(uint8_t*)0x7fff001fed5d = 0x16;
    *(uint8_t*)0x7fff001fed5c = 0x8e;
    *(uint8_t*)0x7fff001fed5b = 0xa9;
    *(uint8_t*)0x7fff001fed5a = 0xd2;
    *(uint8_t*)0x7fff001fed59 = 0x7c;
    *(uint64_t*)0x7fff001fed58 = v3687;

    // 0x1816f3e1c: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x7a;
    *(uint8_t*)0x7fff001fed66 = 0xdf;
    *(uint8_t*)0x7fff001fed65 = 0xe9;
    *(uint8_t*)0x7fff001fed64 = 0x71;
    *(uint8_t*)0x7fff001fed63 = 0xb2;
    *(uint8_t*)0x7fff001fed62 = 0x15;
    *(uint8_t*)0x7fff001fed61 = 0x79;
    *(uint64_t*)0x7fff001fed60 = v3714;

    // 0x1816f3e30: mov qword ptr [r9 + rdi], r8
    *(uint8_t*)0x180320b1f = 0x0;
    *(uint8_t*)0x180320b1e = 0x0;
    *(uint8_t*)0x180320b1d = 0x0;
    *(uint8_t*)0x180320b1c = 0x0;
    *(uint8_t*)0x180320b1b = 0x5b;
    *(uint8_t*)0x180320b1a = 0xe7;
    *(uint8_t*)0x180320b19 = 0xf6;
    *(uint64_t*)0x180320b18 = v3733;

    // 0x1816f3e6c: cmp r13, r9
    *(bytes<0>*)<sym> = 0x4709318ed5f33dd1;

    // 0x1816f3e6f: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1816f3e7f: cmp r13, r9
    *(bytes<0>*)<sym> = 0x4709318ed5f33dd2;

    // 0x1816f3ecc: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x7f;
    *(uint8_t*)0x7fff001fed52 = 0xff;
    *(uint8_t*)0x7fff001fed51 = 0xb6;
    *(uint64_t*)0x7fff001fed50 = v2875;

    // 0x1816f3f32: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2873;

    // 0x1816f3f47: mov qword ptr [rax + rdi], r8
    *(uint8_t*)0x180320b27 = 0x0;
    *(uint8_t*)0x180320b26 = 0x0;
    *(uint8_t*)0x180320b25 = 0x0;
    *(uint8_t*)0x180320b24 = 0x0;
    *(uint8_t*)0x180320b23 = 0x68;
    *(uint8_t*)0x180320b22 = 0xea;
    *(uint8_t*)0x180320b21 = 0xd7;
    *(uint64_t*)0x180320b20 = v4041;

    // 0x1816f3f5d: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0xb;
    *(uint8_t*)0x7fff001fed6e = 0xfe;
    *(uint8_t*)0x7fff001fed6d = 0x2e;
    *(uint8_t*)0x7fff001fed6c = 0x3d;
    *(uint8_t*)0x7fff001fed6b = 0xfd;
    *(uint8_t*)0x7fff001fed6a = 0x14;
    *(uint8_t*)0x7fff001fed69 = 0xdd;
    *(uint64_t*)0x7fff001fed68 = v4078;

    // 0x1816f407a: mov qword ptr [rbp - 0x28], r12
    *(uint64_t*)0x7fff001fee08 = v3163;

    // 0x1816f40bd: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0x70;
    *(uint8_t*)0x7fff001fed86 = 0x33;
    *(uint8_t*)0x7fff001fed85 = 0xea;
    *(uint8_t*)0x7fff001fed84 = 0x35;
    *(uint8_t*)0x7fff001fed83 = 0xbf;
    *(uint8_t*)0x7fff001fed82 = 0x1c;
    *(uint8_t*)0x7fff001fed81 = 0xdc;
    *(uint64_t*)0x7fff001fed80 = v4498;

    // 0x1816f4114: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xcdbddc8aaa6cfe18;

    // 0x1816f4125: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4612;

    // 0x1816f4147: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4633;

    // 0x1816f41fc: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4846;

    // 0x1816f4228: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4697;

    // 0x1816f425e: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xa0ccb58c1602d6f5;

    // 0x1816f4272: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4981;

    // 0x1816f436e: mov byte ptr [rbp - 1], sil
    *(uint8_t*)0x7fff001fee2f = 0x88;

    // 0x1816f4375: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = 0xf7;
    *(uint8_t*)0x7fff001fede6 = 0x96;
    *(uint8_t*)0x7fff001fede5 = 0x5a;
    *(uint8_t*)0x7fff001fede4 = 0x18;
    *(uint8_t*)0x7fff001fede3 = 0xee;
    *(uint8_t*)0x7fff001fede2 = 0x80;
    *(uint8_t*)0x7fff001fede1 = 0x32;
    *(uint64_t*)0x7fff001fede0 = v2844;

    // 0x1816f438d: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5327;

    // 0x1816f43d8: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xa8650de06fbdbc45;

    // 0x1816f4410: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5481;

    // 0x1816f44fe: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5767;

    // 0x1816f4548: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x43cdb9e2e8a950e5;

    // 0x1816f458d: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x3c;
    *(uint8_t*)0x7fff001fee0e = 0x81;
    *(uint8_t*)0x7fff001fee0d = 0x6d;
    *(uint8_t*)0x7fff001fee0c = 0xf;
    *(uint8_t*)0x7fff001fee0b = 0xbb;
    *(uint8_t*)0x7fff001fee0a = 0xa0;
    *(uint8_t*)0x7fff001fee09 = 0x3d;
    *(uint64_t*)0x7fff001fee08 = v5934;

    // 0x1816f45ce: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x70;
    *(uint8_t*)0x7fff001fed96 = 0x21;
    *(uint8_t*)0x7fff001fed95 = 0x61;
    *(uint8_t*)0x7fff001fed94 = 0x3a;
    *(uint8_t*)0x7fff001fed93 = 0xd7;
    *(uint8_t*)0x7fff001fed92 = 0xc4;
    *(uint8_t*)0x7fff001fed91 = 0xfa;
    *(uint64_t*)0x7fff001fed90 = v6026;

    // 0x1816f4663: mov qword ptr [r13], r9
    *(uint8_t*)0x7fff001fee47 = 0x70;
    *(uint8_t*)0x7fff001fee46 = 0x21;
    *(uint8_t*)0x7fff001fee45 = 0x61;
    *(uint8_t*)0x7fff001fee44 = 0x3a;
    *(uint8_t*)0x7fff001fee43 = 0xd7;
    *(uint8_t*)0x7fff001fee42 = 0xc4;
    *(uint8_t*)0x7fff001fee41 = 0xfa;
    *(uint64_t*)0x7fff001fee40 = v6034;

    // 0x1816f4667: mov qword ptr [r13 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t221;
    *(uint8_t*)0x7fff001fee7e = t222;
    *(uint8_t*)0x7fff001fee7d = t223;
    *(uint8_t*)0x7fff001fee7c = t224;
    *(uint8_t*)0x7fff001fee7b = t225;
    *(uint8_t*)0x7fff001fee7a = t226;
    *(uint8_t*)0x7fff001fee79 = t227;
    *(uint64_t*)0x7fff001fee78 = v6243;

    // 0x1816f46e8: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5881;

    // 0x1816f46f6: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t228;
    *(uint8_t*)0x7fff001fee16 = t229;
    *(uint8_t*)0x7fff001fee15 = t230;
    *(uint8_t*)0x7fff001fee14 = t231;
    *(uint8_t*)0x7fff001fee13 = t232;
    *(uint8_t*)0x7fff001fee12 = t233;
    *(uint8_t*)0x7fff001fee11 = t234;
    *(uint64_t*)0x7fff001fee10 = v6431;

    // 0x1816f4735: mov qword ptr [r13 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t235;
    *(uint8_t*)0x7fff001feebe = t236;
    *(uint8_t*)0x7fff001feebd = t237;
    *(uint8_t*)0x7fff001feebc = t238;
    *(uint8_t*)0x7fff001feebb = t239;
    *(uint8_t*)0x7fff001feeba = t240;
    *(uint8_t*)0x7fff001feeb9 = t241;
    *(uint64_t*)0x7fff001feeb8 = v6558;

    // 0x1816f4807: mov qword ptr [r13 + 0x80], r9
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x5b;
    *(uint8_t*)0x7fff001feec2 = 0xe7;
    *(uint8_t*)0x7fff001feec1 = 0xf6;
    *(uint64_t*)0x7fff001feec0 = v6828;

    // 0x1816f482c: mov qword ptr [r13 + 0xa0], rdx
    *(uint8_t*)0x7fff001feee7 = t242;
    *(uint8_t*)0x7fff001feee6 = t243;
    *(uint8_t*)0x7fff001feee5 = t244;
    *(uint8_t*)0x7fff001feee4 = t245;
    *(uint8_t*)0x7fff001feee3 = t246;
    *(uint8_t*)0x7fff001feee2 = t247;
    *(uint8_t*)0x7fff001feee1 = t248;
    *(uint64_t*)0x7fff001feee0 = v6879;

    // 0x1816f4845: mov qword ptr [r13 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t249;
    *(uint8_t*)0x7fff001feefe = t250;
    *(uint8_t*)0x7fff001feefd = t251;
    *(uint8_t*)0x7fff001feefc = t252;
    *(uint8_t*)0x7fff001feefb = t253;
    *(uint8_t*)0x7fff001feefa = t254;
    *(uint8_t*)0x7fff001feef9 = t255;
    *(uint64_t*)0x7fff001feef8 = v6914;

    // 0x1816f4924: mov qword ptr [r12 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t256;
    *(uint8_t*)0x7fff001fef0e = t257;
    *(uint8_t*)0x7fff001fef0d = t258;
    *(uint8_t*)0x7fff001fef0c = t259;
    *(uint8_t*)0x7fff001fef0b = t260;
    *(uint8_t*)0x7fff001fef0a = t261;
    *(uint8_t*)0x7fff001fef09 = t262;
    *(uint64_t*)0x7fff001fef08 = v7203;

    // 0x1816f4930: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t263;
    *(uint8_t*)0x7fff001fef36 = t264;
    *(uint8_t*)0x7fff001fef35 = t265;
    *(uint8_t*)0x7fff001fef34 = t266;
    *(uint8_t*)0x7fff001fef33 = t267;
    *(uint8_t*)0x7fff001fef32 = t268;
    *(uint8_t*)0x7fff001fef31 = t269;
    *(uint64_t*)0x7fff001fef30 = v7224;

    // 0x1816f4979: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = 0xb;
    *(uint8_t*)0x7fff001fefb6 = 0xfe;
    *(uint8_t*)0x7fff001fefb5 = 0x2e;
    *(uint8_t*)0x7fff001fefb4 = 0x3d;
    *(uint8_t*)0x7fff001fefb3 = 0xfd;
    *(uint8_t*)0x7fff001fefb2 = 0x14;
    *(uint8_t*)0x7fff001fefb1 = 0xdd;
    *(uint64_t*)0x7fff001fefb0 = v7311;

    // 0x1816f49b7: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = 0x6c;
    *(uint8_t*)0x7fff001fefde = 0x2f;
    *(uint8_t*)0x7fff001fefdd = 0xe4;
    *(uint8_t*)0x7fff001fefdc = 0x2a;
    *(uint8_t*)0x7fff001fefdb = 0xe9;
    *(uint8_t*)0x7fff001fefda = 0x43;
    *(uint8_t*)0x7fff001fefd9 = 0x21;
    *(uint64_t*)0x7fff001fefd8 = v7374;

    // 0x1803eb3f9: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xb3;
    *(uint64_t*)0x7fff001fee38 = 0x1803eb3fe;

    // 0x1803eb406: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xb4;
    *(uint64_t*)0x7fff001feff8 = 0x1803eb40b;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t270;
    *(uint8_t*)0x7fff001feff6 = t271;
    *(uint8_t*)0x7fff001feff5 = t272;
    *(uint8_t*)0x7fff001feff4 = t273;
    *(uint8_t*)0x7fff001feff3 = t274;
    *(uint8_t*)0x7fff001feff2 = t275;
    *(uint8_t*)0x7fff001feff1 = t276;
    *(uint64_t*)0x7fff001feff0 = v7623;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t277;
    *(uint8_t*)0x7fff001fefee = t278;
    *(uint8_t*)0x7fff001fefed = t279;
    *(uint8_t*)0x7fff001fefec = t280;
    *(uint8_t*)0x7fff001fefeb = t281;
    *(uint8_t*)0x7fff001fefea = t282;
    *(uint8_t*)0x7fff001fefe9 = t283;
    *(uint64_t*)0x7fff001fefe8 = v7581;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t284;
    *(uint8_t*)0x7fff001fefe6 = t285;
    *(uint8_t*)0x7fff001fefe5 = t286;
    *(uint8_t*)0x7fff001fefe4 = t287;
    *(uint8_t*)0x7fff001fefe3 = t288;
    *(uint8_t*)0x7fff001fefe2 = t289;
    *(uint8_t*)0x7fff001fefe1 = t290;
    *(uint64_t*)0x7fff001fefe0 = v7615;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v7609;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t291;
```
