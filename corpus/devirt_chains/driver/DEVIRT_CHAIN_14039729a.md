# Devirtualized pseudocode — chain driver_14039729a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14039729a` |
| seed | `0x751577258558a43b` |
| insns_emulated | `3131` |
| expected_insns | `674` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x4f9725aba5de748` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 674 |
| raw mem_writes | 5652 |
| stmts after lifting | 1674 |
| constant-only writes before fold | 1013 |
| constant-only writes after fold  | 1013 |
| byte-stores coalesced | 84 |
| stmts killed by DCE | 446 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.81 |

## Final register state (meta.final_regs)

```
   rax = 0xda7820393fb129a0
   rcx = 0xd47737305e26ae90
   rdx = 0x4f9725aba5dd4c8
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x4f9725aba5de74a
```

## CSE common sub-expressions

```
    t1 = (v3327 + v3308)
    t2 = (v3919 ^ v3917)
    t3 = (v3921 * v3917)
    t4 = (v3932 >> 0x3c)
    t5 = (v3941 >> 0x20)
    t6 = (v3943 >> (zext<64>(extract<7:0>(v3934)) & 0x3f))
    t7 = (v3950 ^ v3928)
    t8 = (v4000 * v3917)
    t9 = (v4013 ^ v4011)
   t10 = (v4015 * v4011)
   t11 = (v4026 >> 0x3c)
   t12 = (v4035 >> 0x20)
   t13 = (v4037 >> (zext<64>(extract<7:0>(v4028)) & 0x3f))
   t14 = (v4044 ^ v4022)
   t15 = (v4051 * v4011)
   t16 = (v4058 ^ v4007)
   t17 = (v4069 ^ v4062)
   t18 = (v4080 ^ v4078)
   t19 = (v4082 * v4078)
   t20 = (v4093 >> 0x3c)
   t21 = (v4102 >> 0x20)
   t22 = (v4104 >> (zext<64>(extract<7:0>(v4095)) & 0x3f))
   t23 = (v4111 ^ v4089)
   t24 = (v4118 * v4078)
   t25 = (v4125 ^ v4007)
   t26 = (v4136 ^ v4129)
   t27 = (v4138 | v4071)
   t28 = concat(extract<63:8>(v4071), ((v4176 == 1) ? 0x1 : 0x0))
   t29 = concat(extract<63:8>(v4071), 0x0)
   t30 = (v4189 ^ v4187)
   t31 = (v4191 * v4187)
   t32 = (v4202 >> 0x3c)
   t33 = (v4211 >> 0x20)
   t34 = (v4213 >> (zext<64>(extract<7:0>(v4204)) & 0x3f))
   t35 = (v4220 ^ v4198)
   t36 = (v4227 * v4187)
   t37 = (v4234 ^ v4007)
   t38 = concat(0x0, ((v4260 == 1) ? 0x1 : 0x0))
   t39 = (v4268 ^ v4266)
   t40 = (v4270 * v4266)
   t41 = (v4281 >> 0x3c)
   t42 = (v4290 >> 0x20)
   t43 = (v4292 >> (zext<64>(extract<7:0>(v4283)) & 0x3f))
   t44 = (v4299 ^ v4277)
   t45 = (v4315 * v4266)
   t46 = (v4322 ^ v4007)
   t47 = (v4357 + v4349)
   t48 = (v4441 & v3913)
   t49 = (v4443 + v4443)
   t50 = (v4458 + v3913)
   t51 = (v4460 - v4450)
   t52 = (v4480 & v4478)
   t53 = (v4468 & v4478)
   t54 = (v4496 >> 0x25)
   t55 = (v4505 >> 0x24)
   t56 = zext<?>(v4514)
   t57 = zext<?>(v4530)
   t58 = (v4470 & v4478)
   t59 = zext<?>(v4554)
   t60 = zext<?>(v4563)
   t61 = (v4564 << 0x25)
   t62 = (v4572 | v4539)
   t63 = (v4606 - v4579)
   t64 = zext<?>(v4622)
   t65 = zext<?>(v4625)
   t66 = zext<?>(v4635)
   t67 = zext<?>(v4638)
   t68 = zext<?>(v4646)
   t69 = zext<?>(v4655)
   t70 = zext<?>(v4664)
   t71 = zext<?>(v4672)
   t72 = zext<?>(v4681)
   t73 = zext<?>(v4690)
   t74 = zext<?>(v4699)
   t75 = (v4707 >> 0x1e)
   t76 = zext<?>(v4716)
   t77 = zext<?>(v4719)
   t78 = (v4727 >> 0x1d)
   t79 = zext<?>(v4736)
   t80 = concat(0x0, (((~(v4753) & ~(v4757)) == 1) ? 0x1 : 0x0))
   t81 = zext<?>(v4769)
   t82 = zext<?>(v4780)
   t83 = zext<?>(v4789)
   t84 = (v4790 << 0x1e)
   t85 = (v4700 | v4800)
   t86 = zext<?>(v4814)
   t87 = (v4822 >> 0x3c)
   t88 = (v3913 >> 0x3b)
   t89 = concat(extract<63:8>(v4831), (extract<7:0>(v4831) & 0x4))
   t90 = zext<?>(v4845)
   t91 = zext<?>(v4853)
   t92 = concat(extract<63:8>(v4854), ((v4859 == 1) ? 0x1 : 0x0))
   t93 = concat(0x0, ((((~(v4753) & ~(v4757)) == 1) ? 0x1 : 0x0) & ((v4859 == 1) ? 0x1 : 0x0)))
   t94 = concat(extract<63:8>(v4854), (((~(v4872) & ~(v4876)) == 1) ? 0x1 : 0x0))
   t95 = concat(extract<63:8>(v4854), ((((~(v4872) & ~(v4876)) == 1) ? 0x1 : 0x0) | ((((~(v4753) & ~(v4757)) == 1) ? 0x1 : 0x0) & ((v4859 == 1) ? 0x1 : 0x0))))
   t96 = concat(extract<63:8>(v4854), (((((~(v4872) & ~(v4876)) == 1) ? 0x1 : 0x0) | ((((~(v4753) & ~(v4757)) == 1) ? 0x1 : 0x0) & ((v4859 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v4831) & 0x4)))
   t97 = concat(extract<63:8>(v4824), (extract<7:0>(v4824) + zext<?>(v4896)))
   t98 = concat(extract<63:8>(v4824), ((extract<7:0>(v4824) + zext<?>(v4896)) - (((((~(v4872) & ~(v4876)) == 1) ? 0x1 : 0x0) | ((((~(v4753) & ~(v4757)) == 1) ? 0x1 : 0x0) & ((v4859 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v4831) & 0x4))))
   t99 = concat(extract<63:8>(v4824), (((extract<7:0>(v4824) + zext<?>(v4896)) - (((((~(v4872) & ~(v4876)) == 1) ? 0x1 : 0x0) | ((((~(v4753) & ~(v4757)) == 1) ? 0x1 : 0x0) & ((v4859 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v4831) & 0x4))) + 0x2))
  t100 = zext<?>(v4927)
  t101 = (v4928 << 0x3c)
  t102 = (v4807 & v4937)
  t103 = (v4939 - v4579)
  t104 = (v4946 + v4930)
  t105 = (v5105 - v5098)
  t106 = (v5136 + v5123)
  t107 = (v5138 - v5098)
  t108 = (v5181 + v5115)
  t109 = (v5185 + v5115)
  t110 = (v5254 - v5123)
  t111 = (v5893 - v5279)
  t112 = (v5925 + v5918)
  t113 = (v6343 * v6341)
  t114 = (v6349 >> 0x20)
  t115 = (v6358 >> 0x3c)
  t116 = (v6351 >> (zext<64>(extract<7:0>(v6360)) & 0x3f))
  t117 = (v6367 ^ v6345)
  t118 = (v6374 * v6341)
  t119 = (v6381 ^ v6339)
  t120 = (v6396 * v6385)
  t121 = (v6402 ^ v6339)
  t122 = (v6404 ^ v6398)
  t123 = (v6418 * v6385)
  t124 = (v6424 - v6420)
  t125 = extract<63:56>(v2048)
  t126 = extract<55:48>(v2048)
  t127 = extract<47:40>(v2048)
  t128 = extract<39:32>(v2048)
  t129 = extract<31:24>(v2048)
  t130 = extract<23:16>(v2048)
  t131 = extract<15:8>(v2048)
  t132 = extract<63:56>(v2050)
  t133 = extract<55:48>(v2050)
  t134 = extract<47:40>(v2050)
  t135 = extract<39:32>(v2050)
  t136 = extract<31:24>(v2050)
  t137 = extract<23:16>(v2050)
  t138 = extract<15:8>(v2050)
  t139 = extract<63:56>(v2054)
  t140 = extract<55:48>(v2054)
  t141 = extract<47:40>(v2054)
  t142 = extract<39:32>(v2054)
  t143 = extract<31:24>(v2054)
  t144 = extract<23:16>(v2054)
  t145 = extract<15:8>(v2054)
  t146 = extract<63:56>(v2058)
  t147 = extract<55:48>(v2058)
  t148 = extract<47:40>(v2058)
  t149 = extract<39:32>(v2058)
  t150 = extract<31:24>(v2058)
  t151 = extract<23:16>(v2058)
  t152 = extract<15:8>(v2058)
  t153 = extract<63:56>(v2056)
  t154 = extract<55:48>(v2056)
  t155 = extract<47:40>(v2056)
  t156 = extract<39:32>(v2056)
  t157 = extract<31:24>(v2056)
  t158 = extract<23:16>(v2056)
  t159 = extract<15:8>(v2056)
  t160 = extract<63:56>(v2051)
  t161 = extract<55:48>(v2051)
  t162 = extract<47:40>(v2051)
  t163 = extract<39:32>(v2051)
  t164 = extract<31:24>(v2051)
  t165 = extract<23:16>(v2051)
  t166 = extract<15:8>(v2051)
  t167 = extract<63:56>(v2053)
  t168 = extract<55:48>(v2053)
  t169 = extract<47:40>(v2053)
  t170 = extract<39:32>(v2053)
  t171 = extract<31:24>(v2053)
  t172 = extract<23:16>(v2053)
  t173 = extract<15:8>(v2053)
  t174 = extract<63:56>(v2055)
  t175 = extract<55:48>(v2055)
  t176 = extract<47:40>(v2055)
  t177 = extract<39:32>(v2055)
  t178 = extract<31:24>(v2055)
  t179 = extract<23:16>(v2055)
  t180 = extract<15:8>(v2055)
  t181 = extract<63:56>(v2057)
  t182 = extract<55:48>(v2057)
  t183 = extract<47:40>(v2057)
  t184 = extract<39:32>(v2057)
  t185 = extract<31:24>(v2057)
  t186 = extract<23:16>(v2057)
  t187 = extract<15:8>(v2057)
  t188 = extract<63:56>(v2403)
  t189 = extract<55:48>(v2403)
  t190 = extract<47:40>(v2403)
  t191 = extract<39:32>(v2403)
  t192 = extract<31:24>(v2403)
  t193 = extract<23:16>(v2403)
  t194 = extract<15:8>(v2403)
  t195 = extract<63:56>(v2059)
  t196 = extract<55:48>(v2059)
  t197 = extract<47:40>(v2059)
  t198 = extract<39:32>(v2059)
  t199 = extract<31:24>(v2059)
  t200 = extract<23:16>(v2059)
  t201 = extract<15:8>(v2059)
  t202 = extract<63:56>(v2049)
  t203 = extract<55:48>(v2049)
  t204 = extract<47:40>(v2049)
  t205 = extract<39:32>(v2049)
  t206 = extract<31:24>(v2049)
  t207 = extract<23:16>(v2049)
  t208 = extract<15:8>(v2049)
  t209 = extract<63:56>(v3329)
  t210 = extract<55:48>(v3329)
  t211 = extract<47:40>(v3329)
  t212 = extract<39:32>(v3329)
  t213 = extract<31:24>(v3329)
  t214 = extract<23:16>(v3329)
  t215 = extract<15:8>(v3329)
  t216 = (v4238 - v4245)
  t217 = (extract<31:0>(v4507) & 0x5285eb7)
  t218 = (v4489 - v4482)
  t219 = (extract<31:0>(v4498) + zext<?>(v4524))
  t220 = (v4489 - v4539)
  t221 = (v4530 - (v4514 + zext<?>(v4548)))
  t222 = (v4554 + 0x2942f5b)
  t223 = extract<31:0>(v3913)
  t224 = (v4622 & 0x3fffffff)
  t225 = (v4635 & 0x11c28307)
  t226 = (v4638 + v4638)
  t227 = (0x11c28307 + extract<31:0>(v3913))
  t228 = (v4655 & 0x3fffffff)
  t229 = -(v4646)
  t230 = (v4672 + extract<31:0>(v3913))
  t231 = (v4681 + 0x11c28307)
  t232 = (v4690 & 0x3fffffff)
  t233 = extract<31:0>(v4709)
  t234 = (v4716 & 0x3fffffff)
  t235 = (extract<31:0>(v4729) & 0x4d6aef6)
  t236 = (v4699 - v4664)
  t237 = (v4664 - v4625)
  t238 = ((extract<31:0>(v4709) + 0x26b577b) + zext<?>(v4763))
  t239 = (v4769 - v4736)
  t240 = (v4780 - extract<31:0>(v4759))
  t241 = (v4789 & 0x3fffffff)
  t242 = (v4769 & 0x3fffffff)
  t243 = (v4736 | extract<31:0>(v4759))
  t244 = (v4814 - v4845)
  t245 = (v4845 - v4719)
  t246 = (((extract<7:0>(v4824) + zext<?>(v4896)) - (((((~(v4872) & ~(v4876)) == 1) ? 0x1 : 0x0) | ((((~(v4753) & ~(v4757)) == 1) ? 0x1 : 0x0) & ((v4859 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v4831) & 0x4))) + 0x2)
  t247 = zext<?>(v4926)
  t248 = extract<63:56>(v5006)
  t249 = extract<55:48>(v5006)
  t250 = extract<47:40>(v5006)
  t251 = extract<39:32>(v5006)
  t252 = extract<31:24>(v5006)
  t253 = extract<23:16>(v5006)
  t254 = extract<15:8>(v5006)
  t255 = extract<63:56>(v5189)
  t256 = extract<55:48>(v5189)
  t257 = extract<47:40>(v5189)
  t258 = extract<39:32>(v5189)
  t259 = extract<31:24>(v5189)
  t260 = extract<23:16>(v5189)
  t261 = extract<15:8>(v5189)
  t262 = extract<63:56>(v5208)
  t263 = extract<55:48>(v5208)
  t264 = extract<47:40>(v5208)
  t265 = extract<39:32>(v5208)
  t266 = extract<31:24>(v5208)
  t267 = extract<23:16>(v5208)
  t268 = extract<15:8>(v5208)
  t269 = extract<63:56>(v5815)
  t270 = extract<55:48>(v5815)
  t271 = extract<47:40>(v5815)
  t272 = extract<39:32>(v5815)
  t273 = extract<31:24>(v5815)
  t274 = extract<23:16>(v5815)
  t275 = extract<15:8>(v5815)
  t276 = extract<63:56>(v5828)
  t277 = extract<55:48>(v5828)
  t278 = extract<47:40>(v5828)
  t279 = extract<39:32>(v5828)
  t280 = extract<31:24>(v5828)
  t281 = extract<23:16>(v5828)
  t282 = extract<15:8>(v5828)
  t283 = extract<63:56>(v5852)
  t284 = extract<55:48>(v5852)
  t285 = extract<47:40>(v5852)
  t286 = extract<39:32>(v5852)
  t287 = extract<31:24>(v5852)
  t288 = extract<23:16>(v5852)
  t289 = extract<15:8>(v5852)
  t290 = extract<63:56>(v5977)
  t291 = extract<55:48>(v5977)
  t292 = extract<47:40>(v5977)
  t293 = extract<39:32>(v5977)
  t294 = extract<31:24>(v5977)
  t295 = extract<23:16>(v5977)
  t296 = extract<15:8>(v5977)
  t297 = extract<63:56>(v6249)
  t298 = extract<55:48>(v6249)
  t299 = extract<47:40>(v6249)
  t300 = extract<39:32>(v6249)
  t301 = extract<31:24>(v6249)
  t302 = extract<23:16>(v6249)
  t303 = extract<15:8>(v6249)
  t304 = extract<7:0>(v6420)
  t305 = (0x2 * extract<7:0>(v6420))
  t306 = (0x3 * extract<7:0>(v6420))
  t307 = (0x4 * extract<7:0>(v6420))
  t308 = (0x5 * extract<7:0>(v6420))
  t309 = (0x6 * extract<7:0>(v6420))
  t310 = (0x7 * extract<7:0>(v6420))
  t311 = (0x8 * extract<7:0>(v6420))
  t312 = (0x9 * extract<7:0>(v6420))
  t313 = (0xa * extract<7:0>(v6420))
  t314 = (0xb * extract<7:0>(v6420))
  t315 = (0xc * extract<7:0>(v6420))
  t316 = (0xd * extract<7:0>(v6420))
  t317 = (0xe * extract<7:0>(v6420))
  t318 = (0xf * extract<7:0>(v6420))
  t319 = (0x10 * extract<7:0>(v6420))
  t320 = (0x11 * extract<7:0>(v6420))
  t321 = (0x12 * extract<7:0>(v6420))
  t322 = (0x13 * extract<7:0>(v6420))
  t323 = (0x14 * extract<7:0>(v6420))
  t324 = (0x15 * extract<7:0>(v6420))
  t325 = (0x16 * extract<7:0>(v6420))
  t326 = (0x17 * extract<7:0>(v6420))
  t327 = (0x18 * extract<7:0>(v6420))
  t328 = (0x19 * extract<7:0>(v6420))
  t329 = (0x1a * extract<7:0>(v6420))
  t330 = (0x1b * extract<7:0>(v6420))
  t331 = (0x1c * extract<7:0>(v6420))
  t332 = (0x1d * extract<7:0>(v6420))
  t333 = (0x1e * extract<7:0>(v6420))
  t334 = (0x1f * extract<7:0>(v6420))
  t335 = (0x20 * extract<7:0>(v6420))
  t336 = (0x21 * extract<7:0>(v6420))
  t337 = (0x22 * extract<7:0>(v6420))
  t338 = (0x23 * extract<7:0>(v6420))
  t339 = (0x24 * extract<7:0>(v6420))
  t340 = (0x25 * extract<7:0>(v6420))
  t341 = (0x26 * extract<7:0>(v6420))
  t342 = (0x27 * extract<7:0>(v6420))
  t343 = (0x28 * extract<7:0>(v6420))
  t344 = (0x29 * extract<7:0>(v6420))
  t345 = (0x2a * extract<7:0>(v6420))
  t346 = (0x2b * extract<7:0>(v6420))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1422f47ad: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140d5039d: mov rbp, rsp
    rbp = v2770;

    // 0x140d503a7: mov r13, r12
    r13 = v2673;

    // 0x140d503aa: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x140d503b2: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x140d503c1: mov rbx, qword ptr [r12 + 0xf0]
    rbx = v2406;

    // 0x140d503c9: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x140d50442: sub rcx, rax
    rcx = v2915;

    // 0x140d50459: mov r14, r11
    r14 = v2794;

    // 0x140d50460: add r9, rax
    r9 = v2945;

    // 0x140d50463: add r9, rdi
    r9 = v2966;

    // 0x140d504ab: add rcx, rdi
    rcx = v3043;

    // 0x140d504bf: mov r8, rbx
    r8 = v2809;

    // 0x140d504c2: xor r8, rax
    r8 = v3070;

    // 0x140d504c9: mov rcx, r8
    rcx = v3081;

    // 0x140d504d0: mov rdi, r8
    rdi = v3081;

    // 0x140d504e4: mov r10, rbx
    r10 = v2809;

    // 0x140d504e7: xor r10, r9
    r10 = v3110;

    // 0x140d504ee: mov rcx, r10
    rcx = v3121;

    // 0x140d504f5: mov r11, r10
    r11 = v3121;

    // 0x140d50517: mov r9, rbx
    r9 = v2809;

    // 0x140d5051a: xor r9, r8
    r9 = v3172;

    // 0x140d50521: mov rcx, r9
    rcx = v3183;

    // 0x140d50528: mov rax, r9
    rax = v3183;

    // 0x140d50546: mov r9, rbx
    r9 = v2809;

    // 0x140d50549: xor r9, r8
    r9 = v3230;

    // 0x140d50550: mov rcx, r9
    rcx = v3241;

    // 0x140d50557: mov r10, r9
    r10 = v3241;

    // 0x140d50596: mov r8, qword ptr [r12 + 0x30]
    r8 = v2050;

    // 0x140d5059b: add r8, rax
    r8 = t1;

    // 0x140d505cd: mov r10, rbx
    r10 = v2809;

    // 0x140d505d0: xor r10, r9
    r10 = v3392;

    // 0x140d505d7: mov rcx, r10
    rcx = v3403;

    // 0x140d505de: mov r11, r10
    r11 = v3403;

    // 0x140d5060a: mov r12, rcx
    r12 = v3464;

    // 0x140d5061e: mov r10, rbx
    r10 = v2809;

    // 0x140d50621: xor r10, r9
    r10 = v3484;

    // 0x140d50628: mov rcx, r10
    rcx = v3495;

    // 0x140d5062f: mov r8, r10
    r8 = v3495;

    // 0x140d50643: mov r14, rbx
    r14 = v2809;

    // 0x140d50646: xor r14, r11
    r14 = v3524;

    // 0x140d5064d: mov rcx, r14
    rcx = v3535;

    // 0x140d50654: mov rdi, r14
    rdi = v3535;

    // 0x140d50686: mov r9, rbx
    r9 = v2809;

    // 0x140d50689: xor r9, r8
    r9 = v3602;

    // 0x140d50690: mov rcx, r9
    rcx = v3613;

    // 0x140d50697: mov r11, r9
    r11 = v3613;

    // 0x140d506d4: sub r9, rax
    r9 = v3704;

    // 0x140d506ec: mov r11, rbx
    r11 = v2809;

    // 0x140d506f3: xor r11, r10
    r11 = v3727;

    // 0x140d506fa: mov rcx, r11
    rcx = v3749;

    // 0x140d50701: mov r14, r11
    r14 = v3749;

    // 0x140d50708: shr r14, cl
    r14 = v3764;

    // 0x140d5073f: mov r8, rbx
    r8 = v2809;

    // 0x140d50742: xor r8, rdx
    r8 = v3826;

    // 0x140d50749: mov rcx, r8
    rcx = v3837;

    // 0x140d50750: mov r10, r8
    r10 = v3837;

    // 0x140d50768: add r9, rax
    r9 = v3669;

    // 0x140d5076b: mov rdi, r10
    rdi = v3877;

    // 0x140d5076e: sub rdi, r9
    rdi = v3903;

    // 0x140d50771: mov rax, qword ptr [r13 + 0x88]
    rax = v2058;

    // 0x140d50778: mov rbx, r13
    rbx = v2792;

    // 0x140d50785: mov r10, rax
    r10 = v3913;

    // 0x140d50788: xor r10, r8
    r10 = t2;

    // 0x140d5078b: imul r10, r8
    r10 = t3;

    // 0x140d5078f: mov rcx, r10
    rcx = v3928;

    // 0x140d50792: shr rcx, 0x3c
    rcx = t4;

    // 0x140d50796: mov r13, r10
    r13 = v3928;

    // 0x140d50799: shr r13, 0x20
    r13 = t5;

    // 0x140d5079d: shr r13, cl
    r13 = t6;

    // 0x140d507bf: sub rdi, r9
    rdi = v3982;

    // 0x140d507c2: sub rdi, rdx
    rdi = v3984;

    // 0x140d507c5: xor r13, r10
    r13 = t7;

    // 0x140d507c8: imul r13, r8
    r13 = t8;

    // 0x140d507d6: mov r10, rax
    r10 = v3913;

    // 0x140d507d9: xor r10, r8
    r10 = t9;

    // 0x140d507dc: imul r10, r8
    r10 = t10;

    // 0x140d507e0: mov rcx, r10
    rcx = v4022;

    // 0x140d507e3: shr rcx, 0x3c
    rcx = t11;

    // 0x140d507e7: mov r11, r10
    r11 = v4022;

    // 0x140d507ea: shr r11, 0x20
    r11 = t12;

    // 0x140d507ee: shr r11, cl
    r11 = t13;

    // 0x140d507f1: xor r11, r10
    r11 = t14;

    // 0x140d507f4: imul r11, r8
    r11 = t15;

    // 0x140d507f8: xor r11, r13
    r11 = t16;

    // 0x140d50805: xor r8, r11
    r8 = t17;

    // 0x140d50812: mov r11, rax
    r11 = v3913;

    // 0x140d50815: xor r11, r10
    r11 = t18;

    // 0x140d50818: imul r11, r10
    r11 = t19;

    // 0x140d5081c: mov rcx, r11
    rcx = v4089;

    // 0x140d5081f: shr rcx, 0x3c
    rcx = t20;

    // 0x140d50823: mov r14, r11
    r14 = v4089;

    // 0x140d50826: shr r14, 0x20
    r14 = t21;

    // 0x140d5082a: shr r14, cl
    r14 = t22;

    // 0x140d5082d: xor r14, r11
    r14 = t23;

    // 0x140d50830: imul r14, r10
    r14 = t24;

    // 0x140d50834: xor r14, r13
    r14 = t25;

    // 0x140d50841: xor rcx, r14
    rcx = t26;

    // 0x140d50856: or rcx, r8
    rcx = t27;

    // 0x140d50859: sete r8b
    r8 = t28;

    // 0x140d5085d: and r8b, sil
    r8 = t29;

    // 0x140d5086a: mov r10, rax
    r10 = v3913;

    // 0x140d5086d: xor r10, rsi
    r10 = t30;

    // 0x140d50870: imul r10, rsi
    r10 = t31;

    // 0x140d50874: mov rcx, r10
    rcx = v4198;

    // 0x140d50877: shr rcx, 0x3c
    rcx = t32;

    // 0x140d5087b: mov r11, r10
    r11 = v4198;

    // 0x140d5087e: shr r11, 0x20
    r11 = t33;

    // 0x140d50882: shr r11, cl
    r11 = t34;

    // 0x140d50885: xor r11, r10
    r11 = t35;

    // 0x140d50888: imul r11, rsi
    r11 = t36;

    // 0x140d5088c: xor r11, r13
    r11 = t37;

    // 0x140d5089e: sete sil
    rsi = t38;

    // 0x140d508a2: mov r14, rsi
    r14 = v4262;

    // 0x140d508af: mov r10, rax
    r10 = v3913;

    // 0x140d508b2: xor r10, rsi
    r10 = t39;

    // 0x140d508b5: imul r10, rsi
    r10 = t40;

    // 0x140d508b9: mov rcx, r10
    rcx = v4277;

    // 0x140d508bc: shr rcx, 0x3c
    rcx = t41;

    // 0x140d508c0: mov r11, r10
    r11 = v4277;

    // 0x140d508c3: shr r11, 0x20
    r11 = t42;

    // 0x140d508c7: shr r11, cl
    r11 = t43;

    // 0x140d508d1: xor r11, r10
    r11 = t44;

    // 0x140d508d4: imul r11, rsi
    r11 = t45;

    // 0x140d508d8: xor r11, r13
    r11 = t46;

    // 0x140d508db: sub r11, r9
    r11 = v4326;

    // 0x140d508de: sub r11, rdx
    r11 = v4333;

    // 0x140d508e1: sub r11, rdi
    r11 = v4341;

    // 0x140d508ee: add rcx, r11
    rcx = t47;

    // 0x140d508f1: mov r15, rbx
    r15 = v3915;

    // 0x140d508f4: mov rsi, qword ptr [rbx]
    rsi = v2710;

    // 0x140d508fb: add r9, rsi
    r9 = v4369;

    // 0x140d508fe: add r9, rdx
    r9 = v4382;

    // 0x140d50901: add r9, rdi
    r9 = v4390;

    // 0x140d50915: mov r13, r14
    r13 = v4308;

    // 0x140d50918: add rdx, rcx
    rdx = v4408;

    // 0x140d50929: and rcx, rax
    rcx = t48;

    // 0x140d5092c: add rcx, rcx
    rcx = t49;

    // 0x140d50939: add rdx, rax
    rdx = t50;

    // 0x140d5093c: mov rsi, rdx
    rsi = v4460;

    // 0x140d5093f: sub rdx, rcx
    rdx = t51;

    // 0x140d5094c: mov r8, rax
    r8 = v3913;

    // 0x140d5094f: and r8, rdi
    r8 = t52;

    // 0x140d50952: and rsi, rdi
    rsi = t53;

    // 0x140d50955: mov rcx, rax
    rcx = v3913;

    // 0x140d50958: shr rcx, 0x25
    rcx = t54;

    // 0x140d5095c: mov r9, rax
    r9 = v3913;

    // 0x140d5095f: shr r9, 0x24
    r9 = t55;

    // 0x140d50963: and r9d, 0x5285eb7
    r9 = t56;

    // 0x140d5096d: adc ecx, 0
    rcx = t57;

    // 0x140d50970: and rdx, rdi
    rdx = t58;

    // 0x140d50976: sbb ecx, r9d
    rcx = t59;

    // 0x140d50979: add ecx, 0x2942f5b
    rcx = t60;

    // 0x140d5097f: shl rcx, 0x25
    rcx = t61;

    // 0x140d50983: or rcx, rdx
    rcx = t62;

    // 0x140d50986: mov rdx, r12
    rdx = v3819;

    // 0x140d50989: or rdx, qword ptr [rbp - 0x38]
    rdx = v3686;

    // 0x140d50991: mov r12, qword ptr [rbx + 8]
    r12 = v2048;

    // 0x140d50995: sub r12, rcx
    r12 = t63;

    // 0x140d509a1: mov r11d, eax
    r11 = t64;

    // 0x140d509a4: and r11d, ebx
    r11 = t65;

    // 0x140d509ad: mov esi, eax
    rsi = t66;

    // 0x140d509af: and esi, r14d
    rsi = t67;

    // 0x140d509b2: add esi, esi
    rsi = t68;

    // 0x140d509b4: add r14d, eax
    r14 = t69;

    // 0x140d509b7: and r14d, ebx
    r14 = t70;

    // 0x140d509ba: neg esi
    rsi = t71;

    // 0x140d509bc: add esi, eax
    rsi = t72;

    // 0x140d509be: add esi, 0x11c28307
    rsi = t73;

    // 0x140d509c4: and esi, ebx
    rsi = t74;

    // 0x140d509c6: mov rdi, rax
    rdi = v3913;

    // 0x140d509c9: shr rdi, 0x1e
    rdi = t75;

    // 0x140d509cd: mov r8d, edi
    r8 = t76;

    // 0x140d509d0: and r8d, ebx
    r8 = t77;

    // 0x140d509d3: mov r10, rax
    r10 = v3913;

    // 0x140d509d6: shr r10, 0x1d
    r10 = t78;

    // 0x140d509da: and r10d, 0x4d6aef6
    r10 = t79;

    // 0x140d509e7: seta r9b
    r9 = t80;

    // 0x140d509ee: adc edi, 0x26b577b
    rdi = t81;

    // 0x140d509f4: mov r11d, edi
    r11 = t81;

    // 0x140d509f7: sub r11d, r10d
    r11 = t82;

    // 0x140d509fa: sub r11d, r9d
    r11 = t83;

    // 0x140d509fd: mov r14d, r11d
    r14 = t83;

    // 0x140d50a00: shl r11, 0x1e
    r11 = t84;

    // 0x140d50a04: or rsi, r11
    rsi = t85;

    // 0x140d50a07: and r14d, ebx
    r14 = t86;

    // 0x140d50a0a: mov r11, rax
    r11 = v3913;

    // 0x140d50a0d: shr r11, 0x3c
    r11 = t87;

    // 0x140d50a11: shr rax, 0x3b
    rax = t88;

    // 0x140d50a15: and al, 4
    rax = t89;

    // 0x140d50a17: and edi, ebx
    rdi = t90;

    // 0x140d50a19: or r10d, r9d
    r10 = t91;

    // 0x140d50a1c: sete r10b
    r10 = t92;

    // 0x140d50a20: and r9b, r10b
    r9 = t93;

    // 0x140d50a26: seta r10b
    r10 = t94;

    // 0x140d50a2a: or r10b, r9b
    r10 = t95;

    // 0x140d50a2d: or r10b, al
    r10 = t96;

    // 0x140d50a33: adc r11b, 0
    r11 = t97;

    // 0x140d50a37: sub r11b, r10b
    r11 = t98;

    // 0x140d50a3a: add r11b, 2
    r11 = t99;

    // 0x140d50a3e: movzx eax, r11b
    rax = t100;

    // 0x140d50a42: shl rax, 0x3c
    rax = t101;

    // 0x140d50a50: and rsi, rdi
    rsi = t102;

    // 0x140d50a53: sub rsi, rcx
    rsi = t103;

    // 0x140d50a56: add rsi, rax
    rsi = t104;

    // 0x140d50a59: lea rax, [rdx + rcx]
    rax = v4579;

    // 0x140d50a5d: sub rsi, rdx
    rsi = v4954;

    // 0x140d50a60: sub r12, rdx
    r12 = v4608;

    // 0x140d50a63: mov rdi, qword ptr [rbp - 0x30]
    rdi = v4154;

    // 0x140d50a6b: add rax, rsi
    rax = v4962;

    // 0x140d50a6e: sub r12, rsi
    r12 = v4972;

    // 0x140d50a75: add r12, rax
    r12 = v4986;

    // 0x140d50a8a: mov r8, r15
    r8 = v4367;

    // 0x140d50a8d: mov rcx, qword ptr [r15 + 0x150]
    rcx = v2403;

    // 0x140d50a94: mov r15, qword ptr [rbp - 0x60]
    r15 = v2809;

    // 0x140d50a9b: sub rcx, rdx
    rcx = v5037;

    // 0x140d50a9e: mov r12, rdi
    r12 = v4980;

    // 0x140d50aa1: or r12, r13
    r12 = v4420;

    // 0x140d50aa4: mov r10, r13
    r10 = v4420;

    // 0x140d50aab: mov r9, qword ptr [rbp - 0x28]
    r9 = v4588;

    // 0x140d50aaf: or r12, r9
    r12 = v5073;

    // 0x140d50ab6: add r12, rdx
    r12 = v5041;

    // 0x140d50ac3: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2811;

    // 0x140d50aca: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3329;

    // 0x140d50ace: sub rsi, rcx
    rsi = t105;

    // 0x140d50ad4: mov r13, qword ptr [r8 + 0x158]
    r13 = v2059;

    // 0x140d50adf: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3308;

    // 0x140d50ae3: add rdx, r13
    rdx = t106;

    // 0x140d50ae6: sub rdx, rcx
    rdx = t107;

    // 0x140d50af6: or rcx, r10
    rcx = v5167;

    // 0x140d50af9: imul rsi, rcx
    rsi = v5107;

    // 0x140d50afd: imul rdx, rcx
    rdx = v5146;

    // 0x140d50b01: add rsi, rax
    rsi = t108;

    // 0x140d50b08: add rdx, rax
    rdx = t109;

    // 0x140d50b14: mov r14, r15
    r14 = v5039;

    // 0x140d50b1a: mov rsi, r15
    rsi = v5039;

    // 0x140d50b24: mov r8, qword ptr [r8 + 0x170]
    r8 = v2049;

    // 0x140d50b2b: sub r8, r13
    r8 = t110;

    // 0x140d50b36: add r13, r9
    r13 = v5123;

    // 0x140d50b40: mov r9, rdi
    r9 = v5287;

    // 0x140d50b52: add r9, rax
    r9 = v5300;

    // 0x140d50b5c: mov r10, rax
    r10 = v5323;

    // 0x140d50b63: add r10, r9
    r10 = v5315;

    // 0x140d50bd4: mov rax, rcx
    rax = v5353;

    // 0x140d50bf6: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v2974;

    // 0x140d50bfd: mov r9, qword ptr [rbp - 0x90]
    r9 = v3051;

    // 0x140d50c82: mov rdi, qword ptr [rbp - 0x68]
    rdi = v4422;

    // 0x140d50c86: mov rax, qword ptr [rbp - 0x40]
    rax = v5035;

    // 0x140d50c8d: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5006;

    // 0x140d50c95: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5189;

    // 0x140d50ca4: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5208;

    // 0x140d50caf: mov r12, rax
    r12 = v5802;

    // 0x140d50cda: sub rdx, r13
    rdx = t111;

    // 0x140d50cdd: add rdx, rax
    rdx = t112;

    // 0x140d50ce0: sub r8, qword ptr [rbp - 0x10]
    r8 = v5256;

    // 0x140d50ce4: mov r9, qword ptr [rbp - 0x30]
    r9 = v4154;

    // 0x140d50cec: add r13, rdx
    r13 = v5279;

    // 0x140d50cef: sub r8, rdx
    r8 = v5941;

    // 0x140d50cf2: mov r10, qword ptr [rbp - 0x48]
    r10 = v4420;

    // 0x140d50cfa: add r8, r13
    r8 = v5955;

    // 0x140d50d0f: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3348;

    // 0x140d50d1e: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3877;

    // 0x140d50d25: sub rcx, rax
    rcx = v6014;

    // 0x140d50d28: mov rsi, rcx
    rsi = v6022;

    // 0x140d50d41: add rdx, rax
    rdx = v6046;

    // 0x140d50d51: add rax, rcx
    rax = v6064;

    // 0x140d50d66: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3464;

    // 0x140d50d89: add rdx, rcx
    rdx = v6105;

    // 0x140d50d91: sub rcx, rdx
    rcx = v6101;

    // 0x140d50d9e: add rsi, rcx
    rsi = v6127;

    // 0x140d50da5: sub rcx, rsi
    rcx = v6119;

    // 0x140d50dac: add rax, qword ptr [rbp - 0xa8]
    rax = v2796;

    // 0x140d50db3: add rax, rdx
    rax = v6153;

    // 0x140d50db6: add rax, rsi
    rax = v6161;

    // 0x140d50db9: add rax, rcx
    rax = v6169;

    // 0x140d50dd3: pop rbp
    rbp = v2057;

    // 0x1404997b3: mov rsp, r12
    rsp = v5865;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5815;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5828;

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
    rax = v2406;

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

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v5086;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v5852;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v5977;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140247138: mov rax, rcx
    rax = v6229;

    // 0x14024713b: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x140247145: mov r9, rcx
    r9 = v6229;

    // 0x140247148: imul r9, r8
    r9 = t113;

    // 0x14024714c: mov r10, r9
    r10 = v6345;

    // 0x14024714f: shr r10, 0x20
    r10 = t114;

    // 0x140247153: mov rcx, r9
    rcx = v6345;

    // 0x140247156: shr rcx, 0x3c
    rcx = t115;

    // 0x14024715a: shr r10, cl
    r10 = t116;

    // 0x14024715d: xor r10, r9
    r10 = t117;

    // 0x140247160: imul r10, r8
    r10 = t118;

    // 0x140247164: xor r10, rax
    r10 = t119;

    // 0x140247167: mov bl, byte ptr [rdx + 8]
    rbx = 0x0;

    // 0x14024716a: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x14024717d: imul rdx, r10
    rdx = t120;

    // 0x14024718b: xor rcx, rax
    rcx = t121;

    // 0x14024718e: xor rcx, rdx
    rcx = t122;

    // 0x14024719b: imul rax, r10
    rax = t123;

    // 0x1402471a6: sub rdx, rax
    rdx = t124;

    // 0x1402471a9: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t125;
    *(uint8_t*)0x7fff001fee4e = t126;
    *(uint8_t*)0x7fff001fee4d = t127;
    *(uint8_t*)0x7fff001fee4c = t128;
    *(uint8_t*)0x7fff001fee4b = t129;
    *(uint8_t*)0x7fff001fee4a = t130;
    *(uint8_t*)0x7fff001fee49 = t131;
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
    *(uint8_t*)0x7fff001fee77 = t132;
    *(uint8_t*)0x7fff001fee76 = t133;
    *(uint8_t*)0x7fff001fee75 = t134;
    *(uint8_t*)0x7fff001fee74 = t135;
    *(uint8_t*)0x7fff001fee73 = t136;
    *(uint8_t*)0x7fff001fee72 = t137;
    *(uint8_t*)0x7fff001fee71 = t138;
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
    *(uint8_t*)0x7fff001fee97 = t139;
    *(uint8_t*)0x7fff001fee96 = t140;
    *(uint8_t*)0x7fff001fee95 = t141;
    *(uint8_t*)0x7fff001fee94 = t142;
    *(uint8_t*)0x7fff001fee93 = t143;
    *(uint8_t*)0x7fff001fee92 = t144;
    *(uint8_t*)0x7fff001fee91 = t145;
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
    *(uint8_t*)0x7fff001feecf = t146;
    *(uint8_t*)0x7fff001feece = t147;
    *(uint8_t*)0x7fff001feecd = t148;
    *(uint8_t*)0x7fff001feecc = t149;
    *(uint8_t*)0x7fff001feecb = t150;
    *(uint8_t*)0x7fff001feeca = t151;
    *(uint8_t*)0x7fff001feec9 = t152;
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
    *(uint8_t*)0x7fff001fee27 = t153;
    *(uint8_t*)0x7fff001fee26 = t154;
    *(uint8_t*)0x7fff001fee25 = t155;
    *(uint8_t*)0x7fff001fee24 = t156;
    *(uint8_t*)0x7fff001fee23 = t157;
    *(uint8_t*)0x7fff001fee22 = t158;
    *(uint8_t*)0x7fff001fee21 = t159;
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
    *(uint8_t*)0x7fff001fef2f = t160;
    *(uint8_t*)0x7fff001fef2e = t161;
    *(uint8_t*)0x7fff001fef2d = t162;
    *(uint8_t*)0x7fff001fef2c = t163;
    *(uint8_t*)0x7fff001fef2b = t164;
    *(uint8_t*)0x7fff001fef2a = t165;
    *(uint8_t*)0x7fff001fef29 = t166;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t167;
    *(uint8_t*)0x7fff001fef3e = t168;
    *(uint8_t*)0x7fff001fef3d = t169;
    *(uint8_t*)0x7fff001fef3c = t170;
    *(uint8_t*)0x7fff001fef3b = t171;
    *(uint8_t*)0x7fff001fef3a = t172;
    *(uint8_t*)0x7fff001fef39 = t173;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t174;
    *(uint8_t*)0x7fff001fef46 = t175;
    *(uint8_t*)0x7fff001fef45 = t176;
    *(uint8_t*)0x7fff001fef44 = t177;
    *(uint8_t*)0x7fff001fef43 = t178;
    *(uint8_t*)0x7fff001fef42 = t179;
    *(uint8_t*)0x7fff001fef41 = t180;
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
    *(uint8_t*)0x7fff001fef67 = t181;
    *(uint8_t*)0x7fff001fef66 = t182;
    *(uint8_t*)0x7fff001fef65 = t183;
    *(uint8_t*)0x7fff001fef64 = t184;
    *(uint8_t*)0x7fff001fef63 = t185;
    *(uint8_t*)0x7fff001fef62 = t186;
    *(uint8_t*)0x7fff001fef61 = t187;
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
    *(uint8_t*)0x7fff001fef97 = t188;
    *(uint8_t*)0x7fff001fef96 = t189;
    *(uint8_t*)0x7fff001fef95 = t190;
    *(uint8_t*)0x7fff001fef94 = t191;
    *(uint8_t*)0x7fff001fef93 = t192;
    *(uint8_t*)0x7fff001fef92 = t193;
    *(uint8_t*)0x7fff001fef91 = t194;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t195;
    *(uint8_t*)0x7fff001fef9e = t196;
    *(uint8_t*)0x7fff001fef9d = t197;
    *(uint8_t*)0x7fff001fef9c = t198;
    *(uint8_t*)0x7fff001fef9b = t199;
    *(uint8_t*)0x7fff001fef9a = t200;
    *(uint8_t*)0x7fff001fef99 = t201;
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
    *(uint8_t*)0x7fff001fefb7 = t202;
    *(uint8_t*)0x7fff001fefb6 = t203;
    *(uint8_t*)0x7fff001fefb5 = t204;
    *(uint8_t*)0x7fff001fefb4 = t205;
    *(uint8_t*)0x7fff001fefb3 = t206;
    *(uint8_t*)0x7fff001fefb2 = t207;
    *(uint8_t*)0x7fff001fefb1 = t208;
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

    // 0x1403972b1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1422f47be: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1422f47cf: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140d5039c: push rbp
    *(uint8_t*)0x7fff001fee37 = t181;
    *(uint8_t*)0x7fff001fee36 = t182;
    *(uint8_t*)0x7fff001fee35 = t183;
    *(uint8_t*)0x7fff001fee34 = t184;
    *(uint8_t*)0x7fff001fee33 = t185;
    *(uint8_t*)0x7fff001fee32 = t186;
    *(uint8_t*)0x7fff001fee31 = t187;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140d503ba: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v2796;

    // 0x140d503ea: cmp r15, rax
    *(bytes<0>*)<sym> = 0xfd50f7fe000b8af6;

    // 0x140d50418: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xa9ae0fc21775eba1;

    // 0x140d5042b: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xa9ae0fc21775eba2;

    // 0x140d5045c: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v2794;

    // 0x140d50466: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x9b;
    *(uint8_t*)0x7fff001fed96 = 0x7f;
    *(uint8_t*)0x7fff001fed95 = 0xa5;
    *(uint8_t*)0x7fff001fed94 = 0x47;
    *(uint8_t*)0x7fff001fed93 = 0xab;
    *(uint8_t*)0x7fff001fed92 = 0x94;
    *(uint8_t*)0x7fff001fed91 = 0xf9;
    *(uint64_t*)0x7fff001fed90 = v2974;

    // 0x140d504ae: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x24;
    *(uint8_t*)0x7fff001feda1 = 0x71;
    *(uint64_t*)0x7fff001feda0 = v3051;

    // 0x140d50592: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3308;

    // 0x140d5059e: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t209;
    *(uint8_t*)0x7fff001fee1e = t210;
    *(uint8_t*)0x7fff001fee1d = t211;
    *(uint8_t*)0x7fff001fee1c = t212;
    *(uint8_t*)0x7fff001fee1b = t213;
    *(uint8_t*)0x7fff001fee1a = t214;
    *(uint8_t*)0x7fff001fee19 = t215;
    *(uint64_t*)0x7fff001fee18 = v3329;

    // 0x140d505a5: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0xf6;
    *(uint8_t*)0x7fff001fed9e = 0x9b;
    *(uint8_t*)0x7fff001fed9d = 0xe3;
    *(uint8_t*)0x7fff001fed9c = 0x33;
    *(uint8_t*)0x7fff001fed9b = 0x8c;
    *(uint8_t*)0x7fff001fed9a = 0x1b;
    *(uint8_t*)0x7fff001fed99 = 0xf5;
    *(uint64_t*)0x7fff001fed98 = v3348;

    // 0x140d505fc: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xc35d4689d274e2ce;

    // 0x140d5060d: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3464;

    // 0x140d506bc: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = 0x6d;
    *(uint8_t*)0x7fff001fedde = 0x6f;
    *(uint8_t*)0x7fff001feddd = 0x59;
    *(uint8_t*)0x7fff001feddc = 0x12;
    *(uint8_t*)0x7fff001feddb = 0xab;
    *(uint8_t*)0x7fff001fedda = 0x91;
    *(uint8_t*)0x7fff001fedd9 = 0x42;
    *(uint64_t*)0x7fff001fedd8 = v2811;

    // 0x140d506c6: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3686;

    // 0x140d506ef: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v2809;

    // 0x140d50722: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xfd2f5c79577abd0a;

    // 0x140d50764: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0xf;
    *(uint8_t*)0x7fff001fedb6 = 0xfb;
    *(uint8_t*)0x7fff001fedb5 = 0x7e;
    *(uint8_t*)0x7fff001fedb4 = 0x9b;
    *(uint8_t*)0x7fff001fedb3 = 0xf6;
    *(uint8_t*)0x7fff001fedb2 = 0xb2;
    *(uint8_t*)0x7fff001fedb1 = 0x8;
    *(uint64_t*)0x7fff001fedb0 = v3877;

    // 0x140d507b1: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3819;

    // 0x140d5084e: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4154;

    // 0x140d5089b: cmp r11, rcx
    *(bytes<0>*)<sym> = t216;

    // 0x140d508f7: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x54;
    *(uint8_t*)0x7fff001fedbe = 0x52;
    *(uint8_t*)0x7fff001fedbd = 0x49;
    *(uint8_t*)0x7fff001fedbc = 0x88;
    *(uint8_t*)0x7fff001fedbb = 0x2;
    *(uint8_t*)0x7fff001fedba = 0xd2;
    *(uint8_t*)0x7fff001fedb9 = 0xc2;
    *(uint64_t*)0x7fff001fedb8 = v4369;

    // 0x140d5091b: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x1b;
    *(uint8_t*)0x7fff001fedce = 0xff;
    *(uint8_t*)0x7fff001fedcd = 0x14;
    *(uint8_t*)0x7fff001fedcc = 0x1c;
    *(uint8_t*)0x7fff001fedcb = 0xcd;
    *(uint8_t*)0x7fff001fedca = 0x59;
    *(uint8_t*)0x7fff001fedc9 = 0x4;
    *(uint64_t*)0x7fff001fedc8 = v4422;

    // 0x140d50963: and r9d, 0x5285eb7
    *(bytes<0>*)<sym> = t217;

    // 0x140d5096a: cmp rsi, r8
    *(bytes<0>*)<sym> = t218;

    // 0x140d5096d: adc ecx, 0
    *(bytes<0>*)<sym> = t219;

    // 0x140d50973: cmp rsi, rdx
    *(bytes<0>*)<sym> = t220;

    // 0x140d50976: sbb ecx, r9d
    *(bytes<0>*)<sym> = t221;

    // 0x140d50979: add ecx, 0x2942f5b
    *(bytes<0>*)<sym> = t222;

    // 0x140d5098d: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4588;

    // 0x140d509a1: mov r11d, eax
    *(bytes<0>*)<sym> = t223;

    // 0x140d509a4: and r11d, ebx
    *(bytes<0>*)<sym> = t224;

    // 0x140d509ad: mov esi, eax
    *(bytes<0>*)<sym> = t223;

    // 0x140d509af: and esi, r14d
    *(bytes<0>*)<sym> = t225;

    // 0x140d509b2: add esi, esi
    *(bytes<0>*)<sym> = t226;

    // 0x140d509b4: add r14d, eax
    *(bytes<0>*)<sym> = t227;

    // 0x140d509b7: and r14d, ebx
    *(bytes<0>*)<sym> = t228;

    // 0x140d509ba: neg esi
    *(bytes<0>*)<sym> = t229;

    // 0x140d509bc: add esi, eax
    *(bytes<0>*)<sym> = t230;

    // 0x140d509be: add esi, 0x11c28307
    *(bytes<0>*)<sym> = t231;

    // 0x140d509c4: and esi, ebx
    *(bytes<0>*)<sym> = t232;

    // 0x140d509cd: mov r8d, edi
    *(bytes<0>*)<sym> = t233;

    // 0x140d509d0: and r8d, ebx
    *(bytes<0>*)<sym> = t234;

    // 0x140d509da: and r10d, 0x4d6aef6
    *(bytes<0>*)<sym> = t235;

    // 0x140d509e4: cmp esi, r14d
    *(bytes<0>*)<sym> = t236;

    // 0x140d509eb: cmp r14d, r11d
    *(bytes<0>*)<sym> = t237;

    // 0x140d509ee: adc edi, 0x26b577b
    *(bytes<0>*)<sym> = t238;

    // 0x140d509f7: sub r11d, r10d
    *(bytes<0>*)<sym> = t239;

    // 0x140d509fa: sub r11d, r9d
    *(bytes<0>*)<sym> = t240;

    // 0x140d50a07: and r14d, ebx
    *(bytes<0>*)<sym> = t241;

    // 0x140d50a17: and edi, ebx
    *(bytes<0>*)<sym> = t242;

    // 0x140d50a19: or r10d, r9d
    *(bytes<0>*)<sym> = t243;

    // 0x140d50a23: cmp r14d, edi
    *(bytes<0>*)<sym> = t244;

    // 0x140d50a30: cmp edi, r8d
    *(bytes<0>*)<sym> = t245;

    // 0x140d50a3e: movzx eax, r11b
    *(bytes<0>*)<sym> = t246;
    *(bytes<0>*)<sym> = t247;

    // 0x140d50a78: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = t248;
    *(uint8_t*)0x7fff001fede6 = t249;
    *(uint8_t*)0x7fff001fede5 = t250;
    *(uint8_t*)0x7fff001fede4 = t251;
    *(uint8_t*)0x7fff001fede3 = t252;
    *(uint8_t*)0x7fff001fede2 = t253;
    *(uint8_t*)0x7fff001fede1 = t254;
    *(uint64_t*)0x7fff001fede0 = v5006;

    // 0x140d50aa7: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4420;

    // 0x140d50adb: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xee;
    *(uint64_t*)0x7fff001fedf0 = v5035;

    // 0x140d50b04: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t255;
    *(uint8_t*)0x7fff001fee1e = t256;
    *(uint8_t*)0x7fff001fee1d = t257;
    *(uint8_t*)0x7fff001fee1c = t258;
    *(uint8_t*)0x7fff001fee1b = t259;
    *(uint8_t*)0x7fff001fee1a = t260;
    *(uint8_t*)0x7fff001fee19 = t261;
    *(uint64_t*)0x7fff001fee18 = v5189;

    // 0x140d50b0b: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t262;
    *(uint8_t*)0x7fff001fee16 = t263;
    *(uint8_t*)0x7fff001fee15 = t264;
    *(uint8_t*)0x7fff001fee14 = t265;
    *(uint8_t*)0x7fff001fee13 = t266;
    *(uint8_t*)0x7fff001fee12 = t267;
    *(uint8_t*)0x7fff001fee11 = t268;
    *(uint64_t*)0x7fff001fee10 = v5208;

    // 0x140d50b32: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5264;

    // 0x140d50b4e: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5300;

    // 0x140d50b99: cmp r10d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d50ba2: cmp edx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d50bde: cmp qword ptr [rbp - 8], r9
    *(bytes<0>*)<sym> = v5300;

    // 0x140d50be6: cmp rcx, r9
    *(bytes<0>*)<sym> = v5353;

    // 0x140d50c04: mov qword ptr [rsi + rdi], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x24;
    *(uint8_t*)0x7fff001ff009 = 0x71;
    *(uint64_t*)0x7fff001ff008 = v5570;

    // 0x140d50c58: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d50c6a: cmp eax, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d50c74: test ecx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d50c80: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d50c8a: mov qword ptr [rax], rdi
    *(uint8_t*)0x7fff001fee47 = 0x1b;
    *(uint8_t*)0x7fff001fee46 = 0xff;
    *(uint8_t*)0x7fff001fee45 = 0x14;
    *(uint8_t*)0x7fff001fee44 = 0x1c;
    *(uint8_t*)0x7fff001fee43 = 0xcd;
    *(uint8_t*)0x7fff001fee42 = 0x59;
    *(uint8_t*)0x7fff001fee41 = 0x4;
    *(uint64_t*)0x7fff001fee40 = v5800;

    // 0x140d50c91: mov qword ptr [rax + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t269;
    *(uint8_t*)0x7fff001fee4e = t270;
    *(uint8_t*)0x7fff001fee4d = t271;
    *(uint8_t*)0x7fff001fee4c = t272;
    *(uint8_t*)0x7fff001fee4b = t273;
    *(uint8_t*)0x7fff001fee4a = t274;
    *(uint8_t*)0x7fff001fee49 = t275;
    *(uint64_t*)0x7fff001fee48 = v5815;

    // 0x140d50c99: mov qword ptr [rax + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t276;
    *(uint8_t*)0x7fff001fee76 = t277;
    *(uint8_t*)0x7fff001fee75 = t278;
    *(uint8_t*)0x7fff001fee74 = t279;
    *(uint8_t*)0x7fff001fee73 = t280;
    *(uint8_t*)0x7fff001fee72 = t281;
    *(uint8_t*)0x7fff001fee71 = t282;
    *(uint64_t*)0x7fff001fee70 = v5828;

    // 0x140d50c9d: mov qword ptr [rax + 0x150], r12
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v5086;

    // 0x140d50ca8: mov qword ptr [rax + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t283;
    *(uint8_t*)0x7fff001fef9e = t284;
    *(uint8_t*)0x7fff001fef9d = t285;
    *(uint8_t*)0x7fff001fef9c = t286;
    *(uint8_t*)0x7fff001fef9b = t287;
    *(uint8_t*)0x7fff001fef9a = t288;
    *(uint8_t*)0x7fff001fef99 = t289;
    *(uint64_t*)0x7fff001fef98 = v5852;

    // 0x140d50cfd: mov qword ptr [r12 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t290;
    *(uint8_t*)0x7fff001fefb6 = t291;
    *(uint8_t*)0x7fff001fefb5 = t292;
    *(uint8_t*)0x7fff001fefb4 = t293;
    *(uint8_t*)0x7fff001fefb3 = t294;
    *(uint8_t*)0x7fff001fefb2 = t295;
    *(uint8_t*)0x7fff001fefb1 = t296;
    *(uint64_t*)0x7fff001fefb0 = v5977;

    // 0x140d50d54: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xfd;
    *(uint8_t*)0x7fff001fefde = 0x3d;
    *(uint8_t*)0x7fff001fefdd = 0xdc;
    *(uint8_t*)0x7fff001fefdc = 0x9f;
    *(uint8_t*)0x7fff001fefdb = 0xcb;
    *(uint8_t*)0x7fff001fefda = 0x1a;
    *(uint8_t*)0x7fff001fefd9 = 0xd8;
    *(uint64_t*)0x7fff001fefd8 = v6072;

    // 0x1404997b6: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0x97;
    *(uint64_t*)0x7fff001fee38 = 0x1404997bb;

    // 0x1404997c3: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0x97;
    *(uint64_t*)0x7fff001feff8 = 0x1404997c7;

    // 0x140247132: push rsi
    *(uint8_t*)0x7fff001feff7 = t297;
    *(uint8_t*)0x7fff001feff6 = t298;
    *(uint8_t*)0x7fff001feff5 = t299;
    *(uint8_t*)0x7fff001feff4 = t300;
    *(uint8_t*)0x7fff001feff3 = t301;
    *(uint8_t*)0x7fff001feff2 = t302;
    *(uint8_t*)0x7fff001feff1 = t303;
    *(uint64_t*)0x7fff001feff0 = v6249;

    // 0x140247133: push rbx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint64_t*)0x7fff001fefe8 = v6279;

    // 0x1402471a9: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x24;
    *(uint8_t*)0x7fff001fefb9 = 0x71;
    *(uint64_t*)0x7fff001fefb8 = 0x1402471ab;

    // 0x4f9725aba5dd4c8: add byte ptr [rax], al
    *(uint8_t*)0xda7820393fb129a0 = t304;
    *(uint8_t*)0xda7820393fb129a0 = t304;

    // 0x4f9725aba5dd4ca: add byte ptr [rax], al
    *(uint8_t*)0xda7820393fb129a0 = t305;
    *(uint8_t*)0xda7820393fb129a0 = t305;

    // 0x4f9725aba5dd4cc: add byte ptr [rax], al
    *(uint8_t*)0xda7820393fb129a0 = t306;
    *(uint8_t*)0xda7820393fb129a0 = t306;

    // 0x4f9725aba5dd4ce: add byte ptr [rax], al
    *(uint8_t*)0xda7820393fb129a0 = t307;
    *(uint8_t*)0xda7820393fb129a0 = t307;

    // 0x4f9725aba5dd4d0: add byte ptr [rax], al
    *(uint8_t*)0xda7820393fb129a0 = t308;
    *(uint8_t*)0xda7820393fb129a0 = t308;

    // 0x4f9725aba5dd4d2: add byte ptr [rax], al
    *(uint8_t*)0xda7820393fb129a0 = t309;
    *(uint8_t*)0xda7820393fb129a0 = t309;

    // 0x4f9725aba5dd4d4: add byte ptr [rax], al
    *(uint8_t*)0xda7820393fb129a0 = t310;
    *(uint8_t*)0xda7820393fb129a0 = t310;

    // 0x4f9725aba5dd4d6: add byte ptr [rax], al
    *(uint8_t*)0xda7820393fb129a0 = t311;
    *(uint8_t*)0xda7820393fb129a0 = t311;

    // 0x4f9725aba5dd4d8: add byte ptr [rax], al
    *(uint8_t*)0xda7820393fb129a0 = t312;
    *(uint8_t*)0xda7820393fb129a0 = t312;

    // 0x4f9725aba5dd4da: add byte ptr [rax], al
    *(uint8_t*)0xda7820393fb129a0 = t313;
    *(uint8_t*)0xda7820393fb129a0 = t313;

    // 0x4f9725aba5dd4dc: add byte ptr [rax], al
    *(uint8_t*)0xda7820393fb129a0 = t314;
    *(uint8_t*)0xda7820393fb129a0 = t314;

    // 0x4f9725aba5dd4de: add byte ptr [rax], al
    *(uint8_t*)0xda7820393fb129a0 = t315;
    *(uint8_t*)0xda7820393fb129a0 = t315;

    // 0x4f9725aba5dd4e0: add byte ptr [rax], al
    *(uint8_t*)0xda7820393fb129a0 = t316;
    *(uint8_t*)0xda7820393fb129a0 = t316;

    // 0x4f9725aba5dd4e2: add byte ptr [rax], al
    *(uint8_t*)0xda7820393fb129a0 = t317;
    *(uint8_t*)0xda7820393fb129a0 = t317;

    // 0x4f9725aba5dd4e4: add byte ptr [rax], al
    *(uint8_t*)0xda7820393fb129a0 = t318;
    *(uint8_t*)0xda7820393fb129a0 = t318;

    // 0x4f9725aba5dd4e6: add byte ptr [rax], al
    *(uint8_t*)0xda7820393fb129a0 = t319;
    *(uint8_t*)0xda7820393fb129a0 = t319;

    // 0x4f9725aba5dd4e8: add byte ptr [rax], al
    *(uint8_t*)0xda7820393fb129a0 = t320;
    *(uint8_t*)0xda7820393fb129a0 = t320;

    // 0x4f9725aba5dd4ea: add byte ptr [rax], al
    *(uint8_t*)0xda7820393fb129a0 = t321;
    *(uint8_t*)0xda7820393fb129a0 = t321;

    // 0x4f9725aba5dd4ec: add byte ptr [rax], al
    *(uint8_t*)0xda7820393fb129a0 = t322;
    *(uint8_t*)0xda7820393fb129a0 = t322;

    // 0x4f9725aba5dd4ee: add byte ptr [rax], al
    *(uint8_t*)0xda7820393fb129a0 = t323;
    *(uint8_t*)0xda7820393fb129a0 = t323;

    // 0x4f9725aba5dd4f0: add byte ptr [rax], al
    *(uint8_t*)0xda7820393fb129a0 = t324;
    *(uint8_t*)0xda7820393fb129a0 = t324;

    // 0x4f9725aba5dd4f2: add byte ptr [rax], al
    *(uint8_t*)0xda7820393fb129a0 = t325;
    *(uint8_t*)0xda7820393fb129a0 = t325;

    // 0x4f9725aba5dd4f4: add byte ptr [rax], al
    *(uint8_t*)0xda7820393fb129a0 = t326;
    *(uint8_t*)0xda7820393fb129a0 = t326;

    // 0x4f9725aba5dd4f6: add byte ptr [rax], al
    *(uint8_t*)0xda7820393fb129a0 = t327;
    *(uint8_t*)0xda7820393fb129a0 = t327;

    // 0x4f9725aba5dd4f8: add byte ptr [rax], al
    *(uint8_t*)0xda7820393fb129a0 = t328;
    *(uint8_t*)0xda7820393fb129a0 = t328;

    // 0x4f9725aba5dd4fa: add byte ptr [rax], al
    *(uint8_t*)0xda7820393fb129a0 = t329;
    *(uint8_t*)0xda7820393fb129a0 = t329;

    // 0x4f9725aba5dd4fc: add byte ptr [rax], al
    *(uint8_t*)0xda7820393fb129a0 = t330;
    *(uint8_t*)0xda7820393fb129a0 = t330;

    // 0x4f9725aba5dd4fe: add byte ptr [rax], al
    *(uint8_t*)0xda7820393fb129a0 = t331;
    *(uint8_t*)0xda7820393fb129a0 = t331;

    // 0x4f9725aba5dd500: add byte ptr [rax], al
    *(uint8_t*)0xda7820393fb129a0 = t332;
    *(uint8_t*)0xda7820393fb129a0 = t332;

    // 0x4f9725aba5dd502: add byte ptr [rax], al
    *(uint8_t*)0xda7820393fb129a0 = t333;
    *(uint8_t*)0xda7820393fb129a0 = t333;

    // 0x4f9725aba5dd504: add byte ptr [rax], al
    *(uint8_t*)0xda7820393fb129a0 = t334;
    *(uint8_t*)0xda7820393fb129a0 = t334;

    // 0x4f9725aba5dd506: add byte ptr [rax], al
    *(uint8_t*)0xda7820393fb129a0 = t335;
    *(uint8_t*)0xda7820393fb129a0 = t335;

    // 0x4f9725aba5dd508: add byte ptr [rax], al
    *(uint8_t*)0xda7820393fb129a0 = t336;
    *(uint8_t*)0xda7820393fb129a0 = t336;

    // 0x4f9725aba5dd50a: add byte ptr [rax], al
    *(uint8_t*)0xda7820393fb129a0 = t337;
    *(uint8_t*)0xda7820393fb129a0 = t337;

    // 0x4f9725aba5dd50c: add byte ptr [rax], al
    *(uint8_t*)0xda7820393fb129a0 = t338;
    *(uint8_t*)0xda7820393fb129a0 = t338;

    // 0x4f9725aba5dd50e: add byte ptr [rax], al
    *(uint8_t*)0xda7820393fb129a0 = t339;
    *(uint8_t*)0xda7820393fb129a0 = t339;

    // 0x4f9725aba5dd510: add byte ptr [rax], al
    *(uint8_t*)0xda7820393fb129a0 = t340;
    *(uint8_t*)0xda7820393fb129a0 = t340;

    // 0x4f9725aba5dd512: add byte ptr [rax], al
    *(uint8_t*)0xda7820393fb129a0 = t341;
    *(uint8_t*)0xda7820393fb129a0 = t341;

    // 0x4f9725aba5dd514: add byte ptr [rax], al
    *(uint8_t*)0xda7820393fb129a0 = t342;
    *(uint8_t*)0xda7820393fb129a0 = t342;

    // 0x4f9725aba5dd516: add byte ptr [rax], al
    *(uint8_t*)0xda7820393fb129a0 = t343;
    *(uint8_t*)0xda7820393fb129a0 = t343;

    // 0x4f9725aba5dd518: add byte ptr [rax], al
    *(uint8_t*)0xda7820393fb129a0 = t344;
    *(uint8_t*)0xda7820393fb129a0 = t344;

    // 0x4f9725aba5dd51a: add byte ptr [rax], al
    *(uint8_t*)0xda7820393fb129a0 = t345;
    *(uint8_t*)0xda7820393fb129a0 = t345;

    // 0x4f9725aba5dd51c: add byte ptr [rax], al
    *(uint8_t*)0xda7820393fb129a0 = t346;
    *(uint8_t*)0xda7820393fb129a0 = t346;
```
