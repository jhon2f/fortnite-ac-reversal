# Devirtualized pseudocode — chain driver_140492e85

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140492e85` |
| seed | `0xb6d242a6934db6d9` |
| insns_emulated | `3881` |
| expected_insns | `948` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25c36` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 940 |
| raw mem_writes | 6799 |
| stmts after lifting | 2155 |
| constant-only writes before fold | 1293 |
| constant-only writes after fold  | 1293 |
| byte-stores coalesced | 109 |
| stmts killed by DCE | 700 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.20 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25c38
```

## CSE common sub-expressions

```
    t1 = (v2809 + v2862)
    t2 = (v2927 - v2919)
    t3 = (v2937 + v2929)
    t4 = (v2947 + v2919)
    t5 = (v3694 - v3636)
    t6 = (v3696 + v3685)
    t7 = (v3712 + v3704)
    t8 = (v3692 - v3766)
    t9 = (v3778 + v3768)
   t10 = (v3785 - v3749)
   t11 = (v3801 + v3793)
   t12 = (v3830 + v3768)
   t13 = (v3845 + v3837)
   t14 = (v5309 ^ v5305)
   t15 = (v5311 * v5305)
   t16 = (v5322 >> 0x3c)
   t17 = (v5348 >> 0x12)
   t18 = zext<?>(v5359)
   t19 = (v5352 >> (zext<64>(extract<7:0>(v5324)) & 0x3f))
   t20 = (v5381 ^ v5379)
   t21 = (v5383 * v5379)
   t22 = (v5394 >> 0x3c)
   t23 = (v5403 >> 0x12)
   t24 = zext<?>(v5414)
   t25 = (v5407 >> (zext<64>(extract<7:0>(v5396)) & 0x3f))
   t26 = (v5362 ^ v5318)
   t27 = (v5424 * v5305)
   t28 = (v5417 ^ v5390)
   t29 = (v5435 * v5379)
   t30 = (v5431 ^ v5442)
   t31 = (v5455 ^ v5453)
   t32 = (v5457 * v5453)
   t33 = (v5468 >> 0x3c)
   t34 = (v5477 >> 0x12)
   t35 = zext<?>(v5488)
   t36 = (v5481 >> (zext<64>(extract<7:0>(v5470)) & 0x3f))
   t37 = (v5498 ^ v5446)
   t38 = (v5491 ^ v5464)
   t39 = (v5507 * v5453)
   t40 = (v5514 ^ v5442)
   t41 = (v5525 ^ v5518)
   t42 = (v5527 | v5500)
   t43 = concat(extract<63:8>(v5518), ((v5569 == 1) ? 0x1 : 0x0))
   t44 = concat(extract<63:8>(v5518), 0x0)
   t45 = (v5582 ^ v5580)
   t46 = (v5584 * v5580)
   t47 = (v5595 >> 0x3c)
   t48 = (v5604 >> 0x12)
   t49 = zext<?>(v5615)
   t50 = (v5608 >> (zext<64>(extract<7:0>(v5597)) & 0x3f))
   t51 = (v5618 ^ v5591)
   t52 = (v5625 * v5580)
   t53 = (v5632 ^ v5442)
   t54 = concat(0x0, ((v5651 == 1) ? 0x1 : 0x0))
   t55 = (v5307 ^ v5668)
   t56 = (v5670 * v5668)
   t57 = (v5681 >> 0x3c)
   t58 = (v5690 >> 0x12)
   t59 = zext<?>(v5701)
   t60 = (v5694 >> (zext<64>(extract<7:0>(v5683)) & 0x3f))
   t61 = (v5704 ^ v5677)
   t62 = (v5711 * v5668)
   t63 = (v5718 ^ v5442)
   t64 = (v5722 - v4695)
   t65 = (v5769 + v5761)
   t66 = -(v5889)
   t67 = (v5889 + v5901)
   t68 = (v5924 - v5905)
   t69 = (v5926 + v5915)
   t70 = -(v5905)
   t71 = -(v5967)
   t72 = (v6003 + v5995)
   t73 = (v6063 - v6061)
   t74 = (v6096 & 0xffffffffffffff00)
   t75 = (v6061 + v6073)
   t76 = (v6098 - v6105)
   t77 = (v6113 + v6123)
   t78 = -(v6139)
   t79 = (v6170 - v6121)
   t80 = (v6172 + v6163)
   t81 = (v6204 + v6196)
   t82 = zext<?>(v6261)
   t83 = zext<?>(v6269)
   t84 = zext<?>(v6293)
   t85 = (v6326 >> 0x17)
   t86 = zext<?>(v6335)
   t87 = zext<?>(v6338)
   t88 = concat(0x0, (((~(v6355) & ~(v6359)) == 1) ? 0x1 : 0x0))
   t89 = concat(0x0, (((~(v6372) & ~(v6376)) == 1) ? 0x1 : 0x0))
   t90 = zext<?>(v6380)
   t91 = zext<?>(v6391)
   t92 = zext<?>(v6399)
   t93 = zext<?>(v6408)
   t94 = zext<?>(v6417)
   t95 = (v6409 << 0x17)
   t96 = (v6259 >> 0x2e)
   t97 = zext<?>(v6455)
   t98 = concat(0x0, (((~(v6472) & ~(v6476)) == 1) ? 0x1 : 0x0))
   t99 = zext<?>(v6480)
  t100 = concat(0x0, ((v6501 == 1) ? 0x1 : 0x0))
  t101 = zext<?>(v6505)
  t102 = zext<?>(v6513)
  t103 = concat(0x0, (((~(v6530) & ~(v6534)) == 1) ? 0x1 : 0x0))
  t104 = zext<?>(v6538)
  t105 = zext<?>(v6547)
  t106 = concat(0x0, ((v6568 == 1) ? 0x1 : 0x0))
  t107 = zext<?>(v6572)
  t108 = zext<?>(v6580)
  t109 = zext<?>(v6588)
  t110 = zext<?>(v6597)
  t111 = zext<?>(v6606)
  t112 = zext<?>(v6615)
  t113 = (v6624 & v6432)
  t114 = (v6616 << 0x2e)
  t115 = (v6626 | v6633)
  t116 = (v6672 - v6640)
  t117 = concat(extract<63:8>(v6908), 0x1)
  t118 = -(v7095)
  t119 = (v7107 + v7095)
  t120 = (v7589 * v7587)
  t121 = (v7595 >> 0x20)
  t122 = (v7604 >> 0x3c)
  t123 = (v7597 >> (zext<64>(extract<7:0>(v7606)) & 0x3f))
  t124 = (v7613 ^ v7591)
  t125 = (v7622 * v7587)
  t126 = (v7629 ^ v7583)
  t127 = (v7585 << 0x30)
  t128 = (v7640 | v7479)
  t129 = (v7654 * v7633)
  t130 = -(v7656)
  t131 = (v7672 * v7633)
  t132 = (v7678 ^ v7583)
  t133 = (v7680 ^ v7674)
  t134 = (v7694 * v7633)
  t135 = (v7700 - v7696)
  t136 = extract<63:56>(v2048)
  t137 = extract<55:48>(v2048)
  t138 = extract<47:40>(v2048)
  t139 = extract<39:32>(v2048)
  t140 = extract<31:24>(v2048)
  t141 = extract<23:16>(v2048)
  t142 = extract<15:8>(v2048)
  t143 = extract<63:56>(v2050)
  t144 = extract<55:48>(v2050)
  t145 = extract<47:40>(v2050)
  t146 = extract<39:32>(v2050)
  t147 = extract<31:24>(v2050)
  t148 = extract<23:16>(v2050)
  t149 = extract<15:8>(v2050)
  t150 = extract<63:56>(v2054)
  t151 = extract<55:48>(v2054)
  t152 = extract<47:40>(v2054)
  t153 = extract<39:32>(v2054)
  t154 = extract<31:24>(v2054)
  t155 = extract<23:16>(v2054)
  t156 = extract<15:8>(v2054)
  t157 = extract<63:56>(v2058)
  t158 = extract<55:48>(v2058)
  t159 = extract<47:40>(v2058)
  t160 = extract<39:32>(v2058)
  t161 = extract<31:24>(v2058)
  t162 = extract<23:16>(v2058)
  t163 = extract<15:8>(v2058)
  t164 = extract<63:56>(v2056)
  t165 = extract<55:48>(v2056)
  t166 = extract<47:40>(v2056)
  t167 = extract<39:32>(v2056)
  t168 = extract<31:24>(v2056)
  t169 = extract<23:16>(v2056)
  t170 = extract<15:8>(v2056)
  t171 = extract<63:56>(v2051)
  t172 = extract<55:48>(v2051)
  t173 = extract<47:40>(v2051)
  t174 = extract<39:32>(v2051)
  t175 = extract<31:24>(v2051)
  t176 = extract<23:16>(v2051)
  t177 = extract<15:8>(v2051)
  t178 = extract<63:56>(v2053)
  t179 = extract<55:48>(v2053)
  t180 = extract<47:40>(v2053)
  t181 = extract<39:32>(v2053)
  t182 = extract<31:24>(v2053)
  t183 = extract<23:16>(v2053)
  t184 = extract<15:8>(v2053)
  t185 = extract<63:56>(v2055)
  t186 = extract<55:48>(v2055)
  t187 = extract<47:40>(v2055)
  t188 = extract<39:32>(v2055)
  t189 = extract<31:24>(v2055)
  t190 = extract<23:16>(v2055)
  t191 = extract<15:8>(v2055)
  t192 = extract<63:56>(v2057)
  t193 = extract<55:48>(v2057)
  t194 = extract<47:40>(v2057)
  t195 = extract<39:32>(v2057)
  t196 = extract<31:24>(v2057)
  t197 = extract<23:16>(v2057)
  t198 = extract<15:8>(v2057)
  t199 = extract<63:56>(v2403)
  t200 = extract<55:48>(v2403)
  t201 = extract<47:40>(v2403)
  t202 = extract<39:32>(v2403)
  t203 = extract<31:24>(v2403)
  t204 = extract<23:16>(v2403)
  t205 = extract<15:8>(v2403)
  t206 = extract<63:56>(v2059)
  t207 = extract<55:48>(v2059)
  t208 = extract<47:40>(v2059)
  t209 = extract<39:32>(v2059)
  t210 = extract<31:24>(v2059)
  t211 = extract<23:16>(v2059)
  t212 = extract<15:8>(v2059)
  t213 = extract<63:56>(v2049)
  t214 = extract<55:48>(v2049)
  t215 = extract<47:40>(v2049)
  t216 = extract<39:32>(v2049)
  t217 = extract<31:24>(v2049)
  t218 = extract<23:16>(v2049)
  t219 = extract<15:8>(v2049)
  t220 = extract<63:56>(v2862)
  t221 = extract<55:48>(v2862)
  t222 = extract<47:40>(v2862)
  t223 = extract<39:32>(v2862)
  t224 = extract<31:24>(v2862)
  t225 = extract<23:16>(v2862)
  t226 = extract<15:8>(v2862)
  t227 = extract<63:56>(v3410)
  t228 = extract<55:48>(v3410)
  t229 = extract<47:40>(v3410)
  t230 = extract<39:32>(v3410)
  t231 = extract<31:24>(v3410)
  t232 = extract<23:16>(v3410)
  t233 = extract<15:8>(v3410)
  t234 = extract<63:56>(v3423)
  t235 = extract<55:48>(v3423)
  t236 = extract<47:40>(v3423)
  t237 = extract<39:32>(v3423)
  t238 = extract<31:24>(v3423)
  t239 = extract<23:16>(v3423)
  t240 = extract<15:8>(v3423)
  t241 = extract<63:56>(v3438)
  t242 = extract<55:48>(v3438)
  t243 = extract<47:40>(v3438)
  t244 = extract<39:32>(v3438)
  t245 = extract<31:24>(v3438)
  t246 = extract<23:16>(v3438)
  t247 = extract<15:8>(v3438)
  t248 = extract<63:56>(v3451)
  t249 = extract<55:48>(v3451)
  t250 = extract<47:40>(v3451)
  t251 = extract<39:32>(v3451)
  t252 = extract<31:24>(v3451)
  t253 = extract<23:16>(v3451)
  t254 = extract<15:8>(v3451)
  t255 = extract<63:56>(v3466)
  t256 = extract<55:48>(v3466)
  t257 = extract<47:40>(v3466)
  t258 = extract<39:32>(v3466)
  t259 = extract<31:24>(v3466)
  t260 = extract<23:16>(v3466)
  t261 = extract<15:8>(v3466)
  t262 = extract<63:56>(v3479)
  t263 = extract<55:48>(v3479)
  t264 = extract<47:40>(v3479)
  t265 = extract<39:32>(v3479)
  t266 = extract<31:24>(v3479)
  t267 = extract<23:16>(v3479)
  t268 = extract<15:8>(v3479)
  t269 = extract<63:56>(v3492)
  t270 = extract<55:48>(v3492)
  t271 = extract<47:40>(v3492)
  t272 = extract<39:32>(v3492)
  t273 = extract<31:24>(v3492)
  t274 = extract<23:16>(v3492)
  t275 = extract<15:8>(v3492)
  t276 = extract<63:56>(v3505)
  t277 = extract<55:48>(v3505)
  t278 = extract<47:40>(v3505)
  t279 = extract<39:32>(v3505)
  t280 = extract<31:24>(v3505)
  t281 = extract<23:16>(v3505)
  t282 = extract<15:8>(v3505)
  t283 = extract<31:0>(v5324)
  t284 = extract<31:0>(v5396)
  t285 = extract<31:0>(v5470)
  t286 = extract<31:0>(v5597)
  t287 = (v5636 - v5643)
  t288 = extract<31:0>(v5683)
  t289 = extract<63:56>(v6042)
  t290 = extract<55:48>(v6042)
  t291 = extract<47:40>(v6042)
  t292 = extract<39:32>(v6042)
  t293 = extract<31:24>(v6042)
  t294 = extract<23:16>(v6042)
  t295 = extract<15:8>(v6042)
  t296 = extract<31:0>(v6259)
  t297 = (v6269 & 0x7fffff)
  t298 = extract<31:0>(v6328)
  t299 = -(v6293)
  t300 = (v6335 + extract<31:0>(v6361))
  t301 = (v6380 & 0x7fffff)
  t302 = (v6380 - v6338)
  t303 = (v6399 - extract<31:0>(v6378))
  t304 = (0x7fffff & v6408)
  t305 = extract<31:0>(v6439)
  t306 = -(v6391)
  t307 = (extract<31:0>(v6328) + extract<31:0>(v6361))
  t308 = (v6480 & 0x7fffff)
  t309 = (extract<31:0>(v6503) & extract<31:0>(v6361))
  t310 = (v6505 | extract<31:0>(v6478))
  t311 = (v6417 - v6391)
  t312 = (v6338 + extract<31:0>(v6378))
  t313 = -(v6538)
  t314 = (v6547 & 0x7fffff)
  t315 = (extract<31:0>(v6570) & extract<31:0>(v6378))
  t316 = (v6572 | extract<31:0>(v6536))
  t317 = (v6580 + v6455)
  t318 = (v6597 + v6513)
  t319 = (v6606 - v6588)
  t320 = extract<63:56>(v6908)
  t321 = extract<55:48>(v6908)
  t322 = extract<47:40>(v6908)
  t323 = extract<39:32>(v6908)
  t324 = extract<31:24>(v6908)
  t325 = extract<23:16>(v6908)
  t326 = extract<15:8>(v6908)
  t327 = extract<63:56>(v6247)
  t328 = extract<55:48>(v6247)
  t329 = extract<47:40>(v6247)
  t330 = extract<39:32>(v6247)
  t331 = extract<31:24>(v6247)
  t332 = extract<23:16>(v6247)
  t333 = extract<15:8>(v6247)
  t334 = extract<63:56>(v6711)
  t335 = extract<55:48>(v6711)
  t336 = extract<47:40>(v6711)
  t337 = extract<39:32>(v6711)
  t338 = extract<31:24>(v6711)
  t339 = extract<23:16>(v6711)
  t340 = extract<15:8>(v6711)
  t341 = extract<63:56>(v6995)
  t342 = extract<55:48>(v6995)
  t343 = extract<47:40>(v6995)
  t344 = extract<39:32>(v6995)
  t345 = extract<31:24>(v6995)
  t346 = extract<23:16>(v6995)
  t347 = extract<15:8>(v6995)
  t348 = extract<63:56>(v7111)
  t349 = extract<55:48>(v7111)
  t350 = extract<47:40>(v7111)
  t351 = extract<39:32>(v7111)
  t352 = extract<31:24>(v7111)
  t353 = extract<23:16>(v7111)
  t354 = extract<15:8>(v7111)
  t355 = extract<63:56>(v7461)
  t356 = extract<55:48>(v7461)
  t357 = extract<47:40>(v7461)
  t358 = extract<39:32>(v7461)
  t359 = extract<31:24>(v7461)
  t360 = extract<23:16>(v7461)
  t361 = extract<15:8>(v7461)
  t362 = extract<63:56>(v7469)
  t363 = extract<55:48>(v7469)
  t364 = extract<47:40>(v7469)
  t365 = extract<39:32>(v7469)
  t366 = extract<31:24>(v7469)
  t367 = extract<23:16>(v7469)
  t368 = extract<15:8>(v7469)
  t369 = extract<63:56>(v7501)
  t370 = extract<55:48>(v7501)
  t371 = extract<47:40>(v7501)
  t372 = extract<39:32>(v7501)
  t373 = extract<31:24>(v7501)
  t374 = extract<23:16>(v7501)
  t375 = extract<15:8>(v7501)
  t376 = extract<63:56>(v7499)
  t377 = extract<55:48>(v7499)
  t378 = extract<47:40>(v7499)
  t379 = extract<39:32>(v7499)
  t380 = extract<31:24>(v7499)
  t381 = extract<23:16>(v7499)
  t382 = extract<15:8>(v7499)
  t383 = extract<7:0>(v7647)
  t384 = (0x2 * extract<7:0>(v7647))
  t385 = (0x3 * extract<7:0>(v7647))
  t386 = (0x4 * extract<7:0>(v7647))
  t387 = (0x5 * extract<7:0>(v7647))
  t388 = (0x6 * extract<7:0>(v7647))
  t389 = (0x7 * extract<7:0>(v7647))
  t390 = (0x8 * extract<7:0>(v7647))
  t391 = (0x9 * extract<7:0>(v7647))
  t392 = (0xa * extract<7:0>(v7647))
  t393 = (0xb * extract<7:0>(v7647))
  t394 = (0xc * extract<7:0>(v7647))
  t395 = (0xd * extract<7:0>(v7647))
  t396 = (0xe * extract<7:0>(v7647))
  t397 = (0xf * extract<7:0>(v7647))
  t398 = (0x10 * extract<7:0>(v7647))
  t399 = (0x11 * extract<7:0>(v7647))
  t400 = (0x12 * extract<7:0>(v7647))
  t401 = (0x13 * extract<7:0>(v7647))
  t402 = (0x14 * extract<7:0>(v7647))
  t403 = (0x15 * extract<7:0>(v7647))
  t404 = (0x16 * extract<7:0>(v7647))
  t405 = (0x17 * extract<7:0>(v7647))
  t406 = (0x18 * extract<7:0>(v7647))
  t407 = (0x19 * extract<7:0>(v7647))
  t408 = (0x1a * extract<7:0>(v7647))
  t409 = (0x1b * extract<7:0>(v7647))
  t410 = (0x1c * extract<7:0>(v7647))
  t411 = (0x1d * extract<7:0>(v7647))
  t412 = (0x1e * extract<7:0>(v7647))
  t413 = (0x1f * extract<7:0>(v7647))
  t414 = (0x20 * extract<7:0>(v7647))
  t415 = (0x21 * extract<7:0>(v7647))
  t416 = (0x22 * extract<7:0>(v7647))
  t417 = (0x23 * extract<7:0>(v7647))
  t418 = (0x24 * extract<7:0>(v7647))
  t419 = (0x25 * extract<7:0>(v7647))
  t420 = (0x26 * extract<7:0>(v7647))
  t421 = (0x27 * extract<7:0>(v7647))
  t422 = (0x28 * extract<7:0>(v7647))
  t423 = (0x29 * extract<7:0>(v7647))
  t424 = (0x2a * extract<7:0>(v7647))
  t425 = (0x2b * extract<7:0>(v7647))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142626e57: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140b21c20: mov rbp, rsp
    rbp = v2770;

    // 0x140b21c2a: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x140b21c39: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x140b21c72: mov rdi, rsi
    rdi = v2847;

    // 0x140b21c79: mov r8, qword ptr [r12 + 0x120]
    r8 = v2057;

    // 0x140b21cb2: add rax, r8
    rax = t1;

    // 0x140b21cbc: sub rdx, rax
    rdx = t2;

    // 0x140b21cc9: add r11, rdx
    r11 = t3;

    // 0x140b21ccc: imul r11, rcx
    r11 = v2939;

    // 0x140b21cd0: add r11, rax
    r11 = t4;

    // 0x140b21cfb: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x140b21d17: mov r9, rsi
    r9 = v3020;

    // 0x140b21d1a: xor r9, rdi
    r9 = v3022;

    // 0x140b21d21: mov rdx, r9
    rdx = v3033;

    // 0x140b21d36: mov r12, r9
    r12 = v3033;

    // 0x140b21d50: mov rbx, rsi
    rbx = v3020;

    // 0x140b21d53: xor rbx, r9
    rbx = v3101;

    // 0x140b21d5a: mov rdx, rbx
    rdx = v3112;

    // 0x140b21d61: mov r14, rbx
    r14 = v3112;

    // 0x140b21d9f: mov rbx, rsi
    rbx = v3020;

    // 0x140b21da6: xor rbx, r9
    rbx = v3196;

    // 0x140b21dad: mov rdx, rbx
    rdx = v3218;

    // 0x140b21db4: mov r14, rbx
    r14 = v3218;

    // 0x140b21dea: or rcx, rdi
    rcx = v3176;

    // 0x140b21dfb: xor rsi, rdi
    rsi = v3318;

    // 0x140b21e02: mov rdx, rsi
    rdx = v3327;

    // 0x140b21e09: mov rbx, rsi
    rbx = v3327;

    // 0x140b21e2f: mov rax, qword ptr [rbp - 0x90]
    rax = v2673;

    // 0x140b21e36: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x140b21e40: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x140b21e48: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x140b21e57: mov rcx, qword ptr [rax + 0x50]
    rcx = v2054;

    // 0x140b21e62: mov rcx, qword ptr [rax + 0x88]
    rcx = v2058;

    // 0x140b21e6d: mov rcx, qword ptr [rax + 0xa8]
    rcx = v2315;

    // 0x140b21e74: mov rdx, qword ptr [rax + 0xe8]
    rdx = v2051;

    // 0x140b21e82: mov rdx, qword ptr [rax + 0xf8]
    rdx = v2053;

    // 0x140b21e90: mov rdx, qword ptr [rax + 0x150]
    rdx = v2403;

    // 0x140b21e9e: mov rdx, qword ptr [rax + 0x170]
    rdx = v2049;

    // 0x140b21ee8: imul r10, rax
    r10 = v2999;

    // 0x140b21eec: mov r14, rax
    r14 = v3550;

    // 0x140b21eef: mov rdx, r11
    rdx = v3520;

    // 0x140b21f0c: add rdi, rdx
    rdi = v3616;

    // 0x140b21f1a: mov rdx, r8
    rdx = v3636;

    // 0x140b21f20: sub rdx, rdi
    rdx = v3640;

    // 0x140b21f23: add rdi, rsi
    rdi = v3608;

    // 0x140b21f26: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2847;

    // 0x140b21f43: mov rdi, qword ptr [rbp - 0x80]
    rdi = v2862;

    // 0x140b21f47: mov rsi, rdi
    rsi = v3692;

    // 0x140b21f4a: sub rsi, r8
    rsi = t5;

    // 0x140b21f4d: add rsi, rdx
    rsi = t6;

    // 0x140b21f5a: add rdx, rsi
    rdx = t7;

    // 0x140b21f7b: imul r10, r14
    r10 = v3741;

    // 0x140b21f7f: mov rax, r14
    rax = v3572;

    // 0x140b21f8a: sub rdi, rsi
    rdi = t8;

    // 0x140b21f9a: add r11, rdi
    r11 = t9;

    // 0x140b21f9d: sub r11, r10
    r11 = t10;

    // 0x140b21faa: add rsi, r11
    rsi = t11;

    // 0x140b21fc7: add rdx, rdi
    rdx = t12;

    // 0x140b21fd4: add r14, rdx
    r14 = t13;

    // 0x140b21ff0: add rdi, rsi
    rdi = v3878;

    // 0x140b21ff7: sub r14, rsi
    r14 = v3868;

    // 0x140b21ffd: mov r10, r8
    r10 = v3876;

    // 0x140b2201d: imul rsi, rax
    rsi = v3940;

    // 0x140b22062: mov rax, r10
    rax = v3919;

    // 0x140b22073: add rax, r8
    rax = v4020;

    // 0x140b2207a: sub r11, r8
    r11 = v4028;

    // 0x140b220bf: sub rdx, rsi
    rdx = v4138;

    // 0x140b220d6: add rcx, rsi
    rcx = v4164;

    // 0x140b220f0: mov r13, r9
    r13 = v3436;

    // 0x140b220fa: mov rdx, r13
    rdx = v4201;

    // 0x140b22101: mov r10, r13
    r10 = v4201;

    // 0x140b22117: add rax, rdi
    rax = v4182;

    // 0x140b2212f: mov r8, r9
    r8 = v3436;

    // 0x140b22139: mov rdx, r8
    rdx = v4281;

    // 0x140b22140: mov r13, r8
    r13 = v4281;

    // 0x140b2216f: mov rdx, r9
    rdx = v3436;

    // 0x140b22179: mov rax, rdx
    rax = v4353;

    // 0x140b22180: mov r13, rdx
    r13 = v4353;

    // 0x140b221af: mov rdx, r9
    rdx = v3436;

    // 0x140b221b9: mov rax, rdx
    rax = v4424;

    // 0x140b221c0: mov r13, rdx
    r13 = v4424;

    // 0x140b22208: mov rdx, r9
    rdx = v4517;

    // 0x140b2220f: mov rsi, r9
    rsi = v4517;

    // 0x140b22244: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3020;

    // 0x140b22248: xor rcx, rax
    rcx = v4587;

    // 0x140b2224f: mov rdx, rcx
    rdx = v4598;

    // 0x140b22256: mov rsi, rcx
    rsi = v4598;

    // 0x140b22259: mov r9, rcx
    r9 = v4598;

    // 0x140b2227f: sub rsi, r8
    rsi = v4662;

    // 0x140b2228f: imul r9, qword ptr [rbp - 0x40]
    r9 = v4683;

    // 0x140b22294: add r9, r8
    r9 = v4691;

    // 0x140b222a1: mov r10, qword ptr [rbp - 0x78]
    r10 = v3670;

    // 0x140b222a5: mov rsi, r10
    rsi = v4705;

    // 0x140b222a8: xor rsi, rdi
    rsi = v4703;

    // 0x140b222af: mov rdx, rsi
    rdx = v4716;

    // 0x140b222b6: mov rbx, qword ptr [rbp - 0x38]
    rbx = v2805;

    // 0x140b222c0: mov r8, rsi
    r8 = v4716;

    // 0x140b222da: mov r15, r10
    r15 = v4705;

    // 0x140b222dd: mov r12, r10
    r12 = v4705;

    // 0x140b222e0: xor r15, rsi
    r15 = v4775;

    // 0x140b222e7: mov rdx, r15
    rdx = v4788;

    // 0x140b222ee: mov r10, r15
    r10 = v4788;

    // 0x140b22313: mov rdi, r12
    rdi = v4779;

    // 0x140b22316: xor rdi, rsi
    rdi = v4843;

    // 0x140b2231d: mov rdx, rdi
    rdx = v4854;

    // 0x140b22324: mov r15, rdi
    r15 = v4854;

    // 0x140b22357: mov r8, qword ptr [rbp - 0x50]
    r8 = v2892;

    // 0x140b2238b: mov r15, r12
    r15 = v4779;

    // 0x140b2238e: mov r13, r12
    r13 = v4779;

    // 0x140b22391: xor r15, rdi
    r15 = v4979;

    // 0x140b22398: mov rdx, r15
    rdx = v4992;

    // 0x140b2239f: mov r12, r15
    r12 = v4992;

    // 0x140b223ac: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3884;

    // 0x140b223bb: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4051;

    // 0x140b223bf: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4240;

    // 0x140b223ce: mov rcx, r8
    rcx = v4925;

    // 0x140b223f5: mov r8, rdx
    r8 = v5108;

    // 0x140b22406: mov rdi, r13
    rdi = v4983;

    // 0x140b22409: xor rdi, rsi
    rdi = v5128;

    // 0x140b22410: mov rdx, rdi
    rdx = v5139;

    // 0x140b22417: mov r11, rdi
    r11 = v5139;

    // 0x140b22432: mov rax, r11
    rax = v5183;

    // 0x140b2243f: sub rax, rbx
    rax = v5203;

    // 0x140b22453: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2805;

    // 0x140b22464: lea r12, [rdx + r9]
    r12 = v4695;

    // 0x140b22480: add r12, r10
    r12 = v5268;

    // 0x140b2248d: mov r8, qword ptr [rbp - 0x58]
    r8 = v3451;

    // 0x140b22491: mov rsi, r8
    rsi = v5307;

    // 0x140b22494: xor rsi, r14
    rsi = t14;

    // 0x140b22497: imul rsi, r14
    rsi = t15;

    // 0x140b2249b: mov rdx, rsi
    rdx = v5318;

    // 0x140b2249e: shr rdx, 0x3c
    rdx = t16;

    // 0x140b224a8: mov r13, rsi
    r13 = v5318;

    // 0x140b224ad: shr r13, cl
    r13 = t17;

    // 0x140b224b0: mov ecx, edx
    rcx = t18;

    // 0x140b224b2: shr r13, cl
    r13 = t19;

    // 0x140b224cc: mov rdx, r8
    rdx = v5307;

    // 0x140b224cf: xor rdx, rdi
    rdx = t20;

    // 0x140b224d2: imul rdx, rdi
    rdx = t21;

    // 0x140b224d6: mov rbx, rdx
    rbx = v5390;

    // 0x140b224d9: shr rbx, 0x3c
    rbx = t22;

    // 0x140b224dd: mov r12, rdx
    r12 = v5390;

    // 0x140b224e2: shr r12, cl
    r12 = t23;

    // 0x140b224e5: mov ecx, ebx
    rcx = t24;

    // 0x140b224e7: shr r12, cl
    r12 = t25;

    // 0x140b224ea: xor r13, rsi
    r13 = t26;

    // 0x140b224ed: imul r13, r14
    r13 = t27;

    // 0x140b224f1: xor r12, rdx
    r12 = t28;

    // 0x140b224f4: imul r12, rdi
    r12 = t29;

    // 0x140b224f8: xor r13, r12
    r13 = t30;

    // 0x140b22505: mov rdi, r8
    rdi = v5307;

    // 0x140b22508: xor rdi, rsi
    rdi = t31;

    // 0x140b2250b: imul rdi, rsi
    rdi = t32;

    // 0x140b2250f: mov rdx, rdi
    rdx = v5464;

    // 0x140b22512: shr rdx, 0x3c
    rdx = t33;

    // 0x140b22516: mov rbx, rdi
    rbx = v5464;

    // 0x140b2251b: shr rbx, cl
    rbx = t34;

    // 0x140b2251e: mov ecx, edx
    rcx = t35;

    // 0x140b22520: shr rbx, cl
    rbx = t36;

    // 0x140b2252d: xor rcx, r13
    rcx = t37;

    // 0x140b22530: xor rbx, rdi
    rbx = t38;

    // 0x140b22533: imul rbx, rsi
    rbx = t39;

    // 0x140b22537: xor rbx, r12
    rbx = t40;

    // 0x140b22544: xor rdx, rbx
    rdx = t41;

    // 0x140b22547: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3815;

    // 0x140b2254b: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2847;

    // 0x140b2255a: mov r13, rsi
    r13 = v5545;

    // 0x140b22561: or rdx, rcx
    rdx = t42;

    // 0x140b22564: sete bl
    rbx = t43;

    // 0x140b22567: and bl, dil
    rbx = t44;

    // 0x140b22574: mov rdi, r8
    rdi = v5307;

    // 0x140b22577: xor rdi, rsi
    rdi = t45;

    // 0x140b2257a: imul rdi, rsi
    rdi = t46;

    // 0x140b2257e: mov rdx, rdi
    rdx = v5591;

    // 0x140b22581: shr rdx, 0x3c
    rdx = t47;

    // 0x140b22585: mov r14, rdi
    r14 = v5591;

    // 0x140b2258a: shr r14, cl
    r14 = t48;

    // 0x140b2258d: mov ecx, edx
    rcx = t49;

    // 0x140b2258f: shr r14, cl
    r14 = t50;

    // 0x140b22592: xor r14, rdi
    r14 = t51;

    // 0x140b22595: imul r14, rsi
    r14 = t52;

    // 0x140b22599: xor r14, r12
    r14 = t53;

    // 0x140b225ae: sete dl
    rdx = t54;

    // 0x140b225b6: mov r14, rdx
    r14 = v5659;

    // 0x140b225c3: xor r8, rsi
    r8 = t55;

    // 0x140b225c6: imul r8, rsi
    r8 = t56;

    // 0x140b225ca: mov rdx, r8
    rdx = v5677;

    // 0x140b225cd: shr rdx, 0x3c
    rdx = t57;

    // 0x140b225d1: mov rdi, r8
    rdi = v5677;

    // 0x140b225d6: shr rdi, cl
    rdi = t58;

    // 0x140b225d9: mov ecx, edx
    rcx = t59;

    // 0x140b225db: shr rdi, cl
    rdi = t60;

    // 0x140b225de: xor rdi, r8
    rdi = t61;

    // 0x140b225e1: imul rdi, rsi
    rdi = t62;

    // 0x140b225e5: xor rdi, r12
    rdi = t63;

    // 0x140b225e8: sub rdi, r9
    rdi = t64;

    // 0x140b225eb: sub rdi, qword ptr [rbp - 0xa0]
    rdi = v5729;

    // 0x140b225f2: sub rdi, r11
    rdi = v5737;

    // 0x140b225f5: sub rdi, r10
    rdi = v5745;

    // 0x140b225f8: sub rdi, r15
    rdi = v5753;

    // 0x140b22605: add rax, rdi
    rax = t65;

    // 0x140b2260f: add r9, qword ptr [rbp - 0x18]
    r9 = v5779;

    // 0x140b22613: add r9, r10
    r9 = v5787;

    // 0x140b22616: add r9, r15
    r9 = v5795;

    // 0x140b22626: mov rdx, rcx
    rdx = v5813;

    // 0x140b22629: mov rsi, r14
    rsi = v5666;

    // 0x140b22634: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2805;

    // 0x140b22640: mov rbx, qword ptr [rbp - 0x78]
    rbx = v3670;

    // 0x140b22644: mov r8, rbx
    r8 = v5859;

    // 0x140b2264a: add rdx, rax
    rdx = v5821;

    // 0x140b22651: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3410;

    // 0x140b22655: sub r8, rdx
    r8 = t66;

    // 0x140b22658: mov r14, qword ptr [rbp - 0x40]
    r14 = v3572;

    // 0x140b2265c: imul r8, r14
    r8 = v5891;

    // 0x140b22660: add rdx, r8
    rdx = t67;

    // 0x140b22670: mov r10, qword ptr [rbp - 0x80]
    r10 = v2862;

    // 0x140b22674: mov rcx, r10
    rcx = v5922;

    // 0x140b22677: sub rcx, rdx
    rcx = t68;

    // 0x140b2267a: add rcx, rax
    rcx = t69;

    // 0x140b2267d: mov r12, rbx
    r12 = v5859;

    // 0x140b22680: sub r12, rdx
    r12 = t70;

    // 0x140b22683: mov r11, qword ptr [rbp - 0x20]
    r11 = v4927;

    // 0x140b2268b: mov r9, qword ptr [rbp - 0x10]
    r9 = v5108;

    // 0x140b2268f: or r9, qword ptr [rbp - 0x30]
    r9 = v5280;

    // 0x140b22693: add r8, r12
    r8 = v5901;

    // 0x140b22696: neg r8
    r8 = t71;

    // 0x140b2269d: sub rcx, r12
    rcx = v5934;

    // 0x140b226a0: sub rcx, r8
    rcx = v5987;

    // 0x140b226ad: add rax, rcx
    rax = t72;

    // 0x140b226b0: add r12, rdx
    r12 = v5905;

    // 0x140b226b3: add r12, r8
    r12 = v6013;

    // 0x140b226b6: or rsi, r13
    rsi = v5551;

    // 0x140b226bd: mov r15, rsi
    r15 = v6029;

    // 0x140b226c0: add r12, rax
    r12 = v6021;

    // 0x140b226c7: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3423;

    // 0x140b226ce: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3438;

    // 0x140b226d5: sub rsi, rdx
    rsi = t73;

    // 0x140b226d8: imul rsi, r14
    rsi = v6065;

    // 0x140b226dc: mov rcx, rdi
    rcx = v5840;

    // 0x140b226e5: mov r8, rdx
    r8 = v6061;

    // 0x140b226e8: and r8, 0xffffffffffffff00
    r8 = t74;

    // 0x140b226ef: add rdx, rsi
    rdx = t75;

    // 0x140b226f2: sub r8, rdx
    r8 = t76;

    // 0x140b226f5: mov rdi, rdx
    rdi = v6105;

    // 0x140b226fb: add r8, rax
    r8 = t77;

    // 0x140b22702: mov rax, rsi
    rax = v6073;

    // 0x140b22705: add rax, r8
    rax = v6137;

    // 0x140b22708: neg rax
    rax = t78;

    // 0x140b2270f: mov rdx, rax
    rdx = v6155;

    // 0x140b2271f: mov rsi, r10
    rsi = v5922;

    // 0x140b22722: sub rsi, rdi
    rsi = t79;

    // 0x140b22725: add rsi, rax
    rsi = t80;

    // 0x140b22728: sub rsi, r8
    rsi = v6180;

    // 0x140b2272b: sub rsi, rdx
    rsi = v6188;

    // 0x140b22738: add rax, rsi
    rax = t81;

    // 0x140b2273b: add r8, rdi
    r8 = v6121;

    // 0x140b2273e: add r8, rdx
    r8 = v6214;

    // 0x140b22745: mov r14, r15
    r14 = v6040;

    // 0x140b2274c: add r8, rax
    r8 = v6222;

    // 0x140b2274f: mov rdx, rbx
    rdx = v5859;

    // 0x140b22754: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3479;

    // 0x140b2275b: or eax, ecx
    rax = t82;

    // 0x140b2275d: lea r9d, [rbx + rcx]
    r9 = t83;

    // 0x140b22761: mov esi, r9d
    rsi = t83;

    // 0x140b22772: and esi, r11d
    rsi = t84;

    // 0x140b22778: mov r10, rbx
    r10 = v5859;

    // 0x140b22785: mov r12, rcx
    r12 = v6259;

    // 0x140b22788: shr r12, 0x17
    r12 = t85;

    // 0x140b2278c: lea ebx, [r10 + r12]
    rbx = t86;

    // 0x140b22790: or r10d, r12d
    r10 = t87;

    // 0x140b22798: seta r13b
    r13 = t88;

    // 0x140b227a2: seta r15b
    r15 = t89;

    // 0x140b227a6: add ebx, r13d
    rbx = t90;

    // 0x140b227a9: mov esi, ebx
    rsi = t90;

    // 0x140b227ab: and esi, r11d
    rsi = t91;

    // 0x140b227ae: sub ebx, r10d
    rbx = t92;

    // 0x140b227b1: sub ebx, r15d
    rbx = t93;

    // 0x140b227b4: and r11d, ebx
    r11 = t94;

    // 0x140b227b7: shl rbx, 0x17
    rbx = t95;

    // 0x140b227bb: or r9, rbx
    r9 = v6425;

    // 0x140b227be: shr rcx, 0x2e
    rcx = t96;

    // 0x140b227c8: or edi, ecx
    rdi = t97;

    // 0x140b227ce: seta bl
    rbx = t98;

    // 0x140b227d1: add r12d, r13d
    r12 = t99;

    // 0x140b227dd: sete al
    rax = t100;

    // 0x140b227e0: and eax, r13d
    rax = t101;

    // 0x140b227e3: or eax, ebx
    rax = t102;

    // 0x140b227ea: seta bl
    rbx = t103;

    // 0x140b227ed: add r10d, r15d
    r10 = t104;

    // 0x140b227f0: neg r10d
    r10 = t105;

    // 0x140b227fc: sete sil
    rsi = t106;

    // 0x140b22800: and esi, r15d
    rsi = t107;

    // 0x140b22803: or esi, ebx
    rsi = t108;

    // 0x140b22805: add esi, edi
    rsi = t109;

    // 0x140b22807: add edx, ecx
    rdx = t110;

    // 0x140b22809: add edx, eax
    rdx = t111;

    // 0x140b2280b: sub edx, esi
    rdx = t112;

    // 0x140b22817: and rax, r9
    rax = t113;

    // 0x140b2281a: shl rdx, 0x2e
    rdx = t114;

    // 0x140b2281e: or rax, rdx
    rax = t115;

    // 0x140b22821: mov r15, qword ptr [rbp - 0xd8]
    r15 = v3533;

    // 0x140b22828: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4927;

    // 0x140b2282c: or r15, rdx
    r15 = v6649;

    // 0x140b2282f: or r15, qword ptr [rbp - 0xf8]
    r15 = v3183;

    // 0x140b22836: or r15, qword ptr [rbp - 0xf0]
    r15 = v3289;

    // 0x140b2283d: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v3466;

    // 0x140b22844: sub rdi, rax
    rdi = t116;

    // 0x140b22847: mov rsi, r14
    rsi = v6234;

    // 0x140b2284a: or rsi, qword ptr [rbp - 0x30]
    rsi = v5280;

    // 0x140b2284e: or r15, rsi
    r15 = v6684;

    // 0x140b22851: mov r13, qword ptr [rbp - 0x10]
    r13 = v5108;

    // 0x140b22855: or r15, r13
    r15 = v6698;

    // 0x140b2285c: add r15, rax
    r15 = v6640;

    // 0x140b2286d: mov rbx, qword ptr [rbp - 0x108]
    rbx = v3007;

    // 0x140b22878: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3572;

    // 0x140b2287c: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4633;

    // 0x140b22883: or rdi, rcx
    rdi = v6729;

    // 0x140b22894: mov rax, rdi
    rax = v6740;

    // 0x140b2289b: add rax, r11
    rax = v6725;

    // 0x140b228a6: add r11, qword ptr [rbp - 0xe8]
    r11 = v3520;

    // 0x140b228b1: add r11, rdi
    r11 = v6774;

    // 0x140b228b8: add rax, r11
    rax = v6786;

    // 0x140b228bb: sub rdi, r11
    rdi = v6774;

    // 0x140b228d0: add r9, rdi
    r9 = v6798;

    // 0x140b228d3: add r10, rdi
    r10 = v6798;

    // 0x140b228da: add rax, r9
    rax = v6832;

    // 0x140b228dd: sub r10, r9
    r10 = v6824;

    // 0x140b228e4: add r10, rax
    r10 = v6836;

    // 0x140b228e7: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2805;

    // 0x140b228f7: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5084;

    // 0x140b22902: mov r12, qword ptr [rbp - 0x90]
    r12 = v2673;

    // 0x140b22909: mov r14, qword ptr [rbp - 0x58]
    r14 = v5870;

    // 0x140b22911: mov rdx, qword ptr [rbp - 0x68]
    rdx = v6042;

    // 0x140b2292f: setne dl
    rdx = t117;

    // 0x140b22932: or dl, bl
    rdx = t117;

    // 0x140b22939: or rax, rsi
    rax = v6970;

    // 0x140b22946: imul rsi, rax
    rsi = v6979;

    // 0x140b22957: imul rax, qword ptr [rbp - 0x100]
    rax = v3492;

    // 0x140b22971: mov r11, rcx
    r11 = v6731;

    // 0x140b22982: add rsi, r8
    rsi = v7018;

    // 0x140b22985: mov r10, qword ptr [rbp - 0x40]
    r10 = v3572;

    // 0x140b22989: imul rsi, r10
    rsi = v7020;

    // 0x140b2299d: mov rax, qword ptr [rbp - 0x20]
    rax = v4927;

    // 0x140b229b5: or rax, qword ptr [rbp - 0x18]
    rax = v7081;

    // 0x140b229b9: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3505;

    // 0x140b229c0: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v5027;

    // 0x140b229c7: sub rdx, rcx
    rdx = t118;

    // 0x140b229ca: imul rax, rdx
    rax = v7099;

    // 0x140b229ce: add rax, rcx
    rax = t119;

    // 0x140b229e3: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3397;

    // 0x140b229ff: sub rcx, rax
    rcx = v7154;

    // 0x140b22a0c: add rdx, rax
    rdx = v7164;

    // 0x140b22a0f: mov rbx, qword ptr [rbp - 0x30]
    rbx = v5280;

    // 0x140b22a17: add rdx, rcx
    rdx = v7166;

    // 0x140b22a3d: add rcx, rax
    rcx = v7213;

    // 0x140b22a6b: sub r8, r9
    r8 = v7034;

    // 0x140b22a7f: sub r8, rax
    r8 = v7261;

    // 0x140b22a93: sub r8, rdx
    r8 = v7283;

    // 0x140b22aa8: sub r8, rdi
    r8 = v7305;

    // 0x140b22abd: add rcx, qword ptr [rbp - 0x88]
    rcx = v2792;

    // 0x140b22ac7: add rcx, r9
    rcx = v7357;

    // 0x140b22aca: add rcx, rax
    rcx = v7365;

    // 0x140b22acd: add rcx, rdx
    rcx = v7373;

    // 0x140b22ad0: add rcx, rdi
    rcx = v7381;

    // 0x140b22ad3: add rcx, r10
    rcx = v7389;

    // 0x140b22aed: pop rbp
    rbp = v2057;

    // 0x1403d5d38: mov rsp, r12
    rsp = v6893;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6908;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6247;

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
    r9 = v6711;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6856;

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
    rbx = v6995;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7111;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7455;

    // 0x14014ff7b: mov rax, rcx
    rax = v7449;

    // 0x14014ff88: mov r10, rsi
    r10 = v7583;

    // 0x14014ff8b: imul r10, r8
    r10 = t120;

    // 0x14014ff8f: mov rbx, r10
    rbx = v7591;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t121;

    // 0x14014ff96: mov rcx, r10
    rcx = v7591;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t122;

    // 0x14014ff9d: shr rbx, cl
    rbx = t123;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7505;

    // 0x14014ffa3: xor rbx, r10
    rbx = t124;

    // 0x14014ffa6: imul rbx, r8
    rbx = t125;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t126;

    // 0x14014ffad: shl rax, 0x30
    rax = t127;

    // 0x14014ffb1: or rax, r9
    rax = t128;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t129;

    // 0x14014ffc9: neg rcx
    rcx = t130;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t131;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t132;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t133;

    // 0x14014fff8: imul rdx, rbx
    rdx = t134;

    // 0x140150003: sub r9, rdx
    r9 = t135;

    // 0x140150006: mov rdx, rax
    rdx = v7647;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t136;
    *(uint8_t*)0x7fff001fee4e = t137;
    *(uint8_t*)0x7fff001fee4d = t138;
    *(uint8_t*)0x7fff001fee4c = t139;
    *(uint8_t*)0x7fff001fee4b = t140;
    *(uint8_t*)0x7fff001fee4a = t141;
    *(uint8_t*)0x7fff001fee49 = t142;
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
    *(uint8_t*)0x7fff001fee77 = t143;
    *(uint8_t*)0x7fff001fee76 = t144;
    *(uint8_t*)0x7fff001fee75 = t145;
    *(uint8_t*)0x7fff001fee74 = t146;
    *(uint8_t*)0x7fff001fee73 = t147;
    *(uint8_t*)0x7fff001fee72 = t148;
    *(uint8_t*)0x7fff001fee71 = t149;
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
    *(uint8_t*)0x7fff001fee97 = t150;
    *(uint8_t*)0x7fff001fee96 = t151;
    *(uint8_t*)0x7fff001fee95 = t152;
    *(uint8_t*)0x7fff001fee94 = t153;
    *(uint8_t*)0x7fff001fee93 = t154;
    *(uint8_t*)0x7fff001fee92 = t155;
    *(uint8_t*)0x7fff001fee91 = t156;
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
    *(uint8_t*)0x7fff001feecf = t157;
    *(uint8_t*)0x7fff001feece = t158;
    *(uint8_t*)0x7fff001feecd = t159;
    *(uint8_t*)0x7fff001feecc = t160;
    *(uint8_t*)0x7fff001feecb = t161;
    *(uint8_t*)0x7fff001feeca = t162;
    *(uint8_t*)0x7fff001feec9 = t163;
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
    *(uint8_t*)0x7fff001fee27 = t164;
    *(uint8_t*)0x7fff001fee26 = t165;
    *(uint8_t*)0x7fff001fee25 = t166;
    *(uint8_t*)0x7fff001fee24 = t167;
    *(uint8_t*)0x7fff001fee23 = t168;
    *(uint8_t*)0x7fff001fee22 = t169;
    *(uint8_t*)0x7fff001fee21 = t170;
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
    *(uint8_t*)0x7fff001fef2f = t171;
    *(uint8_t*)0x7fff001fef2e = t172;
    *(uint8_t*)0x7fff001fef2d = t173;
    *(uint8_t*)0x7fff001fef2c = t174;
    *(uint8_t*)0x7fff001fef2b = t175;
    *(uint8_t*)0x7fff001fef2a = t176;
    *(uint8_t*)0x7fff001fef29 = t177;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t178;
    *(uint8_t*)0x7fff001fef3e = t179;
    *(uint8_t*)0x7fff001fef3d = t180;
    *(uint8_t*)0x7fff001fef3c = t181;
    *(uint8_t*)0x7fff001fef3b = t182;
    *(uint8_t*)0x7fff001fef3a = t183;
    *(uint8_t*)0x7fff001fef39 = t184;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t185;
    *(uint8_t*)0x7fff001fef46 = t186;
    *(uint8_t*)0x7fff001fef45 = t187;
    *(uint8_t*)0x7fff001fef44 = t188;
    *(uint8_t*)0x7fff001fef43 = t189;
    *(uint8_t*)0x7fff001fef42 = t190;
    *(uint8_t*)0x7fff001fef41 = t191;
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
    *(uint8_t*)0x7fff001fef67 = t192;
    *(uint8_t*)0x7fff001fef66 = t193;
    *(uint8_t*)0x7fff001fef65 = t194;
    *(uint8_t*)0x7fff001fef64 = t195;
    *(uint8_t*)0x7fff001fef63 = t196;
    *(uint8_t*)0x7fff001fef62 = t197;
    *(uint8_t*)0x7fff001fef61 = t198;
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
    *(uint8_t*)0x7fff001fef97 = t199;
    *(uint8_t*)0x7fff001fef96 = t200;
    *(uint8_t*)0x7fff001fef95 = t201;
    *(uint8_t*)0x7fff001fef94 = t202;
    *(uint8_t*)0x7fff001fef93 = t203;
    *(uint8_t*)0x7fff001fef92 = t204;
    *(uint8_t*)0x7fff001fef91 = t205;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t206;
    *(uint8_t*)0x7fff001fef9e = t207;
    *(uint8_t*)0x7fff001fef9d = t208;
    *(uint8_t*)0x7fff001fef9c = t209;
    *(uint8_t*)0x7fff001fef9b = t210;
    *(uint8_t*)0x7fff001fef9a = t211;
    *(uint8_t*)0x7fff001fef99 = t212;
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
    *(uint8_t*)0x7fff001fefb7 = t213;
    *(uint8_t*)0x7fff001fefb6 = t214;
    *(uint8_t*)0x7fff001fefb5 = t215;
    *(uint8_t*)0x7fff001fefb4 = t216;
    *(uint8_t*)0x7fff001fefb3 = t217;
    *(uint8_t*)0x7fff001fefb2 = t218;
    *(uint8_t*)0x7fff001fefb1 = t219;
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

    // 0x140492e9c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142626e68: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142626e79: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140b21c1f: push rbp
    *(uint8_t*)0x7fff001fee37 = t192;
    *(uint8_t*)0x7fff001fee36 = t193;
    *(uint8_t*)0x7fff001fee35 = t194;
    *(uint8_t*)0x7fff001fee34 = t195;
    *(uint8_t*)0x7fff001fee33 = t196;
    *(uint8_t*)0x7fff001fee32 = t197;
    *(uint8_t*)0x7fff001fee31 = t198;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140b21c32: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x140b21c58: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x64ef9001e1386515;

    // 0x140b21c5b: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x140b21c6b: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x64ef9001e1386516;

    // 0x140b21c75: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2847;

    // 0x140b21c81: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = t220;
    *(uint8_t*)0x7fff001fedb6 = t221;
    *(uint8_t*)0x7fff001fedb5 = t222;
    *(uint8_t*)0x7fff001fedb4 = t223;
    *(uint8_t*)0x7fff001fedb3 = t224;
    *(uint8_t*)0x7fff001fedb2 = t225;
    *(uint8_t*)0x7fff001fedb1 = t226;
    *(uint64_t*)0x7fff001fedb0 = v2862;

    // 0x140b21c92: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xab63b627f62ef21c;

    // 0x140b21ca3: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xab63b627f62ef21b;

    // 0x140b21ca9: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x140b21cda: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v2961;

    // 0x140b21d03: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3007;

    // 0x140b21d2f: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xee;
    *(uint64_t*)0x7fff001feda0 = v2673;

    // 0x140b21d8e: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3183;

    // 0x140b21da2: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3020;

    // 0x140b21de0: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3289;

    // 0x140b21e2c: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b21e39: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x1b;
    *(uint8_t*)0x7fff001fed9e = 0x7f;
    *(uint8_t*)0x7fff001fed9d = 0xcb;
    *(uint8_t*)0x7fff001fed9c = 0xe;
    *(uint8_t*)0x7fff001fed9b = 0x1c;
    *(uint8_t*)0x7fff001fed9a = 0xbb;
    *(uint8_t*)0x7fff001fed99 = 0x84;
    *(uint64_t*)0x7fff001fed98 = v3397;

    // 0x140b21e44: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t227;
    *(uint8_t*)0x7fff001fedce = t228;
    *(uint8_t*)0x7fff001fedcd = t229;
    *(uint8_t*)0x7fff001fedcc = t230;
    *(uint8_t*)0x7fff001fedcb = t231;
    *(uint8_t*)0x7fff001fedca = t232;
    *(uint8_t*)0x7fff001fedc9 = t233;
    *(uint64_t*)0x7fff001fedc8 = v3410;

    // 0x140b21e4c: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t234;
    *(uint8_t*)0x7fff001fed6e = t235;
    *(uint8_t*)0x7fff001fed6d = t236;
    *(uint8_t*)0x7fff001fed6c = t237;
    *(uint8_t*)0x7fff001fed6b = t238;
    *(uint8_t*)0x7fff001fed6a = t239;
    *(uint8_t*)0x7fff001fed69 = t240;
    *(uint64_t*)0x7fff001fed68 = v3423;

    // 0x140b21e5b: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t241;
    *(uint8_t*)0x7fff001fed76 = t242;
    *(uint8_t*)0x7fff001fed75 = t243;
    *(uint8_t*)0x7fff001fed74 = t244;
    *(uint8_t*)0x7fff001fed73 = t245;
    *(uint8_t*)0x7fff001fed72 = t246;
    *(uint8_t*)0x7fff001fed71 = t247;
    *(uint64_t*)0x7fff001fed70 = v3438;

    // 0x140b21e69: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t248;
    *(uint8_t*)0x7fff001fedde = t249;
    *(uint8_t*)0x7fff001feddd = t250;
    *(uint8_t*)0x7fff001feddc = t251;
    *(uint8_t*)0x7fff001feddb = t252;
    *(uint8_t*)0x7fff001fedda = t253;
    *(uint8_t*)0x7fff001fedd9 = t254;
    *(uint64_t*)0x7fff001fedd8 = v3451;

    // 0x140b21e7b: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t255;
    *(uint8_t*)0x7fff001fed56 = t256;
    *(uint8_t*)0x7fff001fed55 = t257;
    *(uint8_t*)0x7fff001fed54 = t258;
    *(uint8_t*)0x7fff001fed53 = t259;
    *(uint8_t*)0x7fff001fed52 = t260;
    *(uint8_t*)0x7fff001fed51 = t261;
    *(uint64_t*)0x7fff001fed50 = v3466;

    // 0x140b21e89: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t262;
    *(uint8_t*)0x7fff001fed66 = t263;
    *(uint8_t*)0x7fff001fed65 = t264;
    *(uint8_t*)0x7fff001fed64 = t265;
    *(uint8_t*)0x7fff001fed63 = t266;
    *(uint8_t*)0x7fff001fed62 = t267;
    *(uint8_t*)0x7fff001fed61 = t268;
    *(uint64_t*)0x7fff001fed60 = v3479;

    // 0x140b21e97: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t269;
    *(uint8_t*)0x7fff001fed36 = t270;
    *(uint8_t*)0x7fff001fed35 = t271;
    *(uint8_t*)0x7fff001fed34 = t272;
    *(uint8_t*)0x7fff001fed33 = t273;
    *(uint8_t*)0x7fff001fed32 = t274;
    *(uint8_t*)0x7fff001fed31 = t275;
    *(uint64_t*)0x7fff001fed30 = v3492;

    // 0x140b21ea5: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t276;
    *(uint8_t*)0x7fff001fed26 = t277;
    *(uint8_t*)0x7fff001fed25 = t278;
    *(uint8_t*)0x7fff001fed24 = t279;
    *(uint8_t*)0x7fff001fed23 = t280;
    *(uint8_t*)0x7fff001fed22 = t281;
    *(uint8_t*)0x7fff001fed21 = t282;
    *(uint64_t*)0x7fff001fed20 = v3505;

    // 0x140b21eba: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3520;

    // 0x140b21ec5: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3533;

    // 0x140b21ef6: cmp rdi, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b21f32: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3670;

    // 0x140b21f82: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3572;

    // 0x140b21fb6: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v3815;

    // 0x140b21ff3: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3884;

    // 0x140b2206b: mov qword ptr [rbp - 0x50], r13
    *(uint64_t*)0x7fff001fede0 = v2892;

    // 0x140b22076: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v4051;

    // 0x140b22097: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = 0x2b;
    *(uint8_t*)0x7fff001fedfe = 0x3c;
    *(uint8_t*)0x7fff001fedfd = 0xeb;
    *(uint8_t*)0x7fff001fedfc = 0xc5;
    *(uint8_t*)0x7fff001fedfb = 0x54;
    *(uint8_t*)0x7fff001fedfa = 0xb0;
    *(uint8_t*)0x7fff001fedf9 = 0x86;
    *(uint64_t*)0x7fff001fedf8 = v2805;

    // 0x140b2211a: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4240;

    // 0x140b22233: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xa8e3130e191906ac;

    // 0x140b2226a: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4633;

    // 0x140b2235e: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4927;

    // 0x140b22376: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0xdf;
    *(uint8_t*)0x7fff001fed8e = 0xaf;
    *(uint8_t*)0x7fff001fed8d = 0xb5;
    *(uint8_t*)0x7fff001fed8c = 0xfd;
    *(uint8_t*)0x7fff001fed8b = 0xef;
    *(uint8_t*)0x7fff001fed8a = 0xf6;
    *(uint8_t*)0x7fff001fed89 = 0xe1;
    *(uint64_t*)0x7fff001fed88 = v4959;

    // 0x140b223b4: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5027;

    // 0x140b223c3: mov qword ptr [r11 + rcx], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v5042;

    // 0x140b223e4: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x7;
    *(uint8_t*)0x7fff001fede6 = 0x50;
    *(uint8_t*)0x7fff001fede5 = 0xad;
    *(uint8_t*)0x7fff001fede4 = 0xca;
    *(uint8_t*)0x7fff001fede3 = 0x9a;
    *(uint8_t*)0x7fff001fede2 = 0x56;
    *(uint8_t*)0x7fff001fede1 = 0x96;
    *(uint64_t*)0x7fff001fede0 = v5084;

    // 0x140b223f8: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5108;

    // 0x140b2242e: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x2b;
    *(uint8_t*)0x7fff001fedd6 = 0x7d;
    *(uint8_t*)0x7fff001fedd5 = 0xf7;
    *(uint8_t*)0x7fff001fedd4 = 0x61;
    *(uint8_t*)0x7fff001fedd3 = 0xa9;
    *(uint8_t*)0x7fff001fedd2 = 0x81;
    *(uint8_t*)0x7fff001fedd1 = 0x68;
    *(uint64_t*)0x7fff001fedd0 = v5183;

    // 0x140b22438: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4955;

    // 0x140b22460: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v5255;

    // 0x140b22478: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5280;

    // 0x140b224b0: mov ecx, edx
    *(bytes<0>*)<sym> = t283;

    // 0x140b224e5: mov ecx, ebx
    *(bytes<0>*)<sym> = t284;

    // 0x140b2251e: mov ecx, edx
    *(bytes<0>*)<sym> = t285;

    // 0x140b2255d: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5545;

    // 0x140b2258d: mov ecx, edx
    *(bytes<0>*)<sym> = t286;

    // 0x140b225a6: cmp r14, rcx
    *(bytes<0>*)<sym> = t287;

    // 0x140b225d9: mov ecx, edx
    *(bytes<0>*)<sym> = t288;

    // 0x140b2262c: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5666;

    // 0x140b2264d: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x90;
    *(uint8_t*)0x7fff001fedde = 0xd2;
    *(uint8_t*)0x7fff001feddd = 0x49;
    *(uint8_t*)0x7fff001feddc = 0x70;
    *(uint8_t*)0x7fff001feddb = 0xf7;
    *(uint8_t*)0x7fff001fedda = 0xe1;
    *(uint8_t*)0x7fff001fedd9 = 0x55;
    *(uint64_t*)0x7fff001fedd8 = v5870;

    // 0x140b226c3: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = t289;
    *(uint8_t*)0x7fff001fedce = t290;
    *(uint8_t*)0x7fff001fedcd = t291;
    *(uint8_t*)0x7fff001fedcc = t292;
    *(uint8_t*)0x7fff001fedcb = t293;
    *(uint8_t*)0x7fff001fedca = t294;
    *(uint8_t*)0x7fff001fedc9 = t295;
    *(uint64_t*)0x7fff001fedc8 = v6042;

    // 0x140b22748: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6040;

    // 0x140b2275b: or eax, ecx
    *(bytes<0>*)<sym> = t296;

    // 0x140b2275d: lea r9d, [rbx + rcx]
    *(bytes<0>*)<sym> = t296;

    // 0x140b22772: and esi, r11d
    *(bytes<0>*)<sym> = t297;

    // 0x140b2278c: lea ebx, [r10 + r12]
    *(bytes<0>*)<sym> = t298;

    // 0x140b22790: or r10d, r12d
    *(bytes<0>*)<sym> = t298;

    // 0x140b22796: cmp edi, esi
    *(bytes<0>*)<sym> = t299;

    // 0x140b2279f: cmp r9d, esi
    *(bytes<0>*)<sym> = t299;

    // 0x140b227a6: add ebx, r13d
    *(bytes<0>*)<sym> = t300;

    // 0x140b227ab: and esi, r11d
    *(bytes<0>*)<sym> = t301;

    // 0x140b227ae: sub ebx, r10d
    *(bytes<0>*)<sym> = t302;

    // 0x140b227b1: sub ebx, r15d
    *(bytes<0>*)<sym> = t303;

    // 0x140b227b4: and r11d, ebx
    *(bytes<0>*)<sym> = t304;

    // 0x140b227c8: or edi, ecx
    *(bytes<0>*)<sym> = t305;

    // 0x140b227cc: cmp eax, esi
    *(bytes<0>*)<sym> = t306;

    // 0x140b227d1: add r12d, r13d
    *(bytes<0>*)<sym> = t307;

    // 0x140b227d6: test r12d, 0x7fffff
    *(bytes<0>*)<sym> = t308;

    // 0x140b227e0: and eax, r13d
    *(bytes<0>*)<sym> = t309;

    // 0x140b227e3: or eax, ebx
    *(bytes<0>*)<sym> = t310;

    // 0x140b227e7: cmp r11d, esi
    *(bytes<0>*)<sym> = t311;

    // 0x140b227ed: add r10d, r15d
    *(bytes<0>*)<sym> = t312;

    // 0x140b227f0: neg r10d
    *(bytes<0>*)<sym> = t313;

    // 0x140b227f5: test r10d, 0x7fffff
    *(bytes<0>*)<sym> = t314;

    // 0x140b22800: and esi, r15d
    *(bytes<0>*)<sym> = t315;

    // 0x140b22803: or esi, ebx
    *(bytes<0>*)<sym> = t316;

    // 0x140b22805: add esi, edi
    *(bytes<0>*)<sym> = t317;

    // 0x140b22807: add edx, ecx
    *(bytes<0>*)<sym> = t305;

    // 0x140b22809: add edx, eax
    *(bytes<0>*)<sym> = t318;

    // 0x140b2280b: sub edx, esi
    *(bytes<0>*)<sym> = t319;

    // 0x140b2290d: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = 0x90;
    *(uint8_t*)0x7fff001fee46 = 0xd2;
    *(uint8_t*)0x7fff001fee45 = 0x49;
    *(uint8_t*)0x7fff001fee44 = 0x70;
    *(uint8_t*)0x7fff001fee43 = 0xf7;
    *(uint8_t*)0x7fff001fee42 = 0xe1;
    *(uint8_t*)0x7fff001fee41 = 0x55;
    *(uint64_t*)0x7fff001fee40 = v6895;

    // 0x140b22915: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t320;
    *(uint8_t*)0x7fff001fee4e = t321;
    *(uint8_t*)0x7fff001fee4d = t322;
    *(uint8_t*)0x7fff001fee4c = t323;
    *(uint8_t*)0x7fff001fee4b = t324;
    *(uint8_t*)0x7fff001fee4a = t325;
    *(uint8_t*)0x7fff001fee49 = t326;
    *(uint64_t*)0x7fff001fee48 = v6908;

    // 0x140b2291a: mov qword ptr [r12 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t327;
    *(uint8_t*)0x7fff001fee76 = t328;
    *(uint8_t*)0x7fff001fee75 = t329;
    *(uint8_t*)0x7fff001fee74 = t330;
    *(uint8_t*)0x7fff001fee73 = t331;
    *(uint8_t*)0x7fff001fee72 = t332;
    *(uint8_t*)0x7fff001fee71 = t333;
    *(uint64_t*)0x7fff001fee70 = v6247;

    // 0x140b2291f: mov qword ptr [r12 + 0xe8], r15
    *(uint8_t*)0x7fff001fef2f = t334;
    *(uint8_t*)0x7fff001fef2e = t335;
    *(uint8_t*)0x7fff001fef2d = t336;
    *(uint8_t*)0x7fff001fef2c = t337;
    *(uint8_t*)0x7fff001fef2b = t338;
    *(uint8_t*)0x7fff001fef2a = t339;
    *(uint8_t*)0x7fff001fef29 = t340;
    *(uint64_t*)0x7fff001fef28 = v6711;

    // 0x140b22927: mov qword ptr [r12 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6856;

    // 0x140b2295f: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t341;
    *(uint8_t*)0x7fff001fef96 = t342;
    *(uint8_t*)0x7fff001fef95 = t343;
    *(uint8_t*)0x7fff001fef94 = t344;
    *(uint8_t*)0x7fff001fef93 = t345;
    *(uint8_t*)0x7fff001fef92 = t346;
    *(uint8_t*)0x7fff001fef91 = t347;
    *(uint64_t*)0x7fff001fef90 = v6995;

    // 0x140b229d1: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t348;
    *(uint8_t*)0x7fff001fefb6 = t349;
    *(uint8_t*)0x7fff001fefb5 = t350;
    *(uint8_t*)0x7fff001fefb4 = t351;
    *(uint8_t*)0x7fff001fefb3 = t352;
    *(uint8_t*)0x7fff001fefb2 = t353;
    *(uint8_t*)0x7fff001fefb1 = t354;
    *(uint64_t*)0x7fff001fefb0 = v7111;

    // 0x140b22a1a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7180;

    // 0x140b22a40: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v7215;

    // 0x140b22a55: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v7236;

    // 0x1403d5d3b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x5d;
    *(uint64_t*)0x7fff001fee38 = 0x1403d5d40;

    // 0x1403d5d48: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x5d;
    *(uint64_t*)0x7fff001feff8 = 0x1403d5d4c;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t355;
    *(uint8_t*)0x7fff001feff6 = t356;
    *(uint8_t*)0x7fff001feff5 = t357;
    *(uint8_t*)0x7fff001feff4 = t358;
    *(uint8_t*)0x7fff001feff3 = t359;
    *(uint8_t*)0x7fff001feff2 = t360;
    *(uint8_t*)0x7fff001feff1 = t361;
    *(uint64_t*)0x7fff001feff0 = v7461;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t362;
    *(uint8_t*)0x7fff001fefee = t363;
    *(uint8_t*)0x7fff001fefed = t364;
    *(uint8_t*)0x7fff001fefec = t365;
    *(uint8_t*)0x7fff001fefeb = t366;
    *(uint8_t*)0x7fff001fefea = t367;
    *(uint8_t*)0x7fff001fefe9 = t368;
    *(uint64_t*)0x7fff001fefe8 = v7469;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t369;
    *(uint8_t*)0x7fff001fefe6 = t370;
    *(uint8_t*)0x7fff001fefe5 = t371;
    *(uint8_t*)0x7fff001fefe4 = t372;
    *(uint8_t*)0x7fff001fefe3 = t373;
    *(uint8_t*)0x7fff001fefe2 = t374;
    *(uint8_t*)0x7fff001fefe1 = t375;
    *(uint64_t*)0x7fff001fefe0 = v7501;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t376;
    *(uint8_t*)0x7fff001fefde = t377;
    *(uint8_t*)0x7fff001fefdd = t378;
    *(uint8_t*)0x7fff001fefdc = t379;
    *(uint8_t*)0x7fff001fefdb = t380;
    *(uint8_t*)0x7fff001fefda = t381;
    *(uint8_t*)0x7fff001fefd9 = t382;
    *(uint64_t*)0x7fff001fefd8 = v7499;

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
    *(uint8_t*)0x0 = t383;
    *(uint8_t*)0x0 = t383;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t384;
    *(uint8_t*)0x0 = t384;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t385;
    *(uint8_t*)0x0 = t385;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t386;
    *(uint8_t*)0x0 = t386;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t387;
    *(uint8_t*)0x0 = t387;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t388;
    *(uint8_t*)0x0 = t388;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t389;
    *(uint8_t*)0x0 = t389;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t390;
    *(uint8_t*)0x0 = t390;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t391;
    *(uint8_t*)0x0 = t391;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t392;
    *(uint8_t*)0x0 = t392;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t393;
    *(uint8_t*)0x0 = t393;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t394;
    *(uint8_t*)0x0 = t394;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t395;
    *(uint8_t*)0x0 = t395;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t396;
    *(uint8_t*)0x0 = t396;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t397;
    *(uint8_t*)0x0 = t397;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t398;
    *(uint8_t*)0x0 = t398;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t399;
    *(uint8_t*)0x0 = t399;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t400;
    *(uint8_t*)0x0 = t400;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t401;
    *(uint8_t*)0x0 = t401;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t402;
    *(uint8_t*)0x0 = t402;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t403;
    *(uint8_t*)0x0 = t403;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t404;
    *(uint8_t*)0x0 = t404;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t405;
    *(uint8_t*)0x0 = t405;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t406;
    *(uint8_t*)0x0 = t406;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t407;
    *(uint8_t*)0x0 = t407;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t408;
    *(uint8_t*)0x0 = t408;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t409;
    *(uint8_t*)0x0 = t409;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t410;
    *(uint8_t*)0x0 = t410;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t411;
    *(uint8_t*)0x0 = t411;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t412;
    *(uint8_t*)0x0 = t412;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t413;
    *(uint8_t*)0x0 = t413;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t414;
    *(uint8_t*)0x0 = t414;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t415;
    *(uint8_t*)0x0 = t415;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t416;
    *(uint8_t*)0x0 = t416;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t417;
    *(uint8_t*)0x0 = t417;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t418;
    *(uint8_t*)0x0 = t418;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t419;
    *(uint8_t*)0x0 = t419;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t420;
    *(uint8_t*)0x0 = t420;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t421;
    *(uint8_t*)0x0 = t421;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t422;
    *(uint8_t*)0x0 = t422;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t423;
    *(uint8_t*)0x0 = t423;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t424;
    *(uint8_t*)0x0 = t424;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t425;
    *(uint8_t*)0x0 = t425;
```
