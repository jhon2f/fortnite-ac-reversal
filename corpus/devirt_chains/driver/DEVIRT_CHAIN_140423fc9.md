# Devirtualized pseudocode — chain driver_140423fc9

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140423fc9` |
| seed | `0x7e524b91ce804df9` |
| insns_emulated | `4000` |
| expected_insns | `756` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xe19d4d24663fe5ca` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 736 |
| raw mem_writes | 7262 |
| stmts after lifting | 7998 |
| constant-only writes before fold | 7345 |
| constant-only writes after fold  | 7345 |
| byte-stores coalesced | 84 |
| stmts killed by DCE | 6824 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0xe19d4d24663fccee
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xe19d4d24663fe5cc
```

## CSE common sub-expressions

```
    t1 = (v3404 ^ v3402)
    t2 = (v3406 * v3402)
    t3 = (v3417 >> 0x3c)
    t4 = (v3426 >> 0x20)
    t5 = (v3428 >> (zext<64>(extract<7:0>(v3419)) & 0x3f))
    t6 = (v3435 ^ v3413)
    t7 = (v3451 ^ v3449)
    t8 = (v3453 * v3449)
    t9 = (v3464 >> 0x3c)
   t10 = (v3473 >> 0x20)
   t11 = (v3475 >> (zext<64>(extract<7:0>(v3466)) & 0x3f))
   t12 = (v3442 * v3402)
   t13 = (v3482 ^ v3460)
   t14 = (v3493 * v3449)
   t15 = (v3506 ^ v3504)
   t16 = (v3508 * v3504)
   t17 = (v3519 >> 0x3c)
   t18 = (v3528 >> 0x20)
   t19 = (v3530 >> (zext<64>(extract<7:0>(v3521)) & 0x3f))
   t20 = (v3537 ^ v3515)
   t21 = (v3544 * v3504)
   t22 = (v3551 ^ v3500)
   t23 = (v3562 ^ v3555)
   t24 = (v3573 ^ v3571)
   t25 = (v3575 * v3571)
   t26 = (v3586 >> 0x3c)
   t27 = (v3595 >> 0x20)
   t28 = (v3597 >> (zext<64>(extract<7:0>(v3588)) & 0x3f))
   t29 = (v3604 ^ v3582)
   t30 = (v3611 * v3571)
   t31 = (v3618 ^ v3500)
   t32 = (v3629 ^ v3622)
   t33 = (v3489 ^ v3500)
   t34 = (v3668 + v3650)
   t35 = (v3631 | v3564)
   t36 = concat(0x0, ((v3690 == 1) ? 0x1 : 0x0))
   t37 = (v3400 ^ v3694)
   t38 = (v3696 * v3694)
   t39 = (v3707 >> 0x3c)
   t40 = (v3716 >> 0x20)
   t41 = (v3718 >> (zext<64>(extract<7:0>(v3709)) & 0x3f))
   t42 = (v3725 ^ v3703)
   t43 = (v3732 * v3694)
   t44 = (v3739 ^ v3500)
   t45 = concat(0x0, ((v3765 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3930)
   t47 = (v3670 * v3931)
   t48 = (v4111 - v4094)
   t49 = (v4330 - v4322)
   t50 = (v4340 + v4332)
   t51 = (v4558 - v4354)
   t52 = (v4769 - v4354)
   t53 = (v4789 ^ v4787)
   t54 = (v4791 * v4787)
   t55 = (v4802 >> 0x3c)
   t56 = (v4811 >> 0x20)
   t57 = (v4813 >> (zext<64>(extract<7:0>(v4804)) & 0x3f))
   t58 = (v4827 + v4779)
   t59 = (v4820 ^ v4798)
   t60 = (v4837 * v4787)
   t61 = (v4850 ^ v4848)
   t62 = (v4852 * v4848)
   t63 = (v4863 >> 0x3c)
   t64 = (v4872 >> 0x20)
   t65 = (v4874 >> (zext<64>(extract<7:0>(v4865)) & 0x3f))
   t66 = (v4881 ^ v4859)
   t67 = (v4888 * v4848)
   t68 = (v4895 ^ v4844)
   t69 = (v4906 ^ v4899)
   t70 = (v4917 ^ v4915)
   t71 = (v4919 * v4915)
   t72 = (v4930 >> 0x3c)
   t73 = (v4939 >> 0x20)
   t74 = (v4941 >> (zext<64>(extract<7:0>(v4932)) & 0x3f))
   t75 = (v4948 ^ v4926)
   t76 = (v4955 * v4915)
   t77 = (v4962 ^ v4844)
   t78 = (v4975 ^ v4973)
   t79 = (v4977 * v4973)
   t80 = (v4988 >> 0x3c)
   t81 = (v4997 >> 0x20)
   t82 = (v4999 >> (zext<64>(extract<7:0>(v4990)) & 0x3f))
   t83 = (v5013 ^ v4966)
   t84 = (v5015 | v4908)
   t85 = (v5006 ^ v4984)
   t86 = (v5029 * v4973)
   t87 = (v5036 ^ v4844)
   t88 = (v5047 ^ v5040)
   t89 = (v5094 - v5086)
   t90 = (v5049 | v5022)
   t91 = concat(0x0, ((v5126 == 1) ? 0x1 : 0x0))
   t92 = (v5143 ^ v5141)
   t93 = (v5145 * v5141)
   t94 = (v5156 >> 0x3c)
   t95 = (v5165 >> 0x20)
   t96 = (v5167 >> (zext<64>(extract<7:0>(v5158)) & 0x3f))
   t97 = (v5174 ^ v5152)
   t98 = (v5181 * v5141)
   t99 = (v5188 ^ v4844)
  t100 = (v5192 - v4354)
  t101 = (v5242 + v5234)
  t102 = (v5086 + v3822)
  t103 = (v5260 + v5283)
  t104 = (v5314 - v5312)
  t105 = (v5324 - v5312)
  t106 = (v5343 * v5316)
  t107 = (v5350 + v5312)
  t108 = (v5326 - v5350)
  t109 = (v5316 - v5350)
  t110 = (v5422 - v5429)
  t111 = (v5481 + v5431)
  t112 = (v5758 + v5429)
  t113 = (v5766 * v5764)
  t114 = (v5762 - v5772)
  t115 = (v5774 + v5758)
  t116 = (v5768 - v5772)
  t117 = (v5828 * v3931)
  t118 = (v5834 + v5830)
  t119 = (v5856 + v5848)
  t120 = (v5878 + v5870)
  t121 = (v5902 + v5894)
  t122 = (v5926 + v5918)
  t123 = (v5979 - v5981)
  t124 = (v6174 - v6172)
  t125 = (v6184 + v6172)
  t126 = (v6215 - v6207)
  t127 = (v6225 + v6217)
  t128 = (v6247 - v6239)
  t129 = (v6257 + v6249)
  t130 = (v6273 - v6271)
  t131 = (v6287 - v6239)
  t132 = (v6313 + v6305)
  t133 = (v6271 + v3822)
  t134 = (v6343 + v6335)
  t135 = (v6374 * v3931)
  t136 = (v6382 + v3301)
  t137 = (v6436 + v6434)
  t138 = (v6438 + v5293)
  t139 = extract<63:56>(v2048)
  t140 = extract<55:48>(v2048)
  t141 = extract<47:40>(v2048)
  t142 = extract<39:32>(v2048)
  t143 = extract<31:24>(v2048)
  t144 = extract<23:16>(v2048)
  t145 = extract<15:8>(v2048)
  t146 = extract<63:56>(v2050)
  t147 = extract<55:48>(v2050)
  t148 = extract<47:40>(v2050)
  t149 = extract<39:32>(v2050)
  t150 = extract<31:24>(v2050)
  t151 = extract<23:16>(v2050)
  t152 = extract<15:8>(v2050)
  t153 = extract<63:56>(v2054)
  t154 = extract<55:48>(v2054)
  t155 = extract<47:40>(v2054)
  t156 = extract<39:32>(v2054)
  t157 = extract<31:24>(v2054)
  t158 = extract<23:16>(v2054)
  t159 = extract<15:8>(v2054)
  t160 = extract<63:56>(v2058)
  t161 = extract<55:48>(v2058)
  t162 = extract<47:40>(v2058)
  t163 = extract<39:32>(v2058)
  t164 = extract<31:24>(v2058)
  t165 = extract<23:16>(v2058)
  t166 = extract<15:8>(v2058)
  t167 = extract<63:56>(v2056)
  t168 = extract<55:48>(v2056)
  t169 = extract<47:40>(v2056)
  t170 = extract<39:32>(v2056)
  t171 = extract<31:24>(v2056)
  t172 = extract<23:16>(v2056)
  t173 = extract<15:8>(v2056)
  t174 = extract<63:56>(v2051)
  t175 = extract<55:48>(v2051)
  t176 = extract<47:40>(v2051)
  t177 = extract<39:32>(v2051)
  t178 = extract<31:24>(v2051)
  t179 = extract<23:16>(v2051)
  t180 = extract<15:8>(v2051)
  t181 = extract<63:56>(v2053)
  t182 = extract<55:48>(v2053)
  t183 = extract<47:40>(v2053)
  t184 = extract<39:32>(v2053)
  t185 = extract<31:24>(v2053)
  t186 = extract<23:16>(v2053)
  t187 = extract<15:8>(v2053)
  t188 = extract<63:56>(v2055)
  t189 = extract<55:48>(v2055)
  t190 = extract<47:40>(v2055)
  t191 = extract<39:32>(v2055)
  t192 = extract<31:24>(v2055)
  t193 = extract<23:16>(v2055)
  t194 = extract<15:8>(v2055)
  t195 = extract<63:56>(v2057)
  t196 = extract<55:48>(v2057)
  t197 = extract<47:40>(v2057)
  t198 = extract<39:32>(v2057)
  t199 = extract<31:24>(v2057)
  t200 = extract<23:16>(v2057)
  t201 = extract<15:8>(v2057)
  t202 = extract<63:56>(v2403)
  t203 = extract<55:48>(v2403)
  t204 = extract<47:40>(v2403)
  t205 = extract<39:32>(v2403)
  t206 = extract<31:24>(v2403)
  t207 = extract<23:16>(v2403)
  t208 = extract<15:8>(v2403)
  t209 = extract<63:56>(v2059)
  t210 = extract<55:48>(v2059)
  t211 = extract<47:40>(v2059)
  t212 = extract<39:32>(v2059)
  t213 = extract<31:24>(v2059)
  t214 = extract<23:16>(v2059)
  t215 = extract<15:8>(v2059)
  t216 = extract<63:56>(v2049)
  t217 = extract<55:48>(v2049)
  t218 = extract<47:40>(v2049)
  t219 = extract<39:32>(v2049)
  t220 = extract<31:24>(v2049)
  t221 = extract<23:16>(v2049)
  t222 = extract<15:8>(v2049)
  t223 = extract<63:56>(v3650)
  t224 = extract<55:48>(v3650)
  t225 = extract<47:40>(v3650)
  t226 = extract<39:32>(v3650)
  t227 = extract<31:24>(v3650)
  t228 = extract<23:16>(v3650)
  t229 = extract<15:8>(v3650)
  t230 = (v3743 - v3750)
  t231 = extract<63:56>(v3835)
  t232 = extract<55:48>(v3835)
  t233 = extract<47:40>(v3835)
  t234 = extract<39:32>(v3835)
  t235 = extract<31:24>(v3835)
  t236 = extract<23:16>(v3835)
  t237 = extract<15:8>(v3835)
  t238 = extract<63:56>(v3861)
  t239 = extract<55:48>(v3861)
  t240 = extract<47:40>(v3861)
  t241 = extract<39:32>(v3861)
  t242 = extract<31:24>(v3861)
  t243 = extract<23:16>(v3861)
  t244 = extract<15:8>(v3861)
  t245 = extract<63:56>(v3876)
  t246 = extract<55:48>(v3876)
  t247 = extract<47:40>(v3876)
  t248 = extract<39:32>(v3876)
  t249 = extract<31:24>(v3876)
  t250 = extract<23:16>(v3876)
  t251 = extract<15:8>(v3876)
  t252 = extract<63:56>(v3889)
  t253 = extract<55:48>(v3889)
  t254 = extract<47:40>(v3889)
  t255 = extract<39:32>(v3889)
  t256 = extract<31:24>(v3889)
  t257 = extract<23:16>(v3889)
  t258 = extract<15:8>(v3889)
  t259 = extract<63:56>(v3902)
  t260 = extract<55:48>(v3902)
  t261 = extract<47:40>(v3902)
  t262 = extract<39:32>(v3902)
  t263 = extract<31:24>(v3902)
  t264 = extract<23:16>(v3902)
  t265 = extract<15:8>(v3902)
  t266 = (extract<31:0>(v3928) & extract<31:0>(v3692))
  t267 = extract<63:56>(v3931)
  t268 = extract<55:48>(v3931)
  t269 = extract<47:40>(v3931)
  t270 = extract<39:32>(v3931)
  t271 = extract<31:24>(v3930)
  t272 = extract<23:16>(v3930)
  t273 = extract<15:8>(v3930)
  t274 = extract<63:56>(v5192)
  t275 = extract<55:48>(v5192)
  t276 = extract<47:40>(v5192)
  t277 = extract<39:32>(v5192)
  t278 = extract<31:24>(v5192)
  t279 = extract<23:16>(v5192)
  t280 = extract<15:8>(v5192)
  t281 = extract<63:56>(v5293)
  t282 = extract<55:48>(v5293)
  t283 = extract<47:40>(v5293)
  t284 = extract<39:32>(v5293)
  t285 = extract<31:24>(v5293)
  t286 = extract<23:16>(v5293)
  t287 = extract<15:8>(v5293)
  t288 = extract<63:56>(v5412)
  t289 = extract<55:48>(v5412)
  t290 = extract<47:40>(v5412)
  t291 = extract<39:32>(v5412)
  t292 = extract<31:24>(v5412)
  t293 = extract<23:16>(v5412)
  t294 = extract<15:8>(v5412)
  t295 = extract<63:56>(v6141)
  t296 = extract<55:48>(v6141)
  t297 = extract<47:40>(v6141)
  t298 = extract<39:32>(v6141)
  t299 = extract<31:24>(v6141)
  t300 = extract<23:16>(v6141)
  t301 = extract<15:8>(v6141)
  t302 = extract<63:56>(v6188)
  t303 = extract<55:48>(v6188)
  t304 = extract<47:40>(v6188)
  t305 = extract<39:32>(v6188)
  t306 = extract<31:24>(v6188)
  t307 = extract<23:16>(v6188)
  t308 = extract<15:8>(v6188)
  t309 = extract<63:56>(v6353)
  t310 = extract<55:48>(v6353)
  t311 = extract<47:40>(v6353)
  t312 = extract<39:32>(v6353)
  t313 = extract<31:24>(v6353)
  t314 = extract<23:16>(v6353)
  t315 = extract<15:8>(v6353)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140080bb5: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1429ac49f: mov rbp, rsp
    rbp = v2770;

    // 0x1429ac4a9: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x1429ac4b1: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x1429ac4f1: mov rsi, rdx
    rsi = v2852;

    // 0x1429ac512: mov rdx, rcx
    rdx = v2887;

    // 0x1429ac557: sub rsi, rdx
    rsi = v2959;

    // 0x1429ac57f: mov r11, r9
    r11 = v2794;

    // 0x1429ac586: mov r14, qword ptr [r12 + 0xf0]
    r14 = v2406;

    // 0x1429ac596: sub rcx, rdx
    rcx = v2887;

    // 0x1429ac599: sub rcx, rdi
    rcx = v3045;

    // 0x1429ac5a3: add r10, rdx
    r10 = v3065;

    // 0x1429ac5a6: add r10, rdi
    r10 = v3073;

    // 0x1429ac5a9: add r10, rcx
    r10 = v3081;

    // 0x1429ac5b9: mov rsi, r14
    rsi = v3030;

    // 0x1429ac5ca: mov rax, rsi
    rax = v3108;

    // 0x1429ac5d0: mov rdi, rax
    rdi = v3119;

    // 0x1429ac5e5: mov rax, rcx
    rax = v3099;

    // 0x1429ac5eb: add rax, rdi
    rax = v3124;

    // 0x1429ac5fa: mov rdi, rax
    rdi = v3147;

    // 0x1429ac600: add rdi, rdi
    rdi = v3167;

    // 0x1429ac603: add rcx, rax
    rcx = v3163;

    // 0x1429ac606: mov rsi, rcx
    rsi = v3182;

    // 0x1429ac609: sub rcx, rdi
    rcx = v3182;

    // 0x1429ac612: mov r9, rax
    r9 = v3147;

    // 0x1429ac626: mov rdi, rax
    rdi = v3147;

    // 0x1429ac648: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x1429ac67f: mov r15, r9
    r15 = v3345;

    // 0x1429ac696: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x1429ac6a8: mov rdi, rsi
    rdi = v3400;

    // 0x1429ac6ab: xor rdi, rax
    rdi = t1;

    // 0x1429ac6ae: imul rdi, rax
    rdi = t2;

    // 0x1429ac6b2: mov rcx, rdi
    rcx = v3413;

    // 0x1429ac6b5: shr rcx, 0x3c
    rcx = t3;

    // 0x1429ac6b9: mov rdx, rdi
    rdx = v3413;

    // 0x1429ac6bc: shr rdx, 0x20
    rdx = t4;

    // 0x1429ac6c0: shr rdx, cl
    rdx = t5;

    // 0x1429ac6c3: xor rdx, rdi
    rdx = t6;

    // 0x1429ac6d0: mov r11, rsi
    r11 = v3400;

    // 0x1429ac6d3: xor r11, r9
    r11 = t7;

    // 0x1429ac6d6: imul r11, r9
    r11 = t8;

    // 0x1429ac6da: mov rcx, r11
    rcx = v3460;

    // 0x1429ac6dd: shr rcx, 0x3c
    rcx = t9;

    // 0x1429ac6e1: mov rdi, r11
    rdi = v3460;

    // 0x1429ac6e4: shr rdi, 0x20
    rdi = t10;

    // 0x1429ac6e8: shr rdi, cl
    rdi = t11;

    // 0x1429ac6eb: imul rdx, rax
    rdx = t12;

    // 0x1429ac6ef: xor rdi, r11
    rdi = t13;

    // 0x1429ac6f2: imul rdi, r9
    rdi = t14;

    // 0x1429ac700: mov r9, rsi
    r9 = v3400;

    // 0x1429ac703: xor r9, rax
    r9 = t15;

    // 0x1429ac706: imul r9, rax
    r9 = t16;

    // 0x1429ac70a: mov rcx, r9
    rcx = v3515;

    // 0x1429ac70d: shr rcx, 0x3c
    rcx = t17;

    // 0x1429ac711: mov r11, r9
    r11 = v3515;

    // 0x1429ac714: shr r11, 0x20
    r11 = t18;

    // 0x1429ac718: shr r11, cl
    r11 = t19;

    // 0x1429ac71b: xor r11, r9
    r11 = t20;

    // 0x1429ac71e: imul r11, rax
    r11 = t21;

    // 0x1429ac722: xor r11, rdi
    r11 = t22;

    // 0x1429ac72f: xor r9, r11
    r9 = t23;

    // 0x1429ac73c: mov r11, rsi
    r11 = v3400;

    // 0x1429ac73f: xor r11, rax
    r11 = t24;

    // 0x1429ac742: imul r11, rax
    r11 = t25;

    // 0x1429ac746: mov rcx, r11
    rcx = v3582;

    // 0x1429ac749: shr rcx, 0x3c
    rcx = t26;

    // 0x1429ac74d: mov rbx, r11
    rbx = v3582;

    // 0x1429ac750: shr rbx, 0x20
    rbx = t27;

    // 0x1429ac754: shr rbx, cl
    rbx = t28;

    // 0x1429ac757: xor rbx, r11
    rbx = t29;

    // 0x1429ac75a: imul rbx, rax
    rbx = t30;

    // 0x1429ac75e: xor rbx, rdi
    rbx = t31;

    // 0x1429ac76b: xor rcx, rbx
    rcx = t32;

    // 0x1429ac772: add r8, r15
    r8 = v3377;

    // 0x1429ac775: xor rdx, rdi
    rdx = t33;

    // 0x1429ac789: add rax, rdx
    rax = t34;

    // 0x1429ac78f: or rcx, r9
    rcx = t35;

    // 0x1429ac792: sete r15b
    r15 = t36;

    // 0x1429ac7a0: xor rsi, r9
    rsi = t37;

    // 0x1429ac7a3: imul rsi, r9
    rsi = t38;

    // 0x1429ac7a7: mov rcx, rsi
    rcx = v3703;

    // 0x1429ac7aa: shr rcx, 0x3c
    rcx = t39;

    // 0x1429ac7ae: mov r11, rsi
    r11 = v3703;

    // 0x1429ac7b1: shr r11, 0x20
    r11 = t40;

    // 0x1429ac7b5: shr r11, cl
    r11 = t41;

    // 0x1429ac7b8: xor r11, rsi
    r11 = t42;

    // 0x1429ac7bb: imul r11, r9
    r11 = t43;

    // 0x1429ac7bf: xor r11, rdi
    r11 = t44;

    // 0x1429ac7d1: sete dl
    rdx = t45;

    // 0x1429ac7de: mov r9, r12
    r9 = v2673;

    // 0x1429ac7e1: mov r12, r14
    r12 = v3030;

    // 0x1429ac7e4: xor r12, rdi
    r12 = v3769;

    // 0x1429ac7eb: mov rcx, r12
    rcx = v3782;

    // 0x1429ac7f2: mov rsi, r12
    rsi = v3782;

    // 0x1429ac800: mov rcx, qword ptr [r9]
    rcx = v2710;

    // 0x1429ac807: mov rcx, qword ptr [r9 + 8]
    rcx = v2048;

    // 0x1429ac81a: mov rcx, qword ptr [r9 + 0x50]
    rcx = v2054;

    // 0x1429ac825: mov r11, qword ptr [r9 + 0x88]
    r11 = v2058;

    // 0x1429ac82c: mov rcx, qword ptr [r9 + 0x100]
    rcx = v2055;

    // 0x1429ac837: mov rcx, qword ptr [r9 + 0x120]
    rcx = v2057;

    // 0x1429ac842: mov rcx, qword ptr [r9 + 0x170]
    rcx = v2049;

    // 0x1429ac85e: mov r8, rdx
    r8 = v3767;

    // 0x1429ac861: and r8d, r15d
    r8 = t46;

    // 0x1429ac879: mov r10, r14
    r10 = v3030;

    // 0x1429ac87c: xor r10, rdi
    r10 = v3960;

    // 0x1429ac883: mov rcx, r10
    rcx = v3971;

    // 0x1429ac88a: mov rdx, r10
    rdx = v3971;

    // 0x1429ac8a8: mov r10, r14
    r10 = v3030;

    // 0x1429ac8ab: xor r10, rdi
    r10 = v4018;

    // 0x1429ac8b2: mov rcx, r10
    rcx = v4029;

    // 0x1429ac8b9: mov r15, r10
    r15 = v4029;

    // 0x1429ac8e7: imul rax, r8
    rax = t47;

    // 0x1429ac8eb: mov r9, qword ptr [rbp - 8]
    r9 = v2852;

    // 0x1429ac8f2: mov r12, qword ptr [rbp - 0x30]
    r12 = v2794;

    // 0x1429ac903: sub rdi, rax
    rdi = t48;

    // 0x1429ac926: mov r10, r14
    r10 = v3030;

    // 0x1429ac929: xor r10, r8
    r10 = v4154;

    // 0x1429ac930: mov rcx, r10
    rcx = v4165;

    // 0x1429ac937: mov r15, r10
    r15 = v4165;

    // 0x1429ac95f: mov rbx, r8
    rbx = v4229;

    // 0x1429ac96c: mov r10, r14
    r10 = v3030;

    // 0x1429ac96f: xor r10, r8
    r10 = v4233;

    // 0x1429ac976: mov rcx, r10
    rcx = v4244;

    // 0x1429ac97d: mov r9, r10
    r9 = v4244;

    // 0x1429ac9a2: add rdi, rax
    rdi = v4094;

    // 0x1429ac9a5: mov rax, r9
    rax = v4304;

    // 0x1429ac9a8: sub rax, rdi
    rax = t49;

    // 0x1429ac9b5: add r9, rax
    r9 = t50;

    // 0x1429ac9bc: add r9, rdi
    r9 = v4322;

    // 0x1429ac9c9: mov rax, r14
    rax = v3030;

    // 0x1429ac9cc: xor rax, rdi
    rax = v4362;

    // 0x1429ac9d3: mov rcx, rax
    rcx = v4373;

    // 0x1429ac9da: mov rdx, rax
    rdx = v4373;

    // 0x1429ac9f1: mov r10, r14
    r10 = v3030;

    // 0x1429ac9f4: xor r10, r8
    r10 = v4409;

    // 0x1429ac9fb: mov rcx, r10
    rcx = v4420;

    // 0x1429aca02: mov rax, r10
    rax = v4420;

    // 0x1429aca24: mov r8, r14
    r8 = v3030;

    // 0x1429aca27: xor r8, rdi
    r8 = v4471;

    // 0x1429aca2e: mov rcx, r8
    rcx = v4482;

    // 0x1429aca35: mov r10, r8
    r10 = v4482;

    // 0x1429aca66: mov r10, qword ptr [rbp - 0x10]
    r10 = v2948;

    // 0x1429aca77: sub r15, r9
    r15 = t51;

    // 0x1429aca99: mov r10, r14
    r10 = v3030;

    // 0x1429aca9c: mov rbx, r14
    rbx = v3030;

    // 0x1429acaa3: xor r10, r8
    r10 = v4601;

    // 0x1429acaaa: mov rcx, r10
    rcx = v4625;

    // 0x1429acab1: mov r14, r10
    r14 = v4625;

    // 0x1429acab8: shr r14, cl
    r14 = v4640;

    // 0x1429acae2: mov r14, rbx
    r14 = v4605;

    // 0x1429acae5: xor r14, r8
    r14 = v4691;

    // 0x1429acaec: mov rcx, r14
    rcx = v4702;

    // 0x1429acaf3: mov r10, r14
    r10 = v4702;

    // 0x1429acb13: mov rax, r10
    rax = v4751;

    // 0x1429acb16: sub rax, r9
    rax = t52;

    // 0x1429acb19: sub rax, r15
    rax = v4771;

    // 0x1429acb26: mov r14, r11
    r14 = v3874;

    // 0x1429acb29: xor r14, r8
    r14 = t53;

    // 0x1429acb2c: imul r14, r8
    r14 = t54;

    // 0x1429acb30: mov rcx, r14
    rcx = v4798;

    // 0x1429acb33: shr rcx, 0x3c
    rcx = t55;

    // 0x1429acb37: mov rdx, r14
    rdx = v4798;

    // 0x1429acb3a: shr rdx, 0x20
    rdx = t56;

    // 0x1429acb3e: shr rdx, cl
    rdx = t57;

    // 0x1429acb4b: add r13, rax
    r13 = t58;

    // 0x1429acb4e: xor rdx, r14
    rdx = t59;

    // 0x1429acb51: imul rdx, r8
    rdx = t60;

    // 0x1429acb5f: mov r8, r11
    r8 = v3874;

    // 0x1429acb62: xor r8, rax
    r8 = t61;

    // 0x1429acb65: imul r8, rax
    r8 = t62;

    // 0x1429acb69: mov rcx, r8
    rcx = v4859;

    // 0x1429acb6c: shr rcx, 0x3c
    rcx = t63;

    // 0x1429acb70: mov r14, r8
    r14 = v4859;

    // 0x1429acb73: shr r14, 0x20
    r14 = t64;

    // 0x1429acb77: shr r14, cl
    r14 = t65;

    // 0x1429acb7a: xor r14, r8
    r14 = t66;

    // 0x1429acb7d: imul r14, rax
    r14 = t67;

    // 0x1429acb81: xor r14, rdx
    r14 = t68;

    // 0x1429acb8e: xor rsi, r14
    rsi = t69;

    // 0x1429acb9b: mov rbx, r11
    rbx = v3874;

    // 0x1429acb9e: xor rbx, r14
    rbx = t70;

    // 0x1429acba1: imul rbx, r14
    rbx = t71;

    // 0x1429acba5: mov rcx, rbx
    rcx = v4926;

    // 0x1429acba8: shr rcx, 0x3c
    rcx = t72;

    // 0x1429acbac: mov r8, rbx
    r8 = v4926;

    // 0x1429acbaf: shr r8, 0x20
    r8 = t73;

    // 0x1429acbb3: shr r8, cl
    r8 = t74;

    // 0x1429acbb6: xor r8, rbx
    r8 = t75;

    // 0x1429acbb9: imul r8, r14
    r8 = t76;

    // 0x1429acbbd: xor r8, rdx
    r8 = t77;

    // 0x1429acbca: mov rax, r11
    rax = v3874;

    // 0x1429acbcd: xor rax, rbx
    rax = t78;

    // 0x1429acbd0: imul rax, rbx
    rax = t79;

    // 0x1429acbd4: mov rcx, rax
    rcx = v4984;

    // 0x1429acbd7: shr rcx, 0x3c
    rcx = t80;

    // 0x1429acbdb: mov r14, rax
    r14 = v4984;

    // 0x1429acbde: shr r14, 0x20
    r14 = t81;

    // 0x1429acbe2: shr r14, cl
    r14 = t82;

    // 0x1429acbef: xor rcx, r8
    rcx = t83;

    // 0x1429acbf2: or rcx, rsi
    rcx = t84;

    // 0x1429acbf5: xor r14, rax
    r14 = t85;

    // 0x1429acbf8: imul r14, rbx
    r14 = t86;

    // 0x1429acbfc: xor r14, rdx
    r14 = t87;

    // 0x1429acc09: xor rsi, r14
    rsi = t88;

    // 0x1429acc0c: mov r14, rdi
    r14 = v4733;

    // 0x1429acc17: mov r8, qword ptr [rbp - 0x18]
    r8 = v3032;

    // 0x1429acc25: add r10, r9
    r10 = v4354;

    // 0x1429acc32: sub rdi, r10
    rdi = t89;

    // 0x1429acc40: or rsi, rcx
    rsi = t90;

    // 0x1429acc48: sete cl
    rcx = t91;

    // 0x1429acc4e: mov r8, rcx
    r8 = v5132;

    // 0x1429acc5b: mov rax, r11
    rax = v3874;

    // 0x1429acc5e: xor rax, rsi
    rax = t92;

    // 0x1429acc61: imul rax, rsi
    rax = t93;

    // 0x1429acc65: mov rcx, rax
    rcx = v5152;

    // 0x1429acc68: shr rcx, 0x3c
    rcx = t94;

    // 0x1429acc6c: mov rbx, rax
    rbx = v5152;

    // 0x1429acc6f: shr rbx, 0x20
    rbx = t95;

    // 0x1429acc73: shr rbx, cl
    rbx = t96;

    // 0x1429acc76: xor rbx, rax
    rbx = t97;

    // 0x1429acc79: imul rbx, rsi
    rbx = t98;

    // 0x1429acc7d: xor rbx, rdx
    rbx = t99;

    // 0x1429acc84: sub rbx, r9
    rbx = t100;

    // 0x1429acc87: sub rbx, r15
    rbx = v5210;

    // 0x1429acc8a: sub rbx, r13
    rbx = v5218;

    // 0x1429acc8d: sub rbx, rdi
    rbx = v5226;

    // 0x1429acc9a: add rdx, rbx
    rdx = t101;

    // 0x1429acc9d: add r10, qword ptr [rbp - 0x58]
    r10 = t102;

    // 0x1429acca1: add r10, rdi
    r10 = v5252;

    // 0x1429accb6: add r10, rax
    r10 = t103;

    // 0x1429accb9: add r10, rdx
    r10 = v5285;

    // 0x1429accc0: mov rax, r11
    rax = v3874;

    // 0x1429accc3: mov r11, qword ptr [rbp - 0x78]
    r11 = v3835;

    // 0x1429accc7: sub r11, rax
    r11 = t104;

    // 0x1429accca: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3889;

    // 0x1429accce: sub rcx, rax
    rcx = t105;

    // 0x1429accd1: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4121;

    // 0x1429accd5: or rdx, qword ptr [rbp - 0x20]
    rdx = v3931;

    // 0x1429accd9: or rdx, qword ptr [rbp - 0x38]
    rdx = v5336;

    // 0x1429accdd: imul rdx, r11
    rdx = t106;

    // 0x1429acce1: lea rsi, [rdx + rax]
    rsi = t107;

    // 0x1429acce5: sub rcx, rdx
    rcx = t108;

    // 0x1429acce8: sub r11, rdx
    r11 = t109;

    // 0x1429accf0: add rsi, rcx
    rsi = v5354;

    // 0x1429accf3: sub r11, rcx
    r11 = v5364;

    // 0x1429accf6: or r8, qword ptr [rbp - 0x10]
    r8 = v5104;

    // 0x1429accfa: mov rcx, r8
    rcx = v5392;

    // 0x1429accfd: or rcx, r14
    rcx = v5056;

    // 0x1429acd04: add r11, rsi
    r11 = v5376;

    // 0x1429acd14: mov r15, qword ptr [rbp - 0x80]
    r15 = v3876;

    // 0x1429acd18: sub r9, r15
    r9 = t110;

    // 0x1429acd29: mov rdi, rdx
    rdi = v5439;

    // 0x1429acd2c: xor rdi, r13
    rdi = v5441;

    // 0x1429acd33: mov rcx, rdi
    rcx = v5452;

    // 0x1429acd3a: mov rbx, rdi
    rbx = v5452;

    // 0x1429acd4e: add rsi, r9
    rsi = t111;

    // 0x1429acd62: mov r9, rdx
    r9 = v5439;

    // 0x1429acd65: xor r9, rdi
    r9 = v5502;

    // 0x1429acd6c: mov rcx, r9
    rcx = v5513;

    // 0x1429acd73: mov r13, r9
    r13 = v5513;

    // 0x1429acd9e: mov rax, rdx
    rax = v5439;

    // 0x1429acda1: xor rax, r9
    rax = v5569;

    // 0x1429acda8: mov rcx, rax
    rcx = v5580;

    // 0x1429acdaf: mov rbx, rax
    rbx = v5580;

    // 0x1429acdd2: or rax, rdi
    rax = v5562;

    // 0x1429acde2: xor rdx, rax
    rdx = v5652;

    // 0x1429acde9: mov rcx, rdx
    rcx = v5661;

    // 0x1429acdf0: mov rdi, rdx
    rdi = v5661;

    // 0x1429ace13: mov rax, qword ptr [rbp - 0x48]
    rax = v3771;

    // 0x1429ace23: imul rcx, rsi
    rcx = v5483;

    // 0x1429ace27: mov rsi, r15
    rsi = v5429;

    // 0x1429ace2a: lea rax, [rcx + r15]
    rax = t112;

    // 0x1429ace38: imul rdx, rax
    rdx = t113;

    // 0x1429ace3c: mov r12, qword ptr [rbp - 0x90]
    r12 = v3848;

    // 0x1429ace43: sub rsi, r12
    rsi = t114;

    // 0x1429ace46: add rsi, rcx
    rsi = t115;

    // 0x1429ace49: sub rdx, r12
    rdx = t116;

    // 0x1429ace4c: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4121;

    // 0x1429ace54: sub rsi, rdx
    rsi = v5782;

    // 0x1429ace57: mov r15, qword ptr [rbp - 0x38]
    r15 = v4275;

    // 0x1429ace5f: add rsi, rdx
    rsi = v5800;

    // 0x1429ace62: mov r9, rsi
    r9 = v5818;

    // 0x1429ace6f: imul rbx, qword ptr [rbp - 0x20]
    rbx = t117;

    // 0x1429ace7e: add r14, rbx
    r14 = t118;

    // 0x1429ace85: sub rbx, r14
    rbx = v5830;

    // 0x1429ace92: add r10, rbx
    r10 = t119;

    // 0x1429ace99: sub rbx, r10
    rbx = v5848;

    // 0x1429acea6: add rdi, rbx
    rdi = t120;

    // 0x1429acea9: mov rdx, qword ptr [rbp - 8]
    rdx = v4568;

    // 0x1429aceb1: sub rbx, rdi
    rbx = v5870;

    // 0x1429acebe: add r11, rbx
    r11 = t121;

    // 0x1429acec1: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4733;

    // 0x1429acec9: sub rbx, r11
    rbx = v5894;

    // 0x1429aced6: add r13, rbx
    r13 = t122;

    // 0x1429aced9: mov rax, qword ptr [rbp - 0x30]
    rax = v2794;

    // 0x1429acedf: mov rcx, r12
    rcx = v5772;

    // 0x1429acee2: add rcx, r9
    rcx = v5940;

    // 0x1429aceeb: or rbx, r8
    rbx = v5392;

    // 0x1429acef2: mov r12, r8
    r12 = v5392;

    // 0x1429acef5: or r12, rdx
    r12 = v5888;

    // 0x1429acf02: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3650;

    // 0x1429acf09: sub rdx, r8
    rdx = t123;

    // 0x1429acf0c: mov rax, qword ptr [rbp - 0x28]
    rax = v4121;

    // 0x1429acf14: or rax, r15
    rax = v5812;

    // 0x1429acf17: or rax, rsi
    rax = v5912;

    // 0x1429acf1a: or rax, r12
    rax = v5972;

    // 0x1429acf1d: or r12, rsi
    r12 = v5912;

    // 0x1429acf27: add r9, rcx
    r9 = v5942;

    // 0x1429acf2a: mov r12, qword ptr [rbp - 0x48]
    r12 = v3771;

    // 0x1429acf33: mov r9, qword ptr [rbp - 0x40]
    r9 = v3030;

    // 0x1429acf37: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3345;

    // 0x1429acf45: add r9, rcx
    r9 = v6060;

    // 0x1429acf50: mov rax, qword ptr [rbp - 0xd0]
    rax = v2822;

    // 0x1429acf57: or rax, qword ptr [rbp - 8]
    rax = v6093;

    // 0x1429acf5b: or rax, r15
    rax = v6095;

    // 0x1429acf5e: or rax, rsi
    rax = v6102;

    // 0x1429acf61: or rax, rbx
    rax = v6109;

    // 0x1429acf64: mov r9, rax
    r9 = v6116;

    // 0x1429acf71: imul rax, r9
    rax = v6125;

    // 0x1429acf82: imul r9, qword ptr [rbp - 0x50]
    r9 = v3889;

    // 0x1429acf8f: mov rax, qword ptr [rbp - 0xc8]
    rax = v2918;

    // 0x1429acf96: or rax, rsi
    rax = v6156;

    // 0x1429acf99: or rax, rbx
    rax = v6158;

    // 0x1429acf9c: mov r9, qword ptr [rbp - 0xa8]
    r9 = v3861;

    // 0x1429acfa3: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v3902;

    // 0x1429acfaa: sub rbx, r9
    rbx = t124;

    // 0x1429acfad: imul rax, rbx
    rax = v6176;

    // 0x1429acfb1: add rax, r9
    rax = t125;

    // 0x1429acfbc: add rdx, r8
    rdx = v5981;

    // 0x1429acfbf: mov r8, qword ptr [rbp - 0x98]
    r8 = v4304;

    // 0x1429acfc6: sub r8, rdx
    r8 = t126;

    // 0x1429acfd3: add rax, r8
    rax = t127;

    // 0x1429acfda: add rax, rdx
    rax = v6207;

    // 0x1429acfdd: mov r8, qword ptr [rbp - 0x88]
    r8 = v4751;

    // 0x1429acfe4: sub r8, rax
    r8 = t128;

    // 0x1429acff1: add rdx, r8
    rdx = t129;

    // 0x1429acff8: lea r9, [rax + rdx]
    r9 = v6239;

    // 0x1429ad006: sub rbx, r9
    rbx = t130;

    // 0x1429ad00e: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5192;

    // 0x1429ad012: sub rcx, rax
    rcx = t131;

    // 0x1429ad015: sub rcx, rdx
    rcx = v6289;

    // 0x1429ad018: sub rcx, rbx
    rcx = v6297;

    // 0x1429ad025: add rax, rcx
    rax = t132;

    // 0x1429ad02d: add r9, qword ptr [rbp - 0x58]
    r9 = t133;

    // 0x1429ad031: add r9, rbx
    r9 = v6327;

    // 0x1429ad03e: add rdx, r9
    rdx = t134;

    // 0x1429ad041: add rdx, rax
    rdx = v6345;

    // 0x1429ad05c: imul rax, qword ptr [rbp - 0x20]
    rax = t135;

    // 0x1429ad061: add rax, qword ptr [rbp - 0xc0]
    rax = t136;

    // 0x1429ad068: add rax, r14
    rax = v6386;

    // 0x1429ad06b: add rax, r10
    rax = v6394;

    // 0x1429ad06e: add rax, rdi
    rax = v6402;

    // 0x1429ad071: add rax, r11
    rax = v6410;

    // 0x1429ad074: add rax, r13
    rax = v6418;

    // 0x1429ad077: mov rcx, rax
    rcx = v6426;

    // 0x1429ad084: add rax, rcx
    rax = t137;

    // 0x1429ad087: add rax, qword ptr [rbp - 0x60]
    rax = t138;

    // 0x1429ad092: pop rbp
    rbp = v2057;

    // 0x140474b6b: mov rsp, r12
    rsp = v6045;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5412;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6037;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6074;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6141;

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
    rdx = v6188;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140474b7b: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t139;
    *(uint8_t*)0x7fff001fee4e = t140;
    *(uint8_t*)0x7fff001fee4d = t141;
    *(uint8_t*)0x7fff001fee4c = t142;
    *(uint8_t*)0x7fff001fee4b = t143;
    *(uint8_t*)0x7fff001fee4a = t144;
    *(uint8_t*)0x7fff001fee49 = t145;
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
    *(uint8_t*)0x7fff001fee77 = t146;
    *(uint8_t*)0x7fff001fee76 = t147;
    *(uint8_t*)0x7fff001fee75 = t148;
    *(uint8_t*)0x7fff001fee74 = t149;
    *(uint8_t*)0x7fff001fee73 = t150;
    *(uint8_t*)0x7fff001fee72 = t151;
    *(uint8_t*)0x7fff001fee71 = t152;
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

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t153;
    *(uint8_t*)0x7fff001fee96 = t154;
    *(uint8_t*)0x7fff001fee95 = t155;
    *(uint8_t*)0x7fff001fee94 = t156;
    *(uint8_t*)0x7fff001fee93 = t157;
    *(uint8_t*)0x7fff001fee92 = t158;
    *(uint8_t*)0x7fff001fee91 = t159;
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
    *(uint8_t*)0x7fff001feecf = t160;
    *(uint8_t*)0x7fff001feece = t161;
    *(uint8_t*)0x7fff001feecd = t162;
    *(uint8_t*)0x7fff001feecc = t163;
    *(uint8_t*)0x7fff001feecb = t164;
    *(uint8_t*)0x7fff001feeca = t165;
    *(uint8_t*)0x7fff001feec9 = t166;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t167;
    *(uint8_t*)0x7fff001fee26 = t168;
    *(uint8_t*)0x7fff001fee25 = t169;
    *(uint8_t*)0x7fff001fee24 = t170;
    *(uint8_t*)0x7fff001fee23 = t171;
    *(uint8_t*)0x7fff001fee22 = t172;
    *(uint8_t*)0x7fff001fee21 = t173;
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
    *(uint8_t*)0x7fff001fef2f = t174;
    *(uint8_t*)0x7fff001fef2e = t175;
    *(uint8_t*)0x7fff001fef2d = t176;
    *(uint8_t*)0x7fff001fef2c = t177;
    *(uint8_t*)0x7fff001fef2b = t178;
    *(uint8_t*)0x7fff001fef2a = t179;
    *(uint8_t*)0x7fff001fef29 = t180;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t181;
    *(uint8_t*)0x7fff001fef3e = t182;
    *(uint8_t*)0x7fff001fef3d = t183;
    *(uint8_t*)0x7fff001fef3c = t184;
    *(uint8_t*)0x7fff001fef3b = t185;
    *(uint8_t*)0x7fff001fef3a = t186;
    *(uint8_t*)0x7fff001fef39 = t187;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t188;
    *(uint8_t*)0x7fff001fef46 = t189;
    *(uint8_t*)0x7fff001fef45 = t190;
    *(uint8_t*)0x7fff001fef44 = t191;
    *(uint8_t*)0x7fff001fef43 = t192;
    *(uint8_t*)0x7fff001fef42 = t193;
    *(uint8_t*)0x7fff001fef41 = t194;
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
    *(uint8_t*)0x7fff001fef67 = t195;
    *(uint8_t*)0x7fff001fef66 = t196;
    *(uint8_t*)0x7fff001fef65 = t197;
    *(uint8_t*)0x7fff001fef64 = t198;
    *(uint8_t*)0x7fff001fef63 = t199;
    *(uint8_t*)0x7fff001fef62 = t200;
    *(uint8_t*)0x7fff001fef61 = t201;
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
    *(uint8_t*)0x7fff001fef97 = t202;
    *(uint8_t*)0x7fff001fef96 = t203;
    *(uint8_t*)0x7fff001fef95 = t204;
    *(uint8_t*)0x7fff001fef94 = t205;
    *(uint8_t*)0x7fff001fef93 = t206;
    *(uint8_t*)0x7fff001fef92 = t207;
    *(uint8_t*)0x7fff001fef91 = t208;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t209;
    *(uint8_t*)0x7fff001fef9e = t210;
    *(uint8_t*)0x7fff001fef9d = t211;
    *(uint8_t*)0x7fff001fef9c = t212;
    *(uint8_t*)0x7fff001fef9b = t213;
    *(uint8_t*)0x7fff001fef9a = t214;
    *(uint8_t*)0x7fff001fef99 = t215;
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
    *(uint8_t*)0x7fff001fefb7 = t216;
    *(uint8_t*)0x7fff001fefb6 = t217;
    *(uint8_t*)0x7fff001fefb5 = t218;
    *(uint8_t*)0x7fff001fefb4 = t219;
    *(uint8_t*)0x7fff001fefb3 = t220;
    *(uint8_t*)0x7fff001fefb2 = t221;
    *(uint8_t*)0x7fff001fefb1 = t222;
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

    // 0x140423fe0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140080bc6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140080bd7: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1429ac49e: push rbp
    *(uint8_t*)0x7fff001fee37 = t195;
    *(uint8_t*)0x7fff001fee36 = t196;
    *(uint8_t*)0x7fff001fee35 = t197;
    *(uint8_t*)0x7fff001fee34 = t198;
    *(uint8_t*)0x7fff001fee33 = t199;
    *(uint8_t*)0x7fff001fee32 = t200;
    *(uint8_t*)0x7fff001fee31 = t201;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1429ac4d2: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xd49e87089d98edb5;

    // 0x1429ac4d8: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v2822;

    // 0x1429ac4eb: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xd49e87089d98edb6;

    // 0x1429ac4f4: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2852;

    // 0x1429ac525: cmp r9, rsi
    *(bytes<0>*)<sym> = 0x7f10c23a7d034c3d;

    // 0x1429ac52c: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v2918;

    // 0x1429ac540: cmp r9, rsi
    *(bytes<0>*)<sym> = 0x7f10c23a7d034c3e;

    // 0x1429ac56b: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v2948;

    // 0x1429ac57c: cmp r9, rsi
    *(bytes<0>*)<sym> = 0x7247d1ce5666efda;

    // 0x1429ac582: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x18;
    *(uint8_t*)0x7fff001fee06 = 0x5b;
    *(uint8_t*)0x7fff001fee05 = 0xe7;
    *(uint8_t*)0x7fff001fee04 = 0x66;
    *(uint8_t*)0x7fff001fee03 = 0x17;
    *(uint8_t*)0x7fff001fee02 = 0xd;
    *(uint8_t*)0x7fff001fee01 = 0xe2;
    *(uint64_t*)0x7fff001fee00 = v2794;

    // 0x1429ac592: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v3032;

    // 0x1429ac63d: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429ac645: cmp rsi, rdi
    *(bytes<0>*)<sym> = v3241;

    // 0x1429ac650: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x3d;
    *(uint64_t*)0x7fff001fed70 = v3301;

    // 0x1429ac682: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0xe1;
    *(uint8_t*)0x7fff001fed7e = 0x9d;
    *(uint8_t*)0x7fff001fed7d = 0x4d;
    *(uint8_t*)0x7fff001fed7c = 0x24;
    *(uint8_t*)0x7fff001fed7b = 0x66;
    *(uint8_t*)0x7fff001fed7a = 0x3f;
    *(uint8_t*)0x7fff001fed79 = 0xcc;
    *(uint64_t*)0x7fff001fed78 = v3345;

    // 0x1429ac778: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t223;
    *(uint8_t*)0x7fff001fed86 = t224;
    *(uint8_t*)0x7fff001fed85 = t225;
    *(uint8_t*)0x7fff001fed84 = t226;
    *(uint8_t*)0x7fff001fed83 = t227;
    *(uint8_t*)0x7fff001fed82 = t228;
    *(uint8_t*)0x7fff001fed81 = t229;
    *(uint64_t*)0x7fff001fed80 = v3650;

    // 0x1429ac7ce: cmp r11, rcx
    *(bytes<0>*)<sym> = t230;

    // 0x1429ac7fc: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xee;
    *(uint64_t*)0x7fff001fede8 = v3771;

    // 0x1429ac803: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0xe;
    *(uint8_t*)0x7fff001fedde = 0xc5;
    *(uint8_t*)0x7fff001feddd = 0xc9;
    *(uint8_t*)0x7fff001feddc = 0x22;
    *(uint8_t*)0x7fff001feddb = 0x8a;
    *(uint8_t*)0x7fff001fedda = 0xca;
    *(uint8_t*)0x7fff001fedd9 = 0x8c;
    *(uint64_t*)0x7fff001fedd8 = v3822;

    // 0x1429ac80b: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t231;
    *(uint8_t*)0x7fff001fedbe = t232;
    *(uint8_t*)0x7fff001fedbd = t233;
    *(uint8_t*)0x7fff001fedbc = t234;
    *(uint8_t*)0x7fff001fedbb = t235;
    *(uint8_t*)0x7fff001fedba = t236;
    *(uint8_t*)0x7fff001fedb9 = t237;
    *(uint64_t*)0x7fff001fedb8 = v3835;

    // 0x1429ac813: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x60;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x4;
    *(uint64_t*)0x7fff001feda0 = v3848;

    // 0x1429ac81e: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t238;
    *(uint8_t*)0x7fff001fed8e = t239;
    *(uint8_t*)0x7fff001fed8d = t240;
    *(uint8_t*)0x7fff001fed8c = t241;
    *(uint8_t*)0x7fff001fed8b = t242;
    *(uint8_t*)0x7fff001fed8a = t243;
    *(uint8_t*)0x7fff001fed89 = t244;
    *(uint64_t*)0x7fff001fed88 = v3861;

    // 0x1429ac833: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t245;
    *(uint8_t*)0x7fff001fedb6 = t246;
    *(uint8_t*)0x7fff001fedb5 = t247;
    *(uint8_t*)0x7fff001fedb4 = t248;
    *(uint8_t*)0x7fff001fedb3 = t249;
    *(uint8_t*)0x7fff001fedb2 = t250;
    *(uint8_t*)0x7fff001fedb1 = t251;
    *(uint64_t*)0x7fff001fedb0 = v3876;

    // 0x1429ac83e: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t252;
    *(uint8_t*)0x7fff001fede6 = t253;
    *(uint8_t*)0x7fff001fede5 = t254;
    *(uint8_t*)0x7fff001fede4 = t255;
    *(uint8_t*)0x7fff001fede3 = t256;
    *(uint8_t*)0x7fff001fede2 = t257;
    *(uint8_t*)0x7fff001fede1 = t258;
    *(uint64_t*)0x7fff001fede0 = v3889;

    // 0x1429ac849: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t259;
    *(uint8_t*)0x7fff001fed96 = t260;
    *(uint8_t*)0x7fff001fed95 = t261;
    *(uint8_t*)0x7fff001fed94 = t262;
    *(uint8_t*)0x7fff001fed93 = t263;
    *(uint8_t*)0x7fff001fed92 = t264;
    *(uint8_t*)0x7fff001fed91 = t265;
    *(uint64_t*)0x7fff001fed90 = v3902;

    // 0x1429ac85a: mov qword ptr [rcx + r10], r8
    *(uint8_t*)0x7fff001ff00f = 0xe1;
    *(uint8_t*)0x7fff001ff00e = 0x9d;
    *(uint8_t*)0x7fff001ff00d = 0x4d;
    *(uint8_t*)0x7fff001ff00c = 0x24;
    *(uint8_t*)0x7fff001ff00b = 0x66;
    *(uint8_t*)0x7fff001ff00a = 0x3f;
    *(uint8_t*)0x7fff001ff009 = 0xcc;
    *(uint64_t*)0x7fff001ff008 = v3642;

    // 0x1429ac861: and r8d, r15d
    *(bytes<0>*)<sym> = t266;

    // 0x1429ac864: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t267;
    *(uint8_t*)0x7fff001fee16 = t268;
    *(uint8_t*)0x7fff001fee15 = t269;
    *(uint8_t*)0x7fff001fee14 = t270;
    *(uint8_t*)0x7fff001fee13 = t271;
    *(uint8_t*)0x7fff001fee12 = t272;
    *(uint8_t*)0x7fff001fee11 = t273;
    *(uint64_t*)0x7fff001fee10 = v3931;

    // 0x1429ac90a: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4121;

    // 0x1429ac958: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xe3dc14375093d581;

    // 0x1429ac98d: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4275;

    // 0x1429ac99b: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0xbc;
    *(uint8_t*)0x7fff001fed9e = 0xb8;
    *(uint8_t*)0x7fff001fed9d = 0x90;
    *(uint8_t*)0x7fff001fed9c = 0x48;
    *(uint8_t*)0x7fff001fed9b = 0x4c;
    *(uint8_t*)0x7fff001fed9a = 0x29;
    *(uint8_t*)0x7fff001fed99 = 0x7c;
    *(uint64_t*)0x7fff001fed98 = v4304;

    // 0x1429aca7e: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4568;

    // 0x1429aca9f: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3030;

    // 0x1429acad1: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x468ae1191c6a9263;

    // 0x1429acb0c: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0xc7;
    *(uint8_t*)0x7fff001fedae = 0x2e;
    *(uint8_t*)0x7fff001fedad = 0x11;
    *(uint8_t*)0x7fff001fedac = 0x4a;
    *(uint8_t*)0x7fff001fedab = 0xee;
    *(uint8_t*)0x7fff001fedaa = 0x74;
    *(uint8_t*)0x7fff001feda9 = 0x8;
    *(uint64_t*)0x7fff001feda8 = v4751;

    // 0x1429acc0f: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4733;

    // 0x1429acc38: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5104;

    // 0x1429acc80: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = t274;
    *(uint8_t*)0x7fff001fee1e = t275;
    *(uint8_t*)0x7fff001fee1d = t276;
    *(uint8_t*)0x7fff001fee1c = t277;
    *(uint8_t*)0x7fff001fee1b = t278;
    *(uint8_t*)0x7fff001fee1a = t279;
    *(uint8_t*)0x7fff001fee19 = t280;
    *(uint64_t*)0x7fff001fee18 = v5192;

    // 0x1429acca4: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5139;

    // 0x1429accbc: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = t281;
    *(uint8_t*)0x7fff001fedd6 = t282;
    *(uint8_t*)0x7fff001fedd5 = t283;
    *(uint8_t*)0x7fff001fedd4 = t284;
    *(uint8_t*)0x7fff001fedd3 = t285;
    *(uint8_t*)0x7fff001fedd2 = t286;
    *(uint8_t*)0x7fff001fedd1 = t287;
    *(uint64_t*)0x7fff001fedd0 = v5293;

    // 0x1429ace10: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429ace17: mov qword ptr [rax], r10
    *(uint8_t*)0x7fff001fee47 = t281;
    *(uint8_t*)0x7fff001fee46 = t282;
    *(uint8_t*)0x7fff001fee45 = t283;
    *(uint8_t*)0x7fff001fee44 = t284;
    *(uint8_t*)0x7fff001fee43 = t285;
    *(uint8_t*)0x7fff001fee42 = t286;
    *(uint8_t*)0x7fff001fee41 = t287;
    *(uint64_t*)0x7fff001fee40 = v5293;

    // 0x1429ace1a: mov qword ptr [rax + 8], r11
    *(uint8_t*)0x7fff001fee4f = t288;
    *(uint8_t*)0x7fff001fee4e = t289;
    *(uint8_t*)0x7fff001fee4d = t290;
    *(uint8_t*)0x7fff001fee4c = t291;
    *(uint8_t*)0x7fff001fee4b = t292;
    *(uint8_t*)0x7fff001fee4a = t293;
    *(uint8_t*)0x7fff001fee49 = t294;
    *(uint64_t*)0x7fff001fee48 = v5412;

    // 0x1429acf2e: mov qword ptr [r12 + 0x48], r9
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v6037;

    // 0x1429acf48: mov qword ptr [r12 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = 0xe1;
    *(uint8_t*)0x7fff001fef36 = 0x9d;
    *(uint8_t*)0x7fff001fef35 = 0x4d;
    *(uint8_t*)0x7fff001fef34 = 0x24;
    *(uint8_t*)0x7fff001fef33 = 0x66;
    *(uint8_t*)0x7fff001fef32 = 0x3f;
    *(uint8_t*)0x7fff001fef31 = 0xcc;
    *(uint64_t*)0x7fff001fef30 = v6074;

    // 0x1429acf87: mov qword ptr [r12 + 0x120], r9
    *(uint8_t*)0x7fff001fef67 = t295;
    *(uint8_t*)0x7fff001fef66 = t296;
    *(uint8_t*)0x7fff001fef65 = t297;
    *(uint8_t*)0x7fff001fef64 = t298;
    *(uint8_t*)0x7fff001fef63 = t299;
    *(uint8_t*)0x7fff001fef62 = t300;
    *(uint8_t*)0x7fff001fef61 = t301;
    *(uint64_t*)0x7fff001fef60 = v6141;

    // 0x1429acfb4: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t302;
    *(uint8_t*)0x7fff001fefb6 = t303;
    *(uint8_t*)0x7fff001fefb5 = t304;
    *(uint8_t*)0x7fff001fefb4 = t305;
    *(uint8_t*)0x7fff001fefb3 = t306;
    *(uint8_t*)0x7fff001fefb2 = t307;
    *(uint8_t*)0x7fff001fefb1 = t308;
    *(uint64_t*)0x7fff001fefb0 = v6188;

    // 0x1429ad044: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t309;
    *(uint8_t*)0x7fff001fefde = t310;
    *(uint8_t*)0x7fff001fefdd = t311;
    *(uint8_t*)0x7fff001fefdc = t312;
    *(uint8_t*)0x7fff001fefdb = t313;
    *(uint8_t*)0x7fff001fefda = t314;
    *(uint8_t*)0x7fff001fefd9 = t315;
    *(uint64_t*)0x7fff001fefd8 = v6353;

    // 0x140474b6e: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0x4b;
    *(uint64_t*)0x7fff001fee38 = 0x140474b73;

    // 0x140474b7b: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0x4b;
    *(uint64_t*)0x7fff001feff8 = 0x140474b7f;

    // 0xe19d4d24663fe5ca: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = 0x32;
```
