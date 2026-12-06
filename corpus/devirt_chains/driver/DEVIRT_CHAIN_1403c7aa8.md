# Devirtualized pseudocode — chain driver_1403c7aa8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c7aa8` |
| seed | `0xd4c2d29fe2e30f5e` |
| insns_emulated | `3782` |
| expected_insns | `1271` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xae16c8fe307943e6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1218 |
| raw mem_writes | 6237 |
| stmts after lifting | 2709 |
| constant-only writes before fold | 1645 |
| constant-only writes after fold  | 1645 |
| byte-stores coalesced | 139 |
| stmts killed by DCE | 897 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.76 |

## Final register state (meta.final_regs)

```
   rax = 0xae16c8fe30793108
   rcx = 0x89f175770c34e1e8
   rdx = 0xff51afd7ed558ccd
   r12 = 0x7fff001ff060
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xae16c8fe307943e8
```

## CSE common sub-expressions

```
    t1 = (v4012 & v4033)
    t2 = (v4046 - v3964)
    t3 = (v4204 ^ v4202)
    t4 = (v4206 * v4202)
    t5 = (v4217 >> 0x3c)
    t6 = (v4226 >> 0x20)
    t7 = (v4228 >> (zext<64>(extract<7:0>(v4219)) & 0x3f))
    t8 = (v4244 ^ v4242)
    t9 = (v4246 * v4242)
   t10 = (v4257 >> 0x3c)
   t11 = (v4266 >> 0x20)
   t12 = (v4268 >> (zext<64>(extract<7:0>(v4259)) & 0x3f))
   t13 = (v4235 ^ v4213)
   t14 = (v4282 * v4202)
   t15 = (v4275 ^ v4253)
   t16 = (v4293 * v4242)
   t17 = (v4300 ^ v4289)
   t18 = (v4311 ^ v4304)
   t19 = (v4322 ^ v4320)
   t20 = (v4324 * v4320)
   t21 = (v4335 >> 0x3c)
   t22 = (v4344 >> 0x20)
   t23 = (v4346 >> (zext<64>(extract<7:0>(v4337)) & 0x3f))
   t24 = (v4353 ^ v4331)
   t25 = (v4360 * v4320)
   t26 = (v4367 ^ v4289)
   t27 = (v4378 ^ v4371)
   t28 = (v4380 | v4313)
   t29 = concat(0x0, ((v4445 == 1) ? 0x1 : 0x0))
   t30 = (v4451 ^ v4449)
   t31 = (v4464 * v4449)
   t32 = (v4475 >> 0x3c)
   t33 = (v4484 >> 0x20)
   t34 = (v4486 >> (zext<64>(extract<7:0>(v4477)) & 0x3f))
   t35 = (v4493 ^ v4471)
   t36 = (v4643 * v4449)
   t37 = (v4650 ^ v4289)
   t38 = concat(0x0, ((v4676 == 1) ? 0x1 : 0x0))
   t39 = (v4200 ^ v4710)
   t40 = (v4712 * v4710)
   t41 = (v4723 >> 0x3c)
   t42 = (v4732 >> 0x20)
   t43 = (v4734 >> (zext<64>(extract<7:0>(v4725)) & 0x3f))
   t44 = (v4741 ^ v4719)
   t45 = (v4748 * v4710)
   t46 = (v4755 ^ v4289)
   t47 = (v4795 + v4787)
   t48 = concat(extract<63:8>(v4289), 0x0)
   t49 = (v6791 - v6765)
   t50 = (v6783 ^ v4604)
   t51 = (v6826 - v6807)
   t52 = (v7089 & v7069)
   t53 = (v6982 >> 0x28)
   t54 = (v7218 >> 0x27)
   t55 = zext<?>(v7249)
   t56 = (v7012 & v7266)
   t57 = (v7283 << 0x28)
   t58 = (v7291 | v7268)
   t59 = (v7305 - v7309)
   t60 = (v7319 - v7309)
   t61 = (v7640 - v7454)
   t62 = (v7642 - v5879)
   t63 = (v7660 + v7658)
   t64 = (v7737 + v7729)
   t65 = (v7777 ^ v4604)
   t66 = (v7817 - v7216)
   t67 = (v7855 >> 0x2a)
   t68 = (v7874 - v7870)
   t69 = (v7807 & v7888)
   t70 = (v7796 >> 0x29)
   t71 = zext<?>(v7922)
   t72 = zext<?>(v7938)
   t73 = zext<?>(v7962)
   t74 = (v7963 << 0x29)
   t75 = -(v7870)
   t76 = (v7986 + v7971)
   t77 = (v7307 - v8078)
   t78 = (v7872 - v7857)
   t79 = (v8219 + v7857)
   t80 = (v8253 & v7785)
   t81 = (v8268 - v8261)
   t82 = (v8295 + v8278)
   t83 = concat(extract<63:8>(v8786), 0x1)
   t84 = (v9150 - v9148)
   t85 = (v9160 + v9152)
   t86 = (v9176 - v9148)
   t87 = (v9196 + v9194)
   t88 = (v9148 + v4500)
   t89 = (v9222 + v9214)
   t90 = (v9481 << 0x2e)
   t91 = (v9619 * v9617)
   t92 = (v9625 >> 0x20)
   t93 = (v9634 >> 0x3c)
   t94 = (v9627 >> (zext<64>(extract<7:0>(v9636)) & 0x3f))
   t95 = (v9643 ^ v9621)
   t96 = (v9650 * v9617)
   t97 = (v9657 ^ v9610)
   t98 = (v9681 * v9661)
   t99 = (v9687 ^ v9610)
  t100 = (v9689 ^ v9683)
  t101 = (v9661 * v9587)
  t102 = (v9707 - v9703)
  t103 = extract<63:56>(v2048)
  t104 = extract<55:48>(v2048)
  t105 = extract<47:40>(v2048)
  t106 = extract<39:32>(v2048)
  t107 = extract<31:24>(v2048)
  t108 = extract<23:16>(v2048)
  t109 = extract<15:8>(v2048)
  t110 = extract<63:56>(v2050)
  t111 = extract<55:48>(v2050)
  t112 = extract<47:40>(v2050)
  t113 = extract<39:32>(v2050)
  t114 = extract<31:24>(v2050)
  t115 = extract<23:16>(v2050)
  t116 = extract<15:8>(v2050)
  t117 = extract<63:56>(v2054)
  t118 = extract<55:48>(v2054)
  t119 = extract<47:40>(v2054)
  t120 = extract<39:32>(v2054)
  t121 = extract<31:24>(v2054)
  t122 = extract<23:16>(v2054)
  t123 = extract<15:8>(v2054)
  t124 = extract<63:56>(v2058)
  t125 = extract<55:48>(v2058)
  t126 = extract<47:40>(v2058)
  t127 = extract<39:32>(v2058)
  t128 = extract<31:24>(v2058)
  t129 = extract<23:16>(v2058)
  t130 = extract<15:8>(v2058)
  t131 = extract<63:56>(v2056)
  t132 = extract<55:48>(v2056)
  t133 = extract<47:40>(v2056)
  t134 = extract<39:32>(v2056)
  t135 = extract<31:24>(v2056)
  t136 = extract<23:16>(v2056)
  t137 = extract<15:8>(v2056)
  t138 = extract<63:56>(v2051)
  t139 = extract<55:48>(v2051)
  t140 = extract<47:40>(v2051)
  t141 = extract<39:32>(v2051)
  t142 = extract<31:24>(v2051)
  t143 = extract<23:16>(v2051)
  t144 = extract<15:8>(v2051)
  t145 = extract<63:56>(v2053)
  t146 = extract<55:48>(v2053)
  t147 = extract<47:40>(v2053)
  t148 = extract<39:32>(v2053)
  t149 = extract<31:24>(v2053)
  t150 = extract<23:16>(v2053)
  t151 = extract<15:8>(v2053)
  t152 = extract<63:56>(v2055)
  t153 = extract<55:48>(v2055)
  t154 = extract<47:40>(v2055)
  t155 = extract<39:32>(v2055)
  t156 = extract<31:24>(v2055)
  t157 = extract<23:16>(v2055)
  t158 = extract<15:8>(v2055)
  t159 = extract<63:56>(v2057)
  t160 = extract<55:48>(v2057)
  t161 = extract<47:40>(v2057)
  t162 = extract<39:32>(v2057)
  t163 = extract<31:24>(v2057)
  t164 = extract<23:16>(v2057)
  t165 = extract<15:8>(v2057)
  t166 = extract<63:56>(v2403)
  t167 = extract<55:48>(v2403)
  t168 = extract<47:40>(v2403)
  t169 = extract<39:32>(v2403)
  t170 = extract<31:24>(v2403)
  t171 = extract<23:16>(v2403)
  t172 = extract<15:8>(v2403)
  t173 = extract<63:56>(v2059)
  t174 = extract<55:48>(v2059)
  t175 = extract<47:40>(v2059)
  t176 = extract<39:32>(v2059)
  t177 = extract<31:24>(v2059)
  t178 = extract<23:16>(v2059)
  t179 = extract<15:8>(v2059)
  t180 = extract<63:56>(v2049)
  t181 = extract<55:48>(v2049)
  t182 = extract<47:40>(v2049)
  t183 = extract<39:32>(v2049)
  t184 = extract<31:24>(v2049)
  t185 = extract<23:16>(v2049)
  t186 = extract<15:8>(v2049)
  t187 = extract<63:56>(v4033)
  t188 = extract<55:48>(v4033)
  t189 = extract<47:40>(v4033)
  t190 = extract<39:32>(v4033)
  t191 = extract<31:24>(v4033)
  t192 = extract<23:16>(v4033)
  t193 = extract<15:8>(v4033)
  t194 = extract<63:56>(v4200)
  t195 = extract<55:48>(v4200)
  t196 = extract<47:40>(v4200)
  t197 = extract<39:32>(v4200)
  t198 = extract<31:24>(v4200)
  t199 = extract<23:16>(v4200)
  t200 = extract<15:8>(v4200)
  t201 = extract<63:56>(v4513)
  t202 = extract<55:48>(v4513)
  t203 = extract<47:40>(v4513)
  t204 = extract<39:32>(v4513)
  t205 = extract<31:24>(v4513)
  t206 = extract<23:16>(v4513)
  t207 = extract<15:8>(v4513)
  t208 = extract<63:56>(v4526)
  t209 = extract<55:48>(v4526)
  t210 = extract<47:40>(v4526)
  t211 = extract<39:32>(v4526)
  t212 = extract<31:24>(v4526)
  t213 = extract<23:16>(v4526)
  t214 = extract<15:8>(v4526)
  t215 = extract<63:56>(v4552)
  t216 = extract<55:48>(v4552)
  t217 = extract<47:40>(v4552)
  t218 = extract<39:32>(v4552)
  t219 = extract<31:24>(v4552)
  t220 = extract<23:16>(v4552)
  t221 = extract<15:8>(v4552)
  t222 = extract<63:56>(v4565)
  t223 = extract<55:48>(v4565)
  t224 = extract<47:40>(v4565)
  t225 = extract<39:32>(v4565)
  t226 = extract<31:24>(v4565)
  t227 = extract<23:16>(v4565)
  t228 = extract<15:8>(v4565)
  t229 = extract<63:56>(v4578)
  t230 = extract<55:48>(v4578)
  t231 = extract<47:40>(v4578)
  t232 = extract<39:32>(v4578)
  t233 = extract<31:24>(v4578)
  t234 = extract<23:16>(v4578)
  t235 = extract<15:8>(v4578)
  t236 = extract<63:56>(v4591)
  t237 = extract<55:48>(v4591)
  t238 = extract<47:40>(v4591)
  t239 = extract<39:32>(v4591)
  t240 = extract<31:24>(v4591)
  t241 = extract<23:16>(v4591)
  t242 = extract<15:8>(v4591)
  t243 = extract<63:56>(v4604)
  t244 = extract<55:48>(v4604)
  t245 = extract<47:40>(v4604)
  t246 = extract<39:32>(v4604)
  t247 = extract<31:24>(v4604)
  t248 = extract<23:16>(v4604)
  t249 = extract<15:8>(v4604)
  t250 = extract<63:56>(v4617)
  t251 = extract<55:48>(v4617)
  t252 = extract<47:40>(v4617)
  t253 = extract<39:32>(v4617)
  t254 = extract<31:24>(v4617)
  t255 = extract<23:16>(v4617)
  t256 = extract<15:8>(v4617)
  t257 = (v4661 - v4668)
  t258 = extract<63:56>(v4759)
  t259 = extract<55:48>(v4759)
  t260 = extract<47:40>(v4759)
  t261 = extract<39:32>(v4759)
  t262 = extract<31:24>(v4759)
  t263 = extract<23:16>(v4759)
  t264 = extract<15:8>(v4759)
  t265 = extract<63:56>(v6853)
  t266 = extract<55:48>(v6853)
  t267 = extract<47:40>(v6853)
  t268 = extract<39:32>(v6853)
  t269 = extract<31:24>(v6853)
  t270 = extract<23:16>(v6853)
  t271 = extract<15:8>(v6853)
  t272 = extract<63:56>(v6984)
  t273 = extract<55:48>(v6984)
  t274 = extract<47:40>(v6984)
  t275 = extract<39:32>(v6984)
  t276 = extract<31:24>(v6984)
  t277 = extract<23:16>(v6984)
  t278 = extract<15:8>(v6984)
  t279 = (extract<31:0>(v7098) + zext<?>(v7243))
  t280 = extract<63:56>(v7745)
  t281 = extract<55:48>(v7745)
  t282 = extract<47:40>(v7745)
  t283 = extract<39:32>(v7745)
  t284 = extract<31:24>(v7745)
  t285 = extract<23:16>(v7745)
  t286 = extract<15:8>(v7745)
  t287 = extract<63:56>(v7819)
  t288 = extract<55:48>(v7819)
  t289 = extract<47:40>(v7819)
  t290 = extract<39:32>(v7819)
  t291 = extract<31:24>(v7819)
  t292 = extract<23:16>(v7819)
  t293 = extract<15:8>(v7819)
  t294 = extract<31:0>(v7913)
  t295 = (extract<31:0>(v7913) + zext<?>(v7932))
  t296 = (v7938 - (v7922 + zext<?>(v7956)))
  t297 = extract<63:56>(v8223)
  t298 = extract<55:48>(v8223)
  t299 = extract<47:40>(v8223)
  t300 = extract<39:32>(v8223)
  t301 = extract<31:24>(v8223)
  t302 = extract<23:16>(v8223)
  t303 = extract<15:8>(v8223)
  t304 = extract<63:56>(v8261)
  t305 = extract<55:48>(v8261)
  t306 = extract<47:40>(v8261)
  t307 = extract<39:32>(v8261)
  t308 = extract<31:24>(v8261)
  t309 = extract<23:16>(v8261)
  t310 = extract<15:8>(v8261)
  t311 = extract<63:56>(v8338)
  t312 = extract<55:48>(v8338)
  t313 = extract<47:40>(v8338)
  t314 = extract<39:32>(v8338)
  t315 = extract<31:24>(v8338)
  t316 = extract<23:16>(v8338)
  t317 = extract<15:8>(v8338)
  t318 = extract<63:56>(v8359)
  t319 = extract<55:48>(v8359)
  t320 = extract<47:40>(v8359)
  t321 = extract<39:32>(v8359)
  t322 = extract<31:24>(v8359)
  t323 = extract<23:16>(v8359)
  t324 = extract<15:8>(v8359)
  t325 = extract<63:56>(v8738)
  t326 = extract<55:48>(v8738)
  t327 = extract<47:40>(v8738)
  t328 = extract<39:32>(v8738)
  t329 = extract<31:24>(v8738)
  t330 = extract<23:16>(v8738)
  t331 = extract<15:8>(v8738)
  t332 = extract<63:56>(v8052)
  t333 = extract<55:48>(v8052)
  t334 = extract<47:40>(v8052)
  t335 = extract<39:32>(v8052)
  t336 = extract<31:24>(v8052)
  t337 = extract<23:16>(v8052)
  t338 = extract<15:8>(v8052)
  t339 = extract<63:56>(v8773)
  t340 = extract<55:48>(v8773)
  t341 = extract<47:40>(v8773)
  t342 = extract<39:32>(v8773)
  t343 = extract<31:24>(v8773)
  t344 = extract<23:16>(v8773)
  t345 = extract<15:8>(v8773)
  t346 = extract<63:56>(v8786)
  t347 = extract<55:48>(v8786)
  t348 = extract<47:40>(v8786)
  t349 = extract<39:32>(v8786)
  t350 = extract<31:24>(v8786)
  t351 = extract<23:16>(v8786)
  t352 = extract<15:8>(v8786)
  t353 = extract<63:56>(v9236)
  t354 = extract<55:48>(v9236)
  t355 = extract<47:40>(v9236)
  t356 = extract<39:32>(v9236)
  t357 = extract<31:24>(v9236)
  t358 = extract<23:16>(v9236)
  t359 = extract<15:8>(v9236)
  t360 = extract<63:56>(v9463)
  t361 = extract<55:48>(v9463)
  t362 = extract<47:40>(v9463)
  t363 = extract<39:32>(v9463)
  t364 = extract<31:24>(v9463)
  t365 = extract<23:16>(v9463)
  t366 = extract<15:8>(v9463)
  t367 = extract<63:56>(v9471)
  t368 = extract<55:48>(v9471)
  t369 = extract<47:40>(v9471)
  t370 = extract<39:32>(v9471)
  t371 = extract<31:24>(v9471)
  t372 = extract<23:16>(v9471)
  t373 = extract<15:8>(v9471)
  t374 = extract<63:56>(v9503)
  t375 = extract<55:48>(v9503)
  t376 = extract<47:40>(v9503)
  t377 = extract<39:32>(v9503)
  t378 = extract<31:24>(v9503)
  t379 = extract<23:16>(v9503)
  t380 = extract<15:8>(v9503)
  t381 = extract<63:56>(v9501)
  t382 = extract<55:48>(v9501)
  t383 = extract<47:40>(v9501)
  t384 = extract<39:32>(v9501)
  t385 = extract<31:24>(v9501)
  t386 = extract<23:16>(v9501)
  t387 = extract<15:8>(v9501)
  t388 = extract<7:0>(v9709)
  t389 = (0x2 * extract<7:0>(v9709))
  t390 = (0x3 * extract<7:0>(v9709))
  t391 = (0x4 * extract<7:0>(v9709))
  t392 = (0x5 * extract<7:0>(v9709))
  t393 = (0x6 * extract<7:0>(v9709))
  t394 = (0x7 * extract<7:0>(v9709))
  t395 = (0x8 * extract<7:0>(v9709))
  t396 = (0x9 * extract<7:0>(v9709))
  t397 = (0xa * extract<7:0>(v9709))
  t398 = (0xb * extract<7:0>(v9709))
  t399 = (0xc * extract<7:0>(v9709))
  t400 = (0xd * extract<7:0>(v9709))
  t401 = (0xe * extract<7:0>(v9709))
  t402 = (0xf * extract<7:0>(v9709))
  t403 = (0x10 * extract<7:0>(v9709))
  t404 = (0x11 * extract<7:0>(v9709))
  t405 = (0x12 * extract<7:0>(v9709))
  t406 = (0x13 * extract<7:0>(v9709))
  t407 = (0x14 * extract<7:0>(v9709))
  t408 = (0x15 * extract<7:0>(v9709))
  t409 = (0x16 * extract<7:0>(v9709))
  t410 = (0x17 * extract<7:0>(v9709))
  t411 = (0x18 * extract<7:0>(v9709))
  t412 = (0x19 * extract<7:0>(v9709))
  t413 = (0x1a * extract<7:0>(v9709))
  t414 = (0x1b * extract<7:0>(v9709))
  t415 = (0x1c * extract<7:0>(v9709))
  t416 = (0x1d * extract<7:0>(v9709))
  t417 = (0x1e * extract<7:0>(v9709))
  t418 = (0x1f * extract<7:0>(v9709))
  t419 = (0x20 * extract<7:0>(v9709))
  t420 = (0x21 * extract<7:0>(v9709))
  t421 = (0x22 * extract<7:0>(v9709))
  t422 = (0x23 * extract<7:0>(v9709))
  t423 = (0x24 * extract<7:0>(v9709))
  t424 = (0x25 * extract<7:0>(v9709))
  t425 = (0x26 * extract<7:0>(v9709))
  t426 = (0x27 * extract<7:0>(v9709))
  t427 = (0x28 * extract<7:0>(v9709))
  t428 = (0x29 * extract<7:0>(v9709))
  t429 = (0x2a * extract<7:0>(v9709))
  t430 = (0x2b * extract<7:0>(v9709))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400f315e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1415eb924: mov rbp, rsp
    rbp = v2770;

    // 0x1415eb92e: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1415eb96f: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x1415eb97e: mov rax, rcx
    rax = v2854;

    // 0x1415eb981: mov r8, rcx
    r8 = v2854;

    // 0x1415eb987: mov rsi, rax
    rsi = v2860;

    // 0x1415eb99a: mov rsi, rcx
    rsi = v2880;

    // 0x1415eb9a1: mov r15, rdx
    r15 = v2850;

    // 0x1415eb9d7: sub rdi, rsi
    rdi = v2938;

    // 0x1415eb9eb: mov rbx, rdx
    rbx = v2927;

    // 0x1415eba00: sub rcx, rsi
    rcx = v2880;

    // 0x1415eba06: add r11, rsi
    r11 = v2997;

    // 0x1415eba09: sub rcx, r9
    rcx = v2989;

    // 0x1415eba10: add r11, r9
    r11 = v3005;

    // 0x1415eba13: add r11, rcx
    r11 = v3025;

    // 0x1415eba41: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x1415eba49: mov r9, r12
    r9 = v2673;

    // 0x1415eba53: mov rsi, rdi
    rsi = v3080;

    // 0x1415eba97: mov rsi, rdi
    rsi = v3080;

    // 0x1415eba9a: mov r8, rdi
    r8 = v3080;

    // 0x1415ebab1: sub rsi, rcx
    rsi = v3205;

    // 0x1415ebac4: add r10, rcx
    r10 = v3231;

    // 0x1415ebacb: add r10, rax
    r10 = v3239;

    // 0x1415ebb07: add rdi, rax
    rdi = v3272;

    // 0x1415ebb27: mov r12, rbx
    r12 = v2968;

    // 0x1415ebb3e: sub rax, rcx
    rax = v3371;

    // 0x1415ebb51: add rdi, rcx
    rdi = v3397;

    // 0x1415ebb58: add rdi, rsi
    rdi = v3405;

    // 0x1415ebb90: add rax, rcx
    rax = v3438;

    // 0x1415ebbc8: sub rcx, rsi
    rcx = v3535;

    // 0x1415ebbdb: add rax, rsi
    rax = v3561;

    // 0x1415ebbeb: mov r8, rcx
    r8 = v3579;

    // 0x1415ebbf6: mov rcx, qword ptr [r9 + 0xf0]
    rcx = v2406;

    // 0x1415ebc07: mov r10, rcx
    r10 = v3604;

    // 0x1415ebc0a: mov rbx, rcx
    rbx = v3604;

    // 0x1415ebc0d: xor r10, rax
    r10 = v3606;

    // 0x1415ebc14: mov rcx, r10
    rcx = v3619;

    // 0x1415ebc1b: mov rsi, r10
    rsi = v3619;

    // 0x1415ebc25: add r8, rdi
    r8 = v3587;

    // 0x1415ebc40: mov rdi, rbx
    rdi = v3610;

    // 0x1415ebc43: mov r8, rbx
    r8 = v3610;

    // 0x1415ebc46: xor rdi, rax
    rdi = v3678;

    // 0x1415ebc4d: mov rcx, rdi
    rcx = v3691;

    // 0x1415ebc54: mov r10, rdi
    r10 = v3691;

    // 0x1415ebc5b: shr r10, cl
    r10 = v3706;

    // 0x1415ebc83: xor rbx, r10
    rbx = v3759;

    // 0x1415ebc8a: mov rcx, rbx
    rcx = v3768;

    // 0x1415ebc91: mov rdi, rbx
    rdi = v3768;

    // 0x1415ebcaf: mov rbx, r8
    rbx = v3682;

    // 0x1415ebcb9: xor rbx, r10
    rbx = v3815;

    // 0x1415ebcc0: mov rcx, rbx
    rcx = v3837;

    // 0x1415ebcc7: mov r15, rbx
    r15 = v3837;

    // 0x1415ebd21: mov r9, qword ptr [rbp - 0x58]
    r9 = v3052;

    // 0x1415ebd54: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v2673;

    // 0x1415ebd5b: mov rax, qword ptr [rdi + 0x50]
    rax = v2054;

    // 0x1415ebd66: and r15, rax
    r15 = t1;

    // 0x1415ebd69: sub r15, r9
    r15 = t2;

    // 0x1415ebd70: add r15, r9
    r15 = v3964;

    // 0x1415ebd73: mov rax, qword ptr [rbp - 0x18]
    rax = v3115;

    // 0x1415ebd91: mov r9, rdi
    r9 = v4031;

    // 0x1415ebd94: mov r12, r8
    r12 = v3682;

    // 0x1415ebd97: xor r12, r10
    r12 = v4106;

    // 0x1415ebd9e: mov rcx, r12
    rcx = v4119;

    // 0x1415ebda5: mov r13, r12
    r13 = v4119;

    // 0x1415ebdd0: mov rdi, rax
    rdi = v4180;

    // 0x1415ebdd7: mov rdx, qword ptr [r9 + 0x158]
    rdx = v2059;

    // 0x1415ebde8: mov r10, rdx
    r10 = v4200;

    // 0x1415ebdeb: xor r10, rsi
    r10 = t3;

    // 0x1415ebdee: imul r10, rsi
    r10 = t4;

    // 0x1415ebdf2: mov rcx, r10
    rcx = v4213;

    // 0x1415ebdf5: shr rcx, 0x3c
    rcx = t5;

    // 0x1415ebdf9: mov rbx, r10
    rbx = v4213;

    // 0x1415ebdfc: shr rbx, 0x20
    rbx = t6;

    // 0x1415ebe00: shr rbx, cl
    rbx = t7;

    // 0x1415ebe0d: mov rax, rdx
    rax = v4200;

    // 0x1415ebe10: xor rax, r12
    rax = t8;

    // 0x1415ebe13: imul rax, r12
    rax = t9;

    // 0x1415ebe17: mov rcx, rax
    rcx = v4253;

    // 0x1415ebe1a: shr rcx, 0x3c
    rcx = t10;

    // 0x1415ebe1e: mov r13, rax
    r13 = v4253;

    // 0x1415ebe21: shr r13, 0x20
    r13 = t11;

    // 0x1415ebe25: shr r13, cl
    r13 = t12;

    // 0x1415ebe28: xor rbx, r10
    rbx = t13;

    // 0x1415ebe2b: imul rbx, rsi
    rbx = t14;

    // 0x1415ebe2f: xor r13, rax
    r13 = t15;

    // 0x1415ebe32: imul r13, r12
    r13 = t16;

    // 0x1415ebe36: xor r13, rbx
    r13 = t17;

    // 0x1415ebe43: xor rsi, r13
    rsi = t18;

    // 0x1415ebe50: mov r10, rdx
    r10 = v4200;

    // 0x1415ebe53: xor r10, rax
    r10 = t19;

    // 0x1415ebe56: imul r10, rax
    r10 = t20;

    // 0x1415ebe5a: mov rcx, r10
    rcx = v4331;

    // 0x1415ebe5d: shr rcx, 0x3c
    rcx = t21;

    // 0x1415ebe61: mov r12, r10
    r12 = v4331;

    // 0x1415ebe64: shr r12, 0x20
    r12 = t22;

    // 0x1415ebe68: shr r12, cl
    r12 = t23;

    // 0x1415ebe6b: xor r12, r10
    r12 = t24;

    // 0x1415ebe6e: imul r12, rax
    r12 = t25;

    // 0x1415ebe72: xor r12, rbx
    r12 = t26;

    // 0x1415ebe7f: xor rax, r12
    rax = t27;

    // 0x1415ebe82: mov r8, qword ptr [rbp - 0x10]
    r8 = v3740;

    // 0x1415ebe91: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2894;

    // 0x1415ebea5: sub r13, r8
    r13 = v4426;

    // 0x1415ebeac: or rax, rsi
    rax = t28;

    // 0x1415ebeaf: sete r8b
    r8 = t29;

    // 0x1415ebebd: mov r10, rdx
    r10 = v4200;

    // 0x1415ebec7: xor r10, rax
    r10 = t30;

    // 0x1415ebeca: imul r10, rax
    r10 = t31;

    // 0x1415ebece: mov rcx, r10
    rcx = v4471;

    // 0x1415ebed1: shr rcx, 0x3c
    rcx = t32;

    // 0x1415ebed5: mov r12, r10
    r12 = v4471;

    // 0x1415ebed8: shr r12, 0x20
    r12 = t33;

    // 0x1415ebedc: shr r12, cl
    r12 = t34;

    // 0x1415ebedf: mov rcx, qword ptr [r9]
    rcx = v2710;

    // 0x1415ebee9: mov rcx, qword ptr [r9 + 8]
    rcx = v2048;

    // 0x1415ebef4: mov rcx, qword ptr [r9 + 0x30]
    rcx = v2050;

    // 0x1415ebf04: mov rcx, qword ptr [r9 + 0x88]
    rcx = v2058;

    // 0x1415ebf12: mov rcx, qword ptr [r9 + 0xe8]
    rcx = v2051;

    // 0x1415ebf1d: mov rcx, qword ptr [r9 + 0x100]
    rcx = v2055;

    // 0x1415ebf28: mov rcx, qword ptr [r9 + 0x120]
    rcx = v2057;

    // 0x1415ebf36: mov rcx, qword ptr [r9 + 0x150]
    rcx = v2403;

    // 0x1415ebf44: mov rcx, qword ptr [r9 + 0x170]
    rcx = v2049;

    // 0x1415ebf60: xor r12, r10
    r12 = t35;

    // 0x1415ebf63: imul r12, rax
    r12 = t36;

    // 0x1415ebf6a: xor r12, rbx
    r12 = t37;

    // 0x1415ebf81: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4075;

    // 0x1415ebf8e: sete cl
    rcx = t38;

    // 0x1415ebf97: mov rdi, rcx
    rdi = v4690;

    // 0x1415ebfa8: xor rdx, rax
    rdx = t39;

    // 0x1415ebfab: imul rdx, rax
    rdx = t40;

    // 0x1415ebfaf: mov rcx, rdx
    rcx = v4719;

    // 0x1415ebfb2: shr rcx, 0x3c
    rcx = t41;

    // 0x1415ebfb6: mov rsi, rdx
    rsi = v4719;

    // 0x1415ebfb9: shr rsi, 0x20
    rsi = t42;

    // 0x1415ebfbd: shr rsi, cl
    rsi = t43;

    // 0x1415ebfc0: xor rsi, rdx
    rsi = t44;

    // 0x1415ebfc3: imul rsi, rax
    rsi = t45;

    // 0x1415ebfc7: xor rsi, rbx
    rsi = t46;

    // 0x1415ebfd1: add r13, qword ptr [rbp - 0x10]
    r13 = v4389;

    // 0x1415ebfd5: mov rcx, rsi
    rcx = v4759;

    // 0x1415ebfd8: sub rcx, r13
    rcx = v4785;

    // 0x1415ebfe5: add rax, rcx
    rax = t47;

    // 0x1415ebff2: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3682;

    // 0x1415ebff9: mov r8, r9
    r8 = v4807;

    // 0x1415ebffc: xor r8, rsi
    r8 = v4805;

    // 0x1415ec003: mov rcx, r8
    rcx = v4818;

    // 0x1415ec00a: mov rdx, r8
    rdx = v4818;

    // 0x1415ec018: add rax, r13
    rax = v4777;

    // 0x1415ec02c: mov r8, r9
    r8 = v4807;

    // 0x1415ec02f: mov r15, r9
    r15 = v4807;

    // 0x1415ec032: xor r8, rsi
    r8 = v4870;

    // 0x1415ec039: mov rcx, r8
    rcx = v4883;

    // 0x1415ec040: mov r9, r8
    r9 = v4883;

    // 0x1415ec05e: mov r8, r15
    r8 = v4874;

    // 0x1415ec061: xor r8, rsi
    r8 = v4930;

    // 0x1415ec068: mov rcx, r8
    rcx = v4941;

    // 0x1415ec06f: mov r10, r8
    r10 = v4941;

    // 0x1415ec086: mov r11, rcx
    r11 = v4972;

    // 0x1415ec0b1: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2968;

    // 0x1415ec0c2: sub rdx, rax
    rdx = v5041;

    // 0x1415ec0d0: mov rcx, r11
    rcx = v4979;

    // 0x1415ec0d6: sete bl
    rbx = t48;

    // 0x1415ec0d9: and bl, dil
    rbx = t48;

    // 0x1415ec0e6: mov r8, r15
    r8 = v4874;

    // 0x1415ec0e9: xor r8, rsi
    r8 = v5086;

    // 0x1415ec0f0: mov rcx, r8
    rcx = v5097;

    // 0x1415ec0f7: mov r10, r8
    r10 = v5097;

    // 0x1415ec124: mov r11, rcx
    r11 = v5171;

    // 0x1415ec131: mov r8, r15
    r8 = v4874;

    // 0x1415ec134: xor r8, rsi
    r8 = v5175;

    // 0x1415ec13b: mov rcx, r8
    rcx = v5186;

    // 0x1415ec142: mov r10, r8
    r10 = v5186;

    // 0x1415ec152: mov r15, r11
    r15 = v5217;

    // 0x1415ec16a: mov rsi, r10
    rsi = v5248;

    // 0x1415ec16d: sub rsi, rax
    rsi = v5266;

    // 0x1415ec170: sub rsi, rdx
    rsi = v5268;

    // 0x1415ec17d: mov r9, r12
    r9 = v4682;

    // 0x1415ec180: xor r9, r8
    r9 = v5284;

    // 0x1415ec187: mov rcx, r9
    rcx = v5295;

    // 0x1415ec18e: mov r10, r9
    r10 = v5295;

    // 0x1415ec1b6: mov r8, r12
    r8 = v4682;

    // 0x1415ec1b9: xor r8, rsi
    r8 = v5345;

    // 0x1415ec1c0: mov rcx, r8
    rcx = v5356;

    // 0x1415ec1c7: mov r9, r8
    r9 = v5356;

    // 0x1415ec1f2: mov r8, r12
    r8 = v4682;

    // 0x1415ec1f5: xor r8, rsi
    r8 = v5412;

    // 0x1415ec1fc: mov rcx, r8
    rcx = v5423;

    // 0x1415ec203: mov r10, r8
    r10 = v5423;

    // 0x1415ec228: mov r13, r14
    r13 = v2792;

    // 0x1415ec239: mov r14, qword ptr [rbp - 0x30]
    r14 = v2987;

    // 0x1415ec244: add rsi, rax
    rsi = v4851;

    // 0x1415ec251: sub r10, rsi
    r10 = v5519;

    // 0x1415ec273: mov r14, r12
    r14 = v4682;

    // 0x1415ec276: xor r14, r8
    r14 = v5562;

    // 0x1415ec27d: mov rcx, r14
    rcx = v5573;

    // 0x1415ec284: mov r15, r14
    r15 = v5573;

    // 0x1415ec2bf: mov rbx, r12
    rbx = v4682;

    // 0x1415ec2c9: xor rbx, r8
    rbx = v5643;

    // 0x1415ec2d0: mov rcx, rbx
    rcx = v5665;

    // 0x1415ec2d7: mov r14, rbx
    r14 = v5665;

    // 0x1415ec2f2: mov rcx, r14
    rcx = v5705;

    // 0x1415ec2f5: sub rcx, rax
    rcx = v5723;

    // 0x1415ec2f8: sub rcx, rdx
    rcx = v5725;

    // 0x1415ec2fb: sub rcx, r11
    rcx = v5733;

    // 0x1415ec2fe: sub rcx, r10
    rcx = v5741;

    // 0x1415ec30e: add rsi, qword ptr [rbp - 0xe0]
    rsi = v4500;

    // 0x1415ec315: add rsi, r10
    rsi = v5767;

    // 0x1415ec330: add rcx, rax
    rcx = v5785;

    // 0x1415ec343: mov rax, qword ptr [rbp - 0x70]
    rax = v3943;

    // 0x1415ec34a: mov r10, qword ptr [rbp - 0xb0]
    r10 = v4513;

    // 0x1415ec351: sub r10, rax
    r10 = v5853;

    // 0x1415ec354: mov rcx, r10
    rcx = v5855;

    // 0x1415ec35c: add rax, rcx
    rax = v5865;

    // 0x1415ec373: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2852;

    // 0x1415ec37e: sub rdx, rax
    rdx = v5899;

    // 0x1415ec393: add rcx, rdx
    rcx = v5936;

    // 0x1415ec396: sub r10, rcx
    r10 = v5855;

    // 0x1415ec399: mov r8, r10
    r8 = v5948;

    // 0x1415ec3b1: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4012;

    // 0x1415ec3b8: sub rdi, rax
    rdi = v5992;

    // 0x1415ec3bb: sub rdi, rdx
    rdi = v5999;

    // 0x1415ec3be: sub rdi, r8
    rdi = v6007;

    // 0x1415ec3ce: add rsi, rcx
    rsi = v6029;

    // 0x1415ec3d1: sub r10, rcx
    r10 = v5948;

    // 0x1415ec3e0: sub r12, rax
    r12 = v6064;

    // 0x1415ec3e3: sub r12, rdx
    r12 = v6071;

    // 0x1415ec3e6: sub r12, r8
    r12 = v6079;

    // 0x1415ec3e9: sub r12, rdi
    r12 = v6087;

    // 0x1415ec3ec: mov rax, r10
    rax = v6039;

    // 0x1415ec3f4: add rsi, rax
    rsi = v6105;

    // 0x1415ec3f7: sub r12, rax
    r12 = v6095;

    // 0x1415ec3fa: sub r10, rax
    r10 = v6039;

    // 0x1415ec402: add rsi, r12
    rsi = v6133;

    // 0x1415ec405: mov rax, r10
    rax = v6125;

    // 0x1415ec408: sub rax, r12
    rax = v6145;

    // 0x1415ec40f: add rax, rsi
    rax = v6137;

    // 0x1415ec41e: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3682;

    // 0x1415ec425: mov r14, r9
    r14 = v6180;

    // 0x1415ec432: mov rdx, rsi
    rdx = v6191;

    // 0x1415ec439: mov rdi, r9
    rdi = v6180;

    // 0x1415ec44a: mov r12, rdi
    r12 = v6213;

    // 0x1415ec454: mov rcx, rax
    rcx = v6220;

    // 0x1415ec462: add rcx, r10
    rcx = v6246;

    // 0x1415ec465: mov rdi, rcx
    rdi = v6250;

    // 0x1415ec468: add rcx, rdx
    rcx = v6197;

    // 0x1415ec4e5: mov rdx, rcx
    rdx = v6322;

    // 0x1415ec5b4: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4526;

    // 0x1415ec5b8: sub rcx, rdx
    rcx = t49;

    // 0x1415ec5bb: mov rax, rcx
    rax = v6793;

    // 0x1415ec5c3: add rdx, rax
    rdx = v6765;

    // 0x1415ec5cd: xor r13, qword ptr [rbp - 0xc8]
    r13 = t50;

    // 0x1415ec5d4: sub r13, rdx
    r13 = t51;

    // 0x1415ec5dc: add rax, r13
    rax = v6841;

    // 0x1415ec5df: sub rcx, rax
    rcx = v6793;

    // 0x1415ec5e6: mov rax, qword ptr [rbp - 0x38]
    rax = v4539;

    // 0x1415ec5ea: mov r8, rax
    r8 = v6872;

    // 0x1415ec5f5: mov rdi, rax
    rdi = v6872;

    // 0x1415ec5ff: mov rcx, rax
    rcx = v6872;

    // 0x1415ec60a: mov r15, r14
    r15 = v6184;

    // 0x1415ec611: mov rbx, qword ptr [rbp - 0x88]
    rbx = v6213;

    // 0x1415ec61c: mov r10, r8
    r10 = v6922;

    // 0x1415ec623: add r10, r14
    r10 = v6916;

    // 0x1415ec62a: mov rax, r15
    rax = v6943;

    // 0x1415ec631: add rax, r10
    rax = v6935;

    // 0x1415ec644: mov rdx, rax
    rdx = v6956;

    // 0x1415ec647: mov r12, qword ptr [rbp - 0x78]
    r12 = v4578;

    // 0x1415ec64b: lea r9, [rax + r12]
    r9 = v6982;

    // 0x1415ec652: add rax, rax
    rax = v6986;

    // 0x1415ec65c: sub r9, rax
    r9 = v6984;

    // 0x1415ec662: mov rax, qword ptr [rbp - 0x38]
    rax = v4539;

    // 0x1415ec66c: mov rax, qword ptr [rbp - 0x28]
    rax = v6853;

    // 0x1415ec67c: mov rax, qword ptr [rbp - 0x40]
    rax = v5217;

    // 0x1415ec680: or rax, qword ptr [rbp - 0x48]
    rax = v5051;

    // 0x1415ec69c: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v6984;

    // 0x1415ec6a3: and rdx, rax
    rdx = t52;

    // 0x1415ec6a6: shr r12, 0x28
    r12 = t53;

    // 0x1415ec6aa: mov rbx, r11
    rbx = v6973;

    // 0x1415ec6de: mov r15, qword ptr [rbp - 0x78]
    r15 = v4578;

    // 0x1415ec6e2: mov rax, r15
    rax = v7216;

    // 0x1415ec6e5: shr rax, 0x27
    rax = t54;

    // 0x1415ec6f6: adc ebx, r12d
    rbx = t55;

    // 0x1415ec6f9: add ebx, ecx
    rbx = t55;

    // 0x1415ec705: and r9, rax
    r9 = t56;

    // 0x1415ec70b: sbb ebx, r11d
    rbx = t55;

    // 0x1415ec70e: shl rbx, 0x28
    rbx = t57;

    // 0x1415ec712: or rbx, r9
    rbx = t58;

    // 0x1415ec715: mov rax, rbx
    rax = v7298;

    // 0x1415ec718: mov r11, rbx
    r11 = v7298;

    // 0x1415ec71b: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v6807;

    // 0x1415ec722: sub rax, rcx
    rax = t59;

    // 0x1415ec725: mov rsi, qword ptr [rbp - 0x90]
    rsi = v4200;

    // 0x1415ec72c: sub rsi, rcx
    rsi = t60;

    // 0x1415ec72f: add rcx, r13
    rcx = v7309;

    // 0x1415ec732: sub rax, r13
    rax = v7311;

    // 0x1415ec735: sub rsi, r13
    rsi = v7321;

    // 0x1415ec738: mov rbx, qword ptr [rbp - 0x88]
    rbx = v7034;

    // 0x1415ec73f: sub rax, rbx
    rax = v7337;

    // 0x1415ec742: mov r12, qword ptr [rbp - 0x20]
    r12 = v7051;

    // 0x1415ec74a: sub rsi, rbx
    rsi = v7345;

    // 0x1415ec751: sub rsi, rax
    rsi = v7369;

    // 0x1415ec754: add rcx, rdx
    rcx = v7329;

    // 0x1415ec757: mov rax, qword ptr [rbp - 0x28]
    rax = v6853;

    // 0x1415ec75b: sub rax, rdx
    rax = v7395;

    // 0x1415ec75e: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5529;

    // 0x1415ec766: add rcx, rsi
    rcx = v7387;

    // 0x1415ec769: sub rax, rsi
    rax = v7397;

    // 0x1415ec76c: mov r10, qword ptr [rbp - 0x98]
    r10 = v5636;

    // 0x1415ec777: add rax, rcx
    rax = v7411;

    // 0x1415ec788: mov r9, qword ptr [rbp - 0x68]
    r9 = v2852;

    // 0x1415ec78f: mov r14, qword ptr [rbp - 0x38]
    r14 = v4539;

    // 0x1415ec797: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3904;

    // 0x1415ec7a1: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4180;

    // 0x1415ec7a5: or rcx, qword ptr [rbp - 0x80]
    rcx = v4408;

    // 0x1415ec7a9: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4690;

    // 0x1415ec7ad: or rcx, rsi
    rcx = v7487;

    // 0x1415ec7b4: mov r13, rcx
    r13 = v7489;

    // 0x1415ec7be: lea rcx, [rdx + r8]
    rcx = v7468;

    // 0x1415ec7c2: mov rbx, r8
    rbx = v7496;

    // 0x1415ec7c5: mov r8, rdx
    r8 = v7468;

    // 0x1415ec7c8: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3984;

    // 0x1415ec7f7: sub rdx, rcx
    rdx = v7553;

    // 0x1415ec7fa: sub rdx, rbx
    rdx = v7565;

    // 0x1415ec7fd: add rbx, qword ptr [rbp - 0x70]
    rbx = v3943;

    // 0x1415ec801: add rbx, rcx
    rbx = v7581;

    // 0x1415ec804: mov rax, r10
    rax = v7427;

    // 0x1415ec807: or rax, rdi
    rax = v7405;

    // 0x1415ec812: add rbx, rdx
    rbx = v7589;

    // 0x1415ec819: mov rax, qword ptr [rbp - 0x148]
    rax = v4033;

    // 0x1415ec820: sub rax, r9
    rax = t61;

    // 0x1415ec823: sub rax, qword ptr [rbp - 0x100]
    rax = t62;

    // 0x1415ec82a: mov rcx, rax
    rcx = v7650;

    // 0x1415ec837: add rax, rcx
    rax = t63;

    // 0x1415ec845: mov rdx, qword ptr [rbp - 0x168]
    rdx = v2820;

    // 0x1415ec84c: or rdx, rcx
    rdx = v7690;

    // 0x1415ec84f: or rdx, rdi
    rdx = v7692;

    // 0x1415ec852: or rdx, rsi
    rdx = v7699;

    // 0x1415ec855: or rdx, r12
    rdx = v7706;

    // 0x1415ec858: mov rbx, r12
    rbx = v7363;

    // 0x1415ec85b: or rdx, r10
    rdx = v7713;

    // 0x1415ec85e: imul rdx, rax
    rdx = v7662;

    // 0x1415ec862: mov rax, qword ptr [rbp - 0x30]
    rax = v5899;

    // 0x1415ec873: add rax, rdx
    rax = t64;

    // 0x1415ec884: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v5483;

    // 0x1415ec89b: xor r14, qword ptr [rbp - 0xc8]
    r14 = t65;

    // 0x1415ec8a2: mov r12, qword ptr [rbp - 0x108]
    r12 = v4682;

    // 0x1415ec8a9: mov rcx, r12
    rcx = v7792;

    // 0x1415ec8ac: mov rdx, qword ptr [rbp - 0x128]
    rdx = v4552;

    // 0x1415ec8b3: or rcx, rdx
    rcx = v7796;

    // 0x1415ec8b6: lea r10, [r12 + rdx]
    r10 = v7796;

    // 0x1415ec8ba: mov rdi, r10
    rdi = v7805;

    // 0x1415ec8c0: mov r8, qword ptr [rbp - 0x50]
    r8 = v4565;

    // 0x1415ec8c4: sub r8, r15
    r8 = t66;

    // 0x1415ec8d3: mov r9, r14
    r9 = v7785;

    // 0x1415ec8d6: shr r9, cl
    r9 = t67;

    // 0x1415ec8d9: mov rcx, r13
    rcx = v7500;

    // 0x1415ec8e0: lea rsi, [r15 + rcx]
    rsi = v7216;

    // 0x1415ec8e4: mov r8, r15
    r8 = v7216;

    // 0x1415ec8e7: mov r15, r9
    r15 = v7857;

    // 0x1415ec8ea: sub r15, rsi
    r15 = t68;

    // 0x1415ec8fb: mov rax, r12
    rax = v7792;

    // 0x1415ec901: and rdi, rbx
    rdi = t69;

    // 0x1415ec908: shr rdx, 0x29
    rdx = t70;

    // 0x1415ec90f: or r13d, edx
    r13 = t71;

    // 0x1415ec915: adc r12d, edx
    r12 = t72;

    // 0x1415ec91e: sbb r12d, r13d
    r12 = t73;

    // 0x1415ec921: shl r12, 0x29
    r12 = t74;

    // 0x1415ec925: sub r10, rsi
    r10 = t75;

    // 0x1415ec928: sub r10, r15
    r10 = v7978;

    // 0x1415ec92b: add r10, r12
    r10 = t76;

    // 0x1415ec92e: add rcx, r15
    rcx = v7884;

    // 0x1415ec931: mov rdi, qword ptr [rbp - 0x50]
    rdi = v7819;

    // 0x1415ec935: sub rdi, rcx
    rdi = v8010;

    // 0x1415ec938: add r15, rsi
    r15 = v7870;

    // 0x1415ec940: sub rdi, r10
    rdi = v8012;

    // 0x1415ec943: add r15, r10
    r15 = v8020;

    // 0x1415ec94e: add r15, rdi
    r15 = v8040;

    // 0x1415ec951: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3682;

    // 0x1415ec958: mov rcx, rdi
    rcx = v8060;

    // 0x1415ec95b: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3964;

    // 0x1415ec96a: add rcx, rsi
    rcx = v8064;

    // 0x1415ec96d: sub r11, rcx
    r11 = t77;

    // 0x1415ec986: add rcx, r11
    rcx = v8078;

    // 0x1415ec989: sub r13, r11
    r13 = v8104;

    // 0x1415ec98c: mov rdx, qword ptr [rbp - 0x70]
    rdx = v7599;

    // 0x1415ec994: add r13, rcx
    r13 = v8112;

    // 0x1415ec997: mov rax, qword ptr [rbp - 0x110]
    rax = v5153;

    // 0x1415ec9a5: sub r8, r9
    r8 = t78;

    // 0x1415ec9ab: mov r11, qword ptr [rbp - 0x68]
    r11 = v7670;

    // 0x1415ec9c3: mov rsi, qword ptr [rbp - 0x170]
    rsi = v3251;

    // 0x1415ec9dd: or rcx, rdx
    rcx = v8210;

    // 0x1415ec9e0: imul r8, rcx
    r8 = v8151;

    // 0x1415ec9e4: add r8, r9
    r8 = t79;

    // 0x1415eca09: and rsi, r14
    rsi = t80;

    // 0x1415eca0c: mov rax, qword ptr [rbp - 0xb8]
    rax = v4591;

    // 0x1415eca13: sub rax, rsi
    rax = t81;

    // 0x1415eca16: mov r11, rsi
    r11 = v8261;

    // 0x1415eca1d: imul rax, rcx
    rax = v8270;

    // 0x1415eca21: mov r8, rax
    r8 = v8291;

    // 0x1415eca24: mov rax, rdi
    rax = v8060;

    // 0x1415eca42: mov rsi, rax
    rsi = v8308;

    // 0x1415eca48: mov r9, rax
    r9 = v8319;

    // 0x1415eca53: add r8, r11
    r8 = t82;

    // 0x1415eca5d: mov rax, qword ptr [rbp - 0xc0]
    rax = v4617;

    // 0x1415eca64: sub rax, r10
    rax = v8357;

    // 0x1415eca6e: mov r8, qword ptr [rbp - 0x60]
    r8 = v4180;

    // 0x1415eca80: mov rax, rdi
    rax = v8301;

    // 0x1415eca86: mov r14, rdx
    r14 = v8389;

    // 0x1415eca89: add rax, r9
    rax = v8324;

    // 0x1415ecab7: mov r11, rax
    r11 = v8395;

    // 0x1415ecabe: mov r9, rax
    r9 = v8395;

    // 0x1415ecae7: mov rdx, qword ptr [rbp - 0x178]
    rdx = v3417;

    // 0x1415ecaee: mov r10, qword ptr [rbp - 0x160]
    r10 = v3648;

    // 0x1415ecb24: mov rdi, rax
    rdi = v8395;

    // 0x1415ecb56: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v2673;

    // 0x1415ecb5d: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v5808;

    // 0x1415ecb67: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v6159;

    // 0x1415ecb72: mov rdx, qword ptr [rbp - 0x28]
    rdx = v7433;

    // 0x1415ecb7a: mov rdx, qword ptr [rbp - 0x38]
    rdx = v7621;

    // 0x1415ecb82: mov rdx, qword ptr [rbp - 0x30]
    rdx = v7745;

    // 0x1415ecb98: mov rdx, qword ptr [rbp - 0x78]
    rdx = v8223;

    // 0x1415ecba3: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v8338;

    // 0x1415ecbb1: mov r15, rcx
    r15 = v8684;

    // 0x1415ecbba: sete dl
    rdx = t83;

    // 0x1415ecbe2: mov rsi, qword ptr [rbp - 0x58]
    rsi = v8181;

    // 0x1415ecbea: sub rax, rcx
    rax = v8853;

    // 0x1415ecbf0: mov r9, qword ptr [rbp - 0x80]
    r9 = v4408;

    // 0x1415ecbf8: add r8, rax
    r8 = v8899;

    // 0x1415ecbfb: mov r10, qword ptr [rbp - 0xc0]
    r10 = v8359;

    // 0x1415ecc02: sub r10, r8
    r10 = v8911;

    // 0x1415ecc08: mov rdx, r8
    rdx = v8921;

    // 0x1415ecc0b: sub rdx, rsi
    rdx = v8929;

    // 0x1415ecc0e: add rdx, qword ptr [rbp - 0x50]
    rdx = v8261;

    // 0x1415ecc1c: mov r14, qword ptr [rbp - 0x60]
    r14 = v4180;

    // 0x1415ecc2e: add rdi, rsi
    rdi = v8955;

    // 0x1415ecc35: sub rsi, rdi
    rsi = v8951;

    // 0x1415ecc42: add r9, rsi
    r9 = v8977;

    // 0x1415ecc45: mov r11, qword ptr [rbp - 0x18]
    r11 = v4690;

    // 0x1415ecc4d: mov r12, r10
    r12 = v8913;

    // 0x1415ecc54: sub rdx, r11
    rdx = v8939;

    // 0x1415ecc57: mov r13, qword ptr [rbp - 0x48]
    r13 = v5051;

    // 0x1415ecc5f: sub r12, r11
    r12 = v8993;

    // 0x1415ecc62: sub r12, rdx
    r12 = v9013;

    // 0x1415ecc65: sub r8, r11
    r8 = v8921;

    // 0x1415ecc68: add r11, rcx
    r11 = v8879;

    // 0x1415ecc6b: add r11, rax
    r11 = v8899;

    // 0x1415ecc6e: mov rax, r12
    rax = v9021;

    // 0x1415ecc71: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5217;

    // 0x1415ecc79: sub r8, rax
    r8 = v9029;

    // 0x1415ecc7c: sub r8, rdx
    r8 = v9061;

    // 0x1415ecc7f: add r11, rdx
    r11 = v9009;

    // 0x1415ecc82: sub r12, rax
    r12 = v9021;

    // 0x1415ecc85: add r11, rax
    r11 = v9057;

    // 0x1415ecc88: mov r10, qword ptr [rbp - 0x10]
    r10 = v5529;

    // 0x1415ecc90: sub r12, r8
    r12 = v9085;

    // 0x1415ecc93: add r11, r8
    r11 = v9103;

    // 0x1415ecc96: mov rbx, qword ptr [rbp - 0x98]
    rbx = v5636;

    // 0x1415ecca1: add r11, r12
    r11 = v9125;

    // 0x1415eccab: mov rdx, qword ptr [rbp - 0x158]
    rdx = v4759;

    // 0x1415eccb2: mov r8, qword ptr [rbp - 0x150]
    r8 = v5248;

    // 0x1415eccb9: sub r8, rdx
    r8 = t84;

    // 0x1415eccc6: add rax, r8
    rax = t85;

    // 0x1415ecccd: mov r8, rcx
    r8 = v9055;

    // 0x1415eccd0: mov rcx, qword ptr [rbp - 0x140]
    rcx = v5705;

    // 0x1415eccd7: sub rcx, rdx
    rcx = t86;

    // 0x1415eccda: sub rcx, rax
    rcx = v9178;

    // 0x1415eccdd: mov r11, rcx
    r11 = v9186;

    // 0x1415eccea: add rcx, r11
    rcx = t87;

    // 0x1415ecced: add rdx, qword ptr [rbp - 0xe0]
    rdx = t88;

    // 0x1415eccf4: add rdx, rax
    rdx = v9206;

    // 0x1415ecd01: add rax, rdx
    rax = t89;

    // 0x1415ecd08: add rax, rcx
    rax = v9224;

    // 0x1415ecd20: sub rsi, r9
    rsi = v8969;

    // 0x1415ecd2d: add rcx, rsi
    rcx = v9269;

    // 0x1415ecd34: sub rsi, rcx
    rsi = v9261;

    // 0x1415ecd41: add rdx, rsi
    rdx = v9291;

    // 0x1415ecd48: sub rsi, rdx
    rsi = v9283;

    // 0x1415ecd55: add r8, rsi
    r8 = v9313;

    // 0x1415ecd5c: sub rsi, r8
    rsi = v9305;

    // 0x1415ecd69: add rsi, r10
    rsi = v9335;

    // 0x1415ecd70: add rax, qword ptr [rbp - 0x180]
    rax = v3080;

    // 0x1415ecd77: add rax, rdi
    rax = v9349;

    // 0x1415ecd7a: add rax, r9
    rax = v9357;

    // 0x1415ecd7d: add rax, rcx
    rax = v9365;

    // 0x1415ecd80: add rax, rdx
    rax = v9373;

    // 0x1415ecd83: add rax, r8
    rax = v9381;

    // 0x1415ecd86: add rax, rsi
    rax = v9389;

    // 0x1415ecd9d: mov r12, r15
    r12 = v8799;

    // 0x1415ecda7: pop rbp
    rbp = v2057;

    // 0x140499e74: mov rsp, r12
    rsp = v9423;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8699;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8712;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8725;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8738;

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
    r9 = v8052;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8134;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8773;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8786;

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
    rdx = v9129;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140015ed3: mov rsi, rcx
    rsi = v9451;

    // 0x140015ee4: or rsi, qword ptr [rsp + 0x70]
    rsi = v4065;

    // 0x140015ee9: shl r9, 0x2e
    r9 = t90;

    // 0x140015eed: or r9, rdx
    r9 = v9603;

    // 0x140015ef0: movabs rdx, 0xff51afd7ed558ccd
    rdx = 0xff51afd7ed558ccd;

    // 0x140015efa: mov r10, r9
    r10 = v9610;

    // 0x140015efd: imul r10, rdx
    r10 = t91;

    // 0x140015f01: mov rbx, r10
    rbx = v9621;

    // 0x140015f04: shr rbx, 0x20
    rbx = t92;

    // 0x140015f08: mov rcx, r10
    rcx = v9621;

    // 0x140015f0b: shr rcx, 0x3c
    rcx = t93;

    // 0x140015f0f: shr rbx, cl
    rbx = t94;

    // 0x140015f12: xor rbx, r10
    rbx = t95;

    // 0x140015f15: imul rbx, rdx
    rbx = t96;

    // 0x140015f19: xor rbx, r9
    rbx = t97;

    // 0x140015f1f: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x140015f32: imul rcx, rbx
    rcx = t98;

    // 0x140015f40: xor rdi, r9
    rdi = t99;

    // 0x140015f43: xor rdi, rcx
    rdi = t100;

    // 0x140015f46: imul rbx, rax
    rbx = t101;

    // 0x140015f51: sub rax, rbx
    rax = t102;

    // 0x140015f54: mov rcx, rdi
    rcx = v9696;

    // 0x140015f57: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t103;
    *(uint8_t*)0x7fff001fee4e = t104;
    *(uint8_t*)0x7fff001fee4d = t105;
    *(uint8_t*)0x7fff001fee4c = t106;
    *(uint8_t*)0x7fff001fee4b = t107;
    *(uint8_t*)0x7fff001fee4a = t108;
    *(uint8_t*)0x7fff001fee49 = t109;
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
    *(uint8_t*)0x7fff001fee77 = t110;
    *(uint8_t*)0x7fff001fee76 = t111;
    *(uint8_t*)0x7fff001fee75 = t112;
    *(uint8_t*)0x7fff001fee74 = t113;
    *(uint8_t*)0x7fff001fee73 = t114;
    *(uint8_t*)0x7fff001fee72 = t115;
    *(uint8_t*)0x7fff001fee71 = t116;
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
    *(uint8_t*)0x7fff001fee97 = t117;
    *(uint8_t*)0x7fff001fee96 = t118;
    *(uint8_t*)0x7fff001fee95 = t119;
    *(uint8_t*)0x7fff001fee94 = t120;
    *(uint8_t*)0x7fff001fee93 = t121;
    *(uint8_t*)0x7fff001fee92 = t122;
    *(uint8_t*)0x7fff001fee91 = t123;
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
    *(uint8_t*)0x7fff001feecf = t124;
    *(uint8_t*)0x7fff001feece = t125;
    *(uint8_t*)0x7fff001feecd = t126;
    *(uint8_t*)0x7fff001feecc = t127;
    *(uint8_t*)0x7fff001feecb = t128;
    *(uint8_t*)0x7fff001feeca = t129;
    *(uint8_t*)0x7fff001feec9 = t130;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t131;
    *(uint8_t*)0x7fff001fee26 = t132;
    *(uint8_t*)0x7fff001fee25 = t133;
    *(uint8_t*)0x7fff001fee24 = t134;
    *(uint8_t*)0x7fff001fee23 = t135;
    *(uint8_t*)0x7fff001fee22 = t136;
    *(uint8_t*)0x7fff001fee21 = t137;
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
    *(uint8_t*)0x7fff001fef2f = t138;
    *(uint8_t*)0x7fff001fef2e = t139;
    *(uint8_t*)0x7fff001fef2d = t140;
    *(uint8_t*)0x7fff001fef2c = t141;
    *(uint8_t*)0x7fff001fef2b = t142;
    *(uint8_t*)0x7fff001fef2a = t143;
    *(uint8_t*)0x7fff001fef29 = t144;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t145;
    *(uint8_t*)0x7fff001fef3e = t146;
    *(uint8_t*)0x7fff001fef3d = t147;
    *(uint8_t*)0x7fff001fef3c = t148;
    *(uint8_t*)0x7fff001fef3b = t149;
    *(uint8_t*)0x7fff001fef3a = t150;
    *(uint8_t*)0x7fff001fef39 = t151;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t152;
    *(uint8_t*)0x7fff001fef46 = t153;
    *(uint8_t*)0x7fff001fef45 = t154;
    *(uint8_t*)0x7fff001fef44 = t155;
    *(uint8_t*)0x7fff001fef43 = t156;
    *(uint8_t*)0x7fff001fef42 = t157;
    *(uint8_t*)0x7fff001fef41 = t158;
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
    *(uint8_t*)0x7fff001fef67 = t159;
    *(uint8_t*)0x7fff001fef66 = t160;
    *(uint8_t*)0x7fff001fef65 = t161;
    *(uint8_t*)0x7fff001fef64 = t162;
    *(uint8_t*)0x7fff001fef63 = t163;
    *(uint8_t*)0x7fff001fef62 = t164;
    *(uint8_t*)0x7fff001fef61 = t165;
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
    *(uint8_t*)0x7fff001fef97 = t166;
    *(uint8_t*)0x7fff001fef96 = t167;
    *(uint8_t*)0x7fff001fef95 = t168;
    *(uint8_t*)0x7fff001fef94 = t169;
    *(uint8_t*)0x7fff001fef93 = t170;
    *(uint8_t*)0x7fff001fef92 = t171;
    *(uint8_t*)0x7fff001fef91 = t172;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t173;
    *(uint8_t*)0x7fff001fef9e = t174;
    *(uint8_t*)0x7fff001fef9d = t175;
    *(uint8_t*)0x7fff001fef9c = t176;
    *(uint8_t*)0x7fff001fef9b = t177;
    *(uint8_t*)0x7fff001fef9a = t178;
    *(uint8_t*)0x7fff001fef99 = t179;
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
    *(uint8_t*)0x7fff001fefb7 = t180;
    *(uint8_t*)0x7fff001fefb6 = t181;
    *(uint8_t*)0x7fff001fefb5 = t182;
    *(uint8_t*)0x7fff001fefb4 = t183;
    *(uint8_t*)0x7fff001fefb3 = t184;
    *(uint8_t*)0x7fff001fefb2 = t185;
    *(uint8_t*)0x7fff001fefb1 = t186;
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

    // 0x1403c7abf: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400f316f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400f3180: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1415eb923: push rbp
    *(uint8_t*)0x7fff001fee37 = t159;
    *(uint8_t*)0x7fff001fee36 = t160;
    *(uint8_t*)0x7fff001fee35 = t161;
    *(uint8_t*)0x7fff001fee34 = t162;
    *(uint8_t*)0x7fff001fee33 = t163;
    *(uint8_t*)0x7fff001fee32 = t164;
    *(uint8_t*)0x7fff001fee31 = t165;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1415eb94f: cmp r14, rax
    *(bytes<0>*)<sym> = 0xf3e7a1caf0187309;

    // 0x1415eb956: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v2820;

    // 0x1415eb969: cmp r14, rax
    *(bytes<0>*)<sym> = 0xf3e7a1caf018730a;

    // 0x1415eb9ae: cmp r14, rdi
    *(bytes<0>*)<sym> = 0xc0232703bab32af7;

    // 0x1415eb9b1: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1415eb9c1: cmp r14, rdi
    *(bytes<0>*)<sym> = 0xc0232703bab32af8;

    // 0x1415eb9fa: cmp r14, rdi
    *(bytes<0>*)<sym> = 0x8a19b47764687a6e;

    // 0x1415eba30: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v3052;

    // 0x1415eba4c: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v2673;

    // 0x1415eba69: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3115;

    // 0x1415eba9d: mov qword ptr [rbp - 0x180], rdi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x1;
    *(uint8_t*)0x7fff001fecb3 = 0x40;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x3d;
    *(uint64_t*)0x7fff001fecb0 = v3080;

    // 0x1415ebace: mov qword ptr [rbp - 0x170], r10
    *(uint8_t*)0x7fff001fecc7 = 0x71;
    *(uint8_t*)0x7fff001fecc6 = 0xc2;
    *(uint8_t*)0x7fff001fecc5 = 0x26;
    *(uint8_t*)0x7fff001fecc4 = 0xa1;
    *(uint8_t*)0x7fff001fecc3 = 0xac;
    *(uint8_t*)0x7fff001fecc2 = 0xf3;
    *(uint8_t*)0x7fff001fecc1 = 0x4c;
    *(uint64_t*)0x7fff001fecc0 = v3251;

    // 0x1415ebaff: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v2894;

    // 0x1415ebb5b: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = 0x42;
    *(uint8_t*)0x7fff001fecbe = 0xa1;
    *(uint8_t*)0x7fff001fecbd = 0x85;
    *(uint8_t*)0x7fff001fecbc = 0x26;
    *(uint8_t*)0x7fff001fecbb = 0x55;
    *(uint8_t*)0x7fff001fecba = 0xdd;
    *(uint8_t*)0x7fff001fecb9 = 0x2c;
    *(uint64_t*)0x7fff001fecb8 = v3417;

    // 0x1415ebbb4: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v2968;

    // 0x1415ebbf2: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2987;

    // 0x1415ebc28: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x1;
    *(uint8_t*)0x7fff001fecd3 = 0x40;
    *(uint8_t*)0x7fff001fecd2 = 0x1;
    *(uint8_t*)0x7fff001fecd1 = 0x5e;
    *(uint64_t*)0x7fff001fecd0 = v3648;

    // 0x1415ebc75: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3740;

    // 0x1415ebcb2: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3682;

    // 0x1415ebd02: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x5d;
    *(uint8_t*)0x7fff001fed06 = 0xf3;
    *(uint8_t*)0x7fff001fed05 = 0x3b;
    *(uint8_t*)0x7fff001fed04 = 0x9d;
    *(uint8_t*)0x7fff001fed03 = 0xea;
    *(uint8_t*)0x7fff001fed02 = 0x89;
    *(uint8_t*)0x7fff001fed01 = 0xed;
    *(uint64_t*)0x7fff001fed00 = v3904;

    // 0x1415ebd13: mov qword ptr [rbp - 0x68], r13
    *(uint64_t*)0x7fff001fedc8 = v2852;

    // 0x1415ebd1d: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3943;

    // 0x1415ebd28: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v3964;

    // 0x1415ebd39: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x69;
    *(uint8_t*)0x7fff001fecfe = 0xe2;
    *(uint8_t*)0x7fff001fecfd = 0x30;
    *(uint8_t*)0x7fff001fecfc = 0xd5;
    *(uint8_t*)0x7fff001fecfb = 0x22;
    *(uint8_t*)0x7fff001fecfa = 0xc0;
    *(uint8_t*)0x7fff001fecf9 = 0xae;
    *(uint64_t*)0x7fff001fecf8 = v3984;

    // 0x1415ebd50: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v4012;

    // 0x1415ebd5f: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t187;
    *(uint8_t*)0x7fff001fecee = t188;
    *(uint8_t*)0x7fff001feced = t189;
    *(uint8_t*)0x7fff001fecec = t190;
    *(uint8_t*)0x7fff001feceb = t191;
    *(uint8_t*)0x7fff001fecea = t192;
    *(uint8_t*)0x7fff001fece9 = t193;
    *(uint64_t*)0x7fff001fece8 = v4033;

    // 0x1415ebd7b: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4075;

    // 0x1415ebdc3: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xe6297234013733d3;

    // 0x1415ebdd3: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4180;

    // 0x1415ebe8a: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v4389;

    // 0x1415ebe97: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4408;

    // 0x1415ebec0: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t194;
    *(uint8_t*)0x7fff001feda6 = t195;
    *(uint8_t*)0x7fff001feda5 = t196;
    *(uint8_t*)0x7fff001feda4 = t197;
    *(uint8_t*)0x7fff001feda3 = t198;
    *(uint8_t*)0x7fff001feda2 = t199;
    *(uint8_t*)0x7fff001feda1 = t200;
    *(uint64_t*)0x7fff001feda0 = v4200;

    // 0x1415ebee2: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0xa4;
    *(uint8_t*)0x7fff001fed56 = 0x34;
    *(uint8_t*)0x7fff001fed55 = 0x65;
    *(uint8_t*)0x7fff001fed54 = 0xd3;
    *(uint8_t*)0x7fff001fed53 = 0xec;
    *(uint8_t*)0x7fff001fed52 = 0x47;
    *(uint8_t*)0x7fff001fed51 = 0x75;
    *(uint64_t*)0x7fff001fed50 = v4500;

    // 0x1415ebeed: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t201;
    *(uint8_t*)0x7fff001fed86 = t202;
    *(uint8_t*)0x7fff001fed85 = t203;
    *(uint8_t*)0x7fff001fed84 = t204;
    *(uint8_t*)0x7fff001fed83 = t205;
    *(uint8_t*)0x7fff001fed82 = t206;
    *(uint8_t*)0x7fff001fed81 = t207;
    *(uint64_t*)0x7fff001fed80 = v4513;

    // 0x1415ebef8: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t208;
    *(uint8_t*)0x7fff001fee0e = t209;
    *(uint8_t*)0x7fff001fee0d = t210;
    *(uint8_t*)0x7fff001fee0c = t211;
    *(uint8_t*)0x7fff001fee0b = t212;
    *(uint8_t*)0x7fff001fee0a = t213;
    *(uint8_t*)0x7fff001fee09 = t214;
    *(uint64_t*)0x7fff001fee08 = v4526;

    // 0x1415ebf00: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4539;

    // 0x1415ebf0b: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t215;
    *(uint8_t*)0x7fff001fed0e = t216;
    *(uint8_t*)0x7fff001fed0d = t217;
    *(uint8_t*)0x7fff001fed0c = t218;
    *(uint8_t*)0x7fff001fed0b = t219;
    *(uint8_t*)0x7fff001fed0a = t220;
    *(uint8_t*)0x7fff001fed09 = t221;
    *(uint64_t*)0x7fff001fed08 = v4552;

    // 0x1415ebf19: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t222;
    *(uint8_t*)0x7fff001fede6 = t223;
    *(uint8_t*)0x7fff001fede5 = t224;
    *(uint8_t*)0x7fff001fede4 = t225;
    *(uint8_t*)0x7fff001fede3 = t226;
    *(uint8_t*)0x7fff001fede2 = t227;
    *(uint8_t*)0x7fff001fede1 = t228;
    *(uint64_t*)0x7fff001fede0 = v4565;

    // 0x1415ebf24: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t229;
    *(uint8_t*)0x7fff001fedbe = t230;
    *(uint8_t*)0x7fff001fedbd = t231;
    *(uint8_t*)0x7fff001fedbc = t232;
    *(uint8_t*)0x7fff001fedbb = t233;
    *(uint8_t*)0x7fff001fedba = t234;
    *(uint8_t*)0x7fff001fedb9 = t235;
    *(uint64_t*)0x7fff001fedb8 = v4578;

    // 0x1415ebf2f: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t236;
    *(uint8_t*)0x7fff001fed7e = t237;
    *(uint8_t*)0x7fff001fed7d = t238;
    *(uint8_t*)0x7fff001fed7c = t239;
    *(uint8_t*)0x7fff001fed7b = t240;
    *(uint8_t*)0x7fff001fed7a = t241;
    *(uint8_t*)0x7fff001fed79 = t242;
    *(uint64_t*)0x7fff001fed78 = v4591;

    // 0x1415ebf3d: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t243;
    *(uint8_t*)0x7fff001fed6e = t244;
    *(uint8_t*)0x7fff001fed6d = t245;
    *(uint8_t*)0x7fff001fed6c = t246;
    *(uint8_t*)0x7fff001fed6b = t247;
    *(uint8_t*)0x7fff001fed6a = t248;
    *(uint8_t*)0x7fff001fed69 = t249;
    *(uint64_t*)0x7fff001fed68 = v4604;

    // 0x1415ebf4b: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t250;
    *(uint8_t*)0x7fff001fed76 = t251;
    *(uint8_t*)0x7fff001fed75 = t252;
    *(uint8_t*)0x7fff001fed74 = t253;
    *(uint8_t*)0x7fff001fed73 = t254;
    *(uint8_t*)0x7fff001fed72 = t255;
    *(uint8_t*)0x7fff001fed71 = t256;
    *(uint64_t*)0x7fff001fed70 = v4617;

    // 0x1415ebf5c: mov qword ptr [rcx + r11], r15
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x7f;
    *(uint8_t*)0x7fff001ff024 = 0xff;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x1f;
    *(uint8_t*)0x7fff001ff021 = 0xf0;
    *(uint64_t*)0x7fff001ff020 = v4065;

    // 0x1415ebf77: cmp r12, rax
    *(bytes<0>*)<sym> = t257;

    // 0x1415ebf9a: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4690;

    // 0x1415ebfca: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = t258;
    *(uint8_t*)0x7fff001fecde = t259;
    *(uint8_t*)0x7fff001fecdd = t260;
    *(uint8_t*)0x7fff001fecdc = t261;
    *(uint8_t*)0x7fff001fecdb = t262;
    *(uint8_t*)0x7fff001fecda = t263;
    *(uint8_t*)0x7fff001fecd9 = t264;
    *(uint64_t*)0x7fff001fecd8 = v4759;

    // 0x1415ec089: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x62;
    *(uint8_t*)0x7fff001fed16 = 0x32;
    *(uint8_t*)0x7fff001fed15 = 0x21;
    *(uint8_t*)0x7fff001fed14 = 0xbb;
    *(uint8_t*)0x7fff001fed13 = 0xcd;
    *(uint8_t*)0x7fff001fed12 = 0x2f;
    *(uint8_t*)0x7fff001fed11 = 0x7e;
    *(uint64_t*)0x7fff001fed10 = v4972;

    // 0x1415ec0a7: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0xa;
    *(uint8_t*)0x7fff001fed1e = 0x4a;
    *(uint8_t*)0x7fff001fed1d = 0x52;
    *(uint8_t*)0x7fff001fed1c = 0xe1;
    *(uint8_t*)0x7fff001fed1b = 0x10;
    *(uint8_t*)0x7fff001fed1a = 0xf6;
    *(uint8_t*)0x7fff001fed19 = 0x50;
    *(uint64_t*)0x7fff001fed18 = v5012;

    // 0x1415ec0c8: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5051;

    // 0x1415ec11a: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x94;
    *(uint8_t*)0x7fff001fed26 = 0xde;
    *(uint8_t*)0x7fff001fed25 = 0xde;
    *(uint8_t*)0x7fff001fed24 = 0x96;
    *(uint8_t*)0x7fff001fed23 = 0x72;
    *(uint8_t*)0x7fff001fed22 = 0x37;
    *(uint8_t*)0x7fff001fed21 = 0x8b;
    *(uint64_t*)0x7fff001fed20 = v5153;

    // 0x1415ec155: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5217;

    // 0x1415ec163: mov qword ptr [rbp - 0x150], r10
    *(uint8_t*)0x7fff001fece7 = 0xf6;
    *(uint8_t*)0x7fff001fece6 = 0x97;
    *(uint8_t*)0x7fff001fece5 = 0x4a;
    *(uint8_t*)0x7fff001fece4 = 0x32;
    *(uint8_t*)0x7fff001fece3 = 0xb7;
    *(uint8_t*)0x7fff001fece2 = 0xb3;
    *(uint8_t*)0x7fff001fece1 = 0x7b;
    *(uint64_t*)0x7fff001fece0 = v5248;

    // 0x1415ec232: mov byte ptr [rbp - 1], sil
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1415ec258: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5529;

    // 0x1415ec2a2: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xf59dc168e6760cf2;

    // 0x1415ec2c2: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4682;

    // 0x1415ec2eb: mov qword ptr [rbp - 0x140], r14
    *(uint8_t*)0x7fff001fecf7 = 0xbe;
    *(uint8_t*)0x7fff001fecf6 = 0xc7;
    *(uint8_t*)0x7fff001fecf5 = 0x43;
    *(uint8_t*)0x7fff001fecf4 = 0x9e;
    *(uint8_t*)0x7fff001fecf3 = 0x46;
    *(uint8_t*)0x7fff001fecf2 = 0x4d;
    *(uint8_t*)0x7fff001fecf1 = 0x46;
    *(uint64_t*)0x7fff001fecf0 = v5705;

    // 0x1415ec325: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5636;

    // 0x1415ec333: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x4a;
    *(uint8_t*)0x7fff001fed66 = 0x63;
    *(uint8_t*)0x7fff001fed65 = 0xd5;
    *(uint8_t*)0x7fff001fed64 = 0xa6;
    *(uint8_t*)0x7fff001fed63 = 0xd4;
    *(uint8_t*)0x7fff001fed62 = 0xc7;
    *(uint8_t*)0x7fff001fed61 = 0x43;
    *(uint64_t*)0x7fff001fed60 = v5808;

    // 0x1415ec36c: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x51;
    *(uint8_t*)0x7fff001fed36 = 0x79;
    *(uint8_t*)0x7fff001fed35 = 0x2a;
    *(uint8_t*)0x7fff001fed34 = 0xc3;
    *(uint8_t*)0x7fff001fed33 = 0xda;
    *(uint8_t*)0x7fff001fed32 = 0x9e;
    *(uint8_t*)0x7fff001fed31 = 0x9c;
    *(uint64_t*)0x7fff001fed30 = v5879;

    // 0x1415ec37a: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v5899;

    // 0x1415ec3a4: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = 0x19;
    *(uint8_t*)0x7fff001fed8e = 0x3f;
    *(uint8_t*)0x7fff001fed8d = 0x47;
    *(uint8_t*)0x7fff001fed8c = 0x49;
    *(uint8_t*)0x7fff001fed8b = 0xe2;
    *(uint8_t*)0x7fff001fed8a = 0x50;
    *(uint8_t*)0x7fff001fed89 = 0xf8;
    *(uint64_t*)0x7fff001fed88 = v5483;

    // 0x1415ec412: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6159;

    // 0x1415ec44d: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v6213;

    // 0x1415ec4a8: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415ec4b1: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415ec4bc: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v6379;

    // 0x1415ec4ee: cmp r10, rdi
    *(bytes<0>*)<sym> = v6246;

    // 0x1415ec4f4: cmp rcx, rdi
    *(bytes<0>*)<sym> = v6322;

    // 0x1415ec549: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415ec54f: test edx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415ec55e: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415ec56a: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415ec5c6: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0xf8;
    *(uint8_t*)0x7fff001fed3e = 0xd9;
    *(uint8_t*)0x7fff001fed3d = 0x66;
    *(uint8_t*)0x7fff001fed3c = 0xa1;
    *(uint8_t*)0x7fff001fed3b = 0x14;
    *(uint8_t*)0x7fff001fed3a = 0xde;
    *(uint8_t*)0x7fff001fed39 = 0xe5;
    *(uint64_t*)0x7fff001fed38 = v6807;

    // 0x1415ec5e2: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t265;
    *(uint8_t*)0x7fff001fee0e = t266;
    *(uint8_t*)0x7fff001fee0d = t267;
    *(uint8_t*)0x7fff001fee0c = t268;
    *(uint8_t*)0x7fff001fee0b = t269;
    *(uint8_t*)0x7fff001fee0a = t270;
    *(uint8_t*)0x7fff001fee09 = t271;
    *(uint64_t*)0x7fff001fee08 = v6853;

    // 0x1415ec655: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t272;
    *(uint8_t*)0x7fff001fed4e = t273;
    *(uint8_t*)0x7fff001fed4d = t274;
    *(uint8_t*)0x7fff001fed4c = t275;
    *(uint8_t*)0x7fff001fed4b = t276;
    *(uint8_t*)0x7fff001fed4a = t277;
    *(uint8_t*)0x7fff001fed49 = t278;
    *(uint64_t*)0x7fff001fed48 = v6984;

    // 0x1415ec675: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7034;

    // 0x1415ec684: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7051;

    // 0x1415ec695: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v7071;

    // 0x1415ec6bb: cmp r14, r10
    *(bytes<0>*)<sym> = v6916;

    // 0x1415ec6cc: cmp r11, r10
    *(bytes<0>*)<sym> = v6973;

    // 0x1415ec6ef: cmp rdx, qword ptr [rbp - 0xf0]
    *(bytes<0>*)<sym> = v7091;

    // 0x1415ec6f6: adc ebx, r12d
    *(bytes<0>*)<sym> = t279;

    // 0x1415ec708: cmp rdx, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415ec77a: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0xf8;
    *(uint8_t*)0x7fff001fee0e = 0xd9;
    *(uint8_t*)0x7fff001fee0d = 0x66;
    *(uint8_t*)0x7fff001fee0c = 0xa1;
    *(uint8_t*)0x7fff001fee0b = 0x14;
    *(uint8_t*)0x7fff001fee0a = 0xde;
    *(uint8_t*)0x7fff001fee09 = 0xe5;
    *(uint64_t*)0x7fff001fee08 = v7433;

    // 0x1415ec7b7: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7489;

    // 0x1415ec80a: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7599;

    // 0x1415ec815: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xf0;
    *(uint64_t*)0x7fff001fedf8 = v7621;

    // 0x1415ec83e: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7670;

    // 0x1415ec876: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t280;
    *(uint8_t*)0x7fff001fee06 = t281;
    *(uint8_t*)0x7fff001fee05 = t282;
    *(uint8_t*)0x7fff001fee04 = t283;
    *(uint8_t*)0x7fff001fee03 = t284;
    *(uint8_t*)0x7fff001fee02 = t285;
    *(uint8_t*)0x7fff001fee01 = t286;
    *(uint64_t*)0x7fff001fee00 = v7745;

    // 0x1415ec8c7: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t287;
    *(uint8_t*)0x7fff001fede6 = t288;
    *(uint8_t*)0x7fff001fede5 = t289;
    *(uint8_t*)0x7fff001fede4 = t290;
    *(uint8_t*)0x7fff001fede3 = t291;
    *(uint8_t*)0x7fff001fede2 = t292;
    *(uint8_t*)0x7fff001fede1 = t293;
    *(uint64_t*)0x7fff001fede0 = v7819;

    // 0x1415ec90f: or r13d, edx
    *(bytes<0>*)<sym> = t294;

    // 0x1415ec912: cmp rdi, rax
    *(bytes<0>*)<sym> = v7899;

    // 0x1415ec915: adc r12d, edx
    *(bytes<0>*)<sym> = t295;

    // 0x1415ec91b: cmp rdi, r10
    *(bytes<0>*)<sym> = v7899;

    // 0x1415ec91e: sbb r12d, r13d
    *(bytes<0>*)<sym> = t296;

    // 0x1415ec9ce: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v8181;

    // 0x1415ec9e7: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t297;
    *(uint8_t*)0x7fff001fedbe = t298;
    *(uint8_t*)0x7fff001fedbd = t299;
    *(uint8_t*)0x7fff001fedbc = t300;
    *(uint8_t*)0x7fff001fedbb = t301;
    *(uint8_t*)0x7fff001fedba = t302;
    *(uint8_t*)0x7fff001fedb9 = t303;
    *(uint64_t*)0x7fff001fedb8 = v8223;

    // 0x1415eca19: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t304;
    *(uint8_t*)0x7fff001fede6 = t305;
    *(uint8_t*)0x7fff001fede5 = t306;
    *(uint8_t*)0x7fff001fede4 = t307;
    *(uint8_t*)0x7fff001fede3 = t308;
    *(uint8_t*)0x7fff001fede2 = t309;
    *(uint8_t*)0x7fff001fede1 = t310;
    *(uint64_t*)0x7fff001fede0 = v8261;

    // 0x1415eca56: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t311;
    *(uint8_t*)0x7fff001fed7e = t312;
    *(uint8_t*)0x7fff001fed7d = t313;
    *(uint8_t*)0x7fff001fed7c = t314;
    *(uint8_t*)0x7fff001fed7b = t315;
    *(uint8_t*)0x7fff001fed7a = t316;
    *(uint8_t*)0x7fff001fed79 = t317;
    *(uint64_t*)0x7fff001fed78 = v8338;

    // 0x1415eca67: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t318;
    *(uint8_t*)0x7fff001fed76 = t319;
    *(uint8_t*)0x7fff001fed75 = t320;
    *(uint8_t*)0x7fff001fed74 = t321;
    *(uint8_t*)0x7fff001fed73 = t322;
    *(uint8_t*)0x7fff001fed72 = t323;
    *(uint8_t*)0x7fff001fed71 = t324;
    *(uint64_t*)0x7fff001fed70 = v8359;

    // 0x1415ecace: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415ecad7: cmp edi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415ecaf5: mov qword ptr [rcx + rdx], r10
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x5e;
    *(uint64_t*)0x7fff001ff008 = v8529;

    // 0x1415ecb3d: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415ecb43: test r11d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415ecb54: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415ecb64: mov qword ptr [rcx], rdx
    *(uint8_t*)0x7fff001fee47 = 0x4a;
    *(uint8_t*)0x7fff001fee46 = 0x63;
    *(uint8_t*)0x7fff001fee45 = 0xd5;
    *(uint8_t*)0x7fff001fee44 = 0xa6;
    *(uint8_t*)0x7fff001fee43 = 0xd4;
    *(uint8_t*)0x7fff001fee42 = 0xc7;
    *(uint8_t*)0x7fff001fee41 = 0x43;
    *(uint64_t*)0x7fff001fee40 = v8686;

    // 0x1415ecb6e: mov qword ptr [rcx + 8], rdx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v8699;

    // 0x1415ecb76: mov qword ptr [rcx + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = 0xf8;
    *(uint8_t*)0x7fff001fee76 = 0xd9;
    *(uint8_t*)0x7fff001fee75 = 0x66;
    *(uint8_t*)0x7fff001fee74 = 0xa1;
    *(uint8_t*)0x7fff001fee73 = 0x14;
    *(uint8_t*)0x7fff001fee72 = 0xde;
    *(uint8_t*)0x7fff001fee71 = 0xe5;
    *(uint64_t*)0x7fff001fee70 = v8712;

    // 0x1415ecb7e: mov qword ptr [rcx + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x7f;
    *(uint8_t*)0x7fff001fee8c = 0xff;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x1f;
    *(uint8_t*)0x7fff001fee89 = 0xf0;
    *(uint64_t*)0x7fff001fee88 = v8725;

    // 0x1415ecb86: mov qword ptr [rcx + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t325;
    *(uint8_t*)0x7fff001fee96 = t326;
    *(uint8_t*)0x7fff001fee95 = t327;
    *(uint8_t*)0x7fff001fee94 = t328;
    *(uint8_t*)0x7fff001fee93 = t329;
    *(uint8_t*)0x7fff001fee92 = t330;
    *(uint8_t*)0x7fff001fee91 = t331;
    *(uint64_t*)0x7fff001fee90 = v8738;

    // 0x1415ecb8a: mov qword ptr [rcx + 0xe8], r15
    *(uint8_t*)0x7fff001fef2f = t332;
    *(uint8_t*)0x7fff001fef2e = t333;
    *(uint8_t*)0x7fff001fef2d = t334;
    *(uint8_t*)0x7fff001fef2c = t335;
    *(uint8_t*)0x7fff001fef2b = t336;
    *(uint8_t*)0x7fff001fef2a = t337;
    *(uint8_t*)0x7fff001fef29 = t338;
    *(uint64_t*)0x7fff001fef28 = v8052;

    // 0x1415ecb91: mov qword ptr [rcx + 0xf0], r13
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x7f;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x1f;
    *(uint8_t*)0x7fff001fef31 = 0xf0;
    *(uint64_t*)0x7fff001fef30 = v8134;

    // 0x1415ecb9c: mov qword ptr [rcx + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t339;
    *(uint8_t*)0x7fff001fef46 = t340;
    *(uint8_t*)0x7fff001fef45 = t341;
    *(uint8_t*)0x7fff001fef44 = t342;
    *(uint8_t*)0x7fff001fef43 = t343;
    *(uint8_t*)0x7fff001fef42 = t344;
    *(uint8_t*)0x7fff001fef41 = t345;
    *(uint64_t*)0x7fff001fef40 = v8773;

    // 0x1415ecbaa: mov qword ptr [rcx + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t346;
    *(uint8_t*)0x7fff001fef66 = t347;
    *(uint8_t*)0x7fff001fef65 = t348;
    *(uint8_t*)0x7fff001fef64 = t349;
    *(uint8_t*)0x7fff001fef63 = t350;
    *(uint8_t*)0x7fff001fef62 = t351;
    *(uint8_t*)0x7fff001fef61 = t352;
    *(uint64_t*)0x7fff001fef60 = v8786;

    // 0x1415ecca4: mov qword ptr [r15 + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v9129;

    // 0x1415ecd0b: mov qword ptr [r15 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t353;
    *(uint8_t*)0x7fff001fefde = t354;
    *(uint8_t*)0x7fff001fefdd = t355;
    *(uint8_t*)0x7fff001fefdc = t356;
    *(uint8_t*)0x7fff001fefdb = t357;
    *(uint8_t*)0x7fff001fefda = t358;
    *(uint8_t*)0x7fff001fefd9 = t359;
    *(uint64_t*)0x7fff001fefd8 = v9236;

    // 0x140499e77: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0x9e;
    *(uint64_t*)0x7fff001fee38 = 0x140499e7c;

    // 0x140499e84: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0x9e;
    *(uint64_t*)0x7fff001feff8 = 0x140499e88;

    // 0x140015eca: push r14
    *(uint8_t*)0x7fff001feff7 = t360;
    *(uint8_t*)0x7fff001feff6 = t361;
    *(uint8_t*)0x7fff001feff5 = t362;
    *(uint8_t*)0x7fff001feff4 = t363;
    *(uint8_t*)0x7fff001feff3 = t364;
    *(uint8_t*)0x7fff001feff2 = t365;
    *(uint8_t*)0x7fff001feff1 = t366;
    *(uint64_t*)0x7fff001feff0 = v9463;

    // 0x140015ecc: push rsi
    *(uint8_t*)0x7fff001fefef = t367;
    *(uint8_t*)0x7fff001fefee = t368;
    *(uint8_t*)0x7fff001fefed = t369;
    *(uint8_t*)0x7fff001fefec = t370;
    *(uint8_t*)0x7fff001fefeb = t371;
    *(uint8_t*)0x7fff001fefea = t372;
    *(uint8_t*)0x7fff001fefe9 = t373;
    *(uint64_t*)0x7fff001fefe8 = v9471;

    // 0x140015ecd: push rdi
    *(uint8_t*)0x7fff001fefe7 = t374;
    *(uint8_t*)0x7fff001fefe6 = t375;
    *(uint8_t*)0x7fff001fefe5 = t376;
    *(uint8_t*)0x7fff001fefe4 = t377;
    *(uint8_t*)0x7fff001fefe3 = t378;
    *(uint8_t*)0x7fff001fefe2 = t379;
    *(uint8_t*)0x7fff001fefe1 = t380;
    *(uint64_t*)0x7fff001fefe0 = v9503;

    // 0x140015ece: push rbx
    *(uint8_t*)0x7fff001fefdf = t381;
    *(uint8_t*)0x7fff001fefde = t382;
    *(uint8_t*)0x7fff001fefdd = t383;
    *(uint8_t*)0x7fff001fefdc = t384;
    *(uint8_t*)0x7fff001fefdb = t385;
    *(uint8_t*)0x7fff001fefda = t386;
    *(uint8_t*)0x7fff001fefd9 = t387;
    *(uint64_t*)0x7fff001fefd8 = v9501;

    // 0x140015f1c: mov qword ptr [rsi], r8
    *(uint8_t*)0x7fff001ff067 = 0xf8;
    *(uint8_t*)0x7fff001ff066 = 0xd9;
    *(uint8_t*)0x7fff001ff065 = 0x66;
    *(uint8_t*)0x7fff001ff064 = 0xa1;
    *(uint8_t*)0x7fff001ff063 = 0x14;
    *(uint8_t*)0x7fff001ff062 = 0xde;
    *(uint8_t*)0x7fff001ff061 = 0xe5;
    *(uint64_t*)0x7fff001ff060 = v9457;

    // 0x140015f57: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x1;
    *(uint8_t*)0x7fff001fefa9 = 0x5f;
    *(uint64_t*)0x7fff001fefa8 = 0x140015f59;

    // 0xae16c8fe30793108: add byte ptr [rax], al
    *(uint8_t*)0xae16c8fe30793108 = t388;
    *(uint8_t*)0xae16c8fe30793108 = t388;

    // 0xae16c8fe3079310a: add byte ptr [rax], al
    *(uint8_t*)0xae16c8fe30793108 = t389;
    *(uint8_t*)0xae16c8fe30793108 = t389;

    // 0xae16c8fe3079310c: add byte ptr [rax], al
    *(uint8_t*)0xae16c8fe30793108 = t390;
    *(uint8_t*)0xae16c8fe30793108 = t390;

    // 0xae16c8fe3079310e: add byte ptr [rax], al
    *(uint8_t*)0xae16c8fe30793108 = t391;
    *(uint8_t*)0xae16c8fe30793108 = t391;

    // 0xae16c8fe30793110: add byte ptr [rax], al
    *(uint8_t*)0xae16c8fe30793108 = t392;
    *(uint8_t*)0xae16c8fe30793108 = t392;

    // 0xae16c8fe30793112: add byte ptr [rax], al
    *(uint8_t*)0xae16c8fe30793108 = t393;
    *(uint8_t*)0xae16c8fe30793108 = t393;

    // 0xae16c8fe30793114: add byte ptr [rax], al
    *(uint8_t*)0xae16c8fe30793108 = t394;
    *(uint8_t*)0xae16c8fe30793108 = t394;

    // 0xae16c8fe30793116: add byte ptr [rax], al
    *(uint8_t*)0xae16c8fe30793108 = t395;
    *(uint8_t*)0xae16c8fe30793108 = t395;

    // 0xae16c8fe30793118: add byte ptr [rax], al
    *(uint8_t*)0xae16c8fe30793108 = t396;
    *(uint8_t*)0xae16c8fe30793108 = t396;

    // 0xae16c8fe3079311a: add byte ptr [rax], al
    *(uint8_t*)0xae16c8fe30793108 = t397;
    *(uint8_t*)0xae16c8fe30793108 = t397;

    // 0xae16c8fe3079311c: add byte ptr [rax], al
    *(uint8_t*)0xae16c8fe30793108 = t398;
    *(uint8_t*)0xae16c8fe30793108 = t398;

    // 0xae16c8fe3079311e: add byte ptr [rax], al
    *(uint8_t*)0xae16c8fe30793108 = t399;
    *(uint8_t*)0xae16c8fe30793108 = t399;

    // 0xae16c8fe30793120: add byte ptr [rax], al
    *(uint8_t*)0xae16c8fe30793108 = t400;
    *(uint8_t*)0xae16c8fe30793108 = t400;

    // 0xae16c8fe30793122: add byte ptr [rax], al
    *(uint8_t*)0xae16c8fe30793108 = t401;
    *(uint8_t*)0xae16c8fe30793108 = t401;

    // 0xae16c8fe30793124: add byte ptr [rax], al
    *(uint8_t*)0xae16c8fe30793108 = t402;
    *(uint8_t*)0xae16c8fe30793108 = t402;

    // 0xae16c8fe30793126: add byte ptr [rax], al
    *(uint8_t*)0xae16c8fe30793108 = t403;
    *(uint8_t*)0xae16c8fe30793108 = t403;

    // 0xae16c8fe30793128: add byte ptr [rax], al
    *(uint8_t*)0xae16c8fe30793108 = t404;
    *(uint8_t*)0xae16c8fe30793108 = t404;

    // 0xae16c8fe3079312a: add byte ptr [rax], al
    *(uint8_t*)0xae16c8fe30793108 = t405;
    *(uint8_t*)0xae16c8fe30793108 = t405;

    // 0xae16c8fe3079312c: add byte ptr [rax], al
    *(uint8_t*)0xae16c8fe30793108 = t406;
    *(uint8_t*)0xae16c8fe30793108 = t406;

    // 0xae16c8fe3079312e: add byte ptr [rax], al
    *(uint8_t*)0xae16c8fe30793108 = t407;
    *(uint8_t*)0xae16c8fe30793108 = t407;

    // 0xae16c8fe30793130: add byte ptr [rax], al
    *(uint8_t*)0xae16c8fe30793108 = t408;
    *(uint8_t*)0xae16c8fe30793108 = t408;

    // 0xae16c8fe30793132: add byte ptr [rax], al
    *(uint8_t*)0xae16c8fe30793108 = t409;
    *(uint8_t*)0xae16c8fe30793108 = t409;

    // 0xae16c8fe30793134: add byte ptr [rax], al
    *(uint8_t*)0xae16c8fe30793108 = t410;
    *(uint8_t*)0xae16c8fe30793108 = t410;

    // 0xae16c8fe30793136: add byte ptr [rax], al
    *(uint8_t*)0xae16c8fe30793108 = t411;
    *(uint8_t*)0xae16c8fe30793108 = t411;

    // 0xae16c8fe30793138: add byte ptr [rax], al
    *(uint8_t*)0xae16c8fe30793108 = t412;
    *(uint8_t*)0xae16c8fe30793108 = t412;

    // 0xae16c8fe3079313a: add byte ptr [rax], al
    *(uint8_t*)0xae16c8fe30793108 = t413;
    *(uint8_t*)0xae16c8fe30793108 = t413;

    // 0xae16c8fe3079313c: add byte ptr [rax], al
    *(uint8_t*)0xae16c8fe30793108 = t414;
    *(uint8_t*)0xae16c8fe30793108 = t414;

    // 0xae16c8fe3079313e: add byte ptr [rax], al
    *(uint8_t*)0xae16c8fe30793108 = t415;
    *(uint8_t*)0xae16c8fe30793108 = t415;

    // 0xae16c8fe30793140: add byte ptr [rax], al
    *(uint8_t*)0xae16c8fe30793108 = t416;
    *(uint8_t*)0xae16c8fe30793108 = t416;

    // 0xae16c8fe30793142: add byte ptr [rax], al
    *(uint8_t*)0xae16c8fe30793108 = t417;
    *(uint8_t*)0xae16c8fe30793108 = t417;

    // 0xae16c8fe30793144: add byte ptr [rax], al
    *(uint8_t*)0xae16c8fe30793108 = t418;
    *(uint8_t*)0xae16c8fe30793108 = t418;

    // 0xae16c8fe30793146: add byte ptr [rax], al
    *(uint8_t*)0xae16c8fe30793108 = t419;
    *(uint8_t*)0xae16c8fe30793108 = t419;

    // 0xae16c8fe30793148: add byte ptr [rax], al
    *(uint8_t*)0xae16c8fe30793108 = t420;
    *(uint8_t*)0xae16c8fe30793108 = t420;

    // 0xae16c8fe3079314a: add byte ptr [rax], al
    *(uint8_t*)0xae16c8fe30793108 = t421;
    *(uint8_t*)0xae16c8fe30793108 = t421;

    // 0xae16c8fe3079314c: add byte ptr [rax], al
    *(uint8_t*)0xae16c8fe30793108 = t422;
    *(uint8_t*)0xae16c8fe30793108 = t422;

    // 0xae16c8fe3079314e: add byte ptr [rax], al
    *(uint8_t*)0xae16c8fe30793108 = t423;
    *(uint8_t*)0xae16c8fe30793108 = t423;

    // 0xae16c8fe30793150: add byte ptr [rax], al
    *(uint8_t*)0xae16c8fe30793108 = t424;
    *(uint8_t*)0xae16c8fe30793108 = t424;

    // 0xae16c8fe30793152: add byte ptr [rax], al
    *(uint8_t*)0xae16c8fe30793108 = t425;
    *(uint8_t*)0xae16c8fe30793108 = t425;

    // 0xae16c8fe30793154: add byte ptr [rax], al
    *(uint8_t*)0xae16c8fe30793108 = t426;
    *(uint8_t*)0xae16c8fe30793108 = t426;

    // 0xae16c8fe30793156: add byte ptr [rax], al
    *(uint8_t*)0xae16c8fe30793108 = t427;
    *(uint8_t*)0xae16c8fe30793108 = t427;

    // 0xae16c8fe30793158: add byte ptr [rax], al
    *(uint8_t*)0xae16c8fe30793108 = t428;
    *(uint8_t*)0xae16c8fe30793108 = t428;

    // 0xae16c8fe3079315a: add byte ptr [rax], al
    *(uint8_t*)0xae16c8fe30793108 = t429;
    *(uint8_t*)0xae16c8fe30793108 = t429;

    // 0xae16c8fe3079315c: add byte ptr [rax], al
    *(uint8_t*)0xae16c8fe30793108 = t430;
    *(uint8_t*)0xae16c8fe30793108 = t430;
```
