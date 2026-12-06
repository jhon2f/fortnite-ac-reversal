# Devirtualized pseudocode — chain driver_1403dedab

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403dedab` |
| seed | `0x1f960562ddd8181f` |
| insns_emulated | `1130` |
| expected_insns | `1022` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1009 |
| raw mem_writes | 1239 |
| stmts after lifting | 2248 |
| constant-only writes before fold | 1363 |
| constant-only writes after fold  | 1363 |
| byte-stores coalesced | 123 |
| stmts killed by DCE | 747 |
| CSE duplicate RHS avoided | 21 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.06 |

## Final register state (meta.final_regs)

```
   rax = 0x306a9
   rcx = 0x0
   rdx = 0xbfebfbff
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef70
   rip = 0x140272053
```

## CSE common sub-expressions

```
    t1 = (v3978 ^ v3976)
    t2 = (v3980 * v3976)
    t3 = (v3991 >> 0x3c)
    t4 = (v4000 >> 0x20)
    t5 = (v4002 >> (zext<64>(extract<7:0>(v3993)) & 0x3f))
    t6 = (v4009 ^ v3987)
    t7 = (v4035 * v3976)
    t8 = (v4050 ^ v4048)
    t9 = (v4052 * v4048)
   t10 = (v4063 >> 0x3c)
   t11 = (v4072 >> 0x20)
   t12 = (v4074 >> (zext<64>(extract<7:0>(v4065)) & 0x3f))
   t13 = (v4081 ^ v4059)
   t14 = (v4088 * v4048)
   t15 = (v4099 ^ v4101)
   t16 = (v4103 * v4101)
   t17 = (v4114 >> 0x3c)
   t18 = (v4123 >> 0x20)
   t19 = (v4125 >> (zext<64>(extract<7:0>(v4116)) & 0x3f))
   t20 = (v4132 ^ v4110)
   t21 = (v4139 * v4101)
   t22 = (v4146 ^ v4095)
   t23 = (v4159 ^ v4157)
   t24 = (v4161 * v4157)
   t25 = (v4172 >> 0x3c)
   t26 = (v4181 >> 0x20)
   t27 = (v4183 >> (zext<64>(extract<7:0>(v4174)) & 0x3f))
   t28 = (v4197 ^ v4150)
   t29 = (v4190 ^ v4168)
   t30 = (v4206 * v4157)
   t31 = (v4213 ^ v4095)
   t32 = (v4224 ^ v4217)
   t33 = (v4250 - v3825)
   t34 = (v4046 ^ v4095)
   t35 = (v4282 + v4264)
   t36 = (v4226 | v4199)
   t37 = concat(0x0, ((v4304 == 1) ? 0x1 : 0x0))
   t38 = (v3974 ^ v4308)
   t39 = (v4310 * v4308)
   t40 = (v4321 >> 0x3c)
   t41 = (v4330 >> 0x20)
   t42 = (v4332 >> (zext<64>(extract<7:0>(v4323)) & 0x3f))
   t43 = (v4339 ^ v4317)
   t44 = (v4346 * v4308)
   t45 = (v4353 ^ v4095)
   t46 = concat(0x0, ((v4372 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v4378)
   t48 = (v4284 * v4386)
   t49 = (v4448 - v4455)
   t50 = (v4509 + v4459)
   t51 = (v4581 + v4455)
   t52 = (v5031 - v4912)
   t53 = (v5045 - v4912)
   t54 = (v5063 + v5055)
   t55 = (v5098 - v5090)
   t56 = (v5112 ^ v5108)
   t57 = (v5114 * v5108)
   t58 = (v5125 >> 0x3c)
   t59 = (v5134 >> 0x20)
   t60 = (v5136 >> (zext<64>(extract<7:0>(v5127)) & 0x3f))
   t61 = (v5143 ^ v5121)
   t62 = (v5159 ^ v5157)
   t63 = (v5161 * v5157)
   t64 = (v5172 >> 0x3c)
   t65 = (v5181 >> 0x20)
   t66 = (v5183 >> (zext<64>(extract<7:0>(v5174)) & 0x3f))
   t67 = (v5150 * v5108)
   t68 = (v5190 ^ v5168)
   t69 = (v5201 * v5157)
   t70 = (v5197 ^ v5208)
   t71 = (v5221 ^ v5219)
   t72 = (v5223 * v5219)
   t73 = (v5234 >> 0x3c)
   t74 = (v5243 >> 0x20)
   t75 = (v5245 >> (zext<64>(extract<7:0>(v5236)) & 0x3f))
   t76 = (v5259 ^ v5212)
   t77 = (v5252 ^ v5230)
   t78 = (v5268 * v5219)
   t79 = (v5275 ^ v5208)
   t80 = (v5286 ^ v5279)
   t81 = (v5288 | v5261)
   t82 = (v5304 ^ v5302)
   t83 = (v5306 * v5302)
   t84 = (v5317 >> 0x3c)
   t85 = (v5326 >> 0x20)
   t86 = (v5328 >> (zext<64>(extract<7:0>(v5319)) & 0x3f))
   t87 = (v5335 ^ v5313)
   t88 = (v5342 * v5302)
   t89 = (v5349 ^ v5208)
   t90 = (v5360 ^ v5353)
   t91 = (v5362 | v5295)
   t92 = concat(0x0, ((v5409 == 1) ? 0x1 : 0x0))
   t93 = (v5415 ^ v5413)
   t94 = (v5417 * v5413)
   t95 = (v5428 >> 0x3c)
   t96 = (v5437 >> 0x20)
   t97 = (v5439 >> (zext<64>(extract<7:0>(v5430)) & 0x3f))
   t98 = (v5446 ^ v5424)
   t99 = (v5472 * v5413)
  t100 = (v5479 ^ v5208)
  t101 = (v5501 - v4912)
  t102 = (v5535 + v5527)
  t103 = (v5937 - v4912)
  t104 = (v5979 + v5971)
  t105 = (v4912 + v4665)
  t106 = (v6021 + v6013)
  t107 = (v6105 - v6120)
  t108 = (v6120 + v6132)
  t109 = (v6138 - v6145)
  t110 = (v6161 + v6153)
  t111 = -(v6175)
  t112 = (v6199 - v6145)
  t113 = (v6230 + v6222)
  t114 = (v6335 - v6344)
  t115 = (v6354 + v6346)
  t116 = (v6356 + v6386)
  t117 = (v6344 + v6445)
  t118 = -(v6741)
  t119 = -(v6773)
  t120 = (v6841 - v6834)
  t121 = (v6851 + v6843)
  t122 = (v6945 + v7190)
  t123 = (v7273 - v2792)
  t124 = (v7275 - v6069)
  t125 = (v7293 + v7291)
  t126 = (v7369 - v7376)
  t127 = (v7386 + v7378)
  t128 = (v7400 - v7376)
  t129 = (v7402 - v7396)
  t130 = (v7376 + v7422)
  t131 = -(v7422)
  t132 = (v7469 + v4264)
  t133 = (v7471 * v7479)
  t134 = (v7485 + v7481)
  t135 = (v7489 - v7487)
  t136 = (v7511 * v7479)
  t137 = (v7479 * v7517)
  t138 = (v7519 + v7523)
  t139 = (v7523 - v7503)
  t140 = (v7541 - v7503)
  t141 = (v7551 + v7533)
  t142 = (v7577 + v7575)
  t143 = (v7533 + v5919)
  t144 = (v7617 + v7609)
  t145 = (v7651 + v7643)
  t146 = (v7741 + v7513)
  t147 = (v7513 - v7751)
  t148 = (v7763 + v7755)
  t149 = (v7785 + v7777)
  t150 = (v7807 + v7799)
  t151 = (v7517 + v7821)
  t152 = (v7849 + v7841)
  t153 = (v7525 + v7751)
  t154 = (v7911 + v7903)
  t155 = (v7913 + v6046)
  t156 = zext<?>(v8038)
  t157 = (v8039 * v8041)
  t158 = zext<?>(v8047)
  t159 = zext<?>(v8050)
  t160 = concat(extract<63:8>(v7963), 0x0)
  t161 = concat(extract<63:8>(v7963), 0x8)
  t162 = extract<63:56>(v2048)
  t163 = extract<55:48>(v2048)
  t164 = extract<47:40>(v2048)
  t165 = extract<39:32>(v2048)
  t166 = extract<31:24>(v2048)
  t167 = extract<23:16>(v2048)
  t168 = extract<15:8>(v2048)
  t169 = extract<63:56>(v2050)
  t170 = extract<55:48>(v2050)
  t171 = extract<47:40>(v2050)
  t172 = extract<39:32>(v2050)
  t173 = extract<31:24>(v2050)
  t174 = extract<23:16>(v2050)
  t175 = extract<15:8>(v2050)
  t176 = extract<63:56>(v2054)
  t177 = extract<55:48>(v2054)
  t178 = extract<47:40>(v2054)
  t179 = extract<39:32>(v2054)
  t180 = extract<31:24>(v2054)
  t181 = extract<23:16>(v2054)
  t182 = extract<15:8>(v2054)
  t183 = extract<63:56>(v2058)
  t184 = extract<55:48>(v2058)
  t185 = extract<47:40>(v2058)
  t186 = extract<39:32>(v2058)
  t187 = extract<31:24>(v2058)
  t188 = extract<23:16>(v2058)
  t189 = extract<15:8>(v2058)
  t190 = extract<63:56>(v2056)
  t191 = extract<55:48>(v2056)
  t192 = extract<47:40>(v2056)
  t193 = extract<39:32>(v2056)
  t194 = extract<31:24>(v2056)
  t195 = extract<23:16>(v2056)
  t196 = extract<15:8>(v2056)
  t197 = extract<63:56>(v2051)
  t198 = extract<55:48>(v2051)
  t199 = extract<47:40>(v2051)
  t200 = extract<39:32>(v2051)
  t201 = extract<31:24>(v2051)
  t202 = extract<23:16>(v2051)
  t203 = extract<15:8>(v2051)
  t204 = extract<63:56>(v2053)
  t205 = extract<55:48>(v2053)
  t206 = extract<47:40>(v2053)
  t207 = extract<39:32>(v2053)
  t208 = extract<31:24>(v2053)
  t209 = extract<23:16>(v2053)
  t210 = extract<15:8>(v2053)
  t211 = extract<63:56>(v2055)
  t212 = extract<55:48>(v2055)
  t213 = extract<47:40>(v2055)
  t214 = extract<39:32>(v2055)
  t215 = extract<31:24>(v2055)
  t216 = extract<23:16>(v2055)
  t217 = extract<15:8>(v2055)
  t218 = extract<63:56>(v2057)
  t219 = extract<55:48>(v2057)
  t220 = extract<47:40>(v2057)
  t221 = extract<39:32>(v2057)
  t222 = extract<31:24>(v2057)
  t223 = extract<23:16>(v2057)
  t224 = extract<15:8>(v2057)
  t225 = extract<63:56>(v2403)
  t226 = extract<55:48>(v2403)
  t227 = extract<47:40>(v2403)
  t228 = extract<39:32>(v2403)
  t229 = extract<31:24>(v2403)
  t230 = extract<23:16>(v2403)
  t231 = extract<15:8>(v2403)
  t232 = extract<63:56>(v2059)
  t233 = extract<55:48>(v2059)
  t234 = extract<47:40>(v2059)
  t235 = extract<39:32>(v2059)
  t236 = extract<31:24>(v2059)
  t237 = extract<23:16>(v2059)
  t238 = extract<15:8>(v2059)
  t239 = extract<63:56>(v2049)
  t240 = extract<55:48>(v2049)
  t241 = extract<47:40>(v2049)
  t242 = extract<39:32>(v2049)
  t243 = extract<31:24>(v2049)
  t244 = extract<23:16>(v2049)
  t245 = extract<15:8>(v2049)
  t246 = extract<63:56>(v3974)
  t247 = extract<55:48>(v3974)
  t248 = extract<47:40>(v3974)
  t249 = extract<39:32>(v3974)
  t250 = extract<31:24>(v3974)
  t251 = extract<23:16>(v3974)
  t252 = extract<15:8>(v3974)
  t253 = extract<63:56>(v4264)
  t254 = extract<55:48>(v4264)
  t255 = extract<47:40>(v4264)
  t256 = extract<39:32>(v4264)
  t257 = extract<31:24>(v4264)
  t258 = extract<23:16>(v4264)
  t259 = extract<15:8>(v4264)
  t260 = (v4357 - v4364)
  t261 = (extract<31:0>(v4376) & extract<31:0>(v4306))
  t262 = extract<63:56>(v4379)
  t263 = extract<55:48>(v4379)
  t264 = extract<47:40>(v4379)
  t265 = extract<39:32>(v4379)
  t266 = extract<31:24>(v4378)
  t267 = extract<23:16>(v4378)
  t268 = extract<15:8>(v4378)
  t269 = extract<63:56>(v4678)
  t270 = extract<55:48>(v4678)
  t271 = extract<47:40>(v4678)
  t272 = extract<39:32>(v4678)
  t273 = extract<31:24>(v4678)
  t274 = extract<23:16>(v4678)
  t275 = extract<15:8>(v4678)
  t276 = extract<63:56>(v4691)
  t277 = extract<55:48>(v4691)
  t278 = extract<47:40>(v4691)
  t279 = extract<39:32>(v4691)
  t280 = extract<31:24>(v4691)
  t281 = extract<23:16>(v4691)
  t282 = extract<15:8>(v4691)
  t283 = extract<63:56>(v4704)
  t284 = extract<55:48>(v4704)
  t285 = extract<47:40>(v4704)
  t286 = extract<39:32>(v4704)
  t287 = extract<31:24>(v4704)
  t288 = extract<23:16>(v4704)
  t289 = extract<15:8>(v4704)
  t290 = extract<63:56>(v4717)
  t291 = extract<55:48>(v4717)
  t292 = extract<47:40>(v4717)
  t293 = extract<39:32>(v4717)
  t294 = extract<31:24>(v4717)
  t295 = extract<23:16>(v4717)
  t296 = extract<15:8>(v4717)
  t297 = extract<63:56>(v4730)
  t298 = extract<55:48>(v4730)
  t299 = extract<47:40>(v4730)
  t300 = extract<39:32>(v4730)
  t301 = extract<31:24>(v4730)
  t302 = extract<23:16>(v4730)
  t303 = extract<15:8>(v4730)
  t304 = extract<63:56>(v4743)
  t305 = extract<55:48>(v4743)
  t306 = extract<47:40>(v4743)
  t307 = extract<39:32>(v4743)
  t308 = extract<31:24>(v4743)
  t309 = extract<23:16>(v4743)
  t310 = extract<15:8>(v4743)
  t311 = extract<63:56>(v5483)
  t312 = extract<55:48>(v5483)
  t313 = extract<47:40>(v5483)
  t314 = extract<39:32>(v5483)
  t315 = extract<31:24>(v5483)
  t316 = extract<23:16>(v5483)
  t317 = extract<15:8>(v5483)
  t318 = extract<63:56>(v6046)
  t319 = extract<55:48>(v6046)
  t320 = extract<47:40>(v6046)
  t321 = extract<39:32>(v6046)
  t322 = extract<31:24>(v6046)
  t323 = extract<23:16>(v6046)
  t324 = extract<15:8>(v6046)
  t325 = extract<63:56>(v6449)
  t326 = extract<55:48>(v6449)
  t327 = extract<47:40>(v6449)
  t328 = extract<39:32>(v6449)
  t329 = extract<31:24>(v6449)
  t330 = extract<23:16>(v6449)
  t331 = extract<15:8>(v6449)
  t332 = extract<63:56>(v6879)
  t333 = extract<55:48>(v6879)
  t334 = extract<47:40>(v6879)
  t335 = extract<39:32>(v6879)
  t336 = extract<31:24>(v6879)
  t337 = extract<23:16>(v6879)
  t338 = extract<15:8>(v6879)
  t339 = extract<63:56>(v6306)
  t340 = extract<55:48>(v6306)
  t341 = extract<47:40>(v6306)
  t342 = extract<39:32>(v6306)
  t343 = extract<31:24>(v6306)
  t344 = extract<23:16>(v6306)
  t345 = extract<15:8>(v6306)
  t346 = extract<63:56>(v6824)
  t347 = extract<55:48>(v6824)
  t348 = extract<47:40>(v6824)
  t349 = extract<39:32>(v6824)
  t350 = extract<31:24>(v6824)
  t351 = extract<23:16>(v6824)
  t352 = extract<15:8>(v6824)
  t353 = extract<63:56>(v7194)
  t354 = extract<55:48>(v7194)
  t355 = extract<47:40>(v7194)
  t356 = extract<39:32>(v7194)
  t357 = extract<31:24>(v7194)
  t358 = extract<23:16>(v7194)
  t359 = extract<15:8>(v7194)
  t360 = extract<63:56>(v7254)
  t361 = extract<55:48>(v7254)
  t362 = extract<47:40>(v7254)
  t363 = extract<39:32>(v7254)
  t364 = extract<31:24>(v7254)
  t365 = extract<23:16>(v7254)
  t366 = extract<15:8>(v7254)
  t367 = extract<63:56>(v7450)
  t368 = extract<55:48>(v7450)
  t369 = extract<47:40>(v7450)
  t370 = extract<39:32>(v7450)
  t371 = extract<31:24>(v7450)
  t372 = extract<23:16>(v7450)
  t373 = extract<15:8>(v7450)
  t374 = extract<63:56>(v7667)
  t375 = extract<55:48>(v7667)
  t376 = extract<47:40>(v7667)
  t377 = extract<39:32>(v7667)
  t378 = extract<31:24>(v7667)
  t379 = extract<23:16>(v7667)
  t380 = extract<15:8>(v7667)
  t381 = extract<7:0>(v8013)
  t382 = zext<?>(v8037)
  t383 = zext<?>(v8043)
  t384 = concat(v8043, v8043)
  t385 = (v7963 - 0x40)
  t386 = (v7963 - 0x320)
  t387 = extract<63:56>(v7963)
  t388 = extract<55:48>(v7963)
  t389 = extract<47:40>(v7963)
  t390 = extract<39:32>(v7963)
  t391 = extract<31:24>(v7963)
  t392 = extract<23:16>(v7963)
  t393 = extract<15:8>(v7963)
  t394 = extract<63:56>(v8043)
  t395 = extract<55:48>(v8043)
  t396 = extract<47:40>(v8043)
  t397 = extract<39:32>(v8043)
  t398 = extract<31:24>(v8043)
  t399 = extract<23:16>(v8043)
  t400 = extract<15:8>(v8043)
  t401 = extract<63:56>(v7957)
  t402 = extract<55:48>(v7957)
  t403 = extract<47:40>(v7957)
  t404 = extract<39:32>(v7957)
  t405 = extract<31:24>(v7957)
  t406 = extract<23:16>(v7957)
  t407 = extract<15:8>(v7957)
  t408 = extract<63:56>(v8035)
  t409 = extract<55:48>(v8035)
  t410 = extract<47:40>(v8035)
  t411 = extract<39:32>(v8035)
  t412 = extract<31:24>(v8035)
  t413 = extract<23:16>(v8035)
  t414 = extract<15:8>(v8035)
  t415 = extract<63:56>(v8007)
  t416 = extract<55:48>(v8007)
  t417 = extract<47:40>(v8007)
  t418 = extract<39:32>(v8007)
  t419 = extract<31:24>(v8007)
  t420 = extract<23:16>(v8007)
  t421 = extract<15:8>(v8007)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140132e38: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140cd6854: mov rbp, rsp
    rbp = v2770;

    // 0x140cd685e: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x140cd6866: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x140cd686e: mov rax, qword ptr [r12 + 0x198]
    rax = v2731;

    // 0x140cd688d: mov rdx, r13
    rdx = v2794;

    // 0x140cd6890: xor rdx, rsi
    rdx = v2807;

    // 0x140cd6897: mov rcx, rdx
    rcx = v2818;

    // 0x140cd689e: mov rdi, rdx
    rdi = v2818;

    // 0x140cd68c0: mov r8, r13
    r8 = v2794;

    // 0x140cd68c3: xor r8, rdx
    r8 = v2860;

    // 0x140cd68ca: mov rcx, r8
    rcx = v2871;

    // 0x140cd68d1: mov r11, r8
    r11 = v2871;

    // 0x140cd68fc: mov rdx, r13
    rdx = v2794;

    // 0x140cd68ff: xor rdx, r11
    rdx = v2927;

    // 0x140cd6906: mov rcx, rdx
    rcx = v2938;

    // 0x140cd690d: mov rbx, rdx
    rbx = v2938;

    // 0x140cd6914: shr rbx, cl
    rbx = v2953;

    // 0x140cd6917: mov r8, r14
    r8 = v2847;

    // 0x140cd6947: or rcx, r9
    rcx = v2920;

    // 0x140cd6957: mov r11, r13
    r11 = v2794;

    // 0x140cd695a: xor r11, r9
    r11 = v3041;

    // 0x140cd6961: mov rcx, r11
    rcx = v3052;

    // 0x140cd6968: mov r14, r11
    r14 = v3052;

    // 0x140cd6998: imul rcx, rsi
    rcx = v3109;

    // 0x140cd69b3: mov rbx, rdi
    rbx = v3154;

    // 0x140cd69ec: mov r9, r11
    r9 = v3216;

    // 0x140cd69ef: or r9, rbx
    r9 = v3229;

    // 0x140cd6a02: imul rdx, r9
    rdx = v3256;

    // 0x140cd6a09: mov rbx, r15
    rbx = v2792;

    // 0x140cd6a25: mov rdx, r13
    rdx = v2794;

    // 0x140cd6a64: mov r9, rdi
    r9 = v3390;

    // 0x140cd6a67: xor r9, r15
    r9 = v3392;

    // 0x140cd6a6e: mov rcx, r9
    rcx = v3403;

    // 0x140cd6a75: mov r14, r9
    r14 = v3403;

    // 0x140cd6a90: mov r13, rdi
    r13 = v3390;

    // 0x140cd6a93: xor r13, r12
    r13 = v3450;

    // 0x140cd6a9a: mov rcx, r13
    rcx = v3461;

    // 0x140cd6aa1: mov r9, r13
    r9 = v3461;

    // 0x140cd6adc: mov r12, rdi
    r12 = v3390;

    // 0x140cd6adf: xor r12, r14
    r12 = v3541;

    // 0x140cd6ae6: mov rcx, r12
    rcx = v3552;

    // 0x140cd6aed: mov r13, r12
    r13 = v3552;

    // 0x140cd6b1f: or rcx, r15
    rcx = v3521;

    // 0x140cd6b30: mov r12, rdi
    r12 = v3390;

    // 0x140cd6b33: xor r12, r15
    r12 = v3644;

    // 0x140cd6b3a: mov rcx, r12
    rcx = v3655;

    // 0x140cd6b41: mov r13, r12
    r13 = v3655;

    // 0x140cd6b7b: mov rdx, rcx
    rdx = v3736;

    // 0x140cd6ba2: imul r14, rsi
    r14 = v3775;

    // 0x140cd6ba9: imul r11, rdx
    r11 = v3382;

    // 0x140cd6bc4: mov r8, r13
    r8 = v3825;

    // 0x140cd6bd7: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3186;

    // 0x140cd6bdf: add rcx, rbx
    rcx = v3839;

    // 0x140cd6be6: sub r8, rbx
    r8 = v3847;

    // 0x140cd6c17: mov r11, qword ptr [rbp - 0x60]
    r11 = v2673;

    // 0x140cd6c1b: mov rax, qword ptr [r11 + 0xc0]
    rax = v2390;

    // 0x140cd6c39: mov r15, rax
    r15 = v3960;

    // 0x140cd6c40: mov rdx, qword ptr [r11 + 0x158]
    rdx = v2059;

    // 0x140cd6c51: mov rbx, rdx
    rbx = v3974;

    // 0x140cd6c54: xor rbx, r11
    rbx = t1;

    // 0x140cd6c57: imul rbx, r11
    rbx = t2;

    // 0x140cd6c5b: mov rcx, rbx
    rcx = v3987;

    // 0x140cd6c5e: shr rcx, 0x3c
    rcx = t3;

    // 0x140cd6c62: mov rax, rbx
    rax = v3987;

    // 0x140cd6c65: shr rax, 0x20
    rax = t4;

    // 0x140cd6c69: shr rax, cl
    rax = t5;

    // 0x140cd6c6c: add r15, rsi
    r15 = v3968;

    // 0x140cd6c73: xor rax, rbx
    rax = t6;

    // 0x140cd6c76: imul rax, r11
    rax = t7;

    // 0x140cd6c7a: mov r12, rax
    r12 = v4042;

    // 0x140cd6c87: mov rbx, rdx
    rbx = v3974;

    // 0x140cd6c8a: xor rbx, rsi
    rbx = t8;

    // 0x140cd6c8d: imul rbx, rsi
    rbx = t9;

    // 0x140cd6c91: mov rcx, rbx
    rcx = v4059;

    // 0x140cd6c94: shr rcx, 0x3c
    rcx = t10;

    // 0x140cd6c98: mov r11, rbx
    r11 = v4059;

    // 0x140cd6c9b: shr r11, 0x20
    r11 = t11;

    // 0x140cd6c9f: shr r11, cl
    r11 = t12;

    // 0x140cd6ca2: xor r11, rbx
    r11 = t13;

    // 0x140cd6ca5: imul r11, rsi
    r11 = t14;

    // 0x140cd6ca9: mov rbx, rdx
    rbx = v3974;

    // 0x140cd6cb6: xor rbx, rax
    rbx = t15;

    // 0x140cd6cb9: imul rbx, rax
    rbx = t16;

    // 0x140cd6cbd: mov rcx, rbx
    rcx = v4110;

    // 0x140cd6cc0: shr rcx, 0x3c
    rcx = t17;

    // 0x140cd6cc4: mov rsi, rbx
    rsi = v4110;

    // 0x140cd6cc7: shr rsi, 0x20
    rsi = t18;

    // 0x140cd6ccb: shr rsi, cl
    rsi = t19;

    // 0x140cd6cce: xor rsi, rbx
    rsi = t20;

    // 0x140cd6cd1: imul rsi, rax
    rsi = t21;

    // 0x140cd6cd5: xor rsi, r11
    rsi = t22;

    // 0x140cd6ce2: mov rbx, rdx
    rbx = v3974;

    // 0x140cd6ce5: xor rbx, rax
    rbx = t23;

    // 0x140cd6ce8: imul rbx, rax
    rbx = t24;

    // 0x140cd6cec: mov rcx, rbx
    rcx = v4168;

    // 0x140cd6cef: shr rcx, 0x3c
    rcx = t25;

    // 0x140cd6cf3: mov r14, rbx
    r14 = v4168;

    // 0x140cd6cf6: shr r14, 0x20
    r14 = t26;

    // 0x140cd6cfa: shr r14, cl
    r14 = t27;

    // 0x140cd6d07: xor rcx, rsi
    rcx = t28;

    // 0x140cd6d0a: xor r14, rbx
    r14 = t29;

    // 0x140cd6d0d: imul r14, rax
    r14 = t30;

    // 0x140cd6d11: xor r14, r11
    r14 = t31;

    // 0x140cd6d1e: xor r15, r14
    r15 = t32;

    // 0x140cd6d21: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3154;

    // 0x140cd6d30: mov rax, rdx
    rax = v3974;

    // 0x140cd6d33: sub rax, r13
    rax = t33;

    // 0x140cd6d3a: xor r12, r11
    r12 = t34;

    // 0x140cd6d4e: add rsi, r12
    rsi = t35;

    // 0x140cd6d53: or r15, rcx
    r15 = t36;

    // 0x140cd6d56: sete bl
    rbx = t37;

    // 0x140cd6d63: xor rdx, r14
    rdx = t38;

    // 0x140cd6d66: imul rdx, r14
    rdx = t39;

    // 0x140cd6d6a: mov rcx, rdx
    rcx = v4317;

    // 0x140cd6d6d: shr rcx, 0x3c
    rcx = t40;

    // 0x140cd6d71: mov r12, rdx
    r12 = v4317;

    // 0x140cd6d74: shr r12, 0x20
    r12 = t41;

    // 0x140cd6d78: shr r12, cl
    r12 = t42;

    // 0x140cd6d7b: xor r12, rdx
    r12 = t43;

    // 0x140cd6d7e: imul r12, r14
    r12 = t44;

    // 0x140cd6d82: xor r12, r11
    r12 = t45;

    // 0x140cd6d97: sete cl
    rcx = t46;

    // 0x140cd6d9a: and ecx, ebx
    rcx = t47;

    // 0x140cd6d9c: mov rdx, rcx
    rdx = v4379;

    // 0x140cd6db0: xor rdi, rbx
    rdi = v4399;

    // 0x140cd6db7: mov rcx, rdi
    rcx = v4408;

    // 0x140cd6dbe: mov r11, rdi
    r11 = v4408;

    // 0x140cd6dd2: imul rsi, rdx
    rsi = t48;

    // 0x140cd6dd6: sub r11, rsi
    r11 = t49;

    // 0x140cd6de3: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2794;

    // 0x140cd6de7: mov r14, rdi
    r14 = v4469;

    // 0x140cd6dea: xor r14, rbx
    r14 = v4467;

    // 0x140cd6df1: mov rcx, r14
    rcx = v4480;

    // 0x140cd6df8: mov r9, r14
    r9 = v4480;

    // 0x140cd6e0c: add rdx, r11
    rdx = t50;

    // 0x140cd6e20: mov r14, rdi
    r14 = v4469;

    // 0x140cd6e23: xor r14, rbx
    r14 = v4530;

    // 0x140cd6e2a: mov rcx, r14
    rcx = v4541;

    // 0x140cd6e31: mov r11, r14
    r11 = v4541;

    // 0x140cd6e42: imul rdx, qword ptr [rbp - 0x30]
    rdx = v4511;

    // 0x140cd6e6a: mov r14, rdi
    r14 = v4469;

    // 0x140cd6e6d: mov r13, rdi
    r13 = v4469;

    // 0x140cd6e70: xor r14, r9
    r14 = v4621;

    // 0x140cd6e77: mov rcx, r14
    rcx = v4634;

    // 0x140cd6e7e: mov r15, r14
    r15 = v4634;

    // 0x140cd6e88: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2673;

    // 0x140cd6e8c: mov rdi, qword ptr [rcx]
    rdi = v2710;

    // 0x140cd6e93: mov rdi, qword ptr [rcx + 8]
    rdi = v2048;

    // 0x140cd6e9e: mov rdi, qword ptr [rcx + 0x30]
    rdi = v2050;

    // 0x140cd6ea6: mov rdi, qword ptr [rcx + 0x50]
    rdi = v2054;

    // 0x140cd6eae: mov rdi, qword ptr [rcx + 0xe8]
    rdi = v2051;

    // 0x140cd6ebc: mov rdi, qword ptr [rcx + 0x100]
    rdi = v2055;

    // 0x140cd6eca: mov rdi, qword ptr [rcx + 0x170]
    rdi = v2049;

    // 0x140cd6ee2: mov r12, qword ptr [rbp - 0x80]
    r12 = v3335;

    // 0x140cd6f01: mov rdi, rcx
    rdi = v4791;

    // 0x140cd6f15: mov r10, r13
    r10 = v4625;

    // 0x140cd6f18: xor r10, r9
    r10 = v4811;

    // 0x140cd6f1f: mov rcx, r10
    rcx = v4822;

    // 0x140cd6f26: mov r14, r10
    r14 = v4822;

    // 0x140cd6f59: add rdx, rsi
    rdx = t51;

    // 0x140cd6f5c: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3186;

    // 0x140cd6f62: mov rdi, rcx
    rdi = v4922;

    // 0x140cd6f69: mov r11, qword ptr [rbp - 0x18]
    r11 = v3115;

    // 0x140cd6f7e: mov r9, r13
    r9 = v4625;

    // 0x140cd6f81: xor r9, rsi
    r9 = v4962;

    // 0x140cd6f88: mov rcx, r9
    rcx = v4973;

    // 0x140cd6f8f: mov r10, r9
    r10 = v4973;

    // 0x140cd6fb5: sub r13, rdx
    r13 = t52;

    // 0x140cd6fbc: mov rcx, r10
    rcx = v5013;

    // 0x140cd6fbf: sub rcx, rdx
    rcx = t53;

    // 0x140cd6fc2: sub rcx, r13
    rcx = v5047;

    // 0x140cd6fcf: add r10, rcx
    r10 = t54;

    // 0x140cd6fde: add rcx, rdx
    rcx = v4912;

    // 0x140cd6feb: sub r11, rcx
    r11 = t55;

    // 0x140cd6ff8: mov r12, qword ptr [rbp - 0x70]
    r12 = v4704;

    // 0x140cd6ffc: mov rsi, r12
    rsi = v5110;

    // 0x140cd6fff: xor rsi, rbx
    rsi = t56;

    // 0x140cd7002: imul rsi, rbx
    rsi = t57;

    // 0x140cd7006: mov rcx, rsi
    rcx = v5121;

    // 0x140cd7009: shr rcx, 0x3c
    rcx = t58;

    // 0x140cd700d: mov r9, rsi
    r9 = v5121;

    // 0x140cd7010: shr r9, 0x20
    r9 = t59;

    // 0x140cd7014: shr r9, cl
    r9 = t60;

    // 0x140cd7017: xor r9, rsi
    r9 = t61;

    // 0x140cd7024: mov r15, r12
    r15 = v5110;

    // 0x140cd7027: xor r15, r14
    r15 = t62;

    // 0x140cd702a: imul r15, r14
    r15 = t63;

    // 0x140cd702e: mov rcx, r15
    rcx = v5168;

    // 0x140cd7031: shr rcx, 0x3c
    rcx = t64;

    // 0x140cd7035: mov rsi, r15
    rsi = v5168;

    // 0x140cd7038: shr rsi, 0x20
    rsi = t65;

    // 0x140cd703c: shr rsi, cl
    rsi = t66;

    // 0x140cd703f: imul r9, rbx
    r9 = t67;

    // 0x140cd7043: xor rsi, r15
    rsi = t68;

    // 0x140cd7046: imul rsi, r14
    rsi = t69;

    // 0x140cd704a: xor r9, rsi
    r9 = t70;

    // 0x140cd7057: mov r14, r12
    r14 = v5110;

    // 0x140cd705a: xor r14, rbx
    r14 = t71;

    // 0x140cd705d: imul r14, rbx
    r14 = t72;

    // 0x140cd7061: mov rcx, r14
    rcx = v5230;

    // 0x140cd7064: shr rcx, 0x3c
    rcx = t73;

    // 0x140cd7068: mov r15, r14
    r15 = v5230;

    // 0x140cd706b: shr r15, 0x20
    r15 = t74;

    // 0x140cd706f: shr r15, cl
    r15 = t75;

    // 0x140cd707c: xor rcx, r9
    rcx = t76;

    // 0x140cd707f: xor r15, r14
    r15 = t77;

    // 0x140cd7082: imul r15, rbx
    r15 = t78;

    // 0x140cd7086: xor r15, rsi
    r15 = t79;

    // 0x140cd7093: xor r9, r15
    r9 = t80;

    // 0x140cd7096: or r9, rcx
    r9 = t81;

    // 0x140cd70a3: mov r14, r12
    r14 = v5110;

    // 0x140cd70a6: xor r14, rbx
    r14 = t82;

    // 0x140cd70a9: imul r14, rbx
    r14 = t83;

    // 0x140cd70ad: mov rcx, r14
    rcx = v5313;

    // 0x140cd70b0: shr rcx, 0x3c
    rcx = t84;

    // 0x140cd70b4: mov r15, r14
    r15 = v5313;

    // 0x140cd70b7: shr r15, 0x20
    r15 = t85;

    // 0x140cd70bb: shr r15, cl
    r15 = t86;

    // 0x140cd70be: xor r15, r14
    r15 = t87;

    // 0x140cd70c1: imul r15, rbx
    r15 = t88;

    // 0x140cd70c5: xor r15, rsi
    r15 = t89;

    // 0x140cd70d2: xor rcx, r15
    rcx = t90;

    // 0x140cd70d5: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3154;

    // 0x140cd70eb: or rcx, r9
    rcx = t91;

    // 0x140cd70ee: sete dil
    rdi = t92;

    // 0x140cd70fc: mov rbx, r12
    rbx = v5110;

    // 0x140cd70ff: xor rbx, r9
    rbx = t93;

    // 0x140cd7102: imul rbx, r9
    rbx = t94;

    // 0x140cd7106: mov rcx, rbx
    rcx = v5424;

    // 0x140cd7109: shr rcx, 0x3c
    rcx = t95;

    // 0x140cd710d: mov r14, rbx
    r14 = v5424;

    // 0x140cd7110: shr r14, 0x20
    r14 = t96;

    // 0x140cd7114: shr r14, cl
    r14 = t97;

    // 0x140cd7117: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3861;

    // 0x140cd711b: mov r15, qword ptr [rbp - 0x48]
    r15 = v4016;

    // 0x140cd712a: mov r12, qword ptr [rax + rcx]
    r12 = v4758;

    // 0x140cd712e: xor r14, rbx
    r14 = t98;

    // 0x140cd7131: imul r14, r9
    r14 = t99;

    // 0x140cd7135: xor r14, rsi
    r14 = t100;

    // 0x140cd713c: mov rax, r14
    rax = v5483;

    // 0x140cd713f: sub rax, rdx
    rax = t101;

    // 0x140cd7142: sub rax, r13
    rax = v5503;

    // 0x140cd7145: sub rax, r10
    rax = v5511;

    // 0x140cd7148: sub rax, r11
    rax = v5519;

    // 0x140cd7155: add rsi, rax
    rsi = t102;

    // 0x140cd7162: mov r9, r12
    r9 = v5470;

    // 0x140cd7165: xor r9, r8
    r9 = v5545;

    // 0x140cd716c: mov rcx, r9
    rcx = v5556;

    // 0x140cd7173: mov rax, r9
    rax = v5556;

    // 0x140cd7187: mov r14, r12
    r14 = v5470;

    // 0x140cd718a: xor r14, rbx
    r14 = v5585;

    // 0x140cd7191: mov rcx, r14
    rcx = v5596;

    // 0x140cd7198: mov r15, r14
    r15 = v5596;

    // 0x140cd71ca: mov r15, r12
    r15 = v5470;

    // 0x140cd71cd: mov rbx, r12
    rbx = v5470;

    // 0x140cd71d0: xor rbx, r9
    rbx = v5663;

    // 0x140cd71d7: mov rcx, rbx
    rcx = v5676;

    // 0x140cd71de: mov r14, rbx
    r14 = v5676;

    // 0x140cd71ff: mov r12, rdi
    r12 = v5411;

    // 0x140cd7202: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3154;

    // 0x140cd7214: or rcx, r8
    rcx = v5656;

    // 0x140cd7224: mov r9, r15
    r9 = v5665;

    // 0x140cd722e: xor r9, r8
    r9 = v5767;

    // 0x140cd7235: mov rcx, r9
    rcx = v5789;

    // 0x140cd723c: mov r14, r9
    r14 = v5789;

    // 0x140cd7270: mov rbx, r8
    rbx = v5859;

    // 0x140cd727d: mov r9, r15
    r9 = v5665;

    // 0x140cd7280: xor r9, r8
    r9 = v5868;

    // 0x140cd7287: mov rcx, r9
    rcx = v5879;

    // 0x140cd728e: mov rdi, r9
    rdi = v5879;

    // 0x140cd72a6: mov rax, rdi
    rax = v5919;

    // 0x140cd72a9: sub rax, rdx
    rax = t103;

    // 0x140cd72ac: sub rax, r13
    rax = v5939;

    // 0x140cd72af: sub rax, r10
    rax = v5947;

    // 0x140cd72b2: sub rax, r11
    rax = v5955;

    // 0x140cd72b5: sub rax, rsi
    rax = v5963;

    // 0x140cd72c2: add rcx, rax
    rcx = t104;

    // 0x140cd72c5: add rdx, qword ptr [rbp - 0x78]
    rdx = t105;

    // 0x140cd72c9: add rdx, qword ptr [rbp - 8]
    rdx = v5989;

    // 0x140cd72cd: add rdx, r11
    rdx = v5997;

    // 0x140cd72d0: add rdx, rsi
    rdx = v6005;

    // 0x140cd72dd: add rax, rdx
    rax = t106;

    // 0x140cd72eb: add rax, rcx
    rax = v6023;

    // 0x140cd72fc: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2796;

    // 0x140cd731e: mov rax, rcx
    rax = v6097;

    // 0x140cd7321: mov r11, rcx
    r11 = v6097;

    // 0x140cd732b: mov r8, qword ptr [rbp - 0xb8]
    r8 = v4678;

    // 0x140cd7332: sub rax, r8
    rax = t107;

    // 0x140cd7335: mov r10, qword ptr [rbp - 0x30]
    r10 = v3736;

    // 0x140cd7339: imul rax, r10
    rax = v6122;

    // 0x140cd734a: add r8, rax
    r8 = t108;

    // 0x140cd734d: sub rcx, r8
    rcx = t109;

    // 0x140cd735a: add r14, rcx
    r14 = t110;

    // 0x140cd7362: add rax, r14
    rax = v6132;

    // 0x140cd7365: neg rax
    rax = t111;

    // 0x140cd7368: mov rcx, rax
    rcx = v6183;

    // 0x140cd737d: sub rdx, r8
    rdx = t112;

    // 0x140cd7380: sub rdx, r14
    rdx = v6206;

    // 0x140cd7383: sub rdx, rcx
    rdx = v6214;

    // 0x140cd7390: add rsi, rdx
    rsi = t113;

    // 0x140cd7393: add r14, r8
    r14 = v6145;

    // 0x140cd7396: sub rax, rcx
    rax = v6183;

    // 0x140cd7399: add r14, rcx
    r14 = v6240;

    // 0x140cd73a1: sub rax, rsi
    rax = v6248;

    // 0x140cd73a4: add r14, rsi
    r14 = v6256;

    // 0x140cd73a7: or rbx, r12
    rbx = v5736;

    // 0x140cd73b2: add r14, rax
    r14 = v6276;

    // 0x140cd73dc: mov r9, rdi
    r9 = v6067;

    // 0x140cd73df: mov r8, qword ptr [rbp - 0x28]
    r8 = v4691;

    // 0x140cd73e3: sub rax, r8
    rax = t114;

    // 0x140cd73f0: add r15, rax
    r15 = t115;

    // 0x140cd7408: add r15, rcx
    r15 = t116;

    // 0x140cd740b: mov rsi, qword ptr [rbp - 0x58]
    rsi = v2794;

    // 0x140cd7428: imul r15, r10
    r15 = v6390;

    // 0x140cd742c: add r8, r15
    r8 = t117;

    // 0x140cd7449: mov rax, rcx
    rax = v6504;

    // 0x140cd7450: or rdi, rax
    rdi = v6514;

    // 0x140cd749a: mov rdi, rsi
    rdi = v6619;

    // 0x140cd74a1: or r11, rdi
    r11 = v6638;

    // 0x140cd74ce: btr r11, 0x3f
    r11 = v6645;

    // 0x140cd74d3: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6449;

    // 0x140cd74d7: sub r11, rcx
    r11 = t118;

    // 0x140cd74da: add r11, rax
    r11 = v6743;

    // 0x140cd74dd: mov r8, qword ptr [rbp - 0x38]
    r8 = v4922;

    // 0x140cd74e5: add rcx, r11
    rcx = v6741;

    // 0x140cd74e8: add r11, r15
    r11 = v6445;

    // 0x140cd74eb: mov rax, qword ptr [rbp - 0x18]
    rax = v4944;

    // 0x140cd74ef: mov r10, qword ptr [rbp - 0x20]
    r10 = v5380;

    // 0x140cd74f3: or rax, r10
    rax = v6783;

    // 0x140cd74f6: mov rdx, qword ptr [rbp - 8]
    rdx = v6284;

    // 0x140cd74fa: or rdx, rax
    rdx = v6785;

    // 0x140cd7501: neg r11
    r11 = t119;

    // 0x140cd7508: add r11, rcx
    r11 = v6765;

    // 0x140cd7519: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v4717;

    // 0x140cd7520: sub rdx, rcx
    rdx = t120;

    // 0x140cd752d: add rsi, rdx
    rsi = t121;

    // 0x140cd7532: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v4871;

    // 0x140cd7540: mov r13, qword ptr [rbp - 0x60]
    r13 = v2673;

    // 0x140cd7544: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6046;

    // 0x140cd7557: mov rdi, qword ptr [rbp - 0x68]
    rdi = v4608;

    // 0x140cd755d: or rdi, qword ptr [rbp - 0x120]
    rdi = v3216;

    // 0x140cd7575: mov r14, qword ptr [rbp - 0x58]
    r14 = v2794;

    // 0x140cd7579: sub r9, r14
    r9 = v6379;

    // 0x140cd757c: imul r9, qword ptr [rbp - 0x30]
    r9 = v6955;

    // 0x140cd7581: lea rdx, [r14 + r9]
    rdx = v6963;

    // 0x140cd7585: mov r12, qword ptr [rbp - 0x80]
    r12 = v3335;

    // 0x140cd7590: add r9, r12
    r9 = v6963;

    // 0x140cd759d: mov r15, qword ptr [rbp - 0xa8]
    r15 = v5665;

    // 0x140cd75a4: mov rbx, r15
    rbx = v6993;

    // 0x140cd75a7: xor rbx, r8
    rbx = v6991;

    // 0x140cd75ae: mov rcx, rbx
    rcx = v7004;

    // 0x140cd75b5: mov rdi, rbx
    rdi = v7004;

    // 0x140cd75d7: mov rbx, r15
    rbx = v6993;

    // 0x140cd75da: xor rbx, rax
    rbx = v7056;

    // 0x140cd75e1: mov rcx, rbx
    rcx = v7067;

    // 0x140cd75e8: mov r8, rbx
    r8 = v7067;

    // 0x140cd7609: add r12, rdx
    r12 = v6967;

    // 0x140cd760f: sub rax, r9
    rax = v7131;

    // 0x140cd761f: mov r15, qword ptr [rbp - 8]
    r15 = v6284;

    // 0x140cd7627: or r15, r10
    r15 = v6783;

    // 0x140cd762a: mov rbx, r10
    rbx = v6783;

    // 0x140cd762d: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4944;

    // 0x140cd7631: mov rax, qword ptr [rbp - 0x68]
    rax = v6925;

    // 0x140cd7635: or rax, rdi
    rax = v7174;

    // 0x140cd7638: or rax, r15
    rax = v7176;

    // 0x140cd763b: imul rsi, rax
    rsi = v6853;

    // 0x140cd763f: add r11, rsi
    r11 = t122;

    // 0x140cd7649: add r12, r9
    r12 = v7123;

    // 0x140cd764c: add r12, rcx
    r12 = v7213;

    // 0x140cd7656: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v4730;

    // 0x140cd765d: sub rcx, r14
    rcx = v7240;

    // 0x140cd7660: imul rcx, rax
    rcx = v7242;

    // 0x140cd7664: add rcx, r14
    rcx = v7250;

    // 0x140cd766e: mov rax, qword ptr [rbp - 0x100]
    rax = v3974;

    // 0x140cd7675: sub rax, qword ptr [rbp - 0x88]
    rax = t123;

    // 0x140cd767c: sub rax, qword ptr [rbp - 0xb0]
    rax = t124;

    // 0x140cd7683: mov rcx, rax
    rcx = v7283;

    // 0x140cd7690: add rax, rcx
    rax = t125;

    // 0x140cd7693: mov rdx, qword ptr [rbp - 0x118]
    rdx = v3719;

    // 0x140cd769a: or rdx, qword ptr [rbp - 0x130]
    rdx = v3528;

    // 0x140cd76a1: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3615;

    // 0x140cd76a8: or rcx, rdx
    rcx = v7305;

    // 0x140cd76ab: or rcx, rdi
    rcx = v7172;

    // 0x140cd76ae: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4922;

    // 0x140cd76b2: or rcx, rsi
    rcx = v7328;

    // 0x140cd76b5: or rcx, r15
    rcx = v7163;

    // 0x140cd76bc: add rcx, qword ptr [rbp - 0xa0]
    rcx = v6097;

    // 0x140cd76d8: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v4743;

    // 0x140cd76df: sub rax, rdx
    rax = t126;

    // 0x140cd76ec: add rcx, rax
    rcx = t127;

    // 0x140cd76ef: imul rcx, qword ptr [rbp - 0x30]
    rcx = v7388;

    // 0x140cd76f4: mov rax, qword ptr [rbp - 0x70]
    rax = v4704;

    // 0x140cd76f8: sub rax, rdx
    rax = t128;

    // 0x140cd76fb: sub rax, rcx
    rax = t129;

    // 0x140cd7702: add rax, rcx
    rax = v7396;

    // 0x140cd7705: add rdx, rax
    rdx = t130;

    // 0x140cd7708: neg rax
    rax = t131;

    // 0x140cd7710: add rax, rdx
    rax = v7430;

    // 0x140cd7724: add rdx, qword ptr [rbp - 0x110]
    rdx = t132;

    // 0x140cd772b: mov rsi, qword ptr [rbp - 0x108]
    rsi = v4379;

    // 0x140cd7732: imul rdx, rsi
    rdx = t133;

    // 0x140cd7736: mov r12, qword ptr [rbp - 0x78]
    r12 = v4665;

    // 0x140cd773a: lea rcx, [r12 + rdx]
    rcx = t134;

    // 0x140cd7748: sub rax, rcx
    rax = t135;

    // 0x140cd774f: add rdx, rax
    rdx = v7481;

    // 0x140cd775c: imul r8, rsi
    r8 = t136;

    // 0x140cd776a: imul rsi, rdi
    rsi = t137;

    // 0x140cd776e: mov r9, qword ptr [rbp - 0x138]
    r9 = v3937;

    // 0x140cd7775: add rsi, r9
    rsi = t138;

    // 0x140cd7778: sub r9, rdx
    r9 = t139;

    // 0x140cd777b: mov r10, qword ptr [rbp - 0x50]
    r10 = v5483;

    // 0x140cd777f: sub r10, rdx
    r10 = t140;

    // 0x140cd778c: add rdx, r9
    rdx = t141;

    // 0x140cd778f: mov r15, rbx
    r15 = v7170;

    // 0x140cd7796: sub r10, rdx
    r10 = v7543;

    // 0x140cd7799: mov r11, r10
    r11 = v7567;

    // 0x140cd77a6: add r10, r11
    r10 = t142;

    // 0x140cd77a9: add r9, qword ptr [rbp - 0x48]
    r9 = t143;

    // 0x140cd77ad: mov r14, qword ptr [rbp - 0xc0]
    r14 = v5736;

    // 0x140cd77b8: sub r9, rdx
    r9 = v7587;

    // 0x140cd77bb: sub r9, r10
    r9 = v7601;

    // 0x140cd77c8: add r11, r9
    r11 = t144;

    // 0x140cd77cb: add rax, rcx
    rax = v7487;

    // 0x140cd77ce: add rax, rdx
    rax = v7627;

    // 0x140cd77d1: add rax, r10
    rax = v7635;

    // 0x140cd77de: add rcx, rax
    rcx = t145;

    // 0x140cd77e1: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v5866;

    // 0x140cd77ec: add rcx, r11
    rcx = v7653;

    // 0x140cd783d: add rax, r8
    rax = t146;

    // 0x140cd7840: imul rax, qword ptr [rbp - 0x30]
    rax = v7743;

    // 0x140cd7845: sub r8, rax
    r8 = t147;

    // 0x140cd7852: add rcx, r8
    rcx = t148;

    // 0x140cd785a: sub r8, rcx
    r8 = v7755;

    // 0x140cd7867: add rdx, r8
    rdx = t149;

    // 0x140cd786f: sub r8, rdx
    r8 = v7777;

    // 0x140cd787c: add r9, r8
    r9 = t150;

    // 0x140cd7883: sub r8, r9
    r8 = v7799;

    // 0x140cd7886: add rdi, r8
    rdi = t151;

    // 0x140cd788d: sub r8, rdi
    r8 = v7821;

    // 0x140cd789a: add r10, r8
    r10 = t152;

    // 0x140cd78a1: add rsi, rax
    rsi = t153;

    // 0x140cd78a4: add rsi, rcx
    rsi = v7863;

    // 0x140cd78a7: add rsi, rdx
    rsi = v7871;

    // 0x140cd78aa: add rsi, r9
    rsi = v7879;

    // 0x140cd78ad: add rsi, rdi
    rsi = v7887;

    // 0x140cd78b0: add rsi, r10
    rsi = v7895;

    // 0x140cd78bd: add rax, rsi
    rax = t154;

    // 0x140cd78c0: add rax, qword ptr [rbp - 0x10]
    rax = t155;

    // 0x140cd78c4: mov r12, r13
    r12 = v6877;

    // 0x140cd78ce: pop rbp
    rbp = v2057;

    // 0x140434018: mov rsp, r12
    rsp = v7929;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6306;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6824;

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
    r9 = v7194;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7221;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7254;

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
    rdi = v7348;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7450;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14027c200: mov rax, rcx
    rax = v7957;

    // 0x14027c203: movzx edx, dl
    rdx = t156;

    // 0x14027c210: imul rdx, r9
    rdx = t157;

    // 0x14027c214: movq xmm0, rdx
    zmm0 = t158;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = t159;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fef70;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272026: xor r8b, r8b
    r8 = t160;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = t161;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t162;
    *(uint8_t*)0x7fff001fee4e = t163;
    *(uint8_t*)0x7fff001fee4d = t164;
    *(uint8_t*)0x7fff001fee4c = t165;
    *(uint8_t*)0x7fff001fee4b = t166;
    *(uint8_t*)0x7fff001fee4a = t167;
    *(uint8_t*)0x7fff001fee49 = t168;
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
    *(uint8_t*)0x7fff001fee77 = t169;
    *(uint8_t*)0x7fff001fee76 = t170;
    *(uint8_t*)0x7fff001fee75 = t171;
    *(uint8_t*)0x7fff001fee74 = t172;
    *(uint8_t*)0x7fff001fee73 = t173;
    *(uint8_t*)0x7fff001fee72 = t174;
    *(uint8_t*)0x7fff001fee71 = t175;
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
    *(uint8_t*)0x7fff001fee97 = t176;
    *(uint8_t*)0x7fff001fee96 = t177;
    *(uint8_t*)0x7fff001fee95 = t178;
    *(uint8_t*)0x7fff001fee94 = t179;
    *(uint8_t*)0x7fff001fee93 = t180;
    *(uint8_t*)0x7fff001fee92 = t181;
    *(uint8_t*)0x7fff001fee91 = t182;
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
    *(uint8_t*)0x7fff001feecf = t183;
    *(uint8_t*)0x7fff001feece = t184;
    *(uint8_t*)0x7fff001feecd = t185;
    *(uint8_t*)0x7fff001feecc = t186;
    *(uint8_t*)0x7fff001feecb = t187;
    *(uint8_t*)0x7fff001feeca = t188;
    *(uint8_t*)0x7fff001feec9 = t189;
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
    *(uint8_t*)0x7fff001fee27 = t190;
    *(uint8_t*)0x7fff001fee26 = t191;
    *(uint8_t*)0x7fff001fee25 = t192;
    *(uint8_t*)0x7fff001fee24 = t193;
    *(uint8_t*)0x7fff001fee23 = t194;
    *(uint8_t*)0x7fff001fee22 = t195;
    *(uint8_t*)0x7fff001fee21 = t196;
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
    *(uint8_t*)0x7fff001fef2f = t197;
    *(uint8_t*)0x7fff001fef2e = t198;
    *(uint8_t*)0x7fff001fef2d = t199;
    *(uint8_t*)0x7fff001fef2c = t200;
    *(uint8_t*)0x7fff001fef2b = t201;
    *(uint8_t*)0x7fff001fef2a = t202;
    *(uint8_t*)0x7fff001fef29 = t203;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t204;
    *(uint8_t*)0x7fff001fef3e = t205;
    *(uint8_t*)0x7fff001fef3d = t206;
    *(uint8_t*)0x7fff001fef3c = t207;
    *(uint8_t*)0x7fff001fef3b = t208;
    *(uint8_t*)0x7fff001fef3a = t209;
    *(uint8_t*)0x7fff001fef39 = t210;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t211;
    *(uint8_t*)0x7fff001fef46 = t212;
    *(uint8_t*)0x7fff001fef45 = t213;
    *(uint8_t*)0x7fff001fef44 = t214;
    *(uint8_t*)0x7fff001fef43 = t215;
    *(uint8_t*)0x7fff001fef42 = t216;
    *(uint8_t*)0x7fff001fef41 = t217;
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
    *(uint8_t*)0x7fff001fef67 = t218;
    *(uint8_t*)0x7fff001fef66 = t219;
    *(uint8_t*)0x7fff001fef65 = t220;
    *(uint8_t*)0x7fff001fef64 = t221;
    *(uint8_t*)0x7fff001fef63 = t222;
    *(uint8_t*)0x7fff001fef62 = t223;
    *(uint8_t*)0x7fff001fef61 = t224;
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
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t225;
    *(uint8_t*)0x7fff001fef96 = t226;
    *(uint8_t*)0x7fff001fef95 = t227;
    *(uint8_t*)0x7fff001fef94 = t228;
    *(uint8_t*)0x7fff001fef93 = t229;
    *(uint8_t*)0x7fff001fef92 = t230;
    *(uint8_t*)0x7fff001fef91 = t231;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t232;
    *(uint8_t*)0x7fff001fef9e = t233;
    *(uint8_t*)0x7fff001fef9d = t234;
    *(uint8_t*)0x7fff001fef9c = t235;
    *(uint8_t*)0x7fff001fef9b = t236;
    *(uint8_t*)0x7fff001fef9a = t237;
    *(uint8_t*)0x7fff001fef99 = t238;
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
    *(uint8_t*)0x7fff001fefb7 = t239;
    *(uint8_t*)0x7fff001fefb6 = t240;
    *(uint8_t*)0x7fff001fefb5 = t241;
    *(uint8_t*)0x7fff001fefb4 = t242;
    *(uint8_t*)0x7fff001fefb3 = t243;
    *(uint8_t*)0x7fff001fefb2 = t244;
    *(uint8_t*)0x7fff001fefb1 = t245;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403dedc2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140132e49: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140132e5a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140cd6853: push rbp
    *(uint8_t*)0x7fff001fee37 = t218;
    *(uint8_t*)0x7fff001fee36 = t219;
    *(uint8_t*)0x7fff001fee35 = t220;
    *(uint8_t*)0x7fff001fee34 = t221;
    *(uint8_t*)0x7fff001fee33 = t222;
    *(uint8_t*)0x7fff001fee32 = t223;
    *(uint8_t*)0x7fff001fee31 = t224;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140cd6934: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v2856;

    // 0x140cd6986: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cd699c: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3115;

    // 0x140cd69ac: cmp rax, r9
    *(bytes<0>*)<sym> = 0x7bbde7e311737d48;

    // 0x140cd69b6: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3154;

    // 0x140cd69c6: cmp rax, r9
    *(bytes<0>*)<sym> = 0xa8bcfd2552b149d6;

    // 0x140cd69cd: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v3186;

    // 0x140cd69de: cmp rax, r9
    *(bytes<0>*)<sym> = 0xa8bcfd2552b149d5;

    // 0x140cd69e5: mov qword ptr [rbp - 0x120], r11
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3216;

    // 0x140cd6a0c: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xf0;
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x140cd6a21: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v2794;

    // 0x140cd6a2b: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3335;

    // 0x140cd6a82: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xee;
    *(uint64_t*)0x7fff001fedd0 = v2673;

    // 0x140cd6acb: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3528;

    // 0x140cd6b15: mov qword ptr [rbp - 0x128], r14
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3615;

    // 0x140cd6b62: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cd6b69: mov qword ptr [rbp - 0x118], r15
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3719;

    // 0x140cd6b7e: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3736;

    // 0x140cd6be2: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3861;

    // 0x140cd6bf3: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x4c;
    *(uint8_t*)0x7fff001fedf6 = 0xcb;
    *(uint8_t*)0x7fff001fedf5 = 0xb2;
    *(uint8_t*)0x7fff001fedf4 = 0x79;
    *(uint8_t*)0x7fff001fedf3 = 0x4b;
    *(uint8_t*)0x7fff001fedf2 = 0xc5;
    *(uint8_t*)0x7fff001fedf1 = 0x76;
    *(uint64_t*)0x7fff001fedf0 = v2796;

    // 0x140cd6c22: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x40;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x3d;
    *(uint64_t*)0x7fff001fecf8 = v3937;

    // 0x140cd6c6f: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v4016;

    // 0x140cd6d29: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t246;
    *(uint8_t*)0x7fff001fed36 = t247;
    *(uint8_t*)0x7fff001fed35 = t248;
    *(uint8_t*)0x7fff001fed34 = t249;
    *(uint8_t*)0x7fff001fed33 = t250;
    *(uint8_t*)0x7fff001fed32 = t251;
    *(uint8_t*)0x7fff001fed31 = t252;
    *(uint64_t*)0x7fff001fed30 = v3974;

    // 0x140cd6d3d: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = t253;
    *(uint8_t*)0x7fff001fed26 = t254;
    *(uint8_t*)0x7fff001fed25 = t255;
    *(uint8_t*)0x7fff001fed24 = t256;
    *(uint8_t*)0x7fff001fed23 = t257;
    *(uint8_t*)0x7fff001fed22 = t258;
    *(uint8_t*)0x7fff001fed21 = t259;
    *(uint64_t*)0x7fff001fed20 = v4264;

    // 0x140cd6d8f: cmp r12, rcx
    *(bytes<0>*)<sym> = t260;

    // 0x140cd6d9a: and ecx, ebx
    *(bytes<0>*)<sym> = t261;

    // 0x140cd6d9f: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t262;
    *(uint8_t*)0x7fff001fed2e = t263;
    *(uint8_t*)0x7fff001fed2d = t264;
    *(uint8_t*)0x7fff001fed2c = t265;
    *(uint8_t*)0x7fff001fed2b = t266;
    *(uint8_t*)0x7fff001fed2a = t267;
    *(uint8_t*)0x7fff001fed29 = t268;
    *(uint64_t*)0x7fff001fed28 = v4379;

    // 0x140cd6e5c: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v4608;

    // 0x140cd6e8f: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0xba;
    *(uint8_t*)0x7fff001fedbe = 0x1f;
    *(uint8_t*)0x7fff001fedbd = 0xb;
    *(uint8_t*)0x7fff001fedbc = 0x17;
    *(uint8_t*)0x7fff001fedbb = 0x3c;
    *(uint8_t*)0x7fff001fedba = 0x6f;
    *(uint8_t*)0x7fff001fedb9 = 0x5c;
    *(uint64_t*)0x7fff001fedb8 = v4665;

    // 0x140cd6e97: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t269;
    *(uint8_t*)0x7fff001fed7e = t270;
    *(uint8_t*)0x7fff001fed7d = t271;
    *(uint8_t*)0x7fff001fed7c = t272;
    *(uint8_t*)0x7fff001fed7b = t273;
    *(uint8_t*)0x7fff001fed7a = t274;
    *(uint8_t*)0x7fff001fed79 = t275;
    *(uint64_t*)0x7fff001fed78 = v4678;

    // 0x140cd6ea2: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t276;
    *(uint8_t*)0x7fff001fee0e = t277;
    *(uint8_t*)0x7fff001fee0d = t278;
    *(uint8_t*)0x7fff001fee0c = t279;
    *(uint8_t*)0x7fff001fee0b = t280;
    *(uint8_t*)0x7fff001fee0a = t281;
    *(uint8_t*)0x7fff001fee09 = t282;
    *(uint64_t*)0x7fff001fee08 = v4691;

    // 0x140cd6eaa: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t283;
    *(uint8_t*)0x7fff001fedc6 = t284;
    *(uint8_t*)0x7fff001fedc5 = t285;
    *(uint8_t*)0x7fff001fedc4 = t286;
    *(uint8_t*)0x7fff001fedc3 = t287;
    *(uint8_t*)0x7fff001fedc2 = t288;
    *(uint8_t*)0x7fff001fedc1 = t289;
    *(uint64_t*)0x7fff001fedc0 = v4704;

    // 0x140cd6eb5: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t290;
    *(uint8_t*)0x7fff001fed56 = t291;
    *(uint8_t*)0x7fff001fed55 = t292;
    *(uint8_t*)0x7fff001fed54 = t293;
    *(uint8_t*)0x7fff001fed53 = t294;
    *(uint8_t*)0x7fff001fed52 = t295;
    *(uint8_t*)0x7fff001fed51 = t296;
    *(uint64_t*)0x7fff001fed50 = v4717;

    // 0x140cd6ec3: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t297;
    *(uint8_t*)0x7fff001fed4e = t298;
    *(uint8_t*)0x7fff001fed4d = t299;
    *(uint8_t*)0x7fff001fed4c = t300;
    *(uint8_t*)0x7fff001fed4b = t301;
    *(uint8_t*)0x7fff001fed4a = t302;
    *(uint8_t*)0x7fff001fed49 = t303;
    *(uint64_t*)0x7fff001fed48 = v4730;

    // 0x140cd6ed1: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t304;
    *(uint8_t*)0x7fff001fed46 = t305;
    *(uint8_t*)0x7fff001fed45 = t306;
    *(uint8_t*)0x7fff001fed44 = t307;
    *(uint8_t*)0x7fff001fed43 = t308;
    *(uint8_t*)0x7fff001fed42 = t309;
    *(uint8_t*)0x7fff001fed41 = t310;
    *(uint64_t*)0x7fff001fed40 = v4743;

    // 0x140cd6ee6: mov qword ptr [rcx + r10], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4758;

    // 0x140cd6f04: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0xc8;
    *(uint8_t*)0x7fff001fed5e = 0x88;
    *(uint8_t*)0x7fff001fed5d = 0x9c;
    *(uint8_t*)0x7fff001fed5c = 0x2c;
    *(uint8_t*)0x7fff001fed5b = 0xe4;
    *(uint8_t*)0x7fff001fed5a = 0xf9;
    *(uint8_t*)0x7fff001fed59 = 0xf3;
    *(uint64_t*)0x7fff001fed58 = v4791;

    // 0x140cd6f47: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x62;
    *(uint8_t*)0x7fff001fed66 = 0xcc;
    *(uint8_t*)0x7fff001fed65 = 0x54;
    *(uint8_t*)0x7fff001fed64 = 0x2c;
    *(uint8_t*)0x7fff001fed63 = 0x4c;
    *(uint8_t*)0x7fff001fed62 = 0x42;
    *(uint8_t*)0x7fff001fed61 = 0xb6;
    *(uint64_t*)0x7fff001fed60 = v4871;

    // 0x140cd6f65: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4922;

    // 0x140cd6f70: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4944;

    // 0x140cd6fa4: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = 0x4f;
    *(uint8_t*)0x7fff001fed3e = 0xf3;
    *(uint8_t*)0x7fff001fed3d = 0x2e;
    *(uint8_t*)0x7fff001fed3c = 0xc0;
    *(uint8_t*)0x7fff001fed3b = 0xc;
    *(uint8_t*)0x7fff001fed3a = 0x87;
    *(uint8_t*)0x7fff001fed39 = 0xca;
    *(uint64_t*)0x7fff001fed38 = v5013;

    // 0x140cd6fda: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v5077;

    // 0x140cd70e1: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5380;

    // 0x140cd711f: mov qword ptr [r8 + rcx], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x27;
    *(uint8_t*)0x7fff001ff009 = 0xc2;
    *(uint64_t*)0x7fff001ff008 = v5455;

    // 0x140cd7138: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = t311;
    *(uint8_t*)0x7fff001fede6 = t312;
    *(uint8_t*)0x7fff001fede5 = t313;
    *(uint8_t*)0x7fff001fede4 = t314;
    *(uint8_t*)0x7fff001fede3 = t315;
    *(uint8_t*)0x7fff001fede2 = t316;
    *(uint8_t*)0x7fff001fede1 = t317;
    *(uint64_t*)0x7fff001fede0 = v5483;

    // 0x140cd720d: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5736;

    // 0x140cd7227: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5665;

    // 0x140cd725d: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cd72a2: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x2c;
    *(uint8_t*)0x7fff001fedee = 0x38;
    *(uint8_t*)0x7fff001feded = 0xa0;
    *(uint8_t*)0x7fff001fedec = 0x1a;
    *(uint8_t*)0x7fff001fedeb = 0xaa;
    *(uint8_t*)0x7fff001fedea = 0xdd;
    *(uint8_t*)0x7fff001fede9 = 0x50;
    *(uint64_t*)0x7fff001fede8 = v5919;

    // 0x140cd72e0: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5866;

    // 0x140cd72ee: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t318;
    *(uint8_t*)0x7fff001fee26 = t319;
    *(uint8_t*)0x7fff001fee25 = t320;
    *(uint8_t*)0x7fff001fee24 = t321;
    *(uint8_t*)0x7fff001fee23 = t322;
    *(uint8_t*)0x7fff001fee22 = t323;
    *(uint8_t*)0x7fff001fee21 = t324;
    *(uint64_t*)0x7fff001fee20 = v6046;

    // 0x140cd7303: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0xef;
    *(uint8_t*)0x7fff001fed86 = 0x1b;
    *(uint8_t*)0x7fff001fed85 = 0x96;
    *(uint8_t*)0x7fff001fed84 = 0x31;
    *(uint8_t*)0x7fff001fed83 = 0xa1;
    *(uint8_t*)0x7fff001fed82 = 0xeb;
    *(uint8_t*)0x7fff001fed81 = 0x15;
    *(uint64_t*)0x7fff001fed80 = v6069;

    // 0x140cd7324: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xf3;
    *(uint64_t*)0x7fff001fed90 = v6097;

    // 0x140cd73aa: mov qword ptr [rbp - 8], rbx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6284;

    // 0x140cd742f: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t325;
    *(uint8_t*)0x7fff001fee0e = t326;
    *(uint8_t*)0x7fff001fee0d = t327;
    *(uint8_t*)0x7fff001fee0c = t328;
    *(uint8_t*)0x7fff001fee0b = t329;
    *(uint8_t*)0x7fff001fee0a = t330;
    *(uint8_t*)0x7fff001fee09 = t331;
    *(uint64_t*)0x7fff001fee08 = v6449;

    // 0x140cd7435: cmp ecx, 0x7f
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cd743e: cmp edi, ecx
    *(bytes<0>*)<sym> = 0xffffff81;

    // 0x140cd746a: cmp ecx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cd74b6: test edx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cd74bd: cmp esi, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cd74fd: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6794;

    // 0x140cd7548: mov qword ptr [r13], rdi
    *(uint8_t*)0x7fff001fee47 = t332;
    *(uint8_t*)0x7fff001fee46 = t333;
    *(uint8_t*)0x7fff001fee45 = t334;
    *(uint8_t*)0x7fff001fee44 = t335;
    *(uint8_t*)0x7fff001fee43 = t336;
    *(uint8_t*)0x7fff001fee42 = t337;
    *(uint8_t*)0x7fff001fee41 = t338;
    *(uint64_t*)0x7fff001fee40 = v6879;

    // 0x140cd754c: mov qword ptr [r13 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t339;
    *(uint8_t*)0x7fff001fee4e = t340;
    *(uint8_t*)0x7fff001fee4d = t341;
    *(uint8_t*)0x7fff001fee4c = t342;
    *(uint8_t*)0x7fff001fee4b = t343;
    *(uint8_t*)0x7fff001fee4a = t344;
    *(uint8_t*)0x7fff001fee49 = t345;
    *(uint64_t*)0x7fff001fee48 = v6306;

    // 0x140cd7550: mov qword ptr [r13 + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t346;
    *(uint8_t*)0x7fff001fee76 = t347;
    *(uint8_t*)0x7fff001fee75 = t348;
    *(uint8_t*)0x7fff001fee74 = t349;
    *(uint8_t*)0x7fff001fee73 = t350;
    *(uint8_t*)0x7fff001fee72 = t351;
    *(uint8_t*)0x7fff001fee71 = t352;
    *(uint64_t*)0x7fff001fee70 = v6824;

    // 0x140cd7564: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6925;

    // 0x140cd7642: mov qword ptr [r13 + 0xe8], r11
    *(uint8_t*)0x7fff001fef2f = t353;
    *(uint8_t*)0x7fff001fef2e = t354;
    *(uint8_t*)0x7fff001fef2d = t355;
    *(uint8_t*)0x7fff001fef2c = t356;
    *(uint8_t*)0x7fff001fef2b = t357;
    *(uint8_t*)0x7fff001fef2a = t358;
    *(uint8_t*)0x7fff001fef29 = t359;
    *(uint64_t*)0x7fff001fef28 = v7194;

    // 0x140cd764f: mov qword ptr [r13 + 0xf0], r12
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x3;
    *(uint64_t*)0x7fff001fef30 = v7221;

    // 0x140cd7667: mov qword ptr [r13 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t360;
    *(uint8_t*)0x7fff001fef46 = t361;
    *(uint8_t*)0x7fff001fef45 = t362;
    *(uint8_t*)0x7fff001fef44 = t363;
    *(uint8_t*)0x7fff001fef43 = t364;
    *(uint8_t*)0x7fff001fef42 = t365;
    *(uint8_t*)0x7fff001fef41 = t366;
    *(uint64_t*)0x7fff001fef40 = v7254;

    // 0x140cd76c3: mov qword ptr [r13 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x7f;
    *(uint8_t*)0x7fff001fef9c = 0xff;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x1f;
    *(uint8_t*)0x7fff001fef99 = 0xf3;
    *(uint64_t*)0x7fff001fef98 = v7348;

    // 0x140cd7713: mov qword ptr [r13 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t367;
    *(uint8_t*)0x7fff001fefb6 = t368;
    *(uint8_t*)0x7fff001fefb5 = t369;
    *(uint8_t*)0x7fff001fefb4 = t370;
    *(uint8_t*)0x7fff001fefb3 = t371;
    *(uint8_t*)0x7fff001fefb2 = t372;
    *(uint8_t*)0x7fff001fefb1 = t373;
    *(uint64_t*)0x7fff001fefb0 = v7450;

    // 0x140cd77ef: mov qword ptr [r13 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t374;
    *(uint8_t*)0x7fff001fefde = t375;
    *(uint8_t*)0x7fff001fefdd = t376;
    *(uint8_t*)0x7fff001fefdc = t377;
    *(uint8_t*)0x7fff001fefdb = t378;
    *(uint8_t*)0x7fff001fefda = t379;
    *(uint8_t*)0x7fff001fefd9 = t380;
    *(uint64_t*)0x7fff001fefd8 = v7667;

    // 0x140cd7800: mov qword ptr [r13 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7686;

    // 0x140cd7811: mov qword ptr [r13 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v7699;

    // 0x140cd782c: mov qword ptr [r13 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v7722;

    // 0x14043401b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x40;
    *(uint64_t*)0x7fff001fee38 = 0x140434020;

    // 0x140434028: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x40;
    *(uint64_t*)0x7fff001feff8 = 0x14043402c;

    // 0x14027c203: movzx edx, dl
    *(bytes<0>*)<sym> = t381;
    *(bytes<0>*)<sym> = t382;

    // 0x14027c214: movq xmm0, rdx
    *(bytes<0>*)<sym> = t383;

    // 0x14027c219: movlhps xmm0, xmm0
    *(bytes<0>*)<sym> = t384;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = t385;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = t386;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x7f;
    *(uint8_t*)0x7fff001feff4 = 0xff;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x1f;
    *(uint8_t*)0x7fff001feff1 = 0xf3;
    *(uint64_t*)0x7fff001feff0 = v8009;

    // 0x14027c341: test byte ptr [rip + 0xaaef8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027c37c: call 0x14027c3c0
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x27;
    *(uint8_t*)0x7fff001fefe9 = 0xc3;
    *(uint64_t*)0x7fff001fefe8 = 0x14027c381;

    // 0x14027c3c0: push r9
    *(uint8_t*)0x7fff001fefe7 = 0x1;
    *(uint8_t*)0x7fff001fefe6 = 0x1;
    *(uint8_t*)0x7fff001fefe5 = 0x1;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x1;
    *(uint8_t*)0x7fff001fefe2 = 0x1;
    *(uint8_t*)0x7fff001fefe1 = 0x1;
    *(uint64_t*)0x7fff001fefe0 = v8041;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fefdf = t387;
    *(uint8_t*)0x7fff001fefde = t388;
    *(uint8_t*)0x7fff001fefdd = t389;
    *(uint8_t*)0x7fff001fefdc = t390;
    *(uint8_t*)0x7fff001fefdb = t391;
    *(uint8_t*)0x7fff001fefda = t392;
    *(uint8_t*)0x7fff001fefd9 = t393;
    *(uint64_t*)0x7fff001fefd8 = v7963;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fefd7 = t394;
    *(uint8_t*)0x7fff001fefd6 = t395;
    *(uint8_t*)0x7fff001fefd5 = t396;
    *(uint8_t*)0x7fff001fefd4 = t397;
    *(uint8_t*)0x7fff001fefd3 = t398;
    *(uint8_t*)0x7fff001fefd2 = t399;
    *(uint8_t*)0x7fff001fefd1 = t400;
    *(uint64_t*)0x7fff001fefd0 = v8043;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fefcf = t401;
    *(uint8_t*)0x7fff001fefce = t402;
    *(uint8_t*)0x7fff001fefcd = t403;
    *(uint8_t*)0x7fff001fefcc = t404;
    *(uint8_t*)0x7fff001fefcb = t405;
    *(uint8_t*)0x7fff001fefca = t406;
    *(uint8_t*)0x7fff001fefc9 = t407;
    *(uint64_t*)0x7fff001fefc8 = v7957;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fefc7 = t408;
    *(uint8_t*)0x7fff001fefc6 = t409;
    *(uint8_t*)0x7fff001fefc5 = t410;
    *(uint8_t*)0x7fff001fefc4 = t411;
    *(uint8_t*)0x7fff001fefc3 = t412;
    *(uint8_t*)0x7fff001fefc2 = t413;
    *(uint8_t*)0x7fff001fefc1 = t414;
    *(uint64_t*)0x7fff001fefc0 = v8035;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
    *(uint8_t*)0x7fff001fefbf = t394;
    *(uint8_t*)0x7fff001fefbe = t395;
    *(uint8_t*)0x7fff001fefbd = t396;
    *(uint8_t*)0x7fff001fefbc = t397;
    *(uint8_t*)0x7fff001fefbb = t398;
    *(uint8_t*)0x7fff001fefba = t399;
    *(uint8_t*)0x7fff001fefb9 = t400;
    *(uint8_t*)0x7fff001fefb7 = t394;
    *(uint8_t*)0x7fff001fefb6 = t395;
    *(uint8_t*)0x7fff001fefb5 = t396;
    *(uint8_t*)0x7fff001fefb4 = t397;
    *(uint8_t*)0x7fff001fefb3 = t398;
    *(uint8_t*)0x7fff001fefb2 = t399;
    *(uint8_t*)0x7fff001fefb1 = t400;
    *(uint128_t*)0x7fff001fefb0 = v8050;

    // 0x14027c3d0: call 0x140272010
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x40;
    *(uint8_t*)0x7fff001fef8a = 0x27;
    *(uint8_t*)0x7fff001fef89 = 0xc3;
    *(uint64_t*)0x7fff001fef88 = 0x14027c3d5;

    // 0x140272010: push rbx
    *(uint8_t*)0x7fff001fef87 = t415;
    *(uint8_t*)0x7fff001fef86 = t416;
    *(uint8_t*)0x7fff001fef85 = t417;
    *(uint8_t*)0x7fff001fef84 = t418;
    *(uint8_t*)0x7fff001fef83 = t419;
    *(uint8_t*)0x7fff001fef82 = t420;
    *(uint8_t*)0x7fff001fef81 = t421;
    *(uint64_t*)0x7fff001fef80 = v8007;

    // 0x14027202b: mov dword ptr [rsp], eax
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x3;
    *(uint8_t*)0x7fff001fef71 = 0x6;
    *(uint32_t*)0x7fff001fef70 = 0x306a9;

    // 0x14027202e: mov dword ptr [rsp + 4], ebx
    *(uint8_t*)0x7fff001fef77 = 0x2;
    *(uint8_t*)0x7fff001fef76 = 0x10;
    *(uint8_t*)0x7fff001fef75 = 0x8;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint32_t*)0x7fff001fef74 = 0x2100800;

    // 0x140272032: mov dword ptr [rsp + 8], ecx
    *(uint8_t*)0x7fff001fef7b = 0x7f;
    *(uint8_t*)0x7fff001fef7a = 0xba;
    *(uint8_t*)0x7fff001fef79 = 0xe3;
    *(uint8_t*)0x7fff001fef78 = 0xff;
    *(uint32_t*)0x7fff001fef78 = 0x7fbae3ff;

    // 0x140272036: mov dword ptr [rsp + 0xc], edx
    *(uint8_t*)0x7fff001fef7f = 0xbf;
    *(uint8_t*)0x7fff001fef7e = 0xeb;
    *(uint8_t*)0x7fff001fef7d = 0xfb;
    *(uint8_t*)0x7fff001fef7c = 0xff;
    *(uint32_t*)0x7fff001fef7c = 0xbfebfbff;
```
