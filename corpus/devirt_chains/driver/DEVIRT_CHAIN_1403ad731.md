# Devirtualized pseudocode — chain driver_1403ad731

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ad731` |
| seed | `0x91b2562281e8dfa5` |
| insns_emulated | `3398` |
| expected_insns | `879` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd258fa` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 879 |
| raw mem_writes | 5892 |
| stmts after lifting | 2015 |
| constant-only writes before fold | 1193 |
| constant-only writes after fold  | 1193 |
| byte-stores coalesced | 101 |
| stmts killed by DCE | 656 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.61 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd258fc
```

## CSE common sub-expressions

```
    t1 = (v4109 ^ v4107)
    t2 = (v4113 * v4107)
    t3 = (v4124 >> 0x3c)
    t4 = (v4133 >> 0x20)
    t5 = (v4135 >> (zext<64>(extract<7:0>(v4126)) & 0x3f))
    t6 = (v4151 ^ v4149)
    t7 = (v4153 * v4149)
    t8 = (v4164 >> 0x3c)
    t9 = (v4173 >> 0x20)
   t10 = (v4175 >> (zext<64>(extract<7:0>(v4166)) & 0x3f))
   t11 = (v4142 ^ v4120)
   t12 = (v4189 * v4107)
   t13 = (v4182 ^ v4160)
   t14 = (v4200 * v4149)
   t15 = (v4207 ^ v4196)
   t16 = (v4218 + v4211)
   t17 = (v4230 ^ v4228)
   t18 = (v4232 * v4228)
   t19 = (v4243 >> 0x3c)
   t20 = (v4252 >> 0x20)
   t21 = (v4254 >> (zext<64>(extract<7:0>(v4245)) & 0x3f))
   t22 = (v4261 ^ v4239)
   t23 = (v4268 * v4228)
   t24 = (v4275 ^ v4196)
   t25 = (v4286 ^ v4279)
   t26 = (v4297 ^ v4295)
   t27 = (v4310 * v4295)
   t28 = (v4321 >> 0x3c)
   t29 = (v4330 >> 0x20)
   t30 = (v4332 >> (zext<64>(extract<7:0>(v4323)) & 0x3f))
   t31 = (v4339 ^ v4317)
   t32 = (v4346 * v4295)
   t33 = (v4353 ^ v4196)
   t34 = (v4364 ^ v4357)
   t35 = (v4366 | v4288)
   t36 = concat(0x0, ((v4385 == 1) ? 0x1 : 0x0))
   t37 = (v4391 ^ v4389)
   t38 = (v4393 * v4389)
   t39 = (v4404 >> 0x3c)
   t40 = (v4413 >> 0x20)
   t41 = (v4415 >> (zext<64>(extract<7:0>(v4406)) & 0x3f))
   t42 = (v4422 ^ v4400)
   t43 = (v4531 * v4389)
   t44 = (v4538 ^ v4196)
   t45 = concat(0x0, ((v4564 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v4612)
   t47 = (v4220 * v4620)
   t48 = (v4865 - v4852)
   t49 = (v4888 + v4852)
   t50 = (v5041 - v5048)
   t51 = (v5064 + v5056)
   t52 = (v5286 - v5078)
   t53 = (v5490 - v5078)
   t54 = (v5492 - v5309)
   t55 = (v5548 + v5500)
   t56 = (v5792 + v5078)
   t57 = (v5802 - v5794)
   t58 = (v5907 - v5078)
   t59 = (v5909 - v5309)
   t60 = (v5925 - v5825)
   t61 = (v5941 + v5933)
   t62 = (v5794 + v4429)
   t63 = (v5951 + v5825)
   t64 = (v5967 + v5959)
   t65 = (v6051 * v6055)
   t66 = (v6078 - v6061)
   t67 = (v6057 + v6088)
   t68 = (v6053 - v6103)
   t69 = -(v6061)
   t70 = (v6061 + v6111)
   t71 = (v6173 - v6111)
   t72 = (v6181 + v6143)
   t73 = (v6183 - v6143)
   t74 = (v6214 + v6191)
   t75 = (v6134 | v6055)
   t76 = (v6273 | v6071)
   t77 = (v6265 * v6289)
   t78 = (v6302 - v6296)
   t79 = (v6337 + v6329)
   t80 = (v6351 | v6353)
   t81 = (v6349 + v6353)
   t82 = (v6362 - v6355)
   t83 = (v6374 & v6376)
   t84 = (v6364 & v6376)
   t85 = (v6399 >> 0x21)
   t86 = zext<?>(v6410)
   t87 = zext<?>(v6426)
   t88 = (v6366 & v6376)
   t89 = zext<?>(v6450)
   t90 = (v6451 << 0x21)
   t91 = (v6459 | v6435)
   t92 = (v6496 - v6466)
   t93 = (v6498 * v6289)
   t94 = (v6486 & v6510)
   t95 = (v6353 >> 0x24)
   t96 = zext<?>(v6546)
   t97 = zext<?>(v6562)
   t98 = zext<?>(v6586)
   t99 = (v6587 << 0x24)
  t100 = (v6615 - v6466)
  t101 = (v6506 + v6466)
  t102 = (v6622 - v6506)
  t103 = (v6642 + v6630)
  t104 = (v6762 | v6280)
  t105 = (v6792 * v6302)
  t106 = (v6826 * v6289)
  t107 = -(v6834)
  t108 = (v6854 + v6834)
  t109 = (v6983 * v6985)
  t110 = (v6991 * v6985)
  t111 = (v6997 + v6993)
  t112 = (v6993 - v7007)
  t113 = (v7019 + v7011)
  t114 = (v7041 + v7033)
  t115 = (v7033 - v7051)
  t116 = (v7063 + v7055)
  t117 = (v7085 + v7077)
  t118 = (v7077 - v7095)
  t119 = (v7107 + v7099)
  t120 = (v6987 + v2894)
  t121 = (v7121 + v7007)
  t122 = (v7137 + v7051)
  t123 = (v7153 + v7095)
  t124 = (v7177 + v7169)
  t125 = (v7179 + v5994)
  t126 = (v7361 * v7359)
  t127 = (v7367 >> 0x20)
  t128 = (v7376 >> 0x3c)
  t129 = (v7369 >> (zext<64>(extract<7:0>(v7378)) & 0x3f))
  t130 = (v7385 ^ v7363)
  t131 = (v7394 * v7359)
  t132 = (v7401 ^ v7355)
  t133 = (v7357 << 0x30)
  t134 = (v7412 | v7251)
  t135 = (v7426 * v7405)
  t136 = -(v7428)
  t137 = (v7444 * v7405)
  t138 = (v7450 ^ v7355)
  t139 = (v7452 ^ v7446)
  t140 = (v7466 * v7405)
  t141 = (v7472 - v7468)
  t142 = extract<63:56>(v2048)
  t143 = extract<55:48>(v2048)
  t144 = extract<47:40>(v2048)
  t145 = extract<39:32>(v2048)
  t146 = extract<31:24>(v2048)
  t147 = extract<23:16>(v2048)
  t148 = extract<15:8>(v2048)
  t149 = extract<63:56>(v2050)
  t150 = extract<55:48>(v2050)
  t151 = extract<47:40>(v2050)
  t152 = extract<39:32>(v2050)
  t153 = extract<31:24>(v2050)
  t154 = extract<23:16>(v2050)
  t155 = extract<15:8>(v2050)
  t156 = extract<63:56>(v2054)
  t157 = extract<55:48>(v2054)
  t158 = extract<47:40>(v2054)
  t159 = extract<39:32>(v2054)
  t160 = extract<31:24>(v2054)
  t161 = extract<23:16>(v2054)
  t162 = extract<15:8>(v2054)
  t163 = extract<63:56>(v2058)
  t164 = extract<55:48>(v2058)
  t165 = extract<47:40>(v2058)
  t166 = extract<39:32>(v2058)
  t167 = extract<31:24>(v2058)
  t168 = extract<23:16>(v2058)
  t169 = extract<15:8>(v2058)
  t170 = extract<63:56>(v2056)
  t171 = extract<55:48>(v2056)
  t172 = extract<47:40>(v2056)
  t173 = extract<39:32>(v2056)
  t174 = extract<31:24>(v2056)
  t175 = extract<23:16>(v2056)
  t176 = extract<15:8>(v2056)
  t177 = extract<63:56>(v2051)
  t178 = extract<55:48>(v2051)
  t179 = extract<47:40>(v2051)
  t180 = extract<39:32>(v2051)
  t181 = extract<31:24>(v2051)
  t182 = extract<23:16>(v2051)
  t183 = extract<15:8>(v2051)
  t184 = extract<63:56>(v2053)
  t185 = extract<55:48>(v2053)
  t186 = extract<47:40>(v2053)
  t187 = extract<39:32>(v2053)
  t188 = extract<31:24>(v2053)
  t189 = extract<23:16>(v2053)
  t190 = extract<15:8>(v2053)
  t191 = extract<63:56>(v2055)
  t192 = extract<55:48>(v2055)
  t193 = extract<47:40>(v2055)
  t194 = extract<39:32>(v2055)
  t195 = extract<31:24>(v2055)
  t196 = extract<23:16>(v2055)
  t197 = extract<15:8>(v2055)
  t198 = extract<63:56>(v2057)
  t199 = extract<55:48>(v2057)
  t200 = extract<47:40>(v2057)
  t201 = extract<39:32>(v2057)
  t202 = extract<31:24>(v2057)
  t203 = extract<23:16>(v2057)
  t204 = extract<15:8>(v2057)
  t205 = extract<63:56>(v2403)
  t206 = extract<55:48>(v2403)
  t207 = extract<47:40>(v2403)
  t208 = extract<39:32>(v2403)
  t209 = extract<31:24>(v2403)
  t210 = extract<23:16>(v2403)
  t211 = extract<15:8>(v2403)
  t212 = extract<63:56>(v2059)
  t213 = extract<55:48>(v2059)
  t214 = extract<47:40>(v2059)
  t215 = extract<39:32>(v2059)
  t216 = extract<31:24>(v2059)
  t217 = extract<23:16>(v2059)
  t218 = extract<15:8>(v2059)
  t219 = extract<63:56>(v2049)
  t220 = extract<55:48>(v2049)
  t221 = extract<47:40>(v2049)
  t222 = extract<39:32>(v2049)
  t223 = extract<31:24>(v2049)
  t224 = extract<23:16>(v2049)
  t225 = extract<15:8>(v2049)
  t226 = extract<63:56>(v4111)
  t227 = extract<55:48>(v4111)
  t228 = extract<47:40>(v4111)
  t229 = extract<39:32>(v4111)
  t230 = extract<31:24>(v4111)
  t231 = extract<23:16>(v4111)
  t232 = extract<15:8>(v4111)
  t233 = extract<63:56>(v4442)
  t234 = extract<55:48>(v4442)
  t235 = extract<47:40>(v4442)
  t236 = extract<39:32>(v4442)
  t237 = extract<31:24>(v4442)
  t238 = extract<23:16>(v4442)
  t239 = extract<15:8>(v4442)
  t240 = extract<63:56>(v4455)
  t241 = extract<55:48>(v4455)
  t242 = extract<47:40>(v4455)
  t243 = extract<39:32>(v4455)
  t244 = extract<31:24>(v4455)
  t245 = extract<23:16>(v4455)
  t246 = extract<15:8>(v4455)
  t247 = extract<63:56>(v4468)
  t248 = extract<55:48>(v4468)
  t249 = extract<47:40>(v4468)
  t250 = extract<39:32>(v4468)
  t251 = extract<31:24>(v4468)
  t252 = extract<23:16>(v4468)
  t253 = extract<15:8>(v4468)
  t254 = extract<63:56>(v4481)
  t255 = extract<55:48>(v4481)
  t256 = extract<47:40>(v4481)
  t257 = extract<39:32>(v4481)
  t258 = extract<31:24>(v4481)
  t259 = extract<23:16>(v4481)
  t260 = extract<15:8>(v4481)
  t261 = extract<63:56>(v4494)
  t262 = extract<55:48>(v4494)
  t263 = extract<47:40>(v4494)
  t264 = extract<39:32>(v4494)
  t265 = extract<31:24>(v4494)
  t266 = extract<23:16>(v4494)
  t267 = extract<15:8>(v4494)
  t268 = extract<63:56>(v4507)
  t269 = extract<55:48>(v4507)
  t270 = extract<47:40>(v4507)
  t271 = extract<39:32>(v4507)
  t272 = extract<31:24>(v4507)
  t273 = extract<23:16>(v4507)
  t274 = extract<15:8>(v4507)
  t275 = (v4542 - v4549)
  t276 = (extract<31:0>(v4568) & extract<31:0>(v4387))
  t277 = extract<63:56>(v4613)
  t278 = extract<55:48>(v4613)
  t279 = extract<47:40>(v4613)
  t280 = extract<39:32>(v4613)
  t281 = extract<31:24>(v4612)
  t282 = extract<23:16>(v4612)
  t283 = extract<15:8>(v4612)
  t284 = extract<63:56>(v5994)
  t285 = extract<55:48>(v5994)
  t286 = extract<47:40>(v5994)
  t287 = extract<39:32>(v5994)
  t288 = extract<31:24>(v5994)
  t289 = extract<23:16>(v5994)
  t290 = extract<15:8>(v5994)
  t291 = extract<63:56>(v6229)
  t292 = extract<55:48>(v6229)
  t293 = extract<47:40>(v6229)
  t294 = extract<39:32>(v6229)
  t295 = extract<31:24>(v6229)
  t296 = extract<23:16>(v6229)
  t297 = extract<15:8>(v6229)
  t298 = extract<63:56>(v6302)
  t299 = extract<55:48>(v6302)
  t300 = extract<47:40>(v6302)
  t301 = extract<39:32>(v6302)
  t302 = extract<31:24>(v6302)
  t303 = extract<23:16>(v6302)
  t304 = extract<15:8>(v6302)
  t305 = extract<31:0>(v6401)
  t306 = (v6385 - v6378)
  t307 = (extract<31:0>(v6401) + zext<?>(v6420))
  t308 = (v6385 - v6435)
  t309 = (v6426 - (v6410 + zext<?>(v6444)))
  t310 = extract<31:0>(v6537)
  t311 = (extract<31:0>(v6537) + zext<?>(v6556))
  t312 = (v6562 - (v6546 + zext<?>(v6580)))
  t313 = extract<63:56>(v6341)
  t314 = extract<55:48>(v6341)
  t315 = extract<47:40>(v6341)
  t316 = extract<39:32>(v6341)
  t317 = extract<31:24>(v6341)
  t318 = extract<23:16>(v6341)
  t319 = extract<15:8>(v6341)
  t320 = extract<63:56>(v6646)
  t321 = extract<55:48>(v6646)
  t322 = extract<47:40>(v6646)
  t323 = extract<39:32>(v6646)
  t324 = extract<31:24>(v6646)
  t325 = extract<23:16>(v6646)
  t326 = extract<15:8>(v6646)
  t327 = extract<63:56>(v6805)
  t328 = extract<55:48>(v6805)
  t329 = extract<47:40>(v6805)
  t330 = extract<39:32>(v6805)
  t331 = extract<31:24>(v6805)
  t332 = extract<23:16>(v6805)
  t333 = extract<15:8>(v6805)
  t334 = extract<63:56>(v6866)
  t335 = extract<55:48>(v6866)
  t336 = extract<47:40>(v6866)
  t337 = extract<39:32>(v6866)
  t338 = extract<31:24>(v6866)
  t339 = extract<23:16>(v6866)
  t340 = extract<15:8>(v6866)
  t341 = extract<63:56>(v7233)
  t342 = extract<55:48>(v7233)
  t343 = extract<47:40>(v7233)
  t344 = extract<39:32>(v7233)
  t345 = extract<31:24>(v7233)
  t346 = extract<23:16>(v7233)
  t347 = extract<15:8>(v7233)
  t348 = extract<63:56>(v7241)
  t349 = extract<55:48>(v7241)
  t350 = extract<47:40>(v7241)
  t351 = extract<39:32>(v7241)
  t352 = extract<31:24>(v7241)
  t353 = extract<23:16>(v7241)
  t354 = extract<15:8>(v7241)
  t355 = extract<63:56>(v7273)
  t356 = extract<55:48>(v7273)
  t357 = extract<47:40>(v7273)
  t358 = extract<39:32>(v7273)
  t359 = extract<31:24>(v7273)
  t360 = extract<23:16>(v7273)
  t361 = extract<15:8>(v7273)
  t362 = extract<63:56>(v7271)
  t363 = extract<55:48>(v7271)
  t364 = extract<47:40>(v7271)
  t365 = extract<39:32>(v7271)
  t366 = extract<31:24>(v7271)
  t367 = extract<23:16>(v7271)
  t368 = extract<15:8>(v7271)
  t369 = extract<7:0>(v7419)
  t370 = (0x2 * extract<7:0>(v7419))
  t371 = (0x3 * extract<7:0>(v7419))
  t372 = (0x4 * extract<7:0>(v7419))
  t373 = (0x5 * extract<7:0>(v7419))
  t374 = (0x6 * extract<7:0>(v7419))
  t375 = (0x7 * extract<7:0>(v7419))
  t376 = (0x8 * extract<7:0>(v7419))
  t377 = (0x9 * extract<7:0>(v7419))
  t378 = (0xa * extract<7:0>(v7419))
  t379 = (0xb * extract<7:0>(v7419))
  t380 = (0xc * extract<7:0>(v7419))
  t381 = (0xd * extract<7:0>(v7419))
  t382 = (0xe * extract<7:0>(v7419))
  t383 = (0xf * extract<7:0>(v7419))
  t384 = (0x10 * extract<7:0>(v7419))
  t385 = (0x11 * extract<7:0>(v7419))
  t386 = (0x12 * extract<7:0>(v7419))
  t387 = (0x13 * extract<7:0>(v7419))
  t388 = (0x14 * extract<7:0>(v7419))
  t389 = (0x15 * extract<7:0>(v7419))
  t390 = (0x16 * extract<7:0>(v7419))
  t391 = (0x17 * extract<7:0>(v7419))
  t392 = (0x18 * extract<7:0>(v7419))
  t393 = (0x19 * extract<7:0>(v7419))
  t394 = (0x1a * extract<7:0>(v7419))
  t395 = (0x1b * extract<7:0>(v7419))
  t396 = (0x1c * extract<7:0>(v7419))
  t397 = (0x1d * extract<7:0>(v7419))
  t398 = (0x1e * extract<7:0>(v7419))
  t399 = (0x1f * extract<7:0>(v7419))
  t400 = (0x20 * extract<7:0>(v7419))
  t401 = (0x21 * extract<7:0>(v7419))
  t402 = (0x22 * extract<7:0>(v7419))
  t403 = (0x23 * extract<7:0>(v7419))
  t404 = (0x24 * extract<7:0>(v7419))
  t405 = (0x25 * extract<7:0>(v7419))
  t406 = (0x26 * extract<7:0>(v7419))
  t407 = (0x27 * extract<7:0>(v7419))
  t408 = (0x28 * extract<7:0>(v7419))
  t409 = (0x29 * extract<7:0>(v7419))
  t410 = (0x2a * extract<7:0>(v7419))
  t411 = (0x2b * extract<7:0>(v7419))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141670d04: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14163d1c9: mov rbp, rsp
    rbp = v2770;

    // 0x14163d1e6: mov rax, rsi
    rax = v2792;

    // 0x14163d1fd: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x14163d222: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x14163d231: mov rdx, rax
    rdx = v2896;

    // 0x14163d237: imul rdx, rcx
    rdx = v2900;

    // 0x14163d23f: mov r9, rcx
    r9 = v2892;

    // 0x14163d24f: mov rdx, rax
    rdx = v2896;

    // 0x14163d255: mov rcx, rdx
    rcx = v2936;

    // 0x14163d268: imul rsi, r9
    rsi = v2956;

    // 0x14163d2a5: imul rcx, r9
    rcx = v3014;

    // 0x14163d2a9: mov r11, r9
    r11 = v2923;

    // 0x14163d2bf: mov r9, rsi
    r9 = v3069;

    // 0x14163d2ec: imul rsi, r9
    rsi = v3100;

    // 0x14163d304: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x14163d30f: mov rdx, rax
    rdx = v3169;

    // 0x14163d339: imul rsi, r11
    rsi = v3189;

    // 0x14163d35a: imul rdx, r9
    rdx = v3255;

    // 0x14163d38f: imul r15, r11
    r15 = v3341;

    // 0x14163d3bd: imul rdx, rdi
    rdx = v3401;

    // 0x14163d3ce: mov r10, r8
    r10 = v2848;

    // 0x14163d3f1: imul rsi, r9
    rsi = v3453;

    // 0x14163d3f5: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x14163d3fd: mov rdi, r8
    rdi = v3481;

    // 0x14163d40e: mov rax, rdi
    rax = v3485;

    // 0x14163d414: mov rcx, rax
    rcx = v3496;

    // 0x14163d449: mov rdi, rdx
    rdi = v3563;

    // 0x14163d45b: add rax, rcx
    rax = v3501;

    // 0x14163d48b: mov r13, rax
    r13 = v3586;

    // 0x14163d492: mov rsi, rax
    rsi = v3586;

    // 0x14163d4dd: mov rdx, rax
    rdx = v3586;

    // 0x14163d551: mov rax, qword ptr [rbp - 0x80]
    rax = v2894;

    // 0x14163d558: mov rcx, rdx
    rcx = v3982;

    // 0x14163d575: mov r13, qword ptr [rbp - 0x88]
    r13 = v2848;

    // 0x14163d582: mov rbx, qword ptr [rbp - 8]
    rbx = v3050;

    // 0x14163d586: imul rdx, rbx
    rdx = v4022;

    // 0x14163d5aa: imul rsi, qword ptr [rbp - 0x48]
    rsi = v4065;

    // 0x14163d5b2: mov r14, qword ptr [rbp - 0x60]
    r14 = v2673;

    // 0x14163d5b6: mov rcx, qword ptr [r14 + 0x88]
    rcx = v2058;

    // 0x14163d5c7: mov rsi, rcx
    rsi = v4105;

    // 0x14163d5ca: mov r11, rcx
    r11 = v4105;

    // 0x14163d5cd: xor rsi, rax
    rsi = t1;

    // 0x14163d5d0: imul rsi, rax
    rsi = t2;

    // 0x14163d5d4: mov rcx, rsi
    rcx = v4120;

    // 0x14163d5d7: shr rcx, 0x3c
    rcx = t3;

    // 0x14163d5db: mov rdx, rsi
    rdx = v4120;

    // 0x14163d5de: shr rdx, 0x20
    rdx = t4;

    // 0x14163d5e2: shr rdx, cl
    rdx = t5;

    // 0x14163d5ef: mov r9, r11
    r9 = v4111;

    // 0x14163d5f2: xor r9, r8
    r9 = t6;

    // 0x14163d5f5: imul r9, r8
    r9 = t7;

    // 0x14163d5f9: mov rcx, r9
    rcx = v4160;

    // 0x14163d5fc: shr rcx, 0x3c
    rcx = t8;

    // 0x14163d600: mov r10, r9
    r10 = v4160;

    // 0x14163d603: shr r10, 0x20
    r10 = t9;

    // 0x14163d607: shr r10, cl
    r10 = t10;

    // 0x14163d60a: xor rdx, rsi
    rdx = t11;

    // 0x14163d60d: imul rdx, rax
    rdx = t12;

    // 0x14163d611: xor r10, r9
    r10 = t13;

    // 0x14163d614: imul r10, r8
    r10 = t14;

    // 0x14163d618: xor r10, rdx
    r10 = t15;

    // 0x14163d625: add rax, r10
    rax = t16;

    // 0x14163d632: mov r8, r11
    r8 = v4111;

    // 0x14163d635: xor r8, rsi
    r8 = t17;

    // 0x14163d638: imul r8, rsi
    r8 = t18;

    // 0x14163d63c: mov rcx, r8
    rcx = v4239;

    // 0x14163d63f: shr rcx, 0x3c
    rcx = t19;

    // 0x14163d643: mov r9, r8
    r9 = v4239;

    // 0x14163d646: shr r9, 0x20
    r9 = t20;

    // 0x14163d64a: shr r9, cl
    r9 = t21;

    // 0x14163d64d: xor r9, r8
    r9 = t22;

    // 0x14163d650: imul r9, rsi
    r9 = t23;

    // 0x14163d654: xor r9, rdx
    r9 = t24;

    // 0x14163d661: xor r8, r9
    r8 = t25;

    // 0x14163d66e: mov r9, r11
    r9 = v4111;

    // 0x14163d675: xor r9, rsi
    r9 = t26;

    // 0x14163d678: imul r9, rsi
    r9 = t27;

    // 0x14163d67c: mov rcx, r9
    rcx = v4317;

    // 0x14163d67f: shr rcx, 0x3c
    rcx = t28;

    // 0x14163d683: mov r10, r9
    r10 = v4317;

    // 0x14163d686: shr r10, 0x20
    r10 = t29;

    // 0x14163d68a: shr r10, cl
    r10 = t30;

    // 0x14163d68d: xor r10, r9
    r10 = t31;

    // 0x14163d690: imul r10, rsi
    r10 = t32;

    // 0x14163d694: xor r10, rdx
    r10 = t33;

    // 0x14163d6a1: xor rcx, r10
    rcx = t34;

    // 0x14163d6a6: or rcx, r8
    rcx = t35;

    // 0x14163d6a9: sete sil
    rsi = t36;

    // 0x14163d6b7: mov r9, r11
    r9 = v4111;

    // 0x14163d6ba: xor r9, r8
    r9 = t37;

    // 0x14163d6bd: imul r9, r8
    r9 = t38;

    // 0x14163d6c1: mov rcx, r9
    rcx = v4400;

    // 0x14163d6c4: shr rcx, 0x3c
    rcx = t39;

    // 0x14163d6c8: mov r10, r9
    r10 = v4400;

    // 0x14163d6cb: shr r10, 0x20
    r10 = t40;

    // 0x14163d6cf: shr r10, cl
    r10 = t41;

    // 0x14163d6d2: mov r11, qword ptr [r14]
    r11 = v2710;

    // 0x14163d6d9: mov r11, qword ptr [r14 + 8]
    r11 = v2048;

    // 0x14163d6e4: mov r11, qword ptr [r14 + 0x30]
    r11 = v2050;

    // 0x14163d6ef: mov r11, qword ptr [r14 + 0x50]
    r11 = v2054;

    // 0x14163d6fa: mov r11, qword ptr [r14 + 0xe8]
    r11 = v2051;

    // 0x14163d708: mov r11, qword ptr [r14 + 0x150]
    r11 = v2403;

    // 0x14163d713: mov r11, qword ptr [r14 + 0x170]
    r11 = v2049;

    // 0x14163d721: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2857;

    // 0x14163d725: mov r11, qword ptr [rbp - 0x20]
    r11 = v2908;

    // 0x14163d732: xor r10, r9
    r10 = t42;

    // 0x14163d735: imul r10, r8
    r10 = t43;

    // 0x14163d739: xor r10, rdx
    r10 = t44;

    // 0x14163d74b: sete dl
    rdx = t45;

    // 0x14163d74e: mov r9, rdx
    r9 = v4566;

    // 0x14163d75b: mov r12, qword ptr [rbp - 0x50]
    r12 = v2792;

    // 0x14163d75f: mov r8, r12
    r8 = v4572;

    // 0x14163d769: mov rcx, r8
    rcx = v4583;

    // 0x14163d770: mov r11, r8
    r11 = v4583;

    // 0x14163d77a: and r9d, esi
    r9 = t46;

    // 0x14163d77d: mov r14, r9
    r14 = v4613;

    // 0x14163d795: mov rsi, r12
    rsi = v4572;

    // 0x14163d79f: mov rcx, rsi
    rcx = v4655;

    // 0x14163d7a6: mov r8, rsi
    r8 = v4655;

    // 0x14163d7d1: mov r9, r12
    r9 = v4572;

    // 0x14163d7db: mov rcx, r9
    rcx = v4722;

    // 0x14163d7e2: mov rsi, r9
    rsi = v4722;

    // 0x14163d800: mov r9, r12
    r9 = v4572;

    // 0x14163d80a: mov rcx, r9
    rcx = v4780;

    // 0x14163d811: mov r10, r9
    r10 = v4780;

    // 0x14163d842: imul rax, r14
    rax = t47;

    // 0x14163d846: mov r10, rbx
    r10 = v4049;

    // 0x14163d856: sub r14, rax
    r14 = t48;

    // 0x14163d860: imul r14, rsi
    r14 = v4867;

    // 0x14163d874: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2976;

    // 0x14163d88a: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3139;

    // 0x14163d8a0: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3294;

    // 0x14163d8ba: mov rsi, r12
    rsi = v4572;

    // 0x14163d8c4: mov rcx, rsi
    rcx = v4970;

    // 0x14163d8cb: mov r8, rsi
    r8 = v4970;

    // 0x14163d8f4: add r14, rax
    r14 = t49;

    // 0x14163d8f7: sub r8, r14
    r8 = t50;

    // 0x14163d904: add rsi, r8
    rsi = t51;

    // 0x14163d90b: add rsi, r14
    rsi = v5048;

    // 0x14163d918: mov r11, qword ptr [rbp - 0x70]
    r11 = v3481;

    // 0x14163d91c: mov rax, r11
    rax = v5088;

    // 0x14163d91f: xor rax, rdi
    rax = v5086;

    // 0x14163d926: mov rcx, rax
    rcx = v5099;

    // 0x14163d92d: mov rdx, rax
    rdx = v5099;

    // 0x14163d944: mov r10, r11
    r10 = v5088;

    // 0x14163d947: xor r10, r8
    r10 = v5135;

    // 0x14163d94e: mov rcx, r10
    rcx = v5146;

    // 0x14163d955: mov rax, r10
    rax = v5146;

    // 0x14163d977: mov r8, r11
    r8 = v5088;

    // 0x14163d97a: xor r8, rdi
    r8 = v5197;

    // 0x14163d981: mov rcx, r8
    rcx = v5208;

    // 0x14163d988: mov r10, r8
    r10 = v5208;

    // 0x14163d9b6: mov r14, r13
    r14 = v4032;

    // 0x14163d9bc: mov r8, qword ptr [rbp - 0x10]
    r8 = v3370;

    // 0x14163d9cd: sub rdi, rsi
    rdi = t52;

    // 0x14163d9d8: imul rdi, r9
    rdi = v5288;

    // 0x14163d9ef: mov r9, r11
    r9 = v5088;

    // 0x14163d9f2: mov r10, r11
    r10 = v5088;

    // 0x14163d9f5: xor r10, r8
    r10 = v5329;

    // 0x14163d9fc: mov rcx, r10
    rcx = v5342;

    // 0x14163da03: mov r11, r10
    r11 = v5342;

    // 0x14163da2b: mov r15, r8
    r15 = v5406;

    // 0x14163da38: mov r10, r9
    r10 = v5331;

    // 0x14163da3b: xor r10, r8
    r10 = v5410;

    // 0x14163da42: mov rcx, r10
    rcx = v5421;

    // 0x14163da49: mov r11, r10
    r11 = v5421;

    // 0x14163da50: shr r11, cl
    r11 = v5436;

    // 0x14163da59: mov r9, r15
    r9 = v5452;

    // 0x14163da6d: mov rax, r11
    rax = v5472;

    // 0x14163da70: sub rax, rsi
    rax = t53;

    // 0x14163da73: sub rax, rdi
    rax = t54;

    // 0x14163da80: mov r10, r12
    r10 = v4572;

    // 0x14163da8a: mov rcx, r10
    rcx = v5519;

    // 0x14163da91: mov r13, r10
    r13 = v5519;

    // 0x14163daa5: add rdx, rax
    rdx = t55;

    // 0x14163dab9: mov r8, r12
    r8 = v4572;

    // 0x14163dac3: mov rcx, r8
    rcx = v5580;

    // 0x14163daca: mov r10, r8
    r10 = v5580;

    // 0x14163daf5: mov rbx, r12
    rbx = v4572;

    // 0x14163daff: mov rcx, rbx
    rcx = v5647;

    // 0x14163db06: mov r8, rbx
    r8 = v5647;

    // 0x14163db24: mov rbx, r12
    rbx = v4572;

    // 0x14163db2e: mov rcx, rbx
    rcx = v5705;

    // 0x14163db35: mov r15, rbx
    r15 = v5705;

    // 0x14163db6a: mov r11, qword ptr [rbp - 0x48]
    r11 = v3071;

    // 0x14163db74: lea rax, [rdi + rdx]
    rax = v5309;

    // 0x14163db78: add rax, rsi
    rax = t56;

    // 0x14163db85: sub r8, rax
    r8 = t57;

    // 0x14163db8f: imul r8, rbx
    r8 = v5804;

    // 0x14163dba1: mov r10, rcx
    r10 = v5840;

    // 0x14163dbae: mov r11, r12
    r11 = v4572;

    // 0x14163dbb8: mov rcx, r11
    rcx = v5860;

    // 0x14163dbbf: mov rbx, r11
    rbx = v5860;

    // 0x14163dbd3: mov rcx, rbx
    rcx = v5900;

    // 0x14163dbd6: sub rcx, rsi
    rcx = t58;

    // 0x14163dbd9: sub rcx, rdi
    rcx = t59;

    // 0x14163dbdc: sub rcx, rdx
    rcx = v5917;

    // 0x14163dbdf: sub rcx, r8
    rcx = t60;

    // 0x14163dbec: add rsi, rcx
    rsi = t61;

    // 0x14163dbef: add rax, qword ptr [rbp - 0x78]
    rax = t62;

    // 0x14163dbf3: add rax, r8
    rax = t63;

    // 0x14163dc00: add r12, rax
    r12 = t64;

    // 0x14163dc03: mov r13, r10
    r13 = v5847;

    // 0x14163dc11: add r12, rsi
    r12 = v5969;

    // 0x14163dc18: mov rdx, r14
    rdx = v5273;

    // 0x14163dc23: mov rax, qword ptr [rbp - 0x18]
    rax = v4910;

    // 0x14163dc2a: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v4442;

    // 0x14163dc31: sub rsi, rax
    rsi = v6041;

    // 0x14163dc34: mov rcx, rsi
    rcx = v6043;

    // 0x14163dc37: mov r8, rsi
    r8 = v6043;

    // 0x14163dc3a: mov r11, qword ptr [rbp - 0x20]
    r11 = v4613;

    // 0x14163dc3e: imul rcx, r11
    rcx = t65;

    // 0x14163dc42: add rax, rcx
    rax = v6057;

    // 0x14163dc45: mov r10, qword ptr [rbp - 0x28]
    r10 = v5012;

    // 0x14163dc49: or r10, qword ptr [rbp - 0x40]
    r10 = v4875;

    // 0x14163dc4d: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4111;

    // 0x14163dc51: sub rsi, rax
    rsi = t66;

    // 0x14163dc54: imul rsi, r10
    rsi = v6080;

    // 0x14163dc5c: add rcx, rsi
    rcx = t67;

    // 0x14163dc5f: mov rdi, rsi
    rdi = v6088;

    // 0x14163dc62: sub r8, rcx
    r8 = t68;

    // 0x14163dc6c: mov rcx, r9
    rcx = v5459;

    // 0x14163dc6f: mov r14, qword ptr [rbp - 8]
    r14 = v5296;

    // 0x14163dc73: or rcx, r14
    rcx = v6134;

    // 0x14163dc76: imul r8, rcx
    r8 = v6113;

    // 0x14163dc7a: mov rcx, rdx
    rcx = v6013;

    // 0x14163dc83: mov rsi, qword ptr [rbp - 0x30]
    rsi = v4927;

    // 0x14163dc8a: sub rsi, rax
    rsi = t69;

    // 0x14163dc8d: lea rcx, [rax + rdi]
    rcx = t70;

    // 0x14163dc91: sub rsi, rdi
    rsi = t71;

    // 0x14163dc94: add rcx, r8
    rcx = t72;

    // 0x14163dc97: sub rsi, r8
    rsi = t73;

    // 0x14163dc9a: or r13, qword ptr [rbp - 0x10]
    r13 = v5812;

    // 0x14163dc9e: imul rsi, r13
    rsi = v6199;

    // 0x14163dca6: add rsi, rcx
    rsi = t74;

    // 0x14163dca9: mov rax, qword ptr [rbp - 0x60]
    rax = v2673;

    // 0x14163dcb4: mov rax, qword ptr [rbp - 0x38]
    rax = v4944;

    // 0x14163dcb8: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4455;

    // 0x14163dcbf: sub rdx, rax
    rdx = v6263;

    // 0x14163dcc2: or r14, r11
    r14 = t75;

    // 0x14163dcc5: or r14, r10
    r14 = t76;

    // 0x14163dcc8: mov r11, r14
    r11 = v6280;

    // 0x14163dccb: or r11, r9
    r11 = v6287;

    // 0x14163dcce: imul rdx, r11
    rdx = t77;

    // 0x14163dcd2: mov r15, qword ptr [rbp - 0x68]
    r15 = v4494;

    // 0x14163dcd6: sub r15, rax
    r15 = v6300;

    // 0x14163dcdd: sub r15, rdx
    r15 = t78;

    // 0x14163dce0: add rdx, rax
    rdx = v6296;

    // 0x14163dce3: imul r15, r13
    r15 = v6321;

    // 0x14163dce7: add r15, rdx
    r15 = t79;

    // 0x14163dcea: mov r8, qword ptr [rbp - 0x18]
    r8 = v4910;

    // 0x14163dcee: mov rsi, r8
    rsi = v6349;

    // 0x14163dcf1: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v4468;

    // 0x14163dcf8: or rsi, rdi
    rsi = t80;

    // 0x14163dcfb: lea r12, [r8 + rdi]
    r12 = t81;

    // 0x14163dcff: mov r13, r12
    r13 = v6362;

    // 0x14163dd02: sub r12, rsi
    r12 = t82;

    // 0x14163dd05: mov rsi, rdi
    rsi = v6353;

    // 0x14163dd12: and rsi, rdx
    rsi = t83;

    // 0x14163dd15: and r13, rdx
    r13 = t84;

    // 0x14163dd1c: mov rax, rdi
    rax = v6353;

    // 0x14163dd1f: shr rax, 0x21
    rax = t85;

    // 0x14163dd26: or ecx, eax
    rcx = t86;

    // 0x14163dd2b: adc r8d, eax
    r8 = t87;

    // 0x14163dd2e: and r12, rdx
    r12 = t88;

    // 0x14163dd34: sbb r8d, ecx
    r8 = t89;

    // 0x14163dd37: shl r8, 0x21
    r8 = t90;

    // 0x14163dd3b: or r8, r12
    r8 = t91;

    // 0x14163dd3e: mov r10, qword ptr [rbp - 0x30]
    r10 = v4927;

    // 0x14163dd42: mov rax, r10
    rax = v6473;

    // 0x14163dd45: or rax, rdi
    rax = v6353;

    // 0x14163dd48: lea rsi, [r10 + rdi]
    rsi = v6353;

    // 0x14163dd4c: mov rcx, rsi
    rcx = v6484;

    // 0x14163dd52: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v4481;

    // 0x14163dd59: sub rdx, r8
    rdx = t92;

    // 0x14163dd5c: imul rdx, r11
    rdx = t93;

    // 0x14163dd6a: mov r13, r10
    r13 = v6473;

    // 0x14163dd70: and rcx, r9
    rcx = t94;

    // 0x14163dd73: mov r12, r10
    r12 = v6473;

    // 0x14163dd7a: shr rdi, 0x24
    rdi = t95;

    // 0x14163dd81: or eax, edi
    rax = t96;

    // 0x14163dd86: adc r12d, edi
    r12 = t97;

    // 0x14163dd8f: sbb r12d, eax
    r12 = t98;

    // 0x14163dd92: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2673;

    // 0x14163dd9a: shl r12, 0x24
    r12 = t99;

    // 0x14163dd9e: or r12, rsi
    r12 = v6608;

    // 0x14163dda1: sub r12, r8
    r12 = t100;

    // 0x14163dda4: lea rax, [rdx + r8]
    rax = t101;

    // 0x14163dda8: sub r12, rdx
    r12 = t102;

    // 0x14163ddab: mov r8, qword ptr [rbp - 0x58]
    r8 = v6207;

    // 0x14163ddaf: imul r12, r8
    r12 = v6632;

    // 0x14163ddb3: add r12, rax
    r12 = t103;

    // 0x14163ddbd: mov r12, rcx
    r12 = v6595;

    // 0x14163ddca: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3481;

    // 0x14163ddce: mov rax, rdx
    rax = v6669;

    // 0x14163ddd5: add rax, qword ptr [rbp - 0xd0]
    rax = v3982;

    // 0x14163dddc: imul rax, qword ptr [rbp - 0x50]
    rax = v6677;

    // 0x14163de04: add rdi, rax
    rdi = v6685;

    // 0x14163de0d: mov r15, qword ptr [rbp - 8]
    r15 = v5296;

    // 0x14163de11: imul rcx, r15
    rcx = v6720;

    // 0x14163de1b: mov rax, r8
    rax = v6640;

    // 0x14163de1e: mov r9, qword ptr [rbp - 0x90]
    r9 = v5459;

    // 0x14163de25: or rax, r9
    rax = v6758;

    // 0x14163de2c: add rsi, rdi
    rsi = v6742;

    // 0x14163de37: or rax, r14
    rax = t104;

    // 0x14163de3a: imul rax, qword ptr [rbp - 0x68]
    rax = t105;

    // 0x14163de3f: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4944;

    // 0x14163de43: add rax, rdx
    rax = v6799;

    // 0x14163de4e: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4507;

    // 0x14163de55: sub rcx, r10
    rcx = v6824;

    // 0x14163de58: imul rcx, r11
    rcx = t106;

    // 0x14163de5c: sub rdx, r10
    rdx = v6803;

    // 0x14163de5f: sub rdx, rcx
    rdx = t107;

    // 0x14163de62: imul rdx, r8
    rdx = v6846;

    // 0x14163de66: add rdx, rcx
    rdx = t108;

    // 0x14163de69: add rdx, r10
    rdx = v6858;

    // 0x14163de89: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4429;

    // 0x14163de8d: add rax, rsi
    rax = v6899;

    // 0x14163deaa: mov r11, qword ptr [rbp - 0x98]
    r11 = v5847;

    // 0x14163deb5: add rdx, rcx
    rdx = v6921;

    // 0x14163dee2: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4613;

    // 0x14163dee6: imul rax, rcx
    rax = t109;

    // 0x14163def4: imul rsi, rcx
    rsi = t110;

    // 0x14163df02: add rcx, rsi
    rcx = t111;

    // 0x14163df05: imul rcx, qword ptr [rbp - 0x40]
    rcx = v6999;

    // 0x14163df0a: sub rsi, rcx
    rsi = t112;

    // 0x14163df17: add rdi, rsi
    rdi = t113;

    // 0x14163df1f: sub rsi, rdi
    rsi = v7011;

    // 0x14163df2c: add r8, rsi
    r8 = t114;

    // 0x14163df2f: imul r8, r15
    r8 = v7043;

    // 0x14163df33: sub rsi, r8
    rsi = t115;

    // 0x14163df40: add rdx, rsi
    rdx = t116;

    // 0x14163df47: sub rsi, rdx
    rsi = v7055;

    // 0x14163df54: add r9, rsi
    r9 = t117;

    // 0x14163df57: imul r9, qword ptr [rbp - 0x10]
    r9 = v7087;

    // 0x14163df5c: sub rsi, r9
    rsi = t118;

    // 0x14163df69: add r10, rsi
    r10 = t119;

    // 0x14163df70: add rax, qword ptr [rbp - 0x80]
    rax = t120;

    // 0x14163df74: add rax, rcx
    rax = t121;

    // 0x14163df77: add rax, rdi
    rax = v7129;

    // 0x14163df7a: add rax, r8
    rax = t122;

    // 0x14163df7d: add rax, rdx
    rax = v7145;

    // 0x14163df80: add rax, r9
    rax = t123;

    // 0x14163df83: add rax, r10
    rax = v7161;

    // 0x14163df90: add rcx, rax
    rcx = t124;

    // 0x14163df93: add rcx, qword ptr [rbp - 0x48]
    rcx = t125;

    // 0x14163df9e: pop rbp
    rbp = v2057;

    // 0x14045b910: mov rsp, r12
    rsp = v6665;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6229;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6341;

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
    r9 = v6646;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6773;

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
    rbx = v6805;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6866;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7227;

    // 0x14014ff7b: mov rax, rcx
    rax = v7221;

    // 0x14014ff88: mov r10, rsi
    r10 = v7355;

    // 0x14014ff8b: imul r10, r8
    r10 = t126;

    // 0x14014ff8f: mov rbx, r10
    rbx = v7363;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t127;

    // 0x14014ff96: mov rcx, r10
    rcx = v7363;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t128;

    // 0x14014ff9d: shr rbx, cl
    rbx = t129;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7277;

    // 0x14014ffa3: xor rbx, r10
    rbx = t130;

    // 0x14014ffa6: imul rbx, r8
    rbx = t131;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t132;

    // 0x14014ffad: shl rax, 0x30
    rax = t133;

    // 0x14014ffb1: or rax, r9
    rax = t134;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t135;

    // 0x14014ffc9: neg rcx
    rcx = t136;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t137;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t138;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t139;

    // 0x14014fff8: imul rdx, rbx
    rdx = t140;

    // 0x140150003: sub r9, rdx
    r9 = t141;

    // 0x140150006: mov rdx, rax
    rdx = v7419;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t142;
    *(uint8_t*)0x7fff001fee4e = t143;
    *(uint8_t*)0x7fff001fee4d = t144;
    *(uint8_t*)0x7fff001fee4c = t145;
    *(uint8_t*)0x7fff001fee4b = t146;
    *(uint8_t*)0x7fff001fee4a = t147;
    *(uint8_t*)0x7fff001fee49 = t148;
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
    *(uint8_t*)0x7fff001fee77 = t149;
    *(uint8_t*)0x7fff001fee76 = t150;
    *(uint8_t*)0x7fff001fee75 = t151;
    *(uint8_t*)0x7fff001fee74 = t152;
    *(uint8_t*)0x7fff001fee73 = t153;
    *(uint8_t*)0x7fff001fee72 = t154;
    *(uint8_t*)0x7fff001fee71 = t155;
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
    *(uint8_t*)0x7fff001fee97 = t156;
    *(uint8_t*)0x7fff001fee96 = t157;
    *(uint8_t*)0x7fff001fee95 = t158;
    *(uint8_t*)0x7fff001fee94 = t159;
    *(uint8_t*)0x7fff001fee93 = t160;
    *(uint8_t*)0x7fff001fee92 = t161;
    *(uint8_t*)0x7fff001fee91 = t162;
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
    *(uint8_t*)0x7fff001feecf = t163;
    *(uint8_t*)0x7fff001feece = t164;
    *(uint8_t*)0x7fff001feecd = t165;
    *(uint8_t*)0x7fff001feecc = t166;
    *(uint8_t*)0x7fff001feecb = t167;
    *(uint8_t*)0x7fff001feeca = t168;
    *(uint8_t*)0x7fff001feec9 = t169;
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
    *(uint8_t*)0x7fff001fee27 = t170;
    *(uint8_t*)0x7fff001fee26 = t171;
    *(uint8_t*)0x7fff001fee25 = t172;
    *(uint8_t*)0x7fff001fee24 = t173;
    *(uint8_t*)0x7fff001fee23 = t174;
    *(uint8_t*)0x7fff001fee22 = t175;
    *(uint8_t*)0x7fff001fee21 = t176;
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
    *(uint8_t*)0x7fff001fef2f = t177;
    *(uint8_t*)0x7fff001fef2e = t178;
    *(uint8_t*)0x7fff001fef2d = t179;
    *(uint8_t*)0x7fff001fef2c = t180;
    *(uint8_t*)0x7fff001fef2b = t181;
    *(uint8_t*)0x7fff001fef2a = t182;
    *(uint8_t*)0x7fff001fef29 = t183;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t184;
    *(uint8_t*)0x7fff001fef3e = t185;
    *(uint8_t*)0x7fff001fef3d = t186;
    *(uint8_t*)0x7fff001fef3c = t187;
    *(uint8_t*)0x7fff001fef3b = t188;
    *(uint8_t*)0x7fff001fef3a = t189;
    *(uint8_t*)0x7fff001fef39 = t190;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t191;
    *(uint8_t*)0x7fff001fef46 = t192;
    *(uint8_t*)0x7fff001fef45 = t193;
    *(uint8_t*)0x7fff001fef44 = t194;
    *(uint8_t*)0x7fff001fef43 = t195;
    *(uint8_t*)0x7fff001fef42 = t196;
    *(uint8_t*)0x7fff001fef41 = t197;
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
    *(uint8_t*)0x7fff001fef67 = t198;
    *(uint8_t*)0x7fff001fef66 = t199;
    *(uint8_t*)0x7fff001fef65 = t200;
    *(uint8_t*)0x7fff001fef64 = t201;
    *(uint8_t*)0x7fff001fef63 = t202;
    *(uint8_t*)0x7fff001fef62 = t203;
    *(uint8_t*)0x7fff001fef61 = t204;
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
    *(uint8_t*)0x7fff001fef97 = t205;
    *(uint8_t*)0x7fff001fef96 = t206;
    *(uint8_t*)0x7fff001fef95 = t207;
    *(uint8_t*)0x7fff001fef94 = t208;
    *(uint8_t*)0x7fff001fef93 = t209;
    *(uint8_t*)0x7fff001fef92 = t210;
    *(uint8_t*)0x7fff001fef91 = t211;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t212;
    *(uint8_t*)0x7fff001fef9e = t213;
    *(uint8_t*)0x7fff001fef9d = t214;
    *(uint8_t*)0x7fff001fef9c = t215;
    *(uint8_t*)0x7fff001fef9b = t216;
    *(uint8_t*)0x7fff001fef9a = t217;
    *(uint8_t*)0x7fff001fef99 = t218;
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
    *(uint8_t*)0x7fff001fefb7 = t219;
    *(uint8_t*)0x7fff001fefb6 = t220;
    *(uint8_t*)0x7fff001fefb5 = t221;
    *(uint8_t*)0x7fff001fefb4 = t222;
    *(uint8_t*)0x7fff001fefb3 = t223;
    *(uint8_t*)0x7fff001fefb2 = t224;
    *(uint8_t*)0x7fff001fefb1 = t225;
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

    // 0x1403ad748: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141670d15: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141670d26: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14163d1c8: push rbp
    *(uint8_t*)0x7fff001fee37 = t198;
    *(uint8_t*)0x7fff001fee36 = t199;
    *(uint8_t*)0x7fff001fee35 = t200;
    *(uint8_t*)0x7fff001fee34 = t201;
    *(uint8_t*)0x7fff001fee33 = t202;
    *(uint8_t*)0x7fff001fee32 = t203;
    *(uint8_t*)0x7fff001fee31 = t204;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14163d1d8: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v2792;

    // 0x14163d1f7: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x30;

    // 0x14163d20c: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v2857;

    // 0x14163d21c: cmp r8, rax
    *(bytes<0>*)<sym> = 0xc7e40d2e3deab0ac;

    // 0x14163d23b: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2908;

    // 0x14163d272: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v2976;

    // 0x14163d2a2: mov dword ptr [rbp - 0x18], edx
    *(uint32_t*)0x7fff001fee18 = 0xd930bee5;

    // 0x14163d2b8: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x38705a3d31c3fd9c;

    // 0x14163d2e5: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x3d;
    *(uint64_t*)0x7fff001fedb0 = v2894;

    // 0x14163d2f3: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v3139;

    // 0x14163d335: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v3050;

    // 0x14163d356: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v3071;

    // 0x14163d361: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v3294;

    // 0x14163d39f: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x75fc7bd4a6862344;

    // 0x14163d3a6: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3370;

    // 0x14163d3d1: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0xf5;
    *(uint8_t*)0x7fff001fedae = 0xa3;
    *(uint8_t*)0x7fff001fedad = 0xa4;
    *(uint8_t*)0x7fff001fedac = 0x25;
    *(uint8_t*)0x7fff001fedab = 0x26;
    *(uint8_t*)0x7fff001fedaa = 0xcf;
    *(uint8_t*)0x7fff001feda9 = 0xe7;
    *(uint64_t*)0x7fff001feda8 = v2848;

    // 0x14163d42c: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3481;

    // 0x14163d4a1: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14163d4aa: cmp edx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14163d4b4: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xee;
    *(uint64_t*)0x7fff001fedd0 = v2673;

    // 0x14163d4f2: test r13d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14163d502: cmp r9d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14163d513: test esi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14163d521: cmp r8d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14163d54a: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x33;
    *(uint8_t*)0x7fff001fed66 = 0x3b;
    *(uint8_t*)0x7fff001fed65 = 0x49;
    *(uint8_t*)0x7fff001fed64 = 0xf7;
    *(uint8_t*)0x7fff001fed63 = 0xa2;
    *(uint8_t*)0x7fff001fed62 = 0x54;
    *(uint8_t*)0x7fff001fed61 = 0xe9;
    *(uint64_t*)0x7fff001fed60 = v3982;

    // 0x14163d671: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = t226;
    *(uint8_t*)0x7fff001fedde = t227;
    *(uint8_t*)0x7fff001feddd = t228;
    *(uint8_t*)0x7fff001feddc = t229;
    *(uint8_t*)0x7fff001feddb = t230;
    *(uint8_t*)0x7fff001fedda = t231;
    *(uint8_t*)0x7fff001fedd9 = t232;
    *(uint64_t*)0x7fff001fedd8 = v4111;

    // 0x14163d6d5: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0xd5;
    *(uint8_t*)0x7fff001fedbe = 0xdc;
    *(uint8_t*)0x7fff001fedbd = 0x7d;
    *(uint8_t*)0x7fff001fedbc = 0x2;
    *(uint8_t*)0x7fff001fedbb = 0xc1;
    *(uint8_t*)0x7fff001fedba = 0x22;
    *(uint8_t*)0x7fff001fedb9 = 0x6e;
    *(uint64_t*)0x7fff001fedb8 = v4429;

    // 0x14163d6dd: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = t233;
    *(uint8_t*)0x7fff001fed8e = t234;
    *(uint8_t*)0x7fff001fed8d = t235;
    *(uint8_t*)0x7fff001fed8c = t236;
    *(uint8_t*)0x7fff001fed8b = t237;
    *(uint8_t*)0x7fff001fed8a = t238;
    *(uint8_t*)0x7fff001fed89 = t239;
    *(uint64_t*)0x7fff001fed88 = v4442;

    // 0x14163d6e8: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = t240;
    *(uint8_t*)0x7fff001fed86 = t241;
    *(uint8_t*)0x7fff001fed85 = t242;
    *(uint8_t*)0x7fff001fed84 = t243;
    *(uint8_t*)0x7fff001fed83 = t244;
    *(uint8_t*)0x7fff001fed82 = t245;
    *(uint8_t*)0x7fff001fed81 = t246;
    *(uint64_t*)0x7fff001fed80 = v4455;

    // 0x14163d6f3: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = t247;
    *(uint8_t*)0x7fff001fed7e = t248;
    *(uint8_t*)0x7fff001fed7d = t249;
    *(uint8_t*)0x7fff001fed7c = t250;
    *(uint8_t*)0x7fff001fed7b = t251;
    *(uint8_t*)0x7fff001fed7a = t252;
    *(uint8_t*)0x7fff001fed79 = t253;
    *(uint64_t*)0x7fff001fed78 = v4468;

    // 0x14163d701: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = t254;
    *(uint8_t*)0x7fff001fed76 = t255;
    *(uint8_t*)0x7fff001fed75 = t256;
    *(uint8_t*)0x7fff001fed74 = t257;
    *(uint8_t*)0x7fff001fed73 = t258;
    *(uint8_t*)0x7fff001fed72 = t259;
    *(uint8_t*)0x7fff001fed71 = t260;
    *(uint64_t*)0x7fff001fed70 = v4481;

    // 0x14163d70f: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = t261;
    *(uint8_t*)0x7fff001fedce = t262;
    *(uint8_t*)0x7fff001fedcd = t263;
    *(uint8_t*)0x7fff001fedcc = t264;
    *(uint8_t*)0x7fff001fedcb = t265;
    *(uint8_t*)0x7fff001fedca = t266;
    *(uint8_t*)0x7fff001fedc9 = t267;
    *(uint64_t*)0x7fff001fedc8 = v4494;

    // 0x14163d71a: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = t268;
    *(uint8_t*)0x7fff001fed6e = t269;
    *(uint8_t*)0x7fff001fed6d = t270;
    *(uint8_t*)0x7fff001fed6c = t271;
    *(uint8_t*)0x7fff001fed6b = t272;
    *(uint8_t*)0x7fff001fed6a = t273;
    *(uint8_t*)0x7fff001fed69 = t274;
    *(uint64_t*)0x7fff001fed68 = v4507;

    // 0x14163d72d: mov word ptr [r11 + rcx], r14w
    *(uint8_t*)0x7fff001fed59 = 0xbe;
    *(uint8_t*)0x7fff001fed58 = 0xe5;
    *(uint16_t*)0x7fff001fed58 = 0xbee5;

    // 0x14163d748: cmp r10, rcx
    *(bytes<0>*)<sym> = t275;

    // 0x14163d77a: and r9d, esi
    *(bytes<0>*)<sym> = t276;

    // 0x14163d780: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t277;
    *(uint8_t*)0x7fff001fee16 = t278;
    *(uint8_t*)0x7fff001fee15 = t279;
    *(uint8_t*)0x7fff001fee14 = t280;
    *(uint8_t*)0x7fff001fee13 = t281;
    *(uint8_t*)0x7fff001fee12 = t282;
    *(uint8_t*)0x7fff001fee11 = t283;
    *(uint64_t*)0x7fff001fee10 = v4613;

    // 0x14163d85c: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4875;

    // 0x14163d87c: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0xbe;
    *(uint64_t*)0x7fff001fee18 = v4910;

    // 0x14163d892: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4927;

    // 0x14163d8a8: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4944;

    // 0x14163d8df: mov qword ptr [rcx + r15], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v4095;

    // 0x14163d8e6: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5012;

    // 0x14163d9d4: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5296;

    // 0x14163da24: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x713b107ae775fff3;

    // 0x14163da66: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0xe4;
    *(uint8_t*)0x7fff001fed96 = 0x1b;
    *(uint8_t*)0x7fff001fed95 = 0xd3;
    *(uint8_t*)0x7fff001fed94 = 0x3e;
    *(uint8_t*)0x7fff001fed93 = 0xc0;
    *(uint8_t*)0x7fff001fed92 = 0x13;
    *(uint8_t*)0x7fff001fed91 = 0x3f;
    *(uint64_t*)0x7fff001fed90 = v5472;

    // 0x14163db8b: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5812;

    // 0x14163dc06: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5847;

    // 0x14163dc14: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = t284;
    *(uint8_t*)0x7fff001fedee = t285;
    *(uint8_t*)0x7fff001feded = t286;
    *(uint8_t*)0x7fff001fedec = t287;
    *(uint8_t*)0x7fff001fedeb = t288;
    *(uint8_t*)0x7fff001fedea = t289;
    *(uint8_t*)0x7fff001fede9 = t290;
    *(uint64_t*)0x7fff001fede8 = v5994;

    // 0x14163dc58: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6071;

    // 0x14163dc65: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5459;

    // 0x14163dca2: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6207;

    // 0x14163dcad: mov qword ptr [rax], r12
    *(uint8_t*)0x7fff001fee47 = t284;
    *(uint8_t*)0x7fff001fee46 = t285;
    *(uint8_t*)0x7fff001fee45 = t286;
    *(uint8_t*)0x7fff001fee44 = t287;
    *(uint8_t*)0x7fff001fee43 = t288;
    *(uint8_t*)0x7fff001fee42 = t289;
    *(uint8_t*)0x7fff001fee41 = t290;
    *(uint64_t*)0x7fff001fee40 = v5994;

    // 0x14163dcb0: mov qword ptr [rax + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t291;
    *(uint8_t*)0x7fff001fee4e = t292;
    *(uint8_t*)0x7fff001fee4d = t293;
    *(uint8_t*)0x7fff001fee4c = t294;
    *(uint8_t*)0x7fff001fee4b = t295;
    *(uint8_t*)0x7fff001fee4a = t296;
    *(uint8_t*)0x7fff001fee49 = t297;
    *(uint64_t*)0x7fff001fee48 = v6229;

    // 0x14163dcd9: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = t298;
    *(uint8_t*)0x7fff001fedce = t299;
    *(uint8_t*)0x7fff001fedcd = t300;
    *(uint8_t*)0x7fff001fedcc = t301;
    *(uint8_t*)0x7fff001fedcb = t302;
    *(uint8_t*)0x7fff001fedca = t303;
    *(uint8_t*)0x7fff001fedc9 = t304;
    *(uint64_t*)0x7fff001fedc8 = v6302;

    // 0x14163dd26: or ecx, eax
    *(bytes<0>*)<sym> = t305;

    // 0x14163dd28: cmp r13, rsi
    *(bytes<0>*)<sym> = t306;

    // 0x14163dd2b: adc r8d, eax
    *(bytes<0>*)<sym> = t307;

    // 0x14163dd31: cmp r13, r12
    *(bytes<0>*)<sym> = t308;

    // 0x14163dd34: sbb r8d, ecx
    *(bytes<0>*)<sym> = t309;

    // 0x14163dd81: or eax, edi
    *(bytes<0>*)<sym> = t310;

    // 0x14163dd83: cmp rcx, r13
    *(bytes<0>*)<sym> = v6521;

    // 0x14163dd86: adc r12d, edi
    *(bytes<0>*)<sym> = t311;

    // 0x14163dd8c: cmp rcx, rsi
    *(bytes<0>*)<sym> = v6521;

    // 0x14163dd8f: sbb r12d, eax
    *(bytes<0>*)<sym> = t312;

    // 0x14163dd96: mov qword ptr [rcx + 0x30], r15
    *(uint8_t*)0x7fff001fee77 = t313;
    *(uint8_t*)0x7fff001fee76 = t314;
    *(uint8_t*)0x7fff001fee75 = t315;
    *(uint8_t*)0x7fff001fee74 = t316;
    *(uint8_t*)0x7fff001fee73 = t317;
    *(uint8_t*)0x7fff001fee72 = t318;
    *(uint8_t*)0x7fff001fee71 = t319;
    *(uint64_t*)0x7fff001fee70 = v6341;

    // 0x14163ddb6: mov qword ptr [rcx + 0xe8], r12
    *(uint8_t*)0x7fff001fef2f = t320;
    *(uint8_t*)0x7fff001fef2e = t321;
    *(uint8_t*)0x7fff001fef2d = t322;
    *(uint8_t*)0x7fff001fef2c = t323;
    *(uint8_t*)0x7fff001fef2b = t324;
    *(uint8_t*)0x7fff001fef2a = t325;
    *(uint8_t*)0x7fff001fef29 = t326;
    *(uint64_t*)0x7fff001fef28 = v6646;

    // 0x14163de2f: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6773;

    // 0x14163de46: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t327;
    *(uint8_t*)0x7fff001fef96 = t328;
    *(uint8_t*)0x7fff001fef95 = t329;
    *(uint8_t*)0x7fff001fef94 = t330;
    *(uint8_t*)0x7fff001fef93 = t331;
    *(uint8_t*)0x7fff001fef92 = t332;
    *(uint8_t*)0x7fff001fef91 = t333;
    *(uint64_t*)0x7fff001fef90 = v6805;

    // 0x14163de6c: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t334;
    *(uint8_t*)0x7fff001fefb6 = t335;
    *(uint8_t*)0x7fff001fefb5 = t336;
    *(uint8_t*)0x7fff001fefb4 = t337;
    *(uint8_t*)0x7fff001fefb3 = t338;
    *(uint8_t*)0x7fff001fefb2 = t339;
    *(uint8_t*)0x7fff001fefb1 = t340;
    *(uint64_t*)0x7fff001fefb0 = v6866;

    // 0x14163deb8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v6935;

    // 0x14163ded0: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v6964;

    // 0x14045b913: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0xb9;
    *(uint64_t*)0x7fff001fee38 = 0x14045b918;

    // 0x14045b920: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0xb9;
    *(uint64_t*)0x7fff001feff8 = 0x14045b924;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t341;
    *(uint8_t*)0x7fff001feff6 = t342;
    *(uint8_t*)0x7fff001feff5 = t343;
    *(uint8_t*)0x7fff001feff4 = t344;
    *(uint8_t*)0x7fff001feff3 = t345;
    *(uint8_t*)0x7fff001feff2 = t346;
    *(uint8_t*)0x7fff001feff1 = t347;
    *(uint64_t*)0x7fff001feff0 = v7233;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t348;
    *(uint8_t*)0x7fff001fefee = t349;
    *(uint8_t*)0x7fff001fefed = t350;
    *(uint8_t*)0x7fff001fefec = t351;
    *(uint8_t*)0x7fff001fefeb = t352;
    *(uint8_t*)0x7fff001fefea = t353;
    *(uint8_t*)0x7fff001fefe9 = t354;
    *(uint64_t*)0x7fff001fefe8 = v7241;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t355;
    *(uint8_t*)0x7fff001fefe6 = t356;
    *(uint8_t*)0x7fff001fefe5 = t357;
    *(uint8_t*)0x7fff001fefe4 = t358;
    *(uint8_t*)0x7fff001fefe3 = t359;
    *(uint8_t*)0x7fff001fefe2 = t360;
    *(uint8_t*)0x7fff001fefe1 = t361;
    *(uint64_t*)0x7fff001fefe0 = v7273;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t362;
    *(uint8_t*)0x7fff001fefde = t363;
    *(uint8_t*)0x7fff001fefdd = t364;
    *(uint8_t*)0x7fff001fefdc = t365;
    *(uint8_t*)0x7fff001fefdb = t366;
    *(uint8_t*)0x7fff001fefda = t367;
    *(uint8_t*)0x7fff001fefd9 = t368;
    *(uint64_t*)0x7fff001fefd8 = v7271;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t369;
    *(uint8_t*)0x0 = t369;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t370;
    *(uint8_t*)0x0 = t370;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t371;
    *(uint8_t*)0x0 = t371;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t372;
    *(uint8_t*)0x0 = t372;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t373;
    *(uint8_t*)0x0 = t373;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t374;
    *(uint8_t*)0x0 = t374;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t375;
    *(uint8_t*)0x0 = t375;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t376;
    *(uint8_t*)0x0 = t376;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t377;
    *(uint8_t*)0x0 = t377;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t378;
    *(uint8_t*)0x0 = t378;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t379;
    *(uint8_t*)0x0 = t379;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t380;
    *(uint8_t*)0x0 = t380;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t381;
    *(uint8_t*)0x0 = t381;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t382;
    *(uint8_t*)0x0 = t382;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t383;
    *(uint8_t*)0x0 = t383;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t384;
    *(uint8_t*)0x0 = t384;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t385;
    *(uint8_t*)0x0 = t385;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t386;
    *(uint8_t*)0x0 = t386;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t387;
    *(uint8_t*)0x0 = t387;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t388;
    *(uint8_t*)0x0 = t388;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t389;
    *(uint8_t*)0x0 = t389;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t390;
    *(uint8_t*)0x0 = t390;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t391;
    *(uint8_t*)0x0 = t391;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t392;
    *(uint8_t*)0x0 = t392;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t393;
    *(uint8_t*)0x0 = t393;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t394;
    *(uint8_t*)0x0 = t394;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t395;
    *(uint8_t*)0x0 = t395;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t396;
    *(uint8_t*)0x0 = t396;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t397;
    *(uint8_t*)0x0 = t397;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t398;
    *(uint8_t*)0x0 = t398;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t399;
    *(uint8_t*)0x0 = t399;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t400;
    *(uint8_t*)0x0 = t400;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t401;
    *(uint8_t*)0x0 = t401;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t402;
    *(uint8_t*)0x0 = t402;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t403;
    *(uint8_t*)0x0 = t403;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t404;
    *(uint8_t*)0x0 = t404;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t405;
    *(uint8_t*)0x0 = t405;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t406;
    *(uint8_t*)0x0 = t406;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t407;
    *(uint8_t*)0x0 = t407;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t408;
    *(uint8_t*)0x0 = t408;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t409;
    *(uint8_t*)0x0 = t409;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t410;
    *(uint8_t*)0x0 = t410;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t411;
    *(uint8_t*)0x0 = t411;
```
