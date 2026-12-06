# Devirtualized pseudocode — chain driver_14047dfc3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14047dfc3` |
| seed | `0x1e13fa606f5a7182` |
| insns_emulated | `4000` |
| expected_insns | `1268` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x189c8a9ef254f115` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1220 |
| raw mem_writes | 6464 |
| stmts after lifting | 7684 |
| constant-only writes before fold | 6910 |
| constant-only writes after fold  | 6910 |
| byte-stores coalesced | 108 |
| stmts killed by DCE | 6228 |
| CSE duplicate RHS avoided | 9 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0x189c8a9ef254dc39
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x189c8a9ef254f117
```

## CSE common sub-expressions

```
    t1 = (v2840 - v2794)
    t2 = (v2842 - v2800)
    t3 = (v2869 + v2861)
    t4 = (v2800 + v2794)
    t5 = (v2894 + v2879)
    t6 = (v3249 - v2794)
    t7 = (v3261 + v3251)
    t8 = (v3261 + v2842)
    t9 = (v3392 - v3388)
   t10 = (v3388 + v3242)
   t11 = (v3461 - v3433)
   t12 = (v3463 - v3408)
   t13 = (v3479 + v3471)
   t14 = (v3433 + v2794)
   t15 = (v3489 + v3408)
   t16 = (v3532 - v3443)
   t17 = (v3542 + v3534)
   t18 = (v3860 - v3862)
   t19 = (v3864 + v3443)
   t20 = (v3880 + v3872)
   t21 = (v3882 + v3890)
   t22 = (v4154 - v4147)
   t23 = (v4164 + v4156)
   t24 = (v4178 - v3938)
   t25 = (v4147 + v4191)
   t26 = (v4199 - v4112)
   t27 = (v4207 + v4174)
   t28 = (v4215 - v4223)
   t29 = (v4241 - v4237)
   t30 = (v4257 + v4249)
   t31 = (v4331 - v4333)
   t32 = (v4525 + v4191)
   t33 = (v4532 - v4542)
   t34 = (v4557 + v4549)
   t35 = (v4577 + v4585)
   t36 = (v4599 + v4335)
   t37 = (v4614 + v4606)
   t38 = (v4637 - v4624)
   t39 = (v4653 + v4645)
   t40 = (v4663 + v4624)
   t41 = (v4677 + v4335)
   t42 = (v4692 + v4684)
   t43 = (v5287 - v4667)
   t44 = (v4667 + v2782)
   t45 = (v5299 + 0xffffffffffffffa8)
   t46 = (v5327 + v4335)
   t47 = (v5342 + v5334)
   t48 = (v5361 - v5371)
   t49 = (v5383 + v5375)
   t50 = (v5393 + v5371)
   t51 = (v5407 + v4335)
   t52 = (v5422 + v5414)
   t53 = (v5432 - v5397)
   t54 = (v5397 + v2782)
   t55 = (v5539 + 0xffffffffffffffa8)
   t56 = (v5575 - v5568)
   t57 = (v5585 + v5577)
   t58 = concat(extract<63:8>(v5577), 0x0)
   t59 = (v5568 + v3858)
   t60 = -(v7621)
   t61 = (v7602 - v7621)
   t62 = (v7637 + v7663)
   t63 = (v7653 - v7663)
   t64 = (v7742 - v7735)
   t65 = (v7752 + v7744)
   t66 = (v7770 + v3858)
   t67 = (v7777 - v7735)
   t68 = (v7785 - v7764)
   t69 = (v7801 + v7793)
   t70 = (v7754 - v7764)
   t71 = (v7764 + v7735)
   t72 = (v7811 - v7836)
   t73 = (v7819 + v7836)
   t74 = (v7856 + v7848)
   t75 = concat(extract<63:8>(v7848), 0x0)
   t76 = concat(extract<63:8>(v7725), 0x1)
   t77 = concat(extract<63:8>(v7725), 0x0)
   t78 = (v8093 - v8080)
   t79 = (v8109 + v8101)
   t80 = (v8119 + v8137)
   t81 = -(v8137)
   t82 = (v8325 - v8321)
   t83 = (v8341 + v8333)
   t84 = (v8355 + v8351)
   t85 = -(v8351)
   t86 = (v8614 + v8633)
   t87 = (v8635 & v8624)
   t88 = (v8633 >> 0x23)
   t89 = zext<?>(v8690)
   t90 = (v8691 << 0x23)
   t91 = (v8699 + v8637)
   t92 = (v8706 + v8660)
   t93 = (v8722 + v8714)
   t94 = extract<63:56>(v2048)
   t95 = extract<55:48>(v2048)
   t96 = extract<47:40>(v2048)
   t97 = extract<39:32>(v2048)
   t98 = extract<31:24>(v2048)
   t99 = extract<23:16>(v2048)
  t100 = extract<15:8>(v2048)
  t101 = extract<63:56>(v2050)
  t102 = extract<55:48>(v2050)
  t103 = extract<47:40>(v2050)
  t104 = extract<39:32>(v2050)
  t105 = extract<31:24>(v2050)
  t106 = extract<23:16>(v2050)
  t107 = extract<15:8>(v2050)
  t108 = extract<63:56>(v2054)
  t109 = extract<55:48>(v2054)
  t110 = extract<47:40>(v2054)
  t111 = extract<39:32>(v2054)
  t112 = extract<31:24>(v2054)
  t113 = extract<23:16>(v2054)
  t114 = extract<15:8>(v2054)
  t115 = extract<63:56>(v2058)
  t116 = extract<55:48>(v2058)
  t117 = extract<47:40>(v2058)
  t118 = extract<39:32>(v2058)
  t119 = extract<31:24>(v2058)
  t120 = extract<23:16>(v2058)
  t121 = extract<15:8>(v2058)
  t122 = extract<63:56>(v2056)
  t123 = extract<55:48>(v2056)
  t124 = extract<47:40>(v2056)
  t125 = extract<39:32>(v2056)
  t126 = extract<31:24>(v2056)
  t127 = extract<23:16>(v2056)
  t128 = extract<15:8>(v2056)
  t129 = extract<63:56>(v2051)
  t130 = extract<55:48>(v2051)
  t131 = extract<47:40>(v2051)
  t132 = extract<39:32>(v2051)
  t133 = extract<31:24>(v2051)
  t134 = extract<23:16>(v2051)
  t135 = extract<15:8>(v2051)
  t136 = extract<63:56>(v2053)
  t137 = extract<55:48>(v2053)
  t138 = extract<47:40>(v2053)
  t139 = extract<39:32>(v2053)
  t140 = extract<31:24>(v2053)
  t141 = extract<23:16>(v2053)
  t142 = extract<15:8>(v2053)
  t143 = extract<63:56>(v2055)
  t144 = extract<55:48>(v2055)
  t145 = extract<47:40>(v2055)
  t146 = extract<39:32>(v2055)
  t147 = extract<31:24>(v2055)
  t148 = extract<23:16>(v2055)
  t149 = extract<15:8>(v2055)
  t150 = extract<63:56>(v2057)
  t151 = extract<55:48>(v2057)
  t152 = extract<47:40>(v2057)
  t153 = extract<39:32>(v2057)
  t154 = extract<31:24>(v2057)
  t155 = extract<23:16>(v2057)
  t156 = extract<15:8>(v2057)
  t157 = extract<63:56>(v2403)
  t158 = extract<55:48>(v2403)
  t159 = extract<47:40>(v2403)
  t160 = extract<39:32>(v2403)
  t161 = extract<31:24>(v2403)
  t162 = extract<23:16>(v2403)
  t163 = extract<15:8>(v2403)
  t164 = extract<63:56>(v2059)
  t165 = extract<55:48>(v2059)
  t166 = extract<47:40>(v2059)
  t167 = extract<39:32>(v2059)
  t168 = extract<31:24>(v2059)
  t169 = extract<23:16>(v2059)
  t170 = extract<15:8>(v2059)
  t171 = extract<63:56>(v2049)
  t172 = extract<55:48>(v2049)
  t173 = extract<47:40>(v2049)
  t174 = extract<39:32>(v2049)
  t175 = extract<31:24>(v2049)
  t176 = extract<23:16>(v2049)
  t177 = extract<15:8>(v2049)
  t178 = extract<63:56>(v2842)
  t179 = extract<55:48>(v2842)
  t180 = extract<47:40>(v2842)
  t181 = extract<39:32>(v2842)
  t182 = extract<31:24>(v2842)
  t183 = extract<23:16>(v2842)
  t184 = extract<15:8>(v2842)
  t185 = extract<63:56>(v2974)
  t186 = extract<55:48>(v2974)
  t187 = extract<47:40>(v2974)
  t188 = extract<39:32>(v2974)
  t189 = extract<31:24>(v2974)
  t190 = extract<23:16>(v2974)
  t191 = extract<15:8>(v2974)
  t192 = extract<63:56>(v2987)
  t193 = extract<55:48>(v2987)
  t194 = extract<47:40>(v2987)
  t195 = extract<39:32>(v2987)
  t196 = extract<31:24>(v2987)
  t197 = extract<23:16>(v2987)
  t198 = extract<15:8>(v2987)
  t199 = extract<63:56>(v3000)
  t200 = extract<55:48>(v3000)
  t201 = extract<47:40>(v3000)
  t202 = extract<39:32>(v3000)
  t203 = extract<31:24>(v3000)
  t204 = extract<23:16>(v3000)
  t205 = extract<15:8>(v3000)
  t206 = extract<63:56>(v3039)
  t207 = extract<55:48>(v3039)
  t208 = extract<47:40>(v3039)
  t209 = extract<39:32>(v3039)
  t210 = extract<31:24>(v3039)
  t211 = extract<23:16>(v3039)
  t212 = extract<15:8>(v3039)
  t213 = extract<63:56>(v3052)
  t214 = extract<55:48>(v3052)
  t215 = extract<47:40>(v3052)
  t216 = extract<39:32>(v3052)
  t217 = extract<31:24>(v3052)
  t218 = extract<23:16>(v3052)
  t219 = extract<15:8>(v3052)
  t220 = extract<63:56>(v3251)
  t221 = extract<55:48>(v3251)
  t222 = extract<47:40>(v3251)
  t223 = extract<39:32>(v3251)
  t224 = extract<31:24>(v3251)
  t225 = extract<23:16>(v3251)
  t226 = extract<15:8>(v3251)
  t227 = extract<63:56>(v3858)
  t228 = extract<55:48>(v3858)
  t229 = extract<47:40>(v3858)
  t230 = extract<39:32>(v3858)
  t231 = extract<31:24>(v3858)
  t232 = extract<23:16>(v3858)
  t233 = extract<15:8>(v3858)
  t234 = extract<63:56>(v4589)
  t235 = extract<55:48>(v4589)
  t236 = extract<47:40>(v4589)
  t237 = extract<39:32>(v4589)
  t238 = extract<31:24>(v4589)
  t239 = extract<23:16>(v4589)
  t240 = extract<15:8>(v4589)
  t241 = extract<63:56>(v7725)
  t242 = extract<55:48>(v7725)
  t243 = extract<47:40>(v7725)
  t244 = extract<39:32>(v7725)
  t245 = extract<31:24>(v7725)
  t246 = extract<23:16>(v7725)
  t247 = extract<15:8>(v7725)
  t248 = extract<63:56>(v7877)
  t249 = extract<55:48>(v7877)
  t250 = extract<47:40>(v7877)
  t251 = extract<39:32>(v7877)
  t252 = extract<31:24>(v7877)
  t253 = extract<23:16>(v7877)
  t254 = extract<15:8>(v7877)
  t255 = extract<63:56>(v8161)
  t256 = extract<55:48>(v8161)
  t257 = extract<47:40>(v8161)
  t258 = extract<39:32>(v8161)
  t259 = extract<31:24>(v8161)
  t260 = extract<23:16>(v8161)
  t261 = extract<15:8>(v8161)
  t262 = extract<63:56>(v8387)
  t263 = extract<55:48>(v8387)
  t264 = extract<47:40>(v8387)
  t265 = extract<39:32>(v8387)
  t266 = extract<31:24>(v8387)
  t267 = extract<23:16>(v8387)
  t268 = extract<15:8>(v8387)
  t269 = (v8637 - v8626)
  t270 = (extract<31:0>(v8668) + zext<?>(v8684))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14008d8b3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1429b4a66: mov rbp, rsp
    rbp = v2770;

    // 0x1429b4a70: mov r15, qword ptr [r12 + 0xf0]
    r15 = v2406;

    // 0x1429b4a78: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x1429b4a80: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x1429b4ac1: sub rcx, rdi
    rcx = t1;

    // 0x1429b4ac8: sub rcx, rax
    rcx = t2;

    // 0x1429b4ad5: add rdx, rcx
    rdx = t3;

    // 0x1429b4ad8: imul rdx, r13
    rdx = v2871;

    // 0x1429b4ae0: add rax, rdi
    rax = t4;

    // 0x1429b4ae3: add rax, rdx
    rax = t5;

    // 0x1429b4af0: mov rsi, r15
    rsi = v2792;

    // 0x1429b4af3: xor rsi, rdx
    rsi = v2910;

    // 0x1429b4afa: mov rcx, rsi
    rcx = v2921;

    // 0x1429b4b01: mov r8, rsi
    r8 = v2921;

    // 0x1429b4b12: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1429b4b1d: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x1429b4b29: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x1429b4b35: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1429b4b44: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1429b4b50: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1429b4b5f: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1429b4b6e: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1429b4b9c: mov rsi, r15
    rsi = v2792;

    // 0x1429b4b9f: xor rsi, rdx
    rsi = v3089;

    // 0x1429b4ba6: mov rcx, rsi
    rcx = v3100;

    // 0x1429b4bad: mov rax, rsi
    rax = v3100;

    // 0x1429b4bc1: mov r9, r8
    r9 = v3085;

    // 0x1429b4bce: mov rsi, r15
    rsi = v2792;

    // 0x1429b4bd1: xor rsi, rdx
    rsi = v3149;

    // 0x1429b4bd8: mov rcx, rsi
    rcx = v3160;

    // 0x1429b4bdf: mov r8, rsi
    r8 = v3160;

    // 0x1429b4c00: mov rdx, r9
    rdx = v3147;

    // 0x1429b4c1e: mov r12, r11
    r12 = v2796;

    // 0x1429b4c28: sub r11, rdi
    r11 = t6;

    // 0x1429b4c3a: or r9, rcx
    r9 = v3191;

    // 0x1429b4c4a: mov r10, r15
    r10 = v2792;

    // 0x1429b4c4d: xor r10, r9
    r10 = v3285;

    // 0x1429b4c54: mov rcx, r10
    rcx = v3296;

    // 0x1429b4c5b: mov r14, r10
    r14 = v3296;

    // 0x1429b4c8e: lea rcx, [rsi + r11]
    rcx = t7;

    // 0x1429b4c92: imul rcx, rdx
    rcx = v3386;

    // 0x1429b4c96: add rsi, qword ptr [rbp - 0x18]
    rsi = t8;

    // 0x1429b4c9a: sub rsi, rcx
    rsi = t9;

    // 0x1429b4c9d: imul rsi, r13
    rsi = v3400;

    // 0x1429b4cb3: mov rbx, rdx
    rbx = v3429;

    // 0x1429b4cb6: add rcx, rax
    rcx = t10;

    // 0x1429b4ccd: mov r9, rdx
    r9 = v3443;

    // 0x1429b4cd0: sub r9, rcx
    r9 = t11;

    // 0x1429b4cd3: sub r9, rsi
    r9 = t12;

    // 0x1429b4ce0: add r10, r9
    r10 = t13;

    // 0x1429b4ce3: add rcx, rdi
    rcx = t14;

    // 0x1429b4ce6: add rcx, rsi
    rcx = t15;

    // 0x1429b4ced: mov r8, rbx
    r8 = v3431;

    // 0x1429b4cf0: add rcx, r10
    rcx = v3497;

    // 0x1429b4d01: mov rcx, r11
    rcx = v3251;

    // 0x1429b4d04: sub rcx, rdx
    rcx = t16;

    // 0x1429b4d11: add rsi, rcx
    rsi = t17;

    // 0x1429b4d1e: mov rbx, r15
    rbx = v2792;

    // 0x1429b4d21: mov r13, r15
    r13 = v2792;

    // 0x1429b4d24: xor rbx, r10
    rbx = v3552;

    // 0x1429b4d2b: mov rcx, rbx
    rcx = v3565;

    // 0x1429b4d32: mov r9, rbx
    r9 = v3565;

    // 0x1429b4d46: mov rax, r15
    rax = v2792;

    // 0x1429b4d49: xor rax, r14
    rax = v3594;

    // 0x1429b4d50: mov rcx, rax
    rcx = v3605;

    // 0x1429b4d57: mov r15, rax
    r15 = v3605;

    // 0x1429b4d8d: mov rbx, r13
    rbx = v3556;

    // 0x1429b4d90: xor rbx, r9
    rbx = v3672;

    // 0x1429b4d97: mov rcx, rbx
    rcx = v3694;

    // 0x1429b4d9e: mov r14, rbx
    r14 = v3694;

    // 0x1429b4dc5: or rcx, r10
    rcx = v3665;

    // 0x1429b4dd5: mov r10, r13
    r10 = v3556;

    // 0x1429b4dd8: xor r10, r9
    r10 = v3777;

    // 0x1429b4ddf: mov rcx, r10
    rcx = v3788;

    // 0x1429b4de6: mov r14, r10
    r14 = v3788;

    // 0x1429b4e11: mov r9, rcx
    r9 = v3849;

    // 0x1429b4e14: mov r15, rdi
    r15 = v2794;

    // 0x1429b4e17: mov rcx, rdi
    rcx = v2794;

    // 0x1429b4e21: sub rcx, rdi
    rcx = t18;

    // 0x1429b4e24: add rcx, rdx
    rcx = t19;

    // 0x1429b4e31: add rax, rcx
    rax = t20;

    // 0x1429b4e34: imul rsi, r9
    rsi = v3544;

    // 0x1429b4e38: mov rdx, r9
    rdx = v3856;

    // 0x1429b4e3b: add rax, rsi
    rax = t21;

    // 0x1429b4e42: mov r11, r8
    r11 = v3509;

    // 0x1429b4e45: mov r13, qword ptr [rax + rdi]
    r13 = v2792;

    // 0x1429b4e49: mov rcx, rdi
    rcx = v3862;

    // 0x1429b4e61: mov rax, r10
    rax = v3934;

    // 0x1429b4e64: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3026;

    // 0x1429b4e7e: sub r10, r13
    r10 = v3934;

    // 0x1429b4e81: imul r10, rdx
    r10 = v3966;

    // 0x1429b4e85: mov r8, rdx
    r8 = v3894;

    // 0x1429b4e97: add r9, r13
    r9 = v3995;

    // 0x1429b4e9d: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3357;

    // 0x1429b4ea1: imul rbx, rdx
    rbx = v3991;

    // 0x1429b4eb1: mov r12, qword ptr [rbp - 0x10]
    r12 = v2838;

    // 0x1429b4eb5: imul r14, r12
    r14 = v4025;

    // 0x1429b4ebf: mov r13, r11
    r13 = v3908;

    // 0x1429b4ec6: add rsi, r9
    rsi = v4071;

    // 0x1429b4ed3: mov rsi, qword ptr [r9 + rsi]
    rsi = v2792;

    // 0x1429b4ee5: mov r11, qword ptr [rbp - 0x88]
    r11 = v3240;

    // 0x1429b4f0f: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3251;

    // 0x1429b4f13: sub rcx, r10
    rcx = t22;

    // 0x1429b4f20: add rbx, rcx
    rbx = t23;

    // 0x1429b4f23: imul rbx, r8
    rbx = v4166;

    // 0x1429b4f27: mov rcx, r15
    rcx = v3858;

    // 0x1429b4f31: sub rcx, rdi
    rcx = t24;

    // 0x1429b4f34: add r10, rcx
    r10 = t25;

    // 0x1429b4f37: sub r10, rsi
    r10 = t26;

    // 0x1429b4f3a: add r10, rbx
    r10 = t27;

    // 0x1429b4f3d: imul rax, rdx
    rax = v4129;

    // 0x1429b4f41: mov rbx, rdx
    rbx = v4019;

    // 0x1429b4f47: imul r9, r12
    r9 = v4229;

    // 0x1429b4f4b: sub r10, rax
    r10 = t28;

    // 0x1429b4f4e: sub r10, r9
    r10 = t29;

    // 0x1429b4f5b: add r8, r10
    r8 = t30;

    // 0x1429b4f6b: mov r12, r13
    r12 = v4079;

    // 0x1429b4f72: add rsi, r8
    rsi = v4283;

    // 0x1429b4f7f: mov rax, qword ptr [rax + rsi]
    rax = v2792;

    // 0x1429b4f8a: mov r13, r15
    r13 = v3858;

    // 0x1429b4f91: sub r13, rax
    r13 = t31;

    // 0x1429b4f94: mov r15, qword ptr [rbp - 0x20]
    r15 = v3013;

    // 0x1429b4f98: mov r14, r15
    r14 = v4343;

    // 0x1429b4fc3: mov rax, rbx
    rax = v4227;

    // 0x1429b4fc6: imul rdx, rbx
    rdx = v4387;

    // 0x1429b4fea: mov r9, qword ptr [rbp - 0x10]
    r9 = v2838;

    // 0x1429b4fee: imul rbx, r9
    rbx = v4428;

    // 0x1429b5016: add rdi, rsi
    rdi = v4503;

    // 0x1429b5026: add rdx, rcx
    rdx = t32;

    // 0x1429b5036: sub rdx, rcx
    rdx = t33;

    // 0x1429b5043: add r10, rdx
    r10 = t34;

    // 0x1429b505a: imul r10, r9
    r10 = v4559;

    // 0x1429b505e: add rsi, r10
    rsi = t35;

    // 0x1429b506e: add rcx, r13
    rcx = t36;

    // 0x1429b507b: add rdx, rcx
    rdx = t37;

    // 0x1429b507e: imul rdx, rax
    rdx = v4616;

    // 0x1429b5092: sub rcx, rdx
    rcx = t38;

    // 0x1429b509f: add r12, rcx
    r12 = t39;

    // 0x1429b50a2: imul r12, r9
    r12 = v4655;

    // 0x1429b50a6: add r12, rdx
    r12 = t40;

    // 0x1429b50b6: add rcx, r13
    rcx = t41;

    // 0x1429b50c3: add r8, rcx
    r8 = t42;

    // 0x1429b50c6: mov rax, qword ptr [rbp - 0xa8]
    rax = v4318;

    // 0x1429b50cd: mov rcx, rax
    rcx = v4702;

    // 0x1429b50e0: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4095;

    // 0x1429b50e4: mov r10, rdx
    r10 = v4723;

    // 0x1429b50e7: sub r10, rax
    r10 = v4725;

    // 0x1429b50ea: mov r15, rdx
    r15 = v4723;

    // 0x1429b50f1: mov rbx, rax
    rbx = v4702;

    // 0x1429b5111: or r15, r10
    r15 = v4753;

    // 0x1429b511e: mov rbx, r15
    rbx = v4807;

    // 0x1429b5121: xor rbx, r10
    rbx = v4814;

    // 0x1429b5128: mov rcx, rbx
    rcx = v4825;

    // 0x1429b512f: mov rdx, rbx
    rdx = v4825;

    // 0x1429b5136: shr rdx, cl
    rdx = v4840;

    // 0x1429b5140: mov r14, rdx
    r14 = v4861;

    // 0x1429b514d: mov rdx, r15
    rdx = v4807;

    // 0x1429b5150: xor r15, r10
    r15 = v4867;

    // 0x1429b5157: mov rcx, r15
    rcx = v4878;

    // 0x1429b515e: mov rbx, r15
    rbx = v4878;

    // 0x1429b5197: mov rax, rdx
    rax = v4869;

    // 0x1429b51a1: xor rax, rbx
    rax = v4954;

    // 0x1429b51a8: mov rcx, rax
    rcx = v4976;

    // 0x1429b51af: mov r15, rax
    r15 = v4976;

    // 0x1429b51b6: shr r15, cl
    r15 = v4991;

    // 0x1429b51ce: or r10, qword ptr [rbp - 0x50]
    r10 = v3894;

    // 0x1429b5202: xor rdx, rsi
    rdx = v5093;

    // 0x1429b5209: mov rcx, rdx
    rcx = v5102;

    // 0x1429b5210: mov rbx, rdx
    rbx = v5102;

    // 0x1429b523e: or rsi, rax
    rsi = v5091;

    // 0x1429b5241: or rsi, r10
    rsi = v5029;

    // 0x1429b526b: mov r15, qword ptr [rbp - 0x38]
    r15 = v4079;

    // 0x1429b5275: imul r8, rsi
    r8 = v4694;

    // 0x1429b5279: sub r8, r12
    r8 = t43;

    // 0x1429b527c: lea rax, [r12 + rbp]
    rax = t44;

    // 0x1429b5280: add rax, -0x58
    rax = t45;

    // 0x1429b529d: add rax, r13
    rax = t46;

    // 0x1429b52aa: add rcx, rax
    rcx = t47;

    // 0x1429b52be: mov rbx, qword ptr [rbp - 0x48]
    rbx = v3357;

    // 0x1429b52c2: imul rcx, rbx
    rcx = v5344;

    // 0x1429b52c6: sub rdx, rcx
    rdx = t48;

    // 0x1429b52d3: add rax, rdx
    rax = t49;

    // 0x1429b52d6: imul rax, r9
    rax = v5385;

    // 0x1429b52da: add rax, rcx
    rax = t50;

    // 0x1429b52ea: add rdx, r13
    rdx = t51;

    // 0x1429b52f7: add rcx, rdx
    rcx = t52;

    // 0x1429b52fa: imul rcx, rsi
    rcx = v5424;

    // 0x1429b5331: mov r13, r15
    r13 = v5273;

    // 0x1429b5341: sub rcx, rax
    rcx = t53;

    // 0x1429b5344: add rax, rbp
    rax = t54;

    // 0x1429b5347: add rax, -0x58
    rax = t55;

    // 0x1429b535f: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2842;

    // 0x1429b5363: sub rcx, r8
    rcx = t56;

    // 0x1429b5370: add rax, rcx
    rax = t57;

    // 0x1429b5373: mov cl, byte ptr [rbp - 1]
    rcx = t58;

    // 0x1429b5376: or cl, r13b
    rcx = t58;

    // 0x1429b5380: add r8, qword ptr [rbp - 0x90]
    r8 = t59;

    // 0x1429b5387: add r8, rax
    r8 = v5610;

    // 0x1429b5397: mov rax, qword ptr [rbp - 0x68]
    rax = v4444;

    // 0x1429b53b3: mov r11, qword ptr [rbp - 0x80]
    r11 = v3556;

    // 0x1429b53b7: mov rsi, r11
    rsi = v5667;

    // 0x1429b53c8: mov rax, rsi
    rax = v5671;

    // 0x1429b53ce: mov rcx, rax
    rcx = v5682;

    // 0x1429b53d1: add r12, rdi
    r12 = v5659;

    // 0x1429b53f2: mov r15, r11
    r15 = v5667;

    // 0x1429b5404: add rax, rcx
    rax = v5687;

    // 0x1429b5411: add rdi, rdi
    rdi = v5770;

    // 0x1429b5419: lea rcx, [rax + rsi]
    rcx = v5785;

    // 0x1429b541d: mov r10, rcx
    r10 = v5787;

    // 0x1429b5420: sub rcx, rdi
    rcx = v5787;

    // 0x1429b5426: mov r14, rax
    r14 = v5752;

    // 0x1429b5475: mov rdx, r11
    rdx = v5667;

    // 0x1429b5478: xor rdx, rax
    rdx = v5922;

    // 0x1429b547f: mov rcx, rdx
    rcx = v5933;

    // 0x1429b5486: mov rsi, rdx
    rsi = v5933;

    // 0x1429b548d: shr rsi, cl
    rsi = v5948;

    // 0x1429b549b: mov r13, rsi
    r13 = v5973;

    // 0x1429b54ac: mov r9, qword ptr [rbp - 0x40]
    r9 = v4095;

    // 0x1429b54b0: mov rax, r9
    rax = v5995;

    // 0x1429b54b3: xor rax, rsi
    rax = v5993;

    // 0x1429b54ba: mov rcx, rax
    rcx = v6006;

    // 0x1429b54c1: mov rdx, rax
    rdx = v6006;

    // 0x1429b54d8: mov r10, r9
    r10 = v5995;

    // 0x1429b54db: xor r10, rdi
    r10 = v6042;

    // 0x1429b54e2: mov rcx, r10
    rcx = v6053;

    // 0x1429b54e9: mov rax, r10
    rax = v6053;

    // 0x1429b550b: mov rdi, r9
    rdi = v5995;

    // 0x1429b550e: xor rdi, rsi
    rdi = v6104;

    // 0x1429b5515: mov rcx, rdi
    rcx = v6115;

    // 0x1429b551c: mov r10, rdi
    r10 = v6115;

    // 0x1429b5557: imul rdi, rbx
    rdi = v6182;

    // 0x1429b5582: mov r8, r9
    r8 = v5995;

    // 0x1429b5585: mov r11, r9
    r11 = v5995;

    // 0x1429b5588: xor r8, rsi
    r8 = v6225;

    // 0x1429b558f: mov rcx, r8
    rcx = v6238;

    // 0x1429b5596: mov r10, r8
    r10 = v6238;

    // 0x1429b55cb: mov r9, rsi
    r9 = v6315;

    // 0x1429b55d8: mov r8, r11
    r8 = v6229;

    // 0x1429b55db: xor r8, rsi
    r8 = v6319;

    // 0x1429b55e2: mov rcx, r8
    rcx = v6330;

    // 0x1429b55e9: mov r10, r8
    r10 = v6330;

    // 0x1429b5608: mov rax, r10
    rax = v6388;

    // 0x1429b5625: mov rsi, r15
    rsi = v5735;

    // 0x1429b5628: xor rsi, rax
    rsi = v6426;

    // 0x1429b562f: mov rcx, rsi
    rcx = v6437;

    // 0x1429b5636: mov rdx, rsi
    rdx = v6437;

    // 0x1429b5644: add r8, rdi
    r8 = v6190;

    // 0x1429b5658: mov rsi, r15
    rsi = v5735;

    // 0x1429b565b: xor rsi, rax
    rsi = v6489;

    // 0x1429b5662: mov rcx, rsi
    rcx = v6500;

    // 0x1429b5669: mov rdi, rsi
    rdi = v6500;

    // 0x1429b567a: mov rax, qword ptr [rbp - 0x88]
    rax = v3240;

    // 0x1429b5681: mov r9, qword ptr [rbp - 0x10]
    r9 = v2838;

    // 0x1429b5699: imul r10, rax
    r10 = v6564;

    // 0x1429b56c3: mov rdi, r15
    rdi = v5735;

    // 0x1429b56c6: xor rdi, rsi
    rdi = v6612;

    // 0x1429b56cd: mov rcx, rdi
    rcx = v6623;

    // 0x1429b56d4: mov rbx, rdi
    rbx = v6623;

    // 0x1429b570f: mov rbx, r15
    rbx = v5735;

    // 0x1429b5712: mov r11, r15
    r11 = v5735;

    // 0x1429b5715: xor rbx, rsi
    rbx = v6706;

    // 0x1429b571c: mov rcx, rbx
    rcx = v6719;

    // 0x1429b5723: mov r15, rbx
    r15 = v6719;

    // 0x1429b5755: mov r9, rcx
    r9 = v6790;

    // 0x1429b5762: mov rdi, r11
    rdi = v6710;

    // 0x1429b5765: xor rdi, rsi
    rdi = v6799;

    // 0x1429b576c: mov rcx, rdi
    rcx = v6810;

    // 0x1429b5773: mov r11, rdi
    r11 = v6810;

    // 0x1429b5780: mov r12, r9
    r12 = v6839;

    // 0x1429b579c: mov rdx, r11
    rdx = v6870;

    // 0x1429b57ac: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3910;

    // 0x1429b57b0: mov r15, rdi
    r15 = v6902;

    // 0x1429b57b3: xor r15, rsi
    r15 = v6900;

    // 0x1429b57ba: mov rcx, r15
    rcx = v6913;

    // 0x1429b57c1: mov rax, r15
    rax = v6913;

    // 0x1429b57e9: mov r15, rdi
    r15 = v6902;

    // 0x1429b57ec: xor r15, rsi
    r15 = v6963;

    // 0x1429b57f3: mov rcx, r15
    rcx = v6974;

    // 0x1429b57fa: mov rdx, r15
    rdx = v6974;

    // 0x1429b5825: mov r15, rdi
    r15 = v6902;

    // 0x1429b5828: xor r15, rax
    r15 = v7030;

    // 0x1429b582f: mov rcx, r15
    rcx = v7041;

    // 0x1429b5836: mov r13, r15
    r13 = v7041;

    // 0x1429b5861: xor rdi, r15
    rdi = v7097;

    // 0x1429b5868: mov rcx, rdi
    rcx = v7106;

    // 0x1429b586f: mov r13, rdi
    r13 = v7106;

    // 0x1429b58a2: add r10, r9
    r10 = v6572;

    // 0x1429b58b5: mov r11, qword ptr [rbp - 0x38]
    r11 = v4079;

    // 0x1429b58c4: mov rax, qword ptr [rbp - 0xf0]
    rax = v5158;

    // 0x1429b58cb: or rax, qword ptr [rbp - 0xf8]
    rax = v4934;

    // 0x1429b58e2: mov r15, qword ptr [rbp - 0xa0]
    r15 = v4869;

    // 0x1429b58e9: xor r15, rsi
    r15 = v7252;

    // 0x1429b58f0: mov rcx, r15
    rcx = v7263;

    // 0x1429b58f7: mov rdi, r15
    rdi = v7263;

    // 0x1429b5904: mov r12, qword ptr [rbp - 0x28]
    r12 = v5078;

    // 0x1429b591d: mov rcx, rdi
    rcx = v7314;

    // 0x1429b5923: sub rcx, r9
    rcx = v7334;

    // 0x1429b5926: sub rcx, rdx
    rcx = v7342;

    // 0x1429b5936: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3894;

    // 0x1429b5947: mov r15, qword ptr [rbp - 0x80]
    r15 = v3556;

    // 0x1429b594b: xor r15, rsi
    r15 = v7377;

    // 0x1429b5952: mov rcx, r15
    rcx = v7388;

    // 0x1429b5959: mov r11, r15
    r11 = v7388;

    // 0x1429b5972: mov rcx, r11
    rcx = v7428;

    // 0x1429b5978: sub rcx, r9
    rcx = v7448;

    // 0x1429b597f: mov rbx, r12
    rbx = v7296;

    // 0x1429b5982: sub rcx, rdx
    rcx = v7456;

    // 0x1429b5985: sub rcx, rax
    rcx = v7470;

    // 0x1429b599f: add r8, rdx
    r8 = v7504;

    // 0x1429b59a2: add r8, rax
    r8 = v7512;

    // 0x1429b59b2: mov r9, qword ptr [rbp - 0x88]
    r9 = v3240;

    // 0x1429b59c2: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4095;

    // 0x1429b59d1: add rax, rsi
    rax = v7530;

    // 0x1429b59d8: mov r8, qword ptr [rbp - 0x108]
    r8 = v2974;

    // 0x1429b59df: sub r8, rdx
    r8 = v7600;

    // 0x1429b59e2: mov r11, qword ptr [rbp - 0x18]
    r11 = v6359;

    // 0x1429b59e6: or r11, qword ptr [rbp - 0x48]
    r11 = v3357;

    // 0x1429b59ea: mov rcx, r11
    rcx = v7612;

    // 0x1429b59ed: imul rcx, r8
    rcx = v7602;

    // 0x1429b59f1: mov r13, qword ptr [rbp - 0xd8]
    r13 = v6210;

    // 0x1429b59f8: mov rsi, r13
    rsi = v7625;

    // 0x1429b59fb: sub rsi, rdx
    rsi = v7627;

    // 0x1429b59fe: add rdx, rcx
    rdx = v7621;

    // 0x1429b5a01: sub rsi, rcx
    rsi = t60;

    // 0x1429b5a04: sub r8, rcx
    r8 = t61;

    // 0x1429b5a07: mov r12, qword ptr [rbp - 0x20]
    r12 = v6544;

    // 0x1429b5a0b: imul rsi, r12
    rsi = v7645;

    // 0x1429b5a0f: add rdx, rsi
    rdx = t62;

    // 0x1429b5a12: sub r8, rsi
    r8 = t63;

    // 0x1429b5a15: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7212;

    // 0x1429b5a19: or rcx, rdi
    rcx = v7370;

    // 0x1429b5a1c: mov rsi, rcx
    rsi = v7685;

    // 0x1429b5a1f: mov rax, qword ptr [rbp - 0x30]
    rax = v6839;

    // 0x1429b5a23: or rsi, rax
    rsi = v7694;

    // 0x1429b5a26: or rsi, rbx
    rsi = v7468;

    // 0x1429b5a31: add rsi, rdx
    rsi = v7667;

    // 0x1429b5a41: mov r8, qword ptr [rbp - 0x110]
    r8 = v2987;

    // 0x1429b5a48: sub r8, rdx
    r8 = t64;

    // 0x1429b5a55: add rdi, r8
    rdi = t65;

    // 0x1429b5a58: mov r8, r11
    r8 = v7612;

    // 0x1429b5a5b: imul r8, rdi
    r8 = v7754;

    // 0x1429b5a6c: add r10, qword ptr [rbp - 0x90]
    r10 = t66;

    // 0x1429b5a73: sub r10, rdx
    r10 = t67;

    // 0x1429b5a76: sub r10, r8
    r10 = t68;

    // 0x1429b5a83: add r15, r10
    r15 = t69;

    // 0x1429b5a86: sub rdi, r8
    rdi = t70;

    // 0x1429b5a89: add r8, rdx
    r8 = t71;

    // 0x1429b5a8c: mov rdx, rax
    rdx = v7694;

    // 0x1429b5a8f: or rdx, r12
    rdx = v7661;

    // 0x1429b5a92: imul r15, rdx
    r15 = v7803;

    // 0x1429b5a96: sub rdi, r15
    rdi = t72;

    // 0x1429b5a99: add r8, r15
    r8 = t73;

    // 0x1429b5aa6: add r10, r8
    r10 = t74;

    // 0x1429b5aa9: or rcx, rbx
    rcx = v7468;

    // 0x1429b5ab0: add r10, rdi
    r10 = v7858;

    // 0x1429b5ab3: mov r12, qword ptr [rbp - 0xc8]
    r12 = v6686;

    // 0x1429b5ac1: mov r15, qword ptr [rbp - 0x118]
    r15 = v3000;

    // 0x1429b5ac8: sub r15, r13
    r15 = v7894;

    // 0x1429b5ad1: mov r8b, byte ptr [rbp - 1]
    r8 = t75;

    // 0x1429b5adf: mov r12, qword ptr [rbp - 0x100]
    r12 = v2673;

    // 0x1429b5ae6: mov rbx, qword ptr [rbp - 0x78]
    rbx = v7581;

    // 0x1429b5af8: setne sil
    rsi = t76;

    // 0x1429b5afc: or sil, r8b
    rsi = t76;

    // 0x1429b5aff: and sil, dil
    rsi = t77;

    // 0x1429b5b06: or rsi, rcx
    rsi = v7866;

    // 0x1429b5b0d: add rsi, r13
    rsi = v7625;

    // 0x1429b5b22: mov rdi, qword ptr [rbp - 0x40]
    rdi = v4095;

    // 0x1429b5b43: or rsi, rdi
    rsi = v8054;

    // 0x1429b5b46: mov r15, qword ptr [rbp - 0x120]
    r15 = v3039;

    // 0x1429b5b4d: sub r15, rsi
    r15 = v8068;

    // 0x1429b5b50: mov rdi, r11
    rdi = v7612;

    // 0x1429b5b53: imul rdi, r15
    rdi = v8070;

    // 0x1429b5b64: sub r8, rsi
    r8 = v8086;

    // 0x1429b5b67: sub r8, rdi
    r8 = t78;

    // 0x1429b5b74: add r10, r8
    r10 = t79;

    // 0x1429b5b77: add rsi, rdi
    rsi = v8080;

    // 0x1429b5b7a: mov r8, r15
    r8 = v8070;

    // 0x1429b5b80: imul r10, rdx
    r10 = v8111;

    // 0x1429b5b84: add rsi, r10
    rsi = t80;

    // 0x1429b5b87: sub r8, r10
    r8 = t81;

    // 0x1429b5b8e: add r8, rsi
    r8 = v8141;

    // 0x1429b5ba6: mov r10, qword ptr [rbp - 0x80]
    r10 = v3556;

    // 0x1429b5bba: mov r8, r11
    r8 = v7612;

    // 0x1429b5bbd: imul r8, r10
    r8 = v8201;

    // 0x1429b5bcd: imul r14, rdx
    r14 = v8231;

    // 0x1429b5be8: add rsi, r10
    rsi = v8269;

    // 0x1429b5c00: mov r8, qword ptr [rbp - 0x128]
    r8 = v3052;

    // 0x1429b5c07: mov r9, qword ptr [rbp - 0xa8]
    r9 = v4318;

    // 0x1429b5c0e: sub r8, r9
    r8 = v8309;

    // 0x1429b5c11: imul r11, r8
    r11 = v8313;

    // 0x1429b5c15: sub rsi, r9
    rsi = v8302;

    // 0x1429b5c18: sub rsi, r11
    rsi = t82;

    // 0x1429b5c25: add rdi, rsi
    rdi = t83;

    // 0x1429b5c28: imul rdi, rdx
    rdi = v8343;

    // 0x1429b5c2c: lea rdx, [r11 + r9]
    rdx = v8321;

    // 0x1429b5c30: mov rsi, r8
    rsi = v8313;

    // 0x1429b5c36: add rdx, rdi
    rdx = t84;

    // 0x1429b5c39: sub rsi, rdi
    rsi = t85;

    // 0x1429b5c40: add rsi, rdx
    rsi = v8367;

    // 0x1429b5c4b: mov r15, qword ptr [rbp - 0xb0]
    r15 = v2961;

    // 0x1429b5c52: mov rax, r15
    rax = v8406;

    // 0x1429b5c58: mov rsi, rax
    rsi = v8410;

    // 0x1429b5c5b: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5973;

    // 0x1429b5c74: sub rsi, rdx
    rsi = v8422;

    // 0x1429b5c77: add rdx, rcx
    rdx = v8420;

    // 0x1429b5c87: mov r13, qword ptr [rbp - 0x30]
    r13 = v6839;

    // 0x1429b5c99: mov r11, qword ptr [rbp - 0xa0]
    r11 = v4869;

    // 0x1429b5ca0: mov r10, r11
    r10 = v8478;

    // 0x1429b5ca3: xor r10, r9
    r10 = v8476;

    // 0x1429b5caa: mov rcx, r10
    rcx = v8489;

    // 0x1429b5cb1: mov rdi, r10
    rdi = v8489;

    // 0x1429b5cbb: add rdx, r8
    rdx = v8452;

    // 0x1429b5cbe: sub rsi, r8
    rsi = v8444;

    // 0x1429b5cd2: mov r10, r11
    r10 = v8478;

    // 0x1429b5cd5: xor r10, r8
    r10 = v8545;

    // 0x1429b5cdc: mov rcx, r10
    rcx = v8556;

    // 0x1429b5ce3: mov r9, r10
    r9 = v8556;

    // 0x1429b5d11: mov r8, rdi
    r8 = v8614;

    // 0x1429b5d21: mov r10, qword ptr [rbp - 0x90]
    r10 = v3858;

    // 0x1429b5d28: lea r9, [rdi + r10]
    r9 = t86;

    // 0x1429b5d2c: and r9, rcx
    r9 = t87;

    // 0x1429b5d3c: mov r14, qword ptr [rbp - 0x10]
    r14 = v7212;

    // 0x1429b5d44: sub rsi, rcx
    rsi = v8526;

    // 0x1429b5d47: shr r10, 0x23
    r10 = t88;

    // 0x1429b5d52: adc edi, r10d
    rdi = t89;

    // 0x1429b5d55: shl rdi, 0x23
    rdi = t90;

    // 0x1429b5d59: add rdi, r9
    rdi = t91;

    // 0x1429b5d5c: add rdi, rsi
    rdi = t92;

    // 0x1429b5d69: add r8, rdi
    r8 = t93;

    // 0x1429b5d6c: mov r10, qword ptr [rbp - 0x28]
    r10 = v7468;

    // 0x1429b5d74: sub rsi, r8
    rsi = v8660;

    // 0x1429b5d84: mov rsi, r15
    rsi = v8406;

    // 0x1429b5d8a: add rdx, rcx
    rdx = v8758;

    // 0x1429b5d8d: add rdx, r8
    rdx = v8766;

    // 0x1429b5d9d: mov r15, qword ptr [rbp - 0x50]
    r15 = v7370;

    // 0x1429b5da5: add rcx, rdi
    rcx = v8784;

    // 0x1429b5dbe: mov r11, qword ptr [rbp - 0x98]
    r11 = v3026;

    // 0x1429b5dc9: mov rdi, rsi
    rdi = v8756;

    // 0x1429b5dcc: add rdx, rcx
    rdx = v8825;

    // 0x1429b5de4: sub rcx, rsi
    rcx = v8819;

    // 0x1429b5df1: add rdx, rcx
    rdx = v8867;

    // 0x1429b5e02: add rsi, rcx
    rsi = v8879;

    // 0x1429b5e0f: add rcx, rsi
    rcx = v8891;

    // 0x1429b5e16: add rcx, rdx
    rcx = v8893;

    // 0x1429b5e21: mov rsi, qword ptr [rbp - 0x68]
    rsi = v6388;

    // 0x1429b5e25: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v6870;

    // 0x1429b5e43: sub rax, rcx
    rax = v8950;

    // 0x1429b5e56: add rsi, rcx
    rsi = v8976;

    // 0x1429b5e6a: add rax, rdx
    rax = v8994;

    // 0x1429b5e98: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3357;

    // 0x1429b5e9c: imul rax, rcx
    rax = v9054;

    // 0x1429b5eaa: imul rdx, rcx
    rdx = v9062;

    // 0x1429b5ec0: sub rdx, rcx
    rdx = v9064;

    // 0x1429b5ed0: imul rsi, qword ptr [rbp - 0x20]
    rsi = v9092;

    // 0x1429b5ee9: sub rdx, rdi
    rdx = v9104;

    // 0x1429b5efd: sub rdx, r8
    rdx = v9126;

    // 0x1429b5f11: sub rdx, r9
    rdx = v9148;

    // 0x1429b5f28: add rax, rcx
    rax = v9192;

    // 0x1429b5f2e: add rax, rdi
    rax = v9208;

    // 0x1429b5f31: add rax, r8
    rax = v9216;

    // 0x1429b5f34: add rax, r9
    rax = v9224;

    // 0x1429b5f37: add rax, r10
    rax = v9232;

    // 0x1429b5f51: pop rbp
    rbp = v2057;

    // 0x1404653c2: mov rsp, r12
    rsp = v7924;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7725;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7877;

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
    rsi = v7990;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8161;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8281;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8387;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404653d2: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t94;
    *(uint8_t*)0x7fff001fee4e = t95;
    *(uint8_t*)0x7fff001fee4d = t96;
    *(uint8_t*)0x7fff001fee4c = t97;
    *(uint8_t*)0x7fff001fee4b = t98;
    *(uint8_t*)0x7fff001fee4a = t99;
    *(uint8_t*)0x7fff001fee49 = t100;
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
    *(uint8_t*)0x7fff001fee77 = t101;
    *(uint8_t*)0x7fff001fee76 = t102;
    *(uint8_t*)0x7fff001fee75 = t103;
    *(uint8_t*)0x7fff001fee74 = t104;
    *(uint8_t*)0x7fff001fee73 = t105;
    *(uint8_t*)0x7fff001fee72 = t106;
    *(uint8_t*)0x7fff001fee71 = t107;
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
    *(uint8_t*)0x7fff001fee97 = t108;
    *(uint8_t*)0x7fff001fee96 = t109;
    *(uint8_t*)0x7fff001fee95 = t110;
    *(uint8_t*)0x7fff001fee94 = t111;
    *(uint8_t*)0x7fff001fee93 = t112;
    *(uint8_t*)0x7fff001fee92 = t113;
    *(uint8_t*)0x7fff001fee91 = t114;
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
    *(uint8_t*)0x7fff001feecf = t115;
    *(uint8_t*)0x7fff001feece = t116;
    *(uint8_t*)0x7fff001feecd = t117;
    *(uint8_t*)0x7fff001feecc = t118;
    *(uint8_t*)0x7fff001feecb = t119;
    *(uint8_t*)0x7fff001feeca = t120;
    *(uint8_t*)0x7fff001feec9 = t121;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t122;
    *(uint8_t*)0x7fff001fee26 = t123;
    *(uint8_t*)0x7fff001fee25 = t124;
    *(uint8_t*)0x7fff001fee24 = t125;
    *(uint8_t*)0x7fff001fee23 = t126;
    *(uint8_t*)0x7fff001fee22 = t127;
    *(uint8_t*)0x7fff001fee21 = t128;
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
    *(uint8_t*)0x7fff001fef2f = t129;
    *(uint8_t*)0x7fff001fef2e = t130;
    *(uint8_t*)0x7fff001fef2d = t131;
    *(uint8_t*)0x7fff001fef2c = t132;
    *(uint8_t*)0x7fff001fef2b = t133;
    *(uint8_t*)0x7fff001fef2a = t134;
    *(uint8_t*)0x7fff001fef29 = t135;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t136;
    *(uint8_t*)0x7fff001fef3e = t137;
    *(uint8_t*)0x7fff001fef3d = t138;
    *(uint8_t*)0x7fff001fef3c = t139;
    *(uint8_t*)0x7fff001fef3b = t140;
    *(uint8_t*)0x7fff001fef3a = t141;
    *(uint8_t*)0x7fff001fef39 = t142;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t143;
    *(uint8_t*)0x7fff001fef46 = t144;
    *(uint8_t*)0x7fff001fef45 = t145;
    *(uint8_t*)0x7fff001fef44 = t146;
    *(uint8_t*)0x7fff001fef43 = t147;
    *(uint8_t*)0x7fff001fef42 = t148;
    *(uint8_t*)0x7fff001fef41 = t149;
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
    *(uint8_t*)0x7fff001fef67 = t150;
    *(uint8_t*)0x7fff001fef66 = t151;
    *(uint8_t*)0x7fff001fef65 = t152;
    *(uint8_t*)0x7fff001fef64 = t153;
    *(uint8_t*)0x7fff001fef63 = t154;
    *(uint8_t*)0x7fff001fef62 = t155;
    *(uint8_t*)0x7fff001fef61 = t156;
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
    *(uint8_t*)0x7fff001fef97 = t157;
    *(uint8_t*)0x7fff001fef96 = t158;
    *(uint8_t*)0x7fff001fef95 = t159;
    *(uint8_t*)0x7fff001fef94 = t160;
    *(uint8_t*)0x7fff001fef93 = t161;
    *(uint8_t*)0x7fff001fef92 = t162;
    *(uint8_t*)0x7fff001fef91 = t163;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t164;
    *(uint8_t*)0x7fff001fef9e = t165;
    *(uint8_t*)0x7fff001fef9d = t166;
    *(uint8_t*)0x7fff001fef9c = t167;
    *(uint8_t*)0x7fff001fef9b = t168;
    *(uint8_t*)0x7fff001fef9a = t169;
    *(uint8_t*)0x7fff001fef99 = t170;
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
    *(uint8_t*)0x7fff001fefb7 = t171;
    *(uint8_t*)0x7fff001fefb6 = t172;
    *(uint8_t*)0x7fff001fefb5 = t173;
    *(uint8_t*)0x7fff001fefb4 = t174;
    *(uint8_t*)0x7fff001fefb3 = t175;
    *(uint8_t*)0x7fff001fefb2 = t176;
    *(uint8_t*)0x7fff001fefb1 = t177;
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

    // 0x14047dfda: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14008d8c4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14008d8d5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1429b4a65: push rbp
    *(uint8_t*)0x7fff001fee37 = t150;
    *(uint8_t*)0x7fff001fee36 = t151;
    *(uint8_t*)0x7fff001fee35 = t152;
    *(uint8_t*)0x7fff001fee34 = t153;
    *(uint8_t*)0x7fff001fee33 = t154;
    *(uint8_t*)0x7fff001fee32 = t155;
    *(uint8_t*)0x7fff001fee31 = t156;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1429b4a9f: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x57f5b7b45684b671;

    // 0x1429b4aa2: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1429b4ab3: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x57f5b7b45684b672;

    // 0x1429b4ac4: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t178;
    *(uint8_t*)0x7fff001fee1e = t179;
    *(uint8_t*)0x7fff001fee1d = t180;
    *(uint8_t*)0x7fff001fee1c = t181;
    *(uint8_t*)0x7fff001fee1b = t182;
    *(uint8_t*)0x7fff001fee1a = t183;
    *(uint8_t*)0x7fff001fee19 = t184;
    *(uint64_t*)0x7fff001fee18 = v2842;

    // 0x1429b4adc: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v2838;

    // 0x1429b4b0b: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v2673;

    // 0x1429b4b16: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x2c;
    *(uint8_t*)0x7fff001fed86 = 0xdc;
    *(uint8_t*)0x7fff001fed85 = 0x55;
    *(uint8_t*)0x7fff001fed84 = 0x87;
    *(uint8_t*)0x7fff001fed83 = 0x5e;
    *(uint8_t*)0x7fff001fed82 = 0xec;
    *(uint8_t*)0x7fff001fed81 = 0xc9;
    *(uint64_t*)0x7fff001fed80 = v2961;

    // 0x1429b4b22: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t185;
    *(uint8_t*)0x7fff001fed2e = t186;
    *(uint8_t*)0x7fff001fed2d = t187;
    *(uint8_t*)0x7fff001fed2c = t188;
    *(uint8_t*)0x7fff001fed2b = t189;
    *(uint8_t*)0x7fff001fed2a = t190;
    *(uint8_t*)0x7fff001fed29 = t191;
    *(uint64_t*)0x7fff001fed28 = v2974;

    // 0x1429b4b2e: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t192;
    *(uint8_t*)0x7fff001fed26 = t193;
    *(uint8_t*)0x7fff001fed25 = t194;
    *(uint8_t*)0x7fff001fed24 = t195;
    *(uint8_t*)0x7fff001fed23 = t196;
    *(uint8_t*)0x7fff001fed22 = t197;
    *(uint8_t*)0x7fff001fed21 = t198;
    *(uint64_t*)0x7fff001fed20 = v2987;

    // 0x1429b4b3d: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t199;
    *(uint8_t*)0x7fff001fed1e = t200;
    *(uint8_t*)0x7fff001fed1d = t201;
    *(uint8_t*)0x7fff001fed1c = t202;
    *(uint8_t*)0x7fff001fed1b = t203;
    *(uint8_t*)0x7fff001fed1a = t204;
    *(uint8_t*)0x7fff001fed19 = t205;
    *(uint64_t*)0x7fff001fed18 = v3000;

    // 0x1429b4b4c: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3013;

    // 0x1429b4b58: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v3026;

    // 0x1429b4b67: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t206;
    *(uint8_t*)0x7fff001fed16 = t207;
    *(uint8_t*)0x7fff001fed15 = t208;
    *(uint8_t*)0x7fff001fed14 = t209;
    *(uint8_t*)0x7fff001fed13 = t210;
    *(uint8_t*)0x7fff001fed12 = t211;
    *(uint8_t*)0x7fff001fed11 = t212;
    *(uint64_t*)0x7fff001fed10 = v3039;

    // 0x1429b4b76: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t213;
    *(uint8_t*)0x7fff001fed0e = t214;
    *(uint8_t*)0x7fff001fed0d = t215;
    *(uint8_t*)0x7fff001fed0c = t216;
    *(uint8_t*)0x7fff001fed0b = t217;
    *(uint8_t*)0x7fff001fed0a = t218;
    *(uint8_t*)0x7fff001fed09 = t219;
    *(uint64_t*)0x7fff001fed08 = v3052;

    // 0x1429b4b87: mov qword ptr [rcx + rax], r15
    *(uint64_t*)0x7fff001fed78 = v2792;

    // 0x1429b4c03: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v3147;

    // 0x1429b4c79: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429b4c86: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3357;

    // 0x1429b4c8a: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t220;
    *(uint8_t*)0x7fff001fee0e = t221;
    *(uint8_t*)0x7fff001fee0d = t222;
    *(uint8_t*)0x7fff001fee0c = t223;
    *(uint8_t*)0x7fff001fee0b = t224;
    *(uint8_t*)0x7fff001fee0a = t225;
    *(uint8_t*)0x7fff001fee09 = t226;
    *(uint64_t*)0x7fff001fee08 = v3251;

    // 0x1429b4cad: cmp r12, r9
    *(bytes<0>*)<sym> = 0xe8a3f8e20ba71b12;

    // 0x1429b4cc6: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0xcf;
    *(uint8_t*)0x7fff001fedae = 0x58;
    *(uint8_t*)0x7fff001fedad = 0xf7;
    *(uint8_t*)0x7fff001fedac = 0x66;
    *(uint8_t*)0x7fff001fedab = 0x66;
    *(uint8_t*)0x7fff001fedaa = 0xe4;
    *(uint8_t*)0x7fff001feda9 = 0xb5;
    *(uint64_t*)0x7fff001feda8 = v3240;

    // 0x1429b4cfd: mov qword ptr [rsi + rcx], r15
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v2792;

    // 0x1429b4d89: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3556;

    // 0x1429b4db2: mov qword ptr [rbp - 0x78], r15
    *(uint64_t*)0x7fff001fedb8 = v3652;

    // 0x1429b4e04: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429b4e4c: mov qword ptr [rbp - 0x70], r13
    *(uint64_t*)0x7fff001fedc0 = v3910;

    // 0x1429b4e88: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3894;

    // 0x1429b4ed7: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4095;

    // 0x1429b4f2a: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = t227;
    *(uint8_t*)0x7fff001feda6 = t228;
    *(uint8_t*)0x7fff001feda5 = t229;
    *(uint8_t*)0x7fff001feda4 = t230;
    *(uint8_t*)0x7fff001feda3 = t231;
    *(uint8_t*)0x7fff001feda2 = t232;
    *(uint8_t*)0x7fff001feda1 = t233;
    *(uint64_t*)0x7fff001feda0 = v3858;

    // 0x1429b4f6e: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v4079;

    // 0x1429b4f83: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4318;

    // 0x1429b4f9e: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v4347;

    // 0x1429b4ffc: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v4444;

    // 0x1429b50fb: cmp r10, rcx
    *(bytes<0>*)<sym> = v4753;

    // 0x1429b5102: cmp rcx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1429b5182: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4934;

    // 0x1429b519a: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4869;

    // 0x1429b51c3: mov qword ptr [rcx + rdi], rsi
    *(uint8_t*)0x7fff001ff037 = t234;
    *(uint8_t*)0x7fff001ff036 = t235;
    *(uint8_t*)0x7fff001ff035 = t236;
    *(uint8_t*)0x7fff001ff034 = t237;
    *(uint8_t*)0x7fff001ff033 = t238;
    *(uint8_t*)0x7fff001ff032 = t239;
    *(uint8_t*)0x7fff001ff031 = t240;
    *(uint64_t*)0x7fff001ff030 = v4589;

    // 0x1429b51d5: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = 0x78;
    *(uint8_t*)0x7fff001fed4e = 0x89;
    *(uint8_t*)0x7fff001fed4d = 0xa4;
    *(uint8_t*)0x7fff001fed4c = 0x32;
    *(uint8_t*)0x7fff001fed4b = 0xe6;
    *(uint8_t*)0x7fff001fed4a = 0x2c;
    *(uint8_t*)0x7fff001fed49 = 0xf6;
    *(uint64_t*)0x7fff001fed48 = v4865;

    // 0x1429b51ea: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429b51f1: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v5078;

    // 0x1429b5233: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5158;

    // 0x1429b528c: mov byte ptr [r8 + rax], r10b
    *(uint8_t*)0x7fff001ff028 = 0x0;

    // 0x1429b534f: mov dword ptr [rcx + rax], edx
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x1;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint32_t*)0x7fff001ff020 = 0x100;

    // 0x1429b544b: cmp rcx, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429b5453: cmp r10, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429b549e: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x71;
    *(uint8_t*)0x7fff001fedd6 = 0x90;
    *(uint8_t*)0x7fff001fedd5 = 0x85;
    *(uint8_t*)0x7fff001fedd4 = 0x17;
    *(uint8_t*)0x7fff001fedd3 = 0xc4;
    *(uint8_t*)0x7fff001fedd2 = 0x24;
    *(uint8_t*)0x7fff001fedd1 = 0x6b;
    *(uint64_t*)0x7fff001fedd0 = v5973;

    // 0x1429b556e: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v6210;

    // 0x1429b55aa: mov qword ptr [rcx + r12], r14
    *(uint8_t*)0x7fff001ff00f = 0x18;
    *(uint8_t*)0x7fff001ff00e = 0x9c;
    *(uint8_t*)0x7fff001ff00d = 0x8a;
    *(uint8_t*)0x7fff001ff00c = 0x9e;
    *(uint8_t*)0x7fff001ff00b = 0xf2;
    *(uint8_t*)0x7fff001ff00a = 0x54;
    *(uint8_t*)0x7fff001ff009 = 0xdc;
    *(uint64_t*)0x7fff001ff008 = v5915;

    // 0x1429b55c4: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xa3139721d3a177e5;

    // 0x1429b55f6: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6359;

    // 0x1429b5604: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x27;
    *(uint8_t*)0x7fff001fedce = 0xbb;
    *(uint8_t*)0x7fff001fedcd = 0x52;
    *(uint8_t*)0x7fff001fedcc = 0x74;
    *(uint8_t*)0x7fff001fedcb = 0x90;
    *(uint8_t*)0x7fff001fedca = 0x57;
    *(uint8_t*)0x7fff001fedc9 = 0x3f;
    *(uint64_t*)0x7fff001fedc8 = v6388;

    // 0x1429b5688: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6544;

    // 0x1429b56af: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0xea;
    *(uint8_t*)0x7fff001fed66 = 0xf1;
    *(uint8_t*)0x7fff001fed65 = 0x5e;
    *(uint8_t*)0x7fff001fed64 = 0x79;
    *(uint8_t*)0x7fff001fed63 = 0x9c;
    *(uint8_t*)0x7fff001fed62 = 0xcb;
    *(uint8_t*)0x7fff001fed61 = 0x87;
    *(uint64_t*)0x7fff001fed60 = v6592;

    // 0x1429b56fa: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0xd3;
    *(uint8_t*)0x7fff001fed6e = 0x11;
    *(uint8_t*)0x7fff001fed6d = 0xa5;
    *(uint8_t*)0x7fff001fed6c = 0xf8;
    *(uint8_t*)0x7fff001fed6b = 0x30;
    *(uint8_t*)0x7fff001fed6a = 0xb8;
    *(uint8_t*)0x7fff001fed69 = 0x4f;
    *(uint64_t*)0x7fff001fed68 = v6686;

    // 0x1429b5744: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0xef;
    *(uint8_t*)0x7fff001fed76 = 0x97;
    *(uint8_t*)0x7fff001fed75 = 0x7a;
    *(uint8_t*)0x7fff001fed74 = 0x6d;
    *(uint8_t*)0x7fff001fed73 = 0x1c;
    *(uint8_t*)0x7fff001fed72 = 0xcf;
    *(uint8_t*)0x7fff001fed71 = 0xf2;
    *(uint64_t*)0x7fff001fed70 = v6768;

    // 0x1429b5783: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6839;

    // 0x1429b5791: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = 0x2f;
    *(uint8_t*)0x7fff001fed56 = 0x5;
    *(uint8_t*)0x7fff001fed55 = 0x28;
    *(uint8_t*)0x7fff001fed54 = 0x13;
    *(uint8_t*)0x7fff001fed53 = 0x35;
    *(uint8_t*)0x7fff001fed52 = 0x15;
    *(uint8_t*)0x7fff001fed51 = 0xf7;
    *(uint64_t*)0x7fff001fed50 = v6870;

    // 0x1429b58bc: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7212;

    // 0x1429b5919: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x15;
    *(uint8_t*)0x7fff001fedc6 = 0xc3;
    *(uint8_t*)0x7fff001fedc5 = 0x89;
    *(uint8_t*)0x7fff001fedc4 = 0xd7;
    *(uint8_t*)0x7fff001fedc3 = 0x8c;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x1a;
    *(uint64_t*)0x7fff001fedc0 = v7314;

    // 0x1429b596e: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x39;
    *(uint8_t*)0x7fff001fedfe = 0x22;
    *(uint8_t*)0x7fff001fedfd = 0x90;
    *(uint8_t*)0x7fff001fedfc = 0x64;
    *(uint8_t*)0x7fff001fedfb = 0xe8;
    *(uint8_t*)0x7fff001fedfa = 0xf9;
    *(uint8_t*)0x7fff001fedf9 = 0x7c;
    *(uint64_t*)0x7fff001fedf8 = v7428;

    // 0x1429b59c9: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7370;

    // 0x1429b59d4: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x46;
    *(uint8_t*)0x7fff001fedbe = 0xf8;
    *(uint8_t*)0x7fff001fedbd = 0xf3;
    *(uint8_t*)0x7fff001fedbc = 0x43;
    *(uint8_t*)0x7fff001fedbb = 0xac;
    *(uint8_t*)0x7fff001fedba = 0x8c;
    *(uint8_t*)0x7fff001fedb9 = 0x22;
    *(uint64_t*)0x7fff001fedb8 = v7581;

    // 0x1429b5a29: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7468;

    // 0x1429b5aea: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = 0x46;
    *(uint8_t*)0x7fff001fee46 = 0xf8;
    *(uint8_t*)0x7fff001fee45 = 0xf3;
    *(uint8_t*)0x7fff001fee44 = 0x43;
    *(uint8_t*)0x7fff001fee43 = 0xac;
    *(uint8_t*)0x7fff001fee42 = 0x8c;
    *(uint8_t*)0x7fff001fee41 = 0x22;
    *(uint64_t*)0x7fff001fee40 = v7926;

    // 0x1429b5aee: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t241;
    *(uint8_t*)0x7fff001fee4e = t242;
    *(uint8_t*)0x7fff001fee4d = t243;
    *(uint8_t*)0x7fff001fee4c = t244;
    *(uint8_t*)0x7fff001fee4b = t245;
    *(uint8_t*)0x7fff001fee4a = t246;
    *(uint8_t*)0x7fff001fee49 = t247;
    *(uint64_t*)0x7fff001fee48 = v7725;

    // 0x1429b5af3: mov qword ptr [r12 + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t248;
    *(uint8_t*)0x7fff001fee76 = t249;
    *(uint8_t*)0x7fff001fee75 = t250;
    *(uint8_t*)0x7fff001fee74 = t251;
    *(uint8_t*)0x7fff001fee73 = t252;
    *(uint8_t*)0x7fff001fee72 = t253;
    *(uint8_t*)0x7fff001fee71 = t254;
    *(uint64_t*)0x7fff001fee70 = v7877;

    // 0x1429b5b10: mov qword ptr [r12 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v7990;

    // 0x1429b5b91: mov qword ptr [r12 + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t255;
    *(uint8_t*)0x7fff001fef2e = t256;
    *(uint8_t*)0x7fff001fef2d = t257;
    *(uint8_t*)0x7fff001fef2c = t258;
    *(uint8_t*)0x7fff001fef2b = t259;
    *(uint8_t*)0x7fff001fef2a = t260;
    *(uint8_t*)0x7fff001fef29 = t261;
    *(uint64_t*)0x7fff001fef28 = v8161;

    // 0x1429b5beb: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x18;
    *(uint8_t*)0x7fff001fef36 = 0x9c;
    *(uint8_t*)0x7fff001fef35 = 0x8a;
    *(uint8_t*)0x7fff001fef34 = 0x9e;
    *(uint8_t*)0x7fff001fef33 = 0xf2;
    *(uint8_t*)0x7fff001fef32 = 0x54;
    *(uint8_t*)0x7fff001fef31 = 0xdc;
    *(uint64_t*)0x7fff001fef30 = v8281;

    // 0x1429b5c43: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t262;
    *(uint8_t*)0x7fff001fefb6 = t263;
    *(uint8_t*)0x7fff001fefb5 = t264;
    *(uint8_t*)0x7fff001fefb4 = t265;
    *(uint8_t*)0x7fff001fefb3 = t266;
    *(uint8_t*)0x7fff001fefb2 = t267;
    *(uint8_t*)0x7fff001fefb1 = t268;
    *(uint64_t*)0x7fff001fefb0 = v8387;

    // 0x1429b5d4f: cmp r9, r8
    *(bytes<0>*)<sym> = t269;

    // 0x1429b5d52: adc edi, r10d
    *(bytes<0>*)<sym> = t270;

    // 0x1429b5da8: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xa1;
    *(uint8_t*)0x7fff001fefde = 0x78;
    *(uint8_t*)0x7fff001fefdd = 0x2b;
    *(uint8_t*)0x7fff001fefdc = 0xd8;
    *(uint8_t*)0x7fff001fefdb = 0xb8;
    *(uint8_t*)0x7fff001fefda = 0xd9;
    *(uint8_t*)0x7fff001fefd9 = 0x79;
    *(uint64_t*)0x7fff001fefd8 = v8798;

    // 0x1429b5e19: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x9;
    *(uint8_t*)0x7fff001fefe6 = 0x3c;
    *(uint8_t*)0x7fff001fefe5 = 0xb;
    *(uint8_t*)0x7fff001fefe4 = 0x4c;
    *(uint8_t*)0x7fff001fefe3 = 0x9d;
    *(uint8_t*)0x7fff001fefe2 = 0xb1;
    *(uint8_t*)0x7fff001fefe1 = 0x6e;
    *(uint64_t*)0x7fff001fefe0 = v8905;

    // 0x1429b5e6d: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0x8c;
    *(uint8_t*)0x7fff001fefee = 0x99;
    *(uint8_t*)0x7fff001fefed = 0x5a;
    *(uint8_t*)0x7fff001fefec = 0xc2;
    *(uint8_t*)0x7fff001fefeb = 0x78;
    *(uint8_t*)0x7fff001fefea = 0x42;
    *(uint8_t*)0x7fff001fefe9 = 0x7;
    *(uint64_t*)0x7fff001fefe8 = v9006;

    // 0x1429b5e86: mov qword ptr [r12 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = 0xaa;
    *(uint8_t*)0x7fff001feff6 = 0x1;
    *(uint8_t*)0x7fff001feff5 = 0x7e;
    *(uint8_t*)0x7fff001feff4 = 0x65;
    *(uint8_t*)0x7fff001feff3 = 0x41;
    *(uint8_t*)0x7fff001feff2 = 0xfb;
    *(uint8_t*)0x7fff001feff1 = 0x45;
    *(uint64_t*)0x7fff001feff0 = v9035;

    // 0x1404653c5: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0x53;
    *(uint64_t*)0x7fff001fee38 = 0x1404653ca;

    // 0x1404653d2: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0x53;
    *(uint64_t*)0x7fff001feff8 = 0x1404653d6;

    // 0x189c8a9ef254f115: add byte ptr [rax], al
    *(uint8_t*)0x189c8a9ef254dc39 = 0xb7;
```
