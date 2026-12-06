# Devirtualized pseudocode — chain bdll_1803cd57b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803cd57b` |
| seed | `0x62bec2d4acec0123` |
| insns_emulated | `809` |
| expected_insns | `717` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 723 |
| raw mem_writes | 951 |
| stmts after lifting | 1674 |
| constant-only writes before fold | 1145 |
| constant-only writes after fold  | 1145 |
| byte-stores coalesced | 90 |
| stmts killed by DCE | 514 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.03 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0x55002d43de4ff7a2
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v2815 - v2809)
    t2 = (v3156 - v2807)
    t3 = (v2813 - v2961)
    t4 = (v3695 - v3711)
    t5 = (v3726 + v3718)
    t6 = (v3711 + v3682)
    t7 = (v5098 ^ v5094)
    t8 = (v5100 * v5094)
    t9 = (v5111 >> 0x3c)
   t10 = (v5120 >> 0x20)
   t11 = (v5122 >> (zext<64>(extract<7:0>(v5113)) & 0x3f))
   t12 = (v5129 ^ v5107)
   t13 = (v5146 * v5094)
   t14 = (v5159 ^ v5157)
   t15 = (v5161 * v5157)
   t16 = (v5172 >> 0x3c)
   t17 = (v5181 >> 0x20)
   t18 = (v5183 >> (zext<64>(extract<7:0>(v5174)) & 0x3f))
   t19 = (v5190 ^ v5168)
   t20 = (v5197 * v5157)
   t21 = (v5153 ^ v5204)
   t22 = (v5215 ^ v5208)
   t23 = (v5226 ^ v5224)
   t24 = (v5228 * v5224)
   t25 = (v5239 >> 0x3c)
   t26 = (v5248 >> 0x20)
   t27 = (v5250 >> (zext<64>(extract<7:0>(v5241)) & 0x3f))
   t28 = (v5257 ^ v5235)
   t29 = (v5264 * v5224)
   t30 = (v5271 ^ v5204)
   t31 = (v5282 ^ v5275)
   t32 = (v5284 | v5217)
   t33 = concat(0xc52c6e, ((v5348 == 1) ? 0x1 : 0x0))
   t34 = (v5354 ^ v5352)
   t35 = (v5356 * v5352)
   t36 = (v5367 >> 0x3c)
   t37 = (v5376 >> 0x20)
   t38 = (v5378 >> (zext<64>(extract<7:0>(v5369)) & 0x3f))
   t39 = (v5385 ^ v5363)
   t40 = (v5399 * v5352)
   t41 = (v5406 ^ v5204)
   t42 = concat(0x0, ((v5432 == 1) ? 0x1 : 0x0))
   t43 = (v5446 ^ v5444)
   t44 = (v5448 * v5444)
   t45 = (v5459 >> 0x3c)
   t46 = (v5468 >> 0x20)
   t47 = (v5470 >> (zext<64>(extract<7:0>(v5461)) & 0x3f))
   t48 = (v5477 ^ v5455)
   t49 = (v5493 * v5444)
   t50 = (v5500 ^ v5204)
   t51 = (v5504 - v4637)
   t52 = (v5511 - v4863)
   t53 = (v5543 + v5535)
   t54 = (v5835 - v5833)
   t55 = (v5845 + v5833)
   t56 = (v5936 - v5849)
   t57 = (v5954 - v5849)
   t58 = (v5849 + v5946)
   t59 = (v5961 - v5946)
   t60 = (v5985 + v5977)
   t61 = (v6391 * v6389)
   t62 = (v6397 >> 0x20)
   t63 = (v6406 >> 0x3c)
   t64 = (v6399 >> (zext<64>(extract<7:0>(v6408)) & 0x3f))
   t65 = (v6415 ^ v6393)
   t66 = (v6422 * v6389)
   t67 = (v6429 ^ v6387)
   t68 = (v6440 * v6433)
   t69 = (v6446 ^ v6442)
   t70 = (v6433 * v6463)
   t71 = (v6469 ^ v6465)
   t72 = (v6488 * v6385)
   t73 = extract<127:64>((zext<?>(v6488) * 0xc92ab822))
   t74 = extract<63:0>(bvudiv(concat(v6491, v6490), 0x0))
   t75 = extract<63:0>(bvurem(concat(v6491, v6490), 0x0))
   t76 = extract<63:56>(v2059)
   t77 = extract<55:48>(v2059)
   t78 = extract<47:40>(v2059)
   t79 = extract<39:32>(v2059)
   t80 = extract<31:24>(v2059)
   t81 = extract<23:16>(v2059)
   t82 = extract<15:8>(v2059)
   t83 = extract<63:56>(v2050)
   t84 = extract<55:48>(v2050)
   t85 = extract<47:40>(v2050)
   t86 = extract<39:32>(v2050)
   t87 = extract<31:24>(v2050)
   t88 = extract<23:16>(v2050)
   t89 = extract<15:8>(v2050)
   t90 = extract<63:56>(v2056)
   t91 = extract<55:48>(v2056)
   t92 = extract<47:40>(v2056)
   t93 = extract<39:32>(v2056)
   t94 = extract<31:24>(v2056)
   t95 = extract<23:16>(v2056)
   t96 = extract<15:8>(v2056)
   t97 = extract<63:56>(v2048)
   t98 = extract<55:48>(v2048)
   t99 = extract<47:40>(v2048)
  t100 = extract<39:32>(v2048)
  t101 = extract<31:24>(v2048)
  t102 = extract<23:16>(v2048)
  t103 = extract<15:8>(v2048)
  t104 = extract<63:56>(v2049)
  t105 = extract<55:48>(v2049)
  t106 = extract<47:40>(v2049)
  t107 = extract<39:32>(v2049)
  t108 = extract<31:24>(v2049)
  t109 = extract<23:16>(v2049)
  t110 = extract<15:8>(v2049)
  t111 = extract<63:56>(v2055)
  t112 = extract<55:48>(v2055)
  t113 = extract<47:40>(v2055)
  t114 = extract<39:32>(v2055)
  t115 = extract<31:24>(v2055)
  t116 = extract<23:16>(v2055)
  t117 = extract<15:8>(v2055)
  t118 = extract<63:56>(v2054)
  t119 = extract<55:48>(v2054)
  t120 = extract<47:40>(v2054)
  t121 = extract<39:32>(v2054)
  t122 = extract<31:24>(v2054)
  t123 = extract<23:16>(v2054)
  t124 = extract<15:8>(v2054)
  t125 = extract<63:56>(v2051)
  t126 = extract<55:48>(v2051)
  t127 = extract<47:40>(v2051)
  t128 = extract<39:32>(v2051)
  t129 = extract<31:24>(v2051)
  t130 = extract<23:16>(v2051)
  t131 = extract<15:8>(v2051)
  t132 = extract<63:56>(v2247)
  t133 = extract<55:48>(v2247)
  t134 = extract<47:40>(v2247)
  t135 = extract<39:32>(v2247)
  t136 = extract<31:24>(v2247)
  t137 = extract<23:16>(v2247)
  t138 = extract<15:8>(v2247)
  t139 = extract<63:56>(v2058)
  t140 = extract<55:48>(v2058)
  t141 = extract<47:40>(v2058)
  t142 = extract<39:32>(v2058)
  t143 = extract<31:24>(v2058)
  t144 = extract<23:16>(v2058)
  t145 = extract<15:8>(v2058)
  t146 = extract<63:56>(v2053)
  t147 = extract<55:48>(v2053)
  t148 = extract<47:40>(v2053)
  t149 = extract<39:32>(v2053)
  t150 = extract<31:24>(v2053)
  t151 = extract<23:16>(v2053)
  t152 = extract<15:8>(v2053)
  t153 = extract<63:56>(v2057)
  t154 = extract<55:48>(v2057)
  t155 = extract<47:40>(v2057)
  t156 = extract<39:32>(v2057)
  t157 = extract<31:24>(v2057)
  t158 = extract<23:16>(v2057)
  t159 = extract<15:8>(v2057)
  t160 = extract<63:56>(v2844)
  t161 = extract<55:48>(v2844)
  t162 = extract<47:40>(v2844)
  t163 = extract<39:32>(v2844)
  t164 = extract<31:24>(v2844)
  t165 = extract<23:16>(v2844)
  t166 = extract<15:8>(v2844)
  t167 = extract<63:56>(v2933)
  t168 = extract<55:48>(v2933)
  t169 = extract<47:40>(v2933)
  t170 = extract<39:32>(v2933)
  t171 = extract<31:24>(v2933)
  t172 = extract<23:16>(v2933)
  t173 = extract<15:8>(v2933)
  t174 = extract<63:56>(v2946)
  t175 = extract<55:48>(v2946)
  t176 = extract<47:40>(v2946)
  t177 = extract<39:32>(v2946)
  t178 = extract<31:24>(v2946)
  t179 = extract<23:16>(v2946)
  t180 = extract<15:8>(v2946)
  t181 = extract<63:56>(v2961)
  t182 = extract<55:48>(v2961)
  t183 = extract<47:40>(v2961)
  t184 = extract<39:32>(v2961)
  t185 = extract<31:24>(v2961)
  t186 = extract<23:16>(v2961)
  t187 = extract<15:8>(v2961)
  t188 = extract<63:56>(v3748)
  t189 = extract<55:48>(v3748)
  t190 = extract<47:40>(v3748)
  t191 = extract<39:32>(v3748)
  t192 = extract<31:24>(v3748)
  t193 = extract<23:16>(v3748)
  t194 = extract<15:8>(v3748)
  t195 = (v5410 - v5417)
  t196 = extract<63:56>(v5724)
  t197 = extract<55:48>(v5724)
  t198 = extract<47:40>(v5724)
  t199 = extract<39:32>(v5724)
  t200 = extract<31:24>(v5724)
  t201 = extract<23:16>(v5724)
  t202 = extract<15:8>(v5724)
  t203 = extract<63:56>(v5999)
  t204 = extract<55:48>(v5999)
  t205 = extract<47:40>(v5999)
  t206 = extract<39:32>(v5999)
  t207 = extract<31:24>(v5999)
  t208 = extract<23:16>(v5999)
  t209 = extract<15:8>(v5999)
  t210 = extract<63:56>(v6313)
  t211 = extract<55:48>(v6313)
  t212 = extract<47:40>(v6313)
  t213 = extract<39:32>(v6313)
  t214 = extract<31:24>(v6313)
  t215 = extract<23:16>(v6313)
  t216 = extract<15:8>(v6313)
  t217 = extract<63:56>(v6271)
  t218 = extract<55:48>(v6271)
  t219 = extract<47:40>(v6271)
  t220 = extract<39:32>(v6271)
  t221 = extract<31:24>(v6271)
  t222 = extract<23:16>(v6271)
  t223 = extract<15:8>(v6271)
  t224 = extract<63:56>(v6305)
  t225 = extract<55:48>(v6305)
  t226 = extract<47:40>(v6305)
  t227 = extract<39:32>(v6305)
  t228 = extract<31:24>(v6305)
  t229 = extract<23:16>(v6305)
  t230 = extract<15:8>(v6305)
  t231 = (v6299 & v6448)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1801e92b4: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181407c27: mov rbp, rsp
    rbp = v2770;

    // 0x181407c31: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x181407c39: mov r11, qword ptr [r12 + 0x50]
    r11 = v2234;

    // 0x181407c3e: mov rdx, qword ptr [r12 + 0xa0]
    rdx = v2055;

    // 0x181407c46: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2247;

    // 0x181407c4e: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x181407c5d: mov r8, rcx
    r8 = v2813;

    // 0x181407c60: sub r8, rdi
    r8 = t1;

    // 0x181407c76: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x181407c8f: mov r9, r12
    r9 = v2673;

    // 0x181407cb2: mov r13, rsi
    r13 = v2842;

    // 0x181407cce: mov rax, qword ptr [r9 + 0x120]
    rax = v2058;

    // 0x181407cdc: mov rax, qword ptr [r9 + 0x138]
    rax = v2053;

    // 0x181407cea: mov r15, qword ptr [r9 + 0x170]
    r15 = v2411;

    // 0x181407cf1: mov rax, qword ptr [r9 + 0x178]
    rax = v2057;

    // 0x181407d06: mov r9, r8
    r9 = v2963;

    // 0x181407d18: mov r10, r9
    r10 = v3000;

    // 0x181407d1f: or rdi, r10
    rdi = v2967;

    // 0x181407d4b: or r8, r10
    r8 = v3064;

    // 0x181407d6b: mov rdi, rcx
    rdi = v2813;

    // 0x181407d93: mov rdi, rcx
    rdi = v2813;

    // 0x181407d96: sub rdi, rdx
    rdi = t2;

    // 0x181407dae: mov rdx, rcx
    rdx = v2813;

    // 0x181407db4: mov r8, rdx
    r8 = v3192;

    // 0x181407dce: mov rbx, r11
    rbx = v2805;

    // 0x181407dd1: add rdi, r9
    rdi = v3224;

    // 0x181407df5: mov r11, r8
    r11 = v3264;

    // 0x181407e4b: imul rdi, r9
    rdi = v3345;

    // 0x181407e6f: imul r10, r12
    r10 = v3384;

    // 0x181407ea8: add rdi, r11
    rdi = v3450;

    // 0x181407eb8: mov r10, r15
    r10 = v2959;

    // 0x181407edc: add r10, r11
    r10 = v3512;

    // 0x181407f17: imul rdi, r9
    rdi = v3573;

    // 0x181407f2e: imul r8, r12
    r8 = v3603;

    // 0x181407f5c: add rdi, r10
    rdi = v3658;

    // 0x181407f6d: mov r10, rax
    r10 = v2961;

    // 0x181407f74: sub rcx, rax
    rcx = t3;

    // 0x181407f77: mov rdx, rsi
    rdx = v2903;

    // 0x181407f8b: sub rcx, rax
    rcx = t4;

    // 0x181407f98: add rdi, rcx
    rdi = t5;

    // 0x181407f9f: add rax, r10
    rax = t6;

    // 0x181407fa2: add rax, rdi
    rax = v3740;

    // 0x181407fb3: mov rdi, r8
    rdi = v3680;

    // 0x181407fb6: xor r8, rsi
    r8 = v3767;

    // 0x181407fbd: mov rcx, r8
    rcx = v3778;

    // 0x181407fc4: mov rbx, r8
    rbx = v3778;

    // 0x181407fd8: mov r11, rdi
    r11 = v3769;

    // 0x181407fdb: mov r13, rdi
    r13 = v3769;

    // 0x181407fde: xor r11, r10
    r11 = v3807;

    // 0x181407fe5: mov rcx, r11
    rcx = v3820;

    // 0x181407fec: mov rdi, r11
    rdi = v3820;

    // 0x18140800e: mov r10, r13
    r10 = v3811;

    // 0x181408011: xor r10, r8
    r10 = v3871;

    // 0x181408018: mov rcx, r10
    rcx = v3882;

    // 0x18140801f: mov rsi, r10
    rsi = v3882;

    // 0x18140803d: mov r10, r13
    r10 = v3811;

    // 0x181408047: xor r10, r8
    r10 = v3929;

    // 0x18140804e: mov rcx, r10
    rcx = v3951;

    // 0x181408055: mov r11, r10
    r11 = v3951;

    // 0x1814080ac: mov r10, r13
    r10 = v3811;

    // 0x1814080af: xor r10, r8
    r10 = v4060;

    // 0x1814080b6: mov rcx, r10
    rcx = v4071;

    // 0x1814080bd: mov r11, r10
    r11 = v4071;

    // 0x1814080e8: mov r13, rcx
    r13 = v4132;

    // 0x1814080f9: mov rax, r15
    rax = v2959;

    // 0x1814080fc: mov r11, r15
    r11 = v2959;

    // 0x1814080ff: xor r11, r10
    r11 = v4152;

    // 0x181408106: mov rcx, r11
    rcx = v4165;

    // 0x18140810d: mov r8, r11
    r8 = v4165;

    // 0x181408121: xor r15, rbx
    r15 = v4194;

    // 0x181408128: mov rcx, r15
    rcx = v4203;

    // 0x18140812f: mov rdi, r15
    rdi = v4203;

    // 0x181408161: mov r15, rax
    r15 = v4154;

    // 0x181408164: mov r11, rax
    r11 = v4154;

    // 0x181408167: xor r11, r8
    r11 = v4270;

    // 0x18140816e: mov rcx, r11
    rcx = v4283;

    // 0x181408175: mov rbx, r11
    rbx = v4283;

    // 0x1814081b1: sub r8, rsi
    r8 = v4363;

    // 0x1814081b4: imul r8, rax
    r8 = v4365;

    // 0x1814081c8: mov r11, r15
    r11 = v4272;

    // 0x1814081cb: mov r13, r15
    r13 = v4272;

    // 0x1814081d5: xor r11, r10
    r11 = v4386;

    // 0x1814081dc: mov rcx, r11
    rcx = v4410;

    // 0x1814081e3: mov r15, r11
    r15 = v4410;

    // 0x181408209: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2961;

    // 0x18140820d: mov r10, qword ptr [rdx + rcx]
    r10 = v3148;

    // 0x181408214: mov rbx, rax
    rbx = v4485;

    // 0x181408225: mov r9, r13
    r9 = v4390;

    // 0x181408228: xor r9, rdx
    r9 = v4491;

    // 0x18140822f: mov rcx, r9
    rcx = v4502;

    // 0x181408236: mov r11, r9
    r11 = v4502;

    // 0x181408250: add r8, rsi
    r8 = v4373;

    // 0x18140826d: mov rsi, r10
    rsi = v4483;

    // 0x181408277: mov rcx, rsi
    rcx = v4604;

    // 0x18140827e: mov rdx, rsi
    rdx = v4604;

    // 0x18140828c: add r13, r8
    r13 = v4567;

    // 0x1814082a0: mov rdi, r10
    rdi = v4483;

    // 0x1814082aa: mov rcx, rdi
    rcx = v4667;

    // 0x1814082b1: mov rax, rdi
    rax = v4667;

    // 0x1814082cf: mov rdi, r10
    rdi = v4483;

    // 0x1814082d9: mov rcx, rdi
    rcx = v4725;

    // 0x1814082e0: mov r8, rdi
    r8 = v4725;

    // 0x1814082f7: mov rdx, rcx
    rdx = v4756;

    // 0x181408319: mov r8, r14
    r8 = v2811;

    // 0x18140833a: imul rdi, rcx
    rdi = v4838;

    // 0x18140833e: mov r11, rdi
    r11 = v4859;

    // 0x181408341: mov rcx, rdx
    rcx = v4763;

    // 0x181408357: mov rdi, r10
    rdi = v4483;

    // 0x181408365: mov rcx, rdi
    rcx = v4905;

    // 0x18140836c: mov r9, rdi
    r9 = v4905;

    // 0x181408396: mov r9, rcx
    r9 = v4979;

    // 0x1814083a3: mov rdi, r10
    rdi = v4483;

    // 0x1814083ad: mov rcx, rdi
    rcx = v4994;

    // 0x1814083b4: mov r12, rdi
    r12 = v4994;

    // 0x1814083c4: mov r10, r9
    r10 = v5025;

    // 0x1814083d5: mov rax, r12
    rax = v5056;

    // 0x1814083de: mov r15, r11
    r15 = v4863;

    // 0x1814083ef: mov r14, qword ptr [rbp - 0xa8]
    r14 = v2844;

    // 0x1814083f6: mov r11, r14
    r11 = v5096;

    // 0x1814083f9: xor r11, rsi
    r11 = t7;

    // 0x1814083fc: imul r11, rsi
    r11 = t8;

    // 0x181408400: mov rcx, r11
    rcx = v5107;

    // 0x181408403: shr rcx, 0x3c
    rcx = t9;

    // 0x181408407: mov rdx, r11
    rdx = v5107;

    // 0x18140840a: shr rdx, 0x20
    rdx = t10;

    // 0x18140840e: shr rdx, cl
    rdx = t11;

    // 0x18140841e: xor rdx, r11
    rdx = t12;

    // 0x181408421: imul rdx, rsi
    rdx = t13;

    // 0x18140842f: mov r11, r14
    r11 = v5096;

    // 0x181408432: xor r11, rsi
    r11 = t14;

    // 0x181408435: imul r11, rsi
    r11 = t15;

    // 0x181408439: mov rcx, r11
    rcx = v5168;

    // 0x18140843c: shr rcx, 0x3c
    rcx = t16;

    // 0x181408440: mov rdi, r11
    rdi = v5168;

    // 0x181408443: shr rdi, 0x20
    rdi = t17;

    // 0x181408447: shr rdi, cl
    rdi = t18;

    // 0x18140844a: xor rdi, r11
    rdi = t19;

    // 0x18140844d: imul rdi, rsi
    rdi = t20;

    // 0x181408451: xor rdx, rdi
    rdx = t21;

    // 0x18140845e: xor r11, rdx
    r11 = t22;

    // 0x18140846b: mov rsi, r14
    rsi = v5096;

    // 0x18140846e: xor rsi, rdx
    rsi = t23;

    // 0x181408471: imul rsi, rdx
    rsi = t24;

    // 0x181408475: mov rcx, rsi
    rcx = v5235;

    // 0x181408478: shr rcx, 0x3c
    rcx = t25;

    // 0x18140847c: mov rbx, rsi
    rbx = v5235;

    // 0x18140847f: shr rbx, 0x20
    rbx = t26;

    // 0x181408483: shr rbx, cl
    rbx = t27;

    // 0x181408486: xor rbx, rsi
    rbx = t28;

    // 0x181408489: imul rbx, rdx
    rbx = t29;

    // 0x18140848d: xor rbx, rdi
    rbx = t30;

    // 0x18140849a: xor rcx, rbx
    rcx = t31;

    // 0x1814084a4: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2901;

    // 0x1814084aa: lea rsi, [r15 + r9]
    rsi = v5081;

    // 0x1814084c9: or rcx, r11
    rcx = t32;

    // 0x1814084cc: sete bl
    rbx = t33;

    // 0x1814084d9: mov rax, r14
    rax = v5096;

    // 0x1814084dc: xor rax, r11
    rax = t34;

    // 0x1814084df: imul rax, r11
    rax = t35;

    // 0x1814084e3: mov rcx, rax
    rcx = v5363;

    // 0x1814084e6: shr rcx, 0x3c
    rcx = t36;

    // 0x1814084ea: mov r15, rax
    r15 = v5363;

    // 0x1814084ed: shr r15, 0x20
    r15 = t37;

    // 0x1814084f1: shr r15, cl
    r15 = t38;

    // 0x1814084f6: xor r15, rax
    r15 = t39;

    // 0x1814084f9: imul r15, r11
    r15 = t40;

    // 0x1814084fd: xor r15, rdi
    r15 = t41;

    // 0x181408519: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3748;

    // 0x181408521: sete dl
    rdx = t42;

    // 0x181408524: mov r11, rdx
    r11 = v5440;

    // 0x181408531: mov rdx, r14
    rdx = v5096;

    // 0x181408534: xor rdx, r10
    rdx = t43;

    // 0x181408537: imul rdx, r10
    rdx = t44;

    // 0x18140853b: mov rcx, rdx
    rcx = v5455;

    // 0x18140853e: shr rcx, 0x3c
    rcx = t45;

    // 0x181408542: mov rax, rdx
    rax = v5455;

    // 0x181408545: shr rax, 0x20
    rax = t46;

    // 0x181408549: shr rax, cl
    rax = t47;

    // 0x181408552: xor rax, rdx
    rax = t48;

    // 0x181408555: imul rax, r10
    rax = t49;

    // 0x181408559: xor rax, rdi
    rax = t50;

    // 0x18140855c: sub rax, r13
    rax = t51;

    // 0x18140855f: sub rax, qword ptr [rbp - 0x48]
    rax = t52;

    // 0x181408563: sub rax, r9
    rax = v5519;

    // 0x181408566: sub rax, r8
    rax = v5527;

    // 0x181408573: add rdx, rax
    rdx = t53;

    // 0x18140857a: add rsi, r8
    rsi = v5553;

    // 0x181408592: add rax, rdx
    rax = v5571;

    // 0x181408595: mov rdi, rax
    rdi = v5594;

    // 0x18140859c: mov rsi, qword ptr [rbp - 0x50]
    rsi = v4961;

    // 0x1814085a4: mov rax, qword ptr [rbp - 0x28]
    rax = v2811;

    // 0x1814085ac: sub r14, r15
    r14 = v5096;

    // 0x1814085af: mov rax, r11
    rax = v5486;

    // 0x1814085b2: or rax, qword ptr [rbp - 0x10]
    rax = v5326;

    // 0x1814085ca: or r13, rax
    r13 = v5640;

    // 0x1814085d1: add r14, r15
    r14 = v5438;

    // 0x1814085d4: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2859;

    // 0x1814085df: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v2946;

    // 0x1814085ea: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3811;

    // 0x181408609: add rsi, qword ptr [rbp - 0xb0]
    rsi = v3264;

    // 0x181408630: add rsi, r8
    rsi = v5786;

    // 0x181408633: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4345;

    // 0x18140863a: imul rsi, rcx
    rsi = v5788;

    // 0x18140864e: mov r14, qword ptr [rbp - 0x80]
    r14 = v4531;

    // 0x181408656: or r14, rcx
    r14 = v5796;

    // 0x181408659: mov r9, qword ptr [rbp - 0xd8]
    r9 = v2920;

    // 0x181408660: mov r10, qword ptr [rbp - 0xd0]
    r10 = v2933;

    // 0x181408667: sub r10, r9
    r10 = t54;

    // 0x18140866a: imul r14, r10
    r14 = v5837;

    // 0x18140866e: add r14, r9
    r14 = t55;

    // 0x181408671: mov r11, qword ptr [rbp - 0xa0]
    r11 = v4016;

    // 0x181408688: mov r15, qword ptr [rbp - 0x58]
    r15 = v5025;

    // 0x181408690: sub r8, rdi
    r8 = v5802;

    // 0x1814086a0: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4846;

    // 0x1814086a4: imul r9, rcx
    r9 = v5893;

    // 0x1814086bc: or r15, rcx
    r15 = v5901;

    // 0x1814086bf: mov r12, qword ptr [rbp - 0x70]
    r12 = v4483;

    // 0x1814086c3: sub r12, r14
    r12 = t56;

    // 0x1814086c6: imul r12, r15
    r12 = v5938;

    // 0x1814086d4: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2811;

    // 0x1814086db: sub r15, r14
    r15 = t57;

    // 0x1814086de: add r14, r12
    r14 = t58;

    // 0x1814086e1: sub r15, r12
    r15 = t59;

    // 0x1814086ee: add r12, r15
    r12 = t60;

    // 0x1814086f5: add r12, r14
    r12 = v5969;

    // 0x1814086f8: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2859;

    // 0x181408710: mov r15, qword ptr [rbp - 0x90]
    r15 = v4272;

    // 0x181408738: add rdx, r14
    rdx = v6055;

    // 0x181408753: add rax, rbx
    rax = v6092;

    // 0x18140876c: sub r8, r10
    r8 = v5907;

    // 0x181408781: sub r8, rdx
    r8 = v6125;

    // 0x181408796: add rax, qword ptr [rbp - 0xc0]
    rax = v3232;

    // 0x1814087a0: add rax, rdi
    rax = v6177;

    // 0x1814087a6: add rax, r10
    rax = v6193;

    // 0x1814087a9: add rax, rdx
    rax = v6201;

    // 0x1814087ac: add rax, rbx
    rax = v6209;

    // 0x1814087c0: mov r12, rcx
    r12 = v6007;

    // 0x1814087ca: pop rbp
    rbp = v2057;

    // 0x18040a888: mov rsp, r12
    rsp = v6243;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5692;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5724;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5761;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v5999;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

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
    rax = v6063;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v6287;

    // 0x18014a178: mov rax, rcx
    rax = v6285;

    // 0x18014a185: mov rsi, rcx
    rsi = v6285;

    // 0x18014a188: imul rsi, r11
    rsi = t61;

    // 0x18014a18c: mov rdx, rsi
    rdx = v6393;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t62;

    // 0x18014a193: mov rcx, rsi
    rcx = v6393;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t63;

    // 0x18014a19a: shr rdx, cl
    rdx = t64;

    // 0x18014a19d: xor rdx, rsi
    rdx = t65;

    // 0x18014a1a0: imul rdx, r11
    rdx = t66;

    // 0x18014a1a4: xor rdx, rax
    rdx = t67;

    // 0x18014a1b1: imul rax, rdx
    rax = t68;

    // 0x18014a1bf: xor rcx, rax
    rcx = t69;

    // 0x18014a1d1: imul rdx, rax
    rdx = t70;

    // 0x18014a1df: xor rsi, rdx
    rsi = t71;

    // 0x18014a1e2: mov r11, rcx
    r11 = v6448;

    // 0x18014a1ea: mov rax, r11
    rax = v6478;

    // 0x18014a1ed: mul r10
    rax = t72;
    rdx = t73;

    // 0x18014a1f0: div r8
    rax = t74;
    rdx = t75;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t76;
    *(uint8_t*)0x7fff001fee4e = t77;
    *(uint8_t*)0x7fff001fee4d = t78;
    *(uint8_t*)0x7fff001fee4c = t79;
    *(uint8_t*)0x7fff001fee4b = t80;
    *(uint8_t*)0x7fff001fee4a = t81;
    *(uint8_t*)0x7fff001fee49 = t82;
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
    *(uint8_t*)0x7fff001fee7f = t83;
    *(uint8_t*)0x7fff001fee7e = t84;
    *(uint8_t*)0x7fff001fee7d = t85;
    *(uint8_t*)0x7fff001fee7c = t86;
    *(uint8_t*)0x7fff001fee7b = t87;
    *(uint8_t*)0x7fff001fee7a = t88;
    *(uint8_t*)0x7fff001fee79 = t89;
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
    *(uint8_t*)0x7fff001fee27 = t90;
    *(uint8_t*)0x7fff001fee26 = t91;
    *(uint8_t*)0x7fff001fee25 = t92;
    *(uint8_t*)0x7fff001fee24 = t93;
    *(uint8_t*)0x7fff001fee23 = t94;
    *(uint8_t*)0x7fff001fee22 = t95;
    *(uint8_t*)0x7fff001fee21 = t96;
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
    *(uint8_t*)0x7fff001feebf = t97;
    *(uint8_t*)0x7fff001feebe = t98;
    *(uint8_t*)0x7fff001feebd = t99;
    *(uint8_t*)0x7fff001feebc = t100;
    *(uint8_t*)0x7fff001feebb = t101;
    *(uint8_t*)0x7fff001feeba = t102;
    *(uint8_t*)0x7fff001feeb9 = t103;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t104;
    *(uint8_t*)0x7fff001feec6 = t105;
    *(uint8_t*)0x7fff001feec5 = t106;
    *(uint8_t*)0x7fff001feec4 = t107;
    *(uint8_t*)0x7fff001feec3 = t108;
    *(uint8_t*)0x7fff001feec2 = t109;
    *(uint8_t*)0x7fff001feec1 = t110;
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
    *(uint8_t*)0x7fff001feee7 = t111;
    *(uint8_t*)0x7fff001feee6 = t112;
    *(uint8_t*)0x7fff001feee5 = t113;
    *(uint8_t*)0x7fff001feee4 = t114;
    *(uint8_t*)0x7fff001feee3 = t115;
    *(uint8_t*)0x7fff001feee2 = t116;
    *(uint8_t*)0x7fff001feee1 = t117;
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
    *(uint8_t*)0x7fff001feeff = t118;
    *(uint8_t*)0x7fff001feefe = t119;
    *(uint8_t*)0x7fff001feefd = t120;
    *(uint8_t*)0x7fff001feefc = t121;
    *(uint8_t*)0x7fff001feefb = t122;
    *(uint8_t*)0x7fff001feefa = t123;
    *(uint8_t*)0x7fff001feef9 = t124;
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
    *(uint8_t*)0x7fff001fef0f = t125;
    *(uint8_t*)0x7fff001fef0e = t126;
    *(uint8_t*)0x7fff001fef0d = t127;
    *(uint8_t*)0x7fff001fef0c = t128;
    *(uint8_t*)0x7fff001fef0b = t129;
    *(uint8_t*)0x7fff001fef0a = t130;
    *(uint8_t*)0x7fff001fef09 = t131;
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
    *(uint8_t*)0x7fff001fef37 = t132;
    *(uint8_t*)0x7fff001fef36 = t133;
    *(uint8_t*)0x7fff001fef35 = t134;
    *(uint8_t*)0x7fff001fef34 = t135;
    *(uint8_t*)0x7fff001fef33 = t136;
    *(uint8_t*)0x7fff001fef32 = t137;
    *(uint8_t*)0x7fff001fef31 = t138;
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
    *(uint8_t*)0x7fff001fef67 = t139;
    *(uint8_t*)0x7fff001fef66 = t140;
    *(uint8_t*)0x7fff001fef65 = t141;
    *(uint8_t*)0x7fff001fef64 = t142;
    *(uint8_t*)0x7fff001fef63 = t143;
    *(uint8_t*)0x7fff001fef62 = t144;
    *(uint8_t*)0x7fff001fef61 = t145;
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
    *(uint8_t*)0x7fff001fef7f = t146;
    *(uint8_t*)0x7fff001fef7e = t147;
    *(uint8_t*)0x7fff001fef7d = t148;
    *(uint8_t*)0x7fff001fef7c = t149;
    *(uint8_t*)0x7fff001fef7b = t150;
    *(uint8_t*)0x7fff001fef7a = t151;
    *(uint8_t*)0x7fff001fef79 = t152;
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
    *(uint8_t*)0x7fff001fefbf = t153;
    *(uint8_t*)0x7fff001fefbe = t154;
    *(uint8_t*)0x7fff001fefbd = t155;
    *(uint8_t*)0x7fff001fefbc = t156;
    *(uint8_t*)0x7fff001fefbb = t157;
    *(uint8_t*)0x7fff001fefba = t158;
    *(uint8_t*)0x7fff001fefb9 = t159;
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

    // 0x1803cd592: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1801e92c5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1801e92d6: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x181407c26: push rbp
    *(uint8_t*)0x7fff001fee37 = t153;
    *(uint8_t*)0x7fff001fee36 = t154;
    *(uint8_t*)0x7fff001fee35 = t155;
    *(uint8_t*)0x7fff001fee34 = t156;
    *(uint8_t*)0x7fff001fee33 = t157;
    *(uint8_t*)0x7fff001fee32 = t158;
    *(uint8_t*)0x7fff001fee31 = t159;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181407c35: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x73;
    *(uint8_t*)0x7fff001fedf6 = 0xd1;
    *(uint8_t*)0x7fff001fedf5 = 0xf;
    *(uint8_t*)0x7fff001fedf4 = 0x33;
    *(uint8_t*)0x7fff001fedf3 = 0x2a;
    *(uint8_t*)0x7fff001fedf2 = 0x2b;
    *(uint8_t*)0x7fff001fedf1 = 0x9;
    *(uint64_t*)0x7fff001fedf0 = v2792;

    // 0x181407c6f: cmp r14, rax
    *(bytes<0>*)<sym> = 0xc722eb9d21cc8c10;

    // 0x181407c7e: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t160;
    *(uint8_t*)0x7fff001fed8e = t161;
    *(uint8_t*)0x7fff001fed8d = t162;
    *(uint8_t*)0x7fff001fed8c = t163;
    *(uint8_t*)0x7fff001fed8b = t164;
    *(uint8_t*)0x7fff001fed8a = t165;
    *(uint8_t*)0x7fff001fed89 = t166;
    *(uint64_t*)0x7fff001fed88 = v2844;

    // 0x181407c95: cmp r14, rax
    *(bytes<0>*)<sym> = 0x22ee04ae9b25acd6;

    // 0x181407ca6: cmp r14, rax
    *(bytes<0>*)<sym> = 0x22ee04ae9b25acd5;

    // 0x181407cac: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x181407cbc: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xee;
    *(uint64_t*)0x7fff001fedf8 = v2859;

    // 0x181407cc7: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x60;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x4;
    *(uint64_t*)0x7fff001fed58 = v2920;

    // 0x181407cd5: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t167;
    *(uint8_t*)0x7fff001fed66 = t168;
    *(uint8_t*)0x7fff001fed65 = t169;
    *(uint8_t*)0x7fff001fed64 = t170;
    *(uint8_t*)0x7fff001fed63 = t171;
    *(uint8_t*)0x7fff001fed62 = t172;
    *(uint8_t*)0x7fff001fed61 = t173;
    *(uint64_t*)0x7fff001fed60 = v2933;

    // 0x181407ce3: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t174;
    *(uint8_t*)0x7fff001fed6e = t175;
    *(uint8_t*)0x7fff001fed6d = t176;
    *(uint8_t*)0x7fff001fed6c = t177;
    *(uint8_t*)0x7fff001fed6b = t178;
    *(uint8_t*)0x7fff001fed6a = t179;
    *(uint8_t*)0x7fff001fed69 = t180;
    *(uint64_t*)0x7fff001fed68 = v2946;

    // 0x181407d0f: cmp edi, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x181407d29: test r9d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181407d75: mov qword ptr [rdi + r8], r9
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x80;
    *(uint8_t*)0x1a = 0x32;
    *(uint8_t*)0x19 = 0xa;
    *(uint64_t*)0x18 = v3104;

    // 0x181407d9d: mov qword ptr [rdi + rdx], r8
    *(uint8_t*)0x7 = 0x32;
    *(uint8_t*)0x6 = 0xa0;
    *(uint8_t*)0x5 = 0xde;
    *(uint8_t*)0x4 = 0xd2;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x1e;
    *(uint8_t*)0x1 = 0xf4;
    *(uint64_t*)0x0 = v3148;

    // 0x181407de1: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x50;
    *(uint8_t*)0x7fff001fed7e = 0x8a;
    *(uint8_t*)0x7fff001fed7d = 0x53;
    *(uint8_t*)0x7fff001fed7c = 0xf2;
    *(uint8_t*)0x7fff001fed7b = 0xfb;
    *(uint8_t*)0x7fff001fed7a = 0xf9;
    *(uint8_t*)0x7fff001fed79 = 0xdf;
    *(uint64_t*)0x7fff001fed78 = v3244;

    // 0x181407df8: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0xc9;
    *(uint8_t*)0x7fff001fed82 = 0x2a;
    *(uint8_t*)0x7fff001fed81 = 0xb8;
    *(uint64_t*)0x7fff001fed80 = v3264;

    // 0x181407e19: cmp r14, r10
    *(bytes<0>*)<sym> = 0x579d24b6dcd7a35e;

    // 0x181407e2a: mov qword ptr [r10 + rdi], r11
    *(uint8_t*)0x1803209af = 0x0;
    *(uint8_t*)0x1803209ae = 0x0;
    *(uint8_t*)0x1803209ad = 0x0;
    *(uint8_t*)0x1803209ac = 0x0;
    *(uint8_t*)0x1803209ab = 0xc9;
    *(uint8_t*)0x1803209aa = 0x2a;
    *(uint8_t*)0x1803209a9 = 0xb8;
    *(uint64_t*)0x1803209a8 = v3272;

    // 0x181407e96: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x7f;
    *(uint8_t*)0x7fff001fed72 = 0xff;
    *(uint8_t*)0x7fff001fed71 = 0xb6;
    *(uint64_t*)0x7fff001fed70 = v3232;

    // 0x181407ea0: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v2901;

    // 0x181407ee9: mov qword ptr [r8 + rdi], r10
    *(uint8_t*)0x1803209b7 = 0x0;
    *(uint8_t*)0x1803209b6 = 0x0;
    *(uint8_t*)0x1803209b5 = 0x0;
    *(uint8_t*)0x1803209b4 = 0x0;
    *(uint8_t*)0x1803209b3 = 0x49;
    *(uint8_t*)0x1803209b2 = 0x9;
    *(uint8_t*)0x1803209b1 = 0x6e;
    *(uint64_t*)0x1803209b0 = v3524;

    // 0x181407f70: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t181;
    *(uint8_t*)0x7fff001fee26 = t182;
    *(uint8_t*)0x7fff001fee25 = t183;
    *(uint8_t*)0x7fff001fee24 = t184;
    *(uint8_t*)0x7fff001fee23 = t185;
    *(uint8_t*)0x7fff001fee22 = t186;
    *(uint8_t*)0x7fff001fee21 = t187;
    *(uint64_t*)0x7fff001fee20 = v2961;

    // 0x181407fa5: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t188;
    *(uint8_t*)0x7fff001fee16 = t189;
    *(uint8_t*)0x7fff001fee15 = t190;
    *(uint8_t*)0x7fff001fee14 = t191;
    *(uint8_t*)0x7fff001fee13 = t192;
    *(uint8_t*)0x7fff001fee12 = t193;
    *(uint8_t*)0x7fff001fee11 = t194;
    *(uint64_t*)0x7fff001fee10 = v3748;

    // 0x181408040: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3811;

    // 0x181408086: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = 0xe;
    *(uint8_t*)0x7fff001fed96 = 0x40;
    *(uint8_t*)0x7fff001fed95 = 0x41;
    *(uint8_t*)0x7fff001fed94 = 0x2c;
    *(uint8_t*)0x7fff001fed93 = 0x37;
    *(uint8_t*)0x7fff001fed92 = 0x62;
    *(uint8_t*)0x7fff001fed91 = 0x4a;
    *(uint64_t*)0x7fff001fed90 = v4016;

    // 0x1814080db: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xd7e6cb77f65f9393;

    // 0x1814080eb: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4132;

    // 0x1814081a0: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4345;

    // 0x1814081ce: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4272;

    // 0x181408206: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xbdd3204b077a87f5;

    // 0x181408242: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4531;

    // 0x1814082fa: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x63;
    *(uint8_t*)0x7fff001fedce = 0x8e;
    *(uint8_t*)0x7fff001fedcd = 0xd3;
    *(uint8_t*)0x7fff001fedcc = 0x26;
    *(uint8_t*)0x7fff001fedcb = 0x1b;
    *(uint8_t*)0x7fff001fedca = 0x40;
    *(uint8_t*)0x7fff001fedc9 = 0x37;
    *(uint64_t*)0x7fff001fedc8 = v4756;

    // 0x181408315: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0xc5;
    *(uint8_t*)0x7fff001fedd6 = 0x7;
    *(uint8_t*)0x7fff001fedd5 = 0xc2;
    *(uint8_t*)0x7fff001fedd4 = 0xd5;
    *(uint8_t*)0x7fff001fedd3 = 0x54;
    *(uint8_t*)0x7fff001fedd2 = 0x7;
    *(uint8_t*)0x7fff001fedd1 = 0x7f;
    *(uint64_t*)0x7fff001fedd0 = v4796;

    // 0x18140831c: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = 0x7e;
    *(uint8_t*)0x7fff001fee0e = 0xf0;
    *(uint8_t*)0x7fff001fee0d = 0xf7;
    *(uint8_t*)0x7fff001fee0c = 0xc;
    *(uint8_t*)0x7fff001fee0b = 0xc5;
    *(uint8_t*)0x7fff001fee0a = 0x2c;
    *(uint8_t*)0x7fff001fee09 = 0x6e;
    *(uint64_t*)0x7fff001fee08 = v2811;

    // 0x181408336: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4846;

    // 0x18140835a: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x32;
    *(uint8_t*)0x7fff001fedc6 = 0xa0;
    *(uint8_t*)0x7fff001fedc5 = 0xde;
    *(uint8_t*)0x7fff001fedc4 = 0xd2;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1e;
    *(uint8_t*)0x7fff001fedc1 = 0xf4;
    *(uint64_t*)0x7fff001fedc0 = v4483;

    // 0x18140838f: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x82;
    *(uint8_t*)0x7fff001fede6 = 0x41;
    *(uint8_t*)0x7fff001fede5 = 0xd9;
    *(uint8_t*)0x7fff001fede4 = 0xf7;
    *(uint8_t*)0x7fff001fede3 = 0x8b;
    *(uint8_t*)0x7fff001fede2 = 0x99;
    *(uint8_t*)0x7fff001fede1 = 0xb7;
    *(uint64_t*)0x7fff001fede0 = v4961;

    // 0x1814083c7: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5025;

    // 0x1814083e1: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0xc6;
    *(uint8_t*)0x7fff001fedee = 0x4e;
    *(uint8_t*)0x7fff001feded = 0x73;
    *(uint8_t*)0x7fff001fedec = 0x71;
    *(uint8_t*)0x7fff001fedeb = 0x3c;
    *(uint8_t*)0x7fff001fedea = 0x44;
    *(uint8_t*)0x7fff001fede9 = 0x9e;
    *(uint64_t*)0x7fff001fede8 = v4863;

    // 0x1814084c1: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5326;

    // 0x18140850c: cmp r15, rax
    *(bytes<0>*)<sym> = t195;

    // 0x18140858a: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5486;

    // 0x181408598: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x82;
    *(uint8_t*)0x7fff001fee16 = 0x44;
    *(uint8_t*)0x7fff001fee15 = 0x65;
    *(uint8_t*)0x7fff001fee14 = 0x37;
    *(uint8_t*)0x7fff001fee13 = 0xbc;
    *(uint8_t*)0x7fff001fee12 = 0x9;
    *(uint8_t*)0x7fff001fee11 = 0x74;
    *(uint64_t*)0x7fff001fee10 = v5594;

    // 0x1814085d8: mov qword ptr [rdx], rdi
    *(uint8_t*)0x7fff001fee47 = 0x82;
    *(uint8_t*)0x7fff001fee46 = 0x44;
    *(uint8_t*)0x7fff001fee45 = 0x65;
    *(uint8_t*)0x7fff001fee44 = 0x37;
    *(uint8_t*)0x7fff001fee43 = 0xbc;
    *(uint8_t*)0x7fff001fee42 = 0x9;
    *(uint8_t*)0x7fff001fee41 = 0x74;
    *(uint64_t*)0x7fff001fee40 = v5602;

    // 0x1814085db: mov qword ptr [rdx + 0x38], r14
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v5692;

    // 0x1814085e6: mov qword ptr [rdx + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t196;
    *(uint8_t*)0x7fff001feebe = t197;
    *(uint8_t*)0x7fff001feebd = t198;
    *(uint8_t*)0x7fff001feebc = t199;
    *(uint8_t*)0x7fff001feebb = t200;
    *(uint8_t*)0x7fff001feeba = t201;
    *(uint8_t*)0x7fff001feeb9 = t202;
    *(uint64_t*)0x7fff001feeb8 = v5724;

    // 0x181408610: mov qword ptr [rdx + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0xc9;
    *(uint8_t*)0x7fff001feec2 = 0x2a;
    *(uint8_t*)0x7fff001feec1 = 0xb8;
    *(uint64_t*)0x7fff001feec0 = v5761;

    // 0x1814086fc: mov qword ptr [rcx + 0xc8], r12
    *(uint8_t*)0x7fff001fef0f = t203;
    *(uint8_t*)0x7fff001fef0e = t204;
    *(uint8_t*)0x7fff001fef0d = t205;
    *(uint8_t*)0x7fff001fef0c = t206;
    *(uint8_t*)0x7fff001fef0b = t207;
    *(uint8_t*)0x7fff001fef0a = t208;
    *(uint8_t*)0x7fff001fef09 = t209;
    *(uint64_t*)0x7fff001fef08 = v5999;

    // 0x18140873b: mov qword ptr [rcx + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x80;
    *(uint8_t*)0x7fff001fefb2 = 0xb6;
    *(uint8_t*)0x7fff001fefb1 = 0x46;
    *(uint64_t*)0x7fff001fefb0 = v6063;

    // 0x181408756: mov qword ptr [rcx + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x6a;
    *(uint8_t*)0x7fff001fefde = 0x4b;
    *(uint8_t*)0x7fff001fefdd = 0x3f;
    *(uint8_t*)0x7fff001fefdc = 0x84;
    *(uint8_t*)0x7fff001fefdb = 0xf5;
    *(uint8_t*)0x7fff001fefda = 0x2a;
    *(uint8_t*)0x7fff001fefd9 = 0x4a;
    *(uint64_t*)0x7fff001fefd8 = v6100;

    // 0x18040a88b: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xa8;
    *(uint64_t*)0x7fff001fee38 = 0x18040a890;

    // 0x18040a898: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0xa8;
    *(uint64_t*)0x7fff001feff8 = 0x18040a89d;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t210;
    *(uint8_t*)0x7fff001feff6 = t211;
    *(uint8_t*)0x7fff001feff5 = t212;
    *(uint8_t*)0x7fff001feff4 = t213;
    *(uint8_t*)0x7fff001feff3 = t214;
    *(uint8_t*)0x7fff001feff2 = t215;
    *(uint8_t*)0x7fff001feff1 = t216;
    *(uint64_t*)0x7fff001feff0 = v6313;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t217;
    *(uint8_t*)0x7fff001fefee = t218;
    *(uint8_t*)0x7fff001fefed = t219;
    *(uint8_t*)0x7fff001fefec = t220;
    *(uint8_t*)0x7fff001fefeb = t221;
    *(uint8_t*)0x7fff001fefea = t222;
    *(uint8_t*)0x7fff001fefe9 = t223;
    *(uint64_t*)0x7fff001fefe8 = v6271;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t224;
    *(uint8_t*)0x7fff001fefe6 = t225;
    *(uint8_t*)0x7fff001fefe5 = t226;
    *(uint8_t*)0x7fff001fefe4 = t227;
    *(uint8_t*)0x7fff001fefe3 = t228;
    *(uint8_t*)0x7fff001fefe2 = t229;
    *(uint8_t*)0x7fff001fefe1 = t230;
    *(uint64_t*)0x7fff001fefe0 = v6305;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v6299;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t231;
```
