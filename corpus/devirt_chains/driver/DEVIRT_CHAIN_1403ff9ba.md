# Devirtualized pseudocode — chain driver_1403ff9ba

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ff9ba` |
| seed | `0xca617fab6e3f697b` |
| insns_emulated | `4000` |
| expected_insns | `728` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x515a08d09627bc80` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 704 |
| raw mem_writes | 7302 |
| stmts after lifting | 8006 |
| constant-only writes before fold | 7373 |
| constant-only writes after fold  | 7373 |
| byte-stores coalesced | 80 |
| stmts killed by DCE | 6841 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.21 |

## Final register state (meta.final_regs)

```
   rax = 0x515a08d09627a36c
   rcx = 0x1403374a0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x515a08d09627bc82
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3464)
    t2 = zext<?>(v3467)
    t3 = zext<?>(v3475)
    t4 = zext<?>(v3478)
    t5 = (v3486 >> 0x19)
    t6 = zext<?>(v3506)
    t7 = zext<?>(v3509)
    t8 = zext<?>(v3525)
    t9 = zext<?>(v3534)
   t10 = (v3526 << 0x19)
   t11 = (v3479 | v3542)
   t12 = (v3556 >> 0x32)
   t13 = concat(extract<63:16>(v3558), (extract<15:0>(v3558) + zext<?>(v3567)))
   t14 = zext<?>(v3582)
   t15 = (v3583 << 0x32)
   t16 = (v3592 & v3549)
   t17 = (v3594 | v3585)
   t18 = concat(extract<63:8>(v3510), 0x0)
   t19 = (v3676 - v3608)
   t20 = (v3688 ^ v3686)
   t21 = (v3690 * v3686)
   t22 = (v3701 >> 0x3c)
   t23 = (v3710 >> 0x20)
   t24 = (v3712 >> (zext<64>(extract<7:0>(v3703)) & 0x3f))
   t25 = (v3719 ^ v3697)
   t26 = (v3743 * v3686)
   t27 = (v3758 ^ v3756)
   t28 = (v3760 * v3756)
   t29 = (v3771 >> 0x3c)
   t30 = (v3780 >> 0x20)
   t31 = (v3782 >> (zext<64>(extract<7:0>(v3773)) & 0x3f))
   t32 = (v3789 ^ v3767)
   t33 = (v3805 ^ v3803)
   t34 = (v3807 * v3803)
   t35 = (v3818 >> 0x3c)
   t36 = (v3827 >> 0x20)
   t37 = (v3829 >> (zext<64>(extract<7:0>(v3820)) & 0x3f))
   t38 = (v3796 * v3756)
   t39 = (v3836 ^ v3814)
   t40 = (v3847 * v3803)
   t41 = (v3854 ^ v3843)
   t42 = (v3867 ^ v3865)
   t43 = (v3869 * v3865)
   t44 = (v3880 >> 0x3c)
   t45 = (v3889 >> 0x20)
   t46 = (v3891 >> (zext<64>(extract<7:0>(v3882)) & 0x3f))
   t47 = (v3905 ^ v3858)
   t48 = (v3898 ^ v3876)
   t49 = (v3914 * v3865)
   t50 = (v3921 ^ v3843)
   t51 = (v3932 ^ v3925)
   t52 = (v3754 ^ v3843)
   t53 = (v3959 + v3941)
   t54 = (v3934 | v3907)
   t55 = concat(0x0, ((v3981 == 1) ? 0x1 : 0x0))
   t56 = (v3651 ^ v3985)
   t57 = (v3987 * v3985)
   t58 = (v3998 >> 0x3c)
   t59 = (v4007 >> 0x20)
   t60 = (v4009 >> (zext<64>(extract<7:0>(v4000)) & 0x3f))
   t61 = (v4016 ^ v3994)
   t62 = (v4023 * v3985)
   t63 = (v4030 ^ v3843)
   t64 = concat(0x0, ((v4049 == 1) ? 0x1 : 0x0))
   t65 = zext<?>(v4055)
   t66 = (v3961 * v4063)
   t67 = (v4289 - v4263)
   t68 = (v4492 - v4484)
   t69 = (v4502 + v4494)
   t70 = (v4516 ^ v4514)
   t71 = (v4518 * v4514)
   t72 = (v4529 >> 0x3c)
   t73 = (v4538 >> 0x20)
   t74 = (v4540 >> (zext<64>(extract<7:0>(v4531)) & 0x3f))
   t75 = (v4547 ^ v4525)
   t76 = (v4566 * v4514)
   t77 = (v4579 ^ v4577)
   t78 = (v4581 * v4577)
   t79 = (v4592 >> 0x3c)
   t80 = (v4601 >> 0x20)
   t81 = (v4603 >> (zext<64>(extract<7:0>(v4594)) & 0x3f))
   t82 = (v4610 ^ v4588)
   t83 = (v4617 * v4577)
   t84 = (v4573 ^ v4624)
   t85 = (v4637 ^ v4635)
   t86 = (v4639 * v4635)
   t87 = (v4650 >> 0x3c)
   t88 = (v4659 >> 0x20)
   t89 = (v4661 >> (zext<64>(extract<7:0>(v4652)) & 0x3f))
   t90 = (v4675 ^ v4628)
   t91 = (v4668 ^ v4646)
   t92 = (v4697 * v4635)
   t93 = (v4704 ^ v4624)
   t94 = (v4715 ^ v4708)
   t95 = (v4748 - v4558)
   t96 = (v4777 | v4724)
   t97 = concat(extract<63:8>(v4684), ((v4784 == 1) ? 0x1 : 0x0))
   t98 = (v4801 ^ v4788)
   t99 = (v4803 * v4788)
  t100 = (v4814 >> 0x3c)
  t101 = (v4823 >> 0x20)
  t102 = (v4825 >> (zext<64>(extract<7:0>(v4816)) & 0x3f))
  t103 = (v4832 ^ v4810)
  t104 = (v4839 * v4788)
  t105 = concat(extract<63:8>(v4684), 0x0)
  t106 = (v4846 ^ v4624)
  t107 = (v4864 ^ v4857)
  t108 = concat(0x0, ((v4871 == 1) ? 0x1 : 0x0))
  t109 = (v4512 ^ v4910)
  t110 = (v4912 * v4910)
  t111 = (v4923 >> 0x3c)
  t112 = (v4932 >> 0x20)
  t113 = (v4934 >> (zext<64>(extract<7:0>(v4925)) & 0x3f))
  t114 = (v4941 ^ v4919)
  t115 = (v4948 * v4910)
  t116 = (v4955 ^ v4624)
  t117 = (v4959 - v4558)
  t118 = (v4995 + v4974)
  t119 = (v5463 - v4558)
  t120 = (v5504 + v5496)
  t121 = (v4558 + v5297)
  t122 = (v5546 + v5538)
  t123 = (v5579 - v5581)
  t124 = (v5583 - v5572)
  t125 = (v5599 + v5591)
  t126 = (v5788 | v4717)
  t127 = (v5790 | v4677)
  t128 = concat(0x1403374, ((v5827 == 0) ? 0x1 : 0x0))
  t129 = concat(0x1403374, (((v5827 == 0) ? 0x1 : 0x0) | 0x1))
  t130 = concat(0x1403374, ((((v5827 == 0) ? 0x1 : 0x0) | 0x1) & 0xb7))
  t131 = zext<?>(v5881)
  t132 = (v5884 * v5805)
  t133 = (v5914 + v5916)
  t134 = (v5926 - v5918)
  t135 = -(v5950)
  t136 = (v5960 - v5962)
  t137 = (v5972 + v5964)
  t138 = (v5996 + v5988)
  t139 = (v5942 + v5962)
  t140 = (v6028 + v6020)
  t141 = (v6099 * v6101)
  t142 = (v6107 * v6101)
  t143 = (v6113 + v6109)
  t144 = (v6135 + v6127)
  t145 = (v6149 + v6157)
  t146 = (v6173 + v6165)
  t147 = (v6157 + v6187)
  t148 = (v6215 + v6207)
  t149 = (v6103 + v5916)
  t150 = (v6277 + v5560)
  t151 = (v6293 + v6285)
  t152 = extract<63:56>(v2048)
  t153 = extract<55:48>(v2048)
  t154 = extract<47:40>(v2048)
  t155 = extract<39:32>(v2048)
  t156 = extract<31:24>(v2048)
  t157 = extract<23:16>(v2048)
  t158 = extract<15:8>(v2048)
  t159 = extract<63:56>(v2050)
  t160 = extract<55:48>(v2050)
  t161 = extract<47:40>(v2050)
  t162 = extract<39:32>(v2050)
  t163 = extract<31:24>(v2050)
  t164 = extract<23:16>(v2050)
  t165 = extract<15:8>(v2050)
  t166 = extract<63:56>(v2054)
  t167 = extract<55:48>(v2054)
  t168 = extract<47:40>(v2054)
  t169 = extract<39:32>(v2054)
  t170 = extract<31:24>(v2054)
  t171 = extract<23:16>(v2054)
  t172 = extract<15:8>(v2054)
  t173 = extract<63:56>(v2058)
  t174 = extract<55:48>(v2058)
  t175 = extract<47:40>(v2058)
  t176 = extract<39:32>(v2058)
  t177 = extract<31:24>(v2058)
  t178 = extract<23:16>(v2058)
  t179 = extract<15:8>(v2058)
  t180 = extract<63:56>(v2056)
  t181 = extract<55:48>(v2056)
  t182 = extract<47:40>(v2056)
  t183 = extract<39:32>(v2056)
  t184 = extract<31:24>(v2056)
  t185 = extract<23:16>(v2056)
  t186 = extract<15:8>(v2056)
  t187 = extract<63:56>(v2051)
  t188 = extract<55:48>(v2051)
  t189 = extract<47:40>(v2051)
  t190 = extract<39:32>(v2051)
  t191 = extract<31:24>(v2051)
  t192 = extract<23:16>(v2051)
  t193 = extract<15:8>(v2051)
  t194 = extract<63:56>(v2053)
  t195 = extract<55:48>(v2053)
  t196 = extract<47:40>(v2053)
  t197 = extract<39:32>(v2053)
  t198 = extract<31:24>(v2053)
  t199 = extract<23:16>(v2053)
  t200 = extract<15:8>(v2053)
  t201 = extract<63:56>(v2055)
  t202 = extract<55:48>(v2055)
  t203 = extract<47:40>(v2055)
  t204 = extract<39:32>(v2055)
  t205 = extract<31:24>(v2055)
  t206 = extract<23:16>(v2055)
  t207 = extract<15:8>(v2055)
  t208 = extract<63:56>(v2057)
  t209 = extract<55:48>(v2057)
  t210 = extract<47:40>(v2057)
  t211 = extract<39:32>(v2057)
  t212 = extract<31:24>(v2057)
  t213 = extract<23:16>(v2057)
  t214 = extract<15:8>(v2057)
  t215 = extract<63:56>(v2403)
  t216 = extract<55:48>(v2403)
  t217 = extract<47:40>(v2403)
  t218 = extract<39:32>(v2403)
  t219 = extract<31:24>(v2403)
  t220 = extract<23:16>(v2403)
  t221 = extract<15:8>(v2403)
  t222 = extract<63:56>(v2059)
  t223 = extract<55:48>(v2059)
  t224 = extract<47:40>(v2059)
  t225 = extract<39:32>(v2059)
  t226 = extract<31:24>(v2059)
  t227 = extract<23:16>(v2059)
  t228 = extract<15:8>(v2059)
  t229 = extract<63:56>(v2049)
  t230 = extract<55:48>(v2049)
  t231 = extract<47:40>(v2049)
  t232 = extract<39:32>(v2049)
  t233 = extract<31:24>(v2049)
  t234 = extract<23:16>(v2049)
  t235 = extract<15:8>(v2049)
  t236 = extract<31:0>(v3410)
  t237 = (v3464 & 0x1ffffff)
  t238 = extract<31:0>((0x18 + v3410))
  t239 = (v3475 & 0x1ffffff)
  t240 = extract<63:56>(v3410)
  t241 = extract<55:48>(v3410)
  t242 = extract<47:40>(v3410)
  t243 = extract<39:32>(v3410)
  t244 = extract<31:24>(v3410)
  t245 = extract<23:16>(v3410)
  t246 = extract<15:8>(v3410)
  t247 = extract<31:0>(v3499)
  t248 = (v3506 & 0x1ffffff)
  t249 = (v3478 - v3467)
  t250 = (extract<31:0>(v3499) + zext<?>(v3519))
  t251 = (0x1ffffff & v3525)
  t252 = (v3534 - v3509)
  t253 = (extract<15:0>(v3558) + zext<?>(v3567))
  t254 = zext<?>(v3581)
  t255 = extract<63:56>(v3601)
  t256 = extract<55:48>(v3601)
  t257 = extract<47:40>(v3601)
  t258 = extract<39:32>(v3601)
  t259 = extract<31:24>(v3601)
  t260 = extract<23:16>(v3601)
  t261 = extract<15:8>(v3601)
  t262 = extract<63:56>(v3728)
  t263 = extract<55:48>(v3728)
  t264 = extract<47:40>(v3728)
  t265 = extract<39:32>(v3728)
  t266 = extract<31:24>(v3728)
  t267 = extract<23:16>(v3728)
  t268 = extract<15:8>(v3728)
  t269 = extract<63:56>(v3941)
  t270 = extract<55:48>(v3941)
  t271 = extract<47:40>(v3941)
  t272 = extract<39:32>(v3941)
  t273 = extract<31:24>(v3941)
  t274 = extract<23:16>(v3941)
  t275 = extract<15:8>(v3941)
  t276 = (v4034 - v4041)
  t277 = (extract<31:0>(v4053) & extract<31:0>(v3983))
  t278 = extract<63:56>(v4056)
  t279 = extract<55:48>(v4056)
  t280 = extract<47:40>(v4056)
  t281 = extract<39:32>(v4056)
  t282 = extract<31:24>(v4055)
  t283 = extract<23:16>(v4055)
  t284 = extract<15:8>(v4055)
  t285 = extract<63:56>(v4677)
  t286 = extract<55:48>(v4677)
  t287 = extract<47:40>(v4677)
  t288 = extract<39:32>(v4677)
  t289 = extract<31:24>(v4677)
  t290 = extract<23:16>(v4677)
  t291 = extract<15:8>(v4677)
  t292 = extract<63:56>(v4717)
  t293 = extract<55:48>(v4717)
  t294 = extract<47:40>(v4717)
  t295 = extract<39:32>(v4717)
  t296 = extract<31:24>(v4717)
  t297 = extract<23:16>(v4717)
  t298 = extract<15:8>(v4717)
  t299 = extract<63:56>(v4512)
  t300 = extract<55:48>(v4512)
  t301 = extract<47:40>(v4512)
  t302 = extract<39:32>(v4512)
  t303 = extract<31:24>(v4512)
  t304 = extract<23:16>(v4512)
  t305 = extract<15:8>(v4512)
  t306 = extract<63:56>(v4866)
  t307 = extract<55:48>(v4866)
  t308 = extract<47:40>(v4866)
  t309 = extract<39:32>(v4866)
  t310 = extract<31:24>(v4866)
  t311 = extract<23:16>(v4866)
  t312 = extract<15:8>(v4866)
  t313 = extract<63:56>(v5560)
  t314 = extract<55:48>(v5560)
  t315 = extract<47:40>(v5560)
  t316 = extract<39:32>(v5560)
  t317 = extract<31:24>(v5560)
  t318 = extract<23:16>(v5560)
  t319 = extract<15:8>(v5560)
  t320 = ((((v5827 == 0) ? 0x1 : 0x0) | 0x1) & 0xb7)
  t321 = zext<?>(v5880)
  t322 = extract<63:56>(v5895)
  t323 = extract<55:48>(v5895)
  t324 = extract<47:40>(v5895)
  t325 = extract<39:32>(v5895)
  t326 = extract<31:24>(v5895)
  t327 = extract<23:16>(v5895)
  t328 = extract<15:8>(v5895)
  t329 = extract<63:56>(v6038)
  t330 = extract<55:48>(v6038)
  t331 = extract<47:40>(v6038)
  t332 = extract<39:32>(v6038)
  t333 = extract<31:24>(v6038)
  t334 = extract<23:16>(v6038)
  t335 = extract<15:8>(v6038)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14018e8e1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14257bda9: mov rbp, rsp
    rbp = v2770;

    // 0x14257bdb3: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x14257bdde: mov r8, rdx
    r8 = v2831;

    // 0x14257bded: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x14257be10: add rdi, rax
    rdi = v2846;

    // 0x14257be1c: mov r13, rdx
    r13 = v2854;

    // 0x14257be30: mov rcx, r9
    rcx = v2914;

    // 0x14257be3b: mov r12, rdx
    r12 = v2854;

    // 0x14257be50: mov rax, r10
    rax = v2965;

    // 0x14257be57: add rax, r8
    rax = v2910;

    // 0x14257be5a: mov r14, rax
    r14 = v2978;

    // 0x14257be5d: add rax, rcx
    rax = v2920;

    // 0x14257bece: mov r9, r15
    r9 = v3005;

    // 0x14257bf50: mov r13, qword ptr [rbp - 0x20]
    r13 = v2673;

    // 0x14257bf54: mov r9, qword ptr [r13 + 8]
    r9 = v2048;

    // 0x14257bf7d: mov edx, r9d
    rdx = t1;

    // 0x14257bf80: and edx, ecx
    rdx = t2;

    // 0x14257bf82: lea eax, [r9 + 0x18]
    rax = t3;

    // 0x14257bf86: and eax, ecx
    rax = t4;

    // 0x14257bf88: mov rdi, r9
    rdi = v3410;

    // 0x14257bf92: shr rdi, 0x19
    rdi = t5;

    // 0x14257bf96: mov ebx, edi
    rbx = t6;

    // 0x14257bf98: and ebx, ecx
    rbx = t7;

    // 0x14257bf9c: adc edi, 0
    rdi = t8;

    // 0x14257bf9f: and ecx, edi
    rcx = t9;

    // 0x14257bfa1: shl rdi, 0x19
    rdi = t10;

    // 0x14257bfa5: or rax, rdi
    rax = t11;

    // 0x14257bfa8: mov rdx, r9
    rdx = v3410;

    // 0x14257bfab: shr rdx, 0x32
    rdx = t12;

    // 0x14257bfb1: adc dx, 0
    rdx = t13;

    // 0x14257bfb5: movzx ecx, dx
    rcx = t14;

    // 0x14257bfb8: shl rcx, 0x32
    rcx = t15;

    // 0x14257bfc6: and rdx, rax
    rdx = t16;

    // 0x14257bfc9: or rdx, rcx
    rdx = t17;

    // 0x14257bfcc: mov rcx, rdx
    rcx = v3601;

    // 0x14257bfe0: mov r14, qword ptr [rbp - 0x38]
    r14 = v2792;

    // 0x14257bfe7: seta bl
    rbx = t18;

    // 0x14257bffe: mov rdx, qword ptr [r13 + 0x158]
    rdx = v2059;

    // 0x14257c021: sub rsi, rcx
    rsi = t19;

    // 0x14257c02e: mov r8, rdx
    r8 = v3651;

    // 0x14257c031: xor r8, rdi
    r8 = t20;

    // 0x14257c034: imul r8, rdi
    r8 = t21;

    // 0x14257c038: mov rcx, r8
    rcx = v3697;

    // 0x14257c03b: shr rcx, 0x3c
    rcx = t22;

    // 0x14257c03f: mov r9, r8
    r9 = v3697;

    // 0x14257c042: shr r9, 0x20
    r9 = t23;

    // 0x14257c046: shr r9, cl
    r9 = t24;

    // 0x14257c04c: imul rsi, rax
    rsi = v3678;

    // 0x14257c057: xor r9, r8
    r9 = t25;

    // 0x14257c05a: imul r9, rdi
    r9 = t26;

    // 0x14257c05e: mov rsi, r9
    rsi = v3750;

    // 0x14257c06b: mov r8, rdx
    r8 = v3651;

    // 0x14257c06e: xor r8, rax
    r8 = t27;

    // 0x14257c071: imul r8, rax
    r8 = t28;

    // 0x14257c075: mov rcx, r8
    rcx = v3767;

    // 0x14257c078: shr rcx, 0x3c
    rcx = t29;

    // 0x14257c07c: mov rdi, r8
    rdi = v3767;

    // 0x14257c07f: shr rdi, 0x20
    rdi = t30;

    // 0x14257c083: shr rdi, cl
    rdi = t31;

    // 0x14257c086: xor rdi, r8
    rdi = t32;

    // 0x14257c093: mov r11, rdx
    r11 = v3651;

    // 0x14257c096: xor r11, r9
    r11 = t33;

    // 0x14257c099: imul r11, r9
    r11 = t34;

    // 0x14257c09d: mov rcx, r11
    rcx = v3814;

    // 0x14257c0a0: shr rcx, 0x3c
    rcx = t35;

    // 0x14257c0a4: mov r8, r11
    r8 = v3814;

    // 0x14257c0a7: shr r8, 0x20
    r8 = t36;

    // 0x14257c0ab: shr r8, cl
    r8 = t37;

    // 0x14257c0ae: imul rdi, rax
    rdi = t38;

    // 0x14257c0b2: xor r8, r11
    r8 = t39;

    // 0x14257c0b5: imul r8, r9
    r8 = t40;

    // 0x14257c0b9: xor r8, rdi
    r8 = t41;

    // 0x14257c0c6: mov r9, rdx
    r9 = v3651;

    // 0x14257c0c9: xor r9, rax
    r9 = t42;

    // 0x14257c0cc: imul r9, rax
    r9 = t43;

    // 0x14257c0d0: mov rcx, r9
    rcx = v3876;

    // 0x14257c0d3: shr rcx, 0x3c
    rcx = t44;

    // 0x14257c0d7: mov r11, r9
    r11 = v3876;

    // 0x14257c0da: shr r11, 0x20
    r11 = t45;

    // 0x14257c0de: shr r11, cl
    r11 = t46;

    // 0x14257c0eb: xor rcx, r8
    rcx = t47;

    // 0x14257c0ee: xor r11, r9
    r11 = t48;

    // 0x14257c0f1: imul r11, rax
    r11 = t49;

    // 0x14257c0f5: xor r11, rdi
    r11 = t50;

    // 0x14257c102: xor r8, r11
    r8 = t51;

    // 0x14257c105: xor rsi, rdi
    rsi = t52;

    // 0x14257c119: add rax, rsi
    rax = t53;

    // 0x14257c11e: or r8, rcx
    r8 = t54;

    // 0x14257c121: sete bl
    rbx = t55;

    // 0x14257c12e: xor rdx, r8
    rdx = t56;

    // 0x14257c131: imul rdx, r8
    rdx = t57;

    // 0x14257c135: mov rcx, rdx
    rcx = v3994;

    // 0x14257c138: shr rcx, 0x3c
    rcx = t58;

    // 0x14257c13c: mov r9, rdx
    r9 = v3994;

    // 0x14257c13f: shr r9, 0x20
    r9 = t59;

    // 0x14257c143: shr r9, cl
    r9 = t60;

    // 0x14257c146: xor r9, rdx
    r9 = t61;

    // 0x14257c149: imul r9, r8
    r9 = t62;

    // 0x14257c14d: xor r9, rdi
    r9 = t63;

    // 0x14257c162: sete cl
    rcx = t64;

    // 0x14257c165: and ecx, ebx
    rcx = t65;

    // 0x14257c167: mov r10, rcx
    r10 = v4056;

    // 0x14257c17b: mov r12, qword ptr [rbp - 0x78]
    r12 = v2854;

    // 0x14257c17f: mov r8, r12
    r8 = v4078;

    // 0x14257c182: xor r8, rdi
    r8 = v4076;

    // 0x14257c189: mov rcx, r8
    rcx = v4089;

    // 0x14257c190: mov rdx, r8
    rdx = v4089;

    // 0x14257c1a4: mov r11, r12
    r11 = v4078;

    // 0x14257c1a7: xor r11, r9
    r11 = v4118;

    // 0x14257c1ae: mov rcx, r11
    rcx = v4129;

    // 0x14257c1b5: mov rbx, r11
    rbx = v4129;

    // 0x14257c1e7: mov r9, r12
    r9 = v4078;

    // 0x14257c1ea: xor r9, rdi
    r9 = v4196;

    // 0x14257c1f1: mov rcx, r9
    rcx = v4207;

    // 0x14257c1f8: mov r11, r9
    r11 = v4207;

    // 0x14257c219: imul rax, r10
    rax = t66;

    // 0x14257c220: mov r10, qword ptr [rbp - 0x10]
    r10 = v2831;

    // 0x14257c238: sub rdi, rax
    rdi = t67;

    // 0x14257c24f: mov r9, r12
    r9 = v4078;

    // 0x14257c252: xor r9, r8
    r9 = v4312;

    // 0x14257c259: mov rcx, r9
    rcx = v4323;

    // 0x14257c260: mov r11, r9
    r11 = v4323;

    // 0x14257c271: mov r8, r10
    r8 = v4269;

    // 0x14257c296: mov r11, rsi
    r11 = v4395;

    // 0x14257c2a7: mov r8, r12
    r8 = v4078;

    // 0x14257c2aa: xor r8, rsi
    r8 = v4415;

    // 0x14257c2b1: mov rcx, r8
    rcx = v4426;

    // 0x14257c2b8: mov r9, r8
    r9 = v4426;

    // 0x14257c2bf: shr r9, cl
    r9 = v4441;

    // 0x14257c2d3: add rdi, rax
    rdi = v4263;

    // 0x14257c2d6: mov rax, r9
    rax = v4466;

    // 0x14257c2d9: sub rax, rdi
    rax = t68;

    // 0x14257c2e6: add r9, rax
    r9 = t69;

    // 0x14257c2e9: mov r10, qword ptr [r13 + 0x170]
    r10 = v2049;

    // 0x14257c2fa: mov r8, r10
    r8 = v4512;

    // 0x14257c2fd: xor r8, rax
    r8 = t70;

    // 0x14257c300: imul r8, rax
    r8 = t71;

    // 0x14257c304: mov rcx, r8
    rcx = v4525;

    // 0x14257c307: shr rcx, 0x3c
    rcx = t72;

    // 0x14257c30b: mov rsi, r8
    rsi = v4525;

    // 0x14257c30e: shr rsi, 0x20
    rsi = t73;

    // 0x14257c312: shr rsi, cl
    rsi = t74;

    // 0x14257c319: add r9, rdi
    r9 = v4484;

    // 0x14257c31c: xor rsi, r8
    rsi = t75;

    // 0x14257c31f: imul rsi, rax
    rsi = t76;

    // 0x14257c32d: mov r8, r10
    r8 = v4512;

    // 0x14257c330: xor r8, rdi
    r8 = t77;

    // 0x14257c333: imul r8, rdi
    r8 = t78;

    // 0x14257c337: mov rcx, r8
    rcx = v4588;

    // 0x14257c33a: shr rcx, 0x3c
    rcx = t79;

    // 0x14257c33e: mov rax, r8
    rax = v4588;

    // 0x14257c341: shr rax, 0x20
    rax = t80;

    // 0x14257c345: shr rax, cl
    rax = t81;

    // 0x14257c348: xor rax, r8
    rax = t82;

    // 0x14257c34b: imul rax, rdi
    rax = t83;

    // 0x14257c34f: xor rsi, rax
    rsi = t84;

    // 0x14257c35c: mov r8, r10
    r8 = v4512;

    // 0x14257c35f: xor r8, rdi
    r8 = t85;

    // 0x14257c362: imul r8, rdi
    r8 = t86;

    // 0x14257c366: mov rcx, r8
    rcx = v4646;

    // 0x14257c369: shr rcx, 0x3c
    rcx = t87;

    // 0x14257c36d: mov r11, r8
    r11 = v4646;

    // 0x14257c370: shr r11, 0x20
    r11 = t88;

    // 0x14257c374: shr r11, cl
    r11 = t89;

    // 0x14257c381: xor rcx, rsi
    rcx = t90;

    // 0x14257c384: mov rsi, rcx
    rsi = v4677;

    // 0x14257c38e: xor r11, r8
    r11 = t91;

    // 0x14257c391: imul r11, rdi
    r11 = t92;

    // 0x14257c395: xor r11, rax
    r11 = t93;

    // 0x14257c3a2: xor rcx, r11
    rcx = t94;

    // 0x14257c3a5: mov rdi, rcx
    rdi = v4717;

    // 0x14257c3ac: mov rbx, r14
    rbx = v3623;

    // 0x14257c3be: sub r13, r9
    r13 = t95;

    // 0x14257c3c8: mov r8, r13
    r8 = v4750;

    // 0x14257c3cf: mov rcx, rsi
    rcx = v4684;

    // 0x14257c3d2: or rcx, rdi
    rcx = t96;

    // 0x14257c3d5: sete sil
    rsi = t97;

    // 0x14257c3e7: mov r11, r10
    r11 = v4512;

    // 0x14257c3ea: xor r11, rdi
    r11 = t98;

    // 0x14257c3ed: imul r11, rdi
    r11 = t99;

    // 0x14257c3f1: mov rcx, r11
    rcx = v4810;

    // 0x14257c3f4: shr rcx, 0x3c
    rcx = t100;

    // 0x14257c3f8: mov r14, r11
    r14 = v4810;

    // 0x14257c3fb: shr r14, 0x20
    r14 = t101;

    // 0x14257c3ff: shr r14, cl
    r14 = t102;

    // 0x14257c402: xor r14, r11
    r14 = t103;

    // 0x14257c405: imul r14, rdi
    r14 = t104;

    // 0x14257c409: and sil, r15b
    rsi = t105;

    // 0x14257c40c: xor r14, rax
    r14 = t106;

    // 0x14257c419: xor rcx, r14
    rcx = t107;

    // 0x14257c425: sete dl
    rdx = t108;

    // 0x14257c42e: mov r11, rdx
    r11 = v4890;

    // 0x14257c43f: xor r10, rsi
    r10 = t109;

    // 0x14257c442: imul r10, rsi
    r10 = t110;

    // 0x14257c446: mov rcx, r10
    rcx = v4919;

    // 0x14257c449: shr rcx, 0x3c
    rcx = t111;

    // 0x14257c44d: mov r14, r10
    r14 = v4919;

    // 0x14257c450: shr r14, 0x20
    r14 = t112;

    // 0x14257c454: shr r14, cl
    r14 = t113;

    // 0x14257c457: xor r14, r10
    r14 = t114;

    // 0x14257c45a: imul r14, rsi
    r14 = t115;

    // 0x14257c45e: xor r14, rax
    r14 = t116;

    // 0x14257c461: sub r14, r9
    r14 = t117;

    // 0x14257c464: sub r14, r8
    r14 = v4966;

    // 0x14257c467: mov r15, r8
    r15 = v4773;

    // 0x14257c478: add r8, r14
    r8 = t118;

    // 0x14257c485: mov rdx, r12
    rdx = v4078;

    // 0x14257c488: mov rax, r12
    rax = v4078;

    // 0x14257c48b: xor rax, r14
    rax = v5005;

    // 0x14257c492: mov rcx, rax
    rcx = v5018;

    // 0x14257c499: mov rdi, rax
    rdi = v5018;

    // 0x14257c4a0: shr rdi, cl
    rdi = v5033;

    // 0x14257c4b0: mov rax, rdx
    rax = v5007;

    // 0x14257c4b3: mov rsi, rdx
    rsi = v5007;

    // 0x14257c4b6: xor rax, r12
    rax = v5054;

    // 0x14257c4bd: mov rcx, rax
    rcx = v5067;

    // 0x14257c4c4: mov rdx, rax
    rdx = v5067;

    // 0x14257c4e6: mov r14, rsi
    r14 = v5058;

    // 0x14257c4e9: mov r10, rsi
    r10 = v5058;

    // 0x14257c4ec: xor r14, rax
    r14 = v5118;

    // 0x14257c4f3: mov rcx, r14
    rcx = v5131;

    // 0x14257c4fa: mov r12, r14
    r12 = v5131;

    // 0x14257c535: sub r13, r15
    r13 = v4750;

    // 0x14257c538: sub r13, r8
    r13 = v5211;

    // 0x14257c558: mov r11, r10
    r11 = v5122;

    // 0x14257c55b: mov r15, r10
    r15 = v5122;

    // 0x14257c55e: xor r11, rax
    r11 = v5253;

    // 0x14257c565: mov rcx, r11
    rcx = v5266;

    // 0x14257c56c: mov rdi, r11
    rdi = v5266;

    // 0x14257c576: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2673;

    // 0x14257c57a: mov r10, qword ptr [rcx]
    r10 = v2710;

    // 0x14257c581: mov rcx, qword ptr [rcx + 0xc0]
    rcx = v2390;

    // 0x14257c596: mov r14, qword ptr [rbp - 0x18]
    r14 = v2880;

    // 0x14257c59a: mov rbx, qword ptr [rbp - 0x48]
    rbx = v3444;

    // 0x14257c5bf: mov rax, qword ptr [rbp - 0xb8]
    rax = v3601;

    // 0x14257c5c6: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3728;

    // 0x14257c5ea: mov r14, r15
    r14 = v5257;

    // 0x14257c5ed: mov rdi, r15
    rdi = v5257;

    // 0x14257c5f0: xor rdi, rax
    rdi = v5410;

    // 0x14257c5f7: mov rcx, rdi
    rcx = v5423;

    // 0x14257c5fe: mov r12, rdi
    r12 = v5423;

    // 0x14257c612: sub r12, r9
    r12 = t119;

    // 0x14257c615: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4773;

    // 0x14257c619: sub r12, rcx
    r12 = v5470;

    // 0x14257c61c: sub r12, r8
    r12 = v5480;

    // 0x14257c61f: sub r12, r13
    r12 = v5488;

    // 0x14257c62c: add rax, r12
    rax = t120;

    // 0x14257c62f: add r9, r10
    r9 = t121;

    // 0x14257c632: add r9, rcx
    r9 = v5514;

    // 0x14257c635: add r9, r8
    r9 = v5522;

    // 0x14257c638: add r9, r13
    r9 = v5530;

    // 0x14257c645: add r13, r9
    r13 = t122;

    // 0x14257c64c: add r13, rax
    r13 = v5548;

    // 0x14257c659: mov rbx, qword ptr [rbp - 0x38]
    rbx = v2792;

    // 0x14257c660: mov rax, qword ptr [rbp - 0xc0]
    rax = v3410;

    // 0x14257c667: mov r9, qword ptr [rbp - 0x28]
    r9 = v5310;

    // 0x14257c66b: sub rax, r9
    rax = t123;

    // 0x14257c66e: sub rax, rdi
    rax = t124;

    // 0x14257c67b: add rdx, rax
    rdx = t125;

    // 0x14257c67e: mov rax, qword ptr [rbp - 0x58]
    rax = v5227;

    // 0x14257c682: mov rcx, rax
    rcx = v5609;

    // 0x14257c685: mov r12, qword ptr [rbp - 0x40]
    r12 = v4758;

    // 0x14257c689: or rcx, r12
    rcx = v5613;

    // 0x14257c68c: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4395;

    // 0x14257c690: mov r10, qword ptr [rbp - 0x98]
    r10 = v4271;

    // 0x14257c697: or rsi, r10
    rsi = v5624;

    // 0x14257c69a: mov r8, rcx
    r8 = v5615;

    // 0x14257c69d: or r8, r11
    r8 = v5403;

    // 0x14257c6a0: or r8, rsi
    r8 = v5626;

    // 0x14257c6a3: mov r15, qword ptr [rbp - 0x30]
    r15 = v4890;

    // 0x14257c6a7: or r8, r15
    r8 = v5649;

    // 0x14257c6be: add rdx, r8
    rdx = v5672;

    // 0x14257c6cb: mov r8, r14
    r8 = v5412;

    // 0x14257c6d2: mov r14, qword ptr [rbp - 0x48]
    r14 = v3444;

    // 0x14257c6dd: mov r9, r15
    r9 = v5649;

    // 0x14257c6e0: or r9, r12
    r9 = v5613;

    // 0x14257c6e6: sub rdi, rsi
    rdi = v5719;

    // 0x14257c6ed: lea r9, [rsi + r14]
    r9 = v5696;

    // 0x14257c6f1: sub r8, rsi
    r8 = v5698;

    // 0x14257c6f4: add r9, rdi
    r9 = v5739;

    // 0x14257c6f7: sub r8, rdi
    r8 = v5741;

    // 0x14257c6fa: mov rsi, r11
    rsi = v5403;

    // 0x14257c6fd: or rsi, rax
    rsi = v5609;

    // 0x14257c700: mov r15, rax
    r15 = v5609;

    // 0x14257c707: add r8, r9
    r8 = v5749;

    // 0x14257c70a: mov r14, qword ptr [rbp - 0x70]
    r14 = v4866;

    // 0x14257c70e: or r14, qword ptr [rbp - 0x80]
    r14 = t126;

    // 0x14257c717: mov r9, qword ptr [rbp - 0x68]
    r9 = v4512;

    // 0x14257c71b: mov rax, qword ptr [rbp - 0x18]
    rax = v5386;

    // 0x14257c71f: sub r9, rax
    r9 = v5801;

    // 0x14257c728: or r14, qword ptr [rbp - 0x88]
    r14 = t127;

    // 0x14257c72f: mov r12, qword ptr [rbp - 0x20]
    r12 = v2673;

    // 0x14257c744: setne dl
    rdx = t128;

    // 0x14257c747: or dl, bl
    rdx = t129;

    // 0x14257c749: and dl, dil
    rdx = t130;

    // 0x14257c74c: movzx edx, dl
    rdx = t131;

    // 0x14257c74f: or rdx, rsi
    rdx = v5882;

    // 0x14257c752: imul rdx, r9
    rdx = t132;

    // 0x14257c756: add rdx, rax
    rdx = v5891;

    // 0x14257c761: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3941;

    // 0x14257c768: mov r14, qword ptr [rbp - 0x28]
    r14 = v5310;

    // 0x14257c76c: add rsi, r14
    rsi = t133;

    // 0x14257c779: sub rdx, rsi
    rdx = t134;

    // 0x14257c77c: mov r9, r10
    r9 = v5624;

    // 0x14257c783: add rdx, rsi
    rdx = v5918;

    // 0x14257c786: mov rsi, rdx
    rsi = v5942;

    // 0x14257c789: neg rsi
    rsi = t135;

    // 0x14257c78c: mov rdi, rsi
    rdi = v5952;

    // 0x14257c78f: mov rax, qword ptr [rbp - 0x60]
    rax = v5297;

    // 0x14257c793: sub rdi, rax
    rdi = t136;

    // 0x14257c7a0: add r8, rdi
    r8 = t137;

    // 0x14257c7a3: mov r10, qword ptr [rbp - 0x10]
    r10 = v4395;

    // 0x14257c7ab: sub rsi, r8
    rsi = v5952;

    // 0x14257c7b8: add rdi, rsi
    rdi = t138;

    // 0x14257c7bf: add rdx, rax
    rdx = t139;

    // 0x14257c7c2: mov rcx, rax
    rcx = v5962;

    // 0x14257c7c5: add rdx, r8
    rdx = v6010;

    // 0x14257c7d2: add rax, rdx
    rax = t140;

    // 0x14257c7d5: add rax, rdi
    rax = v6030;

    // 0x14257c818: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4056;

    // 0x14257c81f: imul rax, rdx
    rax = t141;

    // 0x14257c82d: imul rsi, rdx
    rsi = t142;

    // 0x14257c83b: add rdx, rsi
    rdx = t143;

    // 0x14257c842: sub rsi, rdx
    rsi = v6109;

    // 0x14257c84f: add r8, rsi
    r8 = t144;

    // 0x14257c856: sub rsi, r8
    rsi = v6127;

    // 0x14257c863: lea r10, [rsi + r9]
    r10 = t145;

    // 0x14257c86c: sub rsi, r10
    rsi = v6149;

    // 0x14257c879: add rdi, rsi
    rdi = t146;

    // 0x14257c881: sub rsi, rdi
    rsi = v6165;

    // 0x14257c884: add r9, rsi
    r9 = t147;

    // 0x14257c88b: sub rsi, r9
    rsi = v6187;

    // 0x14257c898: add rbx, rsi
    rbx = t148;

    // 0x14257c89f: add rax, r14
    rax = t149;

    // 0x14257c8a2: add rax, rdx
    rax = v6229;

    // 0x14257c8a5: add rax, r8
    rax = v6237;

    // 0x14257c8a8: add rax, r10
    rax = v6245;

    // 0x14257c8ab: add rax, rdi
    rax = v6253;

    // 0x14257c8ae: add rax, r9
    rax = v6261;

    // 0x14257c8b1: add rax, rbx
    rax = v6269;

    // 0x14257c8b4: add rax, r13
    rax = t150;

    // 0x14257c8c1: add rcx, rax
    rcx = t151;

    // 0x14257c8cb: pop rbp
    rbp = v2057;

    // 0x1403a0fc2: mov rsp, r12
    rsp = v5829;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5680;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v5780;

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
    rdx = v5895;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403a0fd2: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t152;
    *(uint8_t*)0x7fff001fee4e = t153;
    *(uint8_t*)0x7fff001fee4d = t154;
    *(uint8_t*)0x7fff001fee4c = t155;
    *(uint8_t*)0x7fff001fee4b = t156;
    *(uint8_t*)0x7fff001fee4a = t157;
    *(uint8_t*)0x7fff001fee49 = t158;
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
    *(uint8_t*)0x7fff001fee77 = t159;
    *(uint8_t*)0x7fff001fee76 = t160;
    *(uint8_t*)0x7fff001fee75 = t161;
    *(uint8_t*)0x7fff001fee74 = t162;
    *(uint8_t*)0x7fff001fee73 = t163;
    *(uint8_t*)0x7fff001fee72 = t164;
    *(uint8_t*)0x7fff001fee71 = t165;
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
    *(uint8_t*)0x7fff001fee97 = t166;
    *(uint8_t*)0x7fff001fee96 = t167;
    *(uint8_t*)0x7fff001fee95 = t168;
    *(uint8_t*)0x7fff001fee94 = t169;
    *(uint8_t*)0x7fff001fee93 = t170;
    *(uint8_t*)0x7fff001fee92 = t171;
    *(uint8_t*)0x7fff001fee91 = t172;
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
    *(uint8_t*)0x7fff001feecf = t173;
    *(uint8_t*)0x7fff001feece = t174;
    *(uint8_t*)0x7fff001feecd = t175;
    *(uint8_t*)0x7fff001feecc = t176;
    *(uint8_t*)0x7fff001feecb = t177;
    *(uint8_t*)0x7fff001feeca = t178;
    *(uint8_t*)0x7fff001feec9 = t179;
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
    *(uint8_t*)0x7fff001fee27 = t180;
    *(uint8_t*)0x7fff001fee26 = t181;
    *(uint8_t*)0x7fff001fee25 = t182;
    *(uint8_t*)0x7fff001fee24 = t183;
    *(uint8_t*)0x7fff001fee23 = t184;
    *(uint8_t*)0x7fff001fee22 = t185;
    *(uint8_t*)0x7fff001fee21 = t186;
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
    *(uint8_t*)0x7fff001fef2f = t187;
    *(uint8_t*)0x7fff001fef2e = t188;
    *(uint8_t*)0x7fff001fef2d = t189;
    *(uint8_t*)0x7fff001fef2c = t190;
    *(uint8_t*)0x7fff001fef2b = t191;
    *(uint8_t*)0x7fff001fef2a = t192;
    *(uint8_t*)0x7fff001fef29 = t193;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t194;
    *(uint8_t*)0x7fff001fef3e = t195;
    *(uint8_t*)0x7fff001fef3d = t196;
    *(uint8_t*)0x7fff001fef3c = t197;
    *(uint8_t*)0x7fff001fef3b = t198;
    *(uint8_t*)0x7fff001fef3a = t199;
    *(uint8_t*)0x7fff001fef39 = t200;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t201;
    *(uint8_t*)0x7fff001fef46 = t202;
    *(uint8_t*)0x7fff001fef45 = t203;
    *(uint8_t*)0x7fff001fef44 = t204;
    *(uint8_t*)0x7fff001fef43 = t205;
    *(uint8_t*)0x7fff001fef42 = t206;
    *(uint8_t*)0x7fff001fef41 = t207;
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
    *(uint8_t*)0x7fff001fef67 = t208;
    *(uint8_t*)0x7fff001fef66 = t209;
    *(uint8_t*)0x7fff001fef65 = t210;
    *(uint8_t*)0x7fff001fef64 = t211;
    *(uint8_t*)0x7fff001fef63 = t212;
    *(uint8_t*)0x7fff001fef62 = t213;
    *(uint8_t*)0x7fff001fef61 = t214;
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
    *(uint8_t*)0x7fff001fef97 = t215;
    *(uint8_t*)0x7fff001fef96 = t216;
    *(uint8_t*)0x7fff001fef95 = t217;
    *(uint8_t*)0x7fff001fef94 = t218;
    *(uint8_t*)0x7fff001fef93 = t219;
    *(uint8_t*)0x7fff001fef92 = t220;
    *(uint8_t*)0x7fff001fef91 = t221;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t222;
    *(uint8_t*)0x7fff001fef9e = t223;
    *(uint8_t*)0x7fff001fef9d = t224;
    *(uint8_t*)0x7fff001fef9c = t225;
    *(uint8_t*)0x7fff001fef9b = t226;
    *(uint8_t*)0x7fff001fef9a = t227;
    *(uint8_t*)0x7fff001fef99 = t228;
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
    *(uint8_t*)0x7fff001fefb7 = t229;
    *(uint8_t*)0x7fff001fefb6 = t230;
    *(uint8_t*)0x7fff001fefb5 = t231;
    *(uint8_t*)0x7fff001fefb4 = t232;
    *(uint8_t*)0x7fff001fefb3 = t233;
    *(uint8_t*)0x7fff001fefb2 = t234;
    *(uint8_t*)0x7fff001fefb1 = t235;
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

    // 0x1403ff9d1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14018e8f2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14018e903: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14257bda8: push rbp
    *(uint8_t*)0x7fff001fee37 = t208;
    *(uint8_t*)0x7fff001fee36 = t209;
    *(uint8_t*)0x7fff001fee35 = t210;
    *(uint8_t*)0x7fff001fee34 = t211;
    *(uint8_t*)0x7fff001fee33 = t212;
    *(uint8_t*)0x7fff001fee32 = t213;
    *(uint8_t*)0x7fff001fee31 = t214;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14257bdbb: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x1c;
    *(uint8_t*)0x7fff001fedfe = 0xaf;
    *(uint8_t*)0x7fff001fedfd = 0xa1;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0xf7;
    *(uint8_t*)0x7fff001fedfa = 0x47;
    *(uint8_t*)0x7fff001fedf9 = 0xaf;
    *(uint64_t*)0x7fff001fedf8 = v2792;

    // 0x14257bdd8: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xe8ad18b7786e7610;

    // 0x14257bde1: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2831;

    // 0x14257be13: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2880;

    // 0x14257be37: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x7f;
    *(uint8_t*)0x7fff001fee14 = 0xff;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x1f;
    *(uint8_t*)0x7fff001fee11 = 0xee;
    *(uint64_t*)0x7fff001fee10 = v2673;

    // 0x14257be3e: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v2854;

    // 0x14257be9a: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14257bed8: cmp r8, r14
    *(bytes<0>*)<sym> = v2910;

    // 0x14257bedf: cmp r15, r14
    *(bytes<0>*)<sym> = v3005;

    // 0x14257befe: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0x27a36c;

    // 0x14257bf33: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14257bf49: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0x8d096;

    // 0x14257bf74: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x51;
    *(uint8_t*)0x7fff001fedee = 0x5a;
    *(uint8_t*)0x7fff001feded = 0x8;
    *(uint8_t*)0x7fff001fedec = 0xd0;
    *(uint8_t*)0x7fff001fedeb = 0x96;
    *(uint8_t*)0x7fff001fedea = 0x27;
    *(uint8_t*)0x7fff001fede9 = 0xa3;
    *(uint64_t*)0x7fff001fede8 = v3444;

    // 0x14257bf7d: mov edx, r9d
    *(bytes<0>*)<sym> = t236;

    // 0x14257bf80: and edx, ecx
    *(bytes<0>*)<sym> = t237;

    // 0x14257bf82: lea eax, [r9 + 0x18]
    *(bytes<0>*)<sym> = t238;

    // 0x14257bf86: and eax, ecx
    *(bytes<0>*)<sym> = t239;

    // 0x14257bf8b: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = t240;
    *(uint8_t*)0x7fff001fed76 = t241;
    *(uint8_t*)0x7fff001fed75 = t242;
    *(uint8_t*)0x7fff001fed74 = t243;
    *(uint8_t*)0x7fff001fed73 = t244;
    *(uint8_t*)0x7fff001fed72 = t245;
    *(uint8_t*)0x7fff001fed71 = t246;
    *(uint64_t*)0x7fff001fed70 = v3410;

    // 0x14257bf96: mov ebx, edi
    *(bytes<0>*)<sym> = t247;

    // 0x14257bf98: and ebx, ecx
    *(bytes<0>*)<sym> = t248;

    // 0x14257bf9a: cmp eax, edx
    *(bytes<0>*)<sym> = t249;

    // 0x14257bf9c: adc edi, 0
    *(bytes<0>*)<sym> = t250;

    // 0x14257bf9f: and ecx, edi
    *(bytes<0>*)<sym> = t251;

    // 0x14257bfaf: cmp ecx, ebx
    *(bytes<0>*)<sym> = t252;

    // 0x14257bfb5: movzx ecx, dx
    *(bytes<0>*)<sym> = t253;
    *(bytes<0>*)<sym> = t254;

    // 0x14257bfcf: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t255;
    *(uint8_t*)0x7fff001fed7e = t256;
    *(uint8_t*)0x7fff001fed7d = t257;
    *(uint8_t*)0x7fff001fed7c = t258;
    *(uint8_t*)0x7fff001fed7b = t259;
    *(uint8_t*)0x7fff001fed7a = t260;
    *(uint8_t*)0x7fff001fed79 = t261;
    *(uint64_t*)0x7fff001fed78 = v3601;

    // 0x14257bfe4: cmp r14, rax
    *(bytes<0>*)<sym> = 0x85fc1884f75d9ea0;

    // 0x14257bfea: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14257bff7: cmp r14, rax
    *(bytes<0>*)<sym> = 0x9dbc2130d2115be2;

    // 0x14257c00f: cmp r14, rax
    *(bytes<0>*)<sym> = 0x9dbc2130d2115be1;

    // 0x14257c015: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x14257c050: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t262;
    *(uint8_t*)0x7fff001fed96 = t263;
    *(uint8_t*)0x7fff001fed95 = t264;
    *(uint8_t*)0x7fff001fed94 = t265;
    *(uint8_t*)0x7fff001fed93 = t266;
    *(uint8_t*)0x7fff001fed92 = t267;
    *(uint8_t*)0x7fff001fed91 = t268;
    *(uint64_t*)0x7fff001fed90 = v3728;

    // 0x14257c108: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t269;
    *(uint8_t*)0x7fff001fed86 = t270;
    *(uint8_t*)0x7fff001fed85 = t271;
    *(uint8_t*)0x7fff001fed84 = t272;
    *(uint8_t*)0x7fff001fed83 = t273;
    *(uint8_t*)0x7fff001fed82 = t274;
    *(uint8_t*)0x7fff001fed81 = t275;
    *(uint64_t*)0x7fff001fed80 = v3941;

    // 0x14257c15a: cmp r9, rcx
    *(bytes<0>*)<sym> = t276;

    // 0x14257c165: and ecx, ebx
    *(bytes<0>*)<sym> = t277;

    // 0x14257c16a: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t278;
    *(uint8_t*)0x7fff001fed8e = t279;
    *(uint8_t*)0x7fff001fed8d = t280;
    *(uint8_t*)0x7fff001fed8c = t281;
    *(uint8_t*)0x7fff001fed8b = t282;
    *(uint8_t*)0x7fff001fed8a = t283;
    *(uint8_t*)0x7fff001fed89 = t284;
    *(uint64_t*)0x7fff001fed88 = v4056;

    // 0x14257c227: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4271;

    // 0x14257c284: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x4edd3782b8cfede5;

    // 0x14257c299: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4395;

    // 0x14257c2cc: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x51;
    *(uint8_t*)0x7fff001feda6 = 0x3a;
    *(uint8_t*)0x7fff001feda5 = 0xe7;
    *(uint8_t*)0x7fff001feda4 = 0x78;
    *(uint8_t*)0x7fff001feda3 = 0x48;
    *(uint8_t*)0x7fff001feda2 = 0xce;
    *(uint8_t*)0x7fff001feda1 = 0xd0;
    *(uint64_t*)0x7fff001feda0 = v4466;

    // 0x14257c387: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t285;
    *(uint8_t*)0x7fff001fedae = t286;
    *(uint8_t*)0x7fff001fedad = t287;
    *(uint8_t*)0x7fff001fedac = t288;
    *(uint8_t*)0x7fff001fedab = t289;
    *(uint8_t*)0x7fff001fedaa = t290;
    *(uint8_t*)0x7fff001feda9 = t291;
    *(uint64_t*)0x7fff001feda8 = v4677;

    // 0x14257c3a8: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t292;
    *(uint8_t*)0x7fff001fedb6 = t293;
    *(uint8_t*)0x7fff001fedb5 = t294;
    *(uint8_t*)0x7fff001fedb4 = t295;
    *(uint8_t*)0x7fff001fedb3 = t296;
    *(uint8_t*)0x7fff001fedb2 = t297;
    *(uint8_t*)0x7fff001fedb1 = t298;
    *(uint64_t*)0x7fff001fedb0 = v4717;

    // 0x14257c3c4: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4758;

    // 0x14257c3e3: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t299;
    *(uint8_t*)0x7fff001fedce = t300;
    *(uint8_t*)0x7fff001fedcd = t301;
    *(uint8_t*)0x7fff001fedcc = t302;
    *(uint8_t*)0x7fff001fedcb = t303;
    *(uint8_t*)0x7fff001fedca = t304;
    *(uint8_t*)0x7fff001fedc9 = t305;
    *(uint64_t*)0x7fff001fedc8 = v4512;

    // 0x14257c41c: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t306;
    *(uint8_t*)0x7fff001fedc6 = t307;
    *(uint8_t*)0x7fff001fedc5 = t308;
    *(uint8_t*)0x7fff001fedc4 = t309;
    *(uint8_t*)0x7fff001fedc3 = t310;
    *(uint8_t*)0x7fff001fedc2 = t311;
    *(uint8_t*)0x7fff001fedc1 = t312;
    *(uint64_t*)0x7fff001fedc0 = v4866;

    // 0x14257c431: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4890;

    // 0x14257c46a: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4773;

    // 0x14257c53f: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5227;

    // 0x14257c57d: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x8c;
    *(uint8_t*)0x7fff001fedd6 = 0xff;
    *(uint8_t*)0x7fff001fedd5 = 0xcd;
    *(uint8_t*)0x7fff001fedd4 = 0x54;
    *(uint8_t*)0x7fff001fedd3 = 0x21;
    *(uint8_t*)0x7fff001fedd2 = 0x91;
    *(uint8_t*)0x7fff001fedd1 = 0x9a;
    *(uint64_t*)0x7fff001fedd0 = v5297;

    // 0x14257c588: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x1;
    *(uint8_t*)0x7fff001fee0b = 0x40;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x3d;
    *(uint64_t*)0x7fff001fee08 = v5310;

    // 0x14257c59e: mov qword ptr [rcx + r14], rbx
    *(uint8_t*)0x7fff001ff00f = 0x51;
    *(uint8_t*)0x7fff001ff00e = 0x5a;
    *(uint8_t*)0x7fff001ff00d = 0x8;
    *(uint8_t*)0x7fff001ff00c = 0xd0;
    *(uint8_t*)0x7fff001ff00b = 0x96;
    *(uint8_t*)0x7fff001ff00a = 0x27;
    *(uint8_t*)0x7fff001ff009 = 0xa3;
    *(uint64_t*)0x7fff001ff008 = v5327;

    // 0x14257c5bc: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xa3fb50d3e53363b8;

    // 0x14257c5d1: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5386;

    // 0x14257c733: mov qword ptr [r12], r13
    *(uint8_t*)0x7fff001fee47 = t313;
    *(uint8_t*)0x7fff001fee46 = t314;
    *(uint8_t*)0x7fff001fee45 = t315;
    *(uint8_t*)0x7fff001fee44 = t316;
    *(uint8_t*)0x7fff001fee43 = t317;
    *(uint8_t*)0x7fff001fee42 = t318;
    *(uint8_t*)0x7fff001fee41 = t319;
    *(uint64_t*)0x7fff001fee40 = v5560;

    // 0x14257c737: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x1;
    *(uint8_t*)0x7fff001fee4b = 0x40;
    *(uint8_t*)0x7fff001fee4a = 0x33;
    *(uint8_t*)0x7fff001fee49 = 0x74;
    *(uint64_t*)0x7fff001fee48 = v5680;

    // 0x14257c73c: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = 0x51;
    *(uint8_t*)0x7fff001fef36 = 0x5a;
    *(uint8_t*)0x7fff001fef35 = 0x8;
    *(uint8_t*)0x7fff001fef34 = 0xd0;
    *(uint8_t*)0x7fff001fef33 = 0x96;
    *(uint8_t*)0x7fff001fef32 = 0x27;
    *(uint8_t*)0x7fff001fef31 = 0xa3;
    *(uint64_t*)0x7fff001fef30 = v5780;

    // 0x14257c74c: movzx edx, dl
    *(bytes<0>*)<sym> = t320;
    *(bytes<0>*)<sym> = t321;

    // 0x14257c759: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t322;
    *(uint8_t*)0x7fff001fefb6 = t323;
    *(uint8_t*)0x7fff001fefb5 = t324;
    *(uint8_t*)0x7fff001fefb4 = t325;
    *(uint8_t*)0x7fff001fefb3 = t326;
    *(uint8_t*)0x7fff001fefb2 = t327;
    *(uint8_t*)0x7fff001fefb1 = t328;
    *(uint64_t*)0x7fff001fefb0 = v5895;

    // 0x14257c7d8: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t329;
    *(uint8_t*)0x7fff001fefde = t330;
    *(uint8_t*)0x7fff001fefdd = t331;
    *(uint8_t*)0x7fff001fefdc = t332;
    *(uint8_t*)0x7fff001fefdb = t333;
    *(uint8_t*)0x7fff001fefda = t334;
    *(uint8_t*)0x7fff001fefd9 = t335;
    *(uint64_t*)0x7fff001fefd8 = v6038;

    // 0x14257c7ea: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x98;
    *(uint8_t*)0x7fff001fefe6 = 0x7e;
    *(uint8_t*)0x7fff001fefe5 = 0x9a;
    *(uint8_t*)0x7fff001fefe4 = 0x52;
    *(uint8_t*)0x7fff001fefe3 = 0xc2;
    *(uint8_t*)0x7fff001fefe2 = 0x71;
    *(uint8_t*)0x7fff001fefe1 = 0x98;
    *(uint64_t*)0x7fff001fefe0 = v6057;

    // 0x14257c806: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0xa0;
    *(uint8_t*)0x7fff001fefee = 0x88;
    *(uint8_t*)0x7fff001fefed = 0x11;
    *(uint8_t*)0x7fff001fefec = 0x58;
    *(uint8_t*)0x7fff001fefeb = 0x62;
    *(uint8_t*)0x7fff001fefea = 0x1e;
    *(uint8_t*)0x7fff001fefe9 = 0x5;
    *(uint64_t*)0x7fff001fefe8 = v6080;

    // 0x1403a0fc5: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xf;
    *(uint64_t*)0x7fff001fee38 = 0x1403a0fca;

    // 0x1403a0fd2: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xf;
    *(uint64_t*)0x7fff001feff8 = 0x1403a0fd6;

    // 0x515a08d09627bc80: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = 0xa4;
```
