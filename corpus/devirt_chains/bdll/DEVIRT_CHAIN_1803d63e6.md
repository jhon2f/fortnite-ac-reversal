# Devirtualized pseudocode — chain bdll_1803d63e6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d63e6` |
| seed | `0x57c19eb6f5f5e55b` |
| insns_emulated | `4000` |
| expected_insns | `3644` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x20c12be74af70072` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1456 |
| raw mem_writes | 6181 |
| stmts after lifting | 2953 |
| constant-only writes before fold | 1891 |
| constant-only writes after fold  | 1891 |
| byte-stores coalesced | 139 |
| stmts killed by DCE | 1080 |
| CSE duplicate RHS avoided | 49 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.51 |

## Final register state (meta.final_regs)

```
   rax = 0xfeed422b32105bbe
   rcx = 0xfeed422b32105bbe
   rdx = 0x120
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x20c12be74af70074
```

## CSE common sub-expressions

```
    t1 = (v3778 + v3786)
    t2 = (v7054 ^ v7050)
    t3 = (v7056 * v7050)
    t4 = (v7067 >> 0x3c)
    t5 = (v7076 >> 0x20)
    t6 = (v7078 >> (zext<64>(extract<7:0>(v7069)) & 0x3f))
    t7 = (v7085 ^ v7063)
    t8 = (v7110 * v7050)
    t9 = (v7123 ^ v7121)
   t10 = (v7125 * v7121)
   t11 = (v7136 >> 0x3c)
   t12 = (v7145 >> 0x20)
   t13 = (v7147 >> (zext<64>(extract<7:0>(v7138)) & 0x3f))
   t14 = (v7154 ^ v7132)
   t15 = (v7161 * v7121)
   t16 = (v7168 ^ v7117)
   t17 = (v7260 ^ v7253)
   t18 = concat(0x0, ((v7274 == 0) ? 0x1 : 0x0))
   t19 = (v7291 ^ v7289)
   t20 = (v7293 * v7289)
   t21 = (v7304 >> 0x3c)
   t22 = (v7313 >> 0x20)
   t23 = (v7315 >> (zext<64>(extract<7:0>(v7306)) & 0x3f))
   t24 = (v7322 ^ v7300)
   t25 = (v7329 * v7289)
   t26 = (v7336 ^ v7117)
   t27 = (v7347 ^ v7340)
   t28 = concat(0x0, ((v7361 == 0) ? 0x1 : 0x0))
   t29 = (v7356 | v7269)
   t30 = concat(0x0, ((v7388 == 1) ? 0x1 : 0x0))
   t31 = (v7394 ^ v7392)
   t32 = (v7396 * v7392)
   t33 = (v7407 >> 0x3c)
   t34 = (v7416 >> 0x20)
   t35 = (v7418 >> (zext<64>(extract<7:0>(v7409)) & 0x3f))
   t36 = (v7425 ^ v7403)
   t37 = (v7447 * v7392)
   t38 = (v7454 ^ v7117)
   t39 = concat(0x0, ((v7480 == 0) ? 0x1 : 0x0))
   t40 = concat(0x0, ((v7480 == 1) ? 0x1 : 0x0))
   t41 = zext<?>(v7499)
   t42 = (v7520 ^ v7518)
   t43 = (v7522 * v7518)
   t44 = (v7533 >> 0x3c)
   t45 = (v7542 >> 0x20)
   t46 = (v7544 >> (zext<64>(extract<7:0>(v7535)) & 0x3f))
   t47 = (v7551 ^ v7529)
   t48 = (v7558 * v7518)
   t49 = (v7565 ^ v7117)
   t50 = (v7587 - v7251)
   t51 = (v7599 + v7589)
   t52 = (v7601 * v7500)
   t53 = (v7909 + v7597)
   t54 = (v7926 - v7913)
   t55 = (v7909 + v7936)
   t56 = (v8172 - v8180)
   t57 = (v8196 + v8188)
   t58 = (v8188 - v8206)
   t59 = (v8239 + v8231)
   t60 = (v8241 + v8227)
   t61 = (v7936 + v8206)
   t62 = (v8257 + v7913)
   t63 = (v8307 + v8460)
   t64 = (v8483 - v8475)
   t65 = (v8653 - v8180)
   t66 = (v8660 - v7597)
   t67 = (v8668 - v8206)
   t68 = (v8676 - v8460)
   t69 = (v8700 + v8692)
   t70 = (v8475 + v3687)
   t71 = (v8726 + v8718)
   t72 = (v8770 - v8763)
   t73 = (v8772 + v8780)
   t74 = (v8790 | v7615)
   t75 = (v8792 | v3627)
   t76 = (v8810 * v8782)
   t77 = (v8763 + v8828)
   t78 = (v8834 - v8841)
   t79 = (v8857 + v8849)
   t80 = (v8841 + v8867)
   t81 = (v8879 - v8871)
   t82 = (v8889 + v8780)
   t83 = (v8931 - v8828)
   t84 = (v8933 - v8867)
   t85 = (v8941 - v8949)
   t86 = (v8949 + v8871)
   t87 = (v8969 + v8961)
   t88 = concat(extract<63:8>(v9251), 0x0)
   t89 = (v9364 * v8792)
   t90 = -(v9372)
   t91 = (v9396 - v9372)
   t92 = (v9404 + v9436)
   t93 = (v9420 - v9436)
   t94 = (v9428 - v9436)
   t95 = (v9440 + v9464)
   t96 = (v9456 - v9464)
   t97 = (v9507 - v9500)
   t98 = (v9509 * v8810)
   t99 = (v9517 + v9500)
  t100 = (v9531 - v9521)
  t101 = (v9546 + v9538)
  t102 = (v9937 - v9521)
  t103 = (v9939 - v9837)
  t104 = (v9947 + v9695)
  t105 = (v9980 - v9521)
  t106 = (v9993 - v9837)
  t107 = (v10001 - v9989)
  t108 = (v10017 + v10009)
  t109 = (v9521 + v2792)
  t110 = (v10027 + v9837)
  t111 = (v10035 + v9989)
  t112 = (v10051 + v10043)
  t113 = (v10086 | v10088)
  t114 = (v10090 | v7363)
  t115 = (v10097 | v7482)
  t116 = (v10111 | v9835)
  t117 = (v10120 | v9987)
  t118 = (v10136 * v10134)
  t119 = (v10142 + v10138)
  t120 = (v10144 * v3726)
  t121 = (v10299 | v10118)
  t122 = (v10474 - v10472)
  t123 = (v10484 + v10476)
  t124 = (v10486 * v7500)
  t125 = (v10494 + v10472)
  t126 = (v10506 - v10498)
  t127 = (v10498 + v3687)
  t128 = (v10528 + v10520)
  t129 = (v10530 + v10516)
  t130 = (v10565 * v8792)
  t131 = (v10559 - v10573)
  t132 = (v10585 + v10577)
  t133 = (v10577 - v10595)
  t134 = (v10607 + v10599)
  t135 = (v10599 - v10617)
  t136 = (v10629 + v10621)
  t137 = (v10573 + v3668)
  t138 = (v10643 + v10595)
  t139 = (v10651 + v10617)
  t140 = (v10675 + v10667)
  t141 = (v10677 + v8740)
  t142 = (v10833 * v10831)
  t143 = (v10839 >> 0x20)
  t144 = (v10848 >> 0x3c)
  t145 = (v10841 >> (zext<64>(extract<7:0>(v10850)) & 0x3f))
  t146 = (v10835 ^ v10857)
  t147 = (v10872 * v10831)
  t148 = (v10879 ^ v10829)
  t149 = (v10896 * v10883)
  t150 = (v10902 ^ v10898)
  t151 = (v10892 * v10883)
  t152 = (v10829 ^ v10890)
  t153 = (v10924 ^ v10920)
  t154 = (v10894 * v10883)
  t155 = (v10942 - v10938)
  t156 = extract<63:56>(v2059)
  t157 = extract<55:48>(v2059)
  t158 = extract<47:40>(v2059)
  t159 = extract<39:32>(v2059)
  t160 = extract<31:24>(v2059)
  t161 = extract<23:16>(v2059)
  t162 = extract<15:8>(v2059)
  t163 = extract<63:56>(v2050)
  t164 = extract<55:48>(v2050)
  t165 = extract<47:40>(v2050)
  t166 = extract<39:32>(v2050)
  t167 = extract<31:24>(v2050)
  t168 = extract<23:16>(v2050)
  t169 = extract<15:8>(v2050)
  t170 = extract<63:56>(v2056)
  t171 = extract<55:48>(v2056)
  t172 = extract<47:40>(v2056)
  t173 = extract<39:32>(v2056)
  t174 = extract<31:24>(v2056)
  t175 = extract<23:16>(v2056)
  t176 = extract<15:8>(v2056)
  t177 = extract<63:56>(v2048)
  t178 = extract<55:48>(v2048)
  t179 = extract<47:40>(v2048)
  t180 = extract<39:32>(v2048)
  t181 = extract<31:24>(v2048)
  t182 = extract<23:16>(v2048)
  t183 = extract<15:8>(v2048)
  t184 = extract<63:56>(v2049)
  t185 = extract<55:48>(v2049)
  t186 = extract<47:40>(v2049)
  t187 = extract<39:32>(v2049)
  t188 = extract<31:24>(v2049)
  t189 = extract<23:16>(v2049)
  t190 = extract<15:8>(v2049)
  t191 = extract<63:56>(v2055)
  t192 = extract<55:48>(v2055)
  t193 = extract<47:40>(v2055)
  t194 = extract<39:32>(v2055)
  t195 = extract<31:24>(v2055)
  t196 = extract<23:16>(v2055)
  t197 = extract<15:8>(v2055)
  t198 = extract<63:56>(v2054)
  t199 = extract<55:48>(v2054)
  t200 = extract<47:40>(v2054)
  t201 = extract<39:32>(v2054)
  t202 = extract<31:24>(v2054)
  t203 = extract<23:16>(v2054)
  t204 = extract<15:8>(v2054)
  t205 = extract<63:56>(v2051)
  t206 = extract<55:48>(v2051)
  t207 = extract<47:40>(v2051)
  t208 = extract<39:32>(v2051)
  t209 = extract<31:24>(v2051)
  t210 = extract<23:16>(v2051)
  t211 = extract<15:8>(v2051)
  t212 = extract<63:56>(v2247)
  t213 = extract<55:48>(v2247)
  t214 = extract<47:40>(v2247)
  t215 = extract<39:32>(v2247)
  t216 = extract<31:24>(v2247)
  t217 = extract<23:16>(v2247)
  t218 = extract<15:8>(v2247)
  t219 = extract<63:56>(v2058)
  t220 = extract<55:48>(v2058)
  t221 = extract<47:40>(v2058)
  t222 = extract<39:32>(v2058)
  t223 = extract<31:24>(v2058)
  t224 = extract<23:16>(v2058)
  t225 = extract<15:8>(v2058)
  t226 = extract<63:56>(v2053)
  t227 = extract<55:48>(v2053)
  t228 = extract<47:40>(v2053)
  t229 = extract<39:32>(v2053)
  t230 = extract<31:24>(v2053)
  t231 = extract<23:16>(v2053)
  t232 = extract<15:8>(v2053)
  t233 = extract<63:56>(v2057)
  t234 = extract<55:48>(v2057)
  t235 = extract<47:40>(v2057)
  t236 = extract<39:32>(v2057)
  t237 = extract<31:24>(v2057)
  t238 = extract<23:16>(v2057)
  t239 = extract<15:8>(v2057)
  t240 = extract<63:56>(v3700)
  t241 = extract<55:48>(v3700)
  t242 = extract<47:40>(v3700)
  t243 = extract<39:32>(v3700)
  t244 = extract<31:24>(v3700)
  t245 = extract<23:16>(v3700)
  t246 = extract<15:8>(v3700)
  t247 = extract<63:56>(v3713)
  t248 = extract<55:48>(v3713)
  t249 = extract<47:40>(v3713)
  t250 = extract<39:32>(v3713)
  t251 = extract<31:24>(v3713)
  t252 = extract<23:16>(v3713)
  t253 = extract<15:8>(v3713)
  t254 = extract<63:56>(v3726)
  t255 = extract<55:48>(v3726)
  t256 = extract<47:40>(v3726)
  t257 = extract<39:32>(v3726)
  t258 = extract<31:24>(v3726)
  t259 = extract<23:16>(v3726)
  t260 = extract<15:8>(v3726)
  t261 = extract<63:56>(v3739)
  t262 = extract<55:48>(v3739)
  t263 = extract<47:40>(v3739)
  t264 = extract<39:32>(v3739)
  t265 = extract<31:24>(v3739)
  t266 = extract<23:16>(v3739)
  t267 = extract<15:8>(v3739)
  t268 = extract<63:56>(v3752)
  t269 = extract<55:48>(v3752)
  t270 = extract<47:40>(v3752)
  t271 = extract<39:32>(v3752)
  t272 = extract<31:24>(v3752)
  t273 = extract<23:16>(v3752)
  t274 = extract<15:8>(v3752)
  t275 = extract<63:56>(v3805)
  t276 = extract<55:48>(v3805)
  t277 = extract<47:40>(v3805)
  t278 = extract<39:32>(v3805)
  t279 = extract<31:24>(v3805)
  t280 = extract<23:16>(v3805)
  t281 = extract<15:8>(v3805)
  t282 = (v7458 - v7465)
  t283 = (extract<31:0>(v7497) & extract<31:0>(v7390))
  t284 = extract<63:56>(v7500)
  t285 = extract<55:48>(v7500)
  t286 = extract<47:40>(v7500)
  t287 = extract<39:32>(v7500)
  t288 = extract<31:24>(v7499)
  t289 = extract<23:16>(v7499)
  t290 = extract<15:8>(v7499)
  t291 = extract<63:56>(v7569)
  t292 = extract<55:48>(v7569)
  t293 = extract<47:40>(v7569)
  t294 = extract<39:32>(v7569)
  t295 = extract<31:24>(v7569)
  t296 = extract<23:16>(v7569)
  t297 = extract<15:8>(v7569)
  t298 = extract<63:56>(v8740)
  t299 = extract<55:48>(v8740)
  t300 = extract<47:40>(v8740)
  t301 = extract<39:32>(v8740)
  t302 = extract<31:24>(v8740)
  t303 = extract<23:16>(v8740)
  t304 = extract<15:8>(v8740)
  t305 = extract<63:56>(v8792)
  t306 = extract<55:48>(v8792)
  t307 = extract<47:40>(v8792)
  t308 = extract<39:32>(v8792)
  t309 = extract<31:24>(v8792)
  t310 = extract<23:16>(v8792)
  t311 = extract<15:8>(v8792)
  t312 = extract<63:56>(v8810)
  t313 = extract<55:48>(v8810)
  t314 = extract<47:40>(v8810)
  t315 = extract<39:32>(v8810)
  t316 = extract<31:24>(v8810)
  t317 = extract<23:16>(v8810)
  t318 = extract<15:8>(v8810)
  t319 = extract<63:56>(v9251)
  t320 = extract<55:48>(v9251)
  t321 = extract<47:40>(v9251)
  t322 = extract<39:32>(v9251)
  t323 = extract<31:24>(v9251)
  t324 = extract<23:16>(v9251)
  t325 = extract<15:8>(v9251)
  t326 = extract<63:56>(v8983)
  t327 = extract<55:48>(v8983)
  t328 = extract<47:40>(v8983)
  t329 = extract<39:32>(v8983)
  t330 = extract<31:24>(v8983)
  t331 = extract<23:16>(v8983)
  t332 = extract<15:8>(v8983)
  t333 = extract<63:56>(v9488)
  t334 = extract<55:48>(v9488)
  t335 = extract<47:40>(v9488)
  t336 = extract<39:32>(v9488)
  t337 = extract<31:24>(v9488)
  t338 = extract<23:16>(v9488)
  t339 = extract<15:8>(v9488)
  t340 = extract<63:56>(v10067)
  t341 = extract<55:48>(v10067)
  t342 = extract<47:40>(v10067)
  t343 = extract<39:32>(v10067)
  t344 = extract<31:24>(v10067)
  t345 = extract<23:16>(v10067)
  t346 = extract<15:8>(v10067)
  t347 = extract<63:56>(v10152)
  t348 = extract<55:48>(v10152)
  t349 = extract<47:40>(v10152)
  t350 = extract<39:32>(v10152)
  t351 = extract<31:24>(v10152)
  t352 = extract<23:16>(v10152)
  t353 = extract<15:8>(v10152)
  t354 = extract<63:56>(v10538)
  t355 = extract<55:48>(v10538)
  t356 = extract<47:40>(v10538)
  t357 = extract<39:32>(v10538)
  t358 = extract<31:24>(v10538)
  t359 = extract<23:16>(v10538)
  t360 = extract<15:8>(v10538)
  t361 = extract<63:56>(v10761)
  t362 = extract<55:48>(v10761)
  t363 = extract<47:40>(v10761)
  t364 = extract<39:32>(v10761)
  t365 = extract<31:24>(v10761)
  t366 = extract<23:16>(v10761)
  t367 = extract<15:8>(v10761)
  t368 = extract<63:56>(v10719)
  t369 = extract<55:48>(v10719)
  t370 = extract<47:40>(v10719)
  t371 = extract<39:32>(v10719)
  t372 = extract<31:24>(v10719)
  t373 = extract<23:16>(v10719)
  t374 = extract<15:8>(v10719)
  t375 = (v10735 - v10904)
  t376 = extract<7:0>(v10931)
  t377 = (0x2 * extract<7:0>(v10931))
  t378 = (0x3 * extract<7:0>(v10931))
  t379 = (0x4 * extract<7:0>(v10931))
  t380 = (0x5 * extract<7:0>(v10931))
  t381 = (0x6 * extract<7:0>(v10931))
  t382 = (0x7 * extract<7:0>(v10931))
  t383 = (0x8 * extract<7:0>(v10931))
  t384 = (0x9 * extract<7:0>(v10931))
  t385 = (0xa * extract<7:0>(v10931))
  t386 = (0xb * extract<7:0>(v10931))
  t387 = (0xc * extract<7:0>(v10931))
  t388 = (0xd * extract<7:0>(v10931))
  t389 = (0xe * extract<7:0>(v10931))
  t390 = (0xf * extract<7:0>(v10931))
  t391 = (0x10 * extract<7:0>(v10931))
  t392 = (0x11 * extract<7:0>(v10931))
  t393 = (0x12 * extract<7:0>(v10931))
  t394 = (0x13 * extract<7:0>(v10931))
  t395 = (0x14 * extract<7:0>(v10931))
  t396 = (0x15 * extract<7:0>(v10931))
  t397 = (0x16 * extract<7:0>(v10931))
  t398 = (0x17 * extract<7:0>(v10931))
  t399 = (0x18 * extract<7:0>(v10931))
  t400 = (0x19 * extract<7:0>(v10931))
  t401 = (0x1a * extract<7:0>(v10931))
  t402 = (0x1b * extract<7:0>(v10931))
  t403 = (0x1c * extract<7:0>(v10931))
  t404 = (0x1d * extract<7:0>(v10931))
  t405 = (0x1e * extract<7:0>(v10931))
  t406 = (0x1f * extract<7:0>(v10931))
  t407 = (0x20 * extract<7:0>(v10931))
  t408 = (0x21 * extract<7:0>(v10931))
  t409 = (0x22 * extract<7:0>(v10931))
  t410 = (0x23 * extract<7:0>(v10931))
  t411 = (0x24 * extract<7:0>(v10931))
  t412 = (0x25 * extract<7:0>(v10931))
  t413 = (0x26 * extract<7:0>(v10931))
  t414 = (0x27 * extract<7:0>(v10931))
  t415 = (0x28 * extract<7:0>(v10931))
  t416 = (0x29 * extract<7:0>(v10931))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18166fb2c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180f20e07: mov rbp, rsp
    rbp = v2770;

    // 0x180f20e11: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x180f20e1d: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2411;

    // 0x180f20e25: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x180f20e60: mov rdx, rcx
    rdx = v2846;

    // 0x180f20e63: mov r14, rcx
    r14 = v2846;

    // 0x180f20e66: xor rdx, rax
    rdx = v2848;

    // 0x180f20e6d: mov rcx, rdx
    rcx = v2861;

    // 0x180f20e74: mov rbx, rdx
    rbx = v2861;

    // 0x180f20e88: mov r9, r14
    r9 = v2852;

    // 0x180f20e8b: xor r9, rdi
    r9 = v2890;

    // 0x180f20e92: mov rcx, r9
    rcx = v2901;

    // 0x180f20e99: mov r10, r9
    r10 = v2901;

    // 0x180f20ec1: mov r10, rax
    r10 = v2961;

    // 0x180f20ed9: mov rdi, r14
    rdi = v2852;

    // 0x180f20edc: xor rdi, rdx
    rdi = v2981;

    // 0x180f20ee3: mov rcx, rdi
    rcx = v3003;

    // 0x180f20eea: mov r9, rdi
    r9 = v3003;

    // 0x180f20efe: mov rax, rbx
    rax = v2937;

    // 0x180f20f1b: or rcx, r10
    rcx = v2968;

    // 0x180f20f2b: mov r9, r14
    r9 = v2852;

    // 0x180f20f2e: xor r9, rdi
    r9 = v3099;

    // 0x180f20f35: mov rcx, r9
    rcx = v3110;

    // 0x180f20f3c: mov r10, r9
    r10 = v3110;

    // 0x180f20f6b: imul r8, rax
    r8 = v2838;

    // 0x180f20f85: mov r14, rax
    r14 = v3220;

    // 0x180f20fc5: mov rdx, rsi
    rdx = v2805;

    // 0x180f20fc8: mov r10, rsi
    r10 = v2805;

    // 0x180f20fcb: xor r10, r9
    r10 = v3295;

    // 0x180f20fd2: mov rcx, r10
    rcx = v3308;

    // 0x180f20fd9: mov rsi, r10
    rsi = v3308;

    // 0x180f20ff4: mov r10, rdx
    r10 = v3297;

    // 0x180f20ff7: xor r10, r9
    r10 = v3348;

    // 0x180f20ffe: mov rcx, r10
    rcx = v3359;

    // 0x180f21005: mov rbx, r10
    rbx = v3359;

    // 0x180f21030: mov r10, rdx
    r10 = v3297;

    // 0x180f21037: xor r10, r9
    r10 = v3415;

    // 0x180f2103e: mov rcx, r10
    rcx = v3437;

    // 0x180f21045: mov rbx, r10
    rbx = v3437;

    // 0x180f2106d: or rax, r14
    rax = v3222;

    // 0x180f21081: mov r10, r15
    r10 = v3515;

    // 0x180f2108b: mov r9, rax
    r9 = v3504;

    // 0x180f21090: or rcx, r11
    rcx = v3408;

    // 0x180f210a0: xor rdx, r11
    rdx = v3555;

    // 0x180f210a7: mov rcx, rdx
    rcx = v3564;

    // 0x180f210ae: mov rax, r12
    rax = v2673;

    // 0x180f210b1: mov r12, rdx
    r12 = v3564;

    // 0x180f210dc: mov rsi, rcx
    rsi = v3627;

    // 0x180f210e7: mov r11, rdi
    r11 = v3513;

    // 0x180f210f4: imul r8, rsi
    r8 = v3651;

    // 0x180f2110a: mov r8, qword ptr [rax]
    r8 = v2710;

    // 0x180f21114: mov r8, qword ptr [rax + 0x38]
    r8 = v2050;

    // 0x180f2111f: mov r8, qword ptr [rax + 0x78]
    r8 = v2048;

    // 0x180f2112a: mov r8, qword ptr [rax + 0xf0]
    r8 = v2247;

    // 0x180f21138: mov r8, qword ptr [rax + 0x138]
    r8 = v2053;

    // 0x180f21146: mov rsi, qword ptr [rax + 0x178]
    rsi = v2057;

    // 0x180f21162: mov r8, qword ptr [rax + 0x80]
    r8 = v2049;

    // 0x180f21177: mov r14, qword ptr [rbp - 0x68]
    r14 = v2792;

    // 0x180f21185: add r8, rcx
    r8 = t1;

    // 0x180f21199: mov rbx, rax
    rbx = v3780;

    // 0x180f2119f: mov r10, rax
    r10 = v3780;

    // 0x180f211aa: mov rdi, rax
    rdi = v3780;

    // 0x180f211c6: mov rsi, r11
    rsi = v3649;

    // 0x180f211cc: add rcx, r8
    rcx = v3893;

    // 0x180f211cf: mov rax, qword ptr [rbp - 0x48]
    rax = v3170;

    // 0x180f211d3: imul rcx, rax
    rcx = v3901;

    // 0x180f211d7: mov r8, r15
    r8 = v3515;

    // 0x180f211fa: mov rdi, rsi
    rdi = v3891;

    // 0x180f21200: add r11, r10
    r11 = v3982;

    // 0x180f2120d: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2807;

    // 0x180f21214: mov rbx, rdi
    rbx = v3980;

    // 0x180f2122e: or r13, qword ptr [rbp - 0x50]
    r13 = v3065;

    // 0x180f21232: imul r11, rax
    r11 = v3990;

    // 0x180f2124f: or r13, qword ptr [rbp - 0x10]
    r13 = v2961;

    // 0x180f2125e: mov r13, rbx
    r13 = v4106;

    // 0x180f2126f: mov rcx, rax
    rcx = v4104;

    // 0x180f2127f: mov rdi, r9
    rdi = v4102;

    // 0x180f21282: sub rdi, rax
    rdi = v4160;

    // 0x180f21289: mov r8, rax
    r8 = v4104;

    // 0x180f212aa: or rax, rdi
    rax = v4186;

    // 0x180f212b7: mov r8, rax
    r8 = v4242;

    // 0x180f212ba: xor r8, rdi
    r8 = v4249;

    // 0x180f212c1: mov rcx, r8
    rcx = v4260;

    // 0x180f212c8: mov rsi, r8
    rsi = v4260;

    // 0x180f212e3: mov r8, rax
    r8 = v4242;

    // 0x180f212e6: xor r8, rdi
    r8 = v4300;

    // 0x180f212ed: mov rcx, r8
    rcx = v4311;

    // 0x180f212f4: mov r11, r8
    r11 = v4311;

    // 0x180f21324: mov r15, rdi
    r15 = v4395;

    // 0x180f21338: mov r8, rax
    r8 = v4242;

    // 0x180f2133b: mov rdx, rax
    rdx = v4242;

    // 0x180f21345: xor r8, rdi
    r8 = v4410;

    // 0x180f2134c: mov rcx, r8
    rcx = v4434;

    // 0x180f21353: mov r11, r8
    r11 = v4434;

    // 0x180f21364: or r13, r15
    r13 = v4397;

    // 0x180f2138f: mov r15, rdi
    r15 = v4532;

    // 0x180f213a3: xor rdx, rdi
    rdx = v4547;

    // 0x180f213aa: mov rcx, rdx
    rcx = v4556;

    // 0x180f213b1: mov r11, rdx
    r11 = v4556;

    // 0x180f213e3: mov rcx, rdi
    rcx = v4636;

    // 0x180f213fd: or rcx, r15
    rcx = v4534;

    // 0x180f21407: or r13, rcx
    r13 = v4669;

    // 0x180f2140e: add r8, r14
    r8 = v4661;

    // 0x180f21428: mov rbx, qword ptr [rbp - 0x68]
    rbx = v2792;

    // 0x180f21432: mov rax, qword ptr [rbp - 0x28]
    rax = v3252;

    // 0x180f21436: imul r8, rax
    r8 = v4698;

    // 0x180f2144b: mov r10, rdx
    r10 = v4763;

    // 0x180f21451: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3220;

    // 0x180f2145c: mov r14, qword ptr [rbp - 0xc8]
    r14 = v4102;

    // 0x180f21463: mov r11, r14
    r11 = v4795;

    // 0x180f21466: mov r15, qword ptr [rbp - 0x58]
    r15 = v3297;

    // 0x180f2146a: sub r11, r15
    r11 = v4797;

    // 0x180f21471: add r11, r15
    r11 = v4799;

    // 0x180f21478: mov r10, qword ptr [rbp - 0x20]
    r10 = v4011;

    // 0x180f21480: imul r8, qword ptr [rbp - 0x60]
    r8 = v4834;

    // 0x180f21485: mov r12, qword ptr [rbp - 0xd8]
    r12 = v3780;

    // 0x180f21493: sub r11, r12
    r11 = v4842;

    // 0x180f2149d: add rcx, r12
    rcx = v4856;

    // 0x180f214a3: add rcx, r11
    rcx = v4872;

    // 0x180f214ac: imul rcx, rax
    rcx = v4880;

    // 0x180f214cf: mov r11, qword ptr [rbp - 0x18]
    r11 = v2807;

    // 0x180f214ef: mov r8, qword ptr [rbp - 0x30]
    r8 = v4744;

    // 0x180f214f6: sub rdx, rsi
    rdx = v4981;

    // 0x180f214fc: add rcx, rsi
    rcx = v4997;

    // 0x180f214ff: mov r12, qword ptr [rbp - 8]
    r12 = v3537;

    // 0x180f21507: add rcx, rdx
    rcx = v5005;

    // 0x180f2150a: mov rdx, rdi
    rdx = v4928;

    // 0x180f21524: mov rsi, r14
    rsi = v4795;

    // 0x180f21527: sub rsi, rdi
    rsi = v5057;

    // 0x180f21547: or r9, rsi
    r9 = v5074;

    // 0x180f21576: mov r14, r10
    r14 = v4832;

    // 0x180f21580: sub rcx, rdx
    rcx = v5175;

    // 0x180f21586: add rsi, rdx
    rsi = v5191;

    // 0x180f2158d: add rsi, rcx
    rsi = v5199;

    // 0x180f215a5: mov rcx, r9
    rcx = v5247;

    // 0x180f215ab: mov rdx, r9
    rdx = v5247;

    // 0x180f215c3: add rdi, rsi
    rdi = v5281;

    // 0x180f215cd: mov r8, rsi
    r8 = v5297;

    // 0x180f215d4: add rsi, rdi
    rsi = v5289;

    // 0x180f215de: mov r10, rdi
    r10 = v5318;

    // 0x180f215f0: add rdx, rdi
    rdx = v5324;

    // 0x180f215f3: add rdx, rsi
    rdx = v5310;

    // 0x180f21605: add r8, rsi
    r8 = v5358;

    // 0x180f2162a: mov rax, r13
    rax = v5384;

    // 0x180f2163a: mov rbx, rcx
    rbx = v5415;

    // 0x180f21654: mov r8, r10
    r8 = v5483;

    // 0x180f2165f: mov r9, rdi
    r9 = v5442;

    // 0x180f21672: mov rdi, rdx
    rdi = v5543;

    // 0x180f2169c: sub rdx, rsi
    rdx = v5578;

    // 0x180f216a7: add r10, rsi
    r10 = v5598;

    // 0x180f216aa: add r10, rdx
    r10 = v5606;

    // 0x180f216b4: mov r11, rcx
    r11 = v5415;

    // 0x180f216be: mov r12, r8
    r12 = v5493;

    // 0x180f216cb: mov rdx, rdi
    rdx = v5551;

    // 0x180f216d9: or rdx, r9
    rdx = v5517;

    // 0x180f216dc: mov rsi, rdx
    rsi = v5691;

    // 0x180f216e3: mov r14, rcx
    r14 = v5415;

    // 0x180f216e9: mov rdx, r14
    rdx = v5713;

    // 0x180f21707: mov rax, r8
    rax = v5742;

    // 0x180f2171c: mov r8, r10
    r8 = v5787;

    // 0x180f2172a: or r8, rax
    r8 = v5764;

    // 0x180f2172d: mov rax, r8
    rax = v5809;

    // 0x180f2173b: and rax, r15
    rax = v5048;

    // 0x180f21767: mov r13, r12
    r13 = v5644;

    // 0x180f2176e: or r13, rcx
    r13 = v5415;

    // 0x180f2177c: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2807;

    // 0x180f21793: mov r10, r13
    r10 = v5970;

    // 0x180f21796: xor r10, rsi
    r10 = v5977;

    // 0x180f2179d: mov rcx, r10
    rcx = v5988;

    // 0x180f217a4: mov rdx, r10
    rdx = v5988;

    // 0x180f217c4: mov r10, r13
    r10 = v5970;

    // 0x180f217c7: xor r10, rax
    r10 = v6042;

    // 0x180f217ce: mov rcx, r10
    rcx = v6053;

    // 0x180f217d5: mov rsi, r10
    rsi = v6053;

    // 0x180f217f3: mov r12, r13
    r12 = v5970;

    // 0x180f217f6: xor r12, r10
    r12 = v6100;

    // 0x180f217fd: mov rcx, r12
    rcx = v6111;

    // 0x180f21804: mov rax, r12
    rax = v6111;

    // 0x180f2182f: xor r13, rdx
    r13 = v6167;

    // 0x180f21836: mov rcx, r13
    rcx = v6176;

    // 0x180f2183d: mov r10, r13
    r10 = v6176;

    // 0x180f21890: mov rbx, qword ptr [rbp - 8]
    rbx = v5818;

    // 0x180f218a2: add rax, qword ptr [rbp - 0xb0]
    rax = v6306;

    // 0x180f218cb: sub rax, r14
    rax = v6341;

    // 0x180f218ce: mov rcx, r14
    rcx = v5713;

    // 0x180f218e9: mov r15, qword ptr [rbp - 0x78]
    r15 = v5493;

    // 0x180f21925: mov rsi, r8
    rsi = v5809;

    // 0x180f21928: xor rsi, rdx
    rsi = v6497;

    // 0x180f2192f: mov rcx, rsi
    rcx = v6508;

    // 0x180f21936: mov rax, rsi
    rax = v6508;

    // 0x180f2194a: mov r10, r8
    r10 = v5809;

    // 0x180f2194d: xor r10, r9
    r10 = v6537;

    // 0x180f21954: mov rcx, r10
    rcx = v6548;

    // 0x180f2195b: mov r11, r10
    r11 = v6548;

    // 0x180f2198d: mov r9, r8
    r9 = v5809;

    // 0x180f21990: xor r9, rsi
    r9 = v6615;

    // 0x180f21997: mov rcx, r9
    rcx = v6626;

    // 0x180f2199e: mov r10, r9
    r10 = v6626;

    // 0x180f219cc: xor r8, rdx
    r8 = v6689;

    // 0x180f219d3: mov rcx, r8
    rcx = v6698;

    // 0x180f219da: mov r9, r8
    r9 = v6698;

    // 0x180f21a17: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2807;

    // 0x180f21a1e: mov r13, qword ptr [rbp - 0x50]
    r13 = v5691;

    // 0x180f21a25: sub rcx, rbx
    rcx = v6799;

    // 0x180f21a28: mov r12, rbx
    r12 = v6302;

    // 0x180f21a63: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4011;

    // 0x180f21a80: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3627;

    // 0x180f21a84: imul rdi, rsi
    rdi = v6868;

    // 0x180f21a9b: add r9, r8
    r9 = v6916;

    // 0x180f21aa5: imul r9, qword ptr [rbp - 0x28]
    r9 = v6924;

    // 0x180f21abe: mov r8, qword ptr [rbp - 0x58]
    r8 = v3297;

    // 0x180f21ac2: xor r8, rdi
    r8 = v6976;

    // 0x180f21ac9: mov rcx, r8
    rcx = v6987;

    // 0x180f21ad0: mov r9, r8
    r9 = v6987;

    // 0x180f21adf: add r10, rdx
    r10 = v6968;

    // 0x180f21af7: mov r11, qword ptr [rbp - 0x88]
    r11 = v3752;

    // 0x180f21afe: mov rdi, r11
    rdi = v7052;

    // 0x180f21b01: xor rdi, rdx
    rdi = t2;

    // 0x180f21b04: imul rdi, rdx
    rdi = t3;

    // 0x180f21b08: mov rcx, rdi
    rcx = v7063;

    // 0x180f21b0b: shr rcx, 0x3c
    rcx = t4;

    // 0x180f21b0f: mov r14, rdi
    r14 = v7063;

    // 0x180f21b12: shr r14, 0x20
    r14 = t5;

    // 0x180f21b16: shr r14, cl
    r14 = t6;

    // 0x180f21b27: xor r14, rdi
    r14 = t7;

    // 0x180f21b2a: imul r14, rdx
    r14 = t8;

    // 0x180f21b38: mov rdi, r11
    rdi = v7052;

    // 0x180f21b3b: xor rdi, rdx
    rdi = t9;

    // 0x180f21b3e: imul rdi, rdx
    rdi = t10;

    // 0x180f21b42: mov rcx, rdi
    rcx = v7132;

    // 0x180f21b45: shr rcx, 0x3c
    rcx = t11;

    // 0x180f21b49: mov r8, rdi
    r8 = v7132;

    // 0x180f21b4c: shr r8, 0x20
    r8 = t12;

    // 0x180f21b50: shr r8, cl
    r8 = t13;

    // 0x180f21b53: xor r8, rdi
    r8 = t14;

    // 0x180f21b56: imul r8, rdx
    r8 = t15;

    // 0x180f21b72: mov rcx, rbx
    rcx = v6830;

    // 0x180f21b84: add rbx, rcx
    rbx = v7227;

    // 0x180f21b94: imul rax, rsi
    rax = v7239;

    // 0x180f21b98: mov r15, rax
    r15 = v7247;

    // 0x180f21b9b: xor r8, r14
    r8 = t16;

    // 0x180f21baa: xor rdx, r8
    rdx = t17;

    // 0x180f21bad: setne al
    rax = t18;

    // 0x180f21bbe: mov r8, r11
    r8 = v7052;

    // 0x180f21bc1: xor r8, rax
    r8 = t19;

    // 0x180f21bc4: imul r8, rax
    r8 = t20;

    // 0x180f21bc8: mov rcx, r8
    rcx = v7300;

    // 0x180f21bcb: shr rcx, 0x3c
    rcx = t21;

    // 0x180f21bcf: mov r10, r8
    r10 = v7300;

    // 0x180f21bd2: shr r10, 0x20
    r10 = t22;

    // 0x180f21bd6: shr r10, cl
    r10 = t23;

    // 0x180f21bd9: xor r10, r8
    r10 = t24;

    // 0x180f21bdc: imul r10, rax
    r10 = t25;

    // 0x180f21be0: xor r10, r14
    r10 = t26;

    // 0x180f21bef: xor rcx, r10
    rcx = t27;

    // 0x180f21bf2: setne al
    rax = t28;

    // 0x180f21bfb: or rcx, rdx
    rcx = t29;

    // 0x180f21bfe: sete al
    rax = t30;

    // 0x180f21c0b: mov r8, r11
    r8 = v7052;

    // 0x180f21c0e: xor r8, rdx
    r8 = t31;

    // 0x180f21c11: imul r8, rdx
    r8 = t32;

    // 0x180f21c15: mov rcx, r8
    rcx = v7403;

    // 0x180f21c18: shr rcx, 0x3c
    rcx = t33;

    // 0x180f21c1c: mov r10, r8
    r10 = v7403;

    // 0x180f21c1f: shr r10, 0x20
    r10 = t34;

    // 0x180f21c23: shr r10, cl
    r10 = t35;

    // 0x180f21c30: mov rsi, qword ptr [rbp - 0x70]
    rsi = v5211;

    // 0x180f21c38: xor r10, r8
    r10 = t36;

    // 0x180f21c3b: imul r10, rdx
    r10 = t37;

    // 0x180f21c3f: xor r10, r14
    r10 = t38;

    // 0x180f21c51: setne dl
    rdx = t39;

    // 0x180f21c5d: sete dil
    rdi = t40;

    // 0x180f21c61: and edi, eax
    rdi = t41;

    // 0x180f21c71: mov rdx, r11
    rdx = v7052;

    // 0x180f21c74: xor rdx, rax
    rdx = t42;

    // 0x180f21c77: imul rdx, rax
    rdx = t43;

    // 0x180f21c7b: mov rcx, rdx
    rcx = v7529;

    // 0x180f21c7e: shr rcx, 0x3c
    rcx = t44;

    // 0x180f21c82: mov rsi, rdx
    rsi = v7529;

    // 0x180f21c85: shr rsi, 0x20
    rsi = t45;

    // 0x180f21c89: shr rsi, cl
    rsi = t46;

    // 0x180f21c8c: xor rsi, rdx
    rsi = t47;

    // 0x180f21c8f: imul rsi, rax
    rsi = t48;

    // 0x180f21c93: xor rsi, r14
    rsi = t49;

    // 0x180f21c9d: mov rax, rsi
    rax = v7569;

    // 0x180f21ca0: sub rax, r15
    rax = t50;

    // 0x180f21ca3: mov r13, r15
    r13 = v7251;

    // 0x180f21cb0: add r12, rax
    r12 = t51;

    // 0x180f21cb3: mov r15, qword ptr [rbp - 0x18]
    r15 = v2807;

    // 0x180f21cba: mov r10, qword ptr [rbp - 0x28]
    r10 = v3252;

    // 0x180f21cc1: mov r14, rax
    r14 = v7615;

    // 0x180f21cd2: mov rsi, qword ptr [rbp - 0x98]
    rsi = v4104;

    // 0x180f21cd9: mov rdx, rsi
    rdx = v7637;

    // 0x180f21cdc: xor rdx, rax
    rdx = v7635;

    // 0x180f21ce3: mov rcx, rdx
    rcx = v7648;

    // 0x180f21cea: mov r8, rdx
    r8 = v7648;

    // 0x180f21cf4: mov r9, qword ptr [rbp - 0x48]
    r9 = v3170;

    // 0x180f21d0c: mov r10, rsi
    r10 = v7637;

    // 0x180f21d0f: xor r10, rdx
    r10 = v7697;

    // 0x180f21d16: mov rcx, r10
    rcx = v7708;

    // 0x180f21d1d: mov rax, r10
    rax = v7708;

    // 0x180f21d48: mov r10, rsi
    r10 = v7637;

    // 0x180f21d4b: xor r10, r8
    r10 = v7764;

    // 0x180f21d52: mov rcx, r10
    rcx = v7775;

    // 0x180f21d59: mov r11, r10
    r11 = v7775;

    // 0x180f21d7a: mov r10, rcx
    r10 = v7824;

    // 0x180f21d87: xor rsi, r8
    rsi = v7833;

    // 0x180f21d8e: mov rcx, rsi
    rcx = v7842;

    // 0x180f21d95: mov r11, rsi
    r11 = v7842;

    // 0x180f21da2: mov rdx, r10
    rdx = v7871;

    // 0x180f21db6: imul r12, rdi
    r12 = t52;

    // 0x180f21dba: lea r10, [r12 + r13]
    r10 = t53;

    // 0x180f21dcf: sub rsi, r10
    rsi = t54;

    // 0x180f21dd2: imul rsi, r14
    rsi = v7928;

    // 0x180f21df6: mov rdi, rcx
    rdi = v7979;

    // 0x180f21e03: mov rdx, qword ptr [rbp - 0x160]
    rdx = v2852;

    // 0x180f21e0a: xor rdx, r8
    rdx = v7983;

    // 0x180f21e11: mov rcx, rdx
    rcx = v7994;

    // 0x180f21e18: mov rax, rdx
    rax = v7994;

    // 0x180f21e2c: mov r11, qword ptr [rbp - 0x110]
    r11 = v5614;

    // 0x180f21e45: mov rcx, r9
    rcx = v7679;

    // 0x180f21e4a: mov r8, rdi
    r8 = v8058;

    // 0x180f21e59: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4382;

    // 0x180f21e73: mov rdx, qword ptr [rbp - 0x130]
    rdx = v4242;

    // 0x180f21e7a: xor rdx, rdi
    rdx = v8114;

    // 0x180f21e81: mov rcx, rdx
    rcx = v8125;

    // 0x180f21e88: mov r11, rdx
    r11 = v8125;

    // 0x180f21ea3: add r12, rsi
    r12 = t55;

    // 0x180f21ea6: sub rax, r12
    rax = t56;

    // 0x180f21eb3: add r9, rax
    r9 = t57;

    // 0x180f21eb6: imul r9, r8
    r9 = v8198;

    // 0x180f21ec9: sub rax, r9
    rax = t58;

    // 0x180f21ed6: add r8, rax
    r8 = t59;

    // 0x180f21ed9: add r8, r11
    r8 = t60;

    // 0x180f21edc: add rsi, r9
    rsi = t61;

    // 0x180f21ee9: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3297;

    // 0x180f21eed: mov rbx, rdi
    rbx = v8267;

    // 0x180f21ef0: xor rbx, r11
    rbx = v8265;

    // 0x180f21ef7: mov rcx, rbx
    rcx = v8278;

    // 0x180f21efe: mov rdx, rbx
    rdx = v8278;

    // 0x180f21f08: add rsi, r10
    rsi = t62;

    // 0x180f21f1c: mov r11, rdi
    r11 = v8267;

    // 0x180f21f1f: xor r11, r10
    r11 = v8326;

    // 0x180f21f26: mov rcx, r11
    rcx = v8337;

    // 0x180f21f2d: mov rbx, r11
    rbx = v8337;

    // 0x180f21f58: mov rbx, rdi
    rbx = v8267;

    // 0x180f21f5b: xor rbx, r11
    rbx = v8393;

    // 0x180f21f62: mov rcx, rbx
    rcx = v8404;

    // 0x180f21f69: mov r14, rbx
    r14 = v8404;

    // 0x180f21f8a: imul r8, qword ptr [rbp - 0x10]
    r8 = v8249;

    // 0x180f21f92: mov rax, qword ptr [rbp - 0x38]
    rax = v3220;

    // 0x180f21f99: add rsi, r8
    rsi = t63;

    // 0x180f21fa6: sub rbx, rsi
    rbx = t64;

    // 0x180f21fc5: mov rax, rdi
    rax = v8267;

    // 0x180f21fc8: xor rax, r10
    rax = v8515;

    // 0x180f21fcf: mov rcx, rax
    rcx = v8526;

    // 0x180f21fd6: mov r13, rax
    r13 = v8526;

    // 0x180f22001: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7020;

    // 0x180f22017: mov r13, rcx
    r13 = v8595;

    // 0x180f22024: xor rdi, rax
    rdi = v8604;

    // 0x180f2202b: mov rcx, rdi
    rcx = v8613;

    // 0x180f22032: mov r15, rdi
    r15 = v8613;

    // 0x180f22046: sub r15, r12
    r15 = t65;

    // 0x180f22049: sub r15, qword ptr [rbp - 0xf8]
    r15 = t66;

    // 0x180f22050: sub r15, r9
    r15 = t67;

    // 0x180f22053: sub r15, r8
    r15 = t68;

    // 0x180f22056: sub r15, rbx
    r15 = v8684;

    // 0x180f22063: add rax, r15
    rax = t69;

    // 0x180f22066: add rsi, qword ptr [rbp - 0xe8]
    rsi = t70;

    // 0x180f2206d: add rsi, rbx
    rsi = v8710;

    // 0x180f2207a: add rcx, rsi
    rcx = t71;

    // 0x180f22081: add rcx, rax
    rcx = v8728;

    // 0x180f22092: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2807;

    // 0x180f22099: mov rbx, qword ptr [rbp - 0x170]
    rbx = v3700;

    // 0x180f220a0: sub rbx, rax
    rbx = t72;

    // 0x180f220ad: add rbx, rdx
    rbx = t73;

    // 0x180f220b0: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7500;

    // 0x180f220b4: or rcx, qword ptr [rbp - 0x40]
    rcx = t74;

    // 0x180f220bc: or rcx, qword ptr [rbp - 0x60]
    rcx = t75;

    // 0x180f220c4: imul rcx, rbx
    rcx = t76;

    // 0x180f220d5: add rax, rcx
    rax = t77;

    // 0x180f220d8: sub rsi, rax
    rsi = t78;

    // 0x180f220e5: add r8, rsi
    r8 = t79;

    // 0x180f220e8: imul r8, qword ptr [rbp - 0x28]
    r8 = v8859;

    // 0x180f220ed: add rax, r8
    rax = t80;

    // 0x180f220f0: mov r9, qword ptr [rbp - 0x50]
    r9 = v5691;

    // 0x180f220f4: sub r9, rax
    r9 = t81;

    // 0x180f220f7: add r9, qword ptr [rbp - 8]
    r9 = v8881;

    // 0x180f220fb: add r9, rdx
    r9 = t82;

    // 0x180f220fe: add r9, qword ptr [rbp - 0x100]
    r9 = v8897;

    // 0x180f22105: or r13, r11
    r13 = v8493;

    // 0x180f2210c: mov rdx, rbx
    rdx = v8782;

    // 0x180f2210f: sub rdx, rcx
    rdx = t83;

    // 0x180f22112: sub rdx, r8
    rdx = t84;

    // 0x180f22115: imul r9, qword ptr [rbp - 0x10]
    r9 = v8905;

    // 0x180f2211a: sub rdx, r9
    rdx = t85;

    // 0x180f2211d: add r9, rax
    r9 = t86;

    // 0x180f2212a: add rsi, r9
    rsi = t87;

    // 0x180f22131: add rsi, rdx
    rsi = v8971;

    // 0x180f22139: mov r14, qword ptr [rbp - 0xb8]
    r14 = v4928;

    // 0x180f2214b: mov r9, r10
    r9 = v8587;

    // 0x180f22152: mov rcx, r14
    rcx = v8993;

    // 0x180f22175: or rdx, rcx
    rdx = v9075;

    // 0x180f2217b: mov rax, r14
    rax = v8993;

    // 0x180f22188: mov rdi, r10
    rdi = v8587;

    // 0x180f221c7: or r9, rax
    r9 = v9204;

    // 0x180f221ce: mov rdx, r10
    rdx = v8587;

    // 0x180f221db: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3577;

    // 0x180f221e2: mov rax, qword ptr [rbp - 0x38]
    rax = v8740;

    // 0x180f221ed: seta al
    rax = t88;

    // 0x180f2220d: btr r9, 0x3f
    r9 = v9211;

    // 0x180f22212: or r9, rax
    r9 = v9323;

    // 0x180f22215: mov rax, qword ptr [rbp - 0x58]
    rax = v3297;

    // 0x180f22219: sub rax, r9
    rax = v9340;

    // 0x180f22221: add rax, r9
    rax = v9333;

    // 0x180f22224: mov rcx, qword ptr [rbp - 0x180]
    rcx = v3713;

    // 0x180f2222b: sub rcx, rax
    rcx = v9362;

    // 0x180f2222e: imul rcx, qword ptr [rbp - 0x48]
    rcx = t89;

    // 0x180f22233: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v4102;

    // 0x180f2223a: sub rdx, rax
    rdx = v9376;

    // 0x180f2223d: sub r10, rax
    r10 = v8587;

    // 0x180f22240: mov r15, qword ptr [rbp - 0xe0]
    r15 = v3726;

    // 0x180f22247: sub r15, rax
    r15 = v9394;

    // 0x180f2224a: add rax, rcx
    rax = v9372;

    // 0x180f2224d: sub rdx, rcx
    rdx = t90;

    // 0x180f22250: sub r10, rcx
    r10 = t90;

    // 0x180f22253: sub r15, rcx
    r15 = t91;

    // 0x180f22256: imul rdx, qword ptr [rbp - 0x28]
    rdx = v9412;

    // 0x180f2225b: add rax, rdx
    rax = t92;

    // 0x180f2225e: sub r10, rdx
    r10 = t93;

    // 0x180f22261: sub r15, rdx
    r15 = t94;

    // 0x180f22264: imul r10, qword ptr [rbp - 0x10]
    r10 = v9448;

    // 0x180f22269: add rax, r10
    rax = t95;

    // 0x180f2226c: sub r15, r10
    r15 = t96;

    // 0x180f22274: add r15, rax
    r15 = v9468;

    // 0x180f22281: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2807;

    // 0x180f22288: mov r12, qword ptr [rbp - 0x198]
    r12 = v3805;

    // 0x180f2228f: sub r12, rax
    r12 = t97;

    // 0x180f22292: imul r12, qword ptr [rbp - 0x20]
    r12 = t98;

    // 0x180f22297: add r12, rax
    r12 = t99;

    // 0x180f222a7: sub rax, r12
    rax = t100;

    // 0x180f222b4: add r8, rax
    r8 = t101;

    // 0x180f222b7: mov rax, qword ptr [rbp - 0xb0]
    rax = v5729;

    // 0x180f222c5: mov r10, qword ptr [rbp - 0xa0]
    r10 = v6287;

    // 0x180f222d0: mov rcx, qword ptr [rbp - 0x138]
    rcx = v5384;

    // 0x180f222d7: add rax, rcx
    rax = v9572;

    // 0x180f222f2: add r11, rax
    r11 = v9582;

    // 0x180f222f5: mov rax, r11
    rax = v9603;

    // 0x180f22316: or r14, rdx
    r14 = v9640;

    // 0x180f22326: mov rsi, r14
    rsi = v9647;

    // 0x180f22331: mov rsi, rbx
    rsi = v9674;

    // 0x180f22338: add rsi, rcx
    rsi = v9663;

    // 0x180f22348: mov rsi, qword ptr [rbp - 0x150]
    rsi = v5442;

    // 0x180f22353: mov rdi, qword ptr [rbp - 0x148]
    rdi = v5551;

    // 0x180f2235d: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v5742;

    // 0x180f22368: mov r13, qword ptr [rbp - 0x140]
    r13 = v5787;

    // 0x180f2237b: mov r10, qword ptr [rbp - 0x120]
    r10 = v7179;

    // 0x180f223a0: or rax, r11
    rax = v9786;

    // 0x180f223ac: or rsi, rax
    rsi = v9807;

    // 0x180f223af: mov r10, qword ptr [rbp - 0x28]
    r10 = v8058;

    // 0x180f223b3: imul r8, r10
    r8 = v9548;

    // 0x180f223d1: mov r13, qword ptr [rbp - 0xd0]
    r13 = v3577;

    // 0x180f223ed: mov rdi, qword ptr [rbp - 0x1b8]
    rdi = v3786;

    // 0x180f223f4: sub rdi, r12
    rdi = t102;

    // 0x180f223f7: sub rdi, r8
    rdi = t103;

    // 0x180f223fa: add rdi, r9
    rdi = t104;

    // 0x180f22401: add rdi, rcx
    rdi = v9955;

    // 0x180f22412: mov rbx, qword ptr [rbp - 0x10]
    rbx = v8096;

    // 0x180f22416: imul rdi, rbx
    rdi = v9970;

    // 0x180f2241a: sub rax, r12
    rax = t105;

    // 0x180f2241d: sub rax, r8
    rax = t106;

    // 0x180f22420: sub rax, rdi
    rax = t107;

    // 0x180f2242d: add rcx, rax
    rcx = t108;

    // 0x180f22430: add r12, qword ptr [rbp - 0x68]
    r12 = t109;

    // 0x180f22434: add r12, r8
    r12 = t110;

    // 0x180f22437: add r12, rdi
    r12 = t111;

    // 0x180f22444: add rax, r12
    rax = t112;

    // 0x180f22447: mov r12, qword ptr [rbp - 8]
    r12 = v8913;

    // 0x180f2244f: add rax, rcx
    rax = v10053;

    // 0x180f22459: mov rax, qword ptr [rbp - 0x80]
    rax = v7276;

    // 0x180f2245d: mov r11, qword ptr [rbp - 0x40]
    r11 = v7615;

    // 0x180f22461: or rax, r11
    rax = t113;

    // 0x180f22464: or rax, qword ptr [rbp - 0x78]
    rax = t114;

    // 0x180f22468: or rax, qword ptr [rbp - 0x70]
    rax = t115;

    // 0x180f2246c: or rax, r12
    rax = v10104;

    // 0x180f2246f: mov rdx, r10
    rdx = v9835;

    // 0x180f22472: or rax, r10
    rax = t116;

    // 0x180f22475: or rax, rbx
    rax = t117;

    // 0x180f22478: mov rcx, rax
    rcx = v10127;

    // 0x180f22485: imul rax, rcx
    rax = t118;

    // 0x180f22493: add rcx, rax
    rcx = t119;

    // 0x180f22496: imul rcx, qword ptr [rbp - 0xe0]
    rcx = t120;

    // 0x180f224a5: mov rcx, qword ptr [rbp - 0x1c0]
    rcx = v3739;

    // 0x180f224ac: mov r10, qword ptr [rbp - 0xd8]
    r10 = v3780;

    // 0x180f224b3: sub rcx, r10
    rcx = v10167;

    // 0x180f224cd: mov rdi, qword ptr [rbp - 0x1a0]
    rdi = v4106;

    // 0x180f224d4: or rdi, qword ptr [rbp - 0x1c8]
    rdi = v3282;

    // 0x180f224db: mov r9, qword ptr [rbp - 0x188]
    r9 = v4532;

    // 0x180f224e9: mov r8, qword ptr [rbp - 0x1a8]
    r8 = v4395;

    // 0x180f22500: or r9, r12
    r9 = v10061;

    // 0x180f22507: add r9, r10
    r9 = v10169;

    // 0x180f22511: mov rax, qword ptr [rbp - 0x58]
    rax = v3297;

    // 0x180f22515: mov r15, qword ptr [rbp - 0xb8]
    r15 = v4928;

    // 0x180f2251c: sub rax, r15
    rax = v10287;

    // 0x180f2251f: mov r10, qword ptr [rbp - 0x20]
    r10 = v8810;

    // 0x180f22523: or r10, rdx
    r10 = t121;

    // 0x180f22526: mov r9, rdx
    r9 = v10118;

    // 0x180f2252d: mov rcx, qword ptr [rbp - 0x178]
    rcx = v5029;

    // 0x180f22534: sub rcx, r10
    rcx = v10314;

    // 0x180f22537: add rcx, r14
    rcx = v9647;

    // 0x180f2253e: add rcx, rsi
    rcx = v10324;

    // 0x180f22541: mov rdx, r15
    rdx = v10289;

    // 0x180f22544: add rdx, r10
    rdx = v10310;

    // 0x180f22547: sub rax, r10
    rax = v10291;

    // 0x180f2254a: imul rcx, rbx
    rcx = v10339;

    // 0x180f2254e: add rdx, rcx
    rdx = v10365;

    // 0x180f22554: mov r10, r12
    r10 = v10061;

    // 0x180f2255b: add rax, rdx
    rax = v10369;

    // 0x180f2255e: mov r12, r13
    r12 = v9891;

    // 0x180f22568: mov rax, rdi
    rax = v10207;

    // 0x180f2256b: or rax, r10
    rax = v10385;

    // 0x180f2256e: or rax, r8
    rax = v10223;

    // 0x180f22571: or rax, qword ptr [rbp - 0x1b0]
    rax = v4669;

    // 0x180f22578: mov rcx, rax
    rcx = v10428;

    // 0x180f2257b: mov rax, qword ptr [rbp - 0x1d0]
    rax = v3765;

    // 0x180f22582: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5691;

    // 0x180f2258d: add rax, rdx
    rax = v10439;

    // 0x180f22597: mov rcx, qword ptr [rbp - 0x90]
    rcx = v7092;

    // 0x180f2259e: mov rdx, qword ptr [rbp - 0x88]
    rdx = v7569;

    // 0x180f225a5: sub rdx, rcx
    rdx = t122;

    // 0x180f225b2: add rax, rdx
    rax = t123;

    // 0x180f225b5: imul rax, qword ptr [rbp - 0x30]
    rax = t124;

    // 0x180f225ba: add rax, rcx
    rax = t125;

    // 0x180f225c7: sub rcx, rax
    rcx = t126;

    // 0x180f225ca: imul rcx, r11
    rcx = v10508;

    // 0x180f225ce: add rax, qword ptr [rbp - 0xe8]
    rax = t127;

    // 0x180f225df: add rdx, rax
    rdx = t128;

    // 0x180f225e2: add rdx, rcx
    rdx = t129;

    // 0x180f225f6: imul rcx, qword ptr [rbp - 0x60]
    rcx = v10557;

    // 0x180f22608: imul rax, qword ptr [rbp - 0x48]
    rax = t130;

    // 0x180f2260d: sub rcx, rax
    rcx = t131;

    // 0x180f2261a: add rdx, rcx
    rdx = t132;

    // 0x180f2261d: imul rdx, r9
    rdx = v10587;

    // 0x180f22621: sub rcx, rdx
    rcx = t133;

    // 0x180f2262e: add rsi, rcx
    rsi = t134;

    // 0x180f22631: imul rsi, rbx
    rsi = v10609;

    // 0x180f22635: sub rcx, rsi
    rcx = t135;

    // 0x180f22642: add rdi, rcx
    rdi = t136;

    // 0x180f22649: add rax, qword ptr [rbp - 0x1d8]
    rax = t137;

    // 0x180f22650: add rax, rdx
    rax = t138;

    // 0x180f22653: add rax, rsi
    rax = t139;

    // 0x180f22656: add rax, rdi
    rax = v10659;

    // 0x180f22663: add rcx, rax
    rcx = t140;

    // 0x180f22666: add rcx, qword ptr [rbp - 0x38]
    rcx = t141;

    // 0x180f22671: pop rbp
    rbp = v2057;

    // 0x1803da367: mov rsp, r12
    rsp = v10399;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8983;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v9488;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v10067;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v10152;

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
    r13 = v10268;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v10391;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v10453;

    // 0x180005711: mov rax, rcx
    rax = v10733;

    // 0x18000571e: mov rsi, rcx
    rsi = v10733;

    // 0x180005721: imul rsi, r8
    rsi = t142;

    // 0x180005725: mov r9, rsi
    r9 = v10835;

    // 0x180005728: shr r9, 0x20
    r9 = t143;

    // 0x18000572c: mov rcx, rsi
    rcx = v10835;

    // 0x18000572f: shr rcx, 0x3c
    rcx = t144;

    // 0x180005733: shr r9, cl
    r9 = t145;

    // 0x18000573f: xor rsi, r9
    rsi = t146;

    // 0x180005742: imul rsi, r8
    rsi = t147;

    // 0x180005746: xor rsi, rax
    rsi = t148;

    // 0x180005749: movabs r9, 0xfeed422b32105bbe
    r9 = 0xfeed422b32105bbe;

    // 0x180005771: imul r10, rsi
    r10 = t149;

    // 0x18000577f: xor r11, r10
    r11 = t150;

    // 0x1800057f6: imul r8, rsi
    r8 = t151;

    // 0x1800057fa: xor rax, r9
    rax = t152;

    // 0x1800057fd: xor rax, r8
    rax = t153;

    // 0x180005800: imul rcx, rsi
    rcx = t154;

    // 0x18000580b: sub r8, rcx
    r8 = t155;

    // 0x18000580e: mov rcx, rax
    rcx = v10931;

    // 0x180005815: pop rdi
    rdi = v10719;

    // 0x180005816: pop rsi
    rsi = v10761;
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t156;
    *(uint8_t*)0x7fff001fee4e = t157;
    *(uint8_t*)0x7fff001fee4d = t158;
    *(uint8_t*)0x7fff001fee4c = t159;
    *(uint8_t*)0x7fff001fee4b = t160;
    *(uint8_t*)0x7fff001fee4a = t161;
    *(uint8_t*)0x7fff001fee49 = t162;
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
    *(uint8_t*)0x7fff001fee7f = t163;
    *(uint8_t*)0x7fff001fee7e = t164;
    *(uint8_t*)0x7fff001fee7d = t165;
    *(uint8_t*)0x7fff001fee7c = t166;
    *(uint8_t*)0x7fff001fee7b = t167;
    *(uint8_t*)0x7fff001fee7a = t168;
    *(uint8_t*)0x7fff001fee79 = t169;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t170;
    *(uint8_t*)0x7fff001fee26 = t171;
    *(uint8_t*)0x7fff001fee25 = t172;
    *(uint8_t*)0x7fff001fee24 = t173;
    *(uint8_t*)0x7fff001fee23 = t174;
    *(uint8_t*)0x7fff001fee22 = t175;
    *(uint8_t*)0x7fff001fee21 = t176;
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
    *(uint8_t*)0x7fff001feebf = t177;
    *(uint8_t*)0x7fff001feebe = t178;
    *(uint8_t*)0x7fff001feebd = t179;
    *(uint8_t*)0x7fff001feebc = t180;
    *(uint8_t*)0x7fff001feebb = t181;
    *(uint8_t*)0x7fff001feeba = t182;
    *(uint8_t*)0x7fff001feeb9 = t183;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t184;
    *(uint8_t*)0x7fff001feec6 = t185;
    *(uint8_t*)0x7fff001feec5 = t186;
    *(uint8_t*)0x7fff001feec4 = t187;
    *(uint8_t*)0x7fff001feec3 = t188;
    *(uint8_t*)0x7fff001feec2 = t189;
    *(uint8_t*)0x7fff001feec1 = t190;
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
    *(uint8_t*)0x7fff001feee7 = t191;
    *(uint8_t*)0x7fff001feee6 = t192;
    *(uint8_t*)0x7fff001feee5 = t193;
    *(uint8_t*)0x7fff001feee4 = t194;
    *(uint8_t*)0x7fff001feee3 = t195;
    *(uint8_t*)0x7fff001feee2 = t196;
    *(uint8_t*)0x7fff001feee1 = t197;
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
    *(uint8_t*)0x7fff001feeff = t198;
    *(uint8_t*)0x7fff001feefe = t199;
    *(uint8_t*)0x7fff001feefd = t200;
    *(uint8_t*)0x7fff001feefc = t201;
    *(uint8_t*)0x7fff001feefb = t202;
    *(uint8_t*)0x7fff001feefa = t203;
    *(uint8_t*)0x7fff001feef9 = t204;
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
    *(uint8_t*)0x7fff001fef0f = t205;
    *(uint8_t*)0x7fff001fef0e = t206;
    *(uint8_t*)0x7fff001fef0d = t207;
    *(uint8_t*)0x7fff001fef0c = t208;
    *(uint8_t*)0x7fff001fef0b = t209;
    *(uint8_t*)0x7fff001fef0a = t210;
    *(uint8_t*)0x7fff001fef09 = t211;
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
    *(uint8_t*)0x7fff001fef37 = t212;
    *(uint8_t*)0x7fff001fef36 = t213;
    *(uint8_t*)0x7fff001fef35 = t214;
    *(uint8_t*)0x7fff001fef34 = t215;
    *(uint8_t*)0x7fff001fef33 = t216;
    *(uint8_t*)0x7fff001fef32 = t217;
    *(uint8_t*)0x7fff001fef31 = t218;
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
    *(uint8_t*)0x7fff001fef67 = t219;
    *(uint8_t*)0x7fff001fef66 = t220;
    *(uint8_t*)0x7fff001fef65 = t221;
    *(uint8_t*)0x7fff001fef64 = t222;
    *(uint8_t*)0x7fff001fef63 = t223;
    *(uint8_t*)0x7fff001fef62 = t224;
    *(uint8_t*)0x7fff001fef61 = t225;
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
    *(uint8_t*)0x7fff001fef7f = t226;
    *(uint8_t*)0x7fff001fef7e = t227;
    *(uint8_t*)0x7fff001fef7d = t228;
    *(uint8_t*)0x7fff001fef7c = t229;
    *(uint8_t*)0x7fff001fef7b = t230;
    *(uint8_t*)0x7fff001fef7a = t231;
    *(uint8_t*)0x7fff001fef79 = t232;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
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
    *(uint8_t*)0x7fff001fefbf = t233;
    *(uint8_t*)0x7fff001fefbe = t234;
    *(uint8_t*)0x7fff001fefbd = t235;
    *(uint8_t*)0x7fff001fefbc = t236;
    *(uint8_t*)0x7fff001fefbb = t237;
    *(uint8_t*)0x7fff001fefba = t238;
    *(uint8_t*)0x7fff001fefb9 = t239;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803d63fd: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18166fb3d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18166fb4e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180f20e06: push rbp
    *(uint8_t*)0x7fff001fee37 = t233;
    *(uint8_t*)0x7fff001fee36 = t234;
    *(uint8_t*)0x7fff001fee35 = t235;
    *(uint8_t*)0x7fff001fee34 = t236;
    *(uint8_t*)0x7fff001fee33 = t237;
    *(uint8_t*)0x7fff001fee32 = t238;
    *(uint8_t*)0x7fff001fee31 = t239;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180f20e19: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xf0;
    *(uint64_t*)0x7fff001fedc8 = v2792;

    // 0x180f20ec4: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2961;

    // 0x180f20ed2: mov qword ptr [rbp - 0x160], r14
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v2852;

    // 0x180f20f01: mov qword ptr [rbp - 0x168], rbx
    *(uint8_t*)0x7fff001feccf = 0x46;
    *(uint8_t*)0x7fff001fecce = 0xe4;
    *(uint8_t*)0x7fff001feccd = 0xdd;
    *(uint8_t*)0x7fff001feccc = 0x21;
    *(uint8_t*)0x7fff001feccb = 0xda;
    *(uint8_t*)0x7fff001fecca = 0xa7;
    *(uint8_t*)0x7fff001fecc9 = 0xc9;
    *(uint64_t*)0x7fff001fecc8 = v2937;

    // 0x180f20f15: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3065;

    // 0x180f20f67: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3170;

    // 0x180f20f7b: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x59;
    *(uint8_t*)0x7fff001fee1e = 0x2;
    *(uint8_t*)0x7fff001fee1d = 0x41;
    *(uint8_t*)0x7fff001fee1c = 0xb;
    *(uint8_t*)0x7fff001fee1b = 0xb4;
    *(uint8_t*)0x7fff001fee1a = 0x37;
    *(uint8_t*)0x7fff001fee19 = 0xf1;
    *(uint64_t*)0x7fff001fee18 = v2807;

    // 0x180f20f7f: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x888257ac941bbdd8;

    // 0x180f20f88: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3220;

    // 0x180f20f98: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x1312e703591b40aa;

    // 0x180f20f9e: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3252;

    // 0x180f20fae: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x1312e703591b40a9;

    // 0x180f20fb4: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v3282;

    // 0x180f21033: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3297;

    // 0x180f21056: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v3344;

    // 0x180f210cf: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f210df: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3627;

    // 0x180f210f8: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v3577;

    // 0x180f21103: mov qword ptr [rbp - 0x1d8], r8
    *(uint8_t*)0x7fff001fec5f = 0x8;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x8d;
    *(uint8_t*)0x7fff001fec5c = 0x27;
    *(uint8_t*)0x7fff001fec5b = 0xb8;
    *(uint8_t*)0x7fff001fec5a = 0xbe;
    *(uint8_t*)0x7fff001fec59 = 0x1c;
    *(uint64_t*)0x7fff001fec58 = v3668;

    // 0x180f2110d: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x4d;
    *(uint8_t*)0x7fff001fed4e = 0xc5;
    *(uint8_t*)0x7fff001fed4d = 0x2f;
    *(uint8_t*)0x7fff001fed4c = 0x74;
    *(uint8_t*)0x7fff001fed4b = 0xf4;
    *(uint8_t*)0x7fff001fed4a = 0x6a;
    *(uint8_t*)0x7fff001fed49 = 0x93;
    *(uint64_t*)0x7fff001fed48 = v3687;

    // 0x180f21118: mov qword ptr [rbp - 0x170], r8
    *(uint8_t*)0x7fff001fecc7 = t240;
    *(uint8_t*)0x7fff001fecc6 = t241;
    *(uint8_t*)0x7fff001fecc5 = t242;
    *(uint8_t*)0x7fff001fecc4 = t243;
    *(uint8_t*)0x7fff001fecc3 = t244;
    *(uint8_t*)0x7fff001fecc2 = t245;
    *(uint8_t*)0x7fff001fecc1 = t246;
    *(uint64_t*)0x7fff001fecc0 = v3700;

    // 0x180f21123: mov qword ptr [rbp - 0x180], r8
    *(uint8_t*)0x7fff001fecb7 = t247;
    *(uint8_t*)0x7fff001fecb6 = t248;
    *(uint8_t*)0x7fff001fecb5 = t249;
    *(uint8_t*)0x7fff001fecb4 = t250;
    *(uint8_t*)0x7fff001fecb3 = t251;
    *(uint8_t*)0x7fff001fecb2 = t252;
    *(uint8_t*)0x7fff001fecb1 = t253;
    *(uint64_t*)0x7fff001fecb0 = v3713;

    // 0x180f21131: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t254;
    *(uint8_t*)0x7fff001fed56 = t255;
    *(uint8_t*)0x7fff001fed55 = t256;
    *(uint8_t*)0x7fff001fed54 = t257;
    *(uint8_t*)0x7fff001fed53 = t258;
    *(uint8_t*)0x7fff001fed52 = t259;
    *(uint8_t*)0x7fff001fed51 = t260;
    *(uint64_t*)0x7fff001fed50 = v3726;

    // 0x180f2113f: mov qword ptr [rbp - 0x1c0], r8
    *(uint8_t*)0x7fff001fec77 = t261;
    *(uint8_t*)0x7fff001fec76 = t262;
    *(uint8_t*)0x7fff001fec75 = t263;
    *(uint8_t*)0x7fff001fec74 = t264;
    *(uint8_t*)0x7fff001fec73 = t265;
    *(uint8_t*)0x7fff001fec72 = t266;
    *(uint8_t*)0x7fff001fec71 = t267;
    *(uint64_t*)0x7fff001fec70 = v3739;

    // 0x180f2114d: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t268;
    *(uint8_t*)0x7fff001fedae = t269;
    *(uint8_t*)0x7fff001fedad = t270;
    *(uint8_t*)0x7fff001fedac = t271;
    *(uint8_t*)0x7fff001fedab = t272;
    *(uint8_t*)0x7fff001fedaa = t273;
    *(uint8_t*)0x7fff001feda9 = t274;
    *(uint64_t*)0x7fff001feda8 = v3752;

    // 0x180f2115b: mov qword ptr [rbp - 0x1d0], r8
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v3765;

    // 0x180f2117e: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0x43;
    *(uint8_t*)0x7fff001fec7e = 0xf5;
    *(uint8_t*)0x7fff001fec7d = 0x3e;
    *(uint8_t*)0x7fff001fec7c = 0xef;
    *(uint8_t*)0x7fff001fec7b = 0x8e;
    *(uint8_t*)0x7fff001fec7a = 0xa1;
    *(uint8_t*)0x7fff001fec79 = 0xfe;
    *(uint64_t*)0x7fff001fec78 = v3786;

    // 0x180f21188: mov qword ptr [rbp - 0x198], r8
    *(uint8_t*)0x7fff001fec9f = t275;
    *(uint8_t*)0x7fff001fec9e = t276;
    *(uint8_t*)0x7fff001fec9d = t277;
    *(uint8_t*)0x7fff001fec9c = t278;
    *(uint8_t*)0x7fff001fec9b = t279;
    *(uint8_t*)0x7fff001fec9a = t280;
    *(uint8_t*)0x7fff001fec99 = t281;
    *(uint64_t*)0x7fff001fec98 = v3805;

    // 0x180f211ad: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3780;

    // 0x180f211b7: cmp rcx, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f211e0: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v3537;

    // 0x180f211ef: cmp r11, rbx
    *(bytes<0>*)<sym> = v3950;

    // 0x180f2121a: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v4011;

    // 0x180f21261: mov qword ptr [rbp - 0x1a0], rbx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v4106;

    // 0x180f21268: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4104;

    // 0x180f21278: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4102;

    // 0x180f21293: cmp rdi, rcx
    *(bytes<0>*)<sym> = v4186;

    // 0x180f2129c: cmp rcx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180f21316: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f2131c: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4382;

    // 0x180f21327: mov qword ptr [rbp - 0x1a8], rdi
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v4395;

    // 0x180f2133e: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4242;

    // 0x180f21367: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x96;
    *(uint8_t*)0x7fff001fed0e = 0x3a;
    *(uint8_t*)0x7fff001fed0d = 0xd;
    *(uint8_t*)0x7fff001fed0c = 0x9a;
    *(uint8_t*)0x7fff001fed0b = 0x14;
    *(uint8_t*)0x7fff001fed0a = 0x8;
    *(uint8_t*)0x7fff001fed09 = 0xe5;
    *(uint64_t*)0x7fff001fed08 = v4296;

    // 0x180f2137f: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f21385: mov dword ptr [rbp - 0xa8], eax
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint8_t*)0x7fff001fed88 = 0x1;
    *(uint32_t*)0x7fff001fed88 = 0x1;

    // 0x180f21392: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v4532;

    // 0x180f213d3: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f213d9: mov dword ptr [rbp - 0xa4], eax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint32_t*)0x7fff001fed8c = 0x1;

    // 0x180f213e6: mov qword ptr [rbp - 0x190], rdi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v4636;

    // 0x180f21400: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v4669;

    // 0x180f21444: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v4744;

    // 0x180f21474: mov qword ptr [r10 + r8], r11
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint64_t*)0x7fff001ff068 = v4813;

    // 0x180f214be: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4928;

    // 0x180f214eb: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v4687;

    // 0x180f21510: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v5029;

    // 0x180f21531: cmp rsi, rdx
    *(bytes<0>*)<sym> = v5074;

    // 0x180f21538: cmp rdx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180f21554: mov qword ptr [rdx + rcx], r9
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x0;
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint64_t*)0x7fff001ff050 = v5128;

    // 0x180f21590: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v5211;

    // 0x180f21613: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v5388;

    // 0x180f2162d: mov qword ptr [rbp - 0x138], r13
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v5384;

    // 0x180f21644: cmp rsi, r8
    *(bytes<0>*)<sym> = v5358;

    // 0x180f2164b: cmp rcx, r8
    *(bytes<0>*)<sym> = v5415;

    // 0x180f2165c: cmp rdi, rax
    *(bytes<0>*)<sym> = v5442;

    // 0x180f21662: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v5442;

    // 0x180f2166b: mov qword ptr [rbp - 0x80], rbx
    *(uint64_t*)0x7fff001fedb0 = v5502;

    // 0x180f216ad: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = 0x39;
    *(uint8_t*)0x7fff001fed26 = 0x34;
    *(uint8_t*)0x7fff001fed25 = 0xa;
    *(uint8_t*)0x7fff001fed24 = 0xec;
    *(uint8_t*)0x7fff001fed23 = 0xd4;
    *(uint8_t*)0x7fff001fed22 = 0x6a;
    *(uint8_t*)0x7fff001fed21 = 0x3c;
    *(uint64_t*)0x7fff001fed20 = v5614;

    // 0x180f216c1: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v5493;

    // 0x180f216ce: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v5551;

    // 0x180f216df: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5691;

    // 0x180f216f3: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5729;

    // 0x180f21704: cmp r8, rax
    *(bytes<0>*)<sym> = v5742;

    // 0x180f2170a: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5742;

    // 0x180f2171f: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v5787;

    // 0x180f21733: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v5818;

    // 0x180f2173e: cmp rax, rdx
    *(bytes<0>*)<sym> = v5839;

    // 0x180f21761: mov dword ptr [rbp - 0xa0], esi
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x180f21889: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6287;

    // 0x180f218b6: cmp rax, qword ptr [rbp - 0xc0]
    *(bytes<0>*)<sym> = v6318;

    // 0x180f218f9: cmp rax, rcx
    *(bytes<0>*)<sym> = v6368;

    // 0x180f21902: cmp rcx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180f21a2b: mov qword ptr [rbp - 8], rbx
    *(uint64_t*)0x7fff001fee28 = v6302;

    // 0x180f21ae2: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v7020;

    // 0x180f21b20: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x96;
    *(uint8_t*)0x7fff001feda6 = 0xea;
    *(uint8_t*)0x7fff001feda5 = 0x48;
    *(uint8_t*)0x7fff001feda4 = 0x70;
    *(uint8_t*)0x7fff001feda3 = 0x73;
    *(uint8_t*)0x7fff001feda2 = 0x41;
    *(uint8_t*)0x7fff001feda1 = 0x47;
    *(uint64_t*)0x7fff001feda0 = v7092;

    // 0x180f21b61: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v7179;

    // 0x180f21b6b: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v7192;

    // 0x180f21b79: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v7212;

    // 0x180f21bb0: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7276;

    // 0x180f21bf5: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7363;

    // 0x180f21c34: mov qword ptr [rcx + rsi], r13
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x0;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x0;
    *(uint8_t*)0x7fff001ff071 = 0x0;
    *(uint64_t*)0x7fff001ff070 = v6797;

    // 0x180f21c4e: cmp r10, rcx
    *(bytes<0>*)<sym> = t282;

    // 0x180f21c54: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7482;

    // 0x180f21c61: and edi, eax
    *(bytes<0>*)<sym> = t283;

    // 0x180f21c63: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t284;
    *(uint8_t*)0x7fff001fee06 = t285;
    *(uint8_t*)0x7fff001fee05 = t286;
    *(uint8_t*)0x7fff001fee04 = t287;
    *(uint8_t*)0x7fff001fee03 = t288;
    *(uint8_t*)0x7fff001fee02 = t289;
    *(uint8_t*)0x7fff001fee01 = t290;
    *(uint64_t*)0x7fff001fee00 = v7500;

    // 0x180f21c96: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t291;
    *(uint8_t*)0x7fff001fedae = t292;
    *(uint8_t*)0x7fff001fedad = t293;
    *(uint8_t*)0x7fff001fedac = t294;
    *(uint8_t*)0x7fff001fedab = t295;
    *(uint8_t*)0x7fff001fedaa = t296;
    *(uint8_t*)0x7fff001feda9 = t297;
    *(uint64_t*)0x7fff001feda8 = v7569;

    // 0x180f21cc4: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7615;

    // 0x180f21da5: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0x4d;
    *(uint8_t*)0x7fff001fed2e = 0xfa;
    *(uint8_t*)0x7fff001fed2d = 0xdf;
    *(uint8_t*)0x7fff001fed2c = 0xdb;
    *(uint8_t*)0x7fff001fed2b = 0xb7;
    *(uint8_t*)0x7fff001fed2a = 0xf7;
    *(uint8_t*)0x7fff001fed29 = 0xf7;
    *(uint64_t*)0x7fff001fed28 = v7871;

    // 0x180f21dbe: mov qword ptr [rbp - 0xf8], r13
    *(uint8_t*)0x7fff001fed3f = 0xf7;
    *(uint8_t*)0x7fff001fed3e = 0xff;
    *(uint8_t*)0x7fff001fed3d = 0x72;
    *(uint8_t*)0x7fff001fed3c = 0xd9;
    *(uint8_t*)0x7fff001fed3b = 0xc7;
    *(uint8_t*)0x7fff001fed3a = 0x41;
    *(uint8_t*)0x7fff001fed39 = 0x63;
    *(uint64_t*)0x7fff001fed38 = v7597;

    // 0x180f21de8: mov dword ptr [rbp - 0x98], ecx
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x180f21e33: mov qword ptr [rcx + r11], rbx
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint64_t*)0x7fff001ff078 = v7229;

    // 0x180f21e4d: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8058;

    // 0x180f21e65: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8096;

    // 0x180f21ff4: cmp r13, rax
    *(bytes<0>*)<sym> = 0xc14ef94d7ec77ba4;

    // 0x180f22084: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t298;
    *(uint8_t*)0x7fff001fedfe = t299;
    *(uint8_t*)0x7fff001fedfd = t300;
    *(uint8_t*)0x7fff001fedfc = t301;
    *(uint8_t*)0x7fff001fedfb = t302;
    *(uint8_t*)0x7fff001fedfa = t303;
    *(uint8_t*)0x7fff001fedf9 = t304;
    *(uint64_t*)0x7fff001fedf8 = v8740;

    // 0x180f220b8: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t305;
    *(uint8_t*)0x7fff001fedee = t306;
    *(uint8_t*)0x7fff001feded = t307;
    *(uint8_t*)0x7fff001fedec = t308;
    *(uint8_t*)0x7fff001fedeb = t309;
    *(uint8_t*)0x7fff001fedea = t310;
    *(uint8_t*)0x7fff001fede9 = t311;
    *(uint64_t*)0x7fff001fede8 = v8792;

    // 0x180f220c0: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t312;
    *(uint8_t*)0x7fff001fee16 = t313;
    *(uint8_t*)0x7fff001fee15 = t314;
    *(uint8_t*)0x7fff001fee14 = t315;
    *(uint8_t*)0x7fff001fee13 = t316;
    *(uint8_t*)0x7fff001fee12 = t317;
    *(uint8_t*)0x7fff001fee11 = t318;
    *(uint64_t*)0x7fff001fee10 = v8810;

    // 0x180f22108: mov qword ptr [rbp - 8], r13
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v8913;

    // 0x180f22162: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f22191: cmp r12d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f2219a: test r9d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f221d8: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f221e6: mov qword ptr [rdi], rax
    *(uint8_t*)0x7fff001fee47 = t319;
    *(uint8_t*)0x7fff001fee46 = t320;
    *(uint8_t*)0x7fff001fee45 = t321;
    *(uint8_t*)0x7fff001fee44 = t322;
    *(uint8_t*)0x7fff001fee43 = t323;
    *(uint8_t*)0x7fff001fee42 = t324;
    *(uint8_t*)0x7fff001fee41 = t325;
    *(uint64_t*)0x7fff001fee40 = v9251;

    // 0x180f221e9: mov qword ptr [rdi + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t326;
    *(uint8_t*)0x7fff001fee7e = t327;
    *(uint8_t*)0x7fff001fee7d = t328;
    *(uint8_t*)0x7fff001fee7c = t329;
    *(uint8_t*)0x7fff001fee7b = t330;
    *(uint8_t*)0x7fff001fee7a = t331;
    *(uint8_t*)0x7fff001fee79 = t332;
    *(uint64_t*)0x7fff001fee78 = v8983;

    // 0x180f221f6: test r13d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f223ba: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f223c8: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f223d8: mov qword ptr [r13 + 0x78], r15
    *(uint8_t*)0x7fff001feebf = t333;
    *(uint8_t*)0x7fff001feebe = t334;
    *(uint8_t*)0x7fff001feebd = t335;
    *(uint8_t*)0x7fff001feebc = t336;
    *(uint8_t*)0x7fff001feebb = t337;
    *(uint8_t*)0x7fff001feeba = t338;
    *(uint8_t*)0x7fff001feeb9 = t339;
    *(uint64_t*)0x7fff001feeb8 = v9488;

    // 0x180f22452: mov qword ptr [r13 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t340;
    *(uint8_t*)0x7fff001feec6 = t341;
    *(uint8_t*)0x7fff001feec5 = t342;
    *(uint8_t*)0x7fff001feec4 = t343;
    *(uint8_t*)0x7fff001feec3 = t344;
    *(uint8_t*)0x7fff001feec2 = t345;
    *(uint8_t*)0x7fff001feec1 = t346;
    *(uint64_t*)0x7fff001feec0 = v10067;

    // 0x180f2249e: mov qword ptr [r13 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t347;
    *(uint8_t*)0x7fff001fef36 = t348;
    *(uint8_t*)0x7fff001fef35 = t349;
    *(uint8_t*)0x7fff001fef34 = t350;
    *(uint8_t*)0x7fff001fef33 = t351;
    *(uint8_t*)0x7fff001fef32 = t352;
    *(uint8_t*)0x7fff001fef31 = t353;
    *(uint64_t*)0x7fff001fef30 = v10152;

    // 0x180f224b8: cmp qword ptr [rbp - 0x108], 0
    *(bytes<0>*)<sym> = v7871;

    // 0x180f2250a: mov qword ptr [r13 + 0x138], r9
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint64_t*)0x7fff001fef78 = v10268;

    // 0x180f22561: mov qword ptr [r13 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v10391;

    // 0x180f22590: mov qword ptr [r13 + 0x190], rax
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v10453;

    // 0x180f225e5: mov qword ptr [r13 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t354;
    *(uint8_t*)0x7fff001fefde = t355;
    *(uint8_t*)0x7fff001fefdd = t356;
    *(uint8_t*)0x7fff001fefdc = t357;
    *(uint8_t*)0x7fff001fefdb = t358;
    *(uint8_t*)0x7fff001fefda = t359;
    *(uint8_t*)0x7fff001fefd9 = t360;
    *(uint64_t*)0x7fff001fefd8 = v10538;

    // 0x1803da36a: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xa3;
    *(uint64_t*)0x7fff001fee38 = 0x1803da36f;

    // 0x1803da377: call 0x18000570b
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xa3;
    *(uint64_t*)0x7fff001feff8 = 0x1803da37c;

    // 0x18000570b: push rsi
    *(uint8_t*)0x7fff001feff7 = t361;
    *(uint8_t*)0x7fff001feff6 = t362;
    *(uint8_t*)0x7fff001feff5 = t363;
    *(uint8_t*)0x7fff001feff4 = t364;
    *(uint8_t*)0x7fff001feff3 = t365;
    *(uint8_t*)0x7fff001feff2 = t366;
    *(uint8_t*)0x7fff001feff1 = t367;
    *(uint64_t*)0x7fff001feff0 = v10761;

    // 0x18000570c: push rdi
    *(uint8_t*)0x7fff001fefef = t368;
    *(uint8_t*)0x7fff001fefee = t369;
    *(uint8_t*)0x7fff001fefed = t370;
    *(uint8_t*)0x7fff001fefec = t371;
    *(uint8_t*)0x7fff001fefeb = t372;
    *(uint8_t*)0x7fff001fefea = t373;
    *(uint8_t*)0x7fff001fefe9 = t374;
    *(uint64_t*)0x7fff001fefe8 = v10719;

    // 0x180005736: test rdx, rdx
    *(bytes<0>*)<sym> = v10735;

    // 0x180005782: cmp rdx, r11
    *(bytes<0>*)<sym> = t375;

    // 0x20c12be74af6edd6: add byte ptr [rax], al
    *(uint8_t*)0xfeed422b32105bbe = t376;
    *(uint8_t*)0xfeed422b32105bbe = t376;

    // 0x20c12be74af6edd8: add byte ptr [rax], al
    *(uint8_t*)0xfeed422b32105bbe = t377;
    *(uint8_t*)0xfeed422b32105bbe = t377;

    // 0x20c12be74af6edda: add byte ptr [rax], al
    *(uint8_t*)0xfeed422b32105bbe = t378;
    *(uint8_t*)0xfeed422b32105bbe = t378;

    // 0x20c12be74af6eddc: add byte ptr [rax], al
    *(uint8_t*)0xfeed422b32105bbe = t379;
    *(uint8_t*)0xfeed422b32105bbe = t379;

    // 0x20c12be74af6edde: add byte ptr [rax], al
    *(uint8_t*)0xfeed422b32105bbe = t380;
    *(uint8_t*)0xfeed422b32105bbe = t380;

    // 0x20c12be74af6ede0: add byte ptr [rax], al
    *(uint8_t*)0xfeed422b32105bbe = t381;
    *(uint8_t*)0xfeed422b32105bbe = t381;

    // 0x20c12be74af6ede2: add byte ptr [rax], al
    *(uint8_t*)0xfeed422b32105bbe = t382;
    *(uint8_t*)0xfeed422b32105bbe = t382;

    // 0x20c12be74af6ede4: add byte ptr [rax], al
    *(uint8_t*)0xfeed422b32105bbe = t383;
    *(uint8_t*)0xfeed422b32105bbe = t383;

    // 0x20c12be74af6ede6: add byte ptr [rax], al
    *(uint8_t*)0xfeed422b32105bbe = t384;
    *(uint8_t*)0xfeed422b32105bbe = t384;

    // 0x20c12be74af6ede8: add byte ptr [rax], al
    *(uint8_t*)0xfeed422b32105bbe = t385;
    *(uint8_t*)0xfeed422b32105bbe = t385;

    // 0x20c12be74af6edea: add byte ptr [rax], al
    *(uint8_t*)0xfeed422b32105bbe = t386;
    *(uint8_t*)0xfeed422b32105bbe = t386;

    // 0x20c12be74af6edec: add byte ptr [rax], al
    *(uint8_t*)0xfeed422b32105bbe = t387;
    *(uint8_t*)0xfeed422b32105bbe = t387;

    // 0x20c12be74af6edee: add byte ptr [rax], al
    *(uint8_t*)0xfeed422b32105bbe = t388;
    *(uint8_t*)0xfeed422b32105bbe = t388;

    // 0x20c12be74af6edf0: add byte ptr [rax], al
    *(uint8_t*)0xfeed422b32105bbe = t389;
    *(uint8_t*)0xfeed422b32105bbe = t389;

    // 0x20c12be74af6edf2: add byte ptr [rax], al
    *(uint8_t*)0xfeed422b32105bbe = t390;
    *(uint8_t*)0xfeed422b32105bbe = t390;

    // 0x20c12be74af6edf4: add byte ptr [rax], al
    *(uint8_t*)0xfeed422b32105bbe = t391;
    *(uint8_t*)0xfeed422b32105bbe = t391;

    // 0x20c12be74af6edf6: add byte ptr [rax], al
    *(uint8_t*)0xfeed422b32105bbe = t392;
    *(uint8_t*)0xfeed422b32105bbe = t392;

    // 0x20c12be74af6edf8: add byte ptr [rax], al
    *(uint8_t*)0xfeed422b32105bbe = t393;
    *(uint8_t*)0xfeed422b32105bbe = t393;

    // 0x20c12be74af6edfa: add byte ptr [rax], al
    *(uint8_t*)0xfeed422b32105bbe = t394;
    *(uint8_t*)0xfeed422b32105bbe = t394;

    // 0x20c12be74af6edfc: add byte ptr [rax], al
    *(uint8_t*)0xfeed422b32105bbe = t395;
    *(uint8_t*)0xfeed422b32105bbe = t395;

    // 0x20c12be74af6edfe: add byte ptr [rax], al
    *(uint8_t*)0xfeed422b32105bbe = t396;
    *(uint8_t*)0xfeed422b32105bbe = t396;

    // 0x20c12be74af6ee00: add byte ptr [rax], al
    *(uint8_t*)0xfeed422b32105bbe = t397;
    *(uint8_t*)0xfeed422b32105bbe = t397;

    // 0x20c12be74af6ee02: add byte ptr [rax], al
    *(uint8_t*)0xfeed422b32105bbe = t398;
    *(uint8_t*)0xfeed422b32105bbe = t398;

    // 0x20c12be74af6ee04: add byte ptr [rax], al
    *(uint8_t*)0xfeed422b32105bbe = t399;
    *(uint8_t*)0xfeed422b32105bbe = t399;

    // 0x20c12be74af6ee06: add byte ptr [rax], al
    *(uint8_t*)0xfeed422b32105bbe = t400;
    *(uint8_t*)0xfeed422b32105bbe = t400;

    // 0x20c12be74af6ee08: add byte ptr [rax], al
    *(uint8_t*)0xfeed422b32105bbe = t401;
    *(uint8_t*)0xfeed422b32105bbe = t401;

    // 0x20c12be74af6ee0a: add byte ptr [rax], al
    *(uint8_t*)0xfeed422b32105bbe = t402;
    *(uint8_t*)0xfeed422b32105bbe = t402;

    // 0x20c12be74af6ee0c: add byte ptr [rax], al
    *(uint8_t*)0xfeed422b32105bbe = t403;
    *(uint8_t*)0xfeed422b32105bbe = t403;

    // 0x20c12be74af6ee0e: add byte ptr [rax], al
    *(uint8_t*)0xfeed422b32105bbe = t404;
    *(uint8_t*)0xfeed422b32105bbe = t404;

    // 0x20c12be74af6ee10: add byte ptr [rax], al
    *(uint8_t*)0xfeed422b32105bbe = t405;
    *(uint8_t*)0xfeed422b32105bbe = t405;

    // 0x20c12be74af6ee12: add byte ptr [rax], al
    *(uint8_t*)0xfeed422b32105bbe = t406;
    *(uint8_t*)0xfeed422b32105bbe = t406;

    // 0x20c12be74af6ee14: add byte ptr [rax], al
    *(uint8_t*)0xfeed422b32105bbe = t407;
    *(uint8_t*)0xfeed422b32105bbe = t407;

    // 0x20c12be74af6ee16: add byte ptr [rax], al
    *(uint8_t*)0xfeed422b32105bbe = t408;
    *(uint8_t*)0xfeed422b32105bbe = t408;

    // 0x20c12be74af6ee18: add byte ptr [rax], al
    *(uint8_t*)0xfeed422b32105bbe = t409;
    *(uint8_t*)0xfeed422b32105bbe = t409;

    // 0x20c12be74af6ee1a: add byte ptr [rax], al
    *(uint8_t*)0xfeed422b32105bbe = t410;
    *(uint8_t*)0xfeed422b32105bbe = t410;

    // 0x20c12be74af6ee1c: add byte ptr [rax], al
    *(uint8_t*)0xfeed422b32105bbe = t411;
    *(uint8_t*)0xfeed422b32105bbe = t411;

    // 0x20c12be74af6ee1e: add byte ptr [rax], al
    *(uint8_t*)0xfeed422b32105bbe = t412;
    *(uint8_t*)0xfeed422b32105bbe = t412;

    // 0x20c12be74af6ee20: add byte ptr [rax], al
    *(uint8_t*)0xfeed422b32105bbe = t413;
    *(uint8_t*)0xfeed422b32105bbe = t413;

    // 0x20c12be74af6ee22: add byte ptr [rax], al
    *(uint8_t*)0xfeed422b32105bbe = t414;
    *(uint8_t*)0xfeed422b32105bbe = t414;

    // 0x20c12be74af6ee24: add byte ptr [rax], al
    *(uint8_t*)0xfeed422b32105bbe = t415;
    *(uint8_t*)0xfeed422b32105bbe = t415;

    // 0x20c12be74af6ee26: add byte ptr [rax], al
    *(uint8_t*)0xfeed422b32105bbe = t416;
    *(uint8_t*)0xfeed422b32105bbe = t416;
```
