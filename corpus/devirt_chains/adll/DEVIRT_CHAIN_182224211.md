# Devirtualized pseudocode — chain adll_182224211

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x182224211` |
| seed | `0xd0dd674d28fdd9e0` |
| insns_emulated | `897` |
| expected_insns | `806` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18005c69d)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18005c69d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 792 |
| raw mem_writes | 1130 |
| stmts after lifting | 1922 |
| constant-only writes before fold | 1314 |
| constant-only writes after fold  | 1314 |
| byte-stores coalesced | 110 |
| stmts killed by DCE | 611 |
| CSE duplicate RHS avoided | 15 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x8b49c41cd1dd4635
   rdx = 0x87c73df3bff9e500
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18005c69d
```

## CSE common sub-expressions

```
    t1 = (v2809 - v2794)
    t2 = (v3475 + v3456)
    t3 = (v3456 + v2049)
    t4 = (v3515 + v3324)
    t5 = (v3547 + v3324)
    t6 = (v3602 + v3583)
    t7 = (v3869 - v3636)
    t8 = (v4261 - v3651)
    t9 = (v4263 - v4279)
   t10 = (v4294 + v4286)
   t11 = (v4279 + v3651)
   t12 = (v5877 - v5889)
   t13 = (v5893 + v5901)
   t14 = (v5911 - v5889)
   t15 = (v5925 + v5889)
   t16 = (v5913 - v5945)
   t17 = (v5903 - v5945)
   t18 = (v5933 + v5945)
   t19 = (v5999 + v5997)
   t20 = (v6073 + v2794)
   t21 = (v6099 + v6101)
   t22 = (v6075 - v6069)
   t23 = (v6155 - v6069)
   t24 = (v6165 - v6069)
   t25 = (v6123 + v6137)
   t26 = (v6157 - v6183)
   t27 = (v6167 - v6183)
   t28 = (v6111 + v5867)
   t29 = (v6302 - v6298)
   t30 = (v6362 - v6360)
   t31 = (v6372 + v6360)
   t32 = (v6384 - v6376)
   t33 = (v6398 - v6376)
   t34 = concat(extract<63:8>(v6022), 0x1)
   t35 = concat(extract<63:8>(v6022), 0x0)
   t36 = (v6998 * v6996)
   t37 = (v7004 >> 0x20)
   t38 = (v7013 >> 0x3c)
   t39 = (v7006 >> (zext<64>(extract<7:0>(v7015)) & 0x3f))
   t40 = (v7022 ^ v7000)
   t41 = (v7029 * v6996)
   t42 = (v7036 ^ v6888)
   t43 = (v7047 * v7040)
   t44 = (v7053 ^ v7049)
   t45 = (v7040 * v7070)
   t46 = (v7076 ^ v7072)
   t47 = (v7095 * v6994)
   t48 = extract<127:64>((zext<?>(v7095) * 0x19af100))
   t49 = extract<63:0>(bvudiv(concat(v7098, v7097), 0x0))
   t50 = extract<63:0>(bvurem(concat(v7098, v7097), 0x0))
   t51 = extract<63:56>(v2056)
   t52 = extract<55:48>(v2056)
   t53 = extract<47:40>(v2056)
   t54 = extract<39:32>(v2056)
   t55 = extract<31:24>(v2056)
   t56 = extract<23:16>(v2056)
   t57 = extract<15:8>(v2056)
   t58 = extract<63:56>(v2055)
   t59 = extract<55:48>(v2055)
   t60 = extract<47:40>(v2055)
   t61 = extract<39:32>(v2055)
   t62 = extract<31:24>(v2055)
   t63 = extract<23:16>(v2055)
   t64 = extract<15:8>(v2055)
   t65 = extract<63:56>(v2049)
   t66 = extract<55:48>(v2049)
   t67 = extract<47:40>(v2049)
   t68 = extract<39:32>(v2049)
   t69 = extract<31:24>(v2049)
   t70 = extract<23:16>(v2049)
   t71 = extract<15:8>(v2049)
   t72 = extract<63:56>(v2053)
   t73 = extract<55:48>(v2053)
   t74 = extract<47:40>(v2053)
   t75 = extract<39:32>(v2053)
   t76 = extract<31:24>(v2053)
   t77 = extract<23:16>(v2053)
   t78 = extract<15:8>(v2053)
   t79 = extract<63:56>(v2054)
   t80 = extract<55:48>(v2054)
   t81 = extract<47:40>(v2054)
   t82 = extract<39:32>(v2054)
   t83 = extract<31:24>(v2054)
   t84 = extract<23:16>(v2054)
   t85 = extract<15:8>(v2054)
   t86 = extract<63:56>(v2050)
   t87 = extract<55:48>(v2050)
   t88 = extract<47:40>(v2050)
   t89 = extract<39:32>(v2050)
   t90 = extract<31:24>(v2050)
   t91 = extract<23:16>(v2050)
   t92 = extract<15:8>(v2050)
   t93 = extract<63:56>(v2059)
   t94 = extract<55:48>(v2059)
   t95 = extract<47:40>(v2059)
   t96 = extract<39:32>(v2059)
   t97 = extract<31:24>(v2059)
   t98 = extract<23:16>(v2059)
   t99 = extract<15:8>(v2059)
  t100 = extract<63:56>(v2058)
  t101 = extract<55:48>(v2058)
  t102 = extract<47:40>(v2058)
  t103 = extract<39:32>(v2058)
  t104 = extract<31:24>(v2058)
  t105 = extract<23:16>(v2058)
  t106 = extract<15:8>(v2058)
  t107 = extract<63:56>(v2057)
  t108 = extract<55:48>(v2057)
  t109 = extract<47:40>(v2057)
  t110 = extract<39:32>(v2057)
  t111 = extract<31:24>(v2057)
  t112 = extract<23:16>(v2057)
  t113 = extract<15:8>(v2057)
  t114 = extract<63:56>(v2048)
  t115 = extract<55:48>(v2048)
  t116 = extract<47:40>(v2048)
  t117 = extract<39:32>(v2048)
  t118 = extract<31:24>(v2048)
  t119 = extract<23:16>(v2048)
  t120 = extract<15:8>(v2048)
  t121 = extract<63:56>(v2051)
  t122 = extract<55:48>(v2051)
  t123 = extract<47:40>(v2051)
  t124 = extract<39:32>(v2051)
  t125 = extract<31:24>(v2051)
  t126 = extract<23:16>(v2051)
  t127 = extract<15:8>(v2051)
  t128 = extract<63:56>(v2794)
  t129 = extract<55:48>(v2794)
  t130 = extract<47:40>(v2794)
  t131 = extract<39:32>(v2794)
  t132 = extract<31:24>(v2794)
  t133 = extract<23:16>(v2794)
  t134 = extract<15:8>(v2794)
  t135 = extract<63:56>(v3477)
  t136 = extract<55:48>(v3477)
  t137 = extract<47:40>(v3477)
  t138 = extract<39:32>(v3477)
  t139 = extract<31:24>(v3477)
  t140 = extract<23:16>(v3477)
  t141 = extract<15:8>(v3477)
  t142 = extract<63:56>(v3496)
  t143 = extract<55:48>(v3496)
  t144 = extract<47:40>(v3496)
  t145 = extract<39:32>(v3496)
  t146 = extract<31:24>(v3496)
  t147 = extract<23:16>(v3496)
  t148 = extract<15:8>(v3496)
  t149 = extract<63:56>(v3528)
  t150 = extract<55:48>(v3528)
  t151 = extract<47:40>(v3528)
  t152 = extract<39:32>(v3528)
  t153 = extract<31:24>(v3528)
  t154 = extract<23:16>(v3528)
  t155 = extract<15:8>(v3528)
  t156 = extract<63:56>(v3549)
  t157 = extract<55:48>(v3549)
  t158 = extract<47:40>(v3549)
  t159 = extract<39:32>(v3549)
  t160 = extract<31:24>(v3549)
  t161 = extract<23:16>(v3549)
  t162 = extract<15:8>(v3549)
  t163 = extract<63:56>(v3604)
  t164 = extract<55:48>(v3604)
  t165 = extract<47:40>(v3604)
  t166 = extract<39:32>(v3604)
  t167 = extract<31:24>(v3604)
  t168 = extract<23:16>(v3604)
  t169 = extract<15:8>(v3604)
  t170 = extract<63:56>(v3638)
  t171 = extract<55:48>(v3638)
  t172 = extract<47:40>(v3638)
  t173 = extract<39:32>(v3638)
  t174 = extract<31:24>(v3638)
  t175 = extract<23:16>(v3638)
  t176 = extract<15:8>(v3638)
  t177 = extract<63:56>(v3653)
  t178 = extract<55:48>(v3653)
  t179 = extract<47:40>(v3653)
  t180 = extract<39:32>(v3653)
  t181 = extract<31:24>(v3653)
  t182 = extract<23:16>(v3653)
  t183 = extract<15:8>(v3653)
  t184 = extract<63:56>(v3666)
  t185 = extract<55:48>(v3666)
  t186 = extract<47:40>(v3666)
  t187 = extract<39:32>(v3666)
  t188 = extract<31:24>(v3666)
  t189 = extract<23:16>(v3666)
  t190 = extract<15:8>(v3666)
  t191 = extract<63:56>(v3636)
  t192 = extract<55:48>(v3636)
  t193 = extract<47:40>(v3636)
  t194 = extract<39:32>(v3636)
  t195 = extract<31:24>(v3636)
  t196 = extract<23:16>(v3636)
  t197 = extract<15:8>(v3636)
  t198 = extract<63:56>(v6290)
  t199 = extract<55:48>(v6290)
  t200 = extract<47:40>(v6290)
  t201 = extract<39:32>(v6290)
  t202 = extract<31:24>(v6290)
  t203 = extract<23:16>(v6290)
  t204 = extract<15:8>(v6290)
  t205 = extract<63:56>(v6022)
  t206 = extract<55:48>(v6022)
  t207 = extract<47:40>(v6022)
  t208 = extract<39:32>(v6022)
  t209 = extract<31:24>(v6022)
  t210 = extract<23:16>(v6022)
  t211 = extract<15:8>(v6022)
  t212 = extract<63:56>(v6175)
  t213 = extract<55:48>(v6175)
  t214 = extract<47:40>(v6175)
  t215 = extract<39:32>(v6175)
  t216 = extract<31:24>(v6175)
  t217 = extract<23:16>(v6175)
  t218 = extract<15:8>(v6175)
  t219 = extract<63:56>(v6436)
  t220 = extract<55:48>(v6436)
  t221 = extract<47:40>(v6436)
  t222 = extract<39:32>(v6436)
  t223 = extract<31:24>(v6436)
  t224 = extract<23:16>(v6436)
  t225 = extract<15:8>(v6436)
  t226 = extract<63:56>(v6924)
  t227 = extract<55:48>(v6924)
  t228 = extract<47:40>(v6924)
  t229 = extract<39:32>(v6924)
  t230 = extract<31:24>(v6924)
  t231 = extract<23:16>(v6924)
  t232 = extract<15:8>(v6924)
  t233 = extract<63:56>(v6914)
  t234 = extract<55:48>(v6914)
  t235 = extract<47:40>(v6914)
  t236 = extract<39:32>(v6914)
  t237 = extract<31:24>(v6914)
  t238 = extract<23:16>(v6914)
  t239 = extract<15:8>(v6914)
  t240 = extract<63:56>(v6880)
  t241 = extract<55:48>(v6880)
  t242 = extract<47:40>(v6880)
  t243 = extract<39:32>(v6880)
  t244 = extract<31:24>(v6880)
  t245 = extract<23:16>(v6880)
  t246 = extract<15:8>(v6880)
  t247 = (v6936 & v7055)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18221a0f4: pop rax
    rax = v2497;

    // 0x18221a122: pop rbx
    rbx = v2056;

    // 0x18221a123: pop rax
    rax = v2598;

    // 0x18005b956: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1822eea4a: mov rbp, rsp
    rbp = v2770;

    // 0x1822eea59: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x1822eea62: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1822eea6e: sub rdi, rax
    rdi = t1;

    // 0x1822eead8: mov r9, rsi
    r9 = v2792;

    // 0x1822eeae2: mov rcx, r9
    rcx = v2938;

    // 0x1822eeae9: mov rdx, r9
    rdx = v2938;

    // 0x1822eeb04: mov r9, rsi
    r9 = v2792;

    // 0x1822eeb0e: mov rcx, r9
    rcx = v2989;

    // 0x1822eeb15: mov r10, r9
    r10 = v2989;

    // 0x1822eeb40: mov r11, rsi
    r11 = v2792;

    // 0x1822eeb4e: mov rcx, r11
    rcx = v3067;

    // 0x1822eeb55: mov r9, r11
    r9 = v3067;

    // 0x1822eeb77: mov r11, rsi
    r11 = v2792;

    // 0x1822eeb81: mov rcx, r11
    rcx = v3136;

    // 0x1822eeb88: mov rbx, r11
    rbx = v3136;

    // 0x1822eebf3: mov rax, qword ptr [r12 + 0x148]
    rax = v2484;

    // 0x1822eebfb: mov rcx, rax
    rcx = v3269;

    // 0x1822eec1c: mov rdx, rcx
    rdx = v3284;

    // 0x1822eec48: or r10, rax
    r10 = v3369;

    // 0x1822eec52: imul r11, r10
    r11 = v3261;

    // 0x1822eec8f: mov rcx, qword ptr [r12 + 0xd8]
    rcx = v2059;

    // 0x1822eec97: add rcx, rax
    rcx = t2;

    // 0x1822eeca1: add rax, qword ptr [r12 + 0x30]
    rax = t3;

    // 0x1822eecad: mov rax, qword ptr [r12 + 0x68]
    rax = v2050;

    // 0x1822eecb6: add rax, rbx
    rax = t4;

    // 0x1822eecc0: mov rax, qword ptr [r12 + 0x118]
    rax = v2058;

    // 0x1822eecc8: add rax, rbx
    rax = t5;

    // 0x1822eecf1: mov rcx, qword ptr [r12 + 0x160]
    rcx = v2048;

    // 0x1822eecf9: add rcx, rax
    rcx = t6;

    // 0x1822eed03: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1822eed0b: mov rdx, qword ptr [r12 + 8]
    rdx = v2056;

    // 0x1822eed10: mov rax, qword ptr [r12 + 0x28]
    rax = v2055;

    // 0x1822eed1c: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2053;

    // 0x1822eed21: mov rax, qword ptr [r12 + 0x130]
    rax = v2057;

    // 0x1822eed30: mov rax, qword ptr [r12 + 0x168]
    rax = v2051;

    // 0x1822eed3f: mov rax, qword ptr [r12 + 0x188]
    rax = v2598;

    // 0x1822eed4b: mov r11, qword ptr [r12 + 0x190]
    r11 = v2652;

    // 0x1822eed53: mov rax, qword ptr [rbp - 0x50]
    rax = v2794;

    // 0x1822eed65: mov r9, r13
    r9 = v3696;

    // 0x1822eed77: mov r10, r9
    r10 = v3733;

    // 0x1822eed7e: or rdi, r10
    rdi = v3700;

    // 0x1822eed81: mov r10, r13
    r10 = v3696;

    // 0x1822eedad: or r9, rdi
    r9 = v3792;

    // 0x1822eedd1: mov rdi, rbx
    rdi = v3842;

    // 0x1822eeddf: mov rdi, rbx
    rdi = v3842;

    // 0x1822eede9: sub rdi, rdx
    rdi = t7;

    // 0x1822eee2c: mov r9, rbx
    r9 = v3842;

    // 0x1822eee2f: mov rax, rbx
    rax = v3842;

    // 0x1822eee46: add r10, rdi
    r10 = v3955;

    // 0x1822eeea2: imul rdi, r8
    rdi = v4068;

    // 0x1822eeec6: imul r9, qword ptr [rbp - 0x18]
    r9 = v4107;

    // 0x1822eeeeb: mov rdx, r11
    rdx = v3692;

    // 0x1822eeefb: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2836;

    // 0x1822eef03: add rdi, r10
    rdi = v4175;

    // 0x1822eef13: mov r9, qword ptr [rbp - 0x38]
    r9 = v3679;

    // 0x1822eef38: add r9, r10
    r9 = v4228;

    // 0x1822eef49: mov rdi, rax
    rdi = v3965;

    // 0x1822eef4c: sub rdi, rcx
    rdi = t8;

    // 0x1822eef4f: mov r9, r15
    r9 = v2902;

    // 0x1822eef63: sub rdi, rsi
    rdi = t9;

    // 0x1822eef70: add r10, rdi
    r10 = t10;

    // 0x1822eef77: mov rdi, qword ptr [r9 + rcx]
    rdi = v3916;

    // 0x1822eef82: add rsi, rcx
    rsi = t11;

    // 0x1822eef85: add rsi, r10
    rsi = v4321;

    // 0x1822eef95: mov r12, r14
    r12 = v2807;

    // 0x1822eefb5: mov r15, qword ptr [rbp - 0x48]
    r15 = v2792;

    // 0x1822eefb9: mov r9, r15
    r9 = v4376;

    // 0x1822eefc3: mov rcx, r9
    rcx = v4387;

    // 0x1822eefca: mov rdi, r9
    rdi = v4387;

    // 0x1822eeff3: mov r9, r15
    r9 = v4376;

    // 0x1822eeffd: mov rcx, r9
    rcx = v4442;

    // 0x1822ef004: mov rsi, r9
    rsi = v4442;

    // 0x1822ef022: mov r11, r15
    r11 = v4376;

    // 0x1822ef02c: mov rcx, r11
    rcx = v4500;

    // 0x1822ef033: mov r9, r11
    r9 = v4500;

    // 0x1822ef05e: mov r10, r15
    r10 = v4376;

    // 0x1822ef068: mov rcx, r10
    rcx = v4568;

    // 0x1822ef06f: mov r11, r10
    r11 = v4568;

    // 0x1822ef0a5: add rax, qword ptr [rbp - 0x58]
    rax = v3324;

    // 0x1822ef0c0: mov r10, r15
    r10 = v4376;

    // 0x1822ef0c3: mov rax, r15
    rax = v4376;

    // 0x1822ef0cd: mov rcx, r10
    rcx = v4696;

    // 0x1822ef0d4: mov r11, r10
    r11 = v4696;

    // 0x1822ef106: mov r9, rax
    r9 = v4687;

    // 0x1822ef110: mov rcx, r9
    rcx = v4773;

    // 0x1822ef117: mov r10, r9
    r10 = v4773;

    // 0x1822ef11e: shr r10, cl
    r10 = v4788;

    // 0x1822ef144: sub rcx, rdx
    rcx = v4842;

    // 0x1822ef147: imul rcx, qword ptr [rbp - 0x68]
    rcx = v4844;

    // 0x1822ef14c: add rcx, rdx
    rcx = v4852;

    // 0x1822ef164: add r14, rcx
    r14 = v4856;

    // 0x1822ef171: mov rdx, r13
    rdx = v3696;

    // 0x1822ef174: xor rdx, rdi
    rdx = v4894;

    // 0x1822ef17b: mov rcx, rdx
    rcx = v4905;

    // 0x1822ef182: mov rsi, rdx
    rsi = v4905;

    // 0x1822ef199: mov r10, r13
    r10 = v3696;

    // 0x1822ef19c: xor r10, r8
    r10 = v4941;

    // 0x1822ef1a3: mov rcx, r10
    rcx = v4952;

    // 0x1822ef1aa: mov rdx, r10
    rdx = v4952;

    // 0x1822ef1cc: mov r8, r13
    r8 = v3696;

    // 0x1822ef1cf: xor r8, rdi
    r8 = v5003;

    // 0x1822ef1d6: mov rcx, r8
    rcx = v5014;

    // 0x1822ef1dd: mov r10, r8
    r10 = v5014;

    // 0x1822ef20b: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2866;

    // 0x1822ef211: mov r10, r12
    r10 = v4346;

    // 0x1822ef232: imul r12, rax
    r12 = v5105;

    // 0x1822ef24d: mov rdi, r13
    rdi = v3696;

    // 0x1822ef250: xor rdi, rsi
    rdi = v5157;

    // 0x1822ef257: mov rcx, rdi
    rcx = v5168;

    // 0x1822ef25e: mov r8, rdi
    r8 = v5168;

    // 0x1822ef293: mov r9, rax
    r9 = v5241;

    // 0x1822ef2a4: xor r13, rsi
    r13 = v5261;

    // 0x1822ef2ab: mov rcx, r13
    rcx = v5270;

    // 0x1822ef2b2: mov rax, r13
    rax = v5270;

    // 0x1822ef2ea: mov rax, qword ptr [rbp - 0x38]
    rax = v3679;

    // 0x1822ef2ee: mov rdi, rax
    rdi = v5356;

    // 0x1822ef2f1: xor rdi, rsi
    rdi = v5354;

    // 0x1822ef2f8: mov rcx, rdi
    rcx = v5367;

    // 0x1822ef2ff: mov rdx, rdi
    rdx = v5367;

    // 0x1822ef313: mov r15, rax
    r15 = v5356;

    // 0x1822ef316: mov r13, rax
    r13 = v5356;

    // 0x1822ef319: xor r15, rbx
    r15 = v5396;

    // 0x1822ef320: mov rcx, r15
    rcx = v5409;

    // 0x1822ef327: mov r8, r15
    r8 = v5409;

    // 0x1822ef359: mov rsi, r13
    rsi = v5400;

    // 0x1822ef35c: xor rsi, rdx
    rsi = v5476;

    // 0x1822ef363: mov rcx, rsi
    rcx = v5487;

    // 0x1822ef36a: mov rbx, rsi
    rbx = v5487;

    // 0x1822ef392: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2836;

    // 0x1822ef398: lea rsi, [r12 + r11]
    rsi = v5126;

    // 0x1822ef3ca: mov r9, r13
    r9 = v5400;

    // 0x1822ef3cd: xor r13, rax
    r13 = v5611;

    // 0x1822ef3d4: mov rcx, r13
    rcx = v5622;

    // 0x1822ef3db: mov r15, r13
    r15 = v5622;

    // 0x1822ef402: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4633;

    // 0x1822ef40d: mov r13, rdx
    r13 = v5692;

    // 0x1822ef41a: xor r9, r15
    r9 = v5696;

    // 0x1822ef421: mov rcx, r9
    rcx = v5705;

    // 0x1822ef428: mov rax, r9
    rax = v5705;

    // 0x1822ef448: sub rax, r11
    rax = v5769;

    // 0x1822ef44b: sub rax, rdi
    rax = v5777;

    // 0x1822ef45f: add rsi, rdi
    rsi = v5803;

    // 0x1822ef473: mov rcx, r13
    rcx = v5736;

    // 0x1822ef47a: add rax, rdx
    rax = v5821;

    // 0x1822ef492: mov rax, qword ptr [rbp - 0xd8]
    rax = v3435;

    // 0x1822ef49d: mov r9, qword ptr [rbp - 0xe8]
    r9 = v3382;

    // 0x1822ef4a4: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3477;

    // 0x1822ef4ab: imul rdx, r9
    rdx = v5887;

    // 0x1822ef4af: sub rax, rdx
    rax = t12;

    // 0x1822ef4bc: add rax, rsi
    rax = t13;

    // 0x1822ef4bf: mov r8, qword ptr [rbp - 0xe0]
    r8 = v3496;

    // 0x1822ef4c6: sub r8, rdx
    r8 = t14;

    // 0x1822ef4c9: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v3269;

    // 0x1822ef4d0: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v3417;

    // 0x1822ef4da: add rsi, rdx
    rsi = t15;

    // 0x1822ef4dd: mov rdx, rax
    rdx = v5903;

    // 0x1822ef4e0: mov r14, qword ptr [rbp - 0x90]
    r14 = v5113;

    // 0x1822ef4e7: imul rdx, r14
    rdx = v5941;

    // 0x1822ef4eb: sub r8, rdx
    r8 = t16;

    // 0x1822ef4ee: sub rax, rdx
    rax = t17;

    // 0x1822ef4f1: add rsi, rdx
    rsi = t18;

    // 0x1822ef4f4: mov rdx, r8
    rdx = v5949;

    // 0x1822ef4f7: mov r13, qword ptr [rbp - 0x80]
    r13 = v5241;

    // 0x1822ef4ff: sub rax, rdx
    rax = v5957;

    // 0x1822ef502: add rsi, rdx
    rsi = v5965;

    // 0x1822ef505: mov rdx, rsi
    rdx = v5989;

    // 0x1822ef512: add rsi, rdx
    rsi = t19;

    // 0x1822ef515: mov rdx, rcx
    rdx = v5833;

    // 0x1822ef518: or rdx, qword ptr [rbp - 0x18]
    rdx = v5578;

    // 0x1822ef520: add rsi, rax
    rsi = v6001;

    // 0x1822ef523: mov r8, qword ptr [rbp - 0x110]
    r8 = v3294;

    // 0x1822ef52d: mov rax, rdi
    rax = v6032;

    // 0x1822ef54e: imul r8, r9
    r8 = v6061;

    // 0x1822ef552: mov r11, qword ptr [rbp - 0x58]
    r11 = v3324;

    // 0x1822ef556: add r11, qword ptr [rbp - 0x50]
    r11 = t20;

    // 0x1822ef55a: mov rdi, rdx
    rdi = v6011;

    // 0x1822ef55d: or rdi, r14
    rdi = v5943;

    // 0x1822ef560: or rdi, r13
    rdi = v6085;

    // 0x1822ef563: mov r15, qword ptr [rbp - 0xb8]
    r15 = v3636;

    // 0x1822ef56a: mov rbx, qword ptr [rbp - 0x108]
    rbx = v3583;

    // 0x1822ef571: add r15, rbx
    r15 = t21;

    // 0x1822ef574: imul r15, rdi
    r15 = v6103;

    // 0x1822ef578: sub r11, r8
    r11 = t22;

    // 0x1822ef57b: imul r11, rdi
    r11 = v6115;

    // 0x1822ef58f: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4648;

    // 0x1822ef596: mov rax, qword ptr [rbp - 0x120]
    rax = v3528;

    // 0x1822ef59d: sub rax, r8
    rax = t23;

    // 0x1822ef5a0: mov rdi, qword ptr [rbp - 0x128]
    rdi = v3549;

    // 0x1822ef5a7: sub rdi, r8
    rdi = t24;

    // 0x1822ef5aa: add r11, r9
    r11 = t25;

    // 0x1822ef5ad: imul rcx, r14
    rcx = v6147;

    // 0x1822ef5b1: sub rax, rcx
    rax = t26;

    // 0x1822ef5b4: sub rdi, rcx
    rdi = t27;

    // 0x1822ef5be: sub rdi, rax
    rdi = v6195;

    // 0x1822ef5c1: add rcx, rax
    rcx = v6211;

    // 0x1822ef5c8: add rcx, rdi
    rcx = v6231;

    // 0x1822ef5cf: mov rax, qword ptr [rbp - 0xc8]
    rax = v3999;

    // 0x1822ef5f1: add r10, rbx
    r10 = v6101;

    // 0x1822ef5f4: add r15, r12
    r15 = t28;

    // 0x1822ef5f7: imul r8, r14
    r8 = v6274;

    // 0x1822ef5fb: mov rdi, qword ptr [rbp - 0x148]
    rdi = v3604;

    // 0x1822ef602: sub rdi, r8
    rdi = t29;

    // 0x1822ef60f: sub r10, rdi
    r10 = v6312;

    // 0x1822ef612: add r8, rdi
    r8 = v6320;

    // 0x1822ef619: add r8, r10
    r8 = v6340;

    // 0x1822ef61c: mov rax, qword ptr [rbp - 0x150]
    rax = v3653;

    // 0x1822ef623: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4308;

    // 0x1822ef62a: sub rcx, rax
    rcx = t30;

    // 0x1822ef62d: imul rcx, r14
    rcx = v6364;

    // 0x1822ef631: add rcx, rax
    rcx = t31;

    // 0x1822ef634: mov rdi, qword ptr [rbp - 0x158]
    rdi = v3666;

    // 0x1822ef63b: sub rdi, rcx
    rdi = t32;

    // 0x1822ef642: mov rax, qword ptr [rbp - 0x160]
    rax = v3638;

    // 0x1822ef649: sub rax, rcx
    rax = t33;

    // 0x1822ef64c: add rcx, rdi
    rcx = v6376;

    // 0x1822ef64f: sub rax, rdi
    rax = v6400;

    // 0x1822ef656: add rax, rcx
    rax = v6408;

    // 0x1822ef659: mov r9, rax
    r9 = v6428;

    // 0x1822ef65c: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3679;

    // 0x1822ef674: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4346;

    // 0x1822ef683: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v5217;

    // 0x1822ef68e: mov r12, qword ptr [rbp - 0x98]
    r12 = v2673;

    // 0x1822ef695: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5846;

    // 0x1822ef6ac: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6235;

    // 0x1822ef6c5: setne sil
    rsi = t34;

    // 0x1822ef6c9: or sil, dil
    rsi = t34;

    // 0x1822ef6cc: and sil, bl
    rsi = t35;

    // 0x1822ef6d3: or rsi, rdx
    rsi = v6011;

    // 0x1822ef6da: add rsi, qword ptr [rbp - 0x130]
    rsi = v3916;

    // 0x1822ef710: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4802;

    // 0x1822ef733: add rdx, rsi
    rdx = v6656;

    // 0x1822ef736: imul rdx, qword ptr [rbp - 0x68]
    rdx = v6658;

    // 0x1822ef750: sub rsi, rdi
    rsi = v6670;

    // 0x1822ef760: imul r8, r14
    r8 = v6702;

    // 0x1822ef778: sub rsi, r9
    rsi = v6714;

    // 0x1822ef78d: sub rsi, r10
    rsi = v6736;

    // 0x1822ef7a2: add rax, qword ptr [rbp - 0x100]
    rax = v3692;

    // 0x1822ef7ac: add rax, rdi
    rax = v6788;

    // 0x1822ef7b2: add rax, r9
    rax = v6804;

    // 0x1822ef7b5: add rax, r10
    rax = v6812;

    // 0x1822ef7b8: add rax, r11
    rax = v6820;

    // 0x1822ef7d3: pop rbp
    rbp = v2057;

    // 0x182221d79: mov rsp, r12
    rsp = v6482;

    // 0x18221a20d: mov rbx, qword ptr [rsp + 0x10]
    rbx = v6290;

    // 0x18221a212: mov r12, qword ptr [rsp + 0x18]
    r12 = 0x600000000400;

    // 0x18221a217: movups xmm7, xmmword ptr [rsp + 0x20]
    zmm7 = 0x0;

    // 0x18221a21c: mov r15, qword ptr [rsp + 0x30]
    r15 = v2055;

    // 0x18221a221: mov rdx, qword ptr [rsp + 0x38]
    rdx = v6022;

    // 0x18221a226: mov r13, qword ptr [rsp + 0x40]
    r13 = v2053;

    // 0x18221a22b: movups xmm0, xmmword ptr [rsp + 0x48]
    zmm0 = 0x0;

    // 0x18221a230: mov r14, qword ptr [rsp + 0x58]
    r14 = v6175;

    // 0x18221a235: movups xmm14, xmmword ptr [rsp + 0x60]
    zmm14 = 0x0;

    // 0x18221a23b: mov r8, qword ptr [rsp + 0x70]
    r8 = v6530;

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
    rcx = v6352;

    // 0x18221a2d4: mov r9, qword ptr [rsp + 0x170]
    r9 = v6436;

    // 0x18221a2dc: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x18221a2e4: mov rax, qword ptr [rsp + 0x190]
    rax = v6594;

    // 0x18005c624: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18005c625: mov r10, rcx
    r10 = v6934;

    // 0x18005c632: mov rsi, rdx
    rsi = v6888;

    // 0x18005c635: imul rsi, r11
    rsi = t36;

    // 0x18005c639: mov rax, rsi
    rax = v7000;

    // 0x18005c63c: shr rax, 0x20
    rax = t37;

    // 0x18005c640: mov rcx, rsi
    rcx = v7000;

    // 0x18005c643: shr rcx, 0x3c
    rcx = t38;

    // 0x18005c647: shr rax, cl
    rax = t39;

    // 0x18005c64a: xor rax, rsi
    rax = t40;

    // 0x18005c64d: imul rax, r11
    rax = t41;

    // 0x18005c651: xor rax, rdx
    rax = t42;

    // 0x18005c65e: imul rdx, rax
    rdx = t43;

    // 0x18005c66c: xor rcx, rdx
    rcx = t44;

    // 0x18005c67e: imul rax, rdx
    rax = t45;

    // 0x18005c68c: xor rsi, rax
    rsi = t46;

    // 0x18005c68f: mov r11, rcx
    r11 = v7055;

    // 0x18005c697: mov rax, r11
    rax = v7085;

    // 0x18005c69a: mul r10
    rax = t47;
    rdx = t48;

    // 0x18005c69d: div r8
    rax = t49;
    rdx = t50;

    // 0x18221a000: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fee4f = t51;
    *(uint8_t*)0x7fff001fee4e = t52;
    *(uint8_t*)0x7fff001fee4d = t53;
    *(uint8_t*)0x7fff001fee4c = t54;
    *(uint8_t*)0x7fff001fee4b = t55;
    *(uint8_t*)0x7fff001fee4a = t56;
    *(uint8_t*)0x7fff001fee49 = t57;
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
    *(uint8_t*)0x7fff001fee6f = t58;
    *(uint8_t*)0x7fff001fee6e = t59;
    *(uint8_t*)0x7fff001fee6d = t60;
    *(uint8_t*)0x7fff001fee6c = t61;
    *(uint8_t*)0x7fff001fee6b = t62;
    *(uint8_t*)0x7fff001fee6a = t63;
    *(uint8_t*)0x7fff001fee69 = t64;
    *(uint64_t*)0x7fff001fee68 = v2055;

    // 0x18221a014: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fee77 = t65;
    *(uint8_t*)0x7fff001fee76 = t66;
    *(uint8_t*)0x7fff001fee75 = t67;
    *(uint8_t*)0x7fff001fee74 = t68;
    *(uint8_t*)0x7fff001fee73 = t69;
    *(uint8_t*)0x7fff001fee72 = t70;
    *(uint8_t*)0x7fff001fee71 = t71;
    *(uint64_t*)0x7fff001fee70 = v2049;

    // 0x18221a019: mov qword ptr [rsp + 0x40], r13
    *(uint8_t*)0x7fff001fee7f = t72;
    *(uint8_t*)0x7fff001fee7e = t73;
    *(uint8_t*)0x7fff001fee7d = t74;
    *(uint8_t*)0x7fff001fee7c = t75;
    *(uint8_t*)0x7fff001fee7b = t76;
    *(uint8_t*)0x7fff001fee7a = t77;
    *(uint8_t*)0x7fff001fee79 = t78;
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
    *(uint8_t*)0x7fff001fee97 = t79;
    *(uint8_t*)0x7fff001fee96 = t80;
    *(uint8_t*)0x7fff001fee95 = t81;
    *(uint8_t*)0x7fff001fee94 = t82;
    *(uint8_t*)0x7fff001fee93 = t83;
    *(uint8_t*)0x7fff001fee92 = t84;
    *(uint8_t*)0x7fff001fee91 = t85;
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
    *(uint8_t*)0x7fff001feeaf = t86;
    *(uint8_t*)0x7fff001feeae = t87;
    *(uint8_t*)0x7fff001feead = t88;
    *(uint8_t*)0x7fff001feeac = t89;
    *(uint8_t*)0x7fff001feeab = t90;
    *(uint8_t*)0x7fff001feeaa = t91;
    *(uint8_t*)0x7fff001feea9 = t92;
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
    *(uint8_t*)0x7fff001fef1f = t93;
    *(uint8_t*)0x7fff001fef1e = t94;
    *(uint8_t*)0x7fff001fef1d = t95;
    *(uint8_t*)0x7fff001fef1c = t96;
    *(uint8_t*)0x7fff001fef1b = t97;
    *(uint8_t*)0x7fff001fef1a = t98;
    *(uint8_t*)0x7fff001fef19 = t99;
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
    *(uint8_t*)0x7fff001fef5f = t100;
    *(uint8_t*)0x7fff001fef5e = t101;
    *(uint8_t*)0x7fff001fef5d = t102;
    *(uint8_t*)0x7fff001fef5c = t103;
    *(uint8_t*)0x7fff001fef5b = t104;
    *(uint8_t*)0x7fff001fef5a = t105;
    *(uint8_t*)0x7fff001fef59 = t106;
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
    *(uint8_t*)0x7fff001fef77 = t107;
    *(uint8_t*)0x7fff001fef76 = t108;
    *(uint8_t*)0x7fff001fef75 = t109;
    *(uint8_t*)0x7fff001fef74 = t110;
    *(uint8_t*)0x7fff001fef73 = t111;
    *(uint8_t*)0x7fff001fef72 = t112;
    *(uint8_t*)0x7fff001fef71 = t113;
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
    *(uint8_t*)0x7fff001fefa7 = t114;
    *(uint8_t*)0x7fff001fefa6 = t115;
    *(uint8_t*)0x7fff001fefa5 = t116;
    *(uint8_t*)0x7fff001fefa4 = t117;
    *(uint8_t*)0x7fff001fefa3 = t118;
    *(uint8_t*)0x7fff001fefa2 = t119;
    *(uint8_t*)0x7fff001fefa1 = t120;
    *(uint64_t*)0x7fff001fefa0 = v2048;

    // 0x18221a0d9: mov qword ptr [rsp + 0x170], r9
    *(uint8_t*)0x7fff001fefaf = t121;
    *(uint8_t*)0x7fff001fefae = t122;
    *(uint8_t*)0x7fff001fefad = t123;
    *(uint8_t*)0x7fff001fefac = t124;
    *(uint8_t*)0x7fff001fefab = t125;
    *(uint8_t*)0x7fff001fefaa = t126;
    *(uint8_t*)0x7fff001fefa9 = t127;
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
    *(uint8_t*)0x7fff001fee27 = t51;
    *(uint8_t*)0x7fff001fee26 = t52;
    *(uint8_t*)0x7fff001fee25 = t53;
    *(uint8_t*)0x7fff001fee24 = t54;
    *(uint8_t*)0x7fff001fee23 = t55;
    *(uint8_t*)0x7fff001fee22 = t56;
    *(uint8_t*)0x7fff001fee21 = t57;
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

    // 0x182224228: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18005b967: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18005b978: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1822eea49: push rbp
    *(uint8_t*)0x7fff001fee37 = t107;
    *(uint8_t*)0x7fff001fee36 = t108;
    *(uint8_t*)0x7fff001fee35 = t109;
    *(uint8_t*)0x7fff001fee34 = t110;
    *(uint8_t*)0x7fff001fee33 = t111;
    *(uint8_t*)0x7fff001fee32 = t112;
    *(uint8_t*)0x7fff001fee31 = t113;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1822eea5e: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t128;
    *(uint8_t*)0x7fff001fede6 = t129;
    *(uint8_t*)0x7fff001fede5 = t130;
    *(uint8_t*)0x7fff001fede4 = t131;
    *(uint8_t*)0x7fff001fede3 = t132;
    *(uint8_t*)0x7fff001fede2 = t133;
    *(uint8_t*)0x7fff001fede1 = t134;
    *(uint64_t*)0x7fff001fede0 = v2794;

    // 0x1822eea7d: cmp r14, rax
    *(bytes<0>*)<sym> = 0xfb68b525516a5aac;

    // 0x1822eea83: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2836;

    // 0x1822eea93: cmp r14, rax
    *(bytes<0>*)<sym> = 0x1afd1cc7e0232bda;

    // 0x1822eea99: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2866;

    // 0x1822eeaa7: cmp r14, rax
    *(bytes<0>*)<sym> = 0x1afd1cc7e0232bd9;

    // 0x1822eeaad: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1822eeac7: cmp r14, rax
    *(bytes<0>*)<sym> = 0x673b68a2339cf4b2;

    // 0x1822eeb43: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x60;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x4;
    *(uint64_t*)0x7fff001fede8 = v2792;

    // 0x1822eeb69: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2974;

    // 0x1822eebfe: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xf0;
    *(uint64_t*)0x7fff001fed38 = v3269;

    // 0x1822eec15: mov qword ptr [rbp - 0x110], rbx
    *(uint8_t*)0x7fff001fed27 = 0xd;
    *(uint8_t*)0x7fff001fed26 = 0xde;
    *(uint8_t*)0x7fff001fed25 = 0xf;
    *(uint8_t*)0x7fff001fed24 = 0xb7;
    *(uint8_t*)0x7fff001fed23 = 0xcb;
    *(uint8_t*)0x7fff001fed22 = 0x75;
    *(uint8_t*)0x7fff001fed21 = 0xe9;
    *(uint64_t*)0x7fff001fed20 = v3294;

    // 0x1822eec32: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3332;

    // 0x1822eec39: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = 0xa6;
    *(uint8_t*)0x7fff001fecfe = 0xc7;
    *(uint8_t*)0x7fff001fecfd = 0xe9;
    *(uint8_t*)0x7fff001fecfc = 0x17;
    *(uint8_t*)0x7fff001fecfb = 0x9a;
    *(uint8_t*)0x7fff001fecfa = 0xa9;
    *(uint8_t*)0x7fff001fecf9 = 0xd2;
    *(uint64_t*)0x7fff001fecf8 = v3350;

    // 0x1822eec44: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3369;

    // 0x1822eec4b: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3382;

    // 0x1822eec56: mov qword ptr [rbp - 0x140], r11
    *(uint8_t*)0x7fff001fecf7 = 0x43;
    *(uint8_t*)0x7fff001fecf6 = 0x18;
    *(uint8_t*)0x7fff001fecf5 = 0x95;
    *(uint8_t*)0x7fff001fecf4 = 0x16;
    *(uint8_t*)0x7fff001fecf3 = 0xe;
    *(uint8_t*)0x7fff001fecf2 = 0x8c;
    *(uint8_t*)0x7fff001fecf1 = 0x21;
    *(uint64_t*)0x7fff001fecf0 = v3400;

    // 0x1822eec6a: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0xab;
    *(uint8_t*)0x7fff001fed46 = 0xf4;
    *(uint8_t*)0x7fff001fed45 = 0xa1;
    *(uint8_t*)0x7fff001fed44 = 0xf1;
    *(uint8_t*)0x7fff001fed43 = 0x72;
    *(uint8_t*)0x7fff001fed42 = 0xf1;
    *(uint8_t*)0x7fff001fed41 = 0xf9;
    *(uint64_t*)0x7fff001fed40 = v3417;

    // 0x1822eec74: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x54;
    *(uint8_t*)0x7fff001fed5e = 0xa;
    *(uint8_t*)0x7fff001fed5d = 0xde;
    *(uint8_t*)0x7fff001fed5c = 0xf;
    *(uint8_t*)0x7fff001fed5b = 0x8c;
    *(uint8_t*)0x7fff001fed5a = 0xee;
    *(uint8_t*)0x7fff001fed59 = 0x16;
    *(uint64_t*)0x7fff001fed58 = v3435;

    // 0x1822eec88: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v2673;

    // 0x1822eec9a: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t135;
    *(uint8_t*)0x7fff001fed66 = t136;
    *(uint8_t*)0x7fff001fed65 = t137;
    *(uint8_t*)0x7fff001fed64 = t138;
    *(uint8_t*)0x7fff001fed63 = t139;
    *(uint8_t*)0x7fff001fed62 = t140;
    *(uint8_t*)0x7fff001fed61 = t141;
    *(uint64_t*)0x7fff001fed60 = v3477;

    // 0x1822eeca6: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t142;
    *(uint8_t*)0x7fff001fed56 = t143;
    *(uint8_t*)0x7fff001fed55 = t144;
    *(uint8_t*)0x7fff001fed54 = t145;
    *(uint8_t*)0x7fff001fed53 = t146;
    *(uint8_t*)0x7fff001fed52 = t147;
    *(uint8_t*)0x7fff001fed51 = t148;
    *(uint64_t*)0x7fff001fed50 = v3496;

    // 0x1822eecb2: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = 0x72;
    *(uint8_t*)0x7fff001fedde = 0x94;
    *(uint8_t*)0x7fff001feddd = 0x8c;
    *(uint8_t*)0x7fff001feddc = 0x74;
    *(uint8_t*)0x7fff001feddb = 0x5d;
    *(uint8_t*)0x7fff001fedda = 0x46;
    *(uint8_t*)0x7fff001fedd9 = 0x55;
    *(uint64_t*)0x7fff001fedd8 = v3324;

    // 0x1822eecb9: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t149;
    *(uint8_t*)0x7fff001fed16 = t150;
    *(uint8_t*)0x7fff001fed15 = t151;
    *(uint8_t*)0x7fff001fed14 = t152;
    *(uint8_t*)0x7fff001fed13 = t153;
    *(uint8_t*)0x7fff001fed12 = t154;
    *(uint8_t*)0x7fff001fed11 = t155;
    *(uint64_t*)0x7fff001fed10 = v3528;

    // 0x1822eeccb: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t156;
    *(uint8_t*)0x7fff001fed0e = t157;
    *(uint8_t*)0x7fff001fed0d = t158;
    *(uint8_t*)0x7fff001fed0c = t159;
    *(uint8_t*)0x7fff001fed0b = t160;
    *(uint8_t*)0x7fff001fed0a = t161;
    *(uint8_t*)0x7fff001fed09 = t162;
    *(uint64_t*)0x7fff001fed08 = v3549;

    // 0x1822eecd6: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0xe9;
    *(uint8_t*)0x7fff001fed76 = 0xe0;
    *(uint8_t*)0x7fff001fed75 = 0x7e;
    *(uint8_t*)0x7fff001fed74 = 0x2d;
    *(uint8_t*)0x7fff001fed73 = 0xa9;
    *(uint8_t*)0x7fff001fed72 = 0x35;
    *(uint8_t*)0x7fff001fed71 = 0xf3;
    *(uint64_t*)0x7fff001fed70 = v3568;

    // 0x1822eecea: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x41;
    *(uint8_t*)0x7fff001fed2e = 0x89;
    *(uint8_t*)0x7fff001fed2d = 0xfc;
    *(uint8_t*)0x7fff001fed2c = 0x56;
    *(uint8_t*)0x7fff001fed2b = 0xcf;
    *(uint8_t*)0x7fff001fed2a = 0xea;
    *(uint8_t*)0x7fff001fed29 = 0x30;
    *(uint64_t*)0x7fff001fed28 = v3583;

    // 0x1822eecfc: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t163;
    *(uint8_t*)0x7fff001fecee = t164;
    *(uint8_t*)0x7fff001feced = t165;
    *(uint8_t*)0x7fff001fecec = t166;
    *(uint8_t*)0x7fff001feceb = t167;
    *(uint8_t*)0x7fff001fecea = t168;
    *(uint8_t*)0x7fff001fece9 = t169;
    *(uint64_t*)0x7fff001fece8 = v3604;

    // 0x1822eed07: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x89;
    *(uint8_t*)0x7fff001fedd6 = 0x9c;
    *(uint8_t*)0x7fff001fedd5 = 0xbe;
    *(uint8_t*)0x7fff001fedd4 = 0x27;
    *(uint8_t*)0x7fff001fedd3 = 0x86;
    *(uint8_t*)0x7fff001fedd2 = 0xa8;
    *(uint8_t*)0x7fff001fedd1 = 0xd8;
    *(uint64_t*)0x7fff001fedd0 = v3623;

    // 0x1822eed15: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t170;
    *(uint8_t*)0x7fff001fecd6 = t171;
    *(uint8_t*)0x7fff001fecd5 = t172;
    *(uint8_t*)0x7fff001fecd4 = t173;
    *(uint8_t*)0x7fff001fecd3 = t174;
    *(uint8_t*)0x7fff001fecd2 = t175;
    *(uint8_t*)0x7fff001fecd1 = t176;
    *(uint64_t*)0x7fff001fecd0 = v3638;

    // 0x1822eed29: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t177;
    *(uint8_t*)0x7fff001fece6 = t178;
    *(uint8_t*)0x7fff001fece5 = t179;
    *(uint8_t*)0x7fff001fece4 = t180;
    *(uint8_t*)0x7fff001fece3 = t181;
    *(uint8_t*)0x7fff001fece2 = t182;
    *(uint8_t*)0x7fff001fece1 = t183;
    *(uint64_t*)0x7fff001fece0 = v3653;

    // 0x1822eed38: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t184;
    *(uint8_t*)0x7fff001fecde = t185;
    *(uint8_t*)0x7fff001fecdd = t186;
    *(uint8_t*)0x7fff001fecdc = t187;
    *(uint8_t*)0x7fff001fecdb = t188;
    *(uint8_t*)0x7fff001fecda = t189;
    *(uint8_t*)0x7fff001fecd9 = t190;
    *(uint64_t*)0x7fff001fecd8 = v3666;

    // 0x1822eed47: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3679;

    // 0x1822eed6e: cmp edi, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1822eed88: test r9d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1822eeddb: mov qword ptr [rdi + r9], r10
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x82;
    *(uint8_t*)0x1a = 0x1d;
    *(uint8_t*)0x19 = 0x36;
    *(uint64_t*)0x18 = v3834;

    // 0x1822eede2: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t191;
    *(uint8_t*)0x7fff001fed7e = t192;
    *(uint8_t*)0x7fff001fed7d = t193;
    *(uint8_t*)0x7fff001fed7c = t194;
    *(uint8_t*)0x7fff001fed7b = t195;
    *(uint8_t*)0x7fff001fed7a = t196;
    *(uint8_t*)0x7fff001fed79 = t197;
    *(uint64_t*)0x7fff001fed78 = v3636;

    // 0x1822eedfd: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = 0x98;
    *(uint8_t*)0x7fff001fed1e = 0x24;
    *(uint8_t*)0x7fff001fed1d = 0x65;
    *(uint8_t*)0x7fff001fed1c = 0x94;
    *(uint8_t*)0x7fff001fed1b = 0x2c;
    *(uint8_t*)0x7fff001fed1a = 0x7f;
    *(uint8_t*)0x7fff001fed19 = 0x6a;
    *(uint64_t*)0x7fff001fed18 = v3896;

    // 0x1822eee11: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = 0x37;
    *(uint8_t*)0x7fff001fed06 = 0xb5;
    *(uint8_t*)0x7fff001fed05 = 0x46;
    *(uint8_t*)0x7fff001fed04 = 0x7e;
    *(uint8_t*)0x7fff001fed03 = 0x49;
    *(uint8_t*)0x7fff001fed02 = 0xda;
    *(uint8_t*)0x7fff001fed01 = 0x5d;
    *(uint64_t*)0x7fff001fed00 = v3916;

    // 0x1822eee18: mov qword ptr [rdi + rdx], r9
    *(uint8_t*)0x7 = 0x37;
    *(uint8_t*)0x6 = 0xb5;
    *(uint8_t*)0x5 = 0x46;
    *(uint8_t*)0x4 = 0x7e;
    *(uint8_t*)0x3 = 0x49;
    *(uint8_t*)0x2 = 0xda;
    *(uint8_t*)0x1 = 0x5d;
    *(uint64_t*)0x0 = v3916;

    // 0x1822eee56: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0xcc;
    *(uint8_t*)0x7fff001fed6e = 0x48;
    *(uint8_t*)0x7fff001fed6d = 0x85;
    *(uint8_t*)0x7fff001fed6c = 0xb9;
    *(uint8_t*)0x7fff001fed6b = 0x32;
    *(uint8_t*)0x7fff001fed6a = 0x2f;
    *(uint8_t*)0x7fff001fed69 = 0x4a;
    *(uint64_t*)0x7fff001fed68 = v3999;

    // 0x1822eee74: mov qword ptr [r9 + r10], rdi
    *(uint8_t*)0x1821d3637 = 0x0;
    *(uint8_t*)0x1821d3636 = 0x0;
    *(uint8_t*)0x1821d3635 = 0x0;
    *(uint8_t*)0x1821d3634 = 0x0;
    *(uint8_t*)0x1821d3633 = 0x1;
    *(uint8_t*)0x1821d3632 = 0x9a;
    *(uint8_t*)0x1821d3631 = 0xf1;
    *(uint64_t*)0x1821d3630 = v4019;

    // 0x1822eeeee: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x7f;
    *(uint8_t*)0x7fff001fed32 = 0xff;
    *(uint8_t*)0x7fff001fed31 = 0xbd;
    *(uint64_t*)0x7fff001fed30 = v3692;

    // 0x1822eef45: mov qword ptr [rsi + rdi], r9
    *(uint8_t*)0x1821d363f = 0x0;
    *(uint8_t*)0x1821d363e = 0x0;
    *(uint8_t*)0x1821d363d = 0x0;
    *(uint8_t*)0x1821d363c = 0x0;
    *(uint8_t*)0x1821d363b = 0xd;
    *(uint8_t*)0x1821d363a = 0xda;
    *(uint8_t*)0x1821d3639 = 0x28;
    *(uint64_t*)0x1821d3638 = v4240;

    // 0x1822eef7b: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x37;
    *(uint8_t*)0x7fff001fed86 = 0xb5;
    *(uint8_t*)0x7fff001fed85 = 0x46;
    *(uint8_t*)0x7fff001fed84 = 0x7e;
    *(uint8_t*)0x7fff001fed83 = 0x49;
    *(uint8_t*)0x7fff001fed82 = 0xda;
    *(uint8_t*)0x7fff001fed81 = 0x5d;
    *(uint64_t*)0x7fff001fed80 = v4308;

    // 0x1822ef0a1: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v4633;

    // 0x1822ef0a9: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4648;

    // 0x1822ef0f5: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x219572e5dd43167c;

    // 0x1822ef124: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4802;

    // 0x1822ef214: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0xb1;
    *(uint8_t*)0x7fff001fedf6 = 0xa7;
    *(uint8_t*)0x7fff001fedf5 = 0xf9;
    *(uint8_t*)0x7fff001fedf4 = 0x4b;
    *(uint8_t*)0x7fff001fedf3 = 0x18;
    *(uint8_t*)0x7fff001fedf2 = 0xb1;
    *(uint8_t*)0x7fff001fedf1 = 0xc4;
    *(uint64_t*)0x7fff001fedf0 = v4346;

    // 0x1822ef22b: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5113;

    // 0x1822ef239: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x5d;
    *(uint8_t*)0x7fff001fee0e = 0xdf;
    *(uint8_t*)0x7fff001fee0d = 0x75;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint8_t*)0x7fff001fee0b = 0x6f;
    *(uint8_t*)0x7fff001fee0a = 0xfe;
    *(uint8_t*)0x7fff001fee09 = 0xfe;
    *(uint64_t*)0x7fff001fee08 = v5130;

    // 0x1822ef27f: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x2e;
    *(uint8_t*)0x7fff001fed96 = 0x2e;
    *(uint8_t*)0x7fff001fed95 = 0x81;
    *(uint8_t*)0x7fff001fed94 = 0x21;
    *(uint8_t*)0x7fff001fed93 = 0x5e;
    *(uint8_t*)0x7fff001fed92 = 0x3a;
    *(uint8_t*)0x7fff001fed91 = 0xdf;
    *(uint64_t*)0x7fff001fed90 = v5217;

    // 0x1822ef296: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5241;

    // 0x1822ef2c6: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x5b;
    *(uint8_t*)0x7fff001fedae = 0xff;
    *(uint8_t*)0x7fff001fedad = 0x6f;
    *(uint8_t*)0x7fff001fedac = 0xf4;
    *(uint8_t*)0x7fff001fedab = 0xc8;
    *(uint8_t*)0x7fff001fedaa = 0x4f;
    *(uint8_t*)0x7fff001feda9 = 0xa2;
    *(uint64_t*)0x7fff001feda8 = v5310;

    // 0x1822ef3b0: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5578;

    // 0x1822ef3fb: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x62575e56fd1e9c1d;

    // 0x1822ef476: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5736;

    // 0x1822ef47d: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0xa;
    *(uint8_t*)0x7fff001fee26 = 0x6b;
    *(uint8_t*)0x7fff001fee25 = 0x98;
    *(uint8_t*)0x7fff001fee24 = 0x14;
    *(uint8_t*)0x7fff001fee23 = 0x7c;
    *(uint8_t*)0x7fff001fee22 = 0x95;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5846;

    // 0x1822ef5cb: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6235;

    // 0x1822ef699: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0xa;
    *(uint8_t*)0x7fff001fee46 = 0x6b;
    *(uint8_t*)0x7fff001fee45 = 0x98;
    *(uint8_t*)0x7fff001fee44 = 0x14;
    *(uint8_t*)0x7fff001fee43 = 0x7c;
    *(uint8_t*)0x7fff001fee42 = 0x95;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint64_t*)0x7fff001fee40 = v6484;

    // 0x1822ef69d: mov qword ptr [r12 + 8], r15
    *(uint8_t*)0x7fff001fee4f = t198;
    *(uint8_t*)0x7fff001fee4e = t199;
    *(uint8_t*)0x7fff001fee4d = t200;
    *(uint8_t*)0x7fff001fee4c = t201;
    *(uint8_t*)0x7fff001fee4b = t202;
    *(uint8_t*)0x7fff001fee4a = t203;
    *(uint8_t*)0x7fff001fee49 = t204;
    *(uint64_t*)0x7fff001fee48 = v6290;

    // 0x1822ef6a2: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t205;
    *(uint8_t*)0x7fff001fee76 = t206;
    *(uint8_t*)0x7fff001fee75 = t207;
    *(uint8_t*)0x7fff001fee74 = t208;
    *(uint8_t*)0x7fff001fee73 = t209;
    *(uint8_t*)0x7fff001fee72 = t210;
    *(uint8_t*)0x7fff001fee71 = t211;
    *(uint64_t*)0x7fff001fee70 = v6022;

    // 0x1822ef6a7: mov qword ptr [r12 + 0x50], r11
    *(uint8_t*)0x7fff001fee97 = t212;
    *(uint8_t*)0x7fff001fee96 = t213;
    *(uint8_t*)0x7fff001fee95 = t214;
    *(uint8_t*)0x7fff001fee94 = t215;
    *(uint8_t*)0x7fff001fee93 = t216;
    *(uint8_t*)0x7fff001fee92 = t217;
    *(uint8_t*)0x7fff001fee91 = t218;
    *(uint64_t*)0x7fff001fee90 = v6175;

    // 0x1822ef6b0: mov qword ptr [r12 + 0x68], rcx
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v6530;

    // 0x1822ef6b5: mov qword ptr [r12 + 0x160], r8
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x1;
    *(uint8_t*)0x7fff001fefa2 = 0x9a;
    *(uint8_t*)0x7fff001fefa1 = 0xf1;
    *(uint64_t*)0x7fff001fefa0 = v6352;

    // 0x1822ef6bd: mov qword ptr [r12 + 0x168], r9
    *(uint8_t*)0x7fff001fefaf = t219;
    *(uint8_t*)0x7fff001fefae = t220;
    *(uint8_t*)0x7fff001fefad = t221;
    *(uint8_t*)0x7fff001fefac = t222;
    *(uint8_t*)0x7fff001fefab = t223;
    *(uint8_t*)0x7fff001fefaa = t224;
    *(uint8_t*)0x7fff001fefa9 = t225;
    *(uint64_t*)0x7fff001fefa8 = v6436;

    // 0x1822ef6e1: mov qword ptr [r12 + 0x188], rsi
    *(uint8_t*)0x7fff001fefcf = 0x37;
    *(uint8_t*)0x7fff001fefce = 0xb5;
    *(uint8_t*)0x7fff001fefcd = 0x46;
    *(uint8_t*)0x7fff001fefcc = 0x7e;
    *(uint8_t*)0x7fff001fefcb = 0x49;
    *(uint8_t*)0x7fff001fefca = 0xda;
    *(uint8_t*)0x7fff001fefc9 = 0x5d;
    *(uint64_t*)0x7fff001fefc8 = v6594;

    // 0x1822ef6fe: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x19;
    *(uint8_t*)0x7fff001fefde = 0xbe;
    *(uint8_t*)0x7fff001fefdd = 0xe;
    *(uint8_t*)0x7fff001fefdc = 0x73;
    *(uint8_t*)0x7fff001fefdb = 0x5a;
    *(uint8_t*)0x7fff001fefda = 0x56;
    *(uint8_t*)0x7fff001fefd9 = 0xa1;
    *(uint64_t*)0x7fff001fefd8 = v6623;

    // 0x182221d7c: call 0x18221a20d
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x82;
    *(uint8_t*)0x7fff001fee3a = 0x22;
    *(uint8_t*)0x7fff001fee39 = 0x1d;
    *(uint64_t*)0x7fff001fee38 = 0x182221d81;

    // 0x182221d89: call 0x18005c622
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x82;
    *(uint8_t*)0x7fff001feffa = 0x22;
    *(uint8_t*)0x7fff001feff9 = 0x1d;
    *(uint64_t*)0x7fff001feff8 = 0x182221d8e;

    // 0x18005c622: push rsi
    *(uint8_t*)0x7fff001feff7 = t226;
    *(uint8_t*)0x7fff001feff6 = t227;
    *(uint8_t*)0x7fff001feff5 = t228;
    *(uint8_t*)0x7fff001feff4 = t229;
    *(uint8_t*)0x7fff001feff3 = t230;
    *(uint8_t*)0x7fff001feff2 = t231;
    *(uint8_t*)0x7fff001feff1 = t232;
    *(uint64_t*)0x7fff001feff0 = v6924;

    // 0x18005c623: push rdi
    *(uint8_t*)0x7fff001fefef = t233;
    *(uint8_t*)0x7fff001fefee = t234;
    *(uint8_t*)0x7fff001fefed = t235;
    *(uint8_t*)0x7fff001fefec = t236;
    *(uint8_t*)0x7fff001fefeb = t237;
    *(uint8_t*)0x7fff001fefea = t238;
    *(uint8_t*)0x7fff001fefe9 = t239;
    *(uint64_t*)0x7fff001fefe8 = v6914;

    // 0x18005c624: push rbx
    *(uint8_t*)0x7fff001fefe7 = t240;
    *(uint8_t*)0x7fff001fefe6 = t241;
    *(uint8_t*)0x7fff001fefe5 = t242;
    *(uint8_t*)0x7fff001fefe4 = t243;
    *(uint8_t*)0x7fff001fefe3 = t244;
    *(uint8_t*)0x7fff001fefe2 = t245;
    *(uint8_t*)0x7fff001fefe1 = t246;
    *(uint64_t*)0x7fff001fefe0 = v6880;

    // 0x18005c66f: test r9, r9
    *(bytes<0>*)<sym> = v6936;

    // 0x18005c692: test r9, rcx
    *(bytes<0>*)<sym> = t247;
```
