# Devirtualized pseudocode — chain driver_1403bf181

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403bf181` |
| seed | `0x7989a810ed86cc4a` |
| insns_emulated | `4000` |
| expected_insns | `920` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa17d78b4509dd04a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 878 |
| raw mem_writes | 7072 |
| stmts after lifting | 7950 |
| constant-only writes before fold | 7202 |
| constant-only writes after fold  | 7202 |
| byte-stores coalesced | 100 |
| stmts killed by DCE | 6644 |
| CSE duplicate RHS avoided | 17 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.21 |

## Final register state (meta.final_regs)

```
   rax = 0xa17d78b4509db8b6
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xa17d78b4509dd04c
```

## CSE common sub-expressions

```
    t1 = (v2919 - v2941)
    t2 = (v2934 + v2943)
    t3 = (v2972 + v2951)
    t4 = (v3130 + v2959)
    t5 = (v3145 + v3137)
    t6 = (v3762 + v3731)
    t7 = (v3777 + v3769)
    t8 = (v3845 + v3731)
    t9 = (v3860 + v3852)
   t10 = (v3931 + v3731)
   t11 = (v3946 + v3938)
   t12 = (v4157 - v4051)
   t13 = (v4159 + v4150)
   t14 = (v4195 + v4187)
   t15 = (v4034 - v4472)
   t16 = (v4971 ^ v4967)
   t17 = (v4973 * v4967)
   t18 = (v4984 >> 0x3c)
   t19 = (v4993 >> 0x20)
   t20 = (v4995 >> (zext<64>(extract<7:0>(v4986)) & 0x3f))
   t21 = (v5002 ^ v4980)
   t22 = (v5018 ^ v5016)
   t23 = (v5020 * v5016)
   t24 = (v5031 >> 0x3c)
   t25 = (v5040 >> 0x20)
   t26 = (v5042 >> (zext<64>(extract<7:0>(v5033)) & 0x3f))
   t27 = (v5009 * v4967)
   t28 = (v5049 ^ v5027)
   t29 = (v5060 * v5016)
   t30 = (v5067 ^ v5056)
   t31 = (v5080 ^ v5078)
   t32 = (v5082 * v5078)
   t33 = (v5093 >> 0x3c)
   t34 = (v5102 >> 0x20)
   t35 = (v5104 >> (zext<64>(extract<7:0>(v5095)) & 0x3f))
   t36 = (v5118 + v5071)
   t37 = (v5111 ^ v5089)
   t38 = (v5128 * v5078)
   t39 = (v5135 ^ v5056)
   t40 = (v5146 ^ v5139)
   t41 = (v5157 ^ v5155)
   t42 = (v5159 * v5155)
   t43 = (v5170 >> 0x3c)
   t44 = (v5179 >> 0x20)
   t45 = (v5181 >> (zext<64>(extract<7:0>(v5172)) & 0x3f))
   t46 = (v5188 ^ v5166)
   t47 = (v5195 * v5155)
   t48 = (v5202 ^ v5056)
   t49 = (v5213 ^ v5206)
   t50 = (v5215 | v5148)
   t51 = concat(0x0, ((v5234 == 1) ? 0x1 : 0x0))
   t52 = (v5240 ^ v5238)
   t53 = (v5242 * v5238)
   t54 = (v5253 >> 0x3c)
   t55 = (v5262 >> 0x20)
   t56 = (v5264 >> (zext<64>(extract<7:0>(v5255)) & 0x3f))
   t57 = (v5271 ^ v5249)
   t58 = (v5291 * v5238)
   t59 = (v5298 ^ v5056)
   t60 = concat(0x0, ((v5324 == 1) ? 0x1 : 0x0))
   t61 = zext<?>(v5372)
   t62 = (v5120 * v5380)
   t63 = (v5555 - v5538)
   t64 = (v5750 - v5742)
   t65 = (v5760 + v5752)
   t66 = (v5776 ^ v5774)
   t67 = (v5778 * v5774)
   t68 = (v5789 >> 0x3c)
   t69 = (v5798 >> 0x20)
   t70 = (v5800 >> (zext<64>(extract<7:0>(v5791)) & 0x3f))
   t71 = (v5807 ^ v5785)
   t72 = (v5822 * v5774)
   t73 = (v5835 ^ v5833)
   t74 = (v5837 * v5833)
   t75 = (v5848 >> 0x3c)
   t76 = (v5857 >> 0x20)
   t77 = (v5859 >> (zext<64>(extract<7:0>(v5850)) & 0x3f))
   t78 = (v5866 ^ v5844)
   t79 = (v5873 * v5833)
   t80 = (v5829 ^ v5880)
   t81 = (v5891 ^ v5884)
   t82 = (v5902 ^ v5900)
   t83 = (v5904 * v5900)
   t84 = (v5915 >> 0x3c)
   t85 = (v5924 >> 0x20)
   t86 = (v5926 >> (zext<64>(extract<7:0>(v5917)) & 0x3f))
   t87 = (v5933 ^ v5911)
   t88 = (v5940 * v5900)
   t89 = (v5947 ^ v5880)
   t90 = (v5960 ^ v5958)
   t91 = (v5962 * v5958)
   t92 = (v5973 >> 0x3c)
   t93 = (v5982 >> 0x20)
   t94 = (v5984 >> (zext<64>(extract<7:0>(v5975)) & 0x3f))
   t95 = (v5998 ^ v5951)
   t96 = (v6000 | v5893)
   t97 = (v5991 ^ v5969)
   t98 = (v6014 * v5958)
   t99 = (v6021 ^ v5880)
  t100 = (v6032 ^ v6025)
  t101 = (v6052 - v5814)
  t102 = (v6034 | v6007)
  t103 = concat(0x0, ((v6084 == 1) ? 0x1 : 0x0))
  t104 = (v6110 ^ v6108)
  t105 = (v6112 * v6108)
  t106 = (v6123 >> 0x3c)
  t107 = (v6132 >> 0x20)
  t108 = (v6134 >> (zext<64>(extract<7:0>(v6125)) & 0x3f))
  t109 = (v6141 ^ v6119)
  t110 = (v6148 * v6108)
  t111 = (v6155 ^ v5880)
  t112 = (v6159 - v5814)
  t113 = (v6182 + v6174)
  t114 = (v6196 ^ v6192)
  t115 = (v6198 * v6192)
  t116 = (v6209 >> 0x3c)
  t117 = (v6218 >> 0x20)
  t118 = (v6220 >> (zext<64>(extract<7:0>(v6211)) & 0x3f))
  t119 = (v6227 ^ v6205)
  t120 = (v6243 ^ v6241)
  t121 = (v6245 * v6241)
  t122 = (v6256 >> 0x3c)
  t123 = (v6265 >> 0x20)
  t124 = (v6267 >> (zext<64>(extract<7:0>(v6258)) & 0x3f))
  t125 = (v6234 * v6192)
  t126 = (v6274 ^ v6252)
  t127 = (v6285 * v6241)
  t128 = (v6281 ^ v6292)
  t129 = (v6305 ^ v6303)
  t130 = (v6307 * v6303)
  t131 = (v6318 >> 0x3c)
  t132 = (v6327 >> 0x20)
  t133 = (v6329 >> (zext<64>(extract<7:0>(v6320)) & 0x3f))
  t134 = (v6343 ^ v6296)
  t135 = (v6336 ^ v6314)
  t136 = (v6352 * v6303)
  t137 = (v6359 ^ v6292)
  t138 = (v6370 ^ v6363)
  t139 = (v6404 - v6396)
  t140 = (v6372 | v6345)
  t141 = concat(extract<63:8>(v6431), ((v6436 == 1) ? 0x1 : 0x0))
  t142 = concat(extract<63:8>(v6431), 0x0)
  t143 = (v6449 ^ v6447)
  t144 = (v6451 * v6447)
  t145 = (v6462 >> 0x3c)
  t146 = (v6471 >> 0x20)
  t147 = (v6473 >> (zext<64>(extract<7:0>(v6464)) & 0x3f))
  t148 = (v6480 ^ v6458)
  t149 = (v6487 * v6447)
  t150 = (v6494 ^ v6292)
  t151 = concat(0x0, ((v6520 == 1) ? 0x1 : 0x0))
  t152 = (v6194 ^ v6533)
  t153 = (v6535 * v6533)
  t154 = (v6546 >> 0x3c)
  t155 = (v6555 >> 0x20)
  t156 = (v6557 >> (zext<64>(extract<7:0>(v6548)) & 0x3f))
  t157 = (v6564 ^ v6542)
  t158 = (v6571 * v6533)
  t159 = (v6578 ^ v6292)
  t160 = (v6589 - v5814)
  t161 = (v6623 + v6615)
  t162 = (v6396 + v2831)
  t163 = (v6649 + v6641)
  t164 = (v6772 * v5373)
  t165 = (v6778 + v6774)
  t166 = (v6800 + v6792)
  t167 = zext<?>(v6843)
  t168 = (v6846 - v6844)
  t169 = (v6582 - v6870)
  t170 = (v6910 + v6902)
  t171 = (v6933 - v6868)
  t172 = (v6951 - v6868)
  t173 = (v6974 + v6966)
  t174 = (v7138 * v7140)
  t175 = (v7169 - v7140)
  t176 = -(v7239)
  t177 = (v7329 * v5373)
  t178 = (v7343 + v7335)
  t179 = (v7365 + v7357)
  t180 = (v7331 + v2982)
  t181 = (v7419 + v7411)
  t182 = (v7421 + v6663)
  t183 = extract<63:56>(v2048)
  t184 = extract<55:48>(v2048)
  t185 = extract<47:40>(v2048)
  t186 = extract<39:32>(v2048)
  t187 = extract<31:24>(v2048)
  t188 = extract<23:16>(v2048)
  t189 = extract<15:8>(v2048)
  t190 = extract<63:56>(v2050)
  t191 = extract<55:48>(v2050)
  t192 = extract<47:40>(v2050)
  t193 = extract<39:32>(v2050)
  t194 = extract<31:24>(v2050)
  t195 = extract<23:16>(v2050)
  t196 = extract<15:8>(v2050)
  t197 = extract<63:56>(v2054)
  t198 = extract<55:48>(v2054)
  t199 = extract<47:40>(v2054)
  t200 = extract<39:32>(v2054)
  t201 = extract<31:24>(v2054)
  t202 = extract<23:16>(v2054)
  t203 = extract<15:8>(v2054)
  t204 = extract<63:56>(v2058)
  t205 = extract<55:48>(v2058)
  t206 = extract<47:40>(v2058)
  t207 = extract<39:32>(v2058)
  t208 = extract<31:24>(v2058)
  t209 = extract<23:16>(v2058)
  t210 = extract<15:8>(v2058)
  t211 = extract<63:56>(v2056)
  t212 = extract<55:48>(v2056)
  t213 = extract<47:40>(v2056)
  t214 = extract<39:32>(v2056)
  t215 = extract<31:24>(v2056)
  t216 = extract<23:16>(v2056)
  t217 = extract<15:8>(v2056)
  t218 = extract<63:56>(v2051)
  t219 = extract<55:48>(v2051)
  t220 = extract<47:40>(v2051)
  t221 = extract<39:32>(v2051)
  t222 = extract<31:24>(v2051)
  t223 = extract<23:16>(v2051)
  t224 = extract<15:8>(v2051)
  t225 = extract<63:56>(v2053)
  t226 = extract<55:48>(v2053)
  t227 = extract<47:40>(v2053)
  t228 = extract<39:32>(v2053)
  t229 = extract<31:24>(v2053)
  t230 = extract<23:16>(v2053)
  t231 = extract<15:8>(v2053)
  t232 = extract<63:56>(v2055)
  t233 = extract<55:48>(v2055)
  t234 = extract<47:40>(v2055)
  t235 = extract<39:32>(v2055)
  t236 = extract<31:24>(v2055)
  t237 = extract<23:16>(v2055)
  t238 = extract<15:8>(v2055)
  t239 = extract<63:56>(v2057)
  t240 = extract<55:48>(v2057)
  t241 = extract<47:40>(v2057)
  t242 = extract<39:32>(v2057)
  t243 = extract<31:24>(v2057)
  t244 = extract<23:16>(v2057)
  t245 = extract<15:8>(v2057)
  t246 = extract<63:56>(v2403)
  t247 = extract<55:48>(v2403)
  t248 = extract<47:40>(v2403)
  t249 = extract<39:32>(v2403)
  t250 = extract<31:24>(v2403)
  t251 = extract<23:16>(v2403)
  t252 = extract<15:8>(v2403)
  t253 = extract<63:56>(v2059)
  t254 = extract<55:48>(v2059)
  t255 = extract<47:40>(v2059)
  t256 = extract<39:32>(v2059)
  t257 = extract<31:24>(v2059)
  t258 = extract<23:16>(v2059)
  t259 = extract<15:8>(v2059)
  t260 = extract<63:56>(v2049)
  t261 = extract<55:48>(v2049)
  t262 = extract<47:40>(v2049)
  t263 = extract<39:32>(v2049)
  t264 = extract<31:24>(v2049)
  t265 = extract<23:16>(v2049)
  t266 = extract<15:8>(v2049)
  t267 = extract<63:56>(v2844)
  t268 = extract<55:48>(v2844)
  t269 = extract<47:40>(v2844)
  t270 = extract<39:32>(v2844)
  t271 = extract<31:24>(v2844)
  t272 = extract<23:16>(v2844)
  t273 = extract<15:8>(v2844)
  t274 = extract<63:56>(v2870)
  t275 = extract<55:48>(v2870)
  t276 = extract<47:40>(v2870)
  t277 = extract<39:32>(v2870)
  t278 = extract<31:24>(v2870)
  t279 = extract<23:16>(v2870)
  t280 = extract<15:8>(v2870)
  t281 = extract<63:56>(v2919)
  t282 = extract<55:48>(v2919)
  t283 = extract<47:40>(v2919)
  t284 = extract<39:32>(v2919)
  t285 = extract<31:24>(v2919)
  t286 = extract<23:16>(v2919)
  t287 = extract<15:8>(v2919)
  t288 = extract<63:56>(v2943)
  t289 = extract<55:48>(v2943)
  t290 = extract<47:40>(v2943)
  t291 = extract<39:32>(v2943)
  t292 = extract<31:24>(v2943)
  t293 = extract<23:16>(v2943)
  t294 = extract<15:8>(v2943)
  t295 = extract<63:56>(v3014)
  t296 = extract<55:48>(v3014)
  t297 = extract<47:40>(v3014)
  t298 = extract<39:32>(v3014)
  t299 = extract<31:24>(v3014)
  t300 = extract<23:16>(v3014)
  t301 = extract<15:8>(v3014)
  t302 = extract<63:56>(v3027)
  t303 = extract<55:48>(v3027)
  t304 = extract<47:40>(v3027)
  t305 = extract<39:32>(v3027)
  t306 = extract<31:24>(v3027)
  t307 = extract<23:16>(v3027)
  t308 = extract<15:8>(v3027)
  t309 = extract<63:56>(v3040)
  t310 = extract<55:48>(v3040)
  t311 = extract<47:40>(v3040)
  t312 = extract<39:32>(v3040)
  t313 = extract<31:24>(v3040)
  t314 = extract<23:16>(v3040)
  t315 = extract<15:8>(v3040)
  t316 = extract<63:56>(v3793)
  t317 = extract<55:48>(v3793)
  t318 = extract<47:40>(v3793)
  t319 = extract<39:32>(v3793)
  t320 = extract<31:24>(v3793)
  t321 = extract<23:16>(v3793)
  t322 = extract<15:8>(v3793)
  t323 = extract<63:56>(v3874)
  t324 = extract<55:48>(v3874)
  t325 = extract<47:40>(v3874)
  t326 = extract<39:32>(v3874)
  t327 = extract<31:24>(v3874)
  t328 = extract<23:16>(v3874)
  t329 = extract<15:8>(v3874)
  t330 = extract<63:56>(v3960)
  t331 = extract<55:48>(v3960)
  t332 = extract<47:40>(v3960)
  t333 = extract<39:32>(v3960)
  t334 = extract<31:24>(v3960)
  t335 = extract<23:16>(v3960)
  t336 = extract<15:8>(v3960)
  t337 = (v5302 - v5309)
  t338 = (extract<31:0>(v5328) & extract<31:0>(v5236))
  t339 = extract<63:56>(v5373)
  t340 = extract<55:48>(v5373)
  t341 = extract<47:40>(v5373)
  t342 = extract<39:32>(v5373)
  t343 = extract<31:24>(v5372)
  t344 = extract<23:16>(v5372)
  t345 = extract<15:8>(v5372)
  t346 = (v6498 - v6505)
  t347 = extract<63:56>(v6663)
  t348 = extract<55:48>(v6663)
  t349 = extract<47:40>(v6663)
  t350 = extract<39:32>(v6663)
  t351 = extract<31:24>(v6663)
  t352 = extract<23:16>(v6663)
  t353 = extract<15:8>(v6663)
  t354 = extract<31:0>(v2919)
  t355 = extract<63:56>(v7006)
  t356 = extract<55:48>(v7006)
  t357 = extract<47:40>(v7006)
  t358 = extract<39:32>(v7006)
  t359 = extract<31:24>(v7006)
  t360 = extract<23:16>(v7006)
  t361 = extract<15:8>(v7006)
  t362 = extract<63:56>(v6996)
  t363 = extract<55:48>(v6996)
  t364 = extract<47:40>(v6996)
  t365 = extract<39:32>(v6996)
  t366 = extract<63:56>(v7150)
  t367 = extract<55:48>(v7150)
  t368 = extract<47:40>(v7150)
  t369 = extract<39:32>(v7150)
  t370 = extract<31:24>(v7150)
  t371 = extract<23:16>(v7150)
  t372 = extract<15:8>(v7150)
  t373 = extract<63:56>(v7265)
  t374 = extract<55:48>(v7265)
  t375 = extract<47:40>(v7265)
  t376 = extract<39:32>(v7265)
  t377 = extract<31:24>(v7265)
  t378 = extract<23:16>(v7265)
  t379 = extract<15:8>(v7265)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1412b0dc2: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140a1ea01: mov rbp, rsp
    rbp = v2809;

    // 0x140a1ea0b: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140a1ea13: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140a1ea2b: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x140a1ea37: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x140a1ea43: mov r8, qword ptr [r12 + 0x1b0]
    r8 = v2770;

    // 0x140a1ea5d: mov rdx, rcx
    rdx = v2915;

    // 0x140a1ea60: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x140a1ea80: sub rcx, r15
    rcx = t1;

    // 0x140a1ea83: add rax, rcx
    rax = t2;

    // 0x140a1ea86: mov rsi, rcx
    rsi = v2943;

    // 0x140a1ea97: add rcx, rax
    rcx = t3;

    // 0x140a1ea9a: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x140a1eaaa: mov rdi, rdx
    rdi = v2917;

    // 0x140a1eaad: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x140a1eab9: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x140a1eac5: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x140a1ead4: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x140a1eaef: mov rax, qword ptr [r12 + 0x1a8]
    rax = v2755;

    // 0x140a1eb2d: add rax, rsi
    rax = t4;

    // 0x140a1eb3a: add rdx, rax
    rdx = t5;

    // 0x140a1eb3d: mov rbx, rdx
    rbx = v3147;

    // 0x140a1eb40: mov rsi, rdi
    rsi = v2999;

    // 0x140a1eb4b: mov r8, qword ptr [rcx + r15]
    r8 = v3001;

    // 0x140a1eb4f: mov rcx, r8
    rcx = v3174;

    // 0x140a1eb65: mov r14, rdx
    r14 = v3194;

    // 0x140a1eb73: add r14, rdi
    r14 = v3207;

    // 0x140a1eb80: mov r9, r13
    r9 = v3226;

    // 0x140a1eb92: add r9, rcx
    r9 = v3239;

    // 0x140a1eb95: mov r11, r9
    r11 = v3254;

    // 0x140a1eb98: add r9, r14
    r9 = v3211;

    // 0x140a1eba2: mov rcx, r14
    rcx = v3272;

    // 0x140a1eba9: add r9, rcx
    r9 = v3278;

    // 0x140a1ebcc: mov rsi, r10
    rsi = v3324;

    // 0x140a1ebde: add rdx, rcx
    rdx = v3337;

    // 0x140a1ebe1: mov rax, rdx
    rax = v3348;

    // 0x140a1ec03: add r14, rdx
    r14 = v3348;

    // 0x140a1ec11: add rsi, rdi
    rsi = v3365;

    // 0x140a1ec14: mov rcx, rsi
    rcx = v3436;

    // 0x140a1ec1a: add rsi, r9
    rsi = v3285;

    // 0x140a1ec1d: add rsi, r12
    rsi = v3395;

    // 0x140a1ec20: add rsi, rdx
    rsi = v3434;

    // 0x140a1ec26: mov r14, rsi
    r14 = v3477;

    // 0x140a1ec4e: add r9, r12
    r9 = v3395;

    // 0x140a1ec51: add r9, rdx
    r9 = v3434;

    // 0x140a1ec69: add r10, rbx
    r10 = v3511;

    // 0x140a1ec6c: add r10, r13
    r10 = v3504;

    // 0x140a1ec8d: add rcx, rax
    rcx = v3642;

    // 0x140a1eca5: mov rdx, rax
    rdx = v3654;

    // 0x140a1ecbd: mov rax, qword ptr [rbp - 0x38]
    rax = v3293;

    // 0x140a1ecc5: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2999;

    // 0x140a1ecc9: mov rax, rdx
    rax = v3727;

    // 0x140a1eccc: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2943;

    // 0x140a1ecd4: mov r11, qword ptr [rbp - 0x48]
    r11 = v2896;

    // 0x140a1ecf2: add rax, rsi
    rax = t6;

    // 0x140a1ecff: add rcx, rax
    rcx = t7;

    // 0x140a1ed06: mov r12, rdx
    r12 = v3727;

    // 0x140a1ed09: mov rax, qword ptr [rbp - 8]
    rax = v3014;

    // 0x140a1ed1e: mov rax, qword ptr [rbp - 0x58]
    rax = v2982;

    // 0x140a1ed42: add rcx, rsi
    rcx = t8;

    // 0x140a1ed4f: add rdi, rcx
    rdi = t9;

    // 0x140a1ed56: mov rcx, qword ptr [rdx + r15]
    rcx = v3793;

    // 0x140a1ed93: add rcx, rsi
    rcx = t10;

    // 0x140a1eda0: add rdi, rcx
    rdi = t11;

    // 0x140a1eda7: mov rcx, qword ptr [rdx + r15]
    rcx = v3874;

    // 0x140a1edf0: mov r13, qword ptr [rax + r15]
    r13 = v3960;

    // 0x140a1edfc: mov rax, qword ptr [rbp - 0x68]
    rax = v2883;

    // 0x140a1ee2a: mov rdi, rsi
    rdi = v4098;

    // 0x140a1ee3e: add rcx, r14
    rcx = v4010;

    // 0x140a1ee5e: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2919;

    // 0x140a1ee62: sub rsi, rax
    rsi = t12;

    // 0x140a1ee65: add rsi, rdx
    rsi = t13;

    // 0x140a1ee6c: sub rsi, r14
    rsi = v4167;

    // 0x140a1ee6f: sub rsi, rcx
    rsi = v4179;

    // 0x140a1ee7c: add rdx, rsi
    rdx = t14;

    // 0x140a1ee7f: add r14, rax
    r14 = v4051;

    // 0x140a1ee82: add r14, rcx
    r14 = v4205;

    // 0x140a1ee89: mov r15, r12
    r15 = v3791;

    // 0x140a1ee8c: add r14, rdx
    r14 = v4213;

    // 0x140a1ee8f: mov r9, qword ptr [rbp - 0x20]
    r9 = v3001;

    // 0x140a1ee93: mov rcx, r9
    rcx = v4235;

    // 0x140a1eea4: mov rax, rcx
    rax = v4239;

    // 0x140a1eeaa: mov rdi, rax
    rdi = v4250;

    // 0x140a1eead: mov r8, rdx
    r8 = v4251;

    // 0x140a1eed0: add rax, rdi
    rax = v4255;

    // 0x140a1eedf: mov rdi, rax
    rdi = v4287;

    // 0x140a1eee5: add rdi, rdi
    rdi = v4307;

    // 0x140a1eee8: lea r8, [rax + rcx]
    r8 = v4303;

    // 0x140a1eeec: mov rsi, r8
    rsi = v4322;

    // 0x140a1eeef: sub r8, rdi
    r8 = v4322;

    // 0x140a1eef6: mov rdx, rax
    rdx = v4287;

    // 0x140a1ef3c: mov rdi, r9
    rdi = v4235;

    // 0x140a1ef4d: mov rax, rdi
    rax = v4454;

    // 0x140a1ef53: mov rcx, rax
    rcx = v4465;

    // 0x140a1ef6b: mov rdx, r9
    rdx = v4235;

    // 0x140a1ef87: add rax, rcx
    rax = v4470;

    // 0x140a1efba: mov rcx, rax
    rcx = v4534;

    // 0x140a1efc6: mov r11, rax
    r11 = v4534;

    // 0x140a1effc: mov r9, rax
    r9 = v4534;

    // 0x140a1f068: sub r13, r12
    r13 = t15;

    // 0x140a1f06b: sub r13, rax
    r13 = v4931;

    // 0x140a1f06e: add rax, r12
    rax = v4472;

    // 0x140a1f075: add r13, rax
    r13 = v4947;

    // 0x140a1f082: mov r11, qword ptr [rbp - 0x28]
    r11 = v2870;

    // 0x140a1f086: mov rsi, r11
    rsi = v4969;

    // 0x140a1f089: xor rsi, rax
    rsi = t16;

    // 0x140a1f08c: imul rsi, rax
    rsi = t17;

    // 0x140a1f090: mov rcx, rsi
    rcx = v4980;

    // 0x140a1f093: shr rcx, 0x3c
    rcx = t18;

    // 0x140a1f097: mov rdx, rsi
    rdx = v4980;

    // 0x140a1f09a: shr rdx, 0x20
    rdx = t19;

    // 0x140a1f09e: shr rdx, cl
    rdx = t20;

    // 0x140a1f0a1: xor rdx, rsi
    rdx = t21;

    // 0x140a1f0ae: mov r8, r11
    r8 = v4969;

    // 0x140a1f0b1: xor r8, rdi
    r8 = t22;

    // 0x140a1f0b4: imul r8, rdi
    r8 = t23;

    // 0x140a1f0b8: mov rcx, r8
    rcx = v5027;

    // 0x140a1f0bb: shr rcx, 0x3c
    rcx = t24;

    // 0x140a1f0bf: mov rsi, r8
    rsi = v5027;

    // 0x140a1f0c2: shr rsi, 0x20
    rsi = t25;

    // 0x140a1f0c6: shr rsi, cl
    rsi = t26;

    // 0x140a1f0c9: imul rdx, rax
    rdx = t27;

    // 0x140a1f0cd: xor rsi, r8
    rsi = t28;

    // 0x140a1f0d0: imul rsi, rdi
    rsi = t29;

    // 0x140a1f0d4: xor rsi, rdx
    rsi = t30;

    // 0x140a1f0e1: mov r8, r11
    r8 = v4969;

    // 0x140a1f0e4: xor r8, rdi
    r8 = t31;

    // 0x140a1f0e7: imul r8, rdi
    r8 = t32;

    // 0x140a1f0eb: mov rcx, r8
    rcx = v5089;

    // 0x140a1f0ee: shr rcx, 0x3c
    rcx = t33;

    // 0x140a1f0f2: mov r9, r8
    r9 = v5089;

    // 0x140a1f0f5: shr r9, 0x20
    r9 = t34;

    // 0x140a1f0f9: shr r9, cl
    r9 = t35;

    // 0x140a1f106: add rax, rsi
    rax = t36;

    // 0x140a1f109: xor r9, r8
    r9 = t37;

    // 0x140a1f10c: imul r9, rdi
    r9 = t38;

    // 0x140a1f110: xor r9, rdx
    r9 = t39;

    // 0x140a1f11d: xor rsi, r9
    rsi = t40;

    // 0x140a1f12a: mov r8, r11
    r8 = v4969;

    // 0x140a1f12d: xor r8, rdi
    r8 = t41;

    // 0x140a1f130: imul r8, rdi
    r8 = t42;

    // 0x140a1f134: mov rcx, r8
    rcx = v5166;

    // 0x140a1f137: shr rcx, 0x3c
    rcx = t43;

    // 0x140a1f13b: mov r9, r8
    r9 = v5166;

    // 0x140a1f13e: shr r9, 0x20
    r9 = t44;

    // 0x140a1f142: shr r9, cl
    r9 = t45;

    // 0x140a1f145: xor r9, r8
    r9 = t46;

    // 0x140a1f148: imul r9, rdi
    r9 = t47;

    // 0x140a1f14c: xor r9, rdx
    r9 = t48;

    // 0x140a1f159: xor rcx, r9
    rcx = t49;

    // 0x140a1f15e: or rcx, rsi
    rcx = t50;

    // 0x140a1f161: sete dil
    rdi = t51;

    // 0x140a1f16f: mov r8, r11
    r8 = v4969;

    // 0x140a1f172: xor r8, rsi
    r8 = t52;

    // 0x140a1f175: imul r8, rsi
    r8 = t53;

    // 0x140a1f179: mov rcx, r8
    rcx = v5249;

    // 0x140a1f17c: shr rcx, 0x3c
    rcx = t54;

    // 0x140a1f180: mov r9, r8
    r9 = v5249;

    // 0x140a1f183: shr r9, 0x20
    r9 = t55;

    // 0x140a1f187: shr r9, cl
    r9 = t56;

    // 0x140a1f198: xor r9, r8
    r9 = t57;

    // 0x140a1f19b: imul r9, rsi
    r9 = t58;

    // 0x140a1f19f: xor r9, rdx
    r9 = t59;

    // 0x140a1f1b1: sete dl
    rdx = t60;

    // 0x140a1f1b4: mov r9, rdx
    r9 = v5326;

    // 0x140a1f1c1: mov r15, qword ptr [rbp - 0x30]
    r15 = v3066;

    // 0x140a1f1c5: mov r8, r15
    r8 = v5332;

    // 0x140a1f1cf: mov rcx, r8
    rcx = v5343;

    // 0x140a1f1d6: mov rdx, r8
    rdx = v5343;

    // 0x140a1f1e0: and r9d, edi
    r9 = t61;

    // 0x140a1f1e3: mov r10, r9
    r10 = v5373;

    // 0x140a1f1fb: mov rdi, r15
    rdi = v5332;

    // 0x140a1f205: mov rcx, rdi
    rcx = v5415;

    // 0x140a1f20c: mov r8, rdi
    r8 = v5415;

    // 0x140a1f237: mov r8, r15
    r8 = v5332;

    // 0x140a1f241: mov rcx, r8
    rcx = v5482;

    // 0x140a1f248: mov r9, r8
    r9 = v5482;

    // 0x140a1f269: imul rax, r10
    rax = t62;

    // 0x140a1f26d: mov r9, qword ptr [rbp - 0x80]
    r9 = v4036;

    // 0x140a1f274: mov r12, qword ptr [rbp - 0x48]
    r12 = v2896;

    // 0x140a1f285: sub rsi, rax
    rsi = t63;

    // 0x140a1f2a8: mov r9, r15
    r9 = v5332;

    // 0x140a1f2b2: mov rcx, r9
    rcx = v5609;

    // 0x140a1f2b9: mov r10, r9
    r10 = v5609;

    // 0x140a1f2f2: mov r8, r15
    r8 = v5332;

    // 0x140a1f2fc: mov rcx, r8
    rcx = v5695;

    // 0x140a1f303: mov r15, r8
    r15 = v5695;

    // 0x140a1f30a: shr r15, cl
    r15 = v5710;

    // 0x140a1f317: add rsi, rax
    rsi = v5538;

    // 0x140a1f31a: mov rax, r15
    rax = v5735;

    // 0x140a1f31d: sub rax, rsi
    rax = t64;

    // 0x140a1f32a: add rbx, rax
    rbx = t65;

    // 0x140a1f33b: mov rdx, r11
    rdx = v4969;

    // 0x140a1f33e: xor rdx, rax
    rdx = t66;

    // 0x140a1f341: imul rdx, rax
    rdx = t67;

    // 0x140a1f345: mov rcx, rdx
    rcx = v5785;

    // 0x140a1f348: shr rcx, 0x3c
    rcx = t68;

    // 0x140a1f34c: mov rdi, rdx
    rdi = v5785;

    // 0x140a1f34f: shr rdi, 0x20
    rdi = t69;

    // 0x140a1f353: shr rdi, cl
    rdi = t70;

    // 0x140a1f356: add rbx, rsi
    rbx = v5742;

    // 0x140a1f359: xor rdi, rdx
    rdi = t71;

    // 0x140a1f35c: imul rdi, rax
    rdi = t72;

    // 0x140a1f36a: mov rsi, r11
    rsi = v4969;

    // 0x140a1f36d: xor rsi, rdx
    rsi = t73;

    // 0x140a1f370: imul rsi, rdx
    rsi = t74;

    // 0x140a1f374: mov rcx, rsi
    rcx = v5844;

    // 0x140a1f377: shr rcx, 0x3c
    rcx = t75;

    // 0x140a1f37b: mov rax, rsi
    rax = v5844;

    // 0x140a1f37e: shr rax, 0x20
    rax = t76;

    // 0x140a1f382: shr rax, cl
    rax = t77;

    // 0x140a1f385: xor rax, rsi
    rax = t78;

    // 0x140a1f388: imul rax, rdx
    rax = t79;

    // 0x140a1f38c: xor rdi, rax
    rdi = t80;

    // 0x140a1f399: xor rdx, rdi
    rdx = t81;

    // 0x140a1f3a6: mov r9, r11
    r9 = v4969;

    // 0x140a1f3a9: xor r9, rdi
    r9 = t82;

    // 0x140a1f3ac: imul r9, rdi
    r9 = t83;

    // 0x140a1f3b0: mov rcx, r9
    rcx = v5911;

    // 0x140a1f3b3: shr rcx, 0x3c
    rcx = t84;

    // 0x140a1f3b7: mov rsi, r9
    rsi = v5911;

    // 0x140a1f3ba: shr rsi, 0x20
    rsi = t85;

    // 0x140a1f3be: shr rsi, cl
    rsi = t86;

    // 0x140a1f3c1: xor rsi, r9
    rsi = t87;

    // 0x140a1f3c4: imul rsi, rdi
    rsi = t88;

    // 0x140a1f3c8: xor rsi, rax
    rsi = t89;

    // 0x140a1f3d5: mov r9, r11
    r9 = v4969;

    // 0x140a1f3d8: xor r9, rdi
    r9 = t90;

    // 0x140a1f3db: imul r9, rdi
    r9 = t91;

    // 0x140a1f3df: mov rcx, r9
    rcx = v5969;

    // 0x140a1f3e2: shr rcx, 0x3c
    rcx = t92;

    // 0x140a1f3e6: mov r10, r9
    r10 = v5969;

    // 0x140a1f3e9: shr r10, 0x20
    r10 = t93;

    // 0x140a1f3ed: shr r10, cl
    r10 = t94;

    // 0x140a1f3fa: xor rcx, rsi
    rcx = t95;

    // 0x140a1f3fd: or rcx, rdx
    rcx = t96;

    // 0x140a1f400: xor r10, r9
    r10 = t97;

    // 0x140a1f403: imul r10, rdi
    r10 = t98;

    // 0x140a1f407: xor r10, rax
    r10 = t99;

    // 0x140a1f414: xor rdx, r10
    rdx = t100;

    // 0x140a1f417: mov r8, qword ptr [rbp - 8]
    r8 = v4098;

    // 0x140a1f42b: sub rdi, rbx
    rdi = t101;

    // 0x140a1f43a: or rdx, rcx
    rdx = t102;

    // 0x140a1f443: sete r14b
    r14 = t103;

    // 0x140a1f458: mov r9, r11
    r9 = v4969;

    // 0x140a1f45b: xor r9, rdx
    r9 = t104;

    // 0x140a1f45e: imul r9, rdx
    r9 = t105;

    // 0x140a1f462: mov rcx, r9
    rcx = v6119;

    // 0x140a1f465: shr rcx, 0x3c
    rcx = t106;

    // 0x140a1f469: mov rsi, r9
    rsi = v6119;

    // 0x140a1f46c: shr rsi, 0x20
    rsi = t107;

    // 0x140a1f470: shr rsi, cl
    rsi = t108;

    // 0x140a1f473: xor rsi, r9
    rsi = t109;

    // 0x140a1f476: imul rsi, rdx
    rsi = t110;

    // 0x140a1f47a: xor rsi, rax
    rsi = t111;

    // 0x140a1f47d: sub rsi, rbx
    rsi = t112;

    // 0x140a1f480: sub rsi, rdi
    rsi = v6166;

    // 0x140a1f48d: add r9, rsi
    r9 = t113;

    // 0x140a1f49a: mov r8, qword ptr [rbp - 0x90]
    r8 = v3874;

    // 0x140a1f4a1: mov rsi, r8
    rsi = v6194;

    // 0x140a1f4a4: xor rsi, rdx
    rsi = t114;

    // 0x140a1f4a7: imul rsi, rdx
    rsi = t115;

    // 0x140a1f4ab: mov rcx, rsi
    rcx = v6205;

    // 0x140a1f4ae: shr rcx, 0x3c
    rcx = t116;

    // 0x140a1f4b2: mov rax, rsi
    rax = v6205;

    // 0x140a1f4b5: shr rax, 0x20
    rax = t117;

    // 0x140a1f4b9: shr rax, cl
    rax = t118;

    // 0x140a1f4bc: xor rax, rsi
    rax = t119;

    // 0x140a1f4c9: mov r10, r8
    r10 = v6194;

    // 0x140a1f4cc: xor r10, rsi
    r10 = t120;

    // 0x140a1f4cf: imul r10, rsi
    r10 = t121;

    // 0x140a1f4d3: mov rcx, r10
    rcx = v6252;

    // 0x140a1f4d6: shr rcx, 0x3c
    rcx = t122;

    // 0x140a1f4da: mov r11, r10
    r11 = v6252;

    // 0x140a1f4dd: shr r11, 0x20
    r11 = t123;

    // 0x140a1f4e1: shr r11, cl
    r11 = t124;

    // 0x140a1f4e4: imul rax, rdx
    rax = t125;

    // 0x140a1f4e8: xor r11, r10
    r11 = t126;

    // 0x140a1f4eb: imul r11, rsi
    r11 = t127;

    // 0x140a1f4ef: xor rax, r11
    rax = t128;

    // 0x140a1f4fc: mov rsi, r8
    rsi = v6194;

    // 0x140a1f4ff: xor rsi, rdx
    rsi = t129;

    // 0x140a1f502: imul rsi, rdx
    rsi = t130;

    // 0x140a1f506: mov rcx, rsi
    rcx = v6314;

    // 0x140a1f509: shr rcx, 0x3c
    rcx = t131;

    // 0x140a1f50d: mov r10, rsi
    r10 = v6314;

    // 0x140a1f510: shr r10, 0x20
    r10 = t132;

    // 0x140a1f514: shr r10, cl
    r10 = t133;

    // 0x140a1f521: xor rcx, rax
    rcx = t134;

    // 0x140a1f524: xor r10, rsi
    r10 = t135;

    // 0x140a1f527: imul r10, rdx
    r10 = t136;

    // 0x140a1f52b: xor r10, r11
    r10 = t137;

    // 0x140a1f538: xor rdx, r10
    rdx = t138;

    // 0x140a1f542: mov r14, qword ptr [rbp - 0x10]
    r14 = v2999;

    // 0x140a1f54d: add rax, rbx
    rax = v5814;

    // 0x140a1f55a: sub rsi, rax
    rsi = t139;

    // 0x140a1f569: or rdx, rcx
    rdx = t140;

    // 0x140a1f56c: sete dl
    rdx = t141;

    // 0x140a1f56f: and dl, r14b
    rdx = t142;

    // 0x140a1f57c: mov r12, r8
    r12 = v6194;

    // 0x140a1f57f: xor r12, r10
    r12 = t143;

    // 0x140a1f582: imul r12, r10
    r12 = t144;

    // 0x140a1f586: mov rcx, r12
    rcx = v6458;

    // 0x140a1f589: shr rcx, 0x3c
    rcx = t145;

    // 0x140a1f58d: mov r14, r12
    r14 = v6458;

    // 0x140a1f590: shr r14, 0x20
    r14 = t146;

    // 0x140a1f594: shr r14, cl
    r14 = t147;

    // 0x140a1f597: xor r14, r12
    r14 = t148;

    // 0x140a1f59a: imul r14, r10
    r14 = t149;

    // 0x140a1f59e: xor r14, r11
    r14 = t150;

    // 0x140a1f5b1: sete r12b
    r12 = t151;

    // 0x140a1f5c5: xor r8, r10
    r8 = t152;

    // 0x140a1f5c8: imul r8, r10
    r8 = t153;

    // 0x140a1f5cc: mov rcx, r8
    rcx = v6542;

    // 0x140a1f5cf: shr rcx, 0x3c
    rcx = t154;

    // 0x140a1f5d3: mov rdx, r8
    rdx = v6542;

    // 0x140a1f5d6: shr rdx, 0x20
    rdx = t155;

    // 0x140a1f5da: shr rdx, cl
    rdx = t156;

    // 0x140a1f5dd: xor rdx, r8
    rdx = t157;

    // 0x140a1f5e0: imul rdx, r10
    rdx = t158;

    // 0x140a1f5e4: xor rdx, r11
    rdx = t159;

    // 0x140a1f5e7: mov rcx, rdx
    rcx = v6582;

    // 0x140a1f5ea: sub rcx, rbx
    rcx = t160;

    // 0x140a1f5ed: sub rcx, rdi
    rcx = v6591;

    // 0x140a1f5f0: sub rcx, r9
    rcx = v6599;

    // 0x140a1f5f3: sub rcx, rsi
    rcx = v6607;

    // 0x140a1f600: add rdi, rcx
    rdi = t161;

    // 0x140a1f603: add rax, qword ptr [rbp - 0x70]
    rax = t162;

    // 0x140a1f607: add rax, rsi
    rax = v6633;

    // 0x140a1f614: add rcx, rax
    rcx = t163;

    // 0x140a1f61b: add rcx, rdi
    rcx = v6651;

    // 0x140a1f622: mov rax, qword ptr [rbp - 0x50]
    rax = v3053;

    // 0x140a1f626: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4472;

    // 0x140a1f630: mov rdi, qword ptr [rbp - 0x78]
    rdi = v5565;

    // 0x140a1f638: add rax, rcx
    rax = v6684;

    // 0x140a1f63b: mov rcx, rax
    rcx = v6700;

    // 0x140a1f642: mov r10, qword ptr [rbp - 0x58]
    r10 = v2982;

    // 0x140a1f656: mov rax, qword ptr [rbp - 0x20]
    rax = v3001;

    // 0x140a1f661: mov rcx, rax
    rcx = v6743;

    // 0x140a1f676: imul r8, qword ptr [rbp - 0x18]
    r8 = t164;

    // 0x140a1f685: add r9, r8
    r9 = t165;

    // 0x140a1f68c: sub r8, r9
    r8 = v6774;

    // 0x140a1f699: add r11, r8
    r11 = t166;

    // 0x140a1f6a0: mov rbx, r13
    rbx = v5677;

    // 0x140a1f6a3: or rbx, rdi
    rbx = v6694;

    // 0x140a1f6a6: mov r15, qword ptr [rbp - 8]
    r15 = v6090;

    // 0x140a1f6aa: or r15, qword ptr [rbp - 0x30]
    r15 = v6062;

    // 0x140a1f6b2: mov eax, dword ptr [rbp - 0x60]
    rax = t167;

    // 0x140a1f6b5: mov r14, qword ptr [rbp - 0xa8]
    r14 = v2844;

    // 0x140a1f6bc: sub r14, rax
    r14 = t168;

    // 0x140a1f6c3: add r14, rax
    r14 = v6844;

    // 0x140a1f6c6: mov rax, r14
    rax = v6860;

    // 0x140a1f6c9: add rsi, r10
    rsi = v6721;

    // 0x140a1f6d9: mov r13, qword ptr [rbp - 0x28]
    r13 = v6414;

    // 0x140a1f6e1: sub rdx, rsi
    rdx = t169;

    // 0x140a1f6e4: sub rdx, rdi
    rdx = v6894;

    // 0x140a1f6f1: add r10, rdx
    r10 = t170;

    // 0x140a1f6f8: mov r14, r12
    r14 = v6526;

    // 0x140a1f6fb: or r14, r13
    r14 = v6888;

    // 0x140a1f6fe: mov r12, qword ptr [rbp - 0xc0]
    r12 = v2857;

    // 0x140a1f705: sub r12, rax
    r12 = t171;

    // 0x140a1f716: mov r13, qword ptr [rbp - 0x48]
    r13 = v2896;

    // 0x140a1f71d: sub rdx, rax
    rdx = t172;

    // 0x140a1f720: sub rdx, r12
    rdx = v6958;

    // 0x140a1f72d: add r15, rdx
    r15 = t173;

    // 0x140a1f730: add r12, rax
    r12 = v6868;

    // 0x140a1f737: add r12, r15
    r12 = v6984;

    // 0x140a1f73a: mov rax, qword ptr [rbp - 0xa0]
    rax = v2673;

    // 0x140a1f741: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6663;

    // 0x140a1f756: mov r15, qword ptr [rbp - 0x68]
    r15 = v2883;

    // 0x140a1f762: add rdx, r15
    rdx = v7032;

    // 0x140a1f76c: mov r12, rax
    r12 = v7004;

    // 0x140a1f76f: mov rdx, qword ptr [rbp - 0x50]
    rdx = v6700;

    // 0x140a1f773: add rdx, rcx
    rdx = v7063;

    // 0x140a1f776: mov rax, qword ptr [rbp - 0x20]
    rax = v6743;

    // 0x140a1f77a: sub rax, rcx
    rax = v7073;

    // 0x140a1f77d: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4890;

    // 0x140a1f784: mov r15, qword ptr [rbp - 8]
    r15 = v6825;

    // 0x140a1f78c: add rdx, rcx
    rdx = v7065;

    // 0x140a1f78f: sub rax, rcx
    rax = v7075;

    // 0x140a1f796: add rax, rdx
    rax = v7099;

    // 0x140a1f7ab: mov rax, qword ptr [rbp - 0xb0]
    rax = v3027;

    // 0x140a1f7b2: imul rcx, rax
    rcx = t174;

    // 0x140a1f7ba: add rcx, rax
    rcx = v7140;

    // 0x140a1f7c5: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3040;

    // 0x140a1f7cc: sub rcx, rax
    rcx = t175;

    // 0x140a1f7cf: or rbx, r15
    rbx = v7093;

    // 0x140a1f7d6: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3477;

    // 0x140a1f7e1: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3621;

    // 0x140a1f7e9: or rdx, rcx
    rdx = v7192;

    // 0x140a1f7fa: add rbx, rax
    rbx = v7140;

    // 0x140a1f80b: sub rcx, rbx
    rcx = t176;

    // 0x140a1f812: add rcx, rbx
    rcx = v7239;

    // 0x140a1f821: add rsi, rdi
    rsi = v7284;

    // 0x140a1f831: add rax, r10
    rax = v7302;

    // 0x140a1f846: imul rax, qword ptr [rbp - 0x18]
    rax = t177;

    // 0x140a1f84b: sub r8, r11
    r8 = v6792;

    // 0x140a1f858: add rcx, r8
    rcx = t178;

    // 0x140a1f85f: sub r8, rcx
    r8 = v7335;

    // 0x140a1f86c: add rdx, r8
    rdx = t179;

    // 0x140a1f873: add rax, qword ptr [rbp - 0x58]
    rax = t180;

    // 0x140a1f877: add rax, r9
    rax = v7379;

    // 0x140a1f87a: add rax, r11
    rax = v7387;

    // 0x140a1f87d: add rax, rcx
    rax = v7395;

    // 0x140a1f880: add rax, rdx
    rax = v7403;

    // 0x140a1f88d: add rcx, rax
    rcx = t181;

    // 0x140a1f890: add rcx, qword ptr [rbp - 0x10]
    rcx = t182;

    // 0x140a1f89b: pop rbp
    rbp = v2057;

    // 0x14041a71e: mov rsp, r12
    rsp = v7061;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6996;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7119;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7150;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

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
    rdx = v7265;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14041a72e: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t183;
    *(uint8_t*)0x7fff001fee4e = t184;
    *(uint8_t*)0x7fff001fee4d = t185;
    *(uint8_t*)0x7fff001fee4c = t186;
    *(uint8_t*)0x7fff001fee4b = t187;
    *(uint8_t*)0x7fff001fee4a = t188;
    *(uint8_t*)0x7fff001fee49 = t189;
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
    *(uint8_t*)0x7fff001fee77 = t190;
    *(uint8_t*)0x7fff001fee76 = t191;
    *(uint8_t*)0x7fff001fee75 = t192;
    *(uint8_t*)0x7fff001fee74 = t193;
    *(uint8_t*)0x7fff001fee73 = t194;
    *(uint8_t*)0x7fff001fee72 = t195;
    *(uint8_t*)0x7fff001fee71 = t196;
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
    *(uint8_t*)0x7fff001fee97 = t197;
    *(uint8_t*)0x7fff001fee96 = t198;
    *(uint8_t*)0x7fff001fee95 = t199;
    *(uint8_t*)0x7fff001fee94 = t200;
    *(uint8_t*)0x7fff001fee93 = t201;
    *(uint8_t*)0x7fff001fee92 = t202;
    *(uint8_t*)0x7fff001fee91 = t203;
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
    *(uint8_t*)0x7fff001feecf = t204;
    *(uint8_t*)0x7fff001feece = t205;
    *(uint8_t*)0x7fff001feecd = t206;
    *(uint8_t*)0x7fff001feecc = t207;
    *(uint8_t*)0x7fff001feecb = t208;
    *(uint8_t*)0x7fff001feeca = t209;
    *(uint8_t*)0x7fff001feec9 = t210;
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
    *(uint8_t*)0x7fff001fee27 = t211;
    *(uint8_t*)0x7fff001fee26 = t212;
    *(uint8_t*)0x7fff001fee25 = t213;
    *(uint8_t*)0x7fff001fee24 = t214;
    *(uint8_t*)0x7fff001fee23 = t215;
    *(uint8_t*)0x7fff001fee22 = t216;
    *(uint8_t*)0x7fff001fee21 = t217;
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
    *(uint8_t*)0x7fff001fef2f = t218;
    *(uint8_t*)0x7fff001fef2e = t219;
    *(uint8_t*)0x7fff001fef2d = t220;
    *(uint8_t*)0x7fff001fef2c = t221;
    *(uint8_t*)0x7fff001fef2b = t222;
    *(uint8_t*)0x7fff001fef2a = t223;
    *(uint8_t*)0x7fff001fef29 = t224;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t225;
    *(uint8_t*)0x7fff001fef3e = t226;
    *(uint8_t*)0x7fff001fef3d = t227;
    *(uint8_t*)0x7fff001fef3c = t228;
    *(uint8_t*)0x7fff001fef3b = t229;
    *(uint8_t*)0x7fff001fef3a = t230;
    *(uint8_t*)0x7fff001fef39 = t231;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t232;
    *(uint8_t*)0x7fff001fef46 = t233;
    *(uint8_t*)0x7fff001fef45 = t234;
    *(uint8_t*)0x7fff001fef44 = t235;
    *(uint8_t*)0x7fff001fef43 = t236;
    *(uint8_t*)0x7fff001fef42 = t237;
    *(uint8_t*)0x7fff001fef41 = t238;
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
    *(uint8_t*)0x7fff001fef67 = t239;
    *(uint8_t*)0x7fff001fef66 = t240;
    *(uint8_t*)0x7fff001fef65 = t241;
    *(uint8_t*)0x7fff001fef64 = t242;
    *(uint8_t*)0x7fff001fef63 = t243;
    *(uint8_t*)0x7fff001fef62 = t244;
    *(uint8_t*)0x7fff001fef61 = t245;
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
    *(uint8_t*)0x7fff001fef97 = t246;
    *(uint8_t*)0x7fff001fef96 = t247;
    *(uint8_t*)0x7fff001fef95 = t248;
    *(uint8_t*)0x7fff001fef94 = t249;
    *(uint8_t*)0x7fff001fef93 = t250;
    *(uint8_t*)0x7fff001fef92 = t251;
    *(uint8_t*)0x7fff001fef91 = t252;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t253;
    *(uint8_t*)0x7fff001fef9e = t254;
    *(uint8_t*)0x7fff001fef9d = t255;
    *(uint8_t*)0x7fff001fef9c = t256;
    *(uint8_t*)0x7fff001fef9b = t257;
    *(uint8_t*)0x7fff001fef9a = t258;
    *(uint8_t*)0x7fff001fef99 = t259;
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
    *(uint8_t*)0x7fff001fefb7 = t260;
    *(uint8_t*)0x7fff001fefb6 = t261;
    *(uint8_t*)0x7fff001fefb5 = t262;
    *(uint8_t*)0x7fff001fefb4 = t263;
    *(uint8_t*)0x7fff001fefb3 = t264;
    *(uint8_t*)0x7fff001fefb2 = t265;
    *(uint8_t*)0x7fff001fefb1 = t266;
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

    // 0x1403bf198: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1412b0dd3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1412b0de1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1412b0df3: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0xfe;
    *(uint8_t*)0x7fff001fefe6 = 0xee;
    *(uint8_t*)0x7fff001fefe5 = 0xf5;
    *(uint8_t*)0x7fff001fefe4 = 0x35;
    *(uint8_t*)0x7fff001fefe3 = 0x35;
    *(uint8_t*)0x7fff001fefe2 = 0xdf;
    *(uint8_t*)0x7fff001fefe1 = 0xca;
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x1412b0e05: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = 0x22;
    *(uint8_t*)0x7fff001fefee = 0x3f;
    *(uint8_t*)0x7fff001fefed = 0xce;
    *(uint8_t*)0x7fff001fefec = 0xc8;
    *(uint8_t*)0x7fff001fefeb = 0x15;
    *(uint8_t*)0x7fff001fefea = 0x5e;
    *(uint8_t*)0x7fff001fefe9 = 0x27;
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x1412b0e1a: mov qword ptr [r12 + 0x1b0], rdx
    *(uint8_t*)0x7fff001feff7 = 0x54;
    *(uint8_t*)0x7fff001feff6 = 0xe9;
    *(uint8_t*)0x7fff001feff5 = 0x43;
    *(uint8_t*)0x7fff001feff4 = 0xf1;
    *(uint8_t*)0x7fff001feff3 = 0x22;
    *(uint8_t*)0x7fff001feff2 = 0x16;
    *(uint8_t*)0x7fff001feff1 = 0x17;
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x140a1ea00: push rbp
    *(uint8_t*)0x7fff001fee37 = t239;
    *(uint8_t*)0x7fff001fee36 = t240;
    *(uint8_t*)0x7fff001fee35 = t241;
    *(uint8_t*)0x7fff001fee34 = t242;
    *(uint8_t*)0x7fff001fee33 = t243;
    *(uint8_t*)0x7fff001fee32 = t244;
    *(uint8_t*)0x7fff001fee31 = t245;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140a1ea0f: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x80;
    *(uint8_t*)0x7fff001fedc6 = 0xc2;
    *(uint8_t*)0x7fff001fedc5 = 0x9;
    *(uint8_t*)0x7fff001fedc4 = 0x9a;
    *(uint8_t*)0x7fff001fedc3 = 0xd;
    *(uint8_t*)0x7fff001fedc2 = 0xc4;
    *(uint8_t*)0x7fff001fedc1 = 0xdc;
    *(uint64_t*)0x7fff001fedc0 = v2831;

    // 0x140a1ea18: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t267;
    *(uint8_t*)0x7fff001fed8e = t268;
    *(uint8_t*)0x7fff001fed8d = t269;
    *(uint8_t*)0x7fff001fed8c = t270;
    *(uint8_t*)0x7fff001fed8b = t271;
    *(uint8_t*)0x7fff001fed8a = t272;
    *(uint8_t*)0x7fff001fed89 = t273;
    *(uint64_t*)0x7fff001fed88 = v2844;

    // 0x140a1ea24: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x60;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x4;
    *(uint64_t*)0x7fff001fed70 = v2857;

    // 0x140a1ea33: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t274;
    *(uint8_t*)0x7fff001fee0e = t275;
    *(uint8_t*)0x7fff001fee0d = t276;
    *(uint8_t*)0x7fff001fee0c = t277;
    *(uint8_t*)0x7fff001fee0b = t278;
    *(uint8_t*)0x7fff001fee0a = t279;
    *(uint8_t*)0x7fff001fee09 = t280;
    *(uint64_t*)0x7fff001fee08 = v2870;

    // 0x140a1ea3f: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xf0;
    *(uint64_t*)0x7fff001fedc8 = v2883;

    // 0x140a1ea57: cmp r8, rax
    *(bytes<0>*)<sym> = 0x855738b6b818bf94;

    // 0x140a1ea68: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t281;
    *(uint8_t*)0x7fff001fedd6 = t282;
    *(uint8_t*)0x7fff001fedd5 = t283;
    *(uint8_t*)0x7fff001fedd4 = t284;
    *(uint8_t*)0x7fff001fedd3 = t285;
    *(uint8_t*)0x7fff001fedd2 = t286;
    *(uint8_t*)0x7fff001fedd1 = t287;
    *(uint64_t*)0x7fff001fedd0 = v2919;

    // 0x140a1ea89: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t288;
    *(uint8_t*)0x7fff001fee1e = t289;
    *(uint8_t*)0x7fff001fee1d = t290;
    *(uint8_t*)0x7fff001fee1c = t291;
    *(uint8_t*)0x7fff001fee1b = t292;
    *(uint8_t*)0x7fff001fee1a = t293;
    *(uint8_t*)0x7fff001fee19 = t294;
    *(uint64_t*)0x7fff001fee18 = v2943;

    // 0x140a1eaa2: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x1;
    *(uint8_t*)0x7fff001feddb = 0x40;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x3d;
    *(uint64_t*)0x7fff001fedd8 = v2982;

    // 0x140a1eab5: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3001;

    // 0x140a1eac1: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t295;
    *(uint8_t*)0x7fff001fee2e = t296;
    *(uint8_t*)0x7fff001fee2d = t297;
    *(uint8_t*)0x7fff001fee2c = t298;
    *(uint8_t*)0x7fff001fee2b = t299;
    *(uint8_t*)0x7fff001fee2a = t300;
    *(uint8_t*)0x7fff001fee29 = t301;
    *(uint64_t*)0x7fff001fee28 = v3014;

    // 0x140a1eacd: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t302;
    *(uint8_t*)0x7fff001fed86 = t303;
    *(uint8_t*)0x7fff001fed85 = t304;
    *(uint8_t*)0x7fff001fed84 = t305;
    *(uint8_t*)0x7fff001fed83 = t306;
    *(uint8_t*)0x7fff001fed82 = t307;
    *(uint8_t*)0x7fff001fed81 = t308;
    *(uint64_t*)0x7fff001fed80 = v3027;

    // 0x140a1eadc: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t309;
    *(uint8_t*)0x7fff001fed7e = t310;
    *(uint8_t*)0x7fff001fed7d = t311;
    *(uint8_t*)0x7fff001fed7c = t312;
    *(uint8_t*)0x7fff001fed7b = t313;
    *(uint8_t*)0x7fff001fed7a = t314;
    *(uint8_t*)0x7fff001fed79 = t315;
    *(uint64_t*)0x7fff001fed78 = v3040;

    // 0x140a1eaeb: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3053;

    // 0x140a1eaf7: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3066;

    // 0x140a1eafb: mov qword ptr [rcx + r15], rdx
    *(uint64_t*)0x7fff001fed68 = v3001;

    // 0x140a1eb09: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x54;
    *(uint8_t*)0x7fff001fedee = 0xe9;
    *(uint8_t*)0x7fff001feded = 0x43;
    *(uint8_t*)0x7fff001fedec = 0xf1;
    *(uint8_t*)0x7fff001fedeb = 0x22;
    *(uint8_t*)0x7fff001fedea = 0x16;
    *(uint8_t*)0x7fff001fede9 = 0x17;
    *(uint64_t*)0x7fff001fede8 = v2896;

    // 0x140a1eb43: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2999;

    // 0x140a1eb8e: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3239;

    // 0x140a1ebb0: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v3293;

    // 0x140a1ebee: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v2673;

    // 0x140a1ebf8: cmp rcx, rax
    *(bytes<0>*)<sym> = v3337;

    // 0x140a1ec0b: cmp rax, r14
    *(bytes<0>*)<sym> = v3358;

    // 0x140a1ec29: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3477;

    // 0x140a1ec46: cmp qword ptr [rbp - 0x40], r11
    *(bytes<0>*)<sym> = v3239;

    // 0x140a1ec63: cmp r11, r9
    *(bytes<0>*)<sym> = v3310;

    // 0x140a1ec6f: cmp rcx, rdi
    *(bytes<0>*)<sym> = v3446;

    // 0x140a1ec75: cmp rsi, rcx
    *(bytes<0>*)<sym> = v3477;

    // 0x140a1ec7f: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3621;

    // 0x140a1ecac: cmp edx, 0x3d49ef6f
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a1ecc1: mov qword ptr [rax + r15], r10
    *(uint64_t*)0x7fff001fed68 = v3707;

    // 0x140a1ed0d: mov qword ptr [rcx + r15], rax
    *(uint8_t*)0x7fff001fed6f = t316;
    *(uint8_t*)0x7fff001fed6e = t317;
    *(uint8_t*)0x7fff001fed6d = t318;
    *(uint8_t*)0x7fff001fed6c = t319;
    *(uint8_t*)0x7fff001fed6b = t320;
    *(uint8_t*)0x7fff001fed6a = t321;
    *(uint8_t*)0x7fff001fed69 = t322;
    *(uint64_t*)0x7fff001fed68 = v3793;

    // 0x140a1ed5a: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t323;
    *(uint8_t*)0x7fff001feda6 = t324;
    *(uint8_t*)0x7fff001feda5 = t325;
    *(uint8_t*)0x7fff001feda4 = t326;
    *(uint8_t*)0x7fff001feda3 = t327;
    *(uint8_t*)0x7fff001feda2 = t328;
    *(uint8_t*)0x7fff001feda1 = t329;
    *(uint64_t*)0x7fff001feda0 = v3874;

    // 0x140a1ed65: mov qword ptr [rdi + r15], rcx
    *(uint8_t*)0x7fff001fed6f = t323;
    *(uint8_t*)0x7fff001fed6e = t324;
    *(uint8_t*)0x7fff001fed6d = t325;
    *(uint8_t*)0x7fff001fed6c = t326;
    *(uint8_t*)0x7fff001fed6b = t327;
    *(uint8_t*)0x7fff001fed6a = t328;
    *(uint8_t*)0x7fff001fed69 = t329;
    *(uint64_t*)0x7fff001fed68 = v3874;

    // 0x140a1edaf: mov qword ptr [rdi + r15], rcx
    *(uint8_t*)0x7fff001fed6f = t330;
    *(uint8_t*)0x7fff001fed6e = t331;
    *(uint8_t*)0x7fff001fed6d = t332;
    *(uint8_t*)0x7fff001fed6c = t333;
    *(uint8_t*)0x7fff001fed6b = t334;
    *(uint8_t*)0x7fff001fed6a = t335;
    *(uint8_t*)0x7fff001fed69 = t336;
    *(uint64_t*)0x7fff001fed68 = v3960;

    // 0x140a1eded: cmp r11, rdx
    *(bytes<0>*)<sym> = 0xbb5c669a6fa2ea9a;

    // 0x140a1edf8: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4036;

    // 0x140a1ee23: cmp r11, rdx
    *(bytes<0>*)<sym> = 0xa3400bbe69ff4538;

    // 0x140a1ee2d: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v4098;

    // 0x140a1ef1f: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a1ef27: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a1efd6: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a1efdd: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x21f5952;

    // 0x140a1f01b: test r11d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a1f029: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a1f033: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x693c848;

    // 0x140a1f055: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x4;
    *(uint8_t*)0x7fff001fedfe = 0x74;
    *(uint8_t*)0x7fff001fedfd = 0x9e;
    *(uint8_t*)0x7fff001fedfc = 0x42;
    *(uint8_t*)0x7fff001fedfb = 0x42;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0x59;
    *(uint64_t*)0x7fff001fedf8 = v4890;

    // 0x140a1f059: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0xa1;
    *(uint8_t*)0x7fff001fedae = 0x7d;
    *(uint8_t*)0x7fff001fedad = 0x78;
    *(uint8_t*)0x7fff001fedac = 0xb4;
    *(uint8_t*)0x7fff001fedab = 0x50;
    *(uint8_t*)0x7fff001fedaa = 0x9d;
    *(uint8_t*)0x7fff001feda9 = 0xb8;
    *(uint64_t*)0x7fff001feda8 = v4472;

    // 0x140a1f194: mov qword ptr [rcx + r14], r13
    *(uint8_t*)0x7fff001ff00f = 0xa1;
    *(uint8_t*)0x7fff001ff00e = 0x7d;
    *(uint8_t*)0x7fff001ff00d = 0x78;
    *(uint8_t*)0x7fff001ff00c = 0xb4;
    *(uint8_t*)0x7fff001ff00b = 0x50;
    *(uint8_t*)0x7fff001ff00a = 0x9d;
    *(uint8_t*)0x7fff001ff009 = 0xb8;
    *(uint64_t*)0x7fff001ff008 = v4959;

    // 0x140a1f1ae: cmp r9, rcx
    *(bytes<0>*)<sym> = t337;

    // 0x140a1f1e0: and r9d, edi
    *(bytes<0>*)<sym> = t338;

    // 0x140a1f1e6: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t339;
    *(uint8_t*)0x7fff001fee1e = t340;
    *(uint8_t*)0x7fff001fee1d = t341;
    *(uint8_t*)0x7fff001fee1c = t342;
    *(uint8_t*)0x7fff001fee1b = t343;
    *(uint8_t*)0x7fff001fee1a = t344;
    *(uint8_t*)0x7fff001fee19 = t345;
    *(uint64_t*)0x7fff001fee18 = v5373;

    // 0x140a1f28c: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5565;

    // 0x140a1f2da: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x6231ea80a62f8b58;

    // 0x140a1f432: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6062;

    // 0x140a1f44a: mov qword ptr [rbp - 8], r14
    *(uint64_t*)0x7fff001fee28 = v6090;

    // 0x140a1f561: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6414;

    // 0x140a1f5ae: cmp r14, rcx
    *(bytes<0>*)<sym> = t346;

    // 0x140a1f61e: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t347;
    *(uint8_t*)0x7fff001fee26 = t348;
    *(uint8_t*)0x7fff001fee25 = t349;
    *(uint8_t*)0x7fff001fee24 = t350;
    *(uint8_t*)0x7fff001fee23 = t351;
    *(uint8_t*)0x7fff001fee22 = t352;
    *(uint8_t*)0x7fff001fee21 = t353;
    *(uint64_t*)0x7fff001fee20 = v6663;

    // 0x140a1f63e: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0xa1;
    *(uint8_t*)0x7fff001fede6 = 0x7d;
    *(uint8_t*)0x7fff001fede5 = 0x78;
    *(uint8_t*)0x7fff001fede4 = 0xb4;
    *(uint8_t*)0x7fff001fede3 = 0x50;
    *(uint8_t*)0x7fff001fede2 = 0x9d;
    *(uint8_t*)0x7fff001fede1 = 0xb8;
    *(uint64_t*)0x7fff001fede0 = v6700;

    // 0x140a1f65d: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x5e;
    *(uint8_t*)0x7fff001fee16 = 0x82;
    *(uint8_t*)0x7fff001fee15 = 0x87;
    *(uint8_t*)0x7fff001fee14 = 0x4b;
    *(uint8_t*)0x7fff001fee13 = 0xaf;
    *(uint8_t*)0x7fff001fee12 = 0x62;
    *(uint8_t*)0x7fff001fee11 = 0x47;
    *(uint64_t*)0x7fff001fee10 = v6743;

    // 0x140a1f6ae: mov qword ptr [rbp - 8], r15
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6825;

    // 0x140a1f6b2: mov eax, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t354;

    // 0x140a1f745: mov qword ptr [rax], rdx
    *(uint8_t*)0x7fff001fee47 = t355;
    *(uint8_t*)0x7fff001fee46 = t356;
    *(uint8_t*)0x7fff001fee45 = t357;
    *(uint8_t*)0x7fff001fee44 = t358;
    *(uint8_t*)0x7fff001fee43 = t359;
    *(uint8_t*)0x7fff001fee42 = t360;
    *(uint8_t*)0x7fff001fee41 = t361;
    *(uint64_t*)0x7fff001fee40 = v7006;

    // 0x140a1f748: mov qword ptr [rax + 8], r12
    *(uint8_t*)0x7fff001fee4f = t362;
    *(uint8_t*)0x7fff001fee4e = t363;
    *(uint8_t*)0x7fff001fee4d = t364;
    *(uint8_t*)0x7fff001fee4c = t365;
    *(uint8_t*)0x7fff001fee4b = t285;
    *(uint8_t*)0x7fff001fee4a = t286;
    *(uint8_t*)0x7fff001fee49 = t287;
    *(uint64_t*)0x7fff001fee48 = v6996;

    // 0x140a1f765: mov qword ptr [rax + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v7042;

    // 0x140a1f799: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0xa1;
    *(uint8_t*)0x7fff001fef36 = 0x7d;
    *(uint8_t*)0x7fff001fef35 = 0x78;
    *(uint8_t*)0x7fff001fef34 = 0xb4;
    *(uint8_t*)0x7fff001fef33 = 0x50;
    *(uint8_t*)0x7fff001fef32 = 0x9d;
    *(uint8_t*)0x7fff001fef31 = 0xb8;
    *(uint64_t*)0x7fff001fef30 = v7119;

    // 0x140a1f7bd: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t366;
    *(uint8_t*)0x7fff001fef66 = t367;
    *(uint8_t*)0x7fff001fef65 = t368;
    *(uint8_t*)0x7fff001fef64 = t369;
    *(uint8_t*)0x7fff001fef63 = t370;
    *(uint8_t*)0x7fff001fef62 = t371;
    *(uint8_t*)0x7fff001fef61 = t372;
    *(uint64_t*)0x7fff001fef60 = v7150;

    // 0x140a1f815: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t373;
    *(uint8_t*)0x7fff001fefb6 = t374;
    *(uint8_t*)0x7fff001fefb5 = t375;
    *(uint8_t*)0x7fff001fefb4 = t376;
    *(uint8_t*)0x7fff001fefb3 = t377;
    *(uint8_t*)0x7fff001fefb2 = t378;
    *(uint8_t*)0x7fff001fefb1 = t379;
    *(uint64_t*)0x7fff001fefb0 = v7265;

    // 0x140a1f834: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x1;
    *(uint8_t*)0x7fff001fefdb = 0x40;
    *(uint8_t*)0x7fff001fefda = 0x3e;
    *(uint8_t*)0x7fff001fefd9 = 0x57;
    *(uint64_t*)0x7fff001fefd8 = v7310;

    // 0x14041a721: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0xa7;
    *(uint64_t*)0x7fff001fee38 = 0x14041a726;

    // 0x14041a72e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0xa7;
    *(uint64_t*)0x7fff001feff8 = 0x14041a732;

    // 0xa17d78b4509dd04a: add byte ptr [rax], al
    *(uint8_t*)0xa17d78b4509db8b6 = 0x52;
```
