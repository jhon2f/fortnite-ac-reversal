# Devirtualized pseudocode — chain bdll_1803dba58

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803dba58` |
| seed | `0x1fe90751a11af294` |
| insns_emulated | `3592` |
| expected_insns | `859` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb0298e54db681b2b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 883 |
| raw mem_writes | 6294 |
| stmts after lifting | 2061 |
| constant-only writes before fold | 1321 |
| constant-only writes after fold  | 1321 |
| byte-stores coalesced | 112 |
| stmts killed by DCE | 783 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.47 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x1076e07c237d7c81
   rdx = 0x40
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef48
   rip = 0xb0298e54db681b2d
```

## CSE common sub-expressions

```
    t1 = (v2822 + v2057)
    t2 = (v2841 - v2829)
    t3 = (v2851 + v2843)
    t4 = concat(extract<63:8>(v2050), 0x0)
    t5 = (v5336 - v5338)
    t6 = (v5457 * v5459)
    t7 = (v5518 * v5459)
    t8 = (v5524 + v5520)
    t9 = (v5540 + v5532)
   t10 = (v5497 + v5560)
   t11 = -(v5560)
   t12 = (v5580 * v5459)
   t13 = (v5582 * v5489)
   t14 = (v5584 + v5572)
   t15 = (v5588 + v5572)
   t16 = (v5668 - v5666)
   t17 = (v7201 * v7199)
   t18 = (v7207 >> 0x20)
   t19 = (v7216 >> 0x3c)
   t20 = (v7209 >> (zext<64>(extract<7:0>(v7218)) & 0x3f))
   t21 = (v7203 ^ v7225)
   t22 = (v7263 * v7199)
   t23 = (v7270 ^ v7037)
   t24 = (v7325 * v7274)
   t25 = (v7331 ^ v7327)
   t26 = zext<?>(v7353)
   t27 = (v7363 * v7274)
   t28 = (v7369 ^ v7365)
   t29 = (((~(v7418) & ~(v7422)) == 1) ? v7371 : v7414)
   t30 = (v7426 * v7274)
   t31 = (v7432 ^ v7037)
   t32 = (v7445 ^ v7428)
   t33 = (v7459 * v7274)
   t34 = (v7465 - v7461)
   t35 = extract<63:56>(v2059)
   t36 = extract<55:48>(v2059)
   t37 = extract<47:40>(v2059)
   t38 = extract<39:32>(v2059)
   t39 = extract<31:24>(v2059)
   t40 = extract<23:16>(v2059)
   t41 = extract<15:8>(v2059)
   t42 = extract<63:56>(v2050)
   t43 = extract<55:48>(v2050)
   t44 = extract<47:40>(v2050)
   t45 = extract<39:32>(v2050)
   t46 = extract<31:24>(v2050)
   t47 = extract<23:16>(v2050)
   t48 = extract<15:8>(v2050)
   t49 = extract<63:56>(v2056)
   t50 = extract<55:48>(v2056)
   t51 = extract<47:40>(v2056)
   t52 = extract<39:32>(v2056)
   t53 = extract<31:24>(v2056)
   t54 = extract<23:16>(v2056)
   t55 = extract<15:8>(v2056)
   t56 = extract<63:56>(v2048)
   t57 = extract<55:48>(v2048)
   t58 = extract<47:40>(v2048)
   t59 = extract<39:32>(v2048)
   t60 = extract<31:24>(v2048)
   t61 = extract<23:16>(v2048)
   t62 = extract<15:8>(v2048)
   t63 = extract<63:56>(v2049)
   t64 = extract<55:48>(v2049)
   t65 = extract<47:40>(v2049)
   t66 = extract<39:32>(v2049)
   t67 = extract<31:24>(v2049)
   t68 = extract<23:16>(v2049)
   t69 = extract<15:8>(v2049)
   t70 = extract<63:56>(v2055)
   t71 = extract<55:48>(v2055)
   t72 = extract<47:40>(v2055)
   t73 = extract<39:32>(v2055)
   t74 = extract<31:24>(v2055)
   t75 = extract<23:16>(v2055)
   t76 = extract<15:8>(v2055)
   t77 = extract<63:56>(v2054)
   t78 = extract<55:48>(v2054)
   t79 = extract<47:40>(v2054)
   t80 = extract<39:32>(v2054)
   t81 = extract<31:24>(v2054)
   t82 = extract<23:16>(v2054)
   t83 = extract<15:8>(v2054)
   t84 = extract<63:56>(v2051)
   t85 = extract<55:48>(v2051)
   t86 = extract<47:40>(v2051)
   t87 = extract<39:32>(v2051)
   t88 = extract<31:24>(v2051)
   t89 = extract<23:16>(v2051)
   t90 = extract<15:8>(v2051)
   t91 = extract<63:56>(v2247)
   t92 = extract<55:48>(v2247)
   t93 = extract<47:40>(v2247)
   t94 = extract<39:32>(v2247)
   t95 = extract<31:24>(v2247)
   t96 = extract<23:16>(v2247)
   t97 = extract<15:8>(v2247)
   t98 = extract<63:56>(v2058)
   t99 = extract<55:48>(v2058)
  t100 = extract<47:40>(v2058)
  t101 = extract<39:32>(v2058)
  t102 = extract<31:24>(v2058)
  t103 = extract<23:16>(v2058)
  t104 = extract<15:8>(v2058)
  t105 = extract<63:56>(v2053)
  t106 = extract<55:48>(v2053)
  t107 = extract<47:40>(v2053)
  t108 = extract<39:32>(v2053)
  t109 = extract<31:24>(v2053)
  t110 = extract<23:16>(v2053)
  t111 = extract<15:8>(v2053)
  t112 = extract<63:56>(v2057)
  t113 = extract<55:48>(v2057)
  t114 = extract<47:40>(v2057)
  t115 = extract<39:32>(v2057)
  t116 = extract<31:24>(v2057)
  t117 = extract<23:16>(v2057)
  t118 = extract<15:8>(v2057)
  t119 = extract<63:56>(v4097)
  t120 = extract<55:48>(v4097)
  t121 = extract<47:40>(v4097)
  t122 = extract<39:32>(v4097)
  t123 = extract<31:24>(v4097)
  t124 = extract<23:16>(v4097)
  t125 = extract<15:8>(v4097)
  t126 = extract<63:56>(v4110)
  t127 = extract<55:48>(v4110)
  t128 = extract<47:40>(v4110)
  t129 = extract<39:32>(v4110)
  t130 = extract<31:24>(v4110)
  t131 = extract<23:16>(v4110)
  t132 = extract<15:8>(v4110)
  t133 = extract<63:56>(v4136)
  t134 = extract<55:48>(v4136)
  t135 = extract<47:40>(v4136)
  t136 = extract<39:32>(v4136)
  t137 = extract<31:24>(v4136)
  t138 = extract<23:16>(v4136)
  t139 = extract<15:8>(v4136)
  t140 = extract<63:56>(v4149)
  t141 = extract<55:48>(v4149)
  t142 = extract<47:40>(v4149)
  t143 = extract<39:32>(v4149)
  t144 = extract<31:24>(v4149)
  t145 = extract<23:16>(v4149)
  t146 = extract<15:8>(v4149)
  t147 = extract<63:56>(v4162)
  t148 = extract<55:48>(v4162)
  t149 = extract<47:40>(v4162)
  t150 = extract<39:32>(v4162)
  t151 = extract<31:24>(v4162)
  t152 = extract<23:16>(v4162)
  t153 = extract<15:8>(v4162)
  t154 = extract<63:56>(v4175)
  t155 = extract<55:48>(v4175)
  t156 = extract<47:40>(v4175)
  t157 = extract<39:32>(v4175)
  t158 = extract<31:24>(v4175)
  t159 = extract<23:16>(v4175)
  t160 = extract<15:8>(v4175)
  t161 = extract<63:56>(v4188)
  t162 = extract<55:48>(v4188)
  t163 = extract<47:40>(v4188)
  t164 = extract<39:32>(v4188)
  t165 = extract<31:24>(v4188)
  t166 = extract<23:16>(v4188)
  t167 = extract<15:8>(v4188)
  t168 = extract<63:56>(v5381)
  t169 = extract<55:48>(v5381)
  t170 = extract<47:40>(v5381)
  t171 = extract<39:32>(v5381)
  t172 = extract<31:24>(v5381)
  t173 = extract<23:16>(v5381)
  t174 = extract<15:8>(v5381)
  t175 = extract<63:56>(v5645)
  t176 = extract<55:48>(v5645)
  t177 = extract<47:40>(v5645)
  t178 = extract<39:32>(v5645)
  t179 = extract<31:24>(v5645)
  t180 = extract<23:16>(v5645)
  t181 = extract<15:8>(v5645)
  t182 = extract<63:56>(v5682)
  t183 = extract<55:48>(v5682)
  t184 = extract<47:40>(v5682)
  t185 = extract<39:32>(v5682)
  t186 = extract<31:24>(v5682)
  t187 = extract<23:16>(v5682)
  t188 = extract<15:8>(v5682)
  t189 = extract<63:56>(v5745)
  t190 = extract<55:48>(v5745)
  t191 = extract<47:40>(v5745)
  t192 = extract<39:32>(v5745)
  t193 = extract<31:24>(v5745)
  t194 = extract<23:16>(v5745)
  t195 = extract<15:8>(v5745)
  t196 = extract<63:56>(v7031)
  t197 = extract<55:48>(v7031)
  t198 = extract<47:40>(v7031)
  t199 = extract<39:32>(v7031)
  t200 = extract<31:24>(v7031)
  t201 = extract<23:16>(v7031)
  t202 = extract<15:8>(v7031)
  t203 = extract<63:56>(v7035)
  t204 = extract<55:48>(v7035)
  t205 = extract<47:40>(v7035)
  t206 = extract<39:32>(v7035)
  t207 = extract<31:24>(v7035)
  t208 = extract<23:16>(v7035)
  t209 = extract<15:8>(v7035)
  t210 = extract<63:56>(v7055)
  t211 = extract<55:48>(v7055)
  t212 = extract<47:40>(v7055)
  t213 = extract<39:32>(v7055)
  t214 = extract<31:24>(v7055)
  t215 = extract<23:16>(v7055)
  t216 = extract<15:8>(v7055)
  t217 = extract<63:56>(v7051)
  t218 = extract<55:48>(v7051)
  t219 = extract<47:40>(v7051)
  t220 = extract<39:32>(v7051)
  t221 = extract<31:24>(v7051)
  t222 = extract<23:16>(v7051)
  t223 = extract<15:8>(v7051)
  t224 = extract<63:56>(v7009)
  t225 = extract<55:48>(v7009)
  t226 = extract<47:40>(v7009)
  t227 = extract<39:32>(v7009)
  t228 = extract<31:24>(v7009)
  t229 = extract<23:16>(v7009)
  t230 = extract<15:8>(v7009)
  t231 = extract<63:56>(v7065)
  t232 = extract<55:48>(v7065)
  t233 = extract<47:40>(v7065)
  t234 = extract<39:32>(v7065)
  t235 = extract<31:24>(v7065)
  t236 = extract<23:16>(v7065)
  t237 = extract<15:8>(v7065)
  t238 = extract<63:56>(v7043)
  t239 = extract<55:48>(v7043)
  t240 = extract<47:40>(v7043)
  t241 = extract<39:32>(v7043)
  t242 = extract<31:24>(v7043)
  t243 = extract<23:16>(v7043)
  t244 = extract<15:8>(v7043)
  t245 = extract<63:56>(v7191)
  t246 = extract<55:48>(v7191)
  t247 = extract<47:40>(v7191)
  t248 = extract<39:32>(v7191)
  t249 = extract<31:24>(v7191)
  t250 = extract<23:16>(v7191)
  t251 = extract<15:8>(v7191)
  t252 = extract<63:56>(v7193)
  t253 = extract<55:48>(v7193)
  t254 = extract<47:40>(v7193)
  t255 = extract<39:32>(v7193)
  t256 = extract<31:24>(v7193)
  t257 = extract<23:16>(v7193)
  t258 = extract<15:8>(v7193)
  t259 = extract<31:0>(v7333)
  t260 = -(v7380)
  t261 = extract<63:56>(v7037)
  t262 = extract<55:48>(v7037)
  t263 = extract<47:40>(v7037)
  t264 = extract<39:32>(v7037)
  t265 = extract<31:24>(v7037)
  t266 = extract<23:16>(v7037)
  t267 = extract<15:8>(v7037)
  t268 = extract<7:0>(v7461)
  t269 = (0x2 * extract<7:0>(v7461))
  t270 = (0x3 * extract<7:0>(v7461))
  t271 = (0x4 * extract<7:0>(v7461))
  t272 = (0x5 * extract<7:0>(v7461))
  t273 = (0x6 * extract<7:0>(v7461))
  t274 = (0x7 * extract<7:0>(v7461))
  t275 = (0x8 * extract<7:0>(v7461))
  t276 = (0x9 * extract<7:0>(v7461))
  t277 = (0xa * extract<7:0>(v7461))
  t278 = (0xb * extract<7:0>(v7461))
  t279 = (0xc * extract<7:0>(v7461))
  t280 = (0xd * extract<7:0>(v7461))
  t281 = (0xe * extract<7:0>(v7461))
  t282 = (0xf * extract<7:0>(v7461))
  t283 = (0x10 * extract<7:0>(v7461))
  t284 = (0x11 * extract<7:0>(v7461))
  t285 = (0x12 * extract<7:0>(v7461))
  t286 = (0x13 * extract<7:0>(v7461))
  t287 = (0x14 * extract<7:0>(v7461))
  t288 = (0x15 * extract<7:0>(v7461))
  t289 = (0x16 * extract<7:0>(v7461))
  t290 = (0x17 * extract<7:0>(v7461))
  t291 = (0x18 * extract<7:0>(v7461))
  t292 = (0x19 * extract<7:0>(v7461))
  t293 = (0x1a * extract<7:0>(v7461))
  t294 = (0x1b * extract<7:0>(v7461))
  t295 = (0x1c * extract<7:0>(v7461))
  t296 = (0x1d * extract<7:0>(v7461))
  t297 = (0x1e * extract<7:0>(v7461))
  t298 = (0x1f * extract<7:0>(v7461))
  t299 = (0x20 * extract<7:0>(v7461))
  t300 = (0x21 * extract<7:0>(v7461))
  t301 = (0x22 * extract<7:0>(v7461))
  t302 = (0x23 * extract<7:0>(v7461))
  t303 = (0x24 * extract<7:0>(v7461))
  t304 = (0x25 * extract<7:0>(v7461))
  t305 = (0x26 * extract<7:0>(v7461))
  t306 = (0x27 * extract<7:0>(v7461))
  t307 = (0x28 * extract<7:0>(v7461))
  t308 = (0x29 * extract<7:0>(v7461))
  t309 = (0x2a * extract<7:0>(v7461))
  t310 = (0x2b * extract<7:0>(v7461))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180b5ad1f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1812c07f7: mov rbp, rsp
    rbp = v2796;

    // 0x1812c0801: mov rsi, qword ptr [r12 + 0x1a8]
    rsi = v2757;

    // 0x1812c0816: add rcx, qword ptr [r12 + 0x178]
    rcx = t1;

    // 0x1812c081e: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v2742;

    // 0x1812c082d: mov rdx, rax
    rdx = v2839;

    // 0x1812c0830: sub rdx, rcx
    rdx = t2;

    // 0x1812c083d: add r15, rdx
    r15 = t3;

    // 0x1812c084d: seta r8b
    r8 = t4;

    // 0x1812c0889: add r15, rcx
    r15 = v2829;

    // 0x1812c08b5: add rdi, rcx
    rdi = v2953;

    // 0x1812c08e4: mov rdi, r13
    rdi = v2837;

    // 0x1812c08ee: mov rcx, rdi
    rcx = v3043;

    // 0x1812c08f5: mov rdx, rdi
    rdx = v3043;

    // 0x1812c0910: mov rdi, r13
    rdi = v2837;

    // 0x1812c091a: mov rcx, rdi
    rcx = v3094;

    // 0x1812c0921: mov r8, rdi
    r8 = v3094;

    // 0x1812c0928: mov r10, qword ptr [r12 + 0x198]
    r10 = v2729;

    // 0x1812c0936: mov r14, r8
    r14 = v3125;

    // 0x1812c0943: mov r9, r10
    r9 = v3116;

    // 0x1812c094d: mov rcx, r9
    rcx = v3145;

    // 0x1812c0954: mov r8, r9
    r8 = v3145;

    // 0x1812c0973: mov r9, r10
    r9 = v3116;

    // 0x1812c097d: mov rcx, r9
    rcx = v3200;

    // 0x1812c0984: mov rdi, r9
    rdi = v3200;

    // 0x1812c09af: mov r8, r10
    r8 = v3116;

    // 0x1812c09b2: mov rax, r10
    rax = v3116;

    // 0x1812c09c3: mov rcx, r8
    rcx = v3280;

    // 0x1812c09ca: mov r10, r8
    r10 = v3280;

    // 0x1812c0a1d: mov rcx, rax
    rcx = v3389;

    // 0x1812c0a24: mov r14, rax
    r14 = v3389;

    // 0x1812c0a58: mov r9, r13
    r9 = v2837;

    // 0x1812c0a62: mov rcx, r9
    rcx = v3473;

    // 0x1812c0a69: mov r10, r9
    r10 = v3473;

    // 0x1812c0a94: mov r10, r13
    r10 = v2837;

    // 0x1812c0aa5: mov rcx, r10
    rcx = v3551;

    // 0x1812c0aac: mov r14, r10
    r14 = v3551;

    // 0x1812c0ae1: mov r10, r13
    r10 = v2837;

    // 0x1812c0aeb: mov rcx, r10
    rcx = v3634;

    // 0x1812c0af2: mov r14, r10
    r14 = v3634;

    // 0x1812c0b4e: mov rbx, qword ptr [r12 + 0x170]
    rbx = v2411;

    // 0x1812c0b60: mov r8, rbx
    r8 = v3757;

    // 0x1812c0b63: xor r8, rdi
    r8 = v3759;

    // 0x1812c0b6a: mov rcx, r8
    rcx = v3770;

    // 0x1812c0b71: mov r9, r8
    r9 = v3770;

    // 0x1812c0b88: mov r14, rbx
    r14 = v3757;

    // 0x1812c0b8b: xor r14, r10
    r14 = v3806;

    // 0x1812c0b92: mov rcx, r14
    rcx = v3817;

    // 0x1812c0b99: mov r8, r14
    r8 = v3817;

    // 0x1812c0bbb: mov r10, rbx
    r10 = v3757;

    // 0x1812c0bbe: xor r10, rdi
    r10 = v3868;

    // 0x1812c0bc5: mov rcx, r10
    rcx = v3879;

    // 0x1812c0bcc: mov r14, r10
    r14 = v3879;

    // 0x1812c0c18: sub rdi, r11
    rdi = v3986;

    // 0x1812c0c1b: imul rdi, rsi
    rdi = v3988;

    // 0x1812c0c30: mov r14, rbx
    r14 = v3757;

    // 0x1812c0c33: xor r14, r10
    r14 = v4009;

    // 0x1812c0c3a: mov rcx, r14
    rcx = v4020;

    // 0x1812c0c41: mov r13, r14
    r13 = v4020;

    // 0x1812c0c65: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1812c0c6d: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1812c0c79: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1812c0c85: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1812c0c8e: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x1812c0c9a: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x1812c0ca6: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x1812c0cb5: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x1812c0cc1: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x1812c0cf9: mov rsi, rbx
    rsi = v3757;

    // 0x1812c0cfc: xor rsi, rdx
    rsi = v4229;

    // 0x1812c0d03: mov rcx, rsi
    rcx = v4240;

    // 0x1812c0d0a: mov r14, rsi
    r14 = v4240;

    // 0x1812c0d1e: add rdi, r11
    rdi = v3996;

    // 0x1812c0d35: add r10, rdi
    r10 = v4287;

    // 0x1812c0d42: mov rdi, r8
    rdi = v4203;

    // 0x1812c0d45: xor rdi, rsi
    rdi = v4325;

    // 0x1812c0d4c: mov rcx, rdi
    rcx = v4336;

    // 0x1812c0d53: mov rdx, rdi
    rdx = v4336;

    // 0x1812c0d67: mov r14, r8
    r14 = v4203;

    // 0x1812c0d6a: mov r11, r8
    r11 = v4203;

    // 0x1812c0d6d: xor r14, r9
    r14 = v4365;

    // 0x1812c0d74: mov rcx, r14
    rcx = v4378;

    // 0x1812c0d7b: mov rax, r14
    rax = v4378;

    // 0x1812c0dad: mov rdi, r8
    rdi = v4203;

    // 0x1812c0db0: xor rdi, rdx
    rdi = v4445;

    // 0x1812c0db7: mov rcx, rdi
    rcx = v4456;

    // 0x1812c0dbe: mov r9, rdi
    r9 = v4456;

    // 0x1812c0ddf: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2818;

    // 0x1812c0dfe: imul r13, rdx
    r13 = v4525;

    // 0x1812c0e12: mov rdi, r11
    rdi = v4369;

    // 0x1812c0e15: mov r9, r11
    r9 = v4369;

    // 0x1812c0e1c: xor rdi, rsi
    rdi = v4559;

    // 0x1812c0e23: mov rcx, rdi
    rcx = v4583;

    // 0x1812c0e2a: mov r14, rdi
    r14 = v4583;

    // 0x1812c0e3e: mov r11, qword ptr [rbp - 0x58]
    r11 = v3013;

    // 0x1812c0e42: mov r15, qword ptr [rbp - 0x18]
    r15 = v2983;

    // 0x1812c0e72: mov r14, rsi
    r14 = v4670;

    // 0x1812c0e83: xor r9, rdx
    r9 = v4690;

    // 0x1812c0e8a: mov rcx, r9
    rcx = v4699;

    // 0x1812c0e91: mov rdi, r9
    rdi = v4699;

    // 0x1812c0ea9: mov rax, rdi
    rax = v4739;

    // 0x1812c0ec9: mov rsi, rbx
    rsi = v3757;

    // 0x1812c0ecc: xor rsi, rdx
    rsi = v4785;

    // 0x1812c0ed3: mov rcx, rsi
    rcx = v4796;

    // 0x1812c0eda: mov rax, rsi
    rax = v4796;

    // 0x1812c0eee: mov r15, rbx
    r15 = v3757;

    // 0x1812c0ef1: mov rdi, rbx
    rdi = v3757;

    // 0x1812c0ef4: xor r15, r11
    r15 = v4825;

    // 0x1812c0efb: mov rcx, r15
    rcx = v4838;

    // 0x1812c0f02: mov rbx, r15
    rbx = v4838;

    // 0x1812c0f34: mov r15, rdi
    r15 = v4829;

    // 0x1812c0f37: mov rsi, rdi
    rsi = v4829;

    // 0x1812c0f3a: xor rsi, rdx
    rsi = v4905;

    // 0x1812c0f41: mov rcx, rsi
    rcx = v4918;

    // 0x1812c0f48: mov rbx, rsi
    rbx = v4918;

    // 0x1812c0f6d: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2818;

    // 0x1812c0f7a: lea rdx, [r8 + r13]
    rdx = v4546;

    // 0x1812c0fb1: mov r12, r15
    r12 = v4907;

    // 0x1812c0fb4: mov r9, r15
    r9 = v4907;

    // 0x1812c0fbb: xor r12, r11
    r12 = v5037;

    // 0x1812c0fc2: mov rcx, r12
    rcx = v5072;

    // 0x1812c0fc9: mov r15, r12
    r15 = v5072;

    // 0x1812c0ffd: mov r12, r9
    r12 = v5052;

    // 0x1812c1000: xor r12, r15
    r12 = v5145;

    // 0x1812c1007: mov rcx, r12
    rcx = v5156;

    // 0x1812c100e: mov r11, r12
    r11 = v5156;

    // 0x1812c1027: mov rax, r11
    rax = v5205;

    // 0x1812c1030: sub rax, r8
    rax = v5222;

    // 0x1812c1033: sub rax, rsi
    rax = v5230;

    // 0x1812c1047: add rdx, rsi
    rdx = v5256;

    // 0x1812c1062: add rax, rcx
    rax = v5274;

    // 0x1812c1065: mov rsi, rax
    rsi = v5297;

    // 0x1812c1075: or rcx, qword ptr [rbp - 0x28]
    rcx = v2908;

    // 0x1812c1079: mov r8, qword ptr [rbp - 0x88]
    r8 = v4110;

    // 0x1812c1080: mov r9, qword ptr [rbp - 0x80]
    r9 = v4175;

    // 0x1812c1084: sub r8, r9
    r8 = t5;

    // 0x1812c1087: mov rax, rdi
    rax = v5187;

    // 0x1812c108a: or rax, r14
    rax = v5011;

    // 0x1812c108d: or rcx, rax
    rcx = v5350;

    // 0x1812c1090: mov r12, rax
    r12 = v5350;

    // 0x1812c1093: mov r14, qword ptr [rbp - 0x10]
    r14 = v4670;

    // 0x1812c1097: or rcx, r14
    rcx = v5366;

    // 0x1812c109a: mov rax, r8
    rax = v5340;

    // 0x1812c10a1: add rax, r9
    rax = v5338;

    // 0x1812c10a4: mov r10, qword ptr [rbp - 0x60]
    r10 = v2673;

    // 0x1812c10af: mov rsi, qword ptr [rbp - 0x98]
    rsi = v4136;

    // 0x1812c10b6: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4369;

    // 0x1812c10ba: sub rsi, rdi
    rsi = v5413;

    // 0x1812c10c1: add rsi, rdi
    rsi = v5415;

    // 0x1812c10d9: mov r13, qword ptr [rbp - 0x78]
    r13 = v4149;

    // 0x1812c10dd: imul rbx, r13
    rbx = t6;

    // 0x1812c10e7: mov r15, qword ptr [rbp - 0x38]
    r15 = v4211;

    // 0x1812c10eb: mov rdi, r15
    rdi = v5474;

    // 0x1812c10ee: or rdi, rdx
    rdi = v5467;

    // 0x1812c10ff: mov rsi, rdi
    rsi = v5485;

    // 0x1812c1106: add rsi, rbx
    rsi = v5461;

    // 0x1812c111f: imul r9, r13
    r9 = t7;

    // 0x1812c1127: add rbx, r9
    rbx = t8;

    // 0x1812c1134: add r9, rbx
    r9 = t9;

    // 0x1812c1137: add r9, rdi
    r9 = v5542;

    // 0x1812c113a: mov rax, qword ptr [rbp - 0x30]
    rax = v4533;

    // 0x1812c113e: imul r9, rax
    r9 = v5550;

    // 0x1812c1142: add rsi, r9
    rsi = t10;

    // 0x1812c1145: sub rdi, r9
    rdi = t11;

    // 0x1812c1152: mov rbx, r13
    rbx = v5459;

    // 0x1812c1155: imul r9, r13
    r9 = t12;

    // 0x1812c1159: imul rbx, r8
    rbx = t13;

    // 0x1812c115d: add r9, rdi
    r9 = t14;

    // 0x1812c1160: add rbx, rdi
    rbx = t15;

    // 0x1812c1163: mov rdi, r14
    rdi = v5366;

    // 0x1812c116a: add rsi, r9
    rsi = v5564;

    // 0x1812c116d: sub rbx, r9
    rbx = v5600;

    // 0x1812c1178: add rbx, rsi
    rbx = v5614;

    // 0x1812c117b: mov r14, r10
    r14 = v5389;

    // 0x1812c1185: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v4097;

    // 0x1812c118c: mov r8, qword ptr [rbp - 0xa8]
    r8 = v4162;

    // 0x1812c1193: sub r8, rsi
    r8 = t16;

    // 0x1812c119a: add r8, rsi
    r8 = v5666;

    // 0x1812c11a4: or rdx, rax
    rdx = v5558;

    // 0x1812c11a7: or rdx, r15
    rdx = v5701;

    // 0x1812c11aa: or rdx, r12
    rdx = v5708;

    // 0x1812c11ad: or rdx, rdi
    rdx = v5715;

    // 0x1812c11ba: imul rcx, rdx
    rcx = v5729;

    // 0x1812c11cb: imul rdx, qword ptr [rbp - 0xb8]
    rdx = v4188;

    // 0x1812c11d3: mov rax, qword ptr [rbp - 0x68]
    rax = v4907;

    // 0x1812c11d9: mov r13, qword ptr [rbp - 0xc8]
    r13 = v3116;

    // 0x1812c11f4: mov r8, rax
    r8 = v5749;

    // 0x1812c11fb: mov rdi, r13
    rdi = v5753;

    // 0x1812c1231: mov rbx, rax
    rbx = v5749;

    // 0x1812c129c: mov r10, qword ptr [rbp - 0xd0]
    r10 = v2837;

    // 0x1812c12a3: mov r8, r10
    r8 = v6074;

    // 0x1812c12ad: mov rcx, r8
    rcx = v6085;

    // 0x1812c12b4: mov rdi, r8
    rdi = v6085;

    // 0x1812c12d2: mov rcx, r10
    rcx = v6130;

    // 0x1812c12d9: mov r9, r10
    r9 = v6130;

    // 0x1812c131c: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v3702;

    // 0x1812c1327: add rcx, rdx
    rcx = v6065;

    // 0x1812c133b: mov r9, qword ptr [rbp - 0xc0]
    r9 = v3968;

    // 0x1812c1342: imul rdx, r9
    rdx = v6234;

    // 0x1812c1354: mov r15, rax
    r15 = v5749;

    // 0x1812c135a: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3013;

    // 0x1812c1370: mov rdx, r15
    rdx = v6290;

    // 0x1812c1378: sub rdi, rdx
    rdi = v6298;

    // 0x1812c137b: imul rdi, qword ptr [rbp - 0x30]
    rdi = v6320;

    // 0x1812c1380: sub rsi, rdx
    rsi = v6306;

    // 0x1812c1383: add rdx, rdi
    rdx = v6328;

    // 0x1812c1389: add rcx, rdx
    rcx = v6340;

    // 0x1812c138f: mov rax, qword ptr [rbp - 0x10]
    rax = v4670;

    // 0x1812c1397: add rcx, rsi
    rcx = v6356;

    // 0x1812c139a: sub r15, rsi
    r15 = v6364;

    // 0x1812c139d: mov r13, qword ptr [rbp - 0x28]
    r13 = v5364;

    // 0x1812c13a5: add r15, rcx
    r15 = v6378;

    // 0x1812c13af: mov r12, qword ptr [rbp - 0x48]
    r12 = v4123;

    // 0x1812c13b3: mov r8, r12
    r8 = v6419;

    // 0x1812c13b9: mov rdi, r8
    rdi = v6423;

    // 0x1812c13bc: mov r10, qword ptr [rbp - 0x50]
    r10 = v4084;

    // 0x1812c13d4: sub rdi, rcx
    rdi = v6435;

    // 0x1812c13e4: imul rdx, r9
    rdx = v6467;

    // 0x1812c13e8: mov r15, r9
    r15 = v6242;

    // 0x1812c13ff: sub r8, rcx
    r8 = v6423;

    // 0x1812c1405: mov r9, r8
    r9 = v6511;

    // 0x1812c1408: sub r9, rsi
    r9 = v6519;

    // 0x1812c1423: sub r8, rsi
    r8 = v6543;

    // 0x1812c1426: sub r8, rdi
    r8 = v6551;

    // 0x1812c144c: add r8, r12
    r8 = v6419;

    // 0x1812c144f: mov r11, r10
    r11 = v6433;

    // 0x1812c1455: add rcx, r10
    rcx = v6597;

    // 0x1812c145b: add rcx, rsi
    rcx = v6613;

    // 0x1812c145e: add rcx, rdi
    rcx = v6621;

    // 0x1812c146e: add rdx, r9
    rdx = v6639;

    // 0x1812c1485: imul rcx, r15
    rcx = v6668;

    // 0x1812c14a7: add rsi, rdx
    rsi = v6692;

    // 0x1812c14c9: add rdx, rcx
    rdx = v6729;

    // 0x1812c14d3: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3336;

    // 0x1812c14da: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4739;

    // 0x1812c14f1: mov rsi, rdx
    rsi = v6772;

    // 0x1812c1505: add rdx, rcx
    rdx = v6784;

    // 0x1812c1527: add rdx, rcx
    rdx = v6821;

    // 0x1812c152a: imul rdx, r15
    rdx = v6823;

    // 0x1812c1543: sub rcx, rsi
    rcx = v6835;

    // 0x1812c1553: imul rdi, qword ptr [rbp - 0x30]
    rdi = v6867;

    // 0x1812c156c: sub rcx, r9
    rcx = v6879;

    // 0x1812c1583: add r8, rsi
    r8 = v6923;

    // 0x1812c1589: add r8, r9
    r8 = v6939;

    // 0x1812c158c: add r8, r10
    r8 = v6947;

    // 0x1812c15a0: mov r12, r14
    r12 = v5653;

    // 0x1812c15aa: pop rbp
    rbp = v2057;

    // 0x180404c41: mov rsp, r12
    rsp = v6981;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5381;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5429;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5645;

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
    r9 = v5682;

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
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v5745;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v6400;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180019c50: mov r15, r8
    r15 = v7015;

    // 0x180019c53: mov rbp, rdx
    rbp = v7025;

    // 0x180019c56: mov rsi, rcx
    rsi = v7023;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v4614;

    // 0x180019c6b: mov rdi, r9
    rdi = v7037;

    // 0x180019c6e: imul rdi, rdx
    rdi = t17;

    // 0x180019c72: mov r8, rdi
    r8 = v7203;

    // 0x180019c75: shr r8, 0x20
    r8 = t18;

    // 0x180019c79: mov rcx, rdi
    rcx = v7203;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t19;

    // 0x180019c80: shr r8, cl
    r8 = t20;

    // 0x180019c8c: mov r12, qword ptr [r15 + 8]
    r12 = 0x0;

    // 0x180019c94: mov rcx, rax
    rcx = v7242;

    // 0x180019c97: sub rcx, r12
    rcx = v7244;

    // 0x180019ca3: xor rdi, r8
    rdi = t21;

    // 0x180019ca6: imul rdi, rdx
    rdi = t22;

    // 0x180019caa: xor rdi, r9
    rdi = t23;

    // 0x180019cb2: mov r13, qword ptr [r15]
    r13 = 0x0;

    // 0x180019cb5: mov rcx, r12
    rcx = v7240;

    // 0x180019cb8: sub rcx, r13
    rcx = v7294;

    // 0x180019cc0: lea r8, [rcx + r14]
    r8 = v7197;

    // 0x180019cc4: sub rax, r13
    rax = v7242;

    // 0x180019cd1: imul rcx, rdi
    rcx = t24;

    // 0x180019cdf: xor r15, rcx
    r15 = t25;

    // 0x180019ce7: mov rbp, rax
    rbp = v7317;

    // 0x180019cea: mov ecx, r15d
    rcx = t26;

    // 0x180019cfa: imul rcx, rdi
    rcx = t27;

    // 0x180019d08: xor rdx, rcx
    rdx = t28;

    // 0x180019d0b: mov rcx, rdx
    rcx = v7371;

    // 0x180019d0e: xor rcx, rbp
    rcx = v7378;

    // 0x180019d11: add rbp, rax
    rbp = v7317;

    // 0x180019d1c: cmovbe rbp, r8
    rbp = v7315;

    // 0x180019d23: cmova rbp, rdx
    rbp = t29;

    // 0x180019d31: imul rax, rdi
    rax = t30;

    // 0x180019d44: xor rcx, r9
    rcx = t31;

    // 0x180019d47: xor rcx, rax
    rcx = t32;

    // 0x180019d54: imul rax, rdi
    rax = t33;

    // 0x180019d5f: sub r8, rax
    r8 = t34;

    // 0x180019d62: mov rdx, rbp
    rdx = v7424;

    // 0x180019d65: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t35;
    *(uint8_t*)0x7fff001fee4e = t36;
    *(uint8_t*)0x7fff001fee4d = t37;
    *(uint8_t*)0x7fff001fee4c = t38;
    *(uint8_t*)0x7fff001fee4b = t39;
    *(uint8_t*)0x7fff001fee4a = t40;
    *(uint8_t*)0x7fff001fee49 = t41;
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
    *(uint8_t*)0x7fff001fee7f = t42;
    *(uint8_t*)0x7fff001fee7e = t43;
    *(uint8_t*)0x7fff001fee7d = t44;
    *(uint8_t*)0x7fff001fee7c = t45;
    *(uint8_t*)0x7fff001fee7b = t46;
    *(uint8_t*)0x7fff001fee7a = t47;
    *(uint8_t*)0x7fff001fee79 = t48;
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
    *(uint8_t*)0x7fff001fee27 = t49;
    *(uint8_t*)0x7fff001fee26 = t50;
    *(uint8_t*)0x7fff001fee25 = t51;
    *(uint8_t*)0x7fff001fee24 = t52;
    *(uint8_t*)0x7fff001fee23 = t53;
    *(uint8_t*)0x7fff001fee22 = t54;
    *(uint8_t*)0x7fff001fee21 = t55;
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
    *(uint8_t*)0x7fff001feebf = t56;
    *(uint8_t*)0x7fff001feebe = t57;
    *(uint8_t*)0x7fff001feebd = t58;
    *(uint8_t*)0x7fff001feebc = t59;
    *(uint8_t*)0x7fff001feebb = t60;
    *(uint8_t*)0x7fff001feeba = t61;
    *(uint8_t*)0x7fff001feeb9 = t62;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t63;
    *(uint8_t*)0x7fff001feec6 = t64;
    *(uint8_t*)0x7fff001feec5 = t65;
    *(uint8_t*)0x7fff001feec4 = t66;
    *(uint8_t*)0x7fff001feec3 = t67;
    *(uint8_t*)0x7fff001feec2 = t68;
    *(uint8_t*)0x7fff001feec1 = t69;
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
    *(uint8_t*)0x7fff001feee7 = t70;
    *(uint8_t*)0x7fff001feee6 = t71;
    *(uint8_t*)0x7fff001feee5 = t72;
    *(uint8_t*)0x7fff001feee4 = t73;
    *(uint8_t*)0x7fff001feee3 = t74;
    *(uint8_t*)0x7fff001feee2 = t75;
    *(uint8_t*)0x7fff001feee1 = t76;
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
    *(uint8_t*)0x7fff001feeff = t77;
    *(uint8_t*)0x7fff001feefe = t78;
    *(uint8_t*)0x7fff001feefd = t79;
    *(uint8_t*)0x7fff001feefc = t80;
    *(uint8_t*)0x7fff001feefb = t81;
    *(uint8_t*)0x7fff001feefa = t82;
    *(uint8_t*)0x7fff001feef9 = t83;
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
    *(uint8_t*)0x7fff001fef0f = t84;
    *(uint8_t*)0x7fff001fef0e = t85;
    *(uint8_t*)0x7fff001fef0d = t86;
    *(uint8_t*)0x7fff001fef0c = t87;
    *(uint8_t*)0x7fff001fef0b = t88;
    *(uint8_t*)0x7fff001fef0a = t89;
    *(uint8_t*)0x7fff001fef09 = t90;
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
    *(uint8_t*)0x7fff001fef37 = t91;
    *(uint8_t*)0x7fff001fef36 = t92;
    *(uint8_t*)0x7fff001fef35 = t93;
    *(uint8_t*)0x7fff001fef34 = t94;
    *(uint8_t*)0x7fff001fef33 = t95;
    *(uint8_t*)0x7fff001fef32 = t96;
    *(uint8_t*)0x7fff001fef31 = t97;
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
    *(uint8_t*)0x7fff001fef67 = t98;
    *(uint8_t*)0x7fff001fef66 = t99;
    *(uint8_t*)0x7fff001fef65 = t100;
    *(uint8_t*)0x7fff001fef64 = t101;
    *(uint8_t*)0x7fff001fef63 = t102;
    *(uint8_t*)0x7fff001fef62 = t103;
    *(uint8_t*)0x7fff001fef61 = t104;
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
    *(uint8_t*)0x7fff001fef7f = t105;
    *(uint8_t*)0x7fff001fef7e = t106;
    *(uint8_t*)0x7fff001fef7d = t107;
    *(uint8_t*)0x7fff001fef7c = t108;
    *(uint8_t*)0x7fff001fef7b = t109;
    *(uint8_t*)0x7fff001fef7a = t110;
    *(uint8_t*)0x7fff001fef79 = t111;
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
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t112;
    *(uint8_t*)0x7fff001fefbe = t113;
    *(uint8_t*)0x7fff001fefbd = t114;
    *(uint8_t*)0x7fff001fefbc = t115;
    *(uint8_t*)0x7fff001fefbb = t116;
    *(uint8_t*)0x7fff001fefba = t117;
    *(uint8_t*)0x7fff001fefb9 = t118;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803dba6f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180b5ad30: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180b5ad3e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x180b5ad50: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x180b5ad65: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2757;

    // 0x1812c07f6: push rbp
    *(uint8_t*)0x7fff001fee37 = t112;
    *(uint8_t*)0x7fff001fee36 = t113;
    *(uint8_t*)0x7fff001fee35 = t114;
    *(uint8_t*)0x7fff001fee34 = t115;
    *(uint8_t*)0x7fff001fee33 = t116;
    *(uint8_t*)0x7fff001fee32 = t117;
    *(uint8_t*)0x7fff001fee31 = t118;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1812c084a: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0xdf3da80f6ecc912e;

    // 0x1812c085f: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x6241ffbd138d9a8;

    // 0x1812c0872: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x6241ffbd138d9a7;

    // 0x1812c0879: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v2908;

    // 0x1812c08b8: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2983;

    // 0x1812c08d6: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3013;

    // 0x1812c09b5: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0xcb;
    *(uint8_t*)0x7fff001fed6e = 0xeb;
    *(uint8_t*)0x7fff001fed6d = 0x8e;
    *(uint8_t*)0x7fff001fed6c = 0xf3;
    *(uint8_t*)0x7fff001fed6b = 0x14;
    *(uint8_t*)0x7fff001fed6a = 0xc;
    *(uint8_t*)0x7fff001fed69 = 0xcb;
    *(uint64_t*)0x7fff001fed68 = v3116;

    // 0x1812c09ee: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = 0xb3;
    *(uint8_t*)0x7fff001fed56 = 0x34;
    *(uint8_t*)0x7fff001fed55 = 0x1d;
    *(uint8_t*)0x7fff001fed54 = 0x82;
    *(uint8_t*)0x7fff001fed53 = 0xa9;
    *(uint8_t*)0x7fff001fed52 = 0x5c;
    *(uint8_t*)0x7fff001fed51 = 0x38;
    *(uint64_t*)0x7fff001fed50 = v3336;

    // 0x1812c0a44: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x5ec83cf446f0d0c;

    // 0x1812c0a97: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = 0x11;
    *(uint8_t*)0x7fff001fed66 = 0x44;
    *(uint8_t*)0x7fff001fed65 = 0x7b;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x21;
    *(uint8_t*)0x7fff001fed62 = 0x67;
    *(uint8_t*)0x7fff001fed61 = 0xc2;
    *(uint64_t*)0x7fff001fed60 = v2837;

    // 0x1812c0b10: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x53469a79d6335f8d;

    // 0x1812c0b20: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3702;

    // 0x1812c0b35: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xd9da7640b42b7cf;

    // 0x1812c0b38: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1812c0b48: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xd9da7640b42b7d0;

    // 0x1812c0bfa: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0xa7;
    *(uint8_t*)0x7fff001fedf6 = 0xf0;
    *(uint8_t*)0x7fff001fedf5 = 0x9;
    *(uint8_t*)0x7fff001fedf4 = 0xe7;
    *(uint8_t*)0x7fff001fedf3 = 0x3f;
    *(uint8_t*)0x7fff001fedf2 = 0x4e;
    *(uint8_t*)0x7fff001fedf1 = 0x1a;
    *(uint64_t*)0x7fff001fedf0 = v2818;

    // 0x1812c0c02: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0xf8;

    // 0x1812c0c07: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3968;

    // 0x1812c0c62: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x546e2b56e113a3e;

    // 0x1812c0c69: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x7f;
    *(uint8_t*)0x7fff001fede6 = 0x97;
    *(uint8_t*)0x7fff001fede5 = 0x6a;
    *(uint8_t*)0x7fff001fede4 = 0x71;
    *(uint8_t*)0x7fff001fede3 = 0x2e;
    *(uint8_t*)0x7fff001fede2 = 0x26;
    *(uint8_t*)0x7fff001fede1 = 0xe6;
    *(uint64_t*)0x7fff001fede0 = v4084;

    // 0x1812c0c72: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t119;
    *(uint8_t*)0x7fff001fed86 = t120;
    *(uint8_t*)0x7fff001fed85 = t121;
    *(uint8_t*)0x7fff001fed84 = t122;
    *(uint8_t*)0x7fff001fed83 = t123;
    *(uint8_t*)0x7fff001fed82 = t124;
    *(uint8_t*)0x7fff001fed81 = t125;
    *(uint64_t*)0x7fff001fed80 = v4097;

    // 0x1812c0c7e: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t126;
    *(uint8_t*)0x7fff001fedae = t127;
    *(uint8_t*)0x7fff001fedad = t128;
    *(uint8_t*)0x7fff001fedac = t129;
    *(uint8_t*)0x7fff001fedab = t130;
    *(uint8_t*)0x7fff001fedaa = t131;
    *(uint8_t*)0x7fff001feda9 = t132;
    *(uint64_t*)0x7fff001feda8 = v4110;

    // 0x1812c0c8a: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint8_t*)0x7fff001fedeb = 0x7f;
    *(uint8_t*)0x7fff001fedea = 0xff;
    *(uint8_t*)0x7fff001fede9 = 0xb6;
    *(uint64_t*)0x7fff001fede8 = v4123;

    // 0x1812c0c93: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t133;
    *(uint8_t*)0x7fff001fed9e = t134;
    *(uint8_t*)0x7fff001fed9d = t135;
    *(uint8_t*)0x7fff001fed9c = t136;
    *(uint8_t*)0x7fff001fed9b = t137;
    *(uint8_t*)0x7fff001fed9a = t138;
    *(uint8_t*)0x7fff001fed99 = t139;
    *(uint64_t*)0x7fff001fed98 = v4136;

    // 0x1812c0ca2: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t140;
    *(uint8_t*)0x7fff001fedbe = t141;
    *(uint8_t*)0x7fff001fedbd = t142;
    *(uint8_t*)0x7fff001fedbc = t143;
    *(uint8_t*)0x7fff001fedbb = t144;
    *(uint8_t*)0x7fff001fedba = t145;
    *(uint8_t*)0x7fff001fedb9 = t146;
    *(uint64_t*)0x7fff001fedb8 = v4149;

    // 0x1812c0cae: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t147;
    *(uint8_t*)0x7fff001fed8e = t148;
    *(uint8_t*)0x7fff001fed8d = t149;
    *(uint8_t*)0x7fff001fed8c = t150;
    *(uint8_t*)0x7fff001fed8b = t151;
    *(uint8_t*)0x7fff001fed8a = t152;
    *(uint8_t*)0x7fff001fed89 = t153;
    *(uint64_t*)0x7fff001fed88 = v4162;

    // 0x1812c0cbd: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t154;
    *(uint8_t*)0x7fff001fedb6 = t155;
    *(uint8_t*)0x7fff001fedb5 = t156;
    *(uint8_t*)0x7fff001fedb4 = t157;
    *(uint8_t*)0x7fff001fedb3 = t158;
    *(uint8_t*)0x7fff001fedb2 = t159;
    *(uint8_t*)0x7fff001fedb1 = t160;
    *(uint64_t*)0x7fff001fedb0 = v4175;

    // 0x1812c0cc9: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t161;
    *(uint8_t*)0x7fff001fed7e = t162;
    *(uint8_t*)0x7fff001fed7d = t163;
    *(uint8_t*)0x7fff001fed7c = t164;
    *(uint8_t*)0x7fff001fed7b = t165;
    *(uint8_t*)0x7fff001fed7a = t166;
    *(uint8_t*)0x7fff001fed79 = t167;
    *(uint64_t*)0x7fff001fed78 = v4188;

    // 0x1812c0ceb: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4211;

    // 0x1812c0dfa: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4533;

    // 0x1812c0e18: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4369;

    // 0x1812c0e46: mov qword ptr [rcx + r15], r11
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v4614;

    // 0x1812c0e61: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x5347edce333809f9;

    // 0x1812c0e75: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4670;

    // 0x1812c0ea5: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0xa0;
    *(uint8_t*)0x7fff001fee1e = 0xce;
    *(uint8_t*)0x7fff001fee1d = 0x39;
    *(uint8_t*)0x7fff001fee1c = 0x1;
    *(uint8_t*)0x7fff001fee1b = 0xed;
    *(uint8_t*)0x7fff001fee1a = 0xb3;
    *(uint8_t*)0x7fff001fee19 = 0x52;
    *(uint64_t*)0x7fff001fee18 = v4739;

    // 0x1812c0f96: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5011;

    // 0x1812c0fad: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xee;
    *(uint64_t*)0x7fff001fedd0 = v2673;

    // 0x1812c0fb7: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4907;

    // 0x1812c0fec: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xd603325d049edde0;

    // 0x1812c1057: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5187;

    // 0x1812c1068: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x95;
    *(uint8_t*)0x7fff001fee16 = 0xd4;
    *(uint8_t*)0x7fff001fee15 = 0x18;
    *(uint8_t*)0x7fff001fee14 = 0x5b;
    *(uint8_t*)0x7fff001fee13 = 0xd7;
    *(uint8_t*)0x7fff001fee12 = 0x47;
    *(uint8_t*)0x7fff001fee11 = 0xac;
    *(uint64_t*)0x7fff001fee10 = v5297;

    // 0x1812c10a8: mov qword ptr [r10], rsi
    *(uint8_t*)0x7fff001fee47 = 0x95;
    *(uint8_t*)0x7fff001fee46 = 0xd4;
    *(uint8_t*)0x7fff001fee45 = 0x18;
    *(uint8_t*)0x7fff001fee44 = 0x5b;
    *(uint8_t*)0x7fff001fee43 = 0xd7;
    *(uint8_t*)0x7fff001fee42 = 0x47;
    *(uint8_t*)0x7fff001fee41 = 0xac;
    *(uint64_t*)0x7fff001fee40 = v5305;

    // 0x1812c10ab: mov qword ptr [r10 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t168;
    *(uint8_t*)0x7fff001fee7e = t169;
    *(uint8_t*)0x7fff001fee7d = t170;
    *(uint8_t*)0x7fff001fee7c = t171;
    *(uint8_t*)0x7fff001fee7b = t172;
    *(uint8_t*)0x7fff001fee7a = t173;
    *(uint8_t*)0x7fff001fee79 = t174;
    *(uint64_t*)0x7fff001fee78 = v5381;

    // 0x1812c10c4: mov qword ptr [r10 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v5429;

    // 0x1812c1170: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5364;

    // 0x1812c117e: mov qword ptr [r10 + 0x80], rbx
    *(uint8_t*)0x7fff001feec7 = t175;
    *(uint8_t*)0x7fff001feec6 = t176;
    *(uint8_t*)0x7fff001feec5 = t177;
    *(uint8_t*)0x7fff001feec4 = t178;
    *(uint8_t*)0x7fff001feec3 = t179;
    *(uint8_t*)0x7fff001feec2 = t180;
    *(uint8_t*)0x7fff001feec1 = t181;
    *(uint64_t*)0x7fff001feec0 = v5645;

    // 0x1812c119d: mov qword ptr [r10 + 0xc8], r8
    *(uint8_t*)0x7fff001fef0f = t182;
    *(uint8_t*)0x7fff001fef0e = t183;
    *(uint8_t*)0x7fff001fef0d = t184;
    *(uint8_t*)0x7fff001fef0c = t185;
    *(uint8_t*)0x7fff001fef0b = t186;
    *(uint8_t*)0x7fff001fef0a = t187;
    *(uint8_t*)0x7fff001fef09 = t188;
    *(uint64_t*)0x7fff001fef08 = v5682;

    // 0x1812c1204: test ebx, ebx
    *(bytes<0>*)<sym> = 0x7334b4;

    // 0x1812c120d: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812c123f: cmp edi, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812c1246: mov qword ptr [r14 + 0x138], rdx
    *(uint8_t*)0x7fff001fef7f = t189;
    *(uint8_t*)0x7fff001fef7e = t190;
    *(uint8_t*)0x7fff001fef7d = t191;
    *(uint8_t*)0x7fff001fef7c = t192;
    *(uint8_t*)0x7fff001fef7b = t193;
    *(uint8_t*)0x7fff001fef7a = t194;
    *(uint8_t*)0x7fff001fef79 = t195;
    *(uint64_t*)0x7fff001fef78 = v5745;

    // 0x1812c1250: test r8d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812c1266: test edi, edi
    *(bytes<0>*)<sym> = 0x6219d7;

    // 0x1812c13a8: mov qword ptr [r14 + 0x170], r15
    *(uint64_t*)0x7fff001fefb0 = v6400;

    // 0x1812c1471: mov qword ptr [r14 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v6647;

    // 0x1812c14aa: mov qword ptr [r14 + 0x1a0], rsi
    *(uint64_t*)0x7fff001fefe0 = v6704;

    // 0x1812c14cc: mov qword ptr [r14 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v6731;

    // 0x1812c1508: mov qword ptr [r14 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v6796;

    // 0x180404c44: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x4c;
    *(uint64_t*)0x7fff001fee38 = 0x180404c49;

    // 0x180404c51: call 0x180019c40
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x4c;
    *(uint64_t*)0x7fff001feff8 = 0x180404c56;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = t196;
    *(uint8_t*)0x7fff001feff6 = t197;
    *(uint8_t*)0x7fff001feff5 = t198;
    *(uint8_t*)0x7fff001feff4 = t199;
    *(uint8_t*)0x7fff001feff3 = t200;
    *(uint8_t*)0x7fff001feff2 = t201;
    *(uint8_t*)0x7fff001feff1 = t202;
    *(uint64_t*)0x7fff001feff0 = v7031;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t203;
    *(uint8_t*)0x7fff001fefee = t204;
    *(uint8_t*)0x7fff001fefed = t205;
    *(uint8_t*)0x7fff001fefec = t206;
    *(uint8_t*)0x7fff001fefeb = t207;
    *(uint8_t*)0x7fff001fefea = t208;
    *(uint8_t*)0x7fff001fefe9 = t209;
    *(uint64_t*)0x7fff001fefe8 = v7035;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t210;
    *(uint8_t*)0x7fff001fefe6 = t211;
    *(uint8_t*)0x7fff001fefe5 = t212;
    *(uint8_t*)0x7fff001fefe4 = t213;
    *(uint8_t*)0x7fff001fefe3 = t214;
    *(uint8_t*)0x7fff001fefe2 = t215;
    *(uint8_t*)0x7fff001fefe1 = t216;
    *(uint64_t*)0x7fff001fefe0 = v7055;

    // 0x180019c46: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7045;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = t217;
    *(uint8_t*)0x7fff001fefd6 = t218;
    *(uint8_t*)0x7fff001fefd5 = t219;
    *(uint8_t*)0x7fff001fefd4 = t220;
    *(uint8_t*)0x7fff001fefd3 = t221;
    *(uint8_t*)0x7fff001fefd2 = t222;
    *(uint8_t*)0x7fff001fefd1 = t223;
    *(uint64_t*)0x7fff001fefd0 = v7051;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t224;
    *(uint8_t*)0x7fff001fefce = t225;
    *(uint8_t*)0x7fff001fefcd = t226;
    *(uint8_t*)0x7fff001fefcc = t227;
    *(uint8_t*)0x7fff001fefcb = t228;
    *(uint8_t*)0x7fff001fefca = t229;
    *(uint8_t*)0x7fff001fefc9 = t230;
    *(uint64_t*)0x7fff001fefc8 = v7009;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t231;
    *(uint8_t*)0x7fff001fefc6 = t232;
    *(uint8_t*)0x7fff001fefc5 = t233;
    *(uint8_t*)0x7fff001fefc4 = t234;
    *(uint8_t*)0x7fff001fefc3 = t235;
    *(uint8_t*)0x7fff001fefc2 = t236;
    *(uint8_t*)0x7fff001fefc1 = t237;
    *(uint64_t*)0x7fff001fefc0 = v7065;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t238;
    *(uint8_t*)0x7fff001fefbe = t239;
    *(uint8_t*)0x7fff001fefbd = t240;
    *(uint8_t*)0x7fff001fefbc = t241;
    *(uint8_t*)0x7fff001fefbb = t242;
    *(uint8_t*)0x7fff001fefba = t243;
    *(uint8_t*)0x7fff001fefb9 = t244;
    *(uint64_t*)0x7fff001fefb8 = v7043;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = v7197;

    // 0x180019c9a: cmp r14, rcx
    *(bytes<0>*)<sym> = v7197;

    // 0x180019cad: mov qword ptr [rsp + 0x60], r15
    *(uint8_t*)0x7fff001fefb7 = t245;
    *(uint8_t*)0x7fff001fefb6 = t246;
    *(uint8_t*)0x7fff001fefb5 = t247;
    *(uint8_t*)0x7fff001fefb4 = t248;
    *(uint8_t*)0x7fff001fefb3 = t249;
    *(uint8_t*)0x7fff001fefb2 = t250;
    *(uint8_t*)0x7fff001fefb1 = t251;
    *(uint64_t*)0x7fff001fefb0 = v7191;

    // 0x180019cbb: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v7296;

    // 0x180019ce2: mov qword ptr [rsp + 0x30], rbp
    *(uint8_t*)0x7fff001fef87 = t252;
    *(uint8_t*)0x7fff001fef86 = t253;
    *(uint8_t*)0x7fff001fef85 = t254;
    *(uint8_t*)0x7fff001fef84 = t255;
    *(uint8_t*)0x7fff001fef83 = t256;
    *(uint8_t*)0x7fff001fef82 = t257;
    *(uint8_t*)0x7fff001fef81 = t258;
    *(uint64_t*)0x7fff001fef80 = v7193;

    // 0x180019cea: mov ecx, r15d
    *(bytes<0>*)<sym> = t259;

    // 0x180019d14: cmp rbp, r8
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x180019d17: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v7315;

    // 0x180019d20: cmp rax, rcx
    *(bytes<0>*)<sym> = t260;

    // 0x180019d3f: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = t261;
    *(uint8_t*)0x7fff001fefa6 = t262;
    *(uint8_t*)0x7fff001fefa5 = t263;
    *(uint8_t*)0x7fff001fefa4 = t264;
    *(uint8_t*)0x7fff001fefa3 = t265;
    *(uint8_t*)0x7fff001fefa2 = t266;
    *(uint8_t*)0x7fff001fefa1 = t267;
    *(uint64_t*)0x7fff001fefa0 = v7037;

    // 0x180019d65: call r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x80;
    *(uint8_t*)0x7fff001fef4a = 0x1;
    *(uint8_t*)0x7fff001fef49 = 0x9d;
    *(uint64_t*)0x7fff001fef48 = 0x180019d68;

    // 0xb0298e54db6806db: add byte ptr [rax], al
    *(uint8_t*)0x0 = t268;
    *(uint8_t*)0x0 = t268;

    // 0xb0298e54db6806dd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t269;
    *(uint8_t*)0x0 = t269;

    // 0xb0298e54db6806df: add byte ptr [rax], al
    *(uint8_t*)0x0 = t270;
    *(uint8_t*)0x0 = t270;

    // 0xb0298e54db6806e1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t271;
    *(uint8_t*)0x0 = t271;

    // 0xb0298e54db6806e3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t272;
    *(uint8_t*)0x0 = t272;

    // 0xb0298e54db6806e5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t273;
    *(uint8_t*)0x0 = t273;

    // 0xb0298e54db6806e7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t274;
    *(uint8_t*)0x0 = t274;

    // 0xb0298e54db6806e9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t275;
    *(uint8_t*)0x0 = t275;

    // 0xb0298e54db6806eb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t276;
    *(uint8_t*)0x0 = t276;

    // 0xb0298e54db6806ed: add byte ptr [rax], al
    *(uint8_t*)0x0 = t277;
    *(uint8_t*)0x0 = t277;

    // 0xb0298e54db6806ef: add byte ptr [rax], al
    *(uint8_t*)0x0 = t278;
    *(uint8_t*)0x0 = t278;

    // 0xb0298e54db6806f1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t279;
    *(uint8_t*)0x0 = t279;

    // 0xb0298e54db6806f3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t280;
    *(uint8_t*)0x0 = t280;

    // 0xb0298e54db6806f5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t281;
    *(uint8_t*)0x0 = t281;

    // 0xb0298e54db6806f7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t282;
    *(uint8_t*)0x0 = t282;

    // 0xb0298e54db6806f9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t283;
    *(uint8_t*)0x0 = t283;

    // 0xb0298e54db6806fb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t284;
    *(uint8_t*)0x0 = t284;

    // 0xb0298e54db6806fd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t285;
    *(uint8_t*)0x0 = t285;

    // 0xb0298e54db6806ff: add byte ptr [rax], al
    *(uint8_t*)0x0 = t286;
    *(uint8_t*)0x0 = t286;

    // 0xb0298e54db680701: add byte ptr [rax], al
    *(uint8_t*)0x0 = t287;
    *(uint8_t*)0x0 = t287;

    // 0xb0298e54db680703: add byte ptr [rax], al
    *(uint8_t*)0x0 = t288;
    *(uint8_t*)0x0 = t288;

    // 0xb0298e54db680705: add byte ptr [rax], al
    *(uint8_t*)0x0 = t289;
    *(uint8_t*)0x0 = t289;

    // 0xb0298e54db680707: add byte ptr [rax], al
    *(uint8_t*)0x0 = t290;
    *(uint8_t*)0x0 = t290;

    // 0xb0298e54db680709: add byte ptr [rax], al
    *(uint8_t*)0x0 = t291;
    *(uint8_t*)0x0 = t291;

    // 0xb0298e54db68070b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t292;
    *(uint8_t*)0x0 = t292;

    // 0xb0298e54db68070d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t293;
    *(uint8_t*)0x0 = t293;

    // 0xb0298e54db68070f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t294;
    *(uint8_t*)0x0 = t294;

    // 0xb0298e54db680711: add byte ptr [rax], al
    *(uint8_t*)0x0 = t295;
    *(uint8_t*)0x0 = t295;

    // 0xb0298e54db680713: add byte ptr [rax], al
    *(uint8_t*)0x0 = t296;
    *(uint8_t*)0x0 = t296;

    // 0xb0298e54db680715: add byte ptr [rax], al
    *(uint8_t*)0x0 = t297;
    *(uint8_t*)0x0 = t297;

    // 0xb0298e54db680717: add byte ptr [rax], al
    *(uint8_t*)0x0 = t298;
    *(uint8_t*)0x0 = t298;

    // 0xb0298e54db680719: add byte ptr [rax], al
    *(uint8_t*)0x0 = t299;
    *(uint8_t*)0x0 = t299;

    // 0xb0298e54db68071b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t300;
    *(uint8_t*)0x0 = t300;

    // 0xb0298e54db68071d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t301;
    *(uint8_t*)0x0 = t301;

    // 0xb0298e54db68071f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t302;
    *(uint8_t*)0x0 = t302;

    // 0xb0298e54db680721: add byte ptr [rax], al
    *(uint8_t*)0x0 = t303;
    *(uint8_t*)0x0 = t303;

    // 0xb0298e54db680723: add byte ptr [rax], al
    *(uint8_t*)0x0 = t304;
    *(uint8_t*)0x0 = t304;

    // 0xb0298e54db680725: add byte ptr [rax], al
    *(uint8_t*)0x0 = t305;
    *(uint8_t*)0x0 = t305;

    // 0xb0298e54db680727: add byte ptr [rax], al
    *(uint8_t*)0x0 = t306;
    *(uint8_t*)0x0 = t306;

    // 0xb0298e54db680729: add byte ptr [rax], al
    *(uint8_t*)0x0 = t307;
    *(uint8_t*)0x0 = t307;

    // 0xb0298e54db68072b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t308;
    *(uint8_t*)0x0 = t308;

    // 0xb0298e54db68072d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t309;
    *(uint8_t*)0x0 = t309;

    // 0xb0298e54db68072f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t310;
    *(uint8_t*)0x0 = t310;
```
