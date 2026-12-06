# Devirtualized pseudocode — chain driver_14046aa17

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14046aa17` |
| seed | `0x79e0cfde31f43537` |
| insns_emulated | `3480` |
| expected_insns | `774` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb30f1d6ba086cb66` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 773 |
| raw mem_writes | 6175 |
| stmts after lifting | 1802 |
| constant-only writes before fold | 1205 |
| constant-only writes after fold  | 1205 |
| byte-stores coalesced | 88 |
| stmts killed by DCE | 615 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.48 |

## Final register state (meta.final_regs)

```
   rax = 0xf3a266eba8effba0
   rcx = 0xe1e5a55f288b6875
   rdx = 0xb30f1d6ba086b6f8
   r12 = 0x60000000040
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xb30f1d6ba086cb68
```

## CSE common sub-expressions

```
    t1 = (v5346 - v5305)
    t2 = (v5596 * v5305)
    t3 = (v5598 - v5592)
    t4 = (v5592 + v5305)
    t5 = -(v5618)
    t6 = (v5634 - v5305)
    t7 = (v5626 - v5690)
    t8 = (v5680 + v5690)
    t9 = (v5783 - v5735)
   t10 = (v5816 + v5775)
   t11 = (v5910 & v5906)
   t12 = (v5912 + v5912)
   t13 = (v5908 + v5906)
   t14 = (v5927 - v5919)
   t15 = (v5929 & v5939)
   t16 = (v5931 & v5939)
   t17 = (v5975 >> 0x28)
   t18 = (v5908 >> 0x27)
   t19 = zext<?>(v5991)
   t20 = concat(0x0, (((~(v6008) & ~(v6012)) == 1) ? 0x1 : 0x0))
   t21 = zext<?>(v6016)
   t22 = zext<?>(v6093)
   t23 = zext<?>(v6102)
   t24 = (v5948 - v5955)
   t25 = zext<?>(v6125)
   t26 = (v6126 << 0x28)
   t27 = (v6117 + v6134)
   t28 = (v5967 + v6159)
   t29 = -(v6159)
   t30 = (v6747 * v6745)
   t31 = (v6753 >> 0x20)
   t32 = (v6762 >> 0x3c)
   t33 = (v6755 >> (zext<64>(extract<7:0>(v6764)) & 0x3f))
   t34 = (v6771 ^ v6749)
   t35 = (v6778 * v6745)
   t36 = (v6785 ^ v6689)
   t37 = (v6639 << 0x4)
   t38 = (v6796 | v6743)
   t39 = concat(extract<63:8>(v6683), vip_ctx_208)
   t40 = (v6814 * v6789)
   t41 = (v6820 ^ v6689)
   t42 = (v6822 ^ v6816)
   t43 = (v6836 * v6789)
   t44 = (v6842 - v6838)
   t45 = extract<63:56>(v2048)
   t46 = extract<55:48>(v2048)
   t47 = extract<47:40>(v2048)
   t48 = extract<39:32>(v2048)
   t49 = extract<31:24>(v2048)
   t50 = extract<23:16>(v2048)
   t51 = extract<15:8>(v2048)
   t52 = extract<63:56>(v2050)
   t53 = extract<55:48>(v2050)
   t54 = extract<47:40>(v2050)
   t55 = extract<39:32>(v2050)
   t56 = extract<31:24>(v2050)
   t57 = extract<23:16>(v2050)
   t58 = extract<15:8>(v2050)
   t59 = extract<63:56>(v2054)
   t60 = extract<55:48>(v2054)
   t61 = extract<47:40>(v2054)
   t62 = extract<39:32>(v2054)
   t63 = extract<31:24>(v2054)
   t64 = extract<23:16>(v2054)
   t65 = extract<15:8>(v2054)
   t66 = extract<63:56>(v2058)
   t67 = extract<55:48>(v2058)
   t68 = extract<47:40>(v2058)
   t69 = extract<39:32>(v2058)
   t70 = extract<31:24>(v2058)
   t71 = extract<23:16>(v2058)
   t72 = extract<15:8>(v2058)
   t73 = extract<63:56>(v2056)
   t74 = extract<55:48>(v2056)
   t75 = extract<47:40>(v2056)
   t76 = extract<39:32>(v2056)
   t77 = extract<31:24>(v2056)
   t78 = extract<23:16>(v2056)
   t79 = extract<15:8>(v2056)
   t80 = extract<63:56>(v2051)
   t81 = extract<55:48>(v2051)
   t82 = extract<47:40>(v2051)
   t83 = extract<39:32>(v2051)
   t84 = extract<31:24>(v2051)
   t85 = extract<23:16>(v2051)
   t86 = extract<15:8>(v2051)
   t87 = extract<63:56>(v2053)
   t88 = extract<55:48>(v2053)
   t89 = extract<47:40>(v2053)
   t90 = extract<39:32>(v2053)
   t91 = extract<31:24>(v2053)
   t92 = extract<23:16>(v2053)
   t93 = extract<15:8>(v2053)
   t94 = extract<63:56>(v2055)
   t95 = extract<55:48>(v2055)
   t96 = extract<47:40>(v2055)
   t97 = extract<39:32>(v2055)
   t98 = extract<31:24>(v2055)
   t99 = extract<23:16>(v2055)
  t100 = extract<15:8>(v2055)
  t101 = extract<63:56>(v2057)
  t102 = extract<55:48>(v2057)
  t103 = extract<47:40>(v2057)
  t104 = extract<39:32>(v2057)
  t105 = extract<31:24>(v2057)
  t106 = extract<23:16>(v2057)
  t107 = extract<15:8>(v2057)
  t108 = extract<63:56>(v2403)
  t109 = extract<55:48>(v2403)
  t110 = extract<47:40>(v2403)
  t111 = extract<39:32>(v2403)
  t112 = extract<31:24>(v2403)
  t113 = extract<23:16>(v2403)
  t114 = extract<15:8>(v2403)
  t115 = extract<63:56>(v2059)
  t116 = extract<55:48>(v2059)
  t117 = extract<47:40>(v2059)
  t118 = extract<39:32>(v2059)
  t119 = extract<31:24>(v2059)
  t120 = extract<23:16>(v2059)
  t121 = extract<15:8>(v2059)
  t122 = extract<63:56>(v2049)
  t123 = extract<55:48>(v2049)
  t124 = extract<47:40>(v2049)
  t125 = extract<39:32>(v2049)
  t126 = extract<31:24>(v2049)
  t127 = extract<23:16>(v2049)
  t128 = extract<15:8>(v2049)
  t129 = extract<63:56>(v5307)
  t130 = extract<55:48>(v5307)
  t131 = extract<47:40>(v5307)
  t132 = extract<39:32>(v5307)
  t133 = extract<31:24>(v5307)
  t134 = extract<23:16>(v5307)
  t135 = extract<15:8>(v5307)
  t136 = extract<63:56>(v5333)
  t137 = extract<55:48>(v5333)
  t138 = extract<47:40>(v5333)
  t139 = extract<39:32>(v5333)
  t140 = extract<31:24>(v5333)
  t141 = extract<23:16>(v5333)
  t142 = extract<15:8>(v5333)
  t143 = extract<63:56>(v5348)
  t144 = extract<55:48>(v5348)
  t145 = extract<47:40>(v5348)
  t146 = extract<39:32>(v5348)
  t147 = extract<31:24>(v5348)
  t148 = extract<23:16>(v5348)
  t149 = extract<15:8>(v5348)
  t150 = (extract<31:0>(v5984) & 0x6bd3bc)
  t151 = (v5948 - v5941)
  t152 = (extract<31:0>(v6014) | v5991)
  t153 = (v5941 - v5906)
  t154 = extract<63:56>(v5725)
  t155 = extract<55:48>(v5725)
  t156 = extract<47:40>(v5725)
  t157 = extract<39:32>(v5725)
  t158 = extract<31:24>(v5725)
  t159 = extract<23:16>(v5725)
  t160 = extract<15:8>(v5725)
  t161 = extract<63:56>(v5820)
  t162 = extract<55:48>(v5820)
  t163 = extract<47:40>(v5820)
  t164 = extract<39:32>(v5820)
  t165 = extract<31:24>(v5820)
  t166 = extract<23:16>(v5820)
  t167 = extract<15:8>(v5820)
  t168 = (extract<31:0>(v5977) + zext<?>(v6026))
  t169 = (v6093 - v6016)
  t170 = (v6102 + 0x35e9de)
  t171 = extract<63:56>(v6185)
  t172 = extract<55:48>(v6185)
  t173 = extract<47:40>(v6185)
  t174 = extract<39:32>(v6185)
  t175 = extract<31:24>(v6185)
  t176 = extract<23:16>(v6185)
  t177 = extract<15:8>(v6185)
  t178 = extract<63:56>(v6653)
  t179 = extract<55:48>(v6653)
  t180 = extract<47:40>(v6653)
  t181 = extract<39:32>(v6653)
  t182 = extract<31:24>(v6653)
  t183 = extract<23:16>(v6653)
  t184 = extract<15:8>(v6653)
  t185 = extract<63:56>(v6683)
  t186 = extract<55:48>(v6683)
  t187 = extract<47:40>(v6683)
  t188 = extract<39:32>(v6683)
  t189 = extract<31:24>(v6683)
  t190 = extract<23:16>(v6683)
  t191 = extract<15:8>(v6683)
  t192 = extract<7:0>(v6838)
  t193 = (0x2 * extract<7:0>(v6838))
  t194 = (0x3 * extract<7:0>(v6838))
  t195 = (0x4 * extract<7:0>(v6838))
  t196 = (0x5 * extract<7:0>(v6838))
  t197 = (0x6 * extract<7:0>(v6838))
  t198 = (0x7 * extract<7:0>(v6838))
  t199 = (0x8 * extract<7:0>(v6838))
  t200 = (0x9 * extract<7:0>(v6838))
  t201 = (0xa * extract<7:0>(v6838))
  t202 = (0xb * extract<7:0>(v6838))
  t203 = (0xc * extract<7:0>(v6838))
  t204 = (0xd * extract<7:0>(v6838))
  t205 = (0xe * extract<7:0>(v6838))
  t206 = (0xf * extract<7:0>(v6838))
  t207 = (0x10 * extract<7:0>(v6838))
  t208 = (0x11 * extract<7:0>(v6838))
  t209 = (0x12 * extract<7:0>(v6838))
  t210 = (0x13 * extract<7:0>(v6838))
  t211 = (0x14 * extract<7:0>(v6838))
  t212 = (0x15 * extract<7:0>(v6838))
  t213 = (0x16 * extract<7:0>(v6838))
  t214 = (0x17 * extract<7:0>(v6838))
  t215 = (0x18 * extract<7:0>(v6838))
  t216 = (0x19 * extract<7:0>(v6838))
  t217 = (0x1a * extract<7:0>(v6838))
  t218 = (0x1b * extract<7:0>(v6838))
  t219 = (0x1c * extract<7:0>(v6838))
  t220 = (0x1d * extract<7:0>(v6838))
  t221 = (0x1e * extract<7:0>(v6838))
  t222 = (0x1f * extract<7:0>(v6838))
  t223 = (0x20 * extract<7:0>(v6838))
  t224 = (0x21 * extract<7:0>(v6838))
  t225 = (0x22 * extract<7:0>(v6838))
  t226 = (0x23 * extract<7:0>(v6838))
  t227 = (0x24 * extract<7:0>(v6838))
  t228 = (0x25 * extract<7:0>(v6838))
  t229 = (0x26 * extract<7:0>(v6838))
  t230 = (0x27 * extract<7:0>(v6838))
  t231 = (0x28 * extract<7:0>(v6838))
  t232 = (0x29 * extract<7:0>(v6838))
  t233 = (0x2a * extract<7:0>(v6838))
  t234 = (0x2b * extract<7:0>(v6838))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400e9f76: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142594e96: mov rbp, rsp
    rbp = v2770;

    // 0x142594ea0: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x142594ea8: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x142594edf: mov r8, rdx
    r8 = v2854;

    // 0x142594f0d: imul rdx, r8
    rdx = v2898;

    // 0x142594f2b: mov r8, rsi
    r8 = v2946;

    // 0x142594f32: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x142594f5a: imul rax, r8
    rax = v2990;

    // 0x142594f6b: mov r11, rsi
    r11 = v2961;

    // 0x142594f87: mov r12, rsi
    r12 = v2961;

    // 0x142594f91: mov r10, r9
    r10 = v3050;

    // 0x142594f98: add r10, rdx
    r10 = v3035;

    // 0x142594fa2: mov rdx, r14
    rdx = v3098;

    // 0x142594fa9: add rdx, r10
    rdx = v3090;

    // 0x142594fb9: mov rsi, rdx
    rsi = v3111;

    // 0x142594fe7: mov rdi, rsi
    rdi = v3130;

    // 0x142595046: mov r12, qword ptr [rbp - 0x48]
    r12 = v2961;

    // 0x14259504a: mov rax, r12
    rax = v3341;

    // 0x14259508c: mov r11, qword ptr [rbp - 0x40]
    r11 = v2794;

    // 0x1425950d8: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2673;

    // 0x1425950dc: mov rcx, qword ptr [rcx + 0xc0]
    rcx = v2390;

    // 0x142595113: mov r14, r11
    r14 = v3454;

    // 0x14259512d: mov r13, r12
    r13 = v3341;

    // 0x142595130: mov rsi, r12
    rsi = v3341;

    // 0x142595133: xor rsi, rdx
    rsi = v3664;

    // 0x14259513a: mov rcx, rsi
    rcx = v3677;

    // 0x142595141: mov rdi, rsi
    rdi = v3677;

    // 0x14259515f: mov r10, rdi
    r10 = v3723;

    // 0x14259516c: mov rdx, r12
    rdx = v3341;

    // 0x14259516f: xor rdx, rax
    rdx = v3729;

    // 0x142595176: mov rcx, rdx
    rcx = v3740;

    // 0x14259517d: mov rsi, rdx
    rsi = v3740;

    // 0x142595191: mov r8, r12
    r8 = v3341;

    // 0x142595194: xor r8, rdi
    r8 = v3769;

    // 0x14259519b: mov rcx, r8
    rcx = v3780;

    // 0x1425951a2: mov r9, r8
    r9 = v3780;

    // 0x1425951d4: mov rdi, r12
    rdi = v3341;

    // 0x1425951d7: xor rdi, rdx
    rdi = v3847;

    // 0x1425951de: mov rcx, rdi
    rcx = v3858;

    // 0x1425951e5: mov r8, rdi
    r8 = v3858;

    // 0x142595206: mov r12, qword ptr [rbp - 0x80]
    r12 = v2946;

    // 0x14259520a: imul rbx, r12
    rbx = v3708;

    // 0x142595242: mov r8, r13
    r8 = v3666;

    // 0x142595245: xor r8, rax
    r8 = v3983;

    // 0x14259524c: mov rcx, r8
    rcx = v3994;

    // 0x142595253: mov r9, r8
    r9 = v3994;

    // 0x1425952a5: mov rdi, r13
    rdi = v3666;

    // 0x1425952a8: xor rdi, rax
    rdi = v4096;

    // 0x1425952af: mov rcx, rdi
    rcx = v4107;

    // 0x1425952b6: mov rsi, rdi
    rsi = v4107;

    // 0x1425952ca: mov r9, r13
    r9 = v3666;

    // 0x1425952cd: xor r9, r8
    r9 = v4136;

    // 0x1425952d4: mov rcx, r9
    rcx = v4147;

    // 0x1425952db: mov r10, r9
    r10 = v4147;

    // 0x14259530d: mov r8, r13
    r8 = v3666;

    // 0x142595310: xor r8, rdi
    r8 = v4214;

    // 0x142595317: mov rcx, r8
    rcx = v4225;

    // 0x14259531e: mov r9, r8
    r9 = v4225;

    // 0x142595356: sub rdi, rdx
    rdi = v4301;

    // 0x142595359: imul rdi, r8
    rdi = v4303;

    // 0x14259536d: mov r9, r13
    r9 = v3666;

    // 0x142595370: xor r9, r8
    r9 = v4324;

    // 0x142595377: mov rcx, r9
    rcx = v4335;

    // 0x14259537e: mov r10, r9
    r10 = v4335;

    // 0x1425953a6: mov r10, rcx
    r10 = v4406;

    // 0x1425953b6: mov r9, r13
    r9 = v3666;

    // 0x1425953b9: xor r9, r8
    r9 = v4412;

    // 0x1425953c0: mov rcx, r9
    rcx = v4423;

    // 0x1425953c7: mov rbx, r9
    rbx = v4423;

    // 0x1425953ec: add rdi, rdx
    rdi = v4311;

    // 0x1425953ef: mov rax, rbx
    rax = v4481;

    // 0x142595406: add rcx, rdi
    rcx = v4499;

    // 0x142595409: mov r9, rcx
    r9 = v4531;

    // 0x142595416: mov r15, r13
    r15 = v3666;

    // 0x142595419: mov rsi, r13
    rsi = v3666;

    // 0x14259541c: xor rsi, rax
    rsi = v4541;

    // 0x142595423: mov rcx, rsi
    rcx = v4554;

    // 0x14259542a: mov rdx, rsi
    rdx = v4554;

    // 0x142595441: mov r8, r13
    r8 = v3666;

    // 0x142595444: xor r8, rdi
    r8 = v4590;

    // 0x14259544b: mov rcx, r8
    rcx = v4601;

    // 0x142595452: mov rsi, r8
    rsi = v4601;

    // 0x142595474: mov rdi, r13
    rdi = v3666;

    // 0x142595477: xor rdi, rax
    rdi = v4652;

    // 0x14259547e: mov rcx, rdi
    rcx = v4663;

    // 0x142595485: mov r8, rdi
    r8 = v4663;

    // 0x1425954b6: mov rdi, qword ptr [rbp - 8]
    rdi = v2854;

    // 0x1425954c7: mov r10, r9
    r10 = v4539;

    // 0x1425954d5: imul r8, rsi
    r8 = v4743;

    // 0x1425954d9: mov rbx, r8
    rbx = v4764;

    // 0x1425954ef: mov rdi, r13
    rdi = v3666;

    // 0x1425954f2: xor rdi, rsi
    rdi = v4786;

    // 0x1425954f9: mov rcx, rdi
    rcx = v4797;

    // 0x142595500: mov r8, rdi
    r8 = v4797;

    // 0x142595532: mov rdi, r13
    rdi = v3666;

    // 0x142595535: xor rdi, rsi
    rdi = v4863;

    // 0x14259553c: mov rcx, rdi
    rcx = v4874;

    // 0x142595543: mov r9, rdi
    r9 = v4874;

    // 0x142595568: mov rax, r9
    rax = v4934;

    // 0x142595583: mov rdi, r13
    rdi = v3666;

    // 0x142595586: xor rdi, rdx
    rdi = v4992;

    // 0x14259558d: mov rcx, rdi
    rcx = v5003;

    // 0x142595594: mov rsi, rdi
    rsi = v5003;

    // 0x1425955bc: mov rdi, r15
    rdi = v4543;

    // 0x1425955bf: xor rdi, rax
    rdi = v5053;

    // 0x1425955c6: mov rcx, rdi
    rcx = v5064;

    // 0x1425955cd: mov r9, rdi
    r9 = v5064;

    // 0x1425955f8: mov rdi, r15
    rdi = v4543;

    // 0x1425955fb: xor rdi, rsi
    rdi = v5120;

    // 0x142595602: mov rcx, rdi
    rcx = v5131;

    // 0x142595609: mov r8, rdi
    r8 = v5131;

    // 0x142595631: mov r11, r12
    r11 = v3914;

    // 0x142595637: lea rdi, [rbx + r13]
    rdi = v4768;

    // 0x142595653: imul r10, rdx
    r10 = v5214;

    // 0x142595668: mov rdx, r15
    rdx = v4543;

    // 0x14259566b: mov r8, r15
    r8 = v4543;

    // 0x14259566e: xor rdx, rax
    rdx = v5248;

    // 0x142595675: mov rcx, rdx
    rcx = v5261;

    // 0x14259567c: mov rax, rdx
    rax = v5261;

    // 0x142595686: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2673;

    // 0x14259568a: mov rsi, qword ptr [rcx]
    rsi = v2710;

    // 0x142595691: mov rbx, qword ptr [rcx + 8]
    rbx = v2048;

    // 0x142595695: mov rsi, qword ptr [rcx + 0x30]
    rsi = v2050;

    // 0x1425956a5: mov rsi, qword ptr [rcx + 0x88]
    rsi = v2058;

    // 0x1425956b0: mov rsi, qword ptr [rcx + 0x150]
    rsi = v2403;

    // 0x1425956b7: mov rcx, qword ptr [rcx + 0x170]
    rcx = v2049;

    // 0x1425956c2: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2910;

    // 0x1425956c6: mov r12, qword ptr [rbp - 0x18]
    r12 = v2998;

    // 0x1425956ca: mov r15, qword ptr [rbp - 0x90]
    r15 = v3920;

    // 0x14259570e: xor r8, rax
    r8 = v5433;

    // 0x142595715: mov rcx, r8
    rcx = v5442;

    // 0x14259571c: mov r14, r8
    r14 = v5442;

    // 0x142595730: mov rax, r14
    rax = v5482;

    // 0x14259573b: sub rax, r13
    rax = v5499;

    // 0x142595762: mov r9, rdx
    r9 = v5426;

    // 0x142595769: add rax, rcx
    rax = v5551;

    // 0x142595770: sub rsi, rbx
    rsi = t1;

    // 0x142595773: imul rsi, qword ptr [rbp - 0x10]
    rsi = v5584;

    // 0x142595782: imul r12, rbx
    r12 = t2;

    // 0x142595786: sub r12, rsi
    r12 = t3;

    // 0x142595789: mov r11, qword ptr [rbp - 0x30]
    r11 = v4905;

    // 0x142595791: lea rax, [rsi + rbx]
    rax = t4;

    // 0x142595795: add rsi, r12
    rsi = v5592;

    // 0x142595798: neg rsi
    rsi = t5;

    // 0x14259579b: mov rcx, rsi
    rcx = v5626;

    // 0x14259579e: sub rcx, rbx
    rcx = t6;

    // 0x1425957a1: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2794;

    // 0x1425957b3: mov r8, qword ptr [rbp - 0x60]
    r8 = v5320;

    // 0x1425957ba: add rcx, rdx
    rcx = v5636;

    // 0x1425957bd: add r12, rax
    r12 = v5616;

    // 0x1425957c0: mov r10, qword ptr [rbp - 0x38]
    r10 = v5222;

    // 0x1425957c4: imul rcx, r10
    rcx = v5672;

    // 0x1425957c8: sub rsi, rcx
    rsi = t7;

    // 0x1425957cb: add r12, rcx
    r12 = t8;

    // 0x1425957d6: add r12, rsi
    r12 = v5702;

    // 0x1425957d9: mov rsi, r11
    rsi = v5610;

    // 0x1425957dc: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5307;

    // 0x1425957e4: mov rcx, rdi
    rcx = v5644;

    // 0x1425957ef: mov rax, r8
    rax = v5663;

    // 0x142595803: add rdi, rdx
    rdi = v5735;

    // 0x142595806: mov rcx, rax
    rcx = v5762;

    // 0x142595809: sub rcx, rdx
    rcx = t9;

    // 0x14259581a: add rdx, rcx
    rdx = v5785;

    // 0x14259581d: mov rcx, r9
    rcx = v5559;

    // 0x142595820: or rcx, r10
    rcx = v5688;

    // 0x142595823: imul rdx, rcx
    rdx = v5799;

    // 0x142595827: add rdx, rdi
    rdx = t10;

    // 0x14259582d: imul rax, rcx
    rax = v5828;

    // 0x14259583c: or rsi, qword ptr [rbp - 0xd0]
    rsi = v2813;

    // 0x142595843: mov r13, r11
    r13 = v5610;

    // 0x142595846: or rsi, r11
    rsi = v5610;

    // 0x142595849: or rsi, rcx
    rsi = v5809;

    // 0x14259584c: mov r11, qword ptr [rbp - 0x48]
    r11 = v2961;

    // 0x142595850: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3619;

    // 0x14259585a: imul r11, rsi
    r11 = v5886;

    // 0x14259586b: mov r9, qword ptr [rbp - 0x70]
    r9 = v5333;

    // 0x14259586f: mov rsi, r9
    rsi = v5908;

    // 0x142595872: and rsi, r15
    rsi = t11;

    // 0x142595875: add rsi, rsi
    rsi = t12;

    // 0x142595878: lea rdi, [r9 + r15]
    rdi = t13;

    // 0x14259587c: mov rcx, rdi
    rcx = v5927;

    // 0x14259587f: sub rdi, rsi
    rdi = t14;

    // 0x14259588c: and rcx, rsi
    rcx = t15;

    // 0x14259588f: and rdi, rsi
    rdi = t16;

    // 0x142595892: mov r10, qword ptr [rbp - 0x78]
    r10 = v5348;

    // 0x1425958a8: add r8, r10
    r8 = v5955;

    // 0x1425958ab: mov rbx, r9
    rbx = v5908;

    // 0x1425958ae: shr rbx, 0x28
    rbx = t17;

    // 0x1425958b2: shr r9, 0x27
    r9 = t18;

    // 0x1425958b6: and r9d, 0x6bd3bc
    r9 = t19;

    // 0x1425958c2: seta sil
    rsi = t20;

    // 0x1425958c6: or esi, r9d
    rsi = t21;

    // 0x1425958cc: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2673;

    // 0x1425958d0: mov r15, qword ptr [rbp - 0x20]
    r15 = v5565;

    // 0x1425958ea: mov r12, rcx
    r12 = v6032;

    // 0x1425958ed: adc ebx, 0
    rbx = t22;

    // 0x1425958f0: sub ebx, esi
    rbx = t23;

    // 0x142595900: sub rdi, r10
    rdi = t24;

    // 0x142595903: add ebx, 0x35e9de
    rbx = t25;

    // 0x142595909: shl rbx, 0x28
    rbx = t26;

    // 0x14259590d: add rdi, rbx
    rdi = t27;

    // 0x142595910: add rdi, rax
    rdi = v6141;

    // 0x142595913: mov rbx, qword ptr [rbp - 0x38]
    rbx = v5222;

    // 0x142595917: imul rdi, rbx
    rdi = v6149;

    // 0x14259591b: add r8, rdi
    r8 = t28;

    // 0x14259591e: sub rax, rdi
    rax = t29;

    // 0x142595921: mov r11, qword ptr [rbp - 0x18]
    r11 = v5559;

    // 0x142595929: add rax, r8
    rax = v6163;

    // 0x142595944: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v4055;

    // 0x142595959: sub rax, rcx
    rax = v6220;

    // 0x14259595c: mov r8, qword ptr [rbp - 0xa8]
    r8 = v4283;

    // 0x142595963: imul rax, r8
    rax = v6222;

    // 0x142595967: add rax, rcx
    rax = v6232;

    // 0x14259596a: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4481;

    // 0x142595981: mov r9, qword ptr [rbp - 0x98]
    r9 = v4452;

    // 0x14259598c: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4934;

    // 0x142595996: sub rdx, rcx
    rdx = v6272;

    // 0x142595999: mov rsi, rdx
    rsi = v6280;

    // 0x1425959a9: mov r13, qword ptr [rbp - 0x30]
    r13 = v4905;

    // 0x1425959b4: sub r14, rcx
    r14 = v6306;

    // 0x1425959b7: sub r14, rdx
    r14 = v6314;

    // 0x1425959cb: add rax, rcx
    rax = v6340;

    // 0x1425959ce: add rax, rdx
    rax = v6348;

    // 0x1425959e2: add rcx, rsi
    rcx = v6366;

    // 0x142595a13: add rcx, rsi
    rcx = v6409;

    // 0x142595a16: imul rcx, r8
    rcx = v6411;

    // 0x142595a2e: sub rsi, rdi
    rsi = v6423;

    // 0x142595a3e: imul r8, qword ptr [rbp - 0x10]
    r8 = v6455;

    // 0x142595a57: sub rsi, rdx
    rsi = v6467;

    // 0x142595a67: imul r9, rbx
    r9 = v6499;

    // 0x142595a7f: add rax, qword ptr [rbp - 0xc8]
    rax = v3574;

    // 0x142595a89: add rax, rdi
    rax = v6541;

    // 0x142595a8f: add rax, rdx
    rax = v6557;

    // 0x142595a95: add rax, r10
    rax = v6573;

    // 0x142595aaf: pop rbp
    rbp = v2057;

    // 0x140475f7f: mov rsp, r12
    rsp = v6091;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5725;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5820;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v5840;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v5898;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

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
    rdx = v6185;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14002605e: mov rax, rcx
    rax = v6633;

    // 0x140026061: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x14002606b: mov r10, rdx
    r10 = v6689;

    // 0x14002606e: imul r10, r9
    r10 = t30;

    // 0x140026072: mov r11, r10
    r11 = v6749;

    // 0x140026075: shr r11, 0x20
    r11 = t31;

    // 0x140026079: mov rcx, r10
    rcx = v6749;

    // 0x14002607c: shr rcx, 0x3c
    rcx = t32;

    // 0x140026080: shr r11, cl
    r11 = t33;

    // 0x140026083: xor r11, r10
    r11 = t34;

    // 0x140026086: imul r11, r9
    r11 = t35;

    // 0x14002608a: xor r11, rdx
    r11 = t36;

    // 0x14002608d: shl r8, 4
    r8 = t37;

    // 0x140026091: or r8, rax
    r8 = t38;

    // 0x140026094: mov bl, byte ptr [r8 + 8]
    rbx = t39;

    // 0x140026098: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x1400260ab: imul rax, r11
    rax = t40;

    // 0x1400260b9: xor rcx, rdx
    rcx = t41;

    // 0x1400260bc: xor rcx, rax
    rcx = t42;

    // 0x1400260c9: imul rax, r11
    rax = t43;

    // 0x1400260d4: sub rdx, rax
    rdx = t44;

    // 0x1400260d7: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t45;
    *(uint8_t*)0x7fff001fee4e = t46;
    *(uint8_t*)0x7fff001fee4d = t47;
    *(uint8_t*)0x7fff001fee4c = t48;
    *(uint8_t*)0x7fff001fee4b = t49;
    *(uint8_t*)0x7fff001fee4a = t50;
    *(uint8_t*)0x7fff001fee49 = t51;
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
    *(uint8_t*)0x7fff001fee77 = t52;
    *(uint8_t*)0x7fff001fee76 = t53;
    *(uint8_t*)0x7fff001fee75 = t54;
    *(uint8_t*)0x7fff001fee74 = t55;
    *(uint8_t*)0x7fff001fee73 = t56;
    *(uint8_t*)0x7fff001fee72 = t57;
    *(uint8_t*)0x7fff001fee71 = t58;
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
    *(uint8_t*)0x7fff001fee97 = t59;
    *(uint8_t*)0x7fff001fee96 = t60;
    *(uint8_t*)0x7fff001fee95 = t61;
    *(uint8_t*)0x7fff001fee94 = t62;
    *(uint8_t*)0x7fff001fee93 = t63;
    *(uint8_t*)0x7fff001fee92 = t64;
    *(uint8_t*)0x7fff001fee91 = t65;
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
    *(uint8_t*)0x7fff001feecf = t66;
    *(uint8_t*)0x7fff001feece = t67;
    *(uint8_t*)0x7fff001feecd = t68;
    *(uint8_t*)0x7fff001feecc = t69;
    *(uint8_t*)0x7fff001feecb = t70;
    *(uint8_t*)0x7fff001feeca = t71;
    *(uint8_t*)0x7fff001feec9 = t72;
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
    *(uint8_t*)0x7fff001fee27 = t73;
    *(uint8_t*)0x7fff001fee26 = t74;
    *(uint8_t*)0x7fff001fee25 = t75;
    *(uint8_t*)0x7fff001fee24 = t76;
    *(uint8_t*)0x7fff001fee23 = t77;
    *(uint8_t*)0x7fff001fee22 = t78;
    *(uint8_t*)0x7fff001fee21 = t79;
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
    *(uint8_t*)0x7fff001fef2f = t80;
    *(uint8_t*)0x7fff001fef2e = t81;
    *(uint8_t*)0x7fff001fef2d = t82;
    *(uint8_t*)0x7fff001fef2c = t83;
    *(uint8_t*)0x7fff001fef2b = t84;
    *(uint8_t*)0x7fff001fef2a = t85;
    *(uint8_t*)0x7fff001fef29 = t86;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t87;
    *(uint8_t*)0x7fff001fef3e = t88;
    *(uint8_t*)0x7fff001fef3d = t89;
    *(uint8_t*)0x7fff001fef3c = t90;
    *(uint8_t*)0x7fff001fef3b = t91;
    *(uint8_t*)0x7fff001fef3a = t92;
    *(uint8_t*)0x7fff001fef39 = t93;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t94;
    *(uint8_t*)0x7fff001fef46 = t95;
    *(uint8_t*)0x7fff001fef45 = t96;
    *(uint8_t*)0x7fff001fef44 = t97;
    *(uint8_t*)0x7fff001fef43 = t98;
    *(uint8_t*)0x7fff001fef42 = t99;
    *(uint8_t*)0x7fff001fef41 = t100;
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
    *(uint8_t*)0x7fff001fef67 = t101;
    *(uint8_t*)0x7fff001fef66 = t102;
    *(uint8_t*)0x7fff001fef65 = t103;
    *(uint8_t*)0x7fff001fef64 = t104;
    *(uint8_t*)0x7fff001fef63 = t105;
    *(uint8_t*)0x7fff001fef62 = t106;
    *(uint8_t*)0x7fff001fef61 = t107;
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
    *(uint8_t*)0x7fff001fef97 = t108;
    *(uint8_t*)0x7fff001fef96 = t109;
    *(uint8_t*)0x7fff001fef95 = t110;
    *(uint8_t*)0x7fff001fef94 = t111;
    *(uint8_t*)0x7fff001fef93 = t112;
    *(uint8_t*)0x7fff001fef92 = t113;
    *(uint8_t*)0x7fff001fef91 = t114;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t115;
    *(uint8_t*)0x7fff001fef9e = t116;
    *(uint8_t*)0x7fff001fef9d = t117;
    *(uint8_t*)0x7fff001fef9c = t118;
    *(uint8_t*)0x7fff001fef9b = t119;
    *(uint8_t*)0x7fff001fef9a = t120;
    *(uint8_t*)0x7fff001fef99 = t121;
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
    *(uint8_t*)0x7fff001fefb7 = t122;
    *(uint8_t*)0x7fff001fefb6 = t123;
    *(uint8_t*)0x7fff001fefb5 = t124;
    *(uint8_t*)0x7fff001fefb4 = t125;
    *(uint8_t*)0x7fff001fefb3 = t126;
    *(uint8_t*)0x7fff001fefb2 = t127;
    *(uint8_t*)0x7fff001fefb1 = t128;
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

    // 0x14046aa2e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400e9f87: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400e9f98: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142594e95: push rbp
    *(uint8_t*)0x7fff001fee37 = t101;
    *(uint8_t*)0x7fff001fee36 = t102;
    *(uint8_t*)0x7fff001fee35 = t103;
    *(uint8_t*)0x7fff001fee34 = t104;
    *(uint8_t*)0x7fff001fee33 = t105;
    *(uint8_t*)0x7fff001fee32 = t106;
    *(uint8_t*)0x7fff001fee31 = t107;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142594ebc: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x32f4b931663f2365;

    // 0x142594ec2: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v2813;

    // 0x142594ed5: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x32f4b931663f2366;

    // 0x142594ed8: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0xf1;
    *(uint8_t*)0x7fff001fedf6 = 0xac;
    *(uint8_t*)0x7fff001fedf5 = 0x30;
    *(uint8_t*)0x7fff001fedf4 = 0xca;
    *(uint8_t*)0x7fff001fedf3 = 0x6c;
    *(uint8_t*)0x7fff001fedf2 = 0xa9;
    *(uint8_t*)0x7fff001fedf1 = 0xdf;
    *(uint64_t*)0x7fff001fedf0 = v2794;

    // 0x142594ee2: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2854;

    // 0x142594f14: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2910;

    // 0x142594f24: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x7128b73edd17a36;

    // 0x142594f2e: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v2946;

    // 0x142594f5e: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2998;

    // 0x142594f67: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v2961;

    // 0x142594f78: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3035;

    // 0x142594f83: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x7f;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x1f;
    *(uint8_t*)0x7fff001fee09 = 0xee;
    *(uint64_t*)0x7fff001fee08 = v2673;

    // 0x142594ffa: cmp r13d, 0xb8e8ba
    *(bytes<0>*)<sym> = 0x0;

    // 0x142595007: cmp r15d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142595060: cmp qword ptr [rbp - 0x10], r10
    *(bytes<0>*)<sym> = v3035;

    // 0x142595068: cmp rsi, r10
    *(bytes<0>*)<sym> = v3130;

    // 0x142595073: test eax, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142595080: cmp r13d, 0xabe79d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425950af: cmp ebx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425950be: test edx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425950e3: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x3d;
    *(uint64_t*)0x7fff001fed68 = v3574;

    // 0x14259511c: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = 0x1;
    *(uint8_t*)0x7fff001fed86 = 0x52;
    *(uint8_t*)0x7fff001fed85 = 0xab;
    *(uint8_t*)0x7fff001fed84 = 0xe7;
    *(uint8_t*)0x7fff001fed83 = 0x9d;
    *(uint8_t*)0x7fff001fed82 = 0xb8;
    *(uint8_t*)0x7fff001fed81 = 0xe8;
    *(uint64_t*)0x7fff001fed80 = v3619;

    // 0x142595211: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x2;
    *(uint8_t*)0x7fff001feda1 = 0x60;
    *(uint64_t*)0x7fff001feda0 = v3920;

    // 0x14259521b: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x26;
    *(uint8_t*)0x7fff001fed76 = 0x9e;
    *(uint8_t*)0x7fff001fed75 = 0xfc;
    *(uint8_t*)0x7fff001fed74 = 0x6b;
    *(uint8_t*)0x7fff001fed73 = 0xc8;
    *(uint8_t*)0x7fff001fed72 = 0x83;
    *(uint8_t*)0x7fff001fed71 = 0xec;
    *(uint64_t*)0x7fff001fed70 = v3939;

    // 0x142595271: cmp r9, rax
    *(bytes<0>*)<sym> = 0x3aab352aea658012;

    // 0x14259527e: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4055;

    // 0x142595295: cmp r11, rax
    *(bytes<0>*)<sym> = 0x8a85488263caa6e4;

    // 0x142595345: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4283;

    // 0x1425953a0: cmp r10, rax
    *(bytes<0>*)<sym> = 0x90b537df5c0ed7dc;

    // 0x1425953d4: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4452;

    // 0x1425953e5: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = 0x35;
    *(uint8_t*)0x7fff001fed96 = 0x22;
    *(uint8_t*)0x7fff001fed95 = 0x20;
    *(uint8_t*)0x7fff001fed94 = 0xaf;
    *(uint8_t*)0x7fff001fed93 = 0x83;
    *(uint8_t*)0x7fff001fed92 = 0x53;
    *(uint8_t*)0x7fff001fed91 = 0x35;
    *(uint64_t*)0x7fff001fed90 = v4481;

    // 0x1425954d1: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4751;

    // 0x142595521: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x664dca657bb7b4d3;

    // 0x142595553: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4905;

    // 0x142595561: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0xef;
    *(uint8_t*)0x7fff001fedae = 0x7c;
    *(uint8_t*)0x7fff001fedad = 0x97;
    *(uint8_t*)0x7fff001fedac = 0x7d;
    *(uint8_t*)0x7fff001fedab = 0xda;
    *(uint8_t*)0x7fff001fedaa = 0xf0;
    *(uint8_t*)0x7fff001feda9 = 0x67;
    *(uint64_t*)0x7fff001feda8 = v4934;

    // 0x14259556e: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x8f;
    *(uint8_t*)0x7fff001fede6 = 0x5d;
    *(uint8_t*)0x7fff001fede5 = 0xc0;
    *(uint8_t*)0x7fff001fede4 = 0xb1;
    *(uint8_t*)0x7fff001fede3 = 0xf;
    *(uint8_t*)0x7fff001fede2 = 0xc8;
    *(uint8_t*)0x7fff001fede1 = 0xfa;
    *(uint64_t*)0x7fff001fede0 = v4741;

    // 0x142595575: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = 0x6c;
    *(uint8_t*)0x7fff001fedde = 0xd8;
    *(uint8_t*)0x7fff001feddd = 0x62;
    *(uint8_t*)0x7fff001feddc = 0xac;
    *(uint8_t*)0x7fff001feddb = 0xc6;
    *(uint8_t*)0x7fff001fedda = 0x37;
    *(uint8_t*)0x7fff001fedd9 = 0x37;
    *(uint64_t*)0x7fff001fedd8 = v4768;

    // 0x14259564f: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5222;

    // 0x14259568d: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0xec;
    *(uint8_t*)0x7fff001fee2e = 0x57;
    *(uint8_t*)0x7fff001fee2d = 0x2c;
    *(uint8_t*)0x7fff001fee2c = 0xed;
    *(uint8_t*)0x7fff001fee2b = 0xd6;
    *(uint8_t*)0x7fff001fee2a = 0xcf;
    *(uint8_t*)0x7fff001fee29 = 0x59;
    *(uint64_t*)0x7fff001fee28 = v5292;

    // 0x142595699: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t129;
    *(uint8_t*)0x7fff001fedce = t130;
    *(uint8_t*)0x7fff001fedcd = t131;
    *(uint8_t*)0x7fff001fedcc = t132;
    *(uint8_t*)0x7fff001fedcb = t133;
    *(uint8_t*)0x7fff001fedca = t134;
    *(uint8_t*)0x7fff001fedc9 = t135;
    *(uint64_t*)0x7fff001fedc8 = v5307;

    // 0x1425956a1: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x60;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x4;
    *(uint64_t*)0x7fff001fedd0 = v5320;

    // 0x1425956ac: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t136;
    *(uint8_t*)0x7fff001fedc6 = t137;
    *(uint8_t*)0x7fff001fedc5 = t138;
    *(uint8_t*)0x7fff001fedc4 = t139;
    *(uint8_t*)0x7fff001fedc3 = t140;
    *(uint8_t*)0x7fff001fedc2 = t141;
    *(uint8_t*)0x7fff001fedc1 = t142;
    *(uint64_t*)0x7fff001fedc0 = v5333;

    // 0x1425956be: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t143;
    *(uint8_t*)0x7fff001fedbe = t144;
    *(uint8_t*)0x7fff001fedbd = t145;
    *(uint8_t*)0x7fff001fedbc = t146;
    *(uint8_t*)0x7fff001fedbb = t147;
    *(uint8_t*)0x7fff001fedba = t148;
    *(uint8_t*)0x7fff001fedb9 = t149;
    *(uint64_t*)0x7fff001fedb8 = v5348;

    // 0x1425956d1: mov qword ptr [r12 + rcx], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x2;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v5365;

    // 0x1425956f8: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x8a0ca52e91c77a0b;

    // 0x14259576c: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0xb7;
    *(uint8_t*)0x7fff001fee16 = 0xff;
    *(uint8_t*)0x7fff001fee15 = 0xd1;
    *(uint8_t*)0x7fff001fee14 = 0x83;
    *(uint8_t*)0x7fff001fee13 = 0x53;
    *(uint8_t*)0x7fff001fee12 = 0x4b;
    *(uint8_t*)0x7fff001fee11 = 0x9;
    *(uint64_t*)0x7fff001fee10 = v5565;

    // 0x1425957d2: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5559;

    // 0x1425958b6: and r9d, 0x6bd3bc
    *(bytes<0>*)<sym> = t150;

    // 0x1425958bf: cmp rdi, rcx
    *(bytes<0>*)<sym> = t151;

    // 0x1425958c6: or esi, r9d
    *(bytes<0>*)<sym> = t152;

    // 0x1425958c9: cmp rcx, r15
    *(bytes<0>*)<sym> = t153;

    // 0x1425958d4: mov qword ptr [rcx], r15
    *(uint8_t*)0x7fff001fee47 = 0xb7;
    *(uint8_t*)0x7fff001fee46 = 0xff;
    *(uint8_t*)0x7fff001fee45 = 0xd1;
    *(uint8_t*)0x7fff001fee44 = 0x83;
    *(uint8_t*)0x7fff001fee43 = 0x53;
    *(uint8_t*)0x7fff001fee42 = 0x4b;
    *(uint8_t*)0x7fff001fee41 = 0x9;
    *(uint64_t*)0x7fff001fee40 = v6034;

    // 0x1425958d7: mov qword ptr [rcx + 8], r12
    *(uint8_t*)0x7fff001fee4f = t154;
    *(uint8_t*)0x7fff001fee4e = t155;
    *(uint8_t*)0x7fff001fee4d = t156;
    *(uint8_t*)0x7fff001fee4c = t157;
    *(uint8_t*)0x7fff001fee4b = t158;
    *(uint8_t*)0x7fff001fee4a = t159;
    *(uint8_t*)0x7fff001fee49 = t160;
    *(uint64_t*)0x7fff001fee48 = v5725;

    // 0x1425958db: mov qword ptr [rcx + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t161;
    *(uint8_t*)0x7fff001fee76 = t162;
    *(uint8_t*)0x7fff001fee75 = t163;
    *(uint8_t*)0x7fff001fee74 = t164;
    *(uint8_t*)0x7fff001fee73 = t165;
    *(uint8_t*)0x7fff001fee72 = t166;
    *(uint8_t*)0x7fff001fee71 = t167;
    *(uint64_t*)0x7fff001fee70 = v5820;

    // 0x1425958df: mov qword ptr [rcx + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x6;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v5840;

    // 0x1425958e3: mov qword ptr [rcx + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v5898;

    // 0x1425958ed: adc ebx, 0
    *(bytes<0>*)<sym> = t168;

    // 0x1425958f0: sub ebx, esi
    *(bytes<0>*)<sym> = t169;

    // 0x142595903: add ebx, 0x35e9de
    *(bytes<0>*)<sym> = t170;

    // 0x14259592c: mov qword ptr [rcx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t171;
    *(uint8_t*)0x7fff001fefb6 = t172;
    *(uint8_t*)0x7fff001fefb5 = t173;
    *(uint8_t*)0x7fff001fefb4 = t174;
    *(uint8_t*)0x7fff001fefb3 = t175;
    *(uint8_t*)0x7fff001fefb2 = t176;
    *(uint8_t*)0x7fff001fefb1 = t177;
    *(uint64_t*)0x7fff001fefb0 = v6185;

    // 0x1425959e5: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xd1;
    *(uint8_t*)0x7fff001fefde = 0xbe;
    *(uint8_t*)0x7fff001fefdd = 0x6;
    *(uint8_t*)0x7fff001fefdc = 0xcf;
    *(uint8_t*)0x7fff001fefdb = 0xc5;
    *(uint8_t*)0x7fff001fefda = 0x3c;
    *(uint8_t*)0x7fff001fefd9 = 0xb7;
    *(uint64_t*)0x7fff001fefd8 = v6378;

    // 0x140475f82: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0x5f;
    *(uint64_t*)0x7fff001fee38 = 0x140475f87;

    // 0x140475f8f: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0x5f;
    *(uint64_t*)0x7fff001feff8 = 0x140475f93;

    // 0x140026058: push rsi
    *(uint8_t*)0x7fff001feff7 = t178;
    *(uint8_t*)0x7fff001feff6 = t179;
    *(uint8_t*)0x7fff001feff5 = t180;
    *(uint8_t*)0x7fff001feff4 = t181;
    *(uint8_t*)0x7fff001feff3 = t182;
    *(uint8_t*)0x7fff001feff2 = t183;
    *(uint8_t*)0x7fff001feff1 = t184;
    *(uint64_t*)0x7fff001feff0 = v6653;

    // 0x140026059: push rbx
    *(uint8_t*)0x7fff001fefef = t185;
    *(uint8_t*)0x7fff001fefee = t186;
    *(uint8_t*)0x7fff001fefed = t187;
    *(uint8_t*)0x7fff001fefec = t188;
    *(uint8_t*)0x7fff001fefeb = t189;
    *(uint8_t*)0x7fff001fefea = t190;
    *(uint8_t*)0x7fff001fefe9 = t191;
    *(uint64_t*)0x7fff001fefe8 = v6683;

    // 0x1400260d7: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x2;
    *(uint8_t*)0x7fff001fefb9 = 0x60;
    *(uint64_t*)0x7fff001fefb8 = 0x1400260d9;

    // 0xb30f1d6ba086b6f8: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t192;
    *(uint8_t*)0xf3a266eba8effba0 = t192;

    // 0xb30f1d6ba086b6fa: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t193;
    *(uint8_t*)0xf3a266eba8effba0 = t193;

    // 0xb30f1d6ba086b6fc: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t194;
    *(uint8_t*)0xf3a266eba8effba0 = t194;

    // 0xb30f1d6ba086b6fe: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t195;
    *(uint8_t*)0xf3a266eba8effba0 = t195;

    // 0xb30f1d6ba086b700: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t196;
    *(uint8_t*)0xf3a266eba8effba0 = t196;

    // 0xb30f1d6ba086b702: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t197;
    *(uint8_t*)0xf3a266eba8effba0 = t197;

    // 0xb30f1d6ba086b704: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t198;
    *(uint8_t*)0xf3a266eba8effba0 = t198;

    // 0xb30f1d6ba086b706: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t199;
    *(uint8_t*)0xf3a266eba8effba0 = t199;

    // 0xb30f1d6ba086b708: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t200;
    *(uint8_t*)0xf3a266eba8effba0 = t200;

    // 0xb30f1d6ba086b70a: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t201;
    *(uint8_t*)0xf3a266eba8effba0 = t201;

    // 0xb30f1d6ba086b70c: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t202;
    *(uint8_t*)0xf3a266eba8effba0 = t202;

    // 0xb30f1d6ba086b70e: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t203;
    *(uint8_t*)0xf3a266eba8effba0 = t203;

    // 0xb30f1d6ba086b710: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t204;
    *(uint8_t*)0xf3a266eba8effba0 = t204;

    // 0xb30f1d6ba086b712: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t205;
    *(uint8_t*)0xf3a266eba8effba0 = t205;

    // 0xb30f1d6ba086b714: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t206;
    *(uint8_t*)0xf3a266eba8effba0 = t206;

    // 0xb30f1d6ba086b716: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t207;
    *(uint8_t*)0xf3a266eba8effba0 = t207;

    // 0xb30f1d6ba086b718: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t208;
    *(uint8_t*)0xf3a266eba8effba0 = t208;

    // 0xb30f1d6ba086b71a: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t209;
    *(uint8_t*)0xf3a266eba8effba0 = t209;

    // 0xb30f1d6ba086b71c: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t210;
    *(uint8_t*)0xf3a266eba8effba0 = t210;

    // 0xb30f1d6ba086b71e: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t211;
    *(uint8_t*)0xf3a266eba8effba0 = t211;

    // 0xb30f1d6ba086b720: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t212;
    *(uint8_t*)0xf3a266eba8effba0 = t212;

    // 0xb30f1d6ba086b722: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t213;
    *(uint8_t*)0xf3a266eba8effba0 = t213;

    // 0xb30f1d6ba086b724: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t214;
    *(uint8_t*)0xf3a266eba8effba0 = t214;

    // 0xb30f1d6ba086b726: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t215;
    *(uint8_t*)0xf3a266eba8effba0 = t215;

    // 0xb30f1d6ba086b728: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t216;
    *(uint8_t*)0xf3a266eba8effba0 = t216;

    // 0xb30f1d6ba086b72a: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t217;
    *(uint8_t*)0xf3a266eba8effba0 = t217;

    // 0xb30f1d6ba086b72c: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t218;
    *(uint8_t*)0xf3a266eba8effba0 = t218;

    // 0xb30f1d6ba086b72e: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t219;
    *(uint8_t*)0xf3a266eba8effba0 = t219;

    // 0xb30f1d6ba086b730: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t220;
    *(uint8_t*)0xf3a266eba8effba0 = t220;

    // 0xb30f1d6ba086b732: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t221;
    *(uint8_t*)0xf3a266eba8effba0 = t221;

    // 0xb30f1d6ba086b734: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t222;
    *(uint8_t*)0xf3a266eba8effba0 = t222;

    // 0xb30f1d6ba086b736: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t223;
    *(uint8_t*)0xf3a266eba8effba0 = t223;

    // 0xb30f1d6ba086b738: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t224;
    *(uint8_t*)0xf3a266eba8effba0 = t224;

    // 0xb30f1d6ba086b73a: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t225;
    *(uint8_t*)0xf3a266eba8effba0 = t225;

    // 0xb30f1d6ba086b73c: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t226;
    *(uint8_t*)0xf3a266eba8effba0 = t226;

    // 0xb30f1d6ba086b73e: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t227;
    *(uint8_t*)0xf3a266eba8effba0 = t227;

    // 0xb30f1d6ba086b740: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t228;
    *(uint8_t*)0xf3a266eba8effba0 = t228;

    // 0xb30f1d6ba086b742: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t229;
    *(uint8_t*)0xf3a266eba8effba0 = t229;

    // 0xb30f1d6ba086b744: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t230;
    *(uint8_t*)0xf3a266eba8effba0 = t230;

    // 0xb30f1d6ba086b746: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t231;
    *(uint8_t*)0xf3a266eba8effba0 = t231;

    // 0xb30f1d6ba086b748: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t232;
    *(uint8_t*)0xf3a266eba8effba0 = t232;

    // 0xb30f1d6ba086b74a: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t233;
    *(uint8_t*)0xf3a266eba8effba0 = t233;

    // 0xb30f1d6ba086b74c: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t234;
    *(uint8_t*)0xf3a266eba8effba0 = t234;
```
