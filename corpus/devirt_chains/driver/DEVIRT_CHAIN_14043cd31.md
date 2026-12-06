# Devirtualized pseudocode — chain driver_14043cd31

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14043cd31` |
| seed | `0x5c84974af672ca1c` |
| insns_emulated | `4000` |
| expected_insns | `827` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25e16` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 820 |
| raw mem_writes | 7274 |
| stmts after lifting | 8094 |
| constant-only writes before fold | 7483 |
| constant-only writes after fold  | 7483 |
| byte-stores coalesced | 112 |
| stmts killed by DCE | 6825 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25e18
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x1)
    t2 = (v3144 - v2975)
    t3 = (v3183 - v3110)
    t4 = (v3207 + v3199)
    t5 = (v5454 - v5456)
    t6 = (v5458 + v5447)
    t7 = (v5474 + v5466)
    t8 = (v5496 * v5498)
    t9 = (v5498 - v5488)
   t10 = (v5500 - v5488)
   t11 = (v5678 * v5318)
   t12 = (v6189 * v6191)
   t13 = zext<?>(v6197)
   t14 = (v6220 * v6222)
   t15 = (v6291 * v6191)
   t16 = (v6297 + v6193)
   t17 = (v7081 * v7079)
   t18 = (v7087 >> 0x20)
   t19 = (v7096 >> 0x3c)
   t20 = (v7089 >> (zext<64>(extract<7:0>(v7098)) & 0x3f))
   t21 = (v7105 ^ v7083)
   t22 = (v7114 * v7079)
   t23 = (v7121 ^ v7075)
   t24 = (v7146 * v7125)
   t25 = -(v7148)
   t26 = (v7164 * v7125)
   t27 = (v7170 ^ v7075)
   t28 = (v7172 ^ v7166)
   t29 = (v7186 * v7125)
   t30 = (v7192 - v7188)
   t31 = extract<63:56>(v2048)
   t32 = extract<55:48>(v2048)
   t33 = extract<47:40>(v2048)
   t34 = extract<39:32>(v2048)
   t35 = extract<31:24>(v2048)
   t36 = extract<23:16>(v2048)
   t37 = extract<15:8>(v2048)
   t38 = extract<63:56>(v2050)
   t39 = extract<55:48>(v2050)
   t40 = extract<47:40>(v2050)
   t41 = extract<39:32>(v2050)
   t42 = extract<31:24>(v2050)
   t43 = extract<23:16>(v2050)
   t44 = extract<15:8>(v2050)
   t45 = extract<63:56>(v2054)
   t46 = extract<55:48>(v2054)
   t47 = extract<47:40>(v2054)
   t48 = extract<39:32>(v2054)
   t49 = extract<31:24>(v2054)
   t50 = extract<23:16>(v2054)
   t51 = extract<15:8>(v2054)
   t52 = extract<63:56>(v2058)
   t53 = extract<55:48>(v2058)
   t54 = extract<47:40>(v2058)
   t55 = extract<39:32>(v2058)
   t56 = extract<31:24>(v2058)
   t57 = extract<23:16>(v2058)
   t58 = extract<15:8>(v2058)
   t59 = extract<63:56>(v2056)
   t60 = extract<55:48>(v2056)
   t61 = extract<47:40>(v2056)
   t62 = extract<39:32>(v2056)
   t63 = extract<31:24>(v2056)
   t64 = extract<23:16>(v2056)
   t65 = extract<15:8>(v2056)
   t66 = extract<63:56>(v2051)
   t67 = extract<55:48>(v2051)
   t68 = extract<47:40>(v2051)
   t69 = extract<39:32>(v2051)
   t70 = extract<31:24>(v2051)
   t71 = extract<23:16>(v2051)
   t72 = extract<15:8>(v2051)
   t73 = extract<63:56>(v2053)
   t74 = extract<55:48>(v2053)
   t75 = extract<47:40>(v2053)
   t76 = extract<39:32>(v2053)
   t77 = extract<31:24>(v2053)
   t78 = extract<23:16>(v2053)
   t79 = extract<15:8>(v2053)
   t80 = extract<63:56>(v2055)
   t81 = extract<55:48>(v2055)
   t82 = extract<47:40>(v2055)
   t83 = extract<39:32>(v2055)
   t84 = extract<31:24>(v2055)
   t85 = extract<23:16>(v2055)
   t86 = extract<15:8>(v2055)
   t87 = extract<63:56>(v2057)
   t88 = extract<55:48>(v2057)
   t89 = extract<47:40>(v2057)
   t90 = extract<39:32>(v2057)
   t91 = extract<31:24>(v2057)
   t92 = extract<23:16>(v2057)
   t93 = extract<15:8>(v2057)
   t94 = extract<63:56>(v2403)
   t95 = extract<55:48>(v2403)
   t96 = extract<47:40>(v2403)
   t97 = extract<39:32>(v2403)
   t98 = extract<31:24>(v2403)
   t99 = extract<23:16>(v2403)
  t100 = extract<15:8>(v2403)
  t101 = extract<63:56>(v2059)
  t102 = extract<55:48>(v2059)
  t103 = extract<47:40>(v2059)
  t104 = extract<39:32>(v2059)
  t105 = extract<31:24>(v2059)
  t106 = extract<23:16>(v2059)
  t107 = extract<15:8>(v2059)
  t108 = extract<63:56>(v2049)
  t109 = extract<55:48>(v2049)
  t110 = extract<47:40>(v2049)
  t111 = extract<39:32>(v2049)
  t112 = extract<31:24>(v2049)
  t113 = extract<23:16>(v2049)
  t114 = extract<15:8>(v2049)
  t115 = extract<63:56>(v3144)
  t116 = extract<55:48>(v3144)
  t117 = extract<47:40>(v3144)
  t118 = extract<39:32>(v3144)
  t119 = extract<31:24>(v3144)
  t120 = extract<23:16>(v3144)
  t121 = extract<15:8>(v3144)
  t122 = extract<63:56>(v3773)
  t123 = extract<55:48>(v3773)
  t124 = extract<47:40>(v3773)
  t125 = extract<39:32>(v3773)
  t126 = extract<31:24>(v3773)
  t127 = extract<23:16>(v3773)
  t128 = extract<15:8>(v3773)
  t129 = extract<63:56>(v3786)
  t130 = extract<55:48>(v3786)
  t131 = extract<47:40>(v3786)
  t132 = extract<39:32>(v3786)
  t133 = extract<31:24>(v3786)
  t134 = extract<23:16>(v3786)
  t135 = extract<15:8>(v3786)
  t136 = extract<63:56>(v3812)
  t137 = extract<55:48>(v3812)
  t138 = extract<47:40>(v3812)
  t139 = extract<39:32>(v3812)
  t140 = extract<31:24>(v3812)
  t141 = extract<23:16>(v3812)
  t142 = extract<15:8>(v3812)
  t143 = extract<63:56>(v3825)
  t144 = extract<55:48>(v3825)
  t145 = extract<47:40>(v3825)
  t146 = extract<39:32>(v3825)
  t147 = extract<31:24>(v3825)
  t148 = extract<23:16>(v3825)
  t149 = extract<15:8>(v3825)
  t150 = extract<63:56>(v3838)
  t151 = extract<55:48>(v3838)
  t152 = extract<47:40>(v3838)
  t153 = extract<39:32>(v3838)
  t154 = extract<31:24>(v3838)
  t155 = extract<23:16>(v3838)
  t156 = extract<15:8>(v3838)
  t157 = extract<63:56>(v3879)
  t158 = extract<55:48>(v3879)
  t159 = extract<47:40>(v3879)
  t160 = extract<39:32>(v3879)
  t161 = extract<31:24>(v3879)
  t162 = extract<23:16>(v3879)
  t163 = extract<15:8>(v3879)
  t164 = extract<63:56>(v3877)
  t165 = extract<55:48>(v3877)
  t166 = extract<47:40>(v3877)
  t167 = extract<39:32>(v3877)
  t168 = extract<31:24>(v3877)
  t169 = extract<23:16>(v3877)
  t170 = extract<15:8>(v3877)
  t171 = extract<63:56>(v5557)
  t172 = extract<55:48>(v5557)
  t173 = extract<47:40>(v5557)
  t174 = extract<39:32>(v5557)
  t175 = extract<31:24>(v5557)
  t176 = extract<23:16>(v5557)
  t177 = extract<15:8>(v5557)
  t178 = extract<63:56>(v5688)
  t179 = extract<55:48>(v5688)
  t180 = extract<47:40>(v5688)
  t181 = extract<39:32>(v5688)
  t182 = extract<31:24>(v5688)
  t183 = extract<23:16>(v5688)
  t184 = extract<15:8>(v5688)
  t185 = extract<31:0>(v6193)
  t186 = extract<63:56>(v6301)
  t187 = extract<55:48>(v6301)
  t188 = extract<47:40>(v6301)
  t189 = extract<39:32>(v6301)
  t190 = extract<31:24>(v6301)
  t191 = extract<23:16>(v6301)
  t192 = extract<15:8>(v6301)
  t193 = extract<63:56>(v6953)
  t194 = extract<55:48>(v6953)
  t195 = extract<47:40>(v6953)
  t196 = extract<39:32>(v6953)
  t197 = extract<31:24>(v6953)
  t198 = extract<23:16>(v6953)
  t199 = extract<15:8>(v6953)
  t200 = extract<63:56>(v6961)
  t201 = extract<55:48>(v6961)
  t202 = extract<47:40>(v6961)
  t203 = extract<39:32>(v6961)
  t204 = extract<31:24>(v6961)
  t205 = extract<23:16>(v6961)
  t206 = extract<15:8>(v6961)
  t207 = extract<63:56>(v6993)
  t208 = extract<55:48>(v6993)
  t209 = extract<47:40>(v6993)
  t210 = extract<39:32>(v6993)
  t211 = extract<31:24>(v6993)
  t212 = extract<23:16>(v6993)
  t213 = extract<15:8>(v6993)
  t214 = extract<63:56>(v6991)
  t215 = extract<55:48>(v6991)
  t216 = extract<47:40>(v6991)
  t217 = extract<39:32>(v6991)
  t218 = extract<31:24>(v6991)
  t219 = extract<23:16>(v6991)
  t220 = extract<15:8>(v6991)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14172f83a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1414a9209: mov rbp, rsp
    rbp = v2770;

    // 0x1414a9213: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x1414a921b: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2390;

    // 0x1414a9223: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x1414a9245: setb bl
    rbx = t1;

    // 0x1414a925e: mov rdi, rsi
    rdi = v2840;

    // 0x1414a9268: mov rax, rcx
    rax = v2844;

    // 0x1414a926e: mov rsi, rax
    rsi = v2848;

    // 0x1414a9285: mov rsi, rdi
    rsi = v2842;

    // 0x1414a928b: add rdx, r8
    rdx = v2882;

    // 0x1414a92af: or bl, r11b
    rbx = t1;

    // 0x1414a92b2: mov r15, r11
    r15 = v2924;

    // 0x1414a92cc: imul r11, r8
    r11 = v2955;

    // 0x1414a92d3: mov rbx, r9
    rbx = v2792;

    // 0x1414a92f3: mov r8, rbx
    r8 = v2975;

    // 0x1414a9313: sub rax, rcx
    rax = v3043;

    // 0x1414a932a: add r9, rcx
    r9 = v3073;

    // 0x1414a932d: add r9, r8
    r9 = v3081;

    // 0x1414a935e: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1414a9379: sub rax, rbx
    rax = t2;

    // 0x1414a937c: sub rax, r11
    rax = t3;

    // 0x1414a937f: sub rax, rcx
    rax = v3191;

    // 0x1414a938c: add r8, rax
    r8 = t4;

    // 0x1414a9392: add r11, rcx
    r11 = v3217;

    // 0x1414a939d: add r11, r8
    r11 = v3225;

    // 0x1414a93d9: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x1414a93e1: mov rcx, r9
    rcx = v3318;

    // 0x1414a93f1: sub rcx, r8
    rcx = v3341;

    // 0x1414a9404: add rax, r8
    rax = v3367;

    // 0x1414a9418: add rcx, r11
    rcx = v3385;

    // 0x1414a942c: mov r11, r9
    r11 = v3318;

    // 0x1414a942f: xor r11, rax
    r11 = v3416;

    // 0x1414a9436: mov rcx, r11
    rcx = v3427;

    // 0x1414a943d: mov r8, r11
    r8 = v3427;

    // 0x1414a9451: mov r15, r9
    r15 = v3318;

    // 0x1414a9454: xor r15, r14
    r15 = v3456;

    // 0x1414a945b: mov rcx, r15
    rcx = v3467;

    // 0x1414a9462: mov rbx, r15
    rbx = v3467;

    // 0x1414a9494: mov r11, r9
    r11 = v3318;

    // 0x1414a9497: xor r11, r8
    r11 = v3535;

    // 0x1414a949e: mov rcx, r11
    rcx = v3546;

    // 0x1414a94a5: mov r14, r11
    r14 = v3546;

    // 0x1414a94d0: mov r14, r9
    r14 = v3318;

    // 0x1414a94d3: xor r14, r11
    r14 = v3602;

    // 0x1414a94da: mov rcx, r14
    rcx = v3613;

    // 0x1414a94e1: mov r15, r14
    r15 = v3613;

    // 0x1414a9516: mov r14, r9
    r14 = v3318;

    // 0x1414a9519: xor r14, r8
    r14 = v3685;

    // 0x1414a9520: mov rcx, r14
    rcx = v3696;

    // 0x1414a9527: mov r15, r14
    r15 = v3696;

    // 0x1414a954b: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1414a9553: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x1414a955c: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x1414a9571: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1414a9580: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x1414a958f: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x1414a95bc: mov r8, qword ptr [r12 + 0x158]
    r8 = v2059;

    // 0x1414a95c4: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1414a95e9: mov r13, r14
    r13 = v3907;

    // 0x1414a95f6: mov r15, r9
    r15 = v3318;

    // 0x1414a95f9: xor r15, rdx
    r15 = v3911;

    // 0x1414a9600: mov rcx, r15
    rcx = v3922;

    // 0x1414a9607: mov r14, r15
    r14 = v3922;

    // 0x1414a962c: mov r15, r9
    r15 = v3318;

    // 0x1414a962f: xor r15, r11
    r15 = v3980;

    // 0x1414a9636: mov rcx, r15
    rcx = v3991;

    // 0x1414a963d: mov rdx, r15
    rdx = v3991;

    // 0x1414a966f: mov r14, r9
    r14 = v3318;

    // 0x1414a9672: xor r14, r11
    r14 = v4058;

    // 0x1414a9679: mov rcx, r14
    rcx = v4069;

    // 0x1414a9680: mov r15, r14
    r15 = v4069;

    // 0x1414a96ac: mov r15, qword ptr [rbp - 0x10]
    r15 = v2880;

    // 0x1414a96c0: sub r11, r10
    r11 = v4151;

    // 0x1414a96e6: mov r12, r9
    r12 = v3318;

    // 0x1414a96e9: xor r12, rax
    r12 = v4187;

    // 0x1414a96f0: mov rcx, r12
    rcx = v4209;

    // 0x1414a96f7: mov r13, r12
    r13 = v4209;

    // 0x1414a973e: mov r8, rax
    r8 = v4302;

    // 0x1414a974f: mov rdi, r9
    rdi = v3318;

    // 0x1414a9752: xor rdi, rsi
    rdi = v4322;

    // 0x1414a9759: mov rcx, rdi
    rcx = v4333;

    // 0x1414a9760: mov rax, rdi
    rax = v4333;

    // 0x1414a977b: add r11, r10
    r11 = v4136;

    // 0x1414a977e: sub rax, r11
    rax = v4373;

    // 0x1414a979c: sub r15, r11
    r15 = v4421;

    // 0x1414a979f: sub r15, rsi
    r15 = v4423;

    // 0x1414a97ac: mov rdx, r9
    rdx = v3318;

    // 0x1414a97af: mov r8, r9
    r8 = v3318;

    // 0x1414a97b2: xor r8, rdi
    r8 = v4439;

    // 0x1414a97b9: mov rcx, r8
    rcx = v4452;

    // 0x1414a97c0: mov rax, r8
    rax = v4452;

    // 0x1414a97eb: mov rbx, r9
    rbx = v3318;

    // 0x1414a97ee: xor rbx, r8
    rbx = v4508;

    // 0x1414a97f5: mov rcx, rbx
    rcx = v4519;

    // 0x1414a97fc: mov r14, rbx
    r14 = v4519;

    // 0x1414a981d: mov r10, qword ptr [rbp - 0x18]
    r10 = v2933;

    // 0x1414a9843: mov r8, r9
    r8 = v3318;

    // 0x1414a9846: xor r8, rdi
    r8 = v4612;

    // 0x1414a984d: mov rcx, r8
    rcx = v4623;

    // 0x1414a9854: mov r14, r8
    r14 = v4623;

    // 0x1414a9889: mov r14, r9
    r14 = v3318;

    // 0x1414a988c: xor r14, r8
    r14 = v4696;

    // 0x1414a9893: mov rcx, r14
    rcx = v4707;

    // 0x1414a989a: mov rdi, r14
    rdi = v4707;

    // 0x1414a98b4: sub rdi, r11
    rdi = v4756;

    // 0x1414a98b7: sub rdi, rsi
    rdi = v4763;

    // 0x1414a98ba: sub rdi, r15
    rdi = v4771;

    // 0x1414a98c7: mov r14, r9
    r14 = v3318;

    // 0x1414a98ca: xor r14, r8
    r14 = v4787;

    // 0x1414a98d1: mov rcx, r14
    rcx = v4798;

    // 0x1414a98d8: mov rax, r14
    rax = v4798;

    // 0x1414a9900: mov r8, r9
    r8 = v3318;

    // 0x1414a9903: xor r8, rdi
    r8 = v4848;

    // 0x1414a990a: mov rcx, r8
    rcx = v4859;

    // 0x1414a9911: mov r14, r8
    r14 = v4859;

    // 0x1414a993c: mov r14, r9
    r14 = v3318;

    // 0x1414a993f: xor r14, r8
    r14 = v4915;

    // 0x1414a9946: mov rcx, r14
    rcx = v4926;

    // 0x1414a994d: mov r12, r14
    r12 = v4926;

    // 0x1414a9979: or rcx, rdi
    rcx = v4908;

    // 0x1414a998a: mov r14, r9
    r14 = v3318;

    // 0x1414a9994: xor r14, r8
    r14 = v5006;

    // 0x1414a999b: mov rcx, r14
    rcx = v5028;

    // 0x1414a99a2: mov r12, r14
    r12 = v5028;

    // 0x1414a99cd: mov r14, r8
    r14 = v5099;

    // 0x1414a99da: xor rdx, r8
    rdx = v5103;

    // 0x1414a99e1: mov rcx, rdx
    rcx = v5112;

    // 0x1414a99e8: mov r10, rdx
    r10 = v5112;

    // 0x1414a9a07: mov rax, r10
    rax = v5161;

    // 0x1414a9a0a: sub rax, r11
    rax = v5179;

    // 0x1414a9a0d: sub rax, rsi
    rax = v5181;

    // 0x1414a9a10: sub rax, r15
    rax = v5189;

    // 0x1414a9a13: sub rax, rbx
    rax = v5197;

    // 0x1414a9a23: add r11, qword ptr [rbp - 0x60]
    r11 = v3760;

    // 0x1414a9a27: add r11, rsi
    r11 = v5223;

    // 0x1414a9a2a: add r11, r15
    r11 = v5231;

    // 0x1414a9a2d: add r11, rbx
    r11 = v5239;

    // 0x1414a9a41: add rax, rcx
    rax = v5257;

    // 0x1414a9a48: mov rsi, qword ptr [rbp - 8]
    rsi = v2796;

    // 0x1414a9a54: mov r9, qword ptr [rbp - 0x38]
    r9 = v3894;

    // 0x1414a9a58: mov rax, r9
    rax = v5307;

    // 0x1414a9a5e: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3144;

    // 0x1414a9a65: mov rcx, rdx
    rcx = v5318;

    // 0x1414a9a68: sub rcx, rax
    rcx = v5320;

    // 0x1414a9a6b: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4302;

    // 0x1414a9a6f: or rdi, qword ptr [rbp - 0x58]
    rdi = v4161;

    // 0x1414a9a77: mov rbx, rdi
    rbx = v5332;

    // 0x1414a9a7e: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3773;

    // 0x1414a9a82: sub rdi, rax
    rdi = v5356;

    // 0x1414a9a85: add rax, rcx
    rax = v5339;

    // 0x1414a9a88: sub rdi, rcx
    rdi = v5358;

    // 0x1414a9a8b: or r13, qword ptr [rbp - 0x50]
    r13 = v4586;

    // 0x1414a9a8f: mov rcx, r13
    rcx = v5382;

    // 0x1414a9a96: or rcx, r14
    rcx = v5143;

    // 0x1414a9a9d: mov r11, rcx
    r11 = v5402;

    // 0x1414a9aa7: add rdi, rax
    rdi = v5366;

    // 0x1414a9abb: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2975;

    // 0x1414a9abf: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3825;

    // 0x1414a9ac6: sub rcx, rdi
    rcx = t5;

    // 0x1414a9ac9: add rcx, rax
    rcx = t6;

    // 0x1414a9ad6: add rax, rcx
    rax = t7;

    // 0x1414a9add: add rax, rdi
    rax = v5456;

    // 0x1414a9aea: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3786;

    // 0x1414a9af1: imul r8, rcx
    r8 = t8;

    // 0x1414a9af5: sub rcx, rax
    rcx = t9;

    // 0x1414a9afc: sub r8, rax
    r8 = t10;

    // 0x1414a9aff: add rax, rcx
    rax = v5488;

    // 0x1414a9b02: sub r8, rcx
    r8 = v5516;

    // 0x1414a9b09: mov rbx, r14
    rbx = v5143;

    // 0x1414a9b10: add r8, rax
    r8 = v5524;

    // 0x1414a9b13: mov r10, qword ptr [rbp - 0xa0]
    r10 = v4278;

    // 0x1414a9b21: mov rax, rsi
    rax = v5288;

    // 0x1414a9b2b: mov rdi, rax
    rdi = v5580;

    // 0x1414a9b3f: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3089;

    // 0x1414a9b5a: or r11, rax
    r11 = v5629;

    // 0x1414a9b6b: imul rax, r11
    rax = v5660;

    // 0x1414a9b7c: mov r10, rcx
    r10 = v5668;

    // 0x1414a9b89: imul r14, rdx
    r14 = t11;

    // 0x1414a9b91: add r14, rdx
    r14 = v5318;

    // 0x1414a9b94: mov rdi, r9
    rdi = v5307;

    // 0x1414a9b99: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3799;

    // 0x1414a9ba9: imul r10, rcx
    r10 = v5700;

    // 0x1414a9bbf: mov rax, rcx
    rax = v5700;

    // 0x1414a9bc6: mov r10, r9
    r10 = v5307;

    // 0x1414a9bc9: mov r12, r9
    r12 = v5307;

    // 0x1414a9c02: or r15, r11
    r15 = v5873;

    // 0x1414a9c2d: mov r13, qword ptr [rbp - 0x108]
    r13 = v3248;

    // 0x1414a9c34: mov r12, qword ptr [rbp - 0xf0]
    r12 = v3397;

    // 0x1414a9c57: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v2673;

    // 0x1414a9c5e: mov r12, qword ptr [rbp - 0x70]
    r12 = v5269;

    // 0x1414a9c65: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5426;

    // 0x1414a9c71: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5721;

    // 0x1414a9c80: mov r14, rcx
    r14 = v6019;

    // 0x1414a9c9f: mov rax, qword ptr [rbp - 0x38]
    rax = v5905;

    // 0x1414a9cbc: or rcx, rax
    rcx = v6175;

    // 0x1414a9cc9: mov r8, qword ptr [rbp - 0xe0]
    r8 = v3838;

    // 0x1414a9cd0: imul rax, r8
    rax = t12;

    // 0x1414a9cd4: mov edx, eax
    rdx = t13;

    // 0x1414a9cd6: sub rdx, rcx
    rdx = v6198;

    // 0x1414a9cde: add rdx, rcx
    rdx = v6182;

    // 0x1414a9ceb: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3812;

    // 0x1414a9cf2: imul rcx, rsi
    rcx = t14;

    // 0x1414a9cf6: sub rsi, rdx
    rsi = v6222;

    // 0x1414a9cf9: mov r11, qword ptr [rbp - 0x78]
    r11 = v5382;

    // 0x1414a9d01: sub rcx, rdx
    rcx = v6224;

    // 0x1414a9d04: add rdx, rsi
    rdx = v6238;

    // 0x1414a9d07: sub rcx, rsi
    rcx = v6242;

    // 0x1414a9d0a: mov r10, qword ptr [rbp - 0x68]
    r10 = v5143;

    // 0x1414a9d12: add rcx, rdx
    rcx = v6250;

    // 0x1414a9d26: imul rdi, r8
    rdi = t15;

    // 0x1414a9d2a: imul rdi, qword ptr [rbp - 0x28]
    rdi = v6293;

    // 0x1414a9d2f: add rdi, rax
    rdi = t16;

    // 0x1414a9d3c: mov r9, qword ptr [rbp - 0x98]
    r9 = v3318;

    // 0x1414a9d43: mov rsi, r9
    rsi = v6311;

    // 0x1414a9d46: xor rsi, rax
    rsi = v6309;

    // 0x1414a9d4d: mov rcx, rsi
    rcx = v6322;

    // 0x1414a9d54: mov rdx, rsi
    rdx = v6322;

    // 0x1414a9d6f: xor r9, rdi
    r9 = v6362;

    // 0x1414a9d76: mov rcx, r9
    rcx = v6371;

    // 0x1414a9d7d: mov r8, r9
    r8 = v6371;

    // 0x1414a9db3: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3851;

    // 0x1414a9dba: sub rax, rsi
    rax = v6431;

    // 0x1414a9dca: mov r9, qword ptr [rbp - 0x90]
    r9 = v4738;

    // 0x1414a9dd5: sub rcx, rsi
    rcx = v6440;

    // 0x1414a9ddc: sub rcx, rdx
    rcx = v6470;

    // 0x1414a9df0: add rdx, rax
    rdx = v6478;

    // 0x1414a9dfa: mov rdi, r11
    rdi = v6236;

    // 0x1414a9dfd: or rdi, qword ptr [rbp - 0x30]
    rdi = v5629;

    // 0x1414a9e0f: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3864;

    // 0x1414a9e2c: add rdx, rcx
    rdx = v6536;

    // 0x1414a9e41: add rdi, rcx
    rdi = v6560;

    // 0x1414a9e48: add rdi, rdx
    rdi = v6550;

    // 0x1414a9e52: mov rax, qword ptr [rbp - 0x118]
    rax = v3879;

    // 0x1414a9e59: mov rcx, qword ptr [rbp - 8]
    rcx = v5600;

    // 0x1414a9e5d: sub rax, rcx
    rax = v6599;

    // 0x1414a9e68: add rax, rcx
    rax = v6601;

    // 0x1414a9e7c: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v4373;

    // 0x1414a9e86: mov r8, qword ptr [rbp - 0x50]
    r8 = v4586;

    // 0x1414a9e8e: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5161;

    // 0x1414a9e95: sub rcx, rax
    rcx = v6654;

    // 0x1414a9e98: mov rsi, rcx
    rsi = v6662;

    // 0x1414a9eac: add rdx, rax
    rdx = v6682;

    // 0x1414a9ec0: add rax, rcx
    rax = v6700;

    // 0x1414a9ed4: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3951;

    // 0x1414a9ef7: add rcx, rdx
    rcx = v6745;

    // 0x1414a9eff: sub rdx, rcx
    rdx = v6741;

    // 0x1414a9f0c: add rsi, rdx
    rsi = v6767;

    // 0x1414a9f14: sub rdx, rsi
    rdx = v6759;

    // 0x1414a9f21: add rdi, rdx
    rdi = v6789;

    // 0x1414a9f28: sub rdx, rdi
    rdx = v6781;

    // 0x1414a9f35: add r8, rdx
    r8 = v6811;

    // 0x1414a9f3c: sub rdx, r8
    rdx = v6803;

    // 0x1414a9f49: add r9, rdx
    r9 = v6833;

    // 0x1414a9f50: add rax, qword ptr [rbp - 0x120]
    rax = v2794;

    // 0x1414a9f57: add rax, rcx
    rax = v6847;

    // 0x1414a9f5a: add rax, rsi
    rax = v6855;

    // 0x1414a9f5d: add rax, rdi
    rax = v6863;

    // 0x1414a9f60: add rax, r8
    rax = v6871;

    // 0x1414a9f63: add rax, r9
    rax = v6879;

    // 0x1414a9f76: mov r12, r14
    r12 = v6082;

    // 0x1414a9f80: pop rbp
    rbp = v2057;

    // 0x14048a28d: mov rsp, r12
    rsp = v6913;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6034;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5557;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6058;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v5688;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6272;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v2406;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6301;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v6502;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v6580;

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
    rdx = v6615;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v6947;

    // 0x14014ff7b: mov rax, rcx
    rax = v6941;

    // 0x14014ff88: mov r10, rsi
    r10 = v7075;

    // 0x14014ff8b: imul r10, r8
    r10 = t17;

    // 0x14014ff8f: mov rbx, r10
    rbx = v7083;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t18;

    // 0x14014ff96: mov rcx, r10
    rcx = v7083;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t19;

    // 0x14014ff9d: shr rbx, cl
    rbx = t20;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v6997;

    // 0x14014ffa3: xor rbx, r10
    rbx = t21;

    // 0x14014ffa6: imul rbx, r8
    rbx = t22;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t23;

    // 0x14014ffb1: or rax, r9
    rax = v6971;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t24;

    // 0x14014ffc9: neg rcx
    rcx = t25;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t26;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t27;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t28;

    // 0x14014fff8: imul rdx, rbx
    rdx = t29;

    // 0x140150003: sub r9, rdx
    r9 = t30;

    // 0x140150006: mov rdx, rax
    rdx = v7139;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t31;
    *(uint8_t*)0x7fff001fee4e = t32;
    *(uint8_t*)0x7fff001fee4d = t33;
    *(uint8_t*)0x7fff001fee4c = t34;
    *(uint8_t*)0x7fff001fee4b = t35;
    *(uint8_t*)0x7fff001fee4a = t36;
    *(uint8_t*)0x7fff001fee49 = t37;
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
    *(uint8_t*)0x7fff001fee77 = t38;
    *(uint8_t*)0x7fff001fee76 = t39;
    *(uint8_t*)0x7fff001fee75 = t40;
    *(uint8_t*)0x7fff001fee74 = t41;
    *(uint8_t*)0x7fff001fee73 = t42;
    *(uint8_t*)0x7fff001fee72 = t43;
    *(uint8_t*)0x7fff001fee71 = t44;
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
    *(uint8_t*)0x7fff001fee97 = t45;
    *(uint8_t*)0x7fff001fee96 = t46;
    *(uint8_t*)0x7fff001fee95 = t47;
    *(uint8_t*)0x7fff001fee94 = t48;
    *(uint8_t*)0x7fff001fee93 = t49;
    *(uint8_t*)0x7fff001fee92 = t50;
    *(uint8_t*)0x7fff001fee91 = t51;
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
    *(uint8_t*)0x7fff001feecf = t52;
    *(uint8_t*)0x7fff001feece = t53;
    *(uint8_t*)0x7fff001feecd = t54;
    *(uint8_t*)0x7fff001feecc = t55;
    *(uint8_t*)0x7fff001feecb = t56;
    *(uint8_t*)0x7fff001feeca = t57;
    *(uint8_t*)0x7fff001feec9 = t58;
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
    *(uint8_t*)0x7fff001fee27 = t59;
    *(uint8_t*)0x7fff001fee26 = t60;
    *(uint8_t*)0x7fff001fee25 = t61;
    *(uint8_t*)0x7fff001fee24 = t62;
    *(uint8_t*)0x7fff001fee23 = t63;
    *(uint8_t*)0x7fff001fee22 = t64;
    *(uint8_t*)0x7fff001fee21 = t65;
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
    *(uint8_t*)0x7fff001fef2f = t66;
    *(uint8_t*)0x7fff001fef2e = t67;
    *(uint8_t*)0x7fff001fef2d = t68;
    *(uint8_t*)0x7fff001fef2c = t69;
    *(uint8_t*)0x7fff001fef2b = t70;
    *(uint8_t*)0x7fff001fef2a = t71;
    *(uint8_t*)0x7fff001fef29 = t72;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t73;
    *(uint8_t*)0x7fff001fef3e = t74;
    *(uint8_t*)0x7fff001fef3d = t75;
    *(uint8_t*)0x7fff001fef3c = t76;
    *(uint8_t*)0x7fff001fef3b = t77;
    *(uint8_t*)0x7fff001fef3a = t78;
    *(uint8_t*)0x7fff001fef39 = t79;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t80;
    *(uint8_t*)0x7fff001fef46 = t81;
    *(uint8_t*)0x7fff001fef45 = t82;
    *(uint8_t*)0x7fff001fef44 = t83;
    *(uint8_t*)0x7fff001fef43 = t84;
    *(uint8_t*)0x7fff001fef42 = t85;
    *(uint8_t*)0x7fff001fef41 = t86;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t87;
    *(uint8_t*)0x7fff001fef66 = t88;
    *(uint8_t*)0x7fff001fef65 = t89;
    *(uint8_t*)0x7fff001fef64 = t90;
    *(uint8_t*)0x7fff001fef63 = t91;
    *(uint8_t*)0x7fff001fef62 = t92;
    *(uint8_t*)0x7fff001fef61 = t93;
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
    *(uint8_t*)0x7fff001fef97 = t94;
    *(uint8_t*)0x7fff001fef96 = t95;
    *(uint8_t*)0x7fff001fef95 = t96;
    *(uint8_t*)0x7fff001fef94 = t97;
    *(uint8_t*)0x7fff001fef93 = t98;
    *(uint8_t*)0x7fff001fef92 = t99;
    *(uint8_t*)0x7fff001fef91 = t100;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t101;
    *(uint8_t*)0x7fff001fef9e = t102;
    *(uint8_t*)0x7fff001fef9d = t103;
    *(uint8_t*)0x7fff001fef9c = t104;
    *(uint8_t*)0x7fff001fef9b = t105;
    *(uint8_t*)0x7fff001fef9a = t106;
    *(uint8_t*)0x7fff001fef99 = t107;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t108;
    *(uint8_t*)0x7fff001fefb6 = t109;
    *(uint8_t*)0x7fff001fefb5 = t110;
    *(uint8_t*)0x7fff001fefb4 = t111;
    *(uint8_t*)0x7fff001fefb3 = t112;
    *(uint8_t*)0x7fff001fefb2 = t113;
    *(uint8_t*)0x7fff001fefb1 = t114;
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

    // 0x14043cd48: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14172f84b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14172f85c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1414a9208: push rbp
    *(uint8_t*)0x7fff001fee37 = t87;
    *(uint8_t*)0x7fff001fee36 = t88;
    *(uint8_t*)0x7fff001fee35 = t89;
    *(uint8_t*)0x7fff001fee34 = t90;
    *(uint8_t*)0x7fff001fee33 = t91;
    *(uint8_t*)0x7fff001fee32 = t92;
    *(uint8_t*)0x7fff001fee31 = t93;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1414a9242: cmp r10, rax
    *(bytes<0>*)<sym> = 0xfbea346bce99df6d;

    // 0x1414a9257: cmp r10, rax
    *(bytes<0>*)<sym> = 0xfbea346bce99df6e;

    // 0x1414a92a8: cmp r10, r8
    *(bytes<0>*)<sym> = 0xb53d2a6b9a259290;

    // 0x1414a9330: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v3089;

    // 0x1414a9366: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t115;
    *(uint8_t*)0x7fff001fed66 = t116;
    *(uint8_t*)0x7fff001fed65 = t117;
    *(uint8_t*)0x7fff001fed64 = t118;
    *(uint8_t*)0x7fff001fed63 = t119;
    *(uint8_t*)0x7fff001fed62 = t120;
    *(uint8_t*)0x7fff001fed61 = t121;
    *(uint64_t*)0x7fff001fed60 = v3144;

    // 0x1414a936d: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2880;

    // 0x1414a9375: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v2975;

    // 0x1414a9395: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v2933;

    // 0x1414a93a0: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = 0x4e;
    *(uint8_t*)0x7fff001fed2e = 0xbb;
    *(uint8_t*)0x7fff001fed2d = 0x43;
    *(uint8_t*)0x7fff001fed2c = 0x78;
    *(uint8_t*)0x7fff001fed2b = 0xdc;
    *(uint8_t*)0x7fff001fed2a = 0x56;
    *(uint8_t*)0x7fff001fed29 = 0xc2;
    *(uint64_t*)0x7fff001fed28 = v3248;

    // 0x1414a93b1: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v2796;

    // 0x1414a93e4: mov qword ptr [rbp - 0x120], r14
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x3d;
    *(uint64_t*)0x7fff001fed10 = v2794;

    // 0x1414a941b: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x40;
    *(uint8_t*)0x7fff001fed42 = 0x14;
    *(uint8_t*)0x7fff001fed41 = 0xff;
    *(uint64_t*)0x7fff001fed40 = v3397;

    // 0x1414a9548: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x1879a1299a6da329;

    // 0x1414a954f: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x75;
    *(uint8_t*)0x7fff001fedd6 = 0xb;
    *(uint8_t*)0x7fff001fedd5 = 0x42;
    *(uint8_t*)0x7fff001fedd4 = 0x7b;
    *(uint8_t*)0x7fff001fedd3 = 0x67;
    *(uint8_t*)0x7fff001fedd2 = 0x73;
    *(uint8_t*)0x7fff001fedd1 = 0x7f;
    *(uint64_t*)0x7fff001fedd0 = v3760;

    // 0x1414a9558: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t122;
    *(uint8_t*)0x7fff001fedf6 = t123;
    *(uint8_t*)0x7fff001fedf5 = t124;
    *(uint8_t*)0x7fff001fedf4 = t125;
    *(uint8_t*)0x7fff001fedf3 = t126;
    *(uint8_t*)0x7fff001fedf2 = t127;
    *(uint8_t*)0x7fff001fedf1 = t128;
    *(uint64_t*)0x7fff001fedf0 = v3773;

    // 0x1414a9561: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t129;
    *(uint8_t*)0x7fff001fed76 = t130;
    *(uint8_t*)0x7fff001fed75 = t131;
    *(uint8_t*)0x7fff001fed74 = t132;
    *(uint8_t*)0x7fff001fed73 = t133;
    *(uint8_t*)0x7fff001fed72 = t134;
    *(uint8_t*)0x7fff001fed71 = t135;
    *(uint64_t*)0x7fff001fed70 = v3786;

    // 0x1414a956d: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3799;

    // 0x1414a9579: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t136;
    *(uint8_t*)0x7fff001fed4e = t137;
    *(uint8_t*)0x7fff001fed4d = t138;
    *(uint8_t*)0x7fff001fed4c = t139;
    *(uint8_t*)0x7fff001fed4b = t140;
    *(uint8_t*)0x7fff001fed4a = t141;
    *(uint8_t*)0x7fff001fed49 = t142;
    *(uint64_t*)0x7fff001fed48 = v3812;

    // 0x1414a9588: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t143;
    *(uint8_t*)0x7fff001fed7e = t144;
    *(uint8_t*)0x7fff001fed7d = t145;
    *(uint8_t*)0x7fff001fed7c = t146;
    *(uint8_t*)0x7fff001fed7b = t147;
    *(uint8_t*)0x7fff001fed7a = t148;
    *(uint8_t*)0x7fff001fed79 = t149;
    *(uint64_t*)0x7fff001fed78 = v3825;

    // 0x1414a9597: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t150;
    *(uint8_t*)0x7fff001fed56 = t151;
    *(uint8_t*)0x7fff001fed55 = t152;
    *(uint8_t*)0x7fff001fed54 = t153;
    *(uint8_t*)0x7fff001fed53 = t154;
    *(uint8_t*)0x7fff001fed52 = t155;
    *(uint8_t*)0x7fff001fed51 = t156;
    *(uint64_t*)0x7fff001fed50 = v3838;

    // 0x1414a95a6: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3851;

    // 0x1414a95b5: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3864;

    // 0x1414a95cc: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t157;
    *(uint8_t*)0x7fff001fed1e = t158;
    *(uint8_t*)0x7fff001fed1d = t159;
    *(uint8_t*)0x7fff001fed1c = t160;
    *(uint8_t*)0x7fff001fed1b = t161;
    *(uint8_t*)0x7fff001fed1a = t162;
    *(uint8_t*)0x7fff001fed19 = t163;
    *(uint64_t*)0x7fff001fed18 = v3879;

    // 0x1414a95e1: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3894;

    // 0x1414a9614: mov qword ptr [rbp - 0xf8], r13
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3951;

    // 0x1414a965e: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x68;
    *(uint8_t*)0x7fff001fed86 = 0x92;
    *(uint8_t*)0x7fff001fed85 = 0x70;
    *(uint8_t*)0x7fff001fed84 = 0x1b;
    *(uint8_t*)0x7fff001fed83 = 0x4c;
    *(uint8_t*)0x7fff001fed82 = 0x3f;
    *(uint8_t*)0x7fff001fed81 = 0x5a;
    *(uint64_t*)0x7fff001fed80 = v4040;

    // 0x1414a96a1: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = 0x4f;
    *(uint8_t*)0x7fff001fed8e = 0x64;
    *(uint8_t*)0x7fff001fed8d = 0xd2;
    *(uint8_t*)0x7fff001fed8c = 0xbb;
    *(uint8_t*)0x7fff001fed8b = 0x6;
    *(uint8_t*)0x7fff001fed8a = 0x61;
    *(uint8_t*)0x7fff001fed89 = 0xdd;
    *(uint64_t*)0x7fff001fed88 = v4118;

    // 0x1414a96c6: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4161;

    // 0x1414a96df: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v2673;

    // 0x1414a970b: mov qword ptr [rcx + rdi], r8
    *(uint8_t*)0x7fff001fed0f = t164;
    *(uint8_t*)0x7fff001fed0e = t165;
    *(uint8_t*)0x7fff001fed0d = t166;
    *(uint8_t*)0x7fff001fed0c = t167;
    *(uint8_t*)0x7fff001fed0b = t168;
    *(uint8_t*)0x7fff001fed0a = t169;
    *(uint8_t*)0x7fff001fed09 = t170;
    *(uint64_t*)0x7fff001fed08 = v3877;

    // 0x1414a9729: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0xb0;
    *(uint8_t*)0x7fff001fed96 = 0x15;
    *(uint8_t*)0x7fff001fed95 = 0x84;
    *(uint8_t*)0x7fff001fed94 = 0x23;
    *(uint8_t*)0x7fff001fed93 = 0xb0;
    *(uint8_t*)0x7fff001fed92 = 0xd1;
    *(uint8_t*)0x7fff001fed91 = 0xd1;
    *(uint64_t*)0x7fff001fed90 = v4278;

    // 0x1414a9741: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4302;

    // 0x1414a9774: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0xd3;
    *(uint8_t*)0x7fff001fed5e = 0x77;
    *(uint8_t*)0x7fff001fed5d = 0x2c;
    *(uint8_t*)0x7fff001fed5c = 0xe4;
    *(uint8_t*)0x7fff001fed5b = 0x26;
    *(uint8_t*)0x7fff001fed5a = 0x3f;
    *(uint8_t*)0x7fff001fed59 = 0xec;
    *(uint64_t*)0x7fff001fed58 = v4373;

    // 0x1414a982b: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4586;

    // 0x1414a9878: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xd185adfe1b8bd44;

    // 0x1414a9972: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4738;

    // 0x1414a998d: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3318;

    // 0x1414a99c6: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414a9a03: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0xfd;
    *(uint8_t*)0x7fff001fee1e = 0xf3;
    *(uint8_t*)0x7fff001fee1d = 0x9b;
    *(uint8_t*)0x7fff001fee1c = 0x4e;
    *(uint8_t*)0x7fff001fee1b = 0xf7;
    *(uint8_t*)0x7fff001fee1a = 0x78;
    *(uint8_t*)0x7fff001fee19 = 0xf7;
    *(uint64_t*)0x7fff001fee18 = v5161;

    // 0x1414a9a44: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x9;
    *(uint8_t*)0x7fff001fedc6 = 0x48;
    *(uint8_t*)0x7fff001fedc5 = 0x29;
    *(uint8_t*)0x7fff001fedc4 = 0xc2;
    *(uint8_t*)0x7fff001fedc3 = 0x46;
    *(uint8_t*)0x7fff001fedc2 = 0x56;
    *(uint8_t*)0x7fff001fedc1 = 0x54;
    *(uint64_t*)0x7fff001fedc0 = v5269;

    // 0x1414a9a7a: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5332;

    // 0x1414a9a92: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5382;

    // 0x1414a9aa0: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5402;

    // 0x1414a9aaa: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5426;

    // 0x1414a9b0c: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5143;

    // 0x1414a9b47: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5600;

    // 0x1414a9b56: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5629;

    // 0x1414a9b5d: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5642;

    // 0x1414a9bad: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x60;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x4;
    *(uint64_t*)0x7fff001fee10 = v5721;

    // 0x1414a9bdf: cmp ebx, esi
    *(bytes<0>*)<sym> = 0xfffffc00;

    // 0x1414a9be7: cmp r15d, esi
    *(bytes<0>*)<sym> = 0xfffffc00;

    // 0x1414a9c09: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5887;

    // 0x1414a9c11: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5905;

    // 0x1414a9c1d: cmp r9d, esi
    *(bytes<0>*)<sym> = 0xffd00000;

    // 0x1414a9c3b: mov qword ptr [r9 + r13], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v5953;

    // 0x1414a9c44: test eax, 0x1ffffff
    *(bytes<0>*)<sym> = 0x300000;

    // 0x1414a9c55: cmp edx, esi
    *(bytes<0>*)<sym> = 0xffd00000;

    // 0x1414a9c62: mov qword ptr [rcx], r12
    *(uint8_t*)0x7fff001fee47 = 0x9;
    *(uint8_t*)0x7fff001fee46 = 0x48;
    *(uint8_t*)0x7fff001fee45 = 0x29;
    *(uint8_t*)0x7fff001fee44 = 0xc2;
    *(uint8_t*)0x7fff001fee43 = 0x46;
    *(uint8_t*)0x7fff001fee42 = 0x56;
    *(uint8_t*)0x7fff001fee41 = 0x54;
    *(uint64_t*)0x7fff001fee40 = v6021;

    // 0x1414a9c69: mov qword ptr [rcx + 8], rdx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v6034;

    // 0x1414a9c6d: mov qword ptr [rcx + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t171;
    *(uint8_t*)0x7fff001fee76 = t172;
    *(uint8_t*)0x7fff001fee75 = t173;
    *(uint8_t*)0x7fff001fee74 = t174;
    *(uint8_t*)0x7fff001fee73 = t175;
    *(uint8_t*)0x7fff001fee72 = t176;
    *(uint8_t*)0x7fff001fee71 = t177;
    *(uint64_t*)0x7fff001fee70 = v5557;

    // 0x1414a9c75: mov qword ptr [rcx + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v6058;

    // 0x1414a9c79: mov qword ptr [rcx + 0x88], r14
    *(uint8_t*)0x7fff001feecf = t178;
    *(uint8_t*)0x7fff001feece = t179;
    *(uint8_t*)0x7fff001feecd = t180;
    *(uint8_t*)0x7fff001feecc = t181;
    *(uint8_t*)0x7fff001feecb = t182;
    *(uint8_t*)0x7fff001feeca = t183;
    *(uint8_t*)0x7fff001feec9 = t184;
    *(uint64_t*)0x7fff001feec8 = v5688;

    // 0x1414a9c8e: test r10d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x1d00000;

    // 0x1414a9cd4: mov edx, eax
    *(bytes<0>*)<sym> = t185;

    // 0x1414a9d15: mov qword ptr [r14 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v6272;

    // 0x1414a9d5e: mov qword ptr [r14 + 0x100], rdi
    *(uint8_t*)0x7fff001fef47 = t186;
    *(uint8_t*)0x7fff001fef46 = t187;
    *(uint8_t*)0x7fff001fef45 = t188;
    *(uint8_t*)0x7fff001fef44 = t189;
    *(uint8_t*)0x7fff001fef43 = t190;
    *(uint8_t*)0x7fff001fef42 = t191;
    *(uint8_t*)0x7fff001fef41 = t192;
    *(uint64_t*)0x7fff001fef40 = v6301;

    // 0x1414a9df3: mov qword ptr [r14 + 0x108], rdx
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v6502;

    // 0x1414a9e4b: mov qword ptr [r14 + 0x128], rdi
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v6580;

    // 0x1414a9e6b: mov qword ptr [r14 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6615;

    // 0x1414a9ec3: mov qword ptr [r14 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v6712;

    // 0x14048a290: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0xa2;
    *(uint64_t*)0x7fff001fee38 = 0x14048a295;

    // 0x14048a29d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0xa2;
    *(uint64_t*)0x7fff001feff8 = 0x14048a2a1;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t193;
    *(uint8_t*)0x7fff001feff6 = t194;
    *(uint8_t*)0x7fff001feff5 = t195;
    *(uint8_t*)0x7fff001feff4 = t196;
    *(uint8_t*)0x7fff001feff3 = t197;
    *(uint8_t*)0x7fff001feff2 = t198;
    *(uint8_t*)0x7fff001feff1 = t199;
    *(uint64_t*)0x7fff001feff0 = v6953;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t200;
    *(uint8_t*)0x7fff001fefee = t201;
    *(uint8_t*)0x7fff001fefed = t202;
    *(uint8_t*)0x7fff001fefec = t203;
    *(uint8_t*)0x7fff001fefeb = t204;
    *(uint8_t*)0x7fff001fefea = t205;
    *(uint8_t*)0x7fff001fefe9 = t206;
    *(uint64_t*)0x7fff001fefe8 = v6961;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t207;
    *(uint8_t*)0x7fff001fefe6 = t208;
    *(uint8_t*)0x7fff001fefe5 = t209;
    *(uint8_t*)0x7fff001fefe4 = t210;
    *(uint8_t*)0x7fff001fefe3 = t211;
    *(uint8_t*)0x7fff001fefe2 = t212;
    *(uint8_t*)0x7fff001fefe1 = t213;
    *(uint64_t*)0x7fff001fefe0 = v6993;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t214;
    *(uint8_t*)0x7fff001fefde = t215;
    *(uint8_t*)0x7fff001fefdd = t216;
    *(uint8_t*)0x7fff001fefdc = t217;
    *(uint8_t*)0x7fff001fefdb = t218;
    *(uint8_t*)0x7fff001fefda = t219;
    *(uint8_t*)0x7fff001fefd9 = t220;
    *(uint64_t*)0x7fff001fefd8 = v6991;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd25e16: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
