# Devirtualized pseudocode — chain adll_18221e22f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18221e22f` |
| seed | `0x1b2ff1ca015dd33a` |
| insns_emulated | `950` |
| expected_insns | `859` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18005c69d)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18005c69d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 842 |
| raw mem_writes | 1153 |
| stmts after lifting | 1995 |
| constant-only writes before fold | 1322 |
| constant-only writes after fold  | 1322 |
| byte-stores coalesced | 113 |
| stmts killed by DCE | 648 |
| CSE duplicate RHS avoided | 16 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.06 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x8b49c41cd1dd4635
   rdx = 0xb2d72a2ba3d3dd3f
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18005c69d
```

## CSE common sub-expressions

```
    t1 = (v2839 - v2833)
    t2 = concat(extract<63:8>(v2665), 0x0)
    t3 = (v3204 - v2805)
    t4 = (v2837 - v3655)
    t5 = (v3657 - v3695)
    t6 = (v3710 + v3702)
    t7 = (v3695 + v3655)
    t8 = (v5679 - v5681)
    t9 = (v5641 + v5683)
   t10 = (v5683 + v5660)
   t11 = (v5801 - v5803)
   t12 = (v5862 - v5803)
   t13 = (v5993 - v5995)
   t14 = (v5973 + v5997)
   t15 = (v5997 + v5983)
   t16 = (v6069 - v6071)
   t17 = -(v6089)
   t18 = (v6073 - v6111)
   t19 = (v6127 - v6089)
   t20 = (v5973 + v6129)
   t21 = (v6129 + v5983)
   t22 = (v6157 - v6107)
   t23 = (v6193 - v6107)
   t24 = (v6107 + v6089)
   t25 = (v6292 - v6330)
   t26 = (v6488 - v6486)
   t27 = (v6514 - v6506)
   t28 = (v6490 - v6528)
   t29 = (v6550 - v6506)
   t30 = (v6560 - v6524)
   t31 = (v6524 + v6506)
   t32 = concat(extract<63:8>(v6704), 0x1)
   t33 = extract<63:0>(bvudiv(0x8674e0dfb2d72a2ba3d3dd3f, zext<?>(v7155)))
   t34 = extract<63:0>(bvurem(0x8674e0dfb2d72a2ba3d3dd3f, zext<?>(v7155)))
   t35 = extract<63:56>(v2056)
   t36 = extract<55:48>(v2056)
   t37 = extract<47:40>(v2056)
   t38 = extract<39:32>(v2056)
   t39 = extract<31:24>(v2056)
   t40 = extract<23:16>(v2056)
   t41 = extract<15:8>(v2056)
   t42 = extract<63:56>(v2055)
   t43 = extract<55:48>(v2055)
   t44 = extract<47:40>(v2055)
   t45 = extract<39:32>(v2055)
   t46 = extract<31:24>(v2055)
   t47 = extract<23:16>(v2055)
   t48 = extract<15:8>(v2055)
   t49 = extract<63:56>(v2049)
   t50 = extract<55:48>(v2049)
   t51 = extract<47:40>(v2049)
   t52 = extract<39:32>(v2049)
   t53 = extract<31:24>(v2049)
   t54 = extract<23:16>(v2049)
   t55 = extract<15:8>(v2049)
   t56 = extract<63:56>(v2053)
   t57 = extract<55:48>(v2053)
   t58 = extract<47:40>(v2053)
   t59 = extract<39:32>(v2053)
   t60 = extract<31:24>(v2053)
   t61 = extract<23:16>(v2053)
   t62 = extract<15:8>(v2053)
   t63 = extract<63:56>(v2054)
   t64 = extract<55:48>(v2054)
   t65 = extract<47:40>(v2054)
   t66 = extract<39:32>(v2054)
   t67 = extract<31:24>(v2054)
   t68 = extract<23:16>(v2054)
   t69 = extract<15:8>(v2054)
   t70 = extract<63:56>(v2050)
   t71 = extract<55:48>(v2050)
   t72 = extract<47:40>(v2050)
   t73 = extract<39:32>(v2050)
   t74 = extract<31:24>(v2050)
   t75 = extract<23:16>(v2050)
   t76 = extract<15:8>(v2050)
   t77 = extract<63:56>(v2059)
   t78 = extract<55:48>(v2059)
   t79 = extract<47:40>(v2059)
   t80 = extract<39:32>(v2059)
   t81 = extract<31:24>(v2059)
   t82 = extract<23:16>(v2059)
   t83 = extract<15:8>(v2059)
   t84 = extract<63:56>(v2058)
   t85 = extract<55:48>(v2058)
   t86 = extract<47:40>(v2058)
   t87 = extract<39:32>(v2058)
   t88 = extract<31:24>(v2058)
   t89 = extract<23:16>(v2058)
   t90 = extract<15:8>(v2058)
   t91 = extract<63:56>(v2057)
   t92 = extract<55:48>(v2057)
   t93 = extract<47:40>(v2057)
   t94 = extract<39:32>(v2057)
   t95 = extract<31:24>(v2057)
   t96 = extract<23:16>(v2057)
   t97 = extract<15:8>(v2057)
   t98 = extract<63:56>(v2048)
   t99 = extract<55:48>(v2048)
  t100 = extract<47:40>(v2048)
  t101 = extract<39:32>(v2048)
  t102 = extract<31:24>(v2048)
  t103 = extract<23:16>(v2048)
  t104 = extract<15:8>(v2048)
  t105 = extract<63:56>(v2051)
  t106 = extract<55:48>(v2051)
  t107 = extract<47:40>(v2051)
  t108 = extract<39:32>(v2051)
  t109 = extract<31:24>(v2051)
  t110 = extract<23:16>(v2051)
  t111 = extract<15:8>(v2051)
  t112 = extract<63:56>(v2820)
  t113 = extract<55:48>(v2820)
  t114 = extract<47:40>(v2820)
  t115 = extract<39:32>(v2820)
  t116 = extract<31:24>(v2820)
  t117 = extract<23:16>(v2820)
  t118 = extract<15:8>(v2820)
  t119 = extract<63:56>(v2833)
  t120 = extract<55:48>(v2833)
  t121 = extract<47:40>(v2833)
  t122 = extract<39:32>(v2833)
  t123 = extract<31:24>(v2833)
  t124 = extract<23:16>(v2833)
  t125 = extract<15:8>(v2833)
  t126 = extract<63:56>(v2951)
  t127 = extract<55:48>(v2951)
  t128 = extract<47:40>(v2951)
  t129 = extract<39:32>(v2951)
  t130 = extract<31:24>(v2951)
  t131 = extract<23:16>(v2951)
  t132 = extract<15:8>(v2951)
  t133 = extract<63:56>(v2964)
  t134 = extract<55:48>(v2964)
  t135 = extract<47:40>(v2964)
  t136 = extract<39:32>(v2964)
  t137 = extract<31:24>(v2964)
  t138 = extract<23:16>(v2964)
  t139 = extract<15:8>(v2964)
  t140 = extract<63:56>(v2977)
  t141 = extract<55:48>(v2977)
  t142 = extract<47:40>(v2977)
  t143 = extract<39:32>(v2977)
  t144 = extract<31:24>(v2977)
  t145 = extract<23:16>(v2977)
  t146 = extract<15:8>(v2977)
  t147 = extract<63:56>(v2990)
  t148 = extract<55:48>(v2990)
  t149 = extract<47:40>(v2990)
  t150 = extract<39:32>(v2990)
  t151 = extract<31:24>(v2990)
  t152 = extract<23:16>(v2990)
  t153 = extract<15:8>(v2990)
  t154 = extract<63:56>(v3003)
  t155 = extract<55:48>(v3003)
  t156 = extract<47:40>(v3003)
  t157 = extract<39:32>(v3003)
  t158 = extract<31:24>(v3003)
  t159 = extract<23:16>(v3003)
  t160 = extract<15:8>(v3003)
  t161 = extract<63:56>(v3016)
  t162 = extract<55:48>(v3016)
  t163 = extract<47:40>(v3016)
  t164 = extract<39:32>(v3016)
  t165 = extract<31:24>(v3016)
  t166 = extract<23:16>(v3016)
  t167 = extract<15:8>(v3016)
  t168 = extract<63:56>(v3042)
  t169 = extract<55:48>(v3042)
  t170 = extract<47:40>(v3042)
  t171 = extract<39:32>(v3042)
  t172 = extract<31:24>(v3042)
  t173 = extract<23:16>(v3042)
  t174 = extract<15:8>(v3042)
  t175 = extract<63:56>(v3055)
  t176 = extract<55:48>(v3055)
  t177 = extract<47:40>(v3055)
  t178 = extract<39:32>(v3055)
  t179 = extract<31:24>(v3055)
  t180 = extract<23:16>(v3055)
  t181 = extract<15:8>(v3055)
  t182 = extract<63:56>(v2805)
  t183 = extract<55:48>(v2805)
  t184 = extract<47:40>(v2805)
  t185 = extract<39:32>(v2805)
  t186 = extract<31:24>(v2805)
  t187 = extract<23:16>(v2805)
  t188 = extract<15:8>(v2805)
  t189 = extract<63:56>(v6269)
  t190 = extract<55:48>(v6269)
  t191 = extract<47:40>(v6269)
  t192 = extract<39:32>(v6269)
  t193 = extract<31:24>(v6269)
  t194 = extract<23:16>(v6269)
  t195 = extract<15:8>(v6269)
  t196 = extract<63:56>(v5771)
  t197 = extract<55:48>(v5771)
  t198 = extract<47:40>(v5771)
  t199 = extract<39:32>(v5771)
  t200 = extract<31:24>(v5771)
  t201 = extract<23:16>(v5771)
  t202 = extract<15:8>(v5771)
  t203 = extract<63:56>(v6061)
  t204 = extract<55:48>(v6061)
  t205 = extract<47:40>(v6061)
  t206 = extract<39:32>(v6061)
  t207 = extract<31:24>(v6061)
  t208 = extract<23:16>(v6061)
  t209 = extract<15:8>(v6061)
  t210 = extract<63:56>(v6704)
  t211 = extract<55:48>(v6704)
  t212 = extract<47:40>(v6704)
  t213 = extract<39:32>(v6704)
  t214 = extract<31:24>(v6704)
  t215 = extract<23:16>(v6704)
  t216 = extract<15:8>(v6704)
  t217 = extract<63:56>(v6636)
  t218 = extract<55:48>(v6636)
  t219 = extract<47:40>(v6636)
  t220 = extract<39:32>(v6636)
  t221 = extract<31:24>(v6636)
  t222 = extract<23:16>(v6636)
  t223 = extract<15:8>(v6636)
  t224 = extract<63:56>(v7181)
  t225 = extract<55:48>(v7181)
  t226 = extract<47:40>(v7181)
  t227 = extract<39:32>(v7181)
  t228 = extract<31:24>(v7181)
  t229 = extract<23:16>(v7181)
  t230 = extract<15:8>(v7181)
  t231 = extract<63:56>(v7171)
  t232 = extract<55:48>(v7171)
  t233 = extract<47:40>(v7171)
  t234 = extract<39:32>(v7171)
  t235 = extract<31:24>(v7171)
  t236 = extract<23:16>(v7171)
  t237 = extract<15:8>(v7171)
  t238 = extract<63:56>(v7137)
  t239 = extract<55:48>(v7137)
  t240 = extract<47:40>(v7137)
  t241 = extract<39:32>(v7137)
  t242 = extract<31:24>(v7137)
  t243 = extract<23:16>(v7137)
  t244 = extract<15:8>(v7137)
  t245 = (v7193 & v7312)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18221a0f4: pop rax
    rax = v2497;

    // 0x18221a122: pop rbx
    rbx = v2056;

    // 0x18221a123: pop rax
    rax = v2598;

    // 0x182253227: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x182227ca2: mov rbp, rsp
    rbp = v2770;

    // 0x182227cac: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x182227cb7: mov r11, qword ptr [r12 + 8]
    r11 = v2056;

    // 0x182227cc5: mov rax, qword ptr [r12 + 0x28]
    rax = v2055;

    // 0x182227cd1: mov r8, qword ptr [r12 + 0x50]
    r8 = v2054;

    // 0x182227cd6: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x182227ce5: mov rsi, rcx
    rsi = v2837;

    // 0x182227ce8: sub rsi, r8
    rsi = t1;

    // 0x182227d27: setb bl
    rbx = t2;

    // 0x182227d2d: or bl, al
    rbx = t2;

    // 0x182227d2f: mov r14, rax
    r14 = v2877;

    // 0x182227d3d: mov rax, qword ptr [r12 + 0x30]
    rax = v2049;

    // 0x182227d46: mov rax, qword ptr [r12 + 0x38]
    rax = v2053;

    // 0x182227d4f: mov rax, qword ptr [r12 + 0x68]
    rax = v2050;

    // 0x182227d5b: mov rax, qword ptr [r12 + 0xd8]
    rax = v2059;

    // 0x182227d6a: mov rax, qword ptr [r12 + 0x118]
    rax = v2058;

    // 0x182227d79: mov rax, qword ptr [r12 + 0x130]
    rax = v2057;

    // 0x182227d88: mov rax, qword ptr [r12 + 0x148]
    rax = v2484;

    // 0x182227d94: mov rax, qword ptr [r12 + 0x160]
    rax = v2048;

    // 0x182227da3: mov rax, qword ptr [r12 + 0x168]
    rax = v2051;

    // 0x182227db2: mov r13, qword ptr [r12 + 0x188]
    r13 = v2598;

    // 0x182227dbe: mov rax, qword ptr [r12 + 0x190]
    rax = v2652;

    // 0x182227dea: or rsi, r9
    rsi = v3089;

    // 0x182227e0a: mov r8, rcx
    r8 = v2837;

    // 0x182227e32: mov rsi, rcx
    rsi = v2837;

    // 0x182227e3c: sub rsi, r11
    rsi = t3;

    // 0x182227e54: mov r8, rcx
    r8 = v2837;

    // 0x182227e5a: mov r9, r8
    r9 = v3251;

    // 0x182227e74: add rdx, r11
    rdx = v3283;

    // 0x182227ec3: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2896;

    // 0x182227ec7: imul r15, rsi
    r15 = v3368;

    // 0x182227f15: sub r9, r11
    r9 = v3460;

    // 0x182227f2f: add r15, r11
    r15 = v3486;

    // 0x182227f36: add r15, rbx
    r15 = v3505;

    // 0x182227f43: mov rbx, r10
    rbx = v2835;

    // 0x182227f95: imul r9, rsi
    r9 = v3616;

    // 0x182227fa3: mov r13, qword ptr [rbp - 0x10]
    r13 = v2964;

    // 0x182227fa7: sub rcx, r13
    rcx = t4;

    // 0x182227faa: mov rax, rdi
    rax = v2945;

    // 0x182227fc9: sub rcx, r12
    rcx = t5;

    // 0x182227fd6: add r8, rcx
    r8 = t6;

    // 0x182227fdd: add r12, r13
    r12 = t7;

    // 0x182227fea: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2807;

    // 0x182227fee: mov rbx, rdx
    rbx = v3734;

    // 0x182227ff8: mov rcx, rbx
    rcx = v3745;

    // 0x182227fff: mov r11, rbx
    r11 = v3745;

    // 0x182228009: add r12, r8
    r12 = v3724;

    // 0x18222801d: mov r9, rdx
    r9 = v3734;

    // 0x182228027: mov rcx, r9
    rcx = v3804;

    // 0x18222802e: mov rax, r9
    rax = v3804;

    // 0x182228045: mov r13, rdx
    r13 = v3734;

    // 0x18222804f: mov rcx, r13
    rcx = v3851;

    // 0x182228056: mov r9, r13
    r9 = v3851;

    // 0x182228078: mov rbx, rdx
    rbx = v3734;

    // 0x182228082: mov rcx, rbx
    rcx = v3913;

    // 0x182228089: mov r13, rbx
    r13 = v3913;

    // 0x1822280b7: mov r8, rdi
    r8 = v2945;

    // 0x1822280be: add r8, r10
    r8 = v3567;

    // 0x1822280ec: mov rax, rdx
    rax = v3734;

    // 0x1822280f6: mov rcx, rax
    rcx = v4047;

    // 0x1822280fd: mov r13, rax
    r13 = v4047;

    // 0x182228123: mov r10, rcx
    r10 = v4111;

    // 0x182228130: mov r14, rdx
    r14 = v3734;

    // 0x182228133: mov rbx, rdx
    rbx = v3734;

    // 0x18222813d: mov rcx, rbx
    rcx = v4128;

    // 0x182228144: mov r11, rbx
    r11 = v4128;

    // 0x182228158: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3321;

    // 0x18222815c: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3291;

    // 0x18222817f: mov rsi, r14
    rsi = v4117;

    // 0x182228189: mov rcx, rsi
    rcx = v4214;

    // 0x182228190: mov r9, rsi
    r9 = v4214;

    // 0x1822281ae: mov rbx, r14
    rbx = v4117;

    // 0x1822281b8: mov rcx, rbx
    rcx = v4272;

    // 0x1822281bf: mov rsi, rbx
    rsi = v4272;

    // 0x1822281d6: mov rdx, rcx
    rdx = v4303;

    // 0x1822281f4: mov r9, r14
    r9 = v4117;

    // 0x1822281fe: mov rcx, r9
    rcx = v4352;

    // 0x182228205: mov rbx, r9
    rbx = v4352;

    // 0x18222823a: mov r9, rax
    r9 = v4421;

    // 0x182228248: mov r13, qword ptr [rbp - 0x18]
    r13 = v2896;

    // 0x18222824f: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3527;

    // 0x18222825f: sub rsi, rdi
    rsi = v4458;

    // 0x182228269: imul rsi, rax
    rsi = v4460;

    // 0x18222826d: mov rax, rcx
    rax = v4383;

    // 0x18222827b: mov rdx, rcx
    rdx = v4508;

    // 0x182228288: mov r9, r14
    r9 = v4117;

    // 0x182228292: mov rcx, r9
    rcx = v4523;

    // 0x182228299: mov r10, r9
    r10 = v4523;

    // 0x1822282c9: add rsi, rdi
    rsi = v4481;

    // 0x1822282cc: mov rax, r10
    rax = v4594;

    // 0x1822282e3: add r9, rsi
    r9 = v4612;

    // 0x1822282f0: mov r15, qword ptr [rbp - 0x40]
    r15 = v3068;

    // 0x1822282f4: mov rdi, r15
    rdi = v4654;

    // 0x1822282f7: xor rdi, rsi
    rdi = v4652;

    // 0x1822282fe: mov rcx, rdi
    rcx = v4665;

    // 0x182228305: mov rdx, rdi
    rdx = v4665;

    // 0x182228319: mov r8, r15
    r8 = v4654;

    // 0x18222831c: xor r8, rax
    r8 = v4694;

    // 0x182228323: mov rcx, r8
    rcx = v4705;

    // 0x18222832a: mov r11, r8
    r11 = v4705;

    // 0x18222835c: mov rdi, r15
    rdi = v4654;

    // 0x18222835f: xor rdi, rax
    rdi = v4772;

    // 0x182228366: mov rcx, rdi
    rcx = v4783;

    // 0x18222836d: mov r8, rdi
    r8 = v4783;

    // 0x18222838e: mov r8, qword ptr [rbp - 0x20]
    r8 = v2877;

    // 0x182228397: mov r13, rbx
    r13 = v4449;

    // 0x1822283c2: mov rsi, r15
    rsi = v4654;

    // 0x1822283c5: xor rsi, rax
    rsi = v4888;

    // 0x1822283cc: mov rcx, rsi
    rcx = v4899;

    // 0x1822283d3: mov rdi, rsi
    rdi = v4899;

    // 0x1822283fc: mov r8, rcx
    r8 = v4970;

    // 0x182228409: mov rsi, r15
    rsi = v4654;

    // 0x18222840c: xor rsi, rax
    rsi = v4974;

    // 0x182228413: mov rcx, rsi
    rcx = v4985;

    // 0x18222841a: mov rdi, rsi
    rdi = v4985;

    // 0x18222842a: mov r10, r8
    r10 = v5016;

    // 0x18222843e: sub rdi, r14
    rdi = v5054;

    // 0x18222844b: mov r8, r15
    r8 = v4654;

    // 0x18222844e: xor r8, rdx
    r8 = v5070;

    // 0x182228455: mov rcx, r8
    rcx = v5081;

    // 0x18222845c: mov rax, r8
    rax = v5081;

    // 0x182228484: mov rdi, r15
    rdi = v4654;

    // 0x182228487: xor rdi, rdx
    rdi = v5131;

    // 0x18222848e: mov rcx, rdi
    rcx = v5142;

    // 0x182228495: mov r8, rdi
    r8 = v5142;

    // 0x1822284c0: mov r8, r15
    r8 = v4654;

    // 0x1822284c3: xor r8, rdx
    r8 = v5198;

    // 0x1822284ca: mov rcx, r8
    rcx = v5209;

    // 0x1822284d1: mov r11, r8
    r11 = v5209;

    // 0x1822284f6: mov r10, qword ptr [rbp - 0x50]
    r10 = v3438;

    // 0x182228504: add rdx, r9
    rdx = v4644;

    // 0x182228530: mov r11, r15
    r11 = v4654;

    // 0x182228533: xor r11, rdi
    r11 = v5326;

    // 0x18222853a: mov rcx, r11
    rcx = v5337;

    // 0x182228541: mov r8, r11
    r8 = v5337;

    // 0x182228572: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3636;

    // 0x182228580: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3667;

    // 0x182228584: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2964;

    // 0x182228588: mov rcx, qword ptr [rcx + rdi]
    rcx = v3196;

    // 0x1822285b0: xor r15, r8
    r15 = v5459;

    // 0x1822285b7: mov rcx, r15
    rcx = v5468;

    // 0x1822285be: mov r11, r15
    r11 = v5468;

    // 0x1822285dc: mov rax, r11
    rax = v5517;

    // 0x1822285e2: sub rax, r14
    rax = v5537;

    // 0x1822285e5: sub rax, rsi
    rax = v5545;

    // 0x1822285e8: sub rax, r13
    rax = v5553;

    // 0x1822285ff: add rdx, r13
    rdx = v5579;

    // 0x182228613: add rax, rcx
    rax = v5597;

    // 0x182228624: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3527;

    // 0x182228656: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3029;

    // 0x18222865a: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v2805;

    // 0x182228661: sub rdi, rdx
    rdi = t8;

    // 0x182228664: mov r9, qword ptr [rbp - 0x18]
    r9 = v5016;

    // 0x182228668: mov r8, qword ptr [rbp - 0x70]
    r8 = v4862;

    // 0x18222866c: or r9, r8
    r9 = v5693;

    // 0x182228676: lea rax, [r12 + rdi]
    rax = t9;

    // 0x18222867e: add rdi, rsi
    rdi = t10;

    // 0x182228681: sub rdi, rax
    rdi = v5719;

    // 0x182228684: mov r11, qword ptr [rbp - 0x20]
    r11 = v5300;

    // 0x18222868c: add rdi, rax
    rdi = v5715;

    // 0x18222868f: add rdx, rdi
    rdx = v5681;

    // 0x182228699: mov r15, r10
    r15 = v5499;

    // 0x18222869c: add rdi, rdx
    rdi = v5749;

    // 0x1822286a9: mov rax, rcx
    rax = v5630;

    // 0x1822286be: mov r9, qword ptr [rbp - 0x68]
    r9 = v2951;

    // 0x1822286c2: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2807;

    // 0x1822286c6: sub r9, rcx
    r9 = t11;

    // 0x1822286d7: mov r10, qword ptr [rbp - 0xa8]
    r10 = v4174;

    // 0x1822286e3: mov r14, qword ptr [rbp - 0x78]
    r14 = v4565;

    // 0x1822286ee: mov rax, qword ptr [rbp - 0xf0]
    rax = v2990;

    // 0x1822286f5: sub rax, rcx
    rax = t12;

    // 0x1822286f8: lea rbx, [rdx + rcx]
    rbx = v5803;

    // 0x1822286fc: sub rax, rdx
    rax = v5864;

    // 0x1822286ff: sub r9, rdx
    r9 = v5805;

    // 0x182228702: or r8, r11
    r8 = v5735;

    // 0x182228705: or r8, qword ptr [rbp - 0x18]
    r8 = v5016;

    // 0x182228711: add rbx, rax
    rbx = v5872;

    // 0x182228714: sub r9, rax
    r9 = v5882;

    // 0x182228717: mov rax, r15
    rax = v5769;

    // 0x182228725: add r9, rbx
    r9 = v5919;

    // 0x182228746: mov r15, qword ptr [rbp - 0x60]
    r15 = v3029;

    // 0x18222874a: mov rsi, r15
    rsi = v5991;

    // 0x18222874d: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v2833;

    // 0x182228754: sub rsi, rcx
    rsi = t13;

    // 0x182228757: lea r13, [rdx + rsi]
    r13 = t14;

    // 0x18222875b: mov r9, qword ptr [rbp - 0x98]
    r9 = v5695;

    // 0x182228766: add rsi, rbx
    rsi = t15;

    // 0x182228769: sub rsi, r13
    rsi = v6013;

    // 0x182228770: add rsi, r13
    rsi = v6009;

    // 0x182228773: add rcx, rsi
    rcx = v5995;

    // 0x18222877d: add rsi, rcx
    rsi = v6041;

    // 0x182228780: mov rcx, qword ptr [rbp - 0x110]
    rcx = v2977;

    // 0x182228787: mov r8, qword ptr [rbp - 0x108]
    r8 = v3003;

    // 0x18222878e: sub rcx, r8
    rcx = t16;

    // 0x182228791: mov r11, r10
    r11 = v5838;

    // 0x182228794: mov r13, r10
    r13 = v5838;

    // 0x18222879b: add r8, r13
    r8 = v6071;

    // 0x18222879e: mov rax, qword ptr [rbp - 0x10]
    rax = v5444;

    // 0x1822287a2: sub rax, r8
    rax = t17;

    // 0x1822287a5: imul rax, qword ptr [rbp - 0x38]
    rax = v6099;

    // 0x1822287aa: add r13, rax
    r13 = v6107;

    // 0x1822287ad: sub rcx, r13
    rcx = t18;

    // 0x1822287b0: mov r13, r15
    r13 = v5991;

    // 0x1822287b3: sub r13, r8
    r13 = t19;

    // 0x1822287b6: add rdx, r13
    rdx = t20;

    // 0x1822287b9: add r13, rbx
    r13 = t21;

    // 0x1822287c0: sub rdx, r14
    rdx = v6137;

    // 0x1822287c3: sub rdx, rax
    rdx = t22;

    // 0x1822287ca: sub rcx, r14
    rcx = v6119;

    // 0x1822287cd: sub rcx, rdx
    rcx = v6177;

    // 0x1822287d0: sub r13, r14
    r13 = v6145;

    // 0x1822287d3: sub r13, rax
    r13 = t23;

    // 0x1822287d6: add rax, r8
    rax = t24;

    // 0x1822287d9: add rax, r14
    rax = v6209;

    // 0x1822287dc: sub r13, rdx
    r13 = v6201;

    // 0x1822287df: add rax, rdx
    rax = v6217;

    // 0x1822287e2: mov r14, qword ptr [rbp - 0x20]
    r14 = v5300;

    // 0x1822287ea: sub rcx, r13
    rcx = v6185;

    // 0x1822287ed: add rax, r13
    rax = v6233;

    // 0x1822287f0: mov r10, qword ptr [rbp - 0x90]
    r10 = v5769;

    // 0x1822287fb: add rax, rcx
    rax = v6255;

    // 0x182228802: mov r15, qword ptr [rbp - 0x118]
    r15 = v3042;

    // 0x182228809: mov rax, qword ptr [rbp - 0xa0]
    rax = v5412;

    // 0x182228810: sub r15, rax
    r15 = v6288;

    // 0x182228813: mov rdx, r15
    rdx = v6292;

    // 0x18222881a: add rax, rdx
    rax = v6302;

    // 0x18222881d: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3321;

    // 0x182228821: sub rcx, rax
    rcx = v6314;

    // 0x182228824: mov r8, qword ptr [rbp - 0x38]
    r8 = v4468;

    // 0x182228828: imul rcx, r8
    rcx = v6316;

    // 0x18222882c: add rdx, rcx
    rdx = v6326;

    // 0x18222882f: sub r15, rdx
    r15 = t25;

    // 0x182228832: mov rdx, r15
    rdx = v6338;

    // 0x182228835: mov r13, qword ptr [rbp - 0x78]
    r13 = v4565;

    // 0x18222883d: mov rbx, qword ptr [rbp - 0x60]
    rbx = v3029;

    // 0x182228841: sub rbx, rax
    rbx = v6354;

    // 0x18222884a: sub r12, rdx
    r12 = v6372;

    // 0x182228855: add rax, rcx
    rax = v6326;

    // 0x18222885b: sub rbx, rdx
    rbx = v6408;

    // 0x182228862: sub rbx, r12
    rbx = v6416;

    // 0x182228865: add rax, rcx
    rax = v6400;

    // 0x182228868: mov r9, r15
    r9 = v6338;

    // 0x18222886b: sub r9, rcx
    r9 = v6442;

    // 0x182228872: add rax, rbx
    rax = v6434;

    // 0x182228875: sub r9, rbx
    r9 = v6444;

    // 0x182228878: mov r12, r10
    r12 = v6263;

    // 0x18222887f: add r9, rax
    r9 = v6456;

    // 0x182228882: mov rdx, qword ptr [rbp - 0x138]
    rdx = v2820;

    // 0x182228889: mov r10, qword ptr [rbp - 0x128]
    r10 = v3055;

    // 0x182228890: sub r10, rdx
    r10 = t26;

    // 0x182228893: mov rcx, r10
    rcx = v6490;

    // 0x18222889a: mov r14, r11
    r14 = v6081;

    // 0x18222889d: add rdx, rcx
    rdx = v6486;

    // 0x1822288a0: mov r15, qword ptr [rbp - 0x58]
    r15 = v5429;

    // 0x1822288a4: sub r15, rdx
    r15 = t27;

    // 0x1822288a7: imul r15, r8
    r15 = v6516;

    // 0x1822288ab: add rcx, r15
    rcx = v6524;

    // 0x1822288ae: sub r10, rcx
    r10 = t28;

    // 0x1822288b1: mov rcx, r13
    rcx = v6348;

    // 0x1822288b8: mov rbx, qword ptr [rbp - 0x130]
    rbx = v3016;

    // 0x1822288bf: sub rbx, rdx
    rbx = t29;

    // 0x1822288c2: sub rbx, rcx
    rbx = v6552;

    // 0x1822288c5: sub rbx, r15
    rbx = t30;

    // 0x1822288c8: add r15, rdx
    r15 = t31;

    // 0x1822288cb: sub r10, rcx
    r10 = v6536;

    // 0x1822288ce: add r15, rcx
    r15 = v6576;

    // 0x1822288d1: mov r11, qword ptr [rbp - 0x30]
    r11 = v5897;

    // 0x1822288d9: sub r10, rbx
    r10 = v6584;

    // 0x1822288dc: add r15, rbx
    r15 = v6592;

    // 0x1822288df: mov rdx, r12
    rdx = v6472;

    // 0x1822288e6: add r15, r10
    r15 = v6614;

    // 0x1822288e9: mov r10, r15
    r10 = v6628;

    // 0x1822288ec: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4421;

    // 0x182228901: mov r12, qword ptr [rbp - 0x100]
    r12 = v2673;

    // 0x182228908: mov r15, qword ptr [rbp - 0x48]
    r15 = v5609;

    // 0x182228915: mov rax, qword ptr [rbp - 0x68]
    rax = v5952;

    // 0x182228923: mov rax, qword ptr [rbp - 0x10]
    rax = v6269;

    // 0x18222893c: setne al
    rax = t32;

    // 0x18222893f: or al, byte ptr [rbp - 1]
    rax = t32;

    // 0x182228948: or rax, r11
    rax = v6600;

    // 0x18222894b: or rax, rdx
    rax = v6622;

    // 0x18222894e: mov r11, rdx
    r11 = v6622;

    // 0x182228959: add rax, qword ptr [rbp - 0xe8]
    rax = v3567;

    // 0x182228968: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3992;

    // 0x18222896f: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4594;

    // 0x18222898a: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5517;

    // 0x182228991: sub rcx, rax
    rcx = v6824;

    // 0x182228994: mov rsi, rcx
    rsi = v6832;

    // 0x1822289ab: add rdx, rax
    rdx = v6852;

    // 0x1822289bf: add rax, rcx
    rax = v6870;

    // 0x1822289f0: add rcx, rdx
    rcx = v6913;

    // 0x1822289f3: imul rcx, r8
    rcx = v6915;

    // 0x182228a0b: sub rdx, rsi
    rdx = v6927;

    // 0x182228a20: sub rdx, rdi
    rdx = v6949;

    // 0x182228a35: sub rdx, r8
    rdx = v6971;

    // 0x182228a4a: sub rdx, r9
    rdx = v6993;

    // 0x182228a5e: add rax, qword ptr [rbp - 0x120]
    rax = v3081;

    // 0x182228a68: add rax, rsi
    rax = v7045;

    // 0x182228a6b: add rax, rdi
    rax = v7053;

    // 0x182228a6e: add rax, r8
    rax = v7061;

    // 0x182228a71: add rax, r9
    rax = v7069;

    // 0x182228a74: add rax, r10
    rax = v7077;

    // 0x182228a8e: pop rbp
    rbp = v2057;

    // 0x1822235da: mov rsp, r12
    rsp = v6654;

    // 0x18221a20d: mov rbx, qword ptr [rsp + 0x10]
    rbx = v5771;

    // 0x18221a212: mov r12, qword ptr [rsp + 0x18]
    r12 = 0x600000000400;

    // 0x18221a217: movups xmm7, xmmword ptr [rsp + 0x20]
    zmm7 = 0x0;

    // 0x18221a21c: mov r15, qword ptr [rsp + 0x30]
    r15 = v2055;

    // 0x18221a221: mov rdx, qword ptr [rsp + 0x38]
    rdx = v6680;

    // 0x18221a226: mov r13, qword ptr [rsp + 0x40]
    r13 = v2053;

    // 0x18221a22b: movups xmm0, xmmword ptr [rsp + 0x48]
    zmm0 = 0x0;

    // 0x18221a230: mov r14, qword ptr [rsp + 0x58]
    r14 = v6061;

    // 0x18221a235: movups xmm14, xmmword ptr [rsp + 0x60]
    zmm14 = 0x0;

    // 0x18221a23b: mov r8, qword ptr [rsp + 0x70]
    r8 = v6704;

    // 0x18221a240: movups xmm6, xmmword ptr [rsp + 0x78]
    zmm6 = 0x0;

    // 0x18221a245: movups xmm12, xmmword ptr [rsp + 0x88]
    zmm12 = 0x0;

    // 0x18221a256: movups xmm8, xmmword ptr [rsp + 0xa0]
    zmm8 = 0x0;

    // 0x18221a25f: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x18221a268: movups xmm9, xmmword ptr [rsp + 0xc0]
    zmm9 = 0x0;

    // 0x18221a271: movups xmm11, xmmword ptr [rsp + 0xd0]
    zmm11 = 0x0;

    // 0x18221a27a: mov rdi, qword ptr [rsp + 0xe0]
    rdi = v2059;

    // 0x18221a282: movups xmm15, xmmword ptr [rsp + 0xe8]
    zmm15 = 0x0;

    // 0x18221a28b: movups xmm5, xmmword ptr [rsp + 0xf8]
    zmm5 = 0x0;

    // 0x18221a293: movups xmm3, xmmword ptr [rsp + 0x108]
    zmm3 = 0x0;

    // 0x18221a2a3: mov rsi, qword ptr [rsp + 0x120]
    rsi = v2058;

    // 0x18221a2ab: movups xmm10, xmmword ptr [rsp + 0x128]
    zmm10 = 0x0;

    // 0x18221a2b4: mov rbp, qword ptr [rsp + 0x138]
    rbp = v2057;

    // 0x18221a2bc: movups xmm4, xmmword ptr [rsp + 0x140]
    zmm4 = 0x0;

    // 0x18221a2c4: movups xmm2, xmmword ptr [rsp + 0x158]
    zmm2 = 0x0;

    // 0x18221a2cc: mov rcx, qword ptr [rsp + 0x168]
    rcx = v6478;

    // 0x18221a2d4: mov r9, qword ptr [rsp + 0x170]
    r9 = v6636;

    // 0x18221a2dc: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x18221a2e4: mov rax, qword ptr [rsp + 0x190]
    rax = v6777;

    // 0x18005c624: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18005c625: mov r10, rcx
    r10 = v7191;

    // 0x18005c632: mov rsi, rdx
    rsi = v7145;

    // 0x18005c639: mov rax, rsi
    rax = v7257;

    // 0x18005c640: mov rcx, rsi
    rcx = v7257;

    // 0x18005c66c: xor rcx, rdx
    rcx = 0x8b49c41cd1dd4635;

    // 0x18005c68c: xor rsi, rax
    rsi = 0xeb31db55338c69c6;

    // 0x18005c68f: mov r11, rcx
    r11 = v7312;

    // 0x18005c697: mov rax, r11
    rax = v7342;

    // 0x18005c69d: div r8
    rax = t33;
    rdx = t34;

    // 0x18221a000: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fee4f = t35;
    *(uint8_t*)0x7fff001fee4e = t36;
    *(uint8_t*)0x7fff001fee4d = t37;
    *(uint8_t*)0x7fff001fee4c = t38;
    *(uint8_t*)0x7fff001fee4b = t39;
    *(uint8_t*)0x7fff001fee4a = t40;
    *(uint8_t*)0x7fff001fee49 = t41;
    *(uint64_t*)0x7fff001fee48 = v2056;

    // 0x18221a005: mov qword ptr [rsp + 0x18], r12
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x60;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x4;
    *(uint64_t*)0x7fff001fee50 = 0x600000000400;

    // 0x18221a00a: movups xmmword ptr [rsp + 0x20], xmm7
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

    // 0x18221a00f: mov qword ptr [rsp + 0x30], r15
    *(uint8_t*)0x7fff001fee6f = t42;
    *(uint8_t*)0x7fff001fee6e = t43;
    *(uint8_t*)0x7fff001fee6d = t44;
    *(uint8_t*)0x7fff001fee6c = t45;
    *(uint8_t*)0x7fff001fee6b = t46;
    *(uint8_t*)0x7fff001fee6a = t47;
    *(uint8_t*)0x7fff001fee69 = t48;
    *(uint64_t*)0x7fff001fee68 = v2055;

    // 0x18221a014: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fee77 = t49;
    *(uint8_t*)0x7fff001fee76 = t50;
    *(uint8_t*)0x7fff001fee75 = t51;
    *(uint8_t*)0x7fff001fee74 = t52;
    *(uint8_t*)0x7fff001fee73 = t53;
    *(uint8_t*)0x7fff001fee72 = t54;
    *(uint8_t*)0x7fff001fee71 = t55;
    *(uint64_t*)0x7fff001fee70 = v2049;

    // 0x18221a019: mov qword ptr [rsp + 0x40], r13
    *(uint8_t*)0x7fff001fee7f = t56;
    *(uint8_t*)0x7fff001fee7e = t57;
    *(uint8_t*)0x7fff001fee7d = t58;
    *(uint8_t*)0x7fff001fee7c = t59;
    *(uint8_t*)0x7fff001fee7b = t60;
    *(uint8_t*)0x7fff001fee7a = t61;
    *(uint8_t*)0x7fff001fee79 = t62;
    *(uint64_t*)0x7fff001fee78 = v2053;

    // 0x18221a01e: movups xmmword ptr [rsp + 0x48], xmm0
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

    // 0x18221a023: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t63;
    *(uint8_t*)0x7fff001fee96 = t64;
    *(uint8_t*)0x7fff001fee95 = t65;
    *(uint8_t*)0x7fff001fee94 = t66;
    *(uint8_t*)0x7fff001fee93 = t67;
    *(uint8_t*)0x7fff001fee92 = t68;
    *(uint8_t*)0x7fff001fee91 = t69;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x18221a028: movups xmmword ptr [rsp + 0x60], xmm14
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

    // 0x18221a02e: mov qword ptr [rsp + 0x70], r8
    *(uint8_t*)0x7fff001feeaf = t70;
    *(uint8_t*)0x7fff001feeae = t71;
    *(uint8_t*)0x7fff001feead = t72;
    *(uint8_t*)0x7fff001feeac = t73;
    *(uint8_t*)0x7fff001feeab = t74;
    *(uint8_t*)0x7fff001feeaa = t75;
    *(uint8_t*)0x7fff001feea9 = t76;
    *(uint64_t*)0x7fff001feea8 = v2050;

    // 0x18221a033: movups xmmword ptr [rsp + 0x78], xmm6
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint8_t*)0x7fff001feeb8 = 0x0;
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint128_t*)0x7fff001feeb0 = 0x0;

    // 0x18221a038: movups xmmword ptr [rsp + 0x88], xmm12
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint8_t*)0x7fff001feec8 = 0x0;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x18221a041: mov qword ptr [rsp + 0x98], r10
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = 0x0;

    // 0x18221a049: movups xmmword ptr [rsp + 0xa0], xmm8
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

    // 0x18221a052: movups xmmword ptr [rsp + 0xb0], xmm13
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

    // 0x18221a05b: movups xmmword ptr [rsp + 0xc0], xmm9
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001fef00 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x18221a064: movups xmmword ptr [rsp + 0xd0], xmm11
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

    // 0x18221a06d: mov qword ptr [rsp + 0xe0], rdi
    *(uint8_t*)0x7fff001fef1f = t77;
    *(uint8_t*)0x7fff001fef1e = t78;
    *(uint8_t*)0x7fff001fef1d = t79;
    *(uint8_t*)0x7fff001fef1c = t80;
    *(uint8_t*)0x7fff001fef1b = t81;
    *(uint8_t*)0x7fff001fef1a = t82;
    *(uint8_t*)0x7fff001fef19 = t83;
    *(uint64_t*)0x7fff001fef18 = v2059;

    // 0x18221a075: movups xmmword ptr [rsp + 0xe8], xmm15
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

    // 0x18221a07e: movups xmmword ptr [rsp + 0xf8], xmm5
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint8_t*)0x7fff001fef38 = 0x0;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint128_t*)0x7fff001fef30 = 0x0;

    // 0x18221a086: movups xmmword ptr [rsp + 0x108], xmm3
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

    // 0x18221a08e: mov qword ptr [rsp + 0x118], r11
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint64_t*)0x7fff001fef50 = 0x0;

    // 0x18221a096: mov qword ptr [rsp + 0x120], rsi
    *(uint8_t*)0x7fff001fef5f = t84;
    *(uint8_t*)0x7fff001fef5e = t85;
    *(uint8_t*)0x7fff001fef5d = t86;
    *(uint8_t*)0x7fff001fef5c = t87;
    *(uint8_t*)0x7fff001fef5b = t88;
    *(uint8_t*)0x7fff001fef5a = t89;
    *(uint8_t*)0x7fff001fef59 = t90;
    *(uint64_t*)0x7fff001fef58 = v2058;

    // 0x18221a09e: movups xmmword ptr [rsp + 0x128], xmm10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef68 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x18221a0a7: mov qword ptr [rsp + 0x138], rbp
    *(uint8_t*)0x7fff001fef77 = t91;
    *(uint8_t*)0x7fff001fef76 = t92;
    *(uint8_t*)0x7fff001fef75 = t93;
    *(uint8_t*)0x7fff001fef74 = t94;
    *(uint8_t*)0x7fff001fef73 = t95;
    *(uint8_t*)0x7fff001fef72 = t96;
    *(uint8_t*)0x7fff001fef71 = t97;
    *(uint64_t*)0x7fff001fef70 = v2057;

    // 0x18221a0af: movups xmmword ptr [rsp + 0x140], xmm4
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef80 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;

    // 0x18221a0c0: mov qword ptr [rsp + 0x158], rax
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x7f;
    *(uint8_t*)0x7fff001fef8c = 0xff;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x1f;
    *(uint8_t*)0x7fff001fef89 = 0xf0;
    *(uint64_t*)0x7fff001fef88 = v2484;

    // 0x18221a0c9: movups xmmword ptr [rsp + 0x158], xmm2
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

    // 0x18221a0d1: mov qword ptr [rsp + 0x168], rcx
    *(uint8_t*)0x7fff001fefa7 = t98;
    *(uint8_t*)0x7fff001fefa6 = t99;
    *(uint8_t*)0x7fff001fefa5 = t100;
    *(uint8_t*)0x7fff001fefa4 = t101;
    *(uint8_t*)0x7fff001fefa3 = t102;
    *(uint8_t*)0x7fff001fefa2 = t103;
    *(uint8_t*)0x7fff001fefa1 = t104;
    *(uint64_t*)0x7fff001fefa0 = v2048;

    // 0x18221a0d9: mov qword ptr [rsp + 0x170], r9
    *(uint8_t*)0x7fff001fefaf = t105;
    *(uint8_t*)0x7fff001fefae = t106;
    *(uint8_t*)0x7fff001fefad = t107;
    *(uint8_t*)0x7fff001fefac = t108;
    *(uint8_t*)0x7fff001fefab = t109;
    *(uint8_t*)0x7fff001fefaa = t110;
    *(uint8_t*)0x7fff001fefa9 = t111;
    *(uint64_t*)0x7fff001fefa8 = v2051;

    // 0x18221a0e1: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb8 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x18221a0e9: push rax
    *(uint64_t*)0x7fff001fee30 = v2497;

    // 0x18221a0ec: mov qword ptr [rsp + 0x190], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v2584;

    // 0x18221a0f5: mov qword ptr [rsp + 0x190], rax
    *(uint64_t*)0x7fff001fefc8 = v2598;

    // 0x18221a108: push rax
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2598;

    // 0x18221a109: push rbx
    *(uint8_t*)0x7fff001fee27 = t35;
    *(uint8_t*)0x7fff001fee26 = t36;
    *(uint8_t*)0x7fff001fee25 = t37;
    *(uint8_t*)0x7fff001fee24 = t38;
    *(uint8_t*)0x7fff001fee23 = t39;
    *(uint8_t*)0x7fff001fee22 = t40;
    *(uint8_t*)0x7fff001fee21 = t41;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x18221a11a: mov qword ptr [rsp + 0x1b0], rbx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x1;
    *(uint8_t*)0x7fff001fefd3 = 0x7f;
    *(uint8_t*)0x7fff001fefd2 = 0xff;
    *(uint8_t*)0x7fff001fefd1 = 0xbd;
    *(uint64_t*)0x7fff001fefd0 = v2652;

    // 0x18221e246: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x182253238: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x182253249: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x182227ca1: push rbp
    *(uint8_t*)0x7fff001fee37 = t91;
    *(uint8_t*)0x7fff001fee36 = t92;
    *(uint8_t*)0x7fff001fee35 = t93;
    *(uint8_t*)0x7fff001fee34 = t94;
    *(uint8_t*)0x7fff001fee33 = t95;
    *(uint8_t*)0x7fff001fee32 = t96;
    *(uint8_t*)0x7fff001fee31 = t97;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x182227cb0: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x97;
    *(uint8_t*)0x7fff001fedae = 0x77;
    *(uint8_t*)0x7fff001fedad = 0xbe;
    *(uint8_t*)0x7fff001fedac = 0xcc;
    *(uint8_t*)0x7fff001fedab = 0x43;
    *(uint8_t*)0x7fff001fedaa = 0x49;
    *(uint8_t*)0x7fff001feda9 = 0xe8;
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x182227cc1: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2807;

    // 0x182227cca: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t112;
    *(uint8_t*)0x7fff001fecfe = t113;
    *(uint8_t*)0x7fff001fecfd = t114;
    *(uint8_t*)0x7fff001fecfc = t115;
    *(uint8_t*)0x7fff001fecfb = t116;
    *(uint8_t*)0x7fff001fecfa = t117;
    *(uint8_t*)0x7fff001fecf9 = t118;
    *(uint64_t*)0x7fff001fecf8 = v2820;

    // 0x182227ceb: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = t119;
    *(uint8_t*)0x7fff001fed3e = t120;
    *(uint8_t*)0x7fff001fed3d = t121;
    *(uint8_t*)0x7fff001fed3c = t122;
    *(uint8_t*)0x7fff001fed3b = t123;
    *(uint8_t*)0x7fff001fed3a = t124;
    *(uint8_t*)0x7fff001fed39 = t125;
    *(uint64_t*)0x7fff001fed38 = v2833;

    // 0x182227cfe: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xf03fd782f6b5d4ac;

    // 0x182227d10: cmp r10, rdi
    *(bytes<0>*)<sym> = 0xd12270428c317f8;

    // 0x182227d16: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2896;

    // 0x182227d24: cmp r10, rdi
    *(bytes<0>*)<sym> = 0xd12270428c317f7;

    // 0x182227d2a: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x182227d32: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2877;

    // 0x182227d42: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t126;
    *(uint8_t*)0x7fff001fedce = t127;
    *(uint8_t*)0x7fff001fedcd = t128;
    *(uint8_t*)0x7fff001fedcc = t129;
    *(uint8_t*)0x7fff001fedcb = t130;
    *(uint8_t*)0x7fff001fedca = t131;
    *(uint8_t*)0x7fff001fedc9 = t132;
    *(uint64_t*)0x7fff001fedc8 = v2951;

    // 0x182227d4b: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t133;
    *(uint8_t*)0x7fff001fee26 = t134;
    *(uint8_t*)0x7fff001fee25 = t135;
    *(uint8_t*)0x7fff001fee24 = t136;
    *(uint8_t*)0x7fff001fee23 = t137;
    *(uint8_t*)0x7fff001fee22 = t138;
    *(uint8_t*)0x7fff001fee21 = t139;
    *(uint64_t*)0x7fff001fee20 = v2964;

    // 0x182227d54: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t140;
    *(uint8_t*)0x7fff001fed26 = t141;
    *(uint8_t*)0x7fff001fed25 = t142;
    *(uint8_t*)0x7fff001fed24 = t143;
    *(uint8_t*)0x7fff001fed23 = t144;
    *(uint8_t*)0x7fff001fed22 = t145;
    *(uint8_t*)0x7fff001fed21 = t146;
    *(uint64_t*)0x7fff001fed20 = v2977;

    // 0x182227d63: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t147;
    *(uint8_t*)0x7fff001fed46 = t148;
    *(uint8_t*)0x7fff001fed45 = t149;
    *(uint8_t*)0x7fff001fed44 = t150;
    *(uint8_t*)0x7fff001fed43 = t151;
    *(uint8_t*)0x7fff001fed42 = t152;
    *(uint8_t*)0x7fff001fed41 = t153;
    *(uint64_t*)0x7fff001fed40 = v2990;

    // 0x182227d72: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t154;
    *(uint8_t*)0x7fff001fed2e = t155;
    *(uint8_t*)0x7fff001fed2d = t156;
    *(uint8_t*)0x7fff001fed2c = t157;
    *(uint8_t*)0x7fff001fed2b = t158;
    *(uint8_t*)0x7fff001fed2a = t159;
    *(uint8_t*)0x7fff001fed29 = t160;
    *(uint64_t*)0x7fff001fed28 = v3003;

    // 0x182227d81: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t161;
    *(uint8_t*)0x7fff001fed06 = t162;
    *(uint8_t*)0x7fff001fed05 = t163;
    *(uint8_t*)0x7fff001fed04 = t164;
    *(uint8_t*)0x7fff001fed03 = t165;
    *(uint8_t*)0x7fff001fed02 = t166;
    *(uint8_t*)0x7fff001fed01 = t167;
    *(uint64_t*)0x7fff001fed00 = v3016;

    // 0x182227d90: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xf0;
    *(uint64_t*)0x7fff001fedd0 = v3029;

    // 0x182227d9c: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t168;
    *(uint8_t*)0x7fff001fed1e = t169;
    *(uint8_t*)0x7fff001fed1d = t170;
    *(uint8_t*)0x7fff001fed1c = t171;
    *(uint8_t*)0x7fff001fed1b = t172;
    *(uint8_t*)0x7fff001fed1a = t173;
    *(uint8_t*)0x7fff001fed19 = t174;
    *(uint64_t*)0x7fff001fed18 = v3042;

    // 0x182227dab: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t175;
    *(uint8_t*)0x7fff001fed0e = t176;
    *(uint8_t*)0x7fff001fed0d = t177;
    *(uint8_t*)0x7fff001fed0c = t178;
    *(uint8_t*)0x7fff001fed0b = t179;
    *(uint8_t*)0x7fff001fed0a = t180;
    *(uint8_t*)0x7fff001fed09 = t181;
    *(uint64_t*)0x7fff001fed08 = v3055;

    // 0x182227dba: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v3068;

    // 0x182227ddf: cmp r9, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x182227e14: mov qword ptr [r8 + rsi], r9
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x82;
    *(uint8_t*)0x1a = 0x1d;
    *(uint8_t*)0x19 = 0x35;
    *(uint64_t*)0x18 = v3152;

    // 0x182227e35: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = t182;
    *(uint8_t*)0x7fff001fed66 = t183;
    *(uint8_t*)0x7fff001fed65 = t184;
    *(uint8_t*)0x7fff001fed64 = t185;
    *(uint8_t*)0x7fff001fed63 = t186;
    *(uint8_t*)0x7fff001fed62 = t187;
    *(uint8_t*)0x7fff001fed61 = t188;
    *(uint64_t*)0x7fff001fed60 = v2805;

    // 0x182227e43: mov qword ptr [rsi + r11], r8
    *(uint8_t*)0x7 = 0x65;
    *(uint8_t*)0x6 = 0x5;
    *(uint8_t*)0x5 = 0x19;
    *(uint8_t*)0x4 = 0x3b;
    *(uint8_t*)0x3 = 0xc0;
    *(uint8_t*)0x2 = 0x66;
    *(uint8_t*)0x1 = 0xd4;
    *(uint64_t*)0x0 = v3196;

    // 0x182227e77: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3291;

    // 0x182227e95: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0xf7;
    *(uint8_t*)0x7fff001fedb2 = 0x1e;
    *(uint8_t*)0x7fff001fedb1 = 0xb4;
    *(uint64_t*)0x7fff001fedb0 = v3321;

    // 0x182227efb: cmp r10, r9
    *(bytes<0>*)<sym> = 0xb95201ce1efe6dc0;

    // 0x182227f01: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3438;

    // 0x182227f28: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x7f;
    *(uint8_t*)0x7fff001fed12 = 0xff;
    *(uint8_t*)0x7fff001fed11 = 0xbd;
    *(uint64_t*)0x7fff001fed10 = v3081;

    // 0x182227f59: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = 0xff;
    *(uint8_t*)0x7fff001fed5e = 0xff;
    *(uint8_t*)0x7fff001fed5d = 0xff;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x5a;
    *(uint8_t*)0x7fff001fed5a = 0xa7;
    *(uint8_t*)0x7fff001fed59 = 0xba;
    *(uint64_t*)0x7fff001fed58 = v3546;

    // 0x182227f6d: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0xa5;
    *(uint8_t*)0x7fff001fed4a = 0x58;
    *(uint8_t*)0x7fff001fed49 = 0x45;
    *(uint64_t*)0x7fff001fed48 = v3567;

    // 0x182227f81: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = 0x5b;
    *(uint8_t*)0x7fff001fee0e = 0xbe;
    *(uint8_t*)0x7fff001fee0d = 0x2f;
    *(uint8_t*)0x7fff001fee0c = 0x14;
    *(uint64_t*)0x7fff001fee08 = v3527;

    // 0x182227f9f: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3636;

    // 0x182227fb1: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3667;

    // 0x182227fb5: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v2673;

    // 0x1822280c4: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x62;
    *(uint8_t*)0x7fff001fed56 = 0xc;
    *(uint8_t*)0x7fff001fed55 = 0x75;
    *(uint8_t*)0x7fff001fed54 = 0x3f;
    *(uint8_t*)0x7fff001fed53 = 0x56;
    *(uint8_t*)0x7fff001fed52 = 0xbf;
    *(uint8_t*)0x7fff001fed51 = 0x1a;
    *(uint64_t*)0x7fff001fed50 = v3992;

    // 0x18222811d: cmp r13, rax
    *(bytes<0>*)<sym> = 0xc65729940137d4cc;

    // 0x182228160: mov qword ptr [rcx + rsi], rdx
    *(uint8_t*)0x1821d3e37 = 0x0;
    *(uint8_t*)0x1821d3e36 = 0x0;
    *(uint8_t*)0x1821d3e35 = 0x0;
    *(uint8_t*)0x1821d3e34 = 0x0;
    *(uint8_t*)0x1821d3e33 = 0xf7;
    *(uint8_t*)0x1821d3e32 = 0x1e;
    *(uint8_t*)0x1821d3e31 = 0xb4;
    *(uint64_t*)0x1821d3e30 = v4159;

    // 0x182228167: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4174;

    // 0x1822281d9: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x67;
    *(uint8_t*)0x7fff001fed75 = 0x30;
    *(uint8_t*)0x7fff001fed74 = 0x98;
    *(uint8_t*)0x7fff001fed73 = 0xed;
    *(uint8_t*)0x7fff001fed72 = 0x40;
    *(uint8_t*)0x7fff001fed71 = 0x39;
    *(uint64_t*)0x7fff001fed70 = v4303;

    // 0x18222821c: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x80;
    *(uint8_t*)0x7fff001fed6e = 0x71;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x64;
    *(uint8_t*)0x7fff001fed6b = 0x31;
    *(uint8_t*)0x7fff001fed6a = 0xbc;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4383;

    // 0x18222823d: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0xae;
    *(uint8_t*)0x7fff001fed7e = 0xac;
    *(uint8_t*)0x7fff001fed7d = 0x12;
    *(uint8_t*)0x7fff001fed7c = 0x8e;
    *(uint8_t*)0x7fff001fed7b = 0x6a;
    *(uint8_t*)0x7fff001fed7a = 0x54;
    *(uint8_t*)0x7fff001fed79 = 0x69;
    *(uint64_t*)0x7fff001fed78 = v4421;

    // 0x182228265: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4468;

    // 0x1822282ad: mov qword ptr [rcx + r15], r8
    *(uint8_t*)0x1821d3e3f = 0x0;
    *(uint8_t*)0x1821d3e3e = 0x0;
    *(uint8_t*)0x1821d3e3d = 0x0;
    *(uint8_t*)0x1821d3e3c = 0x0;
    *(uint8_t*)0x1821d3e3b = 0xa5;
    *(uint8_t*)0x1821d3e3a = 0x58;
    *(uint8_t*)0x1821d3e39 = 0x45;
    *(uint64_t*)0x1821d3e38 = v3984;

    // 0x1822282b4: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4565;

    // 0x1822282c2: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = 0xc3;
    *(uint8_t*)0x7fff001fed86 = 0xd6;
    *(uint8_t*)0x7fff001fed85 = 0xf2;
    *(uint8_t*)0x7fff001fed84 = 0x3b;
    *(uint8_t*)0x7fff001fed83 = 0x50;
    *(uint8_t*)0x7fff001fed82 = 0x4;
    *(uint8_t*)0x7fff001fed81 = 0xec;
    *(uint64_t*)0x7fff001fed80 = v4594;

    // 0x1822283aa: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4862;

    // 0x1822283f6: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x6bc57ca2fdd314dc;

    // 0x18222842d: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5016;

    // 0x182228518: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5300;

    // 0x182228565: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x3b823a432bdd5341;

    // 0x182228579: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5412;

    // 0x18222858c: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x65;
    *(uint8_t*)0x7fff001fedde = 0x5;
    *(uint8_t*)0x7fff001feddd = 0x19;
    *(uint8_t*)0x7fff001feddc = 0x3b;
    *(uint8_t*)0x7fff001feddb = 0xc0;
    *(uint8_t*)0x7fff001fedda = 0x66;
    *(uint8_t*)0x7fff001fedd9 = 0xd4;
    *(uint64_t*)0x7fff001fedd8 = v5429;

    // 0x18222859e: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5444;

    // 0x1822285d8: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0xb2;
    *(uint8_t*)0x7fff001fede6 = 0x91;
    *(uint8_t*)0x7fff001fede5 = 0xd7;
    *(uint8_t*)0x7fff001fede4 = 0x33;
    *(uint8_t*)0x7fff001fede3 = 0x2c;
    *(uint8_t*)0x7fff001fede2 = 0xa8;
    *(uint8_t*)0x7fff001fede1 = 0xc;
    *(uint64_t*)0x7fff001fede0 = v5517;

    // 0x182228616: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x25;
    *(uint8_t*)0x7fff001fedee = 0xad;
    *(uint8_t*)0x7fff001feded = 0x8b;
    *(uint8_t*)0x7fff001fedec = 0x25;
    *(uint8_t*)0x7fff001fedeb = 0xc5;
    *(uint8_t*)0x7fff001fedea = 0xef;
    *(uint8_t*)0x7fff001fede9 = 0x1e;
    *(uint64_t*)0x7fff001fede8 = v5609;

    // 0x182228652: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x6e;
    *(uint8_t*)0x7fff001fedf6 = 0x37;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xc3;
    *(uint8_t*)0x7fff001fedf3 = 0xe6;
    *(uint8_t*)0x7fff001fedf2 = 0xf1;
    *(uint8_t*)0x7fff001fedf1 = 0x72;
    *(uint64_t*)0x7fff001fedf0 = v5660;

    // 0x18222866f: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5695;

    // 0x1822286d4: mov dword ptr [rbp - 0x28], eax
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x182228709: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5897;

    // 0x18222871a: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5769;

    // 0x182228728: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x60;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x4;
    *(uint64_t*)0x7fff001fedc8 = v5952;

    // 0x1822287fe: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t189;
    *(uint8_t*)0x7fff001fee26 = t190;
    *(uint8_t*)0x7fff001fee25 = t191;
    *(uint8_t*)0x7fff001fee24 = t192;
    *(uint8_t*)0x7fff001fee23 = t193;
    *(uint8_t*)0x7fff001fee22 = t194;
    *(uint8_t*)0x7fff001fee21 = t195;
    *(uint64_t*)0x7fff001fee20 = v6269;

    // 0x18222890c: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee47 = 0x25;
    *(uint8_t*)0x7fff001fee46 = 0xad;
    *(uint8_t*)0x7fff001fee45 = 0x8b;
    *(uint8_t*)0x7fff001fee44 = 0x25;
    *(uint8_t*)0x7fff001fee43 = 0xc5;
    *(uint8_t*)0x7fff001fee42 = 0xef;
    *(uint8_t*)0x7fff001fee41 = 0x1e;
    *(uint64_t*)0x7fff001fee40 = v6656;

    // 0x182228910: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t196;
    *(uint8_t*)0x7fff001fee4e = t197;
    *(uint8_t*)0x7fff001fee4d = t198;
    *(uint8_t*)0x7fff001fee4c = t199;
    *(uint8_t*)0x7fff001fee4b = t200;
    *(uint8_t*)0x7fff001fee4a = t201;
    *(uint8_t*)0x7fff001fee49 = t202;
    *(uint64_t*)0x7fff001fee48 = v5771;

    // 0x182228919: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x60;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x4;
    *(uint64_t*)0x7fff001fee70 = v6680;

    // 0x18222891e: mov qword ptr [r12 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t203;
    *(uint8_t*)0x7fff001fee96 = t204;
    *(uint8_t*)0x7fff001fee95 = t205;
    *(uint8_t*)0x7fff001fee94 = t206;
    *(uint8_t*)0x7fff001fee93 = t207;
    *(uint8_t*)0x7fff001fee92 = t208;
    *(uint8_t*)0x7fff001fee91 = t209;
    *(uint64_t*)0x7fff001fee90 = v6061;

    // 0x182228927: mov qword ptr [r12 + 0x68], rax
    *(uint8_t*)0x7fff001feeaf = t210;
    *(uint8_t*)0x7fff001feeae = t211;
    *(uint8_t*)0x7fff001feead = t212;
    *(uint8_t*)0x7fff001feeac = t213;
    *(uint8_t*)0x7fff001feeab = t214;
    *(uint8_t*)0x7fff001feeaa = t215;
    *(uint8_t*)0x7fff001feea9 = t216;
    *(uint64_t*)0x7fff001feea8 = v6704;

    // 0x18222892c: mov qword ptr [r12 + 0x160], r9
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0xf7;
    *(uint8_t*)0x7fff001fefa2 = 0x1e;
    *(uint8_t*)0x7fff001fefa1 = 0xb4;
    *(uint64_t*)0x7fff001fefa0 = v6478;

    // 0x182228934: mov qword ptr [r12 + 0x168], r10
    *(uint8_t*)0x7fff001fefaf = t217;
    *(uint8_t*)0x7fff001fefae = t218;
    *(uint8_t*)0x7fff001fefad = t219;
    *(uint8_t*)0x7fff001fefac = t220;
    *(uint8_t*)0x7fff001fefab = t221;
    *(uint8_t*)0x7fff001fefaa = t222;
    *(uint8_t*)0x7fff001fefa9 = t223;
    *(uint64_t*)0x7fff001fefa8 = v6636;

    // 0x182228960: mov qword ptr [r12 + 0x188], rax
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0xa5;
    *(uint8_t*)0x7fff001fefca = 0x58;
    *(uint8_t*)0x7fff001fefc9 = 0x45;
    *(uint64_t*)0x7fff001fefc8 = v6777;

    // 0x1822289c2: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x7a;
    *(uint8_t*)0x7fff001fefde = 0xa3;
    *(uint8_t*)0x7fff001fefdd = 0xba;
    *(uint8_t*)0x7fff001fefdc = 0x5b;
    *(uint8_t*)0x7fff001fefdb = 0xb5;
    *(uint8_t*)0x7fff001fefda = 0xfb;
    *(uint8_t*)0x7fff001fefd9 = 0x22;
    *(uint64_t*)0x7fff001fefd8 = v6882;

    // 0x1822235dd: call 0x18221a20d
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x82;
    *(uint8_t*)0x7fff001fee3a = 0x22;
    *(uint8_t*)0x7fff001fee39 = 0x35;
    *(uint64_t*)0x7fff001fee38 = 0x1822235e2;

    // 0x1822235ea: call 0x18005c622
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x82;
    *(uint8_t*)0x7fff001feffa = 0x22;
    *(uint8_t*)0x7fff001feff9 = 0x35;
    *(uint64_t*)0x7fff001feff8 = 0x1822235ef;

    // 0x18005c622: push rsi
    *(uint8_t*)0x7fff001feff7 = t224;
    *(uint8_t*)0x7fff001feff6 = t225;
    *(uint8_t*)0x7fff001feff5 = t226;
    *(uint8_t*)0x7fff001feff4 = t227;
    *(uint8_t*)0x7fff001feff3 = t228;
    *(uint8_t*)0x7fff001feff2 = t229;
    *(uint8_t*)0x7fff001feff1 = t230;
    *(uint64_t*)0x7fff001feff0 = v7181;

    // 0x18005c623: push rdi
    *(uint8_t*)0x7fff001fefef = t231;
    *(uint8_t*)0x7fff001fefee = t232;
    *(uint8_t*)0x7fff001fefed = t233;
    *(uint8_t*)0x7fff001fefec = t234;
    *(uint8_t*)0x7fff001fefeb = t235;
    *(uint8_t*)0x7fff001fefea = t236;
    *(uint8_t*)0x7fff001fefe9 = t237;
    *(uint64_t*)0x7fff001fefe8 = v7171;

    // 0x18005c624: push rbx
    *(uint8_t*)0x7fff001fefe7 = t238;
    *(uint8_t*)0x7fff001fefe6 = t239;
    *(uint8_t*)0x7fff001fefe5 = t240;
    *(uint8_t*)0x7fff001fefe4 = t241;
    *(uint8_t*)0x7fff001fefe3 = t242;
    *(uint8_t*)0x7fff001fefe2 = t243;
    *(uint8_t*)0x7fff001fefe1 = t244;
    *(uint64_t*)0x7fff001fefe0 = v7137;

    // 0x18005c66f: test r9, r9
    *(bytes<0>*)<sym> = v7193;

    // 0x18005c692: test r9, rcx
    *(bytes<0>*)<sym> = t245;
```
