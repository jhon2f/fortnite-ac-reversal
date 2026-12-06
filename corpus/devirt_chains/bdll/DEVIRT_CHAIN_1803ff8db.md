# Devirtualized pseudocode — chain bdll_1803ff8db

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ff8db` |
| seed | `0xa12a98ec58aef4d` |
| insns_emulated | `4000` |
| expected_insns | `1672` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc81c892fb47dd42a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1599 |
| raw mem_writes | 5977 |
| stmts after lifting | 3224 |
| constant-only writes before fold | 2091 |
| constant-only writes after fold  | 2091 |
| byte-stores coalesced | 165 |
| stmts killed by DCE | 1261 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.97 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xc81c892fb47dd42c
```

## CSE common sub-expressions

```
    t1 = (v4636 - v4414)
    t2 = (v4651 + v4526)
    t3 = (v4628 + v4659)
    t4 = (v4740 >> 0x24)
    t5 = zext<?>(v4749)
    t6 = (v4832 & v4821)
    t7 = concat(0x0, (((~(v4856) & ~(v4860)) == 1) ? 0x1 : 0x0))
    t8 = zext<?>(v4902)
    t9 = (v4903 << 0x24)
   t10 = (v4894 + v4905)
   t11 = (v4912 - v4798)
   t12 = (v6651 + 0x8)
   t13 = (v6659 & v6667)
   t14 = zext<?>(v6711)
   t15 = (v6712 << 0x24)
   t16 = (v6720 + v6728)
   t17 = (v6735 - v6268)
   t18 = (v6743 - v6676)
   t19 = (v6857 * v4487)
   t20 = (v6859 - v6874)
   t21 = (v6882 - v6853)
   t22 = (v6898 + v6890)
   t23 = (v8727 ^ v8723)
   t24 = (v8729 * v8723)
   t25 = (v8740 >> 0x3c)
   t26 = (v8768 >> 0x3c)
   t27 = zext<?>(v8779)
   t28 = (v8772 >> (zext<64>(extract<7:0>(v8742)) & 0x3f))
   t29 = (v8782 ^ v8736)
   t30 = (v8798 ^ v8796)
   t31 = (v8800 * v8796)
   t32 = (v8811 >> 0x3c)
   t33 = (v8820 >> 0x3c)
   t34 = zext<?>(v8831)
   t35 = (v8824 >> (zext<64>(extract<7:0>(v8813)) & 0x3f))
   t36 = (v8789 * v8723)
   t37 = (v8834 ^ v8807)
   t38 = (v8845 * v8796)
   t39 = (v8852 ^ v8841)
   t40 = concat(0xbaa2779ab93646, ((v8923 == 1) ? 0x1 : 0x0))
   t41 = (v8939 ^ v8937)
   t42 = (v8941 * v8937)
   t43 = (v8952 >> 0x3c)
   t44 = (v8961 >> 0x3c)
   t45 = zext<?>(v8972)
   t46 = (v8965 >> (zext<64>(extract<7:0>(v8954)) & 0x3f))
   t47 = (v8975 ^ v8948)
   t48 = (v8993 * v8937)
   t49 = (v9000 ^ v8841)
   t50 = concat(0x0, ((v9026 == 1) ? 0x1 : 0x0))
   t51 = (v9039 ^ v9037)
   t52 = (v9041 * v9037)
   t53 = (v9052 >> 0x3c)
   t54 = (v9061 >> 0x3c)
   t55 = zext<?>(v9072)
   t56 = (v9065 >> (zext<64>(extract<7:0>(v9054)) & 0x3f))
   t57 = (v9075 ^ v9048)
   t58 = (v9082 * v9037)
   t59 = zext<?>(v9093)
   t60 = concat(extract<63:8>(v9094), (((v8923 == 1) ? 0x1 : 0x0) & ((v9026 == 1) ? 0x1 : 0x0)))
   t61 = concat(extract<63:8>(v9094), 0x0)
   t62 = (v9089 ^ v8841)
   t63 = concat(0x0, ((v9132 == 1) ? 0x1 : 0x0))
   t64 = zext<?>(v9136)
   t65 = (v9148 ^ v9146)
   t66 = (v9150 * v9146)
   t67 = (v9161 >> 0x3c)
   t68 = (v9170 >> 0x3c)
   t69 = zext<?>(v9181)
   t70 = (v9174 >> (zext<64>(extract<7:0>(v9163)) & 0x3f))
   t71 = (v9184 ^ v9157)
   t72 = (v9210 * v9146)
   t73 = (v9217 ^ v8841)
   t74 = (v9239 - v8301)
   t75 = (v9241 - v8320)
   t76 = (v9273 + v9265)
   t77 = concat(extract<63:8>(v9395), 0x0)
   t78 = concat(extract<63:8>(v9395), 0x2a)
   t79 = (v9509 - v9511)
   t80 = (v9544 * v9546)
   t81 = (v9546 - v9537)
   t82 = (v9552 + v9560)
   t83 = (v9562 - v9617)
   t84 = (v9548 + v9682)
   t85 = (v9682 + v6859)
   t86 = (v9690 - v9613)
   t87 = (v9698 - v9613)
   t88 = (v9730 - v9764)
   t89 = (v9738 - v9764)
   t90 = (v9746 - v9764)
   t91 = (v9892 - v9885)
   t92 = (v9902 + v9894)
   t93 = (v9948 + v9942)
   t94 = (v9975 * v9977)
   t95 = zext<?>(v10248)
   t96 = concat(extract<63:8>(v10249), (((v9132 == 1) ? 0x1 : 0x0) & ((v8923 == 1) ? 0x1 : 0x0)))
   t97 = concat(extract<63:8>(v10249), 0x0)
   t98 = zext<?>(v10276)
   t99 = (v10914 - v10912)
  t100 = (v10924 + v10916)
  t101 = (v11373 * v11371)
  t102 = (v11379 >> 0x20)
  t103 = (v11388 >> 0x3c)
  t104 = (v11381 >> (zext<64>(extract<7:0>(v11390)) & 0x3f))
  t105 = (v11397 ^ v11375)
  t106 = (v11404 * v11371)
  t107 = (v11411 ^ v11369)
  t108 = (v11422 * v11415)
  t109 = -(v11424)
  t110 = (v11440 * v11415)
  t111 = -(v11442)
  t112 = (v11458 * v11415)
  t113 = -(v11460)
  t114 = (v11476 * v11415)
  t115 = -(v11478)
  t116 = (v11494 * v11415)
  t117 = (v11500 ^ v11369)
  t118 = (v11502 ^ v11496)
  t119 = (v11516 * v11415)
  t120 = (v11522 - v11518)
  t121 = extract<63:56>(v2059)
  t122 = extract<55:48>(v2059)
  t123 = extract<47:40>(v2059)
  t124 = extract<39:32>(v2059)
  t125 = extract<31:24>(v2059)
  t126 = extract<23:16>(v2059)
  t127 = extract<15:8>(v2059)
  t128 = extract<63:56>(v2050)
  t129 = extract<55:48>(v2050)
  t130 = extract<47:40>(v2050)
  t131 = extract<39:32>(v2050)
  t132 = extract<31:24>(v2050)
  t133 = extract<23:16>(v2050)
  t134 = extract<15:8>(v2050)
  t135 = extract<63:56>(v2056)
  t136 = extract<55:48>(v2056)
  t137 = extract<47:40>(v2056)
  t138 = extract<39:32>(v2056)
  t139 = extract<31:24>(v2056)
  t140 = extract<23:16>(v2056)
  t141 = extract<15:8>(v2056)
  t142 = extract<63:56>(v2048)
  t143 = extract<55:48>(v2048)
  t144 = extract<47:40>(v2048)
  t145 = extract<39:32>(v2048)
  t146 = extract<31:24>(v2048)
  t147 = extract<23:16>(v2048)
  t148 = extract<15:8>(v2048)
  t149 = extract<63:56>(v2049)
  t150 = extract<55:48>(v2049)
  t151 = extract<47:40>(v2049)
  t152 = extract<39:32>(v2049)
  t153 = extract<31:24>(v2049)
  t154 = extract<23:16>(v2049)
  t155 = extract<15:8>(v2049)
  t156 = extract<63:56>(v2055)
  t157 = extract<55:48>(v2055)
  t158 = extract<47:40>(v2055)
  t159 = extract<39:32>(v2055)
  t160 = extract<31:24>(v2055)
  t161 = extract<23:16>(v2055)
  t162 = extract<15:8>(v2055)
  t163 = extract<63:56>(v2054)
  t164 = extract<55:48>(v2054)
  t165 = extract<47:40>(v2054)
  t166 = extract<39:32>(v2054)
  t167 = extract<31:24>(v2054)
  t168 = extract<23:16>(v2054)
  t169 = extract<15:8>(v2054)
  t170 = extract<63:56>(v2051)
  t171 = extract<55:48>(v2051)
  t172 = extract<47:40>(v2051)
  t173 = extract<39:32>(v2051)
  t174 = extract<31:24>(v2051)
  t175 = extract<23:16>(v2051)
  t176 = extract<15:8>(v2051)
  t177 = extract<63:56>(v2247)
  t178 = extract<55:48>(v2247)
  t179 = extract<47:40>(v2247)
  t180 = extract<39:32>(v2247)
  t181 = extract<31:24>(v2247)
  t182 = extract<23:16>(v2247)
  t183 = extract<15:8>(v2247)
  t184 = extract<63:56>(v2058)
  t185 = extract<55:48>(v2058)
  t186 = extract<47:40>(v2058)
  t187 = extract<39:32>(v2058)
  t188 = extract<31:24>(v2058)
  t189 = extract<23:16>(v2058)
  t190 = extract<15:8>(v2058)
  t191 = extract<63:56>(v2053)
  t192 = extract<55:48>(v2053)
  t193 = extract<47:40>(v2053)
  t194 = extract<39:32>(v2053)
  t195 = extract<31:24>(v2053)
  t196 = extract<23:16>(v2053)
  t197 = extract<15:8>(v2053)
  t198 = extract<63:56>(v2057)
  t199 = extract<55:48>(v2057)
  t200 = extract<47:40>(v2057)
  t201 = extract<39:32>(v2057)
  t202 = extract<31:24>(v2057)
  t203 = extract<23:16>(v2057)
  t204 = extract<15:8>(v2057)
  t205 = extract<63:56>(v4459)
  t206 = extract<55:48>(v4459)
  t207 = extract<47:40>(v4459)
  t208 = extract<39:32>(v4459)
  t209 = extract<31:24>(v4459)
  t210 = extract<23:16>(v4459)
  t211 = extract<15:8>(v4459)
  t212 = extract<63:56>(v4487)
  t213 = extract<55:48>(v4487)
  t214 = extract<47:40>(v4487)
  t215 = extract<39:32>(v4487)
  t216 = extract<31:24>(v4487)
  t217 = extract<23:16>(v4487)
  t218 = extract<15:8>(v4487)
  t219 = extract<63:56>(v4500)
  t220 = extract<55:48>(v4500)
  t221 = extract<47:40>(v4500)
  t222 = extract<39:32>(v4500)
  t223 = extract<31:24>(v4500)
  t224 = extract<23:16>(v4500)
  t225 = extract<15:8>(v4500)
  t226 = extract<63:56>(v4513)
  t227 = extract<55:48>(v4513)
  t228 = extract<47:40>(v4513)
  t229 = extract<39:32>(v4513)
  t230 = extract<31:24>(v4513)
  t231 = extract<23:16>(v4513)
  t232 = extract<15:8>(v4513)
  t233 = extract<63:56>(v4539)
  t234 = extract<55:48>(v4539)
  t235 = extract<47:40>(v4539)
  t236 = extract<39:32>(v4539)
  t237 = extract<31:24>(v4539)
  t238 = extract<23:16>(v4539)
  t239 = extract<15:8>(v4539)
  t240 = extract<63:56>(v4578)
  t241 = extract<55:48>(v4578)
  t242 = extract<47:40>(v4578)
  t243 = extract<39:32>(v4578)
  t244 = extract<31:24>(v4578)
  t245 = extract<23:16>(v4578)
  t246 = extract<15:8>(v4578)
  t247 = extract<63:56>(v4485)
  t248 = extract<55:48>(v4485)
  t249 = extract<47:40>(v4485)
  t250 = extract<39:32>(v4485)
  t251 = extract<31:24>(v4485)
  t252 = extract<23:16>(v4485)
  t253 = extract<15:8>(v4485)
  t254 = extract<31:0>(v4742)
  t255 = extract<63:56>(v4750)
  t256 = extract<55:48>(v4750)
  t257 = extract<47:40>(v4750)
  t258 = extract<39:32>(v4750)
  t259 = extract<31:24>(v4742)
  t260 = extract<23:16>(v4742)
  t261 = extract<15:8>(v4742)
  t262 = -(v4840)
  t263 = extract<63:56>(v4840)
  t264 = extract<55:48>(v4840)
  t265 = extract<47:40>(v4840)
  t266 = extract<39:32>(v4840)
  t267 = extract<31:24>(v4840)
  t268 = extract<23:16>(v4840)
  t269 = extract<15:8>(v4840)
  t270 = extract<31:0>((v4750 + v4873))
  t271 = (v6669 - v4840)
  t272 = ((v4749 + concat(v4880, v4881, v4882, v4883)) + zext<?>(v6703))
  t273 = extract<63:56>(v6859)
  t274 = extract<55:48>(v6859)
  t275 = extract<47:40>(v6859)
  t276 = extract<39:32>(v6859)
  t277 = extract<31:24>(v6859)
  t278 = extract<23:16>(v6859)
  t279 = extract<15:8>(v6859)
  t280 = extract<31:0>(v8742)
  t281 = extract<31:0>(v8813)
  t282 = (v8908 - v8915)
  t283 = extract<31:0>(v8954)
  t284 = (v9004 - v9011)
  t285 = ((v9026 == 1) ? 0x1 : 0x0)
  t286 = extract<31:0>(v9028)
  t287 = extract<31:0>(v9054)
  t288 = extract<31:0>(v8931)
  t289 = (v9110 - v9117)
  t290 = extract<31:0>(v9134)
  t291 = extract<31:0>(v9163)
  t292 = extract<63:56>(v9221)
  t293 = extract<55:48>(v9221)
  t294 = extract<47:40>(v9221)
  t295 = extract<39:32>(v9221)
  t296 = extract<31:24>(v9221)
  t297 = extract<23:16>(v9221)
  t298 = extract<15:8>(v9221)
  t299 = extract<63:56>(v9395)
  t300 = extract<55:48>(v9395)
  t301 = extract<47:40>(v9395)
  t302 = extract<39:32>(v9395)
  t303 = extract<31:24>(v9395)
  t304 = extract<23:16>(v9395)
  t305 = extract<15:8>(v9395)
  t306 = extract<63:56>(v9956)
  t307 = extract<55:48>(v9956)
  t308 = extract<47:40>(v9956)
  t309 = extract<39:32>(v9956)
  t310 = extract<31:24>(v9956)
  t311 = extract<23:16>(v9956)
  t312 = extract<15:8>(v9956)
  t313 = extract<63:56>(v10182)
  t314 = extract<55:48>(v10182)
  t315 = extract<47:40>(v10182)
  t316 = extract<39:32>(v10182)
  t317 = extract<31:24>(v10182)
  t318 = extract<23:16>(v10182)
  t319 = extract<15:8>(v10182)
  t320 = extract<63:56>(v9525)
  t321 = extract<55:48>(v9525)
  t322 = extract<47:40>(v9525)
  t323 = extract<39:32>(v9525)
  t324 = extract<31:24>(v9525)
  t325 = extract<23:16>(v9525)
  t326 = extract<15:8>(v9525)
  t327 = extract<63:56>(v10374)
  t328 = extract<55:48>(v10374)
  t329 = extract<47:40>(v10374)
  t330 = extract<39:32>(v10374)
  t331 = extract<31:24>(v10374)
  t332 = extract<23:16>(v10374)
  t333 = extract<15:8>(v10374)
  t334 = extract<63:56>(v9987)
  t335 = extract<55:48>(v9987)
  t336 = extract<47:40>(v9987)
  t337 = extract<39:32>(v9987)
  t338 = extract<31:24>(v9987)
  t339 = extract<23:16>(v9987)
  t340 = extract<15:8>(v9987)
  t341 = extract<63:56>(v11231)
  t342 = extract<55:48>(v11231)
  t343 = extract<47:40>(v11231)
  t344 = extract<39:32>(v11231)
  t345 = extract<31:24>(v11231)
  t346 = extract<23:16>(v11231)
  t347 = extract<15:8>(v11231)
  t348 = extract<63:56>(v11235)
  t349 = extract<55:48>(v11235)
  t350 = extract<47:40>(v11235)
  t351 = extract<39:32>(v11235)
  t352 = extract<31:24>(v11235)
  t353 = extract<23:16>(v11235)
  t354 = extract<15:8>(v11235)
  t355 = extract<63:56>(v11251)
  t356 = extract<55:48>(v11251)
  t357 = extract<47:40>(v11251)
  t358 = extract<39:32>(v11251)
  t359 = extract<31:24>(v11251)
  t360 = extract<23:16>(v11251)
  t361 = extract<15:8>(v11251)
  t362 = extract<63:56>(v11209)
  t363 = extract<55:48>(v11209)
  t364 = extract<47:40>(v11209)
  t365 = extract<39:32>(v11209)
  t366 = extract<31:24>(v11209)
  t367 = extract<23:16>(v11209)
  t368 = extract<15:8>(v11209)
  t369 = extract<63:56>(v11243)
  t370 = extract<55:48>(v11243)
  t371 = extract<47:40>(v11243)
  t372 = extract<39:32>(v11243)
  t373 = extract<31:24>(v11243)
  t374 = extract<23:16>(v11243)
  t375 = extract<15:8>(v11243)
  t376 = extract<7:0>(v11518)
  t377 = (0x2 * extract<7:0>(v11518))
  t378 = (0x3 * extract<7:0>(v11518))
  t379 = (0x4 * extract<7:0>(v11518))
  t380 = (0x5 * extract<7:0>(v11518))
  t381 = (0x6 * extract<7:0>(v11518))
  t382 = (0x7 * extract<7:0>(v11518))
  t383 = (0x8 * extract<7:0>(v11518))
  t384 = (0x9 * extract<7:0>(v11518))
  t385 = (0xa * extract<7:0>(v11518))
  t386 = (0xb * extract<7:0>(v11518))
  t387 = (0xc * extract<7:0>(v11518))
  t388 = (0xd * extract<7:0>(v11518))
  t389 = (0xe * extract<7:0>(v11518))
  t390 = (0xf * extract<7:0>(v11518))
  t391 = (0x10 * extract<7:0>(v11518))
  t392 = (0x11 * extract<7:0>(v11518))
  t393 = (0x12 * extract<7:0>(v11518))
  t394 = (0x13 * extract<7:0>(v11518))
  t395 = (0x14 * extract<7:0>(v11518))
  t396 = (0x15 * extract<7:0>(v11518))
  t397 = (0x16 * extract<7:0>(v11518))
  t398 = (0x17 * extract<7:0>(v11518))
  t399 = (0x18 * extract<7:0>(v11518))
  t400 = (0x19 * extract<7:0>(v11518))
  t401 = (0x1a * extract<7:0>(v11518))
  t402 = (0x1b * extract<7:0>(v11518))
  t403 = (0x1c * extract<7:0>(v11518))
  t404 = (0x1d * extract<7:0>(v11518))
  t405 = (0x1e * extract<7:0>(v11518))
  t406 = (0x1f * extract<7:0>(v11518))
  t407 = (0x20 * extract<7:0>(v11518))
  t408 = (0x21 * extract<7:0>(v11518))
  t409 = (0x22 * extract<7:0>(v11518))
  t410 = (0x23 * extract<7:0>(v11518))
  t411 = (0x24 * extract<7:0>(v11518))
  t412 = (0x25 * extract<7:0>(v11518))
  t413 = (0x26 * extract<7:0>(v11518))
  t414 = (0x27 * extract<7:0>(v11518))
  t415 = (0x28 * extract<7:0>(v11518))
  t416 = (0x29 * extract<7:0>(v11518))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1816a6bc5: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180cdfb49: mov rbp, rsp
    rbp = v2770;

    // 0x180cdfb53: mov rbx, qword ptr [r12 + 0x170]
    rbx = v2411;

    // 0x180cdfb6c: mov rcx, rbx
    rcx = v2792;

    // 0x180cdfb7a: mov rcx, rbx
    rcx = v2792;

    // 0x180cdfb9f: mov r8, rbx
    r8 = v2792;

    // 0x180cdfba2: xor r8, rdi
    r8 = v2881;

    // 0x180cdfba9: mov rax, r8
    rax = v2892;

    // 0x180cdfbb0: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x180cdfbc3: mov rsi, r8
    rsi = v2892;

    // 0x180cdfbd1: or rdx, r9
    rdx = v2849;

    // 0x180cdfbde: mov r11, rbx
    r11 = v2792;

    // 0x180cdfbe1: xor r11, r10
    r11 = v2951;

    // 0x180cdfbe8: mov rax, r11
    rax = v2962;

    // 0x180cdfbef: mov r9, r11
    r9 = v2962;

    // 0x180cdfc18: mov r8, rbx
    r8 = v2792;

    // 0x180cdfc1b: xor r8, rdi
    r8 = v3024;

    // 0x180cdfc22: mov rax, r8
    rax = v3035;

    // 0x180cdfc29: mov r10, r8
    r10 = v3035;

    // 0x180cdfc7c: mov r9, rbx
    r9 = v2792;

    // 0x180cdfc7f: xor r9, r8
    r9 = v3134;

    // 0x180cdfc86: mov rax, r9
    rax = v3145;

    // 0x180cdfc8d: mov r10, r9
    r10 = v3145;

    // 0x180cdfcc4: add r15, rdx
    r15 = v2944;

    // 0x180cdfcd1: mov r11, r12
    r11 = v2905;

    // 0x180cdfcf0: mov r12, rcx
    r12 = v3273;

    // 0x180cdfd09: mov rcx, rbx
    rcx = v2792;

    // 0x180cdfd1f: mov rdx, rcx
    rdx = v3338;

    // 0x180cdfd26: or r13, rdx
    r13 = v3294;

    // 0x180cdfd29: mov rdx, rbx
    rdx = v2792;

    // 0x180cdfd30: mov rsi, rdx
    rsi = v3364;

    // 0x180cdfd57: or r13, rdx
    r13 = v3424;

    // 0x180cdfd64: mov rdi, rbx
    rdi = v2792;

    // 0x180cdfd67: xor rdi, rsi
    rdi = v3438;

    // 0x180cdfd6e: mov rax, rdi
    rax = v3449;

    // 0x180cdfd80: mov rdx, rdi
    rdx = v3449;

    // 0x180cdfd8b: shr rdx, cl
    rdx = v3483;

    // 0x180cdfd9b: mov r9, rbx
    r9 = v2792;

    // 0x180cdfd9e: xor r9, r8
    r9 = v3506;

    // 0x180cdfda5: mov rax, r9
    rax = v3517;

    // 0x180cdfdac: mov rdi, r9
    rdi = v3517;

    // 0x180cdfdd2: mov r8, rbx
    r8 = v2792;

    // 0x180cdfdd5: xor r8, rsi
    r8 = v3572;

    // 0x180cdfddc: mov rax, r8
    rax = v3583;

    // 0x180cdfde3: mov r9, r8
    r9 = v3583;

    // 0x180cdfe2c: mov r8, rbx
    r8 = v2792;

    // 0x180cdfe2f: xor r8, rdi
    r8 = v3672;

    // 0x180cdfe36: mov rax, r8
    rax = v3683;

    // 0x180cdfe3d: mov r9, r8
    r9 = v3683;

    // 0x180cdfe81: add r13, rax
    r13 = v3776;

    // 0x180cdfebd: mov rdx, rbx
    rdx = v2792;

    // 0x180cdfeda: or r14, rax
    r14 = v3855;

    // 0x180cdfedf: mov rax, rbx
    rax = v2792;

    // 0x180cdff02: mov r10, rbx
    r10 = v2792;

    // 0x180cdff05: xor r10, r9
    r10 = v3977;

    // 0x180cdff0c: mov rax, r10
    rax = v3988;

    // 0x180cdff1e: mov rdx, r10
    rdx = v3988;

    // 0x180cdff28: shr rdx, cl
    rdx = v4022;

    // 0x180cdff38: or r14, r8
    r14 = v4040;

    // 0x180cdff4c: mov r10, rbx
    r10 = v2792;

    // 0x180cdff4f: xor r10, r8
    r10 = v4065;

    // 0x180cdff56: mov rax, r10
    rax = v4076;

    // 0x180cdff5d: mov r9, r10
    r9 = v4076;

    // 0x180cdff8b: mov rax, rbx
    rax = v2792;

    // 0x180cdff8e: xor rax, rsi
    rax = v4136;

    // 0x180cdff95: mov r8, rax
    r8 = v4147;

    // 0x180cdff9c: mov r9, rax
    r9 = v4147;

    // 0x180cdffd2: or rax, r10
    rax = v4129;

    // 0x180cdffe3: mov rax, rbx
    rax = v2792;

    // 0x180cdffe6: xor rax, r11
    rax = v4237;

    // 0x180cdffed: mov rsi, rax
    rsi = v4248;

    // 0x180cdfff4: mov r10, rax
    r10 = v4248;

    // 0x180ce0027: imul r8, rax
    r8 = v4213;

    // 0x180ce002e: add r14, r8
    r14 = v4331;

    // 0x180ce0031: sub r14, r13
    r14 = v4343;

    // 0x180ce0034: imul r14, r12
    r14 = v4351;

    // 0x180ce0038: lea rax, [r15 + r13]
    rax = v3232;

    // 0x180ce003c: mov rdi, r15
    rdi = v3232;

    // 0x180ce004c: mov r15, qword ptr [rbp - 0x18]
    r15 = v3242;

    // 0x180ce0073: mov rcx, rsi
    rcx = v4410;

    // 0x180ce0076: mov r9, rsi
    r9 = v4410;

    // 0x180ce007c: sub rcx, r13
    rcx = v4416;

    // 0x180ce0086: mov r8, qword ptr [rbp - 0x130]
    r8 = v2673;

    // 0x180ce008d: mov rsi, qword ptr [r8]
    rsi = v2710;

    // 0x180ce0097: mov rsi, qword ptr [r8 + 0x38]
    rsi = v2050;

    // 0x180ce00a2: mov rsi, qword ptr [r8 + 0x50]
    rsi = v2234;

    // 0x180ce00ad: mov r10, qword ptr [r8 + 0x78]
    r10 = v2048;

    // 0x180ce00b1: mov rsi, qword ptr [r8 + 0x80]
    rsi = v2049;

    // 0x180ce00bf: mov rsi, qword ptr [r8 + 0xa0]
    rsi = v2055;

    // 0x180ce00cd: mov rsi, qword ptr [r8 + 0xb8]
    rsi = v2054;

    // 0x180ce00db: mov r11, qword ptr [r8 + 0xc0]
    r11 = v2398;

    // 0x180ce00e9: mov rsi, qword ptr [r8 + 0x120]
    rsi = v2058;

    // 0x180ce0113: mov rsi, qword ptr [r8 + 0x178]
    rsi = v2057;

    // 0x180ce0154: mov rcx, r10
    rcx = v4485;

    // 0x180ce0157: mov rdi, r10
    rdi = v4485;

    // 0x180ce0161: sub rcx, r9
    rcx = t1;

    // 0x180ce0164: add rcx, r11
    rcx = t2;

    // 0x180ce0167: add rax, rcx
    rax = t3;

    // 0x180ce0171: sub rcx, rbx
    rcx = v4675;

    // 0x180ce0174: mov r11, qword ptr [rbp - 0x48]
    r11 = v3210;

    // 0x180ce0178: mov rsi, r11
    rsi = v4685;

    // 0x180ce017f: mov r10, qword ptr [rbp - 0x30]
    r10 = v3748;

    // 0x180ce0187: sub r10, rsi
    r10 = v4695;

    // 0x180ce018a: mov r8, qword ptr [rbp - 0x110]
    r8 = v3273;

    // 0x180ce0199: add r9, r10
    r9 = v4709;

    // 0x180ce019c: add r10, rsi
    r10 = v4689;

    // 0x180ce019f: mov rsi, rbx
    rsi = v2792;

    // 0x180ce01a6: mov r14, rdi
    r14 = v4638;

    // 0x180ce01a9: shr r14, 0x24
    r14 = t4;

    // 0x180ce01ad: add r14d, esi
    r14 = t5;

    // 0x180ce01bb: imul rcx, qword ptr [rbp - 0x28]
    rcx = v4677;

    // 0x180ce01c0: sub rcx, r10
    rcx = v4773;

    // 0x180ce01c3: mov r13, r12
    r13 = v3842;

    // 0x180ce01ca: imul rcx, r12
    rcx = v4777;

    // 0x180ce01ce: add r9, rcx
    r9 = v4798;

    // 0x180ce01e2: mov rsi, rbx
    rsi = v2792;

    // 0x180ce01e8: add rdi, rbx
    rdi = v4638;

    // 0x180ce01eb: and rdi, r9
    rdi = t6;

    // 0x180ce01fb: seta r9b
    r9 = t7;

    // 0x180ce0206: add r10, rbx
    r10 = v2792;

    // 0x180ce0209: sub rdi, r10
    rdi = v4840;

    // 0x180ce020c: lea esi, [r14 + r9]
    rsi = t8;

    // 0x180ce0210: shl rsi, 0x24
    rsi = t9;

    // 0x180ce0214: add rdi, rsi
    rdi = t10;

    // 0x180ce0217: sub rdi, rcx
    rdi = t11;

    // 0x180ce021a: mov r9, rdi
    r9 = v4920;

    // 0x180ce0247: imul r10, r8
    r10 = v4958;

    // 0x180ce024b: mov r12, r8
    r12 = v4707;

    // 0x180ce0281: mov r15, qword ptr [rbp - 0x118]
    r15 = v4472;

    // 0x180ce028e: imul r14, r13
    r14 = v4993;

    // 0x180ce02c3: add rax, rsi
    rax = v5082;

    // 0x180ce02ed: mov r8, qword ptr [rbp - 0x68]
    r8 = v2831;

    // 0x180ce02fb: or rcx, rax
    rcx = v5143;

    // 0x180ce0305: mov rax, r9
    rax = v5184;

    // 0x180ce030f: add rax, rcx
    rax = v5177;

    // 0x180ce032a: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3303;

    // 0x180ce0331: mov r14, rdi
    r14 = v5240;

    // 0x180ce0338: or r10, r14
    r10 = v5214;

    // 0x180ce034b: mov r11, qword ptr [rbp - 0x10]
    r11 = v3364;

    // 0x180ce0363: or r10, r14
    r10 = v5300;

    // 0x180ce0366: mov rsi, r9
    rsi = v5184;

    // 0x180ce036c: mov r15, qword ptr [rbp - 0x30]
    r15 = v3748;

    // 0x180ce0377: add r10, rsi
    r10 = v5326;

    // 0x180ce037e: mov rdx, r12
    rdx = v4970;

    // 0x180ce0391: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3864;

    // 0x180ce0397: mov r14, rdi
    r14 = v5380;

    // 0x180ce039e: or rcx, r14
    rcx = v5354;

    // 0x180ce03b1: mov r12, qword ptr [rbp - 0x40]
    r12 = v3934;

    // 0x180ce03c9: or rcx, r14
    rcx = v5446;

    // 0x180ce03cc: mov rsi, r9
    rsi = v5184;

    // 0x180ce03d2: mov r13, qword ptr [rbp - 0x28]
    r13 = v4313;

    // 0x180ce03d6: imul rsi, r13
    rsi = v5462;

    // 0x180ce03dd: add rcx, rsi
    rcx = v5472;

    // 0x180ce03ea: add rax, r10
    rax = v5200;

    // 0x180ce03ed: sub rcx, r10
    rcx = v5484;

    // 0x180ce03f0: sub rsi, r10
    rsi = v5494;

    // 0x180ce03f3: mov r10, qword ptr [rbp - 0x60]
    r10 = v3842;

    // 0x180ce03f7: imul rcx, r10
    rcx = v5510;

    // 0x180ce0408: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3242;

    // 0x180ce0469: or rcx, rax
    rcx = v5683;

    // 0x180ce046c: mov rax, r9
    rax = v5184;

    // 0x180ce0472: mov r8, qword ptr [rbp - 0x48]
    r8 = v3210;

    // 0x180ce047a: add rax, rcx
    rax = v5715;

    // 0x180ce0495: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3303;

    // 0x180ce049b: mov r14, rdi
    r14 = v5778;

    // 0x180ce04a2: or r10, r14
    r10 = v5752;

    // 0x180ce04c9: or r10, r14
    r10 = v5842;

    // 0x180ce04cc: mov rsi, r9
    rsi = v5184;

    // 0x180ce04d9: add r10, rsi
    r10 = v5866;

    // 0x180ce04e0: mov r11, rdx
    r11 = v5350;

    // 0x180ce04f3: mov r15, qword ptr [rbp - 0x50]
    r15 = v3864;

    // 0x180ce04fb: mov r14, rdi
    r14 = v5920;

    // 0x180ce0502: or rcx, r14
    rcx = v5894;

    // 0x180ce0529: or rcx, r14
    rcx = v5978;

    // 0x180ce052c: mov rsi, r9
    rsi = v5184;

    // 0x180ce0532: imul rsi, r13
    rsi = v5994;

    // 0x180ce0539: add rcx, rsi
    rcx = v6002;

    // 0x180ce0546: add rax, r10
    rax = v5738;

    // 0x180ce0549: sub rcx, r10
    rcx = v6014;

    // 0x180ce054c: sub rdi, r10
    rdi = v6024;

    // 0x180ce054f: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3842;

    // 0x180ce0553: imul rcx, rsi
    rcx = v6040;

    // 0x180ce0564: mov r12, qword ptr [rbp - 0x18]
    r12 = v3242;

    // 0x180ce05ac: mov r13, qword ptr [rbp - 0xa0]
    r13 = v4408;

    // 0x180ce05ce: mov r11, rsi
    r11 = v6056;

    // 0x180ce05d5: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2831;

    // 0x180ce05e0: or rcx, rax
    rcx = v6177;

    // 0x180ce05e3: mov rax, r9
    rax = v5184;

    // 0x180ce05e9: mov r10, rcx
    r10 = v6251;

    // 0x180ce0605: mov r8, qword ptr [rbp - 0x38]
    r8 = v3303;

    // 0x180ce060c: mov rsi, r8
    rsi = v6304;

    // 0x180ce0613: or r12, rsi
    r12 = v6278;

    // 0x180ce0639: or r12, rsi
    r12 = v6361;

    // 0x180ce063c: mov rcx, r9
    rcx = v5184;

    // 0x180ce0661: mov rdi, r15
    rdi = v6433;

    // 0x180ce0668: or rdx, rdi
    rdx = v6409;

    // 0x180ce068e: or rdx, rdi
    rdx = v6490;

    // 0x180ce0697: mov rdi, rdx
    rdi = v6519;

    // 0x180ce069a: mov rdx, rbx
    rdx = v2792;

    // 0x180ce069d: sbb rdx, rbx
    rdx = v6529;

    // 0x180ce06af: mov r14, rbx
    r14 = v2792;

    // 0x180ce06b2: sbb r14, rbx
    r14 = v6571;

    // 0x180ce06bc: sub rcx, rax
    rcx = v6558;

    // 0x180ce06bf: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3273;

    // 0x180ce06ca: add rcx, rax
    rcx = v6270;

    // 0x180ce06cd: imul r9, qword ptr [rbp - 0x28]
    r9 = v6511;

    // 0x180ce06d2: mov rax, rdi
    rax = v6527;

    // 0x180ce06d5: mov r8, rdi
    r8 = v6527;

    // 0x180ce06dc: sub rax, rcx
    rax = v6618;

    // 0x180ce06df: add rax, r9
    rax = v6614;

    // 0x180ce06e2: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4485;

    // 0x180ce06e9: add rdx, rbx
    rdx = v6649;

    // 0x180ce06ec: add rdx, 8
    rdx = t12;

    // 0x180ce06fa: and rdx, rdi
    rdx = t13;

    // 0x180ce06fd: imul rax, r11
    rax = v6641;

    // 0x180ce0701: lea rdi, [rcx + r10]
    rdi = v6268;

    // 0x180ce0713: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v4750;

    // 0x180ce071a: adc edi, dword ptr [rbp - 0xf8]
    rdi = t14;

    // 0x180ce0720: sub rdx, rcx
    rdx = v6669;

    // 0x180ce0723: shl rdi, 0x24
    rdi = t15;

    // 0x180ce0727: add rdx, rdi
    rdx = t16;

    // 0x180ce072a: sub rdx, r10
    rdx = t17;

    // 0x180ce072d: mov rdi, r10
    rdi = v6268;

    // 0x180ce0734: sub rdx, rax
    rdx = t18;

    // 0x180ce0737: mov r9, rdx
    r9 = v6764;

    // 0x180ce0744: mov r15, qword ptr [rbp - 0x18]
    r15 = v3242;

    // 0x180ce0768: imul rax, rsi
    rax = v6804;

    // 0x180ce076c: mov r10, rsi
    r10 = v6600;

    // 0x180ce078f: imul rdx, r11
    rdx = v6845;

    // 0x180ce079d: imul rcx, qword ptr [rbp - 0x98]
    rcx = t19;

    // 0x180ce07b3: sub rcx, rax
    rcx = t20;

    // 0x180ce07b6: sub rcx, rdx
    rcx = t21;

    // 0x180ce07c3: add rsi, rcx
    rsi = t22;

    // 0x180ce07da: add rcx, rsi
    rcx = v6918;

    // 0x180ce080e: mov rdx, r10
    rdx = v6816;

    // 0x180ce0811: imul rsi, r10
    rsi = v6977;

    // 0x180ce0835: imul rcx, r11
    rcx = v7018;

    // 0x180ce0843: mov r15, qword ptr [rbp - 0x100]
    r15 = v4526;

    // 0x180ce0867: add rsi, rax
    rsi = v7076;

    // 0x180ce0884: mov r9, rdx
    r9 = v6985;

    // 0x180ce0887: mov rdx, r12
    rdx = v7126;

    // 0x180ce088a: add rdx, rdi
    rdx = v6751;

    // 0x180ce088d: mov rsi, r14
    rsi = v7122;

    // 0x180ce0893: sub r8, r12
    r8 = v6620;

    // 0x180ce0896: mov rcx, qword ptr [rbp - 0x58]
    rcx = v6531;

    // 0x180ce089a: sbb rcx, r14
    rcx = v7160;

    // 0x180ce08a5: add r8, rdx
    r8 = v7134;

    // 0x180ce08c3: mov rsi, rbx
    rsi = v2792;

    // 0x180ce08c6: mov rdi, rbx
    rdi = v2792;

    // 0x180ce08c9: xor rdi, rdx
    rdi = v7216;

    // 0x180ce08d0: mov rax, rdi
    rax = v7229;

    // 0x180ce08d7: mov r11, rdi
    r11 = v7229;

    // 0x180ce08f1: mov r10, rsi
    r10 = v7218;

    // 0x180ce08f4: mov r13, rsi
    r13 = v7218;

    // 0x180ce08f7: xor r10, r8
    r10 = v7264;

    // 0x180ce08fe: mov rax, r10
    rax = v7277;

    // 0x180ce0905: mov rsi, r10
    rsi = v7277;

    // 0x180ce092a: mov rdi, r13
    rdi = v7268;

    // 0x180ce092d: xor rdi, rdx
    rdi = v7332;

    // 0x180ce0934: mov rax, rdi
    rax = v7343;

    // 0x180ce093b: mov r8, rdi
    r8 = v7343;

    // 0x180ce0986: mov r10, r13
    r10 = v7268;

    // 0x180ce0989: xor r10, r8
    r10 = v7441;

    // 0x180ce0990: mov rax, r10
    rax = v7452;

    // 0x180ce0997: mov r11, r10
    r11 = v7452;

    // 0x180ce09cd: mov r10, r13
    r10 = v7268;

    // 0x180ce09d0: xor r10, r8
    r10 = v7524;

    // 0x180ce09d7: mov rax, r10
    rax = v7535;

    // 0x180ce09de: mov r11, r10
    r11 = v7535;

    // 0x180ce0a27: mov rdi, r13
    rdi = v7268;

    // 0x180ce0a2a: xor rdi, rsi
    rdi = v7630;

    // 0x180ce0a31: mov rax, rdi
    rax = v7641;

    // 0x180ce0a38: mov r8, rdi
    r8 = v7641;

    // 0x180ce0a47: shr r8, cl
    r8 = v7660;

    // 0x180ce0a57: mov r11, r13
    r11 = v7268;

    // 0x180ce0a5a: xor r11, r10
    r11 = v7683;

    // 0x180ce0a61: mov rax, r11
    rax = v7694;

    // 0x180ce0a68: mov rdi, r11
    rdi = v7694;

    // 0x180ce0a91: mov r14, qword ptr [rbp - 0x18]
    r14 = v3242;

    // 0x180ce0aa2: sub rsi, rdx
    rsi = v7777;

    // 0x180ce0aac: imul rsi, rax
    rsi = v7779;

    // 0x180ce0acf: mov r10, r13
    r10 = v7268;

    // 0x180ce0ad2: xor r10, r8
    r10 = v7830;

    // 0x180ce0ad9: mov rax, r10
    rax = v7841;

    // 0x180ce0ae0: mov r11, r10
    r11 = v7841;

    // 0x180ce0aee: mov rax, qword ptr [rbp - 0xe0]
    rax = v4802;

    // 0x180ce0af5: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v5105;

    // 0x180ce0afc: mov r12, qword ptr [rbp - 0xa8]
    r12 = v5124;

    // 0x180ce0b32: mov r10, r13
    r10 = v7268;

    // 0x180ce0b35: xor r10, r9
    r10 = v7935;

    // 0x180ce0b3c: mov rax, r10
    rax = v7946;

    // 0x180ce0b43: mov r11, r10
    r11 = v7946;

    // 0x180ce0b75: mov r11, rax
    r11 = v8018;

    // 0x180ce0b86: mov r9, r13
    r9 = v7268;

    // 0x180ce0b89: xor r9, r8
    r9 = v8038;

    // 0x180ce0b90: mov rax, r9
    rax = v8049;

    // 0x180ce0b97: mov r10, r9
    r10 = v8049;

    // 0x180ce0bb6: add rsi, rdx
    rsi = v7800;

    // 0x180ce0bb9: mov rax, r10
    rax = v8093;

    // 0x180ce0bd0: mov rdx, rcx
    rdx = v8139;

    // 0x180ce0bdd: mov r9, r13
    r9 = v7268;

    // 0x180ce0be0: xor r9, r8
    r9 = v8145;

    // 0x180ce0be7: mov rax, r9
    rax = v8156;

    // 0x180ce0bee: mov rdi, r9
    rdi = v8156;

    // 0x180ce0bfe: add rdx, rsi
    rdx = v8111;

    // 0x180ce0c01: mov r11, rdx
    r11 = v8191;

    // 0x180ce0c0e: mov r10, r13
    r10 = v7268;

    // 0x180ce0c11: xor r10, rsi
    r10 = v8201;

    // 0x180ce0c18: mov rax, r10
    rax = v8212;

    // 0x180ce0c1f: mov rdx, r10
    rdx = v8212;

    // 0x180ce0c45: mov r14, qword ptr [rbp - 0x60]
    r14 = v3842;

    // 0x180ce0c59: mov r12, r11
    r12 = v8199;

    // 0x180ce0c63: imul rcx, rax
    rcx = v8293;

    // 0x180ce0c67: mov r15, rcx
    r15 = v8316;

    // 0x180ce0c92: mov rdi, r13
    rdi = v7268;

    // 0x180ce0c95: xor rdi, rsi
    rdi = v8357;

    // 0x180ce0c9c: mov rax, rdi
    rax = v8368;

    // 0x180ce0ca3: mov r8, rdi
    r8 = v8368;

    // 0x180ce0ce5: mov r8, r13
    r8 = v7268;

    // 0x180ce0cef: xor r8, rdi
    r8 = v8456;

    // 0x180ce0cf6: mov rax, r8
    rax = v8478;

    // 0x180ce0cfd: mov r10, r8
    r10 = v8478;

    // 0x180ce0d0a: mov rax, qword ptr [rbp - 0xd8]
    rax = v5532;

    // 0x180ce0d11: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v5652;

    // 0x180ce0d4f: mov r8, r13
    r8 = v7268;

    // 0x180ce0d52: xor r8, rdi
    r8 = v8567;

    // 0x180ce0d59: mov rax, r8
    rax = v8578;

    // 0x180ce0d60: mov r10, r8
    r10 = v8578;

    // 0x180ce0d75: mov r9, rax
    r9 = v8620;

    // 0x180ce0d8d: mov rax, r10
    rax = v8651;

    // 0x180ce0d90: mov r14, r12
    r14 = v8301;

    // 0x180ce0d9d: mov r11, r15
    r11 = v8320;

    // 0x180ce0dc1: mov r12, qword ptr [rbp - 0x1a8]
    r12 = v4459;

    // 0x180ce0dc8: mov rdi, r12
    rdi = v8725;

    // 0x180ce0dcb: xor rdi, rdx
    rdi = t23;

    // 0x180ce0dce: imul rdi, rdx
    rdi = t24;

    // 0x180ce0dd2: mov rsi, rdi
    rsi = v8736;

    // 0x180ce0dd5: shr rsi, 0x3c
    rsi = t25;

    // 0x180ce0dd9: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3242;

    // 0x180ce0de3: mov r13, rdi
    r13 = v8736;

    // 0x180ce0de8: shr r13, cl
    r13 = t26;

    // 0x180ce0deb: mov ecx, esi
    rcx = t27;

    // 0x180ce0ded: shr r13, cl
    r13 = t28;

    // 0x180ce0df0: xor r13, rdi
    r13 = t29;

    // 0x180ce0dfd: mov r8, r12
    r8 = v8725;

    // 0x180ce0e00: xor r8, rdi
    r8 = t30;

    // 0x180ce0e03: imul r8, rdi
    r8 = t31;

    // 0x180ce0e07: mov rsi, r8
    rsi = v8807;

    // 0x180ce0e0a: shr rsi, 0x3c
    rsi = t32;

    // 0x180ce0e0e: mov r10, r8
    r10 = v8807;

    // 0x180ce0e13: shr r10, cl
    r10 = t33;

    // 0x180ce0e16: mov ecx, esi
    rcx = t34;

    // 0x180ce0e18: shr r10, cl
    r10 = t35;

    // 0x180ce0e1b: imul r13, rdx
    r13 = t36;

    // 0x180ce0e1f: xor r10, r8
    r10 = t37;

    // 0x180ce0e22: imul r10, rdi
    r10 = t38;

    // 0x180ce0e2a: mov r9, qword ptr [rbp - 0xa0]
    r9 = v4408;

    // 0x180ce0e36: lea rdx, [r11 + r15]
    rdx = v8692;

    // 0x180ce0e55: xor r10, r13
    r10 = t39;

    // 0x180ce0e65: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v6154;

    // 0x180ce0e6c: mov rsi, qword ptr [rbp - 0x190]
    rsi = v6209;

    // 0x180ce0e7a: sete r11b
    r11 = t40;

    // 0x180ce0e8f: mov r10, r12
    r10 = v8725;

    // 0x180ce0e92: xor r10, r8
    r10 = t41;

    // 0x180ce0e95: imul r10, r8
    r10 = t42;

    // 0x180ce0e99: mov rsi, r10
    rsi = v8948;

    // 0x180ce0e9c: shr rsi, 0x3c
    rsi = t43;

    // 0x180ce0ea0: mov r14, r10
    r14 = v8948;

    // 0x180ce0ea5: shr r14, cl
    r14 = t44;

    // 0x180ce0ea8: mov ecx, esi
    rcx = t45;

    // 0x180ce0eaa: shr r14, cl
    r14 = t46;

    // 0x180ce0ead: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v6062;

    // 0x180ce0eb4: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v6186;

    // 0x180ce0ebe: xor r14, r10
    r14 = t47;

    // 0x180ce0ec1: imul r14, r8
    r14 = t48;

    // 0x180ce0ec5: xor r14, r13
    r14 = t49;

    // 0x180ce0ed8: sete r8b
    r8 = t50;

    // 0x180ce0eea: mov r10, r12
    r10 = v8725;

    // 0x180ce0eed: xor r10, rbx
    r10 = t51;

    // 0x180ce0ef0: imul r10, rbx
    r10 = t52;

    // 0x180ce0ef4: mov rsi, r10
    rsi = v9048;

    // 0x180ce0ef7: shr rsi, 0x3c
    rsi = t53;

    // 0x180ce0efb: mov r14, r10
    r14 = v9048;

    // 0x180ce0f00: shr r14, cl
    r14 = t54;

    // 0x180ce0f03: mov ecx, esi
    rcx = t55;

    // 0x180ce0f05: shr r14, cl
    r14 = t56;

    // 0x180ce0f08: xor r14, r10
    r14 = t57;

    // 0x180ce0f0b: imul r14, rbx
    r14 = t58;

    // 0x180ce0f0f: mov ebx, r11d
    rbx = t59;

    // 0x180ce0f12: and bl, r8b
    rbx = t60;

    // 0x180ce0f15: and bl, r9b
    rbx = t61;

    // 0x180ce0f18: xor r14, r13
    r14 = t62;

    // 0x180ce0f2a: sete sil
    rsi = t63;

    // 0x180ce0f2e: mov r11d, esi
    r11 = t64;

    // 0x180ce0f41: mov rsi, r12
    rsi = v8725;

    // 0x180ce0f44: xor rsi, r9
    rsi = t65;

    // 0x180ce0f47: imul rsi, r9
    rsi = t66;

    // 0x180ce0f4b: mov r8, rsi
    r8 = v9157;

    // 0x180ce0f4e: shr r8, 0x3c
    r8 = t67;

    // 0x180ce0f52: mov r10, rsi
    r10 = v9157;

    // 0x180ce0f57: shr r10, cl
    r10 = t68;

    // 0x180ce0f5a: mov ecx, r8d
    rcx = t69;

    // 0x180ce0f5d: shr r10, cl
    r10 = t70;

    // 0x180ce0f60: mov rax, qword ptr [rbp - 0x10]
    rax = v6682;

    // 0x180ce0f64: mov rcx, qword ptr [rbp - 0x188]
    rcx = v6930;

    // 0x180ce0f6b: mov r8, qword ptr [rbp - 0x180]
    r8 = v7107;

    // 0x180ce0f7e: xor r10, rsi
    r10 = t71;

    // 0x180ce0f81: imul r10, r9
    r10 = t72;

    // 0x180ce0f85: xor r10, r13
    r10 = t73;

    // 0x180ce0f8f: mov rax, r10
    rax = v9221;

    // 0x180ce0f92: sub rax, qword ptr [rbp - 0x168]
    rax = t74;

    // 0x180ce0f99: sub rax, qword ptr [rbp - 0x170]
    rax = t75;

    // 0x180ce0fa0: sub rax, r15
    rax = v9249;

    // 0x180ce0fa3: sub rax, rdi
    rax = v9257;

    // 0x180ce0fb0: add rcx, rax
    rcx = t76;

    // 0x180ce0fba: add rdx, rdi
    rdx = v9283;

    // 0x180ce0fd4: mov rsi, rdx
    rsi = v9311;

    // 0x180ce0fd7: add rax, rcx
    rax = v9301;

    // 0x180ce0fde: mov rdx, qword ptr [rbp - 0x1b0]
    rdx = v5003;

    // 0x180ce0fe5: sub r12, rdx
    r12 = v8725;

    // 0x180ce0ff9: or rax, rsi
    rax = v9366;

    // 0x180ce1000: imul rax, r12
    rax = v9345;

    // 0x180ce1004: add rax, rdx
    rax = v9391;

    // 0x180ce100e: mov al, byte ptr [rbp - 0x88]
    rax = t77;

    // 0x180ce1014: or al, cl
    rax = t78;

    // 0x180ce102b: mov r11, qword ptr [rbp - 0x78]
    r11 = v8620;

    // 0x180ce102f: mov rax, r11
    rax = v9446;

    // 0x180ce1032: mov r15, qword ptr [rbp - 0x80]
    r15 = v8891;

    // 0x180ce1036: or rax, r15
    rax = v9450;

    // 0x180ce1040: or rax, rsi
    rax = v9322;

    // 0x180ce1043: mov r12, qword ptr [rbp - 0x40]
    r12 = v8018;

    // 0x180ce1053: or r9, rax
    r9 = v9470;

    // 0x180ce1056: mov rax, qword ptr [rbp - 0x90]
    rax = v4485;

    // 0x180ce105d: mov rcx, qword ptr [rbp - 0x1b8]
    rcx = v4539;

    // 0x180ce1064: sub rax, rcx
    rax = t79;

    // 0x180ce106b: add r9, rcx
    r9 = v9511;

    // 0x180ce1078: mov r14, qword ptr [rbp - 0x18]
    r14 = v3242;

    // 0x180ce1089: mov rbx, qword ptr [rbp - 0x98]
    rbx = v4487;

    // 0x180ce1090: imul rdi, rbx
    rdi = t80;

    // 0x180ce1094: sub rbx, rdx
    rbx = t81;

    // 0x180ce10a1: add rbx, rcx
    rbx = t82;

    // 0x180ce10a4: mov rax, qword ptr [rbp - 0x28]
    rax = v7744;

    // 0x180ce10b9: add rdx, rax
    rdx = v9537;

    // 0x180ce10cc: mov r10, qword ptr [rbp - 0x50]
    r10 = v7787;

    // 0x180ce10d0: imul r13, r10
    r13 = v9603;

    // 0x180ce10d4: add rax, r13
    rax = v9613;

    // 0x180ce10d7: sub rbx, rax
    rbx = t83;

    // 0x180ce10da: mov rax, rbx
    rax = v9625;

    // 0x180ce10f4: sub r8, rax
    r8 = v9656;

    // 0x180ce1107: add rdi, rcx
    rdi = t84;

    // 0x180ce110a: add rcx, qword ptr [rbp - 0xe8]
    rcx = t85;

    // 0x180ce1111: sub rdi, r13
    rdi = t86;

    // 0x180ce1114: sub rcx, r13
    rcx = t87;

    // 0x180ce111a: sub rbx, rax
    rbx = v9625;

    // 0x180ce111d: sub rdi, rax
    rdi = v9706;

    // 0x180ce1120: sub rcx, rax
    rcx = v9714;

    // 0x180ce1123: add r13, rax
    r13 = v9722;

    // 0x180ce1126: mov r8, qword ptr [rbp - 0x48]
    r8 = v8303;

    // 0x180ce112a: imul rsi, r8
    rsi = v9674;

    // 0x180ce112e: sub rbx, rsi
    rbx = t88;

    // 0x180ce1131: sub rdi, rsi
    rdi = t89;

    // 0x180ce1134: sub rcx, rsi
    rcx = t90;

    // 0x180ce113e: sub rdi, rbx
    rdi = v9776;

    // 0x180ce1141: sub rcx, rbx
    rcx = v9784;

    // 0x180ce1144: add r13, rbx
    r13 = v9792;

    // 0x180ce114b: sub rcx, rdi
    rcx = v9812;

    // 0x180ce114e: add r13, rdi
    r13 = v9820;

    // 0x180ce115e: mov r15, qword ptr [rbp - 0x70]
    r15 = v9322;

    // 0x180ce1166: add rax, rcx
    rax = v9850;

    // 0x180ce117d: mov rdx, qword ptr [rbp - 0x1c0]
    rdx = v4500;

    // 0x180ce1184: sub rdx, rax
    rdx = t91;

    // 0x180ce1191: add rcx, rdx
    rcx = t92;

    // 0x180ce1194: mov rdx, r10
    rdx = v9611;

    // 0x180ce119a: or rdx, r12
    rdx = v9914;

    // 0x180ce119d: or rdx, qword ptr [rbp - 0x88]
    rdx = v9921;

    // 0x180ce11a4: or rdx, r15
    rdx = v9928;

    // 0x180ce11a7: imul rdx, rcx
    rdx = v9904;

    // 0x180ce11b8: add rcx, rdx
    rcx = t93;

    // 0x180ce11cc: mov rax, qword ptr [rbp - 0x1c8]
    rax = v4513;

    // 0x180ce11d3: imul r11, rax
    r11 = t94;

    // 0x180ce11db: add r11, rax
    r11 = v9977;

    // 0x180ce11e2: mov r10, qword ptr [rbp - 0x110]
    r10 = v3273;

    // 0x180ce11ec: mov rbx, qword ptr [rbp - 0x198]
    rbx = v6573;

    // 0x180ce11fc: mov r13, r10
    r13 = v10017;

    // 0x180ce11ff: mov rax, qword ptr [rbp - 0x68]
    rax = v6268;

    // 0x180ce1203: add r13, rax
    r13 = v10023;

    // 0x180ce1206: mov r8, rbx
    r8 = v10013;

    // 0x180ce1209: mov rcx, qword ptr [rbp - 0x128]
    rcx = v7268;

    // 0x180ce121b: mov rdi, qword ptr [rbp - 0x1d0]
    rdi = v4565;

    // 0x180ce1225: mov rax, qword ptr [rbp - 0x1d8]
    rax = v4552;

    // 0x180ce1232: sub rdi, r10
    rdi = v10049;

    // 0x180ce1235: sbb rax, rbx
    rax = v10059;

    // 0x180ce1238: mov rsi, rax
    rsi = v10077;

    // 0x180ce123b: mov rcx, rax
    rcx = v10077;

    // 0x180ce1242: mov rdx, rdi
    rdx = v10069;

    // 0x180ce1249: add r13, rdx
    r13 = v10025;

    // 0x180ce1259: mov r12, qword ptr [rbp - 0xf8]
    r12 = v7088;

    // 0x180ce1265: mov r12, qword ptr [rbp - 0x60]
    r12 = v3842;

    // 0x180ce126c: mov rax, qword ptr [rbp - 0x38]
    rax = v6527;

    // 0x180ce1270: sub rax, r10
    rax = v10147;

    // 0x180ce1273: mov r10, qword ptr [rbp - 0x58]
    r10 = v6531;

    // 0x180ce1277: sbb r10, rbx
    r10 = v10157;

    // 0x180ce127a: mov rbx, qword ptr [rbp - 0x130]
    rbx = v2673;

    // 0x180ce1281: mov r15, qword ptr [rbp - 0x10]
    r15 = v9324;

    // 0x180ce1288: mov r15, qword ptr [rbp - 0x108]
    r15 = v9395;

    // 0x180ce1293: sub rax, rdx
    rax = v10149;

    // 0x180ce1296: sbb r10, rsi
    r10 = v10159;

    // 0x180ce12a5: add r13, rax
    r13 = v10099;

    // 0x180ce12ab: mov r12, r10
    r12 = v10222;

    // 0x180ce12ae: mov r10d, dword ptr [rbp - 0xc0]
    r10 = t95;

    // 0x180ce12b5: and r10b, byte ptr [rbp - 0xb8]
    r10 = t96;

    // 0x180ce12bc: mov r9, qword ptr [rbp - 0xa0]
    r9 = v4408;

    // 0x180ce12c6: and r10b, r9b
    r10 = t97;

    // 0x180ce12cd: mov r10d, dword ptr [rbp - 0x1c]
    r10 = t98;

    // 0x180ce12fd: sub rdi, rdx
    rdi = v10069;

    // 0x180ce1300: sbb rcx, rsi
    rcx = v10087;

    // 0x180ce1303: mov rdx, qword ptr [rbp - 0x98]
    rdx = v9864;

    // 0x180ce1311: sub rdi, rax
    rdi = v10329;

    // 0x180ce1314: sbb rcx, r12
    rcx = v10337;

    // 0x180ce1317: mov rax, qword ptr [rbp - 0x90]
    rax = v9956;

    // 0x180ce1325: mov rax, rdi
    rax = v10358;

    // 0x180ce1336: or rcx, rdx
    rcx = v10390;

    // 0x180ce1339: add rax, r13
    rax = v10230;

    // 0x180ce135f: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6550;

    // 0x180ce1363: mov r15, qword ptr [rbp - 0x50]
    r15 = v7787;

    // 0x180ce136b: mov rcx, qword ptr [rbp - 0x68]
    rcx = v6268;

    // 0x180ce136f: add rcx, rdx
    rcx = v10468;

    // 0x180ce1375: mov rsi, rcx
    rsi = v10470;

    // 0x180ce1378: mov r11, qword ptr [rbp - 0x40]
    r11 = v8018;

    // 0x180ce1380: add rdx, rax
    rdx = v10490;

    // 0x180ce1383: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6527;

    // 0x180ce1387: sub rcx, rdx
    rcx = v10502;

    // 0x180ce138a: mov r9, qword ptr [rbp - 0x48]
    r9 = v8303;

    // 0x180ce1392: mov rdi, rcx
    rdi = v10514;

    // 0x180ce1395: mov r8, qword ptr [rbp - 0x128]
    r8 = v7268;

    // 0x180ce139c: mov rcx, r8
    rcx = v10520;

    // 0x180ce13a2: sub rcx, rax
    rcx = v10524;

    // 0x180ce13a5: sub rcx, rdi
    rcx = v10532;

    // 0x180ce13c1: add rsi, rax
    rsi = v10486;

    // 0x180ce13c4: sub rdx, rax
    rdx = v10558;

    // 0x180ce13c7: add rsi, rdi
    rsi = v10566;

    // 0x180ce13ca: sub rdx, rdi
    rdx = v10574;

    // 0x180ce13cd: add rsi, rcx
    rsi = v10582;

    // 0x180ce13d0: sub rdx, rcx
    rdx = v10590;

    // 0x180ce13d3: mov r14, qword ptr [rbp - 0x70]
    r14 = v9322;

    // 0x180ce13db: add rdx, rsi
    rdx = v10598;

    // 0x180ce13e5: mov rdx, qword ptr [rbp - 0x1e0]
    rdx = v4593;

    // 0x180ce13ec: sub rdx, r8
    rdx = v10639;

    // 0x180ce13ef: mov rcx, qword ptr [rbp - 0x1e8]
    rcx = v4580;

    // 0x180ce13f6: sbb rcx, 0
    rcx = v10649;

    // 0x180ce13fa: mov rsi, r11
    rsi = v10488;

    // 0x180ce140c: or rdx, rcx
    rdx = v10677;

    // 0x180ce140f: add rax, r8
    rax = v10520;

    // 0x180ce1424: mov rcx, qword ptr [rbp - 0x100]
    rcx = v7387;

    // 0x180ce142b: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v8093;

    // 0x180ce1446: mov r12, r11
    r12 = v10488;

    // 0x180ce1449: add rax, rcx
    rax = v10731;

    // 0x180ce144c: mov rcx, rax
    rcx = v10759;

    // 0x180ce1452: mov rdx, rcx
    rdx = v10769;

    // 0x180ce1455: mov r8, qword ptr [rbp - 0x138]
    r8 = v4446;

    // 0x180ce146c: mov r10, qword ptr [rbp - 0x78]
    r10 = v8620;

    // 0x180ce1474: sub rcx, rsi
    rcx = v10769;

    // 0x180ce1484: mov r11, qword ptr [rbp - 0x80]
    r11 = v8891;

    // 0x180ce148c: sub rdx, rsi
    rdx = v10781;

    // 0x180ce148f: sub rdx, rdi
    rdx = v10829;

    // 0x180ce14a2: add rax, rsi
    rax = v10855;

    // 0x180ce14a5: add rax, rdi
    rax = v10863;

    // 0x180ce14b9: add rdx, rcx
    rdx = v10881;

    // 0x180ce14c3: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v8651;

    // 0x180ce14ca: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v9221;

    // 0x180ce14d1: sub rdx, rcx
    rdx = t99;

    // 0x180ce14de: add rax, rdx
    rax = t100;

    // 0x180ce14e8: mov rdx, rcx
    rdx = v10938;

    // 0x180ce14f8: add rcx, rax
    rcx = v10950;

    // 0x180ce150c: mov rdx, qword ptr [rbp - 0x28]
    rdx = v7744;

    // 0x180ce152c: add rdx, rcx
    rdx = v10991;

    // 0x180ce152f: imul rdx, r15
    rdx = v10993;

    // 0x180ce1547: sub rcx, rsi
    rcx = v11005;

    // 0x180ce1557: imul rdi, r9
    rdi = v11037;

    // 0x180ce1570: sub rcx, r9
    rcx = v11049;

    // 0x180ce1584: sub rcx, r10
    rcx = v11065;

    // 0x180ce158e: add rax, qword ptr [rbp - 0x118]
    rax = v4472;

    // 0x180ce1598: add rax, rsi
    rax = v11115;

    // 0x180ce159e: add rax, r9
    rax = v11131;

    // 0x180ce15a1: add rax, r10
    rax = v11139;

    // 0x180ce15a4: add rax, rcx
    rax = v11147;

    // 0x180ce15b8: mov r12, rbx
    r12 = v10167;

    // 0x180ce15c2: pop rbp
    rbp = v2057;

    // 0x1803f9850: mov rsp, r12
    rsp = v11181;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v10182;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v9525;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v10345;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v10374;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v9987;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x10;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v10620;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185a9d: mov rsi, rdx
    rsi = v11225;

    // 0x180185aa0: mov rbx, rcx
    rbx = v11223;

    // 0x180185aad: mov rdx, rcx
    rdx = v11223;

    // 0x180185ab0: imul rdx, rax
    rdx = t101;

    // 0x180185ab4: mov r15, rdx
    r15 = v11375;

    // 0x180185ab7: shr r15, 0x20
    r15 = t102;

    // 0x180185abb: mov rcx, rdx
    rcx = v11375;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t103;

    // 0x180185ac2: shr r15, cl
    r15 = t104;

    // 0x180185ac5: xor r15, rdx
    r15 = t105;

    // 0x180185ac8: imul r15, rax
    r15 = t106;

    // 0x180185acc: xor r15, rbx
    r15 = t107;

    // 0x180185ad9: imul rax, r15
    rax = t108;

    // 0x180185ae4: neg rax
    rax = t109;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t110;

    // 0x180185b00: neg rax
    rax = t111;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t112;

    // 0x180185b1c: neg rax
    rax = t113;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t114;

    // 0x180185b38: neg rax
    rax = t115;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t116;

    // 0x180185b57: xor r8, rbx
    r8 = t117;

    // 0x180185b5a: xor r8, rax
    r8 = t118;

    // 0x180185b67: imul rax, r15
    rax = t119;

    // 0x180185b72: sub r9, rax
    r9 = t120;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t121;
    *(uint8_t*)0x7fff001fee4e = t122;
    *(uint8_t*)0x7fff001fee4d = t123;
    *(uint8_t*)0x7fff001fee4c = t124;
    *(uint8_t*)0x7fff001fee4b = t125;
    *(uint8_t*)0x7fff001fee4a = t126;
    *(uint8_t*)0x7fff001fee49 = t127;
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
    *(uint8_t*)0x7fff001fee7f = t128;
    *(uint8_t*)0x7fff001fee7e = t129;
    *(uint8_t*)0x7fff001fee7d = t130;
    *(uint8_t*)0x7fff001fee7c = t131;
    *(uint8_t*)0x7fff001fee7b = t132;
    *(uint8_t*)0x7fff001fee7a = t133;
    *(uint8_t*)0x7fff001fee79 = t134;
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
    *(uint8_t*)0x7fff001fee27 = t135;
    *(uint8_t*)0x7fff001fee26 = t136;
    *(uint8_t*)0x7fff001fee25 = t137;
    *(uint8_t*)0x7fff001fee24 = t138;
    *(uint8_t*)0x7fff001fee23 = t139;
    *(uint8_t*)0x7fff001fee22 = t140;
    *(uint8_t*)0x7fff001fee21 = t141;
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
    *(uint8_t*)0x7fff001feebf = t142;
    *(uint8_t*)0x7fff001feebe = t143;
    *(uint8_t*)0x7fff001feebd = t144;
    *(uint8_t*)0x7fff001feebc = t145;
    *(uint8_t*)0x7fff001feebb = t146;
    *(uint8_t*)0x7fff001feeba = t147;
    *(uint8_t*)0x7fff001feeb9 = t148;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t149;
    *(uint8_t*)0x7fff001feec6 = t150;
    *(uint8_t*)0x7fff001feec5 = t151;
    *(uint8_t*)0x7fff001feec4 = t152;
    *(uint8_t*)0x7fff001feec3 = t153;
    *(uint8_t*)0x7fff001feec2 = t154;
    *(uint8_t*)0x7fff001feec1 = t155;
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
    *(uint8_t*)0x7fff001feee7 = t156;
    *(uint8_t*)0x7fff001feee6 = t157;
    *(uint8_t*)0x7fff001feee5 = t158;
    *(uint8_t*)0x7fff001feee4 = t159;
    *(uint8_t*)0x7fff001feee3 = t160;
    *(uint8_t*)0x7fff001feee2 = t161;
    *(uint8_t*)0x7fff001feee1 = t162;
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
    *(uint8_t*)0x7fff001feeff = t163;
    *(uint8_t*)0x7fff001feefe = t164;
    *(uint8_t*)0x7fff001feefd = t165;
    *(uint8_t*)0x7fff001feefc = t166;
    *(uint8_t*)0x7fff001feefb = t167;
    *(uint8_t*)0x7fff001feefa = t168;
    *(uint8_t*)0x7fff001feef9 = t169;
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
    *(uint8_t*)0x7fff001fef0f = t170;
    *(uint8_t*)0x7fff001fef0e = t171;
    *(uint8_t*)0x7fff001fef0d = t172;
    *(uint8_t*)0x7fff001fef0c = t173;
    *(uint8_t*)0x7fff001fef0b = t174;
    *(uint8_t*)0x7fff001fef0a = t175;
    *(uint8_t*)0x7fff001fef09 = t176;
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
    *(uint8_t*)0x7fff001fef37 = t177;
    *(uint8_t*)0x7fff001fef36 = t178;
    *(uint8_t*)0x7fff001fef35 = t179;
    *(uint8_t*)0x7fff001fef34 = t180;
    *(uint8_t*)0x7fff001fef33 = t181;
    *(uint8_t*)0x7fff001fef32 = t182;
    *(uint8_t*)0x7fff001fef31 = t183;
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
    *(uint8_t*)0x7fff001fef67 = t184;
    *(uint8_t*)0x7fff001fef66 = t185;
    *(uint8_t*)0x7fff001fef65 = t186;
    *(uint8_t*)0x7fff001fef64 = t187;
    *(uint8_t*)0x7fff001fef63 = t188;
    *(uint8_t*)0x7fff001fef62 = t189;
    *(uint8_t*)0x7fff001fef61 = t190;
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
    *(uint8_t*)0x7fff001fef7f = t191;
    *(uint8_t*)0x7fff001fef7e = t192;
    *(uint8_t*)0x7fff001fef7d = t193;
    *(uint8_t*)0x7fff001fef7c = t194;
    *(uint8_t*)0x7fff001fef7b = t195;
    *(uint8_t*)0x7fff001fef7a = t196;
    *(uint8_t*)0x7fff001fef79 = t197;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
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
    *(uint8_t*)0x7fff001fefbf = t198;
    *(uint8_t*)0x7fff001fefbe = t199;
    *(uint8_t*)0x7fff001fefbd = t200;
    *(uint8_t*)0x7fff001fefbc = t201;
    *(uint8_t*)0x7fff001fefbb = t202;
    *(uint8_t*)0x7fff001fefba = t203;
    *(uint8_t*)0x7fff001fefb9 = t204;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803ff8f2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1816a6bd6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1816a6be7: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180cdfb48: push rbp
    *(uint8_t*)0x7fff001fee37 = t198;
    *(uint8_t*)0x7fff001fee36 = t199;
    *(uint8_t*)0x7fff001fee35 = t200;
    *(uint8_t*)0x7fff001fee34 = t201;
    *(uint8_t*)0x7fff001fee33 = t202;
    *(uint8_t*)0x7fff001fee32 = t203;
    *(uint8_t*)0x7fff001fee31 = t204;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180cdfb5b: mov qword ptr [rbp - 0x130], r12
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xee;
    *(uint64_t*)0x7fff001fed00 = v2673;

    // 0x180cdfb72: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v2809;

    // 0x180cdfb81: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v2831;

    // 0x180cdfb88: cmp r9, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x180cdfcaf: cmp r10, rax
    *(bytes<0>*)<sym> = 0xf113c60a6a5a1c57;

    // 0x180cdfcbc: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3210;

    // 0x180cdfcd4: cmp r12, rax
    *(bytes<0>*)<sym> = 0x3cb905b08bc5af79;

    // 0x180cdfcea: cmp r12, rax
    *(bytes<0>*)<sym> = 0x3cb905b08bc5af7a;

    // 0x180cdfcf3: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3273;

    // 0x180cdfd10: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3303;

    // 0x180cdfd16: cmp r13d, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x180cdfd33: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3364;

    // 0x180cdfd39: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180cdfe5f: cmp r9, rax
    *(bytes<0>*)<sym> = 0x912c78e85f41fe2e;

    // 0x180cdfe6c: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3748;

    // 0x180cdfe92: cmp r11, rax
    *(bytes<0>*)<sym> = 0x84b67ba53736fdf;

    // 0x180cdfea6: cmp r11, rax
    *(bytes<0>*)<sym> = 0x84b67ba53736fe0;

    // 0x180cdfea9: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x96;
    *(uint8_t*)0x7fff001fee1e = 0xf1;
    *(uint8_t*)0x7fff001fee1d = 0xbf;
    *(uint8_t*)0x7fff001fee1c = 0x90;
    *(uint8_t*)0x7fff001fee1b = 0x6d;
    *(uint8_t*)0x7fff001fee1a = 0x7e;
    *(uint8_t*)0x7fff001fee19 = 0x4c;
    *(uint64_t*)0x7fff001fee18 = v3242;

    // 0x180cdfec4: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3864;

    // 0x180cdfecc: cmp r14d, eax
    *(bytes<0>*)<sym> = 0x8;

    // 0x180cdfee6: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3934;

    // 0x180cdfeea: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ce0015: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ce0023: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4313;

    // 0x180ce0050: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xbd24df3561001ebb;

    // 0x180ce0066: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xbd24df3561001ebc;

    // 0x180ce0090: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x3;
    *(uint8_t*)0x7fff001fecfe = 0x5a;
    *(uint8_t*)0x7fff001fecfd = 0x1;
    *(uint8_t*)0x7fff001fecfc = 0x54;
    *(uint8_t*)0x7fff001fecfb = 0x66;
    *(uint8_t*)0x7fff001fecfa = 0xd4;
    *(uint8_t*)0x7fff001fecf9 = 0x25;
    *(uint64_t*)0x7fff001fecf8 = v4446;

    // 0x180ce009b: mov qword ptr [rbp - 0x1a8], rsi
    *(uint8_t*)0x7fff001fec8f = t205;
    *(uint8_t*)0x7fff001fec8e = t206;
    *(uint8_t*)0x7fff001fec8d = t207;
    *(uint8_t*)0x7fff001fec8c = t208;
    *(uint8_t*)0x7fff001fec8b = t209;
    *(uint8_t*)0x7fff001fec8a = t210;
    *(uint8_t*)0x7fff001fec89 = t211;
    *(uint64_t*)0x7fff001fec88 = v4459;

    // 0x180ce00a6: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x7f;
    *(uint8_t*)0x7fff001fed1a = 0xff;
    *(uint8_t*)0x7fff001fed19 = 0xb6;
    *(uint64_t*)0x7fff001fed18 = v4472;

    // 0x180ce00b8: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t212;
    *(uint8_t*)0x7fff001fed9e = t213;
    *(uint8_t*)0x7fff001fed9d = t214;
    *(uint8_t*)0x7fff001fed9c = t215;
    *(uint8_t*)0x7fff001fed9b = t216;
    *(uint8_t*)0x7fff001fed9a = t217;
    *(uint8_t*)0x7fff001fed99 = t218;
    *(uint64_t*)0x7fff001fed98 = v4487;

    // 0x180ce00c6: mov qword ptr [rbp - 0x1c0], rsi
    *(uint8_t*)0x7fff001fec77 = t219;
    *(uint8_t*)0x7fff001fec76 = t220;
    *(uint8_t*)0x7fff001fec75 = t221;
    *(uint8_t*)0x7fff001fec74 = t222;
    *(uint8_t*)0x7fff001fec73 = t223;
    *(uint8_t*)0x7fff001fec72 = t224;
    *(uint8_t*)0x7fff001fec71 = t225;
    *(uint64_t*)0x7fff001fec70 = v4500;

    // 0x180ce00d4: mov qword ptr [rbp - 0x1c8], rsi
    *(uint8_t*)0x7fff001fec6f = t226;
    *(uint8_t*)0x7fff001fec6e = t227;
    *(uint8_t*)0x7fff001fec6d = t228;
    *(uint8_t*)0x7fff001fec6c = t229;
    *(uint8_t*)0x7fff001fec6b = t230;
    *(uint8_t*)0x7fff001fec6a = t231;
    *(uint8_t*)0x7fff001fec69 = t232;
    *(uint64_t*)0x7fff001fec68 = v4513;

    // 0x180ce00e2: mov qword ptr [rbp - 0x100], r11
    *(uint64_t*)0x7fff001fed30 = v4526;

    // 0x180ce00f0: mov qword ptr [rbp - 0x1b8], rsi
    *(uint8_t*)0x7fff001fec7f = t233;
    *(uint8_t*)0x7fff001fec7e = t234;
    *(uint8_t*)0x7fff001fec7d = t235;
    *(uint8_t*)0x7fff001fec7c = t236;
    *(uint8_t*)0x7fff001fec7b = t237;
    *(uint8_t*)0x7fff001fec7a = t238;
    *(uint8_t*)0x7fff001fec79 = t239;
    *(uint64_t*)0x7fff001fec78 = v4539;

    // 0x180ce00fe: mov qword ptr [rbp - 0x1d8], rsi
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v4552;

    // 0x180ce010c: mov qword ptr [rbp - 0x1d0], rsi
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v4565;

    // 0x180ce0121: mov qword ptr [rbp - 0x1e8], rdi
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v4580;

    // 0x180ce012f: mov qword ptr [rbp - 0x1e0], rdi
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v4593;

    // 0x180ce0136: mov qword ptr [rcx + rax], rsi
    *(uint8_t*)0x7fff001fece7 = t240;
    *(uint8_t*)0x7fff001fece6 = t241;
    *(uint8_t*)0x7fff001fece5 = t242;
    *(uint8_t*)0x7fff001fece4 = t243;
    *(uint8_t*)0x7fff001fece3 = t244;
    *(uint8_t*)0x7fff001fece2 = t245;
    *(uint8_t*)0x7fff001fece1 = t246;
    *(uint64_t*)0x7fff001fece0 = v4578;

    // 0x180ce015a: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = t247;
    *(uint8_t*)0x7fff001feda6 = t248;
    *(uint8_t*)0x7fff001feda5 = t249;
    *(uint8_t*)0x7fff001feda4 = t250;
    *(uint8_t*)0x7fff001feda3 = t251;
    *(uint8_t*)0x7fff001feda2 = t252;
    *(uint8_t*)0x7fff001feda1 = t253;
    *(uint64_t*)0x7fff001feda0 = v4485;

    // 0x180ce01ad: add r14d, esi
    *(bytes<0>*)<sym> = t254;

    // 0x180ce01b0: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = t255;
    *(uint8_t*)0x7fff001fed4e = t256;
    *(uint8_t*)0x7fff001fed4d = t257;
    *(uint8_t*)0x7fff001fed4c = t258;
    *(uint8_t*)0x7fff001fed4b = t259;
    *(uint8_t*)0x7fff001fed4a = t260;
    *(uint8_t*)0x7fff001fed49 = t261;
    *(uint64_t*)0x7fff001fed48 = v4750;

    // 0x180ce01c6: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3842;

    // 0x180ce01d1: mov qword ptr [rbp - 0xe0], r9
    *(uint64_t*)0x7fff001fed50 = v4802;

    // 0x180ce01f1: cmp rsi, rdi
    *(bytes<0>*)<sym> = t262;

    // 0x180ce01f4: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t263;
    *(uint8_t*)0x7fff001fed46 = t264;
    *(uint8_t*)0x7fff001fed45 = t265;
    *(uint8_t*)0x7fff001fed44 = t266;
    *(uint8_t*)0x7fff001fed43 = t267;
    *(uint8_t*)0x7fff001fed42 = t268;
    *(uint8_t*)0x7fff001fed41 = t269;
    *(uint64_t*)0x7fff001fed40 = v4840;

    // 0x180ce01ff: mov qword ptr [rbp - 0xf8], r9
    *(uint64_t*)0x7fff001fed38 = v4873;

    // 0x180ce020c: lea esi, [r14 + r9]
    *(bytes<0>*)<sym> = t270;

    // 0x180ce027a: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v5003;

    // 0x180ce02b8: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4408;

    // 0x180ce02c6: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint64_t*)0x7fff001fed80 = v5105;

    // 0x180ce02d1: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5124;

    // 0x180ce02e9: cmp rax, qword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = v5143;

    // 0x180ce0322: cmp r10d, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ce033e: test edi, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ce038a: cmp ecx, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ce03a4: test edi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ce03fe: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v5532;

    // 0x180ce043b: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5652;

    // 0x180ce045b: cmp rax, 0x1c
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ce048d: cmp r10d, 0x1c
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ce04a8: test edi, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ce04ec: cmp ecx, 0x1c
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ce0508: test edi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ce055a: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v6062;

    // 0x180ce0594: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0xf0;
    *(uint8_t*)0x7fff001fed7a = 0x56;
    *(uint8_t*)0x7fff001fed79 = 0x64;
    *(uint64_t*)0x7fff001fed78 = v6154;

    // 0x180ce05b7: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6186;

    // 0x180ce05c7: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0xf;
    *(uint8_t*)0x7fff001feca2 = 0xc9;
    *(uint8_t*)0x7fff001feca1 = 0x8;
    *(uint64_t*)0x7fff001feca0 = v6209;

    // 0x180ce05d1: cmp rax, qword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = v6177;

    // 0x180ce05fe: cmp r12d, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ce0618: test r8d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ce0642: mov qword ptr [rbp - 0x1a0], r12
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v6375;

    // 0x180ce0657: cmp edx, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ce066d: test r15d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ce06a0: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6531;

    // 0x180ce06ab: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6550;

    // 0x180ce06b5: mov qword ptr [rbp - 0x198], r14
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v6573;

    // 0x180ce06d8: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6527;

    // 0x180ce0708: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v6682;

    // 0x180ce070c: cmp rdx, qword ptr [rbp - 0xf0]
    *(bytes<0>*)<sym> = t271;

    // 0x180ce071a: adc edi, dword ptr [rbp - 0xf8]
    *(bytes<0>*)<sym> = t272;

    // 0x180ce0730: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6268;

    // 0x180ce07a5: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t273;
    *(uint8_t*)0x7fff001fed4e = t274;
    *(uint8_t*)0x7fff001fed4d = t275;
    *(uint8_t*)0x7fff001fed4c = t276;
    *(uint8_t*)0x7fff001fed4b = t277;
    *(uint8_t*)0x7fff001fed4a = t278;
    *(uint8_t*)0x7fff001fed49 = t279;
    *(uint64_t*)0x7fff001fed48 = v6859;

    // 0x180ce07dd: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x1;
    *(uint8_t*)0x7fff001fecab = 0x80;
    *(uint8_t*)0x7fff001fecaa = 0x2f;
    *(uint8_t*)0x7fff001feca9 = 0x1b;
    *(uint64_t*)0x7fff001feca8 = v6930;

    // 0x180ce086a: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x75;
    *(uint8_t*)0x7fff001fed3e = 0x76;
    *(uint8_t*)0x7fff001fed3d = 0xf3;
    *(uint8_t*)0x7fff001fed3c = 0x99;
    *(uint8_t*)0x7fff001fed3b = 0xab;
    *(uint8_t*)0x7fff001fed3a = 0x2b;
    *(uint8_t*)0x7fff001fed39 = 0x3;
    *(uint64_t*)0x7fff001fed38 = v7088;

    // 0x180ce0875: mov qword ptr [rbp - 0x180], r9
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v7107;

    // 0x180ce08a8: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v7178;

    // 0x180ce08b2: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v7197;

    // 0x180ce0952: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = 0xaf;
    *(uint8_t*)0x7fff001fed36 = 0x2b;
    *(uint8_t*)0x7fff001fed35 = 0xf8;
    *(uint8_t*)0x7fff001fed34 = 0xc2;
    *(uint8_t*)0x7fff001fed33 = 0x78;
    *(uint8_t*)0x7fff001fed32 = 0x5d;
    *(uint8_t*)0x7fff001fed31 = 0x56;
    *(uint64_t*)0x7fff001fed30 = v7387;

    // 0x180ce0975: cmp r8, rax
    *(bytes<0>*)<sym> = 0xc7abdfa097fcd46f;

    // 0x180ce09ba: cmp r11, rax
    *(bytes<0>*)<sym> = 0x12599387f7b9f517;

    // 0x180ce09f1: mov dword ptr [rbp - 0x120], r15d
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint8_t*)0x7fff001fed10 = 0x0;
    *(uint32_t*)0x7fff001fed10 = 0x0;

    // 0x180ce0a0e: cmp r11, rax
    *(bytes<0>*)<sym> = 0x8d048045266c3b3a;

    // 0x180ce0a17: mov dword ptr [rbp - 0x11c], ecx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint32_t*)0x7fff001fed14 = 0x0;

    // 0x180ce0a86: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7744;

    // 0x180ce0aa8: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7787;

    // 0x180ce0abf: cmp r8, rax
    *(bytes<0>*)<sym> = 0x29c858cb454e627e;

    // 0x180ce0b03: mov qword ptr [r12 + rax], rcx
    *(uint64_t*)0x7fff001fece0 = v7876;

    // 0x180ce0b21: cmp r11, rax
    *(bytes<0>*)<sym> = 0x26f2216999520b37;

    // 0x180ce0b65: cmp r11, rax
    *(bytes<0>*)<sym> = 0xe5c4b7eef7932a7c;

    // 0x180ce0b78: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8018;

    // 0x180ce0baf: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = 0xb;
    *(uint8_t*)0x7fff001fed56 = 0x9f;
    *(uint8_t*)0x7fff001fed55 = 0xf8;
    *(uint8_t*)0x7fff001fed54 = 0x6b;
    *(uint8_t*)0x7fff001fed53 = 0x2;
    *(uint8_t*)0x7fff001fed52 = 0x9;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v8093;

    // 0x180ce0c3f: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x2a;

    // 0x180ce0c5f: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8303;

    // 0x180ce0c79: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x9e0cba7f882019c4;

    // 0x180ce0c82: mov dword ptr [rbp - 0xb0], ecx
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x180ce0ccc: cmp r8, rax
    *(bytes<0>*)<sym> = 0x971a53d19f09fc8d;

    // 0x180ce0cd5: mov dword ptr [rbp - 0xa8], ecx
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x180ce0ce8: mov qword ptr [rbp - 0x128], r13
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v7268;

    // 0x180ce0d36: cmp r10, rax
    *(bytes<0>*)<sym> = 0x132f70121cffe855;

    // 0x180ce0d3f: mov dword ptr [rbp - 0xc8], ecx
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x180ce0d78: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8620;

    // 0x180ce0d86: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x2;
    *(uint8_t*)0x7fff001fed5e = 0x5;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0xa2;
    *(uint8_t*)0x7fff001fed5b = 0x84;
    *(uint8_t*)0x7fff001fed5a = 0x6a;
    *(uint8_t*)0x7fff001fed59 = 0x51;
    *(uint64_t*)0x7fff001fed58 = v8651;

    // 0x180ce0d93: mov qword ptr [rbp - 0x168], r12
    *(uint8_t*)0x7fff001feccf = 0x4;
    *(uint8_t*)0x7fff001fecce = 0xc4;
    *(uint8_t*)0x7fff001feccd = 0x5c;
    *(uint8_t*)0x7fff001feccc = 0x3b;
    *(uint8_t*)0x7fff001feccb = 0xa9;
    *(uint8_t*)0x7fff001fecca = 0x49;
    *(uint8_t*)0x7fff001fecc9 = 0xfb;
    *(uint64_t*)0x7fff001fecc8 = v8301;

    // 0x180ce0da0: mov qword ptr [rbp - 0x170], r15
    *(uint8_t*)0x7fff001fecc7 = 0xba;
    *(uint8_t*)0x7fff001fecc6 = 0xa2;
    *(uint8_t*)0x7fff001fecc5 = 0x77;
    *(uint8_t*)0x7fff001fecc4 = 0x9a;
    *(uint8_t*)0x7fff001fecc3 = 0xb9;
    *(uint8_t*)0x7fff001fecc2 = 0x36;
    *(uint8_t*)0x7fff001fecc1 = 0x46;
    *(uint64_t*)0x7fff001fecc0 = v8320;

    // 0x180ce0deb: mov ecx, esi
    *(bytes<0>*)<sym> = t280;

    // 0x180ce0e16: mov ecx, esi
    *(bytes<0>*)<sym> = t281;

    // 0x180ce0e4d: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v8891;

    // 0x180ce0e62: cmp r10, rcx
    *(bytes<0>*)<sym> = t282;

    // 0x180ce0ea8: mov ecx, esi
    *(bytes<0>*)<sym> = t283;

    // 0x180ce0ebb: mov dword ptr [rsi + rcx], ebx
    *(uint32_t*)0x7fff001fece0 = 0x2e;

    // 0x180ce0ed5: cmp r14, rcx
    *(bytes<0>*)<sym> = t284;

    // 0x180ce0edc: mov dword ptr [rbp - 0x1c], r8d
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = t285;
    *(uint32_t*)0x7fff001fee14 = t286;

    // 0x180ce0f03: mov ecx, esi
    *(bytes<0>*)<sym> = t287;

    // 0x180ce0f0f: mov ebx, r11d
    *(bytes<0>*)<sym> = t288;

    // 0x180ce0f27: cmp r14, rcx
    *(bytes<0>*)<sym> = t289;

    // 0x180ce0f2e: mov r11d, esi
    *(bytes<0>*)<sym> = t290;

    // 0x180ce0f31: mov dword ptr [rbp - 0xc0], esi
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint32_t*)0x7fff001fed70 = t290;

    // 0x180ce0f5a: mov ecx, r8d
    *(bytes<0>*)<sym> = t291;

    // 0x180ce0f72: mov qword ptr [r8 + rax], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x1;
    *(uint8_t*)0x7fff001fece3 = 0x80;
    *(uint8_t*)0x7fff001fece2 = 0x2f;
    *(uint8_t*)0x7fff001fece1 = 0x1b;
    *(uint64_t*)0x7fff001fece0 = v9193;

    // 0x180ce0f88: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t292;
    *(uint8_t*)0x7fff001fed66 = t293;
    *(uint8_t*)0x7fff001fed65 = t294;
    *(uint8_t*)0x7fff001fed64 = t295;
    *(uint8_t*)0x7fff001fed63 = t296;
    *(uint8_t*)0x7fff001fed62 = t297;
    *(uint8_t*)0x7fff001fed61 = t298;
    *(uint64_t*)0x7fff001fed60 = v9221;

    // 0x180ce0fda: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0xfa;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0xe7;
    *(uint8_t*)0x7fff001fee24 = 0x2a;
    *(uint8_t*)0x7fff001fee23 = 0x6e;
    *(uint8_t*)0x7fff001fee22 = 0xcb;
    *(uint8_t*)0x7fff001fee21 = 0x34;
    *(uint64_t*)0x7fff001fee20 = v9324;

    // 0x180ce0ffc: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v9322;

    // 0x180ce1007: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t299;
    *(uint8_t*)0x7fff001fed2e = t300;
    *(uint8_t*)0x7fff001fed2d = t301;
    *(uint8_t*)0x7fff001fed2c = t302;
    *(uint8_t*)0x7fff001fed2b = t303;
    *(uint8_t*)0x7fff001fed2a = t304;
    *(uint8_t*)0x7fff001fed29 = t305;
    *(uint64_t*)0x7fff001fed28 = v9395;

    // 0x180ce1039: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v9452;

    // 0x180ce104d: mov dword ptr [rbp - 0x20], ecx
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint8_t*)0x7fff001fee10 = 0x2a;
    *(uint32_t*)0x7fff001fee10 = 0x2a;

    // 0x180ce1169: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v9864;

    // 0x180ce11bb: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t306;
    *(uint8_t*)0x7fff001feda6 = t307;
    *(uint8_t*)0x7fff001feda5 = t308;
    *(uint8_t*)0x7fff001feda4 = t309;
    *(uint8_t*)0x7fff001feda3 = t310;
    *(uint8_t*)0x7fff001feda2 = t311;
    *(uint8_t*)0x7fff001feda1 = t312;
    *(uint64_t*)0x7fff001feda0 = v9956;

    // 0x180ce1260: movups xmmword ptr [rax + r12], xmm1
    *(uint8_t*)0x7fff001ff31f = 0x0;
    *(uint8_t*)0x7fff001ff31e = 0x0;
    *(uint8_t*)0x7fff001ff31d = 0x0;
    *(uint8_t*)0x7fff001ff31c = 0x0;
    *(uint8_t*)0x7fff001ff31b = 0x0;
    *(uint8_t*)0x7fff001ff31a = 0x0;
    *(uint8_t*)0x7fff001ff319 = 0x0;
    *(uint8_t*)0x7fff001ff318 = 0x0;
    *(uint8_t*)0x7fff001ff317 = 0x0;
    *(uint8_t*)0x7fff001ff316 = 0x0;
    *(uint8_t*)0x7fff001ff315 = 0x0;
    *(uint8_t*)0x7fff001ff314 = 0x0;
    *(uint8_t*)0x7fff001ff313 = 0x0;
    *(uint8_t*)0x7fff001ff312 = 0x0;
    *(uint8_t*)0x7fff001ff311 = 0x0;
    *(uint128_t*)0x7fff001ff310 = 0x10;

    // 0x180ce1285: mov qword ptr [rbx], r15
    *(uint8_t*)0x7fff001fee47 = 0xfa;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0xe7;
    *(uint8_t*)0x7fff001fee44 = 0x2a;
    *(uint8_t*)0x7fff001fee43 = 0x6e;
    *(uint8_t*)0x7fff001fee42 = 0xcb;
    *(uint8_t*)0x7fff001fee41 = 0x34;
    *(uint64_t*)0x7fff001fee40 = v10169;

    // 0x180ce128f: mov qword ptr [rbx + 0x38], r15
    *(uint8_t*)0x7fff001fee7f = t313;
    *(uint8_t*)0x7fff001fee7e = t314;
    *(uint8_t*)0x7fff001fee7d = t315;
    *(uint8_t*)0x7fff001fee7c = t316;
    *(uint8_t*)0x7fff001fee7b = t317;
    *(uint8_t*)0x7fff001fee7a = t318;
    *(uint8_t*)0x7fff001fee79 = t319;
    *(uint64_t*)0x7fff001fee78 = v10182;

    // 0x180ce1299: mov qword ptr [rbx + 0x78], r9
    *(uint8_t*)0x7fff001feebf = t320;
    *(uint8_t*)0x7fff001feebe = t321;
    *(uint8_t*)0x7fff001feebd = t322;
    *(uint8_t*)0x7fff001feebc = t323;
    *(uint8_t*)0x7fff001feebb = t324;
    *(uint8_t*)0x7fff001feeba = t325;
    *(uint8_t*)0x7fff001feeb9 = t326;
    *(uint64_t*)0x7fff001feeb8 = v9525;

    // 0x180ce12ae: mov r10d, dword ptr [rbp - 0xc0]
    *(bytes<0>*)<sym> = t290;

    // 0x180ce12cd: mov r10d, dword ptr [rbp - 0x1c]
    *(bytes<0>*)<sym> = t286;

    // 0x180ce130a: mov qword ptr [rbx + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v10345;

    // 0x180ce131e: mov qword ptr [rbx + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t327;
    *(uint8_t*)0x7fff001feee6 = t328;
    *(uint8_t*)0x7fff001feee5 = t329;
    *(uint8_t*)0x7fff001feee4 = t330;
    *(uint8_t*)0x7fff001feee3 = t331;
    *(uint8_t*)0x7fff001feee2 = t332;
    *(uint8_t*)0x7fff001feee1 = t333;
    *(uint64_t*)0x7fff001feee0 = v10374;

    // 0x180ce132b: mov qword ptr [rbx + 0xb8], r11
    *(uint8_t*)0x7fff001feeff = t334;
    *(uint8_t*)0x7fff001feefe = t335;
    *(uint8_t*)0x7fff001feefd = t336;
    *(uint8_t*)0x7fff001feefc = t337;
    *(uint8_t*)0x7fff001feefb = t338;
    *(uint8_t*)0x7fff001feefa = t339;
    *(uint8_t*)0x7fff001feef9 = t340;
    *(uint64_t*)0x7fff001feef8 = v9987;

    // 0x180ce133f: mov qword ptr [rbx + 0x148], rcx
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v10424;

    // 0x180ce1346: mov qword ptr [rbx + 0x140], rax
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v10416;

    // 0x180ce13de: mov qword ptr [rbx + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v10620;

    // 0x180ce1416: mov qword ptr [rbx + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v10701;

    // 0x180ce141d: mov qword ptr [rbx + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v10693;

    // 0x180ce14bc: mov qword ptr [rbx + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v10893;

    // 0x180ce14fb: mov qword ptr [rbx + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v10958;

    // 0x1803f9853: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x98;
    *(uint64_t*)0x7fff001fee38 = 0x1803f9858;

    // 0x1803f9860: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x98;
    *(uint64_t*)0x7fff001feff8 = 0x1803f9865;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t341;
    *(uint8_t*)0x7fff001feff6 = t342;
    *(uint8_t*)0x7fff001feff5 = t343;
    *(uint8_t*)0x7fff001feff4 = t344;
    *(uint8_t*)0x7fff001feff3 = t345;
    *(uint8_t*)0x7fff001feff2 = t346;
    *(uint8_t*)0x7fff001feff1 = t347;
    *(uint64_t*)0x7fff001feff0 = v11231;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = t348;
    *(uint8_t*)0x7fff001fefee = t349;
    *(uint8_t*)0x7fff001fefed = t350;
    *(uint8_t*)0x7fff001fefec = t351;
    *(uint8_t*)0x7fff001fefeb = t352;
    *(uint8_t*)0x7fff001fefea = t353;
    *(uint8_t*)0x7fff001fefe9 = t354;
    *(uint64_t*)0x7fff001fefe8 = v11235;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v11245;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t355;
    *(uint8_t*)0x7fff001fefde = t356;
    *(uint8_t*)0x7fff001fefdd = t357;
    *(uint8_t*)0x7fff001fefdc = t358;
    *(uint8_t*)0x7fff001fefdb = t359;
    *(uint8_t*)0x7fff001fefda = t360;
    *(uint8_t*)0x7fff001fefd9 = t361;
    *(uint64_t*)0x7fff001fefd8 = v11251;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t362;
    *(uint8_t*)0x7fff001fefd6 = t363;
    *(uint8_t*)0x7fff001fefd5 = t364;
    *(uint8_t*)0x7fff001fefd4 = t365;
    *(uint8_t*)0x7fff001fefd3 = t366;
    *(uint8_t*)0x7fff001fefd2 = t367;
    *(uint8_t*)0x7fff001fefd1 = t368;
    *(uint64_t*)0x7fff001fefd0 = v11209;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t369;
    *(uint8_t*)0x7fff001fefce = t370;
    *(uint8_t*)0x7fff001fefcd = t371;
    *(uint8_t*)0x7fff001fefcc = t372;
    *(uint8_t*)0x7fff001fefcb = t373;
    *(uint8_t*)0x7fff001fefca = t374;
    *(uint8_t*)0x7fff001fefc9 = t375;
    *(uint64_t*)0x7fff001fefc8 = v11243;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x5b;
    *(uint64_t*)0x7fff001fef98 = 0x180185b78;

    // 0xc81c892fb47dc2da: add byte ptr [rax], al
    *(uint8_t*)0x0 = t376;
    *(uint8_t*)0x0 = t376;

    // 0xc81c892fb47dc2dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t377;
    *(uint8_t*)0x0 = t377;

    // 0xc81c892fb47dc2de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t378;
    *(uint8_t*)0x0 = t378;

    // 0xc81c892fb47dc2e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t379;
    *(uint8_t*)0x0 = t379;

    // 0xc81c892fb47dc2e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t380;
    *(uint8_t*)0x0 = t380;

    // 0xc81c892fb47dc2e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t381;
    *(uint8_t*)0x0 = t381;

    // 0xc81c892fb47dc2e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t382;
    *(uint8_t*)0x0 = t382;

    // 0xc81c892fb47dc2e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t383;
    *(uint8_t*)0x0 = t383;

    // 0xc81c892fb47dc2ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t384;
    *(uint8_t*)0x0 = t384;

    // 0xc81c892fb47dc2ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t385;
    *(uint8_t*)0x0 = t385;

    // 0xc81c892fb47dc2ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t386;
    *(uint8_t*)0x0 = t386;

    // 0xc81c892fb47dc2f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t387;
    *(uint8_t*)0x0 = t387;

    // 0xc81c892fb47dc2f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t388;
    *(uint8_t*)0x0 = t388;

    // 0xc81c892fb47dc2f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t389;
    *(uint8_t*)0x0 = t389;

    // 0xc81c892fb47dc2f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t390;
    *(uint8_t*)0x0 = t390;

    // 0xc81c892fb47dc2f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t391;
    *(uint8_t*)0x0 = t391;

    // 0xc81c892fb47dc2fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t392;
    *(uint8_t*)0x0 = t392;

    // 0xc81c892fb47dc2fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t393;
    *(uint8_t*)0x0 = t393;

    // 0xc81c892fb47dc2fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t394;
    *(uint8_t*)0x0 = t394;

    // 0xc81c892fb47dc300: add byte ptr [rax], al
    *(uint8_t*)0x0 = t395;
    *(uint8_t*)0x0 = t395;

    // 0xc81c892fb47dc302: add byte ptr [rax], al
    *(uint8_t*)0x0 = t396;
    *(uint8_t*)0x0 = t396;

    // 0xc81c892fb47dc304: add byte ptr [rax], al
    *(uint8_t*)0x0 = t397;
    *(uint8_t*)0x0 = t397;

    // 0xc81c892fb47dc306: add byte ptr [rax], al
    *(uint8_t*)0x0 = t398;
    *(uint8_t*)0x0 = t398;

    // 0xc81c892fb47dc308: add byte ptr [rax], al
    *(uint8_t*)0x0 = t399;
    *(uint8_t*)0x0 = t399;

    // 0xc81c892fb47dc30a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t400;
    *(uint8_t*)0x0 = t400;

    // 0xc81c892fb47dc30c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t401;
    *(uint8_t*)0x0 = t401;

    // 0xc81c892fb47dc30e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t402;
    *(uint8_t*)0x0 = t402;

    // 0xc81c892fb47dc310: add byte ptr [rax], al
    *(uint8_t*)0x0 = t403;
    *(uint8_t*)0x0 = t403;

    // 0xc81c892fb47dc312: add byte ptr [rax], al
    *(uint8_t*)0x0 = t404;
    *(uint8_t*)0x0 = t404;

    // 0xc81c892fb47dc314: add byte ptr [rax], al
    *(uint8_t*)0x0 = t405;
    *(uint8_t*)0x0 = t405;

    // 0xc81c892fb47dc316: add byte ptr [rax], al
    *(uint8_t*)0x0 = t406;
    *(uint8_t*)0x0 = t406;

    // 0xc81c892fb47dc318: add byte ptr [rax], al
    *(uint8_t*)0x0 = t407;
    *(uint8_t*)0x0 = t407;

    // 0xc81c892fb47dc31a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t408;
    *(uint8_t*)0x0 = t408;

    // 0xc81c892fb47dc31c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t409;
    *(uint8_t*)0x0 = t409;

    // 0xc81c892fb47dc31e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t410;
    *(uint8_t*)0x0 = t410;

    // 0xc81c892fb47dc320: add byte ptr [rax], al
    *(uint8_t*)0x0 = t411;
    *(uint8_t*)0x0 = t411;

    // 0xc81c892fb47dc322: add byte ptr [rax], al
    *(uint8_t*)0x0 = t412;
    *(uint8_t*)0x0 = t412;

    // 0xc81c892fb47dc324: add byte ptr [rax], al
    *(uint8_t*)0x0 = t413;
    *(uint8_t*)0x0 = t413;

    // 0xc81c892fb47dc326: add byte ptr [rax], al
    *(uint8_t*)0x0 = t414;
    *(uint8_t*)0x0 = t414;

    // 0xc81c892fb47dc328: add byte ptr [rax], al
    *(uint8_t*)0x0 = t415;
    *(uint8_t*)0x0 = t415;

    // 0xc81c892fb47dc32a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t416;
    *(uint8_t*)0x0 = t416;
```
