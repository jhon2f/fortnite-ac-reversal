# Devirtualized pseudocode — chain bdll_1803cd116

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803cd116` |
| seed | `0xfb28987f5dd04b0d` |
| insns_emulated | `4000` |
| expected_insns | `1580` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x20c12be74af6fff8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1504 |
| raw mem_writes | 6201 |
| stmts after lifting | 7705 |
| constant-only writes before fold | 6597 |
| constant-only writes after fold  | 6597 |
| byte-stores coalesced | 156 |
| stmts killed by DCE | 5765 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0xfeed422b32105bbe
   rcx = 0xfeed422b32105bbe
   rdx = 0xc8
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x20c12be74af6fffa
```

## CSE common sub-expressions

```
    t1 = (v4607 & v4603)
    t2 = (v4589 * v3038)
    t3 = (v4605 + v4633)
    t4 = (v4629 + v4635)
    t5 = (v4635 & v4603)
    t6 = (v4637 & v4603)
    t7 = (v4653 >> 0x29)
    t8 = (v4629 >> 0x29)
    t9 = zext<?>(v4708)
   t10 = zext<?>(v4736)
   t11 = (v4737 << 0x29)
   t12 = (v4745 | v4646)
   t13 = (v4761 ^ v4759)
   t14 = (v4763 * v4759)
   t15 = (v4774 >> 0x3c)
   t16 = (v4783 >> 0x20)
   t17 = (v4785 >> (zext<64>(extract<7:0>(v4776)) & 0x3f))
   t18 = (v4792 ^ v4770)
   t19 = (v4799 * v4759)
   t20 = (v4812 ^ v4810)
   t21 = (v4814 * v4810)
   t22 = (v4825 >> 0x3c)
   t23 = (v4834 >> 0x20)
   t24 = (v4836 >> (zext<64>(extract<7:0>(v4827)) & 0x3f))
   t25 = (v4843 ^ v4821)
   t26 = (v4850 * v4810)
   t27 = (v4806 ^ v4857)
   t28 = (v4868 ^ v4861)
   t29 = (v4890 ^ v4877)
   t30 = (v4892 * v4877)
   t31 = (v4903 >> 0x3c)
   t32 = (v4912 >> 0x20)
   t33 = (v4914 >> (zext<64>(extract<7:0>(v4905)) & 0x3f))
   t34 = (v4921 ^ v4899)
   t35 = (v4928 * v4877)
   t36 = (v4935 ^ v4857)
   t37 = (v4957 ^ v4939)
   t38 = (v4959 | v4870)
   t39 = concat(0x0, ((v4978 == 1) ? 0x1 : 0x0))
   t40 = (v4984 ^ v4982)
   t41 = (v4986 * v4982)
   t42 = (v4997 >> 0x3c)
   t43 = (v5006 >> 0x20)
   t44 = (v5008 >> (zext<64>(extract<7:0>(v4999)) & 0x3f))
   t45 = (v5015 ^ v4993)
   t46 = (v5022 * v4982)
   t47 = (v5029 ^ v4857)
   t48 = concat(0x0, ((v5048 == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v5054)
   t50 = (v4570 * v5055)
   t51 = (v5085 + v5073)
   t52 = (v5093 - v4475)
   t53 = (v5889 * v5055)
   t54 = (v5915 + v5923)
   t55 = (v8366 ^ v8364)
   t56 = (v8368 * v8364)
   t57 = (v8379 >> 0x3c)
   t58 = (v8388 >> 0x20)
   t59 = (v8390 >> (zext<64>(extract<7:0>(v8381)) & 0x3f))
   t60 = (v8397 ^ v8375)
   t61 = (v8404 * v8364)
   t62 = (v8411 ^ v4857)
   t63 = (v8461 - v7894)
   t64 = (v8537 + v8487)
   t65 = -(v9198)
   t66 = (v9173 - v9216)
   t67 = (v9232 - v9198)
   t68 = (v9342 - v9344)
   t69 = (v9346 - v9431)
   t70 = (v9447 << 0x29)
   t71 = (v9449 + v4639)
   t72 = (v9456 - v9369)
   t73 = (v9475 - v9405)
   t74 = (v9621 + v9619)
   t75 = (v9623 & v9631)
   t76 = (v9646 - v9684)
   t77 = (v9766 >> 0x29)
   t78 = zext<?>(v9783)
   t79 = (v9784 << 0x29)
   t80 = (v9792 | v9640)
   t81 = (v9817 - v9726)
   t82 = (v9900 * v9902)
   t83 = (v9933 * v9935)
   t84 = (v9983 - v10082)
   t85 = (v10126 - v10078)
   t86 = (v10305 - v10307)
   t87 = (v10337 * v10307)
   t88 = (v10307 + v10333)
   t89 = (v10339 - v10333)
   t90 = (v10518 * v10520)
   t91 = (v10718 * v10720)
   t92 = (v10786 + v8415)
   t93 = (v10788 + v10808)
   t94 = extract<63:56>(v2059)
   t95 = extract<55:48>(v2059)
   t96 = extract<47:40>(v2059)
   t97 = extract<39:32>(v2059)
   t98 = extract<31:24>(v2059)
   t99 = extract<23:16>(v2059)
  t100 = extract<15:8>(v2059)
  t101 = extract<63:56>(v2050)
  t102 = extract<55:48>(v2050)
  t103 = extract<47:40>(v2050)
  t104 = extract<39:32>(v2050)
  t105 = extract<31:24>(v2050)
  t106 = extract<23:16>(v2050)
  t107 = extract<15:8>(v2050)
  t108 = extract<63:56>(v2056)
  t109 = extract<55:48>(v2056)
  t110 = extract<47:40>(v2056)
  t111 = extract<39:32>(v2056)
  t112 = extract<31:24>(v2056)
  t113 = extract<23:16>(v2056)
  t114 = extract<15:8>(v2056)
  t115 = extract<63:56>(v2048)
  t116 = extract<55:48>(v2048)
  t117 = extract<47:40>(v2048)
  t118 = extract<39:32>(v2048)
  t119 = extract<31:24>(v2048)
  t120 = extract<23:16>(v2048)
  t121 = extract<15:8>(v2048)
  t122 = extract<63:56>(v2049)
  t123 = extract<55:48>(v2049)
  t124 = extract<47:40>(v2049)
  t125 = extract<39:32>(v2049)
  t126 = extract<31:24>(v2049)
  t127 = extract<23:16>(v2049)
  t128 = extract<15:8>(v2049)
  t129 = extract<63:56>(v2055)
  t130 = extract<55:48>(v2055)
  t131 = extract<47:40>(v2055)
  t132 = extract<39:32>(v2055)
  t133 = extract<31:24>(v2055)
  t134 = extract<23:16>(v2055)
  t135 = extract<15:8>(v2055)
  t136 = extract<63:56>(v2054)
  t137 = extract<55:48>(v2054)
  t138 = extract<47:40>(v2054)
  t139 = extract<39:32>(v2054)
  t140 = extract<31:24>(v2054)
  t141 = extract<23:16>(v2054)
  t142 = extract<15:8>(v2054)
  t143 = extract<63:56>(v2051)
  t144 = extract<55:48>(v2051)
  t145 = extract<47:40>(v2051)
  t146 = extract<39:32>(v2051)
  t147 = extract<31:24>(v2051)
  t148 = extract<23:16>(v2051)
  t149 = extract<15:8>(v2051)
  t150 = extract<63:56>(v2247)
  t151 = extract<55:48>(v2247)
  t152 = extract<47:40>(v2247)
  t153 = extract<39:32>(v2247)
  t154 = extract<31:24>(v2247)
  t155 = extract<23:16>(v2247)
  t156 = extract<15:8>(v2247)
  t157 = extract<63:56>(v2058)
  t158 = extract<55:48>(v2058)
  t159 = extract<47:40>(v2058)
  t160 = extract<39:32>(v2058)
  t161 = extract<31:24>(v2058)
  t162 = extract<23:16>(v2058)
  t163 = extract<15:8>(v2058)
  t164 = extract<63:56>(v2053)
  t165 = extract<55:48>(v2053)
  t166 = extract<47:40>(v2053)
  t167 = extract<39:32>(v2053)
  t168 = extract<31:24>(v2053)
  t169 = extract<23:16>(v2053)
  t170 = extract<15:8>(v2053)
  t171 = extract<63:56>(v2057)
  t172 = extract<55:48>(v2057)
  t173 = extract<47:40>(v2057)
  t174 = extract<39:32>(v2057)
  t175 = extract<31:24>(v2057)
  t176 = extract<23:16>(v2057)
  t177 = extract<15:8>(v2057)
  t178 = extract<63:56>(v2805)
  t179 = extract<55:48>(v2805)
  t180 = extract<47:40>(v2805)
  t181 = extract<39:32>(v2805)
  t182 = extract<31:24>(v2805)
  t183 = extract<23:16>(v2805)
  t184 = extract<15:8>(v2805)
  t185 = extract<63:56>(v2818)
  t186 = extract<55:48>(v2818)
  t187 = extract<47:40>(v2818)
  t188 = extract<39:32>(v2818)
  t189 = extract<31:24>(v2818)
  t190 = extract<23:16>(v2818)
  t191 = extract<15:8>(v2818)
  t192 = extract<63:56>(v2973)
  t193 = extract<55:48>(v2973)
  t194 = extract<47:40>(v2973)
  t195 = extract<39:32>(v2973)
  t196 = extract<31:24>(v2973)
  t197 = extract<23:16>(v2973)
  t198 = extract<15:8>(v2973)
  t199 = extract<63:56>(v2986)
  t200 = extract<55:48>(v2986)
  t201 = extract<47:40>(v2986)
  t202 = extract<39:32>(v2986)
  t203 = extract<31:24>(v2986)
  t204 = extract<23:16>(v2986)
  t205 = extract<15:8>(v2986)
  t206 = extract<63:56>(v2999)
  t207 = extract<55:48>(v2999)
  t208 = extract<47:40>(v2999)
  t209 = extract<39:32>(v2999)
  t210 = extract<31:24>(v2999)
  t211 = extract<23:16>(v2999)
  t212 = extract<15:8>(v2999)
  t213 = extract<63:56>(v3012)
  t214 = extract<55:48>(v3012)
  t215 = extract<47:40>(v3012)
  t216 = extract<39:32>(v3012)
  t217 = extract<31:24>(v3012)
  t218 = extract<23:16>(v3012)
  t219 = extract<15:8>(v3012)
  t220 = extract<63:56>(v3025)
  t221 = extract<55:48>(v3025)
  t222 = extract<47:40>(v3025)
  t223 = extract<39:32>(v3025)
  t224 = extract<31:24>(v3025)
  t225 = extract<23:16>(v3025)
  t226 = extract<15:8>(v3025)
  t227 = extract<63:56>(v3038)
  t228 = extract<55:48>(v3038)
  t229 = extract<47:40>(v3038)
  t230 = extract<39:32>(v3038)
  t231 = extract<31:24>(v3038)
  t232 = extract<23:16>(v3038)
  t233 = extract<15:8>(v3038)
  t234 = extract<63:56>(v3064)
  t235 = extract<55:48>(v3064)
  t236 = extract<47:40>(v3064)
  t237 = extract<39:32>(v3064)
  t238 = extract<31:24>(v3064)
  t239 = extract<23:16>(v3064)
  t240 = extract<15:8>(v3064)
  t241 = extract<63:56>(v3077)
  t242 = extract<55:48>(v3077)
  t243 = extract<47:40>(v3077)
  t244 = extract<39:32>(v3077)
  t245 = extract<31:24>(v3077)
  t246 = extract<23:16>(v3077)
  t247 = extract<15:8>(v3077)
  t248 = extract<63:56>(v3103)
  t249 = extract<55:48>(v3103)
  t250 = extract<47:40>(v3103)
  t251 = extract<39:32>(v3103)
  t252 = extract<31:24>(v3103)
  t253 = extract<23:16>(v3103)
  t254 = extract<15:8>(v3103)
  t255 = extract<63:56>(v4609)
  t256 = extract<55:48>(v4609)
  t257 = extract<47:40>(v4609)
  t258 = extract<39:32>(v4609)
  t259 = extract<31:24>(v4609)
  t260 = extract<23:16>(v4609)
  t261 = extract<15:8>(v4609)
  t262 = extract<63:56>(v4655)
  t263 = extract<55:48>(v4655)
  t264 = extract<47:40>(v4655)
  t265 = extract<39:32>(v4655)
  t266 = extract<31:24>(v4655)
  t267 = extract<23:16>(v4655)
  t268 = extract<15:8>(v4655)
  t269 = extract<63:56>(v4639)
  t270 = extract<55:48>(v4639)
  t271 = extract<47:40>(v4639)
  t272 = extract<39:32>(v4639)
  t273 = extract<31:24>(v4639)
  t274 = extract<23:16>(v4639)
  t275 = extract<15:8>(v4639)
  t276 = (v4639 - v4616)
  t277 = ((0x30 + extract<31:0>(v4655)) + zext<?>(v4702))
  t278 = extract<63:56>(v4709)
  t279 = extract<55:48>(v4709)
  t280 = extract<47:40>(v4709)
  t281 = extract<39:32>(v4709)
  t282 = extract<31:24>(v4708)
  t283 = extract<23:16>(v4708)
  t284 = extract<15:8>(v4708)
  t285 = (v4646 - v4639)
  t286 = ((extract<31:0>(v4682) + v4708) + zext<?>(v4730))
  t287 = extract<63:56>(v4752)
  t288 = extract<55:48>(v4752)
  t289 = extract<47:40>(v4752)
  t290 = extract<39:32>(v4752)
  t291 = extract<31:24>(v4752)
  t292 = extract<23:16>(v4752)
  t293 = extract<15:8>(v4752)
  t294 = extract<63:56>(v4857)
  t295 = extract<55:48>(v4857)
  t296 = extract<47:40>(v4857)
  t297 = extract<39:32>(v4857)
  t298 = extract<31:24>(v4857)
  t299 = extract<23:16>(v4857)
  t300 = extract<15:8>(v4857)
  t301 = (v5033 - v5040)
  t302 = (extract<31:0>(v5052) & extract<31:0>(v4980))
  t303 = extract<63:56>(v5055)
  t304 = extract<55:48>(v5055)
  t305 = extract<47:40>(v5055)
  t306 = extract<39:32>(v5055)
  t307 = extract<31:24>(v5054)
  t308 = extract<23:16>(v5054)
  t309 = extract<15:8>(v5054)
  t310 = extract<63:56>(v8415)
  t311 = extract<55:48>(v8415)
  t312 = extract<47:40>(v8415)
  t313 = extract<39:32>(v8415)
  t314 = extract<31:24>(v8415)
  t315 = extract<23:16>(v8415)
  t316 = extract<15:8>(v8415)
  t317 = extract<63:56>(v9323)
  t318 = extract<55:48>(v9323)
  t319 = extract<47:40>(v9323)
  t320 = extract<39:32>(v9323)
  t321 = extract<31:24>(v9323)
  t322 = extract<23:16>(v9323)
  t323 = extract<15:8>(v9323)
  t324 = extract<63:56>(v9456)
  t325 = extract<55:48>(v9456)
  t326 = extract<47:40>(v9456)
  t327 = extract<39:32>(v9456)
  t328 = extract<31:24>(v9456)
  t329 = extract<23:16>(v9456)
  t330 = extract<15:8>(v9456)
  t331 = (v9640 - v4609)
  t332 = ((extract<31:0>(v9768) + extract<31:0>(v4655)) + zext<?>(v9777))
  t333 = extract<63:56>(v9799)
  t334 = extract<55:48>(v9799)
  t335 = extract<47:40>(v9799)
  t336 = extract<39:32>(v9799)
  t337 = extract<31:24>(v9799)
  t338 = extract<23:16>(v9799)
  t339 = extract<15:8>(v9799)
  t340 = extract<63:56>(v9914)
  t341 = extract<55:48>(v9914)
  t342 = extract<47:40>(v9914)
  t343 = extract<39:32>(v9914)
  t344 = extract<31:24>(v9914)
  t345 = extract<23:16>(v9914)
  t346 = extract<15:8>(v9914)
  t347 = extract<63:56>(v9945)
  t348 = extract<55:48>(v9945)
  t349 = extract<47:40>(v9945)
  t350 = extract<39:32>(v9945)
  t351 = extract<31:24>(v9945)
  t352 = extract<23:16>(v9945)
  t353 = extract<15:8>(v9945)
  t354 = extract<63:56>(v10365)
  t355 = extract<55:48>(v10365)
  t356 = extract<47:40>(v10365)
  t357 = extract<39:32>(v10365)
  t358 = extract<31:24>(v10365)
  t359 = extract<23:16>(v10365)
  t360 = extract<15:8>(v10365)
  t361 = extract<63:56>(v10730)
  t362 = extract<55:48>(v10730)
  t363 = extract<47:40>(v10730)
  t364 = extract<39:32>(v10730)
  t365 = extract<31:24>(v10730)
  t366 = extract<23:16>(v10730)
  t367 = extract<15:8>(v10730)
  t368 = extract<63:56>(v11096)
  t369 = extract<55:48>(v11096)
  t370 = extract<47:40>(v11096)
  t371 = extract<39:32>(v11096)
  t372 = extract<31:24>(v11096)
  t373 = extract<23:16>(v11096)
  t374 = extract<15:8>(v11096)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180908923: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181483a10: mov rbp, rsp
    rbp = v2770;

    // 0x181483a1a: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x181483a25: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x181483a31: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x181483a3d: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2398;

    // 0x181483a45: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x181483a90: mov rcx, rdx
    rcx = v2890;

    // 0x181483aa3: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x181483aba: add rax, rdx
    rax = v2957;

    // 0x181483abd: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x181483ac9: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x181483ad8: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x181483ae7: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x181483af6: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x181483b05: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x181483b23: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x181483b32: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x181483b41: mov r9, qword ptr [r12 + 0x170]
    r9 = v2411;

    // 0x181483b50: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x181483b8d: mov rdi, rcx
    rdi = v3131;

    // 0x181483b9e: mov rdx, rcx
    rdx = v3131;

    // 0x181483bb3: or r8, rax
    r8 = v3168;

    // 0x181483bc4: mov r10, rax
    r10 = v3216;

    // 0x181483bc7: mov r14, rax
    r14 = v3216;

    // 0x181483bca: xor r10, r9
    r10 = v3218;

    // 0x181483bd1: mov rcx, r10
    rcx = v3231;

    // 0x181483bd8: mov rax, r10
    rax = v3231;

    // 0x181483bef: mov r11, r14
    r11 = v3222;

    // 0x181483bf2: mov r15, r14
    r15 = v3222;

    // 0x181483bf5: xor r11, r10
    r11 = v3267;

    // 0x181483bfc: mov rcx, r11
    rcx = v3280;

    // 0x181483c03: mov r14, r11
    r14 = v3280;

    // 0x181483c25: mov r10, r15
    r10 = v3271;

    // 0x181483c28: mov r13, r15
    r13 = v3271;

    // 0x181483c32: xor r10, r9
    r10 = v3331;

    // 0x181483c39: mov rcx, r10
    rcx = v3355;

    // 0x181483c40: mov r11, r10
    r11 = v3355;

    // 0x181483c5e: mov rax, r14
    rax = v3320;

    // 0x181483c90: mov rsi, rbx
    rsi = v2833;

    // 0x181483c9d: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2831;

    // 0x181483cb4: or r15, rcx
    r15 = v3386;

    // 0x181483ccc: mov r12, r13
    r12 = v3335;

    // 0x181483ccf: xor r12, r15
    r12 = v3496;

    // 0x181483cd6: mov rcx, r12
    rcx = v3518;

    // 0x181483cdd: mov r13, r12
    r13 = v3518;

    // 0x181483d09: mov r13, rbx
    r13 = v3462;

    // 0x181483d10: imul rcx, rax
    rcx = v3588;

    // 0x181483d39: mov r12, rsi
    r12 = v3449;

    // 0x181483d58: imul r10, rsi
    r10 = v3670;

    // 0x181483d5c: mov rbx, rdi
    rbx = v3460;

    // 0x181483d72: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3051;

    // 0x181483d7d: mov r9, qword ptr [rbp - 0x140]
    r9 = v3131;

    // 0x181483da0: or rdx, rcx
    rdx = v3731;

    // 0x181483db0: mov rsi, r13
    rsi = v3586;

    // 0x181483dd6: imul rdi, rax
    rdi = v3789;

    // 0x181483dec: add rdx, rsi
    rdx = v3761;

    // 0x181483def: sub rcx, rsi
    rcx = v3841;

    // 0x181483e14: mov r11, r8
    r11 = v3882;

    // 0x181483e1a: mov r15, rbx
    r15 = v3684;

    // 0x181483e1d: add r11, r9
    r11 = v3892;

    // 0x181483e27: mov rcx, r14
    rcx = v3640;

    // 0x181483e37: mov rdx, rcx
    rdx = v3925;

    // 0x181483e45: mov rcx, r10
    rcx = v3869;

    // 0x181483e4e: mov rdi, r14
    rdi = v3640;

    // 0x181483e51: sub rdi, r10
    rdi = v3973;

    // 0x181483e5c: mov r9, r10
    r9 = v3869;

    // 0x181483e7d: or rax, rdi
    rax = v4010;

    // 0x181483e8a: mov r10, rax
    r10 = v4066;

    // 0x181483e8d: xor r10, r9
    r10 = v4073;

    // 0x181483e94: mov rcx, r10
    rcx = v4084;

    // 0x181483e9b: mov rdi, r10
    rdi = v4084;

    // 0x181483eb2: mov rbx, rax
    rbx = v4066;

    // 0x181483eb5: mov rdx, rax
    rdx = v4066;

    // 0x181483eb8: xor rbx, r10
    rbx = v4120;

    // 0x181483ebf: mov rcx, rbx
    rcx = v4133;

    // 0x181483ec6: mov rax, rbx
    rax = v4133;

    // 0x181483f01: mov r10, rdx
    r10 = v4124;

    // 0x181483f04: mov r14, rdx
    r14 = v4124;

    // 0x181483f0e: xor r10, rdi
    r10 = v4213;

    // 0x181483f15: mov rcx, r10
    rcx = v4237;

    // 0x181483f1c: mov rbx, r10
    rbx = v4237;

    // 0x181483f23: shr rbx, cl
    rbx = v4252;

    // 0x181483f2d: mov rdx, rax
    rdx = v4173;

    // 0x181483f50: or r9, rax
    r9 = v4299;

    // 0x181483f61: mov r10, r14
    r10 = v4217;

    // 0x181483f64: xor r10, r9
    r10 = v4333;

    // 0x181483f6b: mov rcx, r10
    rcx = v4344;

    // 0x181483f72: mov rbx, r10
    rbx = v4344;

    // 0x181483fa4: mov rax, rcx
    rax = v4415;

    // 0x181483fbf: mov rdi, r13
    rdi = v3586;

    // 0x181483fd2: imul r11, rax
    r11 = v3902;

    // 0x181483fdc: imul r9, qword ptr [rbp - 0x38]
    r9 = v4467;

    // 0x181483ff1: mov rdx, r15
    rdx = v3900;

    // 0x18148403d: mov r10, qword ptr [rbp - 0x30]
    r10 = v2875;

    // 0x18148404f: mov r14, qword ptr [rbp - 0x88]
    r14 = v3064;

    // 0x181484056: mov rcx, r14
    rcx = v4605;

    // 0x181484059: and rcx, r12
    rcx = t1;

    // 0x18148405c: mov r15, rcx
    r15 = v4609;

    // 0x181484066: imul rax, qword ptr [rbp - 0x148]
    rax = t2;

    // 0x18148406e: mov rbx, qword ptr [rbp - 0x98]
    rbx = v3051;

    // 0x181484075: lea rcx, [r14 + rbx]
    rcx = t3;

    // 0x181484079: lea rdx, [rax + rcx]
    rdx = t4;

    // 0x18148407d: and rcx, r12
    rcx = t5;

    // 0x181484080: and rdx, r12
    rdx = t6;

    // 0x181484083: mov r12, r14
    r12 = v4605;

    // 0x181484086: shr r12, 0x29
    r12 = t7;

    // 0x181484091: mov r14, rbx
    r14 = v4633;

    // 0x181484098: shr rax, 0x29
    rax = t8;

    // 0x1814840a6: adc r14d, r12d
    r14 = t9;

    // 0x1814840b3: adc eax, r14d
    rax = t10;

    // 0x1814840b6: shl rax, 0x29
    rax = t11;

    // 0x1814840ba: or rax, rdx
    rax = t12;

    // 0x1814840c7: mov r15, rax
    r15 = v4752;

    // 0x1814840ca: xor r15, r14
    r15 = t13;

    // 0x1814840cd: imul r15, r14
    r15 = t14;

    // 0x1814840d1: mov rcx, r15
    rcx = v4770;

    // 0x1814840d4: shr rcx, 0x3c
    rcx = t15;

    // 0x1814840d8: mov rbx, r15
    rbx = v4770;

    // 0x1814840db: shr rbx, 0x20
    rbx = t16;

    // 0x1814840df: shr rbx, cl
    rbx = t17;

    // 0x1814840e2: xor rbx, r15
    rbx = t18;

    // 0x1814840e5: imul rbx, r14
    rbx = t19;

    // 0x1814840f3: mov r15, rax
    r15 = v4752;

    // 0x1814840f6: xor r15, r14
    r15 = t20;

    // 0x1814840f9: imul r15, r14
    r15 = t21;

    // 0x1814840fd: mov rcx, r15
    rcx = v4821;

    // 0x181484100: shr rcx, 0x3c
    rcx = t22;

    // 0x181484104: mov rdx, r15
    rdx = v4821;

    // 0x181484107: shr rdx, 0x20
    rdx = t23;

    // 0x18148410b: shr rdx, cl
    rdx = t24;

    // 0x18148410e: xor rdx, r15
    rdx = t25;

    // 0x181484111: imul rdx, r14
    rdx = t26;

    // 0x181484115: xor rbx, rdx
    rbx = t27;

    // 0x181484122: xor r14, rbx
    r14 = t28;

    // 0x181484136: mov r15, rax
    r15 = v4752;

    // 0x181484139: xor r15, rbx
    r15 = t29;

    // 0x18148413c: imul r15, rbx
    r15 = t30;

    // 0x181484140: mov rcx, r15
    rcx = v4899;

    // 0x181484143: shr rcx, 0x3c
    rcx = t31;

    // 0x181484147: mov r12, r15
    r12 = v4899;

    // 0x18148414a: shr r12, 0x20
    r12 = t32;

    // 0x18148414e: shr r12, cl
    r12 = t33;

    // 0x181484151: xor r12, r15
    r12 = t34;

    // 0x181484154: imul r12, rbx
    r12 = t35;

    // 0x181484158: xor r12, rdx
    r12 = t36;

    // 0x18148416c: xor rcx, r12
    rcx = t37;

    // 0x181484171: or rcx, r14
    rcx = t38;

    // 0x181484174: sete bl
    rbx = t39;

    // 0x181484181: mov r15, rax
    r15 = v4752;

    // 0x181484184: xor r15, r14
    r15 = t40;

    // 0x181484187: imul r15, r14
    r15 = t41;

    // 0x18148418b: mov rcx, r15
    rcx = v4993;

    // 0x18148418e: shr rcx, 0x3c
    rcx = t42;

    // 0x181484192: mov r12, r15
    r12 = v4993;

    // 0x181484195: shr r12, 0x20
    r12 = t43;

    // 0x181484199: shr r12, cl
    r12 = t44;

    // 0x18148419c: xor r12, r15
    r12 = t45;

    // 0x18148419f: imul r12, r14
    r12 = t46;

    // 0x1814841a3: xor r12, rdx
    r12 = t47;

    // 0x1814841b8: sete al
    rax = t48;

    // 0x1814841bb: and eax, ebx
    rax = t49;

    // 0x1814841c1: imul r9, rax
    r9 = t50;

    // 0x1814841c8: sub r8, rdi
    r8 = v5077;

    // 0x1814841cb: add r8, r9
    r8 = t51;

    // 0x1814841ce: sub r8, r11
    r8 = t52;

    // 0x1814841d1: mov rax, qword ptr [rbp - 0x50]
    rax = v2831;

    // 0x1814841db: add rsi, rdi
    rsi = v5119;

    // 0x1814841e3: add rsi, r8
    rsi = v5127;

    // 0x1814841fe: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3636;

    // 0x181484216: mov r15, qword ptr [rbp - 0x28]
    r15 = v4415;

    // 0x18148421a: imul rax, r15
    rax = v5172;

    // 0x181484233: mov rsi, rcx
    rsi = v5190;

    // 0x181484243: mov rbx, r10
    rbx = v4597;

    // 0x181484259: mov rsi, r12
    rsi = v5149;

    // 0x181484273: mov rdi, qword ptr [rbp - 0x120]
    rdi = v3640;

    // 0x18148427a: sub rdi, r12
    rdi = v5302;

    // 0x18148427d: mov r8, r12
    r8 = v5149;

    // 0x18148428b: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3983;

    // 0x1814842a0: or rdx, rdi
    rdx = v5321;

    // 0x1814842af: mov rcx, rdx
    rcx = v5395;

    // 0x1814842ba: mov rsi, rdx
    rsi = v5395;

    // 0x1814842d2: add r8, rdi
    r8 = v5431;

    // 0x1814842dc: mov r9, rdi
    r9 = v5447;

    // 0x1814842e3: add rdi, r8
    rdi = v5439;

    // 0x1814842f8: mov r8, rsi
    r8 = v5479;

    // 0x1814842ff: add rsi, rdx
    rsi = v5475;

    // 0x181484302: add rsi, rdi
    rsi = v5460;

    // 0x181484310: add r8, r11
    r8 = v5508;

    // 0x18148433c: mov rax, rdi
    rax = v5565;

    // 0x18148436c: or rax, rdx
    rax = v5579;

    // 0x18148437d: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3636;

    // 0x1814843ae: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3586;

    // 0x1814843b5: mov rsi, rcx
    rsi = v5745;

    // 0x1814843c8: imul r9, qword ptr [rbp - 0x38]
    r9 = v5759;

    // 0x1814843da: imul rdx, r15
    rdx = v5728;

    // 0x1814843f9: mov r10, rbx
    r10 = v5238;

    // 0x181484400: mov r8, r12
    r8 = v5149;

    // 0x18148442f: add r11, r8
    r11 = v5881;

    // 0x181484435: sub rcx, rsi
    rcx = v5897;

    // 0x181484445: imul r11, qword ptr [rbp - 0x10]
    r11 = t53;

    // 0x18148444a: add r8, r11
    r8 = t54;

    // 0x181484454: add rax, rsi
    rax = v5943;

    // 0x18148445c: add rax, r8
    rax = v5951;

    // 0x181484470: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3636;

    // 0x181484488: imul rdx, r15
    rdx = v6003;

    // 0x181484496: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5190;

    // 0x18148449d: mov r12, rdi
    r12 = v5565;

    // 0x1814844b5: mov r8, rdi
    r8 = v5565;

    // 0x1814844bb: mov rax, r8
    rax = v6086;

    // 0x1814844cb: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5534;

    // 0x1814844cf: add rdx, r8
    rdx = v6086;

    // 0x1814844dd: mov r9, rdx
    r9 = v6106;

    // 0x1814844fb: mov rcx, qword ptr [rbp - 0x78]
    rcx = v5637;

    // 0x181484517: or r10, r9
    r10 = v6138;

    // 0x18148451a: mov rcx, r10
    rcx = v6208;

    // 0x18148452c: and rdx, rbx
    rdx = v6095;

    // 0x181484550: mov r8, r13
    r8 = v5620;

    // 0x181484557: or r8, rdi
    r8 = v5565;

    // 0x18148457b: mov rdi, r8
    rdi = v6356;

    // 0x18148457e: xor rdi, rax
    rdi = v6363;

    // 0x181484585: mov rcx, rdi
    rcx = v6374;

    // 0x18148458c: mov r9, rdi
    r9 = v6374;

    // 0x1814845ac: mov rdi, r8
    rdi = v6356;

    // 0x1814845af: xor rdi, rdx
    rdi = v6428;

    // 0x1814845b6: mov rcx, rdi
    rcx = v6439;

    // 0x1814845bd: mov rax, rdi
    rax = v6439;

    // 0x1814845db: mov rsi, r8
    rsi = v6356;

    // 0x1814845de: xor rsi, r15
    rsi = v6486;

    // 0x1814845e5: mov rcx, rsi
    rcx = v6497;

    // 0x1814845ec: mov rdx, rsi
    rdx = v6497;

    // 0x181484617: xor r8, rax
    r8 = v6553;

    // 0x18148461e: mov rcx, r8
    rcx = v6562;

    // 0x181484625: mov rsi, r8
    rsi = v6562;

    // 0x181484674: add rcx, qword ptr [rbp - 0x20]
    rcx = v6666;

    // 0x18148467f: mov r14, qword ptr [rbp - 0x150]
    r14 = v6217;

    // 0x18148468a: mov rdi, qword ptr [rbp - 0x70]
    rdi = v5680;

    // 0x18148468e: add r14, rdi
    r14 = v6691;

    // 0x1814846b3: mov rcx, rax
    rcx = v6726;

    // 0x1814846b6: mov rdx, qword ptr [rbp - 0x160]
    rdx = v6086;

    // 0x1814846bd: sub rcx, rdx
    rcx = v6728;

    // 0x1814846ed: mov rax, qword ptr [rbp - 0xa8]
    rax = v5219;

    // 0x1814846f4: mov rcx, qword ptr [rbp - 0x170]
    rcx = v5240;

    // 0x18148471c: mov rdi, r10
    rdi = v6208;

    // 0x18148471f: xor rdi, rax
    rdi = v6883;

    // 0x181484726: mov rcx, rdi
    rcx = v6894;

    // 0x18148472d: mov rdx, rdi
    rdx = v6894;

    // 0x181484734: shr rdx, cl
    rdx = v6909;

    // 0x18148474e: mov r8, r10
    r8 = v6208;

    // 0x181484751: xor r8, rdi
    r8 = v6948;

    // 0x181484758: mov rcx, r8
    rcx = v6959;

    // 0x18148475f: mov rax, r8
    rax = v6959;

    // 0x18148477d: mov r9, r10
    r9 = v6208;

    // 0x181484780: xor r9, r8
    r9 = v7006;

    // 0x181484787: mov rcx, r9
    rcx = v7017;

    // 0x18148478e: mov rdi, r9
    rdi = v7017;

    // 0x1814847b9: xor r10, rdx
    r10 = v7073;

    // 0x1814847c0: mov rcx, r10
    rcx = v7082;

    // 0x1814847c7: mov r8, r10
    r8 = v7082;

    // 0x181484825: add rsi, r14
    rsi = v6693;

    // 0x181484828: mov rcx, rsi
    rcx = v7218;

    // 0x181484848: mov rsi, r8
    rsi = v7255;

    // 0x18148484f: add rsi, rdx
    rsi = v7251;

    // 0x18148489f: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v5963;

    // 0x1814848ae: or r8, rcx
    r8 = v7278;

    // 0x1814848b8: mov rcx, qword ptr [rbp - 0x168]
    rcx = v6015;

    // 0x1814848bf: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6069;

    // 0x1814848d1: mov rsi, rax
    rsi = v7383;

    // 0x1814848d4: mov r10, rax
    r10 = v7383;

    // 0x1814848d7: xor rsi, rdx
    rsi = v7425;

    // 0x1814848de: mov rcx, rsi
    rcx = v7438;

    // 0x1814848e5: mov r8, rsi
    r8 = v7438;

    // 0x1814848f9: mov r9, rax
    r9 = v7383;

    // 0x1814848fc: xor r9, rdi
    r9 = v7467;

    // 0x181484903: mov rcx, r9
    rcx = v7478;

    // 0x18148490a: mov rax, r9
    rax = v7478;

    // 0x18148492c: mov rdi, r10
    rdi = v7429;

    // 0x18148492f: xor rdi, rsi
    rdi = v7529;

    // 0x181484936: mov rcx, rdi
    rcx = v7540;

    // 0x18148493d: mov rdx, rdi
    rdx = v7540;

    // 0x18148495b: mov rdi, r10
    rdi = v7429;

    // 0x181484962: xor rdi, rsi
    rdi = v7587;

    // 0x181484969: mov rcx, rdi
    rcx = v7609;

    // 0x181484970: mov r9, rdi
    r9 = v7609;

    // 0x181484977: shr r9, cl
    r9 = v7624;

    // 0x1814849c4: mov r9, r10
    r9 = v7429;

    // 0x1814849c7: xor r9, rdi
    r9 = v7718;

    // 0x1814849ce: mov rcx, r9
    rcx = v7729;

    // 0x1814849d5: mov r10, r9
    r10 = v7729;

    // 0x181484a00: mov r8, rax
    r8 = v7790;

    // 0x181484a11: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4124;

    // 0x181484a18: xor rdx, rax
    rdx = v7810;

    // 0x181484a1f: mov rcx, rdx
    rcx = v7821;

    // 0x181484a26: mov rdi, rdx
    rdi = v7821;

    // 0x181484a2d: shr rdi, cl
    rdi = v7836;

    // 0x181484a42: sub rdi, rsi
    rdi = v7861;

    // 0x181484a52: imul r8, qword ptr [rbp - 0x28]
    r8 = v7882;

    // 0x181484a57: add r8, rsi
    r8 = v7890;

    // 0x181484a64: mov rax, qword ptr [rbp - 0x48]
    rax = v5149;

    // 0x181484a68: mov r9, rax
    r9 = v7904;

    // 0x181484a6b: xor r9, rsi
    r9 = v7902;

    // 0x181484a72: mov rcx, r9
    rcx = v7915;

    // 0x181484a79: mov rdi, r9
    rdi = v7915;

    // 0x181484a8d: mov r11, rax
    r11 = v7904;

    // 0x181484a90: mov rdx, rax
    rdx = v7904;

    // 0x181484a93: xor r11, r10
    r11 = v7944;

    // 0x181484a9a: mov rcx, r11
    rcx = v7957;

    // 0x181484aa1: mov rax, r11
    rax = v7957;

    // 0x181484ad3: mov r9, rdx
    r9 = v7948;

    // 0x181484ad6: xor r9, rdi
    r9 = v8024;

    // 0x181484add: mov rcx, r9
    rcx = v8035;

    // 0x181484ae4: mov r10, r9
    r10 = v8035;

    // 0x181484b0f: mov r10, rdx
    r10 = v7948;

    // 0x181484b12: xor r10, rdi
    r10 = v8091;

    // 0x181484b19: mov rcx, r10
    rcx = v8102;

    // 0x181484b20: mov r11, r10
    r11 = v8102;

    // 0x181484b44: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2875;

    // 0x181484b4a: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3636;

    // 0x181484b78: mov r10, rax
    r10 = v8223;

    // 0x181484b8c: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3271;

    // 0x181484b93: xor rsi, rax
    rsi = v8243;

    // 0x181484b9a: mov rcx, rsi
    rcx = v8254;

    // 0x181484ba1: mov r9, rsi
    r9 = v8254;

    // 0x181484ba8: shr r9, cl
    r9 = v8269;

    // 0x181484bc0: mov rax, r9
    rax = v8294;

    // 0x181484bc6: sub rax, r11
    rax = v8314;

    // 0x181484be8: sub r12, r15
    r12 = v8346;

    // 0x181484bf8: mov r10, qword ptr [rbp - 0xc8]
    r10 = v4752;

    // 0x181484bff: xor r10, rax
    r10 = t55;

    // 0x181484c02: imul r10, rax
    r10 = t56;

    // 0x181484c06: mov rcx, r10
    rcx = v8375;

    // 0x181484c09: shr rcx, 0x3c
    rcx = t57;

    // 0x181484c0d: mov rbx, r10
    rbx = v8375;

    // 0x181484c10: shr rbx, 0x20
    rbx = t58;

    // 0x181484c14: shr rbx, cl
    rbx = t59;

    // 0x181484c17: xor rbx, r10
    rbx = t60;

    // 0x181484c1a: imul rbx, rax
    rbx = t61;

    // 0x181484c1e: xor rbx, qword ptr [rbp - 0xc0]
    rbx = t62;

    // 0x181484c2e: mov r9, qword ptr [rbp - 0x68]
    r9 = v3638;

    // 0x181484c40: mov rax, rbx
    rax = v8415;

    // 0x181484c43: sub rax, r8
    rax = t63;

    // 0x181484c46: sub rax, r11
    rax = v8463;

    // 0x181484c49: sub rax, rdi
    rax = v8471;

    // 0x181484c4c: sub rax, r12
    rax = v8479;

    // 0x181484c59: mov rsi, qword ptr [rbp - 0x128]
    rsi = v3090;

    // 0x181484c60: mov r13, rsi
    r13 = v8497;

    // 0x181484c63: xor r13, r14
    r13 = v8495;

    // 0x181484c6a: mov rcx, r13
    rcx = v8508;

    // 0x181484c71: mov r10, r13
    r10 = v8508;

    // 0x181484c85: add rbx, rax
    rbx = t64;

    // 0x181484c99: mov r13, rsi
    r13 = v8497;

    // 0x181484c9c: xor r13, r14
    r13 = v8558;

    // 0x181484ca3: mov rcx, r13
    rcx = v8569;

    // 0x181484caa: mov rdx, r13
    rdx = v8569;

    // 0x181484cc8: mov rax, rsi
    rax = v8497;

    // 0x181484ccb: xor rax, r14
    rax = v8616;

    // 0x181484cd2: mov rcx, rax
    rcx = v8627;

    // 0x181484cd9: mov r13, rax
    r13 = v8627;

    // 0x181484d07: mov r10, qword ptr [rbp - 0x10]
    r10 = v5055;

    // 0x181484d29: mov r14, rsi
    r14 = v8497;

    // 0x181484d2c: xor r14, r10
    r14 = v8732;

    // 0x181484d33: mov rcx, r14
    rcx = v8743;

    // 0x181484d3a: mov r13, r14
    r13 = v8743;

    // 0x181484d75: mov r13, rsi
    r13 = v8497;

    // 0x181484d78: xor r13, rax
    r13 = v8813;

    // 0x181484d7f: mov rcx, r13
    rcx = v8824;

    // 0x181484d86: mov rsi, r13
    rsi = v8824;

    // 0x181484d9e: mov rax, rsi
    rax = v8864;

    // 0x181484da4: sub rax, r11
    rax = v8884;

    // 0x181484da7: sub rax, rdi
    rax = v8892;

    // 0x181484daa: sub rax, r12
    rax = v8900;

    // 0x181484dad: sub rax, rbx
    rax = v8908;

    // 0x181484dc4: add r8, r15
    r8 = v8934;

    // 0x181484dc7: add r8, r12
    r8 = v8942;

    // 0x181484dca: add r8, rbx
    r8 = v8950;

    // 0x181484dde: add rax, rcx
    rax = v8968;

    // 0x181484de1: mov rsi, rax
    rsi = v8980;

    // 0x181484deb: mov rax, qword ptr [rbp - 0xe8]
    rax = v2805;

    // 0x181484df2: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5377;

    // 0x181484df6: sub rax, rdx
    rax = v9001;

    // 0x181484df9: mov rdi, qword ptr [rbp - 0x30]
    rdi = v8444;

    // 0x181484dfd: mov r14, rdi
    r14 = v9013;

    // 0x181484e00: mov r12, qword ptr [rbp - 0x60]
    r12 = v8188;

    // 0x181484e04: or r14, r12
    r14 = v9017;

    // 0x181484e0e: or r14, r9
    r14 = v8806;

    // 0x181484e15: mov r11, qword ptr [rbp - 0xb0]
    r11 = v8223;

    // 0x181484e1c: or r14, r11
    r14 = v9055;

    // 0x181484e26: mov rcx, qword ptr [rbp - 0x180]
    rcx = v4393;

    // 0x181484e2d: or rcx, qword ptr [rbp - 0xe0]
    rcx = v4299;

    // 0x181484e45: or r8, qword ptr [rbp - 0xf8]
    r8 = v4200;

    // 0x181484e4c: mov rcx, qword ptr [rbp - 0x10]
    rcx = v8694;

    // 0x181484e50: or r8, rcx
    r8 = v9106;

    // 0x181484e53: or r8, r14
    r8 = v9057;

    // 0x181484e61: add rax, rdx
    rax = v9003;

    // 0x181484e64: mov rbx, qword ptr [rbp - 0x130]
    rbx = v2673;

    // 0x181484e72: mov r10, qword ptr [rbp - 0x1a8]
    r10 = v2818;

    // 0x181484e79: mov r15, qword ptr [rbp - 0x20]
    r15 = v7429;

    // 0x181484e7d: sub r10, r15
    r10 = v9169;

    // 0x181484e80: mov r8, qword ptr [rbp - 0x28]
    r8 = v4415;

    // 0x181484e84: mov rdx, r8
    rdx = v9181;

    // 0x181484e87: mov r13, qword ptr [rbp - 0x18]
    r13 = v7790;

    // 0x181484e8b: or rdx, r13
    rdx = v9183;

    // 0x181484e8e: imul rdx, r10
    rdx = v9173;

    // 0x181484e92: lea rsi, [r15 + rdx]
    rsi = v9194;

    // 0x181484e96: mov rax, qword ptr [rbp - 0x48]
    rax = v5149;

    // 0x181484e9a: sub rax, rsi
    rax = t65;

    // 0x181484ea1: mov r14, r12
    r14 = v9017;

    // 0x181484ea4: add rdx, rax
    rdx = v9194;

    // 0x181484ea7: sub r10, rdx
    r10 = t66;

    // 0x181484eaa: mov rdx, qword ptr [rbp - 0x90]
    rdx = v2999;

    // 0x181484eb1: sub rdx, rsi
    rdx = t67;

    // 0x181484eb4: sub rdx, rax
    rdx = v9234;

    // 0x181484eb7: add rax, rsi
    rax = v9198;

    // 0x181484eba: mov rsi, r10
    rsi = v9224;

    // 0x181484ec1: sub rdx, rsi
    rdx = v9242;

    // 0x181484ec4: sub r10, rsi
    r10 = v9224;

    // 0x181484ec7: add rax, rsi
    rax = v9250;

    // 0x181484ece: sub r10, rdx
    r10 = v9272;

    // 0x181484ed1: add rax, rdx
    rax = v9280;

    // 0x181484ed4: mov rdx, rcx
    rdx = v9106;

    // 0x181484ed7: or rdx, r9
    rdx = v8806;

    // 0x181484ede: mov rcx, rdx
    rcx = v9310;

    // 0x181484ee1: add rax, r10
    rax = v9300;

    // 0x181484ee8: mov r10, qword ptr [rbp - 0x1b0]
    r10 = v2973;

    // 0x181484eef: mov rax, qword ptr [rbp - 0x98]
    rax = v3051;

    // 0x181484ef6: sub r10, rax
    r10 = t68;

    // 0x181484ef9: mov r12, r13
    r12 = v9185;

    // 0x181484f0e: add rax, r12
    rax = v9344;

    // 0x181484f11: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2831;

    // 0x181484f1b: mov rdx, r15
    rdx = v9171;

    // 0x181484f21: imul rdx, r8
    rdx = v9397;

    // 0x181484f25: mov r15, r8
    r15 = v9181;

    // 0x181484f2b: mov r8, rsi
    r8 = v9411;

    // 0x181484f3b: add r12, rdx
    r12 = v9405;

    // 0x181484f3e: sub r10, r12
    r10 = t69;

    // 0x181484f41: mov r8, qword ptr [rbp - 0xf0]
    r8 = v4709;

    // 0x181484f48: shl r8, 0x29
    r8 = t70;

    // 0x181484f4c: add r8, qword ptr [rbp - 0x188]
    r8 = t71;

    // 0x181484f5a: sub r8, rax
    r8 = t72;

    // 0x181484f60: sub r8, rdx
    r8 = t73;

    // 0x181484f63: mov r9, r14
    r9 = v9214;

    // 0x181484f6a: add rax, rsi
    rax = v9501;

    // 0x181484f6d: sub r10, rsi
    r10 = v9439;

    // 0x181484f70: sub r8, rsi
    r8 = v9491;

    // 0x181484f73: mov rdx, r10
    rdx = v9513;

    // 0x181484f7a: add rax, rdx
    rax = v9531;

    // 0x181484f7d: sub r8, rdx
    r8 = v9521;

    // 0x181484f80: sub r10, rdx
    r10 = v9513;

    // 0x181484f87: mov r14, rdi
    r14 = v9013;

    // 0x181484f8a: add rax, r8
    rax = v9559;

    // 0x181484f8d: sub r10, r8
    r10 = v9551;

    // 0x181484f94: mov rbx, rcx
    rbx = v9321;

    // 0x181484f9b: add r10, rax
    r10 = v9565;

    // 0x181484f9e: mov r13, qword ptr [rbp - 0x130]
    r13 = v2673;

    // 0x181484fa9: mov r8, qword ptr [rbp - 0x138]
    r8 = v3077;

    // 0x181484fb0: mov rax, qword ptr [rbp - 0x88]
    rax = v3064;

    // 0x181484fb7: add rax, r8
    rax = t74;

    // 0x181484fc4: and rax, rcx
    rax = t75;

    // 0x181484fc7: mov r12, rax
    r12 = v9633;

    // 0x181484fca: mov r10, qword ptr [rbp - 0x1b8]
    r10 = v2986;

    // 0x181484fd1: mov rdx, qword ptr [rbp - 0x48]
    rdx = v5149;

    // 0x181484fd5: sub r10, rdx
    r10 = v9642;

    // 0x181484fd8: mov rax, qword ptr [rbp - 0x18]
    rax = v7790;

    // 0x181484fe0: mov rcx, qword ptr [rbp - 0x178]
    rcx = v5274;

    // 0x181484fe7: sub rcx, rax
    rcx = v9660;

    // 0x181484fea: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v7392;

    // 0x181484ff1: add rdi, rcx
    rdi = v9670;

    // 0x181484ff4: imul rdi, r15
    rdi = v9672;

    // 0x181484ff8: add rax, rdi
    rax = v9680;

    // 0x181484ffb: sub r10, rax
    r10 = t76;

    // 0x181484ffe: add rdx, rax
    rdx = v9684;

    // 0x181485001: mov rax, qword ptr [rbp - 0x1a0]
    rax = v3869;

    // 0x181485008: add rax, rcx
    rax = v9662;

    // 0x18148500e: mov r15, rdi
    r15 = v9680;

    // 0x181485015: add rdx, rax
    rdx = v9700;

    // 0x181485018: sub r10, rax
    r10 = v9692;

    // 0x18148501b: mov rdi, rax
    rdi = v9728;

    // 0x18148501e: mov rsi, r10
    rsi = v9740;

    // 0x181485021: mov rax, r10
    rax = v9740;

    // 0x181485028: add rdx, rsi
    rdx = v9732;

    // 0x18148502b: mov r9, r8
    r9 = v9619;

    // 0x18148502e: shr r9, 0x29
    r9 = t77;

    // 0x181485039: adc r9d, dword ptr [rbp - 0x190]
    r9 = t78;

    // 0x181485040: shl r9, 0x29
    r9 = t79;

    // 0x181485044: or r9, r12
    r9 = t80;

    // 0x18148504b: add rcx, r9
    rcx = v9799;

    // 0x18148504e: sub rcx, r15
    rcx = t81;

    // 0x181485051: sub rcx, rdi
    rcx = v9825;

    // 0x181485054: sub rcx, rsi
    rcx = v9833;

    // 0x181485057: sub rax, rsi
    rax = v9752;

    // 0x18148505e: add rdx, rcx
    rdx = v9758;

    // 0x181485061: sub rax, rcx
    rax = v9849;

    // 0x181485068: add rax, rdx
    rax = v9861;

    // 0x18148507c: mov rax, qword ptr [rbp - 0x90]
    rax = v2999;

    // 0x181485083: imul rdx, rax
    rdx = t82;

    // 0x181485087: mov rsi, qword ptr [rbp - 0x38]
    rsi = v8806;

    // 0x18148508f: add rdx, rax
    rdx = v9902;

    // 0x1814850a3: mov rbx, qword ptr [rbp - 0x1c0]
    rbx = v3012;

    // 0x1814850aa: imul rdx, rbx
    rdx = t83;

    // 0x1814850b2: add rdx, rbx
    rdx = v9935;

    // 0x1814850bc: mov r9, r13
    r9 = v9606;

    // 0x1814850bf: mov r10, qword ptr [rbp - 0xc0]
    r10 = v9019;

    // 0x1814850c6: mov rax, qword ptr [rbp - 0xe0]
    rax = v9086;

    // 0x1814850cd: or r10, rax
    r10 = v9968;

    // 0x1814850d2: mov rax, qword ptr [rbp - 0x1c8]
    rax = v3025;

    // 0x1814850d9: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3640;

    // 0x1814850e0: sub rax, rcx
    rax = v9979;

    // 0x1814850ed: mov rsi, qword ptr [rbp - 0x18]
    rsi = v7790;

    // 0x18148512c: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3636;

    // 0x181485137: sub r8, r15
    r8 = v10051;

    // 0x181485147: imul r13, qword ptr [rbp - 0x28]
    r13 = v10070;

    // 0x18148514c: add rsi, r13
    rsi = v10078;

    // 0x18148514f: sub rax, rsi
    rax = t84;

    // 0x181485152: mov rsi, qword ptr [rbp - 0x20]
    rsi = v7429;

    // 0x181485156: sub rsi, r15
    rsi = v10098;

    // 0x181485159: sub rbx, r15
    rbx = v9935;

    // 0x18148515c: lea r8, [r15 + r13]
    r8 = v10078;

    // 0x181485163: mov r15, rbx
    r15 = v10108;

    // 0x181485166: sub r15, r13
    r15 = t85;

    // 0x181485169: mov rdx, qword ptr [rbp - 0x60]
    rdx = v8188;

    // 0x181485171: add r8, rsi
    r8 = v10116;

    // 0x181485174: sub rax, rsi
    rax = v10090;

    // 0x181485177: sub r15, rsi
    r15 = v10128;

    // 0x18148517a: mov rsi, rax
    rsi = v10150;

    // 0x181485181: add r8, rsi
    r8 = v10142;

    // 0x181485184: sub r15, rsi
    r15 = v10158;

    // 0x181485187: sub rax, rsi
    rax = v10150;

    // 0x18148518a: mov rbx, qword ptr [rbp - 0x30]
    rbx = v8444;

    // 0x181485192: add r8, r15
    r8 = v10172;

    // 0x181485195: sub rax, r15
    rax = v10188;

    // 0x18148519d: add rax, r8
    rax = v10202;

    // 0x1814851a7: mov rax, qword ptr [rbp - 0x148]
    rax = v3038;

    // 0x1814851ae: mov rsi, rcx
    rsi = v9981;

    // 0x1814851b1: sub rax, rcx
    rax = v10241;

    // 0x1814851b4: mov rcx, qword ptr [rbp - 0x10]
    rcx = v8694;

    // 0x1814851b8: mov r8, qword ptr [rbp - 0xb8]
    r8 = v9057;

    // 0x1814851bf: or r8, rcx
    r8 = v10253;

    // 0x1814851c2: or r8, r14
    r8 = v10002;

    // 0x1814851c9: add r8, rsi
    r8 = v10243;

    // 0x1814851dc: mov rax, qword ptr [rbp - 0x98]
    rax = v3051;

    // 0x1814851e3: mov r8, qword ptr [rbp - 0xf0]
    r8 = v9456;

    // 0x1814851ea: sub rax, r8
    rax = t86;

    // 0x1814851f4: or rsi, rcx
    rsi = v10319;

    // 0x1814851f7: imul rsi, rax
    rsi = v10309;

    // 0x181485205: imul rdi, r8
    rdi = t87;

    // 0x181485209: add r8, rsi
    r8 = t88;

    // 0x18148520c: sub rdi, rsi
    rdi = t89;

    // 0x18148520f: mov r14, qword ptr [rbp - 0x38]
    r14 = v8806;

    // 0x181485217: add rdi, r8
    rdi = v10343;

    // 0x181485221: mov r8, r9
    r8 = v9964;

    // 0x181485224: or r10, qword ptr [rbp - 0xf8]
    r10 = v4200;

    // 0x18148524d: add rdi, r12
    rdi = v10411;

    // 0x181485250: imul rdi, qword ptr [rbp - 0x28]
    rdi = v10413;

    // 0x181485255: or r10, r11
    r10 = v9055;

    // 0x181485270: sub r12, r9
    r12 = v10436;

    // 0x181485284: or r11, rdx
    r11 = v10136;

    // 0x181485287: or r11, qword ptr [rbp - 0x88]
    r11 = v10002;

    // 0x18148528e: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3077;

    // 0x181485295: mov rax, qword ptr [rbp - 0x140]
    rax = v3131;

    // 0x18148529c: sub rdx, rax
    rdx = v10494;

    // 0x1814852a3: add r11, rax
    r11 = v10496;

    // 0x1814852b0: mov rax, qword ptr [rbp - 0x50]
    rax = v9799;

    // 0x1814852b4: imul rdx, rax
    rdx = t90;

    // 0x1814852b8: sub rax, r11
    rax = v10520;

    // 0x1814852bf: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7429;

    // 0x1814852c3: sub rcx, r11
    rcx = v10538;

    // 0x1814852c6: sub rcx, rax
    rcx = v10540;

    // 0x1814852c9: sub rdx, r11
    rdx = v10522;

    // 0x1814852cc: sub rdx, rax
    rdx = v10556;

    // 0x1814852cf: add rax, r11
    rax = v10510;

    // 0x1814852d2: mov rsi, qword ptr [rbp - 0x10]
    rsi = v8694;

    // 0x1814852da: sub rdx, rcx
    rdx = v10564;

    // 0x1814852dd: add rax, rcx
    rax = v10582;

    // 0x1814852e4: add rax, rdx
    rax = v10602;

    // 0x1814852ee: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3090;

    // 0x1814852f5: mov rax, qword ptr [rbp - 0x80]
    rax = v6306;

    // 0x1814852f9: sub rdx, rax
    rdx = v10625;

    // 0x181485300: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5149;

    // 0x181485304: sub rcx, rax
    rcx = v10641;

    // 0x181485307: add rax, r10
    rax = v10637;

    // 0x18148530a: sub rcx, r10
    rcx = v10643;

    // 0x18148530d: sub rdx, r10
    rdx = v10629;

    // 0x181485314: add rax, rcx
    rax = v10675;

    // 0x181485317: sub rdx, rcx
    rdx = v10667;

    // 0x18148531e: add rdx, rax
    rdx = v10679;

    // 0x181485332: mov rcx, qword ptr [rbp - 0x1d0]
    rcx = v3103;

    // 0x181485339: imul rax, rcx
    rax = t91;

    // 0x181485341: add rax, rcx
    rax = v10720;

    // 0x18148534b: mov rax, qword ptr [rbp - 0x1d8]
    rax = v3116;

    // 0x181485352: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5680;

    // 0x181485361: add rax, rcx
    rax = v10751;

    // 0x18148536b: mov r10, r8
    r10 = v10384;

    // 0x181485378: add rax, qword ptr [rbp - 0xd8]
    rax = t92;

    // 0x181485389: mov rdx, qword ptr [rbp - 0x100]
    rdx = v2792;

    // 0x181485393: sub rdx, r13
    rdx = v10798;

    // 0x181485396: add rax, rdx
    rax = t93;

    // 0x1814853a1: sub rdx, rax
    rdx = v10828;

    // 0x1814853b5: add rax, r13
    rax = v10432;

    // 0x1814853c2: add rdx, rax
    rdx = v10866;

    // 0x1814853c5: add rdx, r8
    rdx = v10868;

    // 0x1814853da: mov r8, qword ptr [rbp - 0x90]
    r8 = v10022;

    // 0x1814853e1: add r8, qword ptr [rbp - 0x1e0]
    r8 = v2929;

    // 0x1814853e8: sub r12, r15
    r12 = v10458;

    // 0x1814853fc: sub r12, rax
    r12 = v10924;

    // 0x181485414: add rdi, r9
    rdi = v10968;

    // 0x181485417: add rdi, r15
    rdi = v10976;

    // 0x18148541a: add rdi, rax
    rdi = v10984;

    // 0x18148541d: add rdi, rcx
    rdi = v10992;

    // 0x181485434: mov r12, r10
    r12 = v10784;

    // 0x18148543e: pop rbp
    rbp = v2057;

    // 0x1803f75cf: mov rsp, r12
    rsp = v11026;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v9137;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v9323;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v9598;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v9881;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v9914;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v9945;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v10222;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v10275;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v10365;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v10606;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v10699;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v10730;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v10765;

    // 0x180005711: mov rax, rcx
    rax = v11068;

    // 0x18000571e: mov rsi, rcx
    rsi = v11068;

    // 0x180005725: mov r9, rsi
    r9 = v11170;

    // 0x18000572c: mov rcx, rsi
    rcx = v11170;

    // 0x18000573f: xor rsi, r9
    rsi = v11170;

    // 0x180005746: xor rsi, rax
    rsi = v11214;

    // 0x180005749: movabs r9, 0xfeed422b32105bbe
    r9 = 0xfeed422b32105bbe;

    // 0x180005771: imul r10, rsi
    r10 = 0x0;

    // 0x18000577f: xor r11, r10
    r11 = v11237;

    // 0x1800057fa: xor rax, r9
    rax = v11225;

    // 0x1800057fd: xor rax, r8
    rax = v11259;

    // 0x18000580b: sub r8, rcx
    r8 = v11277;

    // 0x18000580e: mov rcx, rax
    rcx = v11266;

    // 0x180005815: pop rdi
    rdi = v11054;

    // 0x180005816: pop rsi
    rsi = v11096;
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t94;
    *(uint8_t*)0x7fff001fee4e = t95;
    *(uint8_t*)0x7fff001fee4d = t96;
    *(uint8_t*)0x7fff001fee4c = t97;
    *(uint8_t*)0x7fff001fee4b = t98;
    *(uint8_t*)0x7fff001fee4a = t99;
    *(uint8_t*)0x7fff001fee49 = t100;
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
    *(uint8_t*)0x7fff001fee7f = t101;
    *(uint8_t*)0x7fff001fee7e = t102;
    *(uint8_t*)0x7fff001fee7d = t103;
    *(uint8_t*)0x7fff001fee7c = t104;
    *(uint8_t*)0x7fff001fee7b = t105;
    *(uint8_t*)0x7fff001fee7a = t106;
    *(uint8_t*)0x7fff001fee79 = t107;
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
    *(uint8_t*)0x7fff001fee27 = t108;
    *(uint8_t*)0x7fff001fee26 = t109;
    *(uint8_t*)0x7fff001fee25 = t110;
    *(uint8_t*)0x7fff001fee24 = t111;
    *(uint8_t*)0x7fff001fee23 = t112;
    *(uint8_t*)0x7fff001fee22 = t113;
    *(uint8_t*)0x7fff001fee21 = t114;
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
    *(uint8_t*)0x7fff001feebf = t115;
    *(uint8_t*)0x7fff001feebe = t116;
    *(uint8_t*)0x7fff001feebd = t117;
    *(uint8_t*)0x7fff001feebc = t118;
    *(uint8_t*)0x7fff001feebb = t119;
    *(uint8_t*)0x7fff001feeba = t120;
    *(uint8_t*)0x7fff001feeb9 = t121;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t122;
    *(uint8_t*)0x7fff001feec6 = t123;
    *(uint8_t*)0x7fff001feec5 = t124;
    *(uint8_t*)0x7fff001feec4 = t125;
    *(uint8_t*)0x7fff001feec3 = t126;
    *(uint8_t*)0x7fff001feec2 = t127;
    *(uint8_t*)0x7fff001feec1 = t128;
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
    *(uint8_t*)0x7fff001feee7 = t129;
    *(uint8_t*)0x7fff001feee6 = t130;
    *(uint8_t*)0x7fff001feee5 = t131;
    *(uint8_t*)0x7fff001feee4 = t132;
    *(uint8_t*)0x7fff001feee3 = t133;
    *(uint8_t*)0x7fff001feee2 = t134;
    *(uint8_t*)0x7fff001feee1 = t135;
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
    *(uint8_t*)0x7fff001feeff = t136;
    *(uint8_t*)0x7fff001feefe = t137;
    *(uint8_t*)0x7fff001feefd = t138;
    *(uint8_t*)0x7fff001feefc = t139;
    *(uint8_t*)0x7fff001feefb = t140;
    *(uint8_t*)0x7fff001feefa = t141;
    *(uint8_t*)0x7fff001feef9 = t142;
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
    *(uint8_t*)0x7fff001fef0f = t143;
    *(uint8_t*)0x7fff001fef0e = t144;
    *(uint8_t*)0x7fff001fef0d = t145;
    *(uint8_t*)0x7fff001fef0c = t146;
    *(uint8_t*)0x7fff001fef0b = t147;
    *(uint8_t*)0x7fff001fef0a = t148;
    *(uint8_t*)0x7fff001fef09 = t149;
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
    *(uint8_t*)0x7fff001fef37 = t150;
    *(uint8_t*)0x7fff001fef36 = t151;
    *(uint8_t*)0x7fff001fef35 = t152;
    *(uint8_t*)0x7fff001fef34 = t153;
    *(uint8_t*)0x7fff001fef33 = t154;
    *(uint8_t*)0x7fff001fef32 = t155;
    *(uint8_t*)0x7fff001fef31 = t156;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t157;
    *(uint8_t*)0x7fff001fef66 = t158;
    *(uint8_t*)0x7fff001fef65 = t159;
    *(uint8_t*)0x7fff001fef64 = t160;
    *(uint8_t*)0x7fff001fef63 = t161;
    *(uint8_t*)0x7fff001fef62 = t162;
    *(uint8_t*)0x7fff001fef61 = t163;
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
    *(uint8_t*)0x7fff001fef7f = t164;
    *(uint8_t*)0x7fff001fef7e = t165;
    *(uint8_t*)0x7fff001fef7d = t166;
    *(uint8_t*)0x7fff001fef7c = t167;
    *(uint8_t*)0x7fff001fef7b = t168;
    *(uint8_t*)0x7fff001fef7a = t169;
    *(uint8_t*)0x7fff001fef79 = t170;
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
    *(uint8_t*)0x7fff001fefbf = t171;
    *(uint8_t*)0x7fff001fefbe = t172;
    *(uint8_t*)0x7fff001fefbd = t173;
    *(uint8_t*)0x7fff001fefbc = t174;
    *(uint8_t*)0x7fff001fefbb = t175;
    *(uint8_t*)0x7fff001fefba = t176;
    *(uint8_t*)0x7fff001fefb9 = t177;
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

    // 0x1803cd12d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180908934: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180908945: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x181483a0f: push rbp
    *(uint8_t*)0x7fff001fee37 = t171;
    *(uint8_t*)0x7fff001fee36 = t172;
    *(uint8_t*)0x7fff001fee35 = t173;
    *(uint8_t*)0x7fff001fee34 = t174;
    *(uint8_t*)0x7fff001fee33 = t175;
    *(uint8_t*)0x7fff001fee32 = t176;
    *(uint8_t*)0x7fff001fee31 = t177;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181483a1e: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x54;
    *(uint8_t*)0x7fff001fed36 = 0xae;
    *(uint8_t*)0x7fff001fed35 = 0x58;
    *(uint8_t*)0x7fff001fed34 = 0x4b;
    *(uint8_t*)0x7fff001fed33 = 0xa1;
    *(uint8_t*)0x7fff001fed32 = 0x24;
    *(uint8_t*)0x7fff001fed31 = 0x73;
    *(uint64_t*)0x7fff001fed30 = v2792;

    // 0x181483a2a: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t178;
    *(uint8_t*)0x7fff001fed4e = t179;
    *(uint8_t*)0x7fff001fed4d = t180;
    *(uint8_t*)0x7fff001fed4c = t181;
    *(uint8_t*)0x7fff001fed4b = t182;
    *(uint8_t*)0x7fff001fed4a = t183;
    *(uint8_t*)0x7fff001fed49 = t184;
    *(uint64_t*)0x7fff001fed48 = v2805;

    // 0x181483a36: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = t185;
    *(uint8_t*)0x7fff001fec8e = t186;
    *(uint8_t*)0x7fff001fec8d = t187;
    *(uint8_t*)0x7fff001fec8c = t188;
    *(uint8_t*)0x7fff001fec8b = t189;
    *(uint8_t*)0x7fff001fec8a = t190;
    *(uint8_t*)0x7fff001fec89 = t191;
    *(uint64_t*)0x7fff001fec88 = v2818;

    // 0x181483a64: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xd2049a136a350f7d;

    // 0x181483a77: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xd2049a136a350f7e;

    // 0x181483a85: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v2831;

    // 0x181483a8c: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2890;

    // 0x181483aa8: mov qword ptr [rbp - 0x1e0], rcx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x1;
    *(uint8_t*)0x7fff001fec53 = 0x7f;
    *(uint8_t*)0x7fff001fec52 = 0xff;
    *(uint8_t*)0x7fff001fec51 = 0xb6;
    *(uint64_t*)0x7fff001fec50 = v2929;

    // 0x181483ab3: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2875;

    // 0x181483ac2: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = t192;
    *(uint8_t*)0x7fff001fec86 = t193;
    *(uint8_t*)0x7fff001fec85 = t194;
    *(uint8_t*)0x7fff001fec84 = t195;
    *(uint8_t*)0x7fff001fec83 = t196;
    *(uint8_t*)0x7fff001fec82 = t197;
    *(uint8_t*)0x7fff001fec81 = t198;
    *(uint64_t*)0x7fff001fec80 = v2973;

    // 0x181483ad1: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = t199;
    *(uint8_t*)0x7fff001fec7e = t200;
    *(uint8_t*)0x7fff001fec7d = t201;
    *(uint8_t*)0x7fff001fec7c = t202;
    *(uint8_t*)0x7fff001fec7b = t203;
    *(uint8_t*)0x7fff001fec7a = t204;
    *(uint8_t*)0x7fff001fec79 = t205;
    *(uint64_t*)0x7fff001fec78 = v2986;

    // 0x181483ae0: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t206;
    *(uint8_t*)0x7fff001feda6 = t207;
    *(uint8_t*)0x7fff001feda5 = t208;
    *(uint8_t*)0x7fff001feda4 = t209;
    *(uint8_t*)0x7fff001feda3 = t210;
    *(uint8_t*)0x7fff001feda2 = t211;
    *(uint8_t*)0x7fff001feda1 = t212;
    *(uint64_t*)0x7fff001feda0 = v2999;

    // 0x181483aef: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = t213;
    *(uint8_t*)0x7fff001fec76 = t214;
    *(uint8_t*)0x7fff001fec75 = t215;
    *(uint8_t*)0x7fff001fec74 = t216;
    *(uint8_t*)0x7fff001fec73 = t217;
    *(uint8_t*)0x7fff001fec72 = t218;
    *(uint8_t*)0x7fff001fec71 = t219;
    *(uint64_t*)0x7fff001fec70 = v3012;

    // 0x181483afe: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = t220;
    *(uint8_t*)0x7fff001fec6e = t221;
    *(uint8_t*)0x7fff001fec6d = t222;
    *(uint8_t*)0x7fff001fec6c = t223;
    *(uint8_t*)0x7fff001fec6b = t224;
    *(uint8_t*)0x7fff001fec6a = t225;
    *(uint8_t*)0x7fff001fec69 = t226;
    *(uint64_t*)0x7fff001fec68 = v3025;

    // 0x181483b0d: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t227;
    *(uint8_t*)0x7fff001fecee = t228;
    *(uint8_t*)0x7fff001feced = t229;
    *(uint8_t*)0x7fff001fecec = t230;
    *(uint8_t*)0x7fff001feceb = t231;
    *(uint8_t*)0x7fff001fecea = t232;
    *(uint8_t*)0x7fff001fece9 = t233;
    *(uint64_t*)0x7fff001fece8 = v3038;

    // 0x181483b1c: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x60;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x4;
    *(uint64_t*)0x7fff001fed98 = v3051;

    // 0x181483b2b: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t234;
    *(uint8_t*)0x7fff001fedae = t235;
    *(uint8_t*)0x7fff001fedad = t236;
    *(uint8_t*)0x7fff001fedac = t237;
    *(uint8_t*)0x7fff001fedab = t238;
    *(uint8_t*)0x7fff001fedaa = t239;
    *(uint8_t*)0x7fff001feda9 = t240;
    *(uint64_t*)0x7fff001feda8 = v3064;

    // 0x181483b3a: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t241;
    *(uint8_t*)0x7fff001fecfe = t242;
    *(uint8_t*)0x7fff001fecfd = t243;
    *(uint8_t*)0x7fff001fecfc = t244;
    *(uint8_t*)0x7fff001fecfb = t245;
    *(uint8_t*)0x7fff001fecfa = t246;
    *(uint8_t*)0x7fff001fecf9 = t247;
    *(uint64_t*)0x7fff001fecf8 = v3077;

    // 0x181483b49: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3090;

    // 0x181483b58: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = t248;
    *(uint8_t*)0x7fff001fec66 = t249;
    *(uint8_t*)0x7fff001fec65 = t250;
    *(uint8_t*)0x7fff001fec64 = t251;
    *(uint8_t*)0x7fff001fec63 = t252;
    *(uint8_t*)0x7fff001fec62 = t253;
    *(uint8_t*)0x7fff001fec61 = t254;
    *(uint64_t*)0x7fff001fec60 = v3103;

    // 0x181483b67: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v3116;

    // 0x181483b7c: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3131;

    // 0x181483b93: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v3148;

    // 0x181483ba5: cmp rax, rdi
    *(bytes<0>*)<sym> = v3168;

    // 0x181483c2b: mov qword ptr [rbp - 0xd8], r15
    *(uint64_t*)0x7fff001fed58 = v3271;

    // 0x181483c61: mov qword ptr [rbp - 0xd0], r14
    *(uint64_t*)0x7fff001fed60 = v3320;

    // 0x181483cc5: mov qword ptr [rbp - 0x130], r12
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xee;
    *(uint64_t*)0x7fff001fed00 = v2673;

    // 0x181483cfb: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181483d14: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3579;

    // 0x181483d22: cmp rsi, r14
    *(bytes<0>*)<sym> = 0x74a074121a447c2f;

    // 0x181483d25: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x181483d36: cmp rsi, r14
    *(bytes<0>*)<sym> = 0x74a074121a447c30;

    // 0x181483d4e: mov qword ptr [rbp - 0x68], r15
    *(uint64_t*)0x7fff001fedc8 = v3638;

    // 0x181483d79: mov qword ptr [rcx + r9], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x60;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x4;
    *(uint64_t*)0x7fff001fed20 = v3712;

    // 0x181483d95: cmp rcx, qword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = v3731;

    // 0x181483e20: mov qword ptr [rbp - 0x120], r14
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3640;

    // 0x181483e3a: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v3925;

    // 0x181483e3e: mov qword ptr [rbp - 0x1a0], r10
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v3869;

    // 0x181483e58: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fedf0 = v3983;

    // 0x181483e66: cmp rdi, rdx
    *(bytes<0>*)<sym> = v4010;

    // 0x181483e6f: cmp rcx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x181483ef0: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4200;

    // 0x181483f07: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v4124;

    // 0x181483f30: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v4173;

    // 0x181483f47: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v4299;

    // 0x181483f93: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v4393;

    // 0x181483fa7: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4415;

    // 0x181483fb8: mov qword ptr [rbp - 0xa0], r13
    *(uint64_t*)0x7fff001fed90 = v3586;

    // 0x181483ffe: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v4521;

    // 0x18148400c: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x4d;
    *(uint8_t*)0x7fff001fedde = 0x7a;
    *(uint8_t*)0x7fff001feddd = 0x5b;
    *(uint8_t*)0x7fff001feddc = 0x9c;
    *(uint8_t*)0x7fff001feddb = 0x76;
    *(uint8_t*)0x7fff001fedda = 0xed;
    *(uint8_t*)0x7fff001fedd9 = 0xe3;
    *(uint64_t*)0x7fff001fedd8 = v3636;

    // 0x18148405f: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = t255;
    *(uint8_t*)0x7fff001fec9e = t256;
    *(uint8_t*)0x7fff001fec9d = t257;
    *(uint8_t*)0x7fff001fec9c = t258;
    *(uint8_t*)0x7fff001fec9b = t259;
    *(uint8_t*)0x7fff001fec9a = t260;
    *(uint8_t*)0x7fff001fec99 = t261;
    *(uint64_t*)0x7fff001fec98 = v4609;

    // 0x18148408a: mov qword ptr [rbp - 0x190], r12
    *(uint8_t*)0x7fff001feca7 = t262;
    *(uint8_t*)0x7fff001feca6 = t263;
    *(uint8_t*)0x7fff001feca5 = t264;
    *(uint8_t*)0x7fff001feca4 = t265;
    *(uint8_t*)0x7fff001feca3 = t266;
    *(uint8_t*)0x7fff001feca2 = t267;
    *(uint8_t*)0x7fff001feca1 = t268;
    *(uint64_t*)0x7fff001feca0 = v4655;

    // 0x18148409c: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t269;
    *(uint8_t*)0x7fff001fecae = t270;
    *(uint8_t*)0x7fff001fecad = t271;
    *(uint8_t*)0x7fff001fecac = t272;
    *(uint8_t*)0x7fff001fecab = t273;
    *(uint8_t*)0x7fff001fecaa = t274;
    *(uint8_t*)0x7fff001feca9 = t275;
    *(uint64_t*)0x7fff001feca8 = v4639;

    // 0x1814840a3: cmp rcx, r15
    *(bytes<0>*)<sym> = t276;

    // 0x1814840a6: adc r14d, r12d
    *(bytes<0>*)<sym> = t277;

    // 0x1814840a9: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = t278;
    *(uint8_t*)0x7fff001fed46 = t279;
    *(uint8_t*)0x7fff001fed45 = t280;
    *(uint8_t*)0x7fff001fed44 = t281;
    *(uint8_t*)0x7fff001fed43 = t282;
    *(uint8_t*)0x7fff001fed42 = t283;
    *(uint8_t*)0x7fff001fed41 = t284;
    *(uint64_t*)0x7fff001fed40 = v4709;

    // 0x1814840b0: cmp rdx, rcx
    *(bytes<0>*)<sym> = t285;

    // 0x1814840b3: adc eax, r14d
    *(bytes<0>*)<sym> = t286;

    // 0x18148412f: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t287;
    *(uint8_t*)0x7fff001fed6e = t288;
    *(uint8_t*)0x7fff001fed6d = t289;
    *(uint8_t*)0x7fff001fed6c = t290;
    *(uint8_t*)0x7fff001fed6b = t291;
    *(uint8_t*)0x7fff001fed6a = t292;
    *(uint8_t*)0x7fff001fed69 = t293;
    *(uint64_t*)0x7fff001fed68 = v4752;

    // 0x18148415b: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t294;
    *(uint8_t*)0x7fff001fed76 = t295;
    *(uint8_t*)0x7fff001fed75 = t296;
    *(uint8_t*)0x7fff001fed74 = t297;
    *(uint8_t*)0x7fff001fed73 = t298;
    *(uint8_t*)0x7fff001fed72 = t299;
    *(uint8_t*)0x7fff001fed71 = t300;
    *(uint64_t*)0x7fff001fed70 = v4857;

    // 0x1814841b0: cmp r12, rcx
    *(bytes<0>*)<sym> = t301;

    // 0x1814841bb: and eax, ebx
    *(bytes<0>*)<sym> = t302;

    // 0x1814841bd: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t303;
    *(uint8_t*)0x7fff001fee26 = t304;
    *(uint8_t*)0x7fff001fee25 = t305;
    *(uint8_t*)0x7fff001fee24 = t306;
    *(uint8_t*)0x7fff001fee23 = t307;
    *(uint8_t*)0x7fff001fee22 = t308;
    *(uint8_t*)0x7fff001fee21 = t309;
    *(uint64_t*)0x7fff001fee20 = v5055;

    // 0x18148422f: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5190;

    // 0x18148423c: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v5219;

    // 0x18148424a: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v5240;

    // 0x18148425f: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v5274;

    // 0x181484287: cmp rdi, qword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = v5321;

    // 0x181484292: cmp rsi, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1814842a3: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v5377;

    // 0x18148432f: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v5534;

    // 0x181484346: cmp r11, r8
    *(bytes<0>*)<sym> = v5508;

    // 0x18148434d: cmp rdi, r8
    *(bytes<0>*)<sym> = v5565;

    // 0x18148435b: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v5637;

    // 0x18148435f: cmp rdx, r14
    *(bytes<0>*)<sym> = v5579;

    // 0x18148436f: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5680;

    // 0x1814843f1: mov dword ptr [rbp - 0x60], r10d
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x1814843fc: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5149;

    // 0x181484419: cmp r11, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x18148445f: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x4e;
    *(uint8_t*)0x7fff001fed96 = 0xf8;
    *(uint8_t*)0x7fff001fed95 = 0x27;
    *(uint8_t*)0x7fff001fed94 = 0x64;
    *(uint8_t*)0x7fff001fed93 = 0x8b;
    *(uint8_t*)0x7fff001fed92 = 0x5b;
    *(uint8_t*)0x7fff001fed91 = 0x24;
    *(uint64_t*)0x7fff001fed90 = v5963;

    // 0x18148448f: mov qword ptr [rbp - 0x168], rbx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x7f;
    *(uint8_t*)0x7fff001feccc = 0xff;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x1f;
    *(uint8_t*)0x7fff001fecc9 = 0xf0;
    *(uint64_t*)0x7fff001fecc8 = v6015;

    // 0x1814844b1: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v6069;

    // 0x1814844d2: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v6106;

    // 0x1814844d6: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v6086;

    // 0x1814844ea: cmp r9, r14
    *(bytes<0>*)<sym> = v6138;

    // 0x1814844ed: mov qword ptr [rbp - 0x158], r9
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v6138;

    // 0x18148450c: mov dword ptr [rbp - 0x118], r14d
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint8_t*)0x7fff001fed18 = 0x0;
    *(uint32_t*)0x7fff001fed18 = 0x0;

    // 0x181484521: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0xff;
    *(uint8_t*)0x7fff001fece6 = 0xff;
    *(uint8_t*)0x7fff001fece5 = 0xff;
    *(uint8_t*)0x7fff001fece4 = 0xff;
    *(uint8_t*)0x7fff001fece3 = 0xff;
    *(uint8_t*)0x7fff001fece2 = 0xff;
    *(uint8_t*)0x7fff001fece1 = 0xff;
    *(uint64_t*)0x7fff001fece0 = v6217;

    // 0x18148452f: cmp rdx, rax
    *(bytes<0>*)<sym> = v6238;

    // 0x18148454a: mov dword ptr [rbp - 0x114], ecx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint32_t*)0x7fff001fed1c = 0x0;

    // 0x18148455a: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6306;

    // 0x18148469e: cmp rcx, qword ptr [rbp - 0x158]
    *(bytes<0>*)<sym> = v6703;

    // 0x1814846e4: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814846fb: mov qword ptr [rcx + rax], rdi
    *(uint8_t*)0x7fff001ff0af = 0x0;
    *(uint8_t*)0x7fff001ff0ae = 0x0;
    *(uint8_t*)0x7fff001ff0ad = 0x0;
    *(uint8_t*)0x7fff001ff0ac = 0x0;
    *(uint8_t*)0x7fff001ff0ab = 0x0;
    *(uint8_t*)0x7fff001ff0aa = 0x0;
    *(uint8_t*)0x7fff001ff0a9 = 0x0;
    *(uint64_t*)0x7fff001ff0a8 = v6691;

    // 0x1814846ff: cmp rdx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x18148488f: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814848b1: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7392;

    // 0x1814848c3: mov qword ptr [rdx + rcx], r8
    *(uint8_t*)0x7fff001ff0a7 = 0x0;
    *(uint8_t*)0x7fff001ff0a6 = 0x0;
    *(uint8_t*)0x7fff001ff0a5 = 0x0;
    *(uint8_t*)0x7fff001ff0a4 = 0x0;
    *(uint8_t*)0x7fff001ff0a3 = 0x0;
    *(uint8_t*)0x7fff001ff0a2 = 0x0;
    *(uint8_t*)0x7fff001ff0a1 = 0x0;
    *(uint64_t*)0x7fff001ff0a0 = v7392;

    // 0x18148495e: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7429;

    // 0x1814849a1: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x1d;
    *(uint8_t*)0x7fff001fedbe = 0xc8;
    *(uint8_t*)0x7fff001fedbd = 0x47;
    *(uint8_t*)0x7fff001fedbc = 0xb8;
    *(uint8_t*)0x7fff001fedbb = 0x6;
    *(uint8_t*)0x7fff001fedba = 0x3c;
    *(uint8_t*)0x7fff001fedb9 = 0x50;
    *(uint64_t*)0x7fff001fedb8 = v7674;

    // 0x1814849f3: cmp r10, rax
    *(bytes<0>*)<sym> = 0x5db50f03bd000;

    // 0x181484a03: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7790;

    // 0x181484b60: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8188;

    // 0x181484b7b: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v8223;

    // 0x181484bb9: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0xf5;
    *(uint8_t*)0x7fff001fed66 = 0xbf;
    *(uint8_t*)0x7fff001fed65 = 0x5f;
    *(uint8_t*)0x7fff001fed64 = 0x5d;
    *(uint8_t*)0x7fff001fed63 = 0x72;
    *(uint8_t*)0x7fff001fed62 = 0xf8;
    *(uint8_t*)0x7fff001fed61 = 0x50;
    *(uint64_t*)0x7fff001fed60 = v8294;

    // 0x181484c25: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = t310;
    *(uint8_t*)0x7fff001fed5e = t311;
    *(uint8_t*)0x7fff001fed5d = t312;
    *(uint8_t*)0x7fff001fed5c = t313;
    *(uint8_t*)0x7fff001fed5b = t314;
    *(uint8_t*)0x7fff001fed5a = t315;
    *(uint8_t*)0x7fff001fed59 = t316;
    *(uint64_t*)0x7fff001fed58 = v8415;

    // 0x181484c38: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8444;

    // 0x181484d0e: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8694;

    // 0x181484d58: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x2e47763dcfd7264;

    // 0x181484d9a: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x1c;
    *(uint8_t*)0x7fff001fedce = 0xa2;
    *(uint8_t*)0x7fff001fedcd = 0x70;
    *(uint8_t*)0x7fff001fedcc = 0xcb;
    *(uint8_t*)0x7fff001fedcb = 0x1e;
    *(uint8_t*)0x7fff001fedca = 0x8;
    *(uint8_t*)0x7fff001fedc9 = 0x94;
    *(uint64_t*)0x7fff001fedc8 = v8864;

    // 0x181484de4: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x1f;
    *(uint8_t*)0x7fff001fed6e = 0xd1;
    *(uint8_t*)0x7fff001fed6d = 0xe7;
    *(uint8_t*)0x7fff001fed6c = 0x2d;
    *(uint8_t*)0x7fff001fed6b = 0x28;
    *(uint8_t*)0x7fff001fed6a = 0x4c;
    *(uint8_t*)0x7fff001fed69 = 0x5f;
    *(uint64_t*)0x7fff001fed68 = v8980;

    // 0x181484e07: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v9019;

    // 0x181484e11: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8806;

    // 0x181484e1f: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v9057;

    // 0x181484e3e: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v9086;

    // 0x181484e56: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v9115;

    // 0x181484e6b: mov qword ptr [rbx], rsi
    *(uint8_t*)0x7fff001fee47 = 0x1f;
    *(uint8_t*)0x7fff001fee46 = 0xd1;
    *(uint8_t*)0x7fff001fee45 = 0xe7;
    *(uint8_t*)0x7fff001fee44 = 0x2d;
    *(uint8_t*)0x7fff001fee43 = 0x28;
    *(uint8_t*)0x7fff001fee42 = 0x4c;
    *(uint8_t*)0x7fff001fee41 = 0x5f;
    *(uint64_t*)0x7fff001fee40 = v8988;

    // 0x181484e6e: mov qword ptr [rbx + 8], rax
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v9137;

    // 0x181484ee4: mov qword ptr [rbx + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t317;
    *(uint8_t*)0x7fff001fee7e = t318;
    *(uint8_t*)0x7fff001fee7d = t319;
    *(uint8_t*)0x7fff001fee7c = t320;
    *(uint8_t*)0x7fff001fee7b = t321;
    *(uint8_t*)0x7fff001fee7a = t322;
    *(uint8_t*)0x7fff001fee79 = t323;
    *(uint64_t*)0x7fff001fee78 = v9323;

    // 0x181484f53: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = t324;
    *(uint8_t*)0x7fff001fed46 = t325;
    *(uint8_t*)0x7fff001fed45 = t326;
    *(uint8_t*)0x7fff001fed44 = t327;
    *(uint8_t*)0x7fff001fed43 = t328;
    *(uint8_t*)0x7fff001fed42 = t329;
    *(uint8_t*)0x7fff001fed41 = t330;
    *(uint64_t*)0x7fff001fed40 = v9456;

    // 0x181484f97: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v9321;

    // 0x181484fa5: mov qword ptr [r13 + 0x78], r10
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v9598;

    // 0x181485032: cmp r12, qword ptr [rbp - 0x198]
    *(bytes<0>*)<sym> = t331;

    // 0x181485039: adc r9d, dword ptr [rbp - 0x190]
    *(bytes<0>*)<sym> = t332;

    // 0x181485047: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = t333;
    *(uint8_t*)0x7fff001fede6 = t334;
    *(uint8_t*)0x7fff001fede5 = t335;
    *(uint8_t*)0x7fff001fede4 = t336;
    *(uint8_t*)0x7fff001fede3 = t337;
    *(uint8_t*)0x7fff001fede2 = t338;
    *(uint8_t*)0x7fff001fede1 = t339;
    *(uint64_t*)0x7fff001fede0 = v9799;

    // 0x18148506b: mov qword ptr [r13 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v9881;

    // 0x181485092: mov qword ptr [r13 + 0xa0], rdx
    *(uint8_t*)0x7fff001feee7 = t340;
    *(uint8_t*)0x7fff001feee6 = t341;
    *(uint8_t*)0x7fff001feee5 = t342;
    *(uint8_t*)0x7fff001feee4 = t343;
    *(uint8_t*)0x7fff001feee3 = t344;
    *(uint8_t*)0x7fff001feee2 = t345;
    *(uint8_t*)0x7fff001feee1 = t346;
    *(uint64_t*)0x7fff001feee0 = v9914;

    // 0x1814850b5: mov qword ptr [r13 + 0xb8], rdx
    *(uint8_t*)0x7fff001feeff = t347;
    *(uint8_t*)0x7fff001feefe = t348;
    *(uint8_t*)0x7fff001feefd = t349;
    *(uint8_t*)0x7fff001feefc = t350;
    *(uint8_t*)0x7fff001feefb = t351;
    *(uint8_t*)0x7fff001feefa = t352;
    *(uint8_t*)0x7fff001feef9 = t353;
    *(uint64_t*)0x7fff001feef8 = v9945;

    // 0x1814850f4: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v10002;

    // 0x181485109: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v10022;

    // 0x1814851a0: mov qword ptr [r9 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = 0x1;
    *(uint8_t*)0x7fff001fef0e = 0x47;
    *(uint8_t*)0x7fff001fef0d = 0xae;
    *(uint8_t*)0x7fff001fef0c = 0x14;
    *(uint8_t*)0x7fff001fef0b = 0x7a;
    *(uint8_t*)0x7fff001fef0a = 0xe1;
    *(uint8_t*)0x7fff001fef09 = 0x47;
    *(uint64_t*)0x7fff001fef08 = v10222;

    // 0x1814851cc: mov qword ptr [r9 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v10275;

    // 0x18148521a: mov qword ptr [r9 + 0xf8], rdi
    *(uint8_t*)0x7fff001fef3f = t354;
    *(uint8_t*)0x7fff001fef3e = t355;
    *(uint8_t*)0x7fff001fef3d = t356;
    *(uint8_t*)0x7fff001fef3c = t357;
    *(uint8_t*)0x7fff001fef3b = t358;
    *(uint8_t*)0x7fff001fef3a = t359;
    *(uint8_t*)0x7fff001fef39 = t360;
    *(uint64_t*)0x7fff001fef38 = v10365;

    // 0x1814852e7: mov qword ptr [r8 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint64_t*)0x7fff001fef78 = v10606;

    // 0x181485321: mov qword ptr [r8 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v10699;

    // 0x181485344: mov qword ptr [r8 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t361;
    *(uint8_t*)0x7fff001fefbe = t362;
    *(uint8_t*)0x7fff001fefbd = t363;
    *(uint8_t*)0x7fff001fefbc = t364;
    *(uint8_t*)0x7fff001fefbb = t365;
    *(uint8_t*)0x7fff001fefba = t366;
    *(uint8_t*)0x7fff001fefb9 = t367;
    *(uint64_t*)0x7fff001fefb8 = v10730;

    // 0x181485364: mov qword ptr [r8 + 0x190], rax
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v10765;

    // 0x1814853c8: mov qword ptr [r10 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x80;
    *(uint8_t*)0x7fff001fefde = 0x1e;
    *(uint8_t*)0x7fff001fefdd = 0x10;
    *(uint8_t*)0x7fff001fefdc = 0xf9;
    *(uint8_t*)0x7fff001fefdb = 0x8e;
    *(uint8_t*)0x7fff001fefda = 0x21;
    *(uint8_t*)0x7fff001fefd9 = 0xa;
    *(uint64_t*)0x7fff001fefd8 = v10876;

    // 0x1814853d3: mov qword ptr [r10 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0xf4;
    *(uint8_t*)0x7fff001fefe6 = 0x73;
    *(uint8_t*)0x7fff001fefe5 = 0xa4;
    *(uint8_t*)0x7fff001fefe4 = 0x13;
    *(uint8_t*)0x7fff001fefe3 = 0xfd;
    *(uint8_t*)0x7fff001fefe2 = 0x5b;
    *(uint8_t*)0x7fff001fefe1 = 0x3c;
    *(uint64_t*)0x7fff001fefe0 = v10895;

    // 0x1803f75d2: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x75;
    *(uint64_t*)0x7fff001fee38 = 0x1803f75d7;

    // 0x1803f75df: call 0x18000570b
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x75;
    *(uint64_t*)0x7fff001feff8 = 0x1803f75e4;

    // 0x18000570b: push rsi
    *(uint8_t*)0x7fff001feff7 = t368;
    *(uint8_t*)0x7fff001feff6 = t369;
    *(uint8_t*)0x7fff001feff5 = t370;
    *(uint8_t*)0x7fff001feff4 = t371;
    *(uint8_t*)0x7fff001feff3 = t372;
    *(uint8_t*)0x7fff001feff2 = t373;
    *(uint8_t*)0x7fff001feff1 = t374;
    *(uint64_t*)0x7fff001feff0 = v11096;

    // 0x18000570c: push rdi
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint64_t*)0x7fff001fefe8 = v11054;

    // 0x180005736: test rdx, rdx
    *(bytes<0>*)<sym> = v11070;

    // 0x180005782: cmp rdx, r11
    *(bytes<0>*)<sym> = 0xf4ad28509868daf0;

    // 0x20c12be74af6fff8: add byte ptr [rax], al
    *(uint8_t*)0xfeed422b32105bbe = 0x5c;
```
