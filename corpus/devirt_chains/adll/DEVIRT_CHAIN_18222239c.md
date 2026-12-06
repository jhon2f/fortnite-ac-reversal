# Devirtualized pseudocode — chain adll_18222239c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18222239c` |
| seed | `0x83aa2c39f6bd74b2` |
| insns_emulated | `938` |
| expected_insns | `847` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18005c69d)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18005c69d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 836 |
| raw mem_writes | 1084 |
| stmts after lifting | 1920 |
| constant-only writes before fold | 1268 |
| constant-only writes after fold  | 1268 |
| byte-stores coalesced | 104 |
| stmts killed by DCE | 601 |
| CSE duplicate RHS avoided | 15 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x8b49c41cd1dd4635
   rdx = 0x3cb92246865d569f
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18005c69d
```

## CSE common sub-expressions

```
    t1 = (v2833 - v2848)
    t2 = concat(extract<63:8>(v2665), 0x1)
    t3 = (v3278 - v2848)
    t4 = (v3756 + v2940)
    t5 = (v3763 - v3714)
    t6 = (v3779 + v3771)
    t7 = (v3883 - v2848)
    t8 = (v2848 - v2877)
    t9 = (v3919 - v3912)
   t10 = (v3935 + v3927)
   t11 = (v3912 + v2877)
   t12 = (v4874 ^ v4870)
   t13 = (v4876 * v4870)
   t14 = (v4887 >> 0x3c)
   t15 = (v4896 >> 0x20)
   t16 = (v4898 >> (zext<64>(extract<7:0>(v4889)) & 0x3f))
   t17 = (v4905 ^ v4883)
   t18 = (v4924 * v4870)
   t19 = (v4937 ^ v4935)
   t20 = (v4939 * v4935)
   t21 = (v4950 >> 0x3c)
   t22 = (v4959 >> 0x20)
   t23 = (v4961 >> (zext<64>(extract<7:0>(v4952)) & 0x3f))
   t24 = (v4968 ^ v4946)
   t25 = (v4975 * v4935)
   t26 = (v4982 ^ v4931)
   t27 = (v4995 ^ v4993)
   t28 = (v4999 * v4993)
   t29 = (v5010 >> 0x3c)
   t30 = (v5019 >> 0x20)
   t31 = (v5021 >> (zext<64>(extract<7:0>(v5012)) & 0x3f))
   t32 = (v5035 ^ v4986)
   t33 = (v5028 ^ v5006)
   t34 = (v5044 * v4993)
   t35 = (v5051 ^ v4931)
   t36 = (v5062 ^ v5055)
   t37 = (v5064 | v5037)
   t38 = concat(0x0, ((v5114 == 1) ? 0x1 : 0x0))
   t39 = (v5138 ^ v5136)
   t40 = (v5142 * v5136)
   t41 = (v5153 >> 0x3c)
   t42 = (v5162 >> 0x20)
   t43 = (v5164 >> (zext<64>(extract<7:0>(v5155)) & 0x3f))
   t44 = (v5171 ^ v5149)
   t45 = (v5178 * v5136)
   t46 = (v5185 ^ v4931)
   t47 = (v5196 ^ v5189)
   t48 = concat(0x0, ((v5203 == 1) ? 0x1 : 0x0))
   t49 = (v5242 ^ v5240)
   t50 = (v5244 * v5240)
   t51 = (v5255 >> 0x3c)
   t52 = (v5264 >> 0x20)
   t53 = (v5266 >> (zext<64>(extract<7:0>(v5257)) & 0x3f))
   t54 = (v5273 ^ v5251)
   t55 = (v5280 * v5240)
   t56 = (v5287 ^ v4931)
   t57 = (v5327 + v5319)
   t58 = (v5876 - v5878)
   t59 = (v5888 + v5880)
   t60 = (v5930 - v5878)
   t61 = (v5948 + v5940)
   t62 = (v6077 - v6045)
   t63 = (v6180 - v6182)
   t64 = (v6196 - v6182)
   t65 = (v6475 - v6477)
   t66 = (v6487 | v5109)
   t67 = concat(extract<63:8>(v6489), ((v6494 == 0) ? 0x1 : 0x0))
   t68 = concat(extract<63:8>(v6489), (((v6494 == 0) ? 0x1 : 0x0) | 0x1))
   t69 = concat(extract<63:8>(v6489), ((((v6494 == 0) ? 0x1 : 0x0) | 0x1) & 0xa5))
   t70 = zext<?>(v6612)
   t71 = zext<?>(v6615)
   t72 = (v6623 * v6479)
   t73 = (v6630 + v6477)
   t74 = (v6830 + v5291)
   t75 = extract<63:56>(v2056)
   t76 = extract<55:48>(v2056)
   t77 = extract<47:40>(v2056)
   t78 = extract<39:32>(v2056)
   t79 = extract<31:24>(v2056)
   t80 = extract<23:16>(v2056)
   t81 = extract<15:8>(v2056)
   t82 = extract<63:56>(v2055)
   t83 = extract<55:48>(v2055)
   t84 = extract<47:40>(v2055)
   t85 = extract<39:32>(v2055)
   t86 = extract<31:24>(v2055)
   t87 = extract<23:16>(v2055)
   t88 = extract<15:8>(v2055)
   t89 = extract<63:56>(v2049)
   t90 = extract<55:48>(v2049)
   t91 = extract<47:40>(v2049)
   t92 = extract<39:32>(v2049)
   t93 = extract<31:24>(v2049)
   t94 = extract<23:16>(v2049)
   t95 = extract<15:8>(v2049)
   t96 = extract<63:56>(v2053)
   t97 = extract<55:48>(v2053)
   t98 = extract<47:40>(v2053)
   t99 = extract<39:32>(v2053)
  t100 = extract<31:24>(v2053)
  t101 = extract<23:16>(v2053)
  t102 = extract<15:8>(v2053)
  t103 = extract<63:56>(v2054)
  t104 = extract<55:48>(v2054)
  t105 = extract<47:40>(v2054)
  t106 = extract<39:32>(v2054)
  t107 = extract<31:24>(v2054)
  t108 = extract<23:16>(v2054)
  t109 = extract<15:8>(v2054)
  t110 = extract<63:56>(v2050)
  t111 = extract<55:48>(v2050)
  t112 = extract<47:40>(v2050)
  t113 = extract<39:32>(v2050)
  t114 = extract<31:24>(v2050)
  t115 = extract<23:16>(v2050)
  t116 = extract<15:8>(v2050)
  t117 = extract<63:56>(v2059)
  t118 = extract<55:48>(v2059)
  t119 = extract<47:40>(v2059)
  t120 = extract<39:32>(v2059)
  t121 = extract<31:24>(v2059)
  t122 = extract<23:16>(v2059)
  t123 = extract<15:8>(v2059)
  t124 = extract<63:56>(v2058)
  t125 = extract<55:48>(v2058)
  t126 = extract<47:40>(v2058)
  t127 = extract<39:32>(v2058)
  t128 = extract<31:24>(v2058)
  t129 = extract<23:16>(v2058)
  t130 = extract<15:8>(v2058)
  t131 = extract<63:56>(v2057)
  t132 = extract<55:48>(v2057)
  t133 = extract<47:40>(v2057)
  t134 = extract<39:32>(v2057)
  t135 = extract<31:24>(v2057)
  t136 = extract<23:16>(v2057)
  t137 = extract<15:8>(v2057)
  t138 = extract<63:56>(v2048)
  t139 = extract<55:48>(v2048)
  t140 = extract<47:40>(v2048)
  t141 = extract<39:32>(v2048)
  t142 = extract<31:24>(v2048)
  t143 = extract<23:16>(v2048)
  t144 = extract<15:8>(v2048)
  t145 = extract<63:56>(v2051)
  t146 = extract<55:48>(v2051)
  t147 = extract<47:40>(v2051)
  t148 = extract<39:32>(v2051)
  t149 = extract<31:24>(v2051)
  t150 = extract<23:16>(v2051)
  t151 = extract<15:8>(v2051)
  t152 = extract<63:56>(v2807)
  t153 = extract<55:48>(v2807)
  t154 = extract<47:40>(v2807)
  t155 = extract<39:32>(v2807)
  t156 = extract<31:24>(v2807)
  t157 = extract<23:16>(v2807)
  t158 = extract<15:8>(v2807)
  t159 = extract<63:56>(v2833)
  t160 = extract<55:48>(v2833)
  t161 = extract<47:40>(v2833)
  t162 = extract<39:32>(v2833)
  t163 = extract<31:24>(v2833)
  t164 = extract<23:16>(v2833)
  t165 = extract<15:8>(v2833)
  t166 = extract<63:56>(v2940)
  t167 = extract<55:48>(v2940)
  t168 = extract<47:40>(v2940)
  t169 = extract<39:32>(v2940)
  t170 = extract<31:24>(v2940)
  t171 = extract<23:16>(v2940)
  t172 = extract<15:8>(v2940)
  t173 = extract<63:56>(v2953)
  t174 = extract<55:48>(v2953)
  t175 = extract<47:40>(v2953)
  t176 = extract<39:32>(v2953)
  t177 = extract<31:24>(v2953)
  t178 = extract<23:16>(v2953)
  t179 = extract<15:8>(v2953)
  t180 = extract<63:56>(v3781)
  t181 = extract<55:48>(v3781)
  t182 = extract<47:40>(v3781)
  t183 = extract<39:32>(v3781)
  t184 = extract<31:24>(v3781)
  t185 = extract<23:16>(v3781)
  t186 = extract<15:8>(v3781)
  t187 = extract<63:56>(v4004)
  t188 = extract<55:48>(v4004)
  t189 = extract<47:40>(v4004)
  t190 = extract<39:32>(v4004)
  t191 = extract<31:24>(v4004)
  t192 = extract<23:16>(v4004)
  t193 = extract<15:8>(v4004)
  t194 = extract<63:56>(v5109)
  t195 = extract<55:48>(v5109)
  t196 = extract<47:40>(v5109)
  t197 = extract<39:32>(v5109)
  t198 = extract<31:24>(v5109)
  t199 = extract<23:16>(v5109)
  t200 = extract<15:8>(v5109)
  t201 = extract<63:56>(v5198)
  t202 = extract<55:48>(v5198)
  t203 = extract<47:40>(v5198)
  t204 = extract<39:32>(v5198)
  t205 = extract<31:24>(v5198)
  t206 = extract<23:16>(v5198)
  t207 = extract<15:8>(v5198)
  t208 = extract<63:56>(v5291)
  t209 = extract<55:48>(v5291)
  t210 = extract<47:40>(v5291)
  t211 = extract<39:32>(v5291)
  t212 = extract<31:24>(v5291)
  t213 = extract<23:16>(v5291)
  t214 = extract<15:8>(v5291)
  t215 = extract<63:56>(v6008)
  t216 = extract<55:48>(v6008)
  t217 = extract<47:40>(v6008)
  t218 = extract<39:32>(v6008)
  t219 = extract<31:24>(v6008)
  t220 = extract<23:16>(v6008)
  t221 = extract<15:8>(v6008)
  t222 = extract<63:56>(v6255)
  t223 = extract<55:48>(v6255)
  t224 = extract<47:40>(v6255)
  t225 = extract<39:32>(v6255)
  t226 = extract<31:24>(v6255)
  t227 = extract<23:16>(v6255)
  t228 = extract<15:8>(v6255)
  t229 = ((((v6494 == 0) ? 0x1 : 0x0) | 0x1) & 0xa5)
  t230 = zext<?>(v6611)
  t231 = (v6612 & 0x1)
  t232 = extract<63:56>(v6634)
  t233 = extract<55:48>(v6634)
  t234 = extract<47:40>(v6634)
  t235 = extract<39:32>(v6634)
  t236 = extract<31:24>(v6634)
  t237 = extract<23:16>(v6634)
  t238 = extract<15:8>(v6634)
  t239 = extract<63:56>(v6838)
  t240 = extract<55:48>(v6838)
  t241 = extract<47:40>(v6838)
  t242 = extract<39:32>(v6838)
  t243 = extract<31:24>(v6838)
  t244 = extract<23:16>(v6838)
  t245 = extract<15:8>(v6838)
  t246 = extract<63:56>(v7139)
  t247 = extract<55:48>(v7139)
  t248 = extract<47:40>(v7139)
  t249 = extract<39:32>(v7139)
  t250 = extract<31:24>(v7139)
  t251 = extract<23:16>(v7139)
  t252 = extract<15:8>(v7139)
  t253 = extract<63:56>(v7129)
  t254 = extract<55:48>(v7129)
  t255 = extract<47:40>(v7129)
  t256 = extract<39:32>(v7129)
  t257 = extract<31:24>(v7129)
  t258 = extract<23:16>(v7129)
  t259 = extract<15:8>(v7129)
  t260 = extract<63:56>(v7095)
  t261 = extract<55:48>(v7095)
  t262 = extract<47:40>(v7095)
  t263 = extract<39:32>(v7095)
  t264 = extract<31:24>(v7095)
  t265 = extract<23:16>(v7095)
  t266 = extract<15:8>(v7095)
  t267 = (v7151 & v7270)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18221a0f4: pop rax
    rax = v2497;

    // 0x18221a122: pop rbx
    rbx = v2056;

    // 0x18221a123: pop rax
    rax = v2598;

    // 0x1800512c9: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18223b07b: mov rbp, rsp
    rbp = v2770;

    // 0x18223b085: mov r8, r12
    r8 = v2673;

    // 0x18223b088: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18223b090: mov r13, qword ptr [r12 + 8]
    r13 = v2056;

    // 0x18223b0a5: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x18223b0b1: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x18223b0c0: sub rdx, rsi
    rdx = t1;

    // 0x18223b0d7: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2053;

    // 0x18223b0fd: setb bl
    rbx = t2;

    // 0x18223b103: or bl, r14b
    rbx = t2;

    // 0x18223b109: imul rdx, rdi
    rdx = v2850;

    // 0x18223b10d: mov rax, r8
    rax = v2792;

    // 0x18223b117: mov r8, qword ptr [r8 + 0xd8]
    r8 = v2059;

    // 0x18223b122: mov r8, qword ptr [rax + 0x130]
    r8 = v2057;

    // 0x18223b12d: mov r8, qword ptr [rax + 0x148]
    r8 = v2484;

    // 0x18223b13b: mov r8, qword ptr [rax + 0x188]
    r8 = v2598;

    // 0x18223b146: mov rbx, qword ptr [rax + 0x190]
    rbx = v2652;

    // 0x18223b151: mov r8, rdx
    r8 = v2994;

    // 0x18223b175: or r8, r10
    r8 = v3009;

    // 0x18223b182: mov r11, rdx
    r11 = v2994;

    // 0x18223b18b: mov r10, rsi
    r10 = v2848;

    // 0x18223b1a3: or rdx, r9
    rdx = v3057;

    // 0x18223b1a9: add r8, r10
    r8 = v3039;

    // 0x18223b1ac: sub rdx, r10
    rdx = v3115;

    // 0x18223b1ed: add r10, r11
    r10 = v3185;

    // 0x18223b233: add r8, r9
    r8 = v3258;

    // 0x18223b236: mov rdx, r13
    rdx = v2807;

    // 0x18223b239: sub rdx, rsi
    rdx = t3;

    // 0x18223b23c: imul rdx, rdi
    rdx = v3280;

    // 0x18223b251: mov r8, rsi
    r8 = v2848;

    // 0x18223b27b: sub r8, r9
    r8 = v3353;

    // 0x18223b295: add rdx, r9
    rdx = v3379;

    // 0x18223b29c: add rdx, r10
    rdx = v3398;

    // 0x18223b2d7: mov r8, r9
    r8 = v3457;

    // 0x18223b2f2: add r8, r9
    r8 = v3484;

    // 0x18223b358: add rdx, r8
    rdx = v3526;

    // 0x18223b38c: sub r8, r9
    r8 = v3656;

    // 0x18223b39f: add rdx, r9
    rdx = v3682;

    // 0x18223b3a2: mov rax, r14
    rax = v2875;

    // 0x18223b3a9: add rdx, r10
    rdx = v3690;

    // 0x18223b3b9: mov r14, qword ptr [rbp - 0x20]
    r14 = v2979;

    // 0x18223b3bd: mov r9, r14
    r9 = v3721;

    // 0x18223b3e4: add r9, qword ptr [rbp - 0x18]
    r9 = t4;

    // 0x18223b3e8: sub r9, r8
    r9 = t5;

    // 0x18223b3f5: add r11, r9
    r11 = t6;

    // 0x18223b413: mov r8, r10
    r8 = v3735;

    // 0x18223b41a: mov r9, r11
    r9 = v3781;

    // 0x18223b41d: sub r9, r8
    r9 = v3827;

    // 0x18223b424: mov r10, rax
    r10 = v3698;

    // 0x18223b42b: add r8, rbx
    r8 = v3802;

    // 0x18223b42e: add r8, r9
    r8 = v3854;

    // 0x18223b43f: mov rdx, rcx
    rdx = v2877;

    // 0x18223b442: sub rdx, rsi
    rdx = t7;

    // 0x18223b445: imul rdx, rdi
    rdx = v3885;

    // 0x18223b449: mov rdx, qword ptr [rdx + rsi]
    rdx = v3270;

    // 0x18223b461: sub rsi, rcx
    rsi = t8;

    // 0x18223b464: sub rsi, rax
    rsi = t9;

    // 0x18223b471: add rdx, rsi
    rdx = t10;

    // 0x18223b488: sub rsi, rdx
    rsi = v3958;

    // 0x18223b498: add rax, rcx
    rax = t11;

    // 0x18223b49b: add rax, rdx
    rax = v3984;

    // 0x18223b4a2: add rax, r8
    rax = v3992;

    // 0x18223b4b3: mov r11, qword ptr [rbp - 0x50]
    r11 = v2820;

    // 0x18223b4b7: mov r8, r11
    r8 = v4025;

    // 0x18223b4c1: mov rcx, r8
    rcx = v4036;

    // 0x18223b4c8: mov rdx, r8
    rdx = v4036;

    // 0x18223b4dc: mov r10, r11
    r10 = v4025;

    // 0x18223b4df: mov r13, r11
    r13 = v4025;

    // 0x18223b4e9: mov rcx, r10
    rcx = v4078;

    // 0x18223b4f0: mov rbx, r10
    rbx = v4078;

    // 0x18223b522: mov r8, r13
    r8 = v4069;

    // 0x18223b52c: mov rcx, r8
    rcx = v4157;

    // 0x18223b533: mov r9, r8
    r9 = v4157;

    // 0x18223b55e: mov r9, r13
    r9 = v4069;

    // 0x18223b568: mov rcx, r9
    rcx = v4224;

    // 0x18223b56f: mov r10, r9
    r10 = v4224;

    // 0x18223b5a3: mov r9, r13
    r9 = v4069;

    // 0x18223b5ad: mov rcx, r9
    rcx = v4307;

    // 0x18223b5b4: mov r10, r9
    r10 = v4307;

    // 0x18223b5da: mov r10, rdx
    r10 = v4371;

    // 0x18223b5e7: mov r9, r14
    r9 = v3721;

    // 0x18223b5ea: xor r9, rdx
    r9 = v4375;

    // 0x18223b5f1: mov rcx, r9
    rcx = v4386;

    // 0x18223b5f8: mov r8, r9
    r8 = v4386;

    // 0x18223b61d: mov r9, r14
    r9 = v3721;

    // 0x18223b620: xor r9, rsi
    r9 = v4444;

    // 0x18223b627: mov rcx, r9
    rcx = v4455;

    // 0x18223b62e: mov rdx, r9
    rdx = v4455;

    // 0x18223b660: mov r8, r14
    r8 = v3721;

    // 0x18223b663: xor r8, rsi
    r8 = v4522;

    // 0x18223b66a: mov rcx, r8
    rcx = v4533;

    // 0x18223b671: mov r9, r8
    r9 = v4533;

    // 0x18223b692: mov rsi, rcx
    rsi = v4582;

    // 0x18223b6bd: sub rbx, r11
    rbx = v4639;

    // 0x18223b6d5: mov r9, r14
    r9 = v3721;

    // 0x18223b6d8: xor r9, r8
    r9 = v4662;

    // 0x18223b6df: mov rcx, r9
    rcx = v4673;

    // 0x18223b6e6: mov r10, r9
    r10 = v4673;

    // 0x18223b71f: mov r9, rcx
    r9 = v4753;

    // 0x18223b730: mov rsi, r14
    rsi = v3721;

    // 0x18223b733: xor rsi, rax
    rsi = v4773;

    // 0x18223b73a: mov rcx, rsi
    rcx = v4784;

    // 0x18223b741: mov r8, rsi
    r8 = v4784;

    // 0x18223b748: shr r8, cl
    r8 = v4799;

    // 0x18223b75c: add rbx, r11
    rbx = v4602;

    // 0x18223b75f: mov rax, r8
    rax = v4824;

    // 0x18223b762: sub rax, rbx
    rax = v4850;

    // 0x18223b77c: mov r10, qword ptr [rbp - 0x48]
    r10 = v2953;

    // 0x18223b780: mov rdx, r10
    rdx = v4872;

    // 0x18223b783: xor rdx, rax
    rdx = t12;

    // 0x18223b786: imul rdx, rax
    rdx = t13;

    // 0x18223b78a: mov rcx, rdx
    rcx = v4883;

    // 0x18223b78d: shr rcx, 0x3c
    rcx = t14;

    // 0x18223b791: mov rsi, rdx
    rsi = v4883;

    // 0x18223b794: shr rsi, 0x20
    rsi = t15;

    // 0x18223b798: shr rsi, cl
    rsi = t16;

    // 0x18223b79f: add r8, rbx
    r8 = v4842;

    // 0x18223b7a2: xor rsi, rdx
    rsi = t17;

    // 0x18223b7a5: imul rsi, rax
    rsi = t18;

    // 0x18223b7b3: mov r9, r10
    r9 = v4872;

    // 0x18223b7b6: xor r9, rdx
    r9 = t19;

    // 0x18223b7b9: imul r9, rdx
    r9 = t20;

    // 0x18223b7bd: mov rcx, r9
    rcx = v4946;

    // 0x18223b7c0: shr rcx, 0x3c
    rcx = t21;

    // 0x18223b7c4: mov rax, r9
    rax = v4946;

    // 0x18223b7c7: shr rax, 0x20
    rax = t22;

    // 0x18223b7cb: shr rax, cl
    rax = t23;

    // 0x18223b7ce: xor rax, r9
    rax = t24;

    // 0x18223b7d1: imul rax, rdx
    rax = t25;

    // 0x18223b7d5: xor rax, rsi
    rax = t26;

    // 0x18223b7e2: mov r9, r10
    r9 = v4872;

    // 0x18223b7e5: mov r11, r10
    r11 = v4872;

    // 0x18223b7e8: xor r9, rdx
    r9 = t27;

    // 0x18223b7eb: imul r9, rdx
    r9 = t28;

    // 0x18223b7ef: mov rcx, r9
    rcx = v5006;

    // 0x18223b7f2: shr rcx, 0x3c
    rcx = t29;

    // 0x18223b7f6: mov r10, r9
    r10 = v5006;

    // 0x18223b7f9: shr r10, 0x20
    r10 = t30;

    // 0x18223b7fd: shr r10, cl
    r10 = t31;

    // 0x18223b80a: xor rcx, rax
    rcx = t32;

    // 0x18223b80d: xor r10, r9
    r10 = t33;

    // 0x18223b810: imul r10, rdx
    r10 = t34;

    // 0x18223b814: xor r10, rsi
    r10 = t35;

    // 0x18223b821: xor rdi, r10
    rdi = t36;

    // 0x18223b824: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3595;

    // 0x18223b837: sub r10, r8
    r10 = v5082;

    // 0x18223b845: or rdi, rcx
    rdi = t37;

    // 0x18223b84c: sete al
    rax = t38;

    // 0x18223b85b: mov r9, r11
    r9 = v4997;

    // 0x18223b85e: mov rbx, r11
    rbx = v4997;

    // 0x18223b861: xor r9, rdx
    r9 = t39;

    // 0x18223b864: imul r9, rdx
    r9 = t40;

    // 0x18223b868: mov rcx, r9
    rcx = v5149;

    // 0x18223b86b: shr rcx, 0x3c
    rcx = t41;

    // 0x18223b86f: mov r11, r9
    r11 = v5149;

    // 0x18223b872: shr r11, 0x20
    r11 = t42;

    // 0x18223b876: shr r11, cl
    r11 = t43;

    // 0x18223b879: xor r11, r9
    r11 = t44;

    // 0x18223b87c: imul r11, rdx
    r11 = t45;

    // 0x18223b880: xor r11, rsi
    r11 = t46;

    // 0x18223b88d: xor rcx, r11
    rcx = t47;

    // 0x18223b899: sete dil
    rdi = t48;

    // 0x18223b8b0: mov rdx, rbx
    rdx = v5140;

    // 0x18223b8b3: xor rdx, rax
    rdx = t49;

    // 0x18223b8b6: imul rdx, rax
    rdx = t50;

    // 0x18223b8ba: mov rcx, rdx
    rcx = v5251;

    // 0x18223b8bd: shr rcx, 0x3c
    rcx = t51;

    // 0x18223b8c1: mov r9, rdx
    r9 = v5251;

    // 0x18223b8c4: shr r9, 0x20
    r9 = t52;

    // 0x18223b8c8: shr r9, cl
    r9 = t53;

    // 0x18223b8cb: xor r9, rdx
    r9 = t54;

    // 0x18223b8ce: imul r9, rax
    r9 = t55;

    // 0x18223b8d2: xor r9, rsi
    r9 = t56;

    // 0x18223b8dc: mov rax, r9
    rax = v5291;

    // 0x18223b8df: sub rax, r8
    rax = v5309;

    // 0x18223b8e2: sub rax, r10
    rax = v5311;

    // 0x18223b8ef: add rsi, rax
    rsi = t57;

    // 0x18223b8fc: mov rdx, r14
    rdx = v3721;

    // 0x18223b8ff: xor rdx, rax
    rdx = v5337;

    // 0x18223b906: mov rcx, rdx
    rcx = v5348;

    // 0x18223b90d: mov r11, rdx
    r11 = v5348;

    // 0x18223b921: mov r12, r14
    r12 = v3721;

    // 0x18223b924: mov r13, r14
    r13 = v3721;

    // 0x18223b927: xor r12, r9
    r12 = v5377;

    // 0x18223b92e: mov rcx, r12
    rcx = v5390;

    // 0x18223b935: mov rbx, r12
    rbx = v5390;

    // 0x18223b967: mov r9, r14
    r9 = v3721;

    // 0x18223b96a: xor r9, rax
    r9 = v5457;

    // 0x18223b971: mov rcx, r9
    rcx = v5468;

    // 0x18223b978: mov rbx, r9
    rbx = v5468;

    // 0x18223b99d: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3698;

    // 0x18223b9aa: add r9, r8
    r9 = v4916;

    // 0x18223b9b7: sub rax, r9
    rax = v5549;

    // 0x18223b9d8: xor r14, rbx
    r14 = v5592;

    // 0x18223b9df: mov rcx, r14
    rcx = v5601;

    // 0x18223b9e6: mov r12, r14
    r12 = v5601;

    // 0x18223ba13: mov rdi, qword ptr [rbp - 0x30]
    rdi = v4004;

    // 0x18223ba2c: xor r13, rdi
    r13 = v5684;

    // 0x18223ba33: mov rcx, r13
    rcx = v5693;

    // 0x18223ba3a: mov r14, r13
    r14 = v5693;

    // 0x18223ba3d: mov r12, r13
    r12 = v5693;

    // 0x18223ba4c: mov r13, rbx
    r13 = v5726;

    // 0x18223ba59: mov rcx, r14
    rcx = v5746;

    // 0x18223ba5c: sub rcx, r8
    rcx = v5753;

    // 0x18223ba5f: sub rcx, r10
    rcx = v5755;

    // 0x18223ba62: sub rcx, rsi
    rcx = v5763;

    // 0x18223ba65: sub rcx, rax
    rcx = v5771;

    // 0x18223ba75: add r9, qword ptr [rbp - 0x68]
    r9 = v2794;

    // 0x18223ba79: add r9, rax
    r9 = v5797;

    // 0x18223ba91: add rax, rdx
    rax = v5815;

    // 0x18223baa5: mov r10, qword ptr [rbp - 0xe8]
    r10 = v2966;

    // 0x18223baaf: mov rax, r9
    rax = v5868;

    // 0x18223bab2: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v2807;

    // 0x18223bab9: sub rax, rcx
    rax = t58;

    // 0x18223bac6: add rsi, rax
    rsi = t59;

    // 0x18223bac9: mov rax, qword ptr [rbp - 0x58]
    rax = v4753;

    // 0x18223bacd: or rax, qword ptr [rbp - 0x60]
    rax = v4621;

    // 0x18223bad5: mov r11, rax
    r11 = v5900;

    // 0x18223bae8: mov rax, rdx
    rax = v5922;

    // 0x18223baeb: sub rax, rcx
    rax = t60;

    // 0x18223baee: sub rax, rsi
    rax = v5932;

    // 0x18223bafb: add rdi, rax
    rdi = t61;

    // 0x18223bafe: mov r8, qword ptr [rbp - 0x10]
    r8 = v5222;

    // 0x18223bb02: mov rbx, qword ptr [rbp - 0x38]
    rbx = v5092;

    // 0x18223bb06: or r8, rbx
    r8 = v5960;

    // 0x18223bb0d: add rdi, rsi
    rdi = v5907;

    // 0x18223bb10: add rcx, rdi
    rcx = v5878;

    // 0x18223bb13: or r13, qword ptr [rbp - 0x40]
    r13 = v5559;

    // 0x18223bb1e: add rdi, rcx
    rdi = v5981;

    // 0x18223bb48: mov rax, qword ptr [rbp - 0x50]
    rax = v2820;

    // 0x18223bb63: mov r10, qword ptr [rbp - 0x18]
    r10 = v2940;

    // 0x18223bb67: sub r10, rax
    r10 = t62;

    // 0x18223bb6a: sub r10, rsi
    r10 = v6079;

    // 0x18223bb71: add r10, rsi
    r10 = v6073;

    // 0x18223bb74: add rax, r10
    rax = v6045;

    // 0x18223bb7e: add r10, rax
    r10 = v6107;

    // 0x18223bba5: mov rsi, r12
    rsi = v6155;

    // 0x18223bba8: mov r15, qword ptr [rbp - 0x110]
    r15 = v2833;

    // 0x18223bbaf: sub rsi, r15
    rsi = t63;

    // 0x18223bbb6: mov r10, rcx
    r10 = v6172;

    // 0x18223bbb9: sub r10, r15
    r10 = t64;

    // 0x18223bbbc: sub r10, rsi
    r10 = v6198;

    // 0x18223bbc3: add r10, rsi
    r10 = v6192;

    // 0x18223bbc6: add r15, r10
    r15 = v6182;

    // 0x18223bbc9: mov rsi, r13
    rsi = v5989;

    // 0x18223bbcc: or rsi, qword ptr [rbp - 0x10]
    rsi = v5222;

    // 0x18223bbd7: add r10, r15
    r10 = v6226;

    // 0x18223bbda: mov rax, qword ptr [rbp - 0x70]
    rax = v5669;

    // 0x18223bbde: sub r12, rax
    r12 = v6155;

    // 0x18223bbe9: sub rcx, rax
    rcx = v6172;

    // 0x18223bbec: sub rcx, r12
    rcx = v6288;

    // 0x18223bbf3: add rcx, r12
    rcx = v6273;

    // 0x18223bbf6: add rax, rcx
    rax = v6308;

    // 0x18223bc00: add rcx, rax
    rcx = v6316;

    // 0x18223bc03: mov rax, qword ptr [rbp - 0xf0]
    rax = v3420;

    // 0x18223bc21: sub rdx, rbx
    rdx = v6364;

    // 0x18223bc31: mov rax, qword ptr [rbp - 0xf8]
    rax = v3457;

    // 0x18223bc38: sub rax, rbx
    rax = v6394;

    // 0x18223bc3b: add rbx, qword ptr [rbp - 0x100]
    rbx = v3484;

    // 0x18223bc46: sub rax, rsi
    rax = v6396;

    // 0x18223bc49: add rbx, rsi
    rbx = v6404;

    // 0x18223bc50: add rbx, rax
    rbx = v6424;

    // 0x18223bc6c: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3897;

    // 0x18223bc73: mov r11, qword ptr [rbp - 0x48]
    r11 = v2953;

    // 0x18223bc77: sub r9, r11
    r9 = t65;

    // 0x18223bc7a: mov rdx, qword ptr [rbp - 0x78]
    rdx = v5198;

    // 0x18223bc7e: or rdx, qword ptr [rbp - 0x80]
    rdx = t66;

    // 0x18223bc82: setne dl
    rdx = t67;

    // 0x18223bc85: mov r12, qword ptr [rbp - 0x90]
    r12 = v4729;

    // 0x18223bc93: or dl, al
    rdx = t68;

    // 0x18223bc95: and dl, r15b
    rdx = t69;

    // 0x18223bc9f: mov r12, qword ptr [rbp - 0xb0]
    r12 = v2792;

    // 0x18223bca6: mov r15, qword ptr [rbp - 0x28]
    r15 = v5838;

    // 0x18223bcb3: mov rax, qword ptr [rbp - 0x18]
    rax = v6127;

    // 0x18223bcd7: movzx ecx, dl
    rcx = t70;

    // 0x18223bcda: and ecx, eax
    rcx = t71;

    // 0x18223bcdc: or rcx, r13
    rcx = v6616;

    // 0x18223bcdf: imul rcx, r9
    rcx = t72;

    // 0x18223bce3: add rcx, r11
    rcx = t73;

    // 0x18223bcee: or r8, qword ptr [rbp - 0x20]
    r8 = v5911;

    // 0x18223bcfa: mov rax, qword ptr [rbp - 0xd0]
    rax = v3781;

    // 0x18223bd01: sub rax, r8
    rax = v6664;

    // 0x18223bd08: add r8, qword ptr [rbp - 0xd8]
    r8 = v3802;

    // 0x18223bd0f: add r8, rax
    r8 = v6678;

    // 0x18223bd1a: mov rax, qword ptr [rbp - 0x98]
    rax = v4824;

    // 0x18223bd24: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2794;

    // 0x18223bd38: mov r9, qword ptr [rbp - 0x10]
    r9 = v5222;

    // 0x18223bd40: sub r14, rcx
    r14 = v6707;

    // 0x18223bd50: add rcx, rax
    rcx = v6717;

    // 0x18223bd60: mov r11, qword ptr [rbp - 0x30]
    r11 = v5726;

    // 0x18223bd68: add rax, rdx
    rax = v6769;

    // 0x18223bda4: add rax, qword ptr [rbp - 0x88]
    rax = t74;

    // 0x18223bdbd: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4415;

    // 0x18223bde0: add rcx, rdx
    rcx = v6871;

    // 0x18223bde8: sub rdx, rcx
    rdx = v6867;

    // 0x18223bdf5: add rsi, rdx
    rsi = v6893;

    // 0x18223bdfd: sub rdx, rsi
    rdx = v6885;

    // 0x18223be0a: add rdi, rdx
    rdi = v6915;

    // 0x18223be12: sub rdx, rdi
    rdx = v6907;

    // 0x18223be1f: add r8, rdx
    r8 = v6937;

    // 0x18223be26: sub rdx, r8
    rdx = v6929;

    // 0x18223be33: add r9, rdx
    r9 = v6959;

    // 0x18223be3b: sub rdx, r9
    rdx = v6951;

    // 0x18223be48: add r10, rdx
    r10 = v6981;

    // 0x18223be4f: add rax, qword ptr [rbp - 0x108]
    rax = v2992;

    // 0x18223be56: add rax, rcx
    rax = v6995;

    // 0x18223be59: add rax, rsi
    rax = v7003;

    // 0x18223be5c: add rax, rdi
    rax = v7011;

    // 0x18223be5f: add rax, r8
    rax = v7019;

    // 0x18223be62: add rax, r9
    rax = v7027;

    // 0x18223be65: add rax, r10
    rax = v7035;

    // 0x18223be7f: pop rbp
    rbp = v2057;

    // 0x182223349: mov rsp, r12
    rsp = v6528;

    // 0x18221a20d: mov rbx, qword ptr [rsp + 0x10]
    rbx = v6008;

    // 0x18221a212: mov r12, qword ptr [rsp + 0x18]
    r12 = 0x600000000400;

    // 0x18221a217: movups xmm7, xmmword ptr [rsp + 0x20]
    zmm7 = 0x0;

    // 0x18221a21c: mov r15, qword ptr [rsp + 0x30]
    r15 = v2055;

    // 0x18221a221: mov rdx, qword ptr [rsp + 0x38]
    rdx = v6554;

    // 0x18221a226: mov r13, qword ptr [rsp + 0x40]
    r13 = v2053;

    // 0x18221a22b: movups xmm0, xmmword ptr [rsp + 0x48]
    zmm0 = 0x0;

    // 0x18221a230: mov r14, qword ptr [rsp + 0x58]
    r14 = v6255;

    // 0x18221a235: movups xmm14, xmmword ptr [rsp + 0x60]
    zmm14 = 0x0;

    // 0x18221a23b: mov r8, qword ptr [rsp + 0x70]
    r8 = v6336;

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
    rcx = v6436;

    // 0x18221a2d4: mov r9, qword ptr [rsp + 0x170]
    r9 = v6634;

    // 0x18221a2dc: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x18221a2e4: mov rax, qword ptr [rsp + 0x190]
    rax = v6686;

    // 0x18005c624: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18005c625: mov r10, rcx
    r10 = v7149;

    // 0x18005c632: mov rsi, rdx
    rsi = v7103;

    // 0x18005c639: mov rax, rsi
    rax = v7215;

    // 0x18005c640: mov rcx, rsi
    rcx = v7215;

    // 0x18005c66c: xor rcx, rdx
    rcx = 0x8b49c41cd1dd4635;

    // 0x18005c68c: xor rsi, rax
    rsi = 0xeb31db55338c69c6;

    // 0x18005c68f: mov r11, rcx
    r11 = v7270;

    // 0x18005c697: mov rax, r11
    rax = v7300;

    // 0x18005c69d: div r8
    rax = 0xffffffffffffffff;
    rdx = 0x3cb92246865d569f;

    // 0x18221a000: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fee4f = t75;
    *(uint8_t*)0x7fff001fee4e = t76;
    *(uint8_t*)0x7fff001fee4d = t77;
    *(uint8_t*)0x7fff001fee4c = t78;
    *(uint8_t*)0x7fff001fee4b = t79;
    *(uint8_t*)0x7fff001fee4a = t80;
    *(uint8_t*)0x7fff001fee49 = t81;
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
    *(uint8_t*)0x7fff001fee6f = t82;
    *(uint8_t*)0x7fff001fee6e = t83;
    *(uint8_t*)0x7fff001fee6d = t84;
    *(uint8_t*)0x7fff001fee6c = t85;
    *(uint8_t*)0x7fff001fee6b = t86;
    *(uint8_t*)0x7fff001fee6a = t87;
    *(uint8_t*)0x7fff001fee69 = t88;
    *(uint64_t*)0x7fff001fee68 = v2055;

    // 0x18221a014: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fee77 = t89;
    *(uint8_t*)0x7fff001fee76 = t90;
    *(uint8_t*)0x7fff001fee75 = t91;
    *(uint8_t*)0x7fff001fee74 = t92;
    *(uint8_t*)0x7fff001fee73 = t93;
    *(uint8_t*)0x7fff001fee72 = t94;
    *(uint8_t*)0x7fff001fee71 = t95;
    *(uint64_t*)0x7fff001fee70 = v2049;

    // 0x18221a019: mov qword ptr [rsp + 0x40], r13
    *(uint8_t*)0x7fff001fee7f = t96;
    *(uint8_t*)0x7fff001fee7e = t97;
    *(uint8_t*)0x7fff001fee7d = t98;
    *(uint8_t*)0x7fff001fee7c = t99;
    *(uint8_t*)0x7fff001fee7b = t100;
    *(uint8_t*)0x7fff001fee7a = t101;
    *(uint8_t*)0x7fff001fee79 = t102;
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
    *(uint8_t*)0x7fff001fee97 = t103;
    *(uint8_t*)0x7fff001fee96 = t104;
    *(uint8_t*)0x7fff001fee95 = t105;
    *(uint8_t*)0x7fff001fee94 = t106;
    *(uint8_t*)0x7fff001fee93 = t107;
    *(uint8_t*)0x7fff001fee92 = t108;
    *(uint8_t*)0x7fff001fee91 = t109;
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
    *(uint8_t*)0x7fff001feeaf = t110;
    *(uint8_t*)0x7fff001feeae = t111;
    *(uint8_t*)0x7fff001feead = t112;
    *(uint8_t*)0x7fff001feeac = t113;
    *(uint8_t*)0x7fff001feeab = t114;
    *(uint8_t*)0x7fff001feeaa = t115;
    *(uint8_t*)0x7fff001feea9 = t116;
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
    *(uint8_t*)0x7fff001fef1f = t117;
    *(uint8_t*)0x7fff001fef1e = t118;
    *(uint8_t*)0x7fff001fef1d = t119;
    *(uint8_t*)0x7fff001fef1c = t120;
    *(uint8_t*)0x7fff001fef1b = t121;
    *(uint8_t*)0x7fff001fef1a = t122;
    *(uint8_t*)0x7fff001fef19 = t123;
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
    *(uint8_t*)0x7fff001fef5f = t124;
    *(uint8_t*)0x7fff001fef5e = t125;
    *(uint8_t*)0x7fff001fef5d = t126;
    *(uint8_t*)0x7fff001fef5c = t127;
    *(uint8_t*)0x7fff001fef5b = t128;
    *(uint8_t*)0x7fff001fef5a = t129;
    *(uint8_t*)0x7fff001fef59 = t130;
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
    *(uint8_t*)0x7fff001fef77 = t131;
    *(uint8_t*)0x7fff001fef76 = t132;
    *(uint8_t*)0x7fff001fef75 = t133;
    *(uint8_t*)0x7fff001fef74 = t134;
    *(uint8_t*)0x7fff001fef73 = t135;
    *(uint8_t*)0x7fff001fef72 = t136;
    *(uint8_t*)0x7fff001fef71 = t137;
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
    *(uint8_t*)0x7fff001fefa7 = t138;
    *(uint8_t*)0x7fff001fefa6 = t139;
    *(uint8_t*)0x7fff001fefa5 = t140;
    *(uint8_t*)0x7fff001fefa4 = t141;
    *(uint8_t*)0x7fff001fefa3 = t142;
    *(uint8_t*)0x7fff001fefa2 = t143;
    *(uint8_t*)0x7fff001fefa1 = t144;
    *(uint64_t*)0x7fff001fefa0 = v2048;

    // 0x18221a0d9: mov qword ptr [rsp + 0x170], r9
    *(uint8_t*)0x7fff001fefaf = t145;
    *(uint8_t*)0x7fff001fefae = t146;
    *(uint8_t*)0x7fff001fefad = t147;
    *(uint8_t*)0x7fff001fefac = t148;
    *(uint8_t*)0x7fff001fefab = t149;
    *(uint8_t*)0x7fff001fefaa = t150;
    *(uint8_t*)0x7fff001fefa9 = t151;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2598;

    // 0x18221a109: push rbx
    *(uint8_t*)0x7fff001fee27 = t75;
    *(uint8_t*)0x7fff001fee26 = t76;
    *(uint8_t*)0x7fff001fee25 = t77;
    *(uint8_t*)0x7fff001fee24 = t78;
    *(uint8_t*)0x7fff001fee23 = t79;
    *(uint8_t*)0x7fff001fee22 = t80;
    *(uint8_t*)0x7fff001fee21 = t81;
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

    // 0x1822223b3: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1800512da: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1800512eb: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18223b07a: push rbp
    *(uint8_t*)0x7fff001fee37 = t131;
    *(uint8_t*)0x7fff001fee36 = t132;
    *(uint8_t*)0x7fff001fee35 = t133;
    *(uint8_t*)0x7fff001fee34 = t134;
    *(uint8_t*)0x7fff001fee33 = t135;
    *(uint8_t*)0x7fff001fee32 = t136;
    *(uint8_t*)0x7fff001fee31 = t137;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18223b08c: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0xf7;
    *(uint8_t*)0x7fff001fedce = 0x9e;
    *(uint8_t*)0x7fff001fedcd = 0x3a;
    *(uint8_t*)0x7fff001fedcc = 0x1f;
    *(uint8_t*)0x7fff001fedcb = 0xbd;
    *(uint8_t*)0x7fff001fedca = 0xbc;
    *(uint8_t*)0x7fff001fedc9 = 0xf6;
    *(uint64_t*)0x7fff001fedc8 = v2794;

    // 0x18223b095: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = t152;
    *(uint8_t*)0x7fff001fed76 = t153;
    *(uint8_t*)0x7fff001fed75 = t154;
    *(uint8_t*)0x7fff001fed74 = t155;
    *(uint8_t*)0x7fff001fed73 = t156;
    *(uint8_t*)0x7fff001fed72 = t157;
    *(uint8_t*)0x7fff001fed71 = t158;
    *(uint64_t*)0x7fff001fed70 = v2807;

    // 0x18223b0a1: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x60;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x4;
    *(uint64_t*)0x7fff001fede0 = v2820;

    // 0x18223b0aa: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t159;
    *(uint8_t*)0x7fff001fed26 = t160;
    *(uint8_t*)0x7fff001fed25 = t161;
    *(uint8_t*)0x7fff001fed24 = t162;
    *(uint8_t*)0x7fff001fed23 = t163;
    *(uint8_t*)0x7fff001fed22 = t164;
    *(uint8_t*)0x7fff001fed21 = t165;
    *(uint64_t*)0x7fff001fed20 = v2833;

    // 0x18223b0d0: cmp r15, rax
    *(bytes<0>*)<sym> = 0xa48655fa557419d2;

    // 0x18223b0e9: cmp r15, rdi
    *(bytes<0>*)<sym> = 0xfc338fc00772c49a;

    // 0x18223b0fa: cmp r15, rdi
    *(bytes<0>*)<sym> = 0xfc338fc00772c499;

    // 0x18223b100: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x18223b110: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v2792;

    // 0x18223b11e: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t166;
    *(uint8_t*)0x7fff001fee1e = t167;
    *(uint8_t*)0x7fff001fee1d = t168;
    *(uint8_t*)0x7fff001fee1c = t169;
    *(uint8_t*)0x7fff001fee1b = t170;
    *(uint8_t*)0x7fff001fee1a = t171;
    *(uint8_t*)0x7fff001fee19 = t172;
    *(uint64_t*)0x7fff001fee18 = v2940;

    // 0x18223b129: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t173;
    *(uint8_t*)0x7fff001fedee = t174;
    *(uint8_t*)0x7fff001feded = t175;
    *(uint8_t*)0x7fff001fedec = t176;
    *(uint8_t*)0x7fff001fedeb = t177;
    *(uint8_t*)0x7fff001fedea = t178;
    *(uint8_t*)0x7fff001fede9 = t179;
    *(uint64_t*)0x7fff001fede8 = v2953;

    // 0x18223b134: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xf0;
    *(uint64_t*)0x7fff001fed48 = v2966;

    // 0x18223b142: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2979;

    // 0x18223b169: cmp r10, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x18223b199: cmp r9, r11
    *(bytes<0>*)<sym> = v3057;

    // 0x18223b1f4: mov qword ptr [rdx + r8], r10
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x82;
    *(uint8_t*)0x1a = 0x1d;
    *(uint8_t*)0x19 = 0x37;
    *(uint64_t*)0x18 = v3197;

    // 0x18223b240: mov qword ptr [rdx + rsi], r8
    *(uint8_t*)0x7 = 0x1d;
    *(uint8_t*)0x6 = 0x1b;
    *(uint8_t*)0x5 = 0x18;
    *(uint8_t*)0x4 = 0xc0;
    *(uint8_t*)0x3 = 0xdc;
    *(uint8_t*)0x2 = 0x4a;
    *(uint8_t*)0x1 = 0x6c;
    *(uint64_t*)0x0 = v3270;

    // 0x18223b28e: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x7f;
    *(uint8_t*)0x7fff001fed2a = 0xff;
    *(uint8_t*)0x7fff001fed29 = 0xbd;
    *(uint64_t*)0x7fff001fed28 = v2992;

    // 0x18223b2ac: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0xc4;
    *(uint8_t*)0x7fff001fed46 = 0x28;
    *(uint8_t*)0x7fff001fed45 = 0xb8;
    *(uint8_t*)0x7fff001fed44 = 0x9a;
    *(uint8_t*)0x7fff001fed43 = 0xbf;
    *(uint8_t*)0x7fff001fed42 = 0x1a;
    *(uint8_t*)0x7fff001fed41 = 0xca;
    *(uint64_t*)0x7fff001fed40 = v3420;

    // 0x18223b2d0: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0xe4;
    *(uint8_t*)0x7fff001fed3e = 0x39;
    *(uint8_t*)0x7fff001fed3d = 0x8e;
    *(uint8_t*)0x7fff001fed3c = 0x5a;
    *(uint8_t*)0x7fff001fed3b = 0x96;
    *(uint8_t*)0x7fff001fed3a = 0x7b;
    *(uint8_t*)0x7fff001fed39 = 0x2e;
    *(uint64_t*)0x7fff001fed38 = v3457;

    // 0x18223b2eb: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x71;
    *(uint8_t*)0x7fff001fed32 = 0xcf;
    *(uint8_t*)0x7fff001fed31 = 0xf4;
    *(uint64_t*)0x7fff001fed30 = v3484;

    // 0x18223b2ff: mov qword ptr [r9 + rdx], r8
    *(uint8_t*)0x1821d3717 = 0x0;
    *(uint8_t*)0x1821d3716 = 0x0;
    *(uint8_t*)0x1821d3715 = 0x0;
    *(uint8_t*)0x1821d3714 = 0x0;
    *(uint8_t*)0x1821d3713 = 0x71;
    *(uint8_t*)0x1821d3712 = 0xcf;
    *(uint8_t*)0x1821d3711 = 0xf4;
    *(uint64_t*)0x1821d3710 = v3503;

    // 0x18223b33b: cmp r15, r9
    *(bytes<0>*)<sym> = 0xd0453e6e65c32f87;

    // 0x18223b33e: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x18223b34e: cmp r15, r9
    *(bytes<0>*)<sym> = 0xd0453e6e65c32f88;

    // 0x18223b354: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3595;

    // 0x18223b3d0: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = 0xff;
    *(uint8_t*)0x7fff001fed56 = 0xff;
    *(uint8_t*)0x7fff001fed55 = 0xff;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x3b;
    *(uint8_t*)0x7fff001fed52 = 0x3f;
    *(uint8_t*)0x7fff001fed51 = 0xdc;
    *(uint64_t*)0x7fff001fed50 = v3735;

    // 0x18223b3f8: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = t180;
    *(uint8_t*)0x7fff001fed66 = t181;
    *(uint8_t*)0x7fff001fed65 = t182;
    *(uint8_t*)0x7fff001fed64 = t183;
    *(uint8_t*)0x7fff001fed63 = t184;
    *(uint8_t*)0x7fff001fed62 = t185;
    *(uint8_t*)0x7fff001fed61 = t186;
    *(uint64_t*)0x7fff001fed60 = v3781;

    // 0x18223b40c: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0xc4;
    *(uint8_t*)0x7fff001fed5a = 0xc0;
    *(uint8_t*)0x7fff001fed59 = 0x23;
    *(uint64_t*)0x7fff001fed58 = v3802;

    // 0x18223b427: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3698;

    // 0x18223b43b: mov qword ptr [r9 + rdx], r8
    *(uint8_t*)0x1821d371f = 0x0;
    *(uint8_t*)0x1821d371e = 0x0;
    *(uint8_t*)0x1821d371d = 0x0;
    *(uint8_t*)0x1821d371c = 0x0;
    *(uint8_t*)0x1821d371b = 0xc4;
    *(uint8_t*)0x1821d371a = 0xc0;
    *(uint8_t*)0x1821d3719 = 0x23;
    *(uint64_t*)0x1821d3718 = v3862;

    // 0x18223b44d: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x1d;
    *(uint8_t*)0x7fff001fed6e = 0x1b;
    *(uint8_t*)0x7fff001fed6d = 0x18;
    *(uint8_t*)0x7fff001fed6c = 0xc0;
    *(uint8_t*)0x7fff001fed6b = 0xdc;
    *(uint8_t*)0x7fff001fed6a = 0x4a;
    *(uint8_t*)0x7fff001fed69 = 0x6c;
    *(uint64_t*)0x7fff001fed68 = v3897;

    // 0x18223b4a5: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t187;
    *(uint8_t*)0x7fff001fee06 = t188;
    *(uint8_t*)0x7fff001fee05 = t189;
    *(uint8_t*)0x7fff001fee04 = t190;
    *(uint8_t*)0x7fff001fee03 = t191;
    *(uint8_t*)0x7fff001fee02 = t192;
    *(uint8_t*)0x7fff001fee01 = t193;
    *(uint64_t*)0x7fff001fee00 = v4004;

    // 0x18223b5d4: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x49efb1f93f70be41;

    // 0x18223b605: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4415;

    // 0x18223b64f: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x49;
    *(uint8_t*)0x7fff001fed96 = 0x3;
    *(uint8_t*)0x7fff001fed95 = 0x90;
    *(uint8_t*)0x7fff001fed94 = 0x77;
    *(uint8_t*)0x7fff001fed93 = 0x7d;
    *(uint8_t*)0x7fff001fed92 = 0xe2;
    *(uint8_t*)0x7fff001fed91 = 0x57;
    *(uint64_t*)0x7fff001fed90 = v4504;

    // 0x18223b695: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x91;
    *(uint8_t*)0x7fff001fed8e = 0xb6;
    *(uint8_t*)0x7fff001fed8d = 0xf3;
    *(uint8_t*)0x7fff001fed8c = 0x69;
    *(uint8_t*)0x7fff001fed8b = 0x94;
    *(uint8_t*)0x7fff001fed8a = 0x89;
    *(uint8_t*)0x7fff001fed89 = 0x4b;
    *(uint64_t*)0x7fff001fed88 = v4582;

    // 0x18223b6a6: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0xa4;

    // 0x18223b6af: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4621;

    // 0x18223b70a: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0xc4;
    *(uint8_t*)0x7fff001feda6 = 0xe;
    *(uint8_t*)0x7fff001feda5 = 0x34;
    *(uint8_t*)0x7fff001feda4 = 0x58;
    *(uint8_t*)0x7fff001feda3 = 0xa0;
    *(uint8_t*)0x7fff001feda2 = 0x34;
    *(uint8_t*)0x7fff001feda1 = 0x1d;
    *(uint64_t*)0x7fff001feda0 = v4729;

    // 0x18223b722: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4753;

    // 0x18223b755: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0xe2;
    *(uint8_t*)0x7fff001fed9e = 0x8;
    *(uint8_t*)0x7fff001fed9d = 0x97;
    *(uint8_t*)0x7fff001fed9c = 0xa0;
    *(uint8_t*)0x7fff001fed9b = 0xe;
    *(uint8_t*)0x7fff001fed9a = 0x4d;
    *(uint8_t*)0x7fff001fed99 = 0xd0;
    *(uint64_t*)0x7fff001fed98 = v4824;

    // 0x18223b83d: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5092;

    // 0x18223b848: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t194;
    *(uint8_t*)0x7fff001fedb6 = t195;
    *(uint8_t*)0x7fff001fedb5 = t196;
    *(uint8_t*)0x7fff001fedb4 = t197;
    *(uint8_t*)0x7fff001fedb3 = t198;
    *(uint8_t*)0x7fff001fedb2 = t199;
    *(uint8_t*)0x7fff001fedb1 = t200;
    *(uint64_t*)0x7fff001fedb0 = v5109;

    // 0x18223b890: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t201;
    *(uint8_t*)0x7fff001fedbe = t202;
    *(uint8_t*)0x7fff001fedbd = t203;
    *(uint8_t*)0x7fff001fedbc = t204;
    *(uint8_t*)0x7fff001fedbb = t205;
    *(uint8_t*)0x7fff001fedba = t206;
    *(uint8_t*)0x7fff001fedb9 = t207;
    *(uint64_t*)0x7fff001fedb8 = v5198;

    // 0x18223b8a2: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5222;

    // 0x18223b8d5: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = t208;
    *(uint8_t*)0x7fff001fedae = t209;
    *(uint8_t*)0x7fff001fedad = t210;
    *(uint8_t*)0x7fff001fedac = t211;
    *(uint8_t*)0x7fff001fedab = t212;
    *(uint8_t*)0x7fff001fedaa = t213;
    *(uint8_t*)0x7fff001feda9 = t214;
    *(uint64_t*)0x7fff001feda8 = v5291;

    // 0x18223b9bd: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5559;

    // 0x18223ba06: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xd05f2c956bd03f30;

    // 0x18223ba1b: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5669;

    // 0x18223ba89: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5726;

    // 0x18223ba94: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x52;
    *(uint8_t*)0x7fff001fee0e = 0xdb;
    *(uint8_t*)0x7fff001fee0d = 0x1d;
    *(uint8_t*)0x7fff001fee0c = 0x68;
    *(uint8_t*)0x7fff001fee0b = 0x8d;
    *(uint8_t*)0x7fff001fee0a = 0xf;
    *(uint8_t*)0x7fff001fee09 = 0x68;
    *(uint64_t*)0x7fff001fee08 = v5838;

    // 0x18223bb81: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x60;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x4;
    *(uint64_t*)0x7fff001fee18 = v6127;

    // 0x18223bbe5: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5911;

    // 0x18223bcaa: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee47 = 0x52;
    *(uint8_t*)0x7fff001fee46 = 0xdb;
    *(uint8_t*)0x7fff001fee45 = 0x1d;
    *(uint8_t*)0x7fff001fee44 = 0x68;
    *(uint8_t*)0x7fff001fee43 = 0x8d;
    *(uint8_t*)0x7fff001fee42 = 0xf;
    *(uint8_t*)0x7fff001fee41 = 0x68;
    *(uint64_t*)0x7fff001fee40 = v6530;

    // 0x18223bcae: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t215;
    *(uint8_t*)0x7fff001fee4e = t216;
    *(uint8_t*)0x7fff001fee4d = t217;
    *(uint8_t*)0x7fff001fee4c = t218;
    *(uint8_t*)0x7fff001fee4b = t219;
    *(uint8_t*)0x7fff001fee4a = t220;
    *(uint8_t*)0x7fff001fee49 = t221;
    *(uint64_t*)0x7fff001fee48 = v6008;

    // 0x18223bcb7: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x60;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x4;
    *(uint64_t*)0x7fff001fee70 = v6554;

    // 0x18223bcbc: mov qword ptr [r12 + 0x50], r10
    *(uint8_t*)0x7fff001fee97 = t222;
    *(uint8_t*)0x7fff001fee96 = t223;
    *(uint8_t*)0x7fff001fee95 = t224;
    *(uint8_t*)0x7fff001fee94 = t225;
    *(uint8_t*)0x7fff001fee93 = t226;
    *(uint8_t*)0x7fff001fee92 = t227;
    *(uint8_t*)0x7fff001fee91 = t228;
    *(uint64_t*)0x7fff001fee90 = v6255;

    // 0x18223bcc1: mov qword ptr [r12 + 0x68], rcx
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v6336;

    // 0x18223bcc6: mov qword ptr [r12 + 0x160], rbx
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x71;
    *(uint8_t*)0x7fff001fefa2 = 0xcf;
    *(uint8_t*)0x7fff001fefa1 = 0xf4;
    *(uint64_t*)0x7fff001fefa0 = v6436;

    // 0x18223bcd7: movzx ecx, dl
    *(bytes<0>*)<sym> = t229;
    *(bytes<0>*)<sym> = t230;

    // 0x18223bcda: and ecx, eax
    *(bytes<0>*)<sym> = t231;

    // 0x18223bce6: mov qword ptr [r12 + 0x168], rcx
    *(uint8_t*)0x7fff001fefaf = t232;
    *(uint8_t*)0x7fff001fefae = t233;
    *(uint8_t*)0x7fff001fefad = t234;
    *(uint8_t*)0x7fff001fefac = t235;
    *(uint8_t*)0x7fff001fefab = t236;
    *(uint8_t*)0x7fff001fefaa = t237;
    *(uint8_t*)0x7fff001fefa9 = t238;
    *(uint64_t*)0x7fff001fefa8 = v6634;

    // 0x18223bd12: mov qword ptr [r12 + 0x188], r8
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0xc4;
    *(uint8_t*)0x7fff001fefca = 0xc0;
    *(uint8_t*)0x7fff001fefc9 = 0x23;
    *(uint64_t*)0x7fff001fefc8 = v6686;

    // 0x18223bd6b: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xad;
    *(uint8_t*)0x7fff001fefde = 0x1f;
    *(uint8_t*)0x7fff001fefdd = 0x88;
    *(uint8_t*)0x7fff001fefdc = 0xc2;
    *(uint8_t*)0x7fff001fefdb = 0x36;
    *(uint8_t*)0x7fff001fefda = 0xbb;
    *(uint8_t*)0x7fff001fefd9 = 0xbd;
    *(uint64_t*)0x7fff001fefd8 = v6783;

    // 0x18223bd7d: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v6802;

    // 0x18223bd8f: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v6815;

    // 0x18223bdab: mov qword ptr [r12 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = t239;
    *(uint8_t*)0x7fff001feff6 = t240;
    *(uint8_t*)0x7fff001feff5 = t241;
    *(uint8_t*)0x7fff001feff4 = t242;
    *(uint8_t*)0x7fff001feff3 = t243;
    *(uint8_t*)0x7fff001feff2 = t244;
    *(uint8_t*)0x7fff001feff1 = t245;
    *(uint64_t*)0x7fff001feff0 = v6838;

    // 0x18222334c: call 0x18221a20d
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x82;
    *(uint8_t*)0x7fff001fee3a = 0x22;
    *(uint8_t*)0x7fff001fee39 = 0x33;
    *(uint64_t*)0x7fff001fee38 = 0x182223351;

    // 0x182223359: call 0x18005c622
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x82;
    *(uint8_t*)0x7fff001feffa = 0x22;
    *(uint8_t*)0x7fff001feff9 = 0x33;
    *(uint64_t*)0x7fff001feff8 = 0x18222335e;

    // 0x18005c622: push rsi
    *(uint8_t*)0x7fff001feff7 = t246;
    *(uint8_t*)0x7fff001feff6 = t247;
    *(uint8_t*)0x7fff001feff5 = t248;
    *(uint8_t*)0x7fff001feff4 = t249;
    *(uint8_t*)0x7fff001feff3 = t250;
    *(uint8_t*)0x7fff001feff2 = t251;
    *(uint8_t*)0x7fff001feff1 = t252;
    *(uint64_t*)0x7fff001feff0 = v7139;

    // 0x18005c623: push rdi
    *(uint8_t*)0x7fff001fefef = t253;
    *(uint8_t*)0x7fff001fefee = t254;
    *(uint8_t*)0x7fff001fefed = t255;
    *(uint8_t*)0x7fff001fefec = t256;
    *(uint8_t*)0x7fff001fefeb = t257;
    *(uint8_t*)0x7fff001fefea = t258;
    *(uint8_t*)0x7fff001fefe9 = t259;
    *(uint64_t*)0x7fff001fefe8 = v7129;

    // 0x18005c624: push rbx
    *(uint8_t*)0x7fff001fefe7 = t260;
    *(uint8_t*)0x7fff001fefe6 = t261;
    *(uint8_t*)0x7fff001fefe5 = t262;
    *(uint8_t*)0x7fff001fefe4 = t263;
    *(uint8_t*)0x7fff001fefe3 = t264;
    *(uint8_t*)0x7fff001fefe2 = t265;
    *(uint8_t*)0x7fff001fefe1 = t266;
    *(uint64_t*)0x7fff001fefe0 = v7095;

    // 0x18005c66f: test r9, r9
    *(bytes<0>*)<sym> = v7151;

    // 0x18005c692: test r9, rcx
    *(bytes<0>*)<sym> = t267;
```
