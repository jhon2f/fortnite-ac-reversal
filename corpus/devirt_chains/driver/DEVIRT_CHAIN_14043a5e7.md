# Devirtualized pseudocode — chain driver_14043a5e7

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14043a5e7` |
| seed | `0x7b0251994b75394a` |
| insns_emulated | `4000` |
| expected_insns | `1203` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x923ace792ecdcd55` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1138 |
| raw mem_writes | 6696 |
| stmts after lifting | 7834 |
| constant-only writes before fold | 7045 |
| constant-only writes after fold  | 7045 |
| byte-stores coalesced | 119 |
| stmts killed by DCE | 6358 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0x923ace792ecdb7f7
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x923ace792ecdcd57
```

## CSE common sub-expressions

```
    t1 = (v6012 ^ v6008)
    t2 = (v6014 * v6008)
    t3 = (v6025 >> 0x3c)
    t4 = (v6053 >> 0x16)
    t5 = zext<?>(v6064)
    t6 = (v6057 >> (zext<64>(extract<7:0>(v6027)) & 0x3f))
    t7 = (v6067 ^ v6021)
    t8 = (v6074 * v6008)
    t9 = (v6087 ^ v6085)
   t10 = (v6089 * v6085)
   t11 = (v6100 >> 0x3c)
   t12 = (v6109 >> 0x16)
   t13 = zext<?>(v6120)
   t14 = (v6113 >> (zext<64>(extract<7:0>(v6102)) & 0x3f))
   t15 = (v6123 ^ v6096)
   t16 = (v6130 * v6085)
   t17 = (v6081 ^ v6137)
   t18 = (v6148 ^ v6141)
   t19 = (v6159 ^ v6157)
   t20 = (v6161 * v6157)
   t21 = (v6172 >> 0x3c)
   t22 = (v6181 >> 0x16)
   t23 = zext<?>(v6192)
   t24 = (v6185 >> (zext<64>(extract<7:0>(v6174)) & 0x3f))
   t25 = (v6195 ^ v6168)
   t26 = (v6202 * v6157)
   t27 = (v6209 ^ v6137)
   t28 = (v6220 ^ v6213)
   t29 = (v6222 | v6150)
   t30 = concat(extract<63:8>(v6150), ((v6286 == 1) ? 0x1 : 0x0))
   t31 = concat(extract<63:8>(v6150), 0x0)
   t32 = (v6299 ^ v6297)
   t33 = (v6301 * v6297)
   t34 = (v6312 >> 0x3c)
   t35 = (v6321 >> 0x16)
   t36 = zext<?>(v6332)
   t37 = (v6325 >> (zext<64>(extract<7:0>(v6314)) & 0x3f))
   t38 = (v6335 ^ v6308)
   t39 = (v6342 * v6297)
   t40 = (v6349 ^ v6137)
   t41 = concat(0x0, ((v6368 == 1) ? 0x1 : 0x0))
   t42 = (v6421 ^ v6419)
   t43 = (v6423 * v6419)
   t44 = (v6434 >> 0x3c)
   t45 = (v6443 >> 0x16)
   t46 = zext<?>(v6454)
   t47 = (v6447 >> (zext<64>(extract<7:0>(v6436)) & 0x3f))
   t48 = (v6457 ^ v6430)
   t49 = (v6464 * v6419)
   t50 = (v6471 ^ v6137)
   t51 = (v6527 + v6519)
   t52 = (v6010 - v6599)
   t53 = -(v6645)
   t54 = (v6686 - v6645)
   t55 = (v6688 + v6679)
   t56 = (v6728 + v6720)
   t57 = (v7577 & 0xffffffffffffff00)
   t58 = (v7586 | v7579)
   t59 = -(v7595)
   t60 = (v7829 - v7831)
   t61 = (v7831 - v7864)
   t62 = (v7897 - v7899)
   t63 = (v8603 + v6475)
   t64 = extract<63:56>(v2048)
   t65 = extract<55:48>(v2048)
   t66 = extract<47:40>(v2048)
   t67 = extract<39:32>(v2048)
   t68 = extract<31:24>(v2048)
   t69 = extract<23:16>(v2048)
   t70 = extract<15:8>(v2048)
   t71 = extract<63:56>(v2050)
   t72 = extract<55:48>(v2050)
   t73 = extract<47:40>(v2050)
   t74 = extract<39:32>(v2050)
   t75 = extract<31:24>(v2050)
   t76 = extract<23:16>(v2050)
   t77 = extract<15:8>(v2050)
   t78 = extract<63:56>(v2054)
   t79 = extract<55:48>(v2054)
   t80 = extract<47:40>(v2054)
   t81 = extract<39:32>(v2054)
   t82 = extract<31:24>(v2054)
   t83 = extract<23:16>(v2054)
   t84 = extract<15:8>(v2054)
   t85 = extract<63:56>(v2058)
   t86 = extract<55:48>(v2058)
   t87 = extract<47:40>(v2058)
   t88 = extract<39:32>(v2058)
   t89 = extract<31:24>(v2058)
   t90 = extract<23:16>(v2058)
   t91 = extract<15:8>(v2058)
   t92 = extract<63:56>(v2056)
   t93 = extract<55:48>(v2056)
   t94 = extract<47:40>(v2056)
   t95 = extract<39:32>(v2056)
   t96 = extract<31:24>(v2056)
   t97 = extract<23:16>(v2056)
   t98 = extract<15:8>(v2056)
   t99 = extract<63:56>(v2051)
  t100 = extract<55:48>(v2051)
  t101 = extract<47:40>(v2051)
  t102 = extract<39:32>(v2051)
  t103 = extract<31:24>(v2051)
  t104 = extract<23:16>(v2051)
  t105 = extract<15:8>(v2051)
  t106 = extract<63:56>(v2053)
  t107 = extract<55:48>(v2053)
  t108 = extract<47:40>(v2053)
  t109 = extract<39:32>(v2053)
  t110 = extract<31:24>(v2053)
  t111 = extract<23:16>(v2053)
  t112 = extract<15:8>(v2053)
  t113 = extract<63:56>(v2055)
  t114 = extract<55:48>(v2055)
  t115 = extract<47:40>(v2055)
  t116 = extract<39:32>(v2055)
  t117 = extract<31:24>(v2055)
  t118 = extract<23:16>(v2055)
  t119 = extract<15:8>(v2055)
  t120 = extract<63:56>(v2057)
  t121 = extract<55:48>(v2057)
  t122 = extract<47:40>(v2057)
  t123 = extract<39:32>(v2057)
  t124 = extract<31:24>(v2057)
  t125 = extract<23:16>(v2057)
  t126 = extract<15:8>(v2057)
  t127 = extract<63:56>(v2403)
  t128 = extract<55:48>(v2403)
  t129 = extract<47:40>(v2403)
  t130 = extract<39:32>(v2403)
  t131 = extract<31:24>(v2403)
  t132 = extract<23:16>(v2403)
  t133 = extract<15:8>(v2403)
  t134 = extract<63:56>(v2059)
  t135 = extract<55:48>(v2059)
  t136 = extract<47:40>(v2059)
  t137 = extract<39:32>(v2059)
  t138 = extract<31:24>(v2059)
  t139 = extract<23:16>(v2059)
  t140 = extract<15:8>(v2059)
  t141 = extract<63:56>(v2049)
  t142 = extract<55:48>(v2049)
  t143 = extract<47:40>(v2049)
  t144 = extract<39:32>(v2049)
  t145 = extract<31:24>(v2049)
  t146 = extract<23:16>(v2049)
  t147 = extract<15:8>(v2049)
  t148 = extract<63:56>(v3120)
  t149 = extract<55:48>(v3120)
  t150 = extract<47:40>(v3120)
  t151 = extract<39:32>(v3120)
  t152 = extract<31:24>(v3120)
  t153 = extract<23:16>(v3120)
  t154 = extract<15:8>(v3120)
  t155 = extract<63:56>(v3173)
  t156 = extract<55:48>(v3173)
  t157 = extract<47:40>(v3173)
  t158 = extract<39:32>(v3173)
  t159 = extract<31:24>(v3173)
  t160 = extract<23:16>(v3173)
  t161 = extract<15:8>(v3173)
  t162 = extract<63:56>(v3186)
  t163 = extract<55:48>(v3186)
  t164 = extract<47:40>(v3186)
  t165 = extract<39:32>(v3186)
  t166 = extract<31:24>(v3186)
  t167 = extract<23:16>(v3186)
  t168 = extract<15:8>(v3186)
  t169 = extract<63:56>(v3212)
  t170 = extract<55:48>(v3212)
  t171 = extract<47:40>(v3212)
  t172 = extract<39:32>(v3212)
  t173 = extract<31:24>(v3212)
  t174 = extract<23:16>(v3212)
  t175 = extract<15:8>(v3212)
  t176 = extract<63:56>(v3227)
  t177 = extract<55:48>(v3227)
  t178 = extract<47:40>(v3227)
  t179 = extract<39:32>(v3227)
  t180 = extract<31:24>(v3227)
  t181 = extract<23:16>(v3227)
  t182 = extract<15:8>(v3227)
  t183 = extract<63:56>(v3253)
  t184 = extract<55:48>(v3253)
  t185 = extract<47:40>(v3253)
  t186 = extract<39:32>(v3253)
  t187 = extract<31:24>(v3253)
  t188 = extract<23:16>(v3253)
  t189 = extract<15:8>(v3253)
  t190 = extract<63:56>(v3266)
  t191 = extract<55:48>(v3266)
  t192 = extract<47:40>(v3266)
  t193 = extract<39:32>(v3266)
  t194 = extract<31:24>(v3266)
  t195 = extract<23:16>(v3266)
  t196 = extract<15:8>(v3266)
  t197 = extract<63:56>(v3279)
  t198 = extract<55:48>(v3279)
  t199 = extract<47:40>(v3279)
  t200 = extract<39:32>(v3279)
  t201 = extract<31:24>(v3279)
  t202 = extract<23:16>(v3279)
  t203 = extract<15:8>(v3279)
  t204 = extract<31:0>(v6027)
  t205 = extract<31:0>(v6102)
  t206 = extract<31:0>(v6174)
  t207 = extract<31:0>(v6314)
  t208 = (v6353 - v6360)
  t209 = extract<31:0>(v6436)
  t210 = extract<63:56>(v6475)
  t211 = extract<55:48>(v6475)
  t212 = extract<47:40>(v6475)
  t213 = extract<39:32>(v6475)
  t214 = extract<31:24>(v6475)
  t215 = extract<23:16>(v6475)
  t216 = extract<15:8>(v6475)
  t217 = extract<63:56>(v6832)
  t218 = extract<55:48>(v6832)
  t219 = extract<47:40>(v6832)
  t220 = extract<39:32>(v6832)
  t221 = extract<31:24>(v6832)
  t222 = extract<23:16>(v6832)
  t223 = extract<15:8>(v6832)
  t224 = extract<63:56>(v7588)
  t225 = extract<55:48>(v7588)
  t226 = extract<47:40>(v7588)
  t227 = extract<39:32>(v7588)
  t228 = extract<31:24>(v7588)
  t229 = extract<23:16>(v7588)
  t230 = extract<15:8>(v7588)
  t231 = extract<63:56>(v7845)
  t232 = extract<55:48>(v7845)
  t233 = extract<47:40>(v7845)
  t234 = extract<39:32>(v7845)
  t235 = extract<31:24>(v7845)
  t236 = extract<23:16>(v7845)
  t237 = extract<15:8>(v7845)
  t238 = extract<63:56>(v7878)
  t239 = extract<55:48>(v7878)
  t240 = extract<47:40>(v7878)
  t241 = extract<39:32>(v7878)
  t242 = extract<31:24>(v7878)
  t243 = extract<23:16>(v7878)
  t244 = extract<15:8>(v7878)
  t245 = extract<63:56>(v7909)
  t246 = extract<55:48>(v7909)
  t247 = extract<47:40>(v7909)
  t248 = extract<39:32>(v7909)
  t249 = extract<31:24>(v7909)
  t250 = extract<23:16>(v7909)
  t251 = extract<15:8>(v7909)
  t252 = extract<63:56>(v8089)
  t253 = extract<55:48>(v8089)
  t254 = extract<47:40>(v8089)
  t255 = extract<39:32>(v8089)
  t256 = extract<31:24>(v8089)
  t257 = extract<23:16>(v8089)
  t258 = extract<15:8>(v8089)
  t259 = extract<63:56>(v8343)
  t260 = extract<55:48>(v8343)
  t261 = extract<47:40>(v8343)
  t262 = extract<39:32>(v8343)
  t263 = extract<31:24>(v8343)
  t264 = extract<23:16>(v8343)
  t265 = extract<15:8>(v8343)
  t266 = extract<63:56>(v8362)
  t267 = extract<55:48>(v8362)
  t268 = extract<47:40>(v8362)
  t269 = extract<39:32>(v8362)
  t270 = extract<31:24>(v8362)
  t271 = extract<23:16>(v8362)
  t272 = extract<15:8>(v8362)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141f4fa35: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141ba31ae: mov rbp, rsp
    rbp = v2783;

    // 0x141ba31b8: mov r11, qword ptr [r12 + 0x1a0]
    r11 = v2744;

    // 0x141ba31fa: mov r8, rdx
    r8 = v2863;

    // 0x141ba31fd: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x141ba320c: mov rcx, rdx
    rcx = v2869;

    // 0x141ba3212: mov rsi, rcx
    rsi = v2873;

    // 0x141ba3229: mov r13, r8
    r13 = v2865;

    // 0x141ba322f: add r9, rdi
    r9 = v2907;

    // 0x141ba325c: mov rdi, rcx
    rdi = v2873;

    // 0x141ba3276: add rax, r8
    rax = v2983;

    // 0x141ba32ab: mov r8, rcx
    r8 = v2873;

    // 0x141ba32e3: mov rbx, qword ptr [r12 + 0x170]
    rbx = v2049;

    // 0x141ba32eb: add rbx, r8
    rbx = v3118;

    // 0x141ba3307: mov r15, rbx
    r15 = v3156;

    // 0x141ba330a: mov r8, qword ptr [r12]
    r8 = v2710;

    // 0x141ba3315: mov r8, qword ptr [r12 + 8]
    r8 = v2048;

    // 0x141ba331e: mov r8, qword ptr [r12 + 0x30]
    r8 = v2050;

    // 0x141ba3330: mov r8, qword ptr [r12 + 0x50]
    r8 = v2054;

    // 0x141ba333c: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2390;

    // 0x141ba3344: mov r8, qword ptr [r12 + 0xe8]
    r8 = v2051;

    // 0x141ba3353: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x141ba335f: mov r8, qword ptr [r12 + 0xf8]
    r8 = v2053;

    // 0x141ba336e: mov r8, qword ptr [r12 + 0x120]
    r8 = v2057;

    // 0x141ba337d: mov r8, qword ptr [r12 + 0x150]
    r8 = v2403;

    // 0x141ba338c: mov r8, qword ptr [r12 + 0x198]
    r8 = v2729;

    // 0x141ba33a9: or r14, r15
    r14 = v2833;

    // 0x141ba33ac: imul rdi, r14
    rdi = v3069;

    // 0x141ba33e1: imul r8, r14
    r8 = v3394;

    // 0x141ba33f9: mov rsi, rbx
    rsi = v3225;

    // 0x141ba342a: mov rsi, rcx
    rsi = v2873;

    // 0x141ba3430: sub rsi, rdx
    rsi = v3496;

    // 0x141ba3443: add r8, rdx
    r8 = v3522;

    // 0x141ba344e: add r8, rdi
    r8 = v3530;

    // 0x141ba3487: add rdi, rdx
    rdi = v3574;

    // 0x141ba34c9: sub rcx, rsi
    rcx = v3692;

    // 0x141ba34dc: add rdi, rsi
    rdi = v3718;

    // 0x141ba34e3: add rdi, rdx
    rdi = v3726;

    // 0x141ba34f2: mov r11, qword ptr [rbp - 0x38]
    r11 = v3240;

    // 0x141ba34f6: mov rsi, r11
    rsi = v3759;

    // 0x141ba350a: mov rax, rdx
    rax = v3784;

    // 0x141ba3518: mov r15, r8
    r15 = v3797;

    // 0x141ba352a: add r15, rcx
    r15 = v3810;

    // 0x141ba352d: mov r10, r15
    r10 = v3825;

    // 0x141ba3530: add r15, rax
    r15 = v3790;

    // 0x141ba3579: mov r9, r15
    r9 = v3835;

    // 0x141ba35d0: mov rax, qword ptr [rbp - 0x38]
    rax = v3240;

    // 0x141ba35e9: mov rsi, rcx
    rsi = v3852;

    // 0x141ba3662: mov r14, qword ptr [rbp - 0x30]
    r14 = v2805;

    // 0x141ba369d: btr r9, 0x3f
    r9 = v4330;

    // 0x141ba36bf: mov rax, qword ptr [rbp - 0x98]
    rax = v3225;

    // 0x141ba36dd: mov r10, r14
    r10 = v4344;

    // 0x141ba36e3: mov r14, qword ptr [rbp - 0xb0]
    r14 = v2905;

    // 0x141ba36ee: sub rdx, rcx
    rdx = v4518;

    // 0x141ba3703: add rsi, r9
    rsi = v4452;

    // 0x141ba3706: add rsi, rcx
    rsi = v4554;

    // 0x141ba371a: mov r8, qword ptr [rbp - 0x38]
    r8 = v3240;

    // 0x141ba371e: mov rdi, r8
    rdi = v4583;

    // 0x141ba3721: xor rdi, rsi
    rdi = v4581;

    // 0x141ba3728: mov rdx, rdi
    rdx = v4594;

    // 0x141ba3732: mov r12, r10
    r12 = v4516;

    // 0x141ba3739: mov r15, rdi
    r15 = v4594;

    // 0x141ba3757: mov rdi, r8
    rdi = v4583;

    // 0x141ba375a: mov r11, r8
    r11 = v4583;

    // 0x141ba375d: xor rdi, rsi
    rdi = v4657;

    // 0x141ba3764: mov rdx, rdi
    rdx = v4670;

    // 0x141ba376b: mov r8, rdi
    r8 = v4670;

    // 0x141ba377b: mov r10, r8
    r10 = v4703;

    // 0x141ba3788: mov r9, r11
    r9 = v4661;

    // 0x141ba378b: xor r9, r8
    r9 = v4712;

    // 0x141ba3792: mov rdx, r9
    rdx = v4723;

    // 0x141ba3799: mov rdi, r9
    rdi = v4723;

    // 0x141ba37be: mov r8, r11
    r8 = v4661;

    // 0x141ba37c1: xor r8, rsi
    r8 = v4778;

    // 0x141ba37c8: mov rdx, r8
    rdx = v4789;

    // 0x141ba37cf: mov r9, r8
    r9 = v4789;

    // 0x141ba382a: mov r8, r11
    r8 = v4661;

    // 0x141ba382d: xor r8, rdi
    r8 = v4902;

    // 0x141ba3834: mov rdx, r8
    rdx = v4913;

    // 0x141ba383b: mov r9, r8
    r9 = v4913;

    // 0x141ba3852: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2991;

    // 0x141ba3856: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3029;

    // 0x141ba3881: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3337;

    // 0x141ba388c: mov r11, rcx
    r11 = v5004;

    // 0x141ba3899: mov r10, rax
    r10 = v5002;

    // 0x141ba389c: mov r8, rax
    r8 = v5002;

    // 0x141ba389f: xor r10, r9
    r10 = v5008;

    // 0x141ba38a6: mov rdx, r10
    rdx = v5021;

    // 0x141ba38b4: mov rdi, r10
    rdi = v5021;

    // 0x141ba38c4: mov r15, r11
    r15 = v5071;

    // 0x141ba38d5: mov r11, r8
    r11 = v5012;

    // 0x141ba38d8: mov rbx, r8
    rbx = v5012;

    // 0x141ba38db: xor r11, rsi
    r11 = v5091;

    // 0x141ba38e2: mov rdx, r11
    rdx = v5104;

    // 0x141ba38e9: mov r8, r11
    r8 = v5104;

    // 0x141ba38f6: xor rdi, r10
    rdi = v5021;

    // 0x141ba3911: mov r11, rbx
    r11 = v5095;

    // 0x141ba3914: mov r9, rbx
    r9 = v5095;

    // 0x141ba3917: xor r9, rsi
    r9 = v5166;

    // 0x141ba391e: mov rdx, r9
    rdx = v5179;

    // 0x141ba3925: mov r10, r9
    r10 = v5179;

    // 0x141ba396a: sub rsi, r13
    rsi = v5261;

    // 0x141ba398b: mov r9, r11
    r9 = v5168;

    // 0x141ba3995: xor r9, rdi
    r9 = v5304;

    // 0x141ba399c: mov rdx, r9
    rdx = v5326;

    // 0x141ba39a3: mov r10, r9
    r10 = v5326;

    // 0x141ba39b0: xor r10, r9
    r10 = v5326;

    // 0x141ba39d4: mov rbx, rdx
    rbx = v5393;

    // 0x141ba39e5: mov r9, r11
    r9 = v5168;

    // 0x141ba39e8: xor r9, rdi
    r9 = v5413;

    // 0x141ba39ef: mov rdx, r9
    rdx = v5424;

    // 0x141ba39f6: mov r10, r9
    r10 = v5424;

    // 0x141ba3a03: xor r10, r9
    r10 = v5424;

    // 0x141ba3a0d: add rsi, r13
    rsi = v5248;

    // 0x141ba3a10: sub r10, rsi
    r10 = v5468;

    // 0x141ba3a24: add rax, rsi
    rax = v5475;

    // 0x141ba3a27: mov r11, rax
    r11 = v5505;

    // 0x141ba3a34: mov rax, qword ptr [rbp - 0x68]
    rax = v3199;

    // 0x141ba3a38: mov r8, rax
    r8 = v5517;

    // 0x141ba3a42: mov rdx, r8
    rdx = v5528;

    // 0x141ba3a52: mov rdi, r8
    rdi = v5528;

    // 0x141ba3a70: mov r8, rax
    r8 = v5517;

    // 0x141ba3a7a: mov rdx, r8
    rdx = v5600;

    // 0x141ba3a81: mov r9, r8
    r9 = v5600;

    // 0x141ba3aaf: mov r9, rax
    r9 = v5517;

    // 0x141ba3ab2: mov r15, rax
    r15 = v5517;

    // 0x141ba3abc: mov rdx, r9
    rdx = v5673;

    // 0x141ba3ac3: mov r10, r9
    r10 = v5673;

    // 0x141ba3aed: mov r14, qword ptr [rbp - 0x10]
    r14 = v3158;

    // 0x141ba3afe: sub rbx, r11
    rbx = v5746;

    // 0x141ba3b1d: mov r9, r15
    r9 = v5664;

    // 0x141ba3b27: mov rdx, r9
    rdx = v5793;

    // 0x141ba3b2e: mov r10, r9
    r10 = v5793;

    // 0x141ba3b69: mov r9, r15
    r9 = v5664;

    // 0x141ba3b73: mov rdx, r9
    rdx = v5885;

    // 0x141ba3b7a: mov r10, r9
    r10 = v5885;

    // 0x141ba3ba3: mov rcx, r10
    rcx = v5949;

    // 0x141ba3ba6: sub rcx, r11
    rcx = v5967;

    // 0x141ba3ba9: mov r13, r11
    r13 = v5513;

    // 0x141ba3bb3: sub rcx, rbx
    rcx = v5969;

    // 0x141ba3bcd: mov r15, qword ptr [rbp - 0x40]
    r15 = v3173;

    // 0x141ba3bd1: mov r10, r15
    r10 = v6010;

    // 0x141ba3bd4: xor r10, r8
    r10 = t1;

    // 0x141ba3bd7: imul r10, r8
    r10 = t2;

    // 0x141ba3bdb: mov rsi, r10
    rsi = v6021;

    // 0x141ba3bde: shr rsi, 0x3c
    rsi = t3;

    // 0x141ba3be2: mov r11, r12
    r11 = v4609;

    // 0x141ba3bee: mov r9, r10
    r9 = v6021;

    // 0x141ba3bf3: shr r9, cl
    r9 = t4;

    // 0x141ba3bf6: mov ecx, esi
    rcx = t5;

    // 0x141ba3bf8: shr r9, cl
    r9 = t6;

    // 0x141ba3bfb: xor r9, r10
    r9 = t7;

    // 0x141ba3bfe: imul r9, r8
    r9 = t8;

    // 0x141ba3c0c: mov r14, r15
    r14 = v6010;

    // 0x141ba3c0f: xor r14, r10
    r14 = t9;

    // 0x141ba3c12: imul r14, r10
    r14 = t10;

    // 0x141ba3c16: mov rsi, r14
    rsi = v6096;

    // 0x141ba3c19: shr rsi, 0x3c
    rsi = t11;

    // 0x141ba3c1d: mov r8, r14
    r8 = v6096;

    // 0x141ba3c22: shr r8, cl
    r8 = t12;

    // 0x141ba3c25: mov ecx, esi
    rcx = t13;

    // 0x141ba3c27: shr r8, cl
    r8 = t14;

    // 0x141ba3c2a: xor r8, r14
    r8 = t15;

    // 0x141ba3c2d: imul r8, r10
    r8 = t16;

    // 0x141ba3c31: xor r9, r8
    r9 = t17;

    // 0x141ba3c3e: xor r14, r9
    r14 = t18;

    // 0x141ba3c4b: mov r10, r15
    r10 = v6010;

    // 0x141ba3c4e: xor r10, r9
    r10 = t19;

    // 0x141ba3c51: imul r10, r9
    r10 = t20;

    // 0x141ba3c55: mov rsi, r10
    rsi = v6168;

    // 0x141ba3c58: shr rsi, 0x3c
    rsi = t21;

    // 0x141ba3c5c: mov r12, r10
    r12 = v6168;

    // 0x141ba3c61: shr r12, cl
    r12 = t22;

    // 0x141ba3c64: mov ecx, esi
    rcx = t23;

    // 0x141ba3c66: shr r12, cl
    r12 = t24;

    // 0x141ba3c69: xor r12, r10
    r12 = t25;

    // 0x141ba3c6c: imul r12, r9
    r12 = t26;

    // 0x141ba3c70: xor r12, r8
    r12 = t27;

    // 0x141ba3c7d: xor rcx, r12
    rcx = t28;

    // 0x141ba3c84: mov rax, qword ptr [rbp - 0xa8]
    rax = v3679;

    // 0x141ba3c94: add r9, r13
    r9 = v5977;

    // 0x141ba3ca1: sub r10, r9
    r10 = v6254;

    // 0x141ba3cb0: or rcx, r14
    rcx = t29;

    // 0x141ba3cb3: sete r14b
    r14 = t30;

    // 0x141ba3cb7: and r14b, al
    r14 = t31;

    // 0x141ba3cc4: mov rsi, r15
    rsi = v6010;

    // 0x141ba3cc7: xor rsi, r12
    rsi = t32;

    // 0x141ba3cca: imul rsi, r12
    rsi = t33;

    // 0x141ba3cce: mov rax, rsi
    rax = v6308;

    // 0x141ba3cd1: shr rax, 0x3c
    rax = t34;

    // 0x141ba3cd5: mov r13, rsi
    r13 = v6308;

    // 0x141ba3cda: shr r13, cl
    r13 = t35;

    // 0x141ba3cdd: mov ecx, eax
    rcx = t36;

    // 0x141ba3cdf: shr r13, cl
    r13 = t37;

    // 0x141ba3ce2: xor r13, rsi
    r13 = t38;

    // 0x141ba3ce5: imul r13, r12
    r13 = t39;

    // 0x141ba3ce9: xor r13, r8
    r13 = t40;

    // 0x141ba3d03: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3406;

    // 0x141ba3d1c: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3553;

    // 0x141ba3d2d: sete cl
    rcx = t41;

    // 0x141ba3d36: mov r12, rcx
    r12 = v6410;

    // 0x141ba3d43: mov r14, r15
    r14 = v6010;

    // 0x141ba3d46: xor r14, rax
    r14 = t42;

    // 0x141ba3d49: imul r14, rax
    r14 = t43;

    // 0x141ba3d4d: mov rsi, r14
    rsi = v6430;

    // 0x141ba3d50: shr rsi, 0x3c
    rsi = t44;

    // 0x141ba3d54: mov r13, r14
    r13 = v6430;

    // 0x141ba3d59: shr r13, cl
    r13 = t45;

    // 0x141ba3d5c: mov ecx, esi
    rcx = t46;

    // 0x141ba3d5e: shr r13, cl
    r13 = t47;

    // 0x141ba3d61: xor r13, r14
    r13 = t48;

    // 0x141ba3d64: imul r13, rax
    r13 = t49;

    // 0x141ba3d68: xor r13, r8
    r13 = t50;

    // 0x141ba3d72: mov rax, r13
    rax = v6475;

    // 0x141ba3d75: sub rax, qword ptr [rbp - 0xa0]
    rax = v6493;

    // 0x141ba3d7c: sub rax, rbx
    rax = v6495;

    // 0x141ba3d7f: sub rax, rdi
    rax = v6503;

    // 0x141ba3d82: sub rax, r10
    rax = v6511;

    // 0x141ba3d8f: add rcx, rax
    rcx = t51;

    // 0x141ba3d92: add r9, qword ptr [rbp - 0xe0]
    r9 = v3160;

    // 0x141ba3d99: add r9, r10
    r9 = v6537;

    // 0x141ba3dad: mov r10, r12
    r10 = v6417;

    // 0x141ba3db7: add rax, rcx
    rax = v6555;

    // 0x141ba3dbe: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3266;

    // 0x141ba3dc5: sub r15, rdi
    r15 = t52;

    // 0x141ba3dc8: mov r9, qword ptr [rbp - 0x60]
    r9 = v5071;

    // 0x141ba3dcc: mov rdx, r9
    rdx = v6609;

    // 0x141ba3dd3: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2805;

    // 0x141ba3ddf: mov rax, r11
    rax = v6374;

    // 0x141ba3de5: lea rcx, [rdi + rdx]
    rcx = v6599;

    // 0x141ba3de9: sub rax, rcx
    rax = t53;

    // 0x141ba3dec: mov r12, qword ptr [rbp - 0x50]
    r12 = v5271;

    // 0x141ba3df4: add rdx, rax
    rdx = v6657;

    // 0x141ba3df7: sub r15, rdx
    r15 = v6601;

    // 0x141ba3e07: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3225;

    // 0x141ba3e0e: sub rsi, rcx
    rsi = t54;

    // 0x141ba3e11: add rsi, rdx
    rsi = t55;

    // 0x141ba3e14: mov rdx, r15
    rdx = v6669;

    // 0x141ba3e17: mov r14, qword ptr [rbp - 0x18]
    r14 = v5393;

    // 0x141ba3e1f: sub rsi, rax
    rsi = v6696;

    // 0x141ba3e22: sub rsi, rdx
    rsi = v6712;

    // 0x141ba3e2f: add rdi, rsi
    rdi = t56;

    // 0x141ba3e32: add rax, rcx
    rax = v6645;

    // 0x141ba3e35: sub r15, rdx
    r15 = v6669;

    // 0x141ba3e38: add rax, rdx
    rax = v6738;

    // 0x141ba3e3b: mov r11, qword ptr [rbp - 0x20]
    r11 = v5756;

    // 0x141ba3e43: sub r15, rdi
    r15 = v6746;

    // 0x141ba3e46: add rax, rdi
    rax = v6754;

    // 0x141ba3e49: mov rcx, r10
    rcx = v6567;

    // 0x141ba3e4c: or rcx, qword ptr [rbp - 0x10]
    rcx = v6264;

    // 0x141ba3e50: mov rdx, rcx
    rdx = v6786;

    // 0x141ba3e53: mov rbx, rcx
    rbx = v6786;

    // 0x141ba3e5a: mov r10, qword ptr [rbp - 0x28]
    r10 = v5920;

    // 0x141ba3e5e: or rdx, r10
    rdx = v6808;

    // 0x141ba3e6c: add rax, r15
    rax = v6776;

    // 0x141ba3e6f: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3186;

    // 0x141ba3e73: mov rcx, qword ptr [rbp - 0x48]
    rcx = v6391;

    // 0x141ba3e77: sub rsi, rcx
    rsi = v6840;

    // 0x141ba3e7a: mov rdx, r9
    rdx = v6609;

    // 0x141ba3e81: add rcx, rdx
    rcx = v6854;

    // 0x141ba3e84: mov r13, qword ptr [rbp - 0x108]
    r13 = v3279;

    // 0x141ba3e8b: sub r13, rcx
    r13 = v6866;

    // 0x141ba3e92: mov r15, r12
    r15 = v6655;

    // 0x141ba3e95: add rdx, r13
    rdx = v6876;

    // 0x141ba3e98: sub rsi, rdx
    rsi = v6844;

    // 0x141ba3e9b: mov rdx, rsi
    rdx = v6890;

    // 0x141ba3e9e: mov rdi, rsi
    rdi = v6890;

    // 0x141ba3eaf: mov r12, qword ptr [rbp - 0x30]
    r12 = v2805;

    // 0x141ba3eb6: sub rsi, rcx
    rsi = v6910;

    // 0x141ba3eb9: sub rsi, r13
    rsi = v6917;

    // 0x141ba3ebc: sub rsi, rdx
    rsi = v6925;

    // 0x141ba3ecc: add r13, rcx
    r13 = v6858;

    // 0x141ba3ecf: sub rdi, rdx
    rdi = v6900;

    // 0x141ba3ed2: add r13, rdx
    r13 = v6902;

    // 0x141ba3ed5: or r10, r11
    r10 = v6762;

    // 0x141ba3ee0: sub rdi, r8
    rdi = v6959;

    // 0x141ba3ee3: add r13, r8
    r13 = v6993;

    // 0x141ba3eea: add r13, rdi
    r13 = v7013;

    // 0x141ba3ef7: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3199;

    // 0x141ba3eff: add rcx, qword ptr [rbp - 0x78]
    rcx = v7029;

    // 0x141ba3f03: mov rsi, r14
    rsi = v6706;

    // 0x141ba3f06: or rsi, r15
    rsi = v6880;

    // 0x141ba3f1c: mov r9, r8
    r9 = v7054;

    // 0x141ba3f1f: xor r9, r11
    r9 = v7056;

    // 0x141ba3f26: mov rdx, r9
    rdx = v7067;

    // 0x141ba3f2d: mov r10, r9
    r10 = v7067;

    // 0x141ba3f4c: mov r14, r8
    r14 = v7054;

    // 0x141ba3f4f: xor r14, rbx
    r14 = v7109;

    // 0x141ba3f56: mov rdx, r14
    rdx = v7120;

    // 0x141ba3f5d: mov r9, r14
    r9 = v7120;

    // 0x141ba3f83: mov rbx, r8
    rbx = v7054;

    // 0x141ba3f86: xor rbx, r11
    rbx = v7175;

    // 0x141ba3f8d: mov rdx, rbx
    rdx = v7186;

    // 0x141ba3f94: mov r14, rbx
    r14 = v7186;

    // 0x141ba3fee: xor r8, rbx
    r8 = v7296;

    // 0x141ba3ff5: mov rdx, r8
    rdx = v7305;

    // 0x141ba3ffc: mov r14, r8
    r14 = v7305;

    // 0x141ba4014: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3738;

    // 0x141ba401b: mov r15, qword ptr [rbp - 0xf8]
    r15 = v4562;

    // 0x141ba403f: mov rcx, qword ptr [rbp - 0x110]
    rcx = v2673;

    // 0x141ba4046: mov r8, qword ptr [rbp - 0x70]
    r8 = v6580;

    // 0x141ba4055: mov r13, rcx
    r13 = v7390;

    // 0x141ba4064: mov r14, qword ptr [rbp - 0x78]
    r14 = v3099;

    // 0x141ba4068: add rdx, r14
    rdx = v7442;

    // 0x141ba406b: sub rdx, rsi
    rdx = v7452;

    // 0x141ba4073: add rdi, r14
    rdi = v7027;

    // 0x141ba4076: sub rdi, rsi
    rdi = v7472;

    // 0x141ba4079: sub rdi, rdx
    rdi = v7480;

    // 0x141ba4091: add rsi, rax
    rsi = v7498;

    // 0x141ba4094: add rsi, rdx
    rsi = v7468;

    // 0x141ba4097: mov r12, qword ptr [rbp - 0x40]
    r12 = v6786;

    // 0x141ba409f: add rsi, rdi
    rsi = v7535;

    // 0x141ba40a6: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2805;

    // 0x141ba40b0: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3227;

    // 0x141ba40b7: and rdx, 0xffffffffffffff00
    rdx = t57;

    // 0x141ba40c1: or rax, rdx
    rax = t58;

    // 0x141ba40c4: mov rcx, rax
    rcx = v7588;

    // 0x141ba40d8: mov rax, qword ptr [rbp - 0xe8]
    rax = v6374;

    // 0x141ba40f6: sub r11, rcx
    r11 = t59;

    // 0x141ba40f9: add r11, rax
    r11 = v7666;

    // 0x141ba411a: add r14, qword ptr [rbp - 0x48]
    r14 = v6391;

    // 0x141ba411e: mov r10, qword ptr [rbp - 0x50]
    r10 = v5271;

    // 0x141ba4138: mov r8, qword ptr [rbp - 0x60]
    r8 = v5071;

    // 0x141ba414e: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3120;

    // 0x141ba4159: mov rdx, r14
    rdx = v7709;

    // 0x141ba415c: sub rdx, r8
    rdx = v7758;

    // 0x141ba416d: add rax, rbx
    rax = v7772;

    // 0x141ba4178: mov r15, qword ptr [rbp - 0x20]
    r15 = v5756;

    // 0x141ba417c: or r10, r15
    r10 = v7797;

    // 0x141ba417f: or r10, qword ptr [rbp - 0x28]
    r10 = v5920;

    // 0x141ba4183: or r10, r12
    r10 = v7533;

    // 0x141ba4186: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5393;

    // 0x141ba418a: or r10, rcx
    r10 = v7820;

    // 0x141ba418d: mov rax, qword ptr [rbp - 0x90]
    rax = v3266;

    // 0x141ba4194: mov r14, qword ptr [rbp - 0x120]
    r14 = v3212;

    // 0x141ba419b: sub rax, r14
    rax = t60;

    // 0x141ba41a2: add rax, r14
    rax = v7831;

    // 0x141ba41ac: mov rax, qword ptr [rbp - 0xc8]
    rax = v3253;

    // 0x141ba41b3: sub r14, rax
    r14 = t61;

    // 0x141ba41ba: add r14, rax
    r14 = v7864;

    // 0x141ba41c1: mov r14, qword ptr [rbp - 0x88]
    r14 = v3227;

    // 0x141ba41c8: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v7588;

    // 0x141ba41cf: sub r14, rsi
    r14 = t62;

    // 0x141ba41d2: add rsi, r11
    rsi = v7899;

    // 0x141ba41d9: sub r14, r11
    r14 = v7901;

    // 0x141ba41e7: add r8, qword ptr [rbp - 0xd0]
    r8 = v3079;

    // 0x141ba41ee: mov r11, qword ptr [rbp - 0x98]
    r11 = v3225;

    // 0x141ba4202: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2805;

    // 0x141ba420c: sub r11, rdx
    r11 = v7978;

    // 0x141ba420f: mov rax, rdi
    rax = v7752;

    // 0x141ba4212: sub rax, r10
    rax = v7994;

    // 0x141ba4215: mov r8, rax
    r8 = v7996;

    // 0x141ba421c: sub r11, r8
    r11 = v7986;

    // 0x141ba422c: mov r12, r15
    r12 = v7797;

    // 0x141ba4233: mov rdx, rax
    rdx = v7996;

    // 0x141ba4236: sub rdx, r8
    rdx = v8034;

    // 0x141ba4239: sub rdx, r10
    rdx = v8036;

    // 0x141ba423c: mov r11, qword ptr [rbp - 0xa0]
    r11 = v6810;

    // 0x141ba424e: or r11, r15
    r11 = v7797;

    // 0x141ba4251: or r11, rcx
    r11 = v7820;

    // 0x141ba4254: mov rdi, rcx
    rdi = v7820;

    // 0x141ba425b: add r11, qword ptr [rbp - 0x50]
    r11 = v7909;

    // 0x141ba4266: mov rdx, qword ptr [rbp - 0x78]
    rdx = v7723;

    // 0x141ba426a: add rdx, qword ptr [rbp - 0x80]
    rdx = v4452;

    // 0x141ba426e: mov rax, qword ptr [rbp - 0x38]
    rax = v3240;

    // 0x141ba4275: mov r11, rax
    r11 = v8120;

    // 0x141ba428c: sub r14, r11
    r14 = v8143;

    // 0x141ba42a1: mov r14, qword ptr [rbp - 0xd8]
    r14 = v3292;

    // 0x141ba42ab: sub r14, r11
    r14 = v8175;

    // 0x141ba42ae: add r11, r15
    r11 = v8169;

    // 0x141ba42b1: sub r14, r15
    r14 = v8183;

    // 0x141ba42b4: add rdx, r11
    rdx = v8110;

    // 0x141ba42b7: sub rax, r11
    rax = v8120;

    // 0x141ba42bf: add rdx, r14
    rdx = v8207;

    // 0x141ba42c2: sub rax, r14
    rax = v8215;

    // 0x141ba42c5: mov r14, qword ptr [rbp - 0xf0]
    r14 = v6417;

    // 0x141ba42d0: add rax, rdx
    rax = v8227;

    // 0x141ba42f5: or r11, qword ptr [rbp - 0x128]
    r11 = v2833;

    // 0x141ba42fc: or r11, r12
    r11 = v8290;

    // 0x141ba42ff: mov r15, qword ptr [rbp - 0x28]
    r15 = v5920;

    // 0x141ba4303: or r11, r15
    r11 = v8297;

    // 0x141ba4306: or r11, qword ptr [rbp - 0x40]
    r11 = v8306;

    // 0x141ba430a: mov rax, qword ptr [rbp - 0x100]
    rax = v5168;

    // 0x141ba4311: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3253;

    // 0x141ba4318: sub rcx, rax
    rcx = v8322;

    // 0x141ba431b: or r11, rdi
    r11 = v8313;

    // 0x141ba431e: imul r11, rcx
    r11 = v8324;

    // 0x141ba4322: add r11, rax
    r11 = v8339;

    // 0x141ba432c: mov rcx, qword ptr [rbp - 0x90]
    rcx = v7845;

    // 0x141ba433a: mov rcx, qword ptr [rbp - 0x68]
    rcx = v7498;

    // 0x141ba433e: add rcx, qword ptr [rbp - 0x88]
    rcx = v7936;

    // 0x141ba4345: add rcx, r8
    rcx = v8006;

    // 0x141ba4348: add rcx, r10
    rcx = v8030;

    // 0x141ba434b: add rcx, qword ptr [rbp - 0xc0]
    rcx = v8054;

    // 0x141ba4359: mov rax, qword ptr [rbp - 0x118]
    rax = v4858;

    // 0x141ba4360: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v5949;

    // 0x141ba4377: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v3160;

    // 0x141ba4381: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3225;

    // 0x141ba438b: add r9, rsi
    r9 = v8452;

    // 0x141ba4398: sub rsi, rcx
    rsi = v8478;

    // 0x141ba43a8: mov r10, qword ptr [rbp - 0x10]
    r10 = v6264;

    // 0x141ba43b0: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3292;

    // 0x141ba43ba: sub rsi, rcx
    rsi = v8516;

    // 0x141ba43bd: sub rsi, rdx
    rsi = v8524;

    // 0x141ba43c0: mov r8, rsi
    r8 = v8532;

    // 0x141ba43d0: add rax, rcx
    rax = v8444;

    // 0x141ba43d3: add rax, rdx
    rax = v8552;

    // 0x141ba43e3: mov rax, r14
    rax = v8243;

    // 0x141ba43ea: add rcx, rsi
    rcx = v8570;

    // 0x141ba43fe: add rcx, qword ptr [rbp - 0xa8]
    rcx = t63;

    // 0x141ba4416: add rdx, rcx
    rdx = v8615;

    // 0x141ba4420: mov r14, qword ptr [rbp - 0x60]
    r14 = v7782;

    // 0x141ba4424: sub rbx, r14
    rbx = v7748;

    // 0x141ba4431: add rcx, rbx
    rcx = v8656;

    // 0x141ba4439: sub rbx, rcx
    rbx = v8648;

    // 0x141ba4446: add rdx, rbx
    rdx = v8678;

    // 0x141ba444e: sub rbx, rdx
    rbx = v8670;

    // 0x141ba445b: add rsi, rbx
    rsi = v8700;

    // 0x141ba4462: sub rbx, rsi
    rbx = v8692;

    // 0x141ba446f: add rdi, rbx
    rdi = v8722;

    // 0x141ba4476: sub rbx, rdi
    rbx = v8714;

    // 0x141ba4483: add r8, rbx
    r8 = v8744;

    // 0x141ba448a: add r9, r14
    r9 = v8462;

    // 0x141ba448d: add r9, rcx
    r9 = v8758;

    // 0x141ba4490: add r9, rdx
    r9 = v8766;

    // 0x141ba4493: add r9, rsi
    r9 = v8774;

    // 0x141ba4496: add r9, rdi
    r9 = v8782;

    // 0x141ba4499: add r9, r8
    r9 = v8790;

    // 0x141ba44ad: mov r12, r13
    r12 = v7427;

    // 0x141ba44b7: pop rbp
    rbp = v2057;

    // 0x1404319c9: mov rsp, r12
    rsp = v8824;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6832;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7017;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7539;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7878;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8089;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8249;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8343;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8362;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8401;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404319d9: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t64;
    *(uint8_t*)0x7fff001fee4e = t65;
    *(uint8_t*)0x7fff001fee4d = t66;
    *(uint8_t*)0x7fff001fee4c = t67;
    *(uint8_t*)0x7fff001fee4b = t68;
    *(uint8_t*)0x7fff001fee4a = t69;
    *(uint8_t*)0x7fff001fee49 = t70;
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
    *(uint8_t*)0x7fff001fee77 = t71;
    *(uint8_t*)0x7fff001fee76 = t72;
    *(uint8_t*)0x7fff001fee75 = t73;
    *(uint8_t*)0x7fff001fee74 = t74;
    *(uint8_t*)0x7fff001fee73 = t75;
    *(uint8_t*)0x7fff001fee72 = t76;
    *(uint8_t*)0x7fff001fee71 = t77;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint8_t*)0x7fff001fee80 = 0x0;
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t78;
    *(uint8_t*)0x7fff001fee96 = t79;
    *(uint8_t*)0x7fff001fee95 = t80;
    *(uint8_t*)0x7fff001fee94 = t81;
    *(uint8_t*)0x7fff001fee93 = t82;
    *(uint8_t*)0x7fff001fee92 = t83;
    *(uint8_t*)0x7fff001fee91 = t84;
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
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint8_t*)0x7fff001feec0 = 0x0;
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t85;
    *(uint8_t*)0x7fff001feece = t86;
    *(uint8_t*)0x7fff001feecd = t87;
    *(uint8_t*)0x7fff001feecc = t88;
    *(uint8_t*)0x7fff001feecb = t89;
    *(uint8_t*)0x7fff001feeca = t90;
    *(uint8_t*)0x7fff001feec9 = t91;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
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
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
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
    *(uint8_t*)0x7fff001fee27 = t92;
    *(uint8_t*)0x7fff001fee26 = t93;
    *(uint8_t*)0x7fff001fee25 = t94;
    *(uint8_t*)0x7fff001fee24 = t95;
    *(uint8_t*)0x7fff001fee23 = t96;
    *(uint8_t*)0x7fff001fee22 = t97;
    *(uint8_t*)0x7fff001fee21 = t98;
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
    *(uint8_t*)0x7fff001fef2f = t99;
    *(uint8_t*)0x7fff001fef2e = t100;
    *(uint8_t*)0x7fff001fef2d = t101;
    *(uint8_t*)0x7fff001fef2c = t102;
    *(uint8_t*)0x7fff001fef2b = t103;
    *(uint8_t*)0x7fff001fef2a = t104;
    *(uint8_t*)0x7fff001fef29 = t105;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t106;
    *(uint8_t*)0x7fff001fef3e = t107;
    *(uint8_t*)0x7fff001fef3d = t108;
    *(uint8_t*)0x7fff001fef3c = t109;
    *(uint8_t*)0x7fff001fef3b = t110;
    *(uint8_t*)0x7fff001fef3a = t111;
    *(uint8_t*)0x7fff001fef39 = t112;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t113;
    *(uint8_t*)0x7fff001fef46 = t114;
    *(uint8_t*)0x7fff001fef45 = t115;
    *(uint8_t*)0x7fff001fef44 = t116;
    *(uint8_t*)0x7fff001fef43 = t117;
    *(uint8_t*)0x7fff001fef42 = t118;
    *(uint8_t*)0x7fff001fef41 = t119;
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
    *(uint8_t*)0x7fff001fef67 = t120;
    *(uint8_t*)0x7fff001fef66 = t121;
    *(uint8_t*)0x7fff001fef65 = t122;
    *(uint8_t*)0x7fff001fef64 = t123;
    *(uint8_t*)0x7fff001fef63 = t124;
    *(uint8_t*)0x7fff001fef62 = t125;
    *(uint8_t*)0x7fff001fef61 = t126;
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
    *(uint8_t*)0x7fff001fef97 = t127;
    *(uint8_t*)0x7fff001fef96 = t128;
    *(uint8_t*)0x7fff001fef95 = t129;
    *(uint8_t*)0x7fff001fef94 = t130;
    *(uint8_t*)0x7fff001fef93 = t131;
    *(uint8_t*)0x7fff001fef92 = t132;
    *(uint8_t*)0x7fff001fef91 = t133;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t134;
    *(uint8_t*)0x7fff001fef9e = t135;
    *(uint8_t*)0x7fff001fef9d = t136;
    *(uint8_t*)0x7fff001fef9c = t137;
    *(uint8_t*)0x7fff001fef9b = t138;
    *(uint8_t*)0x7fff001fef9a = t139;
    *(uint8_t*)0x7fff001fef99 = t140;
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
    *(uint8_t*)0x7fff001fefb7 = t141;
    *(uint8_t*)0x7fff001fefb6 = t142;
    *(uint8_t*)0x7fff001fefb5 = t143;
    *(uint8_t*)0x7fff001fefb4 = t144;
    *(uint8_t*)0x7fff001fefb3 = t145;
    *(uint8_t*)0x7fff001fefb2 = t146;
    *(uint8_t*)0x7fff001fefb1 = t147;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint8_t*)0x7fff001fefc0 = 0x0;
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint8_t*)0x7fff001fefd0 = 0x0;
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14043a5fe: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141f4fa46: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141f4fa54: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141f4fa69: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x141ba31ad: push rbp
    *(uint8_t*)0x7fff001fee37 = t120;
    *(uint8_t*)0x7fff001fee36 = t121;
    *(uint8_t*)0x7fff001fee35 = t122;
    *(uint8_t*)0x7fff001fee34 = t123;
    *(uint8_t*)0x7fff001fee33 = t124;
    *(uint8_t*)0x7fff001fee32 = t125;
    *(uint8_t*)0x7fff001fee31 = t126;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141ba31da: cmp r11, rax
    *(bytes<0>*)<sym> = 0xe6820fa560dd2ce9;

    // 0x141ba31e1: mov qword ptr [rbp - 0x128], r14
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v2833;

    // 0x141ba31f4: cmp r11, rax
    *(bytes<0>*)<sym> = 0xe6820fa560dd2cea;

    // 0x141ba3279: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v2991;

    // 0x141ba329a: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3029;

    // 0x141ba32cb: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = 0xe1;
    *(uint8_t*)0x7fff001fed66 = 0xcd;
    *(uint8_t*)0x7fff001fed65 = 0x81;
    *(uint8_t*)0x7fff001fed64 = 0x36;
    *(uint8_t*)0x7fff001fed63 = 0xe1;
    *(uint8_t*)0x7fff001fed62 = 0x3f;
    *(uint8_t*)0x7fff001fed61 = 0x14;
    *(uint64_t*)0x7fff001fed60 = v3079;

    // 0x141ba32df: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v3099;

    // 0x141ba32ee: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = t148;
    *(uint8_t*)0x7fff001fed76 = t149;
    *(uint8_t*)0x7fff001fed75 = t150;
    *(uint8_t*)0x7fff001fed74 = t151;
    *(uint8_t*)0x7fff001fed73 = t152;
    *(uint8_t*)0x7fff001fed72 = t153;
    *(uint8_t*)0x7fff001fed71 = t154;
    *(uint64_t*)0x7fff001fed70 = v3120;

    // 0x141ba3301: cmp r11, r8
    *(bytes<0>*)<sym> = 0xdac2b24708f51620;

    // 0x141ba330e: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x41;
    *(uint8_t*)0x7fff001fed56 = 0x70;
    *(uint8_t*)0x7fff001fed55 = 0x15;
    *(uint8_t*)0x7fff001fed54 = 0x7e;
    *(uint8_t*)0x7fff001fed53 = 0x25;
    *(uint8_t*)0x7fff001fed52 = 0xb9;
    *(uint8_t*)0x7fff001fed51 = 0xbe;
    *(uint64_t*)0x7fff001fed50 = v3160;

    // 0x141ba331a: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t155;
    *(uint8_t*)0x7fff001fedf6 = t156;
    *(uint8_t*)0x7fff001fedf5 = t157;
    *(uint8_t*)0x7fff001fedf4 = t158;
    *(uint8_t*)0x7fff001fedf3 = t159;
    *(uint8_t*)0x7fff001fedf2 = t160;
    *(uint8_t*)0x7fff001fedf1 = t161;
    *(uint64_t*)0x7fff001fedf0 = v3173;

    // 0x141ba3323: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t162;
    *(uint8_t*)0x7fff001fedde = t163;
    *(uint8_t*)0x7fff001feddd = t164;
    *(uint8_t*)0x7fff001feddc = t165;
    *(uint8_t*)0x7fff001feddb = t166;
    *(uint8_t*)0x7fff001fedda = t167;
    *(uint8_t*)0x7fff001fedd9 = t168;
    *(uint64_t*)0x7fff001fedd8 = v3186;

    // 0x141ba332c: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v3199;

    // 0x141ba3335: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = t169;
    *(uint8_t*)0x7fff001fed16 = t170;
    *(uint8_t*)0x7fff001fed15 = t171;
    *(uint8_t*)0x7fff001fed14 = t172;
    *(uint8_t*)0x7fff001fed13 = t173;
    *(uint8_t*)0x7fff001fed12 = t174;
    *(uint8_t*)0x7fff001fed11 = t175;
    *(uint64_t*)0x7fff001fed10 = v3212;

    // 0x141ba334c: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t176;
    *(uint8_t*)0x7fff001fedae = t177;
    *(uint8_t*)0x7fff001fedad = t178;
    *(uint8_t*)0x7fff001fedac = t179;
    *(uint8_t*)0x7fff001fedab = t180;
    *(uint8_t*)0x7fff001fedaa = t181;
    *(uint8_t*)0x7fff001feda9 = t182;
    *(uint64_t*)0x7fff001feda8 = v3227;

    // 0x141ba335b: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3240;

    // 0x141ba3367: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t183;
    *(uint8_t*)0x7fff001fed6e = t184;
    *(uint8_t*)0x7fff001fed6d = t185;
    *(uint8_t*)0x7fff001fed6c = t186;
    *(uint8_t*)0x7fff001fed6b = t187;
    *(uint8_t*)0x7fff001fed6a = t188;
    *(uint8_t*)0x7fff001fed69 = t189;
    *(uint64_t*)0x7fff001fed68 = v3253;

    // 0x141ba3376: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = t190;
    *(uint8_t*)0x7fff001feda6 = t191;
    *(uint8_t*)0x7fff001feda5 = t192;
    *(uint8_t*)0x7fff001feda4 = t193;
    *(uint8_t*)0x7fff001feda3 = t194;
    *(uint8_t*)0x7fff001feda2 = t195;
    *(uint8_t*)0x7fff001feda1 = t196;
    *(uint64_t*)0x7fff001feda0 = v3266;

    // 0x141ba3385: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = t197;
    *(uint8_t*)0x7fff001fed2e = t198;
    *(uint8_t*)0x7fff001fed2d = t199;
    *(uint8_t*)0x7fff001fed2c = t200;
    *(uint8_t*)0x7fff001fed2b = t201;
    *(uint8_t*)0x7fff001fed2a = t202;
    *(uint8_t*)0x7fff001fed29 = t203;
    *(uint64_t*)0x7fff001fed28 = v3279;

    // 0x141ba3394: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x4d;
    *(uint8_t*)0x7fff001fed5e = 0x19;
    *(uint8_t*)0x7fff001fed5d = 0xf2;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x53;
    *(uint8_t*)0x7fff001fed5a = 0x1e;
    *(uint8_t*)0x7fff001fed59 = 0x73;
    *(uint64_t*)0x7fff001fed58 = v3292;

    // 0x141ba33a5: mov qword ptr [r8 + r9], rsi
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x7f;
    *(uint8_t*)0x7fff001ff02c = 0xff;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x1f;
    *(uint8_t*)0x7fff001ff029 = 0xf0;
    *(uint64_t*)0x7fff001ff028 = v2942;

    // 0x141ba33b6: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3337;

    // 0x141ba33c7: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v3225;

    // 0x141ba33e8: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v3406;

    // 0x141ba341f: mov qword ptr [rbp - 0xb0], r13
    *(uint64_t*)0x7fff001fed80 = v2905;

    // 0x141ba3446: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v3158;

    // 0x141ba3451: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v3553;

    // 0x141ba346f: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x68;
    *(uint8_t*)0x7fff001fee06 = 0x95;
    *(uint8_t*)0x7fff001fee05 = 0x7d;
    *(uint8_t*)0x7fff001fee04 = 0xeb;
    *(uint8_t*)0x7fff001fee03 = 0xb3;
    *(uint8_t*)0x7fff001fee02 = 0x20;
    *(uint8_t*)0x7fff001fee01 = 0x1b;
    *(uint64_t*)0x7fff001fee00 = v2805;

    // 0x141ba34b8: cmp r11, rdx
    *(bytes<0>*)<sym> = 0xb12a05a3213b3f10;

    // 0x141ba34bf: mov qword ptr [rbp - 0xa8], r8
    *(uint64_t*)0x7fff001fed88 = v3679;

    // 0x141ba34e6: mov qword ptr [rbp - 0xb8], rdi
    *(uint64_t*)0x7fff001fed78 = v3738;

    // 0x141ba3526: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v3810;

    // 0x141ba3564: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v2673;

    // 0x141ba3593: cmp r12d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ba359a: cmp eax, r14d
    *(bytes<0>*)<sym> = 0xdb7f7;

    // 0x141ba35f2: cmp qword ptr [rbp - 0x80], r10
    *(bytes<0>*)<sym> = v3810;

    // 0x141ba35f9: cmp rcx, r10
    *(bytes<0>*)<sym> = v3852;

    // 0x141ba360b: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x13c976;

    // 0x141ba3636: cmp r14d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ba3669: cmp r8d, eax
    *(bytes<0>*)<sym> = 0xfffb714d;

    // 0x141ba3673: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ba3684: test r11d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ba36c9: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x92;
    *(uint8_t*)0x7fff001fedb6 = 0x3a;
    *(uint8_t*)0x7fff001fedb5 = 0xce;
    *(uint8_t*)0x7fff001fedb4 = 0x79;
    *(uint8_t*)0x7fff001fedb3 = 0x2e;
    *(uint8_t*)0x7fff001fedb2 = 0xcd;
    *(uint8_t*)0x7fff001fedb1 = 0xb7;
    *(uint64_t*)0x7fff001fedb0 = v4452;

    // 0x141ba3709: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x92;
    *(uint8_t*)0x7fff001fed3e = 0x3a;
    *(uint8_t*)0x7fff001fed3d = 0xce;
    *(uint8_t*)0x7fff001fed3c = 0x79;
    *(uint8_t*)0x7fff001fed3b = 0x2e;
    *(uint8_t*)0x7fff001fed3a = 0xcd;
    *(uint8_t*)0x7fff001fed39 = 0xb7;
    *(uint64_t*)0x7fff001fed38 = v4562;

    // 0x141ba3803: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = 0x2a;
    *(uint8_t*)0x7fff001fed1e = 0x25;
    *(uint8_t*)0x7fff001fed1d = 0x50;
    *(uint8_t*)0x7fff001fed1c = 0x2d;
    *(uint8_t*)0x7fff001fed1b = 0xa9;
    *(uint8_t*)0x7fff001fed1a = 0x44;
    *(uint8_t*)0x7fff001fed19 = 0xb6;
    *(uint64_t*)0x7fff001fed18 = v4858;

    // 0x141ba385a: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x7f;
    *(uint8_t*)0x7fff001ff024 = 0xff;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x1f;
    *(uint8_t*)0x7fff001ff021 = 0xf0;
    *(uint64_t*)0x7fff001ff020 = v4950;

    // 0x141ba3874: cmp r9, rax
    *(bytes<0>*)<sym> = 0x9c7e43c135a13959;

    // 0x141ba38c7: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v5071;

    // 0x141ba3970: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v5271;

    // 0x141ba398e: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5168;

    // 0x141ba39c4: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x9f21efc76e2e09a;

    // 0x141ba39d7: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5393;

    // 0x141ba3b04: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5756;

    // 0x141ba3b31: mov byte ptr [rbp - 1], r13b
    *(uint8_t*)0x7fff001fee2f = 0xa8;

    // 0x141ba3b59: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xa17978c57753f695;

    // 0x141ba3b8e: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5920;

    // 0x141ba3b9c: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = 0x58;
    *(uint8_t*)0x7fff001fed86 = 0xe9;
    *(uint8_t*)0x7fff001fed85 = 0xc8;
    *(uint8_t*)0x7fff001fed84 = 0x8d;
    *(uint8_t*)0x7fff001fed83 = 0x8b;
    *(uint8_t*)0x7fff001fed82 = 0x6a;
    *(uint8_t*)0x7fff001fed81 = 0xb4;
    *(uint64_t*)0x7fff001fed80 = v5949;

    // 0x141ba3bac: mov qword ptr [rbp - 0xa0], r11
    *(uint64_t*)0x7fff001fed90 = v5513;

    // 0x141ba3bf6: mov ecx, esi
    *(bytes<0>*)<sym> = t204;

    // 0x141ba3c25: mov ecx, esi
    *(bytes<0>*)<sym> = t205;

    // 0x141ba3c64: mov ecx, esi
    *(bytes<0>*)<sym> = t206;

    // 0x141ba3ca8: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6264;

    // 0x141ba3cdd: mov ecx, eax
    *(bytes<0>*)<sym> = t207;

    // 0x141ba3cf6: cmp r13, rax
    *(bytes<0>*)<sym> = t208;

    // 0x141ba3d0b: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v6374;

    // 0x141ba3d24: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6391;

    // 0x141ba3d5c: mov ecx, esi
    *(bytes<0>*)<sym> = t209;

    // 0x141ba3d6b: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = t210;
    *(uint8_t*)0x7fff001fed8e = t211;
    *(uint8_t*)0x7fff001fed8d = t212;
    *(uint8_t*)0x7fff001fed8c = t213;
    *(uint8_t*)0x7fff001fed8b = t214;
    *(uint8_t*)0x7fff001fed8a = t215;
    *(uint8_t*)0x7fff001fed89 = t216;
    *(uint64_t*)0x7fff001fed88 = v6475;

    // 0x141ba3db0: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v6417;

    // 0x141ba3dba: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0xe8;
    *(uint8_t*)0x7fff001fedc6 = 0xe0;
    *(uint8_t*)0x7fff001fedc5 = 0x21;
    *(uint8_t*)0x7fff001fedc4 = 0x50;
    *(uint8_t*)0x7fff001fedc3 = 0xbf;
    *(uint8_t*)0x7fff001fedc2 = 0xa6;
    *(uint8_t*)0x7fff001fedc1 = 0xf1;
    *(uint64_t*)0x7fff001fedc0 = v6580;

    // 0x141ba3e56: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6786;

    // 0x141ba3e61: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6810;

    // 0x141ba3ed8: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6975;

    // 0x141ba4022: mov qword ptr [rcx + rdx], r15
    *(uint8_t*)0x7fff001ff00f = 0x92;
    *(uint8_t*)0x7fff001ff00e = 0x3a;
    *(uint8_t*)0x7fff001ff00d = 0xce;
    *(uint8_t*)0x7fff001ff00c = 0x79;
    *(uint8_t*)0x7fff001ff00b = 0x2e;
    *(uint8_t*)0x7fff001ff00a = 0xcd;
    *(uint8_t*)0x7fff001ff009 = 0xb7;
    *(uint64_t*)0x7fff001ff008 = v7342;

    // 0x141ba403c: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x11b925e5018649e5;

    // 0x141ba404a: mov qword ptr [rcx], r8
    *(uint8_t*)0x7fff001fee47 = 0xe8;
    *(uint8_t*)0x7fff001fee46 = 0xe0;
    *(uint8_t*)0x7fff001fee45 = 0x21;
    *(uint8_t*)0x7fff001fee44 = 0x50;
    *(uint8_t*)0x7fff001fee43 = 0xbf;
    *(uint8_t*)0x7fff001fee42 = 0xa6;
    *(uint8_t*)0x7fff001fee41 = 0xf1;
    *(uint64_t*)0x7fff001fee40 = v7392;

    // 0x141ba404d: mov qword ptr [rcx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t217;
    *(uint8_t*)0x7fff001fee4e = t218;
    *(uint8_t*)0x7fff001fee4d = t219;
    *(uint8_t*)0x7fff001fee4c = t220;
    *(uint8_t*)0x7fff001fee4b = t221;
    *(uint8_t*)0x7fff001fee4a = t222;
    *(uint8_t*)0x7fff001fee49 = t223;
    *(uint64_t*)0x7fff001fee48 = v6832;

    // 0x141ba4051: mov qword ptr [rcx + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v7017;

    // 0x141ba408d: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7498;

    // 0x141ba40a2: mov qword ptr [rcx + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v7539;

    // 0x141ba40c7: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t224;
    *(uint8_t*)0x7fff001fed7e = t225;
    *(uint8_t*)0x7fff001fed7d = t226;
    *(uint8_t*)0x7fff001fed7c = t227;
    *(uint8_t*)0x7fff001fed7b = t228;
    *(uint8_t*)0x7fff001fed7a = t229;
    *(uint8_t*)0x7fff001fed79 = t230;
    *(uint64_t*)0x7fff001fed78 = v7588;

    // 0x141ba412a: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7723;

    // 0x141ba4174: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7782;

    // 0x141ba41a5: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t231;
    *(uint8_t*)0x7fff001feda6 = t232;
    *(uint8_t*)0x7fff001feda5 = t233;
    *(uint8_t*)0x7fff001feda4 = t234;
    *(uint8_t*)0x7fff001feda3 = t235;
    *(uint8_t*)0x7fff001feda2 = t236;
    *(uint8_t*)0x7fff001feda1 = t237;
    *(uint64_t*)0x7fff001feda0 = v7845;

    // 0x141ba41bd: mov qword ptr [r13 + 0x50], r14
    *(uint8_t*)0x7fff001fee97 = t238;
    *(uint8_t*)0x7fff001fee96 = t239;
    *(uint8_t*)0x7fff001fee95 = t240;
    *(uint8_t*)0x7fff001fee94 = t241;
    *(uint8_t*)0x7fff001fee93 = t242;
    *(uint8_t*)0x7fff001fee92 = t243;
    *(uint8_t*)0x7fff001fee91 = t244;
    *(uint64_t*)0x7fff001fee90 = v7878;

    // 0x141ba41d5: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t245;
    *(uint8_t*)0x7fff001fede6 = t246;
    *(uint8_t*)0x7fff001fede5 = t247;
    *(uint8_t*)0x7fff001fede4 = t248;
    *(uint8_t*)0x7fff001fede3 = t249;
    *(uint8_t*)0x7fff001fede2 = t250;
    *(uint8_t*)0x7fff001fede1 = t251;
    *(uint64_t*)0x7fff001fede0 = v7909;

    // 0x141ba41e0: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7936;

    // 0x141ba4247: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v8054;

    // 0x141ba425f: mov qword ptr [r13 + 0xe8], r11
    *(uint8_t*)0x7fff001fef2f = t252;
    *(uint8_t*)0x7fff001fef2e = t253;
    *(uint8_t*)0x7fff001fef2d = t254;
    *(uint8_t*)0x7fff001fef2c = t255;
    *(uint8_t*)0x7fff001fef2b = t256;
    *(uint8_t*)0x7fff001fef2a = t257;
    *(uint8_t*)0x7fff001fef29 = t258;
    *(uint64_t*)0x7fff001fef28 = v8089;

    // 0x141ba42d3: mov qword ptr [r13 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x92;
    *(uint8_t*)0x7fff001fef36 = 0x3a;
    *(uint8_t*)0x7fff001fef35 = 0xce;
    *(uint8_t*)0x7fff001fef34 = 0x79;
    *(uint8_t*)0x7fff001fef33 = 0x2e;
    *(uint8_t*)0x7fff001fef32 = 0xcd;
    *(uint8_t*)0x7fff001fef31 = 0xb7;
    *(uint64_t*)0x7fff001fef30 = v8249;

    // 0x141ba4325: mov qword ptr [r13 + 0xf8], r11
    *(uint8_t*)0x7fff001fef3f = t259;
    *(uint8_t*)0x7fff001fef3e = t260;
    *(uint8_t*)0x7fff001fef3d = t261;
    *(uint8_t*)0x7fff001fef3c = t262;
    *(uint8_t*)0x7fff001fef3b = t263;
    *(uint8_t*)0x7fff001fef3a = t264;
    *(uint8_t*)0x7fff001fef39 = t265;
    *(uint64_t*)0x7fff001fef38 = v8343;

    // 0x141ba4333: mov qword ptr [r13 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t266;
    *(uint8_t*)0x7fff001fef66 = t267;
    *(uint8_t*)0x7fff001fef65 = t268;
    *(uint8_t*)0x7fff001fef64 = t269;
    *(uint8_t*)0x7fff001fef63 = t270;
    *(uint8_t*)0x7fff001fef62 = t271;
    *(uint8_t*)0x7fff001fef61 = t272;
    *(uint64_t*)0x7fff001fef60 = v8362;

    // 0x141ba4352: mov qword ptr [r13 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8401;

    // 0x141ba43ed: mov qword ptr [r13 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xae;
    *(uint8_t*)0x7fff001fefde = 0x99;
    *(uint8_t*)0x7fff001fefdd = 0x58;
    *(uint8_t*)0x7fff001fefdc = 0xa0;
    *(uint8_t*)0x7fff001fefdb = 0x99;
    *(uint8_t*)0x7fff001fefda = 0x46;
    *(uint8_t*)0x7fff001fefd9 = 0xf9;
    *(uint64_t*)0x7fff001fefd8 = v8584;

    // 0x141ba4419: mov qword ptr [r13 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x40;
    *(uint8_t*)0x7fff001fefe2 = 0x3a;
    *(uint8_t*)0x7fff001fefe1 = 0x8b;
    *(uint64_t*)0x7fff001fefe0 = v8627;

    // 0x1404319cc: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x19;
    *(uint64_t*)0x7fff001fee38 = 0x1404319d1;

    // 0x1404319d9: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x19;
    *(uint64_t*)0x7fff001feff8 = 0x1404319dd;

    // 0x923ace792ecdcd55: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = 0xd0;
```
