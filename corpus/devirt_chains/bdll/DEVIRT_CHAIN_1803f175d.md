# Devirtualized pseudocode — chain bdll_1803f175d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f175d` |
| seed | `0xd8fc44efebf2c612` |
| insns_emulated | `1138` |
| expected_insns | `1044` |
| halt_reason | `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18000fc0a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 986 |
| raw mem_writes | 1376 |
| stmts after lifting | 2362 |
| constant-only writes before fold | 1347 |
| constant-only writes after fold  | 1347 |
| byte-stores coalesced | 129 |
| stmts killed by DCE | 652 |
| CSE duplicate RHS avoided | 22 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.07 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0xa8cdd738dcfde395
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18000fc0a
```

## CSE common sub-expressions

```
    t1 = (v2861 - v2805)
    t2 = (v3266 ^ v3264)
    t3 = (v3268 * v3264)
    t4 = (v3279 >> 0x3c)
    t5 = (v3288 >> 0x20)
    t6 = (v3290 >> (zext<64>(extract<7:0>(v3281)) & 0x3f))
    t7 = (v3297 ^ v3275)
    t8 = (v3313 ^ v3311)
    t9 = (v3315 * v3311)
   t10 = (v3326 >> 0x3c)
   t11 = (v3335 >> 0x20)
   t12 = (v3337 >> (zext<64>(extract<7:0>(v3328)) & 0x3f))
   t13 = (v3304 * v3264)
   t14 = (v3344 ^ v3322)
   t15 = (v3355 * v3311)
   t16 = (v3351 ^ v3362)
   t17 = (v3375 ^ v3373)
   t18 = (v3388 * v3373)
   t19 = (v3399 >> 0x3c)
   t20 = (v3408 >> 0x20)
   t21 = (v3410 >> (zext<64>(extract<7:0>(v3401)) & 0x3f))
   t22 = (v3424 ^ v3366)
   t23 = (v3417 ^ v3395)
   t24 = (v3433 * v3373)
   t25 = (v3440 ^ v3362)
   t26 = (v3462 ^ v3444)
   t27 = (v3464 | v3426)
   t28 = (v3480 ^ v3478)
   t29 = (v3482 * v3478)
   t30 = (v3493 >> 0x3c)
   t31 = (v3502 >> 0x20)
   t32 = (v3504 >> (zext<64>(extract<7:0>(v3495)) & 0x3f))
   t33 = (v3511 ^ v3489)
   t34 = (v3518 * v3478)
   t35 = (v3525 ^ v3362)
   t36 = (v3536 ^ v3529)
   t37 = (v3538 | v3471)
   t38 = concat(0x0, ((v3568 == 1) ? 0x1 : 0x0))
   t39 = (v3617 ^ v3615)
   t40 = (v3619 * v3615)
   t41 = (v3630 >> 0x3c)
   t42 = (v3639 >> 0x20)
   t43 = (v3641 >> (zext<64>(extract<7:0>(v3632)) & 0x3f))
   t44 = (v3668 ^ v3655)
   t45 = (v3670 * v3655)
   t46 = (v3681 >> 0x3c)
   t47 = (v3690 >> 0x20)
   t48 = (v3692 >> (zext<64>(extract<7:0>(v3683)) & 0x3f))
   t49 = (v3648 ^ v3626)
   t50 = (v3706 * v3615)
   t51 = (v3699 ^ v3677)
   t52 = (v3717 * v3655)
   t53 = (v3713 ^ v3724)
   t54 = (v3735 ^ v3728)
   t55 = (v3759 ^ v3744)
   t56 = (v3761 * v3744)
   t57 = (v3772 >> 0x3c)
   t58 = (v3781 >> 0x20)
   t59 = (v3783 >> (zext<64>(extract<7:0>(v3774)) & 0x3f))
   t60 = (v3790 ^ v3768)
   t61 = (v3797 * v3744)
   t62 = (v3804 ^ v3724)
   t63 = (v3826 ^ v3808)
   t64 = (v3828 | v3737)
   t65 = concat(0xd596696e5ae371, ((v3853 == 1) ? 0x1 : 0x0))
   t66 = (v3859 ^ v3857)
   t67 = (v3861 * v3857)
   t68 = (v3872 >> 0x3c)
   t69 = (v3881 >> 0x20)
   t70 = (v3883 >> (zext<64>(extract<7:0>(v3874)) & 0x3f))
   t71 = (v3890 ^ v3868)
   t72 = (v3897 * v3857)
   t73 = (v3904 ^ v3724)
   t74 = concat(0x0, ((v3930 == 1) ? 0x1 : 0x0))
   t75 = zext<?>(v4081)
   t76 = zext<?>(v4084)
   t77 = zext<?>(v4101)
   t78 = zext<?>(v4104)
   t79 = (v4112 >> 0x1f)
   t80 = zext<?>(v4134)
   t81 = zext<?>(v4137)
   t82 = concat(0x0, ((v4161 == 1) ? 0x1 : 0x0))
   t83 = zext<?>(v4169)
   t84 = (v4172 << 0x1f)
   t85 = (v4174 | v4105)
   t86 = (v4114 >> 0x3e)
   t87 = concat(extract<63:8>(v4170), ((v4211 == 1) ? 0x1 : 0x0))
   t88 = concat(0x0, (((v4161 == 1) ? 0x1 : 0x0) & ((v4211 == 1) ? 0x1 : 0x0)))
   t89 = concat(0x0, ((((v4161 == 1) ? 0x1 : 0x0) & ((v4211 == 1) ? 0x1 : 0x0)) + extract<7:0>(v4188)))
   t90 = zext<?>(v4231)
   t91 = (v4232 << 0x3e)
   t92 = (v4181 & v4241)
   t93 = (v4243 | v4234)
   t94 = (v4421 - v4250)
   t95 = zext<?>(v5005)
   t96 = zext<?>(v5016)
   t97 = zext<?>(v5032)
   t98 = (v5033 << 0x1f)
   t99 = (v5043 | v5017)
  t100 = zext<?>(v5057)
  t101 = concat(extract<63:8>(v5073), (extract<7:0>(v5073) + zext<?>(v5067)))
  t102 = zext<?>(v5084)
  t103 = (v5085 << 0x3e)
  t104 = (v5050 & v4963)
  t105 = (v5094 | v5087)
  t106 = (v5110 - v5101)
  t107 = (v5898 ^ v5896)
  t108 = (v5900 * v5896)
  t109 = (v5911 >> 0x3c)
  t110 = (v5920 >> 0x20)
  t111 = (v5922 >> (zext<64>(extract<7:0>(v5913)) & 0x3f))
  t112 = (v5929 ^ v5907)
  t113 = (v5936 * v5896)
  t114 = (v5943 ^ v3362)
  t115 = (v5985 ^ v5983)
  t116 = (v5987 * v5983)
  t117 = (v5998 >> 0x3c)
  t118 = (v6007 >> 0x20)
  t119 = (v6009 >> (zext<64>(extract<7:0>(v6000)) & 0x3f))
  t120 = (v6023 + v5975)
  t121 = (v6016 ^ v5994)
  t122 = (v6033 * v5983)
  t123 = (v6040 ^ v3724)
  t124 = (v6124 + v6116)
  t125 = zext<?>(v6248)
  t126 = zext<?>(v6257)
  t127 = (v6276 >> 0x1f)
  t128 = concat(0x0, (((~(v6311) & ~(v6315)) == 1) ? 0x1 : 0x0))
  t129 = zext<?>(v6356)
  t130 = zext<?>(v6367)
  t131 = zext<?>(v6376)
  t132 = (v6377 << 0x1f)
  t133 = (v6258 | v6387)
  t134 = zext<?>(v6419)
  t135 = (v6246 >> 0x3e)
  t136 = concat(extract<63:8>(v6420), (((~(v6539) & ~(v6543)) == 1) ? 0x1 : 0x0))
  t137 = zext<?>(v6547)
  t138 = concat(0xc0, ((v6561 == 1) ? 0x1 : 0x0))
  t139 = concat(0x0, ((((~(v6311) & ~(v6315)) == 1) ? 0x1 : 0x0) & ((v6561 == 1) ? 0x1 : 0x0)))
  t140 = concat(0x0, (((((~(v6311) & ~(v6315)) == 1) ? 0x1 : 0x0) & ((v6561 == 1) ? 0x1 : 0x0)) | (((~(v6539) & ~(v6543)) == 1) ? 0x1 : 0x0)))
  t141 = concat(extract<63:8>(v6420), 0x0)
  t142 = concat(extract<63:8>(v6636), (extract<7:0>(v6636) + (((((~(v6311) & ~(v6315)) == 1) ? 0x1 : 0x0) & ((v6561 == 1) ? 0x1 : 0x0)) | (((~(v6539) & ~(v6543)) == 1) ? 0x1 : 0x0))))
  t143 = (v6394 & v6660)
  t144 = zext<?>(v6670)
  t145 = (v6671 << 0x3e)
  t146 = (v6662 | v6673)
  t147 = (v6752 - v6680)
  t148 = (v6844 - v6846)
  t149 = (v6879 - v6881)
  t150 = zext<?>(v6932)
  t151 = zext<?>(v6935)
  t152 = zext<?>(v6945)
  t153 = zext<?>(v6948)
  t154 = zext<?>(v6956)
  t155 = zext<?>(v6964)
  t156 = zext<?>(v6971)
  t157 = zext<?>(v6979)
  t158 = zext<?>(v6986)
  t159 = zext<?>(v6994)
  t160 = zext<?>(v6999)
  t161 = zext<?>(v7010)
  t162 = zext<?>(v7019)
  t163 = zext<?>(v7022)
  t164 = zext<?>(v7030)
  t165 = zext<?>(v7095)
  t166 = zext<?>(v7103)
  t167 = zext<?>(v7111)
  t168 = zext<?>(v7119)
  t169 = zext<?>(v7128)
  t170 = zext<?>(v7136)
  t171 = zext<?>(v7144)
  t172 = zext<?>(v7152)
  t173 = concat(0x0, (((~(v7166) & ~(v7170)) == 1) ? 0x1 : 0x0))
  t174 = zext<?>(v7174)
  t175 = zext<?>(v7179)
  t176 = zext<?>(v7184)
  t177 = zext<?>(v7193)
  t178 = zext<?>(v7202)
  t179 = zext<?>(v7211)
  t180 = zext<?>(v7220)
  t181 = zext<?>(v7225)
  t182 = zext<?>(v7242)
  t183 = zext<?>(v7253)
  t184 = zext<?>(v7261)
  t185 = zext<?>(v7271)
  t186 = zext<?>(v7282)
  t187 = zext<?>(v7293)
  t188 = zext<?>(v7301)
  t189 = zext<?>(v7311)
  t190 = zext<?>(v7319)
  t191 = zext<?>(v7327)
  t192 = concat(0x0, ((v7344 == 1) ? 0x1 : 0x0))
  t193 = concat(0x0, (((~(v7361) & ~(v7365)) == 1) ? 0x1 : 0x0))
  t194 = zext<?>(v7369)
  t195 = zext<?>(v7380)
  t196 = zext<?>(v7385)
  t197 = zext<?>(v7394)
  t198 = (v7403 << 0x15)
  t199 = (v7294 | v7405)
  t200 = concat(0x0, ((v7431 == 1) ? 0x1 : 0x0))
  t201 = zext<?>(v7435)
  t202 = zext<?>(v7438)
  t203 = concat(0x0, ((v7455 == 1) ? 0x1 : 0x0))
  t204 = concat(0x7, ((v7455 == 0) ? 0x1 : 0x0))
  t205 = zext<?>(v7465)
  t206 = zext<?>(v7468)
  t207 = concat(0x0, (((~(v7485) & ~(v7489)) == 1) ? 0x1 : 0x0))
  t208 = zext<?>(v7504)
  t209 = concat(0x0, ((v7511 == 1) ? 0x1 : 0x0))
  t210 = zext<?>(v7515)
  t211 = zext<?>(v7518)
  t212 = zext<?>(v7528)
  t213 = zext<?>(v7538)
  t214 = (v7547 & v7412)
  t215 = (v7556 << 0x2a)
  t216 = (v7549 | v7558)
  t217 = concat(0x0, (((v7431 == 1) ? 0x1 : 0x0) & ((v7344 == 1) ? 0x1 : 0x0)))
  t218 = concat(0x0, (((v7455 == 1) ? 0x1 : 0x0) | (((v7431 == 1) ? 0x1 : 0x0) & ((v7344 == 1) ? 0x1 : 0x0))))
  t219 = concat(0x0, ((((v7455 == 1) ? 0x1 : 0x0) | (((v7431 == 1) ? 0x1 : 0x0) & ((v7344 == 1) ? 0x1 : 0x0))) & ((v7455 == 0) ? 0x1 : 0x0)))
  t220 = concat(0x7, ((v7598 == 1) ? 0x1 : 0x0))
  t221 = concat(0x7, (((v7598 == 1) ? 0x1 : 0x0) & ((((v7455 == 1) ? 0x1 : 0x0) | (((v7431 == 1) ? 0x1 : 0x0) & ((v7344 == 1) ? 0x1 : 0x0))) & ((v7455 == 0) ? 0x1 : 0x0))))
  t222 = concat(0x0, (((v7511 == 1) ? 0x1 : 0x0) & (((~(v7361) & ~(v7365)) == 1) ? 0x1 : 0x0)))
  t223 = concat(0x0, ((((~(v7485) & ~(v7489)) == 1) ? 0x1 : 0x0) | (((v7511 == 1) ? 0x1 : 0x0) & (((~(v7361) & ~(v7365)) == 1) ? 0x1 : 0x0))))
  t224 = concat(0x0, (((((~(v7485) & ~(v7489)) == 1) ? 0x1 : 0x0) | (((v7511 == 1) ? 0x1 : 0x0) & (((~(v7361) & ~(v7365)) == 1) ? 0x1 : 0x0))) & (((v7485 | v7489) == 1) ? 0x1 : 0x0)))
  t225 = concat(0x0, ((v7635 == 1) ? 0x1 : 0x0))
  t226 = concat(0x0, (((v7635 == 1) ? 0x1 : 0x0) & (((((~(v7485) & ~(v7489)) == 1) ? 0x1 : 0x0) | (((v7511 == 1) ? 0x1 : 0x0) & (((~(v7361) & ~(v7365)) == 1) ? 0x1 : 0x0))) & (((v7485 | v7489) == 1) ? 0x1 : 0x0))))
  t227 = concat(0x7fff001ff0, (((~(v7648) & ~(v7652)) == 1) ? 0x1 : 0x0))
  t228 = concat(0x7fff001ff0, ((((~(v7648) & ~(v7652)) == 1) ? 0x1 : 0x0) | (((v7635 == 1) ? 0x1 : 0x0) & (((((~(v7485) & ~(v7489)) == 1) ? 0x1 : 0x0) | (((v7511 == 1) ? 0x1 : 0x0) & (((~(v7361) & ~(v7365)) == 1) ? 0x1 : 0x0))) & (((v7485 | v7489) == 1) ? 0x1 : 0x0)))))
  t229 = concat(0x7fff001ff0, (((((~(v7648) & ~(v7652)) == 1) ? 0x1 : 0x0) | (((v7635 == 1) ? 0x1 : 0x0) & (((((~(v7485) & ~(v7489)) == 1) ? 0x1 : 0x0) | (((v7511 == 1) ? 0x1 : 0x0) & (((~(v7361) & ~(v7365)) == 1) ? 0x1 : 0x0))) & (((v7485 | v7489) == 1) ? 0x1 : 0x0)))) ^ (((v7598 == 1) ? 0x1 : 0x0) & ((((v7455 == 1) ? 0x1 : 0x0) | (((v7431 == 1) ? 0x1 : 0x0) & ((v7344 == 1) ? 0x1 : 0x0))) & ((v7455 == 0) ? 0x1 : 0x0)))))
  t230 = zext<?>(v7775)
  t231 = (v7776 << 0x3f)
  t232 = ((extract<0:0>((v7565 >> 0x3f)) == 0) ? v7565 : (v7565 & (v7565 - 0x8000000000000000)))
  t233 = (v7786 - v7788)
  t234 = (v7790 + v7778)
  t235 = -(v7918)
  t236 = (v7930 + v7918)
  t237 = (v8020 + v5947)
  t238 = (v8371 * v8369)
  t239 = (v8377 >> 0x20)
  t240 = (v8386 >> 0x3c)
  t241 = (v8379 >> (zext<64>(extract<7:0>(v8388)) & 0x3f))
  t242 = (v8395 ^ v8373)
  t243 = (v8402 * v8369)
  t244 = (v8409 ^ v8257)
  t245 = (v8420 * v8413)
  t246 = (v8426 ^ v8422)
  t247 = (v8435 * v8413)
  t248 = (v8441 ^ v8437)
  t249 = (v8450 * v8413)
  t250 = (v8456 ^ v8452)
  t251 = extract<63:56>(v2059)
  t252 = extract<55:48>(v2059)
  t253 = extract<47:40>(v2059)
  t254 = extract<39:32>(v2059)
  t255 = extract<31:24>(v2059)
  t256 = extract<23:16>(v2059)
  t257 = extract<15:8>(v2059)
  t258 = extract<63:56>(v2050)
  t259 = extract<55:48>(v2050)
  t260 = extract<47:40>(v2050)
  t261 = extract<39:32>(v2050)
  t262 = extract<31:24>(v2050)
  t263 = extract<23:16>(v2050)
  t264 = extract<15:8>(v2050)
  t265 = extract<63:56>(v2056)
  t266 = extract<55:48>(v2056)
  t267 = extract<47:40>(v2056)
  t268 = extract<39:32>(v2056)
  t269 = extract<31:24>(v2056)
  t270 = extract<23:16>(v2056)
  t271 = extract<15:8>(v2056)
  t272 = extract<63:56>(v2048)
  t273 = extract<55:48>(v2048)
  t274 = extract<47:40>(v2048)
  t275 = extract<39:32>(v2048)
  t276 = extract<31:24>(v2048)
  t277 = extract<23:16>(v2048)
  t278 = extract<15:8>(v2048)
  t279 = extract<63:56>(v2049)
  t280 = extract<55:48>(v2049)
  t281 = extract<47:40>(v2049)
  t282 = extract<39:32>(v2049)
  t283 = extract<31:24>(v2049)
  t284 = extract<23:16>(v2049)
  t285 = extract<15:8>(v2049)
  t286 = extract<63:56>(v2055)
  t287 = extract<55:48>(v2055)
  t288 = extract<47:40>(v2055)
  t289 = extract<39:32>(v2055)
  t290 = extract<31:24>(v2055)
  t291 = extract<23:16>(v2055)
  t292 = extract<15:8>(v2055)
  t293 = extract<63:56>(v2054)
  t294 = extract<55:48>(v2054)
  t295 = extract<47:40>(v2054)
  t296 = extract<39:32>(v2054)
  t297 = extract<31:24>(v2054)
  t298 = extract<23:16>(v2054)
  t299 = extract<15:8>(v2054)
  t300 = extract<63:56>(v2051)
  t301 = extract<55:48>(v2051)
  t302 = extract<47:40>(v2051)
  t303 = extract<39:32>(v2051)
  t304 = extract<31:24>(v2051)
  t305 = extract<23:16>(v2051)
  t306 = extract<15:8>(v2051)
  t307 = extract<63:56>(v2247)
  t308 = extract<55:48>(v2247)
  t309 = extract<47:40>(v2247)
  t310 = extract<39:32>(v2247)
  t311 = extract<31:24>(v2247)
  t312 = extract<23:16>(v2247)
  t313 = extract<15:8>(v2247)
  t314 = extract<63:56>(v2058)
  t315 = extract<55:48>(v2058)
  t316 = extract<47:40>(v2058)
  t317 = extract<39:32>(v2058)
  t318 = extract<31:24>(v2058)
  t319 = extract<23:16>(v2058)
  t320 = extract<15:8>(v2058)
  t321 = extract<63:56>(v2053)
  t322 = extract<55:48>(v2053)
  t323 = extract<47:40>(v2053)
  t324 = extract<39:32>(v2053)
  t325 = extract<31:24>(v2053)
  t326 = extract<23:16>(v2053)
  t327 = extract<15:8>(v2053)
  t328 = extract<63:56>(v2057)
  t329 = extract<55:48>(v2057)
  t330 = extract<47:40>(v2057)
  t331 = extract<39:32>(v2057)
  t332 = extract<31:24>(v2057)
  t333 = extract<23:16>(v2057)
  t334 = extract<15:8>(v2057)
  t335 = extract<63:56>(v2805)
  t336 = extract<55:48>(v2805)
  t337 = extract<47:40>(v2805)
  t338 = extract<39:32>(v2805)
  t339 = extract<31:24>(v2805)
  t340 = extract<23:16>(v2805)
  t341 = extract<15:8>(v2805)
  t342 = extract<63:56>(v3262)
  t343 = extract<55:48>(v3262)
  t344 = extract<47:40>(v3262)
  t345 = extract<39:32>(v3262)
  t346 = extract<31:24>(v3262)
  t347 = extract<23:16>(v3262)
  t348 = extract<15:8>(v3262)
  t349 = extract<63:56>(v3362)
  t350 = extract<55:48>(v3362)
  t351 = extract<47:40>(v3362)
  t352 = extract<39:32>(v3362)
  t353 = extract<31:24>(v3362)
  t354 = extract<23:16>(v3362)
  t355 = extract<15:8>(v3362)
  t356 = extract<63:56>(v3613)
  t357 = extract<55:48>(v3613)
  t358 = extract<47:40>(v3613)
  t359 = extract<39:32>(v3613)
  t360 = extract<31:24>(v3613)
  t361 = extract<23:16>(v3613)
  t362 = extract<15:8>(v3613)
  t363 = extract<63:56>(v3724)
  t364 = extract<55:48>(v3724)
  t365 = extract<47:40>(v3724)
  t366 = extract<39:32>(v3724)
  t367 = extract<31:24>(v3724)
  t368 = extract<23:16>(v3724)
  t369 = extract<15:8>(v3724)
  t370 = (v3915 - v3922)
  t371 = extract<31:0>(v4077)
  t372 = (v4081 & 0x7fffffff)
  t373 = extract<31:24>(v4084)
  t374 = extract<23:16>(v4084)
  t375 = extract<15:8>(v4084)
  t376 = extract<31:0>((v4077 + v4099))
  t377 = (v4101 & 0x7fffffff)
  t378 = extract<63:56>(v4077)
  t379 = extract<55:48>(v4077)
  t380 = extract<47:40>(v4077)
  t381 = extract<39:32>(v4077)
  t382 = extract<31:24>(v4077)
  t383 = extract<23:16>(v4077)
  t384 = extract<15:8>(v4077)
  t385 = extract<31:0>(v4127)
  t386 = (v4134 & 0x7fffffff)
  t387 = extract<31:24>(v4137)
  t388 = extract<23:16>(v4137)
  t389 = extract<15:8>(v4137)
  t390 = (v4104 - 0x100)
  t391 = extract<31:0>((v4167 + v4127))
  t392 = extract<63:56>(v4188)
  t393 = extract<55:48>(v4188)
  t394 = extract<47:40>(v4188)
  t395 = extract<39:32>(v4188)
  t396 = extract<31:24>(v4188)
  t397 = extract<23:16>(v4188)
  t398 = extract<15:8>(v4188)
  t399 = (v4169 & 0x7fffffff)
  t400 = ((((v4161 == 1) ? 0x1 : 0x0) & ((v4211 == 1) ? 0x1 : 0x0)) + extract<7:0>(v4188))
  t401 = zext<?>(v4230)
  t402 = extract<63:56>(v4283)
  t403 = extract<55:48>(v4283)
  t404 = extract<47:40>(v4283)
  t405 = extract<39:32>(v4283)
  t406 = extract<31:24>(v4283)
  t407 = extract<23:16>(v4283)
  t408 = extract<15:8>(v4283)
  t409 = extract<63:56>(v4296)
  t410 = extract<55:48>(v4296)
  t411 = extract<47:40>(v4296)
  t412 = extract<39:32>(v4296)
  t413 = extract<31:24>(v4296)
  t414 = extract<23:16>(v4296)
  t415 = extract<15:8>(v4296)
  t416 = extract<63:56>(v4309)
  t417 = extract<55:48>(v4309)
  t418 = extract<47:40>(v4309)
  t419 = extract<39:32>(v4309)
  t420 = extract<31:24>(v4309)
  t421 = extract<23:16>(v4309)
  t422 = extract<15:8>(v4309)
  t423 = extract<63:56>(v4324)
  t424 = extract<55:48>(v4324)
  t425 = extract<47:40>(v4324)
  t426 = extract<39:32>(v4324)
  t427 = extract<31:24>(v4324)
  t428 = extract<23:16>(v4324)
  t429 = extract<15:8>(v4324)
  t430 = extract<63:56>(v4337)
  t431 = extract<55:48>(v4337)
  t432 = extract<47:40>(v4337)
  t433 = extract<39:32>(v4337)
  t434 = extract<31:24>(v4337)
  t435 = extract<23:16>(v4337)
  t436 = extract<15:8>(v4337)
  t437 = (extract<31:0>(v5003) + 0xd8)
  t438 = (v5005 & 0x7fffffff)
  t439 = (v5016 - v4084)
  t440 = (extract<31:0>(v4127) + zext<?>(v5026))
  t441 = (v5032 & 0x7fffffff)
  t442 = (v5057 - v4137)
  t443 = (extract<7:0>(v5073) + zext<?>(v5067))
  t444 = zext<?>(v5083)
  t445 = extract<63:56>(v5947)
  t446 = extract<55:48>(v5947)
  t447 = extract<47:40>(v5947)
  t448 = extract<39:32>(v5947)
  t449 = extract<31:24>(v5947)
  t450 = extract<23:16>(v5947)
  t451 = extract<15:8>(v5947)
  t452 = (0x400 + extract<31:0>(v6246))
  t453 = (v6248 & 0x7fffffff)
  t454 = (0x400 - v6257)
  t455 = extract<31:0>(v6278)
  t456 = (v6356 + extract<31:0>(v6317))
  t457 = (v6367 + 0xc000)
  t458 = (v6376 & 0x7fffffff)
  t459 = (0xc000 - v6419)
  t460 = (extract<31:0>(v6278) + extract<31:0>(v6317))
  t461 = (v6547 & 0x7fffffff)
  t462 = (extract<7:0>(v6636) + (((((~(v6311) & ~(v6315)) == 1) ? 0x1 : 0x0) & ((v6561 == 1) ? 0x1 : 0x0)) | (((~(v6539) & ~(v6543)) == 1) ? 0x1 : 0x0)))
  t463 = zext<?>(v6669)
  t464 = extract<63:56>(v6860)
  t465 = extract<55:48>(v6860)
  t466 = extract<47:40>(v6860)
  t467 = extract<39:32>(v6860)
  t468 = extract<31:24>(v6860)
  t469 = extract<23:16>(v6860)
  t470 = extract<15:8>(v6860)
  t471 = extract<31:0>(v6881)
  t472 = (v6932 & 0xffc00)
  t473 = (v6945 & 0x3ff)
  t474 = (v6935 >> 0xa)
  t475 = (v6956 * 0x3e1)
  t476 = (v6964 << 0xa)
  t477 = (v6948 * 0x2c0)
  t478 = (v6979 << 0xa)
  t479 = (v6948 * 0x3e1)
  t480 = (v6986 + v6994)
  t481 = (v6999 + v6971)
  t482 = (v7019 >> 0x14)
  t483 = (v7022 & 0x3ff)
  t484 = extract<63:56>(v7038)
  t485 = extract<55:48>(v7038)
  t486 = extract<47:40>(v7038)
  t487 = extract<39:32>(v7038)
  t488 = extract<31:24>(v7038)
  t489 = extract<23:16>(v7038)
  t490 = extract<15:8>(v7038)
  t491 = (v6999 & 0xfffff)
  t492 = (0xfffff & v7010)
  t493 = (v7010 & 0x9d443)
  t494 = (v7111 + v7111)
  t495 = (v6979 >> 0xa)
  t496 = (v6964 >> 0xa)
  t497 = (extract<31:0>(v6881) >> 0x1e)
  t498 = (v7144 * 0xf8400)
  t499 = (v6994 - v7095)
  t500 = (v6948 * 0x76d)
  t501 = (v6956 * 0xdb6c0)
  t502 = (v7179 + v7174)
  t503 = (v7184 + v7128)
  t504 = (v7152 + v7136)
  t505 = (v7202 + v7193)
  t506 = (v7030 * 0xb03e1)
  t507 = (v7211 + v7220)
  t508 = (v7103 - v7095)
  t509 = ((v7225 + extract<31:0>(v7172)) + zext<?>(v7236))
  t510 = (v7242 << 0x14)
  t511 = (v7253 | v7103)
  t512 = (v7261 + 0x19d443)
  t513 = (v7271 - v7119)
  t514 = (v7282 & 0x1fffff)
  t515 = (v7271 & 0x1fffff)
  t516 = (v7242 >> 0x1)
  t517 = (v7311 & 0x7ff)
  t518 = (v7242 & 0xe61)
  t519 = (v7301 - 0x19d443)
  t520 = (v7293 - v7301)
  t521 = (v7319 + extract<31:0>(v7350))
  t522 = extract<31:0>((v7370 + v7378))
  t523 = (v7380 - v7327)
  t524 = (v7385 - extract<31:0>(v7367))
  t525 = extract<31:0>(v7433)
  t526 = (v7435 & extract<31:0>(v7350))
  t527 = (v7380 - 0x730)
  t528 = extract<31:0>(v7461)
  t529 = (v7465 | v7438)
  t530 = (v7394 - v7380)
  t531 = (v7327 + extract<31:0>(v7367))
  t532 = extract<31:0>(v7513)
  t533 = (v7515 & extract<31:0>(v7367))
  t534 = (v7518 | extract<31:0>(v7491))
  t535 = (v7468 - v7528)
  t536 = (v7538 - v7468)
  t537 = extract<63:56>(v6766)
  t538 = extract<55:48>(v6766)
  t539 = extract<47:40>(v6766)
  t540 = extract<39:32>(v6766)
  t541 = extract<31:24>(v6766)
  t542 = extract<23:16>(v6766)
  t543 = extract<15:8>(v6766)
  t544 = extract<63:56>(v7680)
  t545 = extract<55:48>(v7680)
  t546 = extract<47:40>(v7680)
  t547 = extract<39:32>(v7680)
  t548 = extract<31:24>(v7680)
  t549 = extract<23:16>(v7680)
  t550 = extract<15:8>(v7680)
  t551 = extract<63:56>(v7719)
  t552 = extract<55:48>(v7719)
  t553 = extract<47:40>(v7719)
  t554 = extract<39:32>(v7719)
  t555 = extract<31:24>(v7719)
  t556 = extract<23:16>(v7719)
  t557 = extract<15:8>(v7719)
  t558 = (((((~(v7648) & ~(v7652)) == 1) ? 0x1 : 0x0) | (((v7635 == 1) ? 0x1 : 0x0) & (((((~(v7485) & ~(v7489)) == 1) ? 0x1 : 0x0) | (((v7511 == 1) ? 0x1 : 0x0) & (((~(v7361) & ~(v7365)) == 1) ? 0x1 : 0x0))) & (((v7485 | v7489) == 1) ? 0x1 : 0x0)))) ^ (((v7598 == 1) ? 0x1 : 0x0) & ((((v7455 == 1) ? 0x1 : 0x0) | (((v7431 == 1) ? 0x1 : 0x0) & ((v7344 == 1) ? 0x1 : 0x0))) & ((v7455 == 0) ? 0x1 : 0x0))))
  t559 = zext<?>(v7774)
  t560 = extract<63:56>(v7934)
  t561 = extract<55:48>(v7934)
  t562 = extract<47:40>(v7934)
  t563 = extract<39:32>(v7934)
  t564 = extract<31:24>(v7934)
  t565 = extract<23:16>(v7934)
  t566 = extract<15:8>(v7934)
  t567 = extract<63:56>(v8293)
  t568 = extract<55:48>(v8293)
  t569 = extract<47:40>(v8293)
  t570 = extract<39:32>(v8293)
  t571 = extract<31:24>(v8293)
  t572 = extract<23:16>(v8293)
  t573 = extract<15:8>(v8293)
  t574 = extract<63:56>(v8251)
  t575 = extract<55:48>(v8251)
  t576 = extract<47:40>(v8251)
  t577 = extract<39:32>(v8251)
  t578 = extract<31:24>(v8251)
  t579 = extract<23:16>(v8251)
  t580 = extract<15:8>(v8251)
  t581 = extract<63:56>(v8285)
  t582 = extract<55:48>(v8285)
  t583 = extract<47:40>(v8285)
  t584 = extract<39:32>(v8285)
  t585 = extract<31:24>(v8285)
  t586 = extract<23:16>(v8285)
  t587 = extract<15:8>(v8285)
  t588 = (v8443 & v8428)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1801315ad: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180c4ab32: mov rbp, rsp
    rbp = v2783;

    // 0x180c4ab3c: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x180c4ab48: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x180c4ab50: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v2744;

    // 0x180c4ab89: sub rsi, rcx
    rsi = t1;

    // 0x180c4ab9e: mov rax, rdx
    rax = v2818;

    // 0x180c4aba1: mov r8, rdx
    r8 = v2818;

    // 0x180c4aba4: xor r8, rdi
    r8 = v2886;

    // 0x180c4abab: mov rcx, r8
    rcx = v2899;

    // 0x180c4abb2: mov rsi, r8
    rsi = v2899;

    // 0x180c4abc9: mov r9, rdx
    r9 = v2818;

    // 0x180c4abcc: xor r9, r8
    r9 = v2935;

    // 0x180c4abd3: mov rcx, r9
    rcx = v2946;

    // 0x180c4abda: mov rdx, r9
    rdx = v2946;

    // 0x180c4abe1: shr rdx, cl
    rdx = v2961;

    // 0x180c4ac16: mov r8, rax
    r8 = v2888;

    // 0x180c4ac1d: xor r8, rsi
    r8 = v3026;

    // 0x180c4ac24: mov rcx, r8
    rcx = v3048;

    // 0x180c4ac2b: mov r9, r8
    r9 = v3048;

    // 0x180c4ac68: mov r9, rax
    r9 = v2888;

    // 0x180c4ac6b: xor r9, rsi
    r9 = v3135;

    // 0x180c4ac72: mov rcx, r9
    rcx = v3146;

    // 0x180c4ac79: mov r11, r9
    r11 = v3146;

    // 0x180c4acc0: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180c4accf: mov r11, rax
    r11 = v3262;

    // 0x180c4acd2: xor r11, r9
    r11 = t2;

    // 0x180c4acd5: imul r11, r9
    r11 = t3;

    // 0x180c4acd9: mov rcx, r11
    rcx = v3275;

    // 0x180c4acdc: shr rcx, 0x3c
    rcx = t4;

    // 0x180c4ace0: mov rsi, r11
    rsi = v3275;

    // 0x180c4ace3: shr rsi, 0x20
    rsi = t5;

    // 0x180c4ace7: shr rsi, cl
    rsi = t6;

    // 0x180c4acea: xor rsi, r11
    rsi = t7;

    // 0x180c4acf7: mov rbx, rax
    rbx = v3262;

    // 0x180c4acfa: xor rbx, r11
    rbx = t8;

    // 0x180c4acfd: imul rbx, r11
    rbx = t9;

    // 0x180c4ad01: mov rcx, rbx
    rcx = v3322;

    // 0x180c4ad04: shr rcx, 0x3c
    rcx = t10;

    // 0x180c4ad08: mov rdx, rbx
    rdx = v3322;

    // 0x180c4ad0b: shr rdx, 0x20
    rdx = t11;

    // 0x180c4ad0f: shr rdx, cl
    rdx = t12;

    // 0x180c4ad12: imul rsi, r9
    rsi = t13;

    // 0x180c4ad16: xor rdx, rbx
    rdx = t14;

    // 0x180c4ad19: imul rdx, r11
    rdx = t15;

    // 0x180c4ad1d: xor rsi, rdx
    rsi = t16;

    // 0x180c4ad2a: mov r11, rax
    r11 = v3262;

    // 0x180c4ad31: xor r11, r9
    r11 = t17;

    // 0x180c4ad34: imul r11, r9
    r11 = t18;

    // 0x180c4ad38: mov rcx, r11
    rcx = v3395;

    // 0x180c4ad3b: shr rcx, 0x3c
    rcx = t19;

    // 0x180c4ad3f: mov rbx, r11
    rbx = v3395;

    // 0x180c4ad42: shr rbx, 0x20
    rbx = t20;

    // 0x180c4ad46: shr rbx, cl
    rbx = t21;

    // 0x180c4ad53: xor rcx, rsi
    rcx = t22;

    // 0x180c4ad56: xor rbx, r11
    rbx = t23;

    // 0x180c4ad59: imul rbx, r9
    rbx = t24;

    // 0x180c4ad5d: xor rbx, rdx
    rbx = t25;

    // 0x180c4ad6e: xor r9, rbx
    r9 = t26;

    // 0x180c4ad71: or r9, rcx
    r9 = t27;

    // 0x180c4ad7e: mov r11, rax
    r11 = v3262;

    // 0x180c4ad81: xor r11, rsi
    r11 = t28;

    // 0x180c4ad84: imul r11, rsi
    r11 = t29;

    // 0x180c4ad88: mov rcx, r11
    rcx = v3489;

    // 0x180c4ad8b: shr rcx, 0x3c
    rcx = t30;

    // 0x180c4ad8f: mov rbx, r11
    rbx = v3489;

    // 0x180c4ad92: shr rbx, 0x20
    rbx = t31;

    // 0x180c4ad96: shr rbx, cl
    rbx = t32;

    // 0x180c4ad99: xor rbx, r11
    rbx = t33;

    // 0x180c4ad9c: imul rbx, rsi
    rbx = t34;

    // 0x180c4ada0: xor rbx, rdx
    rbx = t35;

    // 0x180c4adad: xor rcx, rbx
    rcx = t36;

    // 0x180c4adb0: mov rdx, r14
    rdx = v2820;

    // 0x180c4adba: or rcx, r9
    rcx = t37;

    // 0x180c4adbd: sete bl
    rbx = t38;

    // 0x180c4ade1: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x180c4adf3: mov r14, rax
    r14 = v3613;

    // 0x180c4adf6: xor r14, r11
    r14 = t39;

    // 0x180c4adf9: imul r14, r11
    r14 = t40;

    // 0x180c4adfd: mov rcx, r14
    rcx = v3626;

    // 0x180c4ae00: shr rcx, 0x3c
    rcx = t41;

    // 0x180c4ae04: mov r9, r14
    r9 = v3626;

    // 0x180c4ae07: shr r9, 0x20
    r9 = t42;

    // 0x180c4ae0b: shr r9, cl
    r9 = t43;

    // 0x180c4ae1f: mov r12, rax
    r12 = v3613;

    // 0x180c4ae22: xor r12, r15
    r12 = t44;

    // 0x180c4ae25: imul r12, r15
    r12 = t45;

    // 0x180c4ae29: mov rcx, r12
    rcx = v3677;

    // 0x180c4ae2c: shr rcx, 0x3c
    rcx = t46;

    // 0x180c4ae30: mov r13, r12
    r13 = v3677;

    // 0x180c4ae33: shr r13, 0x20
    r13 = t47;

    // 0x180c4ae37: shr r13, cl
    r13 = t48;

    // 0x180c4ae3a: xor r9, r14
    r9 = t49;

    // 0x180c4ae3d: imul r9, r11
    r9 = t50;

    // 0x180c4ae41: xor r13, r12
    r13 = t51;

    // 0x180c4ae44: imul r13, r15
    r13 = t52;

    // 0x180c4ae48: xor r9, r13
    r9 = t53;

    // 0x180c4ae55: xor r11, r9
    r11 = t54;

    // 0x180c4ae62: mov r12, rax
    r12 = v3613;

    // 0x180c4ae6c: mov r14, rax
    r14 = v3613;

    // 0x180c4ae6f: xor r14, r9
    r14 = t55;

    // 0x180c4ae72: imul r14, r9
    r14 = t56;

    // 0x180c4ae76: mov rcx, r14
    rcx = v3768;

    // 0x180c4ae79: shr rcx, 0x3c
    rcx = t57;

    // 0x180c4ae7d: mov r15, r14
    r15 = v3768;

    // 0x180c4ae80: shr r15, 0x20
    r15 = t58;

    // 0x180c4ae84: shr r15, cl
    r15 = t59;

    // 0x180c4ae87: xor r15, r14
    r15 = t60;

    // 0x180c4ae8a: imul r15, r9
    r15 = t61;

    // 0x180c4ae8e: xor r15, r13
    r15 = t62;

    // 0x180c4aea2: xor rcx, r15
    rcx = t63;

    // 0x180c4aeac: or rcx, r11
    rcx = t64;

    // 0x180c4aeaf: sete r9b
    r9 = t65;

    // 0x180c4aebd: mov r14, r12
    r14 = v3746;

    // 0x180c4aec0: xor r14, r11
    r14 = t66;

    // 0x180c4aec3: imul r14, r11
    r14 = t67;

    // 0x180c4aec7: mov rcx, r14
    rcx = v3868;

    // 0x180c4aeca: shr rcx, 0x3c
    rcx = t68;

    // 0x180c4aece: mov r15, r14
    r15 = v3868;

    // 0x180c4aed1: shr r15, 0x20
    r15 = t69;

    // 0x180c4aed5: shr r15, cl
    r15 = t70;

    // 0x180c4aed8: xor r15, r14
    r15 = t71;

    // 0x180c4aedb: imul r15, r11
    r15 = t72;

    // 0x180c4aee2: xor r15, r13
    r15 = t73;

    // 0x180c4aef8: sete r11b
    r11 = t74;

    // 0x180c4af0a: or r8, qword ptr [rbp - 0x20]
    r8 = v3133;

    // 0x180c4af1c: or r10, rcx
    r10 = v3970;

    // 0x180c4af2e: or rcx, r10
    rcx = v4010;

    // 0x180c4af38: or rdi, r11
    rdi = v3963;

    // 0x180c4af3b: or rdi, rcx
    rdi = v4030;

    // 0x180c4af48: imul rcx, rdi
    rcx = v4044;

    // 0x180c4af59: mov r8, qword ptr [rbp - 0xd8]
    r8 = v2673;

    // 0x180c4af60: imul rdx, qword ptr [r8 + 0xc0]
    rdx = v2398;

    // 0x180c4af6f: mov rsi, qword ptr [r8 + 0xa0]
    rsi = v2055;

    // 0x180c4af7b: mov eax, esi
    rax = t75;

    // 0x180c4af7d: and eax, edi
    rax = t76;

    // 0x180c4af87: lea edx, [rsi + rcx]
    rdx = t77;

    // 0x180c4af8a: and edx, edi
    rdx = t78;

    // 0x180c4af8c: mov rbx, rsi
    rbx = v4077;

    // 0x180c4af8f: mov r13, rsi
    r13 = v4077;

    // 0x180c4af96: shr rbx, 0x1f
    rbx = t79;

    // 0x180c4af9a: mov eax, ebx
    rax = t80;

    // 0x180c4af9c: and eax, edi
    rax = t81;

    // 0x180c4afa5: setb sil
    rsi = t82;

    // 0x180c4afa9: lea ecx, [rsi + rbx]
    rcx = t83;

    // 0x180c4afac: mov r15, rcx
    r15 = v4170;

    // 0x180c4afaf: shl r15, 0x1f
    r15 = t84;

    // 0x180c4afb3: or r15, rdx
    r15 = t85;

    // 0x180c4afb6: shr r13, 0x3e
    r13 = t86;

    // 0x180c4afc4: sete cl
    rcx = t87;

    // 0x180c4afc7: and sil, cl
    rsi = t88;

    // 0x180c4afca: add sil, r13b
    rsi = t89;

    // 0x180c4afcd: movzx ecx, sil
    rcx = t90;

    // 0x180c4afd1: shl rcx, 0x3e
    rcx = t91;

    // 0x180c4afdf: and r15, rax
    r15 = t92;

    // 0x180c4afe2: or r15, rcx
    r15 = t93;

    // 0x180c4afe5: mov rcx, qword ptr [r8]
    rcx = v2710;

    // 0x180c4afef: mov rcx, qword ptr [r8 + 0x50]
    rcx = v2234;

    // 0x180c4affa: mov rcx, qword ptr [r8 + 0x78]
    rcx = v2048;

    // 0x180c4b005: mov rcx, qword ptr [r8 + 0x80]
    rcx = v2049;

    // 0x180c4b013: mov rcx, qword ptr [r8 + 0xb8]
    rcx = v2054;

    // 0x180c4b025: mov rcx, qword ptr [r8 + 0x120]
    rcx = v2058;

    // 0x180c4b033: mov rcx, qword ptr [r8 + 0x178]
    rcx = v2057;

    // 0x180c4b04f: mov rax, qword ptr [r8 + 0x198]
    rax = v2729;

    // 0x180c4b05a: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v2805;

    // 0x180c4b061: mov rax, qword ptr [rbp - 0x10]
    rax = v2871;

    // 0x180c4b08e: sub r12, r15
    r12 = t94;

    // 0x180c4b09c: mov r12, rsi
    r12 = v4322;

    // 0x180c4b0b9: mov rax, r9
    rax = v4380;

    // 0x180c4b0c7: mov rdi, r12
    rdi = v4448;

    // 0x180c4b0d1: mov r8, rdi
    r8 = v4523;

    // 0x180c4b0fc: mov rsi, r12
    rsi = v4448;

    // 0x180c4b103: mov r8, rsi
    r8 = v4606;

    // 0x180c4b154: mov r13, r12
    r13 = v4448;

    // 0x180c4b162: mov r8, qword ptr [rbp - 0x38]
    r8 = v4523;

    // 0x180c4b181: mov r8, r12
    r8 = v4448;

    // 0x180c4b1e7: mov rax, qword ptr [rbp - 0x68]
    rax = v4431;

    // 0x180c4b1ef: mov rax, qword ptr [rbp - 0x48]
    rax = v4077;

    // 0x180c4b1f3: add eax, 0xd8
    rax = t95;

    // 0x180c4b1fd: and eax, esi
    rax = t96;

    // 0x180c4b202: adc ebx, 0
    rbx = t97;

    // 0x180c4b205: mov ecx, ebx
    rcx = t97;

    // 0x180c4b207: shl rbx, 0x1f
    rbx = t98;

    // 0x180c4b20b: or rbx, rax
    rbx = t99;

    // 0x180c4b20e: and ecx, esi
    rcx = t100;

    // 0x180c4b213: mov rax, qword ptr [rbp - 0x70]
    rax = v4188;

    // 0x180c4b217: adc al, 0
    rax = t101;

    // 0x180c4b219: movzx eax, al
    rax = t102;

    // 0x180c4b21c: shl rax, 0x3e
    rax = t103;

    // 0x180c4b220: and rbx, rdx
    rbx = t104;

    // 0x180c4b223: or rbx, rax
    rbx = t105;

    // 0x180c4b22d: mov rax, r9
    rax = v5108;

    // 0x180c4b230: sub rax, rbx
    rax = t106;

    // 0x180c4b233: mov r11, qword ptr [rbp - 0x18]
    r11 = v2848;

    // 0x180c4b249: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v2820;

    // 0x180c4b253: mov r8, qword ptr [rbp - 0xd0]
    r8 = v4270;

    // 0x180c4b25d: mov rcx, r9
    rcx = v5141;

    // 0x180c4b277: add rax, rdx
    rax = v5173;

    // 0x180c4b299: mov rcx, r9
    rcx = v5141;

    // 0x180c4b2b3: add rax, rdx
    rax = v5237;

    // 0x180c4b2ec: add rax, rcx
    rax = v5299;

    // 0x180c4b307: mov rdx, rcx
    rdx = v5317;

    // 0x180c4b30a: mov r10, rcx
    r10 = v5317;

    // 0x180c4b30d: xor rdx, rax
    rdx = v5319;

    // 0x180c4b314: mov rcx, rdx
    rcx = v5332;

    // 0x180c4b31b: mov rsi, rdx
    rsi = v5332;

    // 0x180c4b332: mov r9, r10
    r9 = v5323;

    // 0x180c4b335: xor r9, r8
    r9 = v5368;

    // 0x180c4b33c: mov rcx, r9
    rcx = v5379;

    // 0x180c4b343: mov rdx, r9
    rdx = v5379;

    // 0x180c4b34a: shr rdx, cl
    rdx = v5394;

    // 0x180c4b365: mov r9, r10
    r9 = v5323;

    // 0x180c4b368: mov r14, r10
    r14 = v5323;

    // 0x180c4b36b: xor r9, r8
    r9 = v5430;

    // 0x180c4b372: mov rcx, r9
    rcx = v5443;

    // 0x180c4b379: mov r10, r9
    r10 = v5443;

    // 0x180c4b3b1: mov r9, r14
    r9 = v5434;

    // 0x180c4b3bb: xor r9, rsi
    r9 = v5509;

    // 0x180c4b3c2: mov rcx, r9
    rcx = v5531;

    // 0x180c4b3c9: mov r10, r9
    r10 = v5531;

    // 0x180c4b3fd: mov r9, r14
    r9 = v5434;

    // 0x180c4b400: xor r9, r8
    r9 = v5603;

    // 0x180c4b407: mov rcx, r9
    rcx = v5614;

    // 0x180c4b40e: mov r10, r9
    r10 = v5614;

    // 0x180c4b441: mov rdx, r11
    rdx = v5120;

    // 0x180c4b454: sub rsi, rax
    rsi = v5717;

    // 0x180c4b45b: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3115;

    // 0x180c4b46b: mov r9, rdx
    r9 = v5742;

    // 0x180c4b478: mov r8, qword ptr [rbp - 0x60]
    r8 = v2888;

    // 0x180c4b47c: xor r8, rdx
    r8 = v5751;

    // 0x180c4b483: mov rcx, r8
    rcx = v5762;

    // 0x180c4b48a: mov r10, r8
    r10 = v5762;

    // 0x180c4b498: mov r9, qword ptr [rbp - 0x50]
    r9 = v3217;

    // 0x180c4b4b8: add rsi, rax
    rsi = v5693;

    // 0x180c4b4bb: mov rcx, r10
    rcx = v5824;

    // 0x180c4b4be: sub rcx, rsi
    rcx = v5850;

    // 0x180c4b4d2: add rax, rsi
    rax = v5842;

    // 0x180c4b4df: sub rsi, rax
    rsi = v5882;

    // 0x180c4b4f4: mov r8, qword ptr [rbp - 0x58]
    r8 = v3262;

    // 0x180c4b4f8: xor r8, rdx
    r8 = t107;

    // 0x180c4b4fb: imul r8, rdx
    r8 = t108;

    // 0x180c4b4ff: mov rcx, r8
    rcx = v5907;

    // 0x180c4b502: shr rcx, 0x3c
    rcx = t109;

    // 0x180c4b506: mov r9, r8
    r9 = v5907;

    // 0x180c4b509: shr r9, 0x20
    r9 = t110;

    // 0x180c4b50d: shr r9, cl
    r9 = t111;

    // 0x180c4b510: xor r9, r8
    r9 = t112;

    // 0x180c4b513: imul r9, rdx
    r9 = t113;

    // 0x180c4b517: xor r9, qword ptr [rbp - 0x78]
    r9 = t114;

    // 0x180c4b522: mov rdx, r9
    rdx = v5947;

    // 0x180c4b525: sub rdx, rax
    rdx = v5965;

    // 0x180c4b528: sub rdx, rsi
    rdx = v5967;

    // 0x180c4b535: mov r10, qword ptr [rbp - 0x130]
    r10 = v3613;

    // 0x180c4b53c: xor r10, r9
    r10 = t115;

    // 0x180c4b53f: imul r10, r9
    r10 = t116;

    // 0x180c4b543: mov rcx, r10
    rcx = v5994;

    // 0x180c4b546: shr rcx, 0x3c
    rcx = t117;

    // 0x180c4b54a: mov r8, r10
    r8 = v5994;

    // 0x180c4b54d: shr r8, 0x20
    r8 = t118;

    // 0x180c4b551: shr r8, cl
    r8 = t119;

    // 0x180c4b55e: add rcx, rdx
    rcx = t120;

    // 0x180c4b561: xor r8, r10
    r8 = t121;

    // 0x180c4b564: imul r8, r9
    r8 = t122;

    // 0x180c4b568: xor r8, qword ptr [rbp - 0x138]
    r8 = t123;

    // 0x180c4b57b: add rdx, rax
    rdx = v5874;

    // 0x180c4b57e: sub r8, rax
    r8 = v6044;

    // 0x180c4b581: sub r8, rsi
    r8 = v6065;

    // 0x180c4b584: sub r8, rcx
    r8 = v6073;

    // 0x180c4b591: sub rax, rdx
    rax = v6089;

    // 0x180c4b5a0: sub r8, rax
    r8 = v6081;

    // 0x180c4b5ad: add rcx, r8
    rcx = t124;

    // 0x180c4b5b0: add rdx, qword ptr [rbp - 0xe0]
    rdx = v4257;

    // 0x180c4b5b7: add rdx, rax
    rdx = v6134;

    // 0x180c4b5cf: add rax, rcx
    rax = v6152;

    // 0x180c4b5e7: mov rax, rdi
    rax = v5126;

    // 0x180c4b600: mov r12, qword ptr [rbp - 0x128]
    r12 = v4337;

    // 0x180c4b607: add r11d, r12d
    r11 = t125;

    // 0x180c4b60a: and r11d, esi
    r11 = t126;

    // 0x180c4b612: mov r10, rdi
    r10 = v5126;

    // 0x180c4b619: mov r13, r12
    r13 = v6246;

    // 0x180c4b61c: shr r13, 0x1f
    r13 = t127;

    // 0x180c4b633: seta r14b
    r14 = t128;

    // 0x180c4b643: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4523;

    // 0x180c4b64b: lea edx, [r10 + r13]
    rdx = t129;

    // 0x180c4b64f: add edx, r8d
    rdx = t129;

    // 0x180c4b652: add edx, r14d
    rdx = t130;

    // 0x180c4b655: add edx, ecx
    rdx = t131;

    // 0x180c4b657: mov ecx, edx
    rcx = t131;

    // 0x180c4b659: shl rdx, 0x1f
    rdx = t132;

    // 0x180c4b65d: or r11, rdx
    r11 = t133;

    // 0x180c4b660: mov rdx, rdi
    rdx = v5126;

    // 0x180c4b667: mov r9, qword ptr [rbp - 0x108]
    r9 = v4814;

    // 0x180c4b671: and ecx, ebx
    rcx = t134;

    // 0x180c4b67b: shr r12, 0x3e
    r12 = t135;

    // 0x180c4b67f: mov rdi, rsi
    rdi = v6344;

    // 0x180c4b6b5: seta cl
    rcx = t136;

    // 0x180c4b6b8: add r13d, r14d
    r13 = t137;

    // 0x180c4b6c2: sete sil
    rsi = t138;

    // 0x180c4b6c6: and r14b, sil
    r14 = t139;

    // 0x180c4b6c9: or r14b, cl
    r14 = t140;

    // 0x180c4b6ce: seta cl
    rcx = t141;

    // 0x180c4b6e2: add r12b, byte ptr [rbp - 0x120]
    r12 = v6445;

    // 0x180c4b6e9: add r12b, byte ptr [rbp - 0x78]
    r12 = v6620;

    // 0x180c4b6ed: add r12b, bl
    r12 = v6628;

    // 0x180c4b6f0: add r12b, r14b
    r12 = t142;

    // 0x180c4b6f3: sub r12b, r15b
    r12 = t142;

    // 0x180c4b700: and r11, rcx
    r11 = t143;

    // 0x180c4b703: movzx eax, r12b
    rax = t144;

    // 0x180c4b707: shl rax, 0x3e
    rax = t145;

    // 0x180c4b70b: or r11, rax
    r11 = t146;

    // 0x180c4b70e: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6099;

    // 0x180c4b712: or rcx, qword ptr [rbp - 0xa0]
    rcx = v3938;

    // 0x180c4b719: mov rax, qword ptr [rbp - 0xe8]
    rax = v3983;

    // 0x180c4b720: or rax, rcx
    rax = v6689;

    // 0x180c4b723: mov rsi, rcx
    rsi = v6689;

    // 0x180c4b72a: or rax, qword ptr [rbp - 0x50]
    rax = v5795;

    // 0x180c4b732: or rax, qword ptr [rbp - 0x40]
    rax = v5699;

    // 0x180c4b736: mov r10, qword ptr [rbp - 0x30]
    r10 = v5675;

    // 0x180c4b73a: or rax, r10
    rax = v6743;

    // 0x180c4b73d: mov r8, qword ptr [rbp - 0xb8]
    r8 = v2805;

    // 0x180c4b744: sub r8, r11
    r8 = t147;

    // 0x180c4b74b: add r8, r11
    r8 = v6680;

    // 0x180c4b74e: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4283;

    // 0x180c4b755: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5191;

    // 0x180c4b759: sub rcx, rdx
    rcx = v6774;

    // 0x180c4b760: add rcx, rdx
    rcx = v6776;

    // 0x180c4b76a: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4296;

    // 0x180c4b771: mov rdx, qword ptr [rbp - 0x100]
    rdx = v5434;

    // 0x180c4b778: sub rcx, rdx
    rcx = v6809;

    // 0x180c4b77f: add rcx, rdx
    rcx = v6811;

    // 0x180c4b789: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4363;

    // 0x180c4b78d: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4077;

    // 0x180c4b791: sub rcx, rdx
    rcx = t148;

    // 0x180c4b798: add rcx, rdx
    rcx = v6846;

    // 0x180c4b79f: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3262;

    // 0x180c4b7a3: mov rdi, qword ptr [rbp - 0x88]
    rdi = v4324;

    // 0x180c4b7aa: sub rcx, rdi
    rcx = t149;

    // 0x180c4b7b1: mov rbx, rcx
    rbx = v6891;

    // 0x180c4b7b4: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4309;

    // 0x180c4b7b8: mov rdx, qword ptr [rbp - 0x70]
    rdx = v5255;

    // 0x180c4b7bc: sub rcx, rdx
    rcx = v6897;

    // 0x180c4b7c3: add rcx, rdx
    rcx = v6899;

    // 0x180c4b7ca: mov r11d, edi
    r11 = t150;

    // 0x180c4b7cd: and r11d, 0xffc00
    r11 = t151;

    // 0x180c4b7d9: mov r15d, edi
    r15 = t152;

    // 0x180c4b7dc: and r15d, edx
    r15 = t153;

    // 0x180c4b7df: shr r11d, 0xa
    r11 = t154;

    // 0x180c4b7e3: imul r14d, r11d, 0x3e1
    r14 = t155;

    // 0x180c4b7ea: mov esi, r14d
    rsi = t155;

    // 0x180c4b7ed: shl esi, 0xa
    rsi = t156;

    // 0x180c4b7f0: imul ecx, r15d, 0x2c0
    rcx = t157;

    // 0x180c4b7f7: mov r9d, ecx
    r9 = t157;

    // 0x180c4b7fa: shl r9d, 0xa
    r9 = t158;

    // 0x180c4b7fe: imul eax, r15d, 0x3e1
    rax = t159;

    // 0x180c4b805: add r9d, eax
    r9 = t160;

    // 0x180c4b808: mov r12d, r9d
    r12 = t160;

    // 0x180c4b80b: add r9d, esi
    r9 = t161;

    // 0x180c4b80e: mov esi, edi
    rsi = t162;

    // 0x180c4b810: shr esi, 0x14
    rsi = t163;

    // 0x180c4b813: and esi, edx
    rsi = t164;

    // 0x180c4b815: add rbx, rdi
    rbx = v6881;

    // 0x180c4b81c: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2888;

    // 0x180c4b835: and r12d, edx
    r12 = t165;

    // 0x180c4b838: and edx, r9d
    rdx = t166;

    // 0x180c4b83b: and r9d, 0x9d443
    r9 = t167;

    // 0x180c4b842: add r9d, r9d
    r9 = t168;

    // 0x180c4b845: shr ecx, 0xa
    rcx = t169;

    // 0x180c4b848: shr r14d, 0xa
    r14 = t170;

    // 0x180c4b84c: shr edi, 0x1e
    rdi = t171;

    // 0x180c4b84f: imul r10d, edi, 0xf8400
    r10 = t172;

    // 0x180c4b85b: seta dil
    rdi = t173;

    // 0x180c4b85f: imul eax, r15d, 0x76d
    rax = t174;

    // 0x180c4b866: imul ebx, r11d, 0xdb6c0
    rbx = t175;

    // 0x180c4b86d: add ebx, eax
    rbx = t176;

    // 0x180c4b86f: add ebx, ecx
    rbx = t177;

    // 0x180c4b871: add r10d, r14d
    r10 = t178;

    // 0x180c4b874: add r10d, ebx
    r10 = t179;

    // 0x180c4b877: imul eax, esi, 0xb03e1
    rax = t180;

    // 0x180c4b87d: add r10d, eax
    r10 = t181;

    // 0x180c4b883: adc r10d, edi
    r10 = t182;

    // 0x180c4b886: mov ecx, r10d
    rcx = t182;

    // 0x180c4b889: shl ecx, 0x14
    rcx = t183;

    // 0x180c4b88c: or ecx, edx
    rcx = t184;

    // 0x180c4b893: add ecx, edx
    rcx = t185;

    // 0x180c4b895: mov r11d, ecx
    r11 = t185;

    // 0x180c4b898: sub r11d, r9d
    r11 = t186;

    // 0x180c4b8a0: and r11d, eax
    r11 = t187;

    // 0x180c4b8a3: and ecx, eax
    rcx = t188;

    // 0x180c4b8a5: mov eax, r10d
    rax = t182;

    // 0x180c4b8a8: shr eax, 1
    rax = t189;

    // 0x180c4b8aa: and eax, 0x7ff
    rax = t190;

    // 0x180c4b8af: and r10d, 0xe61
    r10 = t191;

    // 0x180c4b8bb: setb r9b
    r9 = t192;

    // 0x180c4b8c5: seta r14b
    r14 = t193;

    // 0x180c4b8c9: add eax, r9d
    rax = t194;

    // 0x180c4b8d1: lea esi, [rax + rbx]
    rsi = t195;

    // 0x180c4b8d4: mov edx, esi
    rdx = t195;

    // 0x180c4b8d6: sub edx, r10d
    rdx = t196;

    // 0x180c4b8d9: sub edx, r14d
    rdx = t197;

    // 0x180c4b8dc: mov rcx, rdx
    rcx = v7395;

    // 0x180c4b8df: shl rcx, 0x15
    rcx = t198;

    // 0x180c4b8e3: or r11, rcx
    r11 = t199;

    // 0x180c4b8eb: sete r13b
    r13 = t200;

    // 0x180c4b8ef: mov edi, r13d
    rdi = t201;

    // 0x180c4b8f2: and edi, r9d
    rdi = t202;

    // 0x180c4b8f9: setb cl
    rcx = t203;

    // 0x180c4b8fc: setae bl
    rbx = t204;

    // 0x180c4b8ff: mov r15d, ecx
    r15 = t205;

    // 0x180c4b902: or r15d, edi
    r15 = t206;

    // 0x180c4b90a: seta r12b
    r12 = t207;

    // 0x180c4b917: add r10d, r14d
    r10 = t208;

    // 0x180c4b91a: sete al
    rax = t209;

    // 0x180c4b91d: mov edx, eax
    rdx = t210;

    // 0x180c4b91f: and edx, r14d
    rdx = t211;

    // 0x180c4b922: mov r10d, edx
    r10 = t211;

    // 0x180c4b925: or r10d, r12d
    r10 = t212;

    // 0x180c4b928: mov esi, r15d
    rsi = t206;

    // 0x180c4b92b: sub esi, r10d
    rsi = t213;

    // 0x180c4b938: and r10, r11
    r10 = t214;

    // 0x180c4b93b: mov r11, rsi
    r11 = v7539;

    // 0x180c4b93e: shl r11, 0x2a
    r11 = t215;

    // 0x180c4b942: or r10, r11
    r10 = t216;

    // 0x180c4b945: and r13b, r9b
    r13 = t217;

    // 0x180c4b948: or cl, r13b
    rcx = t218;

    // 0x180c4b94b: and cl, bl
    rcx = t219;

    // 0x180c4b94f: sete bl
    rbx = t220;

    // 0x180c4b952: and bl, cl
    rbx = t221;

    // 0x180c4b954: and al, r14b
    rax = t222;

    // 0x180c4b957: or r12b, al
    r12 = t223;

    // 0x180c4b95a: and r12b, byte ptr [rbp - 0x88]
    r12 = t224;

    // 0x180c4b963: sete al
    rax = t225;

    // 0x180c4b966: and al, r12b
    rax = t226;

    // 0x180c4b96c: mov r12, qword ptr [rbp - 0xd8]
    r12 = v2673;

    // 0x180c4b973: mov r11, qword ptr [rbp - 0x80]
    r11 = v6164;

    // 0x180c4b980: mov rcx, qword ptr [rbp - 0x58]
    rcx = v7038;

    // 0x180c4b989: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v6790;

    // 0x180c4b995: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v6825;

    // 0x180c4b9a4: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6860;

    // 0x180c4b9b0: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6913;

    // 0x180c4b9bc: mov rcx, qword ptr [rbp - 0x148]
    rcx = v4062;

    // 0x180c4b9cb: seta cl
    rcx = t227;

    // 0x180c4b9ce: or cl, al
    rcx = t228;

    // 0x180c4b9d0: xor cl, bl
    rcx = t229;

    // 0x180c4b9d2: movzx eax, cl
    rax = t230;

    // 0x180c4b9d5: shl rax, 0x3f
    rax = t231;

    // 0x180c4b9d9: btr r10, 0x3f
    r10 = t232;

    // 0x180c4b9de: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4972;

    // 0x180c4b9e2: sub r10, rcx
    r10 = t233;

    // 0x180c4b9e5: add r10, rax
    r10 = t234;

    // 0x180c4b9e8: mov rdx, qword ptr [rbp - 0x48]
    rdx = v7078;

    // 0x180c4b9ec: lea rax, [rdx + rcx]
    rax = v7788;

    // 0x180c4b9f0: sub r10, rdx
    r10 = v7798;

    // 0x180c4b9f3: mov rcx, qword ptr [rbp - 0x60]
    rcx = v7059;

    // 0x180c4b9f7: sub rcx, rdx
    rcx = v7818;

    // 0x180c4b9fa: mov rdi, qword ptr [rbp - 0x40]
    rdi = v5699;

    // 0x180c4ba02: add rax, r10
    rax = v7808;

    // 0x180c4ba05: sub rcx, r10
    rcx = v7820;

    // 0x180c4ba0d: add rcx, rax
    rcx = v7834;

    // 0x180c4ba22: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v2820;

    // 0x180c4ba34: or rcx, qword ptr [rbp - 0xa0]
    rcx = v3938;

    // 0x180c4ba3b: mov r10, qword ptr [rbp - 0x50]
    r10 = v5795;

    // 0x180c4ba3f: or rcx, r10
    rcx = v7902;

    // 0x180c4ba42: or rcx, qword ptr [rbp - 0x150]
    rcx = v4012;

    // 0x180c4ba49: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v2805;

    // 0x180c4ba50: mov rsi, qword ptr [rbp - 0x140]
    rsi = v4350;

    // 0x180c4ba57: sub rsi, rdx
    rsi = t235;

    // 0x180c4ba5a: imul rcx, rsi
    rcx = v7922;

    // 0x180c4ba5e: add rcx, rdx
    rcx = t236;

    // 0x180c4ba69: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v4257;

    // 0x180c4ba70: mov rcx, qword ptr [rbp - 0x98]
    rcx = v5824;

    // 0x180c4ba7d: mov rsi, rcx
    rsi = v7957;

    // 0x180c4ba9a: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3983;

    // 0x180c4baa5: add rax, rcx
    rax = v7987;

    // 0x180c4baba: add rax, qword ptr [rbp - 0x90]
    rax = t237;

    // 0x180c4bac9: mov r9, qword ptr [rbp - 0xd0]
    r9 = v4270;

    // 0x180c4bae0: add rcx, rax
    rcx = v8046;

    // 0x180c4baf5: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5675;

    // 0x180c4bb15: add rcx, rdx
    rcx = v8087;

    // 0x180c4bb1c: sub rdx, rcx
    rdx = v8083;

    // 0x180c4bb29: add rsi, rdx
    rsi = v8109;

    // 0x180c4bb30: sub rdx, rsi
    rdx = v8101;

    // 0x180c4bb3d: add rdi, rdx
    rdi = v8131;

    // 0x180c4bb44: sub rdx, rdi
    rdx = v8123;

    // 0x180c4bb51: add r8, rdx
    r8 = v8153;

    // 0x180c4bb59: add rax, r9
    rax = v8034;

    // 0x180c4bb5c: add rax, rcx
    rax = v8167;

    // 0x180c4bb5f: add rax, rsi
    rax = v8175;

    // 0x180c4bb62: add rax, rdi
    rax = v8183;

    // 0x180c4bb65: add rax, r8
    rax = v8191;

    // 0x180c4bb7f: pop rbp
    rbp = v2057;

    // 0x18040264e: mov rsp, r12
    rsp = v7654;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6766;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7680;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7693;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7706;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7719;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7732;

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
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7854;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v7934;

    // 0x18000fb78: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18000fb79: mov r11, rdx
    r11 = v8267;

    // 0x18000fb7c: mov r9, rcx
    r9 = v8265;

    // 0x18000fb89: mov rdx, r8
    rdx = v8257;

    // 0x18000fb8c: imul rdx, rax
    rdx = t238;

    // 0x18000fb90: mov r10, rdx
    r10 = v8373;

    // 0x18000fb93: shr r10, 0x20
    r10 = t239;

    // 0x18000fb97: mov rcx, rdx
    rcx = v8373;

    // 0x18000fb9a: shr rcx, 0x3c
    rcx = t240;

    // 0x18000fb9e: shr r10, cl
    r10 = t241;

    // 0x18000fba1: xor r10, rdx
    r10 = t242;

    // 0x18000fba4: imul r10, rax
    r10 = t243;

    // 0x18000fba8: xor r10, r8
    r10 = t244;

    // 0x18000fbb5: imul rax, r10
    rax = t245;

    // 0x18000fbc3: xor rcx, rax
    rcx = t246;

    // 0x18000fbd0: imul rax, r10
    rax = t247;

    // 0x18000fbde: xor r8, rax
    r8 = t248;

    // 0x18000fbeb: imul rax, r10
    rax = t249;

    // 0x18000fbf9: xor rsi, rax
    rsi = t250;

    // 0x18000fbfc: mov r10, rcx
    r10 = v8428;

    // 0x18000fc04: mov rax, r10
    rax = v8465;

    // 0x18000fc0a: div r11
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t251;
    *(uint8_t*)0x7fff001fee4e = t252;
    *(uint8_t*)0x7fff001fee4d = t253;
    *(uint8_t*)0x7fff001fee4c = t254;
    *(uint8_t*)0x7fff001fee4b = t255;
    *(uint8_t*)0x7fff001fee4a = t256;
    *(uint8_t*)0x7fff001fee49 = t257;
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
    *(uint8_t*)0x7fff001fee7f = t258;
    *(uint8_t*)0x7fff001fee7e = t259;
    *(uint8_t*)0x7fff001fee7d = t260;
    *(uint8_t*)0x7fff001fee7c = t261;
    *(uint8_t*)0x7fff001fee7b = t262;
    *(uint8_t*)0x7fff001fee7a = t263;
    *(uint8_t*)0x7fff001fee79 = t264;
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
    *(uint8_t*)0x7fff001fee27 = t265;
    *(uint8_t*)0x7fff001fee26 = t266;
    *(uint8_t*)0x7fff001fee25 = t267;
    *(uint8_t*)0x7fff001fee24 = t268;
    *(uint8_t*)0x7fff001fee23 = t269;
    *(uint8_t*)0x7fff001fee22 = t270;
    *(uint8_t*)0x7fff001fee21 = t271;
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
    *(uint8_t*)0x7fff001feebf = t272;
    *(uint8_t*)0x7fff001feebe = t273;
    *(uint8_t*)0x7fff001feebd = t274;
    *(uint8_t*)0x7fff001feebc = t275;
    *(uint8_t*)0x7fff001feebb = t276;
    *(uint8_t*)0x7fff001feeba = t277;
    *(uint8_t*)0x7fff001feeb9 = t278;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t279;
    *(uint8_t*)0x7fff001feec6 = t280;
    *(uint8_t*)0x7fff001feec5 = t281;
    *(uint8_t*)0x7fff001feec4 = t282;
    *(uint8_t*)0x7fff001feec3 = t283;
    *(uint8_t*)0x7fff001feec2 = t284;
    *(uint8_t*)0x7fff001feec1 = t285;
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
    *(uint8_t*)0x7fff001feee7 = t286;
    *(uint8_t*)0x7fff001feee6 = t287;
    *(uint8_t*)0x7fff001feee5 = t288;
    *(uint8_t*)0x7fff001feee4 = t289;
    *(uint8_t*)0x7fff001feee3 = t290;
    *(uint8_t*)0x7fff001feee2 = t291;
    *(uint8_t*)0x7fff001feee1 = t292;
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
    *(uint8_t*)0x7fff001feeff = t293;
    *(uint8_t*)0x7fff001feefe = t294;
    *(uint8_t*)0x7fff001feefd = t295;
    *(uint8_t*)0x7fff001feefc = t296;
    *(uint8_t*)0x7fff001feefb = t297;
    *(uint8_t*)0x7fff001feefa = t298;
    *(uint8_t*)0x7fff001feef9 = t299;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t300;
    *(uint8_t*)0x7fff001fef0e = t301;
    *(uint8_t*)0x7fff001fef0d = t302;
    *(uint8_t*)0x7fff001fef0c = t303;
    *(uint8_t*)0x7fff001fef0b = t304;
    *(uint8_t*)0x7fff001fef0a = t305;
    *(uint8_t*)0x7fff001fef09 = t306;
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
    *(uint8_t*)0x7fff001fef37 = t307;
    *(uint8_t*)0x7fff001fef36 = t308;
    *(uint8_t*)0x7fff001fef35 = t309;
    *(uint8_t*)0x7fff001fef34 = t310;
    *(uint8_t*)0x7fff001fef33 = t311;
    *(uint8_t*)0x7fff001fef32 = t312;
    *(uint8_t*)0x7fff001fef31 = t313;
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
    *(uint8_t*)0x7fff001fef67 = t314;
    *(uint8_t*)0x7fff001fef66 = t315;
    *(uint8_t*)0x7fff001fef65 = t316;
    *(uint8_t*)0x7fff001fef64 = t317;
    *(uint8_t*)0x7fff001fef63 = t318;
    *(uint8_t*)0x7fff001fef62 = t319;
    *(uint8_t*)0x7fff001fef61 = t320;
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
    *(uint8_t*)0x7fff001fef7f = t321;
    *(uint8_t*)0x7fff001fef7e = t322;
    *(uint8_t*)0x7fff001fef7d = t323;
    *(uint8_t*)0x7fff001fef7c = t324;
    *(uint8_t*)0x7fff001fef7b = t325;
    *(uint8_t*)0x7fff001fef7a = t326;
    *(uint8_t*)0x7fff001fef79 = t327;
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
    *(uint8_t*)0x7fff001fefbf = t328;
    *(uint8_t*)0x7fff001fefbe = t329;
    *(uint8_t*)0x7fff001fefbd = t330;
    *(uint8_t*)0x7fff001fefbc = t331;
    *(uint8_t*)0x7fff001fefbb = t332;
    *(uint8_t*)0x7fff001fefba = t333;
    *(uint8_t*)0x7fff001fefb9 = t334;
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

    // 0x1803f1774: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1801315be: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1801315cc: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1801315e1: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x180c4ab31: push rbp
    *(uint8_t*)0x7fff001fee37 = t328;
    *(uint8_t*)0x7fff001fee36 = t329;
    *(uint8_t*)0x7fff001fee35 = t330;
    *(uint8_t*)0x7fff001fee34 = t331;
    *(uint8_t*)0x7fff001fee33 = t332;
    *(uint8_t*)0x7fff001fee32 = t333;
    *(uint8_t*)0x7fff001fee31 = t334;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180c4ab41: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t335;
    *(uint8_t*)0x7fff001fed7e = t336;
    *(uint8_t*)0x7fff001fed7d = t337;
    *(uint8_t*)0x7fff001fed7c = t338;
    *(uint8_t*)0x7fff001fed7b = t339;
    *(uint8_t*)0x7fff001fed7a = t340;
    *(uint8_t*)0x7fff001fed79 = t341;
    *(uint64_t*)0x7fff001fed78 = v2805;

    // 0x180c4ab62: cmp r14, rax
    *(bytes<0>*)<sym> = 0xcc4132cba18bd1b3;

    // 0x180c4ab73: cmp r14, rax
    *(bytes<0>*)<sym> = 0xcc4132cba18bd1b4;

    // 0x180c4ab7e: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2848;

    // 0x180c4ab90: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2871;

    // 0x180c4ac01: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v3006;

    // 0x180c4ac19: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v2888;

    // 0x180c4ac3f: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v2986;

    // 0x180c4ac56: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v3115;

    // 0x180c4ac9b: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x33a34b70c866cf86;

    // 0x180c4aca1: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3217;

    // 0x180c4aca8: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3230;

    // 0x180c4acb9: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xa95e43e401aac722;

    // 0x180c4ad2d: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t342;
    *(uint8_t*)0x7fff001fedde = t343;
    *(uint8_t*)0x7fff001feddd = t344;
    *(uint8_t*)0x7fff001feddc = t345;
    *(uint8_t*)0x7fff001feddb = t346;
    *(uint8_t*)0x7fff001fedda = t347;
    *(uint8_t*)0x7fff001fedd9 = t348;
    *(uint64_t*)0x7fff001fedd8 = v3262;

    // 0x180c4ad60: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t349;
    *(uint8_t*)0x7fff001fedbe = t350;
    *(uint8_t*)0x7fff001fedbd = t351;
    *(uint8_t*)0x7fff001fedbc = t352;
    *(uint8_t*)0x7fff001fedbb = t353;
    *(uint8_t*)0x7fff001fedba = t354;
    *(uint8_t*)0x7fff001fedb9 = t355;
    *(uint64_t*)0x7fff001fedb8 = v3362;

    // 0x180c4adc3: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3572;

    // 0x180c4add4: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x6b43378273e65066;

    // 0x180c4add7: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0x11;
    *(uint8_t*)0x7fff001fed6e = 0x76;
    *(uint8_t*)0x7fff001fed6d = 0xa2;
    *(uint8_t*)0x7fff001fed6c = 0xd4;
    *(uint8_t*)0x7fff001fed6b = 0x96;
    *(uint8_t*)0x7fff001fed6a = 0xc8;
    *(uint8_t*)0x7fff001fed69 = 0xca;
    *(uint64_t*)0x7fff001fed68 = v2820;

    // 0x180c4ae18: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v2673;

    // 0x180c4ae65: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t356;
    *(uint8_t*)0x7fff001fed06 = t357;
    *(uint8_t*)0x7fff001fed05 = t358;
    *(uint8_t*)0x7fff001fed04 = t359;
    *(uint8_t*)0x7fff001fed03 = t360;
    *(uint8_t*)0x7fff001fed02 = t361;
    *(uint8_t*)0x7fff001fed01 = t362;
    *(uint64_t*)0x7fff001fed00 = v3613;

    // 0x180c4ae91: mov qword ptr [rbp - 0x138], r13
    *(uint8_t*)0x7fff001fecff = t363;
    *(uint8_t*)0x7fff001fecfe = t364;
    *(uint8_t*)0x7fff001fecfd = t365;
    *(uint8_t*)0x7fff001fecfc = t366;
    *(uint8_t*)0x7fff001fecfb = t367;
    *(uint8_t*)0x7fff001fecfa = t368;
    *(uint8_t*)0x7fff001fecf9 = t369;
    *(uint64_t*)0x7fff001fecf8 = v3724;

    // 0x180c4aea9: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x180c4aeef: cmp r15, rcx
    *(bytes<0>*)<sym> = t370;

    // 0x180c4af03: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3938;

    // 0x180c4af15: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3970;

    // 0x180c4af1f: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3983;

    // 0x180c4af31: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4012;

    // 0x180c4af68: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xf0;
    *(uint64_t*)0x7fff001fece8 = v4062;

    // 0x180c4af7b: mov eax, esi
    *(bytes<0>*)<sym> = t371;

    // 0x180c4af7d: and eax, edi
    *(bytes<0>*)<sym> = t372;

    // 0x180c4af7f: mov dword ptr [rbp - 0x30], eax
    *(uint8_t*)0x7fff001fee03 = t373;
    *(uint8_t*)0x7fff001fee02 = t374;
    *(uint8_t*)0x7fff001fee01 = t375;
    *(uint32_t*)0x7fff001fee00 = v4084;

    // 0x180c4af87: lea edx, [rsi + rcx]
    *(bytes<0>*)<sym> = t376;

    // 0x180c4af8a: and edx, edi
    *(bytes<0>*)<sym> = t377;

    // 0x180c4af92: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t378;
    *(uint8_t*)0x7fff001fedee = t379;
    *(uint8_t*)0x7fff001feded = t380;
    *(uint8_t*)0x7fff001fedec = t381;
    *(uint8_t*)0x7fff001fedeb = t382;
    *(uint8_t*)0x7fff001fedea = t383;
    *(uint8_t*)0x7fff001fede9 = t384;
    *(uint64_t*)0x7fff001fede8 = v4077;

    // 0x180c4af9a: mov eax, ebx
    *(bytes<0>*)<sym> = t385;

    // 0x180c4af9c: and eax, edi
    *(bytes<0>*)<sym> = t386;

    // 0x180c4af9e: mov dword ptr [rbp - 0x40], eax
    *(uint8_t*)0x7fff001fedf3 = t387;
    *(uint8_t*)0x7fff001fedf2 = t388;
    *(uint8_t*)0x7fff001fedf1 = t389;
    *(uint32_t*)0x7fff001fedf0 = v4137;

    // 0x180c4afa3: cmp edx, ecx
    *(bytes<0>*)<sym> = t390;

    // 0x180c4afa9: lea ecx, [rsi + rbx]
    *(bytes<0>*)<sym> = t391;

    // 0x180c4afba: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = t392;
    *(uint8_t*)0x7fff001fedc6 = t393;
    *(uint8_t*)0x7fff001fedc5 = t394;
    *(uint8_t*)0x7fff001fedc4 = t395;
    *(uint8_t*)0x7fff001fedc3 = t396;
    *(uint8_t*)0x7fff001fedc2 = t397;
    *(uint8_t*)0x7fff001fedc1 = t398;
    *(uint64_t*)0x7fff001fedc0 = v4188;

    // 0x180c4afbe: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = t399;

    // 0x180c4afcd: movzx ecx, sil
    *(bytes<0>*)<sym> = t400;
    *(bytes<0>*)<sym> = t401;

    // 0x180c4afe8: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0xd2;
    *(uint8_t*)0x7fff001fed56 = 0xad;
    *(uint8_t*)0x7fff001fed55 = 0x7d;
    *(uint8_t*)0x7fff001fed54 = 0xf3;
    *(uint8_t*)0x7fff001fed53 = 0xe0;
    *(uint8_t*)0x7fff001fed52 = 0x97;
    *(uint8_t*)0x7fff001fed51 = 0x84;
    *(uint64_t*)0x7fff001fed50 = v4257;

    // 0x180c4aff3: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x7f;
    *(uint8_t*)0x7fff001fed62 = 0xff;
    *(uint8_t*)0x7fff001fed61 = 0xb6;
    *(uint64_t*)0x7fff001fed60 = v4270;

    // 0x180c4affe: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t402;
    *(uint8_t*)0x7fff001fed8e = t403;
    *(uint8_t*)0x7fff001fed8d = t404;
    *(uint8_t*)0x7fff001fed8c = t405;
    *(uint8_t*)0x7fff001fed8b = t406;
    *(uint8_t*)0x7fff001fed8a = t407;
    *(uint8_t*)0x7fff001fed89 = t408;
    *(uint64_t*)0x7fff001fed88 = v4283;

    // 0x180c4b00c: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t409;
    *(uint8_t*)0x7fff001fed86 = t410;
    *(uint8_t*)0x7fff001fed85 = t411;
    *(uint8_t*)0x7fff001fed84 = t412;
    *(uint8_t*)0x7fff001fed83 = t413;
    *(uint8_t*)0x7fff001fed82 = t414;
    *(uint8_t*)0x7fff001fed81 = t415;
    *(uint64_t*)0x7fff001fed80 = v4296;

    // 0x180c4b01a: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t416;
    *(uint8_t*)0x7fff001fee0e = t417;
    *(uint8_t*)0x7fff001fee0d = t418;
    *(uint8_t*)0x7fff001fee0c = t419;
    *(uint8_t*)0x7fff001fee0b = t420;
    *(uint8_t*)0x7fff001fee0a = t421;
    *(uint8_t*)0x7fff001fee09 = t422;
    *(uint64_t*)0x7fff001fee08 = v4309;

    // 0x180c4b02c: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t423;
    *(uint8_t*)0x7fff001fedae = t424;
    *(uint8_t*)0x7fff001fedad = t425;
    *(uint8_t*)0x7fff001fedac = t426;
    *(uint8_t*)0x7fff001fedab = t427;
    *(uint8_t*)0x7fff001fedaa = t428;
    *(uint8_t*)0x7fff001feda9 = t429;
    *(uint64_t*)0x7fff001feda8 = v4324;

    // 0x180c4b03a: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t430;
    *(uint8_t*)0x7fff001fed0e = t431;
    *(uint8_t*)0x7fff001fed0d = t432;
    *(uint8_t*)0x7fff001fed0c = t433;
    *(uint8_t*)0x7fff001fed0b = t434;
    *(uint8_t*)0x7fff001fed0a = t435;
    *(uint8_t*)0x7fff001fed09 = t436;
    *(uint64_t*)0x7fff001fed08 = v4337;

    // 0x180c4b048: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4350;

    // 0x180c4b056: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4363;

    // 0x180c4b096: mov qword ptr [rbp - 0x68], r12
    *(uint64_t*)0x7fff001fedc8 = v4431;

    // 0x180c4b0a6: mov dword ptr [rbp - 0xbc], eax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x4;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint32_t*)0x7fff001fed74 = 0x400;

    // 0x180c4b0c4: mov dword ptr [rbp - 0x10], edi
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x180c4b0d4: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v4523;

    // 0x180c4b0db: mov dword ptr [rbp - 0xc0], r11d
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0xc0;
    *(uint8_t*)0x7fff001fed70 = 0x0;
    *(uint32_t*)0x7fff001fed70 = 0xc000;

    // 0x180c4b0ea: cmp edx, r14d
    *(bytes<0>*)<sym> = 0xfffffc00;

    // 0x180c4b0f1: cmp edx, esi
    *(bytes<0>*)<sym> = 0x4459741e;

    // 0x180c4b106: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1;
    *(uint8_t*)0x7fff001fed21 = 0x80;
    *(uint64_t*)0x7fff001fed20 = v4606;

    // 0x180c4b12a: cmp r10d, r14d
    *(bytes<0>*)<sym> = 0xfffff800;

    // 0x180c4b15b: mov qword ptr [rbp - 0x120], r13
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4751;

    // 0x180c4b169: test r8d, 0x7fffffff
    *(bytes<0>*)<sym> = 0xc000;

    // 0x180c4b177: cmp eax, r14d
    *(bytes<0>*)<sym> = 0xffff4000;

    // 0x180c4b188: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4814;

    // 0x180c4b194: cmp eax, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0xe890a2a;

    // 0x180c4b1a5: cmp r11d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c4b1b0: test esi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c4b1e3: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x87;
    *(uint8_t*)0x7fff001fee26 = 0x44;
    *(uint8_t*)0x7fff001fee25 = 0xe5;
    *(uint8_t*)0x7fff001fee24 = 0x15;
    *(uint8_t*)0x7fff001fee23 = 0x44;
    *(uint8_t*)0x7fff001fee22 = 0x59;
    *(uint8_t*)0x7fff001fee21 = 0x70;
    *(uint64_t*)0x7fff001fee20 = v4972;

    // 0x180c4b1eb: mov qword ptr [rax + r15], rcx
    *(uint8_t*)0x107 = 0x87;
    *(uint8_t*)0x106 = 0x44;
    *(uint8_t*)0x105 = 0xe5;
    *(uint8_t*)0x104 = 0x15;
    *(uint8_t*)0x103 = 0x44;
    *(uint8_t*)0x102 = 0x59;
    *(uint8_t*)0x101 = 0x70;
    *(uint64_t*)0x100 = v4972;

    // 0x180c4b1f3: add eax, 0xd8
    *(bytes<0>*)<sym> = t437;

    // 0x180c4b1fd: and eax, esi
    *(bytes<0>*)<sym> = t438;

    // 0x180c4b1ff: cmp eax, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t439;

    // 0x180c4b202: adc ebx, 0
    *(bytes<0>*)<sym> = t440;

    // 0x180c4b20e: and ecx, esi
    *(bytes<0>*)<sym> = t441;

    // 0x180c4b210: cmp ecx, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t442;

    // 0x180c4b219: movzx eax, al
    *(bytes<0>*)<sym> = t443;
    *(bytes<0>*)<sym> = t444;

    // 0x180c4b288: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5191;

    // 0x180c4b2c4: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5255;

    // 0x180c4b3b4: mov qword ptr [rbp - 0x100], r14
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5434;

    // 0x180c4b42c: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x4a24b5eee31ad221;

    // 0x180c4b439: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5675;

    // 0x180c4b446: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5699;

    // 0x180c4b49f: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5795;

    // 0x180c4b4b1: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0xd8;
    *(uint8_t*)0x7fff001fed9e = 0x18;
    *(uint8_t*)0x7fff001fed9d = 0xad;
    *(uint8_t*)0x7fff001fed9c = 0x5;
    *(uint8_t*)0x7fff001fed9b = 0xe5;
    *(uint8_t*)0x7fff001fed9a = 0x7a;
    *(uint8_t*)0x7fff001fed99 = 0xb8;
    *(uint64_t*)0x7fff001fed98 = v5824;

    // 0x180c4b51b: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = t445;
    *(uint8_t*)0x7fff001feda6 = t446;
    *(uint8_t*)0x7fff001feda5 = t447;
    *(uint8_t*)0x7fff001feda4 = t448;
    *(uint8_t*)0x7fff001feda3 = t449;
    *(uint8_t*)0x7fff001feda2 = t450;
    *(uint8_t*)0x7fff001feda1 = t451;
    *(uint64_t*)0x7fff001feda0 = v5947;

    // 0x180c4b598: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v6099;

    // 0x180c4b5d2: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x8b;
    *(uint8_t*)0x7fff001fedb6 = 0x6e;
    *(uint8_t*)0x7fff001fedb5 = 0x8a;
    *(uint8_t*)0x7fff001fedb4 = 0x4;
    *(uint8_t*)0x7fff001fedb3 = 0x92;
    *(uint8_t*)0x7fff001fedb2 = 0x29;
    *(uint8_t*)0x7fff001fedb1 = 0xe0;
    *(uint64_t*)0x7fff001fedb0 = v6164;

    // 0x180c4b607: add r11d, r12d
    *(bytes<0>*)<sym> = t452;

    // 0x180c4b60a: and r11d, esi
    *(bytes<0>*)<sym> = t453;

    // 0x180c4b623: cmp dword ptr [rbp - 0xbc], ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c4b630: cmp edx, r11d
    *(bytes<0>*)<sym> = t454;

    // 0x180c4b63a: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c4b64b: lea edx, [r10 + r13]
    *(bytes<0>*)<sym> = t455;

    // 0x180c4b652: add edx, r14d
    *(bytes<0>*)<sym> = t456;

    // 0x180c4b655: add edx, ecx
    *(bytes<0>*)<sym> = t457;

    // 0x180c4b671: and ecx, ebx
    *(bytes<0>*)<sym> = t458;

    // 0x180c4b677: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6427;

    // 0x180c4b68b: cmp dword ptr [rbp - 0xc0], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c4b698: test r10d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c4b6b3: cmp edi, ecx
    *(bytes<0>*)<sym> = t459;

    // 0x180c4b6b8: add r13d, r14d
    *(bytes<0>*)<sym> = t460;

    // 0x180c4b6bb: test r13d, 0x7fffffff
    *(bytes<0>*)<sym> = t461;

    // 0x180c4b6cc: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c4b6d1: test eax, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c4b703: movzx eax, r12b
    *(bytes<0>*)<sym> = t462;
    *(bytes<0>*)<sym> = t463;

    // 0x180c4b726: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6689;

    // 0x180c4b72e: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6718;

    // 0x180c4b763: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6790;

    // 0x180c4b782: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6825;

    // 0x180c4b79b: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t464;
    *(uint8_t*)0x7fff001fee16 = t465;
    *(uint8_t*)0x7fff001fee15 = t466;
    *(uint8_t*)0x7fff001fee14 = t467;
    *(uint8_t*)0x7fff001fee13 = t468;
    *(uint8_t*)0x7fff001fee12 = t469;
    *(uint8_t*)0x7fff001fee11 = t470;
    *(uint64_t*)0x7fff001fee10 = v6860;

    // 0x180c4b7c6: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6913;

    // 0x180c4b7ca: mov r11d, edi
    *(bytes<0>*)<sym> = t471;

    // 0x180c4b7cd: and r11d, 0xffc00
    *(bytes<0>*)<sym> = t472;

    // 0x180c4b7d9: mov r15d, edi
    *(bytes<0>*)<sym> = t471;

    // 0x180c4b7dc: and r15d, edx
    *(bytes<0>*)<sym> = t473;

    // 0x180c4b7df: shr r11d, 0xa
    *(bytes<0>*)<sym> = t474;

    // 0x180c4b7e3: imul r14d, r11d, 0x3e1
    *(bytes<0>*)<sym> = t475;

    // 0x180c4b7ed: shl esi, 0xa
    *(bytes<0>*)<sym> = t476;

    // 0x180c4b7f0: imul ecx, r15d, 0x2c0
    *(bytes<0>*)<sym> = t477;

    // 0x180c4b7fa: shl r9d, 0xa
    *(bytes<0>*)<sym> = t478;

    // 0x180c4b7fe: imul eax, r15d, 0x3e1
    *(bytes<0>*)<sym> = t479;

    // 0x180c4b805: add r9d, eax
    *(bytes<0>*)<sym> = t480;

    // 0x180c4b80b: add r9d, esi
    *(bytes<0>*)<sym> = t481;

    // 0x180c4b80e: mov esi, edi
    *(bytes<0>*)<sym> = t471;

    // 0x180c4b810: shr esi, 0x14
    *(bytes<0>*)<sym> = t482;

    // 0x180c4b813: and esi, edx
    *(bytes<0>*)<sym> = t483;

    // 0x180c4b818: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = t484;
    *(uint8_t*)0x7fff001fedde = t485;
    *(uint8_t*)0x7fff001feddd = t486;
    *(uint8_t*)0x7fff001feddc = t487;
    *(uint8_t*)0x7fff001feddb = t488;
    *(uint8_t*)0x7fff001fedda = t489;
    *(uint8_t*)0x7fff001fedd9 = t490;
    *(uint64_t*)0x7fff001fedd8 = v7038;

    // 0x180c4b824: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x78;
    *(uint8_t*)0x7fff001fedd6 = 0xbb;
    *(uint8_t*)0x7fff001fedd5 = 0x1a;
    *(uint8_t*)0x7fff001fedd4 = 0xea;
    *(uint8_t*)0x7fff001fedd3 = 0xbb;
    *(uint8_t*)0x7fff001fedd2 = 0xa6;
    *(uint8_t*)0x7fff001fedd1 = 0x8f;
    *(uint64_t*)0x7fff001fedd0 = v7059;

    // 0x180c4b82c: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7078;

    // 0x180c4b835: and r12d, edx
    *(bytes<0>*)<sym> = t491;

    // 0x180c4b838: and edx, r9d
    *(bytes<0>*)<sym> = t492;

    // 0x180c4b83b: and r9d, 0x9d443
    *(bytes<0>*)<sym> = t493;

    // 0x180c4b842: add r9d, r9d
    *(bytes<0>*)<sym> = t494;

    // 0x180c4b845: shr ecx, 0xa
    *(bytes<0>*)<sym> = t495;

    // 0x180c4b848: shr r14d, 0xa
    *(bytes<0>*)<sym> = t496;

    // 0x180c4b84c: shr edi, 0x1e
    *(bytes<0>*)<sym> = t497;

    // 0x180c4b84f: imul r10d, edi, 0xf8400
    *(bytes<0>*)<sym> = t498;

    // 0x180c4b858: cmp eax, r12d
    *(bytes<0>*)<sym> = t499;

    // 0x180c4b85f: imul eax, r15d, 0x76d
    *(bytes<0>*)<sym> = t500;

    // 0x180c4b866: imul ebx, r11d, 0xdb6c0
    *(bytes<0>*)<sym> = t501;

    // 0x180c4b86d: add ebx, eax
    *(bytes<0>*)<sym> = t502;

    // 0x180c4b86f: add ebx, ecx
    *(bytes<0>*)<sym> = t503;

    // 0x180c4b871: add r10d, r14d
    *(bytes<0>*)<sym> = t504;

    // 0x180c4b874: add r10d, ebx
    *(bytes<0>*)<sym> = t505;

    // 0x180c4b877: imul eax, esi, 0xb03e1
    *(bytes<0>*)<sym> = t506;

    // 0x180c4b87d: add r10d, eax
    *(bytes<0>*)<sym> = t507;

    // 0x180c4b880: cmp edx, r12d
    *(bytes<0>*)<sym> = t508;

    // 0x180c4b883: adc r10d, edi
    *(bytes<0>*)<sym> = t509;

    // 0x180c4b889: shl ecx, 0x14
    *(bytes<0>*)<sym> = t510;

    // 0x180c4b88c: or ecx, edx
    *(bytes<0>*)<sym> = t511;

    // 0x180c4b893: add ecx, edx
    *(bytes<0>*)<sym> = t512;

    // 0x180c4b898: sub r11d, r9d
    *(bytes<0>*)<sym> = t513;

    // 0x180c4b8a0: and r11d, eax
    *(bytes<0>*)<sym> = t514;

    // 0x180c4b8a3: and ecx, eax
    *(bytes<0>*)<sym> = t515;

    // 0x180c4b8a8: shr eax, 1
    *(bytes<0>*)<sym> = t516;

    // 0x180c4b8aa: and eax, 0x7ff
    *(bytes<0>*)<sym> = t517;

    // 0x180c4b8af: and r10d, 0xe61
    *(bytes<0>*)<sym> = t518;

    // 0x180c4b8b9: cmp ecx, edx
    *(bytes<0>*)<sym> = t519;

    // 0x180c4b8c2: cmp r11d, ecx
    *(bytes<0>*)<sym> = t520;

    // 0x180c4b8c9: add eax, r9d
    *(bytes<0>*)<sym> = t521;

    // 0x180c4b8d1: lea esi, [rax + rbx]
    *(bytes<0>*)<sym> = t522;

    // 0x180c4b8d6: sub edx, r10d
    *(bytes<0>*)<sym> = t523;

    // 0x180c4b8d9: sub edx, r14d
    *(bytes<0>*)<sym> = t524;

    // 0x180c4b8e9: test eax, eax
    *(bytes<0>*)<sym> = v7369;

    // 0x180c4b8ef: mov edi, r13d
    *(bytes<0>*)<sym> = t525;

    // 0x180c4b8f2: and edi, r9d
    *(bytes<0>*)<sym> = t526;

    // 0x180c4b8f7: cmp esi, ebx
    *(bytes<0>*)<sym> = t527;

    // 0x180c4b8ff: mov r15d, ecx
    *(bytes<0>*)<sym> = t528;

    // 0x180c4b902: or r15d, edi
    *(bytes<0>*)<sym> = t529;

    // 0x180c4b908: cmp edx, esi
    *(bytes<0>*)<sym> = t530;

    // 0x180c4b917: add r10d, r14d
    *(bytes<0>*)<sym> = t531;

    // 0x180c4b91d: mov edx, eax
    *(bytes<0>*)<sym> = t532;

    // 0x180c4b91f: and edx, r14d
    *(bytes<0>*)<sym> = t533;

    // 0x180c4b925: or r10d, r12d
    *(bytes<0>*)<sym> = t534;

    // 0x180c4b92b: sub esi, r10d
    *(bytes<0>*)<sym> = t535;

    // 0x180c4b94d: test edi, edi
    *(bytes<0>*)<sym> = v7438;

    // 0x180c4b961: test edx, edx
    *(bytes<0>*)<sym> = v7518;

    // 0x180c4b969: cmp esi, r15d
    *(bytes<0>*)<sym> = t536;

    // 0x180c4b977: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = 0x8b;
    *(uint8_t*)0x7fff001fee46 = 0x6e;
    *(uint8_t*)0x7fff001fee45 = 0x8a;
    *(uint8_t*)0x7fff001fee44 = 0x4;
    *(uint8_t*)0x7fff001fee43 = 0x92;
    *(uint8_t*)0x7fff001fee42 = 0x29;
    *(uint8_t*)0x7fff001fee41 = 0xe0;
    *(uint64_t*)0x7fff001fee40 = v7656;

    // 0x180c4b97b: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t537;
    *(uint8_t*)0x7fff001fee4e = t538;
    *(uint8_t*)0x7fff001fee4d = t539;
    *(uint8_t*)0x7fff001fee4c = t540;
    *(uint8_t*)0x7fff001fee4b = t541;
    *(uint8_t*)0x7fff001fee4a = t542;
    *(uint8_t*)0x7fff001fee49 = t543;
    *(uint64_t*)0x7fff001fee48 = v6766;

    // 0x180c4b984: mov qword ptr [r12 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t544;
    *(uint8_t*)0x7fff001fee7e = t545;
    *(uint8_t*)0x7fff001fee7d = t546;
    *(uint8_t*)0x7fff001fee7c = t547;
    *(uint8_t*)0x7fff001fee7b = t548;
    *(uint8_t*)0x7fff001fee7a = t549;
    *(uint8_t*)0x7fff001fee79 = t550;
    *(uint64_t*)0x7fff001fee78 = v7680;

    // 0x180c4b990: mov qword ptr [r12 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v7693;

    // 0x180c4b99c: mov qword ptr [r12 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v7706;

    // 0x180c4b9a8: mov qword ptr [r12 + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t551;
    *(uint8_t*)0x7fff001feee6 = t552;
    *(uint8_t*)0x7fff001feee5 = t553;
    *(uint8_t*)0x7fff001feee4 = t554;
    *(uint8_t*)0x7fff001feee3 = t555;
    *(uint8_t*)0x7fff001feee2 = t556;
    *(uint8_t*)0x7fff001feee1 = t557;
    *(uint64_t*)0x7fff001feee0 = v7719;

    // 0x180c4b9b4: mov qword ptr [r12 + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v7732;

    // 0x180c4b9c3: mov qword ptr [r12 + 0xc0], rcx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v7745;

    // 0x180c4b9d2: movzx eax, cl
    *(bytes<0>*)<sym> = t558;
    *(bytes<0>*)<sym> = t559;

    // 0x180c4ba10: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x87;
    *(uint8_t*)0x7fff001fefb6 = 0x44;
    *(uint8_t*)0x7fff001fefb5 = 0xe5;
    *(uint8_t*)0x7fff001fefb4 = 0x15;
    *(uint8_t*)0x7fff001fefb3 = 0x44;
    *(uint8_t*)0x7fff001fefb2 = 0x59;
    *(uint8_t*)0x7fff001fefb1 = 0x70;
    *(uint64_t*)0x7fff001fefb0 = v7854;

    // 0x180c4ba61: mov qword ptr [r12 + 0x190], rcx
    *(uint8_t*)0x7fff001fefd7 = t560;
    *(uint8_t*)0x7fff001fefd6 = t561;
    *(uint8_t*)0x7fff001fefd5 = t562;
    *(uint8_t*)0x7fff001fefd4 = t563;
    *(uint8_t*)0x7fff001fefd3 = t564;
    *(uint8_t*)0x7fff001fefd2 = t565;
    *(uint8_t*)0x7fff001fefd1 = t566;
    *(uint64_t*)0x7fff001fefd0 = v7934;

    // 0x180c4baa8: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x43;
    *(uint8_t*)0x7fff001fefde = 0xec;
    *(uint8_t*)0x7fff001fefdd = 0x7d;
    *(uint8_t*)0x7fff001fefdc = 0x6e;
    *(uint8_t*)0x7fff001fefdb = 0xe9;
    *(uint8_t*)0x7fff001fefda = 0x7d;
    *(uint8_t*)0x7fff001fefd9 = 0x94;
    *(uint64_t*)0x7fff001fefd8 = v8001;

    // 0x180c4bae3: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v8054;

    // 0x180402651: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x26;
    *(uint64_t*)0x7fff001fee38 = 0x180402656;

    // 0x18040265e: call 0x18000fb76
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x26;
    *(uint64_t*)0x7fff001feff8 = 0x180402663;

    // 0x18000fb76: push rsi
    *(uint8_t*)0x7fff001feff7 = t567;
    *(uint8_t*)0x7fff001feff6 = t568;
    *(uint8_t*)0x7fff001feff5 = t569;
    *(uint8_t*)0x7fff001feff4 = t570;
    *(uint8_t*)0x7fff001feff3 = t571;
    *(uint8_t*)0x7fff001feff2 = t572;
    *(uint8_t*)0x7fff001feff1 = t573;
    *(uint64_t*)0x7fff001feff0 = v8293;

    // 0x18000fb77: push rdi
    *(uint8_t*)0x7fff001fefef = t574;
    *(uint8_t*)0x7fff001fefee = t575;
    *(uint8_t*)0x7fff001fefed = t576;
    *(uint8_t*)0x7fff001fefec = t577;
    *(uint8_t*)0x7fff001fefeb = t578;
    *(uint8_t*)0x7fff001fefea = t579;
    *(uint8_t*)0x7fff001fefe9 = t580;
    *(uint64_t*)0x7fff001fefe8 = v8251;

    // 0x18000fb78: push rbx
    *(uint8_t*)0x7fff001fefe7 = t581;
    *(uint8_t*)0x7fff001fefe6 = t582;
    *(uint8_t*)0x7fff001fefe5 = t583;
    *(uint8_t*)0x7fff001fefe4 = t584;
    *(uint8_t*)0x7fff001fefe3 = t585;
    *(uint8_t*)0x7fff001fefe2 = t586;
    *(uint8_t*)0x7fff001fefe1 = t587;
    *(uint64_t*)0x7fff001fefe0 = v8285;

    // 0x18000fbff: test r8, rcx
    *(bytes<0>*)<sym> = t588;
```
