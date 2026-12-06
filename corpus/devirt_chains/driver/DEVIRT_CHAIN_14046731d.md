# Devirtualized pseudocode — chain driver_14046731d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14046731d` |
| seed | `0xfe22a492cb05fb3` |
| insns_emulated | `3757` |
| expected_insns | `1036` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc7ac146427048c7f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1038 |
| raw mem_writes | 6454 |
| stmts after lifting | 2370 |
| constant-only writes before fold | 1451 |
| constant-only writes after fold  | 1451 |
| byte-stores coalesced | 124 |
| stmts killed by DCE | 840 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.69 |

## Final register state (meta.final_regs)

```
   rax = 0xc7ac146427047829
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001feed8
   rip = 0xc7ac146427048c81
```

## CSE common sub-expressions

```
    t1 = zext<?>(v4067)
    t2 = zext<?>(v4076)
    t3 = zext<?>(v6482)
    t4 = zext<?>(v6485)
    t5 = zext<?>(v6495)
    t6 = zext<?>(v6498)
    t7 = zext<?>(v6506)
    t8 = zext<?>(v6515)
    t9 = zext<?>(v6524)
   t10 = zext<?>(v6532)
   t11 = zext<?>(v6541)
   t12 = zext<?>(v6550)
   t13 = zext<?>(v6559)
   t14 = (v6567 >> 0x1f)
   t15 = zext<?>(v6576)
   t16 = zext<?>(v6579)
   t17 = (v6587 >> 0x1e)
   t18 = zext<?>(v6596)
   t19 = concat(0x0, (((~(v6613) & ~(v6617)) == 1) ? 0x1 : 0x0))
   t20 = zext<?>(v6629)
   t21 = zext<?>(v6640)
   t22 = zext<?>(v6649)
   t23 = (v6650 << 0x1f)
   t24 = (v6560 | v6660)
   t25 = zext<?>(v6674)
   t26 = zext<?>(v6682)
   t27 = (v6692 >> 0x3e)
   t28 = (v6690 >> 0x3d)
   t29 = concat(extract<63:8>(v6675), (((~(v6710) & ~(v6714)) == 1) ? 0x1 : 0x0))
   t30 = zext<?>(v6718)
   t31 = zext<?>(v6726)
   t32 = concat(extract<63:8>(v6727), ((v6740 == 1) ? 0x1 : 0x0))
   t33 = concat(0x0, ((((~(v6613) & ~(v6617)) == 1) ? 0x1 : 0x0) & ((v6740 == 1) ? 0x1 : 0x0)))
   t34 = concat(0x0, (((((~(v6613) & ~(v6617)) == 1) ? 0x1 : 0x0) & ((v6740 == 1) ? 0x1 : 0x0)) | (((~(v6710) & ~(v6714)) == 1) ? 0x1 : 0x0)))
   t35 = concat(0x0, ((((((~(v6613) & ~(v6617)) == 1) ? 0x1 : 0x0) & ((v6740 == 1) ? 0x1 : 0x0)) | (((~(v6710) & ~(v6714)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6701)))
   t36 = concat(extract<63:8>(v6694), (extract<7:0>(v6694) + zext<?>(v6768)))
   t37 = concat(extract<63:8>(v6694), ((extract<7:0>(v6694) + zext<?>(v6768)) - ((((((~(v6613) & ~(v6617)) == 1) ? 0x1 : 0x0) & ((v6740 == 1) ? 0x1 : 0x0)) | (((~(v6710) & ~(v6714)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6701))))
   t38 = (v6790 & v6667)
   t39 = concat(extract<63:8>(v6694), (((extract<7:0>(v6694) + zext<?>(v6768)) - ((((((~(v6613) & ~(v6617)) == 1) ? 0x1 : 0x0) & ((v6740 == 1) ? 0x1 : 0x0)) | (((~(v6710) & ~(v6714)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6701))) + 0x1))
   t40 = zext<?>(v6807)
   t41 = (v6808 << 0x3e)
   t42 = (v6792 | v6810)
   t43 = -(v6817)
   t44 = (v6817 + v6854)
   t45 = (v6860 - v6858)
   t46 = (v6846 - v6876)
   t47 = (v6892 - v6858)
   t48 = (v6989 - v6991)
   t49 = concat(extract<63:8>(v6962), 0x0)
   t50 = concat(extract<63:8>(v6675), 0x1)
   t51 = concat(extract<63:8>(v6675), 0x0)
   t52 = (v7083 * v6987)
   t53 = (v7114 - v7089)
   t54 = (v7124 + v7099)
   t55 = (v7085 - v7089)
   t56 = (v7162 + v7154)
   t57 = (v7277 - v6817)
   t58 = (v7287 + v6817)
   t59 = (v7319 - v7312)
   t60 = (v7329 + v7321)
   t61 = -(v7339)
   t62 = (v7339 + v7351)
   t63 = (v7368 - v7375)
   t64 = (v7402 + v7394)
   t65 = -(v7765)
   t66 = (v7787 - v7789)
   t67 = (v7819 + v7817)
   t68 = (v8302 * v8300)
   t69 = (v8308 >> 0x20)
   t70 = (v8317 >> 0x3c)
   t71 = (v8310 >> (zext<64>(extract<7:0>(v8319)) & 0x3f))
   t72 = (v8326 ^ v8304)
   t73 = (v8333 * v8300)
   t74 = (v8340 ^ v8294)
   t75 = (v8351 * v8344)
   t76 = (v8357 ^ v8353)
   t77 = (v8359 * v8292)
   t78 = (v8370 * v8344)
   t79 = -(v8372)
   t80 = (v8388 * v8344)
   t81 = -(v8390)
   t82 = (v8406 * v8344)
   t83 = (v8412 ^ v8294)
   t84 = (v8414 ^ v8408)
   t85 = (v8296 * v8344)
   t86 = (v8448 - v8444)
   t87 = extract<63:56>(v2048)
   t88 = extract<55:48>(v2048)
   t89 = extract<47:40>(v2048)
   t90 = extract<39:32>(v2048)
   t91 = extract<31:24>(v2048)
   t92 = extract<23:16>(v2048)
   t93 = extract<15:8>(v2048)
   t94 = extract<63:56>(v2050)
   t95 = extract<55:48>(v2050)
   t96 = extract<47:40>(v2050)
   t97 = extract<39:32>(v2050)
   t98 = extract<31:24>(v2050)
   t99 = extract<23:16>(v2050)
  t100 = extract<15:8>(v2050)
  t101 = extract<63:56>(v2054)
  t102 = extract<55:48>(v2054)
  t103 = extract<47:40>(v2054)
  t104 = extract<39:32>(v2054)
  t105 = extract<31:24>(v2054)
  t106 = extract<23:16>(v2054)
  t107 = extract<15:8>(v2054)
  t108 = extract<63:56>(v2058)
  t109 = extract<55:48>(v2058)
  t110 = extract<47:40>(v2058)
  t111 = extract<39:32>(v2058)
  t112 = extract<31:24>(v2058)
  t113 = extract<23:16>(v2058)
  t114 = extract<15:8>(v2058)
  t115 = extract<63:56>(v2056)
  t116 = extract<55:48>(v2056)
  t117 = extract<47:40>(v2056)
  t118 = extract<39:32>(v2056)
  t119 = extract<31:24>(v2056)
  t120 = extract<23:16>(v2056)
  t121 = extract<15:8>(v2056)
  t122 = extract<63:56>(v2051)
  t123 = extract<55:48>(v2051)
  t124 = extract<47:40>(v2051)
  t125 = extract<39:32>(v2051)
  t126 = extract<31:24>(v2051)
  t127 = extract<23:16>(v2051)
  t128 = extract<15:8>(v2051)
  t129 = extract<63:56>(v2053)
  t130 = extract<55:48>(v2053)
  t131 = extract<47:40>(v2053)
  t132 = extract<39:32>(v2053)
  t133 = extract<31:24>(v2053)
  t134 = extract<23:16>(v2053)
  t135 = extract<15:8>(v2053)
  t136 = extract<63:56>(v2055)
  t137 = extract<55:48>(v2055)
  t138 = extract<47:40>(v2055)
  t139 = extract<39:32>(v2055)
  t140 = extract<31:24>(v2055)
  t141 = extract<23:16>(v2055)
  t142 = extract<15:8>(v2055)
  t143 = extract<63:56>(v2057)
  t144 = extract<55:48>(v2057)
  t145 = extract<47:40>(v2057)
  t146 = extract<39:32>(v2057)
  t147 = extract<31:24>(v2057)
  t148 = extract<23:16>(v2057)
  t149 = extract<15:8>(v2057)
  t150 = extract<63:56>(v2403)
  t151 = extract<55:48>(v2403)
  t152 = extract<47:40>(v2403)
  t153 = extract<39:32>(v2403)
  t154 = extract<31:24>(v2403)
  t155 = extract<23:16>(v2403)
  t156 = extract<15:8>(v2403)
  t157 = extract<63:56>(v2059)
  t158 = extract<55:48>(v2059)
  t159 = extract<47:40>(v2059)
  t160 = extract<39:32>(v2059)
  t161 = extract<31:24>(v2059)
  t162 = extract<23:16>(v2059)
  t163 = extract<15:8>(v2059)
  t164 = extract<63:56>(v2049)
  t165 = extract<55:48>(v2049)
  t166 = extract<47:40>(v2049)
  t167 = extract<39:32>(v2049)
  t168 = extract<31:24>(v2049)
  t169 = extract<23:16>(v2049)
  t170 = extract<15:8>(v2049)
  t171 = extract<63:56>(v3079)
  t172 = extract<55:48>(v3079)
  t173 = extract<47:40>(v3079)
  t174 = extract<39:32>(v3079)
  t175 = extract<31:24>(v3079)
  t176 = extract<23:16>(v3079)
  t177 = extract<15:8>(v3079)
  t178 = extract<63:56>(v3092)
  t179 = extract<55:48>(v3092)
  t180 = extract<47:40>(v3092)
  t181 = extract<39:32>(v3092)
  t182 = extract<31:24>(v3092)
  t183 = extract<23:16>(v3092)
  t184 = extract<15:8>(v3092)
  t185 = extract<63:56>(v3105)
  t186 = extract<55:48>(v3105)
  t187 = extract<47:40>(v3105)
  t188 = extract<39:32>(v3105)
  t189 = extract<31:24>(v3105)
  t190 = extract<23:16>(v3105)
  t191 = extract<15:8>(v3105)
  t192 = extract<63:56>(v3118)
  t193 = extract<55:48>(v3118)
  t194 = extract<47:40>(v3118)
  t195 = extract<39:32>(v3118)
  t196 = extract<31:24>(v3118)
  t197 = extract<23:16>(v3118)
  t198 = extract<15:8>(v3118)
  t199 = extract<63:56>(v3133)
  t200 = extract<55:48>(v3133)
  t201 = extract<47:40>(v3133)
  t202 = extract<39:32>(v3133)
  t203 = extract<31:24>(v3133)
  t204 = extract<23:16>(v3133)
  t205 = extract<15:8>(v3133)
  t206 = extract<63:56>(v3161)
  t207 = extract<55:48>(v3161)
  t208 = extract<47:40>(v3161)
  t209 = extract<39:32>(v3161)
  t210 = extract<31:24>(v3161)
  t211 = extract<23:16>(v3161)
  t212 = extract<15:8>(v3161)
  t213 = extract<63:56>(v3174)
  t214 = extract<55:48>(v3174)
  t215 = extract<47:40>(v3174)
  t216 = extract<39:32>(v3174)
  t217 = extract<31:24>(v3174)
  t218 = extract<23:16>(v3174)
  t219 = extract<15:8>(v3174)
  t220 = extract<63:56>(v3187)
  t221 = extract<55:48>(v3187)
  t222 = extract<47:40>(v3187)
  t223 = extract<39:32>(v3187)
  t224 = extract<31:24>(v3187)
  t225 = extract<23:16>(v3187)
  t226 = extract<15:8>(v3187)
  t227 = extract<63:56>(v3159)
  t228 = extract<55:48>(v3159)
  t229 = extract<47:40>(v3159)
  t230 = extract<39:32>(v3159)
  t231 = extract<31:24>(v3159)
  t232 = extract<23:16>(v3159)
  t233 = extract<15:8>(v3159)
  t234 = (extract<31:0>(v4065) - 0x83b37ff8)
  t235 = (v4067 + 0x83ac2cf8)
  t236 = extract<31:0>(v6480)
  t237 = (v6482 & 0x7fffffff)
  t238 = (v6495 & 0x12412ffe)
  t239 = (v6498 + v6498)
  t240 = (0x12412ffe + extract<31:0>(v6480))
  t241 = (v6515 & 0x7fffffff)
  t242 = -(v6506)
  t243 = (v6532 + extract<31:0>(v6480))
  t244 = (v6541 + 0x12412ffe)
  t245 = (v6550 & 0x7fffffff)
  t246 = extract<31:0>(v6569)
  t247 = (v6576 & 0x7fffffff)
  t248 = (extract<31:0>(v6589) & 0x6ed993c8)
  t249 = (v6559 - v6524)
  t250 = (v6524 - v6485)
  t251 = ((extract<31:0>(v6569) + 0x776cc9e4) + zext<?>(v6623))
  t252 = (v6629 - v6596)
  t253 = (v6640 - extract<31:0>(v6619))
  t254 = (v6649 & 0x7fffffff)
  t255 = (v6629 & 0x7fffffff)
  t256 = (v6674 - v6682)
  t257 = (v6596 | extract<31:0>(v6619))
  t258 = -(v6718)
  t259 = (v6726 & 0x7fffffff)
  t260 = (v6682 - v6579)
  t261 = (((extract<7:0>(v6694) + zext<?>(v6768)) - ((((((~(v6613) & ~(v6617)) == 1) ? 0x1 : 0x0) & ((v6740 == 1) ? 0x1 : 0x0)) | (((~(v6710) & ~(v6714)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6701))) + 0x1)
  t262 = zext<?>(v6806)
  t263 = extract<63:56>(v6970)
  t264 = extract<55:48>(v6970)
  t265 = extract<47:40>(v6970)
  t266 = extract<39:32>(v6970)
  t267 = extract<31:24>(v6970)
  t268 = extract<23:16>(v6970)
  t269 = extract<15:8>(v6970)
  t270 = extract<63:56>(v7186)
  t271 = extract<55:48>(v7186)
  t272 = extract<47:40>(v7186)
  t273 = extract<39:32>(v7186)
  t274 = extract<31:24>(v7186)
  t275 = extract<23:16>(v7186)
  t276 = extract<15:8>(v7186)
  t277 = extract<63:56>(v7291)
  t278 = extract<55:48>(v7291)
  t279 = extract<47:40>(v7291)
  t280 = extract<39:32>(v7291)
  t281 = extract<31:24>(v7291)
  t282 = extract<23:16>(v7291)
  t283 = extract<15:8>(v7291)
  t284 = extract<63:56>(v7351)
  t285 = extract<55:48>(v7351)
  t286 = extract<47:40>(v7351)
  t287 = extract<39:32>(v7351)
  t288 = extract<31:24>(v7351)
  t289 = extract<23:16>(v7351)
  t290 = extract<15:8>(v7351)
  t291 = extract<63:56>(v7375)
  t292 = extract<55:48>(v7375)
  t293 = extract<47:40>(v7375)
  t294 = extract<39:32>(v7375)
  t295 = extract<31:24>(v7375)
  t296 = extract<23:16>(v7375)
  t297 = extract<15:8>(v7375)
  t298 = extract<63:56>(v7748)
  t299 = extract<55:48>(v7748)
  t300 = extract<47:40>(v7748)
  t301 = extract<39:32>(v7748)
  t302 = extract<31:24>(v7748)
  t303 = extract<23:16>(v7748)
  t304 = extract<15:8>(v7748)
  t305 = extract<63:56>(v7849)
  t306 = extract<55:48>(v7849)
  t307 = extract<47:40>(v7849)
  t308 = extract<39:32>(v7849)
  t309 = extract<31:24>(v7849)
  t310 = extract<23:16>(v7849)
  t311 = extract<15:8>(v7849)
  t312 = extract<63:56>(v8129)
  t313 = extract<55:48>(v8129)
  t314 = extract<47:40>(v8129)
  t315 = extract<39:32>(v8129)
  t316 = extract<31:24>(v8129)
  t317 = extract<23:16>(v8129)
  t318 = extract<15:8>(v8129)
  t319 = extract<63:56>(v8105)
  t320 = extract<55:48>(v8105)
  t321 = extract<47:40>(v8105)
  t322 = extract<39:32>(v8105)
  t323 = extract<31:24>(v8105)
  t324 = extract<23:16>(v8105)
  t325 = extract<15:8>(v8105)
  t326 = extract<63:56>(v8127)
  t327 = extract<55:48>(v8127)
  t328 = extract<47:40>(v8127)
  t329 = extract<39:32>(v8127)
  t330 = extract<31:24>(v8127)
  t331 = extract<23:16>(v8127)
  t332 = extract<15:8>(v8127)
  t333 = extract<63:56>(v8113)
  t334 = extract<55:48>(v8113)
  t335 = extract<47:40>(v8113)
  t336 = extract<39:32>(v8113)
  t337 = extract<31:24>(v8113)
  t338 = extract<23:16>(v8113)
  t339 = extract<15:8>(v8113)
  t340 = extract<63:56>(v8145)
  t341 = extract<55:48>(v8145)
  t342 = extract<47:40>(v8145)
  t343 = extract<39:32>(v8145)
  t344 = extract<31:24>(v8145)
  t345 = extract<23:16>(v8145)
  t346 = extract<15:8>(v8145)
  t347 = extract<63:56>(v8135)
  t348 = extract<55:48>(v8135)
  t349 = extract<47:40>(v8135)
  t350 = extract<39:32>(v8135)
  t351 = extract<31:24>(v8135)
  t352 = extract<23:16>(v8135)
  t353 = extract<15:8>(v8135)
  t354 = extract<63:56>(v8143)
  t355 = extract<55:48>(v8143)
  t356 = extract<47:40>(v8143)
  t357 = extract<39:32>(v8143)
  t358 = extract<31:24>(v8143)
  t359 = extract<23:16>(v8143)
  t360 = extract<15:8>(v8143)
  t361 = extract<63:56>(v8149)
  t362 = extract<55:48>(v8149)
  t363 = extract<47:40>(v8149)
  t364 = extract<39:32>(v8149)
  t365 = extract<31:24>(v8149)
  t366 = extract<23:16>(v8149)
  t367 = extract<15:8>(v8149)
  t368 = extract<7:0>(v8450)
  t369 = (0x2 * extract<7:0>(v8450))
  t370 = (0x3 * extract<7:0>(v8450))
  t371 = (0x4 * extract<7:0>(v8450))
  t372 = (0x5 * extract<7:0>(v8450))
  t373 = (0x6 * extract<7:0>(v8450))
  t374 = (0x7 * extract<7:0>(v8450))
  t375 = (0x8 * extract<7:0>(v8450))
  t376 = (0x9 * extract<7:0>(v8450))
  t377 = (0xa * extract<7:0>(v8450))
  t378 = (0xb * extract<7:0>(v8450))
  t379 = (0xc * extract<7:0>(v8450))
  t380 = (0xd * extract<7:0>(v8450))
  t381 = (0xe * extract<7:0>(v8450))
  t382 = (0xf * extract<7:0>(v8450))
  t383 = (0x10 * extract<7:0>(v8450))
  t384 = (0x11 * extract<7:0>(v8450))
  t385 = (0x12 * extract<7:0>(v8450))
  t386 = (0x13 * extract<7:0>(v8450))
  t387 = (0x14 * extract<7:0>(v8450))
  t388 = (0x15 * extract<7:0>(v8450))
  t389 = (0x16 * extract<7:0>(v8450))
  t390 = (0x17 * extract<7:0>(v8450))
  t391 = (0x18 * extract<7:0>(v8450))
  t392 = (0x19 * extract<7:0>(v8450))
  t393 = (0x1a * extract<7:0>(v8450))
  t394 = (0x1b * extract<7:0>(v8450))
  t395 = (0x1c * extract<7:0>(v8450))
  t396 = (0x1d * extract<7:0>(v8450))
  t397 = (0x1e * extract<7:0>(v8450))
  t398 = (0x1f * extract<7:0>(v8450))
  t399 = (0x20 * extract<7:0>(v8450))
  t400 = (0x21 * extract<7:0>(v8450))
  t401 = (0x22 * extract<7:0>(v8450))
  t402 = (0x23 * extract<7:0>(v8450))
  t403 = (0x24 * extract<7:0>(v8450))
  t404 = (0x25 * extract<7:0>(v8450))
  t405 = (0x26 * extract<7:0>(v8450))
  t406 = (0x27 * extract<7:0>(v8450))
  t407 = (0x28 * extract<7:0>(v8450))
  t408 = (0x29 * extract<7:0>(v8450))
  t409 = (0x2a * extract<7:0>(v8450))
  t410 = (0x2b * extract<7:0>(v8450))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140198f0e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140bc1958: mov rbp, rsp
    rbp = v2770;

    // 0x140bc1962: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x140bc196a: mov r10, r12
    r10 = v2673;

    // 0x140bc196d: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x140bc1989: mov rax, rcx
    rax = v2807;

    // 0x140bc19ca: mov r8, rdx
    r8 = v2884;

    // 0x140bc1a29: sub r8, rdi
    r8 = v2988;

    // 0x140bc1a3c: mov r13, r11
    r13 = v2792;

    // 0x140bc1a43: add rsi, rdi
    rsi = v3014;

    // 0x140bc1a4d: mov rax, qword ptr [r10]
    rax = v2710;

    // 0x140bc1a5b: add rsi, r9
    rsi = v3035;

    // 0x140bc1a5e: mov rax, qword ptr [r10 + 8]
    rax = v2048;

    // 0x140bc1a69: mov rax, qword ptr [r10 + 0x30]
    rax = v2050;

    // 0x140bc1a74: mov rax, qword ptr [r10 + 0x50]
    rax = v2054;

    // 0x140bc1a7f: mov rax, qword ptr [r10 + 0x88]
    rax = v2058;

    // 0x140bc1a8a: mov r9, qword ptr [r10 + 0xa8]
    r9 = v2315;

    // 0x140bc1a91: mov rax, qword ptr [r10 + 0xe8]
    rax = v2051;

    // 0x140bc1a9f: mov rax, qword ptr [r10 + 0xf0]
    rax = v2406;

    // 0x140bc1aaa: mov r8, qword ptr [r10 + 0x100]
    r8 = v2055;

    // 0x140bc1ab1: mov rax, qword ptr [r10 + 0x150]
    rax = v2403;

    // 0x140bc1abf: mov rax, qword ptr [r10 + 0x158]
    rax = v2059;

    // 0x140bc1acd: mov rax, qword ptr [r10 + 0x170]
    rax = v2049;

    // 0x140bc1af7: mov rdi, rcx
    rdi = v2807;

    // 0x140bc1afd: mov r11, rdi
    r11 = v3226;

    // 0x140bc1b24: sub r11, rbx
    r11 = v3267;

    // 0x140bc1b37: add rsi, rbx
    rsi = v3293;

    // 0x140bc1b3e: add rsi, r14
    rsi = v3301;

    // 0x140bc1b5c: mov rsi, rdi
    rsi = v3226;

    // 0x140bc1b83: sub rsi, r11
    rsi = v3376;

    // 0x140bc1b9a: add r8, r11
    r8 = v3413;

    // 0x140bc1ba1: add r8, rbx
    r8 = v3421;

    // 0x140bc1bd5: mov r11, rsi
    r11 = v3480;

    // 0x140bc1bf0: add r11, rax
    r11 = v3496;

    // 0x140bc1c12: mov r8, r9
    r8 = v3131;

    // 0x140bc1c42: imul r11, qword ptr [rbp - 0x10]
    r11 = v3576;

    // 0x140bc1c4a: mov rbx, r13
    rbx = v3022;

    // 0x140bc1c66: mov r9, qword ptr [rbp - 0x28]
    r9 = v2884;

    // 0x140bc1c6e: add rcx, r14
    rcx = v3607;

    // 0x140bc1c71: sub rbx, r14
    rbx = v3650;

    // 0x140bc1c81: mov r13, qword ptr [rbp - 0x78]
    r13 = v3146;

    // 0x140bc1c85: mov r11, r13
    r11 = v3690;

    // 0x140bc1c9c: sub rsi, rbx
    rsi = v3480;

    // 0x140bc1c9f: mov r9, rdx
    r9 = v2977;

    // 0x140bc1ca6: add rbx, rax
    rbx = v3496;

    // 0x140bc1ca9: add rbx, rsi
    rbx = v3726;

    // 0x140bc1ce5: sub rdx, rcx
    rdx = v3801;

    // 0x140bc1cf5: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3131;

    // 0x140bc1cfc: add r11, rcx
    r11 = v3829;

    // 0x140bc1d03: add r11, rsi
    r11 = v3837;

    // 0x140bc1d69: mov r10, r13
    r10 = v3690;

    // 0x140bc1d6c: mov rdi, r13
    rdi = v3690;

    // 0x140bc1d6f: xor rdi, rsi
    rdi = v3952;

    // 0x140bc1d76: mov rcx, rdi
    rcx = v3965;

    // 0x140bc1d7d: mov rdx, rdi
    rdx = v3965;

    // 0x140bc1d91: mov rax, r13
    rax = v3690;

    // 0x140bc1d94: xor rax, r8
    rax = v3994;

    // 0x140bc1d9b: mov rcx, rax
    rcx = v4005;

    // 0x140bc1da2: mov r13, rax
    r13 = v4005;

    // 0x140bc1dc3: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3174;

    // 0x140bc1dca: sub edi, esi
    rdi = t1;

    // 0x140bc1dcc: add edi, 0x83ac2cf8
    rdi = t2;

    // 0x140bc1dd6: mov r15, r9
    r15 = v3724;

    // 0x140bc1dd9: imul r12, qword ptr [rbp - 0x10]
    r12 = v3896;

    // 0x140bc1de1: mov r9, rdx
    r9 = v4041;

    // 0x140bc1e07: mov rax, r10
    rax = v3954;

    // 0x140bc1e0a: xor rax, r8
    rax = v4133;

    // 0x140bc1e11: mov rcx, rax
    rcx = v4144;

    // 0x140bc1e18: mov r13, rax
    r13 = v4144;

    // 0x140bc1e4c: or rax, rdx
    rax = v4113;

    // 0x140bc1e64: mov rsi, r10
    rsi = v3954;

    // 0x140bc1e67: xor rsi, rdx
    rsi = v4249;

    // 0x140bc1e6e: mov rcx, rsi
    rcx = v4260;

    // 0x140bc1e75: mov rdi, rsi
    rdi = v4260;

    // 0x140bc1ebb: mov rcx, rax
    rcx = v4350;

    // 0x140bc1ed6: imul rbx, rcx
    rbx = v3944;

    // 0x140bc1edd: mov r13, qword ptr [rbp - 0x28]
    r13 = v2884;

    // 0x140bc1eef: mov rbx, qword ptr [rbp - 0x60]
    rbx = v2796;

    // 0x140bc1ef9: sub rcx, rax
    rcx = v4425;

    // 0x140bc1f0d: add r12, rax
    r12 = v4451;

    // 0x140bc1f10: mov rdi, r15
    rdi = v4089;

    // 0x140bc1f1b: add r12, rdx
    r12 = v4459;

    // 0x140bc1f4c: mov r15, qword ptr [rbp - 0x10]
    r15 = v2916;

    // 0x140bc1f50: imul rcx, r15
    rcx = v4531;

    // 0x140bc1f88: sub rax, rdx
    rax = v4593;

    // 0x140bc1f9c: add rcx, rdx
    rcx = v4619;

    // 0x140bc1fb0: add rax, rsi
    rax = v4637;

    // 0x140bc1fc1: mov rax, r10
    rax = v3954;

    // 0x140bc1fc4: xor rax, rdi
    rax = v4668;

    // 0x140bc1fcb: mov rcx, rax
    rcx = v4679;

    // 0x140bc1fd2: mov rdx, rax
    rdx = v4679;

    // 0x140bc1fd9: shr rdx, cl
    rdx = v4694;

    // 0x140bc1fdf: mov r9, rdx
    r9 = v4708;

    // 0x140bc1fec: mov rdx, r10
    rdx = v3954;

    // 0x140bc1fef: xor rdx, rax
    rdx = v4717;

    // 0x140bc1ff6: mov rcx, rdx
    rcx = v4728;

    // 0x140bc1ffd: mov rsi, rdx
    rsi = v4728;

    // 0x140bc201c: mov rdx, r10
    rdx = v3954;

    // 0x140bc201f: xor rdx, rax
    rdx = v4772;

    // 0x140bc2026: mov rcx, rdx
    rcx = v4783;

    // 0x140bc202d: mov rdi, rdx
    rdi = v4783;

    // 0x140bc2058: mov rdx, r10
    rdx = v3954;

    // 0x140bc205b: xor rdx, rax
    rdx = v4839;

    // 0x140bc2062: mov rcx, rdx
    rcx = v4850;

    // 0x140bc2069: mov rdi, rdx
    rdi = v4850;

    // 0x140bc208a: mov rcx, r9
    rcx = v4757;

    // 0x140bc20b7: mov rdx, r10
    rdx = v3954;

    // 0x140bc20ba: xor rdx, rax
    rdx = v4952;

    // 0x140bc20c1: mov rcx, rdx
    rcx = v4963;

    // 0x140bc20c8: mov r8, rdx
    r8 = v4963;

    // 0x140bc20f3: mov r8, rax
    r8 = v5024;

    // 0x140bc2107: mov r12, qword ptr [rbp - 0x18]
    r12 = v3202;

    // 0x140bc210b: mov rax, r12
    rax = v5046;

    // 0x140bc210e: xor rax, rsi
    rax = v5044;

    // 0x140bc2115: mov rcx, rax
    rcx = v5057;

    // 0x140bc211c: mov r11, rax
    r11 = v5057;

    // 0x140bc2133: mov rdx, r12
    rdx = v5046;

    // 0x140bc2136: xor rdx, rax
    rdx = v5093;

    // 0x140bc213d: mov rcx, rdx
    rcx = v5104;

    // 0x140bc2144: mov rdi, rdx
    rdi = v5104;

    // 0x140bc2166: mov rdx, r12
    rdx = v5046;

    // 0x140bc2169: xor rdx, rax
    rdx = v5155;

    // 0x140bc2170: mov rcx, rdx
    rcx = v5166;

    // 0x140bc2177: mov rsi, rdx
    rsi = v5166;

    // 0x140bc21b9: mov r8, r15
    r8 = v4539;

    // 0x140bc21cd: sub rbx, r9
    rbx = v5279;

    // 0x140bc21d0: imul rbx, rax
    rbx = v5281;

    // 0x140bc21d4: mov rax, rcx
    rax = v5197;

    // 0x140bc21e7: mov rsi, r12
    rsi = v5046;

    // 0x140bc21ea: xor rsi, rdx
    rsi = v5304;

    // 0x140bc21f1: mov rcx, rsi
    rcx = v5315;

    // 0x140bc21f8: mov rdi, rsi
    rdi = v5315;

    // 0x140bc2228: mov rdi, rax
    rdi = v5396;

    // 0x140bc2235: mov rdx, r12
    rdx = v5046;

    // 0x140bc2238: xor rdx, rax
    rdx = v5400;

    // 0x140bc223f: mov rcx, rdx
    rcx = v5411;

    // 0x140bc2246: mov rsi, rdx
    rsi = v5411;

    // 0x140bc2256: mov r15, rdi
    r15 = v5442;

    // 0x140bc2267: add rbx, r9
    rbx = v5289;

    // 0x140bc2277: mov rdx, r10
    rdx = v3954;

    // 0x140bc227a: xor rdx, rax
    rdx = v5496;

    // 0x140bc2281: mov rcx, rdx
    rcx = v5507;

    // 0x140bc2288: mov rdi, rdx
    rdi = v5507;

    // 0x140bc22b0: mov rsi, r10
    rsi = v3954;

    // 0x140bc22b3: xor rsi, rdx
    rsi = v5557;

    // 0x140bc22ba: mov rcx, rsi
    rcx = v5568;

    // 0x140bc22c1: mov rax, rsi
    rax = v5568;

    // 0x140bc22ec: mov r9, r10
    r9 = v3954;

    // 0x140bc22ef: xor r9, rdx
    r9 = v5624;

    // 0x140bc22f6: mov rcx, r9
    rcx = v5635;

    // 0x140bc22fd: mov rdi, r9
    rdi = v5635;

    // 0x140bc231b: mov r9, r10
    r9 = v3954;

    // 0x140bc231e: xor r9, rdx
    r9 = v5682;

    // 0x140bc2325: mov rcx, r9
    rcx = v5693;

    // 0x140bc232c: mov r11, r9
    r11 = v5693;

    // 0x140bc2369: mov rdi, rdx
    rdi = v5783;

    // 0x140bc236c: add r14, rbx
    r14 = v5480;

    // 0x140bc2379: xor r10, rax
    r10 = v5795;

    // 0x140bc2380: mov rcx, r10
    rcx = v5804;

    // 0x140bc2387: mov rsi, r10
    rsi = v5804;

    // 0x140bc239b: mov r8, qword ptr [rbp - 0x38]
    r8 = v4350;

    // 0x140bc23c6: mov rdx, rsi
    rdx = v5882;

    // 0x140bc23cc: sub rdx, r9
    rdx = v5916;

    // 0x140bc23d9: mov rdi, r12
    rdi = v5046;

    // 0x140bc23dc: xor rdi, rsi
    rdi = v5932;

    // 0x140bc23e3: mov rcx, rdi
    rcx = v5943;

    // 0x140bc23ea: mov rax, rdi
    rax = v5943;

    // 0x140bc2412: mov rdi, r12
    rdi = v5046;

    // 0x140bc2415: xor rdi, rsi
    rdi = v5993;

    // 0x140bc241c: mov rcx, rdi
    rcx = v6004;

    // 0x140bc2423: mov rdx, rdi
    rdx = v6004;

    // 0x140bc2438: mov r8, qword ptr [rbp - 0x40]
    r8 = v4089;

    // 0x140bc2446: add rsi, r14
    rsi = v5787;

    // 0x140bc2484: mov rax, r12
    rax = v5046;

    // 0x140bc2487: xor rax, r8
    rax = v6129;

    // 0x140bc248e: mov rcx, rax
    rcx = v6140;

    // 0x140bc2495: mov r10, rax
    r10 = v6140;

    // 0x140bc24c5: mov rax, r12
    rax = v5046;

    // 0x140bc24c8: xor rax, r8
    rax = v6206;

    // 0x140bc24cf: mov rcx, rax
    rcx = v6217;

    // 0x140bc24d6: mov r10, rax
    r10 = v6217;

    // 0x140bc24dd: shr r10, cl
    r10 = v6232;

    // 0x140bc24ea: mov r11, qword ptr [rbp - 8]
    r11 = v4484;

    // 0x140bc24ee: mov r12, qword ptr [rbp - 0x48]
    r12 = v4649;

    // 0x140bc251e: mov r12, qword ptr [rbp - 0x18]
    r12 = v3202;

    // 0x140bc2522: mov r8, r12
    r8 = v6302;

    // 0x140bc2525: xor r8, rax
    r8 = v6300;

    // 0x140bc252c: mov rcx, r8
    rcx = v6313;

    // 0x140bc2533: mov r10, r8
    r10 = v6313;

    // 0x140bc2550: sub r10, r9
    r10 = v6374;

    // 0x140bc2553: sub r10, r15
    r10 = v6382;

    // 0x140bc2556: sub r10, r13
    r10 = v6390;

    // 0x140bc256d: add rsi, r13
    rsi = v6416;

    // 0x140bc2581: mov r15, r11
    r15 = v6349;

    // 0x140bc2588: add r13, rax
    r13 = v6434;

    // 0x140bc2594: mov r11, qword ptr [rbp - 0x80]
    r11 = v3118;

    // 0x140bc2598: mov ebx, r11d
    rbx = t3;

    // 0x140bc259b: and ebx, edx
    rbx = t4;

    // 0x140bc25a3: mov eax, r11d
    rax = t5;

    // 0x140bc25a6: and eax, r10d
    rax = t6;

    // 0x140bc25a9: add eax, eax
    rax = t7;

    // 0x140bc25ab: add r10d, r11d
    r10 = t8;

    // 0x140bc25ae: and r10d, edx
    r10 = t9;

    // 0x140bc25b1: neg eax
    rax = t10;

    // 0x140bc25b3: add eax, r11d
    rax = t11;

    // 0x140bc25b6: add eax, 0x12412ffe
    rax = t12;

    // 0x140bc25bb: and eax, edx
    rax = t13;

    // 0x140bc25bd: mov rcx, r11
    rcx = v6480;

    // 0x140bc25c0: shr rcx, 0x1f
    rcx = t14;

    // 0x140bc25c4: mov esi, ecx
    rsi = t15;

    // 0x140bc25c6: and esi, edx
    rsi = t16;

    // 0x140bc25c8: mov r8, r11
    r8 = v6480;

    // 0x140bc25cb: shr r8, 0x1e
    r8 = t17;

    // 0x140bc25cf: and r8d, 0x6ed993c8
    r8 = t18;

    // 0x140bc25db: seta dil
    rdi = t19;

    // 0x140bc25e2: adc ecx, 0x776cc9e4
    rcx = t20;

    // 0x140bc25e8: mov r9d, ecx
    r9 = t20;

    // 0x140bc25eb: sub r9d, r8d
    r9 = t21;

    // 0x140bc25ee: sub r9d, edi
    r9 = t22;

    // 0x140bc25f1: mov ebx, r9d
    rbx = t22;

    // 0x140bc25f4: shl r9, 0x1f
    r9 = t23;

    // 0x140bc25f8: or rax, r9
    rax = t24;

    // 0x140bc25fb: and ebx, edx
    rbx = t25;

    // 0x140bc25fd: and ecx, edx
    rcx = t26;

    // 0x140bc25ff: mov r9, r11
    r9 = v6480;

    // 0x140bc2602: mov rdx, r11
    rdx = v6480;

    // 0x140bc2605: shr rdx, 0x3e
    rdx = t27;

    // 0x140bc2609: shr r9, 0x3d
    r9 = t28;

    // 0x140bc260f: seta bl
    rbx = t29;

    // 0x140bc2612: or r8d, edi
    r8 = t30;

    // 0x140bc2615: neg r8d
    r8 = t31;

    // 0x140bc261f: sete r8b
    r8 = t32;

    // 0x140bc2623: and dil, r8b
    rdi = t33;

    // 0x140bc2626: or dil, bl
    rdi = t34;

    // 0x140bc2629: add dil, r9b
    rdi = t35;

    // 0x140bc262e: adc dl, 0
    rdx = t36;

    // 0x140bc2631: sub dl, dil
    rdx = t37;

    // 0x140bc263e: and rcx, rax
    rcx = t38;

    // 0x140bc2641: inc dl
    rdx = t39;

    // 0x140bc2643: movzx eax, dl
    rax = t40;

    // 0x140bc2646: shl rax, 0x3e
    rax = t41;

    // 0x140bc264a: or rcx, rax
    rcx = t42;

    // 0x140bc264d: mov rax, qword ptr [rbp - 0x10]
    rax = v5442;

    // 0x140bc2651: or rax, qword ptr [rbp - 0x20]
    rax = v5261;

    // 0x140bc2659: mov rdi, r12
    rdi = v6302;

    // 0x140bc265c: sub rdi, rcx
    rdi = t43;

    // 0x140bc265f: imul rax, rdi
    rax = v6846;

    // 0x140bc2663: lea rdx, [rcx + rax]
    rdx = t44;

    // 0x140bc2667: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3161;

    // 0x140bc266e: sub rsi, rdx
    rsi = t45;

    // 0x140bc2671: mov r14, qword ptr [rbp - 0x98]
    r14 = v5833;

    // 0x140bc267c: add rax, rsi
    rax = v6854;

    // 0x140bc267f: sub rdi, rax
    rdi = t46;

    // 0x140bc2682: mov rax, qword ptr [rbp - 0xd0]
    rax = v3079;

    // 0x140bc2689: sub rax, rdx
    rax = t47;

    // 0x140bc268c: sub rax, rsi
    rax = v6894;

    // 0x140bc268f: add rsi, rdx
    rsi = v6858;

    // 0x140bc2692: mov r11, qword ptr [rbp - 0x38]
    r11 = v5853;

    // 0x140bc269a: sub rdi, rax
    rdi = v6884;

    // 0x140bc269d: add rsi, rax
    rsi = v6910;

    // 0x140bc26a0: or r15, qword ptr [rbp - 0x28]
    r15 = v6079;

    // 0x140bc26ac: add rsi, rdi
    rsi = v6932;

    // 0x140bc26af: mov r9, rsi
    r9 = v6962;

    // 0x140bc26b2: mov r10, qword ptr [rbp - 0xa0]
    r10 = v5378;

    // 0x140bc26c0: mov r12, qword ptr [rbp - 0x60]
    r12 = v2796;

    // 0x140bc26c9: mov r8, qword ptr [rbp - 0xe0]
    r8 = v3092;

    // 0x140bc26d0: mov rdx, r8
    rdx = v6987;

    // 0x140bc26d3: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v3105;

    // 0x140bc26da: sub rdx, rdi
    rdx = t48;

    // 0x140bc26dd: mov sil, byte ptr [rbp - 0x58]
    rsi = t49;

    // 0x140bc26eb: mov r15, qword ptr [rbp - 0xd8]
    r15 = v2794;

    // 0x140bc26f9: setne bl
    rbx = t50;

    // 0x140bc26fc: or bl, sil
    rbx = t50;

    // 0x140bc26ff: and bl, al
    rbx = t51;

    // 0x140bc2708: or rax, r14
    rax = v6870;

    // 0x140bc270b: mov r13, r14
    r13 = v6870;

    // 0x140bc271c: imul r14, r8
    r14 = t52;

    // 0x140bc2720: add rax, rdi
    rax = v6991;

    // 0x140bc273a: mov r9, qword ptr [rbp - 0xb8]
    r9 = v5024;

    // 0x140bc2745: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2792;

    // 0x140bc2749: add rdi, rdx
    rdi = v7114;

    // 0x140bc274c: sub rdx, rax
    rdx = t53;

    // 0x140bc274f: add rdx, rbx
    rdx = t54;

    // 0x140bc2752: sub r14, rax
    r14 = t55;

    // 0x140bc2755: mov r10, r11
    r10 = v6918;

    // 0x140bc275c: sub rdx, r14
    rdx = v7132;

    // 0x140bc2769: add rsi, rdx
    rsi = t56;

    // 0x140bc276c: add r14, rax
    r14 = v7089;

    // 0x140bc276f: mov r11, qword ptr [rbp - 0x18]
    r11 = v6940;

    // 0x140bc2777: add r14, rsi
    r14 = v7172;

    // 0x140bc2796: add rsi, rbx
    rsi = v7211;

    // 0x140bc2799: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5261;

    // 0x140bc279d: imul rsi, rdx
    rsi = v7213;

    // 0x140bc27a5: or rdx, r9
    rdx = v7221;

    // 0x140bc27a8: or rdx, r10
    rdx = v7238;

    // 0x140bc27ab: mov r10, r13
    r10 = v7077;

    // 0x140bc27ae: or rdx, r13
    rdx = v7245;

    // 0x140bc27b1: or rdx, r11
    rdx = v7254;

    // 0x140bc27b4: mov r13, qword ptr [rbp - 0x10]
    r13 = v5442;

    // 0x140bc27b8: or rdx, r13
    rdx = v7261;

    // 0x140bc27bb: mov rax, qword ptr [rbp - 0x80]
    rax = v3118;

    // 0x140bc27bf: sub rax, rcx
    rax = t57;

    // 0x140bc27c2: imul rax, rdx
    rax = v7279;

    // 0x140bc27c6: add rax, rcx
    rax = t58;

    // 0x140bc27dd: mov rax, qword ptr [rbp - 0x118]
    rax = v3133;

    // 0x140bc27e4: sub rax, r14
    rax = t59;

    // 0x140bc27f1: add r9, rax
    r9 = t60;

    // 0x140bc27f4: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3187;

    // 0x140bc27f8: mov rax, qword ptr [rbp - 0x68]
    rax = v3496;

    // 0x140bc27fc: sub rax, rdx
    rax = t61;

    // 0x140bc27ff: imul rax, qword ptr [rbp - 8]
    rax = v7343;

    // 0x140bc2815: add rdx, rax
    rdx = t62;

    // 0x140bc281c: sub rcx, rdx
    rcx = t63;

    // 0x140bc2829: add rsi, rcx
    rsi = t64;

    // 0x140bc2845: sub rbx, rcx
    rbx = v7412;

    // 0x140bc2859: mov r13, r10
    r13 = v7252;

    // 0x140bc285c: mov r11, qword ptr [rbp - 0x38]
    r11 = v5853;

    // 0x140bc2860: or r13, r11
    r13 = v7462;

    // 0x140bc2863: mov r10, qword ptr [rbp - 0x58]
    r10 = v7057;

    // 0x140bc2867: or r10, r13
    r10 = v7464;

    // 0x140bc287e: sub r9, r10
    r9 = v7493;

    // 0x140bc288e: add r10, r14
    r10 = v7312;

    // 0x140bc289e: mov r8, qword ptr [rbp - 0x18]
    r8 = v6940;

    // 0x140bc28a6: add r9, rax
    r9 = v7529;

    // 0x140bc28bd: mov r10, qword ptr [rbp - 0x108]
    r10 = v3443;

    // 0x140bc28d4: imul r9, qword ptr [rbp - 8]
    r9 = v7583;

    // 0x140bc28dc: mov r10, qword ptr [rbp - 0x78]
    r10 = v3146;

    // 0x140bc28f4: mov r13, qword ptr [rbp - 0x110]
    r13 = v3452;

    // 0x140bc28fb: mov r10, r13
    r10 = v7627;

    // 0x140bc2901: sub r10, rax
    r10 = v7631;

    // 0x140bc2911: add rax, r9
    rax = v7595;

    // 0x140bc2925: add r9, r14
    r9 = v7675;

    // 0x140bc292f: mov r9, qword ptr [rbp - 0xf8]
    r9 = v4218;

    // 0x140bc2936: or r9, qword ptr [rbp - 0x120]
    r9 = v2854;

    // 0x140bc293d: mov rax, qword ptr [rbp - 0x100]
    rax = v4120;

    // 0x140bc2944: or rax, r9
    rax = v7700;

    // 0x140bc2947: mov r9, qword ptr [rbp - 0xf0]
    r9 = v4333;

    // 0x140bc294e: or r9, rax
    r9 = v7709;

    // 0x140bc2951: or r9, r8
    r9 = v7718;

    // 0x140bc295e: imul rax, r9
    rax = v7732;

    // 0x140bc296f: imul r9, qword ptr [rbp - 0x88]
    r9 = v3174;

    // 0x140bc297e: mov r9, qword ptr [rbp - 0x68]
    r9 = v7351;

    // 0x140bc2982: add r9, rsi
    r9 = v7763;

    // 0x140bc2985: neg r9
    r9 = t65;

    // 0x140bc2988: mov r12, r11
    r12 = v7462;

    // 0x140bc298f: mov rax, r13
    rax = v7627;

    // 0x140bc2992: mov r11, qword ptr [rbp - 0x70]
    r11 = v7375;

    // 0x140bc2996: sub rax, r11
    rax = t66;

    // 0x140bc2999: sub rax, rsi
    rax = v7791;

    // 0x140bc299c: sub rax, r9
    rax = v7799;

    // 0x140bc299f: mov r10, r9
    r10 = v7783;

    // 0x140bc29a2: mov r9, rax
    r9 = v7807;

    // 0x140bc29af: add rax, r9
    rax = t67;

    // 0x140bc29b6: add rsi, r11
    rsi = v7789;

    // 0x140bc29b9: add rsi, r10
    rsi = v7833;

    // 0x140bc29bc: add rsi, rax
    rsi = v7841;

    // 0x140bc29c6: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v4908;

    // 0x140bc29cd: mov r8, qword ptr [rbp - 0x50]
    r8 = v5882;

    // 0x140bc29e8: mov r8, rsi
    r8 = v7890;

    // 0x140bc29fc: add rsi, rax
    rsi = v7902;

    // 0x140bc2a06: sub rbx, rdx
    rbx = v7438;

    // 0x140bc2a1a: sub rbx, rax
    rbx = v7933;

    // 0x140bc2a2f: sub rbx, rsi
    rbx = v7955;

    // 0x140bc2a48: add rdi, rcx
    rdi = v7999;

    // 0x140bc2a4b: add rdi, rdx
    rdi = v8007;

    // 0x140bc2a4e: add rdi, rax
    rdi = v8015;

    // 0x140bc2a51: add rdi, rsi
    rdi = v8023;

    // 0x140bc2a54: add rdi, r9
    rdi = v8031;

    // 0x140bc2a68: mov r12, r15
    r12 = v7017;

    // 0x140bc2a72: pop rbp
    rbp = v2057;

    // 0x1403ea276: mov rsp, r12
    rsp = v8065;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6970;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7186;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7291;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7543;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7679;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7748;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7849;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401c07e9: mov rdi, r9
    rdi = v8123;

    // 0x1401c07ec: mov rsi, r8
    rsi = v8099;

    // 0x1401c07f4: mov r15, rcx
    r15 = v8093;

    // 0x1401c07fe: mov rbx, qword ptr [rsp + 0x158]
    rbx = v3159;

    // 0x1401c0810: movabs r10, 0xffffffffffff
    r10 = 0xffffffffffff;

    // 0x1401c0824: mov r8, rbx
    r8 = v8294;

    // 0x1401c0827: imul r8, rdx
    r8 = t68;

    // 0x1401c082b: mov r13, r8
    r13 = v8304;

    // 0x1401c082e: shr r13, 0x20
    r13 = t69;

    // 0x1401c0832: mov rcx, r8
    rcx = v8304;

    // 0x1401c0835: shr rcx, 0x3c
    rcx = t70;

    // 0x1401c0839: shr r13, cl
    r13 = t71;

    // 0x1401c083c: xor r13, r8
    r13 = t72;

    // 0x1401c083f: imul r13, rdx
    r13 = t73;

    // 0x1401c0843: xor r13, rbx
    r13 = t74;

    // 0x1401c0850: imul rcx, r13
    rcx = t75;

    // 0x1401c085e: xor r14, rcx
    r14 = t76;

    // 0x1401c0861: imul r14, rax
    r14 = t77;

    // 0x1401c086f: imul rax, r13
    rax = t78;

    // 0x1401c087a: neg rax
    rax = t79;

    // 0x1401c088b: imul rax, r13
    rax = t80;

    // 0x1401c0896: neg rax
    rax = t81;

    // 0x1401c0899: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1401c08a7: imul rax, r13
    rax = t82;

    // 0x1401c08b5: xor rbp, rbx
    rbp = t83;

    // 0x1401c08b8: xor rbp, rax
    rbp = t84;

    // 0x1401c08bb: mov r9, rcx
    r9 = v8386;

    // 0x1401c08be: and r9, r10
    r9 = 0x0;

    // 0x1401c08c1: shr rcx, 0x30
    rcx = 0x0;

    // 0x1401c08c5: imul r12, r13
    r12 = t85;

    // 0x1401c08d0: sub rax, r12
    rax = t86;

    // 0x1401c08d3: mov r8, rbp
    r8 = v8421;

    // 0x1401c08d6: call rax
    rsp = 0x7fff001feed8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t87;
    *(uint8_t*)0x7fff001fee4e = t88;
    *(uint8_t*)0x7fff001fee4d = t89;
    *(uint8_t*)0x7fff001fee4c = t90;
    *(uint8_t*)0x7fff001fee4b = t91;
    *(uint8_t*)0x7fff001fee4a = t92;
    *(uint8_t*)0x7fff001fee49 = t93;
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
    *(uint8_t*)0x7fff001fee77 = t94;
    *(uint8_t*)0x7fff001fee76 = t95;
    *(uint8_t*)0x7fff001fee75 = t96;
    *(uint8_t*)0x7fff001fee74 = t97;
    *(uint8_t*)0x7fff001fee73 = t98;
    *(uint8_t*)0x7fff001fee72 = t99;
    *(uint8_t*)0x7fff001fee71 = t100;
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
    *(uint8_t*)0x7fff001fee97 = t101;
    *(uint8_t*)0x7fff001fee96 = t102;
    *(uint8_t*)0x7fff001fee95 = t103;
    *(uint8_t*)0x7fff001fee94 = t104;
    *(uint8_t*)0x7fff001fee93 = t105;
    *(uint8_t*)0x7fff001fee92 = t106;
    *(uint8_t*)0x7fff001fee91 = t107;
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
    *(uint8_t*)0x7fff001feecf = t108;
    *(uint8_t*)0x7fff001feece = t109;
    *(uint8_t*)0x7fff001feecd = t110;
    *(uint8_t*)0x7fff001feecc = t111;
    *(uint8_t*)0x7fff001feecb = t112;
    *(uint8_t*)0x7fff001feeca = t113;
    *(uint8_t*)0x7fff001feec9 = t114;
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
    *(uint8_t*)0x7fff001fee27 = t115;
    *(uint8_t*)0x7fff001fee26 = t116;
    *(uint8_t*)0x7fff001fee25 = t117;
    *(uint8_t*)0x7fff001fee24 = t118;
    *(uint8_t*)0x7fff001fee23 = t119;
    *(uint8_t*)0x7fff001fee22 = t120;
    *(uint8_t*)0x7fff001fee21 = t121;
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
    *(uint8_t*)0x7fff001fef2f = t122;
    *(uint8_t*)0x7fff001fef2e = t123;
    *(uint8_t*)0x7fff001fef2d = t124;
    *(uint8_t*)0x7fff001fef2c = t125;
    *(uint8_t*)0x7fff001fef2b = t126;
    *(uint8_t*)0x7fff001fef2a = t127;
    *(uint8_t*)0x7fff001fef29 = t128;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t129;
    *(uint8_t*)0x7fff001fef3e = t130;
    *(uint8_t*)0x7fff001fef3d = t131;
    *(uint8_t*)0x7fff001fef3c = t132;
    *(uint8_t*)0x7fff001fef3b = t133;
    *(uint8_t*)0x7fff001fef3a = t134;
    *(uint8_t*)0x7fff001fef39 = t135;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t136;
    *(uint8_t*)0x7fff001fef46 = t137;
    *(uint8_t*)0x7fff001fef45 = t138;
    *(uint8_t*)0x7fff001fef44 = t139;
    *(uint8_t*)0x7fff001fef43 = t140;
    *(uint8_t*)0x7fff001fef42 = t141;
    *(uint8_t*)0x7fff001fef41 = t142;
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
    *(uint8_t*)0x7fff001fef67 = t143;
    *(uint8_t*)0x7fff001fef66 = t144;
    *(uint8_t*)0x7fff001fef65 = t145;
    *(uint8_t*)0x7fff001fef64 = t146;
    *(uint8_t*)0x7fff001fef63 = t147;
    *(uint8_t*)0x7fff001fef62 = t148;
    *(uint8_t*)0x7fff001fef61 = t149;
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
    *(uint8_t*)0x7fff001fef97 = t150;
    *(uint8_t*)0x7fff001fef96 = t151;
    *(uint8_t*)0x7fff001fef95 = t152;
    *(uint8_t*)0x7fff001fef94 = t153;
    *(uint8_t*)0x7fff001fef93 = t154;
    *(uint8_t*)0x7fff001fef92 = t155;
    *(uint8_t*)0x7fff001fef91 = t156;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t157;
    *(uint8_t*)0x7fff001fef9e = t158;
    *(uint8_t*)0x7fff001fef9d = t159;
    *(uint8_t*)0x7fff001fef9c = t160;
    *(uint8_t*)0x7fff001fef9b = t161;
    *(uint8_t*)0x7fff001fef9a = t162;
    *(uint8_t*)0x7fff001fef99 = t163;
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
    *(uint8_t*)0x7fff001fefb7 = t164;
    *(uint8_t*)0x7fff001fefb6 = t165;
    *(uint8_t*)0x7fff001fefb5 = t166;
    *(uint8_t*)0x7fff001fefb4 = t167;
    *(uint8_t*)0x7fff001fefb3 = t168;
    *(uint8_t*)0x7fff001fefb2 = t169;
    *(uint8_t*)0x7fff001fefb1 = t170;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140467334: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140198f1f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140198f30: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140bc1957: push rbp
    *(uint8_t*)0x7fff001fee37 = t143;
    *(uint8_t*)0x7fff001fee36 = t144;
    *(uint8_t*)0x7fff001fee35 = t145;
    *(uint8_t*)0x7fff001fee34 = t146;
    *(uint8_t*)0x7fff001fee33 = t147;
    *(uint8_t*)0x7fff001fee32 = t148;
    *(uint8_t*)0x7fff001fee31 = t149;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140bc19ab: cmp r15, rax
    *(bytes<0>*)<sym> = 0xc50d229e51a51175;

    // 0x140bc19b1: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v2854;

    // 0x140bc19c4: cmp r15, rax
    *(bytes<0>*)<sym> = 0xc50d229e51a51176;

    // 0x140bc19cd: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2884;

    // 0x140bc19dd: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x53a7278dc4cc8da;

    // 0x140bc19e3: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2916;

    // 0x140bc19f1: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x53a7278dc4cc8d9;

    // 0x140bc1a13: cmp r15, r8
    *(bytes<0>*)<sym> = 0x9d03794383b1d720;

    // 0x140bc1a3f: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v2792;

    // 0x140bc1a46: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v2794;

    // 0x140bc1a50: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x2b;
    *(uint8_t*)0x7fff001feda6 = 0x2c;
    *(uint8_t*)0x7fff001feda5 = 0x15;
    *(uint8_t*)0x7fff001feda4 = 0x1e;
    *(uint8_t*)0x7fff001feda3 = 0xc5;
    *(uint8_t*)0x7fff001feda2 = 0x89;
    *(uint8_t*)0x7fff001feda1 = 0xd6;
    *(uint64_t*)0x7fff001feda0 = v3054;

    // 0x140bc1a62: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t171;
    *(uint8_t*)0x7fff001fed66 = t172;
    *(uint8_t*)0x7fff001fed65 = t173;
    *(uint8_t*)0x7fff001fed64 = t174;
    *(uint8_t*)0x7fff001fed63 = t175;
    *(uint8_t*)0x7fff001fed62 = t176;
    *(uint8_t*)0x7fff001fed61 = t177;
    *(uint64_t*)0x7fff001fed60 = v3079;

    // 0x140bc1a6d: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t178;
    *(uint8_t*)0x7fff001fed56 = t179;
    *(uint8_t*)0x7fff001fed55 = t180;
    *(uint8_t*)0x7fff001fed54 = t181;
    *(uint8_t*)0x7fff001fed53 = t182;
    *(uint8_t*)0x7fff001fed52 = t183;
    *(uint8_t*)0x7fff001fed51 = t184;
    *(uint64_t*)0x7fff001fed50 = v3092;

    // 0x140bc1a78: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t185;
    *(uint8_t*)0x7fff001fed4e = t186;
    *(uint8_t*)0x7fff001fed4d = t187;
    *(uint8_t*)0x7fff001fed4c = t188;
    *(uint8_t*)0x7fff001fed4b = t189;
    *(uint8_t*)0x7fff001fed4a = t190;
    *(uint8_t*)0x7fff001fed49 = t191;
    *(uint64_t*)0x7fff001fed48 = v3105;

    // 0x140bc1a86: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t192;
    *(uint8_t*)0x7fff001fedb6 = t193;
    *(uint8_t*)0x7fff001fedb5 = t194;
    *(uint8_t*)0x7fff001fedb4 = t195;
    *(uint8_t*)0x7fff001fedb3 = t196;
    *(uint8_t*)0x7fff001fedb2 = t197;
    *(uint8_t*)0x7fff001fedb1 = t198;
    *(uint64_t*)0x7fff001fedb0 = v3118;

    // 0x140bc1a98: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t199;
    *(uint8_t*)0x7fff001fed1e = t200;
    *(uint8_t*)0x7fff001fed1d = t201;
    *(uint8_t*)0x7fff001fed1c = t202;
    *(uint8_t*)0x7fff001fed1b = t203;
    *(uint8_t*)0x7fff001fed1a = t204;
    *(uint8_t*)0x7fff001fed19 = t205;
    *(uint64_t*)0x7fff001fed18 = v3133;

    // 0x140bc1aa6: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3146;

    // 0x140bc1ab8: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t206;
    *(uint8_t*)0x7fff001fed6e = t207;
    *(uint8_t*)0x7fff001fed6d = t208;
    *(uint8_t*)0x7fff001fed6c = t209;
    *(uint8_t*)0x7fff001fed6b = t210;
    *(uint8_t*)0x7fff001fed6a = t211;
    *(uint8_t*)0x7fff001fed69 = t212;
    *(uint64_t*)0x7fff001fed68 = v3161;

    // 0x140bc1ac6: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t213;
    *(uint8_t*)0x7fff001fedae = t214;
    *(uint8_t*)0x7fff001fedad = t215;
    *(uint8_t*)0x7fff001fedac = t216;
    *(uint8_t*)0x7fff001fedab = t217;
    *(uint8_t*)0x7fff001fedaa = t218;
    *(uint8_t*)0x7fff001feda9 = t219;
    *(uint64_t*)0x7fff001feda8 = v3174;

    // 0x140bc1ad4: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t220;
    *(uint8_t*)0x7fff001fedc6 = t221;
    *(uint8_t*)0x7fff001fedc5 = t222;
    *(uint8_t*)0x7fff001fedc4 = t223;
    *(uint8_t*)0x7fff001fedc3 = t224;
    *(uint8_t*)0x7fff001fedc2 = t225;
    *(uint8_t*)0x7fff001fedc1 = t226;
    *(uint64_t*)0x7fff001fedc0 = v3187;

    // 0x140bc1ae6: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3202;

    // 0x140bc1b4b: mov qword ptr [r11 + rsi], r8
    *(uint8_t*)0x7fff001ff03f = t227;
    *(uint8_t*)0x7fff001ff03e = t228;
    *(uint8_t*)0x7fff001ff03d = t229;
    *(uint8_t*)0x7fff001ff03c = t230;
    *(uint8_t*)0x7fff001ff03b = t231;
    *(uint8_t*)0x7fff001ff03a = t232;
    *(uint8_t*)0x7fff001ff039 = t233;
    *(uint64_t*)0x7fff001ff038 = v3159;

    // 0x140bc1b93: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v3131;

    // 0x140bc1bbe: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = 0xdb;
    *(uint8_t*)0x7fff001fed26 = 0x67;
    *(uint8_t*)0x7fff001fed25 = 0x86;
    *(uint8_t*)0x7fff001fed24 = 0x71;
    *(uint8_t*)0x7fff001fed23 = 0x84;
    *(uint8_t*)0x7fff001fed22 = 0x6a;
    *(uint8_t*)0x7fff001fed21 = 0x74;
    *(uint64_t*)0x7fff001fed20 = v3452;

    // 0x140bc1be9: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0x95;
    *(uint8_t*)0x7fff001fed2e = 0xf;
    *(uint8_t*)0x7fff001fed2d = 0xee;
    *(uint8_t*)0x7fff001fed2c = 0x3;
    *(uint8_t*)0x7fff001fed2b = 0xce;
    *(uint8_t*)0x7fff001fed2a = 0x5b;
    *(uint8_t*)0x7fff001fed29 = 0xad;
    *(uint64_t*)0x7fff001fed28 = v3443;

    // 0x140bc1bf3: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3496;

    // 0x140bc1c01: mov qword ptr [rbx + r8], r11
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v3515;

    // 0x140bc1cb0: mov qword ptr [r8 + rcx], rbx
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v3738;

    // 0x140bc1d13: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3859;

    // 0x140bc1d41: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0x65;
    *(uint8_t*)0x7fff001fedd6 = 0xc1;
    *(uint8_t*)0x7fff001fedd5 = 0xcb;
    *(uint8_t*)0x7fff001fedd4 = 0x77;
    *(uint8_t*)0x7fff001fedd3 = 0x2a;
    *(uint8_t*)0x7fff001fedd2 = 0x20;
    *(uint8_t*)0x7fff001fedd1 = 0xeb;
    *(uint64_t*)0x7fff001fedd0 = v2796;

    // 0x140bc1dca: sub edi, esi
    *(bytes<0>*)<sym> = t234;

    // 0x140bc1dcc: add edi, 0x83ac2cf8
    *(bytes<0>*)<sym> = t235;

    // 0x140bc1df6: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4120;

    // 0x140bc1e2c: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v4102;

    // 0x140bc1e42: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4218;

    // 0x140bc1e89: mov dword ptr [rcx + r11], eax
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x7;
    *(uint8_t*)0x7fff001ff021 = 0x53;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint32_t*)0x7fff001ff020 = 0x75300;

    // 0x140bc1ea3: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bc1ea9: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4333;

    // 0x140bc1ebe: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4350;

    // 0x140bc1f13: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v4089;

    // 0x140bc1f1e: mov qword ptr [rbp - 8], r12
    *(uint64_t*)0x7fff001fee28 = v4484;

    // 0x140bc1fb3: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4649;

    // 0x140bc2090: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0xa8;
    *(uint8_t*)0x7fff001fed76 = 0xf8;
    *(uint8_t*)0x7fff001fed75 = 0xc3;
    *(uint8_t*)0x7fff001fed74 = 0xb4;
    *(uint8_t*)0x7fff001fed73 = 0xc5;
    *(uint8_t*)0x7fff001fed72 = 0x42;
    *(uint8_t*)0x7fff001fed71 = 0xea;
    *(uint64_t*)0x7fff001fed70 = v4908;

    // 0x140bc20e6: cmp r8, rax
    *(bytes<0>*)<sym> = 0xea7815df0182a43c;

    // 0x140bc20f6: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5024;

    // 0x140bc218e: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x2c;
    *(uint8_t*)0x7fff001fed86 = 0xaa;
    *(uint8_t*)0x7fff001fed85 = 0xee;
    *(uint8_t*)0x7fff001fed84 = 0xab;
    *(uint8_t*)0x7fff001fed83 = 0xf7;
    *(uint8_t*)0x7fff001fed82 = 0x25;
    *(uint8_t*)0x7fff001fed81 = 0x77;
    *(uint64_t*)0x7fff001fed80 = v5197;

    // 0x140bc21ac: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x39;
    *(uint8_t*)0x7fff001fed8e = 0xf0;
    *(uint8_t*)0x7fff001fed8d = 0xb9;
    *(uint8_t*)0x7fff001fed8c = 0x4c;
    *(uint8_t*)0x7fff001fed8b = 0x9d;
    *(uint8_t*)0x7fff001fed8a = 0x58;
    *(uint8_t*)0x7fff001fed89 = 0xf9;
    *(uint64_t*)0x7fff001fed88 = v5235;

    // 0x140bc21bf: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5261;

    // 0x140bc221e: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0xa7;
    *(uint8_t*)0x7fff001fed96 = 0xd3;
    *(uint8_t*)0x7fff001fed95 = 0xbb;
    *(uint8_t*)0x7fff001fed94 = 0xc4;
    *(uint8_t*)0x7fff001fed93 = 0xff;
    *(uint8_t*)0x7fff001fed92 = 0x45;
    *(uint8_t*)0x7fff001fed91 = 0x53;
    *(uint64_t*)0x7fff001fed90 = v5378;

    // 0x140bc2259: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5442;

    // 0x140bc2394: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5833;

    // 0x140bc23a2: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5853;

    // 0x140bc23b1: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0xe3;
    *(uint8_t*)0x7fff001fede6 = 0x8d;
    *(uint8_t*)0x7fff001fede5 = 0xee;
    *(uint8_t*)0x7fff001fede4 = 0xd1;
    *(uint8_t*)0x7fff001fede3 = 0xd8;
    *(uint8_t*)0x7fff001fede2 = 0x38;
    *(uint8_t*)0x7fff001fede1 = 0xb4;
    *(uint64_t*)0x7fff001fede0 = v5882;

    // 0x140bc2459: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6079;

    // 0x140bc2470: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x3a042fa4c4b23f45;

    // 0x140bc24b5: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x71dfb2651bcdbb93;

    // 0x140bc24f2: mov qword ptr [rcx + r11], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1c;
    *(uint8_t*)0x7fff001ff009 = 0x7;
    *(uint64_t*)0x7fff001ff008 = v6250;

    // 0x140bc250d: cmp r10, rax
    *(bytes<0>*)<sym> = 0x5c0b8a3cf890da82;

    // 0x140bc2584: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6349;

    // 0x140bc258b: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = 0x2f;
    *(uint8_t*)0x7fff001fedf6 = 0xe5;
    *(uint8_t*)0x7fff001fedf5 = 0xbc;
    *(uint8_t*)0x7fff001fedf4 = 0x1c;
    *(uint8_t*)0x7fff001fedf3 = 0xec;
    *(uint8_t*)0x7fff001fedf2 = 0xa5;
    *(uint8_t*)0x7fff001fedf1 = 0xb;
    *(uint64_t*)0x7fff001fedf0 = v6459;

    // 0x140bc2598: mov ebx, r11d
    *(bytes<0>*)<sym> = t236;

    // 0x140bc259b: and ebx, edx
    *(bytes<0>*)<sym> = t237;

    // 0x140bc25a3: mov eax, r11d
    *(bytes<0>*)<sym> = t236;

    // 0x140bc25a6: and eax, r10d
    *(bytes<0>*)<sym> = t238;

    // 0x140bc25a9: add eax, eax
    *(bytes<0>*)<sym> = t239;

    // 0x140bc25ab: add r10d, r11d
    *(bytes<0>*)<sym> = t240;

    // 0x140bc25ae: and r10d, edx
    *(bytes<0>*)<sym> = t241;

    // 0x140bc25b1: neg eax
    *(bytes<0>*)<sym> = t242;

    // 0x140bc25b3: add eax, r11d
    *(bytes<0>*)<sym> = t243;

    // 0x140bc25b6: add eax, 0x12412ffe
    *(bytes<0>*)<sym> = t244;

    // 0x140bc25bb: and eax, edx
    *(bytes<0>*)<sym> = t245;

    // 0x140bc25c4: mov esi, ecx
    *(bytes<0>*)<sym> = t246;

    // 0x140bc25c6: and esi, edx
    *(bytes<0>*)<sym> = t247;

    // 0x140bc25cf: and r8d, 0x6ed993c8
    *(bytes<0>*)<sym> = t248;

    // 0x140bc25d8: cmp eax, r10d
    *(bytes<0>*)<sym> = t249;

    // 0x140bc25df: cmp r10d, ebx
    *(bytes<0>*)<sym> = t250;

    // 0x140bc25e2: adc ecx, 0x776cc9e4
    *(bytes<0>*)<sym> = t251;

    // 0x140bc25eb: sub r9d, r8d
    *(bytes<0>*)<sym> = t252;

    // 0x140bc25ee: sub r9d, edi
    *(bytes<0>*)<sym> = t253;

    // 0x140bc25fb: and ebx, edx
    *(bytes<0>*)<sym> = t254;

    // 0x140bc25fd: and ecx, edx
    *(bytes<0>*)<sym> = t255;

    // 0x140bc260d: cmp ebx, ecx
    *(bytes<0>*)<sym> = t256;

    // 0x140bc2612: or r8d, edi
    *(bytes<0>*)<sym> = t257;

    // 0x140bc2615: neg r8d
    *(bytes<0>*)<sym> = t258;

    // 0x140bc2618: test r8d, 0x7fffffff
    *(bytes<0>*)<sym> = t259;

    // 0x140bc262c: cmp ecx, esi
    *(bytes<0>*)<sym> = t260;

    // 0x140bc2643: movzx eax, dl
    *(bytes<0>*)<sym> = t261;
    *(bytes<0>*)<sym> = t262;

    // 0x140bc2655: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6826;

    // 0x140bc26a4: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6940;

    // 0x140bc26f2: mov qword ptr [r15], r13
    *(uint8_t*)0x7fff001fee47 = 0x2f;
    *(uint8_t*)0x7fff001fee46 = 0xe5;
    *(uint8_t*)0x7fff001fee45 = 0xbc;
    *(uint8_t*)0x7fff001fee44 = 0x1c;
    *(uint8_t*)0x7fff001fee43 = 0xec;
    *(uint8_t*)0x7fff001fee42 = 0xa5;
    *(uint8_t*)0x7fff001fee41 = 0xb;
    *(uint64_t*)0x7fff001fee40 = v6459;

    // 0x140bc26f5: mov qword ptr [r15 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t263;
    *(uint8_t*)0x7fff001fee4e = t264;
    *(uint8_t*)0x7fff001fee4d = t265;
    *(uint8_t*)0x7fff001fee4c = t266;
    *(uint8_t*)0x7fff001fee4b = t267;
    *(uint8_t*)0x7fff001fee4a = t268;
    *(uint8_t*)0x7fff001fee49 = t269;
    *(uint64_t*)0x7fff001fee48 = v6970;

    // 0x140bc2704: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7057;

    // 0x140bc277a: mov qword ptr [r15 + 0x30], r14
    *(uint8_t*)0x7fff001fee77 = t270;
    *(uint8_t*)0x7fff001fee76 = t271;
    *(uint8_t*)0x7fff001fee75 = t272;
    *(uint8_t*)0x7fff001fee74 = t273;
    *(uint8_t*)0x7fff001fee73 = t274;
    *(uint8_t*)0x7fff001fee72 = t275;
    *(uint8_t*)0x7fff001fee71 = t276;
    *(uint64_t*)0x7fff001fee70 = v7186;

    // 0x140bc27a1: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x5e;
    *(uint8_t*)0x7fff001fee06 = 0x19;
    *(uint8_t*)0x7fff001fee05 = 0x5e;
    *(uint8_t*)0x7fff001fee04 = 0xde;
    *(uint8_t*)0x7fff001fee03 = 0xe1;
    *(uint8_t*)0x7fff001fee02 = 0xeb;
    *(uint8_t*)0x7fff001fee01 = 0x9c;
    *(uint64_t*)0x7fff001fee00 = v7223;

    // 0x140bc27c9: mov qword ptr [r15 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t277;
    *(uint8_t*)0x7fff001feece = t278;
    *(uint8_t*)0x7fff001feecd = t279;
    *(uint8_t*)0x7fff001feecc = t280;
    *(uint8_t*)0x7fff001feecb = t281;
    *(uint8_t*)0x7fff001feeca = t282;
    *(uint8_t*)0x7fff001feec9 = t283;
    *(uint64_t*)0x7fff001feec8 = v7291;

    // 0x140bc2804: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t284;
    *(uint8_t*)0x7fff001fedce = t285;
    *(uint8_t*)0x7fff001fedcd = t286;
    *(uint8_t*)0x7fff001fedcc = t287;
    *(uint8_t*)0x7fff001fedcb = t288;
    *(uint8_t*)0x7fff001fedca = t289;
    *(uint8_t*)0x7fff001fedc9 = t290;
    *(uint64_t*)0x7fff001fedc8 = v7351;

    // 0x140bc2818: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t291;
    *(uint8_t*)0x7fff001fedc6 = t292;
    *(uint8_t*)0x7fff001fedc5 = t293;
    *(uint8_t*)0x7fff001fedc4 = t294;
    *(uint8_t*)0x7fff001fedc3 = t295;
    *(uint8_t*)0x7fff001fedc2 = t296;
    *(uint8_t*)0x7fff001fedc1 = t297;
    *(uint64_t*)0x7fff001fedc0 = v7375;

    // 0x140bc28a9: mov qword ptr [r15 + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = 0x9d;
    *(uint8_t*)0x7fff001fef2e = 0x67;
    *(uint8_t*)0x7fff001fef2d = 0xb4;
    *(uint8_t*)0x7fff001fef2c = 0x7;
    *(uint8_t*)0x7fff001fef2b = 0xe1;
    *(uint8_t*)0x7fff001fef2a = 0x76;
    *(uint8_t*)0x7fff001fef29 = 0xc;
    *(uint64_t*)0x7fff001fef28 = v7543;

    // 0x140bc2928: mov qword ptr [r15 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7679;

    // 0x140bc2977: mov qword ptr [r15 + 0x158], r9
    *(uint8_t*)0x7fff001fef9f = t298;
    *(uint8_t*)0x7fff001fef9e = t299;
    *(uint8_t*)0x7fff001fef9d = t300;
    *(uint8_t*)0x7fff001fef9c = t301;
    *(uint8_t*)0x7fff001fef9b = t302;
    *(uint8_t*)0x7fff001fef9a = t303;
    *(uint8_t*)0x7fff001fef99 = t304;
    *(uint64_t*)0x7fff001fef98 = v7748;

    // 0x140bc29bf: mov qword ptr [r15 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t305;
    *(uint8_t*)0x7fff001fefb6 = t306;
    *(uint8_t*)0x7fff001fefb5 = t307;
    *(uint8_t*)0x7fff001fefb4 = t308;
    *(uint8_t*)0x7fff001fefb3 = t309;
    *(uint8_t*)0x7fff001fefb2 = t310;
    *(uint8_t*)0x7fff001fefb1 = t311;
    *(uint64_t*)0x7fff001fefb0 = v7849;

    // 0x140bc29ff: mov qword ptr [r15 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v7914;

    // 0x1403ea279: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xa2;
    *(uint64_t*)0x7fff001fee38 = 0x1403ea27e;

    // 0x1403ea286: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xa2;
    *(uint64_t*)0x7fff001feff8 = 0x1403ea28a;

    // 0x1401c07d6: push r15
    *(uint8_t*)0x7fff001feff7 = t312;
    *(uint8_t*)0x7fff001feff6 = t313;
    *(uint8_t*)0x7fff001feff5 = t314;
    *(uint8_t*)0x7fff001feff4 = t315;
    *(uint8_t*)0x7fff001feff3 = t316;
    *(uint8_t*)0x7fff001feff2 = t317;
    *(uint8_t*)0x7fff001feff1 = t318;
    *(uint64_t*)0x7fff001feff0 = v8129;

    // 0x1401c07d8: push r14
    *(uint8_t*)0x7fff001fefef = t319;
    *(uint8_t*)0x7fff001fefee = t320;
    *(uint8_t*)0x7fff001fefed = t321;
    *(uint8_t*)0x7fff001fefec = t322;
    *(uint8_t*)0x7fff001fefeb = t323;
    *(uint8_t*)0x7fff001fefea = t324;
    *(uint8_t*)0x7fff001fefe9 = t325;
    *(uint64_t*)0x7fff001fefe8 = v8105;

    // 0x1401c07da: push r13
    *(uint8_t*)0x7fff001fefe7 = t326;
    *(uint8_t*)0x7fff001fefe6 = t327;
    *(uint8_t*)0x7fff001fefe5 = t328;
    *(uint8_t*)0x7fff001fefe4 = t329;
    *(uint8_t*)0x7fff001fefe3 = t330;
    *(uint8_t*)0x7fff001fefe2 = t331;
    *(uint8_t*)0x7fff001fefe1 = t332;
    *(uint64_t*)0x7fff001fefe0 = v8127;

    // 0x1401c07dc: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8103;

    // 0x1401c07de: push rsi
    *(uint8_t*)0x7fff001fefd7 = t333;
    *(uint8_t*)0x7fff001fefd6 = t334;
    *(uint8_t*)0x7fff001fefd5 = t335;
    *(uint8_t*)0x7fff001fefd4 = t336;
    *(uint8_t*)0x7fff001fefd3 = t337;
    *(uint8_t*)0x7fff001fefd2 = t338;
    *(uint8_t*)0x7fff001fefd1 = t339;
    *(uint64_t*)0x7fff001fefd0 = v8113;

    // 0x1401c07df: push rdi
    *(uint8_t*)0x7fff001fefcf = t340;
    *(uint8_t*)0x7fff001fefce = t341;
    *(uint8_t*)0x7fff001fefcd = t342;
    *(uint8_t*)0x7fff001fefcc = t343;
    *(uint8_t*)0x7fff001fefcb = t344;
    *(uint8_t*)0x7fff001fefca = t345;
    *(uint8_t*)0x7fff001fefc9 = t346;
    *(uint64_t*)0x7fff001fefc8 = v8145;

    // 0x1401c07e0: push rbp
    *(uint8_t*)0x7fff001fefc7 = t347;
    *(uint8_t*)0x7fff001fefc6 = t348;
    *(uint8_t*)0x7fff001fefc5 = t349;
    *(uint8_t*)0x7fff001fefc4 = t350;
    *(uint8_t*)0x7fff001fefc3 = t351;
    *(uint8_t*)0x7fff001fefc2 = t352;
    *(uint8_t*)0x7fff001fefc1 = t353;
    *(uint64_t*)0x7fff001fefc0 = v8135;

    // 0x1401c07e1: push rbx
    *(uint8_t*)0x7fff001fefbf = t354;
    *(uint8_t*)0x7fff001fefbe = t355;
    *(uint8_t*)0x7fff001fefbd = t356;
    *(uint8_t*)0x7fff001fefbc = t357;
    *(uint8_t*)0x7fff001fefbb = t358;
    *(uint8_t*)0x7fff001fefba = t359;
    *(uint8_t*)0x7fff001fefb9 = t360;
    *(uint64_t*)0x7fff001fefb8 = v8143;

    // 0x1401c07ef: mov qword ptr [rsp + 0x30], rdx
    *(uint8_t*)0x7fff001fef17 = t361;
    *(uint8_t*)0x7fff001fef16 = t362;
    *(uint8_t*)0x7fff001fef15 = t363;
    *(uint8_t*)0x7fff001fef14 = t364;
    *(uint8_t*)0x7fff001fef13 = t365;
    *(uint8_t*)0x7fff001fef12 = t366;
    *(uint8_t*)0x7fff001fef11 = t367;
    *(uint64_t*)0x7fff001fef10 = v8149;

    // 0x1401c08d6: call rax
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x1;
    *(uint8_t*)0x7fff001feedb = 0x40;
    *(uint8_t*)0x7fff001feeda = 0x1c;
    *(uint8_t*)0x7fff001feed9 = 0x8;
    *(uint64_t*)0x7fff001feed8 = 0x1401c08d8;

    // 0xc7ac146427047829: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t368;
    *(uint8_t*)0xc7ac146427047829 = t368;

    // 0xc7ac14642704782b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t369;
    *(uint8_t*)0xc7ac146427047829 = t369;

    // 0xc7ac14642704782d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t370;
    *(uint8_t*)0xc7ac146427047829 = t370;

    // 0xc7ac14642704782f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t371;
    *(uint8_t*)0xc7ac146427047829 = t371;

    // 0xc7ac146427047831: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t372;
    *(uint8_t*)0xc7ac146427047829 = t372;

    // 0xc7ac146427047833: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t373;
    *(uint8_t*)0xc7ac146427047829 = t373;

    // 0xc7ac146427047835: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t374;
    *(uint8_t*)0xc7ac146427047829 = t374;

    // 0xc7ac146427047837: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t375;
    *(uint8_t*)0xc7ac146427047829 = t375;

    // 0xc7ac146427047839: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t376;
    *(uint8_t*)0xc7ac146427047829 = t376;

    // 0xc7ac14642704783b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t377;
    *(uint8_t*)0xc7ac146427047829 = t377;

    // 0xc7ac14642704783d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t378;
    *(uint8_t*)0xc7ac146427047829 = t378;

    // 0xc7ac14642704783f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t379;
    *(uint8_t*)0xc7ac146427047829 = t379;

    // 0xc7ac146427047841: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t380;
    *(uint8_t*)0xc7ac146427047829 = t380;

    // 0xc7ac146427047843: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t381;
    *(uint8_t*)0xc7ac146427047829 = t381;

    // 0xc7ac146427047845: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t382;
    *(uint8_t*)0xc7ac146427047829 = t382;

    // 0xc7ac146427047847: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t383;
    *(uint8_t*)0xc7ac146427047829 = t383;

    // 0xc7ac146427047849: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t384;
    *(uint8_t*)0xc7ac146427047829 = t384;

    // 0xc7ac14642704784b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t385;
    *(uint8_t*)0xc7ac146427047829 = t385;

    // 0xc7ac14642704784d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t386;
    *(uint8_t*)0xc7ac146427047829 = t386;

    // 0xc7ac14642704784f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t387;
    *(uint8_t*)0xc7ac146427047829 = t387;

    // 0xc7ac146427047851: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t388;
    *(uint8_t*)0xc7ac146427047829 = t388;

    // 0xc7ac146427047853: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t389;
    *(uint8_t*)0xc7ac146427047829 = t389;

    // 0xc7ac146427047855: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t390;
    *(uint8_t*)0xc7ac146427047829 = t390;

    // 0xc7ac146427047857: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t391;
    *(uint8_t*)0xc7ac146427047829 = t391;

    // 0xc7ac146427047859: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t392;
    *(uint8_t*)0xc7ac146427047829 = t392;

    // 0xc7ac14642704785b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t393;
    *(uint8_t*)0xc7ac146427047829 = t393;

    // 0xc7ac14642704785d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t394;
    *(uint8_t*)0xc7ac146427047829 = t394;

    // 0xc7ac14642704785f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t395;
    *(uint8_t*)0xc7ac146427047829 = t395;

    // 0xc7ac146427047861: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t396;
    *(uint8_t*)0xc7ac146427047829 = t396;

    // 0xc7ac146427047863: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t397;
    *(uint8_t*)0xc7ac146427047829 = t397;

    // 0xc7ac146427047865: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t398;
    *(uint8_t*)0xc7ac146427047829 = t398;

    // 0xc7ac146427047867: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t399;
    *(uint8_t*)0xc7ac146427047829 = t399;

    // 0xc7ac146427047869: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t400;
    *(uint8_t*)0xc7ac146427047829 = t400;

    // 0xc7ac14642704786b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t401;
    *(uint8_t*)0xc7ac146427047829 = t401;

    // 0xc7ac14642704786d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t402;
    *(uint8_t*)0xc7ac146427047829 = t402;

    // 0xc7ac14642704786f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t403;
    *(uint8_t*)0xc7ac146427047829 = t403;

    // 0xc7ac146427047871: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t404;
    *(uint8_t*)0xc7ac146427047829 = t404;

    // 0xc7ac146427047873: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t405;
    *(uint8_t*)0xc7ac146427047829 = t405;

    // 0xc7ac146427047875: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t406;
    *(uint8_t*)0xc7ac146427047829 = t406;

    // 0xc7ac146427047877: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t407;
    *(uint8_t*)0xc7ac146427047829 = t407;

    // 0xc7ac146427047879: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t408;
    *(uint8_t*)0xc7ac146427047829 = t408;

    // 0xc7ac14642704787b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t409;
    *(uint8_t*)0xc7ac146427047829 = t409;

    // 0xc7ac14642704787d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t410;
    *(uint8_t*)0xc7ac146427047829 = t410;
```
