# Devirtualized pseudocode — chain driver_1403e76d7

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e76d7` |
| seed | `0xbc1c2867ae6d10e9` |
| insns_emulated | `4000` |
| expected_insns | `815` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x42872164ab55a85b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 776 |
| raw mem_writes | 7263 |
| stmts after lifting | 8039 |
| constant-only writes before fold | 7377 |
| constant-only writes after fold  | 7377 |
| byte-stores coalesced | 96 |
| stmts killed by DCE | 6773 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0x42872164ab558ff5
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x42872164ab55a85d
```

## CSE common sub-expressions

```
    t1 = (v4768 ^ v4764)
    t2 = (v4770 * v4764)
    t3 = (v4781 >> 0x3c)
    t4 = (v4790 >> 0x20)
    t5 = (v4792 >> (zext<64>(extract<7:0>(v4783)) & 0x3f))
    t6 = (v4799 ^ v4777)
    t7 = (v4814 * v4764)
    t8 = (v4827 ^ v4825)
    t9 = (v4831 * v4825)
   t10 = (v4842 >> 0x3c)
   t11 = (v4851 >> 0x20)
   t12 = (v4853 >> (zext<64>(extract<7:0>(v4844)) & 0x3f))
   t13 = (v4860 ^ v4838)
   t14 = (v4867 * v4825)
   t15 = (v4821 ^ v4874)
   t16 = (v4885 ^ v4878)
   t17 = (v4909 ^ v4907)
   t18 = (v4911 * v4907)
   t19 = (v4922 >> 0x3c)
   t20 = (v4931 >> 0x20)
   t21 = (v4933 >> (zext<64>(extract<7:0>(v4924)) & 0x3f))
   t22 = (v4940 ^ v4918)
   t23 = (v4947 * v4907)
   t24 = (v4954 ^ v4874)
   t25 = (v4965 ^ v4958)
   t26 = (v5038 | v4967)
   t27 = concat(extract<63:8>(v4958), ((v5045 == 1) ? 0x1 : 0x0))
   t28 = (v5051 ^ v5049)
   t29 = (v5055 * v5049)
   t30 = (v5066 >> 0x3c)
   t31 = (v5075 >> 0x20)
   t32 = (v5077 >> (zext<64>(extract<7:0>(v5068)) & 0x3f))
   t33 = concat(extract<63:8>(v4958), 0x0)
   t34 = (v5084 ^ v5062)
   t35 = (v5098 * v5049)
   t36 = (v5105 ^ v4874)
   t37 = (v5116 ^ v5109)
   t38 = concat(0x0, ((v5130 == 1) ? 0x1 : 0x0))
   t39 = (v5147 ^ v5145)
   t40 = (v5149 * v5145)
   t41 = (v5160 >> 0x3c)
   t42 = (v5169 >> 0x20)
   t43 = (v5171 >> (zext<64>(extract<7:0>(v5162)) & 0x3f))
   t44 = (v5178 ^ v5156)
   t45 = (v5194 * v5145)
   t46 = (v5201 ^ v4874)
   t47 = (v5270 + v5220)
   t48 = (v5752 - v5750)
   t49 = -(v5810)
   t50 = (v5986 & v5996)
   t51 = (v5969 >> 0x28)
   t52 = zext<?>(v6030)
   t53 = zext<?>(v6046)
   t54 = zext<?>(v6070)
   t55 = (v6071 << 0x28)
   t56 = (v6095 * v6086)
   t57 = (v6093 - v6101)
   t58 = (v6097 - v6101)
   t59 = (v6255 | v4887)
   t60 = (v6272 - v6274)
   t61 = (v6257 | v4967)
   t62 = concat(0x0, ((v6309 == 0) ? 0x1 : 0x0))
   t63 = concat(0x0, (((v6309 == 0) ? 0x1 : 0x0) | 0x1))
   t64 = concat(0x0, ((((v6309 == 0) ? 0x1 : 0x0) | 0x1) & 0xe7))
   t65 = zext<?>(v6398)
   t66 = (v6403 * v6276)
   t67 = (v6410 + v6274)
   t68 = (v6511 - v6509)
   t69 = -(v6509)
   t70 = extract<63:56>(v2048)
   t71 = extract<55:48>(v2048)
   t72 = extract<47:40>(v2048)
   t73 = extract<39:32>(v2048)
   t74 = extract<31:24>(v2048)
   t75 = extract<23:16>(v2048)
   t76 = extract<15:8>(v2048)
   t77 = extract<63:56>(v2050)
   t78 = extract<55:48>(v2050)
   t79 = extract<47:40>(v2050)
   t80 = extract<39:32>(v2050)
   t81 = extract<31:24>(v2050)
   t82 = extract<23:16>(v2050)
   t83 = extract<15:8>(v2050)
   t84 = extract<63:56>(v2054)
   t85 = extract<55:48>(v2054)
   t86 = extract<47:40>(v2054)
   t87 = extract<39:32>(v2054)
   t88 = extract<31:24>(v2054)
   t89 = extract<23:16>(v2054)
   t90 = extract<15:8>(v2054)
   t91 = extract<63:56>(v2058)
   t92 = extract<55:48>(v2058)
   t93 = extract<47:40>(v2058)
   t94 = extract<39:32>(v2058)
   t95 = extract<31:24>(v2058)
   t96 = extract<23:16>(v2058)
   t97 = extract<15:8>(v2058)
   t98 = extract<63:56>(v2056)
   t99 = extract<55:48>(v2056)
  t100 = extract<47:40>(v2056)
  t101 = extract<39:32>(v2056)
  t102 = extract<31:24>(v2056)
  t103 = extract<23:16>(v2056)
  t104 = extract<15:8>(v2056)
  t105 = extract<63:56>(v2051)
  t106 = extract<55:48>(v2051)
  t107 = extract<47:40>(v2051)
  t108 = extract<39:32>(v2051)
  t109 = extract<31:24>(v2051)
  t110 = extract<23:16>(v2051)
  t111 = extract<15:8>(v2051)
  t112 = extract<63:56>(v2053)
  t113 = extract<55:48>(v2053)
  t114 = extract<47:40>(v2053)
  t115 = extract<39:32>(v2053)
  t116 = extract<31:24>(v2053)
  t117 = extract<23:16>(v2053)
  t118 = extract<15:8>(v2053)
  t119 = extract<63:56>(v2055)
  t120 = extract<55:48>(v2055)
  t121 = extract<47:40>(v2055)
  t122 = extract<39:32>(v2055)
  t123 = extract<31:24>(v2055)
  t124 = extract<23:16>(v2055)
  t125 = extract<15:8>(v2055)
  t126 = extract<63:56>(v2057)
  t127 = extract<55:48>(v2057)
  t128 = extract<47:40>(v2057)
  t129 = extract<39:32>(v2057)
  t130 = extract<31:24>(v2057)
  t131 = extract<23:16>(v2057)
  t132 = extract<15:8>(v2057)
  t133 = extract<63:56>(v2403)
  t134 = extract<55:48>(v2403)
  t135 = extract<47:40>(v2403)
  t136 = extract<39:32>(v2403)
  t137 = extract<31:24>(v2403)
  t138 = extract<23:16>(v2403)
  t139 = extract<15:8>(v2403)
  t140 = extract<63:56>(v2059)
  t141 = extract<55:48>(v2059)
  t142 = extract<47:40>(v2059)
  t143 = extract<39:32>(v2059)
  t144 = extract<31:24>(v2059)
  t145 = extract<23:16>(v2059)
  t146 = extract<15:8>(v2059)
  t147 = extract<63:56>(v2049)
  t148 = extract<55:48>(v2049)
  t149 = extract<47:40>(v2049)
  t150 = extract<39:32>(v2049)
  t151 = extract<31:24>(v2049)
  t152 = extract<23:16>(v2049)
  t153 = extract<15:8>(v2049)
  t154 = extract<63:56>(v2931)
  t155 = extract<55:48>(v2931)
  t156 = extract<47:40>(v2931)
  t157 = extract<39:32>(v2931)
  t158 = extract<31:24>(v2931)
  t159 = extract<23:16>(v2931)
  t160 = extract<15:8>(v2931)
  t161 = extract<63:56>(v3119)
  t162 = extract<55:48>(v3119)
  t163 = extract<47:40>(v3119)
  t164 = extract<39:32>(v3119)
  t165 = extract<31:24>(v3119)
  t166 = extract<23:16>(v3119)
  t167 = extract<15:8>(v3119)
  t168 = extract<63:56>(v3134)
  t169 = extract<55:48>(v3134)
  t170 = extract<47:40>(v3134)
  t171 = extract<39:32>(v3134)
  t172 = extract<31:24>(v3134)
  t173 = extract<23:16>(v3134)
  t174 = extract<15:8>(v3134)
  t175 = extract<63:56>(v3149)
  t176 = extract<55:48>(v3149)
  t177 = extract<47:40>(v3149)
  t178 = extract<39:32>(v3149)
  t179 = extract<31:24>(v3149)
  t180 = extract<23:16>(v3149)
  t181 = extract<15:8>(v3149)
  t182 = extract<63:56>(v3162)
  t183 = extract<55:48>(v3162)
  t184 = extract<47:40>(v3162)
  t185 = extract<39:32>(v3162)
  t186 = extract<31:24>(v3162)
  t187 = extract<23:16>(v3162)
  t188 = extract<15:8>(v3162)
  t189 = extract<63:56>(v3175)
  t190 = extract<55:48>(v3175)
  t191 = extract<47:40>(v3175)
  t192 = extract<39:32>(v3175)
  t193 = extract<31:24>(v3175)
  t194 = extract<23:16>(v3175)
  t195 = extract<15:8>(v3175)
  t196 = extract<63:56>(v3188)
  t197 = extract<55:48>(v3188)
  t198 = extract<47:40>(v3188)
  t199 = extract<39:32>(v3188)
  t200 = extract<31:24>(v3188)
  t201 = extract<23:16>(v3188)
  t202 = extract<15:8>(v3188)
  t203 = extract<63:56>(v3201)
  t204 = extract<55:48>(v3201)
  t205 = extract<47:40>(v3201)
  t206 = extract<39:32>(v3201)
  t207 = extract<31:24>(v3201)
  t208 = extract<23:16>(v3201)
  t209 = extract<15:8>(v3201)
  t210 = extract<63:56>(v3214)
  t211 = extract<55:48>(v3214)
  t212 = extract<47:40>(v3214)
  t213 = extract<39:32>(v3214)
  t214 = extract<31:24>(v3214)
  t215 = extract<23:16>(v3214)
  t216 = extract<15:8>(v3214)
  t217 = extract<63:56>(v4887)
  t218 = extract<55:48>(v4887)
  t219 = extract<47:40>(v4887)
  t220 = extract<39:32>(v4887)
  t221 = extract<31:24>(v4887)
  t222 = extract<23:16>(v4887)
  t223 = extract<15:8>(v4887)
  t224 = extract<63:56>(v4967)
  t225 = extract<55:48>(v4967)
  t226 = extract<47:40>(v4967)
  t227 = extract<39:32>(v4967)
  t228 = extract<31:24>(v4967)
  t229 = extract<23:16>(v4967)
  t230 = extract<15:8>(v4967)
  t231 = extract<63:56>(v5125)
  t232 = extract<55:48>(v5125)
  t233 = extract<47:40>(v5125)
  t234 = extract<39:32>(v5125)
  t235 = extract<31:24>(v5125)
  t236 = extract<23:16>(v5125)
  t237 = extract<15:8>(v5125)
  t238 = extract<31:0>(v6021)
  t239 = (extract<31:0>(v6021) + zext<?>(v6040))
  t240 = (v6046 - (v6030 + zext<?>(v6064)))
  t241 = extract<63:56>(v5868)
  t242 = extract<55:48>(v5868)
  t243 = extract<47:40>(v5868)
  t244 = extract<39:32>(v5868)
  t245 = extract<31:24>(v5868)
  t246 = extract<23:16>(v5868)
  t247 = extract<15:8>(v5868)
  t248 = extract<63:56>(v6143)
  t249 = extract<55:48>(v6143)
  t250 = extract<47:40>(v6143)
  t251 = extract<39:32>(v6143)
  t252 = extract<31:24>(v6143)
  t253 = extract<23:16>(v6143)
  t254 = extract<15:8>(v6143)
  t255 = ((((v6309 == 0) ? 0x1 : 0x0) | 0x1) & 0xe7)
  t256 = zext<?>(v6397)
  t257 = extract<63:56>(v6414)
  t258 = extract<55:48>(v6414)
  t259 = extract<47:40>(v6414)
  t260 = extract<39:32>(v6414)
  t261 = extract<31:24>(v6414)
  t262 = extract<23:16>(v6414)
  t263 = extract<15:8>(v6414)
  t264 = extract<63:56>(v6494)
  t265 = extract<55:48>(v6494)
  t266 = extract<47:40>(v6494)
  t267 = extract<39:32>(v6494)
  t268 = extract<31:24>(v6494)
  t269 = extract<23:16>(v6494)
  t270 = extract<15:8>(v6494)
  t271 = extract<63:56>(v6555)
  t272 = extract<55:48>(v6555)
  t273 = extract<47:40>(v6555)
  t274 = extract<39:32>(v6555)
  t275 = extract<31:24>(v6555)
  t276 = extract<23:16>(v6555)
  t277 = extract<15:8>(v6555)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14215941b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1410cd5d8: mov rbp, rsp
    rbp = v2783;

    // 0x1410cd5e2: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x1410cd5ea: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v2744;

    // 0x1410cd604: mov rdi, rcx
    rdi = v2826;

    // 0x1410cd61b: mov rdx, rsi
    rdx = v2805;

    // 0x1410cd61e: mov r8, rsi
    r8 = v2805;

    // 0x1410cd63c: mov r9, rdi
    r9 = v2828;

    // 0x1410cd667: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1410cd66c: add rax, rdx
    rax = v2929;

    // 0x1410cd6b0: mov r11, rdi
    r11 = v3006;

    // 0x1410cd6d4: mov r14, r11
    r14 = v3008;

    // 0x1410cd704: add rdi, rax
    rdi = v2952;

    // 0x1410cd707: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1410cd70f: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1410cd718: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x1410cd720: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x1410cd72f: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2406;

    // 0x1410cd737: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x1410cd746: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x1410cd752: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x1410cd761: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x1410cd770: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x1410cd77c: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x1410cd78b: mov rax, qword ptr [r12 + 0x198]
    rax = v2729;

    // 0x1410cd7a5: mov rax, rcx
    rax = v3253;

    // 0x1410cd7d2: sub r8, rsi
    r8 = v3306;

    // 0x1410cd7e5: add rdi, rsi
    rdi = v3336;

    // 0x1410cd7e8: mov r8, r9
    r8 = v2886;

    // 0x1410cd7f3: add rdi, rax
    rdi = v3344;

    // 0x1410cd82b: sub rcx, rax
    rcx = v3428;

    // 0x1410cd83e: add r9, rax
    r9 = v3454;

    // 0x1410cd845: add r9, rsi
    r9 = v3462;

    // 0x1410cd84d: mov r14, r10
    r14 = v3147;

    // 0x1410cd850: mov rdx, r10
    rdx = v3147;

    // 0x1410cd856: mov rax, r10
    rax = v3147;

    // 0x1410cd86e: mov r15, r8
    r15 = v3515;

    // 0x1410cd875: add r15, r11
    r15 = v3511;

    // 0x1410cd886: mov rcx, r12
    rcx = v3547;

    // 0x1410cd88d: add rcx, r15
    rcx = v3528;

    // 0x1410cd8aa: mov r10, rcx
    r10 = v3560;

    // 0x1410cd8b0: add r10, r10
    r10 = v3588;

    // 0x1410cd8b3: add rcx, rsi
    rcx = v3584;

    // 0x1410cd8b6: mov rbx, rcx
    rbx = v3603;

    // 0x1410cd8b9: sub rcx, r10
    rcx = v3603;

    // 0x1410cd8d6: mov r10, r14
    r10 = v3484;

    // 0x1410cd905: mov r10, rdx
    r10 = v3577;

    // 0x1410cd95c: mov r12, qword ptr [rbp - 0x20]
    r12 = v2807;

    // 0x1410cd96a: mov r15, r10
    r15 = v3848;

    // 0x1410cd97e: mov r8, r14
    r8 = v3484;

    // 0x1410cd981: xor r8, rsi
    r8 = v3895;

    // 0x1410cd988: mov rcx, r8
    rcx = v3906;

    // 0x1410cd98f: mov rax, r8
    rax = v3906;

    // 0x1410cd9b7: mov r8, r14
    r8 = v3484;

    // 0x1410cd9ba: xor r8, rdx
    r8 = v3956;

    // 0x1410cd9c1: mov rcx, r8
    rcx = v3967;

    // 0x1410cd9c8: mov rsi, r8
    rsi = v3967;

    // 0x1410cd9f3: mov r10, r14
    r10 = v3484;

    // 0x1410cd9f6: xor r10, r8
    r10 = v4024;

    // 0x1410cd9fd: mov rcx, r10
    rcx = v4035;

    // 0x1410cda04: mov rax, r10
    rax = v4035;

    // 0x1410cda22: mov r10, r14
    r10 = v3484;

    // 0x1410cda2c: xor r10, r8
    r10 = v4082;

    // 0x1410cda33: mov rcx, r10
    rcx = v4104;

    // 0x1410cda3a: mov rbx, r10
    rbx = v4104;

    // 0x1410cda6d: add r11, r15
    r11 = v3882;

    // 0x1410cda82: xor r14, rax
    r14 = v4197;

    // 0x1410cda89: mov rcx, r14
    rcx = v4206;

    // 0x1410cda90: mov r10, r14
    r10 = v4206;

    // 0x1410cdac4: mov r8, rcx
    r8 = v4274;

    // 0x1410cdad1: mov rsi, rdi
    rsi = v4272;

    // 0x1410cdad4: mov r10, rdi
    r10 = v4272;

    // 0x1410cdad7: xor rsi, rax
    rsi = v4278;

    // 0x1410cdade: mov rcx, rsi
    rcx = v4291;

    // 0x1410cdae5: mov rdi, rsi
    rdi = v4291;

    // 0x1410cdaf2: mov rbx, r8
    rbx = v4320;

    // 0x1410cdb0d: mov r8, r10
    r8 = v4282;

    // 0x1410cdb10: xor r8, rsi
    r8 = v4351;

    // 0x1410cdb17: mov rcx, r8
    rcx = v4362;

    // 0x1410cdb1e: mov rax, r8
    rax = v4362;

    // 0x1410cdb3c: mov r8, r10
    r8 = v4282;

    // 0x1410cdb3f: mov r14, r10
    r14 = v4282;

    // 0x1410cdb42: xor r8, rsi
    r8 = v4409;

    // 0x1410cdb49: mov rcx, r8
    rcx = v4422;

    // 0x1410cdb50: mov r10, r8
    r10 = v4422;

    // 0x1410cdb82: mov r13, qword ptr [rbp - 0x18]
    r13 = v3008;

    // 0x1410cdb96: sub rsi, rdx
    rsi = v4502;

    // 0x1410cdbb5: mov r10, r14
    r10 = v4413;

    // 0x1410cdbbc: xor r10, r8
    r10 = v4538;

    // 0x1410cdbc3: mov rcx, r10
    rcx = v4560;

    // 0x1410cdbca: mov rbx, r10
    rbx = v4560;

    // 0x1410cdc09: mov r11, rcx
    r11 = v4643;

    // 0x1410cdc1a: mov r8, r14
    r8 = v4413;

    // 0x1410cdc1d: xor r8, rax
    r8 = v4663;

    // 0x1410cdc24: mov rcx, r8
    rcx = v4674;

    // 0x1410cdc2b: mov r9, r8
    r9 = v4674;

    // 0x1410cdc46: add rsi, rdx
    rsi = v4487;

    // 0x1410cdc49: mov rax, r9
    rax = v4714;

    // 0x1410cdc4c: sub rax, rsi
    rax = v4740;

    // 0x1410cdc6a: mov r8, qword ptr [rbp - 0x48]
    r8 = v3201;

    // 0x1410cdc6e: mov rdi, r8
    rdi = v4766;

    // 0x1410cdc71: xor rdi, rax
    rdi = t1;

    // 0x1410cdc74: imul rdi, rax
    rdi = t2;

    // 0x1410cdc78: mov rcx, rdi
    rcx = v4777;

    // 0x1410cdc7b: shr rcx, 0x3c
    rcx = t3;

    // 0x1410cdc7f: mov rdx, rdi
    rdx = v4777;

    // 0x1410cdc82: shr rdx, 0x20
    rdx = t4;

    // 0x1410cdc86: shr rdx, cl
    rdx = t5;

    // 0x1410cdc89: add r10, rsi
    r10 = v4732;

    // 0x1410cdc8c: xor rdx, rdi
    rdx = t6;

    // 0x1410cdc8f: imul rdx, rax
    rdx = t7;

    // 0x1410cdc9d: mov rdi, r8
    rdi = v4766;

    // 0x1410cdca0: mov r9, r8
    r9 = v4766;

    // 0x1410cdca3: xor rdi, rsi
    rdi = t8;

    // 0x1410cdca6: imul rdi, rsi
    rdi = t9;

    // 0x1410cdcaa: mov rcx, rdi
    rcx = v4838;

    // 0x1410cdcad: shr rcx, 0x3c
    rcx = t10;

    // 0x1410cdcb1: mov rax, rdi
    rax = v4838;

    // 0x1410cdcb4: shr rax, 0x20
    rax = t11;

    // 0x1410cdcb8: shr rax, cl
    rax = t12;

    // 0x1410cdcbb: xor rax, rdi
    rax = t13;

    // 0x1410cdcbe: imul rax, rsi
    rax = t14;

    // 0x1410cdcc2: xor rdx, rax
    rdx = t15;

    // 0x1410cdccf: xor rcx, rdx
    rcx = t16;

    // 0x1410cdcd2: mov r8, rcx
    r8 = v4887;

    // 0x1410cdce6: mov rsi, r9
    rsi = v4829;

    // 0x1410cdce9: xor rsi, rdx
    rsi = t17;

    // 0x1410cdcec: imul rsi, rdx
    rsi = t18;

    // 0x1410cdcf0: mov rcx, rsi
    rcx = v4918;

    // 0x1410cdcf3: shr rcx, 0x3c
    rcx = t19;

    // 0x1410cdcf7: mov rdi, rsi
    rdi = v4918;

    // 0x1410cdcfa: shr rdi, 0x20
    rdi = t20;

    // 0x1410cdcfe: shr rdi, cl
    rdi = t21;

    // 0x1410cdd01: xor rdi, rsi
    rdi = t22;

    // 0x1410cdd04: imul rdi, rdx
    rdi = t23;

    // 0x1410cdd08: xor rdi, rax
    rdi = t24;

    // 0x1410cdd15: xor rdx, rdi
    rdx = t25;

    // 0x1410cdd2b: mov r13, r12
    r13 = v3857;

    // 0x1410cdd2e: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3085;

    // 0x1410cdd3f: sub r14, r10
    r14 = v5011;

    // 0x1410cdd4d: mov rcx, r8
    rcx = v4894;

    // 0x1410cdd50: or rcx, rdx
    rcx = t26;

    // 0x1410cdd53: sete dil
    rdi = t27;

    // 0x1410cdd61: mov r8, r9
    r8 = v4829;

    // 0x1410cdd64: mov r11, r9
    r11 = v4829;

    // 0x1410cdd67: xor r8, rdx
    r8 = t28;

    // 0x1410cdd6a: imul r8, rdx
    r8 = t29;

    // 0x1410cdd6e: mov rcx, r8
    rcx = v5062;

    // 0x1410cdd71: shr rcx, 0x3c
    rcx = t30;

    // 0x1410cdd75: mov r9, r8
    r9 = v5062;

    // 0x1410cdd78: shr r9, 0x20
    r9 = t31;

    // 0x1410cdd7c: shr r9, cl
    r9 = t32;

    // 0x1410cdd7f: and dil, sil
    rdi = t33;

    // 0x1410cdd82: xor r9, r8
    r9 = t34;

    // 0x1410cdd85: imul r9, rdx
    r9 = t35;

    // 0x1410cdd89: xor r9, rax
    r9 = t36;

    // 0x1410cdd99: xor rcx, r9
    rcx = t37;

    // 0x1410cdda0: sete r15b
    r15 = t38;

    // 0x1410cddae: mov r9, r11
    r9 = v5053;

    // 0x1410cddb1: xor r9, r8
    r9 = t39;

    // 0x1410cddb4: imul r9, r8
    r9 = t40;

    // 0x1410cddb8: mov rcx, r9
    rcx = v5156;

    // 0x1410cddbb: shr rcx, 0x3c
    rcx = t41;

    // 0x1410cddbf: mov rdx, r9
    rdx = v5156;

    // 0x1410cddc2: shr rdx, 0x20
    rdx = t42;

    // 0x1410cddc6: shr rdx, cl
    rdx = t43;

    // 0x1410cddd0: xor rdx, r9
    rdx = t44;

    // 0x1410cddd3: imul rdx, r8
    rdx = t45;

    // 0x1410cddd7: xor rdx, rax
    rdx = t46;

    // 0x1410cddda: sub rdx, r10
    rdx = v5205;

    // 0x1410cdddd: sub rdx, r14
    rdx = v5212;

    // 0x1410cddea: mov r12, qword ptr [rbp - 0x50]
    r12 = v3240;

    // 0x1410cddee: mov rdi, r12
    rdi = v5230;

    // 0x1410cddf1: xor rdi, rax
    rdi = v5228;

    // 0x1410cddf8: mov rcx, rdi
    rcx = v5241;

    // 0x1410cddff: mov r9, rdi
    r9 = v5241;

    // 0x1410cde13: add rsi, rdx
    rsi = t47;

    // 0x1410cde27: mov rdi, r12
    rdi = v5230;

    // 0x1410cde2a: xor rdi, rdx
    rdi = v5291;

    // 0x1410cde31: mov rcx, rdi
    rcx = v5302;

    // 0x1410cde38: mov rax, rdi
    rax = v5302;

    // 0x1410cde63: mov r9, r12
    r9 = v5230;

    // 0x1410cde66: xor r9, rdx
    r9 = v5358;

    // 0x1410cde6d: mov rcx, r9
    rcx = v5369;

    // 0x1410cde74: mov rbx, r9
    rbx = v5369;

    // 0x1410cde9c: mov r8, qword ptr [rbp - 0x10]
    r8 = v2886;

    // 0x1410cdea7: add r13, r10
    r13 = v4806;

    // 0x1410cdeb4: sub rdx, r13
    rdx = v5450;

    // 0x1410cded3: mov r11, r12
    r11 = v5230;

    // 0x1410cded6: xor r11, rdi
    r11 = v5486;

    // 0x1410cdedd: mov rcx, r11
    rcx = v5497;

    // 0x1410cdee4: mov r9, r11
    r9 = v5497;

    // 0x1410cdf0e: mov r8, rdi
    r8 = v5568;

    // 0x1410cdf1b: xor r12, r9
    r12 = v5572;

    // 0x1410cdf22: mov rcx, r12
    rcx = v5581;

    // 0x1410cdf29: mov r11, r12
    r11 = v5581;

    // 0x1410cdf43: mov rax, r11
    rax = v5630;

    // 0x1410cdf46: sub rax, r10
    rax = v5637;

    // 0x1410cdf49: sub rax, r14
    rax = v5639;

    // 0x1410cdf4c: sub rax, rsi
    rax = v5647;

    // 0x1410cdf4f: sub rax, rdx
    rax = v5655;

    // 0x1410cdf5f: add r13, qword ptr [rbp - 0x70]
    r13 = v3106;

    // 0x1410cdf63: add r13, rdx
    r13 = v5681;

    // 0x1410cdf77: mov r12, r8
    r12 = v5612;

    // 0x1410cdf7a: add rax, rcx
    rax = v5699;

    // 0x1410cdf81: or r15, qword ptr [rbp - 0x78]
    r15 = v5021;

    // 0x1410cdf89: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3149;

    // 0x1410cdf90: mov rax, qword ptr [rbp - 0x30]
    rax = v3119;

    // 0x1410cdf94: sub rax, r8
    rax = t48;

    // 0x1410cdf97: mov rdx, r15
    rdx = v5732;

    // 0x1410cdf9a: or rdx, qword ptr [rbp - 0x58]
    rdx = v4512;

    // 0x1410cdf9e: or rdx, qword ptr [rbp - 0x18]
    rdx = v4643;

    // 0x1410cdfa6: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2807;

    // 0x1410cdfb0: mov r9, qword ptr [rbp - 0x50]
    r9 = v3240;

    // 0x1410cdfb4: mov rdi, r9
    rdi = v5799;

    // 0x1410cdfba: add rax, r8
    rax = v5750;

    // 0x1410cdfbd: mov r15, r8
    r15 = v5750;

    // 0x1410cdfce: sub rdi, rax
    rdi = t49;

    // 0x1410cdfd1: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5460;

    // 0x1410cdfd9: sub rcx, rax
    rcx = t49;

    // 0x1410cdfdc: sub rcx, rdi
    rcx = v5840;

    // 0x1410cdfdf: add rdi, rax
    rdi = v5810;

    // 0x1410cdfe6: add rdi, rcx
    rdi = v5856;

    // 0x1410cdfe9: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v2931;

    // 0x1410cdff4: mov r8, rdx
    r8 = v5771;

    // 0x1410cdffb: mov rax, qword ptr [rbp - 0xd0]
    rax = v2910;

    // 0x1410ce002: add rax, qword ptr [rbp - 0x60]
    rax = v3162;

    // 0x1410ce006: sub rax, rcx
    rax = v5897;

    // 0x1410ce009: add rcx, qword ptr [rbp - 0xd8]
    rcx = v2890;

    // 0x1410ce010: mov rdx, rcx
    rdx = v5913;

    // 0x1410ce020: mov rdx, r12
    rdx = v5711;

    // 0x1410ce023: or rdx, rsi
    rdx = v5834;

    // 0x1410ce02e: add rcx, rax
    rcx = v5953;

    // 0x1410ce031: mov rax, r9
    rax = v5799;

    // 0x1410ce034: mov rdx, r9
    rdx = v5799;

    // 0x1410ce037: mov rbx, qword ptr [rbp - 0x48]
    rbx = v3201;

    // 0x1410ce03b: or rdx, rbx
    rdx = v5969;

    // 0x1410ce03e: add r9, rbx
    r9 = v5969;

    // 0x1410ce041: mov r10, r9
    r10 = v5978;

    // 0x1410ce051: mov r14, rax
    r14 = v5965;

    // 0x1410ce057: and r10, rdx
    r10 = t50;

    // 0x1410ce05e: shr rbx, 0x28
    rbx = t51;

    // 0x1410ce065: or r13d, ebx
    r13 = t52;

    // 0x1410ce06b: adc eax, ebx
    rax = t53;

    // 0x1410ce073: sbb eax, r13d
    rax = t54;

    // 0x1410ce076: shl rax, 0x28
    rax = t55;

    // 0x1410ce07a: or rax, r9
    rax = v6079;

    // 0x1410ce07d: mov r9, rax
    r9 = v6086;

    // 0x1410ce08a: imul rdx, rax
    rdx = t56;

    // 0x1410ce08e: mov rax, qword ptr [rbp - 0xe0]
    rax = v3134;

    // 0x1410ce095: sub r9, rax
    r9 = t57;

    // 0x1410ce09c: sub rdx, rax
    rdx = t58;

    // 0x1410ce09f: sub rdx, r9
    rdx = v6115;

    // 0x1410ce0a6: add rdx, r9
    rdx = v6111;

    // 0x1410ce0a9: add rdx, rax
    rdx = v6101;

    // 0x1410ce0ac: or r8, rsi
    r8 = v5834;

    // 0x1410ce0af: mov rbx, rsi
    rbx = v5834;

    // 0x1410ce0bc: mov r14, qword ptr [rbp - 0xa0]
    r14 = v3484;

    // 0x1410ce0c7: mov r10, qword ptr [rbp - 0xa8]
    r10 = v3848;

    // 0x1410ce0d8: sub rax, r14
    rax = v6182;

    // 0x1410ce0df: add rax, r14
    rax = v6178;

    // 0x1410ce0e2: add rax, r10
    rax = v6168;

    // 0x1410ce0e5: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4413;

    // 0x1410ce0e9: sub r15, rsi
    r15 = v5818;

    // 0x1410ce0ec: mov r14, qword ptr [rbp - 0x28]
    r14 = v5732;

    // 0x1410ce0f0: or r14, rbx
    r14 = v6158;

    // 0x1410ce0f3: or r14, r12
    r14 = v5711;

    // 0x1410ce0f6: or r14, qword ptr [rbp - 0x18]
    r14 = v4643;

    // 0x1410ce0fe: mov r10, qword ptr [rbp - 0x80]
    r10 = v5125;

    // 0x1410ce102: or r10, qword ptr [rbp - 0x88]
    r10 = t59;

    // 0x1410ce109: add r14, rsi
    r14 = v6218;

    // 0x1410ce10c: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3162;

    // 0x1410ce110: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3227;

    // 0x1410ce117: sub rsi, r8
    rsi = t60;

    // 0x1410ce12c: or r10, qword ptr [rbp - 0x90]
    r10 = t61;

    // 0x1410ce133: mov r10, qword ptr [rbp - 0xc0]
    r10 = v2673;

    // 0x1410ce13a: mov r15, qword ptr [rbp - 0x10]
    r15 = v5713;

    // 0x1410ce15e: setne cl
    rcx = t62;

    // 0x1410ce161: or cl, bl
    rcx = t63;

    // 0x1410ce163: and cl, r9b
    rcx = t64;

    // 0x1410ce166: movzx ecx, cl
    rcx = t65;

    // 0x1410ce169: mov r9, qword ptr [rbp - 0x20]
    r9 = v5935;

    // 0x1410ce16d: or rcx, r9
    rcx = v6399;

    // 0x1410ce170: imul rcx, rsi
    rcx = t66;

    // 0x1410ce174: add rcx, r8
    rcx = t67;

    // 0x1410ce17e: mov rcx, qword ptr [rbp - 0x108]
    rcx = v2976;

    // 0x1410ce185: or rcx, r13
    rcx = v6433;

    // 0x1410ce188: mov rbx, qword ptr [rbp - 0x38]
    rbx = v5460;

    // 0x1410ce18c: or rcx, rbx
    rcx = v6435;

    // 0x1410ce18f: mov r8, qword ptr [rbp - 0x28]
    r8 = v5732;

    // 0x1410ce193: or rcx, r8
    rcx = v6444;

    // 0x1410ce196: or rcx, r12
    rcx = v6453;

    // 0x1410ce199: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4643;

    // 0x1410ce19d: or rcx, rdi
    rcx = v6460;

    // 0x1410ce1a0: mov rdx, rcx
    rdx = v6469;

    // 0x1410ce1ad: imul rcx, rdx
    rcx = v6478;

    // 0x1410ce1be: imul rdx, qword ptr [rbp - 0xf0]
    rdx = v3188;

    // 0x1410ce1cd: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3175;

    // 0x1410ce1d4: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3214;

    // 0x1410ce1db: sub rdx, rcx
    rdx = t68;

    // 0x1410ce1e3: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4413;

    // 0x1410ce1e7: sub rsi, rcx
    rsi = t69;

    // 0x1410ce1ea: sub rsi, rdx
    rsi = v6527;

    // 0x1410ce1f1: add rsi, rdx
    rsi = v6521;

    // 0x1410ce1f4: add rsi, rcx
    rsi = v6509;

    // 0x1410ce213: sub r11, rax
    r11 = v5630;

    // 0x1410ce223: add rax, qword ptr [rbp - 0x70]
    rax = v3106;

    // 0x1410ce238: add rdx, rcx
    rdx = v6616;

    // 0x1410ce24c: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4320;

    // 0x1410ce26f: add rcx, rdx
    rcx = v6661;

    // 0x1410ce277: sub rdx, rcx
    rdx = v6657;

    // 0x1410ce284: add rsi, rdx
    rsi = v6683;

    // 0x1410ce28b: sub rdx, rsi
    rdx = v6675;

    // 0x1410ce298: add rdi, rdx
    rdi = v6705;

    // 0x1410ce29f: sub rdx, rdi
    rdx = v6697;

    // 0x1410ce2ac: add r8, rdx
    r8 = v6727;

    // 0x1410ce2b3: sub rdx, r8
    rdx = v6719;

    // 0x1410ce2c0: add r9, rdx
    r9 = v6749;

    // 0x1410ce2c7: add rax, qword ptr [rbp - 0x68]
    rax = v2805;

    // 0x1410ce2cb: add rax, rcx
    rax = v6763;

    // 0x1410ce2ce: add rax, rsi
    rax = v6771;

    // 0x1410ce2d1: add rax, rdi
    rax = v6779;

    // 0x1410ce2d4: add rax, r8
    rax = v6787;

    // 0x1410ce2d7: add rax, r9
    rax = v6795;

    // 0x1410ce2eb: mov r12, r10
    r12 = v6311;

    // 0x1410ce2f5: pop rbp
    rbp = v2057;

    // 0x1403a1008: mov rsp, r12
    rsp = v6829;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5868;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5957;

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
    r9 = v6143;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6210;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6264;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6414;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6494;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6555;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403a1018: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t70;
    *(uint8_t*)0x7fff001fee4e = t71;
    *(uint8_t*)0x7fff001fee4d = t72;
    *(uint8_t*)0x7fff001fee4c = t73;
    *(uint8_t*)0x7fff001fee4b = t74;
    *(uint8_t*)0x7fff001fee4a = t75;
    *(uint8_t*)0x7fff001fee49 = t76;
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
    *(uint8_t*)0x7fff001fee77 = t77;
    *(uint8_t*)0x7fff001fee76 = t78;
    *(uint8_t*)0x7fff001fee75 = t79;
    *(uint8_t*)0x7fff001fee74 = t80;
    *(uint8_t*)0x7fff001fee73 = t81;
    *(uint8_t*)0x7fff001fee72 = t82;
    *(uint8_t*)0x7fff001fee71 = t83;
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
    *(uint8_t*)0x7fff001fee97 = t84;
    *(uint8_t*)0x7fff001fee96 = t85;
    *(uint8_t*)0x7fff001fee95 = t86;
    *(uint8_t*)0x7fff001fee94 = t87;
    *(uint8_t*)0x7fff001fee93 = t88;
    *(uint8_t*)0x7fff001fee92 = t89;
    *(uint8_t*)0x7fff001fee91 = t90;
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
    *(uint8_t*)0x7fff001feecf = t91;
    *(uint8_t*)0x7fff001feece = t92;
    *(uint8_t*)0x7fff001feecd = t93;
    *(uint8_t*)0x7fff001feecc = t94;
    *(uint8_t*)0x7fff001feecb = t95;
    *(uint8_t*)0x7fff001feeca = t96;
    *(uint8_t*)0x7fff001feec9 = t97;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t98;
    *(uint8_t*)0x7fff001fee26 = t99;
    *(uint8_t*)0x7fff001fee25 = t100;
    *(uint8_t*)0x7fff001fee24 = t101;
    *(uint8_t*)0x7fff001fee23 = t102;
    *(uint8_t*)0x7fff001fee22 = t103;
    *(uint8_t*)0x7fff001fee21 = t104;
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
    *(uint8_t*)0x7fff001fef2f = t105;
    *(uint8_t*)0x7fff001fef2e = t106;
    *(uint8_t*)0x7fff001fef2d = t107;
    *(uint8_t*)0x7fff001fef2c = t108;
    *(uint8_t*)0x7fff001fef2b = t109;
    *(uint8_t*)0x7fff001fef2a = t110;
    *(uint8_t*)0x7fff001fef29 = t111;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t112;
    *(uint8_t*)0x7fff001fef3e = t113;
    *(uint8_t*)0x7fff001fef3d = t114;
    *(uint8_t*)0x7fff001fef3c = t115;
    *(uint8_t*)0x7fff001fef3b = t116;
    *(uint8_t*)0x7fff001fef3a = t117;
    *(uint8_t*)0x7fff001fef39 = t118;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t119;
    *(uint8_t*)0x7fff001fef46 = t120;
    *(uint8_t*)0x7fff001fef45 = t121;
    *(uint8_t*)0x7fff001fef44 = t122;
    *(uint8_t*)0x7fff001fef43 = t123;
    *(uint8_t*)0x7fff001fef42 = t124;
    *(uint8_t*)0x7fff001fef41 = t125;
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
    *(uint8_t*)0x7fff001fef67 = t126;
    *(uint8_t*)0x7fff001fef66 = t127;
    *(uint8_t*)0x7fff001fef65 = t128;
    *(uint8_t*)0x7fff001fef64 = t129;
    *(uint8_t*)0x7fff001fef63 = t130;
    *(uint8_t*)0x7fff001fef62 = t131;
    *(uint8_t*)0x7fff001fef61 = t132;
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
    *(uint8_t*)0x7fff001fef97 = t133;
    *(uint8_t*)0x7fff001fef96 = t134;
    *(uint8_t*)0x7fff001fef95 = t135;
    *(uint8_t*)0x7fff001fef94 = t136;
    *(uint8_t*)0x7fff001fef93 = t137;
    *(uint8_t*)0x7fff001fef92 = t138;
    *(uint8_t*)0x7fff001fef91 = t139;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t140;
    *(uint8_t*)0x7fff001fef9e = t141;
    *(uint8_t*)0x7fff001fef9d = t142;
    *(uint8_t*)0x7fff001fef9c = t143;
    *(uint8_t*)0x7fff001fef9b = t144;
    *(uint8_t*)0x7fff001fef9a = t145;
    *(uint8_t*)0x7fff001fef99 = t146;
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
    *(uint8_t*)0x7fff001fefb7 = t147;
    *(uint8_t*)0x7fff001fefb6 = t148;
    *(uint8_t*)0x7fff001fefb5 = t149;
    *(uint8_t*)0x7fff001fefb4 = t150;
    *(uint8_t*)0x7fff001fefb3 = t151;
    *(uint8_t*)0x7fff001fefb2 = t152;
    *(uint8_t*)0x7fff001fefb1 = t153;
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

    // 0x1403e76ee: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14215942c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14215943a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14215944f: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x25;
    *(uint8_t*)0x7fff001fefe6 = 0xd6;
    *(uint8_t*)0x7fff001fefe5 = 0x77;
    *(uint8_t*)0x7fff001fefe4 = 0x81;
    *(uint8_t*)0x7fff001fefe3 = 0x9e;
    *(uint8_t*)0x7fff001fefe2 = 0x9d;
    *(uint8_t*)0x7fff001fefe1 = 0xef;
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1410cd5d7: push rbp
    *(uint8_t*)0x7fff001fee37 = t126;
    *(uint8_t*)0x7fff001fee36 = t127;
    *(uint8_t*)0x7fff001fee35 = t128;
    *(uint8_t*)0x7fff001fee34 = t129;
    *(uint8_t*)0x7fff001fee33 = t130;
    *(uint8_t*)0x7fff001fee32 = t131;
    *(uint8_t*)0x7fff001fee31 = t132;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1410cd5fe: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x4f1e21ea0cb80158;

    // 0x1410cd621: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x40;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x3d;
    *(uint64_t*)0x7fff001fedc8 = v2805;

    // 0x1410cd64c: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0xa0;
    *(uint8_t*)0x7fff001fed5e = 0x2a;
    *(uint8_t*)0x7fff001fed5d = 0xf5;
    *(uint8_t*)0x7fff001fed5c = 0x66;
    *(uint8_t*)0x7fff001fed5b = 0x87;
    *(uint8_t*)0x7fff001fed5a = 0x7;
    *(uint8_t*)0x7fff001fed59 = 0xc5;
    *(uint64_t*)0x7fff001fed58 = v2890;

    // 0x1410cd660: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v2910;

    // 0x1410cd66f: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t154;
    *(uint8_t*)0x7fff001fed6e = t155;
    *(uint8_t*)0x7fff001fed6d = t156;
    *(uint8_t*)0x7fff001fed6c = t157;
    *(uint8_t*)0x7fff001fed6b = t158;
    *(uint8_t*)0x7fff001fed6a = t159;
    *(uint8_t*)0x7fff001fed69 = t160;
    *(uint64_t*)0x7fff001fed68 = v2931;

    // 0x1410cd68f: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0xe9df2c7cf4429fc7;

    // 0x1410cd696: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v2976;

    // 0x1410cd6a9: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0xe9df2c7cf4429fc8;

    // 0x1410cd6d7: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v3008;

    // 0x1410cd6e5: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0x99b102aa596065a9;

    // 0x1410cd6e8: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1410cd6f9: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0x99b102aa596065aa;

    // 0x1410cd700: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v3085;

    // 0x1410cd70b: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0xa7;
    *(uint8_t*)0x7fff001fedc6 = 0x74;
    *(uint8_t*)0x7fff001fedc5 = 0xf4;
    *(uint8_t*)0x7fff001fedc4 = 0xd2;
    *(uint8_t*)0x7fff001fedc3 = 0xa8;
    *(uint8_t*)0x7fff001fedc2 = 0xec;
    *(uint8_t*)0x7fff001fedc1 = 0xde;
    *(uint64_t*)0x7fff001fedc0 = v3106;

    // 0x1410cd714: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t161;
    *(uint8_t*)0x7fff001fee06 = t162;
    *(uint8_t*)0x7fff001fee05 = t163;
    *(uint8_t*)0x7fff001fee04 = t164;
    *(uint8_t*)0x7fff001fee03 = t165;
    *(uint8_t*)0x7fff001fee02 = t166;
    *(uint8_t*)0x7fff001fee01 = t167;
    *(uint64_t*)0x7fff001fee00 = v3119;

    // 0x1410cd728: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t168;
    *(uint8_t*)0x7fff001fed56 = t169;
    *(uint8_t*)0x7fff001fed55 = t170;
    *(uint8_t*)0x7fff001fed54 = t171;
    *(uint8_t*)0x7fff001fed53 = t172;
    *(uint8_t*)0x7fff001fed52 = t173;
    *(uint8_t*)0x7fff001fed51 = t174;
    *(uint64_t*)0x7fff001fed50 = v3134;

    // 0x1410cd73f: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t175;
    *(uint8_t*)0x7fff001fed7e = t176;
    *(uint8_t*)0x7fff001fed7d = t177;
    *(uint8_t*)0x7fff001fed7c = t178;
    *(uint8_t*)0x7fff001fed7b = t179;
    *(uint8_t*)0x7fff001fed7a = t180;
    *(uint8_t*)0x7fff001fed79 = t181;
    *(uint64_t*)0x7fff001fed78 = v3149;

    // 0x1410cd74e: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t182;
    *(uint8_t*)0x7fff001fedd6 = t183;
    *(uint8_t*)0x7fff001fedd5 = t184;
    *(uint8_t*)0x7fff001fedd4 = t185;
    *(uint8_t*)0x7fff001fedd3 = t186;
    *(uint8_t*)0x7fff001fedd2 = t187;
    *(uint8_t*)0x7fff001fedd1 = t188;
    *(uint64_t*)0x7fff001fedd0 = v3162;

    // 0x1410cd75a: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t189;
    *(uint8_t*)0x7fff001fed36 = t190;
    *(uint8_t*)0x7fff001fed35 = t191;
    *(uint8_t*)0x7fff001fed34 = t192;
    *(uint8_t*)0x7fff001fed33 = t193;
    *(uint8_t*)0x7fff001fed32 = t194;
    *(uint8_t*)0x7fff001fed31 = t195;
    *(uint64_t*)0x7fff001fed30 = v3175;

    // 0x1410cd769: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t196;
    *(uint8_t*)0x7fff001fed46 = t197;
    *(uint8_t*)0x7fff001fed45 = t198;
    *(uint8_t*)0x7fff001fed44 = t199;
    *(uint8_t*)0x7fff001fed43 = t200;
    *(uint8_t*)0x7fff001fed42 = t201;
    *(uint8_t*)0x7fff001fed41 = t202;
    *(uint64_t*)0x7fff001fed40 = v3188;

    // 0x1410cd778: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t203;
    *(uint8_t*)0x7fff001fedee = t204;
    *(uint8_t*)0x7fff001feded = t205;
    *(uint8_t*)0x7fff001fedec = t206;
    *(uint8_t*)0x7fff001fedeb = t207;
    *(uint8_t*)0x7fff001fedea = t208;
    *(uint8_t*)0x7fff001fede9 = t209;
    *(uint64_t*)0x7fff001fede8 = v3201;

    // 0x1410cd784: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t210;
    *(uint8_t*)0x7fff001fed3e = t211;
    *(uint8_t*)0x7fff001fed3d = t212;
    *(uint8_t*)0x7fff001fed3c = t213;
    *(uint8_t*)0x7fff001fed3b = t214;
    *(uint8_t*)0x7fff001fed3a = t215;
    *(uint8_t*)0x7fff001fed39 = t216;
    *(uint64_t*)0x7fff001fed38 = v3214;

    // 0x1410cd793: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0xa2;
    *(uint8_t*)0x7fff001fed4e = 0xae;
    *(uint8_t*)0x7fff001fed4d = 0x77;
    *(uint8_t*)0x7fff001fed4c = 0x6d;
    *(uint8_t*)0x7fff001fed4b = 0xb0;
    *(uint8_t*)0x7fff001fed4a = 0x82;
    *(uint8_t*)0x7fff001fed49 = 0xf0;
    *(uint64_t*)0x7fff001fed48 = v3227;

    // 0x1410cd79e: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3240;

    // 0x1410cd7eb: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v2886;

    // 0x1410cd800: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v2807;

    // 0x1410cd878: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v2673;

    // 0x1410cd8cf: cmp rcx, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410cd90e: cmp r11, r15
    *(bytes<0>*)<sym> = v3511;

    // 0x1410cd914: cmp rdx, r15
    *(bytes<0>*)<sym> = v3577;

    // 0x1410cd93b: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410cd96d: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = 0x42;
    *(uint8_t*)0x7fff001fed8e = 0x87;
    *(uint8_t*)0x7fff001fed8d = 0x21;
    *(uint8_t*)0x7fff001fed8c = 0x64;
    *(uint8_t*)0x7fff001fed8b = 0xab;
    *(uint8_t*)0x7fff001fed8a = 0x55;
    *(uint8_t*)0x7fff001fed89 = 0x8f;
    *(uint64_t*)0x7fff001fed88 = v3848;

    // 0x1410cda25: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3484;

    // 0x1410cdab0: cmp r10, rax
    *(bytes<0>*)<sym> = 0x8adff2a75a5e88a8;

    // 0x1410cdaf5: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4320;

    // 0x1410cdb9d: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4512;

    // 0x1410cdbb8: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4413;

    // 0x1410cdbde: mov qword ptr [rcx + r9], r11
    *(uint8_t*)0x7fff001ff00f = 0x42;
    *(uint8_t*)0x7fff001ff00e = 0x87;
    *(uint8_t*)0x7fff001ff00d = 0x21;
    *(uint8_t*)0x7fff001ff00c = 0x64;
    *(uint8_t*)0x7fff001ff00b = 0xab;
    *(uint8_t*)0x7fff001ff00a = 0x55;
    *(uint8_t*)0x7fff001ff009 = 0x8f;
    *(uint64_t*)0x7fff001ff008 = v4173;

    // 0x1410cdbf9: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xe7ea705d9dd75665;

    // 0x1410cdc0c: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4643;

    // 0x1410cdc3f: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0xac;
    *(uint8_t*)0x7fff001fed9e = 0x31;
    *(uint8_t*)0x7fff001fed9d = 0x5b;
    *(uint8_t*)0x7fff001fed9c = 0xdb;
    *(uint8_t*)0x7fff001fed9b = 0xe9;
    *(uint8_t*)0x7fff001fed9a = 0x63;
    *(uint8_t*)0x7fff001fed99 = 0x9b;
    *(uint64_t*)0x7fff001fed98 = v4714;

    // 0x1410cdcd5: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t217;
    *(uint8_t*)0x7fff001fedae = t218;
    *(uint8_t*)0x7fff001fedad = t219;
    *(uint8_t*)0x7fff001fedac = t220;
    *(uint8_t*)0x7fff001fedab = t221;
    *(uint8_t*)0x7fff001fedaa = t222;
    *(uint8_t*)0x7fff001feda9 = t223;
    *(uint64_t*)0x7fff001feda8 = v4887;

    // 0x1410cdd18: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t224;
    *(uint8_t*)0x7fff001feda6 = t225;
    *(uint8_t*)0x7fff001feda5 = t226;
    *(uint8_t*)0x7fff001feda4 = t227;
    *(uint8_t*)0x7fff001feda3 = t228;
    *(uint8_t*)0x7fff001feda2 = t229;
    *(uint8_t*)0x7fff001feda1 = t230;
    *(uint64_t*)0x7fff001feda0 = v4967;

    // 0x1410cdd25: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0xe6;

    // 0x1410cdd45: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5021;

    // 0x1410cdd9c: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t231;
    *(uint8_t*)0x7fff001fedb6 = t232;
    *(uint8_t*)0x7fff001fedb5 = t233;
    *(uint8_t*)0x7fff001fedb4 = t234;
    *(uint8_t*)0x7fff001fedb3 = t235;
    *(uint8_t*)0x7fff001fedb2 = t236;
    *(uint8_t*)0x7fff001fedb1 = t237;
    *(uint64_t*)0x7fff001fedb0 = v5125;

    // 0x1410cdebb: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5460;

    // 0x1410cdf07: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x83cc5ba5ee6356df;

    // 0x1410cdf7d: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0xbb;
    *(uint8_t*)0x7fff001fee26 = 0x2;
    *(uint8_t*)0x7fff001fee25 = 0xff;
    *(uint8_t*)0x7fff001fee24 = 0x95;
    *(uint8_t*)0x7fff001fee23 = 0xe2;
    *(uint8_t*)0x7fff001fee22 = 0xf5;
    *(uint8_t*)0x7fff001fee21 = 0x75;
    *(uint64_t*)0x7fff001fee20 = v5713;

    // 0x1410cdf85: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5732;

    // 0x1410cdff7: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5771;

    // 0x1410ce026: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5935;

    // 0x1410ce065: or r13d, ebx
    *(bytes<0>*)<sym> = t238;

    // 0x1410ce068: cmp r10, r14
    *(bytes<0>*)<sym> = v6007;

    // 0x1410ce06b: adc eax, ebx
    *(bytes<0>*)<sym> = t239;

    // 0x1410ce070: cmp r10, r9
    *(bytes<0>*)<sym> = v6007;

    // 0x1410ce073: sbb eax, r13d
    *(bytes<0>*)<sym> = t240;

    // 0x1410ce13e: mov qword ptr [r10], r15
    *(uint8_t*)0x7fff001fee47 = 0xbb;
    *(uint8_t*)0x7fff001fee46 = 0x2;
    *(uint8_t*)0x7fff001fee45 = 0xff;
    *(uint8_t*)0x7fff001fee44 = 0x95;
    *(uint8_t*)0x7fff001fee43 = 0xe2;
    *(uint8_t*)0x7fff001fee42 = 0xf5;
    *(uint8_t*)0x7fff001fee41 = 0x75;
    *(uint64_t*)0x7fff001fee40 = v6313;

    // 0x1410ce141: mov qword ptr [r10 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t241;
    *(uint8_t*)0x7fff001fee4e = t242;
    *(uint8_t*)0x7fff001fee4d = t243;
    *(uint8_t*)0x7fff001fee4c = t244;
    *(uint8_t*)0x7fff001fee4b = t245;
    *(uint8_t*)0x7fff001fee4a = t246;
    *(uint8_t*)0x7fff001fee49 = t247;
    *(uint64_t*)0x7fff001fee48 = v5868;

    // 0x1410ce145: mov qword ptr [r10 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v5957;

    // 0x1410ce149: mov qword ptr [r10 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t248;
    *(uint8_t*)0x7fff001fef2e = t249;
    *(uint8_t*)0x7fff001fef2d = t250;
    *(uint8_t*)0x7fff001fef2c = t251;
    *(uint8_t*)0x7fff001fef2b = t252;
    *(uint8_t*)0x7fff001fef2a = t253;
    *(uint8_t*)0x7fff001fef29 = t254;
    *(uint64_t*)0x7fff001fef28 = v6143;

    // 0x1410ce150: mov qword ptr [r10 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x42;
    *(uint8_t*)0x7fff001fef36 = 0x87;
    *(uint8_t*)0x7fff001fef35 = 0x21;
    *(uint8_t*)0x7fff001fef34 = 0x64;
    *(uint8_t*)0x7fff001fef33 = 0xab;
    *(uint8_t*)0x7fff001fef32 = 0x55;
    *(uint8_t*)0x7fff001fef31 = 0x8f;
    *(uint64_t*)0x7fff001fef30 = v6210;

    // 0x1410ce157: mov qword ptr [r10 + 0xf8], r14
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v6264;

    // 0x1410ce166: movzx ecx, cl
    *(bytes<0>*)<sym> = t255;
    *(bytes<0>*)<sym> = t256;

    // 0x1410ce177: mov qword ptr [r10 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t257;
    *(uint8_t*)0x7fff001fef46 = t258;
    *(uint8_t*)0x7fff001fef45 = t259;
    *(uint8_t*)0x7fff001fef44 = t260;
    *(uint8_t*)0x7fff001fef43 = t261;
    *(uint8_t*)0x7fff001fef42 = t262;
    *(uint8_t*)0x7fff001fef41 = t263;
    *(uint64_t*)0x7fff001fef40 = v6414;

    // 0x1410ce1c6: mov qword ptr [r10 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t264;
    *(uint8_t*)0x7fff001fef96 = t265;
    *(uint8_t*)0x7fff001fef95 = t266;
    *(uint8_t*)0x7fff001fef94 = t267;
    *(uint8_t*)0x7fff001fef93 = t268;
    *(uint8_t*)0x7fff001fef92 = t269;
    *(uint8_t*)0x7fff001fef91 = t270;
    *(uint64_t*)0x7fff001fef90 = v6494;

    // 0x1410ce1f7: mov qword ptr [r10 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t271;
    *(uint8_t*)0x7fff001fefb6 = t272;
    *(uint8_t*)0x7fff001fefb5 = t273;
    *(uint8_t*)0x7fff001fefb4 = t274;
    *(uint8_t*)0x7fff001fefb3 = t275;
    *(uint8_t*)0x7fff001fefb2 = t276;
    *(uint8_t*)0x7fff001fefb1 = t277;
    *(uint64_t*)0x7fff001fefb0 = v6555;

    // 0x1410ce23b: mov qword ptr [r10 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x5e;
    *(uint8_t*)0x7fff001fefde = 0xc2;
    *(uint8_t*)0x7fff001fefdd = 0x72;
    *(uint8_t*)0x7fff001fefdc = 0x84;
    *(uint8_t*)0x7fff001fefdb = 0x47;
    *(uint8_t*)0x7fff001fefda = 0x3d;
    *(uint8_t*)0x7fff001fefd9 = 0xc4;
    *(uint64_t*)0x7fff001fefd8 = v6628;

    // 0x1403a100b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x10;
    *(uint64_t*)0x7fff001fee38 = 0x1403a1010;

    // 0x1403a1018: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x10;
    *(uint64_t*)0x7fff001feff8 = 0x1403a101c;

    // 0x42872164ab55a85b: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = 0xc4;
```
