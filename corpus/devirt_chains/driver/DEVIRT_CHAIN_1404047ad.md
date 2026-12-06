# Devirtualized pseudocode — chain driver_1404047ad

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404047ad` |
| seed | `0x9322806c2da05cb` |
| insns_emulated | `3306` |
| expected_insns | `683` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x3921e7ef7c9a5dd0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 663 |
| raw mem_writes | 6000 |
| stmts after lifting | 1625 |
| constant-only writes before fold | 932 |
| constant-only writes after fold  | 932 |
| byte-stores coalesced | 81 |
| stmts killed by DCE | 418 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.43 |

## Final register state (meta.final_regs)

```
   rax = 0x3921e7ef7c9a49ce
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x3921e7ef7c9a5dd2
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
   t49 = (v4262 + v4224)
   t50 = (v4455 - v4462)
   t51 = (v4478 + v4470)
   t52 = (v4518 ^ v4516)
   t53 = (v4520 * v4516)
   t54 = (v4531 >> 0x3c)
   t55 = (v4540 >> 0x20)
   t56 = (v4542 >> (zext<64>(extract<7:0>(v4533)) & 0x3f))
   t57 = (v4558 ^ v4556)
   t58 = (v4560 * v4556)
   t59 = (v4571 >> 0x3c)
   t60 = (v4580 >> 0x20)
   t61 = (v4582 >> (zext<64>(extract<7:0>(v4573)) & 0x3f))
   t62 = (v4549 ^ v4527)
   t63 = (v4596 * v4516)
   t64 = (v4589 ^ v4567)
   t65 = (v4607 * v4556)
   t66 = (v4614 ^ v4603)
   t67 = (v4625 ^ v4618)
   t68 = (v4636 ^ v4634)
   t69 = (v4638 * v4634)
   t70 = (v4649 >> 0x3c)
   t71 = (v4658 >> 0x20)
   t72 = (v4660 >> (zext<64>(extract<7:0>(v4651)) & 0x3f))
   t73 = (v4667 ^ v4645)
   t74 = (v4674 * v4634)
   t75 = (v4681 ^ v4603)
   t76 = (v4692 ^ v4685)
   t77 = (v4710 - v4506)
   t78 = (v4694 | v4627)
   t79 = concat(extract<63:8>(v4627), ((v4753 == 1) ? 0x1 : 0x0))
   t80 = (v4759 ^ v4757)
   t81 = (v4761 * v4757)
   t82 = (v4772 >> 0x3c)
   t83 = (v4781 >> 0x20)
   t84 = (v4783 >> (zext<64>(extract<7:0>(v4774)) & 0x3f))
   t85 = (v4790 ^ v4768)
   t86 = (v4879 * v4757)
   t87 = concat(extract<63:8>(v4627), (((v4753 == 1) ? 0x1 : 0x0) & 0x1))
   t88 = (v4886 ^ v4603)
   t89 = concat(0x0, ((v4919 == 1) ? 0x1 : 0x0))
   t90 = (v4514 ^ v4925)
   t91 = (v4927 * v4925)
   t92 = (v4938 >> 0x3c)
   t93 = (v4947 >> 0x20)
   t94 = (v4949 >> (zext<64>(extract<7:0>(v4940)) & 0x3f))
   t95 = zext<?>(v4964)
   t96 = zext<?>(v4967)
   t97 = (v4956 ^ v4934)
   t98 = (v4988 * v4925)
   t99 = (v4995 ^ v4603)
  t100 = (v5006 - v4506)
  t101 = (v5008 - v5016)
  t102 = (v5068 + v5018)
  t103 = (v5070 * v4975)
  t104 = (v5016 + v5223)
  t105 = (v5240 + v4506)
  t106 = (v5252 - v5242)
  t107 = (v5439 - v4506)
  t108 = (v5441 - v4733)
  t109 = (v5449 - v5223)
  t110 = (v5457 - v5275)
  t111 = (v5473 + v5465)
  t112 = (v5242 + v4797)
  t113 = (v5483 + v5275)
  t114 = (v5499 + v5491)
  t115 = (v5523 - v5521)
  t116 = (v5533 | v4968)
  t117 = (v5553 | v5555)
  t118 = (v5566 | v5535)
  t119 = (v5525 * v5573)
  t120 = (v4849 - v5521)
  t121 = (v5580 + v5521)
  t122 = (v5584 - v5580)
  t123 = (v5611 + v5592)
  t124 = concat(extract<63:8>(v5223), 0x1)
  t125 = (v5706 * v5555)
  t126 = (v5718 + v5714)
  t127 = concat(extract<63:8>(v5223), 0x0)
  t128 = (v5714 - v5728)
  t129 = (v5754 + v5746)
  t130 = (v5756 * v5764)
  t131 = (v5764 | v5604)
  t132 = (v5779 * (v4823 - v5636))
  t133 = (v5786 + v4851)
  t134 = (v5813 * v5573)
  t135 = (v5811 + v5821)
  t136 = (v5833 - v5821)
  t137 = (v5843 + v5825)
  t138 = (v5938 + v4999)
  t139 = (v5940 * v4968)
  t140 = (v5966 + v5948)
  t141 = (v5995 * v5993)
  t142 = (v5746 - v5766)
  t143 = (v5993 + v6001)
  t144 = (v6001 - v6017)
  t145 = (v6029 + v6021)
  t146 = (v5997 + v5952)
  t147 = (v6043 + v5728)
  t148 = (v6051 + v5766)
  t149 = (v6059 + v6017)
  t150 = (v6083 + v6075)
  t151 = (v6085 + v5513)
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
  t236 = extract<63:56>(v3628)
  t237 = extract<55:48>(v3628)
  t238 = extract<47:40>(v3628)
  t239 = extract<39:32>(v3628)
  t240 = extract<31:24>(v3628)
  t241 = extract<23:16>(v3628)
  t242 = extract<15:8>(v3628)
  t243 = (v3971 - v3978)
  t244 = (extract<31:0>(v3990) & extract<31:0>(v3918))
  t245 = extract<63:56>(v3993)
  t246 = extract<55:48>(v3993)
  t247 = extract<47:40>(v3993)
  t248 = extract<39:32>(v3993)
  t249 = extract<31:24>(v3992)
  t250 = extract<23:16>(v3992)
  t251 = extract<15:8>(v3992)
  t252 = extract<63:56>(v4733)
  t253 = extract<55:48>(v4733)
  t254 = extract<47:40>(v4733)
  t255 = extract<39:32>(v4733)
  t256 = extract<31:24>(v4733)
  t257 = extract<23:16>(v4733)
  t258 = extract<15:8>(v4733)
  t259 = extract<63:56>(v4810)
  t260 = extract<55:48>(v4810)
  t261 = extract<47:40>(v4810)
  t262 = extract<39:32>(v4810)
  t263 = extract<31:24>(v4810)
  t264 = extract<23:16>(v4810)
  t265 = extract<15:8>(v4810)
  t266 = extract<63:56>(v4823)
  t267 = extract<55:48>(v4823)
  t268 = extract<47:40>(v4823)
  t269 = extract<39:32>(v4823)
  t270 = extract<31:24>(v4823)
  t271 = extract<23:16>(v4823)
  t272 = extract<15:8>(v4823)
  t273 = (v4897 - v4904)
  t274 = (((v4753 == 1) ? 0x1 : 0x0) & 0x1)
  t275 = zext<?>(v4963)
  t276 = (extract<31:0>(v4923) & v4964)
  t277 = extract<63:56>(v4968)
  t278 = extract<55:48>(v4968)
  t279 = extract<47:40>(v4968)
  t280 = extract<39:32>(v4968)
  t281 = extract<31:24>(v4967)
  t282 = extract<23:16>(v4967)
  t283 = extract<15:8>(v4967)
  t284 = extract<63:56>(v5535)
  t285 = extract<55:48>(v5535)
  t286 = extract<47:40>(v5535)
  t287 = extract<39:32>(v5535)
  t288 = extract<31:24>(v5535)
  t289 = extract<23:16>(v5535)
  t290 = extract<15:8>(v5535)
  t291 = extract<63:56>((v4823 - v5636))
  t292 = extract<55:48>((v4823 - v5636))
  t293 = extract<47:40>((v4823 - v5636))
  t294 = extract<39:32>((v4823 - v5636))
  t295 = extract<31:24>((v4823 - v5636))
  t296 = extract<23:16>((v4823 - v5636))
  t297 = extract<15:8>((v4823 - v5636))
  t298 = (v4823 - v5636)
  t299 = extract<63:56>(v5513)
  t300 = extract<55:48>(v5513)
  t301 = extract<47:40>(v5513)
  t302 = extract<39:32>(v5513)
  t303 = extract<31:24>(v5513)
  t304 = extract<23:16>(v5513)
  t305 = extract<15:8>(v5513)
  t306 = extract<63:56>(v5615)
  t307 = extract<55:48>(v5615)
  t308 = extract<47:40>(v5615)
  t309 = extract<39:32>(v5615)
  t310 = extract<31:24>(v5615)
  t311 = extract<23:16>(v5615)
  t312 = extract<15:8>(v5615)
  t313 = extract<63:56>(v5790)
  t314 = extract<55:48>(v5790)
  t315 = extract<47:40>(v5790)
  t316 = extract<39:32>(v5790)
  t317 = extract<31:24>(v5790)
  t318 = extract<23:16>(v5790)
  t319 = extract<15:8>(v5790)
  t320 = extract<63:56>(v5847)
  t321 = extract<55:48>(v5847)
  t322 = extract<47:40>(v5847)
  t323 = extract<39:32>(v5847)
  t324 = extract<31:24>(v5847)
  t325 = extract<23:16>(v5847)
  t326 = extract<15:8>(v5847)
  t327 = extract<63:56>(v5974)
  t328 = extract<55:48>(v5974)
  t329 = extract<47:40>(v5974)
  t330 = extract<39:32>(v5974)
  t331 = extract<31:24>(v5974)
  t332 = extract<23:16>(v5974)
  t333 = extract<15:8>(v5974)
  t334 = extract<7:0>(v6159)
  t335 = (0x2 * extract<7:0>(v6159))
  t336 = (0x3 * extract<7:0>(v6159))
  t337 = (0x4 * extract<7:0>(v6159))
  t338 = (0x5 * extract<7:0>(v6159))
  t339 = (0x6 * extract<7:0>(v6159))
  t340 = (0x7 * extract<7:0>(v6159))
  t341 = (0x8 * extract<7:0>(v6159))
  t342 = (0x9 * extract<7:0>(v6159))
  t343 = (0xa * extract<7:0>(v6159))
  t344 = (0xb * extract<7:0>(v6159))
  t345 = (0xc * extract<7:0>(v6159))
  t346 = (0xd * extract<7:0>(v6159))
  t347 = (0xe * extract<7:0>(v6159))
  t348 = (0xf * extract<7:0>(v6159))
  t349 = (0x10 * extract<7:0>(v6159))
  t350 = (0x11 * extract<7:0>(v6159))
  t351 = (0x12 * extract<7:0>(v6159))
  t352 = (0x13 * extract<7:0>(v6159))
  t353 = (0x14 * extract<7:0>(v6159))
  t354 = (0x15 * extract<7:0>(v6159))
  t355 = (0x16 * extract<7:0>(v6159))
  t356 = (0x17 * extract<7:0>(v6159))
  t357 = (0x18 * extract<7:0>(v6159))
  t358 = (0x19 * extract<7:0>(v6159))
  t359 = (0x1a * extract<7:0>(v6159))
  t360 = (0x1b * extract<7:0>(v6159))
  t361 = (0x1c * extract<7:0>(v6159))
  t362 = (0x1d * extract<7:0>(v6159))
  t363 = (0x1e * extract<7:0>(v6159))
  t364 = (0x1f * extract<7:0>(v6159))
  t365 = (0x20 * extract<7:0>(v6159))
  t366 = (0x21 * extract<7:0>(v6159))
  t367 = (0x22 * extract<7:0>(v6159))
  t368 = (0x23 * extract<7:0>(v6159))
  t369 = (0x24 * extract<7:0>(v6159))
  t370 = (0x25 * extract<7:0>(v6159))
  t371 = (0x26 * extract<7:0>(v6159))
  t372 = (0x27 * extract<7:0>(v6159))
  t373 = (0x28 * extract<7:0>(v6159))
  t374 = (0x29 * extract<7:0>(v6159))
  t375 = (0x2a * extract<7:0>(v6159))
  t376 = (0x2b * extract<7:0>(v6159))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141761561: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140b05bd0: mov rbp, rsp
    rbp = v2783;

    // 0x140b05bde: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x140b05be6: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x140b05bee: mov rsi, qword ptr [r12 + 0x1a0]
    rsi = v2744;

    // 0x140b05c49: imul rdx, rdi
    rdx = v2906;

    // 0x140b05c84: imul rsi, rdi
    rsi = v2975;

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

    // 0x140b05f32: imul rax, qword ptr [rbp - 0x68]
    rax = v3890;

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

    // 0x140b0606e: imul rdi, rcx
    rdi = v4254;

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
    rdi = t49;

    // 0x140b06109: sub r11, rdi
    r11 = t50;

    // 0x140b06116: add r12, r11
    r12 = t51;

    // 0x140b0612a: mov r15, r13
    r15 = v4228;

    // 0x140b06131: add r12, rdi
    r12 = v4462;

    // 0x140b06134: mov rdx, qword ptr [r14 + 0xe8]
    rdx = v2051;

    // 0x140b06145: mov r8, rdx
    r8 = v4514;

    // 0x140b06148: xor r8, rdi
    r8 = t52;

    // 0x140b0614b: imul r8, rdi
    r8 = t53;

    // 0x140b0614f: mov rcx, r8
    rcx = v4527;

    // 0x140b06152: shr rcx, 0x3c
    rcx = t54;

    // 0x140b06156: mov r13, r8
    r13 = v4527;

    // 0x140b06159: shr r13, 0x20
    r13 = t55;

    // 0x140b0615d: shr r13, cl
    r13 = t56;

    // 0x140b0616a: mov r10, rdx
    r10 = v4514;

    // 0x140b0616d: xor r10, r9
    r10 = t57;

    // 0x140b06170: imul r10, r9
    r10 = t58;

    // 0x140b06174: mov rcx, r10
    rcx = v4567;

    // 0x140b06177: shr rcx, 0x3c
    rcx = t59;

    // 0x140b0617b: mov r11, r10
    r11 = v4567;

    // 0x140b0617e: shr r11, 0x20
    r11 = t60;

    // 0x140b06182: shr r11, cl
    r11 = t61;

    // 0x140b06185: xor r13, r8
    r13 = t62;

    // 0x140b06188: imul r13, rdi
    r13 = t63;

    // 0x140b0618c: xor r11, r10
    r11 = t64;

    // 0x140b0618f: imul r11, r9
    r11 = t65;

    // 0x140b06193: xor r11, r13
    r11 = t66;

    // 0x140b061a0: xor rdi, r11
    rdi = t67;

    // 0x140b061ad: mov r9, rdx
    r9 = v4514;

    // 0x140b061b0: xor r9, r8
    r9 = t68;

    // 0x140b061b3: imul r9, r8
    r9 = t69;

    // 0x140b061b7: mov rcx, r9
    rcx = v4645;

    // 0x140b061ba: shr rcx, 0x3c
    rcx = t70;

    // 0x140b061be: mov r10, r9
    r10 = v4645;

    // 0x140b061c1: shr r10, 0x20
    r10 = t71;

    // 0x140b061c5: shr r10, cl
    r10 = t72;

    // 0x140b061c8: xor r10, r9
    r10 = t73;

    // 0x140b061cb: imul r10, r8
    r10 = t74;

    // 0x140b061cf: xor r10, r13
    r10 = t75;

    // 0x140b061dc: xor rcx, r10
    rcx = t76;

    // 0x140b061ef: sub r9, r12
    r9 = t77;

    // 0x140b061fa: imul r9, r8
    r9 = v4712;

    // 0x140b06202: or rcx, rdi
    rcx = t78;

    // 0x140b06205: sete dil
    rdi = t79;

    // 0x140b06213: mov r9, rdx
    r9 = v4514;

    // 0x140b06216: xor r9, r8
    r9 = t80;

    // 0x140b06219: imul r9, r8
    r9 = t81;

    // 0x140b0621d: mov rcx, r9
    rcx = v4768;

    // 0x140b06220: shr rcx, 0x3c
    rcx = t82;

    // 0x140b06224: mov r10, r9
    r10 = v4768;

    // 0x140b06227: shr r10, 0x20
    r10 = t83;

    // 0x140b0622b: shr r10, cl
    r10 = t84;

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
    r10 = t85;

    // 0x140b06277: imul r10, r8
    r10 = t86;

    // 0x140b0627b: and dil, sil
    rdi = t87;

    // 0x140b0627e: xor r10, r13
    r10 = t88;

    // 0x140b06290: sete cl
    rcx = t89;

    // 0x140b06293: mov rsi, rcx
    rsi = v4921;

    // 0x140b062a0: xor rdx, rax
    rdx = t90;

    // 0x140b062a3: imul rdx, rax
    rdx = t91;

    // 0x140b062a7: mov rcx, rdx
    rcx = v4934;

    // 0x140b062aa: shr rcx, 0x3c
    rcx = t92;

    // 0x140b062ae: mov r14, rdx
    r14 = v4934;

    // 0x140b062b1: shr r14, 0x20
    r14 = t93;

    // 0x140b062b5: shr r14, cl
    r14 = t94;

    // 0x140b062b8: movzx ecx, dil
    rcx = t95;

    // 0x140b062bc: and esi, ecx
    rsi = t96;

    // 0x140b062be: mov r8, rsi
    r8 = v4968;

    // 0x140b062c5: xor r14, rdx
    r14 = t97;

    // 0x140b062c8: imul r14, rax
    r14 = t98;

    // 0x140b062cc: xor r14, r13
    r14 = t99;

    // 0x140b062cf: mov rdx, r14
    rdx = v4999;

    // 0x140b062d2: sub rdx, r12
    rdx = t100;

    // 0x140b062d5: mov r10, qword ptr [rbp - 0x30]
    r10 = v4733;

    // 0x140b062d9: sub rdx, r10
    rdx = t101;

    // 0x140b062e6: mov r9, qword ptr [rbp - 0x28]
    r9 = v4126;

    // 0x140b062ea: mov rdi, r9
    rdi = v5028;

    // 0x140b062ed: xor rdi, rax
    rdi = v5026;

    // 0x140b062f4: mov rcx, rdi
    rcx = v5039;

    // 0x140b062fb: mov rsi, rdi
    rsi = v5039;

    // 0x140b0630f: add rbx, rdx
    rbx = t102;

    // 0x140b06323: mov rdi, r9
    rdi = v5028;

    // 0x140b06326: xor rdi, rax
    rdi = v5089;

    // 0x140b0632d: mov rcx, rdi
    rcx = v5100;

    // 0x140b06334: mov rdx, rdi
    rdx = v5100;

    // 0x140b06352: mov rdi, r9
    rdi = v5028;

    // 0x140b06355: xor rdi, rax
    rdi = v5147;

    // 0x140b0635c: mov rcx, rdi
    rcx = v5158;

    // 0x140b06363: mov r9, rdi
    r9 = v5158;

    // 0x140b06391: imul rbx, r8
    rbx = t103;

    // 0x140b06395: mov rax, qword ptr [rbp - 0x20]
    rax = v2820;

    // 0x140b0639c: mov rax, qword ptr [rbp - 0x68]
    rax = v2935;

    // 0x140b063a3: lea rdi, [r10 + rbx]
    rdi = t104;

    // 0x140b063a7: add rdi, r12
    rdi = t105;

    // 0x140b063b4: mov r10, r11
    r10 = v5250;

    // 0x140b063b7: sub r10, rdi
    r10 = t106;

    // 0x140b063c2: imul r10, rdx
    r10 = v5254;

    // 0x140b063da: mov r8, qword ptr [rbp - 0x28]
    r8 = v4126;

    // 0x140b063de: mov rdx, r8
    rdx = v5297;

    // 0x140b063e1: xor rdx, r9
    rdx = v5295;

    // 0x140b063e8: mov rcx, rdx
    rcx = v5308;

    // 0x140b063ef: mov rax, rdx
    rax = v5308;

    // 0x140b06428: xor r8, rax
    r8 = v5383;

    // 0x140b0642f: mov rcx, r8
    rcx = v5392;

    // 0x140b06436: mov r13, r8
    r13 = v5392;

    // 0x140b0644a: mov rax, r13
    rax = v5432;

    // 0x140b0644d: sub rax, r12
    rax = t107;

    // 0x140b06450: sub rax, qword ptr [rbp - 0x30]
    rax = t108;

    // 0x140b06454: sub rax, rbx
    rax = t109;

    // 0x140b06457: sub rax, r10
    rax = t110;

    // 0x140b06464: add rdx, rax
    rdx = t111;

    // 0x140b06467: add rdi, qword ptr [rbp - 0x58]
    rdi = t112;

    // 0x140b0646b: add rdi, r10
    rdi = t113;

    // 0x140b06478: add rcx, rdi
    rcx = t114;

    // 0x140b0647f: add rcx, rdx
    rcx = v5501;

    // 0x140b06482: mov rax, qword ptr [rbp - 0xa8]
    rax = v3628;

    // 0x140b06489: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4810;

    // 0x140b0648d: sub rdi, rax
    rdi = t115;

    // 0x140b06490: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4720;

    // 0x140b06494: or rdx, qword ptr [rbp - 0x38]
    rdx = t116;

    // 0x140b0649c: mov r8, qword ptr [rbp - 0x60]
    r8 = v4234;

    // 0x140b064a0: mov r10, qword ptr [rbp - 0x90]
    r10 = v3993;

    // 0x140b064a7: or r8, r10
    r8 = t117;

    // 0x140b064aa: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4426;

    // 0x140b064ae: or r8, rsi
    r8 = v5557;

    // 0x140b064b1: or r8, rdx
    r8 = t118;

    // 0x140b064b4: imul rdi, r8
    rdi = t119;

    // 0x140b064b8: sub r15, rax
    r15 = t120;

    // 0x140b064bb: lea rdx, [rdi + rax]
    rdx = t121;

    // 0x140b064bf: sub r15, rdi
    r15 = t122;

    // 0x140b064c2: mov rax, r9
    rax = v5376;

    // 0x140b064c5: or rax, qword ptr [rbp - 0x18]
    rax = v5262;

    // 0x140b064c9: imul r15, rax
    r15 = v5594;

    // 0x140b064cd: add r15, rdx
    r15 = t123;

    // 0x140b064d0: mov r12, qword ptr [rbp - 0x88]
    r12 = v4362;

    // 0x140b064de: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2820;

    // 0x140b064e4: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4851;

    // 0x140b064fa: mov r12, qword ptr [rbp - 0x40]
    r12 = v2673;

    // 0x140b06507: setne bl
    rbx = t124;

    // 0x140b0650a: mov r15, rsi
    r15 = v5564;

    // 0x140b0650d: or r15, qword ptr [rbp - 0x60]
    r15 = v4234;

    // 0x140b06518: imul r11, r10
    r11 = t125;

    // 0x140b06526: add rsi, r11
    rsi = t126;

    // 0x140b06529: imul r15, rsi
    r15 = v5720;

    // 0x140b0652d: or bl, dil
    rbx = t124;

    // 0x140b06530: and bl, dl
    rbx = t127;

    // 0x140b06532: sub r11, r15
    r11 = t128;

    // 0x140b0653f: add rdx, r11
    rdx = t129;

    // 0x140b06542: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5535;

    // 0x140b06546: imul rdx, rsi
    rdx = t130;

    // 0x140b0654a: or rsi, rax
    rsi = t131;

    // 0x140b06550: or rsi, rdi
    rsi = v5770;

    // 0x140b06553: imul rsi, qword ptr [rbp - 0x50]
    rsi = t132;

    // 0x140b06558: add rsi, qword ptr [rbp - 0x48]
    rsi = t133;

    // 0x140b06561: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4126;

    // 0x140b06565: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v3243;

    // 0x140b0656f: imul rsi, r8
    rsi = t134;

    // 0x140b06573: add rdi, rsi
    rdi = t135;

    // 0x140b06576: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3603;

    // 0x140b0657d: sub r8, rsi
    r8 = t136;

    // 0x140b06580: imul r8, rax
    r8 = v5835;

    // 0x140b06584: add r8, rdi
    r8 = t137;

    // 0x140b0659d: mov rbx, qword ptr [rbp - 0x58]
    rbx = v4797;

    // 0x140b065a1: mov rsi, rbx
    rsi = v5875;

    // 0x140b065c8: add rsi, rdi
    rsi = v5907;

    // 0x140b065dd: add rax, r14
    rax = t138;

    // 0x140b065e0: imul rax, qword ptr [rbp - 0x38]
    rax = t139;

    // 0x140b065e5: mov r8, qword ptr [rbp - 0x80]
    r8 = v4836;

    // 0x140b065e9: mov rdi, rbx
    rdi = v5875;

    // 0x140b065fc: add rsi, rax
    rsi = t140;

    // 0x140b06611: mov rsi, r10
    rsi = v5555;

    // 0x140b06614: imul rsi, rax
    rsi = t141;

    // 0x140b06618: sub r11, rdx
    r11 = t142;

    // 0x140b0661b: add rax, r11
    rax = t143;

    // 0x140b0661e: imul rax, qword ptr [rbp - 0x18]
    rax = v6009;

    // 0x140b06623: sub r11, rax
    r11 = t144;

    // 0x140b06630: add rdi, r11
    rdi = t145;

    // 0x140b06637: add rsi, r8
    rsi = t146;

    // 0x140b0663a: add rsi, r15
    rsi = t147;

    // 0x140b0663d: add rsi, rdx
    rsi = t148;

    // 0x140b06640: add rsi, rax
    rsi = t149;

    // 0x140b06643: add rsi, rdi
    rsi = v6067;

    // 0x140b06650: add rax, rsi
    rax = t150;

    // 0x140b06653: add rax, rcx
    rax = t151;

    // 0x140b0665d: pop rbp
    rbp = v2057;

    // 0x14038d773: mov rsp, r12
    rsp = v5671;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5615;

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
    r14 = v5790;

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
    rax = v5847;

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

    // 0x14038d783: call qword ptr [rsp + 8]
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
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

    // 0x1404047c4: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141761572: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141761580: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141761595: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x140b05bcf: push rbp
    *(uint8_t*)0x7fff001fee37 = t208;
    *(uint8_t*)0x7fff001fee36 = t209;
    *(uint8_t*)0x7fff001fee35 = t210;
    *(uint8_t*)0x7fff001fee34 = t211;
    *(uint8_t*)0x7fff001fee33 = t212;
    *(uint8_t*)0x7fff001fee32 = t213;
    *(uint8_t*)0x7fff001fee31 = t214;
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
    *(bytes<0>*)<sym> = 0x90b3fe174788223d;

    // 0x140b05c10: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140b05c20: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x90b3fe174788223e;

    // 0x140b05c23: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0xfa;
    *(uint8_t*)0x7fff001fee16 = 0x8f;
    *(uint8_t*)0x7fff001fee15 = 0xbd;
    *(uint8_t*)0x7fff001fee14 = 0x4a;
    *(uint8_t*)0x7fff001fee13 = 0xbd;
    *(uint8_t*)0x7fff001fee12 = 0x71;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v2820;

    // 0x140b05c2b: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2873;

    // 0x140b05c59: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x226af2a24885fe76;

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
    *(uint8_t*)0x7fff001fed8f = t236;
    *(uint8_t*)0x7fff001fed8e = t237;
    *(uint8_t*)0x7fff001fed8d = t238;
    *(uint8_t*)0x7fff001fed8c = t239;
    *(uint8_t*)0x7fff001fed8b = t240;
    *(uint8_t*)0x7fff001fed8a = t241;
    *(uint8_t*)0x7fff001fed89 = t242;
    *(uint64_t*)0x7fff001fed88 = v3628;

    // 0x140b05f7c: cmp r11, rcx
    *(bytes<0>*)<sym> = t243;

    // 0x140b05f87: and ecx, edi
    *(bytes<0>*)<sym> = t244;

    // 0x140b05f8c: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t245;
    *(uint8_t*)0x7fff001feda6 = t246;
    *(uint8_t*)0x7fff001feda5 = t247;
    *(uint8_t*)0x7fff001feda4 = t248;
    *(uint8_t*)0x7fff001feda3 = t249;
    *(uint8_t*)0x7fff001feda2 = t250;
    *(uint8_t*)0x7fff001feda1 = t251;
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
    *(bytes<0>*)<sym> = 0x4774d354424ba796;

    // 0x140b061f6: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v4720;

    // 0x140b061fe: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = t252;
    *(uint8_t*)0x7fff001fee06 = t253;
    *(uint8_t*)0x7fff001fee05 = t254;
    *(uint8_t*)0x7fff001fee04 = t255;
    *(uint8_t*)0x7fff001fee03 = t256;
    *(uint8_t*)0x7fff001fee02 = t257;
    *(uint8_t*)0x7fff001fee01 = t258;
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
    *(uint8_t*)0x7fff001fedc7 = t259;
    *(uint8_t*)0x7fff001fedc6 = t260;
    *(uint8_t*)0x7fff001fedc5 = t261;
    *(uint8_t*)0x7fff001fedc4 = t262;
    *(uint8_t*)0x7fff001fedc3 = t263;
    *(uint8_t*)0x7fff001fedc2 = t264;
    *(uint8_t*)0x7fff001fedc1 = t265;
    *(uint64_t*)0x7fff001fedc0 = v4810;

    // 0x140b06241: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = t266;
    *(uint8_t*)0x7fff001fede6 = t267;
    *(uint8_t*)0x7fff001fede5 = t268;
    *(uint8_t*)0x7fff001fede4 = t269;
    *(uint8_t*)0x7fff001fede3 = t270;
    *(uint8_t*)0x7fff001fede2 = t271;
    *(uint8_t*)0x7fff001fede1 = t272;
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
    *(uint8_t*)0x7fff001fedef = 0x1d;
    *(uint8_t*)0x7fff001fedee = 0x7a;
    *(uint8_t*)0x7fff001feded = 0x31;
    *(uint8_t*)0x7fff001fedec = 0x18;
    *(uint8_t*)0x7fff001fedeb = 0xf1;
    *(uint8_t*)0x7fff001fedea = 0x3a;
    *(uint8_t*)0x7fff001fede9 = 0x46;
    *(uint64_t*)0x7fff001fede8 = v4851;

    // 0x140b06270: mov qword ptr [rcx + r11], rax
    *(uint8_t*)0x7fff001ff00f = 0x39;
    *(uint8_t*)0x7fff001ff00e = 0x21;
    *(uint8_t*)0x7fff001ff00d = 0xe7;
    *(uint8_t*)0x7fff001ff00c = 0xef;
    *(uint8_t*)0x7fff001ff00b = 0x7c;
    *(uint8_t*)0x7fff001ff00a = 0x9a;
    *(uint8_t*)0x7fff001ff009 = 0x49;
    *(uint64_t*)0x7fff001ff008 = v3896;

    // 0x140b0628d: cmp r10, rax
    *(bytes<0>*)<sym> = t273;

    // 0x140b062b8: movzx ecx, dil
    *(bytes<0>*)<sym> = t274;
    *(bytes<0>*)<sym> = t275;

    // 0x140b062bc: and esi, ecx
    *(bytes<0>*)<sym> = t276;

    // 0x140b062c1: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t277;
    *(uint8_t*)0x7fff001fedfe = t278;
    *(uint8_t*)0x7fff001fedfd = t279;
    *(uint8_t*)0x7fff001fedfc = t280;
    *(uint8_t*)0x7fff001fedfb = t281;
    *(uint8_t*)0x7fff001fedfa = t282;
    *(uint8_t*)0x7fff001fedf9 = t283;
    *(uint64_t*)0x7fff001fedf8 = v4968;

    // 0x140b063be: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5262;

    // 0x140b06410: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xdb61d53dafb554af;

    // 0x140b06498: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t284;
    *(uint8_t*)0x7fff001fee26 = t285;
    *(uint8_t*)0x7fff001fee25 = t286;
    *(uint8_t*)0x7fff001fee24 = t287;
    *(uint8_t*)0x7fff001fee23 = t288;
    *(uint8_t*)0x7fff001fee22 = t289;
    *(uint8_t*)0x7fff001fee21 = t290;
    *(uint64_t*)0x7fff001fee20 = v5535;

    // 0x140b064e8: sub qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t291;
    *(uint8_t*)0x7fff001fede6 = t292;
    *(uint8_t*)0x7fff001fede5 = t293;
    *(uint8_t*)0x7fff001fede4 = t294;
    *(uint8_t*)0x7fff001fede3 = t295;
    *(uint8_t*)0x7fff001fede2 = t296;
    *(uint8_t*)0x7fff001fede1 = t297;
    *(uint64_t*)0x7fff001fede0 = t298;

    // 0x140b064fe: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t299;
    *(uint8_t*)0x7fff001fee46 = t300;
    *(uint8_t*)0x7fff001fee45 = t301;
    *(uint8_t*)0x7fff001fee44 = t302;
    *(uint8_t*)0x7fff001fee43 = t303;
    *(uint8_t*)0x7fff001fee42 = t304;
    *(uint8_t*)0x7fff001fee41 = t305;
    *(uint64_t*)0x7fff001fee40 = v5513;

    // 0x140b06502: mov qword ptr [r12 + 8], r15
    *(uint8_t*)0x7fff001fee4f = t306;
    *(uint8_t*)0x7fff001fee4e = t307;
    *(uint8_t*)0x7fff001fee4d = t308;
    *(uint8_t*)0x7fff001fee4c = t309;
    *(uint8_t*)0x7fff001fee4b = t310;
    *(uint8_t*)0x7fff001fee4a = t311;
    *(uint8_t*)0x7fff001fee49 = t312;
    *(uint64_t*)0x7fff001fee48 = v5615;

    // 0x140b0655c: mov qword ptr [r12 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t313;
    *(uint8_t*)0x7fff001fee96 = t314;
    *(uint8_t*)0x7fff001fee95 = t315;
    *(uint8_t*)0x7fff001fee94 = t316;
    *(uint8_t*)0x7fff001fee93 = t317;
    *(uint8_t*)0x7fff001fee92 = t318;
    *(uint8_t*)0x7fff001fee91 = t319;
    *(uint64_t*)0x7fff001fee90 = v5790;

    // 0x140b06587: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t320;
    *(uint8_t*)0x7fff001fef36 = t321;
    *(uint8_t*)0x7fff001fef35 = t322;
    *(uint8_t*)0x7fff001fef34 = t323;
    *(uint8_t*)0x7fff001fef33 = t324;
    *(uint8_t*)0x7fff001fef32 = t325;
    *(uint8_t*)0x7fff001fef31 = t326;
    *(uint64_t*)0x7fff001fef30 = v5847;

    // 0x140b065cb: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = 0xf4;
    *(uint8_t*)0x7fff001fefde = 0x1b;
    *(uint8_t*)0x7fff001fefdd = 0xb3;
    *(uint8_t*)0x7fff001fefdc = 0xb8;
    *(uint8_t*)0x7fff001fefdb = 0x13;
    *(uint8_t*)0x7fff001fefda = 0x30;
    *(uint8_t*)0x7fff001fefd9 = 0xa7;
    *(uint64_t*)0x7fff001fefd8 = v5919;

    // 0x140b065ff: mov qword ptr [r12 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = t327;
    *(uint8_t*)0x7fff001fefe6 = t328;
    *(uint8_t*)0x7fff001fefe5 = t329;
    *(uint8_t*)0x7fff001fefe4 = t330;
    *(uint8_t*)0x7fff001fefe3 = t331;
    *(uint8_t*)0x7fff001fefe2 = t332;
    *(uint8_t*)0x7fff001fefe1 = t333;
    *(uint64_t*)0x7fff001fefe0 = v5974;

    // 0x14038d776: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x38;
    *(uint8_t*)0x7fff001fee39 = 0xd7;
    *(uint64_t*)0x7fff001fee38 = 0x14038d77b;

    // 0x14038d783: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x38;
    *(uint8_t*)0x7fff001feff9 = 0xd7;
    *(uint64_t*)0x7fff001feff8 = 0x14038d787;

    // 0x3921e7ef7c9a49ce: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t334;
    *(uint8_t*)0x3921e7ef7c9a49ce = t334;

    // 0x3921e7ef7c9a49d0: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t335;
    *(uint8_t*)0x3921e7ef7c9a49ce = t335;

    // 0x3921e7ef7c9a49d2: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t336;
    *(uint8_t*)0x3921e7ef7c9a49ce = t336;

    // 0x3921e7ef7c9a49d4: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t337;
    *(uint8_t*)0x3921e7ef7c9a49ce = t337;

    // 0x3921e7ef7c9a49d6: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t338;
    *(uint8_t*)0x3921e7ef7c9a49ce = t338;

    // 0x3921e7ef7c9a49d8: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t339;
    *(uint8_t*)0x3921e7ef7c9a49ce = t339;

    // 0x3921e7ef7c9a49da: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t340;
    *(uint8_t*)0x3921e7ef7c9a49ce = t340;

    // 0x3921e7ef7c9a49dc: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t341;
    *(uint8_t*)0x3921e7ef7c9a49ce = t341;

    // 0x3921e7ef7c9a49de: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t342;
    *(uint8_t*)0x3921e7ef7c9a49ce = t342;

    // 0x3921e7ef7c9a49e0: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t343;
    *(uint8_t*)0x3921e7ef7c9a49ce = t343;

    // 0x3921e7ef7c9a49e2: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t344;
    *(uint8_t*)0x3921e7ef7c9a49ce = t344;

    // 0x3921e7ef7c9a49e4: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t345;
    *(uint8_t*)0x3921e7ef7c9a49ce = t345;

    // 0x3921e7ef7c9a49e6: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t346;
    *(uint8_t*)0x3921e7ef7c9a49ce = t346;

    // 0x3921e7ef7c9a49e8: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t347;
    *(uint8_t*)0x3921e7ef7c9a49ce = t347;

    // 0x3921e7ef7c9a49ea: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t348;
    *(uint8_t*)0x3921e7ef7c9a49ce = t348;

    // 0x3921e7ef7c9a49ec: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t349;
    *(uint8_t*)0x3921e7ef7c9a49ce = t349;

    // 0x3921e7ef7c9a49ee: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t350;
    *(uint8_t*)0x3921e7ef7c9a49ce = t350;

    // 0x3921e7ef7c9a49f0: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t351;
    *(uint8_t*)0x3921e7ef7c9a49ce = t351;

    // 0x3921e7ef7c9a49f2: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t352;
    *(uint8_t*)0x3921e7ef7c9a49ce = t352;

    // 0x3921e7ef7c9a49f4: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t353;
    *(uint8_t*)0x3921e7ef7c9a49ce = t353;

    // 0x3921e7ef7c9a49f6: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t354;
    *(uint8_t*)0x3921e7ef7c9a49ce = t354;

    // 0x3921e7ef7c9a49f8: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t355;
    *(uint8_t*)0x3921e7ef7c9a49ce = t355;

    // 0x3921e7ef7c9a49fa: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t356;
    *(uint8_t*)0x3921e7ef7c9a49ce = t356;

    // 0x3921e7ef7c9a49fc: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t357;
    *(uint8_t*)0x3921e7ef7c9a49ce = t357;

    // 0x3921e7ef7c9a49fe: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t358;
    *(uint8_t*)0x3921e7ef7c9a49ce = t358;

    // 0x3921e7ef7c9a4a00: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t359;
    *(uint8_t*)0x3921e7ef7c9a49ce = t359;

    // 0x3921e7ef7c9a4a02: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t360;
    *(uint8_t*)0x3921e7ef7c9a49ce = t360;

    // 0x3921e7ef7c9a4a04: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t361;
    *(uint8_t*)0x3921e7ef7c9a49ce = t361;

    // 0x3921e7ef7c9a4a06: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t362;
    *(uint8_t*)0x3921e7ef7c9a49ce = t362;

    // 0x3921e7ef7c9a4a08: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t363;
    *(uint8_t*)0x3921e7ef7c9a49ce = t363;

    // 0x3921e7ef7c9a4a0a: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t364;
    *(uint8_t*)0x3921e7ef7c9a49ce = t364;

    // 0x3921e7ef7c9a4a0c: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t365;
    *(uint8_t*)0x3921e7ef7c9a49ce = t365;

    // 0x3921e7ef7c9a4a0e: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t366;
    *(uint8_t*)0x3921e7ef7c9a49ce = t366;

    // 0x3921e7ef7c9a4a10: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t367;
    *(uint8_t*)0x3921e7ef7c9a49ce = t367;

    // 0x3921e7ef7c9a4a12: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t368;
    *(uint8_t*)0x3921e7ef7c9a49ce = t368;

    // 0x3921e7ef7c9a4a14: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t369;
    *(uint8_t*)0x3921e7ef7c9a49ce = t369;

    // 0x3921e7ef7c9a4a16: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t370;
    *(uint8_t*)0x3921e7ef7c9a49ce = t370;

    // 0x3921e7ef7c9a4a18: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t371;
    *(uint8_t*)0x3921e7ef7c9a49ce = t371;

    // 0x3921e7ef7c9a4a1a: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t372;
    *(uint8_t*)0x3921e7ef7c9a49ce = t372;

    // 0x3921e7ef7c9a4a1c: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t373;
    *(uint8_t*)0x3921e7ef7c9a49ce = t373;

    // 0x3921e7ef7c9a4a1e: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t374;
    *(uint8_t*)0x3921e7ef7c9a49ce = t374;

    // 0x3921e7ef7c9a4a20: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t375;
    *(uint8_t*)0x3921e7ef7c9a49ce = t375;

    // 0x3921e7ef7c9a4a22: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t376;
    *(uint8_t*)0x3921e7ef7c9a49ce = t376;
```
