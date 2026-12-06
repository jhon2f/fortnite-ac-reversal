# Devirtualized pseudocode — chain bdll_1803f6a5b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f6a5b` |
| seed | `0x90a1f6dbb3c4ec93` |
| insns_emulated | `704` |
| expected_insns | `610` |
| halt_reason | `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18000fc0a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 630 |
| raw mem_writes | 883 |
| stmts after lifting | 1513 |
| constant-only writes before fold | 920 |
| constant-only writes after fold  | 920 |
| byte-stores coalesced | 83 |
| stmts killed by DCE | 371 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.04 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0xdb896a794d7c368
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18000fc0a
```

## CSE common sub-expressions

```
    t1 = (v2950 ^ v2058)
    t2 = (v3493 ^ v3491)
    t3 = (v3495 * v3491)
    t4 = (v3506 >> 0x3c)
    t5 = (v3515 >> 0x20)
    t6 = (v3517 >> (zext<64>(extract<7:0>(v3508)) & 0x3f))
    t7 = (v3524 ^ v3502)
    t8 = (v3551 * v3491)
    t9 = (v3564 ^ v3562)
   t10 = (v3566 * v3562)
   t11 = (v3577 >> 0x3c)
   t12 = (v3586 >> 0x20)
   t13 = (v3588 >> (zext<64>(extract<7:0>(v3579)) & 0x3f))
   t14 = (v3595 ^ v3573)
   t15 = (v3602 * v3562)
   t16 = (v3609 ^ v3558)
   t17 = (v3622 ^ v3620)
   t18 = (v3624 * v3620)
   t19 = (v3635 >> 0x3c)
   t20 = (v3644 >> 0x20)
   t21 = (v3646 >> (zext<64>(extract<7:0>(v3637)) & 0x3f))
   t22 = (v3660 ^ v3613)
   t23 = (v3653 ^ v3631)
   t24 = (v3669 * v3620)
   t25 = (v3676 ^ v3558)
   t26 = (v3687 ^ v3680)
   t27 = (v3689 | v3662)
   t28 = concat(0x0, ((v3741 == 1) ? 0x1 : 0x0))
   t29 = (v3747 ^ v3745)
   t30 = (v3749 * v3745)
   t31 = (v3760 >> 0x3c)
   t32 = (v3769 >> 0x20)
   t33 = (v3771 >> (zext<64>(extract<7:0>(v3762)) & 0x3f))
   t34 = (v3778 ^ v3756)
   t35 = (v3792 * v3745)
   t36 = (v3799 ^ v3558)
   t37 = concat(0x0, ((v3836 == 1) ? 0x1 : 0x0))
   t38 = (v2976 ^ v3842)
   t39 = (v3844 * v3842)
   t40 = (v3855 >> 0x3c)
   t41 = (v3864 >> 0x20)
   t42 = (v3866 >> (zext<64>(extract<7:0>(v3857)) & 0x3f))
   t43 = (v3873 ^ v3851)
   t44 = (v3900 * v3842)
   t45 = (v3907 ^ v3558)
   t46 = (v3934 + v3926)
   t47 = (v3977 ^ v3975)
   t48 = (v3979 * v3975)
   t49 = (v3990 >> 0x3c)
   t50 = (v3999 >> 0x20)
   t51 = (v4001 >> (zext<64>(extract<7:0>(v3992)) & 0x3f))
   t52 = (v4008 ^ v3986)
   t53 = (v4024 ^ v4022)
   t54 = (v4026 * v4022)
   t55 = (v4037 >> 0x3c)
   t56 = (v4046 >> 0x20)
   t57 = (v4048 >> (zext<64>(extract<7:0>(v4039)) & 0x3f))
   t58 = (v4015 * v3975)
   t59 = (v4055 ^ v4033)
   t60 = (v4066 * v4022)
   t61 = (v4062 ^ v4073)
   t62 = (v4086 ^ v4084)
   t63 = (v4088 * v4084)
   t64 = (v4099 >> 0x3c)
   t65 = (v4108 >> 0x20)
   t66 = (v4110 >> (zext<64>(extract<7:0>(v4101)) & 0x3f))
   t67 = (v4124 ^ v4077)
   t68 = (v4117 ^ v4095)
   t69 = (v4133 * v4084)
   t70 = (v4140 ^ v4073)
   t71 = (v4151 ^ v4144)
   t72 = (v4153 | v4126)
   t73 = concat(0x0, ((v4221 == 1) ? 0x1 : 0x0))
   t74 = (v4227 ^ v4225)
   t75 = (v4229 * v4225)
   t76 = (v4240 >> 0x3c)
   t77 = (v4249 >> 0x20)
   t78 = (v4251 >> (zext<64>(extract<7:0>(v4242)) & 0x3f))
   t79 = (v4258 ^ v4236)
   t80 = (v4265 * v4225)
   t81 = (v4272 ^ v4073)
   t82 = concat(0x0, ((v4305 == 1) ? 0x1 : 0x0))
   t83 = (v2978 ^ v4311)
   t84 = (v4313 * v4311)
   t85 = (v4324 >> 0x3c)
   t86 = (v4333 >> 0x20)
   t87 = (v4335 >> (zext<64>(extract<7:0>(v4326)) & 0x3f))
   t88 = (v4342 ^ v4320)
   t89 = (v4369 * v4311)
   t90 = (v4376 ^ v4073)
   t91 = (v4405 + v4397)
   t92 = (v4442 ^ v4438)
   t93 = (v4444 * v4438)
   t94 = (v4455 >> 0x3c)
   t95 = (v4464 >> 0x20)
   t96 = (v4466 >> (zext<64>(extract<7:0>(v4457)) & 0x3f))
   t97 = (v4482 ^ v4480)
   t98 = (v4486 * v4480)
   t99 = (v4497 >> 0x3c)
  t100 = (v4506 >> 0x20)
  t101 = (v4508 >> (zext<64>(extract<7:0>(v4499)) & 0x3f))
  t102 = (v4473 ^ v4451)
  t103 = (v4522 * v4438)
  t104 = (v4515 ^ v4493)
  t105 = (v4533 * v4480)
  t106 = (v4540 ^ v4529)
  t107 = (v4551 ^ v4544)
  t108 = (v4562 ^ v4560)
  t109 = (v4564 * v4560)
  t110 = (v4575 >> 0x3c)
  t111 = (v4584 >> 0x20)
  t112 = (v4586 >> (zext<64>(extract<7:0>(v4577)) & 0x3f))
  t113 = (v4593 ^ v4571)
  t114 = (v4600 * v4560)
  t115 = (v4607 ^ v4529)
  t116 = (v4618 ^ v4611)
  t117 = (v4620 | v4553)
  t118 = concat(extract<63:8>(v4553), ((v4685 == 1) ? 0x1 : 0x0))
  t119 = (v4484 ^ v4689)
  t120 = (v4693 * v4689)
  t121 = (v4704 >> 0x3c)
  t122 = (v4713 >> 0x20)
  t123 = (v4715 >> (zext<64>(extract<7:0>(v4706)) & 0x3f))
  t124 = (v4722 ^ v4700)
  t125 = (v4729 * v4689)
  t126 = (v4736 ^ v4529)
  t127 = concat(0x0, ((v4769 == 1) ? 0x1 : 0x0))
  t128 = (v4792 ^ v4790)
  t129 = (v4794 * v4790)
  t130 = (v4805 >> 0x3c)
  t131 = (v4814 >> 0x20)
  t132 = (v4816 >> (zext<64>(extract<7:0>(v4807)) & 0x3f))
  t133 = (v4823 ^ v4801)
  t134 = (v4839 * v4790)
  t135 = (v4846 ^ v4529)
  t136 = (v4857 + v4850)
  t137 = (v4910 + v4902)
  t138 = (v5066 - v5068)
  t139 = (v4380 - v2831)
  t140 = (v5109 + v5101)
  t141 = (v5811 * v5809)
  t142 = (v5817 >> 0x20)
  t143 = (v5826 >> 0x3c)
  t144 = (v5819 >> (zext<64>(extract<7:0>(v5828)) & 0x3f))
  t145 = (v5835 ^ v5813)
  t146 = (v5842 * v5809)
  t147 = (v5849 ^ v5697)
  t148 = (v5860 * v5853)
  t149 = (v5866 ^ v5862)
  t150 = (v5875 * v5853)
  t151 = (v5881 ^ v5877)
  t152 = (v5890 * v5853)
  t153 = (v5896 ^ v5892)
  t154 = extract<63:56>(v2059)
  t155 = extract<55:48>(v2059)
  t156 = extract<47:40>(v2059)
  t157 = extract<39:32>(v2059)
  t158 = extract<31:24>(v2059)
  t159 = extract<23:16>(v2059)
  t160 = extract<15:8>(v2059)
  t161 = extract<63:56>(v2050)
  t162 = extract<55:48>(v2050)
  t163 = extract<47:40>(v2050)
  t164 = extract<39:32>(v2050)
  t165 = extract<31:24>(v2050)
  t166 = extract<23:16>(v2050)
  t167 = extract<15:8>(v2050)
  t168 = extract<63:56>(v2056)
  t169 = extract<55:48>(v2056)
  t170 = extract<47:40>(v2056)
  t171 = extract<39:32>(v2056)
  t172 = extract<31:24>(v2056)
  t173 = extract<23:16>(v2056)
  t174 = extract<15:8>(v2056)
  t175 = extract<63:56>(v2048)
  t176 = extract<55:48>(v2048)
  t177 = extract<47:40>(v2048)
  t178 = extract<39:32>(v2048)
  t179 = extract<31:24>(v2048)
  t180 = extract<23:16>(v2048)
  t181 = extract<15:8>(v2048)
  t182 = extract<63:56>(v2049)
  t183 = extract<55:48>(v2049)
  t184 = extract<47:40>(v2049)
  t185 = extract<39:32>(v2049)
  t186 = extract<31:24>(v2049)
  t187 = extract<23:16>(v2049)
  t188 = extract<15:8>(v2049)
  t189 = extract<63:56>(v2055)
  t190 = extract<55:48>(v2055)
  t191 = extract<47:40>(v2055)
  t192 = extract<39:32>(v2055)
  t193 = extract<31:24>(v2055)
  t194 = extract<23:16>(v2055)
  t195 = extract<15:8>(v2055)
  t196 = extract<63:56>(v2054)
  t197 = extract<55:48>(v2054)
  t198 = extract<47:40>(v2054)
  t199 = extract<39:32>(v2054)
  t200 = extract<31:24>(v2054)
  t201 = extract<23:16>(v2054)
  t202 = extract<15:8>(v2054)
  t203 = extract<63:56>(v2051)
  t204 = extract<55:48>(v2051)
  t205 = extract<47:40>(v2051)
  t206 = extract<39:32>(v2051)
  t207 = extract<31:24>(v2051)
  t208 = extract<23:16>(v2051)
  t209 = extract<15:8>(v2051)
  t210 = extract<63:56>(v2247)
  t211 = extract<55:48>(v2247)
  t212 = extract<47:40>(v2247)
  t213 = extract<39:32>(v2247)
  t214 = extract<31:24>(v2247)
  t215 = extract<23:16>(v2247)
  t216 = extract<15:8>(v2247)
  t217 = extract<63:56>(v2058)
  t218 = extract<55:48>(v2058)
  t219 = extract<47:40>(v2058)
  t220 = extract<39:32>(v2058)
  t221 = extract<31:24>(v2058)
  t222 = extract<23:16>(v2058)
  t223 = extract<15:8>(v2058)
  t224 = extract<63:56>(v2053)
  t225 = extract<55:48>(v2053)
  t226 = extract<47:40>(v2053)
  t227 = extract<39:32>(v2053)
  t228 = extract<31:24>(v2053)
  t229 = extract<23:16>(v2053)
  t230 = extract<15:8>(v2053)
  t231 = extract<63:56>(v2057)
  t232 = extract<55:48>(v2057)
  t233 = extract<47:40>(v2057)
  t234 = extract<39:32>(v2057)
  t235 = extract<31:24>(v2057)
  t236 = extract<23:16>(v2057)
  t237 = extract<15:8>(v2057)
  t238 = extract<63:56>(v2805)
  t239 = extract<55:48>(v2805)
  t240 = extract<47:40>(v2805)
  t241 = extract<39:32>(v2805)
  t242 = extract<31:24>(v2805)
  t243 = extract<23:16>(v2805)
  t244 = extract<15:8>(v2805)
  t245 = extract<63:56>(v2818)
  t246 = extract<55:48>(v2818)
  t247 = extract<47:40>(v2818)
  t248 = extract<39:32>(v2818)
  t249 = extract<31:24>(v2818)
  t250 = extract<23:16>(v2818)
  t251 = extract<15:8>(v2818)
  t252 = extract<63:56>(v2833)
  t253 = extract<55:48>(v2833)
  t254 = extract<47:40>(v2833)
  t255 = extract<39:32>(v2833)
  t256 = extract<31:24>(v2833)
  t257 = extract<23:16>(v2833)
  t258 = extract<15:8>(v2833)
  t259 = extract<63:56>(v2876)
  t260 = extract<55:48>(v2876)
  t261 = extract<47:40>(v2876)
  t262 = extract<39:32>(v2876)
  t263 = extract<31:24>(v2876)
  t264 = extract<23:16>(v2876)
  t265 = extract<15:8>(v2876)
  t266 = extract<63:56>(v2958)
  t267 = extract<55:48>(v2958)
  t268 = extract<47:40>(v2958)
  t269 = extract<39:32>(v2958)
  t270 = extract<31:24>(v2958)
  t271 = extract<23:16>(v2958)
  t272 = extract<15:8>(v2958)
  t273 = (v3803 - v3810)
  t274 = (v4283 - v4290)
  t275 = (v4747 - v4754)
  t276 = extract<63:56>(v4859)
  t277 = extract<55:48>(v4859)
  t278 = extract<47:40>(v4859)
  t279 = extract<39:32>(v4859)
  t280 = extract<31:24>(v4859)
  t281 = extract<23:16>(v4859)
  t282 = extract<15:8>(v4859)
  t283 = extract<63:56>(v5082)
  t284 = extract<55:48>(v5082)
  t285 = extract<47:40>(v5082)
  t286 = extract<39:32>(v5082)
  t287 = extract<31:24>(v5082)
  t288 = extract<23:16>(v5082)
  t289 = extract<15:8>(v5082)
  t290 = extract<63:56>(v5733)
  t291 = extract<55:48>(v5733)
  t292 = extract<47:40>(v5733)
  t293 = extract<39:32>(v5733)
  t294 = extract<31:24>(v5733)
  t295 = extract<23:16>(v5733)
  t296 = extract<15:8>(v5733)
  t297 = extract<63:56>(v5725)
  t298 = extract<55:48>(v5725)
  t299 = extract<47:40>(v5725)
  t300 = extract<39:32>(v5725)
  t301 = extract<31:24>(v5725)
  t302 = extract<23:16>(v5725)
  t303 = extract<15:8>(v5725)
  t304 = (v5883 & v5868)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1800e4fe6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180058d8a: mov rbp, rsp
    rbp = v2770;

    // 0x180058d94: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180058d9c: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180058da8: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180058db4: mov r10, qword ptr [r12 + 0x50]
    r10 = v2234;

    // 0x180058db9: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180058dc5: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x180058ded: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180058e03: mov rax, rcx
    rax = v2891;

    // 0x180058e1d: add rdi, rdx
    rdi = v2923;

    // 0x180058e3a: xor rdx, qword ptr [r12 + 0x120]
    rdx = t1;

    // 0x180058e49: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x180058e51: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v2054;

    // 0x180058e59: mov r8, qword ptr [r12 + 0x170]
    r8 = v2411;

    // 0x180058e8a: mov r8, rcx
    r8 = v2891;

    // 0x180058ea8: add rdi, r9
    rdi = v3052;

    // 0x180058ec6: mov r13, r11
    r13 = v2846;

    // 0x180058ee0: add r8, rdi
    r8 = v3105;

    // 0x180058ef1: mov r10, r15
    r10 = v3070;

    // 0x180058ef4: xor r10, rdi
    r10 = v3132;

    // 0x180058efb: mov rcx, r10
    rcx = v3143;

    // 0x180058f02: mov r9, r10
    r9 = v3143;

    // 0x180058f09: shr r9, cl
    r9 = v3158;

    // 0x180058f16: mov rbx, r15
    rbx = v3070;

    // 0x180058f19: xor rbx, r11
    rbx = v3172;

    // 0x180058f20: mov rcx, rbx
    rcx = v3183;

    // 0x180058f27: mov r8, rbx
    r8 = v3183;

    // 0x180058f59: mov r10, r15
    r10 = v3070;

    // 0x180058f5c: xor r10, r9
    r10 = v3251;

    // 0x180058f63: mov rcx, r10
    rcx = v3262;

    // 0x180058f6a: mov r11, r10
    r11 = v3262;

    // 0x180058f71: shr r11, cl
    r11 = v3277;

    // 0x180058f95: mov r11, r15
    r11 = v3070;

    // 0x180058f9c: xor r11, r10
    r11 = v3318;

    // 0x180058fa3: mov rcx, r11
    rcx = v3340;

    // 0x180058faa: mov rbx, r11
    rbx = v3340;

    // 0x180058fdd: mov r10, r15
    r10 = v3070;

    // 0x180058fe0: xor r10, r9
    r10 = v3412;

    // 0x180058fe7: mov rcx, r10
    rcx = v3423;

    // 0x180058fee: mov r11, r10
    r11 = v3423;

    // 0x180058ff5: shr r11, cl
    r11 = v3438;

    // 0x180059016: mov r11, r8
    r11 = v3487;

    // 0x180059023: mov r10, rax
    r10 = v2976;

    // 0x180059026: xor r10, r9
    r10 = t2;

    // 0x180059029: imul r10, r9
    r10 = t3;

    // 0x18005902d: mov rcx, r10
    rcx = v3502;

    // 0x180059030: shr rcx, 0x3c
    rcx = t4;

    // 0x180059034: mov r8, r10
    r8 = v3502;

    // 0x180059037: shr r8, 0x20
    r8 = t5;

    // 0x18005903b: shr r8, cl
    r8 = t6;

    // 0x180059041: mov r15, r11
    r15 = v3531;

    // 0x180059048: xor r8, r10
    r8 = t7;

    // 0x18005904b: imul r8, r9
    r8 = t8;

    // 0x180059059: mov r11, rax
    r11 = v2976;

    // 0x18005905c: xor r11, r10
    r11 = t9;

    // 0x18005905f: imul r11, r10
    r11 = t10;

    // 0x180059063: mov rcx, r11
    rcx = v3573;

    // 0x180059066: shr rcx, 0x3c
    rcx = t11;

    // 0x18005906a: mov r9, r11
    r9 = v3573;

    // 0x18005906d: shr r9, 0x20
    r9 = t12;

    // 0x180059071: shr r9, cl
    r9 = t13;

    // 0x180059074: xor r9, r11
    r9 = t14;

    // 0x180059077: imul r9, r10
    r9 = t15;

    // 0x18005907b: xor r9, r8
    r9 = t16;

    // 0x180059088: mov r11, rax
    r11 = v2976;

    // 0x18005908b: xor r11, r10
    r11 = t17;

    // 0x18005908e: imul r11, r10
    r11 = t18;

    // 0x180059092: mov rcx, r11
    rcx = v3631;

    // 0x180059095: shr rcx, 0x3c
    rcx = t19;

    // 0x180059099: mov rbx, r11
    rbx = v3631;

    // 0x18005909c: shr rbx, 0x20
    rbx = t20;

    // 0x1800590a0: shr rbx, cl
    rbx = t21;

    // 0x1800590ad: xor rcx, r9
    rcx = t22;

    // 0x1800590b0: xor rbx, r11
    rbx = t23;

    // 0x1800590b3: imul rbx, r10
    rbx = t24;

    // 0x1800590b7: xor rbx, r8
    rbx = t25;

    // 0x1800590c4: xor r10, rbx
    r10 = t26;

    // 0x1800590da: sub r9, rdi
    r9 = v3709;

    // 0x1800590e9: or r10, rcx
    r10 = t27;

    // 0x1800590ec: sete bl
    rbx = t28;

    // 0x1800590f9: mov r11, rax
    r11 = v2976;

    // 0x1800590fc: xor r11, r10
    r11 = t29;

    // 0x1800590ff: imul r11, r10
    r11 = t30;

    // 0x180059103: mov rcx, r11
    rcx = v3756;

    // 0x180059106: shr rcx, 0x3c
    rcx = t31;

    // 0x18005910a: mov r15, r11
    r15 = v3756;

    // 0x18005910d: shr r15, 0x20
    r15 = t32;

    // 0x180059111: shr r15, cl
    r15 = t33;

    // 0x180059117: xor r15, r11
    r15 = t34;

    // 0x18005911a: imul r15, r10
    r15 = t35;

    // 0x18005911e: xor r15, r8
    r15 = t36;

    // 0x180059134: sete sil
    rsi = t37;

    // 0x180059138: mov r11, rsi
    r11 = v3838;

    // 0x180059145: xor rax, rsi
    rax = t38;

    // 0x180059148: imul rax, rsi
    rax = t39;

    // 0x18005914c: mov rcx, rax
    rcx = v3851;

    // 0x18005914f: shr rcx, 0x3c
    rcx = t40;

    // 0x180059153: mov r10, rax
    r10 = v3851;

    // 0x180059156: shr r10, 0x20
    r10 = t41;

    // 0x18005915a: shr r10, cl
    r10 = t42;

    // 0x180059167: xor r10, rax
    r10 = t43;

    // 0x18005916a: imul r10, rsi
    r10 = t44;

    // 0x18005916e: xor r10, r8
    r10 = t45;

    // 0x180059171: add r9, rdi
    r9 = v3696;

    // 0x180059174: sub r10, r9
    r10 = v3911;

    // 0x180059181: add r15, r10
    r15 = t46;

    // 0x18005919a: add r15, r9
    r15 = v3918;

    // 0x1800591a7: mov rsi, rdx
    rsi = v2978;

    // 0x1800591aa: xor rsi, r8
    rsi = t47;

    // 0x1800591ad: imul rsi, r8
    rsi = t48;

    // 0x1800591b1: mov rcx, rsi
    rcx = v3986;

    // 0x1800591b4: shr rcx, 0x3c
    rcx = t49;

    // 0x1800591b8: mov rdi, rsi
    rdi = v3986;

    // 0x1800591bb: shr rdi, 0x20
    rdi = t50;

    // 0x1800591bf: shr rdi, cl
    rdi = t51;

    // 0x1800591c2: xor rdi, rsi
    rdi = t52;

    // 0x1800591cf: mov r10, rdx
    r10 = v2978;

    // 0x1800591d2: xor r10, r9
    r10 = t53;

    // 0x1800591d5: imul r10, r9
    r10 = t54;

    // 0x1800591d9: mov rcx, r10
    rcx = v4033;

    // 0x1800591dc: shr rcx, 0x3c
    rcx = t55;

    // 0x1800591e0: mov rsi, r10
    rsi = v4033;

    // 0x1800591e3: shr rsi, 0x20
    rsi = t56;

    // 0x1800591e7: shr rsi, cl
    rsi = t57;

    // 0x1800591ea: imul rdi, r8
    rdi = t58;

    // 0x1800591ee: xor rsi, r10
    rsi = t59;

    // 0x1800591f1: imul rsi, r9
    rsi = t60;

    // 0x1800591f5: xor rdi, rsi
    rdi = t61;

    // 0x180059202: mov r9, rdx
    r9 = v2978;

    // 0x180059205: xor r9, r8
    r9 = t62;

    // 0x180059208: imul r9, r8
    r9 = t63;

    // 0x18005920c: mov rcx, r9
    rcx = v4095;

    // 0x18005920f: shr rcx, 0x3c
    rcx = t64;

    // 0x180059213: mov r10, r9
    r10 = v4095;

    // 0x180059216: shr r10, 0x20
    r10 = t65;

    // 0x18005921a: shr r10, cl
    r10 = t66;

    // 0x180059227: xor rcx, rdi
    rcx = t67;

    // 0x18005922a: xor r10, r9
    r10 = t68;

    // 0x18005922d: imul r10, r8
    r10 = t69;

    // 0x180059231: xor r10, rsi
    r10 = t70;

    // 0x18005923e: xor rdi, r10
    rdi = t71;

    // 0x180059252: mov r12, r8
    r12 = v4173;

    // 0x180059266: sub r14, r15
    r14 = v4202;

    // 0x18005926d: or rdi, rcx
    rdi = t72;

    // 0x180059270: sete bl
    rbx = t73;

    // 0x18005927d: mov r8, rdx
    r8 = v2978;

    // 0x180059280: xor r8, rdi
    r8 = t74;

    // 0x180059283: imul r8, rdi
    r8 = t75;

    // 0x180059287: mov rcx, r8
    rcx = v4236;

    // 0x18005928a: shr rcx, 0x3c
    rcx = t76;

    // 0x18005928e: mov r9, r8
    r9 = v4236;

    // 0x180059291: shr r9, 0x20
    r9 = t77;

    // 0x180059295: shr r9, cl
    r9 = t78;

    // 0x180059298: xor r9, r8
    r9 = t79;

    // 0x18005929b: imul r9, rdi
    r9 = t80;

    // 0x1800592a1: xor r9, rsi
    r9 = t81;

    // 0x1800592b3: sete dil
    rdi = t82;

    // 0x1800592b7: mov r8, rdi
    r8 = v4307;

    // 0x1800592c4: xor rdx, rdi
    rdx = t83;

    // 0x1800592c7: imul rdx, rdi
    rdx = t84;

    // 0x1800592cb: mov rcx, rdx
    rcx = v4320;

    // 0x1800592ce: shr rcx, 0x3c
    rcx = t85;

    // 0x1800592d2: mov rbx, rdx
    rbx = v4320;

    // 0x1800592d5: shr rbx, 0x20
    rbx = t86;

    // 0x1800592d9: shr rbx, cl
    rbx = t87;

    // 0x1800592e6: xor rbx, rdx
    rbx = t88;

    // 0x1800592e9: imul rbx, rdi
    rbx = t89;

    // 0x1800592ed: xor rbx, rsi
    rbx = t90;

    // 0x1800592f0: mov rax, rbx
    rax = v4380;

    // 0x1800592f3: sub rax, r15
    rax = v4387;

    // 0x1800592f6: sub rax, r14
    rax = v4389;

    // 0x180059303: add r11, rax
    r11 = t91;

    // 0x180059327: mov r9, qword ptr [rbp - 0x28]
    r9 = v2876;

    // 0x18005932b: mov rdi, r9
    rdi = v4440;

    // 0x18005932e: xor rdi, r10
    rdi = t92;

    // 0x180059331: imul rdi, r10
    rdi = t93;

    // 0x180059335: mov rcx, rdi
    rcx = v4451;

    // 0x180059338: shr rcx, 0x3c
    rcx = t94;

    // 0x18005933c: mov rdx, rdi
    rdx = v4451;

    // 0x18005933f: shr rdx, 0x20
    rdx = t95;

    // 0x180059343: shr rdx, cl
    rdx = t96;

    // 0x180059350: mov rax, r9
    rax = v4440;

    // 0x180059353: mov r13, r9
    r13 = v4440;

    // 0x180059356: xor rax, r8
    rax = t97;

    // 0x180059359: imul rax, r8
    rax = t98;

    // 0x18005935d: mov rcx, rax
    rcx = v4493;

    // 0x180059360: shr rcx, 0x3c
    rcx = t99;

    // 0x180059364: mov r9, rax
    r9 = v4493;

    // 0x180059367: shr r9, 0x20
    r9 = t100;

    // 0x18005936b: shr r9, cl
    r9 = t101;

    // 0x18005936e: xor rdx, rdi
    rdx = t102;

    // 0x180059371: imul rdx, r10
    rdx = t103;

    // 0x180059375: xor r9, rax
    r9 = t104;

    // 0x180059378: imul r9, r8
    r9 = t105;

    // 0x18005937c: xor r9, rdx
    r9 = t106;

    // 0x180059389: xor rax, r9
    rax = t107;

    // 0x180059396: mov r8, r13
    r8 = v4484;

    // 0x180059399: xor r8, rdi
    r8 = t108;

    // 0x18005939c: imul r8, rdi
    r8 = t109;

    // 0x1800593a0: mov rcx, r8
    rcx = v4571;

    // 0x1800593a3: shr rcx, 0x3c
    rcx = t110;

    // 0x1800593a7: mov r9, r8
    r9 = v4571;

    // 0x1800593aa: shr r9, 0x20
    r9 = t111;

    // 0x1800593ae: shr r9, cl
    r9 = t112;

    // 0x1800593b1: xor r9, r8
    r9 = t113;

    // 0x1800593b4: imul r9, rdi
    r9 = t114;

    // 0x1800593b8: xor r9, rdx
    r9 = t115;

    // 0x1800593c5: xor rcx, r9
    rcx = t116;

    // 0x1800593d3: add rdi, r15
    rdi = v3967;

    // 0x1800593e4: sub r8, rdi
    r8 = v4666;

    // 0x1800593eb: or rcx, rax
    rcx = t117;

    // 0x1800593ee: sete al
    rax = t118;

    // 0x1800593fb: mov rdi, r13
    rdi = v4484;

    // 0x1800593fe: xor r13, r9
    r13 = t119;

    // 0x180059401: imul r13, r9
    r13 = t120;

    // 0x180059405: mov rcx, r13
    rcx = v4700;

    // 0x180059408: shr rcx, 0x3c
    rcx = t121;

    // 0x18005940c: mov r10, r13
    r10 = v4700;

    // 0x18005940f: shr r10, 0x20
    r10 = t122;

    // 0x180059413: shr r10, cl
    r10 = t123;

    // 0x180059416: xor r10, r13
    r10 = t124;

    // 0x180059419: imul r10, r9
    r10 = t125;

    // 0x180059420: xor r10, rdx
    r10 = t126;

    // 0x18005943d: mov rcx, qword ptr [rbp - 8]
    rcx = v3113;

    // 0x180059449: sete r9b
    r9 = t127;

    // 0x180059457: mov r13, rdi
    r13 = v4691;

    // 0x18005945a: xor r13, r10
    r13 = t128;

    // 0x18005945d: imul r13, r10
    r13 = t129;

    // 0x180059461: mov rcx, r13
    rcx = v4801;

    // 0x180059464: shr rcx, 0x3c
    rcx = t130;

    // 0x180059468: mov rax, r13
    rax = v4801;

    // 0x18005946b: shr rax, 0x20
    rax = t131;

    // 0x18005946f: shr rax, cl
    rax = t132;

    // 0x180059479: xor rax, r13
    rax = t133;

    // 0x18005947c: imul rax, r10
    rax = t134;

    // 0x180059480: xor rax, rdx
    rax = t135;

    // 0x18005948d: add rcx, rax
    rcx = t136;

    // 0x180059494: sub rax, r15
    rax = v4850;

    // 0x180059497: sub rax, r14
    rax = v4878;

    // 0x18005949a: sub rax, r11
    rax = v4886;

    // 0x18005949d: sub rax, r8
    rax = v4894;

    // 0x1800594aa: add rdx, rax
    rdx = t137;

    // 0x1800594ad: mov r14, qword ptr [rbp - 0x10]
    r14 = v4647;

    // 0x1800594b1: add r14, qword ptr [rbp - 0x40]
    r14 = v2792;

    // 0x1800594b5: add r14, r8
    r14 = v4922;

    // 0x1800594b8: mov r11, r9
    r11 = v4832;

    // 0x1800594c3: add r14, rdx
    r14 = v4930;

    // 0x1800594db: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2673;

    // 0x1800594e2: mov r9, qword ptr [rbp - 0x18]
    r9 = v3882;

    // 0x1800594e6: or r9, qword ptr [rbp - 0x70]
    r9 = v3719;

    // 0x1800594ea: mov rax, qword ptr [rbp - 0x90]
    rax = v2805;

    // 0x1800594f1: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3070;

    // 0x1800594f5: sub rax, rcx
    rax = v4997;

    // 0x1800594f8: mov r8, qword ptr [rbp - 0x20]
    r8 = v4627;

    // 0x1800594fc: mov r10, qword ptr [rbp - 0x68]
    r10 = v4184;

    // 0x180059500: or r8, r10
    r8 = v5011;

    // 0x180059503: or r8, r11
    r8 = v4938;

    // 0x180059506: or r8, r9
    r8 = v4990;

    // 0x180059509: mov r11, qword ptr [rbp - 0x58]
    r11 = v4351;

    // 0x18005950d: or r8, r11
    r8 = v5034;

    // 0x180059514: add rax, rcx
    rax = v4999;

    // 0x18005951b: mov rax, qword ptr [rbp - 0xa0]
    rax = v2818;

    // 0x180059522: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2958;

    // 0x180059529: sub rax, rcx
    rax = t138;

    // 0x180059530: add rax, rcx
    rax = v5068;

    // 0x180059537: sub rbx, qword ptr [rbp - 0x38]
    rbx = t139;

    // 0x180059545: add rsi, rbx
    rsi = t140;

    // 0x180059548: mov rax, r9
    rax = v4990;

    // 0x18005954b: mov r15, r9
    r15 = v4990;

    // 0x18005954e: mov rbx, r9
    rbx = v4990;

    // 0x180059551: or rax, qword ptr [rbp - 0x78]
    rax = v3531;

    // 0x180059583: add rdx, r12
    rdx = v5180;

    // 0x18005958a: sub r12, rdx
    r12 = v5176;

    // 0x18005958d: add rdi, r12
    rdi = v4963;

    // 0x180059594: or r11, r10
    r11 = v5011;

    // 0x180059597: mov rax, qword ptr [rbp - 0xb0]
    rax = v2833;

    // 0x18005959e: mov rcx, qword ptr [rbp - 0x98]
    rcx = v2995;

    // 0x1800595a5: sub rax, rcx
    rax = v5221;

    // 0x1800595b6: mov r9, qword ptr [rbp - 0x60]
    r9 = v3081;

    // 0x1800595bd: sub r10, rcx
    r10 = v5241;

    // 0x1800595c0: sub r10, r15
    r10 = v5248;

    // 0x1800595d4: sub rax, r15
    rax = v5225;

    // 0x1800595db: add r10, r13
    r10 = v5284;

    // 0x1800595de: sub rax, r13
    rax = v5276;

    // 0x1800595e1: mov r13, qword ptr [rbp - 0x20]
    r13 = v4627;

    // 0x1800595e5: mov r14, qword ptr [rbp - 0x48]
    r14 = v4832;

    // 0x1800595e9: or r13, r14
    r13 = v5306;

    // 0x1800595f0: add rax, r10
    rax = v5288;

    // 0x1800595f3: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2673;

    // 0x1800595fb: mov rax, qword ptr [rbp - 0x28]
    rax = v2876;

    // 0x1800595ff: mov r10, qword ptr [rbp - 8]
    r10 = v4775;

    // 0x180059603: sub rax, r10
    rax = v5340;

    // 0x18005960a: add rax, r10
    rax = v5342;

    // 0x180059614: mov rax, qword ptr [rbp - 0xa8]
    rax = v2980;

    // 0x18005962d: add r8, rax
    r8 = v5375;

    // 0x18005964c: add r10, r15
    r10 = v5403;

    // 0x180059653: add r8, r10
    r8 = v5415;

    // 0x180059656: sub r15, r10
    r15 = v5403;

    // 0x18005965d: add r15, r8
    r15 = v5419;

    // 0x180059674: mov r11, qword ptr [rbp - 0x38]
    r11 = v2831;

    // 0x180059678: mov rbx, qword ptr [rbp - 0x40]
    rbx = v2792;

    // 0x180059680: add rbx, rsi
    rbx = v5469;

    // 0x180059683: mov r15, rbx
    r15 = v5473;

    // 0x180059689: mov rbx, r11
    rbx = v5467;

    // 0x1800596ad: add rsi, r8
    rsi = v5513;

    // 0x1800596b0: add rsi, r11
    rsi = v5525;

    // 0x1800596b3: mov r10, rcx
    r10 = v5327;

    // 0x1800596bd: mov rax, qword ptr [rbp - 0x50]
    rax = v4859;

    // 0x1800596c5: lea rcx, [rax + r8]
    rcx = v5513;

    // 0x1800596e6: sub r12, rdi
    r12 = v5194;

    // 0x1800596f3: add rsi, r12
    rsi = v5595;

    // 0x1800596fa: mov rax, qword ptr [rbp - 0x10]
    rax = v5143;

    // 0x180059709: add rdx, rcx
    rdx = v5583;

    // 0x18005970c: add rdx, rdi
    rdx = v5210;

    // 0x18005970f: add rdx, rsi
    rdx = v5605;

    // 0x18005971c: add rax, rdx
    rax = v5645;

    // 0x180059722: mov r12, r10
    r12 = v5541;

    // 0x18005972c: pop rbp
    rbp = v2057;

    // 0x1803f83a6: mov rsp, r12
    rsp = v5663;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v5047;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5082;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5319;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5356;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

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
    rax = v5439;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18000fb78: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18000fb79: mov r11, rdx
    r11 = v5707;

    // 0x18000fb7c: mov r9, rcx
    r9 = v5705;

    // 0x18000fb89: mov rdx, r8
    rdx = v5697;

    // 0x18000fb8c: imul rdx, rax
    rdx = t141;

    // 0x18000fb90: mov r10, rdx
    r10 = v5813;

    // 0x18000fb93: shr r10, 0x20
    r10 = t142;

    // 0x18000fb97: mov rcx, rdx
    rcx = v5813;

    // 0x18000fb9a: shr rcx, 0x3c
    rcx = t143;

    // 0x18000fb9e: shr r10, cl
    r10 = t144;

    // 0x18000fba1: xor r10, rdx
    r10 = t145;

    // 0x18000fba4: imul r10, rax
    r10 = t146;

    // 0x18000fba8: xor r10, r8
    r10 = t147;

    // 0x18000fbb5: imul rax, r10
    rax = t148;

    // 0x18000fbc3: xor rcx, rax
    rcx = t149;

    // 0x18000fbd0: imul rax, r10
    rax = t150;

    // 0x18000fbde: xor r8, rax
    r8 = t151;

    // 0x18000fbeb: imul rax, r10
    rax = t152;

    // 0x18000fbf9: xor rsi, rax
    rsi = t153;

    // 0x18000fbfc: mov r10, rcx
    r10 = v5868;

    // 0x18000fc04: mov rax, r10
    rax = v5905;

    // 0x18000fc0a: div r11
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t154;
    *(uint8_t*)0x7fff001fee4e = t155;
    *(uint8_t*)0x7fff001fee4d = t156;
    *(uint8_t*)0x7fff001fee4c = t157;
    *(uint8_t*)0x7fff001fee4b = t158;
    *(uint8_t*)0x7fff001fee4a = t159;
    *(uint8_t*)0x7fff001fee49 = t160;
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
    *(uint8_t*)0x7fff001fee7f = t161;
    *(uint8_t*)0x7fff001fee7e = t162;
    *(uint8_t*)0x7fff001fee7d = t163;
    *(uint8_t*)0x7fff001fee7c = t164;
    *(uint8_t*)0x7fff001fee7b = t165;
    *(uint8_t*)0x7fff001fee7a = t166;
    *(uint8_t*)0x7fff001fee79 = t167;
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
    *(uint8_t*)0x7fff001fee27 = t168;
    *(uint8_t*)0x7fff001fee26 = t169;
    *(uint8_t*)0x7fff001fee25 = t170;
    *(uint8_t*)0x7fff001fee24 = t171;
    *(uint8_t*)0x7fff001fee23 = t172;
    *(uint8_t*)0x7fff001fee22 = t173;
    *(uint8_t*)0x7fff001fee21 = t174;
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
    *(uint8_t*)0x7fff001feebf = t175;
    *(uint8_t*)0x7fff001feebe = t176;
    *(uint8_t*)0x7fff001feebd = t177;
    *(uint8_t*)0x7fff001feebc = t178;
    *(uint8_t*)0x7fff001feebb = t179;
    *(uint8_t*)0x7fff001feeba = t180;
    *(uint8_t*)0x7fff001feeb9 = t181;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t182;
    *(uint8_t*)0x7fff001feec6 = t183;
    *(uint8_t*)0x7fff001feec5 = t184;
    *(uint8_t*)0x7fff001feec4 = t185;
    *(uint8_t*)0x7fff001feec3 = t186;
    *(uint8_t*)0x7fff001feec2 = t187;
    *(uint8_t*)0x7fff001feec1 = t188;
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
    *(uint8_t*)0x7fff001feee7 = t189;
    *(uint8_t*)0x7fff001feee6 = t190;
    *(uint8_t*)0x7fff001feee5 = t191;
    *(uint8_t*)0x7fff001feee4 = t192;
    *(uint8_t*)0x7fff001feee3 = t193;
    *(uint8_t*)0x7fff001feee2 = t194;
    *(uint8_t*)0x7fff001feee1 = t195;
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
    *(uint8_t*)0x7fff001feeff = t196;
    *(uint8_t*)0x7fff001feefe = t197;
    *(uint8_t*)0x7fff001feefd = t198;
    *(uint8_t*)0x7fff001feefc = t199;
    *(uint8_t*)0x7fff001feefb = t200;
    *(uint8_t*)0x7fff001feefa = t201;
    *(uint8_t*)0x7fff001feef9 = t202;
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
    *(uint8_t*)0x7fff001fef0f = t203;
    *(uint8_t*)0x7fff001fef0e = t204;
    *(uint8_t*)0x7fff001fef0d = t205;
    *(uint8_t*)0x7fff001fef0c = t206;
    *(uint8_t*)0x7fff001fef0b = t207;
    *(uint8_t*)0x7fff001fef0a = t208;
    *(uint8_t*)0x7fff001fef09 = t209;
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
    *(uint8_t*)0x7fff001fef37 = t210;
    *(uint8_t*)0x7fff001fef36 = t211;
    *(uint8_t*)0x7fff001fef35 = t212;
    *(uint8_t*)0x7fff001fef34 = t213;
    *(uint8_t*)0x7fff001fef33 = t214;
    *(uint8_t*)0x7fff001fef32 = t215;
    *(uint8_t*)0x7fff001fef31 = t216;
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
    *(uint8_t*)0x7fff001fef67 = t217;
    *(uint8_t*)0x7fff001fef66 = t218;
    *(uint8_t*)0x7fff001fef65 = t219;
    *(uint8_t*)0x7fff001fef64 = t220;
    *(uint8_t*)0x7fff001fef63 = t221;
    *(uint8_t*)0x7fff001fef62 = t222;
    *(uint8_t*)0x7fff001fef61 = t223;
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
    *(uint8_t*)0x7fff001fef7f = t224;
    *(uint8_t*)0x7fff001fef7e = t225;
    *(uint8_t*)0x7fff001fef7d = t226;
    *(uint8_t*)0x7fff001fef7c = t227;
    *(uint8_t*)0x7fff001fef7b = t228;
    *(uint8_t*)0x7fff001fef7a = t229;
    *(uint8_t*)0x7fff001fef79 = t230;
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
    *(uint8_t*)0x7fff001fefbf = t231;
    *(uint8_t*)0x7fff001fefbe = t232;
    *(uint8_t*)0x7fff001fefbd = t233;
    *(uint8_t*)0x7fff001fefbc = t234;
    *(uint8_t*)0x7fff001fefbb = t235;
    *(uint8_t*)0x7fff001fefba = t236;
    *(uint8_t*)0x7fff001fefb9 = t237;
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

    // 0x1803f6a72: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1800e4ff7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1800e5008: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180058d89: push rbp
    *(uint8_t*)0x7fff001fee37 = t231;
    *(uint8_t*)0x7fff001fee36 = t232;
    *(uint8_t*)0x7fff001fee35 = t233;
    *(uint8_t*)0x7fff001fee34 = t234;
    *(uint8_t*)0x7fff001fee33 = t235;
    *(uint8_t*)0x7fff001fee32 = t236;
    *(uint8_t*)0x7fff001fee31 = t237;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180058d98: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0xec;
    *(uint8_t*)0x7fff001fedf6 = 0x99;
    *(uint8_t*)0x7fff001fedf5 = 0x78;
    *(uint8_t*)0x7fff001fedf4 = 0x80;
    *(uint8_t*)0x7fff001fedf3 = 0xad;
    *(uint8_t*)0x7fff001fedf2 = 0x5a;
    *(uint8_t*)0x7fff001fedf1 = 0x40;
    *(uint64_t*)0x7fff001fedf0 = v2792;

    // 0x180058da1: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t238;
    *(uint8_t*)0x7fff001feda6 = t239;
    *(uint8_t*)0x7fff001feda5 = t240;
    *(uint8_t*)0x7fff001feda4 = t241;
    *(uint8_t*)0x7fff001feda3 = t242;
    *(uint8_t*)0x7fff001feda2 = t243;
    *(uint8_t*)0x7fff001feda1 = t244;
    *(uint64_t*)0x7fff001feda0 = v2805;

    // 0x180058dad: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t245;
    *(uint8_t*)0x7fff001fed96 = t246;
    *(uint8_t*)0x7fff001fed95 = t247;
    *(uint8_t*)0x7fff001fed94 = t248;
    *(uint8_t*)0x7fff001fed93 = t249;
    *(uint8_t*)0x7fff001fed92 = t250;
    *(uint8_t*)0x7fff001fed91 = t251;
    *(uint64_t*)0x7fff001fed90 = v2818;

    // 0x180058dbe: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t252;
    *(uint8_t*)0x7fff001fed86 = t253;
    *(uint8_t*)0x7fff001fed85 = t254;
    *(uint8_t*)0x7fff001fed84 = t255;
    *(uint8_t*)0x7fff001fed83 = t256;
    *(uint8_t*)0x7fff001fed82 = t257;
    *(uint8_t*)0x7fff001fed81 = t258;
    *(uint64_t*)0x7fff001fed80 = v2833;

    // 0x180058de6: cmp r11, rax
    *(bytes<0>*)<sym> = 0xed820467b1f88588;

    // 0x180058df5: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t259;
    *(uint8_t*)0x7fff001fee0e = t260;
    *(uint8_t*)0x7fff001fee0d = t261;
    *(uint8_t*)0x7fff001fee0c = t262;
    *(uint8_t*)0x7fff001fee0b = t263;
    *(uint8_t*)0x7fff001fee0a = t264;
    *(uint8_t*)0x7fff001fee09 = t265;
    *(uint64_t*)0x7fff001fee08 = v2876;

    // 0x180058e42: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t266;
    *(uint8_t*)0x7fff001fedae = t267;
    *(uint8_t*)0x7fff001fedad = t268;
    *(uint8_t*)0x7fff001fedac = t269;
    *(uint8_t*)0x7fff001fedab = t270;
    *(uint8_t*)0x7fff001fedaa = t271;
    *(uint8_t*)0x7fff001feda9 = t272;
    *(uint64_t*)0x7fff001feda8 = v2958;

    // 0x180058e61: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v2980;

    // 0x180058e76: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v2995;

    // 0x180058ea1: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x1;
    *(uint8_t*)0x7fff001fedfb = 0x7f;
    *(uint8_t*)0x7fff001fedfa = 0xff;
    *(uint8_t*)0x7fff001fedf9 = 0xb6;
    *(uint64_t*)0x7fff001fedf8 = v2831;

    // 0x180058ee3: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v3113;

    // 0x180058f98: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3070;

    // 0x18005900f: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xd011a80e04c262ec;

    // 0x180059044: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3531;

    // 0x1800590e1: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3719;

    // 0x18005912b: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0xee;
    *(uint64_t*)0x7fff001fee00 = v2673;

    // 0x180059131: cmp r15, rcx
    *(bytes<0>*)<sym> = t273;

    // 0x180059163: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v3882;

    // 0x180059194: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xd0bc4b914c28974a;

    // 0x180059241: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = 0x4a;
    *(uint8_t*)0x7fff001fedd6 = 0xc;
    *(uint8_t*)0x7fff001fedd5 = 0xf2;
    *(uint8_t*)0x7fff001fedd4 = 0xf1;
    *(uint8_t*)0x7fff001fedd3 = 0xf2;
    *(uint8_t*)0x7fff001fedd2 = 0x88;
    *(uint8_t*)0x7fff001fedd1 = 0x72;
    *(uint64_t*)0x7fff001fedd0 = v3081;

    // 0x180059258: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4184;

    // 0x1800592b0: cmp r9, rcx
    *(bytes<0>*)<sym> = t274;

    // 0x1800592e2: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4351;

    // 0x180059316: cmp r13, rax
    *(bytes<0>*)<sym> = 0x920e1def8e6b9492;

    // 0x1800593cb: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4627;

    // 0x1800593d6: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v4647;

    // 0x180059430: cmp r10, rax
    *(bytes<0>*)<sym> = t275;

    // 0x180059445: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4775;

    // 0x180059490: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t276;
    *(uint8_t*)0x7fff001fede6 = t277;
    *(uint8_t*)0x7fff001fede5 = t278;
    *(uint8_t*)0x7fff001fede4 = t279;
    *(uint8_t*)0x7fff001fede3 = t280;
    *(uint8_t*)0x7fff001fede2 = t281;
    *(uint8_t*)0x7fff001fede1 = t282;
    *(uint64_t*)0x7fff001fede0 = v4859;

    // 0x1800594bb: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4832;

    // 0x1800594df: mov qword ptr [rsi], rdx
    *(uint8_t*)0x7fff001fee47 = 0x2d;
    *(uint8_t*)0x7fff001fee46 = 0x15;
    *(uint8_t*)0x7fff001fee45 = 0xad;
    *(uint8_t*)0x7fff001fee44 = 0xa8;
    *(uint8_t*)0x7fff001fee43 = 0xa1;
    *(uint8_t*)0x7fff001fee42 = 0x7a;
    *(uint8_t*)0x7fff001fee41 = 0x9b;
    *(uint64_t*)0x7fff001fee40 = v4967;

    // 0x180059517: mov qword ptr [rsi + 8], rax
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v5047;

    // 0x180059533: mov qword ptr [rsi + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t283;
    *(uint8_t*)0x7fff001fee7e = t284;
    *(uint8_t*)0x7fff001fee7d = t285;
    *(uint8_t*)0x7fff001fee7c = t286;
    *(uint8_t*)0x7fff001fee7b = t287;
    *(uint8_t*)0x7fff001fee7a = t288;
    *(uint8_t*)0x7fff001fee79 = t289;
    *(uint64_t*)0x7fff001fee78 = v5082;

    // 0x180059555: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5125;

    // 0x18005955c: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = 0x2d;
    *(uint8_t*)0x7fff001fee26 = 0x15;
    *(uint8_t*)0x7fff001fee25 = 0xad;
    *(uint8_t*)0x7fff001fee24 = 0xa8;
    *(uint8_t*)0x7fff001fee23 = 0xa1;
    *(uint8_t*)0x7fff001fee22 = 0x74;
    *(uint8_t*)0x7fff001fee21 = 0x43;
    *(uint64_t*)0x7fff001fee20 = v5143;

    // 0x1800595f7: mov qword ptr [rcx + 0x78], rax
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v5319;

    // 0x18005960d: mov qword ptr [rcx + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v5356;

    // 0x180059660: mov qword ptr [rcx + 0x170], r15
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v5439;

    // 0x1800596b6: mov qword ptr [rcx + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x1;
    *(uint8_t*)0x7fff001fefdb = 0x80;
    *(uint8_t*)0x7fff001fefda = 0x39;
    *(uint8_t*)0x7fff001fefd9 = 0x84;
    *(uint64_t*)0x7fff001fefd8 = v5533;

    // 0x1800596d0: mov qword ptr [r10 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v5562;

    // 0x1803f83a9: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x83;
    *(uint64_t*)0x7fff001fee38 = 0x1803f83ae;

    // 0x1803f83b6: call 0x18000fb76
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x83;
    *(uint64_t*)0x7fff001feff8 = 0x1803f83bb;

    // 0x18000fb76: push rsi
    *(uint8_t*)0x7fff001feff7 = t290;
    *(uint8_t*)0x7fff001feff6 = t291;
    *(uint8_t*)0x7fff001feff5 = t292;
    *(uint8_t*)0x7fff001feff4 = t293;
    *(uint8_t*)0x7fff001feff3 = t294;
    *(uint8_t*)0x7fff001feff2 = t295;
    *(uint8_t*)0x7fff001feff1 = t296;
    *(uint64_t*)0x7fff001feff0 = v5733;

    // 0x18000fb77: push rdi
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint64_t*)0x7fff001fefe8 = v5691;

    // 0x18000fb78: push rbx
    *(uint8_t*)0x7fff001fefe7 = t297;
    *(uint8_t*)0x7fff001fefe6 = t298;
    *(uint8_t*)0x7fff001fefe5 = t299;
    *(uint8_t*)0x7fff001fefe4 = t300;
    *(uint8_t*)0x7fff001fefe3 = t301;
    *(uint8_t*)0x7fff001fefe2 = t302;
    *(uint8_t*)0x7fff001fefe1 = t303;
    *(uint64_t*)0x7fff001fefe0 = v5725;

    // 0x18000fbff: test r8, rcx
    *(bytes<0>*)<sym> = t304;
```
