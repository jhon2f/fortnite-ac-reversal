# Devirtualized pseudocode — chain driver_14039c494

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14039c494` |
| seed | `0x900e5d1ad64829c1` |
| insns_emulated | `10000` |
| expected_insns | `1065` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x88fe3a782cacfc76` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1012 |
| raw mem_writes | 18927 |
| stmts after lifting | 19939 |
| constant-only writes before fold | 19225 |
| constant-only writes after fold  | 19225 |
| byte-stores coalesced | 114 |
| stmts killed by DCE | 18505 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.56 |

## Final register state (meta.final_regs)

```
   rax = 0x88fe3a782cacb724
   rcx = 0x600000000400
   rdx = 0x7fff001ff060
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x88fe3a782cacfc78
```

## CSE common sub-expressions

```
    t1 = (v2818 - v2794)
    t2 = (v2820 + v2828)
    t3 = (v2830 - v2811)
    t4 = (v2820 + v3278)
    t5 = (v3280 - v2811)
    t6 = (v2811 + v2794)
    t7 = (v3288 - v3193)
    t8 = (v3296 + v3193)
    t9 = (v3312 + v3340)
   t10 = (v5253 ^ v5251)
   t11 = (v5255 * v5251)
   t12 = (v5266 >> 0x3c)
   t13 = (v5275 >> 0x20)
   t14 = (v5277 >> (zext<64>(extract<7:0>(v5268)) & 0x3f))
   t15 = (v5284 ^ v5262)
   t16 = (v5303 * v5251)
   t17 = (v5316 ^ v5314)
   t18 = (v5318 * v5314)
   t19 = (v5329 >> 0x3c)
   t20 = (v5338 >> 0x20)
   t21 = (v5340 >> (zext<64>(extract<7:0>(v5331)) & 0x3f))
   t22 = (v5347 ^ v5325)
   t23 = (v5354 * v5314)
   t24 = (v5310 ^ v5361)
   t25 = (v5374 ^ v5372)
   t26 = (v5376 * v5372)
   t27 = (v5387 >> 0x3c)
   t28 = (v5396 >> 0x20)
   t29 = (v5398 >> (zext<64>(extract<7:0>(v5389)) & 0x3f))
   t30 = (v5412 ^ v5365)
   t31 = (v5405 ^ v5383)
   t32 = (v5421 * v5372)
   t33 = (v5428 ^ v5361)
   t34 = (v5439 ^ v5432)
   t35 = (v5441 | v5414)
   t36 = (v5457 ^ v5455)
   t37 = (v5459 * v5455)
   t38 = (v5470 >> 0x3c)
   t39 = (v5479 >> 0x20)
   t40 = (v5481 >> (zext<64>(extract<7:0>(v5472)) & 0x3f))
   t41 = (v5488 ^ v5466)
   t42 = (v5495 * v5455)
   t43 = (v5502 ^ v5361)
   t44 = (v5513 ^ v5506)
   t45 = (v5515 | v5448)
   t46 = concat(0x0, ((v5601 == 1) ? 0x1 : 0x0))
   t47 = (v4681 ^ v5634)
   t48 = (v5636 * v5634)
   t49 = (v5647 >> 0x3c)
   t50 = (v5656 >> 0x20)
   t51 = (v5658 >> (zext<64>(extract<7:0>(v5649)) & 0x3f))
   t52 = (v5665 ^ v5643)
   t53 = (v5690 * v5634)
   t54 = (v5697 ^ v5361)
   t55 = (v5735 + v5727)
   t56 = (v6326 * v6328)
   t57 = (v6330 - v6334)
   t58 = (v6412 - v6354)
   t59 = -(v6612)
   t60 = (v6626 * v6612)
   t61 = (v6807 - v6800)
   t62 = (v6817 + v6809)
   t63 = (v6887 + v6883)
   t64 = zext<?>(v7188)
   t65 = zext<?>(v7191)
   t66 = zext<?>(v7199)
   t67 = zext<?>(v7202)
   t68 = (v7210 >> 0x1d)
   t69 = zext<?>(v7219)
   t70 = zext<?>(v7222)
   t71 = concat(0x0, (((~(v7248) & ~(v7252)) == 1) ? 0x1 : 0x0))
   t72 = zext<?>(v7256)
   t73 = zext<?>(v7265)
   t74 = zext<?>(v7274)
   t75 = (v7266 << 0x1d)
   t76 = (v7203 | v7282)
   t77 = (v7296 >> 0x3a)
   t78 = concat(0x0, extract<7:0>(v7298))
   t79 = concat(0x6000000004, (((~(v7322) & ~(v7326)) == 1) ? 0x1 : 0x0))
   t80 = concat(0x0, ((v7407 == 1) ? 0x1 : 0x0))
   t81 = concat(0x0, ((((~(v7248) & ~(v7252)) == 1) ? 0x1 : 0x0) & ((v7407 == 1) ? 0x1 : 0x0)))
   t82 = concat(0x0, (((((~(v7248) & ~(v7252)) == 1) ? 0x1 : 0x0) & ((v7407 == 1) ? 0x1 : 0x0)) | (((~(v7322) & ~(v7326)) == 1) ? 0x1 : 0x0)))
   t83 = concat(0x0, ((((((~(v7248) & ~(v7252)) == 1) ? 0x1 : 0x0) & ((v7407 == 1) ? 0x1 : 0x0)) | (((~(v7322) & ~(v7326)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7298)))
   t84 = (v7433 & v7289)
   t85 = zext<?>(v7443)
   t86 = (v7444 << 0x3a)
   t87 = (v7435 | v7446)
   t88 = (v7460 * v7453)
   t89 = (v7466 * v7453)
   t90 = (v7468 + v7186)
   t91 = (v7480 + v7462)
   t92 = (v7628 * v7630)
   t93 = (v7632 + v7638)
   t94 = (v7638 + v7630)
   t95 = (v7690 * v7630)
   t96 = (v7692 + v7638)
   t97 = extract<63:56>(v2048)
   t98 = extract<55:48>(v2048)
   t99 = extract<47:40>(v2048)
  t100 = extract<39:32>(v2048)
  t101 = extract<31:24>(v2048)
  t102 = extract<23:16>(v2048)
  t103 = extract<15:8>(v2048)
  t104 = extract<63:56>(v2050)
  t105 = extract<55:48>(v2050)
  t106 = extract<47:40>(v2050)
  t107 = extract<39:32>(v2050)
  t108 = extract<31:24>(v2050)
  t109 = extract<23:16>(v2050)
  t110 = extract<15:8>(v2050)
  t111 = extract<63:56>(v2054)
  t112 = extract<55:48>(v2054)
  t113 = extract<47:40>(v2054)
  t114 = extract<39:32>(v2054)
  t115 = extract<31:24>(v2054)
  t116 = extract<23:16>(v2054)
  t117 = extract<15:8>(v2054)
  t118 = extract<63:56>(v2058)
  t119 = extract<55:48>(v2058)
  t120 = extract<47:40>(v2058)
  t121 = extract<39:32>(v2058)
  t122 = extract<31:24>(v2058)
  t123 = extract<23:16>(v2058)
  t124 = extract<15:8>(v2058)
  t125 = extract<63:56>(v2056)
  t126 = extract<55:48>(v2056)
  t127 = extract<47:40>(v2056)
  t128 = extract<39:32>(v2056)
  t129 = extract<31:24>(v2056)
  t130 = extract<23:16>(v2056)
  t131 = extract<15:8>(v2056)
  t132 = extract<63:56>(v2051)
  t133 = extract<55:48>(v2051)
  t134 = extract<47:40>(v2051)
  t135 = extract<39:32>(v2051)
  t136 = extract<31:24>(v2051)
  t137 = extract<23:16>(v2051)
  t138 = extract<15:8>(v2051)
  t139 = extract<63:56>(v2053)
  t140 = extract<55:48>(v2053)
  t141 = extract<47:40>(v2053)
  t142 = extract<39:32>(v2053)
  t143 = extract<31:24>(v2053)
  t144 = extract<23:16>(v2053)
  t145 = extract<15:8>(v2053)
  t146 = extract<63:56>(v2055)
  t147 = extract<55:48>(v2055)
  t148 = extract<47:40>(v2055)
  t149 = extract<39:32>(v2055)
  t150 = extract<31:24>(v2055)
  t151 = extract<23:16>(v2055)
  t152 = extract<15:8>(v2055)
  t153 = extract<63:56>(v2057)
  t154 = extract<55:48>(v2057)
  t155 = extract<47:40>(v2057)
  t156 = extract<39:32>(v2057)
  t157 = extract<31:24>(v2057)
  t158 = extract<23:16>(v2057)
  t159 = extract<15:8>(v2057)
  t160 = extract<63:56>(v2403)
  t161 = extract<55:48>(v2403)
  t162 = extract<47:40>(v2403)
  t163 = extract<39:32>(v2403)
  t164 = extract<31:24>(v2403)
  t165 = extract<23:16>(v2403)
  t166 = extract<15:8>(v2403)
  t167 = extract<63:56>(v2059)
  t168 = extract<55:48>(v2059)
  t169 = extract<47:40>(v2059)
  t170 = extract<39:32>(v2059)
  t171 = extract<31:24>(v2059)
  t172 = extract<23:16>(v2059)
  t173 = extract<15:8>(v2059)
  t174 = extract<63:56>(v2049)
  t175 = extract<55:48>(v2049)
  t176 = extract<47:40>(v2049)
  t177 = extract<39:32>(v2049)
  t178 = extract<31:24>(v2049)
  t179 = extract<23:16>(v2049)
  t180 = extract<15:8>(v2049)
  t181 = extract<63:56>(v3344)
  t182 = extract<55:48>(v3344)
  t183 = extract<47:40>(v3344)
  t184 = extract<39:32>(v3344)
  t185 = extract<31:24>(v3344)
  t186 = extract<23:16>(v3344)
  t187 = extract<15:8>(v3344)
  t188 = extract<63:56>(v4655)
  t189 = extract<55:48>(v4655)
  t190 = extract<47:40>(v4655)
  t191 = extract<39:32>(v4655)
  t192 = extract<31:24>(v4655)
  t193 = extract<23:16>(v4655)
  t194 = extract<15:8>(v4655)
  t195 = extract<63:56>(v4668)
  t196 = extract<55:48>(v4668)
  t197 = extract<47:40>(v4668)
  t198 = extract<39:32>(v4668)
  t199 = extract<31:24>(v4668)
  t200 = extract<23:16>(v4668)
  t201 = extract<15:8>(v4668)
  t202 = extract<63:56>(v4683)
  t203 = extract<55:48>(v4683)
  t204 = extract<47:40>(v4683)
  t205 = extract<39:32>(v4683)
  t206 = extract<31:24>(v4683)
  t207 = extract<23:16>(v4683)
  t208 = extract<15:8>(v4683)
  t209 = extract<63:56>(v4696)
  t210 = extract<55:48>(v4696)
  t211 = extract<47:40>(v4696)
  t212 = extract<39:32>(v4696)
  t213 = extract<31:24>(v4696)
  t214 = extract<23:16>(v4696)
  t215 = extract<15:8>(v4696)
  t216 = extract<63:56>(v4722)
  t217 = extract<55:48>(v4722)
  t218 = extract<47:40>(v4722)
  t219 = extract<39:32>(v4722)
  t220 = extract<31:24>(v4722)
  t221 = extract<23:16>(v4722)
  t222 = extract<15:8>(v4722)
  t223 = extract<31:0>(v7186)
  t224 = (v7188 & 0x1fffffff)
  t225 = extract<31:0>((v7176 + v7186))
  t226 = (v7199 & 0x1fffffff)
  t227 = extract<31:0>(v7212)
  t228 = (v7219 & 0x1fffffff)
  t229 = (v7191 - v7202)
  t230 = extract<31:0>(v7254)
  t231 = (extract<31:0>(v7212) + v7256)
  t232 = (0x1fffffff & v7265)
  t233 = (v7222 - v7274)
  t234 = extract<63:56>(v6714)
  t235 = extract<55:48>(v6714)
  t236 = extract<47:40>(v6714)
  t237 = extract<39:32>(v6714)
  t238 = extract<31:24>(v6714)
  t239 = extract<23:16>(v6714)
  t240 = extract<15:8>(v6714)
  t241 = extract<63:56>(v6895)
  t242 = extract<55:48>(v6895)
  t243 = extract<47:40>(v6895)
  t244 = extract<39:32>(v6895)
  t245 = extract<31:24>(v6895)
  t246 = extract<23:16>(v6895)
  t247 = extract<15:8>(v6895)
  t248 = (v7256 & 0x1fffffff)
  t249 = ((((((~(v7248) & ~(v7252)) == 1) ? 0x1 : 0x0) & ((v7407 == 1) ? 0x1 : 0x0)) | (((~(v7322) & ~(v7326)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7298))
  t250 = zext<?>(v7442)
  t251 = extract<63:56>(v7484)
  t252 = extract<55:48>(v7484)
  t253 = extract<47:40>(v7484)
  t254 = extract<39:32>(v7484)
  t255 = extract<31:24>(v7484)
  t256 = extract<23:16>(v7484)
  t257 = extract<15:8>(v7484)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14273377c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14131ac93: mov rbp, rsp
    rbp = v2770;

    // 0x14131ac9d: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2406;

    // 0x14131aca5: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x14131acad: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x14131acd0: sub rdx, rsi
    rdx = t1;

    // 0x14131acda: lea rdi, [rdx + r9]
    rdi = t2;

    // 0x14131acde: sub rdi, rax
    rdi = t3;

    // 0x14131aceb: mov r11, r10
    r11 = v2792;

    // 0x14131acee: xor r11, r8
    r11 = v2840;

    // 0x14131acf5: mov rcx, r11
    rcx = v2851;

    // 0x14131acfc: mov rbx, r11
    rbx = v2851;

    // 0x14131ad09: mov r13, rbx
    r13 = v2880;

    // 0x14131ad16: mov rbx, r10
    rbx = v2792;

    // 0x14131ad19: xor rbx, r11
    rbx = v2889;

    // 0x14131ad20: mov rcx, rbx
    rcx = v2900;

    // 0x14131ad27: mov r14, rbx
    r14 = v2900;

    // 0x14131ad62: mov rbx, r10
    rbx = v2792;

    // 0x14131ad65: xor rbx, r11
    rbx = v2980;

    // 0x14131ad6c: mov rcx, rbx
    rcx = v2991;

    // 0x14131ad73: mov r14, rbx
    r14 = v2991;

    // 0x14131ada8: or rcx, r8
    rcx = v2960;

    // 0x14131adb8: mov r11, r10
    r11 = v2792;

    // 0x14131adbb: xor r11, r8
    r11 = v3094;

    // 0x14131adc2: mov rcx, r11
    rcx = v3105;

    // 0x14131adc9: mov r14, r11
    r14 = v3105;

    // 0x14131adff: imul rdi, rcx
    rdi = v2832;

    // 0x14131ae03: mov r11, rcx
    r11 = v3186;

    // 0x14131ae54: add rdx, rcx
    rdx = t4;

    // 0x14131ae57: sub rdx, rax
    rdx = t5;

    // 0x14131ae5a: add rax, rsi
    rax = t6;

    // 0x14131ae5d: sub rdx, rdi
    rdx = t7;

    // 0x14131ae60: add rax, rdi
    rax = t8;

    // 0x14131ae63: mov rsi, r8
    rsi = v3265;

    // 0x14131ae66: or rsi, r14
    rsi = v3320;

    // 0x14131ae6d: imul rdx, rsi
    rdx = v3304;

    // 0x14131ae71: add rax, rdx
    rax = t9;

    // 0x14131ae85: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x14131aea1: imul rdi, r11
    rdi = v3392;

    // 0x14131aeb4: imul rdx, rsi
    rdx = v3414;

    // 0x14131aed9: imul rdi, r11
    rdi = v3469;

    // 0x14131aedd: mov rbx, r11
    rbx = v3197;

    // 0x14131aee9: mov r11, r8
    r11 = v3372;

    // 0x14131aeef: imul rdx, rsi
    rdx = v3485;

    // 0x14131af18: imul r8, rbx
    r8 = v3553;

    // 0x14131af29: imul rdi, rsi
    rdi = v3586;

    // 0x14131afad: imul rsi, rbx
    rsi = v3703;

    // 0x14131afb4: mov rbx, qword ptr [rbp - 0x58]
    rbx = v3235;

    // 0x14131afbc: lea rdx, [rdi + rax]
    rdx = v3713;

    // 0x14131afe4: sub rcx, rsi
    rcx = v3785;

    // 0x14131aff7: add rdi, rax
    rdi = v3815;

    // 0x14131affa: add rdi, rsi
    rdi = v3823;

    // 0x14131b001: add rdi, rdx
    rdi = v3831;

    // 0x14131b008: mov rsi, r10
    rsi = v2792;

    // 0x14131b019: mov rax, rsi
    rax = v3864;

    // 0x14131b01f: mov rcx, rax
    rcx = v3875;

    // 0x14131b05e: mov r9, r8
    r9 = v3647;

    // 0x14131b065: add rax, rcx
    rax = v3880;

    // 0x14131b077: add rsi, rsi
    rsi = v3992;

    // 0x14131b084: lea rcx, [rax + rdi]
    rcx = v4007;

    // 0x14131b088: mov r8, rcx
    r8 = v4009;

    // 0x14131b08b: sub rcx, rsi
    rcx = v4009;

    // 0x14131b091: mov rsi, rax
    rsi = v3974;

    // 0x14131b0e9: mov r14, qword ptr [rbp - 0x80]
    r14 = v2673;

    // 0x14131b0ed: mov rax, qword ptr [r14 + 0xc0]
    rax = v2390;

    // 0x14131b11c: mov r11, rbx
    r11 = v3750;

    // 0x14131b11f: sub rdx, rcx
    rdx = v4209;

    // 0x14131b133: add rdi, rsi
    rdi = v4121;

    // 0x14131b136: add rdi, rcx
    rdi = v4245;

    // 0x14131b14b: mov rsi, rax
    rsi = v4272;

    // 0x14131b14e: mov r9, rax
    r9 = v4272;

    // 0x14131b158: mov rcx, rsi
    rcx = v4287;

    // 0x14131b15f: mov r10, rsi
    r10 = v4287;

    // 0x14131b173: mov r8, rax
    r8 = v4272;

    // 0x14131b17d: mov rcx, r8
    rcx = v4327;

    // 0x14131b184: mov rax, r8
    rax = v4327;

    // 0x14131b1a6: mov rdi, r9
    rdi = v4278;

    // 0x14131b1b0: mov rcx, rdi
    rcx = v4389;

    // 0x14131b1b7: mov rdx, rdi
    rdx = v4389;

    // 0x14131b1d5: mov rdi, r9
    rdi = v4278;

    // 0x14131b1e3: mov rcx, rdi
    rcx = v4458;

    // 0x14131b1ea: mov r8, rdi
    r8 = v4458;

    // 0x14131b241: mov rdi, r9
    rdi = v4278;

    // 0x14131b24b: mov rcx, rdi
    rcx = v4578;

    // 0x14131b252: mov r8, rdi
    r8 = v4578;

    // 0x14131b275: mov rax, qword ptr [r14]
    rax = v2710;

    // 0x14131b27f: mov rax, qword ptr [r14 + 8]
    rax = v2048;

    // 0x14131b28a: mov rax, qword ptr [r14 + 0x30]
    rax = v2050;

    // 0x14131b292: mov rdi, qword ptr [r14 + 0x88]
    rdi = v2058;

    // 0x14131b299: mov rax, qword ptr [r14 + 0xe8]
    rax = v2051;

    // 0x14131b2a7: mov rax, qword ptr [r14 + 0x120]
    rax = v2057;

    // 0x14131b2c3: mov rax, qword ptr [r14 + 0x170]
    rax = v2049;

    // 0x14131b2db: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3344;

    // 0x14131b2e6: mov r10, rcx
    r10 = v4741;

    // 0x14131b2f3: mov r9, rax
    r9 = v4739;

    // 0x14131b2f6: xor r9, r8
    r9 = v4745;

    // 0x14131b2fd: mov rcx, r9
    rcx = v4756;

    // 0x14131b304: mov rsi, r9
    rsi = v4756;

    // 0x14131b337: mov r9, rax
    r9 = v4739;

    // 0x14131b33a: xor r9, r8
    r9 = v4827;

    // 0x14131b341: mov rcx, r9
    rcx = v4838;

    // 0x14131b348: mov rdx, r9
    rdx = v4838;

    // 0x14131b366: mov r9, rax
    r9 = v4739;

    // 0x14131b369: xor r9, r8
    r9 = v4885;

    // 0x14131b370: mov rcx, r9
    rcx = v4896;

    // 0x14131b377: mov rbx, r9
    rbx = v4896;

    // 0x14131b38e: mov r15, rcx
    r15 = v4927;

    // 0x14131b3c9: xor rax, r8
    rax = v4998;

    // 0x14131b3d0: mov rcx, rax
    rcx = v5007;

    // 0x14131b3d7: mov r9, rax
    r9 = v5007;

    // 0x14131b410: mov rsi, rax
    rsi = v5092;

    // 0x14131b417: mov r10, qword ptr [rbp - 0x18]
    r10 = v3475;

    // 0x14131b42c: mov r11, qword ptr [rbp - 0x70]
    r11 = v2792;

    // 0x14131b430: mov rdx, r11
    rdx = v5134;

    // 0x14131b433: xor rdx, rax
    rdx = v5132;

    // 0x14131b43a: mov rcx, rdx
    rcx = v5145;

    // 0x14131b441: mov r8, rdx
    r8 = v5145;

    // 0x14131b46b: sub rax, r12
    rax = v5203;

    // 0x14131b47d: mov rax, r8
    rax = v5185;

    // 0x14131b480: sub rax, rbx
    rax = v5241;

    // 0x14131b48d: mov r8, rdi
    r8 = v4681;

    // 0x14131b490: xor r8, rsi
    r8 = t10;

    // 0x14131b493: imul r8, rsi
    r8 = t11;

    // 0x14131b497: mov rcx, r8
    rcx = v5262;

    // 0x14131b49a: shr rcx, 0x3c
    rcx = t12;

    // 0x14131b49e: mov rdx, r8
    rdx = v5262;

    // 0x14131b4a1: shr rdx, 0x20
    rdx = t13;

    // 0x14131b4a5: shr rdx, cl
    rdx = t14;

    // 0x14131b4b5: mov r14, rcx
    r14 = v5293;

    // 0x14131b4b8: xor rdx, r8
    rdx = t15;

    // 0x14131b4bb: imul rdx, rsi
    rdx = t16;

    // 0x14131b4c9: mov r8, rdi
    r8 = v4681;

    // 0x14131b4cc: xor r8, rsi
    r8 = t17;

    // 0x14131b4cf: imul r8, rsi
    r8 = t18;

    // 0x14131b4d3: mov rcx, r8
    rcx = v5325;

    // 0x14131b4d6: shr rcx, 0x3c
    rcx = t19;

    // 0x14131b4da: mov rax, r8
    rax = v5325;

    // 0x14131b4dd: shr rax, 0x20
    rax = t20;

    // 0x14131b4e1: shr rax, cl
    rax = t21;

    // 0x14131b4e4: xor rax, r8
    rax = t22;

    // 0x14131b4e7: imul rax, rsi
    rax = t23;

    // 0x14131b4eb: xor rdx, rax
    rdx = t24;

    // 0x14131b4f8: mov r8, rdi
    r8 = v4681;

    // 0x14131b4fb: xor r8, rsi
    r8 = t25;

    // 0x14131b4fe: imul r8, rsi
    r8 = t26;

    // 0x14131b502: mov rcx, r8
    rcx = v5383;

    // 0x14131b505: shr rcx, 0x3c
    rcx = t27;

    // 0x14131b509: mov r9, r8
    r9 = v5383;

    // 0x14131b50c: shr r9, 0x20
    r9 = t28;

    // 0x14131b510: shr r9, cl
    r9 = t29;

    // 0x14131b51d: xor rcx, rdx
    rcx = t30;

    // 0x14131b520: xor r9, r8
    r9 = t31;

    // 0x14131b523: imul r9, rsi
    r9 = t32;

    // 0x14131b527: xor r9, rax
    r9 = t33;

    // 0x14131b534: xor rdx, r9
    rdx = t34;

    // 0x14131b537: or rdx, rcx
    rdx = t35;

    // 0x14131b544: mov r8, rdi
    r8 = v4681;

    // 0x14131b547: xor r8, rsi
    r8 = t36;

    // 0x14131b54a: imul r8, rsi
    r8 = t37;

    // 0x14131b54e: mov rcx, r8
    rcx = v5466;

    // 0x14131b551: shr rcx, 0x3c
    rcx = t38;

    // 0x14131b555: mov r9, r8
    r9 = v5466;

    // 0x14131b558: shr r9, 0x20
    r9 = t39;

    // 0x14131b55c: shr r9, cl
    r9 = t40;

    // 0x14131b55f: xor r9, r8
    r9 = t41;

    // 0x14131b562: imul r9, rsi
    r9 = t42;

    // 0x14131b566: xor r9, rax
    r9 = t43;

    // 0x14131b573: xor rcx, r9
    rcx = t44;

    // 0x14131b581: mov r9, qword ptr [rbp - 8]
    r9 = v3216;

    // 0x14131b588: mov r15, qword ptr [rbp - 0x60]
    r15 = v2796;

    // 0x14131b58f: mov r8, rbx
    r8 = v5239;

    // 0x14131b592: add r8, r14
    r8 = v5522;

    // 0x14131b59f: sub rbx, r8
    rbx = v5560;

    // 0x14131b5a2: mov r10, r8
    r10 = v5552;

    // 0x14131b5b3: or rcx, rdx
    rcx = t45;

    // 0x14131b5c0: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3515;

    // 0x14131b5c4: mov r14, qword ptr [rcx + rdx]
    r14 = v4739;

    // 0x14131b5d2: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3611;

    // 0x14131b5de: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3946;

    // 0x14131b5e5: mov r11, qword ptr [rdx + rcx]
    r11 = v5134;

    // 0x14131b5e9: sete sil
    rsi = t46;

    // 0x14131b5ed: mov r8, rsi
    r8 = v5630;

    // 0x14131b5fa: xor rdi, rdx
    rdi = t47;

    // 0x14131b5fd: imul rdi, rdx
    rdi = t48;

    // 0x14131b601: mov rcx, rdi
    rcx = v5643;

    // 0x14131b604: shr rcx, 0x3c
    rcx = t49;

    // 0x14131b608: mov rsi, rdi
    rsi = v5643;

    // 0x14131b60b: shr rsi, 0x20
    rsi = t50;

    // 0x14131b60f: shr rsi, cl
    rsi = t51;

    // 0x14131b619: xor rsi, rdi
    rsi = t52;

    // 0x14131b61c: imul rsi, rdx
    rsi = t53;

    // 0x14131b620: xor rsi, rax
    rsi = t54;

    // 0x14131b623: sub rsi, r10
    rsi = v5701;

    // 0x14131b62d: sub rsi, rbx
    rsi = v5708;

    // 0x14131b63a: add r9, rsi
    r9 = t55;

    // 0x14131b647: mov rdi, r11
    rdi = v5628;

    // 0x14131b64a: xor rdi, rdx
    rdi = v5745;

    // 0x14131b651: mov rcx, rdi
    rcx = v5756;

    // 0x14131b658: mov rax, rdi
    rax = v5756;

    // 0x14131b66e: add rcx, r10
    rcx = v5570;

    // 0x14131b67b: sub rsi, rcx
    rsi = v5810;

    // 0x14131b68f: mov r10, r11
    r10 = v5628;

    // 0x14131b692: xor r10, rdx
    r10 = v5831;

    // 0x14131b699: mov rcx, r10
    rcx = v5842;

    // 0x14131b6a0: mov rdi, r10
    rdi = v5842;

    // 0x14131b6cb: mov r8, r11
    r8 = v5628;

    // 0x14131b6ce: xor r8, rdi
    r8 = v5898;

    // 0x14131b6d5: mov rcx, r8
    rcx = v5909;

    // 0x14131b6dc: mov r10, r8
    r10 = v5909;

    // 0x14131b700: mov r12, qword ptr [rbp - 0x40]
    r12 = v3647;

    // 0x14131b723: mov r8, r11
    r8 = v5628;

    // 0x14131b726: xor r8, rdi
    r8 = v6002;

    // 0x14131b72d: mov rcx, r8
    rcx = v6013;

    // 0x14131b734: mov r10, r8
    r10 = v6013;

    // 0x14131b748: mov r13, qword ptr [rbp - 0x20]
    r13 = v3843;

    // 0x14131b74c: mov r15, qword ptr [rbp - 0x48]
    r15 = v4253;

    // 0x14131b77c: mov r10, rdi
    r10 = v6100;

    // 0x14131b78d: mov r8, r11
    r8 = v5628;

    // 0x14131b790: xor r8, rdx
    r8 = v6120;

    // 0x14131b797: mov rcx, r8
    rcx = v6131;

    // 0x14131b79e: mov rdi, r8
    rdi = v6131;

    // 0x14131b7b6: mov rax, rdi
    rax = v6171;

    // 0x14131b7b9: sub rax, qword ptr [rbp - 0x98]
    rax = v6189;

    // 0x14131b7c0: sub rax, rbx
    rax = v6191;

    // 0x14131b7c3: sub rax, r9
    rax = v6199;

    // 0x14131b7c6: sub rax, rsi
    rax = v6207;

    // 0x14131b7d6: mov rax, qword ptr [rbp - 0xa8]
    rax = v4958;

    // 0x14131b7dd: add rax, qword ptr [rbp - 0x90]
    rax = v4642;

    // 0x14131b7e4: add rax, qword ptr [rbp - 0xb0]
    rax = v6235;

    // 0x14131b7eb: add rax, qword ptr [rbp - 0xa0]
    rax = v6243;

    // 0x14131b7f2: add rax, qword ptr [rbp - 8]
    rax = v6251;

    // 0x14131b7f6: add rax, rsi
    rax = v6259;

    // 0x14131b7f9: mov rdx, rax
    rdx = v6267;

    // 0x14131b80d: add rax, rcx
    rax = v6279;

    // 0x14131b814: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4278;

    // 0x14131b81b: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5092;

    // 0x14131b82d: mov r9, qword ptr [rbp - 0xc0]
    r9 = v4655;

    // 0x14131b834: imul rax, r9
    rax = t56;

    // 0x14131b838: add r14, rcx
    r14 = v6310;

    // 0x14131b83b: sub rax, r14
    rax = t57;

    // 0x14131b843: add rax, r14
    rax = v6334;

    // 0x14131b853: add rcx, rcx
    rcx = v6364;

    // 0x14131b860: add rsi, r11
    rsi = v6379;

    // 0x14131b863: mov r8, rsi
    r8 = v6381;

    // 0x14131b866: sub rsi, rcx
    rsi = v6381;

    // 0x14131b869: mov r15, qword ptr [rbp - 0x38]
    r15 = v5672;

    // 0x14131b86d: mov r12, r15
    r12 = v6399;

    // 0x14131b870: mov r13, qword ptr [rbp - 0x30]
    r13 = v5572;

    // 0x14131b874: or r12, r13
    r12 = v6403;

    // 0x14131b877: mov rcx, r9
    rcx = v6328;

    // 0x14131b87a: sub rcx, rax
    rcx = t58;

    // 0x14131b87d: mov rdx, rcx
    rdx = v6414;

    // 0x14131b88e: mov r10, r11
    r10 = v5628;

    // 0x14131b897: mov rbx, r11
    rbx = v5628;

    // 0x14131b89e: mov r14, r11
    r14 = v5628;

    // 0x14131b8cb: sub rsi, rdx
    rsi = v6533;

    // 0x14131b8ce: sub rcx, rdx
    rcx = v6414;

    // 0x14131b8d1: add rdx, rax
    rdx = v6354;

    // 0x14131b8d4: mov rax, qword ptr [rbp - 0x28]
    rax = v5976;

    // 0x14131b8dc: sub rcx, rsi
    rcx = v6549;

    // 0x14131b8df: add rdx, rsi
    rdx = v6557;

    // 0x14131b8e2: mov r8, qword ptr [rbp - 0x20]
    r8 = v6100;

    // 0x14131b8ea: add rdx, rcx
    rdx = v6579;

    // 0x14131b8f1: mov rsi, qword ptr [rbp - 0x50]
    rsi = v4668;

    // 0x14131b8f5: sub r11, rsi
    r11 = t59;

    // 0x14131b906: imul r9, rsi
    r9 = t60;

    // 0x14131b90a: mov rdi, rsi
    rdi = v6612;

    // 0x14131b90d: sub r9, r11
    r9 = v6628;

    // 0x14131b910: mov r14, qword ptr [rbp - 0x18]
    r14 = v5114;

    // 0x14131b918: add r9, r11
    r9 = v6622;

    // 0x14131b91b: add rdi, r9
    rdi = v6632;

    // 0x14131b91e: mov rcx, rax
    rcx = v6565;

    // 0x14131b921: mov rdx, rax
    rdx = v6565;

    // 0x14131b924: or rcx, r13
    rcx = v6403;

    // 0x14131b927: or rcx, r15
    rcx = v6399;

    // 0x14131b92a: mov rsi, r8
    rsi = v6587;

    // 0x14131b92d: or rsi, rcx
    rsi = v6675;

    // 0x14131b93b: add r9, rdi
    r9 = v6656;

    // 0x14131b93e: mov rsi, qword ptr [rbp - 0x120]
    rsi = v2967;

    // 0x14131b945: or rsi, qword ptr [rbp - 0x118]
    rsi = v3065;

    // 0x14131b94c: mov rax, qword ptr [rbp - 0x68]
    rax = v3169;

    // 0x14131b950: or rax, rsi
    rax = v6724;

    // 0x14131b953: mov r11, qword ptr [rbp - 0x110]
    r11 = v3265;

    // 0x14131b95a: or r11, rcx
    r11 = v6740;

    // 0x14131b95d: or rax, r11
    rax = v6742;

    // 0x14131b960: mov rdi, r8
    rdi = v6587;

    // 0x14131b963: or rax, r8
    rax = v6749;

    // 0x14131b974: imul rsi, rax
    rsi = v6776;

    // 0x14131b985: imul r10, qword ptr [rbp - 0x78]
    r10 = v4278;

    // 0x14131b994: mov r15, qword ptr [rbp - 0x60]
    r15 = v2796;

    // 0x14131b99b: mov rax, qword ptr [rbp - 0xe0]
    rax = v4683;

    // 0x14131b9a2: sub rax, rsi
    rax = t61;

    // 0x14131b9af: add r8, rax
    r8 = t62;

    // 0x14131b9b4: mov rax, qword ptr [rbp - 0xc8]
    rax = v5056;

    // 0x14131b9c5: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4985;

    // 0x14131b9ce: mov rax, r14
    rax = v6642;

    // 0x14131b9d1: or r11, r14
    r11 = v6742;

    // 0x14131b9d4: or r11, rcx
    r11 = v6856;

    // 0x14131b9d7: or r11, rdi
    r11 = v6863;

    // 0x14131b9da: mov r13, rdi
    r13 = v6756;

    // 0x14131b9dd: imul r11, r8
    r11 = v6819;

    // 0x14131b9e1: mov r8, r11
    r8 = v6879;

    // 0x14131b9f1: add r11, r8
    r11 = t63;

    // 0x14131b9f4: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v4121;

    // 0x14131b9fb: mov rsi, rdi
    rsi = v6903;

    // 0x14131ba22: add r8, rdi
    r8 = v6903;

    // 0x14131ba28: or r12, rax
    r12 = v6854;

    // 0x14131ba2b: or r12, qword ptr [rbp - 0x10]
    r12 = v5092;

    // 0x14131ba2f: mov rax, qword ptr [rbp - 0x70]
    rax = v2792;

    // 0x14131ba33: lea rbx, [r14 + rax]
    rbx = v6931;

    // 0x14131ba4b: sub rcx, rbx
    rcx = v6970;

    // 0x14131ba69: add rsi, r14
    rsi = v6931;

    // 0x14131ba6c: add r8, rbx
    r8 = v6923;

    // 0x14131ba6f: sub rsi, rbx
    rsi = v7002;

    // 0x14131ba76: add r8, r15
    r8 = v7010;

    // 0x14131ba79: sub rsi, r15
    rsi = v7018;

    // 0x14131ba80: add rsi, r8
    rsi = v7030;

    // 0x14131ba8d: mov r14, rax
    r14 = v6953;

    // 0x14131ba90: xor r14, r8
    r14 = v7058;

    // 0x14131ba97: mov rcx, r14
    rcx = v7069;

    // 0x14131ba9e: mov rbx, r14
    rbx = v7069;

    // 0x14131bab5: xor rax, r14
    rax = v7105;

    // 0x14131babc: mov rcx, rax
    rcx = v7114;

    // 0x14131bac3: mov r15, rax
    r15 = v7114;

    // 0x14131bafb: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v4696;

    // 0x14131bb02: mov r15d, edi
    r15 = t64;

    // 0x14131bb05: and r15d, r14d
    r15 = t65;

    // 0x14131bb08: lea r8d, [rcx + rdi]
    r8 = t66;

    // 0x14131bb0c: and r8d, r14d
    r8 = t67;

    // 0x14131bb0f: mov rax, rdi
    rax = v7186;

    // 0x14131bb12: shr rax, 0x1d
    rax = t68;

    // 0x14131bb16: mov r13d, eax
    r13 = t69;

    // 0x14131bb19: and r13d, r14d
    r13 = t70;

    // 0x14131bb1c: mov r12, rcx
    r12 = v7176;

    // 0x14131bb28: seta bl
    rbx = t71;

    // 0x14131bb2b: add r12d, ebx
    r12 = t72;

    // 0x14131bb2e: add eax, r12d
    rax = t73;

    // 0x14131bb31: and r14d, eax
    r14 = t74;

    // 0x14131bb34: shl rax, 0x1d
    rax = t75;

    // 0x14131bb38: or r8, rax
    r8 = t76;

    // 0x14131bb3b: mov rax, rdi
    rax = v7186;

    // 0x14131bb3e: shr rax, 0x3a
    rax = t77;

    // 0x14131bb46: add cl, al
    rcx = t78;

    // 0x14131bb4b: mov r14, qword ptr [rbp - 0x80]
    r14 = v2673;

    // 0x14131bb4f: mov r15, qword ptr [rbp - 8]
    r15 = v6291;

    // 0x14131bb56: mov rax, qword ptr [rbp - 0x40]
    rax = v6593;

    // 0x14131bb6d: seta al
    rax = t79;

    // 0x14131bb7e: sete dl
    rdx = t80;

    // 0x14131bb81: and bl, dl
    rbx = t81;

    // 0x14131bb83: or bl, al
    rbx = t82;

    // 0x14131bb85: add bl, cl
    rbx = t83;

    // 0x14131bb91: and rax, r8
    rax = t84;

    // 0x14131bb94: movzx ecx, bl
    rcx = t85;

    // 0x14131bb97: shl rcx, 0x3a
    rcx = t86;

    // 0x14131bb9b: or rax, rcx
    rax = t87;

    // 0x14131bba8: imul rcx, rax
    rcx = t88;

    // 0x14131bbb6: imul rdx, rax
    rdx = t89;

    // 0x14131bbba: add rdx, rdi
    rdx = t90;

    // 0x14131bbbd: imul rdx, qword ptr [rbp - 0x68]
    rdx = v7472;

    // 0x14131bbc2: add rdx, rcx
    rdx = t91;

    // 0x14131bbd6: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4709;

    // 0x14131bbe1: mov rbx, qword ptr [rbp - 0x20]
    rbx = v6100;

    // 0x14131bbe9: add rax, rcx
    rax = v7505;

    // 0x14131bbfd: mov r9, qword ptr [rbp - 0x60]
    r9 = v2796;

    // 0x14131bc0e: mov r8, qword ptr [rbp - 0x128]
    r8 = v3501;

    // 0x14131bc36: mov r11, qword ptr [rbp - 0x88]
    r11 = v4798;

    // 0x14131bc41: add rcx, rax
    rcx = v7540;

    // 0x14131bc57: mov r12, qword ptr [rbp - 0x10]
    r12 = v5092;

    // 0x14131bc69: mov r10, qword ptr [rbp - 0x100]
    r10 = v4722;

    // 0x14131bc70: imul rsi, r10
    rsi = t92;

    // 0x14131bc81: add rsi, rax
    rsi = t93;

    // 0x14131bc84: sub rsi, rdx
    rsi = v7646;

    // 0x14131bc87: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5114;

    // 0x14131bc8f: lea r8, [rax + r10]
    r8 = t94;

    // 0x14131bc93: sub r8, rdx
    r8 = v7668;

    // 0x14131bc96: sub r8, rsi
    r8 = v7670;

    // 0x14131bca8: imul r9, r10
    r9 = t95;

    // 0x14131bcac: add r9, rax
    r9 = t96;

    // 0x14131bcaf: sub r9, rdx
    r9 = v7696;

    // 0x14131bcb2: add rcx, rdx
    rcx = v7614;

    // 0x14131bcb5: sub r9, rsi
    r9 = v7704;

    // 0x14131bcb8: add rcx, rsi
    rcx = v7712;

    // 0x14131bcbb: sub r9, r8
    r9 = v7720;

    // 0x14131bcbe: add rcx, r8
    rcx = v7728;

    // 0x14131bcd2: add rax, r9
    rax = v7754;

    // 0x14131bcdc: mov rsi, qword ptr [rbp - 0x108]
    rsi = v4523;

    // 0x14131bce3: mov r8, qword ptr [rbp - 0x90]
    r8 = v4642;

    // 0x14131bcff: mov r10, rdi
    r10 = v7662;

    // 0x14131bd02: add rsi, rcx
    rsi = v7785;

    // 0x14131bd12: mov rdi, qword ptr [rbp - 0x48]
    rdi = v6171;

    // 0x14131bd19: mov r9, qword ptr [rbp - 0x30]
    r9 = v5572;

    // 0x14131bd21: sub rdi, rdx
    rdi = v7827;

    // 0x14131bd31: add rcx, rax
    rcx = v7789;

    // 0x14131bd34: add rcx, rdx
    rcx = v7859;

    // 0x14131bd48: add rax, rsi
    rax = v7877;

    // 0x14131bdb2: add rcx, rdx
    rcx = v7975;

    // 0x14131bdb9: sub rdx, rcx
    rdx = v7971;

    // 0x14131bdc6: add rsi, rdx
    rsi = v7997;

    // 0x14131bdcd: sub rdx, rsi
    rdx = v7989;

    // 0x14131bdda: add r8, rdx
    r8 = v8019;

    // 0x14131bde1: sub rdx, r8
    rdx = v8011;

    // 0x14131bde4: mov rdi, qword ptr [rbp - 0x38]
    rdi = v5672;

    // 0x14131bdec: sub rdx, rdi
    rdx = v8033;

    // 0x14131bdef: mov r10, rdi
    r10 = v8043;

    // 0x14131bdfc: add rdi, rdx
    rdi = v8057;

    // 0x14131be04: sub rdx, rdi
    rdx = v8047;

    // 0x14131be11: add r9, rdx
    r9 = v8079;

    // 0x14131be18: add rax, qword ptr [rbp - 0x130]
    rax = v4160;

    // 0x14131be1f: add rax, rcx
    rax = v8093;

    // 0x14131be22: add rax, rsi
    rax = v8101;

    // 0x14131be25: add rax, r8
    rax = v8109;

    // 0x14131be28: add rax, r10
    rax = v8117;

    // 0x14131be2b: add rax, rdi
    rax = v8125;

    // 0x14131be2e: add rax, r9
    rax = v8133;

    // 0x14131be41: mov r12, r14
    r12 = v7328;

    // 0x14131be4b: pop rbp
    rbp = v2057;

    // 0x14046f09c: mov rsp, r12
    rsp = v8167;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7343;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6714;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6792;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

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
    r9 = v6895;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7050;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7484;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7517;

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
    rdx = v7766;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14046f0ac: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t97;
    *(uint8_t*)0x7fff001fee4e = t98;
    *(uint8_t*)0x7fff001fee4d = t99;
    *(uint8_t*)0x7fff001fee4c = t100;
    *(uint8_t*)0x7fff001fee4b = t101;
    *(uint8_t*)0x7fff001fee4a = t102;
    *(uint8_t*)0x7fff001fee49 = t103;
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
    *(uint8_t*)0x7fff001fee77 = t104;
    *(uint8_t*)0x7fff001fee76 = t105;
    *(uint8_t*)0x7fff001fee75 = t106;
    *(uint8_t*)0x7fff001fee74 = t107;
    *(uint8_t*)0x7fff001fee73 = t108;
    *(uint8_t*)0x7fff001fee72 = t109;
    *(uint8_t*)0x7fff001fee71 = t110;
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
    *(uint8_t*)0x7fff001fee97 = t111;
    *(uint8_t*)0x7fff001fee96 = t112;
    *(uint8_t*)0x7fff001fee95 = t113;
    *(uint8_t*)0x7fff001fee94 = t114;
    *(uint8_t*)0x7fff001fee93 = t115;
    *(uint8_t*)0x7fff001fee92 = t116;
    *(uint8_t*)0x7fff001fee91 = t117;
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
    *(uint8_t*)0x7fff001feecf = t118;
    *(uint8_t*)0x7fff001feece = t119;
    *(uint8_t*)0x7fff001feecd = t120;
    *(uint8_t*)0x7fff001feecc = t121;
    *(uint8_t*)0x7fff001feecb = t122;
    *(uint8_t*)0x7fff001feeca = t123;
    *(uint8_t*)0x7fff001feec9 = t124;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t125;
    *(uint8_t*)0x7fff001fee26 = t126;
    *(uint8_t*)0x7fff001fee25 = t127;
    *(uint8_t*)0x7fff001fee24 = t128;
    *(uint8_t*)0x7fff001fee23 = t129;
    *(uint8_t*)0x7fff001fee22 = t130;
    *(uint8_t*)0x7fff001fee21 = t131;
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
    *(uint8_t*)0x7fff001fef2f = t132;
    *(uint8_t*)0x7fff001fef2e = t133;
    *(uint8_t*)0x7fff001fef2d = t134;
    *(uint8_t*)0x7fff001fef2c = t135;
    *(uint8_t*)0x7fff001fef2b = t136;
    *(uint8_t*)0x7fff001fef2a = t137;
    *(uint8_t*)0x7fff001fef29 = t138;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t139;
    *(uint8_t*)0x7fff001fef3e = t140;
    *(uint8_t*)0x7fff001fef3d = t141;
    *(uint8_t*)0x7fff001fef3c = t142;
    *(uint8_t*)0x7fff001fef3b = t143;
    *(uint8_t*)0x7fff001fef3a = t144;
    *(uint8_t*)0x7fff001fef39 = t145;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t146;
    *(uint8_t*)0x7fff001fef46 = t147;
    *(uint8_t*)0x7fff001fef45 = t148;
    *(uint8_t*)0x7fff001fef44 = t149;
    *(uint8_t*)0x7fff001fef43 = t150;
    *(uint8_t*)0x7fff001fef42 = t151;
    *(uint8_t*)0x7fff001fef41 = t152;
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
    *(uint8_t*)0x7fff001fef67 = t153;
    *(uint8_t*)0x7fff001fef66 = t154;
    *(uint8_t*)0x7fff001fef65 = t155;
    *(uint8_t*)0x7fff001fef64 = t156;
    *(uint8_t*)0x7fff001fef63 = t157;
    *(uint8_t*)0x7fff001fef62 = t158;
    *(uint8_t*)0x7fff001fef61 = t159;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t160;
    *(uint8_t*)0x7fff001fef96 = t161;
    *(uint8_t*)0x7fff001fef95 = t162;
    *(uint8_t*)0x7fff001fef94 = t163;
    *(uint8_t*)0x7fff001fef93 = t164;
    *(uint8_t*)0x7fff001fef92 = t165;
    *(uint8_t*)0x7fff001fef91 = t166;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t167;
    *(uint8_t*)0x7fff001fef9e = t168;
    *(uint8_t*)0x7fff001fef9d = t169;
    *(uint8_t*)0x7fff001fef9c = t170;
    *(uint8_t*)0x7fff001fef9b = t171;
    *(uint8_t*)0x7fff001fef9a = t172;
    *(uint8_t*)0x7fff001fef99 = t173;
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
    *(uint8_t*)0x7fff001fefb7 = t174;
    *(uint8_t*)0x7fff001fefb6 = t175;
    *(uint8_t*)0x7fff001fefb5 = t176;
    *(uint8_t*)0x7fff001fefb4 = t177;
    *(uint8_t*)0x7fff001fefb3 = t178;
    *(uint8_t*)0x7fff001fefb2 = t179;
    *(uint8_t*)0x7fff001fefb1 = t180;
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

    // 0x14039c4ab: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14273378d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14273379e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14131ac92: push rbp
    *(uint8_t*)0x7fff001fee37 = t153;
    *(uint8_t*)0x7fff001fee36 = t154;
    *(uint8_t*)0x7fff001fee35 = t155;
    *(uint8_t*)0x7fff001fee34 = t156;
    *(uint8_t*)0x7fff001fee33 = t157;
    *(uint8_t*)0x7fff001fee32 = t158;
    *(uint8_t*)0x7fff001fee31 = t159;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14131acb5: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v2673;

    // 0x14131ad51: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v2967;

    // 0x14131ad87: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v2929;

    // 0x14131ad9f: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3065;

    // 0x14131adea: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14131adf1: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v3169;

    // 0x14131ae13: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x740747d320c9d282;

    // 0x14131ae27: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xf0d09a58c454153c;

    // 0x14131ae2e: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v3235;

    // 0x14131ae3f: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xf0d09a58c454153b;

    // 0x14131ae46: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3265;

    // 0x14131ae69: mov qword ptr [rbp - 8], r14
    *(uint64_t*)0x7fff001fee28 = v3216;

    // 0x14131ae74: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t181;
    *(uint8_t*)0x7fff001fee26 = t182;
    *(uint8_t*)0x7fff001fee25 = t183;
    *(uint8_t*)0x7fff001fee24 = t184;
    *(uint8_t*)0x7fff001fee23 = t185;
    *(uint8_t*)0x7fff001fee22 = t186;
    *(uint8_t*)0x7fff001fee21 = t187;
    *(uint64_t*)0x7fff001fee20 = v3344;

    // 0x14131aef6: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3515;

    // 0x14131af1c: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v3475;

    // 0x14131af31: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xf0;
    *(uint64_t*)0x7fff001fed08 = v3501;

    // 0x14131af3b: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3611;

    // 0x14131af4c: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x35ce4cc3c76b17ec;

    // 0x14131b004: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v3843;

    // 0x14131b03a: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v2792;

    // 0x14131b057: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3946;

    // 0x14131b061: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v3647;

    // 0x14131b0b0: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14131b0b9: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14131b0d5: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0x11;
    *(uint8_t*)0x7fff001fedd6 = 0xd9;
    *(uint8_t*)0x7fff001fedd5 = 0x86;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0xcd;
    *(uint8_t*)0x7fff001fedd2 = 0x37;
    *(uint8_t*)0x7fff001fedd1 = 0x70;
    *(uint64_t*)0x7fff001fedd0 = v2796;

    // 0x14131b0f4: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x40;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x3d;
    *(uint64_t*)0x7fff001fed00 = v4160;

    // 0x14131b0fe: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x88;
    *(uint8_t*)0x7fff001fed46 = 0xfe;
    *(uint8_t*)0x7fff001fed45 = 0x3a;
    *(uint8_t*)0x7fff001fed44 = 0x78;
    *(uint8_t*)0x7fff001fed43 = 0x2c;
    *(uint8_t*)0x7fff001fed42 = 0xac;
    *(uint8_t*)0x7fff001fed41 = 0xb7;
    *(uint64_t*)0x7fff001fed40 = v4121;

    // 0x14131b139: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v4253;

    // 0x14131b1d8: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x60;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x4;
    *(uint64_t*)0x7fff001fedb8 = v4278;

    // 0x14131b21b: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0x40;
    *(uint8_t*)0x7fff001fed2e = 0x89;
    *(uint8_t*)0x7fff001fed2d = 0xe2;
    *(uint8_t*)0x7fff001fed2c = 0x69;
    *(uint8_t*)0x7fff001fed2b = 0x2d;
    *(uint8_t*)0x7fff001fed2a = 0xbc;
    *(uint8_t*)0x7fff001fed29 = 0xe0;
    *(uint64_t*)0x7fff001fed28 = v4523;

    // 0x14131b272: cmp r8, rax
    *(bytes<0>*)<sym> = 0xf171c1dfdee5643c;

    // 0x14131b278: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x3b;
    *(uint8_t*)0x7fff001feda6 = 0xb9;
    *(uint8_t*)0x7fff001feda5 = 0x63;
    *(uint8_t*)0x7fff001feda4 = 0x6e;
    *(uint8_t*)0x7fff001feda3 = 0xa4;
    *(uint8_t*)0x7fff001feda2 = 0x89;
    *(uint8_t*)0x7fff001feda1 = 0x1;
    *(uint64_t*)0x7fff001feda0 = v4642;

    // 0x14131b283: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t188;
    *(uint8_t*)0x7fff001fed76 = t189;
    *(uint8_t*)0x7fff001fed75 = t190;
    *(uint8_t*)0x7fff001fed74 = t191;
    *(uint8_t*)0x7fff001fed73 = t192;
    *(uint8_t*)0x7fff001fed72 = t193;
    *(uint8_t*)0x7fff001fed71 = t194;
    *(uint64_t*)0x7fff001fed70 = v4655;

    // 0x14131b28e: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t195;
    *(uint8_t*)0x7fff001fede6 = t196;
    *(uint8_t*)0x7fff001fede5 = t197;
    *(uint8_t*)0x7fff001fede4 = t198;
    *(uint8_t*)0x7fff001fede3 = t199;
    *(uint8_t*)0x7fff001fede2 = t200;
    *(uint8_t*)0x7fff001fede1 = t201;
    *(uint64_t*)0x7fff001fede0 = v4668;

    // 0x14131b2a0: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t202;
    *(uint8_t*)0x7fff001fed56 = t203;
    *(uint8_t*)0x7fff001fed55 = t204;
    *(uint8_t*)0x7fff001fed54 = t205;
    *(uint8_t*)0x7fff001fed53 = t206;
    *(uint8_t*)0x7fff001fed52 = t207;
    *(uint8_t*)0x7fff001fed51 = t208;
    *(uint64_t*)0x7fff001fed50 = v4683;

    // 0x14131b2ae: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t209;
    *(uint8_t*)0x7fff001fed4e = t210;
    *(uint8_t*)0x7fff001fed4d = t211;
    *(uint8_t*)0x7fff001fed4c = t212;
    *(uint8_t*)0x7fff001fed4b = t213;
    *(uint8_t*)0x7fff001fed4a = t214;
    *(uint8_t*)0x7fff001fed49 = t215;
    *(uint64_t*)0x7fff001fed48 = v4696;

    // 0x14131b2bc: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4709;

    // 0x14131b2ca: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t216;
    *(uint8_t*)0x7fff001fed36 = t217;
    *(uint8_t*)0x7fff001fed35 = t218;
    *(uint8_t*)0x7fff001fed34 = t219;
    *(uint8_t*)0x7fff001fed33 = t220;
    *(uint8_t*)0x7fff001fed32 = t221;
    *(uint8_t*)0x7fff001fed31 = t222;
    *(uint64_t*)0x7fff001fed30 = v4722;

    // 0x14131b318: mov qword ptr [rcx + r13], rax
    *(uint64_t*)0x7fff001fecf0 = v4739;

    // 0x14131b31f: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4798;

    // 0x14131b391: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0xc1;
    *(uint8_t*)0x7fff001fed66 = 0x20;
    *(uint8_t*)0x7fff001fed65 = 0xcb;
    *(uint8_t*)0x7fff001fed64 = 0x54;
    *(uint8_t*)0x7fff001fed63 = 0x92;
    *(uint8_t*)0x7fff001fed62 = 0x35;
    *(uint8_t*)0x7fff001fed61 = 0x6f;
    *(uint64_t*)0x7fff001fed60 = v4927;

    // 0x14131b3b8: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4985;

    // 0x14131b3f8: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x1d;
    *(uint8_t*)0x7fff001fed6e = 0x26;
    *(uint8_t*)0x7fff001fed6d = 0x9b;
    *(uint8_t*)0x7fff001fed6c = 0x14;
    *(uint8_t*)0x7fff001fed6b = 0x2c;
    *(uint8_t*)0x7fff001fed6a = 0x55;
    *(uint8_t*)0x7fff001fed69 = 0x43;
    *(uint64_t*)0x7fff001fed68 = v5056;

    // 0x14131b413: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5092;

    // 0x14131b41e: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5114;

    // 0x14131b456: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x74;
    *(uint8_t*)0x7fff001fedde = 0x3c;
    *(uint8_t*)0x7fff001feddd = 0x5;
    *(uint8_t*)0x7fff001feddc = 0xca;
    *(uint8_t*)0x7fff001feddb = 0x59;
    *(uint8_t*)0x7fff001fedda = 0x91;
    *(uint8_t*)0x7fff001fedd9 = 0x1e;
    *(uint64_t*)0x7fff001fedd8 = v5185;

    // 0x14131b464: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4958;

    // 0x14131b472: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5224;

    // 0x14131b57a: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5522;

    // 0x14131b5a9: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5572;

    // 0x14131b5d6: mov qword ptr [rcx + rdx], r11
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v5134;

    // 0x14131b615: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5672;

    // 0x14131b626: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5570;

    // 0x14131b66a: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v5789;

    // 0x14131b70b: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5976;

    // 0x14131b750: mov qword ptr [rcx + r13], r15
    *(uint8_t*)0x7fff001ff00f = 0x88;
    *(uint8_t*)0x7fff001ff00e = 0xfe;
    *(uint8_t*)0x7fff001ff00d = 0x3a;
    *(uint8_t*)0x7fff001ff00c = 0x78;
    *(uint8_t*)0x7fff001ff00b = 0x2c;
    *(uint8_t*)0x7fff001ff00a = 0xac;
    *(uint8_t*)0x7fff001ff009 = 0xb7;
    *(uint64_t*)0x7fff001ff008 = v6046;

    // 0x14131b76b: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xdd5d99d42a454f0d;

    // 0x14131b77f: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6100;

    // 0x14131b7b2: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x33;
    *(uint8_t*)0x7fff001fedee = 0xc2;
    *(uint8_t*)0x7fff001feded = 0x26;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x7e;
    *(uint8_t*)0x7fff001fedea = 0xd3;
    *(uint8_t*)0x7fff001fede9 = 0xf;
    *(uint64_t*)0x7fff001fede8 = v6171;

    // 0x14131b810: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0xa3;
    *(uint8_t*)0x7fff001fee2e = 0xc6;
    *(uint8_t*)0x7fff001fee2d = 0xc8;
    *(uint8_t*)0x7fff001fee2c = 0x81;
    *(uint8_t*)0x7fff001fee2b = 0xb;
    *(uint8_t*)0x7fff001fee2a = 0x6b;
    *(uint8_t*)0x7fff001fee29 = 0x3a;
    *(uint64_t*)0x7fff001fee28 = v6291;

    // 0x14131b8ac: cmp r8, r10
    *(bytes<0>*)<sym> = v6439;

    // 0x14131b8b5: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14131b8ed: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x60;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x4;
    *(uint64_t*)0x7fff001fedf0 = v6593;

    // 0x14131b930: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6675;

    // 0x14131b966: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6758;

    // 0x14131bb02: mov r15d, edi
    *(bytes<0>*)<sym> = t223;

    // 0x14131bb05: and r15d, r14d
    *(bytes<0>*)<sym> = t224;

    // 0x14131bb08: lea r8d, [rcx + rdi]
    *(bytes<0>*)<sym> = t225;

    // 0x14131bb0c: and r8d, r14d
    *(bytes<0>*)<sym> = t226;

    // 0x14131bb16: mov r13d, eax
    *(bytes<0>*)<sym> = t227;

    // 0x14131bb19: and r13d, r14d
    *(bytes<0>*)<sym> = t228;

    // 0x14131bb25: cmp r15d, r8d
    *(bytes<0>*)<sym> = t229;

    // 0x14131bb2b: add r12d, ebx
    *(bytes<0>*)<sym> = t230;

    // 0x14131bb2e: add eax, r12d
    *(bytes<0>*)<sym> = t231;

    // 0x14131bb31: and r14d, eax
    *(bytes<0>*)<sym> = t232;

    // 0x14131bb48: cmp r13d, r14d
    *(bytes<0>*)<sym> = t233;

    // 0x14131bb53: mov qword ptr [r14], r15
    *(uint8_t*)0x7fff001fee47 = 0xa3;
    *(uint8_t*)0x7fff001fee46 = 0xc6;
    *(uint8_t*)0x7fff001fee45 = 0xc8;
    *(uint8_t*)0x7fff001fee44 = 0x81;
    *(uint8_t*)0x7fff001fee43 = 0xb;
    *(uint8_t*)0x7fff001fee42 = 0x6b;
    *(uint8_t*)0x7fff001fee41 = 0x3a;
    *(uint64_t*)0x7fff001fee40 = v7330;

    // 0x14131bb5a: mov qword ptr [r14 + 8], rax
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x60;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x4;
    *(uint64_t*)0x7fff001fee48 = v7343;

    // 0x14131bb5e: mov qword ptr [r14 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t234;
    *(uint8_t*)0x7fff001fee76 = t235;
    *(uint8_t*)0x7fff001fee75 = t236;
    *(uint8_t*)0x7fff001fee74 = t237;
    *(uint8_t*)0x7fff001fee73 = t238;
    *(uint8_t*)0x7fff001fee72 = t239;
    *(uint8_t*)0x7fff001fee71 = t240;
    *(uint64_t*)0x7fff001fee70 = v6714;

    // 0x14131bb62: mov qword ptr [r14 + 0x48], r10
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v6792;

    // 0x14131bb66: mov qword ptr [r14 + 0xe8], r11
    *(uint8_t*)0x7fff001fef2f = t241;
    *(uint8_t*)0x7fff001fef2e = t242;
    *(uint8_t*)0x7fff001fef2d = t243;
    *(uint8_t*)0x7fff001fef2c = t244;
    *(uint8_t*)0x7fff001fef2b = t245;
    *(uint8_t*)0x7fff001fef2a = t246;
    *(uint8_t*)0x7fff001fef29 = t247;
    *(uint64_t*)0x7fff001fef28 = v6895;

    // 0x14131bb70: mov qword ptr [r14 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x88;
    *(uint8_t*)0x7fff001fef36 = 0xfe;
    *(uint8_t*)0x7fff001fef35 = 0x3a;
    *(uint8_t*)0x7fff001fef34 = 0x78;
    *(uint8_t*)0x7fff001fef33 = 0x2c;
    *(uint8_t*)0x7fff001fef32 = 0xac;
    *(uint8_t*)0x7fff001fef31 = 0xb7;
    *(uint64_t*)0x7fff001fef30 = v7050;

    // 0x14131bb77: test r12d, 0x1fffffff
    *(bytes<0>*)<sym> = t248;

    // 0x14131bb94: movzx ecx, bl
    *(bytes<0>*)<sym> = t249;
    *(bytes<0>*)<sym> = t250;

    // 0x14131bbc5: mov qword ptr [r14 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t251;
    *(uint8_t*)0x7fff001fef66 = t252;
    *(uint8_t*)0x7fff001fef65 = t253;
    *(uint8_t*)0x7fff001fef64 = t254;
    *(uint8_t*)0x7fff001fef63 = t255;
    *(uint8_t*)0x7fff001fef62 = t256;
    *(uint8_t*)0x7fff001fef61 = t257;
    *(uint64_t*)0x7fff001fef60 = v7484;

    // 0x14131bbec: mov qword ptr [r14 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v7517;

    // 0x14131bcd5: mov qword ptr [r14 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x7f;
    *(uint8_t*)0x7fff001fefb4 = 0xff;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x1f;
    *(uint8_t*)0x7fff001fefb1 = 0xf0;
    *(uint64_t*)0x7fff001fefb0 = v7766;

    // 0x14131bd4b: mov qword ptr [r14 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xc;
    *(uint8_t*)0x7fff001fefde = 0xaa;
    *(uint8_t*)0x7fff001fefdd = 0x13;
    *(uint8_t*)0x7fff001fefdc = 0xf1;
    *(uint8_t*)0x7fff001fefdb = 0x10;
    *(uint8_t*)0x7fff001fefda = 0x7b;
    *(uint8_t*)0x7fff001fefd9 = 0x45;
    *(uint64_t*)0x7fff001fefd8 = v7889;

    // 0x14131bd5c: mov qword ptr [r14 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x1;
    *(uint8_t*)0x7fff001fefe6 = 0xd;
    *(uint8_t*)0x7fff001fefe5 = 0x82;
    *(uint8_t*)0x7fff001fefe4 = 0x87;
    *(uint8_t*)0x7fff001fefe3 = 0xf1;
    *(uint8_t*)0x7fff001fefe2 = 0x3e;
    *(uint8_t*)0x7fff001fefe1 = 0x16;
    *(uint64_t*)0x7fff001fefe0 = v7908;

    // 0x14131bd6d: mov qword ptr [r14 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0x96;
    *(uint8_t*)0x7fff001fefee = 0x3f;
    *(uint8_t*)0x7fff001fefed = 0xc3;
    *(uint8_t*)0x7fff001fefec = 0x85;
    *(uint8_t*)0x7fff001fefeb = 0xa0;
    *(uint8_t*)0x7fff001fefea = 0xd2;
    *(uint8_t*)0x7fff001fefe9 = 0xbf;
    *(uint64_t*)0x7fff001fefe8 = v7921;

    // 0x14131bd85: mov qword ptr [r14 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = 0x3c;
    *(uint8_t*)0x7fff001feff6 = 0x37;
    *(uint8_t*)0x7fff001feff5 = 0x39;
    *(uint8_t*)0x7fff001feff4 = 0x1;
    *(uint8_t*)0x7fff001feff3 = 0xc;
    *(uint8_t*)0x7fff001feff2 = 0xd8;
    *(uint8_t*)0x7fff001feff1 = 0xee;
    *(uint64_t*)0x7fff001feff0 = v7944;

    // 0x14046f09f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0xf0;
    *(uint64_t*)0x7fff001fee38 = 0x14046f0a4;

    // 0x14046f0ac: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0xf0;
    *(uint64_t*)0x7fff001feff8 = 0x14046f0b0;

    // 0x88fe3a782cacfc76: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = 0xe8;
```
