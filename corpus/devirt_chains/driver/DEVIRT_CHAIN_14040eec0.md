# Devirtualized pseudocode — chain driver_14040eec0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14040eec0` |
| seed | `0x7bcf98225b64af` |
| insns_emulated | `1132` |
| expected_insns | `997` |
| halt_reason | `cpu_fault=3 (disasm='int 0x29' va=0x1400931a4)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1400931a4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1009 |
| raw mem_writes | 1312 |
| stmts after lifting | 2321 |
| constant-only writes before fold | 1126 |
| constant-only writes after fold  | 1126 |
| byte-stores coalesced | 133 |
| stmts killed by DCE | 533 |
| CSE duplicate RHS avoided | 16 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.06 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xb5116c32
   rdx = 0x0
   r12 = 0x95b1b086bcec3dfe
   r13 = 0x40e2a45db0c1bf31
   rsp = 0x7fff001fef60
   rip = 0x1400931a4
```

## CSE common sub-expressions

```
    t1 = (v2831 * v2805)
    t2 = (v2844 * v2805)
    t3 = (v2852 * v2792)
    t4 = (v2865 ^ v2863)
    t5 = (v2869 * v2863)
    t6 = (v2880 >> 0x3c)
    t7 = (v2889 >> 0x20)
    t8 = (v2891 >> (zext<64>(extract<7:0>(v2882)) & 0x3f))
    t9 = (v2898 ^ v2876)
   t10 = (v2914 ^ v2912)
   t11 = (v2918 * v2912)
   t12 = (v2929 >> 0x3c)
   t13 = (v2938 >> 0x20)
   t14 = (v2940 >> (zext<64>(extract<7:0>(v2931)) & 0x3f))
   t15 = (v2905 * v2863)
   t16 = (v2947 ^ v2925)
   t17 = (v2958 * v2912)
   t18 = (v2954 ^ v2965)
   t19 = (v2976 ^ v2969)
   t20 = concat(0x0, ((v2990 == 0) ? 0x1 : 0x0))
   t21 = (v3018 ^ v3005)
   t22 = (v3020 * v3005)
   t23 = (v3031 >> 0x3c)
   t24 = (v3040 >> 0x20)
   t25 = (v3042 >> (zext<64>(extract<7:0>(v3033)) & 0x3f))
   t26 = (v3049 ^ v3027)
   t27 = (v3056 * v3005)
   t28 = (v3063 ^ v2965)
   t29 = (v3085 ^ v3067)
   t30 = concat(0x0, ((v3099 == 0) ? 0x1 : 0x0))
   t31 = (v3094 | v2985)
   t32 = concat(0x0, ((v3126 == 1) ? 0x1 : 0x0))
   t33 = (v3132 ^ v3130)
   t34 = (v3134 * v3130)
   t35 = (v3145 >> 0x3c)
   t36 = (v3154 >> 0x20)
   t37 = (v3156 >> (zext<64>(extract<7:0>(v3147)) & 0x3f))
   t38 = (v3163 ^ v3141)
   t39 = (v3170 * v3130)
   t40 = (v3177 ^ v2965)
   t41 = concat(0x0, ((v3203 == 0) ? 0x1 : 0x0))
   t42 = concat(0x0, ((v3203 == 1) ? 0x1 : 0x0))
   t43 = zext<?>(v3222)
   t44 = (v3241 + v2846)
   t45 = (v3243 * v3223)
   t46 = (v2842 + v3251)
   t47 = (v2846 + v3322)
   t48 = (v3324 - v3251)
   t49 = (v3737 ^ v3735)
   t50 = (v3741 * v3735)
   t51 = (v3752 >> 0x3c)
   t52 = (v3761 >> 0x20)
   t53 = (v3763 >> (zext<64>(extract<7:0>(v3754)) & 0x3f))
   t54 = (v3770 ^ v3748)
   t55 = (v3786 ^ v3784)
   t56 = (v3788 * v3784)
   t57 = (v3799 >> 0x3c)
   t58 = (v3808 >> 0x20)
   t59 = (v3810 >> (zext<64>(extract<7:0>(v3801)) & 0x3f))
   t60 = (v3777 * v3735)
   t61 = (v3817 ^ v3795)
   t62 = (v3828 * v3784)
   t63 = (v3835 ^ v3824)
   t64 = (v3848 ^ v3846)
   t65 = (v3861 * v3846)
   t66 = (v3872 >> 0x3c)
   t67 = (v3881 >> 0x20)
   t68 = (v3883 >> (zext<64>(extract<7:0>(v3874)) & 0x3f))
   t69 = (v3897 ^ v3839)
   t70 = (v3890 ^ v3868)
   t71 = (v3906 * v3846)
   t72 = (v3913 ^ v3824)
   t73 = (v3935 ^ v3928)
   t74 = (v3937 | v3899)
   t75 = (v3964 ^ v3962)
   t76 = (v3966 * v3962)
   t77 = (v3977 >> 0x3c)
   t78 = (v3986 >> 0x20)
   t79 = (v3988 >> (zext<64>(extract<7:0>(v3979)) & 0x3f))
   t80 = (v3995 ^ v3973)
   t81 = (v4002 * v3962)
   t82 = (v4009 ^ v3824)
   t83 = (v4020 ^ v4013)
   t84 = concat(0x0, ((v4034 == 1) ? 0x1 : 0x0))
   t85 = (v4430 ^ v4426)
   t86 = (v4432 * v4426)
   t87 = (v4443 >> 0x3c)
   t88 = (v4452 >> 0x20)
   t89 = (v4454 >> (zext<64>(extract<7:0>(v4445)) & 0x3f))
   t90 = (v4470 ^ v4468)
   t91 = (v4472 * v4468)
   t92 = (v4483 >> 0x3c)
   t93 = (v4492 >> 0x20)
   t94 = (v4494 >> (zext<64>(extract<7:0>(v4485)) & 0x3f))
   t95 = (v4461 ^ v4439)
   t96 = (v4508 * v4426)
   t97 = (v4501 ^ v4479)
   t98 = (v4519 * v4468)
   t99 = (v4515 ^ v4526)
  t100 = (v4539 ^ v4530)
  t101 = (v4550 ^ v4548)
  t102 = (v4552 * v4548)
  t103 = (v4563 >> 0x3c)
  t104 = (v4572 >> 0x20)
  t105 = (v4574 >> (zext<64>(extract<7:0>(v4565)) & 0x3f))
  t106 = (v4581 ^ v4559)
  t107 = (v4588 * v4548)
  t108 = (v4595 ^ v4537)
  t109 = (v4617 ^ v4599)
  t110 = (v4428 ^ v4626)
  t111 = (v4628 * v4626)
  t112 = (v4639 >> 0x3c)
  t113 = (v4648 >> 0x20)
  t114 = (v4650 >> (zext<64>(extract<7:0>(v4641)) & 0x3f))
  t115 = (v4619 | v4541)
  t116 = (v4657 ^ v4635)
  t117 = (v4671 * v4626)
  t118 = (v4678 ^ v4537)
  t119 = (v4689 ^ v4682)
  t120 = (v4691 | v4664)
  t121 = concat(0x0, ((v4751 == 1) ? 0x1 : 0x0))
  t122 = (v4029 | v3944)
  t123 = concat(0x0, ((v4852 == 0) ? 0x1 : 0x0))
  t124 = concat(0x0, (((v3099 == 0) ? 0x1 : 0x0) | v3002))
  t125 = concat(0x0, ((((v3099 == 0) ? 0x1 : 0x0) | v3002) | v3215))
  t126 = zext<?>(v4873)
  t127 = zext<?>(v4876)
  t128 = (v4877 | v4822)
  t129 = (v4891 * v4884)
  t130 = (v4897 + v4893)
  t131 = (v4899 * v2050)
  t132 = (v5052 * v5060)
  t133 = (v5076 - v5062)
  t134 = (v5062 + v5012)
  t135 = (v5130 * v5060)
  t136 = (v5138 + v5012)
  t137 = (v5179 - v5138)
  t138 = (v5193 + v5201)
  t139 = (v5068 - v5138)
  t140 = (v5151 + v5225)
  t141 = (v5217 - v5225)
  t142 = (v5275 + v5321)
  t143 = (v5325 + v5296)
  t144 = (v5350 * v5352)
  t145 = (v5354 + v5010)
  t146 = (v5354 + v5360)
  t147 = (v5392 + v5358)
  t148 = (v5410 + v5358)
  t149 = (v5400 * v5427)
  t150 = (v5419 - v5429)
  t151 = (v5441 + v5433)
  t152 = (v5453 * v5352)
  t153 = (v5455 + v5429)
  t154 = (v5362 - v5429)
  t155 = (v5459 + v5475)
  t156 = (v5467 - v5475)
  t157 = (v5570 * v5427)
  t158 = (v5578 - v5586)
  t159 = (v5610 + v5600)
  t160 = (v5626 + v5592)
  t161 = (v5651 ^ v5649)
  t162 = (v5653 * v5649)
  t163 = (v5664 >> 0x3c)
  t164 = (v5673 >> 0x20)
  t165 = (v5675 >> (zext<64>(extract<7:0>(v5666)) & 0x3f))
  t166 = (v5682 ^ v5660)
  t167 = (v5689 * v5649)
  t168 = (v5696 ^ v3824)
  t169 = (v5718 + v5700)
  t170 = concat(0x0, ((v5741 == 1) ? 0x1 : 0x0))
  t171 = zext<?>(v5747)
  t172 = (v5768 ^ v5766)
  t173 = (v5770 * v5766)
  t174 = (v5781 >> 0x3c)
  t175 = (v5790 >> 0x20)
  t176 = (v5792 >> (zext<64>(extract<7:0>(v5783)) & 0x3f))
  t177 = (v5799 ^ v5777)
  t178 = (v5806 * v5766)
  t179 = (v5813 ^ v2965)
  t180 = (v5720 * v5748)
  t181 = (v5817 - v5824)
  t182 = (v5836 + v5828)
  t183 = (v5838 * v5590)
  t184 = (v5846 + v5824)
  t185 = (v5927 - v5890)
  t186 = (v5941 - v5890)
  t187 = (v5943 - v5937)
  t188 = (v5959 + v5951)
  t189 = (v6020 - v5890)
  t190 = (v6031 - v5937)
  t191 = (v6055 + v6047)
  t192 = (v5890 + v6065)
  t193 = (v6067 + v6069)
  t194 = (v6069 + v5890)
  t195 = (v6083 + v6079)
  t196 = (v6099 - v6091)
  t197 = (v6160 ^ v6162)
  t198 = (v6182 * v6162)
  t199 = (v6214 + v6162)
  t200 = (v6162 ^ v6226)
  t201 = (v6228 * v6226)
  t202 = (v6239 >> 0x3c)
  t203 = (v6248 >> 0x20)
  t204 = (v6250 >> (zext<64>(extract<7:0>(v6241)) & 0x3f))
  t205 = (v6257 ^ v6235)
  t206 = (v6264 * v6226)
  t207 = (v6271 ^ v4537)
  t208 = (v6282 - v5890)
  t209 = (v6284 - v5937)
  t210 = (v6071 + v6079)
  t211 = (v6300 - v6079)
  t212 = (v6346 + v6338)
  t213 = (v6393 * v6391)
  t214 = (v6395 + v6399)
  t215 = (v6401 * v5748)
  t216 = (v6391 + v6409)
  t217 = (v6423 - v6413)
  t218 = (v6383 + v6425)
  t219 = (v6435 * v6462)
  t220 = (v6454 ^ v6158)
  t221 = (v6475 - v6433)
  t222 = (v6468 + v6477)
  t223 = (v6485 - v6464)
  t224 = (v6421 + v6464)
  t225 = (v6507 + v6503)
  t226 = (v6399 - v6515)
  t227 = (v6477 + v6164)
  t228 = (v6531 - v6464)
  t229 = (v6464 + v6433)
  t230 = (v6539 - v6503)
  t231 = (v6547 + v6503)
  t232 = (v6585 - v6601)
  t233 = (v6593 + v6601)
  t234 = (v6621 + v6613)
  t235 = (v6665 | v2992)
  t236 = (v6674 | v6667)
  t237 = (v6713 + v6705)
  t238 = (v6723 | v6462)
  t239 = (v6715 * v6725)
  t240 = (v6705 - v6732)
  t241 = (v6218 + v6732)
  t242 = (v6752 + v6744)
  t243 = (v6754 + v6762)
  t244 = (v6800 | v4775)
  t245 = (v6802 | v6501)
  t246 = (v6809 * v6784)
  t247 = (v6792 - v6816)
  t248 = (v6784 - v6816)
  t249 = (v6816 + v5296)
  t250 = (v6885 - v6887)
  t251 = concat(extract<63:8>(v6676), 0x0)
  t252 = concat(extract<63:8>(v6766), 0x0)
  t253 = (v7078 * v7076)
  t254 = (v7080 + v7068)
  t255 = (v7084 * v6725)
  t256 = (v7068 - v7092)
  t257 = (v7112 + v7076)
  t258 = (v7116 + v7104)
  t259 = (v7132 + v7124)
  t260 = (v7134 + v7106)
  t261 = (v7150 & v6158)
  t262 = (v7152 + v7152)
  t263 = (v6158 + v7167)
  t264 = (v7169 - v7159)
  t265 = (v7171 & v7181)
  t266 = (v7190 >> 0x2a)
  t267 = (v6158 >> 0x29)
  t268 = zext<?>(v7206)
  t269 = zext<?>(v7222)
  t270 = (v7173 & v7181)
  t271 = zext<?>(v7246)
  t272 = zext<?>(v7266)
  t273 = (v7267 << 0x2a)
  t274 = (v7231 - v7282)
  t275 = (v7284 + v7275)
  t276 = (v7292 * v7300)
  t277 = (v7317 - v7282)
  t278 = (v7310 + v7319)
  t279 = (v7327 - v7302)
  t280 = (v7345 + v7337)
  t281 = (v7357 + v7335)
  t282 = (v7364 - v7302)
  t283 = (v7376 - v7372)
  t284 = (v7392 + v7384)
  t285 = (v7372 + v7302)
  t286 = (v7406 + v7402)
  t287 = (v7282 + v7414)
  t288 = -(v7414)
  t289 = (v7461 + v5700)
  t290 = (v7463 * v7471)
  t291 = (v7477 - v7473)
  t292 = (v7487 + v7479)
  t293 = (v7511 - v7503)
  t294 = (v6275 - v7503)
  t295 = (v7543 + v7535)
  t296 = (v7503 + v4924)
  t297 = (v7575 + v7567)
  t298 = (v7604 * v7471)
  t299 = (v7610 * v7471)
  t300 = (v7616 + v7612)
  t301 = (v7618 * v7300)
  t302 = (v7612 - v7626)
  t303 = (v7638 + v7630)
  t304 = (v7630 - v7648)
  t305 = (v7652 + v7660)
  t306 = (v7676 + v7668)
  t307 = (v7668 - v7686)
  t308 = (v7660 + v7690)
  t309 = (v7718 + v7710)
  t310 = (v7606 + v4952)
  t311 = (v7732 + v7626)
  t312 = (v7740 + v7648)
  t313 = (v7756 + v7686)
  t314 = (v7788 + v7780)
  t315 = (v7790 + v6362)
  t316 = (v7834 * v8020)
  t317 = (v8026 >> 0x20)
  t318 = (v8022 >> 0x3c)
  t319 = (v8028 >> (zext<64>(extract<7:0>(v8037)) & 0x3f))
  t320 = (v8035 ^ v8044)
  t321 = (v8070 * v8020)
  t322 = (v8077 ^ v8018)
  t323 = (v8088 * v8081)
  t324 = (v8094 ^ v8018)
  t325 = (v8096 ^ v8090)
  t326 = (v8121 * v8081)
  t327 = (v8127 ^ v8123)
  t328 = (v8147 * v8081)
  t329 = (v8153 * v8081)
  t330 = (v8159 ^ v8018)
  t331 = (v8161 ^ v8155)
  t332 = (v8175 ^ v8149)
  t333 = (v8195 * v8081)
  t334 = (v8201 - v8197)
  t335 = (v8222 * v8081)
  t336 = (v8228 - v8224)
  t337 = (v8238 - v8224)
  t338 = (v8248 - v8224)
  t339 = (v8258 * v8081)
  t340 = (v8264 - v8260)
  t341 = (v8285 * v8081)
  t342 = (v8302 - v8298)
  t343 = zext<?>(v8321)
  t344 = zext<?>(v8326)
  t345 = extract<63:56>(v2048)
  t346 = extract<55:48>(v2048)
  t347 = extract<47:40>(v2048)
  t348 = extract<39:32>(v2048)
  t349 = extract<31:24>(v2048)
  t350 = extract<23:16>(v2048)
  t351 = extract<15:8>(v2048)
  t352 = extract<63:56>(v2050)
  t353 = extract<55:48>(v2050)
  t354 = extract<47:40>(v2050)
  t355 = extract<39:32>(v2050)
  t356 = extract<31:24>(v2050)
  t357 = extract<23:16>(v2050)
  t358 = extract<15:8>(v2050)
  t359 = extract<63:56>(v2054)
  t360 = extract<55:48>(v2054)
  t361 = extract<47:40>(v2054)
  t362 = extract<39:32>(v2054)
  t363 = extract<31:24>(v2054)
  t364 = extract<23:16>(v2054)
  t365 = extract<15:8>(v2054)
  t366 = extract<63:56>(v2058)
  t367 = extract<55:48>(v2058)
  t368 = extract<47:40>(v2058)
  t369 = extract<39:32>(v2058)
  t370 = extract<31:24>(v2058)
  t371 = extract<23:16>(v2058)
  t372 = extract<15:8>(v2058)
  t373 = extract<63:56>(v2056)
  t374 = extract<55:48>(v2056)
  t375 = extract<47:40>(v2056)
  t376 = extract<39:32>(v2056)
  t377 = extract<31:24>(v2056)
  t378 = extract<23:16>(v2056)
  t379 = extract<15:8>(v2056)
  t380 = extract<63:56>(v2051)
  t381 = extract<55:48>(v2051)
  t382 = extract<47:40>(v2051)
  t383 = extract<39:32>(v2051)
  t384 = extract<31:24>(v2051)
  t385 = extract<23:16>(v2051)
  t386 = extract<15:8>(v2051)
  t387 = extract<63:56>(v2053)
  t388 = extract<55:48>(v2053)
  t389 = extract<47:40>(v2053)
  t390 = extract<39:32>(v2053)
  t391 = extract<31:24>(v2053)
  t392 = extract<23:16>(v2053)
  t393 = extract<15:8>(v2053)
  t394 = extract<63:56>(v2055)
  t395 = extract<55:48>(v2055)
  t396 = extract<47:40>(v2055)
  t397 = extract<39:32>(v2055)
  t398 = extract<31:24>(v2055)
  t399 = extract<23:16>(v2055)
  t400 = extract<15:8>(v2055)
  t401 = extract<63:56>(v2057)
  t402 = extract<55:48>(v2057)
  t403 = extract<47:40>(v2057)
  t404 = extract<39:32>(v2057)
  t405 = extract<31:24>(v2057)
  t406 = extract<23:16>(v2057)
  t407 = extract<15:8>(v2057)
  t408 = extract<63:56>(v2403)
  t409 = extract<55:48>(v2403)
  t410 = extract<47:40>(v2403)
  t411 = extract<39:32>(v2403)
  t412 = extract<31:24>(v2403)
  t413 = extract<23:16>(v2403)
  t414 = extract<15:8>(v2403)
  t415 = extract<63:56>(v2059)
  t416 = extract<55:48>(v2059)
  t417 = extract<47:40>(v2059)
  t418 = extract<39:32>(v2059)
  t419 = extract<31:24>(v2059)
  t420 = extract<23:16>(v2059)
  t421 = extract<15:8>(v2059)
  t422 = extract<63:56>(v2049)
  t423 = extract<55:48>(v2049)
  t424 = extract<47:40>(v2049)
  t425 = extract<39:32>(v2049)
  t426 = extract<31:24>(v2049)
  t427 = extract<23:16>(v2049)
  t428 = extract<15:8>(v2049)
  t429 = extract<63:56>(v2792)
  t430 = extract<55:48>(v2792)
  t431 = extract<47:40>(v2792)
  t432 = extract<39:32>(v2792)
  t433 = extract<31:24>(v2792)
  t434 = extract<23:16>(v2792)
  t435 = extract<15:8>(v2792)
  t436 = extract<63:56>(v2805)
  t437 = extract<55:48>(v2805)
  t438 = extract<47:40>(v2805)
  t439 = extract<39:32>(v2805)
  t440 = extract<31:24>(v2805)
  t441 = extract<23:16>(v2805)
  t442 = extract<15:8>(v2805)
  t443 = extract<63:56>(v2916)
  t444 = extract<55:48>(v2916)
  t445 = extract<47:40>(v2916)
  t446 = extract<39:32>(v2916)
  t447 = extract<31:24>(v2916)
  t448 = extract<23:16>(v2916)
  t449 = extract<15:8>(v2916)
  t450 = extract<63:56>(v2965)
  t451 = extract<55:48>(v2965)
  t452 = extract<47:40>(v2965)
  t453 = extract<39:32>(v2965)
  t454 = extract<31:24>(v2965)
  t455 = extract<23:16>(v2965)
  t456 = extract<15:8>(v2965)
  t457 = (v3181 - v3188)
  t458 = (extract<31:0>(v3220) & extract<31:0>(v3128))
  t459 = extract<63:56>(v3223)
  t460 = extract<55:48>(v3223)
  t461 = extract<47:40>(v3223)
  t462 = extract<39:32>(v3223)
  t463 = extract<31:24>(v3222)
  t464 = extract<23:16>(v3222)
  t465 = extract<15:8>(v3222)
  t466 = extract<63:56>(v3255)
  t467 = extract<55:48>(v3255)
  t468 = extract<47:40>(v3255)
  t469 = extract<39:32>(v3255)
  t470 = extract<31:24>(v3255)
  t471 = extract<23:16>(v3255)
  t472 = extract<15:8>(v3255)
  t473 = extract<63:56>(v3739)
  t474 = extract<55:48>(v3739)
  t475 = extract<47:40>(v3739)
  t476 = extract<39:32>(v3739)
  t477 = extract<31:24>(v3739)
  t478 = extract<23:16>(v3739)
  t479 = extract<15:8>(v3739)
  t480 = extract<63:56>(v3824)
  t481 = extract<55:48>(v3824)
  t482 = extract<47:40>(v3824)
  t483 = extract<39:32>(v3824)
  t484 = extract<31:24>(v3824)
  t485 = extract<23:16>(v3824)
  t486 = extract<15:8>(v3824)
  t487 = extract<63:56>(v3944)
  t488 = extract<55:48>(v3944)
  t489 = extract<47:40>(v3944)
  t490 = extract<39:32>(v3944)
  t491 = extract<31:24>(v3944)
  t492 = extract<23:16>(v3944)
  t493 = extract<15:8>(v3944)
  t494 = extract<63:56>(v4537)
  t495 = extract<55:48>(v4537)
  t496 = extract<47:40>(v4537)
  t497 = extract<39:32>(v4537)
  t498 = extract<31:24>(v4537)
  t499 = extract<23:16>(v4537)
  t500 = extract<15:8>(v4537)
  t501 = ((((v3099 == 0) ? 0x1 : 0x0) | v3002) | v3215)
  t502 = zext<?>(v4872)
  t503 = (v4873 & extract<31:0>(v4854))
  t504 = extract<63:56>(v4909)
  t505 = extract<55:48>(v4909)
  t506 = extract<47:40>(v4909)
  t507 = extract<39:32>(v4909)
  t508 = extract<31:24>(v4909)
  t509 = extract<23:16>(v4909)
  t510 = extract<15:8>(v4909)
  t511 = extract<63:56>(v4965)
  t512 = extract<55:48>(v4965)
  t513 = extract<47:40>(v4965)
  t514 = extract<39:32>(v4965)
  t515 = extract<31:24>(v4965)
  t516 = extract<23:16>(v4965)
  t517 = extract<15:8>(v4965)
  t518 = extract<63:56>(v4978)
  t519 = extract<55:48>(v4978)
  t520 = extract<47:40>(v4978)
  t521 = extract<39:32>(v4978)
  t522 = extract<31:24>(v4978)
  t523 = extract<23:16>(v4978)
  t524 = extract<15:8>(v4978)
  t525 = extract<63:56>(v4991)
  t526 = extract<55:48>(v4991)
  t527 = extract<47:40>(v4991)
  t528 = extract<39:32>(v4991)
  t529 = extract<31:24>(v4991)
  t530 = extract<23:16>(v4991)
  t531 = extract<15:8>(v4991)
  t532 = extract<63:56>(v5331)
  t533 = extract<55:48>(v5331)
  t534 = extract<47:40>(v5331)
  t535 = extract<39:32>(v5331)
  t536 = extract<31:24>(v5331)
  t537 = extract<23:16>(v5331)
  t538 = extract<15:8>(v5331)
  t539 = extract<63:56>(v5630)
  t540 = extract<55:48>(v5630)
  t541 = extract<47:40>(v5630)
  t542 = extract<39:32>(v5630)
  t543 = extract<31:24>(v5630)
  t544 = extract<23:16>(v5630)
  t545 = extract<15:8>(v5630)
  t546 = extract<63:56>(v5700)
  t547 = extract<55:48>(v5700)
  t548 = extract<47:40>(v5700)
  t549 = extract<39:32>(v5700)
  t550 = extract<31:24>(v5700)
  t551 = extract<23:16>(v5700)
  t552 = extract<15:8>(v5700)
  t553 = (extract<31:0>(v5745) & extract<31:0>(v5743))
  t554 = extract<63:56>(v5748)
  t555 = extract<55:48>(v5748)
  t556 = extract<47:40>(v5748)
  t557 = extract<39:32>(v5748)
  t558 = extract<31:24>(v5747)
  t559 = extract<23:16>(v5747)
  t560 = extract<15:8>(v5747)
  t561 = extract<63:56>(v6164)
  t562 = extract<55:48>(v6164)
  t563 = extract<47:40>(v6164)
  t564 = extract<39:32>(v6164)
  t565 = extract<31:24>(v6164)
  t566 = extract<23:16>(v6164)
  t567 = extract<15:8>(v6164)
  t568 = extract<63:56>(v6184)
  t569 = extract<55:48>(v6184)
  t570 = extract<47:40>(v6184)
  t571 = extract<39:32>(v6184)
  t572 = extract<31:24>(v6184)
  t573 = extract<23:16>(v6184)
  t574 = extract<15:8>(v6184)
  t575 = extract<63:56>(v6362)
  t576 = extract<55:48>(v6362)
  t577 = extract<47:40>(v6362)
  t578 = extract<39:32>(v6362)
  t579 = extract<31:24>(v6362)
  t580 = extract<23:16>(v6362)
  t581 = extract<15:8>(v6362)
  t582 = extract<63:56>(v6933)
  t583 = extract<55:48>(v6933)
  t584 = extract<47:40>(v6933)
  t585 = extract<39:32>(v6933)
  t586 = extract<31:24>(v6933)
  t587 = extract<23:16>(v6933)
  t588 = extract<15:8>(v6933)
  t589 = extract<63:56>(v6657)
  t590 = extract<55:48>(v6657)
  t591 = extract<47:40>(v6657)
  t592 = extract<39:32>(v6657)
  t593 = extract<31:24>(v6657)
  t594 = extract<23:16>(v6657)
  t595 = extract<15:8>(v6657)
  t596 = extract<63:56>(v6957)
  t597 = extract<55:48>(v6957)
  t598 = extract<47:40>(v6957)
  t599 = extract<39:32>(v6957)
  t600 = extract<31:24>(v6957)
  t601 = extract<23:16>(v6957)
  t602 = extract<15:8>(v6957)
  t603 = extract<63:56>(v6766)
  t604 = extract<55:48>(v6766)
  t605 = extract<47:40>(v6766)
  t606 = extract<39:32>(v6766)
  t607 = extract<31:24>(v6766)
  t608 = extract<23:16>(v6766)
  t609 = extract<15:8>(v6766)
  t610 = extract<63:56>(v6868)
  t611 = extract<55:48>(v6868)
  t612 = extract<47:40>(v6868)
  t613 = extract<39:32>(v6868)
  t614 = extract<31:24>(v6868)
  t615 = extract<23:16>(v6868)
  t616 = extract<15:8>(v6868)
  t617 = extract<63:56>(v7027)
  t618 = extract<55:48>(v7027)
  t619 = extract<47:40>(v7027)
  t620 = extract<39:32>(v7027)
  t621 = extract<31:24>(v7027)
  t622 = extract<23:16>(v7027)
  t623 = extract<15:8>(v7027)
  t624 = (extract<31:0>(v7199) & 0x61fb1)
  t625 = (v7183 - v7167)
  t626 = (extract<31:0>(v7192) + zext<?>(v7216))
  t627 = (v7183 - v7231)
  t628 = (v7222 - (v7206 + zext<?>(v7240)))
  t629 = extract<63:56>(v7142)
  t630 = extract<55:48>(v7142)
  t631 = extract<47:40>(v7142)
  t632 = extract<39:32>(v7142)
  t633 = extract<31:24>(v7142)
  t634 = extract<23:16>(v7142)
  t635 = extract<15:8>(v7142)
  t636 = (v7246 + 0x230fd8)
  t637 = extract<63:56>(v7442)
  t638 = extract<55:48>(v7442)
  t639 = extract<47:40>(v7442)
  t640 = extract<39:32>(v7442)
  t641 = extract<31:24>(v7442)
  t642 = extract<23:16>(v7442)
  t643 = extract<15:8>(v7442)
  t644 = extract<63:56>(v7585)
  t645 = extract<55:48>(v7585)
  t646 = extract<47:40>(v7585)
  t647 = extract<39:32>(v7585)
  t648 = extract<31:24>(v7585)
  t649 = extract<23:16>(v7585)
  t650 = extract<15:8>(v7585)
  t651 = extract<63:56>(v7870)
  t652 = extract<55:48>(v7870)
  t653 = extract<47:40>(v7870)
  t654 = extract<39:32>(v7870)
  t655 = extract<31:24>(v7870)
  t656 = extract<23:16>(v7870)
  t657 = extract<15:8>(v7870)
  t658 = extract<63:56>(v7846)
  t659 = extract<55:48>(v7846)
  t660 = extract<47:40>(v7846)
  t661 = extract<39:32>(v7846)
  t662 = extract<31:24>(v7846)
  t663 = extract<23:16>(v7846)
  t664 = extract<15:8>(v7846)
  t665 = extract<63:56>(v7868)
  t666 = extract<55:48>(v7868)
  t667 = extract<47:40>(v7868)
  t668 = extract<39:32>(v7868)
  t669 = extract<31:24>(v7868)
  t670 = extract<23:16>(v7868)
  t671 = extract<15:8>(v7868)
  t672 = extract<63:56>(v7854)
  t673 = extract<55:48>(v7854)
  t674 = extract<47:40>(v7854)
  t675 = extract<39:32>(v7854)
  t676 = extract<31:24>(v7854)
  t677 = extract<23:16>(v7854)
  t678 = extract<15:8>(v7854)
  t679 = extract<63:56>(v7886)
  t680 = extract<55:48>(v7886)
  t681 = extract<47:40>(v7886)
  t682 = extract<39:32>(v7886)
  t683 = extract<31:24>(v7886)
  t684 = extract<23:16>(v7886)
  t685 = extract<15:8>(v7886)
  t686 = extract<63:56>(v7876)
  t687 = extract<55:48>(v7876)
  t688 = extract<47:40>(v7876)
  t689 = extract<39:32>(v7876)
  t690 = extract<31:24>(v7876)
  t691 = extract<23:16>(v7876)
  t692 = extract<15:8>(v7876)
  t693 = extract<63:56>(v7884)
  t694 = extract<55:48>(v7884)
  t695 = extract<47:40>(v7884)
  t696 = extract<39:32>(v7884)
  t697 = extract<31:24>(v7884)
  t698 = extract<23:16>(v7884)
  t699 = extract<15:8>(v7884)
  t700 = -(v8016)
  t701 = extract<63:56>(v8103)
  t702 = extract<55:48>(v8103)
  t703 = extract<47:40>(v8103)
  t704 = extract<39:32>(v8103)
  t705 = extract<31:24>(v8103)
  t706 = extract<23:16>(v8103)
  t707 = extract<15:8>(v8103)
  t708 = extract<63:56>(v8129)
  t709 = extract<55:48>(v8129)
  t710 = extract<47:40>(v8129)
  t711 = extract<39:32>(v8129)
  t712 = extract<31:24>(v8129)
  t713 = extract<23:16>(v8129)
  t714 = extract<15:8>(v8129)
  t715 = extract<63:56>(v8177)
  t716 = extract<55:48>(v8177)
  t717 = extract<47:40>(v8177)
  t718 = extract<39:32>(v8177)
  t719 = extract<31:24>(v8177)
  t720 = extract<23:16>(v8177)
  t721 = extract<15:8>(v8177)
  t722 = extract<63:56>(v8203)
  t723 = extract<55:48>(v8203)
  t724 = extract<47:40>(v8203)
  t725 = extract<39:32>(v8203)
  t726 = extract<31:24>(v8203)
  t727 = extract<23:16>(v8203)
  t728 = extract<15:8>(v8203)
  t729 = extract<63:56>(v8266)
  t730 = extract<55:48>(v8266)
  t731 = extract<47:40>(v8266)
  t732 = extract<39:32>(v8266)
  t733 = extract<31:24>(v8266)
  t734 = extract<23:16>(v8266)
  t735 = extract<15:8>(v8266)
  t736 = extract<63:56>(v8081)
  t737 = extract<55:48>(v8081)
  t738 = extract<47:40>(v8081)
  t739 = extract<39:32>(v8081)
  t740 = extract<31:24>(v8081)
  t741 = extract<23:16>(v8081)
  t742 = extract<15:8>(v8081)
  t743 = (extract<31:0>(v8081) * 0x29d60145)
  t744 = (v8321 ^ 0xb5116c32)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1412619c8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141239ac0: mov rbp, rsp
    rbp = v2770;

    // 0x141239aca: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x141239ad3: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x141239af0: imul rax, rdx
    rax = t1;

    // 0x141239af4: mov r14, rax
    r14 = v2838;

    // 0x141239b01: imul r8, rdx
    r8 = t2;

    // 0x141239b12: imul rax, rcx
    rax = t3;

    // 0x141239b20: mov rsi, rax
    rsi = v2859;

    // 0x141239b23: mov r9, rax
    r9 = v2859;

    // 0x141239b26: xor rsi, rdx
    rsi = t4;

    // 0x141239b29: imul rsi, rdx
    rsi = t5;

    // 0x141239b2d: mov rcx, rsi
    rcx = v2876;

    // 0x141239b30: shr rcx, 0x3c
    rcx = t6;

    // 0x141239b34: mov rax, rsi
    rax = v2876;

    // 0x141239b37: shr rax, 0x20
    rax = t7;

    // 0x141239b3b: shr rax, cl
    rax = t8;

    // 0x141239b3e: xor rax, rsi
    rax = t9;

    // 0x141239b4b: mov rdi, r9
    rdi = v2867;

    // 0x141239b4e: mov r10, r9
    r10 = v2867;

    // 0x141239b51: xor rdi, rsi
    rdi = t10;

    // 0x141239b54: imul rdi, rsi
    rdi = t11;

    // 0x141239b58: mov rcx, rdi
    rcx = v2925;

    // 0x141239b5b: shr rcx, 0x3c
    rcx = t12;

    // 0x141239b5f: mov r9, rdi
    r9 = v2925;

    // 0x141239b62: shr r9, 0x20
    r9 = t13;

    // 0x141239b66: shr r9, cl
    r9 = t14;

    // 0x141239b69: imul rax, rdx
    rax = t15;

    // 0x141239b6d: xor r9, rdi
    r9 = t16;

    // 0x141239b70: imul r9, rsi
    r9 = t17;

    // 0x141239b74: xor rax, r9
    rax = t18;

    // 0x141239b83: xor rdx, rax
    rdx = t19;

    // 0x141239b86: setne cl
    rcx = t20;

    // 0x141239b9e: mov rsi, r10
    rsi = v2916;

    // 0x141239ba1: xor rsi, rax
    rsi = t21;

    // 0x141239ba4: imul rsi, rax
    rsi = t22;

    // 0x141239ba8: mov rcx, rsi
    rcx = v3027;

    // 0x141239bab: shr rcx, 0x3c
    rcx = t23;

    // 0x141239baf: mov rdi, rsi
    rdi = v3027;

    // 0x141239bb2: shr rdi, 0x20
    rdi = t24;

    // 0x141239bb6: shr rdi, cl
    rdi = t25;

    // 0x141239bb9: xor rdi, rsi
    rdi = t26;

    // 0x141239bbc: imul rdi, rax
    rdi = t27;

    // 0x141239bc0: xor rdi, r9
    rdi = t28;

    // 0x141239bd3: xor rcx, rdi
    rcx = t29;

    // 0x141239bd6: setne al
    rax = t30;

    // 0x141239be2: or rcx, rdx
    rcx = t31;

    // 0x141239be5: sete al
    rax = t32;

    // 0x141239bf2: mov rsi, r10
    rsi = v2916;

    // 0x141239bf5: xor rsi, rdx
    rsi = t33;

    // 0x141239bf8: imul rsi, rdx
    rsi = t34;

    // 0x141239bfc: mov rcx, rsi
    rcx = v3141;

    // 0x141239bff: shr rcx, 0x3c
    rcx = t35;

    // 0x141239c03: mov rdi, rsi
    rdi = v3141;

    // 0x141239c06: shr rdi, 0x20
    rdi = t36;

    // 0x141239c0a: shr rdi, cl
    rdi = t37;

    // 0x141239c0d: xor rdi, rsi
    rdi = t38;

    // 0x141239c10: imul rdi, rdx
    rdi = t39;

    // 0x141239c14: xor rdi, r9
    rdi = t40;

    // 0x141239c26: setne dl
    rdx = t41;

    // 0x141239c35: sete cl
    rcx = t42;

    // 0x141239c38: and ecx, eax
    rcx = t43;

    // 0x141239c45: add rax, r8
    rax = t44;

    // 0x141239c48: imul rax, rcx
    rax = t45;

    // 0x141239c4c: add r14, rax
    r14 = t46;

    // 0x141239c53: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x141239c7f: mov r14, rsi
    r14 = v3307;

    // 0x141239c90: add r8, rcx
    r8 = t47;

    // 0x141239c93: sub r8, rax
    r8 = t48;

    // 0x141239c96: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141239ca1: mov r13, rax
    r13 = v3340;

    // 0x141239cae: mov rdx, rcx
    rdx = v3342;

    // 0x141239cb1: mov r10, rcx
    r10 = v3342;

    // 0x141239cb4: xor rdx, rax
    rdx = v3346;

    // 0x141239cbb: mov rcx, rdx
    rcx = v3359;

    // 0x141239cc2: mov rsi, rdx
    rsi = v3359;

    // 0x141239ccf: mov r9, rsi
    r9 = v3388;

    // 0x141239cdc: mov rdi, r10
    rdi = v3350;

    // 0x141239cdf: xor rdi, rsi
    rdi = v3397;

    // 0x141239ce6: mov rcx, rdi
    rcx = v3408;

    // 0x141239ced: mov rdx, rdi
    rdx = v3408;

    // 0x141239d16: mov rsi, r10
    rsi = v3350;

    // 0x141239d19: xor rsi, rax
    rsi = v3459;

    // 0x141239d20: mov rcx, rsi
    rcx = v3481;

    // 0x141239d27: mov rdi, rsi
    rdi = v3481;

    // 0x141239d3e: mov rdx, rcx
    rdx = v3512;

    // 0x141239d6d: imul r8, r14
    r8 = v3332;

    // 0x141239d73: or rcx, rdx
    rcx = v3519;

    // 0x141239d83: mov rsi, r10
    rsi = v3350;

    // 0x141239d86: xor rsi, rdx
    rsi = v3601;

    // 0x141239d8d: mov rcx, rsi
    rcx = v3612;

    // 0x141239d94: mov rdi, rsi
    rdi = v3612;

    // 0x141239dda: mov r11, r15
    r11 = v3274;

    // 0x141239de5: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x141239df4: mov rax, rcx
    rax = v3733;

    // 0x141239df7: mov rsi, rcx
    rsi = v3733;

    // 0x141239dfa: xor rax, rdx
    rax = t49;

    // 0x141239dfd: imul rax, rdx
    rax = t50;

    // 0x141239e01: mov rcx, rax
    rcx = v3748;

    // 0x141239e04: shr rcx, 0x3c
    rcx = t51;

    // 0x141239e08: mov rdi, rax
    rdi = v3748;

    // 0x141239e0b: shr rdi, 0x20
    rdi = t52;

    // 0x141239e0f: shr rdi, cl
    rdi = t53;

    // 0x141239e12: xor rdi, rax
    rdi = t54;

    // 0x141239e1f: mov r10, rsi
    r10 = v3739;

    // 0x141239e22: xor r10, rax
    r10 = t55;

    // 0x141239e25: imul r10, rax
    r10 = t56;

    // 0x141239e29: mov rcx, r10
    rcx = v3795;

    // 0x141239e2c: shr rcx, 0x3c
    rcx = t57;

    // 0x141239e30: mov r9, r10
    r9 = v3795;

    // 0x141239e33: shr r9, 0x20
    r9 = t58;

    // 0x141239e37: shr r9, cl
    r9 = t59;

    // 0x141239e3a: imul rdi, rdx
    rdi = t60;

    // 0x141239e3e: xor r9, r10
    r9 = t61;

    // 0x141239e41: imul r9, rax
    r9 = t62;

    // 0x141239e45: xor r9, rdi
    r9 = t63;

    // 0x141239e52: mov rdx, rsi
    rdx = v3739;

    // 0x141239e5c: xor rdx, rax
    rdx = t64;

    // 0x141239e5f: imul rdx, rax
    rdx = t65;

    // 0x141239e63: mov rcx, rdx
    rcx = v3868;

    // 0x141239e66: shr rcx, 0x3c
    rcx = t66;

    // 0x141239e6a: mov r10, rdx
    r10 = v3868;

    // 0x141239e6d: shr r10, 0x20
    r10 = t67;

    // 0x141239e71: shr r10, cl
    r10 = t68;

    // 0x141239e7e: xor rcx, r9
    rcx = t69;

    // 0x141239e81: xor r10, rdx
    r10 = t70;

    // 0x141239e84: imul r10, rax
    r10 = t71;

    // 0x141239e8f: xor r10, rdi
    r10 = t72;

    // 0x141239e9c: xor rax, r10
    rax = t73;

    // 0x141239e9f: or rax, rcx
    rax = t74;

    // 0x141239eb0: mov rdx, rsi
    rdx = v3739;

    // 0x141239eb3: xor rdx, rax
    rdx = t75;

    // 0x141239eb6: imul rdx, rax
    rdx = t76;

    // 0x141239eba: mov rcx, rdx
    rcx = v3973;

    // 0x141239ebd: shr rcx, 0x3c
    rcx = t77;

    // 0x141239ec1: mov r10, rdx
    r10 = v3973;

    // 0x141239ec4: shr r10, 0x20
    r10 = t78;

    // 0x141239ec8: shr r10, cl
    r10 = t79;

    // 0x141239ecb: xor r10, rdx
    r10 = t80;

    // 0x141239ece: imul r10, rax
    r10 = t81;

    // 0x141239ed2: xor r10, rdi
    r10 = t82;

    // 0x141239ee1: xor r9, r10
    r9 = t83;

    // 0x141239ee4: sete al
    rax = t84;

    // 0x141239ef5: mov rdx, r13
    rdx = v3344;

    // 0x141239ef8: mov rax, r13
    rax = v3344;

    // 0x141239efb: xor rax, r10
    rax = v4049;

    // 0x141239f02: mov rcx, rax
    rcx = v4062;

    // 0x141239f09: mov r15, rax
    r15 = v4062;

    // 0x141239f20: xor r13, rax
    r13 = v4098;

    // 0x141239f27: mov rcx, r13
    rcx = v4107;

    // 0x141239f35: mov r12, r13
    r12 = v4107;

    // 0x141239f57: mov r10, rdx
    r10 = v4051;

    // 0x141239f5a: mov rsi, rdx
    rsi = v4051;

    // 0x141239f64: xor r10, rax
    r10 = v4169;

    // 0x141239f6b: mov rcx, r10
    rcx = v4193;

    // 0x141239f72: mov r13, r10
    r13 = v4193;

    // 0x141239fb1: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v3307;

    // 0x141239fc1: mov rax, rcx
    rax = v4224;

    // 0x141239fd4: mov r12, rsi
    r12 = v4173;

    // 0x141239fd7: xor r12, r10
    r12 = v4313;

    // 0x141239fde: mov rcx, r12
    rcx = v4324;

    // 0x141239fe5: mov r13, r12
    r13 = v4324;

    // 0x141239ff8: mov r11, rdi
    r11 = v4282;

    // 0x14123a02f: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2805;

    // 0x14123a033: mov rax, rdi
    rax = v4428;

    // 0x14123a036: xor rax, r10
    rax = t85;

    // 0x14123a039: imul rax, r10
    rax = t86;

    // 0x14123a03d: mov rcx, rax
    rcx = v4439;

    // 0x14123a040: shr rcx, 0x3c
    rcx = t87;

    // 0x14123a044: mov r12, rax
    r12 = v4439;

    // 0x14123a047: shr r12, 0x20
    r12 = t88;

    // 0x14123a04b: shr r12, cl
    r12 = t89;

    // 0x14123a058: mov r13, rdi
    r13 = v4428;

    // 0x14123a05b: xor r13, rsi
    r13 = t90;

    // 0x14123a05e: imul r13, rsi
    r13 = t91;

    // 0x14123a062: mov rcx, r13
    rcx = v4479;

    // 0x14123a065: shr rcx, 0x3c
    rcx = t92;

    // 0x14123a069: mov rdx, r13
    rdx = v4479;

    // 0x14123a06c: shr rdx, 0x20
    rdx = t93;

    // 0x14123a070: shr rdx, cl
    rdx = t94;

    // 0x14123a073: xor r12, rax
    r12 = t95;

    // 0x14123a076: imul r12, r10
    r12 = t96;

    // 0x14123a07a: xor rdx, r13
    rdx = t97;

    // 0x14123a07d: imul rdx, rsi
    rdx = t98;

    // 0x14123a081: xor r12, rdx
    r12 = t99;

    // 0x14123a084: mov rsi, rdx
    rsi = v4526;

    // 0x14123a091: xor r10, r12
    r10 = t100;

    // 0x14123a09e: mov rdx, rdi
    rdx = v4428;

    // 0x14123a0a1: xor rdx, rax
    rdx = t101;

    // 0x14123a0a4: imul rdx, rax
    rdx = t102;

    // 0x14123a0a8: mov rcx, rdx
    rcx = v4559;

    // 0x14123a0ab: shr rcx, 0x3c
    rcx = t103;

    // 0x14123a0af: mov r13, rdx
    r13 = v4559;

    // 0x14123a0b2: shr r13, 0x20
    r13 = t104;

    // 0x14123a0b6: shr r13, cl
    r13 = t105;

    // 0x14123a0b9: xor r13, rdx
    r13 = t106;

    // 0x14123a0bc: imul r13, rax
    r13 = t107;

    // 0x14123a0c0: xor r13, rsi
    r13 = t108;

    // 0x14123a0d4: xor r12, r13
    r12 = t109;

    // 0x14123a0e1: xor rdi, rax
    rdi = t110;

    // 0x14123a0e4: imul rdi, rax
    rdi = t111;

    // 0x14123a0e8: mov rcx, rdi
    rcx = v4635;

    // 0x14123a0eb: shr rcx, 0x3c
    rcx = t112;

    // 0x14123a0ef: mov r13, rdi
    r13 = v4635;

    // 0x14123a0f2: shr r13, 0x20
    r13 = t113;

    // 0x14123a0f6: shr r13, cl
    r13 = t114;

    // 0x14123a0f9: or r12, r10
    r12 = t115;

    // 0x14123a0fc: xor r13, rdi
    r13 = t116;

    // 0x14123a0ff: imul r13, rax
    r13 = t117;

    // 0x14123a103: xor r13, rsi
    r13 = t118;

    // 0x14123a110: xor rax, r13
    rax = t119;

    // 0x14123a116: mov r13, r11
    r13 = v4366;

    // 0x14123a119: mov r11, qword ptr [rbp - 0x30]
    r11 = v3683;

    // 0x14123a120: mov rdx, rcx
    rdx = v4704;

    // 0x14123a131: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3274;

    // 0x14123a138: or rax, r12
    rax = t120;

    // 0x14123a140: sete al
    rax = t121;

    // 0x14123a14d: or rdx, qword ptr [rbp - 0x40]
    rdx = v4711;

    // 0x14123a15f: mov rsi, rcx
    rsi = v4793;

    // 0x14123a162: or rsi, rbx
    rsi = v4284;

    // 0x14123a165: or rsi, rax
    rsi = v4808;

    // 0x14123a168: or rsi, rdx
    rsi = v4815;

    // 0x14123a174: or r9, qword ptr [rbp - 0x10]
    r9 = t122;

    // 0x14123a178: setne al
    rax = t123;

    // 0x14123a17b: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3101;

    // 0x14123a182: or cl, byte ptr [rbp - 0xe0]
    rcx = t124;

    // 0x14123a188: or cl, byte ptr [rbp - 0xd0]
    rcx = t125;

    // 0x14123a18e: movzx ecx, cl
    rcx = t126;

    // 0x14123a191: and ecx, eax
    rcx = t127;

    // 0x14123a193: or rcx, rsi
    rcx = t128;

    // 0x14123a1a0: imul rax, rcx
    rax = t129;

    // 0x14123a1ae: add rcx, rax
    rcx = t130;

    // 0x14123a1b1: mov rax, qword ptr [rbp - 0x98]
    rax = v2673;

    // 0x14123a1b8: imul rcx, qword ptr [rax + 0x30]
    rcx = t131;

    // 0x14123a1c4: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x14123a1db: mov rdx, qword ptr [rax + 0xa8]
    rdx = v2315;

    // 0x14123a1e2: mov rcx, qword ptr [rax + 0xc0]
    rcx = v2390;

    // 0x14123a1f0: mov rcx, qword ptr [rax + 0x150]
    rcx = v2403;

    // 0x14123a1fe: mov rcx, qword ptr [rax + 0x158]
    rcx = v2059;

    // 0x14123a209: mov rsi, qword ptr [rax + 0x170]
    rsi = v2049;

    // 0x14123a217: mov rax, qword ptr [rbp - 0x20]
    rax = v3255;

    // 0x14123a21f: mov r10, rdx
    r10 = v4950;

    // 0x14123a222: mov rcx, rdx
    rcx = v4950;

    // 0x14123a253: mov r9, qword ptr [rbp - 0x38]
    r9 = v3223;

    // 0x14123a257: imul rdx, r9
    rdx = t132;

    // 0x14123a265: mov rax, r8
    rax = v5068;

    // 0x14123a268: sub rax, rdx
    rax = t133;

    // 0x14123a26b: add rdx, rbx
    rdx = t134;

    // 0x14123a26e: imul rax, r13
    rax = v5078;

    // 0x14123a280: mov rsi, rdi
    rsi = v4737;

    // 0x14123a296: imul r12, r9
    r12 = t135;

    // 0x14123a2a7: lea r9, [r12 + rbx]
    r9 = t136;

    // 0x14123a2c1: imul rdx, r11
    rdx = v5171;

    // 0x14123a2d2: sub rax, r12
    rax = t137;

    // 0x14123a2d5: add r10, rax
    r10 = t138;

    // 0x14123a2d8: sub r8, r12
    r8 = t139;

    // 0x14123a2db: imul r10, r13
    r10 = v5209;

    // 0x14123a2df: add r9, r10
    r9 = t140;

    // 0x14123a2e2: sub r8, r10
    r8 = t141;

    // 0x14123a324: mov r11, qword ptr [rbp - 0xf0]
    r11 = v3731;

    // 0x14123a32f: mov rdi, qword ptr [rbp - 0x100]
    rdi = v3739;

    // 0x14123a336: lea rax, [r10 + rdi]
    rax = t142;

    // 0x14123a33a: imul rax, r13
    rax = v5323;

    // 0x14123a33e: mov r12, r13
    r12 = v4700;

    // 0x14123a341: add rax, rdx
    rax = t143;

    // 0x14123a352: mov r13, qword ptr [rbp - 0x78]
    r13 = v4978;

    // 0x14123a356: imul r8, r13
    r8 = t144;

    // 0x14123a35a: lea r9, [r8 + rcx]
    r9 = t145;

    // 0x14123a365: add r8, rax
    r8 = t146;

    // 0x14123a386: add rax, r9
    rax = t147;

    // 0x14123a396: mov rcx, rsi
    rcx = v5111;

    // 0x14123a399: add rdx, r9
    rdx = t148;

    // 0x14123a39c: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3223;

    // 0x14123a3a0: imul rax, rsi
    rax = t149;

    // 0x14123a3a4: sub rdx, rax
    rdx = t150;

    // 0x14123a3b1: add r10, rdx
    r10 = t151;

    // 0x14123a3c2: imul r9, r13
    r9 = t152;

    // 0x14123a3c6: add r9, rax
    r9 = t153;

    // 0x14123a3c9: sub r8, rax
    r8 = t154;

    // 0x14123a3cc: imul r10, r12
    r10 = v5443;

    // 0x14123a3d0: add r9, r10
    r9 = t155;

    // 0x14123a3d3: sub r8, r10
    r8 = t156;

    // 0x14123a40e: mov r13, rcx
    r13 = v5417;

    // 0x14123a421: imul rbx, qword ptr [rbp - 0x30]
    rbx = v5548;

    // 0x14123a426: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4952;

    // 0x14123a42d: sub rdx, r14
    rdx = v5560;

    // 0x14123a436: imul r10, rsi
    r10 = t157;

    // 0x14123a43a: mov r11, rsi
    r11 = v5427;

    // 0x14123a43d: add r14, r10
    r14 = v5586;

    // 0x14123a440: sub rax, r10
    rax = t158;

    // 0x14123a450: add rdx, rax
    rdx = t159;

    // 0x14123a453: imul rdx, r12
    rdx = v5618;

    // 0x14123a457: add rdx, r14
    rdx = t160;

    // 0x14123a468: mov rsi, rdi
    rsi = v5321;

    // 0x14123a46b: xor rsi, rax
    rsi = t161;

    // 0x14123a46e: imul rsi, rax
    rsi = t162;

    // 0x14123a472: mov rcx, rsi
    rcx = v5660;

    // 0x14123a475: shr rcx, 0x3c
    rcx = t163;

    // 0x14123a479: mov rdx, rsi
    rdx = v5660;

    // 0x14123a47c: shr rdx, 0x20
    rdx = t164;

    // 0x14123a480: shr rdx, cl
    rdx = t165;

    // 0x14123a483: xor rdx, rsi
    rdx = t166;

    // 0x14123a486: imul rdx, rax
    rdx = t167;

    // 0x14123a48a: xor rdx, qword ptr [rbp - 0x108]
    rdx = t168;

    // 0x14123a49f: add rax, rdx
    rax = t169;

    // 0x14123a4a9: sete cl
    rcx = t170;

    // 0x14123a4ac: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4036;

    // 0x14123a4b0: and esi, ecx
    rsi = t171;

    // 0x14123a4c0: mov r9, qword ptr [rbp - 0x50]
    r9 = v2916;

    // 0x14123a4c4: xor r9, rdx
    r9 = t172;

    // 0x14123a4c7: imul r9, rdx
    r9 = t173;

    // 0x14123a4cb: mov rcx, r9
    rcx = v5777;

    // 0x14123a4ce: shr rcx, 0x3c
    rcx = t174;

    // 0x14123a4d2: mov r8, r9
    r8 = v5777;

    // 0x14123a4d5: shr r8, 0x20
    r8 = t175;

    // 0x14123a4d9: shr r8, cl
    r8 = t176;

    // 0x14123a4dc: xor r8, r9
    r8 = t177;

    // 0x14123a4df: imul r8, rdx
    r8 = t178;

    // 0x14123a4e3: xor r8, qword ptr [rbp - 0x48]
    r8 = t179;

    // 0x14123a4e7: imul rax, rsi
    rax = t180;

    // 0x14123a4eb: sub r8, rax
    r8 = t181;

    // 0x14123a4f8: add rsi, r8
    rsi = t182;

    // 0x14123a4fb: imul rsi, r11
    rsi = t183;

    // 0x14123a509: mov r8, qword ptr [rbp - 0xb8]
    r8 = v4051;

    // 0x14123a510: xor r8, rdx
    r8 = v5850;

    // 0x14123a517: mov rcx, r8
    rcx = v5861;

    // 0x14123a51e: mov rdi, r8
    rdi = v5861;

    // 0x14123a528: add rsi, rax
    rsi = t184;

    // 0x14123a543: sub r14, rsi
    r14 = t185;

    // 0x14123a546: imul r14, qword ptr [rbp - 0x90]
    r14 = v5929;

    // 0x14123a54e: mov rax, rdi
    rax = v5909;

    // 0x14123a551: sub rax, rsi
    rax = t186;

    // 0x14123a554: sub rax, r14
    rax = t187;

    // 0x14123a561: add r15, rax
    r15 = t188;

    // 0x14123a56e: mov rdi, qword ptr [rbp - 0x150]
    rdi = v3350;

    // 0x14123a575: xor rdi, rax
    rdi = v5969;

    // 0x14123a57c: mov rcx, rdi
    rcx = v5980;

    // 0x14123a583: mov rdx, rdi
    rdx = v5980;

    // 0x14123a5a0: sub rdx, rsi
    rdx = t189;

    // 0x14123a5a3: sub rdx, r14
    rdx = t190;

    // 0x14123a5a6: sub rdx, r15
    rdx = v6039;

    // 0x14123a5b3: add r8, rdx
    r8 = t191;

    // 0x14123a5b6: mov rax, qword ptr [rbp - 0xc8]
    rax = v4924;

    // 0x14123a5bd: lea rbx, [rsi + rax]
    rbx = t192;

    // 0x14123a5c1: lea rax, [r14 + r15]
    rax = v5937;

    // 0x14123a5c5: add rbx, rax
    rbx = t193;

    // 0x14123a5c8: imul r8, qword ptr [rbp - 0x68]
    r8 = v6057;

    // 0x14123a5cd: add rax, rsi
    rax = t194;

    // 0x14123a5d0: add rax, r8
    rax = t195;

    // 0x14123a5dd: sub r9, rax
    r9 = t196;

    // 0x14123a5ed: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5372;

    // 0x14123a601: mov rax, qword ptr [rbp - 0x110]
    rax = v4937;

    // 0x14123a612: mov r12, qword ptr [rbp - 0x118]
    r12 = v4965;

    // 0x14123a619: mov rax, r12
    rax = v6158;

    // 0x14123a61c: mov r13, qword ptr [rbp - 0x18]
    r13 = v2805;

    // 0x14123a620: xor rax, r13
    rax = t197;

    // 0x14123a627: mov rax, qword ptr [rbp - 0x70]
    rax = v2818;

    // 0x14123a62b: imul rax, r13
    rax = t198;

    // 0x14123a633: lea rdx, [r11 + rcx]
    rdx = v6118;

    // 0x14123a649: add rax, r13
    rax = t199;

    // 0x14123a656: xor r13, rdx
    r13 = t200;

    // 0x14123a659: imul r13, rdx
    r13 = t201;

    // 0x14123a65d: mov rcx, r13
    rcx = v6235;

    // 0x14123a660: shr rcx, 0x3c
    rcx = t202;

    // 0x14123a664: mov r10, r13
    r10 = v6235;

    // 0x14123a667: shr r10, 0x20
    r10 = t203;

    // 0x14123a66b: shr r10, cl
    r10 = t204;

    // 0x14123a66e: xor r10, r13
    r10 = t205;

    // 0x14123a671: imul r10, rdx
    r10 = t206;

    // 0x14123a675: xor r10, qword ptr [rbp - 0x138]
    r10 = t207;

    // 0x14123a67c: mov rdx, r10
    rdx = v6275;

    // 0x14123a67f: sub rdx, rsi
    rdx = t208;

    // 0x14123a682: sub rdx, r14
    rdx = t209;

    // 0x14123a685: sub rdx, r15
    rdx = v6292;

    // 0x14123a688: add rbx, r8
    rbx = t210;

    // 0x14123a68b: sub rdx, r8
    rdx = t211;

    // 0x14123a68e: mov r15, qword ptr [rbp - 0x80]
    r15 = v4793;

    // 0x14123a696: add rbx, r9
    rbx = v6308;

    // 0x14123a699: sub rdx, r9
    rdx = v6316;

    // 0x14123a6a6: add rcx, rdx
    rcx = t212;

    // 0x14123a6a9: mov rdi, qword ptr [rbp - 0x88]
    rdi = v4757;

    // 0x14123a6b4: add rcx, rbx
    rcx = v6330;

    // 0x14123a6cc: mov r9, qword ptr [rbp - 0x58]
    r9 = v2792;

    // 0x14123a6da: imul rdx, r9
    rdx = t213;

    // 0x14123a6e8: add rdx, r8
    rdx = t214;

    // 0x14123a6eb: imul rdx, qword ptr [rbp - 0x28]
    rdx = t215;

    // 0x14123a6f0: add r9, rdx
    r9 = t216;

    // 0x14123a6f3: mov r14, rdx
    r14 = v6409;

    // 0x14123a6f6: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v5010;

    // 0x14123a6fd: sub rdx, r9
    rdx = t217;

    // 0x14123a700: mov rbx, r9
    rbx = v6413;

    // 0x14123a703: add rsi, rdx
    rsi = t218;

    // 0x14123a721: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3223;

    // 0x14123a725: imul rsi, rcx
    rsi = t219;

    // 0x14123a729: xor r9, r12
    r9 = t220;

    // 0x14123a72c: mov rdx, r8
    rdx = v6399;

    // 0x14123a72f: sub rdx, rbx
    rdx = t221;

    // 0x14123a732: add r9, rdx
    r9 = t222;

    // 0x14123a735: sub r9, rsi
    r9 = t223;

    // 0x14123a738: mov r13, qword ptr [rbp - 0x90]
    r13 = v4284;

    // 0x14123a73f: imul r9, r13
    r9 = v6493;

    // 0x14123a743: add r14, rsi
    r14 = t224;

    // 0x14123a746: add r14, r9
    r14 = t225;

    // 0x14123a749: sub r8, r14
    r8 = t226;

    // 0x14123a74c: add rdx, qword ptr [rbp - 0x10]
    rdx = t227;

    // 0x14123a750: sub rdx, rsi
    rdx = t228;

    // 0x14123a753: add rsi, rbx
    rsi = t229;

    // 0x14123a756: sub rdx, r9
    rdx = t230;

    // 0x14123a759: add rsi, r9
    rsi = t231;

    // 0x14123a75c: mov r9, r8
    r9 = v6523;

    // 0x14123a764: sub rdx, r9
    rdx = v6555;

    // 0x14123a767: sub r8, r9
    r8 = v6523;

    // 0x14123a76a: add rsi, r9
    rsi = v6563;

    // 0x14123a76d: imul rdx, qword ptr [rbp - 0x68]
    rdx = v6577;

    // 0x14123a772: sub r8, rdx
    r8 = t232;

    // 0x14123a775: add rsi, rdx
    rsi = t233;

    // 0x14123a782: add r9, rsi
    r9 = t234;

    // 0x14123a785: mov rdx, rdi
    rdx = v6356;

    // 0x14123a788: or rdx, r15
    rdx = v6324;

    // 0x14123a78f: mov rsi, r15
    rsi = v6324;

    // 0x14123a796: add r9, r8
    r9 = v6623;

    // 0x14123a799: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3101;

    // 0x14123a7a0: or rdx, qword ptr [rbp - 0xe0]
    rdx = t235;

    // 0x14123a7a7: mov r15, qword ptr [rbp - 0xd0]
    r15 = v3205;

    // 0x14123a7ae: or r15, rdx
    r15 = t236;

    // 0x14123a7bb: mov r8, qword ptr [rbp - 0x20]
    r8 = v5372;

    // 0x14123a7d4: add r14, rdx
    r14 = v6693;

    // 0x14123a7d7: mov rdx, qword ptr [rbp - 0x70]
    rdx = v6184;

    // 0x14123a7db: add rdx, r14
    rdx = t237;

    // 0x14123a7de: mov r8, qword ptr [rbp - 0x28]
    r8 = v5748;

    // 0x14123a7e2: or r8, rcx
    r8 = t238;

    // 0x14123a7e5: imul rdx, r8
    rdx = t239;

    // 0x14123a7e9: sub r14, rdx
    r14 = t240;

    // 0x14123a7ec: add rax, rdx
    rax = t241;

    // 0x14123a7f9: add rbx, rax
    rbx = t242;

    // 0x14123a7fc: imul r14, qword ptr [rbp - 0xa8]
    r14 = v6736;

    // 0x14123a804: add rbx, r14
    rbx = t243;

    // 0x14123a811: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4051;

    // 0x14123a81c: mov rcx, qword ptr [rbp - 0x120]
    rcx = v5275;

    // 0x14123a823: add rdx, rcx
    rdx = v6782;

    // 0x14123a826: add rax, rcx
    rax = v6782;

    // 0x14123a829: mov r14, r15
    r14 = v6676;

    // 0x14123a82c: or r14, qword ptr [rbp - 0xc0]
    r14 = t244;

    // 0x14123a833: or r14, r13
    r14 = t245;

    // 0x14123a836: imul r14, rdx
    r14 = t246;

    // 0x14123a83a: sub rax, r14
    rax = t247;

    // 0x14123a83d: sub rdx, r14
    rdx = t248;

    // 0x14123a840: add r14, qword ptr [rbp - 0x130]
    r14 = t249;

    // 0x14123a84b: sub rdx, rax
    rdx = v6828;

    // 0x14123a84e: add r14, rax
    r14 = v6836;

    // 0x14123a855: add r14, rdx
    r14 = v6856;

    // 0x14123a858: mov rax, qword ptr [rbp - 0x160]
    rax = v4384;

    // 0x14123a866: mov rcx, r12
    rcx = v6158;

    // 0x14123a869: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6164;

    // 0x14123a86d: sub rcx, rsi
    rcx = t250;

    // 0x14123a87a: mov rax, qword ptr [rbp - 0x178]
    rax = v3661;

    // 0x14123a881: or rax, qword ptr [rbp - 0x180]
    rax = v3563;

    // 0x14123a888: mov r15b, byte ptr [rbp - 1]
    r15 = t251;

    // 0x14123a88f: or rax, qword ptr [rbp - 0x188]
    rax = v3512;

    // 0x14123a896: mov rax, qword ptr [rbp - 0x98]
    rax = v2673;

    // 0x14123a89d: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6362;

    // 0x14123a8a8: mov r9, qword ptr [rbp - 0x140]
    r9 = v4909;

    // 0x14123a8c1: mov r14, rax
    r14 = v6931;

    // 0x14123a8c4: setne bl
    rbx = t252;

    // 0x14123a8c7: or bl, r15b
    rbx = t252;

    // 0x14123a8d4: mov rbx, qword ptr [rbp - 0x58]
    rbx = v6633;

    // 0x14123a8d8: or r9, rbx
    r9 = v7014;

    // 0x14123a8df: add r9, rsi
    r9 = v6887;

    // 0x14123a8f3: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5372;

    // 0x14123a90c: add rax, r11
    rax = v7060;

    // 0x14123a90f: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4978;

    // 0x14123a91d: imul rdx, rcx
    rdx = t253;

    // 0x14123a921: add rdx, rax
    rdx = t254;

    // 0x14123a924: imul rdx, r8
    rdx = t255;

    // 0x14123a928: sub rax, rdx
    rax = t256;

    // 0x14123a92b: mov rdi, rdx
    rdi = v7092;

    // 0x14123a92e: imul rax, qword ptr [rbp - 0xa8]
    rax = v7096;

    // 0x14123a945: add rdx, rcx
    rdx = t257;

    // 0x14123a948: add rdx, rdi
    rdx = t258;

    // 0x14123a955: add rdi, rdx
    rdi = t259;

    // 0x14123a958: add rdi, rax
    rdi = t260;

    // 0x14123a965: and rdx, r12
    rdx = t261;

    // 0x14123a968: add rdx, rdx
    rdx = t262;

    // 0x14123a975: lea rax, [r12 + r8]
    rax = t263;

    // 0x14123a979: mov r9, rax
    r9 = v7169;

    // 0x14123a97c: sub rax, rdx
    rax = t264;

    // 0x14123a989: and r9, rdx
    r9 = t265;

    // 0x14123a98c: mov r11, r12
    r11 = v6158;

    // 0x14123a98f: shr r11, 0x2a
    r11 = t266;

    // 0x14123a993: shr r12, 0x29
    r12 = t267;

    // 0x14123a997: and r12d, 0x61fb1
    r12 = t268;

    // 0x14123a9a1: adc r11d, 0
    r11 = t269;

    // 0x14123a9a5: and rax, rdx
    rax = t270;

    // 0x14123a9ab: sbb r11d, r12d
    r11 = t271;

    // 0x14123a9b5: add r11d, 0x230fd8
    r11 = t272;

    // 0x14123a9bc: shl r11, 0x2a
    r11 = t273;

    // 0x14123a9c0: mov rcx, qword ptr [rbp - 0x158]
    rcx = v4991;

    // 0x14123a9c7: sub rax, rcx
    rax = t274;

    // 0x14123a9ca: add rax, r11
    rax = t275;

    // 0x14123a9cd: mov r9, qword ptr [rbp - 0x38]
    r9 = v3223;

    // 0x14123a9d1: imul rax, r9
    rax = t276;

    // 0x14123a9df: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3274;

    // 0x14123a9e6: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v5010;

    // 0x14123a9ed: sub rdi, rcx
    rdi = t277;

    // 0x14123a9f0: add rdx, rdi
    rdx = t278;

    // 0x14123a9f3: mov r8, rdi
    r8 = v7319;

    // 0x14123a9f6: sub rdx, rax
    rdx = t279;

    // 0x14123aa03: add rdi, rdx
    rdi = t280;

    // 0x14123aa13: add rdx, r8
    rdx = t281;

    // 0x14123aa16: imul rdi, r13
    rdi = v7347;

    // 0x14123aa1a: sub rdx, rax
    rdx = t282;

    // 0x14123aa1d: sub rdx, rdi
    rdx = t283;

    // 0x14123aa2a: add r8, rdx
    r8 = t284;

    // 0x14123aa2d: imul r8, qword ptr [rbp - 0xc0]
    r8 = v7394;

    // 0x14123aa35: add rdi, rax
    rdi = t285;

    // 0x14123aa38: add rdi, r8
    rdi = t286;

    // 0x14123aa3b: add rcx, rdi
    rcx = t287;

    // 0x14123aa3e: neg rdi
    rdi = t288;

    // 0x14123aa45: add rdi, rcx
    rdi = v7422;

    // 0x14123aa59: add rax, qword ptr [rbp - 0x30]
    rax = t289;

    // 0x14123aa5d: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5748;

    // 0x14123aa61: imul rax, rdi
    rax = t290;

    // 0x14123aa65: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5909;

    // 0x14123aa69: sub rcx, rax
    rcx = t291;

    // 0x14123aa76: add rdx, rcx
    rdx = t292;

    // 0x14123aa79: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4408;

    // 0x14123aa81: add rdx, rax
    rdx = v7473;

    // 0x14123aa8e: sub rax, rdx
    rax = t293;

    // 0x14123aa91: mov r11, qword ptr [rbp - 0x80]
    r11 = v4793;

    // 0x14123aa99: sub r10, rdx
    r10 = t294;

    // 0x14123aa9c: sub r10, rax
    r10 = v7527;

    // 0x14123aaa9: add rsi, r10
    rsi = t295;

    // 0x14123aaac: add rdx, qword ptr [rbp - 0xc8]
    rdx = t296;

    // 0x14123aab3: mov rbx, qword ptr [rbp - 0x88]
    rbx = v4757;

    // 0x14123aabe: add rdx, rax
    rdx = v7553;

    // 0x14123aacb: add rax, rdx
    rax = t297;

    // 0x14123aace: add rax, rsi
    rax = v7577;

    // 0x14123aae2: imul rax, rdi
    rax = t298;

    // 0x14123aaf0: imul rsi, rdi
    rsi = t299;

    // 0x14123aafe: add rdx, rsi
    rdx = t300;

    // 0x14123ab01: imul rdx, r9
    rdx = t301;

    // 0x14123ab05: sub rsi, rdx
    rsi = t302;

    // 0x14123ab12: add rdi, rsi
    rdi = t303;

    // 0x14123ab15: imul rdi, r13
    rdi = v7640;

    // 0x14123ab19: sub rsi, rdi
    rsi = t304;

    // 0x14123ab26: lea r9, [rsi + r8]
    r9 = t305;

    // 0x14123ab2e: sub rsi, r9
    rsi = v7652;

    // 0x14123ab3b: add r10, rsi
    r10 = t306;

    // 0x14123ab3e: imul r10, qword ptr [rbp - 0x68]
    r10 = v7678;

    // 0x14123ab43: sub rsi, r10
    rsi = t307;

    // 0x14123ab46: add r8, rsi
    r8 = t308;

    // 0x14123ab4d: sub rsi, r8
    rsi = v7690;

    // 0x14123ab5a: add r11, rsi
    r11 = t309;

    // 0x14123ab61: add rax, qword ptr [rbp - 0xb0]
    rax = t310;

    // 0x14123ab68: add rax, rdx
    rax = t311;

    // 0x14123ab6b: add rax, rdi
    rax = t312;

    // 0x14123ab6e: add rax, r9
    rax = v7748;

    // 0x14123ab71: add rax, r10
    rax = t313;

    // 0x14123ab74: add rax, r8
    rax = v7764;

    // 0x14123ab77: add rax, r11
    rax = v7772;

    // 0x14123ab84: add rdx, rax
    rdx = t314;

    // 0x14123ab87: add rdx, qword ptr [rbp - 0x18]
    rdx = t315;

    // 0x14123ab8b: mov r12, r14
    r12 = v6992;

    // 0x14123ab95: pop rbp
    rbp = v2057;

    // 0x14045a236: mov rsp, r12
    rsp = v7806;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6657;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6957;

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
    rsi = v6766;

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
    rax = v6868;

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

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7027;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7142;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7442;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140092f98: sub rsp, 0x58
    rsp = 0x7fff001fef60;

    // 0x140092f9c: mov rsi, rdx
    rsi = v7890;

    // 0x140092f9f: mov rax, rcx
    rax = v7834;

    // 0x140092fac: imul rcx, rdx
    rcx = t316;

    // 0x140092fb0: mov r8, rcx
    r8 = v8022;

    // 0x140092fb3: shr r8, 0x20
    r8 = t317;

    // 0x140092fb7: mov r9, rcx
    r9 = v8022;

    // 0x140092fba: shr rcx, 0x3c
    rcx = t318;

    // 0x140092fbe: shr r8, cl
    r8 = t319;

    // 0x140092fca: mov rdi, qword ptr [rsi]
    rdi = 0x0;

    // 0x140092fd6: xor r9, r8
    r9 = t320;

    // 0x140092fd9: imul r9, rdx
    r9 = t321;

    // 0x140092fdd: xor r9, rax
    r9 = t322;

    // 0x140092fea: imul rcx, r9
    rcx = t323;

    // 0x140092ff8: xor rdx, rax
    rdx = t324;

    // 0x140092ffb: xor rdx, rcx
    rdx = t325;

    // 0x14009300d: imul rcx, r9
    rcx = t326;

    // 0x14009301b: xor rdx, rcx
    rdx = t327;

    // 0x14009302d: imul rcx, r9
    rcx = t328;

    // 0x14009303b: imul rdx, r9
    rdx = t329;

    // 0x140093049: xor r14, rax
    r14 = t330;

    // 0x14009304c: xor r14, rdx
    r14 = t331;

    // 0x140093059: xor rax, rcx
    rax = t332;

    // 0x14009306b: imul rax, r9
    rax = t333;

    // 0x140093076: sub rcx, rax
    rcx = t334;

    // 0x140093088: imul rax, r9
    rax = t335;

    // 0x140093093: sub rbx, rax
    rbx = t336;

    // 0x14009309d: sub rbp, rax
    rbp = t337;

    // 0x1400930a7: sub r13, rax
    r13 = t338;

    // 0x1400930b4: imul rax, r9
    rax = t339;

    // 0x1400930bf: sub rcx, rax
    rcx = t340;

    // 0x1400930d6: imul rax, r9
    rax = t341;

    // 0x1400930e1: sub r12, rax
    r12 = t342;

    // 0x140093196: imul ecx, dword ptr [rsp + 0x28], 0x29d60145
    rcx = t343;

    // 0x14009319e: xor ecx, 0xb5116c32
    rcx = t344;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t345;
    *(uint8_t*)0x7fff001fee4e = t346;
    *(uint8_t*)0x7fff001fee4d = t347;
    *(uint8_t*)0x7fff001fee4c = t348;
    *(uint8_t*)0x7fff001fee4b = t349;
    *(uint8_t*)0x7fff001fee4a = t350;
    *(uint8_t*)0x7fff001fee49 = t351;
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
    *(uint8_t*)0x7fff001fee77 = t352;
    *(uint8_t*)0x7fff001fee76 = t353;
    *(uint8_t*)0x7fff001fee75 = t354;
    *(uint8_t*)0x7fff001fee74 = t355;
    *(uint8_t*)0x7fff001fee73 = t356;
    *(uint8_t*)0x7fff001fee72 = t357;
    *(uint8_t*)0x7fff001fee71 = t358;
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
    *(uint8_t*)0x7fff001fee97 = t359;
    *(uint8_t*)0x7fff001fee96 = t360;
    *(uint8_t*)0x7fff001fee95 = t361;
    *(uint8_t*)0x7fff001fee94 = t362;
    *(uint8_t*)0x7fff001fee93 = t363;
    *(uint8_t*)0x7fff001fee92 = t364;
    *(uint8_t*)0x7fff001fee91 = t365;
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
    *(uint8_t*)0x7fff001feecf = t366;
    *(uint8_t*)0x7fff001feece = t367;
    *(uint8_t*)0x7fff001feecd = t368;
    *(uint8_t*)0x7fff001feecc = t369;
    *(uint8_t*)0x7fff001feecb = t370;
    *(uint8_t*)0x7fff001feeca = t371;
    *(uint8_t*)0x7fff001feec9 = t372;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t373;
    *(uint8_t*)0x7fff001fee26 = t374;
    *(uint8_t*)0x7fff001fee25 = t375;
    *(uint8_t*)0x7fff001fee24 = t376;
    *(uint8_t*)0x7fff001fee23 = t377;
    *(uint8_t*)0x7fff001fee22 = t378;
    *(uint8_t*)0x7fff001fee21 = t379;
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
    *(uint8_t*)0x7fff001fef2f = t380;
    *(uint8_t*)0x7fff001fef2e = t381;
    *(uint8_t*)0x7fff001fef2d = t382;
    *(uint8_t*)0x7fff001fef2c = t383;
    *(uint8_t*)0x7fff001fef2b = t384;
    *(uint8_t*)0x7fff001fef2a = t385;
    *(uint8_t*)0x7fff001fef29 = t386;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t387;
    *(uint8_t*)0x7fff001fef3e = t388;
    *(uint8_t*)0x7fff001fef3d = t389;
    *(uint8_t*)0x7fff001fef3c = t390;
    *(uint8_t*)0x7fff001fef3b = t391;
    *(uint8_t*)0x7fff001fef3a = t392;
    *(uint8_t*)0x7fff001fef39 = t393;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t394;
    *(uint8_t*)0x7fff001fef46 = t395;
    *(uint8_t*)0x7fff001fef45 = t396;
    *(uint8_t*)0x7fff001fef44 = t397;
    *(uint8_t*)0x7fff001fef43 = t398;
    *(uint8_t*)0x7fff001fef42 = t399;
    *(uint8_t*)0x7fff001fef41 = t400;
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
    *(uint8_t*)0x7fff001fef67 = t401;
    *(uint8_t*)0x7fff001fef66 = t402;
    *(uint8_t*)0x7fff001fef65 = t403;
    *(uint8_t*)0x7fff001fef64 = t404;
    *(uint8_t*)0x7fff001fef63 = t405;
    *(uint8_t*)0x7fff001fef62 = t406;
    *(uint8_t*)0x7fff001fef61 = t407;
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
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t408;
    *(uint8_t*)0x7fff001fef96 = t409;
    *(uint8_t*)0x7fff001fef95 = t410;
    *(uint8_t*)0x7fff001fef94 = t411;
    *(uint8_t*)0x7fff001fef93 = t412;
    *(uint8_t*)0x7fff001fef92 = t413;
    *(uint8_t*)0x7fff001fef91 = t414;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t415;
    *(uint8_t*)0x7fff001fef9e = t416;
    *(uint8_t*)0x7fff001fef9d = t417;
    *(uint8_t*)0x7fff001fef9c = t418;
    *(uint8_t*)0x7fff001fef9b = t419;
    *(uint8_t*)0x7fff001fef9a = t420;
    *(uint8_t*)0x7fff001fef99 = t421;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t422;
    *(uint8_t*)0x7fff001fefb6 = t423;
    *(uint8_t*)0x7fff001fefb5 = t424;
    *(uint8_t*)0x7fff001fefb4 = t425;
    *(uint8_t*)0x7fff001fefb3 = t426;
    *(uint8_t*)0x7fff001fefb2 = t427;
    *(uint8_t*)0x7fff001fefb1 = t428;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14040eed7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1412619d9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1412619ea: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141239abf: push rbp
    *(uint8_t*)0x7fff001fee37 = t401;
    *(uint8_t*)0x7fff001fee36 = t402;
    *(uint8_t*)0x7fff001fee35 = t403;
    *(uint8_t*)0x7fff001fee34 = t404;
    *(uint8_t*)0x7fff001fee33 = t405;
    *(uint8_t*)0x7fff001fee32 = t406;
    *(uint8_t*)0x7fff001fee31 = t407;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141239acf: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t429;
    *(uint8_t*)0x7fff001fedde = t430;
    *(uint8_t*)0x7fff001feddd = t431;
    *(uint8_t*)0x7fff001feddc = t432;
    *(uint8_t*)0x7fff001feddb = t433;
    *(uint8_t*)0x7fff001fedda = t434;
    *(uint8_t*)0x7fff001fedd9 = t435;
    *(uint64_t*)0x7fff001fedd8 = v2792;

    // 0x141239adb: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t436;
    *(uint8_t*)0x7fff001fee1e = t437;
    *(uint8_t*)0x7fff001fee1d = t438;
    *(uint8_t*)0x7fff001fee1c = t439;
    *(uint8_t*)0x7fff001fee1b = t440;
    *(uint8_t*)0x7fff001fee1a = t441;
    *(uint8_t*)0x7fff001fee19 = t442;
    *(uint64_t*)0x7fff001fee18 = v2805;

    // 0x141239ae9: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v2818;

    // 0x141239b89: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v2992;

    // 0x141239b9a: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t443;
    *(uint8_t*)0x7fff001fede6 = t444;
    *(uint8_t*)0x7fff001fede5 = t445;
    *(uint8_t*)0x7fff001fede4 = t446;
    *(uint8_t*)0x7fff001fede3 = t447;
    *(uint8_t*)0x7fff001fede2 = t448;
    *(uint8_t*)0x7fff001fede1 = t449;
    *(uint64_t*)0x7fff001fede0 = v2916;

    // 0x141239bc3: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = t450;
    *(uint8_t*)0x7fff001fedee = t451;
    *(uint8_t*)0x7fff001feded = t452;
    *(uint8_t*)0x7fff001fedec = t453;
    *(uint8_t*)0x7fff001fedeb = t454;
    *(uint8_t*)0x7fff001fedea = t455;
    *(uint8_t*)0x7fff001fede9 = t456;
    *(uint64_t*)0x7fff001fede8 = v2965;

    // 0x141239bd9: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3101;

    // 0x141239c23: cmp rdi, rcx
    *(bytes<0>*)<sym> = t457;

    // 0x141239c29: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3205;

    // 0x141239c38: and ecx, eax
    *(bytes<0>*)<sym> = t458;

    // 0x141239c3a: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t459;
    *(uint8_t*)0x7fff001fedfe = t460;
    *(uint8_t*)0x7fff001fedfd = t461;
    *(uint8_t*)0x7fff001fedfc = t462;
    *(uint8_t*)0x7fff001fedfb = t463;
    *(uint8_t*)0x7fff001fedfa = t464;
    *(uint8_t*)0x7fff001fedf9 = t465;
    *(uint64_t*)0x7fff001fedf8 = v3223;

    // 0x141239c4f: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = t466;
    *(uint8_t*)0x7fff001fee16 = t467;
    *(uint8_t*)0x7fff001fee15 = t468;
    *(uint8_t*)0x7fff001fee14 = t469;
    *(uint8_t*)0x7fff001fee13 = t470;
    *(uint8_t*)0x7fff001fee12 = t471;
    *(uint8_t*)0x7fff001fee11 = t472;
    *(uint64_t*)0x7fff001fee10 = v3255;

    // 0x141239c65: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x35cba1d43d56d7d;

    // 0x141239c68: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141239c78: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x35cba1d43d56d7e;

    // 0x141239c82: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3307;

    // 0x141239d0f: mov qword ptr [rbp - 0x150], r10
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3350;

    // 0x141239d41: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v3512;

    // 0x141239d52: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = 0x6c;
    *(uint8_t*)0x7fff001fecee = 0x8;
    *(uint8_t*)0x7fff001feced = 0x76;
    *(uint8_t*)0x7fff001fecec = 0x8d;
    *(uint8_t*)0x7fff001feceb = 0x1;
    *(uint8_t*)0x7fff001fecea = 0xaf;
    *(uint8_t*)0x7fff001fece9 = 0xc8;
    *(uint64_t*)0x7fff001fece8 = v3437;

    // 0x141239d66: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3563;

    // 0x141239db5: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3661;

    // 0x141239dc6: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3683;

    // 0x141239dd7: cmp r15, rax
    *(bytes<0>*)<sym> = 0x9e30552989316690;

    // 0x141239ddd: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0x65;
    *(uint8_t*)0x7fff001fedd6 = 0x91;
    *(uint8_t*)0x7fff001fedd5 = 0x5e;
    *(uint8_t*)0x7fff001fedd4 = 0xb2;
    *(uint8_t*)0x7fff001fedd3 = 0xb3;
    *(uint8_t*)0x7fff001fedd2 = 0xd7;
    *(uint8_t*)0x7fff001fedd1 = 0x2d;
    *(uint64_t*)0x7fff001fedd0 = v3274;

    // 0x141239e55: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t473;
    *(uint8_t*)0x7fff001fed36 = t474;
    *(uint8_t*)0x7fff001fed35 = t475;
    *(uint8_t*)0x7fff001fed34 = t476;
    *(uint8_t*)0x7fff001fed33 = t477;
    *(uint8_t*)0x7fff001fed32 = t478;
    *(uint8_t*)0x7fff001fed31 = t479;
    *(uint64_t*)0x7fff001fed30 = v3739;

    // 0x141239e88: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t480;
    *(uint8_t*)0x7fff001fed2e = t481;
    *(uint8_t*)0x7fff001fed2d = t482;
    *(uint8_t*)0x7fff001fed2c = t483;
    *(uint8_t*)0x7fff001fed2b = t484;
    *(uint8_t*)0x7fff001fed2a = t485;
    *(uint8_t*)0x7fff001fed29 = t486;
    *(uint64_t*)0x7fff001fed28 = v3824;

    // 0x141239ea2: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t487;
    *(uint8_t*)0x7fff001fee26 = t488;
    *(uint8_t*)0x7fff001fee25 = t489;
    *(uint8_t*)0x7fff001fee24 = t490;
    *(uint8_t*)0x7fff001fee23 = t491;
    *(uint8_t*)0x7fff001fee22 = t492;
    *(uint8_t*)0x7fff001fee21 = t493;
    *(uint64_t*)0x7fff001fee20 = v3944;

    // 0x141239ee7: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4036;

    // 0x141239f2e: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v2673;

    // 0x141239f5d: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4051;

    // 0x141239f89: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x29;
    *(uint8_t*)0x7fff001fecce = 0xef;
    *(uint8_t*)0x7fff001feccd = 0x27;
    *(uint8_t*)0x7fff001feccc = 0x7;
    *(uint8_t*)0x7fff001feccb = 0xed;
    *(uint8_t*)0x7fff001fecca = 0x42;
    *(uint8_t*)0x7fff001fecc9 = 0xe9;
    *(uint64_t*)0x7fff001fecc8 = v4224;

    // 0x141239fa7: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = 0x23;
    *(uint8_t*)0x7fff001fecc6 = 0x44;
    *(uint8_t*)0x7fff001fecc5 = 0xd6;
    *(uint8_t*)0x7fff001fecc4 = 0xa5;
    *(uint8_t*)0x7fff001fecc3 = 0x5c;
    *(uint8_t*)0x7fff001fecc2 = 0x25;
    *(uint8_t*)0x7fff001fecc1 = 0x7a;
    *(uint64_t*)0x7fff001fecc0 = v4262;

    // 0x141239fba: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4284;

    // 0x14123a00d: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x11;
    *(uint8_t*)0x7fff001fecd6 = 0xd2;
    *(uint8_t*)0x7fff001fecd5 = 0x3;
    *(uint8_t*)0x7fff001fecd4 = 0xbf;
    *(uint8_t*)0x7fff001fecd3 = 0xc4;
    *(uint8_t*)0x7fff001fecd2 = 0x62;
    *(uint8_t*)0x7fff001fecd1 = 0x47;
    *(uint64_t*)0x7fff001fecd0 = v4384;

    // 0x14123a021: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4408;

    // 0x14123a0c3: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t494;
    *(uint8_t*)0x7fff001fecfe = t495;
    *(uint8_t*)0x7fff001fecfd = t496;
    *(uint8_t*)0x7fff001fecfc = t497;
    *(uint8_t*)0x7fff001fecfb = t498;
    *(uint8_t*)0x7fff001fecfa = t499;
    *(uint8_t*)0x7fff001fecf9 = t500;
    *(uint64_t*)0x7fff001fecf8 = v4537;

    // 0x14123a123: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4704;

    // 0x14123a127: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3731;

    // 0x14123a146: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4757;

    // 0x14123a151: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4775;

    // 0x14123a15b: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4793;

    // 0x14123a16b: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4822;

    // 0x14123a18e: movzx ecx, cl
    *(bytes<0>*)<sym> = t501;
    *(bytes<0>*)<sym> = t502;

    // 0x14123a191: and ecx, eax
    *(bytes<0>*)<sym> = t503;

    // 0x14123a1bd: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t504;
    *(uint8_t*)0x7fff001fecf6 = t505;
    *(uint8_t*)0x7fff001fecf5 = t506;
    *(uint8_t*)0x7fff001fecf4 = t507;
    *(uint8_t*)0x7fff001fecf3 = t508;
    *(uint8_t*)0x7fff001fecf2 = t509;
    *(uint8_t*)0x7fff001fecf1 = t510;
    *(uint64_t*)0x7fff001fecf0 = v4909;

    // 0x14123a1c7: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x16;
    *(uint8_t*)0x7fff001fed6e = 0xa3;
    *(uint8_t*)0x7fff001fed6d = 0xff;
    *(uint8_t*)0x7fff001fed6c = 0x2a;
    *(uint8_t*)0x7fff001fed6b = 0x9f;
    *(uint8_t*)0x7fff001fed6a = 0x4d;
    *(uint8_t*)0x7fff001fed69 = 0x22;
    *(uint64_t*)0x7fff001fed68 = v4924;

    // 0x14123a1d4: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4937;

    // 0x14123a1e9: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v4952;

    // 0x14123a1f7: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t511;
    *(uint8_t*)0x7fff001fed1e = t512;
    *(uint8_t*)0x7fff001fed1d = t513;
    *(uint8_t*)0x7fff001fed1c = t514;
    *(uint8_t*)0x7fff001fed1b = t515;
    *(uint8_t*)0x7fff001fed1a = t516;
    *(uint8_t*)0x7fff001fed19 = t517;
    *(uint64_t*)0x7fff001fed18 = v4965;

    // 0x14123a205: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t518;
    *(uint8_t*)0x7fff001fedbe = t519;
    *(uint8_t*)0x7fff001fedbd = t520;
    *(uint8_t*)0x7fff001fedbc = t521;
    *(uint8_t*)0x7fff001fedbb = t522;
    *(uint8_t*)0x7fff001fedba = t523;
    *(uint8_t*)0x7fff001fedb9 = t524;
    *(uint64_t*)0x7fff001fedb8 = v4978;

    // 0x14123a210: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = t525;
    *(uint8_t*)0x7fff001fecde = t526;
    *(uint8_t*)0x7fff001fecdd = t527;
    *(uint8_t*)0x7fff001fecdc = t528;
    *(uint8_t*)0x7fff001fecdb = t529;
    *(uint8_t*)0x7fff001fecda = t530;
    *(uint8_t*)0x7fff001fecd9 = t531;
    *(uint64_t*)0x7fff001fecd8 = v4991;

    // 0x14123a23c: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0xd1;
    *(uint8_t*)0x7fff001fed0e = 0xc0;
    *(uint8_t*)0x7fff001fed0d = 0xb2;
    *(uint8_t*)0x7fff001fed0c = 0x54;
    *(uint8_t*)0x7fff001fed0b = 0x9;
    *(uint8_t*)0x7fff001fed0a = 0x8b;
    *(uint8_t*)0x7fff001fed09 = 0x69;
    *(uint64_t*)0x7fff001fed08 = v5024;

    // 0x14123a272: mov qword ptr [rax + rdx], rsi
    *(uint8_t*)0x7fff001fed4f = t525;
    *(uint8_t*)0x7fff001fed4e = t526;
    *(uint8_t*)0x7fff001fed4d = t527;
    *(uint8_t*)0x7fff001fed4c = t528;
    *(uint8_t*)0x7fff001fed4b = t529;
    *(uint8_t*)0x7fff001fed4a = t530;
    *(uint8_t*)0x7fff001fed49 = t531;
    *(uint64_t*)0x7fff001fed48 = v4991;

    // 0x14123a2f2: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xf0;
    *(uint64_t*)0x7fff001fed90 = v5010;

    // 0x14123a309: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = 0xc0;
    *(uint8_t*)0x7fff001fed16 = 0x22;
    *(uint8_t*)0x7fff001fed15 = 0xef;
    *(uint8_t*)0x7fff001fed14 = 0xe0;
    *(uint8_t*)0x7fff001fed13 = 0x5f;
    *(uint8_t*)0x7fff001fed12 = 0x15;
    *(uint8_t*)0x7fff001fed11 = 0xda;
    *(uint64_t*)0x7fff001fed10 = v5275;

    // 0x14123a31d: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x3f;
    *(uint8_t*)0x7fff001fed06 = 0xdd;
    *(uint8_t*)0x7fff001fed05 = 0x10;
    *(uint8_t*)0x7fff001fed04 = 0x1f;
    *(uint8_t*)0x7fff001fed03 = 0xa0;
    *(uint8_t*)0x7fff001fed02 = 0xea;
    *(uint8_t*)0x7fff001fed01 = 0x25;
    *(uint64_t*)0x7fff001fed00 = v5296;

    // 0x14123a344: mov qword ptr [r8 + r9], rax
    *(uint8_t*)0x7fff001feca7 = t532;
    *(uint8_t*)0x7fff001feca6 = t533;
    *(uint8_t*)0x7fff001feca5 = t534;
    *(uint8_t*)0x7fff001feca4 = t535;
    *(uint8_t*)0x7fff001feca3 = t536;
    *(uint8_t*)0x7fff001feca2 = t537;
    *(uint8_t*)0x7fff001feca1 = t538;
    *(uint64_t*)0x7fff001feca0 = v5331;

    // 0x14123a375: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x67;
    *(uint8_t*)0x7fff001fee16 = 0x32;
    *(uint8_t*)0x7fff001fee15 = 0xdc;
    *(uint8_t*)0x7fff001fee14 = 0x1f;
    *(uint8_t*)0x7fff001fee13 = 0xf7;
    *(uint8_t*)0x7fff001fee12 = 0x13;
    *(uint8_t*)0x7fff001fee11 = 0x4;
    *(uint64_t*)0x7fff001fee10 = v5372;

    // 0x14123a45a: mov qword ptr [r8 + r9], rdx
    *(uint8_t*)0x7fff001ff00f = t539;
    *(uint8_t*)0x7fff001ff00e = t540;
    *(uint8_t*)0x7fff001ff00d = t541;
    *(uint8_t*)0x7fff001ff00c = t542;
    *(uint8_t*)0x7fff001ff00b = t543;
    *(uint8_t*)0x7fff001ff00a = t544;
    *(uint8_t*)0x7fff001ff009 = t545;
    *(uint64_t*)0x7fff001ff008 = v5630;

    // 0x14123a491: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t546;
    *(uint8_t*)0x7fff001fee06 = t547;
    *(uint8_t*)0x7fff001fee05 = t548;
    *(uint8_t*)0x7fff001fee04 = t549;
    *(uint8_t*)0x7fff001fee03 = t550;
    *(uint8_t*)0x7fff001fee02 = t551;
    *(uint8_t*)0x7fff001fee01 = t552;
    *(uint64_t*)0x7fff001fee00 = v5700;

    // 0x14123a4a4: cmp qword ptr [rbp - 0x10], 0
    *(bytes<0>*)<sym> = v3944;

    // 0x14123a4b0: and esi, ecx
    *(bytes<0>*)<sym> = t553;

    // 0x14123a4b2: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t554;
    *(uint8_t*)0x7fff001fee0e = t555;
    *(uint8_t*)0x7fff001fee0d = t556;
    *(uint8_t*)0x7fff001fee0c = t557;
    *(uint8_t*)0x7fff001fee0b = t558;
    *(uint8_t*)0x7fff001fee0a = t559;
    *(uint8_t*)0x7fff001fee09 = t560;
    *(uint64_t*)0x7fff001fee08 = v5748;

    // 0x14123a535: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x1a;
    *(uint8_t*)0x7fff001fede6 = 0x48;
    *(uint8_t*)0x7fff001fede5 = 0xed;
    *(uint8_t*)0x7fff001fede4 = 0xb0;
    *(uint8_t*)0x7fff001fede3 = 0xa4;
    *(uint8_t*)0x7fff001fede2 = 0xde;
    *(uint8_t*)0x7fff001fede1 = 0xbb;
    *(uint64_t*)0x7fff001fede0 = v5909;

    // 0x14123a623: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t561;
    *(uint8_t*)0x7fff001fee26 = t562;
    *(uint8_t*)0x7fff001fee25 = t563;
    *(uint8_t*)0x7fff001fee24 = t564;
    *(uint8_t*)0x7fff001fee23 = t565;
    *(uint8_t*)0x7fff001fee22 = t566;
    *(uint8_t*)0x7fff001fee21 = t567;
    *(uint64_t*)0x7fff001fee20 = v6164;

    // 0x14123a62f: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t568;
    *(uint8_t*)0x7fff001fedc6 = t569;
    *(uint8_t*)0x7fff001fedc5 = t570;
    *(uint8_t*)0x7fff001fedc4 = t571;
    *(uint8_t*)0x7fff001fedc3 = t572;
    *(uint8_t*)0x7fff001fedc2 = t573;
    *(uint8_t*)0x7fff001fedc1 = t574;
    *(uint64_t*)0x7fff001fedc0 = v6184;

    // 0x14123a637: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x67;
    *(uint8_t*)0x7fff001fedee = 0x32;
    *(uint8_t*)0x7fff001feded = 0xdc;
    *(uint8_t*)0x7fff001fedec = 0x1f;
    *(uint8_t*)0x7fff001fedeb = 0xf7;
    *(uint8_t*)0x7fff001fedea = 0x13;
    *(uint8_t*)0x7fff001fede9 = 0x4;
    *(uint64_t*)0x7fff001fede8 = v6199;

    // 0x14123a6b7: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t575;
    *(uint8_t*)0x7fff001fee1e = t576;
    *(uint8_t*)0x7fff001fee1d = t577;
    *(uint8_t*)0x7fff001fee1c = t578;
    *(uint8_t*)0x7fff001fee1b = t579;
    *(uint8_t*)0x7fff001fee1a = t580;
    *(uint8_t*)0x7fff001fee19 = t581;
    *(uint64_t*)0x7fff001fee18 = v6362;

    // 0x14123a78b: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6633;

    // 0x14123a8a1: mov qword ptr [rax], rdi
    *(uint8_t*)0x7fff001fee47 = t582;
    *(uint8_t*)0x7fff001fee46 = t583;
    *(uint8_t*)0x7fff001fee45 = t584;
    *(uint8_t*)0x7fff001fee44 = t585;
    *(uint8_t*)0x7fff001fee43 = t586;
    *(uint8_t*)0x7fff001fee42 = t587;
    *(uint8_t*)0x7fff001fee41 = t588;
    *(uint64_t*)0x7fff001fee40 = v6933;

    // 0x14123a8a4: mov qword ptr [rax + 8], r9
    *(uint8_t*)0x7fff001fee4f = t589;
    *(uint8_t*)0x7fff001fee4e = t590;
    *(uint8_t*)0x7fff001fee4d = t591;
    *(uint8_t*)0x7fff001fee4c = t592;
    *(uint8_t*)0x7fff001fee4b = t593;
    *(uint8_t*)0x7fff001fee4a = t594;
    *(uint8_t*)0x7fff001fee49 = t595;
    *(uint64_t*)0x7fff001fee48 = v6657;

    // 0x14123a8af: mov qword ptr [rax + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t596;
    *(uint8_t*)0x7fff001fee76 = t597;
    *(uint8_t*)0x7fff001fee75 = t598;
    *(uint8_t*)0x7fff001fee74 = t599;
    *(uint8_t*)0x7fff001fee73 = t600;
    *(uint8_t*)0x7fff001fee72 = t601;
    *(uint8_t*)0x7fff001fee71 = t602;
    *(uint64_t*)0x7fff001fee70 = v6957;

    // 0x14123a8b3: mov qword ptr [rax + 0x88], rbx
    *(uint8_t*)0x7fff001feecf = t603;
    *(uint8_t*)0x7fff001feece = t604;
    *(uint8_t*)0x7fff001feecd = t605;
    *(uint8_t*)0x7fff001feecc = t606;
    *(uint8_t*)0x7fff001feecb = t607;
    *(uint8_t*)0x7fff001feeca = t608;
    *(uint8_t*)0x7fff001feec9 = t609;
    *(uint64_t*)0x7fff001feec8 = v6766;

    // 0x14123a8ba: mov qword ptr [rax + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = t610;
    *(uint8_t*)0x7fff001fef36 = t611;
    *(uint8_t*)0x7fff001fef35 = t612;
    *(uint8_t*)0x7fff001fef34 = t613;
    *(uint8_t*)0x7fff001fef33 = t614;
    *(uint8_t*)0x7fff001fef32 = t615;
    *(uint8_t*)0x7fff001fef31 = t616;
    *(uint64_t*)0x7fff001fef30 = v6868;

    // 0x14123a8e2: mov qword ptr [rax + 0x150], r9
    *(uint8_t*)0x7fff001fef97 = t617;
    *(uint8_t*)0x7fff001fef96 = t618;
    *(uint8_t*)0x7fff001fef95 = t619;
    *(uint8_t*)0x7fff001fef94 = t620;
    *(uint8_t*)0x7fff001fef93 = t621;
    *(uint8_t*)0x7fff001fef92 = t622;
    *(uint8_t*)0x7fff001fef91 = t623;
    *(uint64_t*)0x7fff001fef90 = v7027;

    // 0x14123a997: and r12d, 0x61fb1
    *(bytes<0>*)<sym> = t624;

    // 0x14123a99e: cmp r9, r8
    *(bytes<0>*)<sym> = t625;

    // 0x14123a9a1: adc r11d, 0
    *(bytes<0>*)<sym> = t626;

    // 0x14123a9a8: cmp r9, rax
    *(bytes<0>*)<sym> = t627;

    // 0x14123a9ab: sbb r11d, r12d
    *(bytes<0>*)<sym> = t628;

    // 0x14123a9ae: mov qword ptr [r14 + 0x158], rdi
    *(uint8_t*)0x7fff001fef9f = t629;
    *(uint8_t*)0x7fff001fef9e = t630;
    *(uint8_t*)0x7fff001fef9d = t631;
    *(uint8_t*)0x7fff001fef9c = t632;
    *(uint8_t*)0x7fff001fef9b = t633;
    *(uint8_t*)0x7fff001fef9a = t634;
    *(uint8_t*)0x7fff001fef99 = t635;
    *(uint64_t*)0x7fff001fef98 = v7142;

    // 0x14123a9b5: add r11d, 0x230fd8
    *(bytes<0>*)<sym> = t636;

    // 0x14123aa48: mov qword ptr [r14 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t637;
    *(uint8_t*)0x7fff001fefb6 = t638;
    *(uint8_t*)0x7fff001fefb5 = t639;
    *(uint8_t*)0x7fff001fefb4 = t640;
    *(uint8_t*)0x7fff001fefb3 = t641;
    *(uint8_t*)0x7fff001fefb2 = t642;
    *(uint8_t*)0x7fff001fefb1 = t643;
    *(uint64_t*)0x7fff001fefb0 = v7442;

    // 0x14123aad1: mov qword ptr [r14 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t644;
    *(uint8_t*)0x7fff001fefde = t645;
    *(uint8_t*)0x7fff001fefdd = t646;
    *(uint8_t*)0x7fff001fefdc = t647;
    *(uint8_t*)0x7fff001fefdb = t648;
    *(uint8_t*)0x7fff001fefda = t649;
    *(uint8_t*)0x7fff001fefd9 = t650;
    *(uint64_t*)0x7fff001fefd8 = v7585;

    // 0x14045a239: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0xa2;
    *(uint64_t*)0x7fff001fee38 = 0x14045a23e;

    // 0x14045a246: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0xa2;
    *(uint64_t*)0x7fff001feff8 = 0x14045a24a;

    // 0x140092f8c: push r15
    *(uint8_t*)0x7fff001feff7 = t651;
    *(uint8_t*)0x7fff001feff6 = t652;
    *(uint8_t*)0x7fff001feff5 = t653;
    *(uint8_t*)0x7fff001feff4 = t654;
    *(uint8_t*)0x7fff001feff3 = t655;
    *(uint8_t*)0x7fff001feff2 = t656;
    *(uint8_t*)0x7fff001feff1 = t657;
    *(uint64_t*)0x7fff001feff0 = v7870;

    // 0x140092f8e: push r14
    *(uint8_t*)0x7fff001fefef = t658;
    *(uint8_t*)0x7fff001fefee = t659;
    *(uint8_t*)0x7fff001fefed = t660;
    *(uint8_t*)0x7fff001fefec = t661;
    *(uint8_t*)0x7fff001fefeb = t662;
    *(uint8_t*)0x7fff001fefea = t663;
    *(uint8_t*)0x7fff001fefe9 = t664;
    *(uint64_t*)0x7fff001fefe8 = v7846;

    // 0x140092f90: push r13
    *(uint8_t*)0x7fff001fefe7 = t665;
    *(uint8_t*)0x7fff001fefe6 = t666;
    *(uint8_t*)0x7fff001fefe5 = t667;
    *(uint8_t*)0x7fff001fefe4 = t668;
    *(uint8_t*)0x7fff001fefe3 = t669;
    *(uint8_t*)0x7fff001fefe2 = t670;
    *(uint8_t*)0x7fff001fefe1 = t671;
    *(uint64_t*)0x7fff001fefe0 = v7868;

    // 0x140092f92: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7844;

    // 0x140092f94: push rsi
    *(uint8_t*)0x7fff001fefd7 = t672;
    *(uint8_t*)0x7fff001fefd6 = t673;
    *(uint8_t*)0x7fff001fefd5 = t674;
    *(uint8_t*)0x7fff001fefd4 = t675;
    *(uint8_t*)0x7fff001fefd3 = t676;
    *(uint8_t*)0x7fff001fefd2 = t677;
    *(uint8_t*)0x7fff001fefd1 = t678;
    *(uint64_t*)0x7fff001fefd0 = v7854;

    // 0x140092f95: push rdi
    *(uint8_t*)0x7fff001fefcf = t679;
    *(uint8_t*)0x7fff001fefce = t680;
    *(uint8_t*)0x7fff001fefcd = t681;
    *(uint8_t*)0x7fff001fefcc = t682;
    *(uint8_t*)0x7fff001fefcb = t683;
    *(uint8_t*)0x7fff001fefca = t684;
    *(uint8_t*)0x7fff001fefc9 = t685;
    *(uint64_t*)0x7fff001fefc8 = v7886;

    // 0x140092f96: push rbp
    *(uint8_t*)0x7fff001fefc7 = t686;
    *(uint8_t*)0x7fff001fefc6 = t687;
    *(uint8_t*)0x7fff001fefc5 = t688;
    *(uint8_t*)0x7fff001fefc4 = t689;
    *(uint8_t*)0x7fff001fefc3 = t690;
    *(uint8_t*)0x7fff001fefc2 = t691;
    *(uint8_t*)0x7fff001fefc1 = t692;
    *(uint64_t*)0x7fff001fefc0 = v7876;

    // 0x140092f97: push rbx
    *(uint8_t*)0x7fff001fefbf = t693;
    *(uint8_t*)0x7fff001fefbe = t694;
    *(uint8_t*)0x7fff001fefbd = t695;
    *(uint8_t*)0x7fff001fefbc = t696;
    *(uint8_t*)0x7fff001fefbb = t697;
    *(uint8_t*)0x7fff001fefba = t698;
    *(uint8_t*)0x7fff001fefb9 = t699;
    *(uint64_t*)0x7fff001fefb8 = v7884;

    // 0x140092fc1: test rsi, rsi
    *(bytes<0>*)<sym> = v8016;

    // 0x140092fcd: cmp rdi, rsi
    *(bytes<0>*)<sym> = t700;

    // 0x140092ffe: mov qword ptr [rsp + 0x50], rdx
    *(uint8_t*)0x7fff001fefb7 = t701;
    *(uint8_t*)0x7fff001fefb6 = t702;
    *(uint8_t*)0x7fff001fefb5 = t703;
    *(uint8_t*)0x7fff001fefb4 = t704;
    *(uint8_t*)0x7fff001fefb3 = t705;
    *(uint8_t*)0x7fff001fefb2 = t706;
    *(uint8_t*)0x7fff001fefb1 = t707;
    *(uint64_t*)0x7fff001fefb0 = v8103;

    // 0x14009301e: mov qword ptr [rsp + 0x48], rdx
    *(uint8_t*)0x7fff001fefaf = t708;
    *(uint8_t*)0x7fff001fefae = t709;
    *(uint8_t*)0x7fff001fefad = t710;
    *(uint8_t*)0x7fff001fefac = t711;
    *(uint8_t*)0x7fff001fefab = t712;
    *(uint8_t*)0x7fff001fefaa = t713;
    *(uint8_t*)0x7fff001fefa9 = t714;
    *(uint64_t*)0x7fff001fefa8 = v8129;

    // 0x14009305c: mov qword ptr [rsp + 0x40], rax
    *(uint8_t*)0x7fff001fefa7 = t715;
    *(uint8_t*)0x7fff001fefa6 = t716;
    *(uint8_t*)0x7fff001fefa5 = t717;
    *(uint8_t*)0x7fff001fefa4 = t718;
    *(uint8_t*)0x7fff001fefa3 = t719;
    *(uint8_t*)0x7fff001fefa2 = t720;
    *(uint8_t*)0x7fff001fefa1 = t721;
    *(uint64_t*)0x7fff001fefa0 = v8177;

    // 0x140093079: mov qword ptr [rsp + 0x38], rcx
    *(uint8_t*)0x7fff001fef9f = t722;
    *(uint8_t*)0x7fff001fef9e = t723;
    *(uint8_t*)0x7fff001fef9d = t724;
    *(uint8_t*)0x7fff001fef9c = t725;
    *(uint8_t*)0x7fff001fef9b = t726;
    *(uint8_t*)0x7fff001fef9a = t727;
    *(uint8_t*)0x7fff001fef99 = t728;
    *(uint64_t*)0x7fff001fef98 = v8203;

    // 0x1400930c2: mov qword ptr [rsp + 0x30], rcx
    *(uint8_t*)0x7fff001fef97 = t729;
    *(uint8_t*)0x7fff001fef96 = t730;
    *(uint8_t*)0x7fff001fef95 = t731;
    *(uint8_t*)0x7fff001fef94 = t732;
    *(uint8_t*)0x7fff001fef93 = t733;
    *(uint8_t*)0x7fff001fef92 = t734;
    *(uint8_t*)0x7fff001fef91 = t735;
    *(uint64_t*)0x7fff001fef90 = v8266;

    // 0x1400930d1: mov qword ptr [rsp + 0x28], r9
    *(uint8_t*)0x7fff001fef8f = t736;
    *(uint8_t*)0x7fff001fef8e = t737;
    *(uint8_t*)0x7fff001fef8d = t738;
    *(uint8_t*)0x7fff001fef8c = t739;
    *(uint8_t*)0x7fff001fef8b = t740;
    *(uint8_t*)0x7fff001fef8a = t741;
    *(uint8_t*)0x7fff001fef89 = t742;
    *(uint64_t*)0x7fff001fef88 = v8081;

    // 0x1400930e4: cmp qword ptr [rdi + 8], rsi
    *(bytes<0>*)<sym> = t700;

    // 0x140093196: imul ecx, dword ptr [rsp + 0x28], 0x29d60145
    *(bytes<0>*)<sym> = t743;

    // 0x14009319e: xor ecx, 0xb5116c32
    *(bytes<0>*)<sym> = t744;
```
