# Devirtualized pseudocode — chain driver_14046f73c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14046f73c` |
| seed | `0x8ea2345f65759de4` |
| insns_emulated | `3365` |
| expected_insns | `683` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8e276fad54e82a86` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 663 |
| raw mem_writes | 6115 |
| stmts after lifting | 1622 |
| constant-only writes before fold | 979 |
| constant-only writes after fold  | 979 |
| byte-stores coalesced | 81 |
| stmts killed by DCE | 433 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.45 |

## Final register state (meta.final_regs)

```
   rax = 0x8e276fad54e8160e
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x8e276fad54e82a88
```

## CSE common sub-expressions

```
    t1 = (v3626 ^ v3624)
    t2 = (v3630 * v3624)
    t3 = (v3641 >> 0x3c)
    t4 = (v3650 >> 0x20)
    t5 = (v3652 >> (zext<64>(extract<7:0>(v3643)) & 0x3f))
    t6 = (v3668 ^ v3666)
    t7 = (v3670 * v3666)
    t8 = (v3681 >> 0x3c)
    t9 = (v3690 >> 0x20)
   t10 = (v3692 >> (zext<64>(extract<7:0>(v3683)) & 0x3f))
   t11 = (v3659 ^ v3637)
   t12 = (v3706 * v3624)
   t13 = (v3699 ^ v3677)
   t14 = (v3717 * v3666)
   t15 = (v3724 ^ v3713)
   t16 = (v3735 + v3728)
   t17 = (v3747 ^ v3745)
   t18 = (v3749 * v3745)
   t19 = (v3760 >> 0x3c)
   t20 = (v3769 >> 0x20)
   t21 = (v3771 >> (zext<64>(extract<7:0>(v3762)) & 0x3f))
   t22 = (v3778 ^ v3756)
   t23 = (v3785 * v3745)
   t24 = (v3792 ^ v3713)
   t25 = (v3803 ^ v3796)
   t26 = (v3814 ^ v3812)
   t27 = (v3827 * v3812)
   t28 = (v3838 >> 0x3c)
   t29 = (v3847 >> 0x20)
   t30 = (v3849 >> (zext<64>(extract<7:0>(v3840)) & 0x3f))
   t31 = (v3856 ^ v3834)
   t32 = (v3863 * v3812)
   t33 = (v3870 ^ v3713)
   t34 = (v3881 ^ v3874)
   t35 = (v3883 | v3805)
   t36 = concat(0x0, ((v3916 == 1) ? 0x1 : 0x0))
   t37 = (v3922 ^ v3920)
   t38 = (v3924 * v3920)
   t39 = (v3935 >> 0x3c)
   t40 = (v3944 >> 0x20)
   t41 = (v3946 >> (zext<64>(extract<7:0>(v3937)) & 0x3f))
   t42 = (v3953 ^ v3931)
   t43 = (v3960 * v3920)
   t44 = (v3967 ^ v3713)
   t45 = concat(0x0, ((v3986 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3992)
   t47 = (v3737 * v4000)
   t48 = (v4252 - v4224)
   t49 = (v4455 - v4462)
   t50 = (v4478 + v4470)
   t51 = (v4518 ^ v4516)
   t52 = (v4520 * v4516)
   t53 = (v4531 >> 0x3c)
   t54 = (v4540 >> 0x20)
   t55 = (v4542 >> (zext<64>(extract<7:0>(v4533)) & 0x3f))
   t56 = (v4558 ^ v4556)
   t57 = (v4560 * v4556)
   t58 = (v4571 >> 0x3c)
   t59 = (v4580 >> 0x20)
   t60 = (v4582 >> (zext<64>(extract<7:0>(v4573)) & 0x3f))
   t61 = (v4549 ^ v4527)
   t62 = (v4596 * v4516)
   t63 = (v4589 ^ v4567)
   t64 = (v4607 * v4556)
   t65 = (v4614 ^ v4603)
   t66 = (v4625 ^ v4618)
   t67 = (v4636 ^ v4634)
   t68 = (v4638 * v4634)
   t69 = (v4649 >> 0x3c)
   t70 = (v4658 >> 0x20)
   t71 = (v4660 >> (zext<64>(extract<7:0>(v4651)) & 0x3f))
   t72 = (v4667 ^ v4645)
   t73 = (v4674 * v4634)
   t74 = (v4681 ^ v4603)
   t75 = (v4692 ^ v4685)
   t76 = (v4710 - v4506)
   t77 = (v4694 | v4627)
   t78 = concat(extract<63:8>(v4627), ((v4753 == 1) ? 0x1 : 0x0))
   t79 = (v4759 ^ v4757)
   t80 = (v4761 * v4757)
   t81 = (v4772 >> 0x3c)
   t82 = (v4781 >> 0x20)
   t83 = (v4783 >> (zext<64>(extract<7:0>(v4774)) & 0x3f))
   t84 = (v4790 ^ v4768)
   t85 = (v4879 * v4757)
   t86 = concat(extract<63:8>(v4627), 0x0)
   t87 = (v4886 ^ v4603)
   t88 = concat(0x0, ((v4919 == 1) ? 0x1 : 0x0))
   t89 = (v4514 ^ v4925)
   t90 = (v4927 * v4925)
   t91 = (v4938 >> 0x3c)
   t92 = (v4947 >> 0x20)
   t93 = (v4949 >> (zext<64>(extract<7:0>(v4940)) & 0x3f))
   t94 = (v4956 ^ v4934)
   t95 = (v4985 * v4925)
   t96 = (v4992 ^ v4603)
   t97 = (v5003 - v4506)
   t98 = (v5065 + v5015)
   t99 = (v5249 - v5239)
  t100 = (v5436 - v4506)
  t101 = (v5470 + v5462)
  t102 = (v5239 + v4797)
  t103 = (v5496 + v5488)
  t104 = (v5520 - v5518)
  t105 = (v5522 * v5570)
  t106 = (v4849 - v5518)
  t107 = (v5577 + v5518)
  t108 = (v5581 - v5577)
  t109 = (v5703 * v5552)
  t110 = (v5715 + v5711)
  t111 = (v5751 + v5743)
  t112 = (v4823 - v5633)
  t113 = (v5783 + v4851)
  t114 = (v5810 * v5570)
  t115 = (v5808 + v5818)
  t116 = (v5830 - v5818)
  t117 = (v5935 + v4996)
  t118 = (v5992 * v5990)
  t119 = (v5990 + v5998)
  t120 = (v6026 + v6018)
  t121 = (v5994 + v5949)
  t122 = (v6080 + v6072)
  t123 = (v6082 + v5510)
  t124 = extract<63:56>(v2048)
  t125 = extract<55:48>(v2048)
  t126 = extract<47:40>(v2048)
  t127 = extract<39:32>(v2048)
  t128 = extract<31:24>(v2048)
  t129 = extract<23:16>(v2048)
  t130 = extract<15:8>(v2048)
  t131 = extract<63:56>(v2050)
  t132 = extract<55:48>(v2050)
  t133 = extract<47:40>(v2050)
  t134 = extract<39:32>(v2050)
  t135 = extract<31:24>(v2050)
  t136 = extract<23:16>(v2050)
  t137 = extract<15:8>(v2050)
  t138 = extract<63:56>(v2054)
  t139 = extract<55:48>(v2054)
  t140 = extract<47:40>(v2054)
  t141 = extract<39:32>(v2054)
  t142 = extract<31:24>(v2054)
  t143 = extract<23:16>(v2054)
  t144 = extract<15:8>(v2054)
  t145 = extract<63:56>(v2058)
  t146 = extract<55:48>(v2058)
  t147 = extract<47:40>(v2058)
  t148 = extract<39:32>(v2058)
  t149 = extract<31:24>(v2058)
  t150 = extract<23:16>(v2058)
  t151 = extract<15:8>(v2058)
  t152 = extract<63:56>(v2056)
  t153 = extract<55:48>(v2056)
  t154 = extract<47:40>(v2056)
  t155 = extract<39:32>(v2056)
  t156 = extract<31:24>(v2056)
  t157 = extract<23:16>(v2056)
  t158 = extract<15:8>(v2056)
  t159 = extract<63:56>(v2051)
  t160 = extract<55:48>(v2051)
  t161 = extract<47:40>(v2051)
  t162 = extract<39:32>(v2051)
  t163 = extract<31:24>(v2051)
  t164 = extract<23:16>(v2051)
  t165 = extract<15:8>(v2051)
  t166 = extract<63:56>(v2053)
  t167 = extract<55:48>(v2053)
  t168 = extract<47:40>(v2053)
  t169 = extract<39:32>(v2053)
  t170 = extract<31:24>(v2053)
  t171 = extract<23:16>(v2053)
  t172 = extract<15:8>(v2053)
  t173 = extract<63:56>(v2055)
  t174 = extract<55:48>(v2055)
  t175 = extract<47:40>(v2055)
  t176 = extract<39:32>(v2055)
  t177 = extract<31:24>(v2055)
  t178 = extract<23:16>(v2055)
  t179 = extract<15:8>(v2055)
  t180 = extract<63:56>(v2057)
  t181 = extract<55:48>(v2057)
  t182 = extract<47:40>(v2057)
  t183 = extract<39:32>(v2057)
  t184 = extract<31:24>(v2057)
  t185 = extract<23:16>(v2057)
  t186 = extract<15:8>(v2057)
  t187 = extract<63:56>(v2403)
  t188 = extract<55:48>(v2403)
  t189 = extract<47:40>(v2403)
  t190 = extract<39:32>(v2403)
  t191 = extract<31:24>(v2403)
  t192 = extract<23:16>(v2403)
  t193 = extract<15:8>(v2403)
  t194 = extract<63:56>(v2059)
  t195 = extract<55:48>(v2059)
  t196 = extract<47:40>(v2059)
  t197 = extract<39:32>(v2059)
  t198 = extract<31:24>(v2059)
  t199 = extract<23:16>(v2059)
  t200 = extract<15:8>(v2059)
  t201 = extract<63:56>(v2049)
  t202 = extract<55:48>(v2049)
  t203 = extract<47:40>(v2049)
  t204 = extract<39:32>(v2049)
  t205 = extract<31:24>(v2049)
  t206 = extract<23:16>(v2049)
  t207 = extract<15:8>(v2049)
  t208 = extract<63:56>(v3628)
  t209 = extract<55:48>(v3628)
  t210 = extract<47:40>(v3628)
  t211 = extract<39:32>(v3628)
  t212 = extract<31:24>(v3628)
  t213 = extract<23:16>(v3628)
  t214 = extract<15:8>(v3628)
  t215 = (v3971 - v3978)
  t216 = (extract<31:0>(v3990) & extract<31:0>(v3918))
  t217 = extract<63:56>(v3993)
  t218 = extract<55:48>(v3993)
  t219 = extract<47:40>(v3993)
  t220 = extract<39:32>(v3993)
  t221 = extract<31:24>(v3992)
  t222 = extract<23:16>(v3992)
  t223 = extract<15:8>(v3992)
  t224 = extract<63:56>(v4810)
  t225 = extract<55:48>(v4810)
  t226 = extract<47:40>(v4810)
  t227 = extract<39:32>(v4810)
  t228 = extract<31:24>(v4810)
  t229 = extract<23:16>(v4810)
  t230 = extract<15:8>(v4810)
  t231 = extract<63:56>(v4823)
  t232 = extract<55:48>(v4823)
  t233 = extract<47:40>(v4823)
  t234 = extract<39:32>(v4823)
  t235 = extract<31:24>(v4823)
  t236 = extract<23:16>(v4823)
  t237 = extract<15:8>(v4823)
  t238 = (v4897 - v4904)
  t239 = extract<63:56>((v4823 - v5633))
  t240 = extract<55:48>((v4823 - v5633))
  t241 = extract<47:40>((v4823 - v5633))
  t242 = extract<39:32>((v4823 - v5633))
  t243 = extract<31:24>((v4823 - v5633))
  t244 = extract<23:16>((v4823 - v5633))
  t245 = extract<15:8>((v4823 - v5633))
  t246 = extract<63:56>(v5510)
  t247 = extract<55:48>(v5510)
  t248 = extract<47:40>(v5510)
  t249 = extract<39:32>(v5510)
  t250 = extract<31:24>(v5510)
  t251 = extract<23:16>(v5510)
  t252 = extract<15:8>(v5510)
  t253 = extract<63:56>(v5612)
  t254 = extract<55:48>(v5612)
  t255 = extract<47:40>(v5612)
  t256 = extract<39:32>(v5612)
  t257 = extract<31:24>(v5612)
  t258 = extract<23:16>(v5612)
  t259 = extract<15:8>(v5612)
  t260 = extract<63:56>(v5787)
  t261 = extract<55:48>(v5787)
  t262 = extract<47:40>(v5787)
  t263 = extract<39:32>(v5787)
  t264 = extract<31:24>(v5787)
  t265 = extract<23:16>(v5787)
  t266 = extract<15:8>(v5787)
  t267 = extract<63:56>(v5844)
  t268 = extract<55:48>(v5844)
  t269 = extract<47:40>(v5844)
  t270 = extract<39:32>(v5844)
  t271 = extract<31:24>(v5844)
  t272 = extract<23:16>(v5844)
  t273 = extract<15:8>(v5844)
  t274 = extract<7:0>(v6156)
  t275 = (0x2 * extract<7:0>(v6156))
  t276 = (0x3 * extract<7:0>(v6156))
  t277 = (0x4 * extract<7:0>(v6156))
  t278 = (0x5 * extract<7:0>(v6156))
  t279 = (0x6 * extract<7:0>(v6156))
  t280 = (0x7 * extract<7:0>(v6156))
  t281 = (0x8 * extract<7:0>(v6156))
  t282 = (0x9 * extract<7:0>(v6156))
  t283 = (0xa * extract<7:0>(v6156))
  t284 = (0xb * extract<7:0>(v6156))
  t285 = (0xc * extract<7:0>(v6156))
  t286 = (0xd * extract<7:0>(v6156))
  t287 = (0xe * extract<7:0>(v6156))
  t288 = (0xf * extract<7:0>(v6156))
  t289 = (0x10 * extract<7:0>(v6156))
  t290 = (0x11 * extract<7:0>(v6156))
  t291 = (0x12 * extract<7:0>(v6156))
  t292 = (0x13 * extract<7:0>(v6156))
  t293 = (0x14 * extract<7:0>(v6156))
  t294 = (0x15 * extract<7:0>(v6156))
  t295 = (0x16 * extract<7:0>(v6156))
  t296 = (0x17 * extract<7:0>(v6156))
  t297 = (0x18 * extract<7:0>(v6156))
  t298 = (0x19 * extract<7:0>(v6156))
  t299 = (0x1a * extract<7:0>(v6156))
  t300 = (0x1b * extract<7:0>(v6156))
  t301 = (0x1c * extract<7:0>(v6156))
  t302 = (0x1d * extract<7:0>(v6156))
  t303 = (0x1e * extract<7:0>(v6156))
  t304 = (0x1f * extract<7:0>(v6156))
  t305 = (0x20 * extract<7:0>(v6156))
  t306 = (0x21 * extract<7:0>(v6156))
  t307 = (0x22 * extract<7:0>(v6156))
  t308 = (0x23 * extract<7:0>(v6156))
  t309 = (0x24 * extract<7:0>(v6156))
  t310 = (0x25 * extract<7:0>(v6156))
  t311 = (0x26 * extract<7:0>(v6156))
  t312 = (0x27 * extract<7:0>(v6156))
  t313 = (0x28 * extract<7:0>(v6156))
  t314 = (0x29 * extract<7:0>(v6156))
  t315 = (0x2a * extract<7:0>(v6156))
  t316 = (0x2b * extract<7:0>(v6156))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1416d9281: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140b05bd0: mov rbp, rsp
    rbp = v2783;

    // 0x140b05bde: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x140b05be6: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x140b05bee: mov rsi, qword ptr [r12 + 0x1a0]
    rsi = v2744;

    // 0x140b05c74: sub rcx, rdx
    rcx = v2957;

    // 0x140b05c8b: add r8, rdx
    r8 = v2987;

    // 0x140b05c8e: add r8, rsi
    r8 = v2995;

    // 0x140b05c9f: mov rsi, r13
    rsi = v2818;

    // 0x140b05cb0: mov rax, rsi
    rax = v3026;

    // 0x140b05cb6: mov rdi, rax
    rdi = v3037;

    // 0x140b05cd1: mov rax, rcx
    rax = v3044;

    // 0x140b05cd9: add rax, rdi
    rax = v3042;

    // 0x140b05ce6: lea rdi, [rax + rsi]
    rdi = v3088;

    // 0x140b05ced: mov rcx, rax
    rcx = v3080;

    // 0x140b05cf3: add rcx, rcx
    rcx = v3102;

    // 0x140b05cf6: mov r9, rdi
    r9 = v3090;

    // 0x140b05cf9: sub rdi, rcx
    rdi = v3090;

    // 0x140b05cff: mov r12, rax
    r12 = v3080;

    // 0x140b05d49: mov r14, r13
    r14 = v2818;

    // 0x140b05d4f: mov r15, r13
    r15 = v2818;

    // 0x140b05d60: mov r11, rbx
    r11 = v3277;

    // 0x140b05d6e: add r11, r9
    r11 = v3290;

    // 0x140b05d78: mov rax, r10
    rax = v3302;

    // 0x140b05d7f: add rax, r11
    rax = v3294;

    // 0x140b05d8c: add rsi, rsi
    rsi = v3331;

    // 0x140b05d99: lea rdx, [rax + rdi]
    rdx = v3346;

    // 0x140b05d9d: mov rcx, rdx
    rcx = v3348;

    // 0x140b05da0: sub rdx, rsi
    rdx = v3348;

    // 0x140b05da3: mov rsi, r13
    rsi = v2818;

    // 0x140b05ddd: mov rsi, rbx
    rsi = v3432;

    // 0x140b05e14: mov r14, qword ptr [rbp - 0x40]
    r14 = v2673;

    // 0x140b05e18: mov rdi, qword ptr [r14 + 0x88]
    rdi = v2058;

    // 0x140b05e3b: mov r11, rdx
    r11 = v3603;

    // 0x140b05e4f: mov rdx, rdi
    rdx = v3551;

    // 0x140b05e52: mov r8, rdi
    r8 = v3551;

    // 0x140b05e55: xor rdx, rax
    rdx = t1;

    // 0x140b05e58: imul rdx, rax
    rdx = t2;

    // 0x140b05e5c: mov rcx, rdx
    rcx = v3637;

    // 0x140b05e5f: shr rcx, 0x3c
    rcx = t3;

    // 0x140b05e63: mov rsi, rdx
    rsi = v3637;

    // 0x140b05e66: shr rsi, 0x20
    rsi = t4;

    // 0x140b05e6a: shr rsi, cl
    rsi = t5;

    // 0x140b05e77: mov r9, r8
    r9 = v3628;

    // 0x140b05e7a: xor r9, rdi
    r9 = t6;

    // 0x140b05e7d: imul r9, rdi
    r9 = t7;

    // 0x140b05e81: mov rcx, r9
    rcx = v3677;

    // 0x140b05e84: shr rcx, 0x3c
    rcx = t8;

    // 0x140b05e88: mov r10, r9
    r10 = v3677;

    // 0x140b05e8b: shr r10, 0x20
    r10 = t9;

    // 0x140b05e8f: shr r10, cl
    r10 = t10;

    // 0x140b05e92: xor rsi, rdx
    rsi = t11;

    // 0x140b05e95: imul rsi, rax
    rsi = t12;

    // 0x140b05e99: xor r10, r9
    r10 = t13;

    // 0x140b05e9c: imul r10, rdi
    r10 = t14;

    // 0x140b05ea0: xor r10, rsi
    r10 = t15;

    // 0x140b05ead: add rdx, r10
    rdx = t16;

    // 0x140b05eba: mov rdi, r8
    rdi = v3628;

    // 0x140b05ebd: xor rdi, rax
    rdi = t17;

    // 0x140b05ec0: imul rdi, rax
    rdi = t18;

    // 0x140b05ec4: mov rcx, rdi
    rcx = v3756;

    // 0x140b05ec7: shr rcx, 0x3c
    rcx = t19;

    // 0x140b05ecb: mov r10, rdi
    r10 = v3756;

    // 0x140b05ece: shr r10, 0x20
    r10 = t20;

    // 0x140b05ed2: shr r10, cl
    r10 = t21;

    // 0x140b05ed5: xor r10, rdi
    r10 = t22;

    // 0x140b05ed8: imul r10, rax
    r10 = t23;

    // 0x140b05edc: xor r10, rsi
    r10 = t24;

    // 0x140b05ee9: xor r9, r10
    r9 = t25;

    // 0x140b05ef6: mov rdi, r8
    rdi = v3628;

    // 0x140b05f00: xor rdi, rax
    rdi = t26;

    // 0x140b05f03: imul rdi, rax
    rdi = t27;

    // 0x140b05f07: mov rcx, rdi
    rcx = v3834;

    // 0x140b05f0a: shr rcx, 0x3c
    rcx = t28;

    // 0x140b05f0e: mov r10, rdi
    r10 = v3834;

    // 0x140b05f11: shr r10, 0x20
    r10 = t29;

    // 0x140b05f15: shr r10, cl
    r10 = t30;

    // 0x140b05f18: xor r10, rdi
    r10 = t31;

    // 0x140b05f1b: imul r10, rax
    r10 = t32;

    // 0x140b05f1f: xor r10, rsi
    r10 = t33;

    // 0x140b05f2c: xor rcx, r10
    rcx = t34;

    // 0x140b05f2f: mov rax, r11
    rax = v3611;

    // 0x140b05f37: add rax, r12
    rax = v3243;

    // 0x140b05f3c: or rcx, r9
    rcx = t35;

    // 0x140b05f3f: sete dil
    rdi = t36;

    // 0x140b05f4d: mov r10, r8
    r10 = v3628;

    // 0x140b05f50: xor r10, r9
    r10 = t37;

    // 0x140b05f53: imul r10, r9
    r10 = t38;

    // 0x140b05f57: mov rcx, r10
    rcx = v3931;

    // 0x140b05f5a: shr rcx, 0x3c
    rcx = t39;

    // 0x140b05f5e: mov r11, r10
    r11 = v3931;

    // 0x140b05f61: shr r11, 0x20
    r11 = t40;

    // 0x140b05f65: shr r11, cl
    r11 = t41;

    // 0x140b05f68: xor r11, r10
    r11 = t42;

    // 0x140b05f6b: imul r11, r9
    r11 = t43;

    // 0x140b05f6f: xor r11, rsi
    r11 = t44;

    // 0x140b05f84: sete cl
    rcx = t45;

    // 0x140b05f87: and ecx, edi
    rcx = t46;

    // 0x140b05f89: mov r8, rcx
    r8 = v3993;

    // 0x140b05f9d: mov r9, r13
    r9 = v2818;

    // 0x140b05fa0: xor r9, rdi
    r9 = v4013;

    // 0x140b05fa7: mov rcx, r9
    rcx = v4024;

    // 0x140b05fae: mov rsi, r9
    rsi = v4024;

    // 0x140b05fc5: mov r11, r13
    r11 = v2818;

    // 0x140b05fc8: xor r11, r10
    r11 = v4060;

    // 0x140b05fcf: mov rcx, r11
    rcx = v4071;

    // 0x140b05fd6: mov r9, r11
    r9 = v4071;

    // 0x140b05ff8: mov r10, r13
    r10 = v2818;

    // 0x140b05ffb: mov r15, r13
    r15 = v2818;

    // 0x140b05ffe: xor r10, rdi
    r10 = v4122;

    // 0x140b06005: mov rcx, r10
    rcx = v4135;

    // 0x140b0600c: mov r11, r10
    r11 = v4135;

    // 0x140b06023: mov r9, rcx
    r9 = v4166;

    // 0x140b0604b: imul rdx, r8
    rdx = t47;

    // 0x140b0604f: mov r13, qword ptr [rbp - 0x20]
    r13 = v2820;

    // 0x140b06056: mov r8, qword ptr [rbp - 0x10]
    r8 = v2873;

    // 0x140b0606b: sub rdi, rdx
    rdi = t48;

    // 0x140b06072: mov rcx, r9
    rcx = v4173;

    // 0x140b06085: mov r10, r15
    r10 = v4126;

    // 0x140b0608c: xor r10, r9
    r10 = v4277;

    // 0x140b06093: mov rcx, r10
    rcx = v4299;

    // 0x140b0609a: mov r11, r10
    r11 = v4299;

    // 0x140b060ca: mov rbx, rcx
    rbx = v4380;

    // 0x140b060d7: mov r10, r15
    r10 = v4126;

    // 0x140b060da: xor r10, r9
    r10 = v4384;

    // 0x140b060e1: mov rcx, r10
    rcx = v4395;

    // 0x140b060e8: mov r11, r10
    r11 = v4395;

    // 0x140b06106: add rdi, rdx
    rdi = v4224;

    // 0x140b06109: sub r11, rdi
    r11 = t49;

    // 0x140b06116: add r12, r11
    r12 = t50;

    // 0x140b0612a: mov r15, r13
    r15 = v4228;

    // 0x140b06131: add r12, rdi
    r12 = v4462;

    // 0x140b06134: mov rdx, qword ptr [r14 + 0xe8]
    rdx = v2051;

    // 0x140b06145: mov r8, rdx
    r8 = v4514;

    // 0x140b06148: xor r8, rdi
    r8 = t51;

    // 0x140b0614b: imul r8, rdi
    r8 = t52;

    // 0x140b0614f: mov rcx, r8
    rcx = v4527;

    // 0x140b06152: shr rcx, 0x3c
    rcx = t53;

    // 0x140b06156: mov r13, r8
    r13 = v4527;

    // 0x140b06159: shr r13, 0x20
    r13 = t54;

    // 0x140b0615d: shr r13, cl
    r13 = t55;

    // 0x140b0616a: mov r10, rdx
    r10 = v4514;

    // 0x140b0616d: xor r10, r9
    r10 = t56;

    // 0x140b06170: imul r10, r9
    r10 = t57;

    // 0x140b06174: mov rcx, r10
    rcx = v4567;

    // 0x140b06177: shr rcx, 0x3c
    rcx = t58;

    // 0x140b0617b: mov r11, r10
    r11 = v4567;

    // 0x140b0617e: shr r11, 0x20
    r11 = t59;

    // 0x140b06182: shr r11, cl
    r11 = t60;

    // 0x140b06185: xor r13, r8
    r13 = t61;

    // 0x140b06188: imul r13, rdi
    r13 = t62;

    // 0x140b0618c: xor r11, r10
    r11 = t63;

    // 0x140b0618f: imul r11, r9
    r11 = t64;

    // 0x140b06193: xor r11, r13
    r11 = t65;

    // 0x140b061a0: xor rdi, r11
    rdi = t66;

    // 0x140b061ad: mov r9, rdx
    r9 = v4514;

    // 0x140b061b0: xor r9, r8
    r9 = t67;

    // 0x140b061b3: imul r9, r8
    r9 = t68;

    // 0x140b061b7: mov rcx, r9
    rcx = v4645;

    // 0x140b061ba: shr rcx, 0x3c
    rcx = t69;

    // 0x140b061be: mov r10, r9
    r10 = v4645;

    // 0x140b061c1: shr r10, 0x20
    r10 = t70;

    // 0x140b061c5: shr r10, cl
    r10 = t71;

    // 0x140b061c8: xor r10, r9
    r10 = t72;

    // 0x140b061cb: imul r10, r8
    r10 = t73;

    // 0x140b061cf: xor r10, r13
    r10 = t74;

    // 0x140b061dc: xor rcx, r10
    rcx = t75;

    // 0x140b061ef: sub r9, r12
    r9 = t76;

    // 0x140b06202: or rcx, rdi
    rcx = t77;

    // 0x140b06205: sete dil
    rdi = t78;

    // 0x140b06213: mov r9, rdx
    r9 = v4514;

    // 0x140b06216: xor r9, r8
    r9 = t79;

    // 0x140b06219: imul r9, r8
    r9 = t80;

    // 0x140b0621d: mov rcx, r9
    rcx = v4768;

    // 0x140b06220: shr rcx, 0x3c
    rcx = t81;

    // 0x140b06224: mov r10, r9
    r10 = v4768;

    // 0x140b06227: shr r10, 0x20
    r10 = t82;

    // 0x140b0622b: shr r10, cl
    r10 = t83;

    // 0x140b0622e: mov r11, qword ptr [r14]
    r11 = v2710;

    // 0x140b06235: mov r11, qword ptr [r14 + 8]
    r11 = v2048;

    // 0x140b0623d: mov r11, qword ptr [r14 + 0x50]
    r11 = v2054;

    // 0x140b06245: mov r11, qword ptr [r14 + 0xc0]
    r11 = v2390;

    // 0x140b06250: mov r15, qword ptr [r14 + 0x150]
    r15 = v2403;

    // 0x140b06257: mov r11, qword ptr [r14 + 0x198]
    r11 = v2729;

    // 0x140b0626c: mov r11, qword ptr [rbp - 0x18]
    r11 = v3003;

    // 0x140b06274: xor r10, r9
    r10 = t84;

    // 0x140b06277: imul r10, r8
    r10 = t85;

    // 0x140b0627b: and dil, sil
    rdi = t86;

    // 0x140b0627e: xor r10, r13
    r10 = t87;

    // 0x140b06290: sete cl
    rcx = t88;

    // 0x140b06293: mov rsi, rcx
    rsi = v4921;

    // 0x140b062a0: xor rdx, rax
    rdx = t89;

    // 0x140b062a3: imul rdx, rax
    rdx = t90;

    // 0x140b062a7: mov rcx, rdx
    rcx = v4934;

    // 0x140b062aa: shr rcx, 0x3c
    rcx = t91;

    // 0x140b062ae: mov r14, rdx
    r14 = v4934;

    // 0x140b062b1: shr r14, 0x20
    r14 = t92;

    // 0x140b062b5: shr r14, cl
    r14 = t93;

    // 0x140b062be: mov r8, rsi
    r8 = v4965;

    // 0x140b062c5: xor r14, rdx
    r14 = t94;

    // 0x140b062c8: imul r14, rax
    r14 = t95;

    // 0x140b062cc: xor r14, r13
    r14 = t96;

    // 0x140b062cf: mov rdx, r14
    rdx = v4996;

    // 0x140b062d2: sub rdx, r12
    rdx = t97;

    // 0x140b062d5: mov r10, qword ptr [rbp - 0x30]
    r10 = v4733;

    // 0x140b062d9: sub rdx, r10
    rdx = v5005;

    // 0x140b062e6: mov r9, qword ptr [rbp - 0x28]
    r9 = v4126;

    // 0x140b062ea: mov rdi, r9
    rdi = v5025;

    // 0x140b062ed: xor rdi, rax
    rdi = v5023;

    // 0x140b062f4: mov rcx, rdi
    rcx = v5036;

    // 0x140b062fb: mov rsi, rdi
    rsi = v5036;

    // 0x140b0630f: add rbx, rdx
    rbx = t98;

    // 0x140b06323: mov rdi, r9
    rdi = v5025;

    // 0x140b06326: xor rdi, rax
    rdi = v5086;

    // 0x140b0632d: mov rcx, rdi
    rcx = v5097;

    // 0x140b06334: mov rdx, rdi
    rdx = v5097;

    // 0x140b06352: mov rdi, r9
    rdi = v5025;

    // 0x140b06355: xor rdi, rax
    rdi = v5144;

    // 0x140b0635c: mov rcx, rdi
    rcx = v5155;

    // 0x140b06363: mov r9, rdi
    r9 = v5155;

    // 0x140b06395: mov rax, qword ptr [rbp - 0x20]
    rax = v2820;

    // 0x140b0639c: mov rax, qword ptr [rbp - 0x68]
    rax = v2935;

    // 0x140b063a7: add rdi, r12
    rdi = v4506;

    // 0x140b063b4: mov r10, r11
    r10 = v5247;

    // 0x140b063b7: sub r10, rdi
    r10 = t99;

    // 0x140b063da: mov r8, qword ptr [rbp - 0x28]
    r8 = v4126;

    // 0x140b063de: mov rdx, r8
    rdx = v5294;

    // 0x140b063e1: xor rdx, r9
    rdx = v5292;

    // 0x140b063e8: mov rcx, rdx
    rcx = v5305;

    // 0x140b063ef: mov rax, rdx
    rax = v5305;

    // 0x140b06428: xor r8, rax
    r8 = v5380;

    // 0x140b0642f: mov rcx, r8
    rcx = v5389;

    // 0x140b06436: mov r13, r8
    r13 = v5389;

    // 0x140b0644a: mov rax, r13
    rax = v5429;

    // 0x140b0644d: sub rax, r12
    rax = t100;

    // 0x140b06450: sub rax, qword ptr [rbp - 0x30]
    rax = v5438;

    // 0x140b06454: sub rax, rbx
    rax = v5446;

    // 0x140b06457: sub rax, r10
    rax = v5454;

    // 0x140b06464: add rdx, rax
    rdx = t101;

    // 0x140b06467: add rdi, qword ptr [rbp - 0x58]
    rdi = t102;

    // 0x140b0646b: add rdi, r10
    rdi = v5480;

    // 0x140b06478: add rcx, rdi
    rcx = t103;

    // 0x140b0647f: add rcx, rdx
    rcx = v5498;

    // 0x140b06482: mov rax, qword ptr [rbp - 0xa8]
    rax = v3628;

    // 0x140b06489: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4810;

    // 0x140b0648d: sub rdi, rax
    rdi = t104;

    // 0x140b06490: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4720;

    // 0x140b06494: or rdx, qword ptr [rbp - 0x38]
    rdx = v4965;

    // 0x140b0649c: mov r8, qword ptr [rbp - 0x60]
    r8 = v4234;

    // 0x140b064a0: mov r10, qword ptr [rbp - 0x90]
    r10 = v3993;

    // 0x140b064a7: or r8, r10
    r8 = v5552;

    // 0x140b064aa: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4426;

    // 0x140b064ae: or r8, rsi
    r8 = v5554;

    // 0x140b064b1: or r8, rdx
    r8 = v5563;

    // 0x140b064b4: imul rdi, r8
    rdi = t105;

    // 0x140b064b8: sub r15, rax
    r15 = t106;

    // 0x140b064bb: lea rdx, [rdi + rax]
    rdx = t107;

    // 0x140b064bf: sub r15, rdi
    r15 = t108;

    // 0x140b064c2: mov rax, r9
    rax = v5373;

    // 0x140b064c5: or rax, qword ptr [rbp - 0x18]
    rax = v5259;

    // 0x140b064cd: add r15, rdx
    r15 = v5589;

    // 0x140b064d0: mov r12, qword ptr [rbp - 0x88]
    r12 = v4362;

    // 0x140b064de: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2820;

    // 0x140b064e4: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4851;

    // 0x140b064fa: mov r12, qword ptr [rbp - 0x40]
    r12 = v2673;

    // 0x140b0650a: mov r15, rsi
    r15 = v5561;

    // 0x140b0650d: or r15, qword ptr [rbp - 0x60]
    r15 = v4234;

    // 0x140b06518: imul r11, r10
    r11 = t109;

    // 0x140b06526: add rsi, r11
    rsi = t110;

    // 0x140b06532: sub r11, r15
    r11 = v5711;

    // 0x140b0653f: add rdx, r11
    rdx = t111;

    // 0x140b06542: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5532;

    // 0x140b0654a: or rsi, rax
    rsi = v5601;

    // 0x140b06550: or rsi, rdi
    rsi = v5774;

    // 0x140b06553: imul rsi, qword ptr [rbp - 0x50]
    rsi = t112;

    // 0x140b06558: add rsi, qword ptr [rbp - 0x48]
    rsi = t113;

    // 0x140b06561: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4126;

    // 0x140b06565: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v3243;

    // 0x140b0656f: imul rsi, r8
    rsi = t114;

    // 0x140b06573: add rdi, rsi
    rdi = t115;

    // 0x140b06576: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3603;

    // 0x140b0657d: sub r8, rsi
    r8 = t116;

    // 0x140b06584: add r8, rdi
    r8 = v5822;

    // 0x140b0659d: mov rbx, qword ptr [rbp - 0x58]
    rbx = v4797;

    // 0x140b065a1: mov rsi, rbx
    rsi = v5872;

    // 0x140b065c8: add rsi, rdi
    rsi = v5904;

    // 0x140b065dd: add rax, r14
    rax = t117;

    // 0x140b065e5: mov r8, qword ptr [rbp - 0x80]
    r8 = v4836;

    // 0x140b065e9: mov rdi, rbx
    rdi = v5872;

    // 0x140b065fc: add rsi, rax
    rsi = v5963;

    // 0x140b06611: mov rsi, r10
    rsi = v5552;

    // 0x140b06614: imul rsi, rax
    rsi = t118;

    // 0x140b06618: sub r11, rdx
    r11 = v5743;

    // 0x140b0661b: add rax, r11
    rax = t119;

    // 0x140b06623: sub r11, rax
    r11 = v5998;

    // 0x140b06630: add rdi, r11
    rdi = t120;

    // 0x140b06637: add rsi, r8
    rsi = t121;

    // 0x140b0663a: add rsi, r15
    rsi = v6040;

    // 0x140b0663d: add rsi, rdx
    rsi = v6048;

    // 0x140b06640: add rsi, rax
    rsi = v6056;

    // 0x140b06643: add rsi, rdi
    rsi = v6064;

    // 0x140b06650: add rax, rsi
    rax = t122;

    // 0x140b06653: add rax, rcx
    rax = t123;

    // 0x140b0665d: pop rbp
    rbp = v2057;

    // 0x140436f50: mov rsp, r12
    rsp = v5668;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5612;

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
    r14 = v5787;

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
    rax = v5844;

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
    rdx = v2049;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140436f60: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t124;
    *(uint8_t*)0x7fff001fee4e = t125;
    *(uint8_t*)0x7fff001fee4d = t126;
    *(uint8_t*)0x7fff001fee4c = t127;
    *(uint8_t*)0x7fff001fee4b = t128;
    *(uint8_t*)0x7fff001fee4a = t129;
    *(uint8_t*)0x7fff001fee49 = t130;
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
    *(uint8_t*)0x7fff001fee77 = t131;
    *(uint8_t*)0x7fff001fee76 = t132;
    *(uint8_t*)0x7fff001fee75 = t133;
    *(uint8_t*)0x7fff001fee74 = t134;
    *(uint8_t*)0x7fff001fee73 = t135;
    *(uint8_t*)0x7fff001fee72 = t136;
    *(uint8_t*)0x7fff001fee71 = t137;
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
    *(uint8_t*)0x7fff001fee97 = t138;
    *(uint8_t*)0x7fff001fee96 = t139;
    *(uint8_t*)0x7fff001fee95 = t140;
    *(uint8_t*)0x7fff001fee94 = t141;
    *(uint8_t*)0x7fff001fee93 = t142;
    *(uint8_t*)0x7fff001fee92 = t143;
    *(uint8_t*)0x7fff001fee91 = t144;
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
    *(uint8_t*)0x7fff001feecf = t145;
    *(uint8_t*)0x7fff001feece = t146;
    *(uint8_t*)0x7fff001feecd = t147;
    *(uint8_t*)0x7fff001feecc = t148;
    *(uint8_t*)0x7fff001feecb = t149;
    *(uint8_t*)0x7fff001feeca = t150;
    *(uint8_t*)0x7fff001feec9 = t151;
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
    *(uint8_t*)0x7fff001fee27 = t152;
    *(uint8_t*)0x7fff001fee26 = t153;
    *(uint8_t*)0x7fff001fee25 = t154;
    *(uint8_t*)0x7fff001fee24 = t155;
    *(uint8_t*)0x7fff001fee23 = t156;
    *(uint8_t*)0x7fff001fee22 = t157;
    *(uint8_t*)0x7fff001fee21 = t158;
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
    *(uint8_t*)0x7fff001fef2f = t159;
    *(uint8_t*)0x7fff001fef2e = t160;
    *(uint8_t*)0x7fff001fef2d = t161;
    *(uint8_t*)0x7fff001fef2c = t162;
    *(uint8_t*)0x7fff001fef2b = t163;
    *(uint8_t*)0x7fff001fef2a = t164;
    *(uint8_t*)0x7fff001fef29 = t165;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t166;
    *(uint8_t*)0x7fff001fef3e = t167;
    *(uint8_t*)0x7fff001fef3d = t168;
    *(uint8_t*)0x7fff001fef3c = t169;
    *(uint8_t*)0x7fff001fef3b = t170;
    *(uint8_t*)0x7fff001fef3a = t171;
    *(uint8_t*)0x7fff001fef39 = t172;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t173;
    *(uint8_t*)0x7fff001fef46 = t174;
    *(uint8_t*)0x7fff001fef45 = t175;
    *(uint8_t*)0x7fff001fef44 = t176;
    *(uint8_t*)0x7fff001fef43 = t177;
    *(uint8_t*)0x7fff001fef42 = t178;
    *(uint8_t*)0x7fff001fef41 = t179;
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
    *(uint8_t*)0x7fff001fef67 = t180;
    *(uint8_t*)0x7fff001fef66 = t181;
    *(uint8_t*)0x7fff001fef65 = t182;
    *(uint8_t*)0x7fff001fef64 = t183;
    *(uint8_t*)0x7fff001fef63 = t184;
    *(uint8_t*)0x7fff001fef62 = t185;
    *(uint8_t*)0x7fff001fef61 = t186;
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
    *(uint8_t*)0x7fff001fef97 = t187;
    *(uint8_t*)0x7fff001fef96 = t188;
    *(uint8_t*)0x7fff001fef95 = t189;
    *(uint8_t*)0x7fff001fef94 = t190;
    *(uint8_t*)0x7fff001fef93 = t191;
    *(uint8_t*)0x7fff001fef92 = t192;
    *(uint8_t*)0x7fff001fef91 = t193;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t194;
    *(uint8_t*)0x7fff001fef9e = t195;
    *(uint8_t*)0x7fff001fef9d = t196;
    *(uint8_t*)0x7fff001fef9c = t197;
    *(uint8_t*)0x7fff001fef9b = t198;
    *(uint8_t*)0x7fff001fef9a = t199;
    *(uint8_t*)0x7fff001fef99 = t200;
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
    *(uint8_t*)0x7fff001fefb7 = t201;
    *(uint8_t*)0x7fff001fefb6 = t202;
    *(uint8_t*)0x7fff001fefb5 = t203;
    *(uint8_t*)0x7fff001fefb4 = t204;
    *(uint8_t*)0x7fff001fefb3 = t205;
    *(uint8_t*)0x7fff001fefb2 = t206;
    *(uint8_t*)0x7fff001fefb1 = t207;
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

    // 0x14046f753: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1416d9292: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1416d92a0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1416d92b5: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x140b05bcf: push rbp
    *(uint8_t*)0x7fff001fee37 = t180;
    *(uint8_t*)0x7fff001fee36 = t181;
    *(uint8_t*)0x7fff001fee35 = t182;
    *(uint8_t*)0x7fff001fee34 = t183;
    *(uint8_t*)0x7fff001fee33 = t184;
    *(uint8_t*)0x7fff001fee32 = t185;
    *(uint8_t*)0x7fff001fee31 = t186;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140b05bda: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xee;
    *(uint64_t*)0x7fff001fedf0 = v2673;

    // 0x140b05c0d: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xb8d003b2b8a69851;

    // 0x140b05c10: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x140b05c20: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xb8d003b2b8a69852;

    // 0x140b05c23: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x22;
    *(uint8_t*)0x7fff001fee16 = 0xab;
    *(uint8_t*)0x7fff001fee15 = 0xc2;
    *(uint8_t*)0x7fff001fee14 = 0xe6;
    *(uint8_t*)0x7fff001fee13 = 0x2e;
    *(uint8_t*)0x7fff001fee12 = 0x8f;
    *(uint8_t*)0x7fff001fee11 = 0x76;
    *(uint64_t*)0x7fff001fee10 = v2820;

    // 0x140b05c2b: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2873;

    // 0x140b05c59: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x4a86f83db9a4748a;

    // 0x140b05c60: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v2935;

    // 0x140b05c91: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v3003;

    // 0x140b05d24: cmp rdi, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b05d2c: cmp r9, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b05de7: cmp r9, r11
    *(bytes<0>*)<sym> = v3290;

    // 0x140b05df4: cmp r11, rbx
    *(bytes<0>*)<sym> = v3425;

    // 0x140b05e0b: cmp rcx, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b05e1f: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b05e2e: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x8e;
    *(uint8_t*)0x7fff001fed86 = 0x27;
    *(uint8_t*)0x7fff001fed85 = 0x6f;
    *(uint8_t*)0x7fff001fed84 = 0xad;
    *(uint8_t*)0x7fff001fed83 = 0x54;
    *(uint8_t*)0x7fff001fed82 = 0xe8;
    *(uint8_t*)0x7fff001fed81 = 0x16;
    *(uint64_t*)0x7fff001fed80 = v3243;

    // 0x140b05e3e: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0xaa;
    *(uint8_t*)0x7fff001fed7e = 0xfa;
    *(uint8_t*)0x7fff001fed7d = 0x78;
    *(uint8_t*)0x7fff001fed7c = 0x42;
    *(uint8_t*)0x7fff001fed7b = 0x27;
    *(uint8_t*)0x7fff001fed7a = 0xb2;
    *(uint8_t*)0x7fff001fed79 = 0x33;
    *(uint64_t*)0x7fff001fed78 = v3603;

    // 0x140b05ef9: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t208;
    *(uint8_t*)0x7fff001fed8e = t209;
    *(uint8_t*)0x7fff001fed8d = t210;
    *(uint8_t*)0x7fff001fed8c = t211;
    *(uint8_t*)0x7fff001fed8b = t212;
    *(uint8_t*)0x7fff001fed8a = t213;
    *(uint8_t*)0x7fff001fed89 = t214;
    *(uint64_t*)0x7fff001fed88 = v3628;

    // 0x140b05f7c: cmp r11, rcx
    *(bytes<0>*)<sym> = t215;

    // 0x140b05f87: and ecx, edi
    *(bytes<0>*)<sym> = t216;

    // 0x140b05f8c: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t217;
    *(uint8_t*)0x7fff001feda6 = t218;
    *(uint8_t*)0x7fff001feda5 = t219;
    *(uint8_t*)0x7fff001feda4 = t220;
    *(uint8_t*)0x7fff001feda3 = t221;
    *(uint8_t*)0x7fff001feda2 = t222;
    *(uint8_t*)0x7fff001feda1 = t223;
    *(uint64_t*)0x7fff001feda0 = v3993;

    // 0x140b06026: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x75;
    *(uint8_t*)0x7fff001fed96 = 0x3;
    *(uint8_t*)0x7fff001fed95 = 0x2f;
    *(uint8_t*)0x7fff001fed94 = 0x45;
    *(uint8_t*)0x7fff001fed93 = 0xe3;
    *(uint8_t*)0x7fff001fed92 = 0xf0;
    *(uint8_t*)0x7fff001fed91 = 0xf5;
    *(uint64_t*)0x7fff001fed90 = v4166;

    // 0x140b06044: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x23;
    *(uint8_t*)0x7fff001fed9e = 0xdf;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xaa;
    *(uint8_t*)0x7fff001fed9b = 0x77;
    *(uint8_t*)0x7fff001fed9a = 0x4e;
    *(uint8_t*)0x7fff001fed99 = 0x9d;
    *(uint64_t*)0x7fff001fed98 = v4206;

    // 0x140b0605d: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4234;

    // 0x140b06088: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4126;

    // 0x140b060c0: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0x7c;
    *(uint8_t*)0x7fff001fedae = 0xc1;
    *(uint8_t*)0x7fff001fedad = 0x2b;
    *(uint8_t*)0x7fff001fedac = 0x59;
    *(uint8_t*)0x7fff001fedab = 0x62;
    *(uint8_t*)0x7fff001fedaa = 0x4;
    *(uint8_t*)0x7fff001feda9 = 0xc0;
    *(uint64_t*)0x7fff001feda8 = v4362;

    // 0x140b060f8: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4426;

    // 0x140b06127: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x6f90d8efb36a1daa;

    // 0x140b061f6: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v4720;

    // 0x140b061fe: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4733;

    // 0x140b06231: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x76;
    *(uint8_t*)0x7fff001fedde = 0xbe;
    *(uint8_t*)0x7fff001feddd = 0xec;
    *(uint8_t*)0x7fff001feddc = 0x79;
    *(uint8_t*)0x7fff001feddb = 0xc4;
    *(uint8_t*)0x7fff001fedda = 0x5d;
    *(uint8_t*)0x7fff001fedd9 = 0x4a;
    *(uint64_t*)0x7fff001fedd8 = v4797;

    // 0x140b06239: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = t224;
    *(uint8_t*)0x7fff001fedc6 = t225;
    *(uint8_t*)0x7fff001fedc5 = t226;
    *(uint8_t*)0x7fff001fedc4 = t227;
    *(uint8_t*)0x7fff001fedc3 = t228;
    *(uint8_t*)0x7fff001fedc2 = t229;
    *(uint8_t*)0x7fff001fedc1 = t230;
    *(uint64_t*)0x7fff001fedc0 = v4810;

    // 0x140b06241: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = t231;
    *(uint8_t*)0x7fff001fede6 = t232;
    *(uint8_t*)0x7fff001fede5 = t233;
    *(uint8_t*)0x7fff001fede4 = t234;
    *(uint8_t*)0x7fff001fede3 = t235;
    *(uint8_t*)0x7fff001fede2 = t236;
    *(uint8_t*)0x7fff001fede1 = t237;
    *(uint64_t*)0x7fff001fede0 = v4823;

    // 0x140b0624c: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x3d;
    *(uint64_t*)0x7fff001fedb0 = v4836;

    // 0x140b0625e: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x7e;
    *(uint8_t*)0x7fff001fedee = 0x98;
    *(uint8_t*)0x7fff001feded = 0x5f;
    *(uint8_t*)0x7fff001fedec = 0xb7;
    *(uint8_t*)0x7fff001fedeb = 0x4f;
    *(uint8_t*)0x7fff001fedea = 0x12;
    *(uint8_t*)0x7fff001fede9 = 0x13;
    *(uint64_t*)0x7fff001fede8 = v4851;

    // 0x140b06270: mov qword ptr [rcx + r11], rax
    *(uint8_t*)0x7fff001ff00f = 0x8e;
    *(uint8_t*)0x7fff001ff00e = 0x27;
    *(uint8_t*)0x7fff001ff00d = 0x6f;
    *(uint8_t*)0x7fff001ff00c = 0xad;
    *(uint8_t*)0x7fff001ff00b = 0x54;
    *(uint8_t*)0x7fff001ff00a = 0xe8;
    *(uint8_t*)0x7fff001ff009 = 0x16;
    *(uint64_t*)0x7fff001ff008 = v3896;

    // 0x140b0628d: cmp r10, rax
    *(bytes<0>*)<sym> = t238;

    // 0x140b062c1: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4965;

    // 0x140b063be: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5259;

    // 0x140b06410: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xdb61d53dafb554af;

    // 0x140b06498: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5532;

    // 0x140b064e8: sub qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t239;
    *(uint8_t*)0x7fff001fede6 = t240;
    *(uint8_t*)0x7fff001fede5 = t241;
    *(uint8_t*)0x7fff001fede4 = t242;
    *(uint8_t*)0x7fff001fede3 = t243;
    *(uint8_t*)0x7fff001fede2 = t244;
    *(uint8_t*)0x7fff001fede1 = t245;
    *(uint64_t*)0x7fff001fede0 = t112;

    // 0x140b064fe: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t246;
    *(uint8_t*)0x7fff001fee46 = t247;
    *(uint8_t*)0x7fff001fee45 = t248;
    *(uint8_t*)0x7fff001fee44 = t249;
    *(uint8_t*)0x7fff001fee43 = t250;
    *(uint8_t*)0x7fff001fee42 = t251;
    *(uint8_t*)0x7fff001fee41 = t252;
    *(uint64_t*)0x7fff001fee40 = v5510;

    // 0x140b06502: mov qword ptr [r12 + 8], r15
    *(uint8_t*)0x7fff001fee4f = t253;
    *(uint8_t*)0x7fff001fee4e = t254;
    *(uint8_t*)0x7fff001fee4d = t255;
    *(uint8_t*)0x7fff001fee4c = t256;
    *(uint8_t*)0x7fff001fee4b = t257;
    *(uint8_t*)0x7fff001fee4a = t258;
    *(uint8_t*)0x7fff001fee49 = t259;
    *(uint64_t*)0x7fff001fee48 = v5612;

    // 0x140b0655c: mov qword ptr [r12 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t260;
    *(uint8_t*)0x7fff001fee96 = t261;
    *(uint8_t*)0x7fff001fee95 = t262;
    *(uint8_t*)0x7fff001fee94 = t263;
    *(uint8_t*)0x7fff001fee93 = t264;
    *(uint8_t*)0x7fff001fee92 = t265;
    *(uint8_t*)0x7fff001fee91 = t266;
    *(uint64_t*)0x7fff001fee90 = v5787;

    // 0x140b06587: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t267;
    *(uint8_t*)0x7fff001fef36 = t268;
    *(uint8_t*)0x7fff001fef35 = t269;
    *(uint8_t*)0x7fff001fef34 = t270;
    *(uint8_t*)0x7fff001fef33 = t271;
    *(uint8_t*)0x7fff001fef32 = t272;
    *(uint8_t*)0x7fff001fef31 = t273;
    *(uint64_t*)0x7fff001fef30 = v5844;

    // 0x140b065cb: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = 0x1c;
    *(uint8_t*)0x7fff001fefde = 0x3f;
    *(uint8_t*)0x7fff001fefdd = 0x3c;
    *(uint8_t*)0x7fff001fefdc = 0x63;
    *(uint8_t*)0x7fff001fefdb = 0xa6;
    *(uint8_t*)0x7fff001fefda = 0xd2;
    *(uint8_t*)0x7fff001fefd9 = 0xfe;
    *(uint64_t*)0x7fff001fefd8 = v5916;

    // 0x140b065ff: mov qword ptr [r12 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x40;
    *(uint8_t*)0x7fff001fefe2 = 0x40;
    *(uint8_t*)0x7fff001fefe1 = 0x45;
    *(uint64_t*)0x7fff001fefe0 = v5971;

    // 0x140436f53: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x6f;
    *(uint64_t*)0x7fff001fee38 = 0x140436f58;

    // 0x140436f60: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x6f;
    *(uint64_t*)0x7fff001feff8 = 0x140436f64;

    // 0x8e276fad54e8160e: add byte ptr [rax], al
    *(uint8_t*)0x8e276fad54e8160e = t274;
    *(uint8_t*)0x8e276fad54e8160e = t274;

    // 0x8e276fad54e81610: add byte ptr [rax], al
    *(uint8_t*)0x8e276fad54e8160e = t275;
    *(uint8_t*)0x8e276fad54e8160e = t275;

    // 0x8e276fad54e81612: add byte ptr [rax], al
    *(uint8_t*)0x8e276fad54e8160e = t276;
    *(uint8_t*)0x8e276fad54e8160e = t276;

    // 0x8e276fad54e81614: add byte ptr [rax], al
    *(uint8_t*)0x8e276fad54e8160e = t277;
    *(uint8_t*)0x8e276fad54e8160e = t277;

    // 0x8e276fad54e81616: add byte ptr [rax], al
    *(uint8_t*)0x8e276fad54e8160e = t278;
    *(uint8_t*)0x8e276fad54e8160e = t278;

    // 0x8e276fad54e81618: add byte ptr [rax], al
    *(uint8_t*)0x8e276fad54e8160e = t279;
    *(uint8_t*)0x8e276fad54e8160e = t279;

    // 0x8e276fad54e8161a: add byte ptr [rax], al
    *(uint8_t*)0x8e276fad54e8160e = t280;
    *(uint8_t*)0x8e276fad54e8160e = t280;

    // 0x8e276fad54e8161c: add byte ptr [rax], al
    *(uint8_t*)0x8e276fad54e8160e = t281;
    *(uint8_t*)0x8e276fad54e8160e = t281;

    // 0x8e276fad54e8161e: add byte ptr [rax], al
    *(uint8_t*)0x8e276fad54e8160e = t282;
    *(uint8_t*)0x8e276fad54e8160e = t282;

    // 0x8e276fad54e81620: add byte ptr [rax], al
    *(uint8_t*)0x8e276fad54e8160e = t283;
    *(uint8_t*)0x8e276fad54e8160e = t283;

    // 0x8e276fad54e81622: add byte ptr [rax], al
    *(uint8_t*)0x8e276fad54e8160e = t284;
    *(uint8_t*)0x8e276fad54e8160e = t284;

    // 0x8e276fad54e81624: add byte ptr [rax], al
    *(uint8_t*)0x8e276fad54e8160e = t285;
    *(uint8_t*)0x8e276fad54e8160e = t285;

    // 0x8e276fad54e81626: add byte ptr [rax], al
    *(uint8_t*)0x8e276fad54e8160e = t286;
    *(uint8_t*)0x8e276fad54e8160e = t286;

    // 0x8e276fad54e81628: add byte ptr [rax], al
    *(uint8_t*)0x8e276fad54e8160e = t287;
    *(uint8_t*)0x8e276fad54e8160e = t287;

    // 0x8e276fad54e8162a: add byte ptr [rax], al
    *(uint8_t*)0x8e276fad54e8160e = t288;
    *(uint8_t*)0x8e276fad54e8160e = t288;

    // 0x8e276fad54e8162c: add byte ptr [rax], al
    *(uint8_t*)0x8e276fad54e8160e = t289;
    *(uint8_t*)0x8e276fad54e8160e = t289;

    // 0x8e276fad54e8162e: add byte ptr [rax], al
    *(uint8_t*)0x8e276fad54e8160e = t290;
    *(uint8_t*)0x8e276fad54e8160e = t290;

    // 0x8e276fad54e81630: add byte ptr [rax], al
    *(uint8_t*)0x8e276fad54e8160e = t291;
    *(uint8_t*)0x8e276fad54e8160e = t291;

    // 0x8e276fad54e81632: add byte ptr [rax], al
    *(uint8_t*)0x8e276fad54e8160e = t292;
    *(uint8_t*)0x8e276fad54e8160e = t292;

    // 0x8e276fad54e81634: add byte ptr [rax], al
    *(uint8_t*)0x8e276fad54e8160e = t293;
    *(uint8_t*)0x8e276fad54e8160e = t293;

    // 0x8e276fad54e81636: add byte ptr [rax], al
    *(uint8_t*)0x8e276fad54e8160e = t294;
    *(uint8_t*)0x8e276fad54e8160e = t294;

    // 0x8e276fad54e81638: add byte ptr [rax], al
    *(uint8_t*)0x8e276fad54e8160e = t295;
    *(uint8_t*)0x8e276fad54e8160e = t295;

    // 0x8e276fad54e8163a: add byte ptr [rax], al
    *(uint8_t*)0x8e276fad54e8160e = t296;
    *(uint8_t*)0x8e276fad54e8160e = t296;

    // 0x8e276fad54e8163c: add byte ptr [rax], al
    *(uint8_t*)0x8e276fad54e8160e = t297;
    *(uint8_t*)0x8e276fad54e8160e = t297;

    // 0x8e276fad54e8163e: add byte ptr [rax], al
    *(uint8_t*)0x8e276fad54e8160e = t298;
    *(uint8_t*)0x8e276fad54e8160e = t298;

    // 0x8e276fad54e81640: add byte ptr [rax], al
    *(uint8_t*)0x8e276fad54e8160e = t299;
    *(uint8_t*)0x8e276fad54e8160e = t299;

    // 0x8e276fad54e81642: add byte ptr [rax], al
    *(uint8_t*)0x8e276fad54e8160e = t300;
    *(uint8_t*)0x8e276fad54e8160e = t300;

    // 0x8e276fad54e81644: add byte ptr [rax], al
    *(uint8_t*)0x8e276fad54e8160e = t301;
    *(uint8_t*)0x8e276fad54e8160e = t301;

    // 0x8e276fad54e81646: add byte ptr [rax], al
    *(uint8_t*)0x8e276fad54e8160e = t302;
    *(uint8_t*)0x8e276fad54e8160e = t302;

    // 0x8e276fad54e81648: add byte ptr [rax], al
    *(uint8_t*)0x8e276fad54e8160e = t303;
    *(uint8_t*)0x8e276fad54e8160e = t303;

    // 0x8e276fad54e8164a: add byte ptr [rax], al
    *(uint8_t*)0x8e276fad54e8160e = t304;
    *(uint8_t*)0x8e276fad54e8160e = t304;

    // 0x8e276fad54e8164c: add byte ptr [rax], al
    *(uint8_t*)0x8e276fad54e8160e = t305;
    *(uint8_t*)0x8e276fad54e8160e = t305;

    // 0x8e276fad54e8164e: add byte ptr [rax], al
    *(uint8_t*)0x8e276fad54e8160e = t306;
    *(uint8_t*)0x8e276fad54e8160e = t306;

    // 0x8e276fad54e81650: add byte ptr [rax], al
    *(uint8_t*)0x8e276fad54e8160e = t307;
    *(uint8_t*)0x8e276fad54e8160e = t307;

    // 0x8e276fad54e81652: add byte ptr [rax], al
    *(uint8_t*)0x8e276fad54e8160e = t308;
    *(uint8_t*)0x8e276fad54e8160e = t308;

    // 0x8e276fad54e81654: add byte ptr [rax], al
    *(uint8_t*)0x8e276fad54e8160e = t309;
    *(uint8_t*)0x8e276fad54e8160e = t309;

    // 0x8e276fad54e81656: add byte ptr [rax], al
    *(uint8_t*)0x8e276fad54e8160e = t310;
    *(uint8_t*)0x8e276fad54e8160e = t310;

    // 0x8e276fad54e81658: add byte ptr [rax], al
    *(uint8_t*)0x8e276fad54e8160e = t311;
    *(uint8_t*)0x8e276fad54e8160e = t311;

    // 0x8e276fad54e8165a: add byte ptr [rax], al
    *(uint8_t*)0x8e276fad54e8160e = t312;
    *(uint8_t*)0x8e276fad54e8160e = t312;

    // 0x8e276fad54e8165c: add byte ptr [rax], al
    *(uint8_t*)0x8e276fad54e8160e = t313;
    *(uint8_t*)0x8e276fad54e8160e = t313;

    // 0x8e276fad54e8165e: add byte ptr [rax], al
    *(uint8_t*)0x8e276fad54e8160e = t314;
    *(uint8_t*)0x8e276fad54e8160e = t314;

    // 0x8e276fad54e81660: add byte ptr [rax], al
    *(uint8_t*)0x8e276fad54e8160e = t315;
    *(uint8_t*)0x8e276fad54e8160e = t315;

    // 0x8e276fad54e81662: add byte ptr [rax], al
    *(uint8_t*)0x8e276fad54e8160e = t316;
    *(uint8_t*)0x8e276fad54e8160e = t316;
```
