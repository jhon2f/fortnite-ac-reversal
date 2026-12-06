# Devirtualized pseudocode — chain bdll_1803b253b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803b253b` |
| seed | `0x4bf1156ba265860a` |
| insns_emulated | `837` |
| expected_insns | `743` |
| halt_reason | `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18000fc0a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 745 |
| raw mem_writes | 991 |
| stmts after lifting | 1736 |
| constant-only writes before fold | 1168 |
| constant-only writes after fold  | 1168 |
| byte-stores coalesced | 94 |
| stmts killed by DCE | 582 |
| CSE duplicate RHS avoided | 11 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.03 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0xa8cdd738dcfde395
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18000fc0a
```

## CSE common sub-expressions

```
    t1 = (v3219 + v3211)
    t2 = (v3211 + v2059)
    t3 = zext<?>(v4223)
    t4 = (v5043 - v5039)
    t5 = (v5039 + v3191)
    t6 = (v5061 + v5053)
    t7 = (v5063 + v5078)
    t8 = -(v5092)
    t9 = (v5102 + v5092)
   t10 = (v5092 - v5114)
   t11 = -(v5114)
   t12 = (v5114 + v5124)
   t13 = (v5130 - v5124)
   t14 = (v5154 + v5138)
   t15 = (v5168 - v5170)
   t16 = -(v5170)
   t17 = (v5170 + v5180)
   t18 = (v5184 - v5180)
   t19 = (v5208 + v5192)
   t20 = -(v5946)
   t21 = (v5962 - v5958)
   t22 = (v5946 + v5984)
   t23 = -(v5984)
   t24 = (v6086 + v6070)
   t25 = (v6579 * v6577)
   t26 = (v6585 >> 0x20)
   t27 = (v6594 >> 0x3c)
   t28 = (v6587 >> (zext<64>(extract<7:0>(v6596)) & 0x3f))
   t29 = (v6603 ^ v6581)
   t30 = (v6610 * v6577)
   t31 = (v6617 ^ v6465)
   t32 = (v6628 * v6621)
   t33 = (v6634 ^ v6630)
   t34 = (v6643 * v6621)
   t35 = (v6649 ^ v6645)
   t36 = (v6658 * v6621)
   t37 = (v6664 ^ v6660)
   t38 = (v6683 * v6575)
   t39 = extract<127:64>((zext<?>(v6683) * zext<?>(v6575)))
   t40 = extract<63:0>(bvudiv(concat(v6686, v6685), zext<?>(v6573)))
   t41 = extract<63:0>(bvurem(concat(v6686, v6685), zext<?>(v6573)))
   t42 = extract<63:56>(v2059)
   t43 = extract<55:48>(v2059)
   t44 = extract<47:40>(v2059)
   t45 = extract<39:32>(v2059)
   t46 = extract<31:24>(v2059)
   t47 = extract<23:16>(v2059)
   t48 = extract<15:8>(v2059)
   t49 = extract<63:56>(v2050)
   t50 = extract<55:48>(v2050)
   t51 = extract<47:40>(v2050)
   t52 = extract<39:32>(v2050)
   t53 = extract<31:24>(v2050)
   t54 = extract<23:16>(v2050)
   t55 = extract<15:8>(v2050)
   t56 = extract<63:56>(v2056)
   t57 = extract<55:48>(v2056)
   t58 = extract<47:40>(v2056)
   t59 = extract<39:32>(v2056)
   t60 = extract<31:24>(v2056)
   t61 = extract<23:16>(v2056)
   t62 = extract<15:8>(v2056)
   t63 = extract<63:56>(v2048)
   t64 = extract<55:48>(v2048)
   t65 = extract<47:40>(v2048)
   t66 = extract<39:32>(v2048)
   t67 = extract<31:24>(v2048)
   t68 = extract<23:16>(v2048)
   t69 = extract<15:8>(v2048)
   t70 = extract<63:56>(v2049)
   t71 = extract<55:48>(v2049)
   t72 = extract<47:40>(v2049)
   t73 = extract<39:32>(v2049)
   t74 = extract<31:24>(v2049)
   t75 = extract<23:16>(v2049)
   t76 = extract<15:8>(v2049)
   t77 = extract<63:56>(v2055)
   t78 = extract<55:48>(v2055)
   t79 = extract<47:40>(v2055)
   t80 = extract<39:32>(v2055)
   t81 = extract<31:24>(v2055)
   t82 = extract<23:16>(v2055)
   t83 = extract<15:8>(v2055)
   t84 = extract<63:56>(v2054)
   t85 = extract<55:48>(v2054)
   t86 = extract<47:40>(v2054)
   t87 = extract<39:32>(v2054)
   t88 = extract<31:24>(v2054)
   t89 = extract<23:16>(v2054)
   t90 = extract<15:8>(v2054)
   t91 = extract<63:56>(v2051)
   t92 = extract<55:48>(v2051)
   t93 = extract<47:40>(v2051)
   t94 = extract<39:32>(v2051)
   t95 = extract<31:24>(v2051)
   t96 = extract<23:16>(v2051)
   t97 = extract<15:8>(v2051)
   t98 = extract<63:56>(v2247)
   t99 = extract<55:48>(v2247)
  t100 = extract<47:40>(v2247)
  t101 = extract<39:32>(v2247)
  t102 = extract<31:24>(v2247)
  t103 = extract<23:16>(v2247)
  t104 = extract<15:8>(v2247)
  t105 = extract<63:56>(v2058)
  t106 = extract<55:48>(v2058)
  t107 = extract<47:40>(v2058)
  t108 = extract<39:32>(v2058)
  t109 = extract<31:24>(v2058)
  t110 = extract<23:16>(v2058)
  t111 = extract<15:8>(v2058)
  t112 = extract<63:56>(v2053)
  t113 = extract<55:48>(v2053)
  t114 = extract<47:40>(v2053)
  t115 = extract<39:32>(v2053)
  t116 = extract<31:24>(v2053)
  t117 = extract<23:16>(v2053)
  t118 = extract<15:8>(v2053)
  t119 = extract<63:56>(v2057)
  t120 = extract<55:48>(v2057)
  t121 = extract<47:40>(v2057)
  t122 = extract<39:32>(v2057)
  t123 = extract<31:24>(v2057)
  t124 = extract<23:16>(v2057)
  t125 = extract<15:8>(v2057)
  t126 = extract<63:56>(v3221)
  t127 = extract<55:48>(v3221)
  t128 = extract<47:40>(v3221)
  t129 = extract<39:32>(v3221)
  t130 = extract<31:24>(v3221)
  t131 = extract<23:16>(v3221)
  t132 = extract<15:8>(v3221)
  t133 = extract<63:56>(v3240)
  t134 = extract<55:48>(v3240)
  t135 = extract<47:40>(v3240)
  t136 = extract<39:32>(v3240)
  t137 = extract<31:24>(v3240)
  t138 = extract<23:16>(v3240)
  t139 = extract<15:8>(v3240)
  t140 = extract<63:56>(v4171)
  t141 = extract<55:48>(v4171)
  t142 = extract<47:40>(v4171)
  t143 = extract<39:32>(v4171)
  t144 = extract<31:24>(v4171)
  t145 = extract<23:16>(v4171)
  t146 = extract<15:8>(v4171)
  t147 = extract<63:56>(v4184)
  t148 = extract<55:48>(v4184)
  t149 = extract<47:40>(v4184)
  t150 = extract<39:32>(v4184)
  t151 = extract<31:24>(v4184)
  t152 = extract<23:16>(v4184)
  t153 = extract<15:8>(v4184)
  t154 = extract<63:56>(v4197)
  t155 = extract<55:48>(v4197)
  t156 = extract<47:40>(v4197)
  t157 = extract<39:32>(v4197)
  t158 = extract<31:24>(v4197)
  t159 = extract<23:16>(v4197)
  t160 = extract<15:8>(v4197)
  t161 = extract<31:0>(v2058)
  t162 = extract<63:56>(v4224)
  t163 = extract<55:48>(v4224)
  t164 = extract<47:40>(v4224)
  t165 = extract<39:32>(v4224)
  t166 = extract<63:56>(v4237)
  t167 = extract<55:48>(v4237)
  t168 = extract<47:40>(v4237)
  t169 = extract<39:32>(v4237)
  t170 = extract<31:24>(v4237)
  t171 = extract<23:16>(v4237)
  t172 = extract<15:8>(v4237)
  t173 = extract<63:56>(v5082)
  t174 = extract<55:48>(v5082)
  t175 = extract<47:40>(v5082)
  t176 = extract<39:32>(v5082)
  t177 = extract<31:24>(v5082)
  t178 = extract<23:16>(v5082)
  t179 = extract<15:8>(v5082)
  t180 = extract<63:56>(v5166)
  t181 = extract<55:48>(v5166)
  t182 = extract<47:40>(v5166)
  t183 = extract<39:32>(v5166)
  t184 = extract<31:24>(v5166)
  t185 = extract<23:16>(v5166)
  t186 = extract<15:8>(v5166)
  t187 = extract<63:56>(v5225)
  t188 = extract<55:48>(v5225)
  t189 = extract<47:40>(v5225)
  t190 = extract<39:32>(v5225)
  t191 = extract<31:24>(v5225)
  t192 = extract<23:16>(v5225)
  t193 = extract<15:8>(v5225)
  t194 = extract<63:56>(v5106)
  t195 = extract<55:48>(v5106)
  t196 = extract<47:40>(v5106)
  t197 = extract<39:32>(v5106)
  t198 = extract<31:24>(v5106)
  t199 = extract<23:16>(v5106)
  t200 = extract<15:8>(v5106)
  t201 = extract<63:56>(v6090)
  t202 = extract<55:48>(v6090)
  t203 = extract<47:40>(v6090)
  t204 = extract<39:32>(v6090)
  t205 = extract<31:24>(v6090)
  t206 = extract<23:16>(v6090)
  t207 = extract<15:8>(v6090)
  t208 = extract<63:56>(v6501)
  t209 = extract<55:48>(v6501)
  t210 = extract<47:40>(v6501)
  t211 = extract<39:32>(v6501)
  t212 = extract<31:24>(v6501)
  t213 = extract<23:16>(v6501)
  t214 = extract<15:8>(v6501)
  t215 = extract<63:56>(v6459)
  t216 = extract<55:48>(v6459)
  t217 = extract<47:40>(v6459)
  t218 = extract<39:32>(v6459)
  t219 = extract<31:24>(v6459)
  t220 = extract<23:16>(v6459)
  t221 = extract<15:8>(v6459)
  t222 = extract<63:56>(v6493)
  t223 = extract<55:48>(v6493)
  t224 = extract<47:40>(v6493)
  t225 = extract<39:32>(v6493)
  t226 = extract<31:24>(v6493)
  t227 = extract<23:16>(v6493)
  t228 = extract<15:8>(v6493)
  t229 = (v6651 & v6636)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180ba4bec: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1807bbcfd: mov rbp, rsp
    rbp = v2770;

    // 0x1807bbd07: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2234;

    // 0x1807bbd13: mov r9, qword ptr [r12 + 0x170]
    r9 = v2411;

    // 0x1807bbd1b: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x1807bbd49: mov rax, rdx
    rax = v2792;

    // 0x1807bbd5f: mov r15, rdx
    r15 = v2859;

    // 0x1807bbd99: mov rdi, r9
    rdi = v2805;

    // 0x1807bbd9c: xor rdi, rsi
    rdi = v2913;

    // 0x1807bbda3: mov rcx, rdi
    rcx = v2924;

    // 0x1807bbdaa: mov r8, rdi
    r8 = v2924;

    // 0x1807bbdc1: mov r13, rax
    r13 = v2955;

    // 0x1807bbdcb: mov r10, r8
    r10 = v2972;

    // 0x1807bbdd8: mov rdi, r9
    rdi = v2805;

    // 0x1807bbddb: mov rax, r9
    rax = v2805;

    // 0x1807bbdde: xor rdi, rdx
    rdi = v2978;

    // 0x1807bbde5: mov rcx, rdi
    rcx = v2991;

    // 0x1807bbdec: mov rsi, rdi
    rsi = v2991;

    // 0x1807bbe03: xor r9, r8
    r9 = v3027;

    // 0x1807bbe0a: mov rcx, r9
    rcx = v3036;

    // 0x1807bbe11: mov rdi, r9
    rdi = v3036;

    // 0x1807bbe33: mov r8, rax
    r8 = v2982;

    // 0x1807bbe36: xor r8, rdx
    r8 = v3087;

    // 0x1807bbe3d: mov rcx, r8
    rcx = v3098;

    // 0x1807bbe44: mov r9, r8
    r9 = v3098;

    // 0x1807bbe4b: shr r9, cl
    r9 = v3113;

    // 0x1807bbe76: imul r15, rbx
    r15 = v2867;

    // 0x1807bbe9c: mov rdi, qword ptr [r12 + 0x38]
    rdi = v2050;

    // 0x1807bbea1: add rdi, rdx
    rdi = t1;

    // 0x1807bbeab: add rdx, qword ptr [r12 + 8]
    rdx = t2;

    // 0x1807bbeb4: imul r14, rbx
    r14 = v2888;

    // 0x1807bbeb8: imul r13, rbx
    r13 = v2963;

    // 0x1807bbeea: mov r9, rax
    r9 = v2982;

    // 0x1807bbeed: xor r9, r8
    r9 = v3322;

    // 0x1807bbef4: mov rcx, r9
    rcx = v3333;

    // 0x1807bbefb: mov rbx, r9
    rbx = v3333;

    // 0x1807bbf4e: mov r9, rax
    r9 = v2982;

    // 0x1807bbf51: xor r9, rsi
    r9 = v3435;

    // 0x1807bbf58: mov rcx, r9
    rcx = v3446;

    // 0x1807bbf5f: mov r8, r9
    r8 = v3446;

    // 0x1807bbf7a: mov rbx, rax
    rbx = v2982;

    // 0x1807bbf7d: xor rbx, r9
    rbx = v3486;

    // 0x1807bbf84: mov rcx, rbx
    rcx = v3497;

    // 0x1807bbf8b: mov rsi, rbx
    rsi = v3497;

    // 0x1807bbfb6: mov rbx, rax
    rbx = v2982;

    // 0x1807bbfb9: xor rbx, r8
    rbx = v3553;

    // 0x1807bbfc0: mov rcx, rbx
    rcx = v3564;

    // 0x1807bbfc7: mov r15, rbx
    r15 = v3564;

    // 0x1807bbffc: sub rbx, rdx
    rbx = v3640;

    // 0x1807bbfff: imul rbx, r8
    rbx = v3642;

    // 0x1807bc014: mov r15, rax
    r15 = v2982;

    // 0x1807bc017: xor r15, r9
    r15 = v3663;

    // 0x1807bc01e: mov rcx, r15
    rcx = v3674;

    // 0x1807bc025: mov r13, r15
    r13 = v3674;

    // 0x1807bc050: mov r15, r8
    r15 = v3745;

    // 0x1807bc05d: mov r9, rax
    r9 = v2982;

    // 0x1807bc060: xor r9, r8
    r9 = v3749;

    // 0x1807bc067: mov rcx, r9
    rcx = v3760;

    // 0x1807bc06e: mov r10, r9
    r10 = v3760;

    // 0x1807bc094: add rbx, rdx
    rbx = v3650;

    // 0x1807bc097: mov rcx, r10
    rcx = v3820;

    // 0x1807bc0d0: add r10, rbx
    r10 = v3838;

    // 0x1807bc0dd: mov rsi, rax
    rsi = v2982;

    // 0x1807bc0e0: xor rsi, rdx
    rsi = v3904;

    // 0x1807bc0e7: mov rcx, rsi
    rcx = v3915;

    // 0x1807bc0ee: mov rbx, rsi
    rbx = v3915;

    // 0x1807bc105: mov r9, rax
    r9 = v2982;

    // 0x1807bc108: xor r9, rdi
    r9 = v3951;

    // 0x1807bc10f: mov rcx, r9
    rcx = v3962;

    // 0x1807bc116: mov rsi, r9
    rsi = v3962;

    // 0x1807bc138: mov rdi, rax
    rdi = v2982;

    // 0x1807bc13b: mov r8, rax
    r8 = v2982;

    // 0x1807bc13e: xor rdi, rdx
    rdi = v4013;

    // 0x1807bc145: mov rcx, rdi
    rcx = v4026;

    // 0x1807bc14c: mov r9, rdi
    r9 = v4026;

    // 0x1807bc180: mov rsi, r12
    rsi = v2673;

    // 0x1807bc197: imul r12, rax
    r12 = v4104;

    // 0x1807bc1ac: mov rax, qword ptr [rsi]
    rax = v2710;

    // 0x1807bc1b3: mov rax, qword ptr [rsi + 0xa0]
    rax = v2055;

    // 0x1807bc1be: mov rax, qword ptr [rsi + 0xb8]
    rax = v2054;

    // 0x1807bc1cc: mov rax, qword ptr [rsi + 0xf0]
    rax = v2247;

    // 0x1807bc1e8: mov eax, dword ptr [rsi + 0x120]
    rax = t3;

    // 0x1807bc1f5: mov rax, qword ptr [rsi + 0x178]
    rax = v2057;

    // 0x1807bc20a: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3174;

    // 0x1807bc22f: mov r14, r8
    r14 = v4017;

    // 0x1807bc232: xor r14, rsi
    r14 = v4282;

    // 0x1807bc239: mov rcx, r14
    rcx = v4304;

    // 0x1807bc240: mov r15, r14
    r15 = v4304;

    // 0x1807bc247: shr r15, cl
    r15 = v4319;

    // 0x1807bc24a: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3263;

    // 0x1807bc27d: mov rdi, rcx
    rdi = v4388;

    // 0x1807bc28e: mov rdx, r8
    rdx = v4017;

    // 0x1807bc291: xor rdx, rax
    rdx = v4408;

    // 0x1807bc298: mov rcx, rdx
    rcx = v4419;

    // 0x1807bc29f: mov rsi, rdx
    rsi = v4419;

    // 0x1807bc2ba: mov rax, rsi
    rax = v4459;

    // 0x1807bc2da: mov rsi, r9
    rsi = v4335;

    // 0x1807bc2dd: xor rsi, rdx
    rsi = v4505;

    // 0x1807bc2e4: mov rcx, rsi
    rcx = v4516;

    // 0x1807bc2eb: mov rax, rsi
    rax = v4516;

    // 0x1807bc302: mov r14, r9
    r14 = v4335;

    // 0x1807bc305: xor r14, rbx
    r14 = v4552;

    // 0x1807bc30c: mov rcx, r14
    rcx = v4563;

    // 0x1807bc313: mov rsi, r14
    rsi = v4563;

    // 0x1807bc335: mov rbx, r9
    rbx = v4335;

    // 0x1807bc338: xor rbx, rdx
    rbx = v4614;

    // 0x1807bc33f: mov rcx, rbx
    rcx = v4625;

    // 0x1807bc346: mov r14, rbx
    r14 = v4625;

    // 0x1807bc37b: mov r8, qword ptr [rbp - 0x10]
    r8 = v2826;

    // 0x1807bc38a: lea rdx, [r12 + r13]
    rdx = v4125;

    // 0x1807bc39e: imul r11, rdi
    r11 = v4730;

    // 0x1807bc3b6: mov r8, r9
    r8 = v4335;

    // 0x1807bc3b9: xor r8, r14
    r8 = v4758;

    // 0x1807bc3c0: mov rcx, r8
    rcx = v4769;

    // 0x1807bc3c7: mov rdi, r8
    rdi = v4769;

    // 0x1807bc3f7: mov r8, rdi
    r8 = v4832;

    // 0x1807bc404: mov rdi, r9
    rdi = v4335;

    // 0x1807bc407: xor rdi, rsi
    rdi = v4841;

    // 0x1807bc40e: mov rcx, rdi
    rcx = v4852;

    // 0x1807bc415: mov r14, rdi
    r14 = v4852;

    // 0x1807bc42d: mov rax, r14
    rax = v4892;

    // 0x1807bc436: sub rax, r13
    rax = v4920;

    // 0x1807bc468: add rax, rcx
    rax = v4972;

    // 0x1807bc46f: mov r13, qword ptr [rbp - 0x40]
    r13 = v4112;

    // 0x1807bc477: or r13, qword ptr [rbp - 0x48]
    r13 = v5016;

    // 0x1807bc47b: or r13, qword ptr [rbp - 0x18]
    r13 = v5023;

    // 0x1807bc47f: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3221;

    // 0x1807bc486: imul rcx, r13
    rcx = v5037;

    // 0x1807bc48a: mov rax, qword ptr [rbp - 0x28]
    rax = v3240;

    // 0x1807bc48e: sub rax, rcx
    rax = t4;

    // 0x1807bc491: add rcx, qword ptr [rbp - 0x30]
    rcx = t5;

    // 0x1807bc49f: add rdx, rcx
    rdx = t6;

    // 0x1807bc4a2: or r8, qword ptr [rbp - 0x20]
    r8 = v4705;

    // 0x1807bc4a6: imul rax, r8
    rax = v5045;

    // 0x1807bc4aa: add rdx, rax
    rdx = t7;

    // 0x1807bc4ad: mov r14, qword ptr [rbp - 0x68]
    r14 = v4267;

    // 0x1807bc4b1: mov rax, qword ptr [rbp - 0x78]
    rax = v4171;

    // 0x1807bc4b5: sub r14, rax
    r14 = t8;

    // 0x1807bc4b8: imul r14, r8
    r14 = v5094;

    // 0x1807bc4bc: add r14, rax
    r14 = t9;

    // 0x1807bc4bf: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4184;

    // 0x1807bc4c6: sub rax, rcx
    rax = t10;

    // 0x1807bc4c9: imul rax, r13
    rax = v5116;

    // 0x1807bc4cd: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4254;

    // 0x1807bc4d1: sub rdi, rcx
    rdi = t11;

    // 0x1807bc4d4: add rcx, rax
    rcx = t12;

    // 0x1807bc4d7: sub rdi, rax
    rdi = t13;

    // 0x1807bc4da: imul rdi, r8
    rdi = v5146;

    // 0x1807bc4de: add rdi, rcx
    rdi = t14;

    // 0x1807bc4e1: mov r12, rdi
    r12 = v5158;

    // 0x1807bc4e4: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4197;

    // 0x1807bc4eb: mov rax, qword ptr [rbp - 0x90]
    rax = v4224;

    // 0x1807bc4f2: sub rcx, rax
    rcx = t15;

    // 0x1807bc4f5: imul rcx, r13
    rcx = v5172;

    // 0x1807bc4f9: sub r9, rax
    r9 = t16;

    // 0x1807bc4fc: add rax, rcx
    rax = t17;

    // 0x1807bc4ff: sub r9, rcx
    r9 = t18;

    // 0x1807bc502: imul r9, r8
    r9 = v5200;

    // 0x1807bc506: mov r15, r8
    r15 = v5071;

    // 0x1807bc50d: add r9, rax
    r9 = t19;

    // 0x1807bc515: mov rdi, qword ptr [rbp - 0x38]
    rdi = v4017;

    // 0x1807bc51c: mov r10, qword ptr [rbp - 0xa8]
    r10 = v4210;

    // 0x1807bc523: mov rcx, r10
    rcx = v5241;

    // 0x1807bc526: sub rcx, r11
    rcx = v5243;

    // 0x1807bc534: mov rax, qword ptr [rbp - 0x70]
    rax = v4364;

    // 0x1807bc53f: mov rax, qword ptr [rbp - 0xb0]
    rax = v4100;

    // 0x1807bc546: mov rbx, qword ptr [rbp - 0x10]
    rbx = v4995;

    // 0x1807bc563: mov r9, rax
    r9 = v5282;

    // 0x1807bc572: or rax, r15
    rax = v5212;

    // 0x1807bc575: imul rax, rcx
    rax = v5245;

    // 0x1807bc579: mov rsi, rdi
    rsi = v5237;

    // 0x1807bc580: mov r8, r10
    r8 = v5241;

    // 0x1807bc583: lea rcx, [rsi + r10]
    rcx = v5241;

    // 0x1807bc58a: mov rdx, rcx
    rdx = v5383;

    // 0x1807bc58d: sub rcx, rsi
    rcx = v5383;

    // 0x1807bc590: mov rsi, rdi
    rsi = v5237;

    // 0x1807bc5aa: add rax, r11
    rax = v5368;

    // 0x1807bc5b7: mov rsi, r10
    rsi = v5241;

    // 0x1807bc5de: mov r15, r9
    r15 = v5341;

    // 0x1807bc5ef: mov rcx, rbx
    rcx = v5544;

    // 0x1807bc603: mov rsi, rdi
    rsi = v5576;

    // 0x1807bc611: mov r8, rax
    r8 = v5589;

    // 0x1807bc622: mov r9, r8
    r9 = v5606;

    // 0x1807bc655: mov r10, r8
    r10 = v5659;

    // 0x1807bc686: mov rax, rsi
    rax = v5633;

    // 0x1807bc6d1: mov r10, qword ptr [rbp - 0x28]
    r10 = v5071;

    // 0x1807bc6d5: or r13, r10
    r13 = v5030;

    // 0x1807bc6d8: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4017;

    // 0x1807bc6df: imul rcx, r13
    rcx = v5907;

    // 0x1807bc6f7: mov rax, qword ptr [rbp - 0x30]
    rax = v5239;

    // 0x1807bc6ff: mov r12, qword ptr [rbp - 0xc8]
    r12 = v4237;

    // 0x1807bc706: sub rax, r12
    rax = t20;

    // 0x1807bc709: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3622;

    // 0x1807bc70d: imul rax, rcx
    rax = v5948;

    // 0x1807bc711: sub rdx, r12
    rdx = t20;

    // 0x1807bc714: sub rdx, rax
    rdx = t21;

    // 0x1807bc717: mov rbx, qword ptr [rbp - 0x48]
    rbx = v3791;

    // 0x1807bc71f: add rdx, rax
    rdx = v5958;

    // 0x1807bc72c: mov r11, qword ptr [rbp - 0xe0]
    r11 = v3394;

    // 0x1807bc741: add rdi, rsi
    rdi = v6000;

    // 0x1807bc744: imul rdi, rcx
    rdi = v6002;

    // 0x1807bc75d: sub rsi, r8
    rsi = v6014;

    // 0x1807bc76d: mov rax, qword ptr [rbp - 0x40]
    rax = v4112;

    // 0x1807bc771: imul r9, rax
    r9 = v6040;

    // 0x1807bc775: mov r13, qword ptr [rbp - 0x18]
    r13 = v4388;

    // 0x1807bc779: or rax, r13
    rax = v6048;

    // 0x1807bc77c: or rax, r10
    rax = v6056;

    // 0x1807bc77f: add r12, rdx
    r12 = t22;

    // 0x1807bc782: neg rdx
    rdx = t23;

    // 0x1807bc785: imul rdx, rax
    rdx = v6078;

    // 0x1807bc789: add rdx, r12
    rdx = t24;

    // 0x1807bc793: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3278;

    // 0x1807bc79a: mov r12, qword ptr [rbp - 0x50]
    r12 = v4158;

    // 0x1807bc7b3: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v4459;

    // 0x1807bc7bd: sub rbx, rcx
    rbx = v6131;

    // 0x1807bc7cd: add rcx, rax
    rcx = v6113;

    // 0x1807bc7d4: add rcx, rdx
    rcx = v6157;

    // 0x1807bc7f1: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v4839;

    // 0x1807bc7fc: add rdx, rax
    rdx = v6189;

    // 0x1807bc806: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3820;

    // 0x1807bc80d: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4892;

    // 0x1807bc824: mov rdx, rcx
    rdx = v6244;

    // 0x1807bc838: add rcx, rax
    rcx = v6256;

    // 0x1807bc84c: mov rax, r11
    rax = v5994;

    // 0x1807bc85d: sub rsi, rcx
    rsi = v6295;

    // 0x1807bc86d: imul rdx, qword ptr [rbp - 0x20]
    rdx = v6325;

    // 0x1807bc87c: add rax, qword ptr [rbp - 0xf0]
    rax = v2792;

    // 0x1807bc886: add rax, r8
    rax = v6365;

    // 0x1807bc88c: add rax, rcx
    rax = v6381;

    // 0x1807bc892: add rax, rsi
    rax = v6397;

    // 0x1807bc8a6: mov r12, r15
    r12 = v5533;

    // 0x1807bc8b0: pop rbp
    rbp = v2057;

    // 0x1803ec6db: mov rsp, r12
    rsp = v6431;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5082;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5166;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5225;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v5106;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v5441;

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
    rax = v5919;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v6090;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18000fb78: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18000fb79: mov r11, rdx
    r11 = v6475;

    // 0x18000fb7c: mov r9, rcx
    r9 = v6473;

    // 0x18000fb89: mov rdx, r8
    rdx = v6465;

    // 0x18000fb8c: imul rdx, rax
    rdx = t25;

    // 0x18000fb90: mov r10, rdx
    r10 = v6581;

    // 0x18000fb93: shr r10, 0x20
    r10 = t26;

    // 0x18000fb97: mov rcx, rdx
    rcx = v6581;

    // 0x18000fb9a: shr rcx, 0x3c
    rcx = t27;

    // 0x18000fb9e: shr r10, cl
    r10 = t28;

    // 0x18000fba1: xor r10, rdx
    r10 = t29;

    // 0x18000fba4: imul r10, rax
    r10 = t30;

    // 0x18000fba8: xor r10, r8
    r10 = t31;

    // 0x18000fbb5: imul rax, r10
    rax = t32;

    // 0x18000fbc3: xor rcx, rax
    rcx = t33;

    // 0x18000fbd0: imul rax, r10
    rax = t34;

    // 0x18000fbde: xor r8, rax
    r8 = t35;

    // 0x18000fbeb: imul rax, r10
    rax = t36;

    // 0x18000fbf9: xor rsi, rax
    rsi = t37;

    // 0x18000fbfc: mov r10, rcx
    r10 = v6636;

    // 0x18000fc04: mov rax, r10
    rax = v6673;

    // 0x18000fc07: mul r9
    rax = t38;
    rdx = t39;

    // 0x18000fc0a: div r11
    rax = t40;
    rdx = t41;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t42;
    *(uint8_t*)0x7fff001fee4e = t43;
    *(uint8_t*)0x7fff001fee4d = t44;
    *(uint8_t*)0x7fff001fee4c = t45;
    *(uint8_t*)0x7fff001fee4b = t46;
    *(uint8_t*)0x7fff001fee4a = t47;
    *(uint8_t*)0x7fff001fee49 = t48;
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
    *(uint8_t*)0x7fff001fee7f = t49;
    *(uint8_t*)0x7fff001fee7e = t50;
    *(uint8_t*)0x7fff001fee7d = t51;
    *(uint8_t*)0x7fff001fee7c = t52;
    *(uint8_t*)0x7fff001fee7b = t53;
    *(uint8_t*)0x7fff001fee7a = t54;
    *(uint8_t*)0x7fff001fee79 = t55;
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
    *(uint8_t*)0x7fff001fee27 = t56;
    *(uint8_t*)0x7fff001fee26 = t57;
    *(uint8_t*)0x7fff001fee25 = t58;
    *(uint8_t*)0x7fff001fee24 = t59;
    *(uint8_t*)0x7fff001fee23 = t60;
    *(uint8_t*)0x7fff001fee22 = t61;
    *(uint8_t*)0x7fff001fee21 = t62;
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
    *(uint8_t*)0x7fff001feebf = t63;
    *(uint8_t*)0x7fff001feebe = t64;
    *(uint8_t*)0x7fff001feebd = t65;
    *(uint8_t*)0x7fff001feebc = t66;
    *(uint8_t*)0x7fff001feebb = t67;
    *(uint8_t*)0x7fff001feeba = t68;
    *(uint8_t*)0x7fff001feeb9 = t69;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t70;
    *(uint8_t*)0x7fff001feec6 = t71;
    *(uint8_t*)0x7fff001feec5 = t72;
    *(uint8_t*)0x7fff001feec4 = t73;
    *(uint8_t*)0x7fff001feec3 = t74;
    *(uint8_t*)0x7fff001feec2 = t75;
    *(uint8_t*)0x7fff001feec1 = t76;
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
    *(uint8_t*)0x7fff001feee7 = t77;
    *(uint8_t*)0x7fff001feee6 = t78;
    *(uint8_t*)0x7fff001feee5 = t79;
    *(uint8_t*)0x7fff001feee4 = t80;
    *(uint8_t*)0x7fff001feee3 = t81;
    *(uint8_t*)0x7fff001feee2 = t82;
    *(uint8_t*)0x7fff001feee1 = t83;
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
    *(uint8_t*)0x7fff001feeff = t84;
    *(uint8_t*)0x7fff001feefe = t85;
    *(uint8_t*)0x7fff001feefd = t86;
    *(uint8_t*)0x7fff001feefc = t87;
    *(uint8_t*)0x7fff001feefb = t88;
    *(uint8_t*)0x7fff001feefa = t89;
    *(uint8_t*)0x7fff001feef9 = t90;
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
    *(uint8_t*)0x7fff001fef0f = t91;
    *(uint8_t*)0x7fff001fef0e = t92;
    *(uint8_t*)0x7fff001fef0d = t93;
    *(uint8_t*)0x7fff001fef0c = t94;
    *(uint8_t*)0x7fff001fef0b = t95;
    *(uint8_t*)0x7fff001fef0a = t96;
    *(uint8_t*)0x7fff001fef09 = t97;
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
    *(uint8_t*)0x7fff001fef37 = t98;
    *(uint8_t*)0x7fff001fef36 = t99;
    *(uint8_t*)0x7fff001fef35 = t100;
    *(uint8_t*)0x7fff001fef34 = t101;
    *(uint8_t*)0x7fff001fef33 = t102;
    *(uint8_t*)0x7fff001fef32 = t103;
    *(uint8_t*)0x7fff001fef31 = t104;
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
    *(uint8_t*)0x7fff001fef67 = t105;
    *(uint8_t*)0x7fff001fef66 = t106;
    *(uint8_t*)0x7fff001fef65 = t107;
    *(uint8_t*)0x7fff001fef64 = t108;
    *(uint8_t*)0x7fff001fef63 = t109;
    *(uint8_t*)0x7fff001fef62 = t110;
    *(uint8_t*)0x7fff001fef61 = t111;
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
    *(uint8_t*)0x7fff001fef7f = t112;
    *(uint8_t*)0x7fff001fef7e = t113;
    *(uint8_t*)0x7fff001fef7d = t114;
    *(uint8_t*)0x7fff001fef7c = t115;
    *(uint8_t*)0x7fff001fef7b = t116;
    *(uint8_t*)0x7fff001fef7a = t117;
    *(uint8_t*)0x7fff001fef79 = t118;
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
    *(uint8_t*)0x7fff001fefbf = t119;
    *(uint8_t*)0x7fff001fefbe = t120;
    *(uint8_t*)0x7fff001fefbd = t121;
    *(uint8_t*)0x7fff001fefbc = t122;
    *(uint8_t*)0x7fff001fefbb = t123;
    *(uint8_t*)0x7fff001fefba = t124;
    *(uint8_t*)0x7fff001fefb9 = t125;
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

    // 0x1803b2552: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180ba4bfd: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180ba4c0e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1807bbcfc: push rbp
    *(uint8_t*)0x7fff001fee37 = t119;
    *(uint8_t*)0x7fff001fee36 = t120;
    *(uint8_t*)0x7fff001fee35 = t121;
    *(uint8_t*)0x7fff001fee34 = t122;
    *(uint8_t*)0x7fff001fee33 = t123;
    *(uint8_t*)0x7fff001fee32 = t124;
    *(uint8_t*)0x7fff001fee31 = t125;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1807bbd0c: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x7f;
    *(uint8_t*)0x7fff001fed42 = 0xff;
    *(uint8_t*)0x7fff001fed41 = 0xb6;
    *(uint64_t*)0x7fff001fed40 = v2792;

    // 0x1807bbd2f: cmp r11, rax
    *(bytes<0>*)<sym> = 0x125957708c377be6;

    // 0x1807bbe72: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v2826;

    // 0x1807bbe7a: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v3174;

    // 0x1807bbe8b: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v3191;

    // 0x1807bbea4: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t126;
    *(uint8_t*)0x7fff001fed66 = t127;
    *(uint8_t*)0x7fff001fed65 = t128;
    *(uint8_t*)0x7fff001fed64 = t129;
    *(uint8_t*)0x7fff001fed63 = t130;
    *(uint8_t*)0x7fff001fed62 = t131;
    *(uint8_t*)0x7fff001fed61 = t132;
    *(uint64_t*)0x7fff001fed60 = v3221;

    // 0x1807bbeb0: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t133;
    *(uint8_t*)0x7fff001fee0e = t134;
    *(uint8_t*)0x7fff001fee0d = t135;
    *(uint8_t*)0x7fff001fee0c = t136;
    *(uint8_t*)0x7fff001fee0b = t137;
    *(uint8_t*)0x7fff001fee0a = t138;
    *(uint8_t*)0x7fff001fee09 = t139;
    *(uint64_t*)0x7fff001fee08 = v3240;

    // 0x1807bbebc: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v3263;

    // 0x1807bbec3: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = 0x3d;
    *(uint8_t*)0x7fff001fed4e = 0x13;
    *(uint8_t*)0x7fff001fed4d = 0xc0;
    *(uint8_t*)0x7fff001fed4c = 0x23;
    *(uint8_t*)0x7fff001fed4b = 0x79;
    *(uint8_t*)0x7fff001fed4a = 0xe7;
    *(uint8_t*)0x7fff001fed49 = 0xc6;
    *(uint64_t*)0x7fff001fed48 = v3278;

    // 0x1807bbf19: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x178f28392bc6b802;

    // 0x1807bbf26: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3394;

    // 0x1807bbf3d: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xab46b3a3a6372c00;

    // 0x1807bbfee: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3622;

    // 0x1807bc049: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xd54dc1d611b704b8;

    // 0x1807bc07f: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3791;

    // 0x1807bc08d: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x1c;
    *(uint8_t*)0x7fff001fed5e = 0x63;
    *(uint8_t*)0x7fff001fed5d = 0xd7;
    *(uint8_t*)0x7fff001fed5c = 0x2e;
    *(uint8_t*)0x7fff001fed5b = 0xc0;
    *(uint8_t*)0x7fff001fed5a = 0xbf;
    *(uint8_t*)0x7fff001fed59 = 0x3b;
    *(uint64_t*)0x7fff001fed58 = v3820;

    // 0x1807bc0b8: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x5547b4c4e3f84575;

    // 0x1807bc0bb: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1807bc0c9: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x5547b4c4e3f84576;

    // 0x1807bc193: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4112;

    // 0x1807bc19e: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x3b;
    *(uint8_t*)0x7fff001fed7e = 0xff;
    *(uint8_t*)0x7fff001fed7d = 0x34;
    *(uint8_t*)0x7fff001fed7c = 0xfd;
    *(uint8_t*)0x7fff001fed7b = 0xf6;
    *(uint8_t*)0x7fff001fed7a = 0xde;
    *(uint8_t*)0x7fff001fed79 = 0xf7;
    *(uint64_t*)0x7fff001fed78 = v4129;

    // 0x1807bc1a5: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v4100;

    // 0x1807bc1af: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0xfe;
    *(uint8_t*)0x7fff001fede6 = 0x32;
    *(uint8_t*)0x7fff001fede5 = 0xf5;
    *(uint8_t*)0x7fff001fede4 = 0x74;
    *(uint8_t*)0x7fff001fede3 = 0x29;
    *(uint8_t*)0x7fff001fede2 = 0x40;
    *(uint8_t*)0x7fff001fede1 = 0xb0;
    *(uint64_t*)0x7fff001fede0 = v4158;

    // 0x1807bc1ba: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t140;
    *(uint8_t*)0x7fff001fedbe = t141;
    *(uint8_t*)0x7fff001fedbd = t142;
    *(uint8_t*)0x7fff001fedbc = t143;
    *(uint8_t*)0x7fff001fedbb = t144;
    *(uint8_t*)0x7fff001fedba = t145;
    *(uint8_t*)0x7fff001fedb9 = t146;
    *(uint64_t*)0x7fff001fedb8 = v4171;

    // 0x1807bc1c5: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t147;
    *(uint8_t*)0x7fff001fedae = t148;
    *(uint8_t*)0x7fff001fedad = t149;
    *(uint8_t*)0x7fff001fedac = t150;
    *(uint8_t*)0x7fff001fedab = t151;
    *(uint8_t*)0x7fff001fedaa = t152;
    *(uint8_t*)0x7fff001feda9 = t153;
    *(uint64_t*)0x7fff001feda8 = v4184;

    // 0x1807bc1d3: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t154;
    *(uint8_t*)0x7fff001fed9e = t155;
    *(uint8_t*)0x7fff001fed9d = t156;
    *(uint8_t*)0x7fff001fed9c = t157;
    *(uint8_t*)0x7fff001fed9b = t158;
    *(uint8_t*)0x7fff001fed9a = t159;
    *(uint8_t*)0x7fff001fed99 = t160;
    *(uint64_t*)0x7fff001fed98 = v4197;

    // 0x1807bc1e1: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x60;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x4;
    *(uint64_t*)0x7fff001fed88 = v4210;

    // 0x1807bc1e8: mov eax, dword ptr [rsi + 0x120]
    *(bytes<0>*)<sym> = t161;

    // 0x1807bc1ee: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t162;
    *(uint8_t*)0x7fff001feda6 = t163;
    *(uint8_t*)0x7fff001feda5 = t164;
    *(uint8_t*)0x7fff001feda4 = t165;
    *(uint8_t*)0x7fff001feda3 = t109;
    *(uint8_t*)0x7fff001feda2 = t110;
    *(uint8_t*)0x7fff001feda1 = t111;
    *(uint64_t*)0x7fff001feda0 = v4224;

    // 0x1807bc1fc: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t166;
    *(uint8_t*)0x7fff001fed6e = t167;
    *(uint8_t*)0x7fff001fed6d = t168;
    *(uint8_t*)0x7fff001fed6c = t169;
    *(uint8_t*)0x7fff001fed6b = t170;
    *(uint8_t*)0x7fff001fed6a = t171;
    *(uint8_t*)0x7fff001fed69 = t172;
    *(uint64_t*)0x7fff001fed68 = v4237;

    // 0x1807bc212: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4254;

    // 0x1807bc21a: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4267;

    // 0x1807bc22b: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4017;

    // 0x1807bc26c: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0xab;
    *(uint8_t*)0x7fff001fedc6 = 0xf6;
    *(uint8_t*)0x7fff001fedc5 = 0xd6;
    *(uint8_t*)0x7fff001fedc4 = 0x8d;
    *(uint8_t*)0x7fff001fedc3 = 0xe0;
    *(uint8_t*)0x7fff001fedc2 = 0xa5;
    *(uint8_t*)0x7fff001fedc1 = 0x63;
    *(uint64_t*)0x7fff001fedc0 = v4364;

    // 0x1807bc280: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4388;

    // 0x1807bc2b3: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0xdf;
    *(uint8_t*)0x7fff001fed96 = 0x30;
    *(uint8_t*)0x7fff001fed95 = 0x8e;
    *(uint8_t*)0x7fff001fed94 = 0x27;
    *(uint8_t*)0x7fff001fed93 = 0xb0;
    *(uint8_t*)0x7fff001fed92 = 0x20;
    *(uint8_t*)0x7fff001fed91 = 0x22;
    *(uint64_t*)0x7fff001fed90 = v4459;

    // 0x1807bc386: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4705;

    // 0x1807bc3e5: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x47e569fe8b0951f6;

    // 0x1807bc429: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = 0x38;
    *(uint8_t*)0x7fff001fedd6 = 0x7b;
    *(uint8_t*)0x7fff001fedd5 = 0xf;
    *(uint8_t*)0x7fff001fedd4 = 0x78;
    *(uint8_t*)0x7fff001fedd3 = 0x76;
    *(uint8_t*)0x7fff001fedd2 = 0xa4;
    *(uint8_t*)0x7fff001fedd1 = 0x7b;
    *(uint64_t*)0x7fff001fedd0 = v4892;

    // 0x1807bc45d: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4839;

    // 0x1807bc46b: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x5;
    *(uint8_t*)0x7fff001fee26 = 0x2c;
    *(uint8_t*)0x7fff001fee25 = 0xd;
    *(uint8_t*)0x7fff001fee24 = 0x95;
    *(uint8_t*)0x7fff001fee23 = 0xab;
    *(uint8_t*)0x7fff001fee22 = 0xae;
    *(uint8_t*)0x7fff001fee21 = 0xd1;
    *(uint64_t*)0x7fff001fee20 = v4995;

    // 0x1807bc509: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5071;

    // 0x1807bc529: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5239;

    // 0x1807bc54a: mov qword ptr [rax], rbx
    *(uint8_t*)0x7fff001fee47 = 0x5;
    *(uint8_t*)0x7fff001fee46 = 0x2c;
    *(uint8_t*)0x7fff001fee45 = 0xd;
    *(uint8_t*)0x7fff001fee44 = 0x95;
    *(uint8_t*)0x7fff001fee43 = 0xab;
    *(uint8_t*)0x7fff001fee42 = 0xae;
    *(uint8_t*)0x7fff001fee41 = 0xd1;
    *(uint64_t*)0x7fff001fee40 = v5284;

    // 0x1807bc54d: mov qword ptr [rax + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t173;
    *(uint8_t*)0x7fff001fee7e = t174;
    *(uint8_t*)0x7fff001fee7d = t175;
    *(uint8_t*)0x7fff001fee7c = t176;
    *(uint8_t*)0x7fff001fee7b = t177;
    *(uint8_t*)0x7fff001fee7a = t178;
    *(uint8_t*)0x7fff001fee79 = t179;
    *(uint64_t*)0x7fff001fee78 = v5082;

    // 0x1807bc551: mov qword ptr [rax + 0x78], r12
    *(uint8_t*)0x7fff001feebf = t180;
    *(uint8_t*)0x7fff001feebe = t181;
    *(uint8_t*)0x7fff001feebd = t182;
    *(uint8_t*)0x7fff001feebc = t183;
    *(uint8_t*)0x7fff001feebb = t184;
    *(uint8_t*)0x7fff001feeba = t185;
    *(uint8_t*)0x7fff001feeb9 = t186;
    *(uint64_t*)0x7fff001feeb8 = v5166;

    // 0x1807bc555: mov qword ptr [rax + 0x80], r9
    *(uint8_t*)0x7fff001feec7 = t187;
    *(uint8_t*)0x7fff001feec6 = t188;
    *(uint8_t*)0x7fff001feec5 = t189;
    *(uint8_t*)0x7fff001feec4 = t190;
    *(uint8_t*)0x7fff001feec3 = t191;
    *(uint8_t*)0x7fff001feec2 = t192;
    *(uint8_t*)0x7fff001feec1 = t193;
    *(uint64_t*)0x7fff001feec0 = v5225;

    // 0x1807bc55c: mov qword ptr [rax + 0xa0], r14
    *(uint8_t*)0x7fff001feee7 = t194;
    *(uint8_t*)0x7fff001feee6 = t195;
    *(uint8_t*)0x7fff001feee5 = t196;
    *(uint8_t*)0x7fff001feee4 = t197;
    *(uint8_t*)0x7fff001feee3 = t198;
    *(uint8_t*)0x7fff001feee2 = t199;
    *(uint8_t*)0x7fff001feee1 = t200;
    *(uint64_t*)0x7fff001feee0 = v5106;

    // 0x1807bc5c9: cmp rdx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807bc5d2: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807bc5d7: mov qword ptr [r9 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v5441;

    // 0x1807bc68f: cmp r11, r9
    *(bytes<0>*)<sym> = 0xff72600000000000;

    // 0x1807bc695: cmp rsi, r9
    *(bytes<0>*)<sym> = 0x6ece0000000000;

    // 0x1807bc6b8: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xfffffe19ec5b3c00;

    // 0x1807bc6c0: cmp r10, r8
    *(bytes<0>*)<sym> = 0x1110124800;

    // 0x1807bc6e6: mov qword ptr [r15 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v5919;

    // 0x1807bc78c: mov qword ptr [r15 + 0x178], rdx
    *(uint8_t*)0x7fff001fefbf = t201;
    *(uint8_t*)0x7fff001fefbe = t202;
    *(uint8_t*)0x7fff001fefbd = t203;
    *(uint8_t*)0x7fff001fefbc = t204;
    *(uint8_t*)0x7fff001fefbb = t205;
    *(uint8_t*)0x7fff001fefba = t206;
    *(uint8_t*)0x7fff001fefb9 = t207;
    *(uint64_t*)0x7fff001fefb8 = v6090;

    // 0x1807bc7ff: mov qword ptr [r15 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xfb;
    *(uint8_t*)0x7fff001fefde = 0x1e;
    *(uint8_t*)0x7fff001fefdd = 0xc0;
    *(uint8_t*)0x7fff001fefdc = 0x41;
    *(uint8_t*)0x7fff001fefdb = 0x1d;
    *(uint8_t*)0x7fff001fefda = 0x65;
    *(uint8_t*)0x7fff001fefd9 = 0x15;
    *(uint64_t*)0x7fff001fefd8 = v6203;

    // 0x1807bc83b: mov qword ptr [r15 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v6268;

    // 0x1803ec6de: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xc6;
    *(uint64_t*)0x7fff001fee38 = 0x1803ec6e3;

    // 0x1803ec6eb: call 0x18000fb76
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xc6;
    *(uint64_t*)0x7fff001feff8 = 0x1803ec6f0;

    // 0x18000fb76: push rsi
    *(uint8_t*)0x7fff001feff7 = t208;
    *(uint8_t*)0x7fff001feff6 = t209;
    *(uint8_t*)0x7fff001feff5 = t210;
    *(uint8_t*)0x7fff001feff4 = t211;
    *(uint8_t*)0x7fff001feff3 = t212;
    *(uint8_t*)0x7fff001feff2 = t213;
    *(uint8_t*)0x7fff001feff1 = t214;
    *(uint64_t*)0x7fff001feff0 = v6501;

    // 0x18000fb77: push rdi
    *(uint8_t*)0x7fff001fefef = t215;
    *(uint8_t*)0x7fff001fefee = t216;
    *(uint8_t*)0x7fff001fefed = t217;
    *(uint8_t*)0x7fff001fefec = t218;
    *(uint8_t*)0x7fff001fefeb = t219;
    *(uint8_t*)0x7fff001fefea = t220;
    *(uint8_t*)0x7fff001fefe9 = t221;
    *(uint64_t*)0x7fff001fefe8 = v6459;

    // 0x18000fb78: push rbx
    *(uint8_t*)0x7fff001fefe7 = t222;
    *(uint8_t*)0x7fff001fefe6 = t223;
    *(uint8_t*)0x7fff001fefe5 = t224;
    *(uint8_t*)0x7fff001fefe4 = t225;
    *(uint8_t*)0x7fff001fefe3 = t226;
    *(uint8_t*)0x7fff001fefe2 = t227;
    *(uint8_t*)0x7fff001fefe1 = t228;
    *(uint64_t*)0x7fff001fefe0 = v6493;

    // 0x18000fbff: test r8, rcx
    *(bytes<0>*)<sym> = t229;
```
