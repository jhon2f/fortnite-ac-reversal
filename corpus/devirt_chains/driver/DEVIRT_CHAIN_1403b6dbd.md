# Devirtualized pseudocode — chain driver_1403b6dbd

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b6dbd` |
| seed | `0x4c50ce5266afc89e` |
| insns_emulated | `4000` |
| expected_insns | `748` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x843e059925cd9950` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 710 |
| raw mem_writes | 7421 |
| stmts after lifting | 8131 |
| constant-only writes before fold | 7512 |
| constant-only writes after fold  | 7512 |
| byte-stores coalesced | 100 |
| stmts killed by DCE | 6895 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.22 |

## Final register state (meta.final_regs)

```
   rax = 0x843e059925cd8064
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x843e059925cd9952
```

## CSE common sub-expressions

```
    t1 = (v4404 ^ v4402)
    t2 = (v4406 * v4402)
    t3 = (v4417 >> 0x3c)
    t4 = (v4426 >> 0x20)
    t5 = (v4428 >> (zext<64>(extract<7:0>(v4419)) & 0x3f))
    t6 = (v4435 ^ v4413)
    t7 = (v4451 ^ v4449)
    t8 = (v4453 * v4449)
    t9 = (v4464 >> 0x3c)
   t10 = (v4473 >> 0x20)
   t11 = (v4475 >> (zext<64>(extract<7:0>(v4466)) & 0x3f))
   t12 = (v4442 * v4402)
   t13 = (v4482 ^ v4460)
   t14 = (v4493 * v4449)
   t15 = (v4489 ^ v4500)
   t16 = (v4513 ^ v4511)
   t17 = (v4515 * v4511)
   t18 = (v4526 >> 0x3c)
   t19 = (v4535 >> 0x20)
   t20 = (v4537 >> (zext<64>(extract<7:0>(v4528)) & 0x3f))
   t21 = (v4551 ^ v4504)
   t22 = (v4544 ^ v4522)
   t23 = (v4560 * v4511)
   t24 = (v4567 ^ v4500)
   t25 = (v4578 ^ v4571)
   t26 = (v4580 | v4553)
   t27 = (v4596 ^ v4594)
   t28 = (v4609 * v4594)
   t29 = (v4620 >> 0x3c)
   t30 = (v4629 >> 0x20)
   t31 = (v4631 >> (zext<64>(extract<7:0>(v4622)) & 0x3f))
   t32 = (v4638 ^ v4616)
   t33 = (v4645 * v4594)
   t34 = (v4652 ^ v4500)
   t35 = (v4663 ^ v4656)
   t36 = (v4665 | v4587)
   t37 = concat(0x0, ((v4749 == 1) ? 0x1 : 0x0))
   t38 = (v4755 ^ v4753)
   t39 = (v4757 * v4753)
   t40 = (v4768 >> 0x3c)
   t41 = (v4777 >> 0x20)
   t42 = (v4779 >> (zext<64>(extract<7:0>(v4770)) & 0x3f))
   t43 = (v4786 ^ v4764)
   t44 = (v4813 * v4753)
   t45 = (v4820 ^ v4500)
   t46 = (v4858 - v4850)
   t47 = (v4893 ^ v4891)
   t48 = (v4895 * v4891)
   t49 = (v4906 >> 0x3c)
   t50 = (v4915 >> 0x20)
   t51 = (v4917 >> (zext<64>(extract<7:0>(v4908)) & 0x3f))
   t52 = (v4931 + v4879)
   t53 = (v4924 ^ v4902)
   t54 = (v4976 * v4891)
   t55 = (v4989 ^ v4987)
   t56 = (v4991 * v4987)
   t57 = (v5002 >> 0x3c)
   t58 = (v5011 >> 0x20)
   t59 = (v5013 >> (zext<64>(extract<7:0>(v5004)) & 0x3f))
   t60 = (v5020 ^ v4998)
   t61 = (v5027 * v4987)
   t62 = (v4983 ^ v5034)
   t63 = (v5047 ^ v5045)
   t64 = (v5051 * v5045)
   t65 = (v5062 >> 0x3c)
   t66 = (v5071 >> 0x20)
   t67 = (v5073 >> (zext<64>(extract<7:0>(v5064)) & 0x3f))
   t68 = (v5087 ^ v5038)
   t69 = (v5080 ^ v5058)
   t70 = (v5096 * v5045)
   t71 = (v5103 ^ v5034)
   t72 = (v5114 ^ v5107)
   t73 = (v5116 | v5089)
   t74 = concat(0x3f9221, ((v5158 == 1) ? 0x1 : 0x0))
   t75 = (v5259 ^ v5257)
   t76 = (v5274 * v5257)
   t77 = (v5285 >> 0x3c)
   t78 = (v5294 >> 0x20)
   t79 = (v5296 >> (zext<64>(extract<7:0>(v5287)) & 0x3f))
   t80 = (v5303 ^ v5281)
   t81 = (v5334 * v5257)
   t82 = (v5341 ^ v5034)
   t83 = concat(0x0, ((v5367 == 1) ? 0x1 : 0x0))
   t84 = (v5384 ^ v5382)
   t85 = (v5386 * v5382)
   t86 = (v5397 >> 0x3c)
   t87 = (v5406 >> 0x20)
   t88 = (v5408 >> (zext<64>(extract<7:0>(v5399)) & 0x3f))
   t89 = (v5415 ^ v5393)
   t90 = (v5422 * v5382)
   t91 = (v5429 ^ v5034)
   t92 = (v5433 - v4687)
   t93 = (v5472 + v5464)
   t94 = (v5601 + v4831)
   t95 = (v5759 - v5545)
   t96 = (v5761 + v5769)
   t97 = (v5796 - v5545)
   t98 = (v5804 + v5769)
   t99 = (v5928 - v5926)
  t100 = (v5930 - v5554)
  t101 = (v5946 + v5938)
  t102 = (v6052 * v6048)
  t103 = (v6070 * v6050)
  t104 = (v6077 - v6066)
  t105 = (v6170 - v6168)
  t106 = (v6203 * v6050)
  t107 = (v6205 + v6066)
  t108 = (v6271 - v6273)
  t109 = (v6275 + v6283)
  t110 = extract<63:56>(v2048)
  t111 = extract<55:48>(v2048)
  t112 = extract<47:40>(v2048)
  t113 = extract<39:32>(v2048)
  t114 = extract<31:24>(v2048)
  t115 = extract<23:16>(v2048)
  t116 = extract<15:8>(v2048)
  t117 = extract<63:56>(v2050)
  t118 = extract<55:48>(v2050)
  t119 = extract<47:40>(v2050)
  t120 = extract<39:32>(v2050)
  t121 = extract<31:24>(v2050)
  t122 = extract<23:16>(v2050)
  t123 = extract<15:8>(v2050)
  t124 = extract<63:56>(v2054)
  t125 = extract<55:48>(v2054)
  t126 = extract<47:40>(v2054)
  t127 = extract<39:32>(v2054)
  t128 = extract<31:24>(v2054)
  t129 = extract<23:16>(v2054)
  t130 = extract<15:8>(v2054)
  t131 = extract<63:56>(v2058)
  t132 = extract<55:48>(v2058)
  t133 = extract<47:40>(v2058)
  t134 = extract<39:32>(v2058)
  t135 = extract<31:24>(v2058)
  t136 = extract<23:16>(v2058)
  t137 = extract<15:8>(v2058)
  t138 = extract<63:56>(v2056)
  t139 = extract<55:48>(v2056)
  t140 = extract<47:40>(v2056)
  t141 = extract<39:32>(v2056)
  t142 = extract<31:24>(v2056)
  t143 = extract<23:16>(v2056)
  t144 = extract<15:8>(v2056)
  t145 = extract<63:56>(v2051)
  t146 = extract<55:48>(v2051)
  t147 = extract<47:40>(v2051)
  t148 = extract<39:32>(v2051)
  t149 = extract<31:24>(v2051)
  t150 = extract<23:16>(v2051)
  t151 = extract<15:8>(v2051)
  t152 = extract<63:56>(v2053)
  t153 = extract<55:48>(v2053)
  t154 = extract<47:40>(v2053)
  t155 = extract<39:32>(v2053)
  t156 = extract<31:24>(v2053)
  t157 = extract<23:16>(v2053)
  t158 = extract<15:8>(v2053)
  t159 = extract<63:56>(v2055)
  t160 = extract<55:48>(v2055)
  t161 = extract<47:40>(v2055)
  t162 = extract<39:32>(v2055)
  t163 = extract<31:24>(v2055)
  t164 = extract<23:16>(v2055)
  t165 = extract<15:8>(v2055)
  t166 = extract<63:56>(v2057)
  t167 = extract<55:48>(v2057)
  t168 = extract<47:40>(v2057)
  t169 = extract<39:32>(v2057)
  t170 = extract<31:24>(v2057)
  t171 = extract<23:16>(v2057)
  t172 = extract<15:8>(v2057)
  t173 = extract<63:56>(v2403)
  t174 = extract<55:48>(v2403)
  t175 = extract<47:40>(v2403)
  t176 = extract<39:32>(v2403)
  t177 = extract<31:24>(v2403)
  t178 = extract<23:16>(v2403)
  t179 = extract<15:8>(v2403)
  t180 = extract<63:56>(v2059)
  t181 = extract<55:48>(v2059)
  t182 = extract<47:40>(v2059)
  t183 = extract<39:32>(v2059)
  t184 = extract<31:24>(v2059)
  t185 = extract<23:16>(v2059)
  t186 = extract<15:8>(v2059)
  t187 = extract<63:56>(v2049)
  t188 = extract<55:48>(v2049)
  t189 = extract<47:40>(v2049)
  t190 = extract<39:32>(v2049)
  t191 = extract<31:24>(v2049)
  t192 = extract<23:16>(v2049)
  t193 = extract<15:8>(v2049)
  t194 = extract<63:56>(v4400)
  t195 = extract<55:48>(v4400)
  t196 = extract<47:40>(v4400)
  t197 = extract<39:32>(v4400)
  t198 = extract<31:24>(v4400)
  t199 = extract<23:16>(v4400)
  t200 = extract<15:8>(v4400)
  t201 = extract<63:56>(v4831)
  t202 = extract<55:48>(v4831)
  t203 = extract<47:40>(v4831)
  t204 = extract<39:32>(v4831)
  t205 = extract<31:24>(v4831)
  t206 = extract<23:16>(v4831)
  t207 = extract<15:8>(v4831)
  t208 = extract<63:56>(v5160)
  t209 = extract<55:48>(v5160)
  t210 = extract<47:40>(v5160)
  t211 = extract<39:32>(v5160)
  t212 = extract<31:24>(v5160)
  t213 = extract<23:16>(v5160)
  t214 = extract<15:8>(v5160)
  t215 = extract<63:56>(v5173)
  t216 = extract<55:48>(v5173)
  t217 = extract<47:40>(v5173)
  t218 = extract<39:32>(v5173)
  t219 = extract<31:24>(v5173)
  t220 = extract<23:16>(v5173)
  t221 = extract<15:8>(v5173)
  t222 = extract<63:56>(v5186)
  t223 = extract<55:48>(v5186)
  t224 = extract<47:40>(v5186)
  t225 = extract<39:32>(v5186)
  t226 = extract<31:24>(v5186)
  t227 = extract<23:16>(v5186)
  t228 = extract<15:8>(v5186)
  t229 = extract<63:56>(v5199)
  t230 = extract<55:48>(v5199)
  t231 = extract<47:40>(v5199)
  t232 = extract<39:32>(v5199)
  t233 = extract<31:24>(v5199)
  t234 = extract<23:16>(v5199)
  t235 = extract<15:8>(v5199)
  t236 = extract<63:56>(v5212)
  t237 = extract<55:48>(v5212)
  t238 = extract<47:40>(v5212)
  t239 = extract<39:32>(v5212)
  t240 = extract<31:24>(v5212)
  t241 = extract<23:16>(v5212)
  t242 = extract<15:8>(v5212)
  t243 = extract<63:56>(v5049)
  t244 = extract<55:48>(v5049)
  t245 = extract<47:40>(v5049)
  t246 = extract<39:32>(v5049)
  t247 = extract<31:24>(v5049)
  t248 = extract<23:16>(v5049)
  t249 = extract<15:8>(v5049)
  t250 = (v5345 - v5352)
  t251 = extract<63:56>(v6184)
  t252 = extract<55:48>(v6184)
  t253 = extract<47:40>(v6184)
  t254 = extract<39:32>(v6184)
  t255 = extract<31:24>(v6184)
  t256 = extract<23:16>(v6184)
  t257 = extract<15:8>(v6184)
  t258 = extract<63:56>(v6217)
  t259 = extract<55:48>(v6217)
  t260 = extract<47:40>(v6217)
  t261 = extract<39:32>(v6217)
  t262 = extract<31:24>(v6217)
  t263 = extract<23:16>(v6217)
  t264 = extract<15:8>(v6217)
  t265 = extract<63:56>(v6252)
  t266 = extract<55:48>(v6252)
  t267 = extract<47:40>(v6252)
  t268 = extract<39:32>(v6252)
  t269 = extract<31:24>(v6252)
  t270 = extract<23:16>(v6252)
  t271 = extract<15:8>(v6252)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142695f3e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141625cae: mov rbp, rsp
    rbp = v2783;

    // 0x141625cb8: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x141625cc0: mov r14, qword ptr [r12 + 0xf0]
    r14 = v2406;

    // 0x141625cc8: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v2744;

    // 0x141625d0c: mov rcx, rdx
    rcx = v2869;

    // 0x141625d22: imul rsi, rax
    rsi = v2891;

    // 0x141625d45: mov r9, r14
    r9 = v2807;

    // 0x141625d48: xor r9, rdi
    r9 = v2952;

    // 0x141625d4f: mov rcx, r9
    rcx = v2963;

    // 0x141625d56: mov r8, r9
    r8 = v2963;

    // 0x141625d6a: mov r11, r14
    r11 = v2807;

    // 0x141625d6d: xor r11, r10
    r11 = v2992;

    // 0x141625d74: mov rcx, r11
    rcx = v3003;

    // 0x141625d7b: mov rsi, r11
    rsi = v3003;

    // 0x141625dad: mov r9, r14
    r9 = v2807;

    // 0x141625db0: xor r9, r8
    r9 = v3071;

    // 0x141625db7: mov rcx, r9
    rcx = v3082;

    // 0x141625dbe: mov r10, r9
    r10 = v3082;

    // 0x141625de9: mov r10, r14
    r10 = v2807;

    // 0x141625dec: xor r10, r9
    r10 = v3138;

    // 0x141625df3: mov rcx, r10
    rcx = v3149;

    // 0x141625dfa: mov r11, r10
    r11 = v3149;

    // 0x141625e2d: mov r9, r14
    r9 = v2807;

    // 0x141625e30: xor r9, r8
    r9 = v3221;

    // 0x141625e37: mov rcx, r9
    rcx = v3232;

    // 0x141625e3e: mov r10, r9
    r10 = v3232;

    // 0x141625e6d: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x141625e71: add rcx, r11
    rcx = v3309;

    // 0x141625e78: mov rcx, r15
    rcx = v2805;

    // 0x141625e9b: imul rdi, rax
    rdi = v3359;

    // 0x141625eb1: mov rsi, rax
    rsi = v3388;

    // 0x141625ee0: add rax, rdi
    rax = v3367;

    // 0x141625f03: mov r12, r14
    r12 = v2807;

    // 0x141625f09: mov r15, r14
    r15 = v2807;

    // 0x141625f0c: mov r10, r14
    r10 = v2807;

    // 0x141625f1d: mov r9, rbx
    r9 = v3531;

    // 0x141625f2b: add r9, rdi
    r9 = v3544;

    // 0x141625f35: mov r14, r8
    r14 = v3556;

    // 0x141625f3c: add r14, r9
    r14 = v3548;

    // 0x141625f4c: add r13, r13
    r13 = v3579;

    // 0x141625f59: add rcx, r14
    rcx = v3594;

    // 0x141625f5c: mov rdx, rcx
    rdx = v3596;

    // 0x141625f5f: sub rcx, r13
    rcx = v3596;

    // 0x141625f69: mov r13, r10
    r13 = v3515;

    // 0x141625fac: mov r15, r9
    r15 = v3548;

    // 0x141625fcf: mov r13, r9
    r13 = v3736;

    // 0x141626027: mov r14, qword ptr [rbp - 8]
    r14 = v2809;

    // 0x14162602e: mov r15, qword ptr [rbp - 0x60]
    r15 = v2673;

    // 0x141626032: mov rcx, qword ptr [r15 + 0xc0]
    rcx = v2390;

    // 0x141626057: mov r9, r10
    r9 = v3515;

    // 0x14162605a: xor r9, r8
    r9 = v3945;

    // 0x141626061: mov rcx, r9
    rcx = v3956;

    // 0x141626068: mov rdi, r9
    rdi = v3956;

    // 0x141626090: mov r9, r10
    r9 = v3515;

    // 0x141626093: xor r9, r8
    r9 = v4006;

    // 0x14162609a: mov rcx, r9
    rcx = v4017;

    // 0x1416260a1: mov rdx, r9
    rdx = v4017;

    // 0x1416260bf: mov r9, r10
    r9 = v3515;

    // 0x1416260c2: xor r9, r8
    r9 = v4064;

    // 0x1416260c9: mov rcx, r9
    rcx = v4075;

    // 0x1416260d0: mov rbx, r9
    rbx = v4075;

    // 0x141626103: add rax, r13
    rax = v3885;

    // 0x14162610d: mov r13, r14
    r13 = v3894;

    // 0x141626110: mov rax, qword ptr [rbp - 0x30]
    rax = v2867;

    // 0x141626128: sub rdx, r11
    rdx = v4187;

    // 0x14162612b: imul rdx, r9
    rdx = v4189;

    // 0x14162613f: mov r9, r10
    r9 = v3515;

    // 0x141626149: xor r9, r8
    r9 = v4210;

    // 0x141626150: mov rcx, r9
    rcx = v4232;

    // 0x141626157: mov r14, r9
    r14 = v4232;

    // 0x14162615e: shr r14, cl
    r14 = v4247;

    // 0x141626187: mov rsi, rcx
    rsi = v4302;

    // 0x14162619b: mov r8, r10
    r8 = v3515;

    // 0x14162619e: xor r8, rax
    r8 = v4322;

    // 0x1416261a5: mov rcx, r8
    rcx = v4333;

    // 0x1416261ac: mov r9, r8
    r9 = v4333;

    // 0x1416261b3: shr r9, cl
    r9 = v4348;

    // 0x1416261c0: lea r14, [r11 + rdx]
    r14 = v4197;

    // 0x1416261d4: mov rax, qword ptr [r15 + 0x50]
    rax = v2054;

    // 0x1416261e2: mov rdi, rax
    rdi = v4400;

    // 0x1416261e5: xor rdi, r9
    rdi = t1;

    // 0x1416261e8: imul rdi, r9
    rdi = t2;

    // 0x1416261ec: mov rcx, rdi
    rcx = v4413;

    // 0x1416261ef: shr rcx, 0x3c
    rcx = t3;

    // 0x1416261f3: mov r8, rdi
    r8 = v4413;

    // 0x1416261f6: shr r8, 0x20
    r8 = t4;

    // 0x1416261fa: shr r8, cl
    r8 = t5;

    // 0x1416261fd: xor r8, rdi
    r8 = t6;

    // 0x14162620a: mov r12, rax
    r12 = v4400;

    // 0x14162620d: xor r12, rbx
    r12 = t7;

    // 0x141626210: imul r12, rbx
    r12 = t8;

    // 0x141626214: mov rcx, r12
    rcx = v4460;

    // 0x141626217: shr rcx, 0x3c
    rcx = t9;

    // 0x14162621b: mov rdi, r12
    rdi = v4460;

    // 0x14162621e: shr rdi, 0x20
    rdi = t10;

    // 0x141626222: shr rdi, cl
    rdi = t11;

    // 0x141626225: imul r8, r9
    r8 = t12;

    // 0x141626229: xor rdi, r12
    rdi = t13;

    // 0x14162622c: imul rdi, rbx
    rdi = t14;

    // 0x141626230: xor r8, rdi
    r8 = t15;

    // 0x14162623d: mov rbx, rax
    rbx = v4400;

    // 0x141626240: xor rbx, r9
    rbx = t16;

    // 0x141626243: imul rbx, r9
    rbx = t17;

    // 0x141626247: mov rcx, rbx
    rcx = v4522;

    // 0x14162624a: shr rcx, 0x3c
    rcx = t18;

    // 0x14162624e: mov r12, rbx
    r12 = v4522;

    // 0x141626251: shr r12, 0x20
    r12 = t19;

    // 0x141626255: shr r12, cl
    r12 = t20;

    // 0x141626262: xor rcx, r8
    rcx = t21;

    // 0x141626265: xor r12, rbx
    r12 = t22;

    // 0x141626268: imul r12, r9
    r12 = t23;

    // 0x14162626c: xor r12, rdi
    r12 = t24;

    // 0x141626279: xor r9, r12
    r9 = t25;

    // 0x14162627c: or r9, rcx
    r9 = t26;

    // 0x141626289: mov rbx, rax
    rbx = v4400;

    // 0x141626290: xor rbx, r8
    rbx = t27;

    // 0x141626293: imul rbx, r8
    rbx = t28;

    // 0x141626297: mov rcx, rbx
    rcx = v4616;

    // 0x14162629a: shr rcx, 0x3c
    rcx = t29;

    // 0x14162629e: mov r12, rbx
    r12 = v4616;

    // 0x1416262a1: shr r12, 0x20
    r12 = t30;

    // 0x1416262a5: shr r12, cl
    r12 = t31;

    // 0x1416262a8: xor r12, rbx
    r12 = t32;

    // 0x1416262ab: imul r12, r8
    r12 = t33;

    // 0x1416262af: xor r12, rdi
    r12 = t34;

    // 0x1416262bc: xor rcx, r12
    rcx = t35;

    // 0x1416262c3: mov r8, qword ptr [rbp - 0x10]
    r8 = v3388;

    // 0x1416262cd: add r14, r10
    r14 = v4380;

    // 0x1416262dd: mov r13, r14
    r13 = v4687;

    // 0x1416262f2: mov r14, r12
    r14 = v4731;

    // 0x1416262f7: or rcx, r9
    rcx = t36;

    // 0x1416262fa: sete sil
    rsi = t37;

    // 0x141626308: mov r12, rax
    r12 = v4400;

    // 0x14162630b: xor r12, rbx
    r12 = t38;

    // 0x14162630e: imul r12, rbx
    r12 = t39;

    // 0x141626312: mov rcx, r12
    rcx = v4764;

    // 0x141626315: shr rcx, 0x3c
    rcx = t40;

    // 0x141626319: mov rax, r12
    rax = v4764;

    // 0x14162631c: shr rax, 0x20
    rax = t41;

    // 0x141626320: shr rax, cl
    rax = t42;

    // 0x141626326: mov r8, rsi
    r8 = v4793;

    // 0x141626330: xor rax, r12
    rax = t43;

    // 0x141626333: imul rax, rbx
    rax = t44;

    // 0x141626337: xor rax, rdi
    rax = t45;

    // 0x14162633a: sub rax, r11
    rax = v4824;

    // 0x141626341: add r10, rdx
    r10 = v4197;

    // 0x141626344: mov rsi, rax
    rsi = v4831;

    // 0x141626347: sub rsi, r10
    rsi = t46;

    // 0x14162634e: sub rsi, r14
    rsi = v4860;

    // 0x141626351: mov rax, r15
    rax = v3903;

    // 0x141626354: mov rdx, qword ptr [r15 + 0x158]
    rdx = v2059;

    // 0x141626365: mov rbx, rdx
    rbx = v4889;

    // 0x141626368: xor rbx, r11
    rbx = t47;

    // 0x14162636b: imul rbx, r11
    rbx = t48;

    // 0x14162636f: mov rcx, rbx
    rcx = v4902;

    // 0x141626372: shr rcx, 0x3c
    rcx = t49;

    // 0x141626376: mov rdi, rbx
    rdi = v4902;

    // 0x141626379: shr rdi, 0x20
    rdi = t50;

    // 0x14162637d: shr rdi, cl
    rdi = t51;

    // 0x14162638a: add r9, rsi
    r9 = t52;

    // 0x141626399: add rcx, r13
    rcx = v4705;

    // 0x1416263a9: xor rdi, rbx
    rdi = t53;

    // 0x1416263ac: imul rdi, r11
    rdi = t54;

    // 0x1416263ba: mov rbx, rdx
    rbx = v4889;

    // 0x1416263bd: xor rbx, r11
    rbx = t55;

    // 0x1416263c0: imul rbx, r11
    rbx = t56;

    // 0x1416263c4: mov rcx, rbx
    rcx = v4998;

    // 0x1416263c7: shr rcx, 0x3c
    rcx = t57;

    // 0x1416263cb: mov r12, rbx
    r12 = v4998;

    // 0x1416263ce: shr r12, 0x20
    r12 = t58;

    // 0x1416263d2: shr r12, cl
    r12 = t59;

    // 0x1416263d5: xor r12, rbx
    r12 = t60;

    // 0x1416263d8: imul r12, r11
    r12 = t61;

    // 0x1416263dc: xor rdi, r12
    rdi = t62;

    // 0x1416263e9: mov rbx, rdx
    rbx = v4889;

    // 0x1416263ec: mov r15, rdx
    r15 = v4889;

    // 0x1416263ef: xor rbx, r11
    rbx = t63;

    // 0x1416263f2: imul rbx, r11
    rbx = t64;

    // 0x1416263f6: mov rcx, rbx
    rcx = v5058;

    // 0x1416263f9: shr rcx, 0x3c
    rcx = t65;

    // 0x1416263fd: mov r13, rbx
    r13 = v5058;

    // 0x141626400: shr r13, 0x20
    r13 = t66;

    // 0x141626404: shr r13, cl
    r13 = t67;

    // 0x141626411: xor rcx, rdi
    rcx = t68;

    // 0x141626414: xor r13, rbx
    r13 = t69;

    // 0x141626417: imul r13, r11
    r13 = t70;

    // 0x14162641b: xor r13, r12
    r13 = t71;

    // 0x141626428: xor rdi, r13
    rdi = t72;

    // 0x14162642b: mov r13, qword ptr [rbp - 8]
    r13 = v2809;

    // 0x141626432: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3478;

    // 0x141626447: or rdi, rcx
    rdi = t73;

    // 0x14162644a: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x141626452: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x14162645d: mov rcx, qword ptr [rax + 0x100]
    rcx = v2055;

    // 0x14162646b: mov rcx, qword ptr [rax + 0x150]
    rcx = v2403;

    // 0x141626479: mov rcx, qword ptr [rax + 0x170]
    rcx = v2049;

    // 0x141626484: mov rcx, qword ptr [rax + 0x198]
    rcx = v2729;

    // 0x14162649c: mov rax, qword ptr [rbp - 0x50]
    rax = v2933;

    // 0x1416264a8: sete bl
    rbx = t74;

    // 0x1416264b5: mov rdx, r15
    rdx = v5049;

    // 0x1416264b8: mov rdi, r15
    rdi = v5049;

    // 0x1416264c2: xor rdx, r8
    rdx = t75;

    // 0x1416264c5: imul rdx, r8
    rdx = t76;

    // 0x1416264c9: mov rcx, rdx
    rcx = v5281;

    // 0x1416264cc: shr rcx, 0x3c
    rcx = t77;

    // 0x1416264d0: mov rax, rdx
    rax = v5281;

    // 0x1416264d3: shr rax, 0x20
    rax = t78;

    // 0x1416264d7: shr rax, cl
    rax = t79;

    // 0x1416264da: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3683;

    // 0x1416264de: mov r15, qword ptr [rbp - 0x40]
    r15 = v3710;

    // 0x1416264e2: mov r11, qword ptr [rbp - 0x20]
    r11 = v4144;

    // 0x1416264ed: xor rax, rdx
    rax = t80;

    // 0x1416264f0: imul rax, r8
    rax = t81;

    // 0x1416264f4: xor rax, r12
    rax = t82;

    // 0x141626506: sete dl
    rdx = t83;

    // 0x14162650e: mov rsi, rdx
    rsi = v5373;

    // 0x14162651b: mov rdx, rdi
    rdx = v5261;

    // 0x14162651e: xor rdx, rax
    rdx = t84;

    // 0x141626521: imul rdx, rax
    rdx = t85;

    // 0x141626525: mov rcx, rdx
    rcx = v5393;

    // 0x141626528: shr rcx, 0x3c
    rcx = t86;

    // 0x14162652c: mov rdi, rdx
    rdi = v5393;

    // 0x14162652f: shr rdi, 0x20
    rdi = t87;

    // 0x141626533: shr rdi, cl
    rdi = t88;

    // 0x141626536: xor rdi, rdx
    rdi = t89;

    // 0x141626539: imul rdi, rax
    rdi = t90;

    // 0x14162653d: xor rdi, r12
    rdi = t91;

    // 0x141626540: sub rdi, qword ptr [rbp - 0x70]
    rdi = t92;

    // 0x141626544: sub rdi, qword ptr [rbp - 0x78]
    rdi = v5440;

    // 0x141626548: sub rdi, r9
    rdi = v5448;

    // 0x14162654b: sub rdi, r14
    rdi = v5456;

    // 0x141626558: add rax, rdi
    rax = t93;

    // 0x14162655f: add r10, qword ptr [rbp - 0x18]
    r10 = v5482;

    // 0x141626563: add r10, r14
    r10 = v5490;

    // 0x141626577: mov r10, rsi
    r10 = v5380;

    // 0x14162657a: add rcx, rax
    rcx = v5508;

    // 0x14162657d: mov r11, rcx
    r11 = v5522;

    // 0x1416265ba: or rdx, qword ptr [rbp - 0x58]
    rdx = v2837;

    // 0x1416265c8: add rax, qword ptr [rbp - 0x28]
    rax = t94;

    // 0x1416265cc: mov rsi, qword ptr [rbp - 0x98]
    rsi = v4793;

    // 0x1416265eb: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v4169;

    // 0x1416265f2: imul rax, rbx
    rax = v5630;

    // 0x141626603: mov r8, qword ptr [rbp - 0xc8]
    r8 = v4302;

    // 0x141626612: sub rax, rcx
    rax = v5640;

    // 0x141626622: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4718;

    // 0x141626631: sub rax, r9
    rax = v5671;

    // 0x14162664d: mov r9, rsi
    r9 = v5611;

    // 0x141626650: or r9, rcx
    r9 = v5689;

    // 0x141626653: mov r13, qword ptr [rbp - 0x80]
    r13 = v5160;

    // 0x141626657: sub r13, r15
    r13 = t95;

    // 0x141626664: add r13, r14
    r13 = t96;

    // 0x141626667: mov rcx, rdx
    rcx = v5594;

    // 0x14162666a: or rcx, r8
    rcx = v5654;

    // 0x14162666d: mov rax, rcx
    rax = v5781;

    // 0x141626674: mov rdi, qword ptr [rbp - 0x30]
    rdi = v4400;

    // 0x141626678: sub rdi, rax
    rdi = v5794;

    // 0x14162667b: sub rdi, r15
    rdi = t97;

    // 0x141626682: add rdi, r14
    rdi = t98;

    // 0x141626689: sub r13, rdi
    r13 = v5771;

    // 0x14162668c: sub r13, rax
    r13 = v5835;

    // 0x14162668f: mov rsi, r13
    rsi = v5843;

    // 0x14162669f: add rax, r14
    rax = v5855;

    // 0x1416266a2: add rax, rdi
    rax = v5831;

    // 0x1416266a5: mov r15, r10
    r15 = v5520;

    // 0x1416266a8: mov r13, qword ptr [rbp - 0x88]
    r13 = v5136;

    // 0x1416266af: or r10, r13
    r10 = v5881;

    // 0x1416266b6: add rax, rsi
    rax = v5890;

    // 0x1416266b9: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2673;

    // 0x1416266c4: mov r11, qword ptr [rbp - 0xf0]
    r11 = v2805;

    // 0x1416266cb: mov rdi, qword ptr [rbp - 0x90]
    rdi = v5173;

    // 0x1416266d2: sub rdi, r11
    rdi = t99;

    // 0x1416266d5: sub rdi, r12
    rdi = t100;

    // 0x1416266e2: add rax, rdi
    rax = t101;

    // 0x1416266e8: mov rdi, r11
    rdi = v5926;

    // 0x1416266f8: or rdx, r13
    rdx = v5881;

    // 0x1416266fb: or rdx, r8
    rdx = v5654;

    // 0x1416266fe: or rdx, r9
    rdx = v5752;

    // 0x141626701: or rdx, r15
    rdx = v5879;

    // 0x141626708: add r11, rax
    r11 = v5968;

    // 0x14162670f: or r13, r8
    r13 = v5654;

    // 0x141626712: or r13, r9
    r13 = v5752;

    // 0x141626715: or r13, r15
    r13 = v5879;

    // 0x141626722: mov r8, qword ptr [rbp - 0xa8]
    r8 = v5199;

    // 0x141626729: mov rax, r8
    rax = v6050;

    // 0x14162672c: imul rax, r11
    rax = t102;

    // 0x141626730: add rax, r14
    rax = v6054;

    // 0x141626733: imul rax, rbx
    rax = v6058;

    // 0x14162673a: imul r11, r8
    r11 = t103;

    // 0x14162673e: sub r11, rax
    r11 = t104;

    // 0x141626745: or r13, rbx
    r13 = v5638;

    // 0x141626748: mov r15, rbx
    r15 = v5638;

    // 0x141626755: imul r12, r13
    r12 = v6102;

    // 0x141626766: imul rbx, rdi
    rbx = v5964;

    // 0x141626771: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v3515;

    // 0x141626778: mov r12, qword ptr [rbp - 0xe0]
    r12 = v3885;

    // 0x141626786: add rbx, r12
    rbx = v6135;

    // 0x141626790: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v5186;

    // 0x141626797: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v5225;

    // 0x14162679e: sub rbx, rdx
    rbx = t105;

    // 0x1416267a5: add rbx, rdx
    rbx = v6168;

    // 0x1416267b9: imul rdx, r8
    rdx = t106;

    // 0x1416267bd: add rdx, rax
    rdx = t107;

    // 0x1416267c0: add r11, rdx
    r11 = v6209;

    // 0x1416267ca: mov rax, qword ptr [rbp - 0xa0]
    rax = v5049;

    // 0x1416267d1: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5242;

    // 0x1416267d5: sub rax, rdx
    rax = v6236;

    // 0x1416267d8: imul rax, r13
    rax = v6240;

    // 0x1416267dc: add rax, rdx
    rax = v6248;

    // 0x1416267e6: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5212;

    // 0x1416267ea: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5545;

    // 0x1416267ee: sub rdx, rdi
    rdx = t108;

    // 0x1416267fb: add rdx, rax
    rdx = t109;

    // 0x1416267fe: mov rax, qword ptr [rbp - 0x48]
    rax = v5563;

    // 0x141626809: sub rax, rcx
    rax = v6295;

    // 0x14162680c: mov rdi, rax
    rdi = v6307;

    // 0x141626820: sub rdx, rcx
    rdx = v6285;

    // 0x141626823: add rcx, r14
    rcx = v5855;

    // 0x141626826: sub rdx, rax
    rdx = v6331;

    // 0x141626829: add rcx, rax
    rcx = v6327;

    // 0x141626830: add rcx, rdx
    rcx = v6363;

    // 0x141626848: add rax, qword ptr [rbp - 8]
    rax = v6388;

    // 0x14162685d: imul rax, r15
    rax = v6415;

    // 0x141626861: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5735;

    // 0x141626865: mov rdi, qword ptr [rbp - 0x38]
    rdi = v5706;

    // 0x141626869: sub rdi, rdx
    rdi = v6423;

    // 0x141626884: add rax, qword ptr [rbp - 0x58]
    rax = v6447;

    // 0x141626888: add rax, qword ptr [rbp - 0x40]
    rax = v6455;

    // 0x14162688c: add rax, rdx
    rax = v6463;

    // 0x14162688f: add rax, rcx
    rax = v6471;

    // 0x1416268a3: mov r12, rsi
    r12 = v5902;

    // 0x1416268ad: pop rbp
    rbp = v2057;

    // 0x1403adaf2: mov rsp, r12
    rsp = v6505;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5894;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6008;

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
    rax = v6149;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6184;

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
    rbx = v6217;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6252;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6367;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403adb02: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t110;
    *(uint8_t*)0x7fff001fee4e = t111;
    *(uint8_t*)0x7fff001fee4d = t112;
    *(uint8_t*)0x7fff001fee4c = t113;
    *(uint8_t*)0x7fff001fee4b = t114;
    *(uint8_t*)0x7fff001fee4a = t115;
    *(uint8_t*)0x7fff001fee49 = t116;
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
    *(uint8_t*)0x7fff001fee77 = t117;
    *(uint8_t*)0x7fff001fee76 = t118;
    *(uint8_t*)0x7fff001fee75 = t119;
    *(uint8_t*)0x7fff001fee74 = t120;
    *(uint8_t*)0x7fff001fee73 = t121;
    *(uint8_t*)0x7fff001fee72 = t122;
    *(uint8_t*)0x7fff001fee71 = t123;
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
    *(uint8_t*)0x7fff001fee97 = t124;
    *(uint8_t*)0x7fff001fee96 = t125;
    *(uint8_t*)0x7fff001fee95 = t126;
    *(uint8_t*)0x7fff001fee94 = t127;
    *(uint8_t*)0x7fff001fee93 = t128;
    *(uint8_t*)0x7fff001fee92 = t129;
    *(uint8_t*)0x7fff001fee91 = t130;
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
    *(uint8_t*)0x7fff001feecf = t131;
    *(uint8_t*)0x7fff001feece = t132;
    *(uint8_t*)0x7fff001feecd = t133;
    *(uint8_t*)0x7fff001feecc = t134;
    *(uint8_t*)0x7fff001feecb = t135;
    *(uint8_t*)0x7fff001feeca = t136;
    *(uint8_t*)0x7fff001feec9 = t137;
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
    *(uint8_t*)0x7fff001fee27 = t138;
    *(uint8_t*)0x7fff001fee26 = t139;
    *(uint8_t*)0x7fff001fee25 = t140;
    *(uint8_t*)0x7fff001fee24 = t141;
    *(uint8_t*)0x7fff001fee23 = t142;
    *(uint8_t*)0x7fff001fee22 = t143;
    *(uint8_t*)0x7fff001fee21 = t144;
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
    *(uint8_t*)0x7fff001fef2f = t145;
    *(uint8_t*)0x7fff001fef2e = t146;
    *(uint8_t*)0x7fff001fef2d = t147;
    *(uint8_t*)0x7fff001fef2c = t148;
    *(uint8_t*)0x7fff001fef2b = t149;
    *(uint8_t*)0x7fff001fef2a = t150;
    *(uint8_t*)0x7fff001fef29 = t151;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t152;
    *(uint8_t*)0x7fff001fef3e = t153;
    *(uint8_t*)0x7fff001fef3d = t154;
    *(uint8_t*)0x7fff001fef3c = t155;
    *(uint8_t*)0x7fff001fef3b = t156;
    *(uint8_t*)0x7fff001fef3a = t157;
    *(uint8_t*)0x7fff001fef39 = t158;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t159;
    *(uint8_t*)0x7fff001fef46 = t160;
    *(uint8_t*)0x7fff001fef45 = t161;
    *(uint8_t*)0x7fff001fef44 = t162;
    *(uint8_t*)0x7fff001fef43 = t163;
    *(uint8_t*)0x7fff001fef42 = t164;
    *(uint8_t*)0x7fff001fef41 = t165;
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
    *(uint8_t*)0x7fff001fef67 = t166;
    *(uint8_t*)0x7fff001fef66 = t167;
    *(uint8_t*)0x7fff001fef65 = t168;
    *(uint8_t*)0x7fff001fef64 = t169;
    *(uint8_t*)0x7fff001fef63 = t170;
    *(uint8_t*)0x7fff001fef62 = t171;
    *(uint8_t*)0x7fff001fef61 = t172;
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
    *(uint8_t*)0x7fff001fef97 = t173;
    *(uint8_t*)0x7fff001fef96 = t174;
    *(uint8_t*)0x7fff001fef95 = t175;
    *(uint8_t*)0x7fff001fef94 = t176;
    *(uint8_t*)0x7fff001fef93 = t177;
    *(uint8_t*)0x7fff001fef92 = t178;
    *(uint8_t*)0x7fff001fef91 = t179;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t180;
    *(uint8_t*)0x7fff001fef9e = t181;
    *(uint8_t*)0x7fff001fef9d = t182;
    *(uint8_t*)0x7fff001fef9c = t183;
    *(uint8_t*)0x7fff001fef9b = t184;
    *(uint8_t*)0x7fff001fef9a = t185;
    *(uint8_t*)0x7fff001fef99 = t186;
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
    *(uint8_t*)0x7fff001fefb7 = t187;
    *(uint8_t*)0x7fff001fefb6 = t188;
    *(uint8_t*)0x7fff001fefb5 = t189;
    *(uint8_t*)0x7fff001fefb4 = t190;
    *(uint8_t*)0x7fff001fefb3 = t191;
    *(uint8_t*)0x7fff001fefb2 = t192;
    *(uint8_t*)0x7fff001fefb1 = t193;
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

    // 0x1403b6dd4: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142695f4f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142695f5d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x142695f72: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x70;
    *(uint8_t*)0x7fff001fefe6 = 0xd3;
    *(uint8_t*)0x7fff001fefe5 = 0x5e;
    *(uint8_t*)0x7fff001fefe4 = 0x86;
    *(uint8_t*)0x7fff001fefe3 = 0x3f;
    *(uint8_t*)0x7fff001fefe2 = 0x92;
    *(uint8_t*)0x7fff001fefe1 = 0x21;
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x141625cad: push rbp
    *(uint8_t*)0x7fff001fee37 = t166;
    *(uint8_t*)0x7fff001fee36 = t167;
    *(uint8_t*)0x7fff001fee35 = t168;
    *(uint8_t*)0x7fff001fee34 = t169;
    *(uint8_t*)0x7fff001fee33 = t170;
    *(uint8_t*)0x7fff001fee32 = t171;
    *(uint8_t*)0x7fff001fee31 = t172;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141625ce9: cmp r13, rax
    *(bytes<0>*)<sym> = 0x4d00df77cd6550c7;

    // 0x141625cef: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v2837;

    // 0x141625cff: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x4d00df77cd6550c8;

    // 0x141625d26: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2867;

    // 0x141625d2d: mov qword ptr [rbp - 0xf0], r15
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xf0;
    *(uint64_t*)0x7fff001fed40 = v2805;

    // 0x141625d37: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v2933;

    // 0x141625e5f: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x3017fabcc703f10;

    // 0x141625e74: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0xa9;
    *(uint8_t*)0x7fff001fedce = 0x36;
    *(uint8_t*)0x7fff001fedcd = 0x29;
    *(uint8_t*)0x7fff001fedcc = 0x18;
    *(uint8_t*)0x7fff001fedcb = 0x33;
    *(uint8_t*)0x7fff001fedca = 0xd4;
    *(uint8_t*)0x7fff001fedc9 = 0x58;
    *(uint64_t*)0x7fff001fedc8 = v3311;

    // 0x141625eab: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xf7ed68bdd1536f16;

    // 0x141625eb4: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3388;

    // 0x141625ec5: mov qword ptr [rbp - 8], r13
    *(uint64_t*)0x7fff001fee28 = v2809;

    // 0x141625eef: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xc2a55acf57dc1dd6;

    // 0x141625ef6: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3478;

    // 0x141625eff: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xee;
    *(uint64_t*)0x7fff001fedd0 = v2673;

    // 0x141625f9d: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v3683;

    // 0x141625fa8: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3710;

    // 0x141625fd9: cmp rdi, r15
    *(bytes<0>*)<sym> = v3544;

    // 0x141625fe0: cmp r9, r15
    *(bytes<0>*)<sym> = v3736;

    // 0x141626000: cmp rdx, r14
    *(bytes<0>*)<sym> = v3752;

    // 0x141626009: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141626039: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x3d;
    *(uint64_t*)0x7fff001fed48 = v3905;

    // 0x141626046: mov qword ptr [rbp - 0xe0], r13
    *(uint8_t*)0x7fff001fed57 = 0x84;
    *(uint8_t*)0x7fff001fed56 = 0x3e;
    *(uint8_t*)0x7fff001fed55 = 0x5;
    *(uint8_t*)0x7fff001fed54 = 0x99;
    *(uint8_t*)0x7fff001fed53 = 0x25;
    *(uint8_t*)0x7fff001fed52 = 0xcd;
    *(uint8_t*)0x7fff001fed51 = 0x80;
    *(uint64_t*)0x7fff001fed50 = v3885;

    // 0x141626106: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4144;

    // 0x141626117: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4169;

    // 0x141626142: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3515;

    // 0x141626177: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xcbb105064bad9c6e;

    // 0x14162618a: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4302;

    // 0x14162628c: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t194;
    *(uint8_t*)0x7fff001fee06 = t195;
    *(uint8_t*)0x7fff001fee05 = t196;
    *(uint8_t*)0x7fff001fee04 = t197;
    *(uint8_t*)0x7fff001fee03 = t198;
    *(uint8_t*)0x7fff001fee02 = t199;
    *(uint8_t*)0x7fff001fee01 = t200;
    *(uint64_t*)0x7fff001fee00 = v4400;

    // 0x1416262e0: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0x21;
    *(uint8_t*)0x7fff001fedc6 = 0x3a;
    *(uint8_t*)0x7fff001fedc5 = 0x19;
    *(uint8_t*)0x7fff001fedc4 = 0xc9;
    *(uint8_t*)0x7fff001fedc3 = 0x4;
    *(uint8_t*)0x7fff001fedc2 = 0xa0;
    *(uint8_t*)0x7fff001fedc1 = 0x7;
    *(uint64_t*)0x7fff001fedc0 = v4687;

    // 0x1416262e7: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4718;

    // 0x141626329: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4793;

    // 0x14162633d: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t201;
    *(uint8_t*)0x7fff001fee0e = t202;
    *(uint8_t*)0x7fff001fee0d = t203;
    *(uint8_t*)0x7fff001fee0c = t204;
    *(uint8_t*)0x7fff001fee0b = t205;
    *(uint8_t*)0x7fff001fee0a = t206;
    *(uint8_t*)0x7fff001fee09 = t207;
    *(uint64_t*)0x7fff001fee08 = v4831;

    // 0x14162634a: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4735;

    // 0x141626395: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4945;

    // 0x14162643c: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5136;

    // 0x14162644e: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t208;
    *(uint8_t*)0x7fff001fedb6 = t209;
    *(uint8_t*)0x7fff001fedb5 = t210;
    *(uint8_t*)0x7fff001fedb4 = t211;
    *(uint8_t*)0x7fff001fedb3 = t212;
    *(uint8_t*)0x7fff001fedb2 = t213;
    *(uint8_t*)0x7fff001fedb1 = t214;
    *(uint64_t*)0x7fff001fedb0 = v5160;

    // 0x141626456: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t215;
    *(uint8_t*)0x7fff001feda6 = t216;
    *(uint8_t*)0x7fff001feda5 = t217;
    *(uint8_t*)0x7fff001feda4 = t218;
    *(uint8_t*)0x7fff001feda3 = t219;
    *(uint8_t*)0x7fff001feda2 = t220;
    *(uint8_t*)0x7fff001feda1 = t221;
    *(uint64_t*)0x7fff001feda0 = v5173;

    // 0x141626464: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t222;
    *(uint8_t*)0x7fff001fed7e = t223;
    *(uint8_t*)0x7fff001fed7d = t224;
    *(uint8_t*)0x7fff001fed7c = t225;
    *(uint8_t*)0x7fff001fed7b = t226;
    *(uint8_t*)0x7fff001fed7a = t227;
    *(uint8_t*)0x7fff001fed79 = t228;
    *(uint64_t*)0x7fff001fed78 = v5186;

    // 0x141626472: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t229;
    *(uint8_t*)0x7fff001fed8e = t230;
    *(uint8_t*)0x7fff001fed8d = t231;
    *(uint8_t*)0x7fff001fed8c = t232;
    *(uint8_t*)0x7fff001fed8b = t233;
    *(uint8_t*)0x7fff001fed8a = t234;
    *(uint8_t*)0x7fff001fed89 = t235;
    *(uint64_t*)0x7fff001fed88 = v5199;

    // 0x141626480: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t236;
    *(uint8_t*)0x7fff001fee26 = t237;
    *(uint8_t*)0x7fff001fee25 = t238;
    *(uint8_t*)0x7fff001fee24 = t239;
    *(uint8_t*)0x7fff001fee23 = t240;
    *(uint8_t*)0x7fff001fee22 = t241;
    *(uint8_t*)0x7fff001fee21 = t242;
    *(uint64_t*)0x7fff001fee20 = v5212;

    // 0x14162648b: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0xf6;
    *(uint8_t*)0x7fff001fed86 = 0x20;
    *(uint8_t*)0x7fff001fed85 = 0x89;
    *(uint8_t*)0x7fff001fed84 = 0xc6;
    *(uint8_t*)0x7fff001fed83 = 0x31;
    *(uint8_t*)0x7fff001fed82 = 0xbc;
    *(uint8_t*)0x7fff001fed81 = 0xf3;
    *(uint64_t*)0x7fff001fed80 = v5225;

    // 0x1416264a4: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5242;

    // 0x1416264bb: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = t243;
    *(uint8_t*)0x7fff001fed96 = t244;
    *(uint8_t*)0x7fff001fed95 = t245;
    *(uint8_t*)0x7fff001fed94 = t246;
    *(uint8_t*)0x7fff001fed93 = t247;
    *(uint8_t*)0x7fff001fed92 = t248;
    *(uint8_t*)0x7fff001fed91 = t249;
    *(uint64_t*)0x7fff001fed90 = v5049;

    // 0x1416264e6: mov qword ptr [r15 + rcx], r11
    *(uint8_t*)0x7fff001ff00f = 0x84;
    *(uint8_t*)0x7fff001ff00e = 0x3e;
    *(uint8_t*)0x7fff001ff00d = 0x5;
    *(uint8_t*)0x7fff001ff00c = 0x99;
    *(uint8_t*)0x7fff001ff00b = 0x25;
    *(uint8_t*)0x7fff001ff00a = 0xcd;
    *(uint8_t*)0x7fff001ff009 = 0x80;
    *(uint64_t*)0x7fff001ff008 = v5314;

    // 0x141626503: cmp rax, rcx
    *(bytes<0>*)<sym> = t250;

    // 0x141626580: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x5d;
    *(uint8_t*)0x7fff001fee16 = 0xf8;
    *(uint8_t*)0x7fff001fee15 = 0x62;
    *(uint8_t*)0x7fff001fee14 = 0x67;
    *(uint8_t*)0x7fff001fee13 = 0x1f;
    *(uint8_t*)0x7fff001fee12 = 0xcd;
    *(uint8_t*)0x7fff001fee11 = 0x15;
    *(uint64_t*)0x7fff001fee10 = v5522;

    // 0x1416265ab: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0xb4;
    *(uint8_t*)0x7fff001fedee = 0xa;
    *(uint8_t*)0x7fff001feded = 0x7b;
    *(uint8_t*)0x7fff001fedec = 0xd1;
    *(uint8_t*)0x7fff001fedeb = 0xa0;
    *(uint8_t*)0x7fff001fedea = 0xbc;
    *(uint8_t*)0x7fff001fede9 = 0x7f;
    *(uint64_t*)0x7fff001fede8 = v5563;

    // 0x1416265d7: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5613;

    // 0x14162660e: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5656;

    // 0x14162662d: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5691;

    // 0x141626634: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x21;
    *(uint8_t*)0x7fff001fedfe = 0x3a;
    *(uint8_t*)0x7fff001fedfd = 0x19;
    *(uint8_t*)0x7fff001fedfc = 0xc9;
    *(uint8_t*)0x7fff001fedfb = 0x4;
    *(uint8_t*)0x7fff001fedfa = 0xae;
    *(uint8_t*)0x7fff001fedf9 = 0xee;
    *(uint64_t*)0x7fff001fedf8 = v5706;

    // 0x141626649: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5735;

    // 0x14162667e: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = 0x86;
    *(uint8_t*)0x7fff001fee1e = 0x86;
    *(uint8_t*)0x7fff001fee1d = 0x9a;
    *(uint8_t*)0x7fff001fee1c = 0xf;
    *(uint8_t*)0x7fff001fee1b = 0xd8;
    *(uint8_t*)0x7fff001fee1a = 0x26;
    *(uint8_t*)0x7fff001fee19 = 0x2d;
    *(uint64_t*)0x7fff001fee18 = v5545;

    // 0x1416266bd: mov qword ptr [rsi], r11
    *(uint8_t*)0x7fff001fee47 = 0x5d;
    *(uint8_t*)0x7fff001fee46 = 0xf8;
    *(uint8_t*)0x7fff001fee45 = 0x62;
    *(uint8_t*)0x7fff001fee44 = 0x67;
    *(uint8_t*)0x7fff001fee43 = 0x1f;
    *(uint8_t*)0x7fff001fee42 = 0xcd;
    *(uint8_t*)0x7fff001fee41 = 0x15;
    *(uint64_t*)0x7fff001fee40 = v5530;

    // 0x1416266c0: mov qword ptr [rsi + 8], rax
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v5894;

    // 0x14162670b: mov qword ptr [rsi + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x7f;
    *(uint8_t*)0x7fff001fee74 = 0xff;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x1f;
    *(uint8_t*)0x7fff001fee71 = 0xf0;
    *(uint64_t*)0x7fff001fee70 = v6008;

    // 0x14162676a: mov qword ptr [rsi + 0xa8], rbx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v6118;

    // 0x141626789: mov qword ptr [rsi + 0xf0], rbx
    *(uint8_t*)0x7fff001fef37 = 0x84;
    *(uint8_t*)0x7fff001fef36 = 0x3e;
    *(uint8_t*)0x7fff001fef35 = 0x5;
    *(uint8_t*)0x7fff001fef34 = 0x99;
    *(uint8_t*)0x7fff001fef33 = 0x25;
    *(uint8_t*)0x7fff001fef32 = 0xcd;
    *(uint8_t*)0x7fff001fef31 = 0x80;
    *(uint64_t*)0x7fff001fef30 = v6149;

    // 0x1416267a8: mov qword ptr [rsi + 0x100], rbx
    *(uint8_t*)0x7fff001fef47 = t251;
    *(uint8_t*)0x7fff001fef46 = t252;
    *(uint8_t*)0x7fff001fef45 = t253;
    *(uint8_t*)0x7fff001fef44 = t254;
    *(uint8_t*)0x7fff001fef43 = t255;
    *(uint8_t*)0x7fff001fef42 = t256;
    *(uint8_t*)0x7fff001fef41 = t257;
    *(uint64_t*)0x7fff001fef40 = v6184;

    // 0x1416267c3: mov qword ptr [rsi + 0x150], r11
    *(uint8_t*)0x7fff001fef97 = t258;
    *(uint8_t*)0x7fff001fef96 = t259;
    *(uint8_t*)0x7fff001fef95 = t260;
    *(uint8_t*)0x7fff001fef94 = t261;
    *(uint8_t*)0x7fff001fef93 = t262;
    *(uint8_t*)0x7fff001fef92 = t263;
    *(uint8_t*)0x7fff001fef91 = t264;
    *(uint64_t*)0x7fff001fef90 = v6217;

    // 0x1416267df: mov qword ptr [rsi + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t265;
    *(uint8_t*)0x7fff001fef9e = t266;
    *(uint8_t*)0x7fff001fef9d = t267;
    *(uint8_t*)0x7fff001fef9c = t268;
    *(uint8_t*)0x7fff001fef9b = t269;
    *(uint8_t*)0x7fff001fef9a = t270;
    *(uint8_t*)0x7fff001fef99 = t271;
    *(uint64_t*)0x7fff001fef98 = v6252;

    // 0x141626833: mov qword ptr [rsi + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6367;

    // 0x14162684c: mov qword ptr [rsi + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xde;
    *(uint8_t*)0x7fff001fefde = 0x42;
    *(uint8_t*)0x7fff001fefdd = 0x96;
    *(uint8_t*)0x7fff001fefdc = 0x54;
    *(uint8_t*)0x7fff001fefdb = 0x55;
    *(uint8_t*)0x7fff001fefda = 0xb8;
    *(uint8_t*)0x7fff001fefd9 = 0xfb;
    *(uint64_t*)0x7fff001fefd8 = v6396;

    // 0x1403adaf5: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xda;
    *(uint64_t*)0x7fff001fee38 = 0x1403adafa;

    // 0x1403adb02: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xdb;
    *(uint64_t*)0x7fff001feff8 = 0x1403adb06;

    // 0x843e059925cd9950: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = 0x7c;
```
