# Devirtualized pseudocode — chain bdll_1803b9bfe

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803b9bfe` |
| seed | `0xbe5f87c9aaccf8f3` |
| insns_emulated | `933` |
| expected_insns | `841` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 828 |
| raw mem_writes | 1114 |
| stmts after lifting | 1942 |
| constant-only writes before fold | 1271 |
| constant-only writes after fold  | 1271 |
| byte-stores coalesced | 108 |
| stmts killed by DCE | 590 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.04 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0xcd22896ad5bc1fa8
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v2841 - v2839)
    t2 = (v2918 + v2899)
    t3 = (v2939 + v2899)
    t4 = (v2999 + v2980)
    t5 = (v3415 - v2839)
    t6 = (v3102 - v3931)
    t7 = (v3943 + v3933)
    t8 = (v3958 + v3950)
    t9 = (v3976 + v3933)
   t10 = (v3931 + v4004)
   t11 = (v3983 - v4004)
   t12 = (v4035 + v4027)
   t13 = (v6004 - v6006)
   t14 = -(v6006)
   t15 = (v6098 + v6096)
   t16 = (v6100 - v6130)
   t17 = (v6246 + v6057)
   t18 = (v6344 - v6340)
   t19 = (v6362 - v6340)
   t20 = (v6406 + v6414)
   t21 = (v6615 + v6617)
   t22 = (v6619 + v6492)
   t23 = (v6639 - v6637)
   t24 = (v6653 - v6637)
   t25 = (v6698 - v6716)
   t26 = (v6728 + v6736)
   t27 = (v6671 + v6763)
   t28 = (v6792 + v2805)
   t29 = (v6824 - v6820)
   t30 = (v6852 + v6840)
   t31 = (v7195 * v7193)
   t32 = (v7201 >> 0x20)
   t33 = (v7210 >> 0x3c)
   t34 = (v7203 >> (zext<64>(extract<7:0>(v7212)) & 0x3f))
   t35 = (v7219 ^ v7197)
   t36 = (v7226 * v7193)
   t37 = (v7233 ^ v7191)
   t38 = (v7244 * v7237)
   t39 = (v7250 ^ v7246)
   t40 = (v7237 * v7267)
   t41 = (v7273 ^ v7269)
   t42 = (v7292 * v7189)
   t43 = extract<127:64>((zext<?>(v7292) * 0x75b8e9a8))
   t44 = extract<63:0>(bvudiv(concat(v7295, v7294), zext<?>(v7081)))
   t45 = extract<63:0>(bvurem(concat(v7295, v7294), zext<?>(v7081)))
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
  t130 = extract<63:56>(v2805)
  t131 = extract<55:48>(v2805)
  t132 = extract<47:40>(v2805)
  t133 = extract<39:32>(v2805)
  t134 = extract<31:24>(v2805)
  t135 = extract<23:16>(v2805)
  t136 = extract<15:8>(v2805)
  t137 = extract<63:56>(v2920)
  t138 = extract<55:48>(v2920)
  t139 = extract<47:40>(v2920)
  t140 = extract<39:32>(v2920)
  t141 = extract<31:24>(v2920)
  t142 = extract<23:16>(v2920)
  t143 = extract<15:8>(v2920)
  t144 = extract<63:56>(v2941)
  t145 = extract<55:48>(v2941)
  t146 = extract<47:40>(v2941)
  t147 = extract<39:32>(v2941)
  t148 = extract<31:24>(v2941)
  t149 = extract<23:16>(v2941)
  t150 = extract<15:8>(v2941)
  t151 = extract<63:56>(v3001)
  t152 = extract<55:48>(v3001)
  t153 = extract<47:40>(v3001)
  t154 = extract<39:32>(v3001)
  t155 = extract<31:24>(v3001)
  t156 = extract<23:16>(v3001)
  t157 = extract<15:8>(v3001)
  t158 = extract<63:56>(v3033)
  t159 = extract<55:48>(v3033)
  t160 = extract<47:40>(v3033)
  t161 = extract<39:32>(v3033)
  t162 = extract<31:24>(v3033)
  t163 = extract<23:16>(v3033)
  t164 = extract<15:8>(v3033)
  t165 = extract<63:56>(v3046)
  t166 = extract<55:48>(v3046)
  t167 = extract<47:40>(v3046)
  t168 = extract<39:32>(v3046)
  t169 = extract<31:24>(v3046)
  t170 = extract<23:16>(v3046)
  t171 = extract<15:8>(v3046)
  t172 = extract<63:56>(v3061)
  t173 = extract<55:48>(v3061)
  t174 = extract<47:40>(v3061)
  t175 = extract<39:32>(v3061)
  t176 = extract<31:24>(v3061)
  t177 = extract<23:16>(v3061)
  t178 = extract<15:8>(v3061)
  t179 = extract<63:56>(v3074)
  t180 = extract<55:48>(v3074)
  t181 = extract<47:40>(v3074)
  t182 = extract<39:32>(v3074)
  t183 = extract<31:24>(v3074)
  t184 = extract<23:16>(v3074)
  t185 = extract<15:8>(v3074)
  t186 = extract<63:56>(v3087)
  t187 = extract<55:48>(v3087)
  t188 = extract<47:40>(v3087)
  t189 = extract<39:32>(v3087)
  t190 = extract<31:24>(v3087)
  t191 = extract<23:16>(v3087)
  t192 = extract<15:8>(v3087)
  t193 = extract<63:56>(v4008)
  t194 = extract<55:48>(v4008)
  t195 = extract<47:40>(v4008)
  t196 = extract<39:32>(v4008)
  t197 = extract<31:24>(v4008)
  t198 = extract<23:16>(v4008)
  t199 = extract<15:8>(v4008)
  t200 = extract<63:56>(v4283)
  t201 = extract<55:48>(v4283)
  t202 = extract<47:40>(v4283)
  t203 = extract<39:32>(v4283)
  t204 = extract<31:24>(v4283)
  t205 = extract<23:16>(v4283)
  t206 = extract<15:8>(v4283)
  t207 = extract<63:56>(v6057)
  t208 = extract<55:48>(v6057)
  t209 = extract<47:40>(v6057)
  t210 = extract<39:32>(v6057)
  t211 = extract<31:24>(v6057)
  t212 = extract<23:16>(v6057)
  t213 = extract<15:8>(v6057)
  t214 = extract<63:56>(v6250)
  t215 = extract<55:48>(v6250)
  t216 = extract<47:40>(v6250)
  t217 = extract<39:32>(v6250)
  t218 = extract<31:24>(v6250)
  t219 = extract<23:16>(v6250)
  t220 = extract<15:8>(v6250)
  t221 = extract<63:56>(v6418)
  t222 = extract<55:48>(v6418)
  t223 = extract<47:40>(v6418)
  t224 = extract<39:32>(v6418)
  t225 = extract<31:24>(v6418)
  t226 = extract<23:16>(v6418)
  t227 = extract<15:8>(v6418)
  t228 = extract<63:56>(v6740)
  t229 = extract<55:48>(v6740)
  t230 = extract<47:40>(v6740)
  t231 = extract<39:32>(v6740)
  t232 = extract<31:24>(v6740)
  t233 = extract<23:16>(v6740)
  t234 = extract<15:8>(v6740)
  t235 = extract<63:56>(v6771)
  t236 = extract<55:48>(v6771)
  t237 = extract<47:40>(v6771)
  t238 = extract<39:32>(v6771)
  t239 = extract<31:24>(v6771)
  t240 = extract<23:16>(v6771)
  t241 = extract<15:8>(v6771)
  t242 = extract<63:56>(v6860)
  t243 = extract<55:48>(v6860)
  t244 = extract<47:40>(v6860)
  t245 = extract<39:32>(v6860)
  t246 = extract<31:24>(v6860)
  t247 = extract<23:16>(v6860)
  t248 = extract<15:8>(v6860)
  t249 = extract<63:56>(v7117)
  t250 = extract<55:48>(v7117)
  t251 = extract<47:40>(v7117)
  t252 = extract<39:32>(v7117)
  t253 = extract<31:24>(v7117)
  t254 = extract<23:16>(v7117)
  t255 = extract<15:8>(v7117)
  t256 = extract<63:56>(v7075)
  t257 = extract<55:48>(v7075)
  t258 = extract<47:40>(v7075)
  t259 = extract<39:32>(v7075)
  t260 = extract<31:24>(v7075)
  t261 = extract<23:16>(v7075)
  t262 = extract<15:8>(v7075)
  t263 = extract<63:56>(v7109)
  t264 = extract<55:48>(v7109)
  t265 = extract<47:40>(v7109)
  t266 = extract<39:32>(v7109)
  t267 = extract<31:24>(v7109)
  t268 = extract<23:16>(v7109)
  t269 = extract<15:8>(v7109)
  t270 = (v7103 & v7252)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180ddb4aa: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18103e798: mov rbp, rsp
    rbp = v2770;

    // 0x18103e7a2: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x18103e7ae: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x18103e7bd: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x18103e7df: mov rax, rcx
    rax = v2805;

    // 0x18103e7e2: sub rax, r10
    rax = t1;

    // 0x18103e7e5: imul rax, rsi
    rax = v2843;

    // 0x18103e7e9: mov r14, rsi
    r14 = v2837;

    // 0x18103e800: mov rsi, rdx
    rsi = v2792;

    // 0x18103e806: mov rcx, rsi
    rcx = v2879;

    // 0x18103e820: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x18103e825: add rcx, rdx
    rcx = t2;

    // 0x18103e82f: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x18103e837: add rcx, rdx
    rcx = t3;

    // 0x18103e85f: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x18103e867: add rcx, rsi
    rcx = t4;

    // 0x18103e86e: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x18103e879: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x18103e885: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x18103e88e: mov r8, qword ptr [r12 + 0x50]
    r8 = v2234;

    // 0x18103e893: mov rbx, qword ptr [r12 + 0xa0]
    rbx = v2055;

    // 0x18103e8a2: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x18103e8b1: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x18103e8bd: mov r9, qword ptr [r12 + 0x170]
    r9 = v2411;

    // 0x18103e8c5: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x18103e8da: mov rax, rsi
    rax = v3104;

    // 0x18103e8dd: mov r15, rsi
    r15 = v3104;

    // 0x18103e8f3: mov rdi, rax
    rdi = v3154;

    // 0x18103e8fa: or rdx, rdi
    rdx = v3108;

    // 0x18103e8fd: mov rdi, r15
    rdi = v3117;

    // 0x18103e92a: add rax, rdx
    rax = v3229;

    // 0x18103e92d: imul rax, r14
    rax = v3237;

    // 0x18103e951: mov r15, rdi
    r15 = v3275;

    // 0x18103e981: imul rdi, r15
    rdi = v3298;

    // 0x18103e9ce: mov rax, rbx
    rax = v3061;

    // 0x18103e9d1: sub rax, r10
    rax = t5;

    // 0x18103e9d4: imul rax, r14
    rax = v3417;

    // 0x18103e9d8: imul rsi, r15
    rsi = v3386;

    // 0x18103e9e3: mov rdx, r8
    rdx = v3059;

    // 0x18103e9e6: mov rbx, r8
    rbx = v3059;

    // 0x18103ea20: imul rax, r14
    rax = v3494;

    // 0x18103ea6c: imul rdi, r15
    rdi = v3591;

    // 0x18103ea83: imul rdx, r15
    rdx = v3533;

    // 0x18103eada: imul rdx, r10
    rdx = v3705;

    // 0x18103eafe: imul rdi, r14
    rdi = v3744;

    // 0x18103eb28: imul r8, r15
    r8 = v3783;

    // 0x18103eb3c: sub rsi, r9
    rsi = v3821;

    // 0x18103eb4c: imul rdi, r14
    rdi = v3838;

    // 0x18103eb5d: sub rsi, r9
    rsi = v3852;

    // 0x18103eb70: add rdi, r9
    rdi = v3846;

    // 0x18103eb73: imul r8, r15
    r8 = v3877;

    // 0x18103eb77: mov r13, r15
    r13 = v3277;

    // 0x18103eb96: sub rcx, rax
    rcx = t6;

    // 0x18103eba6: add rdx, rcx
    rdx = t7;

    // 0x18103ebb3: add rsi, rdx
    rsi = t8;

    // 0x18103ebb6: mov rdx, r14
    rdx = v2855;

    // 0x18103ebb9: imul rdx, rcx
    rdx = v3933;

    // 0x18103ebca: add rdi, rcx
    rdi = t9;

    // 0x18103ebcd: mov rcx, qword ptr [rdx + rax]
    rcx = v3433;

    // 0x18103ebd8: imul rsi, r14
    rsi = v3960;

    // 0x18103ebdc: add rax, rsi
    rax = t10;

    // 0x18103ebe3: sub rdi, rsi
    rdi = t11;

    // 0x18103ebf0: add rax, rdi
    rax = t12;

    // 0x18103ebfd: mov rsi, r9
    rsi = v3100;

    // 0x18103ec00: xor rsi, rdx
    rsi = v4045;

    // 0x18103ec07: mov rcx, rsi
    rcx = v4056;

    // 0x18103ec0e: mov rdi, rsi
    rdi = v4056;

    // 0x18103ec1b: mov rbx, rdi
    rbx = v4085;

    // 0x18103ec28: mov r8, r9
    r8 = v3100;

    // 0x18103ec2b: xor r8, rdi
    r8 = v4094;

    // 0x18103ec32: mov rcx, r8
    rcx = v4105;

    // 0x18103ec39: mov rsi, r8
    rsi = v4105;

    // 0x18103ec58: mov rdi, r9
    rdi = v3100;

    // 0x18103ec5b: xor rdi, rdx
    rdi = v4149;

    // 0x18103ec62: mov rcx, rdi
    rcx = v4160;

    // 0x18103ec69: mov r15, rdi
    r15 = v4160;

    // 0x18103ec94: mov rdi, r9
    rdi = v3100;

    // 0x18103ec97: xor rdi, rdx
    rdi = v4216;

    // 0x18103ec9e: mov rcx, rdi
    rcx = v4227;

    // 0x18103eca5: mov r15, rdi
    r15 = v4227;

    // 0x18103ecc6: imul rax, r13
    rax = v4037;

    // 0x18103ecf8: mov r15, r9
    r15 = v3100;

    // 0x18103ecfb: xor r15, r8
    r15 = v4342;

    // 0x18103ed02: mov rcx, r15
    rcx = v4353;

    // 0x18103ed0d: mov r12, r15
    r12 = v4353;

    // 0x18103ed38: mov rbx, rcx
    rbx = v4425;

    // 0x18103ed49: mov r15, r9
    r15 = v3100;

    // 0x18103ed4c: xor r15, r8
    r15 = v4445;

    // 0x18103ed53: mov rcx, r15
    rcx = v4456;

    // 0x18103ed5a: mov rdi, r15
    rdi = v4456;

    // 0x18103ed61: shr rdi, cl
    rdi = v4471;

    // 0x18103ed6e: mov r13, r9
    r13 = v3100;

    // 0x18103ed71: xor r13, r12
    r13 = v4485;

    // 0x18103ed78: mov rcx, r13
    rcx = v4496;

    // 0x18103ed7f: mov rsi, r13
    rsi = v4496;

    // 0x18103edb1: mov r8, r9
    r8 = v3100;

    // 0x18103edb4: xor r8, rdi
    r8 = v4563;

    // 0x18103edbb: mov rcx, r8
    rcx = v4574;

    // 0x18103edc2: mov r12, r8
    r12 = v4574;

    // 0x18103ede7: mov rbx, r11
    rbx = v2818;

    // 0x18103edfd: sub r8, rdx
    r8 = v4656;

    // 0x18103ee00: imul r8, rdi
    r8 = v4658;

    // 0x18103ee15: mov r12, r9
    r12 = v3100;

    // 0x18103ee18: xor r12, r15
    r12 = v4679;

    // 0x18103ee1f: mov rcx, r12
    rcx = v4690;

    // 0x18103ee26: mov r13, r12
    r13 = v4690;

    // 0x18103ee50: mov r11, rdi
    r11 = v4761;

    // 0x18103ee5d: mov r15, r9
    r15 = v3100;

    // 0x18103ee60: xor r15, rdi
    r15 = v4765;

    // 0x18103ee67: mov rcx, r15
    rcx = v4776;

    // 0x18103ee6e: mov r12, r15
    r12 = v4776;

    // 0x18103ee7c: mov rcx, r11
    rcx = v4763;

    // 0x18103ee8f: add r8, rdx
    r8 = v4666;

    // 0x18103eea6: add r11, r8
    r11 = v4845;

    // 0x18103eeb3: mov rax, r9
    rax = v3100;

    // 0x18103eeb6: xor rax, rsi
    rax = v4883;

    // 0x18103eebd: mov rcx, rax
    rcx = v4894;

    // 0x18103eec4: mov rdx, rax
    rdx = v4894;

    // 0x18103eecb: shr rdx, cl
    rdx = v4909;

    // 0x18103eedb: mov r15, r9
    r15 = v3100;

    // 0x18103eede: xor r15, r8
    r15 = v4930;

    // 0x18103eee5: mov rcx, r15
    rcx = v4941;

    // 0x18103eeec: mov rax, r15
    rax = v4941;

    // 0x18103ef0e: mov r8, r9
    r8 = v3100;

    // 0x18103ef11: xor r8, rsi
    r8 = v4992;

    // 0x18103ef18: mov rcx, r8
    rcx = v5003;

    // 0x18103ef1f: mov r15, r8
    r15 = v5003;

    // 0x18103ef26: shr r15, cl
    r15 = v5018;

    // 0x18103ef56: mov rdi, r14
    rdi = v2855;

    // 0x18103ef74: imul r14, rsi
    r14 = v5092;

    // 0x18103ef8f: mov r10, r9
    r10 = v3100;

    // 0x18103ef92: xor r10, rsi
    r10 = v5133;

    // 0x18103ef99: mov rcx, r10
    rcx = v5155;

    // 0x18103efa0: mov r12, r10
    r12 = v5155;

    // 0x18103efd2: mov r10, r9
    r10 = v3100;

    // 0x18103efd5: xor r10, rsi
    r10 = v5221;

    // 0x18103efdc: mov rcx, r10
    rcx = v5232;

    // 0x18103efe3: mov r12, r10
    r12 = v5232;

    // 0x18103f01a: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3104;

    // 0x18103f01e: mov r10, rdi
    r10 = v5316;

    // 0x18103f021: xor r10, rdx
    r10 = v5314;

    // 0x18103f028: mov rcx, r10
    rcx = v5327;

    // 0x18103f02f: mov rax, r10
    rax = v5327;

    // 0x18103f043: mov r9, rdi
    r9 = v5316;

    // 0x18103f046: xor r9, r12
    r9 = v5356;

    // 0x18103f04d: mov rcx, r9
    rcx = v5367;

    // 0x18103f054: mov r13, r9
    r13 = v5367;

    // 0x18103f086: mov r9, rdi
    r9 = v5316;

    // 0x18103f089: xor r9, rdx
    r9 = v5434;

    // 0x18103f090: mov rcx, r9
    rcx = v5445;

    // 0x18103f097: mov r10, r9
    r10 = v5445;

    // 0x18103f0bf: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3277;

    // 0x18103f0c6: lea r10, [r14 + r8]
    r10 = v5113;

    // 0x18103f0e2: imul rdx, r9
    rdx = v5528;

    // 0x18103f0fa: mov rbx, rdi
    rbx = v5316;

    // 0x18103f0fd: xor rbx, r9
    rbx = v5569;

    // 0x18103f104: mov rcx, rbx
    rcx = v5580;

    // 0x18103f10b: mov r13, rbx
    r13 = v5580;

    // 0x18103f12e: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4008;

    // 0x18103f132: mov r9, qword ptr [rbp - 0x10]
    r9 = v4283;

    // 0x18103f14c: xor rdi, r9
    rdi = v5663;

    // 0x18103f153: mov rcx, rdi
    rcx = v5672;

    // 0x18103f15a: mov rbx, rdi
    rbx = v5672;

    // 0x18103f17e: sub rbx, r8
    rbx = v5747;

    // 0x18103f1ac: add rcx, rax
    rcx = v5799;

    // 0x18103f1bd: mov r13, qword ptr [rbp - 0x70]
    r13 = v4425;

    // 0x18103f1cf: add rax, rsi
    rax = v5838;

    // 0x18103f1d2: mov r11, qword ptr [rbp - 0x48]
    r11 = v4638;

    // 0x18103f1d6: imul rax, r11
    rax = v5840;

    // 0x18103f1f1: mov r10, qword ptr [rbp - 0x40]
    r10 = v4809;

    // 0x18103f200: sub rsi, rax
    rsi = v5865;

    // 0x18103f210: mov rax, qword ptr [rbp - 0xc8]
    rax = v5100;

    // 0x18103f217: imul rcx, rax
    rcx = v5910;

    // 0x18103f23a: or r15, rax
    r15 = v5918;

    // 0x18103f247: mov rax, qword ptr [rbp - 0xc0]
    rax = v4634;

    // 0x18103f263: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3046;

    // 0x18103f267: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3087;

    // 0x18103f26b: sub rdx, rdi
    rdx = t13;

    // 0x18103f27f: mov r12, qword ptr [rbp - 0x28]
    r12 = v5648;

    // 0x18103f283: sub r12, rdi
    r12 = t14;

    // 0x18103f286: lea rax, [rdx + rdi]
    rax = v6006;

    // 0x18103f28e: sub r12, rdx
    r12 = v6049;

    // 0x18103f2af: mov rax, qword ptr [rbp - 0x58]
    rax = v3001;

    // 0x18103f2b3: add rax, rdx
    rax = t15;

    // 0x18103f2b6: mov r8, r13
    r8 = v5832;

    // 0x18103f2b9: mov r14, r13
    r14 = v5832;

    // 0x18103f2c0: mov rdi, rbx
    rdi = v6088;

    // 0x18103f2c3: sub rdi, r8
    rdi = v6116;

    // 0x18103f2c6: imul rdi, r11
    rdi = v6118;

    // 0x18103f2ca: lea r13, [r8 + rdi]
    r13 = v6126;

    // 0x18103f2ce: sub rax, r13
    rax = t16;

    // 0x18103f2d9: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3543;

    // 0x18103f2e7: sub rdx, r8
    rdx = v6157;

    // 0x18103f2ed: sub rdx, rax
    rdx = v6173;

    // 0x18103f2f0: mov r11, rdx
    r11 = v6181;

    // 0x18103f300: imul rdx, r15
    rdx = v6193;

    // 0x18103f304: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3396;

    // 0x18103f308: sub rcx, qword ptr [rbp - 0x68]
    rcx = v6205;

    // 0x18103f30c: imul rcx, r15
    rcx = v6207;

    // 0x18103f314: mov rcx, r15
    rcx = v5968;

    // 0x18103f31b: or rcx, qword ptr [rbp - 0x10]
    rcx = v6232;

    // 0x18103f31f: imul r12, rcx
    r12 = v6070;

    // 0x18103f323: add r12, qword ptr [rbp - 0x30]
    r12 = t17;

    // 0x18103f327: mov rax, qword ptr [rbp - 0x78]
    rax = v2673;

    // 0x18103f32b: mov r10, qword ptr [rbp - 0x20]
    r10 = v5811;

    // 0x18103f336: mov r10, qword ptr [rbp - 0x108]
    r10 = v2859;

    // 0x18103f35e: mov r10, r14
    r10 = v6110;

    // 0x18103f361: mov r11, qword ptr [rbp - 0x110]
    r11 = v2920;

    // 0x18103f36c: mov r14, r15
    r14 = v6296;

    // 0x18103f36f: sub r14, r10
    r14 = v6330;

    // 0x18103f372: imul r14, qword ptr [rbp - 0x48]
    r14 = v6332;

    // 0x18103f377: sub r11, r10
    r11 = v6324;

    // 0x18103f37a: sub r11, r14
    r11 = t18;

    // 0x18103f37d: mov r9, qword ptr [rbp - 0x118]
    r9 = v2941;

    // 0x18103f384: sub r9, r10
    r9 = v6360;

    // 0x18103f387: sub r9, r14
    r9 = t19;

    // 0x18103f38a: add r10, r12
    r10 = v6314;

    // 0x18103f395: sub r9, r11
    r9 = v6370;

    // 0x18103f398: add r10, r11
    r10 = v6386;

    // 0x18103f39b: imul r9, rcx
    r9 = v6398;

    // 0x18103f39f: add r10, r9
    r10 = t20;

    // 0x18103f3a6: sub rsi, qword ptr [rbp - 0x18]
    rsi = v5935;

    // 0x18103f3b7: mov r9, qword ptr [rbp - 0x60]
    r9 = v5536;

    // 0x18103f3bb: imul r10, r9
    r10 = v6447;

    // 0x18103f3cf: mov r11, qword ptr [rbp - 0x10]
    r11 = v5703;

    // 0x18103f3d7: or r11, r9
    r11 = v6455;

    // 0x18103f3da: mov rsi, qword ptr [rbp - 0x88]
    rsi = v2980;

    // 0x18103f3e1: mov r9, qword ptr [rbp - 0xe8]
    r9 = v3563;

    // 0x18103f3eb: sub r9, r8
    r9 = v6496;

    // 0x18103f3f1: mov rax, qword ptr [rbp - 0x58]
    rax = v6140;

    // 0x18103f3f5: sub r9, rax
    r9 = v6512;

    // 0x18103f420: add r13, rax
    r13 = v6566;

    // 0x18103f426: imul rdi, r11
    rdi = v6540;

    // 0x18103f42d: mov rax, qword ptr [rbp - 0x78]
    rax = v2673;

    // 0x18103f438: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3061;

    // 0x18103f449: add rdx, rdi
    rdx = t21;

    // 0x18103f44c: add rdx, rsi
    rdx = t22;

    // 0x18103f44f: mov rdi, rdx
    rdi = v6627;

    // 0x18103f452: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3033;

    // 0x18103f459: mov r13, qword ptr [rbp - 0x120]
    r13 = v3074;

    // 0x18103f460: sub r13, rdx
    r13 = t23;

    // 0x18103f468: mov r9, qword ptr [rbp - 0xd8]
    r9 = v3991;

    // 0x18103f46f: sub r9, rdx
    r9 = t24;

    // 0x18103f472: sub r9, r13
    r9 = v6655;

    // 0x18103f475: imul r9, rcx
    r9 = v6663;

    // 0x18103f479: or rcx, qword ptr [rbp - 0x40]
    rcx = v6239;

    // 0x18103f47d: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4425;

    // 0x18103f481: mov rdx, rsi
    rdx = v6682;

    // 0x18103f488: sub rbx, rdx
    rbx = v6088;

    // 0x18103f48b: sub rdi, rdx
    rdi = v6635;

    // 0x18103f48e: add rdx, r8
    rdx = v6558;

    // 0x18103f491: mov r8, qword ptr [rbp - 0x48]
    r8 = v4638;

    // 0x18103f495: imul rbx, r8
    rbx = v6690;

    // 0x18103f499: sub rdi, rbx
    rdi = t25;

    // 0x18103f49f: imul rdi, rcx
    rdi = v6720;

    // 0x18103f4a3: add rdx, rdi
    rdx = t26;

    // 0x18103f4a6: mov rdi, rax
    rdi = v6602;

    // 0x18103f4b0: mov rax, qword ptr [rbp - 0x98]
    rax = v3033;

    // 0x18103f4b7: add rax, r13
    rax = v6761;

    // 0x18103f4ba: add r9, rax
    r9 = t27;

    // 0x18103f4c4: mov r9, rdi
    r9 = v6748;

    // 0x18103f4c7: mov rdi, qword ptr [rbp - 0x128]
    rdi = v2899;

    // 0x18103f4ce: add rdi, qword ptr [rbp - 0x130]
    rdi = t28;

    // 0x18103f4e7: sub r15, rsi
    r15 = v6296;

    // 0x18103f4ea: imul r15, r8
    r15 = v6812;

    // 0x18103f4ee: sub rdi, rsi
    rdi = v6794;

    // 0x18103f4f1: sub rdi, r15
    rdi = t29;

    // 0x18103f4f4: imul rdi, rcx
    rdi = v6832;

    // 0x18103f4f8: add rsi, r12
    rsi = v6314;

    // 0x18103f4fe: add rsi, rdi
    rsi = t30;

    // 0x18103f508: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3100;

    // 0x18103f50c: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3358;

    // 0x18103f513: sub rdx, rcx
    rdx = v6881;

    // 0x18103f516: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6215;

    // 0x18103f51a: add rcx, rsi
    rcx = v6891;

    // 0x18103f520: mov rsi, rdx
    rsi = v6901;

    // 0x18103f530: imul rdx, r11
    rdx = v6913;

    // 0x18103f55d: add rax, qword ptr [rbp - 0xf0]
    rax = v3059;

    // 0x18103f56b: add rax, qword ptr [rbp - 0xb0]
    rax = v6981;

    // 0x18103f579: add rax, qword ptr [rbp - 0x18]
    rax = v6997;

    // 0x18103f580: add rax, r14
    rax = v7013;

    // 0x18103f594: mov r12, r9
    r12 = v6790;

    // 0x18103f59e: pop rbp
    rbp = v2057;

    // 0x1803eeb54: mov rsp, r12
    rsp = v7047;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6250;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6418;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6594;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6740;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6771;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6860;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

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
    rax = v6925;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v7091;

    // 0x18014a178: mov rax, rcx
    rax = v7089;

    // 0x18014a185: mov rsi, rcx
    rsi = v7089;

    // 0x18014a188: imul rsi, r11
    rsi = t31;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7197;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t32;

    // 0x18014a193: mov rcx, rsi
    rcx = v7197;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t33;

    // 0x18014a19a: shr rdx, cl
    rdx = t34;

    // 0x18014a19d: xor rdx, rsi
    rdx = t35;

    // 0x18014a1a0: imul rdx, r11
    rdx = t36;

    // 0x18014a1a4: xor rdx, rax
    rdx = t37;

    // 0x18014a1b1: imul rax, rdx
    rax = t38;

    // 0x18014a1bf: xor rcx, rax
    rcx = t39;

    // 0x18014a1d1: imul rdx, rax
    rdx = t40;

    // 0x18014a1df: xor rsi, rdx
    rsi = t41;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7252;

    // 0x18014a1ea: mov rax, r11
    rax = v7282;

    // 0x18014a1ed: mul r10
    rax = t42;
    rdx = t43;

    // 0x18014a1f0: div r8
    rax = t44;
    rdx = t45;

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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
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

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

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

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803b9c15: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180ddb4bb: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180ddb4cc: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18103e797: push rbp
    *(uint8_t*)0x7fff001fee37 = t123;
    *(uint8_t*)0x7fff001fee36 = t124;
    *(uint8_t*)0x7fff001fee35 = t125;
    *(uint8_t*)0x7fff001fee34 = t126;
    *(uint8_t*)0x7fff001fee33 = t127;
    *(uint8_t*)0x7fff001fee32 = t128;
    *(uint8_t*)0x7fff001fee31 = t129;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18103e7aa: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xf0;
    *(uint64_t*)0x7fff001fedb0 = v2792;

    // 0x18103e7b6: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t130;
    *(uint8_t*)0x7fff001fed06 = t131;
    *(uint8_t*)0x7fff001fed05 = t132;
    *(uint8_t*)0x7fff001fed04 = t133;
    *(uint8_t*)0x7fff001fed03 = t134;
    *(uint8_t*)0x7fff001fed02 = t135;
    *(uint8_t*)0x7fff001fed01 = t136;
    *(uint64_t*)0x7fff001fed00 = v2805;

    // 0x18103e7d1: cmp r11, rax
    *(bytes<0>*)<sym> = 0x2f0c5a9d580017be;

    // 0x18103e7f9: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0xc0;
    *(uint8_t*)0x7fff001fed2e = 0x9e;
    *(uint8_t*)0x7fff001fed2d = 0xde;
    *(uint8_t*)0x7fff001fed2c = 0xa7;
    *(uint8_t*)0x7fff001fed2b = 0x30;
    *(uint8_t*)0x7fff001fed2a = 0xd6;
    *(uint8_t*)0x7fff001fed29 = 0x4f;
    *(uint64_t*)0x7fff001fed28 = v2859;

    // 0x18103e819: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x3f;
    *(uint8_t*)0x7fff001fed0e = 0xf3;
    *(uint8_t*)0x7fff001fed0d = 0xb;
    *(uint8_t*)0x7fff001fed0c = 0x61;
    *(uint8_t*)0x7fff001fed0b = 0xe0;
    *(uint8_t*)0x7fff001fed0a = 0xee;
    *(uint8_t*)0x7fff001fed09 = 0x88;
    *(uint64_t*)0x7fff001fed08 = v2899;

    // 0x18103e828: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t137;
    *(uint8_t*)0x7fff001fed26 = t138;
    *(uint8_t*)0x7fff001fed25 = t139;
    *(uint8_t*)0x7fff001fed24 = t140;
    *(uint8_t*)0x7fff001fed23 = t141;
    *(uint8_t*)0x7fff001fed22 = t142;
    *(uint8_t*)0x7fff001fed21 = t143;
    *(uint64_t*)0x7fff001fed20 = v2920;

    // 0x18103e83a: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t144;
    *(uint8_t*)0x7fff001fed1e = t145;
    *(uint8_t*)0x7fff001fed1d = t146;
    *(uint8_t*)0x7fff001fed1c = t147;
    *(uint8_t*)0x7fff001fed1b = t148;
    *(uint8_t*)0x7fff001fed1a = t149;
    *(uint8_t*)0x7fff001fed19 = t150;
    *(uint64_t*)0x7fff001fed18 = v2941;

    // 0x18103e84e: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x7;
    *(uint8_t*)0x7fff001feda6 = 0xf8;
    *(uint8_t*)0x7fff001feda5 = 0xc4;
    *(uint8_t*)0x7fff001feda4 = 0x4c;
    *(uint8_t*)0x7fff001feda3 = 0x65;
    *(uint8_t*)0x7fff001feda2 = 0xa7;
    *(uint8_t*)0x7fff001feda1 = 0xd7;
    *(uint64_t*)0x7fff001feda0 = v2962;

    // 0x18103e858: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0xf8;
    *(uint8_t*)0x7fff001fedae = 0x6;
    *(uint8_t*)0x7fff001fedad = 0xbb;
    *(uint8_t*)0x7fff001fedac = 0xb4;
    *(uint8_t*)0x7fff001fedab = 0x9a;
    *(uint8_t*)0x7fff001fedaa = 0x38;
    *(uint8_t*)0x7fff001feda9 = 0x38;
    *(uint64_t*)0x7fff001feda8 = v2980;

    // 0x18103e86a: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t151;
    *(uint8_t*)0x7fff001fedde = t152;
    *(uint8_t*)0x7fff001feddd = t153;
    *(uint8_t*)0x7fff001feddc = t154;
    *(uint8_t*)0x7fff001feddb = t155;
    *(uint8_t*)0x7fff001fedda = t156;
    *(uint8_t*)0x7fff001fedd9 = t157;
    *(uint64_t*)0x7fff001fedd8 = v3001;

    // 0x18103e872: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0xed;
    *(uint8_t*)0x7fff001fed96 = 0xe6;
    *(uint8_t*)0x7fff001fed95 = 0x31;
    *(uint8_t*)0x7fff001fed94 = 0x4f;
    *(uint8_t*)0x7fff001fed93 = 0xf3;
    *(uint8_t*)0x7fff001fed92 = 0x57;
    *(uint8_t*)0x7fff001fed91 = 0x15;
    *(uint64_t*)0x7fff001fed90 = v3020;

    // 0x18103e87e: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t158;
    *(uint8_t*)0x7fff001fed9e = t159;
    *(uint8_t*)0x7fff001fed9d = t160;
    *(uint8_t*)0x7fff001fed9c = t161;
    *(uint8_t*)0x7fff001fed9b = t162;
    *(uint8_t*)0x7fff001fed9a = t163;
    *(uint8_t*)0x7fff001fed99 = t164;
    *(uint64_t*)0x7fff001fed98 = v3033;

    // 0x18103e88a: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t165;
    *(uint8_t*)0x7fff001fedfe = t166;
    *(uint8_t*)0x7fff001fedfd = t167;
    *(uint8_t*)0x7fff001fedfc = t168;
    *(uint8_t*)0x7fff001fedfb = t169;
    *(uint8_t*)0x7fff001fedfa = t170;
    *(uint8_t*)0x7fff001fedf9 = t171;
    *(uint64_t*)0x7fff001fedf8 = v3046;

    // 0x18103e89b: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = t172;
    *(uint8_t*)0x7fff001fed3e = t173;
    *(uint8_t*)0x7fff001fed3d = t174;
    *(uint8_t*)0x7fff001fed3c = t175;
    *(uint8_t*)0x7fff001fed3b = t176;
    *(uint8_t*)0x7fff001fed3a = t177;
    *(uint8_t*)0x7fff001fed39 = t178;
    *(uint64_t*)0x7fff001fed38 = v3061;

    // 0x18103e8aa: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t179;
    *(uint8_t*)0x7fff001fed16 = t180;
    *(uint8_t*)0x7fff001fed15 = t181;
    *(uint8_t*)0x7fff001fed14 = t182;
    *(uint8_t*)0x7fff001fed13 = t183;
    *(uint8_t*)0x7fff001fed12 = t184;
    *(uint8_t*)0x7fff001fed11 = t185;
    *(uint64_t*)0x7fff001fed10 = v3074;

    // 0x18103e8b9: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t186;
    *(uint8_t*)0x7fff001fee06 = t187;
    *(uint8_t*)0x7fff001fee05 = t188;
    *(uint8_t*)0x7fff001fee04 = t189;
    *(uint8_t*)0x7fff001fee03 = t190;
    *(uint8_t*)0x7fff001fee02 = t191;
    *(uint8_t*)0x7fff001fee01 = t192;
    *(uint64_t*)0x7fff001fee00 = v3087;

    // 0x18103e8e0: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3104;

    // 0x18103e8ea: cmp edx, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x18103e904: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18103e94a: cmp r11, rsi
    *(bytes<0>*)<sym> = 0x61c229af12c1ca;

    // 0x18103e988: mov qword ptr [rax + r10], rsi
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x80;
    *(uint8_t*)0x1a = 0x31;
    *(uint8_t*)0x19 = 0xfc;
    *(uint64_t*)0x18 = v3328;

    // 0x18103e9a6: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x92;
    *(uint8_t*)0x7fff001fed36 = 0xa4;
    *(uint8_t*)0x7fff001fed35 = 0xaa;
    *(uint8_t*)0x7fff001fed34 = 0x98;
    *(uint8_t*)0x7fff001fed33 = 0x74;
    *(uint8_t*)0x7fff001fed32 = 0xd5;
    *(uint8_t*)0x7fff001fed31 = 0x4d;
    *(uint64_t*)0x7fff001fed30 = v3358;

    // 0x18103e9ca: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3396;

    // 0x18103e9df: mov qword ptr [rax + r10], rsi
    *(uint8_t*)0x7 = 0x48;
    *(uint8_t*)0x6 = 0x49;
    *(uint8_t*)0x5 = 0xff;
    *(uint8_t*)0x4 = 0x45;
    *(uint8_t*)0x3 = 0xc7;
    *(uint8_t*)0x2 = 0x9d;
    *(uint8_t*)0x1 = 0x29;
    *(uint64_t*)0x0 = v3433;

    // 0x18103e9e9: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x7f;
    *(uint8_t*)0x7fff001fed42 = 0xff;
    *(uint8_t*)0x7fff001fed41 = 0xb6;
    *(uint64_t*)0x7fff001fed40 = v3059;

    // 0x18103ea41: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0xfc;
    *(uint8_t*)0x7fff001fed56 = 0xc3;
    *(uint8_t*)0x7fff001fed55 = 0x82;
    *(uint8_t*)0x7fff001fed54 = 0xba;
    *(uint8_t*)0x7fff001fed53 = 0xab;
    *(uint8_t*)0x7fff001fed52 = 0xdd;
    *(uint8_t*)0x7fff001fed51 = 0x2c;
    *(uint64_t*)0x7fff001fed50 = v3543;

    // 0x18103ea55: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0xbf;
    *(uint8_t*)0x7fff001fed4e = 0x55;
    *(uint8_t*)0x7fff001fed4d = 0xc6;
    *(uint8_t*)0x7fff001fed4c = 0x95;
    *(uint8_t*)0x7fff001fed4b = 0xfa;
    *(uint8_t*)0x7fff001fed4a = 0xd6;
    *(uint8_t*)0x7fff001fed49 = 0xfb;
    *(uint64_t*)0x7fff001fed48 = v3563;

    // 0x18103ea87: mov qword ptr [rdx + rax], rsi
    *(uint8_t*)0x18031fc5f = 0x0;
    *(uint8_t*)0x18031fc5e = 0x0;
    *(uint8_t*)0x18031fc5d = 0x0;
    *(uint8_t*)0x18031fc5c = 0x0;
    *(uint8_t*)0x18031fc5b = 0x75;
    *(uint8_t*)0x18031fc5a = 0xb8;
    *(uint8_t*)0x18031fc59 = 0xe9;
    *(uint64_t*)0x18031fc58 = v3613;

    // 0x18103eaa2: cmp r11, rax
    *(bytes<0>*)<sym> = 0x76024cf9cffe0a49;

    // 0x18103eaa5: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x18103eab6: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x76024cf9cffe0a4a;

    // 0x18103eb7a: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v3277;

    // 0x18103eb8b: mov qword ptr [rsi + rdx], r8
    *(uint8_t*)0x18031fc67 = 0x0;
    *(uint8_t*)0x18031fc66 = 0x0;
    *(uint8_t*)0x18031fc65 = 0x0;
    *(uint8_t*)0x18031fc64 = 0x0;
    *(uint8_t*)0x18031fc63 = 0x5c;
    *(uint8_t*)0x18031fc62 = 0x98;
    *(uint8_t*)0x18031fc61 = 0xc5;
    *(uint64_t*)0x18031fc60 = v3910;

    // 0x18103ebd1: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x48;
    *(uint8_t*)0x7fff001fed5e = 0x49;
    *(uint8_t*)0x7fff001fed5d = 0xff;
    *(uint8_t*)0x7fff001fed5c = 0x45;
    *(uint8_t*)0x7fff001fed5b = 0xc7;
    *(uint8_t*)0x7fff001fed5a = 0x9d;
    *(uint8_t*)0x7fff001fed59 = 0x29;
    *(uint64_t*)0x7fff001fed58 = v3991;

    // 0x18103ebdf: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t193;
    *(uint8_t*)0x7fff001fee1e = t194;
    *(uint8_t*)0x7fff001fee1d = t195;
    *(uint8_t*)0x7fff001fee1c = t196;
    *(uint8_t*)0x7fff001fee1b = t197;
    *(uint8_t*)0x7fff001fee1a = t198;
    *(uint8_t*)0x7fff001fee19 = t199;
    *(uint64_t*)0x7fff001fee18 = v4008;

    // 0x18103ecca: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t200;
    *(uint8_t*)0x7fff001fee26 = t201;
    *(uint8_t*)0x7fff001fee25 = t202;
    *(uint8_t*)0x7fff001fee24 = t203;
    *(uint8_t*)0x7fff001fee23 = t204;
    *(uint8_t*)0x7fff001fee22 = t205;
    *(uint8_t*)0x7fff001fee21 = t206;
    *(uint64_t*)0x7fff001fee20 = v4283;

    // 0x18103ecd1: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = 0xb0;
    *(uint8_t*)0x7fff001fed66 = 0x30;
    *(uint8_t*)0x7fff001fed65 = 0xcb;
    *(uint8_t*)0x7fff001fed64 = 0xf5;
    *(uint8_t*)0x7fff001fed63 = 0x82;
    *(uint8_t*)0x7fff001fed62 = 0xce;
    *(uint8_t*)0x7fff001fed61 = 0xf7;
    *(uint64_t*)0x7fff001fed60 = v4298;

    // 0x18103ed09: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x18103ed2b: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x4610bbb7db7d946c;

    // 0x18103ed3b: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4425;

    // 0x18103edef: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4638;

    // 0x18103ee49: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xfa6e14d9542c1380;

    // 0x18103ee81: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4809;

    // 0x18103ef4f: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = 0xf7;
    *(uint8_t*)0x7fff001fed76 = 0xfb;
    *(uint8_t*)0x7fff001fed75 = 0xdb;
    *(uint8_t*)0x7fff001fed74 = 0xb;
    *(uint8_t*)0x7fff001fed73 = 0x3d;
    *(uint8_t*)0x7fff001fed72 = 0x2e;
    *(uint8_t*)0x7fff001fed71 = 0xd5;
    *(uint64_t*)0x7fff001fed70 = v4634;

    // 0x18103ef6d: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5100;

    // 0x18103ef8b: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3100;

    // 0x18103efc1: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xbf66ccaff1a2a3b9;

    // 0x18103f0de: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5536;

    // 0x18103f12b: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x9ebe3cdfc92f7ffe;

    // 0x18103f13a: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5648;

    // 0x18103f16a: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5703;

    // 0x18103f1af: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x30;
    *(uint8_t*)0x7fff001fee16 = 0xc3;
    *(uint8_t*)0x7fff001fee15 = 0xf7;
    *(uint8_t*)0x7fff001fee14 = 0xc0;
    *(uint8_t*)0x7fff001fee13 = 0xdb;
    *(uint8_t*)0x7fff001fee12 = 0xd6;
    *(uint8_t*)0x7fff001fee11 = 0x55;
    *(uint64_t*)0x7fff001fee10 = v5811;

    // 0x18103f1da: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0xa5;
    *(uint8_t*)0x7fff001fed7e = 0x35;
    *(uint8_t*)0x7fff001fed7d = 0xfb;
    *(uint8_t*)0x7fff001fed7c = 0x93;
    *(uint8_t*)0x7fff001fed7b = 0x7f;
    *(uint8_t*)0x7fff001fed7a = 0x1a;
    *(uint8_t*)0x7fff001fed79 = 0xbc;
    *(uint64_t*)0x7fff001fed78 = v5850;

    // 0x18103f1f9: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5885;

    // 0x18103f21b: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x31;
    *(uint8_t*)0x7fff001fed8e = 0x83;
    *(uint8_t*)0x7fff001fed8d = 0x8f;
    *(uint8_t*)0x7fff001fed8c = 0xcb;
    *(uint8_t*)0x7fff001fed8b = 0x8b;
    *(uint8_t*)0x7fff001fed8a = 0x4;
    *(uint8_t*)0x7fff001fed89 = 0xe7;
    *(uint64_t*)0x7fff001fed88 = v5920;

    // 0x18103f236: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5953;

    // 0x18103f277: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6025;

    // 0x18103f28a: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t207;
    *(uint8_t*)0x7fff001fee06 = t208;
    *(uint8_t*)0x7fff001fee05 = t209;
    *(uint8_t*)0x7fff001fee04 = t210;
    *(uint8_t*)0x7fff001fee03 = t211;
    *(uint8_t*)0x7fff001fee02 = t212;
    *(uint8_t*)0x7fff001fee01 = t213;
    *(uint64_t*)0x7fff001fee00 = v6057;

    // 0x18103f2d5: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6140;

    // 0x18103f310: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x2c;
    *(uint8_t*)0x7fff001fede6 = 0xca;
    *(uint8_t*)0x7fff001fede5 = 0x63;
    *(uint8_t*)0x7fff001fede4 = 0xed;
    *(uint8_t*)0x7fff001fede3 = 0xf7;
    *(uint8_t*)0x7fff001fede2 = 0x5f;
    *(uint8_t*)0x7fff001fede1 = 0xb1;
    *(uint64_t*)0x7fff001fede0 = v6215;

    // 0x18103f32f: mov qword ptr [rax], r10
    *(uint8_t*)0x7fff001fee47 = 0x30;
    *(uint8_t*)0x7fff001fee46 = 0xc3;
    *(uint8_t*)0x7fff001fee45 = 0xf7;
    *(uint8_t*)0x7fff001fee44 = 0xc0;
    *(uint8_t*)0x7fff001fee43 = 0xdb;
    *(uint8_t*)0x7fff001fee42 = 0xd6;
    *(uint8_t*)0x7fff001fee41 = 0x55;
    *(uint64_t*)0x7fff001fee40 = v6260;

    // 0x18103f332: mov qword ptr [rax + 0x38], r12
    *(uint8_t*)0x7fff001fee7f = t214;
    *(uint8_t*)0x7fff001fee7e = t215;
    *(uint8_t*)0x7fff001fee7d = t216;
    *(uint8_t*)0x7fff001fee7c = t217;
    *(uint8_t*)0x7fff001fee7b = t218;
    *(uint8_t*)0x7fff001fee7a = t219;
    *(uint8_t*)0x7fff001fee79 = t220;
    *(uint64_t*)0x7fff001fee78 = v6250;

    // 0x18103f3a2: mov qword ptr [rax + 0x78], r10
    *(uint8_t*)0x7fff001feebf = t221;
    *(uint8_t*)0x7fff001feebe = t222;
    *(uint8_t*)0x7fff001feebd = t223;
    *(uint8_t*)0x7fff001feebc = t224;
    *(uint8_t*)0x7fff001feebb = t225;
    *(uint8_t*)0x7fff001feeba = t226;
    *(uint8_t*)0x7fff001feeb9 = t227;
    *(uint64_t*)0x7fff001feeb8 = v6418;

    // 0x18103f431: mov qword ptr [rax + 0x80], r13
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x75;
    *(uint8_t*)0x7fff001feec2 = 0xb8;
    *(uint8_t*)0x7fff001feec1 = 0xe9;
    *(uint64_t*)0x7fff001feec0 = v6594;

    // 0x18103f4a9: mov qword ptr [rax + 0xa0], rdx
    *(uint8_t*)0x7fff001feee7 = t228;
    *(uint8_t*)0x7fff001feee6 = t229;
    *(uint8_t*)0x7fff001feee5 = t230;
    *(uint8_t*)0x7fff001feee4 = t231;
    *(uint8_t*)0x7fff001feee3 = t232;
    *(uint8_t*)0x7fff001feee2 = t233;
    *(uint8_t*)0x7fff001feee1 = t234;
    *(uint64_t*)0x7fff001feee0 = v6740;

    // 0x18103f4bd: mov qword ptr [rdi + 0xc8], r9
    *(uint8_t*)0x7fff001fef0f = t235;
    *(uint8_t*)0x7fff001fef0e = t236;
    *(uint8_t*)0x7fff001fef0d = t237;
    *(uint8_t*)0x7fff001fef0c = t238;
    *(uint8_t*)0x7fff001fef0b = t239;
    *(uint8_t*)0x7fff001fef0a = t240;
    *(uint8_t*)0x7fff001fef09 = t241;
    *(uint64_t*)0x7fff001fef08 = v6771;

    // 0x18103f501: mov qword ptr [r9 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t242;
    *(uint8_t*)0x7fff001fef36 = t243;
    *(uint8_t*)0x7fff001fef35 = t244;
    *(uint8_t*)0x7fff001fef34 = t245;
    *(uint8_t*)0x7fff001fef33 = t246;
    *(uint8_t*)0x7fff001fef32 = t247;
    *(uint8_t*)0x7fff001fef31 = t248;
    *(uint64_t*)0x7fff001fef30 = v6860;

    // 0x18103f537: mov qword ptr [r9 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x48;
    *(uint8_t*)0x7fff001fefb6 = 0x49;
    *(uint8_t*)0x7fff001fefb5 = 0xff;
    *(uint8_t*)0x7fff001fefb4 = 0x45;
    *(uint8_t*)0x7fff001fefb3 = 0xc7;
    *(uint8_t*)0x7fff001fefb2 = 0x9d;
    *(uint8_t*)0x7fff001fefb1 = 0x29;
    *(uint64_t*)0x7fff001fefb0 = v6925;

    // 0x18103f556: mov qword ptr [r9 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x60;
    *(uint8_t*)0x7fff001fefde = 0xe4;
    *(uint8_t*)0x7fff001fefdd = 0x6f;
    *(uint8_t*)0x7fff001fefdc = 0x77;
    *(uint8_t*)0x7fff001fefdb = 0x90;
    *(uint8_t*)0x7fff001fefda = 0x2;
    *(uint8_t*)0x7fff001fefd9 = 0xf6;
    *(uint64_t*)0x7fff001fefd8 = v6954;

    // 0x1803eeb57: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xeb;
    *(uint64_t*)0x7fff001fee38 = 0x1803eeb5c;

    // 0x1803eeb64: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xeb;
    *(uint64_t*)0x7fff001feff8 = 0x1803eeb69;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t249;
    *(uint8_t*)0x7fff001feff6 = t250;
    *(uint8_t*)0x7fff001feff5 = t251;
    *(uint8_t*)0x7fff001feff4 = t252;
    *(uint8_t*)0x7fff001feff3 = t253;
    *(uint8_t*)0x7fff001feff2 = t254;
    *(uint8_t*)0x7fff001feff1 = t255;
    *(uint64_t*)0x7fff001feff0 = v7117;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t256;
    *(uint8_t*)0x7fff001fefee = t257;
    *(uint8_t*)0x7fff001fefed = t258;
    *(uint8_t*)0x7fff001fefec = t259;
    *(uint8_t*)0x7fff001fefeb = t260;
    *(uint8_t*)0x7fff001fefea = t261;
    *(uint8_t*)0x7fff001fefe9 = t262;
    *(uint64_t*)0x7fff001fefe8 = v7075;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t263;
    *(uint8_t*)0x7fff001fefe6 = t264;
    *(uint8_t*)0x7fff001fefe5 = t265;
    *(uint8_t*)0x7fff001fefe4 = t266;
    *(uint8_t*)0x7fff001fefe3 = t267;
    *(uint8_t*)0x7fff001fefe2 = t268;
    *(uint8_t*)0x7fff001fefe1 = t269;
    *(uint64_t*)0x7fff001fefe0 = v7109;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v7103;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t270;
```
