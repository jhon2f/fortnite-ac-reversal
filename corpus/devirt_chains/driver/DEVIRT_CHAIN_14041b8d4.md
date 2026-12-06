# Devirtualized pseudocode — chain driver_14041b8d4

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14041b8d4` |
| seed | `0x7f256429b9602a19` |
| insns_emulated | `3607` |
| expected_insns | `957` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x2ed822d5d1cf4744` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 891 |
| raw mem_writes | 6424 |
| stmts after lifting | 2223 |
| constant-only writes before fold | 1362 |
| constant-only writes after fold  | 1362 |
| byte-stores coalesced | 126 |
| stmts killed by DCE | 680 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.64 |

## Final register state (meta.final_regs)

```
   rax = 0x2ed822d5d1cf330c
   rcx = 0x0
   rdx = 0x7fff001ff078
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x2ed822d5d1cf4746
```

## CSE common sub-expressions

```
    t1 = (v3833 + v4103)
    t2 = (v5045 ^ v5043)
    t3 = (v5047 * v5043)
    t4 = (v5058 >> 0x3c)
    t5 = (v5067 >> 0x20)
    t6 = (v5069 >> (zext<64>(extract<7:0>(v5060)) & 0x3f))
    t7 = (v5076 ^ v5054)
    t8 = (v5102 * v5043)
    t9 = (v5115 ^ v5113)
   t10 = (v5117 * v5113)
   t11 = (v5128 >> 0x3c)
   t12 = (v5137 >> 0x20)
   t13 = (v5139 >> (zext<64>(extract<7:0>(v5130)) & 0x3f))
   t14 = (v5146 ^ v5124)
   t15 = (v5153 * v5113)
   t16 = (v5160 ^ v5109)
   t17 = (v5171 + v5164)
   t18 = (v5183 ^ v5181)
   t19 = (v5185 * v5181)
   t20 = (v5196 >> 0x3c)
   t21 = (v5205 >> 0x20)
   t22 = (v5207 >> (zext<64>(extract<7:0>(v5198)) & 0x3f))
   t23 = (v5214 ^ v5192)
   t24 = (v5221 * v5181)
   t25 = (v5228 ^ v5109)
   t26 = (v5241 ^ v5239)
   t27 = (v5243 * v5239)
   t28 = (v5254 >> 0x3c)
   t29 = (v5263 >> 0x20)
   t30 = (v5265 >> (zext<64>(extract<7:0>(v5256)) & 0x3f))
   t31 = (v5279 ^ v5232)
   t32 = (v5272 ^ v5250)
   t33 = (v5288 * v5239)
   t34 = (v5295 ^ v5109)
   t35 = (v5306 ^ v5299)
   t36 = (v5308 | v5281)
   t37 = concat(0x0, ((v5327 == 1) ? 0x1 : 0x0))
   t38 = (v3818 ^ v5331)
   t39 = (v5333 * v5331)
   t40 = (v5344 >> 0x3c)
   t41 = (v5353 >> 0x20)
   t42 = (v5355 >> (zext<64>(extract<7:0>(v5346)) & 0x3f))
   t43 = (v5362 ^ v5340)
   t44 = (v5369 * v5331)
   t45 = (v5376 ^ v5109)
   t46 = concat(0x0, ((v5402 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v5446)
   t48 = (v5173 * v5447)
   t49 = (v5498 - v5494)
   t50 = (v5508 + v5500)
   t51 = (v5520 + v5494)
   t52 = (v5545 - v5524)
   t53 = (v5689 - v5524)
   t54 = (v5691 - v5557)
   t55 = (v5707 + v5699)
   t56 = (v5723 - v5721)
   t57 = (v5725 - v5524)
   t58 = (v5820 - v5524)
   t59 = (v5822 - v5557)
   t60 = (v5838 - v5848)
   t61 = (v5871 + v5863)
   t62 = (v5524 + v3725)
   t63 = (v5881 + v5721)
   t64 = (v5889 + v5848)
   t65 = (v5905 + v5897)
   t66 = (v5978 | v5980)
   t67 = (v5989 * v5970)
   t68 = (v6006 * v3820)
   t69 = (v6008 - v6023)
   t70 = (v6002 + v6039)
   t71 = (v5970 - v6043)
   t72 = (v6059 - v6023)
   t73 = (v6061 - v6039)
   t74 = (v6039 + v6023)
   t75 = (v6099 + v6114)
   t76 = (v6128 * v6130)
   t77 = (v6130 - v6136)
   t78 = (v5982 | v5561)
   t79 = (v6164 * v6138)
   t80 = (v6132 - v6136)
   t81 = (v6166 + v6136)
   t82 = (v6170 - v6166)
   t83 = (v6138 - v6166)
   t84 = (v6216 + v6200)
   t85 = concat(extract<63:8>(v6394), 0x0)
   t86 = (v6751 * v6753)
   t87 = (v6146 * v6759)
   t88 = (v6771 - v6767)
   t89 = (v6759 - v6767)
   t90 = (v6827 + v6809)
   t91 = (v6923 * v5447)
   t92 = (v6929 + v6925)
   t93 = (v6925 - v6939)
   t94 = (v7060 + v7052)
   t95 = (v7052 - v7070)
   t96 = (v7082 + v7074)
   t97 = (v7124 * v7150)
   t98 = (v7134 - v7152)
   t99 = (v7142 - v7152)
  t100 = (v7152 + v7105)
  t101 = (v7164 - v7180)
  t102 = (v7172 + v7180)
  t103 = (v7202 + v7200)
  t104 = (v7204 + v7212)
  t105 = (v7250 + v6261)
  t106 = (v7277 * v7150)
  t107 = (v7297 - v7289)
  t108 = (v7320 - v7289)
  t109 = (v7322 + v7313)
  t110 = (v7330 - v7307)
  t111 = (v7346 + v7338)
  t112 = (v7307 + v7289)
  t113 = (v7360 + v7356)
  t114 = (v7619 * v5447)
  t115 = (v7633 + v7625)
  t116 = (v7625 - v7643)
  t117 = (v7655 + v7647)
  t118 = (v7621 + v3790)
  t119 = (v7669 + v6939)
  t120 = (v7677 + v7070)
  t121 = (v7693 + v7643)
  t122 = (v7717 + v7709)
  t123 = (v7719 + v5949)
  t124 = extract<63:56>(v2048)
  t125 = extract<55:48>(v2048)
  t126 = extract<47:40>(v2048)
  t127 = extract<39:32>(v2048)
  t128 = extract<31:24>(v2048)
  t129 = extract<23:16>(v2048)
  t130 = extract<15:8>(v2048)
  t131 = extract<63:56>(v2050)
  t132 = extract<55:48>(v2050)
  t133 = extract<47:40>(v2050)
  t134 = extract<39:32>(v2050)
  t135 = extract<31:24>(v2050)
  t136 = extract<23:16>(v2050)
  t137 = extract<15:8>(v2050)
  t138 = extract<63:56>(v2054)
  t139 = extract<55:48>(v2054)
  t140 = extract<47:40>(v2054)
  t141 = extract<39:32>(v2054)
  t142 = extract<31:24>(v2054)
  t143 = extract<23:16>(v2054)
  t144 = extract<15:8>(v2054)
  t145 = extract<63:56>(v2058)
  t146 = extract<55:48>(v2058)
  t147 = extract<47:40>(v2058)
  t148 = extract<39:32>(v2058)
  t149 = extract<31:24>(v2058)
  t150 = extract<23:16>(v2058)
  t151 = extract<15:8>(v2058)
  t152 = extract<63:56>(v2056)
  t153 = extract<55:48>(v2056)
  t154 = extract<47:40>(v2056)
  t155 = extract<39:32>(v2056)
  t156 = extract<31:24>(v2056)
  t157 = extract<23:16>(v2056)
  t158 = extract<15:8>(v2056)
  t159 = extract<63:56>(v2051)
  t160 = extract<55:48>(v2051)
  t161 = extract<47:40>(v2051)
  t162 = extract<39:32>(v2051)
  t163 = extract<31:24>(v2051)
  t164 = extract<23:16>(v2051)
  t165 = extract<15:8>(v2051)
  t166 = extract<63:56>(v2053)
  t167 = extract<55:48>(v2053)
  t168 = extract<47:40>(v2053)
  t169 = extract<39:32>(v2053)
  t170 = extract<31:24>(v2053)
  t171 = extract<23:16>(v2053)
  t172 = extract<15:8>(v2053)
  t173 = extract<63:56>(v2055)
  t174 = extract<55:48>(v2055)
  t175 = extract<47:40>(v2055)
  t176 = extract<39:32>(v2055)
  t177 = extract<31:24>(v2055)
  t178 = extract<23:16>(v2055)
  t179 = extract<15:8>(v2055)
  t180 = extract<63:56>(v2057)
  t181 = extract<55:48>(v2057)
  t182 = extract<47:40>(v2057)
  t183 = extract<39:32>(v2057)
  t184 = extract<31:24>(v2057)
  t185 = extract<23:16>(v2057)
  t186 = extract<15:8>(v2057)
  t187 = extract<63:56>(v2403)
  t188 = extract<55:48>(v2403)
  t189 = extract<47:40>(v2403)
  t190 = extract<39:32>(v2403)
  t191 = extract<31:24>(v2403)
  t192 = extract<23:16>(v2403)
  t193 = extract<15:8>(v2403)
  t194 = extract<63:56>(v2059)
  t195 = extract<55:48>(v2059)
  t196 = extract<47:40>(v2059)
  t197 = extract<39:32>(v2059)
  t198 = extract<31:24>(v2059)
  t199 = extract<23:16>(v2059)
  t200 = extract<15:8>(v2059)
  t201 = extract<63:56>(v2049)
  t202 = extract<55:48>(v2049)
  t203 = extract<47:40>(v2049)
  t204 = extract<39:32>(v2049)
  t205 = extract<31:24>(v2049)
  t206 = extract<23:16>(v2049)
  t207 = extract<15:8>(v2049)
  t208 = extract<63:56>(v3710)
  t209 = extract<55:48>(v3710)
  t210 = extract<47:40>(v3710)
  t211 = extract<39:32>(v3710)
  t212 = extract<31:24>(v3710)
  t213 = extract<23:16>(v3710)
  t214 = extract<15:8>(v3710)
  t215 = extract<63:56>(v3738)
  t216 = extract<55:48>(v3738)
  t217 = extract<47:40>(v3738)
  t218 = extract<39:32>(v3738)
  t219 = extract<31:24>(v3738)
  t220 = extract<23:16>(v3738)
  t221 = extract<15:8>(v3738)
  t222 = extract<63:56>(v3751)
  t223 = extract<55:48>(v3751)
  t224 = extract<47:40>(v3751)
  t225 = extract<39:32>(v3751)
  t226 = extract<31:24>(v3751)
  t227 = extract<23:16>(v3751)
  t228 = extract<15:8>(v3751)
  t229 = extract<63:56>(v3764)
  t230 = extract<55:48>(v3764)
  t231 = extract<47:40>(v3764)
  t232 = extract<39:32>(v3764)
  t233 = extract<31:24>(v3764)
  t234 = extract<23:16>(v3764)
  t235 = extract<15:8>(v3764)
  t236 = extract<63:56>(v3777)
  t237 = extract<55:48>(v3777)
  t238 = extract<47:40>(v3777)
  t239 = extract<39:32>(v3777)
  t240 = extract<31:24>(v3777)
  t241 = extract<23:16>(v3777)
  t242 = extract<15:8>(v3777)
  t243 = extract<63:56>(v3792)
  t244 = extract<55:48>(v3792)
  t245 = extract<47:40>(v3792)
  t246 = extract<39:32>(v3792)
  t247 = extract<31:24>(v3792)
  t248 = extract<23:16>(v3792)
  t249 = extract<15:8>(v3792)
  t250 = extract<63:56>(v3805)
  t251 = extract<55:48>(v3805)
  t252 = extract<47:40>(v3805)
  t253 = extract<39:32>(v3805)
  t254 = extract<31:24>(v3805)
  t255 = extract<23:16>(v3805)
  t256 = extract<15:8>(v3805)
  t257 = extract<63:56>(v3820)
  t258 = extract<55:48>(v3820)
  t259 = extract<47:40>(v3820)
  t260 = extract<39:32>(v3820)
  t261 = extract<31:24>(v3820)
  t262 = extract<23:16>(v3820)
  t263 = extract<15:8>(v3820)
  t264 = extract<63:56>(v4122)
  t265 = extract<55:48>(v4122)
  t266 = extract<47:40>(v4122)
  t267 = extract<39:32>(v4122)
  t268 = extract<31:24>(v4122)
  t269 = extract<23:16>(v4122)
  t270 = extract<15:8>(v4122)
  t271 = (v5380 - v5387)
  t272 = (extract<31:0>(v5404) & extract<31:0>(v5329))
  t273 = extract<63:56>(v5447)
  t274 = extract<55:48>(v5447)
  t275 = extract<47:40>(v5447)
  t276 = extract<39:32>(v5447)
  t277 = extract<31:24>(v5446)
  t278 = extract<23:16>(v5446)
  t279 = extract<15:8>(v5446)
  t280 = extract<63:56>(v5949)
  t281 = extract<55:48>(v5949)
  t282 = extract<47:40>(v5949)
  t283 = extract<39:32>(v5949)
  t284 = extract<31:24>(v5949)
  t285 = extract<23:16>(v5949)
  t286 = extract<15:8>(v5949)
  t287 = extract<63:56>(v5982)
  t288 = extract<55:48>(v5982)
  t289 = extract<47:40>(v5982)
  t290 = extract<39:32>(v5982)
  t291 = extract<31:24>(v5982)
  t292 = extract<23:16>(v5982)
  t293 = extract<15:8>(v5982)
  t294 = extract<63:56>(v6008)
  t295 = extract<55:48>(v6008)
  t296 = extract<47:40>(v6008)
  t297 = extract<39:32>(v6008)
  t298 = extract<31:24>(v6008)
  t299 = extract<23:16>(v6008)
  t300 = extract<15:8>(v6008)
  t301 = extract<63:56>(v6618)
  t302 = extract<55:48>(v6618)
  t303 = extract<47:40>(v6618)
  t304 = extract<39:32>(v6618)
  t305 = extract<31:24>(v6618)
  t306 = extract<23:16>(v6618)
  t307 = extract<15:8>(v6618)
  t308 = extract<63:56>(v6120)
  t309 = extract<55:48>(v6120)
  t310 = extract<47:40>(v6120)
  t311 = extract<39:32>(v6120)
  t312 = extract<31:24>(v6120)
  t313 = extract<23:16>(v6120)
  t314 = extract<15:8>(v6120)
  t315 = extract<63:56>(v6231)
  t316 = extract<55:48>(v6231)
  t317 = extract<47:40>(v6231)
  t318 = extract<39:32>(v6231)
  t319 = extract<31:24>(v6231)
  t320 = extract<23:16>(v6231)
  t321 = extract<15:8>(v6231)
  t322 = extract<63:56>(v6394)
  t323 = extract<55:48>(v6394)
  t324 = extract<47:40>(v6394)
  t325 = extract<39:32>(v6394)
  t326 = extract<31:24>(v6394)
  t327 = extract<23:16>(v6394)
  t328 = extract<15:8>(v6394)
  t329 = extract<63:56>(v6831)
  t330 = extract<55:48>(v6831)
  t331 = extract<47:40>(v6831)
  t332 = extract<39:32>(v6831)
  t333 = extract<31:24>(v6831)
  t334 = extract<23:16>(v6831)
  t335 = extract<15:8>(v6831)
  t336 = extract<63:56>(v7216)
  t337 = extract<55:48>(v7216)
  t338 = extract<47:40>(v7216)
  t339 = extract<39:32>(v7216)
  t340 = extract<31:24>(v7216)
  t341 = extract<23:16>(v7216)
  t342 = extract<15:8>(v7216)
  t343 = extract<63:56>(v7235)
  t344 = extract<55:48>(v7235)
  t345 = extract<47:40>(v7235)
  t346 = extract<39:32>(v7235)
  t347 = extract<31:24>(v7235)
  t348 = extract<23:16>(v7235)
  t349 = extract<15:8>(v7235)
  t350 = extract<63:56>(v7254)
  t351 = extract<55:48>(v7254)
  t352 = extract<47:40>(v7254)
  t353 = extract<39:32>(v7254)
  t354 = extract<31:24>(v7254)
  t355 = extract<23:16>(v7254)
  t356 = extract<15:8>(v7254)
  t357 = extract<63:56>(v7368)
  t358 = extract<55:48>(v7368)
  t359 = extract<47:40>(v7368)
  t360 = extract<39:32>(v7368)
  t361 = extract<31:24>(v7368)
  t362 = extract<23:16>(v7368)
  t363 = extract<15:8>(v7368)
  t364 = extract<7:0>(v7793)
  t365 = (0x2 * extract<7:0>(v7793))
  t366 = (0x3 * extract<7:0>(v7793))
  t367 = (0x4 * extract<7:0>(v7793))
  t368 = (0x5 * extract<7:0>(v7793))
  t369 = (0x6 * extract<7:0>(v7793))
  t370 = (0x7 * extract<7:0>(v7793))
  t371 = (0x8 * extract<7:0>(v7793))
  t372 = (0x9 * extract<7:0>(v7793))
  t373 = (0xa * extract<7:0>(v7793))
  t374 = (0xb * extract<7:0>(v7793))
  t375 = (0xc * extract<7:0>(v7793))
  t376 = (0xd * extract<7:0>(v7793))
  t377 = (0xe * extract<7:0>(v7793))
  t378 = (0xf * extract<7:0>(v7793))
  t379 = (0x10 * extract<7:0>(v7793))
  t380 = (0x11 * extract<7:0>(v7793))
  t381 = (0x12 * extract<7:0>(v7793))
  t382 = (0x13 * extract<7:0>(v7793))
  t383 = (0x14 * extract<7:0>(v7793))
  t384 = (0x15 * extract<7:0>(v7793))
  t385 = (0x16 * extract<7:0>(v7793))
  t386 = (0x17 * extract<7:0>(v7793))
  t387 = (0x18 * extract<7:0>(v7793))
  t388 = (0x19 * extract<7:0>(v7793))
  t389 = (0x1a * extract<7:0>(v7793))
  t390 = (0x1b * extract<7:0>(v7793))
  t391 = (0x1c * extract<7:0>(v7793))
  t392 = (0x1d * extract<7:0>(v7793))
  t393 = (0x1e * extract<7:0>(v7793))
  t394 = (0x1f * extract<7:0>(v7793))
  t395 = (0x20 * extract<7:0>(v7793))
  t396 = (0x21 * extract<7:0>(v7793))
  t397 = (0x22 * extract<7:0>(v7793))
  t398 = (0x23 * extract<7:0>(v7793))
  t399 = (0x24 * extract<7:0>(v7793))
  t400 = (0x25 * extract<7:0>(v7793))
  t401 = (0x26 * extract<7:0>(v7793))
  t402 = (0x27 * extract<7:0>(v7793))
  t403 = (0x28 * extract<7:0>(v7793))
  t404 = (0x29 * extract<7:0>(v7793))
  t405 = (0x2a * extract<7:0>(v7793))
  t406 = (0x2b * extract<7:0>(v7793))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1421da0ee: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1424420f3: mov rbp, rsp
    rbp = v2770;

    // 0x1424420fd: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x142442139: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x142442166: imul rsi, rax
    rsi = v2891;

    // 0x142442186: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1424421ad: mov r10, rcx
    r10 = v2964;

    // 0x1424421b0: mov rbx, rcx
    rbx = v2964;

    // 0x1424421b3: xor r10, rsi
    r10 = v2968;

    // 0x1424421ba: mov rcx, r10
    rcx = v2981;

    // 0x1424421c1: mov r9, r10
    r9 = v2981;

    // 0x1424421d8: mov r11, rbx
    r11 = v2972;

    // 0x1424421db: xor r11, r10
    r11 = v3017;

    // 0x1424421e2: mov rcx, r11
    rcx = v3028;

    // 0x1424421e9: mov rax, r11
    rax = v3028;

    // 0x142442222: mov r10, rbx
    r10 = v2972;

    // 0x14244222c: xor r10, r9
    r10 = v3108;

    // 0x142442233: mov rcx, r10
    rcx = v3130;

    // 0x14244223a: mov r11, r10
    r11 = v3130;

    // 0x142442277: mov r11, rbx
    r11 = v2972;

    // 0x14244227a: xor r11, r10
    r11 = v3217;

    // 0x142442281: mov rcx, r11
    rcx = v3228;

    // 0x142442288: mov rbx, r11
    rbx = v3228;

    // 0x1424422c8: mov r14, rdx
    r14 = v3314;

    // 0x1424422d2: mov rcx, r14
    rcx = v3327;

    // 0x1424422d9: mov rbx, r14
    rbx = v3327;

    // 0x1424422f0: mov r15, rdx
    r15 = v3314;

    // 0x1424422fa: mov rcx, r15
    rcx = v3374;

    // 0x142442301: mov rax, r15
    rax = v3374;

    // 0x14244232a: mov r14, rdx
    r14 = v3314;

    // 0x142442334: mov rcx, r14
    rcx = v3447;

    // 0x14244233b: mov r15, r14
    r15 = v3447;

    // 0x142442381: mov rcx, rdx
    rcx = v3539;

    // 0x142442388: mov r15, rdx
    r15 = v3539;

    // 0x1424423a9: mov rdx, qword ptr [rbp - 8]
    rdx = v2936;

    // 0x1424423bd: or r11, rsi
    r11 = v3312;

    // 0x1424423d1: or rax, rbx
    rax = v3660;

    // 0x1424423db: or r11, rax
    r11 = v3626;

    // 0x1424423eb: imul rcx, r11
    rcx = v3694;

    // 0x1424423fc: imul rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x14244240c: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x142442417: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x142442420: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x142442429: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x142442432: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x142442441: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2390;

    // 0x142442449: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x142442458: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x142442464: mov r13, qword ptr [r12 + 0x158]
    r13 = v2059;

    // 0x14244246c: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x14244247b: mov r14, qword ptr [r12 + 0x150]
    r14 = v2403;

    // 0x142442498: sub rcx, rax
    rcx = v3839;

    // 0x14244249b: imul rcx, qword ptr [rbp - 0x10]
    rcx = v3841;

    // 0x1424424ae: mov rsi, rax
    rsi = v3853;

    // 0x1424424b1: mov rdi, rax
    rdi = v3853;

    // 0x1424424b4: xor rsi, rdx
    rsi = v3855;

    // 0x1424424bb: mov rcx, rsi
    rcx = v3868;

    // 0x1424424c2: mov rax, rsi
    rax = v3868;

    // 0x1424424d6: mov rbx, rdi
    rbx = v3859;

    // 0x1424424d9: xor rbx, r9
    rbx = v3897;

    // 0x1424424e0: mov rcx, rbx
    rcx = v3908;

    // 0x1424424e7: mov r11, rbx
    r11 = v3908;

    // 0x14244250f: mov rbx, rcx
    rbx = v3968;

    // 0x142442523: mov rdx, rdi
    rdx = v3859;

    // 0x142442526: mov r10, rdi
    r10 = v3859;

    // 0x14244252d: xor rdx, rax
    rdx = v3988;

    // 0x142442534: mov rcx, rdx
    rcx = v4012;

    // 0x14244253b: mov rsi, rdx
    rsi = v4012;

    // 0x14244255c: mov rcx, rax
    rcx = v4061;

    // 0x14244258b: add r14, rax
    r14 = t1;

    // 0x1424425bb: or rcx, rbx
    rcx = v3975;

    // 0x1424425cb: mov rbx, r10
    rbx = v3992;

    // 0x1424425ce: xor rbx, rdi
    rbx = v4186;

    // 0x1424425d5: mov rcx, rbx
    rcx = v4197;

    // 0x1424425dc: mov r14, rbx
    r14 = v4197;

    // 0x142442612: imul rax, rcx
    rax = v4275;

    // 0x142442630: mov r10, qword ptr [rbp - 0x10]
    r10 = v2834;

    // 0x142442634: imul r9, r10
    r9 = v4299;

    // 0x142442662: mov rdx, rcx
    rdx = v4268;

    // 0x142442669: imul rsi, rcx
    rsi = v4378;

    // 0x142442676: imul rax, r10
    rax = v4411;

    // 0x142442691: mov rdi, r8
    rdi = v2792;

    // 0x1424426af: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v2847;

    // 0x1424426b9: imul r8, rdx
    r8 = v4499;

    // 0x1424426c3: imul rax, r10
    rax = v4511;

    // 0x1424426d4: mov r9, rdi
    r9 = v4467;

    // 0x1424426f7: imul rdx, qword ptr [rbp - 8]
    rdx = v4571;

    // 0x14244270b: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v2949;

    // 0x142442712: mov rax, rdx
    rax = v4620;

    // 0x14244271f: mov r12, rdx
    r12 = v4620;

    // 0x142442722: mov rsi, rdx
    rsi = v4620;

    // 0x142442733: mov r15, rdi
    r15 = v4660;

    // 0x142442741: add r15, r10
    r15 = v4673;

    // 0x14244274b: mov rdx, rcx
    rdx = v4685;

    // 0x142442752: add rdx, r15
    rdx = v4677;

    // 0x142442762: add rbx, rbx
    rbx = v4708;

    // 0x14244276f: add r8, rdx
    r8 = v4723;

    // 0x142442772: mov r14, r8
    r14 = v4725;

    // 0x142442775: sub r8, rbx
    r8 = v4725;

    // 0x14244277f: mov rax, rsi
    rax = v4644;

    // 0x1424427ca: mov rbx, rdx
    rbx = v4698;

    // 0x1424427d3: mov rsi, rcx
    rsi = v4841;

    // 0x142442829: imul rdx, qword ptr [rbp - 8]
    rdx = v5019;

    // 0x14244283b: mov r8, rax
    r8 = v5033;

    // 0x142442848: mov rsi, r13
    rsi = v3818;

    // 0x14244284b: xor rsi, rax
    rsi = t2;

    // 0x14244284e: imul rsi, rax
    rsi = t3;

    // 0x142442852: mov rcx, rsi
    rcx = v5054;

    // 0x142442855: shr rcx, 0x3c
    rcx = t4;

    // 0x142442859: mov rdi, rsi
    rdi = v5054;

    // 0x14244285c: shr rdi, 0x20
    rdi = t5;

    // 0x142442860: shr rdi, cl
    rdi = t6;

    // 0x14244286d: xor rdi, rsi
    rdi = t7;

    // 0x142442870: imul rdi, rax
    rdi = t8;

    // 0x14244287e: mov rdx, r13
    rdx = v3818;

    // 0x142442881: xor rdx, rax
    rdx = t9;

    // 0x142442884: imul rdx, rax
    rdx = t10;

    // 0x142442888: mov rcx, rdx
    rcx = v5124;

    // 0x14244288b: shr rcx, 0x3c
    rcx = t11;

    // 0x14244288f: mov r8, rdx
    r8 = v5124;

    // 0x142442892: shr r8, 0x20
    r8 = t12;

    // 0x142442896: shr r8, cl
    r8 = t13;

    // 0x142442899: xor r8, rdx
    r8 = t14;

    // 0x14244289c: imul r8, rax
    r8 = t15;

    // 0x1424428a0: xor r8, rdi
    r8 = t16;

    // 0x1424428ad: add rsi, r8
    rsi = t17;

    // 0x1424428ba: mov rdx, r13
    rdx = v3818;

    // 0x1424428bd: xor rdx, rax
    rdx = t18;

    // 0x1424428c0: imul rdx, rax
    rdx = t19;

    // 0x1424428c4: mov rcx, rdx
    rcx = v5192;

    // 0x1424428c7: shr rcx, 0x3c
    rcx = t20;

    // 0x1424428cb: mov r8, rdx
    r8 = v5192;

    // 0x1424428ce: shr r8, 0x20
    r8 = t21;

    // 0x1424428d2: shr r8, cl
    r8 = t22;

    // 0x1424428d5: xor r8, rdx
    r8 = t23;

    // 0x1424428d8: imul r8, rax
    r8 = t24;

    // 0x1424428dc: xor r8, rdi
    r8 = t25;

    // 0x1424428e9: mov rdx, r13
    rdx = v3818;

    // 0x1424428ec: xor rdx, rax
    rdx = t26;

    // 0x1424428ef: imul rdx, rax
    rdx = t27;

    // 0x1424428f3: mov rcx, rdx
    rcx = v5250;

    // 0x1424428f6: shr rcx, 0x3c
    rcx = t28;

    // 0x1424428fa: mov r9, rdx
    r9 = v5250;

    // 0x1424428fd: shr r9, 0x20
    r9 = t29;

    // 0x142442901: shr r9, cl
    r9 = t30;

    // 0x14244290e: xor rcx, r8
    rcx = t31;

    // 0x142442911: xor r9, rdx
    r9 = t32;

    // 0x142442914: imul r9, rax
    r9 = t33;

    // 0x142442918: xor r9, rdi
    r9 = t34;

    // 0x142442925: xor rax, r9
    rax = t35;

    // 0x14244292b: or rax, rcx
    rax = t36;

    // 0x14244292e: sete r8b
    r8 = t37;

    // 0x14244293c: xor r13, rax
    r13 = t38;

    // 0x14244293f: imul r13, rax
    r13 = t39;

    // 0x142442943: mov rcx, r13
    rcx = v5340;

    // 0x142442946: shr rcx, 0x3c
    rcx = t40;

    // 0x14244294a: mov rdx, r13
    rdx = v5340;

    // 0x14244294d: shr rdx, 0x20
    rdx = t41;

    // 0x142442951: shr rdx, cl
    rdx = t42;

    // 0x142442954: xor rdx, r13
    rdx = t43;

    // 0x142442957: imul rdx, rax
    rdx = t44;

    // 0x14244295b: xor rdx, rdi
    rdx = t45;

    // 0x14244296d: sete dil
    rdi = t46;

    // 0x14244297b: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3859;

    // 0x14244297f: xor rdx, rax
    rdx = v5406;

    // 0x142442986: mov rcx, rdx
    rcx = v5417;

    // 0x14244298d: mov r9, rdx
    r9 = v5417;

    // 0x142442997: and edi, r8d
    rdi = t47;

    // 0x1424429ac: imul rsi, rdi
    rsi = t48;

    // 0x1424429b0: mov rcx, r9
    rcx = v5476;

    // 0x1424429b3: sub rcx, rsi
    rcx = t49;

    // 0x1424429c0: add rax, rcx
    rax = t50;

    // 0x1424429c3: mov r11, qword ptr [rbp - 0x28]
    r11 = v4268;

    // 0x1424429c7: imul rax, r11
    rax = v5510;

    // 0x1424429cb: add rax, rsi
    rax = t51;

    // 0x1424429ce: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2834;

    // 0x1424429d4: mov r14, qword ptr [rbp - 0xa8]
    r14 = v4467;

    // 0x1424429e8: sub rdi, rax
    rdi = t52;

    // 0x1424429ee: imul rdi, rcx
    rdi = v5547;

    // 0x1424429f2: mov r15, rcx
    r15 = v5555;

    // 0x1424429f5: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3197;

    // 0x142442a07: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v4340;

    // 0x142442a26: mov r8, qword ptr [rbp - 0xd8]
    r8 = v2972;

    // 0x142442a2d: xor r8, rsi
    r8 = v5598;

    // 0x142442a34: mov rcx, r8
    rcx = v5609;

    // 0x142442a3b: mov r9, r8
    r9 = v5609;

    // 0x142442a48: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3299;

    // 0x142442a64: mov rcx, r9
    rcx = v5671;

    // 0x142442a67: sub rcx, rax
    rcx = t53;

    // 0x142442a6a: sub rcx, rdi
    rcx = t54;

    // 0x142442a77: add rsi, rcx
    rsi = t55;

    // 0x142442a7e: lea r13, [rdi + rsi]
    r13 = v5557;

    // 0x142442a8c: sub rdx, r13
    rdx = t56;

    // 0x142442a8f: sub rdx, rax
    rdx = t57;

    // 0x142442a92: mov r8, qword ptr [rbp - 0x88]
    r8 = v3314;

    // 0x142442a99: mov r12, qword ptr [rbp - 0x18]
    r12 = v4103;

    // 0x142442ab1: mov rcx, r8
    rcx = v5762;

    // 0x142442ab8: mov r10, r8
    r10 = v5762;

    // 0x142442ad4: mov rcx, r10
    rcx = v5802;

    // 0x142442ad7: sub rcx, rax
    rcx = t58;

    // 0x142442ada: sub rcx, rdi
    rcx = t59;

    // 0x142442add: sub rcx, rsi
    rcx = v5830;

    // 0x142442ae5: imul rdx, r10
    rdx = v5733;

    // 0x142442aed: sub rcx, rdx
    rcx = t60;

    // 0x142442afa: add rsi, rcx
    rsi = t61;

    // 0x142442afd: add rax, qword ptr [rbp - 0xb0]
    rax = t62;

    // 0x142442b04: add rax, r13
    rax = t63;

    // 0x142442b07: add rax, rdx
    rax = t64;

    // 0x142442b14: add rdi, rax
    rdi = t65;

    // 0x142442b17: mov r8, r14
    r8 = v5536;

    // 0x142442b23: mov rax, rbx
    rax = v5576;

    // 0x142442b29: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3633;

    // 0x142442b34: add rdi, rsi
    rdi = v5907;

    // 0x142442b3b: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3738;

    // 0x142442b3f: sub rsi, rax
    rsi = v5968;

    // 0x142442b42: mov r14, r11
    r14 = v5518;

    // 0x142442b45: mov rbx, qword ptr [rbp - 8]
    rbx = v5447;

    // 0x142442b49: or r14, rbx
    r14 = t66;

    // 0x142442b4c: mov rcx, r14
    rcx = v5982;

    // 0x142442b53: imul rcx, rsi
    rcx = t67;

    // 0x142442b61: imul r9, qword ptr [rbp - 0xd0]
    r9 = t68;

    // 0x142442b6d: add rax, rcx
    rax = v6002;

    // 0x142442b70: sub r9, rax
    r9 = t69;

    // 0x142442b73: imul r9, r15
    r9 = v6031;

    // 0x142442b77: add rcx, r9
    rcx = t70;

    // 0x142442b7a: sub rsi, rcx
    rsi = t71;

    // 0x142442b7d: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3805;

    // 0x142442b81: sub rcx, rax
    rcx = t72;

    // 0x142442b84: sub rcx, r9
    rcx = t73;

    // 0x142442b87: add r9, rax
    r9 = t74;

    // 0x142442b8a: mov r11, qword ptr [rbp - 0x40]
    r11 = v5642;

    // 0x142442b92: sub rcx, rsi
    rcx = v6069;

    // 0x142442b95: add r9, rsi
    r9 = v6077;

    // 0x142442b98: or rdx, r10
    rdx = v5846;

    // 0x142442b9b: imul rcx, rdx
    rcx = v6091;

    // 0x142442b9f: mov r10, rdx
    r10 = v6107;

    // 0x142442ba2: add r9, rcx
    r9 = t75;

    // 0x142442baf: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3751;

    // 0x142442bb3: imul rax, rdi
    rax = t76;

    // 0x142442bb7: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3764;

    // 0x142442bbb: sub rdi, rdx
    rdi = t77;

    // 0x142442bbe: or r14, r15
    r14 = t78;

    // 0x142442bc8: mov rcx, r14
    rcx = v6146;

    // 0x142442bcb: imul rcx, rdi
    rcx = t79;

    // 0x142442bcf: sub rax, rdx
    rax = t80;

    // 0x142442bd2: lea rsi, [rcx + rdx]
    rsi = t81;

    // 0x142442bd6: sub rax, rcx
    rax = t82;

    // 0x142442bd9: sub rdi, rcx
    rdi = t83;

    // 0x142442be0: add rsi, rax
    rsi = v6178;

    // 0x142442be3: sub rdi, rax
    rdi = v6188;

    // 0x142442be6: imul rdi, r10
    rdi = v6208;

    // 0x142442bee: add rdi, rsi
    rdi = t84;

    // 0x142442bfc: or rax, qword ptr [rbp - 0x90]
    rax = v3662;

    // 0x142442c1b: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4246;

    // 0x142442c22: or rcx, qword ptr [rbp - 0x120]
    rcx = v3968;

    // 0x142442c29: or rax, r11
    rax = v6252;

    // 0x142442c30: mov rsi, r12
    rsi = v5745;

    // 0x142442c33: imul rsi, rax
    rsi = v6307;

    // 0x142442c3e: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3777;

    // 0x142442c45: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3859;

    // 0x142442c49: sub rdx, rsi
    rdx = v6332;

    // 0x142442c4e: or rcx, qword ptr [rbp - 0x130]
    rcx = v4061;

    // 0x142442c5a: mov rcx, r10
    rcx = v6118;

    // 0x142442c60: or rcx, r11
    rcx = v6369;

    // 0x142442c63: or rcx, rax
    rcx = v6376;

    // 0x142442c66: imul rcx, rdx
    rcx = v6336;

    // 0x142442c6a: add rcx, rsi
    rcx = v6390;

    // 0x142442c73: mov rbx, qword ptr [rbp - 0x48]
    rbx = v5576;

    // 0x142442c7d: mov r8, rbx
    r8 = v6404;

    // 0x142442cae: mov r15, qword ptr [rbp - 0x110]
    r15 = v4439;

    // 0x142442ccb: mov r15, qword ptr [rbp - 0x100]
    r15 = v4599;

    // 0x142442cd2: mov r13, qword ptr [rbp - 0xf8]
    r13 = v5083;

    // 0x142442cfc: or rbx, rax
    rbx = v6554;

    // 0x142442d18: mov r12, qword ptr [rbp - 0x108]
    r12 = v2673;

    // 0x142442d1f: mov rax, qword ptr [rbp - 0x10]
    rax = v5949;

    // 0x142442d31: mov rax, qword ptr [rbp - 0x18]
    rax = v6313;

    // 0x142442d50: sete cl
    rcx = t85;

    // 0x142442d71: or rax, rcx
    rax = v6737;

    // 0x142442d7e: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3792;

    // 0x142442d85: imul rcx, rdx
    rcx = t86;

    // 0x142442d89: sub rdx, rax
    rdx = v6753;

    // 0x142442d8c: imul r14, rdx
    r14 = t87;

    // 0x142442d90: sub rcx, rax
    rcx = v6755;

    // 0x142442d93: add rax, r14
    rax = v6767;

    // 0x142442d96: sub rcx, r14
    rcx = t88;

    // 0x142442d99: sub rdx, r14
    rdx = t89;

    // 0x142442d9c: mov r8, qword ptr [rbp - 0x40]
    r8 = v5642;

    // 0x142442da4: add rax, rcx
    rax = v6779;

    // 0x142442da7: sub rdx, rcx
    rdx = v6795;

    // 0x142442daa: mov rbx, qword ptr [rbp - 0x68]
    rbx = v6118;

    // 0x142442dae: imul rdx, rbx
    rdx = v6817;

    // 0x142442db2: add rdx, rax
    rdx = t90;

    // 0x142442dc7: mov r10, qword ptr [rbp - 0xa8]
    r10 = v4467;

    // 0x142442ddb: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3790;

    // 0x142442de5: mov rax, qword ptr [rbp - 0xb0]
    rax = v3725;

    // 0x142442dfc: mov rax, qword ptr [rbp - 0x50]
    rax = v5671;

    // 0x142442e11: mov r11, rsi
    r11 = v6913;

    // 0x142442e1e: imul rdi, qword ptr [rbp - 8]
    rdi = t91;

    // 0x142442e2d: add r13, rdi
    r13 = t92;

    // 0x142442e30: imul r13, qword ptr [rbp - 0x28]
    r13 = v6931;

    // 0x142442e35: mov rax, qword ptr [rbp - 0xe8]
    rax = v5561;

    // 0x142442e3c: imul rdx, rax
    rdx = v6873;

    // 0x142442e55: imul rcx, rax
    rcx = v6893;

    // 0x142442ea0: sub rdi, r13
    rdi = t93;

    // 0x142442ead: add r15, rdi
    r15 = t94;

    // 0x142442eb0: imul r15, rax
    r15 = v7062;

    // 0x142442eb4: sub rdi, r15
    rdi = t95;

    // 0x142442ec1: add r14, rdi
    r14 = t96;

    // 0x142442ec8: or r8, rax
    r8 = v6943;

    // 0x142442ee5: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v2949;

    // 0x142442eec: add rcx, rax
    rcx = v7114;

    // 0x142442eef: mov r10, qword ptr [rbp - 0xd8]
    r10 = v2972;

    // 0x142442ef6: add r10, rax
    r10 = v7114;

    // 0x142442f00: mov r11, qword ptr [rbp - 0x58]
    r11 = v5982;

    // 0x142442f04: imul rcx, r11
    rcx = t97;

    // 0x142442f08: sub r10, rcx
    r10 = t98;

    // 0x142442f0b: sub rax, rcx
    rax = t99;

    // 0x142442f0e: add rcx, rdx
    rcx = t100;

    // 0x142442f11: imul r10, r8
    r10 = v7156;

    // 0x142442f15: sub rax, r10
    rax = t101;

    // 0x142442f18: add rcx, r10
    rcx = t102;

    // 0x142442f1b: mov rdx, rcx
    rdx = v7192;

    // 0x142442f28: add rcx, rdx
    rcx = t103;

    // 0x142442f2b: imul rax, rbx
    rax = v7184;

    // 0x142442f2f: add rcx, rax
    rcx = t104;

    // 0x142442f3a: mov rax, qword ptr [rbp - 0x150]
    rax = v3710;

    // 0x142442f49: mov rax, qword ptr [rbp - 0x78]
    rax = v6289;

    // 0x142442f4d: imul rax, qword ptr [rbp - 0x148]
    rax = v4122;

    // 0x142442f55: add rax, qword ptr [rbp - 0x90]
    rax = t105;

    // 0x142442f64: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3820;

    // 0x142442f6b: mov rax, qword ptr [rbp - 0x30]
    rax = v6480;

    // 0x142442f6f: sub rdx, rax
    rdx = v7273;

    // 0x142442f72: imul rdx, r11
    rdx = t106;

    // 0x142442f76: add rdx, rax
    rdx = v7285;

    // 0x142442f79: mov r10, qword ptr [rbp - 0x60]
    r10 = v6008;

    // 0x142442f7d: sub r10, rdx
    r10 = t107;

    // 0x142442f80: imul r10, r8
    r10 = v7299;

    // 0x142442f95: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v2847;

    // 0x142442f9c: sub rcx, rdx
    rcx = t108;

    // 0x142442f9f: add rcx, rax
    rcx = t109;

    // 0x142442fa2: sub rcx, r10
    rcx = t110;

    // 0x142442faf: add rax, rcx
    rax = t111;

    // 0x142442fb2: imul rax, rbx
    rax = v7348;

    // 0x142442fb6: add r10, rdx
    r10 = t112;

    // 0x142442fb9: add r10, rax
    r10 = t113;

    // 0x142442fc4: add rsi, qword ptr [rbp - 0x70]
    rsi = v6945;

    // 0x142442fe2: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3633;

    // 0x142442fed: add rcx, rax
    rcx = v7407;

    // 0x142442ff8: add r9, qword ptr [rbp - 0x98]
    r9 = v6974;

    // 0x14244301d: add rcx, rax
    rcx = v7460;

    // 0x142443032: add rax, qword ptr [rbp - 0xa0]
    rax = v7491;

    // 0x142443043: add rcx, qword ptr [rbp - 0x28]
    rcx = v7501;

    // 0x14244304b: add rcx, rax
    rcx = v7503;

    // 0x142443056: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5476;

    // 0x14244305a: mov rax, qword ptr [rbp - 0x88]
    rax = v5802;

    // 0x142443064: mov r8, qword ptr [rbp - 0x18]
    r8 = v7037;

    // 0x142443068: sub rax, r8
    rax = v7538;

    // 0x14244306b: mov rsi, rax
    rsi = v7548;

    // 0x142443082: add rcx, r8
    rcx = v7568;

    // 0x142443085: mov rsi, rcx
    rsi = v7576;

    // 0x142443099: add rcx, rax
    rcx = v7588;

    // 0x1424430ae: imul rax, qword ptr [rbp - 8]
    rax = t114;

    // 0x1424430b3: sub rdi, r14
    rdi = v7074;

    // 0x1424430c0: add rcx, rdi
    rcx = t115;

    // 0x1424430c3: imul rcx, qword ptr [rbp - 0x80]
    rcx = v7635;

    // 0x1424430c8: sub rdi, rcx
    rdi = t116;

    // 0x1424430d5: add rsi, rdi
    rsi = t117;

    // 0x1424430dc: add rax, qword ptr [rbp - 0x20]
    rax = t118;

    // 0x1424430e0: add rax, r13
    rax = t119;

    // 0x1424430e3: add rax, r15
    rax = t120;

    // 0x1424430e6: add rax, r14
    rax = v7685;

    // 0x1424430e9: add rax, rcx
    rax = t121;

    // 0x1424430ec: add rax, rsi
    rax = v7701;

    // 0x1424430f9: add rcx, rax
    rcx = t122;

    // 0x1424430fc: add rcx, qword ptr [rbp - 0x10]
    rcx = t123;

    // 0x142443107: pop rbp
    rbp = v2057;

    // 0x14040e035: mov rsp, r12
    rsp = v6616;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6120;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6231;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6653;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6394;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6831;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7216;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7235;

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
    rbx = v7254;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7368;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14040e045: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t124;
    *(uint8_t*)0x7fff001fee4e = t125;
    *(uint8_t*)0x7fff001fee4d = t126;
    *(uint8_t*)0x7fff001fee4c = t127;
    *(uint8_t*)0x7fff001fee4b = t128;
    *(uint8_t*)0x7fff001fee4a = t129;
    *(uint8_t*)0x7fff001fee49 = t130;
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
    *(uint8_t*)0x7fff001fee77 = t131;
    *(uint8_t*)0x7fff001fee76 = t132;
    *(uint8_t*)0x7fff001fee75 = t133;
    *(uint8_t*)0x7fff001fee74 = t134;
    *(uint8_t*)0x7fff001fee73 = t135;
    *(uint8_t*)0x7fff001fee72 = t136;
    *(uint8_t*)0x7fff001fee71 = t137;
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
    *(uint8_t*)0x7fff001fee97 = t138;
    *(uint8_t*)0x7fff001fee96 = t139;
    *(uint8_t*)0x7fff001fee95 = t140;
    *(uint8_t*)0x7fff001fee94 = t141;
    *(uint8_t*)0x7fff001fee93 = t142;
    *(uint8_t*)0x7fff001fee92 = t143;
    *(uint8_t*)0x7fff001fee91 = t144;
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
    *(uint8_t*)0x7fff001feecf = t145;
    *(uint8_t*)0x7fff001feece = t146;
    *(uint8_t*)0x7fff001feecd = t147;
    *(uint8_t*)0x7fff001feecc = t148;
    *(uint8_t*)0x7fff001feecb = t149;
    *(uint8_t*)0x7fff001feeca = t150;
    *(uint8_t*)0x7fff001feec9 = t151;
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
    *(uint8_t*)0x7fff001fee27 = t152;
    *(uint8_t*)0x7fff001fee26 = t153;
    *(uint8_t*)0x7fff001fee25 = t154;
    *(uint8_t*)0x7fff001fee24 = t155;
    *(uint8_t*)0x7fff001fee23 = t156;
    *(uint8_t*)0x7fff001fee22 = t157;
    *(uint8_t*)0x7fff001fee21 = t158;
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
    *(uint8_t*)0x7fff001fef2f = t159;
    *(uint8_t*)0x7fff001fef2e = t160;
    *(uint8_t*)0x7fff001fef2d = t161;
    *(uint8_t*)0x7fff001fef2c = t162;
    *(uint8_t*)0x7fff001fef2b = t163;
    *(uint8_t*)0x7fff001fef2a = t164;
    *(uint8_t*)0x7fff001fef29 = t165;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t166;
    *(uint8_t*)0x7fff001fef3e = t167;
    *(uint8_t*)0x7fff001fef3d = t168;
    *(uint8_t*)0x7fff001fef3c = t169;
    *(uint8_t*)0x7fff001fef3b = t170;
    *(uint8_t*)0x7fff001fef3a = t171;
    *(uint8_t*)0x7fff001fef39 = t172;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t173;
    *(uint8_t*)0x7fff001fef46 = t174;
    *(uint8_t*)0x7fff001fef45 = t175;
    *(uint8_t*)0x7fff001fef44 = t176;
    *(uint8_t*)0x7fff001fef43 = t177;
    *(uint8_t*)0x7fff001fef42 = t178;
    *(uint8_t*)0x7fff001fef41 = t179;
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
    *(uint8_t*)0x7fff001fef67 = t180;
    *(uint8_t*)0x7fff001fef66 = t181;
    *(uint8_t*)0x7fff001fef65 = t182;
    *(uint8_t*)0x7fff001fef64 = t183;
    *(uint8_t*)0x7fff001fef63 = t184;
    *(uint8_t*)0x7fff001fef62 = t185;
    *(uint8_t*)0x7fff001fef61 = t186;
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
    *(uint8_t*)0x7fff001fef97 = t187;
    *(uint8_t*)0x7fff001fef96 = t188;
    *(uint8_t*)0x7fff001fef95 = t189;
    *(uint8_t*)0x7fff001fef94 = t190;
    *(uint8_t*)0x7fff001fef93 = t191;
    *(uint8_t*)0x7fff001fef92 = t192;
    *(uint8_t*)0x7fff001fef91 = t193;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t194;
    *(uint8_t*)0x7fff001fef9e = t195;
    *(uint8_t*)0x7fff001fef9d = t196;
    *(uint8_t*)0x7fff001fef9c = t197;
    *(uint8_t*)0x7fff001fef9b = t198;
    *(uint8_t*)0x7fff001fef9a = t199;
    *(uint8_t*)0x7fff001fef99 = t200;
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
    *(uint8_t*)0x7fff001fefb7 = t201;
    *(uint8_t*)0x7fff001fefb6 = t202;
    *(uint8_t*)0x7fff001fefb5 = t203;
    *(uint8_t*)0x7fff001fefb4 = t204;
    *(uint8_t*)0x7fff001fefb3 = t205;
    *(uint8_t*)0x7fff001fefb2 = t206;
    *(uint8_t*)0x7fff001fefb1 = t207;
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

    // 0x14041b8eb: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1421da0ff: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1421da110: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1424420f2: push rbp
    *(uint8_t*)0x7fff001fee37 = t180;
    *(uint8_t*)0x7fff001fee36 = t181;
    *(uint8_t*)0x7fff001fee35 = t182;
    *(uint8_t*)0x7fff001fee34 = t183;
    *(uint8_t*)0x7fff001fee33 = t184;
    *(uint8_t*)0x7fff001fee32 = t185;
    *(uint8_t*)0x7fff001fee31 = t186;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14244211c: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x4efdc5fb0a55e257;

    // 0x14244212f: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x4efdc5fb0a55e258;

    // 0x142442135: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2834;

    // 0x142442141: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xf0;
    *(uint64_t*)0x7fff001fed68 = v2847;

    // 0x142442152: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v2862;

    // 0x14244217c: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x214460050afa40a0;

    // 0x142442182: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v2936;

    // 0x14244218e: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v2949;

    // 0x142442210: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3088;

    // 0x142442225: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v2972;

    // 0x14244224e: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0xe1;
    *(uint8_t*)0x7fff001fecfe = 0x1;
    *(uint8_t*)0x7fff001fecfd = 0x44;
    *(uint8_t*)0x7fff001fecfc = 0x3;
    *(uint8_t*)0x7fff001fecfb = 0xe2;
    *(uint8_t*)0x7fff001fecfa = 0x45;
    *(uint8_t*)0x7fff001fecf9 = 0xa7;
    *(uint64_t*)0x7fff001fecf8 = v3068;

    // 0x142442265: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3197;

    // 0x1424422ab: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x22d948dc33162fa8;

    // 0x1424422b1: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3299;

    // 0x142442323: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v3314;

    // 0x14244235c: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v3414;

    // 0x1424423c2: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3633;

    // 0x1424423d4: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v3662;

    // 0x142442405: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t208;
    *(uint8_t*)0x7fff001fece6 = t209;
    *(uint8_t*)0x7fff001fece5 = t210;
    *(uint8_t*)0x7fff001fece4 = t211;
    *(uint8_t*)0x7fff001fece3 = t212;
    *(uint8_t*)0x7fff001fece2 = t213;
    *(uint8_t*)0x7fff001fece1 = t214;
    *(uint64_t*)0x7fff001fece0 = v3710;

    // 0x142442410: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0xda;
    *(uint8_t*)0x7fff001fed86 = 0x36;
    *(uint8_t*)0x7fff001fed85 = 0xe;
    *(uint8_t*)0x7fff001fed84 = 0x82;
    *(uint8_t*)0x7fff001fed83 = 0xd3;
    *(uint8_t*)0x7fff001fed82 = 0x13;
    *(uint8_t*)0x7fff001fed81 = 0x8d;
    *(uint64_t*)0x7fff001fed80 = v3725;

    // 0x14244241c: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t215;
    *(uint8_t*)0x7fff001fedde = t216;
    *(uint8_t*)0x7fff001feddd = t217;
    *(uint8_t*)0x7fff001feddc = t218;
    *(uint8_t*)0x7fff001feddb = t219;
    *(uint8_t*)0x7fff001fedda = t220;
    *(uint8_t*)0x7fff001fedd9 = t221;
    *(uint64_t*)0x7fff001fedd8 = v3738;

    // 0x142442425: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t222;
    *(uint8_t*)0x7fff001fedc6 = t223;
    *(uint8_t*)0x7fff001fedc5 = t224;
    *(uint8_t*)0x7fff001fedc4 = t225;
    *(uint8_t*)0x7fff001fedc3 = t226;
    *(uint8_t*)0x7fff001fedc2 = t227;
    *(uint8_t*)0x7fff001fedc1 = t228;
    *(uint64_t*)0x7fff001fedc0 = v3751;

    // 0x14244242e: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t229;
    *(uint8_t*)0x7fff001fedbe = t230;
    *(uint8_t*)0x7fff001fedbd = t231;
    *(uint8_t*)0x7fff001fedbc = t232;
    *(uint8_t*)0x7fff001fedbb = t233;
    *(uint8_t*)0x7fff001fedba = t234;
    *(uint8_t*)0x7fff001fedb9 = t235;
    *(uint64_t*)0x7fff001fedb8 = v3764;

    // 0x14244243a: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t236;
    *(uint8_t*)0x7fff001fed9e = t237;
    *(uint8_t*)0x7fff001fed9d = t238;
    *(uint8_t*)0x7fff001fed9c = t239;
    *(uint8_t*)0x7fff001fed9b = t240;
    *(uint8_t*)0x7fff001fed9a = t241;
    *(uint8_t*)0x7fff001fed99 = t242;
    *(uint64_t*)0x7fff001fed98 = v3777;

    // 0x142442451: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t243;
    *(uint8_t*)0x7fff001fed96 = t244;
    *(uint8_t*)0x7fff001fed95 = t245;
    *(uint8_t*)0x7fff001fed94 = t246;
    *(uint8_t*)0x7fff001fed93 = t247;
    *(uint8_t*)0x7fff001fed92 = t248;
    *(uint8_t*)0x7fff001fed91 = t249;
    *(uint64_t*)0x7fff001fed90 = v3792;

    // 0x142442460: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t250;
    *(uint8_t*)0x7fff001fedce = t251;
    *(uint8_t*)0x7fff001fedcd = t252;
    *(uint8_t*)0x7fff001fedcc = t253;
    *(uint8_t*)0x7fff001fedcb = t254;
    *(uint8_t*)0x7fff001fedca = t255;
    *(uint8_t*)0x7fff001fedc9 = t256;
    *(uint64_t*)0x7fff001fedc8 = v3805;

    // 0x142442474: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t257;
    *(uint8_t*)0x7fff001fed66 = t258;
    *(uint8_t*)0x7fff001fed65 = t259;
    *(uint8_t*)0x7fff001fed64 = t260;
    *(uint8_t*)0x7fff001fed63 = t261;
    *(uint8_t*)0x7fff001fed62 = t262;
    *(uint8_t*)0x7fff001fed61 = t263;
    *(uint64_t*)0x7fff001fed60 = v3820;

    // 0x142442512: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3968;

    // 0x142442529: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v3859;

    // 0x14244255f: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4061;

    // 0x142442573: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0xc8;
    *(uint8_t*)0x7fff001fed0e = 0xa5;
    *(uint8_t*)0x7fff001fed0d = 0x5f;
    *(uint8_t*)0x7fff001fed0c = 0x3;
    *(uint8_t*)0x7fff001fed0b = 0xdb;
    *(uint8_t*)0x7fff001fed0a = 0xfd;
    *(uint8_t*)0x7fff001fed09 = 0xc1;
    *(uint64_t*)0x7fff001fed08 = v4083;

    // 0x142442587: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4103;

    // 0x14244258e: mov qword ptr [rbp - 0x148], r14
    *(uint8_t*)0x7fff001fecef = t264;
    *(uint8_t*)0x7fff001fecee = t265;
    *(uint8_t*)0x7fff001feced = t266;
    *(uint8_t*)0x7fff001fecec = t267;
    *(uint8_t*)0x7fff001feceb = t268;
    *(uint8_t*)0x7fff001fecea = t269;
    *(uint8_t*)0x7fff001fece9 = t270;
    *(uint64_t*)0x7fff001fece8 = v4122;

    // 0x1424425fd: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4246;

    // 0x142442629: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x1;
    *(uint8_t*)0x7fff001fee13 = 0x40;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x3d;
    *(uint64_t*)0x7fff001fee10 = v3790;

    // 0x14244263b: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x1;
    *(uint8_t*)0x7fff001fed46 = 0x9e;
    *(uint8_t*)0x7fff001fed45 = 0xe5;
    *(uint8_t*)0x7fff001fed44 = 0xcc;
    *(uint8_t*)0x7fff001fed43 = 0xc2;
    *(uint8_t*)0x7fff001fed42 = 0x4b;
    *(uint8_t*)0x7fff001fed41 = 0x75;
    *(uint64_t*)0x7fff001fed40 = v4340;

    // 0x142442665: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v4268;

    // 0x14244267d: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = 0xde;
    *(uint8_t*)0x7fff001fed26 = 0xbf;
    *(uint8_t*)0x7fff001fed25 = 0xef;
    *(uint8_t*)0x7fff001fed24 = 0x5f;
    *(uint8_t*)0x7fff001fed23 = 0xc8;
    *(uint8_t*)0x7fff001fed22 = 0xf9;
    *(uint8_t*)0x7fff001fed21 = 0x9c;
    *(uint64_t*)0x7fff001fed20 = v4439;

    // 0x1424426d7: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0xe9;
    *(uint8_t*)0x7fff001fed8e = 0xb3;
    *(uint8_t*)0x7fff001fed8d = 0xa6;
    *(uint8_t*)0x7fff001fed8c = 0xca;
    *(uint8_t*)0x7fff001fed8b = 0x3f;
    *(uint8_t*)0x7fff001fed8a = 0x7f;
    *(uint8_t*)0x7fff001fed89 = 0x7;
    *(uint64_t*)0x7fff001fed88 = v4467;

    // 0x1424426ff: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0xe3;
    *(uint8_t*)0x7fff001fed36 = 0x2b;
    *(uint8_t*)0x7fff001fed35 = 0x2b;
    *(uint8_t*)0x7fff001fed34 = 0x6c;
    *(uint8_t*)0x7fff001fed33 = 0x38;
    *(uint8_t*)0x7fff001fed32 = 0xb8;
    *(uint8_t*)0x7fff001fed31 = 0x12;
    *(uint64_t*)0x7fff001fed30 = v4599;

    // 0x142442718: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xee;
    *(uint64_t*)0x7fff001fed28 = v2673;

    // 0x1424427dc: cmp r10, r15
    *(bytes<0>*)<sym> = v4673;

    // 0x1424427e2: cmp rcx, r15
    *(bytes<0>*)<sym> = v4841;

    // 0x1424427f4: cmp r14, rbx
    *(bytes<0>*)<sym> = v4859;

    // 0x1424427fc: cmp r14, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x14244280e: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x2e;
    *(uint8_t*)0x7fff001fecf6 = 0xd8;
    *(uint8_t*)0x7fff001fecf5 = 0x22;
    *(uint8_t*)0x7fff001fecf4 = 0xd5;
    *(uint8_t*)0x7fff001fecf3 = 0xd1;
    *(uint8_t*)0x7fff001fecf2 = 0xcf;
    *(uint8_t*)0x7fff001fecf1 = 0x33;
    *(uint64_t*)0x7fff001fecf0 = v4983;

    // 0x142442866: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x2e;
    *(uint8_t*)0x7fff001fed3e = 0xd8;
    *(uint8_t*)0x7fff001fed3d = 0x22;
    *(uint8_t*)0x7fff001fed3c = 0xd5;
    *(uint8_t*)0x7fff001fed3b = 0xd1;
    *(uint8_t*)0x7fff001fed3a = 0xcf;
    *(uint8_t*)0x7fff001fed39 = 0x33;
    *(uint64_t*)0x7fff001fed38 = v5083;

    // 0x14244296a: cmp rdx, rax
    *(bytes<0>*)<sym> = t271;

    // 0x142442997: and edi, r8d
    *(bytes<0>*)<sym> = t272;

    // 0x14244299a: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = t273;
    *(uint8_t*)0x7fff001fee2e = t274;
    *(uint8_t*)0x7fff001fee2d = t275;
    *(uint8_t*)0x7fff001fee2c = t276;
    *(uint8_t*)0x7fff001fee2b = t277;
    *(uint8_t*)0x7fff001fee2a = t278;
    *(uint8_t*)0x7fff001fee29 = t279;
    *(uint64_t*)0x7fff001fee28 = v5447;

    // 0x1424429a8: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x5b;
    *(uint8_t*)0x7fff001fedfe = 0x71;
    *(uint8_t*)0x7fff001fedfd = 0xe7;
    *(uint8_t*)0x7fff001fedfc = 0x22;
    *(uint8_t*)0x7fff001fedfb = 0x80;
    *(uint8_t*)0x7fff001fedfa = 0x8e;
    *(uint8_t*)0x7fff001fedf9 = 0xd0;
    *(uint64_t*)0x7fff001fedf8 = v5476;

    // 0x142442a12: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5576;

    // 0x142442a4e: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5642;

    // 0x142442a60: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x3d;
    *(uint8_t*)0x7fff001fede6 = 0x34;
    *(uint8_t*)0x7fff001fede5 = 0xa8;
    *(uint8_t*)0x7fff001fede4 = 0xda;
    *(uint8_t*)0x7fff001fede3 = 0x71;
    *(uint8_t*)0x7fff001fede2 = 0xa8;
    *(uint8_t*)0x7fff001fede1 = 0xc5;
    *(uint64_t*)0x7fff001fede0 = v5671;

    // 0x142442acd: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0xde;
    *(uint8_t*)0x7fff001fedae = 0xbf;
    *(uint8_t*)0x7fff001fedad = 0xc2;
    *(uint8_t*)0x7fff001fedac = 0xc1;
    *(uint8_t*)0x7fff001fedab = 0xd1;
    *(uint8_t*)0x7fff001fedaa = 0x55;
    *(uint8_t*)0x7fff001feda9 = 0x7f;
    *(uint64_t*)0x7fff001feda8 = v5802;

    // 0x142442ae9: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5846;

    // 0x142442b37: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t280;
    *(uint8_t*)0x7fff001fee26 = t281;
    *(uint8_t*)0x7fff001fee25 = t282;
    *(uint8_t*)0x7fff001fee24 = t283;
    *(uint8_t*)0x7fff001fee23 = t284;
    *(uint8_t*)0x7fff001fee22 = t285;
    *(uint8_t*)0x7fff001fee21 = t286;
    *(uint64_t*)0x7fff001fee20 = v5949;

    // 0x142442b4f: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = t287;
    *(uint8_t*)0x7fff001fedde = t288;
    *(uint8_t*)0x7fff001feddd = t289;
    *(uint8_t*)0x7fff001feddc = t290;
    *(uint8_t*)0x7fff001feddb = t291;
    *(uint8_t*)0x7fff001fedda = t292;
    *(uint8_t*)0x7fff001fedd9 = t293;
    *(uint64_t*)0x7fff001fedd8 = v5982;

    // 0x142442b69: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = t294;
    *(uint8_t*)0x7fff001fedd6 = t295;
    *(uint8_t*)0x7fff001fedd5 = t296;
    *(uint8_t*)0x7fff001fedd4 = t297;
    *(uint8_t*)0x7fff001fedd3 = t298;
    *(uint8_t*)0x7fff001fedd2 = t299;
    *(uint8_t*)0x7fff001fedd1 = t300;
    *(uint64_t*)0x7fff001fedd0 = v6008;

    // 0x142442bc1: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5561;

    // 0x142442bea: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6118;

    // 0x142442c14: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x38;
    *(uint8_t*)0x7fff001feda6 = 0x9d;
    *(uint8_t*)0x7fff001feda5 = 0x97;
    *(uint8_t*)0x7fff001feda4 = 0x76;
    *(uint8_t*)0x7fff001feda3 = 0xc4;
    *(uint8_t*)0x7fff001feda2 = 0xce;
    *(uint8_t*)0x7fff001feda1 = 0x11;
    *(uint64_t*)0x7fff001feda0 = v6261;

    // 0x142442c2c: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6289;

    // 0x142442c3a: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v6313;

    // 0x142442c98: cmp eax, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142442ca1: cmp r15d, eax
    *(bytes<0>*)<sym> = 0xc0000001;

    // 0x142442cb9: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6480;

    // 0x142442cd9: mov qword ptr [rax + r15], r13
    *(uint8_t*)0x7fff001ff00f = 0x2e;
    *(uint8_t*)0x7fff001ff00e = 0xd8;
    *(uint8_t*)0x7fff001ff00d = 0x22;
    *(uint8_t*)0x7fff001ff00c = 0xd5;
    *(uint8_t*)0x7fff001ff00b = 0xd1;
    *(uint8_t*)0x7fff001ff00a = 0xcf;
    *(uint8_t*)0x7fff001ff009 = 0x33;
    *(uint64_t*)0x7fff001ff008 = v6499;

    // 0x142442cff: test r8d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142442d0b: cmp r15d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142442d15: cmp r11d, r15d
    *(bytes<0>*)<sym> = 0xfffc0001;

    // 0x142442d23: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t301;
    *(uint8_t*)0x7fff001fee46 = t302;
    *(uint8_t*)0x7fff001fee45 = t303;
    *(uint8_t*)0x7fff001fee44 = t304;
    *(uint8_t*)0x7fff001fee43 = t305;
    *(uint8_t*)0x7fff001fee42 = t306;
    *(uint8_t*)0x7fff001fee41 = t307;
    *(uint64_t*)0x7fff001fee40 = v6618;

    // 0x142442d27: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t308;
    *(uint8_t*)0x7fff001fee4e = t309;
    *(uint8_t*)0x7fff001fee4d = t310;
    *(uint8_t*)0x7fff001fee4c = t311;
    *(uint8_t*)0x7fff001fee4b = t312;
    *(uint8_t*)0x7fff001fee4a = t313;
    *(uint8_t*)0x7fff001fee49 = t314;
    *(uint64_t*)0x7fff001fee48 = v6120;

    // 0x142442d2c: mov qword ptr [r12 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t315;
    *(uint8_t*)0x7fff001fee76 = t316;
    *(uint8_t*)0x7fff001fee75 = t317;
    *(uint8_t*)0x7fff001fee74 = t318;
    *(uint8_t*)0x7fff001fee73 = t319;
    *(uint8_t*)0x7fff001fee72 = t320;
    *(uint8_t*)0x7fff001fee71 = t321;
    *(uint64_t*)0x7fff001fee70 = v6231;

    // 0x142442d35: mov qword ptr [r12 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v6653;

    // 0x142442d3d: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t322;
    *(uint8_t*)0x7fff001feece = t323;
    *(uint8_t*)0x7fff001feecd = t324;
    *(uint8_t*)0x7fff001feecc = t325;
    *(uint8_t*)0x7fff001feecb = t326;
    *(uint8_t*)0x7fff001feeca = t327;
    *(uint8_t*)0x7fff001feec9 = t328;
    *(uint64_t*)0x7fff001feec8 = v6394;

    // 0x142442d4a: test esi, 0x3ffc0001
    *(bytes<0>*)<sym> = 0x3ffc0001;

    // 0x142442db5: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t329;
    *(uint8_t*)0x7fff001fef2e = t330;
    *(uint8_t*)0x7fff001fef2d = t331;
    *(uint8_t*)0x7fff001fef2c = t332;
    *(uint8_t*)0x7fff001fef2b = t333;
    *(uint8_t*)0x7fff001fef2a = t334;
    *(uint8_t*)0x7fff001fef29 = t335;
    *(uint64_t*)0x7fff001fef28 = v6831;

    // 0x142442e40: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0xce;
    *(uint8_t*)0x7fff001fedc6 = 0xf8;
    *(uint8_t*)0x7fff001fedc5 = 0x72;
    *(uint8_t*)0x7fff001fedc4 = 0x97;
    *(uint8_t*)0x7fff001fedc3 = 0x8f;
    *(uint8_t*)0x7fff001fedc2 = 0x1;
    *(uint8_t*)0x7fff001fedc1 = 0x19;
    *(uint64_t*)0x7fff001fedc0 = v6945;

    // 0x142442e59: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x6e;
    *(uint8_t*)0x7fff001fed9e = 0x53;
    *(uint8_t*)0x7fff001fed9d = 0x57;
    *(uint8_t*)0x7fff001fed9c = 0x24;
    *(uint8_t*)0x7fff001fed9b = 0x55;
    *(uint8_t*)0x7fff001fed9a = 0xb6;
    *(uint8_t*)0x7fff001fed99 = 0xa7;
    *(uint64_t*)0x7fff001fed98 = v6974;

    // 0x142442e7f: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7005;

    // 0x142442e91: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7022;

    // 0x142442e9c: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7037;

    // 0x142442f32: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t336;
    *(uint8_t*)0x7fff001fef36 = t337;
    *(uint8_t*)0x7fff001fef35 = t338;
    *(uint8_t*)0x7fff001fef34 = t339;
    *(uint8_t*)0x7fff001fef33 = t340;
    *(uint8_t*)0x7fff001fef32 = t341;
    *(uint8_t*)0x7fff001fef31 = t342;
    *(uint64_t*)0x7fff001fef30 = v7216;

    // 0x142442f41: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t343;
    *(uint8_t*)0x7fff001fef3e = t344;
    *(uint8_t*)0x7fff001fef3d = t345;
    *(uint8_t*)0x7fff001fef3c = t346;
    *(uint8_t*)0x7fff001fef3b = t347;
    *(uint8_t*)0x7fff001fef3a = t348;
    *(uint8_t*)0x7fff001fef39 = t349;
    *(uint64_t*)0x7fff001fef38 = v7235;

    // 0x142442f5c: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t350;
    *(uint8_t*)0x7fff001fef96 = t351;
    *(uint8_t*)0x7fff001fef95 = t352;
    *(uint8_t*)0x7fff001fef94 = t353;
    *(uint8_t*)0x7fff001fef93 = t354;
    *(uint8_t*)0x7fff001fef92 = t355;
    *(uint8_t*)0x7fff001fef91 = t356;
    *(uint64_t*)0x7fff001fef90 = v7254;

    // 0x142442fbc: mov qword ptr [r12 + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t357;
    *(uint8_t*)0x7fff001fefb6 = t358;
    *(uint8_t*)0x7fff001fefb5 = t359;
    *(uint8_t*)0x7fff001fefb4 = t360;
    *(uint8_t*)0x7fff001fefb3 = t361;
    *(uint8_t*)0x7fff001fefb2 = t362;
    *(uint8_t*)0x7fff001fefb1 = t363;
    *(uint64_t*)0x7fff001fefb0 = v7368;

    // 0x142442ff0: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x48;
    *(uint8_t*)0x7fff001fefde = 0x5d;
    *(uint8_t*)0x7fff001fefdd = 0x87;
    *(uint8_t*)0x7fff001fefdc = 0x8f;
    *(uint8_t*)0x7fff001fefdb = 0x83;
    *(uint8_t*)0x7fff001fefda = 0x61;
    *(uint8_t*)0x7fff001fefd9 = 0xa6;
    *(uint64_t*)0x7fff001fefd8 = v7421;

    // 0x142443020: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x40;
    *(uint8_t*)0x7fff001fefe2 = 0x47;
    *(uint8_t*)0x7fff001fefe1 = 0xf9;
    *(uint64_t*)0x7fff001fefe0 = v7472;

    // 0x14244304e: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0x28;
    *(uint8_t*)0x7fff001fefee = 0x52;
    *(uint8_t*)0x7fff001fefed = 0x75;
    *(uint8_t*)0x7fff001fefec = 0x33;
    *(uint8_t*)0x7fff001fefeb = 0xb7;
    *(uint8_t*)0x7fff001fefea = 0xc7;
    *(uint8_t*)0x7fff001fefe9 = 0x8d;
    *(uint64_t*)0x7fff001fefe8 = v7515;

    // 0x14244309c: mov qword ptr [r12 + 0x1b0], rcx
    *(uint8_t*)0x7fff001feff7 = 0xb1;
    *(uint8_t*)0x7fff001feff6 = 0xfe;
    *(uint8_t*)0x7fff001feff5 = 0xb8;
    *(uint8_t*)0x7fff001feff4 = 0xa4;
    *(uint8_t*)0x7fff001feff3 = 0x35;
    *(uint8_t*)0x7fff001feff2 = 0xf6;
    *(uint8_t*)0x7fff001feff1 = 0xec;
    *(uint64_t*)0x7fff001feff0 = v7600;

    // 0x14040e038: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xe0;
    *(uint64_t*)0x7fff001fee38 = 0x14040e03d;

    // 0x14040e045: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0xe0;
    *(uint64_t*)0x7fff001feff8 = 0x14040e049;

    // 0x2ed822d5d1cf330c: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t364;
    *(uint8_t*)0x2ed822d5d1cf330c = t364;

    // 0x2ed822d5d1cf330e: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t365;
    *(uint8_t*)0x2ed822d5d1cf330c = t365;

    // 0x2ed822d5d1cf3310: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t366;
    *(uint8_t*)0x2ed822d5d1cf330c = t366;

    // 0x2ed822d5d1cf3312: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t367;
    *(uint8_t*)0x2ed822d5d1cf330c = t367;

    // 0x2ed822d5d1cf3314: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t368;
    *(uint8_t*)0x2ed822d5d1cf330c = t368;

    // 0x2ed822d5d1cf3316: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t369;
    *(uint8_t*)0x2ed822d5d1cf330c = t369;

    // 0x2ed822d5d1cf3318: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t370;
    *(uint8_t*)0x2ed822d5d1cf330c = t370;

    // 0x2ed822d5d1cf331a: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t371;
    *(uint8_t*)0x2ed822d5d1cf330c = t371;

    // 0x2ed822d5d1cf331c: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t372;
    *(uint8_t*)0x2ed822d5d1cf330c = t372;

    // 0x2ed822d5d1cf331e: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t373;
    *(uint8_t*)0x2ed822d5d1cf330c = t373;

    // 0x2ed822d5d1cf3320: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t374;
    *(uint8_t*)0x2ed822d5d1cf330c = t374;

    // 0x2ed822d5d1cf3322: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t375;
    *(uint8_t*)0x2ed822d5d1cf330c = t375;

    // 0x2ed822d5d1cf3324: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t376;
    *(uint8_t*)0x2ed822d5d1cf330c = t376;

    // 0x2ed822d5d1cf3326: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t377;
    *(uint8_t*)0x2ed822d5d1cf330c = t377;

    // 0x2ed822d5d1cf3328: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t378;
    *(uint8_t*)0x2ed822d5d1cf330c = t378;

    // 0x2ed822d5d1cf332a: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t379;
    *(uint8_t*)0x2ed822d5d1cf330c = t379;

    // 0x2ed822d5d1cf332c: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t380;
    *(uint8_t*)0x2ed822d5d1cf330c = t380;

    // 0x2ed822d5d1cf332e: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t381;
    *(uint8_t*)0x2ed822d5d1cf330c = t381;

    // 0x2ed822d5d1cf3330: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t382;
    *(uint8_t*)0x2ed822d5d1cf330c = t382;

    // 0x2ed822d5d1cf3332: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t383;
    *(uint8_t*)0x2ed822d5d1cf330c = t383;

    // 0x2ed822d5d1cf3334: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t384;
    *(uint8_t*)0x2ed822d5d1cf330c = t384;

    // 0x2ed822d5d1cf3336: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t385;
    *(uint8_t*)0x2ed822d5d1cf330c = t385;

    // 0x2ed822d5d1cf3338: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t386;
    *(uint8_t*)0x2ed822d5d1cf330c = t386;

    // 0x2ed822d5d1cf333a: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t387;
    *(uint8_t*)0x2ed822d5d1cf330c = t387;

    // 0x2ed822d5d1cf333c: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t388;
    *(uint8_t*)0x2ed822d5d1cf330c = t388;

    // 0x2ed822d5d1cf333e: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t389;
    *(uint8_t*)0x2ed822d5d1cf330c = t389;

    // 0x2ed822d5d1cf3340: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t390;
    *(uint8_t*)0x2ed822d5d1cf330c = t390;

    // 0x2ed822d5d1cf3342: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t391;
    *(uint8_t*)0x2ed822d5d1cf330c = t391;

    // 0x2ed822d5d1cf3344: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t392;
    *(uint8_t*)0x2ed822d5d1cf330c = t392;

    // 0x2ed822d5d1cf3346: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t393;
    *(uint8_t*)0x2ed822d5d1cf330c = t393;

    // 0x2ed822d5d1cf3348: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t394;
    *(uint8_t*)0x2ed822d5d1cf330c = t394;

    // 0x2ed822d5d1cf334a: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t395;
    *(uint8_t*)0x2ed822d5d1cf330c = t395;

    // 0x2ed822d5d1cf334c: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t396;
    *(uint8_t*)0x2ed822d5d1cf330c = t396;

    // 0x2ed822d5d1cf334e: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t397;
    *(uint8_t*)0x2ed822d5d1cf330c = t397;

    // 0x2ed822d5d1cf3350: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t398;
    *(uint8_t*)0x2ed822d5d1cf330c = t398;

    // 0x2ed822d5d1cf3352: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t399;
    *(uint8_t*)0x2ed822d5d1cf330c = t399;

    // 0x2ed822d5d1cf3354: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t400;
    *(uint8_t*)0x2ed822d5d1cf330c = t400;

    // 0x2ed822d5d1cf3356: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t401;
    *(uint8_t*)0x2ed822d5d1cf330c = t401;

    // 0x2ed822d5d1cf3358: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t402;
    *(uint8_t*)0x2ed822d5d1cf330c = t402;

    // 0x2ed822d5d1cf335a: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t403;
    *(uint8_t*)0x2ed822d5d1cf330c = t403;

    // 0x2ed822d5d1cf335c: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t404;
    *(uint8_t*)0x2ed822d5d1cf330c = t404;

    // 0x2ed822d5d1cf335e: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t405;
    *(uint8_t*)0x2ed822d5d1cf330c = t405;

    // 0x2ed822d5d1cf3360: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = t406;
    *(uint8_t*)0x2ed822d5d1cf330c = t406;
```
