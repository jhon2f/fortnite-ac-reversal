# Devirtualized pseudocode — chain driver_14040e0df

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14040e0df` |
| seed | `0xd394667dec31b170` |
| insns_emulated | `3792` |
| expected_insns | `1119` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a2e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1088 |
| raw mem_writes | 6383 |
| stmts after lifting | 2407 |
| constant-only writes before fold | 1472 |
| constant-only writes after fold  | 1472 |
| byte-stores coalesced | 118 |
| stmts killed by DCE | 846 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.46 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x7fff001ff034
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a30
```

## CSE common sub-expressions

```
    t1 = (v3378 + v2053)
    t2 = (v3496 - v3634)
    t3 = (v3761 + v3754)
    t4 = (v3769 - v3777)
    t5 = (v3789 + v3781)
    t6 = (v3799 + v3777)
    t7 = (v3803 + v2795)
    t8 = (v3883 + 0xffffffffffffff68)
    t9 = -(v3803)
   t10 = (v6655 ^ v6651)
   t11 = (v6657 * v6651)
   t12 = (v6668 >> 0x3c)
   t13 = (v6677 >> 0x20)
   t14 = (v6679 >> (zext<64>(extract<7:0>(v6670)) & 0x3f))
   t15 = (v6686 ^ v6664)
   t16 = (v6703 * v6651)
   t17 = (v6716 ^ v6714)
   t18 = (v6718 * v6714)
   t19 = (v6729 >> 0x3c)
   t20 = (v6738 >> 0x20)
   t21 = (v6740 >> (zext<64>(extract<7:0>(v6731)) & 0x3f))
   t22 = (v6747 ^ v6725)
   t23 = (v6754 * v6714)
   t24 = (v6710 ^ v6761)
   t25 = (v6772 ^ v6765)
   t26 = (v6783 ^ v6781)
   t27 = (v6785 * v6781)
   t28 = (v6796 >> 0x3c)
   t29 = (v6805 >> 0x20)
   t30 = (v6807 >> (zext<64>(extract<7:0>(v6798)) & 0x3f))
   t31 = (v6814 ^ v6792)
   t32 = (v6821 * v6781)
   t33 = (v6828 ^ v6761)
   t34 = (v6841 ^ v6839)
   t35 = (v6843 * v6839)
   t36 = (v6854 >> 0x3c)
   t37 = (v6863 >> 0x20)
   t38 = (v6865 >> (zext<64>(extract<7:0>(v6856)) & 0x3f))
   t39 = (v6879 ^ v6832)
   t40 = (v6881 | v6774)
   t41 = (v6872 ^ v6850)
   t42 = (v6895 * v6839)
   t43 = (v6902 ^ v6761)
   t44 = (v6913 ^ v6906)
   t45 = (v6915 | v6888)
   t46 = concat(0x0, ((v6968 == 1) ? 0x1 : 0x0))
   t47 = (v6983 ^ v6981)
   t48 = (v6985 * v6981)
   t49 = (v6996 >> 0x3c)
   t50 = (v7005 >> 0x20)
   t51 = (v7007 >> (zext<64>(extract<7:0>(v6998)) & 0x3f))
   t52 = (v7014 ^ v6992)
   t53 = (v7021 * v6981)
   t54 = (v7028 ^ v6761)
   t55 = (v7032 - v6228)
   t56 = (v7039 - v6428)
   t57 = (v7071 + v7063)
   t58 = (v7167 - v7139)
   t59 = (v7205 - v7163)
   t60 = (v7207 + v7147)
   t61 = -(v7260)
   t62 = (v7248 + v7260)
   t63 = -(v7297)
   t64 = (v7280 + v7297)
   t65 = (v7328 + v7320)
   t66 = concat(extract<63:8>(v7297), 0x0)
   t67 = concat(extract<63:8>(v7297), 0x86)
   t68 = (v7386 - v7388)
   t69 = (v7404 - v7388)
   t70 = (v7388 + v7400)
   t71 = (v7406 - v7400)
   t72 = (v7390 - v7400)
   t73 = (v7414 + v7438)
   t74 = (v7430 - v7438)
   t75 = zext<?>(v7487)
   t76 = zext<?>(v7495)
   t77 = zext<?>(v7508)
   t78 = zext<?>(v7519)
   t79 = zext<?>(v7522)
   t80 = zext<?>(v7530)
   t81 = zext<?>(v7538)
   t82 = (v7546 >> 0x18)
   t83 = zext<?>(v7555)
   t84 = zext<?>(v7558)
   t85 = zext<?>(v7575)
   t86 = zext<?>(v7578)
   t87 = concat(0x0, (((~(v7595) & ~(v7599)) == 1) ? 0x1 : 0x0))
   t88 = concat(0x0, (((~(v7612) & ~(v7616)) == 1) ? 0x1 : 0x0))
   t89 = zext<?>(v7620)
   t90 = zext<?>(v7631)
   t91 = zext<?>(v7639)
   t92 = zext<?>(v7648)
   t93 = zext<?>(v7657)
   t94 = (v7649 << 0x18)
   t95 = (v7539 | v7665)
   t96 = (v7485 >> 0x30)
   t97 = zext<?>(v7695)
   t98 = concat(0x0, (((~(v7712) & ~(v7716)) == 1) ? 0x1 : 0x0))
   t99 = zext<?>(v7720)
  t100 = concat(0x0, ((v7741 == 1) ? 0x1 : 0x0))
  t101 = zext<?>(v7745)
  t102 = zext<?>(v7753)
  t103 = concat(0x0, (((~(v7770) & ~(v7774)) == 1) ? 0x1 : 0x0))
  t104 = zext<?>(v7778)
  t105 = zext<?>(v7787)
  t106 = concat(0x0, ((v7808 == 1) ? 0x1 : 0x0))
  t107 = zext<?>(v7812)
  t108 = zext<?>(v7820)
  t109 = zext<?>(v7828)
  t110 = zext<?>(v7837)
  t111 = zext<?>(v7846)
  t112 = zext<?>(v7855)
  t113 = (v7864 & v7672)
  t114 = (v7856 << 0x30)
  t115 = (v7866 | v7873)
  t116 = concat(extract<63:8>(v7696), 0x0)
  t117 = concat(extract<63:8>(v7788), 0x86)
  t118 = concat(extract<63:8>(v7933), 0x1)
  t119 = concat(extract<63:8>(v7933), 0x0)
  t120 = (v7971 - v7880)
  t121 = (v8218 - v8216)
  t122 = (v8270 & 0xffffffffffffff00)
  t123 = (v8279 | v8272)
  t124 = (v8268 - v8281)
  t125 = -(v8281)
  t126 = (v8302 - v8296)
  t127 = (v8281 + v8296)
  t128 = (v8288 - v8296)
  t129 = (v8322 + v8318)
  t130 = (v8324 - v8318)
  t131 = (v8710 * v8708)
  t132 = (v8716 >> 0x20)
  t133 = (v8725 >> 0x3c)
  t134 = (v8718 >> (zext<64>(extract<7:0>(v8727)) & 0x3f))
  t135 = (v8734 ^ v8712)
  t136 = (v8743 * v8708)
  t137 = (v8750 ^ v8704)
  t138 = (v8706 << 0x30)
  t139 = (v8761 | v8600)
  t140 = (v8775 * v8754)
  t141 = -(v8777)
  t142 = (v8793 * v8754)
  t143 = (v8799 ^ v8704)
  t144 = (v8801 ^ v8795)
  t145 = (v8815 * v8754)
  t146 = (v8821 - v8817)
  t147 = extract<63:56>(v2048)
  t148 = extract<55:48>(v2048)
  t149 = extract<47:40>(v2048)
  t150 = extract<39:32>(v2048)
  t151 = extract<31:24>(v2048)
  t152 = extract<23:16>(v2048)
  t153 = extract<15:8>(v2048)
  t154 = extract<63:56>(v2050)
  t155 = extract<55:48>(v2050)
  t156 = extract<47:40>(v2050)
  t157 = extract<39:32>(v2050)
  t158 = extract<31:24>(v2050)
  t159 = extract<23:16>(v2050)
  t160 = extract<15:8>(v2050)
  t161 = extract<63:56>(v2054)
  t162 = extract<55:48>(v2054)
  t163 = extract<47:40>(v2054)
  t164 = extract<39:32>(v2054)
  t165 = extract<31:24>(v2054)
  t166 = extract<23:16>(v2054)
  t167 = extract<15:8>(v2054)
  t168 = extract<63:56>(v2058)
  t169 = extract<55:48>(v2058)
  t170 = extract<47:40>(v2058)
  t171 = extract<39:32>(v2058)
  t172 = extract<31:24>(v2058)
  t173 = extract<23:16>(v2058)
  t174 = extract<15:8>(v2058)
  t175 = extract<63:56>(v2056)
  t176 = extract<55:48>(v2056)
  t177 = extract<47:40>(v2056)
  t178 = extract<39:32>(v2056)
  t179 = extract<31:24>(v2056)
  t180 = extract<23:16>(v2056)
  t181 = extract<15:8>(v2056)
  t182 = extract<63:56>(v2051)
  t183 = extract<55:48>(v2051)
  t184 = extract<47:40>(v2051)
  t185 = extract<39:32>(v2051)
  t186 = extract<31:24>(v2051)
  t187 = extract<23:16>(v2051)
  t188 = extract<15:8>(v2051)
  t189 = extract<63:56>(v2053)
  t190 = extract<55:48>(v2053)
  t191 = extract<47:40>(v2053)
  t192 = extract<39:32>(v2053)
  t193 = extract<31:24>(v2053)
  t194 = extract<23:16>(v2053)
  t195 = extract<15:8>(v2053)
  t196 = extract<63:56>(v2055)
  t197 = extract<55:48>(v2055)
  t198 = extract<47:40>(v2055)
  t199 = extract<39:32>(v2055)
  t200 = extract<31:24>(v2055)
  t201 = extract<23:16>(v2055)
  t202 = extract<15:8>(v2055)
  t203 = extract<63:56>(v2057)
  t204 = extract<55:48>(v2057)
  t205 = extract<47:40>(v2057)
  t206 = extract<39:32>(v2057)
  t207 = extract<31:24>(v2057)
  t208 = extract<23:16>(v2057)
  t209 = extract<15:8>(v2057)
  t210 = extract<63:56>(v2403)
  t211 = extract<55:48>(v2403)
  t212 = extract<47:40>(v2403)
  t213 = extract<39:32>(v2403)
  t214 = extract<31:24>(v2403)
  t215 = extract<23:16>(v2403)
  t216 = extract<15:8>(v2403)
  t217 = extract<63:56>(v2059)
  t218 = extract<55:48>(v2059)
  t219 = extract<47:40>(v2059)
  t220 = extract<39:32>(v2059)
  t221 = extract<31:24>(v2059)
  t222 = extract<23:16>(v2059)
  t223 = extract<15:8>(v2059)
  t224 = extract<63:56>(v2049)
  t225 = extract<55:48>(v2049)
  t226 = extract<47:40>(v2049)
  t227 = extract<39:32>(v2049)
  t228 = extract<31:24>(v2049)
  t229 = extract<23:16>(v2049)
  t230 = extract<15:8>(v2049)
  t231 = extract<63:56>(v3386)
  t232 = extract<55:48>(v3386)
  t233 = extract<47:40>(v3386)
  t234 = extract<39:32>(v3386)
  t235 = extract<31:24>(v3386)
  t236 = extract<23:16>(v3386)
  t237 = extract<15:8>(v3386)
  t238 = extract<63:56>(v3418)
  t239 = extract<55:48>(v3418)
  t240 = extract<47:40>(v3418)
  t241 = extract<39:32>(v3418)
  t242 = extract<31:24>(v3418)
  t243 = extract<23:16>(v3418)
  t244 = extract<15:8>(v3418)
  t245 = extract<63:56>(v3431)
  t246 = extract<55:48>(v3431)
  t247 = extract<47:40>(v3431)
  t248 = extract<39:32>(v3431)
  t249 = extract<31:24>(v3431)
  t250 = extract<23:16>(v3431)
  t251 = extract<15:8>(v3431)
  t252 = extract<63:56>(v3444)
  t253 = extract<55:48>(v3444)
  t254 = extract<47:40>(v3444)
  t255 = extract<39:32>(v3444)
  t256 = extract<31:24>(v3444)
  t257 = extract<23:16>(v3444)
  t258 = extract<15:8>(v3444)
  t259 = extract<63:56>(v3457)
  t260 = extract<55:48>(v3457)
  t261 = extract<47:40>(v3457)
  t262 = extract<39:32>(v3457)
  t263 = extract<31:24>(v3457)
  t264 = extract<23:16>(v3457)
  t265 = extract<15:8>(v3457)
  t266 = extract<63:56>(v3470)
  t267 = extract<55:48>(v3470)
  t268 = extract<47:40>(v3470)
  t269 = extract<39:32>(v3470)
  t270 = extract<31:24>(v3470)
  t271 = extract<23:16>(v3470)
  t272 = extract<15:8>(v3470)
  t273 = extract<63:56>(v3483)
  t274 = extract<55:48>(v3483)
  t275 = extract<47:40>(v3483)
  t276 = extract<39:32>(v3483)
  t277 = extract<31:24>(v3483)
  t278 = extract<23:16>(v3483)
  t279 = extract<15:8>(v3483)
  t280 = extract<63:56>(v3498)
  t281 = extract<55:48>(v3498)
  t282 = extract<47:40>(v3498)
  t283 = extract<39:32>(v3498)
  t284 = extract<31:24>(v3498)
  t285 = extract<23:16>(v3498)
  t286 = extract<15:8>(v3498)
  t287 = extract<63:56>(v3885)
  t288 = extract<55:48>(v3885)
  t289 = extract<47:40>(v3885)
  t290 = extract<39:32>(v3885)
  t291 = extract<31:24>(v3885)
  t292 = extract<23:16>(v3885)
  t293 = extract<15:8>(v3885)
  t294 = extract<63:56>(v7462)
  t295 = extract<55:48>(v7462)
  t296 = extract<47:40>(v7462)
  t297 = extract<39:32>(v7462)
  t298 = extract<31:24>(v7462)
  t299 = extract<23:16>(v7462)
  t300 = extract<15:8>(v7462)
  t301 = extract<31:0>(v7485)
  t302 = extract<31:0>(v6653)
  t303 = (v7495 - v7487)
  t304 = (v7519 & 0xffffff)
  t305 = (v7495 & 0xffffff)
  t306 = (v7508 & 0xffffff)
  t307 = extract<31:0>(v7548)
  t308 = (v7555 & 0xffffff)
  t309 = (v7522 - v7530)
  t310 = (v7538 - v7530)
  t311 = (v7575 + extract<31:0>(v7601))
  t312 = (v7620 & 0xffffff)
  t313 = (v7620 - v7578)
  t314 = (v7639 - extract<31:0>(v7618))
  t315 = (0xffffff & v7648)
  t316 = extract<31:0>(v7686)
  t317 = (v7558 - v7631)
  t318 = extract<31:0>(v7601)
  t319 = (v7720 & 0xffffff)
  t320 = (extract<31:0>(v7743) & extract<31:0>(v7601))
  t321 = (v7745 | extract<31:0>(v7718))
  t322 = (v7657 - v7631)
  t323 = (v7578 + extract<31:0>(v7618))
  t324 = -(v7778)
  t325 = (v7787 & 0xffffff)
  t326 = (extract<31:0>(v7810) & extract<31:0>(v7618))
  t327 = (v7812 | extract<31:0>(v7776))
  t328 = (v7820 + v7695)
  t329 = (v7837 + v7753)
  t330 = (v7846 - v7828)
  t331 = extract<63:56>(v7353)
  t332 = extract<55:48>(v7353)
  t333 = extract<47:40>(v7353)
  t334 = extract<39:32>(v7353)
  t335 = extract<31:24>(v7353)
  t336 = extract<23:16>(v7353)
  t337 = extract<15:8>(v7353)
  t338 = extract<63:56>(v7933)
  t339 = extract<55:48>(v7933)
  t340 = extract<47:40>(v7933)
  t341 = extract<39:32>(v7933)
  t342 = extract<31:24>(v7933)
  t343 = extract<23:16>(v7933)
  t344 = extract<15:8>(v7933)
  t345 = extract<63:56>(v7985)
  t346 = extract<55:48>(v7985)
  t347 = extract<47:40>(v7985)
  t348 = extract<39:32>(v7985)
  t349 = extract<31:24>(v7985)
  t350 = extract<23:16>(v7985)
  t351 = extract<15:8>(v7985)
  t352 = extract<63:56>(v8234)
  t353 = extract<55:48>(v8234)
  t354 = extract<47:40>(v8234)
  t355 = extract<39:32>(v8234)
  t356 = extract<31:24>(v8234)
  t357 = extract<23:16>(v8234)
  t358 = extract<15:8>(v8234)
  t359 = extract<63:56>(v8352)
  t360 = extract<55:48>(v8352)
  t361 = extract<47:40>(v8352)
  t362 = extract<39:32>(v8352)
  t363 = extract<31:24>(v8352)
  t364 = extract<23:16>(v8352)
  t365 = extract<15:8>(v8352)
  t366 = extract<63:56>(v8582)
  t367 = extract<55:48>(v8582)
  t368 = extract<47:40>(v8582)
  t369 = extract<39:32>(v8582)
  t370 = extract<31:24>(v8582)
  t371 = extract<23:16>(v8582)
  t372 = extract<15:8>(v8582)
  t373 = extract<63:56>(v8590)
  t374 = extract<55:48>(v8590)
  t375 = extract<47:40>(v8590)
  t376 = extract<39:32>(v8590)
  t377 = extract<31:24>(v8590)
  t378 = extract<23:16>(v8590)
  t379 = extract<15:8>(v8590)
  t380 = extract<63:56>(v8622)
  t381 = extract<55:48>(v8622)
  t382 = extract<47:40>(v8622)
  t383 = extract<39:32>(v8622)
  t384 = extract<31:24>(v8622)
  t385 = extract<23:16>(v8622)
  t386 = extract<15:8>(v8622)
  t387 = extract<63:56>(v8620)
  t388 = extract<55:48>(v8620)
  t389 = extract<47:40>(v8620)
  t390 = extract<39:32>(v8620)
  t391 = extract<31:24>(v8620)
  t392 = extract<23:16>(v8620)
  t393 = extract<15:8>(v8620)
  t394 = extract<7:0>(v8768)
  t395 = (0x2 * extract<7:0>(v8768))
  t396 = (0x3 * extract<7:0>(v8768))
  t397 = (0x4 * extract<7:0>(v8768))
  t398 = (0x5 * extract<7:0>(v8768))
  t399 = (0x6 * extract<7:0>(v8768))
  t400 = (0x7 * extract<7:0>(v8768))
  t401 = (0x8 * extract<7:0>(v8768))
  t402 = (0x9 * extract<7:0>(v8768))
  t403 = (0xa * extract<7:0>(v8768))
  t404 = (0xb * extract<7:0>(v8768))
  t405 = (0xc * extract<7:0>(v8768))
  t406 = (0xd * extract<7:0>(v8768))
  t407 = (0xe * extract<7:0>(v8768))
  t408 = (0xf * extract<7:0>(v8768))
  t409 = (0x10 * extract<7:0>(v8768))
  t410 = (0x11 * extract<7:0>(v8768))
  t411 = (0x12 * extract<7:0>(v8768))
  t412 = (0x13 * extract<7:0>(v8768))
  t413 = (0x14 * extract<7:0>(v8768))
  t414 = (0x15 * extract<7:0>(v8768))
  t415 = (0x16 * extract<7:0>(v8768))
  t416 = (0x17 * extract<7:0>(v8768))
  t417 = (0x18 * extract<7:0>(v8768))
  t418 = (0x19 * extract<7:0>(v8768))
  t419 = (0x1a * extract<7:0>(v8768))
  t420 = (0x1b * extract<7:0>(v8768))
  t421 = (0x1c * extract<7:0>(v8768))
  t422 = (0x1d * extract<7:0>(v8768))
  t423 = (0x1e * extract<7:0>(v8768))
  t424 = (0x1f * extract<7:0>(v8768))
  t425 = (0x20 * extract<7:0>(v8768))
  t426 = (0x21 * extract<7:0>(v8768))
  t427 = (0x22 * extract<7:0>(v8768))
  t428 = (0x23 * extract<7:0>(v8768))
  t429 = (0x24 * extract<7:0>(v8768))
  t430 = (0x25 * extract<7:0>(v8768))
  t431 = (0x26 * extract<7:0>(v8768))
  t432 = (0x27 * extract<7:0>(v8768))
  t433 = (0x28 * extract<7:0>(v8768))
  t434 = (0x29 * extract<7:0>(v8768))
  t435 = (0x2a * extract<7:0>(v8768))
  t436 = (0x2b * extract<7:0>(v8768))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1428f546d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140e060f6: mov rbp, rsp
    rbp = v2783;

    // 0x140e06100: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x140e06108: mov rbx, qword ptr [r12 + 0xf0]
    rbx = v2406;

    // 0x140e06110: mov r11, qword ptr [r12 + 0x1a0]
    r11 = v2744;

    // 0x140e0612f: mov r15, rcx
    r15 = v2822;

    // 0x140e0614a: mov r8, rbx
    r8 = v2807;

    // 0x140e0614d: xor r8, rdi
    r8 = v2845;

    // 0x140e06154: mov rcx, r8
    rcx = v2856;

    // 0x140e0615b: mov rax, r8
    rax = v2856;

    // 0x140e06179: mov r8, rbx
    r8 = v2807;

    // 0x140e0617c: xor r8, rdi
    r8 = v2904;

    // 0x140e06183: mov rcx, r8
    rcx = v2915;

    // 0x140e0618a: mov r9, r8
    r9 = v2915;

    // 0x140e0619e: mov r14, r9
    r14 = v2951;

    // 0x140e061b8: mov rdi, rbx
    rdi = v2807;

    // 0x140e061bb: xor rdi, rax
    rdi = v2973;

    // 0x140e061c2: mov rcx, rdi
    rcx = v2984;

    // 0x140e061c9: mov r9, rdi
    r9 = v2984;

    // 0x140e061f0: or rax, r8
    rax = v2966;

    // 0x140e06201: mov r8, rbx
    r8 = v2807;

    // 0x140e06204: xor r8, rax
    r8 = v3067;

    // 0x140e0620b: mov rcx, r8
    rcx = v3078;

    // 0x140e06212: mov r9, r8
    r9 = v3078;

    // 0x140e06244: imul rax, r14
    rax = v3135;

    // 0x140e062a3: mov r8, r9
    r8 = v3242;

    // 0x140e062cc: imul rsi, rax
    rsi = v3284;

    // 0x140e062d0: mov rdi, rax
    rdi = v3328;

    // 0x140e062f4: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x140e062fc: mov rcx, r15
    rcx = v3366;

    // 0x140e06302: add rcx, qword ptr [r12 + 0xf8]
    rcx = t1;

    // 0x140e06311: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x140e0631c: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x140e06328: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x140e06334: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x140e06340: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x140e0634f: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x140e0635e: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x140e0636d: mov r10, qword ptr [r12 + 0x158]
    r10 = v2059;

    // 0x140e06375: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x140e06384: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x140e063ae: mov rsi, rbx
    rsi = v2807;

    // 0x140e063bf: mov rdx, rbx
    rdx = v2807;

    // 0x140e063d4: or rdx, rsi
    rdx = v3563;

    // 0x140e063de: sub rsi, rdx
    rsi = v3620;

    // 0x140e063e1: imul rsi, r14
    rsi = v3622;

    // 0x140e063e5: mov r14, r9
    r14 = v3242;

    // 0x140e063e8: mov rcx, r9
    rcx = v3242;

    // 0x140e063eb: sub rcx, rdx
    rcx = v3636;

    // 0x140e063f1: imul rcx, rdi
    rcx = v3646;

    // 0x140e063f5: lea rdi, [rsi + rdx]
    rdi = v3630;

    // 0x140e06410: mov rbx, rdi
    rbx = v3679;

    // 0x140e0641d: mov rdi, r8
    rdi = v3374;

    // 0x140e06448: sub r10, r14
    r10 = t2;

    // 0x140e0644b: add r10, rax
    r10 = t3;

    // 0x140e0644e: imul rdx, qword ptr [rbp - 0x30]
    rdx = v3733;

    // 0x140e06453: sub r10, rdx
    r10 = t4;

    // 0x140e06460: add r8, r10
    r8 = t5;

    // 0x140e06463: imul r8, r13
    r8 = v3791;

    // 0x140e06467: add r8, rdx
    r8 = t6;

    // 0x140e06473: mov r13, r14
    r13 = v3634;

    // 0x140e06496: lea rax, [r8 + rbp]
    rax = t7;

    // 0x140e0649a: add rax, -0x98
    rax = t8;

    // 0x140e064a4: neg r8
    r8 = t9;

    // 0x140e0651f: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3706;

    // 0x140e06547: mov rax, qword ptr [rbp - 0x40]
    rax = v3885;

    // 0x140e06559: mov r9, qword ptr [rbp - 0x80]
    r9 = v2809;

    // 0x140e0656d: mov r10, qword ptr [rbp - 0x18]
    r10 = v2822;

    // 0x140e06575: mov r8, qword ptr [rbp - 0x60]
    r8 = v3141;

    // 0x140e06579: imul rdx, r8
    rdx = v4218;

    // 0x140e0657d: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3257;

    // 0x140e06587: mov r11, qword ptr [rbp - 0x90]
    r11 = v2805;

    // 0x140e06594: mov rbx, qword ptr [rbp - 0x78]
    rbx = v3328;

    // 0x140e06598: imul rcx, rbx
    rcx = v4236;

    // 0x140e065ac: add rax, qword ptr [rbp - 0x38]
    rax = v2807;

    // 0x140e065c1: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3572;

    // 0x140e065cc: or rcx, rax
    rcx = v4290;

    // 0x140e065d6: mov rax, r12
    rax = v4329;

    // 0x140e065d9: sub rax, rcx
    rax = v4331;

    // 0x140e065e0: imul rax, r8
    rax = v4333;

    // 0x140e065e4: mov r15, rax
    r15 = v4352;

    // 0x140e065eb: mov rdx, r11
    rdx = v4244;

    // 0x140e065ee: mov rax, r11
    rax = v4244;

    // 0x140e065fb: sub r14, rcx
    r14 = v4373;

    // 0x140e06601: imul r14, rbx
    r14 = v4391;

    // 0x140e06648: add rbx, rcx
    rbx = v4464;

    // 0x140e06658: mov rdi, r9
    rdi = v4197;

    // 0x140e0667b: imul rdx, r8
    rdx = v4501;

    // 0x140e0667f: mov r15, r8
    r15 = v4220;

    // 0x140e06695: mov r9, qword ptr [rbp - 0x30]
    r9 = v3213;

    // 0x140e06699: imul rsi, r9
    rsi = v4533;

    // 0x140e066ad: mov r8, qword ptr [rbp - 0x28]
    r8 = v3194;

    // 0x140e066b1: imul r11, r8
    r11 = v4574;

    // 0x140e066c2: mov rax, rdi
    rax = v4489;

    // 0x140e066c8: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3374;

    // 0x140e066cc: mov rdx, r12
    rdx = v4329;

    // 0x140e066d5: mov rsi, rdx
    rsi = v4619;

    // 0x140e066f2: mov rsi, rax
    rsi = v4598;

    // 0x140e06705: imul rdx, r15
    rdx = v4631;

    // 0x140e0670c: imul rax, r9
    rax = v4672;

    // 0x140e06734: imul rsi, r8
    rsi = v4705;

    // 0x140e06751: mov rax, qword ptr [rbp - 0x70]
    rax = v3681;

    // 0x140e06759: add r10, rcx
    r10 = v4759;

    // 0x140e06765: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2807;

    // 0x140e06769: mov rdx, rcx
    rdx = v4794;

    // 0x140e0677d: mov rdi, rsi
    rdi = v4819;

    // 0x140e0678b: mov r10, r15
    r10 = v4832;

    // 0x140e0679d: add r10, r8
    r10 = v4845;

    // 0x140e067a0: mov r8, r10
    r8 = v4860;

    // 0x140e067a3: add r10, rdi
    r10 = v4825;

    // 0x140e067c0: mov rdi, r10
    rdi = v4870;

    // 0x140e067c6: add rdi, rdi
    rdi = v4898;

    // 0x140e067c9: add r10, r12
    r10 = v4894;

    // 0x140e067cc: mov r13, r10
    r13 = v4913;

    // 0x140e067cf: sub r10, rdi
    r10 = v4913;

    // 0x140e06801: mov rax, qword ptr [rbp - 0x20]
    rax = v4322;

    // 0x140e06805: mov r12, qword ptr [rbp - 0x40]
    r12 = v4352;

    // 0x140e06809: add r12, rax
    r12 = v4999;

    // 0x140e06821: mov rax, qword ptr [rbp - 0x38]
    rax = v2807;

    // 0x140e06839: mov rdx, r9
    rdx = v4887;

    // 0x140e06849: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4414;

    // 0x140e0688d: mov rax, qword ptr [rbp - 0x10]
    rax = v4949;

    // 0x140e068a5: mov r14, rdx
    r14 = v5237;

    // 0x140e068ad: mov r8, rcx
    r8 = v5212;

    // 0x140e068b3: mov r9, rcx
    r9 = v5212;

    // 0x140e068b6: mov r11, rcx
    r11 = v5212;

    // 0x140e068cb: mov r10, rdi
    r10 = v5286;

    // 0x140e068d9: mov rax, rcx
    rax = v5299;

    // 0x140e068e7: add rax, rdx
    rax = v5312;

    // 0x140e068ea: mov rsi, rax
    rsi = v5316;

    // 0x140e068ed: add rax, r10
    rax = v5292;

    // 0x140e06905: mov r9, r11
    r9 = v5259;

    // 0x140e06938: add rax, r8
    rax = v5417;

    // 0x140e0693b: mov r9, rdi
    r9 = v5410;

    // 0x140e0697a: mov rax, r9
    rax = v5516;

    // 0x140e06984: mov r15, qword ptr [rbp - 0x30]
    r15 = v3213;

    // 0x140e06988: imul rax, r15
    rax = v5547;

    // 0x140e06996: mov rbx, qword ptr [rbp - 0x80]
    rbx = v2809;

    // 0x140e069ba: mov r14, qword ptr [rbp - 0x28]
    r14 = v3194;

    // 0x140e069be: imul rdx, r14
    rdx = v5598;

    // 0x140e069cf: mov r8, qword ptr [rbp - 0x38]
    r8 = v2807;

    // 0x140e069d3: mov rsi, r8
    rsi = v5630;

    // 0x140e069d6: xor rsi, rax
    rsi = v5628;

    // 0x140e069dd: mov rcx, rsi
    rcx = v5641;

    // 0x140e069e4: mov r11, rsi
    r11 = v5641;

    // 0x140e069fb: mov rdi, r8
    rdi = v5630;

    // 0x140e069fe: mov r10, r8
    r10 = v5630;

    // 0x140e06a01: xor rdi, rsi
    rdi = v5677;

    // 0x140e06a08: mov rcx, rdi
    rcx = v5690;

    // 0x140e06a0f: mov r8, rdi
    r8 = v5690;

    // 0x140e06a24: mov r9, r8
    r9 = v5730;

    // 0x140e06a31: mov rsi, r10
    rsi = v5681;

    // 0x140e06a34: xor rsi, rax
    rsi = v5736;

    // 0x140e06a3b: mov rcx, rsi
    rcx = v5747;

    // 0x140e06a42: mov r8, rsi
    r8 = v5747;

    // 0x140e06a6d: mov rsi, r10
    rsi = v5681;

    // 0x140e06a70: xor rsi, rax
    rsi = v5803;

    // 0x140e06a77: mov rcx, rsi
    rcx = v5814;

    // 0x140e06a7e: mov r8, rsi
    r8 = v5814;

    // 0x140e06ac5: mov r8, r10
    r8 = v5681;

    // 0x140e06ac8: mov r9, r10
    r9 = v5681;

    // 0x140e06acb: xor r8, rdi
    r8 = v5914;

    // 0x140e06ad2: mov rcx, r8
    rcx = v5927;

    // 0x140e06ad9: mov r10, r8
    r10 = v5927;

    // 0x140e06aed: mov r12, qword ptr [rbp - 0x18]
    r12 = v4773;

    // 0x140e06b16: mov rdi, rcx
    rdi = v6003;

    // 0x140e06b1f: mov r12, rbx
    r12 = v5563;

    // 0x140e06b22: mov rax, r15
    rax = v5555;

    // 0x140e06b27: mov r8, rcx
    r8 = v6029;

    // 0x140e06b2e: mov r10, qword ptr [rbp - 0x60]
    r10 = v3141;

    // 0x140e06b43: mov rdx, r9
    rdx = v5918;

    // 0x140e06b46: xor rdx, rax
    rdx = v6069;

    // 0x140e06b4d: mov rcx, rdx
    rcx = v6080;

    // 0x140e06b54: mov r9, rdx
    r9 = v6080;

    // 0x140e06b69: mov rax, r9
    rax = v6120;

    // 0x140e06b7e: sub rdx, rsi
    rdx = v6144;

    // 0x140e06b81: imul rdx, r8
    rdx = v6146;

    // 0x140e06b85: add rdx, rsi
    rdx = v6154;

    // 0x140e06ba2: mov rdi, r13
    rdi = v5200;

    // 0x140e06ba5: xor rdi, rsi
    rdi = v6184;

    // 0x140e06bac: mov rcx, rdi
    rcx = v6195;

    // 0x140e06bb3: mov rax, rdi
    rax = v6195;

    // 0x140e06bbd: imul r11, r10
    r11 = v6176;

    // 0x140e06bd5: mov rdi, r13
    rdi = v5200;

    // 0x140e06bd8: xor rdi, rsi
    rdi = v6247;

    // 0x140e06bdf: mov rcx, rdi
    rcx = v6258;

    // 0x140e06be6: mov rdx, rdi
    rdx = v6258;

    // 0x140e06c04: mov rdi, r13
    rdi = v5200;

    // 0x140e06c07: xor rdi, rsi
    rdi = v6305;

    // 0x140e06c0e: mov rcx, rdi
    rcx = v6316;

    // 0x140e06c15: mov r8, rdi
    r8 = v6316;

    // 0x140e06c4e: mov rsi, r14
    rsi = v5614;

    // 0x140e06c68: imul r9, rax
    r9 = v6407;

    // 0x140e06c83: mov rdi, r13
    rdi = v5200;

    // 0x140e06c8d: xor rdi, rax
    rdi = v6452;

    // 0x140e06c94: mov rcx, rdi
    rcx = v6474;

    // 0x140e06c9b: mov r8, rdi
    r8 = v6474;

    // 0x140e06cd7: mov r8, r13
    r8 = v5200;

    // 0x140e06cda: xor r8, rdi
    r8 = v6557;

    // 0x140e06ce1: mov rcx, r8
    rcx = v6568;

    // 0x140e06ce8: mov rax, r8
    rax = v6568;

    // 0x140e06d16: mov r14, qword ptr [rbp - 0xd8]
    r14 = v3457;

    // 0x140e06d1d: mov r8, r14
    r8 = v6653;

    // 0x140e06d20: xor r8, rdx
    r8 = t10;

    // 0x140e06d23: imul r8, rdx
    r8 = t11;

    // 0x140e06d27: mov rcx, r8
    rcx = v6664;

    // 0x140e06d2a: shr rcx, 0x3c
    rcx = t12;

    // 0x140e06d2e: mov rdi, r8
    rdi = v6664;

    // 0x140e06d31: shr rdi, 0x20
    rdi = t13;

    // 0x140e06d35: shr rdi, cl
    rdi = t14;

    // 0x140e06d45: xor rdi, r8
    rdi = t15;

    // 0x140e06d48: imul rdi, rdx
    rdi = t16;

    // 0x140e06d56: mov r8, r14
    r8 = v6653;

    // 0x140e06d59: xor r8, rdx
    r8 = t17;

    // 0x140e06d5c: imul r8, rdx
    r8 = t18;

    // 0x140e06d60: mov rcx, r8
    rcx = v6725;

    // 0x140e06d63: shr rcx, 0x3c
    rcx = t19;

    // 0x140e06d67: mov rsi, r8
    rsi = v6725;

    // 0x140e06d6a: shr rsi, 0x20
    rsi = t20;

    // 0x140e06d6e: shr rsi, cl
    rsi = t21;

    // 0x140e06d71: xor rsi, r8
    rsi = t22;

    // 0x140e06d74: imul rsi, rdx
    rsi = t23;

    // 0x140e06d78: xor rdi, rsi
    rdi = t24;

    // 0x140e06d85: xor rdx, rdi
    rdx = t25;

    // 0x140e06d92: mov r10, r14
    r10 = v6653;

    // 0x140e06d95: xor r10, r8
    r10 = t26;

    // 0x140e06d98: imul r10, r8
    r10 = t27;

    // 0x140e06d9c: mov rcx, r10
    rcx = v6792;

    // 0x140e06d9f: shr rcx, 0x3c
    rcx = t28;

    // 0x140e06da3: mov rdi, r10
    rdi = v6792;

    // 0x140e06da6: shr rdi, 0x20
    rdi = t29;

    // 0x140e06daa: shr rdi, cl
    rdi = t30;

    // 0x140e06dad: xor rdi, r10
    rdi = t31;

    // 0x140e06db0: imul rdi, r8
    rdi = t32;

    // 0x140e06db4: xor rdi, rsi
    rdi = t33;

    // 0x140e06dc1: mov r10, r14
    r10 = v6653;

    // 0x140e06dc4: xor r10, r8
    r10 = t34;

    // 0x140e06dc7: imul r10, r8
    r10 = t35;

    // 0x140e06dcb: mov rcx, r10
    rcx = v6850;

    // 0x140e06dce: shr rcx, 0x3c
    rcx = t36;

    // 0x140e06dd2: mov rbx, r10
    rbx = v6850;

    // 0x140e06dd5: shr rbx, 0x20
    rbx = t37;

    // 0x140e06dd9: shr rbx, cl
    rbx = t38;

    // 0x140e06de6: xor rcx, rdi
    rcx = t39;

    // 0x140e06de9: or rcx, rdx
    rcx = t40;

    // 0x140e06dec: xor rbx, r10
    rbx = t41;

    // 0x140e06def: imul rbx, r8
    rbx = t42;

    // 0x140e06df3: xor rbx, rsi
    rbx = t43;

    // 0x140e06e00: xor rdx, rbx
    rdx = t44;

    // 0x140e06e0a: mov rax, qword ptr [rbp - 0x70]
    rax = v3681;

    // 0x140e06e11: lea r8, [r9 + r13]
    r8 = v6428;

    // 0x140e06e2d: or rdx, rcx
    rdx = t45;

    // 0x140e06e35: sete dil
    rdi = t46;

    // 0x140e06e45: mov rax, r14
    rax = v6653;

    // 0x140e06e48: xor rax, rdx
    rax = t47;

    // 0x140e06e4b: imul rax, rdx
    rax = t48;

    // 0x140e06e4f: mov rcx, rax
    rcx = v6992;

    // 0x140e06e52: shr rcx, 0x3c
    rcx = t49;

    // 0x140e06e56: mov r10, rax
    r10 = v6992;

    // 0x140e06e59: shr r10, 0x20
    r10 = t50;

    // 0x140e06e5d: shr r10, cl
    r10 = t51;

    // 0x140e06e60: xor r10, rax
    r10 = t52;

    // 0x140e06e63: imul r10, rdx
    r10 = t53;

    // 0x140e06e67: xor r10, rsi
    r10 = t54;

    // 0x140e06e6a: sub r10, r11
    r10 = t55;

    // 0x140e06e6d: sub r10, r9
    r10 = t56;

    // 0x140e06e70: sub r10, r13
    r10 = v7047;

    // 0x140e06e73: sub r10, rbx
    r10 = v7055;

    // 0x140e06e80: add rax, r10
    rax = t57;

    // 0x140e06e8a: add r8, rbx
    r8 = v7081;

    // 0x140e06e9e: add rcx, rax
    rcx = v7099;

    // 0x140e06ec0: mov rax, rdx
    rax = v7147;

    // 0x140e06ec6: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2807;

    // 0x140e06eca: lea rsi, [rax + rcx]
    rsi = v7151;

    // 0x140e06ece: imul rsi, qword ptr [rbp - 0x18]
    rsi = v7161;

    // 0x140e06ed3: mov r10, qword ptr [rbp - 0xe0]
    r10 = v3418;

    // 0x140e06eda: sub r10, r8
    r10 = t58;

    // 0x140e06ee6: mov r11, qword ptr [rbp - 0xb8]
    r11 = v5200;

    // 0x140e06eed: mov r9, r11
    r9 = v7194;

    // 0x140e06ef3: mov rcx, r10
    rcx = v7169;

    // 0x140e06ef6: sub rcx, rsi
    rcx = t59;

    // 0x140e06ef9: add rcx, rdx
    rcx = t60;

    // 0x140e06eff: add rax, r9
    rax = v7198;

    // 0x140e06f02: mov r9, rdi
    r9 = v6974;

    // 0x140e06f05: or r9, r15
    r9 = v6957;

    // 0x140e06f0b: mov rdi, rcx
    rdi = v7215;

    // 0x140e06f0e: mov rdx, qword ptr [rbp - 0x60]
    rdx = v6051;

    // 0x140e06f12: imul rcx, rdx
    rcx = v7215;

    // 0x140e06f16: sub rax, rcx
    rax = t61;

    // 0x140e06f1c: add rsi, rcx
    rsi = t62;

    // 0x140e06f1f: mov r15, qword ptr [rbp - 0x10]
    r15 = v6599;

    // 0x140e06f23: or r15, qword ptr [rbp - 0x30]
    r15 = v6415;

    // 0x140e06f27: imul rax, r15
    rax = v7264;

    // 0x140e06f2f: sub rdi, rax
    rdi = t63;

    // 0x140e06f32: add rsi, rax
    rsi = t64;

    // 0x140e06f3f: add r12, rsi
    r12 = t65;

    // 0x140e06f4a: add r12, rdi
    r12 = v7330;

    // 0x140e06f4d: mov al, byte ptr [rbp - 2]
    rax = t66;

    // 0x140e06f50: or al, byte ptr [rbp - 0x68]
    rax = t67;

    // 0x140e06f5b: or r13, rdx
    r13 = v7258;

    // 0x140e06f5e: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3431;

    // 0x140e06f65: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v5516;

    // 0x140e06f6c: sub rdx, rcx
    rdx = t68;

    // 0x140e06f6f: mov rax, rdx
    rax = v7390;

    // 0x140e06f72: imul rax, r13
    rax = v7398;

    // 0x140e06f76: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3444;

    // 0x140e06f7d: sub rsi, rcx
    rsi = t69;

    // 0x140e06f80: add rcx, rax
    rcx = t70;

    // 0x140e06f83: sub rsi, rax
    rsi = t71;

    // 0x140e06f86: sub rdx, rax
    rdx = t72;

    // 0x140e06f89: imul rsi, r15
    rsi = v7422;

    // 0x140e06f8d: add rcx, rsi
    rcx = t73;

    // 0x140e06f90: sub rdx, rsi
    rdx = t74;

    // 0x140e06f97: add rdx, rcx
    rdx = v7442;

    // 0x140e06fa1: mov rcx, r11
    rcx = v7194;

    // 0x140e06fa6: mov r15, r14
    r15 = v6653;

    // 0x140e06fa9: or eax, r15d
    rax = t75;

    // 0x140e06fac: add r11d, r14d
    r11 = t76;

    // 0x140e06faf: mov r14, rcx
    r14 = v7481;

    // 0x140e06fb2: mov ecx, r11d
    rcx = t76;

    // 0x140e06fb5: sub r11d, eax
    r11 = t77;

    // 0x140e06fbe: mov edx, r15d
    rdx = t78;

    // 0x140e06fc1: and edx, r9d
    rdx = t79;

    // 0x140e06fc4: and ecx, r9d
    rcx = t80;

    // 0x140e06fc7: and r11d, r9d
    r11 = t81;

    // 0x140e06fca: mov rsi, r15
    rsi = v7485;

    // 0x140e06fcd: shr rsi, 0x18
    rsi = t82;

    // 0x140e06fd1: mov r10d, esi
    r10 = t83;

    // 0x140e06fd4: and r10d, r9d
    r10 = t84;

    // 0x140e06fd7: mov r8, r14
    r8 = v7504;

    // 0x140e06fde: lea eax, [r8 + rsi]
    rax = t85;

    // 0x140e06fe2: or esi, r8d
    rsi = t86;

    // 0x140e06fe9: seta dil
    rdi = t87;

    // 0x140e06ff2: seta bl
    rbx = t88;

    // 0x140e06ff5: add eax, edi
    rax = t89;

    // 0x140e06ff7: mov ecx, eax
    rcx = t89;

    // 0x140e06ff9: and ecx, r9d
    rcx = t90;

    // 0x140e06ffc: sub eax, esi
    rax = t91;

    // 0x140e06ffe: sub eax, ebx
    rax = t92;

    // 0x140e07000: and r9d, eax
    r9 = t93;

    // 0x140e07003: shl rax, 0x18
    rax = t94;

    // 0x140e07007: or r11, rax
    r11 = t95;

    // 0x140e0700e: shr r15, 0x30
    r15 = t96;

    // 0x140e07015: or edx, r15d
    rdx = t97;

    // 0x140e0701d: seta al
    rax = t98;

    // 0x140e07020: add r8d, edi
    r8 = t99;

    // 0x140e0702d: sete r10b
    r10 = t100;

    // 0x140e07031: and r10d, edi
    r10 = t101;

    // 0x140e07034: or r10d, eax
    r10 = t102;

    // 0x140e0703c: seta al
    rax = t103;

    // 0x140e0703f: add esi, ebx
    rsi = t104;

    // 0x140e07041: neg esi
    rsi = t105;

    // 0x140e0704b: sete cl
    rcx = t106;

    // 0x140e0704e: and ecx, ebx
    rcx = t107;

    // 0x140e07050: or ecx, eax
    rcx = t108;

    // 0x140e07052: add ecx, edx
    rcx = t109;

    // 0x140e07054: add r14d, r15d
    r14 = t110;

    // 0x140e07057: add r14d, r10d
    r14 = t111;

    // 0x140e0705a: sub r14d, ecx
    r14 = t112;

    // 0x140e07067: and rcx, r11
    rcx = t113;

    // 0x140e0706a: shl r14, 0x30
    r14 = t114;

    // 0x140e0706e: or rcx, r14
    rcx = t115;

    // 0x140e07071: mov dl, byte ptr [rbp - 1]
    rdx = t116;

    // 0x140e07074: mov sil, byte ptr [rbp - 0x68]
    rsi = t117;

    // 0x140e07078: or sil, dl
    rsi = t117;

    // 0x140e0707b: mov rax, qword ptr [rbp - 0xc0]
    rax = v6537;

    // 0x140e07089: mov r15, qword ptr [rbp - 0xf0]
    r15 = v2673;

    // 0x140e07090: mov rax, qword ptr [rbp - 0x28]
    rax = v7111;

    // 0x140e0709b: mov rax, qword ptr [rbp - 0x88]
    rax = v7462;

    // 0x140e070a6: setne al
    rax = t118;

    // 0x140e070a9: or al, dl
    rax = t118;

    // 0x140e070ab: and al, sil
    rax = t119;

    // 0x140e070b1: or rax, qword ptr [rbp - 0x58]
    rax = v7241;

    // 0x140e070b5: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3470;

    // 0x140e070bc: sub rdx, rcx
    rdx = t120;

    // 0x140e070c3: add rdx, rcx
    rdx = v7880;

    // 0x140e070cd: mov rcx, qword ptr [rbp - 0x40]
    rcx = v6120;

    // 0x140e070e2: mov rcx, qword ptr [rbp - 0x60]
    rcx = v6051;

    // 0x140e070e6: imul rbx, rcx
    rbx = v8016;

    // 0x140e070f4: mov r12, qword ptr [rbp - 0x78]
    r12 = v6003;

    // 0x140e07106: add r9, rdi
    r9 = v8038;

    // 0x140e07109: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6029;

    // 0x140e0710d: imul r9, rdx
    r9 = v8040;

    // 0x140e07121: imul r8, rcx
    r8 = v8064;

    // 0x140e07125: or rcx, rdx
    rcx = v8024;

    // 0x140e07128: mov r11, qword ptr [rbp - 0x38]
    r11 = v2807;

    // 0x140e0712c: mov r14, qword ptr [rbp - 0x48]
    r14 = v5244;

    // 0x140e07133: imul rcx, r11
    rcx = v8087;

    // 0x140e07141: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2809;

    // 0x140e07162: mov r14, qword ptr [rbp - 0x70]
    r14 = v7290;

    // 0x140e0716a: add rdx, r10
    rdx = v8148;

    // 0x140e0716d: sub r11, r10
    r11 = v8138;

    // 0x140e07170: mov r10, qword ptr [rbp - 0x58]
    r10 = v7241;

    // 0x140e07178: add r11, rdx
    r11 = v8152;

    // 0x140e0718a: add rax, qword ptr [rbp - 0xa0]
    rax = v3706;

    // 0x140e07198: mov rax, qword ptr [rbp - 0x108]
    rax = v3483;

    // 0x140e0719f: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3511;

    // 0x140e071a6: sub rcx, rax
    rcx = t121;

    // 0x140e071ad: mov r11, r10
    r11 = v8168;

    // 0x140e071b0: add rcx, rax
    rcx = v8216;

    // 0x140e071c2: mov rdx, qword ptr [rbp - 0x118]
    rdx = v3498;

    // 0x140e071c9: mov rax, rdx
    rax = v8268;

    // 0x140e071cc: and rax, 0xffffffffffffff00
    rax = t122;

    // 0x140e071d6: or rcx, rax
    rcx = t123;

    // 0x140e071d9: sub rdx, rcx
    rdx = t124;

    // 0x140e071dc: imul r13, rdx
    r13 = v8288;

    // 0x140e071e0: mov r10, qword ptr [rbp - 0x50]
    r10 = v5212;

    // 0x140e071e4: sub r10, rcx
    r10 = t125;

    // 0x140e071e7: sub r10, r13
    r10 = t126;

    // 0x140e071ea: imul r10, r14
    r10 = v8310;

    // 0x140e071ee: lea rax, [rcx + r13]
    rax = t127;

    // 0x140e071f2: sub rdx, r13
    rdx = t128;

    // 0x140e071f5: add rax, r10
    rax = t129;

    // 0x140e071f8: sub rdx, r10
    rdx = t130;

    // 0x140e071ff: add rdx, rax
    rdx = v8332;

    // 0x140e07209: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5870;

    // 0x140e07249: imul rcx, qword ptr [rbp - 0x30]
    rcx = v8426;

    // 0x140e07251: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6599;

    // 0x140e07259: sub rdi, rdx
    rdi = v8438;

    // 0x140e0725c: mov rsi, rdx
    rsi = v8448;

    // 0x140e07270: add rax, qword ptr [rbp - 0x90]
    rax = v2805;

    // 0x140e07280: add rax, rsi
    rax = v8500;

    // 0x140e07283: add rax, rdx
    rax = v8508;

    // 0x140e07297: mov r12, r15
    r12 = v7907;

    // 0x140e072a1: pop rbp
    rbp = v2057;

    // 0x1404789de: mov rsp, r12
    rsp = v8542;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7353;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7933;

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
    r9 = v7985;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8174;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8197;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8234;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8352;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8576;

    // 0x14014ff7b: mov rax, rcx
    rax = v8570;

    // 0x14014ff88: mov r10, rsi
    r10 = v8704;

    // 0x14014ff8b: imul r10, r8
    r10 = t131;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8712;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t132;

    // 0x14014ff96: mov rcx, r10
    rcx = v8712;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t133;

    // 0x14014ff9d: shr rbx, cl
    rbx = t134;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8626;

    // 0x14014ffa3: xor rbx, r10
    rbx = t135;

    // 0x14014ffa6: imul rbx, r8
    rbx = t136;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t137;

    // 0x14014ffad: shl rax, 0x30
    rax = t138;

    // 0x14014ffb1: or rax, r9
    rax = t139;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t140;

    // 0x14014ffc9: neg rcx
    rcx = t141;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t142;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t143;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t144;

    // 0x14014fff8: imul rdx, rbx
    rdx = t145;

    // 0x140150003: sub r9, rdx
    r9 = t146;

    // 0x140150006: mov rdx, rax
    rdx = v8768;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t147;
    *(uint8_t*)0x7fff001fee4e = t148;
    *(uint8_t*)0x7fff001fee4d = t149;
    *(uint8_t*)0x7fff001fee4c = t150;
    *(uint8_t*)0x7fff001fee4b = t151;
    *(uint8_t*)0x7fff001fee4a = t152;
    *(uint8_t*)0x7fff001fee49 = t153;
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
    *(uint8_t*)0x7fff001fee77 = t154;
    *(uint8_t*)0x7fff001fee76 = t155;
    *(uint8_t*)0x7fff001fee75 = t156;
    *(uint8_t*)0x7fff001fee74 = t157;
    *(uint8_t*)0x7fff001fee73 = t158;
    *(uint8_t*)0x7fff001fee72 = t159;
    *(uint8_t*)0x7fff001fee71 = t160;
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
    *(uint8_t*)0x7fff001fee97 = t161;
    *(uint8_t*)0x7fff001fee96 = t162;
    *(uint8_t*)0x7fff001fee95 = t163;
    *(uint8_t*)0x7fff001fee94 = t164;
    *(uint8_t*)0x7fff001fee93 = t165;
    *(uint8_t*)0x7fff001fee92 = t166;
    *(uint8_t*)0x7fff001fee91 = t167;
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
    *(uint8_t*)0x7fff001feecf = t168;
    *(uint8_t*)0x7fff001feece = t169;
    *(uint8_t*)0x7fff001feecd = t170;
    *(uint8_t*)0x7fff001feecc = t171;
    *(uint8_t*)0x7fff001feecb = t172;
    *(uint8_t*)0x7fff001feeca = t173;
    *(uint8_t*)0x7fff001feec9 = t174;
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
    *(uint8_t*)0x7fff001fee27 = t175;
    *(uint8_t*)0x7fff001fee26 = t176;
    *(uint8_t*)0x7fff001fee25 = t177;
    *(uint8_t*)0x7fff001fee24 = t178;
    *(uint8_t*)0x7fff001fee23 = t179;
    *(uint8_t*)0x7fff001fee22 = t180;
    *(uint8_t*)0x7fff001fee21 = t181;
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
    *(uint8_t*)0x7fff001fef2f = t182;
    *(uint8_t*)0x7fff001fef2e = t183;
    *(uint8_t*)0x7fff001fef2d = t184;
    *(uint8_t*)0x7fff001fef2c = t185;
    *(uint8_t*)0x7fff001fef2b = t186;
    *(uint8_t*)0x7fff001fef2a = t187;
    *(uint8_t*)0x7fff001fef29 = t188;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t189;
    *(uint8_t*)0x7fff001fef3e = t190;
    *(uint8_t*)0x7fff001fef3d = t191;
    *(uint8_t*)0x7fff001fef3c = t192;
    *(uint8_t*)0x7fff001fef3b = t193;
    *(uint8_t*)0x7fff001fef3a = t194;
    *(uint8_t*)0x7fff001fef39 = t195;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t196;
    *(uint8_t*)0x7fff001fef46 = t197;
    *(uint8_t*)0x7fff001fef45 = t198;
    *(uint8_t*)0x7fff001fef44 = t199;
    *(uint8_t*)0x7fff001fef43 = t200;
    *(uint8_t*)0x7fff001fef42 = t201;
    *(uint8_t*)0x7fff001fef41 = t202;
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
    *(uint8_t*)0x7fff001fef67 = t203;
    *(uint8_t*)0x7fff001fef66 = t204;
    *(uint8_t*)0x7fff001fef65 = t205;
    *(uint8_t*)0x7fff001fef64 = t206;
    *(uint8_t*)0x7fff001fef63 = t207;
    *(uint8_t*)0x7fff001fef62 = t208;
    *(uint8_t*)0x7fff001fef61 = t209;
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
    *(uint8_t*)0x7fff001fef97 = t210;
    *(uint8_t*)0x7fff001fef96 = t211;
    *(uint8_t*)0x7fff001fef95 = t212;
    *(uint8_t*)0x7fff001fef94 = t213;
    *(uint8_t*)0x7fff001fef93 = t214;
    *(uint8_t*)0x7fff001fef92 = t215;
    *(uint8_t*)0x7fff001fef91 = t216;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t217;
    *(uint8_t*)0x7fff001fef9e = t218;
    *(uint8_t*)0x7fff001fef9d = t219;
    *(uint8_t*)0x7fff001fef9c = t220;
    *(uint8_t*)0x7fff001fef9b = t221;
    *(uint8_t*)0x7fff001fef9a = t222;
    *(uint8_t*)0x7fff001fef99 = t223;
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
    *(uint8_t*)0x7fff001fefb7 = t224;
    *(uint8_t*)0x7fff001fefb6 = t225;
    *(uint8_t*)0x7fff001fefb5 = t226;
    *(uint8_t*)0x7fff001fefb4 = t227;
    *(uint8_t*)0x7fff001fefb3 = t228;
    *(uint8_t*)0x7fff001fefb2 = t229;
    *(uint8_t*)0x7fff001fefb1 = t230;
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

    // 0x14040e0f6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1428f547e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1428f548c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1428f54a1: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x140e060f5: push rbp
    *(uint8_t*)0x7fff001fee37 = t203;
    *(uint8_t*)0x7fff001fee36 = t204;
    *(uint8_t*)0x7fff001fee35 = t205;
    *(uint8_t*)0x7fff001fee34 = t206;
    *(uint8_t*)0x7fff001fee33 = t207;
    *(uint8_t*)0x7fff001fee32 = t208;
    *(uint8_t*)0x7fff001fee31 = t209;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140e06132: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2822;

    // 0x140e061dd: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = 0x16;
    *(uint8_t*)0x7fff001fedce = 0xfd;
    *(uint8_t*)0x7fff001fedcd = 0x2f;
    *(uint8_t*)0x7fff001fedcc = 0x5b;
    *(uint8_t*)0x7fff001fedcb = 0xe2;
    *(uint8_t*)0x7fff001fedca = 0x82;
    *(uint8_t*)0x7fff001fedc9 = 0x18;
    *(uint64_t*)0x7fff001fedc8 = v2962;

    // 0x140e06230: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e06248: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v3141;

    // 0x140e06256: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x19da33f6f72ab835;

    // 0x140e06259: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140e0626a: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x19da33f6f72ab836;

    // 0x140e0627e: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x6a71c61a80719f56;

    // 0x140e06285: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v3213;

    // 0x140e06293: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x6a71c61a80719f55;

    // 0x140e06299: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x140e062a6: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v2805;

    // 0x140e062b0: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v3257;

    // 0x140e062c5: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v3194;

    // 0x140e062d3: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v3328;

    // 0x140e0630a: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t231;
    *(uint8_t*)0x7fff001fed26 = t232;
    *(uint8_t*)0x7fff001fed25 = t233;
    *(uint8_t*)0x7fff001fed24 = t234;
    *(uint8_t*)0x7fff001fed23 = t235;
    *(uint8_t*)0x7fff001fed22 = t236;
    *(uint8_t*)0x7fff001fed21 = t237;
    *(uint64_t*)0x7fff001fed20 = v3386;

    // 0x140e06315: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0xd0;
    *(uint8_t*)0x7fff001fed8e = 0xed;
    *(uint8_t*)0x7fff001fed8d = 0x7d;
    *(uint8_t*)0x7fff001fed8c = 0x8;
    *(uint8_t*)0x7fff001fed8b = 0x29;
    *(uint8_t*)0x7fff001fed8a = 0x95;
    *(uint8_t*)0x7fff001fed89 = 0x34;
    *(uint64_t*)0x7fff001fed88 = v3405;

    // 0x140e06321: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t238;
    *(uint8_t*)0x7fff001fed56 = t239;
    *(uint8_t*)0x7fff001fed55 = t240;
    *(uint8_t*)0x7fff001fed54 = t241;
    *(uint8_t*)0x7fff001fed53 = t242;
    *(uint8_t*)0x7fff001fed52 = t243;
    *(uint8_t*)0x7fff001fed51 = t244;
    *(uint64_t*)0x7fff001fed50 = v3418;

    // 0x140e0632d: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t245;
    *(uint8_t*)0x7fff001fedae = t246;
    *(uint8_t*)0x7fff001fedad = t247;
    *(uint8_t*)0x7fff001fedac = t248;
    *(uint8_t*)0x7fff001fedab = t249;
    *(uint8_t*)0x7fff001fedaa = t250;
    *(uint8_t*)0x7fff001feda9 = t251;
    *(uint64_t*)0x7fff001feda8 = v3431;

    // 0x140e06339: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t252;
    *(uint8_t*)0x7fff001fed4e = t253;
    *(uint8_t*)0x7fff001fed4d = t254;
    *(uint8_t*)0x7fff001fed4c = t255;
    *(uint8_t*)0x7fff001fed4b = t256;
    *(uint8_t*)0x7fff001fed4a = t257;
    *(uint8_t*)0x7fff001fed49 = t258;
    *(uint64_t*)0x7fff001fed48 = v3444;

    // 0x140e06348: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t259;
    *(uint8_t*)0x7fff001fed5e = t260;
    *(uint8_t*)0x7fff001fed5d = t261;
    *(uint8_t*)0x7fff001fed5c = t262;
    *(uint8_t*)0x7fff001fed5b = t263;
    *(uint8_t*)0x7fff001fed5a = t264;
    *(uint8_t*)0x7fff001fed59 = t265;
    *(uint64_t*)0x7fff001fed58 = v3457;

    // 0x140e06357: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t266;
    *(uint8_t*)0x7fff001fed3e = t267;
    *(uint8_t*)0x7fff001fed3d = t268;
    *(uint8_t*)0x7fff001fed3c = t269;
    *(uint8_t*)0x7fff001fed3b = t270;
    *(uint8_t*)0x7fff001fed3a = t271;
    *(uint8_t*)0x7fff001fed39 = t272;
    *(uint64_t*)0x7fff001fed38 = v3470;

    // 0x140e06366: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t273;
    *(uint8_t*)0x7fff001fed2e = t274;
    *(uint8_t*)0x7fff001fed2d = t275;
    *(uint8_t*)0x7fff001fed2c = t276;
    *(uint8_t*)0x7fff001fed2b = t277;
    *(uint8_t*)0x7fff001fed2a = t278;
    *(uint8_t*)0x7fff001fed29 = t279;
    *(uint64_t*)0x7fff001fed28 = v3483;

    // 0x140e0637d: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t280;
    *(uint8_t*)0x7fff001fed1e = t281;
    *(uint8_t*)0x7fff001fed1d = t282;
    *(uint8_t*)0x7fff001fed1c = t283;
    *(uint8_t*)0x7fff001fed1b = t284;
    *(uint8_t*)0x7fff001fed1a = t285;
    *(uint8_t*)0x7fff001fed19 = t286;
    *(uint64_t*)0x7fff001fed18 = v3498;

    // 0x140e0638c: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x31;
    *(uint8_t*)0x7fff001fed36 = 0x6c;
    *(uint8_t*)0x7fff001fed35 = 0xde;
    *(uint8_t*)0x7fff001fed34 = 0x7;
    *(uint8_t*)0x7fff001fed33 = 0x8;
    *(uint8_t*)0x7fff001fed32 = 0x17;
    *(uint8_t*)0x7fff001fed31 = 0x5c;
    *(uint64_t*)0x7fff001fed30 = v3511;

    // 0x140e063aa: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v2807;

    // 0x140e063b4: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v3543;

    // 0x140e063c6: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3572;

    // 0x140e063ca: cmp rsi, rcx
    *(bytes<0>*)<sym> = v3563;

    // 0x140e06409: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xe9f80c3bfb26b6a0;

    // 0x140e06420: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v3374;

    // 0x140e0642a: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xf0;
    *(uint64_t*)0x7fff001fed90 = v3706;

    // 0x140e06441: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0xb7;
    *(uint8_t*)0x7fff001fedb6 = 0x35;
    *(uint8_t*)0x7fff001fedb5 = 0xbe;
    *(uint8_t*)0x7fff001fedb4 = 0xcd;
    *(uint8_t*)0x7fff001fedb3 = 0x61;
    *(uint8_t*)0x7fff001fedb2 = 0xc4;
    *(uint8_t*)0x7fff001fedb1 = 0x7f;
    *(uint64_t*)0x7fff001fedb0 = v2809;

    // 0x140e0646d: mov qword ptr [rbp - 0x70], rbx
    *(uint64_t*)0x7fff001fedc0 = v3681;

    // 0x140e0647f: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3849;

    // 0x140e064a0: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t287;
    *(uint8_t*)0x7fff001fedf6 = t288;
    *(uint8_t*)0x7fff001fedf5 = t289;
    *(uint8_t*)0x7fff001fedf4 = t290;
    *(uint8_t*)0x7fff001fedf3 = t291;
    *(uint8_t*)0x7fff001fedf2 = t292;
    *(uint8_t*)0x7fff001fedf1 = t293;
    *(uint64_t*)0x7fff001fedf0 = v3885;

    // 0x140e064c8: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v2673;

    // 0x140e064f3: cmp bx, r9w
    *(bytes<0>*)<sym> = 0xc001;

    // 0x140e06505: cmp di, r11w
    *(bytes<0>*)<sym> = 0x2fff;

    // 0x140e0650f: test r12d, 0x3fff
    *(bytes<0>*)<sym> = 0x2fff;

    // 0x140e0651b: cmp r10w, di
    *(bytes<0>*)<sym> = 0xd001;

    // 0x140e06526: mov dword ptr [r15 + rdi], edx
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint32_t*)0x7fff001ff034 = 0x0;

    // 0x140e0654b: mov dword ptr [r8 + rax], edx
    *(uint8_t*)0x4b = 0x0;
    *(uint8_t*)0x4a = 0x0;
    *(uint8_t*)0x49 = 0x0;
    *(uint8_t*)0x48 = 0x0;
    *(uint32_t*)0x48 = 0x0;

    // 0x140e065bd: cmp rax, qword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = v4290;

    // 0x140e065dc: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4322;

    // 0x140e065e7: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4352;

    // 0x140e0661f: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v4414;

    // 0x140e0675c: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v4773;

    // 0x140e06799: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v4845;

    // 0x140e067ed: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v4949;

    // 0x140e067fa: cmp r10, r13
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e06842: cmp qword ptr [rbp - 0x48], r8
    *(bytes<0>*)<sym> = v4845;

    // 0x140e0684d: mov qword ptr [r14 + r12], rcx
    *(uint8_t*)0x7fff001fed9f = 0x22;
    *(uint8_t*)0x7fff001fed9e = 0x79;
    *(uint8_t*)0x7fff001fed9d = 0x83;
    *(uint8_t*)0x7fff001fed9c = 0xcc;
    *(uint8_t*)0x7fff001fed9b = 0xaa;
    *(uint8_t*)0x7fff001fed9a = 0x92;
    *(uint8_t*)0x7fff001fed99 = 0x70;
    *(uint64_t*)0x7fff001fed98 = v5115;

    // 0x140e06851: cmp r9, r8
    *(bytes<0>*)<sym> = v4887;

    // 0x140e0687a: cmp r13, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e068b9: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5212;

    // 0x140e06944: cmp rdx, rsi
    *(bytes<0>*)<sym> = v5312;

    // 0x140e0694a: cmp rdi, rsi
    *(bytes<0>*)<sym> = v5410;

    // 0x140e0695f: cmp rax, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e06973: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0xa3;
    *(uint8_t*)0x7fff001fed66 = 0x8;
    *(uint8_t*)0x7fff001fed65 = 0x4a;
    *(uint8_t*)0x7fff001fed64 = 0x55;
    *(uint8_t*)0x7fff001fed63 = 0x6d;
    *(uint8_t*)0x7fff001fed62 = 0x7b;
    *(uint8_t*)0x7fff001fed61 = 0x1f;
    *(uint64_t*)0x7fff001fed60 = v5516;

    // 0x140e0697d: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0x2;
    *(uint8_t*)0x7fff001fedee = 0x10;
    *(uint8_t*)0x7fff001feded = 0x1b;
    *(uint8_t*)0x7fff001fedec = 0x73;
    *(uint8_t*)0x7fff001fedeb = 0xc4;
    *(uint8_t*)0x7fff001fedea = 0x9d;
    *(uint8_t*)0x7fff001fede9 = 0x53;
    *(uint64_t*)0x7fff001fede8 = v5244;

    // 0x140e06aa2: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x6c;
    *(uint8_t*)0x7fff001fee16 = 0xc;
    *(uint8_t*)0x7fff001fee15 = 0x1d;
    *(uint8_t*)0x7fff001fee14 = 0x68;
    *(uint8_t*)0x7fff001fee13 = 0xe6;
    *(uint8_t*)0x7fff001fee12 = 0xf5;
    *(uint8_t*)0x7fff001fee11 = 0xd1;
    *(uint64_t*)0x7fff001fee10 = v5870;

    // 0x140e06af1: mov qword ptr [rcx + r12], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v5620;

    // 0x140e06b09: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x4713f7a5cbbf90e6;

    // 0x140e06b19: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6003;

    // 0x140e06b2a: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6029;

    // 0x140e06b35: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6051;

    // 0x140e06b6c: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x68;
    *(uint8_t*)0x7fff001fedf6 = 0x31;
    *(uint8_t*)0x7fff001fedf5 = 0x5b;
    *(uint8_t*)0x7fff001fedf4 = 0x84;
    *(uint8_t*)0x7fff001fedf3 = 0xb3;
    *(uint8_t*)0x7fff001fedf2 = 0x35;
    *(uint8_t*)0x7fff001fedf1 = 0x44;
    *(uint64_t*)0x7fff001fedf0 = v6120;

    // 0x140e06c64: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6415;

    // 0x140e06c6f: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0xfe;
    *(uint8_t*)0x7fff001fed6e = 0xfb;
    *(uint8_t*)0x7fff001fed6d = 0xb5;
    *(uint8_t*)0x7fff001fed6c = 0x7f;
    *(uint8_t*)0x7fff001fed6b = 0x7d;
    *(uint8_t*)0x7fff001fed6a = 0x9d;
    *(uint8_t*)0x7fff001fed69 = 0xf3;
    *(uint64_t*)0x7fff001fed68 = v6432;

    // 0x140e06c86: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5200;

    // 0x140e06cc2: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0xe3;
    *(uint8_t*)0x7fff001fed76 = 0xee;
    *(uint8_t*)0x7fff001fed75 = 0xb3;
    *(uint8_t*)0x7fff001fed74 = 0xf8;
    *(uint8_t*)0x7fff001fed73 = 0x8e;
    *(uint8_t*)0x7fff001fed72 = 0x64;
    *(uint8_t*)0x7fff001fed71 = 0x4c;
    *(uint64_t*)0x7fff001fed70 = v6537;

    // 0x140e06cf8: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6599;

    // 0x140e06ea1: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x4f;
    *(uint8_t*)0x7fff001fee0e = 0x8a;
    *(uint8_t*)0x7fff001fee0d = 0x35;
    *(uint8_t*)0x7fff001fee0c = 0x45;
    *(uint8_t*)0x7fff001fee0b = 0x5b;
    *(uint8_t*)0x7fff001fee0a = 0x50;
    *(uint8_t*)0x7fff001fee09 = 0xae;
    *(uint64_t*)0x7fff001fee08 = v7111;

    // 0x140e06f2b: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7290;

    // 0x140e06f46: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7241;

    // 0x140e06f9a: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t294;
    *(uint8_t*)0x7fff001fedae = t295;
    *(uint8_t*)0x7fff001fedad = t296;
    *(uint8_t*)0x7fff001fedac = t297;
    *(uint8_t*)0x7fff001fedab = t298;
    *(uint8_t*)0x7fff001fedaa = t299;
    *(uint8_t*)0x7fff001feda9 = t300;
    *(uint64_t*)0x7fff001feda8 = v7462;

    // 0x140e06fa9: or eax, r15d
    *(bytes<0>*)<sym> = t301;

    // 0x140e06fac: add r11d, r14d
    *(bytes<0>*)<sym> = t302;

    // 0x140e06fb5: sub r11d, eax
    *(bytes<0>*)<sym> = t303;

    // 0x140e06fbe: mov edx, r15d
    *(bytes<0>*)<sym> = t301;

    // 0x140e06fc1: and edx, r9d
    *(bytes<0>*)<sym> = t304;

    // 0x140e06fc4: and ecx, r9d
    *(bytes<0>*)<sym> = t305;

    // 0x140e06fc7: and r11d, r9d
    *(bytes<0>*)<sym> = t306;

    // 0x140e06fd1: mov r10d, esi
    *(bytes<0>*)<sym> = t307;

    // 0x140e06fd4: and r10d, r9d
    *(bytes<0>*)<sym> = t308;

    // 0x140e06fde: lea eax, [r8 + rsi]
    *(bytes<0>*)<sym> = t307;

    // 0x140e06fe2: or esi, r8d
    *(bytes<0>*)<sym> = t307;

    // 0x140e06fe7: cmp edx, ecx
    *(bytes<0>*)<sym> = t309;

    // 0x140e06fef: cmp r11d, ecx
    *(bytes<0>*)<sym> = t310;

    // 0x140e06ff5: add eax, edi
    *(bytes<0>*)<sym> = t311;

    // 0x140e06ff9: and ecx, r9d
    *(bytes<0>*)<sym> = t312;

    // 0x140e06ffc: sub eax, esi
    *(bytes<0>*)<sym> = t313;

    // 0x140e06ffe: sub eax, ebx
    *(bytes<0>*)<sym> = t314;

    // 0x140e07000: and r9d, eax
    *(bytes<0>*)<sym> = t315;

    // 0x140e07015: or edx, r15d
    *(bytes<0>*)<sym> = t316;

    // 0x140e0701a: cmp r10d, ecx
    *(bytes<0>*)<sym> = t317;

    // 0x140e07020: add r8d, edi
    *(bytes<0>*)<sym> = t318;

    // 0x140e07026: test r8d, 0xffffff
    *(bytes<0>*)<sym> = t319;

    // 0x140e07031: and r10d, edi
    *(bytes<0>*)<sym> = t320;

    // 0x140e07034: or r10d, eax
    *(bytes<0>*)<sym> = t321;

    // 0x140e07039: cmp r9d, ecx
    *(bytes<0>*)<sym> = t322;

    // 0x140e0703f: add esi, ebx
    *(bytes<0>*)<sym> = t323;

    // 0x140e07041: neg esi
    *(bytes<0>*)<sym> = t324;

    // 0x140e07045: test esi, 0xffffff
    *(bytes<0>*)<sym> = t325;

    // 0x140e0704e: and ecx, ebx
    *(bytes<0>*)<sym> = t326;

    // 0x140e07050: or ecx, eax
    *(bytes<0>*)<sym> = t327;

    // 0x140e07052: add ecx, edx
    *(bytes<0>*)<sym> = t328;

    // 0x140e07054: add r14d, r15d
    *(bytes<0>*)<sym> = t316;

    // 0x140e07057: add r14d, r10d
    *(bytes<0>*)<sym> = t329;

    // 0x140e0705a: sub r14d, ecx
    *(bytes<0>*)<sym> = t330;

    // 0x140e07094: mov qword ptr [r15], rax
    *(uint8_t*)0x7fff001fee47 = 0x4f;
    *(uint8_t*)0x7fff001fee46 = 0x8a;
    *(uint8_t*)0x7fff001fee45 = 0x35;
    *(uint8_t*)0x7fff001fee44 = 0x45;
    *(uint8_t*)0x7fff001fee43 = 0x5b;
    *(uint8_t*)0x7fff001fee42 = 0x50;
    *(uint8_t*)0x7fff001fee41 = 0xae;
    *(uint64_t*)0x7fff001fee40 = v7909;

    // 0x140e07097: mov qword ptr [r15 + 8], r12
    *(uint8_t*)0x7fff001fee4f = t331;
    *(uint8_t*)0x7fff001fee4e = t332;
    *(uint8_t*)0x7fff001fee4d = t333;
    *(uint8_t*)0x7fff001fee4c = t334;
    *(uint8_t*)0x7fff001fee4b = t335;
    *(uint8_t*)0x7fff001fee4a = t336;
    *(uint8_t*)0x7fff001fee49 = t337;
    *(uint64_t*)0x7fff001fee48 = v7353;

    // 0x140e070a2: mov qword ptr [r15 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t338;
    *(uint8_t*)0x7fff001fee76 = t339;
    *(uint8_t*)0x7fff001fee75 = t340;
    *(uint8_t*)0x7fff001fee74 = t341;
    *(uint8_t*)0x7fff001fee73 = t342;
    *(uint8_t*)0x7fff001fee72 = t343;
    *(uint8_t*)0x7fff001fee71 = t344;
    *(uint64_t*)0x7fff001fee70 = v7933;

    // 0x140e070c6: mov qword ptr [r15 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t345;
    *(uint8_t*)0x7fff001fef2e = t346;
    *(uint8_t*)0x7fff001fef2d = t347;
    *(uint8_t*)0x7fff001fef2c = t348;
    *(uint8_t*)0x7fff001fef2b = t349;
    *(uint8_t*)0x7fff001fef2a = t350;
    *(uint8_t*)0x7fff001fef29 = t351;
    *(uint64_t*)0x7fff001fef28 = v7985;

    // 0x140e0717b: mov qword ptr [r15 + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8174;

    // 0x140e07191: mov qword ptr [r15 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x7f;
    *(uint8_t*)0x7fff001fef3c = 0xff;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x1f;
    *(uint8_t*)0x7fff001fef39 = 0xf0;
    *(uint64_t*)0x7fff001fef38 = v8197;

    // 0x140e071b3: mov qword ptr [r15 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t352;
    *(uint8_t*)0x7fff001fef46 = t353;
    *(uint8_t*)0x7fff001fef45 = t354;
    *(uint8_t*)0x7fff001fef44 = t355;
    *(uint8_t*)0x7fff001fef43 = t356;
    *(uint8_t*)0x7fff001fef42 = t357;
    *(uint8_t*)0x7fff001fef41 = t358;
    *(uint64_t*)0x7fff001fef40 = v8234;

    // 0x140e07202: mov qword ptr [r15 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t359;
    *(uint8_t*)0x7fff001fefb6 = t360;
    *(uint8_t*)0x7fff001fefb5 = t361;
    *(uint8_t*)0x7fff001fefb4 = t362;
    *(uint8_t*)0x7fff001fefb3 = t363;
    *(uint8_t*)0x7fff001fefb2 = t364;
    *(uint8_t*)0x7fff001fefb1 = t365;
    *(uint64_t*)0x7fff001fefb0 = v8352;

    // 0x140e07224: mov qword ptr [r15 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8391;

    // 0x1404789e1: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0x89;
    *(uint64_t*)0x7fff001fee38 = 0x1404789e6;

    // 0x1404789ee: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0x89;
    *(uint64_t*)0x7fff001feff8 = 0x1404789f2;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t366;
    *(uint8_t*)0x7fff001feff6 = t367;
    *(uint8_t*)0x7fff001feff5 = t368;
    *(uint8_t*)0x7fff001feff4 = t369;
    *(uint8_t*)0x7fff001feff3 = t370;
    *(uint8_t*)0x7fff001feff2 = t371;
    *(uint8_t*)0x7fff001feff1 = t372;
    *(uint64_t*)0x7fff001feff0 = v8582;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t373;
    *(uint8_t*)0x7fff001fefee = t374;
    *(uint8_t*)0x7fff001fefed = t375;
    *(uint8_t*)0x7fff001fefec = t376;
    *(uint8_t*)0x7fff001fefeb = t377;
    *(uint8_t*)0x7fff001fefea = t378;
    *(uint8_t*)0x7fff001fefe9 = t379;
    *(uint64_t*)0x7fff001fefe8 = v8590;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t380;
    *(uint8_t*)0x7fff001fefe6 = t381;
    *(uint8_t*)0x7fff001fefe5 = t382;
    *(uint8_t*)0x7fff001fefe4 = t383;
    *(uint8_t*)0x7fff001fefe3 = t384;
    *(uint8_t*)0x7fff001fefe2 = t385;
    *(uint8_t*)0x7fff001fefe1 = t386;
    *(uint64_t*)0x7fff001fefe0 = v8622;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t387;
    *(uint8_t*)0x7fff001fefde = t388;
    *(uint8_t*)0x7fff001fefdd = t389;
    *(uint8_t*)0x7fff001fefdc = t390;
    *(uint8_t*)0x7fff001fefdb = t391;
    *(uint8_t*)0x7fff001fefda = t392;
    *(uint8_t*)0x7fff001fefd9 = t393;
    *(uint64_t*)0x7fff001fefd8 = v8620;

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
    *(uint8_t*)0x0 = t394;
    *(uint8_t*)0x0 = t394;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t395;
    *(uint8_t*)0x0 = t395;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t396;
    *(uint8_t*)0x0 = t396;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t397;
    *(uint8_t*)0x0 = t397;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t398;
    *(uint8_t*)0x0 = t398;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t399;
    *(uint8_t*)0x0 = t399;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t400;
    *(uint8_t*)0x0 = t400;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t401;
    *(uint8_t*)0x0 = t401;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t402;
    *(uint8_t*)0x0 = t402;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t403;
    *(uint8_t*)0x0 = t403;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t404;
    *(uint8_t*)0x0 = t404;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t405;
    *(uint8_t*)0x0 = t405;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t406;
    *(uint8_t*)0x0 = t406;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t407;
    *(uint8_t*)0x0 = t407;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t408;
    *(uint8_t*)0x0 = t408;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t409;
    *(uint8_t*)0x0 = t409;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t410;
    *(uint8_t*)0x0 = t410;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t411;
    *(uint8_t*)0x0 = t411;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t412;
    *(uint8_t*)0x0 = t412;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t413;
    *(uint8_t*)0x0 = t413;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t414;
    *(uint8_t*)0x0 = t414;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t415;
    *(uint8_t*)0x0 = t415;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t416;
    *(uint8_t*)0x0 = t416;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t417;
    *(uint8_t*)0x0 = t417;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t418;
    *(uint8_t*)0x0 = t418;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t419;
    *(uint8_t*)0x0 = t419;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t420;
    *(uint8_t*)0x0 = t420;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t421;
    *(uint8_t*)0x0 = t421;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t422;
    *(uint8_t*)0x0 = t422;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t423;
    *(uint8_t*)0x0 = t423;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t424;
    *(uint8_t*)0x0 = t424;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t425;
    *(uint8_t*)0x0 = t425;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t426;
    *(uint8_t*)0x0 = t426;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t427;
    *(uint8_t*)0x0 = t427;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t428;
    *(uint8_t*)0x0 = t428;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t429;
    *(uint8_t*)0x0 = t429;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t430;
    *(uint8_t*)0x0 = t430;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t431;
    *(uint8_t*)0x0 = t431;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t432;
    *(uint8_t*)0x0 = t432;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t433;
    *(uint8_t*)0x0 = t433;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t434;
    *(uint8_t*)0x0 = t434;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t435;
    *(uint8_t*)0x0 = t435;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t436;
    *(uint8_t*)0x0 = t436;
```
