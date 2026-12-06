# Devirtualized pseudocode — chain bdll_1803d2f33

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d2f33` |
| seed | `0x1e8dcaf921f1aa42` |
| insns_emulated | `3379` |
| expected_insns | `808` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb34de1fdcae11ffc` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 782 |
| raw mem_writes | 5909 |
| stmts after lifting | 1757 |
| constant-only writes before fold | 1171 |
| constant-only writes after fold  | 1171 |
| byte-stores coalesced | 86 |
| stmts killed by DCE | 621 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.69 |

## Final register state (meta.final_regs)

```
   rax = 0xb34de1fdcae10c62
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb34de1fdcae11ffe
```

## CSE common sub-expressions

```
    t1 = (v2809 + v2792)
    t2 = (v2824 - v2816)
    t3 = (v2834 + v2826)
    t4 = (v2916 + v2816)
    t5 = zext<?>(v3541)
    t6 = (v4816 - v3516)
    t7 = (v4826 + v4818)
    t8 = (v4919 - v4937)
    t9 = (v4990 - v4992)
   t10 = (v5012 - v5019)
   t11 = (v5029 + v5021)
   t12 = (v4994 - v5052)
   t13 = (v5068 - v5019)
   t14 = (v5019 + v5048)
   t15 = (v5070 - v5048)
   t16 = (v5078 + v5107)
   t17 = (v5086 - v5107)
   t18 = (v5060 - v5107)
   t19 = (v5111 + v5135)
   t20 = (v5127 - v5135)
   t21 = (v5180 ^ v4992)
   t22 = (v5195 - v5197)
   t23 = (v5188 - v5213)
   t24 = (v5235 - v5213)
   t25 = (v5242 - v5229)
   t26 = (v5258 + v5250)
   t27 = (v5199 - v5268)
   t28 = zext<?>(v5284)
   t29 = (v5285 - v5213)
   t30 = (v5213 + v5229)
   t31 = (v5287 - v5229)
   t32 = (v5295 + v5305)
   t33 = (v5276 - v5305)
   t34 = (v5297 - v5305)
   t35 = (v5339 + v5365)
   t36 = (v5355 - v5365)
   t37 = (v5406 - v5399)
   t38 = (v5416 + v5408)
   t39 = (v5428 + v5476)
   t40 = (v5581 ^ v5573)
   t41 = -(v5583)
   t42 = (v6414 - v6446)
   t43 = (v6448 + v6439)
   t44 = (v6446 + v6474)
   t45 = (v6464 - v6474)
   t46 = extract<63:56>(v2059)
   t47 = extract<55:48>(v2059)
   t48 = extract<47:40>(v2059)
   t49 = extract<39:32>(v2059)
   t50 = extract<31:24>(v2059)
   t51 = extract<23:16>(v2059)
   t52 = extract<15:8>(v2059)
   t53 = extract<63:56>(v2050)
   t54 = extract<55:48>(v2050)
   t55 = extract<47:40>(v2050)
   t56 = extract<39:32>(v2050)
   t57 = extract<31:24>(v2050)
   t58 = extract<23:16>(v2050)
   t59 = extract<15:8>(v2050)
   t60 = extract<63:56>(v2056)
   t61 = extract<55:48>(v2056)
   t62 = extract<47:40>(v2056)
   t63 = extract<39:32>(v2056)
   t64 = extract<31:24>(v2056)
   t65 = extract<23:16>(v2056)
   t66 = extract<15:8>(v2056)
   t67 = extract<63:56>(v2048)
   t68 = extract<55:48>(v2048)
   t69 = extract<47:40>(v2048)
   t70 = extract<39:32>(v2048)
   t71 = extract<31:24>(v2048)
   t72 = extract<23:16>(v2048)
   t73 = extract<15:8>(v2048)
   t74 = extract<63:56>(v2049)
   t75 = extract<55:48>(v2049)
   t76 = extract<47:40>(v2049)
   t77 = extract<39:32>(v2049)
   t78 = extract<31:24>(v2049)
   t79 = extract<23:16>(v2049)
   t80 = extract<15:8>(v2049)
   t81 = extract<63:56>(v2055)
   t82 = extract<55:48>(v2055)
   t83 = extract<47:40>(v2055)
   t84 = extract<39:32>(v2055)
   t85 = extract<31:24>(v2055)
   t86 = extract<23:16>(v2055)
   t87 = extract<15:8>(v2055)
   t88 = extract<63:56>(v2054)
   t89 = extract<55:48>(v2054)
   t90 = extract<47:40>(v2054)
   t91 = extract<39:32>(v2054)
   t92 = extract<31:24>(v2054)
   t93 = extract<23:16>(v2054)
   t94 = extract<15:8>(v2054)
   t95 = extract<63:56>(v2051)
   t96 = extract<55:48>(v2051)
   t97 = extract<47:40>(v2051)
   t98 = extract<39:32>(v2051)
   t99 = extract<31:24>(v2051)
  t100 = extract<23:16>(v2051)
  t101 = extract<15:8>(v2051)
  t102 = extract<63:56>(v2247)
  t103 = extract<55:48>(v2247)
  t104 = extract<47:40>(v2247)
  t105 = extract<39:32>(v2247)
  t106 = extract<31:24>(v2247)
  t107 = extract<23:16>(v2247)
  t108 = extract<15:8>(v2247)
  t109 = extract<63:56>(v2058)
  t110 = extract<55:48>(v2058)
  t111 = extract<47:40>(v2058)
  t112 = extract<39:32>(v2058)
  t113 = extract<31:24>(v2058)
  t114 = extract<23:16>(v2058)
  t115 = extract<15:8>(v2058)
  t116 = extract<63:56>(v2053)
  t117 = extract<55:48>(v2053)
  t118 = extract<47:40>(v2053)
  t119 = extract<39:32>(v2053)
  t120 = extract<31:24>(v2053)
  t121 = extract<23:16>(v2053)
  t122 = extract<15:8>(v2053)
  t123 = extract<63:56>(v2057)
  t124 = extract<55:48>(v2057)
  t125 = extract<47:40>(v2057)
  t126 = extract<39:32>(v2057)
  t127 = extract<31:24>(v2057)
  t128 = extract<23:16>(v2057)
  t129 = extract<15:8>(v2057)
  t130 = extract<63:56>(v2792)
  t131 = extract<55:48>(v2792)
  t132 = extract<47:40>(v2792)
  t133 = extract<39:32>(v2792)
  t134 = extract<31:24>(v2792)
  t135 = extract<23:16>(v2792)
  t136 = extract<15:8>(v2792)
  t137 = extract<63:56>(v2920)
  t138 = extract<55:48>(v2920)
  t139 = extract<47:40>(v2920)
  t140 = extract<39:32>(v2920)
  t141 = extract<31:24>(v2920)
  t142 = extract<23:16>(v2920)
  t143 = extract<15:8>(v2920)
  t144 = (0xec6c7843 * extract<31:0>(v2057))
  t145 = extract<63:56>(v3542)
  t146 = extract<55:48>(v3542)
  t147 = extract<47:40>(v3542)
  t148 = extract<39:32>(v3542)
  t149 = extract<31:24>(v3541)
  t150 = extract<23:16>(v3541)
  t151 = extract<15:8>(v3541)
  t152 = extract<31:0>(v2792)
  t153 = extract<63:56>(v5480)
  t154 = extract<55:48>(v5480)
  t155 = extract<47:40>(v5480)
  t156 = extract<39:32>(v5480)
  t157 = extract<31:24>(v5480)
  t158 = extract<23:16>(v5480)
  t159 = extract<15:8>(v5480)
  t160 = extract<63:56>(v5660)
  t161 = extract<55:48>(v5660)
  t162 = extract<47:40>(v5660)
  t163 = extract<39:32>(v5660)
  t164 = extract<31:24>(v5660)
  t165 = extract<23:16>(v5660)
  t166 = extract<15:8>(v5660)
  t167 = extract<63:56>(v5159)
  t168 = extract<55:48>(v5159)
  t169 = extract<47:40>(v5159)
  t170 = extract<39:32>(v5159)
  t171 = extract<31:24>(v5159)
  t172 = extract<23:16>(v5159)
  t173 = extract<15:8>(v5159)
  t174 = extract<63:56>(v5389)
  t175 = extract<55:48>(v5389)
  t176 = extract<47:40>(v5389)
  t177 = extract<39:32>(v5389)
  t178 = extract<31:24>(v5389)
  t179 = extract<23:16>(v5389)
  t180 = extract<15:8>(v5389)
  t181 = extract<63:56>(v6380)
  t182 = extract<55:48>(v6380)
  t183 = extract<47:40>(v6380)
  t184 = extract<39:32>(v6380)
  t185 = extract<31:24>(v6380)
  t186 = extract<23:16>(v6380)
  t187 = extract<15:8>(v6380)
  t188 = extract<63:56>(v6500)
  t189 = extract<55:48>(v6500)
  t190 = extract<47:40>(v6500)
  t191 = extract<39:32>(v6500)
  t192 = extract<31:24>(v6500)
  t193 = extract<23:16>(v6500)
  t194 = extract<15:8>(v6500)
  t195 = extract<7:0>(v6886)
  t196 = (0x2 * extract<7:0>(v6886))
  t197 = (0x3 * extract<7:0>(v6886))
  t198 = (0x4 * extract<7:0>(v6886))
  t199 = (0x5 * extract<7:0>(v6886))
  t200 = (0x6 * extract<7:0>(v6886))
  t201 = (0x7 * extract<7:0>(v6886))
  t202 = (0x8 * extract<7:0>(v6886))
  t203 = (0x9 * extract<7:0>(v6886))
  t204 = (0xa * extract<7:0>(v6886))
  t205 = (0xb * extract<7:0>(v6886))
  t206 = (0xc * extract<7:0>(v6886))
  t207 = (0xd * extract<7:0>(v6886))
  t208 = (0xe * extract<7:0>(v6886))
  t209 = (0xf * extract<7:0>(v6886))
  t210 = (0x10 * extract<7:0>(v6886))
  t211 = (0x11 * extract<7:0>(v6886))
  t212 = (0x12 * extract<7:0>(v6886))
  t213 = (0x13 * extract<7:0>(v6886))
  t214 = (0x14 * extract<7:0>(v6886))
  t215 = (0x15 * extract<7:0>(v6886))
  t216 = (0x16 * extract<7:0>(v6886))
  t217 = (0x17 * extract<7:0>(v6886))
  t218 = (0x18 * extract<7:0>(v6886))
  t219 = (0x19 * extract<7:0>(v6886))
  t220 = (0x1a * extract<7:0>(v6886))
  t221 = (0x1b * extract<7:0>(v6886))
  t222 = (0x1c * extract<7:0>(v6886))
  t223 = (0x1d * extract<7:0>(v6886))
  t224 = (0x1e * extract<7:0>(v6886))
  t225 = (0x1f * extract<7:0>(v6886))
  t226 = (0x20 * extract<7:0>(v6886))
  t227 = (0x21 * extract<7:0>(v6886))
  t228 = (0x22 * extract<7:0>(v6886))
  t229 = (0x23 * extract<7:0>(v6886))
  t230 = (0x24 * extract<7:0>(v6886))
  t231 = (0x25 * extract<7:0>(v6886))
  t232 = (0x26 * extract<7:0>(v6886))
  t233 = (0x27 * extract<7:0>(v6886))
  t234 = (0x28 * extract<7:0>(v6886))
  t235 = (0x29 * extract<7:0>(v6886))
  t236 = (0x2a * extract<7:0>(v6886))
  t237 = (0x2b * extract<7:0>(v6886))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180e73836: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18070e9a1: mov rbp, rsp
    rbp = v2770;

    // 0x18070e9ab: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x18070e9b7: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x18070e9cc: add rcx, rax
    rcx = t1;

    // 0x18070e9d6: sub rax, rcx
    rax = t2;

    // 0x18070e9e3: add rdi, rax
    rdi = t3;

    // 0x18070ea0a: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2411;

    // 0x18070ea3c: imul rax, rdi
    rax = v2836;

    // 0x18070ea40: add rax, rcx
    rax = t4;

    // 0x18070ea6b: mov r11, rsi
    r11 = v2874;

    // 0x18070ea6e: xor r11, r10
    r11 = v2950;

    // 0x18070ea75: mov rcx, r11
    rcx = v2961;

    // 0x18070ea7c: mov rdi, r11
    rdi = v2961;

    // 0x18070eaa1: mov r10, rsi
    r10 = v2874;

    // 0x18070eaa4: xor r10, r9
    r10 = v3020;

    // 0x18070eaab: mov rcx, r10
    rcx = v3031;

    // 0x18070eab2: mov r11, r10
    r11 = v3031;

    // 0x18070eadd: mov r11, rsi
    r11 = v2874;

    // 0x18070eae0: xor r11, r9
    r11 = v3087;

    // 0x18070eae7: mov rcx, r11
    rcx = v3098;

    // 0x18070eaee: mov r14, r11
    r14 = v3098;

    // 0x18070eb23: mov r11, rsi
    r11 = v2874;

    // 0x18070eb26: xor r11, r10
    r11 = v3170;

    // 0x18070eb2d: mov rcx, r11
    rcx = v3181;

    // 0x18070eb34: mov r14, r11
    r14 = v3181;

    // 0x18070eb64: mov r11, rsi
    r11 = v2874;

    // 0x18070eb67: xor r11, r10
    r11 = v3247;

    // 0x18070eb6e: mov rcx, r11
    rcx = v3258;

    // 0x18070eb75: mov r14, r11
    r14 = v3258;

    // 0x18070eba3: mov r10, rsi
    r10 = v2874;

    // 0x18070eba6: xor r10, r11
    r10 = v3322;

    // 0x18070ebad: mov rcx, r10
    rcx = v3333;

    // 0x18070ebb4: mov rdi, r10
    rdi = v3333;

    // 0x18070ebcb: mov r15, rsi
    r15 = v2874;

    // 0x18070ebce: xor r15, r14
    r15 = v3369;

    // 0x18070ebd5: mov rcx, r15
    rcx = v3380;

    // 0x18070ebdc: mov r10, r15
    r10 = v3380;

    // 0x18070ebfe: mov r14, rsi
    r14 = v2874;

    // 0x18070ec01: xor r14, r11
    r14 = v3431;

    // 0x18070ec08: mov rcx, r14
    rcx = v3442;

    // 0x18070ec0f: mov r15, r14
    r15 = v3442;

    // 0x18070ec63: imul r11d, dword ptr [r12 + 0x178]
    r11 = t5;

    // 0x18070ec82: add rdx, qword ptr [r12 + 0x50]
    rdx = v2234;

    // 0x18070eca5: sub r11, r9
    r11 = v3617;

    // 0x18070eca8: imul r11, rax
    r11 = v3619;

    // 0x18070ecc1: mov r12, rsi
    r12 = v2874;

    // 0x18070ecc4: xor r12, r15
    r12 = v3640;

    // 0x18070eccb: mov rcx, r12
    rcx = v3662;

    // 0x18070ecd2: mov r13, r12
    r13 = v3662;

    // 0x18070ed05: mov r15, rsi
    r15 = v2874;

    // 0x18070ed08: xor r15, r14
    r15 = v3735;

    // 0x18070ed0f: mov rcx, r15
    rcx = v3746;

    // 0x18070ed16: mov rdx, r15
    rdx = v3746;

    // 0x18070ed3a: add r11, r9
    r11 = v3627;

    // 0x18070ed3d: mov rcx, rdx
    rcx = v3806;

    // 0x18070ed54: add r9, r11
    r9 = v3824;

    // 0x18070ed61: mov rbx, rsi
    rbx = v2874;

    // 0x18070ed64: xor rbx, r10
    rbx = v3864;

    // 0x18070ed6b: mov rcx, rbx
    rcx = v3875;

    // 0x18070ed72: mov r11, rbx
    r11 = v3875;

    // 0x18070ed86: mov r15, rsi
    r15 = v2874;

    // 0x18070ed89: xor r15, r14
    r15 = v3904;

    // 0x18070ed90: mov rcx, r15
    rcx = v3915;

    // 0x18070ed97: mov r12, r15
    r12 = v3915;

    // 0x18070edc9: mov r14, rsi
    r14 = v2874;

    // 0x18070edcc: xor r14, r10
    r14 = v3982;

    // 0x18070edd3: mov rcx, r14
    rcx = v3993;

    // 0x18070edda: mov r15, r14
    r15 = v3993;

    // 0x18070edfb: mov rdx, r8
    rdx = v2805;

    // 0x18070ee1d: imul r10, rax
    r10 = v4064;

    // 0x18070ee31: mov r15, rsi
    r15 = v2874;

    // 0x18070ee34: xor r15, r14
    r15 = v4098;

    // 0x18070ee3b: mov rcx, r15
    rcx = v4109;

    // 0x18070ee42: mov r12, r15
    r12 = v4109;

    // 0x18070ee49: shr r12, cl
    r12 = v4124;

    // 0x18070ee81: mov rbx, rsi
    rbx = v2874;

    // 0x18070ee84: xor rbx, r8
    rbx = v4197;

    // 0x18070ee8b: mov rcx, rbx
    rcx = v4208;

    // 0x18070ee92: mov r14, rbx
    r14 = v4208;

    // 0x18070eedb: mov r15, rsi
    r15 = v2874;

    // 0x18070eede: xor r15, r11
    r15 = v4308;

    // 0x18070eee5: mov rcx, r15
    rcx = v4319;

    // 0x18070eeec: mov r14, r15
    r14 = v4319;

    // 0x18070ef07: mov r12, rsi
    r12 = v2874;

    // 0x18070ef0a: xor r12, r15
    r12 = v4359;

    // 0x18070ef11: mov rcx, r12
    rcx = v4370;

    // 0x18070ef18: mov r11, r12
    r11 = v4370;

    // 0x18070ef36: mov r12, rsi
    r12 = v2874;

    // 0x18070ef39: xor r12, r15
    r12 = v4417;

    // 0x18070ef40: mov rcx, r12
    rcx = v4428;

    // 0x18070ef47: mov r13, r12
    r13 = v4428;

    // 0x18070ef7b: lea r14, [r10 + r8]
    r14 = v4085;

    // 0x18070ef97: imul r15, rax
    r15 = v4514;

    // 0x18070efac: mov rdx, rsi
    rdx = v2874;

    // 0x18070efb3: xor rdx, r13
    rdx = v4548;

    // 0x18070efba: mov rcx, rdx
    rcx = v4570;

    // 0x18070efc1: mov rax, rdx
    rax = v4570;

    // 0x18070eff0: mov r12, rdx
    r12 = v4645;

    // 0x18070effd: xor rsi, rax
    rsi = v4654;

    // 0x18070f004: mov rcx, rsi
    rcx = v4663;

    // 0x18070f00b: mov rbx, rsi
    rbx = v4663;

    // 0x18070f025: sub rbx, r8
    rbx = v4718;

    // 0x18070f038: mov r11, qword ptr [rbp - 0x28]
    r11 = v2673;

    // 0x18070f03c: mov rcx, qword ptr [r11]
    rcx = v2710;

    // 0x18070f05d: add rcx, rax
    rcx = v4785;

    // 0x18070f064: mov rax, qword ptr [r11 + 0x38]
    rax = v2050;

    // 0x18070f068: sub rax, rdi
    rax = t6;

    // 0x18070f075: add rcx, rax
    rcx = t7;

    // 0x18070f078: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4049;

    // 0x18070f089: mov rbx, qword ptr [rbp - 0x58]
    rbx = v4179;

    // 0x18070f08d: or rax, rbx
    rax = v4858;

    // 0x18070f0a5: mov r14, rsi
    r14 = v4836;

    // 0x18070f0ab: sub rdx, rax
    rdx = v4893;

    // 0x18070f0bb: sub rcx, rax
    rcx = v4828;

    // 0x18070f0be: add rax, rdi
    rax = v3516;

    // 0x18070f0c1: mov r13, qword ptr [rbp - 0x10]
    r13 = v4522;

    // 0x18070f0c5: imul rsi, r13
    rsi = v4911;

    // 0x18070f0c9: sub rcx, rsi
    rcx = t8;

    // 0x18070f0e0: add rdx, rcx
    rdx = v4959;

    // 0x18070f0e7: mov r15, qword ptr [r11 + 0x78]
    r15 = v2048;

    // 0x18070f0eb: mov rsi, qword ptr [r11 + 0xa0]
    rsi = v2055;

    // 0x18070f0f2: sub r15, rsi
    r15 = t9;

    // 0x18070f0f5: mov r9, qword ptr [rbp - 0x60]
    r9 = v3287;

    // 0x18070f0f9: mov rax, r9
    rax = v5002;

    // 0x18070f10d: lea rdx, [rax + rsi]
    rdx = v4992;

    // 0x18070f111: sub rcx, rdx
    rcx = t10;

    // 0x18070f11e: add r8, rcx
    r8 = t11;

    // 0x18070f121: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3777;

    // 0x18070f125: or rdi, qword ptr [rbp - 0x38]
    rdi = v3599;

    // 0x18070f129: imul r8, rdi
    r8 = v5031;

    // 0x18070f12d: add rax, r8
    rax = v5048;

    // 0x18070f130: sub r15, rax
    r15 = t12;

    // 0x18070f133: mov rax, qword ptr [r11 + 0xb8]
    rax = v2054;

    // 0x18070f13a: sub rax, rdx
    rax = t13;

    // 0x18070f13d: add rdx, r8
    rdx = t14;

    // 0x18070f140: sub rax, r8
    rax = t15;

    // 0x18070f143: mov rcx, rbx
    rcx = v4858;

    // 0x18070f146: mov r10, qword ptr [rbp - 0x50]
    r10 = v4072;

    // 0x18070f14a: or rcx, r10
    rcx = v5096;

    // 0x18070f14d: mov r8, r15
    r8 = v5060;

    // 0x18070f150: imul r8, rcx
    r8 = v5105;

    // 0x18070f154: add rdx, r8
    rdx = t16;

    // 0x18070f157: sub rax, r8
    rax = t17;

    // 0x18070f15a: sub r15, r8
    r15 = t18;

    // 0x18070f15d: imul rax, r13
    rax = v5119;

    // 0x18070f161: add rdx, rax
    rdx = t19;

    // 0x18070f164: sub r15, rax
    r15 = t20;

    // 0x18070f16b: add r15, rdx
    r15 = v5139;

    // 0x18070f178: mov r13, r14
    r13 = v4891;

    // 0x18070f18b: xor r8, rsi
    r8 = t21;

    // 0x18070f18e: mov r14, qword ptr [r11 + 0x80]
    r14 = v2049;

    // 0x18070f195: mov rsi, qword ptr [r11 + 0xf0]
    rsi = v2247;

    // 0x18070f19c: sub r14, rsi
    r14 = t22;

    // 0x18070f19f: mov rax, r9
    rax = v5002;

    // 0x18070f1a6: add rsi, rax
    rsi = v5197;

    // 0x18070f1a9: sub r8, rsi
    r8 = t23;

    // 0x18070f1ac: imul r8, rdi
    r8 = v5221;

    // 0x18070f1bd: sub rdx, rsi
    rdx = t24;

    // 0x18070f1c0: sub rdx, r8
    rdx = t25;

    // 0x18070f1cd: add rdi, rdx
    rdi = t26;

    // 0x18070f1d0: add rax, r8
    rax = v5229;

    // 0x18070f1d3: sub r14, rax
    r14 = t27;

    // 0x18070f1d6: mov eax, dword ptr [rbp - 0x20]
    rax = t28;

    // 0x18070f1d9: sub rax, rsi
    rax = t29;

    // 0x18070f1dc: lea rdx, [rsi + r8]
    rdx = t30;

    // 0x18070f1e0: sub rax, r8
    rax = t31;

    // 0x18070f1e3: imul rdi, r10
    rdi = v5260;

    // 0x18070f1e7: add rdx, rdi
    rdx = t32;

    // 0x18070f1ea: sub r14, rdi
    r14 = t33;

    // 0x18070f1ed: sub rax, rdi
    rax = t34;

    // 0x18070f1f0: mov rsi, r14
    rsi = v5317;

    // 0x18070f1f7: add rdx, rsi
    rdx = v5309;

    // 0x18070f1fa: sub rax, rsi
    rax = v5325;

    // 0x18070f1fd: sub r14, rsi
    r14 = v5317;

    // 0x18070f200: mov r10, qword ptr [rbp - 0x10]
    r10 = v4522;

    // 0x18070f204: imul rax, r10
    rax = v5347;

    // 0x18070f208: add rdx, rax
    rdx = t35;

    // 0x18070f20b: sub r14, rax
    r14 = t36;

    // 0x18070f212: add r14, rdx
    r14 = v5369;

    // 0x18070f222: mov rdx, qword ptr [r11 + 0xc8]
    rdx = v2051;

    // 0x18070f229: sub rdx, rax
    rdx = t37;

    // 0x18070f236: add rsi, rdx
    rsi = t38;

    // 0x18070f246: mov rdx, r10
    rdx = v5363;

    // 0x18070f249: or rdx, r12
    rdx = v5436;

    // 0x18070f250: mov rbx, qword ptr [rbp - 8]
    rbx = v4860;

    // 0x18070f254: or rdx, rbx
    rdx = v5438;

    // 0x18070f25b: imul rsi, rdx
    rsi = v5418;

    // 0x18070f25f: add r8, rsi
    r8 = t39;

    // 0x18070f26a: or r10, r9
    r10 = v5499;

    // 0x18070f26d: or r10, qword ptr [rbp - 0x30]
    r10 = v5506;

    // 0x18070f271: or r10, rcx
    r10 = v5513;

    // 0x18070f27b: mov r9, qword ptr [rbp - 0x18]
    r9 = v2874;

    // 0x18070f282: mov rcx, rdx
    rcx = v5527;

    // 0x18070f285: sub rcx, rax
    rcx = v5533;

    // 0x18070f288: or r10, r12
    r10 = v5520;

    // 0x18070f28b: imul r10, rcx
    r10 = v5535;

    // 0x18070f28f: add r10, rax
    r10 = v5550;

    // 0x18070f2ac: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3542;

    // 0x18070f2b0: xor rdi, rcx
    rdi = t40;

    // 0x18070f2b3: mov rax, r9
    rax = v5529;

    // 0x18070f2bd: mov r11, r9
    r11 = v5529;

    // 0x18070f2d1: mov rax, rdi
    rax = v5583;

    // 0x18070f2d4: sub r11, rdi
    r11 = t41;

    // 0x18070f2d7: mov rdi, rbx
    rdi = v5456;

    // 0x18070f2e2: add rax, rdi
    rax = v5633;

    // 0x18070f2fd: mov rax, rdx
    rax = v5527;

    // 0x18070f349: mov r8, r9
    r8 = v5740;

    // 0x18070f374: or rcx, rax
    rcx = v5901;

    // 0x18070f392: mov rax, rcx
    rax = v5924;

    // 0x18070f398: mov rdi, rax
    rdi = v5935;

    // 0x18070f39b: mov r8, rdx
    r8 = v5936;

    // 0x18070f3b6: mov rax, rsi
    rax = v5917;

    // 0x18070f3bc: mov r13, rax
    r13 = v5968;

    // 0x18070f3bf: mov r9, rdx
    r9 = v5969;

    // 0x18070f3cb: mov rax, qword ptr [rbp - 0x28]
    rax = v2673;

    // 0x18070f3e4: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2920;

    // 0x18070f3eb: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v2990;

    // 0x18070f41f: mov r8, r13
    r8 = v5985;

    // 0x18070f42b: mov rcx, r13
    rcx = v5985;

    // 0x18070f461: mov rax, r13
    rax = v5985;

    // 0x18070f49f: mov r12, qword ptr [rbp - 0x28]
    r12 = v2673;

    // 0x18070f4a3: mov rbx, qword ptr [rbp - 0x80]
    rbx = v4797;

    // 0x18070f4ab: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4971;

    // 0x18070f4c1: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5480;

    // 0x18070f4ef: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5660;

    // 0x18070f4f3: sub rsi, rcx
    rsi = t42;

    // 0x18070f4f6: add rsi, rax
    rsi = t43;

    // 0x18070f4f9: sub r11, qword ptr [rbp - 8]
    r11 = v5635;

    // 0x18070f4fd: mov r9, qword ptr [rbp - 0x10]
    r9 = v4522;

    // 0x18070f501: imul rsi, r9
    rsi = v6456;

    // 0x18070f505: add rcx, rsi
    rcx = t44;

    // 0x18070f508: sub r11, rsi
    r11 = t45;

    // 0x18070f50b: mov r10, qword ptr [rbp - 0x70]
    r10 = v4652;

    // 0x18070f513: add r11, rcx
    r11 = v6478;

    // 0x18070f52c: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6003;

    // 0x18070f540: imul rcx, qword ptr [rbp - 0x20]
    rcx = v6540;

    // 0x18070f596: add rax, rcx
    rax = v6616;

    // 0x18070f599: imul rax, qword ptr [rbp - 0x38]
    rax = v6618;

    // 0x18070f5b3: sub rcx, rdx
    rcx = v6630;

    // 0x18070f5c3: imul rsi, qword ptr [rbp - 0x50]
    rsi = v6662;

    // 0x18070f5dd: sub rcx, rdi
    rcx = v6674;

    // 0x18070f5ed: imul r8, r9
    r8 = v6706;

    // 0x18070f60c: add rax, rdx
    rax = v6740;

    // 0x18070f612: add rax, rdi
    rax = v6756;

    // 0x18070f618: add rax, r9
    rax = v6772;

    // 0x18070f632: pop rbp
    rbp = v2057;

    // 0x1803d5e6c: mov rsp, r12
    rsp = v6330;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6345;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5159;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5389;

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
    r9 = v6380;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v5554;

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
    rax = v6500;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v6562;

    // 0x1803d5e7c: call rax
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t46;
    *(uint8_t*)0x7fff001fee4e = t47;
    *(uint8_t*)0x7fff001fee4d = t48;
    *(uint8_t*)0x7fff001fee4c = t49;
    *(uint8_t*)0x7fff001fee4b = t50;
    *(uint8_t*)0x7fff001fee4a = t51;
    *(uint8_t*)0x7fff001fee49 = t52;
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
    *(uint8_t*)0x7fff001fee7f = t53;
    *(uint8_t*)0x7fff001fee7e = t54;
    *(uint8_t*)0x7fff001fee7d = t55;
    *(uint8_t*)0x7fff001fee7c = t56;
    *(uint8_t*)0x7fff001fee7b = t57;
    *(uint8_t*)0x7fff001fee7a = t58;
    *(uint8_t*)0x7fff001fee79 = t59;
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
    *(uint8_t*)0x7fff001fee27 = t60;
    *(uint8_t*)0x7fff001fee26 = t61;
    *(uint8_t*)0x7fff001fee25 = t62;
    *(uint8_t*)0x7fff001fee24 = t63;
    *(uint8_t*)0x7fff001fee23 = t64;
    *(uint8_t*)0x7fff001fee22 = t65;
    *(uint8_t*)0x7fff001fee21 = t66;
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
    *(uint8_t*)0x7fff001feebf = t67;
    *(uint8_t*)0x7fff001feebe = t68;
    *(uint8_t*)0x7fff001feebd = t69;
    *(uint8_t*)0x7fff001feebc = t70;
    *(uint8_t*)0x7fff001feebb = t71;
    *(uint8_t*)0x7fff001feeba = t72;
    *(uint8_t*)0x7fff001feeb9 = t73;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t74;
    *(uint8_t*)0x7fff001feec6 = t75;
    *(uint8_t*)0x7fff001feec5 = t76;
    *(uint8_t*)0x7fff001feec4 = t77;
    *(uint8_t*)0x7fff001feec3 = t78;
    *(uint8_t*)0x7fff001feec2 = t79;
    *(uint8_t*)0x7fff001feec1 = t80;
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
    *(uint8_t*)0x7fff001feee7 = t81;
    *(uint8_t*)0x7fff001feee6 = t82;
    *(uint8_t*)0x7fff001feee5 = t83;
    *(uint8_t*)0x7fff001feee4 = t84;
    *(uint8_t*)0x7fff001feee3 = t85;
    *(uint8_t*)0x7fff001feee2 = t86;
    *(uint8_t*)0x7fff001feee1 = t87;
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
    *(uint8_t*)0x7fff001feeff = t88;
    *(uint8_t*)0x7fff001feefe = t89;
    *(uint8_t*)0x7fff001feefd = t90;
    *(uint8_t*)0x7fff001feefc = t91;
    *(uint8_t*)0x7fff001feefb = t92;
    *(uint8_t*)0x7fff001feefa = t93;
    *(uint8_t*)0x7fff001feef9 = t94;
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
    *(uint8_t*)0x7fff001fef0f = t95;
    *(uint8_t*)0x7fff001fef0e = t96;
    *(uint8_t*)0x7fff001fef0d = t97;
    *(uint8_t*)0x7fff001fef0c = t98;
    *(uint8_t*)0x7fff001fef0b = t99;
    *(uint8_t*)0x7fff001fef0a = t100;
    *(uint8_t*)0x7fff001fef09 = t101;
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
    *(uint8_t*)0x7fff001fef37 = t102;
    *(uint8_t*)0x7fff001fef36 = t103;
    *(uint8_t*)0x7fff001fef35 = t104;
    *(uint8_t*)0x7fff001fef34 = t105;
    *(uint8_t*)0x7fff001fef33 = t106;
    *(uint8_t*)0x7fff001fef32 = t107;
    *(uint8_t*)0x7fff001fef31 = t108;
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
    *(uint8_t*)0x7fff001fef67 = t109;
    *(uint8_t*)0x7fff001fef66 = t110;
    *(uint8_t*)0x7fff001fef65 = t111;
    *(uint8_t*)0x7fff001fef64 = t112;
    *(uint8_t*)0x7fff001fef63 = t113;
    *(uint8_t*)0x7fff001fef62 = t114;
    *(uint8_t*)0x7fff001fef61 = t115;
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
    *(uint8_t*)0x7fff001fef7f = t116;
    *(uint8_t*)0x7fff001fef7e = t117;
    *(uint8_t*)0x7fff001fef7d = t118;
    *(uint8_t*)0x7fff001fef7c = t119;
    *(uint8_t*)0x7fff001fef7b = t120;
    *(uint8_t*)0x7fff001fef7a = t121;
    *(uint8_t*)0x7fff001fef79 = t122;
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
    *(uint8_t*)0x7fff001fefbf = t123;
    *(uint8_t*)0x7fff001fefbe = t124;
    *(uint8_t*)0x7fff001fefbd = t125;
    *(uint8_t*)0x7fff001fefbc = t126;
    *(uint8_t*)0x7fff001fefbb = t127;
    *(uint8_t*)0x7fff001fefba = t128;
    *(uint8_t*)0x7fff001fefb9 = t129;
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

    // 0x1803d2f4a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180e73847: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180e73858: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18070e9a0: push rbp
    *(uint8_t*)0x7fff001fee37 = t123;
    *(uint8_t*)0x7fff001fee36 = t124;
    *(uint8_t*)0x7fff001fee35 = t125;
    *(uint8_t*)0x7fff001fee34 = t126;
    *(uint8_t*)0x7fff001fee33 = t127;
    *(uint8_t*)0x7fff001fee32 = t128;
    *(uint8_t*)0x7fff001fee31 = t129;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18070e9b3: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t130;
    *(uint8_t*)0x7fff001fee16 = t131;
    *(uint8_t*)0x7fff001fee15 = t132;
    *(uint8_t*)0x7fff001fee14 = t133;
    *(uint8_t*)0x7fff001fee13 = t134;
    *(uint8_t*)0x7fff001fee12 = t135;
    *(uint8_t*)0x7fff001fee11 = t136;
    *(uint64_t*)0x7fff001fee10 = v2792;

    // 0x18070e9f0: cmp r8, rax
    *(bytes<0>*)<sym> = 0x8b3ae09fa9383e1d;

    // 0x18070ea01: cmp r8, rax
    *(bytes<0>*)<sym> = 0x8b3ae09fa9383e1e;

    // 0x18070ea1e: cmp r8, r9
    *(bytes<0>*)<sym> = 0xbef9b40ab6234d02;

    // 0x18070ea2e: cmp r8, r9
    *(bytes<0>*)<sym> = 0xbef9b40ab6234d01;

    // 0x18070ea43: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t137;
    *(uint8_t*)0x7fff001fed8e = t138;
    *(uint8_t*)0x7fff001fed8d = t139;
    *(uint8_t*)0x7fff001fed8c = t140;
    *(uint8_t*)0x7fff001fed8b = t141;
    *(uint8_t*)0x7fff001fed8a = t142;
    *(uint8_t*)0x7fff001fed89 = t143;
    *(uint64_t*)0x7fff001fed88 = v2920;

    // 0x18070ea89: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0xba;
    *(uint8_t*)0x7fff001fed96 = 0x87;
    *(uint8_t*)0x7fff001fed95 = 0xd4;
    *(uint8_t*)0x7fff001fed94 = 0xe6;
    *(uint8_t*)0x7fff001fed93 = 0x2f;
    *(uint8_t*)0x7fff001fed92 = 0x58;
    *(uint8_t*)0x7fff001fed91 = 0x91;
    *(uint64_t*)0x7fff001fed90 = v2990;

    // 0x18070eb54: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x4c652405431dd28e;

    // 0x18070ec63: imul r11d, dword ptr [r12 + 0x178]
    *(bytes<0>*)<sym> = t144;

    // 0x18070ec6c: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = t145;
    *(uint8_t*)0x7fff001fedf6 = t146;
    *(uint8_t*)0x7fff001fedf5 = t147;
    *(uint8_t*)0x7fff001fedf4 = t148;
    *(uint8_t*)0x7fff001fedf3 = t149;
    *(uint8_t*)0x7fff001fedf2 = t150;
    *(uint8_t*)0x7fff001fedf1 = t151;
    *(uint64_t*)0x7fff001fedf0 = v3542;

    // 0x18070ec7a: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3287;

    // 0x18070ec87: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x7f;
    *(uint8_t*)0x7fff001fed9a = 0xff;
    *(uint8_t*)0x7fff001fed99 = 0xb6;
    *(uint64_t*)0x7fff001fed98 = v3574;

    // 0x18070ec97: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3599;

    // 0x18070ecbd: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x7f;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x1f;
    *(uint8_t*)0x7fff001fee09 = 0xee;
    *(uint64_t*)0x7fff001fee08 = v2673;

    // 0x18070ecf5: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x5bf1d41320c4d2e5;

    // 0x18070ed25: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3777;

    // 0x18070ed33: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x81;
    *(uint8_t*)0x7fff001feda6 = 0xe3;
    *(uint8_t*)0x7fff001feda5 = 0xf1;
    *(uint8_t*)0x7fff001feda4 = 0x61;
    *(uint8_t*)0x7fff001feda3 = 0x91;
    *(uint8_t*)0x7fff001feda2 = 0x7b;
    *(uint8_t*)0x7fff001feda1 = 0x67;
    *(uint64_t*)0x7fff001feda0 = v3806;

    // 0x18070ee19: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4072;

    // 0x18070ee63: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x7672ec7d85147a8;

    // 0x18070ee73: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4179;

    // 0x18070eec7: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x22ff72263a79fe06;

    // 0x18070eeca: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0xf7;
    *(uint8_t*)0x7fff001fedee = 0xc6;
    *(uint8_t*)0x7fff001feded = 0xc4;
    *(uint8_t*)0x7fff001fedec = 0xce;
    *(uint8_t*)0x7fff001fedeb = 0x15;
    *(uint8_t*)0x7fff001fedea = 0xcf;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4049;

    // 0x18070ef93: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4522;

    // 0x18070efaf: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2874;

    // 0x18070efe4: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xf26af7030af4bcbe;

    // 0x18070f03f: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x99;
    *(uint8_t*)0x7fff001fedae = 0xe1;
    *(uint8_t*)0x7fff001fedad = 0x21;
    *(uint8_t*)0x7fff001fedac = 0xd1;
    *(uint8_t*)0x7fff001fedab = 0x8f;
    *(uint8_t*)0x7fff001fedaa = 0xb2;
    *(uint8_t*)0x7fff001feda9 = 0xbc;
    *(uint64_t*)0x7fff001feda8 = v4754;

    // 0x18070f060: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x1c;
    *(uint8_t*)0x7fff001fedb6 = 0x33;
    *(uint8_t*)0x7fff001fedb5 = 0x5f;
    *(uint8_t*)0x7fff001fedb4 = 0x48;
    *(uint8_t*)0x7fff001fedb3 = 0xd7;
    *(uint8_t*)0x7fff001fedb2 = 0x32;
    *(uint8_t*)0x7fff001fedb1 = 0x86;
    *(uint64_t*)0x7fff001fedb0 = v4797;

    // 0x18070f090: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v4860;

    // 0x18070f0e3: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4971;

    // 0x18070f1d6: mov eax, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t152;

    // 0x18070f24c: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4652;

    // 0x18070f257: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5458;

    // 0x18070f262: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t153;
    *(uint8_t*)0x7fff001fedce = t154;
    *(uint8_t*)0x7fff001fedcd = t155;
    *(uint8_t*)0x7fff001fedcc = t156;
    *(uint8_t*)0x7fff001fedcb = t157;
    *(uint8_t*)0x7fff001fedca = t158;
    *(uint8_t*)0x7fff001fedc9 = t159;
    *(uint64_t*)0x7fff001fedc8 = v5480;

    // 0x18070f2de: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5645;

    // 0x18070f2e5: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t160;
    *(uint8_t*)0x7fff001fedf6 = t161;
    *(uint8_t*)0x7fff001fedf5 = t162;
    *(uint8_t*)0x7fff001fedf4 = t163;
    *(uint8_t*)0x7fff001fedf3 = t164;
    *(uint8_t*)0x7fff001fedf2 = t165;
    *(uint8_t*)0x7fff001fedf1 = t166;
    *(uint64_t*)0x7fff001fedf0 = v5660;

    // 0x18070f308: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18070f355: cmp edi, esi
    *(bytes<0>*)<sym> = 0x30000;

    // 0x18070f35a: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18070f3d6: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6003;

    // 0x18070f3f2: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001fed87 = 0xba;
    *(uint8_t*)0x7fff001fed86 = 0x87;
    *(uint8_t*)0x7fff001fed85 = 0xd4;
    *(uint8_t*)0x7fff001fed84 = 0xe6;
    *(uint8_t*)0x7fff001fed83 = 0x2f;
    *(uint8_t*)0x7fff001fed82 = 0x58;
    *(uint8_t*)0x7fff001fed81 = 0x91;
    *(uint64_t*)0x7fff001fed80 = v6020;

    // 0x18070f43b: cmp esi, edi
    *(bytes<0>*)<sym> = 0xf7e00000;

    // 0x18070f441: cmp edi, eax
    *(bytes<0>*)<sym> = 0x4710862;

    // 0x18070f484: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x1eff1fe0;

    // 0x18070f490: cmp edi, r8d
    *(bytes<0>*)<sym> = 0xfeff1fe0;

    // 0x18070f49c: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x18817874;

    // 0x18070f4a7: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = 0x1c;
    *(uint8_t*)0x7fff001fee46 = 0x33;
    *(uint8_t*)0x7fff001fee45 = 0x5f;
    *(uint8_t*)0x7fff001fee44 = 0x48;
    *(uint8_t*)0x7fff001fee43 = 0xd7;
    *(uint8_t*)0x7fff001fee42 = 0x32;
    *(uint8_t*)0x7fff001fee41 = 0x86;
    *(uint64_t*)0x7fff001fee40 = v6332;

    // 0x18070f4af: mov qword ptr [r12 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v6345;

    // 0x18070f4b4: mov qword ptr [r12 + 0x78], r15
    *(uint8_t*)0x7fff001feebf = t167;
    *(uint8_t*)0x7fff001feebe = t168;
    *(uint8_t*)0x7fff001feebd = t169;
    *(uint8_t*)0x7fff001feebc = t170;
    *(uint8_t*)0x7fff001feebb = t171;
    *(uint8_t*)0x7fff001feeba = t172;
    *(uint8_t*)0x7fff001feeb9 = t173;
    *(uint64_t*)0x7fff001feeb8 = v5159;

    // 0x18070f4b9: mov qword ptr [r12 + 0x80], r14
    *(uint8_t*)0x7fff001feec7 = t174;
    *(uint8_t*)0x7fff001feec6 = t175;
    *(uint8_t*)0x7fff001feec5 = t176;
    *(uint8_t*)0x7fff001feec4 = t177;
    *(uint8_t*)0x7fff001feec3 = t178;
    *(uint8_t*)0x7fff001feec2 = t179;
    *(uint8_t*)0x7fff001feec1 = t180;
    *(uint64_t*)0x7fff001feec0 = v5389;

    // 0x18070f4c5: mov qword ptr [r12 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t181;
    *(uint8_t*)0x7fff001fef0e = t182;
    *(uint8_t*)0x7fff001fef0d = t183;
    *(uint8_t*)0x7fff001fef0c = t184;
    *(uint8_t*)0x7fff001fef0b = t185;
    *(uint8_t*)0x7fff001fef0a = t186;
    *(uint8_t*)0x7fff001fef09 = t187;
    *(uint64_t*)0x7fff001fef08 = v6380;

    // 0x18070f4cf: mov qword ptr [r12 + 0xf8], r10
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v5554;

    // 0x18070f516: mov qword ptr [r12 + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = t188;
    *(uint8_t*)0x7fff001fefb6 = t189;
    *(uint8_t*)0x7fff001fefb5 = t190;
    *(uint8_t*)0x7fff001fefb4 = t191;
    *(uint8_t*)0x7fff001fefb3 = t192;
    *(uint8_t*)0x7fff001fefb2 = t193;
    *(uint8_t*)0x7fff001fefb1 = t194;
    *(uint64_t*)0x7fff001fefb0 = v6500;

    // 0x18070f555: mov qword ptr [r12 + 0x190], rdx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v6562;

    // 0x18070f575: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x22;
    *(uint8_t*)0x7fff001fefde = 0x53;
    *(uint8_t*)0x7fff001fefdd = 0x63;
    *(uint8_t*)0x7fff001fefdc = 0x9f;
    *(uint8_t*)0x7fff001fefdb = 0xe9;
    *(uint8_t*)0x7fff001fefda = 0x6f;
    *(uint8_t*)0x7fff001fefd9 = 0xbb;
    *(uint64_t*)0x7fff001fefd8 = v6591;

    // 0x1803d5e6f: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x5e;
    *(uint64_t*)0x7fff001fee38 = 0x1803d5e74;

    // 0x1803d5e7c: call rax
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x5e;
    *(uint64_t*)0x7fff001feff8 = 0x1803d5e7e;

    // 0xb34de1fdcae10c62: add byte ptr [rax], al
    *(uint8_t*)0xb34de1fdcae10c62 = t195;
    *(uint8_t*)0xb34de1fdcae10c62 = t195;

    // 0xb34de1fdcae10c64: add byte ptr [rax], al
    *(uint8_t*)0xb34de1fdcae10c62 = t196;
    *(uint8_t*)0xb34de1fdcae10c62 = t196;

    // 0xb34de1fdcae10c66: add byte ptr [rax], al
    *(uint8_t*)0xb34de1fdcae10c62 = t197;
    *(uint8_t*)0xb34de1fdcae10c62 = t197;

    // 0xb34de1fdcae10c68: add byte ptr [rax], al
    *(uint8_t*)0xb34de1fdcae10c62 = t198;
    *(uint8_t*)0xb34de1fdcae10c62 = t198;

    // 0xb34de1fdcae10c6a: add byte ptr [rax], al
    *(uint8_t*)0xb34de1fdcae10c62 = t199;
    *(uint8_t*)0xb34de1fdcae10c62 = t199;

    // 0xb34de1fdcae10c6c: add byte ptr [rax], al
    *(uint8_t*)0xb34de1fdcae10c62 = t200;
    *(uint8_t*)0xb34de1fdcae10c62 = t200;

    // 0xb34de1fdcae10c6e: add byte ptr [rax], al
    *(uint8_t*)0xb34de1fdcae10c62 = t201;
    *(uint8_t*)0xb34de1fdcae10c62 = t201;

    // 0xb34de1fdcae10c70: add byte ptr [rax], al
    *(uint8_t*)0xb34de1fdcae10c62 = t202;
    *(uint8_t*)0xb34de1fdcae10c62 = t202;

    // 0xb34de1fdcae10c72: add byte ptr [rax], al
    *(uint8_t*)0xb34de1fdcae10c62 = t203;
    *(uint8_t*)0xb34de1fdcae10c62 = t203;

    // 0xb34de1fdcae10c74: add byte ptr [rax], al
    *(uint8_t*)0xb34de1fdcae10c62 = t204;
    *(uint8_t*)0xb34de1fdcae10c62 = t204;

    // 0xb34de1fdcae10c76: add byte ptr [rax], al
    *(uint8_t*)0xb34de1fdcae10c62 = t205;
    *(uint8_t*)0xb34de1fdcae10c62 = t205;

    // 0xb34de1fdcae10c78: add byte ptr [rax], al
    *(uint8_t*)0xb34de1fdcae10c62 = t206;
    *(uint8_t*)0xb34de1fdcae10c62 = t206;

    // 0xb34de1fdcae10c7a: add byte ptr [rax], al
    *(uint8_t*)0xb34de1fdcae10c62 = t207;
    *(uint8_t*)0xb34de1fdcae10c62 = t207;

    // 0xb34de1fdcae10c7c: add byte ptr [rax], al
    *(uint8_t*)0xb34de1fdcae10c62 = t208;
    *(uint8_t*)0xb34de1fdcae10c62 = t208;

    // 0xb34de1fdcae10c7e: add byte ptr [rax], al
    *(uint8_t*)0xb34de1fdcae10c62 = t209;
    *(uint8_t*)0xb34de1fdcae10c62 = t209;

    // 0xb34de1fdcae10c80: add byte ptr [rax], al
    *(uint8_t*)0xb34de1fdcae10c62 = t210;
    *(uint8_t*)0xb34de1fdcae10c62 = t210;

    // 0xb34de1fdcae10c82: add byte ptr [rax], al
    *(uint8_t*)0xb34de1fdcae10c62 = t211;
    *(uint8_t*)0xb34de1fdcae10c62 = t211;

    // 0xb34de1fdcae10c84: add byte ptr [rax], al
    *(uint8_t*)0xb34de1fdcae10c62 = t212;
    *(uint8_t*)0xb34de1fdcae10c62 = t212;

    // 0xb34de1fdcae10c86: add byte ptr [rax], al
    *(uint8_t*)0xb34de1fdcae10c62 = t213;
    *(uint8_t*)0xb34de1fdcae10c62 = t213;

    // 0xb34de1fdcae10c88: add byte ptr [rax], al
    *(uint8_t*)0xb34de1fdcae10c62 = t214;
    *(uint8_t*)0xb34de1fdcae10c62 = t214;

    // 0xb34de1fdcae10c8a: add byte ptr [rax], al
    *(uint8_t*)0xb34de1fdcae10c62 = t215;
    *(uint8_t*)0xb34de1fdcae10c62 = t215;

    // 0xb34de1fdcae10c8c: add byte ptr [rax], al
    *(uint8_t*)0xb34de1fdcae10c62 = t216;
    *(uint8_t*)0xb34de1fdcae10c62 = t216;

    // 0xb34de1fdcae10c8e: add byte ptr [rax], al
    *(uint8_t*)0xb34de1fdcae10c62 = t217;
    *(uint8_t*)0xb34de1fdcae10c62 = t217;

    // 0xb34de1fdcae10c90: add byte ptr [rax], al
    *(uint8_t*)0xb34de1fdcae10c62 = t218;
    *(uint8_t*)0xb34de1fdcae10c62 = t218;

    // 0xb34de1fdcae10c92: add byte ptr [rax], al
    *(uint8_t*)0xb34de1fdcae10c62 = t219;
    *(uint8_t*)0xb34de1fdcae10c62 = t219;

    // 0xb34de1fdcae10c94: add byte ptr [rax], al
    *(uint8_t*)0xb34de1fdcae10c62 = t220;
    *(uint8_t*)0xb34de1fdcae10c62 = t220;

    // 0xb34de1fdcae10c96: add byte ptr [rax], al
    *(uint8_t*)0xb34de1fdcae10c62 = t221;
    *(uint8_t*)0xb34de1fdcae10c62 = t221;

    // 0xb34de1fdcae10c98: add byte ptr [rax], al
    *(uint8_t*)0xb34de1fdcae10c62 = t222;
    *(uint8_t*)0xb34de1fdcae10c62 = t222;

    // 0xb34de1fdcae10c9a: add byte ptr [rax], al
    *(uint8_t*)0xb34de1fdcae10c62 = t223;
    *(uint8_t*)0xb34de1fdcae10c62 = t223;

    // 0xb34de1fdcae10c9c: add byte ptr [rax], al
    *(uint8_t*)0xb34de1fdcae10c62 = t224;
    *(uint8_t*)0xb34de1fdcae10c62 = t224;

    // 0xb34de1fdcae10c9e: add byte ptr [rax], al
    *(uint8_t*)0xb34de1fdcae10c62 = t225;
    *(uint8_t*)0xb34de1fdcae10c62 = t225;

    // 0xb34de1fdcae10ca0: add byte ptr [rax], al
    *(uint8_t*)0xb34de1fdcae10c62 = t226;
    *(uint8_t*)0xb34de1fdcae10c62 = t226;

    // 0xb34de1fdcae10ca2: add byte ptr [rax], al
    *(uint8_t*)0xb34de1fdcae10c62 = t227;
    *(uint8_t*)0xb34de1fdcae10c62 = t227;

    // 0xb34de1fdcae10ca4: add byte ptr [rax], al
    *(uint8_t*)0xb34de1fdcae10c62 = t228;
    *(uint8_t*)0xb34de1fdcae10c62 = t228;

    // 0xb34de1fdcae10ca6: add byte ptr [rax], al
    *(uint8_t*)0xb34de1fdcae10c62 = t229;
    *(uint8_t*)0xb34de1fdcae10c62 = t229;

    // 0xb34de1fdcae10ca8: add byte ptr [rax], al
    *(uint8_t*)0xb34de1fdcae10c62 = t230;
    *(uint8_t*)0xb34de1fdcae10c62 = t230;

    // 0xb34de1fdcae10caa: add byte ptr [rax], al
    *(uint8_t*)0xb34de1fdcae10c62 = t231;
    *(uint8_t*)0xb34de1fdcae10c62 = t231;

    // 0xb34de1fdcae10cac: add byte ptr [rax], al
    *(uint8_t*)0xb34de1fdcae10c62 = t232;
    *(uint8_t*)0xb34de1fdcae10c62 = t232;

    // 0xb34de1fdcae10cae: add byte ptr [rax], al
    *(uint8_t*)0xb34de1fdcae10c62 = t233;
    *(uint8_t*)0xb34de1fdcae10c62 = t233;

    // 0xb34de1fdcae10cb0: add byte ptr [rax], al
    *(uint8_t*)0xb34de1fdcae10c62 = t234;
    *(uint8_t*)0xb34de1fdcae10c62 = t234;

    // 0xb34de1fdcae10cb2: add byte ptr [rax], al
    *(uint8_t*)0xb34de1fdcae10c62 = t235;
    *(uint8_t*)0xb34de1fdcae10c62 = t235;

    // 0xb34de1fdcae10cb4: add byte ptr [rax], al
    *(uint8_t*)0xb34de1fdcae10c62 = t236;
    *(uint8_t*)0xb34de1fdcae10c62 = t236;

    // 0xb34de1fdcae10cb6: add byte ptr [rax], al
    *(uint8_t*)0xb34de1fdcae10c62 = t237;
    *(uint8_t*)0xb34de1fdcae10c62 = t237;
```
