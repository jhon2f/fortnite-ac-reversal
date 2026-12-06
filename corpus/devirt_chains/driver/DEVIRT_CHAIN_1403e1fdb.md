# Devirtualized pseudocode — chain driver_1403e1fdb

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e1fdb` |
| seed | `0x770e53e940487413` |
| insns_emulated | `3910` |
| expected_insns | `1330` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25974` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1289 |
| raw mem_writes | 6373 |
| stmts after lifting | 2784 |
| constant-only writes before fold | 1762 |
| constant-only writes after fold  | 1762 |
| byte-stores coalesced | 138 |
| stmts killed by DCE | 1070 |
| CSE duplicate RHS avoided | 80 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.74 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25976
```

## CSE common sub-expressions

```
    t1 = (v6243 ^ v6239)
    t2 = (v6245 * v6239)
    t3 = (v6256 >> 0x3c)
    t4 = (v6265 >> 0x20)
    t5 = (v6267 >> (zext<64>(extract<7:0>(v6258)) & 0x3f))
    t6 = (v6274 ^ v6252)
    t7 = (v6303 * v6239)
    t8 = (v6316 ^ v6314)
    t9 = (v6318 * v6314)
   t10 = (v6329 >> 0x3c)
   t11 = (v6338 >> 0x20)
   t12 = (v6340 >> (zext<64>(extract<7:0>(v6331)) & 0x3f))
   t13 = (v6347 ^ v6325)
   t14 = (v6354 * v6314)
   t15 = (v6310 ^ v6361)
   t16 = (v6374 ^ v6372)
   t17 = (v6378 * v6372)
   t18 = (v6389 >> 0x3c)
   t19 = (v6398 >> 0x20)
   t20 = (v6400 >> (zext<64>(extract<7:0>(v6391)) & 0x3f))
   t21 = (v6414 ^ v6365)
   t22 = (v6407 ^ v6385)
   t23 = (v6423 * v6372)
   t24 = (v6430 ^ v6361)
   t25 = (v6441 ^ v6434)
   t26 = (v6443 | v6416)
   t27 = concat(0x0, ((v6554 == 1) ? 0x1 : 0x0))
   t28 = (v6560 ^ v6558)
   t29 = (v6562 * v6558)
   t30 = (v6573 >> 0x3c)
   t31 = (v6582 >> 0x20)
   t32 = (v6584 >> (zext<64>(extract<7:0>(v6575)) & 0x3f))
   t33 = (v6591 ^ v6569)
   t34 = (v6605 * v6558)
   t35 = (v6612 ^ v6361)
   t36 = concat(0x0, ((v6638 == 1) ? 0x1 : 0x0))
   t37 = (v6646 ^ v6644)
   t38 = (v6648 * v6644)
   t39 = (v6659 >> 0x3c)
   t40 = (v6668 >> 0x20)
   t41 = (v6670 >> (zext<64>(extract<7:0>(v6661)) & 0x3f))
   t42 = (v6677 ^ v6655)
   t43 = (v6706 * v6644)
   t44 = (v6713 ^ v6361)
   t45 = (v6717 - v6450)
   t46 = (v6754 ^ v6750)
   t47 = (v6756 * v6750)
   t48 = (v6767 >> 0x3c)
   t49 = (v6776 >> 0x20)
   t50 = (v6778 >> (zext<64>(extract<7:0>(v6769)) & 0x3f))
   t51 = (v6792 + v6740)
   t52 = (v6785 ^ v6763)
   t53 = (v6802 * v6750)
   t54 = (v6815 ^ v6813)
   t55 = (v6817 * v6813)
   t56 = (v6828 >> 0x3c)
   t57 = (v6837 >> 0x20)
   t58 = (v6839 >> (zext<64>(extract<7:0>(v6830)) & 0x3f))
   t59 = (v6846 ^ v6824)
   t60 = (v6853 * v6813)
   t61 = (v6860 ^ v6809)
   t62 = (v6873 ^ v6871)
   t63 = (v6875 * v6871)
   t64 = (v6886 >> 0x3c)
   t65 = (v6895 >> 0x20)
   t66 = (v6897 >> (zext<64>(extract<7:0>(v6888)) & 0x3f))
   t67 = (v6911 ^ v6864)
   t68 = (v6904 ^ v6882)
   t69 = (v6920 * v6871)
   t70 = (v6927 ^ v6809)
   t71 = (v6938 ^ v6931)
   t72 = (v6940 | v6913)
   t73 = (v6956 ^ v6954)
   t74 = (v6958 * v6954)
   t75 = (v6969 >> 0x3c)
   t76 = (v6978 >> 0x20)
   t77 = (v6980 >> (zext<64>(extract<7:0>(v6971)) & 0x3f))
   t78 = (v6987 ^ v6965)
   t79 = (v6994 * v6954)
   t80 = (v7001 ^ v6809)
   t81 = (v7012 ^ v7005)
   t82 = (v7014 | v6947)
   t83 = concat(0x0, ((v7103 == 1) ? 0x1 : 0x0))
   t84 = (v7143 ^ v7141)
   t85 = (v7145 * v7141)
   t86 = (v7156 >> 0x3c)
   t87 = (v7165 >> 0x20)
   t88 = (v7167 >> (zext<64>(extract<7:0>(v7158)) & 0x3f))
   t89 = (v7174 ^ v7152)
   t90 = (v7216 * v7141)
   t91 = (v7223 ^ v6809)
   t92 = (v7227 - v6450)
   t93 = (v7285 + v7277)
   t94 = zext<?>(v8087)
   t95 = zext<?>(v8095)
   t96 = (v8112 - v8110)
   t97 = zext<?>(v8202)
   t98 = zext<?>(v8205)
   t99 = zext<?>(v8213)
  t100 = (v8237 >> 0x1d)
  t101 = zext<?>(v8246)
  t102 = zext<?>(v8249)
  t103 = zext<?>(v8257)
  t104 = zext<?>(v8260)
  t105 = concat(0x0, (((~(v8294) & ~(v8298)) == 1) ? 0x1 : 0x0))
  t106 = zext<?>(v8312)
  t107 = zext<?>(v8328)
  t108 = zext<?>(v8337)
  t109 = (v8329 << 0x1d)
  t110 = (v8366 >> 0x3a)
  t111 = concat(0x0, extract<7:0>(v8368))
  t112 = concat(extract<63:8>(v8250), 0x0)
  t113 = concat(0x0, (((~(v8427) & ~(v8431)) == 1) ? 0x1 : 0x0))
  t114 = zext<?>(v8491)
  t115 = zext<?>(v8500)
  t116 = concat(extract<63:8>(v8501), ((v8514 == 1) ? 0x1 : 0x0))
  t117 = concat(0x0, ((((~(v8294) & ~(v8298)) == 1) ? 0x1 : 0x0) & ((v8514 == 1) ? 0x1 : 0x0)))
  t118 = concat(0x0, (((((~(v8294) & ~(v8298)) == 1) ? 0x1 : 0x0) & ((v8514 == 1) ? 0x1 : 0x0)) | (((~(v8427) & ~(v8431)) == 1) ? 0x1 : 0x0)))
  t119 = concat(0x0, ((((((~(v8294) & ~(v8298)) == 1) ? 0x1 : 0x0) & ((v8514 == 1) ? 0x1 : 0x0)) | (((~(v8427) & ~(v8431)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8368)))
  t120 = concat(0x0, (extract<7:0>(v8368) - ((((((~(v8294) & ~(v8298)) == 1) ? 0x1 : 0x0) & ((v8514 == 1) ? 0x1 : 0x0)) | (((~(v8427) & ~(v8431)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8368))))
  t121 = (v8564 & v8352)
  t122 = zext<?>(v8574)
  t123 = (v8575 << 0x3a)
  t124 = (v8566 | v8577)
  t125 = (v8591 - v8584)
  t126 = (v8701 - v8584)
  t127 = (v8910 + v7227)
  t128 = (v8912 + v8958)
  t129 = (v9813 * v9811)
  t130 = (v9819 >> 0x20)
  t131 = (v9828 >> 0x3c)
  t132 = (v9821 >> (zext<64>(extract<7:0>(v9830)) & 0x3f))
  t133 = (v9837 ^ v9815)
  t134 = (v9846 * v9811)
  t135 = (v9853 ^ v9807)
  t136 = (v9878 * v9857)
  t137 = -(v9880)
  t138 = (v9896 * v9857)
  t139 = (v9902 ^ v9807)
  t140 = (v9904 ^ v9898)
  t141 = (v9918 * v9857)
  t142 = (v9924 - v9920)
  t143 = extract<63:56>(v2048)
  t144 = extract<55:48>(v2048)
  t145 = extract<47:40>(v2048)
  t146 = extract<39:32>(v2048)
  t147 = extract<31:24>(v2048)
  t148 = extract<23:16>(v2048)
  t149 = extract<15:8>(v2048)
  t150 = extract<63:56>(v2050)
  t151 = extract<55:48>(v2050)
  t152 = extract<47:40>(v2050)
  t153 = extract<39:32>(v2050)
  t154 = extract<31:24>(v2050)
  t155 = extract<23:16>(v2050)
  t156 = extract<15:8>(v2050)
  t157 = extract<63:56>(v2054)
  t158 = extract<55:48>(v2054)
  t159 = extract<47:40>(v2054)
  t160 = extract<39:32>(v2054)
  t161 = extract<31:24>(v2054)
  t162 = extract<23:16>(v2054)
  t163 = extract<15:8>(v2054)
  t164 = extract<63:56>(v2058)
  t165 = extract<55:48>(v2058)
  t166 = extract<47:40>(v2058)
  t167 = extract<39:32>(v2058)
  t168 = extract<31:24>(v2058)
  t169 = extract<23:16>(v2058)
  t170 = extract<15:8>(v2058)
  t171 = extract<63:56>(v2056)
  t172 = extract<55:48>(v2056)
  t173 = extract<47:40>(v2056)
  t174 = extract<39:32>(v2056)
  t175 = extract<31:24>(v2056)
  t176 = extract<23:16>(v2056)
  t177 = extract<15:8>(v2056)
  t178 = extract<63:56>(v2051)
  t179 = extract<55:48>(v2051)
  t180 = extract<47:40>(v2051)
  t181 = extract<39:32>(v2051)
  t182 = extract<31:24>(v2051)
  t183 = extract<23:16>(v2051)
  t184 = extract<15:8>(v2051)
  t185 = extract<63:56>(v2053)
  t186 = extract<55:48>(v2053)
  t187 = extract<47:40>(v2053)
  t188 = extract<39:32>(v2053)
  t189 = extract<31:24>(v2053)
  t190 = extract<23:16>(v2053)
  t191 = extract<15:8>(v2053)
  t192 = extract<63:56>(v2055)
  t193 = extract<55:48>(v2055)
  t194 = extract<47:40>(v2055)
  t195 = extract<39:32>(v2055)
  t196 = extract<31:24>(v2055)
  t197 = extract<23:16>(v2055)
  t198 = extract<15:8>(v2055)
  t199 = extract<63:56>(v2057)
  t200 = extract<55:48>(v2057)
  t201 = extract<47:40>(v2057)
  t202 = extract<39:32>(v2057)
  t203 = extract<31:24>(v2057)
  t204 = extract<23:16>(v2057)
  t205 = extract<15:8>(v2057)
  t206 = extract<63:56>(v2403)
  t207 = extract<55:48>(v2403)
  t208 = extract<47:40>(v2403)
  t209 = extract<39:32>(v2403)
  t210 = extract<31:24>(v2403)
  t211 = extract<23:16>(v2403)
  t212 = extract<15:8>(v2403)
  t213 = extract<63:56>(v2059)
  t214 = extract<55:48>(v2059)
  t215 = extract<47:40>(v2059)
  t216 = extract<39:32>(v2059)
  t217 = extract<31:24>(v2059)
  t218 = extract<23:16>(v2059)
  t219 = extract<15:8>(v2059)
  t220 = extract<63:56>(v2049)
  t221 = extract<55:48>(v2049)
  t222 = extract<47:40>(v2049)
  t223 = extract<39:32>(v2049)
  t224 = extract<31:24>(v2049)
  t225 = extract<23:16>(v2049)
  t226 = extract<15:8>(v2049)
  t227 = extract<63:56>(v3074)
  t228 = extract<55:48>(v3074)
  t229 = extract<47:40>(v3074)
  t230 = extract<39:32>(v3074)
  t231 = extract<31:24>(v3074)
  t232 = extract<23:16>(v3074)
  t233 = extract<15:8>(v3074)
  t234 = extract<63:56>(v3087)
  t235 = extract<55:48>(v3087)
  t236 = extract<47:40>(v3087)
  t237 = extract<39:32>(v3087)
  t238 = extract<31:24>(v3087)
  t239 = extract<23:16>(v3087)
  t240 = extract<15:8>(v3087)
  t241 = extract<63:56>(v3100)
  t242 = extract<55:48>(v3100)
  t243 = extract<47:40>(v3100)
  t244 = extract<39:32>(v3100)
  t245 = extract<31:24>(v3100)
  t246 = extract<23:16>(v3100)
  t247 = extract<15:8>(v3100)
  t248 = extract<63:56>(v3115)
  t249 = extract<55:48>(v3115)
  t250 = extract<47:40>(v3115)
  t251 = extract<39:32>(v3115)
  t252 = extract<31:24>(v3115)
  t253 = extract<23:16>(v3115)
  t254 = extract<15:8>(v3115)
  t255 = extract<63:56>(v3141)
  t256 = extract<55:48>(v3141)
  t257 = extract<47:40>(v3141)
  t258 = extract<39:32>(v3141)
  t259 = extract<31:24>(v3141)
  t260 = extract<23:16>(v3141)
  t261 = extract<15:8>(v3141)
  t262 = extract<63:56>(v3154)
  t263 = extract<55:48>(v3154)
  t264 = extract<47:40>(v3154)
  t265 = extract<39:32>(v3154)
  t266 = extract<31:24>(v3154)
  t267 = extract<23:16>(v3154)
  t268 = extract<15:8>(v3154)
  t269 = extract<63:56>(v3167)
  t270 = extract<55:48>(v3167)
  t271 = extract<47:40>(v3167)
  t272 = extract<39:32>(v3167)
  t273 = extract<31:24>(v3167)
  t274 = extract<23:16>(v3167)
  t275 = extract<15:8>(v3167)
  t276 = (v6616 - v6623)
  t277 = extract<63:56>(v7227)
  t278 = extract<55:48>(v7227)
  t279 = extract<47:40>(v7227)
  t280 = extract<39:32>(v7227)
  t281 = extract<31:24>(v7227)
  t282 = extract<23:16>(v7227)
  t283 = extract<15:8>(v7227)
  t284 = extract<31:0>(v8085)
  t285 = extract<63:56>(v8181)
  t286 = extract<55:48>(v8181)
  t287 = extract<47:40>(v8181)
  t288 = extract<39:32>(v8181)
  t289 = extract<31:24>(v8181)
  t290 = extract<23:16>(v8181)
  t291 = extract<15:8>(v8181)
  t292 = (v8202 & 0x1fffffff)
  t293 = (v8095 & 0x1fffffff)
  t294 = extract<31:0>(v8239)
  t295 = (v8246 & 0x1fffffff)
  t296 = -(v8213)
  t297 = (v8257 & 0x1fffffff)
  t298 = -(extract<31:0>(v8300))
  t299 = (0x1fffffff & v8328)
  t300 = (v8337 - v8312)
  t301 = extract<63:56>(v8478)
  t302 = extract<55:48>(v8478)
  t303 = extract<47:40>(v8478)
  t304 = extract<39:32>(v8478)
  t305 = extract<31:24>(v8478)
  t306 = extract<23:16>(v8478)
  t307 = extract<15:8>(v8478)
  t308 = (v8260 + extract<31:0>(v8300))
  t309 = -(v8491)
  t310 = (v8500 & 0x1fffffff)
  t311 = (extract<7:0>(v8368) - ((((((~(v8294) & ~(v8298)) == 1) ? 0x1 : 0x0) & ((v8514 == 1) ? 0x1 : 0x0)) | (((~(v8427) & ~(v8431)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8368)))
  t312 = zext<?>(v8573)
  t313 = extract<63:56>(v8607)
  t314 = extract<55:48>(v8607)
  t315 = extract<47:40>(v8607)
  t316 = extract<39:32>(v8607)
  t317 = extract<31:24>(v8607)
  t318 = extract<23:16>(v8607)
  t319 = extract<15:8>(v8607)
  t320 = extract<63:56>(v8715)
  t321 = extract<55:48>(v8715)
  t322 = extract<47:40>(v8715)
  t323 = extract<39:32>(v8715)
  t324 = extract<31:24>(v8715)
  t325 = extract<23:16>(v8715)
  t326 = extract<15:8>(v8715)
  t327 = extract<63:56>(v9270)
  t328 = extract<55:48>(v9270)
  t329 = extract<47:40>(v9270)
  t330 = extract<39:32>(v9270)
  t331 = extract<31:24>(v9270)
  t332 = extract<23:16>(v9270)
  t333 = extract<15:8>(v9270)
  t334 = extract<63:56>(v9685)
  t335 = extract<55:48>(v9685)
  t336 = extract<47:40>(v9685)
  t337 = extract<39:32>(v9685)
  t338 = extract<31:24>(v9685)
  t339 = extract<23:16>(v9685)
  t340 = extract<15:8>(v9685)
  t341 = extract<63:56>(v9693)
  t342 = extract<55:48>(v9693)
  t343 = extract<47:40>(v9693)
  t344 = extract<39:32>(v9693)
  t345 = extract<31:24>(v9693)
  t346 = extract<23:16>(v9693)
  t347 = extract<15:8>(v9693)
  t348 = extract<63:56>(v9725)
  t349 = extract<55:48>(v9725)
  t350 = extract<47:40>(v9725)
  t351 = extract<39:32>(v9725)
  t352 = extract<31:24>(v9725)
  t353 = extract<23:16>(v9725)
  t354 = extract<15:8>(v9725)
  t355 = extract<7:0>(v9871)
  t356 = (0x2 * extract<7:0>(v9871))
  t357 = (0x3 * extract<7:0>(v9871))
  t358 = (0x4 * extract<7:0>(v9871))
  t359 = (0x5 * extract<7:0>(v9871))
  t360 = (0x6 * extract<7:0>(v9871))
  t361 = (0x7 * extract<7:0>(v9871))
  t362 = (0x8 * extract<7:0>(v9871))
  t363 = (0x9 * extract<7:0>(v9871))
  t364 = (0xa * extract<7:0>(v9871))
  t365 = (0xb * extract<7:0>(v9871))
  t366 = (0xc * extract<7:0>(v9871))
  t367 = (0xd * extract<7:0>(v9871))
  t368 = (0xe * extract<7:0>(v9871))
  t369 = (0xf * extract<7:0>(v9871))
  t370 = (0x10 * extract<7:0>(v9871))
  t371 = (0x11 * extract<7:0>(v9871))
  t372 = (0x12 * extract<7:0>(v9871))
  t373 = (0x13 * extract<7:0>(v9871))
  t374 = (0x14 * extract<7:0>(v9871))
  t375 = (0x15 * extract<7:0>(v9871))
  t376 = (0x16 * extract<7:0>(v9871))
  t377 = (0x17 * extract<7:0>(v9871))
  t378 = (0x18 * extract<7:0>(v9871))
  t379 = (0x19 * extract<7:0>(v9871))
  t380 = (0x1a * extract<7:0>(v9871))
  t381 = (0x1b * extract<7:0>(v9871))
  t382 = (0x1c * extract<7:0>(v9871))
  t383 = (0x1d * extract<7:0>(v9871))
  t384 = (0x1e * extract<7:0>(v9871))
  t385 = (0x1f * extract<7:0>(v9871))
  t386 = (0x20 * extract<7:0>(v9871))
  t387 = (0x21 * extract<7:0>(v9871))
  t388 = (0x22 * extract<7:0>(v9871))
  t389 = (0x23 * extract<7:0>(v9871))
  t390 = (0x24 * extract<7:0>(v9871))
  t391 = (0x25 * extract<7:0>(v9871))
  t392 = (0x26 * extract<7:0>(v9871))
  t393 = (0x27 * extract<7:0>(v9871))
  t394 = (0x28 * extract<7:0>(v9871))
  t395 = (0x29 * extract<7:0>(v9871))
  t396 = (0x2a * extract<7:0>(v9871))
  t397 = (0x2b * extract<7:0>(v9871))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14114e43b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14163fa86: mov rbp, rsp
    rbp = v2770;

    // 0x14163fa90: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x14163fb05: mov rdi, rcx
    rdi = v2931;

    // 0x14163fb25: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x14163fb41: mov rbx, rdx
    rbx = v2987;

    // 0x14163fb44: mov r10, rdx
    r10 = v2987;

    // 0x14163fb4a: mov rdx, rbx
    rdx = v2993;

    // 0x14163fb5d: mov rdx, rdi
    rdx = v2933;

    // 0x14163fb60: or rdx, rcx
    rdx = v3021;

    // 0x14163fb63: imul rsi, rdx
    rsi = v3013;

    // 0x14163fb74: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x14163fb7f: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x14163fb8b: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x14163fb94: mov rdi, qword ptr [r12 + 0x88]
    rdi = v2058;

    // 0x14163fba3: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2390;

    // 0x14163fbab: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x14163fbba: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x14163fbc6: mov r8, qword ptr [r12 + 0x150]
    r8 = v2403;

    // 0x14163fbd5: mov r9, qword ptr [r12 + 0x158]
    r9 = v2059;

    // 0x14163fbe1: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x14163fc0b: mov rsi, rbx
    rsi = v2993;

    // 0x14163fc1e: imul rdi, rdx
    rdi = v3214;

    // 0x14163fc43: mov rsi, rbx
    rsi = v2993;

    // 0x14163fc56: imul rdi, rdx
    rdi = v3276;

    // 0x14163fc7b: mov rsi, rbx
    rsi = v2993;

    // 0x14163fcb8: imul rdi, rdx
    rdi = v3338;

    // 0x14163fccd: mov rax, r10
    rax = v2991;

    // 0x14163fcd3: mov r8, rax
    r8 = v3409;

    // 0x14163fce6: imul r9, rdx
    r9 = v3429;

    // 0x14163fd0b: mov rdi, rax
    rdi = v3409;

    // 0x14163fd1e: imul r8, rdx
    r8 = v3491;

    // 0x14163fd52: mov rdi, rax
    rdi = v3409;

    // 0x14163fd65: imul r8, rdx
    r8 = v3566;

    // 0x14163fdaa: imul rsi, rdx
    rsi = v3644;

    // 0x14163fdbf: mov rax, rbx
    rax = v2993;

    // 0x14163fdd5: imul rsi, rdx
    rsi = v3688;

    // 0x14163fe27: mov rsi, rbx
    rsi = v2993;

    // 0x14163fe3a: imul r8, rdx
    r8 = v3798;

    // 0x14163fe51: mov rsi, rbx
    rsi = v2993;

    // 0x14163fe64: imul r9, rdx
    r9 = v3847;

    // 0x14163fe9a: mov r9, rbx
    r9 = v2993;

    // 0x14163fead: imul r10, rdx
    r10 = v3938;

    // 0x14163fed4: mov r9, rbx
    r9 = v2993;

    // 0x14163fee7: imul r10, rdx
    r10 = v4008;

    // 0x14163ff32: mov r14, r11
    r14 = v2792;

    // 0x14163ff35: mov rdx, rbx
    rdx = v2993;

    // 0x14163ff48: mov rdx, rax
    rdx = v4112;

    // 0x14163ff4b: mov r9, qword ptr [rbp - 0x10]
    r9 = v2901;

    // 0x14163ff4f: imul rdx, r9
    rdx = v4120;

    // 0x14163ff7c: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2871;

    // 0x14163ff84: sub rax, r8
    rax = v4163;

    // 0x14163ff87: add r10, r8
    r10 = v4179;

    // 0x14163ff8f: add r10, rax
    r10 = v4201;

    // 0x14163ffc0: add rcx, rdx
    rcx = v4250;

    // 0x14163ffdb: mov rdx, rax
    rdx = v4290;

    // 0x14163ffde: mov rcx, r15
    rcx = v2976;

    // 0x14163ffe4: mov rdi, rdx
    rdi = v4296;

    // 0x141640014: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3128;

    // 0x141640023: add r15, r11
    r15 = v4343;

    // 0x141640026: imul r15, r9
    r15 = v4366;

    // 0x14164002a: mov rsi, rbx
    rsi = v2993;

    // 0x141640046: mov r9, qword ptr [rbp - 0x30]
    r9 = v2841;

    // 0x14164004e: add rdi, r11
    rdi = v4414;

    // 0x14164006c: mov rsi, rax
    rsi = v4467;

    // 0x14164008c: mov rsi, r13
    rsi = v3113;

    // 0x14164008f: mov r13, rcx
    r13 = v4294;

    // 0x1416400b3: add r12, r15
    r12 = v4545;

    // 0x1416400b6: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2901;

    // 0x1416400ba: imul r12, rcx
    r12 = v4557;

    // 0x1416400be: mov r11, rbx
    r11 = v2993;

    // 0x1416400de: add rdi, r15
    rdi = v4607;

    // 0x14164012a: add rax, r15
    rax = v4692;

    // 0x14164012d: mov rdi, rcx
    rdi = v4565;

    // 0x141640130: imul rax, rcx
    rax = v4715;

    // 0x141640147: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v4294;

    // 0x141640158: add r13, rsi
    r13 = v4765;

    // 0x14164015f: mov rax, rbx
    rax = v4755;

    // 0x14164019d: add rcx, r11
    rcx = v4845;

    // 0x1416401a0: imul rcx, rdi
    rcx = v4857;

    // 0x1416401db: sub rdx, rsi
    rdx = v4925;

    // 0x1416401eb: add rsi, rcx
    rsi = v4865;

    // 0x1416401ee: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2871;

    // 0x1416401f6: add rsi, rax
    rsi = v4951;

    // 0x1416401f9: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3128;

    // 0x1416401fd: mov rax, rdx
    rax = v4973;

    // 0x14164022d: add rdx, rcx
    rdx = v4986;

    // 0x14164027d: mov rax, rdx
    rax = v5005;

    // 0x141640284: mov r15, rdx
    r15 = v5005;

    // 0x1416402b0: mov r8, qword ptr [rbp - 0x50]
    r8 = v4262;

    // 0x1416402db: mov r9, rdx
    r9 = v5005;

    // 0x141640317: mov r10, qword ptr [rbp - 0x48]
    r10 = v4428;

    // 0x141640349: mov rax, qword ptr [rbp - 0xd8]
    rax = v3113;

    // 0x141640353: mov rcx, rdx
    rcx = v5397;

    // 0x141640370: mov rbx, r14
    rbx = v4098;

    // 0x141640379: mov r14, qword ptr [rbp - 0x30]
    r14 = v2841;

    // 0x141640381: sub rcx, rdx
    rcx = v5456;

    // 0x141640391: add rdx, rax
    rdx = v5417;

    // 0x1416403a5: add rax, rsi
    rax = v5498;

    // 0x1416403b6: mov rsi, r10
    rsi = v5339;

    // 0x1416403b9: xor rsi, rax
    rsi = v5529;

    // 0x1416403c0: mov rcx, rsi
    rcx = v5540;

    // 0x1416403c7: mov rdx, rsi
    rdx = v5540;

    // 0x1416403db: mov r9, r10
    r9 = v5339;

    // 0x1416403de: mov r11, r10
    r11 = v5339;

    // 0x1416403e1: xor r9, r8
    r9 = v5569;

    // 0x1416403e8: mov rcx, r9
    rcx = v5582;

    // 0x1416403ef: mov r10, r9
    r10 = v5582;

    // 0x141640421: mov rsi, r11
    rsi = v5573;

    // 0x141640424: xor rsi, rax
    rsi = v5650;

    // 0x14164042b: mov rcx, rsi
    rcx = v5661;

    // 0x141640432: mov r8, rsi
    r8 = v5661;

    // 0x14164045d: mov r8, r11
    r8 = v5573;

    // 0x141640467: xor r8, rax
    r8 = v5717;

    // 0x14164046e: mov rcx, r8
    rcx = v5739;

    // 0x141640475: mov r10, r8
    r10 = v5739;

    // 0x1416404a8: mov r8, r11
    r8 = v5573;

    // 0x1416404ab: xor r8, rsi
    r8 = v5811;

    // 0x1416404b2: mov rcx, r8
    rcx = v5822;

    // 0x1416404b9: mov r10, r8
    r10 = v5822;

    // 0x1416404e8: mov r9, rcx
    r9 = v5890;

    // 0x1416404f5: mov r8, qword ptr [rbp - 0x38]
    r8 = v3128;

    // 0x1416404f9: mov rsi, r8
    rsi = v5898;

    // 0x1416404fc: xor rsi, rax
    rsi = v5896;

    // 0x141640503: mov rcx, rsi
    rcx = v5909;

    // 0x14164050a: mov rdx, rsi
    rdx = v5909;

    // 0x141640516: mov r11, qword ptr [rbp - 0x10]
    r11 = v2901;

    // 0x14164051d: mov r10, rcx
    r10 = v5942;

    // 0x141640539: mov rdi, r8
    rdi = v5898;

    // 0x14164053c: xor rdi, rsi
    rdi = v5980;

    // 0x141640543: mov rcx, rdi
    rcx = v5991;

    // 0x14164054a: mov rax, rdi
    rax = v5991;

    // 0x141640568: mov rdi, r8
    rdi = v5898;

    // 0x14164056b: mov r15, r8
    r15 = v5898;

    // 0x14164056e: xor rdi, rsi
    rdi = v6038;

    // 0x141640575: mov rcx, rdi
    rcx = v6051;

    // 0x14164057c: mov r8, rdi
    r8 = v6051;

    // 0x1416405b7: mov rdi, r15
    rdi = v6042;

    // 0x1416405ba: xor rdi, rdx
    rdi = v6123;

    // 0x1416405c1: mov rcx, rdi
    rcx = v6134;

    // 0x1416405c8: mov r8, rdi
    r8 = v6134;

    // 0x1416405f3: sub r15, r9
    r15 = v6190;

    // 0x141640604: imul r15, r10
    r15 = v6211;

    // 0x14164061a: mov r8, qword ptr [rbp - 0x80]
    r8 = v3154;

    // 0x14164061e: mov rdi, r8
    rdi = v6241;

    // 0x141640621: xor rdi, rsi
    rdi = t1;

    // 0x141640624: imul rdi, rsi
    rdi = t2;

    // 0x141640628: mov rcx, rdi
    rcx = v6252;

    // 0x14164062b: shr rcx, 0x3c
    rcx = t3;

    // 0x14164062f: mov rax, rdi
    rax = v6252;

    // 0x141640632: shr rax, 0x20
    rax = t4;

    // 0x141640636: shr rax, cl
    rax = t5;

    // 0x14164063f: mov r11, rcx
    r11 = v6283;

    // 0x141640646: xor rax, rdi
    rax = t6;

    // 0x141640649: imul rax, rsi
    rax = t7;

    // 0x141640657: mov rdi, r8
    rdi = v6241;

    // 0x14164065a: xor rdi, rsi
    rdi = t8;

    // 0x14164065d: imul rdi, rsi
    rdi = t9;

    // 0x141640661: mov rcx, rdi
    rcx = v6325;

    // 0x141640664: shr rcx, 0x3c
    rcx = t10;

    // 0x141640668: mov rdx, rdi
    rdx = v6325;

    // 0x14164066b: shr rdx, 0x20
    rdx = t11;

    // 0x14164066f: shr rdx, cl
    rdx = t12;

    // 0x141640672: xor rdx, rdi
    rdx = t13;

    // 0x141640675: imul rdx, rsi
    rdx = t14;

    // 0x141640679: xor rax, rdx
    rax = t15;

    // 0x141640686: mov rdi, r8
    rdi = v6241;

    // 0x141640689: mov r10, r8
    r10 = v6241;

    // 0x14164068c: xor rdi, rsi
    rdi = t16;

    // 0x14164068f: imul rdi, rsi
    rdi = t17;

    // 0x141640693: mov rcx, rdi
    rcx = v6385;

    // 0x141640696: shr rcx, 0x3c
    rcx = t18;

    // 0x14164069a: mov r8, rdi
    r8 = v6385;

    // 0x14164069d: shr r8, 0x20
    r8 = t19;

    // 0x1416406a1: shr r8, cl
    r8 = t20;

    // 0x1416406ae: xor rcx, rax
    rcx = t21;

    // 0x1416406b1: xor r8, rdi
    r8 = t22;

    // 0x1416406b4: imul r8, rsi
    r8 = t23;

    // 0x1416406b8: xor r8, rdx
    r8 = t24;

    // 0x1416406c5: xor rax, r8
    rax = t25;

    // 0x1416406c8: add r15, r9
    r15 = v6219;

    // 0x1416406e5: mov r9, r14
    r9 = v5464;

    // 0x1416406eb: lea r12, [r15 + r8]
    r12 = v6450;

    // 0x1416406ef: mov r14, r8
    r14 = v6468;

    // 0x141640713: mov r11, r8
    r11 = v6543;

    // 0x141640716: or rax, rcx
    rax = t26;

    // 0x141640719: sete sil
    rsi = t27;

    // 0x141640727: mov rdi, r10
    rdi = v6376;

    // 0x14164072a: xor rdi, rax
    rdi = t28;

    // 0x14164072d: imul rdi, rax
    rdi = t29;

    // 0x141640731: mov rcx, rdi
    rcx = v6569;

    // 0x141640734: shr rcx, 0x3c
    rcx = t30;

    // 0x141640738: mov r8, rdi
    r8 = v6569;

    // 0x14164073b: shr r8, 0x20
    r8 = t31;

    // 0x14164073f: shr r8, cl
    r8 = t32;

    // 0x141640745: xor r8, rdi
    r8 = t33;

    // 0x141640748: imul r8, rax
    r8 = t34;

    // 0x14164074c: xor r8, rdx
    r8 = t35;

    // 0x14164075e: sete cl
    rcx = t36;

    // 0x141640761: mov r9, rcx
    r9 = v6640;

    // 0x14164076e: mov r8, r10
    r8 = v6376;

    // 0x141640771: xor r8, rdi
    r8 = t37;

    // 0x141640774: imul r8, rdi
    r8 = t38;

    // 0x141640778: mov rcx, r8
    rcx = v6655;

    // 0x14164077b: shr rcx, 0x3c
    rcx = t39;

    // 0x14164077f: mov rax, r8
    rax = v6655;

    // 0x141640782: shr rax, 0x20
    rax = t40;

    // 0x141640786: shr rax, cl
    rax = t41;

    // 0x141640790: mov r10, r9
    r10 = v6686;

    // 0x14164079a: xor rax, r8
    rax = t42;

    // 0x14164079d: imul rax, rdi
    rax = t43;

    // 0x1416407a1: xor rax, rdx
    rax = t44;

    // 0x1416407a4: sub rax, r15
    rax = t45;

    // 0x1416407a7: sub rax, r14
    rax = v6724;

    // 0x1416407aa: sub rax, r11
    rax = v6732;

    // 0x1416407ad: mov r14, r11
    r14 = v6547;

    // 0x1416407ba: mov r11, qword ptr [rbp - 0x58]
    r11 = v3087;

    // 0x1416407be: mov rsi, r11
    rsi = v6752;

    // 0x1416407c1: xor rsi, rdx
    rsi = t46;

    // 0x1416407c4: imul rsi, rdx
    rsi = t47;

    // 0x1416407c8: mov rcx, rsi
    rcx = v6763;

    // 0x1416407cb: shr rcx, 0x3c
    rcx = t48;

    // 0x1416407cf: mov r9, rsi
    r9 = v6763;

    // 0x1416407d2: shr r9, 0x20
    r9 = t49;

    // 0x1416407d6: shr r9, cl
    r9 = t50;

    // 0x1416407e3: add r13, rax
    r13 = t51;

    // 0x1416407e6: xor r9, rsi
    r9 = t52;

    // 0x1416407e9: imul r9, rdx
    r9 = t53;

    // 0x1416407f7: mov rsi, r11
    rsi = v6752;

    // 0x1416407fa: xor rsi, rdx
    rsi = t54;

    // 0x1416407fd: imul rsi, rdx
    rsi = t55;

    // 0x141640801: mov rcx, rsi
    rcx = v6824;

    // 0x141640804: shr rcx, 0x3c
    rcx = t56;

    // 0x141640808: mov rax, rsi
    rax = v6824;

    // 0x14164080b: shr rax, 0x20
    rax = t57;

    // 0x14164080f: shr rax, cl
    rax = t58;

    // 0x141640812: xor rax, rsi
    rax = t59;

    // 0x141640815: imul rax, rdx
    rax = t60;

    // 0x141640819: xor rax, r9
    rax = t61;

    // 0x141640826: mov rsi, r11
    rsi = v6752;

    // 0x141640829: xor rsi, rdx
    rsi = t62;

    // 0x14164082c: imul rsi, rdx
    rsi = t63;

    // 0x141640830: mov rcx, rsi
    rcx = v6882;

    // 0x141640833: shr rcx, 0x3c
    rcx = t64;

    // 0x141640837: mov rdi, rsi
    rdi = v6882;

    // 0x14164083a: shr rdi, 0x20
    rdi = t65;

    // 0x14164083e: shr rdi, cl
    rdi = t66;

    // 0x14164084b: xor rcx, rax
    rcx = t67;

    // 0x14164084e: xor rdi, rsi
    rdi = t68;

    // 0x141640851: imul rdi, rdx
    rdi = t69;

    // 0x141640855: xor rdi, r9
    rdi = t70;

    // 0x141640862: xor rdx, rdi
    rdx = t71;

    // 0x141640865: or rdx, rcx
    rdx = t72;

    // 0x141640872: mov rsi, r11
    rsi = v6752;

    // 0x141640875: xor rsi, rax
    rsi = t73;

    // 0x141640878: imul rsi, rax
    rsi = t74;

    // 0x14164087c: mov rcx, rsi
    rcx = v6965;

    // 0x14164087f: shr rcx, 0x3c
    rcx = t75;

    // 0x141640883: mov rdi, rsi
    rdi = v6965;

    // 0x141640886: shr rdi, 0x20
    rdi = t76;

    // 0x14164088a: shr rdi, cl
    rdi = t77;

    // 0x14164088d: xor rdi, rsi
    rdi = t78;

    // 0x141640890: imul rdi, rax
    rdi = t79;

    // 0x141640894: xor rdi, r9
    rdi = t80;

    // 0x1416408a1: xor rcx, rdi
    rcx = t81;

    // 0x1416408a8: mov r10, qword ptr [rbp - 0x18]
    r10 = v2871;

    // 0x1416408b2: mov rbx, r14
    rbx = v6748;

    // 0x1416408c7: lea r8, [rax + r12]
    r8 = v6494;

    // 0x1416408e9: or rcx, rdx
    rcx = t82;

    // 0x1416408f6: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4619;

    // 0x14164090f: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4777;

    // 0x14164091b: sete dil
    rdi = t83;

    // 0x141640929: mov rsi, r11
    rsi = v6752;

    // 0x14164092c: xor rsi, rdx
    rsi = t84;

    // 0x14164092f: imul rsi, rdx
    rsi = t85;

    // 0x141640933: mov rcx, rsi
    rcx = v7152;

    // 0x141640936: shr rcx, 0x3c
    rcx = t86;

    // 0x14164093a: mov rax, rsi
    rax = v7152;

    // 0x14164093d: shr rax, 0x20
    rax = t87;

    // 0x141640941: shr rax, cl
    rax = t88;

    // 0x141640944: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5015;

    // 0x141640948: mov r11, qword ptr [rbp - 0x68]
    r11 = v5042;

    // 0x14164094c: mov r12, qword ptr [rbp - 0x60]
    r12 = v5510;

    // 0x14164095b: xor rax, rsi
    rax = t89;

    // 0x14164095e: imul rax, rdx
    rax = t90;

    // 0x141640962: xor rax, r9
    rax = t91;

    // 0x141640969: sub rax, r15
    rax = t92;

    // 0x14164096c: sub rax, qword ptr [rbp - 0x28]
    rax = v7245;

    // 0x141640970: sub rax, rbx
    rax = v7253;

    // 0x141640973: sub rax, r13
    rax = v7261;

    // 0x141640976: sub rax, r14
    rax = v7269;

    // 0x141640983: add rbx, rax
    rbx = t93;

    // 0x141640992: add r8, rax
    r8 = v7062;

    // 0x14164099f: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3128;

    // 0x1416409a3: mov r10, rsi
    r10 = v7322;

    // 0x1416409a6: xor r10, r9
    r10 = v7320;

    // 0x1416409ad: mov rcx, r10
    rcx = v7333;

    // 0x1416409b4: mov rdx, r10
    rdx = v7333;

    // 0x1416409dc: mov r10, rsi
    r10 = v7322;

    // 0x1416409df: xor r10, r9
    r10 = v7383;

    // 0x1416409e6: mov rcx, r10
    rcx = v7394;

    // 0x1416409ed: mov rax, r10
    rax = v7394;

    // 0x141640a18: mov r10, rsi
    r10 = v7322;

    // 0x141640a1b: xor r10, rdx
    r10 = v7450;

    // 0x141640a22: mov rcx, r10
    rcx = v7461;

    // 0x141640a29: mov r11, r10
    r11 = v7461;

    // 0x141640a4a: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v5447;

    // 0x141640a53: mov r10, qword ptr [rbp - 0x20]
    r10 = v2963;

    // 0x141640a78: mov r10, rsi
    r10 = v7322;

    // 0x141640a7b: xor r10, r9
    r10 = v7563;

    // 0x141640a82: mov rcx, r10
    rcx = v7574;

    // 0x141640a89: mov r11, r10
    r11 = v7574;

    // 0x141640abb: xor rsi, r9
    rsi = v7640;

    // 0x141640ac2: mov rcx, rsi
    rcx = v7649;

    // 0x141640ac9: mov r11, rsi
    r11 = v7649;

    // 0x141640ae7: mov rax, r11
    rax = v7698;

    // 0x141640aed: sub rax, qword ptr [rbp - 0x28]
    rax = v7718;

    // 0x141640af1: sub rax, qword ptr [rbp - 0xe8]
    rax = v7726;

    // 0x141640af8: sub rax, r13
    rax = v7734;

    // 0x141640afb: sub rax, r14
    rax = v7742;

    // 0x141640afe: sub rax, rbx
    rax = v7750;

    // 0x141640b01: sub rax, r12
    rax = v7758;

    // 0x141640b11: mov rax, qword ptr [rbp - 8]
    rax = v6494;

    // 0x141640b1c: add rax, qword ptr [rbp - 0xf0]
    rax = v7786;

    // 0x141640b23: add rax, qword ptr [rbp - 0x60]
    rax = v7794;

    // 0x141640b27: add rax, r12
    rax = v7802;

    // 0x141640b2e: mov rbx, r8
    rbx = v7680;

    // 0x141640b31: add rax, rcx
    rax = v7810;

    // 0x141640b38: mov rdx, rdi
    rdx = v7517;

    // 0x141640b43: mov r15, qword ptr [rbp - 0xb8]
    r15 = v7109;

    // 0x141640b4a: mov rax, r15
    rax = v7862;

    // 0x141640b54: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3074;

    // 0x141640b5b: sub rdi, rax
    rdi = v7877;

    // 0x141640b64: mov r11, qword ptr [rbp - 0x18]
    r11 = v7198;

    // 0x141640b68: or r11, qword ptr [rbp - 0x30]
    r11 = v7530;

    // 0x141640b6c: mov r9, r11
    r9 = v7898;

    // 0x141640b6f: or r11, rcx
    r11 = v7889;

    // 0x141640b72: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2811;

    // 0x141640b79: or rcx, rsi
    rcx = v7914;

    // 0x141640b7c: mov r8, qword ptr [rbp - 0x10]
    r8 = v6283;

    // 0x141640b80: or rcx, r8
    rcx = v7923;

    // 0x141640b87: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3141;

    // 0x141640b8e: sub rdx, rax
    rdx = v7936;

    // 0x141640b91: add rax, rcx
    rax = v7932;

    // 0x141640b94: sub rdx, rcx
    rdx = v7938;

    // 0x141640b97: sub rdi, rcx
    rdi = v7879;

    // 0x141640b9a: mov r14, qword ptr [rbp - 0xc0]
    r14 = v6686;

    // 0x141640ba1: mov rcx, r14
    rcx = v7970;

    // 0x141640ba4: mov r10, qword ptr [rbp - 0x48]
    r10 = v6530;

    // 0x141640ba8: or rcx, r10
    rcx = v7974;

    // 0x141640bb3: add rax, rdx
    rax = v7994;

    // 0x141640bb6: sub rdi, rdx
    rdi = v7962;

    // 0x141640bb9: mov rdx, rdi
    rdx = v8006;

    // 0x141640bbc: mov rcx, r9
    rcx = v7905;

    // 0x141640bbf: or rcx, rbx
    rcx = v7822;

    // 0x141640bc6: mov r12, rbx
    r12 = v7822;

    // 0x141640bcd: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v7074;

    // 0x141640bd4: or rcx, rdi
    rcx = v8049;

    // 0x141640bdb: add rdx, rax
    rdx = v7998;

    // 0x141640be5: mov rcx, r15
    rcx = v7862;

    // 0x141640bea: mov r15, qword ptr [rbp - 0x110]
    r15 = v3100;

    // 0x141640bf1: or eax, r15d
    rax = t94;

    // 0x141640bf4: lea r9d, [rcx + r15]
    r9 = t95;

    // 0x141640bf8: mov r13, rcx
    r13 = v8081;

    // 0x141640bfb: mov ebx, r9d
    rbx = t95;

    // 0x141640c01: mov rax, qword ptr [rbp - 0x80]
    rax = v3154;

    // 0x141640c05: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3087;

    // 0x141640c09: sub rdx, rax
    rdx = t96;

    // 0x141640c0c: mov rcx, rsi
    rcx = v7914;

    // 0x141640c0f: or rcx, rdi
    rcx = v8049;

    // 0x141640c12: or rcx, r10
    rcx = v7974;

    // 0x141640c15: or rcx, r12
    rcx = v8036;

    // 0x141640c18: or rcx, r8
    rcx = v7923;

    // 0x141640c1b: or rcx, r11
    rcx = v7907;

    // 0x141640c1e: or rcx, r14
    rcx = v7970;

    // 0x141640c2c: add rdx, rax
    rdx = v8110;

    // 0x141640c38: mov edx, r15d
    rdx = t97;

    // 0x141640c3b: and edx, edi
    rdx = t98;

    // 0x141640c3d: and ebx, edi
    rbx = t99;

    // 0x141640c42: mov r12, r13
    r12 = v8098;

    // 0x141640c49: mov rcx, r15
    rcx = v8085;

    // 0x141640c4c: shr rcx, 0x1d
    rcx = t100;

    // 0x141640c50: mov r10d, ecx
    r10 = t101;

    // 0x141640c53: and r10d, edi
    r10 = t102;

    // 0x141640c56: lea r8d, [rcx + r13]
    r8 = t103;

    // 0x141640c5a: or ecx, r13d
    rcx = t104;

    // 0x141640c69: seta sil
    rsi = t105;

    // 0x141640c6d: add r8d, eax
    r8 = t103;

    // 0x141640c70: mov edx, r8d
    rdx = t103;

    // 0x141640c73: and edx, edi
    rdx = t106;

    // 0x141640c78: sub r8d, esi
    r8 = t107;

    // 0x141640c7b: and edi, r8d
    rdi = t108;

    // 0x141640c7e: shl r8, 0x1d
    r8 = t109;

    // 0x141640c82: or r9, r8
    r9 = v8345;

    // 0x141640c89: mov r8, r15
    r8 = v8085;

    // 0x141640c8c: shr r8, 0x3a
    r8 = t110;

    // 0x141640c93: or bl, r8b
    rbx = t111;

    // 0x141640c99: seta r10b
    r10 = t112;

    // 0x141640cbd: mov rdi, qword ptr [rbp - 8]
    rdi = v7824;

    // 0x141640ccd: mov r14, qword ptr [rbp - 0xd0]
    r14 = v2673;

    // 0x141640cd7: mov rdx, qword ptr [rbp - 0x88]
    rdx = v8062;

    // 0x141640ce2: seta dl
    rdx = t113;

    // 0x141640ce5: mov rdi, qword ptr [rbp - 0x58]
    rdi = v8181;

    // 0x141640ced: add ecx, esi
    rcx = t114;

    // 0x141640cef: neg ecx
    rcx = t115;

    // 0x141640cf7: sete cl
    rcx = t116;

    // 0x141640cfa: add r12b, r8b
    r12 = t111;

    // 0x141640cfd: add r12b, al
    r12 = t111;

    // 0x141640d00: and sil, cl
    rsi = t117;

    // 0x141640d03: or sil, dl
    rsi = t118;

    // 0x141640d06: add sil, bl
    rsi = t119;

    // 0x141640d09: sub r12b, sil
    r12 = t120;

    // 0x141640d16: and rax, r9
    rax = t121;

    // 0x141640d19: movzx ecx, r12b
    rcx = t122;

    // 0x141640d1d: shl rcx, 0x3a
    rcx = t123;

    // 0x141640d21: or rax, rcx
    rax = t124;

    // 0x141640d24: mov rcx, r15
    rcx = v8085;

    // 0x141640d27: sub rcx, rax
    rcx = t125;

    // 0x141640d2a: mov r9, qword ptr [rbp - 0x90]
    r9 = v8159;

    // 0x141640d35: add rcx, rax
    rcx = v8584;

    // 0x141640d49: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4294;

    // 0x141640d6f: mov rdx, qword ptr [rbp - 0x120]
    rdx = v2931;

    // 0x141640d76: or rdx, qword ptr [rbp - 0x40]
    rdx = v8650;

    // 0x141640d7a: or rdx, r11
    rdx = v8652;

    // 0x141640d7d: imul rdx, rsi
    rdx = v8642;

    // 0x141640d81: mov rsi, rdx
    rsi = v8666;

    // 0x141640d9b: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3115;

    // 0x141640da2: sub rcx, rax
    rcx = t126;

    // 0x141640da9: add rcx, rax
    rcx = v8584;

    // 0x141640dc1: mov r11, qword ptr [rbp - 0x38]
    r11 = v3128;

    // 0x141640dc9: mov r13, qword ptr [rbp - 0x50]
    r13 = v5942;

    // 0x141640ddb: mov rdi, r13
    rdi = v8746;

    // 0x141640de2: add rdi, rcx
    rdi = v8740;

    // 0x141640dfb: mov r8, qword ptr [rbp - 0xa8]
    r8 = v5447;

    // 0x141640e05: add rax, r14
    rax = v8780;

    // 0x141640e15: add rcx, r13
    rcx = v8766;

    // 0x141640e18: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6283;

    // 0x141640e20: add rdi, rcx
    rdi = v8815;

    // 0x141640e23: sub r13, rcx
    r13 = v8766;

    // 0x141640e26: mov rax, qword ptr [rbp - 0x98]
    rax = v3167;

    // 0x141640e2d: mov rbx, qword ptr [rbp - 0x78]
    rbx = v7126;

    // 0x141640e31: sub rax, rbx
    rax = v8835;

    // 0x141640e38: add rax, rbx
    rax = v8837;

    // 0x141640e42: mov r12, qword ptr [rbp - 0xa0]
    r12 = v3061;

    // 0x141640e49: sub r12, rbx
    r12 = v8870;

    // 0x141640e5d: add rbx, rax
    rbx = v8890;

    // 0x141640e60: sub r12, rax
    r12 = v8872;

    // 0x141640e6d: add r10, qword ptr [rbp - 0x70]
    r10 = t127;

    // 0x141640e71: add r14, r13
    r14 = v8827;

    // 0x141640e74: mov rdx, qword ptr [rbp - 0x108]
    rdx = v5397;

    // 0x141640e7b: add rdx, r14
    rdx = v8928;

    // 0x141640e8d: sub rax, rbx
    rax = v8942;

    // 0x141640e90: mov r15, qword ptr [rbp - 0xb0]
    r15 = v7074;

    // 0x141640e9b: sub r12, rax
    r12 = v8902;

    // 0x141640e9e: add r10, r12
    r10 = t128;

    // 0x141640ea1: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7198;

    // 0x141640ea9: or rcx, r15
    rcx = v8952;

    // 0x141640eb0: add rsi, r13
    rsi = v8827;

    // 0x141640eb3: sub rsi, rdx
    rsi = v8991;

    // 0x141640ee8: or r8, r11
    r8 = v9048;

    // 0x141640ef9: add r11, r14
    r11 = v9059;

    // 0x141640efc: add r9, r13
    r9 = v8827;

    // 0x141640eff: add rdi, rdx
    rdi = v8938;

    // 0x141640f02: sub r11, rdx
    r11 = v9063;

    // 0x141640f05: sub r9, rdx
    r9 = v9071;

    // 0x141640f08: add rdi, rsi
    rdi = v9007;

    // 0x141640f0b: sub r11, rsi
    r11 = v9087;

    // 0x141640f0e: sub r9, rsi
    r9 = v9095;

    // 0x141640f11: mov r14, qword ptr [rbp - 0x30]
    r14 = v7530;

    // 0x141640f19: add rdi, r11
    rdi = v9129;

    // 0x141640f1c: sub r9, r11
    r9 = v9119;

    // 0x141640f1f: mov r11, qword ptr [rbp - 0x40]
    r11 = v7822;

    // 0x141640f27: add r9, rdi
    r9 = v9133;

    // 0x141640f2a: mov r8, qword ptr [rbp - 0xd0]
    r8 = v2673;

    // 0x141640f38: mov rsi, qword ptr [rbp - 0x48]
    rsi = v6530;

    // 0x141640f3c: or rsi, r15
    rsi = v8952;

    // 0x141640f3f: mov r13, qword ptr [rbp - 0x10]
    r13 = v6283;

    // 0x141640f43: or rsi, r13
    rsi = v9185;

    // 0x141640f46: or rsi, qword ptr [rbp - 0xc0]
    rsi = v6686;

    // 0x141640f4d: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3141;

    // 0x141640f54: mov rdi, qword ptr [rbp - 0x100]
    rdi = v5573;

    // 0x141640f5b: sub rdx, rdi
    rdx = v9201;

    // 0x141640f5e: or rsi, qword ptr [rbp - 0x28]
    rsi = v8018;

    // 0x141640f66: add rdx, rdi
    rdx = v9203;

    // 0x141640f70: mov r9, r8
    r9 = v9163;

    // 0x141640f73: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v7109;

    // 0x141640f7a: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3154;

    // 0x141640f7e: sub rdi, rdx
    rdi = v9247;

    // 0x141640f81: mov r8, qword ptr [rbp - 0x50]
    r8 = v5942;

    // 0x141640f85: or rsi, r8
    rsi = v9257;

    // 0x141640f88: imul rsi, rdi
    rsi = v9249;

    // 0x141640f8c: add rsi, rdx
    rsi = v9266;

    // 0x141640f96: mov rdx, qword ptr [rbp - 0x98]
    rdx = v8851;

    // 0x141640fa4: add rbx, rax
    rbx = v8954;

    // 0x141640fa7: mov rax, r12
    rax = v8958;

    // 0x141640faa: sub rax, r10
    rax = v9310;

    // 0x141640fc2: add rbx, r10
    rbx = v8976;

    // 0x141640fc5: sub r12, r10
    r12 = v9334;

    // 0x141640fc8: add rbx, rax
    rbx = v9330;

    // 0x141640fcb: sub r12, rax
    r12 = v9350;

    // 0x141640fdf: add rax, rbx
    rax = v9358;

    // 0x141640fe9: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3061;

    // 0x141640ff0: mov rax, rsi
    rax = v9407;

    // 0x141641014: add rax, rdx
    rax = v9431;

    // 0x14164101e: mov rcx, rsi
    rcx = v9407;

    // 0x141641021: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3113;

    // 0x141641038: add rax, qword ptr [rbp - 0xf8]
    rax = v9476;

    // 0x141641050: imul rax, r8
    rax = v9503;

    // 0x14164105e: imul r8, rcx
    r8 = v9509;

    // 0x141641074: sub r8, rcx
    r8 = v9511;

    // 0x141641089: sub r8, rdx
    r8 = v9523;

    // 0x14164109d: sub r8, rsi
    r8 = v9545;

    // 0x1416410ab: add rax, rcx
    rax = v9587;

    // 0x1416410ae: add rax, rdx
    rax = v9595;

    // 0x1416410b1: add rax, rsi
    rax = v9603;

    // 0x1416410b4: add rax, r8
    rax = v9611;

    // 0x1416410c8: mov r12, r9
    r12 = v9243;

    // 0x1416410d2: pop rbp
    rbp = v2057;

    // 0x1403a6629: mov rsp, r12
    rsp = v9645;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8463;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8478;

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
    rsi = v8607;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8715;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9155;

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
    rbx = v9224;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9270;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9289;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v9679;

    // 0x14014ff7b: mov rax, rcx
    rax = v9673;

    // 0x14014ff88: mov r10, rsi
    r10 = v9807;

    // 0x14014ff8b: imul r10, r8
    r10 = t129;

    // 0x14014ff8f: mov rbx, r10
    rbx = v9815;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t130;

    // 0x14014ff96: mov rcx, r10
    rcx = v9815;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t131;

    // 0x14014ff9d: shr rbx, cl
    rbx = t132;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v9729;

    // 0x14014ffa3: xor rbx, r10
    rbx = t133;

    // 0x14014ffa6: imul rbx, r8
    rbx = t134;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t135;

    // 0x14014ffb1: or rax, r9
    rax = v9703;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t136;

    // 0x14014ffc9: neg rcx
    rcx = t137;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t138;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t139;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t140;

    // 0x14014fff8: imul rdx, rbx
    rdx = t141;

    // 0x140150003: sub r9, rdx
    r9 = t142;

    // 0x140150006: mov rdx, rax
    rdx = v9871;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t143;
    *(uint8_t*)0x7fff001fee4e = t144;
    *(uint8_t*)0x7fff001fee4d = t145;
    *(uint8_t*)0x7fff001fee4c = t146;
    *(uint8_t*)0x7fff001fee4b = t147;
    *(uint8_t*)0x7fff001fee4a = t148;
    *(uint8_t*)0x7fff001fee49 = t149;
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
    *(uint8_t*)0x7fff001fee77 = t150;
    *(uint8_t*)0x7fff001fee76 = t151;
    *(uint8_t*)0x7fff001fee75 = t152;
    *(uint8_t*)0x7fff001fee74 = t153;
    *(uint8_t*)0x7fff001fee73 = t154;
    *(uint8_t*)0x7fff001fee72 = t155;
    *(uint8_t*)0x7fff001fee71 = t156;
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
    *(uint8_t*)0x7fff001fee97 = t157;
    *(uint8_t*)0x7fff001fee96 = t158;
    *(uint8_t*)0x7fff001fee95 = t159;
    *(uint8_t*)0x7fff001fee94 = t160;
    *(uint8_t*)0x7fff001fee93 = t161;
    *(uint8_t*)0x7fff001fee92 = t162;
    *(uint8_t*)0x7fff001fee91 = t163;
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
    *(uint8_t*)0x7fff001feecf = t164;
    *(uint8_t*)0x7fff001feece = t165;
    *(uint8_t*)0x7fff001feecd = t166;
    *(uint8_t*)0x7fff001feecc = t167;
    *(uint8_t*)0x7fff001feecb = t168;
    *(uint8_t*)0x7fff001feeca = t169;
    *(uint8_t*)0x7fff001feec9 = t170;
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
    *(uint8_t*)0x7fff001fee27 = t171;
    *(uint8_t*)0x7fff001fee26 = t172;
    *(uint8_t*)0x7fff001fee25 = t173;
    *(uint8_t*)0x7fff001fee24 = t174;
    *(uint8_t*)0x7fff001fee23 = t175;
    *(uint8_t*)0x7fff001fee22 = t176;
    *(uint8_t*)0x7fff001fee21 = t177;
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
    *(uint8_t*)0x7fff001fef2f = t178;
    *(uint8_t*)0x7fff001fef2e = t179;
    *(uint8_t*)0x7fff001fef2d = t180;
    *(uint8_t*)0x7fff001fef2c = t181;
    *(uint8_t*)0x7fff001fef2b = t182;
    *(uint8_t*)0x7fff001fef2a = t183;
    *(uint8_t*)0x7fff001fef29 = t184;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t185;
    *(uint8_t*)0x7fff001fef3e = t186;
    *(uint8_t*)0x7fff001fef3d = t187;
    *(uint8_t*)0x7fff001fef3c = t188;
    *(uint8_t*)0x7fff001fef3b = t189;
    *(uint8_t*)0x7fff001fef3a = t190;
    *(uint8_t*)0x7fff001fef39 = t191;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t192;
    *(uint8_t*)0x7fff001fef46 = t193;
    *(uint8_t*)0x7fff001fef45 = t194;
    *(uint8_t*)0x7fff001fef44 = t195;
    *(uint8_t*)0x7fff001fef43 = t196;
    *(uint8_t*)0x7fff001fef42 = t197;
    *(uint8_t*)0x7fff001fef41 = t198;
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
    *(uint8_t*)0x7fff001fef67 = t199;
    *(uint8_t*)0x7fff001fef66 = t200;
    *(uint8_t*)0x7fff001fef65 = t201;
    *(uint8_t*)0x7fff001fef64 = t202;
    *(uint8_t*)0x7fff001fef63 = t203;
    *(uint8_t*)0x7fff001fef62 = t204;
    *(uint8_t*)0x7fff001fef61 = t205;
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
    *(uint8_t*)0x7fff001fef97 = t206;
    *(uint8_t*)0x7fff001fef96 = t207;
    *(uint8_t*)0x7fff001fef95 = t208;
    *(uint8_t*)0x7fff001fef94 = t209;
    *(uint8_t*)0x7fff001fef93 = t210;
    *(uint8_t*)0x7fff001fef92 = t211;
    *(uint8_t*)0x7fff001fef91 = t212;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t213;
    *(uint8_t*)0x7fff001fef9e = t214;
    *(uint8_t*)0x7fff001fef9d = t215;
    *(uint8_t*)0x7fff001fef9c = t216;
    *(uint8_t*)0x7fff001fef9b = t217;
    *(uint8_t*)0x7fff001fef9a = t218;
    *(uint8_t*)0x7fff001fef99 = t219;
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
    *(uint8_t*)0x7fff001fefb7 = t220;
    *(uint8_t*)0x7fff001fefb6 = t221;
    *(uint8_t*)0x7fff001fefb5 = t222;
    *(uint8_t*)0x7fff001fefb4 = t223;
    *(uint8_t*)0x7fff001fefb3 = t224;
    *(uint8_t*)0x7fff001fefb2 = t225;
    *(uint8_t*)0x7fff001fefb1 = t226;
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

    // 0x1403e1ff2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14114e44c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14114e45d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14163fa85: push rbp
    *(uint8_t*)0x7fff001fee37 = t199;
    *(uint8_t*)0x7fff001fee36 = t200;
    *(uint8_t*)0x7fff001fee35 = t201;
    *(uint8_t*)0x7fff001fee34 = t202;
    *(uint8_t*)0x7fff001fee33 = t203;
    *(uint8_t*)0x7fff001fee32 = t204;
    *(uint8_t*)0x7fff001fee31 = t205;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14163faa4: cmp r11, rax
    *(bytes<0>*)<sym> = 0x78b61d0a8195e81;

    // 0x14163faaa: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v2811;

    // 0x14163fabd: cmp r11, rax
    *(bytes<0>*)<sym> = 0xfc9185700be9a698;

    // 0x14163fac3: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2841;

    // 0x14163fad3: cmp r11, rax
    *(bytes<0>*)<sym> = 0xae6d2a542b079276;

    // 0x14163fad9: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2871;

    // 0x14163fae9: cmp r11, rax
    *(bytes<0>*)<sym> = 0x78b61d0a8195e82;

    // 0x14163faef: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2901;

    // 0x14163faff: cmp r11, rax
    *(bytes<0>*)<sym> = 0xae6d2a542b079275;

    // 0x14163fb08: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v2931;

    // 0x14163fb1b: cmp r11, rax
    *(bytes<0>*)<sym> = 0x95f73aed21a071c6;

    // 0x14163fb21: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2963;

    // 0x14163fb6d: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v2673;

    // 0x14163fb78: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x58;
    *(uint8_t*)0x7fff001fed96 = 0x85;
    *(uint8_t*)0x7fff001fed95 = 0x76;
    *(uint8_t*)0x7fff001fed94 = 0x88;
    *(uint8_t*)0x7fff001fed93 = 0xbb;
    *(uint8_t*)0x7fff001fed92 = 0xf0;
    *(uint8_t*)0x7fff001fed91 = 0x8c;
    *(uint64_t*)0x7fff001fed90 = v3061;

    // 0x14163fb84: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t227;
    *(uint8_t*)0x7fff001fedae = t228;
    *(uint8_t*)0x7fff001fedad = t229;
    *(uint8_t*)0x7fff001fedac = t230;
    *(uint8_t*)0x7fff001fedab = t231;
    *(uint8_t*)0x7fff001fedaa = t232;
    *(uint8_t*)0x7fff001feda9 = t233;
    *(uint64_t*)0x7fff001feda8 = v3074;

    // 0x14163fb90: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t234;
    *(uint8_t*)0x7fff001fedde = t235;
    *(uint8_t*)0x7fff001feddd = t236;
    *(uint8_t*)0x7fff001feddc = t237;
    *(uint8_t*)0x7fff001feddb = t238;
    *(uint8_t*)0x7fff001fedda = t239;
    *(uint8_t*)0x7fff001fedd9 = t240;
    *(uint64_t*)0x7fff001fedd8 = v3087;

    // 0x14163fb9c: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t241;
    *(uint8_t*)0x7fff001fed26 = t242;
    *(uint8_t*)0x7fff001fed25 = t243;
    *(uint8_t*)0x7fff001fed24 = t244;
    *(uint8_t*)0x7fff001fed23 = t245;
    *(uint8_t*)0x7fff001fed22 = t246;
    *(uint8_t*)0x7fff001fed21 = t247;
    *(uint64_t*)0x7fff001fed20 = v3100;

    // 0x14163fbb3: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t248;
    *(uint8_t*)0x7fff001fed1e = t249;
    *(uint8_t*)0x7fff001fed1d = t250;
    *(uint8_t*)0x7fff001fed1c = t251;
    *(uint8_t*)0x7fff001fed1b = t252;
    *(uint8_t*)0x7fff001fed1a = t253;
    *(uint8_t*)0x7fff001fed19 = t254;
    *(uint64_t*)0x7fff001fed18 = v3115;

    // 0x14163fbc2: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3128;

    // 0x14163fbce: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t255;
    *(uint8_t*)0x7fff001fed56 = t256;
    *(uint8_t*)0x7fff001fed55 = t257;
    *(uint8_t*)0x7fff001fed54 = t258;
    *(uint8_t*)0x7fff001fed53 = t259;
    *(uint8_t*)0x7fff001fed52 = t260;
    *(uint8_t*)0x7fff001fed51 = t261;
    *(uint64_t*)0x7fff001fed50 = v3141;

    // 0x14163fbdd: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t262;
    *(uint8_t*)0x7fff001fedb6 = t263;
    *(uint8_t*)0x7fff001fedb5 = t264;
    *(uint8_t*)0x7fff001fedb4 = t265;
    *(uint8_t*)0x7fff001fedb3 = t266;
    *(uint8_t*)0x7fff001fedb2 = t267;
    *(uint8_t*)0x7fff001fedb1 = t268;
    *(uint64_t*)0x7fff001fedb0 = v3154;

    // 0x14163fbe9: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t269;
    *(uint8_t*)0x7fff001fed9e = t270;
    *(uint8_t*)0x7fff001fed9d = t271;
    *(uint8_t*)0x7fff001fed9c = t272;
    *(uint8_t*)0x7fff001fed9b = t273;
    *(uint8_t*)0x7fff001fed9a = t274;
    *(uint8_t*)0x7fff001fed99 = t275;
    *(uint64_t*)0x7fff001fed98 = v3167;

    // 0x14163fbfa: mov qword ptr [rsi + rax], rdi
    *(uint8_t*)0x7fff001fed07 = t241;
    *(uint8_t*)0x7fff001fed06 = t242;
    *(uint8_t*)0x7fff001fed05 = t243;
    *(uint8_t*)0x7fff001fed04 = t244;
    *(uint8_t*)0x7fff001fed03 = t245;
    *(uint8_t*)0x7fff001fed02 = t246;
    *(uint8_t*)0x7fff001fed01 = t247;
    *(uint64_t*)0x7fff001fed00 = v3100;

    // 0x14163fc32: mov qword ptr [rsi + rax], r9
    *(uint8_t*)0x7fff001fed07 = t262;
    *(uint8_t*)0x7fff001fed06 = t263;
    *(uint8_t*)0x7fff001fed05 = t264;
    *(uint8_t*)0x7fff001fed04 = t265;
    *(uint8_t*)0x7fff001fed03 = t266;
    *(uint8_t*)0x7fff001fed02 = t267;
    *(uint8_t*)0x7fff001fed01 = t268;
    *(uint64_t*)0x7fff001fed00 = v3154;

    // 0x14163fc6a: mov qword ptr [rsi + rax], r8
    *(uint8_t*)0x7fff001fed07 = t255;
    *(uint8_t*)0x7fff001fed06 = t256;
    *(uint8_t*)0x7fff001fed05 = t257;
    *(uint8_t*)0x7fff001fed04 = t258;
    *(uint8_t*)0x7fff001fed03 = t259;
    *(uint8_t*)0x7fff001fed02 = t260;
    *(uint8_t*)0x7fff001fed01 = t261;
    *(uint64_t*)0x7fff001fed00 = v3141;

    // 0x14163fcbc: mov qword ptr [rdi + rsi], r8
    *(uint64_t*)0x7fff001fed00 = v3375;

    // 0x14163fcfa: mov qword ptr [r8 + rdi], rsi
    *(uint64_t*)0x7fff001fed00 = v3356;

    // 0x14163fd41: mov dword ptr [r8 + rsi], edi
    *(uint32_t*)0x7fff001fed00 = 0xa77323fc;

    // 0x14163fd96: mov qword ptr [r9 + rsi], r8
    *(uint64_t*)0x7fff001fed00 = v3613;

    // 0x14163fdae: mov qword ptr [rsi + r8], r8
    *(uint64_t*)0x7fff001fed00 = v3613;

    // 0x14163fec1: movdqu xmmword ptr [r9 + r8], xmm0
    *(uint8_t*)0x7fff001fed0f = 0xff;
    *(uint8_t*)0x7fff001fed0e = 0xff;
    *(uint8_t*)0x7fff001fed0d = 0xff;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0xff;
    *(uint8_t*)0x7fff001fed0a = 0xff;
    *(uint8_t*)0x7fff001fed09 = 0xff;
    *(uint8_t*)0x7fff001fed08 = 0xff;
    *(uint128_t*)0x7fff001fed00 = 0xffffffffffffffff6a1ee633a774dbfc;

    // 0x14163ff15: mov qword ptr [rdx + r8], r9
    *(uint64_t*)0x7fff001fed00 = v4047;

    // 0x14163ffc3: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v4262;

    // 0x141640051: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v4428;

    // 0x141640062: mov qword ptr [rbp - 0xd8], r13
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v3113;

    // 0x141640092: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xf0;
    *(uint64_t*)0x7fff001fed68 = v4294;

    // 0x1416400e1: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v4619;

    // 0x141640126: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v4355;

    // 0x14164015b: mov qword ptr [rbp - 0x78], r13
    *(uint64_t*)0x7fff001fedb8 = v4777;

    // 0x14164023a: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v5015;

    // 0x141640246: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v5042;

    // 0x141640295: cmp r11d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14164029f: cmp ebx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416402b4: mov qword ptr [r11 + r10], r8
    *(uint8_t*)0x7fff001fed07 = 0x56;
    *(uint8_t*)0x7fff001fed06 = 0x43;
    *(uint8_t*)0x7fff001fed05 = 0xc6;
    *(uint8_t*)0x7fff001fed04 = 0x31;
    *(uint8_t*)0x7fff001fed03 = 0x6c;
    *(uint8_t*)0x7fff001fed02 = 0x92;
    *(uint8_t*)0x7fff001fed01 = 0x6c;
    *(uint64_t*)0x7fff001fed00 = v5182;

    // 0x1416402e9: test eax, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416402f4: cmp r8d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141640307: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141640342: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0xaa;
    *(uint8_t*)0x7fff001fed2e = 0x14;
    *(uint8_t*)0x7fff001fed2d = 0xc0;
    *(uint8_t*)0x7fff001fed2c = 0x96;
    *(uint8_t*)0x7fff001fed2b = 0x23;
    *(uint8_t*)0x7fff001fed2a = 0x95;
    *(uint8_t*)0x7fff001fed29 = 0x5;
    *(uint64_t*)0x7fff001fed28 = v5397;

    // 0x1416403a8: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v5510;

    // 0x141640460: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5573;

    // 0x1416404d7: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xc507f1e74a4a8083;

    // 0x141640520: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5942;

    // 0x1416405f6: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5894;

    // 0x141640642: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6283;

    // 0x1416406dc: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = 0x66;
    *(uint8_t*)0x7fff001fed8e = 0x56;
    *(uint8_t*)0x7fff001fed8d = 0x3f;
    *(uint8_t*)0x7fff001fed8c = 0x9;
    *(uint8_t*)0x7fff001fed8b = 0x7a;
    *(uint8_t*)0x7fff001fed8a = 0x26;
    *(uint8_t*)0x7fff001fed89 = 0x1;
    *(uint64_t*)0x7fff001fed88 = v5447;

    // 0x1416406f2: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v6468;

    // 0x141640703: mov qword ptr [rbp - 8], r12
    *(uint64_t*)0x7fff001fee28 = v6494;

    // 0x14164070b: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6530;

    // 0x14164075b: cmp r8, rax
    *(bytes<0>*)<sym> = t276;

    // 0x141640793: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6686;

    // 0x1416408b5: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v6748;

    // 0x1416408c0: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v7049;

    // 0x1416408dc: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v7074;

    // 0x1416408fe: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v7109;

    // 0x141640917: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7126;

    // 0x141640950: mov qword ptr [r11 + rcx], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v7185;

    // 0x141640957: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7198;

    // 0x141640965: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t277;
    *(uint8_t*)0x7fff001fedc6 = t278;
    *(uint8_t*)0x7fff001fedc5 = t279;
    *(uint8_t*)0x7fff001fedc4 = t280;
    *(uint8_t*)0x7fff001fedc3 = t281;
    *(uint8_t*)0x7fff001fedc2 = t282;
    *(uint8_t*)0x7fff001fedc1 = t283;
    *(uint64_t*)0x7fff001fedc0 = v7227;

    // 0x14164098e: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7299;

    // 0x141640a5d: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7530;

    // 0x141640aaa: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x7bcdcdd25b19a8b4;

    // 0x141640ae3: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0x49;
    *(uint8_t*)0x7fff001fedce = 0x9f;
    *(uint8_t*)0x7fff001fedcd = 0xb9;
    *(uint8_t*)0x7fff001fedcc = 0xcd;
    *(uint8_t*)0x7fff001fedcb = 0x77;
    *(uint8_t*)0x7fff001fedca = 0x2c;
    *(uint8_t*)0x7fff001fedc9 = 0x40;
    *(uint64_t*)0x7fff001fedc8 = v7698;

    // 0x141640b34: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v7824;

    // 0x141640bab: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7976;

    // 0x141640bc2: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8018;

    // 0x141640bc9: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7822;

    // 0x141640bde: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v8062;

    // 0x141640bf1: or eax, r15d
    *(bytes<0>*)<sym> = t284;

    // 0x141640bf4: lea r9d, [rcx + r15]
    *(bytes<0>*)<sym> = t284;

    // 0x141640c21: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v8159;

    // 0x141640c2f: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t285;
    *(uint8_t*)0x7fff001fedde = t286;
    *(uint8_t*)0x7fff001feddd = t287;
    *(uint8_t*)0x7fff001feddc = t288;
    *(uint8_t*)0x7fff001feddb = t289;
    *(uint8_t*)0x7fff001fedda = t290;
    *(uint8_t*)0x7fff001fedd9 = t291;
    *(uint64_t*)0x7fff001fedd8 = v8181;

    // 0x141640c38: mov edx, r15d
    *(bytes<0>*)<sym> = t284;

    // 0x141640c3b: and edx, edi
    *(bytes<0>*)<sym> = t292;

    // 0x141640c3d: and ebx, edi
    *(bytes<0>*)<sym> = t293;

    // 0x141640c50: mov r10d, ecx
    *(bytes<0>*)<sym> = t294;

    // 0x141640c53: and r10d, edi
    *(bytes<0>*)<sym> = t295;

    // 0x141640c56: lea r8d, [rcx + r13]
    *(bytes<0>*)<sym> = t294;

    // 0x141640c5a: or ecx, r13d
    *(bytes<0>*)<sym> = t294;

    // 0x141640c5f: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141640c66: cmp r9d, ebx
    *(bytes<0>*)<sym> = t296;

    // 0x141640c73: and edx, edi
    *(bytes<0>*)<sym> = t297;

    // 0x141640c78: sub r8d, esi
    *(bytes<0>*)<sym> = t298;

    // 0x141640c7b: and edi, r8d
    *(bytes<0>*)<sym> = t299;

    // 0x141640c96: cmp r10d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141640ca0: test r13d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141640cb1: cmp edi, edx
    *(bytes<0>*)<sym> = t300;

    // 0x141640cc9: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x69;
    *(uint8_t*)0x7fff001fee2e = 0x50;
    *(uint8_t*)0x7fff001fee2d = 0xa8;
    *(uint8_t*)0x7fff001fee2c = 0x1c;
    *(uint8_t*)0x7fff001fee2b = 0x16;
    *(uint8_t*)0x7fff001fee2a = 0x88;
    *(uint8_t*)0x7fff001fee29 = 0xe2;
    *(uint64_t*)0x7fff001fee28 = v8437;

    // 0x141640cd4: mov qword ptr [r14], rdx
    *(uint8_t*)0x7fff001fee47 = 0x69;
    *(uint8_t*)0x7fff001fee46 = 0x50;
    *(uint8_t*)0x7fff001fee45 = 0xa8;
    *(uint8_t*)0x7fff001fee44 = 0x1c;
    *(uint8_t*)0x7fff001fee43 = 0x16;
    *(uint8_t*)0x7fff001fee42 = 0x88;
    *(uint8_t*)0x7fff001fee41 = 0xe2;
    *(uint64_t*)0x7fff001fee40 = v8437;

    // 0x141640cde: mov qword ptr [r14 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v8463;

    // 0x141640ce9: mov qword ptr [r14 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t301;
    *(uint8_t*)0x7fff001fee76 = t302;
    *(uint8_t*)0x7fff001fee75 = t303;
    *(uint8_t*)0x7fff001fee74 = t304;
    *(uint8_t*)0x7fff001fee73 = t305;
    *(uint8_t*)0x7fff001fee72 = t306;
    *(uint8_t*)0x7fff001fee71 = t307;
    *(uint64_t*)0x7fff001fee70 = v8478;

    // 0x141640ced: add ecx, esi
    *(bytes<0>*)<sym> = t308;

    // 0x141640cef: neg ecx
    *(bytes<0>*)<sym> = t309;

    // 0x141640cf1: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = t310;

    // 0x141640d19: movzx ecx, r12b
    *(bytes<0>*)<sym> = t311;
    *(bytes<0>*)<sym> = t312;

    // 0x141640d38: mov qword ptr [r14 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t313;
    *(uint8_t*)0x7fff001feece = t314;
    *(uint8_t*)0x7fff001feecd = t315;
    *(uint8_t*)0x7fff001feecc = t316;
    *(uint8_t*)0x7fff001feecb = t317;
    *(uint8_t*)0x7fff001feeca = t318;
    *(uint8_t*)0x7fff001feec9 = t319;
    *(uint64_t*)0x7fff001feec8 = v8607;

    // 0x141640d94: mov qword ptr [r14 + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v8682;

    // 0x141640dac: mov qword ptr [r14 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t320;
    *(uint8_t*)0x7fff001fef2e = t321;
    *(uint8_t*)0x7fff001fef2d = t322;
    *(uint8_t*)0x7fff001fef2c = t323;
    *(uint8_t*)0x7fff001fef2b = t324;
    *(uint8_t*)0x7fff001fef2a = t325;
    *(uint8_t*)0x7fff001fef29 = t326;
    *(uint64_t*)0x7fff001fef28 = v8715;

    // 0x141640e3b: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v8851;

    // 0x141640f31: mov qword ptr [r8 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v9155;

    // 0x141640f69: mov qword ptr [r8 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v9224;

    // 0x141640f8f: mov qword ptr [r9 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t327;
    *(uint8_t*)0x7fff001fef9e = t328;
    *(uint8_t*)0x7fff001fef9d = t329;
    *(uint8_t*)0x7fff001fef9c = t330;
    *(uint8_t*)0x7fff001fef9b = t331;
    *(uint8_t*)0x7fff001fef9a = t332;
    *(uint8_t*)0x7fff001fef99 = t333;
    *(uint64_t*)0x7fff001fef98 = v9270;

    // 0x141640f9d: mov qword ptr [r9 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v9289;

    // 0x141640fe2: mov qword ptr [r9 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v9388;

    // 0x141641017: mov qword ptr [r9 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v9443;

    // 0x14164103f: mov qword ptr [r9 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v9484;

    // 0x1403a662c: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x66;
    *(uint64_t*)0x7fff001fee38 = 0x1403a6631;

    // 0x1403a6639: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x66;
    *(uint64_t*)0x7fff001feff8 = 0x1403a663d;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t334;
    *(uint8_t*)0x7fff001feff6 = t335;
    *(uint8_t*)0x7fff001feff5 = t336;
    *(uint8_t*)0x7fff001feff4 = t337;
    *(uint8_t*)0x7fff001feff3 = t338;
    *(uint8_t*)0x7fff001feff2 = t339;
    *(uint8_t*)0x7fff001feff1 = t340;
    *(uint64_t*)0x7fff001feff0 = v9685;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t341;
    *(uint8_t*)0x7fff001fefee = t342;
    *(uint8_t*)0x7fff001fefed = t343;
    *(uint8_t*)0x7fff001fefec = t344;
    *(uint8_t*)0x7fff001fefeb = t345;
    *(uint8_t*)0x7fff001fefea = t346;
    *(uint8_t*)0x7fff001fefe9 = t347;
    *(uint64_t*)0x7fff001fefe8 = v9693;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t348;
    *(uint8_t*)0x7fff001fefe6 = t349;
    *(uint8_t*)0x7fff001fefe5 = t350;
    *(uint8_t*)0x7fff001fefe4 = t351;
    *(uint8_t*)0x7fff001fefe3 = t352;
    *(uint8_t*)0x7fff001fefe2 = t353;
    *(uint8_t*)0x7fff001fefe1 = t354;
    *(uint64_t*)0x7fff001fefe0 = v9725;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v9723;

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
    *(uint8_t*)0x0 = t355;
    *(uint8_t*)0x0 = t355;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t356;
    *(uint8_t*)0x0 = t356;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t357;
    *(uint8_t*)0x0 = t357;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t358;
    *(uint8_t*)0x0 = t358;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t359;
    *(uint8_t*)0x0 = t359;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t360;
    *(uint8_t*)0x0 = t360;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t361;
    *(uint8_t*)0x0 = t361;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t362;
    *(uint8_t*)0x0 = t362;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t363;
    *(uint8_t*)0x0 = t363;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t364;
    *(uint8_t*)0x0 = t364;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t365;
    *(uint8_t*)0x0 = t365;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t366;
    *(uint8_t*)0x0 = t366;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t367;
    *(uint8_t*)0x0 = t367;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t368;
    *(uint8_t*)0x0 = t368;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t369;
    *(uint8_t*)0x0 = t369;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t370;
    *(uint8_t*)0x0 = t370;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t371;
    *(uint8_t*)0x0 = t371;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t372;
    *(uint8_t*)0x0 = t372;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t373;
    *(uint8_t*)0x0 = t373;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t374;
    *(uint8_t*)0x0 = t374;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t375;
    *(uint8_t*)0x0 = t375;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t376;
    *(uint8_t*)0x0 = t376;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t377;
    *(uint8_t*)0x0 = t377;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t378;
    *(uint8_t*)0x0 = t378;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t379;
    *(uint8_t*)0x0 = t379;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t380;
    *(uint8_t*)0x0 = t380;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t381;
    *(uint8_t*)0x0 = t381;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t382;
    *(uint8_t*)0x0 = t382;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t383;
    *(uint8_t*)0x0 = t383;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t384;
    *(uint8_t*)0x0 = t384;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t385;
    *(uint8_t*)0x0 = t385;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t386;
    *(uint8_t*)0x0 = t386;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t387;
    *(uint8_t*)0x0 = t387;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t388;
    *(uint8_t*)0x0 = t388;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t389;
    *(uint8_t*)0x0 = t389;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t390;
    *(uint8_t*)0x0 = t390;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t391;
    *(uint8_t*)0x0 = t391;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t392;
    *(uint8_t*)0x0 = t392;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t393;
    *(uint8_t*)0x0 = t393;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t394;
    *(uint8_t*)0x0 = t394;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t395;
    *(uint8_t*)0x0 = t395;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t396;
    *(uint8_t*)0x0 = t396;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t397;
    *(uint8_t*)0x0 = t397;
```
