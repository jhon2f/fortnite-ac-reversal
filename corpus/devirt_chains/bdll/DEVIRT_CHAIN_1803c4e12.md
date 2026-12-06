# Devirtualized pseudocode — chain bdll_1803c4e12

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c4e12` |
| seed | `0xa55ca985576d99d8` |
| insns_emulated | `772` |
| expected_insns | `680` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 687 |
| raw mem_writes | 944 |
| stmts after lifting | 1631 |
| constant-only writes before fold | 1039 |
| constant-only writes after fold  | 1039 |
| byte-stores coalesced | 89 |
| stmts killed by DCE | 481 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.03 |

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
    t1 = (v2841 - v2833)
    t2 = (v3136 - v2957)
    t3 = (v3532 - v3013)
    t4 = (v3534 - v3550)
    t5 = (v3565 + v3557)
    t6 = (v3550 + v3013)
    t7 = (v3579 + v3575)
    t8 = (v3685 ^ v3681)
    t9 = (v3687 * v3681)
   t10 = (v3698 >> 0x3c)
   t11 = (v3707 >> 0x20)
   t12 = (v3709 >> (zext<64>(extract<7:0>(v3700)) & 0x3f))
   t13 = (v3716 ^ v3694)
   t14 = (v3733 * v3681)
   t15 = (v3746 ^ v3744)
   t16 = (v3750 * v3744)
   t17 = (v3761 >> 0x3c)
   t18 = (v3770 >> 0x20)
   t19 = (v3772 >> (zext<64>(extract<7:0>(v3763)) & 0x3f))
   t20 = (v3779 ^ v3757)
   t21 = (v3786 * v3744)
   t22 = (v3740 ^ v3793)
   t23 = (v3683 ^ v3804)
   t24 = (v3806 * v3804)
   t25 = (v3817 >> 0x3c)
   t26 = (v3826 >> 0x20)
   t27 = (v3828 >> (zext<64>(extract<7:0>(v3819)) & 0x3f))
   t28 = (v3842 + v3797)
   t29 = (v3835 ^ v3813)
   t30 = (v3852 * v3804)
   t31 = (v3859 ^ v3793)
   t32 = (v3872 ^ v3870)
   t33 = (v3874 * v3870)
   t34 = (v3885 >> 0x3c)
   t35 = (v3894 >> 0x20)
   t36 = (v3896 >> (zext<64>(extract<7:0>(v3887)) & 0x3f))
   t37 = (v3910 ^ v3863)
   t38 = (v3903 ^ v3881)
   t39 = (v3919 * v3870)
   t40 = (v3926 ^ v3793)
   t41 = (v3937 ^ v3930)
   t42 = (v3939 | v3912)
   t43 = concat(0x0, ((v3962 == 1) ? 0x1 : 0x0))
   t44 = (v3968 ^ v3966)
   t45 = (v3970 * v3966)
   t46 = (v3981 >> 0x3c)
   t47 = (v3990 >> 0x20)
   t48 = (v3992 >> (zext<64>(extract<7:0>(v3983)) & 0x3f))
   t49 = (v3999 ^ v3977)
   t50 = (v4006 * v3966)
   t51 = (v4013 ^ v3793)
   t52 = concat(0x0, ((v4039 == 1) ? 0x1 : 0x0))
   t53 = zext<?>(v4060)
   t54 = (v4061 * v3844)
   t55 = (v4303 - v4068)
   t56 = (v4313 + v4068)
   t57 = (v4505 - v4512)
   t58 = (v4528 + v4520)
   t59 = (v4746 - v4542)
   t60 = (v4939 - v4542)
   t61 = (v4946 - v4769)
   t62 = (v5002 + v4954)
   t63 = (v5189 + v4542)
   t64 = (v5199 - v5191)
   t65 = (v5373 - v4542)
   t66 = (v5375 - v4769)
   t67 = (v5391 - v5209)
   t68 = (v5407 + v5399)
   t69 = (v5191 + v2792)
   t70 = (v5417 + v5209)
   t71 = (v5433 + v5425)
   t72 = (v5457 - v5455)
   t73 = (v5484 - v5455)
   t74 = (v5480 + v5455)
   t75 = (v5486 - v5480)
   t76 = (v5533 + v5494)
   t77 = (v5545 - v5547)
   t78 = (v5585 + v5547)
   t79 = (v5599 - v5597)
   t80 = -(v5597)
   t81 = (v5597 + v5609)
   t82 = (v5613 - v5609)
   t83 = (v5637 + v5621)
   t84 = (v5651 - v5649)
   t85 = (v5665 - v5649)
   t86 = (v5667 - v5661)
   t87 = (v5683 + v5661)
   t88 = (v5687 + v5649)
   t89 = concat(extract<63:8>(v5589), 0x1)
   t90 = concat(extract<63:8>(v5589), 0x0)
   t91 = (v6040 + v5447)
   t92 = (v6202 * v6200)
   t93 = (v6208 >> 0x20)
   t94 = (v6217 >> 0x3c)
   t95 = (v6210 >> (zext<64>(extract<7:0>(v6219)) & 0x3f))
   t96 = (v6226 ^ v6204)
   t97 = (v6233 * v6200)
   t98 = (v6240 ^ v6198)
   t99 = (v6251 * v6244)
  t100 = (v6257 ^ v6253)
  t101 = (v6244 * v6274)
  t102 = (v6280 ^ v6276)
  t103 = (v6299 * v6196)
  t104 = extract<127:64>((zext<?>(v6299) * zext<?>(v6196)))
  t105 = extract<63:0>(bvudiv(concat(v6302, v6301), zext<?>(v6088)))
  t106 = extract<63:0>(bvurem(concat(v6302, v6301), zext<?>(v6088)))
  t107 = extract<63:56>(v2059)
  t108 = extract<55:48>(v2059)
  t109 = extract<47:40>(v2059)
  t110 = extract<39:32>(v2059)
  t111 = extract<31:24>(v2059)
  t112 = extract<23:16>(v2059)
  t113 = extract<15:8>(v2059)
  t114 = extract<63:56>(v2050)
  t115 = extract<55:48>(v2050)
  t116 = extract<47:40>(v2050)
  t117 = extract<39:32>(v2050)
  t118 = extract<31:24>(v2050)
  t119 = extract<23:16>(v2050)
  t120 = extract<15:8>(v2050)
  t121 = extract<63:56>(v2056)
  t122 = extract<55:48>(v2056)
  t123 = extract<47:40>(v2056)
  t124 = extract<39:32>(v2056)
  t125 = extract<31:24>(v2056)
  t126 = extract<23:16>(v2056)
  t127 = extract<15:8>(v2056)
  t128 = extract<63:56>(v2048)
  t129 = extract<55:48>(v2048)
  t130 = extract<47:40>(v2048)
  t131 = extract<39:32>(v2048)
  t132 = extract<31:24>(v2048)
  t133 = extract<23:16>(v2048)
  t134 = extract<15:8>(v2048)
  t135 = extract<63:56>(v2049)
  t136 = extract<55:48>(v2049)
  t137 = extract<47:40>(v2049)
  t138 = extract<39:32>(v2049)
  t139 = extract<31:24>(v2049)
  t140 = extract<23:16>(v2049)
  t141 = extract<15:8>(v2049)
  t142 = extract<63:56>(v2055)
  t143 = extract<55:48>(v2055)
  t144 = extract<47:40>(v2055)
  t145 = extract<39:32>(v2055)
  t146 = extract<31:24>(v2055)
  t147 = extract<23:16>(v2055)
  t148 = extract<15:8>(v2055)
  t149 = extract<63:56>(v2054)
  t150 = extract<55:48>(v2054)
  t151 = extract<47:40>(v2054)
  t152 = extract<39:32>(v2054)
  t153 = extract<31:24>(v2054)
  t154 = extract<23:16>(v2054)
  t155 = extract<15:8>(v2054)
  t156 = extract<63:56>(v2051)
  t157 = extract<55:48>(v2051)
  t158 = extract<47:40>(v2051)
  t159 = extract<39:32>(v2051)
  t160 = extract<31:24>(v2051)
  t161 = extract<23:16>(v2051)
  t162 = extract<15:8>(v2051)
  t163 = extract<63:56>(v2247)
  t164 = extract<55:48>(v2247)
  t165 = extract<47:40>(v2247)
  t166 = extract<39:32>(v2247)
  t167 = extract<31:24>(v2247)
  t168 = extract<23:16>(v2247)
  t169 = extract<15:8>(v2247)
  t170 = extract<63:56>(v2058)
  t171 = extract<55:48>(v2058)
  t172 = extract<47:40>(v2058)
  t173 = extract<39:32>(v2058)
  t174 = extract<31:24>(v2058)
  t175 = extract<23:16>(v2058)
  t176 = extract<15:8>(v2058)
  t177 = extract<63:56>(v2053)
  t178 = extract<55:48>(v2053)
  t179 = extract<47:40>(v2053)
  t180 = extract<39:32>(v2053)
  t181 = extract<31:24>(v2053)
  t182 = extract<23:16>(v2053)
  t183 = extract<15:8>(v2053)
  t184 = extract<63:56>(v2057)
  t185 = extract<55:48>(v2057)
  t186 = extract<47:40>(v2057)
  t187 = extract<39:32>(v2057)
  t188 = extract<31:24>(v2057)
  t189 = extract<23:16>(v2057)
  t190 = extract<15:8>(v2057)
  t191 = extract<63:56>(v2805)
  t192 = extract<55:48>(v2805)
  t193 = extract<47:40>(v2805)
  t194 = extract<39:32>(v2805)
  t195 = extract<31:24>(v2805)
  t196 = extract<23:16>(v2805)
  t197 = extract<15:8>(v2805)
  t198 = extract<63:56>(v2820)
  t199 = extract<55:48>(v2820)
  t200 = extract<47:40>(v2820)
  t201 = extract<39:32>(v2820)
  t202 = extract<31:24>(v2820)
  t203 = extract<23:16>(v2820)
  t204 = extract<15:8>(v2820)
  t205 = extract<63:56>(v2944)
  t206 = extract<55:48>(v2944)
  t207 = extract<47:40>(v2944)
  t208 = extract<39:32>(v2944)
  t209 = extract<31:24>(v2944)
  t210 = extract<23:16>(v2944)
  t211 = extract<15:8>(v2944)
  t212 = extract<63:56>(v2959)
  t213 = extract<55:48>(v2959)
  t214 = extract<47:40>(v2959)
  t215 = extract<39:32>(v2959)
  t216 = extract<31:24>(v2959)
  t217 = extract<23:16>(v2959)
  t218 = extract<15:8>(v2959)
  t219 = extract<63:56>(v2972)
  t220 = extract<55:48>(v2972)
  t221 = extract<47:40>(v2972)
  t222 = extract<39:32>(v2972)
  t223 = extract<31:24>(v2972)
  t224 = extract<23:16>(v2972)
  t225 = extract<15:8>(v2972)
  t226 = extract<63:56>(v2998)
  t227 = extract<55:48>(v2998)
  t228 = extract<47:40>(v2998)
  t229 = extract<39:32>(v2998)
  t230 = extract<31:24>(v2998)
  t231 = extract<23:16>(v2998)
  t232 = extract<15:8>(v2998)
  t233 = (v4017 - v4024)
  t234 = (extract<31:0>(v4058) & extract<31:0>(v3964))
  t235 = extract<63:56>(v5447)
  t236 = extract<55:48>(v5447)
  t237 = extract<47:40>(v5447)
  t238 = extract<39:32>(v5447)
  t239 = extract<31:24>(v5447)
  t240 = extract<23:16>(v5447)
  t241 = extract<15:8>(v5447)
  t242 = extract<63:56>(v5537)
  t243 = extract<55:48>(v5537)
  t244 = extract<47:40>(v5537)
  t245 = extract<39:32>(v5537)
  t246 = extract<31:24>(v5537)
  t247 = extract<23:16>(v5537)
  t248 = extract<15:8>(v5537)
  t249 = extract<63:56>(v5589)
  t250 = extract<55:48>(v5589)
  t251 = extract<47:40>(v5589)
  t252 = extract<39:32>(v5589)
  t253 = extract<31:24>(v5589)
  t254 = extract<23:16>(v5589)
  t255 = extract<15:8>(v5589)
  t256 = extract<63:56>(v5641)
  t257 = extract<55:48>(v5641)
  t258 = extract<47:40>(v5641)
  t259 = extract<39:32>(v5641)
  t260 = extract<31:24>(v5641)
  t261 = extract<23:16>(v5641)
  t262 = extract<15:8>(v5641)
  t263 = extract<63:56>(v5695)
  t264 = extract<55:48>(v5695)
  t265 = extract<47:40>(v5695)
  t266 = extract<39:32>(v5695)
  t267 = extract<31:24>(v5695)
  t268 = extract<23:16>(v5695)
  t269 = extract<15:8>(v5695)
  t270 = extract<63:56>(v6124)
  t271 = extract<55:48>(v6124)
  t272 = extract<47:40>(v6124)
  t273 = extract<39:32>(v6124)
  t274 = extract<31:24>(v6124)
  t275 = extract<23:16>(v6124)
  t276 = extract<15:8>(v6124)
  t277 = extract<63:56>(v6082)
  t278 = extract<55:48>(v6082)
  t279 = extract<47:40>(v6082)
  t280 = extract<39:32>(v6082)
  t281 = extract<31:24>(v6082)
  t282 = extract<23:16>(v6082)
  t283 = extract<15:8>(v6082)
  t284 = extract<63:56>(v6116)
  t285 = extract<55:48>(v6116)
  t286 = extract<47:40>(v6116)
  t287 = extract<39:32>(v6116)
  t288 = extract<31:24>(v6116)
  t289 = extract<23:16>(v6116)
  t290 = extract<15:8>(v6116)
  t291 = (v6110 & v6259)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1814f8f56: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1809e05e6: mov rbp, rsp
    rbp = v2770;

    // 0x1809e05f0: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1809e05f8: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1809e0604: mov r11, qword ptr [r12 + 0x50]
    r11 = v2234;

    // 0x1809e0609: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x1809e0612: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2247;

    // 0x1809e061a: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1809e0622: mov rdx, r12
    rdx = v2673;

    // 0x1809e062c: mov r9, rax
    r9 = v2839;

    // 0x1809e062f: mov r12, rax
    r12 = v2839;

    // 0x1809e0632: sub r9, r8
    r9 = t1;

    // 0x1809e065a: mov r15, rdi
    r15 = v2889;

    // 0x1809e0679: imul r9, rcx
    r9 = v2845;

    // 0x1809e0684: mov rax, qword ptr [rdx + 0x80]
    rax = v2049;

    // 0x1809e0692: mov rdi, qword ptr [rdx + 0xa0]
    rdi = v2055;

    // 0x1809e0699: mov rax, qword ptr [rdx + 0xb8]
    rax = v2054;

    // 0x1809e06a7: mov rax, qword ptr [rdx + 0xc8]
    rax = v2051;

    // 0x1809e06c3: mov rax, qword ptr [rdx + 0x138]
    rax = v2053;

    // 0x1809e06d1: mov rsi, qword ptr [rdx + 0x170]
    rsi = v2411;

    // 0x1809e06d8: mov rdx, qword ptr [rdx + 0x178]
    rdx = v2057;

    // 0x1809e0704: or r8, r10
    r8 = v3021;

    // 0x1809e0724: mov r9, r12
    r9 = v2843;

    // 0x1809e072a: imul r9, rcx
    r9 = v3094;

    // 0x1809e074c: mov r8, r12
    r8 = v2843;

    // 0x1809e074f: sub r8, rdi
    r8 = t2;

    // 0x1809e0752: imul r8, rcx
    r8 = v3138;

    // 0x1809e0771: mov r8, r12
    r8 = v2843;

    // 0x1809e0784: imul r9, rcx
    r9 = v3201;

    // 0x1809e07ba: mov rdi, r11
    rdi = v2818;

    // 0x1809e07dd: imul r9, r15
    r9 = v3293;

    // 0x1809e07ee: mov r15, r14
    r15 = v2835;

    // 0x1809e0804: imul r10, rbx
    r10 = v3334;

    // 0x1809e0821: mov r14, rax
    r14 = v3373;

    // 0x1809e087c: imul r9, r14
    r9 = v3412;

    // 0x1809e0880: mov r13, r14
    r13 = v3375;

    // 0x1809e0887: mov rsi, rax
    rsi = v3439;

    // 0x1809e088e: imul rsi, rbx
    rsi = v3496;

    // 0x1809e0899: mov r9, r12
    r9 = v2843;

    // 0x1809e089c: sub r9, rdx
    r9 = t3;

    // 0x1809e089f: mov rsi, rcx
    rsi = v2927;

    // 0x1809e08a2: imul rsi, r9
    rsi = v3534;

    // 0x1809e08b3: sub r9, r8
    r9 = t4;

    // 0x1809e08c0: add r10, r9
    r10 = t5;

    // 0x1809e08c3: imul r10, rcx
    r10 = v3567;

    // 0x1809e08c7: add r8, rdx
    r8 = t6;

    // 0x1809e08ca: add r8, r10
    r8 = t7;

    // 0x1809e08fe: imul r9, rbx
    r9 = v3625;

    // 0x1809e0916: mov rax, qword ptr [rbp - 0x30]
    rax = v2820;

    // 0x1809e091a: mov r14, rax
    r14 = v3683;

    // 0x1809e091d: xor r14, rdi
    r14 = t8;

    // 0x1809e0920: imul r14, rdi
    r14 = t9;

    // 0x1809e0924: mov rcx, r14
    rcx = v3694;

    // 0x1809e0927: shr rcx, 0x3c
    rcx = t10;

    // 0x1809e092b: mov r10, r14
    r10 = v3694;

    // 0x1809e092e: shr r10, 0x20
    r10 = t11;

    // 0x1809e0932: shr r10, cl
    r10 = t12;

    // 0x1809e0942: xor r10, r14
    r10 = t13;

    // 0x1809e0945: imul r10, rdi
    r10 = t14;

    // 0x1809e0953: mov r14, rax
    r14 = v3683;

    // 0x1809e0956: mov rbx, rax
    rbx = v3683;

    // 0x1809e0959: xor r14, r11
    r14 = t15;

    // 0x1809e095c: imul r14, r11
    r14 = t16;

    // 0x1809e0960: mov rcx, r14
    rcx = v3757;

    // 0x1809e0963: shr rcx, 0x3c
    rcx = t17;

    // 0x1809e0967: mov rdi, r14
    rdi = v3757;

    // 0x1809e096a: shr rdi, 0x20
    rdi = t18;

    // 0x1809e096e: shr rdi, cl
    rdi = t19;

    // 0x1809e0971: xor rdi, r14
    rdi = t20;

    // 0x1809e0974: imul rdi, r11
    rdi = t21;

    // 0x1809e0978: xor r10, rdi
    r10 = t22;

    // 0x1809e0985: xor rax, r15
    rax = t23;

    // 0x1809e0988: imul rax, r15
    rax = t24;

    // 0x1809e098c: mov rcx, rax
    rcx = v3813;

    // 0x1809e098f: shr rcx, 0x3c
    rcx = t25;

    // 0x1809e0993: mov r14, rax
    r14 = v3813;

    // 0x1809e0996: shr r14, 0x20
    r14 = t26;

    // 0x1809e099a: shr r14, cl
    r14 = t27;

    // 0x1809e09a7: add r11, r10
    r11 = t28;

    // 0x1809e09aa: xor r14, rax
    r14 = t29;

    // 0x1809e09ad: imul r14, r15
    r14 = t30;

    // 0x1809e09b1: xor r14, rdi
    r14 = t31;

    // 0x1809e09be: mov r10, rbx
    r10 = v3748;

    // 0x1809e09c1: xor r10, rax
    r10 = t32;

    // 0x1809e09c4: imul r10, rax
    r10 = t33;

    // 0x1809e09c8: mov rcx, r10
    rcx = v3881;

    // 0x1809e09cb: shr rcx, 0x3c
    rcx = t34;

    // 0x1809e09cf: mov r15, r10
    r15 = v3881;

    // 0x1809e09d2: shr r15, 0x20
    r15 = t35;

    // 0x1809e09d6: shr r15, cl
    r15 = t36;

    // 0x1809e09e3: xor rcx, r14
    rcx = t37;

    // 0x1809e09e6: xor r15, r10
    r15 = t38;

    // 0x1809e09e9: imul r15, rax
    r15 = t39;

    // 0x1809e09ed: xor r15, rdi
    r15 = t40;

    // 0x1809e09fa: xor rax, r15
    rax = t41;

    // 0x1809e09fd: imul r12, r13
    r12 = v3725;

    // 0x1809e0a04: or rax, rcx
    rax = t42;

    // 0x1809e0a07: sete r14b
    r14 = t43;

    // 0x1809e0a15: mov r10, rbx
    r10 = v3748;

    // 0x1809e0a18: xor r10, rax
    r10 = t44;

    // 0x1809e0a1b: imul r10, rax
    r10 = t45;

    // 0x1809e0a1f: mov rcx, r10
    rcx = v3977;

    // 0x1809e0a22: shr rcx, 0x3c
    rcx = t46;

    // 0x1809e0a26: mov r15, r10
    r15 = v3977;

    // 0x1809e0a29: shr r15, 0x20
    r15 = t47;

    // 0x1809e0a2d: shr r15, cl
    r15 = t48;

    // 0x1809e0a30: xor r15, r10
    r15 = t49;

    // 0x1809e0a33: imul r15, rax
    r15 = t50;

    // 0x1809e0a37: xor r15, rdi
    r15 = t51;

    // 0x1809e0a4a: mov rax, qword ptr [rsi + rdx]
    rax = v3232;

    // 0x1809e0a5c: mov r9, qword ptr [rax + r8]
    r9 = v3232;

    // 0x1809e0a60: sete r10b
    r10 = t52;

    // 0x1809e0a64: and r10d, r14d
    r10 = t53;

    // 0x1809e0a67: imul r10, r11
    r10 = t54;

    // 0x1809e0a75: mov rax, r9
    rax = v4056;

    // 0x1809e0a7f: mov rcx, rax
    rcx = v4083;

    // 0x1809e0a86: mov rsi, rax
    rsi = v4083;

    // 0x1809e0a9d: mov r8, r9
    r8 = v4056;

    // 0x1809e0aa7: mov rcx, r8
    rcx = v4130;

    // 0x1809e0aae: mov rdx, r8
    rdx = v4130;

    // 0x1809e0ad0: mov rdi, r9
    rdi = v4056;

    // 0x1809e0ada: mov rcx, rdi
    rcx = v4192;

    // 0x1809e0ae1: mov r8, rdi
    r8 = v4192;

    // 0x1809e0b17: mov r11, qword ptr [rbp - 0x40]
    r11 = v3314;

    // 0x1809e0b1e: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2889;

    // 0x1809e0b32: sub rsi, r10
    rsi = t55;

    // 0x1809e0b35: imul rsi, rax
    rsi = v4305;

    // 0x1809e0b39: mov rax, rcx
    rax = v4223;

    // 0x1809e0b4c: mov r8, r9
    r8 = v4056;

    // 0x1809e0b5a: mov rcx, r8
    rcx = v4350;

    // 0x1809e0b61: mov r14, r8
    r14 = v4350;

    // 0x1809e0b6b: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3654;

    // 0x1809e0b7a: mov rdi, rbx
    rdi = v4283;

    // 0x1809e0ba2: mov rbx, rcx
    rbx = v4436;

    // 0x1809e0bba: mov rcx, r9
    rcx = v4465;

    // 0x1809e0bc1: mov r8, r9
    r8 = v4465;

    // 0x1809e0bd5: add rsi, r10
    rsi = t56;

    // 0x1809e0bd8: sub r8, rsi
    r8 = t57;

    // 0x1809e0be5: add r14, r8
    r14 = t58;

    // 0x1809e0bec: add r14, rsi
    r14 = v4512;

    // 0x1809e0bf9: mov rdi, r15
    rdi = v4381;

    // 0x1809e0bfc: xor rdi, rsi
    rdi = v4550;

    // 0x1809e0c03: mov rcx, rdi
    rcx = v4561;

    // 0x1809e0c0a: mov rdx, rdi
    rdx = v4561;

    // 0x1809e0c1e: mov r10, r15
    r10 = v4381;

    // 0x1809e0c21: xor r10, r8
    r10 = v4590;

    // 0x1809e0c28: mov rcx, r10
    rcx = v4601;

    // 0x1809e0c2f: mov rax, r10
    rax = v4601;

    // 0x1809e0c61: mov rdi, r15
    rdi = v4381;

    // 0x1809e0c64: xor rdi, rdx
    rdi = v4668;

    // 0x1809e0c6b: mov rcx, rdi
    rcx = v4679;

    // 0x1809e0c72: mov r8, rdi
    r8 = v4679;

    // 0x1809e0c96: mov r9, qword ptr [rbp - 0x18]
    r9 = v2870;

    // 0x1809e0ca7: sub r12, r14
    r12 = t59;

    // 0x1809e0cb1: imul r12, rdx
    r12 = v4748;

    // 0x1809e0cc6: mov rdi, r15
    rdi = v4381;

    // 0x1809e0cc9: xor rdi, rdx
    rdi = v4782;

    // 0x1809e0cd0: mov rcx, rdi
    rcx = v4793;

    // 0x1809e0cd7: mov r8, rdi
    r8 = v4793;

    // 0x1809e0d00: mov r9, rdx
    r9 = v4864;

    // 0x1809e0d0d: mov r8, r15
    r8 = v4381;

    // 0x1809e0d10: xor r8, rdi
    r8 = v4868;

    // 0x1809e0d17: mov rcx, r8
    rcx = v4879;

    // 0x1809e0d1e: mov rdx, r8
    rdx = v4879;

    // 0x1809e0d3d: sub rdx, r14
    rdx = t60;

    // 0x1809e0d40: sub rdx, r12
    rdx = t61;

    // 0x1809e0d4d: mov rdi, r15
    rdi = v4381;

    // 0x1809e0d50: xor rdi, rsi
    rdi = v4962;

    // 0x1809e0d57: mov rcx, rdi
    rcx = v4973;

    // 0x1809e0d5e: mov rax, rdi
    rax = v4973;

    // 0x1809e0d72: add rbx, rdx
    rbx = t62;

    // 0x1809e0d86: mov rsi, r15
    rsi = v4381;

    // 0x1809e0d89: xor rsi, rdx
    rsi = v5023;

    // 0x1809e0d90: mov rcx, rsi
    rcx = v5034;

    // 0x1809e0d97: mov rdi, rsi
    rdi = v5034;

    // 0x1809e0dc2: mov rdi, r15
    rdi = v4381;

    // 0x1809e0dc5: xor rdi, rdx
    rdi = v5090;

    // 0x1809e0dcc: mov rcx, rdi
    rcx = v5101;

    // 0x1809e0dd3: mov r10, rdi
    r10 = v5101;

    // 0x1809e0df8: mov rdx, r11
    rdx = v4279;

    // 0x1809e0dfe: mov r8, qword ptr [rbp - 0x58]
    r8 = v3375;

    // 0x1809e0e0d: lea rdx, [r12 + rbx]
    rdx = v4769;

    // 0x1809e0e11: add rdx, r14
    rdx = t63;

    // 0x1809e0e1e: sub rdi, rdx
    rdi = t64;

    // 0x1809e0e21: imul rdi, r9
    rdi = v5201;

    // 0x1809e0e36: mov r11, r15
    r11 = v4381;

    // 0x1809e0e39: xor r11, r10
    r11 = v5222;

    // 0x1809e0e40: mov rcx, r11
    rcx = v5233;

    // 0x1809e0e47: mov r9, r11
    r9 = v5233;

    // 0x1809e0e83: mov r11, r15
    r11 = v4381;

    // 0x1809e0e86: xor r11, r9
    r11 = v5315;

    // 0x1809e0e8d: mov rcx, r11
    rcx = v5326;

    // 0x1809e0e94: mov rsi, r11
    rsi = v5326;

    // 0x1809e0ea8: mov rax, rsi
    rax = v5366;

    // 0x1809e0eab: sub rax, r14
    rax = t65;

    // 0x1809e0eae: sub rax, r12
    rax = t66;

    // 0x1809e0eb1: sub rax, rbx
    rax = v5383;

    // 0x1809e0eb4: sub rax, rdi
    rax = t67;

    // 0x1809e0ec1: add r8, rax
    r8 = t68;

    // 0x1809e0ec4: add rdx, qword ptr [rbp - 0x38]
    rdx = t69;

    // 0x1809e0ec8: add rdx, rdi
    rdx = t70;

    // 0x1809e0ed5: add r13, rdx
    r13 = t71;

    // 0x1809e0edc: add r13, r8
    r13 = v5435;

    // 0x1809e0edf: mov rax, qword ptr [rbp - 0xa8]
    rax = v2805;

    // 0x1809e0ee6: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4056;

    // 0x1809e0eea: sub rdx, rax
    rdx = t72;

    // 0x1809e0eed: mov r12, qword ptr [rbp - 0x20]
    r12 = v4436;

    // 0x1809e0ef1: mov rdi, r12
    rdi = v5467;

    // 0x1809e0ef4: mov rbx, qword ptr [rbp - 0x28]
    rbx = v4285;

    // 0x1809e0ef8: or rdi, rbx
    rdi = v5471;

    // 0x1809e0efb: imul rdx, rdi
    rdx = v5459;

    // 0x1809e0eff: mov r11, qword ptr [rbp - 0x98]
    r11 = v2959;

    // 0x1809e0f06: sub r11, rax
    r11 = t73;

    // 0x1809e0f09: lea r8, [rdx + rax]
    r8 = t74;

    // 0x1809e0f0d: sub r11, rdx
    r11 = t75;

    // 0x1809e0f10: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5176;

    // 0x1809e0f14: mov r9, qword ptr [rbp - 0x48]
    r9 = v4756;

    // 0x1809e0f18: or rdx, r9
    rdx = v5504;

    // 0x1809e0f1b: mov rcx, rdx
    rcx = v5508;

    // 0x1809e0f1e: mov rax, qword ptr [rbp - 0x10]
    rax = v4910;

    // 0x1809e0f22: or rcx, rax
    rcx = v5515;

    // 0x1809e0f25: or rcx, r10
    rcx = v5519;

    // 0x1809e0f28: imul r11, rcx
    r11 = v5496;

    // 0x1809e0f2c: add r11, r8
    r11 = t76;

    // 0x1809e0f2f: mov r8, qword ptr [rbp - 0xa0]
    r8 = v2998;

    // 0x1809e0f36: mov r14, qword ptr [rbp - 0x30]
    r14 = v2820;

    // 0x1809e0f3a: sub r8, r14
    r8 = t77;

    // 0x1809e0f40: or rdx, r12
    rdx = v5557;

    // 0x1809e0f43: or rdx, rax
    rdx = v5564;

    // 0x1809e0f46: or rdx, r10
    rdx = v5571;

    // 0x1809e0f49: imul rdx, r8
    rdx = v5549;

    // 0x1809e0f4d: add rdx, r14
    rdx = t78;

    // 0x1809e0f50: mov r8, qword ptr [rbp - 0xb0]
    r8 = v2944;

    // 0x1809e0f57: mov r14, qword ptr [rbp - 0x90]
    r14 = v3232;

    // 0x1809e0f5e: sub r14, r8
    r14 = t79;

    // 0x1809e0f61: imul r14, rdi
    r14 = v5601;

    // 0x1809e0f65: sub r15, r8
    r15 = t80;

    // 0x1809e0f68: add r8, r14
    r8 = t81;

    // 0x1809e0f6b: sub r15, r14
    r15 = t82;

    // 0x1809e0f6e: imul r15, rcx
    r15 = v5629;

    // 0x1809e0f72: add r15, r8
    r15 = t83;

    // 0x1809e0f75: mov r14, qword ptr [rbp - 0xb8]
    r14 = v2972;

    // 0x1809e0f7c: mov rbx, qword ptr [rbp - 0x78]
    rbx = v4041;

    // 0x1809e0f80: sub rbx, r14
    rbx = t84;

    // 0x1809e0f83: imul rbx, rdi
    rbx = v5653;

    // 0x1809e0f87: mov r8, qword ptr [rbp - 0xc0]
    r8 = v2985;

    // 0x1809e0f8e: sub r8, r14
    r8 = t85;

    // 0x1809e0f91: sub r8, rbx
    r8 = t86;

    // 0x1809e0f94: imul r8, rcx
    r8 = v5675;

    // 0x1809e0f98: add r8, rbx
    r8 = t87;

    // 0x1809e0f9b: add r8, r14
    r8 = t88;

    // 0x1809e0f9e: mov rbx, qword ptr [rbp - 0x60]
    rbx = v4412;

    // 0x1809e0fb6: mov r12, qword ptr [rbp - 0xd0]
    r12 = v2837;

    // 0x1809e0fdb: setne dl
    rdx = t89;

    // 0x1809e0fde: or dl, dil
    rdx = t89;

    // 0x1809e0fe1: and dl, al
    rdx = t90;

    // 0x1809e0fe6: or rdx, rcx
    rdx = v5526;

    // 0x1809e0fe9: imul rdx, qword ptr [rbp - 0x88]
    rdx = v3439;

    // 0x1809e1020: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4285;

    // 0x1809e1024: imul rax, rdx
    rax = v5866;

    // 0x1809e1039: imul rcx, rdx
    rcx = v5876;

    // 0x1809e104f: sub rcx, rdx
    rcx = v5884;

    // 0x1809e105f: imul rsi, r9
    rsi = v5912;

    // 0x1809e1078: sub rcx, rdi
    rcx = v5924;

    // 0x1809e1088: imul r8, qword ptr [rbp - 0x18]
    r8 = v5956;

    // 0x1809e10a8: add rax, rdx
    rax = v5990;

    // 0x1809e10ae: add rax, rdi
    rax = v6006;

    // 0x1809e10b4: add rax, r9
    rax = v6022;

    // 0x1809e10c4: add rdx, r13
    rdx = t91;

    // 0x1809e10ce: pop rbp
    rbp = v2057;

    // 0x1803d0521: mov rsp, r12
    rsp = v5732;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5537;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5589;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5641;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v5695;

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
    rax = v5818;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v6098;

    // 0x18014a178: mov rax, rcx
    rax = v6096;

    // 0x18014a185: mov rsi, rcx
    rsi = v6096;

    // 0x18014a188: imul rsi, r11
    rsi = t92;

    // 0x18014a18c: mov rdx, rsi
    rdx = v6204;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t93;

    // 0x18014a193: mov rcx, rsi
    rcx = v6204;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t94;

    // 0x18014a19a: shr rdx, cl
    rdx = t95;

    // 0x18014a19d: xor rdx, rsi
    rdx = t96;

    // 0x18014a1a0: imul rdx, r11
    rdx = t97;

    // 0x18014a1a4: xor rdx, rax
    rdx = t98;

    // 0x18014a1b1: imul rax, rdx
    rax = t99;

    // 0x18014a1bf: xor rcx, rax
    rcx = t100;

    // 0x18014a1d1: imul rdx, rax
    rdx = t101;

    // 0x18014a1df: xor rsi, rdx
    rsi = t102;

    // 0x18014a1e2: mov r11, rcx
    r11 = v6259;

    // 0x18014a1ea: mov rax, r11
    rax = v6289;

    // 0x18014a1ed: mul r10
    rax = t103;
    rdx = t104;

    // 0x18014a1f0: div r8
    rax = t105;
    rdx = t106;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t107;
    *(uint8_t*)0x7fff001fee4e = t108;
    *(uint8_t*)0x7fff001fee4d = t109;
    *(uint8_t*)0x7fff001fee4c = t110;
    *(uint8_t*)0x7fff001fee4b = t111;
    *(uint8_t*)0x7fff001fee4a = t112;
    *(uint8_t*)0x7fff001fee49 = t113;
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
    *(uint8_t*)0x7fff001fee7f = t114;
    *(uint8_t*)0x7fff001fee7e = t115;
    *(uint8_t*)0x7fff001fee7d = t116;
    *(uint8_t*)0x7fff001fee7c = t117;
    *(uint8_t*)0x7fff001fee7b = t118;
    *(uint8_t*)0x7fff001fee7a = t119;
    *(uint8_t*)0x7fff001fee79 = t120;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t121;
    *(uint8_t*)0x7fff001fee26 = t122;
    *(uint8_t*)0x7fff001fee25 = t123;
    *(uint8_t*)0x7fff001fee24 = t124;
    *(uint8_t*)0x7fff001fee23 = t125;
    *(uint8_t*)0x7fff001fee22 = t126;
    *(uint8_t*)0x7fff001fee21 = t127;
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
    *(uint8_t*)0x7fff001feebf = t128;
    *(uint8_t*)0x7fff001feebe = t129;
    *(uint8_t*)0x7fff001feebd = t130;
    *(uint8_t*)0x7fff001feebc = t131;
    *(uint8_t*)0x7fff001feebb = t132;
    *(uint8_t*)0x7fff001feeba = t133;
    *(uint8_t*)0x7fff001feeb9 = t134;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t135;
    *(uint8_t*)0x7fff001feec6 = t136;
    *(uint8_t*)0x7fff001feec5 = t137;
    *(uint8_t*)0x7fff001feec4 = t138;
    *(uint8_t*)0x7fff001feec3 = t139;
    *(uint8_t*)0x7fff001feec2 = t140;
    *(uint8_t*)0x7fff001feec1 = t141;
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
    *(uint8_t*)0x7fff001feee7 = t142;
    *(uint8_t*)0x7fff001feee6 = t143;
    *(uint8_t*)0x7fff001feee5 = t144;
    *(uint8_t*)0x7fff001feee4 = t145;
    *(uint8_t*)0x7fff001feee3 = t146;
    *(uint8_t*)0x7fff001feee2 = t147;
    *(uint8_t*)0x7fff001feee1 = t148;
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
    *(uint8_t*)0x7fff001feeff = t149;
    *(uint8_t*)0x7fff001feefe = t150;
    *(uint8_t*)0x7fff001feefd = t151;
    *(uint8_t*)0x7fff001feefc = t152;
    *(uint8_t*)0x7fff001feefb = t153;
    *(uint8_t*)0x7fff001feefa = t154;
    *(uint8_t*)0x7fff001feef9 = t155;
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
    *(uint8_t*)0x7fff001fef0f = t156;
    *(uint8_t*)0x7fff001fef0e = t157;
    *(uint8_t*)0x7fff001fef0d = t158;
    *(uint8_t*)0x7fff001fef0c = t159;
    *(uint8_t*)0x7fff001fef0b = t160;
    *(uint8_t*)0x7fff001fef0a = t161;
    *(uint8_t*)0x7fff001fef09 = t162;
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
    *(uint8_t*)0x7fff001fef37 = t163;
    *(uint8_t*)0x7fff001fef36 = t164;
    *(uint8_t*)0x7fff001fef35 = t165;
    *(uint8_t*)0x7fff001fef34 = t166;
    *(uint8_t*)0x7fff001fef33 = t167;
    *(uint8_t*)0x7fff001fef32 = t168;
    *(uint8_t*)0x7fff001fef31 = t169;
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
    *(uint8_t*)0x7fff001fef67 = t170;
    *(uint8_t*)0x7fff001fef66 = t171;
    *(uint8_t*)0x7fff001fef65 = t172;
    *(uint8_t*)0x7fff001fef64 = t173;
    *(uint8_t*)0x7fff001fef63 = t174;
    *(uint8_t*)0x7fff001fef62 = t175;
    *(uint8_t*)0x7fff001fef61 = t176;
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
    *(uint8_t*)0x7fff001fef7f = t177;
    *(uint8_t*)0x7fff001fef7e = t178;
    *(uint8_t*)0x7fff001fef7d = t179;
    *(uint8_t*)0x7fff001fef7c = t180;
    *(uint8_t*)0x7fff001fef7b = t181;
    *(uint8_t*)0x7fff001fef7a = t182;
    *(uint8_t*)0x7fff001fef79 = t183;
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
    *(uint8_t*)0x7fff001fefbf = t184;
    *(uint8_t*)0x7fff001fefbe = t185;
    *(uint8_t*)0x7fff001fefbd = t186;
    *(uint8_t*)0x7fff001fefbc = t187;
    *(uint8_t*)0x7fff001fefbb = t188;
    *(uint8_t*)0x7fff001fefba = t189;
    *(uint8_t*)0x7fff001fefb9 = t190;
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

    // 0x1803c4e29: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1814f8f67: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1814f8f78: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1809e05e5: push rbp
    *(uint8_t*)0x7fff001fee37 = t184;
    *(uint8_t*)0x7fff001fee36 = t185;
    *(uint8_t*)0x7fff001fee35 = t186;
    *(uint8_t*)0x7fff001fee34 = t187;
    *(uint8_t*)0x7fff001fee33 = t188;
    *(uint8_t*)0x7fff001fee32 = t189;
    *(uint8_t*)0x7fff001fee31 = t190;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1809e05f4: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x45;
    *(uint8_t*)0x7fff001fedfe = 0x64;
    *(uint8_t*)0x7fff001fedfd = 0x4c;
    *(uint8_t*)0x7fff001fedfc = 0xf9;
    *(uint8_t*)0x7fff001fedfb = 0xa6;
    *(uint8_t*)0x7fff001fedfa = 0xe;
    *(uint8_t*)0x7fff001fedf9 = 0x7b;
    *(uint64_t*)0x7fff001fedf8 = v2792;

    // 0x1809e05fd: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t191;
    *(uint8_t*)0x7fff001fed8e = t192;
    *(uint8_t*)0x7fff001fed8d = t193;
    *(uint8_t*)0x7fff001fed8c = t194;
    *(uint8_t*)0x7fff001fed8b = t195;
    *(uint8_t*)0x7fff001fed8a = t196;
    *(uint8_t*)0x7fff001fed89 = t197;
    *(uint64_t*)0x7fff001fed88 = v2805;

    // 0x1809e060e: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t198;
    *(uint8_t*)0x7fff001fee06 = t199;
    *(uint8_t*)0x7fff001fee05 = t200;
    *(uint8_t*)0x7fff001fee04 = t201;
    *(uint8_t*)0x7fff001fee03 = t202;
    *(uint8_t*)0x7fff001fee02 = t203;
    *(uint8_t*)0x7fff001fee01 = t204;
    *(uint64_t*)0x7fff001fee00 = v2820;

    // 0x1809e0641: cmp r14, rax
    *(bytes<0>*)<sym> = 0x52e4a15ad4dc9758;

    // 0x1809e0653: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x8711e32cd1be6272;

    // 0x1809e065d: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2889;

    // 0x1809e066b: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x8711e32cd1be6271;

    // 0x1809e0671: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1809e067d: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v2837;

    // 0x1809e068b: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t205;
    *(uint8_t*)0x7fff001fed86 = t206;
    *(uint8_t*)0x7fff001fed85 = t207;
    *(uint8_t*)0x7fff001fed84 = t208;
    *(uint8_t*)0x7fff001fed83 = t209;
    *(uint8_t*)0x7fff001fed82 = t210;
    *(uint8_t*)0x7fff001fed81 = t211;
    *(uint64_t*)0x7fff001fed80 = v2944;

    // 0x1809e06a0: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t212;
    *(uint8_t*)0x7fff001fed9e = t213;
    *(uint8_t*)0x7fff001fed9d = t214;
    *(uint8_t*)0x7fff001fed9c = t215;
    *(uint8_t*)0x7fff001fed9b = t216;
    *(uint8_t*)0x7fff001fed9a = t217;
    *(uint8_t*)0x7fff001fed99 = t218;
    *(uint64_t*)0x7fff001fed98 = v2959;

    // 0x1809e06ae: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t219;
    *(uint8_t*)0x7fff001fed7e = t220;
    *(uint8_t*)0x7fff001fed7d = t221;
    *(uint8_t*)0x7fff001fed7c = t222;
    *(uint8_t*)0x7fff001fed7b = t223;
    *(uint8_t*)0x7fff001fed7a = t224;
    *(uint8_t*)0x7fff001fed79 = t225;
    *(uint64_t*)0x7fff001fed78 = v2972;

    // 0x1809e06bc: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x60;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x4;
    *(uint64_t*)0x7fff001fed70 = v2985;

    // 0x1809e06ca: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t226;
    *(uint8_t*)0x7fff001fed96 = t227;
    *(uint8_t*)0x7fff001fed95 = t228;
    *(uint8_t*)0x7fff001fed94 = t229;
    *(uint8_t*)0x7fff001fed93 = t230;
    *(uint8_t*)0x7fff001fed92 = t231;
    *(uint8_t*)0x7fff001fed91 = t232;
    *(uint64_t*)0x7fff001fed90 = v2998;

    // 0x1809e06f8: cmp r10, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809e072e: mov qword ptr [r9 + r8], r10
    *(uint64_t*)0x7fff001fed58 = v3084;

    // 0x1809e0756: mov qword ptr [r8 + rdi], r9
    *(uint64_t*)0x7fff001fed58 = v3128;

    // 0x1809e0767: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x7f;
    *(uint8_t*)0x7fff001fed6a = 0xff;
    *(uint8_t*)0x7fff001fed69 = 0xb6;
    *(uint64_t*)0x7fff001fed68 = v2818;

    // 0x1809e07a5: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0xde;
    *(uint8_t*)0x7fff001feda6 = 0x52;
    *(uint8_t*)0x7fff001feda5 = 0xc5;
    *(uint8_t*)0x7fff001feda4 = 0xae;
    *(uint8_t*)0x7fff001feda3 = 0xb5;
    *(uint8_t*)0x7fff001feda2 = 0xe1;
    *(uint8_t*)0x7fff001feda1 = 0x4b;
    *(uint64_t*)0x7fff001feda0 = v3232;

    // 0x1809e07b6: mov qword ptr [rdi + r9], rax
    *(uint8_t*)0x7fff001fed5f = 0xde;
    *(uint8_t*)0x7fff001fed5e = 0x52;
    *(uint8_t*)0x7fff001fed5d = 0xc5;
    *(uint8_t*)0x7fff001fed5c = 0xae;
    *(uint8_t*)0x7fff001fed5b = 0xb5;
    *(uint8_t*)0x7fff001fed5a = 0xe1;
    *(uint8_t*)0x7fff001fed59 = 0x4b;
    *(uint64_t*)0x7fff001fed58 = v3232;

    // 0x1809e081b: cmp r14, r11
    *(bytes<0>*)<sym> = 0x4621e974ad31aba2;

    // 0x1809e0864: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0xe0;
    *(uint8_t*)0x7fff001fedae = 0xd6;
    *(uint8_t*)0x7fff001fedad = 0xb2;
    *(uint8_t*)0x7fff001fedac = 0x52;
    *(uint8_t*)0x7fff001fedab = 0x7;
    *(uint8_t*)0x7fff001fedaa = 0x8d;
    *(uint8_t*)0x7fff001feda9 = 0x30;
    *(uint64_t*)0x7fff001feda8 = v3439;

    // 0x1809e0878: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0x1f;
    *(uint8_t*)0x7fff001fedb6 = 0x29;
    *(uint8_t*)0x7fff001fedb5 = 0x4d;
    *(uint8_t*)0x7fff001fedb4 = 0xad;
    *(uint8_t*)0x7fff001fedb3 = 0xf8;
    *(uint8_t*)0x7fff001fedb2 = 0x72;
    *(uint8_t*)0x7fff001fedb1 = 0xcf;
    *(uint64_t*)0x7fff001fedb0 = v3460;

    // 0x1809e0883: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3375;

    // 0x1809e088a: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v2870;

    // 0x1809e0895: mov qword ptr [r9 + r8], rsi
    *(uint8_t*)0x180330dbf = 0x0;
    *(uint8_t*)0x180330dbe = 0x0;
    *(uint8_t*)0x180330dbd = 0x0;
    *(uint8_t*)0x180330dbc = 0x0;
    *(uint8_t*)0x180330dbb = 0x0;
    *(uint8_t*)0x180330dba = 0x0;
    *(uint8_t*)0x180330db9 = 0x0;
    *(uint64_t*)0x180330db8 = v3513;

    // 0x1809e08d7: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = 0xf6;
    *(uint8_t*)0x7fff001fedf6 = 0x6e;
    *(uint8_t*)0x7fff001fedf5 = 0x1c;
    *(uint8_t*)0x7fff001fedf4 = 0xbe;
    *(uint8_t*)0x7fff001fedf3 = 0xca;
    *(uint8_t*)0x7fff001fedf2 = 0xc0;
    *(uint8_t*)0x7fff001fedf1 = 0xa4;
    *(uint64_t*)0x7fff001fedf0 = v3314;

    // 0x1809e0905: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v3654;

    // 0x1809e0a47: cmp r15, rax
    *(bytes<0>*)<sym> = t233;

    // 0x1809e0a4e: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0xde;
    *(uint8_t*)0x7fff001fedbe = 0x52;
    *(uint8_t*)0x7fff001fedbd = 0xc5;
    *(uint8_t*)0x7fff001fedbc = 0xae;
    *(uint8_t*)0x7fff001fedbb = 0xb5;
    *(uint8_t*)0x7fff001fedba = 0xe1;
    *(uint8_t*)0x7fff001fedb9 = 0x4b;
    *(uint64_t*)0x7fff001fedb8 = v4041;

    // 0x1809e0a64: and r10d, r14d
    *(bytes<0>*)<sym> = t234;

    // 0x1809e0af8: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0xa9;
    *(uint8_t*)0x7fff001fedce = 0x75;
    *(uint8_t*)0x7fff001fedcd = 0x54;
    *(uint8_t*)0x7fff001fedcc = 0x6d;
    *(uint8_t*)0x7fff001fedcb = 0xe2;
    *(uint8_t*)0x7fff001fedca = 0xb5;
    *(uint8_t*)0x7fff001fedc9 = 0x66;
    *(uint64_t*)0x7fff001fedc8 = v4223;

    // 0x1809e0b13: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0xfd;
    *(uint8_t*)0x7fff001fedc6 = 0x60;
    *(uint8_t*)0x7fff001fedc5 = 0x8e;
    *(uint8_t*)0x7fff001fedc4 = 0x40;
    *(uint8_t*)0x7fff001fedc3 = 0xbd;
    *(uint8_t*)0x7fff001fedc2 = 0x41;
    *(uint8_t*)0x7fff001fedc1 = 0x48;
    *(uint64_t*)0x7fff001fedc0 = v4261;

    // 0x1809e0b24: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4285;

    // 0x1809e0b4f: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0xde;
    *(uint8_t*)0x7fff001fede6 = 0x52;
    *(uint8_t*)0x7fff001fede5 = 0xc5;
    *(uint8_t*)0x7fff001fede4 = 0xae;
    *(uint8_t*)0x7fff001fede3 = 0xb5;
    *(uint8_t*)0x7fff001fede2 = 0xe1;
    *(uint8_t*)0x7fff001fede1 = 0x4b;
    *(uint64_t*)0x7fff001fede0 = v4056;

    // 0x1809e0b90: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x2e;
    *(uint8_t*)0x7fff001fedd6 = 0x16;
    *(uint8_t*)0x7fff001fedd5 = 0x9c;
    *(uint8_t*)0x7fff001fedd4 = 0x80;
    *(uint8_t*)0x7fff001fedd3 = 0xb1;
    *(uint8_t*)0x7fff001fedd2 = 0x9f;
    *(uint8_t*)0x7fff001fedd1 = 0xf7;
    *(uint64_t*)0x7fff001fedd0 = v4412;

    // 0x1809e0ba5: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4436;

    // 0x1809e0cad: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4756;

    // 0x1809e0cfa: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xfcac3e8de065f271;

    // 0x1809e0d2f: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4910;

    // 0x1809e0dfb: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0xc7;

    // 0x1809e0e09: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5176;

    // 0x1809e0e6b: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xed4ded4724ca49c4;

    // 0x1809e0fbd: mov qword ptr [r12], r13
    *(uint8_t*)0x7fff001fee47 = t235;
    *(uint8_t*)0x7fff001fee46 = t236;
    *(uint8_t*)0x7fff001fee45 = t237;
    *(uint8_t*)0x7fff001fee44 = t238;
    *(uint8_t*)0x7fff001fee43 = t239;
    *(uint8_t*)0x7fff001fee42 = t240;
    *(uint8_t*)0x7fff001fee41 = t241;
    *(uint64_t*)0x7fff001fee40 = v5447;

    // 0x1809e0fc1: mov qword ptr [r12 + 0x38], r11
    *(uint8_t*)0x7fff001fee7f = t242;
    *(uint8_t*)0x7fff001fee7e = t243;
    *(uint8_t*)0x7fff001fee7d = t244;
    *(uint8_t*)0x7fff001fee7c = t245;
    *(uint8_t*)0x7fff001fee7b = t246;
    *(uint8_t*)0x7fff001fee7a = t247;
    *(uint8_t*)0x7fff001fee79 = t248;
    *(uint64_t*)0x7fff001fee78 = v5537;

    // 0x1809e0fc6: mov qword ptr [r12 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t249;
    *(uint8_t*)0x7fff001feebe = t250;
    *(uint8_t*)0x7fff001feebd = t251;
    *(uint8_t*)0x7fff001feebc = t252;
    *(uint8_t*)0x7fff001feebb = t253;
    *(uint8_t*)0x7fff001feeba = t254;
    *(uint8_t*)0x7fff001feeb9 = t255;
    *(uint64_t*)0x7fff001feeb8 = v5589;

    // 0x1809e0fcb: mov qword ptr [r12 + 0x80], r15
    *(uint8_t*)0x7fff001feec7 = t256;
    *(uint8_t*)0x7fff001feec6 = t257;
    *(uint8_t*)0x7fff001feec5 = t258;
    *(uint8_t*)0x7fff001feec4 = t259;
    *(uint8_t*)0x7fff001feec3 = t260;
    *(uint8_t*)0x7fff001feec2 = t261;
    *(uint8_t*)0x7fff001feec1 = t262;
    *(uint64_t*)0x7fff001feec0 = v5641;

    // 0x1809e0fd3: mov qword ptr [r12 + 0xc8], r8
    *(uint8_t*)0x7fff001fef0f = t263;
    *(uint8_t*)0x7fff001fef0e = t264;
    *(uint8_t*)0x7fff001fef0d = t265;
    *(uint8_t*)0x7fff001fef0c = t266;
    *(uint8_t*)0x7fff001fef0b = t267;
    *(uint8_t*)0x7fff001fef0a = t268;
    *(uint8_t*)0x7fff001fef09 = t269;
    *(uint64_t*)0x7fff001fef08 = v5695;

    // 0x1809e0ff5: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v5818;

    // 0x1809e100e: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xc1;
    *(uint8_t*)0x7fff001fefde = 0x9c;
    *(uint8_t*)0x7fff001fefdd = 0xba;
    *(uint8_t*)0x7fff001fefdc = 0xf0;
    *(uint8_t*)0x7fff001fefdb = 0x2e;
    *(uint8_t*)0x7fff001fefda = 0xec;
    *(uint8_t*)0x7fff001fefd9 = 0xef;
    *(uint64_t*)0x7fff001fefd8 = v5847;

    // 0x1803d0524: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x5;
    *(uint64_t*)0x7fff001fee38 = 0x1803d0529;

    // 0x1803d0531: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x5;
    *(uint64_t*)0x7fff001feff8 = 0x1803d0536;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t270;
    *(uint8_t*)0x7fff001feff6 = t271;
    *(uint8_t*)0x7fff001feff5 = t272;
    *(uint8_t*)0x7fff001feff4 = t273;
    *(uint8_t*)0x7fff001feff3 = t274;
    *(uint8_t*)0x7fff001feff2 = t275;
    *(uint8_t*)0x7fff001feff1 = t276;
    *(uint64_t*)0x7fff001feff0 = v6124;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t277;
    *(uint8_t*)0x7fff001fefee = t278;
    *(uint8_t*)0x7fff001fefed = t279;
    *(uint8_t*)0x7fff001fefec = t280;
    *(uint8_t*)0x7fff001fefeb = t281;
    *(uint8_t*)0x7fff001fefea = t282;
    *(uint8_t*)0x7fff001fefe9 = t283;
    *(uint64_t*)0x7fff001fefe8 = v6082;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t284;
    *(uint8_t*)0x7fff001fefe6 = t285;
    *(uint8_t*)0x7fff001fefe5 = t286;
    *(uint8_t*)0x7fff001fefe4 = t287;
    *(uint8_t*)0x7fff001fefe3 = t288;
    *(uint8_t*)0x7fff001fefe2 = t289;
    *(uint8_t*)0x7fff001fefe1 = t290;
    *(uint64_t*)0x7fff001fefe0 = v6116;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v6110;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t291;
```
