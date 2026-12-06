# Devirtualized pseudocode — chain bdll_180394fef

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180394fef` |
| seed | `0xbcd5b8f2f59dffc6` |
| insns_emulated | `1004` |
| expected_insns | `912` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 893 |
| raw mem_writes | 1159 |
| stmts after lifting | 2052 |
| constant-only writes before fold | 1356 |
| constant-only writes after fold  | 1356 |
| byte-stores coalesced | 113 |
| stmts killed by DCE | 714 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0xe222aaa2f3bba448
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v2874 - v2868)
    t2 = (v2933 + v2058)
    t3 = (v3646 - v3648)
    t4 = (v4141 - v4134)
    t5 = (v4151 + v4143)
    t6 = (v4161 + v4134)
    t7 = (v4175 - v4165)
    t8 = (v4201 + v4193)
    t9 = -(v4165)
   t10 = (v4248 + v4240)
   t11 = (v4266 + v4258)
   t12 = (v2872 - v4376)
   t13 = (v4378 - v4328)
   t14 = (v4434 + v4426)
   t15 = (v4328 + v4376)
   t16 = -(v6617)
   t17 = (v6655 - v6617)
   t18 = (v6657 - v6638)
   t19 = (v6677 + v6617)
   t20 = (v6719 - v6717)
   t21 = (v6745 - v6717)
   t22 = (v6717 + v6729)
   t23 = (v6747 + v6767)
   t24 = (v6774 - v6729)
   t25 = (v6829 - v6821)
   t26 = (v6839 + v6831)
   t27 = (v6858 - v6979)
   t28 = (v6989 + v6981)
   t29 = (v7024 - v7022)
   t30 = (v7038 - v7022)
   t31 = (v7022 + v7034)
   t32 = (v7040 - v7034)
   t33 = (v6737 - v7087)
   t34 = (v7089 + v6767)
   t35 = (v7137 - v7130)
   t36 = (v7147 + v7139)
   t37 = (v7157 + v7130)
   t38 = -(v7161)
   t39 = (v7179 + v7171)
   t40 = (v7193 - v7161)
   t41 = (v7211 + v7203)
   t42 = (v7261 + v7253)
   t43 = (v7602 * v7600)
   t44 = (v7608 >> 0x20)
   t45 = (v7617 >> 0x3c)
   t46 = (v7610 >> (zext<64>(extract<7:0>(v7619)) & 0x3f))
   t47 = (v7626 ^ v7604)
   t48 = (v7633 * v7600)
   t49 = (v7640 ^ v7598)
   t50 = (v7651 * v7644)
   t51 = (v7657 ^ v7653)
   t52 = (v7644 * v7674)
   t53 = (v7680 ^ v7676)
   t54 = (v7699 * v7596)
   t55 = extract<127:64>((zext<?>(v7699) * 0x23751648))
   t56 = extract<63:0>(bvudiv(concat(v7702, v7701), zext<?>(v7488)))
   t57 = extract<63:0>(bvurem(concat(v7702, v7701), zext<?>(v7488)))
   t58 = extract<63:56>(v2059)
   t59 = extract<55:48>(v2059)
   t60 = extract<47:40>(v2059)
   t61 = extract<39:32>(v2059)
   t62 = extract<31:24>(v2059)
   t63 = extract<23:16>(v2059)
   t64 = extract<15:8>(v2059)
   t65 = extract<63:56>(v2050)
   t66 = extract<55:48>(v2050)
   t67 = extract<47:40>(v2050)
   t68 = extract<39:32>(v2050)
   t69 = extract<31:24>(v2050)
   t70 = extract<23:16>(v2050)
   t71 = extract<15:8>(v2050)
   t72 = extract<63:56>(v2056)
   t73 = extract<55:48>(v2056)
   t74 = extract<47:40>(v2056)
   t75 = extract<39:32>(v2056)
   t76 = extract<31:24>(v2056)
   t77 = extract<23:16>(v2056)
   t78 = extract<15:8>(v2056)
   t79 = extract<63:56>(v2048)
   t80 = extract<55:48>(v2048)
   t81 = extract<47:40>(v2048)
   t82 = extract<39:32>(v2048)
   t83 = extract<31:24>(v2048)
   t84 = extract<23:16>(v2048)
   t85 = extract<15:8>(v2048)
   t86 = extract<63:56>(v2049)
   t87 = extract<55:48>(v2049)
   t88 = extract<47:40>(v2049)
   t89 = extract<39:32>(v2049)
   t90 = extract<31:24>(v2049)
   t91 = extract<23:16>(v2049)
   t92 = extract<15:8>(v2049)
   t93 = extract<63:56>(v2055)
   t94 = extract<55:48>(v2055)
   t95 = extract<47:40>(v2055)
   t96 = extract<39:32>(v2055)
   t97 = extract<31:24>(v2055)
   t98 = extract<23:16>(v2055)
   t99 = extract<15:8>(v2055)
  t100 = extract<63:56>(v2054)
  t101 = extract<55:48>(v2054)
  t102 = extract<47:40>(v2054)
  t103 = extract<39:32>(v2054)
  t104 = extract<31:24>(v2054)
  t105 = extract<23:16>(v2054)
  t106 = extract<15:8>(v2054)
  t107 = extract<63:56>(v2051)
  t108 = extract<55:48>(v2051)
  t109 = extract<47:40>(v2051)
  t110 = extract<39:32>(v2051)
  t111 = extract<31:24>(v2051)
  t112 = extract<23:16>(v2051)
  t113 = extract<15:8>(v2051)
  t114 = extract<63:56>(v2247)
  t115 = extract<55:48>(v2247)
  t116 = extract<47:40>(v2247)
  t117 = extract<39:32>(v2247)
  t118 = extract<31:24>(v2247)
  t119 = extract<23:16>(v2247)
  t120 = extract<15:8>(v2247)
  t121 = extract<63:56>(v2058)
  t122 = extract<55:48>(v2058)
  t123 = extract<47:40>(v2058)
  t124 = extract<39:32>(v2058)
  t125 = extract<31:24>(v2058)
  t126 = extract<23:16>(v2058)
  t127 = extract<15:8>(v2058)
  t128 = extract<63:56>(v2053)
  t129 = extract<55:48>(v2053)
  t130 = extract<47:40>(v2053)
  t131 = extract<39:32>(v2053)
  t132 = extract<31:24>(v2053)
  t133 = extract<23:16>(v2053)
  t134 = extract<15:8>(v2053)
  t135 = extract<63:56>(v2057)
  t136 = extract<55:48>(v2057)
  t137 = extract<47:40>(v2057)
  t138 = extract<39:32>(v2057)
  t139 = extract<31:24>(v2057)
  t140 = extract<23:16>(v2057)
  t141 = extract<15:8>(v2057)
  t142 = extract<63:56>(v2816)
  t143 = extract<55:48>(v2816)
  t144 = extract<47:40>(v2816)
  t145 = extract<39:32>(v2816)
  t146 = extract<31:24>(v2816)
  t147 = extract<23:16>(v2816)
  t148 = extract<15:8>(v2816)
  t149 = extract<63:56>(v2829)
  t150 = extract<55:48>(v2829)
  t151 = extract<47:40>(v2829)
  t152 = extract<39:32>(v2829)
  t153 = extract<31:24>(v2829)
  t154 = extract<23:16>(v2829)
  t155 = extract<15:8>(v2829)
  t156 = extract<63:56>(v2855)
  t157 = extract<55:48>(v2855)
  t158 = extract<47:40>(v2855)
  t159 = extract<39:32>(v2855)
  t160 = extract<31:24>(v2855)
  t161 = extract<23:16>(v2855)
  t162 = extract<15:8>(v2855)
  t163 = extract<63:56>(v2868)
  t164 = extract<55:48>(v2868)
  t165 = extract<47:40>(v2868)
  t166 = extract<39:32>(v2868)
  t167 = extract<31:24>(v2868)
  t168 = extract<23:16>(v2868)
  t169 = extract<15:8>(v2868)
  t170 = extract<63:56>(v2914)
  t171 = extract<55:48>(v2914)
  t172 = extract<47:40>(v2914)
  t173 = extract<39:32>(v2914)
  t174 = extract<31:24>(v2914)
  t175 = extract<23:16>(v2914)
  t176 = extract<15:8>(v2914)
  t177 = extract<63:56>(v2940)
  t178 = extract<55:48>(v2940)
  t179 = extract<47:40>(v2940)
  t180 = extract<39:32>(v2940)
  t181 = extract<31:24>(v2940)
  t182 = extract<23:16>(v2940)
  t183 = extract<15:8>(v2940)
  t184 = extract<63:56>(v2959)
  t185 = extract<55:48>(v2959)
  t186 = extract<47:40>(v2959)
  t187 = extract<39:32>(v2959)
  t188 = extract<31:24>(v2959)
  t189 = extract<23:16>(v2959)
  t190 = extract<15:8>(v2959)
  t191 = extract<63:56>(v2985)
  t192 = extract<55:48>(v2985)
  t193 = extract<47:40>(v2985)
  t194 = extract<39:32>(v2985)
  t195 = extract<31:24>(v2985)
  t196 = extract<23:16>(v2985)
  t197 = extract<15:8>(v2985)
  t198 = extract<63:56>(v3011)
  t199 = extract<55:48>(v3011)
  t200 = extract<47:40>(v3011)
  t201 = extract<39:32>(v3011)
  t202 = extract<31:24>(v3011)
  t203 = extract<23:16>(v3011)
  t204 = extract<15:8>(v3011)
  t205 = extract<63:56>(v3037)
  t206 = extract<55:48>(v3037)
  t207 = extract<47:40>(v3037)
  t208 = extract<39:32>(v3037)
  t209 = extract<31:24>(v3037)
  t210 = extract<23:16>(v3037)
  t211 = extract<15:8>(v3037)
  t212 = extract<63:56>(v4464)
  t213 = extract<55:48>(v4464)
  t214 = extract<47:40>(v4464)
  t215 = extract<39:32>(v4464)
  t216 = extract<31:24>(v4464)
  t217 = extract<23:16>(v4464)
  t218 = extract<15:8>(v4464)
  t219 = extract<63:56>(v4280)
  t220 = extract<55:48>(v4280)
  t221 = extract<47:40>(v4280)
  t222 = extract<39:32>(v4280)
  t223 = extract<31:24>(v4280)
  t224 = extract<23:16>(v4280)
  t225 = extract<15:8>(v4280)
  t226 = extract<63:56>(v6685)
  t227 = extract<55:48>(v6685)
  t228 = extract<47:40>(v6685)
  t229 = extract<39:32>(v6685)
  t230 = extract<31:24>(v6685)
  t231 = extract<23:16>(v6685)
  t232 = extract<15:8>(v6685)
  t233 = extract<63:56>(v6794)
  t234 = extract<55:48>(v6794)
  t235 = extract<47:40>(v6794)
  t236 = extract<39:32>(v6794)
  t237 = extract<31:24>(v6794)
  t238 = extract<23:16>(v6794)
  t239 = extract<15:8>(v6794)
  t240 = extract<63:56>(v7003)
  t241 = extract<55:48>(v7003)
  t242 = extract<47:40>(v7003)
  t243 = extract<39:32>(v7003)
  t244 = extract<31:24>(v7003)
  t245 = extract<23:16>(v7003)
  t246 = extract<15:8>(v7003)
  t247 = extract<63:56>(v7068)
  t248 = extract<55:48>(v7068)
  t249 = extract<47:40>(v7068)
  t250 = extract<39:32>(v7068)
  t251 = extract<31:24>(v7068)
  t252 = extract<23:16>(v7068)
  t253 = extract<15:8>(v7068)
  t254 = extract<63:56>(v7109)
  t255 = extract<55:48>(v7109)
  t256 = extract<47:40>(v7109)
  t257 = extract<39:32>(v7109)
  t258 = extract<31:24>(v7109)
  t259 = extract<23:16>(v7109)
  t260 = extract<15:8>(v7109)
  t261 = extract<63:56>(v7271)
  t262 = extract<55:48>(v7271)
  t263 = extract<47:40>(v7271)
  t264 = extract<39:32>(v7271)
  t265 = extract<31:24>(v7271)
  t266 = extract<23:16>(v7271)
  t267 = extract<15:8>(v7271)
  t268 = extract<63:56>(v7524)
  t269 = extract<55:48>(v7524)
  t270 = extract<47:40>(v7524)
  t271 = extract<39:32>(v7524)
  t272 = extract<31:24>(v7524)
  t273 = extract<23:16>(v7524)
  t274 = extract<15:8>(v7524)
  t275 = extract<63:56>(v7482)
  t276 = extract<55:48>(v7482)
  t277 = extract<47:40>(v7482)
  t278 = extract<39:32>(v7482)
  t279 = extract<31:24>(v7482)
  t280 = extract<23:16>(v7482)
  t281 = extract<15:8>(v7482)
  t282 = extract<63:56>(v7516)
  t283 = extract<55:48>(v7516)
  t284 = extract<47:40>(v7516)
  t285 = extract<39:32>(v7516)
  t286 = extract<31:24>(v7516)
  t287 = extract<23:16>(v7516)
  t288 = extract<15:8>(v7516)
  t289 = (v7510 & v7659)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1814a2347: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180a00db0: mov rbp, rsp
    rbp = v2770;

    // 0x180a00dc1: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180a00dc9: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180a00dd5: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180a00de1: mov r14, qword ptr [r12 + 0x50]
    r14 = v2234;

    // 0x180a00ded: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180a00df9: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2247;

    // 0x180a00e01: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x180a00e10: mov rax, rcx
    rax = v2872;

    // 0x180a00e13: sub rax, rsi
    rax = t1;

    // 0x180a00e31: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x180a00e51: add rdx, qword ptr [r12 + 0x120]
    rdx = t2;

    // 0x180a00e60: mov rdx, qword ptr [r12 + 0xa0]
    rdx = v2055;

    // 0x180a00e6f: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x180a00e7e: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v2051;

    // 0x180a00e9c: mov rdx, qword ptr [r12 + 0x138]
    rdx = v2053;

    // 0x180a00eab: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x180a00eb7: mov rdx, qword ptr [r12 + 0x178]
    rdx = v2057;

    // 0x180a00ed7: mov r8, r11
    r8 = v3050;

    // 0x180a00ef0: or rdx, r8
    rdx = v3065;

    // 0x180a00ef3: mov r8, r11
    r8 = v3050;

    // 0x180a00f16: or rdi, rdx
    rdi = v3154;

    // 0x180a00f4d: mov r10, r11
    r10 = v3050;

    // 0x180a00f5a: mov rsi, r11
    rsi = v3050;

    // 0x180a00f6b: or rsi, r9
    rsi = v3239;

    // 0x180a00f75: add rsi, rdi
    rsi = v3170;

    // 0x180a00f97: mov rdi, r11
    rdi = v3050;

    // 0x180a00fac: add r9, rdi
    r9 = v3358;

    // 0x180a00fb3: mov rdi, rcx
    rdi = v2872;

    // 0x180a00fb9: add rsi, r9
    rsi = v3297;

    // 0x180a00fbc: sub rdi, r9
    rdi = v3387;

    // 0x180a00fe9: imul r10, r12
    r10 = v3439;

    // 0x180a01024: add r9, rbx
    r9 = v3504;

    // 0x180a01027: mov r14, r13
    r14 = v2912;

    // 0x180a0105c: imul r8, r12
    r8 = v3569;

    // 0x180a01094: add rsi, r9
    rsi = v3626;

    // 0x180a01097: mov rdi, rcx
    rdi = v2872;

    // 0x180a0109a: mov r13, qword ptr [rbp - 0x90]
    r13 = v2959;

    // 0x180a010a1: sub rdi, r13
    rdi = t3;

    // 0x180a010a8: mov r10, r14
    r10 = v3524;

    // 0x180a010d9: imul rsi, r12
    rsi = v3703;

    // 0x180a01101: mov rdx, rax
    rdx = v3322;

    // 0x180a01104: mov rdi, rcx
    rdi = v2872;

    // 0x180a0110a: mov r14, qword ptr [rbp - 0x88]
    r14 = v2842;

    // 0x180a01111: sub rdi, r8
    rdi = v3758;

    // 0x180a01127: add rsi, r8
    rsi = v3794;

    // 0x180a0112e: add rsi, r9
    rsi = v3802;

    // 0x180a0118d: mov rdi, r8
    rdi = v3861;

    // 0x180a01190: imul rdi, r12
    rdi = v3918;

    // 0x180a01194: mov r8, r9
    r8 = v3899;

    // 0x180a011b5: add rdi, r8
    rdi = v3959;

    // 0x180a011f0: imul rdi, r12
    rdi = v4016;

    // 0x180a01228: sub rsi, r8
    rsi = v4076;

    // 0x180a0123b: add rdi, r8
    rdi = v4102;

    // 0x180a0123e: mov rax, r10
    rax = v3662;

    // 0x180a01245: add rdi, r9
    rdi = v4110;

    // 0x180a01255: mov r9, qword ptr [rbp - 0x98]
    r9 = v2940;

    // 0x180a0125c: sub r9, r8
    r9 = t4;

    // 0x180a01269: add rsi, r9
    rsi = t5;

    // 0x180a0126c: imul rsi, r12
    rsi = v4153;

    // 0x180a01270: add rsi, r8
    rsi = t6;

    // 0x180a01287: sub r8, rsi
    r8 = t7;

    // 0x180a01294: add r9, r8
    r9 = t8;

    // 0x180a0129b: mov rbx, rdx
    rbx = v3754;

    // 0x180a012a2: mov r13, qword ptr [rbp - 0x58]
    r13 = v3024;

    // 0x180a012a6: mov r8, r13
    r8 = v4228;

    // 0x180a012a9: sub r8, rsi
    r8 = t9;

    // 0x180a012ac: sub r8, r9
    r8 = v4232;

    // 0x180a012b9: add r10, r8
    r10 = t10;

    // 0x180a012bc: add r9, rsi
    r9 = v4165;

    // 0x180a012c9: add rsi, r9
    rsi = t11;

    // 0x180a012d0: add rsi, r10
    rsi = v4268;

    // 0x180a012fd: imul rdx, r12
    rdx = v4316;

    // 0x180a01311: mov r14, r15
    r14 = v2870;

    // 0x180a01328: mov r10, qword ptr [rbp - 8]
    r10 = v3037;

    // 0x180a0132c: sub rcx, r10
    rcx = t12;

    // 0x180a01333: mov r8, rax
    r8 = v4118;

    // 0x180a01342: sub rcx, rdx
    rcx = t13;

    // 0x180a01345: sub rcx, r9
    rcx = v4418;

    // 0x180a01352: add r8, rcx
    r8 = t14;

    // 0x180a01355: add rdx, r10
    rdx = t15;

    // 0x180a01358: add rdx, r9
    rdx = v4444;

    // 0x180a0135f: add rdx, r8
    rdx = v4452;

    // 0x180a01370: mov rax, r13
    rax = v4228;

    // 0x180a01373: mov r10, r13
    r10 = v4228;

    // 0x180a01376: xor r10, r8
    r10 = v4483;

    // 0x180a0137d: mov rcx, r10
    rcx = v4496;

    // 0x180a01384: mov r9, r10
    r9 = v4496;

    // 0x180a01398: mov r15, r13
    r15 = v4228;

    // 0x180a0139b: xor r15, rbx
    r15 = v4525;

    // 0x180a013a2: mov rcx, r15
    rcx = v4536;

    // 0x180a013a9: mov r13, r15
    r13 = v4536;

    // 0x180a013db: mov rbx, rax
    rbx = v4485;

    // 0x180a013de: xor rbx, r8
    rbx = v4604;

    // 0x180a013e5: mov rcx, rbx
    rcx = v4615;

    // 0x180a013ec: mov r15, rbx
    r15 = v4615;

    // 0x180a01417: mov r15, rax
    r15 = v4485;

    // 0x180a0141a: xor r15, rbx
    r15 = v4671;

    // 0x180a01421: mov rcx, r15
    rcx = v4682;

    // 0x180a01428: mov r13, r15
    r13 = v4682;

    // 0x180a0145b: mov r15, rax
    r15 = v4485;

    // 0x180a0145e: xor r15, r8
    r15 = v4754;

    // 0x180a01465: mov rcx, r15
    rcx = v4765;

    // 0x180a0146c: mov r13, r15
    r13 = v4765;

    // 0x180a014a5: mov rbx, r11
    rbx = v3050;

    // 0x180a014a8: xor rbx, r8
    rbx = v4844;

    // 0x180a014af: mov rcx, rbx
    rcx = v4855;

    // 0x180a014b6: mov r9, rbx
    r9 = v4855;

    // 0x180a014ca: mov rax, r11
    rax = v3050;

    // 0x180a014cd: xor rax, r15
    rax = v4884;

    // 0x180a014d4: mov rcx, rax
    rcx = v4895;

    // 0x180a014db: mov r13, rax
    r13 = v4895;

    // 0x180a0150b: sub r15, r10
    r15 = v4970;

    // 0x180a0150e: imul r15, rax
    r15 = v4972;

    // 0x180a01535: mov rbx, r11
    rbx = v3050;

    // 0x180a01538: xor rbx, rax
    rbx = v5020;

    // 0x180a0153f: mov rcx, rbx
    rcx = v5031;

    // 0x180a01546: mov r13, rbx
    r13 = v5031;

    // 0x180a01580: mov r13, r11
    r13 = v3050;

    // 0x180a01583: xor r13, r8
    r13 = v5116;

    // 0x180a0158a: mov rcx, r13
    rcx = v5127;

    // 0x180a01591: mov rbx, r13
    rbx = v5127;

    // 0x180a015d1: mov rdi, rcx
    rdi = v5231;

    // 0x180a015de: mov rsi, r11
    rsi = v3050;

    // 0x180a015e1: xor rsi, rax
    rsi = v5235;

    // 0x180a015e8: mov rcx, rsi
    rcx = v5246;

    // 0x180a015ef: mov rdx, rsi
    rdx = v5246;

    // 0x180a01614: add r15, r10
    r15 = v4980;

    // 0x180a01617: mov rax, rdx
    rax = v5306;

    // 0x180a0162e: add r14, r15
    r14 = v5324;

    // 0x180a0163b: mov r8, r11
    r8 = v3050;

    // 0x180a0163e: xor r8, rdi
    r8 = v5364;

    // 0x180a01645: mov rcx, r8
    rcx = v5375;

    // 0x180a0164c: mov rdx, r8
    rdx = v5375;

    // 0x180a01660: mov r10, r11
    r10 = v3050;

    // 0x180a01663: xor r10, rax
    r10 = v5404;

    // 0x180a0166a: mov rcx, r10
    rcx = v5415;

    // 0x180a01671: mov r9, r10
    r9 = v5415;

    // 0x180a016a3: mov rdx, r11
    rdx = v3050;

    // 0x180a016a6: xor rdx, rax
    rdx = v5482;

    // 0x180a016ad: mov rcx, rdx
    rcx = v5493;

    // 0x180a016b4: mov rdi, rdx
    rdi = v5493;

    // 0x180a016d5: mov rbx, qword ptr [rbp - 0x50]
    rbx = v2870;

    // 0x180a016db: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3754;

    // 0x180a0170a: mov r8, r11
    r8 = v3050;

    // 0x180a0170d: xor r8, rax
    r8 = v5598;

    // 0x180a01714: mov rcx, r8
    rcx = v5609;

    // 0x180a0171b: mov r10, r8
    r10 = v5609;

    // 0x180a01744: mov rsi, rcx
    rsi = v5680;

    // 0x180a01751: xor r11, rax
    r11 = v5684;

    // 0x180a01758: mov rcx, r11
    rcx = v5693;

    // 0x180a0175f: mov r10, r11
    r10 = v5693;

    // 0x180a0177f: mov rax, r10
    rax = v5753;

    // 0x180a01785: sub rax, r13
    rax = v5762;

    // 0x180a01792: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3024;

    // 0x180a01796: mov r9, rdi
    r9 = v5780;

    // 0x180a01799: xor r9, rdx
    r9 = v5778;

    // 0x180a017a0: mov rcx, r9
    rcx = v5791;

    // 0x180a017a7: mov r8, r9
    r8 = v5791;

    // 0x180a017cf: mov rdx, rdi
    rdx = v5780;

    // 0x180a017d2: xor rdx, rax
    rdx = v5841;

    // 0x180a017d9: mov rcx, rdx
    rcx = v5852;

    // 0x180a017e0: mov r9, rdx
    r9 = v5852;

    // 0x180a0180b: mov r8, rdi
    r8 = v5780;

    // 0x180a0180e: xor r8, rax
    r8 = v5908;

    // 0x180a01815: mov rcx, r8
    rcx = v5919;

    // 0x180a0181c: mov r11, r8
    r11 = v5919;

    // 0x180a01841: mov rsi, qword ptr [rbp - 0x30]
    rsi = v4118;

    // 0x180a0184c: add r8, r14
    r8 = v5356;

    // 0x180a01878: mov r12, rdi
    r12 = v5780;

    // 0x180a0187b: xor r12, rdx
    r12 = v6034;

    // 0x180a01882: mov rcx, r12
    rcx = v6045;

    // 0x180a01889: mov r11, r12
    r11 = v6045;

    // 0x180a018b0: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4399;

    // 0x180a018b4: mov rdx, qword ptr [rbp - 8]
    rdx = v3037;

    // 0x180a018b8: mov rcx, qword ptr [rcx + rdx]
    rcx = v3638;

    // 0x180a018ca: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4464;

    // 0x180a018e4: xor rdi, r11
    rdi = v6152;

    // 0x180a018eb: mov rcx, rdi
    rcx = v6161;

    // 0x180a018f2: mov rsi, rdi
    rsi = v6161;

    // 0x180a0190c: mov rcx, rsi
    rcx = v6210;

    // 0x180a01912: sub rcx, r13
    rcx = v6219;

    // 0x180a01915: sub rcx, r15
    rcx = v6227;

    // 0x180a01918: sub rcx, rax
    rcx = v6235;

    // 0x180a01928: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2803;

    // 0x180a0192f: add r8, rax
    r8 = v6263;

    // 0x180a01943: add rax, rdx
    rax = v6281;

    // 0x180a01946: mov rdi, rax
    rdi = v6293;

    // 0x180a01950: mov rax, qword ptr [rbp - 0x20]
    rax = v5007;

    // 0x180a01954: or rax, qword ptr [rbp - 0x48]
    rax = v6314;

    // 0x180a01958: mov r8, qword ptr [rbp - 0x10]
    r8 = v5218;

    // 0x180a0195f: mov rdx, qword ptr [rbp - 0x60]
    rdx = v5094;

    // 0x180a01970: mov rax, rcx
    rax = v6261;

    // 0x180a01979: mov r10, qword ptr [rbp - 0xa8]
    r10 = v5724;

    // 0x180a0199d: add rcx, rbx
    rcx = v6373;

    // 0x180a019a0: mov r15, qword ptr [rbp - 0x70]
    r15 = v4952;

    // 0x180a019a4: imul rcx, r15
    rcx = v6375;

    // 0x180a019c5: sub rbx, rcx
    rbx = v6400;

    // 0x180a019d5: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5572;

    // 0x180a019e1: sub rbx, r8
    rbx = v6433;

    // 0x180a019f9: or r10, rcx
    r10 = v6451;

    // 0x180a019ff: sub rsi, r13
    rsi = v6508;

    // 0x180a01a0f: mov rsi, rax
    rsi = v6526;

    // 0x180a01a12: sub rbx, r8
    rbx = v6468;

    // 0x180a01a22: mov rax, qword ptr [rbp - 0x18]
    rax = v6008;

    // 0x180a01a2a: sub rbx, r9
    rbx = v6536;

    // 0x180a01a4a: mov r11, r12
    r11 = v6192;

    // 0x180a01a4d: or r11, rax
    r11 = v6554;

    // 0x180a01a50: mov rax, qword ptr [rbp - 0x100]
    rax = v2829;

    // 0x180a01a57: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6137;

    // 0x180a01a5b: sub rsi, rax
    rsi = t16;

    // 0x180a01a5e: mov rcx, rdx
    rcx = v6334;

    // 0x180a01a61: or rcx, r10
    rcx = v6629;

    // 0x180a01a64: imul rsi, rcx
    rsi = v6621;

    // 0x180a01a68: mov rdx, rcx
    rdx = v6631;

    // 0x180a01a6f: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v2998;

    // 0x180a01a76: sub rcx, rax
    rcx = t17;

    // 0x180a01a79: sub rcx, rsi
    rcx = t18;

    // 0x180a01a80: add rcx, rsi
    rcx = v6638;

    // 0x180a01a83: add rcx, rax
    rcx = t19;

    // 0x180a01a86: mov r8, qword ptr [rbp - 0xb8]
    r8 = v2673;

    // 0x180a01a94: mov rax, qword ptr [rbp - 0x110]
    rax = v2855;

    // 0x180a01a9b: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3011;

    // 0x180a01aa2: sub rcx, rax
    rcx = t20;

    // 0x180a01aa5: imul rcx, rdx
    rcx = v6721;

    // 0x180a01ab3: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v2972;

    // 0x180a01abd: mov r12, r14
    r12 = v6737;

    // 0x180a01ac0: sub r12, rax
    r12 = t21;

    // 0x180a01ac3: add rax, rcx
    rax = t22;

    // 0x180a01ad0: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2870;

    // 0x180a01ad7: add r12, rbx
    r12 = t23;

    // 0x180a01ada: sub r12, rcx
    r12 = t24;

    // 0x180a01ae1: add r12, rax
    r12 = v6755;

    // 0x180a01ae8: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3861;

    // 0x180a01aef: imul rsi, r15
    rsi = v6813;

    // 0x180a01af3: mov r15, qword ptr [rbp - 0xc8]
    r15 = v3824;

    // 0x180a01afd: mov rax, qword ptr [rbp - 0x108]
    rax = v2914;

    // 0x180a01b04: sub rax, r15
    rax = t25;

    // 0x180a01b11: add rcx, rax
    rcx = t26;

    // 0x180a01b24: mov r12, rax
    r12 = v6858;

    // 0x180a01b2a: mov r15, qword ptr [rbp - 0x68]
    r15 = v5277;

    // 0x180a01b32: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3899;

    // 0x180a01b3c: sub rdx, rcx
    rdx = v6884;

    // 0x180a01b43: sub r12, rcx
    r12 = v6868;

    // 0x180a01b46: sub r12, rdx
    r12 = v6904;

    // 0x180a01b49: mov rdi, rdx
    rdi = v6900;

    // 0x180a01b60: add rsi, rcx
    rsi = v6932;

    // 0x180a01b63: add rsi, rdi
    rsi = v6940;

    // 0x180a01b6a: add rsi, rdx
    rsi = v6948;

    // 0x180a01b74: mov rdx, qword ptr [rbp - 0x90]
    rdx = v2959;

    // 0x180a01b7b: sub rax, rdx
    rax = t27;

    // 0x180a01b88: add rcx, rax
    rcx = t28;

    // 0x180a01b8f: add rcx, rdx
    rcx = v6979;

    // 0x180a01b99: mov rax, qword ptr [rbp - 0x118]
    rax = v2985;

    // 0x180a01ba0: mov rdx, qword ptr [rbp - 8]
    rdx = v6120;

    // 0x180a01ba4: sub rdx, rax
    rdx = t29;

    // 0x180a01ba7: imul rdx, qword ptr [rbp - 0x60]
    rdx = v7026;

    // 0x180a01bac: mov rcx, qword ptr [rbp - 0x128]
    rcx = v2816;

    // 0x180a01bb3: sub rcx, rax
    rcx = t30;

    // 0x180a01bb6: add rax, rdx
    rax = t31;

    // 0x180a01bb9: sub rcx, rdx
    rcx = t32;

    // 0x180a01bc0: add rcx, rax
    rcx = v7048;

    // 0x180a01bca: mov rax, qword ptr [rbp - 0x120]
    rax = v2868;

    // 0x180a01bd1: sub r14, rax
    r14 = t33;

    // 0x180a01bd4: add r14, rbx
    r14 = t34;

    // 0x180a01bdb: add r14, rax
    r14 = v7087;

    // 0x180a01bf3: mov rdx, qword ptr [rbp - 0x98]
    rdx = v2940;

    // 0x180a01bfa: sub rdx, rax
    rdx = t35;

    // 0x180a01c07: add rcx, rdx
    rcx = t36;

    // 0x180a01c0a: imul rcx, qword ptr [rbp - 0x70]
    rcx = v7149;

    // 0x180a01c0f: add rcx, rax
    rcx = t37;

    // 0x180a01c12: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3024;

    // 0x180a01c16: sub rdx, rcx
    rdx = t38;

    // 0x180a01c23: add rax, rdx
    rax = t39;

    // 0x180a01c2a: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v4175;

    // 0x180a01c31: sub rsi, rcx
    rsi = t40;

    // 0x180a01c34: sub rsi, r15
    rsi = v7195;

    // 0x180a01c41: add rbx, rsi
    rbx = t41;

    // 0x180a01c48: sub rax, r15
    rax = v7181;

    // 0x180a01c4b: sub rax, rbx
    rax = v7225;

    // 0x180a01c52: add r15, rcx
    r15 = v7161;

    // 0x180a01c55: add r15, rbx
    r15 = v7245;

    // 0x180a01c62: add rcx, r15
    rcx = t42;

    // 0x180a01c65: add rcx, rax
    rcx = v7263;

    // 0x180a01c79: add rax, r13
    rax = v7290;

    // 0x180a01c7c: add rax, qword ptr [rbp - 0x10]
    rax = v7292;

    // 0x180a01cd4: add rax, qword ptr [rbp - 0x88]
    rax = v2842;

    // 0x180a01cdf: add rax, qword ptr [rbp - 0x38]
    rax = v7388;

    // 0x180a01ce3: add rax, qword ptr [rbp - 0x30]
    rax = v7396;

    // 0x180a01ce7: add rax, qword ptr [rbp - 0x20]
    rax = v7404;

    // 0x180a01ceb: add rax, r9
    rax = v7412;

    // 0x180a01cee: add rax, qword ptr [rbp - 0x28]
    rax = v7420;

    // 0x180a01d06: mov r12, r8
    r12 = v6693;

    // 0x180a01d10: pop rbp
    rbp = v2057;

    // 0x1803b3f56: mov rsp, r12
    rsp = v7454;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6685;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6794;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6960;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7003;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7068;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7109;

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
    rax = v7271;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v7498;

    // 0x18014a178: mov rax, rcx
    rax = v7496;

    // 0x18014a185: mov rsi, rcx
    rsi = v7496;

    // 0x18014a188: imul rsi, r11
    rsi = t43;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7604;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t44;

    // 0x18014a193: mov rcx, rsi
    rcx = v7604;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t45;

    // 0x18014a19a: shr rdx, cl
    rdx = t46;

    // 0x18014a19d: xor rdx, rsi
    rdx = t47;

    // 0x18014a1a0: imul rdx, r11
    rdx = t48;

    // 0x18014a1a4: xor rdx, rax
    rdx = t49;

    // 0x18014a1b1: imul rax, rdx
    rax = t50;

    // 0x18014a1bf: xor rcx, rax
    rcx = t51;

    // 0x18014a1d1: imul rdx, rax
    rdx = t52;

    // 0x18014a1df: xor rsi, rdx
    rsi = t53;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7659;

    // 0x18014a1ea: mov rax, r11
    rax = v7689;

    // 0x18014a1ed: mul r10
    rax = t54;
    rdx = t55;

    // 0x18014a1f0: div r8
    rax = t56;
    rdx = t57;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t58;
    *(uint8_t*)0x7fff001fee4e = t59;
    *(uint8_t*)0x7fff001fee4d = t60;
    *(uint8_t*)0x7fff001fee4c = t61;
    *(uint8_t*)0x7fff001fee4b = t62;
    *(uint8_t*)0x7fff001fee4a = t63;
    *(uint8_t*)0x7fff001fee49 = t64;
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
    *(uint8_t*)0x7fff001fee7f = t65;
    *(uint8_t*)0x7fff001fee7e = t66;
    *(uint8_t*)0x7fff001fee7d = t67;
    *(uint8_t*)0x7fff001fee7c = t68;
    *(uint8_t*)0x7fff001fee7b = t69;
    *(uint8_t*)0x7fff001fee7a = t70;
    *(uint8_t*)0x7fff001fee79 = t71;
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
    *(uint8_t*)0x7fff001fee27 = t72;
    *(uint8_t*)0x7fff001fee26 = t73;
    *(uint8_t*)0x7fff001fee25 = t74;
    *(uint8_t*)0x7fff001fee24 = t75;
    *(uint8_t*)0x7fff001fee23 = t76;
    *(uint8_t*)0x7fff001fee22 = t77;
    *(uint8_t*)0x7fff001fee21 = t78;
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
    *(uint8_t*)0x7fff001feebf = t79;
    *(uint8_t*)0x7fff001feebe = t80;
    *(uint8_t*)0x7fff001feebd = t81;
    *(uint8_t*)0x7fff001feebc = t82;
    *(uint8_t*)0x7fff001feebb = t83;
    *(uint8_t*)0x7fff001feeba = t84;
    *(uint8_t*)0x7fff001feeb9 = t85;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t86;
    *(uint8_t*)0x7fff001feec6 = t87;
    *(uint8_t*)0x7fff001feec5 = t88;
    *(uint8_t*)0x7fff001feec4 = t89;
    *(uint8_t*)0x7fff001feec3 = t90;
    *(uint8_t*)0x7fff001feec2 = t91;
    *(uint8_t*)0x7fff001feec1 = t92;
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
    *(uint8_t*)0x7fff001feee7 = t93;
    *(uint8_t*)0x7fff001feee6 = t94;
    *(uint8_t*)0x7fff001feee5 = t95;
    *(uint8_t*)0x7fff001feee4 = t96;
    *(uint8_t*)0x7fff001feee3 = t97;
    *(uint8_t*)0x7fff001feee2 = t98;
    *(uint8_t*)0x7fff001feee1 = t99;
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
    *(uint8_t*)0x7fff001feeff = t100;
    *(uint8_t*)0x7fff001feefe = t101;
    *(uint8_t*)0x7fff001feefd = t102;
    *(uint8_t*)0x7fff001feefc = t103;
    *(uint8_t*)0x7fff001feefb = t104;
    *(uint8_t*)0x7fff001feefa = t105;
    *(uint8_t*)0x7fff001feef9 = t106;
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
    *(uint8_t*)0x7fff001fef0f = t107;
    *(uint8_t*)0x7fff001fef0e = t108;
    *(uint8_t*)0x7fff001fef0d = t109;
    *(uint8_t*)0x7fff001fef0c = t110;
    *(uint8_t*)0x7fff001fef0b = t111;
    *(uint8_t*)0x7fff001fef0a = t112;
    *(uint8_t*)0x7fff001fef09 = t113;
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
    *(uint8_t*)0x7fff001fef37 = t114;
    *(uint8_t*)0x7fff001fef36 = t115;
    *(uint8_t*)0x7fff001fef35 = t116;
    *(uint8_t*)0x7fff001fef34 = t117;
    *(uint8_t*)0x7fff001fef33 = t118;
    *(uint8_t*)0x7fff001fef32 = t119;
    *(uint8_t*)0x7fff001fef31 = t120;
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
    *(uint8_t*)0x7fff001fef67 = t121;
    *(uint8_t*)0x7fff001fef66 = t122;
    *(uint8_t*)0x7fff001fef65 = t123;
    *(uint8_t*)0x7fff001fef64 = t124;
    *(uint8_t*)0x7fff001fef63 = t125;
    *(uint8_t*)0x7fff001fef62 = t126;
    *(uint8_t*)0x7fff001fef61 = t127;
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
    *(uint8_t*)0x7fff001fef7f = t128;
    *(uint8_t*)0x7fff001fef7e = t129;
    *(uint8_t*)0x7fff001fef7d = t130;
    *(uint8_t*)0x7fff001fef7c = t131;
    *(uint8_t*)0x7fff001fef7b = t132;
    *(uint8_t*)0x7fff001fef7a = t133;
    *(uint8_t*)0x7fff001fef79 = t134;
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
    *(uint8_t*)0x7fff001fefbf = t135;
    *(uint8_t*)0x7fff001fefbe = t136;
    *(uint8_t*)0x7fff001fefbd = t137;
    *(uint8_t*)0x7fff001fefbc = t138;
    *(uint8_t*)0x7fff001fefbb = t139;
    *(uint8_t*)0x7fff001fefba = t140;
    *(uint8_t*)0x7fff001fefb9 = t141;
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

    // 0x180395006: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1814a2358: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1814a2369: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180a00daf: push rbp
    *(uint8_t*)0x7fff001fee37 = t135;
    *(uint8_t*)0x7fff001fee36 = t136;
    *(uint8_t*)0x7fff001fee35 = t137;
    *(uint8_t*)0x7fff001fee34 = t138;
    *(uint8_t*)0x7fff001fee33 = t139;
    *(uint8_t*)0x7fff001fee32 = t140;
    *(uint8_t*)0x7fff001fee31 = t141;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180a00dba: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2673;

    // 0x180a00dc5: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0xc5;
    *(uint8_t*)0x7fff001fedb6 = 0x3e;
    *(uint8_t*)0x7fff001fedb5 = 0xee;
    *(uint8_t*)0x7fff001fedb4 = 0x33;
    *(uint8_t*)0x7fff001fedb3 = 0x38;
    *(uint8_t*)0x7fff001fedb2 = 0x2d;
    *(uint8_t*)0x7fff001fedb1 = 0x88;
    *(uint64_t*)0x7fff001fedb0 = v2803;

    // 0x180a00dce: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t142;
    *(uint8_t*)0x7fff001fed0e = t143;
    *(uint8_t*)0x7fff001fed0d = t144;
    *(uint8_t*)0x7fff001fed0c = t145;
    *(uint8_t*)0x7fff001fed0b = t146;
    *(uint8_t*)0x7fff001fed0a = t147;
    *(uint8_t*)0x7fff001fed09 = t148;
    *(uint64_t*)0x7fff001fed08 = v2816;

    // 0x180a00dda: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t149;
    *(uint8_t*)0x7fff001fed36 = t150;
    *(uint8_t*)0x7fff001fed35 = t151;
    *(uint8_t*)0x7fff001fed34 = t152;
    *(uint8_t*)0x7fff001fed33 = t153;
    *(uint8_t*)0x7fff001fed32 = t154;
    *(uint8_t*)0x7fff001fed31 = t155;
    *(uint64_t*)0x7fff001fed30 = v2829;

    // 0x180a00de6: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x7f;
    *(uint8_t*)0x7fff001fedaa = 0xff;
    *(uint8_t*)0x7fff001feda9 = 0xb6;
    *(uint64_t*)0x7fff001feda8 = v2842;

    // 0x180a00df2: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t156;
    *(uint8_t*)0x7fff001fed26 = t157;
    *(uint8_t*)0x7fff001fed25 = t158;
    *(uint8_t*)0x7fff001fed24 = t159;
    *(uint8_t*)0x7fff001fed23 = t160;
    *(uint8_t*)0x7fff001fed22 = t161;
    *(uint8_t*)0x7fff001fed21 = t162;
    *(uint64_t*)0x7fff001fed20 = v2855;

    // 0x180a00e16: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t163;
    *(uint8_t*)0x7fff001fed16 = t164;
    *(uint8_t*)0x7fff001fed15 = t165;
    *(uint8_t*)0x7fff001fed14 = t166;
    *(uint8_t*)0x7fff001fed13 = t167;
    *(uint8_t*)0x7fff001fed12 = t168;
    *(uint8_t*)0x7fff001fed11 = t169;
    *(uint64_t*)0x7fff001fed10 = v2868;

    // 0x180a00e2a: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xa7711f2ef5e4044a;

    // 0x180a00e39: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t170;
    *(uint8_t*)0x7fff001fed2e = t171;
    *(uint8_t*)0x7fff001fed2d = t172;
    *(uint8_t*)0x7fff001fed2c = t173;
    *(uint8_t*)0x7fff001fed2b = t174;
    *(uint8_t*)0x7fff001fed2a = t175;
    *(uint8_t*)0x7fff001fed29 = t176;
    *(uint64_t*)0x7fff001fed28 = v2914;

    // 0x180a00e59: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t177;
    *(uint8_t*)0x7fff001fed9e = t178;
    *(uint8_t*)0x7fff001fed9d = t179;
    *(uint8_t*)0x7fff001fed9c = t180;
    *(uint8_t*)0x7fff001fed9b = t181;
    *(uint8_t*)0x7fff001fed9a = t182;
    *(uint8_t*)0x7fff001fed99 = t183;
    *(uint64_t*)0x7fff001fed98 = v2940;

    // 0x180a00e68: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t184;
    *(uint8_t*)0x7fff001feda6 = t185;
    *(uint8_t*)0x7fff001feda5 = t186;
    *(uint8_t*)0x7fff001feda4 = t187;
    *(uint8_t*)0x7fff001feda3 = t188;
    *(uint8_t*)0x7fff001feda2 = t189;
    *(uint8_t*)0x7fff001feda1 = t190;
    *(uint64_t*)0x7fff001feda0 = v2959;

    // 0x180a00e77: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xf0;
    *(uint64_t*)0x7fff001fed38 = v2972;

    // 0x180a00e86: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t191;
    *(uint8_t*)0x7fff001fed1e = t192;
    *(uint8_t*)0x7fff001fed1d = t193;
    *(uint8_t*)0x7fff001fed1c = t194;
    *(uint8_t*)0x7fff001fed1b = t195;
    *(uint8_t*)0x7fff001fed1a = t196;
    *(uint8_t*)0x7fff001fed19 = t197;
    *(uint64_t*)0x7fff001fed18 = v2985;

    // 0x180a00e95: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x60;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x4;
    *(uint64_t*)0x7fff001fed48 = v2998;

    // 0x180a00ea4: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t198;
    *(uint8_t*)0x7fff001fed46 = t199;
    *(uint8_t*)0x7fff001fed45 = t200;
    *(uint8_t*)0x7fff001fed44 = t201;
    *(uint8_t*)0x7fff001fed43 = t202;
    *(uint8_t*)0x7fff001fed42 = t203;
    *(uint8_t*)0x7fff001fed41 = t204;
    *(uint64_t*)0x7fff001fed40 = v3011;

    // 0x180a00eb3: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3024;

    // 0x180a00ebf: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t205;
    *(uint8_t*)0x7fff001fee2e = t206;
    *(uint8_t*)0x7fff001fee2d = t207;
    *(uint8_t*)0x7fff001fee2c = t208;
    *(uint8_t*)0x7fff001fee2b = t209;
    *(uint8_t*)0x7fff001fee2a = t210;
    *(uint8_t*)0x7fff001fee29 = t211;
    *(uint64_t*)0x7fff001fee28 = v3037;

    // 0x180a00ee3: cmp edx, edi
    *(bytes<0>*)<sym> = 0x18;

    // 0x180a00efa: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a00f25: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xdda4753b61d25e5;

    // 0x180a00f2b: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3194;

    // 0x180a00f3c: cmp r15, rsi
    *(bytes<0>*)<sym> = 0xdda4753b61d25e6;

    // 0x180a00f61: cmp r9, r10
    *(bytes<0>*)<sym> = v3239;

    // 0x180a00f84: cmp r15, rdi
    *(bytes<0>*)<sym> = 0xc228c0e11b9d5532;

    // 0x180a00f9e: cmp r9, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a0102e: mov qword ptr [rdi + rsi], r9
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x80;
    *(uint8_t*)0x1a = 0x31;
    *(uint8_t*)0x19 = 0xfd;
    *(uint64_t*)0x18 = v3516;

    // 0x180a010ab: mov qword ptr [rdi + r13], rsi
    *(uint8_t*)0x7 = 0x2f;
    *(uint8_t*)0x6 = 0x83;
    *(uint8_t*)0x5 = 0xf2;
    *(uint8_t*)0x4 = 0x3f;
    *(uint8_t*)0x3 = 0x81;
    *(uint8_t*)0x2 = 0x85;
    *(uint8_t*)0x1 = 0x10;
    *(uint64_t*)0x0 = v3638;

    // 0x180a0114e: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0xf4;
    *(uint8_t*)0x7fff001fed6e = 0x92;
    *(uint8_t*)0x7fff001fed6d = 0x41;
    *(uint8_t*)0x7fff001fed6c = 0x71;
    *(uint8_t*)0x7fff001fed6b = 0x99;
    *(uint8_t*)0x7fff001fed6a = 0x9d;
    *(uint8_t*)0x7fff001fed69 = 0x37;
    *(uint64_t*)0x7fff001fed68 = v3824;

    // 0x180a01162: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0xdc;
    *(uint8_t*)0x7fff001fed66 = 0x15;
    *(uint8_t*)0x7fff001fed65 = 0x8d;
    *(uint8_t*)0x7fff001fed64 = 0xab;
    *(uint8_t*)0x7fff001fed63 = 0x61;
    *(uint8_t*)0x7fff001fed62 = 0xc3;
    *(uint8_t*)0x7fff001fed61 = 0xf7;
    *(uint64_t*)0x7fff001fed60 = v3861;

    // 0x180a01186: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x8d;
    *(uint8_t*)0x7fff001fed56 = 0xec;
    *(uint8_t*)0x7fff001fed55 = 0xf0;
    *(uint8_t*)0x7fff001fed54 = 0x70;
    *(uint8_t*)0x7fff001fed53 = 0x6f;
    *(uint8_t*)0x7fff001fed52 = 0x6d;
    *(uint8_t*)0x7fff001fed51 = 0x4;
    *(uint64_t*)0x7fff001fed50 = v3899;

    // 0x180a011ab: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0x23;
    *(uint8_t*)0x7fff001fed5e = 0xea;
    *(uint8_t*)0x7fff001fed5d = 0x72;
    *(uint8_t*)0x7fff001fed5c = 0x54;
    *(uint8_t*)0x7fff001fed5b = 0xc1;
    *(uint8_t*)0x7fff001fed5a = 0xb1;
    *(uint8_t*)0x7fff001fed59 = 0x1e;
    *(uint64_t*)0x7fff001fed58 = v3940;

    // 0x180a011c2: mov qword ptr [r8 + rsi], rdi
    *(uint8_t*)0x180331177 = 0x0;
    *(uint8_t*)0x180331176 = 0x0;
    *(uint8_t*)0x180331175 = 0x0;
    *(uint8_t*)0x180331174 = 0x0;
    *(uint8_t*)0x180331173 = 0x23;
    *(uint8_t*)0x180331172 = 0x75;
    *(uint8_t*)0x180331171 = 0x16;
    *(uint64_t*)0x180331170 = v3967;

    // 0x180a01280: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x89;
    *(uint8_t*)0x7fff001fed76 = 0x9d;
    *(uint8_t*)0x7fff001fed75 = 0xe0;
    *(uint8_t*)0x7fff001fed74 = 0xf5;
    *(uint8_t*)0x7fff001fed73 = 0xd7;
    *(uint8_t*)0x7fff001fed72 = 0xda;
    *(uint8_t*)0x7fff001fed71 = 0x29;
    *(uint64_t*)0x7fff001fed70 = v4175;

    // 0x180a0129e: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3754;

    // 0x180a01314: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = 0x31;
    *(uint8_t*)0x7fff001fede6 = 0x5d;
    *(uint8_t*)0x7fff001fede5 = 0x70;
    *(uint8_t*)0x7fff001fede4 = 0xf4;
    *(uint8_t*)0x7fff001fede3 = 0x4;
    *(uint8_t*)0x7fff001fede2 = 0xe7;
    *(uint8_t*)0x7fff001fede1 = 0x69;
    *(uint64_t*)0x7fff001fede0 = v2870;

    // 0x180a0132f: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4118;

    // 0x180a0133a: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v4399;

    // 0x180a01362: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t212;
    *(uint8_t*)0x7fff001fedfe = t213;
    *(uint8_t*)0x7fff001fedfd = t214;
    *(uint8_t*)0x7fff001fedfc = t215;
    *(uint8_t*)0x7fff001fedfb = t216;
    *(uint8_t*)0x7fff001fedfa = t217;
    *(uint8_t*)0x7fff001fedf9 = t218;
    *(uint64_t*)0x7fff001fedf8 = v4464;

    // 0x180a0148a: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x9207544a096a7226;

    // 0x180a01497: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4826;

    // 0x180a014fd: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4952;

    // 0x180a01527: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5007;

    // 0x180a0156c: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v5094;

    // 0x180a015a5: mov qword ptr [rcx + rdi], rsi
    *(uint8_t*)0x18033117f = t219;
    *(uint8_t*)0x18033117e = t220;
    *(uint8_t*)0x18033117d = t221;
    *(uint8_t*)0x18033117c = t222;
    *(uint8_t*)0x18033117b = t223;
    *(uint8_t*)0x18033117a = t224;
    *(uint8_t*)0x180331179 = t225;
    *(uint64_t*)0x180331178 = v4280;

    // 0x180a015c4: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x630c3429cc4825be;

    // 0x180a015ca: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v5218;

    // 0x180a015ff: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5277;

    // 0x180a0160d: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0xdc;
    *(uint8_t*)0x7fff001fed86 = 0x33;
    *(uint8_t*)0x7fff001fed85 = 0x76;
    *(uint8_t*)0x7fff001fed84 = 0x84;
    *(uint8_t*)0x7fff001fed83 = 0xb6;
    *(uint8_t*)0x7fff001fed82 = 0xe2;
    *(uint8_t*)0x7fff001fed81 = 0x75;
    *(uint64_t*)0x7fff001fed80 = v5306;

    // 0x180a016f2: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5572;

    // 0x180a0173e: cmp r10, rax
    *(bytes<0>*)<sym> = 0xd53fea14b26023bd;

    // 0x180a0176e: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5724;

    // 0x180a01860: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6008;

    // 0x180a018ad: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xac94878ee4277e1;

    // 0x180a018bc: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x2f;
    *(uint8_t*)0x7fff001fee2e = 0x83;
    *(uint8_t*)0x7fff001fee2d = 0xf2;
    *(uint8_t*)0x7fff001fee2c = 0x3f;
    *(uint8_t*)0x7fff001fee2b = 0x81;
    *(uint8_t*)0x7fff001fee2a = 0x85;
    *(uint8_t*)0x7fff001fee29 = 0x10;
    *(uint64_t*)0x7fff001fee28 = v6120;

    // 0x180a018d2: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6137;

    // 0x180a01949: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x3d;
    *(uint8_t*)0x7fff001fed96 = 0x89;
    *(uint8_t*)0x7fff001fed95 = 0x3c;
    *(uint8_t*)0x7fff001fed94 = 0x87;
    *(uint8_t*)0x7fff001fed93 = 0x3c;
    *(uint8_t*)0x7fff001fed92 = 0x88;
    *(uint8_t*)0x7fff001fed91 = 0x7f;
    *(uint64_t*)0x7fff001fed90 = v6293;

    // 0x180a019a8: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0xf3;
    *(uint8_t*)0x7fff001fedee = 0x69;
    *(uint8_t*)0x7fff001feded = 0x83;
    *(uint8_t*)0x7fff001fedec = 0xb;
    *(uint8_t*)0x7fff001fedeb = 0x81;
    *(uint8_t*)0x7fff001fedea = 0x9c;
    *(uint8_t*)0x7fff001fede9 = 0x60;
    *(uint64_t*)0x7fff001fede8 = v6385;

    // 0x180a019c1: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6418;

    // 0x180a019dd: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6453;

    // 0x180a019f5: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6486;

    // 0x180a01a3e: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6578;

    // 0x180a01a46: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6593;

    // 0x180a01a6b: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6631;

    // 0x180a01a8d: mov qword ptr [r8], rdi
    *(uint8_t*)0x7fff001fee47 = 0x3d;
    *(uint8_t*)0x7fff001fee46 = 0x89;
    *(uint8_t*)0x7fff001fee45 = 0x3c;
    *(uint8_t*)0x7fff001fee44 = 0x87;
    *(uint8_t*)0x7fff001fee43 = 0x3c;
    *(uint8_t*)0x7fff001fee42 = 0x88;
    *(uint8_t*)0x7fff001fee41 = 0x7f;
    *(uint64_t*)0x7fff001fee40 = v6301;

    // 0x180a01a90: mov qword ptr [r8 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t226;
    *(uint8_t*)0x7fff001fee7e = t227;
    *(uint8_t*)0x7fff001fee7d = t228;
    *(uint8_t*)0x7fff001fee7c = t229;
    *(uint8_t*)0x7fff001fee7b = t230;
    *(uint8_t*)0x7fff001fee7a = t231;
    *(uint8_t*)0x7fff001fee79 = t232;
    *(uint64_t*)0x7fff001fee78 = v6685;

    // 0x180a01ae4: mov qword ptr [r8 + 0x78], r12
    *(uint8_t*)0x7fff001feebf = t233;
    *(uint8_t*)0x7fff001feebe = t234;
    *(uint8_t*)0x7fff001feebd = t235;
    *(uint8_t*)0x7fff001feebc = t236;
    *(uint8_t*)0x7fff001feebb = t237;
    *(uint8_t*)0x7fff001feeba = t238;
    *(uint8_t*)0x7fff001feeb9 = t239;
    *(uint64_t*)0x7fff001feeb8 = v6794;

    // 0x180a01b6d: mov qword ptr [r8 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x23;
    *(uint8_t*)0x7fff001feec2 = 0x75;
    *(uint8_t*)0x7fff001feec1 = 0x16;
    *(uint64_t*)0x7fff001feec0 = v6960;

    // 0x180a01b92: mov qword ptr [r8 + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t240;
    *(uint8_t*)0x7fff001feee6 = t241;
    *(uint8_t*)0x7fff001feee5 = t242;
    *(uint8_t*)0x7fff001feee4 = t243;
    *(uint8_t*)0x7fff001feee3 = t244;
    *(uint8_t*)0x7fff001feee2 = t245;
    *(uint8_t*)0x7fff001feee1 = t246;
    *(uint64_t*)0x7fff001feee0 = v7003;

    // 0x180a01bc3: mov qword ptr [r8 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t247;
    *(uint8_t*)0x7fff001fef0e = t248;
    *(uint8_t*)0x7fff001fef0d = t249;
    *(uint8_t*)0x7fff001fef0c = t250;
    *(uint8_t*)0x7fff001fef0b = t251;
    *(uint8_t*)0x7fff001fef0a = t252;
    *(uint8_t*)0x7fff001fef09 = t253;
    *(uint64_t*)0x7fff001fef08 = v7068;

    // 0x180a01bde: mov qword ptr [r8 + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = t254;
    *(uint8_t*)0x7fff001fef36 = t255;
    *(uint8_t*)0x7fff001fef35 = t256;
    *(uint8_t*)0x7fff001fef34 = t257;
    *(uint8_t*)0x7fff001fef33 = t258;
    *(uint8_t*)0x7fff001fef32 = t259;
    *(uint8_t*)0x7fff001fef31 = t260;
    *(uint64_t*)0x7fff001fef30 = v7109;

    // 0x180a01c68: mov qword ptr [r8 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t261;
    *(uint8_t*)0x7fff001fefb6 = t262;
    *(uint8_t*)0x7fff001fefb5 = t263;
    *(uint8_t*)0x7fff001fefb4 = t264;
    *(uint8_t*)0x7fff001fefb3 = t265;
    *(uint8_t*)0x7fff001fefb2 = t266;
    *(uint8_t*)0x7fff001fefb1 = t267;
    *(uint64_t*)0x7fff001fefb0 = v7271;

    // 0x180a01c80: mov qword ptr [r8 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x28;
    *(uint8_t*)0x7fff001fefde = 0x4a;
    *(uint8_t*)0x7fff001fefdd = 0x2c;
    *(uint8_t*)0x7fff001fefdc = 0xb7;
    *(uint8_t*)0x7fff001fefdb = 0x2c;
    *(uint8_t*)0x7fff001fefda = 0x8a;
    *(uint8_t*)0x7fff001fefd9 = 0xe;
    *(uint64_t*)0x7fff001fefd8 = v7300;

    // 0x180a01c91: mov qword ptr [r8 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7319;

    // 0x180a01ca2: mov qword ptr [r8 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v7332;

    // 0x180a01cbe: mov qword ptr [r8 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v7355;

    // 0x1803b3f59: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x3f;
    *(uint64_t*)0x7fff001fee38 = 0x1803b3f5e;

    // 0x1803b3f66: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x3f;
    *(uint64_t*)0x7fff001feff8 = 0x1803b3f6b;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t268;
    *(uint8_t*)0x7fff001feff6 = t269;
    *(uint8_t*)0x7fff001feff5 = t270;
    *(uint8_t*)0x7fff001feff4 = t271;
    *(uint8_t*)0x7fff001feff3 = t272;
    *(uint8_t*)0x7fff001feff2 = t273;
    *(uint8_t*)0x7fff001feff1 = t274;
    *(uint64_t*)0x7fff001feff0 = v7524;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t275;
    *(uint8_t*)0x7fff001fefee = t276;
    *(uint8_t*)0x7fff001fefed = t277;
    *(uint8_t*)0x7fff001fefec = t278;
    *(uint8_t*)0x7fff001fefeb = t279;
    *(uint8_t*)0x7fff001fefea = t280;
    *(uint8_t*)0x7fff001fefe9 = t281;
    *(uint64_t*)0x7fff001fefe8 = v7482;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t282;
    *(uint8_t*)0x7fff001fefe6 = t283;
    *(uint8_t*)0x7fff001fefe5 = t284;
    *(uint8_t*)0x7fff001fefe4 = t285;
    *(uint8_t*)0x7fff001fefe3 = t286;
    *(uint8_t*)0x7fff001fefe2 = t287;
    *(uint8_t*)0x7fff001fefe1 = t288;
    *(uint64_t*)0x7fff001fefe0 = v7516;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v7510;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t289;
```
