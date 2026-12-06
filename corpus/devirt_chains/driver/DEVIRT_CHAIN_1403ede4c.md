# Devirtualized pseudocode — chain driver_1403ede4c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ede4c` |
| seed | `0xbdf6e1167d3c6ef0` |
| insns_emulated | `3686` |
| expected_insns | `1157` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1346` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1062 |
| raw mem_writes | 6382 |
| stmts after lifting | 2594 |
| constant-only writes before fold | 1659 |
| constant-only writes after fold  | 1659 |
| byte-stores coalesced | 145 |
| stmts killed by DCE | 908 |
| CSE duplicate RHS avoided | 66 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.57 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1348
```

## CSE common sub-expressions

```
    t1 = (v2986 + v2059)
    t2 = concat(extract<63:8>(v3526), 0x0)
    t3 = zext<?>(v4823)
    t4 = (v4836 >> 0x14)
    t5 = zext<?>(v4872)
    t6 = zext<?>(v4880)
    t7 = (v4890 >> 0x15)
    t8 = zext<?>(v4917)
    t9 = concat(0x0, (((~(v4935) & ~(v4939)) == 1) ? 0x1 : 0x0))
   t10 = zext<?>(v4960)
   t11 = (v4979 << 0x15)
   t12 = (v4989 | v4881)
   t13 = (v5039 >> 0x29)
   t14 = zext<?>(v5079)
   t15 = zext<?>(v5087)
   t16 = (v5095 >> 0x2a)
   t17 = zext<?>(v5131)
   t18 = concat(0x0, (((~(v5149) & ~(v5153)) == 1) ? 0x1 : 0x0))
   t19 = zext<?>(v5164)
   t20 = concat(0x0, ((v5185 == 1) ? 0x1 : 0x0))
   t21 = zext<?>(v5189)
   t22 = zext<?>(v5192)
   t23 = zext<?>(v5200)
   t24 = zext<?>(v5280)
   t25 = zext<?>(v5293)
   t26 = zext<?>(v5319)
   t27 = (v5309 << 0x2a)
   t28 = (v5336 & v5334)
   t29 = (v5338 | v5327)
   t30 = (v5363 >> 0x3f)
   t31 = concat(0x0, extract<7:0>(v5365))
   t32 = (v4804 >> 0x3e)
   t33 = concat(extract<63:8>(v5345), (((~(v5424) & ~(v5428)) == 1) ? 0x1 : 0x0))
   t34 = concat(0x0, (((v5185 == 1) ? 0x1 : 0x0) & v5161))
   t35 = concat(0x0, ((((~(v5149) & ~(v5153)) == 1) ? 0x1 : 0x0) | (((v5185 == 1) ? 0x1 : 0x0) & v5161)))
   t36 = zext<?>(v5446)
   t37 = concat(extract<63:8>(v5447), ((v5460 == 1) ? 0x1 : 0x0))
   t38 = concat(extract<63:8>(v5447), (((v5460 == 1) ? 0x1 : 0x0) & ((((~(v5149) & ~(v5153)) == 1) ? 0x1 : 0x0) | (((v5185 == 1) ? 0x1 : 0x0) & v5161))))
   t39 = concat(extract<63:8>(v5447), ((((v5460 == 1) ? 0x1 : 0x0) & ((((~(v5149) & ~(v5153)) == 1) ? 0x1 : 0x0) | (((v5185 == 1) ? 0x1 : 0x0) & v5161))) | (((~(v5424) & ~(v5428)) == 1) ? 0x1 : 0x0)))
   t40 = concat(extract<63:8>(v5447), (((((v5460 == 1) ? 0x1 : 0x0) & ((((~(v5149) & ~(v5153)) == 1) ? 0x1 : 0x0) | (((v5185 == 1) ? 0x1 : 0x0) & v5161))) | (((~(v5424) & ~(v5428)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v5365)))
   t41 = concat(0x0, (((((v5460 == 1) ? 0x1 : 0x0) & ((((~(v5149) & ~(v5153)) == 1) ? 0x1 : 0x0) | (((v5185 == 1) ? 0x1 : 0x0) & v5161))) | (((~(v5424) & ~(v5428)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v5365)))
   t42 = zext<?>(v5728)
   t43 = (v5729 << 0x3f)
   t44 = ((extract<0:0>((v5738 >> 0x3f)) == 0) ? v5738 : (v5738 & (v5738 - 0x8000000000000000)))
   t45 = (v5741 | v5731)
   t46 = (v5771 - v5763)
   t47 = (v5781 + v5773)
   t48 = (v5793 + v5803)
   t49 = concat(extract<63:8>(v5807), 0x0)
   t50 = concat(extract<63:8>(v5807), 0x1)
   t51 = (v5839 - v5841)
   t52 = (v5851 + v5843)
   t53 = (v5863 + v5841)
   t54 = (v7038 * v5508)
   t55 = (v5508 - v7076)
   t56 = (v7100 - v7076)
   t57 = (v7076 + v7096)
   t58 = (v7102 - v7096)
   t59 = (v7084 - v7096)
   t60 = (v7110 + v7134)
   t61 = (v7126 - v7134)
   t62 = (v7190 - v7192)
   t63 = (v7204 + v7192)
   t64 = concat(extract<63:8>(v7316), 0x0)
   t65 = (v7716 - v7707)
   t66 = (v7726 + v7718)
   t67 = concat(extract<63:8>(v7718), 0x1)
   t68 = concat(extract<63:8>(v7718), 0x0)
   t69 = (v7783 + v7777)
   t70 = (v7810 - v7801)
   t71 = (v7820 + v7812)
   t72 = (v7836 + v7830)
   t73 = (v8277 * v8279)
   t74 = (v8301 - v8297)
   t75 = (v8325 + v8309)
   t76 = extract<63:56>(v2048)
   t77 = extract<55:48>(v2048)
   t78 = extract<47:40>(v2048)
   t79 = extract<39:32>(v2048)
   t80 = extract<31:24>(v2048)
   t81 = extract<23:16>(v2048)
   t82 = extract<15:8>(v2048)
   t83 = extract<63:56>(v2050)
   t84 = extract<55:48>(v2050)
   t85 = extract<47:40>(v2050)
   t86 = extract<39:32>(v2050)
   t87 = extract<31:24>(v2050)
   t88 = extract<23:16>(v2050)
   t89 = extract<15:8>(v2050)
   t90 = extract<63:56>(v2054)
   t91 = extract<55:48>(v2054)
   t92 = extract<47:40>(v2054)
   t93 = extract<39:32>(v2054)
   t94 = extract<31:24>(v2054)
   t95 = extract<23:16>(v2054)
   t96 = extract<15:8>(v2054)
   t97 = extract<63:56>(v2058)
   t98 = extract<55:48>(v2058)
   t99 = extract<47:40>(v2058)
  t100 = extract<39:32>(v2058)
  t101 = extract<31:24>(v2058)
  t102 = extract<23:16>(v2058)
  t103 = extract<15:8>(v2058)
  t104 = extract<63:56>(v2056)
  t105 = extract<55:48>(v2056)
  t106 = extract<47:40>(v2056)
  t107 = extract<39:32>(v2056)
  t108 = extract<31:24>(v2056)
  t109 = extract<23:16>(v2056)
  t110 = extract<15:8>(v2056)
  t111 = extract<63:56>(v2051)
  t112 = extract<55:48>(v2051)
  t113 = extract<47:40>(v2051)
  t114 = extract<39:32>(v2051)
  t115 = extract<31:24>(v2051)
  t116 = extract<23:16>(v2051)
  t117 = extract<15:8>(v2051)
  t118 = extract<63:56>(v2053)
  t119 = extract<55:48>(v2053)
  t120 = extract<47:40>(v2053)
  t121 = extract<39:32>(v2053)
  t122 = extract<31:24>(v2053)
  t123 = extract<23:16>(v2053)
  t124 = extract<15:8>(v2053)
  t125 = extract<63:56>(v2055)
  t126 = extract<55:48>(v2055)
  t127 = extract<47:40>(v2055)
  t128 = extract<39:32>(v2055)
  t129 = extract<31:24>(v2055)
  t130 = extract<23:16>(v2055)
  t131 = extract<15:8>(v2055)
  t132 = extract<63:56>(v2057)
  t133 = extract<55:48>(v2057)
  t134 = extract<47:40>(v2057)
  t135 = extract<39:32>(v2057)
  t136 = extract<31:24>(v2057)
  t137 = extract<23:16>(v2057)
  t138 = extract<15:8>(v2057)
  t139 = extract<63:56>(v2403)
  t140 = extract<55:48>(v2403)
  t141 = extract<47:40>(v2403)
  t142 = extract<39:32>(v2403)
  t143 = extract<31:24>(v2403)
  t144 = extract<23:16>(v2403)
  t145 = extract<15:8>(v2403)
  t146 = extract<63:56>(v2059)
  t147 = extract<55:48>(v2059)
  t148 = extract<47:40>(v2059)
  t149 = extract<39:32>(v2059)
  t150 = extract<31:24>(v2059)
  t151 = extract<23:16>(v2059)
  t152 = extract<15:8>(v2059)
  t153 = extract<63:56>(v2049)
  t154 = extract<55:48>(v2049)
  t155 = extract<47:40>(v2049)
  t156 = extract<39:32>(v2049)
  t157 = extract<31:24>(v2049)
  t158 = extract<23:16>(v2049)
  t159 = extract<15:8>(v2049)
  t160 = extract<63:56>(v3526)
  t161 = extract<55:48>(v3526)
  t162 = extract<47:40>(v3526)
  t163 = extract<39:32>(v3526)
  t164 = extract<31:24>(v3526)
  t165 = extract<23:16>(v3526)
  t166 = extract<15:8>(v3526)
  t167 = extract<63:56>(v4708)
  t168 = extract<55:48>(v4708)
  t169 = extract<47:40>(v4708)
  t170 = extract<39:32>(v4708)
  t171 = extract<31:24>(v4708)
  t172 = extract<23:16>(v4708)
  t173 = extract<15:8>(v4708)
  t174 = extract<63:56>(v4723)
  t175 = extract<55:48>(v4723)
  t176 = extract<47:40>(v4723)
  t177 = extract<39:32>(v4723)
  t178 = extract<31:24>(v4723)
  t179 = extract<23:16>(v4723)
  t180 = extract<15:8>(v4723)
  t181 = extract<31:0>(v4804)
  t182 = (v4823 & 0x1fffff)
  t183 = extract<31:0>(v4892)
  t184 = -(v4872)
  t185 = (v4917 + extract<31:0>(v4941))
  t186 = extract<63:56>(v4996)
  t187 = extract<55:48>(v4996)
  t188 = extract<47:40>(v4996)
  t189 = extract<39:32>(v4996)
  t190 = extract<31:24>(v4996)
  t191 = extract<23:16>(v4996)
  t192 = extract<15:8>(v4996)
  t193 = (v4960 & 0x1fffff)
  t194 = extract<63:56>(v5097)
  t195 = extract<55:48>(v5097)
  t196 = extract<47:40>(v5097)
  t197 = extract<39:32>(v5097)
  t198 = extract<31:24>(v5097)
  t199 = extract<23:16>(v5097)
  t200 = extract<15:8>(v5097)
  t201 = extract<31:0>(v5097)
  t202 = -(v5079)
  t203 = extract<31:0>(v4941)
  t204 = (extract<31:0>(v4892) + extract<31:0>(v4941))
  t205 = (v5164 & 0x1fffff)
  t206 = extract<31:0>(v5187)
  t207 = (v5189 & extract<31:0>(v4941))
  t208 = (v5192 | extract<31:0>(v5155))
  t209 = (v5131 + v5200)
  t210 = (v5280 & 0x1fffff)
  t211 = extract<63:56>(v5345)
  t212 = extract<55:48>(v5345)
  t213 = extract<47:40>(v5345)
  t214 = extract<39:32>(v5345)
  t215 = extract<31:24>(v5345)
  t216 = extract<23:16>(v5345)
  t217 = extract<15:8>(v5345)
  t218 = -(v5293)
  t219 = (v5200 + extract<31:0>(v5097))
  t220 = (v5446 & 0x1fffff)
  t221 = extract<63:56>(v5510)
  t222 = extract<55:48>(v5510)
  t223 = extract<47:40>(v5510)
  t224 = extract<39:32>(v5510)
  t225 = extract<31:24>(v5510)
  t226 = extract<23:16>(v5510)
  t227 = extract<15:8>(v5510)
  t228 = extract<63:56>(v5538)
  t229 = extract<55:48>(v5538)
  t230 = extract<47:40>(v5538)
  t231 = extract<39:32>(v5538)
  t232 = extract<31:24>(v5538)
  t233 = extract<23:16>(v5538)
  t234 = extract<15:8>(v5538)
  t235 = extract<63:56>(v5551)
  t236 = extract<55:48>(v5551)
  t237 = extract<47:40>(v5551)
  t238 = extract<39:32>(v5551)
  t239 = extract<31:24>(v5551)
  t240 = extract<23:16>(v5551)
  t241 = extract<15:8>(v5551)
  t242 = extract<63:56>(v5564)
  t243 = extract<55:48>(v5564)
  t244 = extract<47:40>(v5564)
  t245 = extract<39:32>(v5564)
  t246 = extract<31:24>(v5564)
  t247 = extract<23:16>(v5564)
  t248 = extract<15:8>(v5564)
  t249 = extract<63:56>(v5577)
  t250 = extract<55:48>(v5577)
  t251 = extract<47:40>(v5577)
  t252 = extract<39:32>(v5577)
  t253 = extract<31:24>(v5577)
  t254 = extract<23:16>(v5577)
  t255 = extract<15:8>(v5577)
  t256 = extract<63:56>(v5616)
  t257 = extract<55:48>(v5616)
  t258 = extract<47:40>(v5616)
  t259 = extract<39:32>(v5616)
  t260 = extract<31:24>(v5616)
  t261 = extract<23:16>(v5616)
  t262 = extract<15:8>(v5616)
  t263 = (((((v5460 == 1) ? 0x1 : 0x0) & ((((~(v5149) & ~(v5153)) == 1) ? 0x1 : 0x0) | (((v5185 == 1) ? 0x1 : 0x0) & v5161))) | (((~(v5424) & ~(v5428)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v5365))
  t264 = zext<?>(v5727)
  t265 = extract<63:56>(v5743)
  t266 = extract<55:48>(v5743)
  t267 = extract<47:40>(v5743)
  t268 = extract<39:32>(v5743)
  t269 = extract<31:24>(v5743)
  t270 = extract<23:16>(v5743)
  t271 = extract<15:8>(v5743)
  t272 = extract<63:56>(v5807)
  t273 = extract<55:48>(v5807)
  t274 = extract<47:40>(v5807)
  t275 = extract<39:32>(v5807)
  t276 = extract<31:24>(v5807)
  t277 = extract<23:16>(v5807)
  t278 = extract<15:8>(v5807)
  t279 = extract<63:56>(v7158)
  t280 = extract<55:48>(v7158)
  t281 = extract<47:40>(v7158)
  t282 = extract<39:32>(v7158)
  t283 = extract<31:24>(v7158)
  t284 = extract<23:16>(v7158)
  t285 = extract<15:8>(v7158)
  t286 = extract<63:56>(v7208)
  t287 = extract<55:48>(v7208)
  t288 = extract<47:40>(v7208)
  t289 = extract<39:32>(v7208)
  t290 = extract<31:24>(v7208)
  t291 = extract<23:16>(v7208)
  t292 = extract<15:8>(v7208)
  t293 = extract<63:56>(v7316)
  t294 = extract<55:48>(v7316)
  t295 = extract<47:40>(v7316)
  t296 = extract<39:32>(v7316)
  t297 = extract<31:24>(v7316)
  t298 = extract<23:16>(v7316)
  t299 = extract<15:8>(v7316)
  t300 = extract<63:56>(v7581)
  t301 = extract<55:48>(v7581)
  t302 = extract<47:40>(v7581)
  t303 = extract<39:32>(v7581)
  t304 = extract<31:24>(v7581)
  t305 = extract<23:16>(v7581)
  t306 = extract<15:8>(v7581)
  t307 = extract<63:56>(v7686)
  t308 = extract<55:48>(v7686)
  t309 = extract<47:40>(v7686)
  t310 = extract<39:32>(v7686)
  t311 = extract<31:24>(v7686)
  t312 = extract<23:16>(v7686)
  t313 = extract<15:8>(v7686)
  t314 = extract<63:56>(v7791)
  t315 = extract<55:48>(v7791)
  t316 = extract<47:40>(v7791)
  t317 = extract<39:32>(v7791)
  t318 = extract<31:24>(v7791)
  t319 = extract<23:16>(v7791)
  t320 = extract<15:8>(v7791)
  t321 = extract<63:56>(v8171)
  t322 = extract<55:48>(v8171)
  t323 = extract<47:40>(v8171)
  t324 = extract<39:32>(v8171)
  t325 = extract<31:24>(v8171)
  t326 = extract<23:16>(v8171)
  t327 = extract<15:8>(v8171)
  t328 = extract<63:56>(v7844)
  t329 = extract<55:48>(v7844)
  t330 = extract<47:40>(v7844)
  t331 = extract<39:32>(v7844)
  t332 = extract<31:24>(v7844)
  t333 = extract<23:16>(v7844)
  t334 = extract<15:8>(v7844)
  t335 = extract<63:56>(v8329)
  t336 = extract<55:48>(v8329)
  t337 = extract<47:40>(v8329)
  t338 = extract<39:32>(v8329)
  t339 = extract<31:24>(v8329)
  t340 = extract<23:16>(v8329)
  t341 = extract<15:8>(v8329)
  t342 = extract<7:0>(v8746)
  t343 = (0x2 * extract<7:0>(v8746))
  t344 = (0x3 * extract<7:0>(v8746))
  t345 = (0x4 * extract<7:0>(v8746))
  t346 = (0x5 * extract<7:0>(v8746))
  t347 = (0x6 * extract<7:0>(v8746))
  t348 = (0x7 * extract<7:0>(v8746))
  t349 = (0x8 * extract<7:0>(v8746))
  t350 = (0x9 * extract<7:0>(v8746))
  t351 = (0xa * extract<7:0>(v8746))
  t352 = (0xb * extract<7:0>(v8746))
  t353 = (0xc * extract<7:0>(v8746))
  t354 = (0xd * extract<7:0>(v8746))
  t355 = (0xe * extract<7:0>(v8746))
  t356 = (0xf * extract<7:0>(v8746))
  t357 = (0x10 * extract<7:0>(v8746))
  t358 = (0x11 * extract<7:0>(v8746))
  t359 = (0x12 * extract<7:0>(v8746))
  t360 = (0x13 * extract<7:0>(v8746))
  t361 = (0x14 * extract<7:0>(v8746))
  t362 = (0x15 * extract<7:0>(v8746))
  t363 = (0x16 * extract<7:0>(v8746))
  t364 = (0x17 * extract<7:0>(v8746))
  t365 = (0x18 * extract<7:0>(v8746))
  t366 = (0x19 * extract<7:0>(v8746))
  t367 = (0x1a * extract<7:0>(v8746))
  t368 = (0x1b * extract<7:0>(v8746))
  t369 = (0x1c * extract<7:0>(v8746))
  t370 = (0x1d * extract<7:0>(v8746))
  t371 = (0x1e * extract<7:0>(v8746))
  t372 = (0x1f * extract<7:0>(v8746))
  t373 = (0x20 * extract<7:0>(v8746))
  t374 = (0x21 * extract<7:0>(v8746))
  t375 = (0x22 * extract<7:0>(v8746))
  t376 = (0x23 * extract<7:0>(v8746))
  t377 = (0x24 * extract<7:0>(v8746))
  t378 = (0x25 * extract<7:0>(v8746))
  t379 = (0x26 * extract<7:0>(v8746))
  t380 = (0x27 * extract<7:0>(v8746))
  t381 = (0x28 * extract<7:0>(v8746))
  t382 = (0x29 * extract<7:0>(v8746))
  t383 = (0x2a * extract<7:0>(v8746))
  t384 = (0x2b * extract<7:0>(v8746))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401fff12: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141869f97: mov rbp, rsp
    rbp = v2770;

    // 0x141869fa1: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x141869fd9: mov r9, rcx
    r9 = v2834;

    // 0x141869fe3: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x14186a014: imul rdx, r9
    rdx = v2904;

    // 0x14186a061: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x14186a084: mov rsi, r13
    rsi = v3019;

    // 0x14186a087: xor rsi, rdx
    rsi = v3035;

    // 0x14186a08e: mov rcx, rsi
    rcx = v3046;

    // 0x14186a095: mov rax, rsi
    rax = v3046;

    // 0x14186a0b0: mov rsi, r13
    rsi = v3019;

    // 0x14186a0b3: xor rsi, rdx
    rsi = v3086;

    // 0x14186a0ba: mov rcx, rsi
    rcx = v3097;

    // 0x14186a0c1: mov r8, rsi
    r8 = v3097;

    // 0x14186a0f0: mov rsi, r13
    rsi = v3019;

    // 0x14186a0f3: xor rsi, rdx
    rsi = v3164;

    // 0x14186a0fa: mov rcx, rsi
    rcx = v3175;

    // 0x14186a101: mov r8, rsi
    r8 = v3175;

    // 0x14186a126: mov r10, r13
    r10 = v3019;

    // 0x14186a129: xor r10, r9
    r10 = v3233;

    // 0x14186a130: mov rcx, r10
    rcx = v3244;

    // 0x14186a137: mov rsi, r10
    rsi = v3244;

    // 0x14186a162: mov r10, r13
    r10 = v3019;

    // 0x14186a165: xor r10, r9
    r10 = v3300;

    // 0x14186a16c: mov rcx, r10
    rcx = v3311;

    // 0x14186a173: mov rdi, r10
    rdi = v3311;

    // 0x14186a17a: shr rdi, cl
    rdi = v3326;

    // 0x14186a19f: mov r11, r13
    r11 = v3019;

    // 0x14186a1a2: xor r11, r10
    r11 = v3371;

    // 0x14186a1a9: mov rcx, r11
    rcx = v3382;

    // 0x14186a1b0: mov rsi, r11
    rsi = v3382;

    // 0x14186a1c4: mov r14, r13
    r14 = v3019;

    // 0x14186a1c7: xor r14, rbx
    r14 = v3411;

    // 0x14186a1ce: mov rcx, r14
    rcx = v3422;

    // 0x14186a1d5: mov r9, r14
    r9 = v3422;

    // 0x14186a1f7: mov r11, r13
    r11 = v3019;

    // 0x14186a1fa: xor r11, r10
    r11 = v3473;

    // 0x14186a201: mov rcx, r11
    rcx = v3484;

    // 0x14186a208: mov r14, r11
    r14 = v3484;

    // 0x14186a219: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2673;

    // 0x14186a21d: add r15, qword ptr [rdx + 0x158]
    r15 = t1;

    // 0x14186a22b: mov rax, qword ptr [rbp - 0xc0]
    rax = v2834;

    // 0x14186a232: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2792;

    // 0x14186a2a9: mov r9, rsi
    r9 = v3665;

    // 0x14186a2b3: mov rcx, r9
    rcx = v3678;

    // 0x14186a2ba: mov rax, r9
    rax = v3678;

    // 0x14186a2ce: mov r11, rsi
    r11 = v3665;

    // 0x14186a2d8: mov rcx, r11
    rcx = v3718;

    // 0x14186a2df: mov r14, r11
    r14 = v3718;

    // 0x14186a307: sete r15b
    r15 = t2;

    // 0x14186a319: mov r10, rsi
    r10 = v3665;

    // 0x14186a323: mov rcx, r10
    rcx = v3810;

    // 0x14186a32a: mov r11, r10
    r11 = v3810;

    // 0x14186a367: mov rcx, rsi
    rcx = v3889;

    // 0x14186a36e: mov r14, rsi
    r14 = v3889;

    // 0x14186a3af: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2792;

    // 0x14186a3b5: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2971;

    // 0x14186a3d1: or rax, rdi
    rax = v4007;

    // 0x14186a3e5: imul rdi, rax
    rdi = v4065;

    // 0x14186a3f3: imul r10, rax
    r10 = v4071;

    // 0x14186a433: mov r10, qword ptr [rbp - 0xc0]
    r10 = v2834;

    // 0x14186a43d: mov r8, rdi
    r8 = v4155;

    // 0x14186a444: mov r15, rdx
    r15 = v3996;

    // 0x14186a464: mov rax, rsi
    rax = v4005;

    // 0x14186a479: mov r14, rax
    r14 = v4224;

    // 0x14186a486: mov rax, rdi
    rax = v4206;

    // 0x14186a489: or rax, rcx
    rax = v4257;

    // 0x14186a49b: mov rdi, rax
    rdi = v4272;

    // 0x14186a4b2: or rax, rsi
    rax = v4323;

    // 0x14186a4bc: mov rdx, rax
    rdx = v4336;

    // 0x14186a4bf: or rdx, r8
    rdx = v4354;

    // 0x14186a4cf: imul rcx, rdx
    rcx = v4370;

    // 0x14186a4e7: mov rbx, rax
    rbx = v4389;

    // 0x14186a4f4: imul rcx, rdx
    rcx = v4399;

    // 0x14186a505: mov r9, rax
    r9 = v4407;

    // 0x14186a515: mov rax, qword ptr [rbp - 0x18]
    rax = v2875;

    // 0x14186a529: imul rcx, r10
    rcx = v4438;

    // 0x14186a54b: mov r12, qword ptr [rbp - 0x40]
    r12 = v2673;

    // 0x14186a54f: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x14186a56c: mov rax, rcx
    rax = v4492;

    // 0x14186a57f: imul rcx, r10
    rcx = v4534;

    // 0x14186a5a9: mov rdi, r8
    rdi = v4589;

    // 0x14186a5ac: imul rsi, r14
    rsi = v4573;

    // 0x14186a5b0: mov r8, r13
    r8 = v3019;

    // 0x14186a5c1: mov rax, r8
    rax = v4605;

    // 0x14186a5c7: mov rcx, rax
    rcx = v4616;

    // 0x14186a607: mov r10, rax
    r10 = v4693;

    // 0x14186a60c: imul rbx, qword ptr [r12 + 0x50]
    rbx = v2054;

    // 0x14186a619: imul r9, qword ptr [r12 + 0x100]
    r9 = v2055;

    // 0x14186a64d: add r10, rcx
    r10 = v4621;

    // 0x14186a652: mov r14, rdx
    r14 = v4783;

    // 0x14186a659: mov r15, qword ptr [r12 + 0x88]
    r15 = v2058;

    // 0x14186a669: lea edx, [r10 + r15]
    rdx = t3;

    // 0x14186a66d: mov esi, edx
    rsi = t3;

    // 0x14186a66f: sub edx, eax
    rdx = t3;

    // 0x14186a671: mov rcx, r15
    rcx = v4804;

    // 0x14186a674: shr rcx, 0x14
    rcx = t4;

    // 0x14186a678: mov rax, r10
    rax = v4775;

    // 0x14186a68b: and esi, ecx
    rsi = t5;

    // 0x14186a68d: and edx, ecx
    rdx = t6;

    // 0x14186a694: mov rcx, r15
    rcx = v4804;

    // 0x14186a697: shr rcx, 0x15
    rcx = t7;

    // 0x14186a69b: mov r8, r10
    r8 = v4775;

    // 0x14186a6a8: add r8d, ecx
    r8 = t8;

    // 0x14186a6af: seta bl
    rbx = t9;

    // 0x14186a6bb: add r8d, ebx
    r8 = t10;

    // 0x14186a6be: mov r9d, r8d
    r9 = t10;

    // 0x14186a6c1: sub r8d, eax
    r8 = t10;

    // 0x14186a6c4: sub r8d, r11d
    r8 = t10;

    // 0x14186a6c7: mov r12d, r8d
    r12 = t10;

    // 0x14186a6ca: shl r8, 0x15
    r8 = t11;

    // 0x14186a6ce: or r8, rdx
    r8 = t12;

    // 0x14186a6db: mov r14, r10
    r14 = v4775;

    // 0x14186a6e5: mov rdx, r15
    rdx = v4804;

    // 0x14186a6e8: shr rdx, 0x29
    rdx = t13;

    // 0x14186a6ec: mov rsi, r10
    rsi = v4775;

    // 0x14186a6f5: mov rdx, rsi
    rdx = v5057;

    // 0x14186a704: and r9d, esi
    r9 = t14;

    // 0x14186a707: and r12d, esi
    r12 = t15;

    // 0x14186a70a: mov rdi, r15
    rdi = v4804;

    // 0x14186a70d: shr rdi, 0x2a
    rdi = t16;

    // 0x14186a71f: add r14d, edi
    r14 = t17;

    // 0x14186a727: seta dil
    rdi = t18;

    // 0x14186a72e: add ecx, ebx
    rcx = t19;

    // 0x14186a738: sete sil
    rsi = t20;

    // 0x14186a73c: mov ecx, esi
    rcx = t21;

    // 0x14186a73e: and ecx, ebx
    rcx = t22;

    // 0x14186a740: or ecx, edi
    rcx = t23;

    // 0x14186a76d: add r14d, ecx
    r14 = t24;

    // 0x14186a770: mov ebx, r14d
    rbx = t24;

    // 0x14186a779: and ebx, r9d
    rbx = t25;

    // 0x14186a77c: sub r14d, edx
    r14 = t24;

    // 0x14186a77f: sub r14d, eax
    r14 = t24;

    // 0x14186a782: mov r11d, r14d
    r11 = t24;

    // 0x14186a785: and r11d, r9d
    r11 = t26;

    // 0x14186a788: shl r14, 0x2a
    r14 = t27;

    // 0x14186a796: mov r9, qword ptr [rbp - 0x18]
    r9 = v4996;

    // 0x14186a79a: and r9, rdx
    r9 = t28;

    // 0x14186a79d: or r9, r14
    r9 = t29;

    // 0x14186a7a4: mov r14, r15
    r14 = v4804;

    // 0x14186a7a7: shr r14, 0x3f
    r14 = t30;

    // 0x14186a7ab: mov r12, r10
    r12 = v4775;

    // 0x14186a7b2: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4783;

    // 0x14186a7ba: xor r12b, r14b
    r12 = t31;

    // 0x14186a7c5: shr r15, 0x3e
    r15 = t32;

    // 0x14186a7cc: xor r10b, r12b
    r10 = t31;

    // 0x14186a7d2: seta r9b
    r9 = t33;

    // 0x14186a7d6: and sil, byte ptr [rbp - 0x58]
    rsi = t34;

    // 0x14186a7da: or dil, sil
    rdi = t35;

    // 0x14186a7dd: add ecx, dword ptr [rbp - 0x20]
    rcx = t36;

    // 0x14186a7e6: sete cl
    rcx = t37;

    // 0x14186a7e9: and cl, dil
    rcx = t38;

    // 0x14186a7ec: or cl, r9b
    rcx = t39;

    // 0x14186a7ef: xor cl, r10b
    rcx = t40;

    // 0x14186a7f5: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2673;

    // 0x14186a7f9: mov rsi, qword ptr [rdx]
    rsi = v2710;

    // 0x14186a800: mov r10, qword ptr [rdx + 8]
    r10 = v2048;

    // 0x14186a804: mov rsi, qword ptr [rdx + 0x30]
    rsi = v2050;

    // 0x14186a824: mov rsi, qword ptr [rdx + 0xe8]
    rsi = v2051;

    // 0x14186a832: mov rsi, qword ptr [rdx + 0xf8]
    rsi = v2053;

    // 0x14186a83d: mov rsi, qword ptr [rdx + 0x120]
    rsi = v2057;

    // 0x14186a84b: mov rsi, qword ptr [rdx + 0x150]
    rsi = v2403;

    // 0x14186a86f: mov rsi, qword ptr [rdx + 0x170]
    rsi = v2049;

    // 0x14186a895: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v2924;

    // 0x14186a8b4: mov rdi, qword ptr [rbp - 0x90]
    rdi = v4458;

    // 0x14186a8de: xor al, cl
    rax = t41;

    // 0x14186a8e0: movzx eax, al
    rax = t42;

    // 0x14186a8e3: shl rax, 0x3f
    rax = t43;

    // 0x14186a8e7: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5345;

    // 0x14186a8eb: btr rcx, 0x3f
    rcx = t44;

    // 0x14186a8f0: or rcx, rax
    rcx = t45;

    // 0x14186a8f7: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4757;

    // 0x14186a902: mov rax, rcx
    rax = v5743;

    // 0x14186a905: sub rax, rdx
    rax = t46;

    // 0x14186a912: add rcx, rax
    rcx = t47;

    // 0x14186a922: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2971;

    // 0x14186a926: imul rcx, rdx
    rcx = v5783;

    // 0x14186a92a: add rax, rcx
    rax = t48;

    // 0x14186a937: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4623;

    // 0x14186a942: mov al, byte ptr [rbp - 1]
    rax = t49;

    // 0x14186a945: or al, dl
    rax = t50;

    // 0x14186a94e: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3526;

    // 0x14186a955: sub rcx, rdx
    rcx = t51;

    // 0x14186a962: add rsi, rcx
    rsi = t52;

    // 0x14186a968: imul rsi, rcx
    rsi = v5853;

    // 0x14186a96c: add rsi, rdx
    rsi = t53;

    // 0x14186a979: mov rax, rbx
    rax = v5536;

    // 0x14186a994: add rdx, rdi
    rdx = v5890;

    // 0x14186a99b: add r8, rdx
    r8 = v5901;

    // 0x14186a99e: mov r13, r8
    r13 = v5913;

    // 0x14186a9b6: mov rdi, rax
    rdi = v5896;

    // 0x14186a9cf: mov r12, rax
    r12 = v5896;

    // 0x14186a9dc: mov rax, rdx
    rax = v5931;

    // 0x14186a9e4: mov rbx, rdx
    rbx = v5966;

    // 0x14186a9ef: mov r14, r13
    r14 = v5921;

    // 0x14186aa04: or r12, r11
    r12 = v5957;

    // 0x14186aa0f: mov rdi, r13
    rdi = v5921;

    // 0x14186aa15: add rdx, r13
    rdx = v5921;

    // 0x14186aa25: or r14, rdx
    r14 = v6069;

    // 0x14186aa51: mov rsi, qword ptr [rbp - 0x80]
    rsi = v4492;

    // 0x14186aa65: imul rdx, rcx
    rdx = v6163;

    // 0x14186aa7d: mov rdi, r9
    rdi = v5665;

    // 0x14186aa80: xor rdi, rdx
    rdi = v6191;

    // 0x14186aa87: mov rcx, rdi
    rcx = v6202;

    // 0x14186aa8e: mov rsi, rdi
    rsi = v6202;

    // 0x14186aaa5: mov r11, r9
    r11 = v5665;

    // 0x14186aaa8: xor r11, r8
    r11 = v6238;

    // 0x14186aaaf: mov rcx, r11
    rcx = v6249;

    // 0x14186aab6: mov rdi, r11
    rdi = v6249;

    // 0x14186aad8: mov r11, r9
    r11 = v5665;

    // 0x14186aadb: xor r11, r8
    r11 = v6300;

    // 0x14186aae2: mov rcx, r11
    rcx = v6311;

    // 0x14186aae9: mov rbx, r11
    rbx = v6311;

    // 0x14186ab21: mov r11, r9
    r11 = v5665;

    // 0x14186ab2b: xor r11, rdi
    r11 = v6377;

    // 0x14186ab32: mov rcx, r11
    rcx = v6399;

    // 0x14186ab39: mov rbx, r11
    rbx = v6399;

    // 0x14186ab6d: mov r11, r9
    r11 = v5665;

    // 0x14186ab70: xor r11, r8
    r11 = v6471;

    // 0x14186ab77: mov rcx, r11
    rcx = v6482;

    // 0x14186ab7e: mov rbx, r11
    rbx = v6482;

    // 0x14186abbd: mov r9, qword ptr [rbp - 0xd8]
    r9 = v3019;

    // 0x14186abc4: mov r8, r9
    r8 = v6554;

    // 0x14186abc7: xor r8, rsi
    r8 = v6552;

    // 0x14186abce: mov rcx, r8
    rcx = v6565;

    // 0x14186abd5: mov rbx, r8
    rbx = v6565;

    // 0x14186abf7: mov rsi, rbx
    rsi = v6623;

    // 0x14186ac0f: sub rcx, rdx
    rcx = v6647;

    // 0x14186ac12: imul rcx, qword ptr [rbp - 0x30]
    rcx = v6649;

    // 0x14186ac17: add rcx, rdx
    rcx = v6657;

    // 0x14186ac2f: add rdx, rcx
    rdx = v6661;

    // 0x14186ac3c: mov rdi, r9
    rdi = v6554;

    // 0x14186ac3f: xor rdi, rsi
    rdi = v6699;

    // 0x14186ac46: mov rcx, rdi
    rcx = v6710;

    // 0x14186ac4d: mov r8, rdi
    r8 = v6710;

    // 0x14186ac79: mov r15, qword ptr [rbp - 0xe0]
    r15 = v4257;

    // 0x14186ac80: imul rsi, r15
    rsi = v6770;

    // 0x14186ac84: mov rdi, r8
    rdi = v6750;

    // 0x14186ac97: mov r14, qword ptr [rbp - 0x70]
    r14 = v3665;

    // 0x14186aca2: mov rcx, r14
    rcx = v6813;

    // 0x14186aca9: mov r8, r14
    r8 = v6813;

    // 0x14186acd2: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v4206;

    // 0x14186acdd: lea rdi, [rsi + rcx]
    rdi = v6780;

    // 0x14186ace4: mov r11, r8
    r11 = v6863;

    // 0x14186aced: sub r11, rcx
    r11 = v6907;

    // 0x14186acfd: mov r8, qword ptr [rbp - 0xf0]
    r8 = v4323;

    // 0x14186ad04: imul rcx, r8
    rcx = v6925;

    // 0x14186ad2c: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v4237;

    // 0x14186ad37: add rcx, rdx
    rcx = v6975;

    // 0x14186ad3a: mov r14, rcx
    r14 = v6989;

    // 0x14186ad44: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2792;

    // 0x14186ad4e: mov r13, qword ptr [rbp - 0x118]
    r13 = v5646;

    // 0x14186ad55: mov rdx, r13
    rdx = v7027;

    // 0x14186ad65: imul rcx, r10
    rcx = t54;

    // 0x14186ad69: sub rcx, rdx
    rcx = v7040;

    // 0x14186ad6c: mov rsi, qword ptr [rbp - 0x30]
    rsi = v4290;

    // 0x14186ad70: or rsi, qword ptr [rbp - 0x28]
    rsi = v7052;

    // 0x14186ad78: imul rcx, rsi
    rcx = v7044;

    // 0x14186ad7c: add rcx, rdx
    rcx = v7072;

    // 0x14186ad7f: sub r10, rcx
    r10 = t55;

    // 0x14186ad82: mov rdx, r10
    rdx = v7084;

    // 0x14186ad85: mov r11, qword ptr [rbp - 0x100]
    r11 = v4272;

    // 0x14186ad8c: imul rdx, r11
    rdx = v7092;

    // 0x14186ad90: mov rsi, qword ptr [rbp - 0x58]
    rsi = v5551;

    // 0x14186ad94: sub rsi, rcx
    rsi = t56;

    // 0x14186ad97: add rcx, rdx
    rcx = t57;

    // 0x14186ad9a: sub rsi, rdx
    rsi = t58;

    // 0x14186ad9d: sub r10, rdx
    r10 = t59;

    // 0x14186ada0: imul rsi, r8
    rsi = v7118;

    // 0x14186ada4: add rcx, rsi
    rcx = t60;

    // 0x14186ada7: sub r10, rsi
    r10 = t61;

    // 0x14186adae: add r10, rcx
    r10 = v7138;

    // 0x14186adb1: mov r9, qword ptr [rbp - 0x40]
    r9 = v2673;

    // 0x14186adbc: mov rcx, qword ptr [rbp - 0x138]
    rcx = v5510;

    // 0x14186adc3: mov rdx, qword ptr [rbp - 0x130]
    rdx = v5577;

    // 0x14186adca: sub rcx, rdx
    rcx = t62;

    // 0x14186adcd: mov r14, qword ptr [rbp - 0x158]
    r14 = v4363;

    // 0x14186add4: imul rcx, r14
    rcx = v7194;

    // 0x14186add8: add rcx, rdx
    rcx = t63;

    // 0x14186aded: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3665;

    // 0x14186adf4: imul rcx, r15
    rcx = v7235;

    // 0x14186ae02: add rax, rcx
    rax = v7243;

    // 0x14186ae0b: mov r8, qword ptr [rbp - 0x170]
    r8 = v4336;

    // 0x14186ae12: imul rax, r8
    rax = v7283;

    // 0x14186ae16: add rax, rdx
    rax = v7293;

    // 0x14186ae1d: mov rax, qword ptr [rbp - 0x150]
    rax = v4708;

    // 0x14186ae28: mov al, byte ptr [rbp - 0xb]
    rax = t64;

    // 0x14186ae37: or r11, r8
    r11 = v7094;

    // 0x14186ae41: or rcx, r11
    rcx = v7356;

    // 0x14186ae4e: imul rax, rcx
    rax = v7383;

    // 0x14186ae5f: imul rsi, qword ptr [rbp - 0x108]
    rsi = v4488;

    // 0x14186ae67: mov rdi, qword ptr [rbp - 0x178]
    rdi = v4047;

    // 0x14186ae6e: mov rax, qword ptr [rbp - 0x120]
    rax = v5536;

    // 0x14186ae83: mov rbx, qword ptr [rbp - 0x128]
    rbx = v5523;

    // 0x14186aea3: add rbx, rdx
    rbx = v7430;

    // 0x14186aea6: add rbx, rdi
    rbx = v7425;

    // 0x14186aea9: mov r10, qword ptr [rbp - 0xc0]
    r10 = v2834;

    // 0x14186aeb0: mov r11, qword ptr [rbp - 0x48]
    r11 = v2792;

    // 0x14186aeb7: add rax, qword ptr [rbp - 0x88]
    rax = v5896;

    // 0x14186aefc: or rax, r13
    rax = v7553;

    // 0x14186aeff: mov rdx, qword ptr [rbp - 0x140]
    rdx = v5538;

    // 0x14186af06: sub rdx, rax
    rdx = v7567;

    // 0x14186af09: imul rdx, r14
    rdx = v7569;

    // 0x14186af0d: add rdx, rax
    rdx = v7577;

    // 0x14186af17: mov rbx, r9
    rbx = v7166;

    // 0x14186af24: mov rsi, r11
    rsi = v7452;

    // 0x14186af37: mov r11, qword ptr [rbp - 0xd8]
    r11 = v3019;

    // 0x14186af3e: add r11, rdx
    r11 = v7615;

    // 0x14186af41: mov rdi, qword ptr [rbp - 0x28]
    rdi = v4155;

    // 0x14186af45: mov r9, qword ptr [rbp - 0x180]
    r9 = v4305;

    // 0x14186af4c: or r9, rdi
    r9 = v7635;

    // 0x14186af4f: imul r9, r11
    r9 = v7625;

    // 0x14186af56: add rdx, qword ptr [rbp - 0x18]
    rdx = v5743;

    // 0x14186af6a: imul rdx, r8
    rdx = v7656;

    // 0x14186af6e: add rax, rdx
    rax = v7682;

    // 0x14186af85: mov r9, rsi
    r9 = v7604;

    // 0x14186af88: mov rsi, qword ptr [rbp - 0x58]
    rsi = v5551;

    // 0x14186af8c: sub rsi, rax
    rsi = t65;

    // 0x14186af99: add rdx, rsi
    rdx = t66;

    // 0x14186afa2: mov sil, byte ptr [rbp - 0xa]
    rsi = t67;

    // 0x14186afa6: or sil, byte ptr [rbp - 1]
    rsi = t67;

    // 0x14186afaa: or sil, bl
    rsi = t67;

    // 0x14186afad: and sil, byte ptr [rbp - 7]
    rsi = t68;

    // 0x14186afb5: or rsi, r8
    rsi = v7291;

    // 0x14186afb8: imul rsi, rdx
    rsi = v7728;

    // 0x14186afc9: add r14, rsi
    r14 = t69;

    // 0x14186afd9: mov r8, r9
    r8 = v7714;

    // 0x14186afdc: mov rsi, qword ptr [rbp - 0x148]
    rsi = v5564;

    // 0x14186afe3: sub rsi, rax
    rsi = t70;

    // 0x14186aff0: add rdx, rsi
    rdx = t71;

    // 0x14186aff3: imul rdx, rcx
    rdx = v7822;

    // 0x14186b004: add r12, rdx
    r12 = t72;

    // 0x14186b007: mov rbx, r10
    rbx = v7454;

    // 0x14186b00c: mov r15, rbx
    r15 = v7854;

    // 0x14186b00f: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5590;

    // 0x14186b02f: mov rax, rbx
    rax = v7865;

    // 0x14186b035: mov rdi, rax
    rdi = v7879;

    // 0x14186b038: add rdx, r9
    rdx = v7871;

    // 0x14186b03b: mov rax, qword ptr [rbp - 0x68]
    rax = v5603;

    // 0x14186b047: add rsi, rdx
    rsi = v7886;

    // 0x14186b04a: add rdi, rcx
    rdi = v7863;

    // 0x14186b05a: mov r13, qword ptr [rbp - 0x98]
    r13 = v6099;

    // 0x14186b061: mov r11, r13
    r11 = v7930;

    // 0x14186b072: mov rax, qword ptr [rbp - 0x38]
    rax = v6023;

    // 0x14186b07d: mov r10, rax
    r10 = v7946;

    // 0x14186b080: mov r9, rdx
    r9 = v7947;

    // 0x14186b083: add r9, rcx
    r9 = v7942;

    // 0x14186b086: add r9, r11
    r9 = v7934;

    // 0x14186b093: mov rax, rbx
    rax = v7865;

    // 0x14186b0a7: add rdx, r11
    rdx = v7982;

    // 0x14186b0ae: add r15, rdx
    r15 = v7986;

    // 0x14186b0b4: mov rcx, r8
    rcx = v7808;

    // 0x14186b0b9: mov rdx, rax
    rdx = v7975;

    // 0x14186b0bc: sub rdx, qword ptr [rbp - 0x60]
    rdx = v8017;

    // 0x14186b0c0: mov r11, r15
    r11 = v7998;

    // 0x14186b0c3: sbb r11, qword ptr [rbp - 0x68]
    r11 = v8027;

    // 0x14186b0c7: add r10, rdx
    r10 = v8019;

    // 0x14186b0d5: add rdi, r10
    rdi = v8057;

    // 0x14186b0db: mov r8, qword ptr [rbp - 0x40]
    r8 = v2673;

    // 0x14186b0f4: add rdx, qword ptr [rbp - 0x38]
    rdx = v6023;

    // 0x14186b0fb: sub rdx, r10
    rdx = v8115;

    // 0x14186b0fe: sbb r11, r9
    r11 = v8123;

    // 0x14186b109: add rdi, rdx
    rdi = v8151;

    // 0x14186b10f: mov rcx, qword ptr [rbp - 0x188]
    rcx = v4723;

    // 0x14186b11d: sub rax, r10
    rax = v7975;

    // 0x14186b120: sbb r15, r9
    r15 = v7998;

    // 0x14186b123: sub rax, rdx
    rax = v8184;

    // 0x14186b126: sbb r15, r11
    r15 = v8192;

    // 0x14186b129: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v4007;

    // 0x14186b138: add rax, rdi
    rax = v8155;

    // 0x14186b153: mov r9, r8
    r9 = v8077;

    // 0x14186b160: mov rdx, qword ptr [rbp - 0x160]
    rdx = v5616;

    // 0x14186b167: imul rax, rdx
    rax = t73;

    // 0x14186b16b: mov rcx, qword ptr [rbp - 0x90]
    rcx = v5665;

    // 0x14186b172: sub rax, rcx
    rax = v8281;

    // 0x14186b175: mov rdi, qword ptr [rbp - 0x30]
    rdi = v7054;

    // 0x14186b179: imul rax, rdi
    rax = v8287;

    // 0x14186b17d: sub rdx, rcx
    rdx = v8279;

    // 0x14186b180: add rcx, rax
    rcx = v8297;

    // 0x14186b183: sub rdx, rax
    rdx = t74;

    // 0x14186b186: imul rdx, qword ptr [rbp - 0x70]
    rdx = v8317;

    // 0x14186b18b: add rdx, rcx
    rdx = t75;

    // 0x14186b195: mov rax, qword ptr [rbp - 0x190]
    rax = v4079;

    // 0x14186b19c: mov rsi, qword ptr [rbp - 0x168]
    rsi = v5629;

    // 0x14186b1a6: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v4100;

    // 0x14186b1b1: add rdx, rcx
    rdx = v8359;

    // 0x14186b1b4: add rdx, qword ptr [rbp - 0x198]
    rdx = v4740;

    // 0x14186b1e9: sub rax, rcx
    rax = v8415;

    // 0x14186b1ec: imul rax, qword ptr [rbp - 0xe0]
    rax = v8417;

    // 0x14186b1f4: add rax, rcx
    rax = v8425;

    // 0x14186b1f7: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v6750;

    // 0x14186b216: mov rdx, qword ptr [rbp - 0x80]
    rdx = v6863;

    // 0x14186b21d: sub rdx, rcx
    rdx = v8463;

    // 0x14186b220: mov rsi, rdx
    rsi = v8471;

    // 0x14186b234: mov r10, qword ptr [rbp - 0xf8]
    r10 = v4237;

    // 0x14186b23f: add rax, rcx
    rax = v8491;

    // 0x14186b24f: add rcx, rdx
    rcx = v8515;

    // 0x14186b263: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v6594;

    // 0x14186b286: add rdx, rcx
    rdx = v8556;

    // 0x14186b289: imul rdx, rdi
    rdx = v8558;

    // 0x14186b29e: imul rdi, qword ptr [rbp - 0x100]
    rdi = v8580;

    // 0x14186b2b6: imul r8, qword ptr [rbp - 0xf0]
    r8 = v8596;

    // 0x14186b2c8: add rax, qword ptr [rbp - 0xc8]
    rax = v2849;

    // 0x14186b2d8: add rax, rcx
    rax = v8652;

    // 0x14186b2ef: mov r12, r9
    r12 = v8275;

    // 0x14186b2f9: pop rbp
    rbp = v2057;

    // 0x1403cb690: mov rsp, r12
    rsp = v8686;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7158;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7208;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7297;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7316;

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
    r9 = v7581;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7686;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7791;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8171;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7844;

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
    rdx = v8329;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403cb6a0: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t76;
    *(uint8_t*)0x7fff001fee4e = t77;
    *(uint8_t*)0x7fff001fee4d = t78;
    *(uint8_t*)0x7fff001fee4c = t79;
    *(uint8_t*)0x7fff001fee4b = t80;
    *(uint8_t*)0x7fff001fee4a = t81;
    *(uint8_t*)0x7fff001fee49 = t82;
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
    *(uint8_t*)0x7fff001fee77 = t83;
    *(uint8_t*)0x7fff001fee76 = t84;
    *(uint8_t*)0x7fff001fee75 = t85;
    *(uint8_t*)0x7fff001fee74 = t86;
    *(uint8_t*)0x7fff001fee73 = t87;
    *(uint8_t*)0x7fff001fee72 = t88;
    *(uint8_t*)0x7fff001fee71 = t89;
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
    *(uint8_t*)0x7fff001fee97 = t90;
    *(uint8_t*)0x7fff001fee96 = t91;
    *(uint8_t*)0x7fff001fee95 = t92;
    *(uint8_t*)0x7fff001fee94 = t93;
    *(uint8_t*)0x7fff001fee93 = t94;
    *(uint8_t*)0x7fff001fee92 = t95;
    *(uint8_t*)0x7fff001fee91 = t96;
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
    *(uint8_t*)0x7fff001feecf = t97;
    *(uint8_t*)0x7fff001feece = t98;
    *(uint8_t*)0x7fff001feecd = t99;
    *(uint8_t*)0x7fff001feecc = t100;
    *(uint8_t*)0x7fff001feecb = t101;
    *(uint8_t*)0x7fff001feeca = t102;
    *(uint8_t*)0x7fff001feec9 = t103;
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
    *(uint8_t*)0x7fff001fee27 = t104;
    *(uint8_t*)0x7fff001fee26 = t105;
    *(uint8_t*)0x7fff001fee25 = t106;
    *(uint8_t*)0x7fff001fee24 = t107;
    *(uint8_t*)0x7fff001fee23 = t108;
    *(uint8_t*)0x7fff001fee22 = t109;
    *(uint8_t*)0x7fff001fee21 = t110;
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t111;
    *(uint8_t*)0x7fff001fef2e = t112;
    *(uint8_t*)0x7fff001fef2d = t113;
    *(uint8_t*)0x7fff001fef2c = t114;
    *(uint8_t*)0x7fff001fef2b = t115;
    *(uint8_t*)0x7fff001fef2a = t116;
    *(uint8_t*)0x7fff001fef29 = t117;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t118;
    *(uint8_t*)0x7fff001fef3e = t119;
    *(uint8_t*)0x7fff001fef3d = t120;
    *(uint8_t*)0x7fff001fef3c = t121;
    *(uint8_t*)0x7fff001fef3b = t122;
    *(uint8_t*)0x7fff001fef3a = t123;
    *(uint8_t*)0x7fff001fef39 = t124;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t125;
    *(uint8_t*)0x7fff001fef46 = t126;
    *(uint8_t*)0x7fff001fef45 = t127;
    *(uint8_t*)0x7fff001fef44 = t128;
    *(uint8_t*)0x7fff001fef43 = t129;
    *(uint8_t*)0x7fff001fef42 = t130;
    *(uint8_t*)0x7fff001fef41 = t131;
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
    *(uint8_t*)0x7fff001fef67 = t132;
    *(uint8_t*)0x7fff001fef66 = t133;
    *(uint8_t*)0x7fff001fef65 = t134;
    *(uint8_t*)0x7fff001fef64 = t135;
    *(uint8_t*)0x7fff001fef63 = t136;
    *(uint8_t*)0x7fff001fef62 = t137;
    *(uint8_t*)0x7fff001fef61 = t138;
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
    *(uint8_t*)0x7fff001fef97 = t139;
    *(uint8_t*)0x7fff001fef96 = t140;
    *(uint8_t*)0x7fff001fef95 = t141;
    *(uint8_t*)0x7fff001fef94 = t142;
    *(uint8_t*)0x7fff001fef93 = t143;
    *(uint8_t*)0x7fff001fef92 = t144;
    *(uint8_t*)0x7fff001fef91 = t145;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t146;
    *(uint8_t*)0x7fff001fef9e = t147;
    *(uint8_t*)0x7fff001fef9d = t148;
    *(uint8_t*)0x7fff001fef9c = t149;
    *(uint8_t*)0x7fff001fef9b = t150;
    *(uint8_t*)0x7fff001fef9a = t151;
    *(uint8_t*)0x7fff001fef99 = t152;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t153;
    *(uint8_t*)0x7fff001fefb6 = t154;
    *(uint8_t*)0x7fff001fefb5 = t155;
    *(uint8_t*)0x7fff001fefb4 = t156;
    *(uint8_t*)0x7fff001fefb3 = t157;
    *(uint8_t*)0x7fff001fefb2 = t158;
    *(uint8_t*)0x7fff001fefb1 = t159;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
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

    // 0x1403ede63: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401fff23: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401fff34: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141869f96: push rbp
    *(uint8_t*)0x7fff001fee37 = t132;
    *(uint8_t*)0x7fff001fee36 = t133;
    *(uint8_t*)0x7fff001fee35 = t134;
    *(uint8_t*)0x7fff001fee34 = t135;
    *(uint8_t*)0x7fff001fee33 = t136;
    *(uint8_t*)0x7fff001fee32 = t137;
    *(uint8_t*)0x7fff001fee31 = t138;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141869fc0: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xa49040d65deb313b;

    // 0x141869fc3: setb byte ptr [rbp - 0xb]
    *(uint8_t*)0x7fff001fee25 = 0x0;

    // 0x141869fd3: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xa49040d65deb313c;

    // 0x141869fdc: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v2834;

    // 0x141869feb: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x3d;
    *(uint64_t*)0x7fff001fed68 = v2849;

    // 0x141869ff2: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xee;
    *(uint64_t*)0x7fff001fedf0 = v2673;

    // 0x14186a000: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2875;

    // 0x14186a01e: mov qword ptr [rbp - 0xa0], r8
    *(uint64_t*)0x7fff001fed90 = v2924;

    // 0x14186a031: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0xe5;
    *(uint8_t*)0x7fff001fedee = 0x95;
    *(uint8_t*)0x7fff001feded = 0xb4;
    *(uint8_t*)0x7fff001fedec = 0x9c;
    *(uint8_t*)0x7fff001fedeb = 0xa6;
    *(uint8_t*)0x7fff001fedea = 0xbc;
    *(uint8_t*)0x7fff001fede9 = 0x94;
    *(uint64_t*)0x7fff001fede8 = v2792;

    // 0x14186a035: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x19bdfbd204a8254e;

    // 0x14186a03b: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v2971;

    // 0x14186a058: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x345fb6725fad9410;

    // 0x14186a05e: mov dword ptr [rbp - 0x4c], eax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x1;
    *(uint32_t*)0x7fff001fede4 = 0x1;

    // 0x14186a073: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x345fb6725fad940f;

    // 0x14186a076: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14186a0e2: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3146;

    // 0x14186a115: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v3082;

    // 0x14186a18a: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3342;

    // 0x14186a224: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = t160;
    *(uint8_t*)0x7fff001fed9e = t161;
    *(uint8_t*)0x7fff001fed9d = t162;
    *(uint8_t*)0x7fff001fed9c = t163;
    *(uint8_t*)0x7fff001fed9b = t164;
    *(uint8_t*)0x7fff001fed9a = t165;
    *(uint8_t*)0x7fff001fed99 = t166;
    *(uint64_t*)0x7fff001fed98 = v3526;

    // 0x14186a23f: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0xba;

    // 0x14186a242: mov qword ptr [rbp - 0xb0], rdi
    *(uint64_t*)0x7fff001fed80 = v3367;

    // 0x14186a25c: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x8f72c1dd83434439;

    // 0x14186a25f: sete byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x14186a275: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x4cc7e6a13c28a20e;

    // 0x14186a278: sete byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x14186a27f: mov byte ptr [rbp - 9], bl
    *(uint8_t*)0x7fff001fee27 = 0x1;

    // 0x14186a28c: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xf2ff91df4a6e41d1;

    // 0x14186a28f: sete byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x14186a297: mov byte ptr [rbp - 0xa], dil
    *(uint8_t*)0x7fff001fee26 = 0x1;

    // 0x14186a304: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x4df58a240a30bb32;

    // 0x14186a315: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v3665;

    // 0x14186a33e: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v3754;

    // 0x14186a34f: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x886a14f5f875a5ba;

    // 0x14186a38c: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x568e63abe0eb8aff;

    // 0x14186a3bb: mov qword ptr [rbp - 0x1a0], rdi
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v4007;

    // 0x14186a3c7: mov byte ptr [rbp - 7], al
    *(uint8_t*)0x7fff001fee29 = 0xba;

    // 0x14186a3d4: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v4047;

    // 0x14186a404: mov qword ptr [rbp - 0x190], r11
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v4079;

    // 0x14186a418: mov qword ptr [rbp - 0x1a8], r10
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v4100;

    // 0x14186a429: setne byte ptr [rbp - 6]
    *(uint8_t*)0x7fff001fee2a = 0x1;

    // 0x14186a440: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4155;

    // 0x14186a45d: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4206;

    // 0x14186a472: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4237;

    // 0x14186a47f: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4257;

    // 0x14186a48c: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4272;

    // 0x14186a497: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4290;

    // 0x14186a4a1: mov qword ptr [rbp - 0x180], rdi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v4305;

    // 0x14186a4ab: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4323;

    // 0x14186a4b5: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v4336;

    // 0x14186a4d3: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v4363;

    // 0x14186a537: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v4458;

    // 0x14186a561: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v4492;

    // 0x14186a565: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xf0;
    *(uint64_t*)0x7fff001fed28 = v4488;

    // 0x14186a5cd: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v4623;

    // 0x14186a5e7: mov qword ptr [rbp - 0xd8], r13
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3019;

    // 0x14186a612: mov qword ptr [rbp - 0x150], rbx
    *(uint8_t*)0x7fff001fece7 = t167;
    *(uint8_t*)0x7fff001fece6 = t168;
    *(uint8_t*)0x7fff001fece5 = t169;
    *(uint8_t*)0x7fff001fece4 = t170;
    *(uint8_t*)0x7fff001fece3 = t171;
    *(uint8_t*)0x7fff001fece2 = t172;
    *(uint8_t*)0x7fff001fece1 = t173;
    *(uint64_t*)0x7fff001fece0 = v4708;

    // 0x14186a622: mov qword ptr [rbp - 0x188], r9
    *(uint8_t*)0x7fff001fecaf = t174;
    *(uint8_t*)0x7fff001fecae = t175;
    *(uint8_t*)0x7fff001fecad = t176;
    *(uint8_t*)0x7fff001fecac = t177;
    *(uint8_t*)0x7fff001fecab = t178;
    *(uint8_t*)0x7fff001fecaa = t179;
    *(uint8_t*)0x7fff001feca9 = t180;
    *(uint64_t*)0x7fff001feca8 = v4723;

    // 0x14186a635: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v4740;

    // 0x14186a649: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v4757;

    // 0x14186a655: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v4783;

    // 0x14186a669: lea edx, [r10 + r15]
    *(bytes<0>*)<sym> = t181;

    // 0x14186a68b: and esi, ecx
    *(bytes<0>*)<sym> = t182;

    // 0x14186a68d: and edx, ecx
    *(bytes<0>*)<sym> = t182;

    // 0x14186a6a8: add r8d, ecx
    *(bytes<0>*)<sym> = t183;

    // 0x14186a6ad: cmp edi, esi
    *(bytes<0>*)<sym> = t184;

    // 0x14186a6b5: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14186a6bb: add r8d, ebx
    *(bytes<0>*)<sym> = t185;

    // 0x14186a6d1: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t186;
    *(uint8_t*)0x7fff001fee1e = t187;
    *(uint8_t*)0x7fff001fee1d = t188;
    *(uint8_t*)0x7fff001fee1c = t189;
    *(uint8_t*)0x7fff001fee1b = t190;
    *(uint8_t*)0x7fff001fee1a = t191;
    *(uint8_t*)0x7fff001fee19 = t192;
    *(uint64_t*)0x7fff001fee18 = v4996;

    // 0x14186a6f8: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v5057;

    // 0x14186a704: and r9d, esi
    *(bytes<0>*)<sym> = t193;

    // 0x14186a707: and r12d, esi
    *(bytes<0>*)<sym> = t193;

    // 0x14186a711: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t194;
    *(uint8_t*)0x7fff001fee16 = t195;
    *(uint8_t*)0x7fff001fee15 = t196;
    *(uint8_t*)0x7fff001fee14 = t197;
    *(uint8_t*)0x7fff001fee13 = t198;
    *(uint8_t*)0x7fff001fee12 = t199;
    *(uint8_t*)0x7fff001fee11 = t200;
    *(uint64_t*)0x7fff001fee10 = v5097;

    // 0x14186a71b: mov dword ptr [rbp - 0x60], r8d
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x14186a71f: add r14d, edi
    *(bytes<0>*)<sym> = t201;

    // 0x14186a724: cmp r13d, r9d
    *(bytes<0>*)<sym> = t202;

    // 0x14186a72b: mov dword ptr [rbp - 0x58], ebx
    *(uint32_t*)0x7fff001fedd8 = t203;

    // 0x14186a72e: add ecx, ebx
    *(bytes<0>*)<sym> = t204;

    // 0x14186a732: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t205;

    // 0x14186a73c: mov ecx, esi
    *(bytes<0>*)<sym> = t206;

    // 0x14186a73e: and ecx, ebx
    *(bytes<0>*)<sym> = t207;

    // 0x14186a740: or ecx, edi
    *(bytes<0>*)<sym> = t208;

    // 0x14186a745: cmp r12d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14186a74c: mov dword ptr [rbp - 0xcc], r11d
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint32_t*)0x7fff001fed64 = 0x0;

    // 0x14186a75b: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14186a76d: add r14d, ecx
    *(bytes<0>*)<sym> = t209;

    // 0x14186a779: and ebx, r9d
    *(bytes<0>*)<sym> = t210;

    // 0x14186a785: and r11d, r9d
    *(bytes<0>*)<sym> = t210;

    // 0x14186a7a0: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t211;
    *(uint8_t*)0x7fff001fee1e = t212;
    *(uint8_t*)0x7fff001fee1d = t213;
    *(uint8_t*)0x7fff001fee1c = t214;
    *(uint8_t*)0x7fff001fee1b = t215;
    *(uint8_t*)0x7fff001fee1a = t216;
    *(uint8_t*)0x7fff001fee19 = t217;
    *(uint64_t*)0x7fff001fee18 = v5345;

    // 0x14186a7cf: cmp dword ptr [rbp - 0x60], ebx
    *(bytes<0>*)<sym> = t218;

    // 0x14186a7dd: add ecx, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t219;

    // 0x14186a7e0: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t220;

    // 0x14186a7f2: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14186a7fc: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x61;
    *(uint8_t*)0x7fff001fee16 = 0x55;
    *(uint8_t*)0x7fff001fee15 = 0xa4;
    *(uint8_t*)0x7fff001fee14 = 0x1e;
    *(uint8_t*)0x7fff001fee13 = 0x77;
    *(uint8_t*)0x7fff001fee12 = 0xc4;
    *(uint8_t*)0x7fff001fee11 = 0xad;
    *(uint64_t*)0x7fff001fee10 = v5495;

    // 0x14186a808: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t221;
    *(uint8_t*)0x7fff001fecfe = t222;
    *(uint8_t*)0x7fff001fecfd = t223;
    *(uint8_t*)0x7fff001fecfc = t224;
    *(uint8_t*)0x7fff001fecfb = t225;
    *(uint8_t*)0x7fff001fecfa = t226;
    *(uint8_t*)0x7fff001fecf9 = t227;
    *(uint64_t*)0x7fff001fecf8 = v5510;

    // 0x14186a816: mov qword ptr [rbp - 0x128], r14
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5523;

    // 0x14186a82b: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = t228;
    *(uint8_t*)0x7fff001fecf6 = t229;
    *(uint8_t*)0x7fff001fecf5 = t230;
    *(uint8_t*)0x7fff001fecf4 = t231;
    *(uint8_t*)0x7fff001fecf3 = t232;
    *(uint8_t*)0x7fff001fecf2 = t233;
    *(uint8_t*)0x7fff001fecf1 = t234;
    *(uint64_t*)0x7fff001fecf0 = v5538;

    // 0x14186a839: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t235;
    *(uint8_t*)0x7fff001fedde = t236;
    *(uint8_t*)0x7fff001feddd = t237;
    *(uint8_t*)0x7fff001feddc = t238;
    *(uint8_t*)0x7fff001feddb = t239;
    *(uint8_t*)0x7fff001fedda = t240;
    *(uint8_t*)0x7fff001fedd9 = t241;
    *(uint64_t*)0x7fff001fedd8 = v5551;

    // 0x14186a844: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = t242;
    *(uint8_t*)0x7fff001fecee = t243;
    *(uint8_t*)0x7fff001feced = t244;
    *(uint8_t*)0x7fff001fecec = t245;
    *(uint8_t*)0x7fff001feceb = t246;
    *(uint8_t*)0x7fff001fecea = t247;
    *(uint8_t*)0x7fff001fece9 = t248;
    *(uint64_t*)0x7fff001fece8 = v5564;

    // 0x14186a852: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = t249;
    *(uint8_t*)0x7fff001fed06 = t250;
    *(uint8_t*)0x7fff001fed05 = t251;
    *(uint8_t*)0x7fff001fed04 = t252;
    *(uint8_t*)0x7fff001fed03 = t253;
    *(uint8_t*)0x7fff001fed02 = t254;
    *(uint8_t*)0x7fff001fed01 = t255;
    *(uint64_t*)0x7fff001fed00 = v5577;

    // 0x14186a860: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5590;

    // 0x14186a86b: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5603;

    // 0x14186a876: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = t256;
    *(uint8_t*)0x7fff001fecd6 = t257;
    *(uint8_t*)0x7fff001fecd5 = t258;
    *(uint8_t*)0x7fff001fecd4 = t259;
    *(uint8_t*)0x7fff001fecd3 = t260;
    *(uint8_t*)0x7fff001fecd2 = t261;
    *(uint8_t*)0x7fff001fecd1 = t262;
    *(uint64_t*)0x7fff001fecd0 = v5616;

    // 0x14186a884: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v5629;

    // 0x14186a8a0: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v5646;

    // 0x14186a8d1: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14186a8e0: movzx eax, al
    *(bytes<0>*)<sym> = t263;
    *(bytes<0>*)<sym> = t264;

    // 0x14186a8f3: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t265;
    *(uint8_t*)0x7fff001fee1e = t266;
    *(uint8_t*)0x7fff001fee1d = t267;
    *(uint8_t*)0x7fff001fee1c = t268;
    *(uint8_t*)0x7fff001fee1b = t269;
    *(uint8_t*)0x7fff001fee1a = t270;
    *(uint8_t*)0x7fff001fee19 = t271;
    *(uint64_t*)0x7fff001fee18 = v5743;

    // 0x14186a93e: mov qword ptr [rcx + rsi], rax
    *(uint8_t*)0x7fff001ff00f = t272;
    *(uint8_t*)0x7fff001ff00e = t273;
    *(uint8_t*)0x7fff001ff00d = t274;
    *(uint8_t*)0x7fff001ff00c = t275;
    *(uint8_t*)0x7fff001ff00b = t276;
    *(uint8_t*)0x7fff001ff00a = t277;
    *(uint8_t*)0x7fff001ff009 = t278;
    *(uint64_t*)0x7fff001ff008 = v5807;

    // 0x14186a97c: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v5536;

    // 0x14186a9d2: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5896;

    // 0x14186a9fa: cmp r11, rdi
    *(bytes<0>*)<sym> = v5957;

    // 0x14186aa07: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6023;

    // 0x14186aa0b: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5921;

    // 0x14186aa1b: cmp rdx, rdi
    *(bytes<0>*)<sym> = v6069;

    // 0x14186aa28: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6099;

    // 0x14186aa3d: movdqu xmmword ptr [r15 + rsi], xmm1
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint8_t*)0x7fff001fec78 = 0x0;
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint128_t*)0x7fff001fec70 = 0x0;

    // 0x14186ab24: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5665;

    // 0x14186ab9f: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xf63734e0badad52b;

    // 0x14186abe2: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6594;

    // 0x14186abfa: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = 0x7d;
    *(uint8_t*)0x7fff001fed7e = 0x83;
    *(uint8_t*)0x7fff001fed7d = 0x79;
    *(uint8_t*)0x7fff001fed7c = 0x54;
    *(uint8_t*)0x7fff001fed7b = 0x66;
    *(uint8_t*)0x7fff001fed7a = 0xa3;
    *(uint8_t*)0x7fff001fed79 = 0xf6;
    *(uint64_t*)0x7fff001fed78 = v6623;

    // 0x14186ac65: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x98;
    *(uint8_t*)0x7fff001fed86 = 0x9a;
    *(uint8_t*)0x7fff001fed85 = 0x4a;
    *(uint8_t*)0x7fff001fed84 = 0x4a;
    *(uint8_t*)0x7fff001fed83 = 0x92;
    *(uint8_t*)0x7fff001fed82 = 0x63;
    *(uint8_t*)0x7fff001fed81 = 0x35;
    *(uint64_t*)0x7fff001fed80 = v6750;

    // 0x14186acce: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0xe7;
    *(uint8_t*)0x7fff001fedb6 = 0x35;
    *(uint8_t*)0x7fff001fedb5 = 0x13;
    *(uint8_t*)0x7fff001fedb4 = 0x67;
    *(uint8_t*)0x7fff001fedb3 = 0xba;
    *(uint8_t*)0x7fff001fedb2 = 0x2e;
    *(uint8_t*)0x7fff001fedb1 = 0xd;
    *(uint64_t*)0x7fff001fedb0 = v6863;

    // 0x14186ad3d: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x61;
    *(uint8_t*)0x7fff001fed8e = 0xfa;
    *(uint8_t*)0x7fff001fed8d = 0x8;
    *(uint8_t*)0x7fff001fed8c = 0xd;
    *(uint8_t*)0x7fff001fed8b = 0x4d;
    *(uint8_t*)0x7fff001fed8a = 0xd2;
    *(uint8_t*)0x7fff001fed89 = 0x8b;
    *(uint64_t*)0x7fff001fed88 = v6989;

    // 0x14186ad74: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7054;

    // 0x14186adb5: mov qword ptr [r9], r14
    *(uint8_t*)0x7fff001fee47 = 0x61;
    *(uint8_t*)0x7fff001fee46 = 0xfa;
    *(uint8_t*)0x7fff001fee45 = 0x8;
    *(uint8_t*)0x7fff001fee44 = 0xd;
    *(uint8_t*)0x7fff001fee43 = 0x4d;
    *(uint8_t*)0x7fff001fee42 = 0xd2;
    *(uint8_t*)0x7fff001fee41 = 0x8b;
    *(uint64_t*)0x7fff001fee40 = v6997;

    // 0x14186adb8: mov qword ptr [r9 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t279;
    *(uint8_t*)0x7fff001fee4e = t280;
    *(uint8_t*)0x7fff001fee4d = t281;
    *(uint8_t*)0x7fff001fee4c = t282;
    *(uint8_t*)0x7fff001fee4b = t283;
    *(uint8_t*)0x7fff001fee4a = t284;
    *(uint8_t*)0x7fff001fee49 = t285;
    *(uint64_t*)0x7fff001fee48 = v7158;

    // 0x14186addb: mov qword ptr [r9 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t286;
    *(uint8_t*)0x7fff001fee76 = t287;
    *(uint8_t*)0x7fff001fee75 = t288;
    *(uint8_t*)0x7fff001fee74 = t289;
    *(uint8_t*)0x7fff001fee73 = t290;
    *(uint8_t*)0x7fff001fee72 = t291;
    *(uint8_t*)0x7fff001fee71 = t292;
    *(uint64_t*)0x7fff001fee70 = v7208;

    // 0x14186ae19: mov qword ptr [r9 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7297;

    // 0x14186ae24: mov qword ptr [r9 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t293;
    *(uint8_t*)0x7fff001fee96 = t294;
    *(uint8_t*)0x7fff001fee95 = t295;
    *(uint8_t*)0x7fff001fee94 = t296;
    *(uint8_t*)0x7fff001fee93 = t297;
    *(uint8_t*)0x7fff001fee92 = t298;
    *(uint8_t*)0x7fff001fee91 = t299;
    *(uint64_t*)0x7fff001fee90 = v7316;

    // 0x14186ae3a: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7356;

    // 0x14186aec2: mov qword ptr [r9 + 0xa8], rsi
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v7399;

    // 0x14186aec9: mov qword ptr [r9 + 0xd8], rax
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v7461;

    // 0x14186aed0: mov qword ptr [r9 + 0xe0], rbx
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v7469;

    // 0x14186af10: mov qword ptr [r9 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t300;
    *(uint8_t*)0x7fff001fef2e = t301;
    *(uint8_t*)0x7fff001fef2d = t302;
    *(uint8_t*)0x7fff001fef2c = t303;
    *(uint8_t*)0x7fff001fef2b = t304;
    *(uint8_t*)0x7fff001fef2a = t305;
    *(uint8_t*)0x7fff001fef29 = t306;
    *(uint64_t*)0x7fff001fef28 = v7581;

    // 0x14186af71: mov qword ptr [rbx + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t307;
    *(uint8_t*)0x7fff001fef36 = t308;
    *(uint8_t*)0x7fff001fef35 = t309;
    *(uint8_t*)0x7fff001fef34 = t310;
    *(uint8_t*)0x7fff001fef33 = t311;
    *(uint8_t*)0x7fff001fef32 = t312;
    *(uint8_t*)0x7fff001fef31 = t313;
    *(uint64_t*)0x7fff001fef30 = v7686;

    // 0x14186b0df: mov qword ptr [r8 + 0xf8], r14
    *(uint8_t*)0x7fff001fef3f = t314;
    *(uint8_t*)0x7fff001fef3e = t315;
    *(uint8_t*)0x7fff001fef3d = t316;
    *(uint8_t*)0x7fff001fef3c = t317;
    *(uint8_t*)0x7fff001fef3b = t318;
    *(uint8_t*)0x7fff001fef3a = t319;
    *(uint8_t*)0x7fff001fef39 = t320;
    *(uint64_t*)0x7fff001fef38 = v7791;

    // 0x14186b116: mov qword ptr [r8 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t321;
    *(uint8_t*)0x7fff001fef46 = t322;
    *(uint8_t*)0x7fff001fef45 = t323;
    *(uint8_t*)0x7fff001fef44 = t324;
    *(uint8_t*)0x7fff001fef43 = t325;
    *(uint8_t*)0x7fff001fef42 = t326;
    *(uint8_t*)0x7fff001fef41 = t327;
    *(uint64_t*)0x7fff001fef40 = v8171;

    // 0x14186b13e: mov qword ptr [r8 + 0x120], r12
    *(uint8_t*)0x7fff001fef67 = t328;
    *(uint8_t*)0x7fff001fef66 = t329;
    *(uint8_t*)0x7fff001fef65 = t330;
    *(uint8_t*)0x7fff001fef64 = t331;
    *(uint8_t*)0x7fff001fef63 = t332;
    *(uint8_t*)0x7fff001fef62 = t333;
    *(uint8_t*)0x7fff001fef61 = t334;
    *(uint64_t*)0x7fff001fef60 = v7844;

    // 0x14186b145: mov qword ptr [r8 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v8226;

    // 0x14186b14c: mov qword ptr [r8 + 0x168], r15
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v8234;

    // 0x14186b18e: mov qword ptr [r8 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t335;
    *(uint8_t*)0x7fff001fefb6 = t336;
    *(uint8_t*)0x7fff001fefb5 = t337;
    *(uint8_t*)0x7fff001fefb4 = t338;
    *(uint8_t*)0x7fff001fefb3 = t339;
    *(uint8_t*)0x7fff001fefb2 = t340;
    *(uint8_t*)0x7fff001fefb1 = t341;
    *(uint64_t*)0x7fff001fefb0 = v8329;

    // 0x14186b1bb: mov qword ptr [r8 + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v8371;

    // 0x14186b1c2: mov qword ptr [r8 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v8352;

    // 0x14186b252: mov qword ptr [r8 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xfe;
    *(uint8_t*)0x7fff001fefde = 0xa;
    *(uint8_t*)0x7fff001fefdd = 0xd9;
    *(uint8_t*)0x7fff001fefdc = 0xe9;
    *(uint8_t*)0x7fff001fefdb = 0x96;
    *(uint8_t*)0x7fff001fefda = 0x2b;
    *(uint8_t*)0x7fff001fefd9 = 0xcf;
    *(uint64_t*)0x7fff001fefd8 = v8523;

    // 0x1403cb693: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xb6;
    *(uint64_t*)0x7fff001fee38 = 0x1403cb698;

    // 0x1403cb6a0: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xb6;
    *(uint64_t*)0x7fff001feff8 = 0x1403cb6a4;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t342;
    *(uint8_t*)0x0 = t342;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t343;
    *(uint8_t*)0x0 = t343;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t344;
    *(uint8_t*)0x0 = t344;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t345;
    *(uint8_t*)0x0 = t345;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t346;
    *(uint8_t*)0x0 = t346;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t347;
    *(uint8_t*)0x0 = t347;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t348;
    *(uint8_t*)0x0 = t348;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t349;
    *(uint8_t*)0x0 = t349;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t350;
    *(uint8_t*)0x0 = t350;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t351;
    *(uint8_t*)0x0 = t351;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t352;
    *(uint8_t*)0x0 = t352;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t353;
    *(uint8_t*)0x0 = t353;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t354;
    *(uint8_t*)0x0 = t354;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t355;
    *(uint8_t*)0x0 = t355;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t356;
    *(uint8_t*)0x0 = t356;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t357;
    *(uint8_t*)0x0 = t357;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t358;
    *(uint8_t*)0x0 = t358;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t359;
    *(uint8_t*)0x0 = t359;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t360;
    *(uint8_t*)0x0 = t360;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t361;
    *(uint8_t*)0x0 = t361;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t362;
    *(uint8_t*)0x0 = t362;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t363;
    *(uint8_t*)0x0 = t363;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t364;
    *(uint8_t*)0x0 = t364;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t365;
    *(uint8_t*)0x0 = t365;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t366;
    *(uint8_t*)0x0 = t366;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t367;
    *(uint8_t*)0x0 = t367;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t368;
    *(uint8_t*)0x0 = t368;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t369;
    *(uint8_t*)0x0 = t369;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t370;
    *(uint8_t*)0x0 = t370;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t371;
    *(uint8_t*)0x0 = t371;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t372;
    *(uint8_t*)0x0 = t372;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t373;
    *(uint8_t*)0x0 = t373;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t374;
    *(uint8_t*)0x0 = t374;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t375;
    *(uint8_t*)0x0 = t375;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t376;
    *(uint8_t*)0x0 = t376;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t377;
    *(uint8_t*)0x0 = t377;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t378;
    *(uint8_t*)0x0 = t378;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t379;
    *(uint8_t*)0x0 = t379;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t380;
    *(uint8_t*)0x0 = t380;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t381;
    *(uint8_t*)0x0 = t381;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t382;
    *(uint8_t*)0x0 = t382;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t383;
    *(uint8_t*)0x0 = t383;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t384;
    *(uint8_t*)0x0 = t384;
```
