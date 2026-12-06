# Devirtualized pseudocode — chain adll_182220922

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x182220922` |
| seed | `0x190f071c892d91ea` |
| insns_emulated | `1128` |
| expected_insns | `1037` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18005c69d)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18005c69d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 987 |
| raw mem_writes | 1438 |
| stmts after lifting | 2425 |
| constant-only writes before fold | 1621 |
| constant-only writes after fold  | 1621 |
| byte-stores coalesced | 146 |
| stmts killed by DCE | 820 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.07 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x8b49c41cd1dd4635
   rdx = 0x5dce13093684db1f
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18005c69d
```

## CSE common sub-expressions

```
    t1 = (v2844 - v2859)
    t2 = (v3420 - v2859)
    t3 = (v4003 - v2859)
    t4 = (v2859 - v4001)
    t5 = (v4039 - v4032)
    t6 = (v4055 + v4047)
    t7 = (v4080 - v4065)
    t8 = (v4096 + v4088)
    t9 = (v4032 + v4001)
   t10 = (v4106 + v4065)
   t11 = (v4114 + v4122)
   t12 = (v5743 - v5395)
   t13 = (v5753 + v5395)
   t14 = (v5772 - v5757)
   t15 = -(v5799)
   t16 = (v5826 - v5770)
   t17 = (v6052 - v6050)
   t18 = (v6054 - v6043)
   t19 = (v6070 + v6062)
   t20 = (v6271 + v5828)
   t21 = (v6289 + v5828)
   t22 = (v6293 - v6301)
   t23 = (v6324 + v6316)
   t24 = (v6345 - v6259)
   t25 = (v6347 - v6113)
   t26 = (v6365 + v6357)
   t27 = (v6367 - v6430)
   t28 = (v6553 - v6516)
   t29 = (v6072 - v6215)
   t30 = (v6678 - v6670)
   t31 = (v6688 + v6680)
   t32 = (v6971 * v6973)
   t33 = (v6973 - v6990)
   t34 = (v7002 + v6990)
   t35 = (v7008 - v7006)
   t36 = (v6992 - v7041)
   t37 = (v7475 - v7477)
   t38 = (v7495 + v7487)
   t39 = (v7497 - v7505)
   t40 = (v7630 + v7638)
   t41 = (v7678 + v7477)
   t42 = (v7694 + v7505)
   t43 = (v7785 + v7793)
   t44 = (v8005 - v8007)
   t45 = (v8009 - v4017)
   t46 = (v8017 - v7085)
   t47 = (v8037 + v7085)
   t48 = (v7085 + v8007)
   t49 = -(v8063)
   t50 = (v8079 + v8055)
   t51 = (v8408 * v8406)
   t52 = (v8414 >> 0x20)
   t53 = (v8423 >> 0x3c)
   t54 = (v8416 >> (zext<64>(extract<7:0>(v8425)) & 0x3f))
   t55 = (v8432 ^ v8410)
   t56 = (v8439 * v8406)
   t57 = (v8446 ^ v8298)
   t58 = (v8457 * v8450)
   t59 = (v8463 ^ v8459)
   t60 = (v8450 * v8480)
   t61 = (v8486 ^ v8482)
   t62 = (v8505 * v8404)
   t63 = extract<127:64>((zext<?>(v8505) * 0x5be7f683))
   t64 = extract<63:0>(bvudiv(concat(v8508, v8507), 0x0))
   t65 = extract<63:0>(bvurem(concat(v8508, v8507), 0x0))
   t66 = extract<63:56>(v2056)
   t67 = extract<55:48>(v2056)
   t68 = extract<47:40>(v2056)
   t69 = extract<39:32>(v2056)
   t70 = extract<31:24>(v2056)
   t71 = extract<23:16>(v2056)
   t72 = extract<15:8>(v2056)
   t73 = extract<63:56>(v2055)
   t74 = extract<55:48>(v2055)
   t75 = extract<47:40>(v2055)
   t76 = extract<39:32>(v2055)
   t77 = extract<31:24>(v2055)
   t78 = extract<23:16>(v2055)
   t79 = extract<15:8>(v2055)
   t80 = extract<63:56>(v2049)
   t81 = extract<55:48>(v2049)
   t82 = extract<47:40>(v2049)
   t83 = extract<39:32>(v2049)
   t84 = extract<31:24>(v2049)
   t85 = extract<23:16>(v2049)
   t86 = extract<15:8>(v2049)
   t87 = extract<63:56>(v2053)
   t88 = extract<55:48>(v2053)
   t89 = extract<47:40>(v2053)
   t90 = extract<39:32>(v2053)
   t91 = extract<31:24>(v2053)
   t92 = extract<23:16>(v2053)
   t93 = extract<15:8>(v2053)
   t94 = extract<63:56>(v2054)
   t95 = extract<55:48>(v2054)
   t96 = extract<47:40>(v2054)
   t97 = extract<39:32>(v2054)
   t98 = extract<31:24>(v2054)
   t99 = extract<23:16>(v2054)
  t100 = extract<15:8>(v2054)
  t101 = extract<63:56>(v2050)
  t102 = extract<55:48>(v2050)
  t103 = extract<47:40>(v2050)
  t104 = extract<39:32>(v2050)
  t105 = extract<31:24>(v2050)
  t106 = extract<23:16>(v2050)
  t107 = extract<15:8>(v2050)
  t108 = extract<63:56>(v2059)
  t109 = extract<55:48>(v2059)
  t110 = extract<47:40>(v2059)
  t111 = extract<39:32>(v2059)
  t112 = extract<31:24>(v2059)
  t113 = extract<23:16>(v2059)
  t114 = extract<15:8>(v2059)
  t115 = extract<63:56>(v2058)
  t116 = extract<55:48>(v2058)
  t117 = extract<47:40>(v2058)
  t118 = extract<39:32>(v2058)
  t119 = extract<31:24>(v2058)
  t120 = extract<23:16>(v2058)
  t121 = extract<15:8>(v2058)
  t122 = extract<63:56>(v2057)
  t123 = extract<55:48>(v2057)
  t124 = extract<47:40>(v2057)
  t125 = extract<39:32>(v2057)
  t126 = extract<31:24>(v2057)
  t127 = extract<23:16>(v2057)
  t128 = extract<15:8>(v2057)
  t129 = extract<63:56>(v2048)
  t130 = extract<55:48>(v2048)
  t131 = extract<47:40>(v2048)
  t132 = extract<39:32>(v2048)
  t133 = extract<31:24>(v2048)
  t134 = extract<23:16>(v2048)
  t135 = extract<15:8>(v2048)
  t136 = extract<63:56>(v2051)
  t137 = extract<55:48>(v2051)
  t138 = extract<47:40>(v2051)
  t139 = extract<39:32>(v2051)
  t140 = extract<31:24>(v2051)
  t141 = extract<23:16>(v2051)
  t142 = extract<15:8>(v2051)
  t143 = extract<63:56>(v2805)
  t144 = extract<55:48>(v2805)
  t145 = extract<47:40>(v2805)
  t146 = extract<39:32>(v2805)
  t147 = extract<31:24>(v2805)
  t148 = extract<23:16>(v2805)
  t149 = extract<15:8>(v2805)
  t150 = extract<63:56>(v2831)
  t151 = extract<55:48>(v2831)
  t152 = extract<47:40>(v2831)
  t153 = extract<39:32>(v2831)
  t154 = extract<31:24>(v2831)
  t155 = extract<23:16>(v2831)
  t156 = extract<15:8>(v2831)
  t157 = extract<63:56>(v2844)
  t158 = extract<55:48>(v2844)
  t159 = extract<47:40>(v2844)
  t160 = extract<39:32>(v2844)
  t161 = extract<31:24>(v2844)
  t162 = extract<23:16>(v2844)
  t163 = extract<15:8>(v2844)
  t164 = extract<63:56>(v2947)
  t165 = extract<55:48>(v2947)
  t166 = extract<47:40>(v2947)
  t167 = extract<39:32>(v2947)
  t168 = extract<31:24>(v2947)
  t169 = extract<23:16>(v2947)
  t170 = extract<15:8>(v2947)
  t171 = extract<63:56>(v2960)
  t172 = extract<55:48>(v2960)
  t173 = extract<47:40>(v2960)
  t174 = extract<39:32>(v2960)
  t175 = extract<31:24>(v2960)
  t176 = extract<23:16>(v2960)
  t177 = extract<15:8>(v2960)
  t178 = extract<63:56>(v2973)
  t179 = extract<55:48>(v2973)
  t180 = extract<47:40>(v2973)
  t181 = extract<39:32>(v2973)
  t182 = extract<31:24>(v2973)
  t183 = extract<23:16>(v2973)
  t184 = extract<15:8>(v2973)
  t185 = extract<63:56>(v2986)
  t186 = extract<55:48>(v2986)
  t187 = extract<47:40>(v2986)
  t188 = extract<39:32>(v2986)
  t189 = extract<31:24>(v2986)
  t190 = extract<23:16>(v2986)
  t191 = extract<15:8>(v2986)
  t192 = extract<63:56>(v3012)
  t193 = extract<55:48>(v3012)
  t194 = extract<47:40>(v3012)
  t195 = extract<39:32>(v3012)
  t196 = extract<31:24>(v3012)
  t197 = extract<23:16>(v3012)
  t198 = extract<15:8>(v3012)
  t199 = extract<63:56>(v3025)
  t200 = extract<55:48>(v3025)
  t201 = extract<47:40>(v3025)
  t202 = extract<39:32>(v3025)
  t203 = extract<31:24>(v3025)
  t204 = extract<23:16>(v3025)
  t205 = extract<15:8>(v3025)
  t206 = extract<63:56>(v5757)
  t207 = extract<55:48>(v5757)
  t208 = extract<47:40>(v5757)
  t209 = extract<39:32>(v5757)
  t210 = extract<31:24>(v5757)
  t211 = extract<23:16>(v5757)
  t212 = extract<15:8>(v5757)
  t213 = extract<63:56>(v5807)
  t214 = extract<55:48>(v5807)
  t215 = extract<47:40>(v5807)
  t216 = extract<39:32>(v5807)
  t217 = extract<31:24>(v5807)
  t218 = extract<23:16>(v5807)
  t219 = extract<15:8>(v5807)
  t220 = extract<63:56>(v6301)
  t221 = extract<55:48>(v6301)
  t222 = extract<47:40>(v6301)
  t223 = extract<39:32>(v6301)
  t224 = extract<31:24>(v6301)
  t225 = extract<23:16>(v6301)
  t226 = extract<15:8>(v6301)
  t227 = extract<63:56>(v6326)
  t228 = extract<55:48>(v6326)
  t229 = extract<47:40>(v6326)
  t230 = extract<39:32>(v6326)
  t231 = extract<31:24>(v6326)
  t232 = extract<23:16>(v6326)
  t233 = extract<15:8>(v6326)
  t234 = extract<63:56>(v6453)
  t235 = extract<55:48>(v6453)
  t236 = extract<47:40>(v6453)
  t237 = extract<39:32>(v6453)
  t238 = extract<31:24>(v6453)
  t239 = extract<23:16>(v6453)
  t240 = extract<15:8>(v6453)
  t241 = extract<63:56>(v6606)
  t242 = extract<55:48>(v6606)
  t243 = extract<47:40>(v6606)
  t244 = extract<39:32>(v6606)
  t245 = extract<31:24>(v6606)
  t246 = extract<23:16>(v6606)
  t247 = extract<15:8>(v6606)
  t248 = extract<63:56>(v6975)
  t249 = extract<55:48>(v6975)
  t250 = extract<47:40>(v6975)
  t251 = extract<39:32>(v6975)
  t252 = extract<31:24>(v6975)
  t253 = extract<23:16>(v6975)
  t254 = extract<15:8>(v6975)
  t255 = extract<63:56>(v7022)
  t256 = extract<55:48>(v7022)
  t257 = extract<47:40>(v7022)
  t258 = extract<39:32>(v7022)
  t259 = extract<31:24>(v7022)
  t260 = extract<23:16>(v7022)
  t261 = extract<15:8>(v7022)
  t262 = extract<63:56>(v7041)
  t263 = extract<55:48>(v7041)
  t264 = extract<47:40>(v7041)
  t265 = extract<39:32>(v7041)
  t266 = extract<31:24>(v7041)
  t267 = extract<23:16>(v7041)
  t268 = extract<15:8>(v7041)
  t269 = extract<63:56>(v7642)
  t270 = extract<55:48>(v7642)
  t271 = extract<47:40>(v7642)
  t272 = extract<39:32>(v7642)
  t273 = extract<31:24>(v7642)
  t274 = extract<23:16>(v7642)
  t275 = extract<15:8>(v7642)
  t276 = extract<63:56>(v7710)
  t277 = extract<55:48>(v7710)
  t278 = extract<47:40>(v7710)
  t279 = extract<39:32>(v7710)
  t280 = extract<31:24>(v7710)
  t281 = extract<23:16>(v7710)
  t282 = extract<15:8>(v7710)
  t283 = extract<63:56>(v7797)
  t284 = extract<55:48>(v7797)
  t285 = extract<47:40>(v7797)
  t286 = extract<39:32>(v7797)
  t287 = extract<31:24>(v7797)
  t288 = extract<23:16>(v7797)
  t289 = extract<15:8>(v7797)
  t290 = extract<63:56>(v8083)
  t291 = extract<55:48>(v8083)
  t292 = extract<47:40>(v8083)
  t293 = extract<39:32>(v8083)
  t294 = extract<31:24>(v8083)
  t295 = extract<23:16>(v8083)
  t296 = extract<15:8>(v8083)
  t297 = extract<63:56>(v8334)
  t298 = extract<55:48>(v8334)
  t299 = extract<47:40>(v8334)
  t300 = extract<39:32>(v8334)
  t301 = extract<31:24>(v8334)
  t302 = extract<23:16>(v8334)
  t303 = extract<15:8>(v8334)
  t304 = extract<63:56>(v8324)
  t305 = extract<55:48>(v8324)
  t306 = extract<47:40>(v8324)
  t307 = extract<39:32>(v8324)
  t308 = extract<31:24>(v8324)
  t309 = extract<23:16>(v8324)
  t310 = extract<15:8>(v8324)
  t311 = extract<63:56>(v8290)
  t312 = extract<55:48>(v8290)
  t313 = extract<47:40>(v8290)
  t314 = extract<39:32>(v8290)
  t315 = extract<31:24>(v8290)
  t316 = extract<23:16>(v8290)
  t317 = extract<15:8>(v8290)
  t318 = (v8346 & v8465)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18221a0f4: pop rax
    rax = v2497;

    // 0x18221a122: pop rbx
    rbx = v2056;

    // 0x18221a123: pop rax
    rax = v2598;

    // 0x1800c74da: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18226477c: mov rbp, rsp
    rbp = v2770;

    // 0x182264786: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x182264791: mov rax, qword ptr [r12 + 8]
    rax = v2056;

    // 0x1822647a3: mov rax, qword ptr [r12 + 0x30]
    rax = v2049;

    // 0x1822647af: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x1822647b8: mov rax, qword ptr [r12 + 0x198]
    rax = v2731;

    // 0x1822647c7: sub rdi, rcx
    rdi = t1;

    // 0x18226480c: imul rdi, r9
    rdi = v2861;

    // 0x182264814: mov rdx, qword ptr [r12 + 0x38]
    rdx = v2053;

    // 0x18226481d: mov rsi, qword ptr [r12 + 0x68]
    rsi = v2050;

    // 0x182264829: mov rsi, qword ptr [r12 + 0xd8]
    rsi = v2059;

    // 0x182264835: mov rsi, qword ptr [r12 + 0x130]
    rsi = v2057;

    // 0x182264844: mov rsi, qword ptr [r12 + 0x148]
    rsi = v2484;

    // 0x182264850: mov rsi, qword ptr [r12 + 0x160]
    rsi = v2048;

    // 0x18226485f: mov rsi, qword ptr [r12 + 0x168]
    rsi = v2051;

    // 0x18226486e: mov rsi, qword ptr [r12 + 0x188]
    rsi = v2598;

    // 0x182264876: mov r13, qword ptr [r12 + 0x190]
    r13 = v2652;

    // 0x182264894: mov r15, rdi
    r15 = v3042;

    // 0x1822648b6: or r11, r15
    r11 = v3057;

    // 0x1822648b9: mov r15, rdi
    r15 = v3042;

    // 0x1822648dd: or r10, r11
    r10 = v3157;

    // 0x1822648f1: mov r11, rcx
    r11 = v2859;

    // 0x1822648f7: imul r11, r14
    r11 = v3193;

    // 0x18226490a: or rdi, rbx
    rdi = v3184;

    // 0x182264950: mov rdx, r8
    rdx = v2886;

    // 0x182264953: imul r15, r8
    r15 = v3294;

    // 0x18226495a: imul rdi, r8
    rdi = v3258;

    // 0x18226497c: mov r8, rax
    r8 = v2857;

    // 0x1822649a3: imul r11, rdx
    r11 = v3390;

    // 0x1822649aa: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2805;

    // 0x1822649ae: sub rdi, rcx
    rdi = t2;

    // 0x1822649b1: imul rdi, r9
    rdi = v3422;

    // 0x1822649c6: mov rdi, rcx
    rdi = v2859;

    // 0x1822649dc: imul r10, r14
    r10 = v3474;

    // 0x182264a0d: imul rbx, rdx
    rbx = v3513;

    // 0x182264a2e: mov r9, r8
    r9 = v3367;

    // 0x182264a34: mov r8, rax
    r8 = v3562;

    // 0x182264a48: mov r15, rax
    r15 = v3603;

    // 0x182264a7c: imul r15, rdx
    r15 = v3611;

    // 0x182264a97: imul r10, r14
    r10 = v3652;

    // 0x182264adf: imul rbx, rax
    rbx = v3767;

    // 0x182264b09: imul r15, rdx
    r15 = v3806;

    // 0x182264b1d: mov r11, rsi
    r11 = v3038;

    // 0x182264b23: mov r12, rbx
    r12 = v3844;

    // 0x182264b3b: mov r11, rbx
    r11 = v3876;

    // 0x182264b3e: imul r11, r14
    r11 = v3895;

    // 0x182264b62: imul r15, rdx
    r15 = v3928;

    // 0x182264b81: add r11, r15
    r11 = v3936;

    // 0x182264b92: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2947;

    // 0x182264b96: mov r10, rdi
    r10 = v4001;

    // 0x182264b99: sub r10, rcx
    r10 = t3;

    // 0x182264b9c: imul r10, qword ptr [rbp - 0x48]
    r10 = v4005;

    // 0x182264ba1: mov rax, qword ptr [r10 + rcx]
    rax = v3412;

    // 0x182264bb9: sub rcx, rdi
    rcx = t4;

    // 0x182264bbc: sub rcx, r13
    rcx = t5;

    // 0x182264bc9: add r10, rcx
    r10 = t6;

    // 0x182264bcc: imul r10, r14
    r10 = v4057;

    // 0x182264bdd: mov r8, r9
    r8 = v3578;

    // 0x182264be3: sub rcx, r10
    rcx = t7;

    // 0x182264bf0: add r11, rcx
    r11 = t8;

    // 0x182264bf3: add r13, rdi
    r13 = t9;

    // 0x182264bf6: add r13, r10
    r13 = t10;

    // 0x182264bf9: imul r11, rdx
    r11 = v4098;

    // 0x182264bfd: add r13, r11
    r13 = t11;

    // 0x182264c0a: mov rax, qword ptr [rbp - 0x28]
    rax = v2818;

    // 0x182264c0e: mov r11, rax
    r11 = v4136;

    // 0x182264c18: mov rcx, r11
    rcx = v4147;

    // 0x182264c1f: mov r10, r11
    r10 = v4147;

    // 0x182264c33: mov r15, rax
    r15 = v4136;

    // 0x182264c36: mov rdx, rax
    rdx = v4136;

    // 0x182264c40: mov rcx, r15
    rcx = v4189;

    // 0x182264c47: mov rax, r15
    rax = v4189;

    // 0x182264c69: mov rbx, rdx
    rbx = v4180;

    // 0x182264c73: mov rcx, rbx
    rcx = v4251;

    // 0x182264c7a: mov r9, rbx
    r9 = v4251;

    // 0x182264c98: mov rbx, rdx
    rbx = v4180;

    // 0x182264ca2: mov rcx, rbx
    rcx = v4309;

    // 0x182264ca9: mov r15, rbx
    r15 = v4309;

    // 0x182264d00: mov r15, rdx
    r15 = v4180;

    // 0x182264d0a: mov rcx, r15
    rcx = v4429;

    // 0x182264d11: mov r12, r15
    r12 = v4429;

    // 0x182264d4a: mov rbx, rsi
    rbx = v3038;

    // 0x182264d4d: xor rbx, r11
    rbx = v4508;

    // 0x182264d54: mov rcx, rbx
    rcx = v4519;

    // 0x182264d5b: mov r10, rbx
    r10 = v4519;

    // 0x182264d6f: mov rdx, rsi
    rdx = v3038;

    // 0x182264d72: xor rdx, r15
    rdx = v4548;

    // 0x182264d79: mov rcx, rdx
    rcx = v4559;

    // 0x182264d80: mov r12, rdx
    r12 = v4559;

    // 0x182264db2: mov r11, rsi
    r11 = v3038;

    // 0x182264db5: xor r11, rdx
    r11 = v4626;

    // 0x182264dbc: mov rcx, r11
    rcx = v4637;

    // 0x182264dc3: mov r15, r11
    r15 = v4637;

    // 0x182264deb: mov rdi, r8
    rdi = v4078;

    // 0x182264e03: sub r11, r9
    r11 = v4730;

    // 0x182264e06: imul r11, rax
    r11 = v4732;

    // 0x182264e1a: mov r15, rsi
    r15 = v3038;

    // 0x182264e1d: xor r15, rbx
    r15 = v4753;

    // 0x182264e24: mov rcx, r15
    rcx = v4764;

    // 0x182264e2b: mov r12, r15
    r12 = v4764;

    // 0x182264e54: mov r15, rax
    r15 = v4835;

    // 0x182264e61: mov rbx, rsi
    rbx = v3038;

    // 0x182264e64: xor rbx, rdx
    rbx = v4839;

    // 0x182264e6b: mov rcx, rbx
    rcx = v4850;

    // 0x182264e72: mov rax, rbx
    rax = v4850;

    // 0x182264e9b: add r11, r9
    r11 = v4740;

    // 0x182264e9e: mov rcx, rax
    rcx = v4910;

    // 0x182264eb5: add r8, r11
    r8 = v4928;

    // 0x182264ec2: mov rbx, rsi
    rbx = v3038;

    // 0x182264ec5: xor rbx, r11
    rbx = v4968;

    // 0x182264ecc: mov rcx, rbx
    rcx = v4979;

    // 0x182264ed3: mov r10, rbx
    r10 = v4979;

    // 0x182264ee7: mov r15, rsi
    r15 = v3038;

    // 0x182264eea: xor r15, rdx
    r15 = v5008;

    // 0x182264ef1: mov rcx, r15
    rcx = v5019;

    // 0x182264ef8: mov r9, r15
    r9 = v5019;

    // 0x182264f2a: mov r10, rsi
    r10 = v3038;

    // 0x182264f2d: xor r10, rdx
    r10 = v5086;

    // 0x182264f34: mov rcx, r10
    rcx = v5097;

    // 0x182264f3b: mov rbx, r10
    rbx = v5097;

    // 0x182264f5e: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3714;

    // 0x182264f7c: imul r14, rax
    r14 = v5166;

    // 0x182264f90: mov r10, rsi
    r10 = v3038;

    // 0x182264f93: xor r10, rdx
    r10 = v5200;

    // 0x182264f9a: mov rcx, r10
    rcx = v5211;

    // 0x182264fa1: mov r11, r10
    r11 = v5211;

    // 0x182264fca: mov rdi, rax
    rdi = v5282;

    // 0x182264fd7: xor rsi, rdx
    rsi = v5286;

    // 0x182264fde: mov rcx, rsi
    rcx = v5295;

    // 0x182264fe5: mov rax, rsi
    rax = v5295;

    // 0x182264ff4: mov r15, rdi
    r15 = v5326;

    // 0x18226500f: mov rdi, rax
    rdi = v5357;

    // 0x182265022: mov r12, qword ptr [rbp - 0x28]
    r12 = v2818;

    // 0x182265026: mov r10, r12
    r10 = v5395;

    // 0x182265030: mov rcx, r10
    rcx = v5406;

    // 0x182265037: mov r9, r10
    r9 = v5406;

    // 0x18226505f: mov r10, r12
    r10 = v5395;

    // 0x182265069: mov rcx, r10
    rcx = v5467;

    // 0x182265070: mov rdi, r10
    rdi = v5467;

    // 0x18226508e: mov r10, r12
    r10 = v5395;

    // 0x182265098: mov rcx, r10
    rcx = v5525;

    // 0x18226509f: mov rbx, r10
    rbx = v5525;

    // 0x1822650a6: shr rbx, cl
    rbx = v5540;

    // 0x1822650da: mov r9, r12
    r9 = v5395;

    // 0x1822650e4: mov rcx, r9
    rcx = v5608;

    // 0x1822650eb: mov r10, r9
    r10 = v5608;

    // 0x182265110: mov rax, qword ptr [rbp - 0x20]
    rax = v4078;

    // 0x182265119: lea r9, [r14 + rdx]
    r9 = v5187;

    // 0x182265137: imul r10, rax
    r10 = v5691;

    // 0x182265147: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2973;

    // 0x18226514b: sub rsi, r12
    rsi = t12;

    // 0x18226514e: imul rsi, qword ptr [rbp - 0x40]
    rsi = v5745;

    // 0x182265153: lea r11, [rsi + r12]
    r11 = t13;

    // 0x18226515e: mov rax, r12
    rax = v5395;

    // 0x182265161: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v2831;

    // 0x182265168: sub rcx, r11
    rcx = t14;

    // 0x18226516b: mov r12, qword ptr [rbp - 0x120]
    r12 = v4881;

    // 0x18226517d: add rsi, rcx
    rsi = v5753;

    // 0x182265180: neg rsi
    rsi = t15;

    // 0x182265187: mov r15, rsi
    r15 = v5807;

    // 0x18226518a: sub r15, rax
    r15 = t16;

    // 0x18226519f: mov rsi, rax
    rsi = v5770;

    // 0x1822651b3: mov rcx, rsi
    rcx = v5864;

    // 0x1822651ba: mov r11, rsi
    r11 = v5864;

    // 0x1822651d2: mov rax, qword ptr [rbp - 0x18]
    rax = v5730;

    // 0x1822651ee: mov rcx, r11
    rcx = v5928;

    // 0x1822651f7: sub rcx, rdx
    rcx = v5956;

    // 0x182265225: add rcx, rdx
    rcx = v6008;

    // 0x182265236: mov rax, qword ptr [rbp - 0x20]
    rax = v4078;

    // 0x18226523d: mov r10, qword ptr [rbp - 0x60]
    r10 = v2999;

    // 0x182265241: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2805;

    // 0x182265245: sub rcx, r10
    rcx = t17;

    // 0x182265248: sub rcx, rbx
    rcx = t18;

    // 0x182265255: add r14, rcx
    r14 = t19;

    // 0x182265265: mov r9, rcx
    r9 = v6082;

    // 0x18226529e: or rax, r12
    rax = v5782;

    // 0x1822652a1: mov rcx, rax
    rcx = v6147;

    // 0x1822652b0: add rbx, rcx
    rbx = v6043;

    // 0x1822652d4: mov rbx, qword ptr [rbp - 0x150]
    rbx = v5174;

    // 0x1822652db: imul rdi, rbx
    rdi = v6191;

    // 0x1822652f7: mov r9, r10
    r9 = v6050;

    // 0x18226530a: add r10, r15
    r10 = t20;

    // 0x18226531b: add rdi, r15
    rdi = t21;

    // 0x18226531e: imul r10, rbx
    r10 = v6279;

    // 0x182265329: sub rdi, r10
    rdi = t22;

    // 0x182265336: add r8, rdi
    r8 = t23;

    // 0x18226533d: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2844;

    // 0x182265341: sub rdi, r9
    rdi = t24;

    // 0x182265344: mov r8, r9
    r8 = v6259;

    // 0x182265347: sub rdi, rsi
    rdi = t25;

    // 0x182265354: add r9, rdi
    r9 = t26;

    // 0x18226535b: lea r10, [rsi + rax]
    r10 = v6113;

    // 0x182265363: mov rdi, rdx
    rdi = v6122;

    // 0x182265386: imul r10, rbx
    r10 = v6404;

    // 0x182265391: sub r9, r10
    r9 = t27;

    // 0x182265394: sub r9, rax
    r9 = v6445;

    // 0x18226539e: add rax, rdi
    rax = v6422;

    // 0x1822653a8: sub rdi, r13
    rdi = v6422;

    // 0x1822653ab: mov r10, qword ptr [rbp - 0x40]
    r10 = v4712;

    // 0x1822653af: imul rdi, r10
    rdi = v6491;

    // 0x1822653ba: add r13, rdi
    r13 = v6501;

    // 0x1822653c4: mov rsi, r8
    rsi = v6355;

    // 0x1822653cd: mov rax, qword ptr [rbp - 0xb0]
    rax = v2960;

    // 0x1822653d4: sub rax, r13
    rax = t28;

    // 0x1822653e2: sub rsi, rax
    rsi = v6545;

    // 0x1822653f2: mov r11, rax
    r11 = v6588;

    // 0x1822653f5: sub r14, qword ptr [rbp - 0x20]
    r14 = t29;

    // 0x1822653f9: sub r14, rcx
    r14 = v6598;

    // 0x182265403: mov rax, qword ptr [rbp - 0x50]
    rax = v6160;

    // 0x182265407: add rcx, rax
    rcx = v6625;

    // 0x182265411: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3562;

    // 0x182265425: imul rdx, r10
    rdx = v6658;

    // 0x18226542c: mov rax, qword ptr [rbp - 0x88]
    rax = v3012;

    // 0x182265433: sub rax, rdi
    rax = t30;

    // 0x182265440: add r15, rax
    r15 = t31;

    // 0x18226544d: mov rsi, r8
    rsi = v6355;

    // 0x18226547d: add rax, r8
    rax = v6355;

    // 0x1822654a0: sub rsi, r15
    rsi = v6777;

    // 0x1822654b0: imul r8, rbx
    r8 = v6799;

    // 0x1822654b4: mov rcx, rdi
    rcx = v6670;

    // 0x1822654b7: add rcx, r15
    rcx = v6811;

    // 0x1822654d1: add r15, rdx
    r15 = v6666;

    // 0x1822654d4: mov rdx, qword ptr [rbp - 0x158]
    rdx = v5326;

    // 0x1822654e6: mov rax, qword ptr [rbp - 0xa8]
    rax = v3603;

    // 0x1822654f3: sub rax, rsi
    rax = v6893;

    // 0x1822654f6: mov rdi, qword ptr [rbp - 0x160]
    rdi = v5699;

    // 0x1822654fd: imul rax, rdi
    rax = v6901;

    // 0x18226550b: sub rcx, rsi
    rcx = v6926;

    // 0x18226552c: mov r9, qword ptr [rbp - 0x90]
    r9 = v2986;

    // 0x182265533: imul rax, r9
    rax = t32;

    // 0x18226553e: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4017;

    // 0x182265545: sub r9, rcx
    r9 = t33;

    // 0x182265548: mov rax, r9
    rax = v6992;

    // 0x18226554b: imul rax, r10
    rax = v7000;

    // 0x18226554f: lea rsi, [rax + rcx]
    rsi = t34;

    // 0x182265553: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3025;

    // 0x18226555a: sub rcx, rsi
    rcx = t35;

    // 0x182265561: add rsi, rcx
    rsi = v7006;

    // 0x18226556b: add rcx, rax
    rcx = v7002;

    // 0x182265575: mov rsi, rbx
    rsi = v6213;

    // 0x182265578: imul r11, rbx
    r11 = v6596;

    // 0x182265583: sub r9, rcx
    r9 = t36;

    // 0x182265586: imul r9, rbx
    r9 = v7077;

    // 0x1822655a3: add r8, rax
    r8 = v7095;

    // 0x1822655a6: imul r8, r10
    r8 = v7097;

    // 0x1822655cc: sub rax, r8
    rax = v7120;

    // 0x1822655dc: imul r8, rbx
    r8 = v7163;

    // 0x1822655e0: mov r13, r8
    r13 = v7171;

    // 0x1822655ed: or rsi, r12
    rsi = v7188;

    // 0x1822655f0: mov r8, r12
    r8 = v5782;

    // 0x1822655f3: mov rbx, rdx
    rbx = v6866;

    // 0x1822655f6: or rsi, rdx
    rsi = v7195;

    // 0x1822655f9: imul rsi, qword ptr [rbp - 0x80]
    rsi = v3876;

    // 0x1822655fe: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3844;

    // 0x182265605: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3360;

    // 0x18226561c: imul r12, rdi
    r12 = v7239;

    // 0x182265624: mov r11, rdi
    r11 = v6909;

    // 0x182265637: mov rcx, qword ptr [rbp - 0x180]
    rcx = v4374;

    // 0x18226563e: mov rdx, qword ptr [rbp - 0x178]
    rdx = v4910;

    // 0x182265659: add rdi, rcx
    rdi = v7282;

    // 0x18226565c: mov rcx, qword ptr [rbp - 0x170]
    rcx = v5357;

    // 0x182265673: mov r12, rbx
    r12 = v7204;

    // 0x18226567e: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v5928;

    // 0x182265688: sub rcx, rdx
    rcx = v7355;

    // 0x1822656b3: sub rax, rcx
    rax = v7381;

    // 0x1822656c3: mov rcx, r11
    rcx = v7262;

    // 0x1822656c6: imul r13, r11
    r13 = v7424;

    // 0x1822656da: mov rbx, rdx
    rbx = v7448;

    // 0x1822656dd: mov rax, qword ptr [rbp - 0x10]
    rax = v6326;

    // 0x1822656e9: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5807;

    // 0x1822656ed: mov r11, qword ptr [rbp - 0x148]
    r11 = v6301;

    // 0x1822656f4: sub rdx, r11
    rdx = t37;

    // 0x1822656f7: sub rdx, rax
    rdx = v7479;

    // 0x1822656fa: mov rax, qword ptr [rbp - 0x30]
    rax = v5838;

    // 0x1822656fe: add rax, rdx
    rax = t38;

    // 0x182265701: imul rdx, rcx
    rdx = v7487;

    // 0x182265705: sub rax, rdx
    rax = t39;

    // 0x182265708: mov r8, qword ptr [rbp - 0x18]
    r8 = v5899;

    // 0x182265714: mov rax, qword ptr [rbp - 8]
    rax = v6952;

    // 0x18226572c: mov r14, r10
    r14 = v7566;

    // 0x182265737: or r8, rcx
    r8 = v7432;

    // 0x18226573a: mov r10, qword ptr [rbp - 0x108]
    r10 = v6627;

    // 0x182265745: mov rax, qword ptr [rbp - 0x68]
    rax = v6240;

    // 0x18226574d: mov rcx, qword ptr [rbp - 0x110]
    rcx = v6606;

    // 0x182265754: sub rcx, rax
    rcx = v7610;

    // 0x182265757: add r10, rax
    r10 = v7596;

    // 0x182265767: imul rcx, r8
    rcx = v7612;

    // 0x18226576b: add rax, rcx
    rax = t40;

    // 0x18226576e: mov rbx, qword ptr [rbp - 0x1a0]
    rbx = v2673;

    // 0x182265775: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6020;

    // 0x182265780: mov rax, qword ptr [rbp - 0xa0]
    rax = v5784;

    // 0x182265787: add rax, qword ptr [rbp - 0x168]
    rax = v5757;

    // 0x18226578e: add rax, r11
    rax = t41;

    // 0x182265791: add rax, qword ptr [rbp - 0x10]
    rax = v7686;

    // 0x182265795: add rax, rdx
    rax = t42;

    // 0x182265798: add rax, qword ptr [rbp - 0x30]
    rax = v7702;

    // 0x1822657a0: mov rax, qword ptr [rbp - 0x50]
    rax = v6702;

    // 0x1822657a8: mov rdx, qword ptr [rbp - 0x130]
    rdx = v6430;

    // 0x1822657b2: mov rcx, rax
    rcx = v7741;

    // 0x1822657c2: mov rcx, qword ptr [rbp - 0x128]
    rcx = v6472;

    // 0x1822657d0: mov rdx, qword ptr [rbp - 0x140]
    rdx = v6453;

    // 0x1822657d7: sub rdx, rax
    rdx = v7775;

    // 0x1822657da: add rcx, rax
    rcx = v7763;

    // 0x1822657dd: imul rdx, r8
    rdx = v7777;

    // 0x1822657e1: add rcx, rdx
    rcx = t43;

    // 0x1822657e8: mov rdx, qword ptr [rbp - 0x118]
    rdx = v6516;

    // 0x1822657ef: mov r10, qword ptr [rbp - 0x58]
    r10 = v6719;

    // 0x1822657f6: mov rax, qword ptr [rbp - 0xb0]
    rax = v6563;

    // 0x1822657fd: sub r10, rax
    r10 = v7820;

    // 0x182265800: mov r11, qword ptr [rbp - 0xf0]
    r11 = v7062;

    // 0x182265817: add rdx, rax
    rdx = v7816;

    // 0x18226581a: add rax, qword ptr [rbp - 0x138]
    rax = v6501;

    // 0x18226582b: add rdx, rcx
    rdx = v7874;

    // 0x18226582e: add rax, rcx
    rax = v7882;

    // 0x182265834: imul rax, r8
    rax = v7910;

    // 0x18226583f: mov rax, qword ptr [rbp - 0x88]
    rax = v6744;

    // 0x182265858: add r15, qword ptr [rbp - 0x100]
    r15 = v7962;

    // 0x182265866: add r15, qword ptr [rbp - 8]
    r15 = v7978;

    // 0x182265871: mov rax, qword ptr [rbp - 0xf8]
    rax = v6975;

    // 0x182265878: mov r10, qword ptr [rbp - 0xb8]
    r10 = v7041;

    // 0x18226587f: sub rax, r10
    rax = t44;

    // 0x182265882: sub rax, qword ptr [rbp - 0xc0]
    rax = t45;

    // 0x182265889: sub rax, r9
    rax = t46;

    // 0x182265890: mov rcx, qword ptr [rbp - 0x90]
    rcx = v7022;

    // 0x182265897: add rcx, r9
    rcx = t47;

    // 0x18226589a: add r9, r10
    r9 = t48;

    // 0x18226589d: add rcx, rax
    rcx = v8039;

    // 0x1822658a0: add r9, rax
    r9 = v8047;

    // 0x1822658a3: neg r9
    r9 = t49;

    // 0x1822658a6: imul r9, r8
    r9 = v8071;

    // 0x1822658aa: add r9, rcx
    r9 = t50;

    // 0x1822658bb: add rsi, qword ptr [rbp - 0x40]
    rsi = v7247;

    // 0x1822658bf: add rsi, qword ptr [rbp - 0x78]
    rsi = v8110;

    // 0x1822658d1: add rdi, qword ptr [rbp - 0x80]
    rdi = v8137;

    // 0x1822658e2: add rax, r14
    rax = v8155;

    // 0x1822658fb: add rax, qword ptr [rbp - 0x190]
    rax = v3040;

    // 0x182265909: add rax, qword ptr [rbp - 0xe0]
    rax = v8196;

    // 0x182265917: add rax, qword ptr [rbp - 0x98]
    rax = v8212;

    // 0x182265921: add rax, qword ptr [rbp - 0x38]
    rax = v8228;

    // 0x182265936: mov r12, rbx
    r12 = v7650;

    // 0x182265940: pop rbp
    rbp = v2057;

    // 0x18221eba4: mov rsp, r12
    rsp = v8262;

    // 0x18221a20d: mov rbx, qword ptr [rsp + 0x10]
    rbx = v7642;

    // 0x18221a212: mov r12, qword ptr [rsp + 0x18]
    r12 = 0x600000000400;

    // 0x18221a217: movups xmm7, xmmword ptr [rsp + 0x20]
    zmm7 = 0x0;

    // 0x18221a21c: mov r15, qword ptr [rsp + 0x30]
    r15 = v2055;

    // 0x18221a221: mov rdx, qword ptr [rsp + 0x38]
    rdx = v7710;

    // 0x18221a226: mov r13, qword ptr [rsp + 0x40]
    r13 = v2053;

    // 0x18221a22b: movups xmm0, xmmword ptr [rsp + 0x48]
    zmm0 = 0x0;

    // 0x18221a230: mov r14, qword ptr [rsp + 0x58]
    r14 = v7797;

    // 0x18221a235: movups xmm14, xmmword ptr [rsp + 0x60]
    zmm14 = 0x0;

    // 0x18221a23b: mov r8, qword ptr [rsp + 0x70]
    r8 = v7922;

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
    rcx = v7986;

    // 0x18221a2d4: mov r9, qword ptr [rsp + 0x170]
    r9 = v8083;

    // 0x18221a2dc: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x18221a2e4: mov rax, qword ptr [rsp + 0x190]
    rax = v8118;

    // 0x18005c624: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18005c625: mov r10, rcx
    r10 = v8344;

    // 0x18005c632: mov rsi, rdx
    rsi = v8298;

    // 0x18005c635: imul rsi, r11
    rsi = t51;

    // 0x18005c639: mov rax, rsi
    rax = v8410;

    // 0x18005c63c: shr rax, 0x20
    rax = t52;

    // 0x18005c640: mov rcx, rsi
    rcx = v8410;

    // 0x18005c643: shr rcx, 0x3c
    rcx = t53;

    // 0x18005c647: shr rax, cl
    rax = t54;

    // 0x18005c64a: xor rax, rsi
    rax = t55;

    // 0x18005c64d: imul rax, r11
    rax = t56;

    // 0x18005c651: xor rax, rdx
    rax = t57;

    // 0x18005c65e: imul rdx, rax
    rdx = t58;

    // 0x18005c66c: xor rcx, rdx
    rcx = t59;

    // 0x18005c67e: imul rax, rdx
    rax = t60;

    // 0x18005c68c: xor rsi, rax
    rsi = t61;

    // 0x18005c68f: mov r11, rcx
    r11 = v8465;

    // 0x18005c697: mov rax, r11
    rax = v8495;

    // 0x18005c69a: mul r10
    rax = t62;
    rdx = t63;

    // 0x18005c69d: div r8
    rax = t64;
    rdx = t65;

    // 0x18221a000: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fee4f = t66;
    *(uint8_t*)0x7fff001fee4e = t67;
    *(uint8_t*)0x7fff001fee4d = t68;
    *(uint8_t*)0x7fff001fee4c = t69;
    *(uint8_t*)0x7fff001fee4b = t70;
    *(uint8_t*)0x7fff001fee4a = t71;
    *(uint8_t*)0x7fff001fee49 = t72;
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
    *(uint8_t*)0x7fff001fee6f = t73;
    *(uint8_t*)0x7fff001fee6e = t74;
    *(uint8_t*)0x7fff001fee6d = t75;
    *(uint8_t*)0x7fff001fee6c = t76;
    *(uint8_t*)0x7fff001fee6b = t77;
    *(uint8_t*)0x7fff001fee6a = t78;
    *(uint8_t*)0x7fff001fee69 = t79;
    *(uint64_t*)0x7fff001fee68 = v2055;

    // 0x18221a014: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fee77 = t80;
    *(uint8_t*)0x7fff001fee76 = t81;
    *(uint8_t*)0x7fff001fee75 = t82;
    *(uint8_t*)0x7fff001fee74 = t83;
    *(uint8_t*)0x7fff001fee73 = t84;
    *(uint8_t*)0x7fff001fee72 = t85;
    *(uint8_t*)0x7fff001fee71 = t86;
    *(uint64_t*)0x7fff001fee70 = v2049;

    // 0x18221a019: mov qword ptr [rsp + 0x40], r13
    *(uint8_t*)0x7fff001fee7f = t87;
    *(uint8_t*)0x7fff001fee7e = t88;
    *(uint8_t*)0x7fff001fee7d = t89;
    *(uint8_t*)0x7fff001fee7c = t90;
    *(uint8_t*)0x7fff001fee7b = t91;
    *(uint8_t*)0x7fff001fee7a = t92;
    *(uint8_t*)0x7fff001fee79 = t93;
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
    *(uint8_t*)0x7fff001fee97 = t94;
    *(uint8_t*)0x7fff001fee96 = t95;
    *(uint8_t*)0x7fff001fee95 = t96;
    *(uint8_t*)0x7fff001fee94 = t97;
    *(uint8_t*)0x7fff001fee93 = t98;
    *(uint8_t*)0x7fff001fee92 = t99;
    *(uint8_t*)0x7fff001fee91 = t100;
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
    *(uint8_t*)0x7fff001feeaf = t101;
    *(uint8_t*)0x7fff001feeae = t102;
    *(uint8_t*)0x7fff001feead = t103;
    *(uint8_t*)0x7fff001feeac = t104;
    *(uint8_t*)0x7fff001feeab = t105;
    *(uint8_t*)0x7fff001feeaa = t106;
    *(uint8_t*)0x7fff001feea9 = t107;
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
    *(uint8_t*)0x7fff001fef1f = t108;
    *(uint8_t*)0x7fff001fef1e = t109;
    *(uint8_t*)0x7fff001fef1d = t110;
    *(uint8_t*)0x7fff001fef1c = t111;
    *(uint8_t*)0x7fff001fef1b = t112;
    *(uint8_t*)0x7fff001fef1a = t113;
    *(uint8_t*)0x7fff001fef19 = t114;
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
    *(uint8_t*)0x7fff001fef5f = t115;
    *(uint8_t*)0x7fff001fef5e = t116;
    *(uint8_t*)0x7fff001fef5d = t117;
    *(uint8_t*)0x7fff001fef5c = t118;
    *(uint8_t*)0x7fff001fef5b = t119;
    *(uint8_t*)0x7fff001fef5a = t120;
    *(uint8_t*)0x7fff001fef59 = t121;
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
    *(uint8_t*)0x7fff001fef77 = t122;
    *(uint8_t*)0x7fff001fef76 = t123;
    *(uint8_t*)0x7fff001fef75 = t124;
    *(uint8_t*)0x7fff001fef74 = t125;
    *(uint8_t*)0x7fff001fef73 = t126;
    *(uint8_t*)0x7fff001fef72 = t127;
    *(uint8_t*)0x7fff001fef71 = t128;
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
    *(uint8_t*)0x7fff001fefa7 = t129;
    *(uint8_t*)0x7fff001fefa6 = t130;
    *(uint8_t*)0x7fff001fefa5 = t131;
    *(uint8_t*)0x7fff001fefa4 = t132;
    *(uint8_t*)0x7fff001fefa3 = t133;
    *(uint8_t*)0x7fff001fefa2 = t134;
    *(uint8_t*)0x7fff001fefa1 = t135;
    *(uint64_t*)0x7fff001fefa0 = v2048;

    // 0x18221a0d9: mov qword ptr [rsp + 0x170], r9
    *(uint8_t*)0x7fff001fefaf = t136;
    *(uint8_t*)0x7fff001fefae = t137;
    *(uint8_t*)0x7fff001fefad = t138;
    *(uint8_t*)0x7fff001fefac = t139;
    *(uint8_t*)0x7fff001fefab = t140;
    *(uint8_t*)0x7fff001fefaa = t141;
    *(uint8_t*)0x7fff001fefa9 = t142;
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
    *(uint64_t*)0x7fff001fee28 = v2598;

    // 0x18221a109: push rbx
    *(uint8_t*)0x7fff001fee27 = t66;
    *(uint8_t*)0x7fff001fee26 = t67;
    *(uint8_t*)0x7fff001fee25 = t68;
    *(uint8_t*)0x7fff001fee24 = t69;
    *(uint8_t*)0x7fff001fee23 = t70;
    *(uint8_t*)0x7fff001fee22 = t71;
    *(uint8_t*)0x7fff001fee21 = t72;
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

    // 0x182220939: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1800c74eb: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1800c74fc: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18226477b: push rbp
    *(uint8_t*)0x7fff001fee37 = t122;
    *(uint8_t*)0x7fff001fee36 = t123;
    *(uint8_t*)0x7fff001fee35 = t124;
    *(uint8_t*)0x7fff001fee34 = t125;
    *(uint8_t*)0x7fff001fee33 = t126;
    *(uint8_t*)0x7fff001fee32 = t127;
    *(uint8_t*)0x7fff001fee31 = t128;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18226478a: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0xca;
    *(uint8_t*)0x7fff001fed6e = 0xd9;
    *(uint8_t*)0x7fff001fed6d = 0x70;
    *(uint8_t*)0x7fff001fed6c = 0xf8;
    *(uint8_t*)0x7fff001fed6b = 0xd0;
    *(uint8_t*)0x7fff001fed6a = 0xa;
    *(uint8_t*)0x7fff001fed69 = 0x60;
    *(uint64_t*)0x7fff001fed68 = v2792;

    // 0x182264796: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t143;
    *(uint8_t*)0x7fff001fee26 = t144;
    *(uint8_t*)0x7fff001fee25 = t145;
    *(uint8_t*)0x7fff001fee24 = t146;
    *(uint8_t*)0x7fff001fee23 = t147;
    *(uint8_t*)0x7fff001fee22 = t148;
    *(uint8_t*)0x7fff001fee21 = t149;
    *(uint64_t*)0x7fff001fee20 = v2805;

    // 0x18226479f: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v2818;

    // 0x1822647a8: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t150;
    *(uint8_t*)0x7fff001fed96 = t151;
    *(uint8_t*)0x7fff001fed95 = t152;
    *(uint8_t*)0x7fff001fed94 = t153;
    *(uint8_t*)0x7fff001fed93 = t154;
    *(uint8_t*)0x7fff001fed92 = t155;
    *(uint8_t*)0x7fff001fed91 = t156;
    *(uint64_t*)0x7fff001fed90 = v2831;

    // 0x1822647b4: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t157;
    *(uint8_t*)0x7fff001fedc6 = t158;
    *(uint8_t*)0x7fff001fedc5 = t159;
    *(uint8_t*)0x7fff001fedc4 = t160;
    *(uint8_t*)0x7fff001fedc3 = t161;
    *(uint8_t*)0x7fff001fedc2 = t162;
    *(uint8_t*)0x7fff001fedc1 = t163;
    *(uint64_t*)0x7fff001fedc0 = v2844;

    // 0x1822647d7: cmp rax, rdx
    *(bytes<0>*)<sym> = 0x27249a5b9f4c0532;

    // 0x1822647eb: cmp rax, rdx
    *(bytes<0>*)<sym> = 0x96119983af761fa4;

    // 0x1822647fc: cmp rax, rdx
    *(bytes<0>*)<sym> = 0x96119983af761fa3;

    // 0x182264810: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v2930;

    // 0x182264819: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t164;
    *(uint8_t*)0x7fff001fee06 = t165;
    *(uint8_t*)0x7fff001fee05 = t166;
    *(uint8_t*)0x7fff001fee04 = t167;
    *(uint8_t*)0x7fff001fee03 = t168;
    *(uint8_t*)0x7fff001fee02 = t169;
    *(uint8_t*)0x7fff001fee01 = t170;
    *(uint64_t*)0x7fff001fee00 = v2947;

    // 0x182264822: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t171;
    *(uint8_t*)0x7fff001fed86 = t172;
    *(uint8_t*)0x7fff001fed85 = t173;
    *(uint8_t*)0x7fff001fed84 = t174;
    *(uint8_t*)0x7fff001fed83 = t175;
    *(uint8_t*)0x7fff001fed82 = t176;
    *(uint8_t*)0x7fff001fed81 = t177;
    *(uint64_t*)0x7fff001fed80 = v2960;

    // 0x182264831: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t178;
    *(uint8_t*)0x7fff001fedfe = t179;
    *(uint8_t*)0x7fff001fedfd = t180;
    *(uint8_t*)0x7fff001fedfc = t181;
    *(uint8_t*)0x7fff001fedfb = t182;
    *(uint8_t*)0x7fff001fedfa = t183;
    *(uint8_t*)0x7fff001fedf9 = t184;
    *(uint64_t*)0x7fff001fedf8 = v2973;

    // 0x18226483d: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t185;
    *(uint8_t*)0x7fff001feda6 = t186;
    *(uint8_t*)0x7fff001feda5 = t187;
    *(uint8_t*)0x7fff001feda4 = t188;
    *(uint8_t*)0x7fff001feda3 = t189;
    *(uint8_t*)0x7fff001feda2 = t190;
    *(uint8_t*)0x7fff001feda1 = t191;
    *(uint64_t*)0x7fff001feda0 = v2986;

    // 0x18226484c: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v2999;

    // 0x182264858: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t192;
    *(uint8_t*)0x7fff001fedae = t193;
    *(uint8_t*)0x7fff001fedad = t194;
    *(uint8_t*)0x7fff001fedac = t195;
    *(uint8_t*)0x7fff001fedab = t196;
    *(uint8_t*)0x7fff001fedaa = t197;
    *(uint8_t*)0x7fff001feda9 = t198;
    *(uint64_t*)0x7fff001feda8 = v3012;

    // 0x182264867: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t199;
    *(uint8_t*)0x7fff001fed7e = t200;
    *(uint8_t*)0x7fff001fed7d = t201;
    *(uint8_t*)0x7fff001fed7c = t202;
    *(uint8_t*)0x7fff001fed7b = t203;
    *(uint8_t*)0x7fff001fed7a = t204;
    *(uint8_t*)0x7fff001fed79 = t205;
    *(uint64_t*)0x7fff001fed78 = v3025;

    // 0x18226489b: mov qword ptr [rbp - 0x1a0], r12
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x7f;
    *(uint8_t*)0x7fff001fec94 = 0xff;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x1f;
    *(uint8_t*)0x7fff001fec91 = 0xee;
    *(uint64_t*)0x7fff001fec90 = v2673;

    // 0x1822648a8: cmp r11d, r10d
    *(bytes<0>*)<sym> = 0x18;

    // 0x1822648c0: cmp ebx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1822648ff: cmp rbx, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x18226495e: mov qword ptr [rdi + r10], rbx
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x82;
    *(uint8_t*)0x1a = 0x1d;
    *(uint8_t*)0x19 = 0x3b;
    *(uint64_t*)0x18 = v3326;

    // 0x18226497f: mov qword ptr [rbp - 0x98], r10
    *(uint64_t*)0x7fff001fed98 = v3360;

    // 0x1822649b5: mov qword ptr [rdi + rcx], r10
    *(uint8_t*)0x7 = 0xb;
    *(uint8_t*)0x6 = 0xfe;
    *(uint8_t*)0x5 = 0x2e;
    *(uint8_t*)0x4 = 0x3d;
    *(uint8_t*)0x3 = 0xfd;
    *(uint8_t*)0x2 = 0x14;
    *(uint8_t*)0x1 = 0xdd;
    *(uint64_t*)0x0 = v3412;

    // 0x182264a03: mov qword ptr [rbp - 0x190], r13
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x1;
    *(uint8_t*)0x7fff001feca3 = 0x7f;
    *(uint8_t*)0x7fff001feca2 = 0xff;
    *(uint8_t*)0x7fff001feca1 = 0xbd;
    *(uint64_t*)0x7fff001feca0 = v3040;

    // 0x182264a37: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3562;

    // 0x182264a4b: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v3603;

    // 0x182264a8d: mov qword ptr [rbp - 0x198], rdi
    *(uint8_t*)0x7fff001fec9f = 0x42;
    *(uint8_t*)0x7fff001fec9e = 0xa5;
    *(uint8_t*)0x7fff001fec9d = 0x9c;
    *(uint8_t*)0x7fff001fec9c = 0xea;
    *(uint8_t*)0x7fff001fec9b = 0xc1;
    *(uint8_t*)0x7fff001fec9a = 0x94;
    *(uint8_t*)0x7fff001fec99 = 0xc6;
    *(uint64_t*)0x7fff001fec98 = v3666;

    // 0x182264aa7: cmp r9, r12
    *(bytes<0>*)<sym> = 0x8535fd89d806eae8;

    // 0x182264aad: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3714;

    // 0x182264abb: mov qword ptr [r12 + r11], r15
    *(uint8_t*)0x1821d3bc7 = 0x0;
    *(uint8_t*)0x1821d3bc6 = 0x0;
    *(uint8_t*)0x1821d3bc5 = 0x0;
    *(uint8_t*)0x1821d3bc4 = 0x0;
    *(uint8_t*)0x1821d3bc3 = 0x5b;
    *(uint8_t*)0x1821d3bc2 = 0xe7;
    *(uint8_t*)0x1821d3bc1 = 0xf6;
    *(uint64_t*)0x1821d3bc0 = v3685;

    // 0x182264b26: mov qword ptr [rbp - 0x78], rbx
    *(uint64_t*)0x7fff001fedb8 = v3844;

    // 0x182264b37: mov qword ptr [rbp - 0x80], rbx
    *(uint64_t*)0x7fff001fedb0 = v3876;

    // 0x182264b66: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v3320;

    // 0x182264b77: mov qword ptr [rbp - 0x188], rbx
    *(uint8_t*)0x7fff001fecaf = 0x9b;
    *(uint8_t*)0x7fff001fecae = 0x99;
    *(uint8_t*)0x7fff001fecad = 0xda;
    *(uint8_t*)0x7fff001fecac = 0xee;
    *(uint8_t*)0x7fff001fecab = 0xef;
    *(uint8_t*)0x7fff001fecaa = 0x3d;
    *(uint8_t*)0x7fff001feca9 = 0x8f;
    *(uint64_t*)0x7fff001feca8 = v3953;

    // 0x182264b8e: mov qword ptr [rbx + r10], r11
    *(uint8_t*)0x1821d3bcf = 0x0;
    *(uint8_t*)0x1821d3bce = 0x0;
    *(uint8_t*)0x1821d3bcd = 0x0;
    *(uint8_t*)0x1821d3bcc = 0x0;
    *(uint8_t*)0x1821d3bcb = 0x68;
    *(uint8_t*)0x1821d3bca = 0xea;
    *(uint8_t*)0x1821d3bc9 = 0xd7;
    *(uint64_t*)0x1821d3bc8 = v3980;

    // 0x182264ba5: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0xb;
    *(uint8_t*)0x7fff001fed76 = 0xfe;
    *(uint8_t*)0x7fff001fed75 = 0x2e;
    *(uint8_t*)0x7fff001fed74 = 0x3d;
    *(uint8_t*)0x7fff001fed73 = 0xfd;
    *(uint8_t*)0x7fff001fed72 = 0x14;
    *(uint8_t*)0x7fff001fed71 = 0xdd;
    *(uint64_t*)0x7fff001fed70 = v4017;

    // 0x182264cda: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x32;
    *(uint8_t*)0x7fff001fecb6 = 0x3a;
    *(uint8_t*)0x7fff001fecb5 = 0x46;
    *(uint8_t*)0x7fff001fecb4 = 0x81;
    *(uint8_t*)0x7fff001fecb3 = 0xb1;
    *(uint8_t*)0x7fff001fecb2 = 0x66;
    *(uint8_t*)0x7fff001fecb1 = 0xf5;
    *(uint64_t*)0x7fff001fecb0 = v4374;

    // 0x182264d2f: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x1b047b995f1abe2f;

    // 0x182264d3c: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4490;

    // 0x182264dee: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v4078;

    // 0x182264df5: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4712;

    // 0x182264e4e: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x7d32832968025671;

    // 0x182264e83: mov qword ptr [rbp - 0x120], r15
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4881;

    // 0x182264e94: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0xc3;
    *(uint8_t*)0x7fff001fecbe = 0x33;
    *(uint8_t*)0x7fff001fecbd = 0xf8;
    *(uint8_t*)0x7fff001fecbc = 0xea;
    *(uint8_t*)0x7fff001fecbb = 0x75;
    *(uint8_t*)0x7fff001fecba = 0x8f;
    *(uint8_t*)0x7fff001fecb9 = 0x33;
    *(uint64_t*)0x7fff001fecb8 = v4910;

    // 0x182264f75: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v5174;

    // 0x182264fc4: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xe3090a7f774e2ee3;

    // 0x182264ff7: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v5326;

    // 0x182265008: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x6a;
    *(uint8_t*)0x7fff001fecc6 = 0xf;
    *(uint8_t*)0x7fff001fecc5 = 0x2d;
    *(uint8_t*)0x7fff001fecc4 = 0x99;
    *(uint8_t*)0x7fff001fecc3 = 0xdb;
    *(uint8_t*)0x7fff001fecc2 = 0x3;
    *(uint8_t*)0x7fff001fecc1 = 0x3e;
    *(uint64_t*)0x7fff001fecc0 = v5357;

    // 0x182265130: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v5699;

    // 0x182265143: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5730;

    // 0x182265157: mov qword ptr [rbp - 0x168], r11
    *(uint8_t*)0x7fff001feccf = t206;
    *(uint8_t*)0x7fff001fecce = t207;
    *(uint8_t*)0x7fff001feccd = t208;
    *(uint8_t*)0x7fff001feccc = t209;
    *(uint8_t*)0x7fff001feccb = t210;
    *(uint8_t*)0x7fff001fecca = t211;
    *(uint8_t*)0x7fff001fecc9 = t212;
    *(uint64_t*)0x7fff001fecc8 = v5757;

    // 0x182265176: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5784;

    // 0x182265183: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t213;
    *(uint8_t*)0x7fff001fedfe = t214;
    *(uint8_t*)0x7fff001fedfd = t215;
    *(uint8_t*)0x7fff001fedfc = t216;
    *(uint8_t*)0x7fff001fedfb = t217;
    *(uint8_t*)0x7fff001fedfa = t218;
    *(uint8_t*)0x7fff001fedf9 = t219;
    *(uint64_t*)0x7fff001fedf8 = v5807;

    // 0x18226519b: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v5838;

    // 0x1822651d9: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5899;

    // 0x1822651e7: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0xa4;
    *(uint8_t*)0x7fff001fed66 = 0x2a;
    *(uint8_t*)0x7fff001fed65 = 0x57;
    *(uint8_t*)0x7fff001fed64 = 0xc3;
    *(uint8_t*)0x7fff001fed63 = 0xe5;
    *(uint8_t*)0x7fff001fed62 = 0x8d;
    *(uint8_t*)0x7fff001fed61 = 0xe1;
    *(uint64_t*)0x7fff001fed60 = v5928;

    // 0x182265228: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x73;
    *(uint8_t*)0x7fff001fee0e = 0x1e;
    *(uint8_t*)0x7fff001fee0d = 0xc3;
    *(uint8_t*)0x7fff001fee0c = 0x89;
    *(uint8_t*)0x7fff001fee0b = 0xa9;
    *(uint8_t*)0x7fff001fee0a = 0x17;
    *(uint8_t*)0x7fff001fee09 = 0xf7;
    *(uint64_t*)0x7fff001fee08 = v6020;

    // 0x182265268: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v6082;

    // 0x1822652ac: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v6160;

    // 0x1822652df: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0xe8;
    *(uint8_t*)0x7fff001fee16 = 0x97;
    *(uint8_t*)0x7fff001fee15 = 0xf5;
    *(uint8_t*)0x7fff001fee14 = 0x56;
    *(uint8_t*)0x7fff001fee13 = 0x9;
    *(uint8_t*)0x7fff001fee12 = 0xda;
    *(uint8_t*)0x7fff001fee11 = 0x7b;
    *(uint64_t*)0x7fff001fee10 = v6215;

    // 0x1822652f3: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x57;
    *(uint8_t*)0x7fff001fedce = 0xc4;
    *(uint8_t*)0x7fff001fedcd = 0x4a;
    *(uint8_t*)0x7fff001fedcc = 0xb7;
    *(uint8_t*)0x7fff001fedcb = 0xf;
    *(uint8_t*)0x7fff001fedca = 0x76;
    *(uint8_t*)0x7fff001fedc9 = 0x8c;
    *(uint64_t*)0x7fff001fedc8 = v6240;

    // 0x182265322: mov qword ptr [rbp - 0x148], r10
    *(uint8_t*)0x7fff001fecef = t220;
    *(uint8_t*)0x7fff001fecee = t221;
    *(uint8_t*)0x7fff001feced = t222;
    *(uint8_t*)0x7fff001fecec = t223;
    *(uint8_t*)0x7fff001feceb = t224;
    *(uint8_t*)0x7fff001fecea = t225;
    *(uint8_t*)0x7fff001fece9 = t226;
    *(uint64_t*)0x7fff001fece8 = v6301;

    // 0x182265339: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t227;
    *(uint8_t*)0x7fff001fee26 = t228;
    *(uint8_t*)0x7fff001fee25 = t229;
    *(uint8_t*)0x7fff001fee24 = t230;
    *(uint8_t*)0x7fff001fee23 = t231;
    *(uint8_t*)0x7fff001fee22 = t232;
    *(uint8_t*)0x7fff001fee21 = t233;
    *(uint64_t*)0x7fff001fee20 = v6326;

    // 0x18226535f: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0xb;
    *(uint8_t*)0x7fff001fedc6 = 0xf7;
    *(uint8_t*)0x7fff001fedc5 = 0xb8;
    *(uint8_t*)0x7fff001fedc4 = 0x4a;
    *(uint8_t*)0x7fff001fedc3 = 0x57;
    *(uint8_t*)0x7fff001fedc2 = 0x7;
    *(uint8_t*)0x7fff001fedc1 = 0xe0;
    *(uint64_t*)0x7fff001fedc0 = v6379;

    // 0x18226538a: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = 0x12;
    *(uint8_t*)0x7fff001fed06 = 0xed;
    *(uint8_t*)0x7fff001fed05 = 0x4;
    *(uint8_t*)0x7fff001fed04 = 0x3a;
    *(uint8_t*)0x7fff001fed03 = 0x31;
    *(uint8_t*)0x7fff001fed02 = 0xbc;
    *(uint8_t*)0x7fff001fed01 = 0x4;
    *(uint64_t*)0x7fff001fed00 = v6430;

    // 0x182265397: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = t234;
    *(uint8_t*)0x7fff001fecf6 = t235;
    *(uint8_t*)0x7fff001fecf5 = t236;
    *(uint8_t*)0x7fff001fecf4 = t237;
    *(uint8_t*)0x7fff001fecf3 = t238;
    *(uint8_t*)0x7fff001fecf2 = t239;
    *(uint8_t*)0x7fff001fecf1 = t240;
    *(uint64_t*)0x7fff001fecf0 = v6453;

    // 0x1822653a1: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x87;
    *(uint8_t*)0x7fff001fed0e = 0xb1;
    *(uint8_t*)0x7fff001fed0d = 0xf8;
    *(uint8_t*)0x7fff001fed0c = 0xf8;
    *(uint8_t*)0x7fff001fed0b = 0x64;
    *(uint8_t*)0x7fff001fed0a = 0x1b;
    *(uint8_t*)0x7fff001fed09 = 0x95;
    *(uint64_t*)0x7fff001fed08 = v6472;

    // 0x1822653b3: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0x87;
    *(uint8_t*)0x7fff001fecfe = 0xb1;
    *(uint8_t*)0x7fff001fecfd = 0xf8;
    *(uint8_t*)0x7fff001fecfc = 0xf8;
    *(uint8_t*)0x7fff001fecfb = 0x64;
    *(uint8_t*)0x7fff001fecfa = 0x1b;
    *(uint8_t*)0x7fff001fecf9 = 0x95;
    *(uint64_t*)0x7fff001fecf8 = v6501;

    // 0x1822653bd: mov qword ptr [rbp - 0x118], r13
    *(uint8_t*)0x7fff001fed1f = 0x87;
    *(uint8_t*)0x7fff001fed1e = 0xb1;
    *(uint8_t*)0x7fff001fed1d = 0xf8;
    *(uint8_t*)0x7fff001fed1c = 0xf8;
    *(uint8_t*)0x7fff001fed1b = 0x64;
    *(uint8_t*)0x7fff001fed1a = 0x1b;
    *(uint8_t*)0x7fff001fed19 = 0x95;
    *(uint64_t*)0x7fff001fed18 = v6516;

    // 0x1822653db: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6563;

    // 0x1822653fc: mov qword ptr [rbp - 0x110], r14
    *(uint8_t*)0x7fff001fed27 = t241;
    *(uint8_t*)0x7fff001fed26 = t242;
    *(uint8_t*)0x7fff001fed25 = t243;
    *(uint8_t*)0x7fff001fed24 = t244;
    *(uint8_t*)0x7fff001fed23 = t245;
    *(uint8_t*)0x7fff001fed22 = t246;
    *(uint8_t*)0x7fff001fed21 = t247;
    *(uint64_t*)0x7fff001fed20 = v6606;

    // 0x18226540a: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0xd5;
    *(uint8_t*)0x7fff001fed2e = 0xe;
    *(uint8_t*)0x7fff001fed2d = 0x92;
    *(uint8_t*)0x7fff001fed2c = 0x43;
    *(uint8_t*)0x7fff001fed2b = 0x2c;
    *(uint8_t*)0x7fff001fed2a = 0xd4;
    *(uint8_t*)0x7fff001fed29 = 0x55;
    *(uint64_t*)0x7fff001fed28 = v6627;

    // 0x182265454: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x82;
    *(uint8_t*)0x7fff001fede6 = 0x4b;
    *(uint8_t*)0x7fff001fede5 = 0xeb;
    *(uint8_t*)0x7fff001fede4 = 0xa1;
    *(uint8_t*)0x7fff001fede3 = 0xa5;
    *(uint8_t*)0x7fff001fede2 = 0x37;
    *(uint8_t*)0x7fff001fede1 = 0xa0;
    *(uint64_t*)0x7fff001fede0 = v6702;

    // 0x182265466: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x4a;
    *(uint8_t*)0x7fff001fedde = 0xaa;
    *(uint8_t*)0x7fff001feddd = 0x26;
    *(uint8_t*)0x7fff001feddc = 0xe6;
    *(uint8_t*)0x7fff001feddb = 0xa1;
    *(uint8_t*)0x7fff001fedda = 0x96;
    *(uint8_t*)0x7fff001fedd9 = 0x50;
    *(uint64_t*)0x7fff001fedd8 = v6719;

    // 0x182265480: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xf0;
    *(uint64_t*)0x7fff001feda8 = v6744;

    // 0x1822654bd: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0xe8;
    *(uint8_t*)0x7fff001fedd6 = 0x97;
    *(uint8_t*)0x7fff001fedd5 = 0xf5;
    *(uint8_t*)0x7fff001fedd4 = 0x56;
    *(uint8_t*)0x7fff001fedd3 = 0x9;
    *(uint8_t*)0x7fff001fedd2 = 0xda;
    *(uint8_t*)0x7fff001fedd1 = 0x7b;
    *(uint64_t*)0x7fff001fedd0 = v6807;

    // 0x1822654df: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v6868;

    // 0x182265501: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x9d;
    *(uint8_t*)0x7fff001fed8e = 0x19;
    *(uint8_t*)0x7fff001fed8d = 0xd;
    *(uint8_t*)0x7fff001fed8c = 0xc5;
    *(uint8_t*)0x7fff001fed8b = 0xad;
    *(uint8_t*)0x7fff001fed8a = 0xf8;
    *(uint8_t*)0x7fff001fed89 = 0xe4;
    *(uint64_t*)0x7fff001fed88 = v6911;

    // 0x18226551e: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v6952;

    // 0x182265537: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t248;
    *(uint8_t*)0x7fff001fed3e = t249;
    *(uint8_t*)0x7fff001fed3d = t250;
    *(uint8_t*)0x7fff001fed3c = t251;
    *(uint8_t*)0x7fff001fed3b = t252;
    *(uint8_t*)0x7fff001fed3a = t253;
    *(uint8_t*)0x7fff001fed39 = t254;
    *(uint64_t*)0x7fff001fed38 = v6975;

    // 0x182265564: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t255;
    *(uint8_t*)0x7fff001feda6 = t256;
    *(uint8_t*)0x7fff001feda5 = t257;
    *(uint8_t*)0x7fff001feda4 = t258;
    *(uint8_t*)0x7fff001feda3 = t259;
    *(uint8_t*)0x7fff001feda2 = t260;
    *(uint8_t*)0x7fff001feda1 = t261;
    *(uint64_t*)0x7fff001feda0 = v7022;

    // 0x18226556e: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t262;
    *(uint8_t*)0x7fff001fed7e = t263;
    *(uint8_t*)0x7fff001fed7d = t264;
    *(uint8_t*)0x7fff001fed7c = t265;
    *(uint8_t*)0x7fff001fed7b = t266;
    *(uint8_t*)0x7fff001fed7a = t267;
    *(uint8_t*)0x7fff001fed79 = t268;
    *(uint64_t*)0x7fff001fed78 = v7041;

    // 0x18226557c: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = 0x12;
    *(uint8_t*)0x7fff001fed46 = 0xed;
    *(uint8_t*)0x7fff001fed45 = 0x4;
    *(uint8_t*)0x7fff001fed44 = 0x3a;
    *(uint8_t*)0x7fff001fed43 = 0x31;
    *(uint8_t*)0x7fff001fed42 = 0xbc;
    *(uint8_t*)0x7fff001fed41 = 0x4;
    *(uint64_t*)0x7fff001fed40 = v7062;

    // 0x1822655aa: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x5d;
    *(uint8_t*)0x7fff001fed4e = 0xb1;
    *(uint8_t*)0x7fff001fed4d = 0x14;
    *(uint8_t*)0x7fff001fed4c = 0x4c;
    *(uint8_t*)0x7fff001fed4b = 0xd6;
    *(uint8_t*)0x7fff001fed4a = 0xf8;
    *(uint8_t*)0x7fff001fed49 = 0xd2;
    *(uint64_t*)0x7fff001fed48 = v7105;

    // 0x1822655c5: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v7138;

    // 0x1822655e3: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x9d;
    *(uint8_t*)0x7fff001fed5e = 0x25;
    *(uint8_t*)0x7fff001fed5d = 0x58;
    *(uint8_t*)0x7fff001fed5c = 0xbf;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x38;
    *(uint8_t*)0x7fff001fed59 = 0xa3;
    *(uint64_t*)0x7fff001fed58 = v7171;

    // 0x182265620: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0xb;
    *(uint8_t*)0x7fff001fedf6 = 0xfe;
    *(uint8_t*)0x7fff001fedf5 = 0x2e;
    *(uint8_t*)0x7fff001fedf4 = 0x3d;
    *(uint8_t*)0x7fff001fedf3 = 0xfd;
    *(uint8_t*)0x7fff001fedf2 = 0x14;
    *(uint8_t*)0x7fff001fedf1 = 0xdd;
    *(uint64_t*)0x7fff001fedf0 = v7247;

    // 0x18226567a: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7338;

    // 0x1822656ac: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7399;

    // 0x1822656e5: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7460;

    // 0x182265710: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7519;

    // 0x18226571c: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7536;

    // 0x182265724: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7551;

    // 0x182265733: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7572;

    // 0x182265779: mov qword ptr [rbx], rcx
    *(uint8_t*)0x7fff001fee47 = 0x73;
    *(uint8_t*)0x7fff001fee46 = 0x1e;
    *(uint8_t*)0x7fff001fee45 = 0xc3;
    *(uint8_t*)0x7fff001fee44 = 0x89;
    *(uint8_t*)0x7fff001fee43 = 0xa9;
    *(uint8_t*)0x7fff001fee42 = 0x17;
    *(uint8_t*)0x7fff001fee41 = 0xf7;
    *(uint64_t*)0x7fff001fee40 = v7652;

    // 0x18226577c: mov qword ptr [rbx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t269;
    *(uint8_t*)0x7fff001fee4e = t270;
    *(uint8_t*)0x7fff001fee4d = t271;
    *(uint8_t*)0x7fff001fee4c = t272;
    *(uint8_t*)0x7fff001fee4b = t273;
    *(uint8_t*)0x7fff001fee4a = t274;
    *(uint8_t*)0x7fff001fee49 = t275;
    *(uint64_t*)0x7fff001fee48 = v7642;

    // 0x18226579c: mov qword ptr [rbx + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t276;
    *(uint8_t*)0x7fff001fee76 = t277;
    *(uint8_t*)0x7fff001fee75 = t278;
    *(uint8_t*)0x7fff001fee74 = t279;
    *(uint8_t*)0x7fff001fee73 = t280;
    *(uint8_t*)0x7fff001fee72 = t281;
    *(uint8_t*)0x7fff001fee71 = t282;
    *(uint64_t*)0x7fff001fee70 = v7710;

    // 0x1822657e4: mov qword ptr [rbx + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t283;
    *(uint8_t*)0x7fff001fee96 = t284;
    *(uint8_t*)0x7fff001fee95 = t285;
    *(uint8_t*)0x7fff001fee94 = t286;
    *(uint8_t*)0x7fff001fee93 = t287;
    *(uint8_t*)0x7fff001fee92 = t288;
    *(uint8_t*)0x7fff001fee91 = t289;
    *(uint64_t*)0x7fff001fee90 = v7797;

    // 0x18226583b: mov qword ptr [rbx + 0x68], rax
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v7922;

    // 0x182265846: mov qword ptr [rbx + 0x148], rax
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x7f;
    *(uint8_t*)0x7fff001fef8c = 0xff;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x1f;
    *(uint8_t*)0x7fff001fef89 = 0xf0;
    *(uint64_t*)0x7fff001fef88 = v7941;

    // 0x18226586a: mov qword ptr [rbx + 0x160], r15
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x5b;
    *(uint8_t*)0x7fff001fefa2 = 0xe7;
    *(uint8_t*)0x7fff001fefa1 = 0xf6;
    *(uint64_t*)0x7fff001fefa0 = v7986;

    // 0x1822658ad: mov qword ptr [rbx + 0x168], r9
    *(uint8_t*)0x7fff001fefaf = t290;
    *(uint8_t*)0x7fff001fefae = t291;
    *(uint8_t*)0x7fff001fefad = t292;
    *(uint8_t*)0x7fff001fefac = t293;
    *(uint8_t*)0x7fff001fefab = t294;
    *(uint8_t*)0x7fff001fefaa = t295;
    *(uint8_t*)0x7fff001fefa9 = t296;
    *(uint64_t*)0x7fff001fefa8 = v8083;

    // 0x1822658c3: mov qword ptr [rbx + 0x188], rsi
    *(uint8_t*)0x7fff001fefcf = 0xb;
    *(uint8_t*)0x7fff001fefce = 0xfe;
    *(uint8_t*)0x7fff001fefcd = 0x2e;
    *(uint8_t*)0x7fff001fefcc = 0x3d;
    *(uint8_t*)0x7fff001fefcb = 0xfd;
    *(uint8_t*)0x7fff001fefca = 0x14;
    *(uint8_t*)0x7fff001fefc9 = 0xdd;
    *(uint64_t*)0x7fff001fefc8 = v8118;

    // 0x1822658e5: mov qword ptr [rbx + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x88;
    *(uint8_t*)0x7fff001fefde = 0xdf;
    *(uint8_t*)0x7fff001fefdd = 0x34;
    *(uint8_t*)0x7fff001fefdc = 0x97;
    *(uint8_t*)0x7fff001fefdb = 0x24;
    *(uint8_t*)0x7fff001fefda = 0xb5;
    *(uint8_t*)0x7fff001fefd9 = 0x76;
    *(uint64_t*)0x7fff001fefd8 = v8163;

    // 0x18221eba7: call 0x18221a20d
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x82;
    *(uint8_t*)0x7fff001fee3a = 0x21;
    *(uint8_t*)0x7fff001fee39 = 0xeb;
    *(uint64_t*)0x7fff001fee38 = 0x18221ebac;

    // 0x18221ebb4: call 0x18005c622
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x82;
    *(uint8_t*)0x7fff001feffa = 0x21;
    *(uint8_t*)0x7fff001feff9 = 0xeb;
    *(uint64_t*)0x7fff001feff8 = 0x18221ebb9;

    // 0x18005c622: push rsi
    *(uint8_t*)0x7fff001feff7 = t297;
    *(uint8_t*)0x7fff001feff6 = t298;
    *(uint8_t*)0x7fff001feff5 = t299;
    *(uint8_t*)0x7fff001feff4 = t300;
    *(uint8_t*)0x7fff001feff3 = t301;
    *(uint8_t*)0x7fff001feff2 = t302;
    *(uint8_t*)0x7fff001feff1 = t303;
    *(uint64_t*)0x7fff001feff0 = v8334;

    // 0x18005c623: push rdi
    *(uint8_t*)0x7fff001fefef = t304;
    *(uint8_t*)0x7fff001fefee = t305;
    *(uint8_t*)0x7fff001fefed = t306;
    *(uint8_t*)0x7fff001fefec = t307;
    *(uint8_t*)0x7fff001fefeb = t308;
    *(uint8_t*)0x7fff001fefea = t309;
    *(uint8_t*)0x7fff001fefe9 = t310;
    *(uint64_t*)0x7fff001fefe8 = v8324;

    // 0x18005c624: push rbx
    *(uint8_t*)0x7fff001fefe7 = t311;
    *(uint8_t*)0x7fff001fefe6 = t312;
    *(uint8_t*)0x7fff001fefe5 = t313;
    *(uint8_t*)0x7fff001fefe4 = t314;
    *(uint8_t*)0x7fff001fefe3 = t315;
    *(uint8_t*)0x7fff001fefe2 = t316;
    *(uint8_t*)0x7fff001fefe1 = t317;
    *(uint64_t*)0x7fff001fefe0 = v8290;

    // 0x18005c66f: test r9, r9
    *(bytes<0>*)<sym> = v8346;

    // 0x18005c692: test r9, rcx
    *(bytes<0>*)<sym> = t318;
```
