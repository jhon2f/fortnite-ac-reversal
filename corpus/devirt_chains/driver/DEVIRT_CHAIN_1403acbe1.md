# Devirtualized pseudocode — chain driver_1403acbe1

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403acbe1` |
| seed | `0xa93d664929f97442` |
| insns_emulated | `3411` |
| expected_insns | `942` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25896` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 939 |
| raw mem_writes | 5833 |
| stmts after lifting | 2116 |
| constant-only writes before fold | 1256 |
| constant-only writes after fold  | 1256 |
| byte-stores coalesced | 104 |
| stmts killed by DCE | 659 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.75 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25898
```

## CSE common sub-expressions

```
    t1 = (v3747 >> 0x23)
    t2 = (v3800 & v3771)
    t3 = (v4630 ^ v4628)
    t4 = (v4632 * v4628)
    t5 = (v4643 >> 0x3c)
    t6 = (v4652 >> 0x20)
    t7 = (v4654 >> (zext<64>(extract<7:0>(v4645)) & 0x3f))
    t8 = (v4670 ^ v4668)
    t9 = (v4674 * v4668)
   t10 = (v4685 >> 0x3c)
   t11 = (v4694 >> 0x20)
   t12 = (v4696 >> (zext<64>(extract<7:0>(v4687)) & 0x3f))
   t13 = (v4661 ^ v4639)
   t14 = (v4710 * v4628)
   t15 = (v4703 ^ v4681)
   t16 = (v4721 * v4668)
   t17 = (v4717 ^ v4728)
   t18 = (v4739 ^ v4732)
   t19 = (v4750 ^ v4748)
   t20 = (v4752 * v4748)
   t21 = (v4763 >> 0x3c)
   t22 = (v4772 >> 0x20)
   t23 = (v4774 >> (zext<64>(extract<7:0>(v4765)) & 0x3f))
   t24 = (v4781 ^ v4759)
   t25 = (v4788 * v4748)
   t26 = (v4795 ^ v4728)
   t27 = (v4806 ^ v4799)
   t28 = (v4808 | v4741)
   t29 = concat(0x0, ((v4873 == 1) ? 0x1 : 0x0))
   t30 = (v4892 ^ v4877)
   t31 = (v4894 * v4877)
   t32 = (v4905 >> 0x3c)
   t33 = (v4914 >> 0x20)
   t34 = (v4916 >> (zext<64>(extract<7:0>(v4907)) & 0x3f))
   t35 = (v4923 ^ v4901)
   t36 = (v4937 * v4877)
   t37 = (v4944 ^ v4728)
   t38 = concat(0x0, ((v4970 == 1) ? 0x1 : 0x0))
   t39 = (v4978 ^ v4976)
   t40 = (v4980 * v4976)
   t41 = (v4991 >> 0x3c)
   t42 = (v5000 >> 0x20)
   t43 = (v5002 >> (zext<64>(extract<7:0>(v4993)) & 0x3f))
   t44 = (v5009 ^ v4987)
   t45 = (v5038 * v4976)
   t46 = (v5045 ^ v4728)
   t47 = (v5049 - v4622)
   t48 = (v5136 + v5077)
   t49 = -(v5717)
   t50 = (v5713 + v5735)
   t51 = (v5673 - v5739)
   t52 = (v5446 - v5717)
   t53 = (v5717 + v5735)
   t54 = (v5755 - v5735)
   t55 = (v5444 - v5879)
   t56 = (v5886 + v5894)
   t57 = (v5879 + v5906)
   t58 = (v5918 - v5910)
   t59 = (v5920 + v5894)
   t60 = (v5896 - v5936)
   t61 = (v5940 - v5906)
   t62 = (v5962 - v5910)
   t63 = (v5980 - v5936)
   t64 = (v6004 + v5996)
   t65 = (v5936 + v5910)
   t66 = (v6030 + v6022)
   t67 = zext<?>(v6085)
   t68 = zext<?>(v6095)
   t69 = zext<?>(v6146)
   t70 = zext<?>(v6149)
   t71 = zext<?>(v6157)
   t72 = (v6181 >> 0x19)
   t73 = zext<?>(v6190)
   t74 = zext<?>(v6193)
   t75 = zext<?>(v6201)
   t76 = zext<?>(v6204)
   t77 = concat(0x0, (((~(v6238) & ~(v6242)) == 1) ? 0x1 : 0x0))
   t78 = zext<?>(v6273)
   t79 = zext<?>(v6289)
   t80 = zext<?>(v6298)
   t81 = (v6290 << 0x19)
   t82 = (v6083 >> 0x32)
   t83 = zext<?>(v6336)
   t84 = concat(0x0, (((~(v6408) & ~(v6412)) == 1) ? 0x1 : 0x0))
   t85 = zext<?>(v6470)
   t86 = zext<?>(v6479)
   t87 = concat(0x0, ((v6500 == 1) ? 0x1 : 0x0))
   t88 = zext<?>(v6504)
   t89 = zext<?>(v6512)
   t90 = zext<?>(v6520)
   t91 = zext<?>(v6529)
   t92 = zext<?>(v6546)
   t93 = (v6555 & v6313)
   t94 = (v6547 << 0x32)
   t95 = (v6557 - v6575)
   t96 = (v6583 + v6564)
   t97 = (v6599 - v6573)
   t98 = (v6575 + v6611)
   t99 = (v6601 - v6611)
  t100 = (v7127 - v7096)
  t101 = (v7129 - v7123)
  t102 = (v7147 + v7145)
  t103 = (v7171 + v7157)
  t104 = (v7207 - v7200)
  t105 = (v7209 + v7217)
  t106 = (v7200 + v7229)
  t107 = -(v7233)
  t108 = (v7243 + v7217)
  t109 = (v7219 - v7259)
  t110 = (v7263 - v7229)
  t111 = (v7283 - v7233)
  t112 = (v7285 - v7259)
  t113 = (v7311 + v7309)
  t114 = (v7259 + v7233)
  t115 = (v7341 + v7333)
  t116 = (v7706 * v7704)
  t117 = (v7712 >> 0x20)
  t118 = (v7721 >> 0x3c)
  t119 = (v7714 >> (zext<64>(extract<7:0>(v7723)) & 0x3f))
  t120 = (v7730 ^ v7708)
  t121 = (v7739 * v7704)
  t122 = (v7746 ^ v7700)
  t123 = (v7702 << 0x30)
  t124 = (v7757 | v7596)
  t125 = (v7771 * v7750)
  t126 = -(v7773)
  t127 = (v7789 * v7750)
  t128 = (v7795 ^ v7700)
  t129 = (v7797 ^ v7791)
  t130 = (v7811 * v7750)
  t131 = (v7817 - v7813)
  t132 = extract<63:56>(v2048)
  t133 = extract<55:48>(v2048)
  t134 = extract<47:40>(v2048)
  t135 = extract<39:32>(v2048)
  t136 = extract<31:24>(v2048)
  t137 = extract<23:16>(v2048)
  t138 = extract<15:8>(v2048)
  t139 = extract<63:56>(v2050)
  t140 = extract<55:48>(v2050)
  t141 = extract<47:40>(v2050)
  t142 = extract<39:32>(v2050)
  t143 = extract<31:24>(v2050)
  t144 = extract<23:16>(v2050)
  t145 = extract<15:8>(v2050)
  t146 = extract<63:56>(v2054)
  t147 = extract<55:48>(v2054)
  t148 = extract<47:40>(v2054)
  t149 = extract<39:32>(v2054)
  t150 = extract<31:24>(v2054)
  t151 = extract<23:16>(v2054)
  t152 = extract<15:8>(v2054)
  t153 = extract<63:56>(v2058)
  t154 = extract<55:48>(v2058)
  t155 = extract<47:40>(v2058)
  t156 = extract<39:32>(v2058)
  t157 = extract<31:24>(v2058)
  t158 = extract<23:16>(v2058)
  t159 = extract<15:8>(v2058)
  t160 = extract<63:56>(v2056)
  t161 = extract<55:48>(v2056)
  t162 = extract<47:40>(v2056)
  t163 = extract<39:32>(v2056)
  t164 = extract<31:24>(v2056)
  t165 = extract<23:16>(v2056)
  t166 = extract<15:8>(v2056)
  t167 = extract<63:56>(v2051)
  t168 = extract<55:48>(v2051)
  t169 = extract<47:40>(v2051)
  t170 = extract<39:32>(v2051)
  t171 = extract<31:24>(v2051)
  t172 = extract<23:16>(v2051)
  t173 = extract<15:8>(v2051)
  t174 = extract<63:56>(v2053)
  t175 = extract<55:48>(v2053)
  t176 = extract<47:40>(v2053)
  t177 = extract<39:32>(v2053)
  t178 = extract<31:24>(v2053)
  t179 = extract<23:16>(v2053)
  t180 = extract<15:8>(v2053)
  t181 = extract<63:56>(v2055)
  t182 = extract<55:48>(v2055)
  t183 = extract<47:40>(v2055)
  t184 = extract<39:32>(v2055)
  t185 = extract<31:24>(v2055)
  t186 = extract<23:16>(v2055)
  t187 = extract<15:8>(v2055)
  t188 = extract<63:56>(v2057)
  t189 = extract<55:48>(v2057)
  t190 = extract<47:40>(v2057)
  t191 = extract<39:32>(v2057)
  t192 = extract<31:24>(v2057)
  t193 = extract<23:16>(v2057)
  t194 = extract<15:8>(v2057)
  t195 = extract<63:56>(v2403)
  t196 = extract<55:48>(v2403)
  t197 = extract<47:40>(v2403)
  t198 = extract<39:32>(v2403)
  t199 = extract<31:24>(v2403)
  t200 = extract<23:16>(v2403)
  t201 = extract<15:8>(v2403)
  t202 = extract<63:56>(v2059)
  t203 = extract<55:48>(v2059)
  t204 = extract<47:40>(v2059)
  t205 = extract<39:32>(v2059)
  t206 = extract<31:24>(v2059)
  t207 = extract<23:16>(v2059)
  t208 = extract<15:8>(v2059)
  t209 = extract<63:56>(v2049)
  t210 = extract<55:48>(v2049)
  t211 = extract<47:40>(v2049)
  t212 = extract<39:32>(v2049)
  t213 = extract<31:24>(v2049)
  t214 = extract<23:16>(v2049)
  t215 = extract<15:8>(v2049)
  t216 = extract<63:56>(v3745)
  t217 = extract<55:48>(v3745)
  t218 = extract<47:40>(v3745)
  t219 = extract<39:32>(v3745)
  t220 = extract<31:24>(v3745)
  t221 = extract<23:16>(v3745)
  t222 = extract<15:8>(v3745)
  t223 = extract<63:56>(v4672)
  t224 = extract<55:48>(v4672)
  t225 = extract<47:40>(v4672)
  t226 = extract<39:32>(v4672)
  t227 = extract<31:24>(v4672)
  t228 = extract<23:16>(v4672)
  t229 = extract<15:8>(v4672)
  t230 = (v4948 - v4955)
  t231 = extract<63:56>(v5448)
  t232 = extract<55:48>(v5448)
  t233 = extract<47:40>(v5448)
  t234 = extract<39:32>(v5448)
  t235 = extract<31:24>(v5448)
  t236 = extract<23:16>(v5448)
  t237 = extract<15:8>(v5448)
  t238 = extract<63:56>(v5461)
  t239 = extract<55:48>(v5461)
  t240 = extract<47:40>(v5461)
  t241 = extract<39:32>(v5461)
  t242 = extract<31:24>(v5461)
  t243 = extract<23:16>(v5461)
  t244 = extract<15:8>(v5461)
  t245 = extract<63:56>(v6064)
  t246 = extract<55:48>(v6064)
  t247 = extract<47:40>(v6064)
  t248 = extract<39:32>(v6064)
  t249 = extract<31:24>(v6064)
  t250 = extract<23:16>(v6064)
  t251 = extract<15:8>(v6064)
  t252 = extract<31:0>(v6083)
  t253 = extract<63:56>(v6110)
  t254 = extract<55:48>(v6110)
  t255 = extract<47:40>(v6110)
  t256 = extract<39:32>(v6110)
  t257 = extract<31:24>(v6110)
  t258 = extract<23:16>(v6110)
  t259 = extract<15:8>(v6110)
  t260 = extract<63:56>(v6129)
  t261 = extract<55:48>(v6129)
  t262 = extract<47:40>(v6129)
  t263 = extract<39:32>(v6129)
  t264 = extract<31:24>(v6129)
  t265 = extract<23:16>(v6129)
  t266 = extract<15:8>(v6129)
  t267 = (v6146 & 0x1ffffff)
  t268 = (v6095 & 0x1ffffff)
  t269 = extract<31:0>(v6183)
  t270 = (v6190 & 0x1ffffff)
  t271 = -(v6157)
  t272 = (v6201 & 0x1ffffff)
  t273 = -(extract<31:0>(v6244))
  t274 = (0x1ffffff & v6289)
  t275 = extract<31:0>(v6320)
  t276 = (v6298 - v6273)
  t277 = extract<63:56>(v5869)
  t278 = extract<55:48>(v5869)
  t279 = extract<47:40>(v5869)
  t280 = extract<39:32>(v5869)
  t281 = extract<31:24>(v5869)
  t282 = extract<23:16>(v5869)
  t283 = extract<15:8>(v5869)
  t284 = extract<63:56>(v6457)
  t285 = extract<55:48>(v6457)
  t286 = extract<47:40>(v6457)
  t287 = extract<39:32>(v6457)
  t288 = extract<31:24>(v6457)
  t289 = extract<23:16>(v6457)
  t290 = extract<15:8>(v6457)
  t291 = (v6204 + extract<31:0>(v6244))
  t292 = -(v6470)
  t293 = (v6479 & 0x1ffffff)
  t294 = (extract<31:0>(v6502) & extract<31:0>(v6244))
  t295 = (v6504 | extract<31:0>(v6455))
  t296 = (v6512 + v6336)
  t297 = (v6529 - v6520)
  t298 = extract<63:56>(v6840)
  t299 = extract<55:48>(v6840)
  t300 = extract<47:40>(v6840)
  t301 = extract<39:32>(v6840)
  t302 = extract<31:24>(v6840)
  t303 = extract<23:16>(v6840)
  t304 = extract<15:8>(v6840)
  t305 = extract<63:56>(v6951)
  t306 = extract<55:48>(v6951)
  t307 = extract<47:40>(v6951)
  t308 = extract<39:32>(v6951)
  t309 = extract<31:24>(v6951)
  t310 = extract<23:16>(v6951)
  t311 = extract<15:8>(v6951)
  t312 = extract<63:56>(v7179)
  t313 = extract<55:48>(v7179)
  t314 = extract<47:40>(v7179)
  t315 = extract<39:32>(v7179)
  t316 = extract<31:24>(v7179)
  t317 = extract<23:16>(v7179)
  t318 = extract<15:8>(v7179)
  t319 = extract<63:56>(v7351)
  t320 = extract<55:48>(v7351)
  t321 = extract<47:40>(v7351)
  t322 = extract<39:32>(v7351)
  t323 = extract<31:24>(v7351)
  t324 = extract<23:16>(v7351)
  t325 = extract<15:8>(v7351)
  t326 = extract<63:56>(v7578)
  t327 = extract<55:48>(v7578)
  t328 = extract<47:40>(v7578)
  t329 = extract<39:32>(v7578)
  t330 = extract<31:24>(v7578)
  t331 = extract<23:16>(v7578)
  t332 = extract<15:8>(v7578)
  t333 = extract<63:56>(v7586)
  t334 = extract<55:48>(v7586)
  t335 = extract<47:40>(v7586)
  t336 = extract<39:32>(v7586)
  t337 = extract<31:24>(v7586)
  t338 = extract<23:16>(v7586)
  t339 = extract<15:8>(v7586)
  t340 = extract<63:56>(v7618)
  t341 = extract<55:48>(v7618)
  t342 = extract<47:40>(v7618)
  t343 = extract<39:32>(v7618)
  t344 = extract<31:24>(v7618)
  t345 = extract<23:16>(v7618)
  t346 = extract<15:8>(v7618)
  t347 = extract<63:56>(v7616)
  t348 = extract<55:48>(v7616)
  t349 = extract<47:40>(v7616)
  t350 = extract<39:32>(v7616)
  t351 = extract<31:24>(v7616)
  t352 = extract<23:16>(v7616)
  t353 = extract<15:8>(v7616)
  t354 = extract<7:0>(v7764)
  t355 = (0x2 * extract<7:0>(v7764))
  t356 = (0x3 * extract<7:0>(v7764))
  t357 = (0x4 * extract<7:0>(v7764))
  t358 = (0x5 * extract<7:0>(v7764))
  t359 = (0x6 * extract<7:0>(v7764))
  t360 = (0x7 * extract<7:0>(v7764))
  t361 = (0x8 * extract<7:0>(v7764))
  t362 = (0x9 * extract<7:0>(v7764))
  t363 = (0xa * extract<7:0>(v7764))
  t364 = (0xb * extract<7:0>(v7764))
  t365 = (0xc * extract<7:0>(v7764))
  t366 = (0xd * extract<7:0>(v7764))
  t367 = (0xe * extract<7:0>(v7764))
  t368 = (0xf * extract<7:0>(v7764))
  t369 = (0x10 * extract<7:0>(v7764))
  t370 = (0x11 * extract<7:0>(v7764))
  t371 = (0x12 * extract<7:0>(v7764))
  t372 = (0x13 * extract<7:0>(v7764))
  t373 = (0x14 * extract<7:0>(v7764))
  t374 = (0x15 * extract<7:0>(v7764))
  t375 = (0x16 * extract<7:0>(v7764))
  t376 = (0x17 * extract<7:0>(v7764))
  t377 = (0x18 * extract<7:0>(v7764))
  t378 = (0x19 * extract<7:0>(v7764))
  t379 = (0x1a * extract<7:0>(v7764))
  t380 = (0x1b * extract<7:0>(v7764))
  t381 = (0x1c * extract<7:0>(v7764))
  t382 = (0x1d * extract<7:0>(v7764))
  t383 = (0x1e * extract<7:0>(v7764))
  t384 = (0x1f * extract<7:0>(v7764))
  t385 = (0x20 * extract<7:0>(v7764))
  t386 = (0x21 * extract<7:0>(v7764))
  t387 = (0x22 * extract<7:0>(v7764))
  t388 = (0x23 * extract<7:0>(v7764))
  t389 = (0x24 * extract<7:0>(v7764))
  t390 = (0x25 * extract<7:0>(v7764))
  t391 = (0x26 * extract<7:0>(v7764))
  t392 = (0x27 * extract<7:0>(v7764))
  t393 = (0x28 * extract<7:0>(v7764))
  t394 = (0x29 * extract<7:0>(v7764))
  t395 = (0x2a * extract<7:0>(v7764))
  t396 = (0x2b * extract<7:0>(v7764))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1428d251b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141569d02: mov rbp, rsp
    rbp = v2770;

    // 0x141569d10: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x141569d18: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x141569d20: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x141569d80: mov r8, rdi
    r8 = v2890;

    // 0x141569da1: mov rsi, r9
    rsi = v2805;

    // 0x141569da4: xor r9, r8
    r9 = v2922;

    // 0x141569dab: mov rcx, r9
    rcx = v2933;

    // 0x141569db2: mov r11, r9
    r11 = v2933;

    // 0x141569dbc: mov rax, rbx
    rax = v2811;

    // 0x141569dc2: mov rbx, r10
    rbx = v2803;

    // 0x141569dc5: add rax, rdx
    rax = v2964;

    // 0x141569ddd: mov r9, rsi
    r9 = v2924;

    // 0x141569de0: xor r9, r8
    r9 = v3004;

    // 0x141569de7: mov rcx, r9
    rcx = v3015;

    // 0x141569dee: mov rdx, r9
    rdx = v3015;

    // 0x141569e0c: mov r9, rsi
    r9 = v2924;

    // 0x141569e0f: mov r15, rsi
    r15 = v2924;

    // 0x141569e16: xor r9, r8
    r9 = v3062;

    // 0x141569e1d: mov rcx, r9
    rcx = v3086;

    // 0x141569e24: mov r10, r9
    r10 = v3086;

    // 0x141569e7a: mov rsi, rbx
    rsi = v2972;

    // 0x141569e86: or r14, rcx
    r14 = v3117;

    // 0x141569e96: mov r14, r15
    r14 = v3066;

    // 0x141569e99: xor r14, r10
    r14 = v3211;

    // 0x141569ea0: mov rcx, r14
    rcx = v3222;

    // 0x141569ea7: mov r15, r14
    r15 = v3222;

    // 0x141569ed2: imul r9, rcx
    r9 = v3174;

    // 0x141569ed6: mov rbx, rcx
    rbx = v3283;

    // 0x141569f00: imul r10, r12
    r10 = v3334;

    // 0x141569f0a: mov rcx, rax
    rcx = v3133;

    // 0x141569f16: mov r14, qword ptr [rbp - 0x28]
    r14 = v2673;

    // 0x141569f1a: mov rdi, qword ptr [r14 + 0xa8]
    rdi = v2315;

    // 0x141569f21: mov rax, qword ptr [rbp - 0x10]
    rax = v2835;

    // 0x141569f29: add rcx, r8
    rcx = v3388;

    // 0x141569f50: imul rcx, rbx
    rcx = v3452;

    // 0x141569f75: imul rdx, r12
    rdx = v3485;

    // 0x141569f9d: mov rbx, rax
    rbx = v3400;

    // 0x141569fc5: sub r10, r8
    r10 = v3574;

    // 0x141569fde: add rsi, r8
    rsi = v3616;

    // 0x141569fe5: mov rdi, rax
    rdi = v3555;

    // 0x141569fec: add rsi, r9
    rsi = v3624;

    // 0x141569ffd: mov r15, r13
    r15 = v2807;

    // 0x14156a020: imul rcx, r12
    rcx = v3698;

    // 0x14156a044: mov rdx, qword ptr [r14 + 0x150]
    rdx = v2403;

    // 0x14156a04b: mov rax, rdx
    rax = v3745;

    // 0x14156a04e: shr rax, 0x23
    rax = t1;

    // 0x14156a052: mov r14, qword ptr [rbp - 0x60]
    r14 = v2924;

    // 0x14156a05a: mov r9, r14
    r9 = v3756;

    // 0x14156a061: mov rsi, rdx
    rsi = v3745;

    // 0x14156a06f: add r9, rax
    r9 = v3758;

    // 0x14156a080: mov rdx, r14
    rdx = v3756;

    // 0x14156a086: and rax, rsi
    rax = t2;

    // 0x14156a08c: mov r10, r9
    r10 = v3788;

    // 0x14156a097: add r9, rax
    r9 = v3818;

    // 0x14156a0af: mov rdx, rax
    rdx = v3872;

    // 0x14156a0b2: sub rax, rbx
    rax = v3872;

    // 0x14156a0b9: mov rsi, r9
    rsi = v3839;

    // 0x14156a0cd: mov rbx, r9
    rbx = v3839;

    // 0x14156a115: add rcx, r8
    rcx = v4027;

    // 0x14156a118: mov rax, rsi
    rax = v4009;

    // 0x14156a138: mov r9, rax
    r9 = v4065;

    // 0x14156a145: mov r8, r14
    r8 = v3756;

    // 0x14156a148: xor r8, rax
    r8 = v4075;

    // 0x14156a14f: mov rcx, r8
    rcx = v4086;

    // 0x14156a156: mov rsi, r8
    rsi = v4086;

    // 0x14156a164: add r9, rdx
    r9 = v4073;

    // 0x14156a17f: mov r8, r14
    r8 = v3756;

    // 0x14156a182: xor r8, rax
    r8 = v4149;

    // 0x14156a189: mov rcx, r8
    rcx = v4160;

    // 0x14156a190: mov rdx, r8
    rdx = v4160;

    // 0x14156a1b5: mov r9, r14
    r9 = v3756;

    // 0x14156a1b8: xor r9, r8
    r9 = v4218;

    // 0x14156a1bf: mov rcx, r9
    rcx = v4229;

    // 0x14156a1c6: mov rax, r9
    rax = v4229;

    // 0x14156a1f1: mov r8, r14
    r8 = v3756;

    // 0x14156a1f4: xor r8, rdx
    r8 = v4285;

    // 0x14156a1fb: mov rcx, r8
    rcx = v4296;

    // 0x14156a202: mov r10, r8
    r10 = v4296;

    // 0x14156a230: imul r8, qword ptr [rbp - 0x38]
    r8 = v4354;

    // 0x14156a24c: imul rdx, rsi
    rdx = v4388;

    // 0x14156a260: mov r10, r14
    r10 = v3756;

    // 0x14156a263: xor r10, r9
    r10 = v4409;

    // 0x14156a26a: mov rcx, r10
    rcx = v4420;

    // 0x14156a271: mov r11, r10
    r11 = v4420;

    // 0x14156a2a9: mov r10, r14
    r10 = v3756;

    // 0x14156a2ac: xor r10, r9
    r10 = v4495;

    // 0x14156a2b3: mov rcx, r10
    rcx = v4506;

    // 0x14156a2ba: mov r11, r10
    r11 = v4506;

    // 0x14156a2de: mov rax, r11
    rax = v4564;

    // 0x14156a2f5: add rcx, rdx
    rcx = v4582;

    // 0x14156a2f8: mov r11, rcx
    r11 = v4614;

    // 0x14156a2fb: mov rax, qword ptr [rbp - 0x28]
    rax = v2673;

    // 0x14156a2ff: mov rax, qword ptr [rax + 0x170]
    rax = v2049;

    // 0x14156a310: mov r8, rax
    r8 = v4626;

    // 0x14156a313: xor r8, rdi
    r8 = t3;

    // 0x14156a316: imul r8, rdi
    r8 = t4;

    // 0x14156a31a: mov rcx, r8
    rcx = v4639;

    // 0x14156a31d: shr rcx, 0x3c
    rcx = t5;

    // 0x14156a321: mov rdx, r8
    rdx = v4639;

    // 0x14156a324: shr rdx, 0x20
    rdx = t6;

    // 0x14156a328: shr rdx, cl
    rdx = t7;

    // 0x14156a335: mov r10, rax
    r10 = v4626;

    // 0x14156a338: mov rsi, rax
    rsi = v4626;

    // 0x14156a33b: xor r10, r9
    r10 = t8;

    // 0x14156a33e: imul r10, r9
    r10 = t9;

    // 0x14156a342: mov rcx, r10
    rcx = v4681;

    // 0x14156a345: shr rcx, 0x3c
    rcx = t10;

    // 0x14156a349: mov rax, r10
    rax = v4681;

    // 0x14156a34c: shr rax, 0x20
    rax = t11;

    // 0x14156a350: shr rax, cl
    rax = t12;

    // 0x14156a353: xor rdx, r8
    rdx = t13;

    // 0x14156a356: imul rdx, rdi
    rdx = t14;

    // 0x14156a35a: xor rax, r10
    rax = t15;

    // 0x14156a35d: imul rax, r9
    rax = t16;

    // 0x14156a361: xor rdx, rax
    rdx = t17;

    // 0x14156a36e: xor rdi, rdx
    rdi = t18;

    // 0x14156a37b: mov r8, rsi
    r8 = v4672;

    // 0x14156a37e: xor r8, rdx
    r8 = t19;

    // 0x14156a381: imul r8, rdx
    r8 = t20;

    // 0x14156a385: mov rcx, r8
    rcx = v4759;

    // 0x14156a388: shr rcx, 0x3c
    rcx = t21;

    // 0x14156a38c: mov r9, r8
    r9 = v4759;

    // 0x14156a38f: shr r9, 0x20
    r9 = t22;

    // 0x14156a393: shr r9, cl
    r9 = t23;

    // 0x14156a396: xor r9, r8
    r9 = t24;

    // 0x14156a399: imul r9, rdx
    r9 = t25;

    // 0x14156a39d: xor r9, rax
    r9 = t26;

    // 0x14156a3aa: xor rcx, r9
    rcx = t27;

    // 0x14156a3ad: mov r10, qword ptr [rbp - 0x10]
    r10 = v2835;

    // 0x14156a3b4: mov r12, r13
    r12 = v2807;

    // 0x14156a3d6: mov r15, r8
    r15 = v4862;

    // 0x14156a3d9: or rcx, rdi
    rcx = t28;

    // 0x14156a3dc: sete bl
    rbx = t29;

    // 0x14156a3e9: mov r9, rsi
    r9 = v4672;

    // 0x14156a3f3: mov rdi, rsi
    rdi = v4672;

    // 0x14156a3f6: xor rdi, rdx
    rdi = t30;

    // 0x14156a3f9: imul rdi, rdx
    rdi = t31;

    // 0x14156a3fd: mov rcx, rdi
    rcx = v4901;

    // 0x14156a400: shr rcx, 0x3c
    rcx = t32;

    // 0x14156a404: mov r8, rdi
    r8 = v4901;

    // 0x14156a407: shr r8, 0x20
    r8 = t33;

    // 0x14156a40b: shr r8, cl
    r8 = t34;

    // 0x14156a411: xor r8, rdi
    r8 = t35;

    // 0x14156a414: imul r8, rdx
    r8 = t36;

    // 0x14156a418: xor r8, rax
    r8 = t37;

    // 0x14156a42a: sete dl
    rdx = t38;

    // 0x14156a42d: mov r8, rdx
    r8 = v4972;

    // 0x14156a43a: mov rdi, r9
    rdi = v4879;

    // 0x14156a43d: xor rdi, rsi
    rdi = t39;

    // 0x14156a440: imul rdi, rsi
    rdi = t40;

    // 0x14156a444: mov rcx, rdi
    rcx = v4987;

    // 0x14156a447: shr rcx, 0x3c
    rcx = t41;

    // 0x14156a44b: mov rdx, rdi
    rdx = v4987;

    // 0x14156a44e: shr rdx, 0x20
    rdx = t42;

    // 0x14156a452: shr rdx, cl
    rdx = t43;

    // 0x14156a45b: mov r10, r8
    r10 = v5018;

    // 0x14156a465: xor rdx, rdi
    rdx = t44;

    // 0x14156a468: imul rdx, rsi
    rdx = t45;

    // 0x14156a46c: xor rdx, rax
    rdx = t46;

    // 0x14156a46f: mov r8, r11
    r8 = v4622;

    // 0x14156a476: sub rdx, r11
    rdx = t47;

    // 0x14156a479: sub rdx, r15
    rdx = v5069;

    // 0x14156a48a: mov rdi, r14
    rdi = v3756;

    // 0x14156a48d: xor rdi, rax
    rdi = v5096;

    // 0x14156a494: mov rcx, rdi
    rcx = v5107;

    // 0x14156a49b: mov rsi, rdi
    rsi = v5107;

    // 0x14156a4af: add r13, rdx
    r13 = t48;

    // 0x14156a4c3: mov rdi, r14
    rdi = v3756;

    // 0x14156a4c6: xor rdi, rax
    rdi = v5157;

    // 0x14156a4cd: mov rcx, rdi
    rcx = v5168;

    // 0x14156a4d4: mov rdx, rdi
    rdx = v5168;

    // 0x14156a4ff: mov rdi, r14
    rdi = v3756;

    // 0x14156a502: xor rdi, rsi
    rdi = v5224;

    // 0x14156a509: mov rcx, rdi
    rcx = v5235;

    // 0x14156a510: mov r9, rdi
    r9 = v5235;

    // 0x14156a538: mov r10, qword ptr [rbp - 8]
    r10 = v3555;

    // 0x14156a543: add r11, r8
    r11 = v5056;

    // 0x14156a56e: mov rsi, r14
    rsi = v3756;

    // 0x14156a571: xor rsi, rax
    rsi = v5352;

    // 0x14156a578: mov rcx, rsi
    rcx = v5363;

    // 0x14156a57f: mov r9, rsi
    r9 = v5363;

    // 0x14156a5a3: mov rax, qword ptr [rbp - 0x28]
    rax = v2673;

    // 0x14156a5a7: mov r10, qword ptr [rax]
    r10 = v2710;

    // 0x14156a5b1: mov r15, qword ptr [rax + 8]
    r15 = v2048;

    // 0x14156a5b5: mov r8, qword ptr [rax + 0x30]
    r8 = v2050;

    // 0x14156a5b9: mov rsi, qword ptr [rax + 0x50]
    rsi = v2054;

    // 0x14156a5bd: mov rcx, qword ptr [rax + 0xe8]
    rcx = v2051;

    // 0x14156a5c8: mov rax, qword ptr [rax + 0x100]
    rax = v2055;

    // 0x14156a5dd: mov r9, qword ptr [rbp - 0x20]
    r9 = v2974;

    // 0x14156a5ef: mov r9, qword ptr [rbp - 0x18]
    r9 = v3406;

    // 0x14156a616: xor r14, r9
    r14 = v5521;

    // 0x14156a61d: mov rcx, r14
    rcx = v5530;

    // 0x14156a624: mov rax, r14
    rax = v5530;

    // 0x14156a62b: shr rax, cl
    rax = v5545;

    // 0x14156a643: sub rax, qword ptr [rbp - 0x50]
    rax = v5588;

    // 0x14156a647: sub rax, r13
    rax = v5596;

    // 0x14156a64a: sub rax, rdi
    rax = v5604;

    // 0x14156a65d: add r11, rdi
    r11 = v5630;

    // 0x14156a660: mov r14, qword ptr [rbp - 0x18]
    r14 = v5503;

    // 0x14156a668: add r11, rcx
    r11 = v5638;

    // 0x14156a672: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2924;

    // 0x14156a676: sub r15, rdi
    r15 = v5442;

    // 0x14156a679: mov r13, qword ptr [rbp - 0x80]
    r13 = v2807;

    // 0x14156a686: mov rax, r12
    rax = v5478;

    // 0x14156a68c: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3283;

    // 0x14156a690: mov rcx, rbx
    rcx = v5709;

    // 0x14156a693: imul rcx, r15
    rcx = v5673;

    // 0x14156a697: add rdi, rcx
    rdi = v5713;

    // 0x14156a69a: sub rax, rdi
    rax = t49;

    // 0x14156a69d: mov r9, qword ptr [rbp - 0x30]
    r9 = v4368;

    // 0x14156a6a1: imul rax, r9
    rax = v5725;

    // 0x14156a6a5: add rcx, rax
    rcx = t50;

    // 0x14156a6a8: sub r15, rcx
    r15 = t51;

    // 0x14156a6ab: sub rsi, rdi
    rsi = t52;

    // 0x14156a6ae: lea rcx, [rdi + rax]
    rcx = t53;

    // 0x14156a6b2: sub rsi, rax
    rsi = t54;

    // 0x14156a6b5: mov rdi, qword ptr [rbp - 0x88]
    rdi = v5018;

    // 0x14156a6bc: or rdi, qword ptr [rbp - 0x40]
    rdi = v4849;

    // 0x14156a6c7: or rdi, qword ptr [rbp - 0x68]
    rdi = v4535;

    // 0x14156a6cb: mov rax, rdi
    rax = v5793;

    // 0x14156a6ce: mov r11, rdi
    r11 = v5793;

    // 0x14156a6d9: add rcx, rax
    rcx = v5763;

    // 0x14156a6dc: sub rsi, rax
    rsi = v5765;

    // 0x14156a6df: sub r15, rax
    r15 = v5747;

    // 0x14156a6e2: mov r10, qword ptr [rbp - 0x78]
    r10 = v5326;

    // 0x14156a6ea: add rcx, rsi
    rcx = v5819;

    // 0x14156a6ed: sub r15, rsi
    r15 = v5835;

    // 0x14156a6f4: add r15, rcx
    r15 = v5849;

    // 0x14156a704: sub r8, rax
    r8 = t55;

    // 0x14156a711: add r8, rdx
    r8 = t56;

    // 0x14156a714: mov rdi, rbx
    rdi = v5709;

    // 0x14156a717: imul rdi, r8
    rdi = v5896;

    // 0x14156a71b: add rax, rdi
    rax = t57;

    // 0x14156a71e: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3745;

    // 0x14156a725: sub rcx, rax
    rcx = t58;

    // 0x14156a728: add rcx, rdx
    rcx = t59;

    // 0x14156a72b: imul rcx, r9
    rcx = v5928;

    // 0x14156a72f: sub r8, rcx
    r8 = t60;

    // 0x14156a732: sub r8, rdi
    r8 = t61;

    // 0x14156a74a: sub rdx, rax
    rdx = t62;

    // 0x14156a74d: sub rdx, rcx
    rdx = t63;

    // 0x14156a750: sub rdx, r8
    rdx = v5988;

    // 0x14156a75d: add rdi, rdx
    rdi = t64;

    // 0x14156a760: add rcx, rax
    rcx = t65;

    // 0x14156a763: add rcx, r8
    rcx = v6014;

    // 0x14156a770: add rdx, rcx
    rdx = t66;

    // 0x14156a773: mov rax, r14
    rax = v5646;

    // 0x14156a776: or rax, r10
    rax = v5843;

    // 0x14156a781: add rdx, rdi
    rdx = v6032;

    // 0x14156a78b: mov r13, qword ptr [rbp - 0x70]
    r13 = v5461;

    // 0x14156a78f: mov eax, r13d
    rax = t67;

    // 0x14156a792: or eax, r12d
    rax = t67;

    // 0x14156a795: lea r10d, [r12 + r13]
    r10 = t68;

    // 0x14156a799: mov ecx, r10d
    rcx = t68;

    // 0x14156a79f: mov rax, qword ptr [rbp - 8]
    rax = v5448;

    // 0x14156a7a3: sub rax, qword ptr [rbp - 0x10]
    rax = v6108;

    // 0x14156a7ab: imul rbx, rax
    rbx = v6110;

    // 0x14156a7bb: mov ebx, r13d
    rbx = t69;

    // 0x14156a7be: and ebx, edi
    rbx = t70;

    // 0x14156a7c0: and ecx, edi
    rcx = t71;

    // 0x14156a7c5: mov r14, r12
    r14 = v5478;

    // 0x14156a7cc: mov rsi, r13
    rsi = v6083;

    // 0x14156a7cf: shr rsi, 0x19
    rsi = t72;

    // 0x14156a7d3: mov r9d, esi
    r9 = t73;

    // 0x14156a7d6: and r9d, edi
    r9 = t74;

    // 0x14156a7d9: lea r8d, [r14 + rsi]
    r8 = t75;

    // 0x14156a7dd: or esi, r14d
    rsi = t76;

    // 0x14156a7ed: seta r11b
    r11 = t77;

    // 0x14156a7fb: mov rax, qword ptr [rbp - 0x58]
    rax = v3649;

    // 0x14156a7ff: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v4119;

    // 0x14156a80a: add r8d, edx
    r8 = t75;

    // 0x14156a80d: mov ecx, r8d
    rcx = t75;

    // 0x14156a810: and ecx, edi
    rcx = t78;

    // 0x14156a815: sub r8d, r11d
    r8 = t79;

    // 0x14156a818: and edi, r8d
    rdi = t80;

    // 0x14156a81b: shl r8, 0x19
    r8 = t81;

    // 0x14156a81f: or r10, r8
    r10 = v6306;

    // 0x14156a822: shr r13, 0x32
    r13 = t82;

    // 0x14156a82d: or ebx, r13d
    rbx = t83;

    // 0x14156a85d: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v5652;

    // 0x14156a870: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2673;

    // 0x14156a87b: seta al
    rax = t84;

    // 0x14156a87e: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v6064;

    // 0x14156a889: add esi, r11d
    rsi = t85;

    // 0x14156a88c: neg esi
    rsi = t86;

    // 0x14156a896: sete cl
    rcx = t87;

    // 0x14156a899: and ecx, r11d
    rcx = t88;

    // 0x14156a89c: or ecx, eax
    rcx = t89;

    // 0x14156a89e: add ecx, ebx
    rcx = t90;

    // 0x14156a8a0: add r12d, r13d
    r12 = t91;

    // 0x14156a8a3: add r12d, r9d
    r12 = t91;

    // 0x14156a8a6: sub r12d, ecx
    r12 = t92;

    // 0x14156a8b3: and rax, r10
    rax = t93;

    // 0x14156a8b6: shl r12, 0x32
    r12 = t94;

    // 0x14156a8ba: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5484;

    // 0x14156a8be: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v6129;

    // 0x14156a8c5: add rcx, rdx
    rcx = v6573;

    // 0x14156a8c8: sub rax, rcx
    rax = t95;

    // 0x14156a8cb: add rax, r12
    rax = t96;

    // 0x14156a8ce: mov r13, qword ptr [rbp - 8]
    r13 = v6110;

    // 0x14156a8d2: sub r13, rdx
    r13 = t97;

    // 0x14156a8d5: mov r11, qword ptr [rbp - 0x30]
    r11 = v4368;

    // 0x14156a8d9: imul rax, r11
    rax = v6591;

    // 0x14156a8dd: add rcx, rax
    rcx = t98;

    // 0x14156a8e0: sub r13, rax
    r13 = t99;

    // 0x14156a8e3: mov rax, qword ptr [rbp - 0xc8]
    rax = v5570;

    // 0x14156a908: mov rbx, qword ptr [rbp - 0x68]
    rbx = v4535;

    // 0x14156a910: add rdx, rax
    rdx = v6643;

    // 0x14156a91d: mov r12, qword ptr [rbp - 0x38]
    r12 = v3283;

    // 0x14156a921: mov rsi, r12
    rsi = v6669;

    // 0x14156a924: imul rsi, r9
    rsi = v6667;

    // 0x14156a932: imul r8, r12
    r8 = v6677;

    // 0x14156a943: imul rax, r11
    rax = v6685;

    // 0x14156a955: sub r8, r9
    r8 = v6708;

    // 0x14156a96d: mov r14, qword ptr [rbp - 0x40]
    r14 = v4849;

    // 0x14156a971: mov r10, qword ptr [rbp - 0x78]
    r10 = v5326;

    // 0x14156a975: or r14, r10
    r14 = v6752;

    // 0x14156a978: sub r8, rax
    r8 = v6728;

    // 0x14156a98c: sub r8, r11
    r8 = v6761;

    // 0x14156a99c: mov r10, qword ptr [rbp - 0x18]
    r10 = v5503;

    // 0x14156a9a8: or r10, rbx
    r10 = v6653;

    // 0x14156a9ab: mov rbx, r14
    rbx = v6754;

    // 0x14156a9ae: mov r15, qword ptr [rbp - 0x88]
    r15 = v5018;

    // 0x14156a9b5: or rbx, r15
    rbx = v6820;

    // 0x14156a9b8: or rbx, r10
    rbx = v6811;

    // 0x14156a9bf: add r13, rcx
    r13 = v6615;

    // 0x14156a9c9: mov r13, qword ptr [rbp - 0x60]
    r13 = v2924;

    // 0x14156a9cd: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4009;

    // 0x14156a9d4: sub rcx, r13
    rcx = v6861;

    // 0x14156a9dc: add rcx, r13
    rcx = v6859;

    // 0x14156a9e6: mov rcx, r14
    rcx = v6754;

    // 0x14156a9e9: or rcx, qword ptr [rbp - 0x30]
    rcx = v4368;

    // 0x14156a9ed: or rcx, r15
    rcx = v6896;

    // 0x14156a9f0: or rcx, r10
    rcx = v6903;

    // 0x14156a9f7: mov rbx, qword ptr [rbp - 0x70]
    rbx = v5461;

    // 0x14156a9fb: sub rbx, r13
    rbx = v6928;

    // 0x14156a9fe: mov r10, rcx
    r10 = v6910;

    // 0x14156aa04: imul r10, rbx
    r10 = v6930;

    // 0x14156aa08: add r10, r13
    r10 = v6947;

    // 0x14156aa15: mov r14, r13
    r14 = v6859;

    // 0x14156aa18: xor r14, rbx
    r14 = v6959;

    // 0x14156aa1f: mov rcx, r14
    rcx = v6970;

    // 0x14156aa26: mov r15, r14
    r15 = v6970;

    // 0x14156aa41: xor r13, r10
    r13 = v7010;

    // 0x14156aa48: mov rcx, r13
    rcx = v7019;

    // 0x14156aa4f: mov r12, r13
    r12 = v7019;

    // 0x14156aa8f: mov r14, qword ptr [rbp - 0x80]
    r14 = v2807;

    // 0x14156aaa6: mov r12, qword ptr [rbp - 0x38]
    r12 = v3283;

    // 0x14156aaaa: imul rbx, r12
    rbx = v7113;

    // 0x14156aaae: mov r10, qword ptr [rbp - 0xa0]
    r10 = v3745;

    // 0x14156aab5: sub r10, rcx
    r10 = t100;

    // 0x14156aab8: sub r10, rbx
    r10 = t101;

    // 0x14156aabb: mov r15, r10
    r15 = v7137;

    // 0x14156aac8: add r10, r15
    r10 = t102;

    // 0x14156aacb: imul r10, qword ptr [rbp - 0x40]
    r10 = v7149;

    // 0x14156aae0: add rcx, r10
    rcx = t103;

    // 0x14156aaf7: mov r14, qword ptr [rbp - 0xd8]
    r14 = v4672;

    // 0x14156aafe: sub r14, rcx
    r14 = t104;

    // 0x14156ab0b: add r14, r10
    r14 = t105;

    // 0x14156ab0e: mov rbx, r12
    rbx = v7121;

    // 0x14156ab11: imul rbx, r14
    rbx = v7219;

    // 0x14156ab15: add rcx, rbx
    rcx = t106;

    // 0x14156ab18: mov r15, qword ptr [rbp - 0x10]
    r15 = v5484;

    // 0x14156ab1c: sub r15, rcx
    r15 = t107;

    // 0x14156ab1f: add r15, r10
    r15 = t108;

    // 0x14156ab22: imul r15, qword ptr [rbp - 0x30]
    r15 = v7251;

    // 0x14156ab27: sub r14, r15
    r14 = t109;

    // 0x14156ab2a: sub r14, rbx
    r14 = t110;

    // 0x14156ab32: mov r10, qword ptr [rbp - 0x48]
    r10 = v5962;

    // 0x14156ab36: sub r10, rcx
    r10 = t111;

    // 0x14156ab39: sub r10, r15
    r10 = t112;

    // 0x14156ab3c: sub r10, r14
    r10 = v7293;

    // 0x14156ab3f: mov rbx, r10
    rbx = v7301;

    // 0x14156ab4c: add r10, rbx
    r10 = t113;

    // 0x14156ab54: add r15, rcx
    r15 = t114;

    // 0x14156ab57: add r15, r14
    r15 = v7325;

    // 0x14156ab64: add rcx, r15
    rcx = t115;

    // 0x14156ab67: add rcx, r10
    rcx = v7343;

    // 0x14156ab7b: mov rbx, qword ptr [rbp - 0x68]
    rbx = v4535;

    // 0x14156ab8d: add r10, rcx
    r10 = v7378;

    // 0x14156ab90: add r10, rdx
    r10 = v7380;

    // 0x14156ab9a: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4189;

    // 0x14156aba1: mov r10, qword ptr [rbp - 0xe0]
    r10 = v4564;

    // 0x14156abc3: mov r10, rdx
    r10 = v7433;

    // 0x14156abd3: add rdx, rcx
    rdx = v7445;

    // 0x14156abe8: add rsi, r9
    rsi = v7480;

    // 0x14156abeb: add rsi, rax
    rsi = v7488;

    // 0x14156abee: add rsi, r11
    rsi = v7496;

    // 0x14156abf1: add rsi, r8
    rsi = v7504;

    // 0x14156ac05: mov r12, rdi
    r12 = v6431;

    // 0x14156ac0f: pop rbp
    rbp = v2057;

    // 0x1403be6e5: mov rsp, r12
    rsp = v7538;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5869;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6457;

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
    r9 = v6840;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6875;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6951;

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
    rbx = v7179;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7351;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7572;

    // 0x14014ff7b: mov rax, rcx
    rax = v7566;

    // 0x14014ff88: mov r10, rsi
    r10 = v7700;

    // 0x14014ff8b: imul r10, r8
    r10 = t116;

    // 0x14014ff8f: mov rbx, r10
    rbx = v7708;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t117;

    // 0x14014ff96: mov rcx, r10
    rcx = v7708;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t118;

    // 0x14014ff9d: shr rbx, cl
    rbx = t119;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7622;

    // 0x14014ffa3: xor rbx, r10
    rbx = t120;

    // 0x14014ffa6: imul rbx, r8
    rbx = t121;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t122;

    // 0x14014ffad: shl rax, 0x30
    rax = t123;

    // 0x14014ffb1: or rax, r9
    rax = t124;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t125;

    // 0x14014ffc9: neg rcx
    rcx = t126;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t127;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t128;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t129;

    // 0x14014fff8: imul rdx, rbx
    rdx = t130;

    // 0x140150003: sub r9, rdx
    r9 = t131;

    // 0x140150006: mov rdx, rax
    rdx = v7764;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t132;
    *(uint8_t*)0x7fff001fee4e = t133;
    *(uint8_t*)0x7fff001fee4d = t134;
    *(uint8_t*)0x7fff001fee4c = t135;
    *(uint8_t*)0x7fff001fee4b = t136;
    *(uint8_t*)0x7fff001fee4a = t137;
    *(uint8_t*)0x7fff001fee49 = t138;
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
    *(uint8_t*)0x7fff001fee77 = t139;
    *(uint8_t*)0x7fff001fee76 = t140;
    *(uint8_t*)0x7fff001fee75 = t141;
    *(uint8_t*)0x7fff001fee74 = t142;
    *(uint8_t*)0x7fff001fee73 = t143;
    *(uint8_t*)0x7fff001fee72 = t144;
    *(uint8_t*)0x7fff001fee71 = t145;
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
    *(uint8_t*)0x7fff001fee97 = t146;
    *(uint8_t*)0x7fff001fee96 = t147;
    *(uint8_t*)0x7fff001fee95 = t148;
    *(uint8_t*)0x7fff001fee94 = t149;
    *(uint8_t*)0x7fff001fee93 = t150;
    *(uint8_t*)0x7fff001fee92 = t151;
    *(uint8_t*)0x7fff001fee91 = t152;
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
    *(uint8_t*)0x7fff001feecf = t153;
    *(uint8_t*)0x7fff001feece = t154;
    *(uint8_t*)0x7fff001feecd = t155;
    *(uint8_t*)0x7fff001feecc = t156;
    *(uint8_t*)0x7fff001feecb = t157;
    *(uint8_t*)0x7fff001feeca = t158;
    *(uint8_t*)0x7fff001feec9 = t159;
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
    *(uint8_t*)0x7fff001fee27 = t160;
    *(uint8_t*)0x7fff001fee26 = t161;
    *(uint8_t*)0x7fff001fee25 = t162;
    *(uint8_t*)0x7fff001fee24 = t163;
    *(uint8_t*)0x7fff001fee23 = t164;
    *(uint8_t*)0x7fff001fee22 = t165;
    *(uint8_t*)0x7fff001fee21 = t166;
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
    *(uint8_t*)0x7fff001fef2f = t167;
    *(uint8_t*)0x7fff001fef2e = t168;
    *(uint8_t*)0x7fff001fef2d = t169;
    *(uint8_t*)0x7fff001fef2c = t170;
    *(uint8_t*)0x7fff001fef2b = t171;
    *(uint8_t*)0x7fff001fef2a = t172;
    *(uint8_t*)0x7fff001fef29 = t173;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t174;
    *(uint8_t*)0x7fff001fef3e = t175;
    *(uint8_t*)0x7fff001fef3d = t176;
    *(uint8_t*)0x7fff001fef3c = t177;
    *(uint8_t*)0x7fff001fef3b = t178;
    *(uint8_t*)0x7fff001fef3a = t179;
    *(uint8_t*)0x7fff001fef39 = t180;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t181;
    *(uint8_t*)0x7fff001fef46 = t182;
    *(uint8_t*)0x7fff001fef45 = t183;
    *(uint8_t*)0x7fff001fef44 = t184;
    *(uint8_t*)0x7fff001fef43 = t185;
    *(uint8_t*)0x7fff001fef42 = t186;
    *(uint8_t*)0x7fff001fef41 = t187;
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
    *(uint8_t*)0x7fff001fef67 = t188;
    *(uint8_t*)0x7fff001fef66 = t189;
    *(uint8_t*)0x7fff001fef65 = t190;
    *(uint8_t*)0x7fff001fef64 = t191;
    *(uint8_t*)0x7fff001fef63 = t192;
    *(uint8_t*)0x7fff001fef62 = t193;
    *(uint8_t*)0x7fff001fef61 = t194;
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
    *(uint8_t*)0x7fff001fef97 = t195;
    *(uint8_t*)0x7fff001fef96 = t196;
    *(uint8_t*)0x7fff001fef95 = t197;
    *(uint8_t*)0x7fff001fef94 = t198;
    *(uint8_t*)0x7fff001fef93 = t199;
    *(uint8_t*)0x7fff001fef92 = t200;
    *(uint8_t*)0x7fff001fef91 = t201;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t202;
    *(uint8_t*)0x7fff001fef9e = t203;
    *(uint8_t*)0x7fff001fef9d = t204;
    *(uint8_t*)0x7fff001fef9c = t205;
    *(uint8_t*)0x7fff001fef9b = t206;
    *(uint8_t*)0x7fff001fef9a = t207;
    *(uint8_t*)0x7fff001fef99 = t208;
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
    *(uint8_t*)0x7fff001fefb7 = t209;
    *(uint8_t*)0x7fff001fefb6 = t210;
    *(uint8_t*)0x7fff001fefb5 = t211;
    *(uint8_t*)0x7fff001fefb4 = t212;
    *(uint8_t*)0x7fff001fefb3 = t213;
    *(uint8_t*)0x7fff001fefb2 = t214;
    *(uint8_t*)0x7fff001fefb1 = t215;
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

    // 0x1403acbf8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1428d252c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1428d253d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141569d01: push rbp
    *(uint8_t*)0x7fff001fee37 = t188;
    *(uint8_t*)0x7fff001fee36 = t189;
    *(uint8_t*)0x7fff001fee35 = t190;
    *(uint8_t*)0x7fff001fee34 = t191;
    *(uint8_t*)0x7fff001fee33 = t192;
    *(uint8_t*)0x7fff001fee32 = t193;
    *(uint8_t*)0x7fff001fee31 = t194;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141569d0c: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x7f;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x1f;
    *(uint8_t*)0x7fff001fee09 = 0xee;
    *(uint64_t*)0x7fff001fee08 = v2673;

    // 0x141569d41: cmp r13, rax
    *(bytes<0>*)<sym> = 0xfc9533ff3e783862;

    // 0x141569d48: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2835;

    // 0x141569d59: cmp r13, rax
    *(bytes<0>*)<sym> = 0x175342610f6ce43a;

    // 0x141569d6a: cmp r13, rax
    *(bytes<0>*)<sym> = 0x175342610f6ce439;

    // 0x141569dc8: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2974;

    // 0x141569e12: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v2924;

    // 0x141569e7d: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v2972;

    // 0x141569ec5: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141569ed9: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3283;

    // 0x141569f2c: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3406;

    // 0x141569fac: cmp r13, r10
    *(bytes<0>*)<sym> = 0xb667e5d3a5620606;

    // 0x141569fe8: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3555;

    // 0x141569fef: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v3649;

    // 0x14156a064: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t216;
    *(uint8_t*)0x7fff001fed96 = t217;
    *(uint8_t*)0x7fff001fed95 = t218;
    *(uint8_t*)0x7fff001fed94 = t219;
    *(uint8_t*)0x7fff001fed93 = t220;
    *(uint8_t*)0x7fff001fed92 = t221;
    *(uint8_t*)0x7fff001fed91 = t222;
    *(uint64_t*)0x7fff001fed90 = v3745;

    // 0x14156a0e7: cmp rax, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14156a0f1: cmp rdx, rbx
    *(bytes<0>*)<sym> = v3918;

    // 0x14156a107: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0xe3;
    *(uint8_t*)0x7fff001fed46 = 0xb3;
    *(uint8_t*)0x7fff001fed45 = 0x6e;
    *(uint8_t*)0x7fff001fed44 = 0x38;
    *(uint8_t*)0x7fff001fed43 = 0x35;
    *(uint8_t*)0x7fff001fed42 = 0xaa;
    *(uint8_t*)0x7fff001fed41 = 0x3e;
    *(uint64_t*)0x7fff001fed40 = v4009;

    // 0x14156a167: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x14;
    *(uint8_t*)0x7fff001fed61 = 0xff;
    *(uint64_t*)0x7fff001fed60 = v4119;

    // 0x14156a19d: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x1a;
    *(uint8_t*)0x7fff001fed4e = 0x3e;
    *(uint8_t*)0x7fff001fed4d = 0xae;
    *(uint8_t*)0x7fff001fed4c = 0x3b;
    *(uint8_t*)0x7fff001fed4b = 0xda;
    *(uint8_t*)0x7fff001fed4a = 0x9d;
    *(uint8_t*)0x7fff001fed49 = 0x78;
    *(uint64_t*)0x7fff001fed48 = v4189;

    // 0x14156a23b: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4368;

    // 0x14156a294: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x23701c26c4f4accb;

    // 0x14156a2c6: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4535;

    // 0x14156a2d4: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = 0x58;
    *(uint8_t*)0x7fff001fed56 = 0x59;
    *(uint8_t*)0x7fff001fed55 = 0x3e;
    *(uint8_t*)0x7fff001fed54 = 0xd4;
    *(uint8_t*)0x7fff001fed53 = 0xf7;
    *(uint8_t*)0x7fff001fed52 = 0x52;
    *(uint8_t*)0x7fff001fed51 = 0x9c;
    *(uint64_t*)0x7fff001fed50 = v4564;

    // 0x14156a3b7: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = 0x7b;
    *(uint8_t*)0x7fff001fedb6 = 0xc3;
    *(uint8_t*)0x7fff001fedb5 = 0x8c;
    *(uint8_t*)0x7fff001fedb4 = 0xb4;
    *(uint8_t*)0x7fff001fedb3 = 0x2;
    *(uint8_t*)0x7fff001fedb2 = 0x6;
    *(uint8_t*)0x7fff001fedb1 = 0x69;
    *(uint64_t*)0x7fff001fedb0 = v2807;

    // 0x14156a3ce: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v4849;

    // 0x14156a3ec: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t223;
    *(uint8_t*)0x7fff001fed5e = t224;
    *(uint8_t*)0x7fff001fed5d = t225;
    *(uint8_t*)0x7fff001fed5c = t226;
    *(uint8_t*)0x7fff001fed5b = t227;
    *(uint8_t*)0x7fff001fed5a = t228;
    *(uint8_t*)0x7fff001fed59 = t229;
    *(uint64_t*)0x7fff001fed58 = v4672;

    // 0x14156a427: cmp r8, rcx
    *(bytes<0>*)<sym> = t230;

    // 0x14156a45e: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5018;

    // 0x14156a472: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v4622;

    // 0x14156a47c: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v4866;

    // 0x14156a556: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5326;

    // 0x14156a5a0: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xe620042782f513e5;

    // 0x14156a5aa: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0x61;
    *(uint8_t*)0x7fff001feda6 = 0x2b;
    *(uint8_t*)0x7fff001feda5 = 0x54;
    *(uint8_t*)0x7fff001feda4 = 0x4d;
    *(uint8_t*)0x7fff001feda3 = 0xe5;
    *(uint8_t*)0x7fff001feda2 = 0xdf;
    *(uint8_t*)0x7fff001feda1 = 0xac;
    *(uint64_t*)0x7fff001feda0 = v5429;

    // 0x14156a5c4: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t231;
    *(uint8_t*)0x7fff001fee2e = t232;
    *(uint8_t*)0x7fff001fee2d = t233;
    *(uint8_t*)0x7fff001fee2c = t234;
    *(uint8_t*)0x7fff001fee2b = t235;
    *(uint8_t*)0x7fff001fee2a = t236;
    *(uint8_t*)0x7fff001fee29 = t237;
    *(uint64_t*)0x7fff001fee28 = v5448;

    // 0x14156a5cf: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t238;
    *(uint8_t*)0x7fff001fedc6 = t239;
    *(uint8_t*)0x7fff001fedc5 = t240;
    *(uint8_t*)0x7fff001fedc4 = t241;
    *(uint8_t*)0x7fff001fedc3 = t242;
    *(uint8_t*)0x7fff001fedc2 = t243;
    *(uint8_t*)0x7fff001fedc1 = t244;
    *(uint64_t*)0x7fff001fedc0 = v5461;

    // 0x14156a5f7: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5484;

    // 0x14156a608: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5503;

    // 0x14156a638: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0xe4;
    *(uint8_t*)0x7fff001fed6e = 0xd5;
    *(uint8_t*)0x7fff001fed6d = 0xe1;
    *(uint8_t*)0x7fff001fed6c = 0xe0;
    *(uint8_t*)0x7fff001fed6b = 0xeb;
    *(uint8_t*)0x7fff001fed6a = 0x22;
    *(uint8_t*)0x7fff001fed69 = 0x90;
    *(uint64_t*)0x7fff001fed68 = v5570;

    // 0x14156a66b: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x76;
    *(uint8_t*)0x7fff001fed7e = 0xd6;
    *(uint8_t*)0x7fff001fed7d = 0x25;
    *(uint8_t*)0x7fff001fed7c = 0x3d;
    *(uint8_t*)0x7fff001fed7b = 0x62;
    *(uint8_t*)0x7fff001fed7a = 0xba;
    *(uint8_t*)0x7fff001fed79 = 0xda;
    *(uint64_t*)0x7fff001fed78 = v5652;

    // 0x14156a6c0: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5775;

    // 0x14156a6d1: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5793;

    // 0x14156a746: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0xa3;
    *(uint8_t*)0x7fff001fedee = 0xe9;
    *(uint8_t*)0x7fff001feded = 0xcb;
    *(uint8_t*)0x7fff001fedec = 0xf4;
    *(uint8_t*)0x7fff001fedeb = 0xfc;
    *(uint8_t*)0x7fff001fedea = 0x52;
    *(uint8_t*)0x7fff001fede9 = 0xac;
    *(uint64_t*)0x7fff001fede8 = v5962;

    // 0x14156a779: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6042;

    // 0x14156a784: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t245;
    *(uint8_t*)0x7fff001fed8e = t246;
    *(uint8_t*)0x7fff001fed8d = t247;
    *(uint8_t*)0x7fff001fed8c = t248;
    *(uint8_t*)0x7fff001fed8b = t249;
    *(uint8_t*)0x7fff001fed8a = t250;
    *(uint8_t*)0x7fff001fed89 = t251;
    *(uint64_t*)0x7fff001fed88 = v6064;

    // 0x14156a78f: mov eax, r13d
    *(bytes<0>*)<sym> = t252;

    // 0x14156a795: lea r10d, [r12 + r13]
    *(bytes<0>*)<sym> = t252;

    // 0x14156a7a7: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t253;
    *(uint8_t*)0x7fff001fee2e = t254;
    *(uint8_t*)0x7fff001fee2d = t255;
    *(uint8_t*)0x7fff001fee2c = t256;
    *(uint8_t*)0x7fff001fee2b = t257;
    *(uint8_t*)0x7fff001fee2a = t258;
    *(uint8_t*)0x7fff001fee29 = t259;
    *(uint64_t*)0x7fff001fee28 = v6110;

    // 0x14156a7af: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = t260;
    *(uint8_t*)0x7fff001fed86 = t261;
    *(uint8_t*)0x7fff001fed85 = t262;
    *(uint8_t*)0x7fff001fed84 = t263;
    *(uint8_t*)0x7fff001fed83 = t264;
    *(uint8_t*)0x7fff001fed82 = t265;
    *(uint8_t*)0x7fff001fed81 = t266;
    *(uint64_t*)0x7fff001fed80 = v6129;

    // 0x14156a7bb: mov ebx, r13d
    *(bytes<0>*)<sym> = t252;

    // 0x14156a7be: and ebx, edi
    *(bytes<0>*)<sym> = t267;

    // 0x14156a7c0: and ecx, edi
    *(bytes<0>*)<sym> = t268;

    // 0x14156a7d3: mov r9d, esi
    *(bytes<0>*)<sym> = t269;

    // 0x14156a7d6: and r9d, edi
    *(bytes<0>*)<sym> = t270;

    // 0x14156a7d9: lea r8d, [r14 + rsi]
    *(bytes<0>*)<sym> = t269;

    // 0x14156a7dd: or esi, r14d
    *(bytes<0>*)<sym> = t269;

    // 0x14156a7e2: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14156a7ea: cmp r10d, ecx
    *(bytes<0>*)<sym> = t271;

    // 0x14156a806: mov qword ptr [rcx + rax], rbx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v6250;

    // 0x14156a810: and ecx, edi
    *(bytes<0>*)<sym> = t272;

    // 0x14156a815: sub r8d, r11d
    *(bytes<0>*)<sym> = t273;

    // 0x14156a818: and edi, r8d
    *(bytes<0>*)<sym> = t274;

    // 0x14156a82d: or ebx, r13d
    *(bytes<0>*)<sym> = t275;

    // 0x14156a832: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14156a83e: test r14d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14156a851: cmp edi, ecx
    *(bytes<0>*)<sym> = t276;

    // 0x14156a86c: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x59;
    *(uint8_t*)0x7fff001fedde = 0x77;
    *(uint8_t*)0x7fff001feddd = 0x46;
    *(uint8_t*)0x7fff001feddc = 0xc2;
    *(uint8_t*)0x7fff001feddb = 0xca;
    *(uint8_t*)0x7fff001fedda = 0x3a;
    *(uint8_t*)0x7fff001fedd9 = 0xb6;
    *(uint64_t*)0x7fff001fedd8 = v6418;

    // 0x14156a874: mov qword ptr [rdi], rdx
    *(uint8_t*)0x7fff001fee47 = 0x59;
    *(uint8_t*)0x7fff001fee46 = 0x77;
    *(uint8_t*)0x7fff001fee45 = 0x46;
    *(uint8_t*)0x7fff001fee44 = 0xc2;
    *(uint8_t*)0x7fff001fee43 = 0xca;
    *(uint8_t*)0x7fff001fee42 = 0x3a;
    *(uint8_t*)0x7fff001fee41 = 0xb6;
    *(uint64_t*)0x7fff001fee40 = v6418;

    // 0x14156a877: mov qword ptr [rdi + 8], r15
    *(uint8_t*)0x7fff001fee4f = t277;
    *(uint8_t*)0x7fff001fee4e = t278;
    *(uint8_t*)0x7fff001fee4d = t279;
    *(uint8_t*)0x7fff001fee4c = t280;
    *(uint8_t*)0x7fff001fee4b = t281;
    *(uint8_t*)0x7fff001fee4a = t282;
    *(uint8_t*)0x7fff001fee49 = t283;
    *(uint64_t*)0x7fff001fee48 = v5869;

    // 0x14156a885: mov qword ptr [rdi + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t284;
    *(uint8_t*)0x7fff001fee76 = t285;
    *(uint8_t*)0x7fff001fee75 = t286;
    *(uint8_t*)0x7fff001fee74 = t287;
    *(uint8_t*)0x7fff001fee73 = t288;
    *(uint8_t*)0x7fff001fee72 = t289;
    *(uint8_t*)0x7fff001fee71 = t290;
    *(uint64_t*)0x7fff001fee70 = v6457;

    // 0x14156a889: add esi, r11d
    *(bytes<0>*)<sym> = t291;

    // 0x14156a88c: neg esi
    *(bytes<0>*)<sym> = t292;

    // 0x14156a890: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = t293;

    // 0x14156a899: and ecx, r11d
    *(bytes<0>*)<sym> = t294;

    // 0x14156a89c: or ecx, eax
    *(bytes<0>*)<sym> = t295;

    // 0x14156a89e: add ecx, ebx
    *(bytes<0>*)<sym> = t296;

    // 0x14156a8a0: add r12d, r13d
    *(bytes<0>*)<sym> = t275;

    // 0x14156a8a6: sub r12d, ecx
    *(bytes<0>*)<sym> = t297;

    // 0x14156a947: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0xf7;
    *(uint8_t*)0x7fff001fee2e = 0xb9;
    *(uint8_t*)0x7fff001fee2d = 0xae;
    *(uint8_t*)0x7fff001fee2c = 0x4d;
    *(uint8_t*)0x7fff001fee2b = 0x13;
    *(uint8_t*)0x7fff001fee2a = 0xa2;
    *(uint8_t*)0x7fff001fee29 = 0x99;
    *(uint64_t*)0x7fff001fee28 = v6693;

    // 0x14156a9c2: mov qword ptr [rdi + 0xe8], r13
    *(uint8_t*)0x7fff001fef2f = t298;
    *(uint8_t*)0x7fff001fef2e = t299;
    *(uint8_t*)0x7fff001fef2d = t300;
    *(uint8_t*)0x7fff001fef2c = t301;
    *(uint8_t*)0x7fff001fef2b = t302;
    *(uint8_t*)0x7fff001fef2a = t303;
    *(uint8_t*)0x7fff001fef29 = t304;
    *(uint64_t*)0x7fff001fef28 = v6840;

    // 0x14156a9df: mov qword ptr [rdi + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6875;

    // 0x14156a9f3: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6910;

    // 0x14156aa30: mov qword ptr [rdi + 0x100], r10
    *(uint8_t*)0x7fff001fef47 = t305;
    *(uint8_t*)0x7fff001fef46 = t306;
    *(uint8_t*)0x7fff001fef45 = t307;
    *(uint8_t*)0x7fff001fef44 = t308;
    *(uint8_t*)0x7fff001fef43 = t309;
    *(uint8_t*)0x7fff001fef42 = t310;
    *(uint8_t*)0x7fff001fef41 = t311;
    *(uint64_t*)0x7fff001fef40 = v6951;

    // 0x14156aae3: mov qword ptr [rdi + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t312;
    *(uint8_t*)0x7fff001fef96 = t313;
    *(uint8_t*)0x7fff001fef95 = t314;
    *(uint8_t*)0x7fff001fef94 = t315;
    *(uint8_t*)0x7fff001fef93 = t316;
    *(uint8_t*)0x7fff001fef92 = t317;
    *(uint8_t*)0x7fff001fef91 = t318;
    *(uint64_t*)0x7fff001fef90 = v7179;

    // 0x14156ab6a: mov qword ptr [rdi + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t319;
    *(uint8_t*)0x7fff001fefb6 = t320;
    *(uint8_t*)0x7fff001fefb5 = t321;
    *(uint8_t*)0x7fff001fefb4 = t322;
    *(uint8_t*)0x7fff001fefb3 = t323;
    *(uint8_t*)0x7fff001fefb2 = t324;
    *(uint8_t*)0x7fff001fefb1 = t325;
    *(uint64_t*)0x7fff001fefb0 = v7351;

    // 0x14156ab93: mov qword ptr [rdi + 0x198], r10
    *(uint64_t*)0x7fff001fefd8 = v7388;

    // 0x14156abd6: mov qword ptr [rdi + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v7453;

    // 0x1403be6e8: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xe6;
    *(uint64_t*)0x7fff001fee38 = 0x1403be6ed;

    // 0x1403be6f5: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xe6;
    *(uint64_t*)0x7fff001feff8 = 0x1403be6f9;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t326;
    *(uint8_t*)0x7fff001feff6 = t327;
    *(uint8_t*)0x7fff001feff5 = t328;
    *(uint8_t*)0x7fff001feff4 = t329;
    *(uint8_t*)0x7fff001feff3 = t330;
    *(uint8_t*)0x7fff001feff2 = t331;
    *(uint8_t*)0x7fff001feff1 = t332;
    *(uint64_t*)0x7fff001feff0 = v7578;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t333;
    *(uint8_t*)0x7fff001fefee = t334;
    *(uint8_t*)0x7fff001fefed = t335;
    *(uint8_t*)0x7fff001fefec = t336;
    *(uint8_t*)0x7fff001fefeb = t337;
    *(uint8_t*)0x7fff001fefea = t338;
    *(uint8_t*)0x7fff001fefe9 = t339;
    *(uint64_t*)0x7fff001fefe8 = v7586;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t340;
    *(uint8_t*)0x7fff001fefe6 = t341;
    *(uint8_t*)0x7fff001fefe5 = t342;
    *(uint8_t*)0x7fff001fefe4 = t343;
    *(uint8_t*)0x7fff001fefe3 = t344;
    *(uint8_t*)0x7fff001fefe2 = t345;
    *(uint8_t*)0x7fff001fefe1 = t346;
    *(uint64_t*)0x7fff001fefe0 = v7618;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t347;
    *(uint8_t*)0x7fff001fefde = t348;
    *(uint8_t*)0x7fff001fefdd = t349;
    *(uint8_t*)0x7fff001fefdc = t350;
    *(uint8_t*)0x7fff001fefdb = t351;
    *(uint8_t*)0x7fff001fefda = t352;
    *(uint8_t*)0x7fff001fefd9 = t353;
    *(uint64_t*)0x7fff001fefd8 = v7616;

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
    *(uint8_t*)0x0 = t354;
    *(uint8_t*)0x0 = t354;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t355;
    *(uint8_t*)0x0 = t355;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t356;
    *(uint8_t*)0x0 = t356;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t357;
    *(uint8_t*)0x0 = t357;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t358;
    *(uint8_t*)0x0 = t358;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t359;
    *(uint8_t*)0x0 = t359;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t360;
    *(uint8_t*)0x0 = t360;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t361;
    *(uint8_t*)0x0 = t361;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t362;
    *(uint8_t*)0x0 = t362;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t363;
    *(uint8_t*)0x0 = t363;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t364;
    *(uint8_t*)0x0 = t364;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t365;
    *(uint8_t*)0x0 = t365;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t366;
    *(uint8_t*)0x0 = t366;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t367;
    *(uint8_t*)0x0 = t367;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t368;
    *(uint8_t*)0x0 = t368;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t369;
    *(uint8_t*)0x0 = t369;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t370;
    *(uint8_t*)0x0 = t370;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t371;
    *(uint8_t*)0x0 = t371;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t372;
    *(uint8_t*)0x0 = t372;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t373;
    *(uint8_t*)0x0 = t373;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t374;
    *(uint8_t*)0x0 = t374;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t375;
    *(uint8_t*)0x0 = t375;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t376;
    *(uint8_t*)0x0 = t376;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t377;
    *(uint8_t*)0x0 = t377;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t378;
    *(uint8_t*)0x0 = t378;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t379;
    *(uint8_t*)0x0 = t379;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t380;
    *(uint8_t*)0x0 = t380;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t381;
    *(uint8_t*)0x0 = t381;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t382;
    *(uint8_t*)0x0 = t382;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t383;
    *(uint8_t*)0x0 = t383;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t384;
    *(uint8_t*)0x0 = t384;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t385;
    *(uint8_t*)0x0 = t385;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t386;
    *(uint8_t*)0x0 = t386;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t387;
    *(uint8_t*)0x0 = t387;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t388;
    *(uint8_t*)0x0 = t388;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t389;
    *(uint8_t*)0x0 = t389;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t390;
    *(uint8_t*)0x0 = t390;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t391;
    *(uint8_t*)0x0 = t391;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t392;
    *(uint8_t*)0x0 = t392;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t393;
    *(uint8_t*)0x0 = t393;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t394;
    *(uint8_t*)0x0 = t394;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t395;
    *(uint8_t*)0x0 = t395;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t396;
    *(uint8_t*)0x0 = t396;
```
