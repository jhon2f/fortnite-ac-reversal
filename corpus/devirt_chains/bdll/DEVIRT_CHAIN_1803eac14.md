# Devirtualized pseudocode — chain bdll_1803eac14

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803eac14` |
| seed | `0x83eeba5c56503b1a` |
| insns_emulated | `4000` |
| expected_insns | `791` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x25792f9778baf7c0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 804 |
| raw mem_writes | 7331 |
| stmts after lifting | 8135 |
| constant-only writes before fold | 7397 |
| constant-only writes after fold  | 7397 |
| byte-stores coalesced | 6304 |
| stmts killed by DCE | 6772 |
| CSE duplicate RHS avoided | 11 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x7e6a7927c2e718f1
   rdx = 0x2000000
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef88
   rip = 0x25792f9778baf7c2
```

## CSE common sub-expressions

```
    t1 = (v4162 ^ v4158)
    t2 = (v4164 * v4158)
    t3 = (v4175 >> 0x3c)
    t4 = (v4184 >> 0x20)
    t5 = (v4186 >> (zext<64>(extract<7:0>(v4177)) & 0x3f))
    t6 = (v4193 ^ v4171)
    t7 = (v4209 ^ v4207)
    t8 = (v4211 * v4207)
    t9 = (v4222 >> 0x3c)
   t10 = (v4231 >> 0x20)
   t11 = (v4233 >> (zext<64>(extract<7:0>(v4224)) & 0x3f))
   t12 = (v4200 * v4158)
   t13 = (v4240 ^ v4218)
   t14 = (v4251 * v4207)
   t15 = (v4266 ^ v4264)
   t16 = (v4268 * v4264)
   t17 = (v4279 >> 0x3c)
   t18 = (v4288 >> 0x20)
   t19 = (v4290 >> (zext<64>(extract<7:0>(v4281)) & 0x3f))
   t20 = (v4297 ^ v4275)
   t21 = (v4304 * v4264)
   t22 = (v4311 ^ v4247)
   t23 = (v4322 ^ v4315)
   t24 = (v4333 ^ v4331)
   t25 = (v4335 * v4331)
   t26 = (v4346 >> 0x3c)
   t27 = (v4355 >> 0x20)
   t28 = (v4357 >> (zext<64>(extract<7:0>(v4348)) & 0x3f))
   t29 = (v4364 ^ v4342)
   t30 = (v4371 * v4331)
   t31 = (v4378 ^ v4247)
   t32 = (v4389 ^ v4382)
   t33 = (v4262 ^ v4247)
   t34 = (v4416 + v4398)
   t35 = (v4391 | v4324)
   t36 = concat(0x0, ((v4438 == 1) ? 0x1 : 0x0))
   t37 = (v4444 ^ v4442)
   t38 = (v4446 * v4442)
   t39 = (v4457 >> 0x3c)
   t40 = (v4466 >> 0x20)
   t41 = (v4468 >> (zext<64>(extract<7:0>(v4459)) & 0x3f))
   t42 = (v4475 ^ v4453)
   t43 = (v4482 * v4442)
   t44 = (v4489 ^ v4247)
   t45 = concat(0x0, ((v4508 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v4514)
   t47 = (v4418 * v4522)
   t48 = (v4772 - v4746)
   t49 = (v4782 + v4746)
   t50 = (v4979 - v4971)
   t51 = (v4989 + v4981)
   t52 = (v5015 ^ v5011)
   t53 = (v5017 * v5011)
   t54 = (v5028 >> 0x3c)
   t55 = (v5037 >> 0x20)
   t56 = (v5039 >> (zext<64>(extract<7:0>(v5030)) & 0x3f))
   t57 = (v5055 ^ v5053)
   t58 = (v5057 * v5053)
   t59 = (v5068 >> 0x3c)
   t60 = (v5077 >> 0x20)
   t61 = (v5079 >> (zext<64>(extract<7:0>(v5070)) & 0x3f))
   t62 = (v5046 ^ v5024)
   t63 = (v5093 * v5011)
   t64 = (v5086 ^ v5064)
   t65 = (v5104 * v5053)
   t66 = (v5111 ^ v5100)
   t67 = (v5122 ^ v5115)
   t68 = (v5133 ^ v5131)
   t69 = (v5135 * v5131)
   t70 = (v5146 >> 0x3c)
   t71 = (v5155 >> 0x20)
   t72 = (v5157 >> (zext<64>(extract<7:0>(v5148)) & 0x3f))
   t73 = (v5164 ^ v5142)
   t74 = (v5171 * v5131)
   t75 = (v5178 ^ v5100)
   t76 = (v5189 ^ v5182)
   t77 = (v5200 ^ v5198)
   t78 = (v5202 * v5198)
   t79 = (v5213 >> 0x3c)
   t80 = (v5222 >> 0x20)
   t81 = (v5224 >> (zext<64>(extract<7:0>(v5215)) & 0x3f))
   t82 = (v5231 ^ v5209)
   t83 = (v5238 * v5198)
   t84 = (v5245 ^ v5100)
   t85 = (v5256 ^ v5249)
   t86 = (v5276 - v5003)
   t87 = (v5303 | v5124)
   t88 = (v5305 | v5258)
   t89 = concat(0x0, ((v5324 == 1) ? 0x1 : 0x0))
   t90 = (v5330 ^ v5328)
   t91 = (v5332 * v5328)
   t92 = (v5343 >> 0x3c)
   t93 = (v5352 >> 0x20)
   t94 = (v5354 >> (zext<64>(extract<7:0>(v5345)) & 0x3f))
   t95 = (v5361 ^ v5339)
   t96 = (v5388 * v5328)
   t97 = (v5395 ^ v5100)
   t98 = (v5399 - v5003)
   t99 = (v5433 + v5425)
  t100 = (v5494 - v5003)
  t101 = (v5559 - v5507)
  t102 = (v5596 + v5588)
  t103 = (v5507 + v2852)
  t104 = (v5622 + v5614)
  t105 = (v5258 | v5191)
  t106 = (v5657 | v5124)
  t107 = concat(extract<63:8>(v5636), ((v5669 == 0) ? 0x1 : 0x0))
  t108 = concat(0x0, (0x1 | ((v5669 == 0) ? 0x1 : 0x0)))
  t109 = zext<?>(v5690)
  t110 = (v5724 * v5706)
  t111 = (v5730 + v5726)
  t112 = (v5732 * v5013)
  t113 = (v5755 - v5748)
  t114 = (v5765 + v5757)
  t115 = concat(extract<63:8>(v5644), 0x1)
  t116 = (v5857 + v4398)
  t117 = (v5859 * v5867)
  t118 = (v4964 - v5869)
  t119 = (v5881 + v5873)
  t120 = (v5905 * v5867)
  t121 = (v5911 + v5907)
  t122 = (v5907 - v5921)
  t123 = (v5944 + v5936)
  t124 = concat(extract<63:8>(v5644), 0x0)
  t125 = (v5983 - v5897)
  t126 = (v6007 + v5999)
  t127 = (v6095 * v6097)
  t128 = (v6261 * v6263)
  t129 = (v6269 + v6265)
  t130 = (v6373 * v6263)
  t131 = (v6379 + v6375)
  t132 = (v6404 - v5897)
  t133 = (v6422 + v6414)
  t134 = (v6432 * v4515)
  t135 = (v6434 + v6444)
  t136 = (v6444 - v5897)
  t137 = (v6478 + v6470)
  t138 = (v5897 + v2852)
  t139 = (v6512 + v6504)
  t140 = (v6557 + v6549)
  t141 = (v6579 + v6571)
  t142 = (v6601 + v6593)
  t143 = (v6446 + v5921)
  t144 = (v6663 + v6655)
  t145 = (v6665 + v5636)
  t146 = extract<63:56>(v2059)
  t147 = extract<55:48>(v2059)
  t148 = extract<47:40>(v2059)
  t149 = extract<39:32>(v2059)
  t150 = extract<31:24>(v2059)
  t151 = extract<23:16>(v2059)
  t152 = extract<15:8>(v2059)
  t153 = extract<63:56>(v2050)
  t154 = extract<55:48>(v2050)
  t155 = extract<47:40>(v2050)
  t156 = extract<39:32>(v2050)
  t157 = extract<31:24>(v2050)
  t158 = extract<23:16>(v2050)
  t159 = extract<15:8>(v2050)
  t160 = extract<63:56>(v2056)
  t161 = extract<55:48>(v2056)
  t162 = extract<47:40>(v2056)
  t163 = extract<39:32>(v2056)
  t164 = extract<31:24>(v2056)
  t165 = extract<23:16>(v2056)
  t166 = extract<15:8>(v2056)
  t167 = extract<63:56>(v2048)
  t168 = extract<55:48>(v2048)
  t169 = extract<47:40>(v2048)
  t170 = extract<39:32>(v2048)
  t171 = extract<31:24>(v2048)
  t172 = extract<23:16>(v2048)
  t173 = extract<15:8>(v2048)
  t174 = extract<63:56>(v2049)
  t175 = extract<55:48>(v2049)
  t176 = extract<47:40>(v2049)
  t177 = extract<39:32>(v2049)
  t178 = extract<31:24>(v2049)
  t179 = extract<23:16>(v2049)
  t180 = extract<15:8>(v2049)
  t181 = extract<63:56>(v2055)
  t182 = extract<55:48>(v2055)
  t183 = extract<47:40>(v2055)
  t184 = extract<39:32>(v2055)
  t185 = extract<31:24>(v2055)
  t186 = extract<23:16>(v2055)
  t187 = extract<15:8>(v2055)
  t188 = extract<63:56>(v2054)
  t189 = extract<55:48>(v2054)
  t190 = extract<47:40>(v2054)
  t191 = extract<39:32>(v2054)
  t192 = extract<31:24>(v2054)
  t193 = extract<23:16>(v2054)
  t194 = extract<15:8>(v2054)
  t195 = extract<63:56>(v2051)
  t196 = extract<55:48>(v2051)
  t197 = extract<47:40>(v2051)
  t198 = extract<39:32>(v2051)
  t199 = extract<31:24>(v2051)
  t200 = extract<23:16>(v2051)
  t201 = extract<15:8>(v2051)
  t202 = extract<63:56>(v2247)
  t203 = extract<55:48>(v2247)
  t204 = extract<47:40>(v2247)
  t205 = extract<39:32>(v2247)
  t206 = extract<31:24>(v2247)
  t207 = extract<23:16>(v2247)
  t208 = extract<15:8>(v2247)
  t209 = extract<63:56>(v2058)
  t210 = extract<55:48>(v2058)
  t211 = extract<47:40>(v2058)
  t212 = extract<39:32>(v2058)
  t213 = extract<31:24>(v2058)
  t214 = extract<23:16>(v2058)
  t215 = extract<15:8>(v2058)
  t216 = extract<63:56>(v2053)
  t217 = extract<55:48>(v2053)
  t218 = extract<47:40>(v2053)
  t219 = extract<39:32>(v2053)
  t220 = extract<31:24>(v2053)
  t221 = extract<23:16>(v2053)
  t222 = extract<15:8>(v2053)
  t223 = extract<63:56>(v2057)
  t224 = extract<55:48>(v2057)
  t225 = extract<47:40>(v2057)
  t226 = extract<39:32>(v2057)
  t227 = extract<31:24>(v2057)
  t228 = extract<23:16>(v2057)
  t229 = extract<15:8>(v2057)
  t230 = extract<63:56>(v2959)
  t231 = extract<55:48>(v2959)
  t232 = extract<47:40>(v2959)
  t233 = extract<39:32>(v2959)
  t234 = extract<31:24>(v2959)
  t235 = extract<23:16>(v2959)
  t236 = extract<15:8>(v2959)
  t237 = extract<63:56>(v2982)
  t238 = extract<55:48>(v2982)
  t239 = extract<47:40>(v2982)
  t240 = extract<39:32>(v2982)
  t241 = extract<31:24>(v2982)
  t242 = extract<23:16>(v2982)
  t243 = extract<15:8>(v2982)
  t244 = extract<63:56>(v2997)
  t245 = extract<55:48>(v2997)
  t246 = extract<47:40>(v2997)
  t247 = extract<39:32>(v2997)
  t248 = extract<31:24>(v2997)
  t249 = extract<23:16>(v2997)
  t250 = extract<15:8>(v2997)
  t251 = extract<63:56>(v3010)
  t252 = extract<55:48>(v3010)
  t253 = extract<47:40>(v3010)
  t254 = extract<39:32>(v3010)
  t255 = extract<31:24>(v3010)
  t256 = extract<23:16>(v3010)
  t257 = extract<15:8>(v3010)
  t258 = extract<63:56>(v4398)
  t259 = extract<55:48>(v4398)
  t260 = extract<47:40>(v4398)
  t261 = extract<39:32>(v4398)
  t262 = extract<31:24>(v4398)
  t263 = extract<23:16>(v4398)
  t264 = extract<15:8>(v4398)
  t265 = (v4493 - v4500)
  t266 = (extract<31:0>(v4512) & extract<31:0>(v4440))
  t267 = extract<63:56>(v4515)
  t268 = extract<55:48>(v4515)
  t269 = extract<47:40>(v4515)
  t270 = extract<39:32>(v4515)
  t271 = extract<31:24>(v4514)
  t272 = extract<23:16>(v4514)
  t273 = extract<15:8>(v4514)
  t274 = extract<63:56>(v5399)
  t275 = extract<55:48>(v5399)
  t276 = extract<47:40>(v5399)
  t277 = extract<39:32>(v5399)
  t278 = extract<31:24>(v5399)
  t279 = extract<23:16>(v5399)
  t280 = extract<15:8>(v5399)
  t281 = extract<63:56>(v5636)
  t282 = extract<55:48>(v5636)
  t283 = extract<47:40>(v5636)
  t284 = extract<39:32>(v5636)
  t285 = extract<31:24>(v5636)
  t286 = extract<23:16>(v5636)
  t287 = extract<15:8>(v5636)
  t288 = (0x1 | ((v5669 == 0) ? 0x1 : 0x0))
  t289 = zext<?>(v5689)
  t290 = extract<63:56>(v5691)
  t291 = extract<55:48>(v5691)
  t292 = extract<47:40>(v5691)
  t293 = extract<39:32>(v5691)
  t294 = extract<31:24>(v5690)
  t295 = extract<23:16>(v5690)
  t296 = extract<15:8>(v5690)
  t297 = extract<63:56>(v5706)
  t298 = extract<55:48>(v5706)
  t299 = extract<47:40>(v5706)
  t300 = extract<39:32>(v5706)
  t301 = extract<63:56>(v5644)
  t302 = extract<55:48>(v5644)
  t303 = extract<47:40>(v5644)
  t304 = extract<39:32>(v5644)
  t305 = extract<31:24>(v5644)
  t306 = extract<23:16>(v5644)
  t307 = extract<15:8>(v5644)
  t308 = extract<63:56>(v5740)
  t309 = extract<55:48>(v5740)
  t310 = extract<47:40>(v5740)
  t311 = extract<39:32>(v5740)
  t312 = extract<31:24>(v5740)
  t313 = extract<23:16>(v5740)
  t314 = extract<15:8>(v5740)
  t315 = extract<63:56>(v5921)
  t316 = extract<55:48>(v5921)
  t317 = extract<47:40>(v5921)
  t318 = extract<39:32>(v5921)
  t319 = extract<31:24>(v5921)
  t320 = extract<23:16>(v5921)
  t321 = extract<15:8>(v5921)
  t322 = extract<63:56>(v6528)
  t323 = extract<55:48>(v6528)
  t324 = extract<47:40>(v6528)
  t325 = extract<39:32>(v6528)
  t326 = extract<31:24>(v6528)
  t327 = extract<23:16>(v6528)
  t328 = extract<15:8>(v6528)
  t329 = extract<63:56>(v6729)
  t330 = extract<55:48>(v6729)
  t331 = extract<47:40>(v6729)
  t332 = extract<39:32>(v6729)
  t333 = extract<31:24>(v6729)
  t334 = extract<23:16>(v6729)
  t335 = extract<15:8>(v6729)
  t336 = extract<63:56>(v6733)
  t337 = extract<55:48>(v6733)
  t338 = extract<47:40>(v6733)
  t339 = extract<39:32>(v6733)
  t340 = extract<31:24>(v6733)
  t341 = extract<23:16>(v6733)
  t342 = extract<15:8>(v6733)
  t343 = extract<63:56>(v6753)
  t344 = extract<55:48>(v6753)
  t345 = extract<47:40>(v6753)
  t346 = extract<39:32>(v6753)
  t347 = extract<31:24>(v6753)
  t348 = extract<23:16>(v6753)
  t349 = extract<15:8>(v6753)
  t350 = extract<63:56>(v6749)
  t351 = extract<55:48>(v6749)
  t352 = extract<47:40>(v6749)
  t353 = extract<39:32>(v6749)
  t354 = extract<31:24>(v6749)
  t355 = extract<23:16>(v6749)
  t356 = extract<15:8>(v6749)
  t357 = extract<63:56>(v6707)
  t358 = extract<55:48>(v6707)
  t359 = extract<47:40>(v6707)
  t360 = extract<39:32>(v6707)
  t361 = extract<31:24>(v6707)
  t362 = extract<23:16>(v6707)
  t363 = extract<15:8>(v6707)
  t364 = extract<63:56>(v6763)
  t365 = extract<55:48>(v6763)
  t366 = extract<47:40>(v6763)
  t367 = extract<39:32>(v6763)
  t368 = extract<31:24>(v6763)
  t369 = extract<23:16>(v6763)
  t370 = extract<15:8>(v6763)
  t371 = extract<63:56>(v6741)
  t372 = extract<55:48>(v6741)
  t373 = extract<47:40>(v6741)
  t374 = extract<39:32>(v6741)
  t375 = extract<31:24>(v6741)
  t376 = extract<23:16>(v6741)
  t377 = extract<15:8>(v6741)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18004625e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18153cd0f: mov rbp, rsp
    rbp = v2770;

    // 0x18153cd19: mov r9, qword ptr [r12 + 0x170]
    r9 = v2411;

    // 0x18153cd21: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x18153cd30: mov rdx, r14
    rdx = v2796;

    // 0x18153cd33: sub rdx, r9
    rdx = v2798;

    // 0x18153cd5e: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x18153cda2: mov rdi, r9
    rdi = v2792;

    // 0x18153cdaf: mov rsi, r9
    rsi = v2792;

    // 0x18153cdb2: mov r11, r9
    r11 = v2792;

    // 0x18153cdbc: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x18153cdd1: mov rdi, qword ptr [r12 + 0x38]
    rdi = v2050;

    // 0x18153cdda: mov r10, qword ptr [r12 + 0x50]
    r10 = v2234;

    // 0x18153cddf: mov rdi, qword ptr [r12 + 0x78]
    rdi = v2048;

    // 0x18153cdeb: mov rdi, qword ptr [r12 + 0x80]
    rdi = v2049;

    // 0x18153ce09: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x18153ce2f: or rsi, r8
    rsi = v2933;

    // 0x18153ce32: mov rdx, r14
    rdx = v2796;

    // 0x18153ce51: mov rdx, r14
    rdx = v2796;

    // 0x18153ce57: mov r8, rdx
    r8 = v3134;

    // 0x18153ce71: add rsi, r9
    rsi = v3166;

    // 0x18153ce8f: mov r8, rdx
    r8 = v3134;

    // 0x18153cea9: add rsi, r9
    rsi = v3228;

    // 0x18153cec8: mov r8, rdx
    r8 = v3134;

    // 0x18153cee2: add rsi, r9
    rsi = v3298;

    // 0x18153cf1a: mov r8, rdx
    r8 = v3134;

    // 0x18153cf34: add rsi, r9
    rsi = v3379;

    // 0x18153cf6c: mov r8, rdx
    r8 = v3134;

    // 0x18153cf8d: add rsi, r9
    rsi = v3460;

    // 0x18153cfdc: add rsi, r8
    rsi = v3550;

    // 0x18153d020: mov rsi, rax
    rsi = v3036;

    // 0x18153d076: mov r13, rbx
    r13 = v2794;

    // 0x18153d087: mov r10, rdi
    r10 = v3674;

    // 0x18153d08a: xor r10, r9
    r10 = v3737;

    // 0x18153d091: mov rcx, r10
    rcx = v3748;

    // 0x18153d098: mov rsi, r10
    rsi = v3748;

    // 0x18153d0af: mov r11, rcx
    r11 = v3779;

    // 0x18153d0ca: mov r9, rdi
    r9 = v3674;

    // 0x18153d0cd: xor r9, r8
    r9 = v3811;

    // 0x18153d0d4: mov rcx, r9
    rcx = v3822;

    // 0x18153d0db: mov rax, r9
    rax = v3822;

    // 0x18153d0f9: mov r9, rdi
    r9 = v3674;

    // 0x18153d100: xor r9, r8
    r9 = v3869;

    // 0x18153d107: mov rcx, r9
    rcx = v3891;

    // 0x18153d10e: mov r10, r9
    r10 = v3891;

    // 0x18153d147: mov rsi, r11
    rsi = v3787;

    // 0x18153d14f: or r9, rcx
    r9 = v3922;

    // 0x18153d15f: xor rdi, r9
    rdi = v3995;

    // 0x18153d166: mov rcx, rdi
    rcx = v4004;

    // 0x18153d16d: mov r11, rdi
    r11 = v4004;

    // 0x18153d1a2: imul rsi, rax
    rsi = v3971;

    // 0x18153d1a9: sub rdx, r14
    rdx = v4095;

    // 0x18153d1b3: add r15, r14
    r15 = v4119;

    // 0x18153d1ba: add r15, rdx
    r15 = v4127;

    // 0x18153d1ce: mov r14, qword ptr [rbp - 0x70]
    r14 = v2959;

    // 0x18153d1d2: mov rsi, r14
    rsi = v4160;

    // 0x18153d1d5: xor rsi, rdx
    rsi = t1;

    // 0x18153d1d8: imul rsi, rdx
    rsi = t2;

    // 0x18153d1dc: mov rcx, rsi
    rcx = v4171;

    // 0x18153d1df: shr rcx, 0x3c
    rcx = t3;

    // 0x18153d1e3: mov rax, rsi
    rax = v4171;

    // 0x18153d1e6: shr rax, 0x20
    rax = t4;

    // 0x18153d1ea: shr rax, cl
    rax = t5;

    // 0x18153d1ed: xor rax, rsi
    rax = t6;

    // 0x18153d1fa: mov rdi, r14
    rdi = v4160;

    // 0x18153d1fd: xor rdi, rsi
    rdi = t7;

    // 0x18153d200: imul rdi, rsi
    rdi = t8;

    // 0x18153d204: mov rcx, rdi
    rcx = v4218;

    // 0x18153d207: shr rcx, 0x3c
    rcx = t9;

    // 0x18153d20b: mov r8, rdi
    r8 = v4218;

    // 0x18153d20e: shr r8, 0x20
    r8 = t10;

    // 0x18153d212: shr r8, cl
    r8 = t11;

    // 0x18153d215: imul rax, rdx
    rax = t12;

    // 0x18153d219: xor r8, rdi
    r8 = t13;

    // 0x18153d21c: imul r8, rsi
    r8 = t14;

    // 0x18153d220: mov r9, r8
    r9 = v4258;

    // 0x18153d22d: mov rsi, r14
    rsi = v4160;

    // 0x18153d230: xor rsi, rdx
    rsi = t15;

    // 0x18153d233: imul rsi, rdx
    rsi = t16;

    // 0x18153d237: mov rcx, rsi
    rcx = v4275;

    // 0x18153d23a: shr rcx, 0x3c
    rcx = t17;

    // 0x18153d23e: mov r8, rsi
    r8 = v4275;

    // 0x18153d241: shr r8, 0x20
    r8 = t18;

    // 0x18153d245: shr r8, cl
    r8 = t19;

    // 0x18153d248: xor r8, rsi
    r8 = t20;

    // 0x18153d24b: imul r8, rdx
    r8 = t21;

    // 0x18153d24f: xor r8, rax
    r8 = t22;

    // 0x18153d25c: xor rdi, r8
    rdi = t23;

    // 0x18153d269: mov rsi, r14
    rsi = v4160;

    // 0x18153d26c: xor rsi, rdx
    rsi = t24;

    // 0x18153d26f: imul rsi, rdx
    rsi = t25;

    // 0x18153d273: mov rcx, rsi
    rcx = v4342;

    // 0x18153d276: shr rcx, 0x3c
    rcx = t26;

    // 0x18153d27a: mov r8, rsi
    r8 = v4342;

    // 0x18153d27d: shr r8, 0x20
    r8 = t27;

    // 0x18153d281: shr r8, cl
    r8 = t28;

    // 0x18153d284: xor r8, rsi
    r8 = t29;

    // 0x18153d287: imul r8, rdx
    r8 = t30;

    // 0x18153d28b: xor r8, rax
    r8 = t31;

    // 0x18153d298: xor rcx, r8
    rcx = t32;

    // 0x18153d29b: xor r9, rax
    r9 = t33;

    // 0x18153d2ac: add rdx, r9
    rdx = t34;

    // 0x18153d2b1: or rcx, rdi
    rcx = t35;

    // 0x18153d2b4: sete sil
    rsi = t36;

    // 0x18153d2c2: mov r8, r14
    r8 = v4160;

    // 0x18153d2c5: xor r8, rdi
    r8 = t37;

    // 0x18153d2c8: imul r8, rdi
    r8 = t38;

    // 0x18153d2cc: mov rcx, r8
    rcx = v4453;

    // 0x18153d2cf: shr rcx, 0x3c
    rcx = t39;

    // 0x18153d2d3: mov r9, r8
    r9 = v4453;

    // 0x18153d2d6: shr r9, 0x20
    r9 = t40;

    // 0x18153d2da: shr r9, cl
    r9 = t41;

    // 0x18153d2dd: xor r9, r8
    r9 = t42;

    // 0x18153d2e0: imul r9, rdi
    r9 = t43;

    // 0x18153d2e4: xor r9, rax
    r9 = t44;

    // 0x18153d2f9: sete al
    rax = t45;

    // 0x18153d2fc: and eax, esi
    rax = t46;

    // 0x18153d2fe: mov r10, rax
    r10 = v4515;

    // 0x18153d30f: mov r15, qword ptr [rbp - 0x58]
    r15 = v2942;

    // 0x18153d313: mov rax, r15
    rax = v4537;

    // 0x18153d316: xor rax, rdi
    rax = v4535;

    // 0x18153d31d: mov rcx, rax
    rcx = v4548;

    // 0x18153d324: mov rsi, rax
    rsi = v4548;

    // 0x18153d33b: mov r9, r15
    r9 = v4537;

    // 0x18153d33e: xor r9, r8
    r9 = v4584;

    // 0x18153d345: mov rcx, r9
    rcx = v4595;

    // 0x18153d34c: mov rax, r9
    rax = v4595;

    // 0x18153d36e: mov r8, r15
    r8 = v4537;

    // 0x18153d371: xor r8, rdi
    r8 = v4646;

    // 0x18153d378: mov rcx, r8
    rcx = v4657;

    // 0x18153d37f: mov r9, r8
    r9 = v4657;

    // 0x18153d396: mov r11, rcx
    r11 = v4688;

    // 0x18153d3b8: imul rdx, r10
    rdx = t47;

    // 0x18153d3d7: sub rsi, rdx
    rsi = t48;

    // 0x18153d3da: imul rsi, rcx
    rsi = v4774;

    // 0x18153d3de: mov rcx, r11
    rcx = v4695;

    // 0x18153d3f1: mov r8, r15
    r8 = v4537;

    // 0x18153d3f4: xor r8, rdi
    r8 = v4797;

    // 0x18153d3fb: mov rcx, r8
    rcx = v4808;

    // 0x18153d402: mov r9, r8
    r9 = v4808;

    // 0x18153d42f: mov r8, rcx
    r8 = v4889;

    // 0x18153d43c: mov r9, r15
    r9 = v4537;

    // 0x18153d43f: xor r9, rdi
    r9 = v4893;

    // 0x18153d446: mov rcx, r9
    rcx = v4904;

    // 0x18153d44d: mov r12, r9
    r12 = v4904;

    // 0x18153d46f: add rsi, rdx
    rsi = t49;

    // 0x18153d472: mov rax, r12
    rax = v4964;

    // 0x18153d475: sub rax, rsi
    rax = t50;

    // 0x18153d482: add r10, rax
    r10 = t51;

    // 0x18153d489: add r10, rsi
    r10 = v4971;

    // 0x18153d496: mov r11, r14
    r11 = v4160;

    // 0x18153d499: mov rsi, r14
    rsi = v4160;

    // 0x18153d49c: xor rsi, rax
    rsi = t52;

    // 0x18153d49f: imul rsi, rax
    rsi = t53;

    // 0x18153d4a3: mov rcx, rsi
    rcx = v5024;

    // 0x18153d4a6: shr rcx, 0x3c
    rcx = t54;

    // 0x18153d4aa: mov rdx, rsi
    rdx = v5024;

    // 0x18153d4ad: shr rdx, 0x20
    rdx = t55;

    // 0x18153d4b1: shr rdx, cl
    rdx = t56;

    // 0x18153d4be: mov r9, r14
    r9 = v4160;

    // 0x18153d4c1: xor r9, rdi
    r9 = t57;

    // 0x18153d4c4: imul r9, rdi
    r9 = t58;

    // 0x18153d4c8: mov rcx, r9
    rcx = v5064;

    // 0x18153d4cb: shr rcx, 0x3c
    rcx = t59;

    // 0x18153d4cf: mov r14, r9
    r14 = v5064;

    // 0x18153d4d2: shr r14, 0x20
    r14 = t60;

    // 0x18153d4d6: shr r14, cl
    r14 = t61;

    // 0x18153d4d9: xor rdx, rsi
    rdx = t62;

    // 0x18153d4dc: imul rdx, rax
    rdx = t63;

    // 0x18153d4e0: xor r14, r9
    r14 = t64;

    // 0x18153d4e3: imul r14, rdi
    r14 = t65;

    // 0x18153d4e7: xor r14, rdx
    r14 = t66;

    // 0x18153d4f4: xor r15, r14
    r15 = t67;

    // 0x18153d501: mov rsi, r11
    rsi = v5013;

    // 0x18153d504: xor rsi, rax
    rsi = t68;

    // 0x18153d507: imul rsi, rax
    rsi = t69;

    // 0x18153d50b: mov rcx, rsi
    rcx = v5142;

    // 0x18153d50e: shr rcx, 0x3c
    rcx = t70;

    // 0x18153d512: mov rdi, rsi
    rdi = v5142;

    // 0x18153d515: shr rdi, 0x20
    rdi = t71;

    // 0x18153d519: shr rdi, cl
    rdi = t72;

    // 0x18153d51c: xor rdi, rsi
    rdi = t73;

    // 0x18153d51f: imul rdi, rax
    rdi = t74;

    // 0x18153d523: xor rdi, rdx
    rdi = t75;

    // 0x18153d530: xor r13, rdi
    r13 = t76;

    // 0x18153d53d: mov rsi, r11
    rsi = v5013;

    // 0x18153d540: xor rsi, rax
    rsi = t77;

    // 0x18153d543: imul rsi, rax
    rsi = t78;

    // 0x18153d547: mov rcx, rsi
    rcx = v5209;

    // 0x18153d54a: shr rcx, 0x3c
    rcx = t79;

    // 0x18153d54e: mov r14, rsi
    r14 = v5209;

    // 0x18153d551: shr r14, 0x20
    r14 = t80;

    // 0x18153d555: shr r14, cl
    r14 = t81;

    // 0x18153d558: xor r14, rsi
    r14 = t82;

    // 0x18153d55b: imul r14, rax
    r14 = t83;

    // 0x18153d55f: xor r14, rdx
    r14 = t84;

    // 0x18153d56c: xor r9, r14
    r9 = t85;

    // 0x18153d56f: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2839;

    // 0x18153d582: sub rdi, r10
    rdi = t86;

    // 0x18153d593: mov rcx, r13
    rcx = v5191;

    // 0x18153d596: or rcx, r15
    rcx = t87;

    // 0x18153d59b: or rcx, r9
    rcx = t88;

    // 0x18153d59e: sete sil
    rsi = t89;

    // 0x18153d5ac: mov r14, r11
    r14 = v5013;

    // 0x18153d5af: xor r14, r8
    r14 = t90;

    // 0x18153d5b2: imul r14, r8
    r14 = t91;

    // 0x18153d5b6: mov rcx, r14
    rcx = v5339;

    // 0x18153d5b9: shr rcx, 0x3c
    rcx = t92;

    // 0x18153d5bd: mov rax, r14
    rax = v5339;

    // 0x18153d5c0: shr rax, 0x20
    rax = t93;

    // 0x18153d5c4: shr rax, cl
    rax = t94;

    // 0x18153d5c9: mov rsi, rbx
    rsi = v5368;

    // 0x18153d5d0: xor rax, r14
    rax = t95;

    // 0x18153d5d3: imul rax, r8
    rax = t96;

    // 0x18153d5d7: xor rax, rdx
    rax = t97;

    // 0x18153d5e1: sub rax, r10
    rax = t98;

    // 0x18153d5e4: sub rax, rdi
    rax = v5417;

    // 0x18153d5f1: add rdx, rax
    rdx = t99;

    // 0x18153d5fe: mov rbx, qword ptr [rbp - 0x30]
    rbx = v3674;

    // 0x18153d602: xor rbx, r8
    rbx = v5443;

    // 0x18153d609: mov rcx, rbx
    rcx = v5454;

    // 0x18153d610: mov rax, rbx
    rax = v5454;

    // 0x18153d62d: add rcx, r10
    rcx = v5003;

    // 0x18153d630: sub rax, r10
    rax = t100;

    // 0x18153d633: sub rax, rdi
    rax = v5515;

    // 0x18153d636: sub rax, rdx
    rax = v5523;

    // 0x18153d639: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3609;

    // 0x18153d640: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v4065;

    // 0x18153d649: mov r10, qword ptr [rbp - 8]
    r10 = v2794;

    // 0x18153d65a: sub rsi, rcx
    rsi = t101;

    // 0x18153d664: mov rdi, rdx
    rdi = v5569;

    // 0x18153d66b: sub rax, rsi
    rax = v5531;

    // 0x18153d678: add rdx, rax
    rdx = t102;

    // 0x18153d67b: add rcx, qword ptr [rbp - 0x60]
    rcx = t103;

    // 0x18153d67f: add rcx, rsi
    rcx = v5606;

    // 0x18153d68c: add rax, rcx
    rax = t104;

    // 0x18153d693: add rax, rdx
    rax = v5624;

    // 0x18153d696: mov r8, rax
    r8 = v5636;

    // 0x18153d69d: or r9, r13
    r9 = t105;

    // 0x18153d6a0: or r9, r15
    r9 = t106;

    // 0x18153d6a3: setne al
    rax = t107;

    // 0x18153d6ab: or cl, al
    rcx = t108;

    // 0x18153d6ad: movzx eax, cl
    rax = t109;

    // 0x18153d6b4: mov rcx, rbx
    rcx = v5543;

    // 0x18153d6b7: or rcx, rax
    rcx = v5691;

    // 0x18153d6c8: imul rax, rcx
    rax = t110;

    // 0x18153d6d6: add rcx, rax
    rcx = t111;

    // 0x18153d6d9: imul rcx, r11
    rcx = t112;

    // 0x18153d6e7: mov rsi, r10
    rsi = v5550;

    // 0x18153d6ed: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2982;

    // 0x18153d6f1: sub rdx, rax
    rdx = t113;

    // 0x18153d6fe: add r10, rdx
    r10 = t114;

    // 0x18153d701: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4871;

    // 0x18153d724: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v4139;

    // 0x18153d733: mov r15, qword ptr [rbp - 0xc0]
    r15 = v2673;

    // 0x18153d741: setne r8b
    r8 = t115;

    // 0x18153d75c: add rax, qword ptr [rbp - 0x38]
    rax = t116;

    // 0x18153d760: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4515;

    // 0x18153d764: imul rax, rdi
    rax = t117;

    // 0x18153d768: sub r12, rax
    r12 = t118;

    // 0x18153d775: add r9, r12
    r9 = t119;

    // 0x18153d778: mov r11, qword ptr [rbp - 0x98]
    r11 = v4935;

    // 0x18153d783: add r9, rax
    r9 = v5869;

    // 0x18153d790: imul rcx, rdi
    rcx = t120;

    // 0x18153d79e: add rax, rcx
    rax = t121;

    // 0x18153d7a1: imul rax, qword ptr [rbp - 0xb0]
    rax = v5913;

    // 0x18153d7ad: sub rcx, rax
    rcx = t122;

    // 0x18153d7ba: add rdi, rcx
    rdi = t123;

    // 0x18153d7c5: or r8b, sil
    r8 = t115;

    // 0x18153d7c8: and r8b, r13b
    r8 = t124;

    // 0x18153d7d5: sub r11, r9
    r11 = t125;

    // 0x18153d7d8: mov rax, qword ptr [rbp - 0x88]
    rax = v5286;

    // 0x18153d7e3: sub rcx, rdi
    rcx = v5936;

    // 0x18153d7f0: add rsi, rcx
    rsi = t126;

    // 0x18153d801: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5569;

    // 0x18153d805: mov r8, rsi
    r8 = v6041;

    // 0x18153d808: mov rax, qword ptr [rbp - 0x20]
    rax = v5368;

    // 0x18153d80c: or r8, rax
    r8 = v6045;

    // 0x18153d813: or r8, r14
    r8 = v6054;

    // 0x18153d816: or r8, rbx
    r8 = v5543;

    // 0x18153d81d: add rdx, r10
    rdx = v5849;

    // 0x18153d820: mov r12, r15
    r12 = v5821;

    // 0x18153d831: mov r10, qword ptr [rbp - 0xd8]
    r10 = v2997;

    // 0x18153d838: imul rdx, r10
    rdx = t127;

    // 0x18153d83c: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2942;

    // 0x18153d840: sub r10, rdi
    r10 = v6097;

    // 0x18153d84b: sub rdx, r15
    rdx = v6099;

    // 0x18153d852: mov r13, qword ptr [rbp - 0xc8]
    r13 = v3779;

    // 0x18153d859: mov rax, r13
    rax = v6131;

    // 0x18153d85c: sub rax, rdi
    rax = v6133;

    // 0x18153d85f: sub rax, rdx
    rax = v6135;

    // 0x18153d862: sub rax, r14
    rax = v6143;

    // 0x18153d865: add r14, rdx
    r14 = v6127;

    // 0x18153d868: sub r10, r14
    r10 = v6105;

    // 0x18153d86b: add rdx, r15
    rdx = v6117;

    // 0x18153d872: sub r10, rax
    r10 = v6167;

    // 0x18153d875: add rdx, rax
    rdx = v6183;

    // 0x18153d87c: add rdx, r10
    rdx = v6203;

    // 0x18153d884: mov rax, qword ptr [rbp - 0xe0]
    rax = v3010;

    // 0x18153d88b: mov rdx, qword ptr [rbp - 8]
    rdx = v5808;

    // 0x18153d88f: sub rax, rdx
    rax = v6226;

    // 0x18153d896: add rax, rdx
    rax = v6228;

    // 0x18153d8ab: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5706;

    // 0x18153d8af: imul rax, rdi
    rax = t128;

    // 0x18153d8bd: add rdx, rax
    rdx = t129;

    // 0x18153d8de: mov r14, qword ptr [rbp - 0x58]
    r14 = v2942;

    // 0x18153d8e6: mov rsi, qword ptr [rbp - 0x48]
    rsi = v5691;

    // 0x18153d900: add r10, rdx
    r10 = v6300;

    // 0x18153d90b: add r14, r13
    r14 = v6131;

    // 0x18153d90e: add r14, rsi
    r14 = v6334;

    // 0x18153d915: add r14, r10
    r14 = v6318;

    // 0x18153d92a: imul rax, rdi
    rax = t130;

    // 0x18153d938: add rdx, rax
    rdx = t131;

    // 0x18153d94b: mov rax, qword ptr [rbp - 0x90]
    rax = v5399;

    // 0x18153d952: sub rax, r9
    rax = t132;

    // 0x18153d955: sub rax, r11
    rax = v6406;

    // 0x18153d962: add rdi, rax
    rdi = t133;

    // 0x18153d96f: imul rdx, qword ptr [rbp - 0x18]
    rdx = t134;

    // 0x18153d974: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5368;

    // 0x18153d97c: mov rax, qword ptr [rbp - 0xd0]
    rax = v2995;

    // 0x18153d983: add rdx, rax
    rdx = t135;

    // 0x18153d986: sub rax, r9
    rax = t136;

    // 0x18153d989: sub rax, r11
    rax = v6454;

    // 0x18153d98c: sub rax, rdi
    rax = v6462;

    // 0x18153d999: add r8, rax
    r8 = t137;

    // 0x18153d99c: add r9, qword ptr [rbp - 0x60]
    r9 = t138;

    // 0x18153d9a0: add r9, r11
    r9 = v6488;

    // 0x18153d9a3: add r9, rdi
    r9 = v6496;

    // 0x18153d9b0: add rax, r9
    rax = t139;

    // 0x18153d9b3: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5569;

    // 0x18153d9bb: add rax, r8
    rax = v6514;

    // 0x18153d9c6: mov r8, qword ptr [rbp - 0x50]
    r8 = v6017;

    // 0x18153d9ca: sub rcx, r8
    rcx = v5999;

    // 0x18153d9d7: add rax, rcx
    rax = t140;

    // 0x18153d9de: sub rcx, rax
    rcx = v6549;

    // 0x18153d9eb: add rsi, rcx
    rsi = t141;

    // 0x18153d9f2: sub rcx, rsi
    rcx = v6571;

    // 0x18153d9ff: add rdi, rcx
    rdi = t142;

    // 0x18153da06: add rdx, qword ptr [rbp - 0x40]
    rdx = t143;

    // 0x18153da0a: add rdx, qword ptr [rbp - 0x38]
    rdx = v6615;

    // 0x18153da0e: add rdx, r8
    rdx = v6623;

    // 0x18153da11: add rdx, rax
    rdx = v6631;

    // 0x18153da14: add rdx, rsi
    rdx = v6639;

    // 0x18153da17: add rdx, rdi
    rdx = v6647;

    // 0x18153da24: add rax, rdx
    rax = t144;

    // 0x18153da27: add rax, qword ptr [rbp - 0x30]
    rax = t145;

    // 0x18153da32: pop rbp
    rbp = v2057;

    // 0x1803b7805: mov rsp, r12
    rsp = v6082;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v5740;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6074;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6207;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6242;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v6279;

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
    rax = v6354;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v6389;

    // 0x18004c3ba: mov rdi, r8
    rdi = v6713;

    // 0x18004c3bd: mov rbx, rdx
    rbx = v6723;

    // 0x18004c3c0: mov rsi, rcx
    rsi = v6721;

    // 0x18004c3d1: mov r13, rdx
    r13 = v6897;

    // 0x18004c3d8: mov rcx, rdx
    rcx = v6897;

    // 0x18004c3f6: xor r13, rdx
    r13 = v6919;

    // 0x18004c3fd: xor r13, rbx
    r13 = v6937;

    // 0x18004c40b: neg r15
    r15 = 0x0;

    // 0x18004c41d: neg r12
    r12 = 0x0;

    // 0x18004c424: mov r8, rax
    r8 = v6962;

    // 0x18004c427: sub r8, rdx
    r8 = v6980;

    // 0x18004c434: imul r9, r13
    r9 = 0x0;

    // 0x18004c442: xor rcx, r9
    rcx = v6996;

    // 0x18004c451: movabs rbp, 0xe303b2dd435dedd0
    rbp = 0xe303b2dd435dedd0;

    // 0x18004c45b: shl rdi, cl
    rdi = 0x2000000;

    // 0x18004c476: xor rcx, rbx
    rcx = v7036;

    // 0x18004c479: xor rcx, rax
    rcx = v7038;

    // 0x18004c486: imul rax, r13
    rax = 0x0;

    // 0x18004c491: sub r8, rax
    r8 = v7058;

    // 0x18004c494: mov rdx, rdi
    rdx = v7023;

    // 0x18004c497: call r8
    rsp = 0x7fff001fef88;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t146;
    *(uint8_t*)0x7fff001fee4e = t147;
    *(uint8_t*)0x7fff001fee4d = t148;
    *(uint8_t*)0x7fff001fee4c = t149;
    *(uint8_t*)0x7fff001fee4b = t150;
    *(uint8_t*)0x7fff001fee4a = t151;
    *(uint8_t*)0x7fff001fee49 = t152;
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
    *(uint8_t*)0x7fff001fee7f = t153;
    *(uint8_t*)0x7fff001fee7e = t154;
    *(uint8_t*)0x7fff001fee7d = t155;
    *(uint8_t*)0x7fff001fee7c = t156;
    *(uint8_t*)0x7fff001fee7b = t157;
    *(uint8_t*)0x7fff001fee7a = t158;
    *(uint8_t*)0x7fff001fee79 = t159;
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
    *(uint8_t*)0x7fff001fee27 = t160;
    *(uint8_t*)0x7fff001fee26 = t161;
    *(uint8_t*)0x7fff001fee25 = t162;
    *(uint8_t*)0x7fff001fee24 = t163;
    *(uint8_t*)0x7fff001fee23 = t164;
    *(uint8_t*)0x7fff001fee22 = t165;
    *(uint8_t*)0x7fff001fee21 = t166;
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
    *(uint8_t*)0x7fff001feebf = t167;
    *(uint8_t*)0x7fff001feebe = t168;
    *(uint8_t*)0x7fff001feebd = t169;
    *(uint8_t*)0x7fff001feebc = t170;
    *(uint8_t*)0x7fff001feebb = t171;
    *(uint8_t*)0x7fff001feeba = t172;
    *(uint8_t*)0x7fff001feeb9 = t173;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t174;
    *(uint8_t*)0x7fff001feec6 = t175;
    *(uint8_t*)0x7fff001feec5 = t176;
    *(uint8_t*)0x7fff001feec4 = t177;
    *(uint8_t*)0x7fff001feec3 = t178;
    *(uint8_t*)0x7fff001feec2 = t179;
    *(uint8_t*)0x7fff001feec1 = t180;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t181;
    *(uint8_t*)0x7fff001feee6 = t182;
    *(uint8_t*)0x7fff001feee5 = t183;
    *(uint8_t*)0x7fff001feee4 = t184;
    *(uint8_t*)0x7fff001feee3 = t185;
    *(uint8_t*)0x7fff001feee2 = t186;
    *(uint8_t*)0x7fff001feee1 = t187;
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
    *(uint8_t*)0x7fff001feeff = t188;
    *(uint8_t*)0x7fff001feefe = t189;
    *(uint8_t*)0x7fff001feefd = t190;
    *(uint8_t*)0x7fff001feefc = t191;
    *(uint8_t*)0x7fff001feefb = t192;
    *(uint8_t*)0x7fff001feefa = t193;
    *(uint8_t*)0x7fff001feef9 = t194;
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
    *(uint8_t*)0x7fff001fef0f = t195;
    *(uint8_t*)0x7fff001fef0e = t196;
    *(uint8_t*)0x7fff001fef0d = t197;
    *(uint8_t*)0x7fff001fef0c = t198;
    *(uint8_t*)0x7fff001fef0b = t199;
    *(uint8_t*)0x7fff001fef0a = t200;
    *(uint8_t*)0x7fff001fef09 = t201;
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
    *(uint8_t*)0x7fff001fef37 = t202;
    *(uint8_t*)0x7fff001fef36 = t203;
    *(uint8_t*)0x7fff001fef35 = t204;
    *(uint8_t*)0x7fff001fef34 = t205;
    *(uint8_t*)0x7fff001fef33 = t206;
    *(uint8_t*)0x7fff001fef32 = t207;
    *(uint8_t*)0x7fff001fef31 = t208;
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
    *(uint8_t*)0x7fff001fef67 = t209;
    *(uint8_t*)0x7fff001fef66 = t210;
    *(uint8_t*)0x7fff001fef65 = t211;
    *(uint8_t*)0x7fff001fef64 = t212;
    *(uint8_t*)0x7fff001fef63 = t213;
    *(uint8_t*)0x7fff001fef62 = t214;
    *(uint8_t*)0x7fff001fef61 = t215;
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
    *(uint8_t*)0x7fff001fef7f = t216;
    *(uint8_t*)0x7fff001fef7e = t217;
    *(uint8_t*)0x7fff001fef7d = t218;
    *(uint8_t*)0x7fff001fef7c = t219;
    *(uint8_t*)0x7fff001fef7b = t220;
    *(uint8_t*)0x7fff001fef7a = t221;
    *(uint8_t*)0x7fff001fef79 = t222;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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
    *(uint8_t*)0x7fff001fefbf = t223;
    *(uint8_t*)0x7fff001fefbe = t224;
    *(uint8_t*)0x7fff001fefbd = t225;
    *(uint8_t*)0x7fff001fefbc = t226;
    *(uint8_t*)0x7fff001fefbb = t227;
    *(uint8_t*)0x7fff001fefba = t228;
    *(uint8_t*)0x7fff001fefb9 = t229;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803eac2b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18004626f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180046280: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18153cd0e: push rbp
    *(uint8_t*)0x7fff001fee37 = t223;
    *(uint8_t*)0x7fff001fee36 = t224;
    *(uint8_t*)0x7fff001fee35 = t225;
    *(uint8_t*)0x7fff001fee34 = t226;
    *(uint8_t*)0x7fff001fee33 = t227;
    *(uint8_t*)0x7fff001fee32 = t228;
    *(uint8_t*)0x7fff001fee31 = t229;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18153cd40: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xeacd41401df5dfc5;

    // 0x18153cd53: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xeacd41401df5dfc6;

    // 0x18153cd5a: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2839;

    // 0x18153cd62: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0xea;
    *(uint8_t*)0x7fff001fedd6 = 0xe9;
    *(uint8_t*)0x7fff001fedd5 = 0xd9;
    *(uint8_t*)0x7fff001fedd4 = 0xf5;
    *(uint8_t*)0x7fff001fedd3 = 0xc8;
    *(uint8_t*)0x7fff001fedd2 = 0xd9;
    *(uint8_t*)0x7fff001fedd1 = 0x71;
    *(uint64_t*)0x7fff001fedd0 = v2852;

    // 0x18153cd72: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x155b339f2e5fd72;

    // 0x18153cd78: mov dword ptr [rbp - 0x10], eax
    *(uint32_t*)0x7fff001fee20 = 0x1;

    // 0x18153cd85: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x155b339f2e5fd71;

    // 0x18153cdb9: cmp r8, rdi
    *(bytes<0>*)<sym> = v2933;

    // 0x18153cdc1: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t230;
    *(uint8_t*)0x7fff001fedc6 = t231;
    *(uint8_t*)0x7fff001fedc5 = t232;
    *(uint8_t*)0x7fff001fedc4 = t233;
    *(uint8_t*)0x7fff001fedc3 = t234;
    *(uint8_t*)0x7fff001fedc2 = t235;
    *(uint8_t*)0x7fff001fedc1 = t236;
    *(uint64_t*)0x7fff001fedc0 = v2959;

    // 0x18153cdd6: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t237;
    *(uint8_t*)0x7fff001fedf6 = t238;
    *(uint8_t*)0x7fff001fedf5 = t239;
    *(uint8_t*)0x7fff001fedf4 = t240;
    *(uint8_t*)0x7fff001fedf3 = t241;
    *(uint8_t*)0x7fff001fedf2 = t242;
    *(uint8_t*)0x7fff001fedf1 = t243;
    *(uint64_t*)0x7fff001fedf0 = v2982;

    // 0x18153cde4: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t244;
    *(uint8_t*)0x7fff001fed5e = t245;
    *(uint8_t*)0x7fff001fed5d = t246;
    *(uint8_t*)0x7fff001fed5c = t247;
    *(uint8_t*)0x7fff001fed5b = t248;
    *(uint8_t*)0x7fff001fed5a = t249;
    *(uint8_t*)0x7fff001fed59 = t250;
    *(uint64_t*)0x7fff001fed58 = v2997;

    // 0x18153cdf3: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t251;
    *(uint8_t*)0x7fff001fed56 = t252;
    *(uint8_t*)0x7fff001fed55 = t253;
    *(uint8_t*)0x7fff001fed54 = t254;
    *(uint8_t*)0x7fff001fed53 = t255;
    *(uint8_t*)0x7fff001fed52 = t256;
    *(uint8_t*)0x7fff001fed51 = t257;
    *(uint64_t*)0x7fff001fed50 = v3010;

    // 0x18153ce02: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3023;

    // 0x18153ce11: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v2673;

    // 0x18153ce20: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3049;

    // 0x18153ce27: mov qword ptr [rdx + r11], r11
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = v2942;

    // 0x18153ce3c: mov qword ptr [rdx + rsi], r11
    *(uint8_t*)0xf = 0x0;
    *(uint8_t*)0xe = 0x0;
    *(uint8_t*)0xd = 0x0;
    *(uint8_t*)0xc = 0x0;
    *(uint8_t*)0xb = 0x0;
    *(uint8_t*)0xa = 0x0;
    *(uint8_t*)0x9 = 0x0;
    *(uint64_t*)0x8 = v2942;

    // 0x18153ce40: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v2942;

    // 0x18153ce7e: mov qword ptr [r8 + rsi], r11
    *(uint8_t*)0x18031da17 = 0x0;
    *(uint8_t*)0x18031da16 = 0x0;
    *(uint8_t*)0x18031da15 = 0x0;
    *(uint8_t*)0x18031da14 = 0x0;
    *(uint8_t*)0x18031da13 = 0x0;
    *(uint8_t*)0x18031da12 = 0x0;
    *(uint8_t*)0x18031da11 = 0x0;
    *(uint64_t*)0x18031da10 = v2942;

    // 0x18153ceb6: movups xmmword ptr [r8 + rsi], xmm0
    *(uint8_t*)0x18031da2f = 0x0;
    *(uint8_t*)0x18031da2e = 0x0;
    *(uint8_t*)0x18031da2d = 0x0;
    *(uint8_t*)0x18031da2c = 0x0;
    *(uint8_t*)0x18031da2b = 0x0;
    *(uint8_t*)0x18031da2a = 0x0;
    *(uint8_t*)0x18031da29 = 0x0;
    *(uint8_t*)0x18031da28 = 0x0;
    *(uint8_t*)0x18031da27 = 0x0;
    *(uint8_t*)0x18031da26 = 0x0;
    *(uint8_t*)0x18031da25 = 0x0;
    *(uint8_t*)0x18031da24 = 0x0;
    *(uint8_t*)0x18031da23 = 0x0;
    *(uint8_t*)0x18031da22 = 0x0;
    *(uint8_t*)0x18031da21 = 0x0;
    *(uint128_t*)0x18031da20 = 0x0;

    // 0x18153cf09: mov qword ptr [r8 + rsi], r9
    *(uint8_t*)0x18031da37 = 0x0;
    *(uint8_t*)0x18031da36 = 0x0;
    *(uint8_t*)0x18031da35 = 0x0;
    *(uint8_t*)0x18031da34 = 0x0;
    *(uint8_t*)0x18031da33 = 0x0;
    *(uint8_t*)0x18031da32 = 0x0;
    *(uint8_t*)0x18031da31 = 0x0;
    *(uint64_t*)0x18031da30 = v3325;

    // 0x18153cf5b: mov qword ptr [r8 + rsi], r9
    *(uint8_t*)0x18031da3f = 0x0;
    *(uint8_t*)0x18031da3e = 0x0;
    *(uint8_t*)0x18031da3d = 0x0;
    *(uint8_t*)0x18031da3c = 0x0;
    *(uint8_t*)0x18031da3b = 0x0;
    *(uint8_t*)0x18031da3a = 0x0;
    *(uint8_t*)0x18031da39 = 0x0;
    *(uint64_t*)0x18031da38 = v3406;

    // 0x18153cf86: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x7f;
    *(uint8_t*)0x7fff001fed62 = 0xff;
    *(uint8_t*)0x7fff001fed61 = 0xb6;
    *(uint64_t*)0x7fff001fed60 = v2995;

    // 0x18153cfb4: mov qword ptr [r8 + rsi], r9
    *(uint8_t*)0x18031da47 = 0x0;
    *(uint8_t*)0x18031da46 = 0x0;
    *(uint8_t*)0x18031da45 = 0x0;
    *(uint8_t*)0x18031da44 = 0x0;
    *(uint8_t*)0x18031da43 = 0x0;
    *(uint8_t*)0x18031da42 = 0x0;
    *(uint8_t*)0x18031da41 = 0x0;
    *(uint64_t*)0x18031da40 = v3498;

    // 0x18153cff7: mov dword ptr [r8 + rsi], edx
    *(uint8_t*)0x18031da0b = 0x3f;
    *(uint8_t*)0x18031da0a = 0x80;
    *(uint8_t*)0x18031da09 = 0x0;
    *(uint8_t*)0x18031da08 = 0x0;
    *(uint32_t*)0x18031da08 = 0x3f800000;

    // 0x18153d008: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0xbcf9ee03decabfe2;

    // 0x18153d01c: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3036;

    // 0x18153d03a: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3609;

    // 0x18153d079: mov qword ptr [rbp - 8], rbx
    *(uint64_t*)0x7fff001fee28 = v2794;

    // 0x18153d0b2: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x26;
    *(uint8_t*)0x7fff001fed6e = 0x6e;
    *(uint8_t*)0x7fff001fed6d = 0xbe;
    *(uint8_t*)0x7fff001fed6c = 0xef;
    *(uint8_t*)0x7fff001fed6b = 0x5c;
    *(uint8_t*)0x7fff001fed6a = 0xbc;
    *(uint8_t*)0x7fff001fed69 = 0xea;
    *(uint64_t*)0x7fff001fed68 = v3779;

    // 0x18153d0fc: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v3674;

    // 0x18153d12f: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3858;

    // 0x18153d18b: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18153d198: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4065;

    // 0x18153d1bd: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = 0xa;
    *(uint8_t*)0x7fff001fed7e = 0x43;
    *(uint8_t*)0x7fff001fed7d = 0x6f;
    *(uint8_t*)0x7fff001fed7c = 0x31;
    *(uint8_t*)0x7fff001fed7b = 0x16;
    *(uint8_t*)0x7fff001fed7a = 0x63;
    *(uint8_t*)0x7fff001fed79 = 0x86;
    *(uint64_t*)0x7fff001fed78 = v4139;

    // 0x18153d29e: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = t258;
    *(uint8_t*)0x7fff001fedfe = t259;
    *(uint8_t*)0x7fff001fedfd = t260;
    *(uint8_t*)0x7fff001fedfc = t261;
    *(uint8_t*)0x7fff001fedfb = t262;
    *(uint8_t*)0x7fff001fedfa = t263;
    *(uint8_t*)0x7fff001fedf9 = t264;
    *(uint64_t*)0x7fff001fedf8 = v4398;

    // 0x18153d2f1: cmp r9, rax
    *(bytes<0>*)<sym> = t265;

    // 0x18153d2fc: and eax, esi
    *(bytes<0>*)<sym> = t266;

    // 0x18153d301: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t267;
    *(uint8_t*)0x7fff001fee1e = t268;
    *(uint8_t*)0x7fff001fee1d = t269;
    *(uint8_t*)0x7fff001fee1c = t270;
    *(uint8_t*)0x7fff001fee1b = t271;
    *(uint8_t*)0x7fff001fee1a = t272;
    *(uint8_t*)0x7fff001fee19 = t273;
    *(uint64_t*)0x7fff001fee18 = v4515;

    // 0x18153d399: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0xf2;
    *(uint8_t*)0x7fff001fedb6 = 0xfd;
    *(uint8_t*)0x7fff001fedb5 = 0xb7;
    *(uint8_t*)0x7fff001fedb4 = 0xa6;
    *(uint8_t*)0x7fff001fedb3 = 0xc8;
    *(uint8_t*)0x7fff001fedb2 = 0xae;
    *(uint8_t*)0x7fff001fedb1 = 0x8f;
    *(uint64_t*)0x7fff001fedb0 = v4688;

    // 0x18153d3b4: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0xb4;
    *(uint8_t*)0x7fff001fedbe = 0xd1;
    *(uint8_t*)0x7fff001fedbd = 0xcf;
    *(uint8_t*)0x7fff001fedbc = 0xdd;
    *(uint8_t*)0x7fff001fedbb = 0x49;
    *(uint8_t*)0x7fff001fedba = 0xb1;
    *(uint8_t*)0x7fff001fedb9 = 0x43;
    *(uint64_t*)0x7fff001fedb8 = v4728;

    // 0x18153d3c6: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4754;

    // 0x18153d428: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0xf2;
    *(uint8_t*)0x7fff001fedce = 0xc0;
    *(uint8_t*)0x7fff001fedcd = 0x5b;
    *(uint8_t*)0x7fff001fedcc = 0x26;
    *(uint8_t*)0x7fff001fedcb = 0x29;
    *(uint8_t*)0x7fff001fedca = 0xc9;
    *(uint8_t*)0x7fff001fedc9 = 0xc4;
    *(uint64_t*)0x7fff001fedc8 = v4871;

    // 0x18153d45e: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4935;

    // 0x18153d588: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5286;

    // 0x18153d5cc: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5368;

    // 0x18153d5da: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t274;
    *(uint8_t*)0x7fff001feda6 = t275;
    *(uint8_t*)0x7fff001feda5 = t276;
    *(uint8_t*)0x7fff001feda4 = t277;
    *(uint8_t*)0x7fff001feda3 = t278;
    *(uint8_t*)0x7fff001feda2 = t279;
    *(uint8_t*)0x7fff001feda1 = t280;
    *(uint64_t*)0x7fff001feda0 = v5399;

    // 0x18153d667: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5569;

    // 0x18153d699: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t281;
    *(uint8_t*)0x7fff001fee06 = t282;
    *(uint8_t*)0x7fff001fee05 = t283;
    *(uint8_t*)0x7fff001fee04 = t284;
    *(uint8_t*)0x7fff001fee03 = t285;
    *(uint8_t*)0x7fff001fee02 = t286;
    *(uint8_t*)0x7fff001fee01 = t287;
    *(uint64_t*)0x7fff001fee00 = v5636;

    // 0x18153d6ad: movzx eax, cl
    *(bytes<0>*)<sym> = t288;
    *(bytes<0>*)<sym> = t289;

    // 0x18153d6b0: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t290;
    *(uint8_t*)0x7fff001fedee = t291;
    *(uint8_t*)0x7fff001feded = t292;
    *(uint8_t*)0x7fff001fedec = t293;
    *(uint8_t*)0x7fff001fedeb = t294;
    *(uint8_t*)0x7fff001fedea = t295;
    *(uint8_t*)0x7fff001fede9 = t296;
    *(uint64_t*)0x7fff001fede8 = v5691;

    // 0x18153d6ba: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t297;
    *(uint8_t*)0x7fff001fee0e = t298;
    *(uint8_t*)0x7fff001fee0d = t299;
    *(uint8_t*)0x7fff001fee0c = t300;
    *(uint8_t*)0x7fff001fee0b = t294;
    *(uint8_t*)0x7fff001fee0a = t295;
    *(uint8_t*)0x7fff001fee09 = t296;
    *(uint64_t*)0x7fff001fee08 = v5706;

    // 0x18153d72f: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5808;

    // 0x18153d73a: mov qword ptr [r15], r8
    *(uint8_t*)0x7fff001fee47 = t301;
    *(uint8_t*)0x7fff001fee46 = t302;
    *(uint8_t*)0x7fff001fee45 = t303;
    *(uint8_t*)0x7fff001fee44 = t304;
    *(uint8_t*)0x7fff001fee43 = t305;
    *(uint8_t*)0x7fff001fee42 = t306;
    *(uint8_t*)0x7fff001fee41 = t307;
    *(uint64_t*)0x7fff001fee40 = v5644;

    // 0x18153d73d: mov qword ptr [r15 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t308;
    *(uint8_t*)0x7fff001fee4e = t309;
    *(uint8_t*)0x7fff001fee4d = t310;
    *(uint8_t*)0x7fff001fee4c = t311;
    *(uint8_t*)0x7fff001fee4b = t312;
    *(uint8_t*)0x7fff001fee4a = t313;
    *(uint8_t*)0x7fff001fee49 = t314;
    *(uint64_t*)0x7fff001fee48 = v5740;

    // 0x18153d7a9: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t315;
    *(uint8_t*)0x7fff001fedf6 = t316;
    *(uint8_t*)0x7fff001fedf5 = t317;
    *(uint8_t*)0x7fff001fedf4 = t318;
    *(uint8_t*)0x7fff001fedf3 = t319;
    *(uint8_t*)0x7fff001fedf2 = t320;
    *(uint8_t*)0x7fff001fedf1 = t321;
    *(uint64_t*)0x7fff001fedf0 = v5921;

    // 0x18153d7c1: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5954;

    // 0x18153d7f7: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6017;

    // 0x18153d823: mov qword ptr [r15 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v6074;

    // 0x18153d87f: mov qword ptr [r12 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v6207;

    // 0x18153d899: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v6242;

    // 0x18153d8c8: mov qword ptr [r12 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v6279;

    // 0x18153d918: mov qword ptr [r12 + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6354;

    // 0x18153d943: mov qword ptr [r12 + 0x190], rdx
    *(uint64_t*)0x7fff001fefd0 = v6389;

    // 0x18153d9be: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t322;
    *(uint8_t*)0x7fff001fefde = t323;
    *(uint8_t*)0x7fff001fefdd = t324;
    *(uint8_t*)0x7fff001fefdc = t325;
    *(uint8_t*)0x7fff001fefdb = t326;
    *(uint8_t*)0x7fff001fefda = t327;
    *(uint8_t*)0x7fff001fefd9 = t328;
    *(uint64_t*)0x7fff001fefd8 = v6528;

    // 0x1803b7808: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x78;
    *(uint64_t*)0x7fff001fee38 = 0x1803b780d;

    // 0x1803b7815: call 0x18004c3aa
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x78;
    *(uint64_t*)0x7fff001feff8 = 0x1803b781a;

    // 0x18004c3aa: push r15
    *(uint8_t*)0x7fff001feff7 = t329;
    *(uint8_t*)0x7fff001feff6 = t330;
    *(uint8_t*)0x7fff001feff5 = t331;
    *(uint8_t*)0x7fff001feff4 = t332;
    *(uint8_t*)0x7fff001feff3 = t333;
    *(uint8_t*)0x7fff001feff2 = t334;
    *(uint8_t*)0x7fff001feff1 = t335;
    *(uint64_t*)0x7fff001feff0 = v6729;

    // 0x18004c3ac: push r14
    *(uint8_t*)0x7fff001fefef = t336;
    *(uint8_t*)0x7fff001fefee = t337;
    *(uint8_t*)0x7fff001fefed = t338;
    *(uint8_t*)0x7fff001fefec = t339;
    *(uint8_t*)0x7fff001fefeb = t340;
    *(uint8_t*)0x7fff001fefea = t341;
    *(uint8_t*)0x7fff001fefe9 = t342;
    *(uint64_t*)0x7fff001fefe8 = v6733;

    // 0x18004c3ae: push r13
    *(uint8_t*)0x7fff001fefe7 = t343;
    *(uint8_t*)0x7fff001fefe6 = t344;
    *(uint8_t*)0x7fff001fefe5 = t345;
    *(uint8_t*)0x7fff001fefe4 = t346;
    *(uint8_t*)0x7fff001fefe3 = t347;
    *(uint8_t*)0x7fff001fefe2 = t348;
    *(uint8_t*)0x7fff001fefe1 = t349;
    *(uint64_t*)0x7fff001fefe0 = v6753;

    // 0x18004c3b0: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v6743;

    // 0x18004c3b2: push rsi
    *(uint8_t*)0x7fff001fefd7 = t350;
    *(uint8_t*)0x7fff001fefd6 = t351;
    *(uint8_t*)0x7fff001fefd5 = t352;
    *(uint8_t*)0x7fff001fefd4 = t353;
    *(uint8_t*)0x7fff001fefd3 = t354;
    *(uint8_t*)0x7fff001fefd2 = t355;
    *(uint8_t*)0x7fff001fefd1 = t356;
    *(uint64_t*)0x7fff001fefd0 = v6749;

    // 0x18004c3b3: push rdi
    *(uint8_t*)0x7fff001fefcf = t357;
    *(uint8_t*)0x7fff001fefce = t358;
    *(uint8_t*)0x7fff001fefcd = t359;
    *(uint8_t*)0x7fff001fefcc = t360;
    *(uint8_t*)0x7fff001fefcb = t361;
    *(uint8_t*)0x7fff001fefca = t362;
    *(uint8_t*)0x7fff001fefc9 = t363;
    *(uint64_t*)0x7fff001fefc8 = v6707;

    // 0x18004c3b4: push rbp
    *(uint8_t*)0x7fff001fefc7 = t364;
    *(uint8_t*)0x7fff001fefc6 = t365;
    *(uint8_t*)0x7fff001fefc5 = t366;
    *(uint8_t*)0x7fff001fefc4 = t367;
    *(uint8_t*)0x7fff001fefc3 = t368;
    *(uint8_t*)0x7fff001fefc2 = t369;
    *(uint8_t*)0x7fff001fefc1 = t370;
    *(uint64_t*)0x7fff001fefc0 = v6763;

    // 0x18004c3b5: push rbx
    *(uint8_t*)0x7fff001fefbf = t371;
    *(uint8_t*)0x7fff001fefbe = t372;
    *(uint8_t*)0x7fff001fefbd = t373;
    *(uint8_t*)0x7fff001fefbc = t374;
    *(uint8_t*)0x7fff001fefbb = t375;
    *(uint8_t*)0x7fff001fefba = t376;
    *(uint8_t*)0x7fff001fefb9 = t377;
    *(uint64_t*)0x7fff001fefb8 = v6741;

    // 0x18004c448: cmp r8, rdi
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x18004c497: call r8
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x80;
    *(uint8_t*)0x7fff001fef8a = 0x4;
    *(uint8_t*)0x7fff001fef89 = 0xc4;
    *(uint64_t*)0x7fff001fef88 = 0x18004c49a;
```
