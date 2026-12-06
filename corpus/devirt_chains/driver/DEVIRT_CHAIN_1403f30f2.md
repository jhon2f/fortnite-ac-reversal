# Devirtualized pseudocode — chain driver_1403f30f2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f30f2` |
| seed | `0xf1687e9d5862f555` |
| insns_emulated | `3144` |
| expected_insns | `502` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x2d1f301c3ae40ec0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 535 |
| raw mem_writes | 5901 |
| stmts after lifting | 1434 |
| constant-only writes before fold | 771 |
| constant-only writes after fold  | 771 |
| byte-stores coalesced | 76 |
| stmts killed by DCE | 322 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.51 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xdac8d53dfd8a96fe
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x2d1f301c3ae40ec2
```

## CSE common sub-expressions

```
    t1 = (v2942 ^ v2059)
    t2 = (v3695 ^ v3693)
    t3 = (v3697 * v3693)
    t4 = (v3708 >> 0x3c)
    t5 = (v3717 >> 0x20)
    t6 = (v3719 >> (zext<64>(extract<7:0>(v3710)) & 0x3f))
    t7 = (v3735 ^ v3733)
    t8 = (v3737 * v3733)
    t9 = (v3748 >> 0x3c)
   t10 = (v3757 >> 0x20)
   t11 = (v3759 >> (zext<64>(extract<7:0>(v3750)) & 0x3f))
   t12 = (v3726 ^ v3704)
   t13 = (v3773 * v3693)
   t14 = (v3766 ^ v3744)
   t15 = (v3784 * v3733)
   t16 = (v3791 ^ v3780)
   t17 = (v3802 + v3795)
   t18 = (v3814 ^ v3812)
   t19 = (v3816 * v3812)
   t20 = (v3827 >> 0x3c)
   t21 = (v3836 >> 0x20)
   t22 = (v3838 >> (zext<64>(extract<7:0>(v3829)) & 0x3f))
   t23 = (v3845 ^ v3823)
   t24 = (v3852 * v3812)
   t25 = (v3859 ^ v3780)
   t26 = (v3870 ^ v3863)
   t27 = (v3881 ^ v3879)
   t28 = (v3883 * v3879)
   t29 = (v3894 >> 0x3c)
   t30 = (v3903 >> 0x20)
   t31 = (v3905 >> (zext<64>(extract<7:0>(v3896)) & 0x3f))
   t32 = (v3912 ^ v3890)
   t33 = (v3919 * v3879)
   t34 = (v3926 ^ v3780)
   t35 = (v3937 ^ v3930)
   t36 = (v3939 | v3872)
   t37 = concat(0x0, ((v3958 == 1) ? 0x1 : 0x0))
   t38 = (v3964 ^ v3962)
   t39 = (v3966 * v3962)
   t40 = (v3977 >> 0x3c)
   t41 = (v3986 >> 0x20)
   t42 = (v3988 >> (zext<64>(extract<7:0>(v3979)) & 0x3f))
   t43 = (v3995 ^ v3973)
   t44 = (v4002 * v3962)
   t45 = (v4009 ^ v3780)
   t46 = concat(0x0, ((v4035 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v4039)
   t48 = (v4049 ^ v4047)
   t49 = (v4051 * v4047)
   t50 = (v4062 >> 0x3c)
   t51 = (v4071 >> 0x20)
   t52 = (v4073 >> (zext<64>(extract<7:0>(v4064)) & 0x3f))
   t53 = (v4089 ^ v4087)
   t54 = (v4091 * v4087)
   t55 = (v4102 >> 0x3c)
   t56 = (v4111 >> 0x20)
   t57 = (v4113 >> (zext<64>(extract<7:0>(v4104)) & 0x3f))
   t58 = (v4080 ^ v4058)
   t59 = (v4127 * v4047)
   t60 = (v4120 ^ v4098)
   t61 = (v4138 * v4087)
   t62 = (v4145 ^ v4134)
   t63 = (v4156 ^ v4149)
   t64 = (v4167 ^ v4165)
   t65 = (v4169 * v4165)
   t66 = (v4180 >> 0x3c)
   t67 = (v4189 >> 0x20)
   t68 = (v4191 >> (zext<64>(extract<7:0>(v4182)) & 0x3f))
   t69 = (v4198 ^ v4176)
   t70 = (v4205 * v4165)
   t71 = (v4212 ^ v4134)
   t72 = (v4223 ^ v4216)
   t73 = (v4234 ^ v4232)
   t74 = (v4236 * v4232)
   t75 = (v4247 >> 0x3c)
   t76 = (v4256 >> 0x20)
   t77 = (v4258 >> (zext<64>(extract<7:0>(v4249)) & 0x3f))
   t78 = (v4225 | v4158)
   t79 = (v4265 ^ v4243)
   t80 = (v4279 * v4232)
   t81 = (v4286 ^ v4134)
   t82 = (v4297 ^ v4290)
   t83 = (v3804 * v4040)
   t84 = (v4321 - v4306)
   t85 = (v4323 + 0x4be08)
   t86 = (v4299 | v4272)
   t87 = concat(0x0, ((v4355 == 1) ? 0x1 : 0x0))
   t88 = (v3514 ^ v4359)
   t89 = (v4361 * v4359)
   t90 = (v4372 >> 0x3c)
   t91 = (v4381 >> 0x20)
   t92 = (v4383 >> (zext<64>(extract<7:0>(v4374)) & 0x3f))
   t93 = (v4390 ^ v4368)
   t94 = (v4404 * v4359)
   t95 = (v4411 ^ v4134)
   t96 = (v4422 - v4306)
   t97 = (v4440 + v4432)
   t98 = (v4306 + v3473)
   t99 = (v4466 + v4458)
  t100 = (v4531 * v4040)
  t101 = (v4541 - v4533)
  t102 = (v4523 - v4533)
  t103 = (v4631 - v4629)
  t104 = (v4641 * v4040)
  t105 = (v4478 - v4629)
  t106 = (v4649 - v4645)
  t107 = (v4667 + v4659)
  t108 = (v4645 + v4657)
  t109 = (v4643 - v4645)
  t110 = (v4839 * v4858)
  t111 = (v4957 * v4858)
  t112 = (v4040 * v4992)
  t113 = (v5006 - v5000)
  t114 = (v4992 - v5000)
  t115 = (v5083 + v4415)
  t116 = (v5110 * v4849)
  t117 = (v4849 * v5116)
  t118 = (v5122 + v5118)
  t119 = (v5112 + v2792)
  t120 = (v5152 + v5144)
  t121 = (v5154 + v4515)
  t122 = (v5336 * v5334)
  t123 = (v5342 >> 0x20)
  t124 = (v5351 >> 0x3c)
  t125 = (v5344 >> (zext<64>(extract<7:0>(v5353)) & 0x3f))
  t126 = (v5360 ^ v5338)
  t127 = (v5369 * v5334)
  t128 = (v5376 ^ v5330)
  t129 = (v5332 << 0x30)
  t130 = (v5387 | v5226)
  t131 = (v5401 * v5380)
  t132 = -(v5403)
  t133 = (v5419 * v5380)
  t134 = (v5425 ^ v5330)
  t135 = (v5427 ^ v5421)
  t136 = (v5441 * v5380)
  t137 = (v5447 - v5443)
  t138 = extract<63:56>(v2048)
  t139 = extract<55:48>(v2048)
  t140 = extract<47:40>(v2048)
  t141 = extract<39:32>(v2048)
  t142 = extract<31:24>(v2048)
  t143 = extract<23:16>(v2048)
  t144 = extract<15:8>(v2048)
  t145 = extract<63:56>(v2050)
  t146 = extract<55:48>(v2050)
  t147 = extract<47:40>(v2050)
  t148 = extract<39:32>(v2050)
  t149 = extract<31:24>(v2050)
  t150 = extract<23:16>(v2050)
  t151 = extract<15:8>(v2050)
  t152 = extract<63:56>(v2054)
  t153 = extract<55:48>(v2054)
  t154 = extract<47:40>(v2054)
  t155 = extract<39:32>(v2054)
  t156 = extract<31:24>(v2054)
  t157 = extract<23:16>(v2054)
  t158 = extract<15:8>(v2054)
  t159 = extract<63:56>(v2058)
  t160 = extract<55:48>(v2058)
  t161 = extract<47:40>(v2058)
  t162 = extract<39:32>(v2058)
  t163 = extract<31:24>(v2058)
  t164 = extract<23:16>(v2058)
  t165 = extract<15:8>(v2058)
  t166 = extract<63:56>(v2056)
  t167 = extract<55:48>(v2056)
  t168 = extract<47:40>(v2056)
  t169 = extract<39:32>(v2056)
  t170 = extract<31:24>(v2056)
  t171 = extract<23:16>(v2056)
  t172 = extract<15:8>(v2056)
  t173 = extract<63:56>(v2051)
  t174 = extract<55:48>(v2051)
  t175 = extract<47:40>(v2051)
  t176 = extract<39:32>(v2051)
  t177 = extract<31:24>(v2051)
  t178 = extract<23:16>(v2051)
  t179 = extract<15:8>(v2051)
  t180 = extract<63:56>(v2053)
  t181 = extract<55:48>(v2053)
  t182 = extract<47:40>(v2053)
  t183 = extract<39:32>(v2053)
  t184 = extract<31:24>(v2053)
  t185 = extract<23:16>(v2053)
  t186 = extract<15:8>(v2053)
  t187 = extract<63:56>(v2055)
  t188 = extract<55:48>(v2055)
  t189 = extract<47:40>(v2055)
  t190 = extract<39:32>(v2055)
  t191 = extract<31:24>(v2055)
  t192 = extract<23:16>(v2055)
  t193 = extract<15:8>(v2055)
  t194 = extract<63:56>(v2057)
  t195 = extract<55:48>(v2057)
  t196 = extract<47:40>(v2057)
  t197 = extract<39:32>(v2057)
  t198 = extract<31:24>(v2057)
  t199 = extract<23:16>(v2057)
  t200 = extract<15:8>(v2057)
  t201 = extract<63:56>(v2403)
  t202 = extract<55:48>(v2403)
  t203 = extract<47:40>(v2403)
  t204 = extract<39:32>(v2403)
  t205 = extract<31:24>(v2403)
  t206 = extract<23:16>(v2403)
  t207 = extract<15:8>(v2403)
  t208 = extract<63:56>(v2059)
  t209 = extract<55:48>(v2059)
  t210 = extract<47:40>(v2059)
  t211 = extract<39:32>(v2059)
  t212 = extract<31:24>(v2059)
  t213 = extract<23:16>(v2059)
  t214 = extract<15:8>(v2059)
  t215 = extract<63:56>(v2049)
  t216 = extract<55:48>(v2049)
  t217 = extract<47:40>(v2049)
  t218 = extract<39:32>(v2049)
  t219 = extract<31:24>(v2049)
  t220 = extract<23:16>(v2049)
  t221 = extract<15:8>(v2049)
  t222 = extract<63:56>(v3114)
  t223 = extract<55:48>(v3114)
  t224 = extract<47:40>(v3114)
  t225 = extract<39:32>(v3114)
  t226 = extract<31:24>(v3114)
  t227 = extract<23:16>(v3114)
  t228 = extract<15:8>(v3114)
  t229 = extract<63:56>(v3488)
  t230 = extract<55:48>(v3488)
  t231 = extract<47:40>(v3488)
  t232 = extract<39:32>(v3488)
  t233 = extract<31:24>(v3488)
  t234 = extract<23:16>(v3488)
  t235 = extract<15:8>(v3488)
  t236 = extract<63:56>(v3501)
  t237 = extract<55:48>(v3501)
  t238 = extract<47:40>(v3501)
  t239 = extract<39:32>(v3501)
  t240 = extract<31:24>(v3501)
  t241 = extract<23:16>(v3501)
  t242 = extract<15:8>(v3501)
  t243 = extract<63:56>(v3516)
  t244 = extract<55:48>(v3516)
  t245 = extract<47:40>(v3516)
  t246 = extract<39:32>(v3516)
  t247 = extract<31:24>(v3516)
  t248 = extract<23:16>(v3516)
  t249 = extract<15:8>(v3516)
  t250 = extract<63:56>(v3529)
  t251 = extract<55:48>(v3529)
  t252 = extract<47:40>(v3529)
  t253 = extract<39:32>(v3529)
  t254 = extract<31:24>(v3529)
  t255 = extract<23:16>(v3529)
  t256 = extract<15:8>(v3529)
  t257 = extract<63:56>(v3542)
  t258 = extract<55:48>(v3542)
  t259 = extract<47:40>(v3542)
  t260 = extract<39:32>(v3542)
  t261 = extract<31:24>(v3542)
  t262 = extract<23:16>(v3542)
  t263 = extract<15:8>(v3542)
  t264 = (v4013 - v4020)
  t265 = (extract<31:0>(v4037) & extract<31:0>(v3960))
  t266 = extract<63:56>(v4515)
  t267 = extract<55:48>(v4515)
  t268 = extract<47:40>(v4515)
  t269 = extract<39:32>(v4515)
  t270 = extract<31:24>(v4515)
  t271 = extract<23:16>(v4515)
  t272 = extract<15:8>(v4515)
  t273 = extract<63:56>(v4597)
  t274 = extract<55:48>(v4597)
  t275 = extract<47:40>(v4597)
  t276 = extract<39:32>(v4597)
  t277 = extract<31:24>(v4597)
  t278 = extract<23:16>(v4597)
  t279 = extract<15:8>(v4597)
  t280 = extract<63:56>(v4713)
  t281 = extract<55:48>(v4713)
  t282 = extract<47:40>(v4713)
  t283 = extract<39:32>(v4713)
  t284 = extract<31:24>(v4713)
  t285 = extract<23:16>(v4713)
  t286 = extract<15:8>(v4713)
  t287 = extract<63:56>(v4869)
  t288 = extract<55:48>(v4869)
  t289 = extract<47:40>(v4869)
  t290 = extract<39:32>(v4869)
  t291 = extract<31:24>(v4869)
  t292 = extract<23:16>(v4869)
  t293 = extract<15:8>(v4869)
  t294 = extract<63:56>(v4969)
  t295 = extract<55:48>(v4969)
  t296 = extract<47:40>(v4969)
  t297 = extract<39:32>(v4969)
  t298 = extract<31:24>(v4969)
  t299 = extract<23:16>(v4969)
  t300 = extract<15:8>(v4969)
  t301 = extract<63:56>(v5062)
  t302 = extract<55:48>(v5062)
  t303 = extract<47:40>(v5062)
  t304 = extract<39:32>(v5062)
  t305 = extract<31:24>(v5062)
  t306 = extract<23:16>(v5062)
  t307 = extract<15:8>(v5062)
  t308 = extract<63:56>(v5091)
  t309 = extract<55:48>(v5091)
  t310 = extract<47:40>(v5091)
  t311 = extract<39:32>(v5091)
  t312 = extract<31:24>(v5091)
  t313 = extract<23:16>(v5091)
  t314 = extract<15:8>(v5091)
  t315 = extract<63:56>(v5208)
  t316 = extract<55:48>(v5208)
  t317 = extract<47:40>(v5208)
  t318 = extract<39:32>(v5208)
  t319 = extract<31:24>(v5208)
  t320 = extract<23:16>(v5208)
  t321 = extract<15:8>(v5208)
  t322 = extract<63:56>(v5216)
  t323 = extract<55:48>(v5216)
  t324 = extract<47:40>(v5216)
  t325 = extract<39:32>(v5216)
  t326 = extract<31:24>(v5216)
  t327 = extract<23:16>(v5216)
  t328 = extract<15:8>(v5216)
  t329 = extract<63:56>(v5248)
  t330 = extract<55:48>(v5248)
  t331 = extract<47:40>(v5248)
  t332 = extract<39:32>(v5248)
  t333 = extract<31:24>(v5248)
  t334 = extract<23:16>(v5248)
  t335 = extract<15:8>(v5248)
  t336 = extract<63:56>(v5246)
  t337 = extract<55:48>(v5246)
  t338 = extract<47:40>(v5246)
  t339 = extract<39:32>(v5246)
  t340 = extract<31:24>(v5246)
  t341 = extract<23:16>(v5246)
  t342 = extract<15:8>(v5246)
  t343 = extract<7:0>(v5394)
  t344 = (0x2 * extract<7:0>(v5394))
  t345 = (0x3 * extract<7:0>(v5394))
  t346 = (0x4 * extract<7:0>(v5394))
  t347 = (0x5 * extract<7:0>(v5394))
  t348 = (0x6 * extract<7:0>(v5394))
  t349 = (0x7 * extract<7:0>(v5394))
  t350 = (0x8 * extract<7:0>(v5394))
  t351 = (0x9 * extract<7:0>(v5394))
  t352 = (0xa * extract<7:0>(v5394))
  t353 = (0xb * extract<7:0>(v5394))
  t354 = (0xc * extract<7:0>(v5394))
  t355 = (0xd * extract<7:0>(v5394))
  t356 = (0xe * extract<7:0>(v5394))
  t357 = (0xf * extract<7:0>(v5394))
  t358 = (0x10 * extract<7:0>(v5394))
  t359 = (0x11 * extract<7:0>(v5394))
  t360 = (0x12 * extract<7:0>(v5394))
  t361 = (0x13 * extract<7:0>(v5394))
  t362 = (0x14 * extract<7:0>(v5394))
  t363 = (0x15 * extract<7:0>(v5394))
  t364 = (0x16 * extract<7:0>(v5394))
  t365 = (0x17 * extract<7:0>(v5394))
  t366 = (0x18 * extract<7:0>(v5394))
  t367 = (0x19 * extract<7:0>(v5394))
  t368 = (0x1a * extract<7:0>(v5394))
  t369 = (0x1b * extract<7:0>(v5394))
  t370 = (0x1c * extract<7:0>(v5394))
  t371 = (0x1d * extract<7:0>(v5394))
  t372 = (0x1e * extract<7:0>(v5394))
  t373 = (0x1f * extract<7:0>(v5394))
  t374 = (0x20 * extract<7:0>(v5394))
  t375 = (0x21 * extract<7:0>(v5394))
  t376 = (0x22 * extract<7:0>(v5394))
  t377 = (0x23 * extract<7:0>(v5394))
  t378 = (0x24 * extract<7:0>(v5394))
  t379 = (0x25 * extract<7:0>(v5394))
  t380 = (0x26 * extract<7:0>(v5394))
  t381 = (0x27 * extract<7:0>(v5394))
  t382 = (0x28 * extract<7:0>(v5394))
  t383 = (0x29 * extract<7:0>(v5394))
  t384 = (0x2a * extract<7:0>(v5394))
  t385 = (0x2b * extract<7:0>(v5394))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140085efa: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142628973: mov rbp, rsp
    rbp = v2770;

    // 0x14262897a: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x142628982: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x14262898a: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x1426289b1: mov rdi, rdx
    rdi = v2824;

    // 0x1426289bb: mov rax, rcx
    rax = v2830;

    // 0x1426289d2: mov rbx, rdi
    rbx = v2826;

    // 0x1426289dc: mov rdi, rsi
    rdi = v2792;

    // 0x1426289e3: add r8, rdx
    r8 = v2875;

    // 0x1426289f3: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x142628a18: mov r14, r11
    r14 = v2934;

    // 0x142628a3f: add r11, rsi
    r11 = v2975;

    // 0x142628a4f: mov r13, r10
    r13 = v2796;

    // 0x142628a6a: add r15, rax
    r15 = v2915;

    // 0x142628a77: mov rsi, r9
    rsi = v2794;

    // 0x142628a7e: mov rcx, r9
    rcx = v2794;

    // 0x142628a8f: mov rax, rcx
    rax = v3060;

    // 0x142628a95: mov rbx, rax
    rbx = v3071;

    // 0x142628aa0: mov rcx, rsi
    rcx = v3045;

    // 0x142628ab0: mov rax, rcx
    rax = v3084;

    // 0x142628ab6: mov rsi, rax
    rsi = v3095;

    // 0x142628ac1: add r10, rdx
    r10 = v3096;

    // 0x142628ac4: xor r14, qword ptr [r12 + 0x158]
    r14 = t1;

    // 0x142628add: add rsi, rbx
    rsi = v3076;

    // 0x142628b0f: mov rbx, rsi
    rbx = v3141;

    // 0x142628b1c: mov r13, rsi
    r13 = v3141;

    // 0x142628b55: mov rcx, rsi
    rcx = v3141;

    // 0x142628b96: mov rsi, qword ptr [rbp - 8]
    rsi = v2673;

    // 0x142628b9a: mov rax, qword ptr [rsi]
    rax = v2710;

    // 0x142628ba1: mov r14, qword ptr [rsi + 8]
    r14 = v2048;

    // 0x142628ba5: mov rax, qword ptr [rsi + 0x30]
    rax = v2050;

    // 0x142628bad: mov rax, qword ptr [rsi + 0x50]
    rax = v2054;

    // 0x142628bb5: mov r10, qword ptr [rsi + 0x88]
    r10 = v2058;

    // 0x142628bbc: mov rax, qword ptr [rsi + 0xe8]
    rax = v2051;

    // 0x142628bc7: mov rax, qword ptr [rsi + 0x100]
    rax = v2055;

    // 0x142628bd2: mov rax, qword ptr [rsi + 0x170]
    rax = v2049;

    // 0x142628c26: mov rax, rcx
    rax = v3610;

    // 0x142628c46: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2826;

    // 0x142628c4e: add rax, rcx
    rax = v3658;

    // 0x142628c69: mov rdi, r10
    rdi = v3514;

    // 0x142628c6c: xor rdi, rdx
    rdi = t2;

    // 0x142628c6f: imul rdi, rdx
    rdi = t3;

    // 0x142628c73: mov rcx, rdi
    rcx = v3704;

    // 0x142628c76: shr rcx, 0x3c
    rcx = t4;

    // 0x142628c7a: mov rax, rdi
    rax = v3704;

    // 0x142628c7d: shr rax, 0x20
    rax = t5;

    // 0x142628c81: shr rax, cl
    rax = t6;

    // 0x142628c8e: mov r9, r10
    r9 = v3514;

    // 0x142628c91: xor r9, r8
    r9 = t7;

    // 0x142628c94: imul r9, r8
    r9 = t8;

    // 0x142628c98: mov rcx, r9
    rcx = v3744;

    // 0x142628c9b: shr rcx, 0x3c
    rcx = t9;

    // 0x142628c9f: mov r11, r9
    r11 = v3744;

    // 0x142628ca2: shr r11, 0x20
    r11 = t10;

    // 0x142628ca6: shr r11, cl
    r11 = t11;

    // 0x142628ca9: xor rax, rdi
    rax = t12;

    // 0x142628cac: imul rax, rdx
    rax = t13;

    // 0x142628cb0: xor r11, r9
    r11 = t14;

    // 0x142628cb3: imul r11, r8
    r11 = t15;

    // 0x142628cb7: xor r11, rax
    r11 = t16;

    // 0x142628cc4: add rdi, r11
    rdi = t17;

    // 0x142628cd1: mov r8, r10
    r8 = v3514;

    // 0x142628cd4: xor r8, rdx
    r8 = t18;

    // 0x142628cd7: imul r8, rdx
    r8 = t19;

    // 0x142628cdb: mov rcx, r8
    rcx = v3823;

    // 0x142628cde: shr rcx, 0x3c
    rcx = t20;

    // 0x142628ce2: mov r9, r8
    r9 = v3823;

    // 0x142628ce5: shr r9, 0x20
    r9 = t21;

    // 0x142628ce9: shr r9, cl
    r9 = t22;

    // 0x142628cec: xor r9, r8
    r9 = t23;

    // 0x142628cef: imul r9, rdx
    r9 = t24;

    // 0x142628cf3: xor r9, rax
    r9 = t25;

    // 0x142628d00: xor r8, r9
    r8 = t26;

    // 0x142628d0d: mov r9, r10
    r9 = v3514;

    // 0x142628d10: xor r9, rdx
    r9 = t27;

    // 0x142628d13: imul r9, rdx
    r9 = t28;

    // 0x142628d17: mov rcx, r9
    rcx = v3890;

    // 0x142628d1a: shr rcx, 0x3c
    rcx = t29;

    // 0x142628d1e: mov r11, r9
    r11 = v3890;

    // 0x142628d21: shr r11, 0x20
    r11 = t30;

    // 0x142628d25: shr r11, cl
    r11 = t31;

    // 0x142628d28: xor r11, r9
    r11 = t32;

    // 0x142628d2b: imul r11, rdx
    r11 = t33;

    // 0x142628d2f: xor r11, rax
    r11 = t34;

    // 0x142628d3c: xor rcx, r11
    rcx = t35;

    // 0x142628d41: or rcx, r8
    rcx = t36;

    // 0x142628d44: sete dl
    rdx = t37;

    // 0x142628d51: mov r9, r10
    r9 = v3514;

    // 0x142628d54: xor r9, r8
    r9 = t38;

    // 0x142628d57: imul r9, r8
    r9 = t39;

    // 0x142628d5b: mov rcx, r9
    rcx = v3973;

    // 0x142628d5e: shr rcx, 0x3c
    rcx = t40;

    // 0x142628d62: mov r11, r9
    r11 = v3973;

    // 0x142628d65: shr r11, 0x20
    r11 = t41;

    // 0x142628d69: shr r11, cl
    r11 = t42;

    // 0x142628d6c: xor r11, r9
    r11 = t43;

    // 0x142628d6f: imul r11, r8
    r11 = t44;

    // 0x142628d73: xor r11, rax
    r11 = t45;

    // 0x142628d86: sete r9b
    r9 = t46;

    // 0x142628d8a: and r9d, edx
    r9 = t47;

    // 0x142628d97: mov r8, r10
    r8 = v3514;

    // 0x142628d9a: xor r8, rdx
    r8 = t48;

    // 0x142628d9d: imul r8, rdx
    r8 = t49;

    // 0x142628da1: mov rcx, r8
    rcx = v4058;

    // 0x142628da4: shr rcx, 0x3c
    rcx = t50;

    // 0x142628da8: mov rax, r8
    rax = v4058;

    // 0x142628dab: shr rax, 0x20
    rax = t51;

    // 0x142628daf: shr rax, cl
    rax = t52;

    // 0x142628dbc: mov r15, r10
    r15 = v3514;

    // 0x142628dbf: xor r15, r11
    r15 = t53;

    // 0x142628dc2: imul r15, r11
    r15 = t54;

    // 0x142628dc6: mov rcx, r15
    rcx = v4098;

    // 0x142628dc9: shr rcx, 0x3c
    rcx = t55;

    // 0x142628dcd: mov r12, r15
    r12 = v4098;

    // 0x142628dd0: shr r12, 0x20
    r12 = t56;

    // 0x142628dd4: shr r12, cl
    r12 = t57;

    // 0x142628dd7: xor rax, r8
    rax = t58;

    // 0x142628dda: imul rax, rdx
    rax = t59;

    // 0x142628dde: xor r12, r15
    r12 = t60;

    // 0x142628de1: imul r12, r11
    r12 = t61;

    // 0x142628de5: xor r12, rax
    r12 = t62;

    // 0x142628df2: xor r8, r12
    r8 = t63;

    // 0x142628dff: mov r11, r10
    r11 = v3514;

    // 0x142628e02: xor r11, rdx
    r11 = t64;

    // 0x142628e05: imul r11, rdx
    r11 = t65;

    // 0x142628e09: mov rcx, r11
    rcx = v4176;

    // 0x142628e0c: shr rcx, 0x3c
    rcx = t66;

    // 0x142628e10: mov r15, r11
    r15 = v4176;

    // 0x142628e13: shr r15, 0x20
    r15 = t67;

    // 0x142628e17: shr r15, cl
    r15 = t68;

    // 0x142628e1a: xor r15, r11
    r15 = t69;

    // 0x142628e1d: imul r15, rdx
    r15 = t70;

    // 0x142628e21: xor r15, rax
    r15 = t71;

    // 0x142628e2e: xor rdx, r15
    rdx = t72;

    // 0x142628e3b: mov r15, r10
    r15 = v3514;

    // 0x142628e3e: xor r15, r11
    r15 = t73;

    // 0x142628e41: imul r15, r11
    r15 = t74;

    // 0x142628e45: mov rcx, r15
    rcx = v4243;

    // 0x142628e48: shr rcx, 0x3c
    rcx = t75;

    // 0x142628e4c: mov r12, r15
    r12 = v4243;

    // 0x142628e4f: shr r12, 0x20
    r12 = t76;

    // 0x142628e53: shr r12, cl
    r12 = t77;

    // 0x142628e56: or rdx, r8
    rdx = t78;

    // 0x142628e59: xor r12, r15
    r12 = t79;

    // 0x142628e5c: imul r12, r11
    r12 = t80;

    // 0x142628e60: xor r12, rax
    r12 = t81;

    // 0x142628e6d: xor rcx, r12
    rcx = t82;

    // 0x142628e70: imul rdi, r9
    rdi = t83;

    // 0x142628e74: mov r13, qword ptr [rbp - 0x28]
    r13 = v2796;

    // 0x142628e88: sub r15, rdi
    r15 = t84;

    // 0x142628e8b: add r15, 0x4be08
    r15 = t85;

    // 0x142628e99: or rcx, rdx
    rcx = t86;

    // 0x142628e9c: sete r8b
    r8 = t87;

    // 0x142628eaa: xor r10, r12
    r10 = t88;

    // 0x142628ead: imul r10, r12
    r10 = t89;

    // 0x142628eb1: mov rcx, r10
    rcx = v4368;

    // 0x142628eb4: shr rcx, 0x3c
    rcx = t90;

    // 0x142628eb8: mov rdx, r10
    rdx = v4368;

    // 0x142628ebb: shr rdx, 0x20
    rdx = t91;

    // 0x142628ebf: shr rdx, cl
    rdx = t92;

    // 0x142628ec5: xor rdx, r10
    rdx = t93;

    // 0x142628ec8: imul rdx, r12
    rdx = t94;

    // 0x142628ecc: xor rdx, rax
    rdx = t95;

    // 0x142628ecf: mov rax, rdx
    rax = v4415;

    // 0x142628ed2: sub rax, rdi
    rax = t96;

    // 0x142628ed5: sub rax, r15
    rax = v4424;

    // 0x142628ee2: add rsi, rax
    rsi = t97;

    // 0x142628ee5: add rdi, qword ptr [rbp - 0x10]
    rdi = t98;

    // 0x142628ee9: add rdi, r15
    rdi = v4450;

    // 0x142628ef6: add rax, rdi
    rax = t99;

    // 0x142628f13: mov r15, rbx
    r15 = v3557;

    // 0x142628f19: add rax, rsi
    rax = v4468;

    // 0x142628f1c: sub r14, r15
    r14 = v3486;

    // 0x142628f1f: mov rcx, r14
    rcx = v4523;

    // 0x142628f22: imul rcx, r9
    rcx = t100;

    // 0x142628f26: mov r13, qword ptr [rbp - 0x30]
    r13 = v3529;

    // 0x142628f2a: mov rsi, r13
    rsi = v4537;

    // 0x142628f2d: sub rsi, r15
    rsi = v4539;

    // 0x142628f30: add r15, rcx
    r15 = v4533;

    // 0x142628f33: sub rsi, rcx
    rsi = t101;

    // 0x142628f36: sub r14, rcx
    r14 = t102;

    // 0x142628f3d: add r15, rsi
    r15 = v4549;

    // 0x142628f40: sub r14, rsi
    r14 = v4565;

    // 0x142628f47: add r14, r15
    r14 = v4577;

    // 0x142628f4a: mov r12, qword ptr [rbp - 8]
    r12 = v2673;

    // 0x142628f57: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3114;

    // 0x142628f5b: mov r10, qword ptr [rbp - 0x38]
    r10 = v3488;

    // 0x142628f5f: sub r10, rsi
    r10 = t103;

    // 0x142628f62: mov rcx, r10
    rcx = v4633;

    // 0x142628f65: mov r14, r10
    r14 = v4633;

    // 0x142628f68: imul rcx, r9
    rcx = t104;

    // 0x142628f6c: sub rdi, rsi
    rdi = t105;

    // 0x142628f6f: mov r10, rsi
    r10 = v4629;

    // 0x142628f72: sub rdi, rcx
    rdi = t106;

    // 0x142628f7f: add rsi, rdi
    rsi = t107;

    // 0x142628f82: lea rdi, [rcx + r10]
    rdi = t108;

    // 0x142628f86: sub r14, rcx
    r14 = t109;

    // 0x142628f8d: add rdi, rsi
    rdi = v4677;

    // 0x142628f90: mov rcx, r14
    rcx = v4679;

    // 0x142628f93: sub rcx, rsi
    rcx = v4699;

    // 0x142628f9a: add rcx, rdi
    rcx = v4691;

    // 0x142628fa2: mov rcx, rbx
    rcx = v3557;

    // 0x142628fb6: mov r14, rbx
    r14 = v3557;

    // 0x142628fc3: and r10, r15
    r10 = v4756;

    // 0x142628fd0: mov rcx, r14
    rcx = v4754;

    // 0x142628fe1: or rbx, rcx
    rbx = v4792;

    // 0x142628fe4: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3516;

    // 0x142628fe8: sub rdi, rbx
    rdi = v4837;

    // 0x142628feb: mov rcx, r9
    rcx = v4040;

    // 0x142628fee: or rcx, r11
    rcx = v4847;

    // 0x142628ff1: mov rsi, r8
    rsi = v4397;

    // 0x142628ff4: or rsi, rcx
    rsi = v4849;

    // 0x142628ff7: imul rdi, rsi
    rdi = t110;

    // 0x142628ffb: add rdi, rbx
    rdi = v4865;

    // 0x142629010: mov r10, qword ptr [rbp - 0x40]
    r10 = v3610;

    // 0x142629018: mov rbx, qword ptr [rbp - 0x70]
    rbx = v2794;

    // 0x14262901c: sub r10, rbx
    r10 = v4890;

    // 0x142629023: sub rdi, rbx
    rdi = v4892;

    // 0x142629026: sub rdi, r10
    rdi = v4910;

    // 0x142629029: add r10, rbx
    r10 = v4896;

    // 0x142629030: add rdi, r10
    rdi = v4926;

    // 0x14262903b: sub r13, rbx
    r13 = v4537;

    // 0x14262903e: imul r13, rsi
    r13 = t111;

    // 0x142629042: add r13, rbx
    r13 = v4965;

    // 0x14262904d: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3561;

    // 0x142629051: mov r10, qword ptr [rbp - 0x50]
    r10 = v3542;

    // 0x142629055: sub r10, rsi
    r10 = v4990;

    // 0x142629058: imul r9, r10
    r9 = t112;

    // 0x14262905c: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3501;

    // 0x142629060: sub rdi, rsi
    rdi = v5004;

    // 0x142629063: sub rdi, r9
    rdi = t113;

    // 0x14262906a: add rsi, r9
    rsi = v5000;

    // 0x14262906d: sub r10, r9
    r10 = t114;

    // 0x142629070: add rsi, rdi
    rsi = v5026;

    // 0x142629073: sub r10, rdi
    r10 = v5034;

    // 0x14262907a: add r10, rsi
    r10 = v5042;

    // 0x142629093: add rsi, rdx
    rsi = t115;

    // 0x1426290a8: imul rdx, rcx
    rdx = t116;

    // 0x1426290b6: imul rcx, rsi
    rcx = t117;

    // 0x1426290c4: add rsi, rcx
    rsi = t118;

    // 0x1426290cb: add rdx, qword ptr [rbp - 0x18]
    rdx = t119;

    // 0x1426290cf: add rdx, rsi
    rdx = v5136;

    // 0x1426290dc: add rcx, rdx
    rcx = t120;

    // 0x1426290df: add rcx, rax
    rcx = t121;

    // 0x1426290e6: pop rbp
    rbp = v2057;

    // 0x14040d178: mov rsp, r12
    rsp = v4605;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v4597;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v4713;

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
    r9 = v4869;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v4938;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v4969;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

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
    rdx = v5062;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v5202;

    // 0x14014ff7b: mov rax, rcx
    rax = v5196;

    // 0x14014ff88: mov r10, rsi
    r10 = v5330;

    // 0x14014ff8b: imul r10, r8
    r10 = t122;

    // 0x14014ff8f: mov rbx, r10
    rbx = v5338;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t123;

    // 0x14014ff96: mov rcx, r10
    rcx = v5338;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t124;

    // 0x14014ff9d: shr rbx, cl
    rbx = t125;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v5252;

    // 0x14014ffa3: xor rbx, r10
    rbx = t126;

    // 0x14014ffa6: imul rbx, r8
    rbx = t127;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t128;

    // 0x14014ffad: shl rax, 0x30
    rax = t129;

    // 0x14014ffb1: or rax, r9
    rax = t130;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t131;

    // 0x14014ffc9: neg rcx
    rcx = t132;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t133;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t134;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t135;

    // 0x14014fff8: imul rdx, rbx
    rdx = t136;

    // 0x140150003: sub r9, rdx
    r9 = t137;

    // 0x140150006: mov rdx, rax
    rdx = v5394;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t138;
    *(uint8_t*)0x7fff001fee4e = t139;
    *(uint8_t*)0x7fff001fee4d = t140;
    *(uint8_t*)0x7fff001fee4c = t141;
    *(uint8_t*)0x7fff001fee4b = t142;
    *(uint8_t*)0x7fff001fee4a = t143;
    *(uint8_t*)0x7fff001fee49 = t144;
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
    *(uint8_t*)0x7fff001fee77 = t145;
    *(uint8_t*)0x7fff001fee76 = t146;
    *(uint8_t*)0x7fff001fee75 = t147;
    *(uint8_t*)0x7fff001fee74 = t148;
    *(uint8_t*)0x7fff001fee73 = t149;
    *(uint8_t*)0x7fff001fee72 = t150;
    *(uint8_t*)0x7fff001fee71 = t151;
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
    *(uint8_t*)0x7fff001fee97 = t152;
    *(uint8_t*)0x7fff001fee96 = t153;
    *(uint8_t*)0x7fff001fee95 = t154;
    *(uint8_t*)0x7fff001fee94 = t155;
    *(uint8_t*)0x7fff001fee93 = t156;
    *(uint8_t*)0x7fff001fee92 = t157;
    *(uint8_t*)0x7fff001fee91 = t158;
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
    *(uint8_t*)0x7fff001feecf = t159;
    *(uint8_t*)0x7fff001feece = t160;
    *(uint8_t*)0x7fff001feecd = t161;
    *(uint8_t*)0x7fff001feecc = t162;
    *(uint8_t*)0x7fff001feecb = t163;
    *(uint8_t*)0x7fff001feeca = t164;
    *(uint8_t*)0x7fff001feec9 = t165;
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
    *(uint8_t*)0x7fff001fee27 = t166;
    *(uint8_t*)0x7fff001fee26 = t167;
    *(uint8_t*)0x7fff001fee25 = t168;
    *(uint8_t*)0x7fff001fee24 = t169;
    *(uint8_t*)0x7fff001fee23 = t170;
    *(uint8_t*)0x7fff001fee22 = t171;
    *(uint8_t*)0x7fff001fee21 = t172;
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
    *(uint8_t*)0x7fff001fef2f = t173;
    *(uint8_t*)0x7fff001fef2e = t174;
    *(uint8_t*)0x7fff001fef2d = t175;
    *(uint8_t*)0x7fff001fef2c = t176;
    *(uint8_t*)0x7fff001fef2b = t177;
    *(uint8_t*)0x7fff001fef2a = t178;
    *(uint8_t*)0x7fff001fef29 = t179;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t180;
    *(uint8_t*)0x7fff001fef3e = t181;
    *(uint8_t*)0x7fff001fef3d = t182;
    *(uint8_t*)0x7fff001fef3c = t183;
    *(uint8_t*)0x7fff001fef3b = t184;
    *(uint8_t*)0x7fff001fef3a = t185;
    *(uint8_t*)0x7fff001fef39 = t186;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t187;
    *(uint8_t*)0x7fff001fef46 = t188;
    *(uint8_t*)0x7fff001fef45 = t189;
    *(uint8_t*)0x7fff001fef44 = t190;
    *(uint8_t*)0x7fff001fef43 = t191;
    *(uint8_t*)0x7fff001fef42 = t192;
    *(uint8_t*)0x7fff001fef41 = t193;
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
    *(uint8_t*)0x7fff001fef67 = t194;
    *(uint8_t*)0x7fff001fef66 = t195;
    *(uint8_t*)0x7fff001fef65 = t196;
    *(uint8_t*)0x7fff001fef64 = t197;
    *(uint8_t*)0x7fff001fef63 = t198;
    *(uint8_t*)0x7fff001fef62 = t199;
    *(uint8_t*)0x7fff001fef61 = t200;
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
    *(uint8_t*)0x7fff001fef97 = t201;
    *(uint8_t*)0x7fff001fef96 = t202;
    *(uint8_t*)0x7fff001fef95 = t203;
    *(uint8_t*)0x7fff001fef94 = t204;
    *(uint8_t*)0x7fff001fef93 = t205;
    *(uint8_t*)0x7fff001fef92 = t206;
    *(uint8_t*)0x7fff001fef91 = t207;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t208;
    *(uint8_t*)0x7fff001fef9e = t209;
    *(uint8_t*)0x7fff001fef9d = t210;
    *(uint8_t*)0x7fff001fef9c = t211;
    *(uint8_t*)0x7fff001fef9b = t212;
    *(uint8_t*)0x7fff001fef9a = t213;
    *(uint8_t*)0x7fff001fef99 = t214;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t215;
    *(uint8_t*)0x7fff001fefb6 = t216;
    *(uint8_t*)0x7fff001fefb5 = t217;
    *(uint8_t*)0x7fff001fefb4 = t218;
    *(uint8_t*)0x7fff001fefb3 = t219;
    *(uint8_t*)0x7fff001fefb2 = t220;
    *(uint8_t*)0x7fff001fefb1 = t221;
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

    // 0x1403f3109: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140085f0b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140085f1c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142628972: push rbp
    *(uint8_t*)0x7fff001fee37 = t194;
    *(uint8_t*)0x7fff001fee36 = t195;
    *(uint8_t*)0x7fff001fee35 = t196;
    *(uint8_t*)0x7fff001fee34 = t197;
    *(uint8_t*)0x7fff001fee33 = t198;
    *(uint8_t*)0x7fff001fee32 = t199;
    *(uint8_t*)0x7fff001fee31 = t200;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1426289ab: cmp r10, rax
    *(bytes<0>*)<sym> = 0xfc17d58bf00c483e;

    // 0x1426289d5: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v2826;

    // 0x1426289df: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x1;
    *(uint8_t*)0x7fff001fee1b = 0x40;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x3d;
    *(uint64_t*)0x7fff001fee18 = v2792;

    // 0x142628a52: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x36;
    *(uint8_t*)0x7fff001fee0e = 0x95;
    *(uint8_t*)0x7fff001fee0d = 0x78;
    *(uint8_t*)0x7fff001fee0c = 0x4;
    *(uint8_t*)0x7fff001fee0b = 0xce;
    *(uint8_t*)0x7fff001fee0a = 0xcb;
    *(uint8_t*)0x7fff001fee09 = 0xb4;
    *(uint64_t*)0x7fff001fee08 = v2796;

    // 0x142628a7a: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v2794;

    // 0x142628acc: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = t222;
    *(uint8_t*)0x7fff001fedd6 = t223;
    *(uint8_t*)0x7fff001fedd5 = t224;
    *(uint8_t*)0x7fff001fedd4 = t225;
    *(uint8_t*)0x7fff001fedd3 = t226;
    *(uint8_t*)0x7fff001fedd2 = t227;
    *(uint8_t*)0x7fff001fedd1 = t228;
    *(uint64_t*)0x7fff001fedd0 = v3114;

    // 0x142628aec: mov qword ptr [rbp - 8], r12
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x7f;
    *(uint8_t*)0x7fff001fee2c = 0xff;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x1f;
    *(uint8_t*)0x7fff001fee29 = 0xee;
    *(uint64_t*)0x7fff001fee28 = v2673;

    // 0x142628b2d: cmp edx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142628b34: cmp r12d, ecx
    *(bytes<0>*)<sym> = 0x31018fb;

    // 0x142628b73: cmp r12d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142628b7f: test r13d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142628b93: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0x1a355c41;

    // 0x142628b9d: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x98;
    *(uint8_t*)0x7fff001fee26 = 0xd1;
    *(uint8_t*)0x7fff001fee25 = 0x42;
    *(uint8_t*)0x7fff001fee24 = 0x99;
    *(uint8_t*)0x7fff001fee23 = 0x79;
    *(uint8_t*)0x7fff001fee22 = 0xd3;
    *(uint8_t*)0x7fff001fee21 = 0x51;
    *(uint64_t*)0x7fff001fee20 = v3473;

    // 0x142628ba9: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t229;
    *(uint8_t*)0x7fff001fedfe = t230;
    *(uint8_t*)0x7fff001fedfd = t231;
    *(uint8_t*)0x7fff001fedfc = t232;
    *(uint8_t*)0x7fff001fedfb = t233;
    *(uint8_t*)0x7fff001fedfa = t234;
    *(uint8_t*)0x7fff001fedf9 = t235;
    *(uint64_t*)0x7fff001fedf8 = v3488;

    // 0x142628bb1: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t236;
    *(uint8_t*)0x7fff001fedce = t237;
    *(uint8_t*)0x7fff001fedcd = t238;
    *(uint8_t*)0x7fff001fedcc = t239;
    *(uint8_t*)0x7fff001fedcb = t240;
    *(uint8_t*)0x7fff001fedca = t241;
    *(uint8_t*)0x7fff001fedc9 = t242;
    *(uint64_t*)0x7fff001fedc8 = v3501;

    // 0x142628bc3: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t243;
    *(uint8_t*)0x7fff001fedee = t244;
    *(uint8_t*)0x7fff001feded = t245;
    *(uint8_t*)0x7fff001fedec = t246;
    *(uint8_t*)0x7fff001fedeb = t247;
    *(uint8_t*)0x7fff001fedea = t248;
    *(uint8_t*)0x7fff001fede9 = t249;
    *(uint64_t*)0x7fff001fede8 = v3516;

    // 0x142628bce: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t250;
    *(uint8_t*)0x7fff001fee06 = t251;
    *(uint8_t*)0x7fff001fee05 = t252;
    *(uint8_t*)0x7fff001fee04 = t253;
    *(uint8_t*)0x7fff001fee03 = t254;
    *(uint8_t*)0x7fff001fee02 = t255;
    *(uint8_t*)0x7fff001fee01 = t256;
    *(uint64_t*)0x7fff001fee00 = v3529;

    // 0x142628bd9: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t257;
    *(uint8_t*)0x7fff001fede6 = t258;
    *(uint8_t*)0x7fff001fede5 = t259;
    *(uint8_t*)0x7fff001fede4 = t260;
    *(uint8_t*)0x7fff001fede3 = t261;
    *(uint8_t*)0x7fff001fede2 = t262;
    *(uint8_t*)0x7fff001fede1 = t263;
    *(uint64_t*)0x7fff001fede0 = v3542;

    // 0x142628bf9: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3561;

    // 0x142628c1e: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0xff;
    *(uint8_t*)0x7fff001fedf6 = 0x46;
    *(uint8_t*)0x7fff001fedf5 = 0xab;
    *(uint8_t*)0x7fff001fedf4 = 0x88;
    *(uint8_t*)0x7fff001fedf3 = 0x23;
    *(uint8_t*)0x7fff001fedf2 = 0x10;
    *(uint8_t*)0x7fff001fedf1 = 0x18;
    *(uint64_t*)0x7fff001fedf0 = v3610;

    // 0x142628c5b: mov qword ptr [rcx + r15], rax
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v3672;

    // 0x142628d83: cmp r11, rax
    *(bytes<0>*)<sym> = t264;

    // 0x142628d8a: and r9d, edx
    *(bytes<0>*)<sym> = t265;

    // 0x142628f4e: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t266;
    *(uint8_t*)0x7fff001fee46 = t267;
    *(uint8_t*)0x7fff001fee45 = t268;
    *(uint8_t*)0x7fff001fee44 = t269;
    *(uint8_t*)0x7fff001fee43 = t270;
    *(uint8_t*)0x7fff001fee42 = t271;
    *(uint8_t*)0x7fff001fee41 = t272;
    *(uint64_t*)0x7fff001fee40 = v4515;

    // 0x142628f52: mov qword ptr [r12 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t273;
    *(uint8_t*)0x7fff001fee4e = t274;
    *(uint8_t*)0x7fff001fee4d = t275;
    *(uint8_t*)0x7fff001fee4c = t276;
    *(uint8_t*)0x7fff001fee4b = t277;
    *(uint8_t*)0x7fff001fee4a = t278;
    *(uint8_t*)0x7fff001fee49 = t279;
    *(uint64_t*)0x7fff001fee48 = v4597;

    // 0x142628f9d: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t280;
    *(uint8_t*)0x7fff001fee76 = t281;
    *(uint8_t*)0x7fff001fee75 = t282;
    *(uint8_t*)0x7fff001fee74 = t283;
    *(uint8_t*)0x7fff001fee73 = t284;
    *(uint8_t*)0x7fff001fee72 = t285;
    *(uint8_t*)0x7fff001fee71 = t286;
    *(uint64_t*)0x7fff001fee70 = v4713;

    // 0x142628fc8: cmp r10, r15
    *(bytes<0>*)<sym> = 0x0;

    // 0x142628fd6: cmp r10, rcx
    *(bytes<0>*)<sym> = v4758;

    // 0x142628ffe: mov qword ptr [r12 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t287;
    *(uint8_t*)0x7fff001fef2e = t288;
    *(uint8_t*)0x7fff001fef2d = t289;
    *(uint8_t*)0x7fff001fef2c = t290;
    *(uint8_t*)0x7fff001fef2b = t291;
    *(uint8_t*)0x7fff001fef2a = t292;
    *(uint8_t*)0x7fff001fef29 = t293;
    *(uint64_t*)0x7fff001fef28 = v4869;

    // 0x142629033: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v4938;

    // 0x142629045: mov qword ptr [r12 + 0x100], r13
    *(uint8_t*)0x7fff001fef47 = t294;
    *(uint8_t*)0x7fff001fef46 = t295;
    *(uint8_t*)0x7fff001fef45 = t296;
    *(uint8_t*)0x7fff001fef44 = t297;
    *(uint8_t*)0x7fff001fef43 = t298;
    *(uint8_t*)0x7fff001fef42 = t299;
    *(uint8_t*)0x7fff001fef41 = t300;
    *(uint64_t*)0x7fff001fef40 = v4969;

    // 0x14262907d: mov qword ptr [r12 + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t301;
    *(uint8_t*)0x7fff001fefb6 = t302;
    *(uint8_t*)0x7fff001fefb5 = t303;
    *(uint8_t*)0x7fff001fefb4 = t304;
    *(uint8_t*)0x7fff001fefb3 = t305;
    *(uint8_t*)0x7fff001fefb2 = t306;
    *(uint8_t*)0x7fff001fefb1 = t307;
    *(uint64_t*)0x7fff001fefb0 = v5062;

    // 0x142629096: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t308;
    *(uint8_t*)0x7fff001fefde = t309;
    *(uint8_t*)0x7fff001fefdd = t310;
    *(uint8_t*)0x7fff001fefdc = t311;
    *(uint8_t*)0x7fff001fefdb = t312;
    *(uint8_t*)0x7fff001fefda = t313;
    *(uint8_t*)0x7fff001fefd9 = t314;
    *(uint64_t*)0x7fff001fefd8 = v5091;

    // 0x14040d17b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xd1;
    *(uint64_t*)0x7fff001fee38 = 0x14040d180;

    // 0x14040d188: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0xd1;
    *(uint64_t*)0x7fff001feff8 = 0x14040d18c;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t315;
    *(uint8_t*)0x7fff001feff6 = t316;
    *(uint8_t*)0x7fff001feff5 = t317;
    *(uint8_t*)0x7fff001feff4 = t318;
    *(uint8_t*)0x7fff001feff3 = t319;
    *(uint8_t*)0x7fff001feff2 = t320;
    *(uint8_t*)0x7fff001feff1 = t321;
    *(uint64_t*)0x7fff001feff0 = v5208;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t322;
    *(uint8_t*)0x7fff001fefee = t323;
    *(uint8_t*)0x7fff001fefed = t324;
    *(uint8_t*)0x7fff001fefec = t325;
    *(uint8_t*)0x7fff001fefeb = t326;
    *(uint8_t*)0x7fff001fefea = t327;
    *(uint8_t*)0x7fff001fefe9 = t328;
    *(uint64_t*)0x7fff001fefe8 = v5216;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t329;
    *(uint8_t*)0x7fff001fefe6 = t330;
    *(uint8_t*)0x7fff001fefe5 = t331;
    *(uint8_t*)0x7fff001fefe4 = t332;
    *(uint8_t*)0x7fff001fefe3 = t333;
    *(uint8_t*)0x7fff001fefe2 = t334;
    *(uint8_t*)0x7fff001fefe1 = t335;
    *(uint64_t*)0x7fff001fefe0 = v5248;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t336;
    *(uint8_t*)0x7fff001fefde = t337;
    *(uint8_t*)0x7fff001fefdd = t338;
    *(uint8_t*)0x7fff001fefdc = t339;
    *(uint8_t*)0x7fff001fefdb = t340;
    *(uint8_t*)0x7fff001fefda = t341;
    *(uint8_t*)0x7fff001fefd9 = t342;
    *(uint64_t*)0x7fff001fefd8 = v5246;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x2d1f301c3ae3fae2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t343;
    *(uint8_t*)0x0 = t343;

    // 0x2d1f301c3ae3fae4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t344;
    *(uint8_t*)0x0 = t344;

    // 0x2d1f301c3ae3fae6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t345;
    *(uint8_t*)0x0 = t345;

    // 0x2d1f301c3ae3fae8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t346;
    *(uint8_t*)0x0 = t346;

    // 0x2d1f301c3ae3faea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t347;
    *(uint8_t*)0x0 = t347;

    // 0x2d1f301c3ae3faec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t348;
    *(uint8_t*)0x0 = t348;

    // 0x2d1f301c3ae3faee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t349;
    *(uint8_t*)0x0 = t349;

    // 0x2d1f301c3ae3faf0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t350;
    *(uint8_t*)0x0 = t350;

    // 0x2d1f301c3ae3faf2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t351;
    *(uint8_t*)0x0 = t351;

    // 0x2d1f301c3ae3faf4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t352;
    *(uint8_t*)0x0 = t352;

    // 0x2d1f301c3ae3faf6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t353;
    *(uint8_t*)0x0 = t353;

    // 0x2d1f301c3ae3faf8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t354;
    *(uint8_t*)0x0 = t354;

    // 0x2d1f301c3ae3fafa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t355;
    *(uint8_t*)0x0 = t355;

    // 0x2d1f301c3ae3fafc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t356;
    *(uint8_t*)0x0 = t356;

    // 0x2d1f301c3ae3fafe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t357;
    *(uint8_t*)0x0 = t357;

    // 0x2d1f301c3ae3fb00: add byte ptr [rax], al
    *(uint8_t*)0x0 = t358;
    *(uint8_t*)0x0 = t358;

    // 0x2d1f301c3ae3fb02: add byte ptr [rax], al
    *(uint8_t*)0x0 = t359;
    *(uint8_t*)0x0 = t359;

    // 0x2d1f301c3ae3fb04: add byte ptr [rax], al
    *(uint8_t*)0x0 = t360;
    *(uint8_t*)0x0 = t360;

    // 0x2d1f301c3ae3fb06: add byte ptr [rax], al
    *(uint8_t*)0x0 = t361;
    *(uint8_t*)0x0 = t361;

    // 0x2d1f301c3ae3fb08: add byte ptr [rax], al
    *(uint8_t*)0x0 = t362;
    *(uint8_t*)0x0 = t362;

    // 0x2d1f301c3ae3fb0a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t363;
    *(uint8_t*)0x0 = t363;

    // 0x2d1f301c3ae3fb0c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t364;
    *(uint8_t*)0x0 = t364;

    // 0x2d1f301c3ae3fb0e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t365;
    *(uint8_t*)0x0 = t365;

    // 0x2d1f301c3ae3fb10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t366;
    *(uint8_t*)0x0 = t366;

    // 0x2d1f301c3ae3fb12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t367;
    *(uint8_t*)0x0 = t367;

    // 0x2d1f301c3ae3fb14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t368;
    *(uint8_t*)0x0 = t368;

    // 0x2d1f301c3ae3fb16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t369;
    *(uint8_t*)0x0 = t369;

    // 0x2d1f301c3ae3fb18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t370;
    *(uint8_t*)0x0 = t370;

    // 0x2d1f301c3ae3fb1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t371;
    *(uint8_t*)0x0 = t371;

    // 0x2d1f301c3ae3fb1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t372;
    *(uint8_t*)0x0 = t372;

    // 0x2d1f301c3ae3fb1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t373;
    *(uint8_t*)0x0 = t373;

    // 0x2d1f301c3ae3fb20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t374;
    *(uint8_t*)0x0 = t374;

    // 0x2d1f301c3ae3fb22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t375;
    *(uint8_t*)0x0 = t375;

    // 0x2d1f301c3ae3fb24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t376;
    *(uint8_t*)0x0 = t376;

    // 0x2d1f301c3ae3fb26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t377;
    *(uint8_t*)0x0 = t377;

    // 0x2d1f301c3ae3fb28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t378;
    *(uint8_t*)0x0 = t378;

    // 0x2d1f301c3ae3fb2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t379;
    *(uint8_t*)0x0 = t379;

    // 0x2d1f301c3ae3fb2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t380;
    *(uint8_t*)0x0 = t380;

    // 0x2d1f301c3ae3fb2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t381;
    *(uint8_t*)0x0 = t381;

    // 0x2d1f301c3ae3fb30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t382;
    *(uint8_t*)0x0 = t382;

    // 0x2d1f301c3ae3fb32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t383;
    *(uint8_t*)0x0 = t383;

    // 0x2d1f301c3ae3fb34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t384;
    *(uint8_t*)0x0 = t384;

    // 0x2d1f301c3ae3fb36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t385;
    *(uint8_t*)0x0 = t385;
```
