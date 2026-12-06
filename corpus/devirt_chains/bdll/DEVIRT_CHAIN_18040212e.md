# Devirtualized pseudocode — chain bdll_18040212e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18040212e` |
| seed | `0x5798c55936884150` |
| insns_emulated | `978` |
| expected_insns | `886` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 848 |
| raw mem_writes | 1347 |
| stmts after lifting | 2195 |
| constant-only writes before fold | 1430 |
| constant-only writes after fold  | 1430 |
| byte-stores coalesced | 136 |
| stmts killed by DCE | 742 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0xf256eabfc729984e
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v2865 - v2859)
    t2 = (v3167 - v2936)
    t3 = (v3593 - v3595)
    t4 = (v3597 - v3624)
    t5 = (v3639 + v3631)
    t6 = (v3624 + v3595)
    t7 = (v5777 - v5779)
    t8 = (v5781 + v5789)
    t9 = (v5807 - v5799)
   t10 = (v5809 + v5817)
   t11 = (v5853 - v5847)
   t12 = (v5819 - v5847)
   t13 = (v5847 + v5799)
   t14 = (v5781 + v5948)
   t15 = (v5861 + v6029)
   t16 = (v6041 - v6043)
   t17 = (v6069 - v6061)
   t18 = (v6128 - v5797)
   t19 = (v6130 - v6138)
   t20 = (v6158 + v6156)
   t21 = (v6220 - v6222)
   t22 = (v6204 + v6140)
   t23 = (v6277 - v6222)
   t24 = (v7082 + v7074)
   t25 = (v7451 * v7449)
   t26 = (v7457 >> 0x20)
   t27 = (v7466 >> 0x3c)
   t28 = (v7459 >> (zext<64>(extract<7:0>(v7468)) & 0x3f))
   t29 = (v7475 ^ v7453)
   t30 = (v7482 * v7449)
   t31 = (v7489 ^ v7447)
   t32 = (v7500 * v7493)
   t33 = (v7506 ^ v7502)
   t34 = (v7493 * v7523)
   t35 = (v7529 ^ v7525)
   t36 = (v7548 * v7445)
   t37 = extract<127:64>((zext<?>(v7548) * 0xc98813ce))
   t38 = extract<63:0>(bvudiv(concat(v7551, v7550), 0x0))
   t39 = extract<63:0>(bvurem(concat(v7551, v7550), 0x0))
   t40 = extract<63:56>(v2059)
   t41 = extract<55:48>(v2059)
   t42 = extract<47:40>(v2059)
   t43 = extract<39:32>(v2059)
   t44 = extract<31:24>(v2059)
   t45 = extract<23:16>(v2059)
   t46 = extract<15:8>(v2059)
   t47 = extract<63:56>(v2050)
   t48 = extract<55:48>(v2050)
   t49 = extract<47:40>(v2050)
   t50 = extract<39:32>(v2050)
   t51 = extract<31:24>(v2050)
   t52 = extract<23:16>(v2050)
   t53 = extract<15:8>(v2050)
   t54 = extract<63:56>(v2056)
   t55 = extract<55:48>(v2056)
   t56 = extract<47:40>(v2056)
   t57 = extract<39:32>(v2056)
   t58 = extract<31:24>(v2056)
   t59 = extract<23:16>(v2056)
   t60 = extract<15:8>(v2056)
   t61 = extract<63:56>(v2048)
   t62 = extract<55:48>(v2048)
   t63 = extract<47:40>(v2048)
   t64 = extract<39:32>(v2048)
   t65 = extract<31:24>(v2048)
   t66 = extract<23:16>(v2048)
   t67 = extract<15:8>(v2048)
   t68 = extract<63:56>(v2049)
   t69 = extract<55:48>(v2049)
   t70 = extract<47:40>(v2049)
   t71 = extract<39:32>(v2049)
   t72 = extract<31:24>(v2049)
   t73 = extract<23:16>(v2049)
   t74 = extract<15:8>(v2049)
   t75 = extract<63:56>(v2055)
   t76 = extract<55:48>(v2055)
   t77 = extract<47:40>(v2055)
   t78 = extract<39:32>(v2055)
   t79 = extract<31:24>(v2055)
   t80 = extract<23:16>(v2055)
   t81 = extract<15:8>(v2055)
   t82 = extract<63:56>(v2054)
   t83 = extract<55:48>(v2054)
   t84 = extract<47:40>(v2054)
   t85 = extract<39:32>(v2054)
   t86 = extract<31:24>(v2054)
   t87 = extract<23:16>(v2054)
   t88 = extract<15:8>(v2054)
   t89 = extract<63:56>(v2051)
   t90 = extract<55:48>(v2051)
   t91 = extract<47:40>(v2051)
   t92 = extract<39:32>(v2051)
   t93 = extract<31:24>(v2051)
   t94 = extract<23:16>(v2051)
   t95 = extract<15:8>(v2051)
   t96 = extract<63:56>(v2247)
   t97 = extract<55:48>(v2247)
   t98 = extract<47:40>(v2247)
   t99 = extract<39:32>(v2247)
  t100 = extract<31:24>(v2247)
  t101 = extract<23:16>(v2247)
  t102 = extract<15:8>(v2247)
  t103 = extract<63:56>(v2058)
  t104 = extract<55:48>(v2058)
  t105 = extract<47:40>(v2058)
  t106 = extract<39:32>(v2058)
  t107 = extract<31:24>(v2058)
  t108 = extract<23:16>(v2058)
  t109 = extract<15:8>(v2058)
  t110 = extract<63:56>(v2053)
  t111 = extract<55:48>(v2053)
  t112 = extract<47:40>(v2053)
  t113 = extract<39:32>(v2053)
  t114 = extract<31:24>(v2053)
  t115 = extract<23:16>(v2053)
  t116 = extract<15:8>(v2053)
  t117 = extract<63:56>(v2057)
  t118 = extract<55:48>(v2057)
  t119 = extract<47:40>(v2057)
  t120 = extract<39:32>(v2057)
  t121 = extract<31:24>(v2057)
  t122 = extract<23:16>(v2057)
  t123 = extract<15:8>(v2057)
  t124 = extract<63:56>(v2818)
  t125 = extract<55:48>(v2818)
  t126 = extract<47:40>(v2818)
  t127 = extract<39:32>(v2818)
  t128 = extract<31:24>(v2818)
  t129 = extract<23:16>(v2818)
  t130 = extract<15:8>(v2818)
  t131 = extract<63:56>(v2831)
  t132 = extract<55:48>(v2831)
  t133 = extract<47:40>(v2831)
  t134 = extract<39:32>(v2831)
  t135 = extract<31:24>(v2831)
  t136 = extract<23:16>(v2831)
  t137 = extract<15:8>(v2831)
  t138 = extract<63:56>(v2846)
  t139 = extract<55:48>(v2846)
  t140 = extract<47:40>(v2846)
  t141 = extract<39:32>(v2846)
  t142 = extract<31:24>(v2846)
  t143 = extract<23:16>(v2846)
  t144 = extract<15:8>(v2846)
  t145 = extract<63:56>(v2859)
  t146 = extract<55:48>(v2859)
  t147 = extract<47:40>(v2859)
  t148 = extract<39:32>(v2859)
  t149 = extract<31:24>(v2859)
  t150 = extract<23:16>(v2859)
  t151 = extract<15:8>(v2859)
  t152 = extract<63:56>(v2917)
  t153 = extract<55:48>(v2917)
  t154 = extract<47:40>(v2917)
  t155 = extract<39:32>(v2917)
  t156 = extract<31:24>(v2917)
  t157 = extract<23:16>(v2917)
  t158 = extract<15:8>(v2917)
  t159 = extract<63:56>(v2938)
  t160 = extract<55:48>(v2938)
  t161 = extract<47:40>(v2938)
  t162 = extract<39:32>(v2938)
  t163 = extract<31:24>(v2938)
  t164 = extract<23:16>(v2938)
  t165 = extract<15:8>(v2938)
  t166 = extract<63:56>(v2964)
  t167 = extract<55:48>(v2964)
  t168 = extract<47:40>(v2964)
  t169 = extract<39:32>(v2964)
  t170 = extract<31:24>(v2964)
  t171 = extract<23:16>(v2964)
  t172 = extract<15:8>(v2964)
  t173 = extract<63:56>(v2990)
  t174 = extract<55:48>(v2990)
  t175 = extract<47:40>(v2990)
  t176 = extract<39:32>(v2990)
  t177 = extract<31:24>(v2990)
  t178 = extract<23:16>(v2990)
  t179 = extract<15:8>(v2990)
  t180 = extract<63:56>(v3016)
  t181 = extract<55:48>(v3016)
  t182 = extract<47:40>(v3016)
  t183 = extract<39:32>(v3016)
  t184 = extract<31:24>(v3016)
  t185 = extract<23:16>(v3016)
  t186 = extract<15:8>(v3016)
  t187 = extract<63:56>(v2936)
  t188 = extract<55:48>(v2936)
  t189 = extract<47:40>(v2936)
  t190 = extract<39:32>(v2936)
  t191 = extract<31:24>(v2936)
  t192 = extract<23:16>(v2936)
  t193 = extract<15:8>(v2936)
  t194 = extract<63:56>(v3661)
  t195 = extract<55:48>(v3661)
  t196 = extract<47:40>(v3661)
  t197 = extract<39:32>(v3661)
  t198 = extract<31:24>(v3661)
  t199 = extract<23:16>(v3661)
  t200 = extract<15:8>(v3661)
  t201 = extract<63:56>(v5678)
  t202 = extract<55:48>(v5678)
  t203 = extract<47:40>(v5678)
  t204 = extract<39:32>(v5678)
  t205 = extract<31:24>(v5678)
  t206 = extract<23:16>(v5678)
  t207 = extract<15:8>(v5678)
  t208 = extract<63:56>(v5869)
  t209 = extract<55:48>(v5869)
  t210 = extract<47:40>(v5869)
  t211 = extract<39:32>(v5869)
  t212 = extract<31:24>(v5869)
  t213 = extract<23:16>(v5869)
  t214 = extract<15:8>(v5869)
  t215 = extract<63:56>(v5888)
  t216 = extract<55:48>(v5888)
  t217 = extract<47:40>(v5888)
  t218 = extract<39:32>(v5888)
  t219 = extract<31:24>(v5888)
  t220 = extract<23:16>(v5888)
  t221 = extract<15:8>(v5888)
  t222 = extract<63:56>(v5956)
  t223 = extract<55:48>(v5956)
  t224 = extract<47:40>(v5956)
  t225 = extract<39:32>(v5956)
  t226 = extract<31:24>(v5956)
  t227 = extract<23:16>(v5956)
  t228 = extract<15:8>(v5956)
  t229 = extract<63:56>(v6224)
  t230 = extract<55:48>(v6224)
  t231 = extract<47:40>(v6224)
  t232 = extract<39:32>(v6224)
  t233 = extract<31:24>(v6224)
  t234 = extract<23:16>(v6224)
  t235 = extract<15:8>(v6224)
  t236 = extract<63:56>(v6258)
  t237 = extract<55:48>(v6258)
  t238 = extract<47:40>(v6258)
  t239 = extract<39:32>(v6258)
  t240 = extract<31:24>(v6258)
  t241 = extract<23:16>(v6258)
  t242 = extract<15:8>(v6258)
  t243 = extract<63:56>(v6982)
  t244 = extract<55:48>(v6982)
  t245 = extract<47:40>(v6982)
  t246 = extract<39:32>(v6982)
  t247 = extract<31:24>(v6982)
  t248 = extract<23:16>(v6982)
  t249 = extract<15:8>(v6982)
  t250 = extract<63:56>(v7092)
  t251 = extract<55:48>(v7092)
  t252 = extract<47:40>(v7092)
  t253 = extract<39:32>(v7092)
  t254 = extract<31:24>(v7092)
  t255 = extract<23:16>(v7092)
  t256 = extract<15:8>(v7092)
  t257 = extract<63:56>(v7138)
  t258 = extract<55:48>(v7138)
  t259 = extract<47:40>(v7138)
  t260 = extract<39:32>(v7138)
  t261 = extract<31:24>(v7138)
  t262 = extract<23:16>(v7138)
  t263 = extract<15:8>(v7138)
  t264 = extract<63:56>(v7373)
  t265 = extract<55:48>(v7373)
  t266 = extract<47:40>(v7373)
  t267 = extract<39:32>(v7373)
  t268 = extract<31:24>(v7373)
  t269 = extract<23:16>(v7373)
  t270 = extract<15:8>(v7373)
  t271 = extract<63:56>(v7331)
  t272 = extract<55:48>(v7331)
  t273 = extract<47:40>(v7331)
  t274 = extract<39:32>(v7331)
  t275 = extract<31:24>(v7331)
  t276 = extract<23:16>(v7331)
  t277 = extract<15:8>(v7331)
  t278 = extract<63:56>(v7365)
  t279 = extract<55:48>(v7365)
  t280 = extract<47:40>(v7365)
  t281 = extract<39:32>(v7365)
  t282 = extract<31:24>(v7365)
  t283 = extract<23:16>(v7365)
  t284 = extract<15:8>(v7365)
  t285 = (v7359 & v7508)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1815f2029: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1813bd510: mov rbp, rsp
    rbp = v2783;

    // 0x1813bd51a: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1813bd525: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1813bd52e: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1813bd53a: mov r11, qword ptr [r12 + 0x50]
    r11 = v2234;

    // 0x1813bd53f: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x1813bd54b: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2247;

    // 0x1813bd553: mov rdi, qword ptr [r12 + 0x1a0]
    rdi = v2744;

    // 0x1813bd562: mov rax, r10
    rax = v2863;

    // 0x1813bd565: sub rax, rdx
    rax = t1;

    // 0x1813bd590: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x1813bd5a4: mov r9, qword ptr [r12 + 0xa0]
    r9 = v2055;

    // 0x1813bd5ac: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x1813bd5bb: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x1813bd5ca: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x1813bd5e8: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x1813bd5f7: mov rbx, qword ptr [r12 + 0x170]
    rbx = v2411;

    // 0x1813bd606: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x1813bd61a: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x1813bd63e: mov rax, rdx
    rax = v3044;

    // 0x1813bd650: or rax, rcx
    rax = v3050;

    // 0x1813bd670: mov rcx, r10
    rcx = v2863;

    // 0x1813bd698: mov rax, r10
    rax = v2863;

    // 0x1813bd6a2: sub rax, r9
    rax = t2;

    // 0x1813bd6ba: mov rax, r10
    rax = v2863;

    // 0x1813bd6bd: mov r14, r10
    r14 = v2863;

    // 0x1813bd6c3: mov rsi, rax
    rsi = v3216;

    // 0x1813bd6dd: add rcx, r9
    rcx = v3248;

    // 0x1813bd75c: add rsi, rcx
    rsi = v3320;

    // 0x1813bd797: sub rax, rcx
    rax = v3446;

    // 0x1813bd7b1: add rsi, rcx
    rsi = v3483;

    // 0x1813bd7bc: add rsi, r10
    rsi = v3491;

    // 0x1813bd7f1: add rcx, r10
    rcx = v3562;

    // 0x1813bd7f8: mov rax, r14
    rax = v3214;

    // 0x1813bd7fb: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3016;

    // 0x1813bd7ff: sub rax, rbx
    rax = t3;

    // 0x1813bd802: mov rcx, r8
    rcx = v2930;

    // 0x1813bd81a: sub rax, r10
    rax = t4;

    // 0x1813bd827: add rcx, rax
    rcx = t5;

    // 0x1813bd82e: add r10, rbx
    r10 = t6;

    // 0x1813bd831: add r10, rcx
    r10 = v3653;

    // 0x1813bd845: mov rcx, r11
    rcx = v2844;

    // 0x1813bd85b: mov r10, rax
    r10 = v3709;

    // 0x1813bd868: mov r11, rdx
    r11 = v3044;

    // 0x1813bd86b: xor r11, rax
    r11 = v3719;

    // 0x1813bd872: mov rcx, r11
    rcx = v3730;

    // 0x1813bd879: mov rbx, r11
    rbx = v3730;

    // 0x1813bd886: mov r13, rbx
    r13 = v3759;

    // 0x1813bd893: mov r14, rdx
    r14 = v3044;

    // 0x1813bd896: xor r14, rbx
    r14 = v3768;

    // 0x1813bd89d: mov rcx, r14
    rcx = v3779;

    // 0x1813bd8a4: mov r11, r14
    r11 = v3779;

    // 0x1813bd8c3: mov rbx, rdx
    rbx = v3044;

    // 0x1813bd8c6: xor rbx, rax
    rbx = v3823;

    // 0x1813bd8cd: mov rcx, rbx
    rcx = v3834;

    // 0x1813bd8db: mov r12, rbx
    r12 = v3834;

    // 0x1813bd906: mov rbx, rdx
    rbx = v3044;

    // 0x1813bd909: xor rbx, rax
    rbx = v3901;

    // 0x1813bd910: mov rcx, rbx
    rcx = v3912;

    // 0x1813bd917: mov r12, rbx
    r12 = v3912;

    // 0x1813bd969: xor rdx, r14
    rdx = v4027;

    // 0x1813bd970: mov rcx, rdx
    rcx = v4036;

    // 0x1813bd977: mov r12, rdx
    r12 = v4036;

    // 0x1813bd9a2: mov r9, rcx
    r9 = v4097;

    // 0x1813bd9b3: mov r10, qword ptr [rbp - 0xd8]
    r10 = v3003;

    // 0x1813bd9ba: mov rdx, r10
    rdx = v4119;

    // 0x1813bd9bd: xor rdx, rbx
    rdx = v4117;

    // 0x1813bd9c4: mov rcx, rdx
    rcx = v4130;

    // 0x1813bd9cb: mov r11, rdx
    r11 = v4130;

    // 0x1813bd9e2: mov r12, r10
    r12 = v4119;

    // 0x1813bd9e5: xor r12, r14
    r12 = v4166;

    // 0x1813bd9ec: mov rcx, r12
    rcx = v4177;

    // 0x1813bd9f3: mov rdx, r12
    rdx = v4177;

    // 0x1813bda15: mov r14, r10
    r14 = v4119;

    // 0x1813bda18: xor r14, rbx
    r14 = v4228;

    // 0x1813bda1f: mov rcx, r14
    rcx = v4239;

    // 0x1813bda26: mov r12, r14
    r12 = v4239;

    // 0x1813bda68: sub r11, rax
    r11 = v4317;

    // 0x1813bda8a: mov r12, r10
    r12 = v4119;

    // 0x1813bda8d: xor r12, r14
    r12 = v4353;

    // 0x1813bda94: mov rcx, r12
    rcx = v4364;

    // 0x1813bda9b: mov r13, r12
    r13 = v4364;

    // 0x1813bdac6: mov r13, r8
    r13 = v4435;

    // 0x1813bdad3: mov r14, r10
    r14 = v4119;

    // 0x1813bdad6: xor r14, r8
    r14 = v4439;

    // 0x1813bdadd: mov rcx, r14
    rcx = v4450;

    // 0x1813bdae4: mov r12, r14
    r12 = v4450;

    // 0x1813bdb09: add r11, rax
    r11 = v4304;

    // 0x1813bdb0c: mov rcx, r12
    rcx = v4510;

    // 0x1813bdb0f: sub rcx, r11
    rcx = v4536;

    // 0x1813bdb23: add rax, r11
    rax = v4528;

    // 0x1813bdb26: mov r9, rax
    r9 = v4560;

    // 0x1813bdb33: mov r11, r15
    r11 = v3029;

    // 0x1813bdb36: xor r11, r8
    r11 = v4570;

    // 0x1813bdb3d: mov rcx, r11
    rcx = v4581;

    // 0x1813bdb44: mov rdx, r11
    rdx = v4581;

    // 0x1813bdb58: mov r14, r15
    r14 = v3029;

    // 0x1813bdb5b: xor r14, rbx
    r14 = v4610;

    // 0x1813bdb62: mov rcx, r14
    rcx = v4621;

    // 0x1813bdb69: mov r12, r14
    r12 = v4621;

    // 0x1813bdb9b: mov rbx, r15
    rbx = v3029;

    // 0x1813bdb9e: xor rbx, r11
    rbx = v4688;

    // 0x1813bdba5: mov rcx, rbx
    rcx = v4699;

    // 0x1813bdbac: mov r14, rbx
    r14 = v4699;

    // 0x1813bdbd3: mov rax, qword ptr [rbp - 8]
    rax = v3375;

    // 0x1813bdbe3: mov r12, r9
    r12 = v4568;

    // 0x1813bdbe6: sub r13, r9
    r13 = v4777;

    // 0x1813bdc05: mov r11, r15
    r11 = v3029;

    // 0x1813bdc08: xor r11, r8
    r11 = v4815;

    // 0x1813bdc0f: mov rcx, r11
    rcx = v4826;

    // 0x1813bdc16: mov r14, r11
    r14 = v4826;

    // 0x1813bdc49: xor r15, r8
    r15 = v4899;

    // 0x1813bdc50: mov rcx, r15
    rcx = v4908;

    // 0x1813bdc57: mov r9, r15
    r9 = v4908;

    // 0x1813bdc74: sub r9, r12
    r9 = v4968;

    // 0x1813bdc77: mov rax, r12
    rax = v4779;

    // 0x1813bdc7e: sub r9, r13
    r9 = v4975;

    // 0x1813bdc98: mov r11, r10
    r11 = v4119;

    // 0x1813bdc9b: xor r11, r8
    r11 = v5014;

    // 0x1813bdca2: mov rcx, r11
    rcx = v5025;

    // 0x1813bdca9: mov r9, r11
    r9 = v5025;

    // 0x1813bdcbd: mov r14, r10
    r14 = v4119;

    // 0x1813bdcc0: xor r14, rbx
    r14 = v5054;

    // 0x1813bdcc7: mov rcx, r14
    rcx = v5065;

    // 0x1813bdcce: mov r15, r14
    r15 = v5065;

    // 0x1813bdd00: mov r11, r10
    r11 = v4119;

    // 0x1813bdd03: mov r12, r10
    r12 = v4119;

    // 0x1813bdd06: xor r11, r8
    r11 = v5132;

    // 0x1813bdd0d: mov rcx, r11
    rcx = v5145;

    // 0x1813bdd14: mov r14, r11
    r14 = v5145;

    // 0x1813bdd3c: mov r10, qword ptr [rbp - 0x78]
    r10 = v3435;

    // 0x1813bdd47: add r8, rax
    r8 = v4983;

    // 0x1813bdd54: sub r11, r8
    r11 = v5226;

    // 0x1813bdd76: mov r15, r12
    r15 = v5136;

    // 0x1813bdd79: mov rax, r12
    rax = v5136;

    // 0x1813bdd7c: xor r15, r14
    r15 = v5262;

    // 0x1813bdd83: mov rcx, r15
    rcx = v5275;

    // 0x1813bdd8a: mov r12, r15
    r12 = v5275;

    // 0x1813bdd9e: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3574;

    // 0x1813bdda2: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3514;

    // 0x1813bddc4: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3607;

    // 0x1813bddc8: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3016;

    // 0x1813bddcc: mov rcx, qword ptr [rcx + rsi]
    rcx = v3159;

    // 0x1813bddde: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3661;

    // 0x1813bdded: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3968;

    // 0x1813bde06: mov rbx, rsi
    rbx = v5402;

    // 0x1813bde17: mov r10, rax
    r10 = v5266;

    // 0x1813bde1a: xor r10, rsi
    r10 = v5422;

    // 0x1813bde21: mov rcx, r10
    rcx = v5433;

    // 0x1813bde28: mov rax, r10
    rax = v5433;

    // 0x1813bde40: mov rcx, rax
    rcx = v5473;

    // 0x1813bde43: sub rcx, qword ptr [rbp - 0x50]
    rcx = v5491;

    // 0x1813bde47: sub rcx, r13
    rcx = v5493;

    // 0x1813bde4a: sub rcx, rdx
    rcx = v5501;

    // 0x1813bde4d: sub rcx, r11
    rcx = v5509;

    // 0x1813bde5d: add r8, qword ptr [rbp - 0xf0]
    r8 = v2805;

    // 0x1813bde64: add r8, r11
    r8 = v5535;

    // 0x1813bde78: add rcx, rax
    rcx = v5553;

    // 0x1813bde7f: mov rax, qword ptr [rbp - 8]
    rax = v4939;

    // 0x1813bde83: or rax, qword ptr [rbp - 0x60]
    rax = v4789;

    // 0x1813bde8b: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2831;

    // 0x1813bde92: sub rcx, rdi
    rcx = v5604;

    // 0x1813bde95: mov r10, qword ptr [rbp - 0x70]
    r10 = v4097;

    // 0x1813bde99: mov rax, r10
    rax = v5614;

    // 0x1813bdea0: mov rdx, rcx
    rdx = v5606;

    // 0x1813bdea3: add rdi, rax
    rdi = v5618;

    // 0x1813bdeaa: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2977;

    // 0x1813bdeb1: sub rcx, rdi
    rcx = v5643;

    // 0x1813bdeb4: mov r11, qword ptr [rbp - 0x100]
    r11 = v4327;

    // 0x1813bdec6: add rax, rcx
    rax = v5655;

    // 0x1813bdec9: sub rdx, rax
    rdx = v5622;

    // 0x1813bdedd: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2861;

    // 0x1813bdf1c: mov r8, qword ptr [rbp - 0x28]
    r8 = v2917;

    // 0x1813bdf20: mov r9, qword ptr [rbp - 0x88]
    r9 = v3266;

    // 0x1813bdf27: sub r8, r9
    r8 = t7;

    // 0x1813bdf34: lea r13, [r8 + rdx]
    r13 = t8;

    // 0x1813bdf3c: mov r15, qword ptr [rbp - 0x90]
    r15 = v2951;

    // 0x1813bdf46: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v2936;

    // 0x1813bdf4d: sub rdi, rax
    rdi = t9;

    // 0x1813bdf5a: add rdi, rsi
    rdi = t10;

    // 0x1813bdf65: mov r14, qword ptr [rbp - 0x18]
    r14 = v4481;

    // 0x1813bdf69: mov rbx, r14
    rbx = v5836;

    // 0x1813bdf6c: or rbx, r12
    rbx = v5829;

    // 0x1813bdf6f: imul rbx, rdi
    rbx = v5819;

    // 0x1813bdf73: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3031;

    // 0x1813bdf7d: sub rsi, rbx
    rsi = t11;

    // 0x1813bdf80: sub rdi, rbx
    rdi = t12;

    // 0x1813bdf8a: add rbx, rax
    rbx = t13;

    // 0x1813bdf94: sub rax, r13
    rax = v5907;

    // 0x1813bdfaf: sub rdx, rcx
    rdx = v5789;

    // 0x1813bdfb2: add r8, rdx
    r8 = t14;

    // 0x1813bdfc6: mov rax, qword ptr [rbp - 0x10]
    rax = v5383;

    // 0x1813bdfce: add rax, rdx
    rax = v5975;

    // 0x1813bdfd5: add rcx, rdx
    rcx = v5975;

    // 0x1813bdfe6: add rsi, rax
    rsi = t15;

    // 0x1813bdfe9: mov r9, rsi
    r9 = v6031;

    // 0x1813bdfec: mov rbx, qword ptr [rbp - 0x98]
    rbx = v2964;

    // 0x1813bdff3: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5360;

    // 0x1813bdff7: sub rbx, rdx
    rbx = t16;

    // 0x1813bdffa: mov rax, r10
    rax = v5614;

    // 0x1813bdffd: mov rdi, r10
    rdi = v5614;

    // 0x1813be004: add rdx, rax
    rdx = v6043;

    // 0x1813be007: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2818;

    // 0x1813be00b: sub rcx, rdx
    rcx = t17;

    // 0x1813be012: add rax, rcx
    rax = v6079;

    // 0x1813be015: sub rbx, rax
    rbx = v6045;

    // 0x1813be018: add rcx, rdx
    rcx = v6061;

    // 0x1813be02c: mov rax, qword ptr [rbp - 0xa0]
    rax = v2859;

    // 0x1813be033: sub rax, r15
    rax = t18;

    // 0x1813be036: mov rdx, qword ptr [rbp - 0x60]
    rdx = v5701;

    // 0x1813be03d: sub rax, rdx
    rax = t19;

    // 0x1813be040: mov rdx, rax
    rdx = v6148;

    // 0x1813be04d: add rax, rdx
    rax = t20;

    // 0x1813be050: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v5236;

    // 0x1813be057: or r12, rsi
    r12 = v5829;

    // 0x1813be05a: or r12, r14
    r12 = v6170;

    // 0x1813be05d: mov r10, qword ptr [rbp - 8]
    r10 = v5586;

    // 0x1813be061: or r12, r10
    r12 = v6177;

    // 0x1813be064: or r12, qword ptr [rbp - 0x40]
    r12 = v6186;

    // 0x1813be068: imul r12, rax
    r12 = v6160;

    // 0x1813be06c: mov r8, r12
    r8 = v6200;

    // 0x1813be08b: mov r14, rdi
    r14 = v6055;

    // 0x1813be08e: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v2846;

    // 0x1813be095: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v2990;

    // 0x1813be09c: sub rdx, rdi
    rdx = t21;

    // 0x1813be0b1: add r8, rcx
    r8 = t22;

    // 0x1813be0b8: mov r8, rcx
    r8 = v6140;

    // 0x1813be0bb: sub r8, rdi
    r8 = t23;

    // 0x1813be0be: sub r8, r14
    r8 = v6279;

    // 0x1813be0c1: mov r14, r11
    r14 = v5653;

    // 0x1813be0c8: mov rdx, r10
    rdx = v6184;

    // 0x1813be0e0: add r10, rax
    r10 = v6318;

    // 0x1813be0ee: mov rdi, rsi
    rdi = v6168;

    // 0x1813be0f1: or r14, rsi
    r14 = v6168;

    // 0x1813be0f4: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4481;

    // 0x1813be0f8: or r14, rcx
    r14 = v6352;

    // 0x1813be0fb: or r14, rdx
    r14 = v6301;

    // 0x1813be0fe: mov r9, rdx
    r9 = v6301;

    // 0x1813be101: sub rax, r10
    rax = v6214;

    // 0x1813be10e: add rdx, rax
    rdx = v6378;

    // 0x1813be11c: sub rax, rdx
    rax = v6370;

    // 0x1813be129: add rsi, rax
    rsi = v6411;

    // 0x1813be137: or r9, rcx
    r9 = v6352;

    // 0x1813be13a: mov rdx, rcx
    rdx = v6352;

    // 0x1813be141: mov r10, qword ptr [rbp - 0x30]
    r10 = v6099;

    // 0x1813be145: add r10, rbx
    r10 = v6449;

    // 0x1813be14c: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5730;

    // 0x1813be164: mov rdi, r10
    rdi = v6451;

    // 0x1813be16a: sub rdi, r11
    rdi = v6496;

    // 0x1813be188: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3003;

    // 0x1813be1a1: lea rbx, [r10 + rcx]
    rbx = v6543;

    // 0x1813be1a9: add r15, r10
    r15 = v6543;

    // 0x1813be1ac: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3983;

    // 0x1813be1b3: mov rbx, qword ptr [rbp - 0x108]
    rbx = v4510;

    // 0x1813be1ce: mov rdx, qword ptr [rbp - 0x80]
    rdx = v5473;

    // 0x1813be1d5: sub rdx, r10
    rdx = v6593;

    // 0x1813be1e9: sub rax, rsi
    rax = v6403;

    // 0x1813be1f6: add rbx, rax
    rbx = v6638;

    // 0x1813be1f9: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v5236;

    // 0x1813be204: sub rax, rbx
    rax = v6630;

    // 0x1813be211: add rdi, rax
    rdi = v6662;

    // 0x1813be214: mov rax, qword ptr [rbp - 0x28]
    rax = v5956;

    // 0x1813be218: sub rax, r13
    rax = v6672;

    // 0x1813be223: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5991;

    // 0x1813be227: sub rdx, r13
    rdx = v6697;

    // 0x1813be22a: sub rdx, rax
    rdx = v6699;

    // 0x1813be235: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6010;

    // 0x1813be239: sub rsi, r13
    rsi = v6730;

    // 0x1813be23c: sub rsi, rax
    rsi = v6732;

    // 0x1813be23f: sub rsi, rdx
    rsi = v6740;

    // 0x1813be242: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5402;

    // 0x1813be24e: mov rax, qword ptr [rbp - 8]
    rax = v6514;

    // 0x1813be25a: sub r15, r14
    r15 = v6557;

    // 0x1813be261: mov rax, qword ptr [rbp - 0x18]
    rax = v6611;

    // 0x1813be271: mov rsi, rdx
    rsi = v6756;

    // 0x1813be274: or rsi, rcx
    rsi = v6648;

    // 0x1813be277: mov rax, qword ptr [rbp - 0x128]
    rax = v2938;

    // 0x1813be27e: mov rdx, qword ptr [rbp - 0x78]
    rdx = v5624;

    // 0x1813be282: sub rax, rdx
    rax = v6832;

    // 0x1813be285: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v5655;

    // 0x1813be28c: sub rax, rcx
    rax = v6836;

    // 0x1813be28f: add rcx, rdx
    rcx = v6834;

    // 0x1813be292: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v5678;

    // 0x1813be29d: sub rax, rdx
    rax = v6846;

    // 0x1813be2a0: add rcx, rdx
    rcx = v6864;

    // 0x1813be2a7: add rcx, rax
    rcx = v6884;

    // 0x1813be2aa: mov rdx, qword ptr [rbp - 0x110]
    rdx = v2673;

    // 0x1813be2b1: mov rax, qword ptr [rbp - 0x48]
    rax = v5565;

    // 0x1813be2bc: add r8, qword ptr [rbp - 0x90]
    r8 = v6243;

    // 0x1813be2c3: mov rax, qword ptr [rbp - 0xc8]
    rax = v6224;

    // 0x1813be2ca: sub rax, r8
    rax = v6930;

    // 0x1813be2d1: mov r9, qword ptr [rbp - 0xe8]
    r9 = v2990;

    // 0x1813be2d8: add r9, r8
    r9 = v6944;

    // 0x1813be2db: add r9, rax
    r9 = v6946;

    // 0x1813be2de: add rax, r8
    rax = v6922;

    // 0x1813be2e8: add rax, r9
    rax = v6954;

    // 0x1813be2eb: mov r8, rdx
    r8 = v6896;

    // 0x1813be2f2: add r13, qword ptr [rbp - 0x120]
    r13 = v3286;

    // 0x1813be2f9: add r13, qword ptr [rbp - 0xf8]
    r13 = v7003;

    // 0x1813be300: add r13, qword ptr [rbp - 0x28]
    r13 = v7011;

    // 0x1813be304: add r13, qword ptr [rbp - 0x20]
    r13 = v7019;

    // 0x1813be308: add r13, qword ptr [rbp - 0x10]
    r13 = v7027;

    // 0x1813be313: mov rax, qword ptr [rbp - 0xb8]
    rax = v5869;

    // 0x1813be31a: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v6303;

    // 0x1813be321: sub rax, rdx
    rax = v7054;

    // 0x1813be328: mov rcx, rax
    rcx = v7066;

    // 0x1813be32b: mov rsi, qword ptr [rbp - 0x58]
    rsi = v5888;

    // 0x1813be32f: add rsi, rdx
    rsi = v7072;

    // 0x1813be33c: add rax, rsi
    rax = t24;

    // 0x1813be33f: add rax, rcx
    rax = v7084;

    // 0x1813be349: add r11, qword ptr [rbp - 0x30]
    r11 = v6451;

    // 0x1813be34d: add r11, qword ptr [rbp - 8]
    r11 = v7111;

    // 0x1813be358: mov rax, qword ptr [rbp - 0x70]
    rax = v6258;

    // 0x1813be363: add r14, qword ptr [rbp - 0x38]
    r14 = v5750;

    // 0x1813be374: add rax, r15
    rax = v7161;

    // 0x1813be37e: mov rax, qword ptr [rbp - 0xe0]
    rax = v3983;

    // 0x1813be38c: add rax, r10
    rax = v7190;

    // 0x1813be38f: mov rcx, rax
    rcx = v7198;

    // 0x1813be39f: add rax, qword ptr [rbp - 0x18]
    rax = v7210;

    // 0x1813be3aa: add r12, qword ptr [rbp - 0x118]
    r12 = v2844;

    // 0x1813be3b1: add r12, qword ptr [rbp - 0xa0]
    r12 = v7237;

    // 0x1813be3b8: add r12, qword ptr [rbp - 0x98]
    r12 = v7245;

    // 0x1813be3bf: add r12, qword ptr [rbp - 0x88]
    r12 = v7253;

    // 0x1813be3c6: add r12, rbx
    r12 = v7261;

    // 0x1813be3c9: add r12, rdi
    r12 = v7269;

    // 0x1813be3dd: mov r12, r8
    r12 = v6990;

    // 0x1813be3e7: pop rbp
    rbp = v2057;

    // 0x1803fc474: mov rsp, r12
    rsp = v7303;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6888;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6982;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7035;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7092;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7119;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7138;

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
    rax = v7169;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v7347;

    // 0x18014a178: mov rax, rcx
    rax = v7345;

    // 0x18014a185: mov rsi, rcx
    rsi = v7345;

    // 0x18014a188: imul rsi, r11
    rsi = t25;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7453;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t26;

    // 0x18014a193: mov rcx, rsi
    rcx = v7453;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t27;

    // 0x18014a19a: shr rdx, cl
    rdx = t28;

    // 0x18014a19d: xor rdx, rsi
    rdx = t29;

    // 0x18014a1a0: imul rdx, r11
    rdx = t30;

    // 0x18014a1a4: xor rdx, rax
    rdx = t31;

    // 0x18014a1b1: imul rax, rdx
    rax = t32;

    // 0x18014a1bf: xor rcx, rax
    rcx = t33;

    // 0x18014a1d1: imul rdx, rax
    rdx = t34;

    // 0x18014a1df: xor rsi, rdx
    rsi = t35;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7508;

    // 0x18014a1ea: mov rax, r11
    rax = v7538;

    // 0x18014a1ed: mul r10
    rax = t36;
    rdx = t37;

    // 0x18014a1f0: div r8
    rax = t38;
    rdx = t39;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t40;
    *(uint8_t*)0x7fff001fee4e = t41;
    *(uint8_t*)0x7fff001fee4d = t42;
    *(uint8_t*)0x7fff001fee4c = t43;
    *(uint8_t*)0x7fff001fee4b = t44;
    *(uint8_t*)0x7fff001fee4a = t45;
    *(uint8_t*)0x7fff001fee49 = t46;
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
    *(uint8_t*)0x7fff001fee7f = t47;
    *(uint8_t*)0x7fff001fee7e = t48;
    *(uint8_t*)0x7fff001fee7d = t49;
    *(uint8_t*)0x7fff001fee7c = t50;
    *(uint8_t*)0x7fff001fee7b = t51;
    *(uint8_t*)0x7fff001fee7a = t52;
    *(uint8_t*)0x7fff001fee79 = t53;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t54;
    *(uint8_t*)0x7fff001fee26 = t55;
    *(uint8_t*)0x7fff001fee25 = t56;
    *(uint8_t*)0x7fff001fee24 = t57;
    *(uint8_t*)0x7fff001fee23 = t58;
    *(uint8_t*)0x7fff001fee22 = t59;
    *(uint8_t*)0x7fff001fee21 = t60;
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
    *(uint8_t*)0x7fff001feebf = t61;
    *(uint8_t*)0x7fff001feebe = t62;
    *(uint8_t*)0x7fff001feebd = t63;
    *(uint8_t*)0x7fff001feebc = t64;
    *(uint8_t*)0x7fff001feebb = t65;
    *(uint8_t*)0x7fff001feeba = t66;
    *(uint8_t*)0x7fff001feeb9 = t67;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t68;
    *(uint8_t*)0x7fff001feec6 = t69;
    *(uint8_t*)0x7fff001feec5 = t70;
    *(uint8_t*)0x7fff001feec4 = t71;
    *(uint8_t*)0x7fff001feec3 = t72;
    *(uint8_t*)0x7fff001feec2 = t73;
    *(uint8_t*)0x7fff001feec1 = t74;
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
    *(uint8_t*)0x7fff001feee7 = t75;
    *(uint8_t*)0x7fff001feee6 = t76;
    *(uint8_t*)0x7fff001feee5 = t77;
    *(uint8_t*)0x7fff001feee4 = t78;
    *(uint8_t*)0x7fff001feee3 = t79;
    *(uint8_t*)0x7fff001feee2 = t80;
    *(uint8_t*)0x7fff001feee1 = t81;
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
    *(uint8_t*)0x7fff001feeff = t82;
    *(uint8_t*)0x7fff001feefe = t83;
    *(uint8_t*)0x7fff001feefd = t84;
    *(uint8_t*)0x7fff001feefc = t85;
    *(uint8_t*)0x7fff001feefb = t86;
    *(uint8_t*)0x7fff001feefa = t87;
    *(uint8_t*)0x7fff001feef9 = t88;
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
    *(uint8_t*)0x7fff001fef0f = t89;
    *(uint8_t*)0x7fff001fef0e = t90;
    *(uint8_t*)0x7fff001fef0d = t91;
    *(uint8_t*)0x7fff001fef0c = t92;
    *(uint8_t*)0x7fff001fef0b = t93;
    *(uint8_t*)0x7fff001fef0a = t94;
    *(uint8_t*)0x7fff001fef09 = t95;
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
    *(uint8_t*)0x7fff001fef37 = t96;
    *(uint8_t*)0x7fff001fef36 = t97;
    *(uint8_t*)0x7fff001fef35 = t98;
    *(uint8_t*)0x7fff001fef34 = t99;
    *(uint8_t*)0x7fff001fef33 = t100;
    *(uint8_t*)0x7fff001fef32 = t101;
    *(uint8_t*)0x7fff001fef31 = t102;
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
    *(uint8_t*)0x7fff001fef67 = t103;
    *(uint8_t*)0x7fff001fef66 = t104;
    *(uint8_t*)0x7fff001fef65 = t105;
    *(uint8_t*)0x7fff001fef64 = t106;
    *(uint8_t*)0x7fff001fef63 = t107;
    *(uint8_t*)0x7fff001fef62 = t108;
    *(uint8_t*)0x7fff001fef61 = t109;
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
    *(uint8_t*)0x7fff001fef7f = t110;
    *(uint8_t*)0x7fff001fef7e = t111;
    *(uint8_t*)0x7fff001fef7d = t112;
    *(uint8_t*)0x7fff001fef7c = t113;
    *(uint8_t*)0x7fff001fef7b = t114;
    *(uint8_t*)0x7fff001fef7a = t115;
    *(uint8_t*)0x7fff001fef79 = t116;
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
    *(uint8_t*)0x7fff001fefbf = t117;
    *(uint8_t*)0x7fff001fefbe = t118;
    *(uint8_t*)0x7fff001fefbd = t119;
    *(uint8_t*)0x7fff001fefbc = t120;
    *(uint8_t*)0x7fff001fefbb = t121;
    *(uint8_t*)0x7fff001fefba = t122;
    *(uint8_t*)0x7fff001fefb9 = t123;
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

    // 0x180402145: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1815f203a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1815f2048: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1815f205d: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1813bd50f: push rbp
    *(uint8_t*)0x7fff001fee37 = t117;
    *(uint8_t*)0x7fff001fee36 = t118;
    *(uint8_t*)0x7fff001fee35 = t119;
    *(uint8_t*)0x7fff001fee34 = t120;
    *(uint8_t*)0x7fff001fee33 = t121;
    *(uint8_t*)0x7fff001fee32 = t122;
    *(uint8_t*)0x7fff001fee31 = t123;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1813bd51e: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x39;
    *(uint8_t*)0x7fff001fed46 = 0x96;
    *(uint8_t*)0x7fff001fed45 = 0x6d;
    *(uint8_t*)0x7fff001fed44 = 0x75;
    *(uint8_t*)0x7fff001fed43 = 0x82;
    *(uint8_t*)0x7fff001fed42 = 0x4f;
    *(uint8_t*)0x7fff001fed41 = 0xb7;
    *(uint64_t*)0x7fff001fed40 = v2805;

    // 0x1813bd52a: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t124;
    *(uint8_t*)0x7fff001fee06 = t125;
    *(uint8_t*)0x7fff001fee05 = t126;
    *(uint8_t*)0x7fff001fee04 = t127;
    *(uint8_t*)0x7fff001fee03 = t128;
    *(uint8_t*)0x7fff001fee02 = t129;
    *(uint8_t*)0x7fff001fee01 = t130;
    *(uint64_t*)0x7fff001fee00 = v2818;

    // 0x1813bd533: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t131;
    *(uint8_t*)0x7fff001fed86 = t132;
    *(uint8_t*)0x7fff001fed85 = t133;
    *(uint8_t*)0x7fff001fed84 = t134;
    *(uint8_t*)0x7fff001fed83 = t135;
    *(uint8_t*)0x7fff001fed82 = t136;
    *(uint8_t*)0x7fff001fed81 = t137;
    *(uint64_t*)0x7fff001fed80 = v2831;

    // 0x1813bd544: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t138;
    *(uint8_t*)0x7fff001fed6e = t139;
    *(uint8_t*)0x7fff001fed6d = t140;
    *(uint8_t*)0x7fff001fed6c = t141;
    *(uint8_t*)0x7fff001fed6b = t142;
    *(uint8_t*)0x7fff001fed6a = t143;
    *(uint8_t*)0x7fff001fed69 = t144;
    *(uint64_t*)0x7fff001fed68 = v2846;

    // 0x1813bd568: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t145;
    *(uint8_t*)0x7fff001fed96 = t146;
    *(uint8_t*)0x7fff001fed95 = t147;
    *(uint8_t*)0x7fff001fed94 = t148;
    *(uint8_t*)0x7fff001fed93 = t149;
    *(uint8_t*)0x7fff001fed92 = t150;
    *(uint8_t*)0x7fff001fed91 = t151;
    *(uint64_t*)0x7fff001fed90 = v2859;

    // 0x1813bd579: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xe58c9fc5095ef297;

    // 0x1813bd58d: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xe58c9fc5095ef298;

    // 0x1813bd598: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t152;
    *(uint8_t*)0x7fff001fee0e = t153;
    *(uint8_t*)0x7fff001fee0d = t154;
    *(uint8_t*)0x7fff001fee0c = t155;
    *(uint8_t*)0x7fff001fee0b = t156;
    *(uint8_t*)0x7fff001fee0a = t157;
    *(uint8_t*)0x7fff001fee09 = t158;
    *(uint64_t*)0x7fff001fee08 = v2917;

    // 0x1813bd5b4: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t159;
    *(uint8_t*)0x7fff001fed0e = t160;
    *(uint8_t*)0x7fff001fed0d = t161;
    *(uint8_t*)0x7fff001fed0c = t162;
    *(uint8_t*)0x7fff001fed0b = t163;
    *(uint8_t*)0x7fff001fed0a = t164;
    *(uint8_t*)0x7fff001fed09 = t165;
    *(uint64_t*)0x7fff001fed08 = v2938;

    // 0x1813bd5c3: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v2951;

    // 0x1813bd5d2: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t166;
    *(uint8_t*)0x7fff001fed9e = t167;
    *(uint8_t*)0x7fff001fed9d = t168;
    *(uint8_t*)0x7fff001fed9c = t169;
    *(uint8_t*)0x7fff001fed9b = t170;
    *(uint8_t*)0x7fff001fed9a = t171;
    *(uint8_t*)0x7fff001fed99 = t172;
    *(uint64_t*)0x7fff001fed98 = v2964;

    // 0x1813bd5e1: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v2977;

    // 0x1813bd5f0: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t173;
    *(uint8_t*)0x7fff001fed4e = t174;
    *(uint8_t*)0x7fff001fed4d = t175;
    *(uint8_t*)0x7fff001fed4c = t176;
    *(uint8_t*)0x7fff001fed4b = t177;
    *(uint8_t*)0x7fff001fed4a = t178;
    *(uint8_t*)0x7fff001fed49 = t179;
    *(uint64_t*)0x7fff001fed48 = v2990;

    // 0x1813bd5ff: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3003;

    // 0x1813bd60e: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t180;
    *(uint8_t*)0x7fff001fee26 = t181;
    *(uint8_t*)0x7fff001fee25 = t182;
    *(uint8_t*)0x7fff001fee24 = t183;
    *(uint8_t*)0x7fff001fee23 = t184;
    *(uint8_t*)0x7fff001fee22 = t185;
    *(uint8_t*)0x7fff001fee21 = t186;
    *(uint64_t*)0x7fff001fee20 = v3016;

    // 0x1813bd622: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v3031;

    // 0x1813bd645: cmp rcx, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813bd67a: mov qword ptr [rcx + rax], rsi
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x80;
    *(uint8_t*)0x1a = 0x32;
    *(uint8_t*)0x19 = 0xc;
    *(uint64_t*)0x18 = v3115;

    // 0x1813bd69b: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = t187;
    *(uint8_t*)0x7fff001fed7e = t188;
    *(uint8_t*)0x7fff001fed7d = t189;
    *(uint8_t*)0x7fff001fed7c = t190;
    *(uint8_t*)0x7fff001fed7b = t191;
    *(uint8_t*)0x7fff001fed7a = t192;
    *(uint8_t*)0x7fff001fed79 = t193;
    *(uint64_t*)0x7fff001fed78 = v2936;

    // 0x1813bd6a9: mov qword ptr [rax + r9], rcx
    *(uint8_t*)0x7 = 0x23;
    *(uint8_t*)0x6 = 0xaa;
    *(uint8_t*)0x5 = 0xef;
    *(uint8_t*)0x4 = 0x6b;
    *(uint8_t*)0x3 = 0xe;
    *(uint8_t*)0x2 = 0xa6;
    *(uint8_t*)0x1 = 0x68;
    *(uint64_t*)0x0 = v3159;

    // 0x1813bd6ed: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v3266;

    // 0x1813bd701: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0xc9;
    *(uint8_t*)0x7fff001fed12 = 0x88;
    *(uint8_t*)0x7fff001fed11 = 0x13;
    *(uint64_t*)0x7fff001fed10 = v3286;

    // 0x1813bd712: mov qword ptr [rsi + rcx], r9
    *(uint8_t*)0x18032094f = 0x0;
    *(uint8_t*)0x18032094e = 0x0;
    *(uint8_t*)0x18032094d = 0x0;
    *(uint8_t*)0x18032094c = 0x0;
    *(uint8_t*)0x18032094b = 0xc9;
    *(uint8_t*)0x18032094a = 0x88;
    *(uint8_t*)0x180320949 = 0x13;
    *(uint64_t*)0x180320948 = v3286;

    // 0x1813bd751: cmp rdi, r10
    *(bytes<0>*)<sym> = 0xca90118ace2857a8;

    // 0x1813bd758: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v3375;

    // 0x1813bd780: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x800f1f3b65ba4772;

    // 0x1813bd7a7: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x7f;
    *(uint8_t*)0x7fff001fed1a = 0xff;
    *(uint8_t*)0x7fff001fed19 = 0xb6;
    *(uint64_t*)0x7fff001fed18 = v2844;

    // 0x1813bd7b8: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v3435;

    // 0x1813bd7bf: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v3514;

    // 0x1813bd7f4: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3574;

    // 0x1813bd809: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3607;

    // 0x1813bd834: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t194;
    *(uint8_t*)0x7fff001fedfe = t195;
    *(uint8_t*)0x7fff001fedfd = t196;
    *(uint8_t*)0x7fff001fedfc = t197;
    *(uint8_t*)0x7fff001fedfb = t198;
    *(uint8_t*)0x7fff001fedfa = t199;
    *(uint8_t*)0x7fff001fedf9 = t200;
    *(uint64_t*)0x7fff001fedf8 = v3661;

    // 0x1813bd8d4: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v2673;

    // 0x1813bd93c: mov qword ptr [rbp - 0x80], r10
    *(uint64_t*)0x7fff001fedb0 = v3968;

    // 0x1813bd943: mov qword ptr [rbp - 0xe0], r13
    *(uint8_t*)0x7fff001fed57 = 0xf4;
    *(uint8_t*)0x7fff001fed56 = 0x96;
    *(uint8_t*)0x7fff001fed55 = 0xa5;
    *(uint8_t*)0x7fff001fed54 = 0x1a;
    *(uint8_t*)0x7fff001fed53 = 0xd1;
    *(uint8_t*)0x7fff001fed52 = 0xd4;
    *(uint8_t*)0x7fff001fed51 = 0xdb;
    *(uint64_t*)0x7fff001fed50 = v3983;

    // 0x1813bd995: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xb58f56fb8753a1c5;

    // 0x1813bd9a5: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v4097;

    // 0x1813bda6f: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4327;

    // 0x1813bdabf: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xb0c2b5d19ba07f64;

    // 0x1813bdaf4: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v4481;

    // 0x1813bdb02: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = 0xcf;
    *(uint8_t*)0x7fff001fed2e = 0xc5;
    *(uint8_t*)0x7fff001fed2d = 0x92;
    *(uint8_t*)0x7fff001fed2c = 0xbe;
    *(uint8_t*)0x7fff001fed2b = 0x91;
    *(uint8_t*)0x7fff001fed2a = 0x70;
    *(uint8_t*)0x7fff001fed29 = 0xab;
    *(uint64_t*)0x7fff001fed28 = v4510;

    // 0x1813bdbcd: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v2861;

    // 0x1813bdbed: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v4789;

    // 0x1813bdc38: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xa28daccaa10b2288;

    // 0x1813bdc66: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v4939;

    // 0x1813bdc7a: mov qword ptr [rbp - 0x50], r12
    *(uint64_t*)0x7fff001fede0 = v4779;

    // 0x1813bdd5b: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5236;

    // 0x1813bdda6: mov qword ptr [rcx + rsi], rdi
    *(uint8_t*)0x180320957 = 0x0;
    *(uint8_t*)0x180320956 = 0x0;
    *(uint8_t*)0x180320955 = 0x0;
    *(uint8_t*)0x180320954 = 0x0;
    *(uint8_t*)0x180320953 = 0x22;
    *(uint8_t*)0x180320952 = 0x11;
    *(uint8_t*)0x180320951 = 0x5d;
    *(uint64_t*)0x180320950 = v5306;

    // 0x1813bddc1: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x88acb75180fff345;

    // 0x1813bddd0: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x23;
    *(uint8_t*)0x7fff001fedce = 0xaa;
    *(uint8_t*)0x7fff001fedcd = 0xef;
    *(uint8_t*)0x7fff001fedcc = 0x6b;
    *(uint8_t*)0x7fff001fedcb = 0xe;
    *(uint8_t*)0x7fff001fedca = 0xa6;
    *(uint8_t*)0x7fff001fedc9 = 0x68;
    *(uint64_t*)0x7fff001fedc8 = v5360;

    // 0x1813bddf4: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5383;

    // 0x1813bde09: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5402;

    // 0x1813bde3c: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x17;
    *(uint8_t*)0x7fff001fedb6 = 0x38;
    *(uint8_t*)0x7fff001fedb5 = 0xd6;
    *(uint8_t*)0x7fff001fedb4 = 0x97;
    *(uint8_t*)0x7fff001fedb3 = 0x92;
    *(uint8_t*)0x7fff001fedb2 = 0x4b;
    *(uint8_t*)0x7fff001fedb1 = 0x68;
    *(uint64_t*)0x7fff001fedb0 = v5473;

    // 0x1813bde7b: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x6d;
    *(uint8_t*)0x7fff001fedee = 0x7e;
    *(uint8_t*)0x7fff001feded = 0x92;
    *(uint8_t*)0x7fff001fedec = 0x1a;
    *(uint8_t*)0x7fff001fedeb = 0x9b;
    *(uint8_t*)0x7fff001fedea = 0x44;
    *(uint8_t*)0x7fff001fede9 = 0x57;
    *(uint64_t*)0x7fff001fede8 = v5565;

    // 0x1813bde87: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v5586;

    // 0x1813bdea6: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5624;

    // 0x1813bdebf: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5655;

    // 0x1813bdecc: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t201;
    *(uint8_t*)0x7fff001fed86 = t202;
    *(uint8_t*)0x7fff001fed85 = t203;
    *(uint8_t*)0x7fff001fed84 = t204;
    *(uint8_t*)0x7fff001fed83 = t205;
    *(uint8_t*)0x7fff001fed82 = t206;
    *(uint8_t*)0x7fff001fed81 = t207;
    *(uint64_t*)0x7fff001fed80 = v5678;

    // 0x1813bdee4: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0xa2;
    *(uint8_t*)0x7fff001fedd6 = 0x93;
    *(uint8_t*)0x7fff001fedd5 = 0xb6;
    *(uint8_t*)0x7fff001fedd4 = 0x97;
    *(uint8_t*)0x7fff001fedd3 = 0xfb;
    *(uint8_t*)0x7fff001fedd2 = 0xc;
    *(uint8_t*)0x7fff001fedd1 = 0xbc;
    *(uint64_t*)0x7fff001fedd0 = v5701;

    // 0x1813bdf02: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x95;
    *(uint8_t*)0x7fff001fede6 = 0x39;
    *(uint8_t*)0x7fff001fede5 = 0x43;
    *(uint8_t*)0x7fff001fede4 = 0xd;
    *(uint8_t*)0x7fff001fede3 = 0x17;
    *(uint8_t*)0x7fff001fede2 = 0x24;
    *(uint8_t*)0x7fff001fede1 = 0x9d;
    *(uint64_t*)0x7fff001fede0 = v5730;

    // 0x1813bdf13: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0xa8;
    *(uint8_t*)0x7fff001fedfe = 0x6d;
    *(uint8_t*)0x7fff001fedfd = 0x58;
    *(uint8_t*)0x7fff001fedfc = 0xe7;
    *(uint8_t*)0x7fff001fedfb = 0x22;
    *(uint8_t*)0x7fff001fedfa = 0x1d;
    *(uint8_t*)0x7fff001fedf9 = 0x93;
    *(uint64_t*)0x7fff001fedf8 = v5750;

    // 0x1813bdf83: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t208;
    *(uint8_t*)0x7fff001fed7e = t209;
    *(uint8_t*)0x7fff001fed7d = t210;
    *(uint8_t*)0x7fff001fed7c = t211;
    *(uint8_t*)0x7fff001fed7b = t212;
    *(uint8_t*)0x7fff001fed7a = t213;
    *(uint8_t*)0x7fff001fed79 = t214;
    *(uint64_t*)0x7fff001fed78 = v5869;

    // 0x1813bdf8d: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = t215;
    *(uint8_t*)0x7fff001fedde = t216;
    *(uint8_t*)0x7fff001feddd = t217;
    *(uint8_t*)0x7fff001feddc = t218;
    *(uint8_t*)0x7fff001feddb = t219;
    *(uint8_t*)0x7fff001fedda = t220;
    *(uint8_t*)0x7fff001fedd9 = t221;
    *(uint64_t*)0x7fff001fedd8 = v5888;

    // 0x1813bdfa8: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5933;

    // 0x1813bdfb5: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t222;
    *(uint8_t*)0x7fff001fee0e = t223;
    *(uint8_t*)0x7fff001fee0d = t224;
    *(uint8_t*)0x7fff001fee0c = t225;
    *(uint8_t*)0x7fff001fee0b = t226;
    *(uint8_t*)0x7fff001fee0a = t227;
    *(uint8_t*)0x7fff001fee09 = t228;
    *(uint64_t*)0x7fff001fee08 = v5956;

    // 0x1813bdfd1: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5991;

    // 0x1813bdfd8: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6010;

    // 0x1813be01b: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v6099;

    // 0x1813be09f: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t229;
    *(uint8_t*)0x7fff001fed6e = t230;
    *(uint8_t*)0x7fff001fed6d = t231;
    *(uint8_t*)0x7fff001fed6c = t232;
    *(uint8_t*)0x7fff001fed6b = t233;
    *(uint8_t*)0x7fff001fed6a = t234;
    *(uint8_t*)0x7fff001fed69 = t235;
    *(uint64_t*)0x7fff001fed68 = v6224;

    // 0x1813be0aa: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6243;

    // 0x1813be0b4: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t236;
    *(uint8_t*)0x7fff001fedc6 = t237;
    *(uint8_t*)0x7fff001fedc5 = t238;
    *(uint8_t*)0x7fff001fedc4 = t239;
    *(uint8_t*)0x7fff001fedc3 = t240;
    *(uint8_t*)0x7fff001fedc2 = t241;
    *(uint8_t*)0x7fff001fedc1 = t242;
    *(uint64_t*)0x7fff001fedc0 = v6258;

    // 0x1813be0cf: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6303;

    // 0x1813be0e7: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6328;

    // 0x1813be115: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6388;

    // 0x1813be130: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6421;

    // 0x1813be148: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x23;
    *(uint8_t*)0x7fff001fee06 = 0xaa;
    *(uint8_t*)0x7fff001fee05 = 0xef;
    *(uint8_t*)0x7fff001fee04 = 0x6b;
    *(uint8_t*)0x7fff001fee03 = 0xe;
    *(uint8_t*)0x7fff001fee02 = 0xa6;
    *(uint8_t*)0x7fff001fee01 = 0x68;
    *(uint64_t*)0x7fff001fee00 = v6451;

    // 0x1813be17a: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v6514;

    // 0x1813be1e5: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v6611;

    // 0x1813be21f: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6682;

    // 0x1813be231: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6715;

    // 0x1813be24a: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6758;

    // 0x1813be256: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6775;

    // 0x1813be269: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6804;

    // 0x1813be2b5: mov qword ptr [rdx], rax
    *(uint8_t*)0x7fff001fee47 = 0x6d;
    *(uint8_t*)0x7fff001fee46 = 0x7e;
    *(uint8_t*)0x7fff001fee45 = 0x92;
    *(uint8_t*)0x7fff001fee44 = 0x1a;
    *(uint8_t*)0x7fff001fee43 = 0x9b;
    *(uint8_t*)0x7fff001fee42 = 0x44;
    *(uint8_t*)0x7fff001fee41 = 0x57;
    *(uint64_t*)0x7fff001fee40 = v6898;

    // 0x1813be2b8: mov qword ptr [rdx + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v6888;

    // 0x1813be2ee: mov qword ptr [rdx + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t243;
    *(uint8_t*)0x7fff001feebe = t244;
    *(uint8_t*)0x7fff001feebd = t245;
    *(uint8_t*)0x7fff001feebc = t246;
    *(uint8_t*)0x7fff001feebb = t247;
    *(uint8_t*)0x7fff001feeba = t248;
    *(uint8_t*)0x7fff001feeb9 = t249;
    *(uint64_t*)0x7fff001feeb8 = v6982;

    // 0x1813be30c: mov qword ptr [rdx + 0x80], r13
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0xc9;
    *(uint8_t*)0x7fff001feec2 = 0x88;
    *(uint8_t*)0x7fff001feec1 = 0x13;
    *(uint64_t*)0x7fff001feec0 = v7035;

    // 0x1813be342: mov qword ptr [r8 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t250;
    *(uint8_t*)0x7fff001feee6 = t251;
    *(uint8_t*)0x7fff001feee5 = t252;
    *(uint8_t*)0x7fff001feee4 = t253;
    *(uint8_t*)0x7fff001feee3 = t254;
    *(uint8_t*)0x7fff001feee2 = t255;
    *(uint8_t*)0x7fff001feee1 = t256;
    *(uint64_t*)0x7fff001feee0 = v7092;

    // 0x1813be351: mov qword ptr [r8 + 0xc8], r11
    *(uint8_t*)0x7fff001fef0f = 0x23;
    *(uint8_t*)0x7fff001fef0e = 0xaa;
    *(uint8_t*)0x7fff001fef0d = 0xef;
    *(uint8_t*)0x7fff001fef0c = 0x6b;
    *(uint8_t*)0x7fff001fef0b = 0xe;
    *(uint8_t*)0x7fff001fef0a = 0xa6;
    *(uint8_t*)0x7fff001fef09 = 0x68;
    *(uint64_t*)0x7fff001fef08 = v7119;

    // 0x1813be35c: mov qword ptr [r8 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t257;
    *(uint8_t*)0x7fff001fef36 = t258;
    *(uint8_t*)0x7fff001fef35 = t259;
    *(uint8_t*)0x7fff001fef34 = t260;
    *(uint8_t*)0x7fff001fef33 = t261;
    *(uint8_t*)0x7fff001fef32 = t262;
    *(uint8_t*)0x7fff001fef31 = t263;
    *(uint64_t*)0x7fff001fef30 = v7138;

    // 0x1813be377: mov qword ptr [r8 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x80;
    *(uint8_t*)0x7fff001fefb2 = 0xb6;
    *(uint8_t*)0x7fff001fefb1 = 0x46;
    *(uint64_t*)0x7fff001fefb0 = v7169;

    // 0x1813be3a3: mov qword ptr [r8 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x42;
    *(uint8_t*)0x7fff001fefde = 0xe;
    *(uint8_t*)0x7fff001fefdd = 0x30;
    *(uint8_t*)0x7fff001fefdc = 0xca;
    *(uint8_t*)0x7fff001fefdb = 0x18;
    *(uint8_t*)0x7fff001fefda = 0xa1;
    *(uint8_t*)0x7fff001fefd9 = 0xee;
    *(uint64_t*)0x7fff001fefd8 = v7218;

    // 0x1803fc477: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xc4;
    *(uint64_t*)0x7fff001fee38 = 0x1803fc47c;

    // 0x1803fc484: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xc4;
    *(uint64_t*)0x7fff001feff8 = 0x1803fc489;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t264;
    *(uint8_t*)0x7fff001feff6 = t265;
    *(uint8_t*)0x7fff001feff5 = t266;
    *(uint8_t*)0x7fff001feff4 = t267;
    *(uint8_t*)0x7fff001feff3 = t268;
    *(uint8_t*)0x7fff001feff2 = t269;
    *(uint8_t*)0x7fff001feff1 = t270;
    *(uint64_t*)0x7fff001feff0 = v7373;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t271;
    *(uint8_t*)0x7fff001fefee = t272;
    *(uint8_t*)0x7fff001fefed = t273;
    *(uint8_t*)0x7fff001fefec = t274;
    *(uint8_t*)0x7fff001fefeb = t275;
    *(uint8_t*)0x7fff001fefea = t276;
    *(uint8_t*)0x7fff001fefe9 = t277;
    *(uint64_t*)0x7fff001fefe8 = v7331;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t278;
    *(uint8_t*)0x7fff001fefe6 = t279;
    *(uint8_t*)0x7fff001fefe5 = t280;
    *(uint8_t*)0x7fff001fefe4 = t281;
    *(uint8_t*)0x7fff001fefe3 = t282;
    *(uint8_t*)0x7fff001fefe2 = t283;
    *(uint8_t*)0x7fff001fefe1 = t284;
    *(uint64_t*)0x7fff001fefe0 = v7365;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v7359;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t285;
```
