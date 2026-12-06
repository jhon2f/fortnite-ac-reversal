# Devirtualized pseudocode — chain driver_1403e2250

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e2250` |
| seed | `0x6ea4ffe1fee5248d` |
| insns_emulated | `4000` |
| expected_insns | `4814` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x142ad53c8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3712 |
| raw mem_writes | 2101 |
| stmts after lifting | 5813 |
| constant-only writes before fold | 4134 |
| constant-only writes after fold  | 4134 |
| byte-stores coalesced | 200 |
| stmts killed by DCE | 2884 |
| CSE duplicate RHS avoided | 9 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.15 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x53573788b8eb96a
   r12 = 0xffffffffffff
   r13 = 0xff
   rsp = 0x7fff001fea70
   rip = 0x142ad53cb
```

## CSE common sub-expressions

```
    t1 = (v3794 + v2057)
    t2 = (v4016 - v3917)
    t3 = (v4097 - v3889)
    t4 = (v4079 + v4112)
    t5 = (v4089 + v4099)
    t6 = (v4122 + v4031)
    t7 = (v4293 ^ v4289)
    t8 = (v4295 * v4289)
    t9 = (v4306 >> 0x3c)
   t10 = (v4315 >> 0x20)
   t11 = (v4317 >> (zext<64>(extract<7:0>(v4308)) & 0x3f))
   t12 = (v4333 ^ v4331)
   t13 = (v4337 * v4331)
   t14 = (v4348 >> 0x3c)
   t15 = (v4357 >> 0x20)
   t16 = (v4359 >> (zext<64>(extract<7:0>(v4350)) & 0x3f))
   t17 = (v4324 ^ v4302)
   t18 = (v4373 * v4289)
   t19 = (v4366 ^ v4344)
   t20 = (v4384 * v4331)
   t21 = (v4397 ^ v4395)
   t22 = (v4399 * v4395)
   t23 = (v4410 >> 0x3c)
   t24 = (v4419 >> 0x20)
   t25 = (v4421 >> (zext<64>(extract<7:0>(v4412)) & 0x3f))
   t26 = (v4428 ^ v4406)
   t27 = (v4435 * v4395)
   t28 = (v4130 + v3917)
   t29 = (v4391 ^ v4380)
   t30 = (v4539 + v4521)
   t31 = (v4442 ^ v4380)
   t32 = concat(0x0, ((v4571 == 1) ? 0x1 : 0x0))
   t33 = (v4577 ^ v4575)
   t34 = (v4579 * v4575)
   t35 = (v4590 >> 0x3c)
   t36 = (v4599 >> 0x20)
   t37 = (v4601 >> (zext<64>(extract<7:0>(v4592)) & 0x3f))
   t38 = (v4608 ^ v4586)
   t39 = (v4615 * v4575)
   t40 = (v4622 ^ v4380)
   t41 = concat(0x0, ((v4648 == 1) ? 0x1 : 0x0))
   t42 = zext<?>(v4652)
   t43 = (v4662 ^ v4660)
   t44 = (v4664 * v4660)
   t45 = (v4675 >> 0x3c)
   t46 = (v4684 >> 0x20)
   t47 = (v4686 >> (zext<64>(extract<7:0>(v4677)) & 0x3f))
   t48 = (v4693 ^ v4671)
   t49 = (v4700 * v4660)
   t50 = (v4707 ^ v4380)
   t51 = concat(0x0, ((v4733 == 1) ? 0x1 : 0x0))
   t52 = zext<?>(v4981)
   t53 = (v4541 * v4982)
   t54 = (v9570 - v9572)
   t55 = (v9582 + v9574)
   t56 = (v10944 ^ v10940)
   t57 = (v10946 * v10940)
   t58 = (v10957 >> 0x3c)
   t59 = (v10966 >> 0x20)
   t60 = (v10968 >> (zext<64>(extract<7:0>(v10959)) & 0x3f))
   t61 = (v10982 + v9572)
   t62 = (v10975 ^ v10953)
   t63 = (v10994 * v10940)
   t64 = (v11007 ^ v11005)
   t65 = (v11009 * v11005)
   t66 = (v11020 >> 0x3c)
   t67 = (v11029 >> 0x20)
   t68 = (v11031 >> (zext<64>(extract<7:0>(v11022)) & 0x3f))
   t69 = (v11038 ^ v11016)
   t70 = (v11045 * v11005)
   t71 = (v11080 - v10986)
   t72 = (v11001 ^ v11052)
   t73 = concat(0x0, ((v11116 == 1) ? 0x1 : 0x0))
   t74 = (v11129 ^ v11127)
   t75 = (v11131 * v11127)
   t76 = (v11142 >> 0x3c)
   t77 = (v11151 >> 0x20)
   t78 = (v11153 >> (zext<64>(extract<7:0>(v11144)) & 0x3f))
   t79 = (v11160 ^ v11138)
   t80 = (v11167 * v11127)
   t81 = (v11174 ^ v11052)
   t82 = concat(0x0, ((v11200 == 1) ? 0x1 : 0x0))
   t83 = (v11213 ^ v11211)
   t84 = (v11215 * v11211)
   t85 = (v11226 >> 0x3c)
   t86 = (v11235 >> 0x20)
   t87 = (v11237 >> (zext<64>(extract<7:0>(v11228)) & 0x3f))
   t88 = (v11244 ^ v11222)
   t89 = (v11251 * v11211)
   t90 = (v11258 ^ v11052)
   t91 = concat(0x0, ((v11277 == 1) ? 0x1 : 0x0))
   t92 = concat(0x0, (((v11200 == 1) ? 0x1 : 0x0) & ((v11116 == 1) ? 0x1 : 0x0)))
   t93 = zext<?>(v11299)
   t94 = (v11311 ^ v11309)
   t95 = (v11313 * v11309)
   t96 = (v11324 >> 0x3c)
   t97 = (v11333 >> 0x20)
   t98 = (v11337 >> (zext<64>(extract<7:0>(v11326)) & 0x3f))
   t99 = zext<?>(v11352)
  t100 = zext<?>(v11355)
  t101 = (v11344 ^ v11335)
  t102 = (v11365 * v11309)
  t103 = (v11372 ^ v11052)
  t104 = (v11394 - v10986)
  t105 = (v11396 - v11090)
  t106 = (v11412 + v11404)
  t107 = (v11414 * v11363)
  t108 = (v11537 - v10986)
  t109 = (v11539 - v11090)
  t110 = (v11547 - v11520)
  t111 = (v11563 + v11555)
  t112 = (v11090 + v11520)
  t113 = (v11590 + v10986)
  t114 = (v11602 - v11594)
  t115 = (v11663 - v10986)
  t116 = (v11670 - v11090)
  t117 = (v11678 - v11520)
  t118 = (v11698 - v11694)
  t119 = (v11714 + v11706)
  t120 = (v10986 + v3837)
  t121 = (v11724 + v11590)
  t122 = (v11740 + v11694)
  t123 = (v11756 + v11748)
  t124 = (v11802 ^ v11823)
  t125 = (v11832 - v11825)
  t126 = (v11858 * v11834)
  t127 = (v11882 ^ v11823)
  t128 = (v11897 - v11825)
  t129 = (v11825 + v11865)
  t130 = (v11899 - v11865)
  t131 = (v11925 + v11907)
  t132 = (v11948 - v11950)
  t133 = (v11960 + v11950)
  t134 = (v11890 - v11983)
  t135 = (v11993 + v11983)
  t136 = (v12016 + v3803)
  t137 = (v12018 - v12037)
  t138 = (v12047 + v12037)
  t139 = (v14766 | v11062)
  t140 = (v14892 * v14863)
  t141 = (v14756 + v14899)
  t142 = (v14911 - v14899)
  t143 = (v14863 - v14899)
  t144 = (v14957 + v14939)
  t145 = zext<?>(v20211)
  t146 = concat(extract<63:8>(v20212), (((v11277 == 1) ? 0x1 : 0x0) & v11124))
  t147 = concat(extract<63:8>(v20212), ((((v11277 == 1) ? 0x1 : 0x0) & v11124) & v11208))
  t148 = zext<?>(v20229)
  t149 = zext<?>(v20232)
  t150 = zext<?>(v20240)
  t151 = (v20140 * v20358)
  t152 = (v20358 * v20132)
  t153 = extract<127:64>((zext<?>(v20358) * 0x474bfe663e00bcc5))
  t154 = (v20381 + v20376)
  t155 = (v20380 + v20054)
  t156 = ((v20385 + v20068) + zext<?>(v20395))
  t157 = (v20459 - v20433)
  t158 = (v20477 + v20451)
  t159 = extract<63:56>(v2048)
  t160 = extract<55:48>(v2048)
  t161 = extract<47:40>(v2048)
  t162 = extract<39:32>(v2048)
  t163 = extract<31:24>(v2048)
  t164 = extract<23:16>(v2048)
  t165 = extract<15:8>(v2048)
  t166 = extract<63:56>(v2050)
  t167 = extract<55:48>(v2050)
  t168 = extract<47:40>(v2050)
  t169 = extract<39:32>(v2050)
  t170 = extract<31:24>(v2050)
  t171 = extract<23:16>(v2050)
  t172 = extract<15:8>(v2050)
  t173 = extract<63:56>(v2054)
  t174 = extract<55:48>(v2054)
  t175 = extract<47:40>(v2054)
  t176 = extract<39:32>(v2054)
  t177 = extract<31:24>(v2054)
  t178 = extract<23:16>(v2054)
  t179 = extract<15:8>(v2054)
  t180 = extract<63:56>(v2058)
  t181 = extract<55:48>(v2058)
  t182 = extract<47:40>(v2058)
  t183 = extract<39:32>(v2058)
  t184 = extract<31:24>(v2058)
  t185 = extract<23:16>(v2058)
  t186 = extract<15:8>(v2058)
  t187 = extract<63:56>(v2056)
  t188 = extract<55:48>(v2056)
  t189 = extract<47:40>(v2056)
  t190 = extract<39:32>(v2056)
  t191 = extract<31:24>(v2056)
  t192 = extract<23:16>(v2056)
  t193 = extract<15:8>(v2056)
  t194 = extract<63:56>(v2051)
  t195 = extract<55:48>(v2051)
  t196 = extract<47:40>(v2051)
  t197 = extract<39:32>(v2051)
  t198 = extract<31:24>(v2051)
  t199 = extract<23:16>(v2051)
  t200 = extract<15:8>(v2051)
  t201 = extract<63:56>(v2053)
  t202 = extract<55:48>(v2053)
  t203 = extract<47:40>(v2053)
  t204 = extract<39:32>(v2053)
  t205 = extract<31:24>(v2053)
  t206 = extract<23:16>(v2053)
  t207 = extract<15:8>(v2053)
  t208 = extract<63:56>(v2055)
  t209 = extract<55:48>(v2055)
  t210 = extract<47:40>(v2055)
  t211 = extract<39:32>(v2055)
  t212 = extract<31:24>(v2055)
  t213 = extract<23:16>(v2055)
  t214 = extract<15:8>(v2055)
  t215 = extract<63:56>(v2057)
  t216 = extract<55:48>(v2057)
  t217 = extract<47:40>(v2057)
  t218 = extract<39:32>(v2057)
  t219 = extract<31:24>(v2057)
  t220 = extract<23:16>(v2057)
  t221 = extract<15:8>(v2057)
  t222 = extract<63:56>(v2403)
  t223 = extract<55:48>(v2403)
  t224 = extract<47:40>(v2403)
  t225 = extract<39:32>(v2403)
  t226 = extract<31:24>(v2403)
  t227 = extract<23:16>(v2403)
  t228 = extract<15:8>(v2403)
  t229 = extract<63:56>(v2059)
  t230 = extract<55:48>(v2059)
  t231 = extract<47:40>(v2059)
  t232 = extract<39:32>(v2059)
  t233 = extract<31:24>(v2059)
  t234 = extract<23:16>(v2059)
  t235 = extract<15:8>(v2059)
  t236 = extract<63:56>(v2049)
  t237 = extract<55:48>(v2049)
  t238 = extract<47:40>(v2049)
  t239 = extract<39:32>(v2049)
  t240 = extract<31:24>(v2049)
  t241 = extract<23:16>(v2049)
  t242 = extract<15:8>(v2049)
  t243 = extract<63:56>(v3803)
  t244 = extract<55:48>(v3803)
  t245 = extract<47:40>(v3803)
  t246 = extract<39:32>(v3803)
  t247 = extract<31:24>(v3803)
  t248 = extract<23:16>(v3803)
  t249 = extract<15:8>(v3803)
  t250 = extract<63:56>(v3822)
  t251 = extract<55:48>(v3822)
  t252 = extract<47:40>(v3822)
  t253 = extract<39:32>(v3822)
  t254 = extract<31:24>(v3822)
  t255 = extract<23:16>(v3822)
  t256 = extract<15:8>(v3822)
  t257 = extract<63:56>(v3850)
  t258 = extract<55:48>(v3850)
  t259 = extract<47:40>(v3850)
  t260 = extract<39:32>(v3850)
  t261 = extract<31:24>(v3850)
  t262 = extract<23:16>(v3850)
  t263 = extract<15:8>(v3850)
  t264 = extract<63:56>(v3863)
  t265 = extract<55:48>(v3863)
  t266 = extract<47:40>(v3863)
  t267 = extract<39:32>(v3863)
  t268 = extract<31:24>(v3863)
  t269 = extract<23:16>(v3863)
  t270 = extract<15:8>(v3863)
  t271 = extract<63:56>(v3891)
  t272 = extract<55:48>(v3891)
  t273 = extract<47:40>(v3891)
  t274 = extract<39:32>(v3891)
  t275 = extract<31:24>(v3891)
  t276 = extract<23:16>(v3891)
  t277 = extract<15:8>(v3891)
  t278 = extract<63:56>(v3919)
  t279 = extract<55:48>(v3919)
  t280 = extract<47:40>(v3919)
  t281 = extract<39:32>(v3919)
  t282 = extract<31:24>(v3919)
  t283 = extract<23:16>(v3919)
  t284 = extract<15:8>(v3919)
  t285 = extract<63:56>(v3958)
  t286 = extract<55:48>(v3958)
  t287 = extract<47:40>(v3958)
  t288 = extract<39:32>(v3958)
  t289 = extract<31:24>(v3958)
  t290 = extract<23:16>(v3958)
  t291 = extract<15:8>(v3958)
  t292 = extract<63:56>(v3917)
  t293 = extract<55:48>(v3917)
  t294 = extract<47:40>(v3917)
  t295 = extract<39:32>(v3917)
  t296 = extract<31:24>(v3917)
  t297 = extract<23:16>(v3917)
  t298 = extract<15:8>(v3917)
  t299 = extract<63:56>(v3889)
  t300 = extract<55:48>(v3889)
  t301 = extract<47:40>(v3889)
  t302 = extract<39:32>(v3889)
  t303 = extract<31:24>(v3889)
  t304 = extract<23:16>(v3889)
  t305 = extract<15:8>(v3889)
  t306 = extract<63:56>(v4446)
  t307 = extract<55:48>(v4446)
  t308 = extract<47:40>(v4446)
  t309 = extract<39:32>(v4446)
  t310 = extract<31:24>(v4446)
  t311 = extract<23:16>(v4446)
  t312 = extract<15:8>(v4446)
  t313 = extract<63:56>(v4461)
  t314 = extract<55:48>(v4461)
  t315 = extract<47:40>(v4461)
  t316 = extract<39:32>(v4461)
  t317 = extract<31:24>(v4461)
  t318 = extract<23:16>(v4461)
  t319 = extract<15:8>(v4461)
  t320 = extract<63:56>(v4521)
  t321 = extract<55:48>(v4521)
  t322 = extract<47:40>(v4521)
  t323 = extract<39:32>(v4521)
  t324 = extract<31:24>(v4521)
  t325 = extract<23:16>(v4521)
  t326 = extract<15:8>(v4521)
  t327 = (v4549 - v4556)
  t328 = (v4626 - v4633)
  t329 = (extract<31:0>(v4573) & extract<31:0>(v4650))
  t330 = (v4711 - v4718)
  t331 = (extract<31:0>(v4739) & v4652)
  t332 = extract<63:56>(v4982)
  t333 = extract<55:48>(v4982)
  t334 = extract<47:40>(v4982)
  t335 = extract<39:32>(v4982)
  t336 = extract<31:24>(v4981)
  t337 = extract<23:16>(v4981)
  t338 = extract<15:8>(v4981)
  t339 = extract<63:56>(v5285)
  t340 = extract<55:48>(v5285)
  t341 = extract<47:40>(v5285)
  t342 = extract<39:32>(v5285)
  t343 = extract<31:24>(v5285)
  t344 = extract<23:16>(v5285)
  t345 = extract<15:8>(v5285)
  t346 = (v11094 - v11101)
  t347 = extract<31:0>(v11118)
  t348 = (v11178 - v11185)
  t349 = extract<31:0>(v11202)
  t350 = (v11262 - v11269)
  t351 = ((v11277 == 1) ? 0x1 : 0x0)
  t352 = extract<31:0>(v11281)
  t353 = (extract<31:0>(v11281) & 0x1)
  t354 = (((v11200 == 1) ? 0x1 : 0x0) & ((v11116 == 1) ? 0x1 : 0x0))
  t355 = zext<?>(v11351)
  t356 = (v11299 & v11352)
  t357 = extract<63:56>(v11376)
  t358 = extract<55:48>(v11376)
  t359 = extract<47:40>(v11376)
  t360 = extract<39:32>(v11376)
  t361 = extract<31:24>(v11376)
  t362 = extract<23:16>(v11376)
  t363 = extract<15:8>(v11376)
  t364 = extract<63:56>(v11363)
  t365 = extract<55:48>(v11363)
  t366 = extract<47:40>(v11363)
  t367 = extract<39:32>(v11363)
  t368 = extract<31:24>(v11355)
  t369 = extract<23:16>(v11355)
  t370 = extract<15:8>(v11355)
  t371 = extract<63:56>(v11770)
  t372 = extract<55:48>(v11770)
  t373 = extract<47:40>(v11770)
  t374 = extract<39:32>(v11770)
  t375 = extract<31:24>(v11770)
  t376 = extract<23:16>(v11770)
  t377 = extract<15:8>(v11770)
  t378 = extract<63:56>(v11929)
  t379 = extract<55:48>(v11929)
  t380 = extract<47:40>(v11929)
  t381 = extract<39:32>(v11929)
  t382 = extract<31:24>(v11929)
  t383 = extract<23:16>(v11929)
  t384 = extract<15:8>(v11929)
  t385 = extract<63:56>(v11964)
  t386 = extract<55:48>(v11964)
  t387 = extract<47:40>(v11964)
  t388 = extract<39:32>(v11964)
  t389 = extract<31:24>(v11964)
  t390 = extract<23:16>(v11964)
  t391 = extract<15:8>(v11964)
  t392 = extract<63:56>(v11997)
  t393 = extract<55:48>(v11997)
  t394 = extract<47:40>(v11997)
  t395 = extract<39:32>(v11997)
  t396 = extract<31:24>(v11997)
  t397 = extract<23:16>(v11997)
  t398 = extract<15:8>(v11997)
  t399 = extract<63:56>(v12018)
  t400 = extract<55:48>(v12018)
  t401 = extract<47:40>(v12018)
  t402 = extract<39:32>(v12018)
  t403 = extract<31:24>(v12018)
  t404 = extract<23:16>(v12018)
  t405 = extract<15:8>(v12018)
  t406 = extract<63:56>(v12051)
  t407 = extract<55:48>(v12051)
  t408 = extract<47:40>(v12051)
  t409 = extract<39:32>(v12051)
  t410 = extract<31:24>(v12051)
  t411 = extract<23:16>(v12051)
  t412 = extract<15:8>(v12051)
  t413 = extract<63:56>(v14961)
  t414 = extract<55:48>(v14961)
  t415 = extract<47:40>(v14961)
  t416 = extract<39:32>(v14961)
  t417 = extract<31:24>(v14961)
  t418 = extract<23:16>(v14961)
  t419 = extract<15:8>(v14961)
  t420 = ((((v11277 == 1) ? 0x1 : 0x0) & v11124) & v11208)
  t421 = zext<?>(v20228)
  t422 = (v20229 & 0x1)
  t423 = (v20232 | 0x1)
  t424 = extract<63:56>(v20358)
  t425 = extract<55:48>(v20358)
  t426 = extract<47:40>(v20358)
  t427 = extract<39:32>(v20358)
  t428 = extract<31:24>(v20240)
  t429 = extract<23:16>(v20240)
  t430 = extract<15:8>(v20240)
  t431 = extract<63:56>(v20393)
  t432 = extract<55:48>(v20393)
  t433 = extract<47:40>(v20393)
  t434 = extract<39:32>(v20393)
  t435 = extract<31:24>(v20393)
  t436 = extract<23:16>(v20393)
  t437 = extract<15:8>(v20393)
  t438 = extract<63:56>(v20412)
  t439 = extract<55:48>(v20412)
  t440 = extract<47:40>(v20412)
  t441 = extract<39:32>(v20412)
  t442 = extract<31:24>(v20412)
  t443 = extract<23:16>(v20412)
  t444 = extract<15:8>(v20412)
  t445 = extract<63:56>(v20481)
  t446 = extract<55:48>(v20481)
  t447 = extract<47:40>(v20481)
  t448 = extract<39:32>(v20481)
  t449 = extract<31:24>(v20481)
  t450 = extract<23:16>(v20481)
  t451 = extract<15:8>(v20481)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142669e5e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142ad141c: mov rbp, rsp
    rbp = v2796;

    // 0x142ad141f: sub rsp, 0x3c0
    rsp = 0x7fff001fea70;

    // 0x142ad1426: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x142ad142e: mov r9, r12
    r9 = v2673;

    // 0x142ad1438: mov r10, qword ptr [r12 + 0x1a8]
    r10 = v2757;

    // 0x142ad147d: mov rdx, rsi
    rdx = v2902;

    // 0x142ad1487: mov r8, qword ptr [r9 + 0x1a0]
    r8 = v2742;

    // 0x142ad148e: mov r14, r9
    r14 = v2820;

    // 0x142ad14a6: mov rcx, rax
    rcx = v2934;

    // 0x142ad14b9: imul rsi, rdx
    rsi = v2965;

    // 0x142ad14e1: mov rdi, r8
    rdi = v2917;

    // 0x142ad14eb: mov rcx, rdi
    rcx = v3023;

    // 0x142ad14f2: mov r9, rdi
    r9 = v3023;

    // 0x142ad150d: mov rdi, r8
    rdi = v2917;

    // 0x142ad1517: mov rcx, rdi
    rcx = v3074;

    // 0x142ad151e: mov rdx, rdi
    rdx = v3074;

    // 0x142ad1532: mov r11, r8
    r11 = v2917;

    // 0x142ad1535: mov rbx, r8
    rbx = v2917;

    // 0x142ad1546: mov rcx, r11
    rcx = v3127;

    // 0x142ad154d: mov r8, r11
    r8 = v3127;

    // 0x142ad156f: mov rdi, rbx
    rdi = v3107;

    // 0x142ad1579: mov rcx, rdi
    rcx = v3189;

    // 0x142ad1580: mov r10, rdi
    r10 = v3189;

    // 0x142ad15fd: mov rdx, qword ptr [r14 + 0xf0]
    rdx = v2406;

    // 0x142ad160e: mov r11, rdx
    r11 = v3366;

    // 0x142ad1611: xor r11, r10
    r11 = v3368;

    // 0x142ad1618: mov rcx, r11
    rcx = v3379;

    // 0x142ad161f: mov r9, r11
    r9 = v3379;

    // 0x142ad163a: mov r11, rdx
    r11 = v3366;

    // 0x142ad163d: xor r11, r10
    r11 = v3419;

    // 0x142ad1644: mov rcx, r11
    rcx = v3430;

    // 0x142ad164b: mov rax, r11
    rax = v3430;

    // 0x142ad168f: mov r10, rdx
    r10 = v3366;

    // 0x142ad1699: xor r10, r9
    r10 = v3513;

    // 0x142ad16a0: mov rcx, r10
    rcx = v3535;

    // 0x142ad16a7: mov r11, r10
    r11 = v3535;

    // 0x142ad16df: xor rdx, r9
    rdx = v3609;

    // 0x142ad16e6: mov rcx, rdx
    rcx = v3618;

    // 0x142ad16ed: mov r11, rdx
    r11 = v3618;

    // 0x142ad1716: or r8, qword ptr [rbp - 0x60]
    r8 = v3364;

    // 0x142ad171d: or rsi, rdi
    rsi = v3329;

    // 0x142ad173e: or rcx, rdi
    rcx = v3736;

    // 0x142ad1745: or rsi, rcx
    rsi = v3695;

    // 0x142ad1752: imul rcx, rsi
    rcx = v3774;

    // 0x142ad176d: mov r9, qword ptr [rbp - 0x88]
    r9 = v2833;

    // 0x142ad1777: mov rdi, qword ptr [rbp - 0x1f0]
    rdi = v2820;

    // 0x142ad177e: add rax, qword ptr [rdi + 0x120]
    rax = t1;

    // 0x142ad178c: imul rsi, qword ptr [rdi + 0x100]
    rsi = v2055;

    // 0x142ad179b: mov rcx, qword ptr [rdi]
    rcx = v2710;

    // 0x142ad17a5: mov rax, qword ptr [rdi + 8]
    rax = v2048;

    // 0x142ad17b0: mov rax, qword ptr [rdi + 0x30]
    rax = v2050;

    // 0x142ad17c6: mov rsi, qword ptr [rdi + 0x50]
    rsi = v2054;

    // 0x142ad17ca: mov rax, qword ptr [rdi + 0x88]
    rax = v2058;

    // 0x142ad17d5: mov r8, qword ptr [rdi + 0xa8]
    r8 = v2315;

    // 0x142ad17e3: mov rdx, qword ptr [rdi + 0xf8]
    rdx = v2053;

    // 0x142ad17ea: mov rax, qword ptr [rdi + 0x150]
    rax = v2403;

    // 0x142ad1814: mov rax, qword ptr [rdi + 0x170]
    rax = v2049;

    // 0x142ad183e: mov rcx, qword ptr [rdi + 0x198]
    rcx = v2729;

    // 0x142ad1863: mov rcx, r15
    rcx = v4014;

    // 0x142ad1866: mov rax, rdx
    rax = v3917;

    // 0x142ad1870: sub rcx, rdx
    rcx = t2;

    // 0x142ad1873: mov r13, qword ptr [rbp - 0x118]
    r13 = v2902;

    // 0x142ad187a: mov rdx, r13
    rdx = v4039;

    // 0x142ad187d: imul rdx, rcx
    rdx = v4031;

    // 0x142ad1893: mov r12, r9
    r12 = v3792;

    // 0x142ad18b0: mov rdx, r15
    rdx = v4014;

    // 0x142ad18b3: mov rax, rsi
    rax = v3889;

    // 0x142ad18bd: sub rdx, rsi
    rdx = t3;

    // 0x142ad18c0: lea rsi, [rdi + rdx]
    rsi = t4;

    // 0x142ad18c4: mov r10, rdi
    r10 = v4079;

    // 0x142ad18c7: imul rsi, r13
    rsi = v4120;

    // 0x142ad18cb: lea rdi, [r9 + rax]
    rdi = t5;

    // 0x142ad18cf: mov r11, r9
    r11 = v4089;

    // 0x142ad18db: imul rdx, r13
    rdx = v4112;

    // 0x142ad18f1: mov rax, qword ptr [rbp - 0x18]
    rax = v2934;

    // 0x142ad1905: imul rsi, r13
    rsi = v4168;

    // 0x142ad1909: mov r14, qword ptr [rbp - 0x168]
    r14 = v2818;

    // 0x142ad1920: movdqu xmm2, xmmword ptr [rax + rdx]
    zmm2 = 0x0;

    // 0x142ad1925: add r10, rcx
    r10 = t6;

    // 0x142ad1928: mov rbx, r10
    rbx = v4202;

    // 0x142ad1938: mov rcx, r8
    rcx = v3904;

    // 0x142ad194e: mov r10, rax
    r10 = v4241;

    // 0x142ad197f: mov r9, qword ptr [rbp - 0x68]
    r9 = v3891;

    // 0x142ad1983: mov rsi, r9
    rsi = v4291;

    // 0x142ad1986: xor rsi, rax
    rsi = t7;

    // 0x142ad1989: imul rsi, rax
    rsi = t8;

    // 0x142ad198d: mov rcx, rsi
    rcx = v4302;

    // 0x142ad1990: shr rcx, 0x3c
    rcx = t9;

    // 0x142ad1994: mov rdx, rsi
    rdx = v4302;

    // 0x142ad1997: shr rdx, 0x20
    rdx = t10;

    // 0x142ad199b: shr rdx, cl
    rdx = t11;

    // 0x142ad19a8: mov r8, r9
    r8 = v4291;

    // 0x142ad19ab: mov r14, r9
    r14 = v4291;

    // 0x142ad19ae: xor r8, rdi
    r8 = t12;

    // 0x142ad19b1: imul r8, rdi
    r8 = t13;

    // 0x142ad19b5: mov rcx, r8
    rcx = v4344;

    // 0x142ad19b8: shr rcx, 0x3c
    rcx = t14;

    // 0x142ad19bc: mov r9, r8
    r9 = v4344;

    // 0x142ad19bf: shr r9, 0x20
    r9 = t15;

    // 0x142ad19c3: shr r9, cl
    r9 = t16;

    // 0x142ad19c6: xor rdx, rsi
    rdx = t17;

    // 0x142ad19c9: imul rdx, rax
    rdx = t18;

    // 0x142ad19cd: xor r9, r8
    r9 = t19;

    // 0x142ad19d0: imul r9, rdi
    r9 = t20;

    // 0x142ad19de: mov rsi, r14
    rsi = v4335;

    // 0x142ad19e1: xor rsi, rax
    rsi = t21;

    // 0x142ad19e4: imul rsi, rax
    rsi = t22;

    // 0x142ad19e8: mov rcx, rsi
    rcx = v4406;

    // 0x142ad19eb: shr rcx, 0x3c
    rcx = t23;

    // 0x142ad19ef: mov rdi, rsi
    rdi = v4406;

    // 0x142ad19f2: shr rdi, 0x20
    rdi = t24;

    // 0x142ad19f6: shr rdi, cl
    rdi = t25;

    // 0x142ad19f9: xor rdi, rsi
    rdi = t26;

    // 0x142ad19fc: imul rdi, rax
    rdi = t27;

    // 0x142ad1a00: imul rbx, r13
    rbx = v4210;

    // 0x142ad1a0b: add r11, qword ptr [rbp - 0x128]
    r11 = t28;

    // 0x142ad1a1c: mov r15, r12
    r15 = v4075;

    // 0x142ad1a2f: imul r10, qword ptr [rbp - 0x1c8]
    r10 = v4249;

    // 0x142ad1a3e: xor r9, rdx
    r9 = t29;

    // 0x142ad1a52: add r13, r9
    r13 = t30;

    // 0x142ad1a55: xor rdi, rdx
    rdi = t31;

    // 0x142ad1a67: sete al
    rax = t32;

    // 0x142ad1a74: mov rdi, r14
    rdi = v4335;

    // 0x142ad1a77: xor rdi, rsi
    rdi = t33;

    // 0x142ad1a7a: imul rdi, rsi
    rdi = t34;

    // 0x142ad1a7e: mov rcx, rdi
    rcx = v4586;

    // 0x142ad1a81: shr rcx, 0x3c
    rcx = t35;

    // 0x142ad1a85: mov r8, rdi
    r8 = v4586;

    // 0x142ad1a88: shr r8, 0x20
    r8 = t36;

    // 0x142ad1a8c: shr r8, cl
    r8 = t37;

    // 0x142ad1a8f: xor r8, rdi
    r8 = t38;

    // 0x142ad1a92: imul r8, rsi
    r8 = t39;

    // 0x142ad1a96: xor r8, rdx
    r8 = t40;

    // 0x142ad1aa8: sete sil
    rsi = t41;

    // 0x142ad1aac: and eax, esi
    rax = t42;

    // 0x142ad1ab8: mov rdi, r14
    rdi = v4335;

    // 0x142ad1abb: xor rdi, rsi
    rdi = t43;

    // 0x142ad1abe: imul rdi, rsi
    rdi = t44;

    // 0x142ad1ac2: mov rcx, rdi
    rcx = v4671;

    // 0x142ad1ac5: shr rcx, 0x3c
    rcx = t45;

    // 0x142ad1ac9: mov r8, rdi
    r8 = v4671;

    // 0x142ad1acc: shr r8, 0x20
    r8 = t46;

    // 0x142ad1ad0: shr r8, cl
    r8 = t47;

    // 0x142ad1ad3: xor r8, rdi
    r8 = t48;

    // 0x142ad1ad6: imul r8, rsi
    r8 = t49;

    // 0x142ad1ada: xor r8, rdx
    r8 = t50;

    // 0x142ad1aec: pshufd xmm3, xmm2, 0xee
    zmm3 = 0x0;

    // 0x142ad1af1: sete dl
    rdx = t51;

    // 0x142ad1af4: mov rdi, rdx
    rdi = v4737;

    // 0x142ad1afc: mov rcx, r8
    rcx = v4741;

    // 0x142ad1b03: mov rdx, rcx
    rdx = v4745;

    // 0x142ad1b12: mov rcx, r11
    rcx = v4765;

    // 0x142ad1b38: mov rdx, r11
    rdx = v4765;

    // 0x142ad1b58: mov rdx, r8
    rdx = v4741;

    // 0x142ad1b66: or rcx, rdx
    rcx = v4866;

    // 0x142ad1b83: or rcx, rdx
    rcx = v4891;

    // 0x142ad1b93: or r14, rcx
    r14 = v4907;

    // 0x142ad1ba0: mov rsi, r14
    rsi = v4923;

    // 0x142ad1ba7: xor rsi, rdx
    rsi = v4930;

    // 0x142ad1bae: mov rcx, rsi
    rcx = v4952;

    // 0x142ad1bb5: mov rbx, rsi
    rbx = v4952;

    // 0x142ad1bbf: and edi, eax
    rdi = t52;

    // 0x142ad1bd9: mov rdx, r14
    rdx = v4923;

    // 0x142ad1bdc: xor rdx, rax
    rdx = v5011;

    // 0x142ad1be3: mov rcx, rdx
    rcx = v5022;

    // 0x142ad1bea: mov rsi, rdx
    rsi = v5022;

    // 0x142ad1bfb: mov r14, rsi
    r14 = v5058;

    // 0x142ad1c02: mov rax, r8
    rax = v4741;

    // 0x142ad1c09: mov rcx, rax
    rcx = v5077;

    // 0x142ad1c13: mov rax, r8
    rax = v4741;

    // 0x142ad1c2f: mov rcx, r11
    rcx = v4765;

    // 0x142ad1c49: mov rsi, r8
    rsi = v4741;

    // 0x142ad1c79: mov r12, rdx
    r12 = v5263;

    // 0x142ad1c80: or r12, rsi
    r12 = v5224;

    // 0x142ad1c83: pshufd xmm0, xmm0, 0xee
    zmm0 = 0x0;

    // 0x142ad1c88: pshufd xmm1, xmm1, 0xee
    zmm1 = 0x0;

    // 0x142ad1c8d: imul r13, rdi
    r13 = t53;

    // 0x142ad1c9c: mov rsi, r8
    rsi = v4741;

    // 0x142ad1cce: mov rsi, r8
    rsi = v4741;

    // 0x142ad1d04: mov rdi, rsi
    rdi = v5411;

    // 0x142ad1d07: mov r11, rsi
    r11 = v5411;

    // 0x142ad1d15: mov rsi, r9
    rsi = v5231;

    // 0x142ad1d1c: mov rdi, r14
    rdi = v5436;

    // 0x142ad1d2a: mov rdi, r10
    rdi = v5242;

    // 0x142ad1d67: or r12, rax
    r12 = v5600;

    // 0x142ad1d6a: mov rax, r9
    rax = v5231;

    // 0x142ad1d71: mov rcx, r10
    rcx = v5242;

    // 0x142ad1d7e: mov rax, r8
    rax = v5649;

    // 0x142ad1d92: or r12, rax
    r12 = v5653;

    // 0x142ad1d95: mov rdx, r11
    rdx = v5471;

    // 0x142ad1da0: mov rdx, r14
    rdx = v5436;

    // 0x142ad1db0: mov rdx, r11
    rdx = v5471;

    // 0x142ad1dbe: mov rax, r9
    rax = v5231;

    // 0x142ad1dc5: mov r13, r14
    r13 = v5436;

    // 0x142ad1dcc: mov rdi, r10
    rdi = v5242;

    // 0x142ad1e06: or r12, rax
    r12 = v5849;

    // 0x142ad1e12: mov rax, rcx
    rax = v5882;

    // 0x142ad1e15: mov rdx, rcx
    rdx = v5882;

    // 0x142ad1e30: or r12, rax
    r12 = v5899;

    // 0x142ad1e76: or r12, rax
    r12 = v6023;

    // 0x142ad1e79: mov rdi, r9
    rdi = v5231;

    // 0x142ad1e80: mov rax, r10
    rax = v5242;

    // 0x142ad1e90: mov rdi, rdx
    rdi = v6074;

    // 0x142ad1ea4: or r12, rdi
    r12 = v6078;

    // 0x142ad1eae: mov rsi, r11
    rsi = v5471;

    // 0x142ad1ebf: mov rsi, r14
    rsi = v5436;

    // 0x142ad1ed1: mov rsi, r11
    rsi = v5471;

    // 0x142ad1edc: mov rdi, r9
    rdi = v5231;

    // 0x142ad1ee3: mov rsi, r14
    rsi = v5436;

    // 0x142ad1eee: mov r15, r10
    r15 = v5242;

    // 0x142ad1f2a: or r12, rax
    r12 = v6303;

    // 0x142ad1f37: mov rdi, r12
    rdi = v6319;

    // 0x142ad1f3a: xor rdi, rax
    rdi = v6326;

    // 0x142ad1f41: mov rcx, rdi
    rcx = v6337;

    // 0x142ad1f48: mov rdx, rdi
    rdx = v6337;

    // 0x142ad1f59: mov r11, rdx
    r11 = v6373;

    // 0x142ad1f66: mov rax, r12
    rax = v6319;

    // 0x142ad1f69: xor rax, rdx
    rax = v6379;

    // 0x142ad1f70: mov rcx, rax
    rcx = v6390;

    // 0x142ad1f77: mov rdi, rax
    rdi = v6390;

    // 0x142ad1fb0: mov r11, r10
    r11 = v5242;

    // 0x142ad1fce: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4765;

    // 0x142ad203a: mov rax, r11
    rax = v6497;

    // 0x142ad2044: mov r15, r11
    r15 = v6497;

    // 0x142ad204b: mov rdx, r9
    rdx = v5231;

    // 0x142ad2055: mov rdi, r9
    rdi = v5231;

    // 0x142ad2077: mov r15, r14
    r15 = v5436;

    // 0x142ad2082: mov rsi, qword ptr [rbp - 0x148]
    rsi = v5471;

    // 0x142ad2089: mov r11, rsi
    r11 = v6844;

    // 0x142ad209b: mov rbx, r14
    rbx = v5436;

    // 0x142ad20a3: mov rax, r14
    rax = v5436;

    // 0x142ad20b5: mov rax, rsi
    rax = v6844;

    // 0x142ad20f2: mov rax, qword ptr [rbp - 0x50]
    rax = v5698;

    // 0x142ad20f6: mov r8, qword ptr [rbp - 0x48]
    r8 = v5678;

    // 0x142ad2115: mov rdi, r8
    rdi = v7027;

    // 0x142ad214f: mov rax, r14
    rax = v5436;

    // 0x142ad2156: mov r9, rsi
    r9 = v6844;

    // 0x142ad2163: mov rax, rdx
    rax = v7203;

    // 0x142ad2171: or rax, rcx
    rax = v7170;

    // 0x142ad217b: mov rcx, r14
    rcx = v5436;

    // 0x142ad2182: mov rdi, r9
    rdi = v7186;

    // 0x142ad21b9: or rax, rcx
    rax = v7331;

    // 0x142ad21bc: mov r8, qword ptr [rbp - 0x18]
    r8 = v4765;

    // 0x142ad21d5: mov rdi, r11
    rdi = v7384;

    // 0x142ad21e9: or rax, rdi
    rax = v7388;

    // 0x142ad21ec: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4741;

    // 0x142ad224a: or rax, rcx
    rax = v7542;

    // 0x142ad224d: mov rdx, r8
    rdx = v7354;

    // 0x142ad2259: mov rcx, r11
    rcx = v7577;

    // 0x142ad226d: or rax, rcx
    rax = v7581;

    // 0x142ad22c0: or rax, rcx
    rax = v7719;

    // 0x142ad22c3: mov rdx, qword ptr [rbp - 0x160]
    rdx = v6141;

    // 0x142ad22cc: mov r8, qword ptr [rbp - 0x98]
    r8 = v6114;

    // 0x142ad22d9: mov rsi, rdx
    rsi = v7756;

    // 0x142ad22f4: or rax, rsi
    rax = v7771;

    // 0x142ad22fa: mov rsi, r8
    rsi = v7746;

    // 0x142ad230e: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6205;

    // 0x142ad2337: or rax, rcx
    rax = v7886;

    // 0x142ad2344: mov rdi, rax
    rdi = v7902;

    // 0x142ad2347: xor rdi, rsi
    rdi = v7909;

    // 0x142ad234e: mov rcx, rdi
    rcx = v7920;

    // 0x142ad2355: mov rdx, rdi
    rdx = v7920;

    // 0x142ad236c: mov r11, rax
    r11 = v7902;

    // 0x142ad236f: xor r11, rdi
    r11 = v7956;

    // 0x142ad2376: mov rcx, r11
    rcx = v7967;

    // 0x142ad237d: mov r8, r11
    r8 = v7967;

    // 0x142ad239c: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6848;

    // 0x142ad23b2: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6919;

    // 0x142ad23d5: mov r11, r9
    r11 = v7186;

    // 0x142ad23f7: mov r9, rdi
    r9 = v8190;

    // 0x142ad240a: mov r13, r14
    r13 = v5436;

    // 0x142ad248d: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v5473;

    // 0x142ad24c5: mov r14, qword ptr [rbp - 0x18]
    r14 = v4765;

    // 0x142ad2524: mov r14, qword ptr [rbp - 0xa0]
    r14 = v5231;

    // 0x142ad2531: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v6497;

    // 0x142ad2544: mov r10, rdx
    r10 = v8705;

    // 0x142ad254b: or r10, rcx
    r10 = v8668;

    // 0x142ad2595: or r10, rcx
    r10 = v8836;

    // 0x142ad2598: mov rsi, rbx
    rsi = v8686;

    // 0x142ad259f: mov rcx, r14
    rcx = v8675;

    // 0x142ad25ad: mov rsi, rdx
    rsi = v8876;

    // 0x142ad25c1: or r10, rsi
    r10 = v8880;

    // 0x142ad25c9: mov rsi, rbx
    rsi = v8686;

    // 0x142ad25d0: mov rdi, r14
    rdi = v8675;

    // 0x142ad260d: or r10, rcx
    r10 = v9016;

    // 0x142ad2625: mov rcx, rdx
    rcx = v9058;

    // 0x142ad2639: or r10, rcx
    r10 = v9062;

    // 0x142ad263c: mov r9, r11
    r9 = v8143;

    // 0x142ad2669: mov r11, r14
    r11 = v9134;

    // 0x142ad26a0: or r10, rdi
    r10 = v9237;

    // 0x142ad26b3: mov rsi, rdx
    rsi = v9261;

    // 0x142ad26c7: or r10, rsi
    r10 = v9276;

    // 0x142ad26da: mov rdx, r13
    rdx = v9141;

    // 0x142ad2704: or r10, rcx
    r10 = v9396;

    // 0x142ad2711: mov r11, r10
    r11 = v9403;

    // 0x142ad2714: xor r11, rsi
    r11 = v9410;

    // 0x142ad271b: mov rcx, r11
    rcx = v9421;

    // 0x142ad2722: mov r9, r11
    r9 = v9421;

    // 0x142ad2739: mov rbx, r10
    rbx = v9403;

    // 0x142ad273c: xor rbx, r11
    rbx = v9457;

    // 0x142ad2743: mov rcx, rbx
    rcx = v9468;

    // 0x142ad274a: mov r14, rbx
    r14 = v9468;

    // 0x142ad2788: mov rcx, r14
    rcx = v9551;

    // 0x142ad278b: mov r13, qword ptr [rbp - 0xf8]
    r13 = v5285;

    // 0x142ad2792: sub rcx, r13
    rcx = t54;

    // 0x142ad279f: add rsi, rcx
    rsi = t55;

    // 0x142ad27ac: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4923;

    // 0x142ad27b0: mov r11, rdx
    r11 = v9594;

    // 0x142ad27b3: xor r11, r8
    r11 = v9592;

    // 0x142ad27ba: mov rcx, r11
    rcx = v9605;

    // 0x142ad27c1: mov rbx, r11
    rbx = v9605;

    // 0x142ad27d2: mov r15, qword ptr [rbp - 0x28]
    r15 = v5058;

    // 0x142ad280e: mov r11, rdx
    r11 = v9594;

    // 0x142ad2811: xor r11, r8
    r11 = v9702;

    // 0x142ad2818: mov rcx, r11
    rcx = v9713;

    // 0x142ad281f: mov rbx, r11
    rbx = v9713;

    // 0x142ad2868: xor rdx, r8
    rdx = v9808;

    // 0x142ad286f: mov rcx, rdx
    rcx = v9817;

    // 0x142ad2876: mov r11, rdx
    r11 = v9817;

    // 0x142ad28c2: mov r11, r12
    r11 = v6319;

    // 0x142ad28c5: xor r11, r8
    r11 = v9919;

    // 0x142ad28cc: mov rcx, r11
    rcx = v9930;

    // 0x142ad28d3: mov r14, r11
    r14 = v9930;

    // 0x142ad28ea: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v6426;

    // 0x142ad2926: mov r11, r12
    r11 = v6319;

    // 0x142ad2929: xor r11, r8
    r11 = v10036;

    // 0x142ad2930: mov rcx, r11
    rcx = v10047;

    // 0x142ad2937: mov r14, r11
    r14 = v10047;

    // 0x142ad2983: xor r12, r8
    r12 = v10149;

    // 0x142ad298a: mov rcx, r12
    rcx = v10158;

    // 0x142ad2991: mov r11, r12
    r11 = v10158;

    // 0x142ad2998: shr r11, cl
    r11 = v10173;

    // 0x142ad29dd: mov r11, r10
    r11 = v9403;

    // 0x142ad29e0: xor r11, r8
    r11 = v10262;

    // 0x142ad29e7: mov rcx, r11
    rcx = v10273;

    // 0x142ad29ee: mov rbx, r11
    rbx = v10273;

    // 0x142ad2a37: mov r11, rax
    r11 = v7902;

    // 0x142ad2a3a: xor r11, r8
    r11 = v10368;

    // 0x142ad2a41: mov rcx, r11
    rcx = v10379;

    // 0x142ad2a48: mov rbx, r11
    rbx = v10379;

    // 0x142ad2a59: mov r12, qword ptr [rbp - 0x158]
    r12 = v7996;

    // 0x142ad2a98: mov r11, r10
    r11 = v9403;

    // 0x142ad2a9b: xor r11, r8
    r11 = v10476;

    // 0x142ad2aa2: mov rcx, r11
    rcx = v10487;

    // 0x142ad2aa9: mov r14, r11
    r14 = v10487;

    // 0x142ad2ae4: xor r10, r8
    r10 = v10573;

    // 0x142ad2aeb: mov rcx, r10
    rcx = v10582;

    // 0x142ad2af2: mov r11, r10
    r11 = v10582;

    // 0x142ad2af9: shr r11, cl
    r11 = v10597;

    // 0x142ad2b32: mov r9, rax
    r9 = v7902;

    // 0x142ad2b35: xor r9, r8
    r9 = v10668;

    // 0x142ad2b3c: mov rcx, r9
    rcx = v10679;

    // 0x142ad2b43: mov r10, r9
    r10 = v10679;

    // 0x142ad2b8a: xor rax, r8
    rax = v10774;

    // 0x142ad2b91: mov rcx, rax
    rcx = v10783;

    // 0x142ad2b98: mov r9, rax
    r9 = v10783;

    // 0x142ad2beb: mov r9, rax
    r9 = v10920;

    // 0x142ad2bff: mov r14, qword ptr [rbp - 0x68]
    r14 = v3891;

    // 0x142ad2c03: mov rdx, r14
    rdx = v10942;

    // 0x142ad2c06: xor rdx, rax
    rdx = t56;

    // 0x142ad2c09: imul rdx, rax
    rdx = t57;

    // 0x142ad2c0d: mov rcx, rdx
    rcx = v10953;

    // 0x142ad2c10: shr rcx, 0x3c
    rcx = t58;

    // 0x142ad2c14: mov r8, rdx
    r8 = v10953;

    // 0x142ad2c17: shr r8, 0x20
    r8 = t59;

    // 0x142ad2c1b: shr r8, cl
    r8 = t60;

    // 0x142ad2c1e: imul rsi, r9
    rsi = v9584;

    // 0x142ad2c22: add rsi, r13
    rsi = t61;

    // 0x142ad2c25: xor r8, rdx
    r8 = t62;

    // 0x142ad2c28: imul r8, rax
    r8 = t63;

    // 0x142ad2c36: mov r9, r14
    r9 = v10942;

    // 0x142ad2c39: xor r9, rax
    r9 = t64;

    // 0x142ad2c3c: imul r9, rax
    r9 = t65;

    // 0x142ad2c40: mov rcx, r9
    rcx = v11016;

    // 0x142ad2c43: shr rcx, 0x3c
    rcx = t66;

    // 0x142ad2c47: mov rdx, r9
    rdx = v11016;

    // 0x142ad2c4a: shr rdx, 0x20
    rdx = t67;

    // 0x142ad2c4e: shr rdx, cl
    rdx = t68;

    // 0x142ad2c51: xor rdx, r9
    rdx = t69;

    // 0x142ad2c54: imul rdx, rax
    rdx = t70;

    // 0x142ad2c58: mov r12, qword ptr [rbp - 0x88]
    r12 = v2833;

    // 0x142ad2c62: mov r11, qword ptr [rbp - 0x118]
    r11 = v2902;

    // 0x142ad2c7d: sub rax, rsi
    rax = t71;

    // 0x142ad2c80: imul rax, rcx
    rax = v11082;

    // 0x142ad2c84: xor r8, rdx
    r8 = t72;

    // 0x142ad2c96: sete dil
    rdi = t73;

    // 0x142ad2caa: mov r9, r14
    r9 = v10942;

    // 0x142ad2cad: xor r9, r8
    r9 = t74;

    // 0x142ad2cb0: imul r9, r8
    r9 = t75;

    // 0x142ad2cb4: mov rcx, r9
    rcx = v11138;

    // 0x142ad2cb7: shr rcx, 0x3c
    rcx = t76;

    // 0x142ad2cbb: mov r10, r9
    r10 = v11138;

    // 0x142ad2cbe: shr r10, 0x20
    r10 = t77;

    // 0x142ad2cc2: shr r10, cl
    r10 = t78;

    // 0x142ad2cc5: xor r10, r9
    r10 = t79;

    // 0x142ad2cc8: imul r10, r8
    r10 = t80;

    // 0x142ad2ccc: xor r10, rdx
    r10 = t81;

    // 0x142ad2cde: sete bl
    rbx = t82;

    // 0x142ad2cf1: mov r9, r14
    r9 = v10942;

    // 0x142ad2cf4: xor r9, r8
    r9 = t83;

    // 0x142ad2cf7: imul r9, r8
    r9 = t84;

    // 0x142ad2cfb: mov rcx, r9
    rcx = v11222;

    // 0x142ad2cfe: shr rcx, 0x3c
    rcx = t85;

    // 0x142ad2d02: mov r10, r9
    r10 = v11222;

    // 0x142ad2d05: shr r10, 0x20
    r10 = t86;

    // 0x142ad2d09: shr r10, cl
    r10 = t87;

    // 0x142ad2d0c: xor r10, r9
    r10 = t88;

    // 0x142ad2d0f: imul r10, r8
    r10 = t89;

    // 0x142ad2d13: xor r10, rdx
    r10 = t90;

    // 0x142ad2d28: sete cl
    rcx = t91;

    // 0x142ad2d2e: and bl, dil
    rbx = t92;

    // 0x142ad2d31: mov rdi, r11
    rdi = v11060;

    // 0x142ad2d34: and ecx, edi
    rcx = t93;

    // 0x142ad2d36: mov r9, rcx
    r9 = v11300;

    // 0x142ad2d43: mov r10, r14
    r10 = v10942;

    // 0x142ad2d46: xor r10, r8
    r10 = t94;

    // 0x142ad2d49: imul r10, r8
    r10 = t95;

    // 0x142ad2d4d: mov rcx, r10
    rcx = v11320;

    // 0x142ad2d50: shr rcx, 0x3c
    rcx = t96;

    // 0x142ad2d54: mov r11, r10
    r11 = v11320;

    // 0x142ad2d57: mov r14, r10
    r14 = v11320;

    // 0x142ad2d5a: shr r11, 0x20
    r11 = t97;

    // 0x142ad2d5e: shr r11, cl
    r11 = t98;

    // 0x142ad2d61: movzx ecx, bl
    rcx = t99;

    // 0x142ad2d64: and r9d, ecx
    r9 = t100;

    // 0x142ad2d67: mov r10, r9
    r10 = v11356;

    // 0x142ad2d6a: xor r11, r14
    r11 = t101;

    // 0x142ad2d6d: imul r11, r8
    r11 = t102;

    // 0x142ad2d71: xor r11, rdx
    r11 = t103;

    // 0x142ad2d7b: mov rcx, r11
    rcx = v11376;

    // 0x142ad2d7e: sub rcx, rsi
    rcx = t104;

    // 0x142ad2d81: sub rcx, rax
    rcx = t105;

    // 0x142ad2d8e: add rdx, rcx
    rdx = t106;

    // 0x142ad2dac: mov rbx, r8
    rbx = v11442;

    // 0x142ad2db9: mov r9, qword ptr [rbp - 0x208]
    r9 = v2917;

    // 0x142ad2dc7: mov rcx, r9
    rcx = v11462;

    // 0x142ad2dce: mov r11, r9
    r11 = v11462;

    // 0x142ad2ded: imul rdx, r10
    rdx = t107;

    // 0x142ad2df1: mov r15, r10
    r15 = v11363;

    // 0x142ad2dfb: mov rcx, r11
    rcx = v11502;

    // 0x142ad2dfe: sub rcx, rsi
    rcx = t108;

    // 0x142ad2e01: sub rcx, rax
    rcx = t109;

    // 0x142ad2e04: sub rcx, rdx
    rcx = t110;

    // 0x142ad2e11: add r8, rcx
    r8 = t111;

    // 0x142ad2e18: mov rdi, rbx
    rdi = v11449;

    // 0x142ad2e1f: lea r9, [rax + rdx]
    r9 = t112;

    // 0x142ad2e23: lea rcx, [r9 + rsi]
    rcx = t113;

    // 0x142ad2e27: add rcx, r8
    rcx = v11592;

    // 0x142ad2e34: sub r10, rcx
    r10 = t114;

    // 0x142ad2e41: mov rbx, qword ptr [rbp - 0x120]
    rbx = v3366;

    // 0x142ad2e48: xor rbx, r11
    rbx = v11612;

    // 0x142ad2e4f: mov rcx, rbx
    rcx = v11623;

    // 0x142ad2e56: mov r14, rbx
    r14 = v11623;

    // 0x142ad2e6e: sub r14, rsi
    r14 = t115;

    // 0x142ad2e71: sub r14, rax
    r14 = t116;

    // 0x142ad2e74: sub r14, rdx
    r14 = t117;

    // 0x142ad2e77: imul r10, qword ptr [rbp - 0x210]
    r10 = v11604;

    // 0x142ad2e7f: sub r14, r8
    r14 = v11686;

    // 0x142ad2e82: sub r14, r10
    r14 = t118;

    // 0x142ad2e8f: add rax, r14
    rax = t119;

    // 0x142ad2e92: add rsi, qword ptr [rbp - 0x200]
    rsi = t120;

    // 0x142ad2e99: add rsi, r9
    rsi = t121;

    // 0x142ad2e9c: add rsi, r8
    rsi = v11732;

    // 0x142ad2e9f: add rsi, r10
    rsi = t122;

    // 0x142ad2eac: add rcx, rsi
    rcx = t123;

    // 0x142ad2eb7: add rcx, rax
    rcx = v11758;

    // 0x142ad2ecb: mov rdx, r12
    rdx = v11056;

    // 0x142ad2ee2: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2861;

    // 0x142ad2ee8: mov r8, qword ptr [rbp - 0x270]
    r8 = v3919;

    // 0x142ad2eef: xor rax, r8
    rax = t124;

    // 0x142ad2ef2: mov r9, qword ptr [rbp - 0x280]
    r9 = v3850;

    // 0x142ad2ef9: sub r9, rax
    r9 = t125;

    // 0x142ad2f02: or rcx, r15
    rcx = v11524;

    // 0x142ad2f05: or rcx, rdi
    rcx = v11851;

    // 0x142ad2f08: imul rcx, r9
    rcx = t126;

    // 0x142ad2f19: mov rdi, r12
    rdi = v11056;

    // 0x142ad2f29: xor rsi, r8
    rsi = t127;

    // 0x142ad2f2c: mov rdx, rsi
    rdx = v11890;

    // 0x142ad2f2f: sub rdx, rax
    rdx = t128;

    // 0x142ad2f32: add rax, rcx
    rax = t129;

    // 0x142ad2f35: sub rdx, rcx
    rdx = t130;

    // 0x142ad2f38: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3749;

    // 0x142ad2f3c: imul rdx, rcx
    rdx = v11915;

    // 0x142ad2f40: add rdx, rax
    rdx = t131;

    // 0x142ad2f4a: mov rax, qword ptr [rbp - 0x128]
    rax = v3917;

    // 0x142ad2f51: mov rdx, qword ptr [rbp - 0x298]
    rdx = v3863;

    // 0x142ad2f58: sub rax, rdx
    rax = t132;

    // 0x142ad2f5b: imul rax, rcx
    rax = v11952;

    // 0x142ad2f5f: add rax, rdx
    rax = t133;

    // 0x142ad2f69: mov rax, qword ptr [rbp - 0x138]
    rax = v3876;

    // 0x142ad2f70: sub rsi, rax
    rsi = t134;

    // 0x142ad2f73: imul rsi, rcx
    rsi = v11985;

    // 0x142ad2f77: add rsi, rax
    rsi = t135;

    // 0x142ad2f8b: add rax, qword ptr [rbp - 0x130]
    rax = t136;

    // 0x142ad2f96: mov rdx, qword ptr [rbp - 0x288]
    rdx = v3889;

    // 0x142ad2f9d: sub rax, rdx
    rax = t137;

    // 0x142ad2fa0: imul rax, rcx
    rax = v12039;

    // 0x142ad2fa4: add rax, rdx
    rax = t138;

    // 0x142ad2fae: mov rcx, qword ptr [rbp - 0x248]
    rcx = v5882;

    // 0x142ad2fb8: mov rax, qword ptr [rbp - 0x80]
    rax = v4741;

    // 0x142ad2fc7: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v6010;

    // 0x142ad2fed: mov r8, rax
    r8 = v12124;

    // 0x142ad2ff0: xor r8, rsi
    r8 = v12131;

    // 0x142ad2ff7: mov rcx, r8
    rcx = v12142;

    // 0x142ad2ffe: mov rdx, r8
    rdx = v12142;

    // 0x142ad3012: mov r10, rax
    r10 = v12124;

    // 0x142ad3015: xor r10, r9
    r10 = v12171;

    // 0x142ad301c: mov rcx, r10
    rcx = v12182;

    // 0x142ad3023: mov r11, r10
    r11 = v12182;

    // 0x142ad3055: mov r9, rax
    r9 = v12124;

    // 0x142ad3058: xor r9, rsi
    r9 = v12249;

    // 0x142ad305f: mov rcx, r9
    rcx = v12260;

    // 0x142ad3066: mov r10, r9
    r10 = v12260;

    // 0x142ad3087: or rsi, r8
    rsi = v12242;

    // 0x142ad3094: xor rax, r8
    rax = v12323;

    // 0x142ad309b: mov rcx, rax
    rcx = v12332;

    // 0x142ad30a2: mov r9, rax
    r9 = v12332;

    // 0x142ad30c9: or rcx, rsi
    rcx = v12316;

    // 0x142ad30cf: mov rcx, qword ptr [rbp - 0x220]
    rcx = v9261;

    // 0x142ad30d9: mov rdx, qword ptr [rbp - 0x100]
    rdx = v7413;

    // 0x142ad30e5: mov rcx, qword ptr [rbp - 0x98]
    rcx = v9383;

    // 0x142ad310d: mov rsi, rdx
    rsi = v12466;

    // 0x142ad3110: xor rsi, r8
    rsi = v12473;

    // 0x142ad3117: mov rcx, rsi
    rcx = v12484;

    // 0x142ad311e: mov rdi, rsi
    rdi = v12484;

    // 0x142ad3135: mov r10, rdx
    r10 = v12466;

    // 0x142ad3138: xor r10, r9
    r10 = v12520;

    // 0x142ad313f: mov rcx, r10
    rcx = v12531;

    // 0x142ad3146: mov rsi, r10
    rsi = v12531;

    // 0x142ad3168: mov r9, rdx
    r9 = v12466;

    // 0x142ad316b: xor r9, r8
    r9 = v12582;

    // 0x142ad3172: mov rcx, r9
    rcx = v12593;

    // 0x142ad3179: mov r10, r9
    r10 = v12593;

    // 0x142ad31a7: or rdi, rcx
    rdi = v12624;

    // 0x142ad31b4: xor rdx, r8
    rdx = v12665;

    // 0x142ad31bb: mov rcx, rdx
    rcx = v12674;

    // 0x142ad31c2: mov r9, rdx
    r9 = v12674;

    // 0x142ad31e3: or rcx, rdi
    rcx = v12658;

    // 0x142ad31e9: mov rsi, qword ptr [rbp - 0x1d0]
    rsi = v5199;

    // 0x142ad321b: mov r9, rsi
    r9 = v12773;

    // 0x142ad321e: xor r9, rdi
    r9 = v12782;

    // 0x142ad3225: mov rcx, r9
    rcx = v12793;

    // 0x142ad322c: mov r8, r9
    r8 = v12793;

    // 0x142ad3247: mov r10, rsi
    r10 = v12773;

    // 0x142ad324a: xor r10, r9
    r10 = v12833;

    // 0x142ad3251: mov rcx, r10
    rcx = v12844;

    // 0x142ad3258: mov rdi, r10
    rdi = v12844;

    // 0x142ad3276: mov r11, rsi
    r11 = v12773;

    // 0x142ad3279: xor r11, r10
    r11 = v12891;

    // 0x142ad3280: mov rcx, r11
    rcx = v12902;

    // 0x142ad3287: mov r9, r11
    r9 = v12902;

    // 0x142ad32b2: xor rsi, r8
    rsi = v12958;

    // 0x142ad32b9: mov rcx, rsi
    rcx = v12967;

    // 0x142ad32c0: mov r10, rsi
    r10 = v12967;

    // 0x142ad32d7: or rcx, r14
    rcx = v12933;

    // 0x142ad32f5: or rsi, rcx
    rsi = v13005;

    // 0x142ad3304: mov rsi, qword ptr [rbp - 0x1d8]
    rsi = v5099;

    // 0x142ad3328: mov r10, rsi
    r10 = v13111;

    // 0x142ad332b: xor r10, r9
    r10 = v13118;

    // 0x142ad3332: mov rcx, r10
    rcx = v13129;

    // 0x142ad3339: mov r8, r10
    r8 = v13129;

    // 0x142ad334d: mov r14, rsi
    r14 = v13111;

    // 0x142ad3350: xor r14, r11
    r14 = v13158;

    // 0x142ad3357: mov rcx, r14
    rcx = v13169;

    // 0x142ad335e: mov rdi, r14
    rdi = v13169;

    // 0x142ad3390: mov r10, rsi
    r10 = v13111;

    // 0x142ad3393: xor r10, r8
    r10 = v13236;

    // 0x142ad339a: mov rcx, r10
    rcx = v13247;

    // 0x142ad33a1: mov r11, r10
    r11 = v13247;

    // 0x142ad33c2: or r8, r9
    r8 = v13229;

    // 0x142ad33cf: xor rsi, r9
    rsi = v13310;

    // 0x142ad33d6: mov rcx, rsi
    rcx = v13319;

    // 0x142ad33dd: mov r10, rsi
    r10 = v13319;

    // 0x142ad3403: or rcx, r8
    rcx = v13303;

    // 0x142ad340a: mov r12, qword ptr [rbp - 0x240]
    r12 = v7756;

    // 0x142ad341c: mov rcx, qword ptr [rbp - 0x40]
    rcx = v7873;

    // 0x142ad343c: mov r9, r12
    r9 = v13440;

    // 0x142ad343f: xor r9, r8
    r9 = v13447;

    // 0x142ad3446: mov rcx, r9
    rcx = v13458;

    // 0x142ad344d: mov rdx, r9
    rdx = v13458;

    // 0x142ad3461: mov r11, r12
    r11 = v13440;

    // 0x142ad3464: xor r11, r10
    r11 = v13487;

    // 0x142ad346b: mov rcx, r11
    rcx = v13498;

    // 0x142ad3472: mov rsi, r11
    rsi = v13498;

    // 0x142ad34a4: mov r8, r12
    r8 = v13440;

    // 0x142ad34a7: xor r8, rdx
    r8 = v13565;

    // 0x142ad34ae: mov rcx, r8
    rcx = v13576;

    // 0x142ad34b5: mov r10, r8
    r10 = v13576;

    // 0x142ad34d6: or r8, r9
    r8 = v13558;

    // 0x142ad34e3: xor r12, rdx
    r12 = v13639;

    // 0x142ad34ea: mov rcx, r12
    rcx = v13648;

    // 0x142ad34f1: mov r9, r12
    r9 = v13648;

    // 0x142ad3519: or rcx, r8
    rcx = v13632;

    // 0x142ad3520: mov r12, qword ptr [rbp - 0x260]
    r12 = v7037;

    // 0x142ad354b: mov r9, r12
    r9 = v13767;

    // 0x142ad354e: xor r9, r8
    r9 = v13774;

    // 0x142ad3555: mov rcx, r9
    rcx = v13785;

    // 0x142ad355c: mov r10, r9
    r10 = v13785;

    // 0x142ad3577: mov r11, r12
    r11 = v13767;

    // 0x142ad357a: xor r11, r9
    r11 = v13825;

    // 0x142ad3581: mov rcx, r11
    rcx = v13836;

    // 0x142ad3588: mov r8, r11
    r8 = v13836;

    // 0x142ad35b3: mov r11, r12
    r11 = v13767;

    // 0x142ad35b6: xor r11, r10
    r11 = v13892;

    // 0x142ad35bd: mov rcx, r11
    rcx = v13903;

    // 0x142ad35c4: mov rbx, r11
    rbx = v13903;

    // 0x142ad35ef: xor r12, r11
    r12 = v13959;

    // 0x142ad35f6: mov rcx, r12
    rcx = v13968;

    // 0x142ad35fd: mov rbx, r12
    rbx = v13968;

    // 0x142ad3607: or r10, r9
    r10 = v13885;

    // 0x142ad3628: or rcx, r10
    rcx = v13997;

    // 0x142ad362e: mov rcx, qword ptr [rbp - 0x268]
    rcx = v7203;

    // 0x142ad3638: mov rdi, qword ptr [rbp - 0x1e0]
    rdi = v5313;

    // 0x142ad3644: mov rcx, qword ptr [rbp - 0x50]
    rcx = v7318;

    // 0x142ad3663: mov r8, rdi
    r8 = v14102;

    // 0x142ad3666: xor r8, r10
    r8 = v14111;

    // 0x142ad366d: mov rcx, r8
    rcx = v14122;

    // 0x142ad3674: mov r9, r8
    r9 = v14122;

    // 0x142ad368b: mov r14, rdi
    r14 = v14102;

    // 0x142ad368e: xor r14, r11
    r14 = v14158;

    // 0x142ad3695: mov rcx, r14
    rcx = v14169;

    // 0x142ad369c: mov r8, r14
    r8 = v14169;

    // 0x142ad36be: mov r11, rdi
    r11 = v14102;

    // 0x142ad36c1: xor r11, r10
    r11 = v14220;

    // 0x142ad36c8: mov rcx, r11
    rcx = v14231;

    // 0x142ad36cf: mov r14, r11
    r14 = v14231;

    // 0x142ad36fd: or r9, rcx
    r9 = v14262;

    // 0x142ad370a: xor rdi, r10
    rdi = v14303;

    // 0x142ad3711: mov rcx, rdi
    rcx = v14312;

    // 0x142ad3718: mov r11, rdi
    r11 = v14312;

    // 0x142ad373f: or rcx, r9
    rcx = v14296;

    // 0x142ad374d: mov rdi, qword ptr [rbp - 0x1e8]
    rdi = v5393;

    // 0x142ad3775: mov r10, rdi
    r10 = v14433;

    // 0x142ad3778: xor r10, r8
    r10 = v14442;

    // 0x142ad377f: mov rcx, r10
    rcx = v14453;

    // 0x142ad3786: mov r9, r10
    r9 = v14453;

    // 0x142ad37a1: mov r11, rdi
    r11 = v14433;

    // 0x142ad37a4: xor r11, r10
    r11 = v14493;

    // 0x142ad37ab: mov rcx, r11
    rcx = v14504;

    // 0x142ad37b2: mov r8, r11
    r8 = v14504;

    // 0x142ad37d0: mov r11, rdi
    r11 = v14433;

    // 0x142ad37d3: xor r11, r15
    r11 = v14551;

    // 0x142ad37da: mov rcx, r11
    rcx = v14562;

    // 0x142ad37e1: mov r10, r11
    r10 = v14562;

    // 0x142ad380c: xor rdi, r9
    rdi = v14618;

    // 0x142ad3813: mov rcx, rdi
    rcx = v14627;

    // 0x142ad381a: mov r11, rdi
    r11 = v14627;

    // 0x142ad3831: or rcx, r14
    rcx = v14593;

    // 0x142ad384f: or rdi, rcx
    rdi = v14665;

    // 0x142ad3885: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v11363;

    // 0x142ad388c: or rsi, qword ptr [rbp - 0xe8]
    rsi = t139;

    // 0x142ad3893: or rsi, qword ptr [rbp - 0xd8]
    rsi = v14768;

    // 0x142ad389a: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v9784;

    // 0x142ad38a1: or rdi, qword ptr [rbp - 0xc0]
    rdi = v9895;

    // 0x142ad38a8: or rdi, rsi
    rdi = v14775;

    // 0x142ad38ab: or rdi, qword ptr [rbp - 0x18]
    rdi = v14791;

    // 0x142ad38af: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v10125;

    // 0x142ad38b6: or rsi, qword ptr [rbp - 0xb0]
    rsi = v10222;

    // 0x142ad38bd: or rsi, rdi
    rsi = v14798;

    // 0x142ad38c0: mov r9, qword ptr [rbp - 0x28]
    r9 = v10750;

    // 0x142ad38c4: or r9, qword ptr [rbp - 0x230]
    r9 = v10854;

    // 0x142ad38cf: mov r8, qword ptr [rbp - 0x30]
    r8 = v10558;

    // 0x142ad38d3: or r8, qword ptr [rbp - 0x238]
    r8 = v10344;

    // 0x142ad38de: mov rdi, qword ptr [rbp - 0x120]
    rdi = v3366;

    // 0x142ad38e5: add rdi, rcx
    rdi = v14762;

    // 0x142ad38e8: or rsi, qword ptr [rbp - 0xa8]
    rsi = v14814;

    // 0x142ad38ef: or rsi, r9
    rsi = v14871;

    // 0x142ad38f2: or rsi, qword ptr [rbp - 0xa0]
    rsi = v14878;

    // 0x142ad38f9: or rsi, r8
    rsi = v14885;

    // 0x142ad38fc: imul rsi, rdi
    rsi = t140;

    // 0x142ad3900: add rax, rsi
    rax = t141;

    // 0x142ad390a: sub rcx, rsi
    rcx = t142;

    // 0x142ad390d: sub rdi, rsi
    rdi = t143;

    // 0x142ad3915: add rax, rcx
    rax = v14903;

    // 0x142ad3918: mov rsi, rdi
    rsi = v14927;

    // 0x142ad391b: sub rsi, rcx
    rsi = v14947;

    // 0x142ad391e: imul rsi, qword ptr [rbp - 0x78]
    rsi = v14949;

    // 0x142ad3923: add rsi, rax
    rsi = t144;

    // 0x142ad392d: mov r10, qword ptr [rbp - 0x2a0]
    r10 = v6623;

    // 0x142ad3934: mov rsi, r10
    rsi = v14980;

    // 0x142ad3937: xor rsi, rdx
    rsi = v13639;

    // 0x142ad393e: mov rcx, rsi
    rcx = v14991;

    // 0x142ad3945: mov rax, rsi
    rax = v14991;

    // 0x142ad395c: mov r8, r10
    r8 = v14980;

    // 0x142ad395f: xor r8, rdi
    r8 = v15027;

    // 0x142ad3966: mov rcx, r8
    rcx = v15038;

    // 0x142ad396d: mov rsi, r8
    rsi = v15038;

    // 0x142ad3985: mov rdi, r10
    rdi = v14980;

    // 0x142ad3992: xor rdi, r9
    rdi = v15091;

    // 0x142ad3999: mov rcx, rdi
    rcx = v15100;

    // 0x142ad39a0: mov rdx, rdi
    rdx = v15100;

    // 0x142ad39cb: mov rdi, r10
    rdi = v14980;

    // 0x142ad39ce: xor rdi, rsi
    rdi = v15156;

    // 0x142ad39d5: mov rcx, rdi
    rcx = v15167;

    // 0x142ad39d8: mov r9, rdi
    r9 = v15167;

    // 0x142ad39f3: or rcx, r8
    rcx = v15131;

    // 0x142ad3a0d: or rax, rcx
    rax = v15205;

    // 0x142ad3a13: mov rcx, qword ptr [rbp - 0x250]
    rcx = v9224;

    // 0x142ad3a30: mov r8, rdx
    r8 = v15265;

    // 0x142ad3a33: xor r8, rsi
    r8 = v15267;

    // 0x142ad3a3a: mov rcx, r8
    rcx = v15278;

    // 0x142ad3a41: mov rdi, r8
    rdi = v15278;

    // 0x142ad3a5c: mov r9, rdx
    r9 = v15265;

    // 0x142ad3a5f: xor r9, r8
    r9 = v15318;

    // 0x142ad3a66: mov rcx, r9
    rcx = v15329;

    // 0x142ad3a6d: mov rsi, r9
    rsi = v15329;

    // 0x142ad3a8b: mov r10, rdx
    r10 = v15265;

    // 0x142ad3a8e: xor r10, r9
    r10 = v15376;

    // 0x142ad3a95: mov rcx, r10
    rcx = v15387;

    // 0x142ad3a9c: mov r8, r10
    r8 = v15387;

    // 0x142ad3ac7: xor rdx, rdi
    rdx = v15443;

    // 0x142ad3ace: mov rcx, rdx
    rcx = v15452;

    // 0x142ad3ad5: mov r9, rdx
    r9 = v15452;

    // 0x142ad3adc: shr r9, cl
    r9 = v15467;

    // 0x142ad3aec: or rcx, r11
    rcx = v15418;

    // 0x142ad3b0a: or rdx, rcx
    rdx = v15490;

    // 0x142ad3b11: mov rcx, qword ptr [rbp - 0x278]
    rcx = v8823;

    // 0x142ad3b31: mov r10, rdx
    r10 = v15572;

    // 0x142ad3b34: xor r10, r9
    r10 = v15574;

    // 0x142ad3b3b: mov rcx, r10
    rcx = v15585;

    // 0x142ad3b42: mov r8, r10
    r8 = v15585;

    // 0x142ad3b62: mov r9, rdx
    r9 = v15572;

    // 0x142ad3b65: xor r9, rsi
    r9 = v15635;

    // 0x142ad3b6c: mov rcx, r9
    rcx = v15646;

    // 0x142ad3b73: mov rax, r9
    rax = v15646;

    // 0x142ad3b9e: mov r9, rdx
    r9 = v15572;

    // 0x142ad3ba1: xor r9, r8
    r9 = v15702;

    // 0x142ad3ba8: mov rcx, r9
    rcx = v15713;

    // 0x142ad3baf: mov r10, r9
    r10 = v15713;

    // 0x142ad3bda: xor rdx, r9
    rdx = v15769;

    // 0x142ad3be1: mov rcx, rdx
    rcx = v15778;

    // 0x142ad3be8: mov r10, rdx
    r10 = v15778;

    // 0x142ad3bf2: or r8, rsi
    r8 = v15695;

    // 0x142ad3c0e: or rax, r8
    rax = v15807;

    // 0x142ad3c1c: mov rax, qword ptr [rbp - 0x2c8]
    rax = v5587;

    // 0x142ad3c39: mov rdx, rax
    rdx = v15896;

    // 0x142ad3c3c: xor rdx, r8
    rdx = v15898;

    // 0x142ad3c43: mov rcx, rdx
    rcx = v15909;

    // 0x142ad3c4a: mov rsi, rdx
    rsi = v15909;

    // 0x142ad3c61: mov r10, rax
    r10 = v15896;

    // 0x142ad3c64: xor r10, r9
    r10 = v15945;

    // 0x142ad3c6b: mov rcx, r10
    rcx = v15956;

    // 0x142ad3c72: mov rdx, r10
    rdx = v15956;

    // 0x142ad3c94: mov r9, rax
    r9 = v15896;

    // 0x142ad3c97: xor r9, r8
    r9 = v16007;

    // 0x142ad3c9e: mov rcx, r9
    rcx = v16018;

    // 0x142ad3ca5: mov r10, r9
    r10 = v16018;

    // 0x142ad3cd3: or r8, rcx
    r8 = v16049;

    // 0x142ad3ce0: xor rax, rsi
    rax = v16090;

    // 0x142ad3ce7: mov rcx, rax
    rcx = v16099;

    // 0x142ad3cee: mov r9, rax
    r9 = v16099;

    // 0x142ad3d11: or rax, r8
    rax = v16083;

    // 0x142ad3d18: mov rax, qword ptr [rbp - 0x2b8]
    rax = v6290;

    // 0x142ad3d3f: mov r9, rax
    r9 = v16204;

    // 0x142ad3d42: xor r9, r8
    r9 = v16206;

    // 0x142ad3d49: mov rcx, r9
    rcx = v16217;

    // 0x142ad3d50: mov rdx, r9
    rdx = v16217;

    // 0x142ad3d57: shr rdx, cl
    rdx = v16232;

    // 0x142ad3d6d: mov rsi, rax
    rsi = v16204;

    // 0x142ad3d70: xor rsi, r9
    rsi = v16265;

    // 0x142ad3d77: mov rcx, rsi
    rcx = v16276;

    // 0x142ad3d7e: mov r8, rsi
    r8 = v16276;

    // 0x142ad3da9: mov r9, rax
    r9 = v16204;

    // 0x142ad3dac: xor r9, r8
    r9 = v16332;

    // 0x142ad3db3: mov rcx, r9
    rcx = v16343;

    // 0x142ad3dba: mov r10, r9
    r10 = v16343;

    // 0x142ad3de5: xor rax, r9
    rax = v16399;

    // 0x142ad3dec: mov rcx, rax
    rcx = v16408;

    // 0x142ad3df3: mov r10, rax
    r10 = v16408;

    // 0x142ad3dfd: or r8, rsi
    r8 = v16325;

    // 0x142ad3e19: or rax, r8
    rax = v16437;

    // 0x142ad3e28: mov rax, qword ptr [rbp - 0x2d8]
    rax = v5836;

    // 0x142ad3e45: mov r8, rax
    r8 = v16526;

    // 0x142ad3e48: xor r8, rsi
    r8 = v16528;

    // 0x142ad3e4f: mov rcx, r8
    rcx = v16539;

    // 0x142ad3e56: mov rdx, r8
    rdx = v16539;

    // 0x142ad3e6d: mov r10, rax
    r10 = v16526;

    // 0x142ad3e70: xor r10, r9
    r10 = v16575;

    // 0x142ad3e77: mov rcx, r10
    rcx = v16586;

    // 0x142ad3e7e: mov r8, r10
    r8 = v16586;

    // 0x142ad3ea0: mov rsi, rax
    rsi = v16526;

    // 0x142ad3ea3: xor rsi, r10
    rsi = v16637;

    // 0x142ad3eaa: mov rcx, rsi
    rcx = v16648;

    // 0x142ad3eb1: mov r9, rsi
    r9 = v16648;

    // 0x142ad3eb8: shr r9, cl
    r9 = v16663;

    // 0x142ad3edf: or rsi, rcx
    rsi = v16679;

    // 0x142ad3eec: xor rax, r8
    rax = v16720;

    // 0x142ad3ef3: mov rcx, rax
    rcx = v16729;

    // 0x142ad3efa: mov r9, rax
    r9 = v16729;

    // 0x142ad3f1d: or rax, rsi
    rax = v16713;

    // 0x142ad3f23: mov rax, qword ptr [rbp - 0x2a8]
    rax = v9003;

    // 0x142ad3f46: mov r9, rax
    r9 = v16833;

    // 0x142ad3f49: xor r9, r8
    r9 = v16835;

    // 0x142ad3f50: mov rcx, r9
    rcx = v16846;

    // 0x142ad3f57: mov rsi, r9
    rsi = v16846;

    // 0x142ad3f6b: and rdi, r15
    rdi = v16875;

    // 0x142ad3f82: mov r9, rax
    r9 = v16833;

    // 0x142ad3f85: xor r9, r8
    r9 = v16902;

    // 0x142ad3f8c: mov rcx, r9
    rcx = v16913;

    // 0x142ad3f93: mov rdx, r9
    rdx = v16913;

    // 0x142ad3fb1: mov r10, rax
    r10 = v16833;

    // 0x142ad3fb4: xor r10, r9
    r10 = v16960;

    // 0x142ad3fbb: mov rcx, r10
    rcx = v16971;

    // 0x142ad3fc2: mov r8, r10
    r8 = v16971;

    // 0x142ad3fed: xor rax, rsi
    rax = v17027;

    // 0x142ad3ff4: mov rcx, rax
    rcx = v17036;

    // 0x142ad3ffb: mov r9, rax
    r9 = v17036;

    // 0x142ad4012: or rcx, r11
    rcx = v17002;

    // 0x142ad402e: or rax, rcx
    rax = v17074;

    // 0x142ad404a: movabs r12, 0xffffffffffff
    r12 = 0xffffffffffff;

    // 0x142ad4054: and rdi, r12
    rdi = v17156;

    // 0x142ad4064: mov r9, rax
    r9 = v17165;

    // 0x142ad4067: xor r9, r8
    r9 = v17167;

    // 0x142ad406e: mov rcx, r9
    rcx = v17178;

    // 0x142ad4075: mov rdx, r9
    rdx = v17178;

    // 0x142ad4093: mov r8, rax
    r8 = v17165;

    // 0x142ad4096: xor r8, rsi
    r8 = v17225;

    // 0x142ad409d: mov rcx, r8
    rcx = v17236;

    // 0x142ad40a4: mov r9, r8
    r9 = v17236;

    // 0x142ad40cf: mov r9, rax
    r9 = v17165;

    // 0x142ad40d2: xor r9, r8
    r9 = v17292;

    // 0x142ad40d9: mov rcx, r9
    rcx = v17303;

    // 0x142ad40e0: mov r10, r9
    r10 = v17303;

    // 0x142ad410b: xor rax, r9
    rax = v17359;

    // 0x142ad4112: mov rcx, rax
    rcx = v17368;

    // 0x142ad4119: mov r10, rax
    r10 = v17368;

    // 0x142ad4123: or r8, rsi
    r8 = v17285;

    // 0x142ad413f: or rax, r8
    rax = v17397;

    // 0x142ad414b: movabs r14, 0xffffffffffffff
    r14 = 0xffffffffffffff;

    // 0x142ad4155: and rdi, r14
    rdi = v17462;

    // 0x142ad4158: or rdi, rcx
    rdi = 0xffffffffffffffff;

    // 0x142ad415b: mov rax, qword ptr [rbp - 0xd0]
    rax = v6010;

    // 0x142ad4175: mov r8, rax
    r8 = v17495;

    // 0x142ad4178: xor r8, rsi
    r8 = v17497;

    // 0x142ad417f: mov rcx, r8
    rcx = v17508;

    // 0x142ad4186: mov rdx, r8
    rdx = v17508;

    // 0x142ad419a: mov r10, rax
    r10 = v17495;

    // 0x142ad419d: xor r10, r9
    r10 = v17537;

    // 0x142ad41a4: mov rcx, r10
    rcx = v17548;

    // 0x142ad41ab: mov r11, r10
    r11 = v17548;

    // 0x142ad41dd: mov r9, rax
    r9 = v17495;

    // 0x142ad41e0: xor r9, rsi
    r9 = v17615;

    // 0x142ad41e7: mov rcx, r9
    rcx = v17626;

    // 0x142ad41ee: mov r10, r9
    r10 = v17626;

    // 0x142ad420f: or rsi, r8
    rsi = v17608;

    // 0x142ad421c: xor rax, r8
    rax = v17689;

    // 0x142ad4223: mov rcx, rax
    rcx = v17698;

    // 0x142ad422a: mov r9, rax
    r9 = v17698;

    // 0x142ad424e: or rax, rsi
    rax = v17682;

    // 0x142ad4255: mov rax, qword ptr [rbp - 0x98]
    rax = v9383;

    // 0x142ad426f: mov rdx, rax
    rdx = v17787;

    // 0x142ad4272: xor rdx, r8
    rdx = v17789;

    // 0x142ad4279: mov rcx, rdx
    rcx = v17800;

    // 0x142ad4280: mov rsi, rdx
    rsi = v17800;

    // 0x142ad4297: mov r10, rax
    r10 = v17787;

    // 0x142ad429a: xor r10, r9
    r10 = v17836;

    // 0x142ad42a1: mov rcx, r10
    rcx = v17847;

    // 0x142ad42a8: mov rdx, r10
    rdx = v17847;

    // 0x142ad42ca: mov r9, rax
    r9 = v17787;

    // 0x142ad42cd: xor r9, r8
    r9 = v17898;

    // 0x142ad42d4: mov rcx, r9
    rcx = v17909;

    // 0x142ad42db: mov r10, r9
    r10 = v17909;

    // 0x142ad4309: or rsi, rcx
    rsi = v17940;

    // 0x142ad4316: xor rax, r8
    rax = v17981;

    // 0x142ad431d: mov rcx, rax
    rcx = v17990;

    // 0x142ad4324: mov r9, rax
    r9 = v17990;

    // 0x142ad4348: or rax, rsi
    rax = v17974;

    // 0x142ad435f: and r13d, ecx
    r13 = 0xff;

    // 0x142ad4384: mov r8, rax
    r8 = v18119;

    // 0x142ad4387: xor r8, rsi
    r8 = v18121;

    // 0x142ad438e: mov rcx, r8
    rcx = v18132;

    // 0x142ad4395: mov rdx, r8
    rdx = v18132;

    // 0x142ad43a9: mov r11, rax
    r11 = v18119;

    // 0x142ad43ac: xor r11, r10
    r11 = v18161;

    // 0x142ad43b3: mov rcx, r11
    rcx = v18172;

    // 0x142ad43ba: mov rbx, r11
    rbx = v18172;

    // 0x142ad43ec: mov r10, rax
    r10 = v18119;

    // 0x142ad43ef: xor r10, rsi
    r10 = v18239;

    // 0x142ad43f6: mov rcx, r10
    rcx = v18250;

    // 0x142ad43fd: mov r11, r10
    r11 = v18250;

    // 0x142ad441e: or rsi, r8
    rsi = v18232;

    // 0x142ad442b: xor rax, r8
    rax = v18313;

    // 0x142ad4432: mov rcx, rax
    rcx = v18322;

    // 0x142ad4439: mov r10, rax
    r10 = v18322;

    // 0x142ad445a: or rax, rsi
    rax = v18306;

    // 0x142ad448e: mov r10, rax
    r10 = v18444;

    // 0x142ad4491: xor r10, r8
    r10 = v18446;

    // 0x142ad4498: mov rcx, r10
    rcx = v18457;

    // 0x142ad449f: mov rsi, r10
    rsi = v18457;

    // 0x142ad44b3: mov rbx, rax
    rbx = v18444;

    // 0x142ad44b6: xor rbx, r11
    rbx = v18486;

    // 0x142ad44bd: mov rcx, rbx
    rcx = v18497;

    // 0x142ad44c4: mov rdx, rbx
    rdx = v18497;

    // 0x142ad44f6: mov r10, rax
    r10 = v18444;

    // 0x142ad44f9: xor r10, rsi
    r10 = v18564;

    // 0x142ad4500: mov rcx, r10
    rcx = v18575;

    // 0x142ad4507: mov r11, r10
    r11 = v18575;

    // 0x142ad4528: or rsi, r8
    rsi = v18557;

    // 0x142ad4535: xor rax, r8
    rax = v18638;

    // 0x142ad453c: mov rcx, rax
    rcx = v18647;

    // 0x142ad4543: mov r10, rax
    r10 = v18647;

    // 0x142ad4564: or rax, rsi
    rax = v18631;

    // 0x142ad4585: mov rax, qword ptr [rbp - 0x40]
    rax = v7873;

    // 0x142ad459c: mov r8, rax
    r8 = v18769;

    // 0x142ad459f: xor r8, rsi
    r8 = v18771;

    // 0x142ad45a6: mov rcx, r8
    rcx = v18782;

    // 0x142ad45ad: mov rdx, r8
    rdx = v18782;

    // 0x142ad45c1: mov r11, rax
    r11 = v18769;

    // 0x142ad45c4: xor r11, r10
    r11 = v18811;

    // 0x142ad45cb: mov rcx, r11
    rcx = v18822;

    // 0x142ad45d2: mov rbx, r11
    rbx = v18822;

    // 0x142ad4604: mov r10, rax
    r10 = v18769;

    // 0x142ad4607: xor r10, rsi
    r10 = v18889;

    // 0x142ad460e: mov rcx, r10
    rcx = v18900;

    // 0x142ad4615: mov r11, r10
    r11 = v18900;

    // 0x142ad4636: or rsi, r8
    rsi = v18882;

    // 0x142ad4643: xor rax, r8
    rax = v18963;

    // 0x142ad464a: mov rcx, rax
    rcx = v18972;

    // 0x142ad4651: mov r10, rax
    r10 = v18972;

    // 0x142ad4672: or rax, rsi
    rax = v18956;

    // 0x142ad469f: mov rdx, rax
    rdx = v19085;

    // 0x142ad46a2: xor rdx, r8
    rdx = v19087;

    // 0x142ad46a9: mov rcx, rdx
    rcx = v19098;

    // 0x142ad46b0: mov rsi, rdx
    rsi = v19098;

    // 0x142ad46c7: mov r11, rax
    r11 = v19085;

    // 0x142ad46ca: xor r11, r10
    r11 = v19134;

    // 0x142ad46d1: mov rcx, r11
    rcx = v19145;

    // 0x142ad46d8: mov rdx, r11
    rdx = v19145;

    // 0x142ad46fa: mov r10, rax
    r10 = v19085;

    // 0x142ad46fd: xor r10, r8
    r10 = v19196;

    // 0x142ad4704: mov rcx, r10
    rcx = v19207;

    // 0x142ad470b: mov r11, r10
    r11 = v19207;

    // 0x142ad4739: or rsi, rcx
    rsi = v19238;

    // 0x142ad4746: xor rax, r8
    rax = v19279;

    // 0x142ad474d: mov rcx, rax
    rcx = v19288;

    // 0x142ad4754: mov r10, rax
    r10 = v19288;

    // 0x142ad4777: or rax, rsi
    rax = v19272;

    // 0x142ad477d: mov rax, qword ptr [rbp - 0x50]
    rax = v7318;

    // 0x142ad4787: and r9, r15
    r9 = v16875;

    // 0x142ad4797: mov r10, rax
    r10 = v19384;

    // 0x142ad479a: xor r10, r8
    r10 = v19386;

    // 0x142ad47a1: mov rcx, r10
    rcx = v19397;

    // 0x142ad47a8: mov rsi, r10
    rsi = v19397;

    // 0x142ad47af: shr rsi, cl
    rsi = v19412;

    // 0x142ad47cd: mov r10, rax
    r10 = v19384;

    // 0x142ad47d0: xor r10, r8
    r10 = v19454;

    // 0x142ad47d7: mov rcx, r10
    rcx = v19465;

    // 0x142ad47de: mov rdx, r10
    rdx = v19465;

    // 0x142ad47fc: mov r11, rax
    r11 = v19384;

    // 0x142ad47ff: xor r11, r10
    r11 = v19512;

    // 0x142ad4806: mov rcx, r11
    rcx = v19523;

    // 0x142ad480d: mov r8, r11
    r8 = v19523;

    // 0x142ad4838: xor rax, rsi
    rax = v19579;

    // 0x142ad483f: mov rcx, rax
    rcx = v19588;

    // 0x142ad4846: mov r10, rax
    r10 = v19588;

    // 0x142ad485d: or rcx, rbx
    rcx = v19554;

    // 0x142ad4880: or rax, rcx
    rax = v19626;

    // 0x142ad4886: and r9, r12
    r9 = v17156;

    // 0x142ad489c: mov r11, qword ptr [rbp - 0x2e8]
    r11 = v8307;

    // 0x142ad48a3: mov rsi, r11
    rsi = v19721;

    // 0x142ad48a6: xor rsi, rdx
    rsi = v19719;

    // 0x142ad48ad: mov rcx, rsi
    rcx = v19732;

    // 0x142ad48b4: mov rax, rsi
    rax = v19732;

    // 0x142ad48cb: mov r10, r11
    r10 = v19721;

    // 0x142ad48ce: xor r10, rsi
    r10 = v19768;

    // 0x142ad48d5: mov rcx, r10
    rcx = v19779;

    // 0x142ad48dc: mov r8, r10
    r8 = v19779;

    // 0x142ad48fe: mov rdx, r11
    rdx = v19721;

    // 0x142ad4901: xor rdx, rsi
    rdx = v19830;

    // 0x142ad4908: mov rcx, rdx
    rcx = v19841;

    // 0x142ad490f: mov r10, rdx
    r10 = v19841;

    // 0x142ad493d: or rdx, rcx
    rdx = v19872;

    // 0x142ad494a: mov r10, r11
    r10 = v19721;

    // 0x142ad494d: xor r10, r8
    r10 = v19913;

    // 0x142ad4954: mov rcx, r10
    rcx = v19924;

    // 0x142ad4957: mov r11, r10
    r11 = v19924;

    // 0x142ad4984: or rax, rdx
    rax = v19906;

    // 0x142ad498a: and r9, r14
    r9 = v17462;

    // 0x142ad49ae: mov rax, rdi
    rax = v17471;

    // 0x142ad49b4: mov rcx, rax
    rcx = v20049;

    // 0x142ad49cb: mov rax, rdi
    rax = v17471;

    // 0x142ad49d1: mov r8, rax
    r8 = v20080;

    // 0x142ad49f2: add r8, qword ptr [rbp - 0x310]
    r8 = v20085;

    // 0x142ad49f9: adc r9, qword ptr [rbp - 0x318]
    r9 = v20105;

    // 0x142ad4a0b: mov rax, qword ptr [rbp - 0x88]
    rax = v2833;

    // 0x142ad4a18: mov r11, qword ptr [rbp - 0x1c8]
    r11 = v3010;

    // 0x142ad4a27: mov r11, qword ptr [rbp - 0x118]
    r11 = v2902;

    // 0x142ad4a33: mov ebx, dword ptr [rbp - 0x1c]
    rbx = t145;

    // 0x142ad4a36: and bl, byte ptr [rbp - 0xf0]
    rbx = t146;

    // 0x142ad4a3c: and bl, byte ptr [rbp - 0xf8]
    rbx = t147;

    // 0x142ad4a42: movzx ebx, bl
    rbx = t148;

    // 0x142ad4a45: and ebx, r11d
    rbx = t149;

    // 0x142ad4a48: or ebx, eax
    rbx = t150;

    // 0x142ad4a68: or edx, ebx
    rdx = t150;

    // 0x142ad4a6a: or rdx, qword ptr [rbp - 0xc0]
    rdx = v20282;

    // 0x142ad4a71: mov rax, qword ptr [rbp - 0xc8]
    rax = v9784;

    // 0x142ad4a78: or rax, qword ptr [rbp - 0xd8]
    rax = v9678;

    // 0x142ad4a7f: or rax, rdx
    rax = v20289;

    // 0x142ad4a82: or rax, qword ptr [rbp - 0xb0]
    rax = v20305;

    // 0x142ad4a89: mov rdx, rax
    rdx = v20312;

    // 0x142ad4a8c: mov rax, qword ptr [rbp - 0x18]
    rax = v10012;

    // 0x142ad4a90: or rax, qword ptr [rbp - 0xb8]
    rax = v10125;

    // 0x142ad4a97: or rax, rdx
    rax = v20319;

    // 0x142ad4a9a: or rax, qword ptr [rbp - 0xa8]
    rax = v20330;

    // 0x142ad4aa1: or rax, qword ptr [rbp - 0x28]
    rax = v20337;

    // 0x142ad4aa5: or rax, qword ptr [rbp - 0xa0]
    rax = v20344;

    // 0x142ad4aac: or rax, qword ptr [rbp - 0x30]
    rax = v20351;

    // 0x142ad4ab4: imul r9, rax
    r9 = t151;

    // 0x142ad4ab8: mul r8
    rax = t152;
    rdx = t153;

    // 0x142ad4abb: add rdx, r9
    rdx = t154;

    // 0x142ad4abe: add rax, rcx
    rax = t155;

    // 0x142ad4ac5: adc rdx, r10
    rdx = t156;

    // 0x142ad4acc: mov rax, qword ptr [rbp - 0x68]
    rax = v11449;

    // 0x142ad4ad0: mov r8, qword ptr [rbp - 0x320]
    r8 = v3958;

    // 0x142ad4af7: add rcx, r8
    rcx = v20433;

    // 0x142ad4afa: mov rax, qword ptr [rbp - 0x60]
    rax = v12018;

    // 0x142ad4afe: sub rax, r8
    rax = t157;

    // 0x142ad4b01: add rax, rdx
    rax = v20461;

    // 0x142ad4b04: imul rax, qword ptr [rbp - 0x78]
    rax = v20469;

    // 0x142ad4b09: add rax, rcx
    rax = t158;

    // 0x142ad4b10: mov rax, qword ptr [rbp - 0x2f0]
    rax = v7706;

    // 0x142ad4b2d: mov r9, rax
    r9 = v20517;

    // 0x142ad4b30: xor r9, r8
    r9 = v20519;

    // 0x142ad4b37: mov rcx, r9
    rcx = v20530;

    // 0x142ad4b3e: mov rdx, r9
    rdx = v20530;

    // 0x142ad4b55: mov r11, rax
    r11 = v20517;

    // 0x142ad4b58: xor r11, r10
    r11 = v20566;

    // 0x142ad4b5f: mov rcx, r11
    rcx = v20577;

    // 0x142ad4b66: mov r9, r11
    r9 = v20577;

    // 0x142ad4b7e: mov r10, rax
    r10 = v20517;

    // 0x142ad4b81: xor r10, rsi
    r10 = v19830;

    // 0x142ad4b88: mov rcx, r10
    rcx = v20637;

    // 0x142ad4b8f: mov r8, r10
    r8 = v20637;

    // 0x142ad4bba: xor rax, rsi
    rax = v20693;

    // 0x142ad4bc1: mov rcx, rax
    rcx = v20702;

    // 0x142ad4bc8: mov r9, rax
    r9 = v20702;

    // 0x142ad4bdf: or rcx, r11
    rcx = v20668;

    // 0x142ad4bf9: or rax, rcx
    rax = v20740;

    // 0x142ad4bff: mov rcx, qword ptr [rbp - 0x300]
    rcx = v7529;

    // 0x142ad4c1c: mov r10, rdx
    r10 = v20800;

    // 0x142ad4c1f: xor r10, r9
    r10 = v20802;

    // 0x142ad4c26: mov rcx, r10
    rcx = v20813;

    // 0x142ad4c2d: mov r8, r10
    r8 = v20813;

    // 0x142ad4c41: mov rbx, rdx
    rbx = v20800;

    // 0x142ad4c44: xor rbx, r11
    rbx = v20842;

    // 0x142ad4c4b: mov rcx, rbx
    rcx = v20853;

    // 0x142ad4c52: mov rsi, rbx
    rsi = v20853;

    // 0x142ad4c84: mov r10, rdx
    r10 = v20800;

    // 0x142ad4c87: xor r10, r8
    r10 = v20920;

    // 0x142ad4c8e: mov rcx, r10
    rcx = v20931;

    // 0x142ad4c95: mov r11, r10
    r11 = v20931;

    // 0x142ad4cb6: or r8, r9
    r8 = v20913;

    // 0x142ad4cc3: xor rdx, r9
    rdx = v20994;

    // 0x142ad4cca: mov rcx, rdx
    rcx = v21003;

    // 0x142ad4cd1: mov r10, rdx
    r10 = v21003;

    // 0x142ad4cf6: or rcx, r8
    rcx = v20987;

    // 0x142ad4d22: mov r9, rax
    r9 = v21117;

    // 0x142ad4d25: xor r9, rsi
    r9 = v21119;

    // 0x142ad4d2c: mov rcx, r9
    rcx = v21130;

    // 0x142ad4d33: mov rdx, r9
    rdx = v21130;

    // 0x142ad4d4a: mov r11, rax
    r11 = v21117;

    // 0x142ad4d4d: xor r11, r10
    r11 = v21166;

    // 0x142ad4d54: mov rcx, r11
    rcx = v21177;

    // 0x142ad4d5b: mov r9, r11
    r9 = v21177;

    // 0x142ad4d7d: mov r10, rax
    r10 = v21117;

    // 0x142ad4d80: xor r10, rsi
    r10 = v21228;

    // 0x142ad4d87: mov rcx, r10
    rcx = v21239;

    // 0x142ad4d8e: mov r11, r10
    r11 = v21239;

    // 0x142ad4dbc: or r9, rcx
    r9 = v21270;

    // 0x142ad4dc9: xor rax, rsi
    rax = v21311;

    // 0x142ad4dd0: mov rcx, rax
    rcx = v21320;

    // 0x142ad4dd7: mov r10, rax
    r10 = v21320;

    // 0x142ad4dfa: or rax, r9
    rax = v21304;

    // 0x142ad4e28: mov r10, rax
    r10 = v21425;

    // 0x142ad4e2b: xor r10, r9
    r10 = v21427;

    // 0x142ad4e32: mov rcx, r10
    rcx = v21438;

    // 0x142ad4e39: mov rdx, r10
    rdx = v21438;

    // 0x142ad4e57: mov r9, rax
    r9 = v21425;

    // 0x142ad4e5a: xor r9, rsi
    r9 = v21486;

    // 0x142ad4e61: mov rcx, r9
    rcx = v21497;

    // 0x142ad4e68: mov r10, r9
    r10 = v21497;

    // 0x142ad4e93: mov r10, rax
    r10 = v21425;

    // 0x142ad4e96: xor r10, r9
    r10 = v21553;

    // 0x142ad4e9d: mov rcx, r10
    rcx = v21564;

    // 0x142ad4ea4: mov r11, r10
    r11 = v21564;

    // 0x142ad4ecf: xor rax, r10
    rax = v21620;

    // 0x142ad4ed6: mov rcx, rax
    rcx = v21629;

    // 0x142ad4edd: mov r11, rax
    r11 = v21629;

    // 0x142ad4ee7: or r9, rsi
    r9 = v21546;

    // 0x142ad4f03: or rax, r9
    rax = v21658;

    // 0x142ad4f16: mov rax, qword ptr [rbp - 0x330]
    rax = v4821;

    // 0x142ad4f30: mov r10, rax
    r10 = v21721;

    // 0x142ad4f33: xor r10, r9
    r10 = v21730;

    // 0x142ad4f3a: mov rcx, r10
    rcx = v21741;

    // 0x142ad4f41: mov rsi, r10
    rsi = v21741;

    // 0x142ad4f62: mov r10, rax
    r10 = v21721;

    // 0x142ad4f65: xor r10, r9
    r10 = v21796;

    // 0x142ad4f6c: mov rcx, r10
    rcx = v21807;

    // 0x142ad4f73: mov rdx, r10
    rdx = v21807;

    // 0x142ad4f91: mov r11, rax
    r11 = v21721;

    // 0x142ad4f94: xor r11, r10
    r11 = v21854;

    // 0x142ad4f9b: mov rcx, r11
    rcx = v21865;

    // 0x142ad4fa2: mov r9, r11
    r9 = v21865;

    // 0x142ad4fcd: xor rax, rsi
    rax = v21921;

    // 0x142ad4fd4: mov rcx, rax
    rcx = v21930;

    // 0x142ad4fdb: mov r10, rax
    r10 = v21930;

    // 0x142ad4ff2: or rcx, rbx
    rcx = v21896;

    // 0x142ad500e: or rdx, rcx
    rdx = v21968;

    // 0x142ad5017: mov rax, qword ptr [rbp - 0x328]
    rax = v5331;

    // 0x142ad502b: mov r10, rax
    r10 = v22028;

    // 0x142ad502e: xor r10, r9
    r10 = v22035;

    // 0x142ad5035: mov rcx, r10
    rcx = v22046;

    // 0x142ad503c: mov rdx, r10
    rdx = v22046;

    // 0x142ad505e: mov r10, rax
    r10 = v22028;

    // 0x142ad5061: xor r10, rsi
    r10 = v22100;

    // 0x142ad5068: mov rcx, r10
    rcx = v22111;

    // 0x142ad506f: mov r9, r10
    r9 = v22111;

    // 0x142ad508d: mov r11, rax
    r11 = v22028;

    // 0x142ad5090: xor r11, r10
    r11 = v22158;

    // 0x142ad5097: mov rcx, r11
    rcx = v22169;

    // 0x142ad509e: mov rsi, r11
    rsi = v22169;

    // 0x142ad50b2: xor rbx, r9
    rbx = 0x0;

    // 0x142ad50c9: xor rax, r9
    rax = v22225;

    // 0x142ad50d0: mov rcx, rax
    rcx = v22234;

    // 0x142ad50d7: mov r10, rax
    r10 = v22234;

    // 0x142ad50ee: or rcx, rbx
    rcx = v22200;

    // 0x142ad510a: or rdx, rcx
    rdx = v22272;

    // 0x142ad511b: and r15, rax
    r15 = v22322;

    // 0x142ad5127: mov rax, qword ptr [rbp - 0x348]
    rax = v4769;

    // 0x142ad513b: mov r9, rax
    r9 = v22355;

    // 0x142ad513e: xor r9, rsi
    r9 = v22362;

    // 0x142ad5145: mov rcx, r9
    rcx = v22373;

    // 0x142ad514c: mov rdx, r9
    rdx = v22373;

    // 0x142ad5163: mov r11, rax
    r11 = v22355;

    // 0x142ad5166: xor r11, r10
    r11 = v22409;

    // 0x142ad516d: mov rcx, r11
    rcx = v22420;

    // 0x142ad5174: mov r9, r11
    r9 = v22420;

    // 0x142ad5196: mov r10, rax
    r10 = v22355;

    // 0x142ad5199: xor r10, rsi
    r10 = v22471;

    // 0x142ad51a0: mov rcx, r10
    rcx = v22482;

    // 0x142ad51a7: mov r11, r10
    r11 = v22482;

    // 0x142ad51d5: or rsi, rcx
    rsi = v22513;

    // 0x142ad51e2: xor rax, r9
    rax = v22554;

    // 0x142ad51e9: mov rcx, rax
    rcx = v22563;

    // 0x142ad51f0: mov r10, rax
    r10 = v22563;

    // 0x142ad5213: or rcx, rsi
    rcx = v22547;

    // 0x142ad5219: and r15, r12
    r15 = v17156;

    // 0x142ad522f: mov rax, qword ptr [rbp - 0x350]
    rax = v5158;

    // 0x142ad5236: mov r9, rax
    r9 = v22666;

    // 0x142ad5239: xor r9, rsi
    r9 = v22664;

    // 0x142ad5240: mov rcx, r9
    rcx = v22677;

    // 0x142ad5247: mov rdx, r9
    rdx = v22677;

    // 0x142ad525e: mov r11, rax
    r11 = v22666;

    // 0x142ad5261: xor r11, r10
    r11 = v22713;

    // 0x142ad5268: mov rcx, r11
    rcx = v22724;

    // 0x142ad526f: mov r9, r11
    r9 = v22724;

    // 0x142ad5291: mov r10, rax
    r10 = v22666;

    // 0x142ad5294: xor r10, rsi
    r10 = v22775;

    // 0x142ad529b: mov rcx, r10
    rcx = v22786;

    // 0x142ad52a2: mov r11, r10
    r11 = v22786;

    // 0x142ad52d0: or rsi, rcx
    rsi = v22817;

    // 0x142ad52dd: xor rax, r9
    rax = v22858;

    // 0x142ad52e4: mov rcx, rax
    rcx = v22867;

    // 0x142ad52eb: mov r10, rax
    r10 = v22867;

    // 0x142ad530e: or rcx, rsi
    rcx = v22851;

    // 0x142ad5314: and r15, r14
    r15 = v17462;

    // 0x142ad531d: or r15, rdx
    r15 = 0xffffffffffffffff;

    // 0x142ad5320: mov rax, qword ptr [rbp - 0x80]
    rax = v4741;

    // 0x142ad5324: and rax, r8
    rax = 0x0;

    // 0x142ad5331: mov rdx, rax
    rdx = v22970;

    // 0x142ad5334: xor rdx, r9
    rdx = v22977;

    // 0x142ad533b: mov rcx, rdx
    rcx = v22988;

    // 0x142ad5342: mov rsi, rdx
    rsi = v22988;

    // 0x142ad534f: mov r10, rax
    r10 = v22970;

    // 0x142ad5352: movabs r8, 0xcba9a335dca22eb1
    r8 = 0xcba9a335dca22eb1;

    // 0x142ad535c: xor r10, r8
    r10 = v23026;

    // 0x142ad5363: mov rcx, r10
    rcx = v23035;

    // 0x142ad536a: mov rdx, r10
    rdx = v23035;

    // 0x142ad537b: imul rdx, r8
    rdx = 0x53573788b8eb96a;

    // 0x142ad5382: movabs r9, 0x13262ecb68aea8db
    r9 = 0x13262ecb68aea8db;

    // 0x142ad538c: mov r10, rax
    r10 = v22970;

    // 0x142ad538f: xor r10, r9
    r10 = v23086;

    // 0x142ad5392: imul r10, r9
    r10 = 0x9780dfade9142b59;

    // 0x142ad5396: mov rcx, r10
    rcx = v23097;

    // 0x142ad539d: mov r11, r10
    r11 = v23097;

    // 0x142ad53b1: xor rcx, rsi
    rcx = 0x0;

    // 0x142ad53bb: xor r11, rdx
    r11 = 0x11513a07ed931e58;

    // 0x142ad53c8: xor rsi, r11
    rsi = 0x0;

    // 0x1403e2258: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x22;
    *(uint64_t*)0x7fff001fee38 = 0x1403e225d;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t159;
    *(uint8_t*)0x7fff001fee4e = t160;
    *(uint8_t*)0x7fff001fee4d = t161;
    *(uint8_t*)0x7fff001fee4c = t162;
    *(uint8_t*)0x7fff001fee4b = t163;
    *(uint8_t*)0x7fff001fee4a = t164;
    *(uint8_t*)0x7fff001fee49 = t165;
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
    *(uint8_t*)0x7fff001fee77 = t166;
    *(uint8_t*)0x7fff001fee76 = t167;
    *(uint8_t*)0x7fff001fee75 = t168;
    *(uint8_t*)0x7fff001fee74 = t169;
    *(uint8_t*)0x7fff001fee73 = t170;
    *(uint8_t*)0x7fff001fee72 = t171;
    *(uint8_t*)0x7fff001fee71 = t172;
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
    *(uint8_t*)0x7fff001fee97 = t173;
    *(uint8_t*)0x7fff001fee96 = t174;
    *(uint8_t*)0x7fff001fee95 = t175;
    *(uint8_t*)0x7fff001fee94 = t176;
    *(uint8_t*)0x7fff001fee93 = t177;
    *(uint8_t*)0x7fff001fee92 = t178;
    *(uint8_t*)0x7fff001fee91 = t179;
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
    *(uint8_t*)0x7fff001feecf = t180;
    *(uint8_t*)0x7fff001feece = t181;
    *(uint8_t*)0x7fff001feecd = t182;
    *(uint8_t*)0x7fff001feecc = t183;
    *(uint8_t*)0x7fff001feecb = t184;
    *(uint8_t*)0x7fff001feeca = t185;
    *(uint8_t*)0x7fff001feec9 = t186;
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
    *(uint8_t*)0x7fff001fee27 = t187;
    *(uint8_t*)0x7fff001fee26 = t188;
    *(uint8_t*)0x7fff001fee25 = t189;
    *(uint8_t*)0x7fff001fee24 = t190;
    *(uint8_t*)0x7fff001fee23 = t191;
    *(uint8_t*)0x7fff001fee22 = t192;
    *(uint8_t*)0x7fff001fee21 = t193;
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
    *(uint8_t*)0x7fff001fef2f = t194;
    *(uint8_t*)0x7fff001fef2e = t195;
    *(uint8_t*)0x7fff001fef2d = t196;
    *(uint8_t*)0x7fff001fef2c = t197;
    *(uint8_t*)0x7fff001fef2b = t198;
    *(uint8_t*)0x7fff001fef2a = t199;
    *(uint8_t*)0x7fff001fef29 = t200;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t201;
    *(uint8_t*)0x7fff001fef3e = t202;
    *(uint8_t*)0x7fff001fef3d = t203;
    *(uint8_t*)0x7fff001fef3c = t204;
    *(uint8_t*)0x7fff001fef3b = t205;
    *(uint8_t*)0x7fff001fef3a = t206;
    *(uint8_t*)0x7fff001fef39 = t207;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t208;
    *(uint8_t*)0x7fff001fef46 = t209;
    *(uint8_t*)0x7fff001fef45 = t210;
    *(uint8_t*)0x7fff001fef44 = t211;
    *(uint8_t*)0x7fff001fef43 = t212;
    *(uint8_t*)0x7fff001fef42 = t213;
    *(uint8_t*)0x7fff001fef41 = t214;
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
    *(uint8_t*)0x7fff001fef67 = t215;
    *(uint8_t*)0x7fff001fef66 = t216;
    *(uint8_t*)0x7fff001fef65 = t217;
    *(uint8_t*)0x7fff001fef64 = t218;
    *(uint8_t*)0x7fff001fef63 = t219;
    *(uint8_t*)0x7fff001fef62 = t220;
    *(uint8_t*)0x7fff001fef61 = t221;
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
    *(uint8_t*)0x7fff001fef97 = t222;
    *(uint8_t*)0x7fff001fef96 = t223;
    *(uint8_t*)0x7fff001fef95 = t224;
    *(uint8_t*)0x7fff001fef94 = t225;
    *(uint8_t*)0x7fff001fef93 = t226;
    *(uint8_t*)0x7fff001fef92 = t227;
    *(uint8_t*)0x7fff001fef91 = t228;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t229;
    *(uint8_t*)0x7fff001fef9e = t230;
    *(uint8_t*)0x7fff001fef9d = t231;
    *(uint8_t*)0x7fff001fef9c = t232;
    *(uint8_t*)0x7fff001fef9b = t233;
    *(uint8_t*)0x7fff001fef9a = t234;
    *(uint8_t*)0x7fff001fef99 = t235;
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
    *(uint8_t*)0x7fff001fefb7 = t236;
    *(uint8_t*)0x7fff001fefb6 = t237;
    *(uint8_t*)0x7fff001fefb5 = t238;
    *(uint8_t*)0x7fff001fefb4 = t239;
    *(uint8_t*)0x7fff001fefb3 = t240;
    *(uint8_t*)0x7fff001fefb2 = t241;
    *(uint8_t*)0x7fff001fefb1 = t242;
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

    // 0x1403e2267: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142669e6f: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0xe1;
    *(uint8_t*)0x7fff001fee46 = 0x70;
    *(uint8_t*)0x7fff001fee45 = 0xaa;
    *(uint8_t*)0x7fff001fee44 = 0xee;
    *(uint8_t*)0x7fff001fee43 = 0x7c;
    *(uint8_t*)0x7fff001fee42 = 0xc3;
    *(uint8_t*)0x7fff001fee41 = 0x3c;
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142669e7d: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x3;
    *(uint8_t*)0x7fff001fefde = 0xbf;
    *(uint8_t*)0x7fff001fefdd = 0x93;
    *(uint8_t*)0x7fff001fefdc = 0xd0;
    *(uint8_t*)0x7fff001fefdb = 0x5a;
    *(uint8_t*)0x7fff001fefda = 0x56;
    *(uint8_t*)0x7fff001fefd9 = 0x11;
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x142669e8f: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x5b;
    *(uint8_t*)0x7fff001fefe6 = 0x24;
    *(uint8_t*)0x7fff001fefe5 = 0xb4;
    *(uint8_t*)0x7fff001fefe4 = 0x1f;
    *(uint8_t*)0x7fff001fefe3 = 0xa2;
    *(uint8_t*)0x7fff001fefe2 = 0x34;
    *(uint8_t*)0x7fff001fefe1 = 0xfe;
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x142669ea4: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = 0xfc;
    *(uint8_t*)0x7fff001fefee = 0x7f;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x44;
    *(uint8_t*)0x7fff001fefeb = 0x6a;
    *(uint8_t*)0x7fff001fefea = 0xd6;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint64_t*)0x7fff001fefe8 = v2757;

    // 0x142ad141b: push rbp
    *(uint8_t*)0x7fff001fee37 = t215;
    *(uint8_t*)0x7fff001fee36 = t216;
    *(uint8_t*)0x7fff001fee35 = t217;
    *(uint8_t*)0x7fff001fee34 = t218;
    *(uint8_t*)0x7fff001fee33 = t219;
    *(uint8_t*)0x7fff001fee32 = t220;
    *(uint8_t*)0x7fff001fee31 = t221;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142ad1431: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x1;
    *(uint8_t*)0x7fff001feccb = 0x40;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x3d;
    *(uint64_t*)0x7fff001fecc8 = v2818;

    // 0x142ad1459: cmp r10, rax
    *(bytes<0>*)<sym> = 0x67bde8879d6665db;

    // 0x142ad145f: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v2861;

    // 0x142ad146f: cmp r10, rax
    *(bytes<0>*)<sym> = 0x67bde8879d6665dc;

    // 0x142ad1472: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0xfc;
    *(uint8_t*)0x7fff001fedae = 0x7f;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x44;
    *(uint8_t*)0x7fff001fedab = 0x6a;
    *(uint8_t*)0x7fff001fedaa = 0xd6;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v2833;

    // 0x142ad1480: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v2902;

    // 0x142ad1491: mov qword ptr [rbp - 0x1f0], r9
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x7f;
    *(uint8_t*)0x7fff001fec44 = 0xff;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x1f;
    *(uint8_t*)0x7fff001fec41 = 0xee;
    *(uint64_t*)0x7fff001fec40 = v2820;

    // 0x142ad14a2: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2934;

    // 0x142ad14d0: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x97d8ab3fe033e02;

    // 0x142ad1538: mov qword ptr [rbp - 0x208], r8
    *(uint8_t*)0x7fff001fec2f = 0x5b;
    *(uint8_t*)0x7fff001fec2e = 0x24;
    *(uint8_t*)0x7fff001fec2d = 0xb4;
    *(uint8_t*)0x7fff001fec2c = 0x1f;
    *(uint8_t*)0x7fff001fec2b = 0xa2;
    *(uint8_t*)0x7fff001fec2a = 0x34;
    *(uint8_t*)0x7fff001fec29 = 0xfe;
    *(uint64_t*)0x7fff001fec28 = v2917;

    // 0x142ad1591: mov qword ptr [rbp - 0x110], rdx
    *(uint64_t*)0x7fff001fed20 = v3163;

    // 0x142ad15af: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xb04c783fba9f6212;

    // 0x142ad15b6: mov dword ptr [rbp - 0x108], esi
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint8_t*)0x7fff001fed28 = 0x0;
    *(uint32_t*)0x7fff001fed28 = 0x0;

    // 0x142ad15ce: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x87fcbf1c779755ab;

    // 0x142ad15d4: mov dword ptr [rbp - 0x90], ebx
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint8_t*)0x7fff001feda0 = 0x0;
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x142ad15ed: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xffaf85e9d471c55a;

    // 0x142ad15f3: mov dword ptr [rbp - 0x8c], ebx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint32_t*)0x7fff001feda4 = 0x0;

    // 0x142ad165f: mov qword ptr [rbp - 0x1c8], r13
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v3010;

    // 0x142ad167a: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x67a25d8aa550e4bc;

    // 0x142ad1692: mov qword ptr [rbp - 0x120], rdx
    *(uint64_t*)0x7fff001fed10 = v3366;

    // 0x142ad16bb: mov qword ptr [rbp - 0x140], rax
    *(uint64_t*)0x7fff001fecf0 = v3466;

    // 0x142ad16cc: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x6b9716e8f031f23f;

    // 0x142ad16d2: mov byte ptr [rbp - 9], bl
    *(uint8_t*)0x7fff001fee27 = 0x0;

    // 0x142ad170b: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xbb5a3cc61256da21;

    // 0x142ad1712: mov byte ptr [rbp - 7], r9b
    *(uint8_t*)0x7fff001fee29 = 0x0;

    // 0x142ad172c: mov qword ptr [rbp - 0x218], rcx
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v3718;

    // 0x142ad1737: mov qword ptr [rbp - 0x210], rdi
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v3736;

    // 0x142ad1741: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3749;

    // 0x142ad1785: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t243;
    *(uint8_t*)0x7fff001fed06 = t244;
    *(uint8_t*)0x7fff001fed05 = t245;
    *(uint8_t*)0x7fff001fed04 = t246;
    *(uint8_t*)0x7fff001fed03 = t247;
    *(uint8_t*)0x7fff001fed02 = t248;
    *(uint8_t*)0x7fff001fed01 = t249;
    *(uint64_t*)0x7fff001fed00 = v3803;

    // 0x142ad1794: mov qword ptr [rbp - 0x390], rsi
    *(uint8_t*)0x7fff001feaa7 = t250;
    *(uint8_t*)0x7fff001feaa6 = t251;
    *(uint8_t*)0x7fff001feaa5 = t252;
    *(uint8_t*)0x7fff001feaa4 = t253;
    *(uint8_t*)0x7fff001feaa3 = t254;
    *(uint8_t*)0x7fff001feaa2 = t255;
    *(uint8_t*)0x7fff001feaa1 = t256;
    *(uint64_t*)0x7fff001feaa0 = v3822;

    // 0x142ad179e: mov qword ptr [rbp - 0x200], rcx
    *(uint8_t*)0x7fff001fec37 = 0xe1;
    *(uint8_t*)0x7fff001fec36 = 0x70;
    *(uint8_t*)0x7fff001fec35 = 0xaa;
    *(uint8_t*)0x7fff001fec34 = 0xee;
    *(uint8_t*)0x7fff001fec33 = 0x7c;
    *(uint8_t*)0x7fff001fec32 = 0xc3;
    *(uint8_t*)0x7fff001fec31 = 0x3c;
    *(uint64_t*)0x7fff001fec30 = v3837;

    // 0x142ad17a9: mov qword ptr [rbp - 0x280], rax
    *(uint8_t*)0x7fff001febb7 = t257;
    *(uint8_t*)0x7fff001febb6 = t258;
    *(uint8_t*)0x7fff001febb5 = t259;
    *(uint8_t*)0x7fff001febb4 = t260;
    *(uint8_t*)0x7fff001febb3 = t261;
    *(uint8_t*)0x7fff001febb2 = t262;
    *(uint8_t*)0x7fff001febb1 = t263;
    *(uint64_t*)0x7fff001febb0 = v3850;

    // 0x142ad17b4: mov qword ptr [rbp - 0x298], rax
    *(uint8_t*)0x7fff001feb9f = t264;
    *(uint8_t*)0x7fff001feb9e = t265;
    *(uint8_t*)0x7fff001feb9d = t266;
    *(uint8_t*)0x7fff001feb9c = t267;
    *(uint8_t*)0x7fff001feb9b = t268;
    *(uint8_t*)0x7fff001feb9a = t269;
    *(uint8_t*)0x7fff001feb99 = t270;
    *(uint64_t*)0x7fff001feb98 = v3863;

    // 0x142ad17bf: mov qword ptr [rbp - 0x138], rax
    *(uint64_t*)0x7fff001fecf8 = v3876;

    // 0x142ad17d1: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t271;
    *(uint8_t*)0x7fff001fedce = t272;
    *(uint8_t*)0x7fff001fedcd = t273;
    *(uint8_t*)0x7fff001fedcc = t274;
    *(uint8_t*)0x7fff001fedcb = t275;
    *(uint8_t*)0x7fff001fedca = t276;
    *(uint8_t*)0x7fff001fedc9 = t277;
    *(uint64_t*)0x7fff001fedc8 = v3891;

    // 0x142ad17dc: mov qword ptr [rbp - 0x398], r8
    *(uint8_t*)0x7fff001fea9f = 0x0;
    *(uint8_t*)0x7fff001fea9e = 0x0;
    *(uint8_t*)0x7fff001fea9d = 0x7f;
    *(uint8_t*)0x7fff001fea9c = 0xff;
    *(uint8_t*)0x7fff001fea9b = 0x0;
    *(uint8_t*)0x7fff001fea9a = 0x1f;
    *(uint8_t*)0x7fff001fea99 = 0xf0;
    *(uint64_t*)0x7fff001fea98 = v3904;

    // 0x142ad17f1: mov qword ptr [rbp - 0x270], rax
    *(uint8_t*)0x7fff001febc7 = t278;
    *(uint8_t*)0x7fff001febc6 = t279;
    *(uint8_t*)0x7fff001febc5 = t280;
    *(uint8_t*)0x7fff001febc4 = t281;
    *(uint8_t*)0x7fff001febc3 = t282;
    *(uint8_t*)0x7fff001febc2 = t283;
    *(uint8_t*)0x7fff001febc1 = t284;
    *(uint64_t*)0x7fff001febc0 = v3919;

    // 0x142ad17ff: mov qword ptr [rbp - 0x318], rax
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x0;
    *(uint8_t*)0x7fff001feb1c = 0x0;
    *(uint8_t*)0x7fff001feb1b = 0x0;
    *(uint8_t*)0x7fff001feb1a = 0x0;
    *(uint8_t*)0x7fff001feb19 = 0x0;
    *(uint64_t*)0x7fff001feb18 = v3932;

    // 0x142ad180d: mov qword ptr [rbp - 0x310], rax
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x0;
    *(uint8_t*)0x7fff001feb21 = 0x0;
    *(uint64_t*)0x7fff001feb20 = v3945;

    // 0x142ad181b: mov qword ptr [rbp - 0x320], rax
    *(uint8_t*)0x7fff001feb17 = t285;
    *(uint8_t*)0x7fff001feb16 = t286;
    *(uint8_t*)0x7fff001feb15 = t287;
    *(uint8_t*)0x7fff001feb14 = t288;
    *(uint8_t*)0x7fff001feb13 = t289;
    *(uint8_t*)0x7fff001feb12 = t290;
    *(uint8_t*)0x7fff001feb11 = t291;
    *(uint64_t*)0x7fff001feb10 = v3958;

    // 0x142ad1829: mov qword ptr [rbp - 0x3a8], rcx
    *(uint8_t*)0x7fff001fea8f = 0x0;
    *(uint8_t*)0x7fff001fea8e = 0x0;
    *(uint8_t*)0x7fff001fea8d = 0x0;
    *(uint8_t*)0x7fff001fea8c = 0x0;
    *(uint8_t*)0x7fff001fea8b = 0x0;
    *(uint8_t*)0x7fff001fea8a = 0x0;
    *(uint8_t*)0x7fff001fea89 = 0x0;
    *(uint64_t*)0x7fff001fea88 = v3971;

    // 0x142ad1837: mov qword ptr [rbp - 0x3a0], rcx
    *(uint8_t*)0x7fff001fea97 = 0x0;
    *(uint8_t*)0x7fff001fea96 = 0x0;
    *(uint8_t*)0x7fff001fea95 = 0x0;
    *(uint8_t*)0x7fff001fea94 = 0x0;
    *(uint8_t*)0x7fff001fea93 = 0x0;
    *(uint8_t*)0x7fff001fea92 = 0x0;
    *(uint8_t*)0x7fff001fea91 = 0x0;
    *(uint64_t*)0x7fff001fea90 = v3984;

    // 0x142ad1845: mov qword ptr [rbp - 0x1f8], rcx
    *(uint8_t*)0x7fff001fec3f = 0x3;
    *(uint8_t*)0x7fff001fec3e = 0xbf;
    *(uint8_t*)0x7fff001fec3d = 0x93;
    *(uint8_t*)0x7fff001fec3c = 0xd0;
    *(uint8_t*)0x7fff001fec3b = 0x5a;
    *(uint8_t*)0x7fff001fec3a = 0x56;
    *(uint8_t*)0x7fff001fec39 = 0x11;
    *(uint64_t*)0x7fff001fec38 = v3997;

    // 0x142ad1869: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t292;
    *(uint8_t*)0x7fff001fed0e = t293;
    *(uint8_t*)0x7fff001fed0d = t294;
    *(uint8_t*)0x7fff001fed0c = t295;
    *(uint8_t*)0x7fff001fed0b = t296;
    *(uint8_t*)0x7fff001fed0a = t297;
    *(uint8_t*)0x7fff001fed09 = t298;
    *(uint64_t*)0x7fff001fed08 = v3917;

    // 0x142ad1881: movdqu xmmword ptr [rdx + rax], xmm0
    *(uint8_t*)0x7fff001fea7f = 0x0;
    *(uint8_t*)0x7fff001fea7e = 0x0;
    *(uint8_t*)0x7fff001fea7d = 0x0;
    *(uint8_t*)0x7fff001fea7c = 0x0;
    *(uint8_t*)0x7fff001fea7b = 0x0;
    *(uint8_t*)0x7fff001fea7a = 0x0;
    *(uint8_t*)0x7fff001fea79 = 0x0;
    *(uint8_t*)0x7fff001fea78 = 0x0;
    *(uint8_t*)0x7fff001fea77 = 0x0;
    *(uint8_t*)0x7fff001fea76 = 0x0;
    *(uint8_t*)0x7fff001fea75 = 0x0;
    *(uint8_t*)0x7fff001fea74 = 0x0;
    *(uint8_t*)0x7fff001fea73 = 0x0;
    *(uint8_t*)0x7fff001fea72 = 0x0;
    *(uint8_t*)0x7fff001fea71 = 0x0;
    *(uint128_t*)0x7fff001fea70 = 0x0;

    // 0x142ad18b6: mov qword ptr [rbp - 0x288], rsi
    *(uint8_t*)0x7fff001febaf = t299;
    *(uint8_t*)0x7fff001febae = t300;
    *(uint8_t*)0x7fff001febad = t301;
    *(uint8_t*)0x7fff001febac = t302;
    *(uint8_t*)0x7fff001febab = t303;
    *(uint8_t*)0x7fff001febaa = t304;
    *(uint8_t*)0x7fff001feba9 = t305;
    *(uint64_t*)0x7fff001feba8 = v3889;

    // 0x142ad18d5: mov dword ptr [rbp - 0xb0], esi
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x142ad196e: mov qword ptr [rbp - 0x378], rcx
    *(uint8_t*)0x7fff001feabf = 0x0;
    *(uint8_t*)0x7fff001feabe = 0x0;
    *(uint8_t*)0x7fff001feabd = 0x0;
    *(uint8_t*)0x7fff001feabc = 0x1;
    *(uint8_t*)0x7fff001feabb = 0x40;
    *(uint8_t*)0x7fff001feaba = 0x4;
    *(uint8_t*)0x7fff001feab9 = 0x3b;
    *(uint64_t*)0x7fff001feab8 = v4270;

    // 0x142ad1a04: mov qword ptr [rbp - 0x360], rbx
    *(uint8_t*)0x7fff001fead7 = t306;
    *(uint8_t*)0x7fff001fead6 = t307;
    *(uint8_t*)0x7fff001fead5 = t308;
    *(uint8_t*)0x7fff001fead4 = t309;
    *(uint8_t*)0x7fff001fead3 = t310;
    *(uint8_t*)0x7fff001fead2 = t311;
    *(uint8_t*)0x7fff001fead1 = t312;
    *(uint64_t*)0x7fff001fead0 = v4446;

    // 0x142ad1a12: mov qword ptr [rbp - 0x358], r11
    *(uint8_t*)0x7fff001feadf = t313;
    *(uint8_t*)0x7fff001feade = t314;
    *(uint8_t*)0x7fff001feadd = t315;
    *(uint8_t*)0x7fff001feadc = t316;
    *(uint8_t*)0x7fff001feadb = t317;
    *(uint8_t*)0x7fff001feada = t318;
    *(uint8_t*)0x7fff001fead9 = t319;
    *(uint64_t*)0x7fff001fead8 = v4461;

    // 0x142ad1a29: mov dword ptr [rbp - 0x1c0], eax
    *(uint8_t*)0x7fff001fec73 = 0xe7;
    *(uint8_t*)0x7fff001fec72 = 0xba;
    *(uint8_t*)0x7fff001fec71 = 0x40;
    *(uint8_t*)0x7fff001fec70 = 0x6c;
    *(uint32_t*)0x7fff001fec70 = 0xe7ba406c;

    // 0x142ad1a37: mov qword ptr [rbp - 0x368], r10
    *(uint8_t*)0x7fff001feacf = 0x0;
    *(uint8_t*)0x7fff001feace = 0x0;
    *(uint8_t*)0x7fff001feacd = 0x0;
    *(uint8_t*)0x7fff001feacc = 0x0;
    *(uint8_t*)0x7fff001feacb = 0x0;
    *(uint8_t*)0x7fff001feaca = 0x0;
    *(uint8_t*)0x7fff001feac9 = 0x5;
    *(uint64_t*)0x7fff001feac8 = v4506;

    // 0x142ad1a41: mov qword ptr [rbp - 0x3b0], r9
    *(uint8_t*)0x7fff001fea87 = t320;
    *(uint8_t*)0x7fff001fea86 = t321;
    *(uint8_t*)0x7fff001fea85 = t322;
    *(uint8_t*)0x7fff001fea84 = t323;
    *(uint8_t*)0x7fff001fea83 = t324;
    *(uint8_t*)0x7fff001fea82 = t325;
    *(uint8_t*)0x7fff001fea81 = t326;
    *(uint64_t*)0x7fff001fea80 = v4521;

    // 0x142ad1a64: cmp rdi, rcx
    *(bytes<0>*)<sym> = t327;

    // 0x142ad1aa5: cmp r8, rcx
    *(bytes<0>*)<sym> = t328;

    // 0x142ad1aac: and eax, esi
    *(bytes<0>*)<sym> = t329;

    // 0x142ad1ae9: cmp r8, rcx
    *(bytes<0>*)<sym> = t330;

    // 0x142ad1b06: mov qword ptr [rbp - 0x380], rcx
    *(uint8_t*)0x7fff001feab7 = 0x0;
    *(uint8_t*)0x7fff001feab6 = 0x0;
    *(uint8_t*)0x7fff001feab5 = 0x0;
    *(uint8_t*)0x7fff001feab4 = 0x0;
    *(uint8_t*)0x7fff001feab3 = 0x0;
    *(uint8_t*)0x7fff001feab2 = 0x0;
    *(uint8_t*)0x7fff001feab1 = 0x0;
    *(uint64_t*)0x7fff001feab0 = v4745;

    // 0x142ad1b19: mov qword ptr [rbp - 0x348], rcx
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x0;
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x0;
    *(uint8_t*)0x7fff001feae9 = 0x0;
    *(uint64_t*)0x7fff001feae8 = v4769;

    // 0x142ad1b2a: mov dword ptr [rbp - 0x178], edx
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint8_t*)0x7fff001fecb8 = 0x0;
    *(uint32_t*)0x7fff001fecb8 = 0x0;

    // 0x142ad1b3f: mov qword ptr [rbp - 0x330], rdx
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x0;
    *(uint64_t*)0x7fff001feb00 = v4821;

    // 0x142ad1ba3: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v4923;

    // 0x142ad1bbf: and edi, eax
    *(bytes<0>*)<sym> = t331;

    // 0x142ad1bc1: mov qword ptr [rbp - 0x388], rdi
    *(uint8_t*)0x7fff001feaaf = t332;
    *(uint8_t*)0x7fff001feaae = t333;
    *(uint8_t*)0x7fff001feaad = t334;
    *(uint8_t*)0x7fff001feaac = t335;
    *(uint8_t*)0x7fff001feaab = t336;
    *(uint8_t*)0x7fff001feaaa = t337;
    *(uint8_t*)0x7fff001feaa9 = t338;
    *(uint64_t*)0x7fff001feaa8 = v4982;

    // 0x142ad1bfe: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v5058;

    // 0x142ad1c0c: mov qword ptr [rbp - 0x370], rax
    *(uint8_t*)0x7fff001feac7 = 0x0;
    *(uint8_t*)0x7fff001feac6 = 0x0;
    *(uint8_t*)0x7fff001feac5 = 0x0;
    *(uint8_t*)0x7fff001feac4 = 0x0;
    *(uint8_t*)0x7fff001feac3 = 0x0;
    *(uint8_t*)0x7fff001feac2 = 0x0;
    *(uint8_t*)0x7fff001feac1 = 0x0;
    *(uint64_t*)0x7fff001feac0 = v5077;

    // 0x142ad1c1a: mov qword ptr [rbp - 0x1d8], rax
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v5099;

    // 0x142ad1c27: mov dword ptr [rbp - 0x174], ecx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint32_t*)0x7fff001fecbc = 0x0;

    // 0x142ad1c32: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v4765;

    // 0x142ad1c3a: mov qword ptr [rbp - 0x350], rcx
    *(uint8_t*)0x7fff001feae7 = 0x0;
    *(uint8_t*)0x7fff001feae6 = 0x0;
    *(uint8_t*)0x7fff001feae5 = 0x0;
    *(uint8_t*)0x7fff001feae4 = 0x0;
    *(uint8_t*)0x7fff001feae3 = 0x0;
    *(uint8_t*)0x7fff001feae2 = 0x0;
    *(uint8_t*)0x7fff001feae1 = 0x0;
    *(uint64_t*)0x7fff001feae0 = v5158;

    // 0x142ad1c50: mov qword ptr [rbp - 0x1d0], rsi
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v5199;

    // 0x142ad1c91: mov qword ptr [rbp - 0xf8], r13
    *(uint8_t*)0x7fff001fed3f = t339;
    *(uint8_t*)0x7fff001fed3e = t340;
    *(uint8_t*)0x7fff001fed3d = t341;
    *(uint8_t*)0x7fff001fed3c = t342;
    *(uint8_t*)0x7fff001fed3b = t343;
    *(uint8_t*)0x7fff001fed3a = t344;
    *(uint8_t*)0x7fff001fed39 = t345;
    *(uint64_t*)0x7fff001fed38 = v5285;

    // 0x142ad1c98: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4741;

    // 0x142ad1ca3: mov qword ptr [rbp - 0x1e0], rsi
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v5313;

    // 0x142ad1cae: mov qword ptr [rbp - 0x328], r11
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0x0;
    *(uint8_t*)0x7fff001feb0b = 0x0;
    *(uint8_t*)0x7fff001feb0a = 0x0;
    *(uint8_t*)0x7fff001feb09 = 0x0;
    *(uint64_t*)0x7fff001feb08 = v5331;

    // 0x142ad1cb8: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = 0xfb;
    *(uint8_t*)0x7fff001fed46 = 0x68;
    *(uint8_t*)0x7fff001fed45 = 0x99;
    *(uint8_t*)0x7fff001fed44 = 0x59;
    *(uint64_t*)0x7fff001fed40 = v5349;

    // 0x142ad1cd5: mov qword ptr [rbp - 0x1e8], rsi
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v5393;

    // 0x142ad1ce6: mov dword ptr [rbp - 0xb8], edi
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x142ad1cf9: mov dword ptr [rbp - 0xc0], edi
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x142ad1d0e: mov qword ptr [rbp - 0xd8], rdi
    *(uint64_t*)0x7fff001fed58 = v5473;

    // 0x142ad1d23: mov qword ptr [rbp - 0xc8], rdi
    *(uint64_t*)0x7fff001fed68 = v5502;

    // 0x142ad1d31: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x142ad1d3e: mov qword ptr [rbp - 0x2d0], rdx
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint64_t*)0x7fff001feb60 = v5553;

    // 0x142ad1d45: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ad1d4f: mov qword ptr [rbp - 0x2c8], rax
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v5587;

    // 0x142ad1d9c: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v5678;

    // 0x142ad1da7: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v5698;

    // 0x142ad1db7: mov qword ptr [rbp - 0x100], rdx
    *(uint64_t*)0x7fff001fed30 = v5733;

    // 0x142ad1dd3: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x142ad1ddf: mov qword ptr [rbp - 0x2e0], r8
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint64_t*)0x7fff001feb50 = v5802;

    // 0x142ad1de6: cmp r8b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ad1dee: mov qword ptr [rbp - 0x2d8], rax
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint64_t*)0x7fff001feb58 = v5836;

    // 0x142ad1e18: mov qword ptr [rbp - 0x248], rcx
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v5882;

    // 0x142ad1e46: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x142ad1e53: mov byte ptr [rbp - 4], bl
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x142ad1e56: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ad1e5e: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6010;

    // 0x142ad1ea7: mov qword ptr [rbp - 0x148], r11
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint64_t*)0x7fff001fece8 = v5471;

    // 0x142ad1eb5: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v6114;

    // 0x142ad1ec6: mov qword ptr [rbp - 0x160], rsi
    *(uint64_t*)0x7fff001fecd0 = v6141;

    // 0x142ad1ed8: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v6176;

    // 0x142ad1eea: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v6205;

    // 0x142ad1ef5: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x142ad1f01: mov qword ptr [rbp - 0x2c0], rdx
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v6256;

    // 0x142ad1f08: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ad1f12: mov qword ptr [rbp - 0x2b8], rax
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint64_t*)0x7fff001feb78 = v6290;

    // 0x142ad1f88: mov qword ptr [rbp - 0xe8], rdi
    *(uint64_t*)0x7fff001fed48 = v6426;

    // 0x142ad1f92: mov qword ptr [rbp - 0xe0], r11
    *(uint64_t*)0x7fff001fed50 = v6441;

    // 0x142ad1fb7: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x142ad1fc3: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ad1ff9: mov qword ptr [rbp - 0x2a0], rax
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v6623;

    // 0x142ad200e: cmp dil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x142ad201a: mov dword ptr [rbp - 0x198], ebx
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint8_t*)0x7fff001fec98 = 0x0;
    *(uint32_t*)0x7fff001fec98 = 0x0;

    // 0x142ad2020: cmp bl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ad2028: mov dword ptr [rbp - 0x194], eax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint32_t*)0x7fff001fec9c = 0x0;

    // 0x142ad203d: mov qword ptr [rbp - 0xa8], r11
    *(uint64_t*)0x7fff001fed88 = v6497;

    // 0x142ad204e: mov qword ptr [rbp - 0xa0], r9
    *(uint64_t*)0x7fff001fed90 = v5231;

    // 0x142ad2090: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v6848;

    // 0x142ad20aa: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v6892;

    // 0x142ad20bc: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v6919;

    // 0x142ad20c4: mov dword ptr [rbp - 0x188], r9d
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint8_t*)0x7fff001feca8 = 0x0;
    *(uint32_t*)0x7fff001feca8 = 0x0;

    // 0x142ad20cb: cmp r9b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ad20d1: cmp dil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x142ad20e0: mov dword ptr [rbp - 0x184], eax
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint32_t*)0x7fff001fecac = 0x0;

    // 0x142ad2100: mov qword ptr [rbp - 0x260], rdx
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v7037;

    // 0x142ad2123: mov byte ptr [rbp - 5], al
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x142ad2126: cmp al, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ad212d: cmp dil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x142ad2140: mov dword ptr [rbp - 0x48], eax
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x142ad2166: mov qword ptr [rbp - 0x268], rdx
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v7203;

    // 0x142ad218e: mov byte ptr [rbp - 6], bl
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x142ad2191: cmp bl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ad2197: cmp sil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x142ad21a4: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v7318;

    // 0x142ad21f4: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v7413;

    // 0x142ad2211: cmp sil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x142ad2220: mov qword ptr [rbp - 0x308], r11
    *(uint8_t*)0x7fff001feb2f = 0x0;
    *(uint8_t*)0x7fff001feb2e = 0x0;
    *(uint8_t*)0x7fff001feb2d = 0x0;
    *(uint8_t*)0x7fff001feb2c = 0x0;
    *(uint8_t*)0x7fff001feb2b = 0x0;
    *(uint8_t*)0x7fff001feb2a = 0x0;
    *(uint8_t*)0x7fff001feb29 = 0x0;
    *(uint64_t*)0x7fff001feb28 = v7495;

    // 0x142ad2227: cmp r11b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ad2232: mov qword ptr [rbp - 0x300], rcx
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x0;
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x0;
    *(uint8_t*)0x7fff001feb31 = 0x0;
    *(uint64_t*)0x7fff001feb30 = v7529;

    // 0x142ad2288: cmp bl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x142ad2296: mov qword ptr [rbp - 0x2f8], r11
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint64_t*)0x7fff001feb38 = v7672;

    // 0x142ad229d: cmp r11b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ad22a8: mov qword ptr [rbp - 0x2f0], rcx
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint64_t*)0x7fff001feb40 = v7706;

    // 0x142ad22dc: mov qword ptr [rbp - 0x240], rdx
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v7756;

    // 0x142ad2309: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x142ad230c: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ad2315: cmp sil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x142ad2322: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7873;

    // 0x142ad238b: mov qword ptr [rbp - 0x158], rdx
    *(uint64_t*)0x7fff001fecd8 = v7996;

    // 0x142ad23a3: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8031;

    // 0x142ad23ae: cmp r15b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x142ad23c4: cmp bl, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ad23ca: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v8108;

    // 0x142ad23fa: mov qword ptr [rbp - 0x228], rdi
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v8190;

    // 0x142ad2410: cmp sil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x142ad241e: mov dword ptr [rbp - 0x180], edx
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint8_t*)0x7fff001fecb0 = 0x0;
    *(uint32_t*)0x7fff001fecb0 = 0x0;

    // 0x142ad2424: cmp dl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ad242f: mov dword ptr [rbp - 0x17c], edx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint32_t*)0x7fff001fecb4 = 0x0;

    // 0x142ad2438: mov dword ptr [rbp - 0x16c], edx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint32_t*)0x7fff001fecc4 = 0x0;

    // 0x142ad2441: mov qword ptr [rbp - 0x2e8], rcx
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint64_t*)0x7fff001feb48 = v8307;

    // 0x142ad246d: mov dword ptr [rbp - 0x170], edx
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint8_t*)0x7fff001fecc0 = 0x0;
    *(uint32_t*)0x7fff001fecc0 = 0x0;

    // 0x142ad248a: cmp dl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x142ad24a3: mov byte ptr [rbp - 2], sil
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x142ad24a7: cmp sil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ad24b7: mov dword ptr [rbp - 0x38], esi
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x142ad24f6: mov dword ptr [rbp - 0x190], ebx
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint8_t*)0x7fff001feca0 = 0x0;
    *(uint32_t*)0x7fff001feca0 = 0x0;

    // 0x142ad24fc: cmp bl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ad2503: cmp sil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x142ad2519: mov dword ptr [rbp - 0x18c], esi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint32_t*)0x7fff001feca4 = 0x0;

    // 0x142ad2560: cmp sil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x142ad256d: mov qword ptr [rbp - 0x290], rdx
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v8780;

    // 0x142ad2574: cmp dl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ad258a: mov qword ptr [rbp - 0x278], rcx
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v8823;

    // 0x142ad25da: mov qword ptr [rbp - 0x2b0], rdx
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint64_t*)0x7fff001feb80 = v8936;

    // 0x142ad25e1: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ad25e7: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x142ad2602: mov qword ptr [rbp - 0x2a8], rcx
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v9003;

    // 0x142ad2665: cmp r15b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x142ad2676: mov qword ptr [rbp - 0x258], rdx
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v9181;

    // 0x142ad267d: cmp dl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ad2695: mov qword ptr [rbp - 0x250], rdi
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v9224;

    // 0x142ad26ac: mov qword ptr [rbp - 0x220], rdx
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v9261;

    // 0x142ad26d5: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x142ad26d8: cmp dl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ad26e0: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x142ad26f9: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v9383;

    // 0x142ad2781: mov qword ptr [rbp - 0x160], r14
    *(uint8_t*)0x7fff001fecd7 = 0xe2;
    *(uint8_t*)0x7fff001fecd6 = 0xff;
    *(uint8_t*)0x7fff001fecd5 = 0xc7;
    *(uint8_t*)0x7fff001fecd4 = 0x97;
    *(uint8_t*)0x7fff001fecd3 = 0xa3;
    *(uint8_t*)0x7fff001fecd2 = 0x6c;
    *(uint8_t*)0x7fff001fecd1 = 0x73;
    *(uint64_t*)0x7fff001fecd0 = v9551;

    // 0x142ad27e8: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ad27ef: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v9678;

    // 0x142ad27fd: mov dword ptr [rbp - 0x148], r8d
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint32_t*)0x7fff001fece8 = 0x1;

    // 0x142ad2842: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ad2849: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v9784;

    // 0x142ad2857: mov dword ptr [rbp - 0x150], r8d
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint32_t*)0x7fff001fece0 = 0x1;

    // 0x142ad289c: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ad28a3: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v9895;

    // 0x142ad28b1: mov dword ptr [rbp - 0x1bc], r8d
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x1;
    *(uint32_t*)0x7fff001fec74 = 0x1;

    // 0x142ad2903: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ad290a: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v10012;

    // 0x142ad2915: mov dword ptr [rbp - 0x1b8], r8d
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint8_t*)0x7fff001fec78 = 0x1;
    *(uint32_t*)0x7fff001fec78 = 0x1;

    // 0x142ad295d: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ad2964: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v10125;

    // 0x142ad2972: mov dword ptr [rbp - 0x1b0], r8d
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint8_t*)0x7fff001fec80 = 0x1;
    *(uint32_t*)0x7fff001fec80 = 0x1;

    // 0x142ad29b1: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ad29b7: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v10222;

    // 0x142ad29c6: mov dword ptr [rbp - 0x1b4], ecx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x1;
    *(uint32_t*)0x7fff001fec7c = 0x1;

    // 0x142ad2a11: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ad2a18: mov qword ptr [rbp - 0x238], rdi
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v10344;

    // 0x142ad2a26: mov dword ptr [rbp - 0x19c], r8d
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x1;
    *(uint32_t*)0x7fff001fec94 = 0x1;

    // 0x142ad2a72: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ad2a79: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v10452;

    // 0x142ad2a87: mov dword ptr [rbp - 0x1ac], r8d
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x1;
    *(uint32_t*)0x7fff001fec84 = 0x1;

    // 0x142ad2acc: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ad2ad3: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v10558;

    // 0x142ad2b16: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ad2b1d: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v10653;

    // 0x142ad2b67: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ad2b6e: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v10750;

    // 0x142ad2b79: mov dword ptr [rbp - 0x1a8], r8d
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint8_t*)0x7fff001fec88 = 0x1;
    *(uint32_t*)0x7fff001fec88 = 0x1;

    // 0x142ad2bbb: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ad2bc2: mov qword ptr [rbp - 0x230], r8
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v10854;

    // 0x142ad2bcc: mov dword ptr [rbp - 0x1a4], ecx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x1;
    *(uint32_t*)0x7fff001fec8c = 0x1;

    // 0x142ad2bde: mov dword ptr [rbp - 0x1a0], r14d
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint8_t*)0x7fff001fec90 = 0x1;
    *(uint32_t*)0x7fff001fec90 = 0x1;

    // 0x142ad2bee: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v10920;

    // 0x142ad2c6c: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v11062;

    // 0x142ad2c93: cmp r8, rcx
    *(bytes<0>*)<sym> = t346;

    // 0x142ad2c9a: mov dword ptr [rbp - 0xf0], edi
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint32_t*)0x7fff001fed40 = t347;

    // 0x142ad2cdb: cmp r10, rcx
    *(bytes<0>*)<sym> = t348;

    // 0x142ad2ce1: mov dword ptr [rbp - 0xf8], ebx
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint32_t*)0x7fff001fed38 = t349;

    // 0x142ad2d20: cmp r10, rcx
    *(bytes<0>*)<sym> = t350;

    // 0x142ad2d2b: mov dword ptr [rbp - 0x1c], ecx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = t351;
    *(uint32_t*)0x7fff001fee14 = t352;

    // 0x142ad2d34: and ecx, edi
    *(bytes<0>*)<sym> = t353;

    // 0x142ad2d61: movzx ecx, bl
    *(bytes<0>*)<sym> = t354;
    *(bytes<0>*)<sym> = t355;

    // 0x142ad2d64: and r9d, ecx
    *(bytes<0>*)<sym> = t356;

    // 0x142ad2d74: mov qword ptr [rbp - 0x338], r11
    *(uint8_t*)0x7fff001feaff = t357;
    *(uint8_t*)0x7fff001feafe = t358;
    *(uint8_t*)0x7fff001feafd = t359;
    *(uint8_t*)0x7fff001feafc = t360;
    *(uint8_t*)0x7fff001feafb = t361;
    *(uint8_t*)0x7fff001feafa = t362;
    *(uint8_t*)0x7fff001feaf9 = t363;
    *(uint64_t*)0x7fff001feaf8 = v11376;

    // 0x142ad2de6: mov qword ptr [rbp - 0x340], r11
    *(uint8_t*)0x7fff001feaf7 = 0xbf;
    *(uint8_t*)0x7fff001feaf6 = 0x80;
    *(uint8_t*)0x7fff001feaf5 = 0xc4;
    *(uint8_t*)0x7fff001feaf4 = 0x7b;
    *(uint8_t*)0x7fff001feaf3 = 0x5c;
    *(uint8_t*)0x7fff001feaf2 = 0x88;
    *(uint8_t*)0x7fff001feaf1 = 0x19;
    *(uint64_t*)0x7fff001feaf0 = v11502;

    // 0x142ad2df4: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = t364;
    *(uint8_t*)0x7fff001fed56 = t365;
    *(uint8_t*)0x7fff001fed55 = t366;
    *(uint8_t*)0x7fff001fed54 = t367;
    *(uint8_t*)0x7fff001fed53 = t368;
    *(uint8_t*)0x7fff001fed52 = t369;
    *(uint8_t*)0x7fff001fed51 = t370;
    *(uint64_t*)0x7fff001fed50 = v11363;

    // 0x142ad2e1b: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v11449;

    // 0x142ad2eba: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t371;
    *(uint8_t*)0x7fff001fed26 = t372;
    *(uint8_t*)0x7fff001fed25 = t373;
    *(uint8_t*)0x7fff001fed24 = t374;
    *(uint8_t*)0x7fff001fed23 = t375;
    *(uint8_t*)0x7fff001fed22 = t376;
    *(uint8_t*)0x7fff001fed21 = t377;
    *(uint64_t*)0x7fff001fed20 = v11770;

    // 0x142ad2f43: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t378;
    *(uint8_t*)0x7fff001fecf6 = t379;
    *(uint8_t*)0x7fff001fecf5 = t380;
    *(uint8_t*)0x7fff001fecf4 = t381;
    *(uint8_t*)0x7fff001fecf3 = t382;
    *(uint8_t*)0x7fff001fecf2 = t383;
    *(uint8_t*)0x7fff001fecf1 = t384;
    *(uint64_t*)0x7fff001fecf0 = v11929;

    // 0x142ad2f62: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t385;
    *(uint8_t*)0x7fff001fed0e = t386;
    *(uint8_t*)0x7fff001fed0d = t387;
    *(uint8_t*)0x7fff001fed0c = t388;
    *(uint8_t*)0x7fff001fed0b = t389;
    *(uint8_t*)0x7fff001fed0a = t390;
    *(uint8_t*)0x7fff001fed09 = t391;
    *(uint64_t*)0x7fff001fed08 = v11964;

    // 0x142ad2f7a: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t392;
    *(uint8_t*)0x7fff001fecfe = t393;
    *(uint8_t*)0x7fff001fecfd = t394;
    *(uint8_t*)0x7fff001fecfc = t395;
    *(uint8_t*)0x7fff001fecfb = t396;
    *(uint8_t*)0x7fff001fecfa = t397;
    *(uint8_t*)0x7fff001fecf9 = t398;
    *(uint64_t*)0x7fff001fecf8 = v11997;

    // 0x142ad2f92: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t399;
    *(uint8_t*)0x7fff001fedd6 = t400;
    *(uint8_t*)0x7fff001fedd5 = t401;
    *(uint8_t*)0x7fff001fedd4 = t402;
    *(uint8_t*)0x7fff001fedd3 = t403;
    *(uint8_t*)0x7fff001fedd2 = t404;
    *(uint8_t*)0x7fff001fedd1 = t405;
    *(uint64_t*)0x7fff001fedd0 = v12018;

    // 0x142ad2fa7: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t406;
    *(uint8_t*)0x7fff001fed06 = t407;
    *(uint8_t*)0x7fff001fed05 = t408;
    *(uint8_t*)0x7fff001fed04 = t409;
    *(uint8_t*)0x7fff001fed03 = t410;
    *(uint8_t*)0x7fff001fed02 = t411;
    *(uint8_t*)0x7fff001fed01 = t412;
    *(uint64_t*)0x7fff001fed00 = v12051;

    // 0x142ad38cb: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v14823;

    // 0x142ad38da: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v14843;

    // 0x142ad3926: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t413;
    *(uint8_t*)0x7fff001fed16 = t414;
    *(uint8_t*)0x7fff001fed15 = t415;
    *(uint8_t*)0x7fff001fed14 = t416;
    *(uint8_t*)0x7fff001fed13 = t417;
    *(uint8_t*)0x7fff001fed12 = t418;
    *(uint8_t*)0x7fff001fed11 = t419;
    *(uint64_t*)0x7fff001fed10 = v14961;

    // 0x142ad4353: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v18063;

    // 0x142ad4465: mov dword ptr [rbp - 0x70], eax
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x1;

    // 0x142ad456f: mov dword ptr [rbp - 0xd0], eax
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint32_t*)0x7fff001fed60 = 0x1;

    // 0x142ad467d: mov dword ptr [rbp - 0x40], eax
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint32_t*)0x7fff001fedf0 = 0x1;

    // 0x142ad487a: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0xff;
    *(uint8_t*)0x7fff001fede2 = 0xff;
    *(uint8_t*)0x7fff001fede1 = 0xff;
    *(uint64_t*)0x7fff001fede0 = v19660;

    // 0x142ad497e: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0xff;
    *(uint8_t*)0x7fff001fedea = 0xff;
    *(uint8_t*)0x7fff001fede9 = 0xff;
    *(uint64_t*)0x7fff001fede8 = v19980;

    // 0x142ad49ee: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0xff;
    *(uint8_t*)0x7fff001fedfa = 0xff;
    *(uint8_t*)0x7fff001fedf9 = 0xff;
    *(uint64_t*)0x7fff001fedf8 = v20113;

    // 0x142ad4a33: mov ebx, dword ptr [rbp - 0x1c]
    *(bytes<0>*)<sym> = t352;

    // 0x142ad4a42: movzx ebx, bl
    *(bytes<0>*)<sym> = t420;
    *(bytes<0>*)<sym> = t421;

    // 0x142ad4a45: and ebx, r11d
    *(bytes<0>*)<sym> = t422;

    // 0x142ad4a48: or ebx, eax
    *(bytes<0>*)<sym> = t423;

    // 0x142ad4ab0: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t424;
    *(uint8_t*)0x7fff001fee1e = t425;
    *(uint8_t*)0x7fff001fee1d = t426;
    *(uint8_t*)0x7fff001fee1c = t427;
    *(uint8_t*)0x7fff001fee1b = t428;
    *(uint8_t*)0x7fff001fee1a = t429;
    *(uint8_t*)0x7fff001fee19 = t430;
    *(uint64_t*)0x7fff001fee18 = v20358;

    // 0x142ad4ac1: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t431;
    *(uint8_t*)0x7fff001fee0e = t432;
    *(uint8_t*)0x7fff001fee0d = t433;
    *(uint8_t*)0x7fff001fee0c = t434;
    *(uint8_t*)0x7fff001fee0b = t435;
    *(uint8_t*)0x7fff001fee0a = t436;
    *(uint8_t*)0x7fff001fee09 = t437;
    *(uint64_t*)0x7fff001fee08 = v20393;

    // 0x142ad4ac8: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t438;
    *(uint8_t*)0x7fff001fee06 = t439;
    *(uint8_t*)0x7fff001fee05 = t440;
    *(uint8_t*)0x7fff001fee04 = t441;
    *(uint8_t*)0x7fff001fee03 = t442;
    *(uint8_t*)0x7fff001fee02 = t443;
    *(uint8_t*)0x7fff001fee01 = t444;
    *(uint64_t*)0x7fff001fee00 = v20412;

    // 0x142ad4b0c: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t445;
    *(uint8_t*)0x7fff001fedd6 = t446;
    *(uint8_t*)0x7fff001fedd5 = t447;
    *(uint8_t*)0x7fff001fedd4 = t448;
    *(uint8_t*)0x7fff001fedd3 = t449;
    *(uint8_t*)0x7fff001fedd2 = t450;
    *(uint8_t*)0x7fff001fedd1 = t451;
    *(uint64_t*)0x7fff001fedd0 = v20481;
```
