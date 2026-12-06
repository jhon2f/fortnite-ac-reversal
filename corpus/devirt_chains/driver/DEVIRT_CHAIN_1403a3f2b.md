# Devirtualized pseudocode — chain driver_1403a3f2b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a3f2b` |
| seed | `0xc3f663dd67acb4eb` |
| insns_emulated | `10000` |
| expected_insns | `746` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x515a08d09627eb3c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 722 |
| raw mem_writes | 19315 |
| stmts after lifting | 20037 |
| constant-only writes before fold | 19398 |
| constant-only writes after fold  | 19398 |
| byte-stores coalesced | 87 |
| stmts killed by DCE | 18810 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.53 |

## Final register state (meta.final_regs)

```
   rax = 0x515a08d09627a36c
   rcx = 0x14032b428
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x515a08d09627eb3e
```

## CSE common sub-expressions

```
    t1 = (v4035 ^ v4033)
    t2 = (v4037 * v4033)
    t3 = (v4048 >> 0x3c)
    t4 = (v4057 >> 0x20)
    t5 = (v4059 >> (zext<64>(extract<7:0>(v4050)) & 0x3f))
    t6 = (v4066 ^ v4044)
    t7 = (v4077 * v4033)
    t8 = (v4090 ^ v4088)
    t9 = (v4092 * v4088)
   t10 = (v4103 >> 0x3c)
   t11 = (v4112 >> 0x20)
   t12 = (v4114 >> (zext<64>(extract<7:0>(v4105)) & 0x3f))
   t13 = (v4121 ^ v4099)
   t14 = (v4128 * v4088)
   t15 = (v4135 ^ v4084)
   t16 = (v4146 ^ v4139)
   t17 = (v4170 ^ v4168)
   t18 = (v4172 * v4168)
   t19 = (v4183 >> 0x3c)
   t20 = (v4192 >> 0x20)
   t21 = (v4194 >> (zext<64>(extract<7:0>(v4185)) & 0x3f))
   t22 = (v4201 ^ v4179)
   t23 = (v4208 * v4168)
   t24 = (v4215 ^ v4084)
   t25 = (v4226 ^ v4219)
   t26 = (v4295 | v4228)
   t27 = concat(extract<63:8>(v4228), ((v4302 == 1) ? 0x1 : 0x0))
   t28 = (v4308 ^ v4306)
   t29 = (v4310 * v4306)
   t30 = (v4321 >> 0x3c)
   t31 = (v4330 >> 0x20)
   t32 = (v4332 >> (zext<64>(extract<7:0>(v4323)) & 0x3f))
   t33 = (v4339 ^ v4317)
   t34 = (v4346 * v4306)
   t35 = (v4353 ^ v4084)
   t36 = (v4371 ^ v4364)
   t37 = concat(0x0, ((v4385 == 1) ? 0x1 : 0x0))
   t38 = (v4031 ^ v4402)
   t39 = (v4404 * v4402)
   t40 = (v4415 >> 0x3c)
   t41 = (v4424 >> 0x20)
   t42 = (v4426 >> (zext<64>(extract<7:0>(v4417)) & 0x3f))
   t43 = (v4433 ^ v4411)
   t44 = (v4460 * v4402)
   t45 = (v4467 ^ v4084)
   t46 = (v4494 + v4486)
   t47 = (v4522 ^ v4520)
   t48 = (v4524 * v4520)
   t49 = (v4535 >> 0x3c)
   t50 = (v4544 >> 0x20)
   t51 = (v4546 >> (zext<64>(extract<7:0>(v4537)) & 0x3f))
   t52 = (v4562 ^ v4560)
   t53 = (v4564 * v4560)
   t54 = (v4575 >> 0x3c)
   t55 = (v4584 >> 0x20)
   t56 = (v4586 >> (zext<64>(extract<7:0>(v4577)) & 0x3f))
   t57 = (v4553 ^ v4531)
   t58 = (v4600 * v4520)
   t59 = (v4593 ^ v4571)
   t60 = (v4611 * v4560)
   t61 = (v4607 ^ v4618)
   t62 = (v4629 ^ v4622)
   t63 = (v4640 ^ v4638)
   t64 = (v4642 * v4638)
   t65 = (v4653 >> 0x3c)
   t66 = (v4662 >> 0x20)
   t67 = (v4664 >> (zext<64>(extract<7:0>(v4655)) & 0x3f))
   t68 = (v4671 ^ v4649)
   t69 = (v4678 * v4638)
   t70 = (v4685 ^ v4618)
   t71 = (v4696 ^ v4689)
   t72 = (v4698 | v4631)
   t73 = concat(extract<63:8>(v4631), ((v4759 == 1) ? 0x1 : 0x0))
   t74 = (v4765 ^ v4763)
   t75 = (v4767 * v4763)
   t76 = (v4778 >> 0x3c)
   t77 = (v4787 >> 0x20)
   t78 = (v4789 >> (zext<64>(extract<7:0>(v4780)) & 0x3f))
   t79 = concat(extract<63:8>(v4631), 0x0)
   t80 = (v4796 ^ v4774)
   t81 = (v4810 * v4763)
   t82 = (v4817 ^ v4618)
   t83 = concat(0x0, ((v4843 == 1) ? 0x1 : 0x0))
   t84 = (v4518 ^ v4849)
   t85 = (v4851 * v4849)
   t86 = (v4862 >> 0x3c)
   t87 = (v4871 >> 0x20)
   t88 = (v4873 >> (zext<64>(extract<7:0>(v4864)) & 0x3f))
   t89 = (v4880 ^ v4858)
   t90 = (v4909 * v4849)
   t91 = (v4916 ^ v4618)
   t92 = (v4971 ^ v4969)
   t93 = (v4973 * v4969)
   t94 = (v4984 >> 0x3c)
   t95 = (v4993 >> 0x20)
   t96 = (v4995 >> (zext<64>(extract<7:0>(v4986)) & 0x3f))
   t97 = (v5009 + v4948)
   t98 = (v5002 ^ v4980)
   t99 = (v5019 * v4969)
  t100 = (v5032 ^ v5030)
  t101 = (v5034 * v5030)
  t102 = (v5045 >> 0x3c)
  t103 = (v5054 >> 0x20)
  t104 = (v5056 >> (zext<64>(extract<7:0>(v5047)) & 0x3f))
  t105 = (v5063 ^ v5041)
  t106 = (v5070 * v5030)
  t107 = (v5077 ^ v5026)
  t108 = (v5090 ^ v5088)
  t109 = (v5092 * v5088)
  t110 = (v5103 >> 0x3c)
  t111 = (v5112 >> 0x20)
  t112 = (v5114 >> (zext<64>(extract<7:0>(v5105)) & 0x3f))
  t113 = (v5128 ^ v5081)
  t114 = (v5121 ^ v5099)
  t115 = (v5137 * v5088)
  t116 = (v5144 ^ v5026)
  t117 = (v5155 ^ v5148)
  t118 = (v5157 | v5130)
  t119 = (v5173 ^ v5171)
  t120 = (v5175 * v5171)
  t121 = (v5186 >> 0x3c)
  t122 = (v5195 >> 0x20)
  t123 = (v5197 >> (zext<64>(extract<7:0>(v5188)) & 0x3f))
  t124 = (v5204 ^ v5182)
  t125 = (v5211 * v5171)
  t126 = (v5218 ^ v5026)
  t127 = (v5229 ^ v5222)
  t128 = (v5231 | v5164)
  t129 = concat(0x0, ((v5302 == 1) ? 0x1 : 0x0))
  t130 = (v4967 ^ v5306)
  t131 = (v5308 * v5306)
  t132 = (v5319 >> 0x3c)
  t133 = (v5328 >> 0x20)
  t134 = (v5330 >> (zext<64>(extract<7:0>(v5321)) & 0x3f))
  t135 = (v5337 ^ v5315)
  t136 = (v5472 * v5306)
  t137 = (v5479 ^ v5026)
  t138 = (v5524 + v5516)
  t139 = (v5368 - v5605)
  t140 = (v5607 - v5598)
  t141 = (v5623 + v5615)
  t142 = (v5791 - v5784)
  t143 = (v5801 + v5793)
  t144 = (v5813 + v5855)
  t145 = (v5947 | v4228)
  t146 = (v5956 - v5958)
  t147 = (v5949 | v4148)
  t148 = concat(0x7fff001fee, ((v5982 == 0) ? 0x1 : 0x0))
  t149 = concat(0x7fff001fee, (((v5982 == 0) ? 0x1 : 0x0) | 0x1))
  t150 = concat(0x7fff001fee, ((((v5982 == 0) ? 0x1 : 0x0) | 0x1) & 0x59))
  t151 = zext<?>(v6058)
  t152 = (v6070 * v5960)
  t153 = (v6077 + v5958)
  t154 = (v6111 - v6104)
  t155 = (v6121 + v6113)
  t156 = (v6155 + v6149)
  t157 = (v6191 - v6184)
  t158 = (v6201 + v6193)
  t159 = (v6217 + v6211)
  t160 = (v6244 + v5483)
  t161 = extract<63:56>(v2048)
  t162 = extract<55:48>(v2048)
  t163 = extract<47:40>(v2048)
  t164 = extract<39:32>(v2048)
  t165 = extract<31:24>(v2048)
  t166 = extract<23:16>(v2048)
  t167 = extract<15:8>(v2048)
  t168 = extract<63:56>(v2050)
  t169 = extract<55:48>(v2050)
  t170 = extract<47:40>(v2050)
  t171 = extract<39:32>(v2050)
  t172 = extract<31:24>(v2050)
  t173 = extract<23:16>(v2050)
  t174 = extract<15:8>(v2050)
  t175 = extract<63:56>(v2054)
  t176 = extract<55:48>(v2054)
  t177 = extract<47:40>(v2054)
  t178 = extract<39:32>(v2054)
  t179 = extract<31:24>(v2054)
  t180 = extract<23:16>(v2054)
  t181 = extract<15:8>(v2054)
  t182 = extract<63:56>(v2058)
  t183 = extract<55:48>(v2058)
  t184 = extract<47:40>(v2058)
  t185 = extract<39:32>(v2058)
  t186 = extract<31:24>(v2058)
  t187 = extract<23:16>(v2058)
  t188 = extract<15:8>(v2058)
  t189 = extract<63:56>(v2056)
  t190 = extract<55:48>(v2056)
  t191 = extract<47:40>(v2056)
  t192 = extract<39:32>(v2056)
  t193 = extract<31:24>(v2056)
  t194 = extract<23:16>(v2056)
  t195 = extract<15:8>(v2056)
  t196 = extract<63:56>(v2051)
  t197 = extract<55:48>(v2051)
  t198 = extract<47:40>(v2051)
  t199 = extract<39:32>(v2051)
  t200 = extract<31:24>(v2051)
  t201 = extract<23:16>(v2051)
  t202 = extract<15:8>(v2051)
  t203 = extract<63:56>(v2053)
  t204 = extract<55:48>(v2053)
  t205 = extract<47:40>(v2053)
  t206 = extract<39:32>(v2053)
  t207 = extract<31:24>(v2053)
  t208 = extract<23:16>(v2053)
  t209 = extract<15:8>(v2053)
  t210 = extract<63:56>(v2055)
  t211 = extract<55:48>(v2055)
  t212 = extract<47:40>(v2055)
  t213 = extract<39:32>(v2055)
  t214 = extract<31:24>(v2055)
  t215 = extract<23:16>(v2055)
  t216 = extract<15:8>(v2055)
  t217 = extract<63:56>(v2057)
  t218 = extract<55:48>(v2057)
  t219 = extract<47:40>(v2057)
  t220 = extract<39:32>(v2057)
  t221 = extract<31:24>(v2057)
  t222 = extract<23:16>(v2057)
  t223 = extract<15:8>(v2057)
  t224 = extract<63:56>(v2403)
  t225 = extract<55:48>(v2403)
  t226 = extract<47:40>(v2403)
  t227 = extract<39:32>(v2403)
  t228 = extract<31:24>(v2403)
  t229 = extract<23:16>(v2403)
  t230 = extract<15:8>(v2403)
  t231 = extract<63:56>(v2059)
  t232 = extract<55:48>(v2059)
  t233 = extract<47:40>(v2059)
  t234 = extract<39:32>(v2059)
  t235 = extract<31:24>(v2059)
  t236 = extract<23:16>(v2059)
  t237 = extract<15:8>(v2059)
  t238 = extract<63:56>(v2049)
  t239 = extract<55:48>(v2049)
  t240 = extract<47:40>(v2049)
  t241 = extract<39:32>(v2049)
  t242 = extract<31:24>(v2049)
  t243 = extract<23:16>(v2049)
  t244 = extract<15:8>(v2049)
  t245 = extract<63:56>(v4148)
  t246 = extract<55:48>(v4148)
  t247 = extract<47:40>(v4148)
  t248 = extract<39:32>(v4148)
  t249 = extract<31:24>(v4148)
  t250 = extract<23:16>(v4148)
  t251 = extract<15:8>(v4148)
  t252 = extract<63:56>(v4228)
  t253 = extract<55:48>(v4228)
  t254 = extract<47:40>(v4228)
  t255 = extract<39:32>(v4228)
  t256 = extract<31:24>(v4228)
  t257 = extract<23:16>(v4228)
  t258 = extract<15:8>(v4228)
  t259 = extract<63:56>(v4380)
  t260 = extract<55:48>(v4380)
  t261 = extract<47:40>(v4380)
  t262 = extract<39:32>(v4380)
  t263 = extract<31:24>(v4380)
  t264 = extract<23:16>(v4380)
  t265 = extract<15:8>(v4380)
  t266 = (v4821 - v4828)
  t267 = extract<63:56>(v5370)
  t268 = extract<55:48>(v5370)
  t269 = extract<47:40>(v5370)
  t270 = extract<39:32>(v5370)
  t271 = extract<31:24>(v5370)
  t272 = extract<23:16>(v5370)
  t273 = extract<15:8>(v5370)
  t274 = extract<63:56>(v5396)
  t275 = extract<55:48>(v5396)
  t276 = extract<47:40>(v5396)
  t277 = extract<39:32>(v5396)
  t278 = extract<31:24>(v5396)
  t279 = extract<23:16>(v5396)
  t280 = extract<15:8>(v5396)
  t281 = extract<63:56>(v5409)
  t282 = extract<55:48>(v5409)
  t283 = extract<47:40>(v5409)
  t284 = extract<39:32>(v5409)
  t285 = extract<31:24>(v5409)
  t286 = extract<23:16>(v5409)
  t287 = extract<15:8>(v5409)
  t288 = extract<63:56>(v5422)
  t289 = extract<55:48>(v5422)
  t290 = extract<47:40>(v5422)
  t291 = extract<39:32>(v5422)
  t292 = extract<31:24>(v5422)
  t293 = extract<23:16>(v5422)
  t294 = extract<15:8>(v5422)
  t295 = extract<63:56>(v5859)
  t296 = extract<55:48>(v5859)
  t297 = extract<47:40>(v5859)
  t298 = extract<39:32>(v5859)
  t299 = extract<31:24>(v5859)
  t300 = extract<23:16>(v5859)
  t301 = extract<15:8>(v5859)
  t302 = ((((v5982 == 0) ? 0x1 : 0x0) | 0x1) & 0x59)
  t303 = zext<?>(v6057)
  t304 = extract<63:56>(v6081)
  t305 = extract<55:48>(v6081)
  t306 = extract<47:40>(v6081)
  t307 = extract<39:32>(v6081)
  t308 = extract<31:24>(v6081)
  t309 = extract<23:16>(v6081)
  t310 = extract<15:8>(v6081)
  t311 = extract<63:56>(v6163)
  t312 = extract<55:48>(v6163)
  t313 = extract<47:40>(v6163)
  t314 = extract<39:32>(v6163)
  t315 = extract<31:24>(v6163)
  t316 = extract<23:16>(v6163)
  t317 = extract<15:8>(v6163)
  t318 = extract<63:56>(v6225)
  t319 = extract<55:48>(v6225)
  t320 = extract<47:40>(v6225)
  t321 = extract<39:32>(v6225)
  t322 = extract<31:24>(v6225)
  t323 = extract<23:16>(v6225)
  t324 = extract<15:8>(v6225)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14243d939: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141eac744: mov rbp, rsp
    rbp = v2783;

    // 0x141eac74e: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x141eac756: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v2744;

    // 0x141eac7a9: mov rdx, rcx
    rdx = v2871;

    // 0x141eac7ed: sub r8, rdx
    r8 = v2943;

    // 0x141eac830: mov r8, r9
    r8 = v3020;

    // 0x141eac83a: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x141eac842: sub rcx, rdx
    rcx = v2871;

    // 0x141eac845: sub rcx, rsi
    rcx = v3045;

    // 0x141eac84c: add r10, rdx
    r10 = v3035;

    // 0x141eac84f: add r10, rsi
    r10 = v3065;

    // 0x141eac852: add r10, rcx
    r10 = v3073;

    // 0x141eac859: mov rsi, r9
    rsi = v3043;

    // 0x141eac86a: mov rax, rsi
    rax = v3102;

    // 0x141eac870: mov rcx, rax
    rcx = v3113;

    // 0x141eac8a2: add rax, rcx
    rax = v3118;

    // 0x141eac8b4: add rcx, rax
    rcx = v3198;

    // 0x141eac8b7: add rsi, rsi
    rsi = v3191;

    // 0x141eac8ba: mov r8, rcx
    r8 = v3200;

    // 0x141eac8bd: sub rcx, rsi
    rcx = v3200;

    // 0x141eac8c3: mov r10, rax
    r10 = v3173;

    // 0x141eac8e6: mov rdx, r8
    rdx = v3251;

    // 0x141eac914: mov r15, r10
    r15 = v3351;

    // 0x141eac917: mov rsi, r9
    rsi = v3043;

    // 0x141eac928: mov rax, rsi
    rax = v3362;

    // 0x141eac92e: mov rcx, rax
    rcx = v3373;

    // 0x141eac967: add rax, rcx
    rax = v3378;

    // 0x141eac976: lea rcx, [rax + r8]
    rcx = v3460;

    // 0x141eac97d: add r8, r8
    r8 = v3464;

    // 0x141eac980: mov rsi, rcx
    rsi = v3462;

    // 0x141eac983: sub rcx, r8
    rcx = v3462;

    // 0x141eac989: mov r13, r12
    r13 = v2673;

    // 0x141eac98c: mov r9, rax
    r9 = v3444;

    // 0x141eac9a0: mov r8, rax
    r8 = v3444;

    // 0x141eac9d7: mov r12, r9
    r12 = v3616;

    // 0x141eac9e8: mov r8, rax
    r8 = v3625;

    // 0x141eac9f2: mov rcx, r8
    rcx = v3638;

    // 0x141eac9f9: mov rdx, r8
    rdx = v3638;

    // 0x141eaca0d: mov r10, rax
    r10 = v3625;

    // 0x141eaca17: mov rcx, r10
    rcx = v3678;

    // 0x141eaca1e: mov r11, r10
    r11 = v3678;

    // 0x141eaca50: mov r9, rax
    r9 = v3625;

    // 0x141eaca5a: mov rcx, r9
    rcx = v3757;

    // 0x141eaca61: mov r10, r9
    r10 = v3757;

    // 0x141eaca8c: mov r10, rax
    r10 = v3625;

    // 0x141eaca96: mov rcx, r10
    rcx = v3824;

    // 0x141eaca9d: mov r11, r10
    r11 = v3824;

    // 0x141eacad3: add r12, r15
    r12 = v3358;

    // 0x141eacaf7: mov rcx, rax
    rcx = v3958;

    // 0x141eacafe: mov r10, rax
    r10 = v3958;

    // 0x141eacb26: mov rdx, qword ptr [r13 + 0x120]
    rdx = v2057;

    // 0x141eacb37: mov r10, rdx
    r10 = v4031;

    // 0x141eacb3a: xor r10, r9
    r10 = t1;

    // 0x141eacb3d: imul r10, r9
    r10 = t2;

    // 0x141eacb41: mov rcx, r10
    rcx = v4044;

    // 0x141eacb44: shr rcx, 0x3c
    rcx = t3;

    // 0x141eacb48: mov rsi, r10
    rsi = v4044;

    // 0x141eacb4b: shr rsi, 0x20
    rsi = t4;

    // 0x141eacb4f: shr rsi, cl
    rsi = t5;

    // 0x141eacb56: xor rsi, r10
    rsi = t6;

    // 0x141eacb59: imul rsi, r9
    rsi = t7;

    // 0x141eacb67: mov r9, rdx
    r9 = v4031;

    // 0x141eacb6a: xor r9, r8
    r9 = t8;

    // 0x141eacb6d: imul r9, r8
    r9 = t9;

    // 0x141eacb71: mov rcx, r9
    rcx = v4099;

    // 0x141eacb74: shr rcx, 0x3c
    rcx = t10;

    // 0x141eacb78: mov r10, r9
    r10 = v4099;

    // 0x141eacb7b: shr r10, 0x20
    r10 = t11;

    // 0x141eacb7f: shr r10, cl
    r10 = t12;

    // 0x141eacb82: xor r10, r9
    r10 = t13;

    // 0x141eacb85: imul r10, r8
    r10 = t14;

    // 0x141eacb89: xor r10, rsi
    r10 = t15;

    // 0x141eacb96: xor rcx, r10
    rcx = t16;

    // 0x141eacb99: mov r11, rcx
    r11 = v4148;

    // 0x141eacbad: mov r9, rdx
    r9 = v4031;

    // 0x141eacbb0: xor r9, r8
    r9 = t17;

    // 0x141eacbb3: imul r9, r8
    r9 = t18;

    // 0x141eacbb7: mov rcx, r9
    rcx = v4179;

    // 0x141eacbba: shr rcx, 0x3c
    rcx = t19;

    // 0x141eacbbe: mov r10, r9
    r10 = v4179;

    // 0x141eacbc1: shr r10, 0x20
    r10 = t20;

    // 0x141eacbc5: shr r10, cl
    r10 = t21;

    // 0x141eacbc8: xor r10, r9
    r10 = t22;

    // 0x141eacbcb: imul r10, r8
    r10 = t23;

    // 0x141eacbcf: xor r10, rsi
    r10 = t24;

    // 0x141eacbdc: xor r8, r10
    r8 = t25;

    // 0x141eacbf2: mov r15, r14
    r15 = v2807;

    // 0x141eacc08: sub r9, rax
    r9 = v4281;

    // 0x141eacc0f: mov rcx, r11
    rcx = v4155;

    // 0x141eacc12: or rcx, r8
    rcx = t26;

    // 0x141eacc15: sete r8b
    r8 = t27;

    // 0x141eacc23: mov r11, rdx
    r11 = v4031;

    // 0x141eacc26: xor r11, r10
    r11 = t28;

    // 0x141eacc29: imul r11, r10
    r11 = t29;

    // 0x141eacc2d: mov rcx, r11
    rcx = v4317;

    // 0x141eacc30: shr rcx, 0x3c
    rcx = t30;

    // 0x141eacc34: mov r14, r11
    r14 = v4317;

    // 0x141eacc37: shr r14, 0x20
    r14 = t31;

    // 0x141eacc3b: shr r14, cl
    r14 = t32;

    // 0x141eacc3e: xor r14, r11
    r14 = t33;

    // 0x141eacc41: imul r14, r10
    r14 = t34;

    // 0x141eacc48: xor r14, rsi
    r14 = t35;

    // 0x141eacc58: xor rcx, r14
    rcx = t36;

    // 0x141eacc62: sete r8b
    r8 = t37;

    // 0x141eacc66: mov r10, r8
    r10 = v4398;

    // 0x141eacc73: xor rdx, r8
    rdx = t38;

    // 0x141eacc76: imul rdx, r8
    rdx = t39;

    // 0x141eacc7a: mov rcx, rdx
    rcx = v4411;

    // 0x141eacc7d: shr rcx, 0x3c
    rcx = t40;

    // 0x141eacc81: mov r11, rdx
    r11 = v4411;

    // 0x141eacc84: shr r11, 0x20
    r11 = t41;

    // 0x141eacc88: shr r11, cl
    r11 = t42;

    // 0x141eacc96: xor r11, rdx
    r11 = t43;

    // 0x141eacc99: imul r11, r8
    r11 = t44;

    // 0x141eacc9d: xor r11, rsi
    r11 = t45;

    // 0x141eacca0: add r9, rax
    r9 = v4073;

    // 0x141eacca3: sub r11, r9
    r11 = v4471;

    // 0x141eaccb0: add rax, r11
    rax = t46;

    // 0x141eaccb7: add rax, r9
    rax = v4478;

    // 0x141eaccba: mov r10, rax
    r10 = v4508;

    // 0x141eaccbd: mov rax, qword ptr [r13 + 0x158]
    rax = v2059;

    // 0x141eaccce: mov r8, rax
    r8 = v4518;

    // 0x141eaccd1: xor r8, rdi
    r8 = t47;

    // 0x141eaccd4: imul r8, rdi
    r8 = t48;

    // 0x141eaccd8: mov rcx, r8
    rcx = v4531;

    // 0x141eaccdb: shr rcx, 0x3c
    rcx = t49;

    // 0x141eaccdf: mov rsi, r8
    rsi = v4531;

    // 0x141eacce2: shr rsi, 0x20
    rsi = t50;

    // 0x141eacce6: shr rsi, cl
    rsi = t51;

    // 0x141eaccf3: mov r11, rax
    r11 = v4518;

    // 0x141eaccf6: xor r11, r9
    r11 = t52;

    // 0x141eaccf9: imul r11, r9
    r11 = t53;

    // 0x141eaccfd: mov rcx, r11
    rcx = v4571;

    // 0x141eacd00: shr rcx, 0x3c
    rcx = t54;

    // 0x141eacd04: mov rdx, r11
    rdx = v4571;

    // 0x141eacd07: shr rdx, 0x20
    rdx = t55;

    // 0x141eacd0b: shr rdx, cl
    rdx = t56;

    // 0x141eacd0e: xor rsi, r8
    rsi = t57;

    // 0x141eacd11: imul rsi, rdi
    rsi = t58;

    // 0x141eacd15: xor rdx, r11
    rdx = t59;

    // 0x141eacd18: imul rdx, r9
    rdx = t60;

    // 0x141eacd1c: xor rsi, rdx
    rsi = t61;

    // 0x141eacd29: xor rdi, rsi
    rdi = t62;

    // 0x141eacd36: mov r8, rax
    r8 = v4518;

    // 0x141eacd39: xor r8, rsi
    r8 = t63;

    // 0x141eacd3c: imul r8, rsi
    r8 = t64;

    // 0x141eacd40: mov rcx, r8
    rcx = v4649;

    // 0x141eacd43: shr rcx, 0x3c
    rcx = t65;

    // 0x141eacd47: mov r9, r8
    r9 = v4649;

    // 0x141eacd4a: shr r9, 0x20
    r9 = t66;

    // 0x141eacd4e: shr r9, cl
    r9 = t67;

    // 0x141eacd51: xor r9, r8
    r9 = t68;

    // 0x141eacd54: imul r9, rsi
    r9 = t69;

    // 0x141eacd58: xor r9, rdx
    r9 = t70;

    // 0x141eacd65: xor rcx, r9
    rcx = t71;

    // 0x141eacd7c: sub r8, r10
    r8 = v4725;

    // 0x141eacd8b: mov r11, r8
    r11 = v4748;

    // 0x141eacd8e: or rcx, rdi
    rcx = t72;

    // 0x141eacd91: sete dil
    rdi = t73;

    // 0x141eacd9f: mov r8, rax
    r8 = v4518;

    // 0x141eacda2: xor r8, rsi
    r8 = t74;

    // 0x141eacda5: imul r8, rsi
    r8 = t75;

    // 0x141eacda9: mov rcx, r8
    rcx = v4774;

    // 0x141eacdac: shr rcx, 0x3c
    rcx = t76;

    // 0x141eacdb0: mov r9, r8
    r9 = v4774;

    // 0x141eacdb3: shr r9, 0x20
    r9 = t77;

    // 0x141eacdb7: shr r9, cl
    r9 = t78;

    // 0x141eacdba: and dil, bl
    rdi = t79;

    // 0x141eacdbd: xor r9, r8
    r9 = t80;

    // 0x141eacdc0: imul r9, rsi
    r9 = t81;

    // 0x141eacdc4: xor r9, rdx
    r9 = t82;

    // 0x141eacdd6: sete sil
    rsi = t83;

    // 0x141eacdda: mov r9, rsi
    r9 = v4845;

    // 0x141eacde7: xor rax, r8
    rax = t84;

    // 0x141eacdea: imul rax, r8
    rax = t85;

    // 0x141eacdee: mov rcx, rax
    rcx = v4858;

    // 0x141eacdf1: shr rcx, 0x3c
    rcx = t86;

    // 0x141eacdf5: mov rsi, rax
    rsi = v4858;

    // 0x141eacdf8: shr rsi, 0x20
    rsi = t87;

    // 0x141eacdfc: shr rsi, cl
    rsi = t88;

    // 0x141eace06: mov rdi, r9
    rdi = v4889;

    // 0x141eace0d: xor rsi, rax
    rsi = t89;

    // 0x141eace10: imul rsi, r8
    rsi = t90;

    // 0x141eace14: xor rsi, rdx
    rsi = t91;

    // 0x141eace17: sub rsi, r10
    rsi = v4920;

    // 0x141eace1a: mov r14, r10
    r14 = v4516;

    // 0x141eace21: sub rsi, r11
    rsi = v4927;

    // 0x141eace28: mov r9, qword ptr [r13 + 0x50]
    r9 = v2054;

    // 0x141eace36: mov r8, r9
    r8 = v4967;

    // 0x141eace39: xor r8, rax
    r8 = t92;

    // 0x141eace3c: imul r8, rax
    r8 = t93;

    // 0x141eace40: mov rcx, r8
    rcx = v4980;

    // 0x141eace43: shr rcx, 0x3c
    rcx = t94;

    // 0x141eace47: mov rdx, r8
    rdx = v4980;

    // 0x141eace4a: shr rdx, 0x20
    rdx = t95;

    // 0x141eace4e: shr rdx, cl
    rdx = t96;

    // 0x141eace5b: add r10, rsi
    r10 = t97;

    // 0x141eace5e: xor rdx, r8
    rdx = t98;

    // 0x141eace61: imul rdx, rax
    rdx = t99;

    // 0x141eace6f: mov r8, r9
    r8 = v4967;

    // 0x141eace72: xor r8, rsi
    r8 = t100;

    // 0x141eace75: imul r8, rsi
    r8 = t101;

    // 0x141eace79: mov rcx, r8
    rcx = v5041;

    // 0x141eace7c: shr rcx, 0x3c
    rcx = t102;

    // 0x141eace80: mov rax, r8
    rax = v5041;

    // 0x141eace83: shr rax, 0x20
    rax = t103;

    // 0x141eace87: shr rax, cl
    rax = t104;

    // 0x141eace8a: xor rax, r8
    rax = t105;

    // 0x141eace8d: imul rax, rsi
    rax = t106;

    // 0x141eace91: xor rax, rdx
    rax = t107;

    // 0x141eace9e: mov r8, r9
    r8 = v4967;

    // 0x141eacea1: xor r8, rsi
    r8 = t108;

    // 0x141eacea4: imul r8, rsi
    r8 = t109;

    // 0x141eacea8: mov rcx, r8
    rcx = v5099;

    // 0x141eaceab: shr rcx, 0x3c
    rcx = t110;

    // 0x141eaceaf: mov rbx, r8
    rbx = v5099;

    // 0x141eaceb2: shr rbx, 0x20
    rbx = t111;

    // 0x141eaceb6: shr rbx, cl
    rbx = t112;

    // 0x141eacec3: xor rcx, rax
    rcx = t113;

    // 0x141eacec6: xor rbx, r8
    rbx = t114;

    // 0x141eacec9: imul rbx, rsi
    rbx = t115;

    // 0x141eacecd: xor rbx, rdx
    rbx = t116;

    // 0x141eaceda: xor r8, rbx
    r8 = t117;

    // 0x141eacedd: or r8, rcx
    r8 = t118;

    // 0x141eaceea: mov rsi, r9
    rsi = v4967;

    // 0x141eaceed: xor rsi, rax
    rsi = t119;

    // 0x141eacef0: imul rsi, rax
    rsi = t120;

    // 0x141eacef4: mov rcx, rsi
    rcx = v5182;

    // 0x141eacef7: shr rcx, 0x3c
    rcx = t121;

    // 0x141eacefb: mov rbx, rsi
    rbx = v5182;

    // 0x141eacefe: shr rbx, 0x20
    rbx = t122;

    // 0x141eacf02: shr rbx, cl
    rbx = t123;

    // 0x141eacf05: xor rbx, rsi
    rbx = t124;

    // 0x141eacf08: imul rbx, rax
    rbx = t125;

    // 0x141eacf0c: xor rbx, rdx
    rbx = t126;

    // 0x141eacf19: xor rcx, rbx
    rcx = t127;

    // 0x141eacf20: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3020;

    // 0x141eacf2d: add rax, r14
    rax = v4935;

    // 0x141eacf3a: sub rsi, rax
    rsi = v5263;

    // 0x141eacf4c: or rcx, r8
    rcx = t128;

    // 0x141eacf4f: sete r14b
    r14 = t129;

    // 0x141eacf5d: xor r9, r11
    r9 = t130;

    // 0x141eacf60: imul r9, r11
    r9 = t131;

    // 0x141eacf64: mov rcx, r9
    rcx = v5315;

    // 0x141eacf67: shr rcx, 0x3c
    rcx = t132;

    // 0x141eacf6b: mov r12, r9
    r12 = v5315;

    // 0x141eacf6e: shr r12, 0x20
    r12 = t133;

    // 0x141eacf72: shr r12, cl
    r12 = t134;

    // 0x141eacf79: mov r8, qword ptr [r13]
    r8 = v2710;

    // 0x141eacf84: mov rcx, qword ptr [r13 + 8]
    rcx = v2048;

    // 0x141eacf88: mov rbx, qword ptr [r13 + 0x30]
    rbx = v2050;

    // 0x141eacf90: mov rbx, qword ptr [r13 + 0xc0]
    rbx = v2390;

    // 0x141eacf9b: mov rbx, qword ptr [r13 + 0x100]
    rbx = v2055;

    // 0x141eacfa6: mov rbx, qword ptr [r13 + 0x150]
    rbx = v2403;

    // 0x141eacfb1: mov rbx, qword ptr [r13 + 0x170]
    rbx = v2049;

    // 0x141eacfbf: mov rbx, qword ptr [r13 + 0x198]
    rbx = v2729;

    // 0x141eacfd4: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3081;

    // 0x141eacfd8: mov r15, qword ptr [rbp - 0xa0]
    r15 = v3914;

    // 0x141eacfe7: xor r12, r9
    r12 = t135;

    // 0x141eacfea: imul r12, r11
    r12 = t136;

    // 0x141eacfee: xor r12, rdx
    r12 = t137;

    // 0x141eacff1: mov rdx, r12
    rdx = v5483;

    // 0x141eacff4: sub rdx, qword ptr [rbp - 0x50]
    rdx = v5490;

    // 0x141eacff8: sub rdx, qword ptr [rbp - 0x58]
    rdx = v5492;

    // 0x141eacffc: sub rdx, r10
    rdx = v5500;

    // 0x141eacfff: sub rdx, rsi
    rdx = v5508;

    // 0x141ead00c: add rdi, rdx
    rdi = t138;

    // 0x141ead00f: add rax, r8
    rax = v5355;

    // 0x141ead012: add rax, rsi
    rax = v5534;

    // 0x141ead02a: add rdx, rdi
    rdx = v5552;

    // 0x141ead03b: mov r8, qword ptr [rbp - 0x28]
    r8 = v4261;

    // 0x141ead042: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5383;

    // 0x141ead046: sub rcx, rsi
    rcx = t139;

    // 0x141ead049: sub rcx, rax
    rcx = t140;

    // 0x141ead056: add r9, rcx
    r9 = t141;

    // 0x141ead059: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4442;

    // 0x141ead05d: or rdx, qword ptr [rbp - 0x98]
    rdx = v4263;

    // 0x141ead064: mov rcx, rdx
    rcx = v5635;

    // 0x141ead067: mov r13, rdx
    r13 = v5635;

    // 0x141ead082: sub rdx, rcx
    rdx = v5670;

    // 0x141ead092: sub r9, rcx
    r9 = v5625;

    // 0x141ead098: add rax, rcx
    rax = v5704;

    // 0x141ead0a0: sub r9, rdi
    r9 = v5696;

    // 0x141ead0a3: add rax, rdi
    rax = v5712;

    // 0x141ead0b3: mov rdx, r14
    rdx = v5465;

    // 0x141ead0b6: or rdx, qword ptr [rbp - 0x40]
    rdx = v5273;

    // 0x141ead0ba: mov rax, rdx
    rax = v5752;

    // 0x141ead0bd: mov r14, qword ptr [rbp - 0x30]
    r14 = v4889;

    // 0x141ead0c1: or rax, r14
    rax = v5761;

    // 0x141ead0c8: add rdi, r9
    rdi = v5742;

    // 0x141ead0d8: mov rsi, qword ptr [rbp - 0x60]
    rsi = v5370;

    // 0x141ead0dc: sub rsi, rcx
    rsi = t142;

    // 0x141ead0e9: add r11, rsi
    r11 = t143;

    // 0x141ead104: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v2902;

    // 0x141ead10b: or rbx, r8
    rbx = v5832;

    // 0x141ead10e: or rbx, r14
    rbx = v5834;

    // 0x141ead111: or rbx, rdx
    rbx = v5841;

    // 0x141ead114: imul r11, rbx
    r11 = v5803;

    // 0x141ead118: add r10, r11
    r10 = t144;

    // 0x141ead11b: mov r14, qword ptr [rbp - 0xd0]
    r14 = v3043;

    // 0x141ead122: mov r15, qword ptr [rbp - 0xc0]
    r15 = v3358;

    // 0x141ead12c: mov r11, r14
    r11 = v5871;

    // 0x141ead133: add r15, r11
    r15 = v5869;

    // 0x141ead136: mov r13, r15
    r13 = v5885;

    // 0x141ead139: mov r15, qword ptr [rbp - 0xc8]
    r15 = v3891;

    // 0x141ead140: sub r15, r11
    r15 = v5895;

    // 0x141ead143: sub r14, r11
    r14 = v5871;

    // 0x141ead146: mov r9, qword ptr [rbp - 0x48]
    r9 = v4735;

    // 0x141ead14e: add r13, r15
    r13 = v5893;

    // 0x141ead151: sub r14, r15
    r14 = v5905;

    // 0x141ead158: add r14, r13
    r14 = v5919;

    // 0x141ead15b: mov rax, qword ptr [rbp - 0xa8]
    rax = v4380;

    // 0x141ead162: or rax, qword ptr [rbp - 0xb0]
    rax = t145;

    // 0x141ead169: mov r13, qword ptr [rbp - 0x70]
    r13 = v5396;

    // 0x141ead16d: mov rsi, qword ptr [rbp - 0x68]
    rsi = v5435;

    // 0x141ead171: sub r13, rsi
    r13 = t146;

    // 0x141ead17b: or rax, qword ptr [rbp - 0xb8]
    rax = t147;

    // 0x141ead182: mov rax, qword ptr [rbp - 0x78]
    rax = v3496;

    // 0x141ead186: mov r15, qword ptr [rbp - 0x18]
    r15 = v5575;

    // 0x141ead19c: mov r10, rax
    r10 = v5984;

    // 0x141ead19f: setne al
    rax = t148;

    // 0x141ead1a2: or al, r11b
    rax = t149;

    // 0x141ead1a5: and al, cl
    rax = t150;

    // 0x141ead1a7: or rdx, r9
    rdx = v5913;

    // 0x141ead1aa: movzx eax, al
    rax = t151;

    // 0x141ead1ad: mov r11, qword ptr [rbp - 0x30]
    r11 = v4889;

    // 0x141ead1b1: or rax, r11
    rax = v6059;

    // 0x141ead1b4: or rax, rdx
    rax = v6063;

    // 0x141ead1b7: imul rax, r13
    rax = t152;

    // 0x141ead1bb: add rax, rsi
    rax = t153;

    // 0x141ead1cf: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4261;

    // 0x141ead1d6: mov rcx, qword ptr [rbp - 0x80]
    rcx = v5409;

    // 0x141ead1da: sub rcx, rax
    rcx = t154;

    // 0x141ead1e7: add rdx, rcx
    rdx = t155;

    // 0x141ead1ea: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v2990;

    // 0x141ead1f1: or rdi, r8
    rdi = v6131;

    // 0x141ead1f4: mov r8, qword ptr [rbp - 0x10]
    r8 = v5465;

    // 0x141ead1f8: or rdi, r8
    rdi = v6133;

    // 0x141ead1fb: imul rdi, rdx
    rdi = v6123;

    // 0x141ead20c: add rcx, rdi
    rcx = t156;

    // 0x141ead223: mov rdx, qword ptr [rbp - 0x90]
    rdx = v5422;

    // 0x141ead22a: sub rdx, rax
    rdx = t157;

    // 0x141ead237: add rcx, rdx
    rcx = t158;

    // 0x141ead23a: imul rcx, rbx
    rcx = v6203;

    // 0x141ead24b: add rdx, rcx
    rdx = t159;

    // 0x141ead25f: add rax, r12
    rax = t160;

    // 0x141ead277: mov rsi, r8
    rsi = v6140;

    // 0x141ead27a: add rcx, rax
    rcx = v6256;

    // 0x141ead28e: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5635;

    // 0x141ead2b5: add rcx, r8
    rcx = v6311;

    // 0x141ead2bc: sub r8, rcx
    r8 = v6307;

    // 0x141ead2c9: add rdx, r8
    rdx = v6333;

    // 0x141ead2d0: sub r8, rdx
    r8 = v6325;

    // 0x141ead2dd: add rdi, r8
    rdi = v6355;

    // 0x141ead2e5: sub r8, rdi
    r8 = v6347;

    // 0x141ead2e8: mov r9, r8
    r9 = v6369;

    // 0x141ead2f5: add r8, r9
    r8 = v6379;

    // 0x141ead2fc: add rax, qword ptr [rbp - 0x38]
    rax = v5383;

    // 0x141ead300: add rax, rcx
    rax = v6393;

    // 0x141ead303: add rax, rdx
    rax = v6401;

    // 0x141ead306: add rax, rdi
    rax = v6409;

    // 0x141ead309: add rax, r8
    rax = v6417;

    // 0x141ead31c: mov r12, r10
    r12 = v6032;

    // 0x141ead326: pop rbp
    rbp = v2057;

    // 0x1403da74f: mov rsp, r12
    rsp = v6451;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5774;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5859;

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
    rax = v5939;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6081;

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
    rbx = v6163;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6225;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403da75f: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t161;
    *(uint8_t*)0x7fff001fee4e = t162;
    *(uint8_t*)0x7fff001fee4d = t163;
    *(uint8_t*)0x7fff001fee4c = t164;
    *(uint8_t*)0x7fff001fee4b = t165;
    *(uint8_t*)0x7fff001fee4a = t166;
    *(uint8_t*)0x7fff001fee49 = t167;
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
    *(uint8_t*)0x7fff001fee77 = t168;
    *(uint8_t*)0x7fff001fee76 = t169;
    *(uint8_t*)0x7fff001fee75 = t170;
    *(uint8_t*)0x7fff001fee74 = t171;
    *(uint8_t*)0x7fff001fee73 = t172;
    *(uint8_t*)0x7fff001fee72 = t173;
    *(uint8_t*)0x7fff001fee71 = t174;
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
    *(uint8_t*)0x7fff001fee97 = t175;
    *(uint8_t*)0x7fff001fee96 = t176;
    *(uint8_t*)0x7fff001fee95 = t177;
    *(uint8_t*)0x7fff001fee94 = t178;
    *(uint8_t*)0x7fff001fee93 = t179;
    *(uint8_t*)0x7fff001fee92 = t180;
    *(uint8_t*)0x7fff001fee91 = t181;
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
    *(uint8_t*)0x7fff001feecf = t182;
    *(uint8_t*)0x7fff001feece = t183;
    *(uint8_t*)0x7fff001feecd = t184;
    *(uint8_t*)0x7fff001feecc = t185;
    *(uint8_t*)0x7fff001feecb = t186;
    *(uint8_t*)0x7fff001feeca = t187;
    *(uint8_t*)0x7fff001feec9 = t188;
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
    *(uint8_t*)0x7fff001fee27 = t189;
    *(uint8_t*)0x7fff001fee26 = t190;
    *(uint8_t*)0x7fff001fee25 = t191;
    *(uint8_t*)0x7fff001fee24 = t192;
    *(uint8_t*)0x7fff001fee23 = t193;
    *(uint8_t*)0x7fff001fee22 = t194;
    *(uint8_t*)0x7fff001fee21 = t195;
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
    *(uint8_t*)0x7fff001fef2f = t196;
    *(uint8_t*)0x7fff001fef2e = t197;
    *(uint8_t*)0x7fff001fef2d = t198;
    *(uint8_t*)0x7fff001fef2c = t199;
    *(uint8_t*)0x7fff001fef2b = t200;
    *(uint8_t*)0x7fff001fef2a = t201;
    *(uint8_t*)0x7fff001fef29 = t202;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t203;
    *(uint8_t*)0x7fff001fef3e = t204;
    *(uint8_t*)0x7fff001fef3d = t205;
    *(uint8_t*)0x7fff001fef3c = t206;
    *(uint8_t*)0x7fff001fef3b = t207;
    *(uint8_t*)0x7fff001fef3a = t208;
    *(uint8_t*)0x7fff001fef39 = t209;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t210;
    *(uint8_t*)0x7fff001fef46 = t211;
    *(uint8_t*)0x7fff001fef45 = t212;
    *(uint8_t*)0x7fff001fef44 = t213;
    *(uint8_t*)0x7fff001fef43 = t214;
    *(uint8_t*)0x7fff001fef42 = t215;
    *(uint8_t*)0x7fff001fef41 = t216;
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
    *(uint8_t*)0x7fff001fef67 = t217;
    *(uint8_t*)0x7fff001fef66 = t218;
    *(uint8_t*)0x7fff001fef65 = t219;
    *(uint8_t*)0x7fff001fef64 = t220;
    *(uint8_t*)0x7fff001fef63 = t221;
    *(uint8_t*)0x7fff001fef62 = t222;
    *(uint8_t*)0x7fff001fef61 = t223;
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
    *(uint8_t*)0x7fff001fef97 = t224;
    *(uint8_t*)0x7fff001fef96 = t225;
    *(uint8_t*)0x7fff001fef95 = t226;
    *(uint8_t*)0x7fff001fef94 = t227;
    *(uint8_t*)0x7fff001fef93 = t228;
    *(uint8_t*)0x7fff001fef92 = t229;
    *(uint8_t*)0x7fff001fef91 = t230;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t231;
    *(uint8_t*)0x7fff001fef9e = t232;
    *(uint8_t*)0x7fff001fef9d = t233;
    *(uint8_t*)0x7fff001fef9c = t234;
    *(uint8_t*)0x7fff001fef9b = t235;
    *(uint8_t*)0x7fff001fef9a = t236;
    *(uint8_t*)0x7fff001fef99 = t237;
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
    *(uint8_t*)0x7fff001fefb7 = t238;
    *(uint8_t*)0x7fff001fefb6 = t239;
    *(uint8_t*)0x7fff001fefb5 = t240;
    *(uint8_t*)0x7fff001fefb4 = t241;
    *(uint8_t*)0x7fff001fefb3 = t242;
    *(uint8_t*)0x7fff001fefb2 = t243;
    *(uint8_t*)0x7fff001fefb1 = t244;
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

    // 0x1403a3f42: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14243d94a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14243d958: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14243d96d: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x3e;
    *(uint8_t*)0x7fff001fefe6 = 0xea;
    *(uint8_t*)0x7fff001fefe5 = 0xdc;
    *(uint8_t*)0x7fff001fefe4 = 0x9c;
    *(uint8_t*)0x7fff001fefe3 = 0xf9;
    *(uint8_t*)0x7fff001fefe2 = 0xa3;
    *(uint8_t*)0x7fff001fefe1 = 0xab;
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x141eac743: push rbp
    *(uint8_t*)0x7fff001fee37 = t217;
    *(uint8_t*)0x7fff001fee36 = t218;
    *(uint8_t*)0x7fff001fee35 = t219;
    *(uint8_t*)0x7fff001fee34 = t220;
    *(uint8_t*)0x7fff001fee33 = t221;
    *(uint8_t*)0x7fff001fee32 = t222;
    *(uint8_t*)0x7fff001fee31 = t223;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141eac775: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xd26683240f88e66d;

    // 0x141eac778: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x141eac788: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xd26683240f88e66e;

    // 0x141eac7bd: cmp r14, rsi
    *(bytes<0>*)<sym> = 0xa92ba36f013a97b7;

    // 0x141eac7c4: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v2902;

    // 0x141eac7d7: cmp r14, rsi
    *(bytes<0>*)<sym> = 0xa92ba36f013a97b8;

    // 0x141eac80e: cmp r14, r8
    *(bytes<0>*)<sym> = 0x7b41c4ab3b64c2ed;

    // 0x141eac815: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v2990;

    // 0x141eac829: cmp r14, r8
    *(bytes<0>*)<sym> = 0x7b41c4ab3b64c2ee;

    // 0x141eac833: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v3020;

    // 0x141eac855: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v3081;

    // 0x141eac8ef: cmp rcx, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x141eac8f8: cmp rdx, 0x2589e8db
    *(bytes<0>*)<sym> = 0x0;

    // 0x141eac943: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3043;

    // 0x141eac9b7: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141eac9bf: cmp rsi, r8
    *(bytes<0>*)<sym> = v3525;

    // 0x141eacabe: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = 0x51;
    *(uint8_t*)0x7fff001fed76 = 0x5a;
    *(uint8_t*)0x7fff001fed75 = 0x8;
    *(uint8_t*)0x7fff001fed74 = 0xd0;
    *(uint8_t*)0x7fff001fed73 = 0x96;
    *(uint8_t*)0x7fff001fed72 = 0x27;
    *(uint8_t*)0x7fff001fed71 = 0xa3;
    *(uint64_t*)0x7fff001fed70 = v3358;

    // 0x141eacac8: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0xbe;
    *(uint8_t*)0x7fff001fed6e = 0x9b;
    *(uint8_t*)0x7fff001fed6d = 0x3f;
    *(uint8_t*)0x7fff001fed6c = 0x72;
    *(uint8_t*)0x7fff001fed6b = 0xf2;
    *(uint8_t*)0x7fff001fed6a = 0xe1;
    *(uint8_t*)0x7fff001fed69 = 0xfc;
    *(uint64_t*)0x7fff001fed68 = v3891;

    // 0x141eacad6: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x51;
    *(uint8_t*)0x7fff001fed96 = 0x5a;
    *(uint8_t*)0x7fff001fed95 = 0x8;
    *(uint8_t*)0x7fff001fed94 = 0xd0;
    *(uint8_t*)0x7fff001fed93 = 0x96;
    *(uint8_t*)0x7fff001fed92 = 0x27;
    *(uint8_t*)0x7fff001fed91 = 0xa3;
    *(uint64_t*)0x7fff001fed90 = v3914;

    // 0x141eacb1e: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xcf14e7d17b1e5b38;

    // 0x141eacb9c: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t245;
    *(uint8_t*)0x7fff001fed7e = t246;
    *(uint8_t*)0x7fff001fed7d = t247;
    *(uint8_t*)0x7fff001fed7c = t248;
    *(uint8_t*)0x7fff001fed7b = t249;
    *(uint8_t*)0x7fff001fed7a = t250;
    *(uint8_t*)0x7fff001fed79 = t251;
    *(uint64_t*)0x7fff001fed78 = v4148;

    // 0x141eacbdf: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t252;
    *(uint8_t*)0x7fff001fed86 = t253;
    *(uint8_t*)0x7fff001fed85 = t254;
    *(uint8_t*)0x7fff001fed84 = t255;
    *(uint8_t*)0x7fff001fed83 = t256;
    *(uint8_t*)0x7fff001fed82 = t257;
    *(uint8_t*)0x7fff001fed81 = t258;
    *(uint64_t*)0x7fff001fed80 = v4228;

    // 0x141eacbec: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x58;

    // 0x141eacbf7: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4263;

    // 0x141eacc5b: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t259;
    *(uint8_t*)0x7fff001fed8e = t260;
    *(uint8_t*)0x7fff001fed8d = t261;
    *(uint8_t*)0x7fff001fed8c = t262;
    *(uint8_t*)0x7fff001fed8b = t263;
    *(uint8_t*)0x7fff001fed8a = t264;
    *(uint8_t*)0x7fff001fed89 = t265;
    *(uint64_t*)0x7fff001fed88 = v4380;

    // 0x141eacc92: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v4442;

    // 0x141eacd68: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = 0x3e;
    *(uint8_t*)0x7fff001fee0e = 0xea;
    *(uint8_t*)0x7fff001fee0d = 0xdc;
    *(uint8_t*)0x7fff001fee0c = 0x9c;
    *(uint8_t*)0x7fff001fee0b = 0xf9;
    *(uint8_t*)0x7fff001fee0a = 0xa3;
    *(uint8_t*)0x7fff001fee09 = 0xab;
    *(uint64_t*)0x7fff001fee08 = v4261;

    // 0x141eacd83: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4735;

    // 0x141eacdd3: cmp r9, rcx
    *(bytes<0>*)<sym> = t266;

    // 0x141eace09: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4889;

    // 0x141eace1d: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4516;

    // 0x141eace24: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4752;

    // 0x141eacf41: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5273;

    // 0x141eacf75: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v3496;

    // 0x141eacf7d: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0xfc;
    *(uint8_t*)0x7fff001fedae = 0x6b;
    *(uint8_t*)0x7fff001fedad = 0xc3;
    *(uint8_t*)0x7fff001fedac = 0x8a;
    *(uint8_t*)0x7fff001fedab = 0xa3;
    *(uint8_t*)0x7fff001fedaa = 0x39;
    *(uint8_t*)0x7fff001feda9 = 0x5d;
    *(uint64_t*)0x7fff001feda8 = v5355;

    // 0x141eacf8c: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = t267;
    *(uint8_t*)0x7fff001fedd6 = t268;
    *(uint8_t*)0x7fff001fedd5 = t269;
    *(uint8_t*)0x7fff001fedd4 = t270;
    *(uint8_t*)0x7fff001fedd3 = t271;
    *(uint8_t*)0x7fff001fedd2 = t272;
    *(uint8_t*)0x7fff001fedd1 = t273;
    *(uint64_t*)0x7fff001fedd0 = v5370;

    // 0x141eacf97: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x1;
    *(uint8_t*)0x7fff001fedfb = 0x40;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x3d;
    *(uint64_t*)0x7fff001fedf8 = v5383;

    // 0x141eacfa2: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = t274;
    *(uint8_t*)0x7fff001fedc6 = t275;
    *(uint8_t*)0x7fff001fedc5 = t276;
    *(uint8_t*)0x7fff001fedc4 = t277;
    *(uint8_t*)0x7fff001fedc3 = t278;
    *(uint8_t*)0x7fff001fedc2 = t279;
    *(uint8_t*)0x7fff001fedc1 = t280;
    *(uint64_t*)0x7fff001fedc0 = v5396;

    // 0x141eacfad: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = t281;
    *(uint8_t*)0x7fff001fedb6 = t282;
    *(uint8_t*)0x7fff001fedb5 = t283;
    *(uint8_t*)0x7fff001fedb4 = t284;
    *(uint8_t*)0x7fff001fedb3 = t285;
    *(uint8_t*)0x7fff001fedb2 = t286;
    *(uint8_t*)0x7fff001fedb1 = t287;
    *(uint64_t*)0x7fff001fedb0 = v5409;

    // 0x141eacfb8: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = t288;
    *(uint8_t*)0x7fff001feda6 = t289;
    *(uint8_t*)0x7fff001feda5 = t290;
    *(uint8_t*)0x7fff001feda4 = t291;
    *(uint8_t*)0x7fff001feda3 = t292;
    *(uint8_t*)0x7fff001feda2 = t293;
    *(uint8_t*)0x7fff001feda1 = t294;
    *(uint64_t*)0x7fff001feda0 = v5422;

    // 0x141eacfc6: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = 0xbd;
    *(uint8_t*)0x7fff001fedce = 0xd9;
    *(uint8_t*)0x7fff001fedcd = 0x40;
    *(uint8_t*)0x7fff001fedcc = 0x4;
    *(uint8_t*)0x7fff001fedcb = 0xf6;
    *(uint8_t*)0x7fff001fedca = 0x56;
    *(uint8_t*)0x7fff001fedc9 = 0x2c;
    *(uint64_t*)0x7fff001fedc8 = v5435;

    // 0x141eacfdf: mov qword ptr [r13 + rbx], r15
    *(uint8_t*)0x7fff001ff00f = 0x51;
    *(uint8_t*)0x7fff001ff00e = 0x5a;
    *(uint8_t*)0x7fff001ff00d = 0x8;
    *(uint8_t*)0x7fff001ff00c = 0xd0;
    *(uint8_t*)0x7fff001ff00b = 0x96;
    *(uint8_t*)0x7fff001ff00a = 0x27;
    *(uint8_t*)0x7fff001ff009 = 0xa3;
    *(uint64_t*)0x7fff001ff008 = v5452;

    // 0x141ead026: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5465;

    // 0x141ead02d: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x2c;
    *(uint8_t*)0x7fff001fee1e = 0x47;
    *(uint8_t*)0x7fff001fee1d = 0x4d;
    *(uint8_t*)0x7fff001fee1c = 0xa1;
    *(uint8_t*)0x7fff001fee1b = 0x9b;
    *(uint8_t*)0x7fff001fee1a = 0xa0;
    *(uint8_t*)0x7fff001fee19 = 0xa1;
    *(uint64_t*)0x7fff001fee18 = v5575;

    // 0x141ead06a: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5635;

    // 0x141ead18a: mov qword ptr [rax], r15
    *(uint8_t*)0x7fff001fee47 = 0x2c;
    *(uint8_t*)0x7fff001fee46 = 0x47;
    *(uint8_t*)0x7fff001fee45 = 0x4d;
    *(uint8_t*)0x7fff001fee44 = 0xa1;
    *(uint8_t*)0x7fff001fee43 = 0x9b;
    *(uint8_t*)0x7fff001fee42 = 0xa0;
    *(uint8_t*)0x7fff001fee41 = 0xa1;
    *(uint64_t*)0x7fff001fee40 = v5986;

    // 0x141ead18d: mov qword ptr [rax + 8], rdi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x1;
    *(uint8_t*)0x7fff001fee4b = 0x40;
    *(uint8_t*)0x7fff001fee4a = 0x32;
    *(uint8_t*)0x7fff001fee49 = 0xb4;
    *(uint64_t*)0x7fff001fee48 = v5774;

    // 0x141ead191: mov qword ptr [rax + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t295;
    *(uint8_t*)0x7fff001fee76 = t296;
    *(uint8_t*)0x7fff001fee75 = t297;
    *(uint8_t*)0x7fff001fee74 = t298;
    *(uint8_t*)0x7fff001fee73 = t299;
    *(uint8_t*)0x7fff001fee72 = t300;
    *(uint8_t*)0x7fff001fee71 = t301;
    *(uint64_t*)0x7fff001fee70 = v5859;

    // 0x141ead195: mov qword ptr [rax + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = 0x51;
    *(uint8_t*)0x7fff001fef36 = 0x5a;
    *(uint8_t*)0x7fff001fef35 = 0x8;
    *(uint8_t*)0x7fff001fef34 = 0xd0;
    *(uint8_t*)0x7fff001fef33 = 0x96;
    *(uint8_t*)0x7fff001fef32 = 0x27;
    *(uint8_t*)0x7fff001fef31 = 0xa3;
    *(uint64_t*)0x7fff001fef30 = v5939;

    // 0x141ead1aa: movzx eax, al
    *(bytes<0>*)<sym> = t302;
    *(bytes<0>*)<sym> = t303;

    // 0x141ead1be: mov qword ptr [r10 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t304;
    *(uint8_t*)0x7fff001fef46 = t305;
    *(uint8_t*)0x7fff001fef45 = t306;
    *(uint8_t*)0x7fff001fef44 = t307;
    *(uint8_t*)0x7fff001fef43 = t308;
    *(uint8_t*)0x7fff001fef42 = t309;
    *(uint8_t*)0x7fff001fef41 = t310;
    *(uint64_t*)0x7fff001fef40 = v6081;

    // 0x141ead20f: mov qword ptr [r10 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t311;
    *(uint8_t*)0x7fff001fef96 = t312;
    *(uint8_t*)0x7fff001fef95 = t313;
    *(uint8_t*)0x7fff001fef94 = t314;
    *(uint8_t*)0x7fff001fef93 = t315;
    *(uint8_t*)0x7fff001fef92 = t316;
    *(uint8_t*)0x7fff001fef91 = t317;
    *(uint64_t*)0x7fff001fef90 = v6163;

    // 0x141ead24e: mov qword ptr [r10 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t318;
    *(uint8_t*)0x7fff001fefb6 = t319;
    *(uint8_t*)0x7fff001fefb5 = t320;
    *(uint8_t*)0x7fff001fefb4 = t321;
    *(uint8_t*)0x7fff001fefb3 = t322;
    *(uint8_t*)0x7fff001fefb2 = t323;
    *(uint8_t*)0x7fff001fefb1 = t324;
    *(uint64_t*)0x7fff001fefb0 = v6225;

    // 0x141ead27d: mov qword ptr [r10 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x13;
    *(uint8_t*)0x7fff001fefde = 0x7;
    *(uint8_t*)0x7fff001fefdd = 0x5c;
    *(uint8_t*)0x7fff001fefdc = 0x62;
    *(uint8_t*)0x7fff001fefdb = 0xa6;
    *(uint8_t*)0x7fff001fefda = 0x79;
    *(uint8_t*)0x7fff001fefd9 = 0x53;
    *(uint64_t*)0x7fff001fefd8 = v6270;

    // 0x1403da752: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xa7;
    *(uint64_t*)0x7fff001fee38 = 0x1403da757;

    // 0x1403da75f: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xa7;
    *(uint64_t*)0x7fff001feff8 = 0x1403da763;

    // 0x515a08d09627eb3c: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = 0x4c;
```
