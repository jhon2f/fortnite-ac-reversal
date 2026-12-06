# Devirtualized pseudocode — chain driver_14039e319

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14039e319` |
| seed | `0x5c696b0985d9ba29` |
| insns_emulated | `3169` |
| expected_insns | `778` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb867c708a0eda02e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 780 |
| raw mem_writes | 5603 |
| stmts after lifting | 1869 |
| constant-only writes before fold | 1097 |
| constant-only writes after fold  | 1097 |
| byte-stores coalesced | 97 |
| stmts killed by DCE | 502 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.40 |

## Final register state (meta.final_regs)

```
   rax = 0xb867c708a0ed8e38
   rcx = 0x3bbd987699ee6de2
   rdx = 0xdcbb2ece8b15194c
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xb867c708a0eda030
```

## CSE common sub-expressions

```
    t1 = (v2811 - v2805)
    t2 = (v2885 + v2805)
    t3 = (v2910 - v2805)
    t4 = (v2912 - v2885)
    t5 = (v2813 - v2885)
    t6 = zext<?>(v3111)
    t7 = (v4171 ^ v4169)
    t8 = (v4173 * v4169)
    t9 = (v4184 >> 0x3c)
   t10 = (v4193 >> 0x20)
   t11 = (v4195 >> (zext<64>(extract<7:0>(v4186)) & 0x3f))
   t12 = (v4202 ^ v4180)
   t13 = (v4221 * v4169)
   t14 = (v4234 ^ v4232)
   t15 = (v4236 * v4232)
   t16 = (v4247 >> 0x3c)
   t17 = (v4256 >> 0x20)
   t18 = (v4258 >> (zext<64>(extract<7:0>(v4249)) & 0x3f))
   t19 = (v4265 ^ v4243)
   t20 = (v4272 * v4232)
   t21 = (v4228 ^ v4279)
   t22 = (v4292 ^ v4290)
   t23 = (v4294 * v4290)
   t24 = (v4305 >> 0x3c)
   t25 = (v4314 >> 0x20)
   t26 = (v4316 >> (zext<64>(extract<7:0>(v4307)) & 0x3f))
   t27 = (v4330 ^ v4283)
   t28 = (v4323 ^ v4301)
   t29 = (v4339 * v4290)
   t30 = (v4346 ^ v4279)
   t31 = (v4357 ^ v4350)
   t32 = (v4359 | v4332)
   t33 = (v4375 ^ v4373)
   t34 = (v4377 * v4373)
   t35 = (v4388 >> 0x3c)
   t36 = (v4397 >> 0x20)
   t37 = (v4399 >> (zext<64>(extract<7:0>(v4390)) & 0x3f))
   t38 = (v4406 ^ v4384)
   t39 = (v4413 * v4373)
   t40 = (v4420 ^ v4279)
   t41 = (v4431 ^ v4424)
   t42 = (v4433 | v4366)
   t43 = concat(0x0, ((v4488 == 1) ? 0x1 : 0x0))
   t44 = (v3044 ^ v4492)
   t45 = (v4494 * v4492)
   t46 = (v4505 >> 0x3c)
   t47 = (v4514 >> 0x20)
   t48 = (v4516 >> (zext<64>(extract<7:0>(v4507)) & 0x3f))
   t49 = (v4523 ^ v4501)
   t50 = (v4548 * v4492)
   t51 = (v4555 ^ v4279)
   t52 = (v4559 - v4213)
   t53 = (v4582 + v4574)
   t54 = (v4596 ^ v4592)
   t55 = (v4598 * v4592)
   t56 = (v4609 >> 0x3c)
   t57 = (v4618 >> 0x20)
   t58 = (v4620 >> (zext<64>(extract<7:0>(v4611)) & 0x3f))
   t59 = (v4636 ^ v4634)
   t60 = (v4638 * v4634)
   t61 = (v4649 >> 0x3c)
   t62 = (v4658 >> 0x20)
   t63 = (v4660 >> (zext<64>(extract<7:0>(v4651)) & 0x3f))
   t64 = (v4627 ^ v4605)
   t65 = (v4674 * v4592)
   t66 = (v4667 ^ v4645)
   t67 = (v4685 * v4634)
   t68 = (v4681 ^ v4692)
   t69 = (v4703 ^ v4696)
   t70 = (v4714 ^ v4712)
   t71 = (v4716 * v4712)
   t72 = (v4727 >> 0x3c)
   t73 = (v4736 >> 0x20)
   t74 = (v4738 >> (zext<64>(extract<7:0>(v4729)) & 0x3f))
   t75 = (v4745 ^ v4723)
   t76 = (v4752 * v4712)
   t77 = (v4759 ^ v4692)
   t78 = (v4770 ^ v4763)
   t79 = (v4781 ^ v4779)
   t80 = (v4783 * v4779)
   t81 = (v4794 >> 0x3c)
   t82 = (v4803 >> 0x20)
   t83 = (v4805 >> (zext<64>(extract<7:0>(v4796)) & 0x3f))
   t84 = (v4772 | v4705)
   t85 = (v4812 ^ v4790)
   t86 = (v4826 * v4779)
   t87 = (v4833 ^ v4692)
   t88 = (v4844 ^ v4837)
   t89 = (v4846 | v4819)
   t90 = concat(0x0, ((v4910 == 1) ? 0x1 : 0x0))
   t91 = (v4927 ^ v4925)
   t92 = (v4929 * v4925)
   t93 = (v4940 >> 0x3c)
   t94 = (v4949 >> 0x20)
   t95 = (v4951 >> (zext<64>(extract<7:0>(v4942)) & 0x3f))
   t96 = (v4958 ^ v4936)
   t97 = (v4965 * v4925)
   t98 = (v4972 ^ v4692)
   t99 = (v4994 - v4213)
  t100 = (v5028 + v5020)
  t101 = (v5175 - v5167)
  t102 = (v5185 + v5177)
  t103 = (v5351 - v5353)
  t104 = (v5365 + v5353)
  t105 = (v5377 - v5369)
  t106 = (v5397 - v5369)
  t107 = (v5420 + v5412)
  t108 = (v4594 - v5509)
  t109 = (v5511 - v5502)
  t110 = (v5527 + v5519)
  t111 = (v5559 - v5546)
  t112 = (v5575 + v5567)
  t113 = (v5529 - v5546)
  t114 = (v5593 + v5546)
  t115 = (v5642 + v5634)
  t116 = (v5798 - v5601)
  t117 = (v5800 - v5100)
  t118 = (v5818 + v5816)
  t119 = (v5853 & v5849)
  t120 = (v5871 >> 0x17)
  t121 = (v5873 & v5849)
  t122 = (v5851 >> 0x2e)
  t123 = (v6021 - v6241)
  t124 = (v6241 - v6279)
  t125 = (v6291 + v6279)
  t126 = (v6303 - v6295)
  t127 = (v6321 - v6295)
  t128 = (v6430 + v4976)
  t129 = (v6827 * v6825)
  t130 = (v6833 >> 0x20)
  t131 = (v6842 >> 0x3c)
  t132 = (v6835 >> (zext<64>(extract<7:0>(v6844)) & 0x3f))
  t133 = (v6851 ^ v6829)
  t134 = (v6858 * v6825)
  t135 = (v6865 ^ v6693)
  t136 = (v6889 * v6869)
  t137 = (v6895 ^ v6693)
  t138 = (v6897 ^ v6891)
  t139 = (v6869 * v6823)
  t140 = (v6915 - v6911)
  t141 = extract<63:56>(v2048)
  t142 = extract<55:48>(v2048)
  t143 = extract<47:40>(v2048)
  t144 = extract<39:32>(v2048)
  t145 = extract<31:24>(v2048)
  t146 = extract<23:16>(v2048)
  t147 = extract<15:8>(v2048)
  t148 = extract<63:56>(v2050)
  t149 = extract<55:48>(v2050)
  t150 = extract<47:40>(v2050)
  t151 = extract<39:32>(v2050)
  t152 = extract<31:24>(v2050)
  t153 = extract<23:16>(v2050)
  t154 = extract<15:8>(v2050)
  t155 = extract<63:56>(v2054)
  t156 = extract<55:48>(v2054)
  t157 = extract<47:40>(v2054)
  t158 = extract<39:32>(v2054)
  t159 = extract<31:24>(v2054)
  t160 = extract<23:16>(v2054)
  t161 = extract<15:8>(v2054)
  t162 = extract<63:56>(v2058)
  t163 = extract<55:48>(v2058)
  t164 = extract<47:40>(v2058)
  t165 = extract<39:32>(v2058)
  t166 = extract<31:24>(v2058)
  t167 = extract<23:16>(v2058)
  t168 = extract<15:8>(v2058)
  t169 = extract<63:56>(v2056)
  t170 = extract<55:48>(v2056)
  t171 = extract<47:40>(v2056)
  t172 = extract<39:32>(v2056)
  t173 = extract<31:24>(v2056)
  t174 = extract<23:16>(v2056)
  t175 = extract<15:8>(v2056)
  t176 = extract<63:56>(v2051)
  t177 = extract<55:48>(v2051)
  t178 = extract<47:40>(v2051)
  t179 = extract<39:32>(v2051)
  t180 = extract<31:24>(v2051)
  t181 = extract<23:16>(v2051)
  t182 = extract<15:8>(v2051)
  t183 = extract<63:56>(v2053)
  t184 = extract<55:48>(v2053)
  t185 = extract<47:40>(v2053)
  t186 = extract<39:32>(v2053)
  t187 = extract<31:24>(v2053)
  t188 = extract<23:16>(v2053)
  t189 = extract<15:8>(v2053)
  t190 = extract<63:56>(v2055)
  t191 = extract<55:48>(v2055)
  t192 = extract<47:40>(v2055)
  t193 = extract<39:32>(v2055)
  t194 = extract<31:24>(v2055)
  t195 = extract<23:16>(v2055)
  t196 = extract<15:8>(v2055)
  t197 = extract<63:56>(v2057)
  t198 = extract<55:48>(v2057)
  t199 = extract<47:40>(v2057)
  t200 = extract<39:32>(v2057)
  t201 = extract<31:24>(v2057)
  t202 = extract<23:16>(v2057)
  t203 = extract<15:8>(v2057)
  t204 = extract<63:56>(v2403)
  t205 = extract<55:48>(v2403)
  t206 = extract<47:40>(v2403)
  t207 = extract<39:32>(v2403)
  t208 = extract<31:24>(v2403)
  t209 = extract<23:16>(v2403)
  t210 = extract<15:8>(v2403)
  t211 = extract<63:56>(v2059)
  t212 = extract<55:48>(v2059)
  t213 = extract<47:40>(v2059)
  t214 = extract<39:32>(v2059)
  t215 = extract<31:24>(v2059)
  t216 = extract<23:16>(v2059)
  t217 = extract<15:8>(v2059)
  t218 = extract<63:56>(v2049)
  t219 = extract<55:48>(v2049)
  t220 = extract<47:40>(v2049)
  t221 = extract<39:32>(v2049)
  t222 = extract<31:24>(v2049)
  t223 = extract<23:16>(v2049)
  t224 = extract<15:8>(v2049)
  t225 = extract<63:56>(v2792)
  t226 = extract<55:48>(v2792)
  t227 = extract<47:40>(v2792)
  t228 = extract<39:32>(v2792)
  t229 = extract<31:24>(v2792)
  t230 = extract<23:16>(v2792)
  t231 = extract<15:8>(v2792)
  t232 = extract<63:56>(v2805)
  t233 = extract<55:48>(v2805)
  t234 = extract<47:40>(v2805)
  t235 = extract<39:32>(v2805)
  t236 = extract<31:24>(v2805)
  t237 = extract<23:16>(v2805)
  t238 = extract<15:8>(v2805)
  t239 = extract<63:56>(v2988)
  t240 = extract<55:48>(v2988)
  t241 = extract<47:40>(v2988)
  t242 = extract<39:32>(v2988)
  t243 = extract<31:24>(v2988)
  t244 = extract<23:16>(v2988)
  t245 = extract<15:8>(v2988)
  t246 = extract<63:56>(v3018)
  t247 = extract<55:48>(v3018)
  t248 = extract<47:40>(v3018)
  t249 = extract<39:32>(v3018)
  t250 = extract<31:24>(v3018)
  t251 = extract<23:16>(v3018)
  t252 = extract<15:8>(v3018)
  t253 = extract<63:56>(v3072)
  t254 = extract<55:48>(v3072)
  t255 = extract<47:40>(v3072)
  t256 = extract<39:32>(v3072)
  t257 = extract<31:24>(v3072)
  t258 = extract<23:16>(v3072)
  t259 = extract<15:8>(v3072)
  t260 = extract<63:56>(v3098)
  t261 = extract<55:48>(v3098)
  t262 = extract<47:40>(v3098)
  t263 = extract<39:32>(v3098)
  t264 = extract<31:24>(v3098)
  t265 = extract<23:16>(v3098)
  t266 = extract<15:8>(v3098)
  t267 = extract<31:0>(v2057)
  t268 = extract<63:56>(v3112)
  t269 = extract<55:48>(v3112)
  t270 = extract<47:40>(v3112)
  t271 = extract<39:32>(v3112)
  t272 = extract<63:56>(v3125)
  t273 = extract<55:48>(v3125)
  t274 = extract<47:40>(v3125)
  t275 = extract<39:32>(v3125)
  t276 = extract<31:24>(v3125)
  t277 = extract<23:16>(v3125)
  t278 = extract<15:8>(v3125)
  t279 = extract<63:56>(v3138)
  t280 = extract<55:48>(v3138)
  t281 = extract<47:40>(v3138)
  t282 = extract<39:32>(v3138)
  t283 = extract<31:24>(v3138)
  t284 = extract<23:16>(v3138)
  t285 = extract<15:8>(v3138)
  t286 = extract<63:56>(v4976)
  t287 = extract<55:48>(v4976)
  t288 = extract<47:40>(v4976)
  t289 = extract<39:32>(v4976)
  t290 = extract<31:24>(v4976)
  t291 = extract<23:16>(v4976)
  t292 = extract<15:8>(v4976)
  t293 = extract<63:56>(v5481)
  t294 = extract<55:48>(v5481)
  t295 = extract<47:40>(v5481)
  t296 = extract<39:32>(v5481)
  t297 = extract<31:24>(v5481)
  t298 = extract<23:16>(v5481)
  t299 = extract<15:8>(v5481)
  t300 = extract<63:56>(v5656)
  t301 = extract<55:48>(v5656)
  t302 = extract<47:40>(v5656)
  t303 = extract<39:32>(v5656)
  t304 = extract<31:24>(v5656)
  t305 = extract<23:16>(v5656)
  t306 = extract<15:8>(v5656)
  t307 = extract<63:56>(v6381)
  t308 = extract<55:48>(v6381)
  t309 = extract<47:40>(v6381)
  t310 = extract<39:32>(v6381)
  t311 = extract<31:24>(v6381)
  t312 = extract<23:16>(v6381)
  t313 = extract<15:8>(v6381)
  t314 = extract<63:56>(v6699)
  t315 = extract<55:48>(v6699)
  t316 = extract<47:40>(v6699)
  t317 = extract<39:32>(v6699)
  t318 = extract<31:24>(v6699)
  t319 = extract<23:16>(v6699)
  t320 = extract<15:8>(v6699)
  t321 = extract<63:56>(v6707)
  t322 = extract<55:48>(v6707)
  t323 = extract<47:40>(v6707)
  t324 = extract<39:32>(v6707)
  t325 = extract<31:24>(v6707)
  t326 = extract<23:16>(v6707)
  t327 = extract<15:8>(v6707)
  t328 = extract<63:56>(v6743)
  t329 = extract<55:48>(v6743)
  t330 = extract<47:40>(v6743)
  t331 = extract<39:32>(v6743)
  t332 = extract<31:24>(v6743)
  t333 = extract<23:16>(v6743)
  t334 = extract<15:8>(v6743)
  t335 = extract<7:0>(v6917)
  t336 = (0x2 * extract<7:0>(v6917))
  t337 = (0x3 * extract<7:0>(v6917))
  t338 = (0x4 * extract<7:0>(v6917))
  t339 = (0x5 * extract<7:0>(v6917))
  t340 = (0x6 * extract<7:0>(v6917))
  t341 = (0x7 * extract<7:0>(v6917))
  t342 = (0x8 * extract<7:0>(v6917))
  t343 = (0x9 * extract<7:0>(v6917))
  t344 = (0xa * extract<7:0>(v6917))
  t345 = (0xb * extract<7:0>(v6917))
  t346 = (0xc * extract<7:0>(v6917))
  t347 = (0xd * extract<7:0>(v6917))
  t348 = (0xe * extract<7:0>(v6917))
  t349 = (0xf * extract<7:0>(v6917))
  t350 = (0x10 * extract<7:0>(v6917))
  t351 = (0x11 * extract<7:0>(v6917))
  t352 = (0x12 * extract<7:0>(v6917))
  t353 = (0x13 * extract<7:0>(v6917))
  t354 = (0x14 * extract<7:0>(v6917))
  t355 = (0x15 * extract<7:0>(v6917))
  t356 = (0x16 * extract<7:0>(v6917))
  t357 = (0x17 * extract<7:0>(v6917))
  t358 = (0x18 * extract<7:0>(v6917))
  t359 = (0x19 * extract<7:0>(v6917))
  t360 = (0x1a * extract<7:0>(v6917))
  t361 = (0x1b * extract<7:0>(v6917))
  t362 = (0x1c * extract<7:0>(v6917))
  t363 = (0x1d * extract<7:0>(v6917))
  t364 = (0x1e * extract<7:0>(v6917))
  t365 = (0x1f * extract<7:0>(v6917))
  t366 = (0x20 * extract<7:0>(v6917))
  t367 = (0x21 * extract<7:0>(v6917))
  t368 = (0x22 * extract<7:0>(v6917))
  t369 = (0x23 * extract<7:0>(v6917))
  t370 = (0x24 * extract<7:0>(v6917))
  t371 = (0x25 * extract<7:0>(v6917))
  t372 = (0x26 * extract<7:0>(v6917))
  t373 = (0x27 * extract<7:0>(v6917))
  t374 = (0x28 * extract<7:0>(v6917))
  t375 = (0x29 * extract<7:0>(v6917))
  t376 = (0x2a * extract<7:0>(v6917))
  t377 = (0x2b * extract<7:0>(v6917))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141263aef: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141e4f3e7: mov rbp, rsp
    rbp = v2770;

    // 0x141e4f3f1: mov r8, qword ptr [r12 + 0xf8]
    r8 = v2053;

    // 0x141e4f400: mov r9, qword ptr [r12 + 0x150]
    r9 = v2403;

    // 0x141e4f408: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x141e4f417: mov rcx, rax
    rcx = v2809;

    // 0x141e4f41a: sub rcx, r9
    rcx = t1;

    // 0x141e4f437: mov r15, rsi
    r15 = v2849;

    // 0x141e4f455: mov rsi, r14
    rsi = v2881;

    // 0x141e4f458: imul rsi, rcx
    rsi = v2813;

    // 0x141e4f45c: lea rdx, [rsi + r9]
    rdx = t2;

    // 0x141e4f474: mov rdi, r8
    rdi = v2792;

    // 0x141e4f477: sub rdi, r9
    rdi = t3;

    // 0x141e4f47a: sub rdi, rsi
    rdi = t4;

    // 0x141e4f481: add rdx, rdi
    rdx = v2889;

    // 0x141e4f498: sub rcx, rsi
    rcx = t5;

    // 0x141e4f49b: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x141e4f4a3: sub rcx, rdi
    rcx = v2959;

    // 0x141e4f4a6: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x141e4f4b3: mov rbx, r9
    rbx = v2957;

    // 0x141e4f4ba: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x141e4f4d2: mov r10, qword ptr [r12 + 0x88]
    r10 = v2058;

    // 0x141e4f4da: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x141e4f4e6: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x141e4f4f5: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x141e4f504: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x141e4f510: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x141e4f51f: mov esi, dword ptr [r12 + 0x120]
    rsi = t6;

    // 0x141e4f52e: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x141e4f53d: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x141e4f57a: imul rcx, r14
    rcx = v3181;

    // 0x141e4f5a8: sub rax, rdi
    rax = v3240;

    // 0x141e4f5bb: add rcx, rdi
    rcx = v3266;

    // 0x141e4f5c2: add rcx, rdx
    rcx = v3274;

    // 0x141e4f5d5: mov rdx, rsi
    rdx = v3151;

    // 0x141e4f5e8: mov rdx, r15
    rdx = v2851;

    // 0x141e4f5eb: or rdx, r11
    rdx = v2908;

    // 0x141e4f5ff: add rdi, rdx
    rdi = v3346;

    // 0x141e4f61a: mov r9, rsi
    r9 = v3151;

    // 0x141e4f61d: xor r9, rdx
    r9 = v3375;

    // 0x141e4f624: mov rcx, r9
    rcx = v3386;

    // 0x141e4f62b: mov rdi, r9
    rdi = v3386;

    // 0x141e4f632: shr rdi, cl
    rdi = v3401;

    // 0x141e4f643: mov r12, rsi
    r12 = v3151;

    // 0x141e4f646: xor r12, r15
    r12 = v3415;

    // 0x141e4f64d: mov rcx, r12
    rcx = v3437;

    // 0x141e4f654: mov rax, r12
    rax = v3437;

    // 0x141e4f686: mov r9, rsi
    r9 = v3151;

    // 0x141e4f689: xor r9, rdi
    r9 = v3505;

    // 0x141e4f690: mov rcx, r9
    rcx = v3516;

    // 0x141e4f697: mov r15, r9
    r15 = v3516;

    // 0x141e4f6c2: mov r15, rsi
    r15 = v3151;

    // 0x141e4f6c5: xor r15, rdi
    r15 = v3572;

    // 0x141e4f6cc: mov rcx, r15
    rcx = v3583;

    // 0x141e4f6d3: mov r12, r15
    r12 = v3583;

    // 0x141e4f707: xor rsi, r9
    rsi = v3655;

    // 0x141e4f70e: mov rcx, rsi
    rcx = v3664;

    // 0x141e4f715: mov r15, rsi
    r15 = v3664;

    // 0x141e4f751: mov r12, qword ptr [rbp - 0x38]
    r12 = v3085;

    // 0x141e4f755: mov rsi, r12
    rsi = v3745;

    // 0x141e4f758: xor rsi, rax
    rsi = v3743;

    // 0x141e4f75f: mov rcx, rsi
    rcx = v3756;

    // 0x141e4f766: mov r15, rsi
    r15 = v3756;

    // 0x141e4f77d: mov r9, r12
    r9 = v3745;

    // 0x141e4f780: xor r9, rdi
    r9 = v3792;

    // 0x141e4f787: mov rcx, r9
    rcx = v3803;

    // 0x141e4f78e: mov rsi, r9
    rsi = v3803;

    // 0x141e4f7b0: mov rdi, r12
    rdi = v3745;

    // 0x141e4f7b3: xor rdi, rax
    rdi = v3854;

    // 0x141e4f7ba: mov rcx, rdi
    rcx = v3865;

    // 0x141e4f7c1: mov r9, rdi
    r9 = v3865;

    // 0x141e4f807: sub rax, r8
    rax = v3954;

    // 0x141e4f80a: imul rax, rdx
    rax = v3956;

    // 0x141e4f81f: mov r9, r12
    r9 = v3745;

    // 0x141e4f822: mov rbx, r12
    rbx = v3745;

    // 0x141e4f825: xor r9, rdi
    r9 = v3977;

    // 0x141e4f82c: mov rcx, r9
    rcx = v3990;

    // 0x141e4f833: mov r12, r9
    r12 = v3990;

    // 0x141e4f86a: mov r9, rbx
    r9 = v3981;

    // 0x141e4f86d: xor r9, rdi
    r9 = v4065;

    // 0x141e4f874: mov rcx, r9
    rcx = v4076;

    // 0x141e4f87b: mov r14, r9
    r14 = v4076;

    // 0x141e4f887: mov rbx, rdx
    rbx = v4105;

    // 0x141e4f898: add rax, r8
    rax = v3964;

    // 0x141e4f8b5: mov r9, r10
    r9 = v3044;

    // 0x141e4f8b8: xor r9, rdi
    r9 = t7;

    // 0x141e4f8bb: imul r9, rdi
    r9 = t8;

    // 0x141e4f8bf: mov rcx, r9
    rcx = v4180;

    // 0x141e4f8c2: shr rcx, 0x3c
    rcx = t9;

    // 0x141e4f8c6: mov rdx, r9
    rdx = v4180;

    // 0x141e4f8c9: shr rdx, 0x20
    rdx = t10;

    // 0x141e4f8cd: shr rdx, cl
    rdx = t11;

    // 0x141e4f8d4: add rsi, rax
    rsi = v4143;

    // 0x141e4f8d7: xor rdx, r9
    rdx = t12;

    // 0x141e4f8da: imul rdx, rdi
    rdx = t13;

    // 0x141e4f8e8: mov rdi, r10
    rdi = v3044;

    // 0x141e4f8eb: xor rdi, rax
    rdi = t14;

    // 0x141e4f8ee: imul rdi, rax
    rdi = t15;

    // 0x141e4f8f2: mov rcx, rdi
    rcx = v4243;

    // 0x141e4f8f5: shr rcx, 0x3c
    rcx = t16;

    // 0x141e4f8f9: mov r15, rdi
    r15 = v4243;

    // 0x141e4f8fc: shr r15, 0x20
    r15 = t17;

    // 0x141e4f900: shr r15, cl
    r15 = t18;

    // 0x141e4f903: xor r15, rdi
    r15 = t19;

    // 0x141e4f906: imul r15, rax
    r15 = t20;

    // 0x141e4f90a: xor rdx, r15
    rdx = t21;

    // 0x141e4f917: mov rdi, r10
    rdi = v3044;

    // 0x141e4f91a: xor rdi, rax
    rdi = t22;

    // 0x141e4f91d: imul rdi, rax
    rdi = t23;

    // 0x141e4f921: mov rcx, rdi
    rcx = v4301;

    // 0x141e4f924: shr rcx, 0x3c
    rcx = t24;

    // 0x141e4f928: mov r9, rdi
    r9 = v4301;

    // 0x141e4f92b: shr r9, 0x20
    r9 = t25;

    // 0x141e4f92f: shr r9, cl
    r9 = t26;

    // 0x141e4f93c: xor rcx, rdx
    rcx = t27;

    // 0x141e4f93f: xor r9, rdi
    r9 = t28;

    // 0x141e4f942: imul r9, rax
    r9 = t29;

    // 0x141e4f946: xor r9, r15
    r9 = t30;

    // 0x141e4f953: xor rax, r9
    rax = t31;

    // 0x141e4f956: or rax, rcx
    rax = t32;

    // 0x141e4f963: mov rdi, r10
    rdi = v3044;

    // 0x141e4f966: xor rdi, rdx
    rdi = t33;

    // 0x141e4f969: imul rdi, rdx
    rdi = t34;

    // 0x141e4f96d: mov rcx, rdi
    rcx = v4384;

    // 0x141e4f970: shr rcx, 0x3c
    rcx = t35;

    // 0x141e4f974: mov r9, rdi
    r9 = v4384;

    // 0x141e4f977: shr r9, 0x20
    r9 = t36;

    // 0x141e4f97b: shr r9, cl
    r9 = t37;

    // 0x141e4f97e: xor r9, rdi
    r9 = t38;

    // 0x141e4f981: imul r9, rdx
    r9 = t39;

    // 0x141e4f985: xor r9, r15
    r9 = t40;

    // 0x141e4f992: xor rcx, r9
    rcx = t41;

    // 0x141e4f9b5: or rcx, rax
    rcx = t42;

    // 0x141e4f9b8: sete bl
    rbx = t43;

    // 0x141e4f9c5: xor r10, rax
    r10 = t44;

    // 0x141e4f9c8: imul r10, rax
    r10 = t45;

    // 0x141e4f9cc: mov rcx, r10
    rcx = v4501;

    // 0x141e4f9cf: shr rcx, 0x3c
    rcx = t46;

    // 0x141e4f9d3: mov rdi, r10
    rdi = v4501;

    // 0x141e4f9d6: shr rdi, 0x20
    rdi = t47;

    // 0x141e4f9da: shr rdi, cl
    rdi = t48;

    // 0x141e4f9e4: xor rdi, r10
    rdi = t49;

    // 0x141e4f9e7: imul rdi, rax
    rdi = t50;

    // 0x141e4f9eb: xor rdi, r15
    rdi = t51;

    // 0x141e4f9ee: sub rdi, rsi
    rdi = t52;

    // 0x141e4f9f1: sub rdi, r14
    rdi = v4566;

    // 0x141e4f9fe: add rdx, rdi
    rdx = t53;

    // 0x141e4fa0b: mov r12, qword ptr [rbp - 0x90]
    r12 = v3072;

    // 0x141e4fa12: mov r8, r12
    r8 = v4594;

    // 0x141e4fa15: xor r8, rax
    r8 = t54;

    // 0x141e4fa18: imul r8, rax
    r8 = t55;

    // 0x141e4fa1c: mov rcx, r8
    rcx = v4605;

    // 0x141e4fa1f: shr rcx, 0x3c
    rcx = t56;

    // 0x141e4fa23: mov rdi, r8
    rdi = v4605;

    // 0x141e4fa26: shr rdi, 0x20
    rdi = t57;

    // 0x141e4fa2a: shr rdi, cl
    rdi = t58;

    // 0x141e4fa37: mov r11, r12
    r11 = v4594;

    // 0x141e4fa3a: xor r11, r9
    r11 = t59;

    // 0x141e4fa3d: imul r11, r9
    r11 = t60;

    // 0x141e4fa41: mov rcx, r11
    rcx = v4645;

    // 0x141e4fa44: shr rcx, 0x3c
    rcx = t61;

    // 0x141e4fa48: mov r15, r11
    r15 = v4645;

    // 0x141e4fa4b: shr r15, 0x20
    r15 = t62;

    // 0x141e4fa4f: shr r15, cl
    r15 = t63;

    // 0x141e4fa52: xor rdi, r8
    rdi = t64;

    // 0x141e4fa55: imul rdi, rax
    rdi = t65;

    // 0x141e4fa59: xor r15, r11
    r15 = t66;

    // 0x141e4fa5c: imul r15, r9
    r15 = t67;

    // 0x141e4fa60: xor rdi, r15
    rdi = t68;

    // 0x141e4fa6d: xor rax, rdi
    rax = t69;

    // 0x141e4fa7a: mov r8, r12
    r8 = v4594;

    // 0x141e4fa7d: xor r8, rdi
    r8 = t70;

    // 0x141e4fa80: imul r8, rdi
    r8 = t71;

    // 0x141e4fa84: mov rcx, r8
    rcx = v4723;

    // 0x141e4fa87: shr rcx, 0x3c
    rcx = t72;

    // 0x141e4fa8b: mov r9, r8
    r9 = v4723;

    // 0x141e4fa8e: shr r9, 0x20
    r9 = t73;

    // 0x141e4fa92: shr r9, cl
    r9 = t74;

    // 0x141e4fa95: xor r9, r8
    r9 = t75;

    // 0x141e4fa98: imul r9, rdi
    r9 = t76;

    // 0x141e4fa9c: xor r9, r15
    r9 = t77;

    // 0x141e4faa9: xor r8, r9
    r8 = t78;

    // 0x141e4fab6: mov r9, r12
    r9 = v4594;

    // 0x141e4fab9: xor r9, rdi
    r9 = t79;

    // 0x141e4fabc: imul r9, rdi
    r9 = t80;

    // 0x141e4fac0: mov rcx, r9
    rcx = v4790;

    // 0x141e4fac3: shr rcx, 0x3c
    rcx = t81;

    // 0x141e4fac7: mov r11, r9
    r11 = v4790;

    // 0x141e4faca: shr r11, 0x20
    r11 = t82;

    // 0x141e4face: shr r11, cl
    r11 = t83;

    // 0x141e4fad1: or r8, rax
    r8 = t84;

    // 0x141e4fad4: xor r11, r9
    r11 = t85;

    // 0x141e4fad7: imul r11, rdi
    r11 = t86;

    // 0x141e4fadb: xor r11, r15
    r11 = t87;

    // 0x141e4fae8: xor rcx, r11
    rcx = t88;

    // 0x141e4faef: mov r11, qword ptr [rbp - 8]
    r11 = v2957;

    // 0x141e4fafd: add rax, rsi
    rax = v4213;

    // 0x141e4fb19: or rcx, r8
    rcx = t89;

    // 0x141e4fb21: sete cl
    rcx = t90;

    // 0x141e4fb27: mov r11, rcx
    r11 = v4916;

    // 0x141e4fb34: mov r9, r12
    r9 = v4594;

    // 0x141e4fb37: xor r9, r8
    r9 = t91;

    // 0x141e4fb3a: imul r9, r8
    r9 = t92;

    // 0x141e4fb3e: mov rcx, r9
    rcx = v4936;

    // 0x141e4fb41: shr rcx, 0x3c
    rcx = t93;

    // 0x141e4fb45: mov rbx, r9
    rbx = v4936;

    // 0x141e4fb48: shr rbx, 0x20
    rbx = t94;

    // 0x141e4fb4c: shr rbx, cl
    rbx = t95;

    // 0x141e4fb4f: xor rbx, r9
    rbx = t96;

    // 0x141e4fb52: imul rbx, r8
    rbx = t97;

    // 0x141e4fb56: xor rbx, r15
    rbx = t98;

    // 0x141e4fb60: mov rcx, rbx
    rcx = v4976;

    // 0x141e4fb63: sub rcx, rsi
    rcx = t99;

    // 0x141e4fb66: sub rcx, r14
    rcx = v4996;

    // 0x141e4fb69: sub rcx, rdx
    rcx = v5004;

    // 0x141e4fb6c: sub rcx, rdi
    rcx = v5012;

    // 0x141e4fb79: add rdx, rcx
    rdx = t100;

    // 0x141e4fb80: add rax, rdi
    rax = v5038;

    // 0x141e4fb94: add rcx, rdx
    rcx = v5056;

    // 0x141e4fb97: mov r14, rcx
    r14 = v5068;

    // 0x141e4fbbc: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3046;

    // 0x141e4fbe5: mov rbx, qword ptr [rbp - 0x30]
    rbx = v3936;

    // 0x141e4fbe9: imul rcx, rbx
    rcx = v5153;

    // 0x141e4fbf0: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2988;

    // 0x141e4fbf4: sub rsi, rcx
    rsi = t101;

    // 0x141e4fc01: add rax, rsi
    rax = t102;

    // 0x141e4fc04: mov r9, qword ptr [rbp - 0x28]
    r9 = v4105;

    // 0x141e4fc08: mov rsi, r9
    rsi = v5195;

    // 0x141e4fc1f: sub rdi, rsi
    rdi = v5212;

    // 0x141e4fc2f: sub rax, rsi
    rax = v5187;

    // 0x141e4fc32: add rsi, rcx
    rsi = v5167;

    // 0x141e4fc35: mov r10, qword ptr [rbp - 0x20]
    r10 = v4530;

    // 0x141e4fc39: or r10, qword ptr [rbp - 0x48]
    r10 = v4459;

    // 0x141e4fc41: sub rax, r8
    rax = v5238;

    // 0x141e4fc44: add rsi, r8
    rsi = v5246;

    // 0x141e4fc54: mov r15, r11
    r15 = v4923;

    // 0x141e4fc5b: mov rdx, r11
    rdx = v4923;

    // 0x141e4fc5e: or rdx, qword ptr [rbp - 0x18]
    rdx = v4888;

    // 0x141e4fc66: add rcx, rax
    rcx = v5285;

    // 0x141e4fc69: mov r11, qword ptr [rbp - 0x50]
    r11 = v2673;

    // 0x141e4fc74: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v3098;

    // 0x141e4fc7b: mov rax, qword ptr [rbp - 0xa8]
    rax = v3112;

    // 0x141e4fc82: sub rdi, rax
    rdi = t103;

    // 0x141e4fc85: mov r8, rbx
    r8 = v5161;

    // 0x141e4fc88: imul rdi, rbx
    rdi = v5355;

    // 0x141e4fc8c: add rdi, rax
    rdi = t104;

    // 0x141e4fc8f: mov rbx, qword ptr [rbp - 0x98]
    rbx = v3018;

    // 0x141e4fc96: sub rbx, rdi
    rbx = t105;

    // 0x141e4fc99: mov rax, r9
    rax = v5195;

    // 0x141e4fc9c: mov r14, r9
    r14 = v5195;

    // 0x141e4fcb0: sub rcx, rdi
    rcx = t106;

    // 0x141e4fcb3: sub rcx, rax
    rcx = v5404;

    // 0x141e4fcc0: add rsi, rcx
    rsi = t107;

    // 0x141e4fcc3: add rdi, rax
    rdi = v5369;

    // 0x141e4fcc6: sub rbx, rax
    rbx = v5379;

    // 0x141e4fccd: add rdi, rsi
    rdi = v5430;

    // 0x141e4fcd0: sub rbx, rsi
    rbx = v5438;

    // 0x141e4fcdb: add rbx, rdi
    rbx = v5450;

    // 0x141e4fcef: mov r9, qword ptr [rbp - 0x40]
    r9 = v3046;

    // 0x141e4fcf3: sub r12, r9
    r12 = t108;

    // 0x141e4fcf6: sub r12, rax
    r12 = t109;

    // 0x141e4fd03: add rcx, r12
    rcx = t110;

    // 0x141e4fd06: mov rsi, r14
    rsi = v5389;

    // 0x141e4fd09: or rsi, r8
    rsi = v5363;

    // 0x141e4fd0c: imul rsi, rcx
    rsi = v5529;

    // 0x141e4fd20: sub rdi, rsi
    rdi = t111;

    // 0x141e4fd2d: add r8, rdi
    r8 = t112;

    // 0x141e4fd30: sub rcx, rsi
    rcx = t113;

    // 0x141e4fd36: mov rdi, r9
    rdi = v5509;

    // 0x141e4fd39: add rax, rsi
    rax = t114;

    // 0x141e4fd44: sub rcx, r8
    rcx = v5585;

    // 0x141e4fd47: add rax, r8
    rax = v5603;

    // 0x141e4fd54: add rsi, rax
    rsi = t115;

    // 0x141e4fd5b: add rsi, rcx
    rsi = v5644;

    // 0x141e4fd76: mov r12, qword ptr [rbp - 0x38]
    r12 = v3085;

    // 0x141e4fd7a: mov rcx, r12
    rcx = v5695;

    // 0x141e4fd9a: or r9, qword ptr [rbp - 0xa0]
    r9 = v2849;

    // 0x141e4fda1: or r9, qword ptr [rbp - 0x18]
    r9 = v4888;

    // 0x141e4fdb2: or r9, r15
    r9 = v5293;

    // 0x141e4fdb5: or r9, r10
    r9 = v5256;

    // 0x141e4fdb8: or r9, r14
    r9 = v5389;

    // 0x141e4fdbf: add rcx, rsi
    rcx = v5746;

    // 0x141e4fdc9: mov rax, qword ptr [rbp - 0xc8]
    rax = v2805;

    // 0x141e4fdd0: sub rax, rdi
    rax = t116;

    // 0x141e4fdd3: sub rax, qword ptr [rbp - 0x78]
    rax = t117;

    // 0x141e4fdd7: mov rcx, rax
    rcx = v5808;

    // 0x141e4fde4: add rax, rcx
    rax = t118;

    // 0x141e4fdf4: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3125;

    // 0x141e4fdfb: mov r13, rcx
    r13 = v5851;

    // 0x141e4fdfe: and r13, rax
    r13 = t119;

    // 0x141e4fe01: mov rsi, r12
    rsi = v5695;

    // 0x141e4fe07: mov r14, rcx
    r14 = v5851;

    // 0x141e4fe0a: shr r14, 0x17
    r14 = t120;

    // 0x141e4fe0e: and r14, rax
    r14 = t121;

    // 0x141e4fe11: mov r11, r12
    r11 = v5695;

    // 0x141e4fe23: mov r8, r13
    r8 = v5855;

    // 0x141e4fe2a: mov rbx, r14
    rbx = v5880;

    // 0x141e4fe31: mov rdi, rbx
    rdi = v5922;

    // 0x141e4fe38: add rdi, r13
    rdi = v5916;

    // 0x141e4fe3f: mov r10, r8
    r10 = v5943;

    // 0x141e4fe46: add r10, rdi
    r10 = v5935;

    // 0x141e4fe66: add rax, rax
    rax = v5982;

    // 0x141e4fe73: add r10, r15
    r10 = v5997;

    // 0x141e4fe76: mov r15, r10
    r15 = v5999;

    // 0x141e4fe79: sub r10, rax
    r10 = v5999;

    // 0x141e4fe80: mov r11, rcx
    r11 = v5851;

    // 0x141e4fe83: shr rcx, 0x2e
    rcx = t122;

    // 0x141e4fe97: mov rsi, rdx
    rsi = v5973;

    // 0x141e4fef5: mov r12, qword ptr [rbp - 0x50]
    r12 = v2673;

    // 0x141e4fef9: mov rax, qword ptr [rbp - 8]
    rax = v5124;

    // 0x141e4ff12: sub r11, rsi
    r11 = t123;

    // 0x141e4ff19: add r11, rsi
    r11 = v6241;

    // 0x141e4ff24: mov rax, qword ptr [rbp - 0xe8]
    rax = v2792;

    // 0x141e4ff2b: sub rsi, rax
    rsi = t124;

    // 0x141e4ff2e: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3936;

    // 0x141e4ff32: imul rsi, rdi
    rsi = v6281;

    // 0x141e4ff36: add rsi, rax
    rsi = t125;

    // 0x141e4ff39: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3138;

    // 0x141e4ff40: sub rdx, rsi
    rdx = t126;

    // 0x141e4ff43: mov r8, qword ptr [rbp - 0x28]
    r8 = v4105;

    // 0x141e4ff47: mov rax, r8
    rax = v6313;

    // 0x141e4ff4e: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3031;

    // 0x141e4ff55: sub rcx, rsi
    rcx = t127;

    // 0x141e4ff58: sub rcx, rax
    rcx = v6323;

    // 0x141e4ff60: sub rdx, rax
    rdx = v6305;

    // 0x141e4ff63: add rax, rsi
    rax = v6295;

    // 0x141e4ff66: sub rdx, rcx
    rdx = v6343;

    // 0x141e4ff69: add rax, rcx
    rax = v6351;

    // 0x141e4ff6c: mov r11, qword ptr [rbp - 0x10]
    r11 = v5308;

    // 0x141e4ff74: add rax, rdx
    rax = v6367;

    // 0x141e4ffac: add rax, qword ptr [rbp - 0x88]
    rax = t128;

    // 0x141e4ffb8: mov r9, qword ptr [rbp - 0xd0]
    r9 = v3059;

    // 0x141e4ffbf: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2967;

    // 0x141e4ffd3: add rcx, rax
    rcx = v6458;

    // 0x141e4ffe8: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3725;

    // 0x141e5000b: add rcx, rdx
    rcx = v6499;

    // 0x141e5000e: imul rcx, rdi
    rcx = v6501;

    // 0x141e50015: mov rsi, r8
    rsi = v6313;

    // 0x141e5001c: sub rdx, rsi
    rdx = v6513;

    // 0x141e5001f: mov r10, rsi
    r10 = v6523;

    // 0x141e50034: sub rdx, rsi
    rdx = v6527;

    // 0x141e50049: sub rdx, rdi
    rdx = v6551;

    // 0x141e5005d: add rax, r9
    rax = v6444;

    // 0x141e50063: add rax, r10
    rax = v6603;

    // 0x141e50066: add rax, rsi
    rax = v6611;

    // 0x141e50069: add rax, rdi
    rax = v6619;

    // 0x141e5006c: add rax, r8
    rax = v6627;

    // 0x141e50087: pop rbp
    rbp = v2057;

    // 0x140461900: mov rsp, r12
    rsp = v6211;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5319;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5481;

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
    r9 = v5656;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v5779;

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
    rbx = v6213;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6260;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6381;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14000f5d9: mov rsi, rcx
    rsi = v6687;

    // 0x14000f5e6: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x14000f5f0: mov r10, r8
    r10 = v6693;

    // 0x14000f5f3: imul r10, r9
    r10 = t129;

    // 0x14000f5f7: mov rbx, r10
    rbx = v6829;

    // 0x14000f5fa: shr rbx, 0x20
    rbx = t130;

    // 0x14000f5fe: mov rcx, r10
    rcx = v6829;

    // 0x14000f601: shr rcx, 0x3c
    rcx = t131;

    // 0x14000f605: shr rbx, cl
    rbx = t132;

    // 0x14000f608: xor rbx, r10
    rbx = t133;

    // 0x14000f60b: imul rbx, r9
    rbx = t134;

    // 0x14000f60f: xor rbx, r8
    rbx = t135;

    // 0x14000f615: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14000f628: imul rcx, rbx
    rcx = t136;

    // 0x14000f636: xor rdi, r8
    rdi = t137;

    // 0x14000f639: xor rdi, rcx
    rdi = t138;

    // 0x14000f63c: imul rbx, rax
    rbx = t139;

    // 0x14000f647: sub rax, rbx
    rax = t140;

    // 0x14000f64a: mov rcx, rdi
    rcx = v6904;

    // 0x14000f64d: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t141;
    *(uint8_t*)0x7fff001fee4e = t142;
    *(uint8_t*)0x7fff001fee4d = t143;
    *(uint8_t*)0x7fff001fee4c = t144;
    *(uint8_t*)0x7fff001fee4b = t145;
    *(uint8_t*)0x7fff001fee4a = t146;
    *(uint8_t*)0x7fff001fee49 = t147;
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
    *(uint8_t*)0x7fff001fee77 = t148;
    *(uint8_t*)0x7fff001fee76 = t149;
    *(uint8_t*)0x7fff001fee75 = t150;
    *(uint8_t*)0x7fff001fee74 = t151;
    *(uint8_t*)0x7fff001fee73 = t152;
    *(uint8_t*)0x7fff001fee72 = t153;
    *(uint8_t*)0x7fff001fee71 = t154;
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
    *(uint8_t*)0x7fff001fee97 = t155;
    *(uint8_t*)0x7fff001fee96 = t156;
    *(uint8_t*)0x7fff001fee95 = t157;
    *(uint8_t*)0x7fff001fee94 = t158;
    *(uint8_t*)0x7fff001fee93 = t159;
    *(uint8_t*)0x7fff001fee92 = t160;
    *(uint8_t*)0x7fff001fee91 = t161;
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
    *(uint8_t*)0x7fff001feecf = t162;
    *(uint8_t*)0x7fff001feece = t163;
    *(uint8_t*)0x7fff001feecd = t164;
    *(uint8_t*)0x7fff001feecc = t165;
    *(uint8_t*)0x7fff001feecb = t166;
    *(uint8_t*)0x7fff001feeca = t167;
    *(uint8_t*)0x7fff001feec9 = t168;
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
    *(uint8_t*)0x7fff001fee27 = t169;
    *(uint8_t*)0x7fff001fee26 = t170;
    *(uint8_t*)0x7fff001fee25 = t171;
    *(uint8_t*)0x7fff001fee24 = t172;
    *(uint8_t*)0x7fff001fee23 = t173;
    *(uint8_t*)0x7fff001fee22 = t174;
    *(uint8_t*)0x7fff001fee21 = t175;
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
    *(uint8_t*)0x7fff001fef2f = t176;
    *(uint8_t*)0x7fff001fef2e = t177;
    *(uint8_t*)0x7fff001fef2d = t178;
    *(uint8_t*)0x7fff001fef2c = t179;
    *(uint8_t*)0x7fff001fef2b = t180;
    *(uint8_t*)0x7fff001fef2a = t181;
    *(uint8_t*)0x7fff001fef29 = t182;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t183;
    *(uint8_t*)0x7fff001fef3e = t184;
    *(uint8_t*)0x7fff001fef3d = t185;
    *(uint8_t*)0x7fff001fef3c = t186;
    *(uint8_t*)0x7fff001fef3b = t187;
    *(uint8_t*)0x7fff001fef3a = t188;
    *(uint8_t*)0x7fff001fef39 = t189;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t190;
    *(uint8_t*)0x7fff001fef46 = t191;
    *(uint8_t*)0x7fff001fef45 = t192;
    *(uint8_t*)0x7fff001fef44 = t193;
    *(uint8_t*)0x7fff001fef43 = t194;
    *(uint8_t*)0x7fff001fef42 = t195;
    *(uint8_t*)0x7fff001fef41 = t196;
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
    *(uint8_t*)0x7fff001fef67 = t197;
    *(uint8_t*)0x7fff001fef66 = t198;
    *(uint8_t*)0x7fff001fef65 = t199;
    *(uint8_t*)0x7fff001fef64 = t200;
    *(uint8_t*)0x7fff001fef63 = t201;
    *(uint8_t*)0x7fff001fef62 = t202;
    *(uint8_t*)0x7fff001fef61 = t203;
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
    *(uint8_t*)0x7fff001fef97 = t204;
    *(uint8_t*)0x7fff001fef96 = t205;
    *(uint8_t*)0x7fff001fef95 = t206;
    *(uint8_t*)0x7fff001fef94 = t207;
    *(uint8_t*)0x7fff001fef93 = t208;
    *(uint8_t*)0x7fff001fef92 = t209;
    *(uint8_t*)0x7fff001fef91 = t210;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t211;
    *(uint8_t*)0x7fff001fef9e = t212;
    *(uint8_t*)0x7fff001fef9d = t213;
    *(uint8_t*)0x7fff001fef9c = t214;
    *(uint8_t*)0x7fff001fef9b = t215;
    *(uint8_t*)0x7fff001fef9a = t216;
    *(uint8_t*)0x7fff001fef99 = t217;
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
    *(uint8_t*)0x7fff001fefb7 = t218;
    *(uint8_t*)0x7fff001fefb6 = t219;
    *(uint8_t*)0x7fff001fefb5 = t220;
    *(uint8_t*)0x7fff001fefb4 = t221;
    *(uint8_t*)0x7fff001fefb3 = t222;
    *(uint8_t*)0x7fff001fefb2 = t223;
    *(uint8_t*)0x7fff001fefb1 = t224;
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

    // 0x14039e330: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141263b00: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141263b11: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141e4f3e6: push rbp
    *(uint8_t*)0x7fff001fee37 = t197;
    *(uint8_t*)0x7fff001fee36 = t198;
    *(uint8_t*)0x7fff001fee35 = t199;
    *(uint8_t*)0x7fff001fee34 = t200;
    *(uint8_t*)0x7fff001fee33 = t201;
    *(uint8_t*)0x7fff001fee32 = t202;
    *(uint8_t*)0x7fff001fee31 = t203;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141e4f3f9: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t225;
    *(uint8_t*)0x7fff001fed4e = t226;
    *(uint8_t*)0x7fff001fed4d = t227;
    *(uint8_t*)0x7fff001fed4c = t228;
    *(uint8_t*)0x7fff001fed4b = t229;
    *(uint8_t*)0x7fff001fed4a = t230;
    *(uint8_t*)0x7fff001fed49 = t231;
    *(uint64_t*)0x7fff001fed48 = v2792;

    // 0x141e4f41d: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t232;
    *(uint8_t*)0x7fff001fed6e = t233;
    *(uint8_t*)0x7fff001fed6d = t234;
    *(uint8_t*)0x7fff001fed6c = t235;
    *(uint8_t*)0x7fff001fed6b = t236;
    *(uint8_t*)0x7fff001fed6a = t237;
    *(uint8_t*)0x7fff001fed69 = t238;
    *(uint64_t*)0x7fff001fed68 = v2805;

    // 0x141e4f430: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x1fbf6262599d7edb;

    // 0x141e4f43a: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v2849;

    // 0x141e4f44e: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x1fbf6262599d7edc;

    // 0x141e4f46d: cmp r13, rdi
    *(bytes<0>*)<sym> = 0xf4c4bd16d44cdb38;

    // 0x141e4f491: cmp r13, r8
    *(bytes<0>*)<sym> = 0x52666ee2369cd498;

    // 0x141e4f49f: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x3c;
    *(uint8_t*)0x7fff001fedde = 0xa5;
    *(uint8_t*)0x7fff001feddd = 0xbb;
    *(uint8_t*)0x7fff001feddc = 0x9b;
    *(uint8_t*)0x7fff001feddb = 0xb1;
    *(uint8_t*)0x7fff001fedda = 0xa4;
    *(uint8_t*)0x7fff001fedd9 = 0xe5;
    *(uint64_t*)0x7fff001fedd8 = v2967;

    // 0x141e4f4ab: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t239;
    *(uint8_t*)0x7fff001fee26 = t240;
    *(uint8_t*)0x7fff001fee25 = t241;
    *(uint8_t*)0x7fff001fee24 = t242;
    *(uint8_t*)0x7fff001fee23 = t243;
    *(uint8_t*)0x7fff001fee22 = t244;
    *(uint8_t*)0x7fff001fee21 = t245;
    *(uint64_t*)0x7fff001fee20 = v2988;

    // 0x141e4f4b6: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v2957;

    // 0x141e4f4bf: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t246;
    *(uint8_t*)0x7fff001fed9e = t247;
    *(uint8_t*)0x7fff001fed9d = t248;
    *(uint8_t*)0x7fff001fed9c = t249;
    *(uint8_t*)0x7fff001fed9b = t250;
    *(uint8_t*)0x7fff001fed9a = t251;
    *(uint8_t*)0x7fff001fed99 = t252;
    *(uint64_t*)0x7fff001fed98 = v3018;

    // 0x141e4f4cb: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x60;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x4;
    *(uint64_t*)0x7fff001fed50 = v3031;

    // 0x141e4f4e2: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xf0;
    *(uint64_t*)0x7fff001fedf0 = v3046;

    // 0x141e4f4ee: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x3d;
    *(uint64_t*)0x7fff001fed60 = v3059;

    // 0x141e4f4fd: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t253;
    *(uint8_t*)0x7fff001feda6 = t254;
    *(uint8_t*)0x7fff001feda5 = t255;
    *(uint8_t*)0x7fff001feda4 = t256;
    *(uint8_t*)0x7fff001feda3 = t257;
    *(uint8_t*)0x7fff001feda2 = t258;
    *(uint8_t*)0x7fff001feda1 = t259;
    *(uint64_t*)0x7fff001feda0 = v3072;

    // 0x141e4f50c: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3085;

    // 0x141e4f518: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t260;
    *(uint8_t*)0x7fff001fed86 = t261;
    *(uint8_t*)0x7fff001fed85 = t262;
    *(uint8_t*)0x7fff001fed84 = t263;
    *(uint8_t*)0x7fff001fed83 = t264;
    *(uint8_t*)0x7fff001fed82 = t265;
    *(uint8_t*)0x7fff001fed81 = t266;
    *(uint64_t*)0x7fff001fed80 = v3098;

    // 0x141e4f51f: mov esi, dword ptr [r12 + 0x120]
    *(bytes<0>*)<sym> = t267;

    // 0x141e4f527: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t268;
    *(uint8_t*)0x7fff001fed8e = t269;
    *(uint8_t*)0x7fff001fed8d = t270;
    *(uint8_t*)0x7fff001fed8c = t271;
    *(uint8_t*)0x7fff001fed8b = t201;
    *(uint8_t*)0x7fff001fed8a = t202;
    *(uint8_t*)0x7fff001fed89 = t203;
    *(uint64_t*)0x7fff001fed88 = v3112;

    // 0x141e4f536: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t272;
    *(uint8_t*)0x7fff001fed76 = t273;
    *(uint8_t*)0x7fff001fed75 = t274;
    *(uint8_t*)0x7fff001fed74 = t275;
    *(uint8_t*)0x7fff001fed73 = t276;
    *(uint8_t*)0x7fff001fed72 = t277;
    *(uint8_t*)0x7fff001fed71 = t278;
    *(uint64_t*)0x7fff001fed70 = v3125;

    // 0x141e4f545: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t279;
    *(uint8_t*)0x7fff001fed5e = t280;
    *(uint8_t*)0x7fff001fed5d = t281;
    *(uint8_t*)0x7fff001fed5c = t282;
    *(uint8_t*)0x7fff001fed5b = t283;
    *(uint8_t*)0x7fff001fed5a = t284;
    *(uint8_t*)0x7fff001fed59 = t285;
    *(uint64_t*)0x7fff001fed58 = v3138;

    // 0x141e4f60c: mov qword ptr [rax + rcx], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0xf5;
    *(uint64_t*)0x7fff001ff008 = v3354;

    // 0x141e4f63f: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xee;
    *(uint64_t*)0x7fff001fede0 = v2673;

    // 0x141e4f733: cmp r15, rax
    *(bytes<0>*)<sym> = 0x8614ebcf674e7dc3;

    // 0x141e4f740: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3725;

    // 0x141e4f7f9: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3936;

    // 0x141e4f856: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xdb983ffa7e293956;

    // 0x141e4f88a: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4105;

    // 0x141e4f9ab: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4459;

    // 0x141e4f9e0: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4530;

    // 0x141e4fb11: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4888;

    // 0x141e4fb59: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = t286;
    *(uint8_t*)0x7fff001fedae = t287;
    *(uint8_t*)0x7fff001fedad = t288;
    *(uint8_t*)0x7fff001fedac = t289;
    *(uint8_t*)0x7fff001fedab = t290;
    *(uint8_t*)0x7fff001fedaa = t291;
    *(uint8_t*)0x7fff001feda9 = t292;
    *(uint64_t*)0x7fff001feda8 = v4976;

    // 0x141e4fb9a: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x64;
    *(uint8_t*)0x7fff001fedb6 = 0xe9;
    *(uint8_t*)0x7fff001fedb5 = 0xa;
    *(uint8_t*)0x7fff001fedb4 = 0x4a;
    *(uint8_t*)0x7fff001fedb3 = 0x59;
    *(uint8_t*)0x7fff001fedb2 = 0xef;
    *(uint8_t*)0x7fff001fedb1 = 0x58;
    *(uint64_t*)0x7fff001fedb0 = v5068;

    // 0x141e4fbb8: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0xa1;
    *(uint8_t*)0x7fff001fedbe = 0x14;
    *(uint8_t*)0x7fff001fedbd = 0xa8;
    *(uint8_t*)0x7fff001fedbc = 0x2a;
    *(uint8_t*)0x7fff001fedbb = 0xa;
    *(uint8_t*)0x7fff001fedba = 0x73;
    *(uint8_t*)0x7fff001fedb9 = 0x64;
    *(uint64_t*)0x7fff001fedb8 = v5100;

    // 0x141e4fbd1: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v5124;

    // 0x141e4fc57: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4923;

    // 0x141e4fc6d: mov qword ptr [r11], r14
    *(uint8_t*)0x7fff001fee47 = 0x64;
    *(uint8_t*)0x7fff001fee46 = 0xe9;
    *(uint8_t*)0x7fff001fee45 = 0xa;
    *(uint8_t*)0x7fff001fee44 = 0x4a;
    *(uint8_t*)0x7fff001fee43 = 0x59;
    *(uint8_t*)0x7fff001fee42 = 0xef;
    *(uint8_t*)0x7fff001fee41 = 0x58;
    *(uint64_t*)0x7fff001fee40 = v5076;

    // 0x141e4fc70: mov qword ptr [r11 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x7f;
    *(uint8_t*)0x7fff001fee4c = 0xff;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x1f;
    *(uint8_t*)0x7fff001fee49 = 0xf0;
    *(uint64_t*)0x7fff001fee48 = v5319;

    // 0x141e4fcd7: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5308;

    // 0x141e4fcde: mov qword ptr [r11 + 0x30], rbx
    *(uint8_t*)0x7fff001fee77 = t293;
    *(uint8_t*)0x7fff001fee76 = t294;
    *(uint8_t*)0x7fff001fee75 = t295;
    *(uint8_t*)0x7fff001fee74 = t296;
    *(uint8_t*)0x7fff001fee73 = t297;
    *(uint8_t*)0x7fff001fee72 = t298;
    *(uint8_t*)0x7fff001fee71 = t299;
    *(uint64_t*)0x7fff001fee70 = v5481;

    // 0x141e4fd3c: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5256;

    // 0x141e4fd5e: mov qword ptr [r11 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t300;
    *(uint8_t*)0x7fff001fef2e = t301;
    *(uint8_t*)0x7fff001fef2d = t302;
    *(uint8_t*)0x7fff001fef2c = t303;
    *(uint8_t*)0x7fff001fef2b = t304;
    *(uint8_t*)0x7fff001fef2a = t305;
    *(uint8_t*)0x7fff001fef29 = t306;
    *(uint64_t*)0x7fff001fef28 = v5656;

    // 0x141e4fd6f: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = 0x2b;
    *(uint8_t*)0x7fff001fedce = 0x4;
    *(uint8_t*)0x7fff001fedcd = 0x27;
    *(uint8_t*)0x7fff001fedcc = 0xb0;
    *(uint8_t*)0x7fff001fedcb = 0xd3;
    *(uint8_t*)0x7fff001fedca = 0xf;
    *(uint8_t*)0x7fff001fedc9 = 0x1a;
    *(uint64_t*)0x7fff001fedc8 = v2807;

    // 0x141e4fdc2: mov qword ptr [r11 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0xdc;
    *(uint8_t*)0x7fff001fef36 = 0xbb;
    *(uint8_t*)0x7fff001fef35 = 0x2e;
    *(uint8_t*)0x7fff001fef34 = 0xce;
    *(uint8_t*)0x7fff001fef33 = 0x8b;
    *(uint8_t*)0x7fff001fef32 = 0x15;
    *(uint8_t*)0x7fff001fef31 = 0x19;
    *(uint64_t*)0x7fff001fef30 = v5779;

    // 0x141e4fdeb: add qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x7f;
    *(uint8_t*)0x7fff001fee2c = 0xff;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x1f;
    *(uint8_t*)0x7fff001fee29 = 0xf0;
    *(uint64_t*)0x7fff001fee28 = v5124;

    // 0x141e4fea8: cmp r13, rdi
    *(bytes<0>*)<sym> = v5916;

    // 0x141e4feba: cmp rdx, rdi
    *(bytes<0>*)<sym> = v5973;

    // 0x141e4fede: cmp r15, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e4fef0: cmp r15, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e4fefd: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x7f;
    *(uint8_t*)0x7fff001fef94 = 0xff;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x1f;
    *(uint8_t*)0x7fff001fef91 = 0xf0;
    *(uint64_t*)0x7fff001fef90 = v6213;

    // 0x141e4ff1c: mov qword ptr [r12 + 0x158], r11
    *(uint8_t*)0x7fff001fef9f = 0xdc;
    *(uint8_t*)0x7fff001fef9e = 0xbb;
    *(uint8_t*)0x7fff001fef9d = 0x2e;
    *(uint8_t*)0x7fff001fef9c = 0xce;
    *(uint8_t*)0x7fff001fef9b = 0x8b;
    *(uint8_t*)0x7fff001fef9a = 0x15;
    *(uint8_t*)0x7fff001fef99 = 0x19;
    *(uint64_t*)0x7fff001fef98 = v6260;

    // 0x141e4ff77: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t307;
    *(uint8_t*)0x7fff001fefb6 = t308;
    *(uint8_t*)0x7fff001fefb5 = t309;
    *(uint8_t*)0x7fff001fefb4 = t310;
    *(uint8_t*)0x7fff001fefb3 = t311;
    *(uint8_t*)0x7fff001fefb2 = t312;
    *(uint8_t*)0x7fff001fefb1 = t313;
    *(uint64_t*)0x7fff001fefb0 = v6381;

    // 0x141e4ff9a: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v6411;

    // 0x141e4ffd6: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v6466;

    // 0x140461903: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0x19;
    *(uint64_t*)0x7fff001fee38 = 0x140461908;

    // 0x140461910: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0x19;
    *(uint64_t*)0x7fff001feff8 = 0x140461914;

    // 0x14000f5d0: push r14
    *(uint8_t*)0x7fff001feff7 = t314;
    *(uint8_t*)0x7fff001feff6 = t315;
    *(uint8_t*)0x7fff001feff5 = t316;
    *(uint8_t*)0x7fff001feff4 = t317;
    *(uint8_t*)0x7fff001feff3 = t318;
    *(uint8_t*)0x7fff001feff2 = t319;
    *(uint8_t*)0x7fff001feff1 = t320;
    *(uint64_t*)0x7fff001feff0 = v6699;

    // 0x14000f5d2: push rsi
    *(uint8_t*)0x7fff001fefef = t321;
    *(uint8_t*)0x7fff001fefee = t322;
    *(uint8_t*)0x7fff001fefed = t323;
    *(uint8_t*)0x7fff001fefec = t324;
    *(uint8_t*)0x7fff001fefeb = t325;
    *(uint8_t*)0x7fff001fefea = t326;
    *(uint8_t*)0x7fff001fefe9 = t327;
    *(uint64_t*)0x7fff001fefe8 = v6707;

    // 0x14000f5d3: push rdi
    *(uint8_t*)0x7fff001fefe7 = 0xdc;
    *(uint8_t*)0x7fff001fefe6 = 0xbb;
    *(uint8_t*)0x7fff001fefe5 = 0x2e;
    *(uint8_t*)0x7fff001fefe4 = 0xce;
    *(uint8_t*)0x7fff001fefe3 = 0x8b;
    *(uint8_t*)0x7fff001fefe2 = 0x15;
    *(uint8_t*)0x7fff001fefe1 = 0x19;
    *(uint64_t*)0x7fff001fefe0 = v6739;

    // 0x14000f5d4: push rbx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x7f;
    *(uint8_t*)0x7fff001fefdc = 0xff;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x1f;
    *(uint8_t*)0x7fff001fefd9 = 0xf0;
    *(uint64_t*)0x7fff001fefd8 = v6737;

    // 0x14000f612: mov qword ptr [rsi], rdx
    *(uint8_t*)0x7fff001ff02f = t328;
    *(uint8_t*)0x7fff001ff02e = t329;
    *(uint8_t*)0x7fff001ff02d = t330;
    *(uint8_t*)0x7fff001ff02c = t331;
    *(uint8_t*)0x7fff001ff02b = t332;
    *(uint8_t*)0x7fff001ff02a = t333;
    *(uint8_t*)0x7fff001ff029 = t334;
    *(uint64_t*)0x7fff001ff028 = v6743;

    // 0x14000f64d: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0xf6;
    *(uint64_t*)0x7fff001fefa8 = 0x14000f64f;

    // 0xb867c708a0ed8e38: add byte ptr [rax], al
    *(uint8_t*)0xb867c708a0ed8e38 = t335;
    *(uint8_t*)0xb867c708a0ed8e38 = t335;

    // 0xb867c708a0ed8e3a: add byte ptr [rax], al
    *(uint8_t*)0xb867c708a0ed8e38 = t336;
    *(uint8_t*)0xb867c708a0ed8e38 = t336;

    // 0xb867c708a0ed8e3c: add byte ptr [rax], al
    *(uint8_t*)0xb867c708a0ed8e38 = t337;
    *(uint8_t*)0xb867c708a0ed8e38 = t337;

    // 0xb867c708a0ed8e3e: add byte ptr [rax], al
    *(uint8_t*)0xb867c708a0ed8e38 = t338;
    *(uint8_t*)0xb867c708a0ed8e38 = t338;

    // 0xb867c708a0ed8e40: add byte ptr [rax], al
    *(uint8_t*)0xb867c708a0ed8e38 = t339;
    *(uint8_t*)0xb867c708a0ed8e38 = t339;

    // 0xb867c708a0ed8e42: add byte ptr [rax], al
    *(uint8_t*)0xb867c708a0ed8e38 = t340;
    *(uint8_t*)0xb867c708a0ed8e38 = t340;

    // 0xb867c708a0ed8e44: add byte ptr [rax], al
    *(uint8_t*)0xb867c708a0ed8e38 = t341;
    *(uint8_t*)0xb867c708a0ed8e38 = t341;

    // 0xb867c708a0ed8e46: add byte ptr [rax], al
    *(uint8_t*)0xb867c708a0ed8e38 = t342;
    *(uint8_t*)0xb867c708a0ed8e38 = t342;

    // 0xb867c708a0ed8e48: add byte ptr [rax], al
    *(uint8_t*)0xb867c708a0ed8e38 = t343;
    *(uint8_t*)0xb867c708a0ed8e38 = t343;

    // 0xb867c708a0ed8e4a: add byte ptr [rax], al
    *(uint8_t*)0xb867c708a0ed8e38 = t344;
    *(uint8_t*)0xb867c708a0ed8e38 = t344;

    // 0xb867c708a0ed8e4c: add byte ptr [rax], al
    *(uint8_t*)0xb867c708a0ed8e38 = t345;
    *(uint8_t*)0xb867c708a0ed8e38 = t345;

    // 0xb867c708a0ed8e4e: add byte ptr [rax], al
    *(uint8_t*)0xb867c708a0ed8e38 = t346;
    *(uint8_t*)0xb867c708a0ed8e38 = t346;

    // 0xb867c708a0ed8e50: add byte ptr [rax], al
    *(uint8_t*)0xb867c708a0ed8e38 = t347;
    *(uint8_t*)0xb867c708a0ed8e38 = t347;

    // 0xb867c708a0ed8e52: add byte ptr [rax], al
    *(uint8_t*)0xb867c708a0ed8e38 = t348;
    *(uint8_t*)0xb867c708a0ed8e38 = t348;

    // 0xb867c708a0ed8e54: add byte ptr [rax], al
    *(uint8_t*)0xb867c708a0ed8e38 = t349;
    *(uint8_t*)0xb867c708a0ed8e38 = t349;

    // 0xb867c708a0ed8e56: add byte ptr [rax], al
    *(uint8_t*)0xb867c708a0ed8e38 = t350;
    *(uint8_t*)0xb867c708a0ed8e38 = t350;

    // 0xb867c708a0ed8e58: add byte ptr [rax], al
    *(uint8_t*)0xb867c708a0ed8e38 = t351;
    *(uint8_t*)0xb867c708a0ed8e38 = t351;

    // 0xb867c708a0ed8e5a: add byte ptr [rax], al
    *(uint8_t*)0xb867c708a0ed8e38 = t352;
    *(uint8_t*)0xb867c708a0ed8e38 = t352;

    // 0xb867c708a0ed8e5c: add byte ptr [rax], al
    *(uint8_t*)0xb867c708a0ed8e38 = t353;
    *(uint8_t*)0xb867c708a0ed8e38 = t353;

    // 0xb867c708a0ed8e5e: add byte ptr [rax], al
    *(uint8_t*)0xb867c708a0ed8e38 = t354;
    *(uint8_t*)0xb867c708a0ed8e38 = t354;

    // 0xb867c708a0ed8e60: add byte ptr [rax], al
    *(uint8_t*)0xb867c708a0ed8e38 = t355;
    *(uint8_t*)0xb867c708a0ed8e38 = t355;

    // 0xb867c708a0ed8e62: add byte ptr [rax], al
    *(uint8_t*)0xb867c708a0ed8e38 = t356;
    *(uint8_t*)0xb867c708a0ed8e38 = t356;

    // 0xb867c708a0ed8e64: add byte ptr [rax], al
    *(uint8_t*)0xb867c708a0ed8e38 = t357;
    *(uint8_t*)0xb867c708a0ed8e38 = t357;

    // 0xb867c708a0ed8e66: add byte ptr [rax], al
    *(uint8_t*)0xb867c708a0ed8e38 = t358;
    *(uint8_t*)0xb867c708a0ed8e38 = t358;

    // 0xb867c708a0ed8e68: add byte ptr [rax], al
    *(uint8_t*)0xb867c708a0ed8e38 = t359;
    *(uint8_t*)0xb867c708a0ed8e38 = t359;

    // 0xb867c708a0ed8e6a: add byte ptr [rax], al
    *(uint8_t*)0xb867c708a0ed8e38 = t360;
    *(uint8_t*)0xb867c708a0ed8e38 = t360;

    // 0xb867c708a0ed8e6c: add byte ptr [rax], al
    *(uint8_t*)0xb867c708a0ed8e38 = t361;
    *(uint8_t*)0xb867c708a0ed8e38 = t361;

    // 0xb867c708a0ed8e6e: add byte ptr [rax], al
    *(uint8_t*)0xb867c708a0ed8e38 = t362;
    *(uint8_t*)0xb867c708a0ed8e38 = t362;

    // 0xb867c708a0ed8e70: add byte ptr [rax], al
    *(uint8_t*)0xb867c708a0ed8e38 = t363;
    *(uint8_t*)0xb867c708a0ed8e38 = t363;

    // 0xb867c708a0ed8e72: add byte ptr [rax], al
    *(uint8_t*)0xb867c708a0ed8e38 = t364;
    *(uint8_t*)0xb867c708a0ed8e38 = t364;

    // 0xb867c708a0ed8e74: add byte ptr [rax], al
    *(uint8_t*)0xb867c708a0ed8e38 = t365;
    *(uint8_t*)0xb867c708a0ed8e38 = t365;

    // 0xb867c708a0ed8e76: add byte ptr [rax], al
    *(uint8_t*)0xb867c708a0ed8e38 = t366;
    *(uint8_t*)0xb867c708a0ed8e38 = t366;

    // 0xb867c708a0ed8e78: add byte ptr [rax], al
    *(uint8_t*)0xb867c708a0ed8e38 = t367;
    *(uint8_t*)0xb867c708a0ed8e38 = t367;

    // 0xb867c708a0ed8e7a: add byte ptr [rax], al
    *(uint8_t*)0xb867c708a0ed8e38 = t368;
    *(uint8_t*)0xb867c708a0ed8e38 = t368;

    // 0xb867c708a0ed8e7c: add byte ptr [rax], al
    *(uint8_t*)0xb867c708a0ed8e38 = t369;
    *(uint8_t*)0xb867c708a0ed8e38 = t369;

    // 0xb867c708a0ed8e7e: add byte ptr [rax], al
    *(uint8_t*)0xb867c708a0ed8e38 = t370;
    *(uint8_t*)0xb867c708a0ed8e38 = t370;

    // 0xb867c708a0ed8e80: add byte ptr [rax], al
    *(uint8_t*)0xb867c708a0ed8e38 = t371;
    *(uint8_t*)0xb867c708a0ed8e38 = t371;

    // 0xb867c708a0ed8e82: add byte ptr [rax], al
    *(uint8_t*)0xb867c708a0ed8e38 = t372;
    *(uint8_t*)0xb867c708a0ed8e38 = t372;

    // 0xb867c708a0ed8e84: add byte ptr [rax], al
    *(uint8_t*)0xb867c708a0ed8e38 = t373;
    *(uint8_t*)0xb867c708a0ed8e38 = t373;

    // 0xb867c708a0ed8e86: add byte ptr [rax], al
    *(uint8_t*)0xb867c708a0ed8e38 = t374;
    *(uint8_t*)0xb867c708a0ed8e38 = t374;

    // 0xb867c708a0ed8e88: add byte ptr [rax], al
    *(uint8_t*)0xb867c708a0ed8e38 = t375;
    *(uint8_t*)0xb867c708a0ed8e38 = t375;

    // 0xb867c708a0ed8e8a: add byte ptr [rax], al
    *(uint8_t*)0xb867c708a0ed8e38 = t376;
    *(uint8_t*)0xb867c708a0ed8e38 = t376;

    // 0xb867c708a0ed8e8c: add byte ptr [rax], al
    *(uint8_t*)0xb867c708a0ed8e38 = t377;
    *(uint8_t*)0xb867c708a0ed8e38 = t377;
```
