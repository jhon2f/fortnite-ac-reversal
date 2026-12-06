# Devirtualized pseudocode — chain bdll_180390532

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180390532` |
| seed | `0x25821d3629f511eb` |
| insns_emulated | `913` |
| expected_insns | `821` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 812 |
| raw mem_writes | 1050 |
| stmts after lifting | 1862 |
| constant-only writes before fold | 1165 |
| constant-only writes after fold  | 1165 |
| byte-stores coalesced | 100 |
| stmts killed by DCE | 538 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.07 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v2824 - v2818)
    t2 = (v3308 - v2979)
    t3 = (v2822 - v3883)
    t4 = (v3885 - v3912)
    t5 = (v3927 + v3919)
    t6 = (v3912 + v3883)
    t7 = (v3941 + v3937)
    t8 = (v4828 ^ v4824)
    t9 = (v4830 * v4824)
   t10 = (v4841 >> 0x3c)
   t11 = (v4850 >> 0x20)
   t12 = (v4852 >> (zext<64>(extract<7:0>(v4843)) & 0x3f))
   t13 = (v4859 ^ v4837)
   t14 = (v4875 ^ v4873)
   t15 = (v4877 * v4873)
   t16 = (v4888 >> 0x3c)
   t17 = (v4897 >> 0x20)
   t18 = (v4899 >> (zext<64>(extract<7:0>(v4890)) & 0x3f))
   t19 = (v4866 * v4824)
   t20 = (v4906 ^ v4884)
   t21 = (v4917 * v4873)
   t22 = (v4913 ^ v4924)
   t23 = (v4937 ^ v4935)
   t24 = (v4939 * v4935)
   t25 = (v4950 >> 0x3c)
   t26 = (v4959 >> 0x20)
   t27 = (v4961 >> (zext<64>(extract<7:0>(v4952)) & 0x3f))
   t28 = (v4975 ^ v4928)
   t29 = (v4968 ^ v4946)
   t30 = (v4997 * v4935)
   t31 = (v5004 ^ v4924)
   t32 = (v5015 ^ v5008)
   t33 = (v5039 ^ v5037)
   t34 = (v5041 * v5037)
   t35 = (v5052 >> 0x3c)
   t36 = (v5061 >> 0x20)
   t37 = (v5063 >> (zext<64>(extract<7:0>(v5054)) & 0x3f))
   t38 = (v5070 ^ v5048)
   t39 = (v5077 * v5037)
   t40 = (v5084 ^ v4924)
   t41 = (v5095 ^ v5088)
   t42 = (v5155 | v4984)
   t43 = (v5157 | v5104)
   t44 = concat(0x0, ((v5169 == 1) ? 0x1 : 0x0))
   t45 = (v5195 ^ v5193)
   t46 = (v5197 * v5193)
   t47 = (v5208 >> 0x3c)
   t48 = (v5217 >> 0x20)
   t49 = (v5219 >> (zext<64>(extract<7:0>(v5210)) & 0x3f))
   t50 = (v5226 ^ v5204)
   t51 = (v5233 * v5193)
   t52 = (v5240 ^ v4924)
   t53 = (v5278 + v5270)
   t54 = (v5820 - v5822)
   t55 = (v5649 - v5822)
   t56 = (v5987 | v5017)
   t57 = (v6025 - v6027)
   t58 = (v5989 | v4977)
   t59 = concat(extract<63:8>(v5979), ((v6080 == 0) ? 0x1 : 0x0))
   t60 = concat(extract<63:8>(v5979), (((v6080 == 0) ? 0x1 : 0x0) | 0x1))
   t61 = concat(extract<63:8>(v5979), ((((v6080 == 0) ? 0x1 : 0x0) | 0x1) & 0x13))
   t62 = zext<?>(v6123)
   t63 = (v6326 - v6328)
   t64 = (v6376 - v6328)
   t65 = (v7008 * v7006)
   t66 = (v7014 >> 0x20)
   t67 = (v7023 >> 0x3c)
   t68 = (v7016 >> (zext<64>(extract<7:0>(v7025)) & 0x3f))
   t69 = (v7032 ^ v7010)
   t70 = (v7039 * v7006)
   t71 = (v7046 ^ v7004)
   t72 = (v7057 * v7050)
   t73 = (v7063 ^ v7059)
   t74 = (v7050 * v7080)
   t75 = (v7086 ^ v7082)
   t76 = extract<63:0>(bvudiv(0x0, zext<?>(v6894)))
   t77 = extract<63:0>(bvurem(0x0, zext<?>(v6894)))
   t78 = extract<63:56>(v2059)
   t79 = extract<55:48>(v2059)
   t80 = extract<47:40>(v2059)
   t81 = extract<39:32>(v2059)
   t82 = extract<31:24>(v2059)
   t83 = extract<23:16>(v2059)
   t84 = extract<15:8>(v2059)
   t85 = extract<63:56>(v2050)
   t86 = extract<55:48>(v2050)
   t87 = extract<47:40>(v2050)
   t88 = extract<39:32>(v2050)
   t89 = extract<31:24>(v2050)
   t90 = extract<23:16>(v2050)
   t91 = extract<15:8>(v2050)
   t92 = extract<63:56>(v2056)
   t93 = extract<55:48>(v2056)
   t94 = extract<47:40>(v2056)
   t95 = extract<39:32>(v2056)
   t96 = extract<31:24>(v2056)
   t97 = extract<23:16>(v2056)
   t98 = extract<15:8>(v2056)
   t99 = extract<63:56>(v2048)
  t100 = extract<55:48>(v2048)
  t101 = extract<47:40>(v2048)
  t102 = extract<39:32>(v2048)
  t103 = extract<31:24>(v2048)
  t104 = extract<23:16>(v2048)
  t105 = extract<15:8>(v2048)
  t106 = extract<63:56>(v2049)
  t107 = extract<55:48>(v2049)
  t108 = extract<47:40>(v2049)
  t109 = extract<39:32>(v2049)
  t110 = extract<31:24>(v2049)
  t111 = extract<23:16>(v2049)
  t112 = extract<15:8>(v2049)
  t113 = extract<63:56>(v2055)
  t114 = extract<55:48>(v2055)
  t115 = extract<47:40>(v2055)
  t116 = extract<39:32>(v2055)
  t117 = extract<31:24>(v2055)
  t118 = extract<23:16>(v2055)
  t119 = extract<15:8>(v2055)
  t120 = extract<63:56>(v2054)
  t121 = extract<55:48>(v2054)
  t122 = extract<47:40>(v2054)
  t123 = extract<39:32>(v2054)
  t124 = extract<31:24>(v2054)
  t125 = extract<23:16>(v2054)
  t126 = extract<15:8>(v2054)
  t127 = extract<63:56>(v2051)
  t128 = extract<55:48>(v2051)
  t129 = extract<47:40>(v2051)
  t130 = extract<39:32>(v2051)
  t131 = extract<31:24>(v2051)
  t132 = extract<23:16>(v2051)
  t133 = extract<15:8>(v2051)
  t134 = extract<63:56>(v2247)
  t135 = extract<55:48>(v2247)
  t136 = extract<47:40>(v2247)
  t137 = extract<39:32>(v2247)
  t138 = extract<31:24>(v2247)
  t139 = extract<23:16>(v2247)
  t140 = extract<15:8>(v2247)
  t141 = extract<63:56>(v2058)
  t142 = extract<55:48>(v2058)
  t143 = extract<47:40>(v2058)
  t144 = extract<39:32>(v2058)
  t145 = extract<31:24>(v2058)
  t146 = extract<23:16>(v2058)
  t147 = extract<15:8>(v2058)
  t148 = extract<63:56>(v2053)
  t149 = extract<55:48>(v2053)
  t150 = extract<47:40>(v2053)
  t151 = extract<39:32>(v2053)
  t152 = extract<31:24>(v2053)
  t153 = extract<23:16>(v2053)
  t154 = extract<15:8>(v2053)
  t155 = extract<63:56>(v2057)
  t156 = extract<55:48>(v2057)
  t157 = extract<47:40>(v2057)
  t158 = extract<39:32>(v2057)
  t159 = extract<31:24>(v2057)
  t160 = extract<23:16>(v2057)
  t161 = extract<15:8>(v2057)
  t162 = extract<63:56>(v2805)
  t163 = extract<55:48>(v2805)
  t164 = extract<47:40>(v2805)
  t165 = extract<39:32>(v2805)
  t166 = extract<31:24>(v2805)
  t167 = extract<23:16>(v2805)
  t168 = extract<15:8>(v2805)
  t169 = extract<63:56>(v2953)
  t170 = extract<55:48>(v2953)
  t171 = extract<47:40>(v2953)
  t172 = extract<39:32>(v2953)
  t173 = extract<31:24>(v2953)
  t174 = extract<23:16>(v2953)
  t175 = extract<15:8>(v2953)
  t176 = extract<63:56>(v2966)
  t177 = extract<55:48>(v2966)
  t178 = extract<47:40>(v2966)
  t179 = extract<39:32>(v2966)
  t180 = extract<31:24>(v2966)
  t181 = extract<23:16>(v2966)
  t182 = extract<15:8>(v2966)
  t183 = extract<63:56>(v2981)
  t184 = extract<55:48>(v2981)
  t185 = extract<47:40>(v2981)
  t186 = extract<39:32>(v2981)
  t187 = extract<31:24>(v2981)
  t188 = extract<23:16>(v2981)
  t189 = extract<15:8>(v2981)
  t190 = extract<63:56>(v2994)
  t191 = extract<55:48>(v2994)
  t192 = extract<47:40>(v2994)
  t193 = extract<39:32>(v2994)
  t194 = extract<31:24>(v2994)
  t195 = extract<23:16>(v2994)
  t196 = extract<15:8>(v2994)
  t197 = extract<63:56>(v3020)
  t198 = extract<55:48>(v3020)
  t199 = extract<47:40>(v3020)
  t200 = extract<39:32>(v3020)
  t201 = extract<31:24>(v3020)
  t202 = extract<23:16>(v3020)
  t203 = extract<15:8>(v3020)
  t204 = extract<63:56>(v3033)
  t205 = extract<55:48>(v3033)
  t206 = extract<47:40>(v3033)
  t207 = extract<39:32>(v3033)
  t208 = extract<31:24>(v3033)
  t209 = extract<23:16>(v3033)
  t210 = extract<15:8>(v3033)
  t211 = extract<63:56>(v3059)
  t212 = extract<55:48>(v3059)
  t213 = extract<47:40>(v3059)
  t214 = extract<39:32>(v3059)
  t215 = extract<31:24>(v3059)
  t216 = extract<23:16>(v3059)
  t217 = extract<15:8>(v3059)
  t218 = extract<63:56>(v3895)
  t219 = extract<55:48>(v3895)
  t220 = extract<47:40>(v3895)
  t221 = extract<39:32>(v3895)
  t222 = extract<31:24>(v3895)
  t223 = extract<23:16>(v3895)
  t224 = extract<15:8>(v3895)
  t225 = extract<63:56>(v3949)
  t226 = extract<55:48>(v3949)
  t227 = extract<47:40>(v3949)
  t228 = extract<39:32>(v3949)
  t229 = extract<31:24>(v3949)
  t230 = extract<23:16>(v3949)
  t231 = extract<15:8>(v3949)
  t232 = extract<63:56>(v4977)
  t233 = extract<55:48>(v4977)
  t234 = extract<47:40>(v4977)
  t235 = extract<39:32>(v4977)
  t236 = extract<31:24>(v4977)
  t237 = extract<23:16>(v4977)
  t238 = extract<15:8>(v4977)
  t239 = extract<63:56>(v5017)
  t240 = extract<55:48>(v5017)
  t241 = extract<47:40>(v5017)
  t242 = extract<39:32>(v5017)
  t243 = extract<31:24>(v5017)
  t244 = extract<23:16>(v5017)
  t245 = extract<15:8>(v5017)
  t246 = extract<63:56>(v5097)
  t247 = extract<55:48>(v5097)
  t248 = extract<47:40>(v5097)
  t249 = extract<39:32>(v5097)
  t250 = extract<31:24>(v5097)
  t251 = extract<23:16>(v5097)
  t252 = extract<15:8>(v5097)
  t253 = extract<63:56>(v5979)
  t254 = extract<55:48>(v5979)
  t255 = extract<47:40>(v5979)
  t256 = extract<39:32>(v5979)
  t257 = extract<31:24>(v5979)
  t258 = extract<23:16>(v5979)
  t259 = extract<15:8>(v5979)
  t260 = ((((v6080 == 0) ? 0x1 : 0x0) | 0x1) & 0x13)
  t261 = zext<?>(v6122)
  t262 = extract<63:56>(v6146)
  t263 = extract<55:48>(v6146)
  t264 = extract<47:40>(v6146)
  t265 = extract<39:32>(v6146)
  t266 = extract<31:24>(v6146)
  t267 = extract<23:16>(v6146)
  t268 = extract<15:8>(v6146)
  t269 = extract<63:56>(v6930)
  t270 = extract<55:48>(v6930)
  t271 = extract<47:40>(v6930)
  t272 = extract<39:32>(v6930)
  t273 = extract<31:24>(v6930)
  t274 = extract<23:16>(v6930)
  t275 = extract<15:8>(v6930)
  t276 = extract<63:56>(v6888)
  t277 = extract<55:48>(v6888)
  t278 = extract<47:40>(v6888)
  t279 = extract<39:32>(v6888)
  t280 = extract<31:24>(v6888)
  t281 = extract<23:16>(v6888)
  t282 = extract<15:8>(v6888)
  t283 = extract<63:56>(v6922)
  t284 = extract<55:48>(v6922)
  t285 = extract<47:40>(v6922)
  t286 = extract<39:32>(v6922)
  t287 = extract<31:24>(v6922)
  t288 = extract<23:16>(v6922)
  t289 = extract<15:8>(v6922)
  t290 = (v6916 & v7065)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1801899f1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1801a9308: mov rbp, rsp
    rbp = v2770;

    // 0x1801a9312: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1801a931a: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1801a9326: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2247;

    // 0x1801a932e: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1801a933d: mov rdi, r14
    rdi = v2822;

    // 0x1801a9340: sub rdi, rdx
    rdi = t1;

    // 0x1801a9367: mov r8, rsi
    r8 = v2865;

    // 0x1801a936e: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2234;

    // 0x1801a939f: or r10, r8
    r10 = v2918;

    // 0x1801a93a2: imul rdi, r10
    rdi = v2826;

    // 0x1801a93ad: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x1801a93b9: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x1801a93c8: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x1801a93d0: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x1801a93dc: mov r8, qword ptr [r12 + 0xc8]
    r8 = v2051;

    // 0x1801a93fa: mov r8, qword ptr [r12 + 0x120]
    r8 = v2058;

    // 0x1801a9409: mov r8, qword ptr [r12 + 0x138]
    r8 = v2053;

    // 0x1801a9418: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x1801a9424: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x1801a9440: mov r8, r12
    r8 = v3072;

    // 0x1801a9453: mov r9, r8
    r9 = v3109;

    // 0x1801a945a: or r11, r9
    r11 = v3076;

    // 0x1801a945d: mov r9, r12
    r9 = v3072;

    // 0x1801a9489: or r9, rbx
    r9 = v3175;

    // 0x1801a948c: mov r11, r12
    r11 = v3072;

    // 0x1801a94a9: btr r9, 0x3f
    r9 = v3196;

    // 0x1801a94ae: or r9, rdx
    r9 = v3245;

    // 0x1801a94c8: mov rdi, rsi
    rdi = v2880;

    // 0x1801a94d1: mov rdx, r14
    rdx = v2822;

    // 0x1801a94d7: imul rdx, r10
    rdx = v3285;

    // 0x1801a94df: mov rdx, r14
    rdx = v2822;

    // 0x1801a94e2: sub rdx, rax
    rdx = t2;

    // 0x1801a94e5: imul rdx, r10
    rdx = v3310;

    // 0x1801a9522: mov rcx, r14
    rcx = v2822;

    // 0x1801a9528: mov r8, rcx
    r8 = v3385;

    // 0x1801a953b: imul r9, r10
    r9 = v3405;

    // 0x1801a95a6: add r8, rdx
    r8 = v3478;

    // 0x1801a95c6: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2865;

    // 0x1801a9601: sub r9, rdx
    r9 = v3610;

    // 0x1801a961b: add r8, rdx
    r8 = v3636;

    // 0x1801a9622: mov rsi, rax
    rsi = v3599;

    // 0x1801a962c: add r8, r11
    r8 = v3655;

    // 0x1801a963c: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3046;

    // 0x1801a965d: imul r11, r10
    r11 = v3709;

    // 0x1801a9685: add r11, r9
    r11 = v3741;

    // 0x1801a96b9: sub rax, r9
    rax = v3818;

    // 0x1801a96cc: add r11, r9
    r11 = v3844;

    // 0x1801a96d3: add r11, rbx
    r11 = v3852;

    // 0x1801a96dd: mov r9, qword ptr [rbp - 0x20]
    r9 = v3059;

    // 0x1801a96e1: sub r14, r9
    r14 = t3;

    // 0x1801a96e4: mov rax, r10
    rax = v2931;

    // 0x1801a96e7: imul rax, r14
    rax = v3885;

    // 0x1801a96fc: sub r14, rcx
    r14 = t4;

    // 0x1801a9709: add rax, r14
    rax = t5;

    // 0x1801a970c: imul rax, r10
    rax = v3929;

    // 0x1801a9710: add rcx, r9
    rcx = t6;

    // 0x1801a9713: add rcx, rax
    rcx = t7;

    // 0x1801a9724: mov r9, qword ptr [rbp - 0x30]
    r9 = v3046;

    // 0x1801a9728: mov r10, r9
    r10 = v3970;

    // 0x1801a972b: xor r10, rax
    r10 = v3968;

    // 0x1801a9732: mov rcx, r10
    rcx = v3981;

    // 0x1801a9739: mov r11, r10
    r11 = v3981;

    // 0x1801a9740: shr r11, cl
    r11 = v3996;

    // 0x1801a974d: mov r14, r9
    r14 = v3970;

    // 0x1801a9750: mov rsi, r9
    rsi = v3970;

    // 0x1801a9753: xor r14, rbx
    r14 = v4010;

    // 0x1801a975a: mov rcx, r14
    rcx = v4023;

    // 0x1801a9761: mov r9, r14
    r9 = v4023;

    // 0x1801a9783: mov rbx, rsi
    rbx = v4014;

    // 0x1801a9786: xor rbx, r10
    rbx = v4074;

    // 0x1801a978d: mov rcx, rbx
    rcx = v4085;

    // 0x1801a9794: mov rax, rbx
    rax = v4085;

    // 0x1801a97b2: mov rbx, rsi
    rbx = v4014;

    // 0x1801a97b5: xor rbx, r10
    rbx = v4132;

    // 0x1801a97bc: mov rcx, rbx
    rcx = v4143;

    // 0x1801a97c3: mov r14, rbx
    r14 = v4143;

    // 0x1801a981a: mov r14, rsi
    r14 = v4014;

    // 0x1801a981d: xor r14, r10
    r14 = v4252;

    // 0x1801a9824: mov rcx, r14
    rcx = v4263;

    // 0x1801a982b: mov r15, r14
    r15 = v4263;

    // 0x1801a9832: shr r15, cl
    r15 = v4278;

    // 0x1801a9853: mov r11, r9
    r11 = v4327;

    // 0x1801a9860: mov r14, r12
    r14 = v3072;

    // 0x1801a9863: xor r14, r10
    r14 = v4331;

    // 0x1801a986a: mov rcx, r14
    rcx = v4342;

    // 0x1801a9871: mov r9, r14
    r9 = v4342;

    // 0x1801a98a4: mov r10, r12
    r10 = v3072;

    // 0x1801a98a7: xor r10, r8
    r10 = v4413;

    // 0x1801a98ae: mov rcx, r10
    rcx = v4424;

    // 0x1801a98b5: mov rdx, r10
    rdx = v4424;

    // 0x1801a98d3: mov r10, r12
    r10 = v3072;

    // 0x1801a98d6: xor r10, r8
    r10 = v4471;

    // 0x1801a98dd: mov rcx, r10
    rcx = v4482;

    // 0x1801a98e4: mov rbx, r10
    rbx = v4482;

    // 0x1801a9922: mov r11, qword ptr [rbp - 0x18]
    r11 = v2899;

    // 0x1801a9937: sub r8, rax
    r8 = v4586;

    // 0x1801a994e: mov r10, r12
    r10 = v3072;

    // 0x1801a9951: xor r10, r9
    r10 = v4609;

    // 0x1801a9958: mov rcx, r10
    rcx = v4620;

    // 0x1801a995f: mov r14, r10
    r14 = v4620;

    // 0x1801a998a: mov r10, r9
    r10 = v4691;

    // 0x1801a999b: xor r12, r9
    r12 = v4697;

    // 0x1801a99a2: mov rcx, r12
    rcx = v4706;

    // 0x1801a99a9: mov r11, r12
    r11 = v4706;

    // 0x1801a99ce: add r8, rax
    r8 = v4547;

    // 0x1801a99d1: mov rax, r11
    rax = v4764;

    // 0x1801a99d4: sub rax, r8
    rax = v4790;

    // 0x1801a99e8: add rcx, r8
    rcx = v4782;

    // 0x1801a99eb: mov r11, rcx
    r11 = v4814;

    // 0x1801a99f8: mov r10, qword ptr [rbp - 0x28]
    r10 = v2981;

    // 0x1801a99fc: mov rax, r10
    rax = v4826;

    // 0x1801a99ff: xor rax, rdi
    rax = t8;

    // 0x1801a9a02: imul rax, rdi
    rax = t9;

    // 0x1801a9a06: mov rcx, rax
    rcx = v4837;

    // 0x1801a9a09: shr rcx, 0x3c
    rcx = t10;

    // 0x1801a9a0d: mov rdx, rax
    rdx = v4837;

    // 0x1801a9a10: shr rdx, 0x20
    rdx = t11;

    // 0x1801a9a14: shr rdx, cl
    rdx = t12;

    // 0x1801a9a17: xor rdx, rax
    rdx = t13;

    // 0x1801a9a24: mov r9, r10
    r9 = v4826;

    // 0x1801a9a27: xor r9, r8
    r9 = t14;

    // 0x1801a9a2a: imul r9, r8
    r9 = t15;

    // 0x1801a9a2e: mov rcx, r9
    rcx = v4884;

    // 0x1801a9a31: shr rcx, 0x3c
    rcx = t16;

    // 0x1801a9a35: mov rax, r9
    rax = v4884;

    // 0x1801a9a38: shr rax, 0x20
    rax = t17;

    // 0x1801a9a3c: shr rax, cl
    rax = t18;

    // 0x1801a9a3f: imul rdx, rdi
    rdx = t19;

    // 0x1801a9a43: xor rax, r9
    rax = t20;

    // 0x1801a9a46: imul rax, r8
    rax = t21;

    // 0x1801a9a4a: xor rdx, rax
    rdx = t22;

    // 0x1801a9a57: mov r8, r10
    r8 = v4826;

    // 0x1801a9a5a: xor r8, rdi
    r8 = t23;

    // 0x1801a9a5d: imul r8, rdi
    r8 = t24;

    // 0x1801a9a61: mov rcx, r8
    rcx = v4946;

    // 0x1801a9a64: shr rcx, 0x3c
    rcx = t25;

    // 0x1801a9a68: mov r9, r8
    r9 = v4946;

    // 0x1801a9a6b: shr r9, 0x20
    r9 = t26;

    // 0x1801a9a6f: shr r9, cl
    r9 = t27;

    // 0x1801a9a7c: xor rcx, rdx
    rcx = t28;

    // 0x1801a9a7f: mov rsi, rcx
    rsi = v4977;

    // 0x1801a9a86: xor r9, r8
    r9 = t29;

    // 0x1801a9a89: imul r9, rdi
    r9 = t30;

    // 0x1801a9a8d: xor r9, rax
    r9 = t31;

    // 0x1801a9a9a: xor rcx, r9
    rcx = t32;

    // 0x1801a9a9d: mov r9, rcx
    r9 = v5017;

    // 0x1801a9aae: mov rdi, r10
    rdi = v4826;

    // 0x1801a9ab1: xor rdi, rdx
    rdi = t33;

    // 0x1801a9ab4: imul rdi, rdx
    rdi = t34;

    // 0x1801a9ab8: mov rcx, rdi
    rcx = v5048;

    // 0x1801a9abb: shr rcx, 0x3c
    rcx = t35;

    // 0x1801a9abf: mov r8, rdi
    r8 = v5048;

    // 0x1801a9ac2: shr r8, 0x20
    r8 = t36;

    // 0x1801a9ac6: shr r8, cl
    r8 = t37;

    // 0x1801a9ac9: xor r8, rdi
    r8 = t38;

    // 0x1801a9acc: imul r8, rdx
    r8 = t39;

    // 0x1801a9ad0: xor r8, rax
    r8 = t40;

    // 0x1801a9add: xor rcx, r8
    rcx = t41;

    // 0x1801a9ae0: mov rdi, rcx
    rdi = v5097;

    // 0x1801a9ae7: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2865;

    // 0x1801a9afa: sub r12, r11
    r12 = v5128;

    // 0x1801a9b08: mov rcx, r9
    rcx = v5024;

    // 0x1801a9b0b: or rcx, rsi
    rcx = t42;

    // 0x1801a9b0e: or rcx, rdi
    rcx = t43;

    // 0x1801a9b16: sete sil
    rsi = t44;

    // 0x1801a9b2a: mov rdi, r10
    rdi = v4826;

    // 0x1801a9b2d: xor rdi, rdx
    rdi = t45;

    // 0x1801a9b30: imul rdi, rdx
    rdi = t46;

    // 0x1801a9b34: mov rcx, rdi
    rcx = v5204;

    // 0x1801a9b37: shr rcx, 0x3c
    rcx = t47;

    // 0x1801a9b3b: mov rbx, rdi
    rbx = v5204;

    // 0x1801a9b3e: shr rbx, 0x20
    rbx = t48;

    // 0x1801a9b42: shr rbx, cl
    rbx = t49;

    // 0x1801a9b45: xor rbx, rdi
    rbx = t50;

    // 0x1801a9b48: imul rbx, rdx
    rbx = t51;

    // 0x1801a9b4c: xor rbx, rax
    rbx = t52;

    // 0x1801a9b4f: sub rbx, r11
    rbx = v5244;

    // 0x1801a9b56: sub rbx, r12
    rbx = v5251;

    // 0x1801a9b63: add r15, rbx
    r15 = t53;

    // 0x1801a9b70: mov r9, qword ptr [rbp - 0x30]
    r9 = v3046;

    // 0x1801a9b74: mov rbx, r9
    rbx = v5290;

    // 0x1801a9b77: xor rbx, rdi
    rbx = v5288;

    // 0x1801a9b7e: mov rcx, rbx
    rcx = v5301;

    // 0x1801a9b85: mov r8, rbx
    r8 = v5301;

    // 0x1801a9b8f: mov r10, qword ptr [rbp - 0x98]
    r10 = v3599;

    // 0x1801a9bad: mov rdi, r9
    rdi = v5290;

    // 0x1801a9bb0: xor rdi, rdx
    rdi = v5352;

    // 0x1801a9bb7: mov rcx, rdi
    rcx = v5363;

    // 0x1801a9bbe: mov rbx, rdi
    rbx = v5363;

    // 0x1801a9be9: mov rbx, r9
    rbx = v5290;

    // 0x1801a9bec: mov rdx, r9
    rdx = v5290;

    // 0x1801a9bef: xor rbx, r13
    rbx = v5419;

    // 0x1801a9bf6: mov rcx, rbx
    rcx = v5432;

    // 0x1801a9bfd: mov r14, rbx
    r14 = v5432;

    // 0x1801a9c26: add r13, r11
    r13 = v4822;

    // 0x1801a9c33: sub r9, r13
    r9 = v5502;

    // 0x1801a9c54: mov r14, rdx
    r14 = v5423;

    // 0x1801a9c57: mov r10, rdx
    r10 = v5423;

    // 0x1801a9c5a: xor r14, rax
    r14 = v5545;

    // 0x1801a9c61: mov rcx, r14
    rcx = v5558;

    // 0x1801a9c68: mov rdi, r14
    rdi = v5558;

    // 0x1801a9c96: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3864;

    // 0x1801a9ca1: mov rax, qword ptr [rbp - 0x40]
    rax = v3895;

    // 0x1801a9ca5: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3059;

    // 0x1801a9ca9: mov rax, qword ptr [rax + rcx]
    rax = v3444;

    // 0x1801a9cbb: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3949;

    // 0x1801a9cbf: mov rsi, qword ptr [rax + rcx]
    rsi = v3444;

    // 0x1801a9cd1: xor r10, rdi
    r10 = v5653;

    // 0x1801a9cd8: mov rcx, r10
    rcx = v5662;

    // 0x1801a9cdf: mov rax, r10
    rax = v5662;

    // 0x1801a9cf9: sub rax, qword ptr [rbp - 0x68]
    rax = v5711;

    // 0x1801a9cfd: sub rax, r12
    rax = v5718;

    // 0x1801a9d00: sub rax, r15
    rax = v5726;

    // 0x1801a9d03: sub rax, r9
    rax = v5734;

    // 0x1801a9d13: add r13, qword ptr [rbp - 0x58]
    r13 = v2792;

    // 0x1801a9d17: add r13, r9
    r13 = v5760;

    // 0x1801a9d2f: add r15, rdx
    r15 = v5778;

    // 0x1801a9d36: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v2805;

    // 0x1801a9d3d: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2981;

    // 0x1801a9d41: sub rdx, rdi
    rdx = t54;

    // 0x1801a9d44: mov r10, qword ptr [rbp - 0x90]
    r10 = v4384;

    // 0x1801a9d4b: mov rax, r10
    rax = v5832;

    // 0x1801a9d52: sub rsi, rdi
    rsi = t55;

    // 0x1801a9d55: sub rsi, rax
    rsi = v5840;

    // 0x1801a9d5d: add rsi, rax
    rsi = v5836;

    // 0x1801a9d60: add rdi, rsi
    rdi = v5822;

    // 0x1801a9d63: sub rdx, rsi
    rdx = v5824;

    // 0x1801a9d66: mov rax, rdx
    rax = v5876;

    // 0x1801a9d69: mov r8, rdx
    r8 = v5876;

    // 0x1801a9d6c: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4735;

    // 0x1801a9d77: add rdi, rax
    rdi = v5868;

    // 0x1801a9d7a: mov rdx, rdi
    rdx = v5894;

    // 0x1801a9d7d: add rsi, rax
    rsi = v5890;

    // 0x1801a9d80: sub r8, rax
    r8 = v5886;

    // 0x1801a9d83: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5175;

    // 0x1801a9d87: or rdi, qword ptr [rbp - 0x18]
    rdi = v5138;

    // 0x1801a9d8f: or rdi, qword ptr [rbp - 0x48]
    rdi = v5512;

    // 0x1801a9d9a: add rdx, rsi
    rdx = v5902;

    // 0x1801a9d9d: sub r8, rsi
    r8 = v5912;

    // 0x1801a9da4: add r8, rdx
    r8 = v5959;

    // 0x1801a9da7: mov r11, qword ptr [rbp - 0x70]
    r11 = v5097;

    // 0x1801a9dab: or r11, qword ptr [rbp - 0x78]
    r11 = t56;

    // 0x1801a9dc6: mov r12, qword ptr [rbp - 0xd8]
    r12 = v2953;

    // 0x1801a9dcd: mov r13, qword ptr [rbp - 0xd0]
    r13 = v3033;

    // 0x1801a9dd4: sub r12, r13
    r12 = t57;

    // 0x1801a9dd7: mov rax, qword ptr [rbp - 0x60]
    rax = v2918;

    // 0x1801a9de7: mov rax, r10
    rax = v5832;

    // 0x1801a9dee: mov r10, rcx
    r10 = v5888;

    // 0x1801a9df1: or r11, qword ptr [rbp - 0x80]
    r11 = t58;

    // 0x1801a9df5: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v2673;

    // 0x1801a9e03: setne r8b
    r8 = t59;

    // 0x1801a9e07: or r8b, r9b
    r8 = t60;

    // 0x1801a9e0a: and r8b, bl
    r8 = t61;

    // 0x1801a9e0d: movzx r8d, r8b
    r8 = t62;

    // 0x1801a9e14: mov r15, qword ptr [rbp - 0x38]
    r15 = v5693;

    // 0x1801a9e1f: add r8, r13
    r8 = v6027;

    // 0x1801a9e26: mov r8, qword ptr [rbp - 0xe8]
    r8 = v2966;

    // 0x1801a9e2d: sub r8, r14
    r8 = v6165;

    // 0x1801a9e30: mov rsi, rax
    rsi = v6057;

    // 0x1801a9e37: mov r9, qword ptr [rbp - 0xc0]
    r9 = v3444;

    // 0x1801a9e3e: sub r9, r14
    r9 = v6181;

    // 0x1801a9e41: sub r9, rsi
    r9 = v6183;

    // 0x1801a9e44: mov r13, qword ptr [rbp - 0x50]
    r13 = v4568;

    // 0x1801a9e4c: add r9, rsi
    r9 = v6177;

    // 0x1801a9e4f: add r14, r9
    r14 = v6205;

    // 0x1801a9e52: sub r8, r9
    r8 = v6167;

    // 0x1801a9e55: mov rsi, r8
    rsi = v6221;

    // 0x1801a9e5c: mov r11, r10
    r11 = v6073;

    // 0x1801a9e5f: add r9, rsi
    r9 = v6231;

    // 0x1801a9e69: add r14, rsi
    r14 = v6231;

    // 0x1801a9e6c: sub r8, rsi
    r8 = v6221;

    // 0x1801a9e6f: add r14, r9
    r14 = v6253;

    // 0x1801a9e72: sub r8, r9
    r8 = v6265;

    // 0x1801a9e79: add r8, r14
    r8 = v6273;

    // 0x1801a9e8d: mov r8, rax
    r8 = v6057;

    // 0x1801a9ea2: mov rbx, qword ptr [rbp - 0x108]
    rbx = v2994;

    // 0x1801a9ea9: mov r10, qword ptr [rbp - 0x100]
    r10 = v3007;

    // 0x1801a9eb0: sub rbx, r10
    rbx = t63;

    // 0x1801a9eb7: lea r9, [r8 + r10]
    r9 = v6328;

    // 0x1801a9ebb: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5632;

    // 0x1801a9ec6: add r9, rdi
    r9 = v6342;

    // 0x1801a9ec9: add rdi, r8
    rdi = v6338;

    // 0x1801a9ecc: mov r12, qword ptr [rbp - 0x110]
    r12 = v3020;

    // 0x1801a9ed3: sub r12, rdi
    r12 = v6374;

    // 0x1801a9ed6: sub r12, r10
    r12 = t64;

    // 0x1801a9ed9: sub rbx, rdi
    rbx = v6330;

    // 0x1801a9edc: mov r10, rdi
    r10 = v6366;

    // 0x1801a9edf: mov r8, rbx
    r8 = v6392;

    // 0x1801a9ee2: mov rdi, r11
    rdi = v6235;

    // 0x1801a9ee9: add r10, r8
    r10 = v6406;

    // 0x1801a9eef: mov r14, qword ptr [rbp - 0x28]
    r14 = v5922;

    // 0x1801a9ef7: sub r12, r8
    r12 = v6384;

    // 0x1801a9efa: add r8, r10
    r8 = v6428;

    // 0x1801a9efd: sub r12, r10
    r12 = v6432;

    // 0x1801a9f00: add r9, r8
    r9 = v6358;

    // 0x1801a9f03: sub rbx, r8
    rbx = v6392;

    // 0x1801a9f06: mov r11, qword ptr [rbp - 0x48]
    r11 = v5512;

    // 0x1801a9f0e: add r9, r12
    r9 = v6456;

    // 0x1801a9f11: sub rbx, r12
    rbx = v6464;

    // 0x1801a9f18: add rbx, r9
    rbx = v6478;

    // 0x1801a9f22: mov r9, qword ptr [rbp - 0x30]
    r9 = v3046;

    // 0x1801a9f3a: or rdx, qword ptr [rbp - 0x60]
    rdx = v2918;

    // 0x1801a9f3e: or rdx, r11
    rdx = v6537;

    // 0x1801a9f41: or rdx, r15
    rdx = v6544;

    // 0x1801a9f44: or rdx, r14
    rdx = v6551;

    // 0x1801a9f47: mov r9, rdi
    r9 = v6404;

    // 0x1801a9f4a: or rdx, rdi
    rdx = v6558;

    // 0x1801a9f4d: imul rdx, r8
    rdx = v6529;

    // 0x1801a9f5f: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v4208;

    // 0x1801a9f66: mov r8, qword ptr [rbp - 0xb0]
    r8 = v4764;

    // 0x1801a9f81: mov r8, rdi
    r8 = v6619;

    // 0x1801a9f95: add rdi, rdx
    rdi = v6631;

    // 0x1801a9fa9: add rdx, rax
    rdx = v6662;

    // 0x1801a9fb0: sub rax, rdx
    rax = v6322;

    // 0x1801a9fbd: add rdi, rax
    rdi = v6684;

    // 0x1801a9fc4: sub rax, rdi
    rax = v6676;

    // 0x1801a9fd1: add r8, rax
    r8 = v6706;

    // 0x1801a9fd9: sub rax, r8
    rax = v6698;

    // 0x1801a9fe6: add r9, rax
    r9 = v6728;

    // 0x1801a9fee: sub rax, r9
    rax = v6720;

    // 0x1801a9ffb: add r10, rax
    r10 = v6750;

    // 0x1801aa002: sub rax, r10
    rax = v6742;

    // 0x1801aa00f: add r11, rax
    r11 = v6772;

    // 0x1801aa016: add rsi, qword ptr [rbp - 0xe0]
    rsi = v2880;

    // 0x1801aa01d: add rsi, rdx
    rsi = v6786;

    // 0x1801aa020: add rsi, rdi
    rsi = v6794;

    // 0x1801aa023: add rsi, r8
    rsi = v6802;

    // 0x1801aa026: add rsi, r9
    rsi = v6810;

    // 0x1801aa029: add rsi, r10
    rsi = v6818;

    // 0x1801aa02c: add rsi, r11
    rsi = v6826;

    // 0x1801aa040: mov r12, rcx
    r12 = v6082;

    // 0x1801aa04a: pop rbp
    rbp = v2057;

    // 0x1803fb595: mov rsp, r12
    rsp = v6860;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5979;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6146;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6293;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6498;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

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
    rax = v6578;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v6904;

    // 0x18014a178: mov rax, rcx
    rax = v6902;

    // 0x18014a185: mov rsi, rcx
    rsi = v6902;

    // 0x18014a188: imul rsi, r11
    rsi = t65;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7010;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t66;

    // 0x18014a193: mov rcx, rsi
    rcx = v7010;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t67;

    // 0x18014a19a: shr rdx, cl
    rdx = t68;

    // 0x18014a19d: xor rdx, rsi
    rdx = t69;

    // 0x18014a1a0: imul rdx, r11
    rdx = t70;

    // 0x18014a1a4: xor rdx, rax
    rdx = t71;

    // 0x18014a1b1: imul rax, rdx
    rax = t72;

    // 0x18014a1bf: xor rcx, rax
    rcx = t73;

    // 0x18014a1d1: imul rdx, rax
    rdx = t74;

    // 0x18014a1df: xor rsi, rdx
    rsi = t75;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7065;

    // 0x18014a1ea: mov rax, r11
    rax = v7095;

    // 0x18014a1f0: div r8
    rax = t76;
    rdx = t77;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t78;
    *(uint8_t*)0x7fff001fee4e = t79;
    *(uint8_t*)0x7fff001fee4d = t80;
    *(uint8_t*)0x7fff001fee4c = t81;
    *(uint8_t*)0x7fff001fee4b = t82;
    *(uint8_t*)0x7fff001fee4a = t83;
    *(uint8_t*)0x7fff001fee49 = t84;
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
    *(uint8_t*)0x7fff001fee7f = t85;
    *(uint8_t*)0x7fff001fee7e = t86;
    *(uint8_t*)0x7fff001fee7d = t87;
    *(uint8_t*)0x7fff001fee7c = t88;
    *(uint8_t*)0x7fff001fee7b = t89;
    *(uint8_t*)0x7fff001fee7a = t90;
    *(uint8_t*)0x7fff001fee79 = t91;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t92;
    *(uint8_t*)0x7fff001fee26 = t93;
    *(uint8_t*)0x7fff001fee25 = t94;
    *(uint8_t*)0x7fff001fee24 = t95;
    *(uint8_t*)0x7fff001fee23 = t96;
    *(uint8_t*)0x7fff001fee22 = t97;
    *(uint8_t*)0x7fff001fee21 = t98;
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
    *(uint8_t*)0x7fff001feebf = t99;
    *(uint8_t*)0x7fff001feebe = t100;
    *(uint8_t*)0x7fff001feebd = t101;
    *(uint8_t*)0x7fff001feebc = t102;
    *(uint8_t*)0x7fff001feebb = t103;
    *(uint8_t*)0x7fff001feeba = t104;
    *(uint8_t*)0x7fff001feeb9 = t105;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t106;
    *(uint8_t*)0x7fff001feec6 = t107;
    *(uint8_t*)0x7fff001feec5 = t108;
    *(uint8_t*)0x7fff001feec4 = t109;
    *(uint8_t*)0x7fff001feec3 = t110;
    *(uint8_t*)0x7fff001feec2 = t111;
    *(uint8_t*)0x7fff001feec1 = t112;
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
    *(uint8_t*)0x7fff001feee7 = t113;
    *(uint8_t*)0x7fff001feee6 = t114;
    *(uint8_t*)0x7fff001feee5 = t115;
    *(uint8_t*)0x7fff001feee4 = t116;
    *(uint8_t*)0x7fff001feee3 = t117;
    *(uint8_t*)0x7fff001feee2 = t118;
    *(uint8_t*)0x7fff001feee1 = t119;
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
    *(uint8_t*)0x7fff001feeff = t120;
    *(uint8_t*)0x7fff001feefe = t121;
    *(uint8_t*)0x7fff001feefd = t122;
    *(uint8_t*)0x7fff001feefc = t123;
    *(uint8_t*)0x7fff001feefb = t124;
    *(uint8_t*)0x7fff001feefa = t125;
    *(uint8_t*)0x7fff001feef9 = t126;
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
    *(uint8_t*)0x7fff001fef0f = t127;
    *(uint8_t*)0x7fff001fef0e = t128;
    *(uint8_t*)0x7fff001fef0d = t129;
    *(uint8_t*)0x7fff001fef0c = t130;
    *(uint8_t*)0x7fff001fef0b = t131;
    *(uint8_t*)0x7fff001fef0a = t132;
    *(uint8_t*)0x7fff001fef09 = t133;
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
    *(uint8_t*)0x7fff001fef37 = t134;
    *(uint8_t*)0x7fff001fef36 = t135;
    *(uint8_t*)0x7fff001fef35 = t136;
    *(uint8_t*)0x7fff001fef34 = t137;
    *(uint8_t*)0x7fff001fef33 = t138;
    *(uint8_t*)0x7fff001fef32 = t139;
    *(uint8_t*)0x7fff001fef31 = t140;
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
    *(uint8_t*)0x7fff001fef67 = t141;
    *(uint8_t*)0x7fff001fef66 = t142;
    *(uint8_t*)0x7fff001fef65 = t143;
    *(uint8_t*)0x7fff001fef64 = t144;
    *(uint8_t*)0x7fff001fef63 = t145;
    *(uint8_t*)0x7fff001fef62 = t146;
    *(uint8_t*)0x7fff001fef61 = t147;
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
    *(uint8_t*)0x7fff001fef7f = t148;
    *(uint8_t*)0x7fff001fef7e = t149;
    *(uint8_t*)0x7fff001fef7d = t150;
    *(uint8_t*)0x7fff001fef7c = t151;
    *(uint8_t*)0x7fff001fef7b = t152;
    *(uint8_t*)0x7fff001fef7a = t153;
    *(uint8_t*)0x7fff001fef79 = t154;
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
    *(uint8_t*)0x7fff001fefbf = t155;
    *(uint8_t*)0x7fff001fefbe = t156;
    *(uint8_t*)0x7fff001fefbd = t157;
    *(uint8_t*)0x7fff001fefbc = t158;
    *(uint8_t*)0x7fff001fefbb = t159;
    *(uint8_t*)0x7fff001fefba = t160;
    *(uint8_t*)0x7fff001fefb9 = t161;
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

    // 0x180390549: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180189a02: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180189a13: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1801a9307: push rbp
    *(uint8_t*)0x7fff001fee37 = t155;
    *(uint8_t*)0x7fff001fee36 = t156;
    *(uint8_t*)0x7fff001fee35 = t157;
    *(uint8_t*)0x7fff001fee34 = t158;
    *(uint8_t*)0x7fff001fee33 = t159;
    *(uint8_t*)0x7fff001fee32 = t160;
    *(uint8_t*)0x7fff001fee31 = t161;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1801a9316: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x9e;
    *(uint8_t*)0x7fff001fedde = 0xad;
    *(uint8_t*)0x7fff001feddd = 0xe6;
    *(uint8_t*)0x7fff001feddc = 0xd5;
    *(uint8_t*)0x7fff001feddb = 0x86;
    *(uint8_t*)0x7fff001fedda = 0xdb;
    *(uint8_t*)0x7fff001fedd9 = 0x7c;
    *(uint64_t*)0x7fff001fedd8 = v2792;

    // 0x1801a931f: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t162;
    *(uint8_t*)0x7fff001fed6e = t163;
    *(uint8_t*)0x7fff001fed6d = t164;
    *(uint8_t*)0x7fff001fed6c = t165;
    *(uint8_t*)0x7fff001fed6b = t166;
    *(uint8_t*)0x7fff001fed6a = t167;
    *(uint8_t*)0x7fff001fed69 = t168;
    *(uint64_t*)0x7fff001fed68 = v2805;

    // 0x1801a934d: cmp r13, rax
    *(bytes<0>*)<sym> = 0x90a0a5e7c5f7780b;

    // 0x1801a9350: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x1801a9360: cmp r13, rax
    *(bytes<0>*)<sym> = 0x90a0a5e7c5f7780c;

    // 0x1801a936a: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2865;

    // 0x1801a9380: cmp r13, rax
    *(bytes<0>*)<sym> = 0xea0bc184634eaa50;

    // 0x1801a9394: cmp r13, rax
    *(bytes<0>*)<sym> = 0xea0bc184634eaa4f;

    // 0x1801a939b: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v2918;

    // 0x1801a93a6: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v2673;

    // 0x1801a93b2: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t169;
    *(uint8_t*)0x7fff001fed5e = t170;
    *(uint8_t*)0x7fff001fed5d = t171;
    *(uint8_t*)0x7fff001fed5c = t172;
    *(uint8_t*)0x7fff001fed5b = t173;
    *(uint8_t*)0x7fff001fed5a = t174;
    *(uint8_t*)0x7fff001fed59 = t175;
    *(uint64_t*)0x7fff001fed58 = v2953;

    // 0x1801a93c1: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t176;
    *(uint8_t*)0x7fff001fed4e = t177;
    *(uint8_t*)0x7fff001fed4d = t178;
    *(uint8_t*)0x7fff001fed4c = t179;
    *(uint8_t*)0x7fff001fed4b = t180;
    *(uint8_t*)0x7fff001fed4a = t181;
    *(uint8_t*)0x7fff001fed49 = t182;
    *(uint64_t*)0x7fff001fed48 = v2966;

    // 0x1801a93d8: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t183;
    *(uint8_t*)0x7fff001fee0e = t184;
    *(uint8_t*)0x7fff001fee0d = t185;
    *(uint8_t*)0x7fff001fee0c = t186;
    *(uint8_t*)0x7fff001fee0b = t187;
    *(uint8_t*)0x7fff001fee0a = t188;
    *(uint8_t*)0x7fff001fee09 = t189;
    *(uint64_t*)0x7fff001fee08 = v2981;

    // 0x1801a93e4: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = t190;
    *(uint8_t*)0x7fff001fed2e = t191;
    *(uint8_t*)0x7fff001fed2d = t192;
    *(uint8_t*)0x7fff001fed2c = t193;
    *(uint8_t*)0x7fff001fed2b = t194;
    *(uint8_t*)0x7fff001fed2a = t195;
    *(uint8_t*)0x7fff001fed29 = t196;
    *(uint64_t*)0x7fff001fed28 = v2994;

    // 0x1801a93f3: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x60;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x4;
    *(uint64_t*)0x7fff001fed30 = v3007;

    // 0x1801a9402: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = t197;
    *(uint8_t*)0x7fff001fed26 = t198;
    *(uint8_t*)0x7fff001fed25 = t199;
    *(uint8_t*)0x7fff001fed24 = t200;
    *(uint8_t*)0x7fff001fed23 = t201;
    *(uint8_t*)0x7fff001fed22 = t202;
    *(uint8_t*)0x7fff001fed21 = t203;
    *(uint64_t*)0x7fff001fed20 = v3020;

    // 0x1801a9411: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t204;
    *(uint8_t*)0x7fff001fed66 = t205;
    *(uint8_t*)0x7fff001fed65 = t206;
    *(uint8_t*)0x7fff001fed64 = t207;
    *(uint8_t*)0x7fff001fed63 = t208;
    *(uint8_t*)0x7fff001fed62 = t209;
    *(uint8_t*)0x7fff001fed61 = t210;
    *(uint64_t*)0x7fff001fed60 = v3033;

    // 0x1801a9420: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3046;

    // 0x1801a942c: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t211;
    *(uint8_t*)0x7fff001fee16 = t212;
    *(uint8_t*)0x7fff001fee15 = t213;
    *(uint8_t*)0x7fff001fee14 = t214;
    *(uint8_t*)0x7fff001fee13 = t215;
    *(uint8_t*)0x7fff001fee12 = t216;
    *(uint8_t*)0x7fff001fee11 = t217;
    *(uint64_t*)0x7fff001fee10 = v3059;

    // 0x1801a9449: cmp r11d, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801a9466: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801a9493: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801a94db: mov qword ptr [rdx + r9], r8
    *(uint64_t*)0x7fff001fed18 = v3275;

    // 0x1801a94f6: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0xe1;
    *(uint8_t*)0x7fff001fed46 = 0x4e;
    *(uint8_t*)0x7fff001fed45 = 0x24;
    *(uint8_t*)0x7fff001fed44 = 0x20;
    *(uint8_t*)0x7fff001fed43 = 0x14;
    *(uint8_t*)0x7fff001fed42 = 0xc4;
    *(uint8_t*)0x7fff001fed41 = 0x3f;
    *(uint64_t*)0x7fff001fed40 = v3324;

    // 0x1801a950a: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x2e;
    *(uint8_t*)0x7fff001fed3e = 0xc9;
    *(uint8_t*)0x7fff001fed3d = 0x3f;
    *(uint8_t*)0x7fff001fed3c = 0x6;
    *(uint8_t*)0x7fff001fed3b = 0xd;
    *(uint8_t*)0x7fff001fed3a = 0x18;
    *(uint8_t*)0x7fff001fed39 = 0x65;
    *(uint64_t*)0x7fff001fed38 = v3344;

    // 0x1801a9511: mov qword ptr [rdx + rax], r8
    *(uint64_t*)0x7fff001fed18 = v3344;

    // 0x1801a955f: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x1d;
    *(uint8_t*)0x7fff001fed76 = 0xaf;
    *(uint8_t*)0x7fff001fed75 = 0xee;
    *(uint8_t*)0x7fff001fed74 = 0xb5;
    *(uint8_t*)0x7fff001fed73 = 0xc9;
    *(uint8_t*)0x7fff001fed72 = 0x86;
    *(uint8_t*)0x7fff001fed71 = 0x24;
    *(uint64_t*)0x7fff001fed70 = v3444;

    // 0x1801a9570: mov qword ptr [r8 + rdx], r9
    *(uint8_t*)0x7fff001fed1f = 0x1d;
    *(uint8_t*)0x7fff001fed1e = 0xaf;
    *(uint8_t*)0x7fff001fed1d = 0xee;
    *(uint8_t*)0x7fff001fed1c = 0xb5;
    *(uint8_t*)0x7fff001fed1b = 0xc9;
    *(uint8_t*)0x7fff001fed1a = 0x86;
    *(uint8_t*)0x7fff001fed19 = 0x24;
    *(uint64_t*)0x7fff001fed18 = v3444;

    // 0x1801a959e: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v2899;

    // 0x1801a95d8: cmp r13, r9
    *(bytes<0>*)<sym> = 0x6ebd5163a1971997;

    // 0x1801a95db: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1801a95eb: cmp r13, r9
    *(bytes<0>*)<sym> = 0x6ebd5163a1971998;

    // 0x1801a9614: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x7f;
    *(uint8_t*)0x7fff001fed52 = 0xff;
    *(uint8_t*)0x7fff001fed51 = 0xb6;
    *(uint64_t*)0x7fff001fed50 = v2880;

    // 0x1801a9625: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3599;

    // 0x1801a96d6: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = 0xb;
    *(uint8_t*)0x7fff001fed8e = 0xbe;
    *(uint8_t*)0x7fff001fed8d = 0xfb;
    *(uint8_t*)0x7fff001fed8c = 0x84;
    *(uint8_t*)0x7fff001fed8b = 0xeb;
    *(uint8_t*)0x7fff001fed8a = 0xcb;
    *(uint8_t*)0x7fff001fed89 = 0xa6;
    *(uint64_t*)0x7fff001fed88 = v3864;

    // 0x1801a96eb: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t218;
    *(uint8_t*)0x7fff001fedf6 = t219;
    *(uint8_t*)0x7fff001fedf5 = t220;
    *(uint8_t*)0x7fff001fedf4 = t221;
    *(uint8_t*)0x7fff001fedf3 = t222;
    *(uint8_t*)0x7fff001fedf2 = t223;
    *(uint8_t*)0x7fff001fedf1 = t224;
    *(uint64_t*)0x7fff001fedf0 = v3895;

    // 0x1801a9716: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t225;
    *(uint8_t*)0x7fff001fedfe = t226;
    *(uint8_t*)0x7fff001fedfd = t227;
    *(uint8_t*)0x7fff001fedfc = t228;
    *(uint8_t*)0x7fff001fedfb = t229;
    *(uint8_t*)0x7fff001fedfa = t230;
    *(uint8_t*)0x7fff001fedf9 = t231;
    *(uint64_t*)0x7fff001fedf8 = v3949;

    // 0x1801a97f4: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x43;
    *(uint8_t*)0x7fff001fed7e = 0xf0;
    *(uint8_t*)0x7fff001fed7d = 0xd4;
    *(uint8_t*)0x7fff001fed7c = 0x58;
    *(uint8_t*)0x7fff001fed7b = 0xa5;
    *(uint8_t*)0x7fff001fed7a = 0x94;
    *(uint8_t*)0x7fff001fed79 = 0x19;
    *(uint64_t*)0x7fff001fed78 = v4208;

    // 0x1801a984c: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xc311f86d2a224329;

    // 0x1801a9885: mov qword ptr [rcx + r8], rdx
    *(uint8_t*)0x18031fc6f = 0x0;
    *(uint8_t*)0x18031fc6e = 0x0;
    *(uint8_t*)0x18031fc6d = 0x0;
    *(uint8_t*)0x18031fc6c = 0x0;
    *(uint8_t*)0x18031fc6b = 0x0;
    *(uint8_t*)0x18031fc6a = 0x0;
    *(uint8_t*)0x18031fc69 = 0x0;
    *(uint64_t*)0x18031fc68 = v3731;

    // 0x1801a988c: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4384;

    // 0x1801a991c: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x12;

    // 0x1801a9929: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4568;

    // 0x1801a9983: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x7bfafab9bcf44c79;

    // 0x1801a99b6: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4735;

    // 0x1801a99c7: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0x92;
    *(uint8_t*)0x7fff001fed86 = 0x8d;
    *(uint8_t*)0x7fff001fed85 = 0xb0;
    *(uint8_t*)0x7fff001fed84 = 0x55;
    *(uint8_t*)0x7fff001fed83 = 0xba;
    *(uint8_t*)0x7fff001fed82 = 0xf3;
    *(uint8_t*)0x7fff001fed81 = 0x66;
    *(uint64_t*)0x7fff001fed80 = v4764;

    // 0x1801a9a82: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t232;
    *(uint8_t*)0x7fff001fedb6 = t233;
    *(uint8_t*)0x7fff001fedb5 = t234;
    *(uint8_t*)0x7fff001fedb4 = t235;
    *(uint8_t*)0x7fff001fedb3 = t236;
    *(uint8_t*)0x7fff001fedb2 = t237;
    *(uint8_t*)0x7fff001fedb1 = t238;
    *(uint64_t*)0x7fff001fedb0 = v4977;

    // 0x1801a9aa0: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t239;
    *(uint8_t*)0x7fff001fedbe = t240;
    *(uint8_t*)0x7fff001fedbd = t241;
    *(uint8_t*)0x7fff001fedbc = t242;
    *(uint8_t*)0x7fff001fedbb = t243;
    *(uint8_t*)0x7fff001fedba = t244;
    *(uint8_t*)0x7fff001fedb9 = t245;
    *(uint64_t*)0x7fff001fedb8 = v5017;

    // 0x1801a9ae3: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t246;
    *(uint8_t*)0x7fff001fedc6 = t247;
    *(uint8_t*)0x7fff001fedc5 = t248;
    *(uint8_t*)0x7fff001fedc4 = t249;
    *(uint8_t*)0x7fff001fedc3 = t250;
    *(uint8_t*)0x7fff001fedc2 = t251;
    *(uint8_t*)0x7fff001fedc1 = t252;
    *(uint64_t*)0x7fff001fedc0 = v5097;

    // 0x1801a9b00: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5138;

    // 0x1801a9b1c: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5175;

    // 0x1801a9b52: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4822;

    // 0x1801a9c39: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5512;

    // 0x1801a9c89: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xb6e682250d3cb07e;

    // 0x1801a9cad: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x1d;
    *(uint8_t*)0x7fff001fee16 = 0xaf;
    *(uint8_t*)0x7fff001fee15 = 0xee;
    *(uint8_t*)0x7fff001fee14 = 0xb5;
    *(uint8_t*)0x7fff001fee13 = 0xc9;
    *(uint8_t*)0x7fff001fee12 = 0x86;
    *(uint8_t*)0x7fff001fee11 = 0x24;
    *(uint64_t*)0x7fff001fee10 = v5632;

    // 0x1801a9d2b: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5693;

    // 0x1801a9d32: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = 0xcd;
    *(uint8_t*)0x7fff001fedf6 = 0xf9;
    *(uint8_t*)0x7fff001fedf5 = 0x2d;
    *(uint8_t*)0x7fff001fedf4 = 0x8;
    *(uint8_t*)0x7fff001fedf3 = 0xe8;
    *(uint8_t*)0x7fff001fedf2 = 0x3a;
    *(uint8_t*)0x7fff001fedf1 = 0x7c;
    *(uint64_t*)0x7fff001fedf0 = v5801;

    // 0x1801a9d8b: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5922;

    // 0x1801a9dfc: mov qword ptr [rcx], r15
    *(uint8_t*)0x7fff001fee47 = 0xcd;
    *(uint8_t*)0x7fff001fee46 = 0xf9;
    *(uint8_t*)0x7fff001fee45 = 0x2d;
    *(uint8_t*)0x7fff001fee44 = 0x8;
    *(uint8_t*)0x7fff001fee43 = 0xe8;
    *(uint8_t*)0x7fff001fee42 = 0x3a;
    *(uint8_t*)0x7fff001fee41 = 0x7c;
    *(uint64_t*)0x7fff001fee40 = v5801;

    // 0x1801a9dff: mov qword ptr [rcx + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t253;
    *(uint8_t*)0x7fff001fee7e = t254;
    *(uint8_t*)0x7fff001fee7d = t255;
    *(uint8_t*)0x7fff001fee7c = t256;
    *(uint8_t*)0x7fff001fee7b = t257;
    *(uint8_t*)0x7fff001fee7a = t258;
    *(uint8_t*)0x7fff001fee79 = t259;
    *(uint64_t*)0x7fff001fee78 = v5979;

    // 0x1801a9e0d: movzx r8d, r8b
    *(bytes<0>*)<sym> = t260;
    *(bytes<0>*)<sym> = t261;

    // 0x1801a9e22: mov qword ptr [rcx + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t262;
    *(uint8_t*)0x7fff001feebe = t263;
    *(uint8_t*)0x7fff001feebd = t264;
    *(uint8_t*)0x7fff001feebc = t265;
    *(uint8_t*)0x7fff001feebb = t266;
    *(uint8_t*)0x7fff001feeba = t267;
    *(uint8_t*)0x7fff001feeb9 = t268;
    *(uint64_t*)0x7fff001feeb8 = v6146;

    // 0x1801a9e7c: mov qword ptr [rcx + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v6293;

    // 0x1801a9f1b: mov qword ptr [rcx + 0xc8], rbx
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x60;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x4;
    *(uint64_t*)0x7fff001fef08 = v6498;

    // 0x1801a9f58: mov qword ptr [rcx + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6578;

    // 0x1801a9f98: mov qword ptr [rcx + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = 0xf8;
    *(uint8_t*)0x7fff001fefde = 0x39;
    *(uint8_t*)0x7fff001fefdd = 0xbf;
    *(uint8_t*)0x7fff001fefdc = 0xfe;
    *(uint8_t*)0x7fff001fefdb = 0x51;
    *(uint8_t*)0x7fff001fefda = 0x5c;
    *(uint8_t*)0x7fff001fefd9 = 0xac;
    *(uint64_t*)0x7fff001fefd8 = v6643;

    // 0x1803fb598: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xb5;
    *(uint64_t*)0x7fff001fee38 = 0x1803fb59d;

    // 0x1803fb5a5: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xb5;
    *(uint64_t*)0x7fff001feff8 = 0x1803fb5aa;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t269;
    *(uint8_t*)0x7fff001feff6 = t270;
    *(uint8_t*)0x7fff001feff5 = t271;
    *(uint8_t*)0x7fff001feff4 = t272;
    *(uint8_t*)0x7fff001feff3 = t273;
    *(uint8_t*)0x7fff001feff2 = t274;
    *(uint8_t*)0x7fff001feff1 = t275;
    *(uint64_t*)0x7fff001feff0 = v6930;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t276;
    *(uint8_t*)0x7fff001fefee = t277;
    *(uint8_t*)0x7fff001fefed = t278;
    *(uint8_t*)0x7fff001fefec = t279;
    *(uint8_t*)0x7fff001fefeb = t280;
    *(uint8_t*)0x7fff001fefea = t281;
    *(uint8_t*)0x7fff001fefe9 = t282;
    *(uint64_t*)0x7fff001fefe8 = v6888;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t283;
    *(uint8_t*)0x7fff001fefe6 = t284;
    *(uint8_t*)0x7fff001fefe5 = t285;
    *(uint8_t*)0x7fff001fefe4 = t286;
    *(uint8_t*)0x7fff001fefe3 = t287;
    *(uint8_t*)0x7fff001fefe2 = t288;
    *(uint8_t*)0x7fff001fefe1 = t289;
    *(uint64_t*)0x7fff001fefe0 = v6922;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v6916;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t290;
```
