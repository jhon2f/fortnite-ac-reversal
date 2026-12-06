# Devirtualized pseudocode — chain bdll_18040c98f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18040c98f` |
| seed | `0x2edc4a41c304a15b` |
| insns_emulated | `971` |
| expected_insns | `879` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 863 |
| raw mem_writes | 1156 |
| stmts after lifting | 2019 |
| constant-only writes before fold | 1228 |
| constant-only writes after fold  | 1228 |
| byte-stores coalesced | 113 |
| stmts killed by DCE | 581 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0x949c1325d6e8c672
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v2914 - v2910)
    t2 = (v3179 - v2939)
    t3 = (v2912 - v3649)
    t4 = (v3651 - v3667)
    t5 = (v3682 + v3674)
    t6 = (v3667 + v3649)
    t7 = (v4594 ^ v4590)
    t8 = (v4596 * v4590)
    t9 = (v4607 >> 0x3c)
   t10 = (v4616 >> 0x20)
   t11 = (v4618 >> (zext<64>(extract<7:0>(v4609)) & 0x3f))
   t12 = (v4634 ^ v4632)
   t13 = (v4638 * v4632)
   t14 = (v4649 >> 0x3c)
   t15 = (v4658 >> 0x20)
   t16 = (v4660 >> (zext<64>(extract<7:0>(v4651)) & 0x3f))
   t17 = (v4625 ^ v4603)
   t18 = (v4674 * v4590)
   t19 = (v4667 ^ v4645)
   t20 = (v4685 * v4632)
   t21 = (v4681 ^ v4692)
   t22 = (v4703 ^ v4696)
   t23 = (v4714 ^ v4712)
   t24 = (v4716 * v4712)
   t25 = (v4727 >> 0x3c)
   t26 = (v4736 >> 0x20)
   t27 = (v4738 >> (zext<64>(extract<7:0>(v4729)) & 0x3f))
   t28 = (v4745 ^ v4723)
   t29 = (v4752 * v4712)
   t30 = (v4759 ^ v4692)
   t31 = (v4770 ^ v4763)
   t32 = (v4781 ^ v4779)
   t33 = (v4785 * v4779)
   t34 = (v4796 >> 0x3c)
   t35 = (v4805 >> 0x20)
   t36 = (v4807 >> (zext<64>(extract<7:0>(v4798)) & 0x3f))
   t37 = (v4772 | v4705)
   t38 = (v4814 ^ v4792)
   t39 = (v4828 * v4779)
   t40 = (v4835 ^ v4692)
   t41 = (v4846 ^ v4839)
   t42 = (v4848 | v4821)
   t43 = concat(0x0, ((v4911 == 1) ? 0x1 : 0x0))
   t44 = (v4937 ^ v4935)
   t45 = (v4939 * v4935)
   t46 = (v4950 >> 0x3c)
   t47 = (v4959 >> 0x20)
   t48 = (v4961 >> (zext<64>(extract<7:0>(v4952)) & 0x3f))
   t49 = (v4968 ^ v4946)
   t50 = (v4975 * v4935)
   t51 = (v4982 ^ v4692)
   t52 = (v5022 + v5014)
   t53 = (v5811 - v5813)
   t54 = (v5835 - v5827)
   t55 = (v5893 - v5845)
   t56 = (v5895 + v5905)
   t57 = (v5961 + v5953)
   t58 = (v6107 - v6099)
   t59 = (v6109 + v6117)
   t60 = (v6159 - v5782)
   t61 = (v6346 - v6348)
   t62 = (v6358 + v6350)
   t63 = (v6388 - v6390)
   t64 = (v6542 - v6523)
   t65 = (v6686 - v6703)
   t66 = (v6715 + v6707)
   t67 = (v6360 - v6703)
   t68 = (v6703 + v6056)
   t69 = (v6763 + v6755)
   t70 = (v2910 - v5782)
   t71 = (v6909 - v6911)
   t72 = (v6921 + v6913)
   t73 = (v6933 - v6941)
   t74 = (v6955 + v6953)
   t75 = (v6923 - v6941)
   t76 = (v6941 + v5792)
   t77 = (v7065 + v4986)
   t78 = (v7362 * v7360)
   t79 = (v7368 >> 0x20)
   t80 = (v7377 >> 0x3c)
   t81 = (v7370 >> (zext<64>(extract<7:0>(v7379)) & 0x3f))
   t82 = (v7386 ^ v7364)
   t83 = (v7393 * v7360)
   t84 = (v7400 ^ v7358)
   t85 = (v7411 * v7404)
   t86 = (v7417 ^ v7413)
   t87 = (v7404 * v7434)
   t88 = (v7440 ^ v7436)
   t89 = (v7459 * v7356)
   t90 = extract<127:64>((zext<?>(v7459) * 0x1b4afaf2))
   t91 = extract<63:0>(bvudiv(concat(v7462, v7461), 0x0))
   t92 = extract<63:0>(bvurem(concat(v7462, v7461), 0x0))
   t93 = extract<63:56>(v2059)
   t94 = extract<55:48>(v2059)
   t95 = extract<47:40>(v2059)
   t96 = extract<39:32>(v2059)
   t97 = extract<31:24>(v2059)
   t98 = extract<23:16>(v2059)
   t99 = extract<15:8>(v2059)
  t100 = extract<63:56>(v2050)
  t101 = extract<55:48>(v2050)
  t102 = extract<47:40>(v2050)
  t103 = extract<39:32>(v2050)
  t104 = extract<31:24>(v2050)
  t105 = extract<23:16>(v2050)
  t106 = extract<15:8>(v2050)
  t107 = extract<63:56>(v2056)
  t108 = extract<55:48>(v2056)
  t109 = extract<47:40>(v2056)
  t110 = extract<39:32>(v2056)
  t111 = extract<31:24>(v2056)
  t112 = extract<23:16>(v2056)
  t113 = extract<15:8>(v2056)
  t114 = extract<63:56>(v2048)
  t115 = extract<55:48>(v2048)
  t116 = extract<47:40>(v2048)
  t117 = extract<39:32>(v2048)
  t118 = extract<31:24>(v2048)
  t119 = extract<23:16>(v2048)
  t120 = extract<15:8>(v2048)
  t121 = extract<63:56>(v2049)
  t122 = extract<55:48>(v2049)
  t123 = extract<47:40>(v2049)
  t124 = extract<39:32>(v2049)
  t125 = extract<31:24>(v2049)
  t126 = extract<23:16>(v2049)
  t127 = extract<15:8>(v2049)
  t128 = extract<63:56>(v2055)
  t129 = extract<55:48>(v2055)
  t130 = extract<47:40>(v2055)
  t131 = extract<39:32>(v2055)
  t132 = extract<31:24>(v2055)
  t133 = extract<23:16>(v2055)
  t134 = extract<15:8>(v2055)
  t135 = extract<63:56>(v2054)
  t136 = extract<55:48>(v2054)
  t137 = extract<47:40>(v2054)
  t138 = extract<39:32>(v2054)
  t139 = extract<31:24>(v2054)
  t140 = extract<23:16>(v2054)
  t141 = extract<15:8>(v2054)
  t142 = extract<63:56>(v2051)
  t143 = extract<55:48>(v2051)
  t144 = extract<47:40>(v2051)
  t145 = extract<39:32>(v2051)
  t146 = extract<31:24>(v2051)
  t147 = extract<23:16>(v2051)
  t148 = extract<15:8>(v2051)
  t149 = extract<63:56>(v2247)
  t150 = extract<55:48>(v2247)
  t151 = extract<47:40>(v2247)
  t152 = extract<39:32>(v2247)
  t153 = extract<31:24>(v2247)
  t154 = extract<23:16>(v2247)
  t155 = extract<15:8>(v2247)
  t156 = extract<63:56>(v2058)
  t157 = extract<55:48>(v2058)
  t158 = extract<47:40>(v2058)
  t159 = extract<39:32>(v2058)
  t160 = extract<31:24>(v2058)
  t161 = extract<23:16>(v2058)
  t162 = extract<15:8>(v2058)
  t163 = extract<63:56>(v2053)
  t164 = extract<55:48>(v2053)
  t165 = extract<47:40>(v2053)
  t166 = extract<39:32>(v2053)
  t167 = extract<31:24>(v2053)
  t168 = extract<23:16>(v2053)
  t169 = extract<15:8>(v2053)
  t170 = extract<63:56>(v2057)
  t171 = extract<55:48>(v2057)
  t172 = extract<47:40>(v2057)
  t173 = extract<39:32>(v2057)
  t174 = extract<31:24>(v2057)
  t175 = extract<23:16>(v2057)
  t176 = extract<15:8>(v2057)
  t177 = extract<63:56>(v2805)
  t178 = extract<55:48>(v2805)
  t179 = extract<47:40>(v2805)
  t180 = extract<39:32>(v2805)
  t181 = extract<31:24>(v2805)
  t182 = extract<23:16>(v2805)
  t183 = extract<15:8>(v2805)
  t184 = extract<63:56>(v2818)
  t185 = extract<55:48>(v2818)
  t186 = extract<47:40>(v2818)
  t187 = extract<39:32>(v2818)
  t188 = extract<31:24>(v2818)
  t189 = extract<23:16>(v2818)
  t190 = extract<15:8>(v2818)
  t191 = extract<63:56>(v2833)
  t192 = extract<55:48>(v2833)
  t193 = extract<47:40>(v2833)
  t194 = extract<39:32>(v2833)
  t195 = extract<31:24>(v2833)
  t196 = extract<23:16>(v2833)
  t197 = extract<15:8>(v2833)
  t198 = extract<63:56>(v2846)
  t199 = extract<55:48>(v2846)
  t200 = extract<47:40>(v2846)
  t201 = extract<39:32>(v2846)
  t202 = extract<31:24>(v2846)
  t203 = extract<23:16>(v2846)
  t204 = extract<15:8>(v2846)
  t205 = extract<63:56>(v2910)
  t206 = extract<55:48>(v2910)
  t207 = extract<47:40>(v2910)
  t208 = extract<39:32>(v2910)
  t209 = extract<31:24>(v2910)
  t210 = extract<23:16>(v2910)
  t211 = extract<15:8>(v2910)
  t212 = extract<63:56>(v2941)
  t213 = extract<55:48>(v2941)
  t214 = extract<47:40>(v2941)
  t215 = extract<39:32>(v2941)
  t216 = extract<31:24>(v2941)
  t217 = extract<23:16>(v2941)
  t218 = extract<15:8>(v2941)
  t219 = extract<63:56>(v2967)
  t220 = extract<55:48>(v2967)
  t221 = extract<47:40>(v2967)
  t222 = extract<39:32>(v2967)
  t223 = extract<31:24>(v2967)
  t224 = extract<23:16>(v2967)
  t225 = extract<15:8>(v2967)
  t226 = extract<63:56>(v2993)
  t227 = extract<55:48>(v2993)
  t228 = extract<47:40>(v2993)
  t229 = extract<39:32>(v2993)
  t230 = extract<31:24>(v2993)
  t231 = extract<23:16>(v2993)
  t232 = extract<15:8>(v2993)
  t233 = extract<63:56>(v3006)
  t234 = extract<55:48>(v3006)
  t235 = extract<47:40>(v3006)
  t236 = extract<39:32>(v3006)
  t237 = extract<31:24>(v3006)
  t238 = extract<23:16>(v3006)
  t239 = extract<15:8>(v3006)
  t240 = extract<63:56>(v3034)
  t241 = extract<55:48>(v3034)
  t242 = extract<47:40>(v3034)
  t243 = extract<39:32>(v3034)
  t244 = extract<31:24>(v3034)
  t245 = extract<23:16>(v3034)
  t246 = extract<15:8>(v3034)
  t247 = extract<63:56>(v2939)
  t248 = extract<55:48>(v2939)
  t249 = extract<47:40>(v2939)
  t250 = extract<39:32>(v2939)
  t251 = extract<31:24>(v2939)
  t252 = extract<23:16>(v2939)
  t253 = extract<15:8>(v2939)
  t254 = extract<63:56>(v4986)
  t255 = extract<55:48>(v4986)
  t256 = extract<47:40>(v4986)
  t257 = extract<39:32>(v4986)
  t258 = extract<31:24>(v4986)
  t259 = extract<23:16>(v4986)
  t260 = extract<15:8>(v4986)
  t261 = extract<63:56>(v6015)
  t262 = extract<55:48>(v6015)
  t263 = extract<47:40>(v6015)
  t264 = extract<39:32>(v6015)
  t265 = extract<31:24>(v6015)
  t266 = extract<23:16>(v6015)
  t267 = extract<15:8>(v6015)
  t268 = extract<63:56>((v2910 - v5782))
  t269 = extract<55:48>((v2910 - v5782))
  t270 = extract<47:40>((v2910 - v5782))
  t271 = extract<39:32>((v2910 - v5782))
  t272 = extract<31:24>((v2910 - v5782))
  t273 = extract<23:16>((v2910 - v5782))
  t274 = extract<15:8>((v2910 - v5782))
  t275 = extract<63:56>(v6392)
  t276 = extract<55:48>(v6392)
  t277 = extract<47:40>(v6392)
  t278 = extract<39:32>(v6392)
  t279 = extract<31:24>(v6392)
  t280 = extract<23:16>(v6392)
  t281 = extract<15:8>(v6392)
  t282 = extract<63:56>(v6610)
  t283 = extract<55:48>(v6610)
  t284 = extract<47:40>(v6610)
  t285 = extract<39:32>(v6610)
  t286 = extract<31:24>(v6610)
  t287 = extract<23:16>(v6610)
  t288 = extract<15:8>(v6610)
  t289 = extract<63:56>(v6779)
  t290 = extract<55:48>(v6779)
  t291 = extract<47:40>(v6779)
  t292 = extract<39:32>(v6779)
  t293 = extract<31:24>(v6779)
  t294 = extract<23:16>(v6779)
  t295 = extract<15:8>(v6779)
  t296 = extract<63:56>(v7005)
  t297 = extract<55:48>(v7005)
  t298 = extract<47:40>(v7005)
  t299 = extract<39:32>(v7005)
  t300 = extract<31:24>(v7005)
  t301 = extract<23:16>(v7005)
  t302 = extract<15:8>(v7005)
  t303 = extract<63:56>(v7073)
  t304 = extract<55:48>(v7073)
  t305 = extract<47:40>(v7073)
  t306 = extract<39:32>(v7073)
  t307 = extract<31:24>(v7073)
  t308 = extract<23:16>(v7073)
  t309 = extract<15:8>(v7073)
  t310 = extract<63:56>(v7284)
  t311 = extract<55:48>(v7284)
  t312 = extract<47:40>(v7284)
  t313 = extract<39:32>(v7284)
  t314 = extract<31:24>(v7284)
  t315 = extract<23:16>(v7284)
  t316 = extract<15:8>(v7284)
  t317 = extract<63:56>(v7242)
  t318 = extract<55:48>(v7242)
  t319 = extract<47:40>(v7242)
  t320 = extract<39:32>(v7242)
  t321 = extract<31:24>(v7242)
  t322 = extract<23:16>(v7242)
  t323 = extract<15:8>(v7242)
  t324 = extract<63:56>(v7276)
  t325 = extract<55:48>(v7276)
  t326 = extract<47:40>(v7276)
  t327 = extract<39:32>(v7276)
  t328 = extract<31:24>(v7276)
  t329 = extract<23:16>(v7276)
  t330 = extract<15:8>(v7276)
  t331 = (v7270 & v7419)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1801b1763: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181570082: mov rbp, rsp
    rbp = v2770;

    // 0x18157008c: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x181570097: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1815700a0: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1815700a9: mov r10, qword ptr [r12 + 0x50]
    r10 = v2234;

    // 0x1815700ae: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x1815700b7: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x1815700c6: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1815700f6: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2247;

    // 0x181570105: mov rdx, rdi
    rdx = v2912;

    // 0x181570108: sub rdx, rsi
    rdx = t1;

    // 0x181570116: mov r11, qword ptr [r12 + 0xa0]
    r11 = v2055;

    // 0x18157011e: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x18157012a: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x181570139: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x181570154: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x181570160: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x18157016c: mov rcx, r12
    rcx = v2673;

    // 0x181570176: mov r12, qword ptr [r12 + 0x170]
    r12 = v2411;

    // 0x18157017e: mov rax, qword ptr [rcx + 0x178]
    rax = v2057;

    // 0x181570197: mov r8, rdx
    r8 = v3047;

    // 0x1815701b2: or rdx, r9
    rdx = v3062;

    // 0x1815701cc: mov rcx, r10
    rcx = v2831;

    // 0x1815701d5: mov rsi, rdi
    rsi = v2912;

    // 0x1815701fd: mov rdx, rdi
    rdx = v2912;

    // 0x181570207: sub rdx, r11
    rdx = t2;

    // 0x18157021f: mov rdx, rdi
    rdx = v2912;

    // 0x181570225: mov r8, rdx
    r8 = v3226;

    // 0x18157023f: add rsi, r9
    rsi = v3258;

    // 0x18157028d: mov r13, r9
    r13 = v3332;

    // 0x1815702bf: add r8, r11
    r8 = v3276;

    // 0x181570313: sub rsi, r11
    rsi = v3479;

    // 0x181570326: mov r10, rcx
    r10 = v3117;

    // 0x181570330: add r8, r11
    r8 = v3505;

    // 0x181570337: mov r13, rax
    r13 = v3455;

    // 0x18157033e: add r8, r15
    r8 = v3526;

    // 0x18157034b: mov r15, r14
    r15 = v2859;

    // 0x181570351: mov r11, r12
    r11 = v3032;

    // 0x18157037f: mov rsi, r14
    rsi = v3582;

    // 0x181570386: add rsi, r11
    rsi = v3603;

    // 0x181570397: mov rcx, qword ptr [rbp - 8]
    rcx = v3034;

    // 0x18157039b: sub rdi, rcx
    rdi = t3;

    // 0x18157039e: mov rsi, rbx
    rsi = v2908;

    // 0x1815703b2: sub rdi, r8
    rdi = t4;

    // 0x1815703bf: add r11, rdi
    r11 = t5;

    // 0x1815703c2: mov rax, qword ptr [rsi + rcx]
    rax = v3171;

    // 0x1815703ca: add r8, rcx
    r8 = t6;

    // 0x1815703d1: add r8, r11
    r8 = v3705;

    // 0x1815703ef: mov rdi, r15
    rdi = v3561;

    // 0x181570409: imul rcx, rax
    rcx = v3750;

    // 0x181570421: mov rsi, r14
    rsi = v3727;

    // 0x181570424: xor rsi, rax
    rsi = v3798;

    // 0x18157042b: mov rcx, rsi
    rcx = v3809;

    // 0x181570432: mov rdx, rsi
    rdx = v3809;

    // 0x181570446: mov r9, r14
    r9 = v3727;

    // 0x181570449: xor r9, r8
    r9 = v3838;

    // 0x181570450: mov rcx, r9
    rcx = v3849;

    // 0x181570457: mov r15, r9
    r15 = v3849;

    // 0x181570489: mov r8, r14
    r8 = v3727;

    // 0x18157048c: xor r8, rsi
    r8 = v3917;

    // 0x181570493: mov rcx, r8
    rcx = v3928;

    // 0x18157049a: mov r9, r8
    r9 = v3928;

    // 0x1815704c5: mov r9, r14
    r9 = v3727;

    // 0x1815704c8: xor r9, rsi
    r9 = v3984;

    // 0x1815704cf: mov rcx, r9
    rcx = v3995;

    // 0x1815704d6: mov r15, r9
    r15 = v3995;

    // 0x18157050a: mov r9, r14
    r9 = v3727;

    // 0x18157050d: xor r9, r8
    r9 = v4067;

    // 0x181570514: mov rcx, r9
    rcx = v4078;

    // 0x18157051b: mov r15, r9
    r15 = v4078;

    // 0x181570546: mov r11, rcx
    r11 = v4139;

    // 0x18157055a: mov r9, r12
    r9 = v3032;

    // 0x18157055d: xor r9, r8
    r9 = v4159;

    // 0x181570564: mov rcx, r9
    rcx = v4170;

    // 0x18157056b: mov rsi, r9
    rsi = v4170;

    // 0x18157057f: mov r13, r12
    r13 = v3032;

    // 0x181570582: xor r13, r15
    r13 = v4199;

    // 0x181570589: mov rcx, r13
    rcx = v4210;

    // 0x181570590: mov rdx, r13
    rdx = v4210;

    // 0x1815705c2: mov r8, r12
    r8 = v3032;

    // 0x1815705c5: xor r8, rsi
    r8 = v4277;

    // 0x1815705cc: mov rcx, r8
    rcx = v4288;

    // 0x1815705d3: mov r15, r8
    r15 = v4288;

    // 0x1815705f8: mov r10, rdi
    r10 = v3738;

    // 0x18157060e: sub r8, rax
    r8 = v4370;

    // 0x181570626: mov r15, r12
    r15 = v3032;

    // 0x181570629: xor r15, r9
    r15 = v4393;

    // 0x181570630: mov rcx, r15
    rcx = v4404;

    // 0x181570637: mov r13, r15
    r13 = v4404;

    // 0x181570669: mov r11, rsi
    r11 = v4474;

    // 0x18157067a: mov rdi, r12
    rdi = v3032;

    // 0x18157067d: xor rdi, rsi
    rdi = v4494;

    // 0x181570684: mov rcx, rdi
    rcx = v4505;

    // 0x18157068b: mov r9, rdi
    r9 = v4505;

    // 0x18157069f: add r8, rax
    r8 = v4344;

    // 0x1815706a2: sub r9, r8
    r9 = v4545;

    // 0x1815706b6: add rsi, r8
    rsi = v4552;

    // 0x1815706c3: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2941;

    // 0x1815706c7: mov r8, rdi
    r8 = v4592;

    // 0x1815706ca: xor r8, rax
    r8 = t7;

    // 0x1815706cd: imul r8, rax
    r8 = t8;

    // 0x1815706d1: mov rcx, r8
    rcx = v4603;

    // 0x1815706d4: shr rcx, 0x3c
    rcx = t9;

    // 0x1815706d8: mov rdx, r8
    rdx = v4603;

    // 0x1815706db: shr rdx, 0x20
    rdx = t10;

    // 0x1815706df: shr rdx, cl
    rdx = t11;

    // 0x1815706ec: mov r15, rdi
    r15 = v4592;

    // 0x1815706ef: mov r11, rdi
    r11 = v4592;

    // 0x1815706f2: xor r15, r9
    r15 = t12;

    // 0x1815706f5: imul r15, r9
    r15 = t13;

    // 0x1815706f9: mov rcx, r15
    rcx = v4645;

    // 0x1815706fc: shr rcx, 0x3c
    rcx = t14;

    // 0x181570700: mov rdi, r15
    rdi = v4645;

    // 0x181570703: shr rdi, 0x20
    rdi = t15;

    // 0x181570707: shr rdi, cl
    rdi = t16;

    // 0x18157070a: xor rdx, r8
    rdx = t17;

    // 0x18157070d: imul rdx, rax
    rdx = t18;

    // 0x181570711: xor rdi, r15
    rdi = t19;

    // 0x181570714: imul rdi, r9
    rdi = t20;

    // 0x181570718: xor rdx, rdi
    rdx = t21;

    // 0x181570725: xor rax, rdx
    rax = t22;

    // 0x181570732: mov r8, r11
    r8 = v4636;

    // 0x181570735: xor r8, rdx
    r8 = t23;

    // 0x181570738: imul r8, rdx
    r8 = t24;

    // 0x18157073c: mov rcx, r8
    rcx = v4723;

    // 0x18157073f: shr rcx, 0x3c
    rcx = t25;

    // 0x181570743: mov r9, r8
    r9 = v4723;

    // 0x181570746: shr r9, 0x20
    r9 = t26;

    // 0x18157074a: shr r9, cl
    r9 = t27;

    // 0x18157074d: xor r9, r8
    r9 = t28;

    // 0x181570750: imul r9, rdx
    r9 = t29;

    // 0x181570754: xor r9, rdi
    r9 = t30;

    // 0x181570761: xor r8, r9
    r8 = t31;

    // 0x18157076e: mov r9, r11
    r9 = v4636;

    // 0x181570771: mov rbx, r11
    rbx = v4636;

    // 0x181570774: xor r9, rdx
    r9 = t32;

    // 0x181570777: imul r9, rdx
    r9 = t33;

    // 0x18157077b: mov rcx, r9
    rcx = v4792;

    // 0x18157077e: shr rcx, 0x3c
    rcx = t34;

    // 0x181570782: mov r15, r9
    r15 = v4792;

    // 0x181570785: shr r15, 0x20
    r15 = t35;

    // 0x181570789: shr r15, cl
    r15 = t36;

    // 0x18157078c: or r8, rax
    r8 = t37;

    // 0x18157078f: xor r15, r9
    r15 = t38;

    // 0x181570792: imul r15, rdx
    r15 = t39;

    // 0x181570796: xor r15, rdi
    r15 = t40;

    // 0x1815707a3: xor rax, r15
    rax = t41;

    // 0x1815707a6: mov r9, qword ptr [rbp - 0x10]
    r9 = v3386;

    // 0x1815707ad: mov r11, r10
    r11 = v4348;

    // 0x1815707c4: sub rdx, rsi
    rdx = v4879;

    // 0x1815707d5: or rax, r8
    rax = t42;

    // 0x1815707dd: sete al
    rax = t43;

    // 0x1815707f1: mov r8, rbx
    r8 = v4783;

    // 0x1815707f4: xor r8, rax
    r8 = t44;

    // 0x1815707f7: imul r8, rax
    r8 = t45;

    // 0x1815707fb: mov rcx, r8
    rcx = v4946;

    // 0x1815707fe: shr rcx, 0x3c
    rcx = t46;

    // 0x181570802: mov r9, r8
    r9 = v4946;

    // 0x181570805: shr r9, 0x20
    r9 = t47;

    // 0x181570809: shr r9, cl
    r9 = t48;

    // 0x18157080c: xor r9, r8
    r9 = t49;

    // 0x18157080f: imul r9, rax
    r9 = t50;

    // 0x181570813: xor r9, rdi
    r9 = t51;

    // 0x18157081d: mov rax, r9
    rax = v4986;

    // 0x181570820: sub rax, rsi
    rax = v5004;

    // 0x181570823: sub rax, rdx
    rax = v5006;

    // 0x181570830: add r15, rax
    r15 = t52;

    // 0x18157083d: mov r9, r12
    r9 = v3032;

    // 0x181570840: xor r9, r8
    r9 = v5032;

    // 0x181570847: mov rcx, r9
    rcx = v5043;

    // 0x18157084e: mov rax, r9
    rax = v5043;

    // 0x181570855: shr rax, cl
    rax = v5058;

    // 0x181570862: mov r13, r12
    r13 = v3032;

    // 0x181570865: xor r13, r10
    r13 = v5072;

    // 0x18157086c: mov rcx, r13
    rcx = v5083;

    // 0x181570873: mov rdi, r13
    rdi = v5083;

    // 0x1815708a5: mov r9, r12
    r9 = v3032;

    // 0x1815708a8: xor r9, rax
    r9 = v5150;

    // 0x1815708af: mov rcx, r9
    rcx = v5161;

    // 0x1815708b6: mov r10, r9
    r10 = v5161;

    // 0x1815708df: mov r11, qword ptr [rbp - 0x30]
    r11 = v3455;

    // 0x1815708ea: add r9, rsi
    r9 = v4582;

    // 0x1815708f7: sub rax, r9
    rax = v5242;

    // 0x18157091a: mov rbx, r12
    rbx = v3032;

    // 0x18157091d: xor rbx, r8
    rbx = v5285;

    // 0x181570924: mov rcx, rbx
    rcx = v5296;

    // 0x18157092b: mov r10, rbx
    r10 = v5296;

    // 0x181570958: mov r8, qword ptr [rbp - 0x18]
    r8 = v3779;

    // 0x18157096a: mov r10, rbx
    r10 = v5377;

    // 0x181570977: xor r12, r8
    r12 = v5381;

    // 0x18157097e: mov rcx, r12
    rcx = v5390;

    // 0x181570985: mov rbx, r12
    rbx = v5390;

    // 0x1815709a0: sub rbx, rsi
    rbx = v5439;

    // 0x1815709a3: sub rbx, rdx
    rbx = v5446;

    // 0x1815709a6: sub rbx, r15
    rbx = v5454;

    // 0x1815709a9: sub rbx, rax
    rbx = v5462;

    // 0x1815709b9: add r9, qword ptr [rbp - 0xb0]
    r9 = v2792;

    // 0x1815709c0: add r9, rax
    r9 = v5488;

    // 0x1815709d4: mov rbx, r10
    rbx = v5421;

    // 0x1815709db: add rax, rcx
    rax = v5506;

    // 0x1815709de: mov r9, rax
    r9 = v5531;

    // 0x1815709e5: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2993;

    // 0x1815709e9: sub rcx, r14
    rcx = v5552;

    // 0x1815709ec: mov rax, rcx
    rax = v5554;

    // 0x1815709ef: mov r8, rcx
    r8 = v5554;

    // 0x1815709f2: mov r12, qword ptr [rbp - 8]
    r12 = v4352;

    // 0x1815709fa: add r14, rax
    r14 = v5568;

    // 0x1815709fd: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2818;

    // 0x181570a01: sub rsi, r14
    rsi = v5580;

    // 0x181570a04: mov r13, qword ptr [rbp - 0x20]
    r13 = v4474;

    // 0x181570a08: mov rcx, r13
    rcx = v5590;

    // 0x181570a0f: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2941;

    // 0x181570a13: sub rdi, r14
    rdi = v5598;

    // 0x181570a16: sub rdi, rcx
    rdi = v5600;

    // 0x181570a19: mov r10, qword ptr [rbp - 0x90]
    r10 = v4889;

    // 0x181570a28: add r14, rdx
    r14 = v5622;

    // 0x181570a2b: sub rsi, rdx
    rsi = v5582;

    // 0x181570a2e: add rcx, rax
    rcx = v5568;

    // 0x181570a31: mov rdx, r8
    rdx = v5564;

    // 0x181570a34: sub rdx, rcx
    rdx = v5648;

    // 0x181570a37: sub rdx, rdi
    rdx = v5650;

    // 0x181570a3a: mov rax, rsi
    rax = v5632;

    // 0x181570a3d: mov r15, qword ptr [rbp - 0x10]
    r15 = v4917;

    // 0x181570a45: add r14, rax
    r14 = v5670;

    // 0x181570a48: sub rdx, rax
    rdx = v5658;

    // 0x181570a4b: sub rsi, rax
    rsi = v5632;

    // 0x181570a4e: mov r11, qword ptr [rbp - 0x68]
    r11 = v5252;

    // 0x181570a56: add r14, rdx
    r14 = v5700;

    // 0x181570a59: mov rax, rsi
    rax = v5690;

    // 0x181570a5c: sub rax, rdx
    rax = v5712;

    // 0x181570a63: add rax, r14
    rax = v5704;

    // 0x181570a66: mov r14, qword ptr [rbp - 0x98]
    r14 = v2673;

    // 0x181570a7e: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v4348;

    // 0x181570a96: mov r8, qword ptr [rbp - 0xd8]
    r8 = v2954;

    // 0x181570aa7: mov rcx, rax
    rcx = v5792;

    // 0x181570aaa: mov rax, qword ptr [rbp - 0x48]
    rax = v3006;

    // 0x181570aae: sub rcx, rax
    rcx = t53;

    // 0x181570ab5: add rax, rcx
    rax = v5813;

    // 0x181570ab8: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2833;

    // 0x181570abc: sub rdi, rax
    rdi = t54;

    // 0x181570abf: mov r9, rax
    r9 = v5827;

    // 0x181570ac2: mov rdx, r13
    rdx = v5590;

    // 0x181570ac5: mov r12, r13
    r12 = v5590;

    // 0x181570acc: add rcx, rdx
    rcx = v5851;

    // 0x181570ada: sub rdi, rax
    rdi = v5837;

    // 0x181570add: add rax, r9
    rax = v5845;

    // 0x181570ae0: mov rsi, r8
    rsi = v5782;

    // 0x181570ae3: sub rsi, r9
    rsi = t55;

    // 0x181570af7: add rsi, r9
    rsi = t56;

    // 0x181570afa: sub rsi, rdx
    rsi = v5923;

    // 0x181570afd: sub rsi, rcx
    rsi = v5931;

    // 0x181570b00: mov rcx, rdi
    rcx = v5877;

    // 0x181570b07: sub rsi, rcx
    rsi = v5939;

    // 0x181570b14: add rdx, rsi
    rdx = t57;

    // 0x181570b17: add rax, rcx
    rax = v5885;

    // 0x181570b1a: mov rsi, rdi
    rsi = v5877;

    // 0x181570b1d: sub rsi, rcx
    rsi = v5979;

    // 0x181570b24: add rax, rdx
    rax = v5971;

    // 0x181570b27: sub rsi, rdx
    rsi = v5981;

    // 0x181570b2a: mov r11, qword ptr [rbp - 0x18]
    r11 = v5421;

    // 0x181570b32: add rsi, rax
    rsi = v5993;

    // 0x181570b39: mov r13, r14
    r13 = v5734;

    // 0x181570b54: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3312;

    // 0x181570b70: add rcx, r14
    rcx = v6075;

    // 0x181570b73: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v2846;

    // 0x181570b7a: sub rdi, rcx
    rdi = t58;

    // 0x181570b87: add rdi, rax
    rdi = t59;

    // 0x181570b8a: mov r15, r12
    r15 = v5849;

    // 0x181570b91: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v5364;

    // 0x181570b9b: sub rdx, r15
    rdx = v6135;

    // 0x181570ba1: mov r9, qword ptr [rbp - 0xe0]
    r9 = v2939;

    // 0x181570ba8: sub r9, r8
    r9 = t60;

    // 0x181570bab: mov rax, r8
    rax = v5782;

    // 0x181570bcc: sub rax, r15
    rax = v6209;

    // 0x181570bd3: sub rax, rdx
    rax = v6217;

    // 0x181570bd6: sub rdi, rcx
    rdi = v6119;

    // 0x181570bd9: mov rdx, rdi
    rdx = v6235;

    // 0x181570bdc: mov r12, qword ptr [rbp - 0x10]
    r12 = v4917;

    // 0x181570be4: sub rax, rdx
    rax = v6227;

    // 0x181570bf4: add r14, qword ptr [rbp - 0x58]
    r14 = v3332;

    // 0x181570bf8: add r14, rcx
    r14 = v6269;

    // 0x181570bfb: sub rdi, rdx
    rdi = v6235;

    // 0x181570bfe: add r14, rdx
    r14 = v6277;

    // 0x181570c01: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5252;

    // 0x181570c09: sub rdi, rsi
    rdi = v6285;

    // 0x181570c0c: add r14, rsi
    r14 = v6293;

    // 0x181570c13: add r14, rdi
    r14 = v6315;

    // 0x181570c1d: mov rax, r9
    rax = v6161;

    // 0x181570c20: mov r14, qword ptr [rbp - 0x38]
    r14 = v6038;

    // 0x181570c24: sub rax, r14
    rax = t61;

    // 0x181570c31: add r8, rax
    r8 = t62;

    // 0x181570c3e: or rcx, qword ptr [rbp - 0x60]
    rcx = v2878;

    // 0x181570c42: mov rax, qword ptr [rbp - 0x78]
    rax = v2805;

    // 0x181570c46: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3692;

    // 0x181570c4a: sub rax, rdi
    rax = t63;

    // 0x181570c51: mov rsi, rax
    rsi = v6392;

    // 0x181570c54: mov rax, qword ptr [rbp - 8]
    rax = v4352;

    // 0x181570c5c: mov r9, rsi
    r9 = v6415;

    // 0x181570c63: mov rbx, rdx
    rbx = v6301;

    // 0x181570c66: or rbx, rax
    rbx = v6413;

    // 0x181570c85: add rsi, rdx
    rsi = v6447;

    // 0x181570c90: mov r13, qword ptr [rbp - 0x20]
    r13 = v4474;

    // 0x181570c94: or rcx, r13
    rcx = v6381;

    // 0x181570c97: or rbx, r13
    rbx = v6472;

    // 0x181570c9a: sub rdx, rsi
    rdx = v6443;

    // 0x181570ca7: add rax, rdx
    rax = v6496;

    // 0x181570cae: mov r11, rax
    r11 = v6506;

    // 0x181570cb5: add rdi, r9
    rdi = v6390;

    // 0x181570cbc: mov rax, qword ptr [rbp - 0x80]
    rax = v2967;

    // 0x181570cc0: sub rax, rdi
    rax = t64;

    // 0x181570cc7: mov rsi, qword ptr [rbp - 0x88]
    rsi = v2980;

    // 0x181570cd1: sub rsi, r13
    rsi = v6558;

    // 0x181570cd4: mov r9, qword ptr [rbp - 0x90]
    r9 = v4889;

    // 0x181570ce6: add rsi, r13
    rsi = v6552;

    // 0x181570ced: sub rax, rsi
    rax = v6544;

    // 0x181570cf4: mov rdi, rax
    rdi = v6610;

    // 0x181570cfb: sub rdx, r11
    rdx = v6488;

    // 0x181570d08: add r15, rdx
    r15 = v6643;

    // 0x181570d0f: sub rdx, r15
    rdx = v6635;

    // 0x181570d1c: add r11, rdx
    r11 = v6665;

    // 0x181570d23: or r12, r9
    r12 = v6574;

    // 0x181570d29: or rcx, r12
    rcx = v6474;

    // 0x181570d2c: mov rsi, rcx
    rsi = v6694;

    // 0x181570d2f: imul rsi, r8
    rsi = v6360;

    // 0x181570d33: sub r10, rsi
    r10 = t65;

    // 0x181570d40: add rax, r10
    rax = t66;

    // 0x181570d43: sub r8, rsi
    r8 = t67;

    // 0x181570d46: add rsi, qword ptr [rbp - 0x48]
    rsi = t68;

    // 0x181570d4a: mov r9, qword ptr [rbp - 0x68]
    r9 = v5252;

    // 0x181570d52: sub r8, rax
    r8 = v6725;

    // 0x181570d55: add rsi, rax
    rsi = v6733;

    // 0x181570d62: add rax, rsi
    rax = t69;

    // 0x181570d65: mov r14, qword ptr [rbp - 0x18]
    r14 = v5421;

    // 0x181570d6d: add rax, r8
    rax = v6765;

    // 0x181570d70: mov r8, qword ptr [rbp - 0x98]
    r8 = v2673;

    // 0x181570d7e: mov rsi, qword ptr [rbp - 0x70]
    rsi = v6523;

    // 0x181570d82: add rsi, qword ptr [rbp - 0x20]
    rsi = v6800;

    // 0x181570d86: add r13, qword ptr [rbp - 0x58]
    r13 = v6415;

    // 0x181570d8a: mov rax, qword ptr [rbp - 0x78]
    rax = v6392;

    // 0x181570d8e: sub rax, r13
    rax = v6818;

    // 0x181570d91: sub rax, qword ptr [rbp - 0x88]
    rax = v6820;

    // 0x181570d98: add rsi, rdi
    rsi = v6802;

    // 0x181570d9b: mov r10, rsi
    r10 = v6836;

    // 0x181570d9e: sub rax, rdi
    rax = v6828;

    // 0x181570da1: mov rsi, qword ptr [rbp - 0x80]
    rsi = v6610;

    // 0x181570da5: sub rsi, rdi
    rsi = v6854;

    // 0x181570dac: add r10, rax
    r10 = v6844;

    // 0x181570daf: sub rsi, rax
    rsi = v6856;

    // 0x181570db6: add rsi, r10
    rsi = v6868;

    // 0x181570db9: mov r10, r8
    r10 = v6787;

    // 0x181570dc3: mov rsi, qword ptr [rbp - 0xa8]
    rsi = t70;

    // 0x181570dca: mov r8, qword ptr [rbp - 0x40]
    r8 = v5762;

    // 0x181570dce: sub rsi, r8
    rsi = t71;

    // 0x181570ddb: add rax, rsi
    rax = t72;

    // 0x181570dde: mov rsi, qword ptr [rbp - 0x50]
    rsi = v5905;

    // 0x181570de5: imul rcx, rax
    rcx = v6923;

    // 0x181570de9: sub rsi, rcx
    rsi = t73;

    // 0x181570dec: mov r8, rsi
    r8 = v6945;

    // 0x181570df9: add rsi, r8
    rsi = t74;

    // 0x181570dfc: sub rax, rcx
    rax = t75;

    // 0x181570dff: add rcx, qword ptr [rbp - 0x28]
    rcx = t76;

    // 0x181570e07: sub rax, rsi
    rax = v6965;

    // 0x181570e0a: add rcx, rsi
    rcx = v6973;

    // 0x181570e11: add rcx, rax
    rcx = v6993;

    // 0x181570e1b: or rbx, r12
    rbx = v6679;

    // 0x181570e1e: or rbx, r14
    rbx = v6773;

    // 0x181570e29: add rbx, qword ptr [rbp - 0xf8]
    rbx = v3603;

    // 0x181570e30: mov r12, r10
    r12 = v6896;

    // 0x181570e4b: add rax, qword ptr [rbp - 0xc8]
    rax = t77;

    // 0x181570e6b: sub rdx, r11
    rdx = v6657;

    // 0x181570e78: add rax, rdx
    rax = v7106;

    // 0x181570e7f: sub rdx, rax
    rdx = v7098;

    // 0x181570e8c: add rsi, rdx
    rsi = v7128;

    // 0x181570e93: add rcx, qword ptr [rbp - 0xf0]
    rcx = v3117;

    // 0x181570e9a: add rcx, qword ptr [rbp - 8]
    rcx = v7142;

    // 0x181570e9e: add rcx, qword ptr [rbp - 0x60]
    rcx = v7150;

    // 0x181570ea2: add rcx, r15
    rcx = v7158;

    // 0x181570ea5: add rcx, r11
    rcx = v7166;

    // 0x181570ea8: add rcx, rax
    rcx = v7174;

    // 0x181570eab: add rcx, rsi
    rcx = v7182;

    // 0x181570ec6: pop rbp
    rbp = v2057;

    // 0x1803f721c: mov rsp, r12
    rsp = v7050;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5726;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6015;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6327;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6779;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6888;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7005;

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
    rax = v7042;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v7258;

    // 0x18014a178: mov rax, rcx
    rax = v7256;

    // 0x18014a185: mov rsi, rcx
    rsi = v7256;

    // 0x18014a188: imul rsi, r11
    rsi = t78;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7364;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t79;

    // 0x18014a193: mov rcx, rsi
    rcx = v7364;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t80;

    // 0x18014a19a: shr rdx, cl
    rdx = t81;

    // 0x18014a19d: xor rdx, rsi
    rdx = t82;

    // 0x18014a1a0: imul rdx, r11
    rdx = t83;

    // 0x18014a1a4: xor rdx, rax
    rdx = t84;

    // 0x18014a1b1: imul rax, rdx
    rax = t85;

    // 0x18014a1bf: xor rcx, rax
    rcx = t86;

    // 0x18014a1d1: imul rdx, rax
    rdx = t87;

    // 0x18014a1df: xor rsi, rdx
    rsi = t88;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7419;

    // 0x18014a1ea: mov rax, r11
    rax = v7449;

    // 0x18014a1ed: mul r10
    rax = t89;
    rdx = t90;

    // 0x18014a1f0: div r8
    rax = t91;
    rdx = t92;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t93;
    *(uint8_t*)0x7fff001fee4e = t94;
    *(uint8_t*)0x7fff001fee4d = t95;
    *(uint8_t*)0x7fff001fee4c = t96;
    *(uint8_t*)0x7fff001fee4b = t97;
    *(uint8_t*)0x7fff001fee4a = t98;
    *(uint8_t*)0x7fff001fee49 = t99;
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
    *(uint8_t*)0x7fff001fee7f = t100;
    *(uint8_t*)0x7fff001fee7e = t101;
    *(uint8_t*)0x7fff001fee7d = t102;
    *(uint8_t*)0x7fff001fee7c = t103;
    *(uint8_t*)0x7fff001fee7b = t104;
    *(uint8_t*)0x7fff001fee7a = t105;
    *(uint8_t*)0x7fff001fee79 = t106;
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
    *(uint8_t*)0x7fff001fee27 = t107;
    *(uint8_t*)0x7fff001fee26 = t108;
    *(uint8_t*)0x7fff001fee25 = t109;
    *(uint8_t*)0x7fff001fee24 = t110;
    *(uint8_t*)0x7fff001fee23 = t111;
    *(uint8_t*)0x7fff001fee22 = t112;
    *(uint8_t*)0x7fff001fee21 = t113;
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
    *(uint8_t*)0x7fff001feebf = t114;
    *(uint8_t*)0x7fff001feebe = t115;
    *(uint8_t*)0x7fff001feebd = t116;
    *(uint8_t*)0x7fff001feebc = t117;
    *(uint8_t*)0x7fff001feebb = t118;
    *(uint8_t*)0x7fff001feeba = t119;
    *(uint8_t*)0x7fff001feeb9 = t120;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t121;
    *(uint8_t*)0x7fff001feec6 = t122;
    *(uint8_t*)0x7fff001feec5 = t123;
    *(uint8_t*)0x7fff001feec4 = t124;
    *(uint8_t*)0x7fff001feec3 = t125;
    *(uint8_t*)0x7fff001feec2 = t126;
    *(uint8_t*)0x7fff001feec1 = t127;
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
    *(uint8_t*)0x7fff001feee7 = t128;
    *(uint8_t*)0x7fff001feee6 = t129;
    *(uint8_t*)0x7fff001feee5 = t130;
    *(uint8_t*)0x7fff001feee4 = t131;
    *(uint8_t*)0x7fff001feee3 = t132;
    *(uint8_t*)0x7fff001feee2 = t133;
    *(uint8_t*)0x7fff001feee1 = t134;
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
    *(uint8_t*)0x7fff001feeff = t135;
    *(uint8_t*)0x7fff001feefe = t136;
    *(uint8_t*)0x7fff001feefd = t137;
    *(uint8_t*)0x7fff001feefc = t138;
    *(uint8_t*)0x7fff001feefb = t139;
    *(uint8_t*)0x7fff001feefa = t140;
    *(uint8_t*)0x7fff001feef9 = t141;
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
    *(uint8_t*)0x7fff001fef0f = t142;
    *(uint8_t*)0x7fff001fef0e = t143;
    *(uint8_t*)0x7fff001fef0d = t144;
    *(uint8_t*)0x7fff001fef0c = t145;
    *(uint8_t*)0x7fff001fef0b = t146;
    *(uint8_t*)0x7fff001fef0a = t147;
    *(uint8_t*)0x7fff001fef09 = t148;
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
    *(uint8_t*)0x7fff001fef37 = t149;
    *(uint8_t*)0x7fff001fef36 = t150;
    *(uint8_t*)0x7fff001fef35 = t151;
    *(uint8_t*)0x7fff001fef34 = t152;
    *(uint8_t*)0x7fff001fef33 = t153;
    *(uint8_t*)0x7fff001fef32 = t154;
    *(uint8_t*)0x7fff001fef31 = t155;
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
    *(uint8_t*)0x7fff001fef67 = t156;
    *(uint8_t*)0x7fff001fef66 = t157;
    *(uint8_t*)0x7fff001fef65 = t158;
    *(uint8_t*)0x7fff001fef64 = t159;
    *(uint8_t*)0x7fff001fef63 = t160;
    *(uint8_t*)0x7fff001fef62 = t161;
    *(uint8_t*)0x7fff001fef61 = t162;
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
    *(uint8_t*)0x7fff001fef7f = t163;
    *(uint8_t*)0x7fff001fef7e = t164;
    *(uint8_t*)0x7fff001fef7d = t165;
    *(uint8_t*)0x7fff001fef7c = t166;
    *(uint8_t*)0x7fff001fef7b = t167;
    *(uint8_t*)0x7fff001fef7a = t168;
    *(uint8_t*)0x7fff001fef79 = t169;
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
    *(uint8_t*)0x7fff001fefbf = t170;
    *(uint8_t*)0x7fff001fefbe = t171;
    *(uint8_t*)0x7fff001fefbd = t172;
    *(uint8_t*)0x7fff001fefbc = t173;
    *(uint8_t*)0x7fff001fefbb = t174;
    *(uint8_t*)0x7fff001fefba = t175;
    *(uint8_t*)0x7fff001fefb9 = t176;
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

    // 0x18040c9a6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1801b1774: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1801b1785: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x181570081: push rbp
    *(uint8_t*)0x7fff001fee37 = t170;
    *(uint8_t*)0x7fff001fee36 = t171;
    *(uint8_t*)0x7fff001fee35 = t172;
    *(uint8_t*)0x7fff001fee34 = t173;
    *(uint8_t*)0x7fff001fee33 = t174;
    *(uint8_t*)0x7fff001fee32 = t175;
    *(uint8_t*)0x7fff001fee31 = t176;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181570090: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0xd6;
    *(uint8_t*)0x7fff001fed86 = 0x9f;
    *(uint8_t*)0x7fff001fed85 = 0x67;
    *(uint8_t*)0x7fff001fed84 = 0xde;
    *(uint8_t*)0x7fff001fed83 = 0x93;
    *(uint8_t*)0x7fff001fed82 = 0x85;
    *(uint8_t*)0x7fff001fed81 = 0x96;
    *(uint64_t*)0x7fff001fed80 = v2792;

    // 0x18157009c: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t177;
    *(uint8_t*)0x7fff001fedbe = t178;
    *(uint8_t*)0x7fff001fedbd = t179;
    *(uint8_t*)0x7fff001fedbc = t180;
    *(uint8_t*)0x7fff001fedbb = t181;
    *(uint8_t*)0x7fff001fedba = t182;
    *(uint8_t*)0x7fff001fedb9 = t183;
    *(uint64_t*)0x7fff001fedb8 = v2805;

    // 0x1815700a5: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t184;
    *(uint8_t*)0x7fff001fedf6 = t185;
    *(uint8_t*)0x7fff001fedf5 = t186;
    *(uint8_t*)0x7fff001fedf4 = t187;
    *(uint8_t*)0x7fff001fedf3 = t188;
    *(uint8_t*)0x7fff001fedf2 = t189;
    *(uint8_t*)0x7fff001fedf1 = t190;
    *(uint64_t*)0x7fff001fedf0 = v2818;

    // 0x1815700b3: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t191;
    *(uint8_t*)0x7fff001fede6 = t192;
    *(uint8_t*)0x7fff001fede5 = t193;
    *(uint8_t*)0x7fff001fede4 = t194;
    *(uint8_t*)0x7fff001fede3 = t195;
    *(uint8_t*)0x7fff001fede2 = t196;
    *(uint8_t*)0x7fff001fede1 = t197;
    *(uint64_t*)0x7fff001fede0 = v2833;

    // 0x1815700bf: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t198;
    *(uint8_t*)0x7fff001fed4e = t199;
    *(uint8_t*)0x7fff001fed4d = t200;
    *(uint8_t*)0x7fff001fed4c = t201;
    *(uint8_t*)0x7fff001fed4b = t202;
    *(uint8_t*)0x7fff001fed4a = t203;
    *(uint8_t*)0x7fff001fed49 = t204;
    *(uint64_t*)0x7fff001fed48 = v2846;

    // 0x1815700da: cmp r14, rax
    *(bytes<0>*)<sym> = 0xff8ed3b6de32d291;

    // 0x1815700e0: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v2878;

    // 0x1815700f0: cmp r14, rax
    *(bytes<0>*)<sym> = 0xff8ed3b6de32d292;

    // 0x18157010b: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t205;
    *(uint8_t*)0x7fff001fed8e = t206;
    *(uint8_t*)0x7fff001fed8d = t207;
    *(uint8_t*)0x7fff001fed8c = t208;
    *(uint8_t*)0x7fff001fed8b = t209;
    *(uint8_t*)0x7fff001fed8a = t210;
    *(uint8_t*)0x7fff001fed89 = t211;
    *(uint64_t*)0x7fff001fed88 = v2910;

    // 0x181570126: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t212;
    *(uint8_t*)0x7fff001fee0e = t213;
    *(uint8_t*)0x7fff001fee0d = t214;
    *(uint8_t*)0x7fff001fee0c = t215;
    *(uint8_t*)0x7fff001fee0b = t216;
    *(uint8_t*)0x7fff001fee0a = t217;
    *(uint8_t*)0x7fff001fee09 = t218;
    *(uint64_t*)0x7fff001fee08 = v2941;

    // 0x181570132: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xf0;
    *(uint64_t*)0x7fff001fed58 = v2954;

    // 0x181570141: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t219;
    *(uint8_t*)0x7fff001fedb6 = t220;
    *(uint8_t*)0x7fff001fedb5 = t221;
    *(uint8_t*)0x7fff001fedb4 = t222;
    *(uint8_t*)0x7fff001fedb3 = t223;
    *(uint8_t*)0x7fff001fedb2 = t224;
    *(uint8_t*)0x7fff001fedb1 = t225;
    *(uint64_t*)0x7fff001fedb0 = v2967;

    // 0x18157014d: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v2980;

    // 0x18157015c: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t226;
    *(uint8_t*)0x7fff001fedfe = t227;
    *(uint8_t*)0x7fff001fedfd = t228;
    *(uint8_t*)0x7fff001fedfc = t229;
    *(uint8_t*)0x7fff001fedfb = t230;
    *(uint8_t*)0x7fff001fedfa = t231;
    *(uint8_t*)0x7fff001fedf9 = t232;
    *(uint64_t*)0x7fff001fedf8 = v2993;

    // 0x181570168: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t233;
    *(uint8_t*)0x7fff001fedee = t234;
    *(uint8_t*)0x7fff001feded = t235;
    *(uint8_t*)0x7fff001fedec = t236;
    *(uint8_t*)0x7fff001fedeb = t237;
    *(uint8_t*)0x7fff001fedea = t238;
    *(uint8_t*)0x7fff001fede9 = t239;
    *(uint64_t*)0x7fff001fede8 = v3006;

    // 0x18157016f: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v2673;

    // 0x181570185: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t240;
    *(uint8_t*)0x7fff001fee2e = t241;
    *(uint8_t*)0x7fff001fee2d = t242;
    *(uint8_t*)0x7fff001fee2c = t243;
    *(uint8_t*)0x7fff001fee2b = t244;
    *(uint8_t*)0x7fff001fee2a = t245;
    *(uint8_t*)0x7fff001fee29 = t246;
    *(uint64_t*)0x7fff001fee28 = v3034;

    // 0x1815701a8: cmp r9, r8
    *(bytes<0>*)<sym> = v3062;

    // 0x1815701df: mov qword ptr [rsi + rdx], r8
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x80;
    *(uint8_t*)0x1a = 0x32;
    *(uint8_t*)0x19 = 0x8;
    *(uint64_t*)0x18 = v3127;

    // 0x181570200: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = t247;
    *(uint8_t*)0x7fff001fed56 = t248;
    *(uint8_t*)0x7fff001fed55 = t249;
    *(uint8_t*)0x7fff001fed54 = t250;
    *(uint8_t*)0x7fff001fed53 = t251;
    *(uint8_t*)0x7fff001fed52 = t252;
    *(uint8_t*)0x7fff001fed51 = t253;
    *(uint64_t*)0x7fff001fed50 = v2939;

    // 0x18157020e: mov qword ptr [rdx + r11], rsi
    *(uint8_t*)0x7 = 0x59;
    *(uint8_t*)0x6 = 0xfd;
    *(uint8_t*)0x5 = 0xb8;
    *(uint8_t*)0x4 = 0x60;
    *(uint8_t*)0x3 = 0xa;
    *(uint8_t*)0x2 = 0xa;
    *(uint8_t*)0x1 = 0x5f;
    *(uint64_t*)0x0 = v3171;

    // 0x181570279: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0xd8;
    *(uint8_t*)0x7fff001fed66 = 0x46;
    *(uint8_t*)0x7fff001fed65 = 0x2e;
    *(uint8_t*)0x7fff001fed64 = 0xbf;
    *(uint8_t*)0x7fff001fed63 = 0x92;
    *(uint8_t*)0x7fff001fed62 = 0xb5;
    *(uint8_t*)0x7fff001fed61 = 0x58;
    *(uint64_t*)0x7fff001fed60 = v3312;

    // 0x181570290: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v3332;

    // 0x1815702a2: cmp r14, r9
    *(bytes<0>*)<sym> = 0xdc07bd76670e78d1;

    // 0x1815702b5: cmp r14, r15
    *(bytes<0>*)<sym> = 0xdc07bd76670e78d2;

    // 0x1815702bb: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3386;

    // 0x1815702ef: cmp r14, r15
    *(bytes<0>*)<sym> = 0x337891e66749d622;

    // 0x1815702ff: mov qword ptr [r15 + rsi], r13
    *(uint8_t*)0x180330fdf = 0x0;
    *(uint8_t*)0x180330fde = 0x0;
    *(uint8_t*)0x180330fdd = 0x0;
    *(uint8_t*)0x180330fdc = 0x0;
    *(uint8_t*)0x180330fdb = 0x1b;
    *(uint8_t*)0x180330fda = 0x4a;
    *(uint8_t*)0x180330fd9 = 0xfa;
    *(uint64_t*)0x180330fd8 = v3340;

    // 0x181570329: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x7f;
    *(uint8_t*)0x7fff001fed42 = 0xff;
    *(uint8_t*)0x7fff001fed41 = 0xb6;
    *(uint64_t*)0x7fff001fed40 = v3117;

    // 0x18157033a: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3455;

    // 0x181570364: mov qword ptr [rbp - 0x100], r14
    *(uint8_t*)0x7fff001fed37 = 0xff;
    *(uint8_t*)0x7fff001fed36 = 0xff;
    *(uint8_t*)0x7fff001fed35 = 0xff;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x6c;
    *(uint8_t*)0x7fff001fed32 = 0x3e;
    *(uint8_t*)0x7fff001fed31 = 0x61;
    *(uint64_t*)0x7fff001fed30 = v3582;

    // 0x181570378: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x93;
    *(uint8_t*)0x7fff001fed3a = 0xc1;
    *(uint8_t*)0x7fff001fed39 = 0x9e;
    *(uint64_t*)0x7fff001fed38 = v3603;

    // 0x181570393: mov qword ptr [r11 + r8], rsi
    *(uint8_t*)0x180330fe7 = 0x0;
    *(uint8_t*)0x180330fe6 = 0x0;
    *(uint8_t*)0x180330fe5 = 0x0;
    *(uint8_t*)0x180330fe4 = 0x0;
    *(uint8_t*)0x180330fe3 = 0x93;
    *(uint8_t*)0x180330fe2 = 0xc1;
    *(uint8_t*)0x180330fe1 = 0x9e;
    *(uint64_t*)0x180330fe0 = v3628;

    // 0x1815703c6: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3692;

    // 0x181570413: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3779;

    // 0x181570539: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x885a77fbebe98d83;

    // 0x181570549: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4139;

    // 0x181570600: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v4352;

    // 0x181570658: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x275ad5b72c337717;

    // 0x18157066c: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v4474;

    // 0x1815707b0: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0x2b;
    *(uint8_t*)0x7fff001fed7e = 0x45;
    *(uint8_t*)0x7fff001fed7d = 0x3a;
    *(uint8_t*)0x7fff001fed7c = 0x5a;
    *(uint8_t*)0x7fff001fed7b = 0x62;
    *(uint8_t*)0x7fff001fed7a = 0x34;
    *(uint8_t*)0x7fff001fed79 = 0xaa;
    *(uint64_t*)0x7fff001fed78 = v4348;

    // 0x1815707ca: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4889;

    // 0x1815707e3: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4917;

    // 0x181570816: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t254;
    *(uint8_t*)0x7fff001fed6e = t255;
    *(uint8_t*)0x7fff001fed6d = t256;
    *(uint8_t*)0x7fff001fed6c = t257;
    *(uint8_t*)0x7fff001fed6b = t258;
    *(uint8_t*)0x7fff001fed6a = t259;
    *(uint8_t*)0x7fff001fed69 = t260;
    *(uint64_t*)0x7fff001fed68 = v4986;

    // 0x1815708fe: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5252;

    // 0x18157094b: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x20df18277f3c2a2a;

    // 0x181570960: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5364;

    // 0x1815709d7: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5421;

    // 0x1815709e1: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x19;
    *(uint8_t*)0x7fff001fee06 = 0x7d;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0xb8;
    *(uint8_t*)0x7fff001fee03 = 0x52;
    *(uint8_t*)0x7fff001fee02 = 0x5d;
    *(uint8_t*)0x7fff001fee01 = 0xca;
    *(uint64_t*)0x7fff001fee00 = v5531;

    // 0x181570a6d: mov qword ptr [r14], r9
    *(uint8_t*)0x7fff001fee47 = 0x19;
    *(uint8_t*)0x7fff001fee46 = 0x7d;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0xb8;
    *(uint8_t*)0x7fff001fee43 = 0x52;
    *(uint8_t*)0x7fff001fee42 = 0x5d;
    *(uint8_t*)0x7fff001fee41 = 0xca;
    *(uint64_t*)0x7fff001fee40 = v5539;

    // 0x181570a70: mov qword ptr [r14 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v5726;

    // 0x181570a88: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x75;
    *(uint8_t*)0x7fff001fedf6 = 0x5;
    *(uint8_t*)0x7fff001fedf5 = 0x60;
    *(uint8_t*)0x7fff001fedf4 = 0xdd;
    *(uint8_t*)0x7fff001fedf3 = 0x1c;
    *(uint8_t*)0x7fff001fedf2 = 0x6e;
    *(uint8_t*)0x7fff001fedf1 = 0x9d;
    *(uint64_t*)0x7fff001fedf0 = v5762;

    // 0x181570aa3: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0xe;
    *(uint8_t*)0x7fff001fee0e = 0xcf;
    *(uint8_t*)0x7fff001fee0d = 0xc5;
    *(uint8_t*)0x7fff001fee0c = 0xe;
    *(uint8_t*)0x7fff001fee0b = 0x3b;
    *(uint8_t*)0x7fff001fee0a = 0xe6;
    *(uint8_t*)0x7fff001fee09 = 0xef;
    *(uint64_t*)0x7fff001fee08 = v5792;

    // 0x181570af3: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x36;
    *(uint8_t*)0x7fff001fede6 = 0x45;
    *(uint8_t*)0x7fff001fede5 = 0x5;
    *(uint8_t*)0x7fff001fede4 = 0xe3;
    *(uint8_t*)0x7fff001fede3 = 0x30;
    *(uint8_t*)0x7fff001fede2 = 0x74;
    *(uint8_t*)0x7fff001fede1 = 0x89;
    *(uint64_t*)0x7fff001fede0 = v5905;

    // 0x181570b35: mov qword ptr [r14 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t261;
    *(uint8_t*)0x7fff001feebe = t262;
    *(uint8_t*)0x7fff001feebd = t263;
    *(uint8_t*)0x7fff001feebc = t264;
    *(uint8_t*)0x7fff001feebb = t265;
    *(uint8_t*)0x7fff001feeba = t266;
    *(uint8_t*)0x7fff001feeb9 = t267;
    *(uint64_t*)0x7fff001feeb8 = v6015;

    // 0x181570b49: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x7c;
    *(uint8_t*)0x7fff001fedfe = 0x79;
    *(uint8_t*)0x7fff001fedfd = 0xcc;
    *(uint8_t*)0x7fff001fedfc = 0xbb;
    *(uint8_t*)0x7fff001fedfb = 0x4a;
    *(uint8_t*)0x7fff001fedfa = 0xe1;
    *(uint8_t*)0x7fff001fedf9 = 0x5e;
    *(uint64_t*)0x7fff001fedf8 = v6038;

    // 0x181570b50: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x7c;
    *(uint8_t*)0x7fff001fedee = 0x7a;
    *(uint8_t*)0x7fff001feded = 0x4c;
    *(uint8_t*)0x7fff001fedec = 0xba;
    *(uint8_t*)0x7fff001fedeb = 0x4b;
    *(uint8_t*)0x7fff001fedea = 0x1;
    *(uint8_t*)0x7fff001fede9 = 0x4e;
    *(uint64_t*)0x7fff001fede8 = v6056;

    // 0x181570bae: sub qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t268;
    *(uint8_t*)0x7fff001fed8e = t269;
    *(uint8_t*)0x7fff001fed8d = t270;
    *(uint8_t*)0x7fff001fed8c = t271;
    *(uint8_t*)0x7fff001fed8b = t272;
    *(uint8_t*)0x7fff001fed8a = t273;
    *(uint8_t*)0x7fff001fed89 = t274;
    *(uint64_t*)0x7fff001fed88 = t70;

    // 0x181570c16: mov qword ptr [r13 + 0x80], r14
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x1b;
    *(uint8_t*)0x7fff001feec2 = 0x4a;
    *(uint8_t*)0x7fff001feec1 = 0xfa;
    *(uint64_t*)0x7fff001feec0 = v6327;

    // 0x181570c4d: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t275;
    *(uint8_t*)0x7fff001fedbe = t276;
    *(uint8_t*)0x7fff001fedbd = t277;
    *(uint8_t*)0x7fff001fedbc = t278;
    *(uint8_t*)0x7fff001fedbb = t279;
    *(uint8_t*)0x7fff001fedba = t280;
    *(uint8_t*)0x7fff001fedb9 = t281;
    *(uint64_t*)0x7fff001fedb8 = v6392;

    // 0x181570c5f: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6415;

    // 0x181570c8c: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6457;

    // 0x181570cb1: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6506;

    // 0x181570cb8: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x59;
    *(uint8_t*)0x7fff001fedc6 = 0xfd;
    *(uint8_t*)0x7fff001fedc5 = 0xb8;
    *(uint8_t*)0x7fff001fedc4 = 0x60;
    *(uint8_t*)0x7fff001fedc3 = 0xa;
    *(uint8_t*)0x7fff001fedc2 = 0xa;
    *(uint8_t*)0x7fff001fedc1 = 0x5f;
    *(uint64_t*)0x7fff001fedc0 = v6523;

    // 0x181570cdf: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6576;

    // 0x181570ce9: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6591;

    // 0x181570cf0: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t282;
    *(uint8_t*)0x7fff001fedb6 = t283;
    *(uint8_t*)0x7fff001fedb5 = t284;
    *(uint8_t*)0x7fff001fedb4 = t285;
    *(uint8_t*)0x7fff001fedb3 = t286;
    *(uint8_t*)0x7fff001fedb2 = t287;
    *(uint8_t*)0x7fff001fedb1 = t288;
    *(uint64_t*)0x7fff001fedb0 = v6610;

    // 0x181570d77: mov qword ptr [r8 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t289;
    *(uint8_t*)0x7fff001feee6 = t290;
    *(uint8_t*)0x7fff001feee5 = t291;
    *(uint8_t*)0x7fff001feee4 = t292;
    *(uint8_t*)0x7fff001feee3 = t293;
    *(uint8_t*)0x7fff001feee2 = t294;
    *(uint8_t*)0x7fff001feee1 = t295;
    *(uint64_t*)0x7fff001feee0 = v6779;

    // 0x181570dbc: mov qword ptr [r8 + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = 0x59;
    *(uint8_t*)0x7fff001fef0e = 0xfd;
    *(uint8_t*)0x7fff001fef0d = 0xb8;
    *(uint8_t*)0x7fff001fef0c = 0x60;
    *(uint8_t*)0x7fff001fef0b = 0xa;
    *(uint8_t*)0x7fff001fef0a = 0xa;
    *(uint8_t*)0x7fff001fef09 = 0x5f;
    *(uint64_t*)0x7fff001fef08 = v6888;

    // 0x181570e14: mov qword ptr [r10 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t296;
    *(uint8_t*)0x7fff001fef36 = t297;
    *(uint8_t*)0x7fff001fef35 = t298;
    *(uint8_t*)0x7fff001fef34 = t299;
    *(uint8_t*)0x7fff001fef33 = t300;
    *(uint8_t*)0x7fff001fef32 = t301;
    *(uint8_t*)0x7fff001fef31 = t302;
    *(uint64_t*)0x7fff001fef30 = v7005;

    // 0x181570e33: mov qword ptr [r10 + 0x170], rbx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x93;
    *(uint8_t*)0x7fff001fefb2 = 0xc1;
    *(uint8_t*)0x7fff001fefb1 = 0x9e;
    *(uint64_t*)0x7fff001fefb0 = v7042;

    // 0x181570e52: mov qword ptr [r10 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t303;
    *(uint8_t*)0x7fff001fefde = t304;
    *(uint8_t*)0x7fff001fefdd = t305;
    *(uint8_t*)0x7fff001fefdc = t306;
    *(uint8_t*)0x7fff001fefdb = t307;
    *(uint8_t*)0x7fff001fefda = t308;
    *(uint8_t*)0x7fff001fefd9 = t309;
    *(uint64_t*)0x7fff001fefd8 = v7073;

    // 0x1803f721f: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x72;
    *(uint64_t*)0x7fff001fee38 = 0x1803f7224;

    // 0x1803f722c: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x72;
    *(uint64_t*)0x7fff001feff8 = 0x1803f7231;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t310;
    *(uint8_t*)0x7fff001feff6 = t311;
    *(uint8_t*)0x7fff001feff5 = t312;
    *(uint8_t*)0x7fff001feff4 = t313;
    *(uint8_t*)0x7fff001feff3 = t314;
    *(uint8_t*)0x7fff001feff2 = t315;
    *(uint8_t*)0x7fff001feff1 = t316;
    *(uint64_t*)0x7fff001feff0 = v7284;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t317;
    *(uint8_t*)0x7fff001fefee = t318;
    *(uint8_t*)0x7fff001fefed = t319;
    *(uint8_t*)0x7fff001fefec = t320;
    *(uint8_t*)0x7fff001fefeb = t321;
    *(uint8_t*)0x7fff001fefea = t322;
    *(uint8_t*)0x7fff001fefe9 = t323;
    *(uint64_t*)0x7fff001fefe8 = v7242;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t324;
    *(uint8_t*)0x7fff001fefe6 = t325;
    *(uint8_t*)0x7fff001fefe5 = t326;
    *(uint8_t*)0x7fff001fefe4 = t327;
    *(uint8_t*)0x7fff001fefe3 = t328;
    *(uint8_t*)0x7fff001fefe2 = t329;
    *(uint8_t*)0x7fff001fefe1 = t330;
    *(uint64_t*)0x7fff001fefe0 = v7276;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v7270;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t331;
```
