# Devirtualized pseudocode — chain bdll_1803f1f4d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f1f4d` |
| seed | `0x4fc85c5c148cd7ab` |
| insns_emulated | `4000` |
| expected_insns | `925` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x180292423` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2472 |
| raw mem_writes | 20412 |
| stmts after lifting | 22884 |
| constant-only writes before fold | 22083 |
| constant-only writes after fold  | 22083 |
| byte-stores coalesced | 1242 |
| stmts killed by DCE | 2218 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.46 |

## Final register state (meta.final_regs)

```
   rax = 0x600000000440
   rcx = 0x600000004a50
   rdx = 0x7fff00203670
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x18029242a
```

## CSE common sub-expressions

```
    t1 = (v4177 - v4147)
    t2 = (v4197 + v4195)
    t3 = (v4298 & v4283)
    t4 = (v4325 >> 0x26)
    t5 = zext<?>(v4342)
    t6 = (v4343 << 0x26)
    t7 = (v4351 | v4300)
    t8 = (v4376 - v4307)
    t9 = (v4923 ^ v4919)
   t10 = (v4925 * v4919)
   t11 = (v4936 >> 0x3c)
   t12 = (v4945 >> 0x20)
   t13 = (v4947 >> (zext<64>(extract<7:0>(v4938)) & 0x3f))
   t14 = (v4963 ^ v4961)
   t15 = (v4965 * v4961)
   t16 = (v4976 >> 0x3c)
   t17 = (v4985 >> 0x20)
   t18 = (v4987 >> (zext<64>(extract<7:0>(v4978)) & 0x3f))
   t19 = (v4954 ^ v4932)
   t20 = (v5001 * v4919)
   t21 = (v4994 ^ v4972)
   t22 = (v5012 * v4961)
   t23 = (v5019 ^ v5008)
   t24 = (v5030 ^ v5023)
   t25 = (v5041 ^ v5039)
   t26 = (v5043 * v5039)
   t27 = (v5054 >> 0x3c)
   t28 = (v5063 >> 0x20)
   t29 = (v5065 >> (zext<64>(extract<7:0>(v5056)) & 0x3f))
   t30 = (v5072 ^ v5050)
   t31 = (v5079 * v5039)
   t32 = (v5086 ^ v5008)
   t33 = (v5097 ^ v5090)
   t34 = (v5099 | v5032)
   t35 = concat(extract<63:8>(v5032), ((v5149 == 1) ? 0x1 : 0x0))
   t36 = (v5166 ^ v5164)
   t37 = (v5168 * v5164)
   t38 = (v5179 >> 0x3c)
   t39 = (v5188 >> 0x20)
   t40 = (v5190 >> (zext<64>(extract<7:0>(v5181)) & 0x3f))
   t41 = (v5197 ^ v5175)
   t42 = (v5221 * v5164)
   t43 = (v5228 ^ v5008)
   t44 = (v5248 ^ v5241)
   t45 = concat(0x0, ((v5255 == 1) ? 0x1 : 0x0))
   t46 = (v5296 ^ v5294)
   t47 = (v5298 * v5294)
   t48 = (v5309 >> 0x3c)
   t49 = (v5318 >> 0x20)
   t50 = (v5320 >> (zext<64>(extract<7:0>(v5311)) & 0x3f))
   t51 = (v5327 ^ v5305)
   t52 = (v5334 * v5294)
   t53 = (v5341 ^ v5008)
   t54 = (v5363 - v4911)
   t55 = (v5383 + v5373)
   t56 = (v5397 ^ v5393)
   t57 = (v5399 * v5393)
   t58 = (v5410 >> 0x3c)
   t59 = (v5419 >> 0x20)
   t60 = (v5421 >> (zext<64>(extract<7:0>(v5412)) & 0x3f))
   t61 = (v5428 ^ v5406)
   t62 = (v5444 ^ v5442)
   t63 = (v5446 * v5442)
   t64 = (v5457 >> 0x3c)
   t65 = (v5466 >> 0x20)
   t66 = (v5468 >> (zext<64>(extract<7:0>(v5459)) & 0x3f))
   t67 = (v5435 * v5393)
   t68 = (v5475 ^ v5453)
   t69 = (v5486 * v5442)
   t70 = (v5493 ^ v5482)
   t71 = (v5506 ^ v5504)
   t72 = (v5508 * v5504)
   t73 = (v5519 >> 0x3c)
   t74 = (v5528 >> 0x20)
   t75 = (v5530 >> (zext<64>(extract<7:0>(v5521)) & 0x3f))
   t76 = (v5544 ^ v5497)
   t77 = (v5537 ^ v5515)
   t78 = (v5553 * v5504)
   t79 = (v5560 ^ v5482)
   t80 = (v5571 ^ v5564)
   t81 = (v5573 | v5546)
   t82 = (v5589 ^ v5587)
   t83 = (v5591 * v5587)
   t84 = (v5602 >> 0x3c)
   t85 = (v5611 >> 0x20)
   t86 = (v5613 >> (zext<64>(extract<7:0>(v5604)) & 0x3f))
   t87 = (v5620 ^ v5598)
   t88 = (v5627 * v5587)
   t89 = (v5634 ^ v5482)
   t90 = (v5645 ^ v5638)
   t91 = (v5647 | v5580)
   t92 = concat(0x0, ((v5740 == 1) ? 0x1 : 0x0))
   t93 = (v5746 ^ v5744)
   t94 = (v5748 * v5744)
   t95 = (v5759 >> 0x3c)
   t96 = (v5768 >> 0x20)
   t97 = (v5770 >> (zext<64>(extract<7:0>(v5761)) & 0x3f))
   t98 = (v5777 ^ v5755)
   t99 = (v5801 * v5744)
  t100 = (v5808 ^ v5482)
  t101 = (v5812 - v4911)
  t102 = (v5851 + v5843)
  t103 = (v6394 - v6364)
  t104 = (v6421 - v6364)
  t105 = (v6769 - v6773)
  t106 = (v6783 + v6775)
  t107 = (v6848 - v6821)
  t108 = (v6888 - v6890)
  t109 = (v6909 | v5144)
  t110 = concat(0x0, ((v6916 == 0) ? 0x1 : 0x0))
  t111 = concat(0x0, (((v6916 == 0) ? 0x1 : 0x0) | 0x1))
  t112 = concat(0x0, ((((v6916 == 0) ? 0x1 : 0x0) | 0x1) & 0xbf))
  t113 = zext<?>(v7022)
  t114 = (v7025 * v6892)
  t115 = (v7032 + v6890)
  t116 = (v7080 + v7078)
  t117 = (v7090 - v7082)
  t118 = (v7114 - v7106)
  t119 = (v7124 + v7106)
  t120 = extract<63:56>(v2059)
  t121 = extract<55:48>(v2059)
  t122 = extract<47:40>(v2059)
  t123 = extract<39:32>(v2059)
  t124 = extract<31:24>(v2059)
  t125 = extract<23:16>(v2059)
  t126 = extract<15:8>(v2059)
  t127 = extract<63:56>(v2050)
  t128 = extract<55:48>(v2050)
  t129 = extract<47:40>(v2050)
  t130 = extract<39:32>(v2050)
  t131 = extract<31:24>(v2050)
  t132 = extract<23:16>(v2050)
  t133 = extract<15:8>(v2050)
  t134 = extract<63:56>(v2056)
  t135 = extract<55:48>(v2056)
  t136 = extract<47:40>(v2056)
  t137 = extract<39:32>(v2056)
  t138 = extract<31:24>(v2056)
  t139 = extract<23:16>(v2056)
  t140 = extract<15:8>(v2056)
  t141 = extract<63:56>(v2048)
  t142 = extract<55:48>(v2048)
  t143 = extract<47:40>(v2048)
  t144 = extract<39:32>(v2048)
  t145 = extract<31:24>(v2048)
  t146 = extract<23:16>(v2048)
  t147 = extract<15:8>(v2048)
  t148 = extract<63:56>(v2049)
  t149 = extract<55:48>(v2049)
  t150 = extract<47:40>(v2049)
  t151 = extract<39:32>(v2049)
  t152 = extract<31:24>(v2049)
  t153 = extract<23:16>(v2049)
  t154 = extract<15:8>(v2049)
  t155 = extract<63:56>(v2055)
  t156 = extract<55:48>(v2055)
  t157 = extract<47:40>(v2055)
  t158 = extract<39:32>(v2055)
  t159 = extract<31:24>(v2055)
  t160 = extract<23:16>(v2055)
  t161 = extract<15:8>(v2055)
  t162 = extract<63:56>(v2054)
  t163 = extract<55:48>(v2054)
  t164 = extract<47:40>(v2054)
  t165 = extract<39:32>(v2054)
  t166 = extract<31:24>(v2054)
  t167 = extract<23:16>(v2054)
  t168 = extract<15:8>(v2054)
  t169 = extract<63:56>(v2051)
  t170 = extract<55:48>(v2051)
  t171 = extract<47:40>(v2051)
  t172 = extract<39:32>(v2051)
  t173 = extract<31:24>(v2051)
  t174 = extract<23:16>(v2051)
  t175 = extract<15:8>(v2051)
  t176 = extract<63:56>(v2247)
  t177 = extract<55:48>(v2247)
  t178 = extract<47:40>(v2247)
  t179 = extract<39:32>(v2247)
  t180 = extract<31:24>(v2247)
  t181 = extract<23:16>(v2247)
  t182 = extract<15:8>(v2247)
  t183 = extract<63:56>(v2058)
  t184 = extract<55:48>(v2058)
  t185 = extract<47:40>(v2058)
  t186 = extract<39:32>(v2058)
  t187 = extract<31:24>(v2058)
  t188 = extract<23:16>(v2058)
  t189 = extract<15:8>(v2058)
  t190 = extract<63:56>(v2053)
  t191 = extract<55:48>(v2053)
  t192 = extract<47:40>(v2053)
  t193 = extract<39:32>(v2053)
  t194 = extract<31:24>(v2053)
  t195 = extract<23:16>(v2053)
  t196 = extract<15:8>(v2053)
  t197 = extract<63:56>(v2057)
  t198 = extract<55:48>(v2057)
  t199 = extract<47:40>(v2057)
  t200 = extract<39:32>(v2057)
  t201 = extract<31:24>(v2057)
  t202 = extract<23:16>(v2057)
  t203 = extract<15:8>(v2057)
  t204 = extract<63:56>(v2805)
  t205 = extract<55:48>(v2805)
  t206 = extract<47:40>(v2805)
  t207 = extract<39:32>(v2805)
  t208 = extract<31:24>(v2805)
  t209 = extract<23:16>(v2805)
  t210 = extract<15:8>(v2805)
  t211 = extract<63:56>(v2818)
  t212 = extract<55:48>(v2818)
  t213 = extract<47:40>(v2818)
  t214 = extract<39:32>(v2818)
  t215 = extract<31:24>(v2818)
  t216 = extract<23:16>(v2818)
  t217 = extract<15:8>(v2818)
  t218 = extract<63:56>(v2944)
  t219 = extract<55:48>(v2944)
  t220 = extract<47:40>(v2944)
  t221 = extract<39:32>(v2944)
  t222 = extract<31:24>(v2944)
  t223 = extract<23:16>(v2944)
  t224 = extract<15:8>(v2944)
  t225 = extract<63:56>(v2959)
  t226 = extract<55:48>(v2959)
  t227 = extract<47:40>(v2959)
  t228 = extract<39:32>(v2959)
  t229 = extract<31:24>(v2959)
  t230 = extract<23:16>(v2959)
  t231 = extract<15:8>(v2959)
  t232 = extract<63:56>(v2985)
  t233 = extract<55:48>(v2985)
  t234 = extract<47:40>(v2985)
  t235 = extract<39:32>(v2985)
  t236 = extract<31:24>(v2985)
  t237 = extract<23:16>(v2985)
  t238 = extract<15:8>(v2985)
  t239 = extract<63:56>(v2998)
  t240 = extract<55:48>(v2998)
  t241 = extract<47:40>(v2998)
  t242 = extract<39:32>(v2998)
  t243 = extract<31:24>(v2998)
  t244 = extract<23:16>(v2998)
  t245 = extract<15:8>(v2998)
  t246 = extract<63:56>(v3013)
  t247 = extract<55:48>(v3013)
  t248 = extract<47:40>(v3013)
  t249 = extract<39:32>(v3013)
  t250 = extract<31:24>(v3013)
  t251 = extract<23:16>(v3013)
  t252 = extract<15:8>(v3013)
  t253 = extract<63:56>(v3026)
  t254 = extract<55:48>(v3026)
  t255 = extract<47:40>(v3026)
  t256 = extract<39:32>(v3026)
  t257 = extract<31:24>(v3026)
  t258 = extract<23:16>(v3026)
  t259 = extract<15:8>(v3026)
  t260 = extract<63:56>(v3039)
  t261 = extract<55:48>(v3039)
  t262 = extract<47:40>(v3039)
  t263 = extract<39:32>(v3039)
  t264 = extract<31:24>(v3039)
  t265 = extract<23:16>(v3039)
  t266 = extract<15:8>(v3039)
  t267 = extract<63:56>(v3052)
  t268 = extract<55:48>(v3052)
  t269 = extract<47:40>(v3052)
  t270 = extract<39:32>(v3052)
  t271 = extract<31:24>(v3052)
  t272 = extract<23:16>(v3052)
  t273 = extract<15:8>(v3052)
  t274 = (extract<31:0>(v4327) + zext<?>(v4336))
  t275 = extract<63:56>(v4358)
  t276 = extract<55:48>(v4358)
  t277 = extract<47:40>(v4358)
  t278 = extract<39:32>(v4358)
  t279 = extract<31:24>(v4358)
  t280 = extract<23:16>(v4358)
  t281 = extract<15:8>(v4358)
  t282 = extract<63:56>(v5144)
  t283 = extract<55:48>(v5144)
  t284 = extract<47:40>(v5144)
  t285 = extract<39:32>(v5144)
  t286 = extract<31:24>(v5144)
  t287 = extract<23:16>(v5144)
  t288 = extract<15:8>(v5144)
  t289 = extract<63:56>(v5250)
  t290 = extract<55:48>(v5250)
  t291 = extract<47:40>(v5250)
  t292 = extract<39:32>(v5250)
  t293 = extract<31:24>(v5250)
  t294 = extract<23:16>(v5250)
  t295 = extract<15:8>(v5250)
  t296 = extract<63:56>(v5345)
  t297 = extract<55:48>(v5345)
  t298 = extract<47:40>(v5345)
  t299 = extract<39:32>(v5345)
  t300 = extract<31:24>(v5345)
  t301 = extract<23:16>(v5345)
  t302 = extract<15:8>(v5345)
  t303 = extract<63:56>(v6797)
  t304 = extract<55:48>(v6797)
  t305 = extract<47:40>(v6797)
  t306 = extract<39:32>(v6797)
  t307 = extract<31:24>(v6797)
  t308 = extract<23:16>(v6797)
  t309 = extract<15:8>(v6797)
  t310 = ((((v6916 == 0) ? 0x1 : 0x0) | 0x1) & 0xbf)
  t311 = zext<?>(v7021)
  t312 = extract<63:56>(v7036)
  t313 = extract<55:48>(v7036)
  t314 = extract<47:40>(v7036)
  t315 = extract<39:32>(v7036)
  t316 = extract<31:24>(v7036)
  t317 = extract<23:16>(v7036)
  t318 = extract<15:8>(v7036)
  t319 = extract<63:56>(v7138)
  t320 = extract<55:48>(v7138)
  t321 = extract<47:40>(v7138)
  t322 = extract<39:32>(v7138)
  t323 = extract<31:24>(v7138)
  t324 = extract<23:16>(v7138)
  t325 = extract<15:8>(v7138)
  t326 = extract<63:56>(v7451)
  t327 = extract<55:48>(v7451)
  t328 = extract<47:40>(v7451)
  t329 = extract<39:32>(v7451)
  t330 = extract<31:24>(v7451)
  t331 = extract<23:16>(v7451)
  t332 = extract<15:8>(v7451)
  t333 = extract<63:56>(v7455)
  t334 = extract<55:48>(v7455)
  t335 = extract<47:40>(v7455)
  t336 = extract<39:32>(v7455)
  t337 = extract<31:24>(v7455)
  t338 = extract<23:16>(v7455)
  t339 = extract<15:8>(v7455)
  t340 = extract<63:56>(v7471)
  t341 = extract<55:48>(v7471)
  t342 = extract<47:40>(v7471)
  t343 = extract<39:32>(v7471)
  t344 = extract<31:24>(v7471)
  t345 = extract<23:16>(v7471)
  t346 = extract<15:8>(v7471)
  t347 = extract<63:56>(v7429)
  t348 = extract<55:48>(v7429)
  t349 = extract<47:40>(v7429)
  t350 = extract<39:32>(v7429)
  t351 = extract<31:24>(v7429)
  t352 = extract<23:16>(v7429)
  t353 = extract<15:8>(v7429)
  t354 = extract<63:56>(v7463)
  t355 = extract<55:48>(v7463)
  t356 = extract<47:40>(v7463)
  t357 = extract<39:32>(v7463)
  t358 = extract<31:24>(v7463)
  t359 = extract<23:16>(v7463)
  t360 = extract<15:8>(v7463)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181786e89: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1809cde08: mov rbp, rsp
    rbp = v2770;

    // 0x1809cde12: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1809cde1d: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1809cde26: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1809cde37: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x1809cde70: mov r8, rsi
    r8 = v2875;

    // 0x1809cde7a: mov rsi, r9
    rsi = v2879;

    // 0x1809cde80: mov rcx, rsi
    rcx = v2883;

    // 0x1809cde93: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x1809cdea6: add rax, rdx
    rax = v2928;

    // 0x1809cdea9: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x1809cdebb: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x1809cded6: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x1809cdee5: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x1809cdef1: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2398;

    // 0x1809cdef9: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x1809cdf08: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x1809cdf17: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x1809cdf23: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x1809cdf32: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x1809cdf59: mov rcx, rsi
    rcx = v2883;

    // 0x1809cdf98: mov rcx, r9
    rcx = v3189;

    // 0x1809cdfba: add rax, rdx
    rax = v3243;

    // 0x1809cdfdc: mov rcx, r9
    rcx = v3189;

    // 0x1809cdffa: add rax, rdx
    rax = v3307;

    // 0x1809ce015: mov rax, rbx
    rax = v3336;

    // 0x1809ce018: xor rax, r8
    rax = v3338;

    // 0x1809ce01f: mov rcx, rax
    rcx = v3349;

    // 0x1809ce026: mov rdx, rax
    rdx = v3349;

    // 0x1809ce03d: mov r15, rbx
    r15 = v3336;

    // 0x1809ce040: xor r15, r14
    r15 = v3385;

    // 0x1809ce047: mov rcx, r15
    rcx = v3396;

    // 0x1809ce04e: mov rax, r15
    rax = v3396;

    // 0x1809ce070: mov r14, rbx
    r14 = v3336;

    // 0x1809ce073: xor r14, r8
    r14 = v3447;

    // 0x1809ce07a: mov rcx, r14
    rcx = v3458;

    // 0x1809ce081: mov r15, r14
    r15 = v3458;

    // 0x1809ce0bc: mov r14, rbx
    r14 = v3336;

    // 0x1809ce0bf: xor r14, rdx
    r14 = v3530;

    // 0x1809ce0c6: mov rcx, r14
    rcx = v3541;

    // 0x1809ce0cd: mov r15, r14
    r15 = v3541;

    // 0x1809ce11c: mov r15, rbx
    r15 = v3336;

    // 0x1809ce123: mov r8, rbx
    r8 = v3336;

    // 0x1809ce1a3: mov r13, qword ptr [rbp - 0x10]
    r13 = v3011;

    // 0x1809ce1ad: mov rcx, rax
    rcx = v3871;

    // 0x1809ce1c4: mov rax, rsi
    rax = v2883;

    // 0x1809ce1ec: imul r9, rax
    r9 = v3626;

    // 0x1809ce1f0: mov r15, qword ptr [rbp - 0x20]
    r15 = v3189;

    // 0x1809ce1fa: mov rbx, qword ptr [rbp - 0x40]
    rbx = v2877;

    // 0x1809ce21c: mov rdx, rcx
    rdx = v4015;

    // 0x1809ce222: imul r14, rax
    r14 = v3913;

    // 0x1809ce24d: imul rcx, rax
    rcx = v4080;

    // 0x1809ce292: mov r13, rbx
    r13 = v3984;

    // 0x1809ce295: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2805;

    // 0x1809ce299: sub rcx, rax
    rcx = t1;

    // 0x1809ce29c: sub rcx, rsi
    rcx = v4179;

    // 0x1809ce29f: mov r8, rcx
    r8 = v4187;

    // 0x1809ce2ac: add rcx, r8
    rcx = t2;

    // 0x1809ce2af: add rsi, rax
    rsi = v4147;

    // 0x1809ce2b2: mov r14, rdx
    r14 = v4026;

    // 0x1809ce2c0: add rsi, rcx
    rsi = v4207;

    // 0x1809ce2d7: mov r8, rdi
    r8 = v2833;

    // 0x1809ce2f5: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3065;

    // 0x1809ce2f9: mov rcx, rsi
    rcx = v4285;

    // 0x1809ce2ff: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3039;

    // 0x1809ce303: lea rdx, [rsi + rdi]
    rdx = v4296;

    // 0x1809ce307: and rdx, rax
    rdx = t3;

    // 0x1809ce30e: mov rax, rsi
    rax = v4285;

    // 0x1809ce311: mov rbx, rsi
    rbx = v4285;

    // 0x1809ce318: mov rsi, rdi
    rsi = v4296;

    // 0x1809ce31b: shr rsi, 0x26
    rsi = t4;

    // 0x1809ce322: adc esi, eax
    rsi = t5;

    // 0x1809ce324: shl rsi, 0x26
    rsi = t6;

    // 0x1809ce328: or rsi, rdx
    rsi = t7;

    // 0x1809ce332: mov rax, rsi
    rax = v4358;

    // 0x1809ce33c: sub rax, r11
    rax = t8;

    // 0x1809ce343: mov rcx, rbx
    rcx = v4316;

    // 0x1809ce350: sub rcx, rax
    rcx = v4403;

    // 0x1809ce353: add rax, r11
    rax = v4307;

    // 0x1809ce35a: add rcx, rax
    rcx = v4430;

    // 0x1809ce385: mov r8, rcx
    r8 = v4488;

    // 0x1809ce396: mov rbx, qword ptr [rbp - 0x80]
    rbx = v3261;

    // 0x1809ce39a: mov rsi, rbx
    rsi = v4504;

    // 0x1809ce39d: xor rsi, rdx
    rsi = v4502;

    // 0x1809ce3a4: mov rcx, rsi
    rcx = v4515;

    // 0x1809ce3ab: mov rdi, rsi
    rdi = v4515;

    // 0x1809ce3b5: add r8, rax
    r8 = v4496;

    // 0x1809ce3d0: mov rax, rbx
    rax = v4504;

    // 0x1809ce3d3: xor rax, r11
    rax = v4574;

    // 0x1809ce3da: mov rcx, rax
    rcx = v4585;

    // 0x1809ce3e1: mov rsi, rax
    rsi = v4585;

    // 0x1809ce3f8: mov rdx, rbx
    rdx = v4504;

    // 0x1809ce3fb: mov r8, rbx
    r8 = v4504;

    // 0x1809ce3fe: xor rdx, rax
    rdx = v4621;

    // 0x1809ce405: mov rcx, rdx
    rcx = v4634;

    // 0x1809ce40c: mov rbx, rdx
    rbx = v4634;

    // 0x1809ce42e: mov rdx, r8
    rdx = v4625;

    // 0x1809ce431: xor rdx, rax
    rdx = v4685;

    // 0x1809ce438: mov rcx, rdx
    rcx = v4696;

    // 0x1809ce43f: mov r14, rdx
    r14 = v4696;

    // 0x1809ce47a: mov rdx, r8
    rdx = v4625;

    // 0x1809ce47d: xor rdx, rax
    rdx = v4768;

    // 0x1809ce484: mov rcx, rdx
    rcx = v4779;

    // 0x1809ce48b: mov rbx, rdx
    rbx = v4779;

    // 0x1809ce4d4: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3949;

    // 0x1809ce4e4: imul r12, rax
    r12 = v4855;

    // 0x1809ce4f5: mov r8, qword ptr [rbp - 0x58]
    r8 = v3039;

    // 0x1809ce4f9: mov rsi, r8
    rsi = v4921;

    // 0x1809ce4fc: xor rsi, rdx
    rsi = t9;

    // 0x1809ce4ff: imul rsi, rdx
    rsi = t10;

    // 0x1809ce503: mov rcx, rsi
    rcx = v4932;

    // 0x1809ce506: shr rcx, 0x3c
    rcx = t11;

    // 0x1809ce50a: mov rax, rsi
    rax = v4932;

    // 0x1809ce50d: shr rax, 0x20
    rax = t12;

    // 0x1809ce511: shr rax, cl
    rax = t13;

    // 0x1809ce51e: mov r9, r8
    r9 = v4921;

    // 0x1809ce521: xor r9, rdi
    r9 = t14;

    // 0x1809ce524: imul r9, rdi
    r9 = t15;

    // 0x1809ce528: mov rcx, r9
    rcx = v4972;

    // 0x1809ce52b: shr rcx, 0x3c
    rcx = t16;

    // 0x1809ce52f: mov r10, r9
    r10 = v4972;

    // 0x1809ce532: shr r10, 0x20
    r10 = t17;

    // 0x1809ce536: shr r10, cl
    r10 = t18;

    // 0x1809ce539: xor rax, rsi
    rax = t19;

    // 0x1809ce53c: imul rax, rdx
    rax = t20;

    // 0x1809ce540: xor r10, r9
    r10 = t21;

    // 0x1809ce543: imul r10, rdi
    r10 = t22;

    // 0x1809ce547: xor r10, rax
    r10 = t23;

    // 0x1809ce554: xor rdx, r10
    rdx = t24;

    // 0x1809ce561: mov rdi, r8
    rdi = v4921;

    // 0x1809ce564: xor rdi, rsi
    rdi = t25;

    // 0x1809ce567: imul rdi, rsi
    rdi = t26;

    // 0x1809ce56b: mov rcx, rdi
    rcx = v5050;

    // 0x1809ce56e: shr rcx, 0x3c
    rcx = t27;

    // 0x1809ce572: mov r9, rdi
    r9 = v5050;

    // 0x1809ce575: shr r9, 0x20
    r9 = t28;

    // 0x1809ce579: shr r9, cl
    r9 = t29;

    // 0x1809ce57c: xor r9, rdi
    r9 = t30;

    // 0x1809ce57f: imul r9, rsi
    r9 = t31;

    // 0x1809ce583: xor r9, rax
    r9 = t32;

    // 0x1809ce590: xor rsi, r9
    rsi = t33;

    // 0x1809ce593: mov r10, qword ptr [rbp - 0x78]
    r10 = v2833;

    // 0x1809ce5b2: mov rbx, rdi
    rbx = v5138;

    // 0x1809ce5b5: or rsi, rdx
    rsi = t34;

    // 0x1809ce5bf: sete dl
    rdx = t35;

    // 0x1809ce5cc: mov rdi, r8
    rdi = v4921;

    // 0x1809ce5cf: xor rdi, rsi
    rdi = t36;

    // 0x1809ce5d2: imul rdi, rsi
    rdi = t37;

    // 0x1809ce5d6: mov rcx, rdi
    rcx = v5175;

    // 0x1809ce5d9: shr rcx, 0x3c
    rcx = t38;

    // 0x1809ce5dd: mov r9, rdi
    r9 = v5175;

    // 0x1809ce5e0: shr r9, 0x20
    r9 = t39;

    // 0x1809ce5e4: shr r9, cl
    r9 = t40;

    // 0x1809ce5f1: mov r14, qword ptr [rbp - 0x48]
    r14 = v4042;

    // 0x1809ce5f5: mov r11, qword ptr [rbp - 0x50]
    r11 = v3065;

    // 0x1809ce5fd: xor r9, rdi
    r9 = t41;

    // 0x1809ce600: imul r9, rsi
    r9 = t42;

    // 0x1809ce604: mov rcx, r13
    rcx = v4175;

    // 0x1809ce609: xor r9, rax
    r9 = t43;

    // 0x1809ce616: xor rdx, r9
    rdx = t44;

    // 0x1809ce622: sete dl
    rdx = t45;

    // 0x1809ce62a: mov r14, rdx
    r14 = v5274;

    // 0x1809ce63b: mov rsi, r8
    rsi = v4921;

    // 0x1809ce63e: xor rsi, rdx
    rsi = t46;

    // 0x1809ce641: imul rsi, rdx
    rsi = t47;

    // 0x1809ce645: mov rcx, rsi
    rcx = v5305;

    // 0x1809ce648: shr rcx, 0x3c
    rcx = t48;

    // 0x1809ce64c: mov rdi, rsi
    rdi = v5305;

    // 0x1809ce64f: shr rdi, 0x20
    rdi = t49;

    // 0x1809ce653: shr rdi, cl
    rdi = t50;

    // 0x1809ce656: xor rdi, rsi
    rdi = t51;

    // 0x1809ce659: imul rdi, rdx
    rdi = t52;

    // 0x1809ce65d: xor rdi, rax
    rdi = t53;

    // 0x1809ce664: mov rax, rdi
    rax = v5345;

    // 0x1809ce667: sub rax, r12
    rax = t54;

    // 0x1809ce66a: sub rax, rbx
    rax = v5365;

    // 0x1809ce66d: mov r13, rbx
    r13 = v5142;

    // 0x1809ce67a: add r11, rax
    r11 = t55;

    // 0x1809ce687: mov r9, qword ptr [rbp - 0x18]
    r9 = v2998;

    // 0x1809ce68b: mov rsi, r9
    rsi = v5395;

    // 0x1809ce68e: xor rsi, rax
    rsi = t56;

    // 0x1809ce691: imul rsi, rax
    rsi = t57;

    // 0x1809ce695: mov rcx, rsi
    rcx = v5406;

    // 0x1809ce698: shr rcx, 0x3c
    rcx = t58;

    // 0x1809ce69c: mov rdx, rsi
    rdx = v5406;

    // 0x1809ce69f: shr rdx, 0x20
    rdx = t59;

    // 0x1809ce6a3: shr rdx, cl
    rdx = t60;

    // 0x1809ce6a6: xor rdx, rsi
    rdx = t61;

    // 0x1809ce6b3: mov r8, r9
    r8 = v5395;

    // 0x1809ce6b6: xor r8, rdi
    r8 = t62;

    // 0x1809ce6b9: imul r8, rdi
    r8 = t63;

    // 0x1809ce6bd: mov rcx, r8
    rcx = v5453;

    // 0x1809ce6c0: shr rcx, 0x3c
    rcx = t64;

    // 0x1809ce6c4: mov rsi, r8
    rsi = v5453;

    // 0x1809ce6c7: shr rsi, 0x20
    rsi = t65;

    // 0x1809ce6cb: shr rsi, cl
    rsi = t66;

    // 0x1809ce6ce: imul rdx, rax
    rdx = t67;

    // 0x1809ce6d2: xor rsi, r8
    rsi = t68;

    // 0x1809ce6d5: imul rsi, rdi
    rsi = t69;

    // 0x1809ce6d9: xor rsi, rdx
    rsi = t70;

    // 0x1809ce6e6: mov rdi, r9
    rdi = v5395;

    // 0x1809ce6e9: xor rdi, rax
    rdi = t71;

    // 0x1809ce6ec: imul rdi, rax
    rdi = t72;

    // 0x1809ce6f0: mov rcx, rdi
    rcx = v5515;

    // 0x1809ce6f3: shr rcx, 0x3c
    rcx = t73;

    // 0x1809ce6f7: mov r8, rdi
    r8 = v5515;

    // 0x1809ce6fa: shr r8, 0x20
    r8 = t74;

    // 0x1809ce6fe: shr r8, cl
    r8 = t75;

    // 0x1809ce70b: xor rcx, rsi
    rcx = t76;

    // 0x1809ce70e: xor r8, rdi
    r8 = t77;

    // 0x1809ce711: imul r8, rax
    r8 = t78;

    // 0x1809ce715: xor r8, rdx
    r8 = t79;

    // 0x1809ce722: xor rax, r8
    rax = t80;

    // 0x1809ce725: or rax, rcx
    rax = t81;

    // 0x1809ce732: mov rdi, r9
    rdi = v5395;

    // 0x1809ce735: xor rdi, rsi
    rdi = t82;

    // 0x1809ce738: imul rdi, rsi
    rdi = t83;

    // 0x1809ce73c: mov rcx, rdi
    rcx = v5598;

    // 0x1809ce73f: shr rcx, 0x3c
    rcx = t84;

    // 0x1809ce743: mov r8, rdi
    r8 = v5598;

    // 0x1809ce746: shr r8, 0x20
    r8 = t85;

    // 0x1809ce74a: shr r8, cl
    r8 = t86;

    // 0x1809ce74d: xor r8, rdi
    r8 = t87;

    // 0x1809ce750: imul r8, rsi
    r8 = t88;

    // 0x1809ce754: xor r8, rdx
    r8 = t89;

    // 0x1809ce761: xor rcx, r8
    rcx = t90;

    // 0x1809ce76b: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v4026;

    // 0x1809ce787: add rsi, r12
    rsi = v4911;

    // 0x1809ce7a6: or rcx, rax
    rcx = t91;

    // 0x1809ce7a9: sete r15b
    r15 = t92;

    // 0x1809ce7b7: mov rdi, r9
    rdi = v5395;

    // 0x1809ce7ba: xor rdi, rax
    rdi = t93;

    // 0x1809ce7bd: imul rdi, rax
    rdi = t94;

    // 0x1809ce7c1: mov rcx, rdi
    rcx = v5755;

    // 0x1809ce7c4: shr rcx, 0x3c
    rcx = t95;

    // 0x1809ce7c8: mov r8, rdi
    r8 = v5755;

    // 0x1809ce7cb: shr r8, 0x20
    r8 = t96;

    // 0x1809ce7cf: shr r8, cl
    r8 = t97;

    // 0x1809ce7dc: mov r9, qword ptr [rbp - 0xa8]
    r9 = v4100;

    // 0x1809ce7e3: mov r10, qword ptr [rbp - 0x50]
    r10 = v3065;

    // 0x1809ce7eb: xor r8, rdi
    r8 = t98;

    // 0x1809ce7ee: imul r8, rax
    r8 = t99;

    // 0x1809ce7f2: xor r8, rdx
    r8 = t100;

    // 0x1809ce7f5: sub r8, r12
    r8 = t101;

    // 0x1809ce7f8: sub r8, r13
    r8 = v5819;

    // 0x1809ce7fb: sub r8, r11
    r8 = v5827;

    // 0x1809ce7fe: sub r8, r14
    r8 = v5835;

    // 0x1809ce80b: add r9, r8
    r9 = t102;

    // 0x1809ce818: mov rdi, r10
    rdi = v5788;

    // 0x1809ce81b: mov r8, r10
    r8 = v5788;

    // 0x1809ce81e: xor r8, rdx
    r8 = v5861;

    // 0x1809ce825: mov rcx, r8
    rcx = v5874;

    // 0x1809ce82c: mov rax, r8
    rax = v5874;

    // 0x1809ce843: mov r11, rdi
    r11 = v5863;

    // 0x1809ce846: xor r11, r10
    r11 = v5910;

    // 0x1809ce84d: mov rcx, r11
    rcx = v5921;

    // 0x1809ce854: mov r8, r11
    r8 = v5921;

    // 0x1809ce876: mov r10, rdi
    r10 = v5863;

    // 0x1809ce879: xor r10, rdx
    r10 = v5972;

    // 0x1809ce880: mov rcx, r10
    rcx = v5983;

    // 0x1809ce887: mov r11, r10
    r11 = v5983;

    // 0x1809ce8c0: or rdx, rcx
    rdx = v6014;

    // 0x1809ce8d0: mov r10, rdi
    r10 = v5863;

    // 0x1809ce8d3: mov r15, rdi
    r15 = v5863;

    // 0x1809ce8d6: xor r10, r8
    r10 = v6079;

    // 0x1809ce8dd: mov rcx, r10
    rcx = v6092;

    // 0x1809ce8e4: mov r11, r10
    r11 = v6092;

    // 0x1809ce8f8: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v4232;

    // 0x1809ce8ff: mov r13, qword ptr [rbp - 0xb8]
    r13 = v4442;

    // 0x1809ce92f: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4544;

    // 0x1809ce947: mov r10, r15
    r10 = v6083;

    // 0x1809ce94a: xor r10, rdi
    r10 = v6188;

    // 0x1809ce951: mov rcx, r10
    rcx = v6199;

    // 0x1809ce958: mov r8, r10
    r8 = v6199;

    // 0x1809ce95f: shr r8, cl
    r8 = v6214;

    // 0x1809ce971: mov rax, r8
    rax = v6248;

    // 0x1809ce977: sub rax, qword ptr [rbp - 0x98]
    rax = v6257;

    // 0x1809ce97e: sub rax, qword ptr [rbp - 0x90]
    rax = v6265;

    // 0x1809ce985: sub rax, r14
    rax = v6273;

    // 0x1809ce988: sub rax, r9
    rax = v6281;

    // 0x1809ce99f: add rsi, r14
    rsi = v6307;

    // 0x1809ce9a2: add rsi, r9
    rsi = v6315;

    // 0x1809ce9b2: mov rdx, rax
    rdx = v6333;

    // 0x1809ce9b5: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2833;

    // 0x1809ce9c1: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3138;

    // 0x1809ce9cc: add rdx, rdi
    rdx = v6341;

    // 0x1809ce9d3: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3039;

    // 0x1809ce9d7: sub rdx, rsi
    rdx = t103;

    // 0x1809ce9da: mov r10, qword ptr [rbp - 0x10]
    r10 = v5274;

    // 0x1809ce9de: mov rcx, r10
    rcx = v6404;

    // 0x1809ce9e1: mov r12, qword ptr [rbp - 0x20]
    r12 = v5110;

    // 0x1809ce9e5: or rcx, r12
    rcx = v6408;

    // 0x1809ce9ec: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2818;

    // 0x1809ce9f0: sub rdx, rsi
    rdx = t104;

    // 0x1809ce9f3: lea r9, [rcx + rsi]
    r9 = v6364;

    // 0x1809ce9f7: sub rdx, rcx
    rdx = v6423;

    // 0x1809ce9fa: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6048;

    // 0x1809ce9fe: or rdi, qword ptr [rbp - 0x28]
    rdi = v5711;

    // 0x1809cea02: mov rsi, rbx
    rsi = v6230;

    // 0x1809cea05: or rsi, rdi
    rsi = v6443;

    // 0x1809cea0c: add rdx, r9
    rdx = v6431;

    // 0x1809cea13: mov rcx, r15
    rcx = v6083;

    // 0x1809cea16: sub rcx, r11
    rcx = v6482;

    // 0x1809cea1d: mov r14, qword ptr [rbp - 0x60]
    r14 = v2944;

    // 0x1809cea21: sub r14, r11
    r14 = v6496;

    // 0x1809cea28: sub r14, rcx
    r14 = v6498;

    // 0x1809cea2b: mov rcx, rsi
    rcx = v6452;

    // 0x1809cea2e: or rcx, r10
    rcx = v6404;

    // 0x1809cea35: add r14, r9
    r14 = v6506;

    // 0x1809cea3c: mov r10, qword ptr [rbp - 0x108]
    r10 = v3052;

    // 0x1809cea43: mov r9, qword ptr [rbp - 0x80]
    r9 = v3261;

    // 0x1809cea47: sub r10, r9
    r10 = v6548;

    // 0x1809cea4e: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2959;

    // 0x1809cea52: sub rdx, r9
    rdx = v6564;

    // 0x1809cea55: add r9, r10
    r9 = v6560;

    // 0x1809cea58: sub rdx, r10
    rdx = v6566;

    // 0x1809cea5f: add rdx, r9
    rdx = v6574;

    // 0x1809cea70: mov r10, r15
    r10 = v6083;

    // 0x1809cea73: xor r10, r9
    r10 = v6613;

    // 0x1809cea7a: mov rcx, r10
    rcx = v6624;

    // 0x1809cea81: mov r11, r10
    r11 = v6624;

    // 0x1809cea98: xor r15, r10
    r15 = v6660;

    // 0x1809cea9f: mov rcx, r15
    rcx = v6669;

    // 0x1809ceaa6: mov r14, r15
    r14 = v6669;

    // 0x1809cead9: mov r11, qword ptr [rbp - 0x110]
    r11 = v2972;

    // 0x1809ceae0: sub r10, r11
    r10 = v6731;

    // 0x1809ceaf4: add rcx, r11
    rcx = v6735;

    // 0x1809ceb05: mov r9, qword ptr [rbp - 0x118]
    r9 = v2985;

    // 0x1809ceb0c: sub r10, r9
    r10 = t105;

    // 0x1809ceb19: add r11, r10
    r11 = t106;

    // 0x1809ceb20: add r11, r9
    r11 = v6773;

    // 0x1809ceb23: mov r9, qword ptr [rbp - 0x100]
    r9 = v3871;

    // 0x1809ceb2a: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v4870;

    // 0x1809ceb31: sub r9, rdx
    r9 = v6805;

    // 0x1809ceb34: imul r9, qword ptr [rbp - 0x30]
    r9 = v6809;

    // 0x1809ceb39: mov r14, r9
    r14 = v6817;

    // 0x1809ceb3c: or rdi, r12
    rdi = v6408;

    // 0x1809ceb3f: mov r9, qword ptr [rbp - 0x10]
    r9 = v5274;

    // 0x1809ceb43: or r9, rbx
    r9 = v6230;

    // 0x1809ceb46: or r9, rdi
    r9 = v6823;

    // 0x1809ceb49: mov r10, qword ptr [rbp - 0x120]
    r10 = v3013;

    // 0x1809ceb50: sub r10, rdx
    r10 = v6846;

    // 0x1809ceb53: sub r10, r14
    r10 = t107;

    // 0x1809ceb5a: add r10, r14
    r10 = v6821;

    // 0x1809ceb5d: add r10, rdx
    r10 = v6868;

    // 0x1809ceb60: mov r14, r10
    r14 = v6876;

    // 0x1809ceb65: mov r10, qword ptr [rbp - 0x128]
    r10 = v3026;

    // 0x1809ceb6c: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4358;

    // 0x1809ceb73: sub r10, rdx
    r10 = t108;

    // 0x1809ceb7d: mov r12, qword ptr [rbp - 0x48]
    r12 = v5250;

    // 0x1809ceb81: or r12, qword ptr [rbp - 0xc0]
    r12 = t109;

    // 0x1809ceb88: mov r12, qword ptr [rbp - 0xd8]
    r12 = v2673;

    // 0x1809ceb8f: mov r15, qword ptr [rbp - 0x38]
    r15 = v6375;

    // 0x1809ceb97: mov r13, qword ptr [rbp - 0x70]
    r13 = v6463;

    // 0x1809ceba0: mov r13, qword ptr [rbp - 0x60]
    r13 = v6529;

    // 0x1809ceba9: mov r13, qword ptr [rbp - 0x68]
    r13 = v6594;

    // 0x1809cebcd: setne cl
    rcx = t110;

    // 0x1809cebd0: or cl, dil
    rcx = t111;

    // 0x1809cebd3: and cl, al
    rcx = t112;

    // 0x1809cebd5: movzx eax, cl
    rax = t113;

    // 0x1809cebd8: or rax, rsi
    rax = v7023;

    // 0x1809cebdb: imul rax, r10
    rax = t114;

    // 0x1809cebdf: add rax, rdx
    rax = t115;

    // 0x1809cebf2: add r9, qword ptr [rbp - 0xf0]
    r9 = v4307;

    // 0x1809cec01: mov rdi, qword ptr [rbp - 0x88]
    rdi = v2792;

    // 0x1809cec08: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5345;

    // 0x1809cec0c: add rcx, rdi
    rcx = t116;

    // 0x1809cec19: sub rax, rcx
    rax = t117;

    // 0x1809cec1c: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5711;

    // 0x1809cec24: add rax, rcx
    rax = v7082;

    // 0x1809cec31: sub rcx, rax
    rcx = t118;

    // 0x1809cec3e: add rsi, rax
    rsi = t119;

    // 0x1809cec45: add rsi, rcx
    rsi = v7126;

    // 0x1809cec6e: add rcx, rax
    rcx = v7179;

    // 0x1809cec98: mov rax, qword ptr [rbp - 0xe0]
    rax = v4894;

    // 0x1809cec9f: imul rcx, rax
    rcx = v7221;

    // 0x1809cecb4: imul rsi, rax
    rsi = v7237;

    // 0x1809cecca: sub rsi, rax
    rsi = v7239;

    // 0x1809cecdf: sub rsi, rdi
    rsi = v7257;

    // 0x1809cecf3: sub rsi, r8
    rsi = v7279;

    // 0x1809ced08: sub rsi, r9
    rsi = v7301;

    // 0x1809ced1c: add rax, rcx
    rax = v7229;

    // 0x1809ced1f: add rax, rdi
    rax = v7345;

    // 0x1809ced22: add rax, r8
    rax = v7353;

    // 0x1809ced25: add rax, r9
    rax = v7361;

    // 0x1809ced28: add rax, r10
    rax = v7369;

    // 0x1809ced42: pop rbp
    rbp = v2057;

    // 0x18039101f: mov rsp, r12
    rsp = v6918;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6933;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6946;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6959;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v6759;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6797;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6884;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7036;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7059;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180006a2f: mov rsi, r9
    rsi = v7457;

    // 0x180006a32: mov rdi, r8
    rdi = v7435;

    // 0x180006a35: mov rbx, rdx
    rbx = v7445;

    // 0x180006a38: mov rax, rcx
    rax = v7443;

    // 0x180006a4f: mov r10, rcx
    r10 = v7443;

    // 0x180006a56: mov r9, r10
    r9 = v7589;

    // 0x180006a5d: mov rcx, r10
    rcx = v7589;

    // 0x180006a71: xor r9, r10
    r9 = v7611;

    // 0x180006a78: xor r9, rax
    r9 = v7627;

    // 0x180006a9c: xor r8, r10
    r8 = v7658;

    // 0x180006aac: xor r9, rcx
    r9 = v7618;

    // 0x180006ab3: mov rcx, rdi
    rcx = v7645;

    // 0x180006ab6: mov rdx, rsi
    rdx = v7575;

    // 0x180006b82: pop rbx
    rbx = v7463;

    // 0x180006b83: pop rdi
    rdi = v7429;

    // 0x180006b84: pop rsi
    rsi = v7471;

    // 0x180006b85: pop r14
    r14 = v7455;

    // 0x180006b87: pop r15
    r15 = v7451;
    rsp = 0x7fff001feff8;

    // 0x180291f30: mov rax, rcx
    rax = v7709;

    // 0x180291f33: lea r10, [rip - 0x291f3a]
    r10 = 0x180000000;

    // 0x180292074: cmovbe r9, rcx
    r9 = v7709;

    // 0x180292386: movdqu xmm0, xmmword ptr [rdx]
    zmm0 = 0x0;

    // 0x18029238a: movdqu xmm5, xmmword ptr [rdx + r8 - 0x10]
    zmm5 = 0x0;

    // 0x18029239e: mov r9, rcx
    r9 = v7709;

    // 0x1802923a5: sub r9, 0x10
    r9 = 0xfffffffffffffff0;

    // 0x1802923e6: movdqu xmm1, xmmword ptr [rdx + 0x40]
    zmm1 = 0x0;

    // 0x1802923eb: movdqu xmm2, xmmword ptr [rdx + 0x50]
    zmm2 = 0x0;

    // 0x1802923f0: movdqu xmm3, xmmword ptr [rdx + 0x60]
    zmm3 = 0x0;

    // 0x1802923f5: movdqu xmm4, xmmword ptr [rdx + 0x70]
    zmm4 = 0x0;

    // 0x18029240e: add rcx, 0x80
    rcx = 0x600000004a50;

    // 0x180292415: add rdx, 0x80
    rdx = 0x7fff00203670;

    // 0x18029241c: sub r8, 0x80
    r8 = 0x9ff4a2199909e50;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t120;
    *(uint8_t*)0x7fff001fee4e = t121;
    *(uint8_t*)0x7fff001fee4d = t122;
    *(uint8_t*)0x7fff001fee4c = t123;
    *(uint8_t*)0x7fff001fee4b = t124;
    *(uint8_t*)0x7fff001fee4a = t125;
    *(uint8_t*)0x7fff001fee49 = t126;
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
    *(uint8_t*)0x7fff001fee7f = t127;
    *(uint8_t*)0x7fff001fee7e = t128;
    *(uint8_t*)0x7fff001fee7d = t129;
    *(uint8_t*)0x7fff001fee7c = t130;
    *(uint8_t*)0x7fff001fee7b = t131;
    *(uint8_t*)0x7fff001fee7a = t132;
    *(uint8_t*)0x7fff001fee79 = t133;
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
    *(uint8_t*)0x7fff001fee27 = t134;
    *(uint8_t*)0x7fff001fee26 = t135;
    *(uint8_t*)0x7fff001fee25 = t136;
    *(uint8_t*)0x7fff001fee24 = t137;
    *(uint8_t*)0x7fff001fee23 = t138;
    *(uint8_t*)0x7fff001fee22 = t139;
    *(uint8_t*)0x7fff001fee21 = t140;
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
    *(uint8_t*)0x7fff001feebf = t141;
    *(uint8_t*)0x7fff001feebe = t142;
    *(uint8_t*)0x7fff001feebd = t143;
    *(uint8_t*)0x7fff001feebc = t144;
    *(uint8_t*)0x7fff001feebb = t145;
    *(uint8_t*)0x7fff001feeba = t146;
    *(uint8_t*)0x7fff001feeb9 = t147;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t148;
    *(uint8_t*)0x7fff001feec6 = t149;
    *(uint8_t*)0x7fff001feec5 = t150;
    *(uint8_t*)0x7fff001feec4 = t151;
    *(uint8_t*)0x7fff001feec3 = t152;
    *(uint8_t*)0x7fff001feec2 = t153;
    *(uint8_t*)0x7fff001feec1 = t154;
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
    *(uint8_t*)0x7fff001feee7 = t155;
    *(uint8_t*)0x7fff001feee6 = t156;
    *(uint8_t*)0x7fff001feee5 = t157;
    *(uint8_t*)0x7fff001feee4 = t158;
    *(uint8_t*)0x7fff001feee3 = t159;
    *(uint8_t*)0x7fff001feee2 = t160;
    *(uint8_t*)0x7fff001feee1 = t161;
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
    *(uint8_t*)0x7fff001feeff = t162;
    *(uint8_t*)0x7fff001feefe = t163;
    *(uint8_t*)0x7fff001feefd = t164;
    *(uint8_t*)0x7fff001feefc = t165;
    *(uint8_t*)0x7fff001feefb = t166;
    *(uint8_t*)0x7fff001feefa = t167;
    *(uint8_t*)0x7fff001feef9 = t168;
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
    *(uint8_t*)0x7fff001fef0f = t169;
    *(uint8_t*)0x7fff001fef0e = t170;
    *(uint8_t*)0x7fff001fef0d = t171;
    *(uint8_t*)0x7fff001fef0c = t172;
    *(uint8_t*)0x7fff001fef0b = t173;
    *(uint8_t*)0x7fff001fef0a = t174;
    *(uint8_t*)0x7fff001fef09 = t175;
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
    *(uint8_t*)0x7fff001fef37 = t176;
    *(uint8_t*)0x7fff001fef36 = t177;
    *(uint8_t*)0x7fff001fef35 = t178;
    *(uint8_t*)0x7fff001fef34 = t179;
    *(uint8_t*)0x7fff001fef33 = t180;
    *(uint8_t*)0x7fff001fef32 = t181;
    *(uint8_t*)0x7fff001fef31 = t182;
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
    *(uint8_t*)0x7fff001fef67 = t183;
    *(uint8_t*)0x7fff001fef66 = t184;
    *(uint8_t*)0x7fff001fef65 = t185;
    *(uint8_t*)0x7fff001fef64 = t186;
    *(uint8_t*)0x7fff001fef63 = t187;
    *(uint8_t*)0x7fff001fef62 = t188;
    *(uint8_t*)0x7fff001fef61 = t189;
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
    *(uint8_t*)0x7fff001fef7f = t190;
    *(uint8_t*)0x7fff001fef7e = t191;
    *(uint8_t*)0x7fff001fef7d = t192;
    *(uint8_t*)0x7fff001fef7c = t193;
    *(uint8_t*)0x7fff001fef7b = t194;
    *(uint8_t*)0x7fff001fef7a = t195;
    *(uint8_t*)0x7fff001fef79 = t196;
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
    *(uint8_t*)0x7fff001fefbf = t197;
    *(uint8_t*)0x7fff001fefbe = t198;
    *(uint8_t*)0x7fff001fefbd = t199;
    *(uint8_t*)0x7fff001fefbc = t200;
    *(uint8_t*)0x7fff001fefbb = t201;
    *(uint8_t*)0x7fff001fefba = t202;
    *(uint8_t*)0x7fff001fefb9 = t203;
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

    // 0x1803f1f64: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181786e9a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181786eab: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1809cde07: push rbp
    *(uint8_t*)0x7fff001fee37 = t197;
    *(uint8_t*)0x7fff001fee36 = t198;
    *(uint8_t*)0x7fff001fee35 = t199;
    *(uint8_t*)0x7fff001fee34 = t200;
    *(uint8_t*)0x7fff001fee33 = t201;
    *(uint8_t*)0x7fff001fee32 = t202;
    *(uint8_t*)0x7fff001fee31 = t203;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1809cde16: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x4c;
    *(uint8_t*)0x7fff001fedae = 0x20;
    *(uint8_t*)0x7fff001fedad = 0xd3;
    *(uint8_t*)0x7fff001fedac = 0x19;
    *(uint8_t*)0x7fff001fedab = 0x89;
    *(uint8_t*)0x7fff001fedaa = 0x11;
    *(uint8_t*)0x7fff001feda9 = 0x5d;
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x1809cde22: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t204;
    *(uint8_t*)0x7fff001fee0e = t205;
    *(uint8_t*)0x7fff001fee0d = t206;
    *(uint8_t*)0x7fff001fee0c = t207;
    *(uint8_t*)0x7fff001fee0b = t208;
    *(uint8_t*)0x7fff001fee0a = t209;
    *(uint8_t*)0x7fff001fee09 = t210;
    *(uint64_t*)0x7fff001fee08 = v2805;

    // 0x1809cde2b: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t211;
    *(uint8_t*)0x7fff001fedc6 = t212;
    *(uint8_t*)0x7fff001fedc5 = t213;
    *(uint8_t*)0x7fff001fedc4 = t214;
    *(uint8_t*)0x7fff001fedc3 = t215;
    *(uint8_t*)0x7fff001fedc2 = t216;
    *(uint8_t*)0x7fff001fedc1 = t217;
    *(uint64_t*)0x7fff001fedc0 = v2818;

    // 0x1809cde56: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xe8410596ebd9bcad;

    // 0x1809cde59: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1809cde69: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xe8410596ebd9bcae;

    // 0x1809cde98: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x7f;
    *(uint8_t*)0x7fff001fed02 = 0xff;
    *(uint8_t*)0x7fff001fed01 = 0xb6;
    *(uint64_t*)0x7fff001fed00 = v2911;

    // 0x1809cdeae: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t218;
    *(uint8_t*)0x7fff001fedd6 = t219;
    *(uint8_t*)0x7fff001fedd5 = t220;
    *(uint8_t*)0x7fff001fedd4 = t221;
    *(uint8_t*)0x7fff001fedd3 = t222;
    *(uint8_t*)0x7fff001fedd2 = t223;
    *(uint8_t*)0x7fff001fedd1 = t224;
    *(uint64_t*)0x7fff001fedd0 = v2944;

    // 0x1809cdec3: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t225;
    *(uint8_t*)0x7fff001fedce = t226;
    *(uint8_t*)0x7fff001fedcd = t227;
    *(uint8_t*)0x7fff001fedcc = t228;
    *(uint8_t*)0x7fff001fedcb = t229;
    *(uint8_t*)0x7fff001fedca = t230;
    *(uint8_t*)0x7fff001fedc9 = t231;
    *(uint64_t*)0x7fff001fedc8 = v2959;

    // 0x1809cdecf: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v2972;

    // 0x1809cdede: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t232;
    *(uint8_t*)0x7fff001fed1e = t233;
    *(uint8_t*)0x7fff001fed1d = t234;
    *(uint8_t*)0x7fff001fed1c = t235;
    *(uint8_t*)0x7fff001fed1b = t236;
    *(uint8_t*)0x7fff001fed1a = t237;
    *(uint8_t*)0x7fff001fed19 = t238;
    *(uint64_t*)0x7fff001fed18 = v2985;

    // 0x1809cdeed: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t239;
    *(uint8_t*)0x7fff001fee1e = t240;
    *(uint8_t*)0x7fff001fee1d = t241;
    *(uint8_t*)0x7fff001fee1c = t242;
    *(uint8_t*)0x7fff001fee1b = t243;
    *(uint8_t*)0x7fff001fee1a = t244;
    *(uint8_t*)0x7fff001fee19 = t245;
    *(uint64_t*)0x7fff001fee18 = v2998;

    // 0x1809cdf01: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t246;
    *(uint8_t*)0x7fff001fed16 = t247;
    *(uint8_t*)0x7fff001fed15 = t248;
    *(uint8_t*)0x7fff001fed14 = t249;
    *(uint8_t*)0x7fff001fed13 = t250;
    *(uint8_t*)0x7fff001fed12 = t251;
    *(uint8_t*)0x7fff001fed11 = t252;
    *(uint64_t*)0x7fff001fed10 = v3013;

    // 0x1809cdf10: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t253;
    *(uint8_t*)0x7fff001fed0e = t254;
    *(uint8_t*)0x7fff001fed0d = t255;
    *(uint8_t*)0x7fff001fed0c = t256;
    *(uint8_t*)0x7fff001fed0b = t257;
    *(uint8_t*)0x7fff001fed0a = t258;
    *(uint8_t*)0x7fff001fed09 = t259;
    *(uint64_t*)0x7fff001fed08 = v3026;

    // 0x1809cdf1f: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t260;
    *(uint8_t*)0x7fff001fedde = t261;
    *(uint8_t*)0x7fff001feddd = t262;
    *(uint8_t*)0x7fff001feddc = t263;
    *(uint8_t*)0x7fff001feddb = t264;
    *(uint8_t*)0x7fff001fedda = t265;
    *(uint8_t*)0x7fff001fedd9 = t266;
    *(uint64_t*)0x7fff001fedd8 = v3039;

    // 0x1809cdf2b: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t267;
    *(uint8_t*)0x7fff001fed2e = t268;
    *(uint8_t*)0x7fff001fed2d = t269;
    *(uint8_t*)0x7fff001fed2c = t270;
    *(uint8_t*)0x7fff001fed2b = t271;
    *(uint8_t*)0x7fff001fed2a = t272;
    *(uint8_t*)0x7fff001fed29 = t273;
    *(uint64_t*)0x7fff001fed28 = v3052;

    // 0x1809cdf3a: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3065;

    // 0x1809cdf7c: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3138;

    // 0x1809cdf84: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x60000000044f = 0x0;
    *(uint8_t*)0x60000000044e = 0x0;
    *(uint8_t*)0x60000000044d = 0x0;
    *(uint8_t*)0x60000000044c = 0x0;
    *(uint8_t*)0x60000000044b = 0x0;
    *(uint8_t*)0x60000000044a = 0x0;
    *(uint8_t*)0x600000000449 = 0x0;
    *(uint8_t*)0x600000000448 = 0x0;
    *(uint8_t*)0x600000000447 = 0x0;
    *(uint8_t*)0x600000000446 = 0x0;
    *(uint8_t*)0x600000000445 = 0x0;
    *(uint8_t*)0x600000000444 = 0x0;
    *(uint8_t*)0x600000000443 = 0x0;
    *(uint8_t*)0x600000000442 = 0x0;
    *(uint8_t*)0x600000000441 = 0x0;
    *(uint128_t*)0x600000000440 = 0x0;

    // 0x1809cdf9b: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v3189;

    // 0x1809cdfaf: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v2877;

    // 0x1809cdfcb: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3261;

    // 0x1809cdff6: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v3011;

    // 0x1809ce140: cmp r13d, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809ce14a: test eax, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809ce160: test ecx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809ce16f: test r8d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809ce1b0: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xf0;
    *(uint64_t*)0x7fff001fed30 = v3871;

    // 0x1809ce1e8: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3949;

    // 0x1809ce211: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xae321513e848e44a;

    // 0x1809ce22c: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v4042;

    // 0x1809ce257: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0xf1;
    *(uint8_t*)0x7fff001fed8e = 0x31;
    *(uint8_t*)0x7fff001fed8d = 0xc1;
    *(uint8_t*)0x7fff001fed8c = 0x89;
    *(uint8_t*)0x7fff001fed8b = 0x26;
    *(uint8_t*)0x7fff001fed8a = 0xdf;
    *(uint8_t*)0x7fff001fed89 = 0xdd;
    *(uint64_t*)0x7fff001fed88 = v4100;

    // 0x1809ce2b5: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4026;

    // 0x1809ce2c3: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0xd5;
    *(uint8_t*)0x7fff001fed6e = 0xd7;
    *(uint8_t*)0x7fff001fed6d = 0x1;
    *(uint8_t*)0x7fff001fed6c = 0x5f;
    *(uint8_t*)0x7fff001fed6b = 0x96;
    *(uint8_t*)0x7fff001fed6a = 0xaf;
    *(uint8_t*)0x7fff001fed69 = 0x86;
    *(uint64_t*)0x7fff001fed68 = v4232;

    // 0x1809ce2da: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x64;
    *(uint8_t*)0x7fff001fedbe = 0xdd;
    *(uint8_t*)0x7fff001fedbd = 0xdd;
    *(uint8_t*)0x7fff001fedbc = 0xd;
    *(uint8_t*)0x7fff001fedbb = 0xe7;
    *(uint8_t*)0x7fff001fedba = 0x36;
    *(uint8_t*)0x7fff001fedb9 = 0x91;
    *(uint64_t*)0x7fff001fedb8 = v2833;

    // 0x1809ce31f: cmp rdx, rcx
    *(bytes<0>*)<sym> = v4300;

    // 0x1809ce322: adc esi, eax
    *(bytes<0>*)<sym> = t274;

    // 0x1809ce32b: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t275;
    *(uint8_t*)0x7fff001fed4e = t276;
    *(uint8_t*)0x7fff001fed4d = t277;
    *(uint8_t*)0x7fff001fed4c = t278;
    *(uint8_t*)0x7fff001fed4b = t279;
    *(uint8_t*)0x7fff001fed4a = t280;
    *(uint8_t*)0x7fff001fed49 = t281;
    *(uint64_t*)0x7fff001fed48 = v4358;

    // 0x1809ce335: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x4;
    *(uint64_t*)0x7fff001fed40 = v4307;

    // 0x1809ce349: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0xff;
    *(uint8_t*)0x7fff001fed3e = 0xff;
    *(uint8_t*)0x7fff001fed3d = 0xff;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0xff;
    *(uint8_t*)0x7fff001fed3a = 0xff;
    *(uint8_t*)0x7fff001fed39 = 0xfb;
    *(uint64_t*)0x7fff001fed38 = v4403;

    // 0x1809ce35d: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x4;
    *(uint64_t*)0x7fff001fed78 = v4442;

    // 0x1809ce3b8: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x6b;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x18;
    *(uint8_t*)0x7fff001fed84 = 0x61;
    *(uint8_t*)0x7fff001fed83 = 0x7;
    *(uint8_t*)0x7fff001fed82 = 0xbf;
    *(uint8_t*)0x7fff001fed81 = 0x85;
    *(uint64_t*)0x7fff001fed80 = v4544;

    // 0x1809ce4af: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v2673;

    // 0x1809ce4ca: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4870;

    // 0x1809ce4dd: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4894;

    // 0x1809ce59d: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5110;

    // 0x1809ce5b8: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t282;
    *(uint8_t*)0x7fff001fed76 = t283;
    *(uint8_t*)0x7fff001fed75 = t284;
    *(uint8_t*)0x7fff001fed74 = t285;
    *(uint8_t*)0x7fff001fed73 = t286;
    *(uint8_t*)0x7fff001fed72 = t287;
    *(uint8_t*)0x7fff001fed71 = t288;
    *(uint64_t*)0x7fff001fed70 = v5144;

    // 0x1809ce5f9: mov qword ptr [rcx + r14], r11
    *(uint64_t*)0x7fff001fece0 = v5208;

    // 0x1809ce619: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t289;
    *(uint8_t*)0x7fff001fedee = t290;
    *(uint8_t*)0x7fff001feded = t291;
    *(uint8_t*)0x7fff001fedec = t292;
    *(uint8_t*)0x7fff001fedeb = t293;
    *(uint8_t*)0x7fff001fedea = t294;
    *(uint8_t*)0x7fff001fede9 = t295;
    *(uint64_t*)0x7fff001fede8 = v5250;

    // 0x1809ce62d: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5274;

    // 0x1809ce660: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t296;
    *(uint8_t*)0x7fff001fedf6 = t297;
    *(uint8_t*)0x7fff001fedf5 = t298;
    *(uint8_t*)0x7fff001fedf4 = t299;
    *(uint8_t*)0x7fff001fedf3 = t300;
    *(uint8_t*)0x7fff001fedf2 = t301;
    *(uint8_t*)0x7fff001fedf1 = t302;
    *(uint64_t*)0x7fff001fedf0 = v5345;

    // 0x1809ce775: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5381;

    // 0x1809ce780: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5654;

    // 0x1809ce79b: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5711;

    // 0x1809ce7e7: mov qword ptr [rcx + r9], r10
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v5788;

    // 0x1809ce8b8: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6048;

    // 0x1809ce906: mov qword ptr [rcx + rdi], r13
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x4;
    *(uint64_t*)0x7fff001ff020 = v6125;

    // 0x1809ce922: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809ce9cf: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x9a;
    *(uint8_t*)0x7fff001fedfe = 0x2c;
    *(uint8_t*)0x7fff001fedfd = 0xc;
    *(uint8_t*)0x7fff001fedfc = 0xf1;
    *(uint8_t*)0x7fff001fedfb = 0x64;
    *(uint8_t*)0x7fff001fedfa = 0x84;
    *(uint8_t*)0x7fff001fedf9 = 0xc1;
    *(uint64_t*)0x7fff001fedf8 = v6375;

    // 0x1809cea0f: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x6;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6463;

    // 0x1809cea38: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6529;

    // 0x1809cea62: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6594;

    // 0x1809ceb93: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee47 = 0x9a;
    *(uint8_t*)0x7fff001fee46 = 0x2c;
    *(uint8_t*)0x7fff001fee45 = 0xc;
    *(uint8_t*)0x7fff001fee44 = 0xf1;
    *(uint8_t*)0x7fff001fee43 = 0x64;
    *(uint8_t*)0x7fff001fee42 = 0x84;
    *(uint8_t*)0x7fff001fee41 = 0xc1;
    *(uint64_t*)0x7fff001fee40 = v6920;

    // 0x1809ceb9b: mov qword ptr [r12 + 0x38], r13
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x6;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v6933;

    // 0x1809ceba4: mov qword ptr [r12 + 0x78], r13
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v6946;

    // 0x1809cebad: mov qword ptr [r12 + 0x80], r13
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v6959;

    // 0x1809cebb5: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v6759;

    // 0x1809cebbd: mov qword ptr [r12 + 0xa0], r11
    *(uint8_t*)0x7fff001feee7 = t303;
    *(uint8_t*)0x7fff001feee6 = t304;
    *(uint8_t*)0x7fff001feee5 = t305;
    *(uint8_t*)0x7fff001feee4 = t306;
    *(uint8_t*)0x7fff001feee3 = t307;
    *(uint8_t*)0x7fff001feee2 = t308;
    *(uint8_t*)0x7fff001feee1 = t309;
    *(uint64_t*)0x7fff001feee0 = v6797;

    // 0x1809cebc5: mov qword ptr [r12 + 0xc8], r14
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x7f;
    *(uint8_t*)0x7fff001fef0c = 0xff;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x1f;
    *(uint8_t*)0x7fff001fef09 = 0xf0;
    *(uint64_t*)0x7fff001fef08 = v6884;

    // 0x1809cebd5: movzx eax, cl
    *(bytes<0>*)<sym> = t310;
    *(bytes<0>*)<sym> = t311;

    // 0x1809cebe2: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t312;
    *(uint8_t*)0x7fff001fef36 = t313;
    *(uint8_t*)0x7fff001fef35 = t314;
    *(uint8_t*)0x7fff001fef34 = t315;
    *(uint8_t*)0x7fff001fef33 = t316;
    *(uint8_t*)0x7fff001fef32 = t317;
    *(uint8_t*)0x7fff001fef31 = t318;
    *(uint64_t*)0x7fff001fef30 = v7036;

    // 0x1809cebf9: mov qword ptr [r12 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x4;
    *(uint64_t*)0x7fff001fefb0 = v7059;

    // 0x1809cec48: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t319;
    *(uint8_t*)0x7fff001fefde = t320;
    *(uint8_t*)0x7fff001fefdd = t321;
    *(uint8_t*)0x7fff001fefdc = t322;
    *(uint8_t*)0x7fff001fefdb = t323;
    *(uint8_t*)0x7fff001fefda = t324;
    *(uint8_t*)0x7fff001fefd9 = t325;
    *(uint64_t*)0x7fff001fefd8 = v7138;

    // 0x1809cec71: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v7181;

    // 0x1809cec86: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v7202;

    // 0x180391022: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x10;
    *(uint64_t*)0x7fff001fee38 = 0x180391027;

    // 0x18039102f: call 0x180006a24
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x10;
    *(uint64_t*)0x7fff001feff8 = 0x180391034;

    // 0x180006a24: push r15
    *(uint8_t*)0x7fff001feff7 = t326;
    *(uint8_t*)0x7fff001feff6 = t327;
    *(uint8_t*)0x7fff001feff5 = t328;
    *(uint8_t*)0x7fff001feff4 = t329;
    *(uint8_t*)0x7fff001feff3 = t330;
    *(uint8_t*)0x7fff001feff2 = t331;
    *(uint8_t*)0x7fff001feff1 = t332;
    *(uint64_t*)0x7fff001feff0 = v7451;

    // 0x180006a26: push r14
    *(uint8_t*)0x7fff001fefef = t333;
    *(uint8_t*)0x7fff001fefee = t334;
    *(uint8_t*)0x7fff001fefed = t335;
    *(uint8_t*)0x7fff001fefec = t336;
    *(uint8_t*)0x7fff001fefeb = t337;
    *(uint8_t*)0x7fff001fefea = t338;
    *(uint8_t*)0x7fff001fefe9 = t339;
    *(uint64_t*)0x7fff001fefe8 = v7455;

    // 0x180006a28: push rsi
    *(uint8_t*)0x7fff001fefe7 = t340;
    *(uint8_t*)0x7fff001fefe6 = t341;
    *(uint8_t*)0x7fff001fefe5 = t342;
    *(uint8_t*)0x7fff001fefe4 = t343;
    *(uint8_t*)0x7fff001fefe3 = t344;
    *(uint8_t*)0x7fff001fefe2 = t345;
    *(uint8_t*)0x7fff001fefe1 = t346;
    *(uint64_t*)0x7fff001fefe0 = v7471;

    // 0x180006a29: push rdi
    *(uint8_t*)0x7fff001fefdf = t347;
    *(uint8_t*)0x7fff001fefde = t348;
    *(uint8_t*)0x7fff001fefdd = t349;
    *(uint8_t*)0x7fff001fefdc = t350;
    *(uint8_t*)0x7fff001fefdb = t351;
    *(uint8_t*)0x7fff001fefda = t352;
    *(uint8_t*)0x7fff001fefd9 = t353;
    *(uint64_t*)0x7fff001fefd8 = v7429;

    // 0x180006a2a: push rbx
    *(uint8_t*)0x7fff001fefd7 = t354;
    *(uint8_t*)0x7fff001fefd6 = t355;
    *(uint8_t*)0x7fff001fefd5 = t356;
    *(uint8_t*)0x7fff001fefd4 = t357;
    *(uint8_t*)0x7fff001fefd3 = t358;
    *(uint8_t*)0x7fff001fefd2 = t359;
    *(uint8_t*)0x7fff001fefd1 = t360;
    *(uint64_t*)0x7fff001fefd0 = v7463;

    // 0x180006a9f: cmp rbx, r8
    *(bytes<0>*)<sym> = 0xf600b5de666f1ba0;

    // 0x180006aa4: mov qword ptr [rdi + 0x10], rbx
    *(uint64_t*)0x600000000450 = v7579;

    // 0x180006aaf: mov qword ptr [rdi + 0x18], r9
    *(uint64_t*)0x600000000458 = v7691;

    // 0x180291f3a: cmp r8, 0xf
    *(bytes<0>*)<sym> = 0x9ff4a219990e451;

    // 0x180292050: cmp r8, 0x20
    *(bytes<0>*)<sym> = 0x9ff4a219990e440;

    // 0x180292071: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0xffffe000ffe013e0;

    // 0x180292078: cmp rcx, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x180292081: cmp dword ptr [rip + 0x77f90], 3
    *(bytes<0>*)<sym> = 0xfffffffe;

    // 0x180292370: cmp r8, 0x800
    *(bytes<0>*)<sym> = 0x9ff4a219990dc60;

    // 0x180292379: test byte ptr [rip + 0x77e54], 2
    *(bytes<0>*)<sym> = 0x0;

    // 0x180292391: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990e3e0;

    // 0x1802923b2: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990e3d0;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x60000000045f = 0x0;
    *(uint8_t*)0x60000000045e = 0x0;
    *(uint8_t*)0x60000000045d = 0x0;
    *(uint8_t*)0x60000000045c = 0x0;
    *(uint8_t*)0x60000000045b = 0x0;
    *(uint8_t*)0x60000000045a = 0x0;
    *(uint8_t*)0x600000000459 = 0x0;
    *(uint8_t*)0x600000000457 = 0x0;
    *(uint8_t*)0x600000000456 = 0x0;
    *(uint8_t*)0x600000000455 = 0x0;
    *(uint8_t*)0x600000000454 = 0x0;
    *(uint8_t*)0x600000000453 = 0x0;
    *(uint8_t*)0x600000000452 = 0x0;
    *(uint8_t*)0x600000000451 = 0x0;
    *(uint128_t*)0x600000000450 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x60000000046f = 0x0;
    *(uint8_t*)0x60000000046e = 0x0;
    *(uint8_t*)0x60000000046d = 0x0;
    *(uint8_t*)0x60000000046c = 0x0;
    *(uint8_t*)0x60000000046b = 0x0;
    *(uint8_t*)0x60000000046a = 0x0;
    *(uint8_t*)0x600000000469 = 0x0;
    *(uint8_t*)0x600000000468 = 0x0;
    *(uint8_t*)0x600000000467 = 0x0;
    *(uint8_t*)0x600000000466 = 0x0;
    *(uint8_t*)0x600000000465 = 0x0;
    *(uint8_t*)0x600000000464 = 0x0;
    *(uint8_t*)0x600000000463 = 0x0;
    *(uint8_t*)0x600000000462 = 0x0;
    *(uint8_t*)0x600000000461 = 0x0;
    *(uint128_t*)0x600000000460 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x60000000047f = 0x0;
    *(uint8_t*)0x60000000047e = 0x0;
    *(uint8_t*)0x60000000047d = 0x0;
    *(uint8_t*)0x60000000047c = 0x0;
    *(uint8_t*)0x60000000047b = 0x0;
    *(uint8_t*)0x60000000047a = 0x0;
    *(uint8_t*)0x600000000479 = 0x0;
    *(uint8_t*)0x600000000478 = 0x0;
    *(uint8_t*)0x600000000477 = 0x0;
    *(uint8_t*)0x600000000476 = 0x0;
    *(uint8_t*)0x600000000475 = 0x0;
    *(uint8_t*)0x600000000474 = 0x0;
    *(uint8_t*)0x600000000473 = 0x0;
    *(uint8_t*)0x600000000472 = 0x0;
    *(uint8_t*)0x600000000471 = 0x0;
    *(uint128_t*)0x600000000470 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000048f = 0x0;
    *(uint8_t*)0x60000000048e = 0x0;
    *(uint8_t*)0x60000000048d = 0x0;
    *(uint8_t*)0x60000000048c = 0x0;
    *(uint8_t*)0x60000000048b = 0x0;
    *(uint8_t*)0x60000000048a = 0x0;
    *(uint8_t*)0x600000000489 = 0x0;
    *(uint8_t*)0x600000000488 = 0x0;
    *(uint8_t*)0x600000000487 = 0x0;
    *(uint8_t*)0x600000000486 = 0x0;
    *(uint8_t*)0x600000000485 = 0x0;
    *(uint8_t*)0x600000000484 = 0x0;
    *(uint8_t*)0x600000000483 = 0x0;
    *(uint8_t*)0x600000000482 = 0x0;
    *(uint8_t*)0x600000000481 = 0x0;
    *(uint128_t*)0x600000000480 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000049f = 0x0;
    *(uint8_t*)0x60000000049e = 0x0;
    *(uint8_t*)0x60000000049d = 0x0;
    *(uint8_t*)0x60000000049c = 0x0;
    *(uint8_t*)0x60000000049b = 0x0;
    *(uint8_t*)0x60000000049a = 0x0;
    *(uint8_t*)0x600000000499 = 0x0;
    *(uint8_t*)0x600000000498 = 0x0;
    *(uint8_t*)0x600000000497 = 0x0;
    *(uint8_t*)0x600000000496 = 0x0;
    *(uint8_t*)0x600000000495 = 0x0;
    *(uint8_t*)0x600000000494 = 0x0;
    *(uint8_t*)0x600000000493 = 0x0;
    *(uint8_t*)0x600000000492 = 0x0;
    *(uint8_t*)0x600000000491 = 0x0;
    *(uint128_t*)0x600000000490 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x6000000004af = 0x0;
    *(uint8_t*)0x6000000004ae = 0x0;
    *(uint8_t*)0x6000000004ad = 0x0;
    *(uint8_t*)0x6000000004ac = 0x0;
    *(uint8_t*)0x6000000004ab = 0x0;
    *(uint8_t*)0x6000000004aa = 0x0;
    *(uint8_t*)0x6000000004a9 = 0x0;
    *(uint8_t*)0x6000000004a8 = 0x0;
    *(uint8_t*)0x6000000004a7 = 0x0;
    *(uint8_t*)0x6000000004a6 = 0x0;
    *(uint8_t*)0x6000000004a5 = 0x0;
    *(uint8_t*)0x6000000004a4 = 0x0;
    *(uint8_t*)0x6000000004a3 = 0x0;
    *(uint8_t*)0x6000000004a2 = 0x0;
    *(uint8_t*)0x6000000004a1 = 0x0;
    *(uint128_t*)0x6000000004a0 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x6000000004bf = 0x0;
    *(uint8_t*)0x6000000004be = 0x0;
    *(uint8_t*)0x6000000004bd = 0x0;
    *(uint8_t*)0x6000000004bc = 0x0;
    *(uint8_t*)0x6000000004bb = 0x0;
    *(uint8_t*)0x6000000004ba = 0x0;
    *(uint8_t*)0x6000000004b9 = 0x0;
    *(uint8_t*)0x6000000004b8 = 0x0;
    *(uint8_t*)0x6000000004b7 = 0x0;
    *(uint8_t*)0x6000000004b6 = 0x0;
    *(uint8_t*)0x6000000004b5 = 0x0;
    *(uint8_t*)0x6000000004b4 = 0x0;
    *(uint8_t*)0x6000000004b3 = 0x0;
    *(uint8_t*)0x6000000004b2 = 0x0;
    *(uint8_t*)0x6000000004b1 = 0x0;
    *(uint128_t*)0x6000000004b0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x6000000004cf = 0x0;
    *(uint8_t*)0x6000000004ce = 0x0;
    *(uint8_t*)0x6000000004cd = 0x0;
    *(uint8_t*)0x6000000004cc = 0x0;
    *(uint8_t*)0x6000000004cb = 0x0;
    *(uint8_t*)0x6000000004ca = 0x0;
    *(uint8_t*)0x6000000004c9 = 0x0;
    *(uint8_t*)0x6000000004c8 = 0x0;
    *(uint8_t*)0x6000000004c7 = 0x0;
    *(uint8_t*)0x6000000004c6 = 0x0;
    *(uint8_t*)0x6000000004c5 = 0x0;
    *(uint8_t*)0x6000000004c4 = 0x0;
    *(uint8_t*)0x6000000004c3 = 0x0;
    *(uint8_t*)0x6000000004c2 = 0x0;
    *(uint8_t*)0x6000000004c1 = 0x0;
    *(uint128_t*)0x6000000004c0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990e350;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x6000000004df = 0x0;
    *(uint8_t*)0x6000000004de = 0x0;
    *(uint8_t*)0x6000000004dd = 0x0;
    *(uint8_t*)0x6000000004dc = 0x0;
    *(uint8_t*)0x6000000004db = 0x0;
    *(uint8_t*)0x6000000004da = 0x0;
    *(uint8_t*)0x6000000004d9 = 0x0;
    *(uint8_t*)0x6000000004d8 = 0x0;
    *(uint8_t*)0x6000000004d7 = 0x0;
    *(uint8_t*)0x6000000004d6 = 0x0;
    *(uint8_t*)0x6000000004d5 = 0x0;
    *(uint8_t*)0x6000000004d4 = 0x0;
    *(uint8_t*)0x6000000004d3 = 0x0;
    *(uint8_t*)0x6000000004d2 = 0x0;
    *(uint8_t*)0x6000000004d1 = 0x0;
    *(uint128_t*)0x6000000004d0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x6000000004ef = 0x0;
    *(uint8_t*)0x6000000004ee = 0x0;
    *(uint8_t*)0x6000000004ed = 0x0;
    *(uint8_t*)0x6000000004ec = 0x0;
    *(uint8_t*)0x6000000004eb = 0x0;
    *(uint8_t*)0x6000000004ea = 0x0;
    *(uint8_t*)0x6000000004e9 = 0x0;
    *(uint8_t*)0x6000000004e8 = 0x0;
    *(uint8_t*)0x6000000004e7 = 0x0;
    *(uint8_t*)0x6000000004e6 = 0x0;
    *(uint8_t*)0x6000000004e5 = 0x0;
    *(uint8_t*)0x6000000004e4 = 0x0;
    *(uint8_t*)0x6000000004e3 = 0x0;
    *(uint8_t*)0x6000000004e2 = 0x0;
    *(uint8_t*)0x6000000004e1 = 0x0;
    *(uint128_t*)0x6000000004e0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x6000000004ff = 0x0;
    *(uint8_t*)0x6000000004fe = 0x0;
    *(uint8_t*)0x6000000004fd = 0x0;
    *(uint8_t*)0x6000000004fc = 0x0;
    *(uint8_t*)0x6000000004fb = 0x0;
    *(uint8_t*)0x6000000004fa = 0x0;
    *(uint8_t*)0x6000000004f9 = 0x0;
    *(uint8_t*)0x6000000004f8 = 0x0;
    *(uint8_t*)0x6000000004f7 = 0x0;
    *(uint8_t*)0x6000000004f6 = 0x0;
    *(uint8_t*)0x6000000004f5 = 0x0;
    *(uint8_t*)0x6000000004f4 = 0x0;
    *(uint8_t*)0x6000000004f3 = 0x0;
    *(uint8_t*)0x6000000004f2 = 0x0;
    *(uint8_t*)0x6000000004f1 = 0x0;
    *(uint128_t*)0x6000000004f0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000050f = 0x0;
    *(uint8_t*)0x60000000050e = 0x0;
    *(uint8_t*)0x60000000050d = 0x0;
    *(uint8_t*)0x60000000050c = 0x0;
    *(uint8_t*)0x60000000050b = 0x0;
    *(uint8_t*)0x60000000050a = 0x0;
    *(uint8_t*)0x600000000509 = 0x0;
    *(uint8_t*)0x600000000508 = 0x0;
    *(uint8_t*)0x600000000507 = 0x0;
    *(uint8_t*)0x600000000506 = 0x0;
    *(uint8_t*)0x600000000505 = 0x0;
    *(uint8_t*)0x600000000504 = 0x0;
    *(uint8_t*)0x600000000503 = 0x0;
    *(uint8_t*)0x600000000502 = 0x0;
    *(uint8_t*)0x600000000501 = 0x0;
    *(uint128_t*)0x600000000500 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000051f = 0x0;
    *(uint8_t*)0x60000000051e = 0x0;
    *(uint8_t*)0x60000000051d = 0x0;
    *(uint8_t*)0x60000000051c = 0x0;
    *(uint8_t*)0x60000000051b = 0x0;
    *(uint8_t*)0x60000000051a = 0x0;
    *(uint8_t*)0x600000000519 = 0x0;
    *(uint8_t*)0x600000000518 = 0x0;
    *(uint8_t*)0x600000000517 = 0x0;
    *(uint8_t*)0x600000000516 = 0x0;
    *(uint8_t*)0x600000000515 = 0x0;
    *(uint8_t*)0x600000000514 = 0x0;
    *(uint8_t*)0x600000000513 = 0x0;
    *(uint8_t*)0x600000000512 = 0x0;
    *(uint8_t*)0x600000000511 = 0x0;
    *(uint128_t*)0x600000000510 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000052f = 0x0;
    *(uint8_t*)0x60000000052e = 0x0;
    *(uint8_t*)0x60000000052d = 0x0;
    *(uint8_t*)0x60000000052c = 0x0;
    *(uint8_t*)0x60000000052b = 0x0;
    *(uint8_t*)0x60000000052a = 0x0;
    *(uint8_t*)0x600000000529 = 0x0;
    *(uint8_t*)0x600000000528 = 0x0;
    *(uint8_t*)0x600000000527 = 0x0;
    *(uint8_t*)0x600000000526 = 0x0;
    *(uint8_t*)0x600000000525 = 0x0;
    *(uint8_t*)0x600000000524 = 0x0;
    *(uint8_t*)0x600000000523 = 0x0;
    *(uint8_t*)0x600000000522 = 0x0;
    *(uint8_t*)0x600000000521 = 0x0;
    *(uint128_t*)0x600000000520 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000053f = 0x0;
    *(uint8_t*)0x60000000053e = 0x0;
    *(uint8_t*)0x60000000053d = 0x0;
    *(uint8_t*)0x60000000053c = 0x0;
    *(uint8_t*)0x60000000053b = 0x0;
    *(uint8_t*)0x60000000053a = 0x0;
    *(uint8_t*)0x600000000539 = 0x0;
    *(uint8_t*)0x600000000538 = 0x0;
    *(uint8_t*)0x600000000537 = 0x0;
    *(uint8_t*)0x600000000536 = 0x0;
    *(uint8_t*)0x600000000535 = 0x0;
    *(uint8_t*)0x600000000534 = 0x0;
    *(uint8_t*)0x600000000533 = 0x0;
    *(uint8_t*)0x600000000532 = 0x0;
    *(uint8_t*)0x600000000531 = 0x0;
    *(uint128_t*)0x600000000530 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x60000000054f = 0x0;
    *(uint8_t*)0x60000000054e = 0x0;
    *(uint8_t*)0x60000000054d = 0x0;
    *(uint8_t*)0x60000000054c = 0x0;
    *(uint8_t*)0x60000000054b = 0x0;
    *(uint8_t*)0x60000000054a = 0x0;
    *(uint8_t*)0x600000000549 = 0x0;
    *(uint8_t*)0x600000000548 = 0x0;
    *(uint8_t*)0x600000000547 = 0x0;
    *(uint8_t*)0x600000000546 = 0x0;
    *(uint8_t*)0x600000000545 = 0x0;
    *(uint8_t*)0x600000000544 = 0x0;
    *(uint8_t*)0x600000000543 = 0x0;
    *(uint8_t*)0x600000000542 = 0x0;
    *(uint8_t*)0x600000000541 = 0x0;
    *(uint128_t*)0x600000000540 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990e2d0;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x60000000055f = 0x0;
    *(uint8_t*)0x60000000055e = 0x0;
    *(uint8_t*)0x60000000055d = 0x0;
    *(uint8_t*)0x60000000055c = 0x0;
    *(uint8_t*)0x60000000055b = 0x0;
    *(uint8_t*)0x60000000055a = 0x0;
    *(uint8_t*)0x600000000559 = 0x0;
    *(uint8_t*)0x600000000558 = 0x0;
    *(uint8_t*)0x600000000557 = 0x0;
    *(uint8_t*)0x600000000556 = 0x0;
    *(uint8_t*)0x600000000555 = 0x0;
    *(uint8_t*)0x600000000554 = 0x0;
    *(uint8_t*)0x600000000553 = 0x0;
    *(uint8_t*)0x600000000552 = 0x0;
    *(uint8_t*)0x600000000551 = 0x0;
    *(uint128_t*)0x600000000550 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x60000000056f = 0x0;
    *(uint8_t*)0x60000000056e = 0x0;
    *(uint8_t*)0x60000000056d = 0x0;
    *(uint8_t*)0x60000000056c = 0x0;
    *(uint8_t*)0x60000000056b = 0x0;
    *(uint8_t*)0x60000000056a = 0x0;
    *(uint8_t*)0x600000000569 = 0x0;
    *(uint8_t*)0x600000000568 = 0x0;
    *(uint8_t*)0x600000000567 = 0x0;
    *(uint8_t*)0x600000000566 = 0x0;
    *(uint8_t*)0x600000000565 = 0x0;
    *(uint8_t*)0x600000000564 = 0x0;
    *(uint8_t*)0x600000000563 = 0x0;
    *(uint8_t*)0x600000000562 = 0x0;
    *(uint8_t*)0x600000000561 = 0x0;
    *(uint128_t*)0x600000000560 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x60000000057f = 0x0;
    *(uint8_t*)0x60000000057e = 0x0;
    *(uint8_t*)0x60000000057d = 0x0;
    *(uint8_t*)0x60000000057c = 0x0;
    *(uint8_t*)0x60000000057b = 0x0;
    *(uint8_t*)0x60000000057a = 0x0;
    *(uint8_t*)0x600000000579 = 0x0;
    *(uint8_t*)0x600000000578 = 0x0;
    *(uint8_t*)0x600000000577 = 0x0;
    *(uint8_t*)0x600000000576 = 0x0;
    *(uint8_t*)0x600000000575 = 0x0;
    *(uint8_t*)0x600000000574 = 0x0;
    *(uint8_t*)0x600000000573 = 0x0;
    *(uint8_t*)0x600000000572 = 0x0;
    *(uint8_t*)0x600000000571 = 0x0;
    *(uint128_t*)0x600000000570 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000058f = 0x0;
    *(uint8_t*)0x60000000058e = 0x0;
    *(uint8_t*)0x60000000058d = 0x0;
    *(uint8_t*)0x60000000058c = 0x0;
    *(uint8_t*)0x60000000058b = 0x0;
    *(uint8_t*)0x60000000058a = 0x0;
    *(uint8_t*)0x600000000589 = 0x0;
    *(uint8_t*)0x600000000588 = 0x0;
    *(uint8_t*)0x600000000587 = 0x0;
    *(uint8_t*)0x600000000586 = 0x0;
    *(uint8_t*)0x600000000585 = 0x0;
    *(uint8_t*)0x600000000584 = 0x0;
    *(uint8_t*)0x600000000583 = 0x0;
    *(uint8_t*)0x600000000582 = 0x0;
    *(uint8_t*)0x600000000581 = 0x0;
    *(uint128_t*)0x600000000580 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000059f = 0x0;
    *(uint8_t*)0x60000000059e = 0x0;
    *(uint8_t*)0x60000000059d = 0x0;
    *(uint8_t*)0x60000000059c = 0x0;
    *(uint8_t*)0x60000000059b = 0x0;
    *(uint8_t*)0x60000000059a = 0x0;
    *(uint8_t*)0x600000000599 = 0x0;
    *(uint8_t*)0x600000000598 = 0x0;
    *(uint8_t*)0x600000000597 = 0x0;
    *(uint8_t*)0x600000000596 = 0x0;
    *(uint8_t*)0x600000000595 = 0x0;
    *(uint8_t*)0x600000000594 = 0x0;
    *(uint8_t*)0x600000000593 = 0x0;
    *(uint8_t*)0x600000000592 = 0x0;
    *(uint8_t*)0x600000000591 = 0x0;
    *(uint128_t*)0x600000000590 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x6000000005af = 0x0;
    *(uint8_t*)0x6000000005ae = 0x0;
    *(uint8_t*)0x6000000005ad = 0x0;
    *(uint8_t*)0x6000000005ac = 0x0;
    *(uint8_t*)0x6000000005ab = 0x0;
    *(uint8_t*)0x6000000005aa = 0x0;
    *(uint8_t*)0x6000000005a9 = 0x0;
    *(uint8_t*)0x6000000005a8 = 0x0;
    *(uint8_t*)0x6000000005a7 = 0x0;
    *(uint8_t*)0x6000000005a6 = 0x0;
    *(uint8_t*)0x6000000005a5 = 0x0;
    *(uint8_t*)0x6000000005a4 = 0x0;
    *(uint8_t*)0x6000000005a3 = 0x0;
    *(uint8_t*)0x6000000005a2 = 0x0;
    *(uint8_t*)0x6000000005a1 = 0x0;
    *(uint128_t*)0x6000000005a0 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x6000000005bf = 0x0;
    *(uint8_t*)0x6000000005be = 0x0;
    *(uint8_t*)0x6000000005bd = 0x0;
    *(uint8_t*)0x6000000005bc = 0x0;
    *(uint8_t*)0x6000000005bb = 0x0;
    *(uint8_t*)0x6000000005ba = 0x0;
    *(uint8_t*)0x6000000005b9 = 0x0;
    *(uint8_t*)0x6000000005b8 = 0x0;
    *(uint8_t*)0x6000000005b7 = 0x0;
    *(uint8_t*)0x6000000005b6 = 0x0;
    *(uint8_t*)0x6000000005b5 = 0x0;
    *(uint8_t*)0x6000000005b4 = 0x0;
    *(uint8_t*)0x6000000005b3 = 0x0;
    *(uint8_t*)0x6000000005b2 = 0x0;
    *(uint8_t*)0x6000000005b1 = 0x0;
    *(uint128_t*)0x6000000005b0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x6000000005cf = 0x0;
    *(uint8_t*)0x6000000005ce = 0x0;
    *(uint8_t*)0x6000000005cd = 0x0;
    *(uint8_t*)0x6000000005cc = 0x0;
    *(uint8_t*)0x6000000005cb = 0x0;
    *(uint8_t*)0x6000000005ca = 0x0;
    *(uint8_t*)0x6000000005c9 = 0x0;
    *(uint8_t*)0x6000000005c8 = 0x0;
    *(uint8_t*)0x6000000005c7 = 0x0;
    *(uint8_t*)0x6000000005c6 = 0x0;
    *(uint8_t*)0x6000000005c5 = 0x0;
    *(uint8_t*)0x6000000005c4 = 0x0;
    *(uint8_t*)0x6000000005c3 = 0x0;
    *(uint8_t*)0x6000000005c2 = 0x0;
    *(uint8_t*)0x6000000005c1 = 0x0;
    *(uint128_t*)0x6000000005c0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990e250;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x6000000005df = 0x0;
    *(uint8_t*)0x6000000005de = 0x0;
    *(uint8_t*)0x6000000005dd = 0x0;
    *(uint8_t*)0x6000000005dc = 0x0;
    *(uint8_t*)0x6000000005db = 0x0;
    *(uint8_t*)0x6000000005da = 0x0;
    *(uint8_t*)0x6000000005d9 = 0x0;
    *(uint8_t*)0x6000000005d8 = 0x0;
    *(uint8_t*)0x6000000005d7 = 0x0;
    *(uint8_t*)0x6000000005d6 = 0x0;
    *(uint8_t*)0x6000000005d5 = 0x0;
    *(uint8_t*)0x6000000005d4 = 0x0;
    *(uint8_t*)0x6000000005d3 = 0x0;
    *(uint8_t*)0x6000000005d2 = 0x0;
    *(uint8_t*)0x6000000005d1 = 0x0;
    *(uint128_t*)0x6000000005d0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x6000000005ef = 0x0;
    *(uint8_t*)0x6000000005ee = 0x0;
    *(uint8_t*)0x6000000005ed = 0x0;
    *(uint8_t*)0x6000000005ec = 0x0;
    *(uint8_t*)0x6000000005eb = 0x0;
    *(uint8_t*)0x6000000005ea = 0x0;
    *(uint8_t*)0x6000000005e9 = 0x0;
    *(uint8_t*)0x6000000005e8 = 0x0;
    *(uint8_t*)0x6000000005e7 = 0x0;
    *(uint8_t*)0x6000000005e6 = 0x0;
    *(uint8_t*)0x6000000005e5 = 0x0;
    *(uint8_t*)0x6000000005e4 = 0x0;
    *(uint8_t*)0x6000000005e3 = 0x0;
    *(uint8_t*)0x6000000005e2 = 0x0;
    *(uint8_t*)0x6000000005e1 = 0x0;
    *(uint128_t*)0x6000000005e0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x6000000005ff = 0x0;
    *(uint8_t*)0x6000000005fe = 0x0;
    *(uint8_t*)0x6000000005fd = 0x0;
    *(uint8_t*)0x6000000005fc = 0x0;
    *(uint8_t*)0x6000000005fb = 0x0;
    *(uint8_t*)0x6000000005fa = 0x0;
    *(uint8_t*)0x6000000005f9 = 0x0;
    *(uint8_t*)0x6000000005f8 = 0x0;
    *(uint8_t*)0x6000000005f7 = 0x0;
    *(uint8_t*)0x6000000005f6 = 0x0;
    *(uint8_t*)0x6000000005f5 = 0x0;
    *(uint8_t*)0x6000000005f4 = 0x0;
    *(uint8_t*)0x6000000005f3 = 0x0;
    *(uint8_t*)0x6000000005f2 = 0x0;
    *(uint8_t*)0x6000000005f1 = 0x0;
    *(uint128_t*)0x6000000005f0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000060f = 0x0;
    *(uint8_t*)0x60000000060e = 0x0;
    *(uint8_t*)0x60000000060d = 0x0;
    *(uint8_t*)0x60000000060c = 0x0;
    *(uint8_t*)0x60000000060b = 0x0;
    *(uint8_t*)0x60000000060a = 0x0;
    *(uint8_t*)0x600000000609 = 0x0;
    *(uint8_t*)0x600000000608 = 0x0;
    *(uint8_t*)0x600000000607 = 0x0;
    *(uint8_t*)0x600000000606 = 0x0;
    *(uint8_t*)0x600000000605 = 0x0;
    *(uint8_t*)0x600000000604 = 0x0;
    *(uint8_t*)0x600000000603 = 0x0;
    *(uint8_t*)0x600000000602 = 0x0;
    *(uint8_t*)0x600000000601 = 0x0;
    *(uint128_t*)0x600000000600 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000061f = 0x0;
    *(uint8_t*)0x60000000061e = 0x0;
    *(uint8_t*)0x60000000061d = 0x0;
    *(uint8_t*)0x60000000061c = 0x0;
    *(uint8_t*)0x60000000061b = 0x0;
    *(uint8_t*)0x60000000061a = 0x0;
    *(uint8_t*)0x600000000619 = 0x0;
    *(uint8_t*)0x600000000618 = 0x0;
    *(uint8_t*)0x600000000617 = 0x0;
    *(uint8_t*)0x600000000616 = 0x0;
    *(uint8_t*)0x600000000615 = 0x0;
    *(uint8_t*)0x600000000614 = 0x0;
    *(uint8_t*)0x600000000613 = 0x0;
    *(uint8_t*)0x600000000612 = 0x0;
    *(uint8_t*)0x600000000611 = 0x0;
    *(uint128_t*)0x600000000610 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000062f = 0x0;
    *(uint8_t*)0x60000000062e = 0x0;
    *(uint8_t*)0x60000000062d = 0x0;
    *(uint8_t*)0x60000000062c = 0x0;
    *(uint8_t*)0x60000000062b = 0x0;
    *(uint8_t*)0x60000000062a = 0x0;
    *(uint8_t*)0x600000000629 = 0x0;
    *(uint8_t*)0x600000000628 = 0x0;
    *(uint8_t*)0x600000000627 = 0x0;
    *(uint8_t*)0x600000000626 = 0x0;
    *(uint8_t*)0x600000000625 = 0x0;
    *(uint8_t*)0x600000000624 = 0x0;
    *(uint8_t*)0x600000000623 = 0x0;
    *(uint8_t*)0x600000000622 = 0x0;
    *(uint8_t*)0x600000000621 = 0x0;
    *(uint128_t*)0x600000000620 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000063f = 0x0;
    *(uint8_t*)0x60000000063e = 0x0;
    *(uint8_t*)0x60000000063d = 0x0;
    *(uint8_t*)0x60000000063c = 0x0;
    *(uint8_t*)0x60000000063b = 0x0;
    *(uint8_t*)0x60000000063a = 0x0;
    *(uint8_t*)0x600000000639 = 0x0;
    *(uint8_t*)0x600000000638 = 0x0;
    *(uint8_t*)0x600000000637 = 0x0;
    *(uint8_t*)0x600000000636 = 0x0;
    *(uint8_t*)0x600000000635 = 0x0;
    *(uint8_t*)0x600000000634 = 0x0;
    *(uint8_t*)0x600000000633 = 0x0;
    *(uint8_t*)0x600000000632 = 0x0;
    *(uint8_t*)0x600000000631 = 0x0;
    *(uint128_t*)0x600000000630 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x60000000064f = 0x0;
    *(uint8_t*)0x60000000064e = 0x0;
    *(uint8_t*)0x60000000064d = 0x0;
    *(uint8_t*)0x60000000064c = 0x0;
    *(uint8_t*)0x60000000064b = 0x0;
    *(uint8_t*)0x60000000064a = 0x0;
    *(uint8_t*)0x600000000649 = 0x0;
    *(uint8_t*)0x600000000648 = 0x0;
    *(uint8_t*)0x600000000647 = 0x0;
    *(uint8_t*)0x600000000646 = 0x0;
    *(uint8_t*)0x600000000645 = 0x0;
    *(uint8_t*)0x600000000644 = 0x0;
    *(uint8_t*)0x600000000643 = 0x0;
    *(uint8_t*)0x600000000642 = 0x0;
    *(uint8_t*)0x600000000641 = 0x0;
    *(uint128_t*)0x600000000640 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990e1d0;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x60000000065f = 0x0;
    *(uint8_t*)0x60000000065e = 0x0;
    *(uint8_t*)0x60000000065d = 0x0;
    *(uint8_t*)0x60000000065c = 0x0;
    *(uint8_t*)0x60000000065b = 0x0;
    *(uint8_t*)0x60000000065a = 0x0;
    *(uint8_t*)0x600000000659 = 0x0;
    *(uint8_t*)0x600000000658 = 0x0;
    *(uint8_t*)0x600000000657 = 0x0;
    *(uint8_t*)0x600000000656 = 0x0;
    *(uint8_t*)0x600000000655 = 0x0;
    *(uint8_t*)0x600000000654 = 0x0;
    *(uint8_t*)0x600000000653 = 0x0;
    *(uint8_t*)0x600000000652 = 0x0;
    *(uint8_t*)0x600000000651 = 0x0;
    *(uint128_t*)0x600000000650 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x60000000066f = 0x0;
    *(uint8_t*)0x60000000066e = 0x0;
    *(uint8_t*)0x60000000066d = 0x0;
    *(uint8_t*)0x60000000066c = 0x0;
    *(uint8_t*)0x60000000066b = 0x0;
    *(uint8_t*)0x60000000066a = 0x0;
    *(uint8_t*)0x600000000669 = 0x0;
    *(uint8_t*)0x600000000668 = 0x0;
    *(uint8_t*)0x600000000667 = 0x0;
    *(uint8_t*)0x600000000666 = 0x0;
    *(uint8_t*)0x600000000665 = 0x0;
    *(uint8_t*)0x600000000664 = 0x0;
    *(uint8_t*)0x600000000663 = 0x0;
    *(uint8_t*)0x600000000662 = 0x0;
    *(uint8_t*)0x600000000661 = 0x0;
    *(uint128_t*)0x600000000660 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x60000000067f = 0x0;
    *(uint8_t*)0x60000000067e = 0x0;
    *(uint8_t*)0x60000000067d = 0x0;
    *(uint8_t*)0x60000000067c = 0x0;
    *(uint8_t*)0x60000000067b = 0x0;
    *(uint8_t*)0x60000000067a = 0x0;
    *(uint8_t*)0x600000000679 = 0x0;
    *(uint8_t*)0x600000000678 = 0x0;
    *(uint8_t*)0x600000000677 = 0x0;
    *(uint8_t*)0x600000000676 = 0x0;
    *(uint8_t*)0x600000000675 = 0x0;
    *(uint8_t*)0x600000000674 = 0x0;
    *(uint8_t*)0x600000000673 = 0x0;
    *(uint8_t*)0x600000000672 = 0x0;
    *(uint8_t*)0x600000000671 = 0x0;
    *(uint128_t*)0x600000000670 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000068f = 0x0;
    *(uint8_t*)0x60000000068e = 0x0;
    *(uint8_t*)0x60000000068d = 0x0;
    *(uint8_t*)0x60000000068c = 0x0;
    *(uint8_t*)0x60000000068b = 0x0;
    *(uint8_t*)0x60000000068a = 0x0;
    *(uint8_t*)0x600000000689 = 0x0;
    *(uint8_t*)0x600000000688 = 0x0;
    *(uint8_t*)0x600000000687 = 0x0;
    *(uint8_t*)0x600000000686 = 0x0;
    *(uint8_t*)0x600000000685 = 0x0;
    *(uint8_t*)0x600000000684 = 0x0;
    *(uint8_t*)0x600000000683 = 0x0;
    *(uint8_t*)0x600000000682 = 0x0;
    *(uint8_t*)0x600000000681 = 0x0;
    *(uint128_t*)0x600000000680 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000069f = 0x0;
    *(uint8_t*)0x60000000069e = 0x0;
    *(uint8_t*)0x60000000069d = 0x0;
    *(uint8_t*)0x60000000069c = 0x0;
    *(uint8_t*)0x60000000069b = 0x0;
    *(uint8_t*)0x60000000069a = 0x0;
    *(uint8_t*)0x600000000699 = 0x0;
    *(uint8_t*)0x600000000698 = 0x0;
    *(uint8_t*)0x600000000697 = 0x0;
    *(uint8_t*)0x600000000696 = 0x0;
    *(uint8_t*)0x600000000695 = 0x0;
    *(uint8_t*)0x600000000694 = 0x0;
    *(uint8_t*)0x600000000693 = 0x0;
    *(uint8_t*)0x600000000692 = 0x0;
    *(uint8_t*)0x600000000691 = 0x0;
    *(uint128_t*)0x600000000690 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x6000000006af = 0x0;
    *(uint8_t*)0x6000000006ae = 0x0;
    *(uint8_t*)0x6000000006ad = 0x0;
    *(uint8_t*)0x6000000006ac = 0x0;
    *(uint8_t*)0x6000000006ab = 0x0;
    *(uint8_t*)0x6000000006aa = 0x0;
    *(uint8_t*)0x6000000006a9 = 0x0;
    *(uint8_t*)0x6000000006a8 = 0x0;
    *(uint8_t*)0x6000000006a7 = 0x0;
    *(uint8_t*)0x6000000006a6 = 0x0;
    *(uint8_t*)0x6000000006a5 = 0x0;
    *(uint8_t*)0x6000000006a4 = 0x0;
    *(uint8_t*)0x6000000006a3 = 0x0;
    *(uint8_t*)0x6000000006a2 = 0x0;
    *(uint8_t*)0x6000000006a1 = 0x0;
    *(uint128_t*)0x6000000006a0 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x6000000006bf = 0x0;
    *(uint8_t*)0x6000000006be = 0x0;
    *(uint8_t*)0x6000000006bd = 0x0;
    *(uint8_t*)0x6000000006bc = 0x0;
    *(uint8_t*)0x6000000006bb = 0x0;
    *(uint8_t*)0x6000000006ba = 0x0;
    *(uint8_t*)0x6000000006b9 = 0x0;
    *(uint8_t*)0x6000000006b8 = 0x0;
    *(uint8_t*)0x6000000006b7 = 0x0;
    *(uint8_t*)0x6000000006b6 = 0x0;
    *(uint8_t*)0x6000000006b5 = 0x0;
    *(uint8_t*)0x6000000006b4 = 0x0;
    *(uint8_t*)0x6000000006b3 = 0x0;
    *(uint8_t*)0x6000000006b2 = 0x0;
    *(uint8_t*)0x6000000006b1 = 0x0;
    *(uint128_t*)0x6000000006b0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x6000000006cf = 0x0;
    *(uint8_t*)0x6000000006ce = 0x0;
    *(uint8_t*)0x6000000006cd = 0x0;
    *(uint8_t*)0x6000000006cc = 0x0;
    *(uint8_t*)0x6000000006cb = 0x0;
    *(uint8_t*)0x6000000006ca = 0x0;
    *(uint8_t*)0x6000000006c9 = 0x0;
    *(uint8_t*)0x6000000006c8 = 0x0;
    *(uint8_t*)0x6000000006c7 = 0x0;
    *(uint8_t*)0x6000000006c6 = 0x0;
    *(uint8_t*)0x6000000006c5 = 0x0;
    *(uint8_t*)0x6000000006c4 = 0x0;
    *(uint8_t*)0x6000000006c3 = 0x0;
    *(uint8_t*)0x6000000006c2 = 0x0;
    *(uint8_t*)0x6000000006c1 = 0x0;
    *(uint128_t*)0x6000000006c0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990e150;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x6000000006df = 0x0;
    *(uint8_t*)0x6000000006de = 0x0;
    *(uint8_t*)0x6000000006dd = 0x0;
    *(uint8_t*)0x6000000006dc = 0x0;
    *(uint8_t*)0x6000000006db = 0x0;
    *(uint8_t*)0x6000000006da = 0x0;
    *(uint8_t*)0x6000000006d9 = 0x0;
    *(uint8_t*)0x6000000006d8 = 0x0;
    *(uint8_t*)0x6000000006d7 = 0x0;
    *(uint8_t*)0x6000000006d6 = 0x0;
    *(uint8_t*)0x6000000006d5 = 0x0;
    *(uint8_t*)0x6000000006d4 = 0x0;
    *(uint8_t*)0x6000000006d3 = 0x0;
    *(uint8_t*)0x6000000006d2 = 0x0;
    *(uint8_t*)0x6000000006d1 = 0x0;
    *(uint128_t*)0x6000000006d0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x6000000006ef = 0x0;
    *(uint8_t*)0x6000000006ee = 0x0;
    *(uint8_t*)0x6000000006ed = 0x0;
    *(uint8_t*)0x6000000006ec = 0x0;
    *(uint8_t*)0x6000000006eb = 0x0;
    *(uint8_t*)0x6000000006ea = 0x0;
    *(uint8_t*)0x6000000006e9 = 0x0;
    *(uint8_t*)0x6000000006e8 = 0x0;
    *(uint8_t*)0x6000000006e7 = 0x0;
    *(uint8_t*)0x6000000006e6 = 0x0;
    *(uint8_t*)0x6000000006e5 = 0x0;
    *(uint8_t*)0x6000000006e4 = 0x0;
    *(uint8_t*)0x6000000006e3 = 0x0;
    *(uint8_t*)0x6000000006e2 = 0x0;
    *(uint8_t*)0x6000000006e1 = 0x0;
    *(uint128_t*)0x6000000006e0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x6000000006ff = 0x0;
    *(uint8_t*)0x6000000006fe = 0x0;
    *(uint8_t*)0x6000000006fd = 0x0;
    *(uint8_t*)0x6000000006fc = 0x0;
    *(uint8_t*)0x6000000006fb = 0x0;
    *(uint8_t*)0x6000000006fa = 0x0;
    *(uint8_t*)0x6000000006f9 = 0x0;
    *(uint8_t*)0x6000000006f8 = 0x0;
    *(uint8_t*)0x6000000006f7 = 0x0;
    *(uint8_t*)0x6000000006f6 = 0x0;
    *(uint8_t*)0x6000000006f5 = 0x0;
    *(uint8_t*)0x6000000006f4 = 0x0;
    *(uint8_t*)0x6000000006f3 = 0x0;
    *(uint8_t*)0x6000000006f2 = 0x0;
    *(uint8_t*)0x6000000006f1 = 0x0;
    *(uint128_t*)0x6000000006f0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000070f = 0x0;
    *(uint8_t*)0x60000000070e = 0x0;
    *(uint8_t*)0x60000000070d = 0x0;
    *(uint8_t*)0x60000000070c = 0x0;
    *(uint8_t*)0x60000000070b = 0x0;
    *(uint8_t*)0x60000000070a = 0x0;
    *(uint8_t*)0x600000000709 = 0x0;
    *(uint8_t*)0x600000000708 = 0x0;
    *(uint8_t*)0x600000000707 = 0x0;
    *(uint8_t*)0x600000000706 = 0x0;
    *(uint8_t*)0x600000000705 = 0x0;
    *(uint8_t*)0x600000000704 = 0x0;
    *(uint8_t*)0x600000000703 = 0x0;
    *(uint8_t*)0x600000000702 = 0x0;
    *(uint8_t*)0x600000000701 = 0x0;
    *(uint128_t*)0x600000000700 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000071f = 0x0;
    *(uint8_t*)0x60000000071e = 0x0;
    *(uint8_t*)0x60000000071d = 0x0;
    *(uint8_t*)0x60000000071c = 0x0;
    *(uint8_t*)0x60000000071b = 0x0;
    *(uint8_t*)0x60000000071a = 0x0;
    *(uint8_t*)0x600000000719 = 0x0;
    *(uint8_t*)0x600000000718 = 0x0;
    *(uint8_t*)0x600000000717 = 0x0;
    *(uint8_t*)0x600000000716 = 0x0;
    *(uint8_t*)0x600000000715 = 0x0;
    *(uint8_t*)0x600000000714 = 0x0;
    *(uint8_t*)0x600000000713 = 0x0;
    *(uint8_t*)0x600000000712 = 0x0;
    *(uint8_t*)0x600000000711 = 0x0;
    *(uint128_t*)0x600000000710 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000072f = 0x0;
    *(uint8_t*)0x60000000072e = 0x0;
    *(uint8_t*)0x60000000072d = 0x0;
    *(uint8_t*)0x60000000072c = 0x0;
    *(uint8_t*)0x60000000072b = 0x0;
    *(uint8_t*)0x60000000072a = 0x0;
    *(uint8_t*)0x600000000729 = 0x0;
    *(uint8_t*)0x600000000728 = 0x0;
    *(uint8_t*)0x600000000727 = 0x0;
    *(uint8_t*)0x600000000726 = 0x0;
    *(uint8_t*)0x600000000725 = 0x0;
    *(uint8_t*)0x600000000724 = 0x0;
    *(uint8_t*)0x600000000723 = 0x0;
    *(uint8_t*)0x600000000722 = 0x0;
    *(uint8_t*)0x600000000721 = 0x0;
    *(uint128_t*)0x600000000720 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000073f = 0x0;
    *(uint8_t*)0x60000000073e = 0x0;
    *(uint8_t*)0x60000000073d = 0x0;
    *(uint8_t*)0x60000000073c = 0x0;
    *(uint8_t*)0x60000000073b = 0x0;
    *(uint8_t*)0x60000000073a = 0x0;
    *(uint8_t*)0x600000000739 = 0x0;
    *(uint8_t*)0x600000000738 = 0x0;
    *(uint8_t*)0x600000000737 = 0x0;
    *(uint8_t*)0x600000000736 = 0x0;
    *(uint8_t*)0x600000000735 = 0x0;
    *(uint8_t*)0x600000000734 = 0x0;
    *(uint8_t*)0x600000000733 = 0x0;
    *(uint8_t*)0x600000000732 = 0x0;
    *(uint8_t*)0x600000000731 = 0x0;
    *(uint128_t*)0x600000000730 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x60000000074f = 0x0;
    *(uint8_t*)0x60000000074e = 0x0;
    *(uint8_t*)0x60000000074d = 0x0;
    *(uint8_t*)0x60000000074c = 0x0;
    *(uint8_t*)0x60000000074b = 0x0;
    *(uint8_t*)0x60000000074a = 0x0;
    *(uint8_t*)0x600000000749 = 0x0;
    *(uint8_t*)0x600000000748 = 0x0;
    *(uint8_t*)0x600000000747 = 0x0;
    *(uint8_t*)0x600000000746 = 0x0;
    *(uint8_t*)0x600000000745 = 0x0;
    *(uint8_t*)0x600000000744 = 0x0;
    *(uint8_t*)0x600000000743 = 0x0;
    *(uint8_t*)0x600000000742 = 0x0;
    *(uint8_t*)0x600000000741 = 0x0;
    *(uint128_t*)0x600000000740 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990e0d0;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x60000000075f = 0x0;
    *(uint8_t*)0x60000000075e = 0x0;
    *(uint8_t*)0x60000000075d = 0x0;
    *(uint8_t*)0x60000000075c = 0x0;
    *(uint8_t*)0x60000000075b = 0x0;
    *(uint8_t*)0x60000000075a = 0x0;
    *(uint8_t*)0x600000000759 = 0x0;
    *(uint8_t*)0x600000000758 = 0x0;
    *(uint8_t*)0x600000000757 = 0x0;
    *(uint8_t*)0x600000000756 = 0x0;
    *(uint8_t*)0x600000000755 = 0x0;
    *(uint8_t*)0x600000000754 = 0x0;
    *(uint8_t*)0x600000000753 = 0x0;
    *(uint8_t*)0x600000000752 = 0x0;
    *(uint8_t*)0x600000000751 = 0x0;
    *(uint128_t*)0x600000000750 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x60000000076f = 0x0;
    *(uint8_t*)0x60000000076e = 0x0;
    *(uint8_t*)0x60000000076d = 0x0;
    *(uint8_t*)0x60000000076c = 0x0;
    *(uint8_t*)0x60000000076b = 0x0;
    *(uint8_t*)0x60000000076a = 0x0;
    *(uint8_t*)0x600000000769 = 0x0;
    *(uint8_t*)0x600000000768 = 0x0;
    *(uint8_t*)0x600000000767 = 0x0;
    *(uint8_t*)0x600000000766 = 0x0;
    *(uint8_t*)0x600000000765 = 0x0;
    *(uint8_t*)0x600000000764 = 0x0;
    *(uint8_t*)0x600000000763 = 0x0;
    *(uint8_t*)0x600000000762 = 0x0;
    *(uint8_t*)0x600000000761 = 0x0;
    *(uint128_t*)0x600000000760 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x60000000077f = 0x0;
    *(uint8_t*)0x60000000077e = 0x0;
    *(uint8_t*)0x60000000077d = 0x0;
    *(uint8_t*)0x60000000077c = 0x0;
    *(uint8_t*)0x60000000077b = 0x0;
    *(uint8_t*)0x60000000077a = 0x0;
    *(uint8_t*)0x600000000779 = 0x0;
    *(uint8_t*)0x600000000778 = 0x0;
    *(uint8_t*)0x600000000777 = 0x0;
    *(uint8_t*)0x600000000776 = 0x0;
    *(uint8_t*)0x600000000775 = 0x0;
    *(uint8_t*)0x600000000774 = 0x0;
    *(uint8_t*)0x600000000773 = 0x0;
    *(uint8_t*)0x600000000772 = 0x0;
    *(uint8_t*)0x600000000771 = 0x0;
    *(uint128_t*)0x600000000770 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000078f = 0x0;
    *(uint8_t*)0x60000000078e = 0x0;
    *(uint8_t*)0x60000000078d = 0x0;
    *(uint8_t*)0x60000000078c = 0x0;
    *(uint8_t*)0x60000000078b = 0x0;
    *(uint8_t*)0x60000000078a = 0x0;
    *(uint8_t*)0x600000000789 = 0x0;
    *(uint8_t*)0x600000000788 = 0x0;
    *(uint8_t*)0x600000000787 = 0x0;
    *(uint8_t*)0x600000000786 = 0x0;
    *(uint8_t*)0x600000000785 = 0x0;
    *(uint8_t*)0x600000000784 = 0x0;
    *(uint8_t*)0x600000000783 = 0x0;
    *(uint8_t*)0x600000000782 = 0x0;
    *(uint8_t*)0x600000000781 = 0x0;
    *(uint128_t*)0x600000000780 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000079f = 0x0;
    *(uint8_t*)0x60000000079e = 0x0;
    *(uint8_t*)0x60000000079d = 0x0;
    *(uint8_t*)0x60000000079c = 0x0;
    *(uint8_t*)0x60000000079b = 0x0;
    *(uint8_t*)0x60000000079a = 0x0;
    *(uint8_t*)0x600000000799 = 0x0;
    *(uint8_t*)0x600000000798 = 0x0;
    *(uint8_t*)0x600000000797 = 0x0;
    *(uint8_t*)0x600000000796 = 0x0;
    *(uint8_t*)0x600000000795 = 0x0;
    *(uint8_t*)0x600000000794 = 0x0;
    *(uint8_t*)0x600000000793 = 0x0;
    *(uint8_t*)0x600000000792 = 0x0;
    *(uint8_t*)0x600000000791 = 0x0;
    *(uint128_t*)0x600000000790 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x6000000007af = 0x0;
    *(uint8_t*)0x6000000007ae = 0x0;
    *(uint8_t*)0x6000000007ad = 0x0;
    *(uint8_t*)0x6000000007ac = 0x0;
    *(uint8_t*)0x6000000007ab = 0x0;
    *(uint8_t*)0x6000000007aa = 0x0;
    *(uint8_t*)0x6000000007a9 = 0x0;
    *(uint8_t*)0x6000000007a8 = 0x0;
    *(uint8_t*)0x6000000007a7 = 0x0;
    *(uint8_t*)0x6000000007a6 = 0x0;
    *(uint8_t*)0x6000000007a5 = 0x0;
    *(uint8_t*)0x6000000007a4 = 0x0;
    *(uint8_t*)0x6000000007a3 = 0x0;
    *(uint8_t*)0x6000000007a2 = 0x0;
    *(uint8_t*)0x6000000007a1 = 0x0;
    *(uint128_t*)0x6000000007a0 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x6000000007bf = 0x0;
    *(uint8_t*)0x6000000007be = 0x0;
    *(uint8_t*)0x6000000007bd = 0x0;
    *(uint8_t*)0x6000000007bc = 0x0;
    *(uint8_t*)0x6000000007bb = 0x0;
    *(uint8_t*)0x6000000007ba = 0x0;
    *(uint8_t*)0x6000000007b9 = 0x0;
    *(uint8_t*)0x6000000007b8 = 0x0;
    *(uint8_t*)0x6000000007b7 = 0x0;
    *(uint8_t*)0x6000000007b6 = 0x0;
    *(uint8_t*)0x6000000007b5 = 0x0;
    *(uint8_t*)0x6000000007b4 = 0x0;
    *(uint8_t*)0x6000000007b3 = 0x0;
    *(uint8_t*)0x6000000007b2 = 0x0;
    *(uint8_t*)0x6000000007b1 = 0x0;
    *(uint128_t*)0x6000000007b0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x6000000007cf = 0x0;
    *(uint8_t*)0x6000000007ce = 0x0;
    *(uint8_t*)0x6000000007cd = 0x0;
    *(uint8_t*)0x6000000007cc = 0x0;
    *(uint8_t*)0x6000000007cb = 0x0;
    *(uint8_t*)0x6000000007ca = 0x0;
    *(uint8_t*)0x6000000007c9 = 0x0;
    *(uint8_t*)0x6000000007c8 = 0x0;
    *(uint8_t*)0x6000000007c7 = 0x0;
    *(uint8_t*)0x6000000007c6 = 0x0;
    *(uint8_t*)0x6000000007c5 = 0x0;
    *(uint8_t*)0x6000000007c4 = 0x0;
    *(uint8_t*)0x6000000007c3 = 0x0;
    *(uint8_t*)0x6000000007c2 = 0x0;
    *(uint8_t*)0x6000000007c1 = 0x0;
    *(uint128_t*)0x6000000007c0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990e050;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x6000000007df = 0x0;
    *(uint8_t*)0x6000000007de = 0x0;
    *(uint8_t*)0x6000000007dd = 0x0;
    *(uint8_t*)0x6000000007dc = 0x0;
    *(uint8_t*)0x6000000007db = 0x0;
    *(uint8_t*)0x6000000007da = 0x0;
    *(uint8_t*)0x6000000007d9 = 0x0;
    *(uint8_t*)0x6000000007d8 = 0x0;
    *(uint8_t*)0x6000000007d7 = 0x0;
    *(uint8_t*)0x6000000007d6 = 0x0;
    *(uint8_t*)0x6000000007d5 = 0x0;
    *(uint8_t*)0x6000000007d4 = 0x0;
    *(uint8_t*)0x6000000007d3 = 0x0;
    *(uint8_t*)0x6000000007d2 = 0x0;
    *(uint8_t*)0x6000000007d1 = 0x0;
    *(uint128_t*)0x6000000007d0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x6000000007ef = 0x0;
    *(uint8_t*)0x6000000007ee = 0x0;
    *(uint8_t*)0x6000000007ed = 0x0;
    *(uint8_t*)0x6000000007ec = 0x0;
    *(uint8_t*)0x6000000007eb = 0x0;
    *(uint8_t*)0x6000000007ea = 0x0;
    *(uint8_t*)0x6000000007e9 = 0x0;
    *(uint8_t*)0x6000000007e8 = 0x0;
    *(uint8_t*)0x6000000007e7 = 0x0;
    *(uint8_t*)0x6000000007e6 = 0x0;
    *(uint8_t*)0x6000000007e5 = 0x0;
    *(uint8_t*)0x6000000007e4 = 0x0;
    *(uint8_t*)0x6000000007e3 = 0x0;
    *(uint8_t*)0x6000000007e2 = 0x0;
    *(uint8_t*)0x6000000007e1 = 0x0;
    *(uint128_t*)0x6000000007e0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x6000000007ff = 0x0;
    *(uint8_t*)0x6000000007fe = 0x0;
    *(uint8_t*)0x6000000007fd = 0x0;
    *(uint8_t*)0x6000000007fc = 0x0;
    *(uint8_t*)0x6000000007fb = 0x0;
    *(uint8_t*)0x6000000007fa = 0x0;
    *(uint8_t*)0x6000000007f9 = 0x0;
    *(uint8_t*)0x6000000007f8 = 0x0;
    *(uint8_t*)0x6000000007f7 = 0x0;
    *(uint8_t*)0x6000000007f6 = 0x0;
    *(uint8_t*)0x6000000007f5 = 0x0;
    *(uint8_t*)0x6000000007f4 = 0x0;
    *(uint8_t*)0x6000000007f3 = 0x0;
    *(uint8_t*)0x6000000007f2 = 0x0;
    *(uint8_t*)0x6000000007f1 = 0x0;
    *(uint128_t*)0x6000000007f0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000080f = 0x0;
    *(uint8_t*)0x60000000080e = 0x0;
    *(uint8_t*)0x60000000080d = 0x0;
    *(uint8_t*)0x60000000080c = 0x0;
    *(uint8_t*)0x60000000080b = 0x0;
    *(uint8_t*)0x60000000080a = 0x0;
    *(uint8_t*)0x600000000809 = 0x0;
    *(uint8_t*)0x600000000808 = 0x0;
    *(uint8_t*)0x600000000807 = 0x0;
    *(uint8_t*)0x600000000806 = 0x0;
    *(uint8_t*)0x600000000805 = 0x0;
    *(uint8_t*)0x600000000804 = 0x0;
    *(uint8_t*)0x600000000803 = 0x0;
    *(uint8_t*)0x600000000802 = 0x0;
    *(uint8_t*)0x600000000801 = 0x0;
    *(uint128_t*)0x600000000800 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000081f = 0x0;
    *(uint8_t*)0x60000000081e = 0x0;
    *(uint8_t*)0x60000000081d = 0x0;
    *(uint8_t*)0x60000000081c = 0x0;
    *(uint8_t*)0x60000000081b = 0x0;
    *(uint8_t*)0x60000000081a = 0x0;
    *(uint8_t*)0x600000000819 = 0x0;
    *(uint8_t*)0x600000000818 = 0x0;
    *(uint8_t*)0x600000000817 = 0x0;
    *(uint8_t*)0x600000000816 = 0x0;
    *(uint8_t*)0x600000000815 = 0x0;
    *(uint8_t*)0x600000000814 = 0x0;
    *(uint8_t*)0x600000000813 = 0x0;
    *(uint8_t*)0x600000000812 = 0x0;
    *(uint8_t*)0x600000000811 = 0x0;
    *(uint128_t*)0x600000000810 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000082f = 0x0;
    *(uint8_t*)0x60000000082e = 0x0;
    *(uint8_t*)0x60000000082d = 0x0;
    *(uint8_t*)0x60000000082c = 0x0;
    *(uint8_t*)0x60000000082b = 0x0;
    *(uint8_t*)0x60000000082a = 0x0;
    *(uint8_t*)0x600000000829 = 0x0;
    *(uint8_t*)0x600000000828 = 0x0;
    *(uint8_t*)0x600000000827 = 0x0;
    *(uint8_t*)0x600000000826 = 0x0;
    *(uint8_t*)0x600000000825 = 0x0;
    *(uint8_t*)0x600000000824 = 0x0;
    *(uint8_t*)0x600000000823 = 0x0;
    *(uint8_t*)0x600000000822 = 0x0;
    *(uint8_t*)0x600000000821 = 0x0;
    *(uint128_t*)0x600000000820 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000083f = 0x0;
    *(uint8_t*)0x60000000083e = 0x0;
    *(uint8_t*)0x60000000083d = 0x0;
    *(uint8_t*)0x60000000083c = 0x0;
    *(uint8_t*)0x60000000083b = 0x0;
    *(uint8_t*)0x60000000083a = 0x0;
    *(uint8_t*)0x600000000839 = 0x0;
    *(uint8_t*)0x600000000838 = 0x0;
    *(uint8_t*)0x600000000837 = 0x0;
    *(uint8_t*)0x600000000836 = 0x0;
    *(uint8_t*)0x600000000835 = 0x0;
    *(uint8_t*)0x600000000834 = 0x0;
    *(uint8_t*)0x600000000833 = 0x0;
    *(uint8_t*)0x600000000832 = 0x0;
    *(uint8_t*)0x600000000831 = 0x0;
    *(uint128_t*)0x600000000830 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x60000000084f = 0x0;
    *(uint8_t*)0x60000000084e = 0x0;
    *(uint8_t*)0x60000000084d = 0x0;
    *(uint8_t*)0x60000000084c = 0x0;
    *(uint8_t*)0x60000000084b = 0x0;
    *(uint8_t*)0x60000000084a = 0x0;
    *(uint8_t*)0x600000000849 = 0x0;
    *(uint8_t*)0x600000000848 = 0x0;
    *(uint8_t*)0x600000000847 = 0x0;
    *(uint8_t*)0x600000000846 = 0x0;
    *(uint8_t*)0x600000000845 = 0x0;
    *(uint8_t*)0x600000000844 = 0x0;
    *(uint8_t*)0x600000000843 = 0x0;
    *(uint8_t*)0x600000000842 = 0x0;
    *(uint8_t*)0x600000000841 = 0x0;
    *(uint128_t*)0x600000000840 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990dfd0;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x60000000085f = 0x0;
    *(uint8_t*)0x60000000085e = 0x0;
    *(uint8_t*)0x60000000085d = 0x0;
    *(uint8_t*)0x60000000085c = 0x0;
    *(uint8_t*)0x60000000085b = 0x0;
    *(uint8_t*)0x60000000085a = 0x0;
    *(uint8_t*)0x600000000859 = 0x0;
    *(uint8_t*)0x600000000858 = 0x0;
    *(uint8_t*)0x600000000857 = 0x0;
    *(uint8_t*)0x600000000856 = 0x0;
    *(uint8_t*)0x600000000855 = 0x0;
    *(uint8_t*)0x600000000854 = 0x0;
    *(uint8_t*)0x600000000853 = 0x0;
    *(uint8_t*)0x600000000852 = 0x0;
    *(uint8_t*)0x600000000851 = 0x0;
    *(uint128_t*)0x600000000850 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x60000000086f = 0x0;
    *(uint8_t*)0x60000000086e = 0x0;
    *(uint8_t*)0x60000000086d = 0x0;
    *(uint8_t*)0x60000000086c = 0x0;
    *(uint8_t*)0x60000000086b = 0x0;
    *(uint8_t*)0x60000000086a = 0x0;
    *(uint8_t*)0x600000000869 = 0x0;
    *(uint8_t*)0x600000000868 = 0x0;
    *(uint8_t*)0x600000000867 = 0x0;
    *(uint8_t*)0x600000000866 = 0x0;
    *(uint8_t*)0x600000000865 = 0x0;
    *(uint8_t*)0x600000000864 = 0x0;
    *(uint8_t*)0x600000000863 = 0x0;
    *(uint8_t*)0x600000000862 = 0x0;
    *(uint8_t*)0x600000000861 = 0x0;
    *(uint128_t*)0x600000000860 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x60000000087f = 0x0;
    *(uint8_t*)0x60000000087e = 0x0;
    *(uint8_t*)0x60000000087d = 0x0;
    *(uint8_t*)0x60000000087c = 0x0;
    *(uint8_t*)0x60000000087b = 0x0;
    *(uint8_t*)0x60000000087a = 0x0;
    *(uint8_t*)0x600000000879 = 0x0;
    *(uint8_t*)0x600000000878 = 0x0;
    *(uint8_t*)0x600000000877 = 0x0;
    *(uint8_t*)0x600000000876 = 0x0;
    *(uint8_t*)0x600000000875 = 0x0;
    *(uint8_t*)0x600000000874 = 0x0;
    *(uint8_t*)0x600000000873 = 0x0;
    *(uint8_t*)0x600000000872 = 0x0;
    *(uint8_t*)0x600000000871 = 0x0;
    *(uint128_t*)0x600000000870 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000088f = 0x0;
    *(uint8_t*)0x60000000088e = 0x0;
    *(uint8_t*)0x60000000088d = 0x0;
    *(uint8_t*)0x60000000088c = 0x0;
    *(uint8_t*)0x60000000088b = 0x0;
    *(uint8_t*)0x60000000088a = 0x0;
    *(uint8_t*)0x600000000889 = 0x0;
    *(uint8_t*)0x600000000888 = 0x0;
    *(uint8_t*)0x600000000887 = 0x0;
    *(uint8_t*)0x600000000886 = 0x0;
    *(uint8_t*)0x600000000885 = 0x0;
    *(uint8_t*)0x600000000884 = 0x0;
    *(uint8_t*)0x600000000883 = 0x0;
    *(uint8_t*)0x600000000882 = 0x0;
    *(uint8_t*)0x600000000881 = 0x0;
    *(uint128_t*)0x600000000880 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000089f = 0x0;
    *(uint8_t*)0x60000000089e = 0x0;
    *(uint8_t*)0x60000000089d = 0x0;
    *(uint8_t*)0x60000000089c = 0x0;
    *(uint8_t*)0x60000000089b = 0x0;
    *(uint8_t*)0x60000000089a = 0x0;
    *(uint8_t*)0x600000000899 = 0x0;
    *(uint8_t*)0x600000000898 = 0x0;
    *(uint8_t*)0x600000000897 = 0x0;
    *(uint8_t*)0x600000000896 = 0x0;
    *(uint8_t*)0x600000000895 = 0x0;
    *(uint8_t*)0x600000000894 = 0x0;
    *(uint8_t*)0x600000000893 = 0x0;
    *(uint8_t*)0x600000000892 = 0x0;
    *(uint8_t*)0x600000000891 = 0x0;
    *(uint128_t*)0x600000000890 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x6000000008af = 0x0;
    *(uint8_t*)0x6000000008ae = 0x0;
    *(uint8_t*)0x6000000008ad = 0x0;
    *(uint8_t*)0x6000000008ac = 0x0;
    *(uint8_t*)0x6000000008ab = 0x0;
    *(uint8_t*)0x6000000008aa = 0x0;
    *(uint8_t*)0x6000000008a9 = 0x0;
    *(uint8_t*)0x6000000008a8 = 0x0;
    *(uint8_t*)0x6000000008a7 = 0x0;
    *(uint8_t*)0x6000000008a6 = 0x0;
    *(uint8_t*)0x6000000008a5 = 0x0;
    *(uint8_t*)0x6000000008a4 = 0x0;
    *(uint8_t*)0x6000000008a3 = 0x0;
    *(uint8_t*)0x6000000008a2 = 0x0;
    *(uint8_t*)0x6000000008a1 = 0x0;
    *(uint128_t*)0x6000000008a0 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x6000000008bf = 0x0;
    *(uint8_t*)0x6000000008be = 0x0;
    *(uint8_t*)0x6000000008bd = 0x0;
    *(uint8_t*)0x6000000008bc = 0x0;
    *(uint8_t*)0x6000000008bb = 0x0;
    *(uint8_t*)0x6000000008ba = 0x0;
    *(uint8_t*)0x6000000008b9 = 0x0;
    *(uint8_t*)0x6000000008b8 = 0x0;
    *(uint8_t*)0x6000000008b7 = 0x0;
    *(uint8_t*)0x6000000008b6 = 0x0;
    *(uint8_t*)0x6000000008b5 = 0x0;
    *(uint8_t*)0x6000000008b4 = 0x0;
    *(uint8_t*)0x6000000008b3 = 0x0;
    *(uint8_t*)0x6000000008b2 = 0x0;
    *(uint8_t*)0x6000000008b1 = 0x0;
    *(uint128_t*)0x6000000008b0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x6000000008cf = 0x0;
    *(uint8_t*)0x6000000008ce = 0x0;
    *(uint8_t*)0x6000000008cd = 0x0;
    *(uint8_t*)0x6000000008cc = 0x0;
    *(uint8_t*)0x6000000008cb = 0x0;
    *(uint8_t*)0x6000000008ca = 0x0;
    *(uint8_t*)0x6000000008c9 = 0x0;
    *(uint8_t*)0x6000000008c8 = 0x0;
    *(uint8_t*)0x6000000008c7 = 0x0;
    *(uint8_t*)0x6000000008c6 = 0x0;
    *(uint8_t*)0x6000000008c5 = 0x0;
    *(uint8_t*)0x6000000008c4 = 0x0;
    *(uint8_t*)0x6000000008c3 = 0x0;
    *(uint8_t*)0x6000000008c2 = 0x0;
    *(uint8_t*)0x6000000008c1 = 0x0;
    *(uint128_t*)0x6000000008c0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990df50;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x6000000008df = 0x0;
    *(uint8_t*)0x6000000008de = 0x0;
    *(uint8_t*)0x6000000008dd = 0x0;
    *(uint8_t*)0x6000000008dc = 0x0;
    *(uint8_t*)0x6000000008db = 0x0;
    *(uint8_t*)0x6000000008da = 0x0;
    *(uint8_t*)0x6000000008d9 = 0x0;
    *(uint8_t*)0x6000000008d8 = 0x0;
    *(uint8_t*)0x6000000008d7 = 0x0;
    *(uint8_t*)0x6000000008d6 = 0x0;
    *(uint8_t*)0x6000000008d5 = 0x0;
    *(uint8_t*)0x6000000008d4 = 0x0;
    *(uint8_t*)0x6000000008d3 = 0x0;
    *(uint8_t*)0x6000000008d2 = 0x0;
    *(uint8_t*)0x6000000008d1 = 0x0;
    *(uint128_t*)0x6000000008d0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x6000000008ef = 0x0;
    *(uint8_t*)0x6000000008ee = 0x0;
    *(uint8_t*)0x6000000008ed = 0x0;
    *(uint8_t*)0x6000000008ec = 0x0;
    *(uint8_t*)0x6000000008eb = 0x0;
    *(uint8_t*)0x6000000008ea = 0x0;
    *(uint8_t*)0x6000000008e9 = 0x0;
    *(uint8_t*)0x6000000008e8 = 0x0;
    *(uint8_t*)0x6000000008e7 = 0x0;
    *(uint8_t*)0x6000000008e6 = 0x0;
    *(uint8_t*)0x6000000008e5 = 0x0;
    *(uint8_t*)0x6000000008e4 = 0x0;
    *(uint8_t*)0x6000000008e3 = 0x0;
    *(uint8_t*)0x6000000008e2 = 0x0;
    *(uint8_t*)0x6000000008e1 = 0x0;
    *(uint128_t*)0x6000000008e0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x6000000008ff = 0x0;
    *(uint8_t*)0x6000000008fe = 0x0;
    *(uint8_t*)0x6000000008fd = 0x0;
    *(uint8_t*)0x6000000008fc = 0x0;
    *(uint8_t*)0x6000000008fb = 0x0;
    *(uint8_t*)0x6000000008fa = 0x0;
    *(uint8_t*)0x6000000008f9 = 0x0;
    *(uint8_t*)0x6000000008f8 = 0x0;
    *(uint8_t*)0x6000000008f7 = 0x0;
    *(uint8_t*)0x6000000008f6 = 0x0;
    *(uint8_t*)0x6000000008f5 = 0x0;
    *(uint8_t*)0x6000000008f4 = 0x0;
    *(uint8_t*)0x6000000008f3 = 0x0;
    *(uint8_t*)0x6000000008f2 = 0x0;
    *(uint8_t*)0x6000000008f1 = 0x0;
    *(uint128_t*)0x6000000008f0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000090f = 0x0;
    *(uint8_t*)0x60000000090e = 0x0;
    *(uint8_t*)0x60000000090d = 0x0;
    *(uint8_t*)0x60000000090c = 0x0;
    *(uint8_t*)0x60000000090b = 0x0;
    *(uint8_t*)0x60000000090a = 0x0;
    *(uint8_t*)0x600000000909 = 0x0;
    *(uint8_t*)0x600000000908 = 0x0;
    *(uint8_t*)0x600000000907 = 0x0;
    *(uint8_t*)0x600000000906 = 0x0;
    *(uint8_t*)0x600000000905 = 0x0;
    *(uint8_t*)0x600000000904 = 0x0;
    *(uint8_t*)0x600000000903 = 0x0;
    *(uint8_t*)0x600000000902 = 0x0;
    *(uint8_t*)0x600000000901 = 0x0;
    *(uint128_t*)0x600000000900 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000091f = 0x0;
    *(uint8_t*)0x60000000091e = 0x0;
    *(uint8_t*)0x60000000091d = 0x0;
    *(uint8_t*)0x60000000091c = 0x0;
    *(uint8_t*)0x60000000091b = 0x0;
    *(uint8_t*)0x60000000091a = 0x0;
    *(uint8_t*)0x600000000919 = 0x0;
    *(uint8_t*)0x600000000918 = 0x0;
    *(uint8_t*)0x600000000917 = 0x0;
    *(uint8_t*)0x600000000916 = 0x0;
    *(uint8_t*)0x600000000915 = 0x0;
    *(uint8_t*)0x600000000914 = 0x0;
    *(uint8_t*)0x600000000913 = 0x0;
    *(uint8_t*)0x600000000912 = 0x0;
    *(uint8_t*)0x600000000911 = 0x0;
    *(uint128_t*)0x600000000910 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000092f = 0x0;
    *(uint8_t*)0x60000000092e = 0x0;
    *(uint8_t*)0x60000000092d = 0x0;
    *(uint8_t*)0x60000000092c = 0x0;
    *(uint8_t*)0x60000000092b = 0x0;
    *(uint8_t*)0x60000000092a = 0x0;
    *(uint8_t*)0x600000000929 = 0x0;
    *(uint8_t*)0x600000000928 = 0x0;
    *(uint8_t*)0x600000000927 = 0x0;
    *(uint8_t*)0x600000000926 = 0x0;
    *(uint8_t*)0x600000000925 = 0x0;
    *(uint8_t*)0x600000000924 = 0x0;
    *(uint8_t*)0x600000000923 = 0x0;
    *(uint8_t*)0x600000000922 = 0x0;
    *(uint8_t*)0x600000000921 = 0x0;
    *(uint128_t*)0x600000000920 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000093f = 0x0;
    *(uint8_t*)0x60000000093e = 0x0;
    *(uint8_t*)0x60000000093d = 0x0;
    *(uint8_t*)0x60000000093c = 0x0;
    *(uint8_t*)0x60000000093b = 0x0;
    *(uint8_t*)0x60000000093a = 0x0;
    *(uint8_t*)0x600000000939 = 0x0;
    *(uint8_t*)0x600000000938 = 0x0;
    *(uint8_t*)0x600000000937 = 0x0;
    *(uint8_t*)0x600000000936 = 0x0;
    *(uint8_t*)0x600000000935 = 0x0;
    *(uint8_t*)0x600000000934 = 0x0;
    *(uint8_t*)0x600000000933 = 0x0;
    *(uint8_t*)0x600000000932 = 0x0;
    *(uint8_t*)0x600000000931 = 0x0;
    *(uint128_t*)0x600000000930 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x60000000094f = 0x0;
    *(uint8_t*)0x60000000094e = 0x0;
    *(uint8_t*)0x60000000094d = 0x0;
    *(uint8_t*)0x60000000094c = 0x0;
    *(uint8_t*)0x60000000094b = 0x0;
    *(uint8_t*)0x60000000094a = 0x0;
    *(uint8_t*)0x600000000949 = 0x0;
    *(uint8_t*)0x600000000948 = 0x0;
    *(uint8_t*)0x600000000947 = 0x0;
    *(uint8_t*)0x600000000946 = 0x0;
    *(uint8_t*)0x600000000945 = 0x0;
    *(uint8_t*)0x600000000944 = 0x0;
    *(uint8_t*)0x600000000943 = 0x0;
    *(uint8_t*)0x600000000942 = 0x0;
    *(uint8_t*)0x600000000941 = 0x0;
    *(uint128_t*)0x600000000940 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990ded0;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x60000000095f = 0x0;
    *(uint8_t*)0x60000000095e = 0x0;
    *(uint8_t*)0x60000000095d = 0x0;
    *(uint8_t*)0x60000000095c = 0x0;
    *(uint8_t*)0x60000000095b = 0x0;
    *(uint8_t*)0x60000000095a = 0x0;
    *(uint8_t*)0x600000000959 = 0x0;
    *(uint8_t*)0x600000000958 = 0x0;
    *(uint8_t*)0x600000000957 = 0x0;
    *(uint8_t*)0x600000000956 = 0x0;
    *(uint8_t*)0x600000000955 = 0x0;
    *(uint8_t*)0x600000000954 = 0x0;
    *(uint8_t*)0x600000000953 = 0x0;
    *(uint8_t*)0x600000000952 = 0x0;
    *(uint8_t*)0x600000000951 = 0x0;
    *(uint128_t*)0x600000000950 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x60000000096f = 0x0;
    *(uint8_t*)0x60000000096e = 0x0;
    *(uint8_t*)0x60000000096d = 0x0;
    *(uint8_t*)0x60000000096c = 0x0;
    *(uint8_t*)0x60000000096b = 0x0;
    *(uint8_t*)0x60000000096a = 0x0;
    *(uint8_t*)0x600000000969 = 0x0;
    *(uint8_t*)0x600000000968 = 0x0;
    *(uint8_t*)0x600000000967 = 0x0;
    *(uint8_t*)0x600000000966 = 0x0;
    *(uint8_t*)0x600000000965 = 0x0;
    *(uint8_t*)0x600000000964 = 0x0;
    *(uint8_t*)0x600000000963 = 0x0;
    *(uint8_t*)0x600000000962 = 0x0;
    *(uint8_t*)0x600000000961 = 0x0;
    *(uint128_t*)0x600000000960 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x60000000097f = 0x0;
    *(uint8_t*)0x60000000097e = 0x0;
    *(uint8_t*)0x60000000097d = 0x0;
    *(uint8_t*)0x60000000097c = 0x0;
    *(uint8_t*)0x60000000097b = 0x0;
    *(uint8_t*)0x60000000097a = 0x0;
    *(uint8_t*)0x600000000979 = 0x0;
    *(uint8_t*)0x600000000978 = 0x0;
    *(uint8_t*)0x600000000977 = 0x0;
    *(uint8_t*)0x600000000976 = 0x0;
    *(uint8_t*)0x600000000975 = 0x0;
    *(uint8_t*)0x600000000974 = 0x0;
    *(uint8_t*)0x600000000973 = 0x0;
    *(uint8_t*)0x600000000972 = 0x0;
    *(uint8_t*)0x600000000971 = 0x0;
    *(uint128_t*)0x600000000970 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000098f = 0x0;
    *(uint8_t*)0x60000000098e = 0x0;
    *(uint8_t*)0x60000000098d = 0x0;
    *(uint8_t*)0x60000000098c = 0x0;
    *(uint8_t*)0x60000000098b = 0x0;
    *(uint8_t*)0x60000000098a = 0x0;
    *(uint8_t*)0x600000000989 = 0x0;
    *(uint8_t*)0x600000000988 = 0x0;
    *(uint8_t*)0x600000000987 = 0x0;
    *(uint8_t*)0x600000000986 = 0x0;
    *(uint8_t*)0x600000000985 = 0x0;
    *(uint8_t*)0x600000000984 = 0x0;
    *(uint8_t*)0x600000000983 = 0x0;
    *(uint8_t*)0x600000000982 = 0x0;
    *(uint8_t*)0x600000000981 = 0x0;
    *(uint128_t*)0x600000000980 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000099f = 0x0;
    *(uint8_t*)0x60000000099e = 0x0;
    *(uint8_t*)0x60000000099d = 0x0;
    *(uint8_t*)0x60000000099c = 0x0;
    *(uint8_t*)0x60000000099b = 0x0;
    *(uint8_t*)0x60000000099a = 0x0;
    *(uint8_t*)0x600000000999 = 0x0;
    *(uint8_t*)0x600000000998 = 0x0;
    *(uint8_t*)0x600000000997 = 0x0;
    *(uint8_t*)0x600000000996 = 0x0;
    *(uint8_t*)0x600000000995 = 0x0;
    *(uint8_t*)0x600000000994 = 0x0;
    *(uint8_t*)0x600000000993 = 0x0;
    *(uint8_t*)0x600000000992 = 0x0;
    *(uint8_t*)0x600000000991 = 0x0;
    *(uint128_t*)0x600000000990 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x6000000009af = 0x0;
    *(uint8_t*)0x6000000009ae = 0x0;
    *(uint8_t*)0x6000000009ad = 0x0;
    *(uint8_t*)0x6000000009ac = 0x0;
    *(uint8_t*)0x6000000009ab = 0x0;
    *(uint8_t*)0x6000000009aa = 0x0;
    *(uint8_t*)0x6000000009a9 = 0x0;
    *(uint8_t*)0x6000000009a8 = 0x0;
    *(uint8_t*)0x6000000009a7 = 0x0;
    *(uint8_t*)0x6000000009a6 = 0x0;
    *(uint8_t*)0x6000000009a5 = 0x0;
    *(uint8_t*)0x6000000009a4 = 0x0;
    *(uint8_t*)0x6000000009a3 = 0x0;
    *(uint8_t*)0x6000000009a2 = 0x0;
    *(uint8_t*)0x6000000009a1 = 0x0;
    *(uint128_t*)0x6000000009a0 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x6000000009bf = 0x0;
    *(uint8_t*)0x6000000009be = 0x0;
    *(uint8_t*)0x6000000009bd = 0x0;
    *(uint8_t*)0x6000000009bc = 0x0;
    *(uint8_t*)0x6000000009bb = 0x0;
    *(uint8_t*)0x6000000009ba = 0x0;
    *(uint8_t*)0x6000000009b9 = 0x0;
    *(uint8_t*)0x6000000009b8 = 0x0;
    *(uint8_t*)0x6000000009b7 = 0x0;
    *(uint8_t*)0x6000000009b6 = 0x0;
    *(uint8_t*)0x6000000009b5 = 0x0;
    *(uint8_t*)0x6000000009b4 = 0x0;
    *(uint8_t*)0x6000000009b3 = 0x0;
    *(uint8_t*)0x6000000009b2 = 0x0;
    *(uint8_t*)0x6000000009b1 = 0x0;
    *(uint128_t*)0x6000000009b0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x6000000009cf = 0x0;
    *(uint8_t*)0x6000000009ce = 0x0;
    *(uint8_t*)0x6000000009cd = 0x0;
    *(uint8_t*)0x6000000009cc = 0x0;
    *(uint8_t*)0x6000000009cb = 0x0;
    *(uint8_t*)0x6000000009ca = 0x0;
    *(uint8_t*)0x6000000009c9 = 0x0;
    *(uint8_t*)0x6000000009c8 = 0x0;
    *(uint8_t*)0x6000000009c7 = 0x0;
    *(uint8_t*)0x6000000009c6 = 0x0;
    *(uint8_t*)0x6000000009c5 = 0x0;
    *(uint8_t*)0x6000000009c4 = 0x0;
    *(uint8_t*)0x6000000009c3 = 0x0;
    *(uint8_t*)0x6000000009c2 = 0x0;
    *(uint8_t*)0x6000000009c1 = 0x0;
    *(uint128_t*)0x6000000009c0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990de50;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x6000000009df = 0x0;
    *(uint8_t*)0x6000000009de = 0x0;
    *(uint8_t*)0x6000000009dd = 0x0;
    *(uint8_t*)0x6000000009dc = 0x0;
    *(uint8_t*)0x6000000009db = 0x0;
    *(uint8_t*)0x6000000009da = 0x0;
    *(uint8_t*)0x6000000009d9 = 0x0;
    *(uint8_t*)0x6000000009d8 = 0x0;
    *(uint8_t*)0x6000000009d7 = 0x0;
    *(uint8_t*)0x6000000009d6 = 0x0;
    *(uint8_t*)0x6000000009d5 = 0x0;
    *(uint8_t*)0x6000000009d4 = 0x0;
    *(uint8_t*)0x6000000009d3 = 0x0;
    *(uint8_t*)0x6000000009d2 = 0x0;
    *(uint8_t*)0x6000000009d1 = 0x0;
    *(uint128_t*)0x6000000009d0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x6000000009ef = 0x0;
    *(uint8_t*)0x6000000009ee = 0x0;
    *(uint8_t*)0x6000000009ed = 0x0;
    *(uint8_t*)0x6000000009ec = 0x0;
    *(uint8_t*)0x6000000009eb = 0x0;
    *(uint8_t*)0x6000000009ea = 0x0;
    *(uint8_t*)0x6000000009e9 = 0x0;
    *(uint8_t*)0x6000000009e8 = 0x0;
    *(uint8_t*)0x6000000009e7 = 0x0;
    *(uint8_t*)0x6000000009e6 = 0x0;
    *(uint8_t*)0x6000000009e5 = 0x0;
    *(uint8_t*)0x6000000009e4 = 0x0;
    *(uint8_t*)0x6000000009e3 = 0x0;
    *(uint8_t*)0x6000000009e2 = 0x0;
    *(uint8_t*)0x6000000009e1 = 0x0;
    *(uint128_t*)0x6000000009e0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x6000000009ff = 0x0;
    *(uint8_t*)0x6000000009fe = 0x0;
    *(uint8_t*)0x6000000009fd = 0x0;
    *(uint8_t*)0x6000000009fc = 0x0;
    *(uint8_t*)0x6000000009fb = 0x0;
    *(uint8_t*)0x6000000009fa = 0x0;
    *(uint8_t*)0x6000000009f9 = 0x0;
    *(uint8_t*)0x6000000009f8 = 0x0;
    *(uint8_t*)0x6000000009f7 = 0x0;
    *(uint8_t*)0x6000000009f6 = 0x0;
    *(uint8_t*)0x6000000009f5 = 0x0;
    *(uint8_t*)0x6000000009f4 = 0x0;
    *(uint8_t*)0x6000000009f3 = 0x0;
    *(uint8_t*)0x6000000009f2 = 0x0;
    *(uint8_t*)0x6000000009f1 = 0x0;
    *(uint128_t*)0x6000000009f0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000000a0f = 0x0;
    *(uint8_t*)0x600000000a0e = 0x0;
    *(uint8_t*)0x600000000a0d = 0x0;
    *(uint8_t*)0x600000000a0c = 0x0;
    *(uint8_t*)0x600000000a0b = 0x0;
    *(uint8_t*)0x600000000a0a = 0x0;
    *(uint8_t*)0x600000000a09 = 0x0;
    *(uint8_t*)0x600000000a08 = 0x0;
    *(uint8_t*)0x600000000a07 = 0x0;
    *(uint8_t*)0x600000000a06 = 0x0;
    *(uint8_t*)0x600000000a05 = 0x0;
    *(uint8_t*)0x600000000a04 = 0x0;
    *(uint8_t*)0x600000000a03 = 0x0;
    *(uint8_t*)0x600000000a02 = 0x0;
    *(uint8_t*)0x600000000a01 = 0x0;
    *(uint128_t*)0x600000000a00 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000000a1f = 0x0;
    *(uint8_t*)0x600000000a1e = 0x0;
    *(uint8_t*)0x600000000a1d = 0x0;
    *(uint8_t*)0x600000000a1c = 0x0;
    *(uint8_t*)0x600000000a1b = 0x0;
    *(uint8_t*)0x600000000a1a = 0x0;
    *(uint8_t*)0x600000000a19 = 0x0;
    *(uint8_t*)0x600000000a18 = 0x0;
    *(uint8_t*)0x600000000a17 = 0x0;
    *(uint8_t*)0x600000000a16 = 0x0;
    *(uint8_t*)0x600000000a15 = 0x0;
    *(uint8_t*)0x600000000a14 = 0x0;
    *(uint8_t*)0x600000000a13 = 0x0;
    *(uint8_t*)0x600000000a12 = 0x0;
    *(uint8_t*)0x600000000a11 = 0x0;
    *(uint128_t*)0x600000000a10 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000000a2f = 0x0;
    *(uint8_t*)0x600000000a2e = 0x0;
    *(uint8_t*)0x600000000a2d = 0x0;
    *(uint8_t*)0x600000000a2c = 0x0;
    *(uint8_t*)0x600000000a2b = 0x0;
    *(uint8_t*)0x600000000a2a = 0x0;
    *(uint8_t*)0x600000000a29 = 0x0;
    *(uint8_t*)0x600000000a28 = 0x0;
    *(uint8_t*)0x600000000a27 = 0x0;
    *(uint8_t*)0x600000000a26 = 0x0;
    *(uint8_t*)0x600000000a25 = 0x0;
    *(uint8_t*)0x600000000a24 = 0x0;
    *(uint8_t*)0x600000000a23 = 0x0;
    *(uint8_t*)0x600000000a22 = 0x0;
    *(uint8_t*)0x600000000a21 = 0x0;
    *(uint128_t*)0x600000000a20 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000000a3f = 0x0;
    *(uint8_t*)0x600000000a3e = 0x0;
    *(uint8_t*)0x600000000a3d = 0x0;
    *(uint8_t*)0x600000000a3c = 0x0;
    *(uint8_t*)0x600000000a3b = 0x0;
    *(uint8_t*)0x600000000a3a = 0x0;
    *(uint8_t*)0x600000000a39 = 0x0;
    *(uint8_t*)0x600000000a38 = 0x0;
    *(uint8_t*)0x600000000a37 = 0x0;
    *(uint8_t*)0x600000000a36 = 0x0;
    *(uint8_t*)0x600000000a35 = 0x0;
    *(uint8_t*)0x600000000a34 = 0x0;
    *(uint8_t*)0x600000000a33 = 0x0;
    *(uint8_t*)0x600000000a32 = 0x0;
    *(uint8_t*)0x600000000a31 = 0x0;
    *(uint128_t*)0x600000000a30 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000000a4f = 0x0;
    *(uint8_t*)0x600000000a4e = 0x0;
    *(uint8_t*)0x600000000a4d = 0x0;
    *(uint8_t*)0x600000000a4c = 0x0;
    *(uint8_t*)0x600000000a4b = 0x0;
    *(uint8_t*)0x600000000a4a = 0x0;
    *(uint8_t*)0x600000000a49 = 0x0;
    *(uint8_t*)0x600000000a48 = 0x0;
    *(uint8_t*)0x600000000a47 = 0x0;
    *(uint8_t*)0x600000000a46 = 0x0;
    *(uint8_t*)0x600000000a45 = 0x0;
    *(uint8_t*)0x600000000a44 = 0x0;
    *(uint8_t*)0x600000000a43 = 0x0;
    *(uint8_t*)0x600000000a42 = 0x0;
    *(uint8_t*)0x600000000a41 = 0x0;
    *(uint128_t*)0x600000000a40 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990ddd0;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000000a5f = 0x0;
    *(uint8_t*)0x600000000a5e = 0x0;
    *(uint8_t*)0x600000000a5d = 0x0;
    *(uint8_t*)0x600000000a5c = 0x0;
    *(uint8_t*)0x600000000a5b = 0x0;
    *(uint8_t*)0x600000000a5a = 0x0;
    *(uint8_t*)0x600000000a59 = 0x0;
    *(uint8_t*)0x600000000a58 = 0x0;
    *(uint8_t*)0x600000000a57 = 0x0;
    *(uint8_t*)0x600000000a56 = 0x0;
    *(uint8_t*)0x600000000a55 = 0x0;
    *(uint8_t*)0x600000000a54 = 0x0;
    *(uint8_t*)0x600000000a53 = 0x0;
    *(uint8_t*)0x600000000a52 = 0x0;
    *(uint8_t*)0x600000000a51 = 0x0;
    *(uint128_t*)0x600000000a50 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000000a6f = 0x0;
    *(uint8_t*)0x600000000a6e = 0x0;
    *(uint8_t*)0x600000000a6d = 0x0;
    *(uint8_t*)0x600000000a6c = 0x0;
    *(uint8_t*)0x600000000a6b = 0x0;
    *(uint8_t*)0x600000000a6a = 0x0;
    *(uint8_t*)0x600000000a69 = 0x0;
    *(uint8_t*)0x600000000a68 = 0x0;
    *(uint8_t*)0x600000000a67 = 0x0;
    *(uint8_t*)0x600000000a66 = 0x0;
    *(uint8_t*)0x600000000a65 = 0x0;
    *(uint8_t*)0x600000000a64 = 0x0;
    *(uint8_t*)0x600000000a63 = 0x0;
    *(uint8_t*)0x600000000a62 = 0x0;
    *(uint8_t*)0x600000000a61 = 0x0;
    *(uint128_t*)0x600000000a60 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000000a7f = 0x0;
    *(uint8_t*)0x600000000a7e = 0x0;
    *(uint8_t*)0x600000000a7d = 0x0;
    *(uint8_t*)0x600000000a7c = 0x0;
    *(uint8_t*)0x600000000a7b = 0x0;
    *(uint8_t*)0x600000000a7a = 0x0;
    *(uint8_t*)0x600000000a79 = 0x0;
    *(uint8_t*)0x600000000a78 = 0x0;
    *(uint8_t*)0x600000000a77 = 0x0;
    *(uint8_t*)0x600000000a76 = 0x0;
    *(uint8_t*)0x600000000a75 = 0x0;
    *(uint8_t*)0x600000000a74 = 0x0;
    *(uint8_t*)0x600000000a73 = 0x0;
    *(uint8_t*)0x600000000a72 = 0x0;
    *(uint8_t*)0x600000000a71 = 0x0;
    *(uint128_t*)0x600000000a70 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000000a8f = 0x0;
    *(uint8_t*)0x600000000a8e = 0x0;
    *(uint8_t*)0x600000000a8d = 0x0;
    *(uint8_t*)0x600000000a8c = 0x0;
    *(uint8_t*)0x600000000a8b = 0x0;
    *(uint8_t*)0x600000000a8a = 0x0;
    *(uint8_t*)0x600000000a89 = 0x0;
    *(uint8_t*)0x600000000a88 = 0x0;
    *(uint8_t*)0x600000000a87 = 0x0;
    *(uint8_t*)0x600000000a86 = 0x0;
    *(uint8_t*)0x600000000a85 = 0x0;
    *(uint8_t*)0x600000000a84 = 0x0;
    *(uint8_t*)0x600000000a83 = 0x0;
    *(uint8_t*)0x600000000a82 = 0x0;
    *(uint8_t*)0x600000000a81 = 0x0;
    *(uint128_t*)0x600000000a80 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000000a9f = 0x0;
    *(uint8_t*)0x600000000a9e = 0x0;
    *(uint8_t*)0x600000000a9d = 0x0;
    *(uint8_t*)0x600000000a9c = 0x0;
    *(uint8_t*)0x600000000a9b = 0x0;
    *(uint8_t*)0x600000000a9a = 0x0;
    *(uint8_t*)0x600000000a99 = 0x0;
    *(uint8_t*)0x600000000a98 = 0x0;
    *(uint8_t*)0x600000000a97 = 0x0;
    *(uint8_t*)0x600000000a96 = 0x0;
    *(uint8_t*)0x600000000a95 = 0x0;
    *(uint8_t*)0x600000000a94 = 0x0;
    *(uint8_t*)0x600000000a93 = 0x0;
    *(uint8_t*)0x600000000a92 = 0x0;
    *(uint8_t*)0x600000000a91 = 0x0;
    *(uint128_t*)0x600000000a90 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000000aaf = 0x0;
    *(uint8_t*)0x600000000aae = 0x0;
    *(uint8_t*)0x600000000aad = 0x0;
    *(uint8_t*)0x600000000aac = 0x0;
    *(uint8_t*)0x600000000aab = 0x0;
    *(uint8_t*)0x600000000aaa = 0x0;
    *(uint8_t*)0x600000000aa9 = 0x0;
    *(uint8_t*)0x600000000aa8 = 0x0;
    *(uint8_t*)0x600000000aa7 = 0x0;
    *(uint8_t*)0x600000000aa6 = 0x0;
    *(uint8_t*)0x600000000aa5 = 0x0;
    *(uint8_t*)0x600000000aa4 = 0x0;
    *(uint8_t*)0x600000000aa3 = 0x0;
    *(uint8_t*)0x600000000aa2 = 0x0;
    *(uint8_t*)0x600000000aa1 = 0x0;
    *(uint128_t*)0x600000000aa0 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000000abf = 0x0;
    *(uint8_t*)0x600000000abe = 0x0;
    *(uint8_t*)0x600000000abd = 0x0;
    *(uint8_t*)0x600000000abc = 0x0;
    *(uint8_t*)0x600000000abb = 0x0;
    *(uint8_t*)0x600000000aba = 0x0;
    *(uint8_t*)0x600000000ab9 = 0x0;
    *(uint8_t*)0x600000000ab8 = 0x0;
    *(uint8_t*)0x600000000ab7 = 0x0;
    *(uint8_t*)0x600000000ab6 = 0x0;
    *(uint8_t*)0x600000000ab5 = 0x0;
    *(uint8_t*)0x600000000ab4 = 0x0;
    *(uint8_t*)0x600000000ab3 = 0x0;
    *(uint8_t*)0x600000000ab2 = 0x0;
    *(uint8_t*)0x600000000ab1 = 0x0;
    *(uint128_t*)0x600000000ab0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000000acf = 0x0;
    *(uint8_t*)0x600000000ace = 0x0;
    *(uint8_t*)0x600000000acd = 0x0;
    *(uint8_t*)0x600000000acc = 0x0;
    *(uint8_t*)0x600000000acb = 0x0;
    *(uint8_t*)0x600000000aca = 0x0;
    *(uint8_t*)0x600000000ac9 = 0x0;
    *(uint8_t*)0x600000000ac8 = 0x0;
    *(uint8_t*)0x600000000ac7 = 0x0;
    *(uint8_t*)0x600000000ac6 = 0x0;
    *(uint8_t*)0x600000000ac5 = 0x0;
    *(uint8_t*)0x600000000ac4 = 0x0;
    *(uint8_t*)0x600000000ac3 = 0x0;
    *(uint8_t*)0x600000000ac2 = 0x0;
    *(uint8_t*)0x600000000ac1 = 0x0;
    *(uint128_t*)0x600000000ac0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990dd50;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000000adf = 0x0;
    *(uint8_t*)0x600000000ade = 0x0;
    *(uint8_t*)0x600000000add = 0x0;
    *(uint8_t*)0x600000000adc = 0x0;
    *(uint8_t*)0x600000000adb = 0x0;
    *(uint8_t*)0x600000000ada = 0x0;
    *(uint8_t*)0x600000000ad9 = 0x0;
    *(uint8_t*)0x600000000ad8 = 0x0;
    *(uint8_t*)0x600000000ad7 = 0x0;
    *(uint8_t*)0x600000000ad6 = 0x0;
    *(uint8_t*)0x600000000ad5 = 0x0;
    *(uint8_t*)0x600000000ad4 = 0x0;
    *(uint8_t*)0x600000000ad3 = 0x0;
    *(uint8_t*)0x600000000ad2 = 0x0;
    *(uint8_t*)0x600000000ad1 = 0x0;
    *(uint128_t*)0x600000000ad0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000000aef = 0x0;
    *(uint8_t*)0x600000000aee = 0x0;
    *(uint8_t*)0x600000000aed = 0x0;
    *(uint8_t*)0x600000000aec = 0x0;
    *(uint8_t*)0x600000000aeb = 0x0;
    *(uint8_t*)0x600000000aea = 0x0;
    *(uint8_t*)0x600000000ae9 = 0x0;
    *(uint8_t*)0x600000000ae8 = 0x0;
    *(uint8_t*)0x600000000ae7 = 0x0;
    *(uint8_t*)0x600000000ae6 = 0x0;
    *(uint8_t*)0x600000000ae5 = 0x0;
    *(uint8_t*)0x600000000ae4 = 0x0;
    *(uint8_t*)0x600000000ae3 = 0x0;
    *(uint8_t*)0x600000000ae2 = 0x0;
    *(uint8_t*)0x600000000ae1 = 0x0;
    *(uint128_t*)0x600000000ae0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000000aff = 0x0;
    *(uint8_t*)0x600000000afe = 0x0;
    *(uint8_t*)0x600000000afd = 0x0;
    *(uint8_t*)0x600000000afc = 0x0;
    *(uint8_t*)0x600000000afb = 0x0;
    *(uint8_t*)0x600000000afa = 0x0;
    *(uint8_t*)0x600000000af9 = 0x0;
    *(uint8_t*)0x600000000af8 = 0x0;
    *(uint8_t*)0x600000000af7 = 0x0;
    *(uint8_t*)0x600000000af6 = 0x0;
    *(uint8_t*)0x600000000af5 = 0x0;
    *(uint8_t*)0x600000000af4 = 0x0;
    *(uint8_t*)0x600000000af3 = 0x0;
    *(uint8_t*)0x600000000af2 = 0x0;
    *(uint8_t*)0x600000000af1 = 0x0;
    *(uint128_t*)0x600000000af0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000000b0f = 0x0;
    *(uint8_t*)0x600000000b0e = 0x0;
    *(uint8_t*)0x600000000b0d = 0x0;
    *(uint8_t*)0x600000000b0c = 0x0;
    *(uint8_t*)0x600000000b0b = 0x0;
    *(uint8_t*)0x600000000b0a = 0x0;
    *(uint8_t*)0x600000000b09 = 0x0;
    *(uint8_t*)0x600000000b08 = 0x0;
    *(uint8_t*)0x600000000b07 = 0x0;
    *(uint8_t*)0x600000000b06 = 0x0;
    *(uint8_t*)0x600000000b05 = 0x0;
    *(uint8_t*)0x600000000b04 = 0x0;
    *(uint8_t*)0x600000000b03 = 0x0;
    *(uint8_t*)0x600000000b02 = 0x0;
    *(uint8_t*)0x600000000b01 = 0x0;
    *(uint128_t*)0x600000000b00 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000000b1f = 0x0;
    *(uint8_t*)0x600000000b1e = 0x0;
    *(uint8_t*)0x600000000b1d = 0x0;
    *(uint8_t*)0x600000000b1c = 0x0;
    *(uint8_t*)0x600000000b1b = 0x0;
    *(uint8_t*)0x600000000b1a = 0x0;
    *(uint8_t*)0x600000000b19 = 0x0;
    *(uint8_t*)0x600000000b18 = 0x0;
    *(uint8_t*)0x600000000b17 = 0x0;
    *(uint8_t*)0x600000000b16 = 0x0;
    *(uint8_t*)0x600000000b15 = 0x0;
    *(uint8_t*)0x600000000b14 = 0x0;
    *(uint8_t*)0x600000000b13 = 0x0;
    *(uint8_t*)0x600000000b12 = 0x0;
    *(uint8_t*)0x600000000b11 = 0x0;
    *(uint128_t*)0x600000000b10 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000000b2f = 0x0;
    *(uint8_t*)0x600000000b2e = 0x0;
    *(uint8_t*)0x600000000b2d = 0x0;
    *(uint8_t*)0x600000000b2c = 0x0;
    *(uint8_t*)0x600000000b2b = 0x0;
    *(uint8_t*)0x600000000b2a = 0x0;
    *(uint8_t*)0x600000000b29 = 0x0;
    *(uint8_t*)0x600000000b28 = 0x0;
    *(uint8_t*)0x600000000b27 = 0x0;
    *(uint8_t*)0x600000000b26 = 0x0;
    *(uint8_t*)0x600000000b25 = 0x0;
    *(uint8_t*)0x600000000b24 = 0x0;
    *(uint8_t*)0x600000000b23 = 0x0;
    *(uint8_t*)0x600000000b22 = 0x0;
    *(uint8_t*)0x600000000b21 = 0x0;
    *(uint128_t*)0x600000000b20 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000000b3f = 0x0;
    *(uint8_t*)0x600000000b3e = 0x0;
    *(uint8_t*)0x600000000b3d = 0x0;
    *(uint8_t*)0x600000000b3c = 0x0;
    *(uint8_t*)0x600000000b3b = 0x0;
    *(uint8_t*)0x600000000b3a = 0x0;
    *(uint8_t*)0x600000000b39 = 0x0;
    *(uint8_t*)0x600000000b38 = 0x0;
    *(uint8_t*)0x600000000b37 = 0x0;
    *(uint8_t*)0x600000000b36 = 0x0;
    *(uint8_t*)0x600000000b35 = 0x0;
    *(uint8_t*)0x600000000b34 = 0x0;
    *(uint8_t*)0x600000000b33 = 0x0;
    *(uint8_t*)0x600000000b32 = 0x0;
    *(uint8_t*)0x600000000b31 = 0x0;
    *(uint128_t*)0x600000000b30 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000000b4f = 0x0;
    *(uint8_t*)0x600000000b4e = 0x0;
    *(uint8_t*)0x600000000b4d = 0x0;
    *(uint8_t*)0x600000000b4c = 0x0;
    *(uint8_t*)0x600000000b4b = 0x0;
    *(uint8_t*)0x600000000b4a = 0x0;
    *(uint8_t*)0x600000000b49 = 0x0;
    *(uint8_t*)0x600000000b48 = 0x0;
    *(uint8_t*)0x600000000b47 = 0x0;
    *(uint8_t*)0x600000000b46 = 0x0;
    *(uint8_t*)0x600000000b45 = 0x0;
    *(uint8_t*)0x600000000b44 = 0x0;
    *(uint8_t*)0x600000000b43 = 0x0;
    *(uint8_t*)0x600000000b42 = 0x0;
    *(uint8_t*)0x600000000b41 = 0x0;
    *(uint128_t*)0x600000000b40 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990dcd0;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000000b5f = 0x0;
    *(uint8_t*)0x600000000b5e = 0x0;
    *(uint8_t*)0x600000000b5d = 0x0;
    *(uint8_t*)0x600000000b5c = 0x0;
    *(uint8_t*)0x600000000b5b = 0x0;
    *(uint8_t*)0x600000000b5a = 0x0;
    *(uint8_t*)0x600000000b59 = 0x0;
    *(uint8_t*)0x600000000b58 = 0x0;
    *(uint8_t*)0x600000000b57 = 0x0;
    *(uint8_t*)0x600000000b56 = 0x0;
    *(uint8_t*)0x600000000b55 = 0x0;
    *(uint8_t*)0x600000000b54 = 0x0;
    *(uint8_t*)0x600000000b53 = 0x0;
    *(uint8_t*)0x600000000b52 = 0x0;
    *(uint8_t*)0x600000000b51 = 0x0;
    *(uint128_t*)0x600000000b50 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000000b6f = 0x0;
    *(uint8_t*)0x600000000b6e = 0x0;
    *(uint8_t*)0x600000000b6d = 0x0;
    *(uint8_t*)0x600000000b6c = 0x0;
    *(uint8_t*)0x600000000b6b = 0x0;
    *(uint8_t*)0x600000000b6a = 0x0;
    *(uint8_t*)0x600000000b69 = 0x0;
    *(uint8_t*)0x600000000b68 = 0x0;
    *(uint8_t*)0x600000000b67 = 0x0;
    *(uint8_t*)0x600000000b66 = 0x0;
    *(uint8_t*)0x600000000b65 = 0x0;
    *(uint8_t*)0x600000000b64 = 0x0;
    *(uint8_t*)0x600000000b63 = 0x0;
    *(uint8_t*)0x600000000b62 = 0x0;
    *(uint8_t*)0x600000000b61 = 0x0;
    *(uint128_t*)0x600000000b60 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000000b7f = 0x0;
    *(uint8_t*)0x600000000b7e = 0x0;
    *(uint8_t*)0x600000000b7d = 0x0;
    *(uint8_t*)0x600000000b7c = 0x0;
    *(uint8_t*)0x600000000b7b = 0x0;
    *(uint8_t*)0x600000000b7a = 0x0;
    *(uint8_t*)0x600000000b79 = 0x0;
    *(uint8_t*)0x600000000b78 = 0x0;
    *(uint8_t*)0x600000000b77 = 0x0;
    *(uint8_t*)0x600000000b76 = 0x0;
    *(uint8_t*)0x600000000b75 = 0x0;
    *(uint8_t*)0x600000000b74 = 0x0;
    *(uint8_t*)0x600000000b73 = 0x0;
    *(uint8_t*)0x600000000b72 = 0x0;
    *(uint8_t*)0x600000000b71 = 0x0;
    *(uint128_t*)0x600000000b70 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000000b8f = 0x0;
    *(uint8_t*)0x600000000b8e = 0x0;
    *(uint8_t*)0x600000000b8d = 0x0;
    *(uint8_t*)0x600000000b8c = 0x0;
    *(uint8_t*)0x600000000b8b = 0x0;
    *(uint8_t*)0x600000000b8a = 0x0;
    *(uint8_t*)0x600000000b89 = 0x0;
    *(uint8_t*)0x600000000b88 = 0x0;
    *(uint8_t*)0x600000000b87 = 0x0;
    *(uint8_t*)0x600000000b86 = 0x0;
    *(uint8_t*)0x600000000b85 = 0x0;
    *(uint8_t*)0x600000000b84 = 0x0;
    *(uint8_t*)0x600000000b83 = 0x0;
    *(uint8_t*)0x600000000b82 = 0x0;
    *(uint8_t*)0x600000000b81 = 0x0;
    *(uint128_t*)0x600000000b80 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000000b9f = 0x0;
    *(uint8_t*)0x600000000b9e = 0x0;
    *(uint8_t*)0x600000000b9d = 0x0;
    *(uint8_t*)0x600000000b9c = 0x0;
    *(uint8_t*)0x600000000b9b = 0x0;
    *(uint8_t*)0x600000000b9a = 0x0;
    *(uint8_t*)0x600000000b99 = 0x0;
    *(uint8_t*)0x600000000b98 = 0x0;
    *(uint8_t*)0x600000000b97 = 0x0;
    *(uint8_t*)0x600000000b96 = 0x0;
    *(uint8_t*)0x600000000b95 = 0x0;
    *(uint8_t*)0x600000000b94 = 0x0;
    *(uint8_t*)0x600000000b93 = 0x0;
    *(uint8_t*)0x600000000b92 = 0x0;
    *(uint8_t*)0x600000000b91 = 0x0;
    *(uint128_t*)0x600000000b90 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000000baf = 0x0;
    *(uint8_t*)0x600000000bae = 0x0;
    *(uint8_t*)0x600000000bad = 0x0;
    *(uint8_t*)0x600000000bac = 0x0;
    *(uint8_t*)0x600000000bab = 0x0;
    *(uint8_t*)0x600000000baa = 0x0;
    *(uint8_t*)0x600000000ba9 = 0x0;
    *(uint8_t*)0x600000000ba8 = 0x0;
    *(uint8_t*)0x600000000ba7 = 0x0;
    *(uint8_t*)0x600000000ba6 = 0x0;
    *(uint8_t*)0x600000000ba5 = 0x0;
    *(uint8_t*)0x600000000ba4 = 0x0;
    *(uint8_t*)0x600000000ba3 = 0x0;
    *(uint8_t*)0x600000000ba2 = 0x0;
    *(uint8_t*)0x600000000ba1 = 0x0;
    *(uint128_t*)0x600000000ba0 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000000bbf = 0x0;
    *(uint8_t*)0x600000000bbe = 0x0;
    *(uint8_t*)0x600000000bbd = 0x0;
    *(uint8_t*)0x600000000bbc = 0x0;
    *(uint8_t*)0x600000000bbb = 0x0;
    *(uint8_t*)0x600000000bba = 0x0;
    *(uint8_t*)0x600000000bb9 = 0x0;
    *(uint8_t*)0x600000000bb8 = 0x0;
    *(uint8_t*)0x600000000bb7 = 0x0;
    *(uint8_t*)0x600000000bb6 = 0x0;
    *(uint8_t*)0x600000000bb5 = 0x0;
    *(uint8_t*)0x600000000bb4 = 0x0;
    *(uint8_t*)0x600000000bb3 = 0x0;
    *(uint8_t*)0x600000000bb2 = 0x0;
    *(uint8_t*)0x600000000bb1 = 0x0;
    *(uint128_t*)0x600000000bb0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000000bcf = 0x0;
    *(uint8_t*)0x600000000bce = 0x0;
    *(uint8_t*)0x600000000bcd = 0x0;
    *(uint8_t*)0x600000000bcc = 0x0;
    *(uint8_t*)0x600000000bcb = 0x0;
    *(uint8_t*)0x600000000bca = 0x0;
    *(uint8_t*)0x600000000bc9 = 0x0;
    *(uint8_t*)0x600000000bc8 = 0x0;
    *(uint8_t*)0x600000000bc7 = 0x0;
    *(uint8_t*)0x600000000bc6 = 0x0;
    *(uint8_t*)0x600000000bc5 = 0x0;
    *(uint8_t*)0x600000000bc4 = 0x0;
    *(uint8_t*)0x600000000bc3 = 0x0;
    *(uint8_t*)0x600000000bc2 = 0x0;
    *(uint8_t*)0x600000000bc1 = 0x0;
    *(uint128_t*)0x600000000bc0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990dc50;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000000bdf = 0x0;
    *(uint8_t*)0x600000000bde = 0x0;
    *(uint8_t*)0x600000000bdd = 0x0;
    *(uint8_t*)0x600000000bdc = 0x0;
    *(uint8_t*)0x600000000bdb = 0x0;
    *(uint8_t*)0x600000000bda = 0x0;
    *(uint8_t*)0x600000000bd9 = 0x0;
    *(uint8_t*)0x600000000bd8 = 0x0;
    *(uint8_t*)0x600000000bd7 = 0x0;
    *(uint8_t*)0x600000000bd6 = 0x0;
    *(uint8_t*)0x600000000bd5 = 0x0;
    *(uint8_t*)0x600000000bd4 = 0x0;
    *(uint8_t*)0x600000000bd3 = 0x0;
    *(uint8_t*)0x600000000bd2 = 0x0;
    *(uint8_t*)0x600000000bd1 = 0x0;
    *(uint128_t*)0x600000000bd0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000000bef = 0x0;
    *(uint8_t*)0x600000000bee = 0x0;
    *(uint8_t*)0x600000000bed = 0x0;
    *(uint8_t*)0x600000000bec = 0x0;
    *(uint8_t*)0x600000000beb = 0x0;
    *(uint8_t*)0x600000000bea = 0x0;
    *(uint8_t*)0x600000000be9 = 0x0;
    *(uint8_t*)0x600000000be8 = 0x0;
    *(uint8_t*)0x600000000be7 = 0x0;
    *(uint8_t*)0x600000000be6 = 0x0;
    *(uint8_t*)0x600000000be5 = 0x0;
    *(uint8_t*)0x600000000be4 = 0x0;
    *(uint8_t*)0x600000000be3 = 0x0;
    *(uint8_t*)0x600000000be2 = 0x0;
    *(uint8_t*)0x600000000be1 = 0x0;
    *(uint128_t*)0x600000000be0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000000bff = 0x0;
    *(uint8_t*)0x600000000bfe = 0x0;
    *(uint8_t*)0x600000000bfd = 0x0;
    *(uint8_t*)0x600000000bfc = 0x0;
    *(uint8_t*)0x600000000bfb = 0x0;
    *(uint8_t*)0x600000000bfa = 0x0;
    *(uint8_t*)0x600000000bf9 = 0x0;
    *(uint8_t*)0x600000000bf8 = 0x0;
    *(uint8_t*)0x600000000bf7 = 0x0;
    *(uint8_t*)0x600000000bf6 = 0x0;
    *(uint8_t*)0x600000000bf5 = 0x0;
    *(uint8_t*)0x600000000bf4 = 0x0;
    *(uint8_t*)0x600000000bf3 = 0x0;
    *(uint8_t*)0x600000000bf2 = 0x0;
    *(uint8_t*)0x600000000bf1 = 0x0;
    *(uint128_t*)0x600000000bf0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000000c0f = 0x0;
    *(uint8_t*)0x600000000c0e = 0x0;
    *(uint8_t*)0x600000000c0d = 0x0;
    *(uint8_t*)0x600000000c0c = 0x0;
    *(uint8_t*)0x600000000c0b = 0x0;
    *(uint8_t*)0x600000000c0a = 0x0;
    *(uint8_t*)0x600000000c09 = 0x0;
    *(uint8_t*)0x600000000c08 = 0x0;
    *(uint8_t*)0x600000000c07 = 0x0;
    *(uint8_t*)0x600000000c06 = 0x0;
    *(uint8_t*)0x600000000c05 = 0x0;
    *(uint8_t*)0x600000000c04 = 0x0;
    *(uint8_t*)0x600000000c03 = 0x0;
    *(uint8_t*)0x600000000c02 = 0x0;
    *(uint8_t*)0x600000000c01 = 0x0;
    *(uint128_t*)0x600000000c00 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000000c1f = 0x0;
    *(uint8_t*)0x600000000c1e = 0x0;
    *(uint8_t*)0x600000000c1d = 0x0;
    *(uint8_t*)0x600000000c1c = 0x0;
    *(uint8_t*)0x600000000c1b = 0x0;
    *(uint8_t*)0x600000000c1a = 0x0;
    *(uint8_t*)0x600000000c19 = 0x0;
    *(uint8_t*)0x600000000c18 = 0x0;
    *(uint8_t*)0x600000000c17 = 0x0;
    *(uint8_t*)0x600000000c16 = 0x0;
    *(uint8_t*)0x600000000c15 = 0x0;
    *(uint8_t*)0x600000000c14 = 0x0;
    *(uint8_t*)0x600000000c13 = 0x0;
    *(uint8_t*)0x600000000c12 = 0x0;
    *(uint8_t*)0x600000000c11 = 0x0;
    *(uint128_t*)0x600000000c10 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000000c2f = 0x0;
    *(uint8_t*)0x600000000c2e = 0x0;
    *(uint8_t*)0x600000000c2d = 0x0;
    *(uint8_t*)0x600000000c2c = 0x0;
    *(uint8_t*)0x600000000c2b = 0x0;
    *(uint8_t*)0x600000000c2a = 0x0;
    *(uint8_t*)0x600000000c29 = 0x0;
    *(uint8_t*)0x600000000c28 = 0x0;
    *(uint8_t*)0x600000000c27 = 0x0;
    *(uint8_t*)0x600000000c26 = 0x0;
    *(uint8_t*)0x600000000c25 = 0x0;
    *(uint8_t*)0x600000000c24 = 0x0;
    *(uint8_t*)0x600000000c23 = 0x0;
    *(uint8_t*)0x600000000c22 = 0x0;
    *(uint8_t*)0x600000000c21 = 0x0;
    *(uint128_t*)0x600000000c20 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000000c3f = 0x0;
    *(uint8_t*)0x600000000c3e = 0x0;
    *(uint8_t*)0x600000000c3d = 0x0;
    *(uint8_t*)0x600000000c3c = 0x0;
    *(uint8_t*)0x600000000c3b = 0x0;
    *(uint8_t*)0x600000000c3a = 0x0;
    *(uint8_t*)0x600000000c39 = 0x0;
    *(uint8_t*)0x600000000c38 = 0x0;
    *(uint8_t*)0x600000000c37 = 0x0;
    *(uint8_t*)0x600000000c36 = 0x0;
    *(uint8_t*)0x600000000c35 = 0x0;
    *(uint8_t*)0x600000000c34 = 0x0;
    *(uint8_t*)0x600000000c33 = 0x0;
    *(uint8_t*)0x600000000c32 = 0x0;
    *(uint8_t*)0x600000000c31 = 0x0;
    *(uint128_t*)0x600000000c30 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000000c4f = 0x0;
    *(uint8_t*)0x600000000c4e = 0x0;
    *(uint8_t*)0x600000000c4d = 0x0;
    *(uint8_t*)0x600000000c4c = 0x0;
    *(uint8_t*)0x600000000c4b = 0x0;
    *(uint8_t*)0x600000000c4a = 0x0;
    *(uint8_t*)0x600000000c49 = 0x0;
    *(uint8_t*)0x600000000c48 = 0x0;
    *(uint8_t*)0x600000000c47 = 0x0;
    *(uint8_t*)0x600000000c46 = 0x0;
    *(uint8_t*)0x600000000c45 = 0x0;
    *(uint8_t*)0x600000000c44 = 0x0;
    *(uint8_t*)0x600000000c43 = 0x0;
    *(uint8_t*)0x600000000c42 = 0x0;
    *(uint8_t*)0x600000000c41 = 0x0;
    *(uint128_t*)0x600000000c40 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990dbd0;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000000c5f = 0x0;
    *(uint8_t*)0x600000000c5e = 0x0;
    *(uint8_t*)0x600000000c5d = 0x0;
    *(uint8_t*)0x600000000c5c = 0x0;
    *(uint8_t*)0x600000000c5b = 0x0;
    *(uint8_t*)0x600000000c5a = 0x0;
    *(uint8_t*)0x600000000c59 = 0x0;
    *(uint8_t*)0x600000000c58 = 0x0;
    *(uint8_t*)0x600000000c57 = 0x0;
    *(uint8_t*)0x600000000c56 = 0x0;
    *(uint8_t*)0x600000000c55 = 0x0;
    *(uint8_t*)0x600000000c54 = 0x0;
    *(uint8_t*)0x600000000c53 = 0x0;
    *(uint8_t*)0x600000000c52 = 0x0;
    *(uint8_t*)0x600000000c51 = 0x0;
    *(uint128_t*)0x600000000c50 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000000c6f = 0x0;
    *(uint8_t*)0x600000000c6e = 0x0;
    *(uint8_t*)0x600000000c6d = 0x0;
    *(uint8_t*)0x600000000c6c = 0x0;
    *(uint8_t*)0x600000000c6b = 0x0;
    *(uint8_t*)0x600000000c6a = 0x0;
    *(uint8_t*)0x600000000c69 = 0x0;
    *(uint8_t*)0x600000000c68 = 0x0;
    *(uint8_t*)0x600000000c67 = 0x0;
    *(uint8_t*)0x600000000c66 = 0x0;
    *(uint8_t*)0x600000000c65 = 0x0;
    *(uint8_t*)0x600000000c64 = 0x0;
    *(uint8_t*)0x600000000c63 = 0x0;
    *(uint8_t*)0x600000000c62 = 0x0;
    *(uint8_t*)0x600000000c61 = 0x0;
    *(uint128_t*)0x600000000c60 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000000c7f = 0x0;
    *(uint8_t*)0x600000000c7e = 0x0;
    *(uint8_t*)0x600000000c7d = 0x0;
    *(uint8_t*)0x600000000c7c = 0x0;
    *(uint8_t*)0x600000000c7b = 0x0;
    *(uint8_t*)0x600000000c7a = 0x0;
    *(uint8_t*)0x600000000c79 = 0x0;
    *(uint8_t*)0x600000000c78 = 0x0;
    *(uint8_t*)0x600000000c77 = 0x0;
    *(uint8_t*)0x600000000c76 = 0x0;
    *(uint8_t*)0x600000000c75 = 0x0;
    *(uint8_t*)0x600000000c74 = 0x0;
    *(uint8_t*)0x600000000c73 = 0x0;
    *(uint8_t*)0x600000000c72 = 0x0;
    *(uint8_t*)0x600000000c71 = 0x0;
    *(uint128_t*)0x600000000c70 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000000c8f = 0x0;
    *(uint8_t*)0x600000000c8e = 0x0;
    *(uint8_t*)0x600000000c8d = 0x0;
    *(uint8_t*)0x600000000c8c = 0x0;
    *(uint8_t*)0x600000000c8b = 0x0;
    *(uint8_t*)0x600000000c8a = 0x0;
    *(uint8_t*)0x600000000c89 = 0x0;
    *(uint8_t*)0x600000000c88 = 0x0;
    *(uint8_t*)0x600000000c87 = 0x0;
    *(uint8_t*)0x600000000c86 = 0x0;
    *(uint8_t*)0x600000000c85 = 0x0;
    *(uint8_t*)0x600000000c84 = 0x0;
    *(uint8_t*)0x600000000c83 = 0x0;
    *(uint8_t*)0x600000000c82 = 0x0;
    *(uint8_t*)0x600000000c81 = 0x0;
    *(uint128_t*)0x600000000c80 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000000c9f = 0x0;
    *(uint8_t*)0x600000000c9e = 0x0;
    *(uint8_t*)0x600000000c9d = 0x0;
    *(uint8_t*)0x600000000c9c = 0x0;
    *(uint8_t*)0x600000000c9b = 0x0;
    *(uint8_t*)0x600000000c9a = 0x0;
    *(uint8_t*)0x600000000c99 = 0x0;
    *(uint8_t*)0x600000000c98 = 0x0;
    *(uint8_t*)0x600000000c97 = 0x0;
    *(uint8_t*)0x600000000c96 = 0x0;
    *(uint8_t*)0x600000000c95 = 0x0;
    *(uint8_t*)0x600000000c94 = 0x0;
    *(uint8_t*)0x600000000c93 = 0x0;
    *(uint8_t*)0x600000000c92 = 0x0;
    *(uint8_t*)0x600000000c91 = 0x0;
    *(uint128_t*)0x600000000c90 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000000caf = 0x0;
    *(uint8_t*)0x600000000cae = 0x0;
    *(uint8_t*)0x600000000cad = 0x0;
    *(uint8_t*)0x600000000cac = 0x0;
    *(uint8_t*)0x600000000cab = 0x0;
    *(uint8_t*)0x600000000caa = 0x0;
    *(uint8_t*)0x600000000ca9 = 0x0;
    *(uint8_t*)0x600000000ca8 = 0x0;
    *(uint8_t*)0x600000000ca7 = 0x0;
    *(uint8_t*)0x600000000ca6 = 0x0;
    *(uint8_t*)0x600000000ca5 = 0x0;
    *(uint8_t*)0x600000000ca4 = 0x0;
    *(uint8_t*)0x600000000ca3 = 0x0;
    *(uint8_t*)0x600000000ca2 = 0x0;
    *(uint8_t*)0x600000000ca1 = 0x0;
    *(uint128_t*)0x600000000ca0 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000000cbf = 0x0;
    *(uint8_t*)0x600000000cbe = 0x0;
    *(uint8_t*)0x600000000cbd = 0x0;
    *(uint8_t*)0x600000000cbc = 0x0;
    *(uint8_t*)0x600000000cbb = 0x0;
    *(uint8_t*)0x600000000cba = 0x0;
    *(uint8_t*)0x600000000cb9 = 0x0;
    *(uint8_t*)0x600000000cb8 = 0x0;
    *(uint8_t*)0x600000000cb7 = 0x0;
    *(uint8_t*)0x600000000cb6 = 0x0;
    *(uint8_t*)0x600000000cb5 = 0x0;
    *(uint8_t*)0x600000000cb4 = 0x0;
    *(uint8_t*)0x600000000cb3 = 0x0;
    *(uint8_t*)0x600000000cb2 = 0x0;
    *(uint8_t*)0x600000000cb1 = 0x0;
    *(uint128_t*)0x600000000cb0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000000ccf = 0x0;
    *(uint8_t*)0x600000000cce = 0x0;
    *(uint8_t*)0x600000000ccd = 0x0;
    *(uint8_t*)0x600000000ccc = 0x0;
    *(uint8_t*)0x600000000ccb = 0x0;
    *(uint8_t*)0x600000000cca = 0x0;
    *(uint8_t*)0x600000000cc9 = 0x0;
    *(uint8_t*)0x600000000cc8 = 0x0;
    *(uint8_t*)0x600000000cc7 = 0x0;
    *(uint8_t*)0x600000000cc6 = 0x0;
    *(uint8_t*)0x600000000cc5 = 0x0;
    *(uint8_t*)0x600000000cc4 = 0x0;
    *(uint8_t*)0x600000000cc3 = 0x0;
    *(uint8_t*)0x600000000cc2 = 0x0;
    *(uint8_t*)0x600000000cc1 = 0x0;
    *(uint128_t*)0x600000000cc0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990db50;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000000cdf = 0x0;
    *(uint8_t*)0x600000000cde = 0x0;
    *(uint8_t*)0x600000000cdd = 0x0;
    *(uint8_t*)0x600000000cdc = 0x0;
    *(uint8_t*)0x600000000cdb = 0x0;
    *(uint8_t*)0x600000000cda = 0x0;
    *(uint8_t*)0x600000000cd9 = 0x0;
    *(uint8_t*)0x600000000cd8 = 0x0;
    *(uint8_t*)0x600000000cd7 = 0x0;
    *(uint8_t*)0x600000000cd6 = 0x0;
    *(uint8_t*)0x600000000cd5 = 0x0;
    *(uint8_t*)0x600000000cd4 = 0x0;
    *(uint8_t*)0x600000000cd3 = 0x0;
    *(uint8_t*)0x600000000cd2 = 0x0;
    *(uint8_t*)0x600000000cd1 = 0x0;
    *(uint128_t*)0x600000000cd0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000000cef = 0x0;
    *(uint8_t*)0x600000000cee = 0x0;
    *(uint8_t*)0x600000000ced = 0x0;
    *(uint8_t*)0x600000000cec = 0x0;
    *(uint8_t*)0x600000000ceb = 0x0;
    *(uint8_t*)0x600000000cea = 0x0;
    *(uint8_t*)0x600000000ce9 = 0x0;
    *(uint8_t*)0x600000000ce8 = 0x0;
    *(uint8_t*)0x600000000ce7 = 0x0;
    *(uint8_t*)0x600000000ce6 = 0x0;
    *(uint8_t*)0x600000000ce5 = 0x0;
    *(uint8_t*)0x600000000ce4 = 0x0;
    *(uint8_t*)0x600000000ce3 = 0x0;
    *(uint8_t*)0x600000000ce2 = 0x0;
    *(uint8_t*)0x600000000ce1 = 0x0;
    *(uint128_t*)0x600000000ce0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000000cff = 0x0;
    *(uint8_t*)0x600000000cfe = 0x0;
    *(uint8_t*)0x600000000cfd = 0x0;
    *(uint8_t*)0x600000000cfc = 0x0;
    *(uint8_t*)0x600000000cfb = 0x0;
    *(uint8_t*)0x600000000cfa = 0x0;
    *(uint8_t*)0x600000000cf9 = 0x0;
    *(uint8_t*)0x600000000cf8 = 0x0;
    *(uint8_t*)0x600000000cf7 = 0x0;
    *(uint8_t*)0x600000000cf6 = 0x0;
    *(uint8_t*)0x600000000cf5 = 0x0;
    *(uint8_t*)0x600000000cf4 = 0x0;
    *(uint8_t*)0x600000000cf3 = 0x0;
    *(uint8_t*)0x600000000cf2 = 0x0;
    *(uint8_t*)0x600000000cf1 = 0x0;
    *(uint128_t*)0x600000000cf0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000000d0f = 0x0;
    *(uint8_t*)0x600000000d0e = 0x0;
    *(uint8_t*)0x600000000d0d = 0x0;
    *(uint8_t*)0x600000000d0c = 0x0;
    *(uint8_t*)0x600000000d0b = 0x0;
    *(uint8_t*)0x600000000d0a = 0x0;
    *(uint8_t*)0x600000000d09 = 0x0;
    *(uint8_t*)0x600000000d08 = 0x0;
    *(uint8_t*)0x600000000d07 = 0x0;
    *(uint8_t*)0x600000000d06 = 0x0;
    *(uint8_t*)0x600000000d05 = 0x0;
    *(uint8_t*)0x600000000d04 = 0x0;
    *(uint8_t*)0x600000000d03 = 0x0;
    *(uint8_t*)0x600000000d02 = 0x0;
    *(uint8_t*)0x600000000d01 = 0x0;
    *(uint128_t*)0x600000000d00 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000000d1f = 0x0;
    *(uint8_t*)0x600000000d1e = 0x0;
    *(uint8_t*)0x600000000d1d = 0x0;
    *(uint8_t*)0x600000000d1c = 0x0;
    *(uint8_t*)0x600000000d1b = 0x0;
    *(uint8_t*)0x600000000d1a = 0x0;
    *(uint8_t*)0x600000000d19 = 0x0;
    *(uint8_t*)0x600000000d18 = 0x0;
    *(uint8_t*)0x600000000d17 = 0x0;
    *(uint8_t*)0x600000000d16 = 0x0;
    *(uint8_t*)0x600000000d15 = 0x0;
    *(uint8_t*)0x600000000d14 = 0x0;
    *(uint8_t*)0x600000000d13 = 0x0;
    *(uint8_t*)0x600000000d12 = 0x0;
    *(uint8_t*)0x600000000d11 = 0x0;
    *(uint128_t*)0x600000000d10 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000000d2f = 0x0;
    *(uint8_t*)0x600000000d2e = 0x0;
    *(uint8_t*)0x600000000d2d = 0x0;
    *(uint8_t*)0x600000000d2c = 0x0;
    *(uint8_t*)0x600000000d2b = 0x0;
    *(uint8_t*)0x600000000d2a = 0x0;
    *(uint8_t*)0x600000000d29 = 0x0;
    *(uint8_t*)0x600000000d28 = 0x0;
    *(uint8_t*)0x600000000d27 = 0x0;
    *(uint8_t*)0x600000000d26 = 0x0;
    *(uint8_t*)0x600000000d25 = 0x0;
    *(uint8_t*)0x600000000d24 = 0x0;
    *(uint8_t*)0x600000000d23 = 0x0;
    *(uint8_t*)0x600000000d22 = 0x0;
    *(uint8_t*)0x600000000d21 = 0x0;
    *(uint128_t*)0x600000000d20 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000000d3f = 0x0;
    *(uint8_t*)0x600000000d3e = 0x0;
    *(uint8_t*)0x600000000d3d = 0x0;
    *(uint8_t*)0x600000000d3c = 0x0;
    *(uint8_t*)0x600000000d3b = 0x0;
    *(uint8_t*)0x600000000d3a = 0x0;
    *(uint8_t*)0x600000000d39 = 0x0;
    *(uint8_t*)0x600000000d38 = 0x0;
    *(uint8_t*)0x600000000d37 = 0x0;
    *(uint8_t*)0x600000000d36 = 0x0;
    *(uint8_t*)0x600000000d35 = 0x0;
    *(uint8_t*)0x600000000d34 = 0x0;
    *(uint8_t*)0x600000000d33 = 0x0;
    *(uint8_t*)0x600000000d32 = 0x0;
    *(uint8_t*)0x600000000d31 = 0x0;
    *(uint128_t*)0x600000000d30 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000000d4f = 0x0;
    *(uint8_t*)0x600000000d4e = 0x0;
    *(uint8_t*)0x600000000d4d = 0x0;
    *(uint8_t*)0x600000000d4c = 0x0;
    *(uint8_t*)0x600000000d4b = 0x0;
    *(uint8_t*)0x600000000d4a = 0x0;
    *(uint8_t*)0x600000000d49 = 0x0;
    *(uint8_t*)0x600000000d48 = 0x0;
    *(uint8_t*)0x600000000d47 = 0x0;
    *(uint8_t*)0x600000000d46 = 0x0;
    *(uint8_t*)0x600000000d45 = 0x0;
    *(uint8_t*)0x600000000d44 = 0x0;
    *(uint8_t*)0x600000000d43 = 0x0;
    *(uint8_t*)0x600000000d42 = 0x0;
    *(uint8_t*)0x600000000d41 = 0x0;
    *(uint128_t*)0x600000000d40 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990dad0;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000000d5f = 0x0;
    *(uint8_t*)0x600000000d5e = 0x0;
    *(uint8_t*)0x600000000d5d = 0x0;
    *(uint8_t*)0x600000000d5c = 0x0;
    *(uint8_t*)0x600000000d5b = 0x0;
    *(uint8_t*)0x600000000d5a = 0x0;
    *(uint8_t*)0x600000000d59 = 0x0;
    *(uint8_t*)0x600000000d58 = 0x0;
    *(uint8_t*)0x600000000d57 = 0x0;
    *(uint8_t*)0x600000000d56 = 0x0;
    *(uint8_t*)0x600000000d55 = 0x0;
    *(uint8_t*)0x600000000d54 = 0x0;
    *(uint8_t*)0x600000000d53 = 0x0;
    *(uint8_t*)0x600000000d52 = 0x0;
    *(uint8_t*)0x600000000d51 = 0x0;
    *(uint128_t*)0x600000000d50 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000000d6f = 0x0;
    *(uint8_t*)0x600000000d6e = 0x0;
    *(uint8_t*)0x600000000d6d = 0x0;
    *(uint8_t*)0x600000000d6c = 0x0;
    *(uint8_t*)0x600000000d6b = 0x0;
    *(uint8_t*)0x600000000d6a = 0x0;
    *(uint8_t*)0x600000000d69 = 0x0;
    *(uint8_t*)0x600000000d68 = 0x0;
    *(uint8_t*)0x600000000d67 = 0x0;
    *(uint8_t*)0x600000000d66 = 0x0;
    *(uint8_t*)0x600000000d65 = 0x0;
    *(uint8_t*)0x600000000d64 = 0x0;
    *(uint8_t*)0x600000000d63 = 0x0;
    *(uint8_t*)0x600000000d62 = 0x0;
    *(uint8_t*)0x600000000d61 = 0x0;
    *(uint128_t*)0x600000000d60 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000000d7f = 0x0;
    *(uint8_t*)0x600000000d7e = 0x0;
    *(uint8_t*)0x600000000d7d = 0x0;
    *(uint8_t*)0x600000000d7c = 0x0;
    *(uint8_t*)0x600000000d7b = 0x0;
    *(uint8_t*)0x600000000d7a = 0x0;
    *(uint8_t*)0x600000000d79 = 0x0;
    *(uint8_t*)0x600000000d78 = 0x0;
    *(uint8_t*)0x600000000d77 = 0x0;
    *(uint8_t*)0x600000000d76 = 0x0;
    *(uint8_t*)0x600000000d75 = 0x0;
    *(uint8_t*)0x600000000d74 = 0x0;
    *(uint8_t*)0x600000000d73 = 0x0;
    *(uint8_t*)0x600000000d72 = 0x0;
    *(uint8_t*)0x600000000d71 = 0x0;
    *(uint128_t*)0x600000000d70 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000000d8f = 0x0;
    *(uint8_t*)0x600000000d8e = 0x0;
    *(uint8_t*)0x600000000d8d = 0x0;
    *(uint8_t*)0x600000000d8c = 0x0;
    *(uint8_t*)0x600000000d8b = 0x0;
    *(uint8_t*)0x600000000d8a = 0x0;
    *(uint8_t*)0x600000000d89 = 0x0;
    *(uint8_t*)0x600000000d88 = 0x0;
    *(uint8_t*)0x600000000d87 = 0x0;
    *(uint8_t*)0x600000000d86 = 0x0;
    *(uint8_t*)0x600000000d85 = 0x0;
    *(uint8_t*)0x600000000d84 = 0x0;
    *(uint8_t*)0x600000000d83 = 0x0;
    *(uint8_t*)0x600000000d82 = 0x0;
    *(uint8_t*)0x600000000d81 = 0x0;
    *(uint128_t*)0x600000000d80 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000000d9f = 0x0;
    *(uint8_t*)0x600000000d9e = 0x0;
    *(uint8_t*)0x600000000d9d = 0x0;
    *(uint8_t*)0x600000000d9c = 0x0;
    *(uint8_t*)0x600000000d9b = 0x0;
    *(uint8_t*)0x600000000d9a = 0x0;
    *(uint8_t*)0x600000000d99 = 0x0;
    *(uint8_t*)0x600000000d98 = 0x0;
    *(uint8_t*)0x600000000d97 = 0x0;
    *(uint8_t*)0x600000000d96 = 0x0;
    *(uint8_t*)0x600000000d95 = 0x0;
    *(uint8_t*)0x600000000d94 = 0x0;
    *(uint8_t*)0x600000000d93 = 0x0;
    *(uint8_t*)0x600000000d92 = 0x0;
    *(uint8_t*)0x600000000d91 = 0x0;
    *(uint128_t*)0x600000000d90 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000000daf = 0x0;
    *(uint8_t*)0x600000000dae = 0x0;
    *(uint8_t*)0x600000000dad = 0x0;
    *(uint8_t*)0x600000000dac = 0x0;
    *(uint8_t*)0x600000000dab = 0x0;
    *(uint8_t*)0x600000000daa = 0x0;
    *(uint8_t*)0x600000000da9 = 0x0;
    *(uint8_t*)0x600000000da8 = 0x0;
    *(uint8_t*)0x600000000da7 = 0x0;
    *(uint8_t*)0x600000000da6 = 0x0;
    *(uint8_t*)0x600000000da5 = 0x0;
    *(uint8_t*)0x600000000da4 = 0x0;
    *(uint8_t*)0x600000000da3 = 0x0;
    *(uint8_t*)0x600000000da2 = 0x0;
    *(uint8_t*)0x600000000da1 = 0x0;
    *(uint128_t*)0x600000000da0 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000000dbf = 0x0;
    *(uint8_t*)0x600000000dbe = 0x0;
    *(uint8_t*)0x600000000dbd = 0x0;
    *(uint8_t*)0x600000000dbc = 0x0;
    *(uint8_t*)0x600000000dbb = 0x0;
    *(uint8_t*)0x600000000dba = 0x0;
    *(uint8_t*)0x600000000db9 = 0x0;
    *(uint8_t*)0x600000000db8 = 0x0;
    *(uint8_t*)0x600000000db7 = 0x0;
    *(uint8_t*)0x600000000db6 = 0x0;
    *(uint8_t*)0x600000000db5 = 0x0;
    *(uint8_t*)0x600000000db4 = 0x0;
    *(uint8_t*)0x600000000db3 = 0x0;
    *(uint8_t*)0x600000000db2 = 0x0;
    *(uint8_t*)0x600000000db1 = 0x0;
    *(uint128_t*)0x600000000db0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000000dcf = 0x0;
    *(uint8_t*)0x600000000dce = 0x0;
    *(uint8_t*)0x600000000dcd = 0x0;
    *(uint8_t*)0x600000000dcc = 0x0;
    *(uint8_t*)0x600000000dcb = 0x0;
    *(uint8_t*)0x600000000dca = 0x0;
    *(uint8_t*)0x600000000dc9 = 0x0;
    *(uint8_t*)0x600000000dc8 = 0x0;
    *(uint8_t*)0x600000000dc7 = 0x0;
    *(uint8_t*)0x600000000dc6 = 0x0;
    *(uint8_t*)0x600000000dc5 = 0x0;
    *(uint8_t*)0x600000000dc4 = 0x0;
    *(uint8_t*)0x600000000dc3 = 0x0;
    *(uint8_t*)0x600000000dc2 = 0x0;
    *(uint8_t*)0x600000000dc1 = 0x0;
    *(uint128_t*)0x600000000dc0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990da50;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000000ddf = 0x0;
    *(uint8_t*)0x600000000dde = 0x0;
    *(uint8_t*)0x600000000ddd = 0x0;
    *(uint8_t*)0x600000000ddc = 0x0;
    *(uint8_t*)0x600000000ddb = 0x0;
    *(uint8_t*)0x600000000dda = 0x0;
    *(uint8_t*)0x600000000dd9 = 0x0;
    *(uint8_t*)0x600000000dd8 = 0x0;
    *(uint8_t*)0x600000000dd7 = 0x0;
    *(uint8_t*)0x600000000dd6 = 0x0;
    *(uint8_t*)0x600000000dd5 = 0x0;
    *(uint8_t*)0x600000000dd4 = 0x0;
    *(uint8_t*)0x600000000dd3 = 0x0;
    *(uint8_t*)0x600000000dd2 = 0x0;
    *(uint8_t*)0x600000000dd1 = 0x0;
    *(uint128_t*)0x600000000dd0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000000def = 0x0;
    *(uint8_t*)0x600000000dee = 0x0;
    *(uint8_t*)0x600000000ded = 0x0;
    *(uint8_t*)0x600000000dec = 0x0;
    *(uint8_t*)0x600000000deb = 0x0;
    *(uint8_t*)0x600000000dea = 0x0;
    *(uint8_t*)0x600000000de9 = 0x0;
    *(uint8_t*)0x600000000de8 = 0x0;
    *(uint8_t*)0x600000000de7 = 0x0;
    *(uint8_t*)0x600000000de6 = 0x0;
    *(uint8_t*)0x600000000de5 = 0x0;
    *(uint8_t*)0x600000000de4 = 0x0;
    *(uint8_t*)0x600000000de3 = 0x0;
    *(uint8_t*)0x600000000de2 = 0x0;
    *(uint8_t*)0x600000000de1 = 0x0;
    *(uint128_t*)0x600000000de0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000000dff = 0x0;
    *(uint8_t*)0x600000000dfe = 0x0;
    *(uint8_t*)0x600000000dfd = 0x0;
    *(uint8_t*)0x600000000dfc = 0x0;
    *(uint8_t*)0x600000000dfb = 0x0;
    *(uint8_t*)0x600000000dfa = 0x0;
    *(uint8_t*)0x600000000df9 = 0x0;
    *(uint8_t*)0x600000000df8 = 0x0;
    *(uint8_t*)0x600000000df7 = 0x0;
    *(uint8_t*)0x600000000df6 = 0x0;
    *(uint8_t*)0x600000000df5 = 0x0;
    *(uint8_t*)0x600000000df4 = 0x0;
    *(uint8_t*)0x600000000df3 = 0x0;
    *(uint8_t*)0x600000000df2 = 0x0;
    *(uint8_t*)0x600000000df1 = 0x0;
    *(uint128_t*)0x600000000df0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000000e0f = 0x0;
    *(uint8_t*)0x600000000e0e = 0x0;
    *(uint8_t*)0x600000000e0d = 0x0;
    *(uint8_t*)0x600000000e0c = 0x0;
    *(uint8_t*)0x600000000e0b = 0x0;
    *(uint8_t*)0x600000000e0a = 0x0;
    *(uint8_t*)0x600000000e09 = 0x0;
    *(uint8_t*)0x600000000e08 = 0x0;
    *(uint8_t*)0x600000000e07 = 0x0;
    *(uint8_t*)0x600000000e06 = 0x0;
    *(uint8_t*)0x600000000e05 = 0x0;
    *(uint8_t*)0x600000000e04 = 0x0;
    *(uint8_t*)0x600000000e03 = 0x0;
    *(uint8_t*)0x600000000e02 = 0x0;
    *(uint8_t*)0x600000000e01 = 0x0;
    *(uint128_t*)0x600000000e00 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000000e1f = 0x0;
    *(uint8_t*)0x600000000e1e = 0x0;
    *(uint8_t*)0x600000000e1d = 0x0;
    *(uint8_t*)0x600000000e1c = 0x0;
    *(uint8_t*)0x600000000e1b = 0x0;
    *(uint8_t*)0x600000000e1a = 0x0;
    *(uint8_t*)0x600000000e19 = 0x0;
    *(uint8_t*)0x600000000e18 = 0x0;
    *(uint8_t*)0x600000000e17 = 0x0;
    *(uint8_t*)0x600000000e16 = 0x0;
    *(uint8_t*)0x600000000e15 = 0x0;
    *(uint8_t*)0x600000000e14 = 0x0;
    *(uint8_t*)0x600000000e13 = 0x0;
    *(uint8_t*)0x600000000e12 = 0x0;
    *(uint8_t*)0x600000000e11 = 0x0;
    *(uint128_t*)0x600000000e10 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000000e2f = 0x0;
    *(uint8_t*)0x600000000e2e = 0x0;
    *(uint8_t*)0x600000000e2d = 0x0;
    *(uint8_t*)0x600000000e2c = 0x0;
    *(uint8_t*)0x600000000e2b = 0x0;
    *(uint8_t*)0x600000000e2a = 0x0;
    *(uint8_t*)0x600000000e29 = 0x0;
    *(uint8_t*)0x600000000e28 = 0x0;
    *(uint8_t*)0x600000000e27 = 0x0;
    *(uint8_t*)0x600000000e26 = 0x0;
    *(uint8_t*)0x600000000e25 = 0x0;
    *(uint8_t*)0x600000000e24 = 0x0;
    *(uint8_t*)0x600000000e23 = 0x0;
    *(uint8_t*)0x600000000e22 = 0x0;
    *(uint8_t*)0x600000000e21 = 0x0;
    *(uint128_t*)0x600000000e20 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000000e3f = 0x0;
    *(uint8_t*)0x600000000e3e = 0x0;
    *(uint8_t*)0x600000000e3d = 0x0;
    *(uint8_t*)0x600000000e3c = 0x0;
    *(uint8_t*)0x600000000e3b = 0x0;
    *(uint8_t*)0x600000000e3a = 0x0;
    *(uint8_t*)0x600000000e39 = 0x0;
    *(uint8_t*)0x600000000e38 = 0x0;
    *(uint8_t*)0x600000000e37 = 0x0;
    *(uint8_t*)0x600000000e36 = 0x0;
    *(uint8_t*)0x600000000e35 = 0x0;
    *(uint8_t*)0x600000000e34 = 0x0;
    *(uint8_t*)0x600000000e33 = 0x0;
    *(uint8_t*)0x600000000e32 = 0x0;
    *(uint8_t*)0x600000000e31 = 0x0;
    *(uint128_t*)0x600000000e30 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000000e4f = 0x0;
    *(uint8_t*)0x600000000e4e = 0x0;
    *(uint8_t*)0x600000000e4d = 0x0;
    *(uint8_t*)0x600000000e4c = 0x0;
    *(uint8_t*)0x600000000e4b = 0x0;
    *(uint8_t*)0x600000000e4a = 0x0;
    *(uint8_t*)0x600000000e49 = 0x0;
    *(uint8_t*)0x600000000e48 = 0x0;
    *(uint8_t*)0x600000000e47 = 0x0;
    *(uint8_t*)0x600000000e46 = 0x0;
    *(uint8_t*)0x600000000e45 = 0x0;
    *(uint8_t*)0x600000000e44 = 0x0;
    *(uint8_t*)0x600000000e43 = 0x0;
    *(uint8_t*)0x600000000e42 = 0x0;
    *(uint8_t*)0x600000000e41 = 0x0;
    *(uint128_t*)0x600000000e40 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990d9d0;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000000e5f = 0x0;
    *(uint8_t*)0x600000000e5e = 0x0;
    *(uint8_t*)0x600000000e5d = 0x0;
    *(uint8_t*)0x600000000e5c = 0x0;
    *(uint8_t*)0x600000000e5b = 0x0;
    *(uint8_t*)0x600000000e5a = 0x0;
    *(uint8_t*)0x600000000e59 = 0x0;
    *(uint8_t*)0x600000000e58 = 0x0;
    *(uint8_t*)0x600000000e57 = 0x0;
    *(uint8_t*)0x600000000e56 = 0x0;
    *(uint8_t*)0x600000000e55 = 0x0;
    *(uint8_t*)0x600000000e54 = 0x0;
    *(uint8_t*)0x600000000e53 = 0x0;
    *(uint8_t*)0x600000000e52 = 0x0;
    *(uint8_t*)0x600000000e51 = 0x0;
    *(uint128_t*)0x600000000e50 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000000e6f = 0x0;
    *(uint8_t*)0x600000000e6e = 0x0;
    *(uint8_t*)0x600000000e6d = 0x0;
    *(uint8_t*)0x600000000e6c = 0x0;
    *(uint8_t*)0x600000000e6b = 0x0;
    *(uint8_t*)0x600000000e6a = 0x0;
    *(uint8_t*)0x600000000e69 = 0x0;
    *(uint8_t*)0x600000000e68 = 0x0;
    *(uint8_t*)0x600000000e67 = 0x0;
    *(uint8_t*)0x600000000e66 = 0x0;
    *(uint8_t*)0x600000000e65 = 0x0;
    *(uint8_t*)0x600000000e64 = 0x0;
    *(uint8_t*)0x600000000e63 = 0x0;
    *(uint8_t*)0x600000000e62 = 0x0;
    *(uint8_t*)0x600000000e61 = 0x0;
    *(uint128_t*)0x600000000e60 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000000e7f = 0x0;
    *(uint8_t*)0x600000000e7e = 0x0;
    *(uint8_t*)0x600000000e7d = 0x0;
    *(uint8_t*)0x600000000e7c = 0x0;
    *(uint8_t*)0x600000000e7b = 0x0;
    *(uint8_t*)0x600000000e7a = 0x0;
    *(uint8_t*)0x600000000e79 = 0x0;
    *(uint8_t*)0x600000000e78 = 0x0;
    *(uint8_t*)0x600000000e77 = 0x0;
    *(uint8_t*)0x600000000e76 = 0x0;
    *(uint8_t*)0x600000000e75 = 0x0;
    *(uint8_t*)0x600000000e74 = 0x0;
    *(uint8_t*)0x600000000e73 = 0x0;
    *(uint8_t*)0x600000000e72 = 0x0;
    *(uint8_t*)0x600000000e71 = 0x0;
    *(uint128_t*)0x600000000e70 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000000e8f = 0x0;
    *(uint8_t*)0x600000000e8e = 0x0;
    *(uint8_t*)0x600000000e8d = 0x0;
    *(uint8_t*)0x600000000e8c = 0x0;
    *(uint8_t*)0x600000000e8b = 0x0;
    *(uint8_t*)0x600000000e8a = 0x0;
    *(uint8_t*)0x600000000e89 = 0x0;
    *(uint8_t*)0x600000000e88 = 0x0;
    *(uint8_t*)0x600000000e87 = 0x0;
    *(uint8_t*)0x600000000e86 = 0x0;
    *(uint8_t*)0x600000000e85 = 0x0;
    *(uint8_t*)0x600000000e84 = 0x0;
    *(uint8_t*)0x600000000e83 = 0x0;
    *(uint8_t*)0x600000000e82 = 0x0;
    *(uint8_t*)0x600000000e81 = 0x0;
    *(uint128_t*)0x600000000e80 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000000e9f = 0x0;
    *(uint8_t*)0x600000000e9e = 0x0;
    *(uint8_t*)0x600000000e9d = 0x0;
    *(uint8_t*)0x600000000e9c = 0x0;
    *(uint8_t*)0x600000000e9b = 0x0;
    *(uint8_t*)0x600000000e9a = 0x0;
    *(uint8_t*)0x600000000e99 = 0x0;
    *(uint8_t*)0x600000000e98 = 0x0;
    *(uint8_t*)0x600000000e97 = 0x0;
    *(uint8_t*)0x600000000e96 = 0x0;
    *(uint8_t*)0x600000000e95 = 0x0;
    *(uint8_t*)0x600000000e94 = 0x0;
    *(uint8_t*)0x600000000e93 = 0x0;
    *(uint8_t*)0x600000000e92 = 0x0;
    *(uint8_t*)0x600000000e91 = 0x0;
    *(uint128_t*)0x600000000e90 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000000eaf = 0x0;
    *(uint8_t*)0x600000000eae = 0x0;
    *(uint8_t*)0x600000000ead = 0x0;
    *(uint8_t*)0x600000000eac = 0x0;
    *(uint8_t*)0x600000000eab = 0x0;
    *(uint8_t*)0x600000000eaa = 0x0;
    *(uint8_t*)0x600000000ea9 = 0x0;
    *(uint8_t*)0x600000000ea8 = 0x0;
    *(uint8_t*)0x600000000ea7 = 0x0;
    *(uint8_t*)0x600000000ea6 = 0x0;
    *(uint8_t*)0x600000000ea5 = 0x0;
    *(uint8_t*)0x600000000ea4 = 0x0;
    *(uint8_t*)0x600000000ea3 = 0x0;
    *(uint8_t*)0x600000000ea2 = 0x0;
    *(uint8_t*)0x600000000ea1 = 0x0;
    *(uint128_t*)0x600000000ea0 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000000ebf = 0x0;
    *(uint8_t*)0x600000000ebe = 0x0;
    *(uint8_t*)0x600000000ebd = 0x0;
    *(uint8_t*)0x600000000ebc = 0x0;
    *(uint8_t*)0x600000000ebb = 0x0;
    *(uint8_t*)0x600000000eba = 0x0;
    *(uint8_t*)0x600000000eb9 = 0x0;
    *(uint8_t*)0x600000000eb8 = 0x0;
    *(uint8_t*)0x600000000eb7 = 0x0;
    *(uint8_t*)0x600000000eb6 = 0x0;
    *(uint8_t*)0x600000000eb5 = 0x0;
    *(uint8_t*)0x600000000eb4 = 0x0;
    *(uint8_t*)0x600000000eb3 = 0x0;
    *(uint8_t*)0x600000000eb2 = 0x0;
    *(uint8_t*)0x600000000eb1 = 0x0;
    *(uint128_t*)0x600000000eb0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000000ecf = 0x0;
    *(uint8_t*)0x600000000ece = 0x0;
    *(uint8_t*)0x600000000ecd = 0x0;
    *(uint8_t*)0x600000000ecc = 0x0;
    *(uint8_t*)0x600000000ecb = 0x0;
    *(uint8_t*)0x600000000eca = 0x0;
    *(uint8_t*)0x600000000ec9 = 0x0;
    *(uint8_t*)0x600000000ec8 = 0x0;
    *(uint8_t*)0x600000000ec7 = 0x0;
    *(uint8_t*)0x600000000ec6 = 0x0;
    *(uint8_t*)0x600000000ec5 = 0x0;
    *(uint8_t*)0x600000000ec4 = 0x0;
    *(uint8_t*)0x600000000ec3 = 0x0;
    *(uint8_t*)0x600000000ec2 = 0x0;
    *(uint8_t*)0x600000000ec1 = 0x0;
    *(uint128_t*)0x600000000ec0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990d950;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000000edf = 0x0;
    *(uint8_t*)0x600000000ede = 0x0;
    *(uint8_t*)0x600000000edd = 0x0;
    *(uint8_t*)0x600000000edc = 0x0;
    *(uint8_t*)0x600000000edb = 0x0;
    *(uint8_t*)0x600000000eda = 0x0;
    *(uint8_t*)0x600000000ed9 = 0x0;
    *(uint8_t*)0x600000000ed8 = 0x0;
    *(uint8_t*)0x600000000ed7 = 0x0;
    *(uint8_t*)0x600000000ed6 = 0x0;
    *(uint8_t*)0x600000000ed5 = 0x0;
    *(uint8_t*)0x600000000ed4 = 0x0;
    *(uint8_t*)0x600000000ed3 = 0x0;
    *(uint8_t*)0x600000000ed2 = 0x0;
    *(uint8_t*)0x600000000ed1 = 0x0;
    *(uint128_t*)0x600000000ed0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000000eef = 0x0;
    *(uint8_t*)0x600000000eee = 0x0;
    *(uint8_t*)0x600000000eed = 0x0;
    *(uint8_t*)0x600000000eec = 0x0;
    *(uint8_t*)0x600000000eeb = 0x0;
    *(uint8_t*)0x600000000eea = 0x0;
    *(uint8_t*)0x600000000ee9 = 0x0;
    *(uint8_t*)0x600000000ee8 = 0x0;
    *(uint8_t*)0x600000000ee7 = 0x0;
    *(uint8_t*)0x600000000ee6 = 0x0;
    *(uint8_t*)0x600000000ee5 = 0x0;
    *(uint8_t*)0x600000000ee4 = 0x0;
    *(uint8_t*)0x600000000ee3 = 0x0;
    *(uint8_t*)0x600000000ee2 = 0x0;
    *(uint8_t*)0x600000000ee1 = 0x0;
    *(uint128_t*)0x600000000ee0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000000eff = 0x0;
    *(uint8_t*)0x600000000efe = 0x0;
    *(uint8_t*)0x600000000efd = 0x0;
    *(uint8_t*)0x600000000efc = 0x0;
    *(uint8_t*)0x600000000efb = 0x0;
    *(uint8_t*)0x600000000efa = 0x0;
    *(uint8_t*)0x600000000ef9 = 0x0;
    *(uint8_t*)0x600000000ef8 = 0x0;
    *(uint8_t*)0x600000000ef7 = 0x0;
    *(uint8_t*)0x600000000ef6 = 0x0;
    *(uint8_t*)0x600000000ef5 = 0x0;
    *(uint8_t*)0x600000000ef4 = 0x0;
    *(uint8_t*)0x600000000ef3 = 0x0;
    *(uint8_t*)0x600000000ef2 = 0x0;
    *(uint8_t*)0x600000000ef1 = 0x0;
    *(uint128_t*)0x600000000ef0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000000f0f = 0x0;
    *(uint8_t*)0x600000000f0e = 0x0;
    *(uint8_t*)0x600000000f0d = 0x0;
    *(uint8_t*)0x600000000f0c = 0x0;
    *(uint8_t*)0x600000000f0b = 0x0;
    *(uint8_t*)0x600000000f0a = 0x0;
    *(uint8_t*)0x600000000f09 = 0x0;
    *(uint8_t*)0x600000000f08 = 0x0;
    *(uint8_t*)0x600000000f07 = 0x0;
    *(uint8_t*)0x600000000f06 = 0x0;
    *(uint8_t*)0x600000000f05 = 0x0;
    *(uint8_t*)0x600000000f04 = 0x0;
    *(uint8_t*)0x600000000f03 = 0x0;
    *(uint8_t*)0x600000000f02 = 0x0;
    *(uint8_t*)0x600000000f01 = 0x0;
    *(uint128_t*)0x600000000f00 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000000f1f = 0x0;
    *(uint8_t*)0x600000000f1e = 0x0;
    *(uint8_t*)0x600000000f1d = 0x0;
    *(uint8_t*)0x600000000f1c = 0x0;
    *(uint8_t*)0x600000000f1b = 0x0;
    *(uint8_t*)0x600000000f1a = 0x0;
    *(uint8_t*)0x600000000f19 = 0x0;
    *(uint8_t*)0x600000000f18 = 0x0;
    *(uint8_t*)0x600000000f17 = 0x0;
    *(uint8_t*)0x600000000f16 = 0x0;
    *(uint8_t*)0x600000000f15 = 0x0;
    *(uint8_t*)0x600000000f14 = 0x0;
    *(uint8_t*)0x600000000f13 = 0x0;
    *(uint8_t*)0x600000000f12 = 0x0;
    *(uint8_t*)0x600000000f11 = 0x0;
    *(uint128_t*)0x600000000f10 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000000f2f = 0x0;
    *(uint8_t*)0x600000000f2e = 0x0;
    *(uint8_t*)0x600000000f2d = 0x0;
    *(uint8_t*)0x600000000f2c = 0x0;
    *(uint8_t*)0x600000000f2b = 0x0;
    *(uint8_t*)0x600000000f2a = 0x0;
    *(uint8_t*)0x600000000f29 = 0x0;
    *(uint8_t*)0x600000000f28 = 0x0;
    *(uint8_t*)0x600000000f27 = 0x0;
    *(uint8_t*)0x600000000f26 = 0x0;
    *(uint8_t*)0x600000000f25 = 0x0;
    *(uint8_t*)0x600000000f24 = 0x0;
    *(uint8_t*)0x600000000f23 = 0x0;
    *(uint8_t*)0x600000000f22 = 0x0;
    *(uint8_t*)0x600000000f21 = 0x0;
    *(uint128_t*)0x600000000f20 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000000f3f = 0x0;
    *(uint8_t*)0x600000000f3e = 0x0;
    *(uint8_t*)0x600000000f3d = 0x0;
    *(uint8_t*)0x600000000f3c = 0x0;
    *(uint8_t*)0x600000000f3b = 0x0;
    *(uint8_t*)0x600000000f3a = 0x0;
    *(uint8_t*)0x600000000f39 = 0x0;
    *(uint8_t*)0x600000000f38 = 0x0;
    *(uint8_t*)0x600000000f37 = 0x0;
    *(uint8_t*)0x600000000f36 = 0x0;
    *(uint8_t*)0x600000000f35 = 0x0;
    *(uint8_t*)0x600000000f34 = 0x0;
    *(uint8_t*)0x600000000f33 = 0x0;
    *(uint8_t*)0x600000000f32 = 0x0;
    *(uint8_t*)0x600000000f31 = 0x0;
    *(uint128_t*)0x600000000f30 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000000f4f = 0x0;
    *(uint8_t*)0x600000000f4e = 0x0;
    *(uint8_t*)0x600000000f4d = 0x0;
    *(uint8_t*)0x600000000f4c = 0x0;
    *(uint8_t*)0x600000000f4b = 0x0;
    *(uint8_t*)0x600000000f4a = 0x0;
    *(uint8_t*)0x600000000f49 = 0x0;
    *(uint8_t*)0x600000000f48 = 0x0;
    *(uint8_t*)0x600000000f47 = 0x0;
    *(uint8_t*)0x600000000f46 = 0x0;
    *(uint8_t*)0x600000000f45 = 0x0;
    *(uint8_t*)0x600000000f44 = 0x0;
    *(uint8_t*)0x600000000f43 = 0x0;
    *(uint8_t*)0x600000000f42 = 0x0;
    *(uint8_t*)0x600000000f41 = 0x0;
    *(uint128_t*)0x600000000f40 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990d8d0;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000000f5f = 0x0;
    *(uint8_t*)0x600000000f5e = 0x0;
    *(uint8_t*)0x600000000f5d = 0x0;
    *(uint8_t*)0x600000000f5c = 0x0;
    *(uint8_t*)0x600000000f5b = 0x0;
    *(uint8_t*)0x600000000f5a = 0x0;
    *(uint8_t*)0x600000000f59 = 0x0;
    *(uint8_t*)0x600000000f58 = 0x0;
    *(uint8_t*)0x600000000f57 = 0x0;
    *(uint8_t*)0x600000000f56 = 0x0;
    *(uint8_t*)0x600000000f55 = 0x0;
    *(uint8_t*)0x600000000f54 = 0x0;
    *(uint8_t*)0x600000000f53 = 0x0;
    *(uint8_t*)0x600000000f52 = 0x0;
    *(uint8_t*)0x600000000f51 = 0x0;
    *(uint128_t*)0x600000000f50 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000000f6f = 0x0;
    *(uint8_t*)0x600000000f6e = 0x0;
    *(uint8_t*)0x600000000f6d = 0x0;
    *(uint8_t*)0x600000000f6c = 0x0;
    *(uint8_t*)0x600000000f6b = 0x0;
    *(uint8_t*)0x600000000f6a = 0x0;
    *(uint8_t*)0x600000000f69 = 0x0;
    *(uint8_t*)0x600000000f68 = 0x0;
    *(uint8_t*)0x600000000f67 = 0x0;
    *(uint8_t*)0x600000000f66 = 0x0;
    *(uint8_t*)0x600000000f65 = 0x0;
    *(uint8_t*)0x600000000f64 = 0x0;
    *(uint8_t*)0x600000000f63 = 0x0;
    *(uint8_t*)0x600000000f62 = 0x0;
    *(uint8_t*)0x600000000f61 = 0x0;
    *(uint128_t*)0x600000000f60 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000000f7f = 0x0;
    *(uint8_t*)0x600000000f7e = 0x0;
    *(uint8_t*)0x600000000f7d = 0x0;
    *(uint8_t*)0x600000000f7c = 0x0;
    *(uint8_t*)0x600000000f7b = 0x0;
    *(uint8_t*)0x600000000f7a = 0x0;
    *(uint8_t*)0x600000000f79 = 0x0;
    *(uint8_t*)0x600000000f78 = 0x0;
    *(uint8_t*)0x600000000f77 = 0x0;
    *(uint8_t*)0x600000000f76 = 0x0;
    *(uint8_t*)0x600000000f75 = 0x0;
    *(uint8_t*)0x600000000f74 = 0x0;
    *(uint8_t*)0x600000000f73 = 0x0;
    *(uint8_t*)0x600000000f72 = 0x0;
    *(uint8_t*)0x600000000f71 = 0x0;
    *(uint128_t*)0x600000000f70 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000000f8f = 0x0;
    *(uint8_t*)0x600000000f8e = 0x0;
    *(uint8_t*)0x600000000f8d = 0x0;
    *(uint8_t*)0x600000000f8c = 0x0;
    *(uint8_t*)0x600000000f8b = 0x0;
    *(uint8_t*)0x600000000f8a = 0x0;
    *(uint8_t*)0x600000000f89 = 0x0;
    *(uint8_t*)0x600000000f88 = 0x0;
    *(uint8_t*)0x600000000f87 = 0x0;
    *(uint8_t*)0x600000000f86 = 0x0;
    *(uint8_t*)0x600000000f85 = 0x0;
    *(uint8_t*)0x600000000f84 = 0x0;
    *(uint8_t*)0x600000000f83 = 0x0;
    *(uint8_t*)0x600000000f82 = 0x0;
    *(uint8_t*)0x600000000f81 = 0x0;
    *(uint128_t*)0x600000000f80 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000000f9f = 0x0;
    *(uint8_t*)0x600000000f9e = 0x0;
    *(uint8_t*)0x600000000f9d = 0x0;
    *(uint8_t*)0x600000000f9c = 0x0;
    *(uint8_t*)0x600000000f9b = 0x0;
    *(uint8_t*)0x600000000f9a = 0x0;
    *(uint8_t*)0x600000000f99 = 0x0;
    *(uint8_t*)0x600000000f98 = 0x0;
    *(uint8_t*)0x600000000f97 = 0x0;
    *(uint8_t*)0x600000000f96 = 0x0;
    *(uint8_t*)0x600000000f95 = 0x0;
    *(uint8_t*)0x600000000f94 = 0x0;
    *(uint8_t*)0x600000000f93 = 0x0;
    *(uint8_t*)0x600000000f92 = 0x0;
    *(uint8_t*)0x600000000f91 = 0x0;
    *(uint128_t*)0x600000000f90 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000000faf = 0x0;
    *(uint8_t*)0x600000000fae = 0x0;
    *(uint8_t*)0x600000000fad = 0x0;
    *(uint8_t*)0x600000000fac = 0x0;
    *(uint8_t*)0x600000000fab = 0x0;
    *(uint8_t*)0x600000000faa = 0x0;
    *(uint8_t*)0x600000000fa9 = 0x0;
    *(uint8_t*)0x600000000fa8 = 0x0;
    *(uint8_t*)0x600000000fa7 = 0x0;
    *(uint8_t*)0x600000000fa6 = 0x0;
    *(uint8_t*)0x600000000fa5 = 0x0;
    *(uint8_t*)0x600000000fa4 = 0x0;
    *(uint8_t*)0x600000000fa3 = 0x0;
    *(uint8_t*)0x600000000fa2 = 0x0;
    *(uint8_t*)0x600000000fa1 = 0x0;
    *(uint128_t*)0x600000000fa0 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000000fbf = 0x0;
    *(uint8_t*)0x600000000fbe = 0x0;
    *(uint8_t*)0x600000000fbd = 0x0;
    *(uint8_t*)0x600000000fbc = 0x0;
    *(uint8_t*)0x600000000fbb = 0x0;
    *(uint8_t*)0x600000000fba = 0x0;
    *(uint8_t*)0x600000000fb9 = 0x0;
    *(uint8_t*)0x600000000fb8 = 0x0;
    *(uint8_t*)0x600000000fb7 = 0x0;
    *(uint8_t*)0x600000000fb6 = 0x0;
    *(uint8_t*)0x600000000fb5 = 0x0;
    *(uint8_t*)0x600000000fb4 = 0x0;
    *(uint8_t*)0x600000000fb3 = 0x0;
    *(uint8_t*)0x600000000fb2 = 0x0;
    *(uint8_t*)0x600000000fb1 = 0x0;
    *(uint128_t*)0x600000000fb0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000000fcf = 0x0;
    *(uint8_t*)0x600000000fce = 0x0;
    *(uint8_t*)0x600000000fcd = 0x0;
    *(uint8_t*)0x600000000fcc = 0x0;
    *(uint8_t*)0x600000000fcb = 0x0;
    *(uint8_t*)0x600000000fca = 0x0;
    *(uint8_t*)0x600000000fc9 = 0x0;
    *(uint8_t*)0x600000000fc8 = 0x0;
    *(uint8_t*)0x600000000fc7 = 0x0;
    *(uint8_t*)0x600000000fc6 = 0x0;
    *(uint8_t*)0x600000000fc5 = 0x0;
    *(uint8_t*)0x600000000fc4 = 0x0;
    *(uint8_t*)0x600000000fc3 = 0x0;
    *(uint8_t*)0x600000000fc2 = 0x0;
    *(uint8_t*)0x600000000fc1 = 0x0;
    *(uint128_t*)0x600000000fc0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990d850;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000000fdf = 0x0;
    *(uint8_t*)0x600000000fde = 0x0;
    *(uint8_t*)0x600000000fdd = 0x0;
    *(uint8_t*)0x600000000fdc = 0x0;
    *(uint8_t*)0x600000000fdb = 0x0;
    *(uint8_t*)0x600000000fda = 0x0;
    *(uint8_t*)0x600000000fd9 = 0x0;
    *(uint8_t*)0x600000000fd8 = 0x0;
    *(uint8_t*)0x600000000fd7 = 0x0;
    *(uint8_t*)0x600000000fd6 = 0x0;
    *(uint8_t*)0x600000000fd5 = 0x0;
    *(uint8_t*)0x600000000fd4 = 0x0;
    *(uint8_t*)0x600000000fd3 = 0x0;
    *(uint8_t*)0x600000000fd2 = 0x0;
    *(uint8_t*)0x600000000fd1 = 0x0;
    *(uint128_t*)0x600000000fd0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000000fef = 0x0;
    *(uint8_t*)0x600000000fee = 0x0;
    *(uint8_t*)0x600000000fed = 0x0;
    *(uint8_t*)0x600000000fec = 0x0;
    *(uint8_t*)0x600000000feb = 0x0;
    *(uint8_t*)0x600000000fea = 0x0;
    *(uint8_t*)0x600000000fe9 = 0x0;
    *(uint8_t*)0x600000000fe8 = 0x0;
    *(uint8_t*)0x600000000fe7 = 0x0;
    *(uint8_t*)0x600000000fe6 = 0x0;
    *(uint8_t*)0x600000000fe5 = 0x0;
    *(uint8_t*)0x600000000fe4 = 0x0;
    *(uint8_t*)0x600000000fe3 = 0x0;
    *(uint8_t*)0x600000000fe2 = 0x0;
    *(uint8_t*)0x600000000fe1 = 0x0;
    *(uint128_t*)0x600000000fe0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000000fff = 0x0;
    *(uint8_t*)0x600000000ffe = 0x0;
    *(uint8_t*)0x600000000ffd = 0x0;
    *(uint8_t*)0x600000000ffc = 0x0;
    *(uint8_t*)0x600000000ffb = 0x0;
    *(uint8_t*)0x600000000ffa = 0x0;
    *(uint8_t*)0x600000000ff9 = 0x0;
    *(uint8_t*)0x600000000ff8 = 0x0;
    *(uint8_t*)0x600000000ff7 = 0x0;
    *(uint8_t*)0x600000000ff6 = 0x0;
    *(uint8_t*)0x600000000ff5 = 0x0;
    *(uint8_t*)0x600000000ff4 = 0x0;
    *(uint8_t*)0x600000000ff3 = 0x0;
    *(uint8_t*)0x600000000ff2 = 0x0;
    *(uint8_t*)0x600000000ff1 = 0x0;
    *(uint128_t*)0x600000000ff0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000100f = 0x0;
    *(uint8_t*)0x60000000100e = 0x0;
    *(uint8_t*)0x60000000100d = 0x0;
    *(uint8_t*)0x60000000100c = 0x0;
    *(uint8_t*)0x60000000100b = 0x0;
    *(uint8_t*)0x60000000100a = 0x0;
    *(uint8_t*)0x600000001009 = 0x0;
    *(uint8_t*)0x600000001008 = 0x0;
    *(uint8_t*)0x600000001007 = 0x0;
    *(uint8_t*)0x600000001006 = 0x0;
    *(uint8_t*)0x600000001005 = 0x0;
    *(uint8_t*)0x600000001004 = 0x0;
    *(uint8_t*)0x600000001003 = 0x0;
    *(uint8_t*)0x600000001002 = 0x0;
    *(uint8_t*)0x600000001001 = 0x0;
    *(uint128_t*)0x600000001000 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000101f = 0x0;
    *(uint8_t*)0x60000000101e = 0x0;
    *(uint8_t*)0x60000000101d = 0x0;
    *(uint8_t*)0x60000000101c = 0x0;
    *(uint8_t*)0x60000000101b = 0x0;
    *(uint8_t*)0x60000000101a = 0x0;
    *(uint8_t*)0x600000001019 = 0x0;
    *(uint8_t*)0x600000001018 = 0x0;
    *(uint8_t*)0x600000001017 = 0x0;
    *(uint8_t*)0x600000001016 = 0x0;
    *(uint8_t*)0x600000001015 = 0x0;
    *(uint8_t*)0x600000001014 = 0x0;
    *(uint8_t*)0x600000001013 = 0x0;
    *(uint8_t*)0x600000001012 = 0x0;
    *(uint8_t*)0x600000001011 = 0x0;
    *(uint128_t*)0x600000001010 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000102f = 0x0;
    *(uint8_t*)0x60000000102e = 0x0;
    *(uint8_t*)0x60000000102d = 0x0;
    *(uint8_t*)0x60000000102c = 0x0;
    *(uint8_t*)0x60000000102b = 0x0;
    *(uint8_t*)0x60000000102a = 0x0;
    *(uint8_t*)0x600000001029 = 0x0;
    *(uint8_t*)0x600000001028 = 0x0;
    *(uint8_t*)0x600000001027 = 0x0;
    *(uint8_t*)0x600000001026 = 0x0;
    *(uint8_t*)0x600000001025 = 0x0;
    *(uint8_t*)0x600000001024 = 0x0;
    *(uint8_t*)0x600000001023 = 0x0;
    *(uint8_t*)0x600000001022 = 0x0;
    *(uint8_t*)0x600000001021 = 0x0;
    *(uint128_t*)0x600000001020 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000103f = 0x0;
    *(uint8_t*)0x60000000103e = 0x0;
    *(uint8_t*)0x60000000103d = 0x0;
    *(uint8_t*)0x60000000103c = 0x0;
    *(uint8_t*)0x60000000103b = 0x0;
    *(uint8_t*)0x60000000103a = 0x0;
    *(uint8_t*)0x600000001039 = 0x0;
    *(uint8_t*)0x600000001038 = 0x0;
    *(uint8_t*)0x600000001037 = 0x0;
    *(uint8_t*)0x600000001036 = 0x0;
    *(uint8_t*)0x600000001035 = 0x0;
    *(uint8_t*)0x600000001034 = 0x0;
    *(uint8_t*)0x600000001033 = 0x0;
    *(uint8_t*)0x600000001032 = 0x0;
    *(uint8_t*)0x600000001031 = 0x0;
    *(uint128_t*)0x600000001030 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x60000000104f = 0x0;
    *(uint8_t*)0x60000000104e = 0x0;
    *(uint8_t*)0x60000000104d = 0x0;
    *(uint8_t*)0x60000000104c = 0x0;
    *(uint8_t*)0x60000000104b = 0x0;
    *(uint8_t*)0x60000000104a = 0x0;
    *(uint8_t*)0x600000001049 = 0x0;
    *(uint8_t*)0x600000001048 = 0x0;
    *(uint8_t*)0x600000001047 = 0x0;
    *(uint8_t*)0x600000001046 = 0x0;
    *(uint8_t*)0x600000001045 = 0x0;
    *(uint8_t*)0x600000001044 = 0x0;
    *(uint8_t*)0x600000001043 = 0x0;
    *(uint8_t*)0x600000001042 = 0x0;
    *(uint8_t*)0x600000001041 = 0x0;
    *(uint128_t*)0x600000001040 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990d7d0;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x60000000105f = 0x0;
    *(uint8_t*)0x60000000105e = 0x0;
    *(uint8_t*)0x60000000105d = 0x0;
    *(uint8_t*)0x60000000105c = 0x0;
    *(uint8_t*)0x60000000105b = 0x0;
    *(uint8_t*)0x60000000105a = 0x0;
    *(uint8_t*)0x600000001059 = 0x0;
    *(uint8_t*)0x600000001058 = 0x0;
    *(uint8_t*)0x600000001057 = 0x0;
    *(uint8_t*)0x600000001056 = 0x0;
    *(uint8_t*)0x600000001055 = 0x0;
    *(uint8_t*)0x600000001054 = 0x0;
    *(uint8_t*)0x600000001053 = 0x0;
    *(uint8_t*)0x600000001052 = 0x0;
    *(uint8_t*)0x600000001051 = 0x0;
    *(uint128_t*)0x600000001050 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x60000000106f = 0x0;
    *(uint8_t*)0x60000000106e = 0x0;
    *(uint8_t*)0x60000000106d = 0x0;
    *(uint8_t*)0x60000000106c = 0x0;
    *(uint8_t*)0x60000000106b = 0x0;
    *(uint8_t*)0x60000000106a = 0x0;
    *(uint8_t*)0x600000001069 = 0x0;
    *(uint8_t*)0x600000001068 = 0x0;
    *(uint8_t*)0x600000001067 = 0x0;
    *(uint8_t*)0x600000001066 = 0x0;
    *(uint8_t*)0x600000001065 = 0x0;
    *(uint8_t*)0x600000001064 = 0x0;
    *(uint8_t*)0x600000001063 = 0x0;
    *(uint8_t*)0x600000001062 = 0x0;
    *(uint8_t*)0x600000001061 = 0x0;
    *(uint128_t*)0x600000001060 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x60000000107f = 0x0;
    *(uint8_t*)0x60000000107e = 0x0;
    *(uint8_t*)0x60000000107d = 0x0;
    *(uint8_t*)0x60000000107c = 0x0;
    *(uint8_t*)0x60000000107b = 0x0;
    *(uint8_t*)0x60000000107a = 0x0;
    *(uint8_t*)0x600000001079 = 0x0;
    *(uint8_t*)0x600000001078 = 0x0;
    *(uint8_t*)0x600000001077 = 0x0;
    *(uint8_t*)0x600000001076 = 0x0;
    *(uint8_t*)0x600000001075 = 0x0;
    *(uint8_t*)0x600000001074 = 0x0;
    *(uint8_t*)0x600000001073 = 0x0;
    *(uint8_t*)0x600000001072 = 0x0;
    *(uint8_t*)0x600000001071 = 0x0;
    *(uint128_t*)0x600000001070 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000108f = 0x0;
    *(uint8_t*)0x60000000108e = 0x0;
    *(uint8_t*)0x60000000108d = 0x0;
    *(uint8_t*)0x60000000108c = 0x0;
    *(uint8_t*)0x60000000108b = 0x0;
    *(uint8_t*)0x60000000108a = 0x0;
    *(uint8_t*)0x600000001089 = 0x0;
    *(uint8_t*)0x600000001088 = 0x0;
    *(uint8_t*)0x600000001087 = 0x0;
    *(uint8_t*)0x600000001086 = 0x0;
    *(uint8_t*)0x600000001085 = 0x0;
    *(uint8_t*)0x600000001084 = 0x0;
    *(uint8_t*)0x600000001083 = 0x0;
    *(uint8_t*)0x600000001082 = 0x0;
    *(uint8_t*)0x600000001081 = 0x0;
    *(uint128_t*)0x600000001080 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000109f = 0x0;
    *(uint8_t*)0x60000000109e = 0x0;
    *(uint8_t*)0x60000000109d = 0x0;
    *(uint8_t*)0x60000000109c = 0x0;
    *(uint8_t*)0x60000000109b = 0x0;
    *(uint8_t*)0x60000000109a = 0x0;
    *(uint8_t*)0x600000001099 = 0x0;
    *(uint8_t*)0x600000001098 = 0x0;
    *(uint8_t*)0x600000001097 = 0x0;
    *(uint8_t*)0x600000001096 = 0x0;
    *(uint8_t*)0x600000001095 = 0x0;
    *(uint8_t*)0x600000001094 = 0x0;
    *(uint8_t*)0x600000001093 = 0x0;
    *(uint8_t*)0x600000001092 = 0x0;
    *(uint8_t*)0x600000001091 = 0x0;
    *(uint128_t*)0x600000001090 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x6000000010af = 0x0;
    *(uint8_t*)0x6000000010ae = 0x0;
    *(uint8_t*)0x6000000010ad = 0x0;
    *(uint8_t*)0x6000000010ac = 0x0;
    *(uint8_t*)0x6000000010ab = 0x0;
    *(uint8_t*)0x6000000010aa = 0x0;
    *(uint8_t*)0x6000000010a9 = 0x0;
    *(uint8_t*)0x6000000010a8 = 0x0;
    *(uint8_t*)0x6000000010a7 = 0x0;
    *(uint8_t*)0x6000000010a6 = 0x0;
    *(uint8_t*)0x6000000010a5 = 0x0;
    *(uint8_t*)0x6000000010a4 = 0x0;
    *(uint8_t*)0x6000000010a3 = 0x0;
    *(uint8_t*)0x6000000010a2 = 0x0;
    *(uint8_t*)0x6000000010a1 = 0x0;
    *(uint128_t*)0x6000000010a0 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x6000000010bf = 0x0;
    *(uint8_t*)0x6000000010be = 0x0;
    *(uint8_t*)0x6000000010bd = 0x0;
    *(uint8_t*)0x6000000010bc = 0x0;
    *(uint8_t*)0x6000000010bb = 0x0;
    *(uint8_t*)0x6000000010ba = 0x0;
    *(uint8_t*)0x6000000010b9 = 0x0;
    *(uint8_t*)0x6000000010b8 = 0x0;
    *(uint8_t*)0x6000000010b7 = 0x0;
    *(uint8_t*)0x6000000010b6 = 0x0;
    *(uint8_t*)0x6000000010b5 = 0x0;
    *(uint8_t*)0x6000000010b4 = 0x0;
    *(uint8_t*)0x6000000010b3 = 0x0;
    *(uint8_t*)0x6000000010b2 = 0x0;
    *(uint8_t*)0x6000000010b1 = 0x0;
    *(uint128_t*)0x6000000010b0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x6000000010cf = 0x0;
    *(uint8_t*)0x6000000010ce = 0x0;
    *(uint8_t*)0x6000000010cd = 0x0;
    *(uint8_t*)0x6000000010cc = 0x0;
    *(uint8_t*)0x6000000010cb = 0x0;
    *(uint8_t*)0x6000000010ca = 0x0;
    *(uint8_t*)0x6000000010c9 = 0x0;
    *(uint8_t*)0x6000000010c8 = 0x0;
    *(uint8_t*)0x6000000010c7 = 0x0;
    *(uint8_t*)0x6000000010c6 = 0x0;
    *(uint8_t*)0x6000000010c5 = 0x0;
    *(uint8_t*)0x6000000010c4 = 0x0;
    *(uint8_t*)0x6000000010c3 = 0x0;
    *(uint8_t*)0x6000000010c2 = 0x0;
    *(uint8_t*)0x6000000010c1 = 0x0;
    *(uint128_t*)0x6000000010c0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990d750;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x6000000010df = 0x0;
    *(uint8_t*)0x6000000010de = 0x0;
    *(uint8_t*)0x6000000010dd = 0x0;
    *(uint8_t*)0x6000000010dc = 0x0;
    *(uint8_t*)0x6000000010db = 0x0;
    *(uint8_t*)0x6000000010da = 0x0;
    *(uint8_t*)0x6000000010d9 = 0x0;
    *(uint8_t*)0x6000000010d8 = 0x0;
    *(uint8_t*)0x6000000010d7 = 0x0;
    *(uint8_t*)0x6000000010d6 = 0x0;
    *(uint8_t*)0x6000000010d5 = 0x0;
    *(uint8_t*)0x6000000010d4 = 0x0;
    *(uint8_t*)0x6000000010d3 = 0x0;
    *(uint8_t*)0x6000000010d2 = 0x0;
    *(uint8_t*)0x6000000010d1 = 0x0;
    *(uint128_t*)0x6000000010d0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x6000000010ef = 0x0;
    *(uint8_t*)0x6000000010ee = 0x0;
    *(uint8_t*)0x6000000010ed = 0x0;
    *(uint8_t*)0x6000000010ec = 0x0;
    *(uint8_t*)0x6000000010eb = 0x0;
    *(uint8_t*)0x6000000010ea = 0x0;
    *(uint8_t*)0x6000000010e9 = 0x0;
    *(uint8_t*)0x6000000010e8 = 0x0;
    *(uint8_t*)0x6000000010e7 = 0x0;
    *(uint8_t*)0x6000000010e6 = 0x0;
    *(uint8_t*)0x6000000010e5 = 0x0;
    *(uint8_t*)0x6000000010e4 = 0x0;
    *(uint8_t*)0x6000000010e3 = 0x0;
    *(uint8_t*)0x6000000010e2 = 0x0;
    *(uint8_t*)0x6000000010e1 = 0x0;
    *(uint128_t*)0x6000000010e0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x6000000010ff = 0x0;
    *(uint8_t*)0x6000000010fe = 0x0;
    *(uint8_t*)0x6000000010fd = 0x0;
    *(uint8_t*)0x6000000010fc = 0x0;
    *(uint8_t*)0x6000000010fb = 0x0;
    *(uint8_t*)0x6000000010fa = 0x0;
    *(uint8_t*)0x6000000010f9 = 0x0;
    *(uint8_t*)0x6000000010f8 = 0x0;
    *(uint8_t*)0x6000000010f7 = 0x0;
    *(uint8_t*)0x6000000010f6 = 0x0;
    *(uint8_t*)0x6000000010f5 = 0x0;
    *(uint8_t*)0x6000000010f4 = 0x0;
    *(uint8_t*)0x6000000010f3 = 0x0;
    *(uint8_t*)0x6000000010f2 = 0x0;
    *(uint8_t*)0x6000000010f1 = 0x0;
    *(uint128_t*)0x6000000010f0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000110f = 0x0;
    *(uint8_t*)0x60000000110e = 0x0;
    *(uint8_t*)0x60000000110d = 0x0;
    *(uint8_t*)0x60000000110c = 0x0;
    *(uint8_t*)0x60000000110b = 0x0;
    *(uint8_t*)0x60000000110a = 0x0;
    *(uint8_t*)0x600000001109 = 0x0;
    *(uint8_t*)0x600000001108 = 0x0;
    *(uint8_t*)0x600000001107 = 0x0;
    *(uint8_t*)0x600000001106 = 0x0;
    *(uint8_t*)0x600000001105 = 0x0;
    *(uint8_t*)0x600000001104 = 0x0;
    *(uint8_t*)0x600000001103 = 0x0;
    *(uint8_t*)0x600000001102 = 0x0;
    *(uint8_t*)0x600000001101 = 0x0;
    *(uint128_t*)0x600000001100 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000111f = 0x0;
    *(uint8_t*)0x60000000111e = 0x0;
    *(uint8_t*)0x60000000111d = 0x0;
    *(uint8_t*)0x60000000111c = 0x0;
    *(uint8_t*)0x60000000111b = 0x0;
    *(uint8_t*)0x60000000111a = 0x0;
    *(uint8_t*)0x600000001119 = 0x0;
    *(uint8_t*)0x600000001118 = 0x0;
    *(uint8_t*)0x600000001117 = 0x0;
    *(uint8_t*)0x600000001116 = 0x0;
    *(uint8_t*)0x600000001115 = 0x0;
    *(uint8_t*)0x600000001114 = 0x0;
    *(uint8_t*)0x600000001113 = 0x0;
    *(uint8_t*)0x600000001112 = 0x0;
    *(uint8_t*)0x600000001111 = 0x0;
    *(uint128_t*)0x600000001110 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000112f = 0x0;
    *(uint8_t*)0x60000000112e = 0x0;
    *(uint8_t*)0x60000000112d = 0x0;
    *(uint8_t*)0x60000000112c = 0x0;
    *(uint8_t*)0x60000000112b = 0x0;
    *(uint8_t*)0x60000000112a = 0x0;
    *(uint8_t*)0x600000001129 = 0x0;
    *(uint8_t*)0x600000001128 = 0x0;
    *(uint8_t*)0x600000001127 = 0x0;
    *(uint8_t*)0x600000001126 = 0x0;
    *(uint8_t*)0x600000001125 = 0x0;
    *(uint8_t*)0x600000001124 = 0x0;
    *(uint8_t*)0x600000001123 = 0x0;
    *(uint8_t*)0x600000001122 = 0x0;
    *(uint8_t*)0x600000001121 = 0x0;
    *(uint128_t*)0x600000001120 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000113f = 0x0;
    *(uint8_t*)0x60000000113e = 0x0;
    *(uint8_t*)0x60000000113d = 0x0;
    *(uint8_t*)0x60000000113c = 0x0;
    *(uint8_t*)0x60000000113b = 0x0;
    *(uint8_t*)0x60000000113a = 0x0;
    *(uint8_t*)0x600000001139 = 0x0;
    *(uint8_t*)0x600000001138 = 0x0;
    *(uint8_t*)0x600000001137 = 0x0;
    *(uint8_t*)0x600000001136 = 0x0;
    *(uint8_t*)0x600000001135 = 0x0;
    *(uint8_t*)0x600000001134 = 0x0;
    *(uint8_t*)0x600000001133 = 0x0;
    *(uint8_t*)0x600000001132 = 0x0;
    *(uint8_t*)0x600000001131 = 0x0;
    *(uint128_t*)0x600000001130 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x60000000114f = 0x0;
    *(uint8_t*)0x60000000114e = 0x0;
    *(uint8_t*)0x60000000114d = 0x0;
    *(uint8_t*)0x60000000114c = 0x0;
    *(uint8_t*)0x60000000114b = 0x0;
    *(uint8_t*)0x60000000114a = 0x0;
    *(uint8_t*)0x600000001149 = 0x0;
    *(uint8_t*)0x600000001148 = 0x0;
    *(uint8_t*)0x600000001147 = 0x0;
    *(uint8_t*)0x600000001146 = 0x0;
    *(uint8_t*)0x600000001145 = 0x0;
    *(uint8_t*)0x600000001144 = 0x0;
    *(uint8_t*)0x600000001143 = 0x0;
    *(uint8_t*)0x600000001142 = 0x0;
    *(uint8_t*)0x600000001141 = 0x0;
    *(uint128_t*)0x600000001140 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990d6d0;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x60000000115f = 0x0;
    *(uint8_t*)0x60000000115e = 0x0;
    *(uint8_t*)0x60000000115d = 0x0;
    *(uint8_t*)0x60000000115c = 0x0;
    *(uint8_t*)0x60000000115b = 0x0;
    *(uint8_t*)0x60000000115a = 0x0;
    *(uint8_t*)0x600000001159 = 0x0;
    *(uint8_t*)0x600000001158 = 0x0;
    *(uint8_t*)0x600000001157 = 0x0;
    *(uint8_t*)0x600000001156 = 0x0;
    *(uint8_t*)0x600000001155 = 0x0;
    *(uint8_t*)0x600000001154 = 0x0;
    *(uint8_t*)0x600000001153 = 0x0;
    *(uint8_t*)0x600000001152 = 0x0;
    *(uint8_t*)0x600000001151 = 0x0;
    *(uint128_t*)0x600000001150 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x60000000116f = 0x0;
    *(uint8_t*)0x60000000116e = 0x0;
    *(uint8_t*)0x60000000116d = 0x0;
    *(uint8_t*)0x60000000116c = 0x0;
    *(uint8_t*)0x60000000116b = 0x0;
    *(uint8_t*)0x60000000116a = 0x0;
    *(uint8_t*)0x600000001169 = 0x0;
    *(uint8_t*)0x600000001168 = 0x0;
    *(uint8_t*)0x600000001167 = 0x0;
    *(uint8_t*)0x600000001166 = 0x0;
    *(uint8_t*)0x600000001165 = 0x0;
    *(uint8_t*)0x600000001164 = 0x0;
    *(uint8_t*)0x600000001163 = 0x0;
    *(uint8_t*)0x600000001162 = 0x0;
    *(uint8_t*)0x600000001161 = 0x0;
    *(uint128_t*)0x600000001160 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x60000000117f = 0x0;
    *(uint8_t*)0x60000000117e = 0x0;
    *(uint8_t*)0x60000000117d = 0x0;
    *(uint8_t*)0x60000000117c = 0x0;
    *(uint8_t*)0x60000000117b = 0x0;
    *(uint8_t*)0x60000000117a = 0x0;
    *(uint8_t*)0x600000001179 = 0x0;
    *(uint8_t*)0x600000001178 = 0x0;
    *(uint8_t*)0x600000001177 = 0x0;
    *(uint8_t*)0x600000001176 = 0x0;
    *(uint8_t*)0x600000001175 = 0x0;
    *(uint8_t*)0x600000001174 = 0x0;
    *(uint8_t*)0x600000001173 = 0x0;
    *(uint8_t*)0x600000001172 = 0x0;
    *(uint8_t*)0x600000001171 = 0x0;
    *(uint128_t*)0x600000001170 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000118f = 0x0;
    *(uint8_t*)0x60000000118e = 0x0;
    *(uint8_t*)0x60000000118d = 0x0;
    *(uint8_t*)0x60000000118c = 0x0;
    *(uint8_t*)0x60000000118b = 0x0;
    *(uint8_t*)0x60000000118a = 0x0;
    *(uint8_t*)0x600000001189 = 0x0;
    *(uint8_t*)0x600000001188 = 0x0;
    *(uint8_t*)0x600000001187 = 0x0;
    *(uint8_t*)0x600000001186 = 0x0;
    *(uint8_t*)0x600000001185 = 0x0;
    *(uint8_t*)0x600000001184 = 0x0;
    *(uint8_t*)0x600000001183 = 0x0;
    *(uint8_t*)0x600000001182 = 0x0;
    *(uint8_t*)0x600000001181 = 0x0;
    *(uint128_t*)0x600000001180 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000119f = 0x0;
    *(uint8_t*)0x60000000119e = 0x0;
    *(uint8_t*)0x60000000119d = 0x0;
    *(uint8_t*)0x60000000119c = 0x0;
    *(uint8_t*)0x60000000119b = 0x0;
    *(uint8_t*)0x60000000119a = 0x0;
    *(uint8_t*)0x600000001199 = 0x0;
    *(uint8_t*)0x600000001198 = 0x0;
    *(uint8_t*)0x600000001197 = 0x0;
    *(uint8_t*)0x600000001196 = 0x0;
    *(uint8_t*)0x600000001195 = 0x0;
    *(uint8_t*)0x600000001194 = 0x0;
    *(uint8_t*)0x600000001193 = 0x0;
    *(uint8_t*)0x600000001192 = 0x0;
    *(uint8_t*)0x600000001191 = 0x0;
    *(uint128_t*)0x600000001190 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x6000000011af = 0x0;
    *(uint8_t*)0x6000000011ae = 0x0;
    *(uint8_t*)0x6000000011ad = 0x0;
    *(uint8_t*)0x6000000011ac = 0x0;
    *(uint8_t*)0x6000000011ab = 0x0;
    *(uint8_t*)0x6000000011aa = 0x0;
    *(uint8_t*)0x6000000011a9 = 0x0;
    *(uint8_t*)0x6000000011a8 = 0x0;
    *(uint8_t*)0x6000000011a7 = 0x0;
    *(uint8_t*)0x6000000011a6 = 0x0;
    *(uint8_t*)0x6000000011a5 = 0x0;
    *(uint8_t*)0x6000000011a4 = 0x0;
    *(uint8_t*)0x6000000011a3 = 0x0;
    *(uint8_t*)0x6000000011a2 = 0x0;
    *(uint8_t*)0x6000000011a1 = 0x0;
    *(uint128_t*)0x6000000011a0 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x6000000011bf = 0x0;
    *(uint8_t*)0x6000000011be = 0x0;
    *(uint8_t*)0x6000000011bd = 0x0;
    *(uint8_t*)0x6000000011bc = 0x0;
    *(uint8_t*)0x6000000011bb = 0x0;
    *(uint8_t*)0x6000000011ba = 0x0;
    *(uint8_t*)0x6000000011b9 = 0x0;
    *(uint8_t*)0x6000000011b8 = 0x0;
    *(uint8_t*)0x6000000011b7 = 0x0;
    *(uint8_t*)0x6000000011b6 = 0x0;
    *(uint8_t*)0x6000000011b5 = 0x0;
    *(uint8_t*)0x6000000011b4 = 0x0;
    *(uint8_t*)0x6000000011b3 = 0x0;
    *(uint8_t*)0x6000000011b2 = 0x0;
    *(uint8_t*)0x6000000011b1 = 0x0;
    *(uint128_t*)0x6000000011b0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x6000000011cf = 0x0;
    *(uint8_t*)0x6000000011ce = 0x0;
    *(uint8_t*)0x6000000011cd = 0x0;
    *(uint8_t*)0x6000000011cc = 0x0;
    *(uint8_t*)0x6000000011cb = 0x0;
    *(uint8_t*)0x6000000011ca = 0x0;
    *(uint8_t*)0x6000000011c9 = 0x0;
    *(uint8_t*)0x6000000011c8 = 0x0;
    *(uint8_t*)0x6000000011c7 = 0x0;
    *(uint8_t*)0x6000000011c6 = 0x0;
    *(uint8_t*)0x6000000011c5 = 0x0;
    *(uint8_t*)0x6000000011c4 = 0x0;
    *(uint8_t*)0x6000000011c3 = 0x0;
    *(uint8_t*)0x6000000011c2 = 0x0;
    *(uint8_t*)0x6000000011c1 = 0x0;
    *(uint128_t*)0x6000000011c0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990d650;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x6000000011df = 0x0;
    *(uint8_t*)0x6000000011de = 0x0;
    *(uint8_t*)0x6000000011dd = 0x0;
    *(uint8_t*)0x6000000011dc = 0x0;
    *(uint8_t*)0x6000000011db = 0x0;
    *(uint8_t*)0x6000000011da = 0x0;
    *(uint8_t*)0x6000000011d9 = 0x0;
    *(uint8_t*)0x6000000011d8 = 0x0;
    *(uint8_t*)0x6000000011d7 = 0x0;
    *(uint8_t*)0x6000000011d6 = 0x0;
    *(uint8_t*)0x6000000011d5 = 0x0;
    *(uint8_t*)0x6000000011d4 = 0x0;
    *(uint8_t*)0x6000000011d3 = 0x0;
    *(uint8_t*)0x6000000011d2 = 0x0;
    *(uint8_t*)0x6000000011d1 = 0x0;
    *(uint128_t*)0x6000000011d0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x6000000011ef = 0x0;
    *(uint8_t*)0x6000000011ee = 0x0;
    *(uint8_t*)0x6000000011ed = 0x0;
    *(uint8_t*)0x6000000011ec = 0x0;
    *(uint8_t*)0x6000000011eb = 0x0;
    *(uint8_t*)0x6000000011ea = 0x0;
    *(uint8_t*)0x6000000011e9 = 0x0;
    *(uint8_t*)0x6000000011e8 = 0x0;
    *(uint8_t*)0x6000000011e7 = 0x0;
    *(uint8_t*)0x6000000011e6 = 0x0;
    *(uint8_t*)0x6000000011e5 = 0x0;
    *(uint8_t*)0x6000000011e4 = 0x0;
    *(uint8_t*)0x6000000011e3 = 0x0;
    *(uint8_t*)0x6000000011e2 = 0x0;
    *(uint8_t*)0x6000000011e1 = 0x0;
    *(uint128_t*)0x6000000011e0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x6000000011ff = 0x0;
    *(uint8_t*)0x6000000011fe = 0x0;
    *(uint8_t*)0x6000000011fd = 0x0;
    *(uint8_t*)0x6000000011fc = 0x0;
    *(uint8_t*)0x6000000011fb = 0x0;
    *(uint8_t*)0x6000000011fa = 0x0;
    *(uint8_t*)0x6000000011f9 = 0x0;
    *(uint8_t*)0x6000000011f8 = 0x0;
    *(uint8_t*)0x6000000011f7 = 0x0;
    *(uint8_t*)0x6000000011f6 = 0x0;
    *(uint8_t*)0x6000000011f5 = 0x0;
    *(uint8_t*)0x6000000011f4 = 0x0;
    *(uint8_t*)0x6000000011f3 = 0x0;
    *(uint8_t*)0x6000000011f2 = 0x0;
    *(uint8_t*)0x6000000011f1 = 0x0;
    *(uint128_t*)0x6000000011f0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000120f = 0x0;
    *(uint8_t*)0x60000000120e = 0x0;
    *(uint8_t*)0x60000000120d = 0x0;
    *(uint8_t*)0x60000000120c = 0x0;
    *(uint8_t*)0x60000000120b = 0x0;
    *(uint8_t*)0x60000000120a = 0x0;
    *(uint8_t*)0x600000001209 = 0x0;
    *(uint8_t*)0x600000001208 = 0x0;
    *(uint8_t*)0x600000001207 = 0x0;
    *(uint8_t*)0x600000001206 = 0x0;
    *(uint8_t*)0x600000001205 = 0x0;
    *(uint8_t*)0x600000001204 = 0x0;
    *(uint8_t*)0x600000001203 = 0x0;
    *(uint8_t*)0x600000001202 = 0x0;
    *(uint8_t*)0x600000001201 = 0x0;
    *(uint128_t*)0x600000001200 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000121f = 0x0;
    *(uint8_t*)0x60000000121e = 0x0;
    *(uint8_t*)0x60000000121d = 0x0;
    *(uint8_t*)0x60000000121c = 0x0;
    *(uint8_t*)0x60000000121b = 0x0;
    *(uint8_t*)0x60000000121a = 0x0;
    *(uint8_t*)0x600000001219 = 0x0;
    *(uint8_t*)0x600000001218 = 0x0;
    *(uint8_t*)0x600000001217 = 0x0;
    *(uint8_t*)0x600000001216 = 0x0;
    *(uint8_t*)0x600000001215 = 0x0;
    *(uint8_t*)0x600000001214 = 0x0;
    *(uint8_t*)0x600000001213 = 0x0;
    *(uint8_t*)0x600000001212 = 0x0;
    *(uint8_t*)0x600000001211 = 0x0;
    *(uint128_t*)0x600000001210 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000122f = 0x0;
    *(uint8_t*)0x60000000122e = 0x0;
    *(uint8_t*)0x60000000122d = 0x0;
    *(uint8_t*)0x60000000122c = 0x0;
    *(uint8_t*)0x60000000122b = 0x0;
    *(uint8_t*)0x60000000122a = 0x0;
    *(uint8_t*)0x600000001229 = 0x0;
    *(uint8_t*)0x600000001228 = 0x0;
    *(uint8_t*)0x600000001227 = 0x0;
    *(uint8_t*)0x600000001226 = 0x0;
    *(uint8_t*)0x600000001225 = 0x0;
    *(uint8_t*)0x600000001224 = 0x0;
    *(uint8_t*)0x600000001223 = 0x0;
    *(uint8_t*)0x600000001222 = 0x0;
    *(uint8_t*)0x600000001221 = 0x0;
    *(uint128_t*)0x600000001220 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000123f = 0x0;
    *(uint8_t*)0x60000000123e = 0x0;
    *(uint8_t*)0x60000000123d = 0x0;
    *(uint8_t*)0x60000000123c = 0x0;
    *(uint8_t*)0x60000000123b = 0x0;
    *(uint8_t*)0x60000000123a = 0x0;
    *(uint8_t*)0x600000001239 = 0x0;
    *(uint8_t*)0x600000001238 = 0x0;
    *(uint8_t*)0x600000001237 = 0x0;
    *(uint8_t*)0x600000001236 = 0x0;
    *(uint8_t*)0x600000001235 = 0x0;
    *(uint8_t*)0x600000001234 = 0x0;
    *(uint8_t*)0x600000001233 = 0x0;
    *(uint8_t*)0x600000001232 = 0x0;
    *(uint8_t*)0x600000001231 = 0x0;
    *(uint128_t*)0x600000001230 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x60000000124f = 0x0;
    *(uint8_t*)0x60000000124e = 0x0;
    *(uint8_t*)0x60000000124d = 0x0;
    *(uint8_t*)0x60000000124c = 0x0;
    *(uint8_t*)0x60000000124b = 0x0;
    *(uint8_t*)0x60000000124a = 0x0;
    *(uint8_t*)0x600000001249 = 0x0;
    *(uint8_t*)0x600000001248 = 0x0;
    *(uint8_t*)0x600000001247 = 0x0;
    *(uint8_t*)0x600000001246 = 0x0;
    *(uint8_t*)0x600000001245 = 0x0;
    *(uint8_t*)0x600000001244 = 0x0;
    *(uint8_t*)0x600000001243 = 0x0;
    *(uint8_t*)0x600000001242 = 0x0;
    *(uint8_t*)0x600000001241 = 0x0;
    *(uint128_t*)0x600000001240 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990d5d0;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x60000000125f = 0x0;
    *(uint8_t*)0x60000000125e = 0x0;
    *(uint8_t*)0x60000000125d = 0x0;
    *(uint8_t*)0x60000000125c = 0x0;
    *(uint8_t*)0x60000000125b = 0x0;
    *(uint8_t*)0x60000000125a = 0x0;
    *(uint8_t*)0x600000001259 = 0x0;
    *(uint8_t*)0x600000001258 = 0x0;
    *(uint8_t*)0x600000001257 = 0x0;
    *(uint8_t*)0x600000001256 = 0x0;
    *(uint8_t*)0x600000001255 = 0x0;
    *(uint8_t*)0x600000001254 = 0x0;
    *(uint8_t*)0x600000001253 = 0x0;
    *(uint8_t*)0x600000001252 = 0x0;
    *(uint8_t*)0x600000001251 = 0x0;
    *(uint128_t*)0x600000001250 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x60000000126f = 0x0;
    *(uint8_t*)0x60000000126e = 0x0;
    *(uint8_t*)0x60000000126d = 0x0;
    *(uint8_t*)0x60000000126c = 0x0;
    *(uint8_t*)0x60000000126b = 0x0;
    *(uint8_t*)0x60000000126a = 0x0;
    *(uint8_t*)0x600000001269 = 0x0;
    *(uint8_t*)0x600000001268 = 0x0;
    *(uint8_t*)0x600000001267 = 0x0;
    *(uint8_t*)0x600000001266 = 0x0;
    *(uint8_t*)0x600000001265 = 0x0;
    *(uint8_t*)0x600000001264 = 0x0;
    *(uint8_t*)0x600000001263 = 0x0;
    *(uint8_t*)0x600000001262 = 0x0;
    *(uint8_t*)0x600000001261 = 0x0;
    *(uint128_t*)0x600000001260 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x60000000127f = 0x0;
    *(uint8_t*)0x60000000127e = 0x0;
    *(uint8_t*)0x60000000127d = 0x0;
    *(uint8_t*)0x60000000127c = 0x0;
    *(uint8_t*)0x60000000127b = 0x0;
    *(uint8_t*)0x60000000127a = 0x0;
    *(uint8_t*)0x600000001279 = 0x0;
    *(uint8_t*)0x600000001278 = 0x0;
    *(uint8_t*)0x600000001277 = 0x0;
    *(uint8_t*)0x600000001276 = 0x0;
    *(uint8_t*)0x600000001275 = 0x0;
    *(uint8_t*)0x600000001274 = 0x0;
    *(uint8_t*)0x600000001273 = 0x0;
    *(uint8_t*)0x600000001272 = 0x0;
    *(uint8_t*)0x600000001271 = 0x0;
    *(uint128_t*)0x600000001270 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000128f = 0x0;
    *(uint8_t*)0x60000000128e = 0x0;
    *(uint8_t*)0x60000000128d = 0x0;
    *(uint8_t*)0x60000000128c = 0x0;
    *(uint8_t*)0x60000000128b = 0x0;
    *(uint8_t*)0x60000000128a = 0x0;
    *(uint8_t*)0x600000001289 = 0x0;
    *(uint8_t*)0x600000001288 = 0x0;
    *(uint8_t*)0x600000001287 = 0x0;
    *(uint8_t*)0x600000001286 = 0x0;
    *(uint8_t*)0x600000001285 = 0x0;
    *(uint8_t*)0x600000001284 = 0x0;
    *(uint8_t*)0x600000001283 = 0x0;
    *(uint8_t*)0x600000001282 = 0x0;
    *(uint8_t*)0x600000001281 = 0x0;
    *(uint128_t*)0x600000001280 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000129f = 0x0;
    *(uint8_t*)0x60000000129e = 0x0;
    *(uint8_t*)0x60000000129d = 0x0;
    *(uint8_t*)0x60000000129c = 0x0;
    *(uint8_t*)0x60000000129b = 0x0;
    *(uint8_t*)0x60000000129a = 0x0;
    *(uint8_t*)0x600000001299 = 0x0;
    *(uint8_t*)0x600000001298 = 0x0;
    *(uint8_t*)0x600000001297 = 0x0;
    *(uint8_t*)0x600000001296 = 0x0;
    *(uint8_t*)0x600000001295 = 0x0;
    *(uint8_t*)0x600000001294 = 0x0;
    *(uint8_t*)0x600000001293 = 0x0;
    *(uint8_t*)0x600000001292 = 0x0;
    *(uint8_t*)0x600000001291 = 0x0;
    *(uint128_t*)0x600000001290 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x6000000012af = 0x0;
    *(uint8_t*)0x6000000012ae = 0x0;
    *(uint8_t*)0x6000000012ad = 0x0;
    *(uint8_t*)0x6000000012ac = 0x0;
    *(uint8_t*)0x6000000012ab = 0x0;
    *(uint8_t*)0x6000000012aa = 0x0;
    *(uint8_t*)0x6000000012a9 = 0x0;
    *(uint8_t*)0x6000000012a8 = 0x0;
    *(uint8_t*)0x6000000012a7 = 0x0;
    *(uint8_t*)0x6000000012a6 = 0x0;
    *(uint8_t*)0x6000000012a5 = 0x0;
    *(uint8_t*)0x6000000012a4 = 0x0;
    *(uint8_t*)0x6000000012a3 = 0x0;
    *(uint8_t*)0x6000000012a2 = 0x0;
    *(uint8_t*)0x6000000012a1 = 0x0;
    *(uint128_t*)0x6000000012a0 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x6000000012bf = 0x0;
    *(uint8_t*)0x6000000012be = 0x0;
    *(uint8_t*)0x6000000012bd = 0x0;
    *(uint8_t*)0x6000000012bc = 0x0;
    *(uint8_t*)0x6000000012bb = 0x0;
    *(uint8_t*)0x6000000012ba = 0x0;
    *(uint8_t*)0x6000000012b9 = 0x0;
    *(uint8_t*)0x6000000012b8 = 0x0;
    *(uint8_t*)0x6000000012b7 = 0x0;
    *(uint8_t*)0x6000000012b6 = 0x0;
    *(uint8_t*)0x6000000012b5 = 0x0;
    *(uint8_t*)0x6000000012b4 = 0x0;
    *(uint8_t*)0x6000000012b3 = 0x0;
    *(uint8_t*)0x6000000012b2 = 0x0;
    *(uint8_t*)0x6000000012b1 = 0x0;
    *(uint128_t*)0x6000000012b0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x6000000012cf = 0x0;
    *(uint8_t*)0x6000000012ce = 0x0;
    *(uint8_t*)0x6000000012cd = 0x0;
    *(uint8_t*)0x6000000012cc = 0x0;
    *(uint8_t*)0x6000000012cb = 0x0;
    *(uint8_t*)0x6000000012ca = 0x0;
    *(uint8_t*)0x6000000012c9 = 0x0;
    *(uint8_t*)0x6000000012c8 = 0x0;
    *(uint8_t*)0x6000000012c7 = 0x0;
    *(uint8_t*)0x6000000012c6 = 0x0;
    *(uint8_t*)0x6000000012c5 = 0x0;
    *(uint8_t*)0x6000000012c4 = 0x0;
    *(uint8_t*)0x6000000012c3 = 0x0;
    *(uint8_t*)0x6000000012c2 = 0x0;
    *(uint8_t*)0x6000000012c1 = 0x0;
    *(uint128_t*)0x6000000012c0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990d550;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x6000000012df = 0x0;
    *(uint8_t*)0x6000000012de = 0x0;
    *(uint8_t*)0x6000000012dd = 0x0;
    *(uint8_t*)0x6000000012dc = 0x0;
    *(uint8_t*)0x6000000012db = 0x0;
    *(uint8_t*)0x6000000012da = 0x0;
    *(uint8_t*)0x6000000012d9 = 0x0;
    *(uint8_t*)0x6000000012d8 = 0x0;
    *(uint8_t*)0x6000000012d7 = 0x0;
    *(uint8_t*)0x6000000012d6 = 0x0;
    *(uint8_t*)0x6000000012d5 = 0x0;
    *(uint8_t*)0x6000000012d4 = 0x0;
    *(uint8_t*)0x6000000012d3 = 0x0;
    *(uint8_t*)0x6000000012d2 = 0x0;
    *(uint8_t*)0x6000000012d1 = 0x0;
    *(uint128_t*)0x6000000012d0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x6000000012ef = 0x0;
    *(uint8_t*)0x6000000012ee = 0x0;
    *(uint8_t*)0x6000000012ed = 0x0;
    *(uint8_t*)0x6000000012ec = 0x0;
    *(uint8_t*)0x6000000012eb = 0x0;
    *(uint8_t*)0x6000000012ea = 0x0;
    *(uint8_t*)0x6000000012e9 = 0x0;
    *(uint8_t*)0x6000000012e8 = 0x0;
    *(uint8_t*)0x6000000012e7 = 0x0;
    *(uint8_t*)0x6000000012e6 = 0x0;
    *(uint8_t*)0x6000000012e5 = 0x0;
    *(uint8_t*)0x6000000012e4 = 0x0;
    *(uint8_t*)0x6000000012e3 = 0x0;
    *(uint8_t*)0x6000000012e2 = 0x0;
    *(uint8_t*)0x6000000012e1 = 0x0;
    *(uint128_t*)0x6000000012e0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x6000000012ff = 0x0;
    *(uint8_t*)0x6000000012fe = 0x0;
    *(uint8_t*)0x6000000012fd = 0x0;
    *(uint8_t*)0x6000000012fc = 0x0;
    *(uint8_t*)0x6000000012fb = 0x0;
    *(uint8_t*)0x6000000012fa = 0x0;
    *(uint8_t*)0x6000000012f9 = 0x0;
    *(uint8_t*)0x6000000012f8 = 0x0;
    *(uint8_t*)0x6000000012f7 = 0x0;
    *(uint8_t*)0x6000000012f6 = 0x0;
    *(uint8_t*)0x6000000012f5 = 0x0;
    *(uint8_t*)0x6000000012f4 = 0x0;
    *(uint8_t*)0x6000000012f3 = 0x0;
    *(uint8_t*)0x6000000012f2 = 0x0;
    *(uint8_t*)0x6000000012f1 = 0x0;
    *(uint128_t*)0x6000000012f0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000130f = 0x0;
    *(uint8_t*)0x60000000130e = 0x0;
    *(uint8_t*)0x60000000130d = 0x0;
    *(uint8_t*)0x60000000130c = 0x0;
    *(uint8_t*)0x60000000130b = 0x0;
    *(uint8_t*)0x60000000130a = 0x0;
    *(uint8_t*)0x600000001309 = 0x0;
    *(uint8_t*)0x600000001308 = 0x0;
    *(uint8_t*)0x600000001307 = 0x0;
    *(uint8_t*)0x600000001306 = 0x0;
    *(uint8_t*)0x600000001305 = 0x0;
    *(uint8_t*)0x600000001304 = 0x0;
    *(uint8_t*)0x600000001303 = 0x0;
    *(uint8_t*)0x600000001302 = 0x0;
    *(uint8_t*)0x600000001301 = 0x0;
    *(uint128_t*)0x600000001300 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000131f = 0x0;
    *(uint8_t*)0x60000000131e = 0x0;
    *(uint8_t*)0x60000000131d = 0x0;
    *(uint8_t*)0x60000000131c = 0x0;
    *(uint8_t*)0x60000000131b = 0x0;
    *(uint8_t*)0x60000000131a = 0x0;
    *(uint8_t*)0x600000001319 = 0x0;
    *(uint8_t*)0x600000001318 = 0x0;
    *(uint8_t*)0x600000001317 = 0x0;
    *(uint8_t*)0x600000001316 = 0x0;
    *(uint8_t*)0x600000001315 = 0x0;
    *(uint8_t*)0x600000001314 = 0x0;
    *(uint8_t*)0x600000001313 = 0x0;
    *(uint8_t*)0x600000001312 = 0x0;
    *(uint8_t*)0x600000001311 = 0x0;
    *(uint128_t*)0x600000001310 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000132f = 0x0;
    *(uint8_t*)0x60000000132e = 0x0;
    *(uint8_t*)0x60000000132d = 0x0;
    *(uint8_t*)0x60000000132c = 0x0;
    *(uint8_t*)0x60000000132b = 0x0;
    *(uint8_t*)0x60000000132a = 0x0;
    *(uint8_t*)0x600000001329 = 0x0;
    *(uint8_t*)0x600000001328 = 0x0;
    *(uint8_t*)0x600000001327 = 0x0;
    *(uint8_t*)0x600000001326 = 0x0;
    *(uint8_t*)0x600000001325 = 0x0;
    *(uint8_t*)0x600000001324 = 0x0;
    *(uint8_t*)0x600000001323 = 0x0;
    *(uint8_t*)0x600000001322 = 0x0;
    *(uint8_t*)0x600000001321 = 0x0;
    *(uint128_t*)0x600000001320 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000133f = 0x0;
    *(uint8_t*)0x60000000133e = 0x0;
    *(uint8_t*)0x60000000133d = 0x0;
    *(uint8_t*)0x60000000133c = 0x0;
    *(uint8_t*)0x60000000133b = 0x0;
    *(uint8_t*)0x60000000133a = 0x0;
    *(uint8_t*)0x600000001339 = 0x0;
    *(uint8_t*)0x600000001338 = 0x0;
    *(uint8_t*)0x600000001337 = 0x0;
    *(uint8_t*)0x600000001336 = 0x0;
    *(uint8_t*)0x600000001335 = 0x0;
    *(uint8_t*)0x600000001334 = 0x0;
    *(uint8_t*)0x600000001333 = 0x0;
    *(uint8_t*)0x600000001332 = 0x0;
    *(uint8_t*)0x600000001331 = 0x0;
    *(uint128_t*)0x600000001330 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x60000000134f = 0x0;
    *(uint8_t*)0x60000000134e = 0x0;
    *(uint8_t*)0x60000000134d = 0x0;
    *(uint8_t*)0x60000000134c = 0x0;
    *(uint8_t*)0x60000000134b = 0x0;
    *(uint8_t*)0x60000000134a = 0x0;
    *(uint8_t*)0x600000001349 = 0x0;
    *(uint8_t*)0x600000001348 = 0x0;
    *(uint8_t*)0x600000001347 = 0x0;
    *(uint8_t*)0x600000001346 = 0x0;
    *(uint8_t*)0x600000001345 = 0x0;
    *(uint8_t*)0x600000001344 = 0x0;
    *(uint8_t*)0x600000001343 = 0x0;
    *(uint8_t*)0x600000001342 = 0x0;
    *(uint8_t*)0x600000001341 = 0x0;
    *(uint128_t*)0x600000001340 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990d4d0;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x60000000135f = 0x0;
    *(uint8_t*)0x60000000135e = 0x0;
    *(uint8_t*)0x60000000135d = 0x0;
    *(uint8_t*)0x60000000135c = 0x0;
    *(uint8_t*)0x60000000135b = 0x0;
    *(uint8_t*)0x60000000135a = 0x0;
    *(uint8_t*)0x600000001359 = 0x0;
    *(uint8_t*)0x600000001358 = 0x0;
    *(uint8_t*)0x600000001357 = 0x0;
    *(uint8_t*)0x600000001356 = 0x0;
    *(uint8_t*)0x600000001355 = 0x0;
    *(uint8_t*)0x600000001354 = 0x0;
    *(uint8_t*)0x600000001353 = 0x0;
    *(uint8_t*)0x600000001352 = 0x0;
    *(uint8_t*)0x600000001351 = 0x0;
    *(uint128_t*)0x600000001350 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x60000000136f = 0x0;
    *(uint8_t*)0x60000000136e = 0x0;
    *(uint8_t*)0x60000000136d = 0x0;
    *(uint8_t*)0x60000000136c = 0x0;
    *(uint8_t*)0x60000000136b = 0x0;
    *(uint8_t*)0x60000000136a = 0x0;
    *(uint8_t*)0x600000001369 = 0x0;
    *(uint8_t*)0x600000001368 = 0x0;
    *(uint8_t*)0x600000001367 = 0x0;
    *(uint8_t*)0x600000001366 = 0x0;
    *(uint8_t*)0x600000001365 = 0x0;
    *(uint8_t*)0x600000001364 = 0x0;
    *(uint8_t*)0x600000001363 = 0x0;
    *(uint8_t*)0x600000001362 = 0x0;
    *(uint8_t*)0x600000001361 = 0x0;
    *(uint128_t*)0x600000001360 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x60000000137f = 0x0;
    *(uint8_t*)0x60000000137e = 0x0;
    *(uint8_t*)0x60000000137d = 0x0;
    *(uint8_t*)0x60000000137c = 0x0;
    *(uint8_t*)0x60000000137b = 0x0;
    *(uint8_t*)0x60000000137a = 0x0;
    *(uint8_t*)0x600000001379 = 0x0;
    *(uint8_t*)0x600000001378 = 0x0;
    *(uint8_t*)0x600000001377 = 0x0;
    *(uint8_t*)0x600000001376 = 0x0;
    *(uint8_t*)0x600000001375 = 0x0;
    *(uint8_t*)0x600000001374 = 0x0;
    *(uint8_t*)0x600000001373 = 0x0;
    *(uint8_t*)0x600000001372 = 0x0;
    *(uint8_t*)0x600000001371 = 0x0;
    *(uint128_t*)0x600000001370 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000138f = 0x0;
    *(uint8_t*)0x60000000138e = 0x0;
    *(uint8_t*)0x60000000138d = 0x0;
    *(uint8_t*)0x60000000138c = 0x0;
    *(uint8_t*)0x60000000138b = 0x0;
    *(uint8_t*)0x60000000138a = 0x0;
    *(uint8_t*)0x600000001389 = 0x0;
    *(uint8_t*)0x600000001388 = 0x0;
    *(uint8_t*)0x600000001387 = 0x0;
    *(uint8_t*)0x600000001386 = 0x0;
    *(uint8_t*)0x600000001385 = 0x0;
    *(uint8_t*)0x600000001384 = 0x0;
    *(uint8_t*)0x600000001383 = 0x0;
    *(uint8_t*)0x600000001382 = 0x0;
    *(uint8_t*)0x600000001381 = 0x0;
    *(uint128_t*)0x600000001380 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000139f = 0x0;
    *(uint8_t*)0x60000000139e = 0x0;
    *(uint8_t*)0x60000000139d = 0x0;
    *(uint8_t*)0x60000000139c = 0x0;
    *(uint8_t*)0x60000000139b = 0x0;
    *(uint8_t*)0x60000000139a = 0x0;
    *(uint8_t*)0x600000001399 = 0x0;
    *(uint8_t*)0x600000001398 = 0x0;
    *(uint8_t*)0x600000001397 = 0x0;
    *(uint8_t*)0x600000001396 = 0x0;
    *(uint8_t*)0x600000001395 = 0x0;
    *(uint8_t*)0x600000001394 = 0x0;
    *(uint8_t*)0x600000001393 = 0x0;
    *(uint8_t*)0x600000001392 = 0x0;
    *(uint8_t*)0x600000001391 = 0x0;
    *(uint128_t*)0x600000001390 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x6000000013af = 0x0;
    *(uint8_t*)0x6000000013ae = 0x0;
    *(uint8_t*)0x6000000013ad = 0x0;
    *(uint8_t*)0x6000000013ac = 0x0;
    *(uint8_t*)0x6000000013ab = 0x0;
    *(uint8_t*)0x6000000013aa = 0x0;
    *(uint8_t*)0x6000000013a9 = 0x0;
    *(uint8_t*)0x6000000013a8 = 0x0;
    *(uint8_t*)0x6000000013a7 = 0x0;
    *(uint8_t*)0x6000000013a6 = 0x0;
    *(uint8_t*)0x6000000013a5 = 0x0;
    *(uint8_t*)0x6000000013a4 = 0x0;
    *(uint8_t*)0x6000000013a3 = 0x0;
    *(uint8_t*)0x6000000013a2 = 0x0;
    *(uint8_t*)0x6000000013a1 = 0x0;
    *(uint128_t*)0x6000000013a0 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x6000000013bf = 0x0;
    *(uint8_t*)0x6000000013be = 0x0;
    *(uint8_t*)0x6000000013bd = 0x0;
    *(uint8_t*)0x6000000013bc = 0x0;
    *(uint8_t*)0x6000000013bb = 0x0;
    *(uint8_t*)0x6000000013ba = 0x0;
    *(uint8_t*)0x6000000013b9 = 0x0;
    *(uint8_t*)0x6000000013b8 = 0x0;
    *(uint8_t*)0x6000000013b7 = 0x0;
    *(uint8_t*)0x6000000013b6 = 0x0;
    *(uint8_t*)0x6000000013b5 = 0x0;
    *(uint8_t*)0x6000000013b4 = 0x0;
    *(uint8_t*)0x6000000013b3 = 0x0;
    *(uint8_t*)0x6000000013b2 = 0x0;
    *(uint8_t*)0x6000000013b1 = 0x0;
    *(uint128_t*)0x6000000013b0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x6000000013cf = 0x0;
    *(uint8_t*)0x6000000013ce = 0x0;
    *(uint8_t*)0x6000000013cd = 0x0;
    *(uint8_t*)0x6000000013cc = 0x0;
    *(uint8_t*)0x6000000013cb = 0x0;
    *(uint8_t*)0x6000000013ca = 0x0;
    *(uint8_t*)0x6000000013c9 = 0x0;
    *(uint8_t*)0x6000000013c8 = 0x0;
    *(uint8_t*)0x6000000013c7 = 0x0;
    *(uint8_t*)0x6000000013c6 = 0x0;
    *(uint8_t*)0x6000000013c5 = 0x0;
    *(uint8_t*)0x6000000013c4 = 0x0;
    *(uint8_t*)0x6000000013c3 = 0x0;
    *(uint8_t*)0x6000000013c2 = 0x0;
    *(uint8_t*)0x6000000013c1 = 0x0;
    *(uint128_t*)0x6000000013c0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990d450;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x6000000013df = 0x0;
    *(uint8_t*)0x6000000013de = 0x0;
    *(uint8_t*)0x6000000013dd = 0x0;
    *(uint8_t*)0x6000000013dc = 0x0;
    *(uint8_t*)0x6000000013db = 0x0;
    *(uint8_t*)0x6000000013da = 0x0;
    *(uint8_t*)0x6000000013d9 = 0x0;
    *(uint8_t*)0x6000000013d8 = 0x0;
    *(uint8_t*)0x6000000013d7 = 0x0;
    *(uint8_t*)0x6000000013d6 = 0x0;
    *(uint8_t*)0x6000000013d5 = 0x0;
    *(uint8_t*)0x6000000013d4 = 0x0;
    *(uint8_t*)0x6000000013d3 = 0x0;
    *(uint8_t*)0x6000000013d2 = 0x0;
    *(uint8_t*)0x6000000013d1 = 0x0;
    *(uint128_t*)0x6000000013d0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x6000000013ef = 0x0;
    *(uint8_t*)0x6000000013ee = 0x0;
    *(uint8_t*)0x6000000013ed = 0x0;
    *(uint8_t*)0x6000000013ec = 0x0;
    *(uint8_t*)0x6000000013eb = 0x0;
    *(uint8_t*)0x6000000013ea = 0x0;
    *(uint8_t*)0x6000000013e9 = 0x0;
    *(uint8_t*)0x6000000013e8 = 0x0;
    *(uint8_t*)0x6000000013e7 = 0x0;
    *(uint8_t*)0x6000000013e6 = 0x0;
    *(uint8_t*)0x6000000013e5 = 0x0;
    *(uint8_t*)0x6000000013e4 = 0x0;
    *(uint8_t*)0x6000000013e3 = 0x0;
    *(uint8_t*)0x6000000013e2 = 0x0;
    *(uint8_t*)0x6000000013e1 = 0x0;
    *(uint128_t*)0x6000000013e0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x6000000013ff = 0x0;
    *(uint8_t*)0x6000000013fe = 0x0;
    *(uint8_t*)0x6000000013fd = 0x0;
    *(uint8_t*)0x6000000013fc = 0x0;
    *(uint8_t*)0x6000000013fb = 0x0;
    *(uint8_t*)0x6000000013fa = 0x0;
    *(uint8_t*)0x6000000013f9 = 0x0;
    *(uint8_t*)0x6000000013f8 = 0x0;
    *(uint8_t*)0x6000000013f7 = 0x0;
    *(uint8_t*)0x6000000013f6 = 0x0;
    *(uint8_t*)0x6000000013f5 = 0x0;
    *(uint8_t*)0x6000000013f4 = 0x0;
    *(uint8_t*)0x6000000013f3 = 0x0;
    *(uint8_t*)0x6000000013f2 = 0x0;
    *(uint8_t*)0x6000000013f1 = 0x0;
    *(uint128_t*)0x6000000013f0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000140f = 0x0;
    *(uint8_t*)0x60000000140e = 0x0;
    *(uint8_t*)0x60000000140d = 0x0;
    *(uint8_t*)0x60000000140c = 0x0;
    *(uint8_t*)0x60000000140b = 0x0;
    *(uint8_t*)0x60000000140a = 0x0;
    *(uint8_t*)0x600000001409 = 0x0;
    *(uint8_t*)0x600000001408 = 0x0;
    *(uint8_t*)0x600000001407 = 0x0;
    *(uint8_t*)0x600000001406 = 0x0;
    *(uint8_t*)0x600000001405 = 0x0;
    *(uint8_t*)0x600000001404 = 0x0;
    *(uint8_t*)0x600000001403 = 0x0;
    *(uint8_t*)0x600000001402 = 0x0;
    *(uint8_t*)0x600000001401 = 0x0;
    *(uint128_t*)0x600000001400 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000141f = 0x0;
    *(uint8_t*)0x60000000141e = 0x0;
    *(uint8_t*)0x60000000141d = 0x0;
    *(uint8_t*)0x60000000141c = 0x0;
    *(uint8_t*)0x60000000141b = 0x0;
    *(uint8_t*)0x60000000141a = 0x0;
    *(uint8_t*)0x600000001419 = 0x0;
    *(uint8_t*)0x600000001418 = 0x0;
    *(uint8_t*)0x600000001417 = 0x0;
    *(uint8_t*)0x600000001416 = 0x0;
    *(uint8_t*)0x600000001415 = 0x0;
    *(uint8_t*)0x600000001414 = 0x0;
    *(uint8_t*)0x600000001413 = 0x0;
    *(uint8_t*)0x600000001412 = 0x0;
    *(uint8_t*)0x600000001411 = 0x0;
    *(uint128_t*)0x600000001410 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000142f = 0x0;
    *(uint8_t*)0x60000000142e = 0x0;
    *(uint8_t*)0x60000000142d = 0x0;
    *(uint8_t*)0x60000000142c = 0x0;
    *(uint8_t*)0x60000000142b = 0x0;
    *(uint8_t*)0x60000000142a = 0x0;
    *(uint8_t*)0x600000001429 = 0x0;
    *(uint8_t*)0x600000001428 = 0x0;
    *(uint8_t*)0x600000001427 = 0x0;
    *(uint8_t*)0x600000001426 = 0x0;
    *(uint8_t*)0x600000001425 = 0x0;
    *(uint8_t*)0x600000001424 = 0x0;
    *(uint8_t*)0x600000001423 = 0x0;
    *(uint8_t*)0x600000001422 = 0x0;
    *(uint8_t*)0x600000001421 = 0x0;
    *(uint128_t*)0x600000001420 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000143f = 0x0;
    *(uint8_t*)0x60000000143e = 0x0;
    *(uint8_t*)0x60000000143d = 0x0;
    *(uint8_t*)0x60000000143c = 0x0;
    *(uint8_t*)0x60000000143b = 0x0;
    *(uint8_t*)0x60000000143a = 0x0;
    *(uint8_t*)0x600000001439 = 0x0;
    *(uint8_t*)0x600000001438 = 0x0;
    *(uint8_t*)0x600000001437 = 0x0;
    *(uint8_t*)0x600000001436 = 0x0;
    *(uint8_t*)0x600000001435 = 0x0;
    *(uint8_t*)0x600000001434 = 0x0;
    *(uint8_t*)0x600000001433 = 0x0;
    *(uint8_t*)0x600000001432 = 0x0;
    *(uint8_t*)0x600000001431 = 0x0;
    *(uint128_t*)0x600000001430 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x60000000144f = 0x0;
    *(uint8_t*)0x60000000144e = 0x0;
    *(uint8_t*)0x60000000144d = 0x0;
    *(uint8_t*)0x60000000144c = 0x0;
    *(uint8_t*)0x60000000144b = 0x0;
    *(uint8_t*)0x60000000144a = 0x0;
    *(uint8_t*)0x600000001449 = 0x0;
    *(uint8_t*)0x600000001448 = 0x0;
    *(uint8_t*)0x600000001447 = 0x0;
    *(uint8_t*)0x600000001446 = 0x0;
    *(uint8_t*)0x600000001445 = 0x0;
    *(uint8_t*)0x600000001444 = 0x0;
    *(uint8_t*)0x600000001443 = 0x0;
    *(uint8_t*)0x600000001442 = 0x0;
    *(uint8_t*)0x600000001441 = 0x0;
    *(uint128_t*)0x600000001440 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990d3d0;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x60000000145f = 0x0;
    *(uint8_t*)0x60000000145e = 0x0;
    *(uint8_t*)0x60000000145d = 0x0;
    *(uint8_t*)0x60000000145c = 0x0;
    *(uint8_t*)0x60000000145b = 0x0;
    *(uint8_t*)0x60000000145a = 0x0;
    *(uint8_t*)0x600000001459 = 0x0;
    *(uint8_t*)0x600000001458 = 0x0;
    *(uint8_t*)0x600000001457 = 0x0;
    *(uint8_t*)0x600000001456 = 0x0;
    *(uint8_t*)0x600000001455 = 0x0;
    *(uint8_t*)0x600000001454 = 0x0;
    *(uint8_t*)0x600000001453 = 0x0;
    *(uint8_t*)0x600000001452 = 0x0;
    *(uint8_t*)0x600000001451 = 0x0;
    *(uint128_t*)0x600000001450 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x60000000146f = 0x0;
    *(uint8_t*)0x60000000146e = 0x0;
    *(uint8_t*)0x60000000146d = 0x0;
    *(uint8_t*)0x60000000146c = 0x0;
    *(uint8_t*)0x60000000146b = 0x0;
    *(uint8_t*)0x60000000146a = 0x0;
    *(uint8_t*)0x600000001469 = 0x0;
    *(uint8_t*)0x600000001468 = 0x0;
    *(uint8_t*)0x600000001467 = 0x0;
    *(uint8_t*)0x600000001466 = 0x0;
    *(uint8_t*)0x600000001465 = 0x0;
    *(uint8_t*)0x600000001464 = 0x0;
    *(uint8_t*)0x600000001463 = 0x0;
    *(uint8_t*)0x600000001462 = 0x0;
    *(uint8_t*)0x600000001461 = 0x0;
    *(uint128_t*)0x600000001460 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x60000000147f = 0x0;
    *(uint8_t*)0x60000000147e = 0x0;
    *(uint8_t*)0x60000000147d = 0x0;
    *(uint8_t*)0x60000000147c = 0x0;
    *(uint8_t*)0x60000000147b = 0x0;
    *(uint8_t*)0x60000000147a = 0x0;
    *(uint8_t*)0x600000001479 = 0x0;
    *(uint8_t*)0x600000001478 = 0x0;
    *(uint8_t*)0x600000001477 = 0x0;
    *(uint8_t*)0x600000001476 = 0x0;
    *(uint8_t*)0x600000001475 = 0x0;
    *(uint8_t*)0x600000001474 = 0x0;
    *(uint8_t*)0x600000001473 = 0x0;
    *(uint8_t*)0x600000001472 = 0x0;
    *(uint8_t*)0x600000001471 = 0x0;
    *(uint128_t*)0x600000001470 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000148f = 0x0;
    *(uint8_t*)0x60000000148e = 0x0;
    *(uint8_t*)0x60000000148d = 0x0;
    *(uint8_t*)0x60000000148c = 0x0;
    *(uint8_t*)0x60000000148b = 0x0;
    *(uint8_t*)0x60000000148a = 0x0;
    *(uint8_t*)0x600000001489 = 0x0;
    *(uint8_t*)0x600000001488 = 0x0;
    *(uint8_t*)0x600000001487 = 0x0;
    *(uint8_t*)0x600000001486 = 0x0;
    *(uint8_t*)0x600000001485 = 0x0;
    *(uint8_t*)0x600000001484 = 0x0;
    *(uint8_t*)0x600000001483 = 0x0;
    *(uint8_t*)0x600000001482 = 0x0;
    *(uint8_t*)0x600000001481 = 0x0;
    *(uint128_t*)0x600000001480 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000149f = 0x0;
    *(uint8_t*)0x60000000149e = 0x0;
    *(uint8_t*)0x60000000149d = 0x0;
    *(uint8_t*)0x60000000149c = 0x0;
    *(uint8_t*)0x60000000149b = 0x0;
    *(uint8_t*)0x60000000149a = 0x0;
    *(uint8_t*)0x600000001499 = 0x0;
    *(uint8_t*)0x600000001498 = 0x0;
    *(uint8_t*)0x600000001497 = 0x0;
    *(uint8_t*)0x600000001496 = 0x0;
    *(uint8_t*)0x600000001495 = 0x0;
    *(uint8_t*)0x600000001494 = 0x0;
    *(uint8_t*)0x600000001493 = 0x0;
    *(uint8_t*)0x600000001492 = 0x0;
    *(uint8_t*)0x600000001491 = 0x0;
    *(uint128_t*)0x600000001490 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x6000000014af = 0x0;
    *(uint8_t*)0x6000000014ae = 0x0;
    *(uint8_t*)0x6000000014ad = 0x0;
    *(uint8_t*)0x6000000014ac = 0x0;
    *(uint8_t*)0x6000000014ab = 0x0;
    *(uint8_t*)0x6000000014aa = 0x0;
    *(uint8_t*)0x6000000014a9 = 0x0;
    *(uint8_t*)0x6000000014a8 = 0x0;
    *(uint8_t*)0x6000000014a7 = 0x0;
    *(uint8_t*)0x6000000014a6 = 0x0;
    *(uint8_t*)0x6000000014a5 = 0x0;
    *(uint8_t*)0x6000000014a4 = 0x0;
    *(uint8_t*)0x6000000014a3 = 0x0;
    *(uint8_t*)0x6000000014a2 = 0x0;
    *(uint8_t*)0x6000000014a1 = 0x0;
    *(uint128_t*)0x6000000014a0 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x6000000014bf = 0x0;
    *(uint8_t*)0x6000000014be = 0x0;
    *(uint8_t*)0x6000000014bd = 0x0;
    *(uint8_t*)0x6000000014bc = 0x0;
    *(uint8_t*)0x6000000014bb = 0x0;
    *(uint8_t*)0x6000000014ba = 0x0;
    *(uint8_t*)0x6000000014b9 = 0x0;
    *(uint8_t*)0x6000000014b8 = 0x0;
    *(uint8_t*)0x6000000014b7 = 0x0;
    *(uint8_t*)0x6000000014b6 = 0x0;
    *(uint8_t*)0x6000000014b5 = 0x0;
    *(uint8_t*)0x6000000014b4 = 0x0;
    *(uint8_t*)0x6000000014b3 = 0x0;
    *(uint8_t*)0x6000000014b2 = 0x0;
    *(uint8_t*)0x6000000014b1 = 0x0;
    *(uint128_t*)0x6000000014b0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x6000000014cf = 0x0;
    *(uint8_t*)0x6000000014ce = 0x0;
    *(uint8_t*)0x6000000014cd = 0x0;
    *(uint8_t*)0x6000000014cc = 0x0;
    *(uint8_t*)0x6000000014cb = 0x0;
    *(uint8_t*)0x6000000014ca = 0x0;
    *(uint8_t*)0x6000000014c9 = 0x0;
    *(uint8_t*)0x6000000014c8 = 0x0;
    *(uint8_t*)0x6000000014c7 = 0x0;
    *(uint8_t*)0x6000000014c6 = 0x0;
    *(uint8_t*)0x6000000014c5 = 0x0;
    *(uint8_t*)0x6000000014c4 = 0x0;
    *(uint8_t*)0x6000000014c3 = 0x0;
    *(uint8_t*)0x6000000014c2 = 0x0;
    *(uint8_t*)0x6000000014c1 = 0x0;
    *(uint128_t*)0x6000000014c0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990d350;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x6000000014df = 0x0;
    *(uint8_t*)0x6000000014de = 0x0;
    *(uint8_t*)0x6000000014dd = 0x0;
    *(uint8_t*)0x6000000014dc = 0x0;
    *(uint8_t*)0x6000000014db = 0x0;
    *(uint8_t*)0x6000000014da = 0x0;
    *(uint8_t*)0x6000000014d9 = 0x0;
    *(uint8_t*)0x6000000014d8 = 0x0;
    *(uint8_t*)0x6000000014d7 = 0x0;
    *(uint8_t*)0x6000000014d6 = 0x0;
    *(uint8_t*)0x6000000014d5 = 0x0;
    *(uint8_t*)0x6000000014d4 = 0x0;
    *(uint8_t*)0x6000000014d3 = 0x0;
    *(uint8_t*)0x6000000014d2 = 0x0;
    *(uint8_t*)0x6000000014d1 = 0x0;
    *(uint128_t*)0x6000000014d0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x6000000014ef = 0x0;
    *(uint8_t*)0x6000000014ee = 0x0;
    *(uint8_t*)0x6000000014ed = 0x0;
    *(uint8_t*)0x6000000014ec = 0x0;
    *(uint8_t*)0x6000000014eb = 0x0;
    *(uint8_t*)0x6000000014ea = 0x0;
    *(uint8_t*)0x6000000014e9 = 0x0;
    *(uint8_t*)0x6000000014e8 = 0x0;
    *(uint8_t*)0x6000000014e7 = 0x0;
    *(uint8_t*)0x6000000014e6 = 0x0;
    *(uint8_t*)0x6000000014e5 = 0x0;
    *(uint8_t*)0x6000000014e4 = 0x0;
    *(uint8_t*)0x6000000014e3 = 0x0;
    *(uint8_t*)0x6000000014e2 = 0x0;
    *(uint8_t*)0x6000000014e1 = 0x0;
    *(uint128_t*)0x6000000014e0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x6000000014ff = 0x0;
    *(uint8_t*)0x6000000014fe = 0x0;
    *(uint8_t*)0x6000000014fd = 0x0;
    *(uint8_t*)0x6000000014fc = 0x0;
    *(uint8_t*)0x6000000014fb = 0x0;
    *(uint8_t*)0x6000000014fa = 0x0;
    *(uint8_t*)0x6000000014f9 = 0x0;
    *(uint8_t*)0x6000000014f8 = 0x0;
    *(uint8_t*)0x6000000014f7 = 0x0;
    *(uint8_t*)0x6000000014f6 = 0x0;
    *(uint8_t*)0x6000000014f5 = 0x0;
    *(uint8_t*)0x6000000014f4 = 0x0;
    *(uint8_t*)0x6000000014f3 = 0x0;
    *(uint8_t*)0x6000000014f2 = 0x0;
    *(uint8_t*)0x6000000014f1 = 0x0;
    *(uint128_t*)0x6000000014f0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000150f = 0x0;
    *(uint8_t*)0x60000000150e = 0x0;
    *(uint8_t*)0x60000000150d = 0x0;
    *(uint8_t*)0x60000000150c = 0x0;
    *(uint8_t*)0x60000000150b = 0x0;
    *(uint8_t*)0x60000000150a = 0x0;
    *(uint8_t*)0x600000001509 = 0x0;
    *(uint8_t*)0x600000001508 = 0x0;
    *(uint8_t*)0x600000001507 = 0x0;
    *(uint8_t*)0x600000001506 = 0x0;
    *(uint8_t*)0x600000001505 = 0x0;
    *(uint8_t*)0x600000001504 = 0x0;
    *(uint8_t*)0x600000001503 = 0x0;
    *(uint8_t*)0x600000001502 = 0x0;
    *(uint8_t*)0x600000001501 = 0x0;
    *(uint128_t*)0x600000001500 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000151f = 0x0;
    *(uint8_t*)0x60000000151e = 0x0;
    *(uint8_t*)0x60000000151d = 0x0;
    *(uint8_t*)0x60000000151c = 0x0;
    *(uint8_t*)0x60000000151b = 0x0;
    *(uint8_t*)0x60000000151a = 0x0;
    *(uint8_t*)0x600000001519 = 0x0;
    *(uint8_t*)0x600000001518 = 0x0;
    *(uint8_t*)0x600000001517 = 0x0;
    *(uint8_t*)0x600000001516 = 0x0;
    *(uint8_t*)0x600000001515 = 0x0;
    *(uint8_t*)0x600000001514 = 0x0;
    *(uint8_t*)0x600000001513 = 0x0;
    *(uint8_t*)0x600000001512 = 0x0;
    *(uint8_t*)0x600000001511 = 0x0;
    *(uint128_t*)0x600000001510 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000152f = 0x0;
    *(uint8_t*)0x60000000152e = 0x0;
    *(uint8_t*)0x60000000152d = 0x0;
    *(uint8_t*)0x60000000152c = 0x0;
    *(uint8_t*)0x60000000152b = 0x0;
    *(uint8_t*)0x60000000152a = 0x0;
    *(uint8_t*)0x600000001529 = 0x0;
    *(uint8_t*)0x600000001528 = 0x0;
    *(uint8_t*)0x600000001527 = 0x0;
    *(uint8_t*)0x600000001526 = 0x0;
    *(uint8_t*)0x600000001525 = 0x0;
    *(uint8_t*)0x600000001524 = 0x0;
    *(uint8_t*)0x600000001523 = 0x0;
    *(uint8_t*)0x600000001522 = 0x0;
    *(uint8_t*)0x600000001521 = 0x0;
    *(uint128_t*)0x600000001520 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000153f = 0x0;
    *(uint8_t*)0x60000000153e = 0x0;
    *(uint8_t*)0x60000000153d = 0x0;
    *(uint8_t*)0x60000000153c = 0x0;
    *(uint8_t*)0x60000000153b = 0x0;
    *(uint8_t*)0x60000000153a = 0x0;
    *(uint8_t*)0x600000001539 = 0x0;
    *(uint8_t*)0x600000001538 = 0x0;
    *(uint8_t*)0x600000001537 = 0x0;
    *(uint8_t*)0x600000001536 = 0x0;
    *(uint8_t*)0x600000001535 = 0x0;
    *(uint8_t*)0x600000001534 = 0x0;
    *(uint8_t*)0x600000001533 = 0x0;
    *(uint8_t*)0x600000001532 = 0x0;
    *(uint8_t*)0x600000001531 = 0x0;
    *(uint128_t*)0x600000001530 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x60000000154f = 0x0;
    *(uint8_t*)0x60000000154e = 0x0;
    *(uint8_t*)0x60000000154d = 0x0;
    *(uint8_t*)0x60000000154c = 0x0;
    *(uint8_t*)0x60000000154b = 0x0;
    *(uint8_t*)0x60000000154a = 0x0;
    *(uint8_t*)0x600000001549 = 0x0;
    *(uint8_t*)0x600000001548 = 0x0;
    *(uint8_t*)0x600000001547 = 0x0;
    *(uint8_t*)0x600000001546 = 0x0;
    *(uint8_t*)0x600000001545 = 0x0;
    *(uint8_t*)0x600000001544 = 0x0;
    *(uint8_t*)0x600000001543 = 0x0;
    *(uint8_t*)0x600000001542 = 0x0;
    *(uint8_t*)0x600000001541 = 0x0;
    *(uint128_t*)0x600000001540 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990d2d0;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x60000000155f = 0x0;
    *(uint8_t*)0x60000000155e = 0x0;
    *(uint8_t*)0x60000000155d = 0x0;
    *(uint8_t*)0x60000000155c = 0x0;
    *(uint8_t*)0x60000000155b = 0x0;
    *(uint8_t*)0x60000000155a = 0x0;
    *(uint8_t*)0x600000001559 = 0x0;
    *(uint8_t*)0x600000001558 = 0x0;
    *(uint8_t*)0x600000001557 = 0x0;
    *(uint8_t*)0x600000001556 = 0x0;
    *(uint8_t*)0x600000001555 = 0x0;
    *(uint8_t*)0x600000001554 = 0x0;
    *(uint8_t*)0x600000001553 = 0x0;
    *(uint8_t*)0x600000001552 = 0x0;
    *(uint8_t*)0x600000001551 = 0x0;
    *(uint128_t*)0x600000001550 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x60000000156f = 0x0;
    *(uint8_t*)0x60000000156e = 0x0;
    *(uint8_t*)0x60000000156d = 0x0;
    *(uint8_t*)0x60000000156c = 0x0;
    *(uint8_t*)0x60000000156b = 0x0;
    *(uint8_t*)0x60000000156a = 0x0;
    *(uint8_t*)0x600000001569 = 0x0;
    *(uint8_t*)0x600000001568 = 0x0;
    *(uint8_t*)0x600000001567 = 0x0;
    *(uint8_t*)0x600000001566 = 0x0;
    *(uint8_t*)0x600000001565 = 0x0;
    *(uint8_t*)0x600000001564 = 0x0;
    *(uint8_t*)0x600000001563 = 0x0;
    *(uint8_t*)0x600000001562 = 0x0;
    *(uint8_t*)0x600000001561 = 0x0;
    *(uint128_t*)0x600000001560 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x60000000157f = 0x0;
    *(uint8_t*)0x60000000157e = 0x0;
    *(uint8_t*)0x60000000157d = 0x0;
    *(uint8_t*)0x60000000157c = 0x0;
    *(uint8_t*)0x60000000157b = 0x0;
    *(uint8_t*)0x60000000157a = 0x0;
    *(uint8_t*)0x600000001579 = 0x0;
    *(uint8_t*)0x600000001578 = 0x0;
    *(uint8_t*)0x600000001577 = 0x0;
    *(uint8_t*)0x600000001576 = 0x0;
    *(uint8_t*)0x600000001575 = 0x0;
    *(uint8_t*)0x600000001574 = 0x0;
    *(uint8_t*)0x600000001573 = 0x0;
    *(uint8_t*)0x600000001572 = 0x0;
    *(uint8_t*)0x600000001571 = 0x0;
    *(uint128_t*)0x600000001570 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000158f = 0x0;
    *(uint8_t*)0x60000000158e = 0x0;
    *(uint8_t*)0x60000000158d = 0x0;
    *(uint8_t*)0x60000000158c = 0x0;
    *(uint8_t*)0x60000000158b = 0x0;
    *(uint8_t*)0x60000000158a = 0x0;
    *(uint8_t*)0x600000001589 = 0x0;
    *(uint8_t*)0x600000001588 = 0x0;
    *(uint8_t*)0x600000001587 = 0x0;
    *(uint8_t*)0x600000001586 = 0x0;
    *(uint8_t*)0x600000001585 = 0x0;
    *(uint8_t*)0x600000001584 = 0x0;
    *(uint8_t*)0x600000001583 = 0x0;
    *(uint8_t*)0x600000001582 = 0x0;
    *(uint8_t*)0x600000001581 = 0x0;
    *(uint128_t*)0x600000001580 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000159f = 0x0;
    *(uint8_t*)0x60000000159e = 0x0;
    *(uint8_t*)0x60000000159d = 0x0;
    *(uint8_t*)0x60000000159c = 0x0;
    *(uint8_t*)0x60000000159b = 0x0;
    *(uint8_t*)0x60000000159a = 0x0;
    *(uint8_t*)0x600000001599 = 0x0;
    *(uint8_t*)0x600000001598 = 0x0;
    *(uint8_t*)0x600000001597 = 0x0;
    *(uint8_t*)0x600000001596 = 0x0;
    *(uint8_t*)0x600000001595 = 0x0;
    *(uint8_t*)0x600000001594 = 0x0;
    *(uint8_t*)0x600000001593 = 0x0;
    *(uint8_t*)0x600000001592 = 0x0;
    *(uint8_t*)0x600000001591 = 0x0;
    *(uint128_t*)0x600000001590 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x6000000015af = 0x0;
    *(uint8_t*)0x6000000015ae = 0x0;
    *(uint8_t*)0x6000000015ad = 0x0;
    *(uint8_t*)0x6000000015ac = 0x0;
    *(uint8_t*)0x6000000015ab = 0x0;
    *(uint8_t*)0x6000000015aa = 0x0;
    *(uint8_t*)0x6000000015a9 = 0x0;
    *(uint8_t*)0x6000000015a8 = 0x0;
    *(uint8_t*)0x6000000015a7 = 0x0;
    *(uint8_t*)0x6000000015a6 = 0x0;
    *(uint8_t*)0x6000000015a5 = 0x0;
    *(uint8_t*)0x6000000015a4 = 0x0;
    *(uint8_t*)0x6000000015a3 = 0x0;
    *(uint8_t*)0x6000000015a2 = 0x0;
    *(uint8_t*)0x6000000015a1 = 0x0;
    *(uint128_t*)0x6000000015a0 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x6000000015bf = 0x0;
    *(uint8_t*)0x6000000015be = 0x0;
    *(uint8_t*)0x6000000015bd = 0x0;
    *(uint8_t*)0x6000000015bc = 0x0;
    *(uint8_t*)0x6000000015bb = 0x0;
    *(uint8_t*)0x6000000015ba = 0x0;
    *(uint8_t*)0x6000000015b9 = 0x0;
    *(uint8_t*)0x6000000015b8 = 0x0;
    *(uint8_t*)0x6000000015b7 = 0x0;
    *(uint8_t*)0x6000000015b6 = 0x0;
    *(uint8_t*)0x6000000015b5 = 0x0;
    *(uint8_t*)0x6000000015b4 = 0x0;
    *(uint8_t*)0x6000000015b3 = 0x0;
    *(uint8_t*)0x6000000015b2 = 0x0;
    *(uint8_t*)0x6000000015b1 = 0x0;
    *(uint128_t*)0x6000000015b0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x6000000015cf = 0x0;
    *(uint8_t*)0x6000000015ce = 0x0;
    *(uint8_t*)0x6000000015cd = 0x0;
    *(uint8_t*)0x6000000015cc = 0x0;
    *(uint8_t*)0x6000000015cb = 0x0;
    *(uint8_t*)0x6000000015ca = 0x0;
    *(uint8_t*)0x6000000015c9 = 0x0;
    *(uint8_t*)0x6000000015c8 = 0x0;
    *(uint8_t*)0x6000000015c7 = 0x0;
    *(uint8_t*)0x6000000015c6 = 0x0;
    *(uint8_t*)0x6000000015c5 = 0x0;
    *(uint8_t*)0x6000000015c4 = 0x0;
    *(uint8_t*)0x6000000015c3 = 0x0;
    *(uint8_t*)0x6000000015c2 = 0x0;
    *(uint8_t*)0x6000000015c1 = 0x0;
    *(uint128_t*)0x6000000015c0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990d250;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x6000000015df = 0x0;
    *(uint8_t*)0x6000000015de = 0x0;
    *(uint8_t*)0x6000000015dd = 0x0;
    *(uint8_t*)0x6000000015dc = 0x0;
    *(uint8_t*)0x6000000015db = 0x0;
    *(uint8_t*)0x6000000015da = 0x0;
    *(uint8_t*)0x6000000015d9 = 0x0;
    *(uint8_t*)0x6000000015d8 = 0x0;
    *(uint8_t*)0x6000000015d7 = 0x0;
    *(uint8_t*)0x6000000015d6 = 0x0;
    *(uint8_t*)0x6000000015d5 = 0x0;
    *(uint8_t*)0x6000000015d4 = 0x0;
    *(uint8_t*)0x6000000015d3 = 0x0;
    *(uint8_t*)0x6000000015d2 = 0x0;
    *(uint8_t*)0x6000000015d1 = 0x0;
    *(uint128_t*)0x6000000015d0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x6000000015ef = 0x0;
    *(uint8_t*)0x6000000015ee = 0x0;
    *(uint8_t*)0x6000000015ed = 0x0;
    *(uint8_t*)0x6000000015ec = 0x0;
    *(uint8_t*)0x6000000015eb = 0x0;
    *(uint8_t*)0x6000000015ea = 0x0;
    *(uint8_t*)0x6000000015e9 = 0x0;
    *(uint8_t*)0x6000000015e8 = 0x0;
    *(uint8_t*)0x6000000015e7 = 0x0;
    *(uint8_t*)0x6000000015e6 = 0x0;
    *(uint8_t*)0x6000000015e5 = 0x0;
    *(uint8_t*)0x6000000015e4 = 0x0;
    *(uint8_t*)0x6000000015e3 = 0x0;
    *(uint8_t*)0x6000000015e2 = 0x0;
    *(uint8_t*)0x6000000015e1 = 0x0;
    *(uint128_t*)0x6000000015e0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x6000000015ff = 0x0;
    *(uint8_t*)0x6000000015fe = 0x0;
    *(uint8_t*)0x6000000015fd = 0x0;
    *(uint8_t*)0x6000000015fc = 0x0;
    *(uint8_t*)0x6000000015fb = 0x0;
    *(uint8_t*)0x6000000015fa = 0x0;
    *(uint8_t*)0x6000000015f9 = 0x0;
    *(uint8_t*)0x6000000015f8 = 0x0;
    *(uint8_t*)0x6000000015f7 = 0x0;
    *(uint8_t*)0x6000000015f6 = 0x0;
    *(uint8_t*)0x6000000015f5 = 0x0;
    *(uint8_t*)0x6000000015f4 = 0x0;
    *(uint8_t*)0x6000000015f3 = 0x0;
    *(uint8_t*)0x6000000015f2 = 0x0;
    *(uint8_t*)0x6000000015f1 = 0x0;
    *(uint128_t*)0x6000000015f0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000160f = 0x0;
    *(uint8_t*)0x60000000160e = 0x0;
    *(uint8_t*)0x60000000160d = 0x0;
    *(uint8_t*)0x60000000160c = 0x0;
    *(uint8_t*)0x60000000160b = 0x0;
    *(uint8_t*)0x60000000160a = 0x0;
    *(uint8_t*)0x600000001609 = 0x0;
    *(uint8_t*)0x600000001608 = 0x0;
    *(uint8_t*)0x600000001607 = 0x0;
    *(uint8_t*)0x600000001606 = 0x0;
    *(uint8_t*)0x600000001605 = 0x0;
    *(uint8_t*)0x600000001604 = 0x0;
    *(uint8_t*)0x600000001603 = 0x0;
    *(uint8_t*)0x600000001602 = 0x0;
    *(uint8_t*)0x600000001601 = 0x0;
    *(uint128_t*)0x600000001600 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000161f = 0x0;
    *(uint8_t*)0x60000000161e = 0x0;
    *(uint8_t*)0x60000000161d = 0x0;
    *(uint8_t*)0x60000000161c = 0x0;
    *(uint8_t*)0x60000000161b = 0x0;
    *(uint8_t*)0x60000000161a = 0x0;
    *(uint8_t*)0x600000001619 = 0x0;
    *(uint8_t*)0x600000001618 = 0x0;
    *(uint8_t*)0x600000001617 = 0x0;
    *(uint8_t*)0x600000001616 = 0x0;
    *(uint8_t*)0x600000001615 = 0x0;
    *(uint8_t*)0x600000001614 = 0x0;
    *(uint8_t*)0x600000001613 = 0x0;
    *(uint8_t*)0x600000001612 = 0x0;
    *(uint8_t*)0x600000001611 = 0x0;
    *(uint128_t*)0x600000001610 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000162f = 0x0;
    *(uint8_t*)0x60000000162e = 0x0;
    *(uint8_t*)0x60000000162d = 0x0;
    *(uint8_t*)0x60000000162c = 0x0;
    *(uint8_t*)0x60000000162b = 0x0;
    *(uint8_t*)0x60000000162a = 0x0;
    *(uint8_t*)0x600000001629 = 0x0;
    *(uint8_t*)0x600000001628 = 0x0;
    *(uint8_t*)0x600000001627 = 0x0;
    *(uint8_t*)0x600000001626 = 0x0;
    *(uint8_t*)0x600000001625 = 0x0;
    *(uint8_t*)0x600000001624 = 0x0;
    *(uint8_t*)0x600000001623 = 0x0;
    *(uint8_t*)0x600000001622 = 0x0;
    *(uint8_t*)0x600000001621 = 0x0;
    *(uint128_t*)0x600000001620 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000163f = 0x0;
    *(uint8_t*)0x60000000163e = 0x0;
    *(uint8_t*)0x60000000163d = 0x0;
    *(uint8_t*)0x60000000163c = 0x0;
    *(uint8_t*)0x60000000163b = 0x0;
    *(uint8_t*)0x60000000163a = 0x0;
    *(uint8_t*)0x600000001639 = 0x0;
    *(uint8_t*)0x600000001638 = 0x0;
    *(uint8_t*)0x600000001637 = 0x0;
    *(uint8_t*)0x600000001636 = 0x0;
    *(uint8_t*)0x600000001635 = 0x0;
    *(uint8_t*)0x600000001634 = 0x0;
    *(uint8_t*)0x600000001633 = 0x0;
    *(uint8_t*)0x600000001632 = 0x0;
    *(uint8_t*)0x600000001631 = 0x0;
    *(uint128_t*)0x600000001630 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x60000000164f = 0x0;
    *(uint8_t*)0x60000000164e = 0x0;
    *(uint8_t*)0x60000000164d = 0x0;
    *(uint8_t*)0x60000000164c = 0x0;
    *(uint8_t*)0x60000000164b = 0x0;
    *(uint8_t*)0x60000000164a = 0x0;
    *(uint8_t*)0x600000001649 = 0x0;
    *(uint8_t*)0x600000001648 = 0x0;
    *(uint8_t*)0x600000001647 = 0x0;
    *(uint8_t*)0x600000001646 = 0x0;
    *(uint8_t*)0x600000001645 = 0x0;
    *(uint8_t*)0x600000001644 = 0x0;
    *(uint8_t*)0x600000001643 = 0x0;
    *(uint8_t*)0x600000001642 = 0x0;
    *(uint8_t*)0x600000001641 = 0x0;
    *(uint128_t*)0x600000001640 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990d1d0;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x60000000165f = 0x0;
    *(uint8_t*)0x60000000165e = 0x0;
    *(uint8_t*)0x60000000165d = 0x0;
    *(uint8_t*)0x60000000165c = 0x0;
    *(uint8_t*)0x60000000165b = 0x0;
    *(uint8_t*)0x60000000165a = 0x0;
    *(uint8_t*)0x600000001659 = 0x0;
    *(uint8_t*)0x600000001658 = 0x0;
    *(uint8_t*)0x600000001657 = 0x0;
    *(uint8_t*)0x600000001656 = 0x0;
    *(uint8_t*)0x600000001655 = 0x0;
    *(uint8_t*)0x600000001654 = 0x0;
    *(uint8_t*)0x600000001653 = 0x0;
    *(uint8_t*)0x600000001652 = 0x0;
    *(uint8_t*)0x600000001651 = 0x0;
    *(uint128_t*)0x600000001650 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x60000000166f = 0x0;
    *(uint8_t*)0x60000000166e = 0x0;
    *(uint8_t*)0x60000000166d = 0x0;
    *(uint8_t*)0x60000000166c = 0x0;
    *(uint8_t*)0x60000000166b = 0x0;
    *(uint8_t*)0x60000000166a = 0x0;
    *(uint8_t*)0x600000001669 = 0x0;
    *(uint8_t*)0x600000001668 = 0x0;
    *(uint8_t*)0x600000001667 = 0x0;
    *(uint8_t*)0x600000001666 = 0x0;
    *(uint8_t*)0x600000001665 = 0x0;
    *(uint8_t*)0x600000001664 = 0x0;
    *(uint8_t*)0x600000001663 = 0x0;
    *(uint8_t*)0x600000001662 = 0x0;
    *(uint8_t*)0x600000001661 = 0x0;
    *(uint128_t*)0x600000001660 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x60000000167f = 0x0;
    *(uint8_t*)0x60000000167e = 0x0;
    *(uint8_t*)0x60000000167d = 0x0;
    *(uint8_t*)0x60000000167c = 0x0;
    *(uint8_t*)0x60000000167b = 0x0;
    *(uint8_t*)0x60000000167a = 0x0;
    *(uint8_t*)0x600000001679 = 0x0;
    *(uint8_t*)0x600000001678 = 0x0;
    *(uint8_t*)0x600000001677 = 0x0;
    *(uint8_t*)0x600000001676 = 0x0;
    *(uint8_t*)0x600000001675 = 0x0;
    *(uint8_t*)0x600000001674 = 0x0;
    *(uint8_t*)0x600000001673 = 0x0;
    *(uint8_t*)0x600000001672 = 0x0;
    *(uint8_t*)0x600000001671 = 0x0;
    *(uint128_t*)0x600000001670 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000168f = 0x0;
    *(uint8_t*)0x60000000168e = 0x0;
    *(uint8_t*)0x60000000168d = 0x0;
    *(uint8_t*)0x60000000168c = 0x0;
    *(uint8_t*)0x60000000168b = 0x0;
    *(uint8_t*)0x60000000168a = 0x0;
    *(uint8_t*)0x600000001689 = 0x0;
    *(uint8_t*)0x600000001688 = 0x0;
    *(uint8_t*)0x600000001687 = 0x0;
    *(uint8_t*)0x600000001686 = 0x0;
    *(uint8_t*)0x600000001685 = 0x0;
    *(uint8_t*)0x600000001684 = 0x0;
    *(uint8_t*)0x600000001683 = 0x0;
    *(uint8_t*)0x600000001682 = 0x0;
    *(uint8_t*)0x600000001681 = 0x0;
    *(uint128_t*)0x600000001680 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000169f = 0x0;
    *(uint8_t*)0x60000000169e = 0x0;
    *(uint8_t*)0x60000000169d = 0x0;
    *(uint8_t*)0x60000000169c = 0x0;
    *(uint8_t*)0x60000000169b = 0x0;
    *(uint8_t*)0x60000000169a = 0x0;
    *(uint8_t*)0x600000001699 = 0x0;
    *(uint8_t*)0x600000001698 = 0x0;
    *(uint8_t*)0x600000001697 = 0x0;
    *(uint8_t*)0x600000001696 = 0x0;
    *(uint8_t*)0x600000001695 = 0x0;
    *(uint8_t*)0x600000001694 = 0x0;
    *(uint8_t*)0x600000001693 = 0x0;
    *(uint8_t*)0x600000001692 = 0x0;
    *(uint8_t*)0x600000001691 = 0x0;
    *(uint128_t*)0x600000001690 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x6000000016af = 0x0;
    *(uint8_t*)0x6000000016ae = 0x0;
    *(uint8_t*)0x6000000016ad = 0x0;
    *(uint8_t*)0x6000000016ac = 0x0;
    *(uint8_t*)0x6000000016ab = 0x0;
    *(uint8_t*)0x6000000016aa = 0x0;
    *(uint8_t*)0x6000000016a9 = 0x0;
    *(uint8_t*)0x6000000016a8 = 0x0;
    *(uint8_t*)0x6000000016a7 = 0x0;
    *(uint8_t*)0x6000000016a6 = 0x0;
    *(uint8_t*)0x6000000016a5 = 0x0;
    *(uint8_t*)0x6000000016a4 = 0x0;
    *(uint8_t*)0x6000000016a3 = 0x0;
    *(uint8_t*)0x6000000016a2 = 0x0;
    *(uint8_t*)0x6000000016a1 = 0x0;
    *(uint128_t*)0x6000000016a0 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x6000000016bf = 0x0;
    *(uint8_t*)0x6000000016be = 0x0;
    *(uint8_t*)0x6000000016bd = 0x0;
    *(uint8_t*)0x6000000016bc = 0x0;
    *(uint8_t*)0x6000000016bb = 0x0;
    *(uint8_t*)0x6000000016ba = 0x0;
    *(uint8_t*)0x6000000016b9 = 0x0;
    *(uint8_t*)0x6000000016b8 = 0x0;
    *(uint8_t*)0x6000000016b7 = 0x0;
    *(uint8_t*)0x6000000016b6 = 0x0;
    *(uint8_t*)0x6000000016b5 = 0x0;
    *(uint8_t*)0x6000000016b4 = 0x0;
    *(uint8_t*)0x6000000016b3 = 0x0;
    *(uint8_t*)0x6000000016b2 = 0x0;
    *(uint8_t*)0x6000000016b1 = 0x0;
    *(uint128_t*)0x6000000016b0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x6000000016cf = 0x0;
    *(uint8_t*)0x6000000016ce = 0x0;
    *(uint8_t*)0x6000000016cd = 0x0;
    *(uint8_t*)0x6000000016cc = 0x0;
    *(uint8_t*)0x6000000016cb = 0x0;
    *(uint8_t*)0x6000000016ca = 0x0;
    *(uint8_t*)0x6000000016c9 = 0x0;
    *(uint8_t*)0x6000000016c8 = 0x0;
    *(uint8_t*)0x6000000016c7 = 0x0;
    *(uint8_t*)0x6000000016c6 = 0x0;
    *(uint8_t*)0x6000000016c5 = 0x0;
    *(uint8_t*)0x6000000016c4 = 0x0;
    *(uint8_t*)0x6000000016c3 = 0x0;
    *(uint8_t*)0x6000000016c2 = 0x0;
    *(uint8_t*)0x6000000016c1 = 0x0;
    *(uint128_t*)0x6000000016c0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990d150;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x6000000016df = 0x0;
    *(uint8_t*)0x6000000016de = 0x0;
    *(uint8_t*)0x6000000016dd = 0x0;
    *(uint8_t*)0x6000000016dc = 0x0;
    *(uint8_t*)0x6000000016db = 0x0;
    *(uint8_t*)0x6000000016da = 0x0;
    *(uint8_t*)0x6000000016d9 = 0x0;
    *(uint8_t*)0x6000000016d8 = 0x0;
    *(uint8_t*)0x6000000016d7 = 0x0;
    *(uint8_t*)0x6000000016d6 = 0x0;
    *(uint8_t*)0x6000000016d5 = 0x0;
    *(uint8_t*)0x6000000016d4 = 0x0;
    *(uint8_t*)0x6000000016d3 = 0x0;
    *(uint8_t*)0x6000000016d2 = 0x0;
    *(uint8_t*)0x6000000016d1 = 0x0;
    *(uint128_t*)0x6000000016d0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x6000000016ef = 0x0;
    *(uint8_t*)0x6000000016ee = 0x0;
    *(uint8_t*)0x6000000016ed = 0x0;
    *(uint8_t*)0x6000000016ec = 0x0;
    *(uint8_t*)0x6000000016eb = 0x0;
    *(uint8_t*)0x6000000016ea = 0x0;
    *(uint8_t*)0x6000000016e9 = 0x0;
    *(uint8_t*)0x6000000016e8 = 0x0;
    *(uint8_t*)0x6000000016e7 = 0x0;
    *(uint8_t*)0x6000000016e6 = 0x0;
    *(uint8_t*)0x6000000016e5 = 0x0;
    *(uint8_t*)0x6000000016e4 = 0x0;
    *(uint8_t*)0x6000000016e3 = 0x0;
    *(uint8_t*)0x6000000016e2 = 0x0;
    *(uint8_t*)0x6000000016e1 = 0x0;
    *(uint128_t*)0x6000000016e0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x6000000016ff = 0x0;
    *(uint8_t*)0x6000000016fe = 0x0;
    *(uint8_t*)0x6000000016fd = 0x0;
    *(uint8_t*)0x6000000016fc = 0x0;
    *(uint8_t*)0x6000000016fb = 0x0;
    *(uint8_t*)0x6000000016fa = 0x0;
    *(uint8_t*)0x6000000016f9 = 0x0;
    *(uint8_t*)0x6000000016f8 = 0x0;
    *(uint8_t*)0x6000000016f7 = 0x0;
    *(uint8_t*)0x6000000016f6 = 0x0;
    *(uint8_t*)0x6000000016f5 = 0x0;
    *(uint8_t*)0x6000000016f4 = 0x0;
    *(uint8_t*)0x6000000016f3 = 0x0;
    *(uint8_t*)0x6000000016f2 = 0x0;
    *(uint8_t*)0x6000000016f1 = 0x0;
    *(uint128_t*)0x6000000016f0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000170f = 0x0;
    *(uint8_t*)0x60000000170e = 0x0;
    *(uint8_t*)0x60000000170d = 0x0;
    *(uint8_t*)0x60000000170c = 0x0;
    *(uint8_t*)0x60000000170b = 0x0;
    *(uint8_t*)0x60000000170a = 0x0;
    *(uint8_t*)0x600000001709 = 0x0;
    *(uint8_t*)0x600000001708 = 0x0;
    *(uint8_t*)0x600000001707 = 0x0;
    *(uint8_t*)0x600000001706 = 0x0;
    *(uint8_t*)0x600000001705 = 0x0;
    *(uint8_t*)0x600000001704 = 0x0;
    *(uint8_t*)0x600000001703 = 0x0;
    *(uint8_t*)0x600000001702 = 0x0;
    *(uint8_t*)0x600000001701 = 0x0;
    *(uint128_t*)0x600000001700 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000171f = 0x0;
    *(uint8_t*)0x60000000171e = 0x0;
    *(uint8_t*)0x60000000171d = 0x0;
    *(uint8_t*)0x60000000171c = 0x0;
    *(uint8_t*)0x60000000171b = 0x0;
    *(uint8_t*)0x60000000171a = 0x0;
    *(uint8_t*)0x600000001719 = 0x0;
    *(uint8_t*)0x600000001718 = 0x0;
    *(uint8_t*)0x600000001717 = 0x0;
    *(uint8_t*)0x600000001716 = 0x0;
    *(uint8_t*)0x600000001715 = 0x0;
    *(uint8_t*)0x600000001714 = 0x0;
    *(uint8_t*)0x600000001713 = 0x0;
    *(uint8_t*)0x600000001712 = 0x0;
    *(uint8_t*)0x600000001711 = 0x0;
    *(uint128_t*)0x600000001710 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000172f = 0x0;
    *(uint8_t*)0x60000000172e = 0x0;
    *(uint8_t*)0x60000000172d = 0x0;
    *(uint8_t*)0x60000000172c = 0x0;
    *(uint8_t*)0x60000000172b = 0x0;
    *(uint8_t*)0x60000000172a = 0x0;
    *(uint8_t*)0x600000001729 = 0x0;
    *(uint8_t*)0x600000001728 = 0x0;
    *(uint8_t*)0x600000001727 = 0x0;
    *(uint8_t*)0x600000001726 = 0x0;
    *(uint8_t*)0x600000001725 = 0x0;
    *(uint8_t*)0x600000001724 = 0x0;
    *(uint8_t*)0x600000001723 = 0x0;
    *(uint8_t*)0x600000001722 = 0x0;
    *(uint8_t*)0x600000001721 = 0x0;
    *(uint128_t*)0x600000001720 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000173f = 0x0;
    *(uint8_t*)0x60000000173e = 0x0;
    *(uint8_t*)0x60000000173d = 0x0;
    *(uint8_t*)0x60000000173c = 0x0;
    *(uint8_t*)0x60000000173b = 0x0;
    *(uint8_t*)0x60000000173a = 0x0;
    *(uint8_t*)0x600000001739 = 0x0;
    *(uint8_t*)0x600000001738 = 0x0;
    *(uint8_t*)0x600000001737 = 0x0;
    *(uint8_t*)0x600000001736 = 0x0;
    *(uint8_t*)0x600000001735 = 0x0;
    *(uint8_t*)0x600000001734 = 0x0;
    *(uint8_t*)0x600000001733 = 0x0;
    *(uint8_t*)0x600000001732 = 0x0;
    *(uint8_t*)0x600000001731 = 0x0;
    *(uint128_t*)0x600000001730 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x60000000174f = 0x0;
    *(uint8_t*)0x60000000174e = 0x0;
    *(uint8_t*)0x60000000174d = 0x0;
    *(uint8_t*)0x60000000174c = 0x0;
    *(uint8_t*)0x60000000174b = 0x0;
    *(uint8_t*)0x60000000174a = 0x0;
    *(uint8_t*)0x600000001749 = 0x0;
    *(uint8_t*)0x600000001748 = 0x0;
    *(uint8_t*)0x600000001747 = 0x0;
    *(uint8_t*)0x600000001746 = 0x0;
    *(uint8_t*)0x600000001745 = 0x0;
    *(uint8_t*)0x600000001744 = 0x0;
    *(uint8_t*)0x600000001743 = 0x0;
    *(uint8_t*)0x600000001742 = 0x0;
    *(uint8_t*)0x600000001741 = 0x0;
    *(uint128_t*)0x600000001740 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990d0d0;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x60000000175f = 0x0;
    *(uint8_t*)0x60000000175e = 0x0;
    *(uint8_t*)0x60000000175d = 0x0;
    *(uint8_t*)0x60000000175c = 0x0;
    *(uint8_t*)0x60000000175b = 0x0;
    *(uint8_t*)0x60000000175a = 0x0;
    *(uint8_t*)0x600000001759 = 0x0;
    *(uint8_t*)0x600000001758 = 0x0;
    *(uint8_t*)0x600000001757 = 0x0;
    *(uint8_t*)0x600000001756 = 0x0;
    *(uint8_t*)0x600000001755 = 0x0;
    *(uint8_t*)0x600000001754 = 0x0;
    *(uint8_t*)0x600000001753 = 0x0;
    *(uint8_t*)0x600000001752 = 0x0;
    *(uint8_t*)0x600000001751 = 0x0;
    *(uint128_t*)0x600000001750 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x60000000176f = 0x0;
    *(uint8_t*)0x60000000176e = 0x0;
    *(uint8_t*)0x60000000176d = 0x0;
    *(uint8_t*)0x60000000176c = 0x0;
    *(uint8_t*)0x60000000176b = 0x0;
    *(uint8_t*)0x60000000176a = 0x0;
    *(uint8_t*)0x600000001769 = 0x0;
    *(uint8_t*)0x600000001768 = 0x0;
    *(uint8_t*)0x600000001767 = 0x0;
    *(uint8_t*)0x600000001766 = 0x0;
    *(uint8_t*)0x600000001765 = 0x0;
    *(uint8_t*)0x600000001764 = 0x0;
    *(uint8_t*)0x600000001763 = 0x0;
    *(uint8_t*)0x600000001762 = 0x0;
    *(uint8_t*)0x600000001761 = 0x0;
    *(uint128_t*)0x600000001760 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x60000000177f = 0x0;
    *(uint8_t*)0x60000000177e = 0x0;
    *(uint8_t*)0x60000000177d = 0x0;
    *(uint8_t*)0x60000000177c = 0x0;
    *(uint8_t*)0x60000000177b = 0x0;
    *(uint8_t*)0x60000000177a = 0x0;
    *(uint8_t*)0x600000001779 = 0x0;
    *(uint8_t*)0x600000001778 = 0x0;
    *(uint8_t*)0x600000001777 = 0x0;
    *(uint8_t*)0x600000001776 = 0x0;
    *(uint8_t*)0x600000001775 = 0x0;
    *(uint8_t*)0x600000001774 = 0x0;
    *(uint8_t*)0x600000001773 = 0x0;
    *(uint8_t*)0x600000001772 = 0x0;
    *(uint8_t*)0x600000001771 = 0x0;
    *(uint128_t*)0x600000001770 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000178f = 0x0;
    *(uint8_t*)0x60000000178e = 0x0;
    *(uint8_t*)0x60000000178d = 0x0;
    *(uint8_t*)0x60000000178c = 0x0;
    *(uint8_t*)0x60000000178b = 0x0;
    *(uint8_t*)0x60000000178a = 0x0;
    *(uint8_t*)0x600000001789 = 0x0;
    *(uint8_t*)0x600000001788 = 0x0;
    *(uint8_t*)0x600000001787 = 0x0;
    *(uint8_t*)0x600000001786 = 0x0;
    *(uint8_t*)0x600000001785 = 0x0;
    *(uint8_t*)0x600000001784 = 0x0;
    *(uint8_t*)0x600000001783 = 0x0;
    *(uint8_t*)0x600000001782 = 0x0;
    *(uint8_t*)0x600000001781 = 0x0;
    *(uint128_t*)0x600000001780 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000179f = 0x0;
    *(uint8_t*)0x60000000179e = 0x0;
    *(uint8_t*)0x60000000179d = 0x0;
    *(uint8_t*)0x60000000179c = 0x0;
    *(uint8_t*)0x60000000179b = 0x0;
    *(uint8_t*)0x60000000179a = 0x0;
    *(uint8_t*)0x600000001799 = 0x0;
    *(uint8_t*)0x600000001798 = 0x0;
    *(uint8_t*)0x600000001797 = 0x0;
    *(uint8_t*)0x600000001796 = 0x0;
    *(uint8_t*)0x600000001795 = 0x0;
    *(uint8_t*)0x600000001794 = 0x0;
    *(uint8_t*)0x600000001793 = 0x0;
    *(uint8_t*)0x600000001792 = 0x0;
    *(uint8_t*)0x600000001791 = 0x0;
    *(uint128_t*)0x600000001790 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x6000000017af = 0x0;
    *(uint8_t*)0x6000000017ae = 0x0;
    *(uint8_t*)0x6000000017ad = 0x0;
    *(uint8_t*)0x6000000017ac = 0x0;
    *(uint8_t*)0x6000000017ab = 0x0;
    *(uint8_t*)0x6000000017aa = 0x0;
    *(uint8_t*)0x6000000017a9 = 0x0;
    *(uint8_t*)0x6000000017a8 = 0x0;
    *(uint8_t*)0x6000000017a7 = 0x0;
    *(uint8_t*)0x6000000017a6 = 0x0;
    *(uint8_t*)0x6000000017a5 = 0x0;
    *(uint8_t*)0x6000000017a4 = 0x0;
    *(uint8_t*)0x6000000017a3 = 0x0;
    *(uint8_t*)0x6000000017a2 = 0x0;
    *(uint8_t*)0x6000000017a1 = 0x0;
    *(uint128_t*)0x6000000017a0 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x6000000017bf = 0x0;
    *(uint8_t*)0x6000000017be = 0x0;
    *(uint8_t*)0x6000000017bd = 0x0;
    *(uint8_t*)0x6000000017bc = 0x0;
    *(uint8_t*)0x6000000017bb = 0x0;
    *(uint8_t*)0x6000000017ba = 0x0;
    *(uint8_t*)0x6000000017b9 = 0x0;
    *(uint8_t*)0x6000000017b8 = 0x0;
    *(uint8_t*)0x6000000017b7 = 0x0;
    *(uint8_t*)0x6000000017b6 = 0x0;
    *(uint8_t*)0x6000000017b5 = 0x0;
    *(uint8_t*)0x6000000017b4 = 0x0;
    *(uint8_t*)0x6000000017b3 = 0x0;
    *(uint8_t*)0x6000000017b2 = 0x0;
    *(uint8_t*)0x6000000017b1 = 0x0;
    *(uint128_t*)0x6000000017b0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x6000000017cf = 0x0;
    *(uint8_t*)0x6000000017ce = 0x0;
    *(uint8_t*)0x6000000017cd = 0x0;
    *(uint8_t*)0x6000000017cc = 0x0;
    *(uint8_t*)0x6000000017cb = 0x0;
    *(uint8_t*)0x6000000017ca = 0x0;
    *(uint8_t*)0x6000000017c9 = 0x0;
    *(uint8_t*)0x6000000017c8 = 0x0;
    *(uint8_t*)0x6000000017c7 = 0x0;
    *(uint8_t*)0x6000000017c6 = 0x0;
    *(uint8_t*)0x6000000017c5 = 0x0;
    *(uint8_t*)0x6000000017c4 = 0x0;
    *(uint8_t*)0x6000000017c3 = 0x0;
    *(uint8_t*)0x6000000017c2 = 0x0;
    *(uint8_t*)0x6000000017c1 = 0x0;
    *(uint128_t*)0x6000000017c0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990d050;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x6000000017df = 0x0;
    *(uint8_t*)0x6000000017de = 0x0;
    *(uint8_t*)0x6000000017dd = 0x0;
    *(uint8_t*)0x6000000017dc = 0x0;
    *(uint8_t*)0x6000000017db = 0x0;
    *(uint8_t*)0x6000000017da = 0x0;
    *(uint8_t*)0x6000000017d9 = 0x0;
    *(uint8_t*)0x6000000017d8 = 0x0;
    *(uint8_t*)0x6000000017d7 = 0x0;
    *(uint8_t*)0x6000000017d6 = 0x0;
    *(uint8_t*)0x6000000017d5 = 0x0;
    *(uint8_t*)0x6000000017d4 = 0x0;
    *(uint8_t*)0x6000000017d3 = 0x0;
    *(uint8_t*)0x6000000017d2 = 0x0;
    *(uint8_t*)0x6000000017d1 = 0x0;
    *(uint128_t*)0x6000000017d0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x6000000017ef = 0x0;
    *(uint8_t*)0x6000000017ee = 0x0;
    *(uint8_t*)0x6000000017ed = 0x0;
    *(uint8_t*)0x6000000017ec = 0x0;
    *(uint8_t*)0x6000000017eb = 0x0;
    *(uint8_t*)0x6000000017ea = 0x0;
    *(uint8_t*)0x6000000017e9 = 0x0;
    *(uint8_t*)0x6000000017e8 = 0x0;
    *(uint8_t*)0x6000000017e7 = 0x0;
    *(uint8_t*)0x6000000017e6 = 0x0;
    *(uint8_t*)0x6000000017e5 = 0x0;
    *(uint8_t*)0x6000000017e4 = 0x0;
    *(uint8_t*)0x6000000017e3 = 0x0;
    *(uint8_t*)0x6000000017e2 = 0x0;
    *(uint8_t*)0x6000000017e1 = 0x0;
    *(uint128_t*)0x6000000017e0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x6000000017ff = 0x0;
    *(uint8_t*)0x6000000017fe = 0x0;
    *(uint8_t*)0x6000000017fd = 0x0;
    *(uint8_t*)0x6000000017fc = 0x0;
    *(uint8_t*)0x6000000017fb = 0x0;
    *(uint8_t*)0x6000000017fa = 0x0;
    *(uint8_t*)0x6000000017f9 = 0x0;
    *(uint8_t*)0x6000000017f8 = 0x0;
    *(uint8_t*)0x6000000017f7 = 0x0;
    *(uint8_t*)0x6000000017f6 = 0x0;
    *(uint8_t*)0x6000000017f5 = 0x0;
    *(uint8_t*)0x6000000017f4 = 0x0;
    *(uint8_t*)0x6000000017f3 = 0x0;
    *(uint8_t*)0x6000000017f2 = 0x0;
    *(uint8_t*)0x6000000017f1 = 0x0;
    *(uint128_t*)0x6000000017f0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000180f = 0x0;
    *(uint8_t*)0x60000000180e = 0x0;
    *(uint8_t*)0x60000000180d = 0x0;
    *(uint8_t*)0x60000000180c = 0x0;
    *(uint8_t*)0x60000000180b = 0x0;
    *(uint8_t*)0x60000000180a = 0x0;
    *(uint8_t*)0x600000001809 = 0x0;
    *(uint8_t*)0x600000001808 = 0x0;
    *(uint8_t*)0x600000001807 = 0x0;
    *(uint8_t*)0x600000001806 = 0x0;
    *(uint8_t*)0x600000001805 = 0x0;
    *(uint8_t*)0x600000001804 = 0x0;
    *(uint8_t*)0x600000001803 = 0x0;
    *(uint8_t*)0x600000001802 = 0x0;
    *(uint8_t*)0x600000001801 = 0x0;
    *(uint128_t*)0x600000001800 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000181f = 0x0;
    *(uint8_t*)0x60000000181e = 0x0;
    *(uint8_t*)0x60000000181d = 0x0;
    *(uint8_t*)0x60000000181c = 0x0;
    *(uint8_t*)0x60000000181b = 0x0;
    *(uint8_t*)0x60000000181a = 0x0;
    *(uint8_t*)0x600000001819 = 0x0;
    *(uint8_t*)0x600000001818 = 0x0;
    *(uint8_t*)0x600000001817 = 0x0;
    *(uint8_t*)0x600000001816 = 0x0;
    *(uint8_t*)0x600000001815 = 0x0;
    *(uint8_t*)0x600000001814 = 0x0;
    *(uint8_t*)0x600000001813 = 0x0;
    *(uint8_t*)0x600000001812 = 0x0;
    *(uint8_t*)0x600000001811 = 0x0;
    *(uint128_t*)0x600000001810 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000182f = 0x0;
    *(uint8_t*)0x60000000182e = 0x0;
    *(uint8_t*)0x60000000182d = 0x0;
    *(uint8_t*)0x60000000182c = 0x0;
    *(uint8_t*)0x60000000182b = 0x0;
    *(uint8_t*)0x60000000182a = 0x0;
    *(uint8_t*)0x600000001829 = 0x0;
    *(uint8_t*)0x600000001828 = 0x0;
    *(uint8_t*)0x600000001827 = 0x0;
    *(uint8_t*)0x600000001826 = 0x0;
    *(uint8_t*)0x600000001825 = 0x0;
    *(uint8_t*)0x600000001824 = 0x0;
    *(uint8_t*)0x600000001823 = 0x0;
    *(uint8_t*)0x600000001822 = 0x0;
    *(uint8_t*)0x600000001821 = 0x0;
    *(uint128_t*)0x600000001820 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000183f = 0x0;
    *(uint8_t*)0x60000000183e = 0x0;
    *(uint8_t*)0x60000000183d = 0x0;
    *(uint8_t*)0x60000000183c = 0x0;
    *(uint8_t*)0x60000000183b = 0x0;
    *(uint8_t*)0x60000000183a = 0x0;
    *(uint8_t*)0x600000001839 = 0x0;
    *(uint8_t*)0x600000001838 = 0x0;
    *(uint8_t*)0x600000001837 = 0x0;
    *(uint8_t*)0x600000001836 = 0x0;
    *(uint8_t*)0x600000001835 = 0x0;
    *(uint8_t*)0x600000001834 = 0x0;
    *(uint8_t*)0x600000001833 = 0x0;
    *(uint8_t*)0x600000001832 = 0x0;
    *(uint8_t*)0x600000001831 = 0x0;
    *(uint128_t*)0x600000001830 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x60000000184f = 0x0;
    *(uint8_t*)0x60000000184e = 0x0;
    *(uint8_t*)0x60000000184d = 0x0;
    *(uint8_t*)0x60000000184c = 0x0;
    *(uint8_t*)0x60000000184b = 0x0;
    *(uint8_t*)0x60000000184a = 0x0;
    *(uint8_t*)0x600000001849 = 0x0;
    *(uint8_t*)0x600000001848 = 0x0;
    *(uint8_t*)0x600000001847 = 0x0;
    *(uint8_t*)0x600000001846 = 0x0;
    *(uint8_t*)0x600000001845 = 0x0;
    *(uint8_t*)0x600000001844 = 0x0;
    *(uint8_t*)0x600000001843 = 0x0;
    *(uint8_t*)0x600000001842 = 0x0;
    *(uint8_t*)0x600000001841 = 0x0;
    *(uint128_t*)0x600000001840 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990cfd0;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x60000000185f = 0x0;
    *(uint8_t*)0x60000000185e = 0x0;
    *(uint8_t*)0x60000000185d = 0x0;
    *(uint8_t*)0x60000000185c = 0x0;
    *(uint8_t*)0x60000000185b = 0x0;
    *(uint8_t*)0x60000000185a = 0x0;
    *(uint8_t*)0x600000001859 = 0x0;
    *(uint8_t*)0x600000001858 = 0x0;
    *(uint8_t*)0x600000001857 = 0x0;
    *(uint8_t*)0x600000001856 = 0x0;
    *(uint8_t*)0x600000001855 = 0x0;
    *(uint8_t*)0x600000001854 = 0x0;
    *(uint8_t*)0x600000001853 = 0x0;
    *(uint8_t*)0x600000001852 = 0x0;
    *(uint8_t*)0x600000001851 = 0x0;
    *(uint128_t*)0x600000001850 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x60000000186f = 0x0;
    *(uint8_t*)0x60000000186e = 0x0;
    *(uint8_t*)0x60000000186d = 0x0;
    *(uint8_t*)0x60000000186c = 0x0;
    *(uint8_t*)0x60000000186b = 0x0;
    *(uint8_t*)0x60000000186a = 0x0;
    *(uint8_t*)0x600000001869 = 0x0;
    *(uint8_t*)0x600000001868 = 0x0;
    *(uint8_t*)0x600000001867 = 0x0;
    *(uint8_t*)0x600000001866 = 0x0;
    *(uint8_t*)0x600000001865 = 0x0;
    *(uint8_t*)0x600000001864 = 0x0;
    *(uint8_t*)0x600000001863 = 0x0;
    *(uint8_t*)0x600000001862 = 0x0;
    *(uint8_t*)0x600000001861 = 0x0;
    *(uint128_t*)0x600000001860 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x60000000187f = 0x0;
    *(uint8_t*)0x60000000187e = 0x0;
    *(uint8_t*)0x60000000187d = 0x0;
    *(uint8_t*)0x60000000187c = 0x0;
    *(uint8_t*)0x60000000187b = 0x0;
    *(uint8_t*)0x60000000187a = 0x0;
    *(uint8_t*)0x600000001879 = 0x0;
    *(uint8_t*)0x600000001878 = 0x0;
    *(uint8_t*)0x600000001877 = 0x0;
    *(uint8_t*)0x600000001876 = 0x0;
    *(uint8_t*)0x600000001875 = 0x0;
    *(uint8_t*)0x600000001874 = 0x0;
    *(uint8_t*)0x600000001873 = 0x0;
    *(uint8_t*)0x600000001872 = 0x0;
    *(uint8_t*)0x600000001871 = 0x0;
    *(uint128_t*)0x600000001870 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000188f = 0x0;
    *(uint8_t*)0x60000000188e = 0x0;
    *(uint8_t*)0x60000000188d = 0x0;
    *(uint8_t*)0x60000000188c = 0x0;
    *(uint8_t*)0x60000000188b = 0x0;
    *(uint8_t*)0x60000000188a = 0x0;
    *(uint8_t*)0x600000001889 = 0x0;
    *(uint8_t*)0x600000001888 = 0x0;
    *(uint8_t*)0x600000001887 = 0x0;
    *(uint8_t*)0x600000001886 = 0x0;
    *(uint8_t*)0x600000001885 = 0x0;
    *(uint8_t*)0x600000001884 = 0x0;
    *(uint8_t*)0x600000001883 = 0x0;
    *(uint8_t*)0x600000001882 = 0x0;
    *(uint8_t*)0x600000001881 = 0x0;
    *(uint128_t*)0x600000001880 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000189f = 0x0;
    *(uint8_t*)0x60000000189e = 0x0;
    *(uint8_t*)0x60000000189d = 0x0;
    *(uint8_t*)0x60000000189c = 0x0;
    *(uint8_t*)0x60000000189b = 0x0;
    *(uint8_t*)0x60000000189a = 0x0;
    *(uint8_t*)0x600000001899 = 0x0;
    *(uint8_t*)0x600000001898 = 0x0;
    *(uint8_t*)0x600000001897 = 0x0;
    *(uint8_t*)0x600000001896 = 0x0;
    *(uint8_t*)0x600000001895 = 0x0;
    *(uint8_t*)0x600000001894 = 0x0;
    *(uint8_t*)0x600000001893 = 0x0;
    *(uint8_t*)0x600000001892 = 0x0;
    *(uint8_t*)0x600000001891 = 0x0;
    *(uint128_t*)0x600000001890 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x6000000018af = 0x0;
    *(uint8_t*)0x6000000018ae = 0x0;
    *(uint8_t*)0x6000000018ad = 0x0;
    *(uint8_t*)0x6000000018ac = 0x0;
    *(uint8_t*)0x6000000018ab = 0x0;
    *(uint8_t*)0x6000000018aa = 0x0;
    *(uint8_t*)0x6000000018a9 = 0x0;
    *(uint8_t*)0x6000000018a8 = 0x0;
    *(uint8_t*)0x6000000018a7 = 0x0;
    *(uint8_t*)0x6000000018a6 = 0x0;
    *(uint8_t*)0x6000000018a5 = 0x0;
    *(uint8_t*)0x6000000018a4 = 0x0;
    *(uint8_t*)0x6000000018a3 = 0x0;
    *(uint8_t*)0x6000000018a2 = 0x0;
    *(uint8_t*)0x6000000018a1 = 0x0;
    *(uint128_t*)0x6000000018a0 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x6000000018bf = 0x0;
    *(uint8_t*)0x6000000018be = 0x0;
    *(uint8_t*)0x6000000018bd = 0x0;
    *(uint8_t*)0x6000000018bc = 0x0;
    *(uint8_t*)0x6000000018bb = 0x0;
    *(uint8_t*)0x6000000018ba = 0x0;
    *(uint8_t*)0x6000000018b9 = 0x0;
    *(uint8_t*)0x6000000018b8 = 0x0;
    *(uint8_t*)0x6000000018b7 = 0x0;
    *(uint8_t*)0x6000000018b6 = 0x0;
    *(uint8_t*)0x6000000018b5 = 0x0;
    *(uint8_t*)0x6000000018b4 = 0x0;
    *(uint8_t*)0x6000000018b3 = 0x0;
    *(uint8_t*)0x6000000018b2 = 0x0;
    *(uint8_t*)0x6000000018b1 = 0x0;
    *(uint128_t*)0x6000000018b0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x6000000018cf = 0x0;
    *(uint8_t*)0x6000000018ce = 0x0;
    *(uint8_t*)0x6000000018cd = 0x0;
    *(uint8_t*)0x6000000018cc = 0x0;
    *(uint8_t*)0x6000000018cb = 0x0;
    *(uint8_t*)0x6000000018ca = 0x0;
    *(uint8_t*)0x6000000018c9 = 0x0;
    *(uint8_t*)0x6000000018c8 = 0x0;
    *(uint8_t*)0x6000000018c7 = 0x0;
    *(uint8_t*)0x6000000018c6 = 0x0;
    *(uint8_t*)0x6000000018c5 = 0x0;
    *(uint8_t*)0x6000000018c4 = 0x0;
    *(uint8_t*)0x6000000018c3 = 0x0;
    *(uint8_t*)0x6000000018c2 = 0x0;
    *(uint8_t*)0x6000000018c1 = 0x0;
    *(uint128_t*)0x6000000018c0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990cf50;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x6000000018df = 0x0;
    *(uint8_t*)0x6000000018de = 0x0;
    *(uint8_t*)0x6000000018dd = 0x0;
    *(uint8_t*)0x6000000018dc = 0x0;
    *(uint8_t*)0x6000000018db = 0x0;
    *(uint8_t*)0x6000000018da = 0x0;
    *(uint8_t*)0x6000000018d9 = 0x0;
    *(uint8_t*)0x6000000018d8 = 0x0;
    *(uint8_t*)0x6000000018d7 = 0x0;
    *(uint8_t*)0x6000000018d6 = 0x0;
    *(uint8_t*)0x6000000018d5 = 0x0;
    *(uint8_t*)0x6000000018d4 = 0x0;
    *(uint8_t*)0x6000000018d3 = 0x0;
    *(uint8_t*)0x6000000018d2 = 0x0;
    *(uint8_t*)0x6000000018d1 = 0x0;
    *(uint128_t*)0x6000000018d0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x6000000018ef = 0x0;
    *(uint8_t*)0x6000000018ee = 0x0;
    *(uint8_t*)0x6000000018ed = 0x0;
    *(uint8_t*)0x6000000018ec = 0x0;
    *(uint8_t*)0x6000000018eb = 0x0;
    *(uint8_t*)0x6000000018ea = 0x0;
    *(uint8_t*)0x6000000018e9 = 0x0;
    *(uint8_t*)0x6000000018e8 = 0x0;
    *(uint8_t*)0x6000000018e7 = 0x0;
    *(uint8_t*)0x6000000018e6 = 0x0;
    *(uint8_t*)0x6000000018e5 = 0x0;
    *(uint8_t*)0x6000000018e4 = 0x0;
    *(uint8_t*)0x6000000018e3 = 0x0;
    *(uint8_t*)0x6000000018e2 = 0x0;
    *(uint8_t*)0x6000000018e1 = 0x0;
    *(uint128_t*)0x6000000018e0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x6000000018ff = 0x0;
    *(uint8_t*)0x6000000018fe = 0x0;
    *(uint8_t*)0x6000000018fd = 0x0;
    *(uint8_t*)0x6000000018fc = 0x0;
    *(uint8_t*)0x6000000018fb = 0x0;
    *(uint8_t*)0x6000000018fa = 0x0;
    *(uint8_t*)0x6000000018f9 = 0x0;
    *(uint8_t*)0x6000000018f8 = 0x0;
    *(uint8_t*)0x6000000018f7 = 0x0;
    *(uint8_t*)0x6000000018f6 = 0x0;
    *(uint8_t*)0x6000000018f5 = 0x0;
    *(uint8_t*)0x6000000018f4 = 0x0;
    *(uint8_t*)0x6000000018f3 = 0x0;
    *(uint8_t*)0x6000000018f2 = 0x0;
    *(uint8_t*)0x6000000018f1 = 0x0;
    *(uint128_t*)0x6000000018f0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000190f = 0x0;
    *(uint8_t*)0x60000000190e = 0x0;
    *(uint8_t*)0x60000000190d = 0x0;
    *(uint8_t*)0x60000000190c = 0x0;
    *(uint8_t*)0x60000000190b = 0x0;
    *(uint8_t*)0x60000000190a = 0x0;
    *(uint8_t*)0x600000001909 = 0x0;
    *(uint8_t*)0x600000001908 = 0x0;
    *(uint8_t*)0x600000001907 = 0x0;
    *(uint8_t*)0x600000001906 = 0x0;
    *(uint8_t*)0x600000001905 = 0x0;
    *(uint8_t*)0x600000001904 = 0x0;
    *(uint8_t*)0x600000001903 = 0x0;
    *(uint8_t*)0x600000001902 = 0x0;
    *(uint8_t*)0x600000001901 = 0x0;
    *(uint128_t*)0x600000001900 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000191f = 0x0;
    *(uint8_t*)0x60000000191e = 0x0;
    *(uint8_t*)0x60000000191d = 0x0;
    *(uint8_t*)0x60000000191c = 0x0;
    *(uint8_t*)0x60000000191b = 0x0;
    *(uint8_t*)0x60000000191a = 0x0;
    *(uint8_t*)0x600000001919 = 0x0;
    *(uint8_t*)0x600000001918 = 0x0;
    *(uint8_t*)0x600000001917 = 0x0;
    *(uint8_t*)0x600000001916 = 0x0;
    *(uint8_t*)0x600000001915 = 0x0;
    *(uint8_t*)0x600000001914 = 0x0;
    *(uint8_t*)0x600000001913 = 0x0;
    *(uint8_t*)0x600000001912 = 0x0;
    *(uint8_t*)0x600000001911 = 0x0;
    *(uint128_t*)0x600000001910 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000192f = 0x0;
    *(uint8_t*)0x60000000192e = 0x0;
    *(uint8_t*)0x60000000192d = 0x0;
    *(uint8_t*)0x60000000192c = 0x0;
    *(uint8_t*)0x60000000192b = 0x0;
    *(uint8_t*)0x60000000192a = 0x0;
    *(uint8_t*)0x600000001929 = 0x0;
    *(uint8_t*)0x600000001928 = 0x0;
    *(uint8_t*)0x600000001927 = 0x0;
    *(uint8_t*)0x600000001926 = 0x0;
    *(uint8_t*)0x600000001925 = 0x0;
    *(uint8_t*)0x600000001924 = 0x0;
    *(uint8_t*)0x600000001923 = 0x0;
    *(uint8_t*)0x600000001922 = 0x0;
    *(uint8_t*)0x600000001921 = 0x0;
    *(uint128_t*)0x600000001920 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000193f = 0x0;
    *(uint8_t*)0x60000000193e = 0x0;
    *(uint8_t*)0x60000000193d = 0x0;
    *(uint8_t*)0x60000000193c = 0x0;
    *(uint8_t*)0x60000000193b = 0x0;
    *(uint8_t*)0x60000000193a = 0x0;
    *(uint8_t*)0x600000001939 = 0x0;
    *(uint8_t*)0x600000001938 = 0x0;
    *(uint8_t*)0x600000001937 = 0x0;
    *(uint8_t*)0x600000001936 = 0x0;
    *(uint8_t*)0x600000001935 = 0x0;
    *(uint8_t*)0x600000001934 = 0x0;
    *(uint8_t*)0x600000001933 = 0x0;
    *(uint8_t*)0x600000001932 = 0x0;
    *(uint8_t*)0x600000001931 = 0x0;
    *(uint128_t*)0x600000001930 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x60000000194f = 0x0;
    *(uint8_t*)0x60000000194e = 0x0;
    *(uint8_t*)0x60000000194d = 0x0;
    *(uint8_t*)0x60000000194c = 0x0;
    *(uint8_t*)0x60000000194b = 0x0;
    *(uint8_t*)0x60000000194a = 0x0;
    *(uint8_t*)0x600000001949 = 0x0;
    *(uint8_t*)0x600000001948 = 0x0;
    *(uint8_t*)0x600000001947 = 0x0;
    *(uint8_t*)0x600000001946 = 0x0;
    *(uint8_t*)0x600000001945 = 0x0;
    *(uint8_t*)0x600000001944 = 0x0;
    *(uint8_t*)0x600000001943 = 0x0;
    *(uint8_t*)0x600000001942 = 0x0;
    *(uint8_t*)0x600000001941 = 0x0;
    *(uint128_t*)0x600000001940 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990ced0;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x60000000195f = 0x0;
    *(uint8_t*)0x60000000195e = 0x0;
    *(uint8_t*)0x60000000195d = 0x0;
    *(uint8_t*)0x60000000195c = 0x0;
    *(uint8_t*)0x60000000195b = 0x0;
    *(uint8_t*)0x60000000195a = 0x0;
    *(uint8_t*)0x600000001959 = 0x0;
    *(uint8_t*)0x600000001958 = 0x0;
    *(uint8_t*)0x600000001957 = 0x0;
    *(uint8_t*)0x600000001956 = 0x0;
    *(uint8_t*)0x600000001955 = 0x0;
    *(uint8_t*)0x600000001954 = 0x0;
    *(uint8_t*)0x600000001953 = 0x0;
    *(uint8_t*)0x600000001952 = 0x0;
    *(uint8_t*)0x600000001951 = 0x0;
    *(uint128_t*)0x600000001950 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x60000000196f = 0x0;
    *(uint8_t*)0x60000000196e = 0x0;
    *(uint8_t*)0x60000000196d = 0x0;
    *(uint8_t*)0x60000000196c = 0x0;
    *(uint8_t*)0x60000000196b = 0x0;
    *(uint8_t*)0x60000000196a = 0x0;
    *(uint8_t*)0x600000001969 = 0x0;
    *(uint8_t*)0x600000001968 = 0x0;
    *(uint8_t*)0x600000001967 = 0x0;
    *(uint8_t*)0x600000001966 = 0x0;
    *(uint8_t*)0x600000001965 = 0x0;
    *(uint8_t*)0x600000001964 = 0x0;
    *(uint8_t*)0x600000001963 = 0x0;
    *(uint8_t*)0x600000001962 = 0x0;
    *(uint8_t*)0x600000001961 = 0x0;
    *(uint128_t*)0x600000001960 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x60000000197f = 0x0;
    *(uint8_t*)0x60000000197e = 0x0;
    *(uint8_t*)0x60000000197d = 0x0;
    *(uint8_t*)0x60000000197c = 0x0;
    *(uint8_t*)0x60000000197b = 0x0;
    *(uint8_t*)0x60000000197a = 0x0;
    *(uint8_t*)0x600000001979 = 0x0;
    *(uint8_t*)0x600000001978 = 0x0;
    *(uint8_t*)0x600000001977 = 0x0;
    *(uint8_t*)0x600000001976 = 0x0;
    *(uint8_t*)0x600000001975 = 0x0;
    *(uint8_t*)0x600000001974 = 0x0;
    *(uint8_t*)0x600000001973 = 0x0;
    *(uint8_t*)0x600000001972 = 0x0;
    *(uint8_t*)0x600000001971 = 0x0;
    *(uint128_t*)0x600000001970 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000198f = 0x0;
    *(uint8_t*)0x60000000198e = 0x0;
    *(uint8_t*)0x60000000198d = 0x0;
    *(uint8_t*)0x60000000198c = 0x0;
    *(uint8_t*)0x60000000198b = 0x0;
    *(uint8_t*)0x60000000198a = 0x0;
    *(uint8_t*)0x600000001989 = 0x0;
    *(uint8_t*)0x600000001988 = 0x0;
    *(uint8_t*)0x600000001987 = 0x0;
    *(uint8_t*)0x600000001986 = 0x0;
    *(uint8_t*)0x600000001985 = 0x0;
    *(uint8_t*)0x600000001984 = 0x0;
    *(uint8_t*)0x600000001983 = 0x0;
    *(uint8_t*)0x600000001982 = 0x0;
    *(uint8_t*)0x600000001981 = 0x0;
    *(uint128_t*)0x600000001980 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000199f = 0x0;
    *(uint8_t*)0x60000000199e = 0x0;
    *(uint8_t*)0x60000000199d = 0x0;
    *(uint8_t*)0x60000000199c = 0x0;
    *(uint8_t*)0x60000000199b = 0x0;
    *(uint8_t*)0x60000000199a = 0x0;
    *(uint8_t*)0x600000001999 = 0x0;
    *(uint8_t*)0x600000001998 = 0x0;
    *(uint8_t*)0x600000001997 = 0x0;
    *(uint8_t*)0x600000001996 = 0x0;
    *(uint8_t*)0x600000001995 = 0x0;
    *(uint8_t*)0x600000001994 = 0x0;
    *(uint8_t*)0x600000001993 = 0x0;
    *(uint8_t*)0x600000001992 = 0x0;
    *(uint8_t*)0x600000001991 = 0x0;
    *(uint128_t*)0x600000001990 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x6000000019af = 0x0;
    *(uint8_t*)0x6000000019ae = 0x0;
    *(uint8_t*)0x6000000019ad = 0x0;
    *(uint8_t*)0x6000000019ac = 0x0;
    *(uint8_t*)0x6000000019ab = 0x0;
    *(uint8_t*)0x6000000019aa = 0x0;
    *(uint8_t*)0x6000000019a9 = 0x0;
    *(uint8_t*)0x6000000019a8 = 0x0;
    *(uint8_t*)0x6000000019a7 = 0x0;
    *(uint8_t*)0x6000000019a6 = 0x0;
    *(uint8_t*)0x6000000019a5 = 0x0;
    *(uint8_t*)0x6000000019a4 = 0x0;
    *(uint8_t*)0x6000000019a3 = 0x0;
    *(uint8_t*)0x6000000019a2 = 0x0;
    *(uint8_t*)0x6000000019a1 = 0x0;
    *(uint128_t*)0x6000000019a0 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x6000000019bf = 0x0;
    *(uint8_t*)0x6000000019be = 0x0;
    *(uint8_t*)0x6000000019bd = 0x0;
    *(uint8_t*)0x6000000019bc = 0x0;
    *(uint8_t*)0x6000000019bb = 0x0;
    *(uint8_t*)0x6000000019ba = 0x0;
    *(uint8_t*)0x6000000019b9 = 0x0;
    *(uint8_t*)0x6000000019b8 = 0x0;
    *(uint8_t*)0x6000000019b7 = 0x0;
    *(uint8_t*)0x6000000019b6 = 0x0;
    *(uint8_t*)0x6000000019b5 = 0x0;
    *(uint8_t*)0x6000000019b4 = 0x0;
    *(uint8_t*)0x6000000019b3 = 0x0;
    *(uint8_t*)0x6000000019b2 = 0x0;
    *(uint8_t*)0x6000000019b1 = 0x0;
    *(uint128_t*)0x6000000019b0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x6000000019cf = 0x0;
    *(uint8_t*)0x6000000019ce = 0x0;
    *(uint8_t*)0x6000000019cd = 0x0;
    *(uint8_t*)0x6000000019cc = 0x0;
    *(uint8_t*)0x6000000019cb = 0x0;
    *(uint8_t*)0x6000000019ca = 0x0;
    *(uint8_t*)0x6000000019c9 = 0x0;
    *(uint8_t*)0x6000000019c8 = 0x0;
    *(uint8_t*)0x6000000019c7 = 0x0;
    *(uint8_t*)0x6000000019c6 = 0x0;
    *(uint8_t*)0x6000000019c5 = 0x0;
    *(uint8_t*)0x6000000019c4 = 0x0;
    *(uint8_t*)0x6000000019c3 = 0x0;
    *(uint8_t*)0x6000000019c2 = 0x0;
    *(uint8_t*)0x6000000019c1 = 0x0;
    *(uint128_t*)0x6000000019c0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990ce50;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x6000000019df = 0x0;
    *(uint8_t*)0x6000000019de = 0x0;
    *(uint8_t*)0x6000000019dd = 0x0;
    *(uint8_t*)0x6000000019dc = 0x0;
    *(uint8_t*)0x6000000019db = 0x0;
    *(uint8_t*)0x6000000019da = 0x0;
    *(uint8_t*)0x6000000019d9 = 0x0;
    *(uint8_t*)0x6000000019d8 = 0x0;
    *(uint8_t*)0x6000000019d7 = 0x0;
    *(uint8_t*)0x6000000019d6 = 0x0;
    *(uint8_t*)0x6000000019d5 = 0x0;
    *(uint8_t*)0x6000000019d4 = 0x0;
    *(uint8_t*)0x6000000019d3 = 0x0;
    *(uint8_t*)0x6000000019d2 = 0x0;
    *(uint8_t*)0x6000000019d1 = 0x0;
    *(uint128_t*)0x6000000019d0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x6000000019ef = 0x0;
    *(uint8_t*)0x6000000019ee = 0x0;
    *(uint8_t*)0x6000000019ed = 0x0;
    *(uint8_t*)0x6000000019ec = 0x0;
    *(uint8_t*)0x6000000019eb = 0x0;
    *(uint8_t*)0x6000000019ea = 0x0;
    *(uint8_t*)0x6000000019e9 = 0x0;
    *(uint8_t*)0x6000000019e8 = 0x0;
    *(uint8_t*)0x6000000019e7 = 0x0;
    *(uint8_t*)0x6000000019e6 = 0x0;
    *(uint8_t*)0x6000000019e5 = 0x0;
    *(uint8_t*)0x6000000019e4 = 0x0;
    *(uint8_t*)0x6000000019e3 = 0x0;
    *(uint8_t*)0x6000000019e2 = 0x0;
    *(uint8_t*)0x6000000019e1 = 0x0;
    *(uint128_t*)0x6000000019e0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x6000000019ff = 0x0;
    *(uint8_t*)0x6000000019fe = 0x0;
    *(uint8_t*)0x6000000019fd = 0x0;
    *(uint8_t*)0x6000000019fc = 0x0;
    *(uint8_t*)0x6000000019fb = 0x0;
    *(uint8_t*)0x6000000019fa = 0x0;
    *(uint8_t*)0x6000000019f9 = 0x0;
    *(uint8_t*)0x6000000019f8 = 0x0;
    *(uint8_t*)0x6000000019f7 = 0x0;
    *(uint8_t*)0x6000000019f6 = 0x0;
    *(uint8_t*)0x6000000019f5 = 0x0;
    *(uint8_t*)0x6000000019f4 = 0x0;
    *(uint8_t*)0x6000000019f3 = 0x0;
    *(uint8_t*)0x6000000019f2 = 0x0;
    *(uint8_t*)0x6000000019f1 = 0x0;
    *(uint128_t*)0x6000000019f0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000001a0f = 0x0;
    *(uint8_t*)0x600000001a0e = 0x0;
    *(uint8_t*)0x600000001a0d = 0x0;
    *(uint8_t*)0x600000001a0c = 0x0;
    *(uint8_t*)0x600000001a0b = 0x0;
    *(uint8_t*)0x600000001a0a = 0x0;
    *(uint8_t*)0x600000001a09 = 0x0;
    *(uint8_t*)0x600000001a08 = 0x0;
    *(uint8_t*)0x600000001a07 = 0x0;
    *(uint8_t*)0x600000001a06 = 0x0;
    *(uint8_t*)0x600000001a05 = 0x0;
    *(uint8_t*)0x600000001a04 = 0x0;
    *(uint8_t*)0x600000001a03 = 0x0;
    *(uint8_t*)0x600000001a02 = 0x0;
    *(uint8_t*)0x600000001a01 = 0x0;
    *(uint128_t*)0x600000001a00 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000001a1f = 0x0;
    *(uint8_t*)0x600000001a1e = 0x0;
    *(uint8_t*)0x600000001a1d = 0x0;
    *(uint8_t*)0x600000001a1c = 0x0;
    *(uint8_t*)0x600000001a1b = 0x0;
    *(uint8_t*)0x600000001a1a = 0x0;
    *(uint8_t*)0x600000001a19 = 0x0;
    *(uint8_t*)0x600000001a18 = 0x0;
    *(uint8_t*)0x600000001a17 = 0x0;
    *(uint8_t*)0x600000001a16 = 0x0;
    *(uint8_t*)0x600000001a15 = 0x0;
    *(uint8_t*)0x600000001a14 = 0x0;
    *(uint8_t*)0x600000001a13 = 0x0;
    *(uint8_t*)0x600000001a12 = 0x0;
    *(uint8_t*)0x600000001a11 = 0x0;
    *(uint128_t*)0x600000001a10 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000001a2f = 0x0;
    *(uint8_t*)0x600000001a2e = 0x0;
    *(uint8_t*)0x600000001a2d = 0x0;
    *(uint8_t*)0x600000001a2c = 0x0;
    *(uint8_t*)0x600000001a2b = 0x0;
    *(uint8_t*)0x600000001a2a = 0x0;
    *(uint8_t*)0x600000001a29 = 0x0;
    *(uint8_t*)0x600000001a28 = 0x0;
    *(uint8_t*)0x600000001a27 = 0x0;
    *(uint8_t*)0x600000001a26 = 0x0;
    *(uint8_t*)0x600000001a25 = 0x0;
    *(uint8_t*)0x600000001a24 = 0x0;
    *(uint8_t*)0x600000001a23 = 0x0;
    *(uint8_t*)0x600000001a22 = 0x0;
    *(uint8_t*)0x600000001a21 = 0x0;
    *(uint128_t*)0x600000001a20 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000001a3f = 0x0;
    *(uint8_t*)0x600000001a3e = 0x0;
    *(uint8_t*)0x600000001a3d = 0x0;
    *(uint8_t*)0x600000001a3c = 0x0;
    *(uint8_t*)0x600000001a3b = 0x0;
    *(uint8_t*)0x600000001a3a = 0x0;
    *(uint8_t*)0x600000001a39 = 0x0;
    *(uint8_t*)0x600000001a38 = 0x0;
    *(uint8_t*)0x600000001a37 = 0x0;
    *(uint8_t*)0x600000001a36 = 0x0;
    *(uint8_t*)0x600000001a35 = 0x0;
    *(uint8_t*)0x600000001a34 = 0x0;
    *(uint8_t*)0x600000001a33 = 0x0;
    *(uint8_t*)0x600000001a32 = 0x0;
    *(uint8_t*)0x600000001a31 = 0x0;
    *(uint128_t*)0x600000001a30 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000001a4f = 0x0;
    *(uint8_t*)0x600000001a4e = 0x0;
    *(uint8_t*)0x600000001a4d = 0x0;
    *(uint8_t*)0x600000001a4c = 0x0;
    *(uint8_t*)0x600000001a4b = 0x0;
    *(uint8_t*)0x600000001a4a = 0x0;
    *(uint8_t*)0x600000001a49 = 0x0;
    *(uint8_t*)0x600000001a48 = 0x0;
    *(uint8_t*)0x600000001a47 = 0x0;
    *(uint8_t*)0x600000001a46 = 0x0;
    *(uint8_t*)0x600000001a45 = 0x0;
    *(uint8_t*)0x600000001a44 = 0x0;
    *(uint8_t*)0x600000001a43 = 0x0;
    *(uint8_t*)0x600000001a42 = 0x0;
    *(uint8_t*)0x600000001a41 = 0x0;
    *(uint128_t*)0x600000001a40 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990cdd0;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000001a5f = 0x0;
    *(uint8_t*)0x600000001a5e = 0x0;
    *(uint8_t*)0x600000001a5d = 0x0;
    *(uint8_t*)0x600000001a5c = 0x0;
    *(uint8_t*)0x600000001a5b = 0x0;
    *(uint8_t*)0x600000001a5a = 0x0;
    *(uint8_t*)0x600000001a59 = 0x0;
    *(uint8_t*)0x600000001a58 = 0x0;
    *(uint8_t*)0x600000001a57 = 0x0;
    *(uint8_t*)0x600000001a56 = 0x0;
    *(uint8_t*)0x600000001a55 = 0x0;
    *(uint8_t*)0x600000001a54 = 0x0;
    *(uint8_t*)0x600000001a53 = 0x0;
    *(uint8_t*)0x600000001a52 = 0x0;
    *(uint8_t*)0x600000001a51 = 0x0;
    *(uint128_t*)0x600000001a50 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000001a6f = 0x0;
    *(uint8_t*)0x600000001a6e = 0x0;
    *(uint8_t*)0x600000001a6d = 0x0;
    *(uint8_t*)0x600000001a6c = 0x0;
    *(uint8_t*)0x600000001a6b = 0x0;
    *(uint8_t*)0x600000001a6a = 0x0;
    *(uint8_t*)0x600000001a69 = 0x0;
    *(uint8_t*)0x600000001a68 = 0x0;
    *(uint8_t*)0x600000001a67 = 0x0;
    *(uint8_t*)0x600000001a66 = 0x0;
    *(uint8_t*)0x600000001a65 = 0x0;
    *(uint8_t*)0x600000001a64 = 0x0;
    *(uint8_t*)0x600000001a63 = 0x0;
    *(uint8_t*)0x600000001a62 = 0x0;
    *(uint8_t*)0x600000001a61 = 0x0;
    *(uint128_t*)0x600000001a60 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000001a7f = 0x0;
    *(uint8_t*)0x600000001a7e = 0x0;
    *(uint8_t*)0x600000001a7d = 0x0;
    *(uint8_t*)0x600000001a7c = 0x0;
    *(uint8_t*)0x600000001a7b = 0x0;
    *(uint8_t*)0x600000001a7a = 0x0;
    *(uint8_t*)0x600000001a79 = 0x0;
    *(uint8_t*)0x600000001a78 = 0x0;
    *(uint8_t*)0x600000001a77 = 0x0;
    *(uint8_t*)0x600000001a76 = 0x0;
    *(uint8_t*)0x600000001a75 = 0x0;
    *(uint8_t*)0x600000001a74 = 0x0;
    *(uint8_t*)0x600000001a73 = 0x0;
    *(uint8_t*)0x600000001a72 = 0x0;
    *(uint8_t*)0x600000001a71 = 0x0;
    *(uint128_t*)0x600000001a70 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000001a8f = 0x0;
    *(uint8_t*)0x600000001a8e = 0x0;
    *(uint8_t*)0x600000001a8d = 0x0;
    *(uint8_t*)0x600000001a8c = 0x0;
    *(uint8_t*)0x600000001a8b = 0x0;
    *(uint8_t*)0x600000001a8a = 0x0;
    *(uint8_t*)0x600000001a89 = 0x0;
    *(uint8_t*)0x600000001a88 = 0x0;
    *(uint8_t*)0x600000001a87 = 0x0;
    *(uint8_t*)0x600000001a86 = 0x0;
    *(uint8_t*)0x600000001a85 = 0x0;
    *(uint8_t*)0x600000001a84 = 0x0;
    *(uint8_t*)0x600000001a83 = 0x0;
    *(uint8_t*)0x600000001a82 = 0x0;
    *(uint8_t*)0x600000001a81 = 0x0;
    *(uint128_t*)0x600000001a80 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000001a9f = 0x0;
    *(uint8_t*)0x600000001a9e = 0x0;
    *(uint8_t*)0x600000001a9d = 0x0;
    *(uint8_t*)0x600000001a9c = 0x0;
    *(uint8_t*)0x600000001a9b = 0x0;
    *(uint8_t*)0x600000001a9a = 0x0;
    *(uint8_t*)0x600000001a99 = 0x0;
    *(uint8_t*)0x600000001a98 = 0x0;
    *(uint8_t*)0x600000001a97 = 0x0;
    *(uint8_t*)0x600000001a96 = 0x0;
    *(uint8_t*)0x600000001a95 = 0x0;
    *(uint8_t*)0x600000001a94 = 0x0;
    *(uint8_t*)0x600000001a93 = 0x0;
    *(uint8_t*)0x600000001a92 = 0x0;
    *(uint8_t*)0x600000001a91 = 0x0;
    *(uint128_t*)0x600000001a90 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000001aaf = 0x0;
    *(uint8_t*)0x600000001aae = 0x0;
    *(uint8_t*)0x600000001aad = 0x0;
    *(uint8_t*)0x600000001aac = 0x0;
    *(uint8_t*)0x600000001aab = 0x0;
    *(uint8_t*)0x600000001aaa = 0x0;
    *(uint8_t*)0x600000001aa9 = 0x0;
    *(uint8_t*)0x600000001aa8 = 0x0;
    *(uint8_t*)0x600000001aa7 = 0x0;
    *(uint8_t*)0x600000001aa6 = 0x0;
    *(uint8_t*)0x600000001aa5 = 0x0;
    *(uint8_t*)0x600000001aa4 = 0x0;
    *(uint8_t*)0x600000001aa3 = 0x0;
    *(uint8_t*)0x600000001aa2 = 0x0;
    *(uint8_t*)0x600000001aa1 = 0x0;
    *(uint128_t*)0x600000001aa0 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000001abf = 0x0;
    *(uint8_t*)0x600000001abe = 0x0;
    *(uint8_t*)0x600000001abd = 0x0;
    *(uint8_t*)0x600000001abc = 0x0;
    *(uint8_t*)0x600000001abb = 0x0;
    *(uint8_t*)0x600000001aba = 0x0;
    *(uint8_t*)0x600000001ab9 = 0x0;
    *(uint8_t*)0x600000001ab8 = 0x0;
    *(uint8_t*)0x600000001ab7 = 0x0;
    *(uint8_t*)0x600000001ab6 = 0x0;
    *(uint8_t*)0x600000001ab5 = 0x0;
    *(uint8_t*)0x600000001ab4 = 0x0;
    *(uint8_t*)0x600000001ab3 = 0x0;
    *(uint8_t*)0x600000001ab2 = 0x0;
    *(uint8_t*)0x600000001ab1 = 0x0;
    *(uint128_t*)0x600000001ab0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000001acf = 0x0;
    *(uint8_t*)0x600000001ace = 0x0;
    *(uint8_t*)0x600000001acd = 0x0;
    *(uint8_t*)0x600000001acc = 0x0;
    *(uint8_t*)0x600000001acb = 0x0;
    *(uint8_t*)0x600000001aca = 0x0;
    *(uint8_t*)0x600000001ac9 = 0x0;
    *(uint8_t*)0x600000001ac8 = 0x0;
    *(uint8_t*)0x600000001ac7 = 0x0;
    *(uint8_t*)0x600000001ac6 = 0x0;
    *(uint8_t*)0x600000001ac5 = 0x0;
    *(uint8_t*)0x600000001ac4 = 0x0;
    *(uint8_t*)0x600000001ac3 = 0x0;
    *(uint8_t*)0x600000001ac2 = 0x0;
    *(uint8_t*)0x600000001ac1 = 0x0;
    *(uint128_t*)0x600000001ac0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990cd50;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000001adf = 0x0;
    *(uint8_t*)0x600000001ade = 0x0;
    *(uint8_t*)0x600000001add = 0x0;
    *(uint8_t*)0x600000001adc = 0x0;
    *(uint8_t*)0x600000001adb = 0x0;
    *(uint8_t*)0x600000001ada = 0x0;
    *(uint8_t*)0x600000001ad9 = 0x0;
    *(uint8_t*)0x600000001ad8 = 0x0;
    *(uint8_t*)0x600000001ad7 = 0x0;
    *(uint8_t*)0x600000001ad6 = 0x0;
    *(uint8_t*)0x600000001ad5 = 0x0;
    *(uint8_t*)0x600000001ad4 = 0x0;
    *(uint8_t*)0x600000001ad3 = 0x0;
    *(uint8_t*)0x600000001ad2 = 0x0;
    *(uint8_t*)0x600000001ad1 = 0x0;
    *(uint128_t*)0x600000001ad0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000001aef = 0x0;
    *(uint8_t*)0x600000001aee = 0x0;
    *(uint8_t*)0x600000001aed = 0x0;
    *(uint8_t*)0x600000001aec = 0x0;
    *(uint8_t*)0x600000001aeb = 0x0;
    *(uint8_t*)0x600000001aea = 0x0;
    *(uint8_t*)0x600000001ae9 = 0x0;
    *(uint8_t*)0x600000001ae8 = 0x0;
    *(uint8_t*)0x600000001ae7 = 0x0;
    *(uint8_t*)0x600000001ae6 = 0x0;
    *(uint8_t*)0x600000001ae5 = 0x0;
    *(uint8_t*)0x600000001ae4 = 0x0;
    *(uint8_t*)0x600000001ae3 = 0x0;
    *(uint8_t*)0x600000001ae2 = 0x0;
    *(uint8_t*)0x600000001ae1 = 0x0;
    *(uint128_t*)0x600000001ae0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000001aff = 0x0;
    *(uint8_t*)0x600000001afe = 0x0;
    *(uint8_t*)0x600000001afd = 0x0;
    *(uint8_t*)0x600000001afc = 0x0;
    *(uint8_t*)0x600000001afb = 0x0;
    *(uint8_t*)0x600000001afa = 0x0;
    *(uint8_t*)0x600000001af9 = 0x0;
    *(uint8_t*)0x600000001af8 = 0x0;
    *(uint8_t*)0x600000001af7 = 0x0;
    *(uint8_t*)0x600000001af6 = 0x0;
    *(uint8_t*)0x600000001af5 = 0x0;
    *(uint8_t*)0x600000001af4 = 0x0;
    *(uint8_t*)0x600000001af3 = 0x0;
    *(uint8_t*)0x600000001af2 = 0x0;
    *(uint8_t*)0x600000001af1 = 0x0;
    *(uint128_t*)0x600000001af0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000001b0f = 0x0;
    *(uint8_t*)0x600000001b0e = 0x0;
    *(uint8_t*)0x600000001b0d = 0x0;
    *(uint8_t*)0x600000001b0c = 0x0;
    *(uint8_t*)0x600000001b0b = 0x0;
    *(uint8_t*)0x600000001b0a = 0x0;
    *(uint8_t*)0x600000001b09 = 0x0;
    *(uint8_t*)0x600000001b08 = 0x0;
    *(uint8_t*)0x600000001b07 = 0x0;
    *(uint8_t*)0x600000001b06 = 0x0;
    *(uint8_t*)0x600000001b05 = 0x0;
    *(uint8_t*)0x600000001b04 = 0x0;
    *(uint8_t*)0x600000001b03 = 0x0;
    *(uint8_t*)0x600000001b02 = 0x0;
    *(uint8_t*)0x600000001b01 = 0x0;
    *(uint128_t*)0x600000001b00 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000001b1f = 0x0;
    *(uint8_t*)0x600000001b1e = 0x0;
    *(uint8_t*)0x600000001b1d = 0x0;
    *(uint8_t*)0x600000001b1c = 0x0;
    *(uint8_t*)0x600000001b1b = 0x0;
    *(uint8_t*)0x600000001b1a = 0x0;
    *(uint8_t*)0x600000001b19 = 0x0;
    *(uint8_t*)0x600000001b18 = 0x0;
    *(uint8_t*)0x600000001b17 = 0x0;
    *(uint8_t*)0x600000001b16 = 0x0;
    *(uint8_t*)0x600000001b15 = 0x0;
    *(uint8_t*)0x600000001b14 = 0x0;
    *(uint8_t*)0x600000001b13 = 0x0;
    *(uint8_t*)0x600000001b12 = 0x0;
    *(uint8_t*)0x600000001b11 = 0x0;
    *(uint128_t*)0x600000001b10 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000001b2f = 0x0;
    *(uint8_t*)0x600000001b2e = 0x0;
    *(uint8_t*)0x600000001b2d = 0x0;
    *(uint8_t*)0x600000001b2c = 0x0;
    *(uint8_t*)0x600000001b2b = 0x0;
    *(uint8_t*)0x600000001b2a = 0x0;
    *(uint8_t*)0x600000001b29 = 0x0;
    *(uint8_t*)0x600000001b28 = 0x0;
    *(uint8_t*)0x600000001b27 = 0x0;
    *(uint8_t*)0x600000001b26 = 0x0;
    *(uint8_t*)0x600000001b25 = 0x0;
    *(uint8_t*)0x600000001b24 = 0x0;
    *(uint8_t*)0x600000001b23 = 0x0;
    *(uint8_t*)0x600000001b22 = 0x0;
    *(uint8_t*)0x600000001b21 = 0x0;
    *(uint128_t*)0x600000001b20 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000001b3f = 0x0;
    *(uint8_t*)0x600000001b3e = 0x0;
    *(uint8_t*)0x600000001b3d = 0x0;
    *(uint8_t*)0x600000001b3c = 0x0;
    *(uint8_t*)0x600000001b3b = 0x0;
    *(uint8_t*)0x600000001b3a = 0x0;
    *(uint8_t*)0x600000001b39 = 0x0;
    *(uint8_t*)0x600000001b38 = 0x0;
    *(uint8_t*)0x600000001b37 = 0x0;
    *(uint8_t*)0x600000001b36 = 0x0;
    *(uint8_t*)0x600000001b35 = 0x0;
    *(uint8_t*)0x600000001b34 = 0x0;
    *(uint8_t*)0x600000001b33 = 0x0;
    *(uint8_t*)0x600000001b32 = 0x0;
    *(uint8_t*)0x600000001b31 = 0x0;
    *(uint128_t*)0x600000001b30 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000001b4f = 0x0;
    *(uint8_t*)0x600000001b4e = 0x0;
    *(uint8_t*)0x600000001b4d = 0x0;
    *(uint8_t*)0x600000001b4c = 0x0;
    *(uint8_t*)0x600000001b4b = 0x0;
    *(uint8_t*)0x600000001b4a = 0x0;
    *(uint8_t*)0x600000001b49 = 0x0;
    *(uint8_t*)0x600000001b48 = 0x0;
    *(uint8_t*)0x600000001b47 = 0x0;
    *(uint8_t*)0x600000001b46 = 0x0;
    *(uint8_t*)0x600000001b45 = 0x0;
    *(uint8_t*)0x600000001b44 = 0x0;
    *(uint8_t*)0x600000001b43 = 0x0;
    *(uint8_t*)0x600000001b42 = 0x0;
    *(uint8_t*)0x600000001b41 = 0x0;
    *(uint128_t*)0x600000001b40 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990ccd0;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000001b5f = 0x0;
    *(uint8_t*)0x600000001b5e = 0x0;
    *(uint8_t*)0x600000001b5d = 0x0;
    *(uint8_t*)0x600000001b5c = 0x0;
    *(uint8_t*)0x600000001b5b = 0x0;
    *(uint8_t*)0x600000001b5a = 0x0;
    *(uint8_t*)0x600000001b59 = 0x0;
    *(uint8_t*)0x600000001b58 = 0x0;
    *(uint8_t*)0x600000001b57 = 0x0;
    *(uint8_t*)0x600000001b56 = 0x0;
    *(uint8_t*)0x600000001b55 = 0x0;
    *(uint8_t*)0x600000001b54 = 0x0;
    *(uint8_t*)0x600000001b53 = 0x0;
    *(uint8_t*)0x600000001b52 = 0x0;
    *(uint8_t*)0x600000001b51 = 0x0;
    *(uint128_t*)0x600000001b50 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000001b6f = 0x0;
    *(uint8_t*)0x600000001b6e = 0x0;
    *(uint8_t*)0x600000001b6d = 0x0;
    *(uint8_t*)0x600000001b6c = 0x0;
    *(uint8_t*)0x600000001b6b = 0x0;
    *(uint8_t*)0x600000001b6a = 0x0;
    *(uint8_t*)0x600000001b69 = 0x0;
    *(uint8_t*)0x600000001b68 = 0x0;
    *(uint8_t*)0x600000001b67 = 0x0;
    *(uint8_t*)0x600000001b66 = 0x0;
    *(uint8_t*)0x600000001b65 = 0x0;
    *(uint8_t*)0x600000001b64 = 0x0;
    *(uint8_t*)0x600000001b63 = 0x0;
    *(uint8_t*)0x600000001b62 = 0x0;
    *(uint8_t*)0x600000001b61 = 0x0;
    *(uint128_t*)0x600000001b60 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000001b7f = 0x0;
    *(uint8_t*)0x600000001b7e = 0x0;
    *(uint8_t*)0x600000001b7d = 0x0;
    *(uint8_t*)0x600000001b7c = 0x0;
    *(uint8_t*)0x600000001b7b = 0x0;
    *(uint8_t*)0x600000001b7a = 0x0;
    *(uint8_t*)0x600000001b79 = 0x0;
    *(uint8_t*)0x600000001b78 = 0x0;
    *(uint8_t*)0x600000001b77 = 0x0;
    *(uint8_t*)0x600000001b76 = 0x0;
    *(uint8_t*)0x600000001b75 = 0x0;
    *(uint8_t*)0x600000001b74 = 0x0;
    *(uint8_t*)0x600000001b73 = 0x0;
    *(uint8_t*)0x600000001b72 = 0x0;
    *(uint8_t*)0x600000001b71 = 0x0;
    *(uint128_t*)0x600000001b70 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000001b8f = 0x0;
    *(uint8_t*)0x600000001b8e = 0x0;
    *(uint8_t*)0x600000001b8d = 0x0;
    *(uint8_t*)0x600000001b8c = 0x0;
    *(uint8_t*)0x600000001b8b = 0x0;
    *(uint8_t*)0x600000001b8a = 0x0;
    *(uint8_t*)0x600000001b89 = 0x0;
    *(uint8_t*)0x600000001b88 = 0x0;
    *(uint8_t*)0x600000001b87 = 0x0;
    *(uint8_t*)0x600000001b86 = 0x0;
    *(uint8_t*)0x600000001b85 = 0x0;
    *(uint8_t*)0x600000001b84 = 0x0;
    *(uint8_t*)0x600000001b83 = 0x0;
    *(uint8_t*)0x600000001b82 = 0x0;
    *(uint8_t*)0x600000001b81 = 0x0;
    *(uint128_t*)0x600000001b80 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000001b9f = 0x0;
    *(uint8_t*)0x600000001b9e = 0x0;
    *(uint8_t*)0x600000001b9d = 0x0;
    *(uint8_t*)0x600000001b9c = 0x0;
    *(uint8_t*)0x600000001b9b = 0x0;
    *(uint8_t*)0x600000001b9a = 0x0;
    *(uint8_t*)0x600000001b99 = 0x0;
    *(uint8_t*)0x600000001b98 = 0x0;
    *(uint8_t*)0x600000001b97 = 0x0;
    *(uint8_t*)0x600000001b96 = 0x0;
    *(uint8_t*)0x600000001b95 = 0x0;
    *(uint8_t*)0x600000001b94 = 0x0;
    *(uint8_t*)0x600000001b93 = 0x0;
    *(uint8_t*)0x600000001b92 = 0x0;
    *(uint8_t*)0x600000001b91 = 0x0;
    *(uint128_t*)0x600000001b90 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000001baf = 0x0;
    *(uint8_t*)0x600000001bae = 0x0;
    *(uint8_t*)0x600000001bad = 0x0;
    *(uint8_t*)0x600000001bac = 0x0;
    *(uint8_t*)0x600000001bab = 0x0;
    *(uint8_t*)0x600000001baa = 0x0;
    *(uint8_t*)0x600000001ba9 = 0x0;
    *(uint8_t*)0x600000001ba8 = 0x0;
    *(uint8_t*)0x600000001ba7 = 0x0;
    *(uint8_t*)0x600000001ba6 = 0x0;
    *(uint8_t*)0x600000001ba5 = 0x0;
    *(uint8_t*)0x600000001ba4 = 0x0;
    *(uint8_t*)0x600000001ba3 = 0x0;
    *(uint8_t*)0x600000001ba2 = 0x0;
    *(uint8_t*)0x600000001ba1 = 0x0;
    *(uint128_t*)0x600000001ba0 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000001bbf = 0x0;
    *(uint8_t*)0x600000001bbe = 0x0;
    *(uint8_t*)0x600000001bbd = 0x0;
    *(uint8_t*)0x600000001bbc = 0x0;
    *(uint8_t*)0x600000001bbb = 0x0;
    *(uint8_t*)0x600000001bba = 0x0;
    *(uint8_t*)0x600000001bb9 = 0x0;
    *(uint8_t*)0x600000001bb8 = 0x0;
    *(uint8_t*)0x600000001bb7 = 0x0;
    *(uint8_t*)0x600000001bb6 = 0x0;
    *(uint8_t*)0x600000001bb5 = 0x0;
    *(uint8_t*)0x600000001bb4 = 0x0;
    *(uint8_t*)0x600000001bb3 = 0x0;
    *(uint8_t*)0x600000001bb2 = 0x0;
    *(uint8_t*)0x600000001bb1 = 0x0;
    *(uint128_t*)0x600000001bb0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000001bcf = 0x0;
    *(uint8_t*)0x600000001bce = 0x0;
    *(uint8_t*)0x600000001bcd = 0x0;
    *(uint8_t*)0x600000001bcc = 0x0;
    *(uint8_t*)0x600000001bcb = 0x0;
    *(uint8_t*)0x600000001bca = 0x0;
    *(uint8_t*)0x600000001bc9 = 0x0;
    *(uint8_t*)0x600000001bc8 = 0x0;
    *(uint8_t*)0x600000001bc7 = 0x0;
    *(uint8_t*)0x600000001bc6 = 0x0;
    *(uint8_t*)0x600000001bc5 = 0x0;
    *(uint8_t*)0x600000001bc4 = 0x0;
    *(uint8_t*)0x600000001bc3 = 0x0;
    *(uint8_t*)0x600000001bc2 = 0x0;
    *(uint8_t*)0x600000001bc1 = 0x0;
    *(uint128_t*)0x600000001bc0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990cc50;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000001bdf = 0x0;
    *(uint8_t*)0x600000001bde = 0x0;
    *(uint8_t*)0x600000001bdd = 0x0;
    *(uint8_t*)0x600000001bdc = 0x0;
    *(uint8_t*)0x600000001bdb = 0x0;
    *(uint8_t*)0x600000001bda = 0x0;
    *(uint8_t*)0x600000001bd9 = 0x0;
    *(uint8_t*)0x600000001bd8 = 0x0;
    *(uint8_t*)0x600000001bd7 = 0x0;
    *(uint8_t*)0x600000001bd6 = 0x0;
    *(uint8_t*)0x600000001bd5 = 0x0;
    *(uint8_t*)0x600000001bd4 = 0x0;
    *(uint8_t*)0x600000001bd3 = 0x0;
    *(uint8_t*)0x600000001bd2 = 0x0;
    *(uint8_t*)0x600000001bd1 = 0x0;
    *(uint128_t*)0x600000001bd0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000001bef = 0x0;
    *(uint8_t*)0x600000001bee = 0x0;
    *(uint8_t*)0x600000001bed = 0x0;
    *(uint8_t*)0x600000001bec = 0x0;
    *(uint8_t*)0x600000001beb = 0x0;
    *(uint8_t*)0x600000001bea = 0x0;
    *(uint8_t*)0x600000001be9 = 0x0;
    *(uint8_t*)0x600000001be8 = 0x0;
    *(uint8_t*)0x600000001be7 = 0x0;
    *(uint8_t*)0x600000001be6 = 0x0;
    *(uint8_t*)0x600000001be5 = 0x0;
    *(uint8_t*)0x600000001be4 = 0x0;
    *(uint8_t*)0x600000001be3 = 0x0;
    *(uint8_t*)0x600000001be2 = 0x0;
    *(uint8_t*)0x600000001be1 = 0x0;
    *(uint128_t*)0x600000001be0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000001bff = 0x0;
    *(uint8_t*)0x600000001bfe = 0x0;
    *(uint8_t*)0x600000001bfd = 0x0;
    *(uint8_t*)0x600000001bfc = 0x0;
    *(uint8_t*)0x600000001bfb = 0x0;
    *(uint8_t*)0x600000001bfa = 0x0;
    *(uint8_t*)0x600000001bf9 = 0x0;
    *(uint8_t*)0x600000001bf8 = 0x0;
    *(uint8_t*)0x600000001bf7 = 0x0;
    *(uint8_t*)0x600000001bf6 = 0x0;
    *(uint8_t*)0x600000001bf5 = 0x0;
    *(uint8_t*)0x600000001bf4 = 0x0;
    *(uint8_t*)0x600000001bf3 = 0x0;
    *(uint8_t*)0x600000001bf2 = 0x0;
    *(uint8_t*)0x600000001bf1 = 0x0;
    *(uint128_t*)0x600000001bf0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000001c0f = 0x0;
    *(uint8_t*)0x600000001c0e = 0x0;
    *(uint8_t*)0x600000001c0d = 0x0;
    *(uint8_t*)0x600000001c0c = 0x0;
    *(uint8_t*)0x600000001c0b = 0x0;
    *(uint8_t*)0x600000001c0a = 0x0;
    *(uint8_t*)0x600000001c09 = 0x0;
    *(uint8_t*)0x600000001c08 = 0x0;
    *(uint8_t*)0x600000001c07 = 0x0;
    *(uint8_t*)0x600000001c06 = 0x0;
    *(uint8_t*)0x600000001c05 = 0x0;
    *(uint8_t*)0x600000001c04 = 0x0;
    *(uint8_t*)0x600000001c03 = 0x0;
    *(uint8_t*)0x600000001c02 = 0x0;
    *(uint8_t*)0x600000001c01 = 0x0;
    *(uint128_t*)0x600000001c00 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000001c1f = 0x0;
    *(uint8_t*)0x600000001c1e = 0x0;
    *(uint8_t*)0x600000001c1d = 0x0;
    *(uint8_t*)0x600000001c1c = 0x0;
    *(uint8_t*)0x600000001c1b = 0x0;
    *(uint8_t*)0x600000001c1a = 0x0;
    *(uint8_t*)0x600000001c19 = 0x0;
    *(uint8_t*)0x600000001c18 = 0x0;
    *(uint8_t*)0x600000001c17 = 0x0;
    *(uint8_t*)0x600000001c16 = 0x0;
    *(uint8_t*)0x600000001c15 = 0x0;
    *(uint8_t*)0x600000001c14 = 0x0;
    *(uint8_t*)0x600000001c13 = 0x0;
    *(uint8_t*)0x600000001c12 = 0x0;
    *(uint8_t*)0x600000001c11 = 0x0;
    *(uint128_t*)0x600000001c10 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000001c2f = 0x0;
    *(uint8_t*)0x600000001c2e = 0x0;
    *(uint8_t*)0x600000001c2d = 0x0;
    *(uint8_t*)0x600000001c2c = 0x0;
    *(uint8_t*)0x600000001c2b = 0x0;
    *(uint8_t*)0x600000001c2a = 0x0;
    *(uint8_t*)0x600000001c29 = 0x0;
    *(uint8_t*)0x600000001c28 = 0x0;
    *(uint8_t*)0x600000001c27 = 0x0;
    *(uint8_t*)0x600000001c26 = 0x0;
    *(uint8_t*)0x600000001c25 = 0x0;
    *(uint8_t*)0x600000001c24 = 0x0;
    *(uint8_t*)0x600000001c23 = 0x0;
    *(uint8_t*)0x600000001c22 = 0x0;
    *(uint8_t*)0x600000001c21 = 0x0;
    *(uint128_t*)0x600000001c20 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000001c3f = 0x0;
    *(uint8_t*)0x600000001c3e = 0x0;
    *(uint8_t*)0x600000001c3d = 0x0;
    *(uint8_t*)0x600000001c3c = 0x0;
    *(uint8_t*)0x600000001c3b = 0x0;
    *(uint8_t*)0x600000001c3a = 0x0;
    *(uint8_t*)0x600000001c39 = 0x0;
    *(uint8_t*)0x600000001c38 = 0x0;
    *(uint8_t*)0x600000001c37 = 0x0;
    *(uint8_t*)0x600000001c36 = 0x0;
    *(uint8_t*)0x600000001c35 = 0x0;
    *(uint8_t*)0x600000001c34 = 0x0;
    *(uint8_t*)0x600000001c33 = 0x0;
    *(uint8_t*)0x600000001c32 = 0x0;
    *(uint8_t*)0x600000001c31 = 0x0;
    *(uint128_t*)0x600000001c30 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000001c4f = 0x0;
    *(uint8_t*)0x600000001c4e = 0x0;
    *(uint8_t*)0x600000001c4d = 0x0;
    *(uint8_t*)0x600000001c4c = 0x0;
    *(uint8_t*)0x600000001c4b = 0x0;
    *(uint8_t*)0x600000001c4a = 0x0;
    *(uint8_t*)0x600000001c49 = 0x0;
    *(uint8_t*)0x600000001c48 = 0x0;
    *(uint8_t*)0x600000001c47 = 0x0;
    *(uint8_t*)0x600000001c46 = 0x0;
    *(uint8_t*)0x600000001c45 = 0x0;
    *(uint8_t*)0x600000001c44 = 0x0;
    *(uint8_t*)0x600000001c43 = 0x0;
    *(uint8_t*)0x600000001c42 = 0x0;
    *(uint8_t*)0x600000001c41 = 0x0;
    *(uint128_t*)0x600000001c40 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990cbd0;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000001c5f = 0x0;
    *(uint8_t*)0x600000001c5e = 0x0;
    *(uint8_t*)0x600000001c5d = 0x0;
    *(uint8_t*)0x600000001c5c = 0x0;
    *(uint8_t*)0x600000001c5b = 0x0;
    *(uint8_t*)0x600000001c5a = 0x0;
    *(uint8_t*)0x600000001c59 = 0x0;
    *(uint8_t*)0x600000001c58 = 0x0;
    *(uint8_t*)0x600000001c57 = 0x0;
    *(uint8_t*)0x600000001c56 = 0x0;
    *(uint8_t*)0x600000001c55 = 0x0;
    *(uint8_t*)0x600000001c54 = 0x0;
    *(uint8_t*)0x600000001c53 = 0x0;
    *(uint8_t*)0x600000001c52 = 0x0;
    *(uint8_t*)0x600000001c51 = 0x0;
    *(uint128_t*)0x600000001c50 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000001c6f = 0x0;
    *(uint8_t*)0x600000001c6e = 0x0;
    *(uint8_t*)0x600000001c6d = 0x0;
    *(uint8_t*)0x600000001c6c = 0x0;
    *(uint8_t*)0x600000001c6b = 0x0;
    *(uint8_t*)0x600000001c6a = 0x0;
    *(uint8_t*)0x600000001c69 = 0x0;
    *(uint8_t*)0x600000001c68 = 0x0;
    *(uint8_t*)0x600000001c67 = 0x0;
    *(uint8_t*)0x600000001c66 = 0x0;
    *(uint8_t*)0x600000001c65 = 0x0;
    *(uint8_t*)0x600000001c64 = 0x0;
    *(uint8_t*)0x600000001c63 = 0x0;
    *(uint8_t*)0x600000001c62 = 0x0;
    *(uint8_t*)0x600000001c61 = 0x0;
    *(uint128_t*)0x600000001c60 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000001c7f = 0x0;
    *(uint8_t*)0x600000001c7e = 0x0;
    *(uint8_t*)0x600000001c7d = 0x0;
    *(uint8_t*)0x600000001c7c = 0x0;
    *(uint8_t*)0x600000001c7b = 0x0;
    *(uint8_t*)0x600000001c7a = 0x0;
    *(uint8_t*)0x600000001c79 = 0x0;
    *(uint8_t*)0x600000001c78 = 0x0;
    *(uint8_t*)0x600000001c77 = 0x0;
    *(uint8_t*)0x600000001c76 = 0x0;
    *(uint8_t*)0x600000001c75 = 0x0;
    *(uint8_t*)0x600000001c74 = 0x0;
    *(uint8_t*)0x600000001c73 = 0x0;
    *(uint8_t*)0x600000001c72 = 0x0;
    *(uint8_t*)0x600000001c71 = 0x0;
    *(uint128_t*)0x600000001c70 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000001c8f = 0x0;
    *(uint8_t*)0x600000001c8e = 0x0;
    *(uint8_t*)0x600000001c8d = 0x0;
    *(uint8_t*)0x600000001c8c = 0x0;
    *(uint8_t*)0x600000001c8b = 0x0;
    *(uint8_t*)0x600000001c8a = 0x0;
    *(uint8_t*)0x600000001c89 = 0x0;
    *(uint8_t*)0x600000001c88 = 0x0;
    *(uint8_t*)0x600000001c87 = 0x0;
    *(uint8_t*)0x600000001c86 = 0x0;
    *(uint8_t*)0x600000001c85 = 0x0;
    *(uint8_t*)0x600000001c84 = 0x0;
    *(uint8_t*)0x600000001c83 = 0x0;
    *(uint8_t*)0x600000001c82 = 0x0;
    *(uint8_t*)0x600000001c81 = 0x0;
    *(uint128_t*)0x600000001c80 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000001c9f = 0x0;
    *(uint8_t*)0x600000001c9e = 0x0;
    *(uint8_t*)0x600000001c9d = 0x0;
    *(uint8_t*)0x600000001c9c = 0x0;
    *(uint8_t*)0x600000001c9b = 0x0;
    *(uint8_t*)0x600000001c9a = 0x0;
    *(uint8_t*)0x600000001c99 = 0x0;
    *(uint8_t*)0x600000001c98 = 0x0;
    *(uint8_t*)0x600000001c97 = 0x0;
    *(uint8_t*)0x600000001c96 = 0x0;
    *(uint8_t*)0x600000001c95 = 0x0;
    *(uint8_t*)0x600000001c94 = 0x0;
    *(uint8_t*)0x600000001c93 = 0x0;
    *(uint8_t*)0x600000001c92 = 0x0;
    *(uint8_t*)0x600000001c91 = 0x0;
    *(uint128_t*)0x600000001c90 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000001caf = 0x0;
    *(uint8_t*)0x600000001cae = 0x0;
    *(uint8_t*)0x600000001cad = 0x0;
    *(uint8_t*)0x600000001cac = 0x0;
    *(uint8_t*)0x600000001cab = 0x0;
    *(uint8_t*)0x600000001caa = 0x0;
    *(uint8_t*)0x600000001ca9 = 0x0;
    *(uint8_t*)0x600000001ca8 = 0x0;
    *(uint8_t*)0x600000001ca7 = 0x0;
    *(uint8_t*)0x600000001ca6 = 0x0;
    *(uint8_t*)0x600000001ca5 = 0x0;
    *(uint8_t*)0x600000001ca4 = 0x0;
    *(uint8_t*)0x600000001ca3 = 0x0;
    *(uint8_t*)0x600000001ca2 = 0x0;
    *(uint8_t*)0x600000001ca1 = 0x0;
    *(uint128_t*)0x600000001ca0 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000001cbf = 0x0;
    *(uint8_t*)0x600000001cbe = 0x0;
    *(uint8_t*)0x600000001cbd = 0x0;
    *(uint8_t*)0x600000001cbc = 0x0;
    *(uint8_t*)0x600000001cbb = 0x0;
    *(uint8_t*)0x600000001cba = 0x0;
    *(uint8_t*)0x600000001cb9 = 0x0;
    *(uint8_t*)0x600000001cb8 = 0x0;
    *(uint8_t*)0x600000001cb7 = 0x0;
    *(uint8_t*)0x600000001cb6 = 0x0;
    *(uint8_t*)0x600000001cb5 = 0x0;
    *(uint8_t*)0x600000001cb4 = 0x0;
    *(uint8_t*)0x600000001cb3 = 0x0;
    *(uint8_t*)0x600000001cb2 = 0x0;
    *(uint8_t*)0x600000001cb1 = 0x0;
    *(uint128_t*)0x600000001cb0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000001ccf = 0x0;
    *(uint8_t*)0x600000001cce = 0x0;
    *(uint8_t*)0x600000001ccd = 0x0;
    *(uint8_t*)0x600000001ccc = 0x0;
    *(uint8_t*)0x600000001ccb = 0x0;
    *(uint8_t*)0x600000001cca = 0x0;
    *(uint8_t*)0x600000001cc9 = 0x0;
    *(uint8_t*)0x600000001cc8 = 0x0;
    *(uint8_t*)0x600000001cc7 = 0x0;
    *(uint8_t*)0x600000001cc6 = 0x0;
    *(uint8_t*)0x600000001cc5 = 0x0;
    *(uint8_t*)0x600000001cc4 = 0x0;
    *(uint8_t*)0x600000001cc3 = 0x0;
    *(uint8_t*)0x600000001cc2 = 0x0;
    *(uint8_t*)0x600000001cc1 = 0x0;
    *(uint128_t*)0x600000001cc0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990cb50;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000001cdf = 0x0;
    *(uint8_t*)0x600000001cde = 0x0;
    *(uint8_t*)0x600000001cdd = 0x0;
    *(uint8_t*)0x600000001cdc = 0x0;
    *(uint8_t*)0x600000001cdb = 0x0;
    *(uint8_t*)0x600000001cda = 0x0;
    *(uint8_t*)0x600000001cd9 = 0x0;
    *(uint8_t*)0x600000001cd8 = 0x0;
    *(uint8_t*)0x600000001cd7 = 0x0;
    *(uint8_t*)0x600000001cd6 = 0x0;
    *(uint8_t*)0x600000001cd5 = 0x0;
    *(uint8_t*)0x600000001cd4 = 0x0;
    *(uint8_t*)0x600000001cd3 = 0x0;
    *(uint8_t*)0x600000001cd2 = 0x0;
    *(uint8_t*)0x600000001cd1 = 0x0;
    *(uint128_t*)0x600000001cd0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000001cef = 0x0;
    *(uint8_t*)0x600000001cee = 0x0;
    *(uint8_t*)0x600000001ced = 0x0;
    *(uint8_t*)0x600000001cec = 0x0;
    *(uint8_t*)0x600000001ceb = 0x0;
    *(uint8_t*)0x600000001cea = 0x0;
    *(uint8_t*)0x600000001ce9 = 0x0;
    *(uint8_t*)0x600000001ce8 = 0x0;
    *(uint8_t*)0x600000001ce7 = 0x0;
    *(uint8_t*)0x600000001ce6 = 0x0;
    *(uint8_t*)0x600000001ce5 = 0x0;
    *(uint8_t*)0x600000001ce4 = 0x0;
    *(uint8_t*)0x600000001ce3 = 0x0;
    *(uint8_t*)0x600000001ce2 = 0x0;
    *(uint8_t*)0x600000001ce1 = 0x0;
    *(uint128_t*)0x600000001ce0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000001cff = 0x0;
    *(uint8_t*)0x600000001cfe = 0x0;
    *(uint8_t*)0x600000001cfd = 0x0;
    *(uint8_t*)0x600000001cfc = 0x0;
    *(uint8_t*)0x600000001cfb = 0x0;
    *(uint8_t*)0x600000001cfa = 0x0;
    *(uint8_t*)0x600000001cf9 = 0x0;
    *(uint8_t*)0x600000001cf8 = 0x0;
    *(uint8_t*)0x600000001cf7 = 0x0;
    *(uint8_t*)0x600000001cf6 = 0x0;
    *(uint8_t*)0x600000001cf5 = 0x0;
    *(uint8_t*)0x600000001cf4 = 0x0;
    *(uint8_t*)0x600000001cf3 = 0x0;
    *(uint8_t*)0x600000001cf2 = 0x0;
    *(uint8_t*)0x600000001cf1 = 0x0;
    *(uint128_t*)0x600000001cf0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000001d0f = 0x0;
    *(uint8_t*)0x600000001d0e = 0x0;
    *(uint8_t*)0x600000001d0d = 0x0;
    *(uint8_t*)0x600000001d0c = 0x0;
    *(uint8_t*)0x600000001d0b = 0x0;
    *(uint8_t*)0x600000001d0a = 0x0;
    *(uint8_t*)0x600000001d09 = 0x0;
    *(uint8_t*)0x600000001d08 = 0x0;
    *(uint8_t*)0x600000001d07 = 0x0;
    *(uint8_t*)0x600000001d06 = 0x0;
    *(uint8_t*)0x600000001d05 = 0x0;
    *(uint8_t*)0x600000001d04 = 0x0;
    *(uint8_t*)0x600000001d03 = 0x0;
    *(uint8_t*)0x600000001d02 = 0x0;
    *(uint8_t*)0x600000001d01 = 0x0;
    *(uint128_t*)0x600000001d00 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000001d1f = 0x0;
    *(uint8_t*)0x600000001d1e = 0x0;
    *(uint8_t*)0x600000001d1d = 0x0;
    *(uint8_t*)0x600000001d1c = 0x0;
    *(uint8_t*)0x600000001d1b = 0x0;
    *(uint8_t*)0x600000001d1a = 0x0;
    *(uint8_t*)0x600000001d19 = 0x0;
    *(uint8_t*)0x600000001d18 = 0x0;
    *(uint8_t*)0x600000001d17 = 0x0;
    *(uint8_t*)0x600000001d16 = 0x0;
    *(uint8_t*)0x600000001d15 = 0x0;
    *(uint8_t*)0x600000001d14 = 0x0;
    *(uint8_t*)0x600000001d13 = 0x0;
    *(uint8_t*)0x600000001d12 = 0x0;
    *(uint8_t*)0x600000001d11 = 0x0;
    *(uint128_t*)0x600000001d10 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000001d2f = 0x0;
    *(uint8_t*)0x600000001d2e = 0x0;
    *(uint8_t*)0x600000001d2d = 0x0;
    *(uint8_t*)0x600000001d2c = 0x0;
    *(uint8_t*)0x600000001d2b = 0x0;
    *(uint8_t*)0x600000001d2a = 0x0;
    *(uint8_t*)0x600000001d29 = 0x0;
    *(uint8_t*)0x600000001d28 = 0x0;
    *(uint8_t*)0x600000001d27 = 0x0;
    *(uint8_t*)0x600000001d26 = 0x0;
    *(uint8_t*)0x600000001d25 = 0x0;
    *(uint8_t*)0x600000001d24 = 0x0;
    *(uint8_t*)0x600000001d23 = 0x0;
    *(uint8_t*)0x600000001d22 = 0x0;
    *(uint8_t*)0x600000001d21 = 0x0;
    *(uint128_t*)0x600000001d20 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000001d3f = 0x0;
    *(uint8_t*)0x600000001d3e = 0x0;
    *(uint8_t*)0x600000001d3d = 0x0;
    *(uint8_t*)0x600000001d3c = 0x0;
    *(uint8_t*)0x600000001d3b = 0x0;
    *(uint8_t*)0x600000001d3a = 0x0;
    *(uint8_t*)0x600000001d39 = 0x0;
    *(uint8_t*)0x600000001d38 = 0x0;
    *(uint8_t*)0x600000001d37 = 0x0;
    *(uint8_t*)0x600000001d36 = 0x0;
    *(uint8_t*)0x600000001d35 = 0x0;
    *(uint8_t*)0x600000001d34 = 0x0;
    *(uint8_t*)0x600000001d33 = 0x0;
    *(uint8_t*)0x600000001d32 = 0x0;
    *(uint8_t*)0x600000001d31 = 0x0;
    *(uint128_t*)0x600000001d30 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000001d4f = 0x0;
    *(uint8_t*)0x600000001d4e = 0x0;
    *(uint8_t*)0x600000001d4d = 0x0;
    *(uint8_t*)0x600000001d4c = 0x0;
    *(uint8_t*)0x600000001d4b = 0x0;
    *(uint8_t*)0x600000001d4a = 0x0;
    *(uint8_t*)0x600000001d49 = 0x0;
    *(uint8_t*)0x600000001d48 = 0x0;
    *(uint8_t*)0x600000001d47 = 0x0;
    *(uint8_t*)0x600000001d46 = 0x0;
    *(uint8_t*)0x600000001d45 = 0x0;
    *(uint8_t*)0x600000001d44 = 0x0;
    *(uint8_t*)0x600000001d43 = 0x0;
    *(uint8_t*)0x600000001d42 = 0x0;
    *(uint8_t*)0x600000001d41 = 0x0;
    *(uint128_t*)0x600000001d40 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990cad0;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000001d5f = 0x0;
    *(uint8_t*)0x600000001d5e = 0x0;
    *(uint8_t*)0x600000001d5d = 0x0;
    *(uint8_t*)0x600000001d5c = 0x0;
    *(uint8_t*)0x600000001d5b = 0x0;
    *(uint8_t*)0x600000001d5a = 0x0;
    *(uint8_t*)0x600000001d59 = 0x0;
    *(uint8_t*)0x600000001d58 = 0x0;
    *(uint8_t*)0x600000001d57 = 0x0;
    *(uint8_t*)0x600000001d56 = 0x0;
    *(uint8_t*)0x600000001d55 = 0x0;
    *(uint8_t*)0x600000001d54 = 0x0;
    *(uint8_t*)0x600000001d53 = 0x0;
    *(uint8_t*)0x600000001d52 = 0x0;
    *(uint8_t*)0x600000001d51 = 0x0;
    *(uint128_t*)0x600000001d50 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000001d6f = 0x0;
    *(uint8_t*)0x600000001d6e = 0x0;
    *(uint8_t*)0x600000001d6d = 0x0;
    *(uint8_t*)0x600000001d6c = 0x0;
    *(uint8_t*)0x600000001d6b = 0x0;
    *(uint8_t*)0x600000001d6a = 0x0;
    *(uint8_t*)0x600000001d69 = 0x0;
    *(uint8_t*)0x600000001d68 = 0x0;
    *(uint8_t*)0x600000001d67 = 0x0;
    *(uint8_t*)0x600000001d66 = 0x0;
    *(uint8_t*)0x600000001d65 = 0x0;
    *(uint8_t*)0x600000001d64 = 0x0;
    *(uint8_t*)0x600000001d63 = 0x0;
    *(uint8_t*)0x600000001d62 = 0x0;
    *(uint8_t*)0x600000001d61 = 0x0;
    *(uint128_t*)0x600000001d60 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000001d7f = 0x0;
    *(uint8_t*)0x600000001d7e = 0x0;
    *(uint8_t*)0x600000001d7d = 0x0;
    *(uint8_t*)0x600000001d7c = 0x0;
    *(uint8_t*)0x600000001d7b = 0x0;
    *(uint8_t*)0x600000001d7a = 0x0;
    *(uint8_t*)0x600000001d79 = 0x0;
    *(uint8_t*)0x600000001d78 = 0x0;
    *(uint8_t*)0x600000001d77 = 0x0;
    *(uint8_t*)0x600000001d76 = 0x0;
    *(uint8_t*)0x600000001d75 = 0x0;
    *(uint8_t*)0x600000001d74 = 0x0;
    *(uint8_t*)0x600000001d73 = 0x0;
    *(uint8_t*)0x600000001d72 = 0x0;
    *(uint8_t*)0x600000001d71 = 0x0;
    *(uint128_t*)0x600000001d70 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000001d8f = 0x0;
    *(uint8_t*)0x600000001d8e = 0x0;
    *(uint8_t*)0x600000001d8d = 0x0;
    *(uint8_t*)0x600000001d8c = 0x0;
    *(uint8_t*)0x600000001d8b = 0x0;
    *(uint8_t*)0x600000001d8a = 0x0;
    *(uint8_t*)0x600000001d89 = 0x0;
    *(uint8_t*)0x600000001d88 = 0x0;
    *(uint8_t*)0x600000001d87 = 0x0;
    *(uint8_t*)0x600000001d86 = 0x0;
    *(uint8_t*)0x600000001d85 = 0x0;
    *(uint8_t*)0x600000001d84 = 0x0;
    *(uint8_t*)0x600000001d83 = 0x0;
    *(uint8_t*)0x600000001d82 = 0x0;
    *(uint8_t*)0x600000001d81 = 0x0;
    *(uint128_t*)0x600000001d80 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000001d9f = 0x0;
    *(uint8_t*)0x600000001d9e = 0x0;
    *(uint8_t*)0x600000001d9d = 0x0;
    *(uint8_t*)0x600000001d9c = 0x0;
    *(uint8_t*)0x600000001d9b = 0x0;
    *(uint8_t*)0x600000001d9a = 0x0;
    *(uint8_t*)0x600000001d99 = 0x0;
    *(uint8_t*)0x600000001d98 = 0x0;
    *(uint8_t*)0x600000001d97 = 0x0;
    *(uint8_t*)0x600000001d96 = 0x0;
    *(uint8_t*)0x600000001d95 = 0x0;
    *(uint8_t*)0x600000001d94 = 0x0;
    *(uint8_t*)0x600000001d93 = 0x0;
    *(uint8_t*)0x600000001d92 = 0x0;
    *(uint8_t*)0x600000001d91 = 0x0;
    *(uint128_t*)0x600000001d90 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000001daf = 0x0;
    *(uint8_t*)0x600000001dae = 0x0;
    *(uint8_t*)0x600000001dad = 0x0;
    *(uint8_t*)0x600000001dac = 0x0;
    *(uint8_t*)0x600000001dab = 0x0;
    *(uint8_t*)0x600000001daa = 0x0;
    *(uint8_t*)0x600000001da9 = 0x0;
    *(uint8_t*)0x600000001da8 = 0x0;
    *(uint8_t*)0x600000001da7 = 0x0;
    *(uint8_t*)0x600000001da6 = 0x0;
    *(uint8_t*)0x600000001da5 = 0x0;
    *(uint8_t*)0x600000001da4 = 0x0;
    *(uint8_t*)0x600000001da3 = 0x0;
    *(uint8_t*)0x600000001da2 = 0x0;
    *(uint8_t*)0x600000001da1 = 0x0;
    *(uint128_t*)0x600000001da0 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000001dbf = 0x0;
    *(uint8_t*)0x600000001dbe = 0x0;
    *(uint8_t*)0x600000001dbd = 0x0;
    *(uint8_t*)0x600000001dbc = 0x0;
    *(uint8_t*)0x600000001dbb = 0x0;
    *(uint8_t*)0x600000001dba = 0x0;
    *(uint8_t*)0x600000001db9 = 0x0;
    *(uint8_t*)0x600000001db8 = 0x0;
    *(uint8_t*)0x600000001db7 = 0x0;
    *(uint8_t*)0x600000001db6 = 0x0;
    *(uint8_t*)0x600000001db5 = 0x0;
    *(uint8_t*)0x600000001db4 = 0x0;
    *(uint8_t*)0x600000001db3 = 0x0;
    *(uint8_t*)0x600000001db2 = 0x0;
    *(uint8_t*)0x600000001db1 = 0x0;
    *(uint128_t*)0x600000001db0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000001dcf = 0x0;
    *(uint8_t*)0x600000001dce = 0x0;
    *(uint8_t*)0x600000001dcd = 0x0;
    *(uint8_t*)0x600000001dcc = 0x0;
    *(uint8_t*)0x600000001dcb = 0x0;
    *(uint8_t*)0x600000001dca = 0x0;
    *(uint8_t*)0x600000001dc9 = 0x0;
    *(uint8_t*)0x600000001dc8 = 0x0;
    *(uint8_t*)0x600000001dc7 = 0x0;
    *(uint8_t*)0x600000001dc6 = 0x0;
    *(uint8_t*)0x600000001dc5 = 0x0;
    *(uint8_t*)0x600000001dc4 = 0x0;
    *(uint8_t*)0x600000001dc3 = 0x0;
    *(uint8_t*)0x600000001dc2 = 0x0;
    *(uint8_t*)0x600000001dc1 = 0x0;
    *(uint128_t*)0x600000001dc0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990ca50;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000001ddf = 0x0;
    *(uint8_t*)0x600000001dde = 0x0;
    *(uint8_t*)0x600000001ddd = 0x0;
    *(uint8_t*)0x600000001ddc = 0x0;
    *(uint8_t*)0x600000001ddb = 0x0;
    *(uint8_t*)0x600000001dda = 0x0;
    *(uint8_t*)0x600000001dd9 = 0x0;
    *(uint8_t*)0x600000001dd8 = 0x0;
    *(uint8_t*)0x600000001dd7 = 0x0;
    *(uint8_t*)0x600000001dd6 = 0x0;
    *(uint8_t*)0x600000001dd5 = 0x0;
    *(uint8_t*)0x600000001dd4 = 0x0;
    *(uint8_t*)0x600000001dd3 = 0x0;
    *(uint8_t*)0x600000001dd2 = 0x0;
    *(uint8_t*)0x600000001dd1 = 0x0;
    *(uint128_t*)0x600000001dd0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000001def = 0x0;
    *(uint8_t*)0x600000001dee = 0x0;
    *(uint8_t*)0x600000001ded = 0x0;
    *(uint8_t*)0x600000001dec = 0x0;
    *(uint8_t*)0x600000001deb = 0x0;
    *(uint8_t*)0x600000001dea = 0x0;
    *(uint8_t*)0x600000001de9 = 0x0;
    *(uint8_t*)0x600000001de8 = 0x0;
    *(uint8_t*)0x600000001de7 = 0x0;
    *(uint8_t*)0x600000001de6 = 0x0;
    *(uint8_t*)0x600000001de5 = 0x0;
    *(uint8_t*)0x600000001de4 = 0x0;
    *(uint8_t*)0x600000001de3 = 0x0;
    *(uint8_t*)0x600000001de2 = 0x0;
    *(uint8_t*)0x600000001de1 = 0x0;
    *(uint128_t*)0x600000001de0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000001dff = 0x0;
    *(uint8_t*)0x600000001dfe = 0x0;
    *(uint8_t*)0x600000001dfd = 0x0;
    *(uint8_t*)0x600000001dfc = 0x0;
    *(uint8_t*)0x600000001dfb = 0x0;
    *(uint8_t*)0x600000001dfa = 0x0;
    *(uint8_t*)0x600000001df9 = 0x0;
    *(uint8_t*)0x600000001df8 = 0x0;
    *(uint8_t*)0x600000001df7 = 0x0;
    *(uint8_t*)0x600000001df6 = 0x0;
    *(uint8_t*)0x600000001df5 = 0x0;
    *(uint8_t*)0x600000001df4 = 0x0;
    *(uint8_t*)0x600000001df3 = 0x0;
    *(uint8_t*)0x600000001df2 = 0x0;
    *(uint8_t*)0x600000001df1 = 0x0;
    *(uint128_t*)0x600000001df0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000001e0f = 0x0;
    *(uint8_t*)0x600000001e0e = 0x0;
    *(uint8_t*)0x600000001e0d = 0x0;
    *(uint8_t*)0x600000001e0c = 0x0;
    *(uint8_t*)0x600000001e0b = 0x0;
    *(uint8_t*)0x600000001e0a = 0x0;
    *(uint8_t*)0x600000001e09 = 0x0;
    *(uint8_t*)0x600000001e08 = 0x0;
    *(uint8_t*)0x600000001e07 = 0x0;
    *(uint8_t*)0x600000001e06 = 0x0;
    *(uint8_t*)0x600000001e05 = 0x0;
    *(uint8_t*)0x600000001e04 = 0x0;
    *(uint8_t*)0x600000001e03 = 0x0;
    *(uint8_t*)0x600000001e02 = 0x0;
    *(uint8_t*)0x600000001e01 = 0x0;
    *(uint128_t*)0x600000001e00 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000001e1f = 0x0;
    *(uint8_t*)0x600000001e1e = 0x0;
    *(uint8_t*)0x600000001e1d = 0x0;
    *(uint8_t*)0x600000001e1c = 0x0;
    *(uint8_t*)0x600000001e1b = 0x0;
    *(uint8_t*)0x600000001e1a = 0x0;
    *(uint8_t*)0x600000001e19 = 0x0;
    *(uint8_t*)0x600000001e18 = 0x0;
    *(uint8_t*)0x600000001e17 = 0x0;
    *(uint8_t*)0x600000001e16 = 0x0;
    *(uint8_t*)0x600000001e15 = 0x0;
    *(uint8_t*)0x600000001e14 = 0x0;
    *(uint8_t*)0x600000001e13 = 0x0;
    *(uint8_t*)0x600000001e12 = 0x0;
    *(uint8_t*)0x600000001e11 = 0x0;
    *(uint128_t*)0x600000001e10 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000001e2f = 0x0;
    *(uint8_t*)0x600000001e2e = 0x0;
    *(uint8_t*)0x600000001e2d = 0x0;
    *(uint8_t*)0x600000001e2c = 0x0;
    *(uint8_t*)0x600000001e2b = 0x0;
    *(uint8_t*)0x600000001e2a = 0x0;
    *(uint8_t*)0x600000001e29 = 0x0;
    *(uint8_t*)0x600000001e28 = 0x0;
    *(uint8_t*)0x600000001e27 = 0x0;
    *(uint8_t*)0x600000001e26 = 0x0;
    *(uint8_t*)0x600000001e25 = 0x0;
    *(uint8_t*)0x600000001e24 = 0x0;
    *(uint8_t*)0x600000001e23 = 0x0;
    *(uint8_t*)0x600000001e22 = 0x0;
    *(uint8_t*)0x600000001e21 = 0x0;
    *(uint128_t*)0x600000001e20 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000001e3f = 0x0;
    *(uint8_t*)0x600000001e3e = 0x0;
    *(uint8_t*)0x600000001e3d = 0x0;
    *(uint8_t*)0x600000001e3c = 0x0;
    *(uint8_t*)0x600000001e3b = 0x0;
    *(uint8_t*)0x600000001e3a = 0x0;
    *(uint8_t*)0x600000001e39 = 0x0;
    *(uint8_t*)0x600000001e38 = 0x0;
    *(uint8_t*)0x600000001e37 = 0x0;
    *(uint8_t*)0x600000001e36 = 0x0;
    *(uint8_t*)0x600000001e35 = 0x0;
    *(uint8_t*)0x600000001e34 = 0x0;
    *(uint8_t*)0x600000001e33 = 0x0;
    *(uint8_t*)0x600000001e32 = 0x0;
    *(uint8_t*)0x600000001e31 = 0x0;
    *(uint128_t*)0x600000001e30 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000001e4f = 0x0;
    *(uint8_t*)0x600000001e4e = 0x0;
    *(uint8_t*)0x600000001e4d = 0x0;
    *(uint8_t*)0x600000001e4c = 0x0;
    *(uint8_t*)0x600000001e4b = 0x0;
    *(uint8_t*)0x600000001e4a = 0x0;
    *(uint8_t*)0x600000001e49 = 0x0;
    *(uint8_t*)0x600000001e48 = 0x0;
    *(uint8_t*)0x600000001e47 = 0x0;
    *(uint8_t*)0x600000001e46 = 0x0;
    *(uint8_t*)0x600000001e45 = 0x0;
    *(uint8_t*)0x600000001e44 = 0x0;
    *(uint8_t*)0x600000001e43 = 0x0;
    *(uint8_t*)0x600000001e42 = 0x0;
    *(uint8_t*)0x600000001e41 = 0x0;
    *(uint128_t*)0x600000001e40 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990c9d0;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000001e5f = 0x0;
    *(uint8_t*)0x600000001e5e = 0x0;
    *(uint8_t*)0x600000001e5d = 0x0;
    *(uint8_t*)0x600000001e5c = 0x0;
    *(uint8_t*)0x600000001e5b = 0x0;
    *(uint8_t*)0x600000001e5a = 0x0;
    *(uint8_t*)0x600000001e59 = 0x0;
    *(uint8_t*)0x600000001e58 = 0x0;
    *(uint8_t*)0x600000001e57 = 0x0;
    *(uint8_t*)0x600000001e56 = 0x0;
    *(uint8_t*)0x600000001e55 = 0x0;
    *(uint8_t*)0x600000001e54 = 0x0;
    *(uint8_t*)0x600000001e53 = 0x0;
    *(uint8_t*)0x600000001e52 = 0x0;
    *(uint8_t*)0x600000001e51 = 0x0;
    *(uint128_t*)0x600000001e50 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000001e6f = 0x0;
    *(uint8_t*)0x600000001e6e = 0x0;
    *(uint8_t*)0x600000001e6d = 0x0;
    *(uint8_t*)0x600000001e6c = 0x0;
    *(uint8_t*)0x600000001e6b = 0x0;
    *(uint8_t*)0x600000001e6a = 0x0;
    *(uint8_t*)0x600000001e69 = 0x0;
    *(uint8_t*)0x600000001e68 = 0x0;
    *(uint8_t*)0x600000001e67 = 0x0;
    *(uint8_t*)0x600000001e66 = 0x0;
    *(uint8_t*)0x600000001e65 = 0x0;
    *(uint8_t*)0x600000001e64 = 0x0;
    *(uint8_t*)0x600000001e63 = 0x0;
    *(uint8_t*)0x600000001e62 = 0x0;
    *(uint8_t*)0x600000001e61 = 0x0;
    *(uint128_t*)0x600000001e60 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000001e7f = 0x0;
    *(uint8_t*)0x600000001e7e = 0x0;
    *(uint8_t*)0x600000001e7d = 0x0;
    *(uint8_t*)0x600000001e7c = 0x0;
    *(uint8_t*)0x600000001e7b = 0x0;
    *(uint8_t*)0x600000001e7a = 0x0;
    *(uint8_t*)0x600000001e79 = 0x0;
    *(uint8_t*)0x600000001e78 = 0x0;
    *(uint8_t*)0x600000001e77 = 0x0;
    *(uint8_t*)0x600000001e76 = 0x0;
    *(uint8_t*)0x600000001e75 = 0x0;
    *(uint8_t*)0x600000001e74 = 0x0;
    *(uint8_t*)0x600000001e73 = 0x0;
    *(uint8_t*)0x600000001e72 = 0x0;
    *(uint8_t*)0x600000001e71 = 0x0;
    *(uint128_t*)0x600000001e70 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000001e8f = 0x0;
    *(uint8_t*)0x600000001e8e = 0x0;
    *(uint8_t*)0x600000001e8d = 0x0;
    *(uint8_t*)0x600000001e8c = 0x0;
    *(uint8_t*)0x600000001e8b = 0x0;
    *(uint8_t*)0x600000001e8a = 0x0;
    *(uint8_t*)0x600000001e89 = 0x0;
    *(uint8_t*)0x600000001e88 = 0x0;
    *(uint8_t*)0x600000001e87 = 0x0;
    *(uint8_t*)0x600000001e86 = 0x0;
    *(uint8_t*)0x600000001e85 = 0x0;
    *(uint8_t*)0x600000001e84 = 0x0;
    *(uint8_t*)0x600000001e83 = 0x0;
    *(uint8_t*)0x600000001e82 = 0x0;
    *(uint8_t*)0x600000001e81 = 0x0;
    *(uint128_t*)0x600000001e80 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000001e9f = 0x0;
    *(uint8_t*)0x600000001e9e = 0x0;
    *(uint8_t*)0x600000001e9d = 0x0;
    *(uint8_t*)0x600000001e9c = 0x0;
    *(uint8_t*)0x600000001e9b = 0x0;
    *(uint8_t*)0x600000001e9a = 0x0;
    *(uint8_t*)0x600000001e99 = 0x0;
    *(uint8_t*)0x600000001e98 = 0x0;
    *(uint8_t*)0x600000001e97 = 0x0;
    *(uint8_t*)0x600000001e96 = 0x0;
    *(uint8_t*)0x600000001e95 = 0x0;
    *(uint8_t*)0x600000001e94 = 0x0;
    *(uint8_t*)0x600000001e93 = 0x0;
    *(uint8_t*)0x600000001e92 = 0x0;
    *(uint8_t*)0x600000001e91 = 0x0;
    *(uint128_t*)0x600000001e90 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000001eaf = 0x0;
    *(uint8_t*)0x600000001eae = 0x0;
    *(uint8_t*)0x600000001ead = 0x0;
    *(uint8_t*)0x600000001eac = 0x0;
    *(uint8_t*)0x600000001eab = 0x0;
    *(uint8_t*)0x600000001eaa = 0x0;
    *(uint8_t*)0x600000001ea9 = 0x0;
    *(uint8_t*)0x600000001ea8 = 0x0;
    *(uint8_t*)0x600000001ea7 = 0x0;
    *(uint8_t*)0x600000001ea6 = 0x0;
    *(uint8_t*)0x600000001ea5 = 0x0;
    *(uint8_t*)0x600000001ea4 = 0x0;
    *(uint8_t*)0x600000001ea3 = 0x0;
    *(uint8_t*)0x600000001ea2 = 0x0;
    *(uint8_t*)0x600000001ea1 = 0x0;
    *(uint128_t*)0x600000001ea0 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000001ebf = 0x0;
    *(uint8_t*)0x600000001ebe = 0x0;
    *(uint8_t*)0x600000001ebd = 0x0;
    *(uint8_t*)0x600000001ebc = 0x0;
    *(uint8_t*)0x600000001ebb = 0x0;
    *(uint8_t*)0x600000001eba = 0x0;
    *(uint8_t*)0x600000001eb9 = 0x0;
    *(uint8_t*)0x600000001eb8 = 0x0;
    *(uint8_t*)0x600000001eb7 = 0x0;
    *(uint8_t*)0x600000001eb6 = 0x0;
    *(uint8_t*)0x600000001eb5 = 0x0;
    *(uint8_t*)0x600000001eb4 = 0x0;
    *(uint8_t*)0x600000001eb3 = 0x0;
    *(uint8_t*)0x600000001eb2 = 0x0;
    *(uint8_t*)0x600000001eb1 = 0x0;
    *(uint128_t*)0x600000001eb0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000001ecf = 0x0;
    *(uint8_t*)0x600000001ece = 0x0;
    *(uint8_t*)0x600000001ecd = 0x0;
    *(uint8_t*)0x600000001ecc = 0x0;
    *(uint8_t*)0x600000001ecb = 0x0;
    *(uint8_t*)0x600000001eca = 0x0;
    *(uint8_t*)0x600000001ec9 = 0x0;
    *(uint8_t*)0x600000001ec8 = 0x0;
    *(uint8_t*)0x600000001ec7 = 0x0;
    *(uint8_t*)0x600000001ec6 = 0x0;
    *(uint8_t*)0x600000001ec5 = 0x0;
    *(uint8_t*)0x600000001ec4 = 0x0;
    *(uint8_t*)0x600000001ec3 = 0x0;
    *(uint8_t*)0x600000001ec2 = 0x0;
    *(uint8_t*)0x600000001ec1 = 0x0;
    *(uint128_t*)0x600000001ec0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990c950;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000001edf = 0x0;
    *(uint8_t*)0x600000001ede = 0x0;
    *(uint8_t*)0x600000001edd = 0x0;
    *(uint8_t*)0x600000001edc = 0x0;
    *(uint8_t*)0x600000001edb = 0x0;
    *(uint8_t*)0x600000001eda = 0x0;
    *(uint8_t*)0x600000001ed9 = 0x0;
    *(uint8_t*)0x600000001ed8 = 0x0;
    *(uint8_t*)0x600000001ed7 = 0x0;
    *(uint8_t*)0x600000001ed6 = 0x0;
    *(uint8_t*)0x600000001ed5 = 0x0;
    *(uint8_t*)0x600000001ed4 = 0x0;
    *(uint8_t*)0x600000001ed3 = 0x0;
    *(uint8_t*)0x600000001ed2 = 0x0;
    *(uint8_t*)0x600000001ed1 = 0x0;
    *(uint128_t*)0x600000001ed0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000001eef = 0x0;
    *(uint8_t*)0x600000001eee = 0x0;
    *(uint8_t*)0x600000001eed = 0x0;
    *(uint8_t*)0x600000001eec = 0x0;
    *(uint8_t*)0x600000001eeb = 0x0;
    *(uint8_t*)0x600000001eea = 0x0;
    *(uint8_t*)0x600000001ee9 = 0x0;
    *(uint8_t*)0x600000001ee8 = 0x0;
    *(uint8_t*)0x600000001ee7 = 0x0;
    *(uint8_t*)0x600000001ee6 = 0x0;
    *(uint8_t*)0x600000001ee5 = 0x0;
    *(uint8_t*)0x600000001ee4 = 0x0;
    *(uint8_t*)0x600000001ee3 = 0x0;
    *(uint8_t*)0x600000001ee2 = 0x0;
    *(uint8_t*)0x600000001ee1 = 0x0;
    *(uint128_t*)0x600000001ee0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000001eff = 0x0;
    *(uint8_t*)0x600000001efe = 0x0;
    *(uint8_t*)0x600000001efd = 0x0;
    *(uint8_t*)0x600000001efc = 0x0;
    *(uint8_t*)0x600000001efb = 0x0;
    *(uint8_t*)0x600000001efa = 0x0;
    *(uint8_t*)0x600000001ef9 = 0x0;
    *(uint8_t*)0x600000001ef8 = 0x0;
    *(uint8_t*)0x600000001ef7 = 0x0;
    *(uint8_t*)0x600000001ef6 = 0x0;
    *(uint8_t*)0x600000001ef5 = 0x0;
    *(uint8_t*)0x600000001ef4 = 0x0;
    *(uint8_t*)0x600000001ef3 = 0x0;
    *(uint8_t*)0x600000001ef2 = 0x0;
    *(uint8_t*)0x600000001ef1 = 0x0;
    *(uint128_t*)0x600000001ef0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000001f0f = 0x0;
    *(uint8_t*)0x600000001f0e = 0x0;
    *(uint8_t*)0x600000001f0d = 0x0;
    *(uint8_t*)0x600000001f0c = 0x0;
    *(uint8_t*)0x600000001f0b = 0x0;
    *(uint8_t*)0x600000001f0a = 0x0;
    *(uint8_t*)0x600000001f09 = 0x0;
    *(uint8_t*)0x600000001f08 = 0x0;
    *(uint8_t*)0x600000001f07 = 0x0;
    *(uint8_t*)0x600000001f06 = 0x0;
    *(uint8_t*)0x600000001f05 = 0x0;
    *(uint8_t*)0x600000001f04 = 0x0;
    *(uint8_t*)0x600000001f03 = 0x0;
    *(uint8_t*)0x600000001f02 = 0x0;
    *(uint8_t*)0x600000001f01 = 0x0;
    *(uint128_t*)0x600000001f00 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000001f1f = 0x0;
    *(uint8_t*)0x600000001f1e = 0x0;
    *(uint8_t*)0x600000001f1d = 0x0;
    *(uint8_t*)0x600000001f1c = 0x0;
    *(uint8_t*)0x600000001f1b = 0x0;
    *(uint8_t*)0x600000001f1a = 0x0;
    *(uint8_t*)0x600000001f19 = 0x0;
    *(uint8_t*)0x600000001f18 = 0x0;
    *(uint8_t*)0x600000001f17 = 0x0;
    *(uint8_t*)0x600000001f16 = 0x0;
    *(uint8_t*)0x600000001f15 = 0x0;
    *(uint8_t*)0x600000001f14 = 0x0;
    *(uint8_t*)0x600000001f13 = 0x0;
    *(uint8_t*)0x600000001f12 = 0x0;
    *(uint8_t*)0x600000001f11 = 0x0;
    *(uint128_t*)0x600000001f10 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000001f2f = 0x0;
    *(uint8_t*)0x600000001f2e = 0x0;
    *(uint8_t*)0x600000001f2d = 0x0;
    *(uint8_t*)0x600000001f2c = 0x0;
    *(uint8_t*)0x600000001f2b = 0x0;
    *(uint8_t*)0x600000001f2a = 0x0;
    *(uint8_t*)0x600000001f29 = 0x0;
    *(uint8_t*)0x600000001f28 = 0x0;
    *(uint8_t*)0x600000001f27 = 0x0;
    *(uint8_t*)0x600000001f26 = 0x0;
    *(uint8_t*)0x600000001f25 = 0x0;
    *(uint8_t*)0x600000001f24 = 0x0;
    *(uint8_t*)0x600000001f23 = 0x0;
    *(uint8_t*)0x600000001f22 = 0x0;
    *(uint8_t*)0x600000001f21 = 0x0;
    *(uint128_t*)0x600000001f20 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000001f3f = 0x0;
    *(uint8_t*)0x600000001f3e = 0x0;
    *(uint8_t*)0x600000001f3d = 0x0;
    *(uint8_t*)0x600000001f3c = 0x0;
    *(uint8_t*)0x600000001f3b = 0x0;
    *(uint8_t*)0x600000001f3a = 0x0;
    *(uint8_t*)0x600000001f39 = 0x0;
    *(uint8_t*)0x600000001f38 = 0x0;
    *(uint8_t*)0x600000001f37 = 0x0;
    *(uint8_t*)0x600000001f36 = 0x0;
    *(uint8_t*)0x600000001f35 = 0x0;
    *(uint8_t*)0x600000001f34 = 0x0;
    *(uint8_t*)0x600000001f33 = 0x0;
    *(uint8_t*)0x600000001f32 = 0x0;
    *(uint8_t*)0x600000001f31 = 0x0;
    *(uint128_t*)0x600000001f30 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000001f4f = 0x0;
    *(uint8_t*)0x600000001f4e = 0x0;
    *(uint8_t*)0x600000001f4d = 0x0;
    *(uint8_t*)0x600000001f4c = 0x0;
    *(uint8_t*)0x600000001f4b = 0x0;
    *(uint8_t*)0x600000001f4a = 0x0;
    *(uint8_t*)0x600000001f49 = 0x0;
    *(uint8_t*)0x600000001f48 = 0x0;
    *(uint8_t*)0x600000001f47 = 0x0;
    *(uint8_t*)0x600000001f46 = 0x0;
    *(uint8_t*)0x600000001f45 = 0x0;
    *(uint8_t*)0x600000001f44 = 0x0;
    *(uint8_t*)0x600000001f43 = 0x0;
    *(uint8_t*)0x600000001f42 = 0x0;
    *(uint8_t*)0x600000001f41 = 0x0;
    *(uint128_t*)0x600000001f40 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990c8d0;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000001f5f = 0x0;
    *(uint8_t*)0x600000001f5e = 0x0;
    *(uint8_t*)0x600000001f5d = 0x0;
    *(uint8_t*)0x600000001f5c = 0x0;
    *(uint8_t*)0x600000001f5b = 0x0;
    *(uint8_t*)0x600000001f5a = 0x0;
    *(uint8_t*)0x600000001f59 = 0x0;
    *(uint8_t*)0x600000001f58 = 0x0;
    *(uint8_t*)0x600000001f57 = 0x0;
    *(uint8_t*)0x600000001f56 = 0x0;
    *(uint8_t*)0x600000001f55 = 0x0;
    *(uint8_t*)0x600000001f54 = 0x0;
    *(uint8_t*)0x600000001f53 = 0x0;
    *(uint8_t*)0x600000001f52 = 0x0;
    *(uint8_t*)0x600000001f51 = 0x0;
    *(uint128_t*)0x600000001f50 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000001f6f = 0x0;
    *(uint8_t*)0x600000001f6e = 0x0;
    *(uint8_t*)0x600000001f6d = 0x0;
    *(uint8_t*)0x600000001f6c = 0x0;
    *(uint8_t*)0x600000001f6b = 0x0;
    *(uint8_t*)0x600000001f6a = 0x0;
    *(uint8_t*)0x600000001f69 = 0x0;
    *(uint8_t*)0x600000001f68 = 0x0;
    *(uint8_t*)0x600000001f67 = 0x0;
    *(uint8_t*)0x600000001f66 = 0x0;
    *(uint8_t*)0x600000001f65 = 0x0;
    *(uint8_t*)0x600000001f64 = 0x0;
    *(uint8_t*)0x600000001f63 = 0x0;
    *(uint8_t*)0x600000001f62 = 0x0;
    *(uint8_t*)0x600000001f61 = 0x0;
    *(uint128_t*)0x600000001f60 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000001f7f = 0x0;
    *(uint8_t*)0x600000001f7e = 0x0;
    *(uint8_t*)0x600000001f7d = 0x0;
    *(uint8_t*)0x600000001f7c = 0x0;
    *(uint8_t*)0x600000001f7b = 0x0;
    *(uint8_t*)0x600000001f7a = 0x0;
    *(uint8_t*)0x600000001f79 = 0x0;
    *(uint8_t*)0x600000001f78 = 0x0;
    *(uint8_t*)0x600000001f77 = 0x0;
    *(uint8_t*)0x600000001f76 = 0x0;
    *(uint8_t*)0x600000001f75 = 0x0;
    *(uint8_t*)0x600000001f74 = 0x0;
    *(uint8_t*)0x600000001f73 = 0x0;
    *(uint8_t*)0x600000001f72 = 0x0;
    *(uint8_t*)0x600000001f71 = 0x0;
    *(uint128_t*)0x600000001f70 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000001f8f = 0x0;
    *(uint8_t*)0x600000001f8e = 0x0;
    *(uint8_t*)0x600000001f8d = 0x0;
    *(uint8_t*)0x600000001f8c = 0x0;
    *(uint8_t*)0x600000001f8b = 0x0;
    *(uint8_t*)0x600000001f8a = 0x0;
    *(uint8_t*)0x600000001f89 = 0x0;
    *(uint8_t*)0x600000001f88 = 0x0;
    *(uint8_t*)0x600000001f87 = 0x0;
    *(uint8_t*)0x600000001f86 = 0x0;
    *(uint8_t*)0x600000001f85 = 0x0;
    *(uint8_t*)0x600000001f84 = 0x0;
    *(uint8_t*)0x600000001f83 = 0x0;
    *(uint8_t*)0x600000001f82 = 0x0;
    *(uint8_t*)0x600000001f81 = 0x0;
    *(uint128_t*)0x600000001f80 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000001f9f = 0x0;
    *(uint8_t*)0x600000001f9e = 0x0;
    *(uint8_t*)0x600000001f9d = 0x0;
    *(uint8_t*)0x600000001f9c = 0x0;
    *(uint8_t*)0x600000001f9b = 0x0;
    *(uint8_t*)0x600000001f9a = 0x0;
    *(uint8_t*)0x600000001f99 = 0x0;
    *(uint8_t*)0x600000001f98 = 0x0;
    *(uint8_t*)0x600000001f97 = 0x0;
    *(uint8_t*)0x600000001f96 = 0x0;
    *(uint8_t*)0x600000001f95 = 0x0;
    *(uint8_t*)0x600000001f94 = 0x0;
    *(uint8_t*)0x600000001f93 = 0x0;
    *(uint8_t*)0x600000001f92 = 0x0;
    *(uint8_t*)0x600000001f91 = 0x0;
    *(uint128_t*)0x600000001f90 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000001faf = 0x0;
    *(uint8_t*)0x600000001fae = 0x0;
    *(uint8_t*)0x600000001fad = 0x0;
    *(uint8_t*)0x600000001fac = 0x0;
    *(uint8_t*)0x600000001fab = 0x0;
    *(uint8_t*)0x600000001faa = 0x0;
    *(uint8_t*)0x600000001fa9 = 0x0;
    *(uint8_t*)0x600000001fa8 = 0x0;
    *(uint8_t*)0x600000001fa7 = 0x0;
    *(uint8_t*)0x600000001fa6 = 0x0;
    *(uint8_t*)0x600000001fa5 = 0x0;
    *(uint8_t*)0x600000001fa4 = 0x0;
    *(uint8_t*)0x600000001fa3 = 0x0;
    *(uint8_t*)0x600000001fa2 = 0x0;
    *(uint8_t*)0x600000001fa1 = 0x0;
    *(uint128_t*)0x600000001fa0 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000001fbf = 0x0;
    *(uint8_t*)0x600000001fbe = 0x0;
    *(uint8_t*)0x600000001fbd = 0x0;
    *(uint8_t*)0x600000001fbc = 0x0;
    *(uint8_t*)0x600000001fbb = 0x0;
    *(uint8_t*)0x600000001fba = 0x0;
    *(uint8_t*)0x600000001fb9 = 0x0;
    *(uint8_t*)0x600000001fb8 = 0x0;
    *(uint8_t*)0x600000001fb7 = 0x0;
    *(uint8_t*)0x600000001fb6 = 0x0;
    *(uint8_t*)0x600000001fb5 = 0x0;
    *(uint8_t*)0x600000001fb4 = 0x0;
    *(uint8_t*)0x600000001fb3 = 0x0;
    *(uint8_t*)0x600000001fb2 = 0x0;
    *(uint8_t*)0x600000001fb1 = 0x0;
    *(uint128_t*)0x600000001fb0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000001fcf = 0x0;
    *(uint8_t*)0x600000001fce = 0x0;
    *(uint8_t*)0x600000001fcd = 0x0;
    *(uint8_t*)0x600000001fcc = 0x0;
    *(uint8_t*)0x600000001fcb = 0x0;
    *(uint8_t*)0x600000001fca = 0x0;
    *(uint8_t*)0x600000001fc9 = 0x0;
    *(uint8_t*)0x600000001fc8 = 0x0;
    *(uint8_t*)0x600000001fc7 = 0x0;
    *(uint8_t*)0x600000001fc6 = 0x0;
    *(uint8_t*)0x600000001fc5 = 0x0;
    *(uint8_t*)0x600000001fc4 = 0x0;
    *(uint8_t*)0x600000001fc3 = 0x0;
    *(uint8_t*)0x600000001fc2 = 0x0;
    *(uint8_t*)0x600000001fc1 = 0x0;
    *(uint128_t*)0x600000001fc0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990c850;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000001fdf = 0x0;
    *(uint8_t*)0x600000001fde = 0x0;
    *(uint8_t*)0x600000001fdd = 0x0;
    *(uint8_t*)0x600000001fdc = 0x0;
    *(uint8_t*)0x600000001fdb = 0x0;
    *(uint8_t*)0x600000001fda = 0x0;
    *(uint8_t*)0x600000001fd9 = 0x0;
    *(uint8_t*)0x600000001fd8 = 0x0;
    *(uint8_t*)0x600000001fd7 = 0x0;
    *(uint8_t*)0x600000001fd6 = 0x0;
    *(uint8_t*)0x600000001fd5 = 0x0;
    *(uint8_t*)0x600000001fd4 = 0x0;
    *(uint8_t*)0x600000001fd3 = 0x0;
    *(uint8_t*)0x600000001fd2 = 0x0;
    *(uint8_t*)0x600000001fd1 = 0x0;
    *(uint128_t*)0x600000001fd0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000001fef = 0x0;
    *(uint8_t*)0x600000001fee = 0x0;
    *(uint8_t*)0x600000001fed = 0x0;
    *(uint8_t*)0x600000001fec = 0x0;
    *(uint8_t*)0x600000001feb = 0x0;
    *(uint8_t*)0x600000001fea = 0x0;
    *(uint8_t*)0x600000001fe9 = 0x0;
    *(uint8_t*)0x600000001fe8 = 0x0;
    *(uint8_t*)0x600000001fe7 = 0x0;
    *(uint8_t*)0x600000001fe6 = 0x0;
    *(uint8_t*)0x600000001fe5 = 0x0;
    *(uint8_t*)0x600000001fe4 = 0x0;
    *(uint8_t*)0x600000001fe3 = 0x0;
    *(uint8_t*)0x600000001fe2 = 0x0;
    *(uint8_t*)0x600000001fe1 = 0x0;
    *(uint128_t*)0x600000001fe0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000001fff = 0x0;
    *(uint8_t*)0x600000001ffe = 0x0;
    *(uint8_t*)0x600000001ffd = 0x0;
    *(uint8_t*)0x600000001ffc = 0x0;
    *(uint8_t*)0x600000001ffb = 0x0;
    *(uint8_t*)0x600000001ffa = 0x0;
    *(uint8_t*)0x600000001ff9 = 0x0;
    *(uint8_t*)0x600000001ff8 = 0x0;
    *(uint8_t*)0x600000001ff7 = 0x0;
    *(uint8_t*)0x600000001ff6 = 0x0;
    *(uint8_t*)0x600000001ff5 = 0x0;
    *(uint8_t*)0x600000001ff4 = 0x0;
    *(uint8_t*)0x600000001ff3 = 0x0;
    *(uint8_t*)0x600000001ff2 = 0x0;
    *(uint8_t*)0x600000001ff1 = 0x0;
    *(uint128_t*)0x600000001ff0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000200f = 0x0;
    *(uint8_t*)0x60000000200e = 0x0;
    *(uint8_t*)0x60000000200d = 0x0;
    *(uint8_t*)0x60000000200c = 0x0;
    *(uint8_t*)0x60000000200b = 0x0;
    *(uint8_t*)0x60000000200a = 0x0;
    *(uint8_t*)0x600000002009 = 0x0;
    *(uint8_t*)0x600000002008 = 0x0;
    *(uint8_t*)0x600000002007 = 0x0;
    *(uint8_t*)0x600000002006 = 0x0;
    *(uint8_t*)0x600000002005 = 0x0;
    *(uint8_t*)0x600000002004 = 0x0;
    *(uint8_t*)0x600000002003 = 0x0;
    *(uint8_t*)0x600000002002 = 0x0;
    *(uint8_t*)0x600000002001 = 0x0;
    *(uint128_t*)0x600000002000 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000201f = 0x0;
    *(uint8_t*)0x60000000201e = 0x0;
    *(uint8_t*)0x60000000201d = 0x0;
    *(uint8_t*)0x60000000201c = 0x0;
    *(uint8_t*)0x60000000201b = 0x0;
    *(uint8_t*)0x60000000201a = 0x0;
    *(uint8_t*)0x600000002019 = 0x0;
    *(uint8_t*)0x600000002018 = 0x0;
    *(uint8_t*)0x600000002017 = 0x0;
    *(uint8_t*)0x600000002016 = 0x0;
    *(uint8_t*)0x600000002015 = 0x0;
    *(uint8_t*)0x600000002014 = 0x0;
    *(uint8_t*)0x600000002013 = 0x0;
    *(uint8_t*)0x600000002012 = 0x0;
    *(uint8_t*)0x600000002011 = 0x0;
    *(uint128_t*)0x600000002010 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000202f = 0x0;
    *(uint8_t*)0x60000000202e = 0x0;
    *(uint8_t*)0x60000000202d = 0x0;
    *(uint8_t*)0x60000000202c = 0x0;
    *(uint8_t*)0x60000000202b = 0x0;
    *(uint8_t*)0x60000000202a = 0x0;
    *(uint8_t*)0x600000002029 = 0x0;
    *(uint8_t*)0x600000002028 = 0x0;
    *(uint8_t*)0x600000002027 = 0x0;
    *(uint8_t*)0x600000002026 = 0x0;
    *(uint8_t*)0x600000002025 = 0x0;
    *(uint8_t*)0x600000002024 = 0x0;
    *(uint8_t*)0x600000002023 = 0x0;
    *(uint8_t*)0x600000002022 = 0x0;
    *(uint8_t*)0x600000002021 = 0x0;
    *(uint128_t*)0x600000002020 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000203f = 0x0;
    *(uint8_t*)0x60000000203e = 0x0;
    *(uint8_t*)0x60000000203d = 0x0;
    *(uint8_t*)0x60000000203c = 0x0;
    *(uint8_t*)0x60000000203b = 0x0;
    *(uint8_t*)0x60000000203a = 0x0;
    *(uint8_t*)0x600000002039 = 0x0;
    *(uint8_t*)0x600000002038 = 0x0;
    *(uint8_t*)0x600000002037 = 0x0;
    *(uint8_t*)0x600000002036 = 0x0;
    *(uint8_t*)0x600000002035 = 0x0;
    *(uint8_t*)0x600000002034 = 0x0;
    *(uint8_t*)0x600000002033 = 0x0;
    *(uint8_t*)0x600000002032 = 0x0;
    *(uint8_t*)0x600000002031 = 0x0;
    *(uint128_t*)0x600000002030 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x60000000204f = 0x0;
    *(uint8_t*)0x60000000204e = 0x0;
    *(uint8_t*)0x60000000204d = 0x0;
    *(uint8_t*)0x60000000204c = 0x0;
    *(uint8_t*)0x60000000204b = 0x0;
    *(uint8_t*)0x60000000204a = 0x0;
    *(uint8_t*)0x600000002049 = 0x0;
    *(uint8_t*)0x600000002048 = 0x0;
    *(uint8_t*)0x600000002047 = 0x0;
    *(uint8_t*)0x600000002046 = 0x0;
    *(uint8_t*)0x600000002045 = 0x0;
    *(uint8_t*)0x600000002044 = 0x0;
    *(uint8_t*)0x600000002043 = 0x0;
    *(uint8_t*)0x600000002042 = 0x0;
    *(uint8_t*)0x600000002041 = 0x0;
    *(uint128_t*)0x600000002040 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990c7d0;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x60000000205f = 0x0;
    *(uint8_t*)0x60000000205e = 0x0;
    *(uint8_t*)0x60000000205d = 0x0;
    *(uint8_t*)0x60000000205c = 0x0;
    *(uint8_t*)0x60000000205b = 0x0;
    *(uint8_t*)0x60000000205a = 0x0;
    *(uint8_t*)0x600000002059 = 0x0;
    *(uint8_t*)0x600000002058 = 0x0;
    *(uint8_t*)0x600000002057 = 0x0;
    *(uint8_t*)0x600000002056 = 0x0;
    *(uint8_t*)0x600000002055 = 0x0;
    *(uint8_t*)0x600000002054 = 0x0;
    *(uint8_t*)0x600000002053 = 0x0;
    *(uint8_t*)0x600000002052 = 0x0;
    *(uint8_t*)0x600000002051 = 0x0;
    *(uint128_t*)0x600000002050 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x60000000206f = 0x0;
    *(uint8_t*)0x60000000206e = 0x0;
    *(uint8_t*)0x60000000206d = 0x0;
    *(uint8_t*)0x60000000206c = 0x0;
    *(uint8_t*)0x60000000206b = 0x0;
    *(uint8_t*)0x60000000206a = 0x0;
    *(uint8_t*)0x600000002069 = 0x0;
    *(uint8_t*)0x600000002068 = 0x0;
    *(uint8_t*)0x600000002067 = 0x0;
    *(uint8_t*)0x600000002066 = 0x0;
    *(uint8_t*)0x600000002065 = 0x0;
    *(uint8_t*)0x600000002064 = 0x0;
    *(uint8_t*)0x600000002063 = 0x0;
    *(uint8_t*)0x600000002062 = 0x0;
    *(uint8_t*)0x600000002061 = 0x0;
    *(uint128_t*)0x600000002060 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x60000000207f = 0x0;
    *(uint8_t*)0x60000000207e = 0x0;
    *(uint8_t*)0x60000000207d = 0x0;
    *(uint8_t*)0x60000000207c = 0x0;
    *(uint8_t*)0x60000000207b = 0x0;
    *(uint8_t*)0x60000000207a = 0x0;
    *(uint8_t*)0x600000002079 = 0x0;
    *(uint8_t*)0x600000002078 = 0x0;
    *(uint8_t*)0x600000002077 = 0x0;
    *(uint8_t*)0x600000002076 = 0x0;
    *(uint8_t*)0x600000002075 = 0x0;
    *(uint8_t*)0x600000002074 = 0x0;
    *(uint8_t*)0x600000002073 = 0x0;
    *(uint8_t*)0x600000002072 = 0x0;
    *(uint8_t*)0x600000002071 = 0x0;
    *(uint128_t*)0x600000002070 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000208f = 0x0;
    *(uint8_t*)0x60000000208e = 0x0;
    *(uint8_t*)0x60000000208d = 0x0;
    *(uint8_t*)0x60000000208c = 0x0;
    *(uint8_t*)0x60000000208b = 0x0;
    *(uint8_t*)0x60000000208a = 0x0;
    *(uint8_t*)0x600000002089 = 0x0;
    *(uint8_t*)0x600000002088 = 0x0;
    *(uint8_t*)0x600000002087 = 0x0;
    *(uint8_t*)0x600000002086 = 0x0;
    *(uint8_t*)0x600000002085 = 0x0;
    *(uint8_t*)0x600000002084 = 0x0;
    *(uint8_t*)0x600000002083 = 0x0;
    *(uint8_t*)0x600000002082 = 0x0;
    *(uint8_t*)0x600000002081 = 0x0;
    *(uint128_t*)0x600000002080 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000209f = 0x0;
    *(uint8_t*)0x60000000209e = 0x0;
    *(uint8_t*)0x60000000209d = 0x0;
    *(uint8_t*)0x60000000209c = 0x0;
    *(uint8_t*)0x60000000209b = 0x0;
    *(uint8_t*)0x60000000209a = 0x0;
    *(uint8_t*)0x600000002099 = 0x0;
    *(uint8_t*)0x600000002098 = 0x0;
    *(uint8_t*)0x600000002097 = 0x0;
    *(uint8_t*)0x600000002096 = 0x0;
    *(uint8_t*)0x600000002095 = 0x0;
    *(uint8_t*)0x600000002094 = 0x0;
    *(uint8_t*)0x600000002093 = 0x0;
    *(uint8_t*)0x600000002092 = 0x0;
    *(uint8_t*)0x600000002091 = 0x0;
    *(uint128_t*)0x600000002090 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x6000000020af = 0x0;
    *(uint8_t*)0x6000000020ae = 0x0;
    *(uint8_t*)0x6000000020ad = 0x0;
    *(uint8_t*)0x6000000020ac = 0x0;
    *(uint8_t*)0x6000000020ab = 0x0;
    *(uint8_t*)0x6000000020aa = 0x0;
    *(uint8_t*)0x6000000020a9 = 0x0;
    *(uint8_t*)0x6000000020a8 = 0x0;
    *(uint8_t*)0x6000000020a7 = 0x0;
    *(uint8_t*)0x6000000020a6 = 0x0;
    *(uint8_t*)0x6000000020a5 = 0x0;
    *(uint8_t*)0x6000000020a4 = 0x0;
    *(uint8_t*)0x6000000020a3 = 0x0;
    *(uint8_t*)0x6000000020a2 = 0x0;
    *(uint8_t*)0x6000000020a1 = 0x0;
    *(uint128_t*)0x6000000020a0 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x6000000020bf = 0x0;
    *(uint8_t*)0x6000000020be = 0x0;
    *(uint8_t*)0x6000000020bd = 0x0;
    *(uint8_t*)0x6000000020bc = 0x0;
    *(uint8_t*)0x6000000020bb = 0x0;
    *(uint8_t*)0x6000000020ba = 0x0;
    *(uint8_t*)0x6000000020b9 = 0x0;
    *(uint8_t*)0x6000000020b8 = 0x0;
    *(uint8_t*)0x6000000020b7 = 0x0;
    *(uint8_t*)0x6000000020b6 = 0x0;
    *(uint8_t*)0x6000000020b5 = 0x0;
    *(uint8_t*)0x6000000020b4 = 0x0;
    *(uint8_t*)0x6000000020b3 = 0x0;
    *(uint8_t*)0x6000000020b2 = 0x0;
    *(uint8_t*)0x6000000020b1 = 0x0;
    *(uint128_t*)0x6000000020b0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x6000000020cf = 0x0;
    *(uint8_t*)0x6000000020ce = 0x0;
    *(uint8_t*)0x6000000020cd = 0x0;
    *(uint8_t*)0x6000000020cc = 0x0;
    *(uint8_t*)0x6000000020cb = 0x0;
    *(uint8_t*)0x6000000020ca = 0x0;
    *(uint8_t*)0x6000000020c9 = 0x0;
    *(uint8_t*)0x6000000020c8 = 0x0;
    *(uint8_t*)0x6000000020c7 = 0x0;
    *(uint8_t*)0x6000000020c6 = 0x0;
    *(uint8_t*)0x6000000020c5 = 0x0;
    *(uint8_t*)0x6000000020c4 = 0x0;
    *(uint8_t*)0x6000000020c3 = 0x0;
    *(uint8_t*)0x6000000020c2 = 0x0;
    *(uint8_t*)0x6000000020c1 = 0x0;
    *(uint128_t*)0x6000000020c0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990c750;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x6000000020df = 0x0;
    *(uint8_t*)0x6000000020de = 0x0;
    *(uint8_t*)0x6000000020dd = 0x0;
    *(uint8_t*)0x6000000020dc = 0x0;
    *(uint8_t*)0x6000000020db = 0x0;
    *(uint8_t*)0x6000000020da = 0x0;
    *(uint8_t*)0x6000000020d9 = 0x0;
    *(uint8_t*)0x6000000020d8 = 0x0;
    *(uint8_t*)0x6000000020d7 = 0x0;
    *(uint8_t*)0x6000000020d6 = 0x0;
    *(uint8_t*)0x6000000020d5 = 0x0;
    *(uint8_t*)0x6000000020d4 = 0x0;
    *(uint8_t*)0x6000000020d3 = 0x0;
    *(uint8_t*)0x6000000020d2 = 0x0;
    *(uint8_t*)0x6000000020d1 = 0x0;
    *(uint128_t*)0x6000000020d0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x6000000020ef = 0x0;
    *(uint8_t*)0x6000000020ee = 0x0;
    *(uint8_t*)0x6000000020ed = 0x0;
    *(uint8_t*)0x6000000020ec = 0x0;
    *(uint8_t*)0x6000000020eb = 0x0;
    *(uint8_t*)0x6000000020ea = 0x0;
    *(uint8_t*)0x6000000020e9 = 0x0;
    *(uint8_t*)0x6000000020e8 = 0x0;
    *(uint8_t*)0x6000000020e7 = 0x0;
    *(uint8_t*)0x6000000020e6 = 0x0;
    *(uint8_t*)0x6000000020e5 = 0x0;
    *(uint8_t*)0x6000000020e4 = 0x0;
    *(uint8_t*)0x6000000020e3 = 0x0;
    *(uint8_t*)0x6000000020e2 = 0x0;
    *(uint8_t*)0x6000000020e1 = 0x0;
    *(uint128_t*)0x6000000020e0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x6000000020ff = 0x0;
    *(uint8_t*)0x6000000020fe = 0x0;
    *(uint8_t*)0x6000000020fd = 0x0;
    *(uint8_t*)0x6000000020fc = 0x0;
    *(uint8_t*)0x6000000020fb = 0x0;
    *(uint8_t*)0x6000000020fa = 0x0;
    *(uint8_t*)0x6000000020f9 = 0x0;
    *(uint8_t*)0x6000000020f8 = 0x0;
    *(uint8_t*)0x6000000020f7 = 0x0;
    *(uint8_t*)0x6000000020f6 = 0x0;
    *(uint8_t*)0x6000000020f5 = 0x0;
    *(uint8_t*)0x6000000020f4 = 0x0;
    *(uint8_t*)0x6000000020f3 = 0x0;
    *(uint8_t*)0x6000000020f2 = 0x0;
    *(uint8_t*)0x6000000020f1 = 0x0;
    *(uint128_t*)0x6000000020f0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000210f = 0x0;
    *(uint8_t*)0x60000000210e = 0x0;
    *(uint8_t*)0x60000000210d = 0x0;
    *(uint8_t*)0x60000000210c = 0x0;
    *(uint8_t*)0x60000000210b = 0x0;
    *(uint8_t*)0x60000000210a = 0x0;
    *(uint8_t*)0x600000002109 = 0x0;
    *(uint8_t*)0x600000002108 = 0x0;
    *(uint8_t*)0x600000002107 = 0x0;
    *(uint8_t*)0x600000002106 = 0x0;
    *(uint8_t*)0x600000002105 = 0x0;
    *(uint8_t*)0x600000002104 = 0x0;
    *(uint8_t*)0x600000002103 = 0x0;
    *(uint8_t*)0x600000002102 = 0x0;
    *(uint8_t*)0x600000002101 = 0x0;
    *(uint128_t*)0x600000002100 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000211f = 0x0;
    *(uint8_t*)0x60000000211e = 0x0;
    *(uint8_t*)0x60000000211d = 0x0;
    *(uint8_t*)0x60000000211c = 0x0;
    *(uint8_t*)0x60000000211b = 0x0;
    *(uint8_t*)0x60000000211a = 0x0;
    *(uint8_t*)0x600000002119 = 0x0;
    *(uint8_t*)0x600000002118 = 0x0;
    *(uint8_t*)0x600000002117 = 0x0;
    *(uint8_t*)0x600000002116 = 0x0;
    *(uint8_t*)0x600000002115 = 0x0;
    *(uint8_t*)0x600000002114 = 0x0;
    *(uint8_t*)0x600000002113 = 0x0;
    *(uint8_t*)0x600000002112 = 0x0;
    *(uint8_t*)0x600000002111 = 0x0;
    *(uint128_t*)0x600000002110 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000212f = 0x0;
    *(uint8_t*)0x60000000212e = 0x0;
    *(uint8_t*)0x60000000212d = 0x0;
    *(uint8_t*)0x60000000212c = 0x0;
    *(uint8_t*)0x60000000212b = 0x0;
    *(uint8_t*)0x60000000212a = 0x0;
    *(uint8_t*)0x600000002129 = 0x0;
    *(uint8_t*)0x600000002128 = 0x0;
    *(uint8_t*)0x600000002127 = 0x0;
    *(uint8_t*)0x600000002126 = 0x0;
    *(uint8_t*)0x600000002125 = 0x0;
    *(uint8_t*)0x600000002124 = 0x0;
    *(uint8_t*)0x600000002123 = 0x0;
    *(uint8_t*)0x600000002122 = 0x0;
    *(uint8_t*)0x600000002121 = 0x0;
    *(uint128_t*)0x600000002120 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000213f = 0x0;
    *(uint8_t*)0x60000000213e = 0x0;
    *(uint8_t*)0x60000000213d = 0x0;
    *(uint8_t*)0x60000000213c = 0x0;
    *(uint8_t*)0x60000000213b = 0x0;
    *(uint8_t*)0x60000000213a = 0x0;
    *(uint8_t*)0x600000002139 = 0x0;
    *(uint8_t*)0x600000002138 = 0x0;
    *(uint8_t*)0x600000002137 = 0x0;
    *(uint8_t*)0x600000002136 = 0x0;
    *(uint8_t*)0x600000002135 = 0x0;
    *(uint8_t*)0x600000002134 = 0x0;
    *(uint8_t*)0x600000002133 = 0x0;
    *(uint8_t*)0x600000002132 = 0x0;
    *(uint8_t*)0x600000002131 = 0x0;
    *(uint128_t*)0x600000002130 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x60000000214f = 0x0;
    *(uint8_t*)0x60000000214e = 0x0;
    *(uint8_t*)0x60000000214d = 0x0;
    *(uint8_t*)0x60000000214c = 0x0;
    *(uint8_t*)0x60000000214b = 0x0;
    *(uint8_t*)0x60000000214a = 0x0;
    *(uint8_t*)0x600000002149 = 0x0;
    *(uint8_t*)0x600000002148 = 0x0;
    *(uint8_t*)0x600000002147 = 0x0;
    *(uint8_t*)0x600000002146 = 0x0;
    *(uint8_t*)0x600000002145 = 0x0;
    *(uint8_t*)0x600000002144 = 0x0;
    *(uint8_t*)0x600000002143 = 0x0;
    *(uint8_t*)0x600000002142 = 0x0;
    *(uint8_t*)0x600000002141 = 0x0;
    *(uint128_t*)0x600000002140 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990c6d0;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x60000000215f = 0x0;
    *(uint8_t*)0x60000000215e = 0x0;
    *(uint8_t*)0x60000000215d = 0x0;
    *(uint8_t*)0x60000000215c = 0x0;
    *(uint8_t*)0x60000000215b = 0x0;
    *(uint8_t*)0x60000000215a = 0x0;
    *(uint8_t*)0x600000002159 = 0x0;
    *(uint8_t*)0x600000002158 = 0x0;
    *(uint8_t*)0x600000002157 = 0x0;
    *(uint8_t*)0x600000002156 = 0x0;
    *(uint8_t*)0x600000002155 = 0x0;
    *(uint8_t*)0x600000002154 = 0x0;
    *(uint8_t*)0x600000002153 = 0x0;
    *(uint8_t*)0x600000002152 = 0x0;
    *(uint8_t*)0x600000002151 = 0x0;
    *(uint128_t*)0x600000002150 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x60000000216f = 0x0;
    *(uint8_t*)0x60000000216e = 0x0;
    *(uint8_t*)0x60000000216d = 0x0;
    *(uint8_t*)0x60000000216c = 0x0;
    *(uint8_t*)0x60000000216b = 0x0;
    *(uint8_t*)0x60000000216a = 0x0;
    *(uint8_t*)0x600000002169 = 0x0;
    *(uint8_t*)0x600000002168 = 0x0;
    *(uint8_t*)0x600000002167 = 0x0;
    *(uint8_t*)0x600000002166 = 0x0;
    *(uint8_t*)0x600000002165 = 0x0;
    *(uint8_t*)0x600000002164 = 0x0;
    *(uint8_t*)0x600000002163 = 0x0;
    *(uint8_t*)0x600000002162 = 0x0;
    *(uint8_t*)0x600000002161 = 0x0;
    *(uint128_t*)0x600000002160 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x60000000217f = 0x0;
    *(uint8_t*)0x60000000217e = 0x0;
    *(uint8_t*)0x60000000217d = 0x0;
    *(uint8_t*)0x60000000217c = 0x0;
    *(uint8_t*)0x60000000217b = 0x0;
    *(uint8_t*)0x60000000217a = 0x0;
    *(uint8_t*)0x600000002179 = 0x0;
    *(uint8_t*)0x600000002178 = 0x0;
    *(uint8_t*)0x600000002177 = 0x0;
    *(uint8_t*)0x600000002176 = 0x0;
    *(uint8_t*)0x600000002175 = 0x0;
    *(uint8_t*)0x600000002174 = 0x0;
    *(uint8_t*)0x600000002173 = 0x0;
    *(uint8_t*)0x600000002172 = 0x0;
    *(uint8_t*)0x600000002171 = 0x0;
    *(uint128_t*)0x600000002170 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000218f = 0x0;
    *(uint8_t*)0x60000000218e = 0x0;
    *(uint8_t*)0x60000000218d = 0x0;
    *(uint8_t*)0x60000000218c = 0x0;
    *(uint8_t*)0x60000000218b = 0x0;
    *(uint8_t*)0x60000000218a = 0x0;
    *(uint8_t*)0x600000002189 = 0x0;
    *(uint8_t*)0x600000002188 = 0x0;
    *(uint8_t*)0x600000002187 = 0x0;
    *(uint8_t*)0x600000002186 = 0x0;
    *(uint8_t*)0x600000002185 = 0x0;
    *(uint8_t*)0x600000002184 = 0x0;
    *(uint8_t*)0x600000002183 = 0x0;
    *(uint8_t*)0x600000002182 = 0x0;
    *(uint8_t*)0x600000002181 = 0x0;
    *(uint128_t*)0x600000002180 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000219f = 0x0;
    *(uint8_t*)0x60000000219e = 0x0;
    *(uint8_t*)0x60000000219d = 0x0;
    *(uint8_t*)0x60000000219c = 0x0;
    *(uint8_t*)0x60000000219b = 0x0;
    *(uint8_t*)0x60000000219a = 0x0;
    *(uint8_t*)0x600000002199 = 0x0;
    *(uint8_t*)0x600000002198 = 0x0;
    *(uint8_t*)0x600000002197 = 0x0;
    *(uint8_t*)0x600000002196 = 0x0;
    *(uint8_t*)0x600000002195 = 0x0;
    *(uint8_t*)0x600000002194 = 0x0;
    *(uint8_t*)0x600000002193 = 0x0;
    *(uint8_t*)0x600000002192 = 0x0;
    *(uint8_t*)0x600000002191 = 0x0;
    *(uint128_t*)0x600000002190 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x6000000021af = 0x0;
    *(uint8_t*)0x6000000021ae = 0x0;
    *(uint8_t*)0x6000000021ad = 0x0;
    *(uint8_t*)0x6000000021ac = 0x0;
    *(uint8_t*)0x6000000021ab = 0x0;
    *(uint8_t*)0x6000000021aa = 0x0;
    *(uint8_t*)0x6000000021a9 = 0x0;
    *(uint8_t*)0x6000000021a8 = 0x0;
    *(uint8_t*)0x6000000021a7 = 0x0;
    *(uint8_t*)0x6000000021a6 = 0x0;
    *(uint8_t*)0x6000000021a5 = 0x0;
    *(uint8_t*)0x6000000021a4 = 0x0;
    *(uint8_t*)0x6000000021a3 = 0x0;
    *(uint8_t*)0x6000000021a2 = 0x0;
    *(uint8_t*)0x6000000021a1 = 0x0;
    *(uint128_t*)0x6000000021a0 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x6000000021bf = 0x0;
    *(uint8_t*)0x6000000021be = 0x0;
    *(uint8_t*)0x6000000021bd = 0x0;
    *(uint8_t*)0x6000000021bc = 0x0;
    *(uint8_t*)0x6000000021bb = 0x0;
    *(uint8_t*)0x6000000021ba = 0x0;
    *(uint8_t*)0x6000000021b9 = 0x0;
    *(uint8_t*)0x6000000021b8 = 0x0;
    *(uint8_t*)0x6000000021b7 = 0x0;
    *(uint8_t*)0x6000000021b6 = 0x0;
    *(uint8_t*)0x6000000021b5 = 0x0;
    *(uint8_t*)0x6000000021b4 = 0x0;
    *(uint8_t*)0x6000000021b3 = 0x0;
    *(uint8_t*)0x6000000021b2 = 0x0;
    *(uint8_t*)0x6000000021b1 = 0x0;
    *(uint128_t*)0x6000000021b0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x6000000021cf = 0x0;
    *(uint8_t*)0x6000000021ce = 0x0;
    *(uint8_t*)0x6000000021cd = 0x0;
    *(uint8_t*)0x6000000021cc = 0x0;
    *(uint8_t*)0x6000000021cb = 0x0;
    *(uint8_t*)0x6000000021ca = 0x0;
    *(uint8_t*)0x6000000021c9 = 0x0;
    *(uint8_t*)0x6000000021c8 = 0x0;
    *(uint8_t*)0x6000000021c7 = 0x0;
    *(uint8_t*)0x6000000021c6 = 0x0;
    *(uint8_t*)0x6000000021c5 = 0x0;
    *(uint8_t*)0x6000000021c4 = 0x0;
    *(uint8_t*)0x6000000021c3 = 0x0;
    *(uint8_t*)0x6000000021c2 = 0x0;
    *(uint8_t*)0x6000000021c1 = 0x0;
    *(uint128_t*)0x6000000021c0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990c650;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x6000000021df = 0x0;
    *(uint8_t*)0x6000000021de = 0x0;
    *(uint8_t*)0x6000000021dd = 0x0;
    *(uint8_t*)0x6000000021dc = 0x0;
    *(uint8_t*)0x6000000021db = 0x0;
    *(uint8_t*)0x6000000021da = 0x0;
    *(uint8_t*)0x6000000021d9 = 0x0;
    *(uint8_t*)0x6000000021d8 = 0x0;
    *(uint8_t*)0x6000000021d7 = 0x0;
    *(uint8_t*)0x6000000021d6 = 0x0;
    *(uint8_t*)0x6000000021d5 = 0x0;
    *(uint8_t*)0x6000000021d4 = 0x0;
    *(uint8_t*)0x6000000021d3 = 0x0;
    *(uint8_t*)0x6000000021d2 = 0x0;
    *(uint8_t*)0x6000000021d1 = 0x0;
    *(uint128_t*)0x6000000021d0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x6000000021ef = 0x0;
    *(uint8_t*)0x6000000021ee = 0x0;
    *(uint8_t*)0x6000000021ed = 0x0;
    *(uint8_t*)0x6000000021ec = 0x0;
    *(uint8_t*)0x6000000021eb = 0x0;
    *(uint8_t*)0x6000000021ea = 0x0;
    *(uint8_t*)0x6000000021e9 = 0x0;
    *(uint8_t*)0x6000000021e8 = 0x0;
    *(uint8_t*)0x6000000021e7 = 0x0;
    *(uint8_t*)0x6000000021e6 = 0x0;
    *(uint8_t*)0x6000000021e5 = 0x0;
    *(uint8_t*)0x6000000021e4 = 0x0;
    *(uint8_t*)0x6000000021e3 = 0x0;
    *(uint8_t*)0x6000000021e2 = 0x0;
    *(uint8_t*)0x6000000021e1 = 0x0;
    *(uint128_t*)0x6000000021e0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x6000000021ff = 0x0;
    *(uint8_t*)0x6000000021fe = 0x0;
    *(uint8_t*)0x6000000021fd = 0x0;
    *(uint8_t*)0x6000000021fc = 0x0;
    *(uint8_t*)0x6000000021fb = 0x0;
    *(uint8_t*)0x6000000021fa = 0x0;
    *(uint8_t*)0x6000000021f9 = 0x0;
    *(uint8_t*)0x6000000021f8 = 0x0;
    *(uint8_t*)0x6000000021f7 = 0x0;
    *(uint8_t*)0x6000000021f6 = 0x0;
    *(uint8_t*)0x6000000021f5 = 0x0;
    *(uint8_t*)0x6000000021f4 = 0x0;
    *(uint8_t*)0x6000000021f3 = 0x0;
    *(uint8_t*)0x6000000021f2 = 0x0;
    *(uint8_t*)0x6000000021f1 = 0x0;
    *(uint128_t*)0x6000000021f0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000220f = 0x0;
    *(uint8_t*)0x60000000220e = 0x0;
    *(uint8_t*)0x60000000220d = 0x0;
    *(uint8_t*)0x60000000220c = 0x0;
    *(uint8_t*)0x60000000220b = 0x0;
    *(uint8_t*)0x60000000220a = 0x0;
    *(uint8_t*)0x600000002209 = 0x0;
    *(uint8_t*)0x600000002208 = 0x0;
    *(uint8_t*)0x600000002207 = 0x0;
    *(uint8_t*)0x600000002206 = 0x0;
    *(uint8_t*)0x600000002205 = 0x0;
    *(uint8_t*)0x600000002204 = 0x0;
    *(uint8_t*)0x600000002203 = 0x0;
    *(uint8_t*)0x600000002202 = 0x0;
    *(uint8_t*)0x600000002201 = 0x0;
    *(uint128_t*)0x600000002200 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000221f = 0x0;
    *(uint8_t*)0x60000000221e = 0x0;
    *(uint8_t*)0x60000000221d = 0x0;
    *(uint8_t*)0x60000000221c = 0x0;
    *(uint8_t*)0x60000000221b = 0x0;
    *(uint8_t*)0x60000000221a = 0x0;
    *(uint8_t*)0x600000002219 = 0x0;
    *(uint8_t*)0x600000002218 = 0x0;
    *(uint8_t*)0x600000002217 = 0x0;
    *(uint8_t*)0x600000002216 = 0x0;
    *(uint8_t*)0x600000002215 = 0x0;
    *(uint8_t*)0x600000002214 = 0x0;
    *(uint8_t*)0x600000002213 = 0x0;
    *(uint8_t*)0x600000002212 = 0x0;
    *(uint8_t*)0x600000002211 = 0x0;
    *(uint128_t*)0x600000002210 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000222f = 0x0;
    *(uint8_t*)0x60000000222e = 0x0;
    *(uint8_t*)0x60000000222d = 0x0;
    *(uint8_t*)0x60000000222c = 0x0;
    *(uint8_t*)0x60000000222b = 0x0;
    *(uint8_t*)0x60000000222a = 0x0;
    *(uint8_t*)0x600000002229 = 0x0;
    *(uint8_t*)0x600000002228 = 0x0;
    *(uint8_t*)0x600000002227 = 0x0;
    *(uint8_t*)0x600000002226 = 0x0;
    *(uint8_t*)0x600000002225 = 0x0;
    *(uint8_t*)0x600000002224 = 0x0;
    *(uint8_t*)0x600000002223 = 0x0;
    *(uint8_t*)0x600000002222 = 0x0;
    *(uint8_t*)0x600000002221 = 0x0;
    *(uint128_t*)0x600000002220 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000223f = 0x0;
    *(uint8_t*)0x60000000223e = 0x0;
    *(uint8_t*)0x60000000223d = 0x0;
    *(uint8_t*)0x60000000223c = 0x0;
    *(uint8_t*)0x60000000223b = 0x0;
    *(uint8_t*)0x60000000223a = 0x0;
    *(uint8_t*)0x600000002239 = 0x0;
    *(uint8_t*)0x600000002238 = 0x0;
    *(uint8_t*)0x600000002237 = 0x0;
    *(uint8_t*)0x600000002236 = 0x0;
    *(uint8_t*)0x600000002235 = 0x0;
    *(uint8_t*)0x600000002234 = 0x0;
    *(uint8_t*)0x600000002233 = 0x0;
    *(uint8_t*)0x600000002232 = 0x0;
    *(uint8_t*)0x600000002231 = 0x0;
    *(uint128_t*)0x600000002230 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x60000000224f = 0x0;
    *(uint8_t*)0x60000000224e = 0x0;
    *(uint8_t*)0x60000000224d = 0x0;
    *(uint8_t*)0x60000000224c = 0x0;
    *(uint8_t*)0x60000000224b = 0x0;
    *(uint8_t*)0x60000000224a = 0x0;
    *(uint8_t*)0x600000002249 = 0x0;
    *(uint8_t*)0x600000002248 = 0x0;
    *(uint8_t*)0x600000002247 = 0x0;
    *(uint8_t*)0x600000002246 = 0x0;
    *(uint8_t*)0x600000002245 = 0x0;
    *(uint8_t*)0x600000002244 = 0x0;
    *(uint8_t*)0x600000002243 = 0x0;
    *(uint8_t*)0x600000002242 = 0x0;
    *(uint8_t*)0x600000002241 = 0x0;
    *(uint128_t*)0x600000002240 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990c5d0;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x60000000225f = 0x0;
    *(uint8_t*)0x60000000225e = 0x0;
    *(uint8_t*)0x60000000225d = 0x0;
    *(uint8_t*)0x60000000225c = 0x0;
    *(uint8_t*)0x60000000225b = 0x0;
    *(uint8_t*)0x60000000225a = 0x0;
    *(uint8_t*)0x600000002259 = 0x0;
    *(uint8_t*)0x600000002258 = 0x0;
    *(uint8_t*)0x600000002257 = 0x0;
    *(uint8_t*)0x600000002256 = 0x0;
    *(uint8_t*)0x600000002255 = 0x0;
    *(uint8_t*)0x600000002254 = 0x0;
    *(uint8_t*)0x600000002253 = 0x0;
    *(uint8_t*)0x600000002252 = 0x0;
    *(uint8_t*)0x600000002251 = 0x0;
    *(uint128_t*)0x600000002250 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x60000000226f = 0x0;
    *(uint8_t*)0x60000000226e = 0x0;
    *(uint8_t*)0x60000000226d = 0x0;
    *(uint8_t*)0x60000000226c = 0x0;
    *(uint8_t*)0x60000000226b = 0x0;
    *(uint8_t*)0x60000000226a = 0x0;
    *(uint8_t*)0x600000002269 = 0x0;
    *(uint8_t*)0x600000002268 = 0x0;
    *(uint8_t*)0x600000002267 = 0x0;
    *(uint8_t*)0x600000002266 = 0x0;
    *(uint8_t*)0x600000002265 = 0x0;
    *(uint8_t*)0x600000002264 = 0x0;
    *(uint8_t*)0x600000002263 = 0x0;
    *(uint8_t*)0x600000002262 = 0x0;
    *(uint8_t*)0x600000002261 = 0x0;
    *(uint128_t*)0x600000002260 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x60000000227f = 0x0;
    *(uint8_t*)0x60000000227e = 0x0;
    *(uint8_t*)0x60000000227d = 0x0;
    *(uint8_t*)0x60000000227c = 0x0;
    *(uint8_t*)0x60000000227b = 0x0;
    *(uint8_t*)0x60000000227a = 0x0;
    *(uint8_t*)0x600000002279 = 0x0;
    *(uint8_t*)0x600000002278 = 0x0;
    *(uint8_t*)0x600000002277 = 0x0;
    *(uint8_t*)0x600000002276 = 0x0;
    *(uint8_t*)0x600000002275 = 0x0;
    *(uint8_t*)0x600000002274 = 0x0;
    *(uint8_t*)0x600000002273 = 0x0;
    *(uint8_t*)0x600000002272 = 0x0;
    *(uint8_t*)0x600000002271 = 0x0;
    *(uint128_t*)0x600000002270 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000228f = 0x0;
    *(uint8_t*)0x60000000228e = 0x0;
    *(uint8_t*)0x60000000228d = 0x0;
    *(uint8_t*)0x60000000228c = 0x0;
    *(uint8_t*)0x60000000228b = 0x0;
    *(uint8_t*)0x60000000228a = 0x0;
    *(uint8_t*)0x600000002289 = 0x0;
    *(uint8_t*)0x600000002288 = 0x0;
    *(uint8_t*)0x600000002287 = 0x0;
    *(uint8_t*)0x600000002286 = 0x0;
    *(uint8_t*)0x600000002285 = 0x0;
    *(uint8_t*)0x600000002284 = 0x0;
    *(uint8_t*)0x600000002283 = 0x0;
    *(uint8_t*)0x600000002282 = 0x0;
    *(uint8_t*)0x600000002281 = 0x0;
    *(uint128_t*)0x600000002280 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000229f = 0x0;
    *(uint8_t*)0x60000000229e = 0x0;
    *(uint8_t*)0x60000000229d = 0x0;
    *(uint8_t*)0x60000000229c = 0x0;
    *(uint8_t*)0x60000000229b = 0x0;
    *(uint8_t*)0x60000000229a = 0x0;
    *(uint8_t*)0x600000002299 = 0x0;
    *(uint8_t*)0x600000002298 = 0x0;
    *(uint8_t*)0x600000002297 = 0x0;
    *(uint8_t*)0x600000002296 = 0x0;
    *(uint8_t*)0x600000002295 = 0x0;
    *(uint8_t*)0x600000002294 = 0x0;
    *(uint8_t*)0x600000002293 = 0x0;
    *(uint8_t*)0x600000002292 = 0x0;
    *(uint8_t*)0x600000002291 = 0x0;
    *(uint128_t*)0x600000002290 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x6000000022af = 0x0;
    *(uint8_t*)0x6000000022ae = 0x0;
    *(uint8_t*)0x6000000022ad = 0x0;
    *(uint8_t*)0x6000000022ac = 0x0;
    *(uint8_t*)0x6000000022ab = 0x0;
    *(uint8_t*)0x6000000022aa = 0x0;
    *(uint8_t*)0x6000000022a9 = 0x0;
    *(uint8_t*)0x6000000022a8 = 0x0;
    *(uint8_t*)0x6000000022a7 = 0x0;
    *(uint8_t*)0x6000000022a6 = 0x0;
    *(uint8_t*)0x6000000022a5 = 0x0;
    *(uint8_t*)0x6000000022a4 = 0x0;
    *(uint8_t*)0x6000000022a3 = 0x0;
    *(uint8_t*)0x6000000022a2 = 0x0;
    *(uint8_t*)0x6000000022a1 = 0x0;
    *(uint128_t*)0x6000000022a0 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x6000000022bf = 0x0;
    *(uint8_t*)0x6000000022be = 0x0;
    *(uint8_t*)0x6000000022bd = 0x0;
    *(uint8_t*)0x6000000022bc = 0x0;
    *(uint8_t*)0x6000000022bb = 0x0;
    *(uint8_t*)0x6000000022ba = 0x0;
    *(uint8_t*)0x6000000022b9 = 0x0;
    *(uint8_t*)0x6000000022b8 = 0x0;
    *(uint8_t*)0x6000000022b7 = 0x0;
    *(uint8_t*)0x6000000022b6 = 0x0;
    *(uint8_t*)0x6000000022b5 = 0x0;
    *(uint8_t*)0x6000000022b4 = 0x0;
    *(uint8_t*)0x6000000022b3 = 0x0;
    *(uint8_t*)0x6000000022b2 = 0x0;
    *(uint8_t*)0x6000000022b1 = 0x0;
    *(uint128_t*)0x6000000022b0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x6000000022cf = 0x0;
    *(uint8_t*)0x6000000022ce = 0x0;
    *(uint8_t*)0x6000000022cd = 0x0;
    *(uint8_t*)0x6000000022cc = 0x0;
    *(uint8_t*)0x6000000022cb = 0x0;
    *(uint8_t*)0x6000000022ca = 0x0;
    *(uint8_t*)0x6000000022c9 = 0x0;
    *(uint8_t*)0x6000000022c8 = 0x0;
    *(uint8_t*)0x6000000022c7 = 0x0;
    *(uint8_t*)0x6000000022c6 = 0x0;
    *(uint8_t*)0x6000000022c5 = 0x0;
    *(uint8_t*)0x6000000022c4 = 0x0;
    *(uint8_t*)0x6000000022c3 = 0x0;
    *(uint8_t*)0x6000000022c2 = 0x0;
    *(uint8_t*)0x6000000022c1 = 0x0;
    *(uint128_t*)0x6000000022c0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990c550;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x6000000022df = 0x0;
    *(uint8_t*)0x6000000022de = 0x0;
    *(uint8_t*)0x6000000022dd = 0x0;
    *(uint8_t*)0x6000000022dc = 0x0;
    *(uint8_t*)0x6000000022db = 0x0;
    *(uint8_t*)0x6000000022da = 0x0;
    *(uint8_t*)0x6000000022d9 = 0x0;
    *(uint8_t*)0x6000000022d8 = 0x0;
    *(uint8_t*)0x6000000022d7 = 0x0;
    *(uint8_t*)0x6000000022d6 = 0x0;
    *(uint8_t*)0x6000000022d5 = 0x0;
    *(uint8_t*)0x6000000022d4 = 0x0;
    *(uint8_t*)0x6000000022d3 = 0x0;
    *(uint8_t*)0x6000000022d2 = 0x0;
    *(uint8_t*)0x6000000022d1 = 0x0;
    *(uint128_t*)0x6000000022d0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x6000000022ef = 0x0;
    *(uint8_t*)0x6000000022ee = 0x0;
    *(uint8_t*)0x6000000022ed = 0x0;
    *(uint8_t*)0x6000000022ec = 0x0;
    *(uint8_t*)0x6000000022eb = 0x0;
    *(uint8_t*)0x6000000022ea = 0x0;
    *(uint8_t*)0x6000000022e9 = 0x0;
    *(uint8_t*)0x6000000022e8 = 0x0;
    *(uint8_t*)0x6000000022e7 = 0x0;
    *(uint8_t*)0x6000000022e6 = 0x0;
    *(uint8_t*)0x6000000022e5 = 0x0;
    *(uint8_t*)0x6000000022e4 = 0x0;
    *(uint8_t*)0x6000000022e3 = 0x0;
    *(uint8_t*)0x6000000022e2 = 0x0;
    *(uint8_t*)0x6000000022e1 = 0x0;
    *(uint128_t*)0x6000000022e0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x6000000022ff = 0x0;
    *(uint8_t*)0x6000000022fe = 0x0;
    *(uint8_t*)0x6000000022fd = 0x0;
    *(uint8_t*)0x6000000022fc = 0x0;
    *(uint8_t*)0x6000000022fb = 0x0;
    *(uint8_t*)0x6000000022fa = 0x0;
    *(uint8_t*)0x6000000022f9 = 0x0;
    *(uint8_t*)0x6000000022f8 = 0x0;
    *(uint8_t*)0x6000000022f7 = 0x0;
    *(uint8_t*)0x6000000022f6 = 0x0;
    *(uint8_t*)0x6000000022f5 = 0x0;
    *(uint8_t*)0x6000000022f4 = 0x0;
    *(uint8_t*)0x6000000022f3 = 0x0;
    *(uint8_t*)0x6000000022f2 = 0x0;
    *(uint8_t*)0x6000000022f1 = 0x0;
    *(uint128_t*)0x6000000022f0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000230f = 0x0;
    *(uint8_t*)0x60000000230e = 0x0;
    *(uint8_t*)0x60000000230d = 0x0;
    *(uint8_t*)0x60000000230c = 0x0;
    *(uint8_t*)0x60000000230b = 0x0;
    *(uint8_t*)0x60000000230a = 0x0;
    *(uint8_t*)0x600000002309 = 0x0;
    *(uint8_t*)0x600000002308 = 0x0;
    *(uint8_t*)0x600000002307 = 0x0;
    *(uint8_t*)0x600000002306 = 0x0;
    *(uint8_t*)0x600000002305 = 0x0;
    *(uint8_t*)0x600000002304 = 0x0;
    *(uint8_t*)0x600000002303 = 0x0;
    *(uint8_t*)0x600000002302 = 0x0;
    *(uint8_t*)0x600000002301 = 0x0;
    *(uint128_t*)0x600000002300 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000231f = 0x0;
    *(uint8_t*)0x60000000231e = 0x0;
    *(uint8_t*)0x60000000231d = 0x0;
    *(uint8_t*)0x60000000231c = 0x0;
    *(uint8_t*)0x60000000231b = 0x0;
    *(uint8_t*)0x60000000231a = 0x0;
    *(uint8_t*)0x600000002319 = 0x0;
    *(uint8_t*)0x600000002318 = 0x0;
    *(uint8_t*)0x600000002317 = 0x0;
    *(uint8_t*)0x600000002316 = 0x0;
    *(uint8_t*)0x600000002315 = 0x0;
    *(uint8_t*)0x600000002314 = 0x0;
    *(uint8_t*)0x600000002313 = 0x0;
    *(uint8_t*)0x600000002312 = 0x0;
    *(uint8_t*)0x600000002311 = 0x0;
    *(uint128_t*)0x600000002310 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000232f = 0x0;
    *(uint8_t*)0x60000000232e = 0x0;
    *(uint8_t*)0x60000000232d = 0x0;
    *(uint8_t*)0x60000000232c = 0x0;
    *(uint8_t*)0x60000000232b = 0x0;
    *(uint8_t*)0x60000000232a = 0x0;
    *(uint8_t*)0x600000002329 = 0x0;
    *(uint8_t*)0x600000002328 = 0x0;
    *(uint8_t*)0x600000002327 = 0x0;
    *(uint8_t*)0x600000002326 = 0x0;
    *(uint8_t*)0x600000002325 = 0x0;
    *(uint8_t*)0x600000002324 = 0x0;
    *(uint8_t*)0x600000002323 = 0x0;
    *(uint8_t*)0x600000002322 = 0x0;
    *(uint8_t*)0x600000002321 = 0x0;
    *(uint128_t*)0x600000002320 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000233f = 0x0;
    *(uint8_t*)0x60000000233e = 0x0;
    *(uint8_t*)0x60000000233d = 0x0;
    *(uint8_t*)0x60000000233c = 0x0;
    *(uint8_t*)0x60000000233b = 0x0;
    *(uint8_t*)0x60000000233a = 0x0;
    *(uint8_t*)0x600000002339 = 0x0;
    *(uint8_t*)0x600000002338 = 0x0;
    *(uint8_t*)0x600000002337 = 0x0;
    *(uint8_t*)0x600000002336 = 0x0;
    *(uint8_t*)0x600000002335 = 0x0;
    *(uint8_t*)0x600000002334 = 0x0;
    *(uint8_t*)0x600000002333 = 0x0;
    *(uint8_t*)0x600000002332 = 0x0;
    *(uint8_t*)0x600000002331 = 0x0;
    *(uint128_t*)0x600000002330 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x60000000234f = 0x0;
    *(uint8_t*)0x60000000234e = 0x0;
    *(uint8_t*)0x60000000234d = 0x0;
    *(uint8_t*)0x60000000234c = 0x0;
    *(uint8_t*)0x60000000234b = 0x0;
    *(uint8_t*)0x60000000234a = 0x0;
    *(uint8_t*)0x600000002349 = 0x0;
    *(uint8_t*)0x600000002348 = 0x0;
    *(uint8_t*)0x600000002347 = 0x0;
    *(uint8_t*)0x600000002346 = 0x0;
    *(uint8_t*)0x600000002345 = 0x0;
    *(uint8_t*)0x600000002344 = 0x0;
    *(uint8_t*)0x600000002343 = 0x0;
    *(uint8_t*)0x600000002342 = 0x0;
    *(uint8_t*)0x600000002341 = 0x0;
    *(uint128_t*)0x600000002340 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990c4d0;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x60000000235f = 0x0;
    *(uint8_t*)0x60000000235e = 0x0;
    *(uint8_t*)0x60000000235d = 0x0;
    *(uint8_t*)0x60000000235c = 0x0;
    *(uint8_t*)0x60000000235b = 0x0;
    *(uint8_t*)0x60000000235a = 0x0;
    *(uint8_t*)0x600000002359 = 0x0;
    *(uint8_t*)0x600000002358 = 0x0;
    *(uint8_t*)0x600000002357 = 0x0;
    *(uint8_t*)0x600000002356 = 0x0;
    *(uint8_t*)0x600000002355 = 0x0;
    *(uint8_t*)0x600000002354 = 0x0;
    *(uint8_t*)0x600000002353 = 0x0;
    *(uint8_t*)0x600000002352 = 0x0;
    *(uint8_t*)0x600000002351 = 0x0;
    *(uint128_t*)0x600000002350 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x60000000236f = 0x0;
    *(uint8_t*)0x60000000236e = 0x0;
    *(uint8_t*)0x60000000236d = 0x0;
    *(uint8_t*)0x60000000236c = 0x0;
    *(uint8_t*)0x60000000236b = 0x0;
    *(uint8_t*)0x60000000236a = 0x0;
    *(uint8_t*)0x600000002369 = 0x0;
    *(uint8_t*)0x600000002368 = 0x0;
    *(uint8_t*)0x600000002367 = 0x0;
    *(uint8_t*)0x600000002366 = 0x0;
    *(uint8_t*)0x600000002365 = 0x0;
    *(uint8_t*)0x600000002364 = 0x0;
    *(uint8_t*)0x600000002363 = 0x0;
    *(uint8_t*)0x600000002362 = 0x0;
    *(uint8_t*)0x600000002361 = 0x0;
    *(uint128_t*)0x600000002360 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x60000000237f = 0x0;
    *(uint8_t*)0x60000000237e = 0x0;
    *(uint8_t*)0x60000000237d = 0x0;
    *(uint8_t*)0x60000000237c = 0x0;
    *(uint8_t*)0x60000000237b = 0x0;
    *(uint8_t*)0x60000000237a = 0x0;
    *(uint8_t*)0x600000002379 = 0x0;
    *(uint8_t*)0x600000002378 = 0x0;
    *(uint8_t*)0x600000002377 = 0x0;
    *(uint8_t*)0x600000002376 = 0x0;
    *(uint8_t*)0x600000002375 = 0x0;
    *(uint8_t*)0x600000002374 = 0x0;
    *(uint8_t*)0x600000002373 = 0x0;
    *(uint8_t*)0x600000002372 = 0x0;
    *(uint8_t*)0x600000002371 = 0x0;
    *(uint128_t*)0x600000002370 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000238f = 0x0;
    *(uint8_t*)0x60000000238e = 0x0;
    *(uint8_t*)0x60000000238d = 0x0;
    *(uint8_t*)0x60000000238c = 0x0;
    *(uint8_t*)0x60000000238b = 0x0;
    *(uint8_t*)0x60000000238a = 0x0;
    *(uint8_t*)0x600000002389 = 0x0;
    *(uint8_t*)0x600000002388 = 0x0;
    *(uint8_t*)0x600000002387 = 0x0;
    *(uint8_t*)0x600000002386 = 0x0;
    *(uint8_t*)0x600000002385 = 0x0;
    *(uint8_t*)0x600000002384 = 0x0;
    *(uint8_t*)0x600000002383 = 0x0;
    *(uint8_t*)0x600000002382 = 0x0;
    *(uint8_t*)0x600000002381 = 0x0;
    *(uint128_t*)0x600000002380 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000239f = 0x0;
    *(uint8_t*)0x60000000239e = 0x0;
    *(uint8_t*)0x60000000239d = 0x0;
    *(uint8_t*)0x60000000239c = 0x0;
    *(uint8_t*)0x60000000239b = 0x0;
    *(uint8_t*)0x60000000239a = 0x0;
    *(uint8_t*)0x600000002399 = 0x0;
    *(uint8_t*)0x600000002398 = 0x0;
    *(uint8_t*)0x600000002397 = 0x0;
    *(uint8_t*)0x600000002396 = 0x0;
    *(uint8_t*)0x600000002395 = 0x0;
    *(uint8_t*)0x600000002394 = 0x0;
    *(uint8_t*)0x600000002393 = 0x0;
    *(uint8_t*)0x600000002392 = 0x0;
    *(uint8_t*)0x600000002391 = 0x0;
    *(uint128_t*)0x600000002390 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x6000000023af = 0x0;
    *(uint8_t*)0x6000000023ae = 0x0;
    *(uint8_t*)0x6000000023ad = 0x0;
    *(uint8_t*)0x6000000023ac = 0x0;
    *(uint8_t*)0x6000000023ab = 0x0;
    *(uint8_t*)0x6000000023aa = 0x0;
    *(uint8_t*)0x6000000023a9 = 0x0;
    *(uint8_t*)0x6000000023a8 = 0x0;
    *(uint8_t*)0x6000000023a7 = 0x0;
    *(uint8_t*)0x6000000023a6 = 0x0;
    *(uint8_t*)0x6000000023a5 = 0x0;
    *(uint8_t*)0x6000000023a4 = 0x0;
    *(uint8_t*)0x6000000023a3 = 0x0;
    *(uint8_t*)0x6000000023a2 = 0x0;
    *(uint8_t*)0x6000000023a1 = 0x0;
    *(uint128_t*)0x6000000023a0 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x6000000023bf = 0x0;
    *(uint8_t*)0x6000000023be = 0x0;
    *(uint8_t*)0x6000000023bd = 0x0;
    *(uint8_t*)0x6000000023bc = 0x0;
    *(uint8_t*)0x6000000023bb = 0x0;
    *(uint8_t*)0x6000000023ba = 0x0;
    *(uint8_t*)0x6000000023b9 = 0x0;
    *(uint8_t*)0x6000000023b8 = 0x0;
    *(uint8_t*)0x6000000023b7 = 0x0;
    *(uint8_t*)0x6000000023b6 = 0x0;
    *(uint8_t*)0x6000000023b5 = 0x0;
    *(uint8_t*)0x6000000023b4 = 0x0;
    *(uint8_t*)0x6000000023b3 = 0x0;
    *(uint8_t*)0x6000000023b2 = 0x0;
    *(uint8_t*)0x6000000023b1 = 0x0;
    *(uint128_t*)0x6000000023b0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x6000000023cf = 0x0;
    *(uint8_t*)0x6000000023ce = 0x0;
    *(uint8_t*)0x6000000023cd = 0x0;
    *(uint8_t*)0x6000000023cc = 0x0;
    *(uint8_t*)0x6000000023cb = 0x0;
    *(uint8_t*)0x6000000023ca = 0x0;
    *(uint8_t*)0x6000000023c9 = 0x0;
    *(uint8_t*)0x6000000023c8 = 0x0;
    *(uint8_t*)0x6000000023c7 = 0x0;
    *(uint8_t*)0x6000000023c6 = 0x0;
    *(uint8_t*)0x6000000023c5 = 0x0;
    *(uint8_t*)0x6000000023c4 = 0x0;
    *(uint8_t*)0x6000000023c3 = 0x0;
    *(uint8_t*)0x6000000023c2 = 0x0;
    *(uint8_t*)0x6000000023c1 = 0x0;
    *(uint128_t*)0x6000000023c0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990c450;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x6000000023df = 0x0;
    *(uint8_t*)0x6000000023de = 0x0;
    *(uint8_t*)0x6000000023dd = 0x0;
    *(uint8_t*)0x6000000023dc = 0x0;
    *(uint8_t*)0x6000000023db = 0x0;
    *(uint8_t*)0x6000000023da = 0x0;
    *(uint8_t*)0x6000000023d9 = 0x0;
    *(uint8_t*)0x6000000023d8 = 0x0;
    *(uint8_t*)0x6000000023d7 = 0x0;
    *(uint8_t*)0x6000000023d6 = 0x0;
    *(uint8_t*)0x6000000023d5 = 0x0;
    *(uint8_t*)0x6000000023d4 = 0x0;
    *(uint8_t*)0x6000000023d3 = 0x0;
    *(uint8_t*)0x6000000023d2 = 0x0;
    *(uint8_t*)0x6000000023d1 = 0x0;
    *(uint128_t*)0x6000000023d0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x6000000023ef = 0x0;
    *(uint8_t*)0x6000000023ee = 0x0;
    *(uint8_t*)0x6000000023ed = 0x0;
    *(uint8_t*)0x6000000023ec = 0x0;
    *(uint8_t*)0x6000000023eb = 0x0;
    *(uint8_t*)0x6000000023ea = 0x0;
    *(uint8_t*)0x6000000023e9 = 0x0;
    *(uint8_t*)0x6000000023e8 = 0x0;
    *(uint8_t*)0x6000000023e7 = 0x0;
    *(uint8_t*)0x6000000023e6 = 0x0;
    *(uint8_t*)0x6000000023e5 = 0x0;
    *(uint8_t*)0x6000000023e4 = 0x0;
    *(uint8_t*)0x6000000023e3 = 0x0;
    *(uint8_t*)0x6000000023e2 = 0x0;
    *(uint8_t*)0x6000000023e1 = 0x0;
    *(uint128_t*)0x6000000023e0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x6000000023ff = 0x0;
    *(uint8_t*)0x6000000023fe = 0x0;
    *(uint8_t*)0x6000000023fd = 0x0;
    *(uint8_t*)0x6000000023fc = 0x0;
    *(uint8_t*)0x6000000023fb = 0x0;
    *(uint8_t*)0x6000000023fa = 0x0;
    *(uint8_t*)0x6000000023f9 = 0x0;
    *(uint8_t*)0x6000000023f8 = 0x0;
    *(uint8_t*)0x6000000023f7 = 0x0;
    *(uint8_t*)0x6000000023f6 = 0x0;
    *(uint8_t*)0x6000000023f5 = 0x0;
    *(uint8_t*)0x6000000023f4 = 0x0;
    *(uint8_t*)0x6000000023f3 = 0x0;
    *(uint8_t*)0x6000000023f2 = 0x0;
    *(uint8_t*)0x6000000023f1 = 0x0;
    *(uint128_t*)0x6000000023f0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000240f = 0x0;
    *(uint8_t*)0x60000000240e = 0x0;
    *(uint8_t*)0x60000000240d = 0x0;
    *(uint8_t*)0x60000000240c = 0x0;
    *(uint8_t*)0x60000000240b = 0x0;
    *(uint8_t*)0x60000000240a = 0x0;
    *(uint8_t*)0x600000002409 = 0x0;
    *(uint8_t*)0x600000002408 = 0x0;
    *(uint8_t*)0x600000002407 = 0x0;
    *(uint8_t*)0x600000002406 = 0x0;
    *(uint8_t*)0x600000002405 = 0x0;
    *(uint8_t*)0x600000002404 = 0x0;
    *(uint8_t*)0x600000002403 = 0x0;
    *(uint8_t*)0x600000002402 = 0x0;
    *(uint8_t*)0x600000002401 = 0x0;
    *(uint128_t*)0x600000002400 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000241f = 0x0;
    *(uint8_t*)0x60000000241e = 0x0;
    *(uint8_t*)0x60000000241d = 0x0;
    *(uint8_t*)0x60000000241c = 0x0;
    *(uint8_t*)0x60000000241b = 0x0;
    *(uint8_t*)0x60000000241a = 0x0;
    *(uint8_t*)0x600000002419 = 0x0;
    *(uint8_t*)0x600000002418 = 0x0;
    *(uint8_t*)0x600000002417 = 0x0;
    *(uint8_t*)0x600000002416 = 0x0;
    *(uint8_t*)0x600000002415 = 0x0;
    *(uint8_t*)0x600000002414 = 0x0;
    *(uint8_t*)0x600000002413 = 0x0;
    *(uint8_t*)0x600000002412 = 0x0;
    *(uint8_t*)0x600000002411 = 0x0;
    *(uint128_t*)0x600000002410 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000242f = 0x0;
    *(uint8_t*)0x60000000242e = 0x0;
    *(uint8_t*)0x60000000242d = 0x0;
    *(uint8_t*)0x60000000242c = 0x0;
    *(uint8_t*)0x60000000242b = 0x0;
    *(uint8_t*)0x60000000242a = 0x0;
    *(uint8_t*)0x600000002429 = 0x0;
    *(uint8_t*)0x600000002428 = 0x0;
    *(uint8_t*)0x600000002427 = 0x0;
    *(uint8_t*)0x600000002426 = 0x0;
    *(uint8_t*)0x600000002425 = 0x0;
    *(uint8_t*)0x600000002424 = 0x0;
    *(uint8_t*)0x600000002423 = 0x0;
    *(uint8_t*)0x600000002422 = 0x0;
    *(uint8_t*)0x600000002421 = 0x0;
    *(uint128_t*)0x600000002420 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000243f = 0x0;
    *(uint8_t*)0x60000000243e = 0x0;
    *(uint8_t*)0x60000000243d = 0x0;
    *(uint8_t*)0x60000000243c = 0x0;
    *(uint8_t*)0x60000000243b = 0x0;
    *(uint8_t*)0x60000000243a = 0x0;
    *(uint8_t*)0x600000002439 = 0x0;
    *(uint8_t*)0x600000002438 = 0x0;
    *(uint8_t*)0x600000002437 = 0x0;
    *(uint8_t*)0x600000002436 = 0x0;
    *(uint8_t*)0x600000002435 = 0x0;
    *(uint8_t*)0x600000002434 = 0x0;
    *(uint8_t*)0x600000002433 = 0x0;
    *(uint8_t*)0x600000002432 = 0x0;
    *(uint8_t*)0x600000002431 = 0x0;
    *(uint128_t*)0x600000002430 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x60000000244f = 0x0;
    *(uint8_t*)0x60000000244e = 0x0;
    *(uint8_t*)0x60000000244d = 0x0;
    *(uint8_t*)0x60000000244c = 0x0;
    *(uint8_t*)0x60000000244b = 0x0;
    *(uint8_t*)0x60000000244a = 0x0;
    *(uint8_t*)0x600000002449 = 0x0;
    *(uint8_t*)0x600000002448 = 0x0;
    *(uint8_t*)0x600000002447 = 0x0;
    *(uint8_t*)0x600000002446 = 0x0;
    *(uint8_t*)0x600000002445 = 0x0;
    *(uint8_t*)0x600000002444 = 0x0;
    *(uint8_t*)0x600000002443 = 0x0;
    *(uint8_t*)0x600000002442 = 0x0;
    *(uint8_t*)0x600000002441 = 0x0;
    *(uint128_t*)0x600000002440 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990c3d0;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x60000000245f = 0x0;
    *(uint8_t*)0x60000000245e = 0x0;
    *(uint8_t*)0x60000000245d = 0x0;
    *(uint8_t*)0x60000000245c = 0x0;
    *(uint8_t*)0x60000000245b = 0x0;
    *(uint8_t*)0x60000000245a = 0x0;
    *(uint8_t*)0x600000002459 = 0x0;
    *(uint8_t*)0x600000002458 = 0x0;
    *(uint8_t*)0x600000002457 = 0x0;
    *(uint8_t*)0x600000002456 = 0x0;
    *(uint8_t*)0x600000002455 = 0x0;
    *(uint8_t*)0x600000002454 = 0x0;
    *(uint8_t*)0x600000002453 = 0x0;
    *(uint8_t*)0x600000002452 = 0x0;
    *(uint8_t*)0x600000002451 = 0x0;
    *(uint128_t*)0x600000002450 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x60000000246f = 0x0;
    *(uint8_t*)0x60000000246e = 0x0;
    *(uint8_t*)0x60000000246d = 0x0;
    *(uint8_t*)0x60000000246c = 0x0;
    *(uint8_t*)0x60000000246b = 0x0;
    *(uint8_t*)0x60000000246a = 0x0;
    *(uint8_t*)0x600000002469 = 0x0;
    *(uint8_t*)0x600000002468 = 0x0;
    *(uint8_t*)0x600000002467 = 0x0;
    *(uint8_t*)0x600000002466 = 0x0;
    *(uint8_t*)0x600000002465 = 0x0;
    *(uint8_t*)0x600000002464 = 0x0;
    *(uint8_t*)0x600000002463 = 0x0;
    *(uint8_t*)0x600000002462 = 0x0;
    *(uint8_t*)0x600000002461 = 0x0;
    *(uint128_t*)0x600000002460 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x60000000247f = 0x0;
    *(uint8_t*)0x60000000247e = 0x0;
    *(uint8_t*)0x60000000247d = 0x0;
    *(uint8_t*)0x60000000247c = 0x0;
    *(uint8_t*)0x60000000247b = 0x0;
    *(uint8_t*)0x60000000247a = 0x0;
    *(uint8_t*)0x600000002479 = 0x0;
    *(uint8_t*)0x600000002478 = 0x0;
    *(uint8_t*)0x600000002477 = 0x0;
    *(uint8_t*)0x600000002476 = 0x0;
    *(uint8_t*)0x600000002475 = 0x0;
    *(uint8_t*)0x600000002474 = 0x0;
    *(uint8_t*)0x600000002473 = 0x0;
    *(uint8_t*)0x600000002472 = 0x0;
    *(uint8_t*)0x600000002471 = 0x0;
    *(uint128_t*)0x600000002470 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000248f = 0x0;
    *(uint8_t*)0x60000000248e = 0x0;
    *(uint8_t*)0x60000000248d = 0x0;
    *(uint8_t*)0x60000000248c = 0x0;
    *(uint8_t*)0x60000000248b = 0x0;
    *(uint8_t*)0x60000000248a = 0x0;
    *(uint8_t*)0x600000002489 = 0x0;
    *(uint8_t*)0x600000002488 = 0x0;
    *(uint8_t*)0x600000002487 = 0x0;
    *(uint8_t*)0x600000002486 = 0x0;
    *(uint8_t*)0x600000002485 = 0x0;
    *(uint8_t*)0x600000002484 = 0x0;
    *(uint8_t*)0x600000002483 = 0x0;
    *(uint8_t*)0x600000002482 = 0x0;
    *(uint8_t*)0x600000002481 = 0x0;
    *(uint128_t*)0x600000002480 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000249f = 0x0;
    *(uint8_t*)0x60000000249e = 0x0;
    *(uint8_t*)0x60000000249d = 0x0;
    *(uint8_t*)0x60000000249c = 0x0;
    *(uint8_t*)0x60000000249b = 0x0;
    *(uint8_t*)0x60000000249a = 0x0;
    *(uint8_t*)0x600000002499 = 0x0;
    *(uint8_t*)0x600000002498 = 0x0;
    *(uint8_t*)0x600000002497 = 0x0;
    *(uint8_t*)0x600000002496 = 0x0;
    *(uint8_t*)0x600000002495 = 0x0;
    *(uint8_t*)0x600000002494 = 0x0;
    *(uint8_t*)0x600000002493 = 0x0;
    *(uint8_t*)0x600000002492 = 0x0;
    *(uint8_t*)0x600000002491 = 0x0;
    *(uint128_t*)0x600000002490 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x6000000024af = 0x0;
    *(uint8_t*)0x6000000024ae = 0x0;
    *(uint8_t*)0x6000000024ad = 0x0;
    *(uint8_t*)0x6000000024ac = 0x0;
    *(uint8_t*)0x6000000024ab = 0x0;
    *(uint8_t*)0x6000000024aa = 0x0;
    *(uint8_t*)0x6000000024a9 = 0x0;
    *(uint8_t*)0x6000000024a8 = 0x0;
    *(uint8_t*)0x6000000024a7 = 0x0;
    *(uint8_t*)0x6000000024a6 = 0x0;
    *(uint8_t*)0x6000000024a5 = 0x0;
    *(uint8_t*)0x6000000024a4 = 0x0;
    *(uint8_t*)0x6000000024a3 = 0x0;
    *(uint8_t*)0x6000000024a2 = 0x0;
    *(uint8_t*)0x6000000024a1 = 0x0;
    *(uint128_t*)0x6000000024a0 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x6000000024bf = 0x0;
    *(uint8_t*)0x6000000024be = 0x0;
    *(uint8_t*)0x6000000024bd = 0x0;
    *(uint8_t*)0x6000000024bc = 0x0;
    *(uint8_t*)0x6000000024bb = 0x0;
    *(uint8_t*)0x6000000024ba = 0x0;
    *(uint8_t*)0x6000000024b9 = 0x0;
    *(uint8_t*)0x6000000024b8 = 0x0;
    *(uint8_t*)0x6000000024b7 = 0x0;
    *(uint8_t*)0x6000000024b6 = 0x0;
    *(uint8_t*)0x6000000024b5 = 0x0;
    *(uint8_t*)0x6000000024b4 = 0x0;
    *(uint8_t*)0x6000000024b3 = 0x0;
    *(uint8_t*)0x6000000024b2 = 0x0;
    *(uint8_t*)0x6000000024b1 = 0x0;
    *(uint128_t*)0x6000000024b0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x6000000024cf = 0x0;
    *(uint8_t*)0x6000000024ce = 0x0;
    *(uint8_t*)0x6000000024cd = 0x0;
    *(uint8_t*)0x6000000024cc = 0x0;
    *(uint8_t*)0x6000000024cb = 0x0;
    *(uint8_t*)0x6000000024ca = 0x0;
    *(uint8_t*)0x6000000024c9 = 0x0;
    *(uint8_t*)0x6000000024c8 = 0x0;
    *(uint8_t*)0x6000000024c7 = 0x0;
    *(uint8_t*)0x6000000024c6 = 0x0;
    *(uint8_t*)0x6000000024c5 = 0x0;
    *(uint8_t*)0x6000000024c4 = 0x0;
    *(uint8_t*)0x6000000024c3 = 0x0;
    *(uint8_t*)0x6000000024c2 = 0x0;
    *(uint8_t*)0x6000000024c1 = 0x0;
    *(uint128_t*)0x6000000024c0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990c350;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x6000000024df = 0x0;
    *(uint8_t*)0x6000000024de = 0x0;
    *(uint8_t*)0x6000000024dd = 0x0;
    *(uint8_t*)0x6000000024dc = 0x0;
    *(uint8_t*)0x6000000024db = 0x0;
    *(uint8_t*)0x6000000024da = 0x0;
    *(uint8_t*)0x6000000024d9 = 0x0;
    *(uint8_t*)0x6000000024d8 = 0x0;
    *(uint8_t*)0x6000000024d7 = 0x0;
    *(uint8_t*)0x6000000024d6 = 0x0;
    *(uint8_t*)0x6000000024d5 = 0x0;
    *(uint8_t*)0x6000000024d4 = 0x0;
    *(uint8_t*)0x6000000024d3 = 0x0;
    *(uint8_t*)0x6000000024d2 = 0x0;
    *(uint8_t*)0x6000000024d1 = 0x0;
    *(uint128_t*)0x6000000024d0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x6000000024ef = 0x0;
    *(uint8_t*)0x6000000024ee = 0x0;
    *(uint8_t*)0x6000000024ed = 0x0;
    *(uint8_t*)0x6000000024ec = 0x0;
    *(uint8_t*)0x6000000024eb = 0x0;
    *(uint8_t*)0x6000000024ea = 0x0;
    *(uint8_t*)0x6000000024e9 = 0x0;
    *(uint8_t*)0x6000000024e8 = 0x0;
    *(uint8_t*)0x6000000024e7 = 0x0;
    *(uint8_t*)0x6000000024e6 = 0x0;
    *(uint8_t*)0x6000000024e5 = 0x0;
    *(uint8_t*)0x6000000024e4 = 0x0;
    *(uint8_t*)0x6000000024e3 = 0x0;
    *(uint8_t*)0x6000000024e2 = 0x0;
    *(uint8_t*)0x6000000024e1 = 0x0;
    *(uint128_t*)0x6000000024e0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x6000000024ff = 0x0;
    *(uint8_t*)0x6000000024fe = 0x0;
    *(uint8_t*)0x6000000024fd = 0x0;
    *(uint8_t*)0x6000000024fc = 0x0;
    *(uint8_t*)0x6000000024fb = 0x0;
    *(uint8_t*)0x6000000024fa = 0x0;
    *(uint8_t*)0x6000000024f9 = 0x0;
    *(uint8_t*)0x6000000024f8 = 0x0;
    *(uint8_t*)0x6000000024f7 = 0x0;
    *(uint8_t*)0x6000000024f6 = 0x0;
    *(uint8_t*)0x6000000024f5 = 0x0;
    *(uint8_t*)0x6000000024f4 = 0x0;
    *(uint8_t*)0x6000000024f3 = 0x0;
    *(uint8_t*)0x6000000024f2 = 0x0;
    *(uint8_t*)0x6000000024f1 = 0x0;
    *(uint128_t*)0x6000000024f0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000250f = 0x0;
    *(uint8_t*)0x60000000250e = 0x0;
    *(uint8_t*)0x60000000250d = 0x0;
    *(uint8_t*)0x60000000250c = 0x0;
    *(uint8_t*)0x60000000250b = 0x0;
    *(uint8_t*)0x60000000250a = 0x0;
    *(uint8_t*)0x600000002509 = 0x0;
    *(uint8_t*)0x600000002508 = 0x0;
    *(uint8_t*)0x600000002507 = 0x0;
    *(uint8_t*)0x600000002506 = 0x0;
    *(uint8_t*)0x600000002505 = 0x0;
    *(uint8_t*)0x600000002504 = 0x0;
    *(uint8_t*)0x600000002503 = 0x0;
    *(uint8_t*)0x600000002502 = 0x0;
    *(uint8_t*)0x600000002501 = 0x0;
    *(uint128_t*)0x600000002500 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000251f = 0x0;
    *(uint8_t*)0x60000000251e = 0x0;
    *(uint8_t*)0x60000000251d = 0x0;
    *(uint8_t*)0x60000000251c = 0x0;
    *(uint8_t*)0x60000000251b = 0x0;
    *(uint8_t*)0x60000000251a = 0x0;
    *(uint8_t*)0x600000002519 = 0x0;
    *(uint8_t*)0x600000002518 = 0x0;
    *(uint8_t*)0x600000002517 = 0x0;
    *(uint8_t*)0x600000002516 = 0x0;
    *(uint8_t*)0x600000002515 = 0x0;
    *(uint8_t*)0x600000002514 = 0x0;
    *(uint8_t*)0x600000002513 = 0x0;
    *(uint8_t*)0x600000002512 = 0x0;
    *(uint8_t*)0x600000002511 = 0x0;
    *(uint128_t*)0x600000002510 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000252f = 0x0;
    *(uint8_t*)0x60000000252e = 0x0;
    *(uint8_t*)0x60000000252d = 0x0;
    *(uint8_t*)0x60000000252c = 0x0;
    *(uint8_t*)0x60000000252b = 0x0;
    *(uint8_t*)0x60000000252a = 0x0;
    *(uint8_t*)0x600000002529 = 0x0;
    *(uint8_t*)0x600000002528 = 0x0;
    *(uint8_t*)0x600000002527 = 0x0;
    *(uint8_t*)0x600000002526 = 0x0;
    *(uint8_t*)0x600000002525 = 0x0;
    *(uint8_t*)0x600000002524 = 0x0;
    *(uint8_t*)0x600000002523 = 0x0;
    *(uint8_t*)0x600000002522 = 0x0;
    *(uint8_t*)0x600000002521 = 0x0;
    *(uint128_t*)0x600000002520 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000253f = 0x0;
    *(uint8_t*)0x60000000253e = 0x0;
    *(uint8_t*)0x60000000253d = 0x0;
    *(uint8_t*)0x60000000253c = 0x0;
    *(uint8_t*)0x60000000253b = 0x0;
    *(uint8_t*)0x60000000253a = 0x0;
    *(uint8_t*)0x600000002539 = 0x0;
    *(uint8_t*)0x600000002538 = 0x0;
    *(uint8_t*)0x600000002537 = 0x0;
    *(uint8_t*)0x600000002536 = 0x0;
    *(uint8_t*)0x600000002535 = 0x0;
    *(uint8_t*)0x600000002534 = 0x0;
    *(uint8_t*)0x600000002533 = 0x0;
    *(uint8_t*)0x600000002532 = 0x0;
    *(uint8_t*)0x600000002531 = 0x0;
    *(uint128_t*)0x600000002530 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x60000000254f = 0x0;
    *(uint8_t*)0x60000000254e = 0x0;
    *(uint8_t*)0x60000000254d = 0x0;
    *(uint8_t*)0x60000000254c = 0x0;
    *(uint8_t*)0x60000000254b = 0x0;
    *(uint8_t*)0x60000000254a = 0x0;
    *(uint8_t*)0x600000002549 = 0x0;
    *(uint8_t*)0x600000002548 = 0x0;
    *(uint8_t*)0x600000002547 = 0x0;
    *(uint8_t*)0x600000002546 = 0x0;
    *(uint8_t*)0x600000002545 = 0x0;
    *(uint8_t*)0x600000002544 = 0x0;
    *(uint8_t*)0x600000002543 = 0x0;
    *(uint8_t*)0x600000002542 = 0x0;
    *(uint8_t*)0x600000002541 = 0x0;
    *(uint128_t*)0x600000002540 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990c2d0;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x60000000255f = 0x0;
    *(uint8_t*)0x60000000255e = 0x0;
    *(uint8_t*)0x60000000255d = 0x0;
    *(uint8_t*)0x60000000255c = 0x0;
    *(uint8_t*)0x60000000255b = 0x0;
    *(uint8_t*)0x60000000255a = 0x0;
    *(uint8_t*)0x600000002559 = 0x0;
    *(uint8_t*)0x600000002558 = 0x0;
    *(uint8_t*)0x600000002557 = 0x0;
    *(uint8_t*)0x600000002556 = 0x0;
    *(uint8_t*)0x600000002555 = 0x0;
    *(uint8_t*)0x600000002554 = 0x0;
    *(uint8_t*)0x600000002553 = 0x0;
    *(uint8_t*)0x600000002552 = 0x0;
    *(uint8_t*)0x600000002551 = 0x0;
    *(uint128_t*)0x600000002550 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x60000000256f = 0x0;
    *(uint8_t*)0x60000000256e = 0x0;
    *(uint8_t*)0x60000000256d = 0x0;
    *(uint8_t*)0x60000000256c = 0x0;
    *(uint8_t*)0x60000000256b = 0x0;
    *(uint8_t*)0x60000000256a = 0x0;
    *(uint8_t*)0x600000002569 = 0x0;
    *(uint8_t*)0x600000002568 = 0x0;
    *(uint8_t*)0x600000002567 = 0x0;
    *(uint8_t*)0x600000002566 = 0x0;
    *(uint8_t*)0x600000002565 = 0x0;
    *(uint8_t*)0x600000002564 = 0x0;
    *(uint8_t*)0x600000002563 = 0x0;
    *(uint8_t*)0x600000002562 = 0x0;
    *(uint8_t*)0x600000002561 = 0x0;
    *(uint128_t*)0x600000002560 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x60000000257f = 0x0;
    *(uint8_t*)0x60000000257e = 0x0;
    *(uint8_t*)0x60000000257d = 0x0;
    *(uint8_t*)0x60000000257c = 0x0;
    *(uint8_t*)0x60000000257b = 0x0;
    *(uint8_t*)0x60000000257a = 0x0;
    *(uint8_t*)0x600000002579 = 0x0;
    *(uint8_t*)0x600000002578 = 0x0;
    *(uint8_t*)0x600000002577 = 0x0;
    *(uint8_t*)0x600000002576 = 0x0;
    *(uint8_t*)0x600000002575 = 0x0;
    *(uint8_t*)0x600000002574 = 0x0;
    *(uint8_t*)0x600000002573 = 0x0;
    *(uint8_t*)0x600000002572 = 0x0;
    *(uint8_t*)0x600000002571 = 0x0;
    *(uint128_t*)0x600000002570 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000258f = 0x0;
    *(uint8_t*)0x60000000258e = 0x0;
    *(uint8_t*)0x60000000258d = 0x0;
    *(uint8_t*)0x60000000258c = 0x0;
    *(uint8_t*)0x60000000258b = 0x0;
    *(uint8_t*)0x60000000258a = 0x0;
    *(uint8_t*)0x600000002589 = 0x0;
    *(uint8_t*)0x600000002588 = 0x0;
    *(uint8_t*)0x600000002587 = 0x0;
    *(uint8_t*)0x600000002586 = 0x0;
    *(uint8_t*)0x600000002585 = 0x0;
    *(uint8_t*)0x600000002584 = 0x0;
    *(uint8_t*)0x600000002583 = 0x0;
    *(uint8_t*)0x600000002582 = 0x0;
    *(uint8_t*)0x600000002581 = 0x0;
    *(uint128_t*)0x600000002580 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000259f = 0x0;
    *(uint8_t*)0x60000000259e = 0x0;
    *(uint8_t*)0x60000000259d = 0x0;
    *(uint8_t*)0x60000000259c = 0x0;
    *(uint8_t*)0x60000000259b = 0x0;
    *(uint8_t*)0x60000000259a = 0x0;
    *(uint8_t*)0x600000002599 = 0x0;
    *(uint8_t*)0x600000002598 = 0x0;
    *(uint8_t*)0x600000002597 = 0x0;
    *(uint8_t*)0x600000002596 = 0x0;
    *(uint8_t*)0x600000002595 = 0x0;
    *(uint8_t*)0x600000002594 = 0x0;
    *(uint8_t*)0x600000002593 = 0x0;
    *(uint8_t*)0x600000002592 = 0x0;
    *(uint8_t*)0x600000002591 = 0x0;
    *(uint128_t*)0x600000002590 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x6000000025af = 0x0;
    *(uint8_t*)0x6000000025ae = 0x0;
    *(uint8_t*)0x6000000025ad = 0x0;
    *(uint8_t*)0x6000000025ac = 0x0;
    *(uint8_t*)0x6000000025ab = 0x0;
    *(uint8_t*)0x6000000025aa = 0x0;
    *(uint8_t*)0x6000000025a9 = 0x0;
    *(uint8_t*)0x6000000025a8 = 0x0;
    *(uint8_t*)0x6000000025a7 = 0x0;
    *(uint8_t*)0x6000000025a6 = 0x0;
    *(uint8_t*)0x6000000025a5 = 0x0;
    *(uint8_t*)0x6000000025a4 = 0x0;
    *(uint8_t*)0x6000000025a3 = 0x0;
    *(uint8_t*)0x6000000025a2 = 0x0;
    *(uint8_t*)0x6000000025a1 = 0x0;
    *(uint128_t*)0x6000000025a0 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x6000000025bf = 0x0;
    *(uint8_t*)0x6000000025be = 0x0;
    *(uint8_t*)0x6000000025bd = 0x0;
    *(uint8_t*)0x6000000025bc = 0x0;
    *(uint8_t*)0x6000000025bb = 0x0;
    *(uint8_t*)0x6000000025ba = 0x0;
    *(uint8_t*)0x6000000025b9 = 0x0;
    *(uint8_t*)0x6000000025b8 = 0x0;
    *(uint8_t*)0x6000000025b7 = 0x0;
    *(uint8_t*)0x6000000025b6 = 0x0;
    *(uint8_t*)0x6000000025b5 = 0x0;
    *(uint8_t*)0x6000000025b4 = 0x0;
    *(uint8_t*)0x6000000025b3 = 0x0;
    *(uint8_t*)0x6000000025b2 = 0x0;
    *(uint8_t*)0x6000000025b1 = 0x0;
    *(uint128_t*)0x6000000025b0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x6000000025cf = 0x0;
    *(uint8_t*)0x6000000025ce = 0x0;
    *(uint8_t*)0x6000000025cd = 0x0;
    *(uint8_t*)0x6000000025cc = 0x0;
    *(uint8_t*)0x6000000025cb = 0x0;
    *(uint8_t*)0x6000000025ca = 0x0;
    *(uint8_t*)0x6000000025c9 = 0x0;
    *(uint8_t*)0x6000000025c8 = 0x0;
    *(uint8_t*)0x6000000025c7 = 0x0;
    *(uint8_t*)0x6000000025c6 = 0x0;
    *(uint8_t*)0x6000000025c5 = 0x0;
    *(uint8_t*)0x6000000025c4 = 0x0;
    *(uint8_t*)0x6000000025c3 = 0x0;
    *(uint8_t*)0x6000000025c2 = 0x0;
    *(uint8_t*)0x6000000025c1 = 0x0;
    *(uint128_t*)0x6000000025c0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990c250;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x6000000025df = 0x0;
    *(uint8_t*)0x6000000025de = 0x0;
    *(uint8_t*)0x6000000025dd = 0x0;
    *(uint8_t*)0x6000000025dc = 0x0;
    *(uint8_t*)0x6000000025db = 0x0;
    *(uint8_t*)0x6000000025da = 0x0;
    *(uint8_t*)0x6000000025d9 = 0x0;
    *(uint8_t*)0x6000000025d8 = 0x0;
    *(uint8_t*)0x6000000025d7 = 0x0;
    *(uint8_t*)0x6000000025d6 = 0x0;
    *(uint8_t*)0x6000000025d5 = 0x0;
    *(uint8_t*)0x6000000025d4 = 0x0;
    *(uint8_t*)0x6000000025d3 = 0x0;
    *(uint8_t*)0x6000000025d2 = 0x0;
    *(uint8_t*)0x6000000025d1 = 0x0;
    *(uint128_t*)0x6000000025d0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x6000000025ef = 0x0;
    *(uint8_t*)0x6000000025ee = 0x0;
    *(uint8_t*)0x6000000025ed = 0x0;
    *(uint8_t*)0x6000000025ec = 0x0;
    *(uint8_t*)0x6000000025eb = 0x0;
    *(uint8_t*)0x6000000025ea = 0x0;
    *(uint8_t*)0x6000000025e9 = 0x0;
    *(uint8_t*)0x6000000025e8 = 0x0;
    *(uint8_t*)0x6000000025e7 = 0x0;
    *(uint8_t*)0x6000000025e6 = 0x0;
    *(uint8_t*)0x6000000025e5 = 0x0;
    *(uint8_t*)0x6000000025e4 = 0x0;
    *(uint8_t*)0x6000000025e3 = 0x0;
    *(uint8_t*)0x6000000025e2 = 0x0;
    *(uint8_t*)0x6000000025e1 = 0x0;
    *(uint128_t*)0x6000000025e0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x6000000025ff = 0x0;
    *(uint8_t*)0x6000000025fe = 0x0;
    *(uint8_t*)0x6000000025fd = 0x0;
    *(uint8_t*)0x6000000025fc = 0x0;
    *(uint8_t*)0x6000000025fb = 0x0;
    *(uint8_t*)0x6000000025fa = 0x0;
    *(uint8_t*)0x6000000025f9 = 0x0;
    *(uint8_t*)0x6000000025f8 = 0x0;
    *(uint8_t*)0x6000000025f7 = 0x0;
    *(uint8_t*)0x6000000025f6 = 0x0;
    *(uint8_t*)0x6000000025f5 = 0x0;
    *(uint8_t*)0x6000000025f4 = 0x0;
    *(uint8_t*)0x6000000025f3 = 0x0;
    *(uint8_t*)0x6000000025f2 = 0x0;
    *(uint8_t*)0x6000000025f1 = 0x0;
    *(uint128_t*)0x6000000025f0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000260f = 0x0;
    *(uint8_t*)0x60000000260e = 0x0;
    *(uint8_t*)0x60000000260d = 0x0;
    *(uint8_t*)0x60000000260c = 0x0;
    *(uint8_t*)0x60000000260b = 0x0;
    *(uint8_t*)0x60000000260a = 0x0;
    *(uint8_t*)0x600000002609 = 0x0;
    *(uint8_t*)0x600000002608 = 0x0;
    *(uint8_t*)0x600000002607 = 0x0;
    *(uint8_t*)0x600000002606 = 0x0;
    *(uint8_t*)0x600000002605 = 0x0;
    *(uint8_t*)0x600000002604 = 0x0;
    *(uint8_t*)0x600000002603 = 0x0;
    *(uint8_t*)0x600000002602 = 0x0;
    *(uint8_t*)0x600000002601 = 0x0;
    *(uint128_t*)0x600000002600 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000261f = 0x0;
    *(uint8_t*)0x60000000261e = 0x0;
    *(uint8_t*)0x60000000261d = 0x0;
    *(uint8_t*)0x60000000261c = 0x0;
    *(uint8_t*)0x60000000261b = 0x0;
    *(uint8_t*)0x60000000261a = 0x0;
    *(uint8_t*)0x600000002619 = 0x0;
    *(uint8_t*)0x600000002618 = 0x0;
    *(uint8_t*)0x600000002617 = 0x0;
    *(uint8_t*)0x600000002616 = 0x0;
    *(uint8_t*)0x600000002615 = 0x0;
    *(uint8_t*)0x600000002614 = 0x0;
    *(uint8_t*)0x600000002613 = 0x0;
    *(uint8_t*)0x600000002612 = 0x0;
    *(uint8_t*)0x600000002611 = 0x0;
    *(uint128_t*)0x600000002610 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000262f = 0x0;
    *(uint8_t*)0x60000000262e = 0x0;
    *(uint8_t*)0x60000000262d = 0x0;
    *(uint8_t*)0x60000000262c = 0x0;
    *(uint8_t*)0x60000000262b = 0x0;
    *(uint8_t*)0x60000000262a = 0x0;
    *(uint8_t*)0x600000002629 = 0x0;
    *(uint8_t*)0x600000002628 = 0x0;
    *(uint8_t*)0x600000002627 = 0x0;
    *(uint8_t*)0x600000002626 = 0x0;
    *(uint8_t*)0x600000002625 = 0x0;
    *(uint8_t*)0x600000002624 = 0x0;
    *(uint8_t*)0x600000002623 = 0x0;
    *(uint8_t*)0x600000002622 = 0x0;
    *(uint8_t*)0x600000002621 = 0x0;
    *(uint128_t*)0x600000002620 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000263f = 0x0;
    *(uint8_t*)0x60000000263e = 0x0;
    *(uint8_t*)0x60000000263d = 0x0;
    *(uint8_t*)0x60000000263c = 0x0;
    *(uint8_t*)0x60000000263b = 0x0;
    *(uint8_t*)0x60000000263a = 0x0;
    *(uint8_t*)0x600000002639 = 0x0;
    *(uint8_t*)0x600000002638 = 0x0;
    *(uint8_t*)0x600000002637 = 0x0;
    *(uint8_t*)0x600000002636 = 0x0;
    *(uint8_t*)0x600000002635 = 0x0;
    *(uint8_t*)0x600000002634 = 0x0;
    *(uint8_t*)0x600000002633 = 0x0;
    *(uint8_t*)0x600000002632 = 0x0;
    *(uint8_t*)0x600000002631 = 0x0;
    *(uint128_t*)0x600000002630 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x60000000264f = 0x0;
    *(uint8_t*)0x60000000264e = 0x0;
    *(uint8_t*)0x60000000264d = 0x0;
    *(uint8_t*)0x60000000264c = 0x0;
    *(uint8_t*)0x60000000264b = 0x0;
    *(uint8_t*)0x60000000264a = 0x0;
    *(uint8_t*)0x600000002649 = 0x0;
    *(uint8_t*)0x600000002648 = 0x0;
    *(uint8_t*)0x600000002647 = 0x0;
    *(uint8_t*)0x600000002646 = 0x0;
    *(uint8_t*)0x600000002645 = 0x0;
    *(uint8_t*)0x600000002644 = 0x0;
    *(uint8_t*)0x600000002643 = 0x0;
    *(uint8_t*)0x600000002642 = 0x0;
    *(uint8_t*)0x600000002641 = 0x0;
    *(uint128_t*)0x600000002640 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990c1d0;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x60000000265f = 0x0;
    *(uint8_t*)0x60000000265e = 0x0;
    *(uint8_t*)0x60000000265d = 0x0;
    *(uint8_t*)0x60000000265c = 0x0;
    *(uint8_t*)0x60000000265b = 0x0;
    *(uint8_t*)0x60000000265a = 0x0;
    *(uint8_t*)0x600000002659 = 0x0;
    *(uint8_t*)0x600000002658 = 0x0;
    *(uint8_t*)0x600000002657 = 0x0;
    *(uint8_t*)0x600000002656 = 0x0;
    *(uint8_t*)0x600000002655 = 0x0;
    *(uint8_t*)0x600000002654 = 0x0;
    *(uint8_t*)0x600000002653 = 0x0;
    *(uint8_t*)0x600000002652 = 0x0;
    *(uint8_t*)0x600000002651 = 0x0;
    *(uint128_t*)0x600000002650 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x60000000266f = 0x0;
    *(uint8_t*)0x60000000266e = 0x0;
    *(uint8_t*)0x60000000266d = 0x0;
    *(uint8_t*)0x60000000266c = 0x0;
    *(uint8_t*)0x60000000266b = 0x0;
    *(uint8_t*)0x60000000266a = 0x0;
    *(uint8_t*)0x600000002669 = 0x0;
    *(uint8_t*)0x600000002668 = 0x0;
    *(uint8_t*)0x600000002667 = 0x0;
    *(uint8_t*)0x600000002666 = 0x0;
    *(uint8_t*)0x600000002665 = 0x0;
    *(uint8_t*)0x600000002664 = 0x0;
    *(uint8_t*)0x600000002663 = 0x0;
    *(uint8_t*)0x600000002662 = 0x0;
    *(uint8_t*)0x600000002661 = 0x0;
    *(uint128_t*)0x600000002660 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x60000000267f = 0x0;
    *(uint8_t*)0x60000000267e = 0x0;
    *(uint8_t*)0x60000000267d = 0x0;
    *(uint8_t*)0x60000000267c = 0x0;
    *(uint8_t*)0x60000000267b = 0x0;
    *(uint8_t*)0x60000000267a = 0x0;
    *(uint8_t*)0x600000002679 = 0x0;
    *(uint8_t*)0x600000002678 = 0x0;
    *(uint8_t*)0x600000002677 = 0x0;
    *(uint8_t*)0x600000002676 = 0x0;
    *(uint8_t*)0x600000002675 = 0x0;
    *(uint8_t*)0x600000002674 = 0x0;
    *(uint8_t*)0x600000002673 = 0x0;
    *(uint8_t*)0x600000002672 = 0x0;
    *(uint8_t*)0x600000002671 = 0x0;
    *(uint128_t*)0x600000002670 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000268f = 0x0;
    *(uint8_t*)0x60000000268e = 0x0;
    *(uint8_t*)0x60000000268d = 0x0;
    *(uint8_t*)0x60000000268c = 0x0;
    *(uint8_t*)0x60000000268b = 0x0;
    *(uint8_t*)0x60000000268a = 0x0;
    *(uint8_t*)0x600000002689 = 0x0;
    *(uint8_t*)0x600000002688 = 0x0;
    *(uint8_t*)0x600000002687 = 0x0;
    *(uint8_t*)0x600000002686 = 0x0;
    *(uint8_t*)0x600000002685 = 0x0;
    *(uint8_t*)0x600000002684 = 0x0;
    *(uint8_t*)0x600000002683 = 0x0;
    *(uint8_t*)0x600000002682 = 0x0;
    *(uint8_t*)0x600000002681 = 0x0;
    *(uint128_t*)0x600000002680 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000269f = 0x0;
    *(uint8_t*)0x60000000269e = 0x0;
    *(uint8_t*)0x60000000269d = 0x0;
    *(uint8_t*)0x60000000269c = 0x0;
    *(uint8_t*)0x60000000269b = 0x0;
    *(uint8_t*)0x60000000269a = 0x0;
    *(uint8_t*)0x600000002699 = 0x0;
    *(uint8_t*)0x600000002698 = 0x0;
    *(uint8_t*)0x600000002697 = 0x0;
    *(uint8_t*)0x600000002696 = 0x0;
    *(uint8_t*)0x600000002695 = 0x0;
    *(uint8_t*)0x600000002694 = 0x0;
    *(uint8_t*)0x600000002693 = 0x0;
    *(uint8_t*)0x600000002692 = 0x0;
    *(uint8_t*)0x600000002691 = 0x0;
    *(uint128_t*)0x600000002690 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x6000000026af = 0x0;
    *(uint8_t*)0x6000000026ae = 0x0;
    *(uint8_t*)0x6000000026ad = 0x0;
    *(uint8_t*)0x6000000026ac = 0x0;
    *(uint8_t*)0x6000000026ab = 0x0;
    *(uint8_t*)0x6000000026aa = 0x0;
    *(uint8_t*)0x6000000026a9 = 0x0;
    *(uint8_t*)0x6000000026a8 = 0x0;
    *(uint8_t*)0x6000000026a7 = 0x0;
    *(uint8_t*)0x6000000026a6 = 0x0;
    *(uint8_t*)0x6000000026a5 = 0x0;
    *(uint8_t*)0x6000000026a4 = 0x0;
    *(uint8_t*)0x6000000026a3 = 0x0;
    *(uint8_t*)0x6000000026a2 = 0x0;
    *(uint8_t*)0x6000000026a1 = 0x0;
    *(uint128_t*)0x6000000026a0 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x6000000026bf = 0x0;
    *(uint8_t*)0x6000000026be = 0x0;
    *(uint8_t*)0x6000000026bd = 0x0;
    *(uint8_t*)0x6000000026bc = 0x0;
    *(uint8_t*)0x6000000026bb = 0x0;
    *(uint8_t*)0x6000000026ba = 0x0;
    *(uint8_t*)0x6000000026b9 = 0x0;
    *(uint8_t*)0x6000000026b8 = 0x0;
    *(uint8_t*)0x6000000026b7 = 0x0;
    *(uint8_t*)0x6000000026b6 = 0x0;
    *(uint8_t*)0x6000000026b5 = 0x0;
    *(uint8_t*)0x6000000026b4 = 0x0;
    *(uint8_t*)0x6000000026b3 = 0x0;
    *(uint8_t*)0x6000000026b2 = 0x0;
    *(uint8_t*)0x6000000026b1 = 0x0;
    *(uint128_t*)0x6000000026b0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x6000000026cf = 0x0;
    *(uint8_t*)0x6000000026ce = 0x0;
    *(uint8_t*)0x6000000026cd = 0x0;
    *(uint8_t*)0x6000000026cc = 0x0;
    *(uint8_t*)0x6000000026cb = 0x0;
    *(uint8_t*)0x6000000026ca = 0x0;
    *(uint8_t*)0x6000000026c9 = 0x0;
    *(uint8_t*)0x6000000026c8 = 0x0;
    *(uint8_t*)0x6000000026c7 = 0x0;
    *(uint8_t*)0x6000000026c6 = 0x0;
    *(uint8_t*)0x6000000026c5 = 0x0;
    *(uint8_t*)0x6000000026c4 = 0x0;
    *(uint8_t*)0x6000000026c3 = 0x0;
    *(uint8_t*)0x6000000026c2 = 0x0;
    *(uint8_t*)0x6000000026c1 = 0x0;
    *(uint128_t*)0x6000000026c0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990c150;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x6000000026df = 0x0;
    *(uint8_t*)0x6000000026de = 0x0;
    *(uint8_t*)0x6000000026dd = 0x0;
    *(uint8_t*)0x6000000026dc = 0x0;
    *(uint8_t*)0x6000000026db = 0x0;
    *(uint8_t*)0x6000000026da = 0x0;
    *(uint8_t*)0x6000000026d9 = 0x0;
    *(uint8_t*)0x6000000026d8 = 0x0;
    *(uint8_t*)0x6000000026d7 = 0x0;
    *(uint8_t*)0x6000000026d6 = 0x0;
    *(uint8_t*)0x6000000026d5 = 0x0;
    *(uint8_t*)0x6000000026d4 = 0x0;
    *(uint8_t*)0x6000000026d3 = 0x0;
    *(uint8_t*)0x6000000026d2 = 0x0;
    *(uint8_t*)0x6000000026d1 = 0x0;
    *(uint128_t*)0x6000000026d0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x6000000026ef = 0x0;
    *(uint8_t*)0x6000000026ee = 0x0;
    *(uint8_t*)0x6000000026ed = 0x0;
    *(uint8_t*)0x6000000026ec = 0x0;
    *(uint8_t*)0x6000000026eb = 0x0;
    *(uint8_t*)0x6000000026ea = 0x0;
    *(uint8_t*)0x6000000026e9 = 0x0;
    *(uint8_t*)0x6000000026e8 = 0x0;
    *(uint8_t*)0x6000000026e7 = 0x0;
    *(uint8_t*)0x6000000026e6 = 0x0;
    *(uint8_t*)0x6000000026e5 = 0x0;
    *(uint8_t*)0x6000000026e4 = 0x0;
    *(uint8_t*)0x6000000026e3 = 0x0;
    *(uint8_t*)0x6000000026e2 = 0x0;
    *(uint8_t*)0x6000000026e1 = 0x0;
    *(uint128_t*)0x6000000026e0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x6000000026ff = 0x0;
    *(uint8_t*)0x6000000026fe = 0x0;
    *(uint8_t*)0x6000000026fd = 0x0;
    *(uint8_t*)0x6000000026fc = 0x0;
    *(uint8_t*)0x6000000026fb = 0x0;
    *(uint8_t*)0x6000000026fa = 0x0;
    *(uint8_t*)0x6000000026f9 = 0x0;
    *(uint8_t*)0x6000000026f8 = 0x0;
    *(uint8_t*)0x6000000026f7 = 0x0;
    *(uint8_t*)0x6000000026f6 = 0x0;
    *(uint8_t*)0x6000000026f5 = 0x0;
    *(uint8_t*)0x6000000026f4 = 0x0;
    *(uint8_t*)0x6000000026f3 = 0x0;
    *(uint8_t*)0x6000000026f2 = 0x0;
    *(uint8_t*)0x6000000026f1 = 0x0;
    *(uint128_t*)0x6000000026f0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000270f = 0x0;
    *(uint8_t*)0x60000000270e = 0x0;
    *(uint8_t*)0x60000000270d = 0x0;
    *(uint8_t*)0x60000000270c = 0x0;
    *(uint8_t*)0x60000000270b = 0x0;
    *(uint8_t*)0x60000000270a = 0x0;
    *(uint8_t*)0x600000002709 = 0x0;
    *(uint8_t*)0x600000002708 = 0x0;
    *(uint8_t*)0x600000002707 = 0x0;
    *(uint8_t*)0x600000002706 = 0x0;
    *(uint8_t*)0x600000002705 = 0x0;
    *(uint8_t*)0x600000002704 = 0x0;
    *(uint8_t*)0x600000002703 = 0x0;
    *(uint8_t*)0x600000002702 = 0x0;
    *(uint8_t*)0x600000002701 = 0x0;
    *(uint128_t*)0x600000002700 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000271f = 0x0;
    *(uint8_t*)0x60000000271e = 0x0;
    *(uint8_t*)0x60000000271d = 0x0;
    *(uint8_t*)0x60000000271c = 0x0;
    *(uint8_t*)0x60000000271b = 0x0;
    *(uint8_t*)0x60000000271a = 0x0;
    *(uint8_t*)0x600000002719 = 0x0;
    *(uint8_t*)0x600000002718 = 0x0;
    *(uint8_t*)0x600000002717 = 0x0;
    *(uint8_t*)0x600000002716 = 0x0;
    *(uint8_t*)0x600000002715 = 0x0;
    *(uint8_t*)0x600000002714 = 0x0;
    *(uint8_t*)0x600000002713 = 0x0;
    *(uint8_t*)0x600000002712 = 0x0;
    *(uint8_t*)0x600000002711 = 0x0;
    *(uint128_t*)0x600000002710 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000272f = 0x0;
    *(uint8_t*)0x60000000272e = 0x0;
    *(uint8_t*)0x60000000272d = 0x0;
    *(uint8_t*)0x60000000272c = 0x0;
    *(uint8_t*)0x60000000272b = 0x0;
    *(uint8_t*)0x60000000272a = 0x0;
    *(uint8_t*)0x600000002729 = 0x0;
    *(uint8_t*)0x600000002728 = 0x0;
    *(uint8_t*)0x600000002727 = 0x0;
    *(uint8_t*)0x600000002726 = 0x0;
    *(uint8_t*)0x600000002725 = 0x0;
    *(uint8_t*)0x600000002724 = 0x0;
    *(uint8_t*)0x600000002723 = 0x0;
    *(uint8_t*)0x600000002722 = 0x0;
    *(uint8_t*)0x600000002721 = 0x0;
    *(uint128_t*)0x600000002720 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000273f = 0x0;
    *(uint8_t*)0x60000000273e = 0x0;
    *(uint8_t*)0x60000000273d = 0x0;
    *(uint8_t*)0x60000000273c = 0x0;
    *(uint8_t*)0x60000000273b = 0x0;
    *(uint8_t*)0x60000000273a = 0x0;
    *(uint8_t*)0x600000002739 = 0x0;
    *(uint8_t*)0x600000002738 = 0x0;
    *(uint8_t*)0x600000002737 = 0x0;
    *(uint8_t*)0x600000002736 = 0x0;
    *(uint8_t*)0x600000002735 = 0x0;
    *(uint8_t*)0x600000002734 = 0x0;
    *(uint8_t*)0x600000002733 = 0x0;
    *(uint8_t*)0x600000002732 = 0x0;
    *(uint8_t*)0x600000002731 = 0x0;
    *(uint128_t*)0x600000002730 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x60000000274f = 0x0;
    *(uint8_t*)0x60000000274e = 0x0;
    *(uint8_t*)0x60000000274d = 0x0;
    *(uint8_t*)0x60000000274c = 0x0;
    *(uint8_t*)0x60000000274b = 0x0;
    *(uint8_t*)0x60000000274a = 0x0;
    *(uint8_t*)0x600000002749 = 0x0;
    *(uint8_t*)0x600000002748 = 0x0;
    *(uint8_t*)0x600000002747 = 0x0;
    *(uint8_t*)0x600000002746 = 0x0;
    *(uint8_t*)0x600000002745 = 0x0;
    *(uint8_t*)0x600000002744 = 0x0;
    *(uint8_t*)0x600000002743 = 0x0;
    *(uint8_t*)0x600000002742 = 0x0;
    *(uint8_t*)0x600000002741 = 0x0;
    *(uint128_t*)0x600000002740 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990c0d0;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x60000000275f = 0x0;
    *(uint8_t*)0x60000000275e = 0x0;
    *(uint8_t*)0x60000000275d = 0x0;
    *(uint8_t*)0x60000000275c = 0x0;
    *(uint8_t*)0x60000000275b = 0x0;
    *(uint8_t*)0x60000000275a = 0x0;
    *(uint8_t*)0x600000002759 = 0x0;
    *(uint8_t*)0x600000002758 = 0x0;
    *(uint8_t*)0x600000002757 = 0x0;
    *(uint8_t*)0x600000002756 = 0x0;
    *(uint8_t*)0x600000002755 = 0x0;
    *(uint8_t*)0x600000002754 = 0x0;
    *(uint8_t*)0x600000002753 = 0x0;
    *(uint8_t*)0x600000002752 = 0x0;
    *(uint8_t*)0x600000002751 = 0x0;
    *(uint128_t*)0x600000002750 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x60000000276f = 0x0;
    *(uint8_t*)0x60000000276e = 0x0;
    *(uint8_t*)0x60000000276d = 0x0;
    *(uint8_t*)0x60000000276c = 0x0;
    *(uint8_t*)0x60000000276b = 0x0;
    *(uint8_t*)0x60000000276a = 0x0;
    *(uint8_t*)0x600000002769 = 0x0;
    *(uint8_t*)0x600000002768 = 0x0;
    *(uint8_t*)0x600000002767 = 0x0;
    *(uint8_t*)0x600000002766 = 0x0;
    *(uint8_t*)0x600000002765 = 0x0;
    *(uint8_t*)0x600000002764 = 0x0;
    *(uint8_t*)0x600000002763 = 0x0;
    *(uint8_t*)0x600000002762 = 0x0;
    *(uint8_t*)0x600000002761 = 0x0;
    *(uint128_t*)0x600000002760 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x60000000277f = 0x0;
    *(uint8_t*)0x60000000277e = 0x0;
    *(uint8_t*)0x60000000277d = 0x0;
    *(uint8_t*)0x60000000277c = 0x0;
    *(uint8_t*)0x60000000277b = 0x0;
    *(uint8_t*)0x60000000277a = 0x0;
    *(uint8_t*)0x600000002779 = 0x0;
    *(uint8_t*)0x600000002778 = 0x0;
    *(uint8_t*)0x600000002777 = 0x0;
    *(uint8_t*)0x600000002776 = 0x0;
    *(uint8_t*)0x600000002775 = 0x0;
    *(uint8_t*)0x600000002774 = 0x0;
    *(uint8_t*)0x600000002773 = 0x0;
    *(uint8_t*)0x600000002772 = 0x0;
    *(uint8_t*)0x600000002771 = 0x0;
    *(uint128_t*)0x600000002770 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000278f = 0x0;
    *(uint8_t*)0x60000000278e = 0x0;
    *(uint8_t*)0x60000000278d = 0x0;
    *(uint8_t*)0x60000000278c = 0x0;
    *(uint8_t*)0x60000000278b = 0x0;
    *(uint8_t*)0x60000000278a = 0x0;
    *(uint8_t*)0x600000002789 = 0x0;
    *(uint8_t*)0x600000002788 = 0x0;
    *(uint8_t*)0x600000002787 = 0x0;
    *(uint8_t*)0x600000002786 = 0x0;
    *(uint8_t*)0x600000002785 = 0x0;
    *(uint8_t*)0x600000002784 = 0x0;
    *(uint8_t*)0x600000002783 = 0x0;
    *(uint8_t*)0x600000002782 = 0x0;
    *(uint8_t*)0x600000002781 = 0x0;
    *(uint128_t*)0x600000002780 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000279f = 0x0;
    *(uint8_t*)0x60000000279e = 0x0;
    *(uint8_t*)0x60000000279d = 0x0;
    *(uint8_t*)0x60000000279c = 0x0;
    *(uint8_t*)0x60000000279b = 0x0;
    *(uint8_t*)0x60000000279a = 0x0;
    *(uint8_t*)0x600000002799 = 0x0;
    *(uint8_t*)0x600000002798 = 0x0;
    *(uint8_t*)0x600000002797 = 0x0;
    *(uint8_t*)0x600000002796 = 0x0;
    *(uint8_t*)0x600000002795 = 0x0;
    *(uint8_t*)0x600000002794 = 0x0;
    *(uint8_t*)0x600000002793 = 0x0;
    *(uint8_t*)0x600000002792 = 0x0;
    *(uint8_t*)0x600000002791 = 0x0;
    *(uint128_t*)0x600000002790 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x6000000027af = 0x0;
    *(uint8_t*)0x6000000027ae = 0x0;
    *(uint8_t*)0x6000000027ad = 0x0;
    *(uint8_t*)0x6000000027ac = 0x0;
    *(uint8_t*)0x6000000027ab = 0x0;
    *(uint8_t*)0x6000000027aa = 0x0;
    *(uint8_t*)0x6000000027a9 = 0x0;
    *(uint8_t*)0x6000000027a8 = 0x0;
    *(uint8_t*)0x6000000027a7 = 0x0;
    *(uint8_t*)0x6000000027a6 = 0x0;
    *(uint8_t*)0x6000000027a5 = 0x0;
    *(uint8_t*)0x6000000027a4 = 0x0;
    *(uint8_t*)0x6000000027a3 = 0x0;
    *(uint8_t*)0x6000000027a2 = 0x0;
    *(uint8_t*)0x6000000027a1 = 0x0;
    *(uint128_t*)0x6000000027a0 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x6000000027bf = 0x0;
    *(uint8_t*)0x6000000027be = 0x0;
    *(uint8_t*)0x6000000027bd = 0x0;
    *(uint8_t*)0x6000000027bc = 0x0;
    *(uint8_t*)0x6000000027bb = 0x0;
    *(uint8_t*)0x6000000027ba = 0x0;
    *(uint8_t*)0x6000000027b9 = 0x0;
    *(uint8_t*)0x6000000027b8 = 0x0;
    *(uint8_t*)0x6000000027b7 = 0x0;
    *(uint8_t*)0x6000000027b6 = 0x0;
    *(uint8_t*)0x6000000027b5 = 0x0;
    *(uint8_t*)0x6000000027b4 = 0x0;
    *(uint8_t*)0x6000000027b3 = 0x0;
    *(uint8_t*)0x6000000027b2 = 0x0;
    *(uint8_t*)0x6000000027b1 = 0x0;
    *(uint128_t*)0x6000000027b0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x6000000027cf = 0x0;
    *(uint8_t*)0x6000000027ce = 0x0;
    *(uint8_t*)0x6000000027cd = 0x0;
    *(uint8_t*)0x6000000027cc = 0x0;
    *(uint8_t*)0x6000000027cb = 0x0;
    *(uint8_t*)0x6000000027ca = 0x0;
    *(uint8_t*)0x6000000027c9 = 0x0;
    *(uint8_t*)0x6000000027c8 = 0x0;
    *(uint8_t*)0x6000000027c7 = 0x0;
    *(uint8_t*)0x6000000027c6 = 0x0;
    *(uint8_t*)0x6000000027c5 = 0x0;
    *(uint8_t*)0x6000000027c4 = 0x0;
    *(uint8_t*)0x6000000027c3 = 0x0;
    *(uint8_t*)0x6000000027c2 = 0x0;
    *(uint8_t*)0x6000000027c1 = 0x0;
    *(uint128_t*)0x6000000027c0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990c050;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x6000000027df = 0x0;
    *(uint8_t*)0x6000000027de = 0x0;
    *(uint8_t*)0x6000000027dd = 0x0;
    *(uint8_t*)0x6000000027dc = 0x0;
    *(uint8_t*)0x6000000027db = 0x0;
    *(uint8_t*)0x6000000027da = 0x0;
    *(uint8_t*)0x6000000027d9 = 0x0;
    *(uint8_t*)0x6000000027d8 = 0x0;
    *(uint8_t*)0x6000000027d7 = 0x0;
    *(uint8_t*)0x6000000027d6 = 0x0;
    *(uint8_t*)0x6000000027d5 = 0x0;
    *(uint8_t*)0x6000000027d4 = 0x0;
    *(uint8_t*)0x6000000027d3 = 0x0;
    *(uint8_t*)0x6000000027d2 = 0x0;
    *(uint8_t*)0x6000000027d1 = 0x0;
    *(uint128_t*)0x6000000027d0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x6000000027ef = 0x0;
    *(uint8_t*)0x6000000027ee = 0x0;
    *(uint8_t*)0x6000000027ed = 0x0;
    *(uint8_t*)0x6000000027ec = 0x0;
    *(uint8_t*)0x6000000027eb = 0x0;
    *(uint8_t*)0x6000000027ea = 0x0;
    *(uint8_t*)0x6000000027e9 = 0x0;
    *(uint8_t*)0x6000000027e8 = 0x0;
    *(uint8_t*)0x6000000027e7 = 0x0;
    *(uint8_t*)0x6000000027e6 = 0x0;
    *(uint8_t*)0x6000000027e5 = 0x0;
    *(uint8_t*)0x6000000027e4 = 0x0;
    *(uint8_t*)0x6000000027e3 = 0x0;
    *(uint8_t*)0x6000000027e2 = 0x0;
    *(uint8_t*)0x6000000027e1 = 0x0;
    *(uint128_t*)0x6000000027e0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x6000000027ff = 0x0;
    *(uint8_t*)0x6000000027fe = 0x0;
    *(uint8_t*)0x6000000027fd = 0x0;
    *(uint8_t*)0x6000000027fc = 0x0;
    *(uint8_t*)0x6000000027fb = 0x0;
    *(uint8_t*)0x6000000027fa = 0x0;
    *(uint8_t*)0x6000000027f9 = 0x0;
    *(uint8_t*)0x6000000027f8 = 0x0;
    *(uint8_t*)0x6000000027f7 = 0x0;
    *(uint8_t*)0x6000000027f6 = 0x0;
    *(uint8_t*)0x6000000027f5 = 0x0;
    *(uint8_t*)0x6000000027f4 = 0x0;
    *(uint8_t*)0x6000000027f3 = 0x0;
    *(uint8_t*)0x6000000027f2 = 0x0;
    *(uint8_t*)0x6000000027f1 = 0x0;
    *(uint128_t*)0x6000000027f0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000280f = 0x0;
    *(uint8_t*)0x60000000280e = 0x0;
    *(uint8_t*)0x60000000280d = 0x0;
    *(uint8_t*)0x60000000280c = 0x0;
    *(uint8_t*)0x60000000280b = 0x0;
    *(uint8_t*)0x60000000280a = 0x0;
    *(uint8_t*)0x600000002809 = 0x0;
    *(uint8_t*)0x600000002808 = 0x0;
    *(uint8_t*)0x600000002807 = 0x0;
    *(uint8_t*)0x600000002806 = 0x0;
    *(uint8_t*)0x600000002805 = 0x0;
    *(uint8_t*)0x600000002804 = 0x0;
    *(uint8_t*)0x600000002803 = 0x0;
    *(uint8_t*)0x600000002802 = 0x0;
    *(uint8_t*)0x600000002801 = 0x0;
    *(uint128_t*)0x600000002800 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000281f = 0x0;
    *(uint8_t*)0x60000000281e = 0x0;
    *(uint8_t*)0x60000000281d = 0x0;
    *(uint8_t*)0x60000000281c = 0x0;
    *(uint8_t*)0x60000000281b = 0x0;
    *(uint8_t*)0x60000000281a = 0x0;
    *(uint8_t*)0x600000002819 = 0x0;
    *(uint8_t*)0x600000002818 = 0x0;
    *(uint8_t*)0x600000002817 = 0x0;
    *(uint8_t*)0x600000002816 = 0x0;
    *(uint8_t*)0x600000002815 = 0x0;
    *(uint8_t*)0x600000002814 = 0x0;
    *(uint8_t*)0x600000002813 = 0x0;
    *(uint8_t*)0x600000002812 = 0x0;
    *(uint8_t*)0x600000002811 = 0x0;
    *(uint128_t*)0x600000002810 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000282f = 0x0;
    *(uint8_t*)0x60000000282e = 0x0;
    *(uint8_t*)0x60000000282d = 0x0;
    *(uint8_t*)0x60000000282c = 0x0;
    *(uint8_t*)0x60000000282b = 0x0;
    *(uint8_t*)0x60000000282a = 0x0;
    *(uint8_t*)0x600000002829 = 0x0;
    *(uint8_t*)0x600000002828 = 0x0;
    *(uint8_t*)0x600000002827 = 0x0;
    *(uint8_t*)0x600000002826 = 0x0;
    *(uint8_t*)0x600000002825 = 0x0;
    *(uint8_t*)0x600000002824 = 0x0;
    *(uint8_t*)0x600000002823 = 0x0;
    *(uint8_t*)0x600000002822 = 0x0;
    *(uint8_t*)0x600000002821 = 0x0;
    *(uint128_t*)0x600000002820 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000283f = 0x0;
    *(uint8_t*)0x60000000283e = 0x0;
    *(uint8_t*)0x60000000283d = 0x0;
    *(uint8_t*)0x60000000283c = 0x0;
    *(uint8_t*)0x60000000283b = 0x0;
    *(uint8_t*)0x60000000283a = 0x0;
    *(uint8_t*)0x600000002839 = 0x0;
    *(uint8_t*)0x600000002838 = 0x0;
    *(uint8_t*)0x600000002837 = 0x0;
    *(uint8_t*)0x600000002836 = 0x0;
    *(uint8_t*)0x600000002835 = 0x0;
    *(uint8_t*)0x600000002834 = 0x0;
    *(uint8_t*)0x600000002833 = 0x0;
    *(uint8_t*)0x600000002832 = 0x0;
    *(uint8_t*)0x600000002831 = 0x0;
    *(uint128_t*)0x600000002830 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x60000000284f = 0x0;
    *(uint8_t*)0x60000000284e = 0x0;
    *(uint8_t*)0x60000000284d = 0x0;
    *(uint8_t*)0x60000000284c = 0x0;
    *(uint8_t*)0x60000000284b = 0x0;
    *(uint8_t*)0x60000000284a = 0x0;
    *(uint8_t*)0x600000002849 = 0x0;
    *(uint8_t*)0x600000002848 = 0x0;
    *(uint8_t*)0x600000002847 = 0x0;
    *(uint8_t*)0x600000002846 = 0x0;
    *(uint8_t*)0x600000002845 = 0x0;
    *(uint8_t*)0x600000002844 = 0x0;
    *(uint8_t*)0x600000002843 = 0x0;
    *(uint8_t*)0x600000002842 = 0x0;
    *(uint8_t*)0x600000002841 = 0x0;
    *(uint128_t*)0x600000002840 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990bfd0;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x60000000285f = 0x0;
    *(uint8_t*)0x60000000285e = 0x0;
    *(uint8_t*)0x60000000285d = 0x0;
    *(uint8_t*)0x60000000285c = 0x0;
    *(uint8_t*)0x60000000285b = 0x0;
    *(uint8_t*)0x60000000285a = 0x0;
    *(uint8_t*)0x600000002859 = 0x0;
    *(uint8_t*)0x600000002858 = 0x0;
    *(uint8_t*)0x600000002857 = 0x0;
    *(uint8_t*)0x600000002856 = 0x0;
    *(uint8_t*)0x600000002855 = 0x0;
    *(uint8_t*)0x600000002854 = 0x0;
    *(uint8_t*)0x600000002853 = 0x0;
    *(uint8_t*)0x600000002852 = 0x0;
    *(uint8_t*)0x600000002851 = 0x0;
    *(uint128_t*)0x600000002850 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x60000000286f = 0x0;
    *(uint8_t*)0x60000000286e = 0x0;
    *(uint8_t*)0x60000000286d = 0x0;
    *(uint8_t*)0x60000000286c = 0x0;
    *(uint8_t*)0x60000000286b = 0x0;
    *(uint8_t*)0x60000000286a = 0x0;
    *(uint8_t*)0x600000002869 = 0x0;
    *(uint8_t*)0x600000002868 = 0x0;
    *(uint8_t*)0x600000002867 = 0x0;
    *(uint8_t*)0x600000002866 = 0x0;
    *(uint8_t*)0x600000002865 = 0x0;
    *(uint8_t*)0x600000002864 = 0x0;
    *(uint8_t*)0x600000002863 = 0x0;
    *(uint8_t*)0x600000002862 = 0x0;
    *(uint8_t*)0x600000002861 = 0x0;
    *(uint128_t*)0x600000002860 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x60000000287f = 0x0;
    *(uint8_t*)0x60000000287e = 0x0;
    *(uint8_t*)0x60000000287d = 0x0;
    *(uint8_t*)0x60000000287c = 0x0;
    *(uint8_t*)0x60000000287b = 0x0;
    *(uint8_t*)0x60000000287a = 0x0;
    *(uint8_t*)0x600000002879 = 0x0;
    *(uint8_t*)0x600000002878 = 0x0;
    *(uint8_t*)0x600000002877 = 0x0;
    *(uint8_t*)0x600000002876 = 0x0;
    *(uint8_t*)0x600000002875 = 0x0;
    *(uint8_t*)0x600000002874 = 0x0;
    *(uint8_t*)0x600000002873 = 0x0;
    *(uint8_t*)0x600000002872 = 0x0;
    *(uint8_t*)0x600000002871 = 0x0;
    *(uint128_t*)0x600000002870 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000288f = 0x0;
    *(uint8_t*)0x60000000288e = 0x0;
    *(uint8_t*)0x60000000288d = 0x0;
    *(uint8_t*)0x60000000288c = 0x0;
    *(uint8_t*)0x60000000288b = 0x0;
    *(uint8_t*)0x60000000288a = 0x0;
    *(uint8_t*)0x600000002889 = 0x0;
    *(uint8_t*)0x600000002888 = 0x0;
    *(uint8_t*)0x600000002887 = 0x0;
    *(uint8_t*)0x600000002886 = 0x0;
    *(uint8_t*)0x600000002885 = 0x0;
    *(uint8_t*)0x600000002884 = 0x0;
    *(uint8_t*)0x600000002883 = 0x0;
    *(uint8_t*)0x600000002882 = 0x0;
    *(uint8_t*)0x600000002881 = 0x0;
    *(uint128_t*)0x600000002880 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000289f = 0x0;
    *(uint8_t*)0x60000000289e = 0x0;
    *(uint8_t*)0x60000000289d = 0x0;
    *(uint8_t*)0x60000000289c = 0x0;
    *(uint8_t*)0x60000000289b = 0x0;
    *(uint8_t*)0x60000000289a = 0x0;
    *(uint8_t*)0x600000002899 = 0x0;
    *(uint8_t*)0x600000002898 = 0x0;
    *(uint8_t*)0x600000002897 = 0x0;
    *(uint8_t*)0x600000002896 = 0x0;
    *(uint8_t*)0x600000002895 = 0x0;
    *(uint8_t*)0x600000002894 = 0x0;
    *(uint8_t*)0x600000002893 = 0x0;
    *(uint8_t*)0x600000002892 = 0x0;
    *(uint8_t*)0x600000002891 = 0x0;
    *(uint128_t*)0x600000002890 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x6000000028af = 0x0;
    *(uint8_t*)0x6000000028ae = 0x0;
    *(uint8_t*)0x6000000028ad = 0x0;
    *(uint8_t*)0x6000000028ac = 0x0;
    *(uint8_t*)0x6000000028ab = 0x0;
    *(uint8_t*)0x6000000028aa = 0x0;
    *(uint8_t*)0x6000000028a9 = 0x0;
    *(uint8_t*)0x6000000028a8 = 0x0;
    *(uint8_t*)0x6000000028a7 = 0x0;
    *(uint8_t*)0x6000000028a6 = 0x0;
    *(uint8_t*)0x6000000028a5 = 0x0;
    *(uint8_t*)0x6000000028a4 = 0x0;
    *(uint8_t*)0x6000000028a3 = 0x0;
    *(uint8_t*)0x6000000028a2 = 0x0;
    *(uint8_t*)0x6000000028a1 = 0x0;
    *(uint128_t*)0x6000000028a0 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x6000000028bf = 0x0;
    *(uint8_t*)0x6000000028be = 0x0;
    *(uint8_t*)0x6000000028bd = 0x0;
    *(uint8_t*)0x6000000028bc = 0x0;
    *(uint8_t*)0x6000000028bb = 0x0;
    *(uint8_t*)0x6000000028ba = 0x0;
    *(uint8_t*)0x6000000028b9 = 0x0;
    *(uint8_t*)0x6000000028b8 = 0x0;
    *(uint8_t*)0x6000000028b7 = 0x0;
    *(uint8_t*)0x6000000028b6 = 0x0;
    *(uint8_t*)0x6000000028b5 = 0x0;
    *(uint8_t*)0x6000000028b4 = 0x0;
    *(uint8_t*)0x6000000028b3 = 0x0;
    *(uint8_t*)0x6000000028b2 = 0x0;
    *(uint8_t*)0x6000000028b1 = 0x0;
    *(uint128_t*)0x6000000028b0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x6000000028cf = 0x0;
    *(uint8_t*)0x6000000028ce = 0x0;
    *(uint8_t*)0x6000000028cd = 0x0;
    *(uint8_t*)0x6000000028cc = 0x0;
    *(uint8_t*)0x6000000028cb = 0x0;
    *(uint8_t*)0x6000000028ca = 0x0;
    *(uint8_t*)0x6000000028c9 = 0x0;
    *(uint8_t*)0x6000000028c8 = 0x0;
    *(uint8_t*)0x6000000028c7 = 0x0;
    *(uint8_t*)0x6000000028c6 = 0x0;
    *(uint8_t*)0x6000000028c5 = 0x0;
    *(uint8_t*)0x6000000028c4 = 0x0;
    *(uint8_t*)0x6000000028c3 = 0x0;
    *(uint8_t*)0x6000000028c2 = 0x0;
    *(uint8_t*)0x6000000028c1 = 0x0;
    *(uint128_t*)0x6000000028c0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990bf50;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x6000000028df = 0x0;
    *(uint8_t*)0x6000000028de = 0x0;
    *(uint8_t*)0x6000000028dd = 0x0;
    *(uint8_t*)0x6000000028dc = 0x0;
    *(uint8_t*)0x6000000028db = 0x0;
    *(uint8_t*)0x6000000028da = 0x0;
    *(uint8_t*)0x6000000028d9 = 0x0;
    *(uint8_t*)0x6000000028d8 = 0x0;
    *(uint8_t*)0x6000000028d7 = 0x0;
    *(uint8_t*)0x6000000028d6 = 0x0;
    *(uint8_t*)0x6000000028d5 = 0x0;
    *(uint8_t*)0x6000000028d4 = 0x0;
    *(uint8_t*)0x6000000028d3 = 0x0;
    *(uint8_t*)0x6000000028d2 = 0x0;
    *(uint8_t*)0x6000000028d1 = 0x0;
    *(uint128_t*)0x6000000028d0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x6000000028ef = 0x0;
    *(uint8_t*)0x6000000028ee = 0x0;
    *(uint8_t*)0x6000000028ed = 0x0;
    *(uint8_t*)0x6000000028ec = 0x0;
    *(uint8_t*)0x6000000028eb = 0x0;
    *(uint8_t*)0x6000000028ea = 0x0;
    *(uint8_t*)0x6000000028e9 = 0x0;
    *(uint8_t*)0x6000000028e8 = 0x0;
    *(uint8_t*)0x6000000028e7 = 0x0;
    *(uint8_t*)0x6000000028e6 = 0x0;
    *(uint8_t*)0x6000000028e5 = 0x0;
    *(uint8_t*)0x6000000028e4 = 0x0;
    *(uint8_t*)0x6000000028e3 = 0x0;
    *(uint8_t*)0x6000000028e2 = 0x0;
    *(uint8_t*)0x6000000028e1 = 0x0;
    *(uint128_t*)0x6000000028e0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x6000000028ff = 0x0;
    *(uint8_t*)0x6000000028fe = 0x0;
    *(uint8_t*)0x6000000028fd = 0x0;
    *(uint8_t*)0x6000000028fc = 0x0;
    *(uint8_t*)0x6000000028fb = 0x0;
    *(uint8_t*)0x6000000028fa = 0x0;
    *(uint8_t*)0x6000000028f9 = 0x0;
    *(uint8_t*)0x6000000028f8 = 0x0;
    *(uint8_t*)0x6000000028f7 = 0x0;
    *(uint8_t*)0x6000000028f6 = 0x0;
    *(uint8_t*)0x6000000028f5 = 0x0;
    *(uint8_t*)0x6000000028f4 = 0x0;
    *(uint8_t*)0x6000000028f3 = 0x0;
    *(uint8_t*)0x6000000028f2 = 0x0;
    *(uint8_t*)0x6000000028f1 = 0x0;
    *(uint128_t*)0x6000000028f0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000290f = 0x0;
    *(uint8_t*)0x60000000290e = 0x0;
    *(uint8_t*)0x60000000290d = 0x0;
    *(uint8_t*)0x60000000290c = 0x0;
    *(uint8_t*)0x60000000290b = 0x0;
    *(uint8_t*)0x60000000290a = 0x0;
    *(uint8_t*)0x600000002909 = 0x0;
    *(uint8_t*)0x600000002908 = 0x0;
    *(uint8_t*)0x600000002907 = 0x0;
    *(uint8_t*)0x600000002906 = 0x0;
    *(uint8_t*)0x600000002905 = 0x0;
    *(uint8_t*)0x600000002904 = 0x0;
    *(uint8_t*)0x600000002903 = 0x0;
    *(uint8_t*)0x600000002902 = 0x0;
    *(uint8_t*)0x600000002901 = 0x0;
    *(uint128_t*)0x600000002900 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000291f = 0x0;
    *(uint8_t*)0x60000000291e = 0x0;
    *(uint8_t*)0x60000000291d = 0x0;
    *(uint8_t*)0x60000000291c = 0x0;
    *(uint8_t*)0x60000000291b = 0x0;
    *(uint8_t*)0x60000000291a = 0x0;
    *(uint8_t*)0x600000002919 = 0x0;
    *(uint8_t*)0x600000002918 = 0x0;
    *(uint8_t*)0x600000002917 = 0x0;
    *(uint8_t*)0x600000002916 = 0x0;
    *(uint8_t*)0x600000002915 = 0x0;
    *(uint8_t*)0x600000002914 = 0x0;
    *(uint8_t*)0x600000002913 = 0x0;
    *(uint8_t*)0x600000002912 = 0x0;
    *(uint8_t*)0x600000002911 = 0x0;
    *(uint128_t*)0x600000002910 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000292f = 0x0;
    *(uint8_t*)0x60000000292e = 0x0;
    *(uint8_t*)0x60000000292d = 0x0;
    *(uint8_t*)0x60000000292c = 0x0;
    *(uint8_t*)0x60000000292b = 0x0;
    *(uint8_t*)0x60000000292a = 0x0;
    *(uint8_t*)0x600000002929 = 0x0;
    *(uint8_t*)0x600000002928 = 0x0;
    *(uint8_t*)0x600000002927 = 0x0;
    *(uint8_t*)0x600000002926 = 0x0;
    *(uint8_t*)0x600000002925 = 0x0;
    *(uint8_t*)0x600000002924 = 0x0;
    *(uint8_t*)0x600000002923 = 0x0;
    *(uint8_t*)0x600000002922 = 0x0;
    *(uint8_t*)0x600000002921 = 0x0;
    *(uint128_t*)0x600000002920 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000293f = 0x0;
    *(uint8_t*)0x60000000293e = 0x0;
    *(uint8_t*)0x60000000293d = 0x0;
    *(uint8_t*)0x60000000293c = 0x0;
    *(uint8_t*)0x60000000293b = 0x0;
    *(uint8_t*)0x60000000293a = 0x0;
    *(uint8_t*)0x600000002939 = 0x0;
    *(uint8_t*)0x600000002938 = 0x0;
    *(uint8_t*)0x600000002937 = 0x0;
    *(uint8_t*)0x600000002936 = 0x0;
    *(uint8_t*)0x600000002935 = 0x0;
    *(uint8_t*)0x600000002934 = 0x0;
    *(uint8_t*)0x600000002933 = 0x0;
    *(uint8_t*)0x600000002932 = 0x0;
    *(uint8_t*)0x600000002931 = 0x0;
    *(uint128_t*)0x600000002930 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x60000000294f = 0x0;
    *(uint8_t*)0x60000000294e = 0x0;
    *(uint8_t*)0x60000000294d = 0x0;
    *(uint8_t*)0x60000000294c = 0x0;
    *(uint8_t*)0x60000000294b = 0x0;
    *(uint8_t*)0x60000000294a = 0x0;
    *(uint8_t*)0x600000002949 = 0x0;
    *(uint8_t*)0x600000002948 = 0x0;
    *(uint8_t*)0x600000002947 = 0x0;
    *(uint8_t*)0x600000002946 = 0x0;
    *(uint8_t*)0x600000002945 = 0x0;
    *(uint8_t*)0x600000002944 = 0x0;
    *(uint8_t*)0x600000002943 = 0x0;
    *(uint8_t*)0x600000002942 = 0x0;
    *(uint8_t*)0x600000002941 = 0x0;
    *(uint128_t*)0x600000002940 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990bed0;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x60000000295f = 0x0;
    *(uint8_t*)0x60000000295e = 0x0;
    *(uint8_t*)0x60000000295d = 0x0;
    *(uint8_t*)0x60000000295c = 0x0;
    *(uint8_t*)0x60000000295b = 0x0;
    *(uint8_t*)0x60000000295a = 0x0;
    *(uint8_t*)0x600000002959 = 0x0;
    *(uint8_t*)0x600000002958 = 0x0;
    *(uint8_t*)0x600000002957 = 0x0;
    *(uint8_t*)0x600000002956 = 0x0;
    *(uint8_t*)0x600000002955 = 0x0;
    *(uint8_t*)0x600000002954 = 0x0;
    *(uint8_t*)0x600000002953 = 0x0;
    *(uint8_t*)0x600000002952 = 0x0;
    *(uint8_t*)0x600000002951 = 0x0;
    *(uint128_t*)0x600000002950 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x60000000296f = 0x0;
    *(uint8_t*)0x60000000296e = 0x0;
    *(uint8_t*)0x60000000296d = 0x0;
    *(uint8_t*)0x60000000296c = 0x0;
    *(uint8_t*)0x60000000296b = 0x0;
    *(uint8_t*)0x60000000296a = 0x0;
    *(uint8_t*)0x600000002969 = 0x0;
    *(uint8_t*)0x600000002968 = 0x0;
    *(uint8_t*)0x600000002967 = 0x0;
    *(uint8_t*)0x600000002966 = 0x0;
    *(uint8_t*)0x600000002965 = 0x0;
    *(uint8_t*)0x600000002964 = 0x0;
    *(uint8_t*)0x600000002963 = 0x0;
    *(uint8_t*)0x600000002962 = 0x0;
    *(uint8_t*)0x600000002961 = 0x0;
    *(uint128_t*)0x600000002960 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x60000000297f = 0x0;
    *(uint8_t*)0x60000000297e = 0x0;
    *(uint8_t*)0x60000000297d = 0x0;
    *(uint8_t*)0x60000000297c = 0x0;
    *(uint8_t*)0x60000000297b = 0x0;
    *(uint8_t*)0x60000000297a = 0x0;
    *(uint8_t*)0x600000002979 = 0x0;
    *(uint8_t*)0x600000002978 = 0x0;
    *(uint8_t*)0x600000002977 = 0x0;
    *(uint8_t*)0x600000002976 = 0x0;
    *(uint8_t*)0x600000002975 = 0x0;
    *(uint8_t*)0x600000002974 = 0x0;
    *(uint8_t*)0x600000002973 = 0x0;
    *(uint8_t*)0x600000002972 = 0x0;
    *(uint8_t*)0x600000002971 = 0x0;
    *(uint128_t*)0x600000002970 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000298f = 0x0;
    *(uint8_t*)0x60000000298e = 0x0;
    *(uint8_t*)0x60000000298d = 0x0;
    *(uint8_t*)0x60000000298c = 0x0;
    *(uint8_t*)0x60000000298b = 0x0;
    *(uint8_t*)0x60000000298a = 0x0;
    *(uint8_t*)0x600000002989 = 0x0;
    *(uint8_t*)0x600000002988 = 0x0;
    *(uint8_t*)0x600000002987 = 0x0;
    *(uint8_t*)0x600000002986 = 0x0;
    *(uint8_t*)0x600000002985 = 0x0;
    *(uint8_t*)0x600000002984 = 0x0;
    *(uint8_t*)0x600000002983 = 0x0;
    *(uint8_t*)0x600000002982 = 0x0;
    *(uint8_t*)0x600000002981 = 0x0;
    *(uint128_t*)0x600000002980 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000299f = 0x0;
    *(uint8_t*)0x60000000299e = 0x0;
    *(uint8_t*)0x60000000299d = 0x0;
    *(uint8_t*)0x60000000299c = 0x0;
    *(uint8_t*)0x60000000299b = 0x0;
    *(uint8_t*)0x60000000299a = 0x0;
    *(uint8_t*)0x600000002999 = 0x0;
    *(uint8_t*)0x600000002998 = 0x0;
    *(uint8_t*)0x600000002997 = 0x0;
    *(uint8_t*)0x600000002996 = 0x0;
    *(uint8_t*)0x600000002995 = 0x0;
    *(uint8_t*)0x600000002994 = 0x0;
    *(uint8_t*)0x600000002993 = 0x0;
    *(uint8_t*)0x600000002992 = 0x0;
    *(uint8_t*)0x600000002991 = 0x0;
    *(uint128_t*)0x600000002990 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x6000000029af = 0x0;
    *(uint8_t*)0x6000000029ae = 0x0;
    *(uint8_t*)0x6000000029ad = 0x0;
    *(uint8_t*)0x6000000029ac = 0x0;
    *(uint8_t*)0x6000000029ab = 0x0;
    *(uint8_t*)0x6000000029aa = 0x0;
    *(uint8_t*)0x6000000029a9 = 0x0;
    *(uint8_t*)0x6000000029a8 = 0x0;
    *(uint8_t*)0x6000000029a7 = 0x0;
    *(uint8_t*)0x6000000029a6 = 0x0;
    *(uint8_t*)0x6000000029a5 = 0x0;
    *(uint8_t*)0x6000000029a4 = 0x0;
    *(uint8_t*)0x6000000029a3 = 0x0;
    *(uint8_t*)0x6000000029a2 = 0x0;
    *(uint8_t*)0x6000000029a1 = 0x0;
    *(uint128_t*)0x6000000029a0 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x6000000029bf = 0x0;
    *(uint8_t*)0x6000000029be = 0x0;
    *(uint8_t*)0x6000000029bd = 0x0;
    *(uint8_t*)0x6000000029bc = 0x0;
    *(uint8_t*)0x6000000029bb = 0x0;
    *(uint8_t*)0x6000000029ba = 0x0;
    *(uint8_t*)0x6000000029b9 = 0x0;
    *(uint8_t*)0x6000000029b8 = 0x0;
    *(uint8_t*)0x6000000029b7 = 0x0;
    *(uint8_t*)0x6000000029b6 = 0x0;
    *(uint8_t*)0x6000000029b5 = 0x0;
    *(uint8_t*)0x6000000029b4 = 0x0;
    *(uint8_t*)0x6000000029b3 = 0x0;
    *(uint8_t*)0x6000000029b2 = 0x0;
    *(uint8_t*)0x6000000029b1 = 0x0;
    *(uint128_t*)0x6000000029b0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x6000000029cf = 0x0;
    *(uint8_t*)0x6000000029ce = 0x0;
    *(uint8_t*)0x6000000029cd = 0x0;
    *(uint8_t*)0x6000000029cc = 0x0;
    *(uint8_t*)0x6000000029cb = 0x0;
    *(uint8_t*)0x6000000029ca = 0x0;
    *(uint8_t*)0x6000000029c9 = 0x0;
    *(uint8_t*)0x6000000029c8 = 0x0;
    *(uint8_t*)0x6000000029c7 = 0x0;
    *(uint8_t*)0x6000000029c6 = 0x0;
    *(uint8_t*)0x6000000029c5 = 0x0;
    *(uint8_t*)0x6000000029c4 = 0x0;
    *(uint8_t*)0x6000000029c3 = 0x0;
    *(uint8_t*)0x6000000029c2 = 0x0;
    *(uint8_t*)0x6000000029c1 = 0x0;
    *(uint128_t*)0x6000000029c0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990be50;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x6000000029df = 0x0;
    *(uint8_t*)0x6000000029de = 0x0;
    *(uint8_t*)0x6000000029dd = 0x0;
    *(uint8_t*)0x6000000029dc = 0x0;
    *(uint8_t*)0x6000000029db = 0x0;
    *(uint8_t*)0x6000000029da = 0x0;
    *(uint8_t*)0x6000000029d9 = 0x0;
    *(uint8_t*)0x6000000029d8 = 0x0;
    *(uint8_t*)0x6000000029d7 = 0x0;
    *(uint8_t*)0x6000000029d6 = 0x0;
    *(uint8_t*)0x6000000029d5 = 0x0;
    *(uint8_t*)0x6000000029d4 = 0x0;
    *(uint8_t*)0x6000000029d3 = 0x0;
    *(uint8_t*)0x6000000029d2 = 0x0;
    *(uint8_t*)0x6000000029d1 = 0x0;
    *(uint128_t*)0x6000000029d0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x6000000029ef = 0x0;
    *(uint8_t*)0x6000000029ee = 0x0;
    *(uint8_t*)0x6000000029ed = 0x0;
    *(uint8_t*)0x6000000029ec = 0x0;
    *(uint8_t*)0x6000000029eb = 0x0;
    *(uint8_t*)0x6000000029ea = 0x0;
    *(uint8_t*)0x6000000029e9 = 0x0;
    *(uint8_t*)0x6000000029e8 = 0x0;
    *(uint8_t*)0x6000000029e7 = 0x0;
    *(uint8_t*)0x6000000029e6 = 0x0;
    *(uint8_t*)0x6000000029e5 = 0x0;
    *(uint8_t*)0x6000000029e4 = 0x0;
    *(uint8_t*)0x6000000029e3 = 0x0;
    *(uint8_t*)0x6000000029e2 = 0x0;
    *(uint8_t*)0x6000000029e1 = 0x0;
    *(uint128_t*)0x6000000029e0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x6000000029ff = 0x0;
    *(uint8_t*)0x6000000029fe = 0x0;
    *(uint8_t*)0x6000000029fd = 0x0;
    *(uint8_t*)0x6000000029fc = 0x0;
    *(uint8_t*)0x6000000029fb = 0x0;
    *(uint8_t*)0x6000000029fa = 0x0;
    *(uint8_t*)0x6000000029f9 = 0x0;
    *(uint8_t*)0x6000000029f8 = 0x0;
    *(uint8_t*)0x6000000029f7 = 0x0;
    *(uint8_t*)0x6000000029f6 = 0x0;
    *(uint8_t*)0x6000000029f5 = 0x0;
    *(uint8_t*)0x6000000029f4 = 0x0;
    *(uint8_t*)0x6000000029f3 = 0x0;
    *(uint8_t*)0x6000000029f2 = 0x0;
    *(uint8_t*)0x6000000029f1 = 0x0;
    *(uint128_t*)0x6000000029f0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000002a0f = 0x0;
    *(uint8_t*)0x600000002a0e = 0x0;
    *(uint8_t*)0x600000002a0d = 0x0;
    *(uint8_t*)0x600000002a0c = 0x0;
    *(uint8_t*)0x600000002a0b = 0x0;
    *(uint8_t*)0x600000002a0a = 0x0;
    *(uint8_t*)0x600000002a09 = 0x0;
    *(uint8_t*)0x600000002a08 = 0x0;
    *(uint8_t*)0x600000002a07 = 0x0;
    *(uint8_t*)0x600000002a06 = 0x0;
    *(uint8_t*)0x600000002a05 = 0x0;
    *(uint8_t*)0x600000002a04 = 0x0;
    *(uint8_t*)0x600000002a03 = 0x0;
    *(uint8_t*)0x600000002a02 = 0x0;
    *(uint8_t*)0x600000002a01 = 0x0;
    *(uint128_t*)0x600000002a00 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000002a1f = 0x0;
    *(uint8_t*)0x600000002a1e = 0x0;
    *(uint8_t*)0x600000002a1d = 0x0;
    *(uint8_t*)0x600000002a1c = 0x0;
    *(uint8_t*)0x600000002a1b = 0x0;
    *(uint8_t*)0x600000002a1a = 0x0;
    *(uint8_t*)0x600000002a19 = 0x0;
    *(uint8_t*)0x600000002a18 = 0x0;
    *(uint8_t*)0x600000002a17 = 0x0;
    *(uint8_t*)0x600000002a16 = 0x0;
    *(uint8_t*)0x600000002a15 = 0x0;
    *(uint8_t*)0x600000002a14 = 0x0;
    *(uint8_t*)0x600000002a13 = 0x0;
    *(uint8_t*)0x600000002a12 = 0x0;
    *(uint8_t*)0x600000002a11 = 0x0;
    *(uint128_t*)0x600000002a10 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000002a2f = 0x0;
    *(uint8_t*)0x600000002a2e = 0x0;
    *(uint8_t*)0x600000002a2d = 0x0;
    *(uint8_t*)0x600000002a2c = 0x0;
    *(uint8_t*)0x600000002a2b = 0x0;
    *(uint8_t*)0x600000002a2a = 0x0;
    *(uint8_t*)0x600000002a29 = 0x0;
    *(uint8_t*)0x600000002a28 = 0x0;
    *(uint8_t*)0x600000002a27 = 0x0;
    *(uint8_t*)0x600000002a26 = 0x0;
    *(uint8_t*)0x600000002a25 = 0x0;
    *(uint8_t*)0x600000002a24 = 0x0;
    *(uint8_t*)0x600000002a23 = 0x0;
    *(uint8_t*)0x600000002a22 = 0x0;
    *(uint8_t*)0x600000002a21 = 0x0;
    *(uint128_t*)0x600000002a20 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000002a3f = 0x0;
    *(uint8_t*)0x600000002a3e = 0x0;
    *(uint8_t*)0x600000002a3d = 0x0;
    *(uint8_t*)0x600000002a3c = 0x0;
    *(uint8_t*)0x600000002a3b = 0x0;
    *(uint8_t*)0x600000002a3a = 0x0;
    *(uint8_t*)0x600000002a39 = 0x0;
    *(uint8_t*)0x600000002a38 = 0x0;
    *(uint8_t*)0x600000002a37 = 0x0;
    *(uint8_t*)0x600000002a36 = 0x0;
    *(uint8_t*)0x600000002a35 = 0x0;
    *(uint8_t*)0x600000002a34 = 0x0;
    *(uint8_t*)0x600000002a33 = 0x0;
    *(uint8_t*)0x600000002a32 = 0x0;
    *(uint8_t*)0x600000002a31 = 0x0;
    *(uint128_t*)0x600000002a30 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000002a4f = 0x0;
    *(uint8_t*)0x600000002a4e = 0x0;
    *(uint8_t*)0x600000002a4d = 0x0;
    *(uint8_t*)0x600000002a4c = 0x0;
    *(uint8_t*)0x600000002a4b = 0x0;
    *(uint8_t*)0x600000002a4a = 0x0;
    *(uint8_t*)0x600000002a49 = 0x0;
    *(uint8_t*)0x600000002a48 = 0x0;
    *(uint8_t*)0x600000002a47 = 0x0;
    *(uint8_t*)0x600000002a46 = 0x0;
    *(uint8_t*)0x600000002a45 = 0x0;
    *(uint8_t*)0x600000002a44 = 0x0;
    *(uint8_t*)0x600000002a43 = 0x0;
    *(uint8_t*)0x600000002a42 = 0x0;
    *(uint8_t*)0x600000002a41 = 0x0;
    *(uint128_t*)0x600000002a40 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990bdd0;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000002a5f = 0x0;
    *(uint8_t*)0x600000002a5e = 0x0;
    *(uint8_t*)0x600000002a5d = 0x0;
    *(uint8_t*)0x600000002a5c = 0x0;
    *(uint8_t*)0x600000002a5b = 0x0;
    *(uint8_t*)0x600000002a5a = 0x0;
    *(uint8_t*)0x600000002a59 = 0x0;
    *(uint8_t*)0x600000002a58 = 0x0;
    *(uint8_t*)0x600000002a57 = 0x0;
    *(uint8_t*)0x600000002a56 = 0x0;
    *(uint8_t*)0x600000002a55 = 0x0;
    *(uint8_t*)0x600000002a54 = 0x0;
    *(uint8_t*)0x600000002a53 = 0x0;
    *(uint8_t*)0x600000002a52 = 0x0;
    *(uint8_t*)0x600000002a51 = 0x0;
    *(uint128_t*)0x600000002a50 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000002a6f = 0x0;
    *(uint8_t*)0x600000002a6e = 0x0;
    *(uint8_t*)0x600000002a6d = 0x0;
    *(uint8_t*)0x600000002a6c = 0x0;
    *(uint8_t*)0x600000002a6b = 0x0;
    *(uint8_t*)0x600000002a6a = 0x0;
    *(uint8_t*)0x600000002a69 = 0x0;
    *(uint8_t*)0x600000002a68 = 0x0;
    *(uint8_t*)0x600000002a67 = 0x0;
    *(uint8_t*)0x600000002a66 = 0x0;
    *(uint8_t*)0x600000002a65 = 0x0;
    *(uint8_t*)0x600000002a64 = 0x0;
    *(uint8_t*)0x600000002a63 = 0x0;
    *(uint8_t*)0x600000002a62 = 0x0;
    *(uint8_t*)0x600000002a61 = 0x0;
    *(uint128_t*)0x600000002a60 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000002a7f = 0x0;
    *(uint8_t*)0x600000002a7e = 0x0;
    *(uint8_t*)0x600000002a7d = 0x0;
    *(uint8_t*)0x600000002a7c = 0x0;
    *(uint8_t*)0x600000002a7b = 0x0;
    *(uint8_t*)0x600000002a7a = 0x0;
    *(uint8_t*)0x600000002a79 = 0x0;
    *(uint8_t*)0x600000002a78 = 0x0;
    *(uint8_t*)0x600000002a77 = 0x0;
    *(uint8_t*)0x600000002a76 = 0x0;
    *(uint8_t*)0x600000002a75 = 0x0;
    *(uint8_t*)0x600000002a74 = 0x0;
    *(uint8_t*)0x600000002a73 = 0x0;
    *(uint8_t*)0x600000002a72 = 0x0;
    *(uint8_t*)0x600000002a71 = 0x0;
    *(uint128_t*)0x600000002a70 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000002a8f = 0x0;
    *(uint8_t*)0x600000002a8e = 0x0;
    *(uint8_t*)0x600000002a8d = 0x0;
    *(uint8_t*)0x600000002a8c = 0x0;
    *(uint8_t*)0x600000002a8b = 0x0;
    *(uint8_t*)0x600000002a8a = 0x0;
    *(uint8_t*)0x600000002a89 = 0x0;
    *(uint8_t*)0x600000002a88 = 0x0;
    *(uint8_t*)0x600000002a87 = 0x0;
    *(uint8_t*)0x600000002a86 = 0x0;
    *(uint8_t*)0x600000002a85 = 0x0;
    *(uint8_t*)0x600000002a84 = 0x0;
    *(uint8_t*)0x600000002a83 = 0x0;
    *(uint8_t*)0x600000002a82 = 0x0;
    *(uint8_t*)0x600000002a81 = 0x0;
    *(uint128_t*)0x600000002a80 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000002a9f = 0x0;
    *(uint8_t*)0x600000002a9e = 0x0;
    *(uint8_t*)0x600000002a9d = 0x0;
    *(uint8_t*)0x600000002a9c = 0x0;
    *(uint8_t*)0x600000002a9b = 0x0;
    *(uint8_t*)0x600000002a9a = 0x0;
    *(uint8_t*)0x600000002a99 = 0x0;
    *(uint8_t*)0x600000002a98 = 0x0;
    *(uint8_t*)0x600000002a97 = 0x0;
    *(uint8_t*)0x600000002a96 = 0x0;
    *(uint8_t*)0x600000002a95 = 0x0;
    *(uint8_t*)0x600000002a94 = 0x0;
    *(uint8_t*)0x600000002a93 = 0x0;
    *(uint8_t*)0x600000002a92 = 0x0;
    *(uint8_t*)0x600000002a91 = 0x0;
    *(uint128_t*)0x600000002a90 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000002aaf = 0x0;
    *(uint8_t*)0x600000002aae = 0x0;
    *(uint8_t*)0x600000002aad = 0x0;
    *(uint8_t*)0x600000002aac = 0x0;
    *(uint8_t*)0x600000002aab = 0x0;
    *(uint8_t*)0x600000002aaa = 0x0;
    *(uint8_t*)0x600000002aa9 = 0x0;
    *(uint8_t*)0x600000002aa8 = 0x0;
    *(uint8_t*)0x600000002aa7 = 0x0;
    *(uint8_t*)0x600000002aa6 = 0x0;
    *(uint8_t*)0x600000002aa5 = 0x0;
    *(uint8_t*)0x600000002aa4 = 0x0;
    *(uint8_t*)0x600000002aa3 = 0x0;
    *(uint8_t*)0x600000002aa2 = 0x0;
    *(uint8_t*)0x600000002aa1 = 0x0;
    *(uint128_t*)0x600000002aa0 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000002abf = 0x0;
    *(uint8_t*)0x600000002abe = 0x0;
    *(uint8_t*)0x600000002abd = 0x0;
    *(uint8_t*)0x600000002abc = 0x0;
    *(uint8_t*)0x600000002abb = 0x0;
    *(uint8_t*)0x600000002aba = 0x0;
    *(uint8_t*)0x600000002ab9 = 0x0;
    *(uint8_t*)0x600000002ab8 = 0x0;
    *(uint8_t*)0x600000002ab7 = 0x0;
    *(uint8_t*)0x600000002ab6 = 0x0;
    *(uint8_t*)0x600000002ab5 = 0x0;
    *(uint8_t*)0x600000002ab4 = 0x0;
    *(uint8_t*)0x600000002ab3 = 0x0;
    *(uint8_t*)0x600000002ab2 = 0x0;
    *(uint8_t*)0x600000002ab1 = 0x0;
    *(uint128_t*)0x600000002ab0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000002acf = 0x0;
    *(uint8_t*)0x600000002ace = 0x0;
    *(uint8_t*)0x600000002acd = 0x0;
    *(uint8_t*)0x600000002acc = 0x0;
    *(uint8_t*)0x600000002acb = 0x0;
    *(uint8_t*)0x600000002aca = 0x0;
    *(uint8_t*)0x600000002ac9 = 0x0;
    *(uint8_t*)0x600000002ac8 = 0x0;
    *(uint8_t*)0x600000002ac7 = 0x0;
    *(uint8_t*)0x600000002ac6 = 0x0;
    *(uint8_t*)0x600000002ac5 = 0x0;
    *(uint8_t*)0x600000002ac4 = 0x0;
    *(uint8_t*)0x600000002ac3 = 0x0;
    *(uint8_t*)0x600000002ac2 = 0x0;
    *(uint8_t*)0x600000002ac1 = 0x0;
    *(uint128_t*)0x600000002ac0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990bd50;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000002adf = 0x0;
    *(uint8_t*)0x600000002ade = 0x0;
    *(uint8_t*)0x600000002add = 0x0;
    *(uint8_t*)0x600000002adc = 0x0;
    *(uint8_t*)0x600000002adb = 0x0;
    *(uint8_t*)0x600000002ada = 0x0;
    *(uint8_t*)0x600000002ad9 = 0x0;
    *(uint8_t*)0x600000002ad8 = 0x0;
    *(uint8_t*)0x600000002ad7 = 0x0;
    *(uint8_t*)0x600000002ad6 = 0x0;
    *(uint8_t*)0x600000002ad5 = 0x0;
    *(uint8_t*)0x600000002ad4 = 0x0;
    *(uint8_t*)0x600000002ad3 = 0x0;
    *(uint8_t*)0x600000002ad2 = 0x0;
    *(uint8_t*)0x600000002ad1 = 0x0;
    *(uint128_t*)0x600000002ad0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000002aef = 0x0;
    *(uint8_t*)0x600000002aee = 0x0;
    *(uint8_t*)0x600000002aed = 0x0;
    *(uint8_t*)0x600000002aec = 0x0;
    *(uint8_t*)0x600000002aeb = 0x0;
    *(uint8_t*)0x600000002aea = 0x0;
    *(uint8_t*)0x600000002ae9 = 0x0;
    *(uint8_t*)0x600000002ae8 = 0x0;
    *(uint8_t*)0x600000002ae7 = 0x0;
    *(uint8_t*)0x600000002ae6 = 0x0;
    *(uint8_t*)0x600000002ae5 = 0x0;
    *(uint8_t*)0x600000002ae4 = 0x0;
    *(uint8_t*)0x600000002ae3 = 0x0;
    *(uint8_t*)0x600000002ae2 = 0x0;
    *(uint8_t*)0x600000002ae1 = 0x0;
    *(uint128_t*)0x600000002ae0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000002aff = 0x0;
    *(uint8_t*)0x600000002afe = 0x0;
    *(uint8_t*)0x600000002afd = 0x0;
    *(uint8_t*)0x600000002afc = 0x0;
    *(uint8_t*)0x600000002afb = 0x0;
    *(uint8_t*)0x600000002afa = 0x0;
    *(uint8_t*)0x600000002af9 = 0x0;
    *(uint8_t*)0x600000002af8 = 0x0;
    *(uint8_t*)0x600000002af7 = 0x0;
    *(uint8_t*)0x600000002af6 = 0x0;
    *(uint8_t*)0x600000002af5 = 0x0;
    *(uint8_t*)0x600000002af4 = 0x0;
    *(uint8_t*)0x600000002af3 = 0x0;
    *(uint8_t*)0x600000002af2 = 0x0;
    *(uint8_t*)0x600000002af1 = 0x0;
    *(uint128_t*)0x600000002af0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000002b0f = 0x0;
    *(uint8_t*)0x600000002b0e = 0x0;
    *(uint8_t*)0x600000002b0d = 0x0;
    *(uint8_t*)0x600000002b0c = 0x0;
    *(uint8_t*)0x600000002b0b = 0x0;
    *(uint8_t*)0x600000002b0a = 0x0;
    *(uint8_t*)0x600000002b09 = 0x0;
    *(uint8_t*)0x600000002b08 = 0x0;
    *(uint8_t*)0x600000002b07 = 0x0;
    *(uint8_t*)0x600000002b06 = 0x0;
    *(uint8_t*)0x600000002b05 = 0x0;
    *(uint8_t*)0x600000002b04 = 0x0;
    *(uint8_t*)0x600000002b03 = 0x0;
    *(uint8_t*)0x600000002b02 = 0x0;
    *(uint8_t*)0x600000002b01 = 0x0;
    *(uint128_t*)0x600000002b00 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000002b1f = 0x0;
    *(uint8_t*)0x600000002b1e = 0x0;
    *(uint8_t*)0x600000002b1d = 0x0;
    *(uint8_t*)0x600000002b1c = 0x0;
    *(uint8_t*)0x600000002b1b = 0x0;
    *(uint8_t*)0x600000002b1a = 0x0;
    *(uint8_t*)0x600000002b19 = 0x0;
    *(uint8_t*)0x600000002b18 = 0x0;
    *(uint8_t*)0x600000002b17 = 0x0;
    *(uint8_t*)0x600000002b16 = 0x0;
    *(uint8_t*)0x600000002b15 = 0x0;
    *(uint8_t*)0x600000002b14 = 0x0;
    *(uint8_t*)0x600000002b13 = 0x0;
    *(uint8_t*)0x600000002b12 = 0x0;
    *(uint8_t*)0x600000002b11 = 0x0;
    *(uint128_t*)0x600000002b10 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000002b2f = 0x0;
    *(uint8_t*)0x600000002b2e = 0x0;
    *(uint8_t*)0x600000002b2d = 0x0;
    *(uint8_t*)0x600000002b2c = 0x0;
    *(uint8_t*)0x600000002b2b = 0x0;
    *(uint8_t*)0x600000002b2a = 0x0;
    *(uint8_t*)0x600000002b29 = 0x0;
    *(uint8_t*)0x600000002b28 = 0x0;
    *(uint8_t*)0x600000002b27 = 0x0;
    *(uint8_t*)0x600000002b26 = 0x0;
    *(uint8_t*)0x600000002b25 = 0x0;
    *(uint8_t*)0x600000002b24 = 0x0;
    *(uint8_t*)0x600000002b23 = 0x0;
    *(uint8_t*)0x600000002b22 = 0x0;
    *(uint8_t*)0x600000002b21 = 0x0;
    *(uint128_t*)0x600000002b20 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000002b3f = 0x0;
    *(uint8_t*)0x600000002b3e = 0x0;
    *(uint8_t*)0x600000002b3d = 0x0;
    *(uint8_t*)0x600000002b3c = 0x0;
    *(uint8_t*)0x600000002b3b = 0x0;
    *(uint8_t*)0x600000002b3a = 0x0;
    *(uint8_t*)0x600000002b39 = 0x0;
    *(uint8_t*)0x600000002b38 = 0x0;
    *(uint8_t*)0x600000002b37 = 0x0;
    *(uint8_t*)0x600000002b36 = 0x0;
    *(uint8_t*)0x600000002b35 = 0x0;
    *(uint8_t*)0x600000002b34 = 0x0;
    *(uint8_t*)0x600000002b33 = 0x0;
    *(uint8_t*)0x600000002b32 = 0x0;
    *(uint8_t*)0x600000002b31 = 0x0;
    *(uint128_t*)0x600000002b30 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000002b4f = 0x0;
    *(uint8_t*)0x600000002b4e = 0x0;
    *(uint8_t*)0x600000002b4d = 0x0;
    *(uint8_t*)0x600000002b4c = 0x0;
    *(uint8_t*)0x600000002b4b = 0x0;
    *(uint8_t*)0x600000002b4a = 0x0;
    *(uint8_t*)0x600000002b49 = 0x0;
    *(uint8_t*)0x600000002b48 = 0x0;
    *(uint8_t*)0x600000002b47 = 0x0;
    *(uint8_t*)0x600000002b46 = 0x0;
    *(uint8_t*)0x600000002b45 = 0x0;
    *(uint8_t*)0x600000002b44 = 0x0;
    *(uint8_t*)0x600000002b43 = 0x0;
    *(uint8_t*)0x600000002b42 = 0x0;
    *(uint8_t*)0x600000002b41 = 0x0;
    *(uint128_t*)0x600000002b40 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990bcd0;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000002b5f = 0x0;
    *(uint8_t*)0x600000002b5e = 0x0;
    *(uint8_t*)0x600000002b5d = 0x0;
    *(uint8_t*)0x600000002b5c = 0x0;
    *(uint8_t*)0x600000002b5b = 0x0;
    *(uint8_t*)0x600000002b5a = 0x0;
    *(uint8_t*)0x600000002b59 = 0x0;
    *(uint8_t*)0x600000002b58 = 0x0;
    *(uint8_t*)0x600000002b57 = 0x0;
    *(uint8_t*)0x600000002b56 = 0x0;
    *(uint8_t*)0x600000002b55 = 0x0;
    *(uint8_t*)0x600000002b54 = 0x0;
    *(uint8_t*)0x600000002b53 = 0x0;
    *(uint8_t*)0x600000002b52 = 0x0;
    *(uint8_t*)0x600000002b51 = 0x0;
    *(uint128_t*)0x600000002b50 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000002b6f = 0x0;
    *(uint8_t*)0x600000002b6e = 0x0;
    *(uint8_t*)0x600000002b6d = 0x0;
    *(uint8_t*)0x600000002b6c = 0x0;
    *(uint8_t*)0x600000002b6b = 0x0;
    *(uint8_t*)0x600000002b6a = 0x0;
    *(uint8_t*)0x600000002b69 = 0x0;
    *(uint8_t*)0x600000002b68 = 0x0;
    *(uint8_t*)0x600000002b67 = 0x0;
    *(uint8_t*)0x600000002b66 = 0x0;
    *(uint8_t*)0x600000002b65 = 0x0;
    *(uint8_t*)0x600000002b64 = 0x0;
    *(uint8_t*)0x600000002b63 = 0x0;
    *(uint8_t*)0x600000002b62 = 0x0;
    *(uint8_t*)0x600000002b61 = 0x0;
    *(uint128_t*)0x600000002b60 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000002b7f = 0x0;
    *(uint8_t*)0x600000002b7e = 0x0;
    *(uint8_t*)0x600000002b7d = 0x0;
    *(uint8_t*)0x600000002b7c = 0x0;
    *(uint8_t*)0x600000002b7b = 0x0;
    *(uint8_t*)0x600000002b7a = 0x0;
    *(uint8_t*)0x600000002b79 = 0x0;
    *(uint8_t*)0x600000002b78 = 0x0;
    *(uint8_t*)0x600000002b77 = 0x0;
    *(uint8_t*)0x600000002b76 = 0x0;
    *(uint8_t*)0x600000002b75 = 0x0;
    *(uint8_t*)0x600000002b74 = 0x0;
    *(uint8_t*)0x600000002b73 = 0x0;
    *(uint8_t*)0x600000002b72 = 0x0;
    *(uint8_t*)0x600000002b71 = 0x0;
    *(uint128_t*)0x600000002b70 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000002b8f = 0x0;
    *(uint8_t*)0x600000002b8e = 0x0;
    *(uint8_t*)0x600000002b8d = 0x0;
    *(uint8_t*)0x600000002b8c = 0x0;
    *(uint8_t*)0x600000002b8b = 0x0;
    *(uint8_t*)0x600000002b8a = 0x0;
    *(uint8_t*)0x600000002b89 = 0x0;
    *(uint8_t*)0x600000002b88 = 0x0;
    *(uint8_t*)0x600000002b87 = 0x0;
    *(uint8_t*)0x600000002b86 = 0x0;
    *(uint8_t*)0x600000002b85 = 0x0;
    *(uint8_t*)0x600000002b84 = 0x0;
    *(uint8_t*)0x600000002b83 = 0x0;
    *(uint8_t*)0x600000002b82 = 0x0;
    *(uint8_t*)0x600000002b81 = 0x0;
    *(uint128_t*)0x600000002b80 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000002b9f = 0x0;
    *(uint8_t*)0x600000002b9e = 0x0;
    *(uint8_t*)0x600000002b9d = 0x0;
    *(uint8_t*)0x600000002b9c = 0x0;
    *(uint8_t*)0x600000002b9b = 0x0;
    *(uint8_t*)0x600000002b9a = 0x0;
    *(uint8_t*)0x600000002b99 = 0x0;
    *(uint8_t*)0x600000002b98 = 0x0;
    *(uint8_t*)0x600000002b97 = 0x0;
    *(uint8_t*)0x600000002b96 = 0x0;
    *(uint8_t*)0x600000002b95 = 0x0;
    *(uint8_t*)0x600000002b94 = 0x0;
    *(uint8_t*)0x600000002b93 = 0x0;
    *(uint8_t*)0x600000002b92 = 0x0;
    *(uint8_t*)0x600000002b91 = 0x0;
    *(uint128_t*)0x600000002b90 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000002baf = 0x0;
    *(uint8_t*)0x600000002bae = 0x0;
    *(uint8_t*)0x600000002bad = 0x0;
    *(uint8_t*)0x600000002bac = 0x0;
    *(uint8_t*)0x600000002bab = 0x0;
    *(uint8_t*)0x600000002baa = 0x0;
    *(uint8_t*)0x600000002ba9 = 0x0;
    *(uint8_t*)0x600000002ba8 = 0x0;
    *(uint8_t*)0x600000002ba7 = 0x0;
    *(uint8_t*)0x600000002ba6 = 0x0;
    *(uint8_t*)0x600000002ba5 = 0x0;
    *(uint8_t*)0x600000002ba4 = 0x0;
    *(uint8_t*)0x600000002ba3 = 0x0;
    *(uint8_t*)0x600000002ba2 = 0x0;
    *(uint8_t*)0x600000002ba1 = 0x0;
    *(uint128_t*)0x600000002ba0 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000002bbf = 0x0;
    *(uint8_t*)0x600000002bbe = 0x0;
    *(uint8_t*)0x600000002bbd = 0x0;
    *(uint8_t*)0x600000002bbc = 0x0;
    *(uint8_t*)0x600000002bbb = 0x0;
    *(uint8_t*)0x600000002bba = 0x0;
    *(uint8_t*)0x600000002bb9 = 0x0;
    *(uint8_t*)0x600000002bb8 = 0x0;
    *(uint8_t*)0x600000002bb7 = 0x0;
    *(uint8_t*)0x600000002bb6 = 0x0;
    *(uint8_t*)0x600000002bb5 = 0x0;
    *(uint8_t*)0x600000002bb4 = 0x0;
    *(uint8_t*)0x600000002bb3 = 0x0;
    *(uint8_t*)0x600000002bb2 = 0x0;
    *(uint8_t*)0x600000002bb1 = 0x0;
    *(uint128_t*)0x600000002bb0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000002bcf = 0x0;
    *(uint8_t*)0x600000002bce = 0x0;
    *(uint8_t*)0x600000002bcd = 0x0;
    *(uint8_t*)0x600000002bcc = 0x0;
    *(uint8_t*)0x600000002bcb = 0x0;
    *(uint8_t*)0x600000002bca = 0x0;
    *(uint8_t*)0x600000002bc9 = 0x0;
    *(uint8_t*)0x600000002bc8 = 0x0;
    *(uint8_t*)0x600000002bc7 = 0x0;
    *(uint8_t*)0x600000002bc6 = 0x0;
    *(uint8_t*)0x600000002bc5 = 0x0;
    *(uint8_t*)0x600000002bc4 = 0x0;
    *(uint8_t*)0x600000002bc3 = 0x0;
    *(uint8_t*)0x600000002bc2 = 0x0;
    *(uint8_t*)0x600000002bc1 = 0x0;
    *(uint128_t*)0x600000002bc0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990bc50;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000002bdf = 0x0;
    *(uint8_t*)0x600000002bde = 0x0;
    *(uint8_t*)0x600000002bdd = 0x0;
    *(uint8_t*)0x600000002bdc = 0x0;
    *(uint8_t*)0x600000002bdb = 0x0;
    *(uint8_t*)0x600000002bda = 0x0;
    *(uint8_t*)0x600000002bd9 = 0x0;
    *(uint8_t*)0x600000002bd8 = 0x0;
    *(uint8_t*)0x600000002bd7 = 0x0;
    *(uint8_t*)0x600000002bd6 = 0x0;
    *(uint8_t*)0x600000002bd5 = 0x0;
    *(uint8_t*)0x600000002bd4 = 0x0;
    *(uint8_t*)0x600000002bd3 = 0x0;
    *(uint8_t*)0x600000002bd2 = 0x0;
    *(uint8_t*)0x600000002bd1 = 0x0;
    *(uint128_t*)0x600000002bd0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000002bef = 0x0;
    *(uint8_t*)0x600000002bee = 0x0;
    *(uint8_t*)0x600000002bed = 0x0;
    *(uint8_t*)0x600000002bec = 0x0;
    *(uint8_t*)0x600000002beb = 0x0;
    *(uint8_t*)0x600000002bea = 0x0;
    *(uint8_t*)0x600000002be9 = 0x0;
    *(uint8_t*)0x600000002be8 = 0x0;
    *(uint8_t*)0x600000002be7 = 0x0;
    *(uint8_t*)0x600000002be6 = 0x0;
    *(uint8_t*)0x600000002be5 = 0x0;
    *(uint8_t*)0x600000002be4 = 0x0;
    *(uint8_t*)0x600000002be3 = 0x0;
    *(uint8_t*)0x600000002be2 = 0x0;
    *(uint8_t*)0x600000002be1 = 0x0;
    *(uint128_t*)0x600000002be0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000002bff = 0x0;
    *(uint8_t*)0x600000002bfe = 0x0;
    *(uint8_t*)0x600000002bfd = 0x0;
    *(uint8_t*)0x600000002bfc = 0x0;
    *(uint8_t*)0x600000002bfb = 0x0;
    *(uint8_t*)0x600000002bfa = 0x0;
    *(uint8_t*)0x600000002bf9 = 0x0;
    *(uint8_t*)0x600000002bf8 = 0x0;
    *(uint8_t*)0x600000002bf7 = 0x0;
    *(uint8_t*)0x600000002bf6 = 0x0;
    *(uint8_t*)0x600000002bf5 = 0x0;
    *(uint8_t*)0x600000002bf4 = 0x0;
    *(uint8_t*)0x600000002bf3 = 0x0;
    *(uint8_t*)0x600000002bf2 = 0x0;
    *(uint8_t*)0x600000002bf1 = 0x0;
    *(uint128_t*)0x600000002bf0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000002c0f = 0x0;
    *(uint8_t*)0x600000002c0e = 0x0;
    *(uint8_t*)0x600000002c0d = 0x0;
    *(uint8_t*)0x600000002c0c = 0x0;
    *(uint8_t*)0x600000002c0b = 0x0;
    *(uint8_t*)0x600000002c0a = 0x0;
    *(uint8_t*)0x600000002c09 = 0x0;
    *(uint8_t*)0x600000002c08 = 0x0;
    *(uint8_t*)0x600000002c07 = 0x0;
    *(uint8_t*)0x600000002c06 = 0x0;
    *(uint8_t*)0x600000002c05 = 0x0;
    *(uint8_t*)0x600000002c04 = 0x0;
    *(uint8_t*)0x600000002c03 = 0x0;
    *(uint8_t*)0x600000002c02 = 0x0;
    *(uint8_t*)0x600000002c01 = 0x0;
    *(uint128_t*)0x600000002c00 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000002c1f = 0x0;
    *(uint8_t*)0x600000002c1e = 0x0;
    *(uint8_t*)0x600000002c1d = 0x0;
    *(uint8_t*)0x600000002c1c = 0x0;
    *(uint8_t*)0x600000002c1b = 0x0;
    *(uint8_t*)0x600000002c1a = 0x0;
    *(uint8_t*)0x600000002c19 = 0x0;
    *(uint8_t*)0x600000002c18 = 0x0;
    *(uint8_t*)0x600000002c17 = 0x0;
    *(uint8_t*)0x600000002c16 = 0x0;
    *(uint8_t*)0x600000002c15 = 0x0;
    *(uint8_t*)0x600000002c14 = 0x0;
    *(uint8_t*)0x600000002c13 = 0x0;
    *(uint8_t*)0x600000002c12 = 0x0;
    *(uint8_t*)0x600000002c11 = 0x0;
    *(uint128_t*)0x600000002c10 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000002c2f = 0x0;
    *(uint8_t*)0x600000002c2e = 0x0;
    *(uint8_t*)0x600000002c2d = 0x0;
    *(uint8_t*)0x600000002c2c = 0x0;
    *(uint8_t*)0x600000002c2b = 0x0;
    *(uint8_t*)0x600000002c2a = 0x0;
    *(uint8_t*)0x600000002c29 = 0x0;
    *(uint8_t*)0x600000002c28 = 0x0;
    *(uint8_t*)0x600000002c27 = 0x0;
    *(uint8_t*)0x600000002c26 = 0x0;
    *(uint8_t*)0x600000002c25 = 0x0;
    *(uint8_t*)0x600000002c24 = 0x0;
    *(uint8_t*)0x600000002c23 = 0x0;
    *(uint8_t*)0x600000002c22 = 0x0;
    *(uint8_t*)0x600000002c21 = 0x0;
    *(uint128_t*)0x600000002c20 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000002c3f = 0x0;
    *(uint8_t*)0x600000002c3e = 0x0;
    *(uint8_t*)0x600000002c3d = 0x0;
    *(uint8_t*)0x600000002c3c = 0x0;
    *(uint8_t*)0x600000002c3b = 0x0;
    *(uint8_t*)0x600000002c3a = 0x0;
    *(uint8_t*)0x600000002c39 = 0x0;
    *(uint8_t*)0x600000002c38 = 0x0;
    *(uint8_t*)0x600000002c37 = 0x0;
    *(uint8_t*)0x600000002c36 = 0x0;
    *(uint8_t*)0x600000002c35 = 0x0;
    *(uint8_t*)0x600000002c34 = 0x0;
    *(uint8_t*)0x600000002c33 = 0x0;
    *(uint8_t*)0x600000002c32 = 0x0;
    *(uint8_t*)0x600000002c31 = 0x0;
    *(uint128_t*)0x600000002c30 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000002c4f = 0x0;
    *(uint8_t*)0x600000002c4e = 0x0;
    *(uint8_t*)0x600000002c4d = 0x0;
    *(uint8_t*)0x600000002c4c = 0x0;
    *(uint8_t*)0x600000002c4b = 0x0;
    *(uint8_t*)0x600000002c4a = 0x0;
    *(uint8_t*)0x600000002c49 = 0x0;
    *(uint8_t*)0x600000002c48 = 0x0;
    *(uint8_t*)0x600000002c47 = 0x0;
    *(uint8_t*)0x600000002c46 = 0x0;
    *(uint8_t*)0x600000002c45 = 0x0;
    *(uint8_t*)0x600000002c44 = 0x0;
    *(uint8_t*)0x600000002c43 = 0x0;
    *(uint8_t*)0x600000002c42 = 0x0;
    *(uint8_t*)0x600000002c41 = 0x0;
    *(uint128_t*)0x600000002c40 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990bbd0;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000002c5f = 0x0;
    *(uint8_t*)0x600000002c5e = 0x0;
    *(uint8_t*)0x600000002c5d = 0x0;
    *(uint8_t*)0x600000002c5c = 0x0;
    *(uint8_t*)0x600000002c5b = 0x0;
    *(uint8_t*)0x600000002c5a = 0x0;
    *(uint8_t*)0x600000002c59 = 0x0;
    *(uint8_t*)0x600000002c58 = 0x0;
    *(uint8_t*)0x600000002c57 = 0x0;
    *(uint8_t*)0x600000002c56 = 0x0;
    *(uint8_t*)0x600000002c55 = 0x0;
    *(uint8_t*)0x600000002c54 = 0x0;
    *(uint8_t*)0x600000002c53 = 0x0;
    *(uint8_t*)0x600000002c52 = 0x0;
    *(uint8_t*)0x600000002c51 = 0x0;
    *(uint128_t*)0x600000002c50 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000002c6f = 0x0;
    *(uint8_t*)0x600000002c6e = 0x0;
    *(uint8_t*)0x600000002c6d = 0x0;
    *(uint8_t*)0x600000002c6c = 0x0;
    *(uint8_t*)0x600000002c6b = 0x0;
    *(uint8_t*)0x600000002c6a = 0x0;
    *(uint8_t*)0x600000002c69 = 0x0;
    *(uint8_t*)0x600000002c68 = 0x0;
    *(uint8_t*)0x600000002c67 = 0x0;
    *(uint8_t*)0x600000002c66 = 0x0;
    *(uint8_t*)0x600000002c65 = 0x0;
    *(uint8_t*)0x600000002c64 = 0x0;
    *(uint8_t*)0x600000002c63 = 0x0;
    *(uint8_t*)0x600000002c62 = 0x0;
    *(uint8_t*)0x600000002c61 = 0x0;
    *(uint128_t*)0x600000002c60 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000002c7f = 0x0;
    *(uint8_t*)0x600000002c7e = 0x0;
    *(uint8_t*)0x600000002c7d = 0x0;
    *(uint8_t*)0x600000002c7c = 0x0;
    *(uint8_t*)0x600000002c7b = 0x0;
    *(uint8_t*)0x600000002c7a = 0x0;
    *(uint8_t*)0x600000002c79 = 0x0;
    *(uint8_t*)0x600000002c78 = 0x0;
    *(uint8_t*)0x600000002c77 = 0x0;
    *(uint8_t*)0x600000002c76 = 0x0;
    *(uint8_t*)0x600000002c75 = 0x0;
    *(uint8_t*)0x600000002c74 = 0x0;
    *(uint8_t*)0x600000002c73 = 0x0;
    *(uint8_t*)0x600000002c72 = 0x0;
    *(uint8_t*)0x600000002c71 = 0x0;
    *(uint128_t*)0x600000002c70 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000002c8f = 0x0;
    *(uint8_t*)0x600000002c8e = 0x0;
    *(uint8_t*)0x600000002c8d = 0x0;
    *(uint8_t*)0x600000002c8c = 0x0;
    *(uint8_t*)0x600000002c8b = 0x0;
    *(uint8_t*)0x600000002c8a = 0x0;
    *(uint8_t*)0x600000002c89 = 0x0;
    *(uint8_t*)0x600000002c88 = 0x0;
    *(uint8_t*)0x600000002c87 = 0x0;
    *(uint8_t*)0x600000002c86 = 0x0;
    *(uint8_t*)0x600000002c85 = 0x0;
    *(uint8_t*)0x600000002c84 = 0x0;
    *(uint8_t*)0x600000002c83 = 0x0;
    *(uint8_t*)0x600000002c82 = 0x0;
    *(uint8_t*)0x600000002c81 = 0x0;
    *(uint128_t*)0x600000002c80 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000002c9f = 0x0;
    *(uint8_t*)0x600000002c9e = 0x0;
    *(uint8_t*)0x600000002c9d = 0x0;
    *(uint8_t*)0x600000002c9c = 0x0;
    *(uint8_t*)0x600000002c9b = 0x0;
    *(uint8_t*)0x600000002c9a = 0x0;
    *(uint8_t*)0x600000002c99 = 0x0;
    *(uint8_t*)0x600000002c98 = 0x0;
    *(uint8_t*)0x600000002c97 = 0x0;
    *(uint8_t*)0x600000002c96 = 0x0;
    *(uint8_t*)0x600000002c95 = 0x0;
    *(uint8_t*)0x600000002c94 = 0x0;
    *(uint8_t*)0x600000002c93 = 0x0;
    *(uint8_t*)0x600000002c92 = 0x0;
    *(uint8_t*)0x600000002c91 = 0x0;
    *(uint128_t*)0x600000002c90 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000002caf = 0x0;
    *(uint8_t*)0x600000002cae = 0x0;
    *(uint8_t*)0x600000002cad = 0x0;
    *(uint8_t*)0x600000002cac = 0x0;
    *(uint8_t*)0x600000002cab = 0x0;
    *(uint8_t*)0x600000002caa = 0x0;
    *(uint8_t*)0x600000002ca9 = 0x0;
    *(uint8_t*)0x600000002ca8 = 0x0;
    *(uint8_t*)0x600000002ca7 = 0x0;
    *(uint8_t*)0x600000002ca6 = 0x0;
    *(uint8_t*)0x600000002ca5 = 0x0;
    *(uint8_t*)0x600000002ca4 = 0x0;
    *(uint8_t*)0x600000002ca3 = 0x0;
    *(uint8_t*)0x600000002ca2 = 0x0;
    *(uint8_t*)0x600000002ca1 = 0x0;
    *(uint128_t*)0x600000002ca0 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000002cbf = 0x0;
    *(uint8_t*)0x600000002cbe = 0x0;
    *(uint8_t*)0x600000002cbd = 0x0;
    *(uint8_t*)0x600000002cbc = 0x0;
    *(uint8_t*)0x600000002cbb = 0x0;
    *(uint8_t*)0x600000002cba = 0x0;
    *(uint8_t*)0x600000002cb9 = 0x0;
    *(uint8_t*)0x600000002cb8 = 0x0;
    *(uint8_t*)0x600000002cb7 = 0x0;
    *(uint8_t*)0x600000002cb6 = 0x0;
    *(uint8_t*)0x600000002cb5 = 0x0;
    *(uint8_t*)0x600000002cb4 = 0x0;
    *(uint8_t*)0x600000002cb3 = 0x0;
    *(uint8_t*)0x600000002cb2 = 0x0;
    *(uint8_t*)0x600000002cb1 = 0x0;
    *(uint128_t*)0x600000002cb0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000002ccf = 0x0;
    *(uint8_t*)0x600000002cce = 0x0;
    *(uint8_t*)0x600000002ccd = 0x0;
    *(uint8_t*)0x600000002ccc = 0x0;
    *(uint8_t*)0x600000002ccb = 0x0;
    *(uint8_t*)0x600000002cca = 0x0;
    *(uint8_t*)0x600000002cc9 = 0x0;
    *(uint8_t*)0x600000002cc8 = 0x0;
    *(uint8_t*)0x600000002cc7 = 0x0;
    *(uint8_t*)0x600000002cc6 = 0x0;
    *(uint8_t*)0x600000002cc5 = 0x0;
    *(uint8_t*)0x600000002cc4 = 0x0;
    *(uint8_t*)0x600000002cc3 = 0x0;
    *(uint8_t*)0x600000002cc2 = 0x0;
    *(uint8_t*)0x600000002cc1 = 0x0;
    *(uint128_t*)0x600000002cc0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990bb50;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000002cdf = 0x0;
    *(uint8_t*)0x600000002cde = 0x0;
    *(uint8_t*)0x600000002cdd = 0x0;
    *(uint8_t*)0x600000002cdc = 0x0;
    *(uint8_t*)0x600000002cdb = 0x0;
    *(uint8_t*)0x600000002cda = 0x0;
    *(uint8_t*)0x600000002cd9 = 0x0;
    *(uint8_t*)0x600000002cd8 = 0x0;
    *(uint8_t*)0x600000002cd7 = 0x0;
    *(uint8_t*)0x600000002cd6 = 0x0;
    *(uint8_t*)0x600000002cd5 = 0x0;
    *(uint8_t*)0x600000002cd4 = 0x0;
    *(uint8_t*)0x600000002cd3 = 0x0;
    *(uint8_t*)0x600000002cd2 = 0x0;
    *(uint8_t*)0x600000002cd1 = 0x0;
    *(uint128_t*)0x600000002cd0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000002cef = 0x0;
    *(uint8_t*)0x600000002cee = 0x0;
    *(uint8_t*)0x600000002ced = 0x0;
    *(uint8_t*)0x600000002cec = 0x0;
    *(uint8_t*)0x600000002ceb = 0x0;
    *(uint8_t*)0x600000002cea = 0x0;
    *(uint8_t*)0x600000002ce9 = 0x0;
    *(uint8_t*)0x600000002ce8 = 0x0;
    *(uint8_t*)0x600000002ce7 = 0x0;
    *(uint8_t*)0x600000002ce6 = 0x0;
    *(uint8_t*)0x600000002ce5 = 0x0;
    *(uint8_t*)0x600000002ce4 = 0x0;
    *(uint8_t*)0x600000002ce3 = 0x0;
    *(uint8_t*)0x600000002ce2 = 0x0;
    *(uint8_t*)0x600000002ce1 = 0x0;
    *(uint128_t*)0x600000002ce0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000002cff = 0x0;
    *(uint8_t*)0x600000002cfe = 0x0;
    *(uint8_t*)0x600000002cfd = 0x0;
    *(uint8_t*)0x600000002cfc = 0x0;
    *(uint8_t*)0x600000002cfb = 0x0;
    *(uint8_t*)0x600000002cfa = 0x0;
    *(uint8_t*)0x600000002cf9 = 0x0;
    *(uint8_t*)0x600000002cf8 = 0x0;
    *(uint8_t*)0x600000002cf7 = 0x0;
    *(uint8_t*)0x600000002cf6 = 0x0;
    *(uint8_t*)0x600000002cf5 = 0x0;
    *(uint8_t*)0x600000002cf4 = 0x0;
    *(uint8_t*)0x600000002cf3 = 0x0;
    *(uint8_t*)0x600000002cf2 = 0x0;
    *(uint8_t*)0x600000002cf1 = 0x0;
    *(uint128_t*)0x600000002cf0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000002d0f = 0x0;
    *(uint8_t*)0x600000002d0e = 0x0;
    *(uint8_t*)0x600000002d0d = 0x0;
    *(uint8_t*)0x600000002d0c = 0x0;
    *(uint8_t*)0x600000002d0b = 0x0;
    *(uint8_t*)0x600000002d0a = 0x0;
    *(uint8_t*)0x600000002d09 = 0x0;
    *(uint8_t*)0x600000002d08 = 0x0;
    *(uint8_t*)0x600000002d07 = 0x0;
    *(uint8_t*)0x600000002d06 = 0x0;
    *(uint8_t*)0x600000002d05 = 0x0;
    *(uint8_t*)0x600000002d04 = 0x0;
    *(uint8_t*)0x600000002d03 = 0x0;
    *(uint8_t*)0x600000002d02 = 0x0;
    *(uint8_t*)0x600000002d01 = 0x0;
    *(uint128_t*)0x600000002d00 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000002d1f = 0x0;
    *(uint8_t*)0x600000002d1e = 0x0;
    *(uint8_t*)0x600000002d1d = 0x0;
    *(uint8_t*)0x600000002d1c = 0x0;
    *(uint8_t*)0x600000002d1b = 0x0;
    *(uint8_t*)0x600000002d1a = 0x0;
    *(uint8_t*)0x600000002d19 = 0x0;
    *(uint8_t*)0x600000002d18 = 0x0;
    *(uint8_t*)0x600000002d17 = 0x0;
    *(uint8_t*)0x600000002d16 = 0x0;
    *(uint8_t*)0x600000002d15 = 0x0;
    *(uint8_t*)0x600000002d14 = 0x0;
    *(uint8_t*)0x600000002d13 = 0x0;
    *(uint8_t*)0x600000002d12 = 0x0;
    *(uint8_t*)0x600000002d11 = 0x0;
    *(uint128_t*)0x600000002d10 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000002d2f = 0x0;
    *(uint8_t*)0x600000002d2e = 0x0;
    *(uint8_t*)0x600000002d2d = 0x0;
    *(uint8_t*)0x600000002d2c = 0x0;
    *(uint8_t*)0x600000002d2b = 0x0;
    *(uint8_t*)0x600000002d2a = 0x0;
    *(uint8_t*)0x600000002d29 = 0x0;
    *(uint8_t*)0x600000002d28 = 0x0;
    *(uint8_t*)0x600000002d27 = 0x0;
    *(uint8_t*)0x600000002d26 = 0x0;
    *(uint8_t*)0x600000002d25 = 0x0;
    *(uint8_t*)0x600000002d24 = 0x0;
    *(uint8_t*)0x600000002d23 = 0x0;
    *(uint8_t*)0x600000002d22 = 0x0;
    *(uint8_t*)0x600000002d21 = 0x0;
    *(uint128_t*)0x600000002d20 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000002d3f = 0x0;
    *(uint8_t*)0x600000002d3e = 0x0;
    *(uint8_t*)0x600000002d3d = 0x0;
    *(uint8_t*)0x600000002d3c = 0x0;
    *(uint8_t*)0x600000002d3b = 0x0;
    *(uint8_t*)0x600000002d3a = 0x0;
    *(uint8_t*)0x600000002d39 = 0x0;
    *(uint8_t*)0x600000002d38 = 0x0;
    *(uint8_t*)0x600000002d37 = 0x0;
    *(uint8_t*)0x600000002d36 = 0x0;
    *(uint8_t*)0x600000002d35 = 0x0;
    *(uint8_t*)0x600000002d34 = 0x0;
    *(uint8_t*)0x600000002d33 = 0x0;
    *(uint8_t*)0x600000002d32 = 0x0;
    *(uint8_t*)0x600000002d31 = 0x0;
    *(uint128_t*)0x600000002d30 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000002d4f = 0x0;
    *(uint8_t*)0x600000002d4e = 0x0;
    *(uint8_t*)0x600000002d4d = 0x0;
    *(uint8_t*)0x600000002d4c = 0x0;
    *(uint8_t*)0x600000002d4b = 0x0;
    *(uint8_t*)0x600000002d4a = 0x0;
    *(uint8_t*)0x600000002d49 = 0x0;
    *(uint8_t*)0x600000002d48 = 0x0;
    *(uint8_t*)0x600000002d47 = 0x0;
    *(uint8_t*)0x600000002d46 = 0x0;
    *(uint8_t*)0x600000002d45 = 0x0;
    *(uint8_t*)0x600000002d44 = 0x0;
    *(uint8_t*)0x600000002d43 = 0x0;
    *(uint8_t*)0x600000002d42 = 0x0;
    *(uint8_t*)0x600000002d41 = 0x0;
    *(uint128_t*)0x600000002d40 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990bad0;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000002d5f = 0x0;
    *(uint8_t*)0x600000002d5e = 0x0;
    *(uint8_t*)0x600000002d5d = 0x0;
    *(uint8_t*)0x600000002d5c = 0x0;
    *(uint8_t*)0x600000002d5b = 0x0;
    *(uint8_t*)0x600000002d5a = 0x0;
    *(uint8_t*)0x600000002d59 = 0x0;
    *(uint8_t*)0x600000002d58 = 0x0;
    *(uint8_t*)0x600000002d57 = 0x0;
    *(uint8_t*)0x600000002d56 = 0x0;
    *(uint8_t*)0x600000002d55 = 0x0;
    *(uint8_t*)0x600000002d54 = 0x0;
    *(uint8_t*)0x600000002d53 = 0x0;
    *(uint8_t*)0x600000002d52 = 0x0;
    *(uint8_t*)0x600000002d51 = 0x0;
    *(uint128_t*)0x600000002d50 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000002d6f = 0x0;
    *(uint8_t*)0x600000002d6e = 0x0;
    *(uint8_t*)0x600000002d6d = 0x0;
    *(uint8_t*)0x600000002d6c = 0x0;
    *(uint8_t*)0x600000002d6b = 0x0;
    *(uint8_t*)0x600000002d6a = 0x0;
    *(uint8_t*)0x600000002d69 = 0x0;
    *(uint8_t*)0x600000002d68 = 0x0;
    *(uint8_t*)0x600000002d67 = 0x0;
    *(uint8_t*)0x600000002d66 = 0x0;
    *(uint8_t*)0x600000002d65 = 0x0;
    *(uint8_t*)0x600000002d64 = 0x0;
    *(uint8_t*)0x600000002d63 = 0x0;
    *(uint8_t*)0x600000002d62 = 0x0;
    *(uint8_t*)0x600000002d61 = 0x0;
    *(uint128_t*)0x600000002d60 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000002d7f = 0x0;
    *(uint8_t*)0x600000002d7e = 0x0;
    *(uint8_t*)0x600000002d7d = 0x0;
    *(uint8_t*)0x600000002d7c = 0x0;
    *(uint8_t*)0x600000002d7b = 0x0;
    *(uint8_t*)0x600000002d7a = 0x0;
    *(uint8_t*)0x600000002d79 = 0x0;
    *(uint8_t*)0x600000002d78 = 0x0;
    *(uint8_t*)0x600000002d77 = 0x0;
    *(uint8_t*)0x600000002d76 = 0x0;
    *(uint8_t*)0x600000002d75 = 0x0;
    *(uint8_t*)0x600000002d74 = 0x0;
    *(uint8_t*)0x600000002d73 = 0x0;
    *(uint8_t*)0x600000002d72 = 0x0;
    *(uint8_t*)0x600000002d71 = 0x0;
    *(uint128_t*)0x600000002d70 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000002d8f = 0x0;
    *(uint8_t*)0x600000002d8e = 0x0;
    *(uint8_t*)0x600000002d8d = 0x0;
    *(uint8_t*)0x600000002d8c = 0x0;
    *(uint8_t*)0x600000002d8b = 0x0;
    *(uint8_t*)0x600000002d8a = 0x0;
    *(uint8_t*)0x600000002d89 = 0x0;
    *(uint8_t*)0x600000002d88 = 0x0;
    *(uint8_t*)0x600000002d87 = 0x0;
    *(uint8_t*)0x600000002d86 = 0x0;
    *(uint8_t*)0x600000002d85 = 0x0;
    *(uint8_t*)0x600000002d84 = 0x0;
    *(uint8_t*)0x600000002d83 = 0x0;
    *(uint8_t*)0x600000002d82 = 0x0;
    *(uint8_t*)0x600000002d81 = 0x0;
    *(uint128_t*)0x600000002d80 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000002d9f = 0x0;
    *(uint8_t*)0x600000002d9e = 0x0;
    *(uint8_t*)0x600000002d9d = 0x0;
    *(uint8_t*)0x600000002d9c = 0x0;
    *(uint8_t*)0x600000002d9b = 0x0;
    *(uint8_t*)0x600000002d9a = 0x0;
    *(uint8_t*)0x600000002d99 = 0x0;
    *(uint8_t*)0x600000002d98 = 0x0;
    *(uint8_t*)0x600000002d97 = 0x0;
    *(uint8_t*)0x600000002d96 = 0x0;
    *(uint8_t*)0x600000002d95 = 0x0;
    *(uint8_t*)0x600000002d94 = 0x0;
    *(uint8_t*)0x600000002d93 = 0x0;
    *(uint8_t*)0x600000002d92 = 0x0;
    *(uint8_t*)0x600000002d91 = 0x0;
    *(uint128_t*)0x600000002d90 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000002daf = 0x0;
    *(uint8_t*)0x600000002dae = 0x0;
    *(uint8_t*)0x600000002dad = 0x0;
    *(uint8_t*)0x600000002dac = 0x0;
    *(uint8_t*)0x600000002dab = 0x0;
    *(uint8_t*)0x600000002daa = 0x0;
    *(uint8_t*)0x600000002da9 = 0x0;
    *(uint8_t*)0x600000002da8 = 0x0;
    *(uint8_t*)0x600000002da7 = 0x0;
    *(uint8_t*)0x600000002da6 = 0x0;
    *(uint8_t*)0x600000002da5 = 0x0;
    *(uint8_t*)0x600000002da4 = 0x0;
    *(uint8_t*)0x600000002da3 = 0x0;
    *(uint8_t*)0x600000002da2 = 0x0;
    *(uint8_t*)0x600000002da1 = 0x0;
    *(uint128_t*)0x600000002da0 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000002dbf = 0x0;
    *(uint8_t*)0x600000002dbe = 0x0;
    *(uint8_t*)0x600000002dbd = 0x0;
    *(uint8_t*)0x600000002dbc = 0x0;
    *(uint8_t*)0x600000002dbb = 0x0;
    *(uint8_t*)0x600000002dba = 0x0;
    *(uint8_t*)0x600000002db9 = 0x0;
    *(uint8_t*)0x600000002db8 = 0x0;
    *(uint8_t*)0x600000002db7 = 0x0;
    *(uint8_t*)0x600000002db6 = 0x0;
    *(uint8_t*)0x600000002db5 = 0x0;
    *(uint8_t*)0x600000002db4 = 0x0;
    *(uint8_t*)0x600000002db3 = 0x0;
    *(uint8_t*)0x600000002db2 = 0x0;
    *(uint8_t*)0x600000002db1 = 0x0;
    *(uint128_t*)0x600000002db0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000002dcf = 0x0;
    *(uint8_t*)0x600000002dce = 0x0;
    *(uint8_t*)0x600000002dcd = 0x0;
    *(uint8_t*)0x600000002dcc = 0x0;
    *(uint8_t*)0x600000002dcb = 0x0;
    *(uint8_t*)0x600000002dca = 0x0;
    *(uint8_t*)0x600000002dc9 = 0x0;
    *(uint8_t*)0x600000002dc8 = 0x0;
    *(uint8_t*)0x600000002dc7 = 0x0;
    *(uint8_t*)0x600000002dc6 = 0x0;
    *(uint8_t*)0x600000002dc5 = 0x0;
    *(uint8_t*)0x600000002dc4 = 0x0;
    *(uint8_t*)0x600000002dc3 = 0x0;
    *(uint8_t*)0x600000002dc2 = 0x0;
    *(uint8_t*)0x600000002dc1 = 0x0;
    *(uint128_t*)0x600000002dc0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990ba50;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000002ddf = 0x0;
    *(uint8_t*)0x600000002dde = 0x0;
    *(uint8_t*)0x600000002ddd = 0x0;
    *(uint8_t*)0x600000002ddc = 0x0;
    *(uint8_t*)0x600000002ddb = 0x0;
    *(uint8_t*)0x600000002dda = 0x0;
    *(uint8_t*)0x600000002dd9 = 0x0;
    *(uint8_t*)0x600000002dd8 = 0x0;
    *(uint8_t*)0x600000002dd7 = 0x0;
    *(uint8_t*)0x600000002dd6 = 0x0;
    *(uint8_t*)0x600000002dd5 = 0x0;
    *(uint8_t*)0x600000002dd4 = 0x0;
    *(uint8_t*)0x600000002dd3 = 0x0;
    *(uint8_t*)0x600000002dd2 = 0x0;
    *(uint8_t*)0x600000002dd1 = 0x0;
    *(uint128_t*)0x600000002dd0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000002def = 0x0;
    *(uint8_t*)0x600000002dee = 0x0;
    *(uint8_t*)0x600000002ded = 0x0;
    *(uint8_t*)0x600000002dec = 0x0;
    *(uint8_t*)0x600000002deb = 0x0;
    *(uint8_t*)0x600000002dea = 0x0;
    *(uint8_t*)0x600000002de9 = 0x0;
    *(uint8_t*)0x600000002de8 = 0x0;
    *(uint8_t*)0x600000002de7 = 0x0;
    *(uint8_t*)0x600000002de6 = 0x0;
    *(uint8_t*)0x600000002de5 = 0x0;
    *(uint8_t*)0x600000002de4 = 0x0;
    *(uint8_t*)0x600000002de3 = 0x0;
    *(uint8_t*)0x600000002de2 = 0x0;
    *(uint8_t*)0x600000002de1 = 0x0;
    *(uint128_t*)0x600000002de0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000002dff = 0x0;
    *(uint8_t*)0x600000002dfe = 0x0;
    *(uint8_t*)0x600000002dfd = 0x0;
    *(uint8_t*)0x600000002dfc = 0x0;
    *(uint8_t*)0x600000002dfb = 0x0;
    *(uint8_t*)0x600000002dfa = 0x0;
    *(uint8_t*)0x600000002df9 = 0x0;
    *(uint8_t*)0x600000002df8 = 0x0;
    *(uint8_t*)0x600000002df7 = 0x0;
    *(uint8_t*)0x600000002df6 = 0x0;
    *(uint8_t*)0x600000002df5 = 0x0;
    *(uint8_t*)0x600000002df4 = 0x0;
    *(uint8_t*)0x600000002df3 = 0x0;
    *(uint8_t*)0x600000002df2 = 0x0;
    *(uint8_t*)0x600000002df1 = 0x0;
    *(uint128_t*)0x600000002df0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000002e0f = 0x0;
    *(uint8_t*)0x600000002e0e = 0x0;
    *(uint8_t*)0x600000002e0d = 0x0;
    *(uint8_t*)0x600000002e0c = 0x0;
    *(uint8_t*)0x600000002e0b = 0x0;
    *(uint8_t*)0x600000002e0a = 0x0;
    *(uint8_t*)0x600000002e09 = 0x0;
    *(uint8_t*)0x600000002e08 = 0x0;
    *(uint8_t*)0x600000002e07 = 0x0;
    *(uint8_t*)0x600000002e06 = 0x0;
    *(uint8_t*)0x600000002e05 = 0x0;
    *(uint8_t*)0x600000002e04 = 0x0;
    *(uint8_t*)0x600000002e03 = 0x0;
    *(uint8_t*)0x600000002e02 = 0x0;
    *(uint8_t*)0x600000002e01 = 0x0;
    *(uint128_t*)0x600000002e00 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000002e1f = 0x0;
    *(uint8_t*)0x600000002e1e = 0x0;
    *(uint8_t*)0x600000002e1d = 0x0;
    *(uint8_t*)0x600000002e1c = 0x0;
    *(uint8_t*)0x600000002e1b = 0x0;
    *(uint8_t*)0x600000002e1a = 0x0;
    *(uint8_t*)0x600000002e19 = 0x0;
    *(uint8_t*)0x600000002e18 = 0x0;
    *(uint8_t*)0x600000002e17 = 0x0;
    *(uint8_t*)0x600000002e16 = 0x0;
    *(uint8_t*)0x600000002e15 = 0x0;
    *(uint8_t*)0x600000002e14 = 0x0;
    *(uint8_t*)0x600000002e13 = 0x0;
    *(uint8_t*)0x600000002e12 = 0x0;
    *(uint8_t*)0x600000002e11 = 0x0;
    *(uint128_t*)0x600000002e10 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000002e2f = 0x0;
    *(uint8_t*)0x600000002e2e = 0x0;
    *(uint8_t*)0x600000002e2d = 0x0;
    *(uint8_t*)0x600000002e2c = 0x0;
    *(uint8_t*)0x600000002e2b = 0x0;
    *(uint8_t*)0x600000002e2a = 0x0;
    *(uint8_t*)0x600000002e29 = 0x0;
    *(uint8_t*)0x600000002e28 = 0x0;
    *(uint8_t*)0x600000002e27 = 0x0;
    *(uint8_t*)0x600000002e26 = 0x0;
    *(uint8_t*)0x600000002e25 = 0x0;
    *(uint8_t*)0x600000002e24 = 0x0;
    *(uint8_t*)0x600000002e23 = 0x0;
    *(uint8_t*)0x600000002e22 = 0x0;
    *(uint8_t*)0x600000002e21 = 0x0;
    *(uint128_t*)0x600000002e20 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000002e3f = 0x0;
    *(uint8_t*)0x600000002e3e = 0x0;
    *(uint8_t*)0x600000002e3d = 0x0;
    *(uint8_t*)0x600000002e3c = 0x0;
    *(uint8_t*)0x600000002e3b = 0x0;
    *(uint8_t*)0x600000002e3a = 0x0;
    *(uint8_t*)0x600000002e39 = 0x0;
    *(uint8_t*)0x600000002e38 = 0x0;
    *(uint8_t*)0x600000002e37 = 0x0;
    *(uint8_t*)0x600000002e36 = 0x0;
    *(uint8_t*)0x600000002e35 = 0x0;
    *(uint8_t*)0x600000002e34 = 0x0;
    *(uint8_t*)0x600000002e33 = 0x0;
    *(uint8_t*)0x600000002e32 = 0x0;
    *(uint8_t*)0x600000002e31 = 0x0;
    *(uint128_t*)0x600000002e30 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000002e4f = 0x0;
    *(uint8_t*)0x600000002e4e = 0x0;
    *(uint8_t*)0x600000002e4d = 0x0;
    *(uint8_t*)0x600000002e4c = 0x0;
    *(uint8_t*)0x600000002e4b = 0x0;
    *(uint8_t*)0x600000002e4a = 0x0;
    *(uint8_t*)0x600000002e49 = 0x0;
    *(uint8_t*)0x600000002e48 = 0x0;
    *(uint8_t*)0x600000002e47 = 0x0;
    *(uint8_t*)0x600000002e46 = 0x0;
    *(uint8_t*)0x600000002e45 = 0x0;
    *(uint8_t*)0x600000002e44 = 0x0;
    *(uint8_t*)0x600000002e43 = 0x0;
    *(uint8_t*)0x600000002e42 = 0x0;
    *(uint8_t*)0x600000002e41 = 0x0;
    *(uint128_t*)0x600000002e40 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990b9d0;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000002e5f = 0x0;
    *(uint8_t*)0x600000002e5e = 0x0;
    *(uint8_t*)0x600000002e5d = 0x0;
    *(uint8_t*)0x600000002e5c = 0x0;
    *(uint8_t*)0x600000002e5b = 0x0;
    *(uint8_t*)0x600000002e5a = 0x0;
    *(uint8_t*)0x600000002e59 = 0x0;
    *(uint8_t*)0x600000002e58 = 0x0;
    *(uint8_t*)0x600000002e57 = 0x0;
    *(uint8_t*)0x600000002e56 = 0x0;
    *(uint8_t*)0x600000002e55 = 0x0;
    *(uint8_t*)0x600000002e54 = 0x0;
    *(uint8_t*)0x600000002e53 = 0x0;
    *(uint8_t*)0x600000002e52 = 0x0;
    *(uint8_t*)0x600000002e51 = 0x0;
    *(uint128_t*)0x600000002e50 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000002e6f = 0x0;
    *(uint8_t*)0x600000002e6e = 0x0;
    *(uint8_t*)0x600000002e6d = 0x0;
    *(uint8_t*)0x600000002e6c = 0x0;
    *(uint8_t*)0x600000002e6b = 0x0;
    *(uint8_t*)0x600000002e6a = 0x0;
    *(uint8_t*)0x600000002e69 = 0x0;
    *(uint8_t*)0x600000002e68 = 0x0;
    *(uint8_t*)0x600000002e67 = 0x0;
    *(uint8_t*)0x600000002e66 = 0x0;
    *(uint8_t*)0x600000002e65 = 0x0;
    *(uint8_t*)0x600000002e64 = 0x0;
    *(uint8_t*)0x600000002e63 = 0x0;
    *(uint8_t*)0x600000002e62 = 0x0;
    *(uint8_t*)0x600000002e61 = 0x0;
    *(uint128_t*)0x600000002e60 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000002e7f = 0x0;
    *(uint8_t*)0x600000002e7e = 0x0;
    *(uint8_t*)0x600000002e7d = 0x0;
    *(uint8_t*)0x600000002e7c = 0x0;
    *(uint8_t*)0x600000002e7b = 0x0;
    *(uint8_t*)0x600000002e7a = 0x0;
    *(uint8_t*)0x600000002e79 = 0x0;
    *(uint8_t*)0x600000002e78 = 0x0;
    *(uint8_t*)0x600000002e77 = 0x0;
    *(uint8_t*)0x600000002e76 = 0x0;
    *(uint8_t*)0x600000002e75 = 0x0;
    *(uint8_t*)0x600000002e74 = 0x0;
    *(uint8_t*)0x600000002e73 = 0x0;
    *(uint8_t*)0x600000002e72 = 0x0;
    *(uint8_t*)0x600000002e71 = 0x0;
    *(uint128_t*)0x600000002e70 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000002e8f = 0x0;
    *(uint8_t*)0x600000002e8e = 0x0;
    *(uint8_t*)0x600000002e8d = 0x0;
    *(uint8_t*)0x600000002e8c = 0x0;
    *(uint8_t*)0x600000002e8b = 0x0;
    *(uint8_t*)0x600000002e8a = 0x0;
    *(uint8_t*)0x600000002e89 = 0x0;
    *(uint8_t*)0x600000002e88 = 0x0;
    *(uint8_t*)0x600000002e87 = 0x0;
    *(uint8_t*)0x600000002e86 = 0x0;
    *(uint8_t*)0x600000002e85 = 0x0;
    *(uint8_t*)0x600000002e84 = 0x0;
    *(uint8_t*)0x600000002e83 = 0x0;
    *(uint8_t*)0x600000002e82 = 0x0;
    *(uint8_t*)0x600000002e81 = 0x0;
    *(uint128_t*)0x600000002e80 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000002e9f = 0x0;
    *(uint8_t*)0x600000002e9e = 0x0;
    *(uint8_t*)0x600000002e9d = 0x0;
    *(uint8_t*)0x600000002e9c = 0x0;
    *(uint8_t*)0x600000002e9b = 0x0;
    *(uint8_t*)0x600000002e9a = 0x0;
    *(uint8_t*)0x600000002e99 = 0x0;
    *(uint8_t*)0x600000002e98 = 0x0;
    *(uint8_t*)0x600000002e97 = 0x0;
    *(uint8_t*)0x600000002e96 = 0x0;
    *(uint8_t*)0x600000002e95 = 0x0;
    *(uint8_t*)0x600000002e94 = 0x0;
    *(uint8_t*)0x600000002e93 = 0x0;
    *(uint8_t*)0x600000002e92 = 0x0;
    *(uint8_t*)0x600000002e91 = 0x0;
    *(uint128_t*)0x600000002e90 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000002eaf = 0x0;
    *(uint8_t*)0x600000002eae = 0x0;
    *(uint8_t*)0x600000002ead = 0x0;
    *(uint8_t*)0x600000002eac = 0x0;
    *(uint8_t*)0x600000002eab = 0x0;
    *(uint8_t*)0x600000002eaa = 0x0;
    *(uint8_t*)0x600000002ea9 = 0x0;
    *(uint8_t*)0x600000002ea8 = 0x0;
    *(uint8_t*)0x600000002ea7 = 0x0;
    *(uint8_t*)0x600000002ea6 = 0x0;
    *(uint8_t*)0x600000002ea5 = 0x0;
    *(uint8_t*)0x600000002ea4 = 0x0;
    *(uint8_t*)0x600000002ea3 = 0x0;
    *(uint8_t*)0x600000002ea2 = 0x0;
    *(uint8_t*)0x600000002ea1 = 0x0;
    *(uint128_t*)0x600000002ea0 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000002ebf = 0x0;
    *(uint8_t*)0x600000002ebe = 0x0;
    *(uint8_t*)0x600000002ebd = 0x0;
    *(uint8_t*)0x600000002ebc = 0x0;
    *(uint8_t*)0x600000002ebb = 0x0;
    *(uint8_t*)0x600000002eba = 0x0;
    *(uint8_t*)0x600000002eb9 = 0x0;
    *(uint8_t*)0x600000002eb8 = 0x0;
    *(uint8_t*)0x600000002eb7 = 0x0;
    *(uint8_t*)0x600000002eb6 = 0x0;
    *(uint8_t*)0x600000002eb5 = 0x0;
    *(uint8_t*)0x600000002eb4 = 0x0;
    *(uint8_t*)0x600000002eb3 = 0x0;
    *(uint8_t*)0x600000002eb2 = 0x0;
    *(uint8_t*)0x600000002eb1 = 0x0;
    *(uint128_t*)0x600000002eb0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000002ecf = 0x0;
    *(uint8_t*)0x600000002ece = 0x0;
    *(uint8_t*)0x600000002ecd = 0x0;
    *(uint8_t*)0x600000002ecc = 0x0;
    *(uint8_t*)0x600000002ecb = 0x0;
    *(uint8_t*)0x600000002eca = 0x0;
    *(uint8_t*)0x600000002ec9 = 0x0;
    *(uint8_t*)0x600000002ec8 = 0x0;
    *(uint8_t*)0x600000002ec7 = 0x0;
    *(uint8_t*)0x600000002ec6 = 0x0;
    *(uint8_t*)0x600000002ec5 = 0x0;
    *(uint8_t*)0x600000002ec4 = 0x0;
    *(uint8_t*)0x600000002ec3 = 0x0;
    *(uint8_t*)0x600000002ec2 = 0x0;
    *(uint8_t*)0x600000002ec1 = 0x0;
    *(uint128_t*)0x600000002ec0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990b950;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000002edf = 0x0;
    *(uint8_t*)0x600000002ede = 0x0;
    *(uint8_t*)0x600000002edd = 0x0;
    *(uint8_t*)0x600000002edc = 0x0;
    *(uint8_t*)0x600000002edb = 0x0;
    *(uint8_t*)0x600000002eda = 0x0;
    *(uint8_t*)0x600000002ed9 = 0x0;
    *(uint8_t*)0x600000002ed8 = 0x0;
    *(uint8_t*)0x600000002ed7 = 0x0;
    *(uint8_t*)0x600000002ed6 = 0x0;
    *(uint8_t*)0x600000002ed5 = 0x0;
    *(uint8_t*)0x600000002ed4 = 0x0;
    *(uint8_t*)0x600000002ed3 = 0x0;
    *(uint8_t*)0x600000002ed2 = 0x0;
    *(uint8_t*)0x600000002ed1 = 0x0;
    *(uint128_t*)0x600000002ed0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000002eef = 0x0;
    *(uint8_t*)0x600000002eee = 0x0;
    *(uint8_t*)0x600000002eed = 0x0;
    *(uint8_t*)0x600000002eec = 0x0;
    *(uint8_t*)0x600000002eeb = 0x0;
    *(uint8_t*)0x600000002eea = 0x0;
    *(uint8_t*)0x600000002ee9 = 0x0;
    *(uint8_t*)0x600000002ee8 = 0x0;
    *(uint8_t*)0x600000002ee7 = 0x0;
    *(uint8_t*)0x600000002ee6 = 0x0;
    *(uint8_t*)0x600000002ee5 = 0x0;
    *(uint8_t*)0x600000002ee4 = 0x0;
    *(uint8_t*)0x600000002ee3 = 0x0;
    *(uint8_t*)0x600000002ee2 = 0x0;
    *(uint8_t*)0x600000002ee1 = 0x0;
    *(uint128_t*)0x600000002ee0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000002eff = 0x0;
    *(uint8_t*)0x600000002efe = 0x0;
    *(uint8_t*)0x600000002efd = 0x0;
    *(uint8_t*)0x600000002efc = 0x0;
    *(uint8_t*)0x600000002efb = 0x0;
    *(uint8_t*)0x600000002efa = 0x0;
    *(uint8_t*)0x600000002ef9 = 0x0;
    *(uint8_t*)0x600000002ef8 = 0x0;
    *(uint8_t*)0x600000002ef7 = 0x0;
    *(uint8_t*)0x600000002ef6 = 0x0;
    *(uint8_t*)0x600000002ef5 = 0x0;
    *(uint8_t*)0x600000002ef4 = 0x0;
    *(uint8_t*)0x600000002ef3 = 0x0;
    *(uint8_t*)0x600000002ef2 = 0x0;
    *(uint8_t*)0x600000002ef1 = 0x0;
    *(uint128_t*)0x600000002ef0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000002f0f = 0x0;
    *(uint8_t*)0x600000002f0e = 0x0;
    *(uint8_t*)0x600000002f0d = 0x0;
    *(uint8_t*)0x600000002f0c = 0x0;
    *(uint8_t*)0x600000002f0b = 0x0;
    *(uint8_t*)0x600000002f0a = 0x0;
    *(uint8_t*)0x600000002f09 = 0x0;
    *(uint8_t*)0x600000002f08 = 0x0;
    *(uint8_t*)0x600000002f07 = 0x0;
    *(uint8_t*)0x600000002f06 = 0x0;
    *(uint8_t*)0x600000002f05 = 0x0;
    *(uint8_t*)0x600000002f04 = 0x0;
    *(uint8_t*)0x600000002f03 = 0x0;
    *(uint8_t*)0x600000002f02 = 0x0;
    *(uint8_t*)0x600000002f01 = 0x0;
    *(uint128_t*)0x600000002f00 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000002f1f = 0x0;
    *(uint8_t*)0x600000002f1e = 0x0;
    *(uint8_t*)0x600000002f1d = 0x0;
    *(uint8_t*)0x600000002f1c = 0x0;
    *(uint8_t*)0x600000002f1b = 0x0;
    *(uint8_t*)0x600000002f1a = 0x0;
    *(uint8_t*)0x600000002f19 = 0x0;
    *(uint8_t*)0x600000002f18 = 0x0;
    *(uint8_t*)0x600000002f17 = 0x0;
    *(uint8_t*)0x600000002f16 = 0x0;
    *(uint8_t*)0x600000002f15 = 0x0;
    *(uint8_t*)0x600000002f14 = 0x0;
    *(uint8_t*)0x600000002f13 = 0x0;
    *(uint8_t*)0x600000002f12 = 0x0;
    *(uint8_t*)0x600000002f11 = 0x0;
    *(uint128_t*)0x600000002f10 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000002f2f = 0x0;
    *(uint8_t*)0x600000002f2e = 0x0;
    *(uint8_t*)0x600000002f2d = 0x0;
    *(uint8_t*)0x600000002f2c = 0x0;
    *(uint8_t*)0x600000002f2b = 0x0;
    *(uint8_t*)0x600000002f2a = 0x0;
    *(uint8_t*)0x600000002f29 = 0x0;
    *(uint8_t*)0x600000002f28 = 0x0;
    *(uint8_t*)0x600000002f27 = 0x0;
    *(uint8_t*)0x600000002f26 = 0x0;
    *(uint8_t*)0x600000002f25 = 0x0;
    *(uint8_t*)0x600000002f24 = 0x0;
    *(uint8_t*)0x600000002f23 = 0x0;
    *(uint8_t*)0x600000002f22 = 0x0;
    *(uint8_t*)0x600000002f21 = 0x0;
    *(uint128_t*)0x600000002f20 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000002f3f = 0x0;
    *(uint8_t*)0x600000002f3e = 0x0;
    *(uint8_t*)0x600000002f3d = 0x0;
    *(uint8_t*)0x600000002f3c = 0x0;
    *(uint8_t*)0x600000002f3b = 0x0;
    *(uint8_t*)0x600000002f3a = 0x0;
    *(uint8_t*)0x600000002f39 = 0x0;
    *(uint8_t*)0x600000002f38 = 0x0;
    *(uint8_t*)0x600000002f37 = 0x0;
    *(uint8_t*)0x600000002f36 = 0x0;
    *(uint8_t*)0x600000002f35 = 0x0;
    *(uint8_t*)0x600000002f34 = 0x0;
    *(uint8_t*)0x600000002f33 = 0x0;
    *(uint8_t*)0x600000002f32 = 0x0;
    *(uint8_t*)0x600000002f31 = 0x0;
    *(uint128_t*)0x600000002f30 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000002f4f = 0x0;
    *(uint8_t*)0x600000002f4e = 0x0;
    *(uint8_t*)0x600000002f4d = 0x0;
    *(uint8_t*)0x600000002f4c = 0x0;
    *(uint8_t*)0x600000002f4b = 0x0;
    *(uint8_t*)0x600000002f4a = 0x0;
    *(uint8_t*)0x600000002f49 = 0x0;
    *(uint8_t*)0x600000002f48 = 0x0;
    *(uint8_t*)0x600000002f47 = 0x0;
    *(uint8_t*)0x600000002f46 = 0x0;
    *(uint8_t*)0x600000002f45 = 0x0;
    *(uint8_t*)0x600000002f44 = 0x0;
    *(uint8_t*)0x600000002f43 = 0x0;
    *(uint8_t*)0x600000002f42 = 0x0;
    *(uint8_t*)0x600000002f41 = 0x0;
    *(uint128_t*)0x600000002f40 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990b8d0;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000002f5f = 0x0;
    *(uint8_t*)0x600000002f5e = 0x0;
    *(uint8_t*)0x600000002f5d = 0x0;
    *(uint8_t*)0x600000002f5c = 0x0;
    *(uint8_t*)0x600000002f5b = 0x0;
    *(uint8_t*)0x600000002f5a = 0x0;
    *(uint8_t*)0x600000002f59 = 0x0;
    *(uint8_t*)0x600000002f58 = 0x0;
    *(uint8_t*)0x600000002f57 = 0x0;
    *(uint8_t*)0x600000002f56 = 0x0;
    *(uint8_t*)0x600000002f55 = 0x0;
    *(uint8_t*)0x600000002f54 = 0x0;
    *(uint8_t*)0x600000002f53 = 0x0;
    *(uint8_t*)0x600000002f52 = 0x0;
    *(uint8_t*)0x600000002f51 = 0x0;
    *(uint128_t*)0x600000002f50 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000002f6f = 0x0;
    *(uint8_t*)0x600000002f6e = 0x0;
    *(uint8_t*)0x600000002f6d = 0x0;
    *(uint8_t*)0x600000002f6c = 0x0;
    *(uint8_t*)0x600000002f6b = 0x0;
    *(uint8_t*)0x600000002f6a = 0x0;
    *(uint8_t*)0x600000002f69 = 0x0;
    *(uint8_t*)0x600000002f68 = 0x0;
    *(uint8_t*)0x600000002f67 = 0x0;
    *(uint8_t*)0x600000002f66 = 0x0;
    *(uint8_t*)0x600000002f65 = 0x0;
    *(uint8_t*)0x600000002f64 = 0x0;
    *(uint8_t*)0x600000002f63 = 0x0;
    *(uint8_t*)0x600000002f62 = 0x0;
    *(uint8_t*)0x600000002f61 = 0x0;
    *(uint128_t*)0x600000002f60 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000002f7f = 0x0;
    *(uint8_t*)0x600000002f7e = 0x0;
    *(uint8_t*)0x600000002f7d = 0x0;
    *(uint8_t*)0x600000002f7c = 0x0;
    *(uint8_t*)0x600000002f7b = 0x0;
    *(uint8_t*)0x600000002f7a = 0x0;
    *(uint8_t*)0x600000002f79 = 0x0;
    *(uint8_t*)0x600000002f78 = 0x0;
    *(uint8_t*)0x600000002f77 = 0x0;
    *(uint8_t*)0x600000002f76 = 0x0;
    *(uint8_t*)0x600000002f75 = 0x0;
    *(uint8_t*)0x600000002f74 = 0x0;
    *(uint8_t*)0x600000002f73 = 0x0;
    *(uint8_t*)0x600000002f72 = 0x0;
    *(uint8_t*)0x600000002f71 = 0x0;
    *(uint128_t*)0x600000002f70 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000002f8f = 0x0;
    *(uint8_t*)0x600000002f8e = 0x0;
    *(uint8_t*)0x600000002f8d = 0x0;
    *(uint8_t*)0x600000002f8c = 0x0;
    *(uint8_t*)0x600000002f8b = 0x0;
    *(uint8_t*)0x600000002f8a = 0x0;
    *(uint8_t*)0x600000002f89 = 0x0;
    *(uint8_t*)0x600000002f88 = 0x0;
    *(uint8_t*)0x600000002f87 = 0x0;
    *(uint8_t*)0x600000002f86 = 0x0;
    *(uint8_t*)0x600000002f85 = 0x0;
    *(uint8_t*)0x600000002f84 = 0x0;
    *(uint8_t*)0x600000002f83 = 0x0;
    *(uint8_t*)0x600000002f82 = 0x0;
    *(uint8_t*)0x600000002f81 = 0x0;
    *(uint128_t*)0x600000002f80 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000002f9f = 0x0;
    *(uint8_t*)0x600000002f9e = 0x0;
    *(uint8_t*)0x600000002f9d = 0x0;
    *(uint8_t*)0x600000002f9c = 0x0;
    *(uint8_t*)0x600000002f9b = 0x0;
    *(uint8_t*)0x600000002f9a = 0x0;
    *(uint8_t*)0x600000002f99 = 0x0;
    *(uint8_t*)0x600000002f98 = 0x0;
    *(uint8_t*)0x600000002f97 = 0x0;
    *(uint8_t*)0x600000002f96 = 0x0;
    *(uint8_t*)0x600000002f95 = 0x0;
    *(uint8_t*)0x600000002f94 = 0x0;
    *(uint8_t*)0x600000002f93 = 0x0;
    *(uint8_t*)0x600000002f92 = 0x0;
    *(uint8_t*)0x600000002f91 = 0x0;
    *(uint128_t*)0x600000002f90 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000002faf = 0x0;
    *(uint8_t*)0x600000002fae = 0x0;
    *(uint8_t*)0x600000002fad = 0x0;
    *(uint8_t*)0x600000002fac = 0x0;
    *(uint8_t*)0x600000002fab = 0x0;
    *(uint8_t*)0x600000002faa = 0x0;
    *(uint8_t*)0x600000002fa9 = 0x0;
    *(uint8_t*)0x600000002fa8 = 0x0;
    *(uint8_t*)0x600000002fa7 = 0x0;
    *(uint8_t*)0x600000002fa6 = 0x0;
    *(uint8_t*)0x600000002fa5 = 0x0;
    *(uint8_t*)0x600000002fa4 = 0x0;
    *(uint8_t*)0x600000002fa3 = 0x0;
    *(uint8_t*)0x600000002fa2 = 0x0;
    *(uint8_t*)0x600000002fa1 = 0x0;
    *(uint128_t*)0x600000002fa0 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000002fbf = 0x0;
    *(uint8_t*)0x600000002fbe = 0x0;
    *(uint8_t*)0x600000002fbd = 0x0;
    *(uint8_t*)0x600000002fbc = 0x0;
    *(uint8_t*)0x600000002fbb = 0x0;
    *(uint8_t*)0x600000002fba = 0x0;
    *(uint8_t*)0x600000002fb9 = 0x0;
    *(uint8_t*)0x600000002fb8 = 0x0;
    *(uint8_t*)0x600000002fb7 = 0x0;
    *(uint8_t*)0x600000002fb6 = 0x0;
    *(uint8_t*)0x600000002fb5 = 0x0;
    *(uint8_t*)0x600000002fb4 = 0x0;
    *(uint8_t*)0x600000002fb3 = 0x0;
    *(uint8_t*)0x600000002fb2 = 0x0;
    *(uint8_t*)0x600000002fb1 = 0x0;
    *(uint128_t*)0x600000002fb0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000002fcf = 0x0;
    *(uint8_t*)0x600000002fce = 0x0;
    *(uint8_t*)0x600000002fcd = 0x0;
    *(uint8_t*)0x600000002fcc = 0x0;
    *(uint8_t*)0x600000002fcb = 0x0;
    *(uint8_t*)0x600000002fca = 0x0;
    *(uint8_t*)0x600000002fc9 = 0x0;
    *(uint8_t*)0x600000002fc8 = 0x0;
    *(uint8_t*)0x600000002fc7 = 0x0;
    *(uint8_t*)0x600000002fc6 = 0x0;
    *(uint8_t*)0x600000002fc5 = 0x0;
    *(uint8_t*)0x600000002fc4 = 0x0;
    *(uint8_t*)0x600000002fc3 = 0x0;
    *(uint8_t*)0x600000002fc2 = 0x0;
    *(uint8_t*)0x600000002fc1 = 0x0;
    *(uint128_t*)0x600000002fc0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990b850;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000002fdf = 0x0;
    *(uint8_t*)0x600000002fde = 0x0;
    *(uint8_t*)0x600000002fdd = 0x0;
    *(uint8_t*)0x600000002fdc = 0x0;
    *(uint8_t*)0x600000002fdb = 0x0;
    *(uint8_t*)0x600000002fda = 0x0;
    *(uint8_t*)0x600000002fd9 = 0x0;
    *(uint8_t*)0x600000002fd8 = 0x0;
    *(uint8_t*)0x600000002fd7 = 0x0;
    *(uint8_t*)0x600000002fd6 = 0x0;
    *(uint8_t*)0x600000002fd5 = 0x0;
    *(uint8_t*)0x600000002fd4 = 0x0;
    *(uint8_t*)0x600000002fd3 = 0x0;
    *(uint8_t*)0x600000002fd2 = 0x0;
    *(uint8_t*)0x600000002fd1 = 0x0;
    *(uint128_t*)0x600000002fd0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000002fef = 0x0;
    *(uint8_t*)0x600000002fee = 0x0;
    *(uint8_t*)0x600000002fed = 0x0;
    *(uint8_t*)0x600000002fec = 0x0;
    *(uint8_t*)0x600000002feb = 0x0;
    *(uint8_t*)0x600000002fea = 0x0;
    *(uint8_t*)0x600000002fe9 = 0x0;
    *(uint8_t*)0x600000002fe8 = 0x0;
    *(uint8_t*)0x600000002fe7 = 0x0;
    *(uint8_t*)0x600000002fe6 = 0x0;
    *(uint8_t*)0x600000002fe5 = 0x0;
    *(uint8_t*)0x600000002fe4 = 0x0;
    *(uint8_t*)0x600000002fe3 = 0x0;
    *(uint8_t*)0x600000002fe2 = 0x0;
    *(uint8_t*)0x600000002fe1 = 0x0;
    *(uint128_t*)0x600000002fe0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000002fff = 0x0;
    *(uint8_t*)0x600000002ffe = 0x0;
    *(uint8_t*)0x600000002ffd = 0x0;
    *(uint8_t*)0x600000002ffc = 0x0;
    *(uint8_t*)0x600000002ffb = 0x0;
    *(uint8_t*)0x600000002ffa = 0x0;
    *(uint8_t*)0x600000002ff9 = 0x0;
    *(uint8_t*)0x600000002ff8 = 0x0;
    *(uint8_t*)0x600000002ff7 = 0x0;
    *(uint8_t*)0x600000002ff6 = 0x0;
    *(uint8_t*)0x600000002ff5 = 0x0;
    *(uint8_t*)0x600000002ff4 = 0x0;
    *(uint8_t*)0x600000002ff3 = 0x0;
    *(uint8_t*)0x600000002ff2 = 0x0;
    *(uint8_t*)0x600000002ff1 = 0x0;
    *(uint128_t*)0x600000002ff0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000300f = 0x0;
    *(uint8_t*)0x60000000300e = 0x0;
    *(uint8_t*)0x60000000300d = 0x0;
    *(uint8_t*)0x60000000300c = 0x0;
    *(uint8_t*)0x60000000300b = 0x0;
    *(uint8_t*)0x60000000300a = 0x0;
    *(uint8_t*)0x600000003009 = 0x0;
    *(uint8_t*)0x600000003008 = 0x0;
    *(uint8_t*)0x600000003007 = 0x0;
    *(uint8_t*)0x600000003006 = 0x0;
    *(uint8_t*)0x600000003005 = 0x0;
    *(uint8_t*)0x600000003004 = 0x0;
    *(uint8_t*)0x600000003003 = 0x0;
    *(uint8_t*)0x600000003002 = 0x0;
    *(uint8_t*)0x600000003001 = 0x0;
    *(uint128_t*)0x600000003000 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000301f = 0x0;
    *(uint8_t*)0x60000000301e = 0x0;
    *(uint8_t*)0x60000000301d = 0x0;
    *(uint8_t*)0x60000000301c = 0x0;
    *(uint8_t*)0x60000000301b = 0x0;
    *(uint8_t*)0x60000000301a = 0x0;
    *(uint8_t*)0x600000003019 = 0x0;
    *(uint8_t*)0x600000003018 = 0x0;
    *(uint8_t*)0x600000003017 = 0x0;
    *(uint8_t*)0x600000003016 = 0x0;
    *(uint8_t*)0x600000003015 = 0x0;
    *(uint8_t*)0x600000003014 = 0x0;
    *(uint8_t*)0x600000003013 = 0x0;
    *(uint8_t*)0x600000003012 = 0x0;
    *(uint8_t*)0x600000003011 = 0x0;
    *(uint128_t*)0x600000003010 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000302f = 0x0;
    *(uint8_t*)0x60000000302e = 0x0;
    *(uint8_t*)0x60000000302d = 0x0;
    *(uint8_t*)0x60000000302c = 0x0;
    *(uint8_t*)0x60000000302b = 0x0;
    *(uint8_t*)0x60000000302a = 0x0;
    *(uint8_t*)0x600000003029 = 0x0;
    *(uint8_t*)0x600000003028 = 0x0;
    *(uint8_t*)0x600000003027 = 0x0;
    *(uint8_t*)0x600000003026 = 0x0;
    *(uint8_t*)0x600000003025 = 0x0;
    *(uint8_t*)0x600000003024 = 0x0;
    *(uint8_t*)0x600000003023 = 0x0;
    *(uint8_t*)0x600000003022 = 0x0;
    *(uint8_t*)0x600000003021 = 0x0;
    *(uint128_t*)0x600000003020 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000303f = 0x0;
    *(uint8_t*)0x60000000303e = 0x0;
    *(uint8_t*)0x60000000303d = 0x0;
    *(uint8_t*)0x60000000303c = 0x0;
    *(uint8_t*)0x60000000303b = 0x0;
    *(uint8_t*)0x60000000303a = 0x0;
    *(uint8_t*)0x600000003039 = 0x0;
    *(uint8_t*)0x600000003038 = 0x0;
    *(uint8_t*)0x600000003037 = 0x0;
    *(uint8_t*)0x600000003036 = 0x0;
    *(uint8_t*)0x600000003035 = 0x0;
    *(uint8_t*)0x600000003034 = 0x0;
    *(uint8_t*)0x600000003033 = 0x0;
    *(uint8_t*)0x600000003032 = 0x0;
    *(uint8_t*)0x600000003031 = 0x0;
    *(uint128_t*)0x600000003030 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x60000000304f = 0x0;
    *(uint8_t*)0x60000000304e = 0x0;
    *(uint8_t*)0x60000000304d = 0x0;
    *(uint8_t*)0x60000000304c = 0x0;
    *(uint8_t*)0x60000000304b = 0x0;
    *(uint8_t*)0x60000000304a = 0x0;
    *(uint8_t*)0x600000003049 = 0x0;
    *(uint8_t*)0x600000003048 = 0x0;
    *(uint8_t*)0x600000003047 = 0x0;
    *(uint8_t*)0x600000003046 = 0x0;
    *(uint8_t*)0x600000003045 = 0x0;
    *(uint8_t*)0x600000003044 = 0x0;
    *(uint8_t*)0x600000003043 = 0x0;
    *(uint8_t*)0x600000003042 = 0x0;
    *(uint8_t*)0x600000003041 = 0x0;
    *(uint128_t*)0x600000003040 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990b7d0;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x60000000305f = 0x0;
    *(uint8_t*)0x60000000305e = 0x0;
    *(uint8_t*)0x60000000305d = 0x0;
    *(uint8_t*)0x60000000305c = 0x0;
    *(uint8_t*)0x60000000305b = 0x0;
    *(uint8_t*)0x60000000305a = 0x0;
    *(uint8_t*)0x600000003059 = 0x0;
    *(uint8_t*)0x600000003058 = 0x0;
    *(uint8_t*)0x600000003057 = 0x0;
    *(uint8_t*)0x600000003056 = 0x0;
    *(uint8_t*)0x600000003055 = 0x0;
    *(uint8_t*)0x600000003054 = 0x0;
    *(uint8_t*)0x600000003053 = 0x0;
    *(uint8_t*)0x600000003052 = 0x0;
    *(uint8_t*)0x600000003051 = 0x0;
    *(uint128_t*)0x600000003050 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x60000000306f = 0x0;
    *(uint8_t*)0x60000000306e = 0x0;
    *(uint8_t*)0x60000000306d = 0x0;
    *(uint8_t*)0x60000000306c = 0x0;
    *(uint8_t*)0x60000000306b = 0x0;
    *(uint8_t*)0x60000000306a = 0x0;
    *(uint8_t*)0x600000003069 = 0x0;
    *(uint8_t*)0x600000003068 = 0x0;
    *(uint8_t*)0x600000003067 = 0x0;
    *(uint8_t*)0x600000003066 = 0x0;
    *(uint8_t*)0x600000003065 = 0x0;
    *(uint8_t*)0x600000003064 = 0x0;
    *(uint8_t*)0x600000003063 = 0x0;
    *(uint8_t*)0x600000003062 = 0x0;
    *(uint8_t*)0x600000003061 = 0x0;
    *(uint128_t*)0x600000003060 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x60000000307f = 0x0;
    *(uint8_t*)0x60000000307e = 0x0;
    *(uint8_t*)0x60000000307d = 0x0;
    *(uint8_t*)0x60000000307c = 0x0;
    *(uint8_t*)0x60000000307b = 0x0;
    *(uint8_t*)0x60000000307a = 0x0;
    *(uint8_t*)0x600000003079 = 0x0;
    *(uint8_t*)0x600000003078 = 0x0;
    *(uint8_t*)0x600000003077 = 0x0;
    *(uint8_t*)0x600000003076 = 0x0;
    *(uint8_t*)0x600000003075 = 0x0;
    *(uint8_t*)0x600000003074 = 0x0;
    *(uint8_t*)0x600000003073 = 0x0;
    *(uint8_t*)0x600000003072 = 0x0;
    *(uint8_t*)0x600000003071 = 0x0;
    *(uint128_t*)0x600000003070 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000308f = 0x0;
    *(uint8_t*)0x60000000308e = 0x0;
    *(uint8_t*)0x60000000308d = 0x0;
    *(uint8_t*)0x60000000308c = 0x0;
    *(uint8_t*)0x60000000308b = 0x0;
    *(uint8_t*)0x60000000308a = 0x0;
    *(uint8_t*)0x600000003089 = 0x0;
    *(uint8_t*)0x600000003088 = 0x0;
    *(uint8_t*)0x600000003087 = 0x0;
    *(uint8_t*)0x600000003086 = 0x0;
    *(uint8_t*)0x600000003085 = 0x0;
    *(uint8_t*)0x600000003084 = 0x0;
    *(uint8_t*)0x600000003083 = 0x0;
    *(uint8_t*)0x600000003082 = 0x0;
    *(uint8_t*)0x600000003081 = 0x0;
    *(uint128_t*)0x600000003080 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000309f = 0x0;
    *(uint8_t*)0x60000000309e = 0x0;
    *(uint8_t*)0x60000000309d = 0x0;
    *(uint8_t*)0x60000000309c = 0x0;
    *(uint8_t*)0x60000000309b = 0x0;
    *(uint8_t*)0x60000000309a = 0x0;
    *(uint8_t*)0x600000003099 = 0x0;
    *(uint8_t*)0x600000003098 = 0x0;
    *(uint8_t*)0x600000003097 = 0x0;
    *(uint8_t*)0x600000003096 = 0x0;
    *(uint8_t*)0x600000003095 = 0x0;
    *(uint8_t*)0x600000003094 = 0x0;
    *(uint8_t*)0x600000003093 = 0x0;
    *(uint8_t*)0x600000003092 = 0x0;
    *(uint8_t*)0x600000003091 = 0x0;
    *(uint128_t*)0x600000003090 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x6000000030af = 0x0;
    *(uint8_t*)0x6000000030ae = 0x0;
    *(uint8_t*)0x6000000030ad = 0x0;
    *(uint8_t*)0x6000000030ac = 0x0;
    *(uint8_t*)0x6000000030ab = 0x0;
    *(uint8_t*)0x6000000030aa = 0x0;
    *(uint8_t*)0x6000000030a9 = 0x0;
    *(uint8_t*)0x6000000030a8 = 0x0;
    *(uint8_t*)0x6000000030a7 = 0x0;
    *(uint8_t*)0x6000000030a6 = 0x0;
    *(uint8_t*)0x6000000030a5 = 0x0;
    *(uint8_t*)0x6000000030a4 = 0x0;
    *(uint8_t*)0x6000000030a3 = 0x0;
    *(uint8_t*)0x6000000030a2 = 0x0;
    *(uint8_t*)0x6000000030a1 = 0x0;
    *(uint128_t*)0x6000000030a0 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x6000000030bf = 0x0;
    *(uint8_t*)0x6000000030be = 0x0;
    *(uint8_t*)0x6000000030bd = 0x0;
    *(uint8_t*)0x6000000030bc = 0x0;
    *(uint8_t*)0x6000000030bb = 0x0;
    *(uint8_t*)0x6000000030ba = 0x0;
    *(uint8_t*)0x6000000030b9 = 0x0;
    *(uint8_t*)0x6000000030b8 = 0x0;
    *(uint8_t*)0x6000000030b7 = 0x0;
    *(uint8_t*)0x6000000030b6 = 0x0;
    *(uint8_t*)0x6000000030b5 = 0x0;
    *(uint8_t*)0x6000000030b4 = 0x0;
    *(uint8_t*)0x6000000030b3 = 0x0;
    *(uint8_t*)0x6000000030b2 = 0x0;
    *(uint8_t*)0x6000000030b1 = 0x0;
    *(uint128_t*)0x6000000030b0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x6000000030cf = 0x0;
    *(uint8_t*)0x6000000030ce = 0x0;
    *(uint8_t*)0x6000000030cd = 0x0;
    *(uint8_t*)0x6000000030cc = 0x0;
    *(uint8_t*)0x6000000030cb = 0x0;
    *(uint8_t*)0x6000000030ca = 0x0;
    *(uint8_t*)0x6000000030c9 = 0x0;
    *(uint8_t*)0x6000000030c8 = 0x0;
    *(uint8_t*)0x6000000030c7 = 0x0;
    *(uint8_t*)0x6000000030c6 = 0x0;
    *(uint8_t*)0x6000000030c5 = 0x0;
    *(uint8_t*)0x6000000030c4 = 0x0;
    *(uint8_t*)0x6000000030c3 = 0x0;
    *(uint8_t*)0x6000000030c2 = 0x0;
    *(uint8_t*)0x6000000030c1 = 0x0;
    *(uint128_t*)0x6000000030c0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990b750;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x6000000030df = 0x0;
    *(uint8_t*)0x6000000030de = 0x0;
    *(uint8_t*)0x6000000030dd = 0x0;
    *(uint8_t*)0x6000000030dc = 0x0;
    *(uint8_t*)0x6000000030db = 0x0;
    *(uint8_t*)0x6000000030da = 0x0;
    *(uint8_t*)0x6000000030d9 = 0x0;
    *(uint8_t*)0x6000000030d8 = 0x0;
    *(uint8_t*)0x6000000030d7 = 0x0;
    *(uint8_t*)0x6000000030d6 = 0x0;
    *(uint8_t*)0x6000000030d5 = 0x0;
    *(uint8_t*)0x6000000030d4 = 0x0;
    *(uint8_t*)0x6000000030d3 = 0x0;
    *(uint8_t*)0x6000000030d2 = 0x0;
    *(uint8_t*)0x6000000030d1 = 0x0;
    *(uint128_t*)0x6000000030d0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x6000000030ef = 0x0;
    *(uint8_t*)0x6000000030ee = 0x0;
    *(uint8_t*)0x6000000030ed = 0x0;
    *(uint8_t*)0x6000000030ec = 0x0;
    *(uint8_t*)0x6000000030eb = 0x0;
    *(uint8_t*)0x6000000030ea = 0x0;
    *(uint8_t*)0x6000000030e9 = 0x0;
    *(uint8_t*)0x6000000030e8 = 0x0;
    *(uint8_t*)0x6000000030e7 = 0x0;
    *(uint8_t*)0x6000000030e6 = 0x0;
    *(uint8_t*)0x6000000030e5 = 0x0;
    *(uint8_t*)0x6000000030e4 = 0x0;
    *(uint8_t*)0x6000000030e3 = 0x0;
    *(uint8_t*)0x6000000030e2 = 0x0;
    *(uint8_t*)0x6000000030e1 = 0x0;
    *(uint128_t*)0x6000000030e0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x6000000030ff = 0x0;
    *(uint8_t*)0x6000000030fe = 0x0;
    *(uint8_t*)0x6000000030fd = 0x0;
    *(uint8_t*)0x6000000030fc = 0x0;
    *(uint8_t*)0x6000000030fb = 0x0;
    *(uint8_t*)0x6000000030fa = 0x0;
    *(uint8_t*)0x6000000030f9 = 0x0;
    *(uint8_t*)0x6000000030f8 = 0x0;
    *(uint8_t*)0x6000000030f7 = 0x0;
    *(uint8_t*)0x6000000030f6 = 0x0;
    *(uint8_t*)0x6000000030f5 = 0x0;
    *(uint8_t*)0x6000000030f4 = 0x0;
    *(uint8_t*)0x6000000030f3 = 0x0;
    *(uint8_t*)0x6000000030f2 = 0x0;
    *(uint8_t*)0x6000000030f1 = 0x0;
    *(uint128_t*)0x6000000030f0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000310f = 0x0;
    *(uint8_t*)0x60000000310e = 0x0;
    *(uint8_t*)0x60000000310d = 0x0;
    *(uint8_t*)0x60000000310c = 0x0;
    *(uint8_t*)0x60000000310b = 0x0;
    *(uint8_t*)0x60000000310a = 0x0;
    *(uint8_t*)0x600000003109 = 0x0;
    *(uint8_t*)0x600000003108 = 0x0;
    *(uint8_t*)0x600000003107 = 0x0;
    *(uint8_t*)0x600000003106 = 0x0;
    *(uint8_t*)0x600000003105 = 0x0;
    *(uint8_t*)0x600000003104 = 0x0;
    *(uint8_t*)0x600000003103 = 0x0;
    *(uint8_t*)0x600000003102 = 0x0;
    *(uint8_t*)0x600000003101 = 0x0;
    *(uint128_t*)0x600000003100 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000311f = 0x0;
    *(uint8_t*)0x60000000311e = 0x0;
    *(uint8_t*)0x60000000311d = 0x0;
    *(uint8_t*)0x60000000311c = 0x0;
    *(uint8_t*)0x60000000311b = 0x0;
    *(uint8_t*)0x60000000311a = 0x0;
    *(uint8_t*)0x600000003119 = 0x0;
    *(uint8_t*)0x600000003118 = 0x0;
    *(uint8_t*)0x600000003117 = 0x0;
    *(uint8_t*)0x600000003116 = 0x0;
    *(uint8_t*)0x600000003115 = 0x0;
    *(uint8_t*)0x600000003114 = 0x0;
    *(uint8_t*)0x600000003113 = 0x0;
    *(uint8_t*)0x600000003112 = 0x0;
    *(uint8_t*)0x600000003111 = 0x0;
    *(uint128_t*)0x600000003110 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000312f = 0x0;
    *(uint8_t*)0x60000000312e = 0x0;
    *(uint8_t*)0x60000000312d = 0x0;
    *(uint8_t*)0x60000000312c = 0x0;
    *(uint8_t*)0x60000000312b = 0x0;
    *(uint8_t*)0x60000000312a = 0x0;
    *(uint8_t*)0x600000003129 = 0x0;
    *(uint8_t*)0x600000003128 = 0x0;
    *(uint8_t*)0x600000003127 = 0x0;
    *(uint8_t*)0x600000003126 = 0x0;
    *(uint8_t*)0x600000003125 = 0x0;
    *(uint8_t*)0x600000003124 = 0x0;
    *(uint8_t*)0x600000003123 = 0x0;
    *(uint8_t*)0x600000003122 = 0x0;
    *(uint8_t*)0x600000003121 = 0x0;
    *(uint128_t*)0x600000003120 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000313f = 0x0;
    *(uint8_t*)0x60000000313e = 0x0;
    *(uint8_t*)0x60000000313d = 0x0;
    *(uint8_t*)0x60000000313c = 0x0;
    *(uint8_t*)0x60000000313b = 0x0;
    *(uint8_t*)0x60000000313a = 0x0;
    *(uint8_t*)0x600000003139 = 0x0;
    *(uint8_t*)0x600000003138 = 0x0;
    *(uint8_t*)0x600000003137 = 0x0;
    *(uint8_t*)0x600000003136 = 0x0;
    *(uint8_t*)0x600000003135 = 0x0;
    *(uint8_t*)0x600000003134 = 0x0;
    *(uint8_t*)0x600000003133 = 0x0;
    *(uint8_t*)0x600000003132 = 0x0;
    *(uint8_t*)0x600000003131 = 0x0;
    *(uint128_t*)0x600000003130 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x60000000314f = 0x0;
    *(uint8_t*)0x60000000314e = 0x0;
    *(uint8_t*)0x60000000314d = 0x0;
    *(uint8_t*)0x60000000314c = 0x0;
    *(uint8_t*)0x60000000314b = 0x0;
    *(uint8_t*)0x60000000314a = 0x0;
    *(uint8_t*)0x600000003149 = 0x0;
    *(uint8_t*)0x600000003148 = 0x0;
    *(uint8_t*)0x600000003147 = 0x0;
    *(uint8_t*)0x600000003146 = 0x0;
    *(uint8_t*)0x600000003145 = 0x0;
    *(uint8_t*)0x600000003144 = 0x0;
    *(uint8_t*)0x600000003143 = 0x0;
    *(uint8_t*)0x600000003142 = 0x0;
    *(uint8_t*)0x600000003141 = 0x0;
    *(uint128_t*)0x600000003140 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990b6d0;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x60000000315f = 0x0;
    *(uint8_t*)0x60000000315e = 0x0;
    *(uint8_t*)0x60000000315d = 0x0;
    *(uint8_t*)0x60000000315c = 0x0;
    *(uint8_t*)0x60000000315b = 0x0;
    *(uint8_t*)0x60000000315a = 0x0;
    *(uint8_t*)0x600000003159 = 0x0;
    *(uint8_t*)0x600000003158 = 0x0;
    *(uint8_t*)0x600000003157 = 0x0;
    *(uint8_t*)0x600000003156 = 0x0;
    *(uint8_t*)0x600000003155 = 0x0;
    *(uint8_t*)0x600000003154 = 0x0;
    *(uint8_t*)0x600000003153 = 0x0;
    *(uint8_t*)0x600000003152 = 0x0;
    *(uint8_t*)0x600000003151 = 0x0;
    *(uint128_t*)0x600000003150 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x60000000316f = 0x0;
    *(uint8_t*)0x60000000316e = 0x0;
    *(uint8_t*)0x60000000316d = 0x0;
    *(uint8_t*)0x60000000316c = 0x0;
    *(uint8_t*)0x60000000316b = 0x0;
    *(uint8_t*)0x60000000316a = 0x0;
    *(uint8_t*)0x600000003169 = 0x0;
    *(uint8_t*)0x600000003168 = 0x0;
    *(uint8_t*)0x600000003167 = 0x0;
    *(uint8_t*)0x600000003166 = 0x0;
    *(uint8_t*)0x600000003165 = 0x0;
    *(uint8_t*)0x600000003164 = 0x0;
    *(uint8_t*)0x600000003163 = 0x0;
    *(uint8_t*)0x600000003162 = 0x0;
    *(uint8_t*)0x600000003161 = 0x0;
    *(uint128_t*)0x600000003160 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x60000000317f = 0x0;
    *(uint8_t*)0x60000000317e = 0x0;
    *(uint8_t*)0x60000000317d = 0x0;
    *(uint8_t*)0x60000000317c = 0x0;
    *(uint8_t*)0x60000000317b = 0x0;
    *(uint8_t*)0x60000000317a = 0x0;
    *(uint8_t*)0x600000003179 = 0x0;
    *(uint8_t*)0x600000003178 = 0x0;
    *(uint8_t*)0x600000003177 = 0x0;
    *(uint8_t*)0x600000003176 = 0x0;
    *(uint8_t*)0x600000003175 = 0x0;
    *(uint8_t*)0x600000003174 = 0x0;
    *(uint8_t*)0x600000003173 = 0x0;
    *(uint8_t*)0x600000003172 = 0x0;
    *(uint8_t*)0x600000003171 = 0x0;
    *(uint128_t*)0x600000003170 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000318f = 0x0;
    *(uint8_t*)0x60000000318e = 0x0;
    *(uint8_t*)0x60000000318d = 0x0;
    *(uint8_t*)0x60000000318c = 0x0;
    *(uint8_t*)0x60000000318b = 0x0;
    *(uint8_t*)0x60000000318a = 0x0;
    *(uint8_t*)0x600000003189 = 0x0;
    *(uint8_t*)0x600000003188 = 0x0;
    *(uint8_t*)0x600000003187 = 0x0;
    *(uint8_t*)0x600000003186 = 0x0;
    *(uint8_t*)0x600000003185 = 0x0;
    *(uint8_t*)0x600000003184 = 0x0;
    *(uint8_t*)0x600000003183 = 0x0;
    *(uint8_t*)0x600000003182 = 0x0;
    *(uint8_t*)0x600000003181 = 0x0;
    *(uint128_t*)0x600000003180 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000319f = 0x0;
    *(uint8_t*)0x60000000319e = 0x0;
    *(uint8_t*)0x60000000319d = 0x0;
    *(uint8_t*)0x60000000319c = 0x0;
    *(uint8_t*)0x60000000319b = 0x0;
    *(uint8_t*)0x60000000319a = 0x0;
    *(uint8_t*)0x600000003199 = 0x0;
    *(uint8_t*)0x600000003198 = 0x0;
    *(uint8_t*)0x600000003197 = 0x0;
    *(uint8_t*)0x600000003196 = 0x0;
    *(uint8_t*)0x600000003195 = 0x0;
    *(uint8_t*)0x600000003194 = 0x0;
    *(uint8_t*)0x600000003193 = 0x0;
    *(uint8_t*)0x600000003192 = 0x0;
    *(uint8_t*)0x600000003191 = 0x0;
    *(uint128_t*)0x600000003190 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x6000000031af = 0x0;
    *(uint8_t*)0x6000000031ae = 0x0;
    *(uint8_t*)0x6000000031ad = 0x0;
    *(uint8_t*)0x6000000031ac = 0x0;
    *(uint8_t*)0x6000000031ab = 0x0;
    *(uint8_t*)0x6000000031aa = 0x0;
    *(uint8_t*)0x6000000031a9 = 0x0;
    *(uint8_t*)0x6000000031a8 = 0x0;
    *(uint8_t*)0x6000000031a7 = 0x0;
    *(uint8_t*)0x6000000031a6 = 0x0;
    *(uint8_t*)0x6000000031a5 = 0x0;
    *(uint8_t*)0x6000000031a4 = 0x0;
    *(uint8_t*)0x6000000031a3 = 0x0;
    *(uint8_t*)0x6000000031a2 = 0x0;
    *(uint8_t*)0x6000000031a1 = 0x0;
    *(uint128_t*)0x6000000031a0 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x6000000031bf = 0x0;
    *(uint8_t*)0x6000000031be = 0x0;
    *(uint8_t*)0x6000000031bd = 0x0;
    *(uint8_t*)0x6000000031bc = 0x0;
    *(uint8_t*)0x6000000031bb = 0x0;
    *(uint8_t*)0x6000000031ba = 0x0;
    *(uint8_t*)0x6000000031b9 = 0x0;
    *(uint8_t*)0x6000000031b8 = 0x0;
    *(uint8_t*)0x6000000031b7 = 0x0;
    *(uint8_t*)0x6000000031b6 = 0x0;
    *(uint8_t*)0x6000000031b5 = 0x0;
    *(uint8_t*)0x6000000031b4 = 0x0;
    *(uint8_t*)0x6000000031b3 = 0x0;
    *(uint8_t*)0x6000000031b2 = 0x0;
    *(uint8_t*)0x6000000031b1 = 0x0;
    *(uint128_t*)0x6000000031b0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x6000000031cf = 0x0;
    *(uint8_t*)0x6000000031ce = 0x0;
    *(uint8_t*)0x6000000031cd = 0x0;
    *(uint8_t*)0x6000000031cc = 0x0;
    *(uint8_t*)0x6000000031cb = 0x0;
    *(uint8_t*)0x6000000031ca = 0x0;
    *(uint8_t*)0x6000000031c9 = 0x0;
    *(uint8_t*)0x6000000031c8 = 0x0;
    *(uint8_t*)0x6000000031c7 = 0x0;
    *(uint8_t*)0x6000000031c6 = 0x0;
    *(uint8_t*)0x6000000031c5 = 0x0;
    *(uint8_t*)0x6000000031c4 = 0x0;
    *(uint8_t*)0x6000000031c3 = 0x0;
    *(uint8_t*)0x6000000031c2 = 0x0;
    *(uint8_t*)0x6000000031c1 = 0x0;
    *(uint128_t*)0x6000000031c0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990b650;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x6000000031df = 0x0;
    *(uint8_t*)0x6000000031de = 0x0;
    *(uint8_t*)0x6000000031dd = 0x0;
    *(uint8_t*)0x6000000031dc = 0x0;
    *(uint8_t*)0x6000000031db = 0x0;
    *(uint8_t*)0x6000000031da = 0x0;
    *(uint8_t*)0x6000000031d9 = 0x0;
    *(uint8_t*)0x6000000031d8 = 0x0;
    *(uint8_t*)0x6000000031d7 = 0x0;
    *(uint8_t*)0x6000000031d6 = 0x0;
    *(uint8_t*)0x6000000031d5 = 0x0;
    *(uint8_t*)0x6000000031d4 = 0x0;
    *(uint8_t*)0x6000000031d3 = 0x0;
    *(uint8_t*)0x6000000031d2 = 0x0;
    *(uint8_t*)0x6000000031d1 = 0x0;
    *(uint128_t*)0x6000000031d0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x6000000031ef = 0x0;
    *(uint8_t*)0x6000000031ee = 0x0;
    *(uint8_t*)0x6000000031ed = 0x0;
    *(uint8_t*)0x6000000031ec = 0x0;
    *(uint8_t*)0x6000000031eb = 0x0;
    *(uint8_t*)0x6000000031ea = 0x0;
    *(uint8_t*)0x6000000031e9 = 0x0;
    *(uint8_t*)0x6000000031e8 = 0x0;
    *(uint8_t*)0x6000000031e7 = 0x0;
    *(uint8_t*)0x6000000031e6 = 0x0;
    *(uint8_t*)0x6000000031e5 = 0x0;
    *(uint8_t*)0x6000000031e4 = 0x0;
    *(uint8_t*)0x6000000031e3 = 0x0;
    *(uint8_t*)0x6000000031e2 = 0x0;
    *(uint8_t*)0x6000000031e1 = 0x0;
    *(uint128_t*)0x6000000031e0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x6000000031ff = 0x0;
    *(uint8_t*)0x6000000031fe = 0x0;
    *(uint8_t*)0x6000000031fd = 0x0;
    *(uint8_t*)0x6000000031fc = 0x0;
    *(uint8_t*)0x6000000031fb = 0x0;
    *(uint8_t*)0x6000000031fa = 0x0;
    *(uint8_t*)0x6000000031f9 = 0x0;
    *(uint8_t*)0x6000000031f8 = 0x0;
    *(uint8_t*)0x6000000031f7 = 0x0;
    *(uint8_t*)0x6000000031f6 = 0x0;
    *(uint8_t*)0x6000000031f5 = 0x0;
    *(uint8_t*)0x6000000031f4 = 0x0;
    *(uint8_t*)0x6000000031f3 = 0x0;
    *(uint8_t*)0x6000000031f2 = 0x0;
    *(uint8_t*)0x6000000031f1 = 0x0;
    *(uint128_t*)0x6000000031f0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000320f = 0x0;
    *(uint8_t*)0x60000000320e = 0x0;
    *(uint8_t*)0x60000000320d = 0x0;
    *(uint8_t*)0x60000000320c = 0x0;
    *(uint8_t*)0x60000000320b = 0x0;
    *(uint8_t*)0x60000000320a = 0x0;
    *(uint8_t*)0x600000003209 = 0x0;
    *(uint8_t*)0x600000003208 = 0x0;
    *(uint8_t*)0x600000003207 = 0x0;
    *(uint8_t*)0x600000003206 = 0x0;
    *(uint8_t*)0x600000003205 = 0x0;
    *(uint8_t*)0x600000003204 = 0x0;
    *(uint8_t*)0x600000003203 = 0x0;
    *(uint8_t*)0x600000003202 = 0x0;
    *(uint8_t*)0x600000003201 = 0x0;
    *(uint128_t*)0x600000003200 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000321f = 0x0;
    *(uint8_t*)0x60000000321e = 0x0;
    *(uint8_t*)0x60000000321d = 0x0;
    *(uint8_t*)0x60000000321c = 0x0;
    *(uint8_t*)0x60000000321b = 0x0;
    *(uint8_t*)0x60000000321a = 0x0;
    *(uint8_t*)0x600000003219 = 0x0;
    *(uint8_t*)0x600000003218 = 0x0;
    *(uint8_t*)0x600000003217 = 0x0;
    *(uint8_t*)0x600000003216 = 0x0;
    *(uint8_t*)0x600000003215 = 0x0;
    *(uint8_t*)0x600000003214 = 0x0;
    *(uint8_t*)0x600000003213 = 0x0;
    *(uint8_t*)0x600000003212 = 0x0;
    *(uint8_t*)0x600000003211 = 0x0;
    *(uint128_t*)0x600000003210 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000322f = 0x0;
    *(uint8_t*)0x60000000322e = 0x0;
    *(uint8_t*)0x60000000322d = 0x0;
    *(uint8_t*)0x60000000322c = 0x0;
    *(uint8_t*)0x60000000322b = 0x0;
    *(uint8_t*)0x60000000322a = 0x0;
    *(uint8_t*)0x600000003229 = 0x0;
    *(uint8_t*)0x600000003228 = 0x0;
    *(uint8_t*)0x600000003227 = 0x0;
    *(uint8_t*)0x600000003226 = 0x0;
    *(uint8_t*)0x600000003225 = 0x0;
    *(uint8_t*)0x600000003224 = 0x0;
    *(uint8_t*)0x600000003223 = 0x0;
    *(uint8_t*)0x600000003222 = 0x0;
    *(uint8_t*)0x600000003221 = 0x0;
    *(uint128_t*)0x600000003220 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000323f = 0x0;
    *(uint8_t*)0x60000000323e = 0x0;
    *(uint8_t*)0x60000000323d = 0x0;
    *(uint8_t*)0x60000000323c = 0x0;
    *(uint8_t*)0x60000000323b = 0x0;
    *(uint8_t*)0x60000000323a = 0x0;
    *(uint8_t*)0x600000003239 = 0x0;
    *(uint8_t*)0x600000003238 = 0x0;
    *(uint8_t*)0x600000003237 = 0x0;
    *(uint8_t*)0x600000003236 = 0x0;
    *(uint8_t*)0x600000003235 = 0x0;
    *(uint8_t*)0x600000003234 = 0x0;
    *(uint8_t*)0x600000003233 = 0x0;
    *(uint8_t*)0x600000003232 = 0x0;
    *(uint8_t*)0x600000003231 = 0x0;
    *(uint128_t*)0x600000003230 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x60000000324f = 0x0;
    *(uint8_t*)0x60000000324e = 0x0;
    *(uint8_t*)0x60000000324d = 0x0;
    *(uint8_t*)0x60000000324c = 0x0;
    *(uint8_t*)0x60000000324b = 0x0;
    *(uint8_t*)0x60000000324a = 0x0;
    *(uint8_t*)0x600000003249 = 0x0;
    *(uint8_t*)0x600000003248 = 0x0;
    *(uint8_t*)0x600000003247 = 0x0;
    *(uint8_t*)0x600000003246 = 0x0;
    *(uint8_t*)0x600000003245 = 0x0;
    *(uint8_t*)0x600000003244 = 0x0;
    *(uint8_t*)0x600000003243 = 0x0;
    *(uint8_t*)0x600000003242 = 0x0;
    *(uint8_t*)0x600000003241 = 0x0;
    *(uint128_t*)0x600000003240 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990b5d0;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x60000000325f = 0x0;
    *(uint8_t*)0x60000000325e = 0x0;
    *(uint8_t*)0x60000000325d = 0x0;
    *(uint8_t*)0x60000000325c = 0x0;
    *(uint8_t*)0x60000000325b = 0x0;
    *(uint8_t*)0x60000000325a = 0x0;
    *(uint8_t*)0x600000003259 = 0x0;
    *(uint8_t*)0x600000003258 = 0x0;
    *(uint8_t*)0x600000003257 = 0x0;
    *(uint8_t*)0x600000003256 = 0x0;
    *(uint8_t*)0x600000003255 = 0x0;
    *(uint8_t*)0x600000003254 = 0x0;
    *(uint8_t*)0x600000003253 = 0x0;
    *(uint8_t*)0x600000003252 = 0x0;
    *(uint8_t*)0x600000003251 = 0x0;
    *(uint128_t*)0x600000003250 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x60000000326f = 0x0;
    *(uint8_t*)0x60000000326e = 0x0;
    *(uint8_t*)0x60000000326d = 0x0;
    *(uint8_t*)0x60000000326c = 0x0;
    *(uint8_t*)0x60000000326b = 0x0;
    *(uint8_t*)0x60000000326a = 0x0;
    *(uint8_t*)0x600000003269 = 0x0;
    *(uint8_t*)0x600000003268 = 0x0;
    *(uint8_t*)0x600000003267 = 0x0;
    *(uint8_t*)0x600000003266 = 0x0;
    *(uint8_t*)0x600000003265 = 0x0;
    *(uint8_t*)0x600000003264 = 0x0;
    *(uint8_t*)0x600000003263 = 0x0;
    *(uint8_t*)0x600000003262 = 0x0;
    *(uint8_t*)0x600000003261 = 0x0;
    *(uint128_t*)0x600000003260 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x60000000327f = 0x0;
    *(uint8_t*)0x60000000327e = 0x0;
    *(uint8_t*)0x60000000327d = 0x0;
    *(uint8_t*)0x60000000327c = 0x0;
    *(uint8_t*)0x60000000327b = 0x0;
    *(uint8_t*)0x60000000327a = 0x0;
    *(uint8_t*)0x600000003279 = 0x0;
    *(uint8_t*)0x600000003278 = 0x0;
    *(uint8_t*)0x600000003277 = 0x0;
    *(uint8_t*)0x600000003276 = 0x0;
    *(uint8_t*)0x600000003275 = 0x0;
    *(uint8_t*)0x600000003274 = 0x0;
    *(uint8_t*)0x600000003273 = 0x0;
    *(uint8_t*)0x600000003272 = 0x0;
    *(uint8_t*)0x600000003271 = 0x0;
    *(uint128_t*)0x600000003270 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000328f = 0x0;
    *(uint8_t*)0x60000000328e = 0x0;
    *(uint8_t*)0x60000000328d = 0x0;
    *(uint8_t*)0x60000000328c = 0x0;
    *(uint8_t*)0x60000000328b = 0x0;
    *(uint8_t*)0x60000000328a = 0x0;
    *(uint8_t*)0x600000003289 = 0x0;
    *(uint8_t*)0x600000003288 = 0x0;
    *(uint8_t*)0x600000003287 = 0x0;
    *(uint8_t*)0x600000003286 = 0x0;
    *(uint8_t*)0x600000003285 = 0x0;
    *(uint8_t*)0x600000003284 = 0x0;
    *(uint8_t*)0x600000003283 = 0x0;
    *(uint8_t*)0x600000003282 = 0x0;
    *(uint8_t*)0x600000003281 = 0x0;
    *(uint128_t*)0x600000003280 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000329f = 0x0;
    *(uint8_t*)0x60000000329e = 0x0;
    *(uint8_t*)0x60000000329d = 0x0;
    *(uint8_t*)0x60000000329c = 0x0;
    *(uint8_t*)0x60000000329b = 0x0;
    *(uint8_t*)0x60000000329a = 0x0;
    *(uint8_t*)0x600000003299 = 0x0;
    *(uint8_t*)0x600000003298 = 0x0;
    *(uint8_t*)0x600000003297 = 0x0;
    *(uint8_t*)0x600000003296 = 0x0;
    *(uint8_t*)0x600000003295 = 0x0;
    *(uint8_t*)0x600000003294 = 0x0;
    *(uint8_t*)0x600000003293 = 0x0;
    *(uint8_t*)0x600000003292 = 0x0;
    *(uint8_t*)0x600000003291 = 0x0;
    *(uint128_t*)0x600000003290 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x6000000032af = 0x0;
    *(uint8_t*)0x6000000032ae = 0x0;
    *(uint8_t*)0x6000000032ad = 0x0;
    *(uint8_t*)0x6000000032ac = 0x0;
    *(uint8_t*)0x6000000032ab = 0x0;
    *(uint8_t*)0x6000000032aa = 0x0;
    *(uint8_t*)0x6000000032a9 = 0x0;
    *(uint8_t*)0x6000000032a8 = 0x0;
    *(uint8_t*)0x6000000032a7 = 0x0;
    *(uint8_t*)0x6000000032a6 = 0x0;
    *(uint8_t*)0x6000000032a5 = 0x0;
    *(uint8_t*)0x6000000032a4 = 0x0;
    *(uint8_t*)0x6000000032a3 = 0x0;
    *(uint8_t*)0x6000000032a2 = 0x0;
    *(uint8_t*)0x6000000032a1 = 0x0;
    *(uint128_t*)0x6000000032a0 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x6000000032bf = 0x0;
    *(uint8_t*)0x6000000032be = 0x0;
    *(uint8_t*)0x6000000032bd = 0x0;
    *(uint8_t*)0x6000000032bc = 0x0;
    *(uint8_t*)0x6000000032bb = 0x0;
    *(uint8_t*)0x6000000032ba = 0x0;
    *(uint8_t*)0x6000000032b9 = 0x0;
    *(uint8_t*)0x6000000032b8 = 0x0;
    *(uint8_t*)0x6000000032b7 = 0x0;
    *(uint8_t*)0x6000000032b6 = 0x0;
    *(uint8_t*)0x6000000032b5 = 0x0;
    *(uint8_t*)0x6000000032b4 = 0x0;
    *(uint8_t*)0x6000000032b3 = 0x0;
    *(uint8_t*)0x6000000032b2 = 0x0;
    *(uint8_t*)0x6000000032b1 = 0x0;
    *(uint128_t*)0x6000000032b0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x6000000032cf = 0x0;
    *(uint8_t*)0x6000000032ce = 0x0;
    *(uint8_t*)0x6000000032cd = 0x0;
    *(uint8_t*)0x6000000032cc = 0x0;
    *(uint8_t*)0x6000000032cb = 0x0;
    *(uint8_t*)0x6000000032ca = 0x0;
    *(uint8_t*)0x6000000032c9 = 0x0;
    *(uint8_t*)0x6000000032c8 = 0x0;
    *(uint8_t*)0x6000000032c7 = 0x0;
    *(uint8_t*)0x6000000032c6 = 0x0;
    *(uint8_t*)0x6000000032c5 = 0x0;
    *(uint8_t*)0x6000000032c4 = 0x0;
    *(uint8_t*)0x6000000032c3 = 0x0;
    *(uint8_t*)0x6000000032c2 = 0x0;
    *(uint8_t*)0x6000000032c1 = 0x0;
    *(uint128_t*)0x6000000032c0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990b550;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x6000000032df = 0x0;
    *(uint8_t*)0x6000000032de = 0x0;
    *(uint8_t*)0x6000000032dd = 0x0;
    *(uint8_t*)0x6000000032dc = 0x0;
    *(uint8_t*)0x6000000032db = 0x0;
    *(uint8_t*)0x6000000032da = 0x0;
    *(uint8_t*)0x6000000032d9 = 0x0;
    *(uint8_t*)0x6000000032d8 = 0x0;
    *(uint8_t*)0x6000000032d7 = 0x0;
    *(uint8_t*)0x6000000032d6 = 0x0;
    *(uint8_t*)0x6000000032d5 = 0x0;
    *(uint8_t*)0x6000000032d4 = 0x0;
    *(uint8_t*)0x6000000032d3 = 0x0;
    *(uint8_t*)0x6000000032d2 = 0x0;
    *(uint8_t*)0x6000000032d1 = 0x0;
    *(uint128_t*)0x6000000032d0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x6000000032ef = 0x0;
    *(uint8_t*)0x6000000032ee = 0x0;
    *(uint8_t*)0x6000000032ed = 0x0;
    *(uint8_t*)0x6000000032ec = 0x0;
    *(uint8_t*)0x6000000032eb = 0x0;
    *(uint8_t*)0x6000000032ea = 0x0;
    *(uint8_t*)0x6000000032e9 = 0x0;
    *(uint8_t*)0x6000000032e8 = 0x0;
    *(uint8_t*)0x6000000032e7 = 0x0;
    *(uint8_t*)0x6000000032e6 = 0x0;
    *(uint8_t*)0x6000000032e5 = 0x0;
    *(uint8_t*)0x6000000032e4 = 0x0;
    *(uint8_t*)0x6000000032e3 = 0x0;
    *(uint8_t*)0x6000000032e2 = 0x0;
    *(uint8_t*)0x6000000032e1 = 0x0;
    *(uint128_t*)0x6000000032e0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x6000000032ff = 0x0;
    *(uint8_t*)0x6000000032fe = 0x0;
    *(uint8_t*)0x6000000032fd = 0x0;
    *(uint8_t*)0x6000000032fc = 0x0;
    *(uint8_t*)0x6000000032fb = 0x0;
    *(uint8_t*)0x6000000032fa = 0x0;
    *(uint8_t*)0x6000000032f9 = 0x0;
    *(uint8_t*)0x6000000032f8 = 0x0;
    *(uint8_t*)0x6000000032f7 = 0x0;
    *(uint8_t*)0x6000000032f6 = 0x0;
    *(uint8_t*)0x6000000032f5 = 0x0;
    *(uint8_t*)0x6000000032f4 = 0x0;
    *(uint8_t*)0x6000000032f3 = 0x0;
    *(uint8_t*)0x6000000032f2 = 0x0;
    *(uint8_t*)0x6000000032f1 = 0x0;
    *(uint128_t*)0x6000000032f0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000330f = 0x0;
    *(uint8_t*)0x60000000330e = 0x0;
    *(uint8_t*)0x60000000330d = 0x0;
    *(uint8_t*)0x60000000330c = 0x0;
    *(uint8_t*)0x60000000330b = 0x0;
    *(uint8_t*)0x60000000330a = 0x0;
    *(uint8_t*)0x600000003309 = 0x0;
    *(uint8_t*)0x600000003308 = 0x0;
    *(uint8_t*)0x600000003307 = 0x0;
    *(uint8_t*)0x600000003306 = 0x0;
    *(uint8_t*)0x600000003305 = 0x0;
    *(uint8_t*)0x600000003304 = 0x0;
    *(uint8_t*)0x600000003303 = 0x0;
    *(uint8_t*)0x600000003302 = 0x0;
    *(uint8_t*)0x600000003301 = 0x0;
    *(uint128_t*)0x600000003300 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000331f = 0x0;
    *(uint8_t*)0x60000000331e = 0x0;
    *(uint8_t*)0x60000000331d = 0x0;
    *(uint8_t*)0x60000000331c = 0x0;
    *(uint8_t*)0x60000000331b = 0x0;
    *(uint8_t*)0x60000000331a = 0x0;
    *(uint8_t*)0x600000003319 = 0x0;
    *(uint8_t*)0x600000003318 = 0x0;
    *(uint8_t*)0x600000003317 = 0x0;
    *(uint8_t*)0x600000003316 = 0x0;
    *(uint8_t*)0x600000003315 = 0x0;
    *(uint8_t*)0x600000003314 = 0x0;
    *(uint8_t*)0x600000003313 = 0x0;
    *(uint8_t*)0x600000003312 = 0x0;
    *(uint8_t*)0x600000003311 = 0x0;
    *(uint128_t*)0x600000003310 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000332f = 0x0;
    *(uint8_t*)0x60000000332e = 0x0;
    *(uint8_t*)0x60000000332d = 0x0;
    *(uint8_t*)0x60000000332c = 0x0;
    *(uint8_t*)0x60000000332b = 0x0;
    *(uint8_t*)0x60000000332a = 0x0;
    *(uint8_t*)0x600000003329 = 0x0;
    *(uint8_t*)0x600000003328 = 0x0;
    *(uint8_t*)0x600000003327 = 0x0;
    *(uint8_t*)0x600000003326 = 0x0;
    *(uint8_t*)0x600000003325 = 0x0;
    *(uint8_t*)0x600000003324 = 0x0;
    *(uint8_t*)0x600000003323 = 0x0;
    *(uint8_t*)0x600000003322 = 0x0;
    *(uint8_t*)0x600000003321 = 0x0;
    *(uint128_t*)0x600000003320 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000333f = 0x0;
    *(uint8_t*)0x60000000333e = 0x0;
    *(uint8_t*)0x60000000333d = 0x0;
    *(uint8_t*)0x60000000333c = 0x0;
    *(uint8_t*)0x60000000333b = 0x0;
    *(uint8_t*)0x60000000333a = 0x0;
    *(uint8_t*)0x600000003339 = 0x0;
    *(uint8_t*)0x600000003338 = 0x0;
    *(uint8_t*)0x600000003337 = 0x0;
    *(uint8_t*)0x600000003336 = 0x0;
    *(uint8_t*)0x600000003335 = 0x0;
    *(uint8_t*)0x600000003334 = 0x0;
    *(uint8_t*)0x600000003333 = 0x0;
    *(uint8_t*)0x600000003332 = 0x0;
    *(uint8_t*)0x600000003331 = 0x0;
    *(uint128_t*)0x600000003330 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x60000000334f = 0x0;
    *(uint8_t*)0x60000000334e = 0x0;
    *(uint8_t*)0x60000000334d = 0x0;
    *(uint8_t*)0x60000000334c = 0x0;
    *(uint8_t*)0x60000000334b = 0x0;
    *(uint8_t*)0x60000000334a = 0x0;
    *(uint8_t*)0x600000003349 = 0x0;
    *(uint8_t*)0x600000003348 = 0x0;
    *(uint8_t*)0x600000003347 = 0x0;
    *(uint8_t*)0x600000003346 = 0x0;
    *(uint8_t*)0x600000003345 = 0x0;
    *(uint8_t*)0x600000003344 = 0x0;
    *(uint8_t*)0x600000003343 = 0x0;
    *(uint8_t*)0x600000003342 = 0x0;
    *(uint8_t*)0x600000003341 = 0x0;
    *(uint128_t*)0x600000003340 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990b4d0;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x60000000335f = 0x0;
    *(uint8_t*)0x60000000335e = 0x0;
    *(uint8_t*)0x60000000335d = 0x0;
    *(uint8_t*)0x60000000335c = 0x0;
    *(uint8_t*)0x60000000335b = 0x0;
    *(uint8_t*)0x60000000335a = 0x0;
    *(uint8_t*)0x600000003359 = 0x0;
    *(uint8_t*)0x600000003358 = 0x0;
    *(uint8_t*)0x600000003357 = 0x0;
    *(uint8_t*)0x600000003356 = 0x0;
    *(uint8_t*)0x600000003355 = 0x0;
    *(uint8_t*)0x600000003354 = 0x0;
    *(uint8_t*)0x600000003353 = 0x0;
    *(uint8_t*)0x600000003352 = 0x0;
    *(uint8_t*)0x600000003351 = 0x0;
    *(uint128_t*)0x600000003350 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x60000000336f = 0x0;
    *(uint8_t*)0x60000000336e = 0x0;
    *(uint8_t*)0x60000000336d = 0x0;
    *(uint8_t*)0x60000000336c = 0x0;
    *(uint8_t*)0x60000000336b = 0x0;
    *(uint8_t*)0x60000000336a = 0x0;
    *(uint8_t*)0x600000003369 = 0x0;
    *(uint8_t*)0x600000003368 = 0x0;
    *(uint8_t*)0x600000003367 = 0x0;
    *(uint8_t*)0x600000003366 = 0x0;
    *(uint8_t*)0x600000003365 = 0x0;
    *(uint8_t*)0x600000003364 = 0x0;
    *(uint8_t*)0x600000003363 = 0x0;
    *(uint8_t*)0x600000003362 = 0x0;
    *(uint8_t*)0x600000003361 = 0x0;
    *(uint128_t*)0x600000003360 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x60000000337f = 0x0;
    *(uint8_t*)0x60000000337e = 0x0;
    *(uint8_t*)0x60000000337d = 0x0;
    *(uint8_t*)0x60000000337c = 0x0;
    *(uint8_t*)0x60000000337b = 0x0;
    *(uint8_t*)0x60000000337a = 0x0;
    *(uint8_t*)0x600000003379 = 0x0;
    *(uint8_t*)0x600000003378 = 0x0;
    *(uint8_t*)0x600000003377 = 0x0;
    *(uint8_t*)0x600000003376 = 0x0;
    *(uint8_t*)0x600000003375 = 0x0;
    *(uint8_t*)0x600000003374 = 0x0;
    *(uint8_t*)0x600000003373 = 0x0;
    *(uint8_t*)0x600000003372 = 0x0;
    *(uint8_t*)0x600000003371 = 0x0;
    *(uint128_t*)0x600000003370 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000338f = 0x0;
    *(uint8_t*)0x60000000338e = 0x0;
    *(uint8_t*)0x60000000338d = 0x0;
    *(uint8_t*)0x60000000338c = 0x0;
    *(uint8_t*)0x60000000338b = 0x0;
    *(uint8_t*)0x60000000338a = 0x0;
    *(uint8_t*)0x600000003389 = 0x0;
    *(uint8_t*)0x600000003388 = 0x0;
    *(uint8_t*)0x600000003387 = 0x0;
    *(uint8_t*)0x600000003386 = 0x0;
    *(uint8_t*)0x600000003385 = 0x0;
    *(uint8_t*)0x600000003384 = 0x0;
    *(uint8_t*)0x600000003383 = 0x0;
    *(uint8_t*)0x600000003382 = 0x0;
    *(uint8_t*)0x600000003381 = 0x0;
    *(uint128_t*)0x600000003380 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000339f = 0x0;
    *(uint8_t*)0x60000000339e = 0x0;
    *(uint8_t*)0x60000000339d = 0x0;
    *(uint8_t*)0x60000000339c = 0x0;
    *(uint8_t*)0x60000000339b = 0x0;
    *(uint8_t*)0x60000000339a = 0x0;
    *(uint8_t*)0x600000003399 = 0x0;
    *(uint8_t*)0x600000003398 = 0x0;
    *(uint8_t*)0x600000003397 = 0x0;
    *(uint8_t*)0x600000003396 = 0x0;
    *(uint8_t*)0x600000003395 = 0x0;
    *(uint8_t*)0x600000003394 = 0x0;
    *(uint8_t*)0x600000003393 = 0x0;
    *(uint8_t*)0x600000003392 = 0x0;
    *(uint8_t*)0x600000003391 = 0x0;
    *(uint128_t*)0x600000003390 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x6000000033af = 0x0;
    *(uint8_t*)0x6000000033ae = 0x0;
    *(uint8_t*)0x6000000033ad = 0x0;
    *(uint8_t*)0x6000000033ac = 0x0;
    *(uint8_t*)0x6000000033ab = 0x0;
    *(uint8_t*)0x6000000033aa = 0x0;
    *(uint8_t*)0x6000000033a9 = 0x0;
    *(uint8_t*)0x6000000033a8 = 0x0;
    *(uint8_t*)0x6000000033a7 = 0x0;
    *(uint8_t*)0x6000000033a6 = 0x0;
    *(uint8_t*)0x6000000033a5 = 0x0;
    *(uint8_t*)0x6000000033a4 = 0x0;
    *(uint8_t*)0x6000000033a3 = 0x0;
    *(uint8_t*)0x6000000033a2 = 0x0;
    *(uint8_t*)0x6000000033a1 = 0x0;
    *(uint128_t*)0x6000000033a0 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x6000000033bf = 0x0;
    *(uint8_t*)0x6000000033be = 0x0;
    *(uint8_t*)0x6000000033bd = 0x0;
    *(uint8_t*)0x6000000033bc = 0x0;
    *(uint8_t*)0x6000000033bb = 0x0;
    *(uint8_t*)0x6000000033ba = 0x0;
    *(uint8_t*)0x6000000033b9 = 0x0;
    *(uint8_t*)0x6000000033b8 = 0x0;
    *(uint8_t*)0x6000000033b7 = 0x0;
    *(uint8_t*)0x6000000033b6 = 0x0;
    *(uint8_t*)0x6000000033b5 = 0x0;
    *(uint8_t*)0x6000000033b4 = 0x0;
    *(uint8_t*)0x6000000033b3 = 0x0;
    *(uint8_t*)0x6000000033b2 = 0x0;
    *(uint8_t*)0x6000000033b1 = 0x0;
    *(uint128_t*)0x6000000033b0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x6000000033cf = 0x0;
    *(uint8_t*)0x6000000033ce = 0x0;
    *(uint8_t*)0x6000000033cd = 0x0;
    *(uint8_t*)0x6000000033cc = 0x0;
    *(uint8_t*)0x6000000033cb = 0x0;
    *(uint8_t*)0x6000000033ca = 0x0;
    *(uint8_t*)0x6000000033c9 = 0x0;
    *(uint8_t*)0x6000000033c8 = 0x0;
    *(uint8_t*)0x6000000033c7 = 0x0;
    *(uint8_t*)0x6000000033c6 = 0x0;
    *(uint8_t*)0x6000000033c5 = 0x0;
    *(uint8_t*)0x6000000033c4 = 0x0;
    *(uint8_t*)0x6000000033c3 = 0x0;
    *(uint8_t*)0x6000000033c2 = 0x0;
    *(uint8_t*)0x6000000033c1 = 0x0;
    *(uint128_t*)0x6000000033c0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990b450;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x6000000033df = 0x0;
    *(uint8_t*)0x6000000033de = 0x0;
    *(uint8_t*)0x6000000033dd = 0x0;
    *(uint8_t*)0x6000000033dc = 0x0;
    *(uint8_t*)0x6000000033db = 0x0;
    *(uint8_t*)0x6000000033da = 0x0;
    *(uint8_t*)0x6000000033d9 = 0x0;
    *(uint8_t*)0x6000000033d8 = 0x0;
    *(uint8_t*)0x6000000033d7 = 0x0;
    *(uint8_t*)0x6000000033d6 = 0x0;
    *(uint8_t*)0x6000000033d5 = 0x0;
    *(uint8_t*)0x6000000033d4 = 0x0;
    *(uint8_t*)0x6000000033d3 = 0x0;
    *(uint8_t*)0x6000000033d2 = 0x0;
    *(uint8_t*)0x6000000033d1 = 0x0;
    *(uint128_t*)0x6000000033d0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x6000000033ef = 0x0;
    *(uint8_t*)0x6000000033ee = 0x0;
    *(uint8_t*)0x6000000033ed = 0x0;
    *(uint8_t*)0x6000000033ec = 0x0;
    *(uint8_t*)0x6000000033eb = 0x0;
    *(uint8_t*)0x6000000033ea = 0x0;
    *(uint8_t*)0x6000000033e9 = 0x0;
    *(uint8_t*)0x6000000033e8 = 0x0;
    *(uint8_t*)0x6000000033e7 = 0x0;
    *(uint8_t*)0x6000000033e6 = 0x0;
    *(uint8_t*)0x6000000033e5 = 0x0;
    *(uint8_t*)0x6000000033e4 = 0x0;
    *(uint8_t*)0x6000000033e3 = 0x0;
    *(uint8_t*)0x6000000033e2 = 0x0;
    *(uint8_t*)0x6000000033e1 = 0x0;
    *(uint128_t*)0x6000000033e0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x6000000033ff = 0x0;
    *(uint8_t*)0x6000000033fe = 0x0;
    *(uint8_t*)0x6000000033fd = 0x0;
    *(uint8_t*)0x6000000033fc = 0x0;
    *(uint8_t*)0x6000000033fb = 0x0;
    *(uint8_t*)0x6000000033fa = 0x0;
    *(uint8_t*)0x6000000033f9 = 0x0;
    *(uint8_t*)0x6000000033f8 = 0x0;
    *(uint8_t*)0x6000000033f7 = 0x0;
    *(uint8_t*)0x6000000033f6 = 0x0;
    *(uint8_t*)0x6000000033f5 = 0x0;
    *(uint8_t*)0x6000000033f4 = 0x0;
    *(uint8_t*)0x6000000033f3 = 0x0;
    *(uint8_t*)0x6000000033f2 = 0x0;
    *(uint8_t*)0x6000000033f1 = 0x0;
    *(uint128_t*)0x6000000033f0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000340f = 0x0;
    *(uint8_t*)0x60000000340e = 0x0;
    *(uint8_t*)0x60000000340d = 0x0;
    *(uint8_t*)0x60000000340c = 0x0;
    *(uint8_t*)0x60000000340b = 0x0;
    *(uint8_t*)0x60000000340a = 0x0;
    *(uint8_t*)0x600000003409 = 0x0;
    *(uint8_t*)0x600000003408 = 0x0;
    *(uint8_t*)0x600000003407 = 0x0;
    *(uint8_t*)0x600000003406 = 0x0;
    *(uint8_t*)0x600000003405 = 0x0;
    *(uint8_t*)0x600000003404 = 0x0;
    *(uint8_t*)0x600000003403 = 0x0;
    *(uint8_t*)0x600000003402 = 0x0;
    *(uint8_t*)0x600000003401 = 0x0;
    *(uint128_t*)0x600000003400 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000341f = 0x0;
    *(uint8_t*)0x60000000341e = 0x0;
    *(uint8_t*)0x60000000341d = 0x0;
    *(uint8_t*)0x60000000341c = 0x0;
    *(uint8_t*)0x60000000341b = 0x0;
    *(uint8_t*)0x60000000341a = 0x0;
    *(uint8_t*)0x600000003419 = 0x0;
    *(uint8_t*)0x600000003418 = 0x0;
    *(uint8_t*)0x600000003417 = 0x0;
    *(uint8_t*)0x600000003416 = 0x0;
    *(uint8_t*)0x600000003415 = 0x0;
    *(uint8_t*)0x600000003414 = 0x0;
    *(uint8_t*)0x600000003413 = 0x0;
    *(uint8_t*)0x600000003412 = 0x0;
    *(uint8_t*)0x600000003411 = 0x0;
    *(uint128_t*)0x600000003410 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000342f = 0x0;
    *(uint8_t*)0x60000000342e = 0x0;
    *(uint8_t*)0x60000000342d = 0x0;
    *(uint8_t*)0x60000000342c = 0x0;
    *(uint8_t*)0x60000000342b = 0x0;
    *(uint8_t*)0x60000000342a = 0x0;
    *(uint8_t*)0x600000003429 = 0x0;
    *(uint8_t*)0x600000003428 = 0x0;
    *(uint8_t*)0x600000003427 = 0x0;
    *(uint8_t*)0x600000003426 = 0x0;
    *(uint8_t*)0x600000003425 = 0x0;
    *(uint8_t*)0x600000003424 = 0x0;
    *(uint8_t*)0x600000003423 = 0x0;
    *(uint8_t*)0x600000003422 = 0x0;
    *(uint8_t*)0x600000003421 = 0x0;
    *(uint128_t*)0x600000003420 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000343f = 0x0;
    *(uint8_t*)0x60000000343e = 0x0;
    *(uint8_t*)0x60000000343d = 0x0;
    *(uint8_t*)0x60000000343c = 0x0;
    *(uint8_t*)0x60000000343b = 0x0;
    *(uint8_t*)0x60000000343a = 0x0;
    *(uint8_t*)0x600000003439 = 0x0;
    *(uint8_t*)0x600000003438 = 0x0;
    *(uint8_t*)0x600000003437 = 0x0;
    *(uint8_t*)0x600000003436 = 0x0;
    *(uint8_t*)0x600000003435 = 0x0;
    *(uint8_t*)0x600000003434 = 0x0;
    *(uint8_t*)0x600000003433 = 0x0;
    *(uint8_t*)0x600000003432 = 0x0;
    *(uint8_t*)0x600000003431 = 0x0;
    *(uint128_t*)0x600000003430 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x60000000344f = 0x0;
    *(uint8_t*)0x60000000344e = 0x0;
    *(uint8_t*)0x60000000344d = 0x0;
    *(uint8_t*)0x60000000344c = 0x0;
    *(uint8_t*)0x60000000344b = 0x0;
    *(uint8_t*)0x60000000344a = 0x0;
    *(uint8_t*)0x600000003449 = 0x0;
    *(uint8_t*)0x600000003448 = 0x0;
    *(uint8_t*)0x600000003447 = 0x0;
    *(uint8_t*)0x600000003446 = 0x0;
    *(uint8_t*)0x600000003445 = 0x0;
    *(uint8_t*)0x600000003444 = 0x0;
    *(uint8_t*)0x600000003443 = 0x0;
    *(uint8_t*)0x600000003442 = 0x0;
    *(uint8_t*)0x600000003441 = 0x0;
    *(uint128_t*)0x600000003440 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990b3d0;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x60000000345f = 0x0;
    *(uint8_t*)0x60000000345e = 0x0;
    *(uint8_t*)0x60000000345d = 0x0;
    *(uint8_t*)0x60000000345c = 0x0;
    *(uint8_t*)0x60000000345b = 0x0;
    *(uint8_t*)0x60000000345a = 0x0;
    *(uint8_t*)0x600000003459 = 0x0;
    *(uint8_t*)0x600000003458 = 0x0;
    *(uint8_t*)0x600000003457 = 0x0;
    *(uint8_t*)0x600000003456 = 0x0;
    *(uint8_t*)0x600000003455 = 0x0;
    *(uint8_t*)0x600000003454 = 0x0;
    *(uint8_t*)0x600000003453 = 0x0;
    *(uint8_t*)0x600000003452 = 0x0;
    *(uint8_t*)0x600000003451 = 0x0;
    *(uint128_t*)0x600000003450 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x60000000346f = 0x0;
    *(uint8_t*)0x60000000346e = 0x0;
    *(uint8_t*)0x60000000346d = 0x0;
    *(uint8_t*)0x60000000346c = 0x0;
    *(uint8_t*)0x60000000346b = 0x0;
    *(uint8_t*)0x60000000346a = 0x0;
    *(uint8_t*)0x600000003469 = 0x0;
    *(uint8_t*)0x600000003468 = 0x0;
    *(uint8_t*)0x600000003467 = 0x0;
    *(uint8_t*)0x600000003466 = 0x0;
    *(uint8_t*)0x600000003465 = 0x0;
    *(uint8_t*)0x600000003464 = 0x0;
    *(uint8_t*)0x600000003463 = 0x0;
    *(uint8_t*)0x600000003462 = 0x0;
    *(uint8_t*)0x600000003461 = 0x0;
    *(uint128_t*)0x600000003460 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x60000000347f = 0x0;
    *(uint8_t*)0x60000000347e = 0x0;
    *(uint8_t*)0x60000000347d = 0x0;
    *(uint8_t*)0x60000000347c = 0x0;
    *(uint8_t*)0x60000000347b = 0x0;
    *(uint8_t*)0x60000000347a = 0x0;
    *(uint8_t*)0x600000003479 = 0x0;
    *(uint8_t*)0x600000003478 = 0x0;
    *(uint8_t*)0x600000003477 = 0x0;
    *(uint8_t*)0x600000003476 = 0x0;
    *(uint8_t*)0x600000003475 = 0x0;
    *(uint8_t*)0x600000003474 = 0x0;
    *(uint8_t*)0x600000003473 = 0x0;
    *(uint8_t*)0x600000003472 = 0x0;
    *(uint8_t*)0x600000003471 = 0x0;
    *(uint128_t*)0x600000003470 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000348f = 0x0;
    *(uint8_t*)0x60000000348e = 0x0;
    *(uint8_t*)0x60000000348d = 0x0;
    *(uint8_t*)0x60000000348c = 0x0;
    *(uint8_t*)0x60000000348b = 0x0;
    *(uint8_t*)0x60000000348a = 0x0;
    *(uint8_t*)0x600000003489 = 0x0;
    *(uint8_t*)0x600000003488 = 0x0;
    *(uint8_t*)0x600000003487 = 0x0;
    *(uint8_t*)0x600000003486 = 0x0;
    *(uint8_t*)0x600000003485 = 0x0;
    *(uint8_t*)0x600000003484 = 0x0;
    *(uint8_t*)0x600000003483 = 0x0;
    *(uint8_t*)0x600000003482 = 0x0;
    *(uint8_t*)0x600000003481 = 0x0;
    *(uint128_t*)0x600000003480 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000349f = 0x0;
    *(uint8_t*)0x60000000349e = 0x0;
    *(uint8_t*)0x60000000349d = 0x0;
    *(uint8_t*)0x60000000349c = 0x0;
    *(uint8_t*)0x60000000349b = 0x0;
    *(uint8_t*)0x60000000349a = 0x0;
    *(uint8_t*)0x600000003499 = 0x0;
    *(uint8_t*)0x600000003498 = 0x0;
    *(uint8_t*)0x600000003497 = 0x0;
    *(uint8_t*)0x600000003496 = 0x0;
    *(uint8_t*)0x600000003495 = 0x0;
    *(uint8_t*)0x600000003494 = 0x0;
    *(uint8_t*)0x600000003493 = 0x0;
    *(uint8_t*)0x600000003492 = 0x0;
    *(uint8_t*)0x600000003491 = 0x0;
    *(uint128_t*)0x600000003490 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x6000000034af = 0x0;
    *(uint8_t*)0x6000000034ae = 0x0;
    *(uint8_t*)0x6000000034ad = 0x0;
    *(uint8_t*)0x6000000034ac = 0x0;
    *(uint8_t*)0x6000000034ab = 0x0;
    *(uint8_t*)0x6000000034aa = 0x0;
    *(uint8_t*)0x6000000034a9 = 0x0;
    *(uint8_t*)0x6000000034a8 = 0x0;
    *(uint8_t*)0x6000000034a7 = 0x0;
    *(uint8_t*)0x6000000034a6 = 0x0;
    *(uint8_t*)0x6000000034a5 = 0x0;
    *(uint8_t*)0x6000000034a4 = 0x0;
    *(uint8_t*)0x6000000034a3 = 0x0;
    *(uint8_t*)0x6000000034a2 = 0x0;
    *(uint8_t*)0x6000000034a1 = 0x0;
    *(uint128_t*)0x6000000034a0 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x6000000034bf = 0x0;
    *(uint8_t*)0x6000000034be = 0x0;
    *(uint8_t*)0x6000000034bd = 0x0;
    *(uint8_t*)0x6000000034bc = 0x0;
    *(uint8_t*)0x6000000034bb = 0x0;
    *(uint8_t*)0x6000000034ba = 0x0;
    *(uint8_t*)0x6000000034b9 = 0x0;
    *(uint8_t*)0x6000000034b8 = 0x0;
    *(uint8_t*)0x6000000034b7 = 0x0;
    *(uint8_t*)0x6000000034b6 = 0x0;
    *(uint8_t*)0x6000000034b5 = 0x0;
    *(uint8_t*)0x6000000034b4 = 0x0;
    *(uint8_t*)0x6000000034b3 = 0x0;
    *(uint8_t*)0x6000000034b2 = 0x0;
    *(uint8_t*)0x6000000034b1 = 0x0;
    *(uint128_t*)0x6000000034b0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x6000000034cf = 0x0;
    *(uint8_t*)0x6000000034ce = 0x0;
    *(uint8_t*)0x6000000034cd = 0x0;
    *(uint8_t*)0x6000000034cc = 0x0;
    *(uint8_t*)0x6000000034cb = 0x0;
    *(uint8_t*)0x6000000034ca = 0x0;
    *(uint8_t*)0x6000000034c9 = 0x0;
    *(uint8_t*)0x6000000034c8 = 0x0;
    *(uint8_t*)0x6000000034c7 = 0x0;
    *(uint8_t*)0x6000000034c6 = 0x0;
    *(uint8_t*)0x6000000034c5 = 0x0;
    *(uint8_t*)0x6000000034c4 = 0x0;
    *(uint8_t*)0x6000000034c3 = 0x0;
    *(uint8_t*)0x6000000034c2 = 0x0;
    *(uint8_t*)0x6000000034c1 = 0x0;
    *(uint128_t*)0x6000000034c0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990b350;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x6000000034df = 0x0;
    *(uint8_t*)0x6000000034de = 0x0;
    *(uint8_t*)0x6000000034dd = 0x0;
    *(uint8_t*)0x6000000034dc = 0x0;
    *(uint8_t*)0x6000000034db = 0x0;
    *(uint8_t*)0x6000000034da = 0x0;
    *(uint8_t*)0x6000000034d9 = 0x0;
    *(uint8_t*)0x6000000034d8 = 0x0;
    *(uint8_t*)0x6000000034d7 = 0x0;
    *(uint8_t*)0x6000000034d6 = 0x0;
    *(uint8_t*)0x6000000034d5 = 0x0;
    *(uint8_t*)0x6000000034d4 = 0x0;
    *(uint8_t*)0x6000000034d3 = 0x0;
    *(uint8_t*)0x6000000034d2 = 0x0;
    *(uint8_t*)0x6000000034d1 = 0x0;
    *(uint128_t*)0x6000000034d0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x6000000034ef = 0x0;
    *(uint8_t*)0x6000000034ee = 0x0;
    *(uint8_t*)0x6000000034ed = 0x0;
    *(uint8_t*)0x6000000034ec = 0x0;
    *(uint8_t*)0x6000000034eb = 0x0;
    *(uint8_t*)0x6000000034ea = 0x0;
    *(uint8_t*)0x6000000034e9 = 0x0;
    *(uint8_t*)0x6000000034e8 = 0x0;
    *(uint8_t*)0x6000000034e7 = 0x0;
    *(uint8_t*)0x6000000034e6 = 0x0;
    *(uint8_t*)0x6000000034e5 = 0x0;
    *(uint8_t*)0x6000000034e4 = 0x0;
    *(uint8_t*)0x6000000034e3 = 0x0;
    *(uint8_t*)0x6000000034e2 = 0x0;
    *(uint8_t*)0x6000000034e1 = 0x0;
    *(uint128_t*)0x6000000034e0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x6000000034ff = 0x0;
    *(uint8_t*)0x6000000034fe = 0x0;
    *(uint8_t*)0x6000000034fd = 0x0;
    *(uint8_t*)0x6000000034fc = 0x0;
    *(uint8_t*)0x6000000034fb = 0x0;
    *(uint8_t*)0x6000000034fa = 0x0;
    *(uint8_t*)0x6000000034f9 = 0x0;
    *(uint8_t*)0x6000000034f8 = 0x0;
    *(uint8_t*)0x6000000034f7 = 0x0;
    *(uint8_t*)0x6000000034f6 = 0x0;
    *(uint8_t*)0x6000000034f5 = 0x0;
    *(uint8_t*)0x6000000034f4 = 0x0;
    *(uint8_t*)0x6000000034f3 = 0x0;
    *(uint8_t*)0x6000000034f2 = 0x0;
    *(uint8_t*)0x6000000034f1 = 0x0;
    *(uint128_t*)0x6000000034f0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000350f = 0x0;
    *(uint8_t*)0x60000000350e = 0x0;
    *(uint8_t*)0x60000000350d = 0x0;
    *(uint8_t*)0x60000000350c = 0x0;
    *(uint8_t*)0x60000000350b = 0x0;
    *(uint8_t*)0x60000000350a = 0x0;
    *(uint8_t*)0x600000003509 = 0x0;
    *(uint8_t*)0x600000003508 = 0x0;
    *(uint8_t*)0x600000003507 = 0x0;
    *(uint8_t*)0x600000003506 = 0x0;
    *(uint8_t*)0x600000003505 = 0x0;
    *(uint8_t*)0x600000003504 = 0x0;
    *(uint8_t*)0x600000003503 = 0x0;
    *(uint8_t*)0x600000003502 = 0x0;
    *(uint8_t*)0x600000003501 = 0x0;
    *(uint128_t*)0x600000003500 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000351f = 0x0;
    *(uint8_t*)0x60000000351e = 0x0;
    *(uint8_t*)0x60000000351d = 0x0;
    *(uint8_t*)0x60000000351c = 0x0;
    *(uint8_t*)0x60000000351b = 0x0;
    *(uint8_t*)0x60000000351a = 0x0;
    *(uint8_t*)0x600000003519 = 0x0;
    *(uint8_t*)0x600000003518 = 0x0;
    *(uint8_t*)0x600000003517 = 0x0;
    *(uint8_t*)0x600000003516 = 0x0;
    *(uint8_t*)0x600000003515 = 0x0;
    *(uint8_t*)0x600000003514 = 0x0;
    *(uint8_t*)0x600000003513 = 0x0;
    *(uint8_t*)0x600000003512 = 0x0;
    *(uint8_t*)0x600000003511 = 0x0;
    *(uint128_t*)0x600000003510 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000352f = 0x0;
    *(uint8_t*)0x60000000352e = 0x0;
    *(uint8_t*)0x60000000352d = 0x0;
    *(uint8_t*)0x60000000352c = 0x0;
    *(uint8_t*)0x60000000352b = 0x0;
    *(uint8_t*)0x60000000352a = 0x0;
    *(uint8_t*)0x600000003529 = 0x0;
    *(uint8_t*)0x600000003528 = 0x0;
    *(uint8_t*)0x600000003527 = 0x0;
    *(uint8_t*)0x600000003526 = 0x0;
    *(uint8_t*)0x600000003525 = 0x0;
    *(uint8_t*)0x600000003524 = 0x0;
    *(uint8_t*)0x600000003523 = 0x0;
    *(uint8_t*)0x600000003522 = 0x0;
    *(uint8_t*)0x600000003521 = 0x0;
    *(uint128_t*)0x600000003520 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000353f = 0x0;
    *(uint8_t*)0x60000000353e = 0x0;
    *(uint8_t*)0x60000000353d = 0x0;
    *(uint8_t*)0x60000000353c = 0x0;
    *(uint8_t*)0x60000000353b = 0x0;
    *(uint8_t*)0x60000000353a = 0x0;
    *(uint8_t*)0x600000003539 = 0x0;
    *(uint8_t*)0x600000003538 = 0x0;
    *(uint8_t*)0x600000003537 = 0x0;
    *(uint8_t*)0x600000003536 = 0x0;
    *(uint8_t*)0x600000003535 = 0x0;
    *(uint8_t*)0x600000003534 = 0x0;
    *(uint8_t*)0x600000003533 = 0x0;
    *(uint8_t*)0x600000003532 = 0x0;
    *(uint8_t*)0x600000003531 = 0x0;
    *(uint128_t*)0x600000003530 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x60000000354f = 0x0;
    *(uint8_t*)0x60000000354e = 0x0;
    *(uint8_t*)0x60000000354d = 0x0;
    *(uint8_t*)0x60000000354c = 0x0;
    *(uint8_t*)0x60000000354b = 0x0;
    *(uint8_t*)0x60000000354a = 0x0;
    *(uint8_t*)0x600000003549 = 0x0;
    *(uint8_t*)0x600000003548 = 0x0;
    *(uint8_t*)0x600000003547 = 0x0;
    *(uint8_t*)0x600000003546 = 0x0;
    *(uint8_t*)0x600000003545 = 0x0;
    *(uint8_t*)0x600000003544 = 0x0;
    *(uint8_t*)0x600000003543 = 0x0;
    *(uint8_t*)0x600000003542 = 0x0;
    *(uint8_t*)0x600000003541 = 0x0;
    *(uint128_t*)0x600000003540 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990b2d0;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x60000000355f = 0x0;
    *(uint8_t*)0x60000000355e = 0x0;
    *(uint8_t*)0x60000000355d = 0x0;
    *(uint8_t*)0x60000000355c = 0x0;
    *(uint8_t*)0x60000000355b = 0x0;
    *(uint8_t*)0x60000000355a = 0x0;
    *(uint8_t*)0x600000003559 = 0x0;
    *(uint8_t*)0x600000003558 = 0x0;
    *(uint8_t*)0x600000003557 = 0x0;
    *(uint8_t*)0x600000003556 = 0x0;
    *(uint8_t*)0x600000003555 = 0x0;
    *(uint8_t*)0x600000003554 = 0x0;
    *(uint8_t*)0x600000003553 = 0x0;
    *(uint8_t*)0x600000003552 = 0x0;
    *(uint8_t*)0x600000003551 = 0x0;
    *(uint128_t*)0x600000003550 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x60000000356f = 0x0;
    *(uint8_t*)0x60000000356e = 0x0;
    *(uint8_t*)0x60000000356d = 0x0;
    *(uint8_t*)0x60000000356c = 0x0;
    *(uint8_t*)0x60000000356b = 0x0;
    *(uint8_t*)0x60000000356a = 0x0;
    *(uint8_t*)0x600000003569 = 0x0;
    *(uint8_t*)0x600000003568 = 0x0;
    *(uint8_t*)0x600000003567 = 0x0;
    *(uint8_t*)0x600000003566 = 0x0;
    *(uint8_t*)0x600000003565 = 0x0;
    *(uint8_t*)0x600000003564 = 0x0;
    *(uint8_t*)0x600000003563 = 0x0;
    *(uint8_t*)0x600000003562 = 0x0;
    *(uint8_t*)0x600000003561 = 0x0;
    *(uint128_t*)0x600000003560 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x60000000357f = 0x0;
    *(uint8_t*)0x60000000357e = 0x0;
    *(uint8_t*)0x60000000357d = 0x0;
    *(uint8_t*)0x60000000357c = 0x0;
    *(uint8_t*)0x60000000357b = 0x0;
    *(uint8_t*)0x60000000357a = 0x0;
    *(uint8_t*)0x600000003579 = 0x0;
    *(uint8_t*)0x600000003578 = 0x0;
    *(uint8_t*)0x600000003577 = 0x0;
    *(uint8_t*)0x600000003576 = 0x0;
    *(uint8_t*)0x600000003575 = 0x0;
    *(uint8_t*)0x600000003574 = 0x0;
    *(uint8_t*)0x600000003573 = 0x0;
    *(uint8_t*)0x600000003572 = 0x0;
    *(uint8_t*)0x600000003571 = 0x0;
    *(uint128_t*)0x600000003570 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000358f = 0x0;
    *(uint8_t*)0x60000000358e = 0x0;
    *(uint8_t*)0x60000000358d = 0x0;
    *(uint8_t*)0x60000000358c = 0x0;
    *(uint8_t*)0x60000000358b = 0x0;
    *(uint8_t*)0x60000000358a = 0x0;
    *(uint8_t*)0x600000003589 = 0x0;
    *(uint8_t*)0x600000003588 = 0x0;
    *(uint8_t*)0x600000003587 = 0x0;
    *(uint8_t*)0x600000003586 = 0x0;
    *(uint8_t*)0x600000003585 = 0x0;
    *(uint8_t*)0x600000003584 = 0x0;
    *(uint8_t*)0x600000003583 = 0x0;
    *(uint8_t*)0x600000003582 = 0x0;
    *(uint8_t*)0x600000003581 = 0x0;
    *(uint128_t*)0x600000003580 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000359f = 0x0;
    *(uint8_t*)0x60000000359e = 0x0;
    *(uint8_t*)0x60000000359d = 0x0;
    *(uint8_t*)0x60000000359c = 0x0;
    *(uint8_t*)0x60000000359b = 0x0;
    *(uint8_t*)0x60000000359a = 0x0;
    *(uint8_t*)0x600000003599 = 0x0;
    *(uint8_t*)0x600000003598 = 0x0;
    *(uint8_t*)0x600000003597 = 0x0;
    *(uint8_t*)0x600000003596 = 0x0;
    *(uint8_t*)0x600000003595 = 0x0;
    *(uint8_t*)0x600000003594 = 0x0;
    *(uint8_t*)0x600000003593 = 0x0;
    *(uint8_t*)0x600000003592 = 0x0;
    *(uint8_t*)0x600000003591 = 0x0;
    *(uint128_t*)0x600000003590 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x6000000035af = 0x0;
    *(uint8_t*)0x6000000035ae = 0x0;
    *(uint8_t*)0x6000000035ad = 0x0;
    *(uint8_t*)0x6000000035ac = 0x0;
    *(uint8_t*)0x6000000035ab = 0x0;
    *(uint8_t*)0x6000000035aa = 0x0;
    *(uint8_t*)0x6000000035a9 = 0x0;
    *(uint8_t*)0x6000000035a8 = 0x0;
    *(uint8_t*)0x6000000035a7 = 0x0;
    *(uint8_t*)0x6000000035a6 = 0x0;
    *(uint8_t*)0x6000000035a5 = 0x0;
    *(uint8_t*)0x6000000035a4 = 0x0;
    *(uint8_t*)0x6000000035a3 = 0x0;
    *(uint8_t*)0x6000000035a2 = 0x0;
    *(uint8_t*)0x6000000035a1 = 0x0;
    *(uint128_t*)0x6000000035a0 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x6000000035bf = 0x0;
    *(uint8_t*)0x6000000035be = 0x0;
    *(uint8_t*)0x6000000035bd = 0x0;
    *(uint8_t*)0x6000000035bc = 0x0;
    *(uint8_t*)0x6000000035bb = 0x0;
    *(uint8_t*)0x6000000035ba = 0x0;
    *(uint8_t*)0x6000000035b9 = 0x0;
    *(uint8_t*)0x6000000035b8 = 0x0;
    *(uint8_t*)0x6000000035b7 = 0x0;
    *(uint8_t*)0x6000000035b6 = 0x0;
    *(uint8_t*)0x6000000035b5 = 0x0;
    *(uint8_t*)0x6000000035b4 = 0x0;
    *(uint8_t*)0x6000000035b3 = 0x0;
    *(uint8_t*)0x6000000035b2 = 0x0;
    *(uint8_t*)0x6000000035b1 = 0x0;
    *(uint128_t*)0x6000000035b0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x6000000035cf = 0x0;
    *(uint8_t*)0x6000000035ce = 0x0;
    *(uint8_t*)0x6000000035cd = 0x0;
    *(uint8_t*)0x6000000035cc = 0x0;
    *(uint8_t*)0x6000000035cb = 0x0;
    *(uint8_t*)0x6000000035ca = 0x0;
    *(uint8_t*)0x6000000035c9 = 0x0;
    *(uint8_t*)0x6000000035c8 = 0x0;
    *(uint8_t*)0x6000000035c7 = 0x0;
    *(uint8_t*)0x6000000035c6 = 0x0;
    *(uint8_t*)0x6000000035c5 = 0x0;
    *(uint8_t*)0x6000000035c4 = 0x0;
    *(uint8_t*)0x6000000035c3 = 0x0;
    *(uint8_t*)0x6000000035c2 = 0x0;
    *(uint8_t*)0x6000000035c1 = 0x0;
    *(uint128_t*)0x6000000035c0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990b250;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x6000000035df = 0x0;
    *(uint8_t*)0x6000000035de = 0x0;
    *(uint8_t*)0x6000000035dd = 0x0;
    *(uint8_t*)0x6000000035dc = 0x0;
    *(uint8_t*)0x6000000035db = 0x0;
    *(uint8_t*)0x6000000035da = 0x0;
    *(uint8_t*)0x6000000035d9 = 0x0;
    *(uint8_t*)0x6000000035d8 = 0x0;
    *(uint8_t*)0x6000000035d7 = 0x0;
    *(uint8_t*)0x6000000035d6 = 0x0;
    *(uint8_t*)0x6000000035d5 = 0x0;
    *(uint8_t*)0x6000000035d4 = 0x0;
    *(uint8_t*)0x6000000035d3 = 0x0;
    *(uint8_t*)0x6000000035d2 = 0x0;
    *(uint8_t*)0x6000000035d1 = 0x0;
    *(uint128_t*)0x6000000035d0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x6000000035ef = 0x0;
    *(uint8_t*)0x6000000035ee = 0x0;
    *(uint8_t*)0x6000000035ed = 0x0;
    *(uint8_t*)0x6000000035ec = 0x0;
    *(uint8_t*)0x6000000035eb = 0x0;
    *(uint8_t*)0x6000000035ea = 0x0;
    *(uint8_t*)0x6000000035e9 = 0x0;
    *(uint8_t*)0x6000000035e8 = 0x0;
    *(uint8_t*)0x6000000035e7 = 0x0;
    *(uint8_t*)0x6000000035e6 = 0x0;
    *(uint8_t*)0x6000000035e5 = 0x0;
    *(uint8_t*)0x6000000035e4 = 0x0;
    *(uint8_t*)0x6000000035e3 = 0x0;
    *(uint8_t*)0x6000000035e2 = 0x0;
    *(uint8_t*)0x6000000035e1 = 0x0;
    *(uint128_t*)0x6000000035e0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x6000000035ff = 0x0;
    *(uint8_t*)0x6000000035fe = 0x0;
    *(uint8_t*)0x6000000035fd = 0x0;
    *(uint8_t*)0x6000000035fc = 0x0;
    *(uint8_t*)0x6000000035fb = 0x0;
    *(uint8_t*)0x6000000035fa = 0x0;
    *(uint8_t*)0x6000000035f9 = 0x0;
    *(uint8_t*)0x6000000035f8 = 0x0;
    *(uint8_t*)0x6000000035f7 = 0x0;
    *(uint8_t*)0x6000000035f6 = 0x0;
    *(uint8_t*)0x6000000035f5 = 0x0;
    *(uint8_t*)0x6000000035f4 = 0x0;
    *(uint8_t*)0x6000000035f3 = 0x0;
    *(uint8_t*)0x6000000035f2 = 0x0;
    *(uint8_t*)0x6000000035f1 = 0x0;
    *(uint128_t*)0x6000000035f0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000360f = 0x0;
    *(uint8_t*)0x60000000360e = 0x0;
    *(uint8_t*)0x60000000360d = 0x0;
    *(uint8_t*)0x60000000360c = 0x0;
    *(uint8_t*)0x60000000360b = 0x0;
    *(uint8_t*)0x60000000360a = 0x0;
    *(uint8_t*)0x600000003609 = 0x0;
    *(uint8_t*)0x600000003608 = 0x0;
    *(uint8_t*)0x600000003607 = 0x0;
    *(uint8_t*)0x600000003606 = 0x0;
    *(uint8_t*)0x600000003605 = 0x0;
    *(uint8_t*)0x600000003604 = 0x0;
    *(uint8_t*)0x600000003603 = 0x0;
    *(uint8_t*)0x600000003602 = 0x0;
    *(uint8_t*)0x600000003601 = 0x0;
    *(uint128_t*)0x600000003600 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000361f = 0x0;
    *(uint8_t*)0x60000000361e = 0x0;
    *(uint8_t*)0x60000000361d = 0x0;
    *(uint8_t*)0x60000000361c = 0x0;
    *(uint8_t*)0x60000000361b = 0x0;
    *(uint8_t*)0x60000000361a = 0x0;
    *(uint8_t*)0x600000003619 = 0x0;
    *(uint8_t*)0x600000003618 = 0x0;
    *(uint8_t*)0x600000003617 = 0x0;
    *(uint8_t*)0x600000003616 = 0x0;
    *(uint8_t*)0x600000003615 = 0x0;
    *(uint8_t*)0x600000003614 = 0x0;
    *(uint8_t*)0x600000003613 = 0x0;
    *(uint8_t*)0x600000003612 = 0x0;
    *(uint8_t*)0x600000003611 = 0x0;
    *(uint128_t*)0x600000003610 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000362f = 0x0;
    *(uint8_t*)0x60000000362e = 0x0;
    *(uint8_t*)0x60000000362d = 0x0;
    *(uint8_t*)0x60000000362c = 0x0;
    *(uint8_t*)0x60000000362b = 0x0;
    *(uint8_t*)0x60000000362a = 0x0;
    *(uint8_t*)0x600000003629 = 0x0;
    *(uint8_t*)0x600000003628 = 0x0;
    *(uint8_t*)0x600000003627 = 0x0;
    *(uint8_t*)0x600000003626 = 0x0;
    *(uint8_t*)0x600000003625 = 0x0;
    *(uint8_t*)0x600000003624 = 0x0;
    *(uint8_t*)0x600000003623 = 0x0;
    *(uint8_t*)0x600000003622 = 0x0;
    *(uint8_t*)0x600000003621 = 0x0;
    *(uint128_t*)0x600000003620 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000363f = 0x0;
    *(uint8_t*)0x60000000363e = 0x0;
    *(uint8_t*)0x60000000363d = 0x0;
    *(uint8_t*)0x60000000363c = 0x0;
    *(uint8_t*)0x60000000363b = 0x0;
    *(uint8_t*)0x60000000363a = 0x0;
    *(uint8_t*)0x600000003639 = 0x0;
    *(uint8_t*)0x600000003638 = 0x0;
    *(uint8_t*)0x600000003637 = 0x0;
    *(uint8_t*)0x600000003636 = 0x0;
    *(uint8_t*)0x600000003635 = 0x0;
    *(uint8_t*)0x600000003634 = 0x0;
    *(uint8_t*)0x600000003633 = 0x0;
    *(uint8_t*)0x600000003632 = 0x0;
    *(uint8_t*)0x600000003631 = 0x0;
    *(uint128_t*)0x600000003630 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x60000000364f = 0x0;
    *(uint8_t*)0x60000000364e = 0x0;
    *(uint8_t*)0x60000000364d = 0x0;
    *(uint8_t*)0x60000000364c = 0x0;
    *(uint8_t*)0x60000000364b = 0x0;
    *(uint8_t*)0x60000000364a = 0x0;
    *(uint8_t*)0x600000003649 = 0x0;
    *(uint8_t*)0x600000003648 = 0x0;
    *(uint8_t*)0x600000003647 = 0x0;
    *(uint8_t*)0x600000003646 = 0x0;
    *(uint8_t*)0x600000003645 = 0x0;
    *(uint8_t*)0x600000003644 = 0x0;
    *(uint8_t*)0x600000003643 = 0x0;
    *(uint8_t*)0x600000003642 = 0x0;
    *(uint8_t*)0x600000003641 = 0x0;
    *(uint128_t*)0x600000003640 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990b1d0;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x60000000365f = 0x0;
    *(uint8_t*)0x60000000365e = 0x0;
    *(uint8_t*)0x60000000365d = 0x0;
    *(uint8_t*)0x60000000365c = 0x0;
    *(uint8_t*)0x60000000365b = 0x0;
    *(uint8_t*)0x60000000365a = 0x0;
    *(uint8_t*)0x600000003659 = 0x0;
    *(uint8_t*)0x600000003658 = 0x0;
    *(uint8_t*)0x600000003657 = 0x0;
    *(uint8_t*)0x600000003656 = 0x0;
    *(uint8_t*)0x600000003655 = 0x0;
    *(uint8_t*)0x600000003654 = 0x0;
    *(uint8_t*)0x600000003653 = 0x0;
    *(uint8_t*)0x600000003652 = 0x0;
    *(uint8_t*)0x600000003651 = 0x0;
    *(uint128_t*)0x600000003650 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x60000000366f = 0x0;
    *(uint8_t*)0x60000000366e = 0x0;
    *(uint8_t*)0x60000000366d = 0x0;
    *(uint8_t*)0x60000000366c = 0x0;
    *(uint8_t*)0x60000000366b = 0x0;
    *(uint8_t*)0x60000000366a = 0x0;
    *(uint8_t*)0x600000003669 = 0x0;
    *(uint8_t*)0x600000003668 = 0x0;
    *(uint8_t*)0x600000003667 = 0x0;
    *(uint8_t*)0x600000003666 = 0x0;
    *(uint8_t*)0x600000003665 = 0x0;
    *(uint8_t*)0x600000003664 = 0x0;
    *(uint8_t*)0x600000003663 = 0x0;
    *(uint8_t*)0x600000003662 = 0x0;
    *(uint8_t*)0x600000003661 = 0x0;
    *(uint128_t*)0x600000003660 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x60000000367f = 0x0;
    *(uint8_t*)0x60000000367e = 0x0;
    *(uint8_t*)0x60000000367d = 0x0;
    *(uint8_t*)0x60000000367c = 0x0;
    *(uint8_t*)0x60000000367b = 0x0;
    *(uint8_t*)0x60000000367a = 0x0;
    *(uint8_t*)0x600000003679 = 0x0;
    *(uint8_t*)0x600000003678 = 0x0;
    *(uint8_t*)0x600000003677 = 0x0;
    *(uint8_t*)0x600000003676 = 0x0;
    *(uint8_t*)0x600000003675 = 0x0;
    *(uint8_t*)0x600000003674 = 0x0;
    *(uint8_t*)0x600000003673 = 0x0;
    *(uint8_t*)0x600000003672 = 0x0;
    *(uint8_t*)0x600000003671 = 0x0;
    *(uint128_t*)0x600000003670 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000368f = 0x0;
    *(uint8_t*)0x60000000368e = 0x0;
    *(uint8_t*)0x60000000368d = 0x0;
    *(uint8_t*)0x60000000368c = 0x0;
    *(uint8_t*)0x60000000368b = 0x0;
    *(uint8_t*)0x60000000368a = 0x0;
    *(uint8_t*)0x600000003689 = 0x0;
    *(uint8_t*)0x600000003688 = 0x0;
    *(uint8_t*)0x600000003687 = 0x0;
    *(uint8_t*)0x600000003686 = 0x0;
    *(uint8_t*)0x600000003685 = 0x0;
    *(uint8_t*)0x600000003684 = 0x0;
    *(uint8_t*)0x600000003683 = 0x0;
    *(uint8_t*)0x600000003682 = 0x0;
    *(uint8_t*)0x600000003681 = 0x0;
    *(uint128_t*)0x600000003680 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000369f = 0x0;
    *(uint8_t*)0x60000000369e = 0x0;
    *(uint8_t*)0x60000000369d = 0x0;
    *(uint8_t*)0x60000000369c = 0x0;
    *(uint8_t*)0x60000000369b = 0x0;
    *(uint8_t*)0x60000000369a = 0x0;
    *(uint8_t*)0x600000003699 = 0x0;
    *(uint8_t*)0x600000003698 = 0x0;
    *(uint8_t*)0x600000003697 = 0x0;
    *(uint8_t*)0x600000003696 = 0x0;
    *(uint8_t*)0x600000003695 = 0x0;
    *(uint8_t*)0x600000003694 = 0x0;
    *(uint8_t*)0x600000003693 = 0x0;
    *(uint8_t*)0x600000003692 = 0x0;
    *(uint8_t*)0x600000003691 = 0x0;
    *(uint128_t*)0x600000003690 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x6000000036af = 0x0;
    *(uint8_t*)0x6000000036ae = 0x0;
    *(uint8_t*)0x6000000036ad = 0x0;
    *(uint8_t*)0x6000000036ac = 0x0;
    *(uint8_t*)0x6000000036ab = 0x0;
    *(uint8_t*)0x6000000036aa = 0x0;
    *(uint8_t*)0x6000000036a9 = 0x0;
    *(uint8_t*)0x6000000036a8 = 0x0;
    *(uint8_t*)0x6000000036a7 = 0x0;
    *(uint8_t*)0x6000000036a6 = 0x0;
    *(uint8_t*)0x6000000036a5 = 0x0;
    *(uint8_t*)0x6000000036a4 = 0x0;
    *(uint8_t*)0x6000000036a3 = 0x0;
    *(uint8_t*)0x6000000036a2 = 0x0;
    *(uint8_t*)0x6000000036a1 = 0x0;
    *(uint128_t*)0x6000000036a0 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x6000000036bf = 0x0;
    *(uint8_t*)0x6000000036be = 0x0;
    *(uint8_t*)0x6000000036bd = 0x0;
    *(uint8_t*)0x6000000036bc = 0x0;
    *(uint8_t*)0x6000000036bb = 0x0;
    *(uint8_t*)0x6000000036ba = 0x0;
    *(uint8_t*)0x6000000036b9 = 0x0;
    *(uint8_t*)0x6000000036b8 = 0x0;
    *(uint8_t*)0x6000000036b7 = 0x0;
    *(uint8_t*)0x6000000036b6 = 0x0;
    *(uint8_t*)0x6000000036b5 = 0x0;
    *(uint8_t*)0x6000000036b4 = 0x0;
    *(uint8_t*)0x6000000036b3 = 0x0;
    *(uint8_t*)0x6000000036b2 = 0x0;
    *(uint8_t*)0x6000000036b1 = 0x0;
    *(uint128_t*)0x6000000036b0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x6000000036cf = 0x0;
    *(uint8_t*)0x6000000036ce = 0x0;
    *(uint8_t*)0x6000000036cd = 0x0;
    *(uint8_t*)0x6000000036cc = 0x0;
    *(uint8_t*)0x6000000036cb = 0x0;
    *(uint8_t*)0x6000000036ca = 0x0;
    *(uint8_t*)0x6000000036c9 = 0x0;
    *(uint8_t*)0x6000000036c8 = 0x0;
    *(uint8_t*)0x6000000036c7 = 0x0;
    *(uint8_t*)0x6000000036c6 = 0x0;
    *(uint8_t*)0x6000000036c5 = 0x0;
    *(uint8_t*)0x6000000036c4 = 0x0;
    *(uint8_t*)0x6000000036c3 = 0x0;
    *(uint8_t*)0x6000000036c2 = 0x0;
    *(uint8_t*)0x6000000036c1 = 0x0;
    *(uint128_t*)0x6000000036c0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990b150;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x6000000036df = 0x0;
    *(uint8_t*)0x6000000036de = 0x0;
    *(uint8_t*)0x6000000036dd = 0x0;
    *(uint8_t*)0x6000000036dc = 0x0;
    *(uint8_t*)0x6000000036db = 0x0;
    *(uint8_t*)0x6000000036da = 0x0;
    *(uint8_t*)0x6000000036d9 = 0x0;
    *(uint8_t*)0x6000000036d8 = 0x0;
    *(uint8_t*)0x6000000036d7 = 0x0;
    *(uint8_t*)0x6000000036d6 = 0x0;
    *(uint8_t*)0x6000000036d5 = 0x0;
    *(uint8_t*)0x6000000036d4 = 0x0;
    *(uint8_t*)0x6000000036d3 = 0x0;
    *(uint8_t*)0x6000000036d2 = 0x0;
    *(uint8_t*)0x6000000036d1 = 0x0;
    *(uint128_t*)0x6000000036d0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x6000000036ef = 0x0;
    *(uint8_t*)0x6000000036ee = 0x0;
    *(uint8_t*)0x6000000036ed = 0x0;
    *(uint8_t*)0x6000000036ec = 0x0;
    *(uint8_t*)0x6000000036eb = 0x0;
    *(uint8_t*)0x6000000036ea = 0x0;
    *(uint8_t*)0x6000000036e9 = 0x0;
    *(uint8_t*)0x6000000036e8 = 0x0;
    *(uint8_t*)0x6000000036e7 = 0x0;
    *(uint8_t*)0x6000000036e6 = 0x0;
    *(uint8_t*)0x6000000036e5 = 0x0;
    *(uint8_t*)0x6000000036e4 = 0x0;
    *(uint8_t*)0x6000000036e3 = 0x0;
    *(uint8_t*)0x6000000036e2 = 0x0;
    *(uint8_t*)0x6000000036e1 = 0x0;
    *(uint128_t*)0x6000000036e0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x6000000036ff = 0x0;
    *(uint8_t*)0x6000000036fe = 0x0;
    *(uint8_t*)0x6000000036fd = 0x0;
    *(uint8_t*)0x6000000036fc = 0x0;
    *(uint8_t*)0x6000000036fb = 0x0;
    *(uint8_t*)0x6000000036fa = 0x0;
    *(uint8_t*)0x6000000036f9 = 0x0;
    *(uint8_t*)0x6000000036f8 = 0x0;
    *(uint8_t*)0x6000000036f7 = 0x0;
    *(uint8_t*)0x6000000036f6 = 0x0;
    *(uint8_t*)0x6000000036f5 = 0x0;
    *(uint8_t*)0x6000000036f4 = 0x0;
    *(uint8_t*)0x6000000036f3 = 0x0;
    *(uint8_t*)0x6000000036f2 = 0x0;
    *(uint8_t*)0x6000000036f1 = 0x0;
    *(uint128_t*)0x6000000036f0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000370f = 0x0;
    *(uint8_t*)0x60000000370e = 0x0;
    *(uint8_t*)0x60000000370d = 0x0;
    *(uint8_t*)0x60000000370c = 0x0;
    *(uint8_t*)0x60000000370b = 0x0;
    *(uint8_t*)0x60000000370a = 0x0;
    *(uint8_t*)0x600000003709 = 0x0;
    *(uint8_t*)0x600000003708 = 0x0;
    *(uint8_t*)0x600000003707 = 0x0;
    *(uint8_t*)0x600000003706 = 0x0;
    *(uint8_t*)0x600000003705 = 0x0;
    *(uint8_t*)0x600000003704 = 0x0;
    *(uint8_t*)0x600000003703 = 0x0;
    *(uint8_t*)0x600000003702 = 0x0;
    *(uint8_t*)0x600000003701 = 0x0;
    *(uint128_t*)0x600000003700 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000371f = 0x0;
    *(uint8_t*)0x60000000371e = 0x0;
    *(uint8_t*)0x60000000371d = 0x0;
    *(uint8_t*)0x60000000371c = 0x0;
    *(uint8_t*)0x60000000371b = 0x0;
    *(uint8_t*)0x60000000371a = 0x0;
    *(uint8_t*)0x600000003719 = 0x0;
    *(uint8_t*)0x600000003718 = 0x0;
    *(uint8_t*)0x600000003717 = 0x0;
    *(uint8_t*)0x600000003716 = 0x0;
    *(uint8_t*)0x600000003715 = 0x0;
    *(uint8_t*)0x600000003714 = 0x0;
    *(uint8_t*)0x600000003713 = 0x0;
    *(uint8_t*)0x600000003712 = 0x0;
    *(uint8_t*)0x600000003711 = 0x0;
    *(uint128_t*)0x600000003710 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000372f = 0x0;
    *(uint8_t*)0x60000000372e = 0x0;
    *(uint8_t*)0x60000000372d = 0x0;
    *(uint8_t*)0x60000000372c = 0x0;
    *(uint8_t*)0x60000000372b = 0x0;
    *(uint8_t*)0x60000000372a = 0x0;
    *(uint8_t*)0x600000003729 = 0x0;
    *(uint8_t*)0x600000003728 = 0x0;
    *(uint8_t*)0x600000003727 = 0x0;
    *(uint8_t*)0x600000003726 = 0x0;
    *(uint8_t*)0x600000003725 = 0x0;
    *(uint8_t*)0x600000003724 = 0x0;
    *(uint8_t*)0x600000003723 = 0x0;
    *(uint8_t*)0x600000003722 = 0x0;
    *(uint8_t*)0x600000003721 = 0x0;
    *(uint128_t*)0x600000003720 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000373f = 0x0;
    *(uint8_t*)0x60000000373e = 0x0;
    *(uint8_t*)0x60000000373d = 0x0;
    *(uint8_t*)0x60000000373c = 0x0;
    *(uint8_t*)0x60000000373b = 0x0;
    *(uint8_t*)0x60000000373a = 0x0;
    *(uint8_t*)0x600000003739 = 0x0;
    *(uint8_t*)0x600000003738 = 0x0;
    *(uint8_t*)0x600000003737 = 0x0;
    *(uint8_t*)0x600000003736 = 0x0;
    *(uint8_t*)0x600000003735 = 0x0;
    *(uint8_t*)0x600000003734 = 0x0;
    *(uint8_t*)0x600000003733 = 0x0;
    *(uint8_t*)0x600000003732 = 0x0;
    *(uint8_t*)0x600000003731 = 0x0;
    *(uint128_t*)0x600000003730 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x60000000374f = 0x0;
    *(uint8_t*)0x60000000374e = 0x0;
    *(uint8_t*)0x60000000374d = 0x0;
    *(uint8_t*)0x60000000374c = 0x0;
    *(uint8_t*)0x60000000374b = 0x0;
    *(uint8_t*)0x60000000374a = 0x0;
    *(uint8_t*)0x600000003749 = 0x0;
    *(uint8_t*)0x600000003748 = 0x0;
    *(uint8_t*)0x600000003747 = 0x0;
    *(uint8_t*)0x600000003746 = 0x0;
    *(uint8_t*)0x600000003745 = 0x0;
    *(uint8_t*)0x600000003744 = 0x0;
    *(uint8_t*)0x600000003743 = 0x0;
    *(uint8_t*)0x600000003742 = 0x0;
    *(uint8_t*)0x600000003741 = 0x0;
    *(uint128_t*)0x600000003740 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990b0d0;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x60000000375f = 0x0;
    *(uint8_t*)0x60000000375e = 0x0;
    *(uint8_t*)0x60000000375d = 0x0;
    *(uint8_t*)0x60000000375c = 0x0;
    *(uint8_t*)0x60000000375b = 0x0;
    *(uint8_t*)0x60000000375a = 0x0;
    *(uint8_t*)0x600000003759 = 0x0;
    *(uint8_t*)0x600000003758 = 0x0;
    *(uint8_t*)0x600000003757 = 0x0;
    *(uint8_t*)0x600000003756 = 0x0;
    *(uint8_t*)0x600000003755 = 0x0;
    *(uint8_t*)0x600000003754 = 0x0;
    *(uint8_t*)0x600000003753 = 0x0;
    *(uint8_t*)0x600000003752 = 0x0;
    *(uint8_t*)0x600000003751 = 0x0;
    *(uint128_t*)0x600000003750 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x60000000376f = 0x0;
    *(uint8_t*)0x60000000376e = 0x0;
    *(uint8_t*)0x60000000376d = 0x0;
    *(uint8_t*)0x60000000376c = 0x0;
    *(uint8_t*)0x60000000376b = 0x0;
    *(uint8_t*)0x60000000376a = 0x0;
    *(uint8_t*)0x600000003769 = 0x0;
    *(uint8_t*)0x600000003768 = 0x0;
    *(uint8_t*)0x600000003767 = 0x0;
    *(uint8_t*)0x600000003766 = 0x0;
    *(uint8_t*)0x600000003765 = 0x0;
    *(uint8_t*)0x600000003764 = 0x0;
    *(uint8_t*)0x600000003763 = 0x0;
    *(uint8_t*)0x600000003762 = 0x0;
    *(uint8_t*)0x600000003761 = 0x0;
    *(uint128_t*)0x600000003760 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x60000000377f = 0x0;
    *(uint8_t*)0x60000000377e = 0x0;
    *(uint8_t*)0x60000000377d = 0x0;
    *(uint8_t*)0x60000000377c = 0x0;
    *(uint8_t*)0x60000000377b = 0x0;
    *(uint8_t*)0x60000000377a = 0x0;
    *(uint8_t*)0x600000003779 = 0x0;
    *(uint8_t*)0x600000003778 = 0x0;
    *(uint8_t*)0x600000003777 = 0x0;
    *(uint8_t*)0x600000003776 = 0x0;
    *(uint8_t*)0x600000003775 = 0x0;
    *(uint8_t*)0x600000003774 = 0x0;
    *(uint8_t*)0x600000003773 = 0x0;
    *(uint8_t*)0x600000003772 = 0x0;
    *(uint8_t*)0x600000003771 = 0x0;
    *(uint128_t*)0x600000003770 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000378f = 0x0;
    *(uint8_t*)0x60000000378e = 0x0;
    *(uint8_t*)0x60000000378d = 0x0;
    *(uint8_t*)0x60000000378c = 0x0;
    *(uint8_t*)0x60000000378b = 0x0;
    *(uint8_t*)0x60000000378a = 0x0;
    *(uint8_t*)0x600000003789 = 0x0;
    *(uint8_t*)0x600000003788 = 0x0;
    *(uint8_t*)0x600000003787 = 0x0;
    *(uint8_t*)0x600000003786 = 0x0;
    *(uint8_t*)0x600000003785 = 0x0;
    *(uint8_t*)0x600000003784 = 0x0;
    *(uint8_t*)0x600000003783 = 0x0;
    *(uint8_t*)0x600000003782 = 0x0;
    *(uint8_t*)0x600000003781 = 0x0;
    *(uint128_t*)0x600000003780 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000379f = 0x0;
    *(uint8_t*)0x60000000379e = 0x0;
    *(uint8_t*)0x60000000379d = 0x0;
    *(uint8_t*)0x60000000379c = 0x0;
    *(uint8_t*)0x60000000379b = 0x0;
    *(uint8_t*)0x60000000379a = 0x0;
    *(uint8_t*)0x600000003799 = 0x0;
    *(uint8_t*)0x600000003798 = 0x0;
    *(uint8_t*)0x600000003797 = 0x0;
    *(uint8_t*)0x600000003796 = 0x0;
    *(uint8_t*)0x600000003795 = 0x0;
    *(uint8_t*)0x600000003794 = 0x0;
    *(uint8_t*)0x600000003793 = 0x0;
    *(uint8_t*)0x600000003792 = 0x0;
    *(uint8_t*)0x600000003791 = 0x0;
    *(uint128_t*)0x600000003790 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x6000000037af = 0x0;
    *(uint8_t*)0x6000000037ae = 0x0;
    *(uint8_t*)0x6000000037ad = 0x0;
    *(uint8_t*)0x6000000037ac = 0x0;
    *(uint8_t*)0x6000000037ab = 0x0;
    *(uint8_t*)0x6000000037aa = 0x0;
    *(uint8_t*)0x6000000037a9 = 0x0;
    *(uint8_t*)0x6000000037a8 = 0x0;
    *(uint8_t*)0x6000000037a7 = 0x0;
    *(uint8_t*)0x6000000037a6 = 0x0;
    *(uint8_t*)0x6000000037a5 = 0x0;
    *(uint8_t*)0x6000000037a4 = 0x0;
    *(uint8_t*)0x6000000037a3 = 0x0;
    *(uint8_t*)0x6000000037a2 = 0x0;
    *(uint8_t*)0x6000000037a1 = 0x0;
    *(uint128_t*)0x6000000037a0 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x6000000037bf = 0x0;
    *(uint8_t*)0x6000000037be = 0x0;
    *(uint8_t*)0x6000000037bd = 0x0;
    *(uint8_t*)0x6000000037bc = 0x0;
    *(uint8_t*)0x6000000037bb = 0x0;
    *(uint8_t*)0x6000000037ba = 0x0;
    *(uint8_t*)0x6000000037b9 = 0x0;
    *(uint8_t*)0x6000000037b8 = 0x0;
    *(uint8_t*)0x6000000037b7 = 0x0;
    *(uint8_t*)0x6000000037b6 = 0x0;
    *(uint8_t*)0x6000000037b5 = 0x0;
    *(uint8_t*)0x6000000037b4 = 0x0;
    *(uint8_t*)0x6000000037b3 = 0x0;
    *(uint8_t*)0x6000000037b2 = 0x0;
    *(uint8_t*)0x6000000037b1 = 0x0;
    *(uint128_t*)0x6000000037b0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x6000000037cf = 0x0;
    *(uint8_t*)0x6000000037ce = 0x0;
    *(uint8_t*)0x6000000037cd = 0x0;
    *(uint8_t*)0x6000000037cc = 0x0;
    *(uint8_t*)0x6000000037cb = 0x0;
    *(uint8_t*)0x6000000037ca = 0x0;
    *(uint8_t*)0x6000000037c9 = 0x0;
    *(uint8_t*)0x6000000037c8 = 0x0;
    *(uint8_t*)0x6000000037c7 = 0x0;
    *(uint8_t*)0x6000000037c6 = 0x0;
    *(uint8_t*)0x6000000037c5 = 0x0;
    *(uint8_t*)0x6000000037c4 = 0x0;
    *(uint8_t*)0x6000000037c3 = 0x0;
    *(uint8_t*)0x6000000037c2 = 0x0;
    *(uint8_t*)0x6000000037c1 = 0x0;
    *(uint128_t*)0x6000000037c0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990b050;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x6000000037df = 0x0;
    *(uint8_t*)0x6000000037de = 0x0;
    *(uint8_t*)0x6000000037dd = 0x0;
    *(uint8_t*)0x6000000037dc = 0x0;
    *(uint8_t*)0x6000000037db = 0x0;
    *(uint8_t*)0x6000000037da = 0x0;
    *(uint8_t*)0x6000000037d9 = 0x0;
    *(uint8_t*)0x6000000037d8 = 0x0;
    *(uint8_t*)0x6000000037d7 = 0x0;
    *(uint8_t*)0x6000000037d6 = 0x0;
    *(uint8_t*)0x6000000037d5 = 0x0;
    *(uint8_t*)0x6000000037d4 = 0x0;
    *(uint8_t*)0x6000000037d3 = 0x0;
    *(uint8_t*)0x6000000037d2 = 0x0;
    *(uint8_t*)0x6000000037d1 = 0x0;
    *(uint128_t*)0x6000000037d0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x6000000037ef = 0x0;
    *(uint8_t*)0x6000000037ee = 0x0;
    *(uint8_t*)0x6000000037ed = 0x0;
    *(uint8_t*)0x6000000037ec = 0x0;
    *(uint8_t*)0x6000000037eb = 0x0;
    *(uint8_t*)0x6000000037ea = 0x0;
    *(uint8_t*)0x6000000037e9 = 0x0;
    *(uint8_t*)0x6000000037e8 = 0x0;
    *(uint8_t*)0x6000000037e7 = 0x0;
    *(uint8_t*)0x6000000037e6 = 0x0;
    *(uint8_t*)0x6000000037e5 = 0x0;
    *(uint8_t*)0x6000000037e4 = 0x0;
    *(uint8_t*)0x6000000037e3 = 0x0;
    *(uint8_t*)0x6000000037e2 = 0x0;
    *(uint8_t*)0x6000000037e1 = 0x0;
    *(uint128_t*)0x6000000037e0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x6000000037ff = 0x0;
    *(uint8_t*)0x6000000037fe = 0x0;
    *(uint8_t*)0x6000000037fd = 0x0;
    *(uint8_t*)0x6000000037fc = 0x0;
    *(uint8_t*)0x6000000037fb = 0x0;
    *(uint8_t*)0x6000000037fa = 0x0;
    *(uint8_t*)0x6000000037f9 = 0x0;
    *(uint8_t*)0x6000000037f8 = 0x0;
    *(uint8_t*)0x6000000037f7 = 0x0;
    *(uint8_t*)0x6000000037f6 = 0x0;
    *(uint8_t*)0x6000000037f5 = 0x0;
    *(uint8_t*)0x6000000037f4 = 0x0;
    *(uint8_t*)0x6000000037f3 = 0x0;
    *(uint8_t*)0x6000000037f2 = 0x0;
    *(uint8_t*)0x6000000037f1 = 0x0;
    *(uint128_t*)0x6000000037f0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000380f = 0x0;
    *(uint8_t*)0x60000000380e = 0x0;
    *(uint8_t*)0x60000000380d = 0x0;
    *(uint8_t*)0x60000000380c = 0x0;
    *(uint8_t*)0x60000000380b = 0x0;
    *(uint8_t*)0x60000000380a = 0x0;
    *(uint8_t*)0x600000003809 = 0x0;
    *(uint8_t*)0x600000003808 = 0x0;
    *(uint8_t*)0x600000003807 = 0x0;
    *(uint8_t*)0x600000003806 = 0x0;
    *(uint8_t*)0x600000003805 = 0x0;
    *(uint8_t*)0x600000003804 = 0x0;
    *(uint8_t*)0x600000003803 = 0x0;
    *(uint8_t*)0x600000003802 = 0x0;
    *(uint8_t*)0x600000003801 = 0x0;
    *(uint128_t*)0x600000003800 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000381f = 0x0;
    *(uint8_t*)0x60000000381e = 0x0;
    *(uint8_t*)0x60000000381d = 0x0;
    *(uint8_t*)0x60000000381c = 0x0;
    *(uint8_t*)0x60000000381b = 0x0;
    *(uint8_t*)0x60000000381a = 0x0;
    *(uint8_t*)0x600000003819 = 0x0;
    *(uint8_t*)0x600000003818 = 0x0;
    *(uint8_t*)0x600000003817 = 0x0;
    *(uint8_t*)0x600000003816 = 0x0;
    *(uint8_t*)0x600000003815 = 0x0;
    *(uint8_t*)0x600000003814 = 0x0;
    *(uint8_t*)0x600000003813 = 0x0;
    *(uint8_t*)0x600000003812 = 0x0;
    *(uint8_t*)0x600000003811 = 0x0;
    *(uint128_t*)0x600000003810 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000382f = 0x0;
    *(uint8_t*)0x60000000382e = 0x0;
    *(uint8_t*)0x60000000382d = 0x0;
    *(uint8_t*)0x60000000382c = 0x0;
    *(uint8_t*)0x60000000382b = 0x0;
    *(uint8_t*)0x60000000382a = 0x0;
    *(uint8_t*)0x600000003829 = 0x0;
    *(uint8_t*)0x600000003828 = 0x0;
    *(uint8_t*)0x600000003827 = 0x0;
    *(uint8_t*)0x600000003826 = 0x0;
    *(uint8_t*)0x600000003825 = 0x0;
    *(uint8_t*)0x600000003824 = 0x0;
    *(uint8_t*)0x600000003823 = 0x0;
    *(uint8_t*)0x600000003822 = 0x0;
    *(uint8_t*)0x600000003821 = 0x0;
    *(uint128_t*)0x600000003820 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000383f = 0x0;
    *(uint8_t*)0x60000000383e = 0x0;
    *(uint8_t*)0x60000000383d = 0x0;
    *(uint8_t*)0x60000000383c = 0x0;
    *(uint8_t*)0x60000000383b = 0x0;
    *(uint8_t*)0x60000000383a = 0x0;
    *(uint8_t*)0x600000003839 = 0x0;
    *(uint8_t*)0x600000003838 = 0x0;
    *(uint8_t*)0x600000003837 = 0x0;
    *(uint8_t*)0x600000003836 = 0x0;
    *(uint8_t*)0x600000003835 = 0x0;
    *(uint8_t*)0x600000003834 = 0x0;
    *(uint8_t*)0x600000003833 = 0x0;
    *(uint8_t*)0x600000003832 = 0x0;
    *(uint8_t*)0x600000003831 = 0x0;
    *(uint128_t*)0x600000003830 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x60000000384f = 0x0;
    *(uint8_t*)0x60000000384e = 0x0;
    *(uint8_t*)0x60000000384d = 0x0;
    *(uint8_t*)0x60000000384c = 0x0;
    *(uint8_t*)0x60000000384b = 0x0;
    *(uint8_t*)0x60000000384a = 0x0;
    *(uint8_t*)0x600000003849 = 0x0;
    *(uint8_t*)0x600000003848 = 0x0;
    *(uint8_t*)0x600000003847 = 0x0;
    *(uint8_t*)0x600000003846 = 0x0;
    *(uint8_t*)0x600000003845 = 0x0;
    *(uint8_t*)0x600000003844 = 0x0;
    *(uint8_t*)0x600000003843 = 0x0;
    *(uint8_t*)0x600000003842 = 0x0;
    *(uint8_t*)0x600000003841 = 0x0;
    *(uint128_t*)0x600000003840 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990afd0;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x60000000385f = 0x0;
    *(uint8_t*)0x60000000385e = 0x0;
    *(uint8_t*)0x60000000385d = 0x0;
    *(uint8_t*)0x60000000385c = 0x0;
    *(uint8_t*)0x60000000385b = 0x0;
    *(uint8_t*)0x60000000385a = 0x0;
    *(uint8_t*)0x600000003859 = 0x0;
    *(uint8_t*)0x600000003858 = 0x0;
    *(uint8_t*)0x600000003857 = 0x0;
    *(uint8_t*)0x600000003856 = 0x0;
    *(uint8_t*)0x600000003855 = 0x0;
    *(uint8_t*)0x600000003854 = 0x0;
    *(uint8_t*)0x600000003853 = 0x0;
    *(uint8_t*)0x600000003852 = 0x0;
    *(uint8_t*)0x600000003851 = 0x0;
    *(uint128_t*)0x600000003850 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x60000000386f = 0x0;
    *(uint8_t*)0x60000000386e = 0x0;
    *(uint8_t*)0x60000000386d = 0x0;
    *(uint8_t*)0x60000000386c = 0x0;
    *(uint8_t*)0x60000000386b = 0x0;
    *(uint8_t*)0x60000000386a = 0x0;
    *(uint8_t*)0x600000003869 = 0x0;
    *(uint8_t*)0x600000003868 = 0x0;
    *(uint8_t*)0x600000003867 = 0x0;
    *(uint8_t*)0x600000003866 = 0x0;
    *(uint8_t*)0x600000003865 = 0x0;
    *(uint8_t*)0x600000003864 = 0x0;
    *(uint8_t*)0x600000003863 = 0x0;
    *(uint8_t*)0x600000003862 = 0x0;
    *(uint8_t*)0x600000003861 = 0x0;
    *(uint128_t*)0x600000003860 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x60000000387f = 0x0;
    *(uint8_t*)0x60000000387e = 0x0;
    *(uint8_t*)0x60000000387d = 0x0;
    *(uint8_t*)0x60000000387c = 0x0;
    *(uint8_t*)0x60000000387b = 0x0;
    *(uint8_t*)0x60000000387a = 0x0;
    *(uint8_t*)0x600000003879 = 0x0;
    *(uint8_t*)0x600000003878 = 0x0;
    *(uint8_t*)0x600000003877 = 0x0;
    *(uint8_t*)0x600000003876 = 0x0;
    *(uint8_t*)0x600000003875 = 0x0;
    *(uint8_t*)0x600000003874 = 0x0;
    *(uint8_t*)0x600000003873 = 0x0;
    *(uint8_t*)0x600000003872 = 0x0;
    *(uint8_t*)0x600000003871 = 0x0;
    *(uint128_t*)0x600000003870 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000388f = 0x0;
    *(uint8_t*)0x60000000388e = 0x0;
    *(uint8_t*)0x60000000388d = 0x0;
    *(uint8_t*)0x60000000388c = 0x0;
    *(uint8_t*)0x60000000388b = 0x0;
    *(uint8_t*)0x60000000388a = 0x0;
    *(uint8_t*)0x600000003889 = 0x0;
    *(uint8_t*)0x600000003888 = 0x0;
    *(uint8_t*)0x600000003887 = 0x0;
    *(uint8_t*)0x600000003886 = 0x0;
    *(uint8_t*)0x600000003885 = 0x0;
    *(uint8_t*)0x600000003884 = 0x0;
    *(uint8_t*)0x600000003883 = 0x0;
    *(uint8_t*)0x600000003882 = 0x0;
    *(uint8_t*)0x600000003881 = 0x0;
    *(uint128_t*)0x600000003880 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000389f = 0x0;
    *(uint8_t*)0x60000000389e = 0x0;
    *(uint8_t*)0x60000000389d = 0x0;
    *(uint8_t*)0x60000000389c = 0x0;
    *(uint8_t*)0x60000000389b = 0x0;
    *(uint8_t*)0x60000000389a = 0x0;
    *(uint8_t*)0x600000003899 = 0x0;
    *(uint8_t*)0x600000003898 = 0x0;
    *(uint8_t*)0x600000003897 = 0x0;
    *(uint8_t*)0x600000003896 = 0x0;
    *(uint8_t*)0x600000003895 = 0x0;
    *(uint8_t*)0x600000003894 = 0x0;
    *(uint8_t*)0x600000003893 = 0x0;
    *(uint8_t*)0x600000003892 = 0x0;
    *(uint8_t*)0x600000003891 = 0x0;
    *(uint128_t*)0x600000003890 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x6000000038af = 0x0;
    *(uint8_t*)0x6000000038ae = 0x0;
    *(uint8_t*)0x6000000038ad = 0x0;
    *(uint8_t*)0x6000000038ac = 0x0;
    *(uint8_t*)0x6000000038ab = 0x0;
    *(uint8_t*)0x6000000038aa = 0x0;
    *(uint8_t*)0x6000000038a9 = 0x0;
    *(uint8_t*)0x6000000038a8 = 0x0;
    *(uint8_t*)0x6000000038a7 = 0x0;
    *(uint8_t*)0x6000000038a6 = 0x0;
    *(uint8_t*)0x6000000038a5 = 0x0;
    *(uint8_t*)0x6000000038a4 = 0x0;
    *(uint8_t*)0x6000000038a3 = 0x0;
    *(uint8_t*)0x6000000038a2 = 0x0;
    *(uint8_t*)0x6000000038a1 = 0x0;
    *(uint128_t*)0x6000000038a0 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x6000000038bf = 0x0;
    *(uint8_t*)0x6000000038be = 0x0;
    *(uint8_t*)0x6000000038bd = 0x0;
    *(uint8_t*)0x6000000038bc = 0x0;
    *(uint8_t*)0x6000000038bb = 0x0;
    *(uint8_t*)0x6000000038ba = 0x0;
    *(uint8_t*)0x6000000038b9 = 0x0;
    *(uint8_t*)0x6000000038b8 = 0x0;
    *(uint8_t*)0x6000000038b7 = 0x0;
    *(uint8_t*)0x6000000038b6 = 0x0;
    *(uint8_t*)0x6000000038b5 = 0x0;
    *(uint8_t*)0x6000000038b4 = 0x0;
    *(uint8_t*)0x6000000038b3 = 0x0;
    *(uint8_t*)0x6000000038b2 = 0x0;
    *(uint8_t*)0x6000000038b1 = 0x0;
    *(uint128_t*)0x6000000038b0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x6000000038cf = 0x0;
    *(uint8_t*)0x6000000038ce = 0x0;
    *(uint8_t*)0x6000000038cd = 0x0;
    *(uint8_t*)0x6000000038cc = 0x0;
    *(uint8_t*)0x6000000038cb = 0x0;
    *(uint8_t*)0x6000000038ca = 0x0;
    *(uint8_t*)0x6000000038c9 = 0x0;
    *(uint8_t*)0x6000000038c8 = 0x0;
    *(uint8_t*)0x6000000038c7 = 0x0;
    *(uint8_t*)0x6000000038c6 = 0x0;
    *(uint8_t*)0x6000000038c5 = 0x0;
    *(uint8_t*)0x6000000038c4 = 0x0;
    *(uint8_t*)0x6000000038c3 = 0x0;
    *(uint8_t*)0x6000000038c2 = 0x0;
    *(uint8_t*)0x6000000038c1 = 0x0;
    *(uint128_t*)0x6000000038c0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990af50;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x6000000038df = 0x0;
    *(uint8_t*)0x6000000038de = 0x0;
    *(uint8_t*)0x6000000038dd = 0x0;
    *(uint8_t*)0x6000000038dc = 0x0;
    *(uint8_t*)0x6000000038db = 0x0;
    *(uint8_t*)0x6000000038da = 0x0;
    *(uint8_t*)0x6000000038d9 = 0x0;
    *(uint8_t*)0x6000000038d8 = 0x0;
    *(uint8_t*)0x6000000038d7 = 0x0;
    *(uint8_t*)0x6000000038d6 = 0x0;
    *(uint8_t*)0x6000000038d5 = 0x0;
    *(uint8_t*)0x6000000038d4 = 0x0;
    *(uint8_t*)0x6000000038d3 = 0x0;
    *(uint8_t*)0x6000000038d2 = 0x0;
    *(uint8_t*)0x6000000038d1 = 0x0;
    *(uint128_t*)0x6000000038d0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x6000000038ef = 0x0;
    *(uint8_t*)0x6000000038ee = 0x0;
    *(uint8_t*)0x6000000038ed = 0x0;
    *(uint8_t*)0x6000000038ec = 0x0;
    *(uint8_t*)0x6000000038eb = 0x0;
    *(uint8_t*)0x6000000038ea = 0x0;
    *(uint8_t*)0x6000000038e9 = 0x0;
    *(uint8_t*)0x6000000038e8 = 0x0;
    *(uint8_t*)0x6000000038e7 = 0x0;
    *(uint8_t*)0x6000000038e6 = 0x0;
    *(uint8_t*)0x6000000038e5 = 0x0;
    *(uint8_t*)0x6000000038e4 = 0x0;
    *(uint8_t*)0x6000000038e3 = 0x0;
    *(uint8_t*)0x6000000038e2 = 0x0;
    *(uint8_t*)0x6000000038e1 = 0x0;
    *(uint128_t*)0x6000000038e0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x6000000038ff = 0x0;
    *(uint8_t*)0x6000000038fe = 0x0;
    *(uint8_t*)0x6000000038fd = 0x0;
    *(uint8_t*)0x6000000038fc = 0x0;
    *(uint8_t*)0x6000000038fb = 0x0;
    *(uint8_t*)0x6000000038fa = 0x0;
    *(uint8_t*)0x6000000038f9 = 0x0;
    *(uint8_t*)0x6000000038f8 = 0x0;
    *(uint8_t*)0x6000000038f7 = 0x0;
    *(uint8_t*)0x6000000038f6 = 0x0;
    *(uint8_t*)0x6000000038f5 = 0x0;
    *(uint8_t*)0x6000000038f4 = 0x0;
    *(uint8_t*)0x6000000038f3 = 0x0;
    *(uint8_t*)0x6000000038f2 = 0x0;
    *(uint8_t*)0x6000000038f1 = 0x0;
    *(uint128_t*)0x6000000038f0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000390f = 0x0;
    *(uint8_t*)0x60000000390e = 0x0;
    *(uint8_t*)0x60000000390d = 0x0;
    *(uint8_t*)0x60000000390c = 0x0;
    *(uint8_t*)0x60000000390b = 0x0;
    *(uint8_t*)0x60000000390a = 0x0;
    *(uint8_t*)0x600000003909 = 0x0;
    *(uint8_t*)0x600000003908 = 0x0;
    *(uint8_t*)0x600000003907 = 0x0;
    *(uint8_t*)0x600000003906 = 0x0;
    *(uint8_t*)0x600000003905 = 0x0;
    *(uint8_t*)0x600000003904 = 0x0;
    *(uint8_t*)0x600000003903 = 0x0;
    *(uint8_t*)0x600000003902 = 0x0;
    *(uint8_t*)0x600000003901 = 0x0;
    *(uint128_t*)0x600000003900 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000391f = 0x0;
    *(uint8_t*)0x60000000391e = 0x0;
    *(uint8_t*)0x60000000391d = 0x0;
    *(uint8_t*)0x60000000391c = 0x0;
    *(uint8_t*)0x60000000391b = 0x0;
    *(uint8_t*)0x60000000391a = 0x0;
    *(uint8_t*)0x600000003919 = 0x0;
    *(uint8_t*)0x600000003918 = 0x0;
    *(uint8_t*)0x600000003917 = 0x0;
    *(uint8_t*)0x600000003916 = 0x0;
    *(uint8_t*)0x600000003915 = 0x0;
    *(uint8_t*)0x600000003914 = 0x0;
    *(uint8_t*)0x600000003913 = 0x0;
    *(uint8_t*)0x600000003912 = 0x0;
    *(uint8_t*)0x600000003911 = 0x0;
    *(uint128_t*)0x600000003910 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000392f = 0x0;
    *(uint8_t*)0x60000000392e = 0x0;
    *(uint8_t*)0x60000000392d = 0x0;
    *(uint8_t*)0x60000000392c = 0x0;
    *(uint8_t*)0x60000000392b = 0x0;
    *(uint8_t*)0x60000000392a = 0x0;
    *(uint8_t*)0x600000003929 = 0x0;
    *(uint8_t*)0x600000003928 = 0x0;
    *(uint8_t*)0x600000003927 = 0x0;
    *(uint8_t*)0x600000003926 = 0x0;
    *(uint8_t*)0x600000003925 = 0x0;
    *(uint8_t*)0x600000003924 = 0x0;
    *(uint8_t*)0x600000003923 = 0x0;
    *(uint8_t*)0x600000003922 = 0x0;
    *(uint8_t*)0x600000003921 = 0x0;
    *(uint128_t*)0x600000003920 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000393f = 0x0;
    *(uint8_t*)0x60000000393e = 0x0;
    *(uint8_t*)0x60000000393d = 0x0;
    *(uint8_t*)0x60000000393c = 0x0;
    *(uint8_t*)0x60000000393b = 0x0;
    *(uint8_t*)0x60000000393a = 0x0;
    *(uint8_t*)0x600000003939 = 0x0;
    *(uint8_t*)0x600000003938 = 0x0;
    *(uint8_t*)0x600000003937 = 0x0;
    *(uint8_t*)0x600000003936 = 0x0;
    *(uint8_t*)0x600000003935 = 0x0;
    *(uint8_t*)0x600000003934 = 0x0;
    *(uint8_t*)0x600000003933 = 0x0;
    *(uint8_t*)0x600000003932 = 0x0;
    *(uint8_t*)0x600000003931 = 0x0;
    *(uint128_t*)0x600000003930 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x60000000394f = 0x0;
    *(uint8_t*)0x60000000394e = 0x0;
    *(uint8_t*)0x60000000394d = 0x0;
    *(uint8_t*)0x60000000394c = 0x0;
    *(uint8_t*)0x60000000394b = 0x0;
    *(uint8_t*)0x60000000394a = 0x0;
    *(uint8_t*)0x600000003949 = 0x0;
    *(uint8_t*)0x600000003948 = 0x0;
    *(uint8_t*)0x600000003947 = 0x0;
    *(uint8_t*)0x600000003946 = 0x0;
    *(uint8_t*)0x600000003945 = 0x0;
    *(uint8_t*)0x600000003944 = 0x0;
    *(uint8_t*)0x600000003943 = 0x0;
    *(uint8_t*)0x600000003942 = 0x0;
    *(uint8_t*)0x600000003941 = 0x0;
    *(uint128_t*)0x600000003940 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990aed0;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x60000000395f = 0x0;
    *(uint8_t*)0x60000000395e = 0x0;
    *(uint8_t*)0x60000000395d = 0x0;
    *(uint8_t*)0x60000000395c = 0x0;
    *(uint8_t*)0x60000000395b = 0x0;
    *(uint8_t*)0x60000000395a = 0x0;
    *(uint8_t*)0x600000003959 = 0x0;
    *(uint8_t*)0x600000003958 = 0x0;
    *(uint8_t*)0x600000003957 = 0x0;
    *(uint8_t*)0x600000003956 = 0x0;
    *(uint8_t*)0x600000003955 = 0x0;
    *(uint8_t*)0x600000003954 = 0x0;
    *(uint8_t*)0x600000003953 = 0x0;
    *(uint8_t*)0x600000003952 = 0x0;
    *(uint8_t*)0x600000003951 = 0x0;
    *(uint128_t*)0x600000003950 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x60000000396f = 0x0;
    *(uint8_t*)0x60000000396e = 0x0;
    *(uint8_t*)0x60000000396d = 0x0;
    *(uint8_t*)0x60000000396c = 0x0;
    *(uint8_t*)0x60000000396b = 0x0;
    *(uint8_t*)0x60000000396a = 0x0;
    *(uint8_t*)0x600000003969 = 0x0;
    *(uint8_t*)0x600000003968 = 0x0;
    *(uint8_t*)0x600000003967 = 0x0;
    *(uint8_t*)0x600000003966 = 0x0;
    *(uint8_t*)0x600000003965 = 0x0;
    *(uint8_t*)0x600000003964 = 0x0;
    *(uint8_t*)0x600000003963 = 0x0;
    *(uint8_t*)0x600000003962 = 0x0;
    *(uint8_t*)0x600000003961 = 0x0;
    *(uint128_t*)0x600000003960 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x60000000397f = 0x0;
    *(uint8_t*)0x60000000397e = 0x0;
    *(uint8_t*)0x60000000397d = 0x0;
    *(uint8_t*)0x60000000397c = 0x0;
    *(uint8_t*)0x60000000397b = 0x0;
    *(uint8_t*)0x60000000397a = 0x0;
    *(uint8_t*)0x600000003979 = 0x0;
    *(uint8_t*)0x600000003978 = 0x0;
    *(uint8_t*)0x600000003977 = 0x0;
    *(uint8_t*)0x600000003976 = 0x0;
    *(uint8_t*)0x600000003975 = 0x0;
    *(uint8_t*)0x600000003974 = 0x0;
    *(uint8_t*)0x600000003973 = 0x0;
    *(uint8_t*)0x600000003972 = 0x0;
    *(uint8_t*)0x600000003971 = 0x0;
    *(uint128_t*)0x600000003970 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000398f = 0x0;
    *(uint8_t*)0x60000000398e = 0x0;
    *(uint8_t*)0x60000000398d = 0x0;
    *(uint8_t*)0x60000000398c = 0x0;
    *(uint8_t*)0x60000000398b = 0x0;
    *(uint8_t*)0x60000000398a = 0x0;
    *(uint8_t*)0x600000003989 = 0x0;
    *(uint8_t*)0x600000003988 = 0x0;
    *(uint8_t*)0x600000003987 = 0x0;
    *(uint8_t*)0x600000003986 = 0x0;
    *(uint8_t*)0x600000003985 = 0x0;
    *(uint8_t*)0x600000003984 = 0x0;
    *(uint8_t*)0x600000003983 = 0x0;
    *(uint8_t*)0x600000003982 = 0x0;
    *(uint8_t*)0x600000003981 = 0x0;
    *(uint128_t*)0x600000003980 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000399f = 0x0;
    *(uint8_t*)0x60000000399e = 0x0;
    *(uint8_t*)0x60000000399d = 0x0;
    *(uint8_t*)0x60000000399c = 0x0;
    *(uint8_t*)0x60000000399b = 0x0;
    *(uint8_t*)0x60000000399a = 0x0;
    *(uint8_t*)0x600000003999 = 0x0;
    *(uint8_t*)0x600000003998 = 0x0;
    *(uint8_t*)0x600000003997 = 0x0;
    *(uint8_t*)0x600000003996 = 0x0;
    *(uint8_t*)0x600000003995 = 0x0;
    *(uint8_t*)0x600000003994 = 0x0;
    *(uint8_t*)0x600000003993 = 0x0;
    *(uint8_t*)0x600000003992 = 0x0;
    *(uint8_t*)0x600000003991 = 0x0;
    *(uint128_t*)0x600000003990 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x6000000039af = 0x0;
    *(uint8_t*)0x6000000039ae = 0x0;
    *(uint8_t*)0x6000000039ad = 0x0;
    *(uint8_t*)0x6000000039ac = 0x0;
    *(uint8_t*)0x6000000039ab = 0x0;
    *(uint8_t*)0x6000000039aa = 0x0;
    *(uint8_t*)0x6000000039a9 = 0x0;
    *(uint8_t*)0x6000000039a8 = 0x0;
    *(uint8_t*)0x6000000039a7 = 0x0;
    *(uint8_t*)0x6000000039a6 = 0x0;
    *(uint8_t*)0x6000000039a5 = 0x0;
    *(uint8_t*)0x6000000039a4 = 0x0;
    *(uint8_t*)0x6000000039a3 = 0x0;
    *(uint8_t*)0x6000000039a2 = 0x0;
    *(uint8_t*)0x6000000039a1 = 0x0;
    *(uint128_t*)0x6000000039a0 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x6000000039bf = 0x0;
    *(uint8_t*)0x6000000039be = 0x0;
    *(uint8_t*)0x6000000039bd = 0x0;
    *(uint8_t*)0x6000000039bc = 0x0;
    *(uint8_t*)0x6000000039bb = 0x0;
    *(uint8_t*)0x6000000039ba = 0x0;
    *(uint8_t*)0x6000000039b9 = 0x0;
    *(uint8_t*)0x6000000039b8 = 0x0;
    *(uint8_t*)0x6000000039b7 = 0x0;
    *(uint8_t*)0x6000000039b6 = 0x0;
    *(uint8_t*)0x6000000039b5 = 0x0;
    *(uint8_t*)0x6000000039b4 = 0x0;
    *(uint8_t*)0x6000000039b3 = 0x0;
    *(uint8_t*)0x6000000039b2 = 0x0;
    *(uint8_t*)0x6000000039b1 = 0x0;
    *(uint128_t*)0x6000000039b0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x6000000039cf = 0x0;
    *(uint8_t*)0x6000000039ce = 0x0;
    *(uint8_t*)0x6000000039cd = 0x0;
    *(uint8_t*)0x6000000039cc = 0x0;
    *(uint8_t*)0x6000000039cb = 0x0;
    *(uint8_t*)0x6000000039ca = 0x0;
    *(uint8_t*)0x6000000039c9 = 0x0;
    *(uint8_t*)0x6000000039c8 = 0x0;
    *(uint8_t*)0x6000000039c7 = 0x0;
    *(uint8_t*)0x6000000039c6 = 0x0;
    *(uint8_t*)0x6000000039c5 = 0x0;
    *(uint8_t*)0x6000000039c4 = 0x0;
    *(uint8_t*)0x6000000039c3 = 0x0;
    *(uint8_t*)0x6000000039c2 = 0x0;
    *(uint8_t*)0x6000000039c1 = 0x0;
    *(uint128_t*)0x6000000039c0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990ae50;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x6000000039df = 0x0;
    *(uint8_t*)0x6000000039de = 0x0;
    *(uint8_t*)0x6000000039dd = 0x0;
    *(uint8_t*)0x6000000039dc = 0x0;
    *(uint8_t*)0x6000000039db = 0x0;
    *(uint8_t*)0x6000000039da = 0x0;
    *(uint8_t*)0x6000000039d9 = 0x0;
    *(uint8_t*)0x6000000039d8 = 0x0;
    *(uint8_t*)0x6000000039d7 = 0x0;
    *(uint8_t*)0x6000000039d6 = 0x0;
    *(uint8_t*)0x6000000039d5 = 0x0;
    *(uint8_t*)0x6000000039d4 = 0x0;
    *(uint8_t*)0x6000000039d3 = 0x0;
    *(uint8_t*)0x6000000039d2 = 0x0;
    *(uint8_t*)0x6000000039d1 = 0x0;
    *(uint128_t*)0x6000000039d0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x6000000039ef = 0x0;
    *(uint8_t*)0x6000000039ee = 0x0;
    *(uint8_t*)0x6000000039ed = 0x0;
    *(uint8_t*)0x6000000039ec = 0x0;
    *(uint8_t*)0x6000000039eb = 0x0;
    *(uint8_t*)0x6000000039ea = 0x0;
    *(uint8_t*)0x6000000039e9 = 0x0;
    *(uint8_t*)0x6000000039e8 = 0x0;
    *(uint8_t*)0x6000000039e7 = 0x0;
    *(uint8_t*)0x6000000039e6 = 0x0;
    *(uint8_t*)0x6000000039e5 = 0x0;
    *(uint8_t*)0x6000000039e4 = 0x0;
    *(uint8_t*)0x6000000039e3 = 0x0;
    *(uint8_t*)0x6000000039e2 = 0x0;
    *(uint8_t*)0x6000000039e1 = 0x0;
    *(uint128_t*)0x6000000039e0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x6000000039ff = 0x0;
    *(uint8_t*)0x6000000039fe = 0x0;
    *(uint8_t*)0x6000000039fd = 0x0;
    *(uint8_t*)0x6000000039fc = 0x0;
    *(uint8_t*)0x6000000039fb = 0x0;
    *(uint8_t*)0x6000000039fa = 0x0;
    *(uint8_t*)0x6000000039f9 = 0x0;
    *(uint8_t*)0x6000000039f8 = 0x0;
    *(uint8_t*)0x6000000039f7 = 0x0;
    *(uint8_t*)0x6000000039f6 = 0x0;
    *(uint8_t*)0x6000000039f5 = 0x0;
    *(uint8_t*)0x6000000039f4 = 0x0;
    *(uint8_t*)0x6000000039f3 = 0x0;
    *(uint8_t*)0x6000000039f2 = 0x0;
    *(uint8_t*)0x6000000039f1 = 0x0;
    *(uint128_t*)0x6000000039f0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000003a0f = 0x0;
    *(uint8_t*)0x600000003a0e = 0x0;
    *(uint8_t*)0x600000003a0d = 0x0;
    *(uint8_t*)0x600000003a0c = 0x0;
    *(uint8_t*)0x600000003a0b = 0x0;
    *(uint8_t*)0x600000003a0a = 0x0;
    *(uint8_t*)0x600000003a09 = 0x0;
    *(uint8_t*)0x600000003a08 = 0x0;
    *(uint8_t*)0x600000003a07 = 0x0;
    *(uint8_t*)0x600000003a06 = 0x0;
    *(uint8_t*)0x600000003a05 = 0x0;
    *(uint8_t*)0x600000003a04 = 0x0;
    *(uint8_t*)0x600000003a03 = 0x0;
    *(uint8_t*)0x600000003a02 = 0x0;
    *(uint8_t*)0x600000003a01 = 0x0;
    *(uint128_t*)0x600000003a00 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000003a1f = 0x0;
    *(uint8_t*)0x600000003a1e = 0x0;
    *(uint8_t*)0x600000003a1d = 0x0;
    *(uint8_t*)0x600000003a1c = 0x0;
    *(uint8_t*)0x600000003a1b = 0x0;
    *(uint8_t*)0x600000003a1a = 0x0;
    *(uint8_t*)0x600000003a19 = 0x0;
    *(uint8_t*)0x600000003a18 = 0x0;
    *(uint8_t*)0x600000003a17 = 0x0;
    *(uint8_t*)0x600000003a16 = 0x0;
    *(uint8_t*)0x600000003a15 = 0x0;
    *(uint8_t*)0x600000003a14 = 0x0;
    *(uint8_t*)0x600000003a13 = 0x0;
    *(uint8_t*)0x600000003a12 = 0x0;
    *(uint8_t*)0x600000003a11 = 0x0;
    *(uint128_t*)0x600000003a10 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000003a2f = 0x0;
    *(uint8_t*)0x600000003a2e = 0x0;
    *(uint8_t*)0x600000003a2d = 0x0;
    *(uint8_t*)0x600000003a2c = 0x0;
    *(uint8_t*)0x600000003a2b = 0x0;
    *(uint8_t*)0x600000003a2a = 0x0;
    *(uint8_t*)0x600000003a29 = 0x0;
    *(uint8_t*)0x600000003a28 = 0x0;
    *(uint8_t*)0x600000003a27 = 0x0;
    *(uint8_t*)0x600000003a26 = 0x0;
    *(uint8_t*)0x600000003a25 = 0x0;
    *(uint8_t*)0x600000003a24 = 0x0;
    *(uint8_t*)0x600000003a23 = 0x0;
    *(uint8_t*)0x600000003a22 = 0x0;
    *(uint8_t*)0x600000003a21 = 0x0;
    *(uint128_t*)0x600000003a20 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000003a3f = 0x0;
    *(uint8_t*)0x600000003a3e = 0x0;
    *(uint8_t*)0x600000003a3d = 0x0;
    *(uint8_t*)0x600000003a3c = 0x0;
    *(uint8_t*)0x600000003a3b = 0x0;
    *(uint8_t*)0x600000003a3a = 0x0;
    *(uint8_t*)0x600000003a39 = 0x0;
    *(uint8_t*)0x600000003a38 = 0x0;
    *(uint8_t*)0x600000003a37 = 0x0;
    *(uint8_t*)0x600000003a36 = 0x0;
    *(uint8_t*)0x600000003a35 = 0x0;
    *(uint8_t*)0x600000003a34 = 0x0;
    *(uint8_t*)0x600000003a33 = 0x0;
    *(uint8_t*)0x600000003a32 = 0x0;
    *(uint8_t*)0x600000003a31 = 0x0;
    *(uint128_t*)0x600000003a30 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000003a4f = 0x0;
    *(uint8_t*)0x600000003a4e = 0x0;
    *(uint8_t*)0x600000003a4d = 0x0;
    *(uint8_t*)0x600000003a4c = 0x0;
    *(uint8_t*)0x600000003a4b = 0x0;
    *(uint8_t*)0x600000003a4a = 0x0;
    *(uint8_t*)0x600000003a49 = 0x0;
    *(uint8_t*)0x600000003a48 = 0x0;
    *(uint8_t*)0x600000003a47 = 0x0;
    *(uint8_t*)0x600000003a46 = 0x0;
    *(uint8_t*)0x600000003a45 = 0x0;
    *(uint8_t*)0x600000003a44 = 0x0;
    *(uint8_t*)0x600000003a43 = 0x0;
    *(uint8_t*)0x600000003a42 = 0x0;
    *(uint8_t*)0x600000003a41 = 0x0;
    *(uint128_t*)0x600000003a40 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990add0;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000003a5f = 0x0;
    *(uint8_t*)0x600000003a5e = 0x0;
    *(uint8_t*)0x600000003a5d = 0x0;
    *(uint8_t*)0x600000003a5c = 0x0;
    *(uint8_t*)0x600000003a5b = 0x0;
    *(uint8_t*)0x600000003a5a = 0x0;
    *(uint8_t*)0x600000003a59 = 0x0;
    *(uint8_t*)0x600000003a58 = 0x0;
    *(uint8_t*)0x600000003a57 = 0x0;
    *(uint8_t*)0x600000003a56 = 0x0;
    *(uint8_t*)0x600000003a55 = 0x0;
    *(uint8_t*)0x600000003a54 = 0x0;
    *(uint8_t*)0x600000003a53 = 0x0;
    *(uint8_t*)0x600000003a52 = 0x0;
    *(uint8_t*)0x600000003a51 = 0x0;
    *(uint128_t*)0x600000003a50 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000003a6f = 0x0;
    *(uint8_t*)0x600000003a6e = 0x0;
    *(uint8_t*)0x600000003a6d = 0x0;
    *(uint8_t*)0x600000003a6c = 0x0;
    *(uint8_t*)0x600000003a6b = 0x0;
    *(uint8_t*)0x600000003a6a = 0x0;
    *(uint8_t*)0x600000003a69 = 0x0;
    *(uint8_t*)0x600000003a68 = 0x0;
    *(uint8_t*)0x600000003a67 = 0x0;
    *(uint8_t*)0x600000003a66 = 0x0;
    *(uint8_t*)0x600000003a65 = 0x0;
    *(uint8_t*)0x600000003a64 = 0x0;
    *(uint8_t*)0x600000003a63 = 0x0;
    *(uint8_t*)0x600000003a62 = 0x0;
    *(uint8_t*)0x600000003a61 = 0x0;
    *(uint128_t*)0x600000003a60 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000003a7f = 0x0;
    *(uint8_t*)0x600000003a7e = 0x0;
    *(uint8_t*)0x600000003a7d = 0x0;
    *(uint8_t*)0x600000003a7c = 0x0;
    *(uint8_t*)0x600000003a7b = 0x0;
    *(uint8_t*)0x600000003a7a = 0x0;
    *(uint8_t*)0x600000003a79 = 0x0;
    *(uint8_t*)0x600000003a78 = 0x0;
    *(uint8_t*)0x600000003a77 = 0x0;
    *(uint8_t*)0x600000003a76 = 0x0;
    *(uint8_t*)0x600000003a75 = 0x0;
    *(uint8_t*)0x600000003a74 = 0x0;
    *(uint8_t*)0x600000003a73 = 0x0;
    *(uint8_t*)0x600000003a72 = 0x0;
    *(uint8_t*)0x600000003a71 = 0x0;
    *(uint128_t*)0x600000003a70 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000003a8f = 0x0;
    *(uint8_t*)0x600000003a8e = 0x0;
    *(uint8_t*)0x600000003a8d = 0x0;
    *(uint8_t*)0x600000003a8c = 0x0;
    *(uint8_t*)0x600000003a8b = 0x0;
    *(uint8_t*)0x600000003a8a = 0x0;
    *(uint8_t*)0x600000003a89 = 0x0;
    *(uint8_t*)0x600000003a88 = 0x0;
    *(uint8_t*)0x600000003a87 = 0x0;
    *(uint8_t*)0x600000003a86 = 0x0;
    *(uint8_t*)0x600000003a85 = 0x0;
    *(uint8_t*)0x600000003a84 = 0x0;
    *(uint8_t*)0x600000003a83 = 0x0;
    *(uint8_t*)0x600000003a82 = 0x0;
    *(uint8_t*)0x600000003a81 = 0x0;
    *(uint128_t*)0x600000003a80 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000003a9f = 0x0;
    *(uint8_t*)0x600000003a9e = 0x0;
    *(uint8_t*)0x600000003a9d = 0x0;
    *(uint8_t*)0x600000003a9c = 0x0;
    *(uint8_t*)0x600000003a9b = 0x0;
    *(uint8_t*)0x600000003a9a = 0x0;
    *(uint8_t*)0x600000003a99 = 0x0;
    *(uint8_t*)0x600000003a98 = 0x0;
    *(uint8_t*)0x600000003a97 = 0x0;
    *(uint8_t*)0x600000003a96 = 0x0;
    *(uint8_t*)0x600000003a95 = 0x0;
    *(uint8_t*)0x600000003a94 = 0x0;
    *(uint8_t*)0x600000003a93 = 0x0;
    *(uint8_t*)0x600000003a92 = 0x0;
    *(uint8_t*)0x600000003a91 = 0x0;
    *(uint128_t*)0x600000003a90 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000003aaf = 0x0;
    *(uint8_t*)0x600000003aae = 0x0;
    *(uint8_t*)0x600000003aad = 0x0;
    *(uint8_t*)0x600000003aac = 0x0;
    *(uint8_t*)0x600000003aab = 0x0;
    *(uint8_t*)0x600000003aaa = 0x0;
    *(uint8_t*)0x600000003aa9 = 0x0;
    *(uint8_t*)0x600000003aa8 = 0x0;
    *(uint8_t*)0x600000003aa7 = 0x0;
    *(uint8_t*)0x600000003aa6 = 0x0;
    *(uint8_t*)0x600000003aa5 = 0x0;
    *(uint8_t*)0x600000003aa4 = 0x0;
    *(uint8_t*)0x600000003aa3 = 0x0;
    *(uint8_t*)0x600000003aa2 = 0x0;
    *(uint8_t*)0x600000003aa1 = 0x0;
    *(uint128_t*)0x600000003aa0 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000003abf = 0x0;
    *(uint8_t*)0x600000003abe = 0x0;
    *(uint8_t*)0x600000003abd = 0x0;
    *(uint8_t*)0x600000003abc = 0x0;
    *(uint8_t*)0x600000003abb = 0x0;
    *(uint8_t*)0x600000003aba = 0x0;
    *(uint8_t*)0x600000003ab9 = 0x0;
    *(uint8_t*)0x600000003ab8 = 0x0;
    *(uint8_t*)0x600000003ab7 = 0x0;
    *(uint8_t*)0x600000003ab6 = 0x0;
    *(uint8_t*)0x600000003ab5 = 0x0;
    *(uint8_t*)0x600000003ab4 = 0x0;
    *(uint8_t*)0x600000003ab3 = 0x0;
    *(uint8_t*)0x600000003ab2 = 0x0;
    *(uint8_t*)0x600000003ab1 = 0x0;
    *(uint128_t*)0x600000003ab0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000003acf = 0x0;
    *(uint8_t*)0x600000003ace = 0x0;
    *(uint8_t*)0x600000003acd = 0x0;
    *(uint8_t*)0x600000003acc = 0x0;
    *(uint8_t*)0x600000003acb = 0x0;
    *(uint8_t*)0x600000003aca = 0x0;
    *(uint8_t*)0x600000003ac9 = 0x0;
    *(uint8_t*)0x600000003ac8 = 0x0;
    *(uint8_t*)0x600000003ac7 = 0x0;
    *(uint8_t*)0x600000003ac6 = 0x0;
    *(uint8_t*)0x600000003ac5 = 0x0;
    *(uint8_t*)0x600000003ac4 = 0x0;
    *(uint8_t*)0x600000003ac3 = 0x0;
    *(uint8_t*)0x600000003ac2 = 0x0;
    *(uint8_t*)0x600000003ac1 = 0x0;
    *(uint128_t*)0x600000003ac0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990ad50;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000003adf = 0x0;
    *(uint8_t*)0x600000003ade = 0x0;
    *(uint8_t*)0x600000003add = 0x0;
    *(uint8_t*)0x600000003adc = 0x0;
    *(uint8_t*)0x600000003adb = 0x0;
    *(uint8_t*)0x600000003ada = 0x0;
    *(uint8_t*)0x600000003ad9 = 0x0;
    *(uint8_t*)0x600000003ad8 = 0x0;
    *(uint8_t*)0x600000003ad7 = 0x0;
    *(uint8_t*)0x600000003ad6 = 0x0;
    *(uint8_t*)0x600000003ad5 = 0x0;
    *(uint8_t*)0x600000003ad4 = 0x0;
    *(uint8_t*)0x600000003ad3 = 0x0;
    *(uint8_t*)0x600000003ad2 = 0x0;
    *(uint8_t*)0x600000003ad1 = 0x0;
    *(uint128_t*)0x600000003ad0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000003aef = 0x0;
    *(uint8_t*)0x600000003aee = 0x0;
    *(uint8_t*)0x600000003aed = 0x0;
    *(uint8_t*)0x600000003aec = 0x0;
    *(uint8_t*)0x600000003aeb = 0x0;
    *(uint8_t*)0x600000003aea = 0x0;
    *(uint8_t*)0x600000003ae9 = 0x0;
    *(uint8_t*)0x600000003ae8 = 0x0;
    *(uint8_t*)0x600000003ae7 = 0x0;
    *(uint8_t*)0x600000003ae6 = 0x0;
    *(uint8_t*)0x600000003ae5 = 0x0;
    *(uint8_t*)0x600000003ae4 = 0x0;
    *(uint8_t*)0x600000003ae3 = 0x0;
    *(uint8_t*)0x600000003ae2 = 0x0;
    *(uint8_t*)0x600000003ae1 = 0x0;
    *(uint128_t*)0x600000003ae0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000003aff = 0x0;
    *(uint8_t*)0x600000003afe = 0x0;
    *(uint8_t*)0x600000003afd = 0x0;
    *(uint8_t*)0x600000003afc = 0x0;
    *(uint8_t*)0x600000003afb = 0x0;
    *(uint8_t*)0x600000003afa = 0x0;
    *(uint8_t*)0x600000003af9 = 0x0;
    *(uint8_t*)0x600000003af8 = 0x0;
    *(uint8_t*)0x600000003af7 = 0x0;
    *(uint8_t*)0x600000003af6 = 0x0;
    *(uint8_t*)0x600000003af5 = 0x0;
    *(uint8_t*)0x600000003af4 = 0x0;
    *(uint8_t*)0x600000003af3 = 0x0;
    *(uint8_t*)0x600000003af2 = 0x0;
    *(uint8_t*)0x600000003af1 = 0x0;
    *(uint128_t*)0x600000003af0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000003b0f = 0x0;
    *(uint8_t*)0x600000003b0e = 0x0;
    *(uint8_t*)0x600000003b0d = 0x0;
    *(uint8_t*)0x600000003b0c = 0x0;
    *(uint8_t*)0x600000003b0b = 0x0;
    *(uint8_t*)0x600000003b0a = 0x0;
    *(uint8_t*)0x600000003b09 = 0x0;
    *(uint8_t*)0x600000003b08 = 0x0;
    *(uint8_t*)0x600000003b07 = 0x0;
    *(uint8_t*)0x600000003b06 = 0x0;
    *(uint8_t*)0x600000003b05 = 0x0;
    *(uint8_t*)0x600000003b04 = 0x0;
    *(uint8_t*)0x600000003b03 = 0x0;
    *(uint8_t*)0x600000003b02 = 0x0;
    *(uint8_t*)0x600000003b01 = 0x0;
    *(uint128_t*)0x600000003b00 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000003b1f = 0x0;
    *(uint8_t*)0x600000003b1e = 0x0;
    *(uint8_t*)0x600000003b1d = 0x0;
    *(uint8_t*)0x600000003b1c = 0x0;
    *(uint8_t*)0x600000003b1b = 0x0;
    *(uint8_t*)0x600000003b1a = 0x0;
    *(uint8_t*)0x600000003b19 = 0x0;
    *(uint8_t*)0x600000003b18 = 0x0;
    *(uint8_t*)0x600000003b17 = 0x0;
    *(uint8_t*)0x600000003b16 = 0x0;
    *(uint8_t*)0x600000003b15 = 0x0;
    *(uint8_t*)0x600000003b14 = 0x0;
    *(uint8_t*)0x600000003b13 = 0x0;
    *(uint8_t*)0x600000003b12 = 0x0;
    *(uint8_t*)0x600000003b11 = 0x0;
    *(uint128_t*)0x600000003b10 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000003b2f = 0x0;
    *(uint8_t*)0x600000003b2e = 0x0;
    *(uint8_t*)0x600000003b2d = 0x0;
    *(uint8_t*)0x600000003b2c = 0x0;
    *(uint8_t*)0x600000003b2b = 0x0;
    *(uint8_t*)0x600000003b2a = 0x0;
    *(uint8_t*)0x600000003b29 = 0x0;
    *(uint8_t*)0x600000003b28 = 0x0;
    *(uint8_t*)0x600000003b27 = 0x0;
    *(uint8_t*)0x600000003b26 = 0x0;
    *(uint8_t*)0x600000003b25 = 0x0;
    *(uint8_t*)0x600000003b24 = 0x0;
    *(uint8_t*)0x600000003b23 = 0x0;
    *(uint8_t*)0x600000003b22 = 0x0;
    *(uint8_t*)0x600000003b21 = 0x0;
    *(uint128_t*)0x600000003b20 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000003b3f = 0x0;
    *(uint8_t*)0x600000003b3e = 0x0;
    *(uint8_t*)0x600000003b3d = 0x0;
    *(uint8_t*)0x600000003b3c = 0x0;
    *(uint8_t*)0x600000003b3b = 0x0;
    *(uint8_t*)0x600000003b3a = 0x0;
    *(uint8_t*)0x600000003b39 = 0x0;
    *(uint8_t*)0x600000003b38 = 0x0;
    *(uint8_t*)0x600000003b37 = 0x0;
    *(uint8_t*)0x600000003b36 = 0x0;
    *(uint8_t*)0x600000003b35 = 0x0;
    *(uint8_t*)0x600000003b34 = 0x0;
    *(uint8_t*)0x600000003b33 = 0x0;
    *(uint8_t*)0x600000003b32 = 0x0;
    *(uint8_t*)0x600000003b31 = 0x0;
    *(uint128_t*)0x600000003b30 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000003b4f = 0x0;
    *(uint8_t*)0x600000003b4e = 0x0;
    *(uint8_t*)0x600000003b4d = 0x0;
    *(uint8_t*)0x600000003b4c = 0x0;
    *(uint8_t*)0x600000003b4b = 0x0;
    *(uint8_t*)0x600000003b4a = 0x0;
    *(uint8_t*)0x600000003b49 = 0x0;
    *(uint8_t*)0x600000003b48 = 0x0;
    *(uint8_t*)0x600000003b47 = 0x0;
    *(uint8_t*)0x600000003b46 = 0x0;
    *(uint8_t*)0x600000003b45 = 0x0;
    *(uint8_t*)0x600000003b44 = 0x0;
    *(uint8_t*)0x600000003b43 = 0x0;
    *(uint8_t*)0x600000003b42 = 0x0;
    *(uint8_t*)0x600000003b41 = 0x0;
    *(uint128_t*)0x600000003b40 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990acd0;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000003b5f = 0x0;
    *(uint8_t*)0x600000003b5e = 0x0;
    *(uint8_t*)0x600000003b5d = 0x0;
    *(uint8_t*)0x600000003b5c = 0x0;
    *(uint8_t*)0x600000003b5b = 0x0;
    *(uint8_t*)0x600000003b5a = 0x0;
    *(uint8_t*)0x600000003b59 = 0x0;
    *(uint8_t*)0x600000003b58 = 0x0;
    *(uint8_t*)0x600000003b57 = 0x0;
    *(uint8_t*)0x600000003b56 = 0x0;
    *(uint8_t*)0x600000003b55 = 0x0;
    *(uint8_t*)0x600000003b54 = 0x0;
    *(uint8_t*)0x600000003b53 = 0x0;
    *(uint8_t*)0x600000003b52 = 0x0;
    *(uint8_t*)0x600000003b51 = 0x0;
    *(uint128_t*)0x600000003b50 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000003b6f = 0x0;
    *(uint8_t*)0x600000003b6e = 0x0;
    *(uint8_t*)0x600000003b6d = 0x0;
    *(uint8_t*)0x600000003b6c = 0x0;
    *(uint8_t*)0x600000003b6b = 0x0;
    *(uint8_t*)0x600000003b6a = 0x0;
    *(uint8_t*)0x600000003b69 = 0x0;
    *(uint8_t*)0x600000003b68 = 0x0;
    *(uint8_t*)0x600000003b67 = 0x0;
    *(uint8_t*)0x600000003b66 = 0x0;
    *(uint8_t*)0x600000003b65 = 0x0;
    *(uint8_t*)0x600000003b64 = 0x0;
    *(uint8_t*)0x600000003b63 = 0x0;
    *(uint8_t*)0x600000003b62 = 0x0;
    *(uint8_t*)0x600000003b61 = 0x0;
    *(uint128_t*)0x600000003b60 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000003b7f = 0x0;
    *(uint8_t*)0x600000003b7e = 0x0;
    *(uint8_t*)0x600000003b7d = 0x0;
    *(uint8_t*)0x600000003b7c = 0x0;
    *(uint8_t*)0x600000003b7b = 0x0;
    *(uint8_t*)0x600000003b7a = 0x0;
    *(uint8_t*)0x600000003b79 = 0x0;
    *(uint8_t*)0x600000003b78 = 0x0;
    *(uint8_t*)0x600000003b77 = 0x0;
    *(uint8_t*)0x600000003b76 = 0x0;
    *(uint8_t*)0x600000003b75 = 0x0;
    *(uint8_t*)0x600000003b74 = 0x0;
    *(uint8_t*)0x600000003b73 = 0x0;
    *(uint8_t*)0x600000003b72 = 0x0;
    *(uint8_t*)0x600000003b71 = 0x0;
    *(uint128_t*)0x600000003b70 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000003b8f = 0x0;
    *(uint8_t*)0x600000003b8e = 0x0;
    *(uint8_t*)0x600000003b8d = 0x0;
    *(uint8_t*)0x600000003b8c = 0x0;
    *(uint8_t*)0x600000003b8b = 0x0;
    *(uint8_t*)0x600000003b8a = 0x0;
    *(uint8_t*)0x600000003b89 = 0x0;
    *(uint8_t*)0x600000003b88 = 0x0;
    *(uint8_t*)0x600000003b87 = 0x0;
    *(uint8_t*)0x600000003b86 = 0x0;
    *(uint8_t*)0x600000003b85 = 0x0;
    *(uint8_t*)0x600000003b84 = 0x0;
    *(uint8_t*)0x600000003b83 = 0x0;
    *(uint8_t*)0x600000003b82 = 0x0;
    *(uint8_t*)0x600000003b81 = 0x0;
    *(uint128_t*)0x600000003b80 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000003b9f = 0x0;
    *(uint8_t*)0x600000003b9e = 0x0;
    *(uint8_t*)0x600000003b9d = 0x0;
    *(uint8_t*)0x600000003b9c = 0x0;
    *(uint8_t*)0x600000003b9b = 0x0;
    *(uint8_t*)0x600000003b9a = 0x0;
    *(uint8_t*)0x600000003b99 = 0x0;
    *(uint8_t*)0x600000003b98 = 0x0;
    *(uint8_t*)0x600000003b97 = 0x0;
    *(uint8_t*)0x600000003b96 = 0x0;
    *(uint8_t*)0x600000003b95 = 0x0;
    *(uint8_t*)0x600000003b94 = 0x0;
    *(uint8_t*)0x600000003b93 = 0x0;
    *(uint8_t*)0x600000003b92 = 0x0;
    *(uint8_t*)0x600000003b91 = 0x0;
    *(uint128_t*)0x600000003b90 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000003baf = 0x0;
    *(uint8_t*)0x600000003bae = 0x0;
    *(uint8_t*)0x600000003bad = 0x0;
    *(uint8_t*)0x600000003bac = 0x0;
    *(uint8_t*)0x600000003bab = 0x0;
    *(uint8_t*)0x600000003baa = 0x0;
    *(uint8_t*)0x600000003ba9 = 0x0;
    *(uint8_t*)0x600000003ba8 = 0x0;
    *(uint8_t*)0x600000003ba7 = 0x0;
    *(uint8_t*)0x600000003ba6 = 0x0;
    *(uint8_t*)0x600000003ba5 = 0x0;
    *(uint8_t*)0x600000003ba4 = 0x0;
    *(uint8_t*)0x600000003ba3 = 0x0;
    *(uint8_t*)0x600000003ba2 = 0x0;
    *(uint8_t*)0x600000003ba1 = 0x0;
    *(uint128_t*)0x600000003ba0 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000003bbf = 0x0;
    *(uint8_t*)0x600000003bbe = 0x0;
    *(uint8_t*)0x600000003bbd = 0x0;
    *(uint8_t*)0x600000003bbc = 0x0;
    *(uint8_t*)0x600000003bbb = 0x0;
    *(uint8_t*)0x600000003bba = 0x0;
    *(uint8_t*)0x600000003bb9 = 0x0;
    *(uint8_t*)0x600000003bb8 = 0x0;
    *(uint8_t*)0x600000003bb7 = 0x0;
    *(uint8_t*)0x600000003bb6 = 0x0;
    *(uint8_t*)0x600000003bb5 = 0x0;
    *(uint8_t*)0x600000003bb4 = 0x0;
    *(uint8_t*)0x600000003bb3 = 0x0;
    *(uint8_t*)0x600000003bb2 = 0x0;
    *(uint8_t*)0x600000003bb1 = 0x0;
    *(uint128_t*)0x600000003bb0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000003bcf = 0x0;
    *(uint8_t*)0x600000003bce = 0x0;
    *(uint8_t*)0x600000003bcd = 0x0;
    *(uint8_t*)0x600000003bcc = 0x0;
    *(uint8_t*)0x600000003bcb = 0x0;
    *(uint8_t*)0x600000003bca = 0x0;
    *(uint8_t*)0x600000003bc9 = 0x0;
    *(uint8_t*)0x600000003bc8 = 0x0;
    *(uint8_t*)0x600000003bc7 = 0x0;
    *(uint8_t*)0x600000003bc6 = 0x0;
    *(uint8_t*)0x600000003bc5 = 0x0;
    *(uint8_t*)0x600000003bc4 = 0x0;
    *(uint8_t*)0x600000003bc3 = 0x0;
    *(uint8_t*)0x600000003bc2 = 0x0;
    *(uint8_t*)0x600000003bc1 = 0x0;
    *(uint128_t*)0x600000003bc0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990ac50;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000003bdf = 0x0;
    *(uint8_t*)0x600000003bde = 0x0;
    *(uint8_t*)0x600000003bdd = 0x0;
    *(uint8_t*)0x600000003bdc = 0x0;
    *(uint8_t*)0x600000003bdb = 0x0;
    *(uint8_t*)0x600000003bda = 0x0;
    *(uint8_t*)0x600000003bd9 = 0x0;
    *(uint8_t*)0x600000003bd8 = 0x0;
    *(uint8_t*)0x600000003bd7 = 0x0;
    *(uint8_t*)0x600000003bd6 = 0x0;
    *(uint8_t*)0x600000003bd5 = 0x0;
    *(uint8_t*)0x600000003bd4 = 0x0;
    *(uint8_t*)0x600000003bd3 = 0x0;
    *(uint8_t*)0x600000003bd2 = 0x0;
    *(uint8_t*)0x600000003bd1 = 0x0;
    *(uint128_t*)0x600000003bd0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000003bef = 0x0;
    *(uint8_t*)0x600000003bee = 0x0;
    *(uint8_t*)0x600000003bed = 0x0;
    *(uint8_t*)0x600000003bec = 0x0;
    *(uint8_t*)0x600000003beb = 0x0;
    *(uint8_t*)0x600000003bea = 0x0;
    *(uint8_t*)0x600000003be9 = 0x0;
    *(uint8_t*)0x600000003be8 = 0x0;
    *(uint8_t*)0x600000003be7 = 0x0;
    *(uint8_t*)0x600000003be6 = 0x0;
    *(uint8_t*)0x600000003be5 = 0x0;
    *(uint8_t*)0x600000003be4 = 0x0;
    *(uint8_t*)0x600000003be3 = 0x0;
    *(uint8_t*)0x600000003be2 = 0x0;
    *(uint8_t*)0x600000003be1 = 0x0;
    *(uint128_t*)0x600000003be0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000003bff = 0x0;
    *(uint8_t*)0x600000003bfe = 0x0;
    *(uint8_t*)0x600000003bfd = 0x0;
    *(uint8_t*)0x600000003bfc = 0x0;
    *(uint8_t*)0x600000003bfb = 0x0;
    *(uint8_t*)0x600000003bfa = 0x0;
    *(uint8_t*)0x600000003bf9 = 0x0;
    *(uint8_t*)0x600000003bf8 = 0x0;
    *(uint8_t*)0x600000003bf7 = 0x0;
    *(uint8_t*)0x600000003bf6 = 0x0;
    *(uint8_t*)0x600000003bf5 = 0x0;
    *(uint8_t*)0x600000003bf4 = 0x0;
    *(uint8_t*)0x600000003bf3 = 0x0;
    *(uint8_t*)0x600000003bf2 = 0x0;
    *(uint8_t*)0x600000003bf1 = 0x0;
    *(uint128_t*)0x600000003bf0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000003c0f = 0x0;
    *(uint8_t*)0x600000003c0e = 0x0;
    *(uint8_t*)0x600000003c0d = 0x0;
    *(uint8_t*)0x600000003c0c = 0x0;
    *(uint8_t*)0x600000003c0b = 0x0;
    *(uint8_t*)0x600000003c0a = 0x0;
    *(uint8_t*)0x600000003c09 = 0x0;
    *(uint8_t*)0x600000003c08 = 0x0;
    *(uint8_t*)0x600000003c07 = 0x0;
    *(uint8_t*)0x600000003c06 = 0x0;
    *(uint8_t*)0x600000003c05 = 0x0;
    *(uint8_t*)0x600000003c04 = 0x0;
    *(uint8_t*)0x600000003c03 = 0x0;
    *(uint8_t*)0x600000003c02 = 0x0;
    *(uint8_t*)0x600000003c01 = 0x0;
    *(uint128_t*)0x600000003c00 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000003c1f = 0x0;
    *(uint8_t*)0x600000003c1e = 0x0;
    *(uint8_t*)0x600000003c1d = 0x0;
    *(uint8_t*)0x600000003c1c = 0x0;
    *(uint8_t*)0x600000003c1b = 0x0;
    *(uint8_t*)0x600000003c1a = 0x0;
    *(uint8_t*)0x600000003c19 = 0x0;
    *(uint8_t*)0x600000003c18 = 0x0;
    *(uint8_t*)0x600000003c17 = 0x0;
    *(uint8_t*)0x600000003c16 = 0x0;
    *(uint8_t*)0x600000003c15 = 0x0;
    *(uint8_t*)0x600000003c14 = 0x0;
    *(uint8_t*)0x600000003c13 = 0x0;
    *(uint8_t*)0x600000003c12 = 0x0;
    *(uint8_t*)0x600000003c11 = 0x0;
    *(uint128_t*)0x600000003c10 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000003c2f = 0x0;
    *(uint8_t*)0x600000003c2e = 0x0;
    *(uint8_t*)0x600000003c2d = 0x0;
    *(uint8_t*)0x600000003c2c = 0x0;
    *(uint8_t*)0x600000003c2b = 0x0;
    *(uint8_t*)0x600000003c2a = 0x0;
    *(uint8_t*)0x600000003c29 = 0x0;
    *(uint8_t*)0x600000003c28 = 0x0;
    *(uint8_t*)0x600000003c27 = 0x0;
    *(uint8_t*)0x600000003c26 = 0x0;
    *(uint8_t*)0x600000003c25 = 0x0;
    *(uint8_t*)0x600000003c24 = 0x0;
    *(uint8_t*)0x600000003c23 = 0x0;
    *(uint8_t*)0x600000003c22 = 0x0;
    *(uint8_t*)0x600000003c21 = 0x0;
    *(uint128_t*)0x600000003c20 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000003c3f = 0x0;
    *(uint8_t*)0x600000003c3e = 0x0;
    *(uint8_t*)0x600000003c3d = 0x0;
    *(uint8_t*)0x600000003c3c = 0x0;
    *(uint8_t*)0x600000003c3b = 0x0;
    *(uint8_t*)0x600000003c3a = 0x0;
    *(uint8_t*)0x600000003c39 = 0x0;
    *(uint8_t*)0x600000003c38 = 0x0;
    *(uint8_t*)0x600000003c37 = 0x0;
    *(uint8_t*)0x600000003c36 = 0x0;
    *(uint8_t*)0x600000003c35 = 0x0;
    *(uint8_t*)0x600000003c34 = 0x0;
    *(uint8_t*)0x600000003c33 = 0x0;
    *(uint8_t*)0x600000003c32 = 0x0;
    *(uint8_t*)0x600000003c31 = 0x0;
    *(uint128_t*)0x600000003c30 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000003c4f = 0x0;
    *(uint8_t*)0x600000003c4e = 0x0;
    *(uint8_t*)0x600000003c4d = 0x0;
    *(uint8_t*)0x600000003c4c = 0x0;
    *(uint8_t*)0x600000003c4b = 0x0;
    *(uint8_t*)0x600000003c4a = 0x0;
    *(uint8_t*)0x600000003c49 = 0x0;
    *(uint8_t*)0x600000003c48 = 0x0;
    *(uint8_t*)0x600000003c47 = 0x0;
    *(uint8_t*)0x600000003c46 = 0x0;
    *(uint8_t*)0x600000003c45 = 0x0;
    *(uint8_t*)0x600000003c44 = 0x0;
    *(uint8_t*)0x600000003c43 = 0x0;
    *(uint8_t*)0x600000003c42 = 0x0;
    *(uint8_t*)0x600000003c41 = 0x0;
    *(uint128_t*)0x600000003c40 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990abd0;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000003c5f = 0x0;
    *(uint8_t*)0x600000003c5e = 0x0;
    *(uint8_t*)0x600000003c5d = 0x0;
    *(uint8_t*)0x600000003c5c = 0x0;
    *(uint8_t*)0x600000003c5b = 0x0;
    *(uint8_t*)0x600000003c5a = 0x0;
    *(uint8_t*)0x600000003c59 = 0x0;
    *(uint8_t*)0x600000003c58 = 0x0;
    *(uint8_t*)0x600000003c57 = 0x0;
    *(uint8_t*)0x600000003c56 = 0x0;
    *(uint8_t*)0x600000003c55 = 0x0;
    *(uint8_t*)0x600000003c54 = 0x0;
    *(uint8_t*)0x600000003c53 = 0x0;
    *(uint8_t*)0x600000003c52 = 0x0;
    *(uint8_t*)0x600000003c51 = 0x0;
    *(uint128_t*)0x600000003c50 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000003c6f = 0x0;
    *(uint8_t*)0x600000003c6e = 0x0;
    *(uint8_t*)0x600000003c6d = 0x0;
    *(uint8_t*)0x600000003c6c = 0x0;
    *(uint8_t*)0x600000003c6b = 0x0;
    *(uint8_t*)0x600000003c6a = 0x0;
    *(uint8_t*)0x600000003c69 = 0x0;
    *(uint8_t*)0x600000003c68 = 0x0;
    *(uint8_t*)0x600000003c67 = 0x0;
    *(uint8_t*)0x600000003c66 = 0x0;
    *(uint8_t*)0x600000003c65 = 0x0;
    *(uint8_t*)0x600000003c64 = 0x0;
    *(uint8_t*)0x600000003c63 = 0x0;
    *(uint8_t*)0x600000003c62 = 0x0;
    *(uint8_t*)0x600000003c61 = 0x0;
    *(uint128_t*)0x600000003c60 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000003c7f = 0x0;
    *(uint8_t*)0x600000003c7e = 0x0;
    *(uint8_t*)0x600000003c7d = 0x0;
    *(uint8_t*)0x600000003c7c = 0x0;
    *(uint8_t*)0x600000003c7b = 0x0;
    *(uint8_t*)0x600000003c7a = 0x0;
    *(uint8_t*)0x600000003c79 = 0x0;
    *(uint8_t*)0x600000003c78 = 0x0;
    *(uint8_t*)0x600000003c77 = 0x0;
    *(uint8_t*)0x600000003c76 = 0x0;
    *(uint8_t*)0x600000003c75 = 0x0;
    *(uint8_t*)0x600000003c74 = 0x0;
    *(uint8_t*)0x600000003c73 = 0x0;
    *(uint8_t*)0x600000003c72 = 0x0;
    *(uint8_t*)0x600000003c71 = 0x0;
    *(uint128_t*)0x600000003c70 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000003c8f = 0x0;
    *(uint8_t*)0x600000003c8e = 0x0;
    *(uint8_t*)0x600000003c8d = 0x0;
    *(uint8_t*)0x600000003c8c = 0x0;
    *(uint8_t*)0x600000003c8b = 0x0;
    *(uint8_t*)0x600000003c8a = 0x0;
    *(uint8_t*)0x600000003c89 = 0x0;
    *(uint8_t*)0x600000003c88 = 0x0;
    *(uint8_t*)0x600000003c87 = 0x0;
    *(uint8_t*)0x600000003c86 = 0x0;
    *(uint8_t*)0x600000003c85 = 0x0;
    *(uint8_t*)0x600000003c84 = 0x0;
    *(uint8_t*)0x600000003c83 = 0x0;
    *(uint8_t*)0x600000003c82 = 0x0;
    *(uint8_t*)0x600000003c81 = 0x0;
    *(uint128_t*)0x600000003c80 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000003c9f = 0x0;
    *(uint8_t*)0x600000003c9e = 0x0;
    *(uint8_t*)0x600000003c9d = 0x0;
    *(uint8_t*)0x600000003c9c = 0x0;
    *(uint8_t*)0x600000003c9b = 0x0;
    *(uint8_t*)0x600000003c9a = 0x0;
    *(uint8_t*)0x600000003c99 = 0x0;
    *(uint8_t*)0x600000003c98 = 0x0;
    *(uint8_t*)0x600000003c97 = 0x0;
    *(uint8_t*)0x600000003c96 = 0x0;
    *(uint8_t*)0x600000003c95 = 0x0;
    *(uint8_t*)0x600000003c94 = 0x0;
    *(uint8_t*)0x600000003c93 = 0x0;
    *(uint8_t*)0x600000003c92 = 0x0;
    *(uint8_t*)0x600000003c91 = 0x0;
    *(uint128_t*)0x600000003c90 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000003caf = 0x0;
    *(uint8_t*)0x600000003cae = 0x0;
    *(uint8_t*)0x600000003cad = 0x0;
    *(uint8_t*)0x600000003cac = 0x0;
    *(uint8_t*)0x600000003cab = 0x0;
    *(uint8_t*)0x600000003caa = 0x0;
    *(uint8_t*)0x600000003ca9 = 0x0;
    *(uint8_t*)0x600000003ca8 = 0x0;
    *(uint8_t*)0x600000003ca7 = 0x0;
    *(uint8_t*)0x600000003ca6 = 0x0;
    *(uint8_t*)0x600000003ca5 = 0x0;
    *(uint8_t*)0x600000003ca4 = 0x0;
    *(uint8_t*)0x600000003ca3 = 0x0;
    *(uint8_t*)0x600000003ca2 = 0x0;
    *(uint8_t*)0x600000003ca1 = 0x0;
    *(uint128_t*)0x600000003ca0 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000003cbf = 0x0;
    *(uint8_t*)0x600000003cbe = 0x0;
    *(uint8_t*)0x600000003cbd = 0x0;
    *(uint8_t*)0x600000003cbc = 0x0;
    *(uint8_t*)0x600000003cbb = 0x0;
    *(uint8_t*)0x600000003cba = 0x0;
    *(uint8_t*)0x600000003cb9 = 0x0;
    *(uint8_t*)0x600000003cb8 = 0x0;
    *(uint8_t*)0x600000003cb7 = 0x0;
    *(uint8_t*)0x600000003cb6 = 0x0;
    *(uint8_t*)0x600000003cb5 = 0x0;
    *(uint8_t*)0x600000003cb4 = 0x0;
    *(uint8_t*)0x600000003cb3 = 0x0;
    *(uint8_t*)0x600000003cb2 = 0x0;
    *(uint8_t*)0x600000003cb1 = 0x0;
    *(uint128_t*)0x600000003cb0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000003ccf = 0x0;
    *(uint8_t*)0x600000003cce = 0x0;
    *(uint8_t*)0x600000003ccd = 0x0;
    *(uint8_t*)0x600000003ccc = 0x0;
    *(uint8_t*)0x600000003ccb = 0x0;
    *(uint8_t*)0x600000003cca = 0x0;
    *(uint8_t*)0x600000003cc9 = 0x0;
    *(uint8_t*)0x600000003cc8 = 0x0;
    *(uint8_t*)0x600000003cc7 = 0x0;
    *(uint8_t*)0x600000003cc6 = 0x0;
    *(uint8_t*)0x600000003cc5 = 0x0;
    *(uint8_t*)0x600000003cc4 = 0x0;
    *(uint8_t*)0x600000003cc3 = 0x0;
    *(uint8_t*)0x600000003cc2 = 0x0;
    *(uint8_t*)0x600000003cc1 = 0x0;
    *(uint128_t*)0x600000003cc0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990ab50;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000003cdf = 0x0;
    *(uint8_t*)0x600000003cde = 0x0;
    *(uint8_t*)0x600000003cdd = 0x0;
    *(uint8_t*)0x600000003cdc = 0x0;
    *(uint8_t*)0x600000003cdb = 0x0;
    *(uint8_t*)0x600000003cda = 0x0;
    *(uint8_t*)0x600000003cd9 = 0x0;
    *(uint8_t*)0x600000003cd8 = 0x0;
    *(uint8_t*)0x600000003cd7 = 0x0;
    *(uint8_t*)0x600000003cd6 = 0x0;
    *(uint8_t*)0x600000003cd5 = 0x0;
    *(uint8_t*)0x600000003cd4 = 0x0;
    *(uint8_t*)0x600000003cd3 = 0x0;
    *(uint8_t*)0x600000003cd2 = 0x0;
    *(uint8_t*)0x600000003cd1 = 0x0;
    *(uint128_t*)0x600000003cd0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000003cef = 0x0;
    *(uint8_t*)0x600000003cee = 0x0;
    *(uint8_t*)0x600000003ced = 0x0;
    *(uint8_t*)0x600000003cec = 0x0;
    *(uint8_t*)0x600000003ceb = 0x0;
    *(uint8_t*)0x600000003cea = 0x0;
    *(uint8_t*)0x600000003ce9 = 0x0;
    *(uint8_t*)0x600000003ce8 = 0x0;
    *(uint8_t*)0x600000003ce7 = 0x0;
    *(uint8_t*)0x600000003ce6 = 0x0;
    *(uint8_t*)0x600000003ce5 = 0x0;
    *(uint8_t*)0x600000003ce4 = 0x0;
    *(uint8_t*)0x600000003ce3 = 0x0;
    *(uint8_t*)0x600000003ce2 = 0x0;
    *(uint8_t*)0x600000003ce1 = 0x0;
    *(uint128_t*)0x600000003ce0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000003cff = 0x0;
    *(uint8_t*)0x600000003cfe = 0x0;
    *(uint8_t*)0x600000003cfd = 0x0;
    *(uint8_t*)0x600000003cfc = 0x0;
    *(uint8_t*)0x600000003cfb = 0x0;
    *(uint8_t*)0x600000003cfa = 0x0;
    *(uint8_t*)0x600000003cf9 = 0x0;
    *(uint8_t*)0x600000003cf8 = 0x0;
    *(uint8_t*)0x600000003cf7 = 0x0;
    *(uint8_t*)0x600000003cf6 = 0x0;
    *(uint8_t*)0x600000003cf5 = 0x0;
    *(uint8_t*)0x600000003cf4 = 0x0;
    *(uint8_t*)0x600000003cf3 = 0x0;
    *(uint8_t*)0x600000003cf2 = 0x0;
    *(uint8_t*)0x600000003cf1 = 0x0;
    *(uint128_t*)0x600000003cf0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000003d0f = 0x0;
    *(uint8_t*)0x600000003d0e = 0x0;
    *(uint8_t*)0x600000003d0d = 0x0;
    *(uint8_t*)0x600000003d0c = 0x0;
    *(uint8_t*)0x600000003d0b = 0x0;
    *(uint8_t*)0x600000003d0a = 0x0;
    *(uint8_t*)0x600000003d09 = 0x0;
    *(uint8_t*)0x600000003d08 = 0x0;
    *(uint8_t*)0x600000003d07 = 0x0;
    *(uint8_t*)0x600000003d06 = 0x0;
    *(uint8_t*)0x600000003d05 = 0x0;
    *(uint8_t*)0x600000003d04 = 0x0;
    *(uint8_t*)0x600000003d03 = 0x0;
    *(uint8_t*)0x600000003d02 = 0x0;
    *(uint8_t*)0x600000003d01 = 0x0;
    *(uint128_t*)0x600000003d00 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000003d1f = 0x0;
    *(uint8_t*)0x600000003d1e = 0x0;
    *(uint8_t*)0x600000003d1d = 0x0;
    *(uint8_t*)0x600000003d1c = 0x0;
    *(uint8_t*)0x600000003d1b = 0x0;
    *(uint8_t*)0x600000003d1a = 0x0;
    *(uint8_t*)0x600000003d19 = 0x0;
    *(uint8_t*)0x600000003d18 = 0x0;
    *(uint8_t*)0x600000003d17 = 0x0;
    *(uint8_t*)0x600000003d16 = 0x0;
    *(uint8_t*)0x600000003d15 = 0x0;
    *(uint8_t*)0x600000003d14 = 0x0;
    *(uint8_t*)0x600000003d13 = 0x0;
    *(uint8_t*)0x600000003d12 = 0x0;
    *(uint8_t*)0x600000003d11 = 0x0;
    *(uint128_t*)0x600000003d10 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000003d2f = 0x0;
    *(uint8_t*)0x600000003d2e = 0x0;
    *(uint8_t*)0x600000003d2d = 0x0;
    *(uint8_t*)0x600000003d2c = 0x0;
    *(uint8_t*)0x600000003d2b = 0x0;
    *(uint8_t*)0x600000003d2a = 0x0;
    *(uint8_t*)0x600000003d29 = 0x0;
    *(uint8_t*)0x600000003d28 = 0x0;
    *(uint8_t*)0x600000003d27 = 0x0;
    *(uint8_t*)0x600000003d26 = 0x0;
    *(uint8_t*)0x600000003d25 = 0x0;
    *(uint8_t*)0x600000003d24 = 0x0;
    *(uint8_t*)0x600000003d23 = 0x0;
    *(uint8_t*)0x600000003d22 = 0x0;
    *(uint8_t*)0x600000003d21 = 0x0;
    *(uint128_t*)0x600000003d20 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000003d3f = 0x0;
    *(uint8_t*)0x600000003d3e = 0x0;
    *(uint8_t*)0x600000003d3d = 0x0;
    *(uint8_t*)0x600000003d3c = 0x0;
    *(uint8_t*)0x600000003d3b = 0x0;
    *(uint8_t*)0x600000003d3a = 0x0;
    *(uint8_t*)0x600000003d39 = 0x0;
    *(uint8_t*)0x600000003d38 = 0x0;
    *(uint8_t*)0x600000003d37 = 0x0;
    *(uint8_t*)0x600000003d36 = 0x0;
    *(uint8_t*)0x600000003d35 = 0x0;
    *(uint8_t*)0x600000003d34 = 0x0;
    *(uint8_t*)0x600000003d33 = 0x0;
    *(uint8_t*)0x600000003d32 = 0x0;
    *(uint8_t*)0x600000003d31 = 0x0;
    *(uint128_t*)0x600000003d30 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000003d4f = 0x0;
    *(uint8_t*)0x600000003d4e = 0x0;
    *(uint8_t*)0x600000003d4d = 0x0;
    *(uint8_t*)0x600000003d4c = 0x0;
    *(uint8_t*)0x600000003d4b = 0x0;
    *(uint8_t*)0x600000003d4a = 0x0;
    *(uint8_t*)0x600000003d49 = 0x0;
    *(uint8_t*)0x600000003d48 = 0x0;
    *(uint8_t*)0x600000003d47 = 0x0;
    *(uint8_t*)0x600000003d46 = 0x0;
    *(uint8_t*)0x600000003d45 = 0x0;
    *(uint8_t*)0x600000003d44 = 0x0;
    *(uint8_t*)0x600000003d43 = 0x0;
    *(uint8_t*)0x600000003d42 = 0x0;
    *(uint8_t*)0x600000003d41 = 0x0;
    *(uint128_t*)0x600000003d40 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990aad0;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000003d5f = 0x0;
    *(uint8_t*)0x600000003d5e = 0x0;
    *(uint8_t*)0x600000003d5d = 0x0;
    *(uint8_t*)0x600000003d5c = 0x0;
    *(uint8_t*)0x600000003d5b = 0x0;
    *(uint8_t*)0x600000003d5a = 0x0;
    *(uint8_t*)0x600000003d59 = 0x0;
    *(uint8_t*)0x600000003d58 = 0x0;
    *(uint8_t*)0x600000003d57 = 0x0;
    *(uint8_t*)0x600000003d56 = 0x0;
    *(uint8_t*)0x600000003d55 = 0x0;
    *(uint8_t*)0x600000003d54 = 0x0;
    *(uint8_t*)0x600000003d53 = 0x0;
    *(uint8_t*)0x600000003d52 = 0x0;
    *(uint8_t*)0x600000003d51 = 0x0;
    *(uint128_t*)0x600000003d50 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000003d6f = 0x0;
    *(uint8_t*)0x600000003d6e = 0x0;
    *(uint8_t*)0x600000003d6d = 0x0;
    *(uint8_t*)0x600000003d6c = 0x0;
    *(uint8_t*)0x600000003d6b = 0x0;
    *(uint8_t*)0x600000003d6a = 0x0;
    *(uint8_t*)0x600000003d69 = 0x0;
    *(uint8_t*)0x600000003d68 = 0x0;
    *(uint8_t*)0x600000003d67 = 0x0;
    *(uint8_t*)0x600000003d66 = 0x0;
    *(uint8_t*)0x600000003d65 = 0x0;
    *(uint8_t*)0x600000003d64 = 0x0;
    *(uint8_t*)0x600000003d63 = 0x0;
    *(uint8_t*)0x600000003d62 = 0x0;
    *(uint8_t*)0x600000003d61 = 0x0;
    *(uint128_t*)0x600000003d60 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000003d7f = 0x0;
    *(uint8_t*)0x600000003d7e = 0x0;
    *(uint8_t*)0x600000003d7d = 0x0;
    *(uint8_t*)0x600000003d7c = 0x0;
    *(uint8_t*)0x600000003d7b = 0x0;
    *(uint8_t*)0x600000003d7a = 0x0;
    *(uint8_t*)0x600000003d79 = 0x0;
    *(uint8_t*)0x600000003d78 = 0x0;
    *(uint8_t*)0x600000003d77 = 0x0;
    *(uint8_t*)0x600000003d76 = 0x0;
    *(uint8_t*)0x600000003d75 = 0x0;
    *(uint8_t*)0x600000003d74 = 0x0;
    *(uint8_t*)0x600000003d73 = 0x0;
    *(uint8_t*)0x600000003d72 = 0x0;
    *(uint8_t*)0x600000003d71 = 0x0;
    *(uint128_t*)0x600000003d70 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000003d8f = 0x0;
    *(uint8_t*)0x600000003d8e = 0x0;
    *(uint8_t*)0x600000003d8d = 0x0;
    *(uint8_t*)0x600000003d8c = 0x0;
    *(uint8_t*)0x600000003d8b = 0x0;
    *(uint8_t*)0x600000003d8a = 0x0;
    *(uint8_t*)0x600000003d89 = 0x0;
    *(uint8_t*)0x600000003d88 = 0x0;
    *(uint8_t*)0x600000003d87 = 0x0;
    *(uint8_t*)0x600000003d86 = 0x0;
    *(uint8_t*)0x600000003d85 = 0x0;
    *(uint8_t*)0x600000003d84 = 0x0;
    *(uint8_t*)0x600000003d83 = 0x0;
    *(uint8_t*)0x600000003d82 = 0x0;
    *(uint8_t*)0x600000003d81 = 0x0;
    *(uint128_t*)0x600000003d80 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000003d9f = 0x0;
    *(uint8_t*)0x600000003d9e = 0x0;
    *(uint8_t*)0x600000003d9d = 0x0;
    *(uint8_t*)0x600000003d9c = 0x0;
    *(uint8_t*)0x600000003d9b = 0x0;
    *(uint8_t*)0x600000003d9a = 0x0;
    *(uint8_t*)0x600000003d99 = 0x0;
    *(uint8_t*)0x600000003d98 = 0x0;
    *(uint8_t*)0x600000003d97 = 0x0;
    *(uint8_t*)0x600000003d96 = 0x0;
    *(uint8_t*)0x600000003d95 = 0x0;
    *(uint8_t*)0x600000003d94 = 0x0;
    *(uint8_t*)0x600000003d93 = 0x0;
    *(uint8_t*)0x600000003d92 = 0x0;
    *(uint8_t*)0x600000003d91 = 0x0;
    *(uint128_t*)0x600000003d90 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000003daf = 0x0;
    *(uint8_t*)0x600000003dae = 0x0;
    *(uint8_t*)0x600000003dad = 0x0;
    *(uint8_t*)0x600000003dac = 0x0;
    *(uint8_t*)0x600000003dab = 0x0;
    *(uint8_t*)0x600000003daa = 0x0;
    *(uint8_t*)0x600000003da9 = 0x0;
    *(uint8_t*)0x600000003da8 = 0x0;
    *(uint8_t*)0x600000003da7 = 0x0;
    *(uint8_t*)0x600000003da6 = 0x0;
    *(uint8_t*)0x600000003da5 = 0x0;
    *(uint8_t*)0x600000003da4 = 0x0;
    *(uint8_t*)0x600000003da3 = 0x0;
    *(uint8_t*)0x600000003da2 = 0x0;
    *(uint8_t*)0x600000003da1 = 0x0;
    *(uint128_t*)0x600000003da0 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000003dbf = 0x0;
    *(uint8_t*)0x600000003dbe = 0x0;
    *(uint8_t*)0x600000003dbd = 0x0;
    *(uint8_t*)0x600000003dbc = 0x0;
    *(uint8_t*)0x600000003dbb = 0x0;
    *(uint8_t*)0x600000003dba = 0x0;
    *(uint8_t*)0x600000003db9 = 0x0;
    *(uint8_t*)0x600000003db8 = 0x0;
    *(uint8_t*)0x600000003db7 = 0x0;
    *(uint8_t*)0x600000003db6 = 0x0;
    *(uint8_t*)0x600000003db5 = 0x0;
    *(uint8_t*)0x600000003db4 = 0x0;
    *(uint8_t*)0x600000003db3 = 0x0;
    *(uint8_t*)0x600000003db2 = 0x0;
    *(uint8_t*)0x600000003db1 = 0x0;
    *(uint128_t*)0x600000003db0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000003dcf = 0x0;
    *(uint8_t*)0x600000003dce = 0x0;
    *(uint8_t*)0x600000003dcd = 0x0;
    *(uint8_t*)0x600000003dcc = 0x0;
    *(uint8_t*)0x600000003dcb = 0x0;
    *(uint8_t*)0x600000003dca = 0x0;
    *(uint8_t*)0x600000003dc9 = 0x0;
    *(uint8_t*)0x600000003dc8 = 0x0;
    *(uint8_t*)0x600000003dc7 = 0x0;
    *(uint8_t*)0x600000003dc6 = 0x0;
    *(uint8_t*)0x600000003dc5 = 0x0;
    *(uint8_t*)0x600000003dc4 = 0x0;
    *(uint8_t*)0x600000003dc3 = 0x0;
    *(uint8_t*)0x600000003dc2 = 0x0;
    *(uint8_t*)0x600000003dc1 = 0x0;
    *(uint128_t*)0x600000003dc0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990aa50;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000003ddf = 0x0;
    *(uint8_t*)0x600000003dde = 0x0;
    *(uint8_t*)0x600000003ddd = 0x0;
    *(uint8_t*)0x600000003ddc = 0x0;
    *(uint8_t*)0x600000003ddb = 0x0;
    *(uint8_t*)0x600000003dda = 0x0;
    *(uint8_t*)0x600000003dd9 = 0x0;
    *(uint8_t*)0x600000003dd8 = 0x0;
    *(uint8_t*)0x600000003dd7 = 0x0;
    *(uint8_t*)0x600000003dd6 = 0x0;
    *(uint8_t*)0x600000003dd5 = 0x0;
    *(uint8_t*)0x600000003dd4 = 0x0;
    *(uint8_t*)0x600000003dd3 = 0x0;
    *(uint8_t*)0x600000003dd2 = 0x0;
    *(uint8_t*)0x600000003dd1 = 0x0;
    *(uint128_t*)0x600000003dd0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000003def = 0x0;
    *(uint8_t*)0x600000003dee = 0x0;
    *(uint8_t*)0x600000003ded = 0x0;
    *(uint8_t*)0x600000003dec = 0x0;
    *(uint8_t*)0x600000003deb = 0x0;
    *(uint8_t*)0x600000003dea = 0x0;
    *(uint8_t*)0x600000003de9 = 0x0;
    *(uint8_t*)0x600000003de8 = 0x0;
    *(uint8_t*)0x600000003de7 = 0x0;
    *(uint8_t*)0x600000003de6 = 0x0;
    *(uint8_t*)0x600000003de5 = 0x0;
    *(uint8_t*)0x600000003de4 = 0x0;
    *(uint8_t*)0x600000003de3 = 0x0;
    *(uint8_t*)0x600000003de2 = 0x0;
    *(uint8_t*)0x600000003de1 = 0x0;
    *(uint128_t*)0x600000003de0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000003dff = 0x0;
    *(uint8_t*)0x600000003dfe = 0x0;
    *(uint8_t*)0x600000003dfd = 0x0;
    *(uint8_t*)0x600000003dfc = 0x0;
    *(uint8_t*)0x600000003dfb = 0x0;
    *(uint8_t*)0x600000003dfa = 0x0;
    *(uint8_t*)0x600000003df9 = 0x0;
    *(uint8_t*)0x600000003df8 = 0x0;
    *(uint8_t*)0x600000003df7 = 0x0;
    *(uint8_t*)0x600000003df6 = 0x0;
    *(uint8_t*)0x600000003df5 = 0x0;
    *(uint8_t*)0x600000003df4 = 0x0;
    *(uint8_t*)0x600000003df3 = 0x0;
    *(uint8_t*)0x600000003df2 = 0x0;
    *(uint8_t*)0x600000003df1 = 0x0;
    *(uint128_t*)0x600000003df0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000003e0f = 0x0;
    *(uint8_t*)0x600000003e0e = 0x0;
    *(uint8_t*)0x600000003e0d = 0x0;
    *(uint8_t*)0x600000003e0c = 0x0;
    *(uint8_t*)0x600000003e0b = 0x0;
    *(uint8_t*)0x600000003e0a = 0x0;
    *(uint8_t*)0x600000003e09 = 0x0;
    *(uint8_t*)0x600000003e08 = 0x0;
    *(uint8_t*)0x600000003e07 = 0x0;
    *(uint8_t*)0x600000003e06 = 0x0;
    *(uint8_t*)0x600000003e05 = 0x0;
    *(uint8_t*)0x600000003e04 = 0x0;
    *(uint8_t*)0x600000003e03 = 0x0;
    *(uint8_t*)0x600000003e02 = 0x0;
    *(uint8_t*)0x600000003e01 = 0x0;
    *(uint128_t*)0x600000003e00 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000003e1f = 0x0;
    *(uint8_t*)0x600000003e1e = 0x0;
    *(uint8_t*)0x600000003e1d = 0x0;
    *(uint8_t*)0x600000003e1c = 0x0;
    *(uint8_t*)0x600000003e1b = 0x0;
    *(uint8_t*)0x600000003e1a = 0x0;
    *(uint8_t*)0x600000003e19 = 0x0;
    *(uint8_t*)0x600000003e18 = 0x0;
    *(uint8_t*)0x600000003e17 = 0x0;
    *(uint8_t*)0x600000003e16 = 0x0;
    *(uint8_t*)0x600000003e15 = 0x0;
    *(uint8_t*)0x600000003e14 = 0x0;
    *(uint8_t*)0x600000003e13 = 0x0;
    *(uint8_t*)0x600000003e12 = 0x0;
    *(uint8_t*)0x600000003e11 = 0x0;
    *(uint128_t*)0x600000003e10 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000003e2f = 0x0;
    *(uint8_t*)0x600000003e2e = 0x0;
    *(uint8_t*)0x600000003e2d = 0x0;
    *(uint8_t*)0x600000003e2c = 0x0;
    *(uint8_t*)0x600000003e2b = 0x0;
    *(uint8_t*)0x600000003e2a = 0x0;
    *(uint8_t*)0x600000003e29 = 0x0;
    *(uint8_t*)0x600000003e28 = 0x0;
    *(uint8_t*)0x600000003e27 = 0x0;
    *(uint8_t*)0x600000003e26 = 0x0;
    *(uint8_t*)0x600000003e25 = 0x0;
    *(uint8_t*)0x600000003e24 = 0x0;
    *(uint8_t*)0x600000003e23 = 0x0;
    *(uint8_t*)0x600000003e22 = 0x0;
    *(uint8_t*)0x600000003e21 = 0x0;
    *(uint128_t*)0x600000003e20 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000003e3f = 0x0;
    *(uint8_t*)0x600000003e3e = 0x0;
    *(uint8_t*)0x600000003e3d = 0x0;
    *(uint8_t*)0x600000003e3c = 0x0;
    *(uint8_t*)0x600000003e3b = 0x0;
    *(uint8_t*)0x600000003e3a = 0x0;
    *(uint8_t*)0x600000003e39 = 0x0;
    *(uint8_t*)0x600000003e38 = 0x0;
    *(uint8_t*)0x600000003e37 = 0x0;
    *(uint8_t*)0x600000003e36 = 0x0;
    *(uint8_t*)0x600000003e35 = 0x0;
    *(uint8_t*)0x600000003e34 = 0x0;
    *(uint8_t*)0x600000003e33 = 0x0;
    *(uint8_t*)0x600000003e32 = 0x0;
    *(uint8_t*)0x600000003e31 = 0x0;
    *(uint128_t*)0x600000003e30 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000003e4f = 0x0;
    *(uint8_t*)0x600000003e4e = 0x0;
    *(uint8_t*)0x600000003e4d = 0x0;
    *(uint8_t*)0x600000003e4c = 0x0;
    *(uint8_t*)0x600000003e4b = 0x0;
    *(uint8_t*)0x600000003e4a = 0x0;
    *(uint8_t*)0x600000003e49 = 0x0;
    *(uint8_t*)0x600000003e48 = 0x0;
    *(uint8_t*)0x600000003e47 = 0x0;
    *(uint8_t*)0x600000003e46 = 0x0;
    *(uint8_t*)0x600000003e45 = 0x0;
    *(uint8_t*)0x600000003e44 = 0x0;
    *(uint8_t*)0x600000003e43 = 0x0;
    *(uint8_t*)0x600000003e42 = 0x0;
    *(uint8_t*)0x600000003e41 = 0x0;
    *(uint128_t*)0x600000003e40 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990a9d0;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000003e5f = 0x0;
    *(uint8_t*)0x600000003e5e = 0x0;
    *(uint8_t*)0x600000003e5d = 0x0;
    *(uint8_t*)0x600000003e5c = 0x0;
    *(uint8_t*)0x600000003e5b = 0x0;
    *(uint8_t*)0x600000003e5a = 0x0;
    *(uint8_t*)0x600000003e59 = 0x0;
    *(uint8_t*)0x600000003e58 = 0x0;
    *(uint8_t*)0x600000003e57 = 0x0;
    *(uint8_t*)0x600000003e56 = 0x0;
    *(uint8_t*)0x600000003e55 = 0x0;
    *(uint8_t*)0x600000003e54 = 0x0;
    *(uint8_t*)0x600000003e53 = 0x0;
    *(uint8_t*)0x600000003e52 = 0x0;
    *(uint8_t*)0x600000003e51 = 0x0;
    *(uint128_t*)0x600000003e50 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000003e6f = 0x0;
    *(uint8_t*)0x600000003e6e = 0x0;
    *(uint8_t*)0x600000003e6d = 0x0;
    *(uint8_t*)0x600000003e6c = 0x0;
    *(uint8_t*)0x600000003e6b = 0x0;
    *(uint8_t*)0x600000003e6a = 0x0;
    *(uint8_t*)0x600000003e69 = 0x0;
    *(uint8_t*)0x600000003e68 = 0x0;
    *(uint8_t*)0x600000003e67 = 0x0;
    *(uint8_t*)0x600000003e66 = 0x0;
    *(uint8_t*)0x600000003e65 = 0x0;
    *(uint8_t*)0x600000003e64 = 0x0;
    *(uint8_t*)0x600000003e63 = 0x0;
    *(uint8_t*)0x600000003e62 = 0x0;
    *(uint8_t*)0x600000003e61 = 0x0;
    *(uint128_t*)0x600000003e60 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000003e7f = 0x0;
    *(uint8_t*)0x600000003e7e = 0x0;
    *(uint8_t*)0x600000003e7d = 0x0;
    *(uint8_t*)0x600000003e7c = 0x0;
    *(uint8_t*)0x600000003e7b = 0x0;
    *(uint8_t*)0x600000003e7a = 0x0;
    *(uint8_t*)0x600000003e79 = 0x0;
    *(uint8_t*)0x600000003e78 = 0x0;
    *(uint8_t*)0x600000003e77 = 0x0;
    *(uint8_t*)0x600000003e76 = 0x0;
    *(uint8_t*)0x600000003e75 = 0x0;
    *(uint8_t*)0x600000003e74 = 0x0;
    *(uint8_t*)0x600000003e73 = 0x0;
    *(uint8_t*)0x600000003e72 = 0x0;
    *(uint8_t*)0x600000003e71 = 0x0;
    *(uint128_t*)0x600000003e70 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000003e8f = 0x0;
    *(uint8_t*)0x600000003e8e = 0x0;
    *(uint8_t*)0x600000003e8d = 0x0;
    *(uint8_t*)0x600000003e8c = 0x0;
    *(uint8_t*)0x600000003e8b = 0x0;
    *(uint8_t*)0x600000003e8a = 0x0;
    *(uint8_t*)0x600000003e89 = 0x0;
    *(uint8_t*)0x600000003e88 = 0x0;
    *(uint8_t*)0x600000003e87 = 0x0;
    *(uint8_t*)0x600000003e86 = 0x0;
    *(uint8_t*)0x600000003e85 = 0x0;
    *(uint8_t*)0x600000003e84 = 0x0;
    *(uint8_t*)0x600000003e83 = 0x0;
    *(uint8_t*)0x600000003e82 = 0x0;
    *(uint8_t*)0x600000003e81 = 0x0;
    *(uint128_t*)0x600000003e80 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000003e9f = 0x0;
    *(uint8_t*)0x600000003e9e = 0x0;
    *(uint8_t*)0x600000003e9d = 0x0;
    *(uint8_t*)0x600000003e9c = 0x0;
    *(uint8_t*)0x600000003e9b = 0x0;
    *(uint8_t*)0x600000003e9a = 0x0;
    *(uint8_t*)0x600000003e99 = 0x0;
    *(uint8_t*)0x600000003e98 = 0x0;
    *(uint8_t*)0x600000003e97 = 0x0;
    *(uint8_t*)0x600000003e96 = 0x0;
    *(uint8_t*)0x600000003e95 = 0x0;
    *(uint8_t*)0x600000003e94 = 0x0;
    *(uint8_t*)0x600000003e93 = 0x0;
    *(uint8_t*)0x600000003e92 = 0x0;
    *(uint8_t*)0x600000003e91 = 0x0;
    *(uint128_t*)0x600000003e90 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000003eaf = 0x0;
    *(uint8_t*)0x600000003eae = 0x0;
    *(uint8_t*)0x600000003ead = 0x0;
    *(uint8_t*)0x600000003eac = 0x0;
    *(uint8_t*)0x600000003eab = 0x0;
    *(uint8_t*)0x600000003eaa = 0x0;
    *(uint8_t*)0x600000003ea9 = 0x0;
    *(uint8_t*)0x600000003ea8 = 0x0;
    *(uint8_t*)0x600000003ea7 = 0x0;
    *(uint8_t*)0x600000003ea6 = 0x0;
    *(uint8_t*)0x600000003ea5 = 0x0;
    *(uint8_t*)0x600000003ea4 = 0x0;
    *(uint8_t*)0x600000003ea3 = 0x0;
    *(uint8_t*)0x600000003ea2 = 0x0;
    *(uint8_t*)0x600000003ea1 = 0x0;
    *(uint128_t*)0x600000003ea0 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000003ebf = 0x0;
    *(uint8_t*)0x600000003ebe = 0x0;
    *(uint8_t*)0x600000003ebd = 0x0;
    *(uint8_t*)0x600000003ebc = 0x0;
    *(uint8_t*)0x600000003ebb = 0x0;
    *(uint8_t*)0x600000003eba = 0x0;
    *(uint8_t*)0x600000003eb9 = 0x0;
    *(uint8_t*)0x600000003eb8 = 0x0;
    *(uint8_t*)0x600000003eb7 = 0x0;
    *(uint8_t*)0x600000003eb6 = 0x0;
    *(uint8_t*)0x600000003eb5 = 0x0;
    *(uint8_t*)0x600000003eb4 = 0x0;
    *(uint8_t*)0x600000003eb3 = 0x0;
    *(uint8_t*)0x600000003eb2 = 0x0;
    *(uint8_t*)0x600000003eb1 = 0x0;
    *(uint128_t*)0x600000003eb0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000003ecf = 0x0;
    *(uint8_t*)0x600000003ece = 0x0;
    *(uint8_t*)0x600000003ecd = 0x0;
    *(uint8_t*)0x600000003ecc = 0x0;
    *(uint8_t*)0x600000003ecb = 0x0;
    *(uint8_t*)0x600000003eca = 0x0;
    *(uint8_t*)0x600000003ec9 = 0x0;
    *(uint8_t*)0x600000003ec8 = 0x0;
    *(uint8_t*)0x600000003ec7 = 0x0;
    *(uint8_t*)0x600000003ec6 = 0x0;
    *(uint8_t*)0x600000003ec5 = 0x0;
    *(uint8_t*)0x600000003ec4 = 0x0;
    *(uint8_t*)0x600000003ec3 = 0x0;
    *(uint8_t*)0x600000003ec2 = 0x0;
    *(uint8_t*)0x600000003ec1 = 0x0;
    *(uint128_t*)0x600000003ec0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990a950;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000003edf = 0x0;
    *(uint8_t*)0x600000003ede = 0x0;
    *(uint8_t*)0x600000003edd = 0x0;
    *(uint8_t*)0x600000003edc = 0x0;
    *(uint8_t*)0x600000003edb = 0x0;
    *(uint8_t*)0x600000003eda = 0x0;
    *(uint8_t*)0x600000003ed9 = 0x0;
    *(uint8_t*)0x600000003ed8 = 0x0;
    *(uint8_t*)0x600000003ed7 = 0x0;
    *(uint8_t*)0x600000003ed6 = 0x0;
    *(uint8_t*)0x600000003ed5 = 0x0;
    *(uint8_t*)0x600000003ed4 = 0x0;
    *(uint8_t*)0x600000003ed3 = 0x0;
    *(uint8_t*)0x600000003ed2 = 0x0;
    *(uint8_t*)0x600000003ed1 = 0x0;
    *(uint128_t*)0x600000003ed0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000003eef = 0x0;
    *(uint8_t*)0x600000003eee = 0x0;
    *(uint8_t*)0x600000003eed = 0x0;
    *(uint8_t*)0x600000003eec = 0x0;
    *(uint8_t*)0x600000003eeb = 0x0;
    *(uint8_t*)0x600000003eea = 0x0;
    *(uint8_t*)0x600000003ee9 = 0x0;
    *(uint8_t*)0x600000003ee8 = 0x0;
    *(uint8_t*)0x600000003ee7 = 0x0;
    *(uint8_t*)0x600000003ee6 = 0x0;
    *(uint8_t*)0x600000003ee5 = 0x0;
    *(uint8_t*)0x600000003ee4 = 0x0;
    *(uint8_t*)0x600000003ee3 = 0x0;
    *(uint8_t*)0x600000003ee2 = 0x0;
    *(uint8_t*)0x600000003ee1 = 0x0;
    *(uint128_t*)0x600000003ee0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000003eff = 0x0;
    *(uint8_t*)0x600000003efe = 0x0;
    *(uint8_t*)0x600000003efd = 0x0;
    *(uint8_t*)0x600000003efc = 0x0;
    *(uint8_t*)0x600000003efb = 0x0;
    *(uint8_t*)0x600000003efa = 0x0;
    *(uint8_t*)0x600000003ef9 = 0x0;
    *(uint8_t*)0x600000003ef8 = 0x0;
    *(uint8_t*)0x600000003ef7 = 0x0;
    *(uint8_t*)0x600000003ef6 = 0x0;
    *(uint8_t*)0x600000003ef5 = 0x0;
    *(uint8_t*)0x600000003ef4 = 0x0;
    *(uint8_t*)0x600000003ef3 = 0x0;
    *(uint8_t*)0x600000003ef2 = 0x0;
    *(uint8_t*)0x600000003ef1 = 0x0;
    *(uint128_t*)0x600000003ef0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000003f0f = 0x0;
    *(uint8_t*)0x600000003f0e = 0x0;
    *(uint8_t*)0x600000003f0d = 0x0;
    *(uint8_t*)0x600000003f0c = 0x0;
    *(uint8_t*)0x600000003f0b = 0x0;
    *(uint8_t*)0x600000003f0a = 0x0;
    *(uint8_t*)0x600000003f09 = 0x0;
    *(uint8_t*)0x600000003f08 = 0x0;
    *(uint8_t*)0x600000003f07 = 0x0;
    *(uint8_t*)0x600000003f06 = 0x0;
    *(uint8_t*)0x600000003f05 = 0x0;
    *(uint8_t*)0x600000003f04 = 0x0;
    *(uint8_t*)0x600000003f03 = 0x0;
    *(uint8_t*)0x600000003f02 = 0x0;
    *(uint8_t*)0x600000003f01 = 0x0;
    *(uint128_t*)0x600000003f00 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000003f1f = 0x0;
    *(uint8_t*)0x600000003f1e = 0x0;
    *(uint8_t*)0x600000003f1d = 0x0;
    *(uint8_t*)0x600000003f1c = 0x0;
    *(uint8_t*)0x600000003f1b = 0x0;
    *(uint8_t*)0x600000003f1a = 0x0;
    *(uint8_t*)0x600000003f19 = 0x0;
    *(uint8_t*)0x600000003f18 = 0x0;
    *(uint8_t*)0x600000003f17 = 0x0;
    *(uint8_t*)0x600000003f16 = 0x0;
    *(uint8_t*)0x600000003f15 = 0x0;
    *(uint8_t*)0x600000003f14 = 0x0;
    *(uint8_t*)0x600000003f13 = 0x0;
    *(uint8_t*)0x600000003f12 = 0x0;
    *(uint8_t*)0x600000003f11 = 0x0;
    *(uint128_t*)0x600000003f10 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000003f2f = 0x0;
    *(uint8_t*)0x600000003f2e = 0x0;
    *(uint8_t*)0x600000003f2d = 0x0;
    *(uint8_t*)0x600000003f2c = 0x0;
    *(uint8_t*)0x600000003f2b = 0x0;
    *(uint8_t*)0x600000003f2a = 0x0;
    *(uint8_t*)0x600000003f29 = 0x0;
    *(uint8_t*)0x600000003f28 = 0x0;
    *(uint8_t*)0x600000003f27 = 0x0;
    *(uint8_t*)0x600000003f26 = 0x0;
    *(uint8_t*)0x600000003f25 = 0x0;
    *(uint8_t*)0x600000003f24 = 0x0;
    *(uint8_t*)0x600000003f23 = 0x0;
    *(uint8_t*)0x600000003f22 = 0x0;
    *(uint8_t*)0x600000003f21 = 0x0;
    *(uint128_t*)0x600000003f20 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000003f3f = 0x0;
    *(uint8_t*)0x600000003f3e = 0x0;
    *(uint8_t*)0x600000003f3d = 0x0;
    *(uint8_t*)0x600000003f3c = 0x0;
    *(uint8_t*)0x600000003f3b = 0x0;
    *(uint8_t*)0x600000003f3a = 0x0;
    *(uint8_t*)0x600000003f39 = 0x0;
    *(uint8_t*)0x600000003f38 = 0x0;
    *(uint8_t*)0x600000003f37 = 0x0;
    *(uint8_t*)0x600000003f36 = 0x0;
    *(uint8_t*)0x600000003f35 = 0x0;
    *(uint8_t*)0x600000003f34 = 0x0;
    *(uint8_t*)0x600000003f33 = 0x0;
    *(uint8_t*)0x600000003f32 = 0x0;
    *(uint8_t*)0x600000003f31 = 0x0;
    *(uint128_t*)0x600000003f30 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000003f4f = 0x0;
    *(uint8_t*)0x600000003f4e = 0x0;
    *(uint8_t*)0x600000003f4d = 0x0;
    *(uint8_t*)0x600000003f4c = 0x0;
    *(uint8_t*)0x600000003f4b = 0x0;
    *(uint8_t*)0x600000003f4a = 0x0;
    *(uint8_t*)0x600000003f49 = 0x0;
    *(uint8_t*)0x600000003f48 = 0x0;
    *(uint8_t*)0x600000003f47 = 0x0;
    *(uint8_t*)0x600000003f46 = 0x0;
    *(uint8_t*)0x600000003f45 = 0x0;
    *(uint8_t*)0x600000003f44 = 0x0;
    *(uint8_t*)0x600000003f43 = 0x0;
    *(uint8_t*)0x600000003f42 = 0x0;
    *(uint8_t*)0x600000003f41 = 0x0;
    *(uint128_t*)0x600000003f40 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990a8d0;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000003f5f = 0x0;
    *(uint8_t*)0x600000003f5e = 0x0;
    *(uint8_t*)0x600000003f5d = 0x0;
    *(uint8_t*)0x600000003f5c = 0x0;
    *(uint8_t*)0x600000003f5b = 0x0;
    *(uint8_t*)0x600000003f5a = 0x0;
    *(uint8_t*)0x600000003f59 = 0x0;
    *(uint8_t*)0x600000003f58 = 0x0;
    *(uint8_t*)0x600000003f57 = 0x0;
    *(uint8_t*)0x600000003f56 = 0x0;
    *(uint8_t*)0x600000003f55 = 0x0;
    *(uint8_t*)0x600000003f54 = 0x0;
    *(uint8_t*)0x600000003f53 = 0x0;
    *(uint8_t*)0x600000003f52 = 0x0;
    *(uint8_t*)0x600000003f51 = 0x0;
    *(uint128_t*)0x600000003f50 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000003f6f = 0x0;
    *(uint8_t*)0x600000003f6e = 0x0;
    *(uint8_t*)0x600000003f6d = 0x0;
    *(uint8_t*)0x600000003f6c = 0x0;
    *(uint8_t*)0x600000003f6b = 0x0;
    *(uint8_t*)0x600000003f6a = 0x0;
    *(uint8_t*)0x600000003f69 = 0x0;
    *(uint8_t*)0x600000003f68 = 0x0;
    *(uint8_t*)0x600000003f67 = 0x0;
    *(uint8_t*)0x600000003f66 = 0x0;
    *(uint8_t*)0x600000003f65 = 0x0;
    *(uint8_t*)0x600000003f64 = 0x0;
    *(uint8_t*)0x600000003f63 = 0x0;
    *(uint8_t*)0x600000003f62 = 0x0;
    *(uint8_t*)0x600000003f61 = 0x0;
    *(uint128_t*)0x600000003f60 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000003f7f = 0x0;
    *(uint8_t*)0x600000003f7e = 0x0;
    *(uint8_t*)0x600000003f7d = 0x0;
    *(uint8_t*)0x600000003f7c = 0x0;
    *(uint8_t*)0x600000003f7b = 0x0;
    *(uint8_t*)0x600000003f7a = 0x0;
    *(uint8_t*)0x600000003f79 = 0x0;
    *(uint8_t*)0x600000003f78 = 0x0;
    *(uint8_t*)0x600000003f77 = 0x0;
    *(uint8_t*)0x600000003f76 = 0x0;
    *(uint8_t*)0x600000003f75 = 0x0;
    *(uint8_t*)0x600000003f74 = 0x0;
    *(uint8_t*)0x600000003f73 = 0x0;
    *(uint8_t*)0x600000003f72 = 0x0;
    *(uint8_t*)0x600000003f71 = 0x0;
    *(uint128_t*)0x600000003f70 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000003f8f = 0x0;
    *(uint8_t*)0x600000003f8e = 0x0;
    *(uint8_t*)0x600000003f8d = 0x0;
    *(uint8_t*)0x600000003f8c = 0x0;
    *(uint8_t*)0x600000003f8b = 0x0;
    *(uint8_t*)0x600000003f8a = 0x0;
    *(uint8_t*)0x600000003f89 = 0x0;
    *(uint8_t*)0x600000003f88 = 0x0;
    *(uint8_t*)0x600000003f87 = 0x0;
    *(uint8_t*)0x600000003f86 = 0x0;
    *(uint8_t*)0x600000003f85 = 0x0;
    *(uint8_t*)0x600000003f84 = 0x0;
    *(uint8_t*)0x600000003f83 = 0x0;
    *(uint8_t*)0x600000003f82 = 0x0;
    *(uint8_t*)0x600000003f81 = 0x0;
    *(uint128_t*)0x600000003f80 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000003f9f = 0x0;
    *(uint8_t*)0x600000003f9e = 0x0;
    *(uint8_t*)0x600000003f9d = 0x0;
    *(uint8_t*)0x600000003f9c = 0x0;
    *(uint8_t*)0x600000003f9b = 0x0;
    *(uint8_t*)0x600000003f9a = 0x0;
    *(uint8_t*)0x600000003f99 = 0x0;
    *(uint8_t*)0x600000003f98 = 0x0;
    *(uint8_t*)0x600000003f97 = 0x0;
    *(uint8_t*)0x600000003f96 = 0x0;
    *(uint8_t*)0x600000003f95 = 0x0;
    *(uint8_t*)0x600000003f94 = 0x0;
    *(uint8_t*)0x600000003f93 = 0x0;
    *(uint8_t*)0x600000003f92 = 0x0;
    *(uint8_t*)0x600000003f91 = 0x0;
    *(uint128_t*)0x600000003f90 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000003faf = 0x0;
    *(uint8_t*)0x600000003fae = 0x0;
    *(uint8_t*)0x600000003fad = 0x0;
    *(uint8_t*)0x600000003fac = 0x0;
    *(uint8_t*)0x600000003fab = 0x0;
    *(uint8_t*)0x600000003faa = 0x0;
    *(uint8_t*)0x600000003fa9 = 0x0;
    *(uint8_t*)0x600000003fa8 = 0x0;
    *(uint8_t*)0x600000003fa7 = 0x0;
    *(uint8_t*)0x600000003fa6 = 0x0;
    *(uint8_t*)0x600000003fa5 = 0x0;
    *(uint8_t*)0x600000003fa4 = 0x0;
    *(uint8_t*)0x600000003fa3 = 0x0;
    *(uint8_t*)0x600000003fa2 = 0x0;
    *(uint8_t*)0x600000003fa1 = 0x0;
    *(uint128_t*)0x600000003fa0 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000003fbf = 0x0;
    *(uint8_t*)0x600000003fbe = 0x0;
    *(uint8_t*)0x600000003fbd = 0x0;
    *(uint8_t*)0x600000003fbc = 0x0;
    *(uint8_t*)0x600000003fbb = 0x0;
    *(uint8_t*)0x600000003fba = 0x0;
    *(uint8_t*)0x600000003fb9 = 0x0;
    *(uint8_t*)0x600000003fb8 = 0x0;
    *(uint8_t*)0x600000003fb7 = 0x0;
    *(uint8_t*)0x600000003fb6 = 0x0;
    *(uint8_t*)0x600000003fb5 = 0x0;
    *(uint8_t*)0x600000003fb4 = 0x0;
    *(uint8_t*)0x600000003fb3 = 0x0;
    *(uint8_t*)0x600000003fb2 = 0x0;
    *(uint8_t*)0x600000003fb1 = 0x0;
    *(uint128_t*)0x600000003fb0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000003fcf = 0x0;
    *(uint8_t*)0x600000003fce = 0x0;
    *(uint8_t*)0x600000003fcd = 0x0;
    *(uint8_t*)0x600000003fcc = 0x0;
    *(uint8_t*)0x600000003fcb = 0x0;
    *(uint8_t*)0x600000003fca = 0x0;
    *(uint8_t*)0x600000003fc9 = 0x0;
    *(uint8_t*)0x600000003fc8 = 0x0;
    *(uint8_t*)0x600000003fc7 = 0x0;
    *(uint8_t*)0x600000003fc6 = 0x0;
    *(uint8_t*)0x600000003fc5 = 0x0;
    *(uint8_t*)0x600000003fc4 = 0x0;
    *(uint8_t*)0x600000003fc3 = 0x0;
    *(uint8_t*)0x600000003fc2 = 0x0;
    *(uint8_t*)0x600000003fc1 = 0x0;
    *(uint128_t*)0x600000003fc0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990a850;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x600000003fdf = 0x0;
    *(uint8_t*)0x600000003fde = 0x0;
    *(uint8_t*)0x600000003fdd = 0x0;
    *(uint8_t*)0x600000003fdc = 0x0;
    *(uint8_t*)0x600000003fdb = 0x0;
    *(uint8_t*)0x600000003fda = 0x0;
    *(uint8_t*)0x600000003fd9 = 0x0;
    *(uint8_t*)0x600000003fd8 = 0x0;
    *(uint8_t*)0x600000003fd7 = 0x0;
    *(uint8_t*)0x600000003fd6 = 0x0;
    *(uint8_t*)0x600000003fd5 = 0x0;
    *(uint8_t*)0x600000003fd4 = 0x0;
    *(uint8_t*)0x600000003fd3 = 0x0;
    *(uint8_t*)0x600000003fd2 = 0x0;
    *(uint8_t*)0x600000003fd1 = 0x0;
    *(uint128_t*)0x600000003fd0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x600000003fef = 0x0;
    *(uint8_t*)0x600000003fee = 0x0;
    *(uint8_t*)0x600000003fed = 0x0;
    *(uint8_t*)0x600000003fec = 0x0;
    *(uint8_t*)0x600000003feb = 0x0;
    *(uint8_t*)0x600000003fea = 0x0;
    *(uint8_t*)0x600000003fe9 = 0x0;
    *(uint8_t*)0x600000003fe8 = 0x0;
    *(uint8_t*)0x600000003fe7 = 0x0;
    *(uint8_t*)0x600000003fe6 = 0x0;
    *(uint8_t*)0x600000003fe5 = 0x0;
    *(uint8_t*)0x600000003fe4 = 0x0;
    *(uint8_t*)0x600000003fe3 = 0x0;
    *(uint8_t*)0x600000003fe2 = 0x0;
    *(uint8_t*)0x600000003fe1 = 0x0;
    *(uint128_t*)0x600000003fe0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x600000003fff = 0x0;
    *(uint8_t*)0x600000003ffe = 0x0;
    *(uint8_t*)0x600000003ffd = 0x0;
    *(uint8_t*)0x600000003ffc = 0x0;
    *(uint8_t*)0x600000003ffb = 0x0;
    *(uint8_t*)0x600000003ffa = 0x0;
    *(uint8_t*)0x600000003ff9 = 0x0;
    *(uint8_t*)0x600000003ff8 = 0x0;
    *(uint8_t*)0x600000003ff7 = 0x0;
    *(uint8_t*)0x600000003ff6 = 0x0;
    *(uint8_t*)0x600000003ff5 = 0x0;
    *(uint8_t*)0x600000003ff4 = 0x0;
    *(uint8_t*)0x600000003ff3 = 0x0;
    *(uint8_t*)0x600000003ff2 = 0x0;
    *(uint8_t*)0x600000003ff1 = 0x0;
    *(uint128_t*)0x600000003ff0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000400f = 0x0;
    *(uint8_t*)0x60000000400e = 0x0;
    *(uint8_t*)0x60000000400d = 0x0;
    *(uint8_t*)0x60000000400c = 0x0;
    *(uint8_t*)0x60000000400b = 0x0;
    *(uint8_t*)0x60000000400a = 0x0;
    *(uint8_t*)0x600000004009 = 0x0;
    *(uint8_t*)0x600000004008 = 0x0;
    *(uint8_t*)0x600000004007 = 0x0;
    *(uint8_t*)0x600000004006 = 0x0;
    *(uint8_t*)0x600000004005 = 0x0;
    *(uint8_t*)0x600000004004 = 0x0;
    *(uint8_t*)0x600000004003 = 0x0;
    *(uint8_t*)0x600000004002 = 0x0;
    *(uint8_t*)0x600000004001 = 0x0;
    *(uint128_t*)0x600000004000 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000401f = 0x0;
    *(uint8_t*)0x60000000401e = 0x0;
    *(uint8_t*)0x60000000401d = 0x0;
    *(uint8_t*)0x60000000401c = 0x0;
    *(uint8_t*)0x60000000401b = 0x0;
    *(uint8_t*)0x60000000401a = 0x0;
    *(uint8_t*)0x600000004019 = 0x0;
    *(uint8_t*)0x600000004018 = 0x0;
    *(uint8_t*)0x600000004017 = 0x0;
    *(uint8_t*)0x600000004016 = 0x0;
    *(uint8_t*)0x600000004015 = 0x0;
    *(uint8_t*)0x600000004014 = 0x0;
    *(uint8_t*)0x600000004013 = 0x0;
    *(uint8_t*)0x600000004012 = 0x0;
    *(uint8_t*)0x600000004011 = 0x0;
    *(uint128_t*)0x600000004010 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000402f = 0x0;
    *(uint8_t*)0x60000000402e = 0x0;
    *(uint8_t*)0x60000000402d = 0x0;
    *(uint8_t*)0x60000000402c = 0x0;
    *(uint8_t*)0x60000000402b = 0x0;
    *(uint8_t*)0x60000000402a = 0x0;
    *(uint8_t*)0x600000004029 = 0x0;
    *(uint8_t*)0x600000004028 = 0x0;
    *(uint8_t*)0x600000004027 = 0x0;
    *(uint8_t*)0x600000004026 = 0x0;
    *(uint8_t*)0x600000004025 = 0x0;
    *(uint8_t*)0x600000004024 = 0x0;
    *(uint8_t*)0x600000004023 = 0x0;
    *(uint8_t*)0x600000004022 = 0x0;
    *(uint8_t*)0x600000004021 = 0x0;
    *(uint128_t*)0x600000004020 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000403f = 0x0;
    *(uint8_t*)0x60000000403e = 0x0;
    *(uint8_t*)0x60000000403d = 0x0;
    *(uint8_t*)0x60000000403c = 0x0;
    *(uint8_t*)0x60000000403b = 0x0;
    *(uint8_t*)0x60000000403a = 0x0;
    *(uint8_t*)0x600000004039 = 0x0;
    *(uint8_t*)0x600000004038 = 0x0;
    *(uint8_t*)0x600000004037 = 0x0;
    *(uint8_t*)0x600000004036 = 0x0;
    *(uint8_t*)0x600000004035 = 0x0;
    *(uint8_t*)0x600000004034 = 0x0;
    *(uint8_t*)0x600000004033 = 0x0;
    *(uint8_t*)0x600000004032 = 0x0;
    *(uint8_t*)0x600000004031 = 0x0;
    *(uint128_t*)0x600000004030 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x60000000404f = 0x0;
    *(uint8_t*)0x60000000404e = 0x0;
    *(uint8_t*)0x60000000404d = 0x0;
    *(uint8_t*)0x60000000404c = 0x0;
    *(uint8_t*)0x60000000404b = 0x0;
    *(uint8_t*)0x60000000404a = 0x0;
    *(uint8_t*)0x600000004049 = 0x0;
    *(uint8_t*)0x600000004048 = 0x0;
    *(uint8_t*)0x600000004047 = 0x0;
    *(uint8_t*)0x600000004046 = 0x0;
    *(uint8_t*)0x600000004045 = 0x0;
    *(uint8_t*)0x600000004044 = 0x0;
    *(uint8_t*)0x600000004043 = 0x0;
    *(uint8_t*)0x600000004042 = 0x0;
    *(uint8_t*)0x600000004041 = 0x0;
    *(uint128_t*)0x600000004040 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990a7d0;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x60000000405f = 0x0;
    *(uint8_t*)0x60000000405e = 0x0;
    *(uint8_t*)0x60000000405d = 0x0;
    *(uint8_t*)0x60000000405c = 0x0;
    *(uint8_t*)0x60000000405b = 0x0;
    *(uint8_t*)0x60000000405a = 0x0;
    *(uint8_t*)0x600000004059 = 0x0;
    *(uint8_t*)0x600000004058 = 0x0;
    *(uint8_t*)0x600000004057 = 0x0;
    *(uint8_t*)0x600000004056 = 0x0;
    *(uint8_t*)0x600000004055 = 0x0;
    *(uint8_t*)0x600000004054 = 0x0;
    *(uint8_t*)0x600000004053 = 0x0;
    *(uint8_t*)0x600000004052 = 0x0;
    *(uint8_t*)0x600000004051 = 0x0;
    *(uint128_t*)0x600000004050 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x60000000406f = 0x0;
    *(uint8_t*)0x60000000406e = 0x0;
    *(uint8_t*)0x60000000406d = 0x0;
    *(uint8_t*)0x60000000406c = 0x0;
    *(uint8_t*)0x60000000406b = 0x0;
    *(uint8_t*)0x60000000406a = 0x0;
    *(uint8_t*)0x600000004069 = 0x0;
    *(uint8_t*)0x600000004068 = 0x0;
    *(uint8_t*)0x600000004067 = 0x0;
    *(uint8_t*)0x600000004066 = 0x0;
    *(uint8_t*)0x600000004065 = 0x0;
    *(uint8_t*)0x600000004064 = 0x0;
    *(uint8_t*)0x600000004063 = 0x0;
    *(uint8_t*)0x600000004062 = 0x0;
    *(uint8_t*)0x600000004061 = 0x0;
    *(uint128_t*)0x600000004060 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x60000000407f = 0x0;
    *(uint8_t*)0x60000000407e = 0x0;
    *(uint8_t*)0x60000000407d = 0x0;
    *(uint8_t*)0x60000000407c = 0x0;
    *(uint8_t*)0x60000000407b = 0x0;
    *(uint8_t*)0x60000000407a = 0x0;
    *(uint8_t*)0x600000004079 = 0x0;
    *(uint8_t*)0x600000004078 = 0x0;
    *(uint8_t*)0x600000004077 = 0x0;
    *(uint8_t*)0x600000004076 = 0x0;
    *(uint8_t*)0x600000004075 = 0x0;
    *(uint8_t*)0x600000004074 = 0x0;
    *(uint8_t*)0x600000004073 = 0x0;
    *(uint8_t*)0x600000004072 = 0x0;
    *(uint8_t*)0x600000004071 = 0x0;
    *(uint128_t*)0x600000004070 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000408f = 0x0;
    *(uint8_t*)0x60000000408e = 0x0;
    *(uint8_t*)0x60000000408d = 0x0;
    *(uint8_t*)0x60000000408c = 0x0;
    *(uint8_t*)0x60000000408b = 0x0;
    *(uint8_t*)0x60000000408a = 0x0;
    *(uint8_t*)0x600000004089 = 0x0;
    *(uint8_t*)0x600000004088 = 0x0;
    *(uint8_t*)0x600000004087 = 0x0;
    *(uint8_t*)0x600000004086 = 0x0;
    *(uint8_t*)0x600000004085 = 0x0;
    *(uint8_t*)0x600000004084 = 0x0;
    *(uint8_t*)0x600000004083 = 0x0;
    *(uint8_t*)0x600000004082 = 0x0;
    *(uint8_t*)0x600000004081 = 0x0;
    *(uint128_t*)0x600000004080 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000409f = 0x0;
    *(uint8_t*)0x60000000409e = 0x0;
    *(uint8_t*)0x60000000409d = 0x0;
    *(uint8_t*)0x60000000409c = 0x0;
    *(uint8_t*)0x60000000409b = 0x0;
    *(uint8_t*)0x60000000409a = 0x0;
    *(uint8_t*)0x600000004099 = 0x0;
    *(uint8_t*)0x600000004098 = 0x0;
    *(uint8_t*)0x600000004097 = 0x0;
    *(uint8_t*)0x600000004096 = 0x0;
    *(uint8_t*)0x600000004095 = 0x0;
    *(uint8_t*)0x600000004094 = 0x0;
    *(uint8_t*)0x600000004093 = 0x0;
    *(uint8_t*)0x600000004092 = 0x0;
    *(uint8_t*)0x600000004091 = 0x0;
    *(uint128_t*)0x600000004090 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x6000000040af = 0x0;
    *(uint8_t*)0x6000000040ae = 0x0;
    *(uint8_t*)0x6000000040ad = 0x0;
    *(uint8_t*)0x6000000040ac = 0x0;
    *(uint8_t*)0x6000000040ab = 0x0;
    *(uint8_t*)0x6000000040aa = 0x0;
    *(uint8_t*)0x6000000040a9 = 0x0;
    *(uint8_t*)0x6000000040a8 = 0x0;
    *(uint8_t*)0x6000000040a7 = 0x0;
    *(uint8_t*)0x6000000040a6 = 0x0;
    *(uint8_t*)0x6000000040a5 = 0x0;
    *(uint8_t*)0x6000000040a4 = 0x0;
    *(uint8_t*)0x6000000040a3 = 0x0;
    *(uint8_t*)0x6000000040a2 = 0x0;
    *(uint8_t*)0x6000000040a1 = 0x0;
    *(uint128_t*)0x6000000040a0 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x6000000040bf = 0x0;
    *(uint8_t*)0x6000000040be = 0x0;
    *(uint8_t*)0x6000000040bd = 0x0;
    *(uint8_t*)0x6000000040bc = 0x0;
    *(uint8_t*)0x6000000040bb = 0x0;
    *(uint8_t*)0x6000000040ba = 0x0;
    *(uint8_t*)0x6000000040b9 = 0x0;
    *(uint8_t*)0x6000000040b8 = 0x0;
    *(uint8_t*)0x6000000040b7 = 0x0;
    *(uint8_t*)0x6000000040b6 = 0x0;
    *(uint8_t*)0x6000000040b5 = 0x0;
    *(uint8_t*)0x6000000040b4 = 0x0;
    *(uint8_t*)0x6000000040b3 = 0x0;
    *(uint8_t*)0x6000000040b2 = 0x0;
    *(uint8_t*)0x6000000040b1 = 0x0;
    *(uint128_t*)0x6000000040b0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x6000000040cf = 0x0;
    *(uint8_t*)0x6000000040ce = 0x0;
    *(uint8_t*)0x6000000040cd = 0x0;
    *(uint8_t*)0x6000000040cc = 0x0;
    *(uint8_t*)0x6000000040cb = 0x0;
    *(uint8_t*)0x6000000040ca = 0x0;
    *(uint8_t*)0x6000000040c9 = 0x0;
    *(uint8_t*)0x6000000040c8 = 0x0;
    *(uint8_t*)0x6000000040c7 = 0x0;
    *(uint8_t*)0x6000000040c6 = 0x0;
    *(uint8_t*)0x6000000040c5 = 0x0;
    *(uint8_t*)0x6000000040c4 = 0x0;
    *(uint8_t*)0x6000000040c3 = 0x0;
    *(uint8_t*)0x6000000040c2 = 0x0;
    *(uint8_t*)0x6000000040c1 = 0x0;
    *(uint128_t*)0x6000000040c0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990a750;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x6000000040df = 0x0;
    *(uint8_t*)0x6000000040de = 0x0;
    *(uint8_t*)0x6000000040dd = 0x0;
    *(uint8_t*)0x6000000040dc = 0x0;
    *(uint8_t*)0x6000000040db = 0x0;
    *(uint8_t*)0x6000000040da = 0x0;
    *(uint8_t*)0x6000000040d9 = 0x0;
    *(uint8_t*)0x6000000040d8 = 0x0;
    *(uint8_t*)0x6000000040d7 = 0x0;
    *(uint8_t*)0x6000000040d6 = 0x0;
    *(uint8_t*)0x6000000040d5 = 0x0;
    *(uint8_t*)0x6000000040d4 = 0x0;
    *(uint8_t*)0x6000000040d3 = 0x0;
    *(uint8_t*)0x6000000040d2 = 0x0;
    *(uint8_t*)0x6000000040d1 = 0x0;
    *(uint128_t*)0x6000000040d0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x6000000040ef = 0x0;
    *(uint8_t*)0x6000000040ee = 0x0;
    *(uint8_t*)0x6000000040ed = 0x0;
    *(uint8_t*)0x6000000040ec = 0x0;
    *(uint8_t*)0x6000000040eb = 0x0;
    *(uint8_t*)0x6000000040ea = 0x0;
    *(uint8_t*)0x6000000040e9 = 0x0;
    *(uint8_t*)0x6000000040e8 = 0x0;
    *(uint8_t*)0x6000000040e7 = 0x0;
    *(uint8_t*)0x6000000040e6 = 0x0;
    *(uint8_t*)0x6000000040e5 = 0x0;
    *(uint8_t*)0x6000000040e4 = 0x0;
    *(uint8_t*)0x6000000040e3 = 0x0;
    *(uint8_t*)0x6000000040e2 = 0x0;
    *(uint8_t*)0x6000000040e1 = 0x0;
    *(uint128_t*)0x6000000040e0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x6000000040ff = 0x0;
    *(uint8_t*)0x6000000040fe = 0x0;
    *(uint8_t*)0x6000000040fd = 0x0;
    *(uint8_t*)0x6000000040fc = 0x0;
    *(uint8_t*)0x6000000040fb = 0x0;
    *(uint8_t*)0x6000000040fa = 0x0;
    *(uint8_t*)0x6000000040f9 = 0x0;
    *(uint8_t*)0x6000000040f8 = 0x0;
    *(uint8_t*)0x6000000040f7 = 0x0;
    *(uint8_t*)0x6000000040f6 = 0x0;
    *(uint8_t*)0x6000000040f5 = 0x0;
    *(uint8_t*)0x6000000040f4 = 0x0;
    *(uint8_t*)0x6000000040f3 = 0x0;
    *(uint8_t*)0x6000000040f2 = 0x0;
    *(uint8_t*)0x6000000040f1 = 0x0;
    *(uint128_t*)0x6000000040f0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000410f = 0x0;
    *(uint8_t*)0x60000000410e = 0x0;
    *(uint8_t*)0x60000000410d = 0x0;
    *(uint8_t*)0x60000000410c = 0x0;
    *(uint8_t*)0x60000000410b = 0x0;
    *(uint8_t*)0x60000000410a = 0x0;
    *(uint8_t*)0x600000004109 = 0x0;
    *(uint8_t*)0x600000004108 = 0x0;
    *(uint8_t*)0x600000004107 = 0x0;
    *(uint8_t*)0x600000004106 = 0x0;
    *(uint8_t*)0x600000004105 = 0x0;
    *(uint8_t*)0x600000004104 = 0x0;
    *(uint8_t*)0x600000004103 = 0x0;
    *(uint8_t*)0x600000004102 = 0x0;
    *(uint8_t*)0x600000004101 = 0x0;
    *(uint128_t*)0x600000004100 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000411f = 0x0;
    *(uint8_t*)0x60000000411e = 0x0;
    *(uint8_t*)0x60000000411d = 0x0;
    *(uint8_t*)0x60000000411c = 0x0;
    *(uint8_t*)0x60000000411b = 0x0;
    *(uint8_t*)0x60000000411a = 0x0;
    *(uint8_t*)0x600000004119 = 0x0;
    *(uint8_t*)0x600000004118 = 0x0;
    *(uint8_t*)0x600000004117 = 0x0;
    *(uint8_t*)0x600000004116 = 0x0;
    *(uint8_t*)0x600000004115 = 0x0;
    *(uint8_t*)0x600000004114 = 0x0;
    *(uint8_t*)0x600000004113 = 0x0;
    *(uint8_t*)0x600000004112 = 0x0;
    *(uint8_t*)0x600000004111 = 0x0;
    *(uint128_t*)0x600000004110 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000412f = 0x0;
    *(uint8_t*)0x60000000412e = 0x0;
    *(uint8_t*)0x60000000412d = 0x0;
    *(uint8_t*)0x60000000412c = 0x0;
    *(uint8_t*)0x60000000412b = 0x0;
    *(uint8_t*)0x60000000412a = 0x0;
    *(uint8_t*)0x600000004129 = 0x0;
    *(uint8_t*)0x600000004128 = 0x0;
    *(uint8_t*)0x600000004127 = 0x0;
    *(uint8_t*)0x600000004126 = 0x0;
    *(uint8_t*)0x600000004125 = 0x0;
    *(uint8_t*)0x600000004124 = 0x0;
    *(uint8_t*)0x600000004123 = 0x0;
    *(uint8_t*)0x600000004122 = 0x0;
    *(uint8_t*)0x600000004121 = 0x0;
    *(uint128_t*)0x600000004120 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000413f = 0x0;
    *(uint8_t*)0x60000000413e = 0x0;
    *(uint8_t*)0x60000000413d = 0x0;
    *(uint8_t*)0x60000000413c = 0x0;
    *(uint8_t*)0x60000000413b = 0x0;
    *(uint8_t*)0x60000000413a = 0x0;
    *(uint8_t*)0x600000004139 = 0x0;
    *(uint8_t*)0x600000004138 = 0x0;
    *(uint8_t*)0x600000004137 = 0x0;
    *(uint8_t*)0x600000004136 = 0x0;
    *(uint8_t*)0x600000004135 = 0x0;
    *(uint8_t*)0x600000004134 = 0x0;
    *(uint8_t*)0x600000004133 = 0x0;
    *(uint8_t*)0x600000004132 = 0x0;
    *(uint8_t*)0x600000004131 = 0x0;
    *(uint128_t*)0x600000004130 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x60000000414f = 0x0;
    *(uint8_t*)0x60000000414e = 0x0;
    *(uint8_t*)0x60000000414d = 0x0;
    *(uint8_t*)0x60000000414c = 0x0;
    *(uint8_t*)0x60000000414b = 0x0;
    *(uint8_t*)0x60000000414a = 0x0;
    *(uint8_t*)0x600000004149 = 0x0;
    *(uint8_t*)0x600000004148 = 0x0;
    *(uint8_t*)0x600000004147 = 0x0;
    *(uint8_t*)0x600000004146 = 0x0;
    *(uint8_t*)0x600000004145 = 0x0;
    *(uint8_t*)0x600000004144 = 0x0;
    *(uint8_t*)0x600000004143 = 0x0;
    *(uint8_t*)0x600000004142 = 0x0;
    *(uint8_t*)0x600000004141 = 0x0;
    *(uint128_t*)0x600000004140 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990a6d0;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x60000000415f = 0x0;
    *(uint8_t*)0x60000000415e = 0x0;
    *(uint8_t*)0x60000000415d = 0x0;
    *(uint8_t*)0x60000000415c = 0x0;
    *(uint8_t*)0x60000000415b = 0x0;
    *(uint8_t*)0x60000000415a = 0x0;
    *(uint8_t*)0x600000004159 = 0x0;
    *(uint8_t*)0x600000004158 = 0x0;
    *(uint8_t*)0x600000004157 = 0x0;
    *(uint8_t*)0x600000004156 = 0x0;
    *(uint8_t*)0x600000004155 = 0x0;
    *(uint8_t*)0x600000004154 = 0x0;
    *(uint8_t*)0x600000004153 = 0x0;
    *(uint8_t*)0x600000004152 = 0x0;
    *(uint8_t*)0x600000004151 = 0x0;
    *(uint128_t*)0x600000004150 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x60000000416f = 0x0;
    *(uint8_t*)0x60000000416e = 0x0;
    *(uint8_t*)0x60000000416d = 0x0;
    *(uint8_t*)0x60000000416c = 0x0;
    *(uint8_t*)0x60000000416b = 0x0;
    *(uint8_t*)0x60000000416a = 0x0;
    *(uint8_t*)0x600000004169 = 0x0;
    *(uint8_t*)0x600000004168 = 0x0;
    *(uint8_t*)0x600000004167 = 0x0;
    *(uint8_t*)0x600000004166 = 0x0;
    *(uint8_t*)0x600000004165 = 0x0;
    *(uint8_t*)0x600000004164 = 0x0;
    *(uint8_t*)0x600000004163 = 0x0;
    *(uint8_t*)0x600000004162 = 0x0;
    *(uint8_t*)0x600000004161 = 0x0;
    *(uint128_t*)0x600000004160 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x60000000417f = 0x0;
    *(uint8_t*)0x60000000417e = 0x0;
    *(uint8_t*)0x60000000417d = 0x0;
    *(uint8_t*)0x60000000417c = 0x0;
    *(uint8_t*)0x60000000417b = 0x0;
    *(uint8_t*)0x60000000417a = 0x0;
    *(uint8_t*)0x600000004179 = 0x0;
    *(uint8_t*)0x600000004178 = 0x0;
    *(uint8_t*)0x600000004177 = 0x0;
    *(uint8_t*)0x600000004176 = 0x0;
    *(uint8_t*)0x600000004175 = 0x0;
    *(uint8_t*)0x600000004174 = 0x0;
    *(uint8_t*)0x600000004173 = 0x0;
    *(uint8_t*)0x600000004172 = 0x0;
    *(uint8_t*)0x600000004171 = 0x0;
    *(uint128_t*)0x600000004170 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000418f = 0x0;
    *(uint8_t*)0x60000000418e = 0x0;
    *(uint8_t*)0x60000000418d = 0x0;
    *(uint8_t*)0x60000000418c = 0x0;
    *(uint8_t*)0x60000000418b = 0x0;
    *(uint8_t*)0x60000000418a = 0x0;
    *(uint8_t*)0x600000004189 = 0x0;
    *(uint8_t*)0x600000004188 = 0x0;
    *(uint8_t*)0x600000004187 = 0x0;
    *(uint8_t*)0x600000004186 = 0x0;
    *(uint8_t*)0x600000004185 = 0x0;
    *(uint8_t*)0x600000004184 = 0x0;
    *(uint8_t*)0x600000004183 = 0x0;
    *(uint8_t*)0x600000004182 = 0x0;
    *(uint8_t*)0x600000004181 = 0x0;
    *(uint128_t*)0x600000004180 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000419f = 0x0;
    *(uint8_t*)0x60000000419e = 0x0;
    *(uint8_t*)0x60000000419d = 0x0;
    *(uint8_t*)0x60000000419c = 0x0;
    *(uint8_t*)0x60000000419b = 0x0;
    *(uint8_t*)0x60000000419a = 0x0;
    *(uint8_t*)0x600000004199 = 0x0;
    *(uint8_t*)0x600000004198 = 0x0;
    *(uint8_t*)0x600000004197 = 0x0;
    *(uint8_t*)0x600000004196 = 0x0;
    *(uint8_t*)0x600000004195 = 0x0;
    *(uint8_t*)0x600000004194 = 0x0;
    *(uint8_t*)0x600000004193 = 0x0;
    *(uint8_t*)0x600000004192 = 0x0;
    *(uint8_t*)0x600000004191 = 0x0;
    *(uint128_t*)0x600000004190 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x6000000041af = 0x0;
    *(uint8_t*)0x6000000041ae = 0x0;
    *(uint8_t*)0x6000000041ad = 0x0;
    *(uint8_t*)0x6000000041ac = 0x0;
    *(uint8_t*)0x6000000041ab = 0x0;
    *(uint8_t*)0x6000000041aa = 0x0;
    *(uint8_t*)0x6000000041a9 = 0x0;
    *(uint8_t*)0x6000000041a8 = 0x0;
    *(uint8_t*)0x6000000041a7 = 0x0;
    *(uint8_t*)0x6000000041a6 = 0x0;
    *(uint8_t*)0x6000000041a5 = 0x0;
    *(uint8_t*)0x6000000041a4 = 0x0;
    *(uint8_t*)0x6000000041a3 = 0x0;
    *(uint8_t*)0x6000000041a2 = 0x0;
    *(uint8_t*)0x6000000041a1 = 0x0;
    *(uint128_t*)0x6000000041a0 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x6000000041bf = 0x0;
    *(uint8_t*)0x6000000041be = 0x0;
    *(uint8_t*)0x6000000041bd = 0x0;
    *(uint8_t*)0x6000000041bc = 0x0;
    *(uint8_t*)0x6000000041bb = 0x0;
    *(uint8_t*)0x6000000041ba = 0x0;
    *(uint8_t*)0x6000000041b9 = 0x0;
    *(uint8_t*)0x6000000041b8 = 0x0;
    *(uint8_t*)0x6000000041b7 = 0x0;
    *(uint8_t*)0x6000000041b6 = 0x0;
    *(uint8_t*)0x6000000041b5 = 0x0;
    *(uint8_t*)0x6000000041b4 = 0x0;
    *(uint8_t*)0x6000000041b3 = 0x0;
    *(uint8_t*)0x6000000041b2 = 0x0;
    *(uint8_t*)0x6000000041b1 = 0x0;
    *(uint128_t*)0x6000000041b0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x6000000041cf = 0x0;
    *(uint8_t*)0x6000000041ce = 0x0;
    *(uint8_t*)0x6000000041cd = 0x0;
    *(uint8_t*)0x6000000041cc = 0x0;
    *(uint8_t*)0x6000000041cb = 0x0;
    *(uint8_t*)0x6000000041ca = 0x0;
    *(uint8_t*)0x6000000041c9 = 0x0;
    *(uint8_t*)0x6000000041c8 = 0x0;
    *(uint8_t*)0x6000000041c7 = 0x0;
    *(uint8_t*)0x6000000041c6 = 0x0;
    *(uint8_t*)0x6000000041c5 = 0x0;
    *(uint8_t*)0x6000000041c4 = 0x0;
    *(uint8_t*)0x6000000041c3 = 0x0;
    *(uint8_t*)0x6000000041c2 = 0x0;
    *(uint8_t*)0x6000000041c1 = 0x0;
    *(uint128_t*)0x6000000041c0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990a650;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x6000000041df = 0x0;
    *(uint8_t*)0x6000000041de = 0x0;
    *(uint8_t*)0x6000000041dd = 0x0;
    *(uint8_t*)0x6000000041dc = 0x0;
    *(uint8_t*)0x6000000041db = 0x0;
    *(uint8_t*)0x6000000041da = 0x0;
    *(uint8_t*)0x6000000041d9 = 0x0;
    *(uint8_t*)0x6000000041d8 = 0x0;
    *(uint8_t*)0x6000000041d7 = 0x0;
    *(uint8_t*)0x6000000041d6 = 0x0;
    *(uint8_t*)0x6000000041d5 = 0x0;
    *(uint8_t*)0x6000000041d4 = 0x0;
    *(uint8_t*)0x6000000041d3 = 0x0;
    *(uint8_t*)0x6000000041d2 = 0x0;
    *(uint8_t*)0x6000000041d1 = 0x0;
    *(uint128_t*)0x6000000041d0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x6000000041ef = 0x0;
    *(uint8_t*)0x6000000041ee = 0x0;
    *(uint8_t*)0x6000000041ed = 0x0;
    *(uint8_t*)0x6000000041ec = 0x0;
    *(uint8_t*)0x6000000041eb = 0x0;
    *(uint8_t*)0x6000000041ea = 0x0;
    *(uint8_t*)0x6000000041e9 = 0x0;
    *(uint8_t*)0x6000000041e8 = 0x0;
    *(uint8_t*)0x6000000041e7 = 0x0;
    *(uint8_t*)0x6000000041e6 = 0x0;
    *(uint8_t*)0x6000000041e5 = 0x0;
    *(uint8_t*)0x6000000041e4 = 0x0;
    *(uint8_t*)0x6000000041e3 = 0x0;
    *(uint8_t*)0x6000000041e2 = 0x0;
    *(uint8_t*)0x6000000041e1 = 0x0;
    *(uint128_t*)0x6000000041e0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x6000000041ff = 0x0;
    *(uint8_t*)0x6000000041fe = 0x0;
    *(uint8_t*)0x6000000041fd = 0x0;
    *(uint8_t*)0x6000000041fc = 0x0;
    *(uint8_t*)0x6000000041fb = 0x0;
    *(uint8_t*)0x6000000041fa = 0x0;
    *(uint8_t*)0x6000000041f9 = 0x0;
    *(uint8_t*)0x6000000041f8 = 0x0;
    *(uint8_t*)0x6000000041f7 = 0x0;
    *(uint8_t*)0x6000000041f6 = 0x0;
    *(uint8_t*)0x6000000041f5 = 0x0;
    *(uint8_t*)0x6000000041f4 = 0x0;
    *(uint8_t*)0x6000000041f3 = 0x0;
    *(uint8_t*)0x6000000041f2 = 0x0;
    *(uint8_t*)0x6000000041f1 = 0x0;
    *(uint128_t*)0x6000000041f0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000420f = 0x0;
    *(uint8_t*)0x60000000420e = 0x0;
    *(uint8_t*)0x60000000420d = 0x0;
    *(uint8_t*)0x60000000420c = 0x0;
    *(uint8_t*)0x60000000420b = 0x0;
    *(uint8_t*)0x60000000420a = 0x0;
    *(uint8_t*)0x600000004209 = 0x0;
    *(uint8_t*)0x600000004208 = 0x0;
    *(uint8_t*)0x600000004207 = 0x0;
    *(uint8_t*)0x600000004206 = 0x0;
    *(uint8_t*)0x600000004205 = 0x0;
    *(uint8_t*)0x600000004204 = 0x0;
    *(uint8_t*)0x600000004203 = 0x0;
    *(uint8_t*)0x600000004202 = 0x0;
    *(uint8_t*)0x600000004201 = 0x0;
    *(uint128_t*)0x600000004200 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000421f = 0x0;
    *(uint8_t*)0x60000000421e = 0x0;
    *(uint8_t*)0x60000000421d = 0x0;
    *(uint8_t*)0x60000000421c = 0x0;
    *(uint8_t*)0x60000000421b = 0x0;
    *(uint8_t*)0x60000000421a = 0x0;
    *(uint8_t*)0x600000004219 = 0x0;
    *(uint8_t*)0x600000004218 = 0x0;
    *(uint8_t*)0x600000004217 = 0x0;
    *(uint8_t*)0x600000004216 = 0x0;
    *(uint8_t*)0x600000004215 = 0x0;
    *(uint8_t*)0x600000004214 = 0x0;
    *(uint8_t*)0x600000004213 = 0x0;
    *(uint8_t*)0x600000004212 = 0x0;
    *(uint8_t*)0x600000004211 = 0x0;
    *(uint128_t*)0x600000004210 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000422f = 0x0;
    *(uint8_t*)0x60000000422e = 0x0;
    *(uint8_t*)0x60000000422d = 0x0;
    *(uint8_t*)0x60000000422c = 0x0;
    *(uint8_t*)0x60000000422b = 0x0;
    *(uint8_t*)0x60000000422a = 0x0;
    *(uint8_t*)0x600000004229 = 0x0;
    *(uint8_t*)0x600000004228 = 0x0;
    *(uint8_t*)0x600000004227 = 0x0;
    *(uint8_t*)0x600000004226 = 0x0;
    *(uint8_t*)0x600000004225 = 0x0;
    *(uint8_t*)0x600000004224 = 0x0;
    *(uint8_t*)0x600000004223 = 0x0;
    *(uint8_t*)0x600000004222 = 0x0;
    *(uint8_t*)0x600000004221 = 0x0;
    *(uint128_t*)0x600000004220 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000423f = 0x0;
    *(uint8_t*)0x60000000423e = 0x0;
    *(uint8_t*)0x60000000423d = 0x0;
    *(uint8_t*)0x60000000423c = 0x0;
    *(uint8_t*)0x60000000423b = 0x0;
    *(uint8_t*)0x60000000423a = 0x0;
    *(uint8_t*)0x600000004239 = 0x0;
    *(uint8_t*)0x600000004238 = 0x0;
    *(uint8_t*)0x600000004237 = 0x0;
    *(uint8_t*)0x600000004236 = 0x0;
    *(uint8_t*)0x600000004235 = 0x0;
    *(uint8_t*)0x600000004234 = 0x0;
    *(uint8_t*)0x600000004233 = 0x0;
    *(uint8_t*)0x600000004232 = 0x0;
    *(uint8_t*)0x600000004231 = 0x0;
    *(uint128_t*)0x600000004230 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x60000000424f = 0x0;
    *(uint8_t*)0x60000000424e = 0x0;
    *(uint8_t*)0x60000000424d = 0x0;
    *(uint8_t*)0x60000000424c = 0x0;
    *(uint8_t*)0x60000000424b = 0x0;
    *(uint8_t*)0x60000000424a = 0x0;
    *(uint8_t*)0x600000004249 = 0x0;
    *(uint8_t*)0x600000004248 = 0x0;
    *(uint8_t*)0x600000004247 = 0x0;
    *(uint8_t*)0x600000004246 = 0x0;
    *(uint8_t*)0x600000004245 = 0x0;
    *(uint8_t*)0x600000004244 = 0x0;
    *(uint8_t*)0x600000004243 = 0x0;
    *(uint8_t*)0x600000004242 = 0x0;
    *(uint8_t*)0x600000004241 = 0x0;
    *(uint128_t*)0x600000004240 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990a5d0;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x60000000425f = 0x0;
    *(uint8_t*)0x60000000425e = 0x0;
    *(uint8_t*)0x60000000425d = 0x0;
    *(uint8_t*)0x60000000425c = 0x0;
    *(uint8_t*)0x60000000425b = 0x0;
    *(uint8_t*)0x60000000425a = 0x0;
    *(uint8_t*)0x600000004259 = 0x0;
    *(uint8_t*)0x600000004258 = 0x0;
    *(uint8_t*)0x600000004257 = 0x0;
    *(uint8_t*)0x600000004256 = 0x0;
    *(uint8_t*)0x600000004255 = 0x0;
    *(uint8_t*)0x600000004254 = 0x0;
    *(uint8_t*)0x600000004253 = 0x0;
    *(uint8_t*)0x600000004252 = 0x0;
    *(uint8_t*)0x600000004251 = 0x0;
    *(uint128_t*)0x600000004250 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x60000000426f = 0x0;
    *(uint8_t*)0x60000000426e = 0x0;
    *(uint8_t*)0x60000000426d = 0x0;
    *(uint8_t*)0x60000000426c = 0x0;
    *(uint8_t*)0x60000000426b = 0x0;
    *(uint8_t*)0x60000000426a = 0x0;
    *(uint8_t*)0x600000004269 = 0x0;
    *(uint8_t*)0x600000004268 = 0x0;
    *(uint8_t*)0x600000004267 = 0x0;
    *(uint8_t*)0x600000004266 = 0x0;
    *(uint8_t*)0x600000004265 = 0x0;
    *(uint8_t*)0x600000004264 = 0x0;
    *(uint8_t*)0x600000004263 = 0x0;
    *(uint8_t*)0x600000004262 = 0x0;
    *(uint8_t*)0x600000004261 = 0x0;
    *(uint128_t*)0x600000004260 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x60000000427f = 0x0;
    *(uint8_t*)0x60000000427e = 0x0;
    *(uint8_t*)0x60000000427d = 0x0;
    *(uint8_t*)0x60000000427c = 0x0;
    *(uint8_t*)0x60000000427b = 0x0;
    *(uint8_t*)0x60000000427a = 0x0;
    *(uint8_t*)0x600000004279 = 0x0;
    *(uint8_t*)0x600000004278 = 0x0;
    *(uint8_t*)0x600000004277 = 0x0;
    *(uint8_t*)0x600000004276 = 0x0;
    *(uint8_t*)0x600000004275 = 0x0;
    *(uint8_t*)0x600000004274 = 0x0;
    *(uint8_t*)0x600000004273 = 0x0;
    *(uint8_t*)0x600000004272 = 0x0;
    *(uint8_t*)0x600000004271 = 0x0;
    *(uint128_t*)0x600000004270 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000428f = 0x0;
    *(uint8_t*)0x60000000428e = 0x0;
    *(uint8_t*)0x60000000428d = 0x0;
    *(uint8_t*)0x60000000428c = 0x0;
    *(uint8_t*)0x60000000428b = 0x0;
    *(uint8_t*)0x60000000428a = 0x0;
    *(uint8_t*)0x600000004289 = 0x0;
    *(uint8_t*)0x600000004288 = 0x0;
    *(uint8_t*)0x600000004287 = 0x0;
    *(uint8_t*)0x600000004286 = 0x0;
    *(uint8_t*)0x600000004285 = 0x0;
    *(uint8_t*)0x600000004284 = 0x0;
    *(uint8_t*)0x600000004283 = 0x0;
    *(uint8_t*)0x600000004282 = 0x0;
    *(uint8_t*)0x600000004281 = 0x0;
    *(uint128_t*)0x600000004280 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000429f = 0x0;
    *(uint8_t*)0x60000000429e = 0x0;
    *(uint8_t*)0x60000000429d = 0x0;
    *(uint8_t*)0x60000000429c = 0x0;
    *(uint8_t*)0x60000000429b = 0x0;
    *(uint8_t*)0x60000000429a = 0x0;
    *(uint8_t*)0x600000004299 = 0x0;
    *(uint8_t*)0x600000004298 = 0x0;
    *(uint8_t*)0x600000004297 = 0x0;
    *(uint8_t*)0x600000004296 = 0x0;
    *(uint8_t*)0x600000004295 = 0x0;
    *(uint8_t*)0x600000004294 = 0x0;
    *(uint8_t*)0x600000004293 = 0x0;
    *(uint8_t*)0x600000004292 = 0x0;
    *(uint8_t*)0x600000004291 = 0x0;
    *(uint128_t*)0x600000004290 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x6000000042af = 0x0;
    *(uint8_t*)0x6000000042ae = 0x0;
    *(uint8_t*)0x6000000042ad = 0x0;
    *(uint8_t*)0x6000000042ac = 0x0;
    *(uint8_t*)0x6000000042ab = 0x0;
    *(uint8_t*)0x6000000042aa = 0x0;
    *(uint8_t*)0x6000000042a9 = 0x0;
    *(uint8_t*)0x6000000042a8 = 0x0;
    *(uint8_t*)0x6000000042a7 = 0x0;
    *(uint8_t*)0x6000000042a6 = 0x0;
    *(uint8_t*)0x6000000042a5 = 0x0;
    *(uint8_t*)0x6000000042a4 = 0x0;
    *(uint8_t*)0x6000000042a3 = 0x0;
    *(uint8_t*)0x6000000042a2 = 0x0;
    *(uint8_t*)0x6000000042a1 = 0x0;
    *(uint128_t*)0x6000000042a0 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x6000000042bf = 0x0;
    *(uint8_t*)0x6000000042be = 0x0;
    *(uint8_t*)0x6000000042bd = 0x0;
    *(uint8_t*)0x6000000042bc = 0x0;
    *(uint8_t*)0x6000000042bb = 0x0;
    *(uint8_t*)0x6000000042ba = 0x0;
    *(uint8_t*)0x6000000042b9 = 0x0;
    *(uint8_t*)0x6000000042b8 = 0x0;
    *(uint8_t*)0x6000000042b7 = 0x0;
    *(uint8_t*)0x6000000042b6 = 0x0;
    *(uint8_t*)0x6000000042b5 = 0x0;
    *(uint8_t*)0x6000000042b4 = 0x0;
    *(uint8_t*)0x6000000042b3 = 0x0;
    *(uint8_t*)0x6000000042b2 = 0x0;
    *(uint8_t*)0x6000000042b1 = 0x0;
    *(uint128_t*)0x6000000042b0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x6000000042cf = 0x0;
    *(uint8_t*)0x6000000042ce = 0x0;
    *(uint8_t*)0x6000000042cd = 0x0;
    *(uint8_t*)0x6000000042cc = 0x0;
    *(uint8_t*)0x6000000042cb = 0x0;
    *(uint8_t*)0x6000000042ca = 0x0;
    *(uint8_t*)0x6000000042c9 = 0x0;
    *(uint8_t*)0x6000000042c8 = 0x0;
    *(uint8_t*)0x6000000042c7 = 0x0;
    *(uint8_t*)0x6000000042c6 = 0x0;
    *(uint8_t*)0x6000000042c5 = 0x0;
    *(uint8_t*)0x6000000042c4 = 0x0;
    *(uint8_t*)0x6000000042c3 = 0x0;
    *(uint8_t*)0x6000000042c2 = 0x0;
    *(uint8_t*)0x6000000042c1 = 0x0;
    *(uint128_t*)0x6000000042c0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990a550;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x6000000042df = 0x0;
    *(uint8_t*)0x6000000042de = 0x0;
    *(uint8_t*)0x6000000042dd = 0x0;
    *(uint8_t*)0x6000000042dc = 0x0;
    *(uint8_t*)0x6000000042db = 0x0;
    *(uint8_t*)0x6000000042da = 0x0;
    *(uint8_t*)0x6000000042d9 = 0x0;
    *(uint8_t*)0x6000000042d8 = 0x0;
    *(uint8_t*)0x6000000042d7 = 0x0;
    *(uint8_t*)0x6000000042d6 = 0x0;
    *(uint8_t*)0x6000000042d5 = 0x0;
    *(uint8_t*)0x6000000042d4 = 0x0;
    *(uint8_t*)0x6000000042d3 = 0x0;
    *(uint8_t*)0x6000000042d2 = 0x0;
    *(uint8_t*)0x6000000042d1 = 0x0;
    *(uint128_t*)0x6000000042d0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x6000000042ef = 0x0;
    *(uint8_t*)0x6000000042ee = 0x0;
    *(uint8_t*)0x6000000042ed = 0x0;
    *(uint8_t*)0x6000000042ec = 0x0;
    *(uint8_t*)0x6000000042eb = 0x0;
    *(uint8_t*)0x6000000042ea = 0x0;
    *(uint8_t*)0x6000000042e9 = 0x0;
    *(uint8_t*)0x6000000042e8 = 0x0;
    *(uint8_t*)0x6000000042e7 = 0x0;
    *(uint8_t*)0x6000000042e6 = 0x0;
    *(uint8_t*)0x6000000042e5 = 0x0;
    *(uint8_t*)0x6000000042e4 = 0x0;
    *(uint8_t*)0x6000000042e3 = 0x0;
    *(uint8_t*)0x6000000042e2 = 0x0;
    *(uint8_t*)0x6000000042e1 = 0x0;
    *(uint128_t*)0x6000000042e0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x6000000042ff = 0x0;
    *(uint8_t*)0x6000000042fe = 0x0;
    *(uint8_t*)0x6000000042fd = 0x0;
    *(uint8_t*)0x6000000042fc = 0x0;
    *(uint8_t*)0x6000000042fb = 0x0;
    *(uint8_t*)0x6000000042fa = 0x0;
    *(uint8_t*)0x6000000042f9 = 0x0;
    *(uint8_t*)0x6000000042f8 = 0x0;
    *(uint8_t*)0x6000000042f7 = 0x0;
    *(uint8_t*)0x6000000042f6 = 0x0;
    *(uint8_t*)0x6000000042f5 = 0x0;
    *(uint8_t*)0x6000000042f4 = 0x0;
    *(uint8_t*)0x6000000042f3 = 0x0;
    *(uint8_t*)0x6000000042f2 = 0x0;
    *(uint8_t*)0x6000000042f1 = 0x0;
    *(uint128_t*)0x6000000042f0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000430f = 0x0;
    *(uint8_t*)0x60000000430e = 0x0;
    *(uint8_t*)0x60000000430d = 0x0;
    *(uint8_t*)0x60000000430c = 0x0;
    *(uint8_t*)0x60000000430b = 0x0;
    *(uint8_t*)0x60000000430a = 0x0;
    *(uint8_t*)0x600000004309 = 0x0;
    *(uint8_t*)0x600000004308 = 0x0;
    *(uint8_t*)0x600000004307 = 0x0;
    *(uint8_t*)0x600000004306 = 0x0;
    *(uint8_t*)0x600000004305 = 0x0;
    *(uint8_t*)0x600000004304 = 0x0;
    *(uint8_t*)0x600000004303 = 0x0;
    *(uint8_t*)0x600000004302 = 0x0;
    *(uint8_t*)0x600000004301 = 0x0;
    *(uint128_t*)0x600000004300 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000431f = 0x0;
    *(uint8_t*)0x60000000431e = 0x0;
    *(uint8_t*)0x60000000431d = 0x0;
    *(uint8_t*)0x60000000431c = 0x0;
    *(uint8_t*)0x60000000431b = 0x0;
    *(uint8_t*)0x60000000431a = 0x0;
    *(uint8_t*)0x600000004319 = 0x0;
    *(uint8_t*)0x600000004318 = 0x0;
    *(uint8_t*)0x600000004317 = 0x0;
    *(uint8_t*)0x600000004316 = 0x0;
    *(uint8_t*)0x600000004315 = 0x0;
    *(uint8_t*)0x600000004314 = 0x0;
    *(uint8_t*)0x600000004313 = 0x0;
    *(uint8_t*)0x600000004312 = 0x0;
    *(uint8_t*)0x600000004311 = 0x0;
    *(uint128_t*)0x600000004310 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000432f = 0x0;
    *(uint8_t*)0x60000000432e = 0x0;
    *(uint8_t*)0x60000000432d = 0x0;
    *(uint8_t*)0x60000000432c = 0x0;
    *(uint8_t*)0x60000000432b = 0x0;
    *(uint8_t*)0x60000000432a = 0x0;
    *(uint8_t*)0x600000004329 = 0x0;
    *(uint8_t*)0x600000004328 = 0x0;
    *(uint8_t*)0x600000004327 = 0x0;
    *(uint8_t*)0x600000004326 = 0x0;
    *(uint8_t*)0x600000004325 = 0x0;
    *(uint8_t*)0x600000004324 = 0x0;
    *(uint8_t*)0x600000004323 = 0x0;
    *(uint8_t*)0x600000004322 = 0x0;
    *(uint8_t*)0x600000004321 = 0x0;
    *(uint128_t*)0x600000004320 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000433f = 0x0;
    *(uint8_t*)0x60000000433e = 0x0;
    *(uint8_t*)0x60000000433d = 0x0;
    *(uint8_t*)0x60000000433c = 0x0;
    *(uint8_t*)0x60000000433b = 0x0;
    *(uint8_t*)0x60000000433a = 0x0;
    *(uint8_t*)0x600000004339 = 0x0;
    *(uint8_t*)0x600000004338 = 0x0;
    *(uint8_t*)0x600000004337 = 0x0;
    *(uint8_t*)0x600000004336 = 0x0;
    *(uint8_t*)0x600000004335 = 0x0;
    *(uint8_t*)0x600000004334 = 0x0;
    *(uint8_t*)0x600000004333 = 0x0;
    *(uint8_t*)0x600000004332 = 0x0;
    *(uint8_t*)0x600000004331 = 0x0;
    *(uint128_t*)0x600000004330 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x60000000434f = 0x0;
    *(uint8_t*)0x60000000434e = 0x0;
    *(uint8_t*)0x60000000434d = 0x0;
    *(uint8_t*)0x60000000434c = 0x0;
    *(uint8_t*)0x60000000434b = 0x0;
    *(uint8_t*)0x60000000434a = 0x0;
    *(uint8_t*)0x600000004349 = 0x0;
    *(uint8_t*)0x600000004348 = 0x0;
    *(uint8_t*)0x600000004347 = 0x0;
    *(uint8_t*)0x600000004346 = 0x0;
    *(uint8_t*)0x600000004345 = 0x0;
    *(uint8_t*)0x600000004344 = 0x0;
    *(uint8_t*)0x600000004343 = 0x0;
    *(uint8_t*)0x600000004342 = 0x0;
    *(uint8_t*)0x600000004341 = 0x0;
    *(uint128_t*)0x600000004340 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990a4d0;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x60000000435f = 0x0;
    *(uint8_t*)0x60000000435e = 0x0;
    *(uint8_t*)0x60000000435d = 0x0;
    *(uint8_t*)0x60000000435c = 0x0;
    *(uint8_t*)0x60000000435b = 0x0;
    *(uint8_t*)0x60000000435a = 0x0;
    *(uint8_t*)0x600000004359 = 0x0;
    *(uint8_t*)0x600000004358 = 0x0;
    *(uint8_t*)0x600000004357 = 0x0;
    *(uint8_t*)0x600000004356 = 0x0;
    *(uint8_t*)0x600000004355 = 0x0;
    *(uint8_t*)0x600000004354 = 0x0;
    *(uint8_t*)0x600000004353 = 0x0;
    *(uint8_t*)0x600000004352 = 0x0;
    *(uint8_t*)0x600000004351 = 0x0;
    *(uint128_t*)0x600000004350 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x60000000436f = 0x0;
    *(uint8_t*)0x60000000436e = 0x0;
    *(uint8_t*)0x60000000436d = 0x0;
    *(uint8_t*)0x60000000436c = 0x0;
    *(uint8_t*)0x60000000436b = 0x0;
    *(uint8_t*)0x60000000436a = 0x0;
    *(uint8_t*)0x600000004369 = 0x0;
    *(uint8_t*)0x600000004368 = 0x0;
    *(uint8_t*)0x600000004367 = 0x0;
    *(uint8_t*)0x600000004366 = 0x0;
    *(uint8_t*)0x600000004365 = 0x0;
    *(uint8_t*)0x600000004364 = 0x0;
    *(uint8_t*)0x600000004363 = 0x0;
    *(uint8_t*)0x600000004362 = 0x0;
    *(uint8_t*)0x600000004361 = 0x0;
    *(uint128_t*)0x600000004360 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x60000000437f = 0x0;
    *(uint8_t*)0x60000000437e = 0x0;
    *(uint8_t*)0x60000000437d = 0x0;
    *(uint8_t*)0x60000000437c = 0x0;
    *(uint8_t*)0x60000000437b = 0x0;
    *(uint8_t*)0x60000000437a = 0x0;
    *(uint8_t*)0x600000004379 = 0x0;
    *(uint8_t*)0x600000004378 = 0x0;
    *(uint8_t*)0x600000004377 = 0x0;
    *(uint8_t*)0x600000004376 = 0x0;
    *(uint8_t*)0x600000004375 = 0x0;
    *(uint8_t*)0x600000004374 = 0x0;
    *(uint8_t*)0x600000004373 = 0x0;
    *(uint8_t*)0x600000004372 = 0x0;
    *(uint8_t*)0x600000004371 = 0x0;
    *(uint128_t*)0x600000004370 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000438f = 0x0;
    *(uint8_t*)0x60000000438e = 0x0;
    *(uint8_t*)0x60000000438d = 0x0;
    *(uint8_t*)0x60000000438c = 0x0;
    *(uint8_t*)0x60000000438b = 0x0;
    *(uint8_t*)0x60000000438a = 0x0;
    *(uint8_t*)0x600000004389 = 0x0;
    *(uint8_t*)0x600000004388 = 0x0;
    *(uint8_t*)0x600000004387 = 0x0;
    *(uint8_t*)0x600000004386 = 0x0;
    *(uint8_t*)0x600000004385 = 0x0;
    *(uint8_t*)0x600000004384 = 0x0;
    *(uint8_t*)0x600000004383 = 0x0;
    *(uint8_t*)0x600000004382 = 0x0;
    *(uint8_t*)0x600000004381 = 0x0;
    *(uint128_t*)0x600000004380 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000439f = 0x0;
    *(uint8_t*)0x60000000439e = 0x0;
    *(uint8_t*)0x60000000439d = 0x0;
    *(uint8_t*)0x60000000439c = 0x0;
    *(uint8_t*)0x60000000439b = 0x0;
    *(uint8_t*)0x60000000439a = 0x0;
    *(uint8_t*)0x600000004399 = 0x0;
    *(uint8_t*)0x600000004398 = 0x0;
    *(uint8_t*)0x600000004397 = 0x0;
    *(uint8_t*)0x600000004396 = 0x0;
    *(uint8_t*)0x600000004395 = 0x0;
    *(uint8_t*)0x600000004394 = 0x0;
    *(uint8_t*)0x600000004393 = 0x0;
    *(uint8_t*)0x600000004392 = 0x0;
    *(uint8_t*)0x600000004391 = 0x0;
    *(uint128_t*)0x600000004390 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x6000000043af = 0x0;
    *(uint8_t*)0x6000000043ae = 0x0;
    *(uint8_t*)0x6000000043ad = 0x0;
    *(uint8_t*)0x6000000043ac = 0x0;
    *(uint8_t*)0x6000000043ab = 0x0;
    *(uint8_t*)0x6000000043aa = 0x0;
    *(uint8_t*)0x6000000043a9 = 0x0;
    *(uint8_t*)0x6000000043a8 = 0x0;
    *(uint8_t*)0x6000000043a7 = 0x0;
    *(uint8_t*)0x6000000043a6 = 0x0;
    *(uint8_t*)0x6000000043a5 = 0x0;
    *(uint8_t*)0x6000000043a4 = 0x0;
    *(uint8_t*)0x6000000043a3 = 0x0;
    *(uint8_t*)0x6000000043a2 = 0x0;
    *(uint8_t*)0x6000000043a1 = 0x0;
    *(uint128_t*)0x6000000043a0 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x6000000043bf = 0x0;
    *(uint8_t*)0x6000000043be = 0x0;
    *(uint8_t*)0x6000000043bd = 0x0;
    *(uint8_t*)0x6000000043bc = 0x0;
    *(uint8_t*)0x6000000043bb = 0x0;
    *(uint8_t*)0x6000000043ba = 0x0;
    *(uint8_t*)0x6000000043b9 = 0x0;
    *(uint8_t*)0x6000000043b8 = 0x0;
    *(uint8_t*)0x6000000043b7 = 0x0;
    *(uint8_t*)0x6000000043b6 = 0x0;
    *(uint8_t*)0x6000000043b5 = 0x0;
    *(uint8_t*)0x6000000043b4 = 0x0;
    *(uint8_t*)0x6000000043b3 = 0x0;
    *(uint8_t*)0x6000000043b2 = 0x0;
    *(uint8_t*)0x6000000043b1 = 0x0;
    *(uint128_t*)0x6000000043b0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x6000000043cf = 0x0;
    *(uint8_t*)0x6000000043ce = 0x0;
    *(uint8_t*)0x6000000043cd = 0x0;
    *(uint8_t*)0x6000000043cc = 0x0;
    *(uint8_t*)0x6000000043cb = 0x0;
    *(uint8_t*)0x6000000043ca = 0x0;
    *(uint8_t*)0x6000000043c9 = 0x0;
    *(uint8_t*)0x6000000043c8 = 0x0;
    *(uint8_t*)0x6000000043c7 = 0x0;
    *(uint8_t*)0x6000000043c6 = 0x0;
    *(uint8_t*)0x6000000043c5 = 0x0;
    *(uint8_t*)0x6000000043c4 = 0x0;
    *(uint8_t*)0x6000000043c3 = 0x0;
    *(uint8_t*)0x6000000043c2 = 0x0;
    *(uint8_t*)0x6000000043c1 = 0x0;
    *(uint128_t*)0x6000000043c0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990a450;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x6000000043df = 0x0;
    *(uint8_t*)0x6000000043de = 0x0;
    *(uint8_t*)0x6000000043dd = 0x0;
    *(uint8_t*)0x6000000043dc = 0x0;
    *(uint8_t*)0x6000000043db = 0x0;
    *(uint8_t*)0x6000000043da = 0x0;
    *(uint8_t*)0x6000000043d9 = 0x0;
    *(uint8_t*)0x6000000043d8 = 0x0;
    *(uint8_t*)0x6000000043d7 = 0x0;
    *(uint8_t*)0x6000000043d6 = 0x0;
    *(uint8_t*)0x6000000043d5 = 0x0;
    *(uint8_t*)0x6000000043d4 = 0x0;
    *(uint8_t*)0x6000000043d3 = 0x0;
    *(uint8_t*)0x6000000043d2 = 0x0;
    *(uint8_t*)0x6000000043d1 = 0x0;
    *(uint128_t*)0x6000000043d0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x6000000043ef = 0x0;
    *(uint8_t*)0x6000000043ee = 0x0;
    *(uint8_t*)0x6000000043ed = 0x0;
    *(uint8_t*)0x6000000043ec = 0x0;
    *(uint8_t*)0x6000000043eb = 0x0;
    *(uint8_t*)0x6000000043ea = 0x0;
    *(uint8_t*)0x6000000043e9 = 0x0;
    *(uint8_t*)0x6000000043e8 = 0x0;
    *(uint8_t*)0x6000000043e7 = 0x0;
    *(uint8_t*)0x6000000043e6 = 0x0;
    *(uint8_t*)0x6000000043e5 = 0x0;
    *(uint8_t*)0x6000000043e4 = 0x0;
    *(uint8_t*)0x6000000043e3 = 0x0;
    *(uint8_t*)0x6000000043e2 = 0x0;
    *(uint8_t*)0x6000000043e1 = 0x0;
    *(uint128_t*)0x6000000043e0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x6000000043ff = 0x0;
    *(uint8_t*)0x6000000043fe = 0x0;
    *(uint8_t*)0x6000000043fd = 0x0;
    *(uint8_t*)0x6000000043fc = 0x0;
    *(uint8_t*)0x6000000043fb = 0x0;
    *(uint8_t*)0x6000000043fa = 0x0;
    *(uint8_t*)0x6000000043f9 = 0x0;
    *(uint8_t*)0x6000000043f8 = 0x0;
    *(uint8_t*)0x6000000043f7 = 0x0;
    *(uint8_t*)0x6000000043f6 = 0x0;
    *(uint8_t*)0x6000000043f5 = 0x0;
    *(uint8_t*)0x6000000043f4 = 0x0;
    *(uint8_t*)0x6000000043f3 = 0x0;
    *(uint8_t*)0x6000000043f2 = 0x0;
    *(uint8_t*)0x6000000043f1 = 0x0;
    *(uint128_t*)0x6000000043f0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000440f = 0x0;
    *(uint8_t*)0x60000000440e = 0x0;
    *(uint8_t*)0x60000000440d = 0x0;
    *(uint8_t*)0x60000000440c = 0x0;
    *(uint8_t*)0x60000000440b = 0x0;
    *(uint8_t*)0x60000000440a = 0x0;
    *(uint8_t*)0x600000004409 = 0x0;
    *(uint8_t*)0x600000004408 = 0x0;
    *(uint8_t*)0x600000004407 = 0x0;
    *(uint8_t*)0x600000004406 = 0x0;
    *(uint8_t*)0x600000004405 = 0x0;
    *(uint8_t*)0x600000004404 = 0x0;
    *(uint8_t*)0x600000004403 = 0x0;
    *(uint8_t*)0x600000004402 = 0x0;
    *(uint8_t*)0x600000004401 = 0x0;
    *(uint128_t*)0x600000004400 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000441f = 0x0;
    *(uint8_t*)0x60000000441e = 0x0;
    *(uint8_t*)0x60000000441d = 0x0;
    *(uint8_t*)0x60000000441c = 0x0;
    *(uint8_t*)0x60000000441b = 0x0;
    *(uint8_t*)0x60000000441a = 0x0;
    *(uint8_t*)0x600000004419 = 0x0;
    *(uint8_t*)0x600000004418 = 0x0;
    *(uint8_t*)0x600000004417 = 0x0;
    *(uint8_t*)0x600000004416 = 0x0;
    *(uint8_t*)0x600000004415 = 0x0;
    *(uint8_t*)0x600000004414 = 0x0;
    *(uint8_t*)0x600000004413 = 0x0;
    *(uint8_t*)0x600000004412 = 0x0;
    *(uint8_t*)0x600000004411 = 0x0;
    *(uint128_t*)0x600000004410 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000442f = 0x0;
    *(uint8_t*)0x60000000442e = 0x0;
    *(uint8_t*)0x60000000442d = 0x0;
    *(uint8_t*)0x60000000442c = 0x0;
    *(uint8_t*)0x60000000442b = 0x0;
    *(uint8_t*)0x60000000442a = 0x0;
    *(uint8_t*)0x600000004429 = 0x0;
    *(uint8_t*)0x600000004428 = 0x0;
    *(uint8_t*)0x600000004427 = 0x0;
    *(uint8_t*)0x600000004426 = 0x0;
    *(uint8_t*)0x600000004425 = 0x0;
    *(uint8_t*)0x600000004424 = 0x0;
    *(uint8_t*)0x600000004423 = 0x0;
    *(uint8_t*)0x600000004422 = 0x0;
    *(uint8_t*)0x600000004421 = 0x0;
    *(uint128_t*)0x600000004420 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000443f = 0x0;
    *(uint8_t*)0x60000000443e = 0x0;
    *(uint8_t*)0x60000000443d = 0x0;
    *(uint8_t*)0x60000000443c = 0x0;
    *(uint8_t*)0x60000000443b = 0x0;
    *(uint8_t*)0x60000000443a = 0x0;
    *(uint8_t*)0x600000004439 = 0x0;
    *(uint8_t*)0x600000004438 = 0x0;
    *(uint8_t*)0x600000004437 = 0x0;
    *(uint8_t*)0x600000004436 = 0x0;
    *(uint8_t*)0x600000004435 = 0x0;
    *(uint8_t*)0x600000004434 = 0x0;
    *(uint8_t*)0x600000004433 = 0x0;
    *(uint8_t*)0x600000004432 = 0x0;
    *(uint8_t*)0x600000004431 = 0x0;
    *(uint128_t*)0x600000004430 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x60000000444f = 0x0;
    *(uint8_t*)0x60000000444e = 0x0;
    *(uint8_t*)0x60000000444d = 0x0;
    *(uint8_t*)0x60000000444c = 0x0;
    *(uint8_t*)0x60000000444b = 0x0;
    *(uint8_t*)0x60000000444a = 0x0;
    *(uint8_t*)0x600000004449 = 0x0;
    *(uint8_t*)0x600000004448 = 0x0;
    *(uint8_t*)0x600000004447 = 0x0;
    *(uint8_t*)0x600000004446 = 0x0;
    *(uint8_t*)0x600000004445 = 0x0;
    *(uint8_t*)0x600000004444 = 0x0;
    *(uint8_t*)0x600000004443 = 0x0;
    *(uint8_t*)0x600000004442 = 0x0;
    *(uint8_t*)0x600000004441 = 0x0;
    *(uint128_t*)0x600000004440 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990a3d0;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x60000000445f = 0x0;
    *(uint8_t*)0x60000000445e = 0x0;
    *(uint8_t*)0x60000000445d = 0x0;
    *(uint8_t*)0x60000000445c = 0x0;
    *(uint8_t*)0x60000000445b = 0x0;
    *(uint8_t*)0x60000000445a = 0x0;
    *(uint8_t*)0x600000004459 = 0x0;
    *(uint8_t*)0x600000004458 = 0x0;
    *(uint8_t*)0x600000004457 = 0x0;
    *(uint8_t*)0x600000004456 = 0x0;
    *(uint8_t*)0x600000004455 = 0x0;
    *(uint8_t*)0x600000004454 = 0x0;
    *(uint8_t*)0x600000004453 = 0x0;
    *(uint8_t*)0x600000004452 = 0x0;
    *(uint8_t*)0x600000004451 = 0x0;
    *(uint128_t*)0x600000004450 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x60000000446f = 0x0;
    *(uint8_t*)0x60000000446e = 0x0;
    *(uint8_t*)0x60000000446d = 0x0;
    *(uint8_t*)0x60000000446c = 0x0;
    *(uint8_t*)0x60000000446b = 0x0;
    *(uint8_t*)0x60000000446a = 0x0;
    *(uint8_t*)0x600000004469 = 0x0;
    *(uint8_t*)0x600000004468 = 0x0;
    *(uint8_t*)0x600000004467 = 0x0;
    *(uint8_t*)0x600000004466 = 0x0;
    *(uint8_t*)0x600000004465 = 0x0;
    *(uint8_t*)0x600000004464 = 0x0;
    *(uint8_t*)0x600000004463 = 0x0;
    *(uint8_t*)0x600000004462 = 0x0;
    *(uint8_t*)0x600000004461 = 0x0;
    *(uint128_t*)0x600000004460 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x60000000447f = 0x0;
    *(uint8_t*)0x60000000447e = 0x0;
    *(uint8_t*)0x60000000447d = 0x0;
    *(uint8_t*)0x60000000447c = 0x0;
    *(uint8_t*)0x60000000447b = 0x0;
    *(uint8_t*)0x60000000447a = 0x0;
    *(uint8_t*)0x600000004479 = 0x0;
    *(uint8_t*)0x600000004478 = 0x0;
    *(uint8_t*)0x600000004477 = 0x0;
    *(uint8_t*)0x600000004476 = 0x0;
    *(uint8_t*)0x600000004475 = 0x0;
    *(uint8_t*)0x600000004474 = 0x0;
    *(uint8_t*)0x600000004473 = 0x0;
    *(uint8_t*)0x600000004472 = 0x0;
    *(uint8_t*)0x600000004471 = 0x0;
    *(uint128_t*)0x600000004470 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000448f = 0x0;
    *(uint8_t*)0x60000000448e = 0x0;
    *(uint8_t*)0x60000000448d = 0x0;
    *(uint8_t*)0x60000000448c = 0x0;
    *(uint8_t*)0x60000000448b = 0x0;
    *(uint8_t*)0x60000000448a = 0x0;
    *(uint8_t*)0x600000004489 = 0x0;
    *(uint8_t*)0x600000004488 = 0x0;
    *(uint8_t*)0x600000004487 = 0x0;
    *(uint8_t*)0x600000004486 = 0x0;
    *(uint8_t*)0x600000004485 = 0x0;
    *(uint8_t*)0x600000004484 = 0x0;
    *(uint8_t*)0x600000004483 = 0x0;
    *(uint8_t*)0x600000004482 = 0x0;
    *(uint8_t*)0x600000004481 = 0x0;
    *(uint128_t*)0x600000004480 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000449f = 0x0;
    *(uint8_t*)0x60000000449e = 0x0;
    *(uint8_t*)0x60000000449d = 0x0;
    *(uint8_t*)0x60000000449c = 0x0;
    *(uint8_t*)0x60000000449b = 0x0;
    *(uint8_t*)0x60000000449a = 0x0;
    *(uint8_t*)0x600000004499 = 0x0;
    *(uint8_t*)0x600000004498 = 0x0;
    *(uint8_t*)0x600000004497 = 0x0;
    *(uint8_t*)0x600000004496 = 0x0;
    *(uint8_t*)0x600000004495 = 0x0;
    *(uint8_t*)0x600000004494 = 0x0;
    *(uint8_t*)0x600000004493 = 0x0;
    *(uint8_t*)0x600000004492 = 0x0;
    *(uint8_t*)0x600000004491 = 0x0;
    *(uint128_t*)0x600000004490 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x6000000044af = 0x0;
    *(uint8_t*)0x6000000044ae = 0x0;
    *(uint8_t*)0x6000000044ad = 0x0;
    *(uint8_t*)0x6000000044ac = 0x0;
    *(uint8_t*)0x6000000044ab = 0x0;
    *(uint8_t*)0x6000000044aa = 0x0;
    *(uint8_t*)0x6000000044a9 = 0x0;
    *(uint8_t*)0x6000000044a8 = 0x0;
    *(uint8_t*)0x6000000044a7 = 0x0;
    *(uint8_t*)0x6000000044a6 = 0x0;
    *(uint8_t*)0x6000000044a5 = 0x0;
    *(uint8_t*)0x6000000044a4 = 0x0;
    *(uint8_t*)0x6000000044a3 = 0x0;
    *(uint8_t*)0x6000000044a2 = 0x0;
    *(uint8_t*)0x6000000044a1 = 0x0;
    *(uint128_t*)0x6000000044a0 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x6000000044bf = 0x0;
    *(uint8_t*)0x6000000044be = 0x0;
    *(uint8_t*)0x6000000044bd = 0x0;
    *(uint8_t*)0x6000000044bc = 0x0;
    *(uint8_t*)0x6000000044bb = 0x0;
    *(uint8_t*)0x6000000044ba = 0x0;
    *(uint8_t*)0x6000000044b9 = 0x0;
    *(uint8_t*)0x6000000044b8 = 0x0;
    *(uint8_t*)0x6000000044b7 = 0x0;
    *(uint8_t*)0x6000000044b6 = 0x0;
    *(uint8_t*)0x6000000044b5 = 0x0;
    *(uint8_t*)0x6000000044b4 = 0x0;
    *(uint8_t*)0x6000000044b3 = 0x0;
    *(uint8_t*)0x6000000044b2 = 0x0;
    *(uint8_t*)0x6000000044b1 = 0x0;
    *(uint128_t*)0x6000000044b0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x6000000044cf = 0x0;
    *(uint8_t*)0x6000000044ce = 0x0;
    *(uint8_t*)0x6000000044cd = 0x0;
    *(uint8_t*)0x6000000044cc = 0x0;
    *(uint8_t*)0x6000000044cb = 0x0;
    *(uint8_t*)0x6000000044ca = 0x0;
    *(uint8_t*)0x6000000044c9 = 0x0;
    *(uint8_t*)0x6000000044c8 = 0x0;
    *(uint8_t*)0x6000000044c7 = 0x0;
    *(uint8_t*)0x6000000044c6 = 0x0;
    *(uint8_t*)0x6000000044c5 = 0x0;
    *(uint8_t*)0x6000000044c4 = 0x0;
    *(uint8_t*)0x6000000044c3 = 0x0;
    *(uint8_t*)0x6000000044c2 = 0x0;
    *(uint8_t*)0x6000000044c1 = 0x0;
    *(uint128_t*)0x6000000044c0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990a350;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x6000000044df = 0x0;
    *(uint8_t*)0x6000000044de = 0x0;
    *(uint8_t*)0x6000000044dd = 0x0;
    *(uint8_t*)0x6000000044dc = 0x0;
    *(uint8_t*)0x6000000044db = 0x0;
    *(uint8_t*)0x6000000044da = 0x0;
    *(uint8_t*)0x6000000044d9 = 0x0;
    *(uint8_t*)0x6000000044d8 = 0x0;
    *(uint8_t*)0x6000000044d7 = 0x0;
    *(uint8_t*)0x6000000044d6 = 0x0;
    *(uint8_t*)0x6000000044d5 = 0x0;
    *(uint8_t*)0x6000000044d4 = 0x0;
    *(uint8_t*)0x6000000044d3 = 0x0;
    *(uint8_t*)0x6000000044d2 = 0x0;
    *(uint8_t*)0x6000000044d1 = 0x0;
    *(uint128_t*)0x6000000044d0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x6000000044ef = 0x0;
    *(uint8_t*)0x6000000044ee = 0x0;
    *(uint8_t*)0x6000000044ed = 0x0;
    *(uint8_t*)0x6000000044ec = 0x0;
    *(uint8_t*)0x6000000044eb = 0x0;
    *(uint8_t*)0x6000000044ea = 0x0;
    *(uint8_t*)0x6000000044e9 = 0x0;
    *(uint8_t*)0x6000000044e8 = 0x0;
    *(uint8_t*)0x6000000044e7 = 0x0;
    *(uint8_t*)0x6000000044e6 = 0x0;
    *(uint8_t*)0x6000000044e5 = 0x0;
    *(uint8_t*)0x6000000044e4 = 0x0;
    *(uint8_t*)0x6000000044e3 = 0x0;
    *(uint8_t*)0x6000000044e2 = 0x0;
    *(uint8_t*)0x6000000044e1 = 0x0;
    *(uint128_t*)0x6000000044e0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x6000000044ff = 0x0;
    *(uint8_t*)0x6000000044fe = 0x0;
    *(uint8_t*)0x6000000044fd = 0x0;
    *(uint8_t*)0x6000000044fc = 0x0;
    *(uint8_t*)0x6000000044fb = 0x0;
    *(uint8_t*)0x6000000044fa = 0x0;
    *(uint8_t*)0x6000000044f9 = 0x0;
    *(uint8_t*)0x6000000044f8 = 0x0;
    *(uint8_t*)0x6000000044f7 = 0x0;
    *(uint8_t*)0x6000000044f6 = 0x0;
    *(uint8_t*)0x6000000044f5 = 0x0;
    *(uint8_t*)0x6000000044f4 = 0x0;
    *(uint8_t*)0x6000000044f3 = 0x0;
    *(uint8_t*)0x6000000044f2 = 0x0;
    *(uint8_t*)0x6000000044f1 = 0x0;
    *(uint128_t*)0x6000000044f0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000450f = 0x0;
    *(uint8_t*)0x60000000450e = 0x0;
    *(uint8_t*)0x60000000450d = 0x0;
    *(uint8_t*)0x60000000450c = 0x0;
    *(uint8_t*)0x60000000450b = 0x0;
    *(uint8_t*)0x60000000450a = 0x0;
    *(uint8_t*)0x600000004509 = 0x0;
    *(uint8_t*)0x600000004508 = 0x0;
    *(uint8_t*)0x600000004507 = 0x0;
    *(uint8_t*)0x600000004506 = 0x0;
    *(uint8_t*)0x600000004505 = 0x0;
    *(uint8_t*)0x600000004504 = 0x0;
    *(uint8_t*)0x600000004503 = 0x0;
    *(uint8_t*)0x600000004502 = 0x0;
    *(uint8_t*)0x600000004501 = 0x0;
    *(uint128_t*)0x600000004500 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000451f = 0x0;
    *(uint8_t*)0x60000000451e = 0x0;
    *(uint8_t*)0x60000000451d = 0x0;
    *(uint8_t*)0x60000000451c = 0x0;
    *(uint8_t*)0x60000000451b = 0x0;
    *(uint8_t*)0x60000000451a = 0x0;
    *(uint8_t*)0x600000004519 = 0x0;
    *(uint8_t*)0x600000004518 = 0x0;
    *(uint8_t*)0x600000004517 = 0x0;
    *(uint8_t*)0x600000004516 = 0x0;
    *(uint8_t*)0x600000004515 = 0x0;
    *(uint8_t*)0x600000004514 = 0x0;
    *(uint8_t*)0x600000004513 = 0x0;
    *(uint8_t*)0x600000004512 = 0x0;
    *(uint8_t*)0x600000004511 = 0x0;
    *(uint128_t*)0x600000004510 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000452f = 0x0;
    *(uint8_t*)0x60000000452e = 0x0;
    *(uint8_t*)0x60000000452d = 0x0;
    *(uint8_t*)0x60000000452c = 0x0;
    *(uint8_t*)0x60000000452b = 0x0;
    *(uint8_t*)0x60000000452a = 0x0;
    *(uint8_t*)0x600000004529 = 0x0;
    *(uint8_t*)0x600000004528 = 0x0;
    *(uint8_t*)0x600000004527 = 0x0;
    *(uint8_t*)0x600000004526 = 0x0;
    *(uint8_t*)0x600000004525 = 0x0;
    *(uint8_t*)0x600000004524 = 0x0;
    *(uint8_t*)0x600000004523 = 0x0;
    *(uint8_t*)0x600000004522 = 0x0;
    *(uint8_t*)0x600000004521 = 0x0;
    *(uint128_t*)0x600000004520 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000453f = 0x0;
    *(uint8_t*)0x60000000453e = 0x0;
    *(uint8_t*)0x60000000453d = 0x0;
    *(uint8_t*)0x60000000453c = 0x0;
    *(uint8_t*)0x60000000453b = 0x0;
    *(uint8_t*)0x60000000453a = 0x0;
    *(uint8_t*)0x600000004539 = 0x0;
    *(uint8_t*)0x600000004538 = 0x0;
    *(uint8_t*)0x600000004537 = 0x0;
    *(uint8_t*)0x600000004536 = 0x0;
    *(uint8_t*)0x600000004535 = 0x0;
    *(uint8_t*)0x600000004534 = 0x0;
    *(uint8_t*)0x600000004533 = 0x0;
    *(uint8_t*)0x600000004532 = 0x0;
    *(uint8_t*)0x600000004531 = 0x0;
    *(uint128_t*)0x600000004530 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x60000000454f = 0x0;
    *(uint8_t*)0x60000000454e = 0x0;
    *(uint8_t*)0x60000000454d = 0x0;
    *(uint8_t*)0x60000000454c = 0x0;
    *(uint8_t*)0x60000000454b = 0x0;
    *(uint8_t*)0x60000000454a = 0x0;
    *(uint8_t*)0x600000004549 = 0x0;
    *(uint8_t*)0x600000004548 = 0x0;
    *(uint8_t*)0x600000004547 = 0x0;
    *(uint8_t*)0x600000004546 = 0x0;
    *(uint8_t*)0x600000004545 = 0x0;
    *(uint8_t*)0x600000004544 = 0x0;
    *(uint8_t*)0x600000004543 = 0x0;
    *(uint8_t*)0x600000004542 = 0x0;
    *(uint8_t*)0x600000004541 = 0x0;
    *(uint128_t*)0x600000004540 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990a2d0;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x60000000455f = 0x0;
    *(uint8_t*)0x60000000455e = 0x0;
    *(uint8_t*)0x60000000455d = 0x0;
    *(uint8_t*)0x60000000455c = 0x0;
    *(uint8_t*)0x60000000455b = 0x0;
    *(uint8_t*)0x60000000455a = 0x0;
    *(uint8_t*)0x600000004559 = 0x0;
    *(uint8_t*)0x600000004558 = 0x0;
    *(uint8_t*)0x600000004557 = 0x0;
    *(uint8_t*)0x600000004556 = 0x0;
    *(uint8_t*)0x600000004555 = 0x0;
    *(uint8_t*)0x600000004554 = 0x0;
    *(uint8_t*)0x600000004553 = 0x0;
    *(uint8_t*)0x600000004552 = 0x0;
    *(uint8_t*)0x600000004551 = 0x0;
    *(uint128_t*)0x600000004550 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x60000000456f = 0x0;
    *(uint8_t*)0x60000000456e = 0x0;
    *(uint8_t*)0x60000000456d = 0x0;
    *(uint8_t*)0x60000000456c = 0x0;
    *(uint8_t*)0x60000000456b = 0x0;
    *(uint8_t*)0x60000000456a = 0x0;
    *(uint8_t*)0x600000004569 = 0x0;
    *(uint8_t*)0x600000004568 = 0x0;
    *(uint8_t*)0x600000004567 = 0x0;
    *(uint8_t*)0x600000004566 = 0x0;
    *(uint8_t*)0x600000004565 = 0x0;
    *(uint8_t*)0x600000004564 = 0x0;
    *(uint8_t*)0x600000004563 = 0x0;
    *(uint8_t*)0x600000004562 = 0x0;
    *(uint8_t*)0x600000004561 = 0x0;
    *(uint128_t*)0x600000004560 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x60000000457f = 0x0;
    *(uint8_t*)0x60000000457e = 0x0;
    *(uint8_t*)0x60000000457d = 0x0;
    *(uint8_t*)0x60000000457c = 0x0;
    *(uint8_t*)0x60000000457b = 0x0;
    *(uint8_t*)0x60000000457a = 0x0;
    *(uint8_t*)0x600000004579 = 0x0;
    *(uint8_t*)0x600000004578 = 0x0;
    *(uint8_t*)0x600000004577 = 0x0;
    *(uint8_t*)0x600000004576 = 0x0;
    *(uint8_t*)0x600000004575 = 0x0;
    *(uint8_t*)0x600000004574 = 0x0;
    *(uint8_t*)0x600000004573 = 0x0;
    *(uint8_t*)0x600000004572 = 0x0;
    *(uint8_t*)0x600000004571 = 0x0;
    *(uint128_t*)0x600000004570 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000458f = 0x0;
    *(uint8_t*)0x60000000458e = 0x0;
    *(uint8_t*)0x60000000458d = 0x0;
    *(uint8_t*)0x60000000458c = 0x0;
    *(uint8_t*)0x60000000458b = 0x0;
    *(uint8_t*)0x60000000458a = 0x0;
    *(uint8_t*)0x600000004589 = 0x0;
    *(uint8_t*)0x600000004588 = 0x0;
    *(uint8_t*)0x600000004587 = 0x0;
    *(uint8_t*)0x600000004586 = 0x0;
    *(uint8_t*)0x600000004585 = 0x0;
    *(uint8_t*)0x600000004584 = 0x0;
    *(uint8_t*)0x600000004583 = 0x0;
    *(uint8_t*)0x600000004582 = 0x0;
    *(uint8_t*)0x600000004581 = 0x0;
    *(uint128_t*)0x600000004580 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000459f = 0x0;
    *(uint8_t*)0x60000000459e = 0x0;
    *(uint8_t*)0x60000000459d = 0x0;
    *(uint8_t*)0x60000000459c = 0x0;
    *(uint8_t*)0x60000000459b = 0x0;
    *(uint8_t*)0x60000000459a = 0x0;
    *(uint8_t*)0x600000004599 = 0x0;
    *(uint8_t*)0x600000004598 = 0x0;
    *(uint8_t*)0x600000004597 = 0x0;
    *(uint8_t*)0x600000004596 = 0x0;
    *(uint8_t*)0x600000004595 = 0x0;
    *(uint8_t*)0x600000004594 = 0x0;
    *(uint8_t*)0x600000004593 = 0x0;
    *(uint8_t*)0x600000004592 = 0x0;
    *(uint8_t*)0x600000004591 = 0x0;
    *(uint128_t*)0x600000004590 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x6000000045af = 0x0;
    *(uint8_t*)0x6000000045ae = 0x0;
    *(uint8_t*)0x6000000045ad = 0x0;
    *(uint8_t*)0x6000000045ac = 0x0;
    *(uint8_t*)0x6000000045ab = 0x0;
    *(uint8_t*)0x6000000045aa = 0x0;
    *(uint8_t*)0x6000000045a9 = 0x0;
    *(uint8_t*)0x6000000045a8 = 0x0;
    *(uint8_t*)0x6000000045a7 = 0x0;
    *(uint8_t*)0x6000000045a6 = 0x0;
    *(uint8_t*)0x6000000045a5 = 0x0;
    *(uint8_t*)0x6000000045a4 = 0x0;
    *(uint8_t*)0x6000000045a3 = 0x0;
    *(uint8_t*)0x6000000045a2 = 0x0;
    *(uint8_t*)0x6000000045a1 = 0x0;
    *(uint128_t*)0x6000000045a0 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x6000000045bf = 0x0;
    *(uint8_t*)0x6000000045be = 0x0;
    *(uint8_t*)0x6000000045bd = 0x0;
    *(uint8_t*)0x6000000045bc = 0x0;
    *(uint8_t*)0x6000000045bb = 0x0;
    *(uint8_t*)0x6000000045ba = 0x0;
    *(uint8_t*)0x6000000045b9 = 0x0;
    *(uint8_t*)0x6000000045b8 = 0x0;
    *(uint8_t*)0x6000000045b7 = 0x0;
    *(uint8_t*)0x6000000045b6 = 0x0;
    *(uint8_t*)0x6000000045b5 = 0x0;
    *(uint8_t*)0x6000000045b4 = 0x0;
    *(uint8_t*)0x6000000045b3 = 0x0;
    *(uint8_t*)0x6000000045b2 = 0x0;
    *(uint8_t*)0x6000000045b1 = 0x0;
    *(uint128_t*)0x6000000045b0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x6000000045cf = 0x0;
    *(uint8_t*)0x6000000045ce = 0x0;
    *(uint8_t*)0x6000000045cd = 0x0;
    *(uint8_t*)0x6000000045cc = 0x0;
    *(uint8_t*)0x6000000045cb = 0x0;
    *(uint8_t*)0x6000000045ca = 0x0;
    *(uint8_t*)0x6000000045c9 = 0x0;
    *(uint8_t*)0x6000000045c8 = 0x0;
    *(uint8_t*)0x6000000045c7 = 0x0;
    *(uint8_t*)0x6000000045c6 = 0x0;
    *(uint8_t*)0x6000000045c5 = 0x0;
    *(uint8_t*)0x6000000045c4 = 0x0;
    *(uint8_t*)0x6000000045c3 = 0x0;
    *(uint8_t*)0x6000000045c2 = 0x0;
    *(uint8_t*)0x6000000045c1 = 0x0;
    *(uint128_t*)0x6000000045c0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990a250;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x6000000045df = 0x0;
    *(uint8_t*)0x6000000045de = 0x0;
    *(uint8_t*)0x6000000045dd = 0x0;
    *(uint8_t*)0x6000000045dc = 0x0;
    *(uint8_t*)0x6000000045db = 0x0;
    *(uint8_t*)0x6000000045da = 0x0;
    *(uint8_t*)0x6000000045d9 = 0x0;
    *(uint8_t*)0x6000000045d8 = 0x0;
    *(uint8_t*)0x6000000045d7 = 0x0;
    *(uint8_t*)0x6000000045d6 = 0x0;
    *(uint8_t*)0x6000000045d5 = 0x0;
    *(uint8_t*)0x6000000045d4 = 0x0;
    *(uint8_t*)0x6000000045d3 = 0x0;
    *(uint8_t*)0x6000000045d2 = 0x0;
    *(uint8_t*)0x6000000045d1 = 0x0;
    *(uint128_t*)0x6000000045d0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x6000000045ef = 0x0;
    *(uint8_t*)0x6000000045ee = 0x0;
    *(uint8_t*)0x6000000045ed = 0x0;
    *(uint8_t*)0x6000000045ec = 0x0;
    *(uint8_t*)0x6000000045eb = 0x0;
    *(uint8_t*)0x6000000045ea = 0x0;
    *(uint8_t*)0x6000000045e9 = 0x0;
    *(uint8_t*)0x6000000045e8 = 0x0;
    *(uint8_t*)0x6000000045e7 = 0x0;
    *(uint8_t*)0x6000000045e6 = 0x0;
    *(uint8_t*)0x6000000045e5 = 0x0;
    *(uint8_t*)0x6000000045e4 = 0x0;
    *(uint8_t*)0x6000000045e3 = 0x0;
    *(uint8_t*)0x6000000045e2 = 0x0;
    *(uint8_t*)0x6000000045e1 = 0x0;
    *(uint128_t*)0x6000000045e0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x6000000045ff = 0x0;
    *(uint8_t*)0x6000000045fe = 0x0;
    *(uint8_t*)0x6000000045fd = 0x0;
    *(uint8_t*)0x6000000045fc = 0x0;
    *(uint8_t*)0x6000000045fb = 0x0;
    *(uint8_t*)0x6000000045fa = 0x0;
    *(uint8_t*)0x6000000045f9 = 0x0;
    *(uint8_t*)0x6000000045f8 = 0x0;
    *(uint8_t*)0x6000000045f7 = 0x0;
    *(uint8_t*)0x6000000045f6 = 0x0;
    *(uint8_t*)0x6000000045f5 = 0x0;
    *(uint8_t*)0x6000000045f4 = 0x0;
    *(uint8_t*)0x6000000045f3 = 0x0;
    *(uint8_t*)0x6000000045f2 = 0x0;
    *(uint8_t*)0x6000000045f1 = 0x0;
    *(uint128_t*)0x6000000045f0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000460f = 0x0;
    *(uint8_t*)0x60000000460e = 0x0;
    *(uint8_t*)0x60000000460d = 0x0;
    *(uint8_t*)0x60000000460c = 0x0;
    *(uint8_t*)0x60000000460b = 0x0;
    *(uint8_t*)0x60000000460a = 0x0;
    *(uint8_t*)0x600000004609 = 0x0;
    *(uint8_t*)0x600000004608 = 0x0;
    *(uint8_t*)0x600000004607 = 0x0;
    *(uint8_t*)0x600000004606 = 0x0;
    *(uint8_t*)0x600000004605 = 0x0;
    *(uint8_t*)0x600000004604 = 0x0;
    *(uint8_t*)0x600000004603 = 0x0;
    *(uint8_t*)0x600000004602 = 0x0;
    *(uint8_t*)0x600000004601 = 0x0;
    *(uint128_t*)0x600000004600 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000461f = 0x0;
    *(uint8_t*)0x60000000461e = 0x0;
    *(uint8_t*)0x60000000461d = 0x0;
    *(uint8_t*)0x60000000461c = 0x0;
    *(uint8_t*)0x60000000461b = 0x0;
    *(uint8_t*)0x60000000461a = 0x0;
    *(uint8_t*)0x600000004619 = 0x0;
    *(uint8_t*)0x600000004618 = 0x0;
    *(uint8_t*)0x600000004617 = 0x0;
    *(uint8_t*)0x600000004616 = 0x0;
    *(uint8_t*)0x600000004615 = 0x0;
    *(uint8_t*)0x600000004614 = 0x0;
    *(uint8_t*)0x600000004613 = 0x0;
    *(uint8_t*)0x600000004612 = 0x0;
    *(uint8_t*)0x600000004611 = 0x0;
    *(uint128_t*)0x600000004610 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000462f = 0x0;
    *(uint8_t*)0x60000000462e = 0x0;
    *(uint8_t*)0x60000000462d = 0x0;
    *(uint8_t*)0x60000000462c = 0x0;
    *(uint8_t*)0x60000000462b = 0x0;
    *(uint8_t*)0x60000000462a = 0x0;
    *(uint8_t*)0x600000004629 = 0x0;
    *(uint8_t*)0x600000004628 = 0x0;
    *(uint8_t*)0x600000004627 = 0x0;
    *(uint8_t*)0x600000004626 = 0x0;
    *(uint8_t*)0x600000004625 = 0x0;
    *(uint8_t*)0x600000004624 = 0x0;
    *(uint8_t*)0x600000004623 = 0x0;
    *(uint8_t*)0x600000004622 = 0x0;
    *(uint8_t*)0x600000004621 = 0x0;
    *(uint128_t*)0x600000004620 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000463f = 0x0;
    *(uint8_t*)0x60000000463e = 0x0;
    *(uint8_t*)0x60000000463d = 0x0;
    *(uint8_t*)0x60000000463c = 0x0;
    *(uint8_t*)0x60000000463b = 0x0;
    *(uint8_t*)0x60000000463a = 0x0;
    *(uint8_t*)0x600000004639 = 0x0;
    *(uint8_t*)0x600000004638 = 0x0;
    *(uint8_t*)0x600000004637 = 0x0;
    *(uint8_t*)0x600000004636 = 0x0;
    *(uint8_t*)0x600000004635 = 0x0;
    *(uint8_t*)0x600000004634 = 0x0;
    *(uint8_t*)0x600000004633 = 0x0;
    *(uint8_t*)0x600000004632 = 0x0;
    *(uint8_t*)0x600000004631 = 0x0;
    *(uint128_t*)0x600000004630 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x60000000464f = 0x0;
    *(uint8_t*)0x60000000464e = 0x0;
    *(uint8_t*)0x60000000464d = 0x0;
    *(uint8_t*)0x60000000464c = 0x0;
    *(uint8_t*)0x60000000464b = 0x0;
    *(uint8_t*)0x60000000464a = 0x0;
    *(uint8_t*)0x600000004649 = 0x0;
    *(uint8_t*)0x600000004648 = 0x0;
    *(uint8_t*)0x600000004647 = 0x0;
    *(uint8_t*)0x600000004646 = 0x0;
    *(uint8_t*)0x600000004645 = 0x0;
    *(uint8_t*)0x600000004644 = 0x0;
    *(uint8_t*)0x600000004643 = 0x0;
    *(uint8_t*)0x600000004642 = 0x0;
    *(uint8_t*)0x600000004641 = 0x0;
    *(uint128_t*)0x600000004640 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990a1d0;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x60000000465f = 0x0;
    *(uint8_t*)0x60000000465e = 0x0;
    *(uint8_t*)0x60000000465d = 0x0;
    *(uint8_t*)0x60000000465c = 0x0;
    *(uint8_t*)0x60000000465b = 0x0;
    *(uint8_t*)0x60000000465a = 0x0;
    *(uint8_t*)0x600000004659 = 0x0;
    *(uint8_t*)0x600000004658 = 0x0;
    *(uint8_t*)0x600000004657 = 0x0;
    *(uint8_t*)0x600000004656 = 0x0;
    *(uint8_t*)0x600000004655 = 0x0;
    *(uint8_t*)0x600000004654 = 0x0;
    *(uint8_t*)0x600000004653 = 0x0;
    *(uint8_t*)0x600000004652 = 0x0;
    *(uint8_t*)0x600000004651 = 0x0;
    *(uint128_t*)0x600000004650 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x60000000466f = 0x0;
    *(uint8_t*)0x60000000466e = 0x0;
    *(uint8_t*)0x60000000466d = 0x0;
    *(uint8_t*)0x60000000466c = 0x0;
    *(uint8_t*)0x60000000466b = 0x0;
    *(uint8_t*)0x60000000466a = 0x0;
    *(uint8_t*)0x600000004669 = 0x0;
    *(uint8_t*)0x600000004668 = 0x0;
    *(uint8_t*)0x600000004667 = 0x0;
    *(uint8_t*)0x600000004666 = 0x0;
    *(uint8_t*)0x600000004665 = 0x0;
    *(uint8_t*)0x600000004664 = 0x0;
    *(uint8_t*)0x600000004663 = 0x0;
    *(uint8_t*)0x600000004662 = 0x0;
    *(uint8_t*)0x600000004661 = 0x0;
    *(uint128_t*)0x600000004660 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x60000000467f = 0x0;
    *(uint8_t*)0x60000000467e = 0x0;
    *(uint8_t*)0x60000000467d = 0x0;
    *(uint8_t*)0x60000000467c = 0x0;
    *(uint8_t*)0x60000000467b = 0x0;
    *(uint8_t*)0x60000000467a = 0x0;
    *(uint8_t*)0x600000004679 = 0x0;
    *(uint8_t*)0x600000004678 = 0x0;
    *(uint8_t*)0x600000004677 = 0x0;
    *(uint8_t*)0x600000004676 = 0x0;
    *(uint8_t*)0x600000004675 = 0x0;
    *(uint8_t*)0x600000004674 = 0x0;
    *(uint8_t*)0x600000004673 = 0x0;
    *(uint8_t*)0x600000004672 = 0x0;
    *(uint8_t*)0x600000004671 = 0x0;
    *(uint128_t*)0x600000004670 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000468f = 0x0;
    *(uint8_t*)0x60000000468e = 0x0;
    *(uint8_t*)0x60000000468d = 0x0;
    *(uint8_t*)0x60000000468c = 0x0;
    *(uint8_t*)0x60000000468b = 0x0;
    *(uint8_t*)0x60000000468a = 0x0;
    *(uint8_t*)0x600000004689 = 0x0;
    *(uint8_t*)0x600000004688 = 0x0;
    *(uint8_t*)0x600000004687 = 0x0;
    *(uint8_t*)0x600000004686 = 0x0;
    *(uint8_t*)0x600000004685 = 0x0;
    *(uint8_t*)0x600000004684 = 0x0;
    *(uint8_t*)0x600000004683 = 0x0;
    *(uint8_t*)0x600000004682 = 0x0;
    *(uint8_t*)0x600000004681 = 0x0;
    *(uint128_t*)0x600000004680 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000469f = 0x0;
    *(uint8_t*)0x60000000469e = 0x0;
    *(uint8_t*)0x60000000469d = 0x0;
    *(uint8_t*)0x60000000469c = 0x0;
    *(uint8_t*)0x60000000469b = 0x0;
    *(uint8_t*)0x60000000469a = 0x0;
    *(uint8_t*)0x600000004699 = 0x0;
    *(uint8_t*)0x600000004698 = 0x0;
    *(uint8_t*)0x600000004697 = 0x0;
    *(uint8_t*)0x600000004696 = 0x0;
    *(uint8_t*)0x600000004695 = 0x0;
    *(uint8_t*)0x600000004694 = 0x0;
    *(uint8_t*)0x600000004693 = 0x0;
    *(uint8_t*)0x600000004692 = 0x0;
    *(uint8_t*)0x600000004691 = 0x0;
    *(uint128_t*)0x600000004690 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x6000000046af = 0x0;
    *(uint8_t*)0x6000000046ae = 0x0;
    *(uint8_t*)0x6000000046ad = 0x0;
    *(uint8_t*)0x6000000046ac = 0x0;
    *(uint8_t*)0x6000000046ab = 0x0;
    *(uint8_t*)0x6000000046aa = 0x0;
    *(uint8_t*)0x6000000046a9 = 0x0;
    *(uint8_t*)0x6000000046a8 = 0x0;
    *(uint8_t*)0x6000000046a7 = 0x0;
    *(uint8_t*)0x6000000046a6 = 0x0;
    *(uint8_t*)0x6000000046a5 = 0x0;
    *(uint8_t*)0x6000000046a4 = 0x0;
    *(uint8_t*)0x6000000046a3 = 0x0;
    *(uint8_t*)0x6000000046a2 = 0x0;
    *(uint8_t*)0x6000000046a1 = 0x0;
    *(uint128_t*)0x6000000046a0 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x6000000046bf = 0x0;
    *(uint8_t*)0x6000000046be = 0x0;
    *(uint8_t*)0x6000000046bd = 0x0;
    *(uint8_t*)0x6000000046bc = 0x0;
    *(uint8_t*)0x6000000046bb = 0x0;
    *(uint8_t*)0x6000000046ba = 0x0;
    *(uint8_t*)0x6000000046b9 = 0x0;
    *(uint8_t*)0x6000000046b8 = 0x0;
    *(uint8_t*)0x6000000046b7 = 0x0;
    *(uint8_t*)0x6000000046b6 = 0x0;
    *(uint8_t*)0x6000000046b5 = 0x0;
    *(uint8_t*)0x6000000046b4 = 0x0;
    *(uint8_t*)0x6000000046b3 = 0x0;
    *(uint8_t*)0x6000000046b2 = 0x0;
    *(uint8_t*)0x6000000046b1 = 0x0;
    *(uint128_t*)0x6000000046b0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x6000000046cf = 0x0;
    *(uint8_t*)0x6000000046ce = 0x0;
    *(uint8_t*)0x6000000046cd = 0x0;
    *(uint8_t*)0x6000000046cc = 0x0;
    *(uint8_t*)0x6000000046cb = 0x0;
    *(uint8_t*)0x6000000046ca = 0x0;
    *(uint8_t*)0x6000000046c9 = 0x0;
    *(uint8_t*)0x6000000046c8 = 0x0;
    *(uint8_t*)0x6000000046c7 = 0x0;
    *(uint8_t*)0x6000000046c6 = 0x0;
    *(uint8_t*)0x6000000046c5 = 0x0;
    *(uint8_t*)0x6000000046c4 = 0x0;
    *(uint8_t*)0x6000000046c3 = 0x0;
    *(uint8_t*)0x6000000046c2 = 0x0;
    *(uint8_t*)0x6000000046c1 = 0x0;
    *(uint128_t*)0x6000000046c0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990a150;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x6000000046df = 0x0;
    *(uint8_t*)0x6000000046de = 0x0;
    *(uint8_t*)0x6000000046dd = 0x0;
    *(uint8_t*)0x6000000046dc = 0x0;
    *(uint8_t*)0x6000000046db = 0x0;
    *(uint8_t*)0x6000000046da = 0x0;
    *(uint8_t*)0x6000000046d9 = 0x0;
    *(uint8_t*)0x6000000046d8 = 0x0;
    *(uint8_t*)0x6000000046d7 = 0x0;
    *(uint8_t*)0x6000000046d6 = 0x0;
    *(uint8_t*)0x6000000046d5 = 0x0;
    *(uint8_t*)0x6000000046d4 = 0x0;
    *(uint8_t*)0x6000000046d3 = 0x0;
    *(uint8_t*)0x6000000046d2 = 0x0;
    *(uint8_t*)0x6000000046d1 = 0x0;
    *(uint128_t*)0x6000000046d0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x6000000046ef = 0x0;
    *(uint8_t*)0x6000000046ee = 0x0;
    *(uint8_t*)0x6000000046ed = 0x0;
    *(uint8_t*)0x6000000046ec = 0x0;
    *(uint8_t*)0x6000000046eb = 0x0;
    *(uint8_t*)0x6000000046ea = 0x0;
    *(uint8_t*)0x6000000046e9 = 0x0;
    *(uint8_t*)0x6000000046e8 = 0x0;
    *(uint8_t*)0x6000000046e7 = 0x0;
    *(uint8_t*)0x6000000046e6 = 0x0;
    *(uint8_t*)0x6000000046e5 = 0x0;
    *(uint8_t*)0x6000000046e4 = 0x0;
    *(uint8_t*)0x6000000046e3 = 0x0;
    *(uint8_t*)0x6000000046e2 = 0x0;
    *(uint8_t*)0x6000000046e1 = 0x0;
    *(uint128_t*)0x6000000046e0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x6000000046ff = 0x0;
    *(uint8_t*)0x6000000046fe = 0x0;
    *(uint8_t*)0x6000000046fd = 0x0;
    *(uint8_t*)0x6000000046fc = 0x0;
    *(uint8_t*)0x6000000046fb = 0x0;
    *(uint8_t*)0x6000000046fa = 0x0;
    *(uint8_t*)0x6000000046f9 = 0x0;
    *(uint8_t*)0x6000000046f8 = 0x0;
    *(uint8_t*)0x6000000046f7 = 0x0;
    *(uint8_t*)0x6000000046f6 = 0x0;
    *(uint8_t*)0x6000000046f5 = 0x0;
    *(uint8_t*)0x6000000046f4 = 0x0;
    *(uint8_t*)0x6000000046f3 = 0x0;
    *(uint8_t*)0x6000000046f2 = 0x0;
    *(uint8_t*)0x6000000046f1 = 0x0;
    *(uint128_t*)0x6000000046f0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000470f = 0x0;
    *(uint8_t*)0x60000000470e = 0x0;
    *(uint8_t*)0x60000000470d = 0x0;
    *(uint8_t*)0x60000000470c = 0x0;
    *(uint8_t*)0x60000000470b = 0x0;
    *(uint8_t*)0x60000000470a = 0x0;
    *(uint8_t*)0x600000004709 = 0x0;
    *(uint8_t*)0x600000004708 = 0x0;
    *(uint8_t*)0x600000004707 = 0x0;
    *(uint8_t*)0x600000004706 = 0x0;
    *(uint8_t*)0x600000004705 = 0x0;
    *(uint8_t*)0x600000004704 = 0x0;
    *(uint8_t*)0x600000004703 = 0x0;
    *(uint8_t*)0x600000004702 = 0x0;
    *(uint8_t*)0x600000004701 = 0x0;
    *(uint128_t*)0x600000004700 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000471f = 0x0;
    *(uint8_t*)0x60000000471e = 0x0;
    *(uint8_t*)0x60000000471d = 0x0;
    *(uint8_t*)0x60000000471c = 0x0;
    *(uint8_t*)0x60000000471b = 0x0;
    *(uint8_t*)0x60000000471a = 0x0;
    *(uint8_t*)0x600000004719 = 0x0;
    *(uint8_t*)0x600000004718 = 0x0;
    *(uint8_t*)0x600000004717 = 0x0;
    *(uint8_t*)0x600000004716 = 0x0;
    *(uint8_t*)0x600000004715 = 0x0;
    *(uint8_t*)0x600000004714 = 0x0;
    *(uint8_t*)0x600000004713 = 0x0;
    *(uint8_t*)0x600000004712 = 0x0;
    *(uint8_t*)0x600000004711 = 0x0;
    *(uint128_t*)0x600000004710 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000472f = 0x0;
    *(uint8_t*)0x60000000472e = 0x0;
    *(uint8_t*)0x60000000472d = 0x0;
    *(uint8_t*)0x60000000472c = 0x0;
    *(uint8_t*)0x60000000472b = 0x0;
    *(uint8_t*)0x60000000472a = 0x0;
    *(uint8_t*)0x600000004729 = 0x0;
    *(uint8_t*)0x600000004728 = 0x0;
    *(uint8_t*)0x600000004727 = 0x0;
    *(uint8_t*)0x600000004726 = 0x0;
    *(uint8_t*)0x600000004725 = 0x0;
    *(uint8_t*)0x600000004724 = 0x0;
    *(uint8_t*)0x600000004723 = 0x0;
    *(uint8_t*)0x600000004722 = 0x0;
    *(uint8_t*)0x600000004721 = 0x0;
    *(uint128_t*)0x600000004720 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000473f = 0x0;
    *(uint8_t*)0x60000000473e = 0x0;
    *(uint8_t*)0x60000000473d = 0x0;
    *(uint8_t*)0x60000000473c = 0x0;
    *(uint8_t*)0x60000000473b = 0x0;
    *(uint8_t*)0x60000000473a = 0x0;
    *(uint8_t*)0x600000004739 = 0x0;
    *(uint8_t*)0x600000004738 = 0x0;
    *(uint8_t*)0x600000004737 = 0x0;
    *(uint8_t*)0x600000004736 = 0x0;
    *(uint8_t*)0x600000004735 = 0x0;
    *(uint8_t*)0x600000004734 = 0x0;
    *(uint8_t*)0x600000004733 = 0x0;
    *(uint8_t*)0x600000004732 = 0x0;
    *(uint8_t*)0x600000004731 = 0x0;
    *(uint128_t*)0x600000004730 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x60000000474f = 0x0;
    *(uint8_t*)0x60000000474e = 0x0;
    *(uint8_t*)0x60000000474d = 0x0;
    *(uint8_t*)0x60000000474c = 0x0;
    *(uint8_t*)0x60000000474b = 0x0;
    *(uint8_t*)0x60000000474a = 0x0;
    *(uint8_t*)0x600000004749 = 0x0;
    *(uint8_t*)0x600000004748 = 0x0;
    *(uint8_t*)0x600000004747 = 0x0;
    *(uint8_t*)0x600000004746 = 0x0;
    *(uint8_t*)0x600000004745 = 0x0;
    *(uint8_t*)0x600000004744 = 0x0;
    *(uint8_t*)0x600000004743 = 0x0;
    *(uint8_t*)0x600000004742 = 0x0;
    *(uint8_t*)0x600000004741 = 0x0;
    *(uint128_t*)0x600000004740 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990a0d0;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x60000000475f = 0x0;
    *(uint8_t*)0x60000000475e = 0x0;
    *(uint8_t*)0x60000000475d = 0x0;
    *(uint8_t*)0x60000000475c = 0x0;
    *(uint8_t*)0x60000000475b = 0x0;
    *(uint8_t*)0x60000000475a = 0x0;
    *(uint8_t*)0x600000004759 = 0x0;
    *(uint8_t*)0x600000004758 = 0x0;
    *(uint8_t*)0x600000004757 = 0x0;
    *(uint8_t*)0x600000004756 = 0x0;
    *(uint8_t*)0x600000004755 = 0x0;
    *(uint8_t*)0x600000004754 = 0x0;
    *(uint8_t*)0x600000004753 = 0x0;
    *(uint8_t*)0x600000004752 = 0x0;
    *(uint8_t*)0x600000004751 = 0x0;
    *(uint128_t*)0x600000004750 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x60000000476f = 0x0;
    *(uint8_t*)0x60000000476e = 0x0;
    *(uint8_t*)0x60000000476d = 0x0;
    *(uint8_t*)0x60000000476c = 0x0;
    *(uint8_t*)0x60000000476b = 0x0;
    *(uint8_t*)0x60000000476a = 0x0;
    *(uint8_t*)0x600000004769 = 0x0;
    *(uint8_t*)0x600000004768 = 0x0;
    *(uint8_t*)0x600000004767 = 0x0;
    *(uint8_t*)0x600000004766 = 0x0;
    *(uint8_t*)0x600000004765 = 0x0;
    *(uint8_t*)0x600000004764 = 0x0;
    *(uint8_t*)0x600000004763 = 0x0;
    *(uint8_t*)0x600000004762 = 0x0;
    *(uint8_t*)0x600000004761 = 0x0;
    *(uint128_t*)0x600000004760 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x60000000477f = 0x0;
    *(uint8_t*)0x60000000477e = 0x0;
    *(uint8_t*)0x60000000477d = 0x0;
    *(uint8_t*)0x60000000477c = 0x0;
    *(uint8_t*)0x60000000477b = 0x0;
    *(uint8_t*)0x60000000477a = 0x0;
    *(uint8_t*)0x600000004779 = 0x0;
    *(uint8_t*)0x600000004778 = 0x0;
    *(uint8_t*)0x600000004777 = 0x0;
    *(uint8_t*)0x600000004776 = 0x0;
    *(uint8_t*)0x600000004775 = 0x0;
    *(uint8_t*)0x600000004774 = 0x0;
    *(uint8_t*)0x600000004773 = 0x0;
    *(uint8_t*)0x600000004772 = 0x0;
    *(uint8_t*)0x600000004771 = 0x0;
    *(uint128_t*)0x600000004770 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000478f = 0x0;
    *(uint8_t*)0x60000000478e = 0x0;
    *(uint8_t*)0x60000000478d = 0x0;
    *(uint8_t*)0x60000000478c = 0x0;
    *(uint8_t*)0x60000000478b = 0x0;
    *(uint8_t*)0x60000000478a = 0x0;
    *(uint8_t*)0x600000004789 = 0x0;
    *(uint8_t*)0x600000004788 = 0x0;
    *(uint8_t*)0x600000004787 = 0x0;
    *(uint8_t*)0x600000004786 = 0x0;
    *(uint8_t*)0x600000004785 = 0x0;
    *(uint8_t*)0x600000004784 = 0x0;
    *(uint8_t*)0x600000004783 = 0x0;
    *(uint8_t*)0x600000004782 = 0x0;
    *(uint8_t*)0x600000004781 = 0x0;
    *(uint128_t*)0x600000004780 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000479f = 0x0;
    *(uint8_t*)0x60000000479e = 0x0;
    *(uint8_t*)0x60000000479d = 0x0;
    *(uint8_t*)0x60000000479c = 0x0;
    *(uint8_t*)0x60000000479b = 0x0;
    *(uint8_t*)0x60000000479a = 0x0;
    *(uint8_t*)0x600000004799 = 0x0;
    *(uint8_t*)0x600000004798 = 0x0;
    *(uint8_t*)0x600000004797 = 0x0;
    *(uint8_t*)0x600000004796 = 0x0;
    *(uint8_t*)0x600000004795 = 0x0;
    *(uint8_t*)0x600000004794 = 0x0;
    *(uint8_t*)0x600000004793 = 0x0;
    *(uint8_t*)0x600000004792 = 0x0;
    *(uint8_t*)0x600000004791 = 0x0;
    *(uint128_t*)0x600000004790 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x6000000047af = 0x0;
    *(uint8_t*)0x6000000047ae = 0x0;
    *(uint8_t*)0x6000000047ad = 0x0;
    *(uint8_t*)0x6000000047ac = 0x0;
    *(uint8_t*)0x6000000047ab = 0x0;
    *(uint8_t*)0x6000000047aa = 0x0;
    *(uint8_t*)0x6000000047a9 = 0x0;
    *(uint8_t*)0x6000000047a8 = 0x0;
    *(uint8_t*)0x6000000047a7 = 0x0;
    *(uint8_t*)0x6000000047a6 = 0x0;
    *(uint8_t*)0x6000000047a5 = 0x0;
    *(uint8_t*)0x6000000047a4 = 0x0;
    *(uint8_t*)0x6000000047a3 = 0x0;
    *(uint8_t*)0x6000000047a2 = 0x0;
    *(uint8_t*)0x6000000047a1 = 0x0;
    *(uint128_t*)0x6000000047a0 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x6000000047bf = 0x0;
    *(uint8_t*)0x6000000047be = 0x0;
    *(uint8_t*)0x6000000047bd = 0x0;
    *(uint8_t*)0x6000000047bc = 0x0;
    *(uint8_t*)0x6000000047bb = 0x0;
    *(uint8_t*)0x6000000047ba = 0x0;
    *(uint8_t*)0x6000000047b9 = 0x0;
    *(uint8_t*)0x6000000047b8 = 0x0;
    *(uint8_t*)0x6000000047b7 = 0x0;
    *(uint8_t*)0x6000000047b6 = 0x0;
    *(uint8_t*)0x6000000047b5 = 0x0;
    *(uint8_t*)0x6000000047b4 = 0x0;
    *(uint8_t*)0x6000000047b3 = 0x0;
    *(uint8_t*)0x6000000047b2 = 0x0;
    *(uint8_t*)0x6000000047b1 = 0x0;
    *(uint128_t*)0x6000000047b0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x6000000047cf = 0x0;
    *(uint8_t*)0x6000000047ce = 0x0;
    *(uint8_t*)0x6000000047cd = 0x0;
    *(uint8_t*)0x6000000047cc = 0x0;
    *(uint8_t*)0x6000000047cb = 0x0;
    *(uint8_t*)0x6000000047ca = 0x0;
    *(uint8_t*)0x6000000047c9 = 0x0;
    *(uint8_t*)0x6000000047c8 = 0x0;
    *(uint8_t*)0x6000000047c7 = 0x0;
    *(uint8_t*)0x6000000047c6 = 0x0;
    *(uint8_t*)0x6000000047c5 = 0x0;
    *(uint8_t*)0x6000000047c4 = 0x0;
    *(uint8_t*)0x6000000047c3 = 0x0;
    *(uint8_t*)0x6000000047c2 = 0x0;
    *(uint8_t*)0x6000000047c1 = 0x0;
    *(uint128_t*)0x6000000047c0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a219990a050;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x6000000047df = 0x0;
    *(uint8_t*)0x6000000047de = 0x0;
    *(uint8_t*)0x6000000047dd = 0x0;
    *(uint8_t*)0x6000000047dc = 0x0;
    *(uint8_t*)0x6000000047db = 0x0;
    *(uint8_t*)0x6000000047da = 0x0;
    *(uint8_t*)0x6000000047d9 = 0x0;
    *(uint8_t*)0x6000000047d8 = 0x0;
    *(uint8_t*)0x6000000047d7 = 0x0;
    *(uint8_t*)0x6000000047d6 = 0x0;
    *(uint8_t*)0x6000000047d5 = 0x0;
    *(uint8_t*)0x6000000047d4 = 0x0;
    *(uint8_t*)0x6000000047d3 = 0x0;
    *(uint8_t*)0x6000000047d2 = 0x0;
    *(uint8_t*)0x6000000047d1 = 0x0;
    *(uint128_t*)0x6000000047d0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x6000000047ef = 0x0;
    *(uint8_t*)0x6000000047ee = 0x0;
    *(uint8_t*)0x6000000047ed = 0x0;
    *(uint8_t*)0x6000000047ec = 0x0;
    *(uint8_t*)0x6000000047eb = 0x0;
    *(uint8_t*)0x6000000047ea = 0x0;
    *(uint8_t*)0x6000000047e9 = 0x0;
    *(uint8_t*)0x6000000047e8 = 0x0;
    *(uint8_t*)0x6000000047e7 = 0x0;
    *(uint8_t*)0x6000000047e6 = 0x0;
    *(uint8_t*)0x6000000047e5 = 0x0;
    *(uint8_t*)0x6000000047e4 = 0x0;
    *(uint8_t*)0x6000000047e3 = 0x0;
    *(uint8_t*)0x6000000047e2 = 0x0;
    *(uint8_t*)0x6000000047e1 = 0x0;
    *(uint128_t*)0x6000000047e0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x6000000047ff = 0x0;
    *(uint8_t*)0x6000000047fe = 0x0;
    *(uint8_t*)0x6000000047fd = 0x0;
    *(uint8_t*)0x6000000047fc = 0x0;
    *(uint8_t*)0x6000000047fb = 0x0;
    *(uint8_t*)0x6000000047fa = 0x0;
    *(uint8_t*)0x6000000047f9 = 0x0;
    *(uint8_t*)0x6000000047f8 = 0x0;
    *(uint8_t*)0x6000000047f7 = 0x0;
    *(uint8_t*)0x6000000047f6 = 0x0;
    *(uint8_t*)0x6000000047f5 = 0x0;
    *(uint8_t*)0x6000000047f4 = 0x0;
    *(uint8_t*)0x6000000047f3 = 0x0;
    *(uint8_t*)0x6000000047f2 = 0x0;
    *(uint8_t*)0x6000000047f1 = 0x0;
    *(uint128_t*)0x6000000047f0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000480f = 0x0;
    *(uint8_t*)0x60000000480e = 0x0;
    *(uint8_t*)0x60000000480d = 0x0;
    *(uint8_t*)0x60000000480c = 0x0;
    *(uint8_t*)0x60000000480b = 0x0;
    *(uint8_t*)0x60000000480a = 0x0;
    *(uint8_t*)0x600000004809 = 0x0;
    *(uint8_t*)0x600000004808 = 0x0;
    *(uint8_t*)0x600000004807 = 0x0;
    *(uint8_t*)0x600000004806 = 0x0;
    *(uint8_t*)0x600000004805 = 0x0;
    *(uint8_t*)0x600000004804 = 0x0;
    *(uint8_t*)0x600000004803 = 0x0;
    *(uint8_t*)0x600000004802 = 0x0;
    *(uint8_t*)0x600000004801 = 0x0;
    *(uint128_t*)0x600000004800 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000481f = 0x0;
    *(uint8_t*)0x60000000481e = 0x0;
    *(uint8_t*)0x60000000481d = 0x0;
    *(uint8_t*)0x60000000481c = 0x0;
    *(uint8_t*)0x60000000481b = 0x0;
    *(uint8_t*)0x60000000481a = 0x0;
    *(uint8_t*)0x600000004819 = 0x0;
    *(uint8_t*)0x600000004818 = 0x0;
    *(uint8_t*)0x600000004817 = 0x0;
    *(uint8_t*)0x600000004816 = 0x0;
    *(uint8_t*)0x600000004815 = 0x0;
    *(uint8_t*)0x600000004814 = 0x0;
    *(uint8_t*)0x600000004813 = 0x0;
    *(uint8_t*)0x600000004812 = 0x0;
    *(uint8_t*)0x600000004811 = 0x0;
    *(uint128_t*)0x600000004810 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000482f = 0x0;
    *(uint8_t*)0x60000000482e = 0x0;
    *(uint8_t*)0x60000000482d = 0x0;
    *(uint8_t*)0x60000000482c = 0x0;
    *(uint8_t*)0x60000000482b = 0x0;
    *(uint8_t*)0x60000000482a = 0x0;
    *(uint8_t*)0x600000004829 = 0x0;
    *(uint8_t*)0x600000004828 = 0x0;
    *(uint8_t*)0x600000004827 = 0x0;
    *(uint8_t*)0x600000004826 = 0x0;
    *(uint8_t*)0x600000004825 = 0x0;
    *(uint8_t*)0x600000004824 = 0x0;
    *(uint8_t*)0x600000004823 = 0x0;
    *(uint8_t*)0x600000004822 = 0x0;
    *(uint8_t*)0x600000004821 = 0x0;
    *(uint128_t*)0x600000004820 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000483f = 0x0;
    *(uint8_t*)0x60000000483e = 0x0;
    *(uint8_t*)0x60000000483d = 0x0;
    *(uint8_t*)0x60000000483c = 0x0;
    *(uint8_t*)0x60000000483b = 0x0;
    *(uint8_t*)0x60000000483a = 0x0;
    *(uint8_t*)0x600000004839 = 0x0;
    *(uint8_t*)0x600000004838 = 0x0;
    *(uint8_t*)0x600000004837 = 0x0;
    *(uint8_t*)0x600000004836 = 0x0;
    *(uint8_t*)0x600000004835 = 0x0;
    *(uint8_t*)0x600000004834 = 0x0;
    *(uint8_t*)0x600000004833 = 0x0;
    *(uint8_t*)0x600000004832 = 0x0;
    *(uint8_t*)0x600000004831 = 0x0;
    *(uint128_t*)0x600000004830 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x60000000484f = 0x0;
    *(uint8_t*)0x60000000484e = 0x0;
    *(uint8_t*)0x60000000484d = 0x0;
    *(uint8_t*)0x60000000484c = 0x0;
    *(uint8_t*)0x60000000484b = 0x0;
    *(uint8_t*)0x60000000484a = 0x0;
    *(uint8_t*)0x600000004849 = 0x0;
    *(uint8_t*)0x600000004848 = 0x0;
    *(uint8_t*)0x600000004847 = 0x0;
    *(uint8_t*)0x600000004846 = 0x0;
    *(uint8_t*)0x600000004845 = 0x0;
    *(uint8_t*)0x600000004844 = 0x0;
    *(uint8_t*)0x600000004843 = 0x0;
    *(uint8_t*)0x600000004842 = 0x0;
    *(uint8_t*)0x600000004841 = 0x0;
    *(uint128_t*)0x600000004840 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a2199909fd0;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x60000000485f = 0x0;
    *(uint8_t*)0x60000000485e = 0x0;
    *(uint8_t*)0x60000000485d = 0x0;
    *(uint8_t*)0x60000000485c = 0x0;
    *(uint8_t*)0x60000000485b = 0x0;
    *(uint8_t*)0x60000000485a = 0x0;
    *(uint8_t*)0x600000004859 = 0x0;
    *(uint8_t*)0x600000004858 = 0x0;
    *(uint8_t*)0x600000004857 = 0x0;
    *(uint8_t*)0x600000004856 = 0x0;
    *(uint8_t*)0x600000004855 = 0x0;
    *(uint8_t*)0x600000004854 = 0x0;
    *(uint8_t*)0x600000004853 = 0x0;
    *(uint8_t*)0x600000004852 = 0x0;
    *(uint8_t*)0x600000004851 = 0x0;
    *(uint128_t*)0x600000004850 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x60000000486f = 0x0;
    *(uint8_t*)0x60000000486e = 0x0;
    *(uint8_t*)0x60000000486d = 0x0;
    *(uint8_t*)0x60000000486c = 0x0;
    *(uint8_t*)0x60000000486b = 0x0;
    *(uint8_t*)0x60000000486a = 0x0;
    *(uint8_t*)0x600000004869 = 0x0;
    *(uint8_t*)0x600000004868 = 0x0;
    *(uint8_t*)0x600000004867 = 0x0;
    *(uint8_t*)0x600000004866 = 0x0;
    *(uint8_t*)0x600000004865 = 0x0;
    *(uint8_t*)0x600000004864 = 0x0;
    *(uint8_t*)0x600000004863 = 0x0;
    *(uint8_t*)0x600000004862 = 0x0;
    *(uint8_t*)0x600000004861 = 0x0;
    *(uint128_t*)0x600000004860 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x60000000487f = 0x0;
    *(uint8_t*)0x60000000487e = 0x0;
    *(uint8_t*)0x60000000487d = 0x0;
    *(uint8_t*)0x60000000487c = 0x0;
    *(uint8_t*)0x60000000487b = 0x0;
    *(uint8_t*)0x60000000487a = 0x0;
    *(uint8_t*)0x600000004879 = 0x0;
    *(uint8_t*)0x600000004878 = 0x0;
    *(uint8_t*)0x600000004877 = 0x0;
    *(uint8_t*)0x600000004876 = 0x0;
    *(uint8_t*)0x600000004875 = 0x0;
    *(uint8_t*)0x600000004874 = 0x0;
    *(uint8_t*)0x600000004873 = 0x0;
    *(uint8_t*)0x600000004872 = 0x0;
    *(uint8_t*)0x600000004871 = 0x0;
    *(uint128_t*)0x600000004870 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000488f = 0x0;
    *(uint8_t*)0x60000000488e = 0x0;
    *(uint8_t*)0x60000000488d = 0x0;
    *(uint8_t*)0x60000000488c = 0x0;
    *(uint8_t*)0x60000000488b = 0x0;
    *(uint8_t*)0x60000000488a = 0x0;
    *(uint8_t*)0x600000004889 = 0x0;
    *(uint8_t*)0x600000004888 = 0x0;
    *(uint8_t*)0x600000004887 = 0x0;
    *(uint8_t*)0x600000004886 = 0x0;
    *(uint8_t*)0x600000004885 = 0x0;
    *(uint8_t*)0x600000004884 = 0x0;
    *(uint8_t*)0x600000004883 = 0x0;
    *(uint8_t*)0x600000004882 = 0x0;
    *(uint8_t*)0x600000004881 = 0x0;
    *(uint128_t*)0x600000004880 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000489f = 0x0;
    *(uint8_t*)0x60000000489e = 0x0;
    *(uint8_t*)0x60000000489d = 0x0;
    *(uint8_t*)0x60000000489c = 0x0;
    *(uint8_t*)0x60000000489b = 0x0;
    *(uint8_t*)0x60000000489a = 0x0;
    *(uint8_t*)0x600000004899 = 0x0;
    *(uint8_t*)0x600000004898 = 0x0;
    *(uint8_t*)0x600000004897 = 0x0;
    *(uint8_t*)0x600000004896 = 0x0;
    *(uint8_t*)0x600000004895 = 0x0;
    *(uint8_t*)0x600000004894 = 0x0;
    *(uint8_t*)0x600000004893 = 0x0;
    *(uint8_t*)0x600000004892 = 0x0;
    *(uint8_t*)0x600000004891 = 0x0;
    *(uint128_t*)0x600000004890 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x6000000048af = 0x0;
    *(uint8_t*)0x6000000048ae = 0x0;
    *(uint8_t*)0x6000000048ad = 0x0;
    *(uint8_t*)0x6000000048ac = 0x0;
    *(uint8_t*)0x6000000048ab = 0x0;
    *(uint8_t*)0x6000000048aa = 0x0;
    *(uint8_t*)0x6000000048a9 = 0x0;
    *(uint8_t*)0x6000000048a8 = 0x0;
    *(uint8_t*)0x6000000048a7 = 0x0;
    *(uint8_t*)0x6000000048a6 = 0x0;
    *(uint8_t*)0x6000000048a5 = 0x0;
    *(uint8_t*)0x6000000048a4 = 0x0;
    *(uint8_t*)0x6000000048a3 = 0x0;
    *(uint8_t*)0x6000000048a2 = 0x0;
    *(uint8_t*)0x6000000048a1 = 0x0;
    *(uint128_t*)0x6000000048a0 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x6000000048bf = 0x0;
    *(uint8_t*)0x6000000048be = 0x0;
    *(uint8_t*)0x6000000048bd = 0x0;
    *(uint8_t*)0x6000000048bc = 0x0;
    *(uint8_t*)0x6000000048bb = 0x0;
    *(uint8_t*)0x6000000048ba = 0x0;
    *(uint8_t*)0x6000000048b9 = 0x0;
    *(uint8_t*)0x6000000048b8 = 0x0;
    *(uint8_t*)0x6000000048b7 = 0x0;
    *(uint8_t*)0x6000000048b6 = 0x0;
    *(uint8_t*)0x6000000048b5 = 0x0;
    *(uint8_t*)0x6000000048b4 = 0x0;
    *(uint8_t*)0x6000000048b3 = 0x0;
    *(uint8_t*)0x6000000048b2 = 0x0;
    *(uint8_t*)0x6000000048b1 = 0x0;
    *(uint128_t*)0x6000000048b0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x6000000048cf = 0x0;
    *(uint8_t*)0x6000000048ce = 0x0;
    *(uint8_t*)0x6000000048cd = 0x0;
    *(uint8_t*)0x6000000048cc = 0x0;
    *(uint8_t*)0x6000000048cb = 0x0;
    *(uint8_t*)0x6000000048ca = 0x0;
    *(uint8_t*)0x6000000048c9 = 0x0;
    *(uint8_t*)0x6000000048c8 = 0x0;
    *(uint8_t*)0x6000000048c7 = 0x0;
    *(uint8_t*)0x6000000048c6 = 0x0;
    *(uint8_t*)0x6000000048c5 = 0x0;
    *(uint8_t*)0x6000000048c4 = 0x0;
    *(uint8_t*)0x6000000048c3 = 0x0;
    *(uint8_t*)0x6000000048c2 = 0x0;
    *(uint8_t*)0x6000000048c1 = 0x0;
    *(uint128_t*)0x6000000048c0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a2199909f50;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x6000000048df = 0x0;
    *(uint8_t*)0x6000000048de = 0x0;
    *(uint8_t*)0x6000000048dd = 0x0;
    *(uint8_t*)0x6000000048dc = 0x0;
    *(uint8_t*)0x6000000048db = 0x0;
    *(uint8_t*)0x6000000048da = 0x0;
    *(uint8_t*)0x6000000048d9 = 0x0;
    *(uint8_t*)0x6000000048d8 = 0x0;
    *(uint8_t*)0x6000000048d7 = 0x0;
    *(uint8_t*)0x6000000048d6 = 0x0;
    *(uint8_t*)0x6000000048d5 = 0x0;
    *(uint8_t*)0x6000000048d4 = 0x0;
    *(uint8_t*)0x6000000048d3 = 0x0;
    *(uint8_t*)0x6000000048d2 = 0x0;
    *(uint8_t*)0x6000000048d1 = 0x0;
    *(uint128_t*)0x6000000048d0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x6000000048ef = 0x0;
    *(uint8_t*)0x6000000048ee = 0x0;
    *(uint8_t*)0x6000000048ed = 0x0;
    *(uint8_t*)0x6000000048ec = 0x0;
    *(uint8_t*)0x6000000048eb = 0x0;
    *(uint8_t*)0x6000000048ea = 0x0;
    *(uint8_t*)0x6000000048e9 = 0x0;
    *(uint8_t*)0x6000000048e8 = 0x0;
    *(uint8_t*)0x6000000048e7 = 0x0;
    *(uint8_t*)0x6000000048e6 = 0x0;
    *(uint8_t*)0x6000000048e5 = 0x0;
    *(uint8_t*)0x6000000048e4 = 0x0;
    *(uint8_t*)0x6000000048e3 = 0x0;
    *(uint8_t*)0x6000000048e2 = 0x0;
    *(uint8_t*)0x6000000048e1 = 0x0;
    *(uint128_t*)0x6000000048e0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x6000000048ff = 0x0;
    *(uint8_t*)0x6000000048fe = 0x0;
    *(uint8_t*)0x6000000048fd = 0x0;
    *(uint8_t*)0x6000000048fc = 0x0;
    *(uint8_t*)0x6000000048fb = 0x0;
    *(uint8_t*)0x6000000048fa = 0x0;
    *(uint8_t*)0x6000000048f9 = 0x0;
    *(uint8_t*)0x6000000048f8 = 0x0;
    *(uint8_t*)0x6000000048f7 = 0x0;
    *(uint8_t*)0x6000000048f6 = 0x0;
    *(uint8_t*)0x6000000048f5 = 0x0;
    *(uint8_t*)0x6000000048f4 = 0x0;
    *(uint8_t*)0x6000000048f3 = 0x0;
    *(uint8_t*)0x6000000048f2 = 0x0;
    *(uint8_t*)0x6000000048f1 = 0x0;
    *(uint128_t*)0x6000000048f0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000490f = 0x0;
    *(uint8_t*)0x60000000490e = 0x0;
    *(uint8_t*)0x60000000490d = 0x0;
    *(uint8_t*)0x60000000490c = 0x0;
    *(uint8_t*)0x60000000490b = 0x0;
    *(uint8_t*)0x60000000490a = 0x0;
    *(uint8_t*)0x600000004909 = 0x0;
    *(uint8_t*)0x600000004908 = 0x0;
    *(uint8_t*)0x600000004907 = 0x0;
    *(uint8_t*)0x600000004906 = 0x0;
    *(uint8_t*)0x600000004905 = 0x0;
    *(uint8_t*)0x600000004904 = 0x0;
    *(uint8_t*)0x600000004903 = 0x0;
    *(uint8_t*)0x600000004902 = 0x0;
    *(uint8_t*)0x600000004901 = 0x0;
    *(uint128_t*)0x600000004900 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000491f = 0x0;
    *(uint8_t*)0x60000000491e = 0x0;
    *(uint8_t*)0x60000000491d = 0x0;
    *(uint8_t*)0x60000000491c = 0x0;
    *(uint8_t*)0x60000000491b = 0x0;
    *(uint8_t*)0x60000000491a = 0x0;
    *(uint8_t*)0x600000004919 = 0x0;
    *(uint8_t*)0x600000004918 = 0x0;
    *(uint8_t*)0x600000004917 = 0x0;
    *(uint8_t*)0x600000004916 = 0x0;
    *(uint8_t*)0x600000004915 = 0x0;
    *(uint8_t*)0x600000004914 = 0x0;
    *(uint8_t*)0x600000004913 = 0x0;
    *(uint8_t*)0x600000004912 = 0x0;
    *(uint8_t*)0x600000004911 = 0x0;
    *(uint128_t*)0x600000004910 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x60000000492f = 0x0;
    *(uint8_t*)0x60000000492e = 0x0;
    *(uint8_t*)0x60000000492d = 0x0;
    *(uint8_t*)0x60000000492c = 0x0;
    *(uint8_t*)0x60000000492b = 0x0;
    *(uint8_t*)0x60000000492a = 0x0;
    *(uint8_t*)0x600000004929 = 0x0;
    *(uint8_t*)0x600000004928 = 0x0;
    *(uint8_t*)0x600000004927 = 0x0;
    *(uint8_t*)0x600000004926 = 0x0;
    *(uint8_t*)0x600000004925 = 0x0;
    *(uint8_t*)0x600000004924 = 0x0;
    *(uint8_t*)0x600000004923 = 0x0;
    *(uint8_t*)0x600000004922 = 0x0;
    *(uint8_t*)0x600000004921 = 0x0;
    *(uint128_t*)0x600000004920 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x60000000493f = 0x0;
    *(uint8_t*)0x60000000493e = 0x0;
    *(uint8_t*)0x60000000493d = 0x0;
    *(uint8_t*)0x60000000493c = 0x0;
    *(uint8_t*)0x60000000493b = 0x0;
    *(uint8_t*)0x60000000493a = 0x0;
    *(uint8_t*)0x600000004939 = 0x0;
    *(uint8_t*)0x600000004938 = 0x0;
    *(uint8_t*)0x600000004937 = 0x0;
    *(uint8_t*)0x600000004936 = 0x0;
    *(uint8_t*)0x600000004935 = 0x0;
    *(uint8_t*)0x600000004934 = 0x0;
    *(uint8_t*)0x600000004933 = 0x0;
    *(uint8_t*)0x600000004932 = 0x0;
    *(uint8_t*)0x600000004931 = 0x0;
    *(uint128_t*)0x600000004930 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x60000000494f = 0x0;
    *(uint8_t*)0x60000000494e = 0x0;
    *(uint8_t*)0x60000000494d = 0x0;
    *(uint8_t*)0x60000000494c = 0x0;
    *(uint8_t*)0x60000000494b = 0x0;
    *(uint8_t*)0x60000000494a = 0x0;
    *(uint8_t*)0x600000004949 = 0x0;
    *(uint8_t*)0x600000004948 = 0x0;
    *(uint8_t*)0x600000004947 = 0x0;
    *(uint8_t*)0x600000004946 = 0x0;
    *(uint8_t*)0x600000004945 = 0x0;
    *(uint8_t*)0x600000004944 = 0x0;
    *(uint8_t*)0x600000004943 = 0x0;
    *(uint8_t*)0x600000004942 = 0x0;
    *(uint8_t*)0x600000004941 = 0x0;
    *(uint128_t*)0x600000004940 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a2199909ed0;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x60000000495f = 0x0;
    *(uint8_t*)0x60000000495e = 0x0;
    *(uint8_t*)0x60000000495d = 0x0;
    *(uint8_t*)0x60000000495c = 0x0;
    *(uint8_t*)0x60000000495b = 0x0;
    *(uint8_t*)0x60000000495a = 0x0;
    *(uint8_t*)0x600000004959 = 0x0;
    *(uint8_t*)0x600000004958 = 0x0;
    *(uint8_t*)0x600000004957 = 0x0;
    *(uint8_t*)0x600000004956 = 0x0;
    *(uint8_t*)0x600000004955 = 0x0;
    *(uint8_t*)0x600000004954 = 0x0;
    *(uint8_t*)0x600000004953 = 0x0;
    *(uint8_t*)0x600000004952 = 0x0;
    *(uint8_t*)0x600000004951 = 0x0;
    *(uint128_t*)0x600000004950 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x60000000496f = 0x0;
    *(uint8_t*)0x60000000496e = 0x0;
    *(uint8_t*)0x60000000496d = 0x0;
    *(uint8_t*)0x60000000496c = 0x0;
    *(uint8_t*)0x60000000496b = 0x0;
    *(uint8_t*)0x60000000496a = 0x0;
    *(uint8_t*)0x600000004969 = 0x0;
    *(uint8_t*)0x600000004968 = 0x0;
    *(uint8_t*)0x600000004967 = 0x0;
    *(uint8_t*)0x600000004966 = 0x0;
    *(uint8_t*)0x600000004965 = 0x0;
    *(uint8_t*)0x600000004964 = 0x0;
    *(uint8_t*)0x600000004963 = 0x0;
    *(uint8_t*)0x600000004962 = 0x0;
    *(uint8_t*)0x600000004961 = 0x0;
    *(uint128_t*)0x600000004960 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x60000000497f = 0x0;
    *(uint8_t*)0x60000000497e = 0x0;
    *(uint8_t*)0x60000000497d = 0x0;
    *(uint8_t*)0x60000000497c = 0x0;
    *(uint8_t*)0x60000000497b = 0x0;
    *(uint8_t*)0x60000000497a = 0x0;
    *(uint8_t*)0x600000004979 = 0x0;
    *(uint8_t*)0x600000004978 = 0x0;
    *(uint8_t*)0x600000004977 = 0x0;
    *(uint8_t*)0x600000004976 = 0x0;
    *(uint8_t*)0x600000004975 = 0x0;
    *(uint8_t*)0x600000004974 = 0x0;
    *(uint8_t*)0x600000004973 = 0x0;
    *(uint8_t*)0x600000004972 = 0x0;
    *(uint8_t*)0x600000004971 = 0x0;
    *(uint128_t*)0x600000004970 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x60000000498f = 0x0;
    *(uint8_t*)0x60000000498e = 0x0;
    *(uint8_t*)0x60000000498d = 0x0;
    *(uint8_t*)0x60000000498c = 0x0;
    *(uint8_t*)0x60000000498b = 0x0;
    *(uint8_t*)0x60000000498a = 0x0;
    *(uint8_t*)0x600000004989 = 0x0;
    *(uint8_t*)0x600000004988 = 0x0;
    *(uint8_t*)0x600000004987 = 0x0;
    *(uint8_t*)0x600000004986 = 0x0;
    *(uint8_t*)0x600000004985 = 0x0;
    *(uint8_t*)0x600000004984 = 0x0;
    *(uint8_t*)0x600000004983 = 0x0;
    *(uint8_t*)0x600000004982 = 0x0;
    *(uint8_t*)0x600000004981 = 0x0;
    *(uint128_t*)0x600000004980 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x60000000499f = 0x0;
    *(uint8_t*)0x60000000499e = 0x0;
    *(uint8_t*)0x60000000499d = 0x0;
    *(uint8_t*)0x60000000499c = 0x0;
    *(uint8_t*)0x60000000499b = 0x0;
    *(uint8_t*)0x60000000499a = 0x0;
    *(uint8_t*)0x600000004999 = 0x0;
    *(uint8_t*)0x600000004998 = 0x0;
    *(uint8_t*)0x600000004997 = 0x0;
    *(uint8_t*)0x600000004996 = 0x0;
    *(uint8_t*)0x600000004995 = 0x0;
    *(uint8_t*)0x600000004994 = 0x0;
    *(uint8_t*)0x600000004993 = 0x0;
    *(uint8_t*)0x600000004992 = 0x0;
    *(uint8_t*)0x600000004991 = 0x0;
    *(uint128_t*)0x600000004990 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x6000000049af = 0x0;
    *(uint8_t*)0x6000000049ae = 0x0;
    *(uint8_t*)0x6000000049ad = 0x0;
    *(uint8_t*)0x6000000049ac = 0x0;
    *(uint8_t*)0x6000000049ab = 0x0;
    *(uint8_t*)0x6000000049aa = 0x0;
    *(uint8_t*)0x6000000049a9 = 0x0;
    *(uint8_t*)0x6000000049a8 = 0x0;
    *(uint8_t*)0x6000000049a7 = 0x0;
    *(uint8_t*)0x6000000049a6 = 0x0;
    *(uint8_t*)0x6000000049a5 = 0x0;
    *(uint8_t*)0x6000000049a4 = 0x0;
    *(uint8_t*)0x6000000049a3 = 0x0;
    *(uint8_t*)0x6000000049a2 = 0x0;
    *(uint8_t*)0x6000000049a1 = 0x0;
    *(uint128_t*)0x6000000049a0 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x6000000049bf = 0x0;
    *(uint8_t*)0x6000000049be = 0x0;
    *(uint8_t*)0x6000000049bd = 0x0;
    *(uint8_t*)0x6000000049bc = 0x0;
    *(uint8_t*)0x6000000049bb = 0x0;
    *(uint8_t*)0x6000000049ba = 0x0;
    *(uint8_t*)0x6000000049b9 = 0x0;
    *(uint8_t*)0x6000000049b8 = 0x0;
    *(uint8_t*)0x6000000049b7 = 0x0;
    *(uint8_t*)0x6000000049b6 = 0x0;
    *(uint8_t*)0x6000000049b5 = 0x0;
    *(uint8_t*)0x6000000049b4 = 0x0;
    *(uint8_t*)0x6000000049b3 = 0x0;
    *(uint8_t*)0x6000000049b2 = 0x0;
    *(uint8_t*)0x6000000049b1 = 0x0;
    *(uint128_t*)0x6000000049b0 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x6000000049cf = 0x0;
    *(uint8_t*)0x6000000049ce = 0x0;
    *(uint8_t*)0x6000000049cd = 0x0;
    *(uint8_t*)0x6000000049cc = 0x0;
    *(uint8_t*)0x6000000049cb = 0x0;
    *(uint8_t*)0x6000000049ca = 0x0;
    *(uint8_t*)0x6000000049c9 = 0x0;
    *(uint8_t*)0x6000000049c8 = 0x0;
    *(uint8_t*)0x6000000049c7 = 0x0;
    *(uint8_t*)0x6000000049c6 = 0x0;
    *(uint8_t*)0x6000000049c5 = 0x0;
    *(uint8_t*)0x6000000049c4 = 0x0;
    *(uint8_t*)0x6000000049c3 = 0x0;
    *(uint8_t*)0x6000000049c2 = 0x0;
    *(uint8_t*)0x6000000049c1 = 0x0;
    *(uint128_t*)0x6000000049c0 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a2199909e50;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x6000000049df = 0x0;
    *(uint8_t*)0x6000000049de = 0x0;
    *(uint8_t*)0x6000000049dd = 0x0;
    *(uint8_t*)0x6000000049dc = 0x0;
    *(uint8_t*)0x6000000049db = 0x0;
    *(uint8_t*)0x6000000049da = 0x0;
    *(uint8_t*)0x6000000049d9 = 0x0;
    *(uint8_t*)0x6000000049d8 = 0x0;
    *(uint8_t*)0x6000000049d7 = 0x0;
    *(uint8_t*)0x6000000049d6 = 0x0;
    *(uint8_t*)0x6000000049d5 = 0x0;
    *(uint8_t*)0x6000000049d4 = 0x0;
    *(uint8_t*)0x6000000049d3 = 0x0;
    *(uint8_t*)0x6000000049d2 = 0x0;
    *(uint8_t*)0x6000000049d1 = 0x0;
    *(uint128_t*)0x6000000049d0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x6000000049ef = 0x0;
    *(uint8_t*)0x6000000049ee = 0x0;
    *(uint8_t*)0x6000000049ed = 0x0;
    *(uint8_t*)0x6000000049ec = 0x0;
    *(uint8_t*)0x6000000049eb = 0x0;
    *(uint8_t*)0x6000000049ea = 0x0;
    *(uint8_t*)0x6000000049e9 = 0x0;
    *(uint8_t*)0x6000000049e8 = 0x0;
    *(uint8_t*)0x6000000049e7 = 0x0;
    *(uint8_t*)0x6000000049e6 = 0x0;
    *(uint8_t*)0x6000000049e5 = 0x0;
    *(uint8_t*)0x6000000049e4 = 0x0;
    *(uint8_t*)0x6000000049e3 = 0x0;
    *(uint8_t*)0x6000000049e2 = 0x0;
    *(uint8_t*)0x6000000049e1 = 0x0;
    *(uint128_t*)0x6000000049e0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x6000000049ff = 0x0;
    *(uint8_t*)0x6000000049fe = 0x0;
    *(uint8_t*)0x6000000049fd = 0x0;
    *(uint8_t*)0x6000000049fc = 0x0;
    *(uint8_t*)0x6000000049fb = 0x0;
    *(uint8_t*)0x6000000049fa = 0x0;
    *(uint8_t*)0x6000000049f9 = 0x0;
    *(uint8_t*)0x6000000049f8 = 0x0;
    *(uint8_t*)0x6000000049f7 = 0x0;
    *(uint8_t*)0x6000000049f6 = 0x0;
    *(uint8_t*)0x6000000049f5 = 0x0;
    *(uint8_t*)0x6000000049f4 = 0x0;
    *(uint8_t*)0x6000000049f3 = 0x0;
    *(uint8_t*)0x6000000049f2 = 0x0;
    *(uint8_t*)0x6000000049f1 = 0x0;
    *(uint128_t*)0x6000000049f0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x600000004a0f = 0x0;
    *(uint8_t*)0x600000004a0e = 0x0;
    *(uint8_t*)0x600000004a0d = 0x0;
    *(uint8_t*)0x600000004a0c = 0x0;
    *(uint8_t*)0x600000004a0b = 0x0;
    *(uint8_t*)0x600000004a0a = 0x0;
    *(uint8_t*)0x600000004a09 = 0x0;
    *(uint8_t*)0x600000004a08 = 0x0;
    *(uint8_t*)0x600000004a07 = 0x0;
    *(uint8_t*)0x600000004a06 = 0x0;
    *(uint8_t*)0x600000004a05 = 0x0;
    *(uint8_t*)0x600000004a04 = 0x0;
    *(uint8_t*)0x600000004a03 = 0x0;
    *(uint8_t*)0x600000004a02 = 0x0;
    *(uint8_t*)0x600000004a01 = 0x0;
    *(uint128_t*)0x600000004a00 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x600000004a1f = 0x0;
    *(uint8_t*)0x600000004a1e = 0x0;
    *(uint8_t*)0x600000004a1d = 0x0;
    *(uint8_t*)0x600000004a1c = 0x0;
    *(uint8_t*)0x600000004a1b = 0x0;
    *(uint8_t*)0x600000004a1a = 0x0;
    *(uint8_t*)0x600000004a19 = 0x0;
    *(uint8_t*)0x600000004a18 = 0x0;
    *(uint8_t*)0x600000004a17 = 0x0;
    *(uint8_t*)0x600000004a16 = 0x0;
    *(uint8_t*)0x600000004a15 = 0x0;
    *(uint8_t*)0x600000004a14 = 0x0;
    *(uint8_t*)0x600000004a13 = 0x0;
    *(uint8_t*)0x600000004a12 = 0x0;
    *(uint8_t*)0x600000004a11 = 0x0;
    *(uint128_t*)0x600000004a10 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x600000004a2f = 0x0;
    *(uint8_t*)0x600000004a2e = 0x0;
    *(uint8_t*)0x600000004a2d = 0x0;
    *(uint8_t*)0x600000004a2c = 0x0;
    *(uint8_t*)0x600000004a2b = 0x0;
    *(uint8_t*)0x600000004a2a = 0x0;
    *(uint8_t*)0x600000004a29 = 0x0;
    *(uint8_t*)0x600000004a28 = 0x0;
    *(uint8_t*)0x600000004a27 = 0x0;
    *(uint8_t*)0x600000004a26 = 0x0;
    *(uint8_t*)0x600000004a25 = 0x0;
    *(uint8_t*)0x600000004a24 = 0x0;
    *(uint8_t*)0x600000004a23 = 0x0;
    *(uint8_t*)0x600000004a22 = 0x0;
    *(uint8_t*)0x600000004a21 = 0x0;
    *(uint128_t*)0x600000004a20 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x600000004a3f = 0x0;
    *(uint8_t*)0x600000004a3e = 0x0;
    *(uint8_t*)0x600000004a3d = 0x0;
    *(uint8_t*)0x600000004a3c = 0x0;
    *(uint8_t*)0x600000004a3b = 0x0;
    *(uint8_t*)0x600000004a3a = 0x0;
    *(uint8_t*)0x600000004a39 = 0x0;
    *(uint8_t*)0x600000004a38 = 0x0;
    *(uint8_t*)0x600000004a37 = 0x0;
    *(uint8_t*)0x600000004a36 = 0x0;
    *(uint8_t*)0x600000004a35 = 0x0;
    *(uint8_t*)0x600000004a34 = 0x0;
    *(uint8_t*)0x600000004a33 = 0x0;
    *(uint8_t*)0x600000004a32 = 0x0;
    *(uint8_t*)0x600000004a31 = 0x0;
    *(uint128_t*)0x600000004a30 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x600000004a4f = 0x0;
    *(uint8_t*)0x600000004a4e = 0x0;
    *(uint8_t*)0x600000004a4d = 0x0;
    *(uint8_t*)0x600000004a4c = 0x0;
    *(uint8_t*)0x600000004a4b = 0x0;
    *(uint8_t*)0x600000004a4a = 0x0;
    *(uint8_t*)0x600000004a49 = 0x0;
    *(uint8_t*)0x600000004a48 = 0x0;
    *(uint8_t*)0x600000004a47 = 0x0;
    *(uint8_t*)0x600000004a46 = 0x0;
    *(uint8_t*)0x600000004a45 = 0x0;
    *(uint8_t*)0x600000004a44 = 0x0;
    *(uint8_t*)0x600000004a43 = 0x0;
    *(uint8_t*)0x600000004a42 = 0x0;
    *(uint8_t*)0x600000004a41 = 0x0;
    *(uint128_t*)0x600000004a40 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9ff4a2199909dd0;
```
