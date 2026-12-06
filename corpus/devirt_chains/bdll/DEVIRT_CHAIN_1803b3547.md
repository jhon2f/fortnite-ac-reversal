# Devirtualized pseudocode — chain bdll_1803b3547

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803b3547` |
| seed | `0x8f365906808e726b` |
| insns_emulated | `903` |
| expected_insns | `809` |
| halt_reason | `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18000fc0a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 804 |
| raw mem_writes | 1054 |
| stmts after lifting | 1858 |
| constant-only writes before fold | 1259 |
| constant-only writes after fold  | 1259 |
| byte-stores coalesced | 101 |
| stmts killed by DCE | 624 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.04 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0xa8cdd738dcfde395
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18000fc0a
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2247), 0x1)
    t2 = (v5379 - v5381)
    t3 = -(v5381)
    t4 = (v5951 * v3450)
    t5 = concat(extract<63:8>(v6348), 0x0)
    t6 = concat(extract<63:8>(v6348), 0x1)
    t7 = (v6940 * v6938)
    t8 = (v6946 >> 0x20)
    t9 = (v6955 >> 0x3c)
   t10 = (v6948 >> (zext<64>(extract<7:0>(v6957)) & 0x3f))
   t11 = (v6964 ^ v6942)
   t12 = (v6971 * v6938)
   t13 = (v6978 ^ v6826)
   t14 = (v6989 * v6982)
   t15 = (v6995 ^ v6991)
   t16 = (v7004 * v6982)
   t17 = (v7010 ^ v7006)
   t18 = (v7019 * v6982)
   t19 = (v7025 ^ v7021)
   t20 = extract<63:56>(v2059)
   t21 = extract<55:48>(v2059)
   t22 = extract<47:40>(v2059)
   t23 = extract<39:32>(v2059)
   t24 = extract<31:24>(v2059)
   t25 = extract<23:16>(v2059)
   t26 = extract<15:8>(v2059)
   t27 = extract<63:56>(v2050)
   t28 = extract<55:48>(v2050)
   t29 = extract<47:40>(v2050)
   t30 = extract<39:32>(v2050)
   t31 = extract<31:24>(v2050)
   t32 = extract<23:16>(v2050)
   t33 = extract<15:8>(v2050)
   t34 = extract<63:56>(v2056)
   t35 = extract<55:48>(v2056)
   t36 = extract<47:40>(v2056)
   t37 = extract<39:32>(v2056)
   t38 = extract<31:24>(v2056)
   t39 = extract<23:16>(v2056)
   t40 = extract<15:8>(v2056)
   t41 = extract<63:56>(v2048)
   t42 = extract<55:48>(v2048)
   t43 = extract<47:40>(v2048)
   t44 = extract<39:32>(v2048)
   t45 = extract<31:24>(v2048)
   t46 = extract<23:16>(v2048)
   t47 = extract<15:8>(v2048)
   t48 = extract<63:56>(v2049)
   t49 = extract<55:48>(v2049)
   t50 = extract<47:40>(v2049)
   t51 = extract<39:32>(v2049)
   t52 = extract<31:24>(v2049)
   t53 = extract<23:16>(v2049)
   t54 = extract<15:8>(v2049)
   t55 = extract<63:56>(v2055)
   t56 = extract<55:48>(v2055)
   t57 = extract<47:40>(v2055)
   t58 = extract<39:32>(v2055)
   t59 = extract<31:24>(v2055)
   t60 = extract<23:16>(v2055)
   t61 = extract<15:8>(v2055)
   t62 = extract<63:56>(v2054)
   t63 = extract<55:48>(v2054)
   t64 = extract<47:40>(v2054)
   t65 = extract<39:32>(v2054)
   t66 = extract<31:24>(v2054)
   t67 = extract<23:16>(v2054)
   t68 = extract<15:8>(v2054)
   t69 = extract<63:56>(v2051)
   t70 = extract<55:48>(v2051)
   t71 = extract<47:40>(v2051)
   t72 = extract<39:32>(v2051)
   t73 = extract<31:24>(v2051)
   t74 = extract<23:16>(v2051)
   t75 = extract<15:8>(v2051)
   t76 = extract<63:56>(v2247)
   t77 = extract<55:48>(v2247)
   t78 = extract<47:40>(v2247)
   t79 = extract<39:32>(v2247)
   t80 = extract<31:24>(v2247)
   t81 = extract<23:16>(v2247)
   t82 = extract<15:8>(v2247)
   t83 = extract<63:56>(v2058)
   t84 = extract<55:48>(v2058)
   t85 = extract<47:40>(v2058)
   t86 = extract<39:32>(v2058)
   t87 = extract<31:24>(v2058)
   t88 = extract<23:16>(v2058)
   t89 = extract<15:8>(v2058)
   t90 = extract<63:56>(v2053)
   t91 = extract<55:48>(v2053)
   t92 = extract<47:40>(v2053)
   t93 = extract<39:32>(v2053)
   t94 = extract<31:24>(v2053)
   t95 = extract<23:16>(v2053)
   t96 = extract<15:8>(v2053)
   t97 = extract<63:56>(v2057)
   t98 = extract<55:48>(v2057)
   t99 = extract<47:40>(v2057)
  t100 = extract<39:32>(v2057)
  t101 = extract<31:24>(v2057)
  t102 = extract<23:16>(v2057)
  t103 = extract<15:8>(v2057)
  t104 = extract<63:56>(v3396)
  t105 = extract<55:48>(v3396)
  t106 = extract<47:40>(v3396)
  t107 = extract<39:32>(v3396)
  t108 = extract<31:24>(v3396)
  t109 = extract<23:16>(v3396)
  t110 = extract<15:8>(v3396)
  t111 = extract<63:56>(v3424)
  t112 = extract<55:48>(v3424)
  t113 = extract<47:40>(v3424)
  t114 = extract<39:32>(v3424)
  t115 = extract<31:24>(v3424)
  t116 = extract<23:16>(v3424)
  t117 = extract<15:8>(v3424)
  t118 = extract<63:56>(v3437)
  t119 = extract<55:48>(v3437)
  t120 = extract<47:40>(v3437)
  t121 = extract<39:32>(v3437)
  t122 = extract<31:24>(v3437)
  t123 = extract<23:16>(v3437)
  t124 = extract<15:8>(v3437)
  t125 = extract<63:56>(v3450)
  t126 = extract<55:48>(v3450)
  t127 = extract<47:40>(v3450)
  t128 = extract<39:32>(v3450)
  t129 = extract<31:24>(v3450)
  t130 = extract<23:16>(v3450)
  t131 = extract<15:8>(v3450)
  t132 = extract<63:56>(v3463)
  t133 = extract<55:48>(v3463)
  t134 = extract<47:40>(v3463)
  t135 = extract<39:32>(v3463)
  t136 = extract<31:24>(v3463)
  t137 = extract<23:16>(v3463)
  t138 = extract<15:8>(v3463)
  t139 = extract<63:56>(v3476)
  t140 = extract<55:48>(v3476)
  t141 = extract<47:40>(v3476)
  t142 = extract<39:32>(v3476)
  t143 = extract<31:24>(v3476)
  t144 = extract<23:16>(v3476)
  t145 = extract<15:8>(v3476)
  t146 = extract<63:56>(v3502)
  t147 = extract<55:48>(v3502)
  t148 = extract<47:40>(v3502)
  t149 = extract<39:32>(v3502)
  t150 = extract<31:24>(v3502)
  t151 = extract<23:16>(v3502)
  t152 = extract<15:8>(v3502)
  t153 = extract<63:56>(v5518)
  t154 = extract<55:48>(v5518)
  t155 = extract<47:40>(v5518)
  t156 = extract<39:32>(v5518)
  t157 = extract<31:24>(v5518)
  t158 = extract<23:16>(v5518)
  t159 = extract<15:8>(v5518)
  t160 = extract<63:56>(v6302)
  t161 = extract<55:48>(v6302)
  t162 = extract<47:40>(v6302)
  t163 = extract<39:32>(v6302)
  t164 = extract<31:24>(v6302)
  t165 = extract<23:16>(v6302)
  t166 = extract<15:8>(v6302)
  t167 = extract<63:56>(v6348)
  t168 = extract<55:48>(v6348)
  t169 = extract<47:40>(v6348)
  t170 = extract<39:32>(v6348)
  t171 = extract<31:24>(v6348)
  t172 = extract<23:16>(v6348)
  t173 = extract<15:8>(v6348)
  t174 = extract<63:56>(v6403)
  t175 = extract<55:48>(v6403)
  t176 = extract<47:40>(v6403)
  t177 = extract<39:32>(v6403)
  t178 = extract<31:24>(v6403)
  t179 = extract<23:16>(v6403)
  t180 = extract<15:8>(v6403)
  t181 = extract<63:56>(v6862)
  t182 = extract<55:48>(v6862)
  t183 = extract<47:40>(v6862)
  t184 = extract<39:32>(v6862)
  t185 = extract<31:24>(v6862)
  t186 = extract<23:16>(v6862)
  t187 = extract<15:8>(v6862)
  t188 = extract<63:56>(v6820)
  t189 = extract<55:48>(v6820)
  t190 = extract<47:40>(v6820)
  t191 = extract<39:32>(v6820)
  t192 = extract<31:24>(v6820)
  t193 = extract<23:16>(v6820)
  t194 = extract<15:8>(v6820)
  t195 = extract<63:56>(v6854)
  t196 = extract<55:48>(v6854)
  t197 = extract<47:40>(v6854)
  t198 = extract<39:32>(v6854)
  t199 = extract<31:24>(v6854)
  t200 = extract<23:16>(v6854)
  t201 = extract<15:8>(v6854)
  t202 = (v7012 & v6997)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180bd9524: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180aceb5d: mov rbp, rsp
    rbp = v2770;

    // 0x180aceb67: mov r11, qword ptr [r12 + 0x50]
    r11 = v2234;

    // 0x180aceb6c: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x180aceba4: mov r10, rcx
    r10 = v2836;

    // 0x180acebab: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2398;

    // 0x180acebb3: mov rax, rdi
    rax = v2851;

    // 0x180acebee: setb bl
    rbx = t1;

    // 0x180acec05: mov r15, r10
    r15 = v2942;

    // 0x180acec16: mov r9, rdx
    r9 = v2959;

    // 0x180acec1c: sub r9, rcx
    r9 = v2969;

    // 0x180acec2c: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x180acec37: add rsi, rcx
    rsi = v2997;

    // 0x180acec44: mov r14, rax
    r14 = v2995;

    // 0x180acec47: xor r14, r11
    r14 = v3013;

    // 0x180acec4e: mov rcx, r14
    rcx = v3024;

    // 0x180acec55: mov r9, r14
    r9 = v3024;

    // 0x180acec63: mov r13, r15
    r13 = v2944;

    // 0x180acec6a: add rsi, r10
    rsi = v3005;

    // 0x180acec7e: mov r14, rax
    r14 = v2995;

    // 0x180acec81: xor r14, r10
    r14 = v3089;

    // 0x180acec88: mov rcx, r14
    rcx = v3100;

    // 0x180acec8f: mov r11, r14
    r11 = v3100;

    // 0x180acecad: mov r14, rax
    r14 = v2995;

    // 0x180acecb0: xor r14, r10
    r14 = v3147;

    // 0x180acecb7: mov rcx, r14
    rcx = v3158;

    // 0x180acecbe: mov r15, r14
    r15 = v3158;

    // 0x180aced01: mov r14, rax
    r14 = v2995;

    // 0x180aced08: xor r14, r10
    r14 = v3243;

    // 0x180aced0f: mov rcx, r14
    rcx = v3265;

    // 0x180aced16: mov r15, r14
    r15 = v3265;

    // 0x180aced5b: or rcx, r10
    rcx = v3366;

    // 0x180aced68: imul r9, rcx
    r9 = v3380;

    // 0x180aced79: imul rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x180aced89: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x180aced94: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x180aced9d: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x180aceda6: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x180acedaf: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x180acedbe: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x180aceddc: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x180acee10: mov rcx, rbx
    rcx = v3521;

    // 0x180acee2d: mov r10, rsi
    r10 = v3517;

    // 0x180acee30: mov r13, rsi
    r13 = v3517;

    // 0x180acee33: xor r10, r14
    r10 = v3558;

    // 0x180acee3a: mov rcx, r10
    rcx = v3571;

    // 0x180acee41: mov rsi, r10
    rsi = v3571;

    // 0x180acee5f: mov r12, r13
    r12 = v3562;

    // 0x180acee62: xor r12, r15
    r12 = v3607;

    // 0x180acee69: mov rcx, r12
    rcx = v3629;

    // 0x180acee70: mov r10, r12
    r10 = v3629;

    // 0x180acee92: mov r15, r13
    r15 = v3562;

    // 0x180acee99: xor r15, r14
    r15 = v3680;

    // 0x180aceea0: mov rcx, r15
    rcx = v3702;

    // 0x180aceea7: mov r12, r15
    r12 = v3702;

    // 0x180aceee5: or r15, rcx
    r15 = v3733;

    // 0x180aceefd: mov r12, r13
    r12 = v3562;

    // 0x180acef00: xor r12, r15
    r12 = v3803;

    // 0x180acef07: mov rcx, r12
    rcx = v3814;

    // 0x180acef0e: mov r13, r12
    r13 = v3814;

    // 0x180acef40: mov rax, qword ptr [rbp - 0x20]
    rax = v2855;

    // 0x180acef57: imul r9, r12
    r9 = v3550;

    // 0x180acef5e: mov r15, qword ptr [rbp - 0x18]
    r15 = v2836;

    // 0x180acef66: mov rdi, rdx
    rdi = v2959;

    // 0x180acef6c: sub rdi, rcx
    rdi = v3945;

    // 0x180acef7c: mov r14, qword ptr [rbp - 0x80]
    r14 = v2792;

    // 0x180acef83: add rsi, rcx
    rsi = v3973;

    // 0x180acef86: mov r13, qword ptr [rbp - 0x10]
    r13 = v2944;

    // 0x180acef8e: add rsi, r9
    rsi = v3981;

    // 0x180acefd2: imul rdi, r12
    rdi = v4033;

    // 0x180acefe0: sub rdx, r9
    rdx = v4092;

    // 0x180aceff3: add r11, r9
    r11 = v4118;

    // 0x180aceffa: add r11, rcx
    r11 = v4126;

    // 0x180acf007: mov r13, qword ptr [rbp - 0x68]
    r13 = v2995;

    // 0x180acf00b: mov r9, r13
    r9 = v4148;

    // 0x180acf00e: xor r9, rdi
    r9 = v4146;

    // 0x180acf015: mov rcx, r9
    rcx = v4159;

    // 0x180acf01c: mov r15, r9
    r15 = v4159;

    // 0x180acf030: mov r14, r13
    r14 = v4148;

    // 0x180acf033: xor r14, rbx
    r14 = v4188;

    // 0x180acf03a: mov rcx, r14
    rcx = v4199;

    // 0x180acf041: mov rdx, r14
    rdx = v4199;

    // 0x180acf063: mov rbx, r13
    rbx = v4148;

    // 0x180acf066: xor rbx, r9
    rbx = v4250;

    // 0x180acf06d: mov rcx, rbx
    rcx = v4261;

    // 0x180acf074: mov rdi, rbx
    rdi = v4261;

    // 0x180acf092: mov rbx, r13
    rbx = v4148;

    // 0x180acf095: xor rbx, r9
    rbx = v4308;

    // 0x180acf09c: mov rcx, rbx
    rcx = v4319;

    // 0x180acf0a3: mov r14, rbx
    r14 = v4319;

    // 0x180acf0fa: mov r14, r13
    r14 = v4148;

    // 0x180acf0fd: xor r14, r9
    r14 = v4428;

    // 0x180acf104: mov rcx, r14
    rcx = v4439;

    // 0x180acf10b: mov r15, r14
    r15 = v4439;

    // 0x180acf14b: mov r8, rax
    r8 = v4515;

    // 0x180acf15c: mov rbx, qword ptr [rbp - 0x60]
    rbx = v3562;

    // 0x180acf160: mov rsi, rbx
    rsi = v4537;

    // 0x180acf163: xor rsi, rdx
    rsi = v4535;

    // 0x180acf16a: mov rcx, rsi
    rcx = v4548;

    // 0x180acf171: mov rax, rsi
    rax = v4548;

    // 0x180acf185: mov rsi, rax
    rsi = v4588;

    // 0x180acf193: mov r15, qword ptr [rbp - 0x28]
    r15 = v2794;

    // 0x180acf19a: mov r8, qword ptr [rbp - 0x18]
    r8 = v2836;

    // 0x180acf1af: sub r10, rdi
    r10 = v4636;

    // 0x180acf1b6: add r10, rdi
    r10 = v4608;

    // 0x180acf1b9: sub rsi, r10
    rsi = v4595;

    // 0x180acf1c6: mov r9, rbx
    r9 = v4537;

    // 0x180acf1c9: mov rax, rbx
    rax = v4537;

    // 0x180acf1cc: xor r9, rdi
    r9 = v4666;

    // 0x180acf1d3: mov rcx, r9
    rcx = v4679;

    // 0x180acf1da: mov rbx, r9
    rbx = v4679;

    // 0x180acf202: mov r9, rax
    r9 = v4670;

    // 0x180acf205: xor r9, rdi
    r9 = v4729;

    // 0x180acf20c: mov rcx, r9
    rcx = v4740;

    // 0x180acf213: mov rsi, r9
    rsi = v4740;

    // 0x180acf21a: shr rsi, cl
    rsi = v4755;

    // 0x180acf231: mov r9, rax
    r9 = v4670;

    // 0x180acf234: xor r9, rdi
    r9 = v4787;

    // 0x180acf23b: mov rcx, r9
    rcx = v4798;

    // 0x180acf242: mov r14, r9
    r14 = v4798;

    // 0x180acf29a: mov r12, rax
    r12 = v4670;

    // 0x180acf29d: mov r9, rax
    r9 = v4670;

    // 0x180acf2a0: xor r9, rdi
    r9 = v4916;

    // 0x180acf2a7: mov rcx, r9
    rcx = v4929;

    // 0x180acf2ae: mov r14, r9
    r14 = v4929;

    // 0x180acf2f6: mov r8, rcx
    r8 = v5024;

    // 0x180acf303: mov rsi, r12
    rsi = v4918;

    // 0x180acf306: xor rsi, rax
    rsi = v5033;

    // 0x180acf30d: mov rcx, rsi
    rcx = v5044;

    // 0x180acf314: mov rdi, rsi
    rdi = v5044;

    // 0x180acf328: add rdx, r10
    rdx = v4650;

    // 0x180acf32b: sub rdi, rdx
    rdi = v5084;

    // 0x180acf33f: mov r10, r8
    r10 = v5031;

    // 0x180acf349: add rax, rdx
    rax = v5091;

    // 0x180acf350: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2944;

    // 0x180acf365: mov rdi, r13
    rdi = v4148;

    // 0x180acf368: xor rdi, rsi
    rdi = v5157;

    // 0x180acf36f: mov rcx, rdi
    rcx = v5168;

    // 0x180acf376: mov rdx, rdi
    rdx = v5168;

    // 0x180acf38a: sub rcx, rax
    rcx = v5197;

    // 0x180acf3a2: sub r9, rax
    r9 = v5222;

    // 0x180acf3a5: sub r9, rcx
    r9 = v5224;

    // 0x180acf3b3: mov rsi, rbx
    rsi = v5146;

    // 0x180acf3c1: mov r11, rsi
    r11 = v5267;

    // 0x180acf3c8: sub rdx, rax
    rdx = v5251;

    // 0x180acf3cb: sub rdx, rcx
    rdx = v5286;

    // 0x180acf3ce: sub rdx, r9
    rdx = v5294;

    // 0x180acf3de: add rax, qword ptr [rbp - 0x88]
    rax = v3411;

    // 0x180acf3e5: add rax, rcx
    rax = v5320;

    // 0x180acf3e8: add rax, r9
    rax = v5328;

    // 0x180acf3f8: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3335;

    // 0x180acf400: add rcx, rsi
    rcx = v5346;

    // 0x180acf407: mov rax, qword ptr [rbp - 0x40]
    rax = v3437;

    // 0x180acf40b: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3424;

    // 0x180acf40f: sub rax, rsi
    rax = t2;

    // 0x180acf412: mov r8, qword ptr [rbp - 0x58]
    r8 = v4515;

    // 0x180acf416: mov rcx, r8
    rcx = v5391;

    // 0x180acf41d: mov r9, rax
    r9 = v5383;

    // 0x180acf420: mov rdx, r12
    rdx = v4918;

    // 0x180acf423: sub rdx, rsi
    rdx = t3;

    // 0x180acf426: lea rax, [rcx + rsi]
    rax = v5381;

    // 0x180acf42a: sub rdx, rcx
    rdx = v5403;

    // 0x180acf42d: sub r9, rcx
    r9 = v5399;

    // 0x180acf435: add rax, rdx
    rax = v5411;

    // 0x180acf438: sub r9, rdx
    r9 = v5421;

    // 0x180acf43b: or r15, r11
    r15 = v5273;

    // 0x180acf43e: mov rcx, rdi
    rcx = v5354;

    // 0x180acf441: or rcx, r15
    rcx = v5449;

    // 0x180acf448: or r10, qword ptr [rbp - 0x20]
    r10 = v4885;

    // 0x180acf453: mov rdx, r10
    rdx = v5476;

    // 0x180acf456: or rdx, rcx
    rdx = v5458;

    // 0x180acf461: add r9, rax
    r9 = v5433;

    // 0x180acf468: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3450;

    // 0x180acf46c: sub rsi, r12
    rsi = v5537;

    // 0x180acf46f: mov r12, r8
    r12 = v5391;

    // 0x180acf47c: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4960;

    // 0x180acf4a3: mov rax, rcx
    rax = v5555;

    // 0x180acf4aa: mov rdi, rcx
    rdi = v5555;

    // 0x180acf4ee: mov r14, rcx
    r14 = v5555;

    // 0x180acf4f1: mov r11, rcx
    r11 = v5555;

    // 0x180acf55a: mov r11, qword ptr [rbp - 0x60]
    r11 = v3562;

    // 0x180acf562: sub rdx, rcx
    rdx = v5887;

    // 0x180acf568: mov r10, qword ptr [rbp - 0x70]
    r10 = v4618;

    // 0x180acf570: add r12, rdx
    r12 = v5931;

    // 0x180acf573: sub rsi, r12
    rsi = v5539;

    // 0x180acf580: imul rax, qword ptr [rbp - 0x78]
    rax = t4;

    // 0x180acf585: mov rdi, rsi
    rdi = v5943;

    // 0x180acf588: mov rbx, qword ptr [rbp - 0x90]
    rbx = v5476;

    // 0x180acf593: sub rax, rcx
    rax = v5953;

    // 0x180acf596: sub rax, rdi
    rax = v5965;

    // 0x180acf599: sub rax, rdx
    rax = v5973;

    // 0x180acf59c: mov r14, qword ptr [rbp - 0x98]
    r14 = v5155;

    // 0x180acf5a7: mov r9, qword ptr [rbp - 0x48]
    r9 = v3335;

    // 0x180acf5ab: mov r8, r9
    r8 = v5995;

    // 0x180acf5ae: or r8, qword ptr [rbp - 0x10]
    r8 = v5267;

    // 0x180acf5b2: sub rsi, rdi
    rsi = v5943;

    // 0x180acf5b5: sub rsi, rax
    rsi = v6006;

    // 0x180acf5bc: add rdx, rcx
    rdx = v5911;

    // 0x180acf5bf: add rdx, rdi
    rdx = v5961;

    // 0x180acf5c2: add rdx, rax
    rdx = v5991;

    // 0x180acf5c5: add rdx, rsi
    rdx = v6022;

    // 0x180acf5c8: or r15, r10
    r15 = v5929;

    // 0x180acf5cb: or r15, r9
    r15 = v5995;

    // 0x180acf5ce: or r15, rbx
    r15 = v5959;

    // 0x180acf5d1: mov r8, qword ptr [rbp - 0xe0]
    r8 = v3463;

    // 0x180acf5d8: mov rsi, qword ptr [rbp - 0x50]
    rsi = v4960;

    // 0x180acf5dc: sub r8, rsi
    r8 = v6079;

    // 0x180acf5df: mov r13, qword ptr [rbp - 0x58]
    r13 = v4515;

    // 0x180acf5e3: mov rax, r13
    rax = v6091;

    // 0x180acf5ea: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v3489;

    // 0x180acf5f1: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4498;

    // 0x180acf5f8: sub rdi, rcx
    rdi = v6099;

    // 0x180acf5ff: add rdi, rcx
    rdi = v6101;

    // 0x180acf602: sub rcx, rsi
    rcx = v6101;

    // 0x180acf605: add rsi, rax
    rsi = v6095;

    // 0x180acf608: sub rcx, rax
    rcx = v6123;

    // 0x180acf60b: sub r8, rax
    r8 = v6083;

    // 0x180acf612: add rsi, rcx
    rsi = v6155;

    // 0x180acf615: mov rax, r8
    rax = v6147;

    // 0x180acf618: sub rax, rcx
    rax = v6167;

    // 0x180acf620: add rax, rsi
    rax = v6159;

    // 0x180acf623: mov r8, rax
    r8 = v6181;

    // 0x180acf629: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3476;

    // 0x180acf630: sub rcx, rax
    rcx = v6193;

    // 0x180acf637: add rcx, rax
    rcx = v6191;

    // 0x180acf63a: mov r9, rcx
    r9 = v6207;

    // 0x180acf63d: mov rax, qword ptr [rbp - 0x18]
    rax = v5000;

    // 0x180acf64d: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3502;

    // 0x180acf654: mov r15, r11
    r15 = v5909;

    // 0x180acf657: sub rsi, r11
    rsi = v6230;

    // 0x180acf673: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3870;

    // 0x180acf67a: or rcx, qword ptr [rbp - 0xd8]
    rcx = v3783;

    // 0x180acf681: mov r12, qword ptr [rbp - 0xf0]
    r12 = v2673;

    // 0x180acf688: mov r11, qword ptr [rbp - 0x30]
    r11 = v5360;

    // 0x180acf690: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5518;

    // 0x180acf6ae: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3396;

    // 0x180acf6c5: setne cl
    rcx = t5;

    // 0x180acf6c8: or cl, bl
    rcx = t6;

    // 0x180acf6d2: or rax, qword ptr [rbp - 0x38]
    rax = v6385;

    // 0x180acf6d6: imul rax, rsi
    rax = v6234;

    // 0x180acf6da: add rax, r15
    rax = v6399;

    // 0x180acf6e5: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4384;

    // 0x180acf6ec: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v4588;

    // 0x180acf703: mov r8, qword ptr [rbp - 0x20]
    r8 = v4885;

    // 0x180acf70b: add rax, rcx
    rax = v6422;

    // 0x180acf71f: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3411;

    // 0x180acf726: lea rdx, [rcx + rdi]
    rdx = v6472;

    // 0x180acf73d: add rax, rcx
    rax = v6494;

    // 0x180acf74d: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5267;

    // 0x180acf755: add rcx, rsi
    rcx = v6512;

    // 0x180acf7bf: lea rdx, [rsi + rcx]
    rdx = v6604;

    // 0x180acf7c7: sub rsi, rdx
    rsi = v6600;

    // 0x180acf7d4: add rdi, rsi
    rdi = v6620;

    // 0x180acf7db: sub rsi, rdi
    rsi = v6612;

    // 0x180acf7de: add rcx, rsi
    rcx = v6604;

    // 0x180acf7e9: sub rsi, rcx
    rsi = v6634;

    // 0x180acf7f6: add r8, rsi
    r8 = v6662;

    // 0x180acf7fd: sub rsi, r8
    rsi = v6654;

    // 0x180acf80a: add r9, rsi
    r9 = v6684;

    // 0x180acf811: sub rsi, r9
    rsi = v6676;

    // 0x180acf81e: add r10, rsi
    r10 = v6706;

    // 0x180acf826: add rax, qword ptr [rbp - 0x80]
    rax = v2792;

    // 0x180acf82a: add rax, rdx
    rax = v6720;

    // 0x180acf82d: add rax, rdi
    rax = v6728;

    // 0x180acf830: add rax, rcx
    rax = v6736;

    // 0x180acf833: add rax, r8
    rax = v6744;

    // 0x180acf836: add rax, r9
    rax = v6752;

    // 0x180acf839: add rax, r10
    rax = v6760;

    // 0x180acf853: pop rbp
    rbp = v2057;

    // 0x1803ed7fe: mov rsp, r12
    rsp = v6287;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6302;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6050;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6189;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6215;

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
    rbx = v6348;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v6115;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v6403;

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
    rax = v2411;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18000fb78: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18000fb79: mov r11, rdx
    r11 = v6836;

    // 0x18000fb7c: mov r9, rcx
    r9 = v6834;

    // 0x18000fb89: mov rdx, r8
    rdx = v6826;

    // 0x18000fb8c: imul rdx, rax
    rdx = t7;

    // 0x18000fb90: mov r10, rdx
    r10 = v6942;

    // 0x18000fb93: shr r10, 0x20
    r10 = t8;

    // 0x18000fb97: mov rcx, rdx
    rcx = v6942;

    // 0x18000fb9a: shr rcx, 0x3c
    rcx = t9;

    // 0x18000fb9e: shr r10, cl
    r10 = t10;

    // 0x18000fba1: xor r10, rdx
    r10 = t11;

    // 0x18000fba4: imul r10, rax
    r10 = t12;

    // 0x18000fba8: xor r10, r8
    r10 = t13;

    // 0x18000fbb5: imul rax, r10
    rax = t14;

    // 0x18000fbc3: xor rcx, rax
    rcx = t15;

    // 0x18000fbd0: imul rax, r10
    rax = t16;

    // 0x18000fbde: xor r8, rax
    r8 = t17;

    // 0x18000fbeb: imul rax, r10
    rax = t18;

    // 0x18000fbf9: xor rsi, rax
    rsi = t19;

    // 0x18000fbfc: mov r10, rcx
    r10 = v6997;

    // 0x18000fc04: mov rax, r10
    rax = v7034;

    // 0x18000fc0a: div r11
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t20;
    *(uint8_t*)0x7fff001fee4e = t21;
    *(uint8_t*)0x7fff001fee4d = t22;
    *(uint8_t*)0x7fff001fee4c = t23;
    *(uint8_t*)0x7fff001fee4b = t24;
    *(uint8_t*)0x7fff001fee4a = t25;
    *(uint8_t*)0x7fff001fee49 = t26;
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
    *(uint8_t*)0x7fff001fee7f = t27;
    *(uint8_t*)0x7fff001fee7e = t28;
    *(uint8_t*)0x7fff001fee7d = t29;
    *(uint8_t*)0x7fff001fee7c = t30;
    *(uint8_t*)0x7fff001fee7b = t31;
    *(uint8_t*)0x7fff001fee7a = t32;
    *(uint8_t*)0x7fff001fee79 = t33;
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
    *(uint8_t*)0x7fff001fee27 = t34;
    *(uint8_t*)0x7fff001fee26 = t35;
    *(uint8_t*)0x7fff001fee25 = t36;
    *(uint8_t*)0x7fff001fee24 = t37;
    *(uint8_t*)0x7fff001fee23 = t38;
    *(uint8_t*)0x7fff001fee22 = t39;
    *(uint8_t*)0x7fff001fee21 = t40;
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
    *(uint8_t*)0x7fff001feebf = t41;
    *(uint8_t*)0x7fff001feebe = t42;
    *(uint8_t*)0x7fff001feebd = t43;
    *(uint8_t*)0x7fff001feebc = t44;
    *(uint8_t*)0x7fff001feebb = t45;
    *(uint8_t*)0x7fff001feeba = t46;
    *(uint8_t*)0x7fff001feeb9 = t47;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t48;
    *(uint8_t*)0x7fff001feec6 = t49;
    *(uint8_t*)0x7fff001feec5 = t50;
    *(uint8_t*)0x7fff001feec4 = t51;
    *(uint8_t*)0x7fff001feec3 = t52;
    *(uint8_t*)0x7fff001feec2 = t53;
    *(uint8_t*)0x7fff001feec1 = t54;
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
    *(uint8_t*)0x7fff001feee7 = t55;
    *(uint8_t*)0x7fff001feee6 = t56;
    *(uint8_t*)0x7fff001feee5 = t57;
    *(uint8_t*)0x7fff001feee4 = t58;
    *(uint8_t*)0x7fff001feee3 = t59;
    *(uint8_t*)0x7fff001feee2 = t60;
    *(uint8_t*)0x7fff001feee1 = t61;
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
    *(uint8_t*)0x7fff001feeff = t62;
    *(uint8_t*)0x7fff001feefe = t63;
    *(uint8_t*)0x7fff001feefd = t64;
    *(uint8_t*)0x7fff001feefc = t65;
    *(uint8_t*)0x7fff001feefb = t66;
    *(uint8_t*)0x7fff001feefa = t67;
    *(uint8_t*)0x7fff001feef9 = t68;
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
    *(uint8_t*)0x7fff001fef0f = t69;
    *(uint8_t*)0x7fff001fef0e = t70;
    *(uint8_t*)0x7fff001fef0d = t71;
    *(uint8_t*)0x7fff001fef0c = t72;
    *(uint8_t*)0x7fff001fef0b = t73;
    *(uint8_t*)0x7fff001fef0a = t74;
    *(uint8_t*)0x7fff001fef09 = t75;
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
    *(uint8_t*)0x7fff001fef37 = t76;
    *(uint8_t*)0x7fff001fef36 = t77;
    *(uint8_t*)0x7fff001fef35 = t78;
    *(uint8_t*)0x7fff001fef34 = t79;
    *(uint8_t*)0x7fff001fef33 = t80;
    *(uint8_t*)0x7fff001fef32 = t81;
    *(uint8_t*)0x7fff001fef31 = t82;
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
    *(uint8_t*)0x7fff001fef67 = t83;
    *(uint8_t*)0x7fff001fef66 = t84;
    *(uint8_t*)0x7fff001fef65 = t85;
    *(uint8_t*)0x7fff001fef64 = t86;
    *(uint8_t*)0x7fff001fef63 = t87;
    *(uint8_t*)0x7fff001fef62 = t88;
    *(uint8_t*)0x7fff001fef61 = t89;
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
    *(uint8_t*)0x7fff001fef7f = t90;
    *(uint8_t*)0x7fff001fef7e = t91;
    *(uint8_t*)0x7fff001fef7d = t92;
    *(uint8_t*)0x7fff001fef7c = t93;
    *(uint8_t*)0x7fff001fef7b = t94;
    *(uint8_t*)0x7fff001fef7a = t95;
    *(uint8_t*)0x7fff001fef79 = t96;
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
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t97;
    *(uint8_t*)0x7fff001fefbe = t98;
    *(uint8_t*)0x7fff001fefbd = t99;
    *(uint8_t*)0x7fff001fefbc = t100;
    *(uint8_t*)0x7fff001fefbb = t101;
    *(uint8_t*)0x7fff001fefba = t102;
    *(uint8_t*)0x7fff001fefb9 = t103;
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

    // 0x1803b355e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180bd9535: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180bd9546: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180aceb5c: push rbp
    *(uint8_t*)0x7fff001fee37 = t97;
    *(uint8_t*)0x7fff001fee36 = t98;
    *(uint8_t*)0x7fff001fee35 = t99;
    *(uint8_t*)0x7fff001fee34 = t100;
    *(uint8_t*)0x7fff001fee33 = t101;
    *(uint8_t*)0x7fff001fee32 = t102;
    *(uint8_t*)0x7fff001fee31 = t103;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180aceb8b: cmp r8, rax
    *(bytes<0>*)<sym> = 0xe14c39229abcb21f;

    // 0x180aceb8e: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x180aceb9e: cmp r8, rax
    *(bytes<0>*)<sym> = 0xe14c39229abcb220;

    // 0x180aceba7: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2836;

    // 0x180acebb9: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2855;

    // 0x180acebeb: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x52f02c0c1258e067;

    // 0x180acebfe: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x52f02c0c1258e068;

    // 0x180acec0f: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x7f;
    *(uint8_t*)0x7fff001fedb2 = 0xff;
    *(uint8_t*)0x7fff001fedb1 = 0xb6;
    *(uint64_t*)0x7fff001fedb0 = v2792;

    // 0x180acec66: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v2944;

    // 0x180acecdc: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v3136;

    // 0x180aced04: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v2995;

    // 0x180aced37: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xacb2a41070f6d2c3;

    // 0x180aced4b: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3335;

    // 0x180aced82: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t104;
    *(uint8_t*)0x7fff001fed2e = t105;
    *(uint8_t*)0x7fff001fed2d = t106;
    *(uint8_t*)0x7fff001fed2c = t107;
    *(uint8_t*)0x7fff001fed2b = t108;
    *(uint8_t*)0x7fff001fed2a = t109;
    *(uint8_t*)0x7fff001fed29 = t110;
    *(uint64_t*)0x7fff001fed28 = v3396;

    // 0x180aced8d: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0xe6;
    *(uint8_t*)0x7fff001fedae = 0x67;
    *(uint8_t*)0x7fff001fedad = 0x23;
    *(uint8_t*)0x7fff001fedac = 0x9f;
    *(uint8_t*)0x7fff001fedab = 0xef;
    *(uint8_t*)0x7fff001fedaa = 0x3e;
    *(uint8_t*)0x7fff001feda9 = 0x81;
    *(uint64_t*)0x7fff001feda8 = v3411;

    // 0x180aced99: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t111;
    *(uint8_t*)0x7fff001fedfe = t112;
    *(uint8_t*)0x7fff001fedfd = t113;
    *(uint8_t*)0x7fff001fedfc = t114;
    *(uint8_t*)0x7fff001fedfb = t115;
    *(uint8_t*)0x7fff001fedfa = t116;
    *(uint8_t*)0x7fff001fedf9 = t117;
    *(uint64_t*)0x7fff001fedf8 = v3424;

    // 0x180aceda2: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t118;
    *(uint8_t*)0x7fff001fedf6 = t119;
    *(uint8_t*)0x7fff001fedf5 = t120;
    *(uint8_t*)0x7fff001fedf4 = t121;
    *(uint8_t*)0x7fff001fedf3 = t122;
    *(uint8_t*)0x7fff001fedf2 = t123;
    *(uint8_t*)0x7fff001fedf1 = t124;
    *(uint64_t*)0x7fff001fedf0 = v3437;

    // 0x180acedab: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t125;
    *(uint8_t*)0x7fff001fedbe = t126;
    *(uint8_t*)0x7fff001fedbd = t127;
    *(uint8_t*)0x7fff001fedbc = t128;
    *(uint8_t*)0x7fff001fedbb = t129;
    *(uint8_t*)0x7fff001fedba = t130;
    *(uint8_t*)0x7fff001fedb9 = t131;
    *(uint64_t*)0x7fff001fedb8 = v3450;

    // 0x180acedb7: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t132;
    *(uint8_t*)0x7fff001fed56 = t133;
    *(uint8_t*)0x7fff001fed55 = t134;
    *(uint8_t*)0x7fff001fed54 = t135;
    *(uint8_t*)0x7fff001fed53 = t136;
    *(uint8_t*)0x7fff001fed52 = t137;
    *(uint8_t*)0x7fff001fed51 = t138;
    *(uint64_t*)0x7fff001fed50 = v3463;

    // 0x180acedc6: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t139;
    *(uint8_t*)0x7fff001fed3e = t140;
    *(uint8_t*)0x7fff001fed3d = t141;
    *(uint8_t*)0x7fff001fed3c = t142;
    *(uint8_t*)0x7fff001fed3b = t143;
    *(uint8_t*)0x7fff001fed3a = t144;
    *(uint8_t*)0x7fff001fed39 = t145;
    *(uint64_t*)0x7fff001fed38 = v3476;

    // 0x180acedd5: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x60;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x4;
    *(uint64_t*)0x7fff001fed48 = v3489;

    // 0x180acede4: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t146;
    *(uint8_t*)0x7fff001fed36 = t147;
    *(uint8_t*)0x7fff001fed35 = t148;
    *(uint8_t*)0x7fff001fed34 = t149;
    *(uint8_t*)0x7fff001fed33 = t150;
    *(uint8_t*)0x7fff001fed32 = t151;
    *(uint8_t*)0x7fff001fed31 = t152;
    *(uint64_t*)0x7fff001fed30 = v3502;

    // 0x180acee58: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v2673;

    // 0x180acee95: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3562;

    // 0x180aceee8: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3783;

    // 0x180acef32: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3870;

    // 0x180acef9b: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v2794;

    // 0x180acf0d4: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = 0x7b;
    *(uint8_t*)0x7fff001fed6e = 0x2;
    *(uint8_t*)0x7fff001fed6d = 0x44;
    *(uint8_t*)0x7fff001fed6c = 0x1e;
    *(uint8_t*)0x7fff001fed6b = 0x11;
    *(uint8_t*)0x7fff001fed6a = 0xbf;
    *(uint8_t*)0x7fff001fed69 = 0x3b;
    *(uint64_t*)0x7fff001fed68 = v4384;

    // 0x180acf129: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x1ef8b8109beec35e;

    // 0x180acf13a: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4498;

    // 0x180acf14e: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4515;

    // 0x180acf188: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0xf;
    *(uint8_t*)0x7fff001fed76 = 0xc2;
    *(uint8_t*)0x7fff001fed75 = 0x6a;
    *(uint8_t*)0x7fff001fed74 = 0x7d;
    *(uint8_t*)0x7fff001fed73 = 0x38;
    *(uint8_t*)0x7fff001fed72 = 0x3a;
    *(uint8_t*)0x7fff001fed71 = 0x38;
    *(uint64_t*)0x7fff001fed70 = v4588;

    // 0x180acf1a1: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4618;

    // 0x180acf259: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x71;
    *(uint8_t*)0x7fff001fed8e = 0xc2;
    *(uint8_t*)0x7fff001fed8d = 0x65;
    *(uint8_t*)0x7fff001fed8c = 0x56;
    *(uint8_t*)0x7fff001fed8b = 0xdd;
    *(uint8_t*)0x7fff001fed8a = 0x5c;
    *(uint8_t*)0x7fff001fed89 = 0x37;
    *(uint64_t*)0x7fff001fed88 = v4829;

    // 0x180acf277: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x2f;
    *(uint8_t*)0x7fff001fed86 = 0x18;
    *(uint8_t*)0x7fff001fed85 = 0x20;
    *(uint8_t*)0x7fff001fed84 = 0x6a;
    *(uint8_t*)0x7fff001fed83 = 0xde;
    *(uint8_t*)0x7fff001fed82 = 0x3b;
    *(uint8_t*)0x7fff001fed81 = 0x74;
    *(uint64_t*)0x7fff001fed80 = v4867;

    // 0x180acf281: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4885;

    // 0x180acf2c6: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4960;

    // 0x180acf2e4: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x27;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x6b;
    *(uint8_t*)0x7fff001fee1c = 0x63;
    *(uint8_t*)0x7fff001fee1b = 0xde;
    *(uint8_t*)0x7fff001fee1a = 0x30;
    *(uint8_t*)0x7fff001fee19 = 0xc;
    *(uint64_t*)0x7fff001fee18 = v5000;

    // 0x180acf342: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5031;

    // 0x180acf34c: mov byte ptr [rbp - 1], r15b
    *(uint8_t*)0x7fff001fee2f = 0x6d;

    // 0x180acf391: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5155;

    // 0x180acf3c4: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5267;

    // 0x180acf403: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0xe8;
    *(uint8_t*)0x7fff001fee06 = 0x7c;
    *(uint8_t*)0x7fff001fee05 = 0x69;
    *(uint8_t*)0x7fff001fee04 = 0x5b;
    *(uint8_t*)0x7fff001fee03 = 0xcf;
    *(uint8_t*)0x7fff001fee02 = 0xd5;
    *(uint8_t*)0x7fff001fee01 = 0xe2;
    *(uint64_t*)0x7fff001fee00 = v5360;

    // 0x180acf444: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5458;

    // 0x180acf44c: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5476;

    // 0x180acf459: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5496;

    // 0x180acf464: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t153;
    *(uint8_t*)0x7fff001fedf6 = t154;
    *(uint8_t*)0x7fff001fedf5 = t155;
    *(uint8_t*)0x7fff001fedf4 = t156;
    *(uint8_t*)0x7fff001fedf3 = t157;
    *(uint8_t*)0x7fff001fedf2 = t158;
    *(uint8_t*)0x7fff001fedf1 = t159;
    *(uint64_t*)0x7fff001fedf0 = v5518;

    // 0x180acf4b9: cmp r14d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180acf4c2: cmp r9d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180acf505: cmp r13d, 0xdc9ae2
    *(bytes<0>*)<sym> = 0x0;

    // 0x180acf511: test r10d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180acf521: cmp ebx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180acf52e: test edi, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180acf68c: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = 0xe8;
    *(uint8_t*)0x7fff001fee46 = 0x7c;
    *(uint8_t*)0x7fff001fee45 = 0x69;
    *(uint8_t*)0x7fff001fee44 = 0x5b;
    *(uint8_t*)0x7fff001fee43 = 0xcf;
    *(uint8_t*)0x7fff001fee42 = 0xd5;
    *(uint8_t*)0x7fff001fee41 = 0xe2;
    *(uint64_t*)0x7fff001fee40 = v6289;

    // 0x180acf694: mov qword ptr [r12 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t160;
    *(uint8_t*)0x7fff001fee7e = t161;
    *(uint8_t*)0x7fff001fee7d = t162;
    *(uint8_t*)0x7fff001fee7c = t163;
    *(uint8_t*)0x7fff001fee7b = t164;
    *(uint8_t*)0x7fff001fee7a = t165;
    *(uint8_t*)0x7fff001fee79 = t166;
    *(uint64_t*)0x7fff001fee78 = v6302;

    // 0x180acf699: mov qword ptr [r12 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v6050;

    // 0x180acf69e: mov qword ptr [r12 + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v6189;

    // 0x180acf6a6: mov qword ptr [r12 + 0xa0], r9
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint64_t*)0x7fff001feee0 = v6215;

    // 0x180acf6b5: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t167;
    *(uint8_t*)0x7fff001fef36 = t168;
    *(uint8_t*)0x7fff001fef35 = t169;
    *(uint8_t*)0x7fff001fef34 = t170;
    *(uint8_t*)0x7fff001fef33 = t171;
    *(uint8_t*)0x7fff001fef32 = t172;
    *(uint8_t*)0x7fff001fef31 = t173;
    *(uint64_t*)0x7fff001fef30 = v6348;

    // 0x180acf6bd: mov qword ptr [r12 + 0xf8], rdi
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v6115;

    // 0x180acf6dd: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t174;
    *(uint8_t*)0x7fff001fef66 = t175;
    *(uint8_t*)0x7fff001fef65 = t176;
    *(uint8_t*)0x7fff001fef64 = t177;
    *(uint8_t*)0x7fff001fef63 = t178;
    *(uint8_t*)0x7fff001fef62 = t179;
    *(uint8_t*)0x7fff001fef61 = t180;
    *(uint64_t*)0x7fff001fef60 = v6403;

    // 0x180acf758: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xbe;
    *(uint8_t*)0x7fff001fefde = 0xab;
    *(uint8_t*)0x7fff001fefdd = 0x8a;
    *(uint8_t*)0x7fff001fefdc = 0xee;
    *(uint8_t*)0x7fff001fefdb = 0x74;
    *(uint8_t*)0x7fff001fefda = 0xb7;
    *(uint8_t*)0x7fff001fefd9 = 0x1b;
    *(uint64_t*)0x7fff001fefd8 = v6526;

    // 0x180acf76a: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v6545;

    // 0x180acf77c: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v6558;

    // 0x180acf791: mov qword ptr [r12 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v6573;

    // 0x1803ed801: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xd8;
    *(uint64_t*)0x7fff001fee38 = 0x1803ed806;

    // 0x1803ed80e: call 0x18000fb76
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xd8;
    *(uint64_t*)0x7fff001feff8 = 0x1803ed813;

    // 0x18000fb76: push rsi
    *(uint8_t*)0x7fff001feff7 = t181;
    *(uint8_t*)0x7fff001feff6 = t182;
    *(uint8_t*)0x7fff001feff5 = t183;
    *(uint8_t*)0x7fff001feff4 = t184;
    *(uint8_t*)0x7fff001feff3 = t185;
    *(uint8_t*)0x7fff001feff2 = t186;
    *(uint8_t*)0x7fff001feff1 = t187;
    *(uint64_t*)0x7fff001feff0 = v6862;

    // 0x18000fb77: push rdi
    *(uint8_t*)0x7fff001fefef = t188;
    *(uint8_t*)0x7fff001fefee = t189;
    *(uint8_t*)0x7fff001fefed = t190;
    *(uint8_t*)0x7fff001fefec = t191;
    *(uint8_t*)0x7fff001fefeb = t192;
    *(uint8_t*)0x7fff001fefea = t193;
    *(uint8_t*)0x7fff001fefe9 = t194;
    *(uint64_t*)0x7fff001fefe8 = v6820;

    // 0x18000fb78: push rbx
    *(uint8_t*)0x7fff001fefe7 = t195;
    *(uint8_t*)0x7fff001fefe6 = t196;
    *(uint8_t*)0x7fff001fefe5 = t197;
    *(uint8_t*)0x7fff001fefe4 = t198;
    *(uint8_t*)0x7fff001fefe3 = t199;
    *(uint8_t*)0x7fff001fefe2 = t200;
    *(uint8_t*)0x7fff001fefe1 = t201;
    *(uint64_t*)0x7fff001fefe0 = v6854;

    // 0x18000fbff: test r8, rcx
    *(bytes<0>*)<sym> = t202;
```
