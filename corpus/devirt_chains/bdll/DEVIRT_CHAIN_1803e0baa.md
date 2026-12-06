# Devirtualized pseudocode — chain bdll_1803e0baa

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e0baa` |
| seed | `0x3c378e4e12ccad0a` |
| insns_emulated | `3633` |
| expected_insns | `964` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x145e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 900 |
| raw mem_writes | 6491 |
| stmts after lifting | 2259 |
| constant-only writes before fold | 1330 |
| constant-only writes after fold  | 1330 |
| byte-stores coalesced | 203 |
| stmts killed by DCE | 588 |
| CSE duplicate RHS avoided | 24 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.47 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0xffffffff
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1460
```

## CSE common sub-expressions

```
    t1 = (v2908 - v2872)
    t2 = (v3984 - v3886)
    t3 = (v4067 ^ v4065)
    t4 = (v4071 * v4065)
    t5 = (v4082 >> 0x3c)
    t6 = (v4091 >> 0x20)
    t7 = (v4093 >> (zext<64>(extract<7:0>(v4084)) & 0x3f))
    t8 = (v4109 ^ v4107)
    t9 = (v4111 * v4107)
   t10 = (v4122 >> 0x3c)
   t11 = (v4131 >> 0x20)
   t12 = (v4133 >> (zext<64>(extract<7:0>(v4124)) & 0x3f))
   t13 = (v4100 ^ v4078)
   t14 = (v4147 * v4065)
   t15 = (v4140 ^ v4118)
   t16 = (v4158 * v4107)
   t17 = (v4165 ^ v4154)
   t18 = (v4199 + v4190)
   t19 = (v4069 ^ v4215)
   t20 = (v4219 * v4215)
   t21 = (v4230 >> 0x3c)
   t22 = (v4239 >> 0x20)
   t23 = (v4241 >> (zext<64>(extract<7:0>(v4232)) & 0x3f))
   t24 = (v4248 ^ v4226)
   t25 = (v4255 * v4215)
   t26 = (v4262 ^ v4154)
   t27 = concat(0x0, ((v4343 == 1) ? 0x1 : 0x0))
   t28 = (v4375 ^ v4373)
   t29 = (v4379 * v4373)
   t30 = (v4390 >> 0x3c)
   t31 = (v4399 >> 0x20)
   t32 = (v4401 >> (zext<64>(extract<7:0>(v4392)) & 0x3f))
   t33 = (v4408 ^ v4386)
   t34 = (v4430 * v4373)
   t35 = (v4437 ^ v4154)
   t36 = concat(0x7fff001ff0, ((v4456 == 1) ? 0x1 : 0x0))
   t37 = (v4466 ^ v4464)
   t38 = (v4468 * v4464)
   t39 = (v4479 >> 0x3c)
   t40 = (v4488 >> 0x20)
   t41 = (v4490 >> (zext<64>(extract<7:0>(v4481)) & 0x3f))
   t42 = (v4497 ^ v4475)
   t43 = (v4504 * v4464)
   t44 = (v4511 ^ v4154)
   t45 = zext<?>(v4522)
   t46 = concat(extract<63:8>(v4523), (((v4456 == 1) ? 0x1 : 0x0) & ((v4343 == 1) ? 0x1 : 0x0)))
   t47 = concat(0x0, ((v4547 == 1) ? 0x1 : 0x0))
   t48 = zext<?>(v4551)
   t49 = (v4565 ^ v4561)
   t50 = (v4567 * v4561)
   t51 = (v4578 >> 0x3c)
   t52 = (v4587 >> 0x20)
   t53 = (v4589 >> (zext<64>(extract<7:0>(v4580)) & 0x3f))
   t54 = (v4605 ^ v4603)
   t55 = (v4607 * v4603)
   t56 = (v4618 >> 0x3c)
   t57 = (v4627 >> 0x20)
   t58 = (v4629 >> (zext<64>(extract<7:0>(v4620)) & 0x3f))
   t59 = (v4596 ^ v4574)
   t60 = (v4643 * v4561)
   t61 = (v4636 ^ v4614)
   t62 = (v4654 * v4603)
   t63 = (v4661 ^ v4650)
   t64 = (v4672 ^ v4665)
   t65 = (v4683 ^ v4681)
   t66 = (v4685 * v4681)
   t67 = (v4696 >> 0x3c)
   t68 = (v4705 >> 0x20)
   t69 = (v4707 >> (zext<64>(extract<7:0>(v4698)) & 0x3f))
   t70 = (v4714 ^ v4692)
   t71 = (v4721 * v4681)
   t72 = (v4728 ^ v4650)
   t73 = (v4739 ^ v4732)
   t74 = zext<?>(v4749)
   t75 = zext<?>(v4752)
   t76 = (v4207 * v4753)
   t77 = -(v4771)
   t78 = (v4816 + v4808)
   t79 = (v4741 | v4674)
   t80 = concat(0x0, ((v4835 == 1) ? 0x1 : 0x0))
   t81 = (v4841 ^ v4839)
   t82 = (v4843 * v4839)
   t83 = (v4854 >> 0x3c)
   t84 = (v4863 >> 0x20)
   t85 = (v4865 >> (zext<64>(extract<7:0>(v4856)) & 0x3f))
   t86 = (v4872 ^ v4850)
   t87 = (v4879 * v4839)
   t88 = (v4886 ^ v4650)
   t89 = concat(0x0, ((v4919 == 1) ? 0x1 : 0x0))
   t90 = (v4931 ^ v4929)
   t91 = (v4933 * v4929)
   t92 = (v4944 >> 0x3c)
   t93 = (v4953 >> 0x20)
   t94 = (v4955 >> (zext<64>(extract<7:0>(v4946)) & 0x3f))
   t95 = (v4962 ^ v4940)
   t96 = (v4969 * v4929)
   t97 = (v4976 ^ v4650)
   t98 = (v5030 + v4980)
   t99 = (v5032 + v5022)
  t100 = (v5068 + v5060)
  t101 = (v5648 + v5638)
  t102 = (v5638 + v5940)
  t103 = (v5974 + v5966)
  t104 = (v5986 + v4771)
  t105 = (v6026 + v6018)
  t106 = (v6081 - v6074)
  t107 = (v6091 + v6083)
  t108 = (v6093 * v6169)
  t109 = (v6103 + v6176)
  t110 = (v6233 * v6226)
  t111 = (v6250 - v6237)
  t112 = (v6268 + v6260)
  t113 = (v6235 - v6237)
  t114 = (v6310 - v6317)
  t115 = (v6327 + v6319)
  t116 = (v6350 - v6317)
  t117 = (v6413 - v6406)
  t118 = (v6423 + v6415)
  t119 = (v6226 * v6425)
  t120 = (v6454 - v6433)
  t121 = (v6470 + v6462)
  t122 = (v6425 - v6433)
  t123 = (v6433 + v6406)
  t124 = (v6520 + v6512)
  t125 = (v6560 - v6558)
  t126 = (v6562 - v6551)
  t127 = (v6580 + v6578)
  t128 = (v6582 * v6169)
  t129 = (v6600 + v6608)
  t130 = (v6698 - v6691)
  t131 = (v6708 + v6700)
  t132 = (v6760 + v6754)
  t133 = -(v6981)
  t134 = (v6983 * v6169)
  t135 = (v6991 + v6981)
  t136 = (v7014 - v2870)
  t137 = (v7016 - v3935)
  t138 = (v7034 + v7032)
  t139 = (v7036 * v6169)
  t140 = (v7044 + v3963)
  t141 = zext<?>(v7114)
  t142 = concat(extract<63:8>(v7115), (((v4547 == 1) ? 0x1 : 0x0) & ((v4456 == 1) ? 0x1 : 0x0)))
  t143 = zext<?>(v7125)
  t144 = zext<?>(v7130)
  t145 = (v7328 + v4980)
  t146 = (v7495 * v4753)
  t147 = -(v7503)
  t148 = (v7515 + v7507)
  t149 = (v7537 + v7529)
  t150 = (v7559 + v7551)
  t151 = (v7581 + v7573)
  t152 = (v7605 + v7603)
  t153 = (v7619 + v7503)
  t154 = (v7675 + v7667)
  t155 = (v7677 + v6049)
  t156 = extract<63:56>(v2059)
  t157 = extract<55:48>(v2059)
  t158 = extract<47:40>(v2059)
  t159 = extract<39:32>(v2059)
  t160 = extract<31:24>(v2059)
  t161 = extract<23:16>(v2059)
  t162 = extract<15:8>(v2059)
  t163 = extract<63:56>(v2050)
  t164 = extract<55:48>(v2050)
  t165 = extract<47:40>(v2050)
  t166 = extract<39:32>(v2050)
  t167 = extract<31:24>(v2050)
  t168 = extract<23:16>(v2050)
  t169 = extract<15:8>(v2050)
  t170 = extract<63:56>(v2056)
  t171 = extract<55:48>(v2056)
  t172 = extract<47:40>(v2056)
  t173 = extract<39:32>(v2056)
  t174 = extract<31:24>(v2056)
  t175 = extract<23:16>(v2056)
  t176 = extract<15:8>(v2056)
  t177 = extract<63:56>(v2048)
  t178 = extract<55:48>(v2048)
  t179 = extract<47:40>(v2048)
  t180 = extract<39:32>(v2048)
  t181 = extract<31:24>(v2048)
  t182 = extract<23:16>(v2048)
  t183 = extract<15:8>(v2048)
  t184 = extract<63:56>(v2049)
  t185 = extract<55:48>(v2049)
  t186 = extract<47:40>(v2049)
  t187 = extract<39:32>(v2049)
  t188 = extract<31:24>(v2049)
  t189 = extract<23:16>(v2049)
  t190 = extract<15:8>(v2049)
  t191 = extract<63:56>(v2055)
  t192 = extract<55:48>(v2055)
  t193 = extract<47:40>(v2055)
  t194 = extract<39:32>(v2055)
  t195 = extract<31:24>(v2055)
  t196 = extract<23:16>(v2055)
  t197 = extract<15:8>(v2055)
  t198 = extract<63:56>(v2054)
  t199 = extract<55:48>(v2054)
  t200 = extract<47:40>(v2054)
  t201 = extract<39:32>(v2054)
  t202 = extract<31:24>(v2054)
  t203 = extract<23:16>(v2054)
  t204 = extract<15:8>(v2054)
  t205 = extract<63:56>(v2051)
  t206 = extract<55:48>(v2051)
  t207 = extract<47:40>(v2051)
  t208 = extract<39:32>(v2051)
  t209 = extract<31:24>(v2051)
  t210 = extract<23:16>(v2051)
  t211 = extract<15:8>(v2051)
  t212 = extract<63:56>(v2247)
  t213 = extract<55:48>(v2247)
  t214 = extract<47:40>(v2247)
  t215 = extract<39:32>(v2247)
  t216 = extract<31:24>(v2247)
  t217 = extract<23:16>(v2247)
  t218 = extract<15:8>(v2247)
  t219 = extract<63:56>(v2058)
  t220 = extract<55:48>(v2058)
  t221 = extract<47:40>(v2058)
  t222 = extract<39:32>(v2058)
  t223 = extract<31:24>(v2058)
  t224 = extract<23:16>(v2058)
  t225 = extract<15:8>(v2058)
  t226 = extract<63:56>(v2053)
  t227 = extract<55:48>(v2053)
  t228 = extract<47:40>(v2053)
  t229 = extract<39:32>(v2053)
  t230 = extract<31:24>(v2053)
  t231 = extract<23:16>(v2053)
  t232 = extract<15:8>(v2053)
  t233 = extract<63:56>(v2057)
  t234 = extract<55:48>(v2057)
  t235 = extract<47:40>(v2057)
  t236 = extract<39:32>(v2057)
  t237 = extract<31:24>(v2057)
  t238 = extract<23:16>(v2057)
  t239 = extract<15:8>(v2057)
  t240 = extract<63:56>(v2805)
  t241 = extract<55:48>(v2805)
  t242 = extract<47:40>(v2805)
  t243 = extract<39:32>(v2805)
  t244 = extract<31:24>(v2805)
  t245 = extract<23:16>(v2805)
  t246 = extract<15:8>(v2805)
  t247 = extract<63:56>(v2831)
  t248 = extract<55:48>(v2831)
  t249 = extract<47:40>(v2831)
  t250 = extract<39:32>(v2831)
  t251 = extract<31:24>(v2831)
  t252 = extract<23:16>(v2831)
  t253 = extract<15:8>(v2831)
  t254 = extract<63:56>(v2844)
  t255 = extract<55:48>(v2844)
  t256 = extract<47:40>(v2844)
  t257 = extract<39:32>(v2844)
  t258 = extract<31:24>(v2844)
  t259 = extract<23:16>(v2844)
  t260 = extract<15:8>(v2844)
  t261 = extract<63:56>(v2857)
  t262 = extract<55:48>(v2857)
  t263 = extract<47:40>(v2857)
  t264 = extract<39:32>(v2857)
  t265 = extract<31:24>(v2857)
  t266 = extract<23:16>(v2857)
  t267 = extract<15:8>(v2857)
  t268 = extract<63:56>(v2872)
  t269 = extract<55:48>(v2872)
  t270 = extract<47:40>(v2872)
  t271 = extract<39:32>(v2872)
  t272 = extract<31:24>(v2872)
  t273 = extract<23:16>(v2872)
  t274 = extract<15:8>(v2872)
  t275 = extract<63:56>(v2924)
  t276 = extract<55:48>(v2924)
  t277 = extract<47:40>(v2924)
  t278 = extract<39:32>(v2924)
  t279 = extract<31:24>(v2924)
  t280 = extract<23:16>(v2924)
  t281 = extract<15:8>(v2924)
  t282 = extract<63:56>(v2980)
  t283 = extract<55:48>(v2980)
  t284 = extract<47:40>(v2980)
  t285 = extract<39:32>(v2980)
  t286 = extract<31:24>(v2980)
  t287 = extract<23:16>(v2980)
  t288 = extract<15:8>(v2980)
  t289 = extract<63:56>(v2939)
  t290 = extract<55:48>(v2939)
  t291 = extract<47:40>(v2939)
  t292 = extract<39:32>(v2939)
  t293 = extract<31:24>(v2939)
  t294 = extract<23:16>(v2939)
  t295 = extract<15:8>(v2939)
  t296 = extract<63:56>(v3986)
  t297 = extract<55:48>(v3986)
  t298 = extract<47:40>(v3986)
  t299 = extract<39:32>(v3986)
  t300 = extract<31:24>(v3986)
  t301 = extract<23:16>(v3986)
  t302 = extract<15:8>(v3986)
  t303 = (v4321 - v4328)
  t304 = extract<63:56>(v4345)
  t305 = extract<55:48>(v4345)
  t306 = extract<47:40>(v4345)
  t307 = extract<39:32>(v4345)
  t308 = extract<31:24>(v4345)
  t309 = extract<23:16>(v4345)
  t310 = extract<15:8>(v4345)
  t311 = (v4441 - v4448)
  t312 = ((v4456 == 1) ? 0x1 : 0x0)
  t313 = extract<31:0>(v4458)
  t314 = (v4515 - v4532)
  t315 = extract<31:0>(v4549)
  t316 = ((v4547 == 1) ? 0x1 : 0x0)
  t317 = (((v4456 == 1) ? 0x1 : 0x0) & ((v4343 == 1) ? 0x1 : 0x0))
  t318 = zext<?>(v4748)
  t319 = (v4749 & v4551)
  t320 = extract<63:56>(v4753)
  t321 = extract<55:48>(v4753)
  t322 = extract<47:40>(v4753)
  t323 = extract<39:32>(v4753)
  t324 = extract<31:24>(v4752)
  t325 = extract<23:16>(v4752)
  t326 = extract<15:8>(v4752)
  t327 = extract<63:56>(v4771)
  t328 = extract<55:48>(v4771)
  t329 = extract<47:40>(v4771)
  t330 = extract<39:32>(v4771)
  t331 = extract<31:24>(v4771)
  t332 = extract<23:16>(v4771)
  t333 = extract<15:8>(v4771)
  t334 = (v4897 - v4904)
  t335 = extract<63:56>(v4980)
  t336 = extract<55:48>(v4980)
  t337 = extract<47:40>(v4980)
  t338 = extract<39:32>(v4980)
  t339 = extract<31:24>(v4980)
  t340 = extract<23:16>(v4980)
  t341 = extract<15:8>(v4980)
  t342 = extract<63:56>(v6049)
  t343 = extract<55:48>(v6049)
  t344 = extract<47:40>(v6049)
  t345 = extract<39:32>(v6049)
  t346 = extract<31:24>(v6049)
  t347 = extract<23:16>(v6049)
  t348 = extract<15:8>(v6049)
  t349 = extract<63:56>(v6057)
  t350 = extract<55:48>(v6057)
  t351 = extract<47:40>(v6057)
  t352 = extract<39:32>(v6057)
  t353 = extract<31:24>(v6057)
  t354 = extract<23:16>(v6057)
  t355 = extract<15:8>(v6057)
  t356 = extract<63:56>(v6180)
  t357 = extract<55:48>(v6180)
  t358 = extract<47:40>(v6180)
  t359 = extract<39:32>(v6180)
  t360 = extract<31:24>(v6180)
  t361 = extract<23:16>(v6180)
  t362 = extract<15:8>(v6180)
  t363 = extract<63:56>(v6383)
  t364 = extract<55:48>(v6383)
  t365 = extract<47:40>(v6383)
  t366 = extract<39:32>(v6383)
  t367 = extract<31:24>(v6383)
  t368 = extract<23:16>(v6383)
  t369 = extract<15:8>(v6383)
  t370 = extract<63:56>(v6530)
  t371 = extract<55:48>(v6530)
  t372 = extract<47:40>(v6530)
  t373 = extract<39:32>(v6530)
  t374 = extract<31:24>(v6530)
  t375 = extract<23:16>(v6530)
  t376 = extract<15:8>(v6530)
  t377 = extract<63:56>(v6612)
  t378 = extract<55:48>(v6612)
  t379 = extract<47:40>(v6612)
  t380 = extract<39:32>(v6612)
  t381 = extract<31:24>(v6612)
  t382 = extract<23:16>(v6612)
  t383 = extract<15:8>(v6612)
  t384 = extract<63:56>(v6670)
  t385 = extract<55:48>(v6670)
  t386 = extract<47:40>(v6670)
  t387 = extract<39:32>(v6670)
  t388 = extract<31:24>(v6670)
  t389 = extract<23:16>(v6670)
  t390 = extract<15:8>(v6670)
  t391 = extract<63:56>(v6768)
  t392 = extract<55:48>(v6768)
  t393 = extract<47:40>(v6768)
  t394 = extract<39:32>(v6768)
  t395 = extract<31:24>(v6768)
  t396 = extract<23:16>(v6768)
  t397 = extract<15:8>(v6768)
  t398 = extract<63:56>(v6995)
  t399 = extract<55:48>(v6995)
  t400 = extract<47:40>(v6995)
  t401 = extract<39:32>(v6995)
  t402 = extract<31:24>(v6995)
  t403 = extract<23:16>(v6995)
  t404 = extract<15:8>(v6995)
  t405 = extract<63:56>(v7048)
  t406 = extract<55:48>(v7048)
  t407 = extract<47:40>(v7048)
  t408 = extract<39:32>(v7048)
  t409 = extract<31:24>(v7048)
  t410 = extract<23:16>(v7048)
  t411 = extract<15:8>(v7048)
  t412 = (((v4547 == 1) ? 0x1 : 0x0) & ((v4456 == 1) ? 0x1 : 0x0))
  t413 = zext<?>(v7124)
  t414 = (extract<31:0>(v7128) & v7125)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18176f2c6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1808ff24a: mov rbp, rsp
    rbp = v2770;

    // 0x1808ff254: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1808ff25f: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1808ff26b: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1808ff277: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x1808ff283: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x1808ff292: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x1808ff2a1: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2398;

    // 0x1808ff2a9: mov r8, qword ptr [r12 + 0x138]
    r8 = v2053;

    // 0x1808ff2b5: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x1808ff2d8: mov rax, rcx
    rax = v2906;

    // 0x1808ff2db: mov r10, rcx
    r10 = v2906;

    // 0x1808ff2de: sub rax, r8
    rax = t1;

    // 0x1808ff2e5: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x1808ff2fc: mov r9, qword ptr [r12 + 0x120]
    r9 = v2058;

    // 0x1808ff322: mov r11, qword ptr [r12 + 0x170]
    r11 = v2411;

    // 0x1808ff331: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x1808ff382: mov rax, r10
    rax = v2910;

    // 0x1808ff388: mov rdi, rax
    rdi = v3065;

    // 0x1808ff3a2: add rcx, r8
    rcx = v3097;

    // 0x1808ff43d: mov r9, rax
    r9 = v3065;

    // 0x1808ff457: add r8, r10
    r8 = v3288;

    // 0x1808ff46a: mov r8, r15
    r8 = v2904;

    // 0x1808ff484: mov r9, rax
    r9 = v3065;

    // 0x1808ff49e: add r8, r10
    r8 = v3383;

    // 0x1808ff4e2: add r8, r9
    r8 = v3450;

    // 0x1808ff512: mov r10, rax
    r10 = v3507;

    // 0x1808ff51c: mov rax, r14
    rax = v3516;

    // 0x1808ff544: sub r8, r9
    r8 = v3554;

    // 0x1808ff54a: add rdx, r9
    rdx = v3570;

    // 0x1808ff551: add rdx, r8
    rdx = v3578;

    // 0x1808ff587: sub r8, r9
    r8 = v3627;

    // 0x1808ff58d: add rdx, r9
    rdx = v3643;

    // 0x1808ff594: add rdx, r8
    rdx = v3651;

    // 0x1808ff5cc: sub r8, r9
    r8 = v3717;

    // 0x1808ff5d2: add rdx, r9
    rdx = v3733;

    // 0x1808ff5d9: add rdx, r8
    rdx = v3741;

    // 0x1808ff60e: sub r11, rax
    r11 = v3801;

    // 0x1808ff611: mov rdx, r13
    rdx = v2870;

    // 0x1808ff61b: add rdi, rax
    rdi = v3834;

    // 0x1808ff629: sub r14, rbx
    r14 = v3516;

    // 0x1808ff630: mov r9, r10
    r9 = v3514;

    // 0x1808ff63a: mov r13, r8
    r13 = v3886;

    // 0x1808ff63d: sub r13, rbx
    r13 = v3888;

    // 0x1808ff640: sub r13, r14
    r13 = v3890;

    // 0x1808ff643: add r14, rbx
    r14 = v3600;

    // 0x1808ff67d: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2980;

    // 0x1808ff681: mov rax, rcx
    rax = v3982;

    // 0x1808ff684: sub rax, r8
    rax = t2;

    // 0x1808ff6c4: mov r8, rcx
    r8 = v3982;

    // 0x1808ff6c7: mov rsi, rcx
    rsi = v3982;

    // 0x1808ff6ca: xor r8, rdi
    r8 = t3;

    // 0x1808ff6cd: imul r8, rdi
    r8 = t4;

    // 0x1808ff6d1: mov rcx, r8
    rcx = v4078;

    // 0x1808ff6d4: shr rcx, 0x3c
    rcx = t5;

    // 0x1808ff6d8: mov rdx, r8
    rdx = v4078;

    // 0x1808ff6db: shr rdx, 0x20
    rdx = t6;

    // 0x1808ff6df: shr rdx, cl
    rdx = t7;

    // 0x1808ff6ec: mov rax, rsi
    rax = v4069;

    // 0x1808ff6ef: xor rax, r10
    rax = t8;

    // 0x1808ff6f2: imul rax, r10
    rax = t9;

    // 0x1808ff6f6: mov rcx, rax
    rcx = v4118;

    // 0x1808ff6f9: shr rcx, 0x3c
    rcx = t10;

    // 0x1808ff6fd: mov rbx, rax
    rbx = v4118;

    // 0x1808ff700: shr rbx, 0x20
    rbx = t11;

    // 0x1808ff704: shr rbx, cl
    rbx = t12;

    // 0x1808ff707: xor rdx, r8
    rdx = t13;

    // 0x1808ff70a: imul rdx, rdi
    rdx = t14;

    // 0x1808ff70e: xor rbx, rax
    rbx = t15;

    // 0x1808ff711: imul rbx, r10
    rbx = t16;

    // 0x1808ff71f: mov rdi, r9
    rdi = v3884;

    // 0x1808ff726: mov r10, r9
    r10 = v3884;

    // 0x1808ff72d: xor rbx, rdx
    rbx = t17;

    // 0x1808ff73a: add r9, r10
    r9 = v4197;

    // 0x1808ff73d: add r9, rbx
    r9 = t18;

    // 0x1808ff74a: mov rbx, rsi
    rbx = v4069;

    // 0x1808ff74d: xor rsi, rax
    rsi = t19;

    // 0x1808ff750: imul rsi, rax
    rsi = t20;

    // 0x1808ff754: mov rcx, rsi
    rcx = v4226;

    // 0x1808ff757: shr rcx, 0x3c
    rcx = t21;

    // 0x1808ff75b: mov r8, rsi
    r8 = v4226;

    // 0x1808ff75e: shr r8, 0x20
    r8 = t22;

    // 0x1808ff762: shr r8, cl
    r8 = t23;

    // 0x1808ff765: xor r8, rsi
    r8 = t24;

    // 0x1808ff768: imul r8, rax
    r8 = t25;

    // 0x1808ff76c: mov rax, qword ptr [rbp - 0x10]
    rax = v3986;

    // 0x1808ff79a: xor r8, rdx
    r8 = t26;

    // 0x1808ff7ac: mov rax, qword ptr [r13 + r14]
    rax = v2939;

    // 0x1808ff7b8: sete cl
    rcx = t27;

    // 0x1808ff7bb: mov r14, rcx
    r14 = v4358;

    // 0x1808ff7cf: mov rsi, rbx
    rsi = v4217;

    // 0x1808ff7d2: mov rdi, rbx
    rdi = v4217;

    // 0x1808ff7d5: xor rsi, rax
    rsi = t28;

    // 0x1808ff7d8: imul rsi, rax
    rsi = t29;

    // 0x1808ff7dc: mov rcx, rsi
    rcx = v4386;

    // 0x1808ff7df: shr rcx, 0x3c
    rcx = t30;

    // 0x1808ff7e3: mov r8, rsi
    r8 = v4386;

    // 0x1808ff7e6: shr r8, 0x20
    r8 = t31;

    // 0x1808ff7ea: shr r8, cl
    r8 = t32;

    // 0x1808ff7ed: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3963;

    // 0x1808ff7f4: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3842;

    // 0x1808ff7fc: xor r8, rsi
    r8 = t33;

    // 0x1808ff7ff: imul r8, rax
    r8 = t34;

    // 0x1808ff803: xor r8, rdx
    r8 = t35;

    // 0x1808ff813: sete bl
    rbx = t36;

    // 0x1808ff823: mov rsi, rdi
    rsi = v4377;

    // 0x1808ff826: xor rsi, rax
    rsi = t37;

    // 0x1808ff829: imul rsi, rax
    rsi = t38;

    // 0x1808ff82d: mov rcx, rsi
    rcx = v4475;

    // 0x1808ff830: shr rcx, 0x3c
    rcx = t39;

    // 0x1808ff834: mov rdi, rsi
    rdi = v4475;

    // 0x1808ff837: shr rdi, 0x20
    rdi = t40;

    // 0x1808ff83b: shr rdi, cl
    rdi = t41;

    // 0x1808ff83e: xor rdi, rsi
    rdi = t42;

    // 0x1808ff841: imul rdi, rax
    rdi = t43;

    // 0x1808ff845: xor rdi, rdx
    rdi = t44;

    // 0x1808ff848: mov eax, ebx
    rax = t45;

    // 0x1808ff84a: and al, r14b
    rax = t46;

    // 0x1808ff85c: sete dl
    rdx = t47;

    // 0x1808ff85f: mov r12d, edx
    r12 = t48;

    // 0x1808ff86f: mov rbx, qword ptr [rbp - 0x68]
    rbx = v2872;

    // 0x1808ff873: mov rdi, rbx
    rdi = v4563;

    // 0x1808ff876: xor rdi, rdx
    rdi = t49;

    // 0x1808ff879: imul rdi, rdx
    rdi = t50;

    // 0x1808ff87d: mov rcx, rdi
    rcx = v4574;

    // 0x1808ff880: shr rcx, 0x3c
    rcx = t51;

    // 0x1808ff884: mov r11, rdi
    r11 = v4574;

    // 0x1808ff887: shr r11, 0x20
    r11 = t52;

    // 0x1808ff88b: shr r11, cl
    r11 = t53;

    // 0x1808ff898: mov r8, rbx
    r8 = v4563;

    // 0x1808ff89b: xor r8, rsi
    r8 = t54;

    // 0x1808ff89e: imul r8, rsi
    r8 = t55;

    // 0x1808ff8a2: mov rcx, r8
    rcx = v4614;

    // 0x1808ff8a5: shr rcx, 0x3c
    rcx = t56;

    // 0x1808ff8a9: mov r14, r8
    r14 = v4614;

    // 0x1808ff8ac: shr r14, 0x20
    r14 = t57;

    // 0x1808ff8b0: shr r14, cl
    r14 = t58;

    // 0x1808ff8b3: xor r11, rdi
    r11 = t59;

    // 0x1808ff8b6: imul r11, rdx
    r11 = t60;

    // 0x1808ff8ba: xor r14, r8
    r14 = t61;

    // 0x1808ff8bd: imul r14, rsi
    r14 = t62;

    // 0x1808ff8c1: xor r14, r11
    r14 = t63;

    // 0x1808ff8ce: xor rdx, r14
    rdx = t64;

    // 0x1808ff8db: mov rdi, rbx
    rdi = v4563;

    // 0x1808ff8de: xor rdi, rsi
    rdi = t65;

    // 0x1808ff8e1: imul rdi, rsi
    rdi = t66;

    // 0x1808ff8e5: mov rcx, rdi
    rcx = v4692;

    // 0x1808ff8e8: shr rcx, 0x3c
    rcx = t67;

    // 0x1808ff8ec: mov r8, rdi
    r8 = v4692;

    // 0x1808ff8ef: shr r8, 0x20
    r8 = t68;

    // 0x1808ff8f3: shr r8, cl
    r8 = t69;

    // 0x1808ff8f6: xor r8, rdi
    r8 = t70;

    // 0x1808ff8f9: imul r8, rsi
    r8 = t71;

    // 0x1808ff8fd: xor r8, r11
    r8 = t72;

    // 0x1808ff90a: xor rcx, r8
    rcx = t73;

    // 0x1808ff90d: movzx eax, al
    rax = t74;

    // 0x1808ff910: and eax, r12d
    rax = t75;

    // 0x1808ff917: imul r9, rax
    r9 = t76;

    // 0x1808ff91f: mov r8, qword ptr [rbp - 0x50]
    r8 = v2885;

    // 0x1808ff92d: sub r10, r9
    r10 = t77;

    // 0x1808ff93a: add r12, r10
    r12 = t78;

    // 0x1808ff941: or rcx, rdx
    rcx = t79;

    // 0x1808ff944: sete al
    rax = t80;

    // 0x1808ff951: mov rsi, rbx
    rsi = v4563;

    // 0x1808ff954: xor rsi, rdx
    rsi = t81;

    // 0x1808ff957: imul rsi, rdx
    rsi = t82;

    // 0x1808ff95b: mov rcx, rsi
    rcx = v4850;

    // 0x1808ff95e: shr rcx, 0x3c
    rcx = t83;

    // 0x1808ff962: mov rdi, rsi
    rdi = v4850;

    // 0x1808ff965: shr rdi, 0x20
    rdi = t84;

    // 0x1808ff969: shr rdi, cl
    rdi = t85;

    // 0x1808ff96c: xor rdi, rsi
    rdi = t86;

    // 0x1808ff96f: imul rdi, rdx
    rdi = t87;

    // 0x1808ff976: xor rdi, r11
    rdi = t88;

    // 0x1808ff98f: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4268;

    // 0x1808ff997: sete sil
    rsi = t89;

    // 0x1808ff9a5: mov rdx, rbx
    rdx = v4563;

    // 0x1808ff9a8: xor rdx, rax
    rdx = t90;

    // 0x1808ff9ab: imul rdx, rax
    rdx = t91;

    // 0x1808ff9af: mov rcx, rdx
    rcx = v4940;

    // 0x1808ff9b2: shr rcx, 0x3c
    rcx = t92;

    // 0x1808ff9b6: mov rdi, rdx
    rdi = v4940;

    // 0x1808ff9b9: shr rdi, 0x20
    rdi = t93;

    // 0x1808ff9bd: shr rdi, cl
    rdi = t94;

    // 0x1808ff9c0: xor rdi, rdx
    rdi = t95;

    // 0x1808ff9c3: imul rdi, rax
    rdi = t96;

    // 0x1808ff9c7: xor rdi, r11
    rdi = t97;

    // 0x1808ff9d5: mov rcx, rsi
    rcx = v4927;

    // 0x1808ff9de: mov r11, r10
    r11 = v4808;

    // 0x1808ff9e1: sub r11, r12
    r11 = v5020;

    // 0x1808ff9ee: add rsi, rdi
    rsi = t98;

    // 0x1808ff9f1: add rsi, r11
    rsi = t99;

    // 0x1808ff9f8: add r12, rsi
    r12 = v5048;

    // 0x1808ff9fb: sub r10, r12
    r10 = v4808;

    // 0x1808ffa08: add rax, r10
    rax = t100;

    // 0x1808ffa0b: mov rbx, rax
    rbx = v5070;

    // 0x1808ffa18: mov rax, r9
    rax = v4925;

    // 0x1808ffa1b: xor rax, rdi
    rax = v5080;

    // 0x1808ffa22: mov rcx, rax
    rcx = v5091;

    // 0x1808ffa29: mov rdx, rax
    rdx = v5091;

    // 0x1808ffa40: mov r14, r9
    r14 = v4925;

    // 0x1808ffa43: xor r14, r10
    r14 = v5127;

    // 0x1808ffa4a: mov rcx, r14
    rcx = v5138;

    // 0x1808ffa51: mov rax, r14
    rax = v5138;

    // 0x1808ffa69: mov r13, qword ptr [rbp - 0x30]
    r13 = v4052;

    // 0x1808ffaa7: mov rdi, r9
    rdi = v4925;

    // 0x1808ffaaa: xor rdi, rdx
    rdi = v5256;

    // 0x1808ffab1: mov rcx, rdi
    rcx = v5267;

    // 0x1808ffab8: mov r10, rdi
    r10 = v5267;

    // 0x1808ffade: mov r8, rdx
    r8 = v5331;

    // 0x1808ffaf2: mov rdi, r9
    rdi = v4925;

    // 0x1808ffaf5: xor rdi, rdx
    rdi = v5346;

    // 0x1808ffafc: mov rcx, rdi
    rcx = v5357;

    // 0x1808ffb03: mov r10, rdi
    r10 = v5357;

    // 0x1808ffb3f: mov r14, r9
    r14 = v4925;

    // 0x1808ffb42: xor r14, rdi
    r14 = v5446;

    // 0x1808ffb49: mov rcx, r14
    rcx = v5457;

    // 0x1808ffb50: mov rdx, r14
    rdx = v5457;

    // 0x1808ffb64: mov r8, rdx
    r8 = v5497;

    // 0x1808ffb6e: sub r11, rsi
    r11 = v5022;

    // 0x1808ffb7b: mov r14, r9
    r14 = v4925;

    // 0x1808ffb7e: xor r14, rsi
    r14 = v5525;

    // 0x1808ffb85: mov rcx, r14
    rcx = v5536;

    // 0x1808ffb8c: mov rdi, r14
    rdi = v5536;

    // 0x1808ffba0: mov rax, r9
    rax = v4925;

    // 0x1808ffba3: xor rax, r15
    rax = v5565;

    // 0x1808ffbaa: mov rcx, rax
    rcx = v5576;

    // 0x1808ffbb1: mov rdx, rax
    rdx = v5576;

    // 0x1808ffbcf: mov r15, qword ptr [rbp - 0xc0]
    r15 = v5206;

    // 0x1808ffbd6: sub r11, r15
    r11 = v5517;

    // 0x1808ffbe6: add rsi, r11
    rsi = t101;

    // 0x1808ffbed: mov r14, rax
    r14 = v5629;

    // 0x1808ffc15: mov rdi, r9
    rdi = v4925;

    // 0x1808ffc18: xor rdi, rax
    rdi = v5705;

    // 0x1808ffc1f: mov rcx, rdi
    rcx = v5716;

    // 0x1808ffc26: mov rbx, rdi
    rbx = v5716;

    // 0x1808ffc5c: mov rdi, r9
    rdi = v4925;

    // 0x1808ffc5f: xor rdi, rax
    rdi = v5791;

    // 0x1808ffc66: mov rcx, rdi
    rcx = v5802;

    // 0x1808ffc6d: mov rbx, rdi
    rbx = v5802;

    // 0x1808ffcaa: xor r9, rbx
    r9 = v5891;

    // 0x1808ffcb1: mov rcx, r9
    rcx = v5900;

    // 0x1808ffcb8: mov r8, r9
    r8 = v5900;

    // 0x1808ffcd3: add r11, r8
    r11 = t102;

    // 0x1808ffcd6: sub r11, rsi
    r11 = v5958;

    // 0x1808ffce3: add rcx, r11
    rcx = t103;

    // 0x1808ffce6: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4306;

    // 0x1808ffcea: add rdx, qword ptr [rbp - 0x98]
    rdx = v2792;

    // 0x1808ffcf1: add rdx, qword ptr [rbp - 0x20]
    rdx = t104;

    // 0x1808ffcf5: add rdx, r12
    rdx = v5994;

    // 0x1808ffcf8: add rdx, r15
    rdx = v6002;

    // 0x1808ffcfb: add rdx, rsi
    rdx = v6010;

    // 0x1808ffd08: add rsi, rdx
    rsi = t105;

    // 0x1808ffd16: add rsi, rcx
    rsi = v6028;

    // 0x1808ffd19: mov r8, rsi
    r8 = v6049;

    // 0x1808ffd2a: mov r15, qword ptr [rbp - 0x50]
    r15 = v2885;

    // 0x1808ffd31: mov rdx, qword ptr [rbp - 0x110]
    rdx = v2805;

    // 0x1808ffd38: sub rdx, rax
    rdx = t106;

    // 0x1808ffd45: add rcx, rdx
    rcx = t107;

    // 0x1808ffd55: mov rax, qword ptr [rbp - 0x10]
    rax = v5002;

    // 0x1808ffd59: or rax, qword ptr [rbp - 0x18]
    rax = v4790;

    // 0x1808ffd5d: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3884;

    // 0x1808ffd61: mov r11, rsi
    r11 = v6120;

    // 0x1808ffd64: mov r9, qword ptr [rbp - 0x58]
    r9 = v5193;

    // 0x1808ffd68: or r11, r9
    r11 = v6124;

    // 0x1808ffd6b: mov rdi, qword ptr [rbp - 0x60]
    rdi = v4753;

    // 0x1808ffd6f: or r11, rdi
    r11 = v6133;

    // 0x1808ffd72: or r11, rax
    r11 = v6135;

    // 0x1808ffd75: mov r12, r14
    r12 = v5668;

    // 0x1808ffd7f: or r11, r14
    r11 = v6142;

    // 0x1808ffd82: or r11, r10
    r11 = v6162;

    // 0x1808ffd85: imul rcx, r11
    rcx = t108;

    // 0x1808ffd89: add rdx, rcx
    rdx = t109;

    // 0x1808ffd8c: mov r14, qword ptr [rbp - 0xe0]
    r14 = v2673;

    // 0x1808ffd9a: mov rdx, qword ptr [rbp - 0x120]
    rdx = v2831;

    // 0x1808ffda1: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3600;

    // 0x1808ffda8: sub rdx, r8
    rdx = v6212;

    // 0x1808ffdab: mov rcx, rdi
    rcx = v6133;

    // 0x1808ffdae: or rcx, rsi
    rcx = v6224;

    // 0x1808ffdb1: mov rsi, rdx
    rsi = v6216;

    // 0x1808ffdb4: mov rbx, rdx
    rbx = v6216;

    // 0x1808ffdb7: imul rsi, rcx
    rsi = t110;

    // 0x1808ffdc8: sub rdx, r8
    rdx = v6243;

    // 0x1808ffdcb: mov rdi, r8
    rdi = v6214;

    // 0x1808ffdce: sub rdx, rsi
    rdx = t111;

    // 0x1808ffddb: add r8, rdx
    r8 = t112;

    // 0x1808ffdde: lea rdx, [rsi + rdi]
    rdx = v6237;

    // 0x1808ffde2: sub rbx, rsi
    rbx = t113;

    // 0x1808ffde9: add rdx, r8
    rdx = v6278;

    // 0x1808ffdec: sub rbx, r8
    rbx = v6280;

    // 0x1808ffdfc: mov rdi, qword ptr [rbp - 0x128]
    rdi = v2939;

    // 0x1808ffe03: sub r8, rdi
    r8 = t114;

    // 0x1808ffe10: add rsi, r8
    rsi = t115;

    // 0x1808ffe13: mov r8, r12
    r8 = v6149;

    // 0x1808ffe16: or r8, r9
    r8 = v6124;

    // 0x1808ffe1d: mov r13, qword ptr [rbp - 0x130]
    r13 = v2857;

    // 0x1808ffe24: sub r13, rdi
    r13 = t116;

    // 0x1808ffe27: sub r13, rsi
    r13 = v6352;

    // 0x1808ffe2e: or r8, r10
    r8 = v6038;

    // 0x1808ffe35: add rbx, rdx
    rbx = v6292;

    // 0x1808ffe46: mov r9, r15
    r9 = v6072;

    // 0x1808ffe4c: mov r15, qword ptr [rbp - 0x148]
    r15 = v2844;

    // 0x1808ffe53: sub r15, rdx
    r15 = t117;

    // 0x1808ffe60: add rbx, r15
    rbx = t118;

    // 0x1808ffe63: imul rcx, rbx
    rcx = t119;

    // 0x1808ffe7e: sub r15, rcx
    r15 = t120;

    // 0x1808ffe8b: add r12, r15
    r12 = t121;

    // 0x1808ffe92: sub rbx, rcx
    rbx = t122;

    // 0x1808ffe95: sub rbx, r12
    rbx = v6484;

    // 0x1808ffe9c: add rcx, rdx
    rcx = t123;

    // 0x1808ffe9f: add rcx, r12
    rcx = v6504;

    // 0x1808ffeac: add rax, rcx
    rax = t124;

    // 0x1808ffeaf: add rax, rbx
    rax = v6522;

    // 0x1808ffec6: mov r8, qword ptr [rbp - 0x80]
    r8 = v2870;

    // 0x1808ffeca: mov rcx, qword ptr [rbp - 0x140]
    rcx = v2924;

    // 0x1808ffed1: sub rcx, r8
    rcx = t125;

    // 0x1808ffed4: sub rcx, rax
    rcx = t126;

    // 0x1808ffed7: mov rdx, rcx
    rdx = v6570;

    // 0x1808ffee4: add rcx, rdx
    rcx = t127;

    // 0x1808ffef7: imul rcx, r11
    rcx = t128;

    // 0x1808ffefb: add rdx, rcx
    rdx = t129;

    // 0x1808fff05: add r13, rsi
    r13 = v6346;

    // 0x1808fff08: add rdi, r13
    rdi = v6317;

    // 0x1808fff16: add r13, rdi
    r13 = v6639;

    // 0x1808fff2d: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2872;

    // 0x1808fff31: sub rcx, rax
    rcx = t130;

    // 0x1808fff3e: add rdx, rcx
    rdx = t131;

    // 0x1808fff4c: or rcx, qword ptr [rbp - 0x108]
    rcx = v4022;

    // 0x1808fff53: mov r15, qword ptr [rbp - 0xb8]
    r15 = v5668;

    // 0x1808fff5a: or r10, r15
    r10 = v6738;

    // 0x1808fff5d: or r10, rcx
    r10 = v6731;

    // 0x1808fff60: imul r10, rdx
    r10 = v6710;

    // 0x1808fff71: add rbx, r10
    rbx = t132;

    // 0x1808fff81: mov rax, qword ptr [rbp - 0x150]
    rax = v2954;

    // 0x1808fff95: mov r12, qword ptr [rbp - 0x158]
    r12 = v2941;

    // 0x1808fffbc: mov rdi, qword ptr [rbp - 0x30]
    rdi = v4052;

    // 0x1808fffc7: mov r13, qword ptr [rbp - 0xd0]
    r13 = v5331;

    // 0x1808fffdd: or rcx, r13
    rcx = v6731;

    // 0x1808fffe0: mov rax, rcx
    rax = v6895;

    // 0x1808fffe3: mul rdx
    rax = v6809;

    // 0x1808fffea: add rdx, r12
    rdx = v6909;

    // 0x1808ffff0: adc rdx, r8
    rdx = v6795;

    // 0x18090001b: mov rax, qword ptr [rbp - 0x138]
    rax = v2967;

    // 0x180900022: mov rcx, qword ptr [rbp - 0x100]
    rcx = v4345;

    // 0x180900029: sub rax, rcx
    rax = t133;

    // 0x18090002c: imul rax, r11
    rax = t134;

    // 0x180900030: add rax, rcx
    rax = t135;

    // 0x18090003a: mov rax, qword ptr [rbp - 0x78]
    rax = v2980;

    // 0x18090003e: sub rax, qword ptr [rbp - 0x80]
    rax = t136;

    // 0x180900042: sub rax, qword ptr [rbp - 0x118]
    rax = t137;

    // 0x180900049: mov rcx, rax
    rcx = v7024;

    // 0x180900056: add rax, rcx
    rax = t138;

    // 0x180900059: imul rax, r11
    rax = t139;

    // 0x18090005d: add rax, qword ptr [rbp - 0x88]
    rax = t140;

    // 0x180900064: mov r8, qword ptr [rbp - 0x178]
    r8 = v3006;

    // 0x18090007c: mov rsi, qword ptr [rbp - 0x180]
    rsi = v2993;

    // 0x1809000a0: mov eax, dword ptr [rbp - 0x48]
    rax = t141;

    // 0x1809000a3: and al, byte ptr [rbp - 1]
    rax = t142;

    // 0x1809000a6: movzx eax, al
    rax = t143;

    // 0x1809000a9: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4358;

    // 0x1809000b0: and edx, eax
    rdx = t144;

    // 0x1809000b2: mov rbx, qword ptr [rbp - 0x18]
    rbx = v4790;

    // 0x1809000b6: or rdi, rbx
    rdi = v7138;

    // 0x1809000b9: mov r8, qword ptr [rbp - 0x10]
    r8 = v5002;

    // 0x1809000bd: or rdi, r8
    rdi = v7147;

    // 0x1809000c0: or rdi, rdx
    rdi = v7131;

    // 0x1809000c3: or rdi, r13
    rdi = v7156;

    // 0x1809000c6: mov rax, rdi
    rax = v7163;

    // 0x1809000d0: add rdx, rsi
    rdx = v7177;

    // 0x1809000d3: add rax, qword ptr [rbp - 0x168]
    rax = v3190;

    // 0x1809000f9: mov r11, qword ptr [rbp - 0x90]
    r11 = v2818;

    // 0x180900104: mov rdx, qword ptr [rbp - 0x188]
    rdx = v3019;

    // 0x18090010b: sub rax, rdx
    rax = v7231;

    // 0x18090011b: mov rdi, qword ptr [rbp - 0x58]
    rdi = v5193;

    // 0x180900131: sub rax, rcx
    rax = v7263;

    // 0x180900138: add rax, rcx
    rax = v7257;

    // 0x18090013b: add rdx, rax
    rdx = v7279;

    // 0x180900141: mov r12, qword ptr [rbp - 0x20]
    r12 = v6038;

    // 0x180900149: add rax, rdx
    rax = v7287;

    // 0x18090015d: add rcx, qword ptr [rbp - 0xf0]
    rcx = t145;

    // 0x180900168: mov rsi, r8
    rsi = v7147;

    // 0x180900175: sub rax, rcx
    rax = v7344;

    // 0x18090017c: add rax, rcx
    rax = v7338;

    // 0x18090017f: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v5497;

    // 0x180900186: sub rdx, rax
    rdx = v7366;

    // 0x18090019a: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v5940;

    // 0x1809001a1: sub rdx, rax
    rdx = v7390;

    // 0x1809001a4: sub rdx, rcx
    rdx = v7392;

    // 0x1809001a7: mov r8, rdx
    r8 = v7400;

    // 0x1809001b7: add rax, qword ptr [rbp - 0x98]
    rax = v2792;

    // 0x1809001be: add rax, rcx
    rax = v7420;

    // 0x1809001d2: add rcx, rdx
    rcx = v7438;

    // 0x1809001ee: mov r8, qword ptr [rbp - 0x70]
    r8 = v3884;

    // 0x18090020e: add rax, r8
    rax = v7493;

    // 0x180900211: imul rax, qword ptr [rbp - 0x60]
    rax = t146;

    // 0x180900216: sub r8, rax
    r8 = t147;

    // 0x180900223: add rcx, r8
    rcx = t148;

    // 0x18090022a: sub r8, rcx
    r8 = v7507;

    // 0x180900237: add rdx, r8
    rdx = t149;

    // 0x18090023e: sub r8, rdx
    r8 = v7529;

    // 0x18090024b: add rsi, r8
    rsi = t150;

    // 0x180900252: sub r8, rsi
    r8 = v7551;

    // 0x18090025f: add rdi, r8
    rdi = t151;

    // 0x180900266: sub r8, rdi
    r8 = v7573;

    // 0x180900269: mov r10, r8
    r10 = v7595;

    // 0x180900276: add r8, r10
    r8 = t152;

    // 0x18090027d: add r9, r11
    r9 = v7229;

    // 0x180900280: add r9, rax
    r9 = t153;

    // 0x180900283: add r9, rcx
    r9 = v7627;

    // 0x180900286: add r9, rdx
    r9 = v7635;

    // 0x180900289: add r9, rsi
    r9 = v7643;

    // 0x18090028c: add r9, rdi
    r9 = v7651;

    // 0x18090028f: add r9, r8
    r9 = v7659;

    // 0x18090029c: add rax, r9
    rax = t154;

    // 0x18090029f: add rax, qword ptr [rbp - 0x28]
    rax = t155;

    // 0x1809002a3: mov r12, r14
    r12 = v6188;

    // 0x1809002ad: pop rbp
    rbp = v2057;

    // 0x1803a6d67: mov rsp, r12
    rsp = v7693;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6180;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6383;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6530;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6612;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v6670;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v6768;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v6995;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v7048;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v7309;

    // 0x1803a6d77: call qword ptr [rax + 0x20]
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t156;
    *(uint8_t*)0x7fff001fee4e = t157;
    *(uint8_t*)0x7fff001fee4d = t158;
    *(uint8_t*)0x7fff001fee4c = t159;
    *(uint8_t*)0x7fff001fee4b = t160;
    *(uint8_t*)0x7fff001fee4a = t161;
    *(uint8_t*)0x7fff001fee49 = t162;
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
    *(uint8_t*)0x7fff001fee7f = t163;
    *(uint8_t*)0x7fff001fee7e = t164;
    *(uint8_t*)0x7fff001fee7d = t165;
    *(uint8_t*)0x7fff001fee7c = t166;
    *(uint8_t*)0x7fff001fee7b = t167;
    *(uint8_t*)0x7fff001fee7a = t168;
    *(uint8_t*)0x7fff001fee79 = t169;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t170;
    *(uint8_t*)0x7fff001fee26 = t171;
    *(uint8_t*)0x7fff001fee25 = t172;
    *(uint8_t*)0x7fff001fee24 = t173;
    *(uint8_t*)0x7fff001fee23 = t174;
    *(uint8_t*)0x7fff001fee22 = t175;
    *(uint8_t*)0x7fff001fee21 = t176;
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
    *(uint8_t*)0x7fff001feebf = t177;
    *(uint8_t*)0x7fff001feebe = t178;
    *(uint8_t*)0x7fff001feebd = t179;
    *(uint8_t*)0x7fff001feebc = t180;
    *(uint8_t*)0x7fff001feebb = t181;
    *(uint8_t*)0x7fff001feeba = t182;
    *(uint8_t*)0x7fff001feeb9 = t183;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t184;
    *(uint8_t*)0x7fff001feec6 = t185;
    *(uint8_t*)0x7fff001feec5 = t186;
    *(uint8_t*)0x7fff001feec4 = t187;
    *(uint8_t*)0x7fff001feec3 = t188;
    *(uint8_t*)0x7fff001feec2 = t189;
    *(uint8_t*)0x7fff001feec1 = t190;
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
    *(uint8_t*)0x7fff001feee7 = t191;
    *(uint8_t*)0x7fff001feee6 = t192;
    *(uint8_t*)0x7fff001feee5 = t193;
    *(uint8_t*)0x7fff001feee4 = t194;
    *(uint8_t*)0x7fff001feee3 = t195;
    *(uint8_t*)0x7fff001feee2 = t196;
    *(uint8_t*)0x7fff001feee1 = t197;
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
    *(uint8_t*)0x7fff001feeff = t198;
    *(uint8_t*)0x7fff001feefe = t199;
    *(uint8_t*)0x7fff001feefd = t200;
    *(uint8_t*)0x7fff001feefc = t201;
    *(uint8_t*)0x7fff001feefb = t202;
    *(uint8_t*)0x7fff001feefa = t203;
    *(uint8_t*)0x7fff001feef9 = t204;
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
    *(uint8_t*)0x7fff001fef0f = t205;
    *(uint8_t*)0x7fff001fef0e = t206;
    *(uint8_t*)0x7fff001fef0d = t207;
    *(uint8_t*)0x7fff001fef0c = t208;
    *(uint8_t*)0x7fff001fef0b = t209;
    *(uint8_t*)0x7fff001fef0a = t210;
    *(uint8_t*)0x7fff001fef09 = t211;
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
    *(uint8_t*)0x7fff001fef37 = t212;
    *(uint8_t*)0x7fff001fef36 = t213;
    *(uint8_t*)0x7fff001fef35 = t214;
    *(uint8_t*)0x7fff001fef34 = t215;
    *(uint8_t*)0x7fff001fef33 = t216;
    *(uint8_t*)0x7fff001fef32 = t217;
    *(uint8_t*)0x7fff001fef31 = t218;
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
    *(uint8_t*)0x7fff001fef67 = t219;
    *(uint8_t*)0x7fff001fef66 = t220;
    *(uint8_t*)0x7fff001fef65 = t221;
    *(uint8_t*)0x7fff001fef64 = t222;
    *(uint8_t*)0x7fff001fef63 = t223;
    *(uint8_t*)0x7fff001fef62 = t224;
    *(uint8_t*)0x7fff001fef61 = t225;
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
    *(uint8_t*)0x7fff001fef7f = t226;
    *(uint8_t*)0x7fff001fef7e = t227;
    *(uint8_t*)0x7fff001fef7d = t228;
    *(uint8_t*)0x7fff001fef7c = t229;
    *(uint8_t*)0x7fff001fef7b = t230;
    *(uint8_t*)0x7fff001fef7a = t231;
    *(uint8_t*)0x7fff001fef79 = t232;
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
    *(uint8_t*)0x7fff001fefbf = t233;
    *(uint8_t*)0x7fff001fefbe = t234;
    *(uint8_t*)0x7fff001fefbd = t235;
    *(uint8_t*)0x7fff001fefbc = t236;
    *(uint8_t*)0x7fff001fefbb = t237;
    *(uint8_t*)0x7fff001fefba = t238;
    *(uint8_t*)0x7fff001fefb9 = t239;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803e0bc1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18176f2d7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18176f2e8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1808ff249: push rbp
    *(uint8_t*)0x7fff001fee37 = t233;
    *(uint8_t*)0x7fff001fee36 = t234;
    *(uint8_t*)0x7fff001fee35 = t235;
    *(uint8_t*)0x7fff001fee34 = t236;
    *(uint8_t*)0x7fff001fee33 = t237;
    *(uint8_t*)0x7fff001fee32 = t238;
    *(uint8_t*)0x7fff001fee31 = t239;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1808ff258: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x70;
    *(uint8_t*)0x7fff001fed9e = 0x8d;
    *(uint8_t*)0x7fff001fed9d = 0xe8;
    *(uint8_t*)0x7fff001fed9c = 0x5b;
    *(uint8_t*)0x7fff001fed9b = 0x6c;
    *(uint8_t*)0x7fff001fed9a = 0x49;
    *(uint8_t*)0x7fff001fed99 = 0x32;
    *(uint64_t*)0x7fff001fed98 = v2792;

    // 0x1808ff264: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t240;
    *(uint8_t*)0x7fff001fed26 = t241;
    *(uint8_t*)0x7fff001fed25 = t242;
    *(uint8_t*)0x7fff001fed24 = t243;
    *(uint8_t*)0x7fff001fed23 = t244;
    *(uint8_t*)0x7fff001fed22 = t245;
    *(uint8_t*)0x7fff001fed21 = t246;
    *(uint64_t*)0x7fff001fed20 = v2805;

    // 0x1808ff270: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x7f;
    *(uint8_t*)0x7fff001feda2 = 0xff;
    *(uint8_t*)0x7fff001feda1 = 0xb6;
    *(uint64_t*)0x7fff001feda0 = v2818;

    // 0x1808ff27c: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t247;
    *(uint8_t*)0x7fff001fed16 = t248;
    *(uint8_t*)0x7fff001fed15 = t249;
    *(uint8_t*)0x7fff001fed14 = t250;
    *(uint8_t*)0x7fff001fed13 = t251;
    *(uint8_t*)0x7fff001fed12 = t252;
    *(uint8_t*)0x7fff001fed11 = t253;
    *(uint64_t*)0x7fff001fed10 = v2831;

    // 0x1808ff28b: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t254;
    *(uint8_t*)0x7fff001fecee = t255;
    *(uint8_t*)0x7fff001feced = t256;
    *(uint8_t*)0x7fff001fecec = t257;
    *(uint8_t*)0x7fff001feceb = t258;
    *(uint8_t*)0x7fff001fecea = t259;
    *(uint8_t*)0x7fff001fece9 = t260;
    *(uint64_t*)0x7fff001fece8 = v2844;

    // 0x1808ff29a: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t261;
    *(uint8_t*)0x7fff001fed06 = t262;
    *(uint8_t*)0x7fff001fed05 = t263;
    *(uint8_t*)0x7fff001fed04 = t264;
    *(uint8_t*)0x7fff001fed03 = t265;
    *(uint8_t*)0x7fff001fed02 = t266;
    *(uint8_t*)0x7fff001fed01 = t267;
    *(uint64_t*)0x7fff001fed00 = v2857;

    // 0x1808ff2b1: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t268;
    *(uint8_t*)0x7fff001fedce = t269;
    *(uint8_t*)0x7fff001fedcd = t270;
    *(uint8_t*)0x7fff001fedcc = t271;
    *(uint8_t*)0x7fff001fedcb = t272;
    *(uint8_t*)0x7fff001fedca = t273;
    *(uint8_t*)0x7fff001fedc9 = t274;
    *(uint64_t*)0x7fff001fedc8 = v2872;

    // 0x1808ff2ca: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xb8d79625290f2e18;

    // 0x1808ff2ed: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t275;
    *(uint8_t*)0x7fff001fecf6 = t276;
    *(uint8_t*)0x7fff001fecf5 = t277;
    *(uint8_t*)0x7fff001fecf4 = t278;
    *(uint8_t*)0x7fff001fecf3 = t279;
    *(uint8_t*)0x7fff001fecf2 = t280;
    *(uint8_t*)0x7fff001fecf1 = t281;
    *(uint64_t*)0x7fff001fecf0 = v2924;

    // 0x1808ff30c: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v2941;

    // 0x1808ff31b: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v2954;

    // 0x1808ff32a: mov qword ptr [rbp - 0x138], r11
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v2967;

    // 0x1808ff339: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t282;
    *(uint8_t*)0x7fff001fedbe = t283;
    *(uint8_t*)0x7fff001fedbd = t284;
    *(uint8_t*)0x7fff001fedbc = t285;
    *(uint8_t*)0x7fff001fedbb = t286;
    *(uint8_t*)0x7fff001fedba = t287;
    *(uint8_t*)0x7fff001fedb9 = t288;
    *(uint64_t*)0x7fff001fedb8 = v2980;

    // 0x1808ff345: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v2993;

    // 0x1808ff354: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3006;

    // 0x1808ff363: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v3019;

    // 0x1808ff36a: mov qword ptr [rax + r8], r9
    *(uint8_t*)0x7 = t289;
    *(uint8_t*)0x6 = t290;
    *(uint8_t*)0x5 = t291;
    *(uint8_t*)0x4 = t292;
    *(uint8_t*)0x3 = t293;
    *(uint8_t*)0x2 = t294;
    *(uint8_t*)0x1 = t295;
    *(uint64_t*)0x0 = v2939;

    // 0x1808ff36e: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = t289;
    *(uint8_t*)0x7fff001fed0e = t290;
    *(uint8_t*)0x7fff001fed0d = t291;
    *(uint8_t*)0x7fff001fed0c = t292;
    *(uint8_t*)0x7fff001fed0b = t293;
    *(uint8_t*)0x7fff001fed0a = t294;
    *(uint8_t*)0x7fff001fed09 = t295;
    *(uint64_t*)0x7fff001fed08 = v2939;

    // 0x1808ff3af: mov qword ptr [rdi + rcx], r9
    *(uint8_t*)0x600000000437 = t289;
    *(uint8_t*)0x600000000436 = t290;
    *(uint8_t*)0x600000000435 = t291;
    *(uint8_t*)0x600000000434 = t292;
    *(uint8_t*)0x600000000433 = t293;
    *(uint8_t*)0x600000000432 = t294;
    *(uint8_t*)0x600000000431 = t295;
    *(uint64_t*)0x600000000430 = v2939;

    // 0x1808ff3ef: mov qword ptr [rbp - 0x160], rbx
    *(uint8_t*)0x7fff001fecd7 = 0x8;
    *(uint8_t*)0x7fff001fecd6 = 0xe3;
    *(uint8_t*)0x7fff001fecd5 = 0xab;
    *(uint8_t*)0x7fff001fecd4 = 0x66;
    *(uint8_t*)0x7fff001fecd3 = 0x9a;
    *(uint8_t*)0x7fff001fecd2 = 0x2e;
    *(uint8_t*)0x7fff001fecd1 = 0x11;
    *(uint64_t*)0x7fff001fecd0 = v3163;

    // 0x1808ff406: mov qword ptr [rbp - 0x168], r10
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3190;

    // 0x1808ff411: mov qword ptr [rbp - 0x170], r9
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3209;

    // 0x1808ff42a: movdqu xmmword ptr [r8 + r9], xmm0
    *(uint8_t*)0x60000000042f = 0x0;
    *(uint8_t*)0x60000000042e = 0x0;
    *(uint8_t*)0x60000000042d = 0x0;
    *(uint8_t*)0x60000000042c = 0x0;
    *(uint8_t*)0x60000000042b = 0x0;
    *(uint8_t*)0x60000000042a = 0x0;
    *(uint8_t*)0x600000000429 = 0x0;
    *(uint8_t*)0x600000000428 = 0x0;
    *(uint8_t*)0x600000000427 = 0x0;
    *(uint8_t*)0x600000000426 = 0x0;
    *(uint8_t*)0x600000000425 = 0x0;
    *(uint8_t*)0x600000000424 = 0x0;
    *(uint8_t*)0x600000000423 = 0x0;
    *(uint8_t*)0x600000000422 = 0x0;
    *(uint8_t*)0x600000000421 = 0x0;
    *(uint128_t*)0x600000000420 = 0x0;

    // 0x1808ff464: movdqu xmmword ptr [r9 + r8], xmm0
    *(uint8_t*)0x60000000041f = 0x0;
    *(uint8_t*)0x60000000041e = 0x0;
    *(uint8_t*)0x60000000041d = 0x0;
    *(uint8_t*)0x60000000041c = 0x0;
    *(uint8_t*)0x60000000041b = 0x0;
    *(uint8_t*)0x60000000041a = 0x0;
    *(uint8_t*)0x600000000419 = 0x0;
    *(uint8_t*)0x600000000418 = 0x0;
    *(uint8_t*)0x600000000417 = 0x0;
    *(uint8_t*)0x600000000416 = 0x0;
    *(uint8_t*)0x600000000415 = 0x0;
    *(uint8_t*)0x600000000414 = 0x0;
    *(uint8_t*)0x600000000413 = 0x0;
    *(uint8_t*)0x600000000412 = 0x0;
    *(uint8_t*)0x600000000411 = 0x0;
    *(uint128_t*)0x600000000410 = 0x0;

    // 0x1808ff471: movdqu xmmword ptr [r8 + rdx], xmm0
    *(uint8_t*)0x60000000040f = 0x0;
    *(uint8_t*)0x60000000040e = 0x0;
    *(uint8_t*)0x60000000040d = 0x0;
    *(uint8_t*)0x60000000040c = 0x0;
    *(uint8_t*)0x60000000040b = 0x0;
    *(uint8_t*)0x60000000040a = 0x0;
    *(uint8_t*)0x600000000409 = 0x0;
    *(uint8_t*)0x600000000408 = 0x0;
    *(uint8_t*)0x600000000407 = 0x0;
    *(uint8_t*)0x600000000406 = 0x0;
    *(uint8_t*)0x600000000405 = 0x0;
    *(uint8_t*)0x600000000404 = 0x0;
    *(uint8_t*)0x600000000403 = 0x0;
    *(uint8_t*)0x600000000402 = 0x0;
    *(uint8_t*)0x600000000401 = 0x0;
    *(uint128_t*)0x600000000400 = 0x0;

    // 0x1808ff4b9: mov word ptr [r9 + r8], bx
    *(uint8_t*)0x60000000043d = 0x0;
    *(uint8_t*)0x60000000043c = 0x0;
    *(uint16_t*)0x60000000043c = 0x0;

    // 0x1808ff4fb: mov dword ptr [rdx + r8], eax
    *(uint8_t*)0x60000000043b = 0x0;
    *(uint8_t*)0x60000000043a = 0x0;
    *(uint8_t*)0x600000000439 = 0x0;
    *(uint8_t*)0x600000000438 = 0x0;
    *(uint32_t*)0x600000000438 = 0x0;

    // 0x1808ff5a1: movdqu xmmword ptr [r8 + rdx], xmm0
    *(uint8_t*)0x7fff001ff0ef = 0x0;
    *(uint8_t*)0x7fff001ff0ee = 0x0;
    *(uint8_t*)0x7fff001ff0ed = 0x0;
    *(uint8_t*)0x7fff001ff0ec = 0x0;
    *(uint8_t*)0x7fff001ff0eb = 0x0;
    *(uint8_t*)0x7fff001ff0ea = 0x0;
    *(uint8_t*)0x7fff001ff0e9 = 0x0;
    *(uint8_t*)0x7fff001ff0e8 = 0x0;
    *(uint8_t*)0x7fff001ff0e7 = 0x0;
    *(uint8_t*)0x7fff001ff0e6 = 0x0;
    *(uint8_t*)0x7fff001ff0e5 = 0x0;
    *(uint8_t*)0x7fff001ff0e4 = 0x0;
    *(uint8_t*)0x7fff001ff0e3 = 0x0;
    *(uint8_t*)0x7fff001ff0e2 = 0x0;
    *(uint8_t*)0x7fff001ff0e1 = 0x0;
    *(uint128_t*)0x7fff001ff0e0 = 0x0;

    // 0x1808ff600: mov qword ptr [r8 + rdx], r9
    *(uint8_t*)0x7fff001ff0f7 = 0x0;
    *(uint8_t*)0x7fff001ff0f6 = 0x0;
    *(uint8_t*)0x7fff001ff0f5 = 0x0;
    *(uint8_t*)0x7fff001ff0f4 = 0x0;
    *(uint8_t*)0x7fff001ff0f3 = 0x0;
    *(uint8_t*)0x7fff001ff0f2 = 0x0;
    *(uint8_t*)0x7fff001ff0f1 = 0x0;
    *(uint64_t*)0x7fff001ff0f0 = v3772;

    // 0x1808ff614: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xf0;
    *(uint64_t*)0x7fff001fedb0 = v2870;

    // 0x1808ff61e: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3842;

    // 0x1808ff622: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3600;

    // 0x1808ff658: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x30;
    *(uint8_t*)0x7fff001fede6 = 0xcd;
    *(uint8_t*)0x7fff001fede5 = 0x88;
    *(uint8_t*)0x7fff001fede4 = 0x37;
    *(uint8_t*)0x7fff001fede3 = 0xad;
    *(uint8_t*)0x7fff001fede2 = 0x8b;
    *(uint8_t*)0x7fff001fede1 = 0x83;
    *(uint64_t*)0x7fff001fede0 = v2885;

    // 0x1808ff65f: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0xb7;
    *(uint8_t*)0x7fff001fed1e = 0x1a;
    *(uint8_t*)0x7fff001fed1d = 0xfb;
    *(uint8_t*)0x7fff001fed1c = 0xa3;
    *(uint8_t*)0x7fff001fed1b = 0x5;
    *(uint8_t*)0x7fff001fed1a = 0x73;
    *(uint8_t*)0x7fff001fed19 = 0xbd;
    *(uint64_t*)0x7fff001fed18 = v3935;

    // 0x1808ff676: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xf0;
    *(uint64_t*)0x7fff001feda8 = v3963;

    // 0x1808ff687: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t296;
    *(uint8_t*)0x7fff001fee26 = t297;
    *(uint8_t*)0x7fff001fee25 = t298;
    *(uint8_t*)0x7fff001fee24 = t299;
    *(uint8_t*)0x7fff001fee23 = t300;
    *(uint8_t*)0x7fff001fee22 = t301;
    *(uint8_t*)0x7fff001fee21 = t302;
    *(uint64_t*)0x7fff001fee20 = v3986;

    // 0x1808ff697: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x6e42a2466e1091e1;

    // 0x1808ff69d: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4022;

    // 0x1808ff6b0: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x6e42a2466e1091e2;

    // 0x1808ff6b6: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4052;

    // 0x1808ff722: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3884;

    // 0x1808ff775: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4268;

    // 0x1808ff788: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v2673;

    // 0x1808ff796: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4306;

    // 0x1808ff7a9: cmp r8, rax
    *(bytes<0>*)<sym> = t303;

    // 0x1808ff7b1: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t304;
    *(uint8_t*)0x7fff001fed36 = t305;
    *(uint8_t*)0x7fff001fed35 = t306;
    *(uint8_t*)0x7fff001fed34 = t307;
    *(uint8_t*)0x7fff001fed33 = t308;
    *(uint8_t*)0x7fff001fed32 = t309;
    *(uint8_t*)0x7fff001fed31 = t310;
    *(uint64_t*)0x7fff001fed30 = v4345;

    // 0x1808ff7be: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4358;

    // 0x1808ff7f8: mov qword ptr [r11 + rbx], rcx
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x7f;
    *(uint8_t*)0x7fff001ff024 = 0xff;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x1f;
    *(uint8_t*)0x7fff001ff021 = 0xf0;
    *(uint64_t*)0x7fff001ff020 = v4415;

    // 0x1808ff810: cmp r8, rax
    *(bytes<0>*)<sym> = t311;

    // 0x1808ff816: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = t312;
    *(uint8_t*)0x7fff001fee2f = t312;

    // 0x1808ff848: mov eax, ebx
    *(bytes<0>*)<sym> = t313;

    // 0x1808ff859: cmp rdi, rcx
    *(bytes<0>*)<sym> = t314;

    // 0x1808ff85f: mov r12d, edx
    *(bytes<0>*)<sym> = t315;

    // 0x1808ff862: mov dword ptr [rbp - 0x48], edx
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint8_t*)0x7fff001fede8 = t316;
    *(uint32_t*)0x7fff001fede8 = t315;

    // 0x1808ff90d: movzx eax, al
    *(bytes<0>*)<sym> = t317;
    *(bytes<0>*)<sym> = t318;

    // 0x1808ff910: and eax, r12d
    *(bytes<0>*)<sym> = t319;

    // 0x1808ff913: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t320;
    *(uint8_t*)0x7fff001fedd6 = t321;
    *(uint8_t*)0x7fff001fedd5 = t322;
    *(uint8_t*)0x7fff001fedd4 = t323;
    *(uint8_t*)0x7fff001fedd3 = t324;
    *(uint8_t*)0x7fff001fedd2 = t325;
    *(uint8_t*)0x7fff001fedd1 = t326;
    *(uint64_t*)0x7fff001fedd0 = v4753;

    // 0x1808ff91b: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t327;
    *(uint8_t*)0x7fff001fee16 = t328;
    *(uint8_t*)0x7fff001fee15 = t329;
    *(uint8_t*)0x7fff001fee14 = t330;
    *(uint8_t*)0x7fff001fee13 = t331;
    *(uint8_t*)0x7fff001fee12 = t332;
    *(uint8_t*)0x7fff001fee11 = t333;
    *(uint64_t*)0x7fff001fee10 = v4771;

    // 0x1808ff929: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4790;

    // 0x1808ff985: cmp rdi, rax
    *(bytes<0>*)<sym> = t334;

    // 0x1808ff9ca: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t335;
    *(uint8_t*)0x7fff001fed46 = t336;
    *(uint8_t*)0x7fff001fed45 = t337;
    *(uint8_t*)0x7fff001fed44 = t338;
    *(uint8_t*)0x7fff001fed43 = t339;
    *(uint8_t*)0x7fff001fed42 = t340;
    *(uint8_t*)0x7fff001fed41 = t341;
    *(uint64_t*)0x7fff001fed40 = v4980;

    // 0x1808ff9da: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5002;

    // 0x1808ffa73: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5193;

    // 0x1808ffa7b: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5206;

    // 0x1808ffa91: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808ffa9a: mov dword ptr [rbp - 0x44], edi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint32_t*)0x7fff001fedec = 0x1;

    // 0x1808ffad8: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808ffae1: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5331;

    // 0x1808ffb29: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808ffb32: mov dword ptr [rbp - 0x40], edx
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint8_t*)0x7fff001fedf0 = 0x1;
    *(uint32_t*)0x7fff001fedf0 = 0x1;

    // 0x1808ffb67: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x40;
    *(uint8_t*)0x7fff001fed5e = 0x5f;
    *(uint8_t*)0x7fff001fed5d = 0xed;
    *(uint8_t*)0x7fff001fed5c = 0x96;
    *(uint8_t*)0x7fff001fed5b = 0xd8;
    *(uint8_t*)0x7fff001fed5a = 0x13;
    *(uint8_t*)0x7fff001fed59 = 0x5d;
    *(uint64_t*)0x7fff001fed58 = v5497;

    // 0x1808ffbff: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x9714eef7ab678e70;

    // 0x1808ffc08: mov dword ptr [rbp - 0x3c], ecx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint32_t*)0x7fff001fedf4 = 0x0;

    // 0x1808ffc46: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x30c0e5e4f49366ad;

    // 0x1808ffc4f: mov dword ptr [rbp - 0x38], ecx
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint8_t*)0x7fff001fedf8 = 0x0;
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x1808ffc96: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x4739b3b0df2697f0;

    // 0x1808ffc9d: mov dword ptr [rbp - 0x34], edi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint32_t*)0x7fff001fedfc = 0x0;

    // 0x1808ffccc: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0xdf;
    *(uint8_t*)0x7fff001fed6e = 0xe2;
    *(uint8_t*)0x7fff001fed6d = 0x8f;
    *(uint8_t*)0x7fff001fed6c = 0x84;
    *(uint8_t*)0x7fff001fed6b = 0xef;
    *(uint8_t*)0x7fff001fed6a = 0xe2;
    *(uint8_t*)0x7fff001fed69 = 0xd3;
    *(uint64_t*)0x7fff001fed68 = v5940;

    // 0x1808ffd1c: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t342;
    *(uint8_t*)0x7fff001fee0e = t343;
    *(uint8_t*)0x7fff001fee0d = t344;
    *(uint8_t*)0x7fff001fee0c = t345;
    *(uint8_t*)0x7fff001fee0b = t346;
    *(uint8_t*)0x7fff001fee0a = t347;
    *(uint8_t*)0x7fff001fee09 = t348;
    *(uint64_t*)0x7fff001fee08 = v6049;

    // 0x1808ffd78: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5668;

    // 0x1808ffd93: mov qword ptr [r14], r8
    *(uint8_t*)0x7fff001fee47 = t349;
    *(uint8_t*)0x7fff001fee46 = t350;
    *(uint8_t*)0x7fff001fee45 = t351;
    *(uint8_t*)0x7fff001fee44 = t352;
    *(uint8_t*)0x7fff001fee43 = t353;
    *(uint8_t*)0x7fff001fee42 = t354;
    *(uint8_t*)0x7fff001fee41 = t355;
    *(uint64_t*)0x7fff001fee40 = v6057;

    // 0x1808ffd96: mov qword ptr [r14 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t356;
    *(uint8_t*)0x7fff001fee7e = t357;
    *(uint8_t*)0x7fff001fee7d = t358;
    *(uint8_t*)0x7fff001fee7c = t359;
    *(uint8_t*)0x7fff001fee7b = t360;
    *(uint8_t*)0x7fff001fee7a = t361;
    *(uint8_t*)0x7fff001fee79 = t362;
    *(uint64_t*)0x7fff001fee78 = v6180;

    // 0x1808ffe38: mov qword ptr [r14 + 0x78], rbx
    *(uint8_t*)0x7fff001feebf = t363;
    *(uint8_t*)0x7fff001feebe = t364;
    *(uint8_t*)0x7fff001feebd = t365;
    *(uint8_t*)0x7fff001feebc = t366;
    *(uint8_t*)0x7fff001feebb = t367;
    *(uint8_t*)0x7fff001feeba = t368;
    *(uint8_t*)0x7fff001feeb9 = t369;
    *(uint64_t*)0x7fff001feeb8 = v6383;

    // 0x1808ffeb2: mov qword ptr [r14 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t370;
    *(uint8_t*)0x7fff001feec6 = t371;
    *(uint8_t*)0x7fff001feec5 = t372;
    *(uint8_t*)0x7fff001feec4 = t373;
    *(uint8_t*)0x7fff001feec3 = t374;
    *(uint8_t*)0x7fff001feec2 = t375;
    *(uint8_t*)0x7fff001feec1 = t376;
    *(uint64_t*)0x7fff001feec0 = v6530;

    // 0x1808ffefe: mov qword ptr [r14 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t377;
    *(uint8_t*)0x7fff001fef0e = t378;
    *(uint8_t*)0x7fff001fef0d = t379;
    *(uint8_t*)0x7fff001fef0c = t380;
    *(uint8_t*)0x7fff001fef0b = t381;
    *(uint8_t*)0x7fff001fef0a = t382;
    *(uint8_t*)0x7fff001fef09 = t383;
    *(uint64_t*)0x7fff001fef08 = v6612;

    // 0x1808fff0e: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6038;

    // 0x1808fff19: mov qword ptr [r14 + 0x120], r13
    *(uint8_t*)0x7fff001fef67 = t384;
    *(uint8_t*)0x7fff001fef66 = t385;
    *(uint8_t*)0x7fff001fef65 = t386;
    *(uint8_t*)0x7fff001fef64 = t387;
    *(uint8_t*)0x7fff001fef63 = t388;
    *(uint8_t*)0x7fff001fef62 = t389;
    *(uint8_t*)0x7fff001fef61 = t390;
    *(uint64_t*)0x7fff001fef60 = v6670;

    // 0x1808fffaf: mov qword ptr [r14 + 0x138], rbx
    *(uint8_t*)0x7fff001fef7f = t391;
    *(uint8_t*)0x7fff001fef7e = t392;
    *(uint8_t*)0x7fff001fef7d = t393;
    *(uint8_t*)0x7fff001fef7c = t394;
    *(uint8_t*)0x7fff001fef7b = t395;
    *(uint8_t*)0x7fff001fef7a = t396;
    *(uint8_t*)0x7fff001fef79 = t397;
    *(uint64_t*)0x7fff001fef78 = v6768;

    // 0x18090000d: mov qword ptr [r14 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v6939;

    // 0x180900014: mov qword ptr [r14 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v6949;

    // 0x180900033: mov qword ptr [r14 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t398;
    *(uint8_t*)0x7fff001fefb6 = t399;
    *(uint8_t*)0x7fff001fefb5 = t400;
    *(uint8_t*)0x7fff001fefb4 = t401;
    *(uint8_t*)0x7fff001fefb3 = t402;
    *(uint8_t*)0x7fff001fefb2 = t403;
    *(uint8_t*)0x7fff001fefb1 = t404;
    *(uint64_t*)0x7fff001fefb0 = v6995;

    // 0x180900096: mov qword ptr [r14 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t405;
    *(uint8_t*)0x7fff001fefbe = t406;
    *(uint8_t*)0x7fff001fefbd = t407;
    *(uint8_t*)0x7fff001fefbc = t408;
    *(uint8_t*)0x7fff001fefbb = t409;
    *(uint8_t*)0x7fff001fefba = t410;
    *(uint8_t*)0x7fff001fefb9 = t411;
    *(uint64_t*)0x7fff001fefb8 = v7048;

    // 0x1809000a0: mov eax, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t315;

    // 0x1809000a6: movzx eax, al
    *(bytes<0>*)<sym> = t412;
    *(bytes<0>*)<sym> = t413;

    // 0x1809000b0: and edx, eax
    *(bytes<0>*)<sym> = t414;

    // 0x1809000e1: mov qword ptr [r14 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v7189;

    // 0x1809000e8: mov qword ptr [r14 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v7197;

    // 0x18090014c: mov qword ptr [r14 + 0x190], rax
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v7309;

    // 0x1809001d5: mov qword ptr [r14 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xfa;
    *(uint8_t*)0x7fff001fefde = 0x58;
    *(uint8_t*)0x7fff001fefdd = 0x1f;
    *(uint8_t*)0x7fff001fefdc = 0x90;
    *(uint8_t*)0x7fff001fefdb = 0x3d;
    *(uint8_t*)0x7fff001fefda = 0x79;
    *(uint8_t*)0x7fff001fefd9 = 0xae;
    *(uint64_t*)0x7fff001fefd8 = v7450;

    // 0x1803a6d6a: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x6d;
    *(uint64_t*)0x7fff001fee38 = 0x1803a6d6f;

    // 0x1803a6d77: call qword ptr [rax + 0x20]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x6d;
    *(uint64_t*)0x7fff001feff8 = 0x1803a6d7a;
```
