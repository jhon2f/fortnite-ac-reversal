# Devirtualized pseudocode — chain driver_1404065f5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404065f5` |
| seed | `0xc855ce67b035d99f` |
| insns_emulated | `4000` |
| expected_insns | `737` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1902` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 713 |
| raw mem_writes | 7300 |
| stmts after lifting | 8013 |
| constant-only writes before fold | 7345 |
| constant-only writes after fold  | 7345 |
| byte-stores coalesced | 83 |
| stmts killed by DCE | 6834 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1904
```

## CSE common sub-expressions

```
    t1 = (v2859 - v2863)
    t2 = (v2930 - v2892)
    t3 = (v2892 + v2863)
    t4 = (v3295 ^ v3293)
    t5 = (v3297 * v3293)
    t6 = (v3308 >> 0x3c)
    t7 = (v3317 >> 0x20)
    t8 = (v3319 >> (zext<64>(extract<7:0>(v3310)) & 0x3f))
    t9 = (v3326 ^ v3304)
   t10 = (v3342 ^ v3340)
   t11 = (v3344 * v3340)
   t12 = (v3355 >> 0x3c)
   t13 = (v3364 >> 0x20)
   t14 = (v3366 >> (zext<64>(extract<7:0>(v3357)) & 0x3f))
   t15 = (v3333 * v3293)
   t16 = (v3373 ^ v3351)
   t17 = (v3384 * v3340)
   t18 = (v3397 ^ v3395)
   t19 = (v3399 * v3395)
   t20 = (v3410 >> 0x3c)
   t21 = (v3419 >> 0x20)
   t22 = (v3421 >> (zext<64>(extract<7:0>(v3412)) & 0x3f))
   t23 = (v3428 ^ v3406)
   t24 = (v3435 * v3395)
   t25 = (v3442 ^ v3391)
   t26 = (v3453 ^ v3446)
   t27 = (v3464 ^ v3462)
   t28 = (v3466 * v3462)
   t29 = (v3477 >> 0x3c)
   t30 = (v3486 >> 0x20)
   t31 = (v3488 >> (zext<64>(extract<7:0>(v3479)) & 0x3f))
   t32 = (v3495 ^ v3473)
   t33 = (v3502 * v3462)
   t34 = (v3509 ^ v3391)
   t35 = (v3520 ^ v3513)
   t36 = (v3380 ^ v3391)
   t37 = (v3551 + v3533)
   t38 = (v3522 | v3455)
   t39 = concat(0x0, ((v3573 == 1) ? 0x1 : 0x0))
   t40 = (v3579 ^ v3577)
   t41 = (v3581 * v3577)
   t42 = (v3592 >> 0x3c)
   t43 = (v3612 >> 0x20)
   t44 = (v3614 >> (zext<64>(extract<7:0>(v3594)) & 0x3f))
   t45 = (v3621 ^ v3588)
   t46 = (v3628 * v3577)
   t47 = (v3635 ^ v3391)
   t48 = concat(0x0, ((v3661 == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v3720)
   t50 = (v3553 * v3721)
   t51 = (v3912 - v3886)
   t52 = (v3914 + 0xd087d)
   t53 = (v3930 + v3886)
   t54 = (v4128 - v4120)
   t55 = (v4138 + v4130)
   t56 = (v4356 - v4152)
   t57 = (v4565 - v4152)
   t58 = (v4567 - v4379)
   t59 = (v4587 ^ v4583)
   t60 = (v4589 * v4583)
   t61 = (v4600 >> 0x3c)
   t62 = (v4609 >> 0x20)
   t63 = (v4611 >> (zext<64>(extract<7:0>(v4602)) & 0x3f))
   t64 = (v4625 + v4575)
   t65 = (v4618 ^ v4596)
   t66 = (v4635 * v4583)
   t67 = (v4648 ^ v4646)
   t68 = (v4650 * v4646)
   t69 = (v4661 >> 0x3c)
   t70 = (v4670 >> 0x20)
   t71 = (v4672 >> (zext<64>(extract<7:0>(v4663)) & 0x3f))
   t72 = (v4679 ^ v4657)
   t73 = (v4686 * v4646)
   t74 = (v4642 ^ v4693)
   t75 = (v4704 ^ v4697)
   t76 = (v4715 ^ v4713)
   t77 = (v4717 * v4713)
   t78 = (v4728 >> 0x3c)
   t79 = (v4737 >> 0x20)
   t80 = (v4739 >> (zext<64>(extract<7:0>(v4730)) & 0x3f))
   t81 = (v4746 ^ v4724)
   t82 = (v4753 * v4713)
   t83 = (v4760 ^ v4693)
   t84 = (v4773 ^ v4771)
   t85 = (v4775 * v4771)
   t86 = (v4786 >> 0x3c)
   t87 = (v4795 >> 0x20)
   t88 = (v4797 >> (zext<64>(extract<7:0>(v4788)) & 0x3f))
   t89 = (v4811 ^ v4764)
   t90 = (v4813 | v4706)
   t91 = (v4804 ^ v4782)
   t92 = (v4827 * v4771)
   t93 = (v4834 ^ v4693)
   t94 = (v4845 ^ v4838)
   t95 = (v4869 + v4152)
   t96 = (v4879 - v4871)
   t97 = (v4847 | v4820)
   t98 = concat(0x0, ((v4911 == 1) ? 0x1 : 0x0))
   t99 = (v4926 ^ v4924)
  t100 = (v4928 * v4924)
  t101 = (v4939 >> 0x3c)
  t102 = (v4948 >> 0x20)
  t103 = (v4950 >> (zext<64>(extract<7:0>(v4941)) & 0x3f))
  t104 = (v4957 ^ v4935)
  t105 = (v4964 * v4924)
  t106 = (v4971 ^ v4693)
  t107 = (v4975 - v4152)
  t108 = (v4982 - v4379)
  t109 = (v5014 + v5006)
  t110 = (v4871 + v2792)
  t111 = (v5032 + v5055)
  t112 = (v5086 & v5084)
  t113 = (v5088 + v5088)
  t114 = (v5084 + v2857)
  t115 = (v5103 - v5095)
  t116 = (v5105 & v5115)
  t117 = (v5124 >> 0x28)
  t118 = (v2857 >> 0x27)
  t119 = zext<?>(v5140)
  t120 = (v5107 & v5115)
  t121 = concat(0x0, (((~(v5164) & ~(v5168)) == 1) ? 0x1 : 0x0))
  t122 = zext<?>(v5172)
  t123 = zext<?>(v5188)
  t124 = zext<?>(v5197)
  t125 = zext<?>(v5206)
  t126 = (v5207 << 0x28)
  t127 = (v5215 | v5148)
  t128 = (v5258 - v5222)
  t129 = (v5272 - v5222)
  t130 = (v5282 + v5308)
  t131 = (v5298 - v5308)
  t132 = (v5290 - v5308)
  t133 = (v5778 | v5780)
  t134 = (v5791 | v5771)
  t135 = (v5828 - v5764)
  t136 = (v5838 + v5764)
  t137 = (v5938 * v5931)
  t138 = (v5944 + v5940)
  t139 = (v5969 * v5931)
  t140 = (v5975 + v5971)
  t141 = (v5977 * v3010)
  t142 = (v6000 + v3533)
  t143 = (v6012 * v6014)
  t144 = (v6002 * v5780)
  t145 = (v5780 * v6014)
  t146 = (v6030 * v6028)
  t147 = (v6032 + v6016)
  t148 = (v6024 * v6010)
  t149 = (v6048 * v6014)
  t150 = (v6050 + v5904)
  t151 = (v6014 * v6028)
  t152 = (v6054 + v6044)
  t153 = (v6062 + v6044)
  t154 = (v6036 + v6084)
  t155 = (v6074 - v6084)
  t156 = (v6104 + v6088)
  t157 = (v6127 - v6020)
  t158 = (v6137 + v6129)
  t159 = (v6151 - v6020)
  t160 = (v6171 + v6169)
  t161 = (v6020 + v2792)
  t162 = (v6197 + v6189)
  t163 = (v6404 + v5065)
  t164 = extract<63:56>(v2048)
  t165 = extract<55:48>(v2048)
  t166 = extract<47:40>(v2048)
  t167 = extract<39:32>(v2048)
  t168 = extract<31:24>(v2048)
  t169 = extract<23:16>(v2048)
  t170 = extract<15:8>(v2048)
  t171 = extract<63:56>(v2050)
  t172 = extract<55:48>(v2050)
  t173 = extract<47:40>(v2050)
  t174 = extract<39:32>(v2050)
  t175 = extract<31:24>(v2050)
  t176 = extract<23:16>(v2050)
  t177 = extract<15:8>(v2050)
  t178 = extract<63:56>(v2054)
  t179 = extract<55:48>(v2054)
  t180 = extract<47:40>(v2054)
  t181 = extract<39:32>(v2054)
  t182 = extract<31:24>(v2054)
  t183 = extract<23:16>(v2054)
  t184 = extract<15:8>(v2054)
  t185 = extract<63:56>(v2058)
  t186 = extract<55:48>(v2058)
  t187 = extract<47:40>(v2058)
  t188 = extract<39:32>(v2058)
  t189 = extract<31:24>(v2058)
  t190 = extract<23:16>(v2058)
  t191 = extract<15:8>(v2058)
  t192 = extract<63:56>(v2056)
  t193 = extract<55:48>(v2056)
  t194 = extract<47:40>(v2056)
  t195 = extract<39:32>(v2056)
  t196 = extract<31:24>(v2056)
  t197 = extract<23:16>(v2056)
  t198 = extract<15:8>(v2056)
  t199 = extract<63:56>(v2051)
  t200 = extract<55:48>(v2051)
  t201 = extract<47:40>(v2051)
  t202 = extract<39:32>(v2051)
  t203 = extract<31:24>(v2051)
  t204 = extract<23:16>(v2051)
  t205 = extract<15:8>(v2051)
  t206 = extract<63:56>(v2053)
  t207 = extract<55:48>(v2053)
  t208 = extract<47:40>(v2053)
  t209 = extract<39:32>(v2053)
  t210 = extract<31:24>(v2053)
  t211 = extract<23:16>(v2053)
  t212 = extract<15:8>(v2053)
  t213 = extract<63:56>(v2055)
  t214 = extract<55:48>(v2055)
  t215 = extract<47:40>(v2055)
  t216 = extract<39:32>(v2055)
  t217 = extract<31:24>(v2055)
  t218 = extract<23:16>(v2055)
  t219 = extract<15:8>(v2055)
  t220 = extract<63:56>(v2057)
  t221 = extract<55:48>(v2057)
  t222 = extract<47:40>(v2057)
  t223 = extract<39:32>(v2057)
  t224 = extract<31:24>(v2057)
  t225 = extract<23:16>(v2057)
  t226 = extract<15:8>(v2057)
  t227 = extract<63:56>(v2403)
  t228 = extract<55:48>(v2403)
  t229 = extract<47:40>(v2403)
  t230 = extract<39:32>(v2403)
  t231 = extract<31:24>(v2403)
  t232 = extract<23:16>(v2403)
  t233 = extract<15:8>(v2403)
  t234 = extract<63:56>(v2059)
  t235 = extract<55:48>(v2059)
  t236 = extract<47:40>(v2059)
  t237 = extract<39:32>(v2059)
  t238 = extract<31:24>(v2059)
  t239 = extract<23:16>(v2059)
  t240 = extract<15:8>(v2059)
  t241 = extract<63:56>(v2049)
  t242 = extract<55:48>(v2049)
  t243 = extract<47:40>(v2049)
  t244 = extract<39:32>(v2049)
  t245 = extract<31:24>(v2049)
  t246 = extract<23:16>(v2049)
  t247 = extract<15:8>(v2049)
  t248 = extract<63:56>(v2805)
  t249 = extract<55:48>(v2805)
  t250 = extract<47:40>(v2805)
  t251 = extract<39:32>(v2805)
  t252 = extract<31:24>(v2805)
  t253 = extract<23:16>(v2805)
  t254 = extract<15:8>(v2805)
  t255 = extract<63:56>(v2818)
  t256 = extract<55:48>(v2818)
  t257 = extract<47:40>(v2818)
  t258 = extract<39:32>(v2818)
  t259 = extract<31:24>(v2818)
  t260 = extract<23:16>(v2818)
  t261 = extract<15:8>(v2818)
  t262 = extract<63:56>(v2844)
  t263 = extract<55:48>(v2844)
  t264 = extract<47:40>(v2844)
  t265 = extract<39:32>(v2844)
  t266 = extract<31:24>(v2844)
  t267 = extract<23:16>(v2844)
  t268 = extract<15:8>(v2844)
  t269 = extract<63:56>(v2997)
  t270 = extract<55:48>(v2997)
  t271 = extract<47:40>(v2997)
  t272 = extract<39:32>(v2997)
  t273 = extract<31:24>(v2997)
  t274 = extract<23:16>(v2997)
  t275 = extract<15:8>(v2997)
  t276 = extract<63:56>(v3010)
  t277 = extract<55:48>(v3010)
  t278 = extract<47:40>(v3010)
  t279 = extract<39:32>(v3010)
  t280 = extract<31:24>(v3010)
  t281 = extract<23:16>(v3010)
  t282 = extract<15:8>(v3010)
  t283 = extract<63:56>(v3023)
  t284 = extract<55:48>(v3023)
  t285 = extract<47:40>(v3023)
  t286 = extract<39:32>(v3023)
  t287 = extract<31:24>(v3023)
  t288 = extract<23:16>(v3023)
  t289 = extract<15:8>(v3023)
  t290 = extract<63:56>(v3533)
  t291 = extract<55:48>(v3533)
  t292 = extract<47:40>(v3533)
  t293 = extract<39:32>(v3533)
  t294 = extract<31:24>(v3533)
  t295 = extract<23:16>(v3533)
  t296 = extract<15:8>(v3533)
  t297 = (v3639 - v3646)
  t298 = (extract<31:0>(v3718) & extract<31:0>(v3575))
  t299 = extract<63:56>(v3721)
  t300 = extract<55:48>(v3721)
  t301 = extract<47:40>(v3721)
  t302 = extract<39:32>(v3721)
  t303 = extract<31:24>(v3720)
  t304 = extract<23:16>(v3720)
  t305 = extract<15:8>(v3720)
  t306 = extract<63:56>(v5065)
  t307 = extract<55:48>(v5065)
  t308 = extract<47:40>(v5065)
  t309 = extract<39:32>(v5065)
  t310 = extract<31:24>(v5065)
  t311 = extract<23:16>(v5065)
  t312 = extract<15:8>(v5065)
  t313 = (extract<31:0>(v5133) & 0x1758ee)
  t314 = (v5148 - v5117)
  t315 = (extract<31:0>(v5170) | v5140)
  t316 = (v5117 - v5084)
  t317 = (extract<31:0>(v5126) + zext<?>(v5182))
  t318 = (v5188 - v5172)
  t319 = (v5197 + 0xbac77)
  t320 = extract<63:56>(v5369)
  t321 = extract<55:48>(v5369)
  t322 = extract<47:40>(v5369)
  t323 = extract<39:32>(v5369)
  t324 = extract<31:24>(v5369)
  t325 = extract<23:16>(v5369)
  t326 = extract<15:8>(v5369)
  t327 = extract<63:56>(v5723)
  t328 = extract<55:48>(v5723)
  t329 = extract<47:40>(v5723)
  t330 = extract<39:32>(v5723)
  t331 = extract<31:24>(v5723)
  t332 = extract<23:16>(v5723)
  t333 = extract<15:8>(v5723)
  t334 = extract<63:56>(v5736)
  t335 = extract<55:48>(v5736)
  t336 = extract<47:40>(v5736)
  t337 = extract<39:32>(v5736)
  t338 = extract<31:24>(v5736)
  t339 = extract<23:16>(v5736)
  t340 = extract<15:8>(v5736)
  t341 = extract<63:56>(v5842)
  t342 = extract<55:48>(v5842)
  t343 = extract<47:40>(v5842)
  t344 = extract<39:32>(v5842)
  t345 = extract<31:24>(v5842)
  t346 = extract<23:16>(v5842)
  t347 = extract<15:8>(v5842)
  t348 = extract<63:56>(v5985)
  t349 = extract<55:48>(v5985)
  t350 = extract<47:40>(v5985)
  t351 = extract<39:32>(v5985)
  t352 = extract<31:24>(v5985)
  t353 = extract<23:16>(v5985)
  t354 = extract<15:8>(v5985)
  t355 = extract<63:56>(v6108)
  t356 = extract<55:48>(v6108)
  t357 = extract<47:40>(v6108)
  t358 = extract<39:32>(v6108)
  t359 = extract<31:24>(v6108)
  t360 = extract<23:16>(v6108)
  t361 = extract<15:8>(v6108)
  t362 = extract<63:56>(v6211)
  t363 = extract<55:48>(v6211)
  t364 = extract<47:40>(v6211)
  t365 = extract<39:32>(v6211)
  t366 = extract<31:24>(v6211)
  t367 = extract<23:16>(v6211)
  t368 = extract<15:8>(v6211)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140ef0024: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141635208: mov rbp, rsp
    rbp = v2770;

    // 0x141635212: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14163521a: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141635226: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14163523e: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x141635247: mov r13, qword ptr [r12 + 0x88]
    r13 = v2058;

    // 0x14163524f: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x141635257: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x141635266: sub rcx, r8
    rcx = t1;

    // 0x14163527b: imul rcx, rax
    rcx = v2865;

    // 0x14163527f: mov r14, rax
    r14 = v2890;

    // 0x141635298: mov rdx, rsi
    rdx = v2831;

    // 0x14163529e: sub rdx, rcx
    rdx = t2;

    // 0x1416352a1: add rcx, r8
    rcx = t3;

    // 0x1416352a8: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x1416352b7: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x1416352c6: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1416352d2: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x1416352de: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x1416352ed: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x141635325: mov rcx, rbx
    rcx = v2958;

    // 0x141635348: imul rsi, r10
    rsi = v3100;

    // 0x141635359: mov rax, rdi
    rax = v2861;

    // 0x14163538d: imul rdi, r14
    rdi = v3141;

    // 0x1416353b4: mov rdx, r11
    rdx = v3036;

    // 0x1416353d4: imul rsi, r14
    rsi = v3263;

    // 0x1416353e5: mov rsi, r13
    rsi = v2857;

    // 0x1416353e8: xor rsi, rdx
    rsi = t4;

    // 0x1416353eb: imul rsi, rdx
    rsi = t5;

    // 0x1416353ef: mov rcx, rsi
    rcx = v3304;

    // 0x1416353f2: shr rcx, 0x3c
    rcx = t6;

    // 0x1416353f6: mov rax, rsi
    rax = v3304;

    // 0x1416353f9: shr rax, 0x20
    rax = t7;

    // 0x1416353fd: shr rax, cl
    rax = t8;

    // 0x141635400: xor rax, rsi
    rax = t9;

    // 0x14163540d: mov r14, r13
    r14 = v2857;

    // 0x141635410: xor r14, rbx
    r14 = t10;

    // 0x141635413: imul r14, rbx
    r14 = t11;

    // 0x141635417: mov rcx, r14
    rcx = v3351;

    // 0x14163541a: shr rcx, 0x3c
    rcx = t12;

    // 0x14163541e: mov rsi, r14
    rsi = v3351;

    // 0x141635421: shr rsi, 0x20
    rsi = t13;

    // 0x141635425: shr rsi, cl
    rsi = t14;

    // 0x141635428: imul rax, rdx
    rax = t15;

    // 0x14163542c: xor rsi, r14
    rsi = t16;

    // 0x14163542f: imul rsi, rbx
    rsi = t17;

    // 0x14163543d: mov rbx, r13
    rbx = v2857;

    // 0x141635440: xor rbx, rdx
    rbx = t18;

    // 0x141635443: imul rbx, rdx
    rbx = t19;

    // 0x141635447: mov rcx, rbx
    rcx = v3406;

    // 0x14163544a: shr rcx, 0x3c
    rcx = t20;

    // 0x14163544e: mov r15, rbx
    r15 = v3406;

    // 0x141635451: shr r15, 0x20
    r15 = t21;

    // 0x141635455: shr r15, cl
    r15 = t22;

    // 0x141635458: xor r15, rbx
    r15 = t23;

    // 0x14163545b: imul r15, rdx
    r15 = t24;

    // 0x14163545f: xor r15, rsi
    r15 = t25;

    // 0x14163546c: xor r14, r15
    r14 = t26;

    // 0x141635479: mov rbx, r13
    rbx = v2857;

    // 0x14163547c: xor rbx, rdx
    rbx = t27;

    // 0x14163547f: imul rbx, rdx
    rbx = t28;

    // 0x141635483: mov rcx, rbx
    rcx = v3473;

    // 0x141635486: shr rcx, 0x3c
    rcx = t29;

    // 0x14163548a: mov r15, rbx
    r15 = v3473;

    // 0x14163548d: shr r15, 0x20
    r15 = t30;

    // 0x141635491: shr r15, cl
    r15 = t31;

    // 0x141635494: xor r15, rbx
    r15 = t32;

    // 0x141635497: imul r15, rdx
    r15 = t33;

    // 0x14163549b: xor r15, rsi
    r15 = t34;

    // 0x1416354a8: xor rcx, r15
    rcx = t35;

    // 0x1416354b0: xor rax, rsi
    rax = t36;

    // 0x1416354c4: add rdx, rax
    rdx = t37;

    // 0x1416354c9: or rcx, r14
    rcx = t38;

    // 0x1416354cc: sete bl
    rbx = t39;

    // 0x1416354d9: mov r15, r13
    r15 = v2857;

    // 0x1416354dc: xor r15, r14
    r15 = t40;

    // 0x1416354df: imul r15, r14
    r15 = t41;

    // 0x1416354e3: mov rcx, r15
    rcx = v3588;

    // 0x1416354e6: shr rcx, 0x3c
    rcx = t42;

    // 0x1416354f1: mov r12, r15
    r12 = v3588;

    // 0x1416354f4: shr r12, 0x20
    r12 = t43;

    // 0x1416354f8: shr r12, cl
    r12 = t44;

    // 0x1416354fb: xor r12, r15
    r12 = t45;

    // 0x1416354fe: imul r12, r14
    r12 = t46;

    // 0x141635502: xor r12, rsi
    r12 = t47;

    // 0x141635514: sete al
    rax = t48;

    // 0x141635521: mov r12, qword ptr [rbp - 0x38]
    r12 = v2984;

    // 0x141635525: mov r15, r12
    r15 = v3667;

    // 0x141635528: xor r15, r14
    r15 = v3665;

    // 0x14163552f: mov rcx, r15
    rcx = v3678;

    // 0x141635536: mov rsi, r15
    rsi = v3678;

    // 0x141635544: mov r8, rax
    r8 = v3663;

    // 0x141635547: and r8d, ebx
    r8 = t49;

    // 0x14163555f: mov r9, r12
    r9 = v3667;

    // 0x141635562: mov r14, r12
    r14 = v3667;

    // 0x141635565: xor r9, rdi
    r9 = v3750;

    // 0x14163556c: mov rcx, r9
    rcx = v3763;

    // 0x141635573: mov rax, r9
    rax = v3763;

    // 0x141635591: mov r9, r12
    r9 = v3667;

    // 0x141635594: xor r9, rdi
    r9 = v3810;

    // 0x14163559b: mov rcx, r9
    rcx = v3821;

    // 0x1416355a2: mov rbx, r9
    rbx = v3821;

    // 0x1416355d0: imul rdx, r8
    rdx = t50;

    // 0x1416355d4: mov r12, qword ptr [rbp - 0x30]
    r12 = v3121;

    // 0x1416355ec: sub rdi, rdx
    rdi = t51;

    // 0x1416355ef: add rdi, 0xd087d
    rdi = t52;

    // 0x1416355f6: imul rdi, r8
    rdi = v3922;

    // 0x14163560a: mov r8, r14
    r8 = v3754;

    // 0x14163560d: mov r9, r14
    r9 = v3754;

    // 0x141635610: xor r9, rsi
    r9 = v3943;

    // 0x141635617: mov rcx, r9
    rcx = v3956;

    // 0x14163561e: mov r14, r9
    r14 = v3956;

    // 0x141635648: mov rbx, rsi
    rbx = v4027;

    // 0x141635655: mov r9, r8
    r9 = v3945;

    // 0x141635658: xor r9, rsi
    r9 = v4031;

    // 0x14163565f: mov rcx, r9
    rcx = v4042;

    // 0x141635666: mov r8, r9
    r8 = v4042;

    // 0x141635688: add rdi, rdx
    rdi = t53;

    // 0x14163568b: mov rax, r8
    rax = v4102;

    // 0x14163568e: sub rax, rdi
    rax = t54;

    // 0x14163569b: add r15, rax
    r15 = t55;

    // 0x1416356a2: add r15, rdi
    r15 = v4120;

    // 0x1416356af: mov rdi, r11
    rdi = v3036;

    // 0x1416356b2: xor rdi, rdx
    rdi = v4160;

    // 0x1416356b9: mov rcx, rdi
    rcx = v4171;

    // 0x1416356c0: mov rax, rdi
    rax = v4171;

    // 0x1416356d4: mov r10, r11
    r10 = v3036;

    // 0x1416356d7: xor r10, r9
    r10 = v4200;

    // 0x1416356de: mov rcx, r10
    rcx = v4211;

    // 0x1416356e5: mov rbx, r10
    rbx = v4211;

    // 0x141635717: mov r9, r11
    r9 = v3036;

    // 0x14163571a: xor r9, rdi
    r9 = v4278;

    // 0x141635721: mov rcx, r9
    rcx = v4289;

    // 0x141635728: mov r10, r9
    r10 = v4289;

    // 0x14163574c: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2896;

    // 0x14163575d: sub rdi, r15
    rdi = t56;

    // 0x141635768: imul rdi, r8
    rdi = v4358;

    // 0x14163577c: mov r10, r11
    r10 = v3036;

    // 0x14163577f: xor r10, r9
    r10 = v4392;

    // 0x141635786: mov rcx, r10
    rcx = v4403;

    // 0x14163578d: mov rbx, r10
    rbx = v4403;

    // 0x1416357c2: xor r11, r9
    r11 = v4476;

    // 0x1416357c9: mov rcx, r11
    rcx = v4485;

    // 0x1416357d0: mov rsi, r11
    rsi = v4485;

    // 0x1416357e0: mov rdx, r8
    rdx = v4516;

    // 0x1416357f5: mov rax, rsi
    rax = v4547;

    // 0x1416357f8: sub rax, r15
    rax = t57;

    // 0x1416357fb: sub rax, rdi
    rax = t58;

    // 0x141635808: mov r14, qword ptr [rbp - 0x70]
    r14 = v2844;

    // 0x14163580c: mov r10, r14
    r10 = v4585;

    // 0x14163580f: xor r10, r8
    r10 = t59;

    // 0x141635812: imul r10, r8
    r10 = t60;

    // 0x141635816: mov rcx, r10
    rcx = v4596;

    // 0x141635819: shr rcx, 0x3c
    rcx = t61;

    // 0x14163581d: mov r9, r10
    r9 = v4596;

    // 0x141635820: shr r9, 0x20
    r9 = t62;

    // 0x141635824: shr r9, cl
    r9 = t63;

    // 0x141635831: add rsi, rax
    rsi = t64;

    // 0x141635834: xor r9, r10
    r9 = t65;

    // 0x141635837: imul r9, r8
    r9 = t66;

    // 0x141635845: mov r10, r14
    r10 = v4585;

    // 0x141635848: xor r10, r8
    r10 = t67;

    // 0x14163584b: imul r10, r8
    r10 = t68;

    // 0x14163584f: mov rcx, r10
    rcx = v4657;

    // 0x141635852: shr rcx, 0x3c
    rcx = t69;

    // 0x141635856: mov rax, r10
    rax = v4657;

    // 0x141635859: shr rax, 0x20
    rax = t70;

    // 0x14163585d: shr rax, cl
    rax = t71;

    // 0x141635860: xor rax, r10
    rax = t72;

    // 0x141635863: imul rax, r8
    rax = t73;

    // 0x141635867: xor r9, rax
    r9 = t74;

    // 0x141635874: xor r8, r9
    r8 = t75;

    // 0x141635881: mov r11, r14
    r11 = v4585;

    // 0x141635884: xor r11, r10
    r11 = t76;

    // 0x141635887: imul r11, r10
    r11 = t77;

    // 0x14163588b: mov rcx, r11
    rcx = v4724;

    // 0x14163588e: shr rcx, 0x3c
    rcx = t78;

    // 0x141635892: mov r9, r11
    r9 = v4724;

    // 0x141635895: shr r9, 0x20
    r9 = t79;

    // 0x141635899: shr r9, cl
    r9 = t80;

    // 0x14163589c: xor r9, r11
    r9 = t81;

    // 0x14163589f: imul r9, r10
    r9 = t82;

    // 0x1416358a3: xor r9, rax
    r9 = t83;

    // 0x1416358b0: mov r11, r14
    r11 = v4585;

    // 0x1416358b3: xor r11, r10
    r11 = t84;

    // 0x1416358b6: imul r11, r10
    r11 = t85;

    // 0x1416358ba: mov rcx, r11
    rcx = v4782;

    // 0x1416358bd: shr rcx, 0x3c
    rcx = t86;

    // 0x1416358c1: mov rbx, r11
    rbx = v4782;

    // 0x1416358c4: shr rbx, 0x20
    rbx = t87;

    // 0x1416358c8: shr rbx, cl
    rbx = t88;

    // 0x1416358d5: xor rcx, r9
    rcx = t89;

    // 0x1416358d8: or rcx, r8
    rcx = t90;

    // 0x1416358db: xor rbx, r11
    rbx = t91;

    // 0x1416358de: imul rbx, r10
    rbx = t92;

    // 0x1416358e2: xor rbx, rax
    rbx = t93;

    // 0x1416358ef: xor r9, rbx
    r9 = t94;

    // 0x1416358f6: mov r10, qword ptr [rbp - 0x10]
    r10 = v2915;

    // 0x141635900: lea rdx, [rdi + rsi]
    rdx = v4379;

    // 0x141635904: add rdx, r15
    rdx = t95;

    // 0x141635911: sub r8, rdx
    r8 = t96;

    // 0x14163591f: or r9, rcx
    r9 = t97;

    // 0x141635928: sete r11b
    r11 = t98;

    // 0x141635939: mov rbx, r14
    rbx = v4585;

    // 0x14163593c: xor rbx, r9
    rbx = t99;

    // 0x14163593f: imul rbx, r9
    rbx = t100;

    // 0x141635943: mov rcx, rbx
    rcx = v4935;

    // 0x141635946: shr rcx, 0x3c
    rcx = t101;

    // 0x14163594a: mov r10, rbx
    r10 = v4935;

    // 0x14163594d: shr r10, 0x20
    r10 = t102;

    // 0x141635951: shr r10, cl
    r10 = t103;

    // 0x141635954: xor r10, rbx
    r10 = t104;

    // 0x141635957: imul r10, r9
    r10 = t105;

    // 0x14163595b: xor r10, rax
    r10 = t106;

    // 0x14163595e: sub r10, r15
    r10 = t107;

    // 0x141635961: sub r10, rdi
    r10 = t108;

    // 0x141635964: sub r10, rsi
    r10 = v4990;

    // 0x141635967: sub r10, r8
    r10 = v4998;

    // 0x141635974: add rax, r10
    rax = t109;

    // 0x141635977: add rdx, qword ptr [rbp - 0x50]
    rdx = t110;

    // 0x14163597b: add rdx, r8
    rdx = v5024;

    // 0x141635990: add rdx, rcx
    rdx = t111;

    // 0x141635993: add rdx, rax
    rdx = v5057;

    // 0x1416359a4: mov rax, r13
    rax = v2857;

    // 0x1416359a7: and rax, rdx
    rax = t112;

    // 0x1416359aa: add rax, rax
    rax = t113;

    // 0x1416359ad: lea rcx, [rdx + r13]
    rcx = t114;

    // 0x1416359b1: mov rsi, rcx
    rsi = v5103;

    // 0x1416359b4: sub rcx, rax
    rcx = t115;

    // 0x1416359c1: and rsi, rdi
    rsi = t116;

    // 0x1416359c4: mov rax, r13
    rax = v2857;

    // 0x1416359c7: shr rax, 0x28
    rax = t117;

    // 0x1416359cb: shr r13, 0x27
    r13 = t118;

    // 0x1416359cf: and r13d, 0x1758ee
    r13 = t119;

    // 0x1416359d6: and rcx, rdi
    rcx = t120;

    // 0x1416359de: seta dil
    rdi = t121;

    // 0x1416359e2: or edi, r13d
    rdi = t122;

    // 0x1416359e8: adc eax, 0
    rax = t123;

    // 0x1416359eb: sub eax, edi
    rax = t124;

    // 0x1416359ed: add eax, 0xbac77
    rax = t125;

    // 0x1416359f2: shl rax, 0x28
    rax = t126;

    // 0x1416359f6: or rax, rcx
    rax = t127;

    // 0x141635a09: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4073;

    // 0x141635a0d: or rcx, r14
    rcx = v5242;

    // 0x141635a10: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2805;

    // 0x141635a17: sub rsi, rax
    rsi = t128;

    // 0x141635a1e: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2997;

    // 0x141635a22: sub rdx, rax
    rdx = t129;

    // 0x141635a25: add rax, rcx
    rax = v5222;

    // 0x141635a28: sub rdx, rcx
    rdx = v5274;

    // 0x141635a2b: sub rsi, rcx
    rsi = v5260;

    // 0x141635a2e: mov rcx, rdx
    rcx = v5290;

    // 0x141635a31: imul rcx, qword ptr [rbp - 0x20]
    rcx = v5306;

    // 0x141635a36: add rax, rcx
    rax = t130;

    // 0x141635a39: sub rsi, rcx
    rsi = t131;

    // 0x141635a3c: sub rdx, rcx
    rdx = t132;

    // 0x141635a3f: mov r15, qword ptr [rbp - 0x58]
    r15 = v4516;

    // 0x141635a47: add rax, rsi
    rax = v5312;

    // 0x141635a4a: sub rdx, rsi
    rdx = v5328;

    // 0x141635a4d: or r11, qword ptr [rbp - 0x18]
    r11 = v4889;

    // 0x141635a55: add rdx, rax
    rdx = v5342;

    // 0x141635a61: mov r12, qword ptr [rbp - 0x38]
    r12 = v2984;

    // 0x141635a65: mov r8, r12
    r8 = v5390;

    // 0x141635a6b: mov rcx, r12
    rcx = v5390;

    // 0x141635a7c: mov rdi, r13
    rdi = v5417;

    // 0x141635a8a: mov rsi, rdx
    rsi = v5430;

    // 0x141635a98: add rsi, rbx
    rsi = v5443;

    // 0x141635a9b: mov r9, rsi
    r9 = v5447;

    // 0x141635a9e: add rsi, rdi
    rsi = v5423;

    // 0x141635aae: add rax, rax
    rax = v5467;

    // 0x141635abb: add rdi, rsi
    rdi = v5482;

    // 0x141635abe: mov r10, rdi
    r10 = v5484;

    // 0x141635ac1: sub rdi, rax
    rdi = v5484;

    // 0x141635acb: mov r8, r12
    r8 = v5390;

    // 0x141635b03: mov rcx, rsi
    rcx = v5457;

    // 0x141635b16: mov rsi, rax
    rsi = v5578;

    // 0x141635b4b: mov rbx, qword ptr [rbp - 0x88]
    rbx = v2673;

    // 0x141635b52: mov rax, qword ptr [rbp - 0x10]
    rax = v5065;

    // 0x141635b59: mov rax, qword ptr [rbp - 0x28]
    rax = v5369;

    // 0x141635b6e: or r11, qword ptr [rbp - 0x20]
    r11 = v4366;

    // 0x141635b72: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3894;

    // 0x141635b76: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3721;

    // 0x141635b7a: or rcx, rdi
    rcx = t133;

    // 0x141635b7d: mov r13, qword ptr [rbp - 0x40]
    r13 = v4073;

    // 0x141635b81: or rcx, r13
    rcx = v5782;

    // 0x141635b84: or rcx, r11
    rcx = t134;

    // 0x141635b87: mov r10, r11
    r10 = v5771;

    // 0x141635b8a: or r10, r13
    r10 = v5805;

    // 0x141635b8d: or r10, r15
    r10 = v5807;

    // 0x141635b90: or r14, r10
    r14 = v5814;

    // 0x141635b93: mov rax, qword ptr [rbp - 0xb8]
    rax = v2818;

    // 0x141635b9a: sub rax, rsi
    rax = t135;

    // 0x141635b9d: imul rax, r14
    rax = v5830;

    // 0x141635ba1: add rax, rsi
    rax = t136;

    // 0x141635bbd: mov rax, qword ptr [rbp - 0xa8]
    rax = v2831;

    // 0x141635bd4: imul rsi, r14
    rsi = v5890;

    // 0x141635bec: or rcx, r15
    rcx = v5798;

    // 0x141635bf9: imul rdx, rcx
    rdx = t137;

    // 0x141635c07: add rsi, rdx
    rsi = t138;

    // 0x141635c1f: imul rdx, rcx
    rdx = t139;

    // 0x141635c2d: add rcx, rdx
    rcx = t140;

    // 0x141635c30: imul rcx, qword ptr [rbp - 0xb0]
    rcx = t141;

    // 0x141635c49: add rcx, qword ptr [rbp - 0x98]
    rcx = t142;

    // 0x141635c5e: mov r11, qword ptr [rbp - 0xc0]
    r11 = v3023;

    // 0x141635c65: imul rsi, r11
    rsi = t143;

    // 0x141635c69: imul rcx, rdi
    rcx = t144;

    // 0x141635c6d: imul rdi, r11
    rdi = t145;

    // 0x141635c7b: mov r9, rdi
    r9 = v6024;

    // 0x141635c7e: imul r9, r8
    r9 = t146;

    // 0x141635c82: add r9, rsi
    r9 = t147;

    // 0x141635c85: imul rdi, rdx
    rdi = t148;

    // 0x141635c8d: imul rdx, r11
    rdx = t149;

    // 0x141635c91: add rdx, rax
    rdx = t150;

    // 0x141635c94: imul r11, r8
    r11 = t151;

    // 0x141635c98: add rdx, rdi
    rdx = t152;

    // 0x141635c9b: add r11, rdi
    r11 = t153;

    // 0x141635c9e: mov r8, qword ptr [rbp - 0x48]
    r8 = v3894;

    // 0x141635ca2: imul rdx, r8
    rdx = v6066;

    // 0x141635ca6: add r9, rdx
    r9 = t154;

    // 0x141635ca9: sub r11, rdx
    r11 = t155;

    // 0x141635cac: imul r11, r10
    r11 = v6096;

    // 0x141635cb0: add r11, r9
    r11 = t156;

    // 0x141635cba: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4102;

    // 0x141635cbe: sub rdx, rcx
    rdx = t157;

    // 0x141635ccb: add rax, rdx
    rax = t158;

    // 0x141635cd2: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4547;

    // 0x141635cd6: sub rdx, rcx
    rdx = t159;

    // 0x141635cd9: sub rdx, rax
    rdx = v6153;

    // 0x141635cdc: mov rsi, rdx
    rsi = v6161;

    // 0x141635ce9: add rdx, rsi
    rdx = t160;

    // 0x141635cec: add rcx, qword ptr [rbp - 0x50]
    rcx = t161;

    // 0x141635cf0: add rcx, rax
    rcx = v6181;

    // 0x141635cfd: add rax, rcx
    rax = t162;

    // 0x141635d04: add rax, rdx
    rax = v6199;

    // 0x141635d18: imul rax, r8
    rax = v6230;

    // 0x141635d26: imul r8, rcx
    r8 = v6236;

    // 0x141635d42: sub r8, rcx
    r8 = v6238;

    // 0x141635d52: imul rdx, qword ptr [rbp - 0x20]
    rdx = v6274;

    // 0x141635d6b: sub r8, rsi
    r8 = v6286;

    // 0x141635d80: sub r8, rdi
    r8 = v6308;

    // 0x141635d83: mov r9, r8
    r9 = v6330;

    // 0x141635d9f: add rax, rcx
    rax = v6354;

    // 0x141635da5: add rax, rsi
    rax = v6370;

    // 0x141635da8: add rax, rdi
    rax = v6378;

    // 0x141635dab: add rax, r8
    rax = v6386;

    // 0x141635dbb: add rcx, qword ptr [rbp - 0x10]
    rcx = t163;

    // 0x141635dbf: mov r12, rbx
    r12 = v5721;

    // 0x141635dc9: pop rbp
    rbp = v2057;

    // 0x14047e55e: mov rsp, r12
    rsp = v6420;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5736;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5842;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v5912;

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
    rax = v5954;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v5985;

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
    rdx = v6108;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14047e56e: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t164;
    *(uint8_t*)0x7fff001fee4e = t165;
    *(uint8_t*)0x7fff001fee4d = t166;
    *(uint8_t*)0x7fff001fee4c = t167;
    *(uint8_t*)0x7fff001fee4b = t168;
    *(uint8_t*)0x7fff001fee4a = t169;
    *(uint8_t*)0x7fff001fee49 = t170;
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
    *(uint8_t*)0x7fff001fee77 = t171;
    *(uint8_t*)0x7fff001fee76 = t172;
    *(uint8_t*)0x7fff001fee75 = t173;
    *(uint8_t*)0x7fff001fee74 = t174;
    *(uint8_t*)0x7fff001fee73 = t175;
    *(uint8_t*)0x7fff001fee72 = t176;
    *(uint8_t*)0x7fff001fee71 = t177;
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
    *(uint8_t*)0x7fff001fee97 = t178;
    *(uint8_t*)0x7fff001fee96 = t179;
    *(uint8_t*)0x7fff001fee95 = t180;
    *(uint8_t*)0x7fff001fee94 = t181;
    *(uint8_t*)0x7fff001fee93 = t182;
    *(uint8_t*)0x7fff001fee92 = t183;
    *(uint8_t*)0x7fff001fee91 = t184;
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
    *(uint8_t*)0x7fff001feecf = t185;
    *(uint8_t*)0x7fff001feece = t186;
    *(uint8_t*)0x7fff001feecd = t187;
    *(uint8_t*)0x7fff001feecc = t188;
    *(uint8_t*)0x7fff001feecb = t189;
    *(uint8_t*)0x7fff001feeca = t190;
    *(uint8_t*)0x7fff001feec9 = t191;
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
    *(uint8_t*)0x7fff001fee27 = t192;
    *(uint8_t*)0x7fff001fee26 = t193;
    *(uint8_t*)0x7fff001fee25 = t194;
    *(uint8_t*)0x7fff001fee24 = t195;
    *(uint8_t*)0x7fff001fee23 = t196;
    *(uint8_t*)0x7fff001fee22 = t197;
    *(uint8_t*)0x7fff001fee21 = t198;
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
    *(uint8_t*)0x7fff001fef2f = t199;
    *(uint8_t*)0x7fff001fef2e = t200;
    *(uint8_t*)0x7fff001fef2d = t201;
    *(uint8_t*)0x7fff001fef2c = t202;
    *(uint8_t*)0x7fff001fef2b = t203;
    *(uint8_t*)0x7fff001fef2a = t204;
    *(uint8_t*)0x7fff001fef29 = t205;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t206;
    *(uint8_t*)0x7fff001fef3e = t207;
    *(uint8_t*)0x7fff001fef3d = t208;
    *(uint8_t*)0x7fff001fef3c = t209;
    *(uint8_t*)0x7fff001fef3b = t210;
    *(uint8_t*)0x7fff001fef3a = t211;
    *(uint8_t*)0x7fff001fef39 = t212;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t213;
    *(uint8_t*)0x7fff001fef46 = t214;
    *(uint8_t*)0x7fff001fef45 = t215;
    *(uint8_t*)0x7fff001fef44 = t216;
    *(uint8_t*)0x7fff001fef43 = t217;
    *(uint8_t*)0x7fff001fef42 = t218;
    *(uint8_t*)0x7fff001fef41 = t219;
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
    *(uint8_t*)0x7fff001fef67 = t220;
    *(uint8_t*)0x7fff001fef66 = t221;
    *(uint8_t*)0x7fff001fef65 = t222;
    *(uint8_t*)0x7fff001fef64 = t223;
    *(uint8_t*)0x7fff001fef63 = t224;
    *(uint8_t*)0x7fff001fef62 = t225;
    *(uint8_t*)0x7fff001fef61 = t226;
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
    *(uint8_t*)0x7fff001fef97 = t227;
    *(uint8_t*)0x7fff001fef96 = t228;
    *(uint8_t*)0x7fff001fef95 = t229;
    *(uint8_t*)0x7fff001fef94 = t230;
    *(uint8_t*)0x7fff001fef93 = t231;
    *(uint8_t*)0x7fff001fef92 = t232;
    *(uint8_t*)0x7fff001fef91 = t233;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t234;
    *(uint8_t*)0x7fff001fef9e = t235;
    *(uint8_t*)0x7fff001fef9d = t236;
    *(uint8_t*)0x7fff001fef9c = t237;
    *(uint8_t*)0x7fff001fef9b = t238;
    *(uint8_t*)0x7fff001fef9a = t239;
    *(uint8_t*)0x7fff001fef99 = t240;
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
    *(uint8_t*)0x7fff001fefb7 = t241;
    *(uint8_t*)0x7fff001fefb6 = t242;
    *(uint8_t*)0x7fff001fefb5 = t243;
    *(uint8_t*)0x7fff001fefb4 = t244;
    *(uint8_t*)0x7fff001fefb3 = t245;
    *(uint8_t*)0x7fff001fefb2 = t246;
    *(uint8_t*)0x7fff001fefb1 = t247;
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

    // 0x14040660c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140ef0035: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140ef0046: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141635207: push rbp
    *(uint8_t*)0x7fff001fee37 = t220;
    *(uint8_t*)0x7fff001fee36 = t221;
    *(uint8_t*)0x7fff001fee35 = t222;
    *(uint8_t*)0x7fff001fee34 = t223;
    *(uint8_t*)0x7fff001fee33 = t224;
    *(uint8_t*)0x7fff001fee32 = t225;
    *(uint8_t*)0x7fff001fee31 = t226;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141635216: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0xcb;
    *(uint8_t*)0x7fff001fede6 = 0xe8;
    *(uint8_t*)0x7fff001fede5 = 0x96;
    *(uint8_t*)0x7fff001fede4 = 0x48;
    *(uint8_t*)0x7fff001fede3 = 0x1d;
    *(uint8_t*)0x7fff001fede2 = 0x95;
    *(uint8_t*)0x7fff001fede1 = 0x8d;
    *(uint64_t*)0x7fff001fede0 = v2792;

    // 0x14163521f: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t248;
    *(uint8_t*)0x7fff001feda6 = t249;
    *(uint8_t*)0x7fff001feda5 = t250;
    *(uint8_t*)0x7fff001feda4 = t251;
    *(uint8_t*)0x7fff001feda3 = t252;
    *(uint8_t*)0x7fff001feda2 = t253;
    *(uint8_t*)0x7fff001feda1 = t254;
    *(uint64_t*)0x7fff001feda0 = v2805;

    // 0x14163522b: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t255;
    *(uint8_t*)0x7fff001fed7e = t256;
    *(uint8_t*)0x7fff001fed7d = t257;
    *(uint8_t*)0x7fff001fed7c = t258;
    *(uint8_t*)0x7fff001fed7b = t259;
    *(uint8_t*)0x7fff001fed7a = t260;
    *(uint8_t*)0x7fff001fed79 = t261;
    *(uint64_t*)0x7fff001fed78 = v2818;

    // 0x141635237: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x60;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x4;
    *(uint64_t*)0x7fff001fed88 = v2831;

    // 0x141635243: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t262;
    *(uint8_t*)0x7fff001fedc6 = t263;
    *(uint8_t*)0x7fff001fedc5 = t264;
    *(uint8_t*)0x7fff001fedc4 = t265;
    *(uint8_t*)0x7fff001fedc3 = t266;
    *(uint8_t*)0x7fff001fedc2 = t267;
    *(uint8_t*)0x7fff001fedc1 = t268;
    *(uint64_t*)0x7fff001fedc0 = v2844;

    // 0x141635275: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x2551c2562ca4dbb4;

    // 0x14163528e: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xe107f460ff0dfbd2;

    // 0x141635294: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2915;

    // 0x1416352b0: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xf0;
    *(uint64_t*)0x7fff001fed90 = v2958;

    // 0x1416352bf: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x3d;
    *(uint64_t*)0x7fff001fed68 = v2971;

    // 0x1416352ce: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v2984;

    // 0x1416352da: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t269;
    *(uint8_t*)0x7fff001fee0e = t270;
    *(uint8_t*)0x7fff001fee0d = t271;
    *(uint8_t*)0x7fff001fee0c = t272;
    *(uint8_t*)0x7fff001fee0b = t273;
    *(uint8_t*)0x7fff001fee0a = t274;
    *(uint8_t*)0x7fff001fee09 = t275;
    *(uint64_t*)0x7fff001fee08 = v2997;

    // 0x1416352e6: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t276;
    *(uint8_t*)0x7fff001fed86 = t277;
    *(uint8_t*)0x7fff001fed85 = t278;
    *(uint8_t*)0x7fff001fed84 = t279;
    *(uint8_t*)0x7fff001fed83 = t280;
    *(uint8_t*)0x7fff001fed82 = t281;
    *(uint8_t*)0x7fff001fed81 = t282;
    *(uint64_t*)0x7fff001fed80 = v3010;

    // 0x1416352f5: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t283;
    *(uint8_t*)0x7fff001fed76 = t284;
    *(uint8_t*)0x7fff001fed75 = t285;
    *(uint8_t*)0x7fff001fed74 = t286;
    *(uint8_t*)0x7fff001fed73 = t287;
    *(uint8_t*)0x7fff001fed72 = t288;
    *(uint8_t*)0x7fff001fed71 = t289;
    *(uint64_t*)0x7fff001fed70 = v3023;

    // 0x14163530a: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x6eb1b9d697cc0e15;

    // 0x14163530d: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14163531e: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x6eb1b9d697cc0e16;

    // 0x14163537c: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x9c;
    *(uint8_t*)0x7fff001fee06 = 0x75;
    *(uint8_t*)0x7fff001fee05 = 0xb;
    *(uint8_t*)0x7fff001fee04 = 0xd2;
    *(uint8_t*)0x7fff001fee03 = 0xb1;
    *(uint8_t*)0x7fff001fee02 = 0x5c;
    *(uint8_t*)0x7fff001fee01 = 0xc9;
    *(uint64_t*)0x7fff001fee00 = v3121;

    // 0x141635389: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v2896;

    // 0x1416354b3: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t290;
    *(uint8_t*)0x7fff001fed9e = t291;
    *(uint8_t*)0x7fff001fed9d = t292;
    *(uint8_t*)0x7fff001fed9c = t293;
    *(uint8_t*)0x7fff001fed9b = t294;
    *(uint8_t*)0x7fff001fed9a = t295;
    *(uint8_t*)0x7fff001fed99 = t296;
    *(uint64_t*)0x7fff001fed98 = v3533;

    // 0x1416354ea: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x141635511: cmp r12, rcx
    *(bytes<0>*)<sym> = t297;

    // 0x141635540: mov qword ptr [rdi + r8], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v3285;

    // 0x141635547: and r8d, ebx
    *(bytes<0>*)<sym> = t298;

    // 0x14163554a: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t299;
    *(uint8_t*)0x7fff001fedbe = t300;
    *(uint8_t*)0x7fff001fedbd = t301;
    *(uint8_t*)0x7fff001fedbc = t302;
    *(uint8_t*)0x7fff001fedbb = t303;
    *(uint8_t*)0x7fff001fedba = t304;
    *(uint8_t*)0x7fff001fedb9 = t305;
    *(uint64_t*)0x7fff001fedb8 = v3721;

    // 0x1416355de: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3894;

    // 0x141635641: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x7ba4b874ee950341;

    // 0x141635676: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4073;

    // 0x141635684: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x4;
    *(uint8_t*)0x7fff001fedb6 = 0x14;
    *(uint8_t*)0x7fff001fedb5 = 0x75;
    *(uint8_t*)0x7fff001fedb4 = 0x93;
    *(uint8_t*)0x7fff001fedb3 = 0x72;
    *(uint8_t*)0x7fff001fedb2 = 0x81;
    *(uint8_t*)0x7fff001fedb1 = 0x9c;
    *(uint64_t*)0x7fff001fedb0 = v4102;

    // 0x141635764: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4366;

    // 0x1416357b1: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xe0440a8e62904400;

    // 0x1416357e3: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4516;

    // 0x1416357f1: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0xea;
    *(uint8_t*)0x7fff001fedce = 0x67;
    *(uint8_t*)0x7fff001fedcd = 0xef;
    *(uint8_t*)0x7fff001fedcc = 0x45;
    *(uint8_t*)0x7fff001fedcb = 0x32;
    *(uint8_t*)0x7fff001fedca = 0x43;
    *(uint8_t*)0x7fff001fedc9 = 0xc2;
    *(uint64_t*)0x7fff001fedc8 = v4547;

    // 0x141635917: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4889;

    // 0x14163597e: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4917;

    // 0x141635996: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t306;
    *(uint8_t*)0x7fff001fee26 = t307;
    *(uint8_t*)0x7fff001fee25 = t308;
    *(uint8_t*)0x7fff001fee24 = t309;
    *(uint8_t*)0x7fff001fee23 = t310;
    *(uint8_t*)0x7fff001fee22 = t311;
    *(uint8_t*)0x7fff001fee21 = t312;
    *(uint64_t*)0x7fff001fee20 = v5065;

    // 0x1416359cf: and r13d, 0x1758ee
    *(bytes<0>*)<sym> = t313;

    // 0x1416359db: cmp rcx, rsi
    *(bytes<0>*)<sym> = t314;

    // 0x1416359e2: or edi, r13d
    *(bytes<0>*)<sym> = t315;

    // 0x1416359e5: cmp rsi, rdx
    *(bytes<0>*)<sym> = t316;

    // 0x1416359e8: adc eax, 0
    *(bytes<0>*)<sym> = t317;

    // 0x1416359eb: sub eax, edi
    *(bytes<0>*)<sym> = t318;

    // 0x1416359ed: add eax, 0xbac77
    *(bytes<0>*)<sym> = t319;

    // 0x141635a58: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t320;
    *(uint8_t*)0x7fff001fee0e = t321;
    *(uint8_t*)0x7fff001fee0d = t322;
    *(uint8_t*)0x7fff001fee0c = t323;
    *(uint8_t*)0x7fff001fee0b = t324;
    *(uint8_t*)0x7fff001fee0a = t325;
    *(uint8_t*)0x7fff001fee09 = t326;
    *(uint64_t*)0x7fff001fee08 = v5369;

    // 0x141635b1f: cmp rbx, r9
    *(bytes<0>*)<sym> = v5443;

    // 0x141635b25: cmp rax, r9
    *(bytes<0>*)<sym> = v5578;

    // 0x141635b3e: cmp r10, rcx
    *(bytes<0>*)<sym> = v5596;

    // 0x141635b46: cmp r10, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141635b56: mov qword ptr [rbx], rax
    *(uint8_t*)0x7fff001fee47 = t327;
    *(uint8_t*)0x7fff001fee46 = t328;
    *(uint8_t*)0x7fff001fee45 = t329;
    *(uint8_t*)0x7fff001fee44 = t330;
    *(uint8_t*)0x7fff001fee43 = t331;
    *(uint8_t*)0x7fff001fee42 = t332;
    *(uint8_t*)0x7fff001fee41 = t333;
    *(uint64_t*)0x7fff001fee40 = v5723;

    // 0x141635b5d: mov qword ptr [rbx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t334;
    *(uint8_t*)0x7fff001fee4e = t335;
    *(uint8_t*)0x7fff001fee4d = t336;
    *(uint8_t*)0x7fff001fee4c = t337;
    *(uint8_t*)0x7fff001fee4b = t338;
    *(uint8_t*)0x7fff001fee4a = t339;
    *(uint8_t*)0x7fff001fee49 = t340;
    *(uint64_t*)0x7fff001fee48 = v5736;

    // 0x141635ba4: mov qword ptr [rbx + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t341;
    *(uint8_t*)0x7fff001fee76 = t342;
    *(uint8_t*)0x7fff001fee75 = t343;
    *(uint8_t*)0x7fff001fee74 = t344;
    *(uint8_t*)0x7fff001fee73 = t345;
    *(uint8_t*)0x7fff001fee72 = t346;
    *(uint8_t*)0x7fff001fee71 = t347;
    *(uint64_t*)0x7fff001fee70 = v5842;

    // 0x141635be8: mov qword ptr [rbx + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v5912;

    // 0x141635c0e: mov qword ptr [rbx + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v5954;

    // 0x141635c38: mov qword ptr [rbx + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t348;
    *(uint8_t*)0x7fff001fef66 = t349;
    *(uint8_t*)0x7fff001fef65 = t350;
    *(uint8_t*)0x7fff001fef64 = t351;
    *(uint8_t*)0x7fff001fef63 = t352;
    *(uint8_t*)0x7fff001fef62 = t353;
    *(uint8_t*)0x7fff001fef61 = t354;
    *(uint64_t*)0x7fff001fef60 = v5985;

    // 0x141635cb3: mov qword ptr [rbx + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = t355;
    *(uint8_t*)0x7fff001fefb6 = t356;
    *(uint8_t*)0x7fff001fefb5 = t357;
    *(uint8_t*)0x7fff001fefb4 = t358;
    *(uint8_t*)0x7fff001fefb3 = t359;
    *(uint8_t*)0x7fff001fefb2 = t360;
    *(uint8_t*)0x7fff001fefb1 = t361;
    *(uint64_t*)0x7fff001fefb0 = v6108;

    // 0x141635d07: mov qword ptr [rbx + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t362;
    *(uint8_t*)0x7fff001fefde = t363;
    *(uint8_t*)0x7fff001fefdd = t364;
    *(uint8_t*)0x7fff001fefdc = t365;
    *(uint8_t*)0x7fff001fefdb = t366;
    *(uint8_t*)0x7fff001fefda = t367;
    *(uint8_t*)0x7fff001fefd9 = t368;
    *(uint64_t*)0x7fff001fefd8 = v6211;

    // 0x14047e561: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0xe5;
    *(uint64_t*)0x7fff001fee38 = 0x14047e566;

    // 0x14047e56e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0xe5;
    *(uint64_t*)0x7fff001feff8 = 0x14047e572;

    // 0x1902: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
