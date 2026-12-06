# Devirtualized pseudocode — chain driver_140390ea3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140390ea3` |
| seed | `0x83b7adf1855c3e95` |
| insns_emulated | `10000` |
| expected_insns | `927` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x33b461fc733effab` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 900 |
| raw mem_writes | 19327 |
| stmts after lifting | 20227 |
| constant-only writes before fold | 19370 |
| constant-only writes after fold  | 19370 |
| byte-stores coalesced | 143 |
| stmts killed by DCE | 18706 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.50 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x33b461fc733effad
```

## CSE common sub-expressions

```
    t1 = (v3122 - v3148)
    t2 = (v3239 * v3224)
    t3 = (v3245 + v3241)
    t4 = (v3163 + v3257)
    t5 = (v5420 ^ v5416)
    t6 = (v5422 * v5416)
    t7 = (v5433 >> 0x3c)
    t8 = (v5442 >> 0x20)
    t9 = (v5444 >> (zext<64>(extract<7:0>(v5435)) & 0x3f))
   t10 = (v5451 ^ v5429)
   t11 = (v5467 ^ v5465)
   t12 = (v5469 * v5465)
   t13 = (v5480 >> 0x3c)
   t14 = (v5489 >> 0x20)
   t15 = (v5491 >> (zext<64>(extract<7:0>(v5482)) & 0x3f))
   t16 = (v5458 * v5416)
   t17 = (v5498 ^ v5476)
   t18 = (v5509 * v5465)
   t19 = (v5516 ^ v5505)
   t20 = (v5529 ^ v5527)
   t21 = (v5531 * v5527)
   t22 = (v5542 >> 0x3c)
   t23 = (v5551 >> 0x20)
   t24 = (v5553 >> (zext<64>(extract<7:0>(v5544)) & 0x3f))
   t25 = (v5567 ^ v5520)
   t26 = (v5560 ^ v5538)
   t27 = (v5576 * v5527)
   t28 = (v5583 ^ v5505)
   t29 = (v5594 ^ v5587)
   t30 = (v5596 | v5569)
   t31 = concat(extract<63:8>(v5644), ((v5649 == 1) ? 0x1 : 0x0))
   t32 = concat(extract<63:8>(v5644), (((v5649 == 1) ? 0x1 : 0x0) & 0x1))
   t33 = (v5662 ^ v5660)
   t34 = (v5664 * v5660)
   t35 = (v5675 >> 0x3c)
   t36 = (v5684 >> 0x20)
   t37 = (v5686 >> (zext<64>(extract<7:0>(v5677)) & 0x3f))
   t38 = (v5693 ^ v5671)
   t39 = (v5700 * v5660)
   t40 = (v5707 ^ v5505)
   t41 = concat(0x0, ((v5733 == 1) ? 0x1 : 0x0))
   t42 = (v5418 ^ v5739)
   t43 = (v5741 * v5739)
   t44 = (v5752 >> 0x3c)
   t45 = (v5761 >> 0x20)
   t46 = (v5763 >> (zext<64>(extract<7:0>(v5754)) & 0x3f))
   t47 = zext<?>(v5778)
   t48 = zext<?>(v5781)
   t49 = (v5770 ^ v5748)
   t50 = (v5789 * v5739)
   t51 = (v5796 ^ v5505)
   t52 = (v5127 + v5800)
   t53 = (v5818 - v5158)
   t54 = (v5834 - v5640)
   t55 = (v5850 + v5842)
   t56 = (v5852 * v5782)
   t57 = (v5911 + v5930)
   t58 = (v5964 - v5957)
   t59 = (v5974 + v5966)
   t60 = concat(extract<63:8>(v5966), 0x0)
   t61 = concat(extract<63:8>(v5966), 0x40)
   t62 = (v6004 * v5976)
   t63 = (v6017 + v6011)
   t64 = (v6524 | v6531)
   t65 = (v6533 | v6378)
   t66 = (v6341 * v6540)
   t67 = (v6547 + v6339)
   t68 = (v6572 - v6574)
   t69 = (v6576 * v6540)
   t70 = (v6584 + v6574)
   t71 = (v6607 - v6609)
   t72 = (v6611 * v6540)
   t73 = (v6619 + v6609)
   t74 = (v6651 * v6540)
   t75 = (v6655 + v2837)
   t76 = (v6789 - v6791)
   t77 = (v6793 * v6540)
   t78 = (v6801 + v6791)
   t79 = (v6852 | v6531)
   t80 = (v6856 | v6369)
   t81 = (v6826 * v6863)
   t82 = (v6844 + v6870)
   t83 = (v6914 * v6863)
   t84 = (v6928 + v6922)
   t85 = (v6955 - v6957)
   t86 = (v6959 * v6540)
   t87 = (v6967 + v6957)
   t88 = (v6990 - v6992)
   t89 = (v6994 * v6540)
   t90 = (v7002 + v6992)
   t91 = (v7025 + v3122)
   t92 = (v7035 * (v3224 + v6123))
   t93 = (v7045 - v7041)
   t94 = (v7027 - v7041)
   t95 = (v7037 + v7041)
   t96 = (v7055 - v7071)
   t97 = (v7063 + v7071)
   t98 = (v7075 * v6531)
   t99 = (v7083 + v7091)
  t100 = (v7144 + v5800)
  t101 = (v7196 - v7164)
  t102 = (v7242 + v7234)
  t103 = (v7244 * v6531)
  t104 = (v7252 + v7226)
  t105 = (v7443 * v6531)
  t106 = (v7471 + v7451)
  t107 = (v7487 + v7479)
  t108 = (v7489 + v5934)
  t109 = zext<?>(v7641)
  t110 = (v7646 * v7644)
  t111 = (v7652 >> 0x20)
  t112 = (v7661 >> 0x3c)
  t113 = (v7654 >> (zext<64>(extract<7:0>(v7663)) & 0x3f))
  t114 = (v7670 ^ v7648)
  t115 = (v7677 * v7644)
  t116 = (v7684 ^ v7587)
  t117 = (v7697 * v7688)
  t118 = (v7703 ^ v7699)
  t119 = (v7705 * v7695)
  t120 = (v7729 * v7688)
  t121 = -(v7731)
  t122 = (v7747 * v7688)
  t123 = -(v7749)
  t124 = (v7765 * v7688)
  t125 = (v7771 ^ v7587)
  t126 = (v7773 ^ v7767)
  t127 = (v7803 * v7688)
  t128 = (v7809 - v7805)
  t129 = extract<63:56>(v2048)
  t130 = extract<55:48>(v2048)
  t131 = extract<47:40>(v2048)
  t132 = extract<39:32>(v2048)
  t133 = extract<31:24>(v2048)
  t134 = extract<23:16>(v2048)
  t135 = extract<15:8>(v2048)
  t136 = extract<63:56>(v2050)
  t137 = extract<55:48>(v2050)
  t138 = extract<47:40>(v2050)
  t139 = extract<39:32>(v2050)
  t140 = extract<31:24>(v2050)
  t141 = extract<23:16>(v2050)
  t142 = extract<15:8>(v2050)
  t143 = extract<63:56>(v2054)
  t144 = extract<55:48>(v2054)
  t145 = extract<47:40>(v2054)
  t146 = extract<39:32>(v2054)
  t147 = extract<31:24>(v2054)
  t148 = extract<23:16>(v2054)
  t149 = extract<15:8>(v2054)
  t150 = extract<63:56>(v2058)
  t151 = extract<55:48>(v2058)
  t152 = extract<47:40>(v2058)
  t153 = extract<39:32>(v2058)
  t154 = extract<31:24>(v2058)
  t155 = extract<23:16>(v2058)
  t156 = extract<15:8>(v2058)
  t157 = extract<63:56>(v2056)
  t158 = extract<55:48>(v2056)
  t159 = extract<47:40>(v2056)
  t160 = extract<39:32>(v2056)
  t161 = extract<31:24>(v2056)
  t162 = extract<23:16>(v2056)
  t163 = extract<15:8>(v2056)
  t164 = extract<63:56>(v2051)
  t165 = extract<55:48>(v2051)
  t166 = extract<47:40>(v2051)
  t167 = extract<39:32>(v2051)
  t168 = extract<31:24>(v2051)
  t169 = extract<23:16>(v2051)
  t170 = extract<15:8>(v2051)
  t171 = extract<63:56>(v2053)
  t172 = extract<55:48>(v2053)
  t173 = extract<47:40>(v2053)
  t174 = extract<39:32>(v2053)
  t175 = extract<31:24>(v2053)
  t176 = extract<23:16>(v2053)
  t177 = extract<15:8>(v2053)
  t178 = extract<63:56>(v2055)
  t179 = extract<55:48>(v2055)
  t180 = extract<47:40>(v2055)
  t181 = extract<39:32>(v2055)
  t182 = extract<31:24>(v2055)
  t183 = extract<23:16>(v2055)
  t184 = extract<15:8>(v2055)
  t185 = extract<63:56>(v2057)
  t186 = extract<55:48>(v2057)
  t187 = extract<47:40>(v2057)
  t188 = extract<39:32>(v2057)
  t189 = extract<31:24>(v2057)
  t190 = extract<23:16>(v2057)
  t191 = extract<15:8>(v2057)
  t192 = extract<63:56>(v2403)
  t193 = extract<55:48>(v2403)
  t194 = extract<47:40>(v2403)
  t195 = extract<39:32>(v2403)
  t196 = extract<31:24>(v2403)
  t197 = extract<23:16>(v2403)
  t198 = extract<15:8>(v2403)
  t199 = extract<63:56>(v2059)
  t200 = extract<55:48>(v2059)
  t201 = extract<47:40>(v2059)
  t202 = extract<39:32>(v2059)
  t203 = extract<31:24>(v2059)
  t204 = extract<23:16>(v2059)
  t205 = extract<15:8>(v2059)
  t206 = extract<63:56>(v2049)
  t207 = extract<55:48>(v2049)
  t208 = extract<47:40>(v2049)
  t209 = extract<39:32>(v2049)
  t210 = extract<31:24>(v2049)
  t211 = extract<23:16>(v2049)
  t212 = extract<15:8>(v2049)
  t213 = extract<63:56>(v3005)
  t214 = extract<55:48>(v3005)
  t215 = extract<47:40>(v3005)
  t216 = extract<39:32>(v3005)
  t217 = extract<31:24>(v3005)
  t218 = extract<23:16>(v3005)
  t219 = extract<15:8>(v3005)
  t220 = extract<63:56>(v3031)
  t221 = extract<55:48>(v3031)
  t222 = extract<47:40>(v3031)
  t223 = extract<39:32>(v3031)
  t224 = extract<31:24>(v3031)
  t225 = extract<23:16>(v3031)
  t226 = extract<15:8>(v3031)
  t227 = extract<63:56>(v3044)
  t228 = extract<55:48>(v3044)
  t229 = extract<47:40>(v3044)
  t230 = extract<39:32>(v3044)
  t231 = extract<31:24>(v3044)
  t232 = extract<23:16>(v3044)
  t233 = extract<15:8>(v3044)
  t234 = extract<63:56>(v3070)
  t235 = extract<55:48>(v3070)
  t236 = extract<47:40>(v3070)
  t237 = extract<39:32>(v3070)
  t238 = extract<31:24>(v3070)
  t239 = extract<23:16>(v3070)
  t240 = extract<15:8>(v3070)
  t241 = extract<63:56>(v3096)
  t242 = extract<55:48>(v3096)
  t243 = extract<47:40>(v3096)
  t244 = extract<39:32>(v3096)
  t245 = extract<31:24>(v3096)
  t246 = extract<23:16>(v3096)
  t247 = extract<15:8>(v3096)
  t248 = extract<63:56>(v3109)
  t249 = extract<55:48>(v3109)
  t250 = extract<47:40>(v3109)
  t251 = extract<39:32>(v3109)
  t252 = extract<31:24>(v3109)
  t253 = extract<23:16>(v3109)
  t254 = extract<15:8>(v3109)
  t255 = extract<63:56>(v3122)
  t256 = extract<55:48>(v3122)
  t257 = extract<47:40>(v3122)
  t258 = extract<39:32>(v3122)
  t259 = extract<31:24>(v3122)
  t260 = extract<23:16>(v3122)
  t261 = extract<15:8>(v3122)
  t262 = extract<63:56>(v3224)
  t263 = extract<55:48>(v3224)
  t264 = extract<47:40>(v3224)
  t265 = extract<39:32>(v3224)
  t266 = extract<31:24>(v3224)
  t267 = extract<23:16>(v3224)
  t268 = extract<15:8>(v3224)
  t269 = extract<63:56>(v3249)
  t270 = extract<55:48>(v3249)
  t271 = extract<47:40>(v3249)
  t272 = extract<39:32>(v3249)
  t273 = extract<31:24>(v3249)
  t274 = extract<23:16>(v3249)
  t275 = extract<15:8>(v3249)
  t276 = extract<63:56>(v3669)
  t277 = extract<55:48>(v3669)
  t278 = extract<47:40>(v3669)
  t279 = extract<39:32>(v3669)
  t280 = extract<31:24>(v3669)
  t281 = extract<23:16>(v3669)
  t282 = extract<15:8>(v3669)
  t283 = (v5711 - v5718)
  t284 = (((v5649 == 1) ? 0x1 : 0x0) & 0x1)
  t285 = zext<?>(v5777)
  t286 = (extract<31:0>(v5737) & v5778)
  t287 = extract<63:56>(v5800)
  t288 = extract<55:48>(v5800)
  t289 = extract<47:40>(v5800)
  t290 = extract<39:32>(v5800)
  t291 = extract<31:24>(v5800)
  t292 = extract<23:16>(v5800)
  t293 = extract<15:8>(v5800)
  t294 = extract<63:56>(v5782)
  t295 = extract<55:48>(v5782)
  t296 = extract<47:40>(v5782)
  t297 = extract<39:32>(v5782)
  t298 = extract<31:24>(v5781)
  t299 = extract<23:16>(v5781)
  t300 = extract<15:8>(v5781)
  t301 = extract<63:56>(v5934)
  t302 = extract<55:48>(v5934)
  t303 = extract<47:40>(v5934)
  t304 = extract<39:32>(v5934)
  t305 = extract<31:24>(v5934)
  t306 = extract<23:16>(v5934)
  t307 = extract<15:8>(v5934)
  t308 = extract<63:56>(v5942)
  t309 = extract<55:48>(v5942)
  t310 = extract<47:40>(v5942)
  t311 = extract<39:32>(v5942)
  t312 = extract<31:24>(v5942)
  t313 = extract<23:16>(v5942)
  t314 = extract<15:8>(v5942)
  t315 = extract<63:56>(v6025)
  t316 = extract<55:48>(v6025)
  t317 = extract<47:40>(v6025)
  t318 = extract<39:32>(v6025)
  t319 = extract<31:24>(v6025)
  t320 = extract<23:16>(v6025)
  t321 = extract<15:8>(v6025)
  t322 = extract<63:56>((v3224 + v6123))
  t323 = extract<55:48>((v3224 + v6123))
  t324 = extract<47:40>((v3224 + v6123))
  t325 = extract<39:32>((v3224 + v6123))
  t326 = extract<31:24>((v3224 + v6123))
  t327 = extract<23:16>((v3224 + v6123))
  t328 = extract<15:8>((v3224 + v6123))
  t329 = (v3224 + v6123)
  t330 = extract<63:56>(v6551)
  t331 = extract<55:48>(v6551)
  t332 = extract<47:40>(v6551)
  t333 = extract<39:32>(v6551)
  t334 = extract<31:24>(v6551)
  t335 = extract<23:16>(v6551)
  t336 = extract<15:8>(v6551)
  t337 = extract<63:56>(v6588)
  t338 = extract<55:48>(v6588)
  t339 = extract<47:40>(v6588)
  t340 = extract<39:32>(v6588)
  t341 = extract<31:24>(v6588)
  t342 = extract<23:16>(v6588)
  t343 = extract<15:8>(v6588)
  t344 = extract<63:56>(v6623)
  t345 = extract<55:48>(v6623)
  t346 = extract<47:40>(v6623)
  t347 = extract<39:32>(v6623)
  t348 = extract<31:24>(v6623)
  t349 = extract<23:16>(v6623)
  t350 = extract<15:8>(v6623)
  t351 = extract<63:56>(v6659)
  t352 = extract<55:48>(v6659)
  t353 = extract<47:40>(v6659)
  t354 = extract<39:32>(v6659)
  t355 = extract<31:24>(v6659)
  t356 = extract<23:16>(v6659)
  t357 = extract<15:8>(v6659)
  t358 = extract<63:56>(v6805)
  t359 = extract<55:48>(v6805)
  t360 = extract<47:40>(v6805)
  t361 = extract<39:32>(v6805)
  t362 = extract<31:24>(v6805)
  t363 = extract<23:16>(v6805)
  t364 = extract<15:8>(v6805)
  t365 = extract<63:56>(v6874)
  t366 = extract<55:48>(v6874)
  t367 = extract<47:40>(v6874)
  t368 = extract<39:32>(v6874)
  t369 = extract<31:24>(v6874)
  t370 = extract<23:16>(v6874)
  t371 = extract<15:8>(v6874)
  t372 = extract<63:56>(v6936)
  t373 = extract<55:48>(v6936)
  t374 = extract<47:40>(v6936)
  t375 = extract<39:32>(v6936)
  t376 = extract<31:24>(v6936)
  t377 = extract<23:16>(v6936)
  t378 = extract<15:8>(v6936)
  t379 = extract<63:56>(v6971)
  t380 = extract<55:48>(v6971)
  t381 = extract<47:40>(v6971)
  t382 = extract<39:32>(v6971)
  t383 = extract<31:24>(v6971)
  t384 = extract<23:16>(v6971)
  t385 = extract<15:8>(v6971)
  t386 = extract<63:56>(v7006)
  t387 = extract<55:48>(v7006)
  t388 = extract<47:40>(v7006)
  t389 = extract<39:32>(v7006)
  t390 = extract<31:24>(v7006)
  t391 = extract<23:16>(v7006)
  t392 = extract<15:8>(v7006)
  t393 = extract<63:56>(v7095)
  t394 = extract<55:48>(v7095)
  t395 = extract<47:40>(v7095)
  t396 = extract<39:32>(v7095)
  t397 = extract<31:24>(v7095)
  t398 = extract<23:16>(v7095)
  t399 = extract<15:8>(v7095)
  t400 = extract<63:56>(v7256)
  t401 = extract<55:48>(v7256)
  t402 = extract<47:40>(v7256)
  t403 = extract<39:32>(v7256)
  t404 = extract<31:24>(v7256)
  t405 = extract<23:16>(v7256)
  t406 = extract<15:8>(v7256)
  t407 = extract<63:56>(v7551)
  t408 = extract<55:48>(v7551)
  t409 = extract<47:40>(v7551)
  t410 = extract<39:32>(v7551)
  t411 = extract<31:24>(v7551)
  t412 = extract<23:16>(v7551)
  t413 = extract<15:8>(v7551)
  t414 = extract<63:56>(v7583)
  t415 = extract<55:48>(v7583)
  t416 = extract<47:40>(v7583)
  t417 = extract<39:32>(v7583)
  t418 = extract<31:24>(v7583)
  t419 = extract<23:16>(v7583)
  t420 = extract<15:8>(v7583)
  t421 = extract<31:0>(v7531)
  t422 = extract<63:56>(v7712)
  t423 = extract<55:48>(v7712)
  t424 = extract<47:40>(v7712)
  t425 = extract<39:32>(v7712)
  t426 = extract<31:24>(v7712)
  t427 = extract<23:16>(v7712)
  t428 = extract<15:8>(v7712)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400ec6e8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1424a0b19: mov rbp, rsp
    rbp = v2809;

    // 0x1424a0b23: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x1424a0b2b: mov rdi, qword ptr [r12 + 0x1b0]
    rdi = v2770;

    // 0x1424a0b62: mov rax, rdi
    rax = v2833;

    // 0x1424a0b99: mov rdi, rdx
    rdi = v2904;

    // 0x1424a0bac: imul r8, r13
    r8 = v2918;

    // 0x1424a0bd0: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x1424a0be6: add r11, qword ptr [r12 + 0x108]
    r11 = v2969;

    // 0x1424a0bf5: mov r8, qword ptr [r12]
    r8 = v2710;

    // 0x1424a0c00: mov r8, qword ptr [r12 + 8]
    r8 = v2048;

    // 0x1424a0c12: mov r8, qword ptr [r12 + 0x50]
    r8 = v2054;

    // 0x1424a0c1e: mov r8, qword ptr [r12 + 0x88]
    r8 = v2058;

    // 0x1424a0c2d: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1424a0c39: mov r8, qword ptr [r12 + 0xf8]
    r8 = v2053;

    // 0x1424a0c57: mov r8, qword ptr [r12 + 0x150]
    r8 = v2403;

    // 0x1424a0c66: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x1424a0c75: mov r11, qword ptr [r12 + 0x170]
    r11 = v2049;

    // 0x1424a0c84: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x1424a0c90: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v2742;

    // 0x1424a0c98: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v2755;

    // 0x1424a0ca4: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x1424a0cc4: mov rsi, r15
    rsi = v3148;

    // 0x1424a0ccb: sub r11, r15
    r11 = t1;

    // 0x1424a0cce: imul r11, rbx
    r11 = v3216;

    // 0x1424a0ce7: imul r8, r11
    r8 = t2;

    // 0x1424a0ceb: add r8, rsi
    r8 = t3;

    // 0x1424a0cee: mov r11, r8
    r11 = v3249;

    // 0x1424a0d05: mov rdi, rdx
    rdi = v2904;

    // 0x1424a0d18: imul r8, r13
    r8 = v3291;

    // 0x1424a0d2c: mov rsi, qword ptr [rdi + rsi]
    rsi = v2957;

    // 0x1424a0d44: mov rdi, rdx
    rdi = v2904;

    // 0x1424a0d57: imul r8, r13
    r8 = v3355;

    // 0x1424a0d6b: mov rsi, qword ptr [rdi + rsi]
    rsi = v2957;

    // 0x1424a0d83: mov rdi, rdx
    rdi = v2904;

    // 0x1424a0d96: imul r8, r13
    r8 = v3419;

    // 0x1424a0daa: mov r8, qword ptr [rdi + rsi]
    r8 = v2957;

    // 0x1424a0dbb: mov rsi, rdx
    rsi = v2904;

    // 0x1424a0dce: imul rdi, r13
    rdi = v3472;

    // 0x1424a0de9: mov rsi, rdx
    rsi = v2904;

    // 0x1424a0dfc: imul rdi, r13
    rdi = v3532;

    // 0x1424a0e17: mov rsi, rdx
    rsi = v2904;

    // 0x1424a0e2a: imul rdi, r13
    rdi = v3592;

    // 0x1424a0e5c: add rcx, r11
    rcx = t4;

    // 0x1424a0e66: imul rsi, r13
    rsi = v3661;

    // 0x1424a0ec0: imul rcx, rbx
    rcx = v3779;

    // 0x1424a0ed1: mov rsi, rax
    rsi = v2871;

    // 0x1424a0ede: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v2831;

    // 0x1424a0f2a: mov rdi, r8
    rdi = v3449;

    // 0x1424a0f34: mov rcx, rdi
    rcx = v3916;

    // 0x1424a0f3b: mov rdx, rdi
    rdx = v3916;

    // 0x1424a0f52: mov r11, r8
    r11 = v3449;

    // 0x1424a0f5c: mov rcx, r11
    rcx = v3963;

    // 0x1424a0f63: mov rdi, r11
    rdi = v3963;

    // 0x1424a0f6a: shr rdi, cl
    rdi = v3978;

    // 0x1424a0f85: mov r11, r8
    r11 = v3449;

    // 0x1424a0f8f: mov rcx, r11
    rcx = v4025;

    // 0x1424a0f96: mov r14, r11
    r14 = v4025;

    // 0x1424a0f9d: shr r14, cl
    r14 = v4040;

    // 0x1424a0fce: mov r10, r8
    r10 = v3449;

    // 0x1424a0fdf: mov rcx, r10
    rcx = v4113;

    // 0x1424a0fe6: mov r14, r10
    r14 = v4113;

    // 0x1424a1007: mov r9, qword ptr [rbp - 0x20]
    r9 = v3018;

    // 0x1424a1019: imul r9, rbx
    r9 = v4173;

    // 0x1424a1021: imul rax, rbx
    rax = v3859;

    // 0x1424a103c: mov r14, r8
    r14 = v3449;

    // 0x1424a1046: mov rcx, r14
    rcx = v4249;

    // 0x1424a1054: mov r12, r14
    r12 = v4249;

    // 0x1424a1083: mov r8, rcx
    r8 = v4328;

    // 0x1424a1090: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3135;

    // 0x1424a1094: mov r11, rsi
    r11 = v4336;

    // 0x1424a109e: mov rcx, r11
    rcx = v4347;

    // 0x1424a10a5: mov rdx, r11
    rdx = v4347;

    // 0x1424a10b9: mov r12, rsi
    r12 = v4336;

    // 0x1424a10bc: mov rbx, rsi
    rbx = v4336;

    // 0x1424a10c6: mov rcx, r12
    rcx = v4389;

    // 0x1424a10cd: mov rsi, r12
    rsi = v4389;

    // 0x1424a10ff: mov r11, rbx
    r11 = v4380;

    // 0x1424a1109: mov rcx, r11
    rcx = v4467;

    // 0x1424a1110: mov r14, r11
    r14 = v4467;

    // 0x1424a1131: mov r9, qword ptr [rbp - 0xa0]
    r9 = v2871;

    // 0x1424a1145: mov rdx, r8
    rdx = v4332;

    // 0x1424a1152: mov r10, r8
    r10 = v4558;

    // 0x1424a1166: sub r8, rdx
    r8 = v4579;

    // 0x1424a1170: imul r8, rax
    r8 = v4589;

    // 0x1424a1185: mov r14, rbx
    r14 = v4380;

    // 0x1424a118f: mov rcx, r14
    rcx = v4621;

    // 0x1424a1196: mov r12, r14
    r12 = v4621;

    // 0x1424a11bf: mov rdx, rax
    rdx = v4692;

    // 0x1424a11d0: mov r11, rbx
    r11 = v4380;

    // 0x1424a11da: mov rcx, r11
    rcx = v4709;

    // 0x1424a11e1: mov r14, r11
    r14 = v4709;

    // 0x1424a11eb: mov rcx, rdx
    rcx = v4694;

    // 0x1424a1208: mov rdx, r10
    rdx = v4566;

    // 0x1424a1222: mov rbx, rax
    rbx = v4815;

    // 0x1424a1239: mov rdi, r9
    rdi = v4523;

    // 0x1424a124d: mov r14, qword ptr [rbp - 0x10]
    r14 = v3057;

    // 0x1424a1251: mov r12, r14
    r12 = v4855;

    // 0x1424a1254: xor r12, rsi
    r12 = v4853;

    // 0x1424a125b: mov rcx, r12
    rcx = v4866;

    // 0x1424a1262: mov r11, r12
    r11 = v4866;

    // 0x1424a1279: mov rax, r14
    rax = v4855;

    // 0x1424a127c: xor rax, r13
    rax = v4902;

    // 0x1424a1283: mov rcx, rax
    rcx = v4913;

    // 0x1424a128a: mov r12, rax
    r12 = v4913;

    // 0x1424a12ac: mov rsi, r14
    rsi = v4855;

    // 0x1424a12af: xor rsi, rax
    rsi = v4964;

    // 0x1424a12b6: mov rcx, rsi
    rcx = v4975;

    // 0x1424a12bd: mov r13, rsi
    r13 = v4975;

    // 0x1424a12f8: mov rsi, r14
    rsi = v4855;

    // 0x1424a12fb: mov r9, r14
    r9 = v4855;

    // 0x1424a12fe: xor rsi, rax
    rsi = v5047;

    // 0x1424a1305: mov rcx, rsi
    rcx = v5060;

    // 0x1424a130c: mov r13, rsi
    r13 = v5060;

    // 0x1424a132f: mov r14, rdi
    r14 = v4841;

    // 0x1424a1335: sub rdx, rbx
    rdx = v4789;

    // 0x1424a134f: imul rdi, rcx
    rdi = v5137;

    // 0x1424a1363: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3492;

    // 0x1424a1367: mov rax, qword ptr [rax + rcx]
    rax = v2957;

    // 0x1424a137c: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3552;

    // 0x1424a1380: mov rax, qword ptr [rax + rcx]
    rax = v2957;

    // 0x1424a1395: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3623;

    // 0x1424a1399: mov rax, qword ptr [rax + rcx]
    rax = v2957;

    // 0x1424a13bd: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4192;

    // 0x1424a13d3: xor r9, rax
    r9 = v5259;

    // 0x1424a13da: mov rcx, r9
    rcx = v5268;

    // 0x1424a13e1: mov r15, r9
    r15 = v5268;

    // 0x1424a13eb: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3886;

    // 0x1424a13ef: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4207;

    // 0x1424a1424: lea rax, [rdi + r11]
    rax = v5158;

    // 0x1424a142f: mov rcx, rdx
    rcx = v5127;

    // 0x1424a144c: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3109;

    // 0x1424a1453: mov r15, rsi
    r15 = v5418;

    // 0x1424a1456: xor r15, rbx
    r15 = t5;

    // 0x1424a1459: imul r15, rbx
    r15 = t6;

    // 0x1424a145d: mov rcx, r15
    rcx = v5429;

    // 0x1424a1460: shr rcx, 0x3c
    rcx = t7;

    // 0x1424a1464: mov r9, r15
    r9 = v5429;

    // 0x1424a1467: shr r9, 0x20
    r9 = t8;

    // 0x1424a146b: shr r9, cl
    r9 = t9;

    // 0x1424a146e: xor r9, r15
    r9 = t10;

    // 0x1424a147b: mov r13, rsi
    r13 = v5418;

    // 0x1424a147e: xor r13, r12
    r13 = t11;

    // 0x1424a1481: imul r13, r12
    r13 = t12;

    // 0x1424a1485: mov rcx, r13
    rcx = v5476;

    // 0x1424a1488: shr rcx, 0x3c
    rcx = t13;

    // 0x1424a148c: mov r15, r13
    r15 = v5476;

    // 0x1424a148f: shr r15, 0x20
    r15 = t14;

    // 0x1424a1493: shr r15, cl
    r15 = t15;

    // 0x1424a1496: imul r9, rbx
    r9 = t16;

    // 0x1424a149a: xor r15, r13
    r15 = t17;

    // 0x1424a149d: imul r15, r12
    r15 = t18;

    // 0x1424a14a1: xor r15, r9
    r15 = t19;

    // 0x1424a14ae: mov r12, rsi
    r12 = v5418;

    // 0x1424a14b1: xor r12, rbx
    r12 = t20;

    // 0x1424a14b4: imul r12, rbx
    r12 = t21;

    // 0x1424a14b8: mov rcx, r12
    rcx = v5538;

    // 0x1424a14bb: shr rcx, 0x3c
    rcx = t22;

    // 0x1424a14bf: mov r13, r12
    r13 = v5538;

    // 0x1424a14c2: shr r13, 0x20
    r13 = t23;

    // 0x1424a14c6: shr r13, cl
    r13 = t24;

    // 0x1424a14d3: xor rcx, r15
    rcx = t25;

    // 0x1424a14d6: xor r13, r12
    r13 = t26;

    // 0x1424a14d9: imul r13, rbx
    r13 = t27;

    // 0x1424a14dd: xor r13, r9
    r13 = t28;

    // 0x1424a14ea: xor rbx, r13
    rbx = t29;

    // 0x1424a14f8: mov r12, qword ptr [rbp - 0x48]
    r12 = v3723;

    // 0x1424a1507: imul r10, rax
    r10 = v5408;

    // 0x1424a150b: or rbx, rcx
    rbx = t30;

    // 0x1424a150e: sete bl
    rbx = t31;

    // 0x1424a1511: and bl, r12b
    rbx = t32;

    // 0x1424a151e: mov r12, rsi
    r12 = v5418;

    // 0x1424a1521: xor r12, r15
    r12 = t33;

    // 0x1424a1524: imul r12, r15
    r12 = t34;

    // 0x1424a1528: mov rcx, r12
    rcx = v5671;

    // 0x1424a152b: shr rcx, 0x3c
    rcx = t35;

    // 0x1424a152f: mov r13, r12
    r13 = v5671;

    // 0x1424a1532: shr r13, 0x20
    r13 = t36;

    // 0x1424a1536: shr r13, cl
    r13 = t37;

    // 0x1424a1539: xor r13, r12
    r13 = t38;

    // 0x1424a153c: imul r13, r15
    r13 = t39;

    // 0x1424a1540: xor r13, r9
    r13 = t40;

    // 0x1424a1552: sete al
    rax = t41;

    // 0x1424a1555: mov r13, rax
    r13 = v5735;

    // 0x1424a1562: xor rsi, r15
    rsi = t42;

    // 0x1424a1565: imul rsi, r15
    rsi = t43;

    // 0x1424a1569: mov rcx, rsi
    rcx = v5748;

    // 0x1424a156c: shr rcx, 0x3c
    rcx = t44;

    // 0x1424a1570: mov rax, rsi
    rax = v5748;

    // 0x1424a1573: shr rax, 0x20
    rax = t45;

    // 0x1424a1577: shr rax, cl
    rax = t46;

    // 0x1424a157a: movzx ecx, bl
    rcx = t47;

    // 0x1424a157d: and r13d, ecx
    r13 = t48;

    // 0x1424a1580: xor rax, rsi
    rax = t49;

    // 0x1424a1583: imul rax, r15
    rax = t50;

    // 0x1424a1587: xor rax, r9
    rax = t51;

    // 0x1424a158e: add rdx, rax
    rdx = t52;

    // 0x1424a1591: sub rdx, rdi
    rdx = t53;

    // 0x1424a1594: sub rdx, r11
    rdx = v5826;

    // 0x1424a1597: sub rdx, r10
    rdx = t54;

    // 0x1424a15a4: add rcx, rdx
    rcx = t55;

    // 0x1424a15a7: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v2992;

    // 0x1424a15ae: mov r12, qword ptr [rbp - 0xf8]
    r12 = v4332;

    // 0x1424a15b5: lea rax, [r12 + rsi]
    rax = v5860;

    // 0x1424a15c0: add r8, qword ptr [rbp - 0xe8]
    r8 = v5877;

    // 0x1424a15e5: imul rcx, r13
    rcx = t56;

    // 0x1424a15e9: add rax, rcx
    rax = t57;

    // 0x1424a15ec: mov rdi, rax
    rdi = v5934;

    // 0x1424a1600: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3005;

    // 0x1424a1604: sub rdx, rax
    rdx = t58;

    // 0x1424a1611: add rcx, rdx
    rcx = t59;

    // 0x1424a1614: mov dl, byte ptr [rbp - 0x60]
    rdx = t60;

    // 0x1424a161b: or dl, r8b
    rdx = t61;

    // 0x1424a1624: or rdx, r13
    rdx = v5782;

    // 0x1424a1627: imul rdx, rcx
    rdx = t62;

    // 0x1424a1638: add rcx, rdx
    rcx = t63;

    // 0x1424a163b: mov rax, qword ptr [rbp - 0xa8]
    rax = v2673;

    // 0x1424a1653: mov rax, qword ptr [rbp - 0x10]
    rax = v3057;

    // 0x1424a1669: mov r15, rax
    r15 = v6059;

    // 0x1424a1677: mov r10, qword ptr [rbp - 0x28]
    r10 = v3135;

    // 0x1424a167e: imul rax, qword ptr [rbp - 0x70]
    rax = v6097;

    // 0x1424a1694: mov rax, qword ptr [rbp - 0x78]
    rax = v3148;

    // 0x1424a16bd: mov r13, qword ptr [rbp - 0x128]
    r13 = v4527;

    // 0x1424a16c4: imul rdx, r13
    rdx = v6164;

    // 0x1424a16e3: mov rax, qword ptr [rbp - 0xd0]
    rax = v2965;

    // 0x1424a16ed: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4558;

    // 0x1424a1704: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3150;

    // 0x1424a170b: sub rcx, r12
    rcx = v6258;

    // 0x1424a170e: imul rdx, r13
    rdx = v6248;

    // 0x1424a1740: mov r8, qword ptr [rbp - 0xb0]
    r8 = v5145;

    // 0x1424a174c: mov r12, qword ptr [rbp - 0x20]
    r12 = v3018;

    // 0x1424a1750: mov r14, qword ptr [rbp - 0x100]
    r14 = v5180;

    // 0x1424a175a: mov rsi, qword ptr [rbp - 0x90]
    rsi = v4740;

    // 0x1424a1761: mov rcx, rsi
    rcx = v6349;

    // 0x1424a1764: or rcx, qword ptr [rbp - 0x18]
    rcx = v5312;

    // 0x1424a176e: or rdx, rcx
    rdx = v6362;

    // 0x1424a1771: mov rax, rcx
    rax = v6353;

    // 0x1424a1774: or rax, r8
    rax = v6326;

    // 0x1424a1777: add r11, r15
    r11 = v6080;

    // 0x1424a178c: mov r11, qword ptr [rbp - 0x108]
    r11 = v5229;

    // 0x1424a1793: sub r8, r11
    r8 = v6408;

    // 0x1424a1796: imul r8, r13
    r8 = v6412;

    // 0x1424a179a: add r8, r11
    r8 = v6420;

    // 0x1424a17a0: mov rcx, rsi
    rcx = v6349;

    // 0x1424a17ab: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6207;

    // 0x1424a17ca: or rcx, r13
    rcx = v6172;

    // 0x1424a17d4: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5627;

    // 0x1424a17d8: or r13, rsi
    r13 = v6172;

    // 0x1424a17db: mov r10, qword ptr [rbp - 0xf0]
    r10 = v5782;

    // 0x1424a17e2: or r13, r10
    r13 = t64;

    // 0x1424a17e5: or r13, rax
    r13 = t65;

    // 0x1424a17e8: imul r12, r13
    r12 = t66;

    // 0x1424a17ec: add r12, r14
    r12 = t67;

    // 0x1424a17ef: mov r9, qword ptr [rbp - 0xa8]
    r9 = v2673;

    // 0x1424a17fa: mov r12, qword ptr [rbp - 0x158]
    r12 = v3031;

    // 0x1424a1801: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5214;

    // 0x1424a1805: sub r12, rcx
    r12 = t68;

    // 0x1424a1808: imul r12, r13
    r12 = t69;

    // 0x1424a180c: add r12, rcx
    r12 = t70;

    // 0x1424a1813: mov r12, qword ptr [rbp - 0x168]
    r12 = v3044;

    // 0x1424a181a: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3449;

    // 0x1424a1821: sub r12, rcx
    r12 = t71;

    // 0x1424a1824: imul r12, r13
    r12 = t72;

    // 0x1424a1828: add r12, rcx
    r12 = t73;

    // 0x1424a1847: imul r12, r13
    r12 = t74;

    // 0x1424a184b: add r12, qword ptr [rbp - 0x138]
    r12 = t75;

    // 0x1424a1859: mov r12, r9
    r12 = v6559;

    // 0x1424a185c: add r15, r11
    r15 = v6410;

    // 0x1424a185f: mov rcx, qword ptr [rbp - 0x68]
    rcx = v6061;

    // 0x1424a1863: mov r9, qword ptr [rbp - 0x78]
    r9 = v6393;

    // 0x1424a1867: add rcx, r9
    rcx = v6690;

    // 0x1424a186a: sub rbx, r9
    rbx = v6091;

    // 0x1424a186d: sub r15, r9
    r15 = v6680;

    // 0x1424a1874: add rcx, rax
    rcx = v6716;

    // 0x1424a1877: sub r15, rax
    r15 = v6708;

    // 0x1424a187a: sub rbx, rax
    rbx = v6700;

    // 0x1424a187d: mov r11, rsi
    r11 = v6522;

    // 0x1424a1884: add rcx, r15
    rcx = v6746;

    // 0x1424a1887: sub rbx, r15
    rbx = v6736;

    // 0x1424a188e: add rbx, rcx
    rbx = v6750;

    // 0x1424a1899: mov rax, qword ptr [rbp - 0x170]
    rax = v3070;

    // 0x1424a18a0: mov rcx, qword ptr [rbp - 0x110]
    rcx = v5197;

    // 0x1424a18a7: sub rax, rcx
    rax = t76;

    // 0x1424a18aa: imul rax, r13
    rax = t77;

    // 0x1424a18ae: add rax, rcx
    rax = t78;

    // 0x1424a18d4: mov r14, qword ptr [rbp - 0xd0]
    r14 = v2965;

    // 0x1424a18ec: mov rsi, r11
    rsi = v6744;

    // 0x1424a18ef: mov rbx, r11
    rbx = v6744;

    // 0x1424a18f2: or rsi, r10
    rsi = t79;

    // 0x1424a18f5: or rsi, rdx
    rsi = t80;

    // 0x1424a18f8: imul rax, rsi
    rax = t81;

    // 0x1424a18fc: add rdi, rax
    rdi = t82;

    // 0x1424a1918: mov r11, qword ptr [rbp - 0x188]
    r11 = v3083;

    // 0x1424a192f: imul rdi, rsi
    rdi = t83;

    // 0x1424a1940: add rsi, rdi
    rsi = t84;

    // 0x1424a194b: mov rax, qword ptr [rbp - 0x190]
    rax = v3096;

    // 0x1424a1952: mov rsi, qword ptr [rbp - 0x160]
    rsi = v3321;

    // 0x1424a1959: sub rax, rsi
    rax = t85;

    // 0x1424a195c: imul rax, r13
    rax = t86;

    // 0x1424a1960: add rax, rsi
    rax = t87;

    // 0x1424a196b: mov rax, qword ptr [rbp - 0xb8]
    rax = v3109;

    // 0x1424a1972: mov rsi, qword ptr [rbp - 0x150]
    rsi = v3385;

    // 0x1424a1979: sub rax, rsi
    rax = t88;

    // 0x1424a197c: imul rax, r13
    rax = t89;

    // 0x1424a1980: add rax, rsi
    rax = t90;

    // 0x1424a198b: mov rdi, qword ptr [rbp - 0x140]
    rdi = v3249;

    // 0x1424a1992: add rdi, qword ptr [rbp - 0x178]
    rdi = t91;

    // 0x1424a19a3: imul rax, qword ptr [rbp - 0xd8]
    rax = t92;

    // 0x1424a19ab: imul rdx, rdi
    rdx = v7027;

    // 0x1424a19af: mov rsi, qword ptr [rbp - 0x148]
    rsi = v3669;

    // 0x1424a19b6: sub rsi, rdx
    rsi = t93;

    // 0x1424a19b9: sub rdi, rdx
    rdi = t94;

    // 0x1424a19bc: add rax, rdx
    rax = t95;

    // 0x1424a19bf: imul rsi, rbx
    rsi = v7047;

    // 0x1424a19c3: sub rdi, rsi
    rdi = t96;

    // 0x1424a19c6: add rax, rsi
    rax = t97;

    // 0x1424a19c9: imul rdi, r10
    rdi = t98;

    // 0x1424a19cd: add rax, rdi
    rax = t99;

    // 0x1424a19e2: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v2992;

    // 0x1424a19ef: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6442;

    // 0x1424a19f3: add r8, rcx
    r8 = v6424;

    // 0x1424a19f6: sub rdx, rcx
    rdx = v7126;

    // 0x1424a1a06: mov r11, qword ptr [rbp - 0xb0]
    r11 = v5145;

    // 0x1424a1a0d: imul rsi, r11
    rsi = v7154;

    // 0x1424a1a11: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5341;

    // 0x1424a1a28: add rdx, qword ptr [rbp - 0x38]
    rdx = t100;

    // 0x1424a1a2f: sub rdx, rsi
    rdx = t101;

    // 0x1424a1a32: mov r9, qword ptr [rbp - 0x18]
    r9 = v5312;

    // 0x1424a1a3a: add r8, rdi
    r8 = v7204;

    // 0x1424a1a3d: sub rdx, rdi
    rdx = v7212;

    // 0x1424a1a4a: add rsi, rdx
    rsi = t102;

    // 0x1424a1a4d: imul rsi, r10
    rsi = t103;

    // 0x1424a1a51: add rsi, r8
    rsi = t104;

    // 0x1424a1a5c: mov rdx, qword ptr [rbp - 0x60]
    rdx = v6174;

    // 0x1424a1a71: add rcx, qword ptr [rbp - 0x10]
    rcx = v7287;

    // 0x1424a1a7d: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5864;

    // 0x1424a1a88: mov rdx, rcx
    rdx = v7324;

    // 0x1424a1a98: add rcx, qword ptr [rbp - 0x88]
    rcx = v7336;

    // 0x1424a1aa7: add rax, qword ptr [rbp - 0x20]
    rax = v7118;

    // 0x1424a1abd: mov r8, qword ptr [rbp - 0x90]
    r8 = v6504;

    // 0x1424a1ac4: imul rax, r8
    rax = v7382;

    // 0x1424a1ac8: mov rsi, r9
    rsi = v7220;

    // 0x1424a1acb: or rsi, r11
    rsi = v7162;

    // 0x1424a1ad8: imul r8, rcx
    r8 = v7399;

    // 0x1424a1aea: imul rdx, rsi
    rdx = v7407;

    // 0x1424a1afe: imul rsi, rbx
    rsi = v7423;

    // 0x1424a1b08: imul r8, r10
    r8 = t105;

    // 0x1424a1b15: add rax, r8
    rax = t106;

    // 0x1424a1b22: add rcx, rax
    rcx = t107;

    // 0x1424a1b25: add rcx, qword ptr [rbp - 0x48]
    rcx = t108;

    // 0x1424a1b30: pop rbp
    rbp = v2057;

    // 0x14048ba0a: mov rsp, r12
    rsp = v6678;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6025;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6551;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6588;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6623;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6770;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6805;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v6874;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v6936;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6971;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7006;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7095;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1400cc7f8: mov eax, ecx
    rax = t109;

    // 0x1400cc804: mov r9, rdx
    r9 = v7587;

    // 0x1400cc807: imul r9, r8
    r9 = t110;

    // 0x1400cc80b: mov rdi, r9
    rdi = v7648;

    // 0x1400cc80e: shr rdi, 0x20
    rdi = t111;

    // 0x1400cc812: mov rcx, r9
    rcx = v7648;

    // 0x1400cc815: shr rcx, 0x3c
    rcx = t112;

    // 0x1400cc819: shr rdi, cl
    rdi = t113;

    // 0x1400cc81c: xor rdi, r9
    rdi = t114;

    // 0x1400cc81f: imul rdi, r8
    rdi = t115;

    // 0x1400cc823: xor rdi, rdx
    rdi = t116;

    // 0x1400cc826: mov eax, eax
    rax = t109;

    // 0x1400cc832: imul rcx, rdi
    rcx = t117;

    // 0x1400cc840: xor r8, rcx
    r8 = t118;

    // 0x1400cc843: imul r8, rax
    r8 = t119;

    // 0x1400cc847: lea rsi, [rsp + 0x20]
    rsi = 0x7fff001fefe0;

    // 0x1400cc859: imul rax, rdi
    rax = t120;

    // 0x1400cc864: neg rax
    rax = t121;

    // 0x1400cc875: imul rax, rdi
    rax = t122;

    // 0x1400cc880: neg rax
    rax = t123;

    // 0x1400cc883: mov rax, qword ptr [r8 + rax]
    rax = 0x0;

    // 0x1400cc891: imul r9, rdi
    r9 = t124;

    // 0x1400cc89f: xor r8, rdx
    r8 = t125;

    // 0x1400cc8a2: xor r8, r9
    r8 = t126;

    // 0x1400cc8af: and r9, rcx
    r9 = 0x0;

    // 0x1400cc8b2: shr rcx, 0x30
    rcx = 0x0;

    // 0x1400cc8c0: imul rdx, rdi
    rdx = t127;

    // 0x1400cc8cb: sub r10, rdx
    r10 = t128;

    // 0x1400cc8ce: mov rdx, rax
    rdx = v7763;

    // 0x1400cc8d1: call r10
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t129;
    *(uint8_t*)0x7fff001fee4e = t130;
    *(uint8_t*)0x7fff001fee4d = t131;
    *(uint8_t*)0x7fff001fee4c = t132;
    *(uint8_t*)0x7fff001fee4b = t133;
    *(uint8_t*)0x7fff001fee4a = t134;
    *(uint8_t*)0x7fff001fee49 = t135;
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
    *(uint8_t*)0x7fff001fee77 = t136;
    *(uint8_t*)0x7fff001fee76 = t137;
    *(uint8_t*)0x7fff001fee75 = t138;
    *(uint8_t*)0x7fff001fee74 = t139;
    *(uint8_t*)0x7fff001fee73 = t140;
    *(uint8_t*)0x7fff001fee72 = t141;
    *(uint8_t*)0x7fff001fee71 = t142;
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
    *(uint8_t*)0x7fff001fee97 = t143;
    *(uint8_t*)0x7fff001fee96 = t144;
    *(uint8_t*)0x7fff001fee95 = t145;
    *(uint8_t*)0x7fff001fee94 = t146;
    *(uint8_t*)0x7fff001fee93 = t147;
    *(uint8_t*)0x7fff001fee92 = t148;
    *(uint8_t*)0x7fff001fee91 = t149;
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
    *(uint8_t*)0x7fff001feecf = t150;
    *(uint8_t*)0x7fff001feece = t151;
    *(uint8_t*)0x7fff001feecd = t152;
    *(uint8_t*)0x7fff001feecc = t153;
    *(uint8_t*)0x7fff001feecb = t154;
    *(uint8_t*)0x7fff001feeca = t155;
    *(uint8_t*)0x7fff001feec9 = t156;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t157;
    *(uint8_t*)0x7fff001fee26 = t158;
    *(uint8_t*)0x7fff001fee25 = t159;
    *(uint8_t*)0x7fff001fee24 = t160;
    *(uint8_t*)0x7fff001fee23 = t161;
    *(uint8_t*)0x7fff001fee22 = t162;
    *(uint8_t*)0x7fff001fee21 = t163;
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
    *(uint8_t*)0x7fff001fef2f = t164;
    *(uint8_t*)0x7fff001fef2e = t165;
    *(uint8_t*)0x7fff001fef2d = t166;
    *(uint8_t*)0x7fff001fef2c = t167;
    *(uint8_t*)0x7fff001fef2b = t168;
    *(uint8_t*)0x7fff001fef2a = t169;
    *(uint8_t*)0x7fff001fef29 = t170;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t171;
    *(uint8_t*)0x7fff001fef3e = t172;
    *(uint8_t*)0x7fff001fef3d = t173;
    *(uint8_t*)0x7fff001fef3c = t174;
    *(uint8_t*)0x7fff001fef3b = t175;
    *(uint8_t*)0x7fff001fef3a = t176;
    *(uint8_t*)0x7fff001fef39 = t177;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t178;
    *(uint8_t*)0x7fff001fef46 = t179;
    *(uint8_t*)0x7fff001fef45 = t180;
    *(uint8_t*)0x7fff001fef44 = t181;
    *(uint8_t*)0x7fff001fef43 = t182;
    *(uint8_t*)0x7fff001fef42 = t183;
    *(uint8_t*)0x7fff001fef41 = t184;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t185;
    *(uint8_t*)0x7fff001fef66 = t186;
    *(uint8_t*)0x7fff001fef65 = t187;
    *(uint8_t*)0x7fff001fef64 = t188;
    *(uint8_t*)0x7fff001fef63 = t189;
    *(uint8_t*)0x7fff001fef62 = t190;
    *(uint8_t*)0x7fff001fef61 = t191;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t192;
    *(uint8_t*)0x7fff001fef96 = t193;
    *(uint8_t*)0x7fff001fef95 = t194;
    *(uint8_t*)0x7fff001fef94 = t195;
    *(uint8_t*)0x7fff001fef93 = t196;
    *(uint8_t*)0x7fff001fef92 = t197;
    *(uint8_t*)0x7fff001fef91 = t198;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t199;
    *(uint8_t*)0x7fff001fef9e = t200;
    *(uint8_t*)0x7fff001fef9d = t201;
    *(uint8_t*)0x7fff001fef9c = t202;
    *(uint8_t*)0x7fff001fef9b = t203;
    *(uint8_t*)0x7fff001fef9a = t204;
    *(uint8_t*)0x7fff001fef99 = t205;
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
    *(uint8_t*)0x7fff001fefb7 = t206;
    *(uint8_t*)0x7fff001fefb6 = t207;
    *(uint8_t*)0x7fff001fefb5 = t208;
    *(uint8_t*)0x7fff001fefb4 = t209;
    *(uint8_t*)0x7fff001fefb3 = t210;
    *(uint8_t*)0x7fff001fefb2 = t211;
    *(uint8_t*)0x7fff001fefb1 = t212;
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

    // 0x140390eba: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400ec6f9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400ec707: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1400ec719: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x1400ec72b: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x1400ec740: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x1424a0b18: push rbp
    *(uint8_t*)0x7fff001fee37 = t185;
    *(uint8_t*)0x7fff001fee36 = t186;
    *(uint8_t*)0x7fff001fee35 = t187;
    *(uint8_t*)0x7fff001fee34 = t188;
    *(uint8_t*)0x7fff001fee33 = t189;
    *(uint8_t*)0x7fff001fee32 = t190;
    *(uint8_t*)0x7fff001fee31 = t191;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1424a0b41: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xf0;
    *(uint64_t*)0x7fff001fed68 = v2831;

    // 0x1424a0b5f: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x89ff43de01a6f2e7;

    // 0x1424a0b79: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x89ff43de01a6f2e8;

    // 0x1424a0bee: mov qword ptr [rbp - 0x180], r11
    *(uint8_t*)0x7fff001fecb7 = 0xc4;
    *(uint8_t*)0x7fff001fecb6 = 0xe5;
    *(uint8_t*)0x7fff001fecb5 = 0xd;
    *(uint8_t*)0x7fff001fecb4 = 0x83;
    *(uint8_t*)0x7fff001fecb3 = 0xa1;
    *(uint8_t*)0x7fff001fecb2 = 0x47;
    *(uint8_t*)0x7fff001fecb1 = 0x56;
    *(uint64_t*)0x7fff001fecb0 = v2973;

    // 0x1424a0bf9: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0xab;
    *(uint8_t*)0x7fff001fed76 = 0xe4;
    *(uint8_t*)0x7fff001fed75 = 0x2f;
    *(uint8_t*)0x7fff001fed74 = 0x51;
    *(uint8_t*)0x7fff001fed73 = 0x31;
    *(uint8_t*)0x7fff001fed72 = 0xc1;
    *(uint8_t*)0x7fff001fed71 = 0x25;
    *(uint64_t*)0x7fff001fed70 = v2992;

    // 0x1424a0c05: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t213;
    *(uint8_t*)0x7fff001fedce = t214;
    *(uint8_t*)0x7fff001fedcd = t215;
    *(uint8_t*)0x7fff001fedcc = t216;
    *(uint8_t*)0x7fff001fedcb = t217;
    *(uint8_t*)0x7fff001fedca = t218;
    *(uint8_t*)0x7fff001fedc9 = t219;
    *(uint64_t*)0x7fff001fedc8 = v3005;

    // 0x1424a0c0e: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v3018;

    // 0x1424a0c17: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = t220;
    *(uint8_t*)0x7fff001fecde = t221;
    *(uint8_t*)0x7fff001fecdd = t222;
    *(uint8_t*)0x7fff001fecdc = t223;
    *(uint8_t*)0x7fff001fecdb = t224;
    *(uint8_t*)0x7fff001fecda = t225;
    *(uint8_t*)0x7fff001fecd9 = t226;
    *(uint64_t*)0x7fff001fecd8 = v3031;

    // 0x1424a0c26: mov qword ptr [rbp - 0x168], r8
    *(uint8_t*)0x7fff001feccf = t227;
    *(uint8_t*)0x7fff001fecce = t228;
    *(uint8_t*)0x7fff001feccd = t229;
    *(uint8_t*)0x7fff001feccc = t230;
    *(uint8_t*)0x7fff001feccb = t231;
    *(uint8_t*)0x7fff001fecca = t232;
    *(uint8_t*)0x7fff001fecc9 = t233;
    *(uint64_t*)0x7fff001fecc8 = v3044;

    // 0x1424a0c35: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3057;

    // 0x1424a0c41: mov qword ptr [rbp - 0x170], r8
    *(uint8_t*)0x7fff001fecc7 = t234;
    *(uint8_t*)0x7fff001fecc6 = t235;
    *(uint8_t*)0x7fff001fecc5 = t236;
    *(uint8_t*)0x7fff001fecc4 = t237;
    *(uint8_t*)0x7fff001fecc3 = t238;
    *(uint8_t*)0x7fff001fecc2 = t239;
    *(uint8_t*)0x7fff001fecc1 = t240;
    *(uint64_t*)0x7fff001fecc0 = v3070;

    // 0x1424a0c50: mov qword ptr [rbp - 0x188], r8
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v3083;

    // 0x1424a0c5f: mov qword ptr [rbp - 0x190], r8
    *(uint8_t*)0x7fff001feca7 = t241;
    *(uint8_t*)0x7fff001feca6 = t242;
    *(uint8_t*)0x7fff001feca5 = t243;
    *(uint8_t*)0x7fff001feca4 = t244;
    *(uint8_t*)0x7fff001feca3 = t245;
    *(uint8_t*)0x7fff001feca2 = t246;
    *(uint8_t*)0x7fff001feca1 = t247;
    *(uint64_t*)0x7fff001feca0 = v3096;

    // 0x1424a0c6e: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t248;
    *(uint8_t*)0x7fff001fed7e = t249;
    *(uint8_t*)0x7fff001fed7d = t250;
    *(uint8_t*)0x7fff001fed7c = t251;
    *(uint8_t*)0x7fff001fed7b = t252;
    *(uint8_t*)0x7fff001fed7a = t253;
    *(uint8_t*)0x7fff001fed79 = t254;
    *(uint64_t*)0x7fff001fed78 = v3109;

    // 0x1424a0c7d: mov qword ptr [rbp - 0x178], r11
    *(uint8_t*)0x7fff001fecbf = t255;
    *(uint8_t*)0x7fff001fecbe = t256;
    *(uint8_t*)0x7fff001fecbd = t257;
    *(uint8_t*)0x7fff001fecbc = t258;
    *(uint8_t*)0x7fff001fecbb = t259;
    *(uint8_t*)0x7fff001fecba = t260;
    *(uint8_t*)0x7fff001fecb9 = t261;
    *(uint64_t*)0x7fff001fecb8 = v3122;

    // 0x1424a0c8c: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3135;

    // 0x1424a0ca0: mov qword ptr [rbp - 0x80], rbx
    *(uint64_t*)0x7fff001fedb0 = v3150;

    // 0x1424a0cb6: mov qword ptr [r8 + rsi], rdi
    *(uint8_t*)0x7fff001fed9f = 0x49;
    *(uint8_t*)0x7fff001fed9e = 0x44;
    *(uint8_t*)0x7fff001fed9d = 0xbf;
    *(uint8_t*)0x7fff001fed9c = 0xc0;
    *(uint8_t*)0x7fff001fed9b = 0x8d;
    *(uint8_t*)0x7fff001fed9a = 0x71;
    *(uint8_t*)0x7fff001fed99 = 0xd0;
    *(uint64_t*)0x7fff001fed98 = v2957;

    // 0x1424a0cc0: mov qword ptr [rbp - 0x70], rbx
    *(uint64_t*)0x7fff001fedc0 = v3185;

    // 0x1424a0cc7: mov qword ptr [rbp - 0x78], r15
    *(uint64_t*)0x7fff001fedb8 = v3148;

    // 0x1424a0cd2: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = t262;
    *(uint8_t*)0x7fff001fed5e = t263;
    *(uint8_t*)0x7fff001fed5d = t264;
    *(uint8_t*)0x7fff001fed5c = t265;
    *(uint8_t*)0x7fff001fed5b = t266;
    *(uint8_t*)0x7fff001fed5a = t267;
    *(uint8_t*)0x7fff001fed59 = t268;
    *(uint64_t*)0x7fff001fed58 = v3224;

    // 0x1424a0cf1: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = t269;
    *(uint8_t*)0x7fff001fecf6 = t270;
    *(uint8_t*)0x7fff001fecf5 = t271;
    *(uint8_t*)0x7fff001fecf4 = t272;
    *(uint8_t*)0x7fff001fecf3 = t273;
    *(uint8_t*)0x7fff001fecf2 = t274;
    *(uint8_t*)0x7fff001fecf1 = t275;
    *(uint64_t*)0x7fff001fecf0 = v3249;

    // 0x1424a0d30: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0x49;
    *(uint8_t*)0x7fff001fecd6 = 0x44;
    *(uint8_t*)0x7fff001fecd5 = 0xbf;
    *(uint8_t*)0x7fff001fecd4 = 0xc0;
    *(uint8_t*)0x7fff001fecd3 = 0x8d;
    *(uint8_t*)0x7fff001fecd2 = 0x71;
    *(uint8_t*)0x7fff001fecd1 = 0xd0;
    *(uint64_t*)0x7fff001fecd0 = v3321;

    // 0x1424a0d6f: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x49;
    *(uint8_t*)0x7fff001fece6 = 0x44;
    *(uint8_t*)0x7fff001fece5 = 0xbf;
    *(uint8_t*)0x7fff001fece4 = 0xc0;
    *(uint8_t*)0x7fff001fece3 = 0x8d;
    *(uint8_t*)0x7fff001fece2 = 0x71;
    *(uint8_t*)0x7fff001fece1 = 0xd0;
    *(uint64_t*)0x7fff001fece0 = v3385;

    // 0x1424a0dd8: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v3492;

    // 0x1424a0e06: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v3552;

    // 0x1424a0e31: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = 0x70;
    *(uint8_t*)0x7fff001fecfe = 0xf;
    *(uint8_t*)0x7fff001fecfd = 0xad;
    *(uint8_t*)0x7fff001fecfc = 0x84;
    *(uint8_t*)0x7fff001fecfb = 0xc5;
    *(uint8_t*)0x7fff001fecfa = 0xfa;
    *(uint8_t*)0x7fff001fecf9 = 0x70;
    *(uint64_t*)0x7fff001fecf8 = v2837;

    // 0x1424a0e3b: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v3623;

    // 0x1424a0e5f: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t276;
    *(uint8_t*)0x7fff001fecee = t277;
    *(uint8_t*)0x7fff001feced = t278;
    *(uint8_t*)0x7fff001fecec = t279;
    *(uint8_t*)0x7fff001feceb = t280;
    *(uint8_t*)0x7fff001fecea = t281;
    *(uint8_t*)0x7fff001fece9 = t282;
    *(uint64_t*)0x7fff001fece8 = v3669;

    // 0x1424a0e74: cmp rax, rdx
    *(bytes<0>*)<sym> = 0x3c34756ca349690d;

    // 0x1424a0e87: cmp rax, rdx
    *(bytes<0>*)<sym> = 0x3c34756ca349690e;

    // 0x1424a0e9a: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x3d;
    *(uint64_t*)0x7fff001fed60 = v2965;

    // 0x1424a0ed4: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0xf4;
    *(uint8_t*)0x7fff001fed96 = 0xf7;
    *(uint8_t*)0x7fff001fed95 = 0xe8;
    *(uint8_t*)0x7fff001fed94 = 0x67;
    *(uint8_t*)0x7fff001fed93 = 0x9;
    *(uint8_t*)0x7fff001fed92 = 0x2b;
    *(uint8_t*)0x7fff001fed91 = 0x6c;
    *(uint64_t*)0x7fff001fed90 = v2871;

    // 0x1424a0f1c: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3886;

    // 0x1424a0fd1: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0x49;
    *(uint8_t*)0x7fff001fed06 = 0x44;
    *(uint8_t*)0x7fff001fed05 = 0xbf;
    *(uint8_t*)0x7fff001fed04 = 0xc0;
    *(uint8_t*)0x7fff001fed03 = 0x8d;
    *(uint8_t*)0x7fff001fed02 = 0x71;
    *(uint8_t*)0x7fff001fed01 = 0xd0;
    *(uint64_t*)0x7fff001fed00 = v3449;

    // 0x1424a1015: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v3723;

    // 0x1424a101d: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v4192;

    // 0x1424a1025: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4207;

    // 0x1424a104d: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x1424a1072: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xc167717b3a3b4924;

    // 0x1424a113e: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4527;

    // 0x1424a1148: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4332;

    // 0x1424a1155: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4558;

    // 0x1424a11b9: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xec6193b7eeab3300;

    // 0x1424a11f0: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v4740;

    // 0x1424a1201: mov qword ptr [rbp - 0x120], r14
    *(uint8_t*)0x7fff001fed17 = 0xe7;
    *(uint8_t*)0x7fff001fed16 = 0x34;
    *(uint8_t*)0x7fff001fed15 = 0xeb;
    *(uint8_t*)0x7fff001fed14 = 0xb1;
    *(uint8_t*)0x7fff001fed13 = 0xfe;
    *(uint8_t*)0x7fff001fed12 = 0xf3;
    *(uint8_t*)0x7fff001fed11 = 0xd;
    *(uint64_t*)0x7fff001fed10 = v4769;

    // 0x1424a1225: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4815;

    // 0x1424a123c: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x5bf3800308dcea78;

    // 0x1424a1348: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5145;

    // 0x1424a136b: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x49;
    *(uint8_t*)0x7fff001fed36 = 0x44;
    *(uint8_t*)0x7fff001fed35 = 0xbf;
    *(uint8_t*)0x7fff001fed34 = 0xc0;
    *(uint8_t*)0x7fff001fed33 = 0x8d;
    *(uint8_t*)0x7fff001fed32 = 0x71;
    *(uint8_t*)0x7fff001fed31 = 0xd0;
    *(uint64_t*)0x7fff001fed30 = v5180;

    // 0x1424a1384: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x49;
    *(uint8_t*)0x7fff001fed26 = 0x44;
    *(uint8_t*)0x7fff001fed25 = 0xbf;
    *(uint8_t*)0x7fff001fed24 = 0xc0;
    *(uint8_t*)0x7fff001fed23 = 0x8d;
    *(uint8_t*)0x7fff001fed22 = 0x71;
    *(uint8_t*)0x7fff001fed21 = 0xd0;
    *(uint64_t*)0x7fff001fed20 = v5197;

    // 0x1424a139d: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x49;
    *(uint8_t*)0x7fff001fede6 = 0x44;
    *(uint8_t*)0x7fff001fede5 = 0xbf;
    *(uint8_t*)0x7fff001fede4 = 0xc0;
    *(uint8_t*)0x7fff001fede3 = 0x8d;
    *(uint8_t*)0x7fff001fede2 = 0x71;
    *(uint8_t*)0x7fff001fede1 = 0xd0;
    *(uint64_t*)0x7fff001fede0 = v5214;

    // 0x1424a13af: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5229;

    // 0x1424a13c1: mov qword ptr [rcx + rbx], rax
    *(uint8_t*)0x600000000407 = 0x0;
    *(uint8_t*)0x600000000406 = 0x0;
    *(uint8_t*)0x600000000405 = 0x0;
    *(uint8_t*)0x600000000404 = 0x0;
    *(uint8_t*)0x600000000403 = 0x0;
    *(uint8_t*)0x600000000402 = 0x0;
    *(uint8_t*)0x600000000401 = 0x0;
    *(uint64_t*)0x600000000400 = v5229;

    // 0x1424a13f3: mov qword ptr [rsi + rbx], rcx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0xc;
    *(uint8_t*)0x7fff001ff009 = 0xc7;
    *(uint64_t*)0x7fff001ff008 = v5297;

    // 0x1424a13fa: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5312;

    // 0x1424a1408: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = 0x6;
    *(uint8_t*)0x7fff001fedde = 0x39;
    *(uint8_t*)0x7fff001feddd = 0x8;
    *(uint8_t*)0x7fff001feddc = 0x1e;
    *(uint8_t*)0x7fff001feddb = 0xd3;
    *(uint8_t*)0x7fff001fedda = 0x53;
    *(uint8_t*)0x7fff001fedd9 = 0xc1;
    *(uint64_t*)0x7fff001fedd8 = v5341;

    // 0x1424a1428: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x93;
    *(uint8_t*)0x7fff001fed56 = 0x53;
    *(uint8_t*)0x7fff001fed55 = 0x9b;
    *(uint8_t*)0x7fff001fed54 = 0xf;
    *(uint8_t*)0x7fff001fed53 = 0xa5;
    *(uint8_t*)0x7fff001fed52 = 0x8c;
    *(uint8_t*)0x7fff001fed51 = 0x65;
    *(uint64_t*)0x7fff001fed50 = v5383;

    // 0x1424a14f2: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x40;

    // 0x1424a1503: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5627;

    // 0x1424a154f: cmp r13, rcx
    *(bytes<0>*)<sym> = t283;

    // 0x1424a157a: movzx ecx, bl
    *(bytes<0>*)<sym> = t284;
    *(bytes<0>*)<sym> = t285;

    // 0x1424a157d: and r13d, ecx
    *(bytes<0>*)<sym> = t286;

    // 0x1424a158a: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t287;
    *(uint8_t*)0x7fff001fedfe = t288;
    *(uint8_t*)0x7fff001fedfd = t289;
    *(uint8_t*)0x7fff001fedfc = t290;
    *(uint8_t*)0x7fff001fedfb = t291;
    *(uint8_t*)0x7fff001fedfa = t292;
    *(uint8_t*)0x7fff001fedf9 = t293;
    *(uint64_t*)0x7fff001fedf8 = v5800;

    // 0x1424a15b9: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0xab;
    *(uint8_t*)0x7fff001fedf6 = 0xe4;
    *(uint8_t*)0x7fff001fedf5 = 0x2f;
    *(uint8_t*)0x7fff001fedf4 = 0x51;
    *(uint8_t*)0x7fff001fedf3 = 0x31;
    *(uint8_t*)0x7fff001fedf2 = 0xc1;
    *(uint8_t*)0x7fff001fedf1 = 0x25;
    *(uint64_t*)0x7fff001fedf0 = v5864;

    // 0x1424a15de: mov qword ptr [rbp - 0xf0], r13
    *(uint8_t*)0x7fff001fed47 = t294;
    *(uint8_t*)0x7fff001fed46 = t295;
    *(uint8_t*)0x7fff001fed45 = t296;
    *(uint8_t*)0x7fff001fed44 = t297;
    *(uint8_t*)0x7fff001fed43 = t298;
    *(uint8_t*)0x7fff001fed42 = t299;
    *(uint8_t*)0x7fff001fed41 = t300;
    *(uint64_t*)0x7fff001fed40 = v5782;

    // 0x1424a15ef: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t301;
    *(uint8_t*)0x7fff001fedee = t302;
    *(uint8_t*)0x7fff001feded = t303;
    *(uint8_t*)0x7fff001fedec = t304;
    *(uint8_t*)0x7fff001fedeb = t305;
    *(uint8_t*)0x7fff001fedea = t306;
    *(uint8_t*)0x7fff001fede9 = t307;
    *(uint64_t*)0x7fff001fede8 = v5934;

    // 0x1424a1642: mov qword ptr [rax], rdi
    *(uint8_t*)0x7fff001fee47 = t308;
    *(uint8_t*)0x7fff001fee46 = t309;
    *(uint8_t*)0x7fff001fee45 = t310;
    *(uint8_t*)0x7fff001fee44 = t311;
    *(uint8_t*)0x7fff001fee43 = t312;
    *(uint8_t*)0x7fff001fee42 = t313;
    *(uint8_t*)0x7fff001fee41 = t314;
    *(uint64_t*)0x7fff001fee40 = v5942;

    // 0x1424a1645: mov qword ptr [rax + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t315;
    *(uint8_t*)0x7fff001fee4e = t316;
    *(uint8_t*)0x7fff001fee4d = t317;
    *(uint8_t*)0x7fff001fee4c = t318;
    *(uint8_t*)0x7fff001fee4b = t319;
    *(uint8_t*)0x7fff001fee4a = t320;
    *(uint8_t*)0x7fff001fee49 = t321;
    *(uint64_t*)0x7fff001fee48 = v6025;

    // 0x1424a165b: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6061;

    // 0x1424a1698: add qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t322;
    *(uint8_t*)0x7fff001fed5e = t323;
    *(uint8_t*)0x7fff001fed5d = t324;
    *(uint8_t*)0x7fff001fed5c = t325;
    *(uint8_t*)0x7fff001fed5b = t326;
    *(uint8_t*)0x7fff001fed5a = t327;
    *(uint8_t*)0x7fff001fed59 = t328;
    *(uint64_t*)0x7fff001fed58 = t329;

    // 0x1424a16ac: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0xfe;
    *(uint8_t*)0x7fff001fedc6 = 0xf;
    *(uint8_t*)0x7fff001fedc5 = 0x5d;
    *(uint8_t*)0x7fff001fedc4 = 0x3f;
    *(uint8_t*)0x7fff001fedc3 = 0x4e;
    *(uint8_t*)0x7fff001fedc2 = 0x4d;
    *(uint8_t*)0x7fff001fedc1 = 0x8e;
    *(uint64_t*)0x7fff001fedc0 = v6144;

    // 0x1424a16c8: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x31;
    *(uint8_t*)0x7fff001fedd6 = 0xac;
    *(uint8_t*)0x7fff001fedd5 = 0x24;
    *(uint8_t*)0x7fff001fedd4 = 0x5;
    *(uint8_t*)0x7fff001fedd3 = 0xa1;
    *(uint8_t*)0x7fff001fedd2 = 0x83;
    *(uint8_t*)0x7fff001fedd1 = 0x48;
    *(uint64_t*)0x7fff001fedd0 = v6174;

    // 0x1424a16df: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6207;

    // 0x1424a1712: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x5;
    *(uint8_t*)0x7fff001fedb6 = 0x1e;
    *(uint8_t*)0x7fff001fedb5 = 0xbe;
    *(uint8_t*)0x7fff001fedb4 = 0x27;
    *(uint8_t*)0x7fff001fedb3 = 0xee;
    *(uint8_t*)0x7fff001fedb2 = 0x51;
    *(uint8_t*)0x7fff001fedb1 = 0x8b;
    *(uint64_t*)0x7fff001fedb0 = v6274;

    // 0x1424a177e: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6393;

    // 0x1424a17a7: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6442;

    // 0x1424a17b3: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6459;

    // 0x1424a17bb: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6474;

    // 0x1424a17c6: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6489;

    // 0x1424a17cd: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6504;

    // 0x1424a17f6: mov qword ptr [r9 + 0x48], r12
    *(uint8_t*)0x7fff001fee8f = t330;
    *(uint8_t*)0x7fff001fee8e = t331;
    *(uint8_t*)0x7fff001fee8d = t332;
    *(uint8_t*)0x7fff001fee8c = t333;
    *(uint8_t*)0x7fff001fee8b = t334;
    *(uint8_t*)0x7fff001fee8a = t335;
    *(uint8_t*)0x7fff001fee89 = t336;
    *(uint64_t*)0x7fff001fee88 = v6551;

    // 0x1424a180f: mov qword ptr [r9 + 0x50], r12
    *(uint8_t*)0x7fff001fee97 = t337;
    *(uint8_t*)0x7fff001fee96 = t338;
    *(uint8_t*)0x7fff001fee95 = t339;
    *(uint8_t*)0x7fff001fee94 = t340;
    *(uint8_t*)0x7fff001fee93 = t341;
    *(uint8_t*)0x7fff001fee92 = t342;
    *(uint8_t*)0x7fff001fee91 = t343;
    *(uint64_t*)0x7fff001fee90 = v6588;

    // 0x1424a182b: mov qword ptr [r9 + 0x88], r12
    *(uint8_t*)0x7fff001feecf = t344;
    *(uint8_t*)0x7fff001feece = t345;
    *(uint8_t*)0x7fff001feecd = t346;
    *(uint8_t*)0x7fff001feecc = t347;
    *(uint8_t*)0x7fff001feecb = t348;
    *(uint8_t*)0x7fff001feeca = t349;
    *(uint8_t*)0x7fff001feec9 = t350;
    *(uint64_t*)0x7fff001feec8 = v6623;

    // 0x1424a1852: mov qword ptr [r9 + 0xa8], r12
    *(uint8_t*)0x7fff001feeef = t351;
    *(uint8_t*)0x7fff001feeee = t352;
    *(uint8_t*)0x7fff001feeed = t353;
    *(uint8_t*)0x7fff001feeec = t354;
    *(uint8_t*)0x7fff001feeeb = t355;
    *(uint8_t*)0x7fff001feeea = t356;
    *(uint8_t*)0x7fff001feee9 = t357;
    *(uint64_t*)0x7fff001feee8 = v6659;

    // 0x1424a1891: mov qword ptr [r12 + 0xf0], rbx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6770;

    // 0x1424a18b1: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t358;
    *(uint8_t*)0x7fff001fef3e = t359;
    *(uint8_t*)0x7fff001fef3d = t360;
    *(uint8_t*)0x7fff001fef3c = t361;
    *(uint8_t*)0x7fff001fef3b = t362;
    *(uint8_t*)0x7fff001fef3a = t363;
    *(uint8_t*)0x7fff001fef39 = t364;
    *(uint64_t*)0x7fff001fef38 = v6805;

    // 0x1424a18ff: mov qword ptr [r12 + 0x108], rdi
    *(uint8_t*)0x7fff001fef4f = t365;
    *(uint8_t*)0x7fff001fef4e = t366;
    *(uint8_t*)0x7fff001fef4d = t367;
    *(uint8_t*)0x7fff001fef4c = t368;
    *(uint8_t*)0x7fff001fef4b = t369;
    *(uint8_t*)0x7fff001fef4a = t370;
    *(uint8_t*)0x7fff001fef49 = t371;
    *(uint64_t*)0x7fff001fef48 = v6874;

    // 0x1424a1943: mov qword ptr [r12 + 0x128], rsi
    *(uint8_t*)0x7fff001fef6f = t372;
    *(uint8_t*)0x7fff001fef6e = t373;
    *(uint8_t*)0x7fff001fef6d = t374;
    *(uint8_t*)0x7fff001fef6c = t375;
    *(uint8_t*)0x7fff001fef6b = t376;
    *(uint8_t*)0x7fff001fef6a = t377;
    *(uint8_t*)0x7fff001fef69 = t378;
    *(uint64_t*)0x7fff001fef68 = v6936;

    // 0x1424a1963: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t379;
    *(uint8_t*)0x7fff001fef96 = t380;
    *(uint8_t*)0x7fff001fef95 = t381;
    *(uint8_t*)0x7fff001fef94 = t382;
    *(uint8_t*)0x7fff001fef93 = t383;
    *(uint8_t*)0x7fff001fef92 = t384;
    *(uint8_t*)0x7fff001fef91 = t385;
    *(uint64_t*)0x7fff001fef90 = v6971;

    // 0x1424a1983: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t386;
    *(uint8_t*)0x7fff001fef9e = t387;
    *(uint8_t*)0x7fff001fef9d = t388;
    *(uint8_t*)0x7fff001fef9c = t389;
    *(uint8_t*)0x7fff001fef9b = t390;
    *(uint8_t*)0x7fff001fef9a = t391;
    *(uint8_t*)0x7fff001fef99 = t392;
    *(uint64_t*)0x7fff001fef98 = v7006;

    // 0x1424a19d0: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t393;
    *(uint8_t*)0x7fff001fefb6 = t394;
    *(uint8_t*)0x7fff001fefb5 = t395;
    *(uint8_t*)0x7fff001fefb4 = t396;
    *(uint8_t*)0x7fff001fefb3 = t397;
    *(uint8_t*)0x7fff001fefb2 = t398;
    *(uint8_t*)0x7fff001fefb1 = t399;
    *(uint64_t*)0x7fff001fefb0 = v7095;

    // 0x1424a1a54: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t400;
    *(uint8_t*)0x7fff001fefde = t401;
    *(uint8_t*)0x7fff001fefdd = t402;
    *(uint8_t*)0x7fff001fefdc = t403;
    *(uint8_t*)0x7fff001fefdb = t404;
    *(uint8_t*)0x7fff001fefda = t405;
    *(uint8_t*)0x7fff001fefd9 = t406;
    *(uint64_t*)0x7fff001fefd8 = v7256;

    // 0x1424a1a75: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v7295;

    // 0x1424a1a9f: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v7344;

    // 0x1424a1aab: mov qword ptr [r12 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v7363;

    // 0x14048ba0d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0xba;
    *(uint64_t*)0x7fff001fee38 = 0x14048ba12;

    // 0x14048ba1a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0xba;
    *(uint64_t*)0x7fff001feff8 = 0x14048ba1e;

    // 0x1400cc7f2: push rsi
    *(uint8_t*)0x7fff001feff7 = t407;
    *(uint8_t*)0x7fff001feff6 = t408;
    *(uint8_t*)0x7fff001feff5 = t409;
    *(uint8_t*)0x7fff001feff4 = t410;
    *(uint8_t*)0x7fff001feff3 = t411;
    *(uint8_t*)0x7fff001feff2 = t412;
    *(uint8_t*)0x7fff001feff1 = t413;
    *(uint64_t*)0x7fff001feff0 = v7551;

    // 0x1400cc7f3: push rdi
    *(uint8_t*)0x7fff001fefef = t414;
    *(uint8_t*)0x7fff001fefee = t415;
    *(uint8_t*)0x7fff001fefed = t416;
    *(uint8_t*)0x7fff001fefec = t417;
    *(uint8_t*)0x7fff001fefeb = t418;
    *(uint8_t*)0x7fff001fefea = t419;
    *(uint8_t*)0x7fff001fefe9 = t420;
    *(uint64_t*)0x7fff001fefe8 = v7583;

    // 0x1400cc7f8: mov eax, ecx
    *(bytes<0>*)<sym> = t421;

    // 0x1400cc84c: mov qword ptr [rsi], r8
    *(uint8_t*)0x7fff001fefe7 = t422;
    *(uint8_t*)0x7fff001fefe6 = t423;
    *(uint8_t*)0x7fff001fefe5 = t424;
    *(uint8_t*)0x7fff001fefe4 = t425;
    *(uint8_t*)0x7fff001fefe3 = t426;
    *(uint8_t*)0x7fff001fefe2 = t427;
    *(uint8_t*)0x7fff001fefe1 = t428;
    *(uint64_t*)0x7fff001fefe0 = v7712;

    // 0x1400cc8d1: call r10
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0xc;
    *(uint8_t*)0x7fff001fefb9 = 0xc8;
    *(uint64_t*)0x7fff001fefb8 = 0x1400cc8d4;

    // 0x33b461fc733effab: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
