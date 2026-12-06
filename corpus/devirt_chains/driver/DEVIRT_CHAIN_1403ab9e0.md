# Devirtualized pseudocode — chain driver_1403ab9e0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ab9e0` |
| seed | `0x55a9f532db53c310` |
| insns_emulated | `4000` |
| expected_insns | `4817` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd247d8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3498 |
| raw mem_writes | 2516 |
| stmts after lifting | 6014 |
| constant-only writes before fold | 4563 |
| constant-only writes after fold  | 4563 |
| byte-stores coalesced | 219 |
| stmts killed by DCE | 3416 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.12 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd247da
```

## CSE common sub-expressions

```
    t1 = (v10607 ^ v10603)
    t2 = (v10609 * v10603)
    t3 = (v10620 >> 0x3c)
    t4 = (v10629 >> 0x20)
    t5 = (v10631 >> (zext<64>(extract<7:0>(v10622)) & 0x3f))
    t6 = (v10647 ^ v10645)
    t7 = (v10649 * v10645)
    t8 = (v10660 >> 0x3c)
    t9 = (v10669 >> 0x20)
   t10 = (v10671 >> (zext<64>(extract<7:0>(v10662)) & 0x3f))
   t11 = (v10638 ^ v10616)
   t12 = (v10685 * v10603)
   t13 = (v10678 ^ v10656)
   t14 = (v10696 * v10645)
   t15 = (v10703 ^ v10692)
   t16 = (v10714 ^ v10707)
   t17 = (v10725 ^ v10723)
   t18 = (v10727 * v10723)
   t19 = (v10738 >> 0x3c)
   t20 = (v10747 >> 0x20)
   t21 = (v10749 >> (zext<64>(extract<7:0>(v10740)) & 0x3f))
   t22 = (v10756 ^ v10734)
   t23 = (v10763 * v10723)
   t24 = (v10770 ^ v10692)
   t25 = (v10781 ^ v10774)
   t26 = (v10792 ^ v10790)
   t27 = (v10794 * v10790)
   t28 = (v10805 >> 0x3c)
   t29 = (v10814 >> 0x20)
   t30 = (v10816 >> (zext<64>(extract<7:0>(v10807)) & 0x3f))
   t31 = (v10783 | v10716)
   t32 = (v10823 ^ v10801)
   t33 = (v10837 * v10790)
   t34 = (v10844 ^ v10692)
   t35 = (v10855 ^ v10848)
   t36 = (v10857 | v10830)
   t37 = concat(0x0, ((v10983 == 1) ? 0x1 : 0x0))
   t38 = (v10605 ^ v11007)
   t39 = (v11009 * v11007)
   t40 = (v11020 >> 0x3c)
   t41 = (v11029 >> 0x20)
   t42 = (v11031 >> (zext<64>(extract<7:0>(v11022)) & 0x3f))
   t43 = (v11038 ^ v11016)
   t44 = (v11045 * v11007)
   t45 = (v11052 ^ v10692)
   t46 = (v11176 + v11090)
   t47 = (v19271 * v19273)
   t48 = (v21359 + v11056)
   t49 = extract<63:56>(v2048)
   t50 = extract<55:48>(v2048)
   t51 = extract<47:40>(v2048)
   t52 = extract<39:32>(v2048)
   t53 = extract<31:24>(v2048)
   t54 = extract<23:16>(v2048)
   t55 = extract<15:8>(v2048)
   t56 = extract<63:56>(v2050)
   t57 = extract<55:48>(v2050)
   t58 = extract<47:40>(v2050)
   t59 = extract<39:32>(v2050)
   t60 = extract<31:24>(v2050)
   t61 = extract<23:16>(v2050)
   t62 = extract<15:8>(v2050)
   t63 = extract<63:56>(v2054)
   t64 = extract<55:48>(v2054)
   t65 = extract<47:40>(v2054)
   t66 = extract<39:32>(v2054)
   t67 = extract<31:24>(v2054)
   t68 = extract<23:16>(v2054)
   t69 = extract<15:8>(v2054)
   t70 = extract<63:56>(v2058)
   t71 = extract<55:48>(v2058)
   t72 = extract<47:40>(v2058)
   t73 = extract<39:32>(v2058)
   t74 = extract<31:24>(v2058)
   t75 = extract<23:16>(v2058)
   t76 = extract<15:8>(v2058)
   t77 = extract<63:56>(v2056)
   t78 = extract<55:48>(v2056)
   t79 = extract<47:40>(v2056)
   t80 = extract<39:32>(v2056)
   t81 = extract<31:24>(v2056)
   t82 = extract<23:16>(v2056)
   t83 = extract<15:8>(v2056)
   t84 = extract<63:56>(v2051)
   t85 = extract<55:48>(v2051)
   t86 = extract<47:40>(v2051)
   t87 = extract<39:32>(v2051)
   t88 = extract<31:24>(v2051)
   t89 = extract<23:16>(v2051)
   t90 = extract<15:8>(v2051)
   t91 = extract<63:56>(v2053)
   t92 = extract<55:48>(v2053)
   t93 = extract<47:40>(v2053)
   t94 = extract<39:32>(v2053)
   t95 = extract<31:24>(v2053)
   t96 = extract<23:16>(v2053)
   t97 = extract<15:8>(v2053)
   t98 = extract<63:56>(v2055)
   t99 = extract<55:48>(v2055)
  t100 = extract<47:40>(v2055)
  t101 = extract<39:32>(v2055)
  t102 = extract<31:24>(v2055)
  t103 = extract<23:16>(v2055)
  t104 = extract<15:8>(v2055)
  t105 = extract<63:56>(v2057)
  t106 = extract<55:48>(v2057)
  t107 = extract<47:40>(v2057)
  t108 = extract<39:32>(v2057)
  t109 = extract<31:24>(v2057)
  t110 = extract<23:16>(v2057)
  t111 = extract<15:8>(v2057)
  t112 = extract<63:56>(v2403)
  t113 = extract<55:48>(v2403)
  t114 = extract<47:40>(v2403)
  t115 = extract<39:32>(v2403)
  t116 = extract<31:24>(v2403)
  t117 = extract<23:16>(v2403)
  t118 = extract<15:8>(v2403)
  t119 = extract<63:56>(v2059)
  t120 = extract<55:48>(v2059)
  t121 = extract<47:40>(v2059)
  t122 = extract<39:32>(v2059)
  t123 = extract<31:24>(v2059)
  t124 = extract<23:16>(v2059)
  t125 = extract<15:8>(v2059)
  t126 = extract<63:56>(v2049)
  t127 = extract<55:48>(v2049)
  t128 = extract<47:40>(v2049)
  t129 = extract<39:32>(v2049)
  t130 = extract<31:24>(v2049)
  t131 = extract<23:16>(v2049)
  t132 = extract<15:8>(v2049)
  t133 = extract<63:56>(v2951)
  t134 = extract<55:48>(v2951)
  t135 = extract<47:40>(v2951)
  t136 = extract<39:32>(v2951)
  t137 = extract<31:24>(v2951)
  t138 = extract<23:16>(v2951)
  t139 = extract<15:8>(v2951)
  t140 = extract<63:56>(v2990)
  t141 = extract<55:48>(v2990)
  t142 = extract<47:40>(v2990)
  t143 = extract<39:32>(v2990)
  t144 = extract<31:24>(v2990)
  t145 = extract<23:16>(v2990)
  t146 = extract<15:8>(v2990)
  t147 = extract<63:56>(v3003)
  t148 = extract<55:48>(v3003)
  t149 = extract<47:40>(v3003)
  t150 = extract<39:32>(v3003)
  t151 = extract<31:24>(v3003)
  t152 = extract<23:16>(v3003)
  t153 = extract<15:8>(v3003)
  t154 = extract<63:56>(v3029)
  t155 = extract<55:48>(v3029)
  t156 = extract<47:40>(v3029)
  t157 = extract<39:32>(v3029)
  t158 = extract<31:24>(v3029)
  t159 = extract<23:16>(v3029)
  t160 = extract<15:8>(v3029)
  t161 = extract<63:56>(v3055)
  t162 = extract<55:48>(v3055)
  t163 = extract<47:40>(v3055)
  t164 = extract<39:32>(v3055)
  t165 = extract<31:24>(v3055)
  t166 = extract<23:16>(v3055)
  t167 = extract<15:8>(v3055)
  t168 = extract<63:56>(v3068)
  t169 = extract<55:48>(v3068)
  t170 = extract<47:40>(v3068)
  t171 = extract<39:32>(v3068)
  t172 = extract<31:24>(v3068)
  t173 = extract<23:16>(v3068)
  t174 = extract<15:8>(v3068)
  t175 = extract<63:56>(v3081)
  t176 = extract<55:48>(v3081)
  t177 = extract<47:40>(v3081)
  t178 = extract<39:32>(v3081)
  t179 = extract<31:24>(v3081)
  t180 = extract<23:16>(v3081)
  t181 = extract<15:8>(v3081)
  t182 = extract<63:56>(v3120)
  t183 = extract<55:48>(v3120)
  t184 = extract<47:40>(v3120)
  t185 = extract<39:32>(v3120)
  t186 = extract<31:24>(v3120)
  t187 = extract<23:16>(v3120)
  t188 = extract<15:8>(v3120)
  t189 = extract<63:56>(v4120)
  t190 = extract<55:48>(v4120)
  t191 = extract<47:40>(v4120)
  t192 = extract<39:32>(v4120)
  t193 = extract<31:24>(v4120)
  t194 = extract<23:16>(v4120)
  t195 = extract<15:8>(v4120)
  t196 = extract<63:56>(v11056)
  t197 = extract<55:48>(v11056)
  t198 = extract<47:40>(v11056)
  t199 = extract<39:32>(v11056)
  t200 = extract<31:24>(v11056)
  t201 = extract<23:16>(v11056)
  t202 = extract<15:8>(v11056)
  t203 = extract<63:56>(v19337)
  t204 = extract<55:48>(v19337)
  t205 = extract<47:40>(v19337)
  t206 = extract<39:32>(v19337)
  t207 = extract<31:24>(v19337)
  t208 = extract<23:16>(v19337)
  t209 = extract<15:8>(v19337)
  t210 = extract<63:56>(v19283)
  t211 = extract<55:48>(v19283)
  t212 = extract<47:40>(v19283)
  t213 = extract<39:32>(v19283)
  t214 = extract<31:24>(v19283)
  t215 = extract<23:16>(v19283)
  t216 = extract<15:8>(v19283)
  t217 = extract<63:56>(v21160)
  t218 = extract<55:48>(v21160)
  t219 = extract<47:40>(v21160)
  t220 = extract<39:32>(v21160)
  t221 = extract<31:24>(v21160)
  t222 = extract<23:16>(v21160)
  t223 = extract<15:8>(v21160)
  t224 = extract<63:56>(v21736)
  t225 = extract<55:48>(v21736)
  t226 = extract<47:40>(v21736)
  t227 = extract<39:32>(v21736)
  t228 = extract<31:24>(v21736)
  t229 = extract<23:16>(v21736)
  t230 = extract<15:8>(v21736)
  t231 = extract<63:56>(v21744)
  t232 = extract<55:48>(v21744)
  t233 = extract<47:40>(v21744)
  t234 = extract<39:32>(v21744)
  t235 = extract<31:24>(v21744)
  t236 = extract<23:16>(v21744)
  t237 = extract<15:8>(v21744)
  t238 = extract<63:56>(v21776)
  t239 = extract<55:48>(v21776)
  t240 = extract<47:40>(v21776)
  t241 = extract<39:32>(v21776)
  t242 = extract<31:24>(v21776)
  t243 = extract<23:16>(v21776)
  t244 = extract<15:8>(v21776)
  t245 = extract<63:56>(v21774)
  t246 = extract<55:48>(v21774)
  t247 = extract<47:40>(v21774)
  t248 = extract<39:32>(v21774)
  t249 = extract<31:24>(v21774)
  t250 = extract<23:16>(v21774)
  t251 = extract<15:8>(v21774)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400f41d8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141284c53: mov rbp, rsp
    rbp = v2770;

    // 0x141284c5d: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141284c68: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x141284c79: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x141284cb9: mov rbx, rdx
    rbx = v2867;

    // 0x141284cc3: mov rax, r11
    rax = v2871;

    // 0x141284cc9: mov rdx, rax
    rdx = v2875;

    // 0x141284ccc: mov r10, rax
    r10 = v2875;

    // 0x141284ce3: mov rax, rdx
    rax = v2897;

    // 0x141284cfe: mov rdi, qword ptr [r12 + 8]
    rdi = v2048;

    // 0x141284d22: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2050;

    // 0x141284d2e: mov rdi, qword ptr [r12 + 0x88]
    rdi = v2058;

    // 0x141284d3d: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x141284d4c: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x141284d5b: mov r14, qword ptr [r12 + 0xf0]
    r14 = v2406;

    // 0x141284d6a: mov rdi, qword ptr [r12 + 0xf8]
    rdi = v2053;

    // 0x141284d79: mov rdi, qword ptr [r12 + 0x100]
    rdi = v2055;

    // 0x141284d85: mov r9, qword ptr [r12 + 0x120]
    r9 = v2057;

    // 0x141284db2: mov r9, qword ptr [r12 + 0x170]
    r9 = v2049;

    // 0x141284df0: mov rdi, r10
    rdi = v2885;

    // 0x141284df3: mov r9, r10
    r9 = v2885;

    // 0x141284e11: add rax, r10
    rax = v3224;

    // 0x141284e30: mov r9, rdi
    r9 = v3187;

    // 0x141284e33: mov r13, rdi
    r13 = v3187;

    // 0x141284e51: add rax, r10
    rax = v3307;

    // 0x141284e54: mov rsi, rcx
    rsi = v2809;

    // 0x141284e93: mov rax, r15
    rax = v2805;

    // 0x141284e96: mov rdi, r11
    rdi = v2871;

    // 0x141284f14: sub r11, r10
    r11 = v3517;

    // 0x141284f17: add r10, rbx
    r10 = v3453;

    // 0x141284f2f: sub rbx, r11
    rbx = v3554;

    // 0x141284f42: add r10, r11
    r10 = v3580;

    // 0x141284f4d: add r10, r14
    r10 = v3588;

    // 0x141284f6d: mov r9, rdx
    r9 = v3482;

    // 0x141284f70: mov rax, rdx
    rax = v3482;

    // 0x141284f93: mov r14, r11
    r14 = v3638;

    // 0x141284fca: mov r15, r14
    r15 = v3675;

    // 0x141284fcd: mov r13, r14
    r13 = v3675;

    // 0x141284fd0: xor r15, r11
    r15 = v3748;

    // 0x141284fd7: mov rcx, r15
    rcx = v3761;

    // 0x141284fde: mov r14, r15
    r14 = v3761;

    // 0x141284ffc: mov r15, r13
    r15 = v3752;

    // 0x141284fff: xor r15, r11
    r15 = v3808;

    // 0x141285006: mov rcx, r15
    rcx = v3819;

    // 0x14128500d: mov r10, r15
    r10 = v3819;

    // 0x14128503f: mov r12, r13
    r12 = v3752;

    // 0x141285046: xor r12, r15
    r12 = v3875;

    // 0x14128504d: mov rcx, r12
    rcx = v3908;

    // 0x141285054: mov r14, r12
    r14 = v3908;

    // 0x141285072: mov r12, r13
    r12 = v3752;

    // 0x141285075: xor r12, r15
    r12 = v3955;

    // 0x14128507c: mov rcx, r12
    rcx = v3966;

    // 0x141285083: mov r13, r12
    r13 = v3966;

    // 0x1412850cc: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3462;

    // 0x1412850db: mov r10, rcx
    r10 = v4088;

    // 0x1412850de: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2897;

    // 0x1412850e2: sub rdx, r9
    rdx = v4096;

    // 0x1412850e5: add r9, qword ptr [rbp - 0x68]
    r9 = v2932;

    // 0x1412850e9: mov r11, qword ptr [rbp - 0x20]
    r11 = v2869;

    // 0x1412850f1: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3068;

    // 0x141285103: mov r8, rsi
    r8 = v3323;

    // 0x141285116: mov r14, rax
    r14 = v3642;

    // 0x141285125: mov rbx, rdi
    rbx = v4079;

    // 0x141285128: mov rdi, qword ptr [rbp - 0x98]
    rdi = v2837;

    // 0x14128512f: mov r13, qword ptr [rbp - 0x10]
    r13 = v3359;

    // 0x141285133: or rdi, r13
    rdi = v4175;

    // 0x14128513a: sub rdx, rsi
    rdx = v4186;

    // 0x14128513d: imul rdx, rdi
    rdx = v4194;

    // 0x141285145: add rcx, rsi
    rcx = v4206;

    // 0x141285167: mov rax, qword ptr [rbp - 0xb8]
    rax = v3016;

    // 0x14128517b: mov rsi, r8
    rsi = v4135;

    // 0x141285181: mov rdx, rcx
    rdx = v4249;

    // 0x1412851a1: mov r12, rsi
    r12 = v4259;

    // 0x1412851b9: mov r15, r10
    r15 = v4094;

    // 0x1412851c6: sub rdi, r9
    rdi = v4328;

    // 0x1412851d7: add r10, r8
    r10 = v4348;

    // 0x1412851ee: sub rsi, r10
    rsi = v4380;

    // 0x1412851f1: sub rsi, r9
    rsi = v4388;

    // 0x1412851f7: add rdx, r9
    rdx = v4404;

    // 0x1412851fa: add rdx, r10
    rdx = v4412;

    // 0x141285201: add rdx, rsi
    rdx = v4420;

    // 0x14128524e: mov rax, rcx
    rax = v4249;

    // 0x141285254: mov rdi, rdx
    rdi = v4490;

    // 0x14128529a: add rcx, rdx
    rcx = v4572;

    // 0x1412852a5: lea rdx, [rdi + rsi]
    rdx = v4507;

    // 0x1412852ca: mov rax, r14
    rax = v4154;

    // 0x141285300: mov r9, rax
    r9 = v4696;

    // 0x141285370: mov rax, r9
    rax = v4700;

    // 0x141285377: mov rdx, r12
    rdx = v4718;

    // 0x1412853ab: mov rcx, r15
    rcx = v5014;

    // 0x1412853b7: mov rax, rdx
    rax = v5025;

    // 0x1412853ba: mov r14, rdx
    r14 = v5025;

    // 0x1412853d8: mov rcx, r12
    rcx = v4718;

    // 0x1412853e6: mov rcx, r9
    rcx = v4700;

    // 0x1412853f8: mov rcx, r12
    rcx = v4718;

    // 0x141285403: mov rcx, r15
    rcx = v5014;

    // 0x14128540a: mov rdx, r9
    rdx = v4700;

    // 0x14128540d: mov r11, r9
    r11 = v4700;

    // 0x14128541b: mov rdx, r14
    rdx = v5029;

    // 0x141285450: mov r9, qword ptr [rbp - 0x18]
    r9 = v3752;

    // 0x14128545a: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3623;

    // 0x14128546d: mov rsi, rdx
    rsi = v5306;

    // 0x1412854b9: mov rcx, r8
    rcx = v5339;

    // 0x1412854ca: mov rdx, rcx
    rdx = v5459;

    // 0x1412854cd: mov r9, rcx
    r9 = v5459;

    // 0x1412854d0: xor rdx, rax
    rdx = v5466;

    // 0x1412854d7: mov rcx, rdx
    rcx = v5479;

    // 0x1412854de: mov r8, rdx
    r8 = v5479;

    // 0x1412854f2: mov rdi, r9
    rdi = v5470;

    // 0x1412854f5: xor rdi, rsi
    rdi = v5508;

    // 0x1412854fc: mov rcx, rdi
    rcx = v5519;

    // 0x141285503: mov r10, rdi
    r10 = v5519;

    // 0x141285545: mov rdx, r9
    rdx = v5470;

    // 0x141285548: xor rdx, rax
    rdx = v5593;

    // 0x14128554f: mov rcx, rdx
    rcx = v5615;

    // 0x141285556: mov rsi, rdx
    rsi = v5615;

    // 0x141285593: mov rdx, r9
    rdx = v5470;

    // 0x141285596: xor rdx, rax
    rdx = v5689;

    // 0x14128559d: mov rcx, rdx
    rcx = v5700;

    // 0x1412855a4: mov rsi, rdx
    rsi = v5700;

    // 0x1412855d5: mov rax, r11
    rax = v5161;

    // 0x1412855e3: mov rdi, r14
    rdi = v5029;

    // 0x1412855e6: mov rcx, r14
    rcx = v5029;

    // 0x1412855f2: mov rax, r12
    rax = v4718;

    // 0x141285600: mov rsi, r15
    rsi = v5014;

    // 0x141285611: mov rax, r11
    rax = v5161;

    // 0x141285614: mov r14, r11
    r14 = v5161;

    // 0x141285622: mov rax, rdi
    rax = v5801;

    // 0x141285625: mov r8, rdi
    r8 = v5801;

    // 0x14128562c: mov rdi, r12
    rdi = v4718;

    // 0x14128563a: mov rdi, r15
    rdi = v5014;

    // 0x141285672: mov r10, r8
    r10 = v5897;

    // 0x1412856e5: mov r11, qword ptr [rbp - 0xc0]
    r11 = v3623;

    // 0x1412856f2: mov r10, qword ptr [rbp - 0x18]
    r10 = v3752;

    // 0x141285759: mov rax, r14
    rax = v5875;

    // 0x141285760: mov rdx, r12
    rdx = v4718;

    // 0x141285788: mov rbx, r12
    rbx = v4718;

    // 0x1412857c9: mov rax, rcx
    rax = v6632;

    // 0x1412857cc: mov rsi, rcx
    rsi = v6632;

    // 0x1412857da: or rdi, rax
    rdi = v6649;

    // 0x141285822: or rdi, rax
    rdi = v6764;

    // 0x141285825: mov rax, r15
    rax = v5014;

    // 0x14128582c: mov r14, qword ptr [rbp - 0x100]
    r14 = v5897;

    // 0x141285833: mov rcx, r14
    rcx = v6796;

    // 0x14128583f: mov rax, rsi
    rax = v6815;

    // 0x141285853: or rdi, rax
    rdi = v6819;

    // 0x14128585b: mov rax, r15
    rax = v5014;

    // 0x141285862: mov rdx, r14
    rdx = v6796;

    // 0x14128589b: or rdi, rax
    rdi = v6946;

    // 0x1412858af: mov rax, rsi
    rax = v6995;

    // 0x1412858c3: or rdi, rax
    rdi = v6999;

    // 0x1412858cb: mov rax, r15
    rax = v5014;

    // 0x1412858d2: mov rdx, r14
    rdx = v6796;

    // 0x14128590b: or rdi, rax
    rdi = v7126;

    // 0x141285915: mov rax, rdx
    rax = v7157;

    // 0x141285929: or rdi, rax
    rdi = v7161;

    // 0x14128596c: or rdi, rax
    rdi = v7270;

    // 0x141285979: mov rdx, rdi
    rdx = v7286;

    // 0x14128597c: xor rdx, rax
    rdx = v7293;

    // 0x141285983: mov rcx, rdx
    rcx = v7304;

    // 0x14128598a: mov r9, rdx
    r9 = v7304;

    // 0x14128599e: mov r8, rdi
    r8 = v7286;

    // 0x1412859a1: xor r8, rsi
    r8 = v7333;

    // 0x1412859a8: mov rcx, r8
    rcx = v7344;

    // 0x1412859af: mov r10, r8
    r10 = v7344;

    // 0x1412859eb: mov rax, rdi
    rax = v7286;

    // 0x1412859ee: xor rax, rsi
    rax = v7429;

    // 0x1412859f5: mov rcx, rax
    rcx = v7440;

    // 0x1412859fc: mov rdx, rax
    rdx = v7440;

    // 0x141285a2d: mov r13, qword ptr [rbp - 0x110]
    r13 = v5875;

    // 0x141285a63: mov rsi, qword ptr [rbp - 0x180]
    rsi = v5097;

    // 0x141285a6f: mov rdx, qword ptr [rbp - 0x188]
    rdx = v5077;

    // 0x141285a7e: mov r8, rdx
    r8 = v7656;

    // 0x141285a9a: mov rax, qword ptr [rbp - 0x198]
    rax = v5163;

    // 0x141285ac8: mov r9, qword ptr [rbp - 0x18]
    r9 = v3752;

    // 0x141285ad2: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3623;

    // 0x141285b8e: mov rax, qword ptr [rbp - 0x170]
    rax = v5783;

    // 0x141285b95: mov rdx, qword ptr [rbp - 0x160]
    rdx = v5823;

    // 0x141285ba1: mov rax, rcx
    rax = v8139;

    // 0x141285ba8: or rsi, rax
    rsi = v8143;

    // 0x141285bab: mov rax, rdx
    rax = v8129;

    // 0x141285bb4: mov rdx, qword ptr [rbp - 0x158]
    rdx = v5877;

    // 0x141285bee: or rsi, rax
    rsi = v8256;

    // 0x141285c05: mov rcx, r8
    rcx = v8298;

    // 0x141285c08: mov r9, r8
    r9 = v8298;

    // 0x141285c23: or rsi, rcx
    rsi = v8315;

    // 0x141285c6a: or rsi, rax
    rsi = v8453;

    // 0x141285c6d: mov rcx, r12
    rcx = v4718;

    // 0x141285c74: mov rax, r13
    rax = v7519;

    // 0x141285c83: mov rcx, r9
    rcx = v8495;

    // 0x141285c97: or rsi, rcx
    rsi = v8499;

    // 0x141285ca1: mov rcx, r12
    rcx = v4718;

    // 0x141285ca8: mov r8, r13
    r8 = v7519;

    // 0x141285ce3: or rsi, rax
    rsi = v8642;

    // 0x141285ce6: mov rdx, r15
    rdx = v5014;

    // 0x141285ced: mov rax, r14
    rax = v6796;

    // 0x141285cfc: mov rdx, r9
    rdx = v8684;

    // 0x141285d10: or rsi, rdx
    rsi = v8688;

    // 0x141285d5d: or rsi, rax
    rsi = v8831;

    // 0x141285d6a: mov rdx, rsi
    rdx = v8838;

    // 0x141285d6d: xor rdx, rax
    rdx = v8845;

    // 0x141285d74: mov rcx, rdx
    rcx = v8856;

    // 0x141285d7b: mov r11, rdx
    r11 = v8856;

    // 0x141285d8f: mov r9, rsi
    r9 = v8838;

    // 0x141285d92: xor r9, r8
    r9 = v8885;

    // 0x141285d99: mov rcx, r9
    rcx = v8896;

    // 0x141285da0: mov r10, r9
    r10 = v8896;

    // 0x141285dd8: mov rax, rsi
    rax = v8838;

    // 0x141285ddb: xor rax, r8
    rax = v8970;

    // 0x141285de2: mov rcx, rax
    rcx = v8981;

    // 0x141285de9: mov rdx, rax
    rdx = v8981;

    // 0x141285e23: mov rdx, rsi
    rdx = v8838;

    // 0x141285e26: xor rdx, rax
    rdx = v9055;

    // 0x141285e2d: mov rcx, rdx
    rcx = v9066;

    // 0x141285e34: mov r8, rdx
    r8 = v9066;

    // 0x141285e67: mov rdx, rdi
    rdx = v7286;

    // 0x141285e6a: xor rdx, rax
    rdx = v9129;

    // 0x141285e71: mov rcx, rdx
    rcx = v9140;

    // 0x141285e78: mov r8, rdx
    r8 = v9140;

    // 0x141285ea0: mov rax, qword ptr [rbp - 0x40]
    rax = v2805;

    // 0x141285eab: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3016;

    // 0x141285ebc: mov r11, qword ptr [rbp - 0xd0]
    r11 = v4681;

    // 0x141285ec3: sub rax, r11
    rax = v9223;

    // 0x141285ef7: mov rax, qword ptr [rbp - 0x128]
    rax = v4658;

    // 0x141285f02: mov r10, rcx
    r10 = v9305;

    // 0x141285f05: add rdx, rax
    rdx = v9243;

    // 0x141285f08: mov rax, qword ptr [rbp - 0x50]
    rax = v4490;

    // 0x141285f0f: add rax, qword ptr [rbp - 0x58]
    rax = v9330;

    // 0x141285f13: add rax, r11
    rax = v9338;

    // 0x141285f1b: add rax, rdx
    rax = v9346;

    // 0x141285f1e: mov rcx, rax
    rcx = v9358;

    // 0x141285f3a: mov rdx, r8
    rdx = v9370;

    // 0x141285f3d: mov r9, r8
    r9 = v9370;

    // 0x141285f52: mov r8, rdx
    r8 = v9422;

    // 0x141285f59: or rax, r8
    rax = v9376;

    // 0x141285f5c: mov r8, r9
    r8 = v9385;

    // 0x141285f87: or rax, r9
    rax = v9495;

    // 0x141285fa2: mov r11, r10
    r11 = v9318;

    // 0x141285fa5: add rdx, rax
    rdx = v9521;

    // 0x141285fb2: mov r10, qword ptr [rbp - 0x88]
    r10 = v4297;

    // 0x141285fbc: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3642;

    // 0x141285fc0: mov rax, rcx
    rax = v9554;

    // 0x141285fe0: mov rax, rcx
    rax = v9554;

    // 0x141285fe3: mov r15, rcx
    r15 = v9554;

    // 0x141285ff6: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3462;

    // 0x141286008: add rax, r9
    rax = v9613;

    // 0x14128600b: mov r13, qword ptr [rbp - 0xa0]
    r13 = v4094;

    // 0x141286016: lea r9, [rbx + r14]
    r9 = v9547;

    // 0x141286045: sub r8, rax
    r8 = v9674;

    // 0x141286059: add r9, r12
    r9 = v9696;

    // 0x14128605c: mov r12, qword ptr [rbp - 0x40]
    r12 = v2805;

    // 0x141286063: add rbx, r14
    rbx = v9718;

    // 0x141286066: add rbx, rax
    rbx = v9726;

    // 0x141286069: mov rax, qword ptr [rbp - 0x10]
    rax = v3359;

    // 0x141286071: add rbx, r9
    rbx = v9734;

    // 0x1412860c0: mov r9, qword ptr [rbp - 0x30]
    r9 = v3642;

    // 0x1412860cb: mov rbx, r9
    rbx = v9822;

    // 0x1412860e2: sub r8, rax
    r8 = v9846;

    // 0x1412860f3: add rbx, r9
    rbx = v9866;

    // 0x141286100: mov r14, qword ptr [rbp - 0x20]
    r14 = v2869;

    // 0x141286108: sub rdx, rbx
    rdx = v9884;

    // 0x14128610b: sub rdx, rax
    rdx = v9906;

    // 0x14128610e: add r15, rax
    r15 = v9892;

    // 0x141286111: add r15, rbx
    r15 = v9922;

    // 0x141286114: mov r12, qword ptr [rbp - 0x10]
    r12 = v3359;

    // 0x14128611c: add r15, rdx
    r15 = v9930;

    // 0x141286168: add rdx, r8
    rdx = v10009;

    // 0x141286172: mov rcx, qword ptr [rbp - 0x50]
    rcx = v9777;

    // 0x141286187: mov r8, rcx
    r8 = v10040;

    // 0x1412861a1: or rdx, r8
    rdx = v10055;

    // 0x1412861a4: mov rax, rcx
    rax = v10040;

    // 0x1412861c6: or rdx, rax
    rdx = v10144;

    // 0x1412861d7: mov r10, rax
    r10 = v10177;

    // 0x1412861ee: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3752;

    // 0x1412861f2: mov r9, rbx
    r9 = v10195;

    // 0x1412861f5: xor r9, r8
    r9 = v10193;

    // 0x1412861fc: mov rcx, r9
    rcx = v10206;

    // 0x141286203: mov rax, r9
    rax = v10206;

    // 0x14128620d: add r10, rdx
    r10 = v10185;

    // 0x141286210: mov r11, r10
    r11 = v10235;

    // 0x141286224: mov r9, rbx
    r9 = v10195;

    // 0x141286227: xor r9, r8
    r9 = v10256;

    // 0x14128622e: mov rcx, r9
    rcx = v10267;

    // 0x141286235: mov rdx, r9
    rdx = v10267;

    // 0x141286260: mov r9, rbx
    r9 = v10195;

    // 0x141286263: xor r9, rax
    r9 = v10323;

    // 0x14128626a: mov rcx, r9
    rcx = v10334;

    // 0x141286271: mov r10, r9
    r10 = v10334;

    // 0x1412862a7: mov r10, r13
    r10 = v9623;

    // 0x1412862c0: mov r8, rbx
    r8 = v10195;

    // 0x1412862c3: xor r8, r11
    r8 = v10429;

    // 0x1412862ca: mov rcx, r8
    rcx = v10440;

    // 0x1412862d1: mov r9, r8
    r9 = v10440;

    // 0x1412862f9: mov r11, r8
    r11 = v10504;

    // 0x141286306: mov r9, rbx
    r9 = v10195;

    // 0x141286309: xor r9, r8
    r9 = v10508;

    // 0x141286310: mov rcx, r9
    rcx = v10519;

    // 0x141286313: mov rbx, r9
    rbx = v10519;

    // 0x14128634f: mov r11, qword ptr [rbp - 0x178]
    r11 = v3003;

    // 0x141286356: mov rdx, r11
    rdx = v10605;

    // 0x141286359: xor rdx, rax
    rdx = t1;

    // 0x14128635c: imul rdx, rax
    rdx = t2;

    // 0x141286360: mov rcx, rdx
    rcx = v10616;

    // 0x141286363: shr rcx, 0x3c
    rcx = t3;

    // 0x141286367: mov r13, rdx
    r13 = v10616;

    // 0x14128636a: shr r13, 0x20
    r13 = t4;

    // 0x14128636e: shr r13, cl
    r13 = t5;

    // 0x14128637b: mov r9, r11
    r9 = v10605;

    // 0x14128637e: xor r9, r8
    r9 = t6;

    // 0x141286381: imul r9, r8
    r9 = t7;

    // 0x141286385: mov rcx, r9
    rcx = v10656;

    // 0x141286388: shr rcx, 0x3c
    rcx = t8;

    // 0x14128638c: mov r14, r9
    r14 = v10656;

    // 0x14128638f: shr r14, 0x20
    r14 = t9;

    // 0x141286393: shr r14, cl
    r14 = t10;

    // 0x141286396: xor r13, rdx
    r13 = t11;

    // 0x141286399: imul r13, rax
    r13 = t12;

    // 0x14128639d: xor r14, r9
    r14 = t13;

    // 0x1412863a0: imul r14, r8
    r14 = t14;

    // 0x1412863a4: xor r14, r13
    r14 = t15;

    // 0x1412863b1: xor rdx, r14
    rdx = t16;

    // 0x1412863be: mov r8, r11
    r8 = v10605;

    // 0x1412863c1: xor r8, rax
    r8 = t17;

    // 0x1412863c4: imul r8, rax
    r8 = t18;

    // 0x1412863c8: mov rcx, r8
    rcx = v10734;

    // 0x1412863cb: shr rcx, 0x3c
    rcx = t19;

    // 0x1412863cf: mov r9, r8
    r9 = v10734;

    // 0x1412863d2: shr r9, 0x20
    r9 = t20;

    // 0x1412863d6: shr r9, cl
    r9 = t21;

    // 0x1412863d9: xor r9, r8
    r9 = t22;

    // 0x1412863dc: imul r9, rax
    r9 = t23;

    // 0x1412863e0: xor r9, r13
    r9 = t24;

    // 0x1412863ed: xor rax, r9
    rax = t25;

    // 0x1412863fa: mov r9, r11
    r9 = v10605;

    // 0x1412863fd: xor r9, r8
    r9 = t26;

    // 0x141286400: imul r9, r8
    r9 = t27;

    // 0x141286404: mov rcx, r9
    rcx = v10801;

    // 0x141286407: shr rcx, 0x3c
    rcx = t28;

    // 0x14128640b: mov r14, r9
    r14 = v10801;

    // 0x14128640e: shr r14, 0x20
    r14 = t29;

    // 0x141286412: shr r14, cl
    r14 = t30;

    // 0x141286415: or rax, rdx
    rax = t31;

    // 0x141286418: xor r14, r9
    r14 = t32;

    // 0x14128641b: imul r14, r8
    r14 = t33;

    // 0x14128641f: xor r14, r13
    r14 = t34;

    // 0x14128642c: xor rcx, r14
    rcx = t35;

    // 0x14128644b: add r15, r12
    r15 = v10586;

    // 0x141286457: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4297;

    // 0x14128645e: mov r9, qword ptr [rbp - 0x20]
    r9 = v2869;

    // 0x141286469: sub r12, r15
    r12 = v10870;

    // 0x141286476: add r14, r12
    r14 = v10927;

    // 0x14128647d: mov rdx, r12
    rdx = v10919;

    // 0x141286480: sub rdx, r14
    rdx = v10941;

    // 0x14128648d: add r15, rdx
    r15 = v10951;

    // 0x14128649c: or rcx, rax
    rcx = t36;

    // 0x1412864a4: sete al
    rax = t37;

    // 0x1412864b8: xor r11, rax
    r11 = t38;

    // 0x1412864bb: imul r11, rax
    r11 = t39;

    // 0x1412864bf: mov rcx, r11
    rcx = v11016;

    // 0x1412864c2: shr rcx, 0x3c
    rcx = t40;

    // 0x1412864c6: mov r8, r11
    r8 = v11016;

    // 0x1412864c9: shr r8, 0x20
    r8 = t41;

    // 0x1412864cd: shr r8, cl
    r8 = t42;

    // 0x1412864d0: xor r8, r11
    r8 = t43;

    // 0x1412864d3: imul r8, rax
    r8 = t44;

    // 0x1412864d7: xor r8, r13
    r8 = t45;

    // 0x1412864e1: add r12, r8
    r12 = v11056;

    // 0x1412864e4: sub r12, r14
    r12 = v11074;

    // 0x1412864e7: sub r12, r15
    r12 = v11082;

    // 0x1412864f4: xor rsi, r13
    rsi = v11098;

    // 0x1412864fb: mov rcx, rsi
    rcx = v11107;

    // 0x141286502: mov r9, rsi
    r9 = v11107;

    // 0x141286516: mov r11, qword ptr [rbp - 0x148]
    r11 = v5470;

    // 0x14128651d: xor r11, rax
    r11 = v11136;

    // 0x141286524: mov rcx, r11
    rcx = v11147;

    // 0x14128652b: mov r8, r11
    r8 = v11147;

    // 0x14128653f: add rbx, r12
    rbx = t46;

    // 0x141286553: mov r11, qword ptr [rbp - 0x88]
    r11 = v4297;

    // 0x141286578: xor rdi, rsi
    rdi = v11240;

    // 0x14128657f: mov rcx, rdi
    rcx = v11249;

    // 0x141286586: mov r12, rdi
    r12 = v11249;

    // 0x1412865ac: mov r8, qword ptr [rbp - 0x80]
    r8 = v10989;

    // 0x1412865b4: sub rdx, r15
    rdx = v10943;

    // 0x1412865b7: sub rdx, rbx
    rdx = v11328;

    // 0x1412865c4: add rsi, rdx
    rsi = v11344;

    // 0x1412865d9: mov r9, r11
    r9 = v11211;

    // 0x1412865dc: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3359;

    // 0x1412865ed: mov r13, rax
    r13 = v11400;

    // 0x1412865f4: sub rdx, rsi
    rdx = v11336;

    // 0x141286601: add rax, rdx
    rax = v11427;

    // 0x141286604: add r10, qword ptr [rbp - 0x1f8]
    r10 = v2792;

    // 0x14128660b: add r10, qword ptr [rbp - 0x30]
    r10 = v11437;

    // 0x14128660f: add r10, r14
    r10 = v11445;

    // 0x141286612: add r10, r15
    r10 = v11453;

    // 0x141286615: add r10, rbx
    r10 = v11461;

    // 0x141286618: add r10, rsi
    r10 = v11469;

    // 0x141286628: mov rdx, qword ptr [rbp - 0x200]
    rdx = v9290;

    // 0x141286639: mov r11, rdx
    r11 = v11504;

    // 0x141286640: add rcx, rax
    rcx = v11487;

    // 0x141286653: mov r15, qword ptr [rbp - 0x218]
    r15 = v4442;

    // 0x14128665a: mov rax, r15
    rax = v11559;

    // 0x141286660: mov rbx, qword ptr [rbp - 0x1a8]
    rbx = v2951;

    // 0x141286667: sub rbx, rax
    rbx = v11570;

    // 0x14128666a: mov r12, qword ptr [rbp - 0xa0]
    r12 = v4094;

    // 0x141286671: mov rcx, qword ptr [rbp - 0x18]
    rcx = v10548;

    // 0x141286675: or r12, rcx
    r12 = v11582;

    // 0x141286678: mov rsi, r12
    rsi = v11584;

    // 0x141286688: mov rdi, r15
    rdi = v11559;

    // 0x14128668e: sub rdi, rax
    rdi = v11616;

    // 0x141286695: sub rdi, rsi
    rdi = v11623;

    // 0x141286698: sub rbx, rsi
    rbx = v11572;

    // 0x1412866a0: add rdx, rdi
    rdx = v11649;

    // 0x1412866a3: sub rbx, rdi
    rbx = v11641;

    // 0x1412866a6: mov rax, qword ptr [rbp - 0xb0]
    rax = v6751;

    // 0x1412866b6: mov r10, r8
    r10 = v11322;

    // 0x1412866b9: or r10, qword ptr [rbp - 0x78]
    r10 = v10961;

    // 0x1412866c1: or r10, r13
    r10 = v11406;

    // 0x1412866c4: or r10, r11
    r10 = v11510;

    // 0x1412866d4: mov r8, rax
    r8 = v11720;

    // 0x1412866d7: xor r8, rdi
    r8 = v11722;

    // 0x1412866de: mov rcx, r8
    rcx = v11733;

    // 0x1412866e5: mov rsi, r8
    rsi = v11733;

    // 0x1412866ef: mov rcx, rbx
    rcx = v11661;

    // 0x1412866f6: add rcx, rdx
    rcx = v11653;

    // 0x141286711: mov r8, rax
    r8 = v11720;

    // 0x141286714: xor r8, rdi
    r8 = v11798;

    // 0x14128671b: mov rcx, r8
    rcx = v11809;

    // 0x141286722: mov rdx, r8
    rdx = v11809;

    // 0x141286740: mov r11, rax
    r11 = v11720;

    // 0x141286743: xor r11, r8
    r11 = v11856;

    // 0x14128674a: mov rcx, r11
    rcx = v11867;

    // 0x141286751: mov rdi, r11
    rdi = v11867;

    // 0x14128677c: xor rax, rsi
    rax = v11923;

    // 0x141286783: mov rcx, rax
    rcx = v11932;

    // 0x14128678a: mov r8, rax
    r8 = v11932;

    // 0x1412867a1: or rcx, rbx
    rcx = v11898;

    // 0x1412867bb: or rax, rcx
    rax = v11970;

    // 0x1412867dd: mov r8, rcx
    r8 = v12030;

    // 0x1412867e0: mov rdi, rcx
    rdi = v12030;

    // 0x1412867e3: xor r8, rsi
    r8 = v12032;

    // 0x1412867ea: mov rcx, r8
    rcx = v12045;

    // 0x1412867f1: mov rdx, r8
    rdx = v12045;

    // 0x14128680c: mov r11, rdi
    r11 = v12036;

    // 0x14128680f: xor r11, r8
    r11 = v12085;

    // 0x141286816: mov rcx, r11
    rcx = v12096;

    // 0x14128681d: mov rsi, r11
    rsi = v12096;

    // 0x14128683b: mov r11, rdi
    r11 = v12036;

    // 0x141286845: xor r11, r8
    r11 = v12143;

    // 0x14128684c: mov rcx, r11
    rcx = v12165;

    // 0x141286853: mov rbx, r11
    rbx = v12165;

    // 0x141286881: or rsi, rcx
    rsi = v12196;

    // 0x14128688e: mov r11, rdi
    r11 = v12036;

    // 0x141286891: xor r11, r8
    r11 = v12237;

    // 0x141286898: mov rcx, r11
    rcx = v12248;

    // 0x14128689f: mov rbx, r11
    rbx = v12248;

    // 0x1412868c4: or rcx, rsi
    rcx = v12230;

    // 0x1412868eb: mov rdx, rax
    rdx = v12362;

    // 0x1412868ee: xor rdx, r8
    rdx = v12364;

    // 0x1412868f5: mov rcx, rdx
    rcx = v12375;

    // 0x1412868fc: mov rsi, rdx
    rsi = v12375;

    // 0x141286913: mov rbx, rax
    rbx = v12362;

    // 0x141286916: xor rbx, r11
    rbx = v12411;

    // 0x14128691d: mov rcx, rbx
    rcx = v12422;

    // 0x141286924: mov rdx, rbx
    rdx = v12422;

    // 0x141286946: mov r11, rax
    r11 = v12362;

    // 0x141286949: xor r11, r8
    r11 = v12473;

    // 0x141286950: mov rcx, r11
    rcx = v12484;

    // 0x141286957: mov rbx, r11
    rbx = v12484;

    // 0x14128695e: shr rbx, cl
    rbx = v12499;

    // 0x141286985: or r8, rcx
    r8 = v12515;

    // 0x141286992: xor rax, rsi
    rax = v12556;

    // 0x141286999: mov rcx, rax
    rcx = v12565;

    // 0x1412869a0: mov r11, rax
    r11 = v12565;

    // 0x1412869c3: or rax, r8
    rax = v12549;

    // 0x1412869e7: mov r11, rax
    r11 = v12663;

    // 0x1412869ea: xor r11, r8
    r11 = v12665;

    // 0x1412869f1: mov rcx, r11
    rcx = v12676;

    // 0x1412869f8: mov rdx, r11
    rdx = v12676;

    // 0x141286a18: mov r11, rax
    r11 = v12663;

    // 0x141286a1b: xor r11, rsi
    r11 = v12731;

    // 0x141286a22: mov rcx, r11
    rcx = v12742;

    // 0x141286a29: mov r8, r11
    r8 = v12742;

    // 0x141286a30: shr r8, cl
    r8 = v12757;

    // 0x141286a47: mov rbx, rax
    rbx = v12663;

    // 0x141286a4a: xor rbx, r11
    rbx = v12789;

    // 0x141286a51: mov rcx, rbx
    rcx = v12800;

    // 0x141286a58: mov rsi, rbx
    rsi = v12800;

    // 0x141286a83: xor rax, r8
    rax = v12856;

    // 0x141286a8a: mov rcx, rax
    rcx = v12865;

    // 0x141286a91: mov r11, rax
    r11 = v12865;

    // 0x141286aa8: or rcx, r14
    rcx = v12831;

    // 0x141286ac4: or rax, rcx
    rax = v12903;

    // 0x141286b05: mov rsi, rcx
    rsi = v13017;

    // 0x141286b34: mov rdx, rsi
    rdx = v13065;

    // 0x141286b37: mov rcx, qword ptr [rbp - 0x118]
    rcx = v2977;

    // 0x141286b3e: mov rsi, rax
    rsi = v13052;

    // 0x141286b41: sub rsi, rcx
    rsi = v13077;

    // 0x141286b44: mov rax, qword ptr [rbp - 0x120]
    rax = v2964;

    // 0x141286b4b: sbb rdx, rax
    rdx = v13073;

    // 0x141286b4e: mov rdi, rdx
    rdi = v13089;

    // 0x141286b91: add rsi, rcx
    rsi = v13075;

    // 0x141286ba5: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v2990;

    // 0x141286bac: mov rdi, qword ptr [rbp - 0x50]
    rdi = v9777;

    // 0x141286bb0: sub rcx, rdi
    rcx = v13234;

    // 0x141286bb6: mov r13, r9
    r13 = v11381;

    // 0x141286bcf: or rdx, r10
    rdx = v11713;

    // 0x141286bd9: mov rax, rcx
    rax = v13238;

    // 0x141286be0: add rax, rdi
    rax = v13236;

    // 0x141286bf6: mov rdi, r15
    rdi = v11559;

    // 0x141286bff: mov rsi, r15
    rsi = v11559;

    // 0x141286c51: or r8, r11
    r8 = v13465;

    // 0x141286ca0: or rax, r11
    rax = v13615;

    // 0x141286ca3: mov rcx, rdi
    rcx = v13347;

    // 0x141286cc5: mov rdx, rdi
    rdx = v13347;

    // 0x141286ccb: or rdx, rcx
    rdx = v13665;

    // 0x141286cce: mov rcx, qword ptr [rbp - 0x1b8]
    rcx = v3029;

    // 0x141286cd5: sub rcx, rax
    rcx = v13690;

    // 0x141286cdc: sub rdx, rax
    rdx = v13683;

    // 0x141286cdf: add rax, r12
    rax = v13700;

    // 0x141286ce2: sub rdx, r12
    rdx = v13704;

    // 0x141286ce5: sub rcx, r12
    rcx = v13692;

    // 0x141286ce8: mov rdi, qword ptr [rbp - 0x40]
    rdi = v10901;

    // 0x141286cf0: add rax, rdx
    rax = v13738;

    // 0x141286cf3: sub rcx, rdx
    rcx = v13728;

    // 0x141286cfa: add rcx, rax
    rcx = v13742;

    // 0x141286d1b: mov r14, qword ptr [rbp - 0x90]
    r14 = v3042;

    // 0x141286d3e: add rbx, rax
    rbx = v13783;

    // 0x141286d64: sub rax, rcx
    rax = v13851;

    // 0x141286d67: mov r10, rcx
    r10 = v13847;

    // 0x141286d8a: mov r11, qword ptr [rbp - 0xf8]
    r11 = v6632;

    // 0x141286da2: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v6751;

    // 0x141286dca: mov rax, r11
    rax = v13974;

    // 0x141286dcd: xor rax, rsi
    rax = v13981;

    // 0x141286dd4: mov rcx, rax
    rcx = v13992;

    // 0x141286ddb: mov rdx, rax
    rdx = v13992;

    // 0x141286df2: mov r9, r11
    r9 = v13974;

    // 0x141286df5: xor r9, r8
    r9 = v14028;

    // 0x141286dfc: mov rcx, r9
    rcx = v14039;

    // 0x141286e03: mov rax, r9
    rax = v14039;

    // 0x141286e25: mov r8, r11
    r8 = v13974;

    // 0x141286e28: xor r8, rsi
    r8 = v14090;

    // 0x141286e2f: mov rcx, r8
    rcx = v14101;

    // 0x141286e36: mov r9, r8
    r9 = v14101;

    // 0x141286e64: or rdx, rcx
    rdx = v14132;

    // 0x141286e71: xor r11, rsi
    r11 = v14173;

    // 0x141286e78: mov rcx, r11
    rcx = v14182;

    // 0x141286e7f: mov r8, r11
    r8 = v14182;

    // 0x141286ea0: mov rsi, r12
    rsi = v13893;

    // 0x141286eae: sub r15, r10
    r15 = v13806;

    // 0x141286eb4: sub r14, rsi
    r14 = v14263;

    // 0x141286ec3: mov r12, qword ptr [rbp - 0x38]
    r12 = v9370;

    // 0x141286ece: add r12, qword ptr [rbp - 0x58]
    r12 = v9762;

    // 0x141286ee3: sub r15, rsi
    r15 = v14317;

    // 0x141286ee6: sub r15, r14
    r15 = v14325;

    // 0x141286ee9: add r12, r15
    r12 = v14333;

    // 0x141286eec: mov r14, r15
    r14 = v14333;

    // 0x141286ef4: or rax, rdx
    rax = v14166;

    // 0x141286efb: mov rcx, qword ptr [rbp - 0x210]
    rcx = v8298;

    // 0x141286f0b: mov rax, qword ptr [rbp - 0x70]
    rax = v8440;

    // 0x141286f2a: mov r8, rcx
    r8 = v14406;

    // 0x141286f2d: mov rbx, rcx
    rbx = v14406;

    // 0x141286f30: xor r8, rdi
    r8 = v14413;

    // 0x141286f37: mov rcx, r8
    rcx = v14426;

    // 0x141286f3e: mov rdx, r8
    rdx = v14426;

    // 0x141286f52: mov r10, rbx
    r10 = v14417;

    // 0x141286f55: xor r10, r9
    r10 = v14455;

    // 0x141286f5c: mov rcx, r10
    rcx = v14466;

    // 0x141286f63: mov rax, r10
    rax = v14466;

    // 0x141286f95: mov r8, rbx
    r8 = v14417;

    // 0x141286f98: xor r8, rdx
    r8 = v14533;

    // 0x141286f9f: mov rcx, r8
    rcx = v14544;

    // 0x141286fa6: mov r9, r8
    r9 = v14544;

    // 0x141286fc7: or rdx, rdi
    rdx = v14526;

    // 0x141286fd4: xor rbx, rdi
    rbx = v14607;

    // 0x141286fdb: mov rcx, rbx
    rcx = v14616;

    // 0x141286fe2: mov r8, rbx
    r8 = v14616;

    // 0x141286fe9: shr r8, cl
    r8 = v14631;

    // 0x141287003: or rax, rdx
    rax = v14600;

    // 0x141287018: mov rbx, qword ptr [rbp - 0x248]
    rbx = v5306;

    // 0x141287046: mov r8, rbx
    r8 = v14750;

    // 0x141287049: xor r8, rdi
    r8 = v14757;

    // 0x141287050: mov rcx, r8
    rcx = v14768;

    // 0x141287057: mov rax, r8
    rax = v14768;

    // 0x14128705e: shr rax, cl
    rax = v14783;

    // 0x141287072: mov r8, rbx
    r8 = v14750;

    // 0x141287075: xor r8, rdi
    r8 = v14808;

    // 0x14128707c: mov rcx, r8
    rcx = v14819;

    // 0x141287083: mov r9, r8
    r9 = v14819;

    // 0x14128708a: shr r9, cl
    r9 = v14834;

    // 0x1412870ae: mov r9, rbx
    r9 = v14750;

    // 0x1412870b1: xor r9, r8
    r9 = v14875;

    // 0x1412870b8: mov rcx, r9
    rcx = v14886;

    // 0x1412870bf: mov r10, r9
    r10 = v14886;

    // 0x1412870ea: xor rbx, r9
    rbx = v14942;

    // 0x1412870f1: mov rcx, rbx
    rcx = v14951;

    // 0x1412870f8: mov r10, rbx
    r10 = v14951;

    // 0x141287102: or r8, rdi
    r8 = v14868;

    // 0x141287121: or rax, r8
    rax = v14980;

    // 0x141287127: mov rax, qword ptr [rbp - 0x220]
    rax = v7113;

    // 0x141287137: mov r10, qword ptr [rbp - 0x240]
    r10 = v6271;

    // 0x141287165: mov rax, r10
    rax = v15107;

    // 0x141287168: xor rax, rdi
    rax = v15114;

    // 0x14128716f: mov rcx, rax
    rcx = v15125;

    // 0x141287176: mov rsi, rax
    rsi = v15125;

    // 0x14128718d: mov r9, r10
    r9 = v15107;

    // 0x141287190: xor r9, r8
    r9 = v15161;

    // 0x141287197: mov rcx, r9
    rcx = v15172;

    // 0x14128719e: mov rax, r9
    rax = v15172;

    // 0x1412871c0: mov r8, r10
    r8 = v15107;

    // 0x1412871c3: xor r8, rdi
    r8 = v15223;

    // 0x1412871ca: mov rcx, r8
    rcx = v15234;

    // 0x1412871d1: mov r9, r8
    r9 = v15234;

    // 0x1412871ff: or rsi, rcx
    rsi = v15265;

    // 0x14128720c: xor r10, rdi
    r10 = v15306;

    // 0x141287213: mov rcx, r10
    rcx = v15315;

    // 0x14128721a: mov r8, r10
    r8 = v15315;

    // 0x141287240: or rax, rsi
    rax = v15299;

    // 0x141287246: mov rax, qword ptr [rbp - 0x230]
    rax = v6933;

    // 0x141287263: mov rsi, rax
    rsi = v15411;

    // 0x141287266: xor rsi, r8
    rsi = v15413;

    // 0x14128726d: mov rcx, rsi
    rcx = v15424;

    // 0x141287274: mov rdi, rsi
    rdi = v15424;

    // 0x14128728b: mov r10, rax
    r10 = v15411;

    // 0x14128728e: xor r10, r9
    r10 = v15460;

    // 0x141287295: mov rcx, r10
    rcx = v15471;

    // 0x14128729c: mov rsi, r10
    rsi = v15471;

    // 0x1412872be: mov r9, rax
    r9 = v15411;

    // 0x1412872c1: xor r9, r8
    r9 = v15522;

    // 0x1412872c8: mov rcx, r9
    rcx = v15533;

    // 0x1412872cf: mov r10, r9
    r10 = v15533;

    // 0x1412872fd: or rdi, rcx
    rdi = v15564;

    // 0x14128730a: xor rax, r8
    rax = v15605;

    // 0x141287311: mov rcx, rax
    rcx = v15614;

    // 0x141287318: mov r9, rax
    r9 = v15614;

    // 0x141287340: or rax, rdi
    rax = v15598;

    // 0x141287346: mov r11, rcx
    r11 = v15698;

    // 0x141287369: mov rdi, rax
    rdi = v15730;

    // 0x14128736c: xor rdi, rsi
    rdi = v15732;

    // 0x141287373: mov rcx, rdi
    rcx = v15743;

    // 0x14128737a: mov r8, rdi
    r8 = v15743;

    // 0x141287395: mov r9, rax
    r9 = v15730;

    // 0x141287398: xor r9, rdi
    r9 = v15783;

    // 0x14128739f: mov rcx, r9
    rcx = v15794;

    // 0x1412873a6: mov rsi, r9
    rsi = v15794;

    // 0x1412873d1: mov r9, rax
    r9 = v15730;

    // 0x1412873d4: xor r9, r8
    r9 = v15850;

    // 0x1412873db: mov rcx, r9
    rcx = v15861;

    // 0x1412873e2: mov r10, r9
    r10 = v15861;

    // 0x14128740d: xor rax, r9
    rax = v15917;

    // 0x141287414: mov rcx, rax
    rcx = v15926;

    // 0x14128741b: mov r10, rax
    r10 = v15926;

    // 0x141287425: or r8, rdi
    r8 = v15843;

    // 0x141287449: or rax, r8
    rax = v15955;

    // 0x14128744f: mov r10, rcx
    r10 = v16019;

    // 0x141287463: mov r9, qword ptr [rbp - 0x130]
    r9 = v6090;

    // 0x14128746a: mov rsi, r9
    rsi = v16036;

    // 0x14128746d: xor rsi, rdx
    rsi = v16034;

    // 0x141287474: mov rcx, rsi
    rcx = v16047;

    // 0x14128747b: mov rax, rsi
    rax = v16047;

    // 0x141287496: mov rsi, r9
    rsi = v16036;

    // 0x141287499: xor rsi, rdx
    rsi = v16087;

    // 0x1412874a0: mov rcx, rsi
    rcx = v16098;

    // 0x1412874a7: mov rdi, rsi
    rdi = v16098;

    // 0x1412874d2: mov rdi, r9
    rdi = v16036;

    // 0x1412874d5: xor rdi, rsi
    rdi = v16154;

    // 0x1412874dc: mov rcx, rdi
    rcx = v16165;

    // 0x1412874e3: mov r8, rdi
    r8 = v16165;

    // 0x14128750e: mov r8, r9
    r8 = v16036;

    // 0x141287511: xor r8, rdi
    r8 = v16221;

    // 0x141287518: mov rcx, r8
    rcx = v16232;

    // 0x14128751b: mov r9, r8
    r9 = v16232;

    // 0x141287529: or rsi, rdx
    rsi = v16147;

    // 0x14128754d: or rax, rsi
    rax = v16261;

    // 0x141287553: mov r11, rcx
    r11 = v16325;

    // 0x14128755d: mov rax, qword ptr [rbp - 0x100]
    rax = v8818;

    // 0x14128757a: mov r8, rax
    r8 = v16357;

    // 0x14128757d: xor r8, rdi
    r8 = v16359;

    // 0x141287584: mov rcx, r8
    rcx = v16370;

    // 0x14128758b: mov rsi, r8
    rsi = v16370;

    // 0x14128759f: mov r9, qword ptr [rbp - 0xe8]
    r9 = v9944;

    // 0x1412875a6: mov r10, qword ptr [rbp - 0xd8]
    r10 = v10021;

    // 0x1412875b1: mov rcx, qword ptr [rbp - 0x58]
    rcx = v9762;

    // 0x1412875bc: mov r10, qword ptr [rbp - 0xd0]
    r10 = v10390;

    // 0x1412875d8: mov r9, rax
    r9 = v16357;

    // 0x1412875db: xor r9, rdi
    r9 = v16437;

    // 0x1412875e2: mov rcx, r9
    rcx = v16448;

    // 0x1412875e9: mov r8, r9
    r8 = v16448;

    // 0x141287607: mov r10, rax
    r10 = v16357;

    // 0x14128760a: xor r10, r9
    r10 = v16495;

    // 0x141287611: mov rcx, r10
    rcx = v16506;

    // 0x141287618: mov rdi, r10
    rdi = v16506;

    // 0x141287643: xor rax, r8
    rax = v16562;

    // 0x14128764a: mov rcx, rax
    rcx = v16571;

    // 0x141287651: mov r9, rax
    r9 = v16571;

    // 0x141287668: or rcx, rbx
    rcx = v16537;

    // 0x14128768a: or rax, rcx
    rax = v16609;

    // 0x141287691: mov r13, rsi
    r13 = v16666;

    // 0x1412876a2: mov r11, qword ptr [rbp - 0x250]
    r11 = v7676;

    // 0x1412876a9: mov r8, r11
    r8 = v16683;

    // 0x1412876ac: xor r8, rdi
    r8 = v16681;

    // 0x1412876b3: mov rcx, r8
    rcx = v16694;

    // 0x1412876ba: mov rsi, r8
    rsi = v16694;

    // 0x1412876ce: mov r10, r11
    r10 = v16683;

    // 0x1412876d1: xor r10, r9
    r10 = v16723;

    // 0x1412876d8: mov rcx, r10
    rcx = v16734;

    // 0x1412876df: mov rax, r10
    rax = v16734;

    // 0x141287711: mov r8, r11
    r8 = v16683;

    // 0x141287714: xor r8, rsi
    r8 = v16801;

    // 0x14128771b: mov rcx, r8
    rcx = v16812;

    // 0x141287722: mov r9, r8
    r9 = v16812;

    // 0x141287743: or rsi, rdi
    rsi = v16794;

    // 0x141287750: mov r9, r11
    r9 = v16683;

    // 0x141287753: xor r9, rdi
    r9 = v16875;

    // 0x14128775a: mov rcx, r9
    rcx = v16886;

    // 0x141287761: mov r8, r9
    r8 = v16886;

    // 0x14128778c: or rax, rsi
    rax = v16868;

    // 0x1412877b1: mov r10, qword ptr [rbp - 0x1a0]
    r10 = v4890;

    // 0x1412877b8: mov rsi, r10
    rsi = v17001;

    // 0x1412877bb: xor rsi, rdx
    rsi = v16999;

    // 0x1412877c2: mov rcx, rsi
    rcx = v17012;

    // 0x1412877c9: mov rax, rsi
    rax = v17012;

    // 0x1412877dd: mov r8, r10
    r8 = v17001;

    // 0x1412877e0: xor r8, rdi
    r8 = v17041;

    // 0x1412877e7: mov rcx, r8
    rcx = v17052;

    // 0x1412877ee: mov r9, r8
    r9 = v17052;

    // 0x141287820: mov rdi, r10
    rdi = v17001;

    // 0x141287823: xor rdi, rdx
    rdi = v17119;

    // 0x14128782a: mov rcx, rdi
    rcx = v17130;

    // 0x141287831: mov r8, rdi
    r8 = v17130;

    // 0x141287852: or rdx, rsi
    rdx = v17112;

    // 0x14128785f: mov r8, r10
    r8 = v17001;

    // 0x141287862: xor r8, rsi
    r8 = v17193;

    // 0x141287869: mov rcx, r8
    rcx = v17204;

    // 0x141287870: mov rdi, r8
    rdi = v17204;

    // 0x141287894: or rax, rdx
    rax = v17186;

    // 0x14128789b: mov rax, qword ptr [rbp - 0x258]
    rax = v7257;

    // 0x1412878b8: mov rdi, rax
    rdi = v17293;

    // 0x1412878bb: xor rdi, rdx
    rdi = v17295;

    // 0x1412878c2: mov rcx, rdi
    rcx = v17306;

    // 0x1412878c9: mov rsi, rdi
    rsi = v17306;

    // 0x1412878d0: shr rsi, cl
    rsi = v17321;

    // 0x1412878da: mov rdx, rax
    rdx = v17293;

    // 0x1412878e7: xor rdx, r8
    rdx = v17348;

    // 0x1412878ee: mov rcx, rdx
    rcx = v17357;

    // 0x1412878f5: mov rdi, rdx
    rdi = v17357;

    // 0x141287913: mov r10, rax
    r10 = v17293;

    // 0x141287916: xor r10, r9
    r10 = v17404;

    // 0x14128791d: mov rcx, r10
    rcx = v17415;

    // 0x141287924: mov rdx, r10
    rdx = v17415;

    // 0x14128794f: xor rax, rdi
    rax = v17471;

    // 0x141287956: mov rcx, rax
    rcx = v17480;

    // 0x14128795d: mov r9, rax
    r9 = v17480;

    // 0x141287974: or rcx, rbx
    rcx = v17446;

    // 0x141287996: or rax, rcx
    rax = v17518;

    // 0x1412879bb: mov r10, rax
    r10 = v17603;

    // 0x1412879be: xor r10, r9
    r10 = v17605;

    // 0x1412879c5: mov rcx, r10
    rcx = v17616;

    // 0x1412879cc: mov rsi, r10
    rsi = v17616;

    // 0x1412879d3: shr rsi, cl
    rsi = v17631;

    // 0x1412879ec: mov r10, rax
    r10 = v17603;

    // 0x1412879ef: xor r10, rdx
    r10 = v17670;

    // 0x1412879f6: mov rcx, r10
    rcx = v17681;

    // 0x1412879fd: mov r9, r10
    r9 = v17681;

    // 0x141287a1b: mov rbx, rax
    rbx = v17603;

    // 0x141287a1e: xor rbx, r10
    rbx = v17728;

    // 0x141287a25: mov rcx, rbx
    rcx = v17739;

    // 0x141287a2c: mov rdx, rbx
    rdx = v17739;

    // 0x141287a57: xor rax, r9
    rax = v17795;

    // 0x141287a5e: mov rcx, rax
    rcx = v17804;

    // 0x141287a65: mov r10, rax
    r10 = v17804;

    // 0x141287a7c: or rcx, r13
    rcx = v17770;

    // 0x141287a96: or rax, rcx
    rax = v17842;

    // 0x141287ac6: mov r9, rax
    r9 = v17925;

    // 0x141287ac9: xor r9, rdx
    r9 = v17927;

    // 0x141287ad0: mov rcx, r9
    rcx = v17938;

    // 0x141287ad7: mov rdi, r9
    rdi = v17938;

    // 0x141287aeb: mov rbx, rax
    rbx = v17925;

    // 0x141287aee: xor rbx, r10
    rbx = v17967;

    // 0x141287af5: mov rcx, rbx
    rcx = v17978;

    // 0x141287afc: mov r13, rbx
    r13 = v17978;

    // 0x141287b2e: mov r10, rax
    r10 = v17925;

    // 0x141287b31: xor r10, rdx
    r10 = v18045;

    // 0x141287b38: mov rcx, r10
    rcx = v18056;

    // 0x141287b3f: mov rbx, r10
    rbx = v18056;

    // 0x141287b60: or rdx, r9
    rdx = v18038;

    // 0x141287b6d: xor rax, r9
    rax = v18119;

    // 0x141287b74: mov rcx, rax
    rcx = v18128;

    // 0x141287b7b: mov r10, rax
    r10 = v18128;

    // 0x141287b9f: or rax, rdx
    rax = v18112;

    // 0x141287bc6: mov r10, rax
    r10 = v18224;

    // 0x141287bc9: xor r10, r9
    r10 = v18226;

    // 0x141287bd0: mov rcx, r10
    rcx = v18237;

    // 0x141287bd7: mov rdx, r10
    rdx = v18237;

    // 0x141287bf9: mov r10, rax
    r10 = v18224;

    // 0x141287bfc: xor r10, r9
    r10 = v18291;

    // 0x141287c03: mov rcx, r10
    rcx = v18302;

    // 0x141287c0a: mov rsi, r10
    rsi = v18302;

    // 0x141287c28: mov rbx, rax
    rbx = v18224;

    // 0x141287c2b: xor rbx, r10
    rbx = v18349;

    // 0x141287c32: mov rcx, rbx
    rcx = v18360;

    // 0x141287c39: mov r9, rbx
    r9 = v18360;

    // 0x141287c64: xor rax, rdx
    rax = v18416;

    // 0x141287c6b: mov rcx, rax
    rcx = v18425;

    // 0x141287c72: mov r10, rax
    r10 = v18425;

    // 0x141287c89: or rcx, rdi
    rcx = v18391;

    // 0x141287ca3: or rax, rcx
    rax = v18463;

    // 0x141287cbf: mov rax, qword ptr [rbp - 0x160]
    rax = v8243;

    // 0x141287cdc: mov rbx, rsi
    rbx = v18552;

    // 0x141287cdf: xor rbx, r9
    rbx = v18554;

    // 0x141287ce6: mov rcx, rbx
    rcx = v18565;

    // 0x141287ced: mov rdi, rbx
    rdi = v18565;

    // 0x141287d01: mov rdx, rsi
    rdx = v18552;

    // 0x141287d04: xor rdx, r13
    rdx = v18594;

    // 0x141287d0b: mov rcx, rdx
    rcx = v18605;

    // 0x141287d12: mov rax, rdx
    rax = v18605;

    // 0x141287d44: mov r9, rsi
    r9 = v18552;

    // 0x141287d47: xor r9, rdi
    r9 = v18672;

    // 0x141287d4e: mov rcx, r9
    rcx = v18683;

    // 0x141287d55: mov rbx, r9
    rbx = v18683;

    // 0x141287d76: or rdi, rdx
    rdi = v18665;

    // 0x141287d83: xor rsi, rdx
    rsi = v18746;

    // 0x141287d8a: mov rcx, rsi
    rcx = v18755;

    // 0x141287d91: mov r9, rsi
    r9 = v18755;

    // 0x141287db5: or rax, rdi
    rax = v18739;

    // 0x141287dbc: mov rax, qword ptr [rbp - 0x158]
    rax = v8629;

    // 0x141287dd9: mov rsi, rdi
    rsi = v18844;

    // 0x141287ddc: xor rsi, rax
    rsi = v18846;

    // 0x141287de3: mov rcx, rsi
    rcx = v18857;

    // 0x141287dea: mov rdx, rsi
    rdx = v18857;

    // 0x141287e0e: mov r8, rdi
    r8 = v18844;

    // 0x141287e11: xor r8, rax
    r8 = v18913;

    // 0x141287e18: mov rcx, r8
    rcx = v18924;

    // 0x141287e1f: mov rsi, r8
    rsi = v18924;

    // 0x141287e26: shr rsi, cl
    rsi = v18939;

    // 0x141287e3d: mov r13, rdi
    r13 = v18844;

    // 0x141287e40: xor r13, r9
    r13 = v18971;

    // 0x141287e47: mov rcx, r13
    rcx = v18982;

    // 0x141287e4e: mov rax, r13
    rax = v18982;

    // 0x141287e79: xor rdi, rdx
    rdi = v19038;

    // 0x141287e80: mov rcx, rdi
    rcx = v19047;

    // 0x141287e87: mov r9, rdi
    r9 = v19047;

    // 0x141287e9e: or rcx, r8
    rcx = v19013;

    // 0x141287ebb: or rax, rcx
    rax = v19085;

    // 0x141287ee2: sub r14, r12
    r14 = v14349;

    // 0x141287ee8: mov rax, qword ptr [rbp - 0x50]
    rax = v13847;

    // 0x141287eec: add rax, qword ptr [rbp - 0xf0]
    rax = v13820;

    // 0x141287ef3: add rax, qword ptr [rbp - 0xf8]
    rax = v19191;

    // 0x141287efa: add rax, qword ptr [rbp - 0x90]
    rax = v19199;

    // 0x141287f01: add rax, r12
    rax = v19207;

    // 0x141287f11: mov rax, qword ptr [rbp - 0x28]
    rax = v11504;

    // 0x141287f19: add r15, r14
    r15 = v19225;

    // 0x141287f1c: mov rdx, rax
    rdx = v19233;

    // 0x141287f1f: mov rsi, rax
    rsi = v19233;

    // 0x141287f22: mov rcx, qword ptr [rbp - 0x20]
    rcx = v11400;

    // 0x141287f26: or rdx, rcx
    rdx = v19251;

    // 0x141287f3a: mov rax, qword ptr [rbp - 0x270]
    rax = v3055;

    // 0x141287f41: imul rdi, rax
    rdi = t47;

    // 0x141287f49: add rdi, rax
    rdi = v19273;

    // 0x141287f4c: mov rdx, qword ptr [rbp - 0x10]
    rdx = v13327;

    // 0x141287f50: or rdx, qword ptr [rbp - 0x98]
    rdx = v2837;

    // 0x141287f57: or rdx, rcx
    rdx = v19293;

    // 0x141287f5a: or rdx, qword ptr [rbp - 0x30]
    rdx = v19300;

    // 0x141287f5e: mov rax, qword ptr [rbp - 0x278]
    rax = v3081;

    // 0x141287f65: mov rcx, qword ptr [rbp - 0x268]
    rcx = v4232;

    // 0x141287f6c: sub rax, rcx
    rax = v19314;

    // 0x141287f6f: or rdx, rsi
    rdx = v19307;

    // 0x141287f72: imul rdx, rax
    rdx = v19318;

    // 0x141287f76: add rdx, rcx
    rdx = v19333;

    // 0x141287f87: mov rsi, qword ptr [rbp - 0x88]
    rsi = v13927;

    // 0x141287f8e: mov r9, rsi
    r9 = v19358;

    // 0x141287f91: xor r9, rdx
    r9 = v19356;

    // 0x141287f98: mov rcx, r9
    rcx = v19369;

    // 0x141287f9f: mov rax, r9
    rax = v19369;

    // 0x141287fd2: mov r9, rsi
    r9 = v19358;

    // 0x141287fd5: xor r9, rdx
    r9 = v19429;

    // 0x141287fdc: mov rcx, r9
    rcx = v19440;

    // 0x141287fe3: mov rbx, r9
    rbx = v19440;

    // 0x14128800e: mov rbx, rsi
    rbx = v19358;

    // 0x141288011: xor rbx, r9
    rbx = v19496;

    // 0x141288018: mov rcx, rbx
    rcx = v19507;

    // 0x14128801f: mov r14, rbx
    r14 = v19507;

    // 0x14128804a: xor rsi, r9
    rsi = v19563;

    // 0x141288051: mov rcx, rsi
    rcx = v19572;

    // 0x141288058: mov r14, rsi
    r14 = v19572;

    // 0x141288062: or rbx, rdx
    rbx = v19489;

    // 0x14128807c: or rax, rbx
    rax = v19601;

    // 0x141288083: mov rax, qword ptr [rbp - 0x70]
    rax = v8440;

    // 0x14128809e: mov r9, r14
    r9 = v19661;

    // 0x1412880a1: xor r9, rax
    r9 = v19663;

    // 0x1412880a8: mov rcx, r9
    rcx = v19674;

    // 0x1412880af: mov r12, r9
    r12 = v19674;

    // 0x1412880c0: mov r9, r14
    r9 = v19661;

    // 0x1412880cd: xor r9, rdx
    r9 = v19716;

    // 0x1412880d4: mov rcx, r9
    rcx = v19725;

    // 0x1412880db: mov rax, r9
    rax = v19725;

    // 0x1412880f9: mov r13, r14
    r13 = v19661;

    // 0x1412880fc: xor r13, r9
    r13 = v19772;

    // 0x141288103: mov rcx, r13
    rcx = v19783;

    // 0x14128810a: mov rbx, r13
    rbx = v19783;

    // 0x141288135: xor r14, r9
    r14 = v19839;

    // 0x14128813c: mov rcx, r14
    rcx = v19848;

    // 0x141288143: mov r12, r14
    r12 = v19848;

    // 0x14128815a: or rcx, rdx
    rcx = v19814;

    // 0x141288179: or rax, rcx
    rax = v19886;

    // 0x14128818c: mov r13, qword ptr [rbp - 0xb0]
    r13 = v14707;

    // 0x141288193: mov rbx, r13
    rbx = v19953;

    // 0x141288196: xor rbx, r9
    rbx = v19951;

    // 0x14128819d: mov rcx, rbx
    rcx = v19964;

    // 0x1412881a4: mov r14, rbx
    r14 = v19964;

    // 0x1412881c5: mov r9, r13
    r9 = v19953;

    // 0x1412881c8: xor r9, rsi
    r9 = v20014;

    // 0x1412881cf: mov rcx, r9
    rcx = v20025;

    // 0x1412881d6: mov rdx, r9
    rdx = v20025;

    // 0x1412881f4: mov r9, r13
    r9 = v19953;

    // 0x1412881f7: xor r9, rsi
    r9 = v20072;

    // 0x1412881fe: mov rcx, r9
    rcx = v20083;

    // 0x141288205: mov rbx, r9
    rbx = v20083;

    // 0x141288230: mov r14, r13
    r14 = v19953;

    // 0x141288233: xor r14, rsi
    r14 = v20139;

    // 0x14128823a: mov rcx, r14
    rcx = v20150;

    // 0x141288241: mov r9, r14
    r9 = v20150;

    // 0x141288258: or rcx, r12
    rcx = v20114;

    // 0x141288274: or rdx, rcx
    rdx = v20188;

    // 0x14128828f: mov r12, qword ptr [rbp - 0x68]
    r12 = v15064;

    // 0x141288293: mov r9, r12
    r9 = v20256;

    // 0x141288296: xor r9, rdx
    r9 = v20254;

    // 0x14128829d: mov rcx, r9
    rcx = v20267;

    // 0x1412882a4: mov r14, r9
    r14 = v20267;

    // 0x1412882c1: mov rsi, r12
    rsi = v20256;

    // 0x1412882c4: xor rsi, rdx
    rsi = v20315;

    // 0x1412882cb: mov rcx, rsi
    rcx = v20326;

    // 0x1412882d2: mov r9, rsi
    r9 = v20326;

    // 0x1412882f3: mov rdx, r12
    rdx = v20256;

    // 0x141288300: xor rdx, rbx
    rdx = v20384;

    // 0x141288307: mov rcx, rdx
    rcx = v20393;

    // 0x14128830e: mov r9, rdx
    r9 = v20393;

    // 0x14128832f: or rdx, rsi
    rdx = v20375;

    // 0x14128833c: mov r9, r12
    r9 = v20256;

    // 0x14128833f: xor r9, rsi
    r9 = v20456;

    // 0x141288346: mov rcx, r9
    rcx = v20467;

    // 0x141288349: mov rbx, r9
    rbx = v20467;

    // 0x141288370: or rcx, rdx
    rcx = v20449;

    // 0x141288373: mov r12, qword ptr [rbp - 0x280]
    r12 = v2673;

    // 0x14128837a: mov rbx, qword ptr [rbp - 0x128]
    rbx = v11523;

    // 0x141288385: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v11768;

    // 0x141288391: mov rcx, qword ptr [rbp - 0x108]
    rcx = v13215;

    // 0x14128839d: mov rcx, qword ptr [rbp - 0x118]
    rcx = v13196;

    // 0x1412883a9: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v13308;

    // 0x1412883b5: mov rcx, qword ptr [rbp - 0x1b8]
    rcx = v13762;

    // 0x1412883e4: mov rcx, qword ptr [rbp - 0x60]
    rcx = v15698;

    // 0x1412883fb: and rax, rcx
    rax = v20689;

    // 0x1412883fe: mov rcx, qword ptr [rbp - 0x140]
    rcx = v16019;

    // 0x141288418: and rax, rcx
    rax = v20722;

    // 0x14128841b: mov rcx, qword ptr [rbp - 0x138]
    rcx = v16325;

    // 0x141288435: and rax, rcx
    rax = v20755;

    // 0x141288438: mov rcx, qword ptr [rbp - 0x58]
    rcx = v16666;

    // 0x141288459: mov r14, rax
    r14 = v20781;

    // 0x14128845c: mov rdi, qword ptr [rbp - 0x98]
    rdi = v19400;

    // 0x14128846f: mov r15, rsi
    r15 = v20829;

    // 0x141288472: and r15, rdx
    r15 = v20837;

    // 0x141288478: mov rcx, r14
    rcx = v20821;

    // 0x14128847e: sbb rsi, -1
    rsi = v20829;

    // 0x1412884ae: mov rax, qword ptr [rbp - 0x190]
    rax = v18506;

    // 0x1412884e6: and r9, r11
    r9 = v21003;

    // 0x1412884f6: mov rax, r15
    rax = v20841;

    // 0x141288500: and rsi, rdx
    rsi = v20837;

    // 0x14128852c: mov rax, rcx
    rax = v20857;

    // 0x14128853c: mov rdx, qword ptr [rbp - 0x288]
    rdx = v3107;

    // 0x141288543: sub rax, rdx
    rax = v21115;

    // 0x141288546: mov rcx, qword ptr [rbp - 0x290]
    rcx = v3094;

    // 0x14128854d: sbb r9, rcx
    r9 = v21132;

    // 0x141288550: mov rsi, qword ptr [rbp - 0x10]
    rsi = v19337;

    // 0x14128855c: mov r8, qword ptr [rbp - 0xa8]
    r8 = v13170;

    // 0x14128856b: add rax, rdx
    rax = v21140;

    // 0x141288581: mov rax, qword ptr [rbp - 0x298]
    rax = v3120;

    // 0x141288588: mov rcx, qword ptr [rbp - 0x38]
    rcx = v9370;

    // 0x14128858c: sub rax, rcx
    rax = v21221;

    // 0x141288597: add rax, rcx
    rax = v21223;

    // 0x14128859a: mov rsi, rax
    rsi = v21237;

    // 0x1412885a7: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3623;

    // 0x1412885ae: mov rax, rdi
    rax = v21249;

    // 0x1412885c2: add rdx, rcx
    rdx = v21260;

    // 0x1412885c5: mov rdi, qword ptr [rbp - 0x2a0]
    rdi = v3146;

    // 0x1412885cc: sub rax, rdi
    rax = v21253;

    // 0x1412885cf: mov rcx, qword ptr [rbp - 0x2a8]
    rcx = v3133;

    // 0x1412885d6: sbb rdx, rcx
    rdx = v21264;

    // 0x1412885e1: add rax, rdi
    rax = v21272;

    // 0x141288609: mov r8, qword ptr [rbp - 0x78]
    r8 = v10961;

    // 0x14128861b: add rax, rcx
    rax = v21357;

    // 0x14128861e: add rax, qword ptr [rbp - 0x178]
    rax = t48;

    // 0x141288625: mov r10, qword ptr [rbp - 0x80]
    r10 = v10989;

    // 0x14128862d: sub rcx, rax
    rcx = v21353;

    // 0x141288630: mov rsi, qword ptr [rbp - 0x150]
    rsi = v11278;

    // 0x141288637: add rsi, rcx
    rsi = v21389;

    // 0x141288653: sub rcx, rdx
    rcx = v21381;

    // 0x141288660: add rsi, rcx
    rsi = v21429;

    // 0x141288676: add rcx, qword ptr [rbp - 0x1f8]
    rcx = v2792;

    // 0x14128867d: add rcx, rax
    rcx = v21449;

    // 0x141288680: add rcx, rdx
    rcx = v21457;

    // 0x141288690: add rax, rsi
    rax = v21475;

    // 0x1412886ad: mov rax, qword ptr [rbp - 0xa0]
    rax = v4094;

    // 0x1412886d0: add rax, rdi
    rax = v21526;

    // 0x1412886d8: sub rdi, rax
    rdi = v21522;

    // 0x1412886e5: add rcx, rdi
    rcx = v21548;

    // 0x1412886ed: sub rdi, rcx
    rdi = v21540;

    // 0x1412886fa: add rdx, rdi
    rdx = v21570;

    // 0x141288701: sub rdi, rdx
    rdi = v21562;

    // 0x14128870e: add rsi, rdi
    rsi = v21592;

    // 0x141288715: sub rdi, rsi
    rdi = v21584;

    // 0x141288718: mov r8, rdi
    r8 = v21606;

    // 0x141288725: add rdi, r8
    rdi = v21616;

    // 0x141288730: mov r8, r9
    r8 = v21518;

    // 0x141288733: add r8, qword ptr [rbp - 0xb8]
    r8 = v3016;

    // 0x14128873a: add r8, rax
    r8 = v21632;

    // 0x14128873d: add r8, rcx
    r8 = v21640;

    // 0x141288740: add r8, rdx
    r8 = v21648;

    // 0x141288743: add r8, rsi
    r8 = v21656;

    // 0x141288746: add r8, rdi
    r8 = v21664;

    // 0x141288760: pop rbp
    rbp = v2057;

    // 0x140465485: mov rsp, r12
    rsp = v20537;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v20552;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v20591;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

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
    r9 = v20604;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v19239;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v19283;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v21160;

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
    rdx = v21245;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v21730;

    // 0x14014ff7b: mov rax, rcx
    rax = v21724;

    // 0x14014ff88: mov r10, rsi
    r10 = v21858;

    // 0x14014ff8b: imul r10, r8
    r10 = 0x0;

    // 0x14014ff8f: mov rbx, r10
    rbx = v21866;

    // 0x14014ff96: mov rcx, r10
    rcx = v21866;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v21780;

    // 0x14014ffa3: xor rbx, r10
    rbx = v21888;

    // 0x14014ffaa: xor rbx, rsi
    rbx = v21904;

    // 0x14014ffb1: or rax, r9
    rax = v21754;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffe8: xor rcx, rsi
    rcx = v21953;

    // 0x14014ffeb: xor rcx, rdx
    rcx = v21955;

    // 0x140150003: sub r9, rdx
    r9 = v21975;

    // 0x140150006: mov rdx, rax
    rdx = v21922;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t49;
    *(uint8_t*)0x7fff001fee4e = t50;
    *(uint8_t*)0x7fff001fee4d = t51;
    *(uint8_t*)0x7fff001fee4c = t52;
    *(uint8_t*)0x7fff001fee4b = t53;
    *(uint8_t*)0x7fff001fee4a = t54;
    *(uint8_t*)0x7fff001fee49 = t55;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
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
    *(uint8_t*)0x7fff001fee77 = t56;
    *(uint8_t*)0x7fff001fee76 = t57;
    *(uint8_t*)0x7fff001fee75 = t58;
    *(uint8_t*)0x7fff001fee74 = t59;
    *(uint8_t*)0x7fff001fee73 = t60;
    *(uint8_t*)0x7fff001fee72 = t61;
    *(uint8_t*)0x7fff001fee71 = t62;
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

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t63;
    *(uint8_t*)0x7fff001fee96 = t64;
    *(uint8_t*)0x7fff001fee95 = t65;
    *(uint8_t*)0x7fff001fee94 = t66;
    *(uint8_t*)0x7fff001fee93 = t67;
    *(uint8_t*)0x7fff001fee92 = t68;
    *(uint8_t*)0x7fff001fee91 = t69;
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
    *(uint8_t*)0x7fff001feecf = t70;
    *(uint8_t*)0x7fff001feece = t71;
    *(uint8_t*)0x7fff001feecd = t72;
    *(uint8_t*)0x7fff001feecc = t73;
    *(uint8_t*)0x7fff001feecb = t74;
    *(uint8_t*)0x7fff001feeca = t75;
    *(uint8_t*)0x7fff001feec9 = t76;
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
    *(uint8_t*)0x7fff001fee27 = t77;
    *(uint8_t*)0x7fff001fee26 = t78;
    *(uint8_t*)0x7fff001fee25 = t79;
    *(uint8_t*)0x7fff001fee24 = t80;
    *(uint8_t*)0x7fff001fee23 = t81;
    *(uint8_t*)0x7fff001fee22 = t82;
    *(uint8_t*)0x7fff001fee21 = t83;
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
    *(uint8_t*)0x7fff001fef2f = t84;
    *(uint8_t*)0x7fff001fef2e = t85;
    *(uint8_t*)0x7fff001fef2d = t86;
    *(uint8_t*)0x7fff001fef2c = t87;
    *(uint8_t*)0x7fff001fef2b = t88;
    *(uint8_t*)0x7fff001fef2a = t89;
    *(uint8_t*)0x7fff001fef29 = t90;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t91;
    *(uint8_t*)0x7fff001fef3e = t92;
    *(uint8_t*)0x7fff001fef3d = t93;
    *(uint8_t*)0x7fff001fef3c = t94;
    *(uint8_t*)0x7fff001fef3b = t95;
    *(uint8_t*)0x7fff001fef3a = t96;
    *(uint8_t*)0x7fff001fef39 = t97;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t98;
    *(uint8_t*)0x7fff001fef46 = t99;
    *(uint8_t*)0x7fff001fef45 = t100;
    *(uint8_t*)0x7fff001fef44 = t101;
    *(uint8_t*)0x7fff001fef43 = t102;
    *(uint8_t*)0x7fff001fef42 = t103;
    *(uint8_t*)0x7fff001fef41 = t104;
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
    *(uint8_t*)0x7fff001fef67 = t105;
    *(uint8_t*)0x7fff001fef66 = t106;
    *(uint8_t*)0x7fff001fef65 = t107;
    *(uint8_t*)0x7fff001fef64 = t108;
    *(uint8_t*)0x7fff001fef63 = t109;
    *(uint8_t*)0x7fff001fef62 = t110;
    *(uint8_t*)0x7fff001fef61 = t111;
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
    *(uint8_t*)0x7fff001fef97 = t112;
    *(uint8_t*)0x7fff001fef96 = t113;
    *(uint8_t*)0x7fff001fef95 = t114;
    *(uint8_t*)0x7fff001fef94 = t115;
    *(uint8_t*)0x7fff001fef93 = t116;
    *(uint8_t*)0x7fff001fef92 = t117;
    *(uint8_t*)0x7fff001fef91 = t118;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t119;
    *(uint8_t*)0x7fff001fef9e = t120;
    *(uint8_t*)0x7fff001fef9d = t121;
    *(uint8_t*)0x7fff001fef9c = t122;
    *(uint8_t*)0x7fff001fef9b = t123;
    *(uint8_t*)0x7fff001fef9a = t124;
    *(uint8_t*)0x7fff001fef99 = t125;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t126;
    *(uint8_t*)0x7fff001fefb6 = t127;
    *(uint8_t*)0x7fff001fefb5 = t128;
    *(uint8_t*)0x7fff001fefb4 = t129;
    *(uint8_t*)0x7fff001fefb3 = t130;
    *(uint8_t*)0x7fff001fefb2 = t131;
    *(uint8_t*)0x7fff001fefb1 = t132;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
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

    // 0x1403ab9f7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400f41e9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400f41fa: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141284c52: push rbp
    *(uint8_t*)0x7fff001fee37 = t105;
    *(uint8_t*)0x7fff001fee36 = t106;
    *(uint8_t*)0x7fff001fee35 = t107;
    *(uint8_t*)0x7fff001fee34 = t108;
    *(uint8_t*)0x7fff001fee33 = t109;
    *(uint8_t*)0x7fff001fee32 = t110;
    *(uint8_t*)0x7fff001fee31 = t111;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141284c61: mov qword ptr [rbp - 0x1f8], rax
    *(uint8_t*)0x7fff001fec3f = 0x51;
    *(uint8_t*)0x7fff001fec3e = 0xf9;
    *(uint8_t*)0x7fff001fec3d = 0xd3;
    *(uint8_t*)0x7fff001fec3c = 0x19;
    *(uint8_t*)0x7fff001fec3b = 0xb6;
    *(uint8_t*)0x7fff001fec3a = 0xcd;
    *(uint8_t*)0x7fff001fec39 = 0x16;
    *(uint64_t*)0x7fff001fec38 = v2792;

    // 0x141284c9a: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xdefd1a9b27b9683d;

    // 0x141284ca0: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v2837;

    // 0x141284cb3: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xdefd1a9b27b9683e;

    // 0x141284cdf: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v2897;

    // 0x141284cfa: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v2932;

    // 0x141284d03: mov qword ptr [rbp - 0x1a8], rdi
    *(uint8_t*)0x7fff001fec8f = t133;
    *(uint8_t*)0x7fff001fec8e = t134;
    *(uint8_t*)0x7fff001fec8d = t135;
    *(uint8_t*)0x7fff001fec8c = t136;
    *(uint8_t*)0x7fff001fec8b = t137;
    *(uint8_t*)0x7fff001fec8a = t138;
    *(uint8_t*)0x7fff001fec89 = t139;
    *(uint64_t*)0x7fff001fec88 = v2951;

    // 0x141284d0f: mov qword ptr [rbp - 0x120], rdi
    *(uint64_t*)0x7fff001fed10 = v2964;

    // 0x141284d1b: mov qword ptr [rbp - 0x118], rdi
    *(uint64_t*)0x7fff001fed18 = v2977;

    // 0x141284d27: mov qword ptr [rbp - 0x1b0], rdi
    *(uint8_t*)0x7fff001fec87 = t140;
    *(uint8_t*)0x7fff001fec86 = t141;
    *(uint8_t*)0x7fff001fec85 = t142;
    *(uint8_t*)0x7fff001fec84 = t143;
    *(uint8_t*)0x7fff001fec83 = t144;
    *(uint8_t*)0x7fff001fec82 = t145;
    *(uint8_t*)0x7fff001fec81 = t146;
    *(uint64_t*)0x7fff001fec80 = v2990;

    // 0x141284d36: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = t147;
    *(uint8_t*)0x7fff001fecbe = t148;
    *(uint8_t*)0x7fff001fecbd = t149;
    *(uint8_t*)0x7fff001fecbc = t150;
    *(uint8_t*)0x7fff001fecbb = t151;
    *(uint8_t*)0x7fff001fecba = t152;
    *(uint8_t*)0x7fff001fecb9 = t153;
    *(uint64_t*)0x7fff001fecb8 = v3003;

    // 0x141284d45: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x3d;
    *(uint64_t*)0x7fff001fed78 = v3016;

    // 0x141284d54: mov qword ptr [rbp - 0x1b8], rdi
    *(uint8_t*)0x7fff001fec7f = t154;
    *(uint8_t*)0x7fff001fec7e = t155;
    *(uint8_t*)0x7fff001fec7d = t156;
    *(uint8_t*)0x7fff001fec7c = t157;
    *(uint8_t*)0x7fff001fec7b = t158;
    *(uint8_t*)0x7fff001fec7a = t159;
    *(uint8_t*)0x7fff001fec79 = t160;
    *(uint64_t*)0x7fff001fec78 = v3029;

    // 0x141284d63: mov qword ptr [rbp - 0x90], r14
    *(uint64_t*)0x7fff001feda0 = v3042;

    // 0x141284d72: mov qword ptr [rbp - 0x270], rdi
    *(uint8_t*)0x7fff001febc7 = t161;
    *(uint8_t*)0x7fff001febc6 = t162;
    *(uint8_t*)0x7fff001febc5 = t163;
    *(uint8_t*)0x7fff001febc4 = t164;
    *(uint8_t*)0x7fff001febc3 = t165;
    *(uint8_t*)0x7fff001febc2 = t166;
    *(uint8_t*)0x7fff001febc1 = t167;
    *(uint64_t*)0x7fff001febc0 = v3055;

    // 0x141284d81: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t168;
    *(uint8_t*)0x7fff001fedc6 = t169;
    *(uint8_t*)0x7fff001fedc5 = t170;
    *(uint8_t*)0x7fff001fedc4 = t171;
    *(uint8_t*)0x7fff001fedc3 = t172;
    *(uint8_t*)0x7fff001fedc2 = t173;
    *(uint8_t*)0x7fff001fedc1 = t174;
    *(uint64_t*)0x7fff001fedc0 = v3068;

    // 0x141284d8d: mov qword ptr [rbp - 0x278], r9
    *(uint8_t*)0x7fff001febbf = t175;
    *(uint8_t*)0x7fff001febbe = t176;
    *(uint8_t*)0x7fff001febbd = t177;
    *(uint8_t*)0x7fff001febbc = t178;
    *(uint8_t*)0x7fff001febbb = t179;
    *(uint8_t*)0x7fff001febba = t180;
    *(uint8_t*)0x7fff001febb9 = t181;
    *(uint64_t*)0x7fff001febb8 = v3081;

    // 0x141284d9c: mov qword ptr [rbp - 0x290], r9
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v3094;

    // 0x141284dab: mov qword ptr [rbp - 0x288], r9
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v3107;

    // 0x141284dba: mov qword ptr [rbp - 0x298], r9
    *(uint8_t*)0x7fff001feb9f = t182;
    *(uint8_t*)0x7fff001feb9e = t183;
    *(uint8_t*)0x7fff001feb9d = t184;
    *(uint8_t*)0x7fff001feb9c = t185;
    *(uint8_t*)0x7fff001feb9b = t186;
    *(uint8_t*)0x7fff001feb9a = t187;
    *(uint8_t*)0x7fff001feb99 = t188;
    *(uint64_t*)0x7fff001feb98 = v3120;

    // 0x141284dc9: mov qword ptr [rbp - 0x2a8], r9
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v3133;

    // 0x141284dd8: mov qword ptr [rbp - 0x2a0], r9
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v3146;

    // 0x141284ddf: movups xmmword ptr [rax + rsi], xmm0
    *(uint8_t*)0x7fff001ff10f = 0x0;
    *(uint8_t*)0x7fff001ff10e = 0x0;
    *(uint8_t*)0x7fff001ff10d = 0x0;
    *(uint8_t*)0x7fff001ff10c = 0x0;
    *(uint8_t*)0x7fff001ff10b = 0x0;
    *(uint8_t*)0x7fff001ff10a = 0x0;
    *(uint8_t*)0x7fff001ff109 = 0x0;
    *(uint8_t*)0x7fff001ff108 = 0x0;
    *(uint128_t*)0x7fff001ff100 = 0x0;

    // 0x141284e06: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v2869;

    // 0x141284e1e: movups xmmword ptr [r9 + rax], xmm0
    *(uint8_t*)0x7fff001ff11f = 0x0;
    *(uint8_t*)0x7fff001ff11e = 0x0;
    *(uint8_t*)0x7fff001ff11d = 0x0;
    *(uint8_t*)0x7fff001ff11c = 0x0;
    *(uint8_t*)0x7fff001ff11b = 0x0;
    *(uint8_t*)0x7fff001ff11a = 0x0;
    *(uint8_t*)0x7fff001ff119 = 0x0;
    *(uint8_t*)0x7fff001ff118 = 0x0;
    *(uint8_t*)0x7fff001ff117 = 0x0;
    *(uint8_t*)0x7fff001ff116 = 0x0;
    *(uint8_t*)0x7fff001ff115 = 0x0;
    *(uint8_t*)0x7fff001ff114 = 0x0;
    *(uint8_t*)0x7fff001ff113 = 0x0;
    *(uint8_t*)0x7fff001ff112 = 0x0;
    *(uint8_t*)0x7fff001ff111 = 0x0;
    *(uint128_t*)0x7fff001ff110 = 0x0;

    // 0x141284e36: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v3187;

    // 0x141284e71: cmp rsi, r9
    *(bytes<0>*)<sym> = 0x7dc94bba4c01e698;

    // 0x141284e81: mov word ptr [r9 + rax], bx
    *(uint8_t*)0x7fff001ff121 = 0x0;
    *(uint8_t*)0x7fff001ff120 = 0x0;
    *(uint16_t*)0x7fff001ff120 = 0x0;

    // 0x141284e9f: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3381;

    // 0x141284eea: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v3462;

    // 0x141284ef8: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v2805;

    // 0x141284f45: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3359;

    // 0x141284f58: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3623;

    // 0x141284f9f: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141285038: mov qword ptr [rbp - 0x280], r12
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x7f;
    *(uint8_t*)0x7fff001febb4 = 0xff;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x1f;
    *(uint8_t*)0x7fff001febb1 = 0xee;
    *(uint64_t*)0x7fff001febb0 = v2673;

    // 0x141285042: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v3752;

    // 0x1412850f5: mov qword ptr [rdx + r9], rcx
    *(uint8_t*)0x7fff001ff107 = t189;
    *(uint8_t*)0x7fff001ff106 = t190;
    *(uint8_t*)0x7fff001ff105 = t191;
    *(uint8_t*)0x7fff001ff104 = t192;
    *(uint8_t*)0x7fff001ff103 = t193;
    *(uint8_t*)0x7fff001ff102 = t194;
    *(uint8_t*)0x7fff001ff101 = t195;
    *(uint64_t*)0x7fff001ff100 = v4120;

    // 0x141285119: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3642;

    // 0x141285159: mov qword ptr [rbp - 0x268], rcx
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v4232;

    // 0x1412851bc: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4094;

    // 0x141285212: mov qword ptr [rbp - 0x218], rdx
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v4442;

    // 0x141285257: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v4490;

    // 0x141285275: mov qword ptr [rbp - 0x88], r12
    *(uint64_t*)0x7fff001feda8 = v4297;

    // 0x1412852a1: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v4582;

    // 0x1412852a9: mov qword ptr [rbp - 0xe8], rdx
    *(uint64_t*)0x7fff001fed48 = v4597;

    // 0x1412852c3: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v4628;

    // 0x1412852dd: mov qword ptr [rbp - 0x128], rdx
    *(uint64_t*)0x7fff001fed08 = v4658;

    // 0x1412852f2: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v4681;

    // 0x141285329: cmp sil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141285335: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141285366: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v4890;

    // 0x14128537e: cmp sil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14128538d: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412853df: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint64_t*)0x7fff001feca8 = v5077;

    // 0x1412853ed: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v5097;

    // 0x1412853ff: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v5132;

    // 0x141285414: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v5163;

    // 0x141285426: mov dword ptr [rbp - 0x140], esi
    *(uint32_t*)0x7fff001fecf0 = 0x0;

    // 0x14128542c: cmp sil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141285432: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14128543c: mov dword ptr [rbp - 0x138], eax
    *(uint32_t*)0x7fff001fecf8 = 0x0;

    // 0x141285470: mov qword ptr [rbp - 0x248], rdx
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v5306;

    // 0x14128549f: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412854a4: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1412854ae: mov dword ptr [rbp - 0x68], eax
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x141285528: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14128553e: mov qword ptr [rbp - 0x148], r9
    *(uint64_t*)0x7fff001fece8 = v5470;

    // 0x141285567: mov qword ptr [rbp - 0x150], r8
    *(uint64_t*)0x7fff001fece0 = v5555;

    // 0x14128557b: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412855c5: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412855cb: mov byte ptr [rbp - 7], al
    *(uint8_t*)0x7fff001fee29 = 0x0;

    // 0x1412855dc: mov qword ptr [rbp - 0x170], rax
    *(uint64_t*)0x7fff001fecc0 = v5783;

    // 0x1412855f9: mov qword ptr [rbp - 0x160], rax
    *(uint64_t*)0x7fff001fecd0 = v5823;

    // 0x14128561b: mov qword ptr [rbp - 0x158], rax
    *(uint64_t*)0x7fff001fecd8 = v5877;

    // 0x141285633: mov qword ptr [rbp - 0x168], rdi
    *(uint64_t*)0x7fff001fecc8 = v5908;

    // 0x141285641: cmp sil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14128564d: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141285675: mov qword ptr [rbp - 0x100], r8
    *(uint64_t*)0x7fff001fed30 = v5897;

    // 0x141285695: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v6090;

    // 0x1412856a4: mov dword ptr [rbp - 0x28], eax
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x1412856be: mov dword ptr [rbp - 0x1d8], esi
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint8_t*)0x7fff001fec58 = 0x0;
    *(uint32_t*)0x7fff001fec58 = 0x0;

    // 0x1412856c4: cmp sil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412856c9: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1412856d3: mov dword ptr [rbp - 0x1d4], eax
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint32_t*)0x7fff001fec5c = 0x0;

    // 0x141285705: mov qword ptr [rbp - 0x240], rsi
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v6271;

    // 0x141285730: mov byte ptr [rbp - 6], sil
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x141285734: cmp sil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141285739: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141285743: mov dword ptr [rbp - 0x60], eax
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x141285752: mov qword ptr [rbp - 0x110], r14
    *(uint64_t*)0x7fff001fed20 = v5875;

    // 0x14128578f: cmp dl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14128579d: mov dword ptr [rbp - 0x190], esi
    *(uint32_t*)0x7fff001feca0 = 0x0;

    // 0x1412857a3: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412857ae: mov dword ptr [rbp - 0x1dc], eax
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint32_t*)0x7fff001fec54 = 0x0;

    // 0x1412857cf: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v6632;

    // 0x1412857fb: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141285800: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14128580a: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v6751;

    // 0x14128586d: mov qword ptr [rbp - 0x238], rsi
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v6875;

    // 0x141285874: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141285879: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141285883: mov qword ptr [rbp - 0x230], rax
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v6933;

    // 0x1412858dd: mov qword ptr [rbp - 0x228], rsi
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v7055;

    // 0x1412858e4: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412858e9: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1412858f3: mov qword ptr [rbp - 0x220], rax
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v7113;

    // 0x141285933: cmp r9b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141285942: mov qword ptr [rbp - 0x260], rdx
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v7223;

    // 0x141285949: cmp dl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141285954: mov qword ptr [rbp - 0x258], rax
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v7257;

    // 0x1412859ca: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v7380;

    // 0x1412859d8: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412859de: mov byte ptr [rbp - 5], bl
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x141285a1d: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141285a52: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141285a56: cmp dl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141285a8d: mov qword ptr [rbp - 0x250], rax
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v7676;

    // 0x141285a96: cmp r8b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141285aa9: mov dword ptr [rbp - 0x188], edx
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint32_t*)0x7fff001feca8 = 0x0;

    // 0x141285aaf: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141285ab6: mov dword ptr [rbp - 0x180], eax
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint32_t*)0x7fff001fecb0 = 0x0;

    // 0x141285b04: mov dword ptr [rbp - 0x1c8], r8d
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint8_t*)0x7fff001fec68 = 0x0;
    *(uint32_t*)0x7fff001fec68 = 0x0;

    // 0x141285b0b: cmp r8b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141285b11: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141285b1b: mov dword ptr [rbp - 0x1c4], eax
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint32_t*)0x7fff001fec6c = 0x0;

    // 0x141285b64: mov dword ptr [rbp - 0x1d0], r8d
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint8_t*)0x7fff001fec60 = 0x0;
    *(uint32_t*)0x7fff001fec60 = 0x0;

    // 0x141285b6b: cmp r8b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141285b71: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141285b83: mov dword ptr [rbp - 0x1cc], eax
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint32_t*)0x7fff001fec64 = 0x0;

    // 0x141285bb2: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141285bc7: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v8200;

    // 0x141285bce: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141285be3: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v8243;

    // 0x141285c0b: mov qword ptr [rbp - 0x210], r8
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v8298;

    // 0x141285c39: cmp dl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141285c4d: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141285c62: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8440;

    // 0x141285cb3: mov qword ptr [rbp - 0x170], r9
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v8562;

    // 0x141285cba: cmp r9b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141285cc0: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141285cd8: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v8629;

    // 0x141285d2e: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v8751;

    // 0x141285d35: cmp r9b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141285d3b: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141285d52: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v8818;

    // 0x141285dc5: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141285dcb: mov byte ptr [rbp - 4], bl
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x141285dfa: mov qword ptr [rbp - 0x208], r11
    *(uint8_t*)0x7fff001fec2f = 0xc0;
    *(uint8_t*)0x7fff001fec2e = 0xfb;
    *(uint8_t*)0x7fff001fec2d = 0x7c;
    *(uint8_t*)0x7fff001fec2c = 0x52;
    *(uint8_t*)0x7fff001fec2b = 0x94;
    *(uint8_t*)0x7fff001fec2a = 0xad;
    *(uint8_t*)0x7fff001fec29 = 0x8a;
    *(uint64_t*)0x7fff001fec28 = v8932;

    // 0x141285e0e: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141285e15: mov byte ptr [rbp - 3], r9b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x141285e52: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141285e59: mov byte ptr [rbp - 1], r10b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141285e97: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141285e9d: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x141285eeb: mov qword ptr [rbp - 0x200], rax
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v9290;

    // 0x141285f40: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v9370;

    // 0x141285f4a: cmp eax, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x141285f66: test edx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141286083: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v9762;

    // 0x141286095: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v9777;

    // 0x14128611f: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = 0xd2;
    *(uint8_t*)0x7fff001fed4e = 0x54;
    *(uint8_t*)0x7fff001fed4d = 0x25;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0xcf;
    *(uint8_t*)0x7fff001fed4a = 0x64;
    *(uint8_t*)0x7fff001fed49 = 0x82;
    *(uint64_t*)0x7fff001fed48 = v9944;

    // 0x14128616b: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x14;
    *(uint8_t*)0x7fff001fed59 = 0xff;
    *(uint64_t*)0x7fff001fed58 = v10021;

    // 0x141286194: cmp edx, eax
    *(bytes<0>*)<sym> = 0x13;

    // 0x1412861ab: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141286296: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v10390;

    // 0x1412862f2: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x4ce77a7ec7e61771;

    // 0x141286324: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10548;

    // 0x141286453: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v10882;

    // 0x141286465: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v10901;

    // 0x141286494: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v10961;

    // 0x1412864aa: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v10989;

    // 0x1412864da: mov qword ptr [rbp - 0x178], r8
    *(uint8_t*)0x7fff001fecbf = t196;
    *(uint8_t*)0x7fff001fecbe = t197;
    *(uint8_t*)0x7fff001fecbd = t198;
    *(uint8_t*)0x7fff001fecbc = t199;
    *(uint8_t*)0x7fff001fecbb = t200;
    *(uint8_t*)0x7fff001fecba = t201;
    *(uint8_t*)0x7fff001fecb9 = t202;
    *(uint64_t*)0x7fff001fecb8 = v11056;

    // 0x141286597: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = 0xd7;
    *(uint8_t*)0x7fff001fece6 = 0xe3;
    *(uint8_t*)0x7fff001fece5 = 0x42;
    *(uint8_t*)0x7fff001fece4 = 0xd7;
    *(uint8_t*)0x7fff001fece3 = 0x63;
    *(uint8_t*)0x7fff001fece2 = 0xff;
    *(uint8_t*)0x7fff001fece1 = 0xd6;
    *(uint64_t*)0x7fff001fece0 = v11278;

    // 0x1412865cf: mov qword ptr [rbp - 0x148], r12
    *(uint8_t*)0x7fff001fecef = 0xa9;
    *(uint8_t*)0x7fff001fecee = 0xab;
    *(uint8_t*)0x7fff001feced = 0xb7;
    *(uint8_t*)0x7fff001fecec = 0x6;
    *(uint8_t*)0x7fff001feceb = 0xf;
    *(uint8_t*)0x7fff001fecea = 0xa5;
    *(uint8_t*)0x7fff001fece9 = 0x4;
    *(uint64_t*)0x7fff001fece8 = v11364;

    // 0x1412865f0: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v11400;

    // 0x14128663c: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v11504;

    // 0x141286643: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0xa1;
    *(uint8_t*)0x7fff001fed0e = 0xba;
    *(uint8_t*)0x7fff001fed0d = 0x70;
    *(uint8_t*)0x7fff001fed0c = 0xee;
    *(uint8_t*)0x7fff001fed0b = 0xc;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xdb;
    *(uint64_t*)0x7fff001fed08 = v11523;

    // 0x1412866bd: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v11688;

    // 0x1412866f9: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v11768;

    // 0x14128683e: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v12036;

    // 0x141286ad6: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0xff;
    *(uint8_t*)0x7fff001fed52 = 0xff;
    *(uint8_t*)0x7fff001fed51 = 0xff;
    *(uint64_t*)0x7fff001fed50 = v12969;

    // 0x141286b82: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v13170;

    // 0x141286b94: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v13196;

    // 0x141286b9e: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v13215;

    // 0x141286bd2: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v13284;

    // 0x141286be3: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v13308;

    // 0x141286bed: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v13327;

    // 0x141286c1a: cmp r11d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141286c22: cmp r8d, r11d
    *(bytes<0>*)<sym> = 0xf8000001;

    // 0x141286c57: cmp r14d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141286c61: test esi, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141286c73: cmp ecx, r14d
    *(bytes<0>*)<sym> = 0xffe00001;

    // 0x141286c80: test eax, 0x7e00001
    *(bytes<0>*)<sym> = 0x7e00001;

    // 0x141286cfd: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v13762;

    // 0x141286d5d: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = 0xad;
    *(uint8_t*)0x7fff001fed46 = 0x8f;
    *(uint8_t*)0x7fff001fed45 = 0xc4;
    *(uint8_t*)0x7fff001fed44 = 0x41;
    *(uint8_t*)0x7fff001fed43 = 0x55;
    *(uint8_t*)0x7fff001fed42 = 0xe7;
    *(uint8_t*)0x7fff001fed41 = 0x22;
    *(uint64_t*)0x7fff001fed40 = v13820;

    // 0x141286d6a: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v13847;

    // 0x141286d98: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v13927;

    // 0x141286ea7: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v14240;

    // 0x141286ebc: mov qword ptr [rbp - 0x90], r14
    *(uint64_t*)0x7fff001feda0 = v14279;

    // 0x141287025: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v14707;

    // 0x141287145: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v15064;

    // 0x141287349: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v15698;

    // 0x141287452: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v16019;

    // 0x141287556: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v16325;

    // 0x1412875ad: mov qword ptr [rcx + r9], r10
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v16403;

    // 0x1412875c3: mov byte ptr [r10 + r9], cl
    *(uint8_t*)0x7fff001fec40 = 0x0;

    // 0x141287694: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v16666;

    // 0x141287797: mov dword ptr [rbp - 0x130], eax
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint32_t*)0x7fff001fed00 = 0x1;

    // 0x14128799f: mov dword ptr [rbp - 0x1a0], esi
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint32_t*)0x7fff001fec90 = 0x1;

    // 0x141287aa2: mov dword ptr [rbp - 0x48], esi
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint8_t*)0x7fff001fede8 = 0x1;
    *(uint32_t*)0x7fff001fede8 = 0x1;

    // 0x141287ba6: mov dword ptr [rbp - 0x44], r13d
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint32_t*)0x7fff001fedec = 0x1;

    // 0x141287cae: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v18506;

    // 0x141287f29: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v19253;

    // 0x141287f79: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t203;
    *(uint8_t*)0x7fff001fee26 = t204;
    *(uint8_t*)0x7fff001fee25 = t205;
    *(uint8_t*)0x7fff001fee24 = t206;
    *(uint8_t*)0x7fff001fee23 = t207;
    *(uint8_t*)0x7fff001fee22 = t208;
    *(uint8_t*)0x7fff001fee21 = t209;
    *(uint64_t*)0x7fff001fee20 = v19337;

    // 0x141287fba: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0xff;
    *(uint8_t*)0x7fff001fed9e = 0xff;
    *(uint8_t*)0x7fff001fed9d = 0xff;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0xff;
    *(uint8_t*)0x7fff001fed9a = 0xff;
    *(uint8_t*)0x7fff001fed99 = 0xff;
    *(uint64_t*)0x7fff001fed98 = v19400;

    // 0x141288381: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = 0xa1;
    *(uint8_t*)0x7fff001fee46 = 0xba;
    *(uint8_t*)0x7fff001fee45 = 0x70;
    *(uint8_t*)0x7fff001fee44 = 0xee;
    *(uint8_t*)0x7fff001fee43 = 0xc;
    *(uint8_t*)0x7fff001fee42 = 0x1f;
    *(uint8_t*)0x7fff001fee41 = 0xdb;
    *(uint64_t*)0x7fff001fee40 = v20539;

    // 0x14128838c: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v20552;

    // 0x141288398: mov qword ptr [r12 + 0x18], rcx
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v20565;

    // 0x1412883a4: mov qword ptr [r12 + 0x10], rcx
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v20578;

    // 0x1412883b0: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v20591;

    // 0x1412883bc: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v20604;

    // 0x1412883c4: mov qword ptr [r12 + 0xf0], r15
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0xff;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0xff;
    *(uint8_t*)0x7fff001fef32 = 0xff;
    *(uint8_t*)0x7fff001fef31 = 0xff;
    *(uint64_t*)0x7fff001fef30 = v19239;

    // 0x1412883cc: mov qword ptr [r12 + 0xf8], rdi
    *(uint8_t*)0x7fff001fef3f = t210;
    *(uint8_t*)0x7fff001fef3e = t211;
    *(uint8_t*)0x7fff001fef3d = t212;
    *(uint8_t*)0x7fff001fef3c = t213;
    *(uint8_t*)0x7fff001fef3b = t214;
    *(uint8_t*)0x7fff001fef3a = t215;
    *(uint8_t*)0x7fff001fef39 = t216;
    *(uint64_t*)0x7fff001fef38 = v19283;

    // 0x1412884f3: cmp r14, rdi
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x141288503: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x141288554: mov qword ptr [r12 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t217;
    *(uint8_t*)0x7fff001fef66 = t218;
    *(uint8_t*)0x7fff001fef65 = t219;
    *(uint8_t*)0x7fff001fef64 = t220;
    *(uint8_t*)0x7fff001fef63 = t221;
    *(uint8_t*)0x7fff001fef62 = t222;
    *(uint8_t*)0x7fff001fef61 = t223;
    *(uint64_t*)0x7fff001fef60 = v21160;

    // 0x141288571: mov qword ptr [r12 + 0x168], r9
    *(uint64_t*)0x7fff001fefa8 = v21191;

    // 0x141288579: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v21183;

    // 0x1412885e7: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v21245;

    // 0x1412885ef: mov qword ptr [r12 + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v21308;

    // 0x1412885f7: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v21300;

    // 0x141288693: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v21483;

    // 0x140465488: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0x54;
    *(uint64_t*)0x7fff001fee38 = 0x14046548d;

    // 0x140465495: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0x54;
    *(uint64_t*)0x7fff001feff8 = 0x140465499;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t224;
    *(uint8_t*)0x7fff001feff6 = t225;
    *(uint8_t*)0x7fff001feff5 = t226;
    *(uint8_t*)0x7fff001feff4 = t227;
    *(uint8_t*)0x7fff001feff3 = t228;
    *(uint8_t*)0x7fff001feff2 = t229;
    *(uint8_t*)0x7fff001feff1 = t230;
    *(uint64_t*)0x7fff001feff0 = v21736;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t231;
    *(uint8_t*)0x7fff001fefee = t232;
    *(uint8_t*)0x7fff001fefed = t233;
    *(uint8_t*)0x7fff001fefec = t234;
    *(uint8_t*)0x7fff001fefeb = t235;
    *(uint8_t*)0x7fff001fefea = t236;
    *(uint8_t*)0x7fff001fefe9 = t237;
    *(uint64_t*)0x7fff001fefe8 = v21744;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t238;
    *(uint8_t*)0x7fff001fefe6 = t239;
    *(uint8_t*)0x7fff001fefe5 = t240;
    *(uint8_t*)0x7fff001fefe4 = t241;
    *(uint8_t*)0x7fff001fefe3 = t242;
    *(uint8_t*)0x7fff001fefe2 = t243;
    *(uint8_t*)0x7fff001fefe1 = t244;
    *(uint64_t*)0x7fff001fefe0 = v21776;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t245;
    *(uint8_t*)0x7fff001fefde = t246;
    *(uint8_t*)0x7fff001fefdd = t247;
    *(uint8_t*)0x7fff001fefdc = t248;
    *(uint8_t*)0x7fff001fefdb = t249;
    *(uint8_t*)0x7fff001fefda = t250;
    *(uint8_t*)0x7fff001fefd9 = t251;
    *(uint64_t*)0x7fff001fefd8 = v21774;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd247d8: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
