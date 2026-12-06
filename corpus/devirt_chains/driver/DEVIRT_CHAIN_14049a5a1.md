# Devirtualized pseudocode — chain driver_14049a5a1

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14049a5a1` |
| seed | `0xdbccada8b25c88d9` |
| insns_emulated | `4000` |
| expected_insns | `1057` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x843e059925cd96e6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 980 |
| raw mem_writes | 7035 |
| stmts after lifting | 8015 |
| constant-only writes before fold | 7166 |
| constant-only writes after fold  | 7166 |
| byte-stores coalesced | 124 |
| stmts killed by DCE | 6551 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.13 |

## Final register state (meta.final_regs)

```
   rax = 0x843e059925cd8064
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x843e059925cd96e8
```

## CSE common sub-expressions

```
    t1 = (v3349 & v3347)
    t2 = (v3378 >> 0x18)
    t3 = (v3380 & v3347)
    t4 = (v3345 >> 0x30)
    t5 = (v5200 ^ v5196)
    t6 = (v5202 * v5196)
    t7 = (v5213 >> 0x3c)
    t8 = (v5222 >> 0x20)
    t9 = (v5224 >> (zext<64>(extract<7:0>(v5215)) & 0x3f))
   t10 = (v5240 ^ v5238)
   t11 = (v5244 * v5238)
   t12 = (v5255 >> 0x3c)
   t13 = (v5264 >> 0x20)
   t14 = (v5266 >> (zext<64>(extract<7:0>(v5257)) & 0x3f))
   t15 = (v5231 ^ v5209)
   t16 = (v5280 * v5196)
   t17 = (v5273 ^ v5251)
   t18 = (v5291 * v5238)
   t19 = (v5287 ^ v5298)
   t20 = (v5309 + v5302)
   t21 = (v5321 ^ v5319)
   t22 = (v5323 * v5319)
   t23 = (v5334 >> 0x3c)
   t24 = (v5343 >> 0x20)
   t25 = (v5345 >> (zext<64>(extract<7:0>(v5336)) & 0x3f))
   t26 = (v5352 ^ v5330)
   t27 = (v5359 * v5319)
   t28 = (v5366 ^ v5298)
   t29 = (v5377 ^ v5370)
   t30 = (v5388 ^ v5386)
   t31 = (v5390 * v5386)
   t32 = (v5401 >> 0x3c)
   t33 = (v5410 >> 0x20)
   t34 = (v5412 >> (zext<64>(extract<7:0>(v5403)) & 0x3f))
   t35 = (v5419 ^ v5397)
   t36 = (v5426 * v5386)
   t37 = (v5433 ^ v5298)
   t38 = (v5444 ^ v5437)
   t39 = (v5446 | v5379)
   t40 = concat(0x0, ((v5465 == 1) ? 0x1 : 0x0))
   t41 = (v5471 ^ v5469)
   t42 = (v5473 * v5469)
   t43 = (v5484 >> 0x3c)
   t44 = (v5493 >> 0x20)
   t45 = (v5495 >> (zext<64>(extract<7:0>(v5486)) & 0x3f))
   t46 = (v5502 ^ v5480)
   t47 = (v5524 * v5469)
   t48 = (v5531 ^ v5298)
   t49 = concat(0x0, ((v5550 == 1) ? 0x1 : 0x0))
   t50 = zext<?>(v5556)
   t51 = (v5311 * v5557)
   t52 = (v5603 - v5575)
   t53 = (v5613 + v5575)
   t54 = (v5908 - v5659)
   t55 = (v5935 - v5933)
   t56 = -(v5933)
   t57 = (v6052 - v5659)
   t58 = (v6067 - v5966)
   t59 = (v6083 + v6075)
   t60 = (v5945 - v6108)
   t61 = (v6169 + v6121)
   t62 = (v6455 - v5619)
   t63 = (v6507 + v5619)
   t64 = (v6537 - v5659)
   t65 = (v6587 - v5966)
   t66 = (v6603 - v6611)
   t67 = (v6621 + v6613)
   t68 = (v5659 + v3840)
   t69 = (v6639 + v6108)
   t70 = (v6647 + v6611)
   t71 = (v6688 * v6690)
   t72 = (v6692 - v6511)
   t73 = (v6690 - v6511)
   t74 = (v6724 - v6696)
   t75 = (v6805 * v6807)
   t76 = (v6813 * v6807)
   t77 = (v6807 - v6798)
   t78 = (v6830 + v6862)
   t79 = (v6883 * v5557)
   t80 = (v6889 + v6885)
   t81 = (v6862 - v6870)
   t82 = (v6809 + v6923)
   t83 = (v6931 - v6849)
   t84 = (v6885 - v6899)
   t85 = (v6970 + v6962)
   t86 = (v7274 + v7266)
   t87 = (v7266 - v7284)
   t88 = (v7307 + v7299)
   t89 = (v7347 + v7343)
   t90 = (v6788 - v7343)
   t91 = (v7339 - v7343)
   t92 = (v7357 + v7373)
   t93 = (v7349 + v7383)
   t94 = (v7365 - v7383)
   t95 = (v7415 + v7417)
   t96 = (v7419 + 0x1c563)
   t97 = (v7481 - v7474)
   t98 = (v7491 + v7483)
   t99 = (v7501 + v6923)
  t100 = (v7503 - v6798)
  t101 = (v7585 - v7560)
  t102 = (v7601 + v7593)
  t103 = (v7560 + v7474)
  t104 = (v7619 + v7611)
  t105 = (v7621 + v7631)
  t106 = (v7687 & v7689)
  t107 = (v7689 - v7691)
  t108 = -(v7718)
  t109 = (v7718 + v7734)
  t110 = (v7710 - v7734)
  t111 = (v7754 + v7738)
  t112 = (v7815 - v7691)
  t113 = (v7843 + v7691)
  t114 = (v7954 & 0xffffffffffffff00)
  t115 = (v7963 | v7956)
  t116 = (v7972 * v7965)
  t117 = (v7978 * v7965)
  t118 = (v7980 + v7952)
  t119 = (v8001 + v7974)
  t120 = (v6923 + v6830)
  t121 = (v8032 + v6798)
  t122 = (v8044 - v8060)
  t123 = (v8052 + v8060)
  t124 = (v8078 + v8070)
  t125 = (v8080 + v8088)
  t126 = (v8135 - v8128)
  t127 = (v8145 + v8128)
  t128 = (v8151 - v8145)
  t129 = (v8161 + v8169)
  t130 = (v8179 + v8159)
  t131 = (v8253 * v5557)
  t132 = (v8269 + v8261)
  t133 = (v8261 - v8279)
  t134 = (v8283 + v8291)
  t135 = (v8255 + v3905)
  t136 = (v8305 + v6899)
  t137 = (v8321 + v7284)
  t138 = (v8337 + v8279)
  t139 = (v8361 + v8353)
  t140 = (v8363 + v7427)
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
  t225 = extract<63:56>(v3853)
  t226 = extract<55:48>(v3853)
  t227 = extract<47:40>(v3853)
  t228 = extract<39:32>(v3853)
  t229 = extract<31:24>(v3853)
  t230 = extract<23:16>(v3853)
  t231 = extract<15:8>(v3853)
  t232 = extract<63:56>(v3866)
  t233 = extract<55:48>(v3866)
  t234 = extract<47:40>(v3866)
  t235 = extract<39:32>(v3866)
  t236 = extract<31:24>(v3866)
  t237 = extract<23:16>(v3866)
  t238 = extract<15:8>(v3866)
  t239 = extract<63:56>(v3892)
  t240 = extract<55:48>(v3892)
  t241 = extract<47:40>(v3892)
  t242 = extract<39:32>(v3892)
  t243 = extract<31:24>(v3892)
  t244 = extract<23:16>(v3892)
  t245 = extract<15:8>(v3892)
  t246 = extract<63:56>(v3918)
  t247 = extract<55:48>(v3918)
  t248 = extract<47:40>(v3918)
  t249 = extract<39:32>(v3918)
  t250 = extract<31:24>(v3918)
  t251 = extract<23:16>(v3918)
  t252 = extract<15:8>(v3918)
  t253 = extract<63:56>(v3931)
  t254 = extract<55:48>(v3931)
  t255 = extract<47:40>(v3931)
  t256 = extract<39:32>(v3931)
  t257 = extract<31:24>(v3931)
  t258 = extract<23:16>(v3931)
  t259 = extract<15:8>(v3931)
  t260 = extract<63:56>(v3944)
  t261 = extract<55:48>(v3944)
  t262 = extract<47:40>(v3944)
  t263 = extract<39:32>(v3944)
  t264 = extract<31:24>(v3944)
  t265 = extract<23:16>(v3944)
  t266 = extract<15:8>(v3944)
  t267 = extract<63:56>(v3957)
  t268 = extract<55:48>(v3957)
  t269 = extract<47:40>(v3957)
  t270 = extract<39:32>(v3957)
  t271 = extract<31:24>(v3957)
  t272 = extract<23:16>(v3957)
  t273 = extract<15:8>(v3957)
  t274 = extract<63:56>(v3970)
  t275 = extract<55:48>(v3970)
  t276 = extract<47:40>(v3970)
  t277 = extract<39:32>(v3970)
  t278 = extract<31:24>(v3970)
  t279 = extract<23:16>(v3970)
  t280 = extract<15:8>(v3970)
  t281 = (v5535 - v5542)
  t282 = (extract<31:0>(v5554) & extract<31:0>(v5467))
  t283 = extract<63:56>(v5557)
  t284 = extract<55:48>(v5557)
  t285 = extract<47:40>(v5557)
  t286 = extract<39:32>(v5557)
  t287 = extract<31:24>(v5556)
  t288 = extract<23:16>(v5556)
  t289 = extract<15:8>(v5556)
  t290 = extract<63:56>(v6108)
  t291 = extract<55:48>(v6108)
  t292 = extract<47:40>(v6108)
  t293 = extract<39:32>(v6108)
  t294 = extract<31:24>(v6108)
  t295 = extract<23:16>(v6108)
  t296 = extract<15:8>(v6108)
  t297 = extract<63:56>(v6424)
  t298 = extract<55:48>(v6424)
  t299 = extract<47:40>(v6424)
  t300 = extract<39:32>(v6424)
  t301 = extract<31:24>(v6424)
  t302 = extract<23:16>(v6424)
  t303 = extract<15:8>(v6424)
  t304 = extract<63:56>(v6669)
  t305 = extract<55:48>(v6669)
  t306 = extract<47:40>(v6669)
  t307 = extract<39:32>(v6669)
  t308 = extract<31:24>(v6669)
  t309 = extract<23:16>(v6669)
  t310 = extract<15:8>(v6669)
  t311 = extract<63:56>(v6750)
  t312 = extract<55:48>(v6750)
  t313 = extract<47:40>(v6750)
  t314 = extract<39:32>(v6750)
  t315 = extract<31:24>(v6750)
  t316 = extract<23:16>(v6750)
  t317 = extract<15:8>(v6750)
  t318 = extract<63:56>(v6769)
  t319 = extract<55:48>(v6769)
  t320 = extract<47:40>(v6769)
  t321 = extract<39:32>(v6769)
  t322 = extract<31:24>(v6769)
  t323 = extract<23:16>(v6769)
  t324 = extract<15:8>(v6769)
  t325 = extract<63:56>(v6815)
  t326 = extract<55:48>(v6815)
  t327 = extract<47:40>(v6815)
  t328 = extract<39:32>(v6815)
  t329 = extract<31:24>(v6815)
  t330 = extract<23:16>(v6815)
  t331 = extract<15:8>(v6815)
  t332 = extract<63:56>(v6830)
  t333 = extract<55:48>(v6830)
  t334 = extract<47:40>(v6830)
  t335 = extract<39:32>(v6830)
  t336 = extract<31:24>(v6830)
  t337 = extract<23:16>(v6830)
  t338 = extract<15:8>(v6830)
  t339 = extract<63:56>(v6866)
  t340 = extract<55:48>(v6866)
  t341 = extract<47:40>(v6866)
  t342 = extract<39:32>(v6866)
  t343 = extract<31:24>(v6866)
  t344 = extract<23:16>(v6866)
  t345 = extract<15:8>(v6866)
  t346 = extract<63:56>(v6899)
  t347 = extract<55:48>(v6899)
  t348 = extract<47:40>(v6899)
  t349 = extract<39:32>(v6899)
  t350 = extract<31:24>(v6899)
  t351 = extract<23:16>(v6899)
  t352 = extract<15:8>(v6899)
  t353 = extract<63:56>(v7284)
  t354 = extract<55:48>(v7284)
  t355 = extract<47:40>(v7284)
  t356 = extract<39:32>(v7284)
  t357 = extract<31:24>(v7284)
  t358 = extract<23:16>(v7284)
  t359 = extract<15:8>(v7284)
  t360 = extract<63:56>(v7427)
  t361 = extract<55:48>(v7427)
  t362 = extract<47:40>(v7427)
  t363 = extract<39:32>(v7427)
  t364 = extract<31:24>(v7427)
  t365 = extract<23:16>(v7427)
  t366 = extract<15:8>(v7427)
  t367 = extract<63:56>(v7407)
  t368 = extract<55:48>(v7407)
  t369 = extract<47:40>(v7407)
  t370 = extract<39:32>(v7407)
  t371 = extract<31:24>(v7407)
  t372 = extract<23:16>(v7407)
  t373 = extract<15:8>(v7407)
  t374 = extract<63:56>(v7527)
  t375 = extract<55:48>(v7527)
  t376 = extract<47:40>(v7527)
  t377 = extract<39:32>(v7527)
  t378 = extract<31:24>(v7527)
  t379 = extract<23:16>(v7527)
  t380 = extract<15:8>(v7527)
  t381 = extract<63:56>(v7635)
  t382 = extract<55:48>(v7635)
  t383 = extract<47:40>(v7635)
  t384 = extract<39:32>(v7635)
  t385 = extract<31:24>(v7635)
  t386 = extract<23:16>(v7635)
  t387 = extract<15:8>(v7635)
  t388 = extract<63:56>(v7758)
  t389 = extract<55:48>(v7758)
  t390 = extract<47:40>(v7758)
  t391 = extract<39:32>(v7758)
  t392 = extract<31:24>(v7758)
  t393 = extract<23:16>(v7758)
  t394 = extract<15:8>(v7758)
  t395 = extract<63:56>(v7847)
  t396 = extract<55:48>(v7847)
  t397 = extract<47:40>(v7847)
  t398 = extract<39:32>(v7847)
  t399 = extract<31:24>(v7847)
  t400 = extract<23:16>(v7847)
  t401 = extract<15:8>(v7847)
  t402 = extract<63:56>(v8005)
  t403 = extract<55:48>(v8005)
  t404 = extract<47:40>(v8005)
  t405 = extract<39:32>(v8005)
  t406 = extract<31:24>(v8005)
  t407 = extract<23:16>(v8005)
  t408 = extract<15:8>(v8005)
  t409 = extract<63:56>(v8092)
  t410 = extract<55:48>(v8092)
  t411 = extract<47:40>(v8092)
  t412 = extract<39:32>(v8092)
  t413 = extract<31:24>(v8092)
  t414 = extract<23:16>(v8092)
  t415 = extract<15:8>(v8092)
  t416 = extract<63:56>(v8183)
  t417 = extract<55:48>(v8183)
  t418 = extract<47:40>(v8183)
  t419 = extract<39:32>(v8183)
  t420 = extract<31:24>(v8183)
  t421 = extract<23:16>(v8183)
  t422 = extract<15:8>(v8183)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14139d15a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14176bc58: mov rbp, rsp
    rbp = v2770;

    // 0x14176bc62: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x14176bc6a: mov r14, qword ptr [r12 + 0xf0]
    r14 = v2406;

    // 0x14176bc72: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x14176bc99: mov rdx, rcx
    rdx = v2824;

    // 0x14176bcae: mov r10, rcx
    r10 = v2845;

    // 0x14176bcce: mov rax, rcx
    rax = v2877;

    // 0x14176bcd1: or rax, rdx
    rax = v2826;

    // 0x14176bcd4: mov r9, rdx
    r9 = v2826;

    // 0x14176bce8: mov rdx, rcx
    rdx = v2914;

    // 0x14176bcfb: imul rsi, rax
    rsi = v2934;

    // 0x14176bd38: imul rdx, rax
    rdx = v3009;

    // 0x14176bd7e: mov r11, rdx
    r11 = v3104;

    // 0x14176bdd1: add rbx, rsi
    rbx = v3177;

    // 0x14176bdd4: imul rbx, r11
    rbx = v3209;

    // 0x14176bdfc: imul rcx, r10
    rcx = v3259;

    // 0x14176be26: imul rdx, r9
    rdx = v3298;

    // 0x14176be31: mov r9, qword ptr [r12 + 0xf8]
    r9 = v2053;

    // 0x14176be3e: mov r11, r9
    r11 = v3345;

    // 0x14176be41: and r11, rcx
    r11 = t1;

    // 0x14176be44: mov rax, r14
    rax = v2794;

    // 0x14176be4e: mov r15, r9
    r15 = v3345;

    // 0x14176be51: shr r15, 0x18
    r15 = t2;

    // 0x14176be55: and r15, rcx
    r15 = t3;

    // 0x14176be5f: mov rsi, r11
    rsi = v3351;

    // 0x14176be6d: mov r12, r15
    r12 = v3387;

    // 0x14176be74: mov rcx, r12
    rcx = v3427;

    // 0x14176be7b: mov r13, r11
    r13 = v3351;

    // 0x14176be82: mov rdi, r13
    rdi = v3442;

    // 0x14176be89: add rdi, rsi
    rdi = v3410;

    // 0x14176be8c: mov rdx, rdi
    rdx = v3455;

    // 0x14176be8f: add rdi, rcx
    rdi = v3433;

    // 0x14176bed7: shr r9, 0x30
    r9 = t4;

    // 0x14176bedf: mov rax, qword ptr [rbp - 0x30]
    rax = v2794;

    // 0x14176beeb: mov r11, r8
    r11 = v3482;

    // 0x14176bf75: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v2673;

    // 0x14176bf7c: mov rdi, qword ptr [rsi]
    rdi = v2710;

    // 0x14176bf86: mov rdi, qword ptr [rsi + 8]
    rdi = v2048;

    // 0x14176bf8e: mov rdi, qword ptr [rsi + 0x30]
    rdi = v2050;

    // 0x14176bfa1: mov rdi, qword ptr [rsi + 0x88]
    rdi = v2058;

    // 0x14176bfaf: mov rdi, qword ptr [rsi + 0xc0]
    rdi = v2390;

    // 0x14176bfbd: mov r9, qword ptr [rsi + 0xe8]
    r9 = v2051;

    // 0x14176bfcb: mov r9, qword ptr [rsi + 0x100]
    r9 = v2055;

    // 0x14176bfd6: mov r9, qword ptr [rsi + 0x120]
    r9 = v2057;

    // 0x14176bfe4: mov r9, qword ptr [rsi + 0x158]
    r9 = v2059;

    // 0x14176bfef: mov r9, qword ptr [rsi + 0x170]
    r9 = v2049;

    // 0x14176c007: mov r9, qword ptr [rbp - 0x60]
    r9 = v2975;

    // 0x14176c00b: mov r15, qword ptr [rbp - 0x20]
    r15 = v2954;

    // 0x14176c03c: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3029;

    // 0x14176c040: mov rdx, qword ptr [rax + rdx]
    rdx = v3985;

    // 0x14176c085: mov r8, rcx
    r8 = v4147;

    // 0x14176c088: mov r10, r9
    r10 = v3985;

    // 0x14176c098: mov rsi, r9
    rsi = v3985;

    // 0x14176c0a6: imul r8, qword ptr [rbp - 0x18]
    r8 = v4155;

    // 0x14176c0d3: mov r15, rdx
    r15 = v4066;

    // 0x14176c118: or r8, r15
    r8 = v4389;

    // 0x14176c16f: or rax, rsi
    rax = v4550;

    // 0x14176c172: mov r8, rax
    r8 = v4557;

    // 0x14176c181: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2794;

    // 0x14176c185: mov r12, rdx
    r12 = v4579;

    // 0x14176c18b: mov rax, rdx
    rax = v4579;

    // 0x14176c18e: mov r10, rdx
    r10 = v4579;

    // 0x14176c19f: mov rdx, r11
    rdx = v4608;

    // 0x14176c1ad: mov rcx, r15
    rcx = v4621;

    // 0x14176c1bb: add rcx, rsi
    rcx = v4634;

    // 0x14176c1be: mov rdi, rcx
    rdi = v4638;

    // 0x14176c1c1: add rcx, rdx
    rcx = v4614;

    // 0x14176c1c4: mov rdx, r8
    rdx = v4564;

    // 0x14176c1c7: mov r8, qword ptr [rbp - 0x20]
    r8 = v4102;

    // 0x14176c1ce: mov r9, qword ptr [rbp - 0x10]
    r9 = v4202;

    // 0x14176c1d5: imul rdx, qword ptr [rbp - 8]
    rdx = v4670;

    // 0x14176c246: mov rax, r10
    rax = v4592;

    // 0x14176c25d: mov rax, r8
    rax = v4718;

    // 0x14176c308: mov r15, qword ptr [rbp - 0x88]
    r15 = v2826;

    // 0x14176c30f: imul r8, r15
    r8 = v5174;

    // 0x14176c313: add r8, qword ptr [rbp - 0x98]
    r8 = v5184;

    // 0x14176c324: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3892;

    // 0x14176c32b: mov rdi, rsi
    rdi = v5198;

    // 0x14176c32e: xor rdi, rdx
    rdi = t5;

    // 0x14176c331: imul rdi, rdx
    rdi = t6;

    // 0x14176c335: mov rcx, rdi
    rcx = v5209;

    // 0x14176c338: shr rcx, 0x3c
    rcx = t7;

    // 0x14176c33c: mov rax, rdi
    rax = v5209;

    // 0x14176c33f: shr rax, 0x20
    rax = t8;

    // 0x14176c343: shr rax, cl
    rax = t9;

    // 0x14176c350: mov r10, rsi
    r10 = v5198;

    // 0x14176c353: mov r11, rsi
    r11 = v5198;

    // 0x14176c356: xor r10, r9
    r10 = t10;

    // 0x14176c359: imul r10, r9
    r10 = t11;

    // 0x14176c35d: mov rcx, r10
    rcx = v5251;

    // 0x14176c360: shr rcx, 0x3c
    rcx = t12;

    // 0x14176c364: mov rsi, r10
    rsi = v5251;

    // 0x14176c367: shr rsi, 0x20
    rsi = t13;

    // 0x14176c36b: shr rsi, cl
    rsi = t14;

    // 0x14176c36e: xor rax, rdi
    rax = t15;

    // 0x14176c371: imul rax, rdx
    rax = t16;

    // 0x14176c375: xor rsi, r10
    rsi = t17;

    // 0x14176c378: imul rsi, r9
    rsi = t18;

    // 0x14176c37c: xor rax, rsi
    rax = t19;

    // 0x14176c389: add rdx, rax
    rdx = t20;

    // 0x14176c396: mov rdi, r11
    rdi = v5242;

    // 0x14176c399: xor rdi, rax
    rdi = t21;

    // 0x14176c39c: imul rdi, rax
    rdi = t22;

    // 0x14176c3a0: mov rcx, rdi
    rcx = v5330;

    // 0x14176c3a3: shr rcx, 0x3c
    rcx = t23;

    // 0x14176c3a7: mov r9, rdi
    r9 = v5330;

    // 0x14176c3aa: shr r9, 0x20
    r9 = t24;

    // 0x14176c3ae: shr r9, cl
    r9 = t25;

    // 0x14176c3b1: xor r9, rdi
    r9 = t26;

    // 0x14176c3b4: imul r9, rax
    r9 = t27;

    // 0x14176c3b8: xor r9, rsi
    r9 = t28;

    // 0x14176c3c5: xor rdi, r9
    rdi = t29;

    // 0x14176c3d2: mov r9, r11
    r9 = v5242;

    // 0x14176c3d5: xor r9, rax
    r9 = t30;

    // 0x14176c3d8: imul r9, rax
    r9 = t31;

    // 0x14176c3dc: mov rcx, r9
    rcx = v5397;

    // 0x14176c3df: shr rcx, 0x3c
    rcx = t32;

    // 0x14176c3e3: mov r10, r9
    r10 = v5397;

    // 0x14176c3e6: shr r10, 0x20
    r10 = t33;

    // 0x14176c3ea: shr r10, cl
    r10 = t34;

    // 0x14176c3ed: xor r10, r9
    r10 = t35;

    // 0x14176c3f0: imul r10, rax
    r10 = t36;

    // 0x14176c3f4: xor r10, rsi
    r10 = t37;

    // 0x14176c401: xor rcx, r10
    rcx = t38;

    // 0x14176c406: or rcx, rdi
    rcx = t39;

    // 0x14176c409: sete al
    rax = t40;

    // 0x14176c416: mov r9, r11
    r9 = v5242;

    // 0x14176c419: xor r9, rdi
    r9 = t41;

    // 0x14176c41c: imul r9, rdi
    r9 = t42;

    // 0x14176c420: mov rcx, r9
    rcx = v5480;

    // 0x14176c423: shr rcx, 0x3c
    rcx = t43;

    // 0x14176c427: mov r10, r9
    r10 = v5480;

    // 0x14176c42a: shr r10, 0x20
    r10 = t44;

    // 0x14176c42e: shr r10, cl
    r10 = t45;

    // 0x14176c43b: mov r11, qword ptr [rbp - 0x48]
    r11 = v3326;

    // 0x14176c443: xor r10, r9
    r10 = t46;

    // 0x14176c446: imul r10, rdi
    r10 = t47;

    // 0x14176c44a: xor r10, rsi
    r10 = t48;

    // 0x14176c45f: sete cl
    rcx = t49;

    // 0x14176c462: and ecx, eax
    rcx = t50;

    // 0x14176c468: imul rdx, rcx
    rdx = t51;

    // 0x14176c46c: mov r14, qword ptr [rbp - 0x58]
    r14 = v2796;

    // 0x14176c473: mov r10, qword ptr [rbp - 0x18]
    r10 = v3104;

    // 0x14176c488: sub r11, rdx
    r11 = t52;

    // 0x14176c48b: imul r11, rax
    r11 = v5605;

    // 0x14176c499: mov r12, qword ptr [rbp - 0x80]
    r12 = v3879;

    // 0x14176c49d: mov rdi, r12
    rdi = v5619;

    // 0x14176c4a7: mov rcx, rdi
    rcx = v5630;

    // 0x14176c4ae: mov rsi, rdi
    rsi = v5630;

    // 0x14176c4b8: add r11, rdx
    r11 = t53;

    // 0x14176c4cc: mov rdi, r12
    rdi = v5619;

    // 0x14176c4d6: mov rcx, rdi
    rcx = v5689;

    // 0x14176c4dd: mov rax, rdi
    rax = v5689;

    // 0x14176c508: mov r8, r12
    r8 = v5619;

    // 0x14176c512: mov rcx, r8
    rcx = v5756;

    // 0x14176c519: mov rsi, r8
    rsi = v5756;

    // 0x14176c537: mov r8, r12
    r8 = v5619;

    // 0x14176c541: mov rcx, r8
    rcx = v5814;

    // 0x14176c548: mov r9, r8
    r9 = v5814;

    // 0x14176c579: mov rsi, r10
    rsi = v5583;

    // 0x14176c595: sub rbx, r11
    rbx = t54;

    // 0x14176c59c: mov r9, qword ptr [rbp - 8]
    r9 = v2845;

    // 0x14176c5a6: lea rsi, [r11 + rbx]
    rsi = v5659;

    // 0x14176c5b4: sub r13, rsi
    r13 = t55;

    // 0x14176c5b7: neg rsi
    rsi = t56;

    // 0x14176c5c2: imul r13, r8
    r13 = v5937;

    // 0x14176c5d4: mov r10, rcx
    r10 = v5981;

    // 0x14176c5e8: mov r8, r12
    r8 = v5619;

    // 0x14176c5f2: mov rcx, r8
    rcx = v6012;

    // 0x14176c5f9: mov r9, r8
    r9 = v6012;

    // 0x14176c60d: sub r9, r11
    r9 = t57;

    // 0x14176c610: sub r9, rbx
    r9 = v6059;

    // 0x14176c613: sub r9, r13
    r9 = t58;

    // 0x14176c620: add rax, r9
    rax = t59;

    // 0x14176c62b: lea rcx, [rax + r13]
    rcx = v5966;

    // 0x14176c633: sub rsi, rcx
    rsi = t60;

    // 0x14176c640: mov r8, r12
    r8 = v5619;

    // 0x14176c64a: mov rcx, r8
    rcx = v6140;

    // 0x14176c651: mov rdx, r8
    rdx = v6140;

    // 0x14176c665: add rcx, rsi
    rcx = t61;

    // 0x14176c668: mov rdi, rcx
    rdi = v6171;

    // 0x14176c67c: mov rsi, r12
    rsi = v5619;

    // 0x14176c686: mov rcx, rsi
    rcx = v6203;

    // 0x14176c68d: mov r8, rsi
    r8 = v6203;

    // 0x14176c6b8: mov r9, r12
    r9 = v5619;

    // 0x14176c6c2: mov rcx, r9
    rcx = v6270;

    // 0x14176c6c9: mov rsi, r9
    rsi = v6270;

    // 0x14176c6e7: mov r9, r12
    r9 = v5619;

    // 0x14176c6f1: mov rcx, r9
    rcx = v6328;

    // 0x14176c6f8: mov r10, r9
    r10 = v6328;

    // 0x14176c729: mov r10, r15
    r10 = v5182;

    // 0x14176c73a: imul rdi, rsi
    rdi = v6179;

    // 0x14176c74b: mov r9, qword ptr [rbp - 0x40]
    r9 = v3931;

    // 0x14176c74f: sub r9, r12
    r9 = t62;

    // 0x14176c75c: mov r8, r12
    r8 = v5619;

    // 0x14176c766: mov rcx, r8
    rcx = v6476;

    // 0x14176c76d: mov rax, r8
    rax = v6476;

    // 0x14176c777: mov r14, qword ptr [rbp - 0x68]
    r14 = v5585;

    // 0x14176c77b: imul r9, r14
    r9 = v6457;

    // 0x14176c77f: add r9, r12
    r9 = t63;

    // 0x14176c799: imul rcx, qword ptr [rbp - 0x18]
    rcx = v6544;

    // 0x14176c7b5: sub rax, r11
    rax = t64;

    // 0x14176c7b8: sub rax, rbx
    rax = v6579;

    // 0x14176c7bb: sub rax, r13
    rax = t65;

    // 0x14176c7be: sub rax, qword ptr [rbp - 0x78]
    rax = v6595;

    // 0x14176c7c2: mov rdx, qword ptr [rbp - 0x70]
    rdx = v6424;

    // 0x14176c7c6: sub rax, rdx
    rax = t66;

    // 0x14176c7d3: add rcx, rax
    rcx = t67;

    // 0x14176c7d6: add r11, qword ptr [rbp - 0xc0]
    r11 = t68;

    // 0x14176c7dd: add r11, rbx
    r11 = v6631;

    // 0x14176c7e0: add r11, qword ptr [rbp - 8]
    r11 = t69;

    // 0x14176c7e4: add r11, rdx
    r11 = t70;

    // 0x14176c7eb: mov r12, rdi
    r12 = v6519;

    // 0x14176c7ee: add r11, rcx
    r11 = v6655;

    // 0x14176c802: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3853;

    // 0x14176c806: imul rax, rsi
    rax = t71;

    // 0x14176c80a: mov rdx, r9
    rdx = v6511;

    // 0x14176c80d: sub rax, r9
    rax = t72;

    // 0x14176c810: mov r8, qword ptr [rbp - 0x90]
    r8 = v5895;

    // 0x14176c81b: sub rsi, r9
    rsi = t73;

    // 0x14176c828: mov rbx, qword ptr [rbp - 0x58]
    rbx = v2796;

    // 0x14176c833: sub r9, rdx
    r9 = t74;

    // 0x14176c836: add rdx, rax
    rdx = v6696;

    // 0x14176c840: sub rsi, rax
    rsi = v6712;

    // 0x14176c847: sub r9, rax
    r9 = v6742;

    // 0x14176c861: mov rax, qword ptr [rbp - 0x38]
    rax = v3957;

    // 0x14176c865: imul rcx, rax
    rcx = t75;

    // 0x14176c873: imul rsi, rax
    rsi = t76;

    // 0x14176c87b: sub rax, rdx
    rax = t77;

    // 0x14176c882: mov r10, rdx
    r10 = v6798;

    // 0x14176c893: lea rdx, [rax + r15]
    rdx = t78;

    // 0x14176c897: imul rdx, r14
    rdx = v6864;

    // 0x14176c89b: mov r11, rdx
    r11 = v6866;

    // 0x14176c8af: imul rdi, qword ptr [rbp - 0x10]
    rdi = t79;

    // 0x14176c8be: add rax, rdi
    rax = t80;

    // 0x14176c8c1: imul rax, r14
    rax = v6891;

    // 0x14176c8c9: mov rdx, r8
    rdx = v6706;

    // 0x14176c8cc: or r14, r8
    r14 = v6505;

    // 0x14176c8cf: sub r15, r11
    r15 = t81;

    // 0x14176c8d2: add rcx, r15
    rcx = t82;

    // 0x14176c8d5: sub rcx, r10
    rcx = t83;

    // 0x14176c8e0: sub rdi, rax
    rdi = t84;

    // 0x14176c8ed: add r13, rdi
    r13 = t85;

    // 0x14176c8f8: mov rax, qword ptr [rbp - 0xa8]
    rax = v3074;

    // 0x14176c8ff: or rdx, rax
    rdx = v6995;

    // 0x14176c902: mov r8, qword ptr [rbp - 0x50]
    r8 = v3187;

    // 0x14176c90e: or r10, rax
    r10 = v7013;

    // 0x14176c911: mov rax, qword ptr [rbp - 0x30]
    rax = v2794;

    // 0x14176c915: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4102;

    // 0x14176c91c: imul rax, r14
    rax = v7026;

    // 0x14176c931: mov rax, rbx
    rax = v6722;

    // 0x14176c937: sub r11, rsi
    r11 = v7061;

    // 0x14176c960: or r14, rdx
    r14 = v6997;

    // 0x14176c96a: mov rax, r12
    rax = v6667;

    // 0x14176c96d: mov r11, qword ptr [rbp - 0x48]
    r11 = v6411;

    // 0x14176c971: or rax, r11
    rax = v7141;

    // 0x14176c97b: mov rcx, rax
    rcx = v7143;

    // 0x14176c97e: mov r8, qword ptr [rbp - 0x98]
    r8 = v5981;

    // 0x14176c985: or rcx, r8
    rcx = v7161;

    // 0x14176c98f: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5953;

    // 0x14176c993: or r10, rcx
    r10 = v7015;

    // 0x14176c996: or r10, r8
    r10 = v7185;

    // 0x14176c999: or rdx, rcx
    rdx = v7183;

    // 0x14176c99c: or rdx, r8
    rdx = v7199;

    // 0x14176c99f: imul rbx, rcx
    rbx = v7089;

    // 0x14176c9a3: mov rax, qword ptr [rbp - 0x60]
    rax = v2975;

    // 0x14176c9a7: sub rax, rsi
    rax = v7217;

    // 0x14176c9bc: sub rdi, r13
    rdi = v6962;

    // 0x14176c9c9: add rax, rdi
    rax = t86;

    // 0x14176c9cc: imul rax, rcx
    rax = v7276;

    // 0x14176c9d4: sub rdi, rax
    rdi = t87;

    // 0x14176c9e1: add rax, rdi
    rax = t88;

    // 0x14176c9ef: or r8, rcx
    r8 = v7183;

    // 0x14176c9f2: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6769;

    // 0x14176c9f6: mov rax, rcx
    rax = v7339;

    // 0x14176c9f9: imul rax, r8
    rax = v7341;

    // 0x14176c9fd: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v6750;

    // 0x14176ca04: add rsi, rax
    rsi = t89;

    // 0x14176ca07: sub r9, rax
    r9 = t90;

    // 0x14176ca0a: sub rcx, rax
    rcx = t91;

    // 0x14176ca17: add r9, rax
    r9 = t92;

    // 0x14176ca1a: imul r9, r11
    r9 = v7375;

    // 0x14176ca1e: add rsi, r9
    rsi = t93;

    // 0x14176ca21: sub rcx, r9
    rcx = t94;

    // 0x14176ca28: add rcx, rsi
    rcx = v7387;

    // 0x14176ca35: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v6669;

    // 0x14176ca3c: add rax, rsi
    rax = t95;

    // 0x14176ca3f: add rax, 0x1c563
    rax = t96;

    // 0x14176ca49: mov r12, qword ptr [rbp - 0xb8]
    r12 = v2673;

    // 0x14176ca63: mov rsi, qword ptr [rbp - 0x58]
    rsi = v2796;

    // 0x14176ca6a: mov rax, qword ptr [rbp - 0xa0]
    rax = v3866;

    // 0x14176ca71: sub rax, rcx
    rax = t97;

    // 0x14176ca7e: add r9, rax
    r9 = t98;

    // 0x14176ca81: mov rax, qword ptr [rbp - 8]
    rax = v6815;

    // 0x14176ca85: add rax, r15
    rax = t99;

    // 0x14176ca88: sub rax, qword ptr [rbp - 0x40]
    rax = t100;

    // 0x14176ca8c: sub rax, qword ptr [rbp - 0x38]
    rax = v7511;

    // 0x14176ca90: imul rax, r8
    rax = v7519;

    // 0x14176ca98: or r8, r14
    r8 = v7332;

    // 0x14176caa2: imul r9, r8
    r9 = v7493;

    // 0x14176cab3: mov r8, rsi
    r8 = v7472;

    // 0x14176cab6: mov rsi, qword ptr [rbp - 0x130]
    rsi = v2792;

    // 0x14176cac3: sub r13, r9
    r13 = t101;

    // 0x14176cad0: add rax, r13
    rax = t102;

    // 0x14176cad3: add r9, rcx
    r9 = t103;

    // 0x14176cae0: add rcx, r9
    rcx = t104;

    // 0x14176cae3: mov r11, qword ptr [rbp - 0xd0]
    r11 = v7143;

    // 0x14176caea: imul rax, r11
    rax = v7603;

    // 0x14176caee: add rcx, rax
    rcx = t105;

    // 0x14176cb25: mov rcx, r13
    rcx = v7673;

    // 0x14176cb28: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3892;

    // 0x14176cb2f: and rcx, r9
    rcx = t106;

    // 0x14176cb32: sub r9, rcx
    r9 = t107;

    // 0x14176cb39: sub r9, r14
    r9 = v7698;

    // 0x14176cb3c: add r14, rcx
    r14 = v7691;

    // 0x14176cb3f: sub rax, r14
    rax = t108;

    // 0x14176cb42: imul rax, qword ptr [rbp - 0x18]
    rax = v7726;

    // 0x14176cb47: add r14, rax
    r14 = t109;

    // 0x14176cb4a: sub r9, rax
    r9 = t110;

    // 0x14176cb4d: imul r9, qword ptr [rbp - 0xd8]
    r9 = v7746;

    // 0x14176cb55: add r9, r14
    r9 = t111;

    // 0x14176cb60: or r10, r11
    r10 = v7192;

    // 0x14176cb6d: imul rax, r10
    rax = v7784;

    // 0x14176cb7e: imul r9, rsi
    r9 = v7575;

    // 0x14176cb8a: mov rax, qword ptr [rbp - 0x110]
    rax = v3918;

    // 0x14176cb91: sub rax, rcx
    rax = t112;

    // 0x14176cb94: mov rsi, qword ptr [rbp - 0x90]
    rsi = v7103;

    // 0x14176cb9b: or rsi, r11
    rsi = v7629;

    // 0x14176cba1: mov r10, rsi
    r10 = v7827;

    // 0x14176cba4: imul rdx, rax
    rdx = v7817;

    // 0x14176cba8: add rdx, rcx
    rdx = t113;

    // 0x14176cbb3: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7049;

    // 0x14176cbb7: add rcx, rbx
    rcx = v7213;

    // 0x14176cbbe: mov rax, qword ptr [rbp - 0x100]
    rax = v5147;

    // 0x14176cbc8: mov rdx, qword ptr [rbp - 0x60]
    rdx = v7235;

    // 0x14176cbcc: add rcx, rdx
    rcx = v7868;

    // 0x14176cbcf: sub rax, rdx
    rax = v7886;

    // 0x14176cbd2: imul rax, r11
    rax = v7904;

    // 0x14176cbe8: mov rsi, qword ptr [rbp - 0x118]
    rsi = v3944;

    // 0x14176cbef: mov rcx, rsi
    rcx = v7952;

    // 0x14176cbf2: and rcx, 0xffffffffffffff00
    rcx = t114;

    // 0x14176cbfc: or rax, rcx
    rax = t115;

    // 0x14176cc09: imul rcx, rax
    rcx = t116;

    // 0x14176cc17: imul rdx, rax
    rdx = t117;

    // 0x14176cc1b: add rdx, rsi
    rdx = t118;

    // 0x14176cc1e: mov rax, qword ptr [rbp - 0xc8]
    rax = v7163;

    // 0x14176cc25: or rax, r10
    rax = v7841;

    // 0x14176cc28: imul rax, rdx
    rax = v7984;

    // 0x14176cc2c: add rax, rcx
    rax = t119;

    // 0x14176cc37: add r15, qword ptr [rbp - 0x70]
    r15 = t120;

    // 0x14176cc3b: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v6866;

    // 0x14176cc42: add rcx, qword ptr [rbp - 0x40]
    rcx = t121;

    // 0x14176cc46: mov rax, qword ptr [rbp - 0x38]
    rax = v6947;

    // 0x14176cc4a: sub r15, rax
    r15 = v8024;

    // 0x14176cc4d: add rcx, rax
    rcx = v8034;

    // 0x14176cc50: mov rax, qword ptr [rbp - 8]
    rax = v7527;

    // 0x14176cc54: sub r15, rax
    r15 = t122;

    // 0x14176cc57: add rcx, rax
    rcx = t123;

    // 0x14176cc64: add rax, rcx
    rax = t124;

    // 0x14176cc67: imul r15, r11
    r15 = v8062;

    // 0x14176cc6b: add rax, r15
    rax = t125;

    // 0x14176cc84: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3970;

    // 0x14176cc8b: sub rcx, r13
    rcx = t126;

    // 0x14176cc8e: imul rcx, qword ptr [rbp - 0xa0]
    rcx = v8137;

    // 0x14176cc96: mov rdx, qword ptr [rbp - 0x80]
    rdx = v6724;

    // 0x14176cc9d: lea rax, [rcx + r13]
    rax = t127;

    // 0x14176cca1: sub rdx, rcx
    rdx = t128;

    // 0x14176ccae: add rdx, rcx
    rdx = t129;

    // 0x14176ccb1: imul rdx, r11
    rdx = v8171;

    // 0x14176ccb5: add rdx, rax
    rdx = t130;

    // 0x14176ccca: imul rax, qword ptr [rbp - 0x18]
    rax = v8202;

    // 0x14176cce3: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v6667;

    // 0x14176ccea: mov rax, qword ptr [rbp - 0x88]
    rax = v6560;

    // 0x14176ccf5: add rcx, rax
    rcx = v8218;

    // 0x14176cd0a: imul rax, qword ptr [rbp - 0x10]
    rax = t131;

    // 0x14176cd0f: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v7317;

    // 0x14176cd16: sub rdi, rsi
    rdi = v7299;

    // 0x14176cd23: add rcx, rdi
    rcx = t132;

    // 0x14176cd26: imul rcx, qword ptr [rbp - 0x48]
    rcx = v8271;

    // 0x14176cd2b: sub rdi, rcx
    rdi = t133;

    // 0x14176cd38: add rdi, r8
    rdi = t134;

    // 0x14176cd3f: add rax, qword ptr [rbp - 0x120]
    rax = t135;

    // 0x14176cd46: add rax, qword ptr [rbp - 0x78]
    rax = t136;

    // 0x14176cd4a: add rax, qword ptr [rbp - 0x68]
    rax = v8313;

    // 0x14176cd4e: add rax, qword ptr [rbp - 0x50]
    rax = t137;

    // 0x14176cd52: add rax, rsi
    rax = v8329;

    // 0x14176cd55: add rax, rcx
    rax = t138;

    // 0x14176cd58: add rax, rdi
    rax = v8345;

    // 0x14176cd65: add rcx, rax
    rcx = t139;

    // 0x14176cd68: add rcx, qword ptr [rbp - 0x28]
    rcx = t140;

    // 0x14176cd73: pop rbp
    rbp = v2057;

    // 0x14046d0b2: mov rsp, r12
    rsp = v7446;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7407;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7635;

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
    rsi = v7758;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7847;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7916;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8005;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8092;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8183;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14046d0c2: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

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

    // 0x14049a5b8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14139d16b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14139d17c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14176bc57: push rbp
    *(uint8_t*)0x7fff001fee37 = t197;
    *(uint8_t*)0x7fff001fee36 = t198;
    *(uint8_t*)0x7fff001fee35 = t199;
    *(uint8_t*)0x7fff001fee34 = t200;
    *(uint8_t*)0x7fff001fee33 = t201;
    *(uint8_t*)0x7fff001fee32 = t202;
    *(uint8_t*)0x7fff001fee31 = t203;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14176bc93: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x664eacd7f1ce98e;

    // 0x14176bca8: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x30122a52320ca31e;

    // 0x14176bcb1: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v2845;

    // 0x14176bcc1: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x30122a52320ca31d;

    // 0x14176bcc7: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v2877;

    // 0x14176bcd7: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v2826;

    // 0x14176bd05: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v2954;

    // 0x14176bd17: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v2975;

    // 0x14176bd42: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3029;

    // 0x14176bd5f: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x81209a9a50d9da29;

    // 0x14176bd65: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v3074;

    // 0x14176bd78: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x81209a9a50d9da2a;

    // 0x14176bd81: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3104;

    // 0x14176bd9c: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xf0;
    *(uint64_t*)0x7fff001fed00 = v2792;

    // 0x14176bdc9: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3187;

    // 0x14176bde5: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x9e;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x88;
    *(uint8_t*)0x7fff001feddc = 0xec;
    *(uint8_t*)0x7fff001feddb = 0xf0;
    *(uint8_t*)0x7fff001fedda = 0xcb;
    *(uint8_t*)0x7fff001fedd9 = 0xba;
    *(uint64_t*)0x7fff001fedd8 = v2796;

    // 0x14176be2d: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v3326;

    // 0x14176be47: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v2794;

    // 0x14176be66: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2673;

    // 0x14176becd: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14176befd: cmp rsi, rdx
    *(bytes<0>*)<sym> = v3410;

    // 0x14176bf10: cmp r8, rdx
    *(bytes<0>*)<sym> = v3482;

    // 0x14176bf3d: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x1d80118b;

    // 0x14176bf6f: cmp edx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14176bf7f: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x8c;
    *(uint8_t*)0x7fff001fed76 = 0x48;
    *(uint8_t*)0x7fff001fed75 = 0x97;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x7b;
    *(uint8_t*)0x7fff001fed72 = 0xe8;
    *(uint8_t*)0x7fff001fed71 = 0x98;
    *(uint64_t*)0x7fff001fed70 = v3840;

    // 0x14176bf8a: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t225;
    *(uint8_t*)0x7fff001fee0e = t226;
    *(uint8_t*)0x7fff001fee0d = t227;
    *(uint8_t*)0x7fff001fee0c = t228;
    *(uint8_t*)0x7fff001fee0b = t229;
    *(uint8_t*)0x7fff001fee0a = t230;
    *(uint8_t*)0x7fff001fee09 = t231;
    *(uint64_t*)0x7fff001fee08 = v3853;

    // 0x14176bf92: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t232;
    *(uint8_t*)0x7fff001fed96 = t233;
    *(uint8_t*)0x7fff001fed95 = t234;
    *(uint8_t*)0x7fff001fed94 = t235;
    *(uint8_t*)0x7fff001fed93 = t236;
    *(uint8_t*)0x7fff001fed92 = t237;
    *(uint8_t*)0x7fff001fed91 = t238;
    *(uint64_t*)0x7fff001fed90 = v3866;

    // 0x14176bf9d: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v3879;

    // 0x14176bfa8: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t239;
    *(uint8_t*)0x7fff001fed86 = t240;
    *(uint8_t*)0x7fff001fed85 = t241;
    *(uint8_t*)0x7fff001fed84 = t242;
    *(uint8_t*)0x7fff001fed83 = t243;
    *(uint8_t*)0x7fff001fed82 = t244;
    *(uint8_t*)0x7fff001fed81 = t245;
    *(uint64_t*)0x7fff001fed80 = v3892;

    // 0x14176bfb6: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x3d;
    *(uint64_t*)0x7fff001fed10 = v3905;

    // 0x14176bfc4: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = t246;
    *(uint8_t*)0x7fff001fed26 = t247;
    *(uint8_t*)0x7fff001fed25 = t248;
    *(uint8_t*)0x7fff001fed24 = t249;
    *(uint8_t*)0x7fff001fed23 = t250;
    *(uint8_t*)0x7fff001fed22 = t251;
    *(uint8_t*)0x7fff001fed21 = t252;
    *(uint64_t*)0x7fff001fed20 = v3918;

    // 0x14176bfd2: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t253;
    *(uint8_t*)0x7fff001fedf6 = t254;
    *(uint8_t*)0x7fff001fedf5 = t255;
    *(uint8_t*)0x7fff001fedf4 = t256;
    *(uint8_t*)0x7fff001fedf3 = t257;
    *(uint8_t*)0x7fff001fedf2 = t258;
    *(uint8_t*)0x7fff001fedf1 = t259;
    *(uint64_t*)0x7fff001fedf0 = v3931;

    // 0x14176bfdd: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = t260;
    *(uint8_t*)0x7fff001fed1e = t261;
    *(uint8_t*)0x7fff001fed1d = t262;
    *(uint8_t*)0x7fff001fed1c = t263;
    *(uint8_t*)0x7fff001fed1b = t264;
    *(uint8_t*)0x7fff001fed1a = t265;
    *(uint8_t*)0x7fff001fed19 = t266;
    *(uint64_t*)0x7fff001fed18 = v3944;

    // 0x14176bfeb: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = t267;
    *(uint8_t*)0x7fff001fedfe = t268;
    *(uint8_t*)0x7fff001fedfd = t269;
    *(uint8_t*)0x7fff001fedfc = t270;
    *(uint8_t*)0x7fff001fedfb = t271;
    *(uint8_t*)0x7fff001fedfa = t272;
    *(uint8_t*)0x7fff001fedf9 = t273;
    *(uint64_t*)0x7fff001fedf8 = v3957;

    // 0x14176bff6: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = t274;
    *(uint8_t*)0x7fff001fed0e = t275;
    *(uint8_t*)0x7fff001fed0d = t276;
    *(uint8_t*)0x7fff001fed0c = t277;
    *(uint8_t*)0x7fff001fed0b = t278;
    *(uint8_t*)0x7fff001fed0a = t279;
    *(uint8_t*)0x7fff001fed09 = t280;
    *(uint64_t*)0x7fff001fed08 = v3970;

    // 0x14176c00f: mov qword ptr [rsi + r15], r9
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3985;

    // 0x14176c019: test r8d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14176c02c: cmp r11d, eax
    *(bytes<0>*)<sym> = 0xf5dfa43;

    // 0x14176c060: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v4102;

    // 0x14176c0ab: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v4202;

    // 0x14176c0f3: cmp r13d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14176c0ff: cmp ecx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14176c122: cmp r14d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14176c12b: test r11d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14176c14f: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14176c155: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14176c175: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4557;

    // 0x14176c1e0: mov qword ptr [rbp - 0x98], r8
    *(uint64_t*)0x7fff001fed98 = v4690;

    // 0x14176c229: cmp r9d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14176c267: cmp rsi, rdi
    *(bytes<0>*)<sym> = v4634;

    // 0x14176c26e: cmp r8, rdi
    *(bytes<0>*)<sym> = v4718;

    // 0x14176c295: cmp r13d, ecx
    *(bytes<0>*)<sym> = 0x25cd8064;

    // 0x14176c2b5: cmp r14d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14176c2c1: test r8d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14176c2d1: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x10f81664;

    // 0x14176c2fa: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0xa6;
    *(uint8_t*)0x7fff001fed36 = 0x52;
    *(uint8_t*)0x7fff001fed35 = 0x46;
    *(uint8_t*)0x7fff001fed34 = 0x50;
    *(uint8_t*)0x7fff001fed33 = 0xa8;
    *(uint8_t*)0x7fff001fed32 = 0x4d;
    *(uint8_t*)0x7fff001fed31 = 0x6e;
    *(uint64_t*)0x7fff001fed30 = v5147;

    // 0x14176c43f: mov qword ptr [rcx + r11], r8
    *(uint8_t*)0x7fff001ff00f = 0x84;
    *(uint8_t*)0x7fff001ff00e = 0x3e;
    *(uint8_t*)0x7fff001ff00d = 0x5;
    *(uint8_t*)0x7fff001ff00c = 0x99;
    *(uint8_t*)0x7fff001ff00b = 0x25;
    *(uint8_t*)0x7fff001ff00a = 0xcd;
    *(uint8_t*)0x7fff001ff009 = 0x80;
    *(uint64_t*)0x7fff001ff008 = v5188;

    // 0x14176c457: cmp r10, rcx
    *(bytes<0>*)<sym> = t281;

    // 0x14176c462: and ecx, eax
    *(bytes<0>*)<sym> = t282;

    // 0x14176c464: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t283;
    *(uint8_t*)0x7fff001fee26 = t284;
    *(uint8_t*)0x7fff001fee25 = t285;
    *(uint8_t*)0x7fff001fee24 = t286;
    *(uint8_t*)0x7fff001fee23 = t287;
    *(uint8_t*)0x7fff001fee22 = t288;
    *(uint8_t*)0x7fff001fee21 = t289;
    *(uint64_t*)0x7fff001fee20 = v5557;

    // 0x14176c47a: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v5585;

    // 0x14176c584: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v5895;

    // 0x14176c5be: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5953;

    // 0x14176c5d7: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5981;

    // 0x14176c627: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v6093;

    // 0x14176c62f: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t290;
    *(uint8_t*)0x7fff001fee2e = t291;
    *(uint8_t*)0x7fff001fee2d = t292;
    *(uint8_t*)0x7fff001fee2c = t293;
    *(uint8_t*)0x7fff001fee2b = t294;
    *(uint8_t*)0x7fff001fee2a = t295;
    *(uint8_t*)0x7fff001fee29 = t296;
    *(uint64_t*)0x7fff001fee28 = v6108;

    // 0x14176c736: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6411;

    // 0x14176c73e: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t297;
    *(uint8_t*)0x7fff001fedc6 = t298;
    *(uint8_t*)0x7fff001fedc5 = t299;
    *(uint8_t*)0x7fff001fedc4 = t300;
    *(uint8_t*)0x7fff001fedc3 = t301;
    *(uint8_t*)0x7fff001fedc2 = t302;
    *(uint8_t*)0x7fff001fedc1 = t303;
    *(uint64_t*)0x7fff001fedc0 = v6424;

    // 0x14176c7ae: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x41;
    *(uint8_t*)0x7fff001fedae = 0x6b;
    *(uint8_t*)0x7fff001fedad = 0x70;
    *(uint8_t*)0x7fff001fedac = 0x35;
    *(uint8_t*)0x7fff001fedab = 0x1d;
    *(uint8_t*)0x7fff001fedaa = 0xfa;
    *(uint8_t*)0x7fff001feda9 = 0x62;
    *(uint64_t*)0x7fff001feda8 = v6560;

    // 0x14176c7f1: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = t304;
    *(uint8_t*)0x7fff001fed46 = t305;
    *(uint8_t*)0x7fff001fed45 = t306;
    *(uint8_t*)0x7fff001fed44 = t307;
    *(uint8_t*)0x7fff001fed43 = t308;
    *(uint8_t*)0x7fff001fed42 = t309;
    *(uint8_t*)0x7fff001fed41 = t310;
    *(uint64_t*)0x7fff001fed40 = v6669;

    // 0x14176c82f: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x96;
    *(uint8_t*)0x7fff001fedb6 = 0xd6;
    *(uint8_t*)0x7fff001fedb5 = 0x28;
    *(uint8_t*)0x7fff001fedb4 = 0xe0;
    *(uint8_t*)0x7fff001fedb3 = 0x75;
    *(uint8_t*)0x7fff001fedb2 = 0x79;
    *(uint8_t*)0x7fff001fedb1 = 0xac;
    *(uint64_t*)0x7fff001fedb0 = v6724;

    // 0x14176c839: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t311;
    *(uint8_t*)0x7fff001fed56 = t312;
    *(uint8_t*)0x7fff001fed55 = t313;
    *(uint8_t*)0x7fff001fed54 = t314;
    *(uint8_t*)0x7fff001fed53 = t315;
    *(uint8_t*)0x7fff001fed52 = t316;
    *(uint8_t*)0x7fff001fed51 = t317;
    *(uint64_t*)0x7fff001fed50 = v6750;

    // 0x14176c843: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t318;
    *(uint8_t*)0x7fff001fee0e = t319;
    *(uint8_t*)0x7fff001fee0d = t320;
    *(uint8_t*)0x7fff001fee0c = t321;
    *(uint8_t*)0x7fff001fee0b = t322;
    *(uint8_t*)0x7fff001fee0a = t323;
    *(uint8_t*)0x7fff001fee09 = t324;
    *(uint64_t*)0x7fff001fee08 = v6769;

    // 0x14176c877: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t325;
    *(uint8_t*)0x7fff001fee2e = t326;
    *(uint8_t*)0x7fff001fee2d = t327;
    *(uint8_t*)0x7fff001fee2c = t328;
    *(uint8_t*)0x7fff001fee2b = t329;
    *(uint8_t*)0x7fff001fee2a = t330;
    *(uint8_t*)0x7fff001fee29 = t331;
    *(uint64_t*)0x7fff001fee28 = v6815;

    // 0x14176c87e: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t332;
    *(uint8_t*)0x7fff001fedc6 = t333;
    *(uint8_t*)0x7fff001fedc5 = t334;
    *(uint8_t*)0x7fff001fedc4 = t335;
    *(uint8_t*)0x7fff001fedc3 = t336;
    *(uint8_t*)0x7fff001fedc2 = t337;
    *(uint8_t*)0x7fff001fedc1 = t338;
    *(uint64_t*)0x7fff001fedc0 = v6830;

    // 0x14176c885: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0xe8;
    *(uint8_t*)0x7fff001fedf6 = 0x58;
    *(uint8_t*)0x7fff001fedf5 = 0xb8;
    *(uint8_t*)0x7fff001fedf4 = 0xbf;
    *(uint8_t*)0x7fff001fedf3 = 0x72;
    *(uint8_t*)0x7fff001fedf2 = 0xc3;
    *(uint8_t*)0x7fff001fedf1 = 0xeb;
    *(uint64_t*)0x7fff001fedf0 = v6798;

    // 0x14176c89e: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t339;
    *(uint8_t*)0x7fff001fed3e = t340;
    *(uint8_t*)0x7fff001fed3d = t341;
    *(uint8_t*)0x7fff001fed3c = t342;
    *(uint8_t*)0x7fff001fed3b = t343;
    *(uint8_t*)0x7fff001fed3a = t344;
    *(uint8_t*)0x7fff001fed39 = t345;
    *(uint64_t*)0x7fff001fed38 = v6866;

    // 0x14176c8c5: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t346;
    *(uint8_t*)0x7fff001fedbe = t347;
    *(uint8_t*)0x7fff001fedbd = t348;
    *(uint8_t*)0x7fff001fedbc = t349;
    *(uint8_t*)0x7fff001fedbb = t350;
    *(uint8_t*)0x7fff001fedba = t351;
    *(uint8_t*)0x7fff001fedb9 = t352;
    *(uint64_t*)0x7fff001fedb8 = v6899;

    // 0x14176c8dc: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6947;

    // 0x14176c8f4: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6980;

    // 0x14176c920: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x22;
    *(uint8_t*)0x7fff001fee06 = 0x14;
    *(uint8_t*)0x7fff001fee05 = 0x40;
    *(uint8_t*)0x7fff001fee04 = 0xb7;
    *(uint8_t*)0x7fff001fee03 = 0x82;
    *(uint8_t*)0x7fff001fee02 = 0x7f;
    *(uint8_t*)0x7fff001fee01 = 0xee;
    *(uint64_t*)0x7fff001fee00 = v7034;

    // 0x14176c93a: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7049;

    // 0x14176c959: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7103;

    // 0x14176c963: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v6667;

    // 0x14176c974: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v7143;

    // 0x14176c988: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v7165;

    // 0x14176c9b1: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7235;

    // 0x14176c9b5: or qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v7163;

    // 0x14176c9d0: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t353;
    *(uint8_t*)0x7fff001fede6 = t354;
    *(uint8_t*)0x7fff001fede5 = t355;
    *(uint8_t*)0x7fff001fede4 = t356;
    *(uint8_t*)0x7fff001fede3 = t357;
    *(uint8_t*)0x7fff001fede2 = t358;
    *(uint8_t*)0x7fff001fede1 = t359;
    *(uint64_t*)0x7fff001fede0 = v7284;

    // 0x14176c9e8: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7317;

    // 0x14176ca45: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t360;
    *(uint8_t*)0x7fff001fee0e = t361;
    *(uint8_t*)0x7fff001fee0d = t362;
    *(uint8_t*)0x7fff001fee0c = t363;
    *(uint8_t*)0x7fff001fee0b = t364;
    *(uint8_t*)0x7fff001fee0a = t365;
    *(uint8_t*)0x7fff001fee09 = t366;
    *(uint64_t*)0x7fff001fee08 = v7427;

    // 0x14176ca50: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t360;
    *(uint8_t*)0x7fff001fee46 = t361;
    *(uint8_t*)0x7fff001fee45 = t362;
    *(uint8_t*)0x7fff001fee44 = t363;
    *(uint8_t*)0x7fff001fee43 = t364;
    *(uint8_t*)0x7fff001fee42 = t365;
    *(uint8_t*)0x7fff001fee41 = t366;
    *(uint64_t*)0x7fff001fee40 = v7427;

    // 0x14176ca54: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t367;
    *(uint8_t*)0x7fff001fee4e = t368;
    *(uint8_t*)0x7fff001fee4d = t369;
    *(uint8_t*)0x7fff001fee4c = t370;
    *(uint8_t*)0x7fff001fee4b = t371;
    *(uint8_t*)0x7fff001fee4a = t372;
    *(uint8_t*)0x7fff001fee49 = t373;
    *(uint64_t*)0x7fff001fee48 = v7407;

    // 0x14176ca94: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t374;
    *(uint8_t*)0x7fff001fee2e = t375;
    *(uint8_t*)0x7fff001fee2d = t376;
    *(uint8_t*)0x7fff001fee2c = t377;
    *(uint8_t*)0x7fff001fee2b = t378;
    *(uint8_t*)0x7fff001fee2a = t379;
    *(uint8_t*)0x7fff001fee29 = t380;
    *(uint64_t*)0x7fff001fee28 = v7527;

    // 0x14176ca9b: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7542;

    // 0x14176caf1: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t381;
    *(uint8_t*)0x7fff001fee76 = t382;
    *(uint8_t*)0x7fff001fee75 = t383;
    *(uint8_t*)0x7fff001fee74 = t384;
    *(uint8_t*)0x7fff001fee73 = t385;
    *(uint8_t*)0x7fff001fee72 = t386;
    *(uint8_t*)0x7fff001fee71 = t387;
    *(uint64_t*)0x7fff001fee70 = v7635;

    // 0x14176cb58: mov qword ptr [r12 + 0x88], r9
    *(uint8_t*)0x7fff001feecf = t388;
    *(uint8_t*)0x7fff001feece = t389;
    *(uint8_t*)0x7fff001feecd = t390;
    *(uint8_t*)0x7fff001feecc = t391;
    *(uint8_t*)0x7fff001feecb = t392;
    *(uint8_t*)0x7fff001feeca = t393;
    *(uint8_t*)0x7fff001feec9 = t394;
    *(uint64_t*)0x7fff001feec8 = v7758;

    // 0x14176cb82: mov qword ptr [r12 + 0xa8], r9
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v7800;

    // 0x14176cbab: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t395;
    *(uint8_t*)0x7fff001fef2e = t396;
    *(uint8_t*)0x7fff001fef2d = t397;
    *(uint8_t*)0x7fff001fef2c = t398;
    *(uint8_t*)0x7fff001fef2b = t399;
    *(uint8_t*)0x7fff001fef2a = t400;
    *(uint8_t*)0x7fff001fef29 = t401;
    *(uint64_t*)0x7fff001fef28 = v7847;

    // 0x14176cbd9: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x84;
    *(uint8_t*)0x7fff001fef36 = 0x3e;
    *(uint8_t*)0x7fff001fef35 = 0x5;
    *(uint8_t*)0x7fff001fef34 = 0x99;
    *(uint8_t*)0x7fff001fef33 = 0x25;
    *(uint8_t*)0x7fff001fef32 = 0xcd;
    *(uint8_t*)0x7fff001fef31 = 0x80;
    *(uint64_t*)0x7fff001fef30 = v7916;

    // 0x14176cc2f: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t402;
    *(uint8_t*)0x7fff001fef66 = t403;
    *(uint8_t*)0x7fff001fef65 = t404;
    *(uint8_t*)0x7fff001fef64 = t405;
    *(uint8_t*)0x7fff001fef63 = t406;
    *(uint8_t*)0x7fff001fef62 = t407;
    *(uint8_t*)0x7fff001fef61 = t408;
    *(uint64_t*)0x7fff001fef60 = v8005;

    // 0x14176cc6e: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t409;
    *(uint8_t*)0x7fff001fef9e = t410;
    *(uint8_t*)0x7fff001fef9d = t411;
    *(uint8_t*)0x7fff001fef9c = t412;
    *(uint8_t*)0x7fff001fef9b = t413;
    *(uint8_t*)0x7fff001fef9a = t414;
    *(uint8_t*)0x7fff001fef99 = t415;
    *(uint64_t*)0x7fff001fef98 = v8092;

    // 0x14176ccb8: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t416;
    *(uint8_t*)0x7fff001fefb6 = t417;
    *(uint8_t*)0x7fff001fefb5 = t418;
    *(uint8_t*)0x7fff001fefb4 = t419;
    *(uint8_t*)0x7fff001fefb3 = t420;
    *(uint8_t*)0x7fff001fefb2 = t421;
    *(uint8_t*)0x7fff001fefb1 = t422;
    *(uint64_t*)0x7fff001fefb0 = v8183;

    // 0x14176ccf8: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xd7;
    *(uint8_t*)0x7fff001fefde = 0x8c;
    *(uint8_t*)0x7fff001fefdd = 0x9b;
    *(uint8_t*)0x7fff001fefdc = 0xdf;
    *(uint8_t*)0x7fff001fefdb = 0x76;
    *(uint8_t*)0x7fff001fefda = 0xde;
    *(uint8_t*)0x7fff001fefd9 = 0x84;
    *(uint64_t*)0x7fff001fefd8 = v8234;

    // 0x14046d0b5: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0xd0;
    *(uint64_t*)0x7fff001fee38 = 0x14046d0ba;

    // 0x14046d0c2: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0xd0;
    *(uint64_t*)0x7fff001feff8 = 0x14046d0c6;

    // 0x843e059925cd96e6: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = 0xc8;
```
