# Devirtualized pseudocode — chain driver_1403c6074

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c6074` |
| seed | `0x944f416bd331aac9` |
| insns_emulated | `2309` |
| expected_insns | `2248` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1403c52cb` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2006 |
| raw mem_writes | 2484 |
| stmts after lifting | 4490 |
| constant-only writes before fold | 3036 |
| constant-only writes after fold  | 3036 |
| byte-stores coalesced | 234 |
| stmts killed by DCE | 1835 |
| CSE duplicate RHS avoided | 26 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.12 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001ff310
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v2857 - v2831)
    t2 = (v2859 + v2911)
    t3 = (v2957 - v2855)
    t4 = (v2859 + v3336)
    t5 = (v3338 - v2855)
    t6 = (v3351 - v3244)
    t7 = (v3375 + v2831)
    t8 = (v3377 + v2855)
    t9 = (v3359 + v3385)
   t10 = (v2859 + 0x600000000400)
   t11 = (v5783 + v2831)
   t12 = (v5813 - v5815)
   t13 = (v5817 + v5806)
   t14 = (v5880 * v5815)
   t15 = (v5916 - v5923)
   t16 = (v5933 + v5925)
   t17 = (v5947 * v5923)
   t18 = (v5981 - v2855)
   t19 = concat(extract<63:8>(v5925), 0x9a)
   t20 = concat(extract<63:8>(v5906), 0x1)
   t21 = (v6082 + v3385)
   t22 = (v5785 - v6105)
   t23 = (v6107 + v5806)
   t24 = (v6127 * v6105)
   t25 = (v6532 - v6539)
   t26 = (v6549 + v6541)
   t27 = (v6563 * v6539)
   t28 = (v7228 + v7211)
   t29 = (v7331 - v7323)
   t30 = (v7341 + v7333)
   t31 = (v7407 - v7323)
   t32 = (v7409 + v7389)
   t33 = (v7433 + v7425)
   t34 = (v9627 ^ v9623)
   t35 = (v9629 * v9623)
   t36 = (v9640 >> 0x3c)
   t37 = (v9649 >> 0x20)
   t38 = (v9651 >> (zext<64>(extract<7:0>(v9642)) & 0x3f))
   t39 = (v9658 ^ v9636)
   t40 = (v9673 * v9623)
   t41 = (v9686 ^ v9684)
   t42 = (v9690 * v9684)
   t43 = (v9701 >> 0x3c)
   t44 = (v9710 >> 0x20)
   t45 = (v9712 >> (zext<64>(extract<7:0>(v9703)) & 0x3f))
   t46 = (v9719 ^ v9697)
   t47 = (v9726 * v9684)
   t48 = (v9733 ^ v9680)
   t49 = concat(0x0, ((v9797 == 1) ? 0x1 : 0x0))
   t50 = zext<?>(v9801)
   t51 = (v9813 ^ v9811)
   t52 = (v9817 * v9811)
   t53 = (v9828 >> 0x3c)
   t54 = (v9837 >> 0x20)
   t55 = (v9839 >> (zext<64>(extract<7:0>(v9830)) & 0x3f))
   t56 = (v9846 ^ v9824)
   t57 = (v9853 * v9811)
   t58 = (v9860 ^ v9680)
   t59 = concat(0x0, ((v9886 == 1) ? 0x1 : 0x0))
   t60 = zext<?>(v9890)
   t61 = (v9902 ^ v9900)
   t62 = (v9904 * v9900)
   t63 = (v9915 >> 0x3c)
   t64 = (v9924 >> 0x20)
   t65 = (v9926 >> (zext<64>(extract<7:0>(v9917)) & 0x3f))
   t66 = (v9933 ^ v9911)
   t67 = (v9940 * v9900)
   t68 = (v9947 ^ v9680)
   t69 = concat(0x0, ((v9966 == 1) ? 0x1 : 0x0))
   t70 = concat(extract<63:8>(v9979), (((v9886 == 1) ? 0x1 : 0x0) & ((v9797 == 1) ? 0x1 : 0x0)))
   t71 = zext<?>(v9996)
   t72 = (v10021 ^ v10019)
   t73 = (v10023 * v10019)
   t74 = (v10034 >> 0x3c)
   t75 = (v10043 >> 0x20)
   t76 = (v10045 >> (zext<64>(extract<7:0>(v10036)) & 0x3f))
   t77 = (v10052 ^ v10030)
   t78 = (v10059 * v10019)
   t79 = (v10066 ^ v9680)
   t80 = (v10088 - v9665)
   t81 = (v10106 + v10098)
   t82 = (v10120 ^ v10116)
   t83 = (v10122 * v10116)
   t84 = (v10133 >> 0x3c)
   t85 = (v10142 >> 0x20)
   t86 = (v10144 >> (zext<64>(extract<7:0>(v10135)) & 0x3f))
   t87 = (v10151 ^ v10129)
   t88 = (v10167 ^ v10165)
   t89 = (v10169 * v10165)
   t90 = (v10180 >> 0x3c)
   t91 = (v10189 >> 0x20)
   t92 = (v10191 >> (zext<64>(extract<7:0>(v10182)) & 0x3f))
   t93 = (v10158 * v10116)
   t94 = (v10198 ^ v10176)
   t95 = (v10209 * v10165)
   t96 = (v10205 ^ v10216)
   t97 = (v10295 ^ v10293)
   t98 = (v10297 * v10293)
   t99 = (v10308 >> 0x3c)
  t100 = (v10317 >> 0x20)
  t101 = (v10319 >> (zext<64>(extract<7:0>(v10310)) & 0x3f))
  t102 = (v10326 ^ v10304)
  t103 = (v10333 * v10293)
  t104 = (v10340 ^ v10216)
  t105 = concat(0x0, ((v10359 == 1) ? 0x1 : 0x0))
  t106 = (v10369 ^ v10367)
  t107 = (v10371 * v10367)
  t108 = (v10382 >> 0x3c)
  t109 = (v10391 >> 0x20)
  t110 = (v10393 >> (zext<64>(extract<7:0>(v10384)) & 0x3f))
  t111 = (v10400 ^ v10378)
  t112 = (v10407 * v10367)
  t113 = (v10414 ^ v10216)
  t114 = concat(extract<63:8>(v10378), ((v10433 == 1) ? 0x1 : 0x0))
  t115 = (v10118 ^ v10456)
  t116 = (v10458 * v10456)
  t117 = (v10469 >> 0x3c)
  t118 = (v10478 >> 0x20)
  t119 = (v10480 >> (zext<64>(extract<7:0>(v10471)) & 0x3f))
  t120 = (v10487 ^ v10465)
  t121 = (v10494 * v10456)
  t122 = (v10501 ^ v10216)
  t123 = (v10523 - v9665)
  t124 = (v10557 + v10549)
  t125 = concat(0x0, (((v10359 == 1) ? 0x1 : 0x0) & ((v10287 == 1) ? 0x1 : 0x0)))
  t126 = concat(0x0, ((((v10359 == 1) ? 0x1 : 0x0) & ((v10287 == 1) ? 0x1 : 0x0)) & ((v10433 == 1) ? 0x1 : 0x0)))
  t127 = zext<?>(v10598)
  t128 = -(v10665)
  t129 = concat(extract<63:8>(v10465), 0x0)
  t130 = (v11292 + v7211)
  t131 = (v11294 + v11306)
  t132 = zext<?>(v11564)
  t133 = zext<?>(v11567)
  t134 = zext<?>(v11584)
  t135 = (v11613 + v10070)
  t136 = zext<?>(v11754)
  t137 = zext<?>(v11757)
  t138 = zext<?>(v11766)
  t139 = (v11621 >> 0x20)
  t140 = zext<?>(v11849)
  t141 = zext<?>(v11858)
  t142 = concat(0xd7f10a18f11d66, ((v10433 == 1) ? 0x1 : 0x0))
  t143 = concat(0xd7f10a18f11d66, (((v10433 == 1) ? 0x1 : 0x0) & ((v10359 == 1) ? 0x1 : 0x0)))
  t144 = concat(0xd7f10a18f11d66, ((((v10433 == 1) ? 0x1 : 0x0) & ((v10359 == 1) ? 0x1 : 0x0)) & ((v10287 == 1) ? 0x1 : 0x0)))
  t145 = zext<?>(v11920)
  t146 = (v11939 + v10505)
  t147 = zext<?>(v11959)
  t148 = zext<?>(v11972)
  t149 = zext<?>(v11983)
  t150 = zext<?>(v11998)
  t151 = zext<?>(v12007)
  t152 = zext<?>(v12010)
  t153 = zext<?>(v12019)
  t154 = zext<?>(v12028)
  t155 = zext<?>(v12037)
  t156 = (v12089 >> 0x20)
  t157 = zext<?>(v12100)
  t158 = zext<?>(v12113)
  t159 = zext<?>(v12131)
  t160 = zext<?>(v12151)
  t161 = zext<?>(v12160)
  t162 = (v11947 >> 0x20)
  t163 = zext<?>(v12180)
  t164 = zext<?>(v12189)
  t165 = zext<?>(v12198)
  t166 = zext<?>(v12522)
  t167 = zext<?>(v12583)
  t168 = zext<?>(v12734)
  t169 = zext<?>(v12825)
  t170 = zext<?>(v12856)
  t171 = zext<?>(v13187)
  t172 = zext<?>(v13278)
  t173 = (v13771 ^ v13769)
  t174 = (v13773 * v13769)
  t175 = (v13784 >> 0x3c)
  t176 = (v13793 >> 0x20)
  t177 = (v13795 >> (zext<64>(extract<7:0>(v13786)) & 0x3f))
  t178 = (v13811 ^ v13809)
  t179 = (v13813 * v13809)
  t180 = (v13824 >> 0x3c)
  t181 = (v13833 >> 0x20)
  t182 = (v13835 >> (zext<64>(extract<7:0>(v13826)) & 0x3f))
  t183 = (v13802 ^ v13780)
  t184 = (v13849 * v13769)
  t185 = (v13842 ^ v13820)
  t186 = (v13860 * v13809)
  t187 = (v13867 ^ v13856)
  t188 = (v13878 + v13871)
  t189 = (v13890 ^ v13888)
  t190 = (v13892 * v13888)
  t191 = (v13903 >> 0x3c)
  t192 = (v13912 >> 0x20)
  t193 = (v13914 >> (zext<64>(extract<7:0>(v13905)) & 0x3f))
  t194 = (v13921 ^ v13899)
  t195 = (v13928 * v13888)
  t196 = (v13935 ^ v13856)
  t197 = (v13946 ^ v13939)
  t198 = (v13957 ^ v13955)
  t199 = (v13959 * v13955)
  t200 = (v13970 >> 0x3c)
  t201 = (v13979 >> 0x20)
  t202 = (v13981 >> (zext<64>(extract<7:0>(v13972)) & 0x3f))
  t203 = (v13988 ^ v13966)
  t204 = (v13995 * v13955)
  t205 = (v14002 ^ v13856)
  t206 = (v14013 ^ v14006)
  t207 = (v14015 | v13948)
  t208 = concat(0x0, ((v14034 == 1) ? 0x1 : 0x0))
  t209 = (v13721 ^ v14038)
  t210 = (v14040 * v14038)
  t211 = (v14051 >> 0x3c)
  t212 = (v14060 >> 0x20)
  t213 = (v14062 >> (zext<64>(extract<7:0>(v14053)) & 0x3f))
  t214 = (v14069 ^ v14047)
  t215 = (v14076 * v14038)
  t216 = (v14083 ^ v13856)
  t217 = concat(0x0, ((v14109 == 1) ? 0x1 : 0x0))
  t218 = zext<?>(v14115)
  t219 = (v14116 * v13880)
  t220 = (v14321 - v14163)
  t221 = (v14488 - v14163)
  t222 = (v14163 + v13333)
  t223 = concat(v12526, v12527, v12528, v12529, v12530, v12531, v12532, v12533)
  t224 = (v14553 + v14545)
  t225 = (v14571 + v14563)
  t226 = (v14519 + v14585)
  t227 = (v14515 - v14517)
  t228 = (v14749 + v14593)
  t229 = extract<63:56>(v2048)
  t230 = extract<55:48>(v2048)
  t231 = extract<47:40>(v2048)
  t232 = extract<39:32>(v2048)
  t233 = extract<31:24>(v2048)
  t234 = extract<23:16>(v2048)
  t235 = extract<15:8>(v2048)
  t236 = extract<63:56>(v2050)
  t237 = extract<55:48>(v2050)
  t238 = extract<47:40>(v2050)
  t239 = extract<39:32>(v2050)
  t240 = extract<31:24>(v2050)
  t241 = extract<23:16>(v2050)
  t242 = extract<15:8>(v2050)
  t243 = extract<63:56>(v2054)
  t244 = extract<55:48>(v2054)
  t245 = extract<47:40>(v2054)
  t246 = extract<39:32>(v2054)
  t247 = extract<31:24>(v2054)
  t248 = extract<23:16>(v2054)
  t249 = extract<15:8>(v2054)
  t250 = extract<63:56>(v2058)
  t251 = extract<55:48>(v2058)
  t252 = extract<47:40>(v2058)
  t253 = extract<39:32>(v2058)
  t254 = extract<31:24>(v2058)
  t255 = extract<23:16>(v2058)
  t256 = extract<15:8>(v2058)
  t257 = extract<63:56>(v2056)
  t258 = extract<55:48>(v2056)
  t259 = extract<47:40>(v2056)
  t260 = extract<39:32>(v2056)
  t261 = extract<31:24>(v2056)
  t262 = extract<23:16>(v2056)
  t263 = extract<15:8>(v2056)
  t264 = extract<63:56>(v2051)
  t265 = extract<55:48>(v2051)
  t266 = extract<47:40>(v2051)
  t267 = extract<39:32>(v2051)
  t268 = extract<31:24>(v2051)
  t269 = extract<23:16>(v2051)
  t270 = extract<15:8>(v2051)
  t271 = extract<63:56>(v2053)
  t272 = extract<55:48>(v2053)
  t273 = extract<47:40>(v2053)
  t274 = extract<39:32>(v2053)
  t275 = extract<31:24>(v2053)
  t276 = extract<23:16>(v2053)
  t277 = extract<15:8>(v2053)
  t278 = extract<63:56>(v2055)
  t279 = extract<55:48>(v2055)
  t280 = extract<47:40>(v2055)
  t281 = extract<39:32>(v2055)
  t282 = extract<31:24>(v2055)
  t283 = extract<23:16>(v2055)
  t284 = extract<15:8>(v2055)
  t285 = extract<63:56>(v2057)
  t286 = extract<55:48>(v2057)
  t287 = extract<47:40>(v2057)
  t288 = extract<39:32>(v2057)
  t289 = extract<31:24>(v2057)
  t290 = extract<23:16>(v2057)
  t291 = extract<15:8>(v2057)
  t292 = extract<63:56>(v2403)
  t293 = extract<55:48>(v2403)
  t294 = extract<47:40>(v2403)
  t295 = extract<39:32>(v2403)
  t296 = extract<31:24>(v2403)
  t297 = extract<23:16>(v2403)
  t298 = extract<15:8>(v2403)
  t299 = extract<63:56>(v2059)
  t300 = extract<55:48>(v2059)
  t301 = extract<47:40>(v2059)
  t302 = extract<39:32>(v2059)
  t303 = extract<31:24>(v2059)
  t304 = extract<23:16>(v2059)
  t305 = extract<15:8>(v2059)
  t306 = extract<63:56>(v2049)
  t307 = extract<55:48>(v2049)
  t308 = extract<47:40>(v2049)
  t309 = extract<39:32>(v2049)
  t310 = extract<31:24>(v2049)
  t311 = extract<23:16>(v2049)
  t312 = extract<15:8>(v2049)
  t313 = extract<63:56>(v2831)
  t314 = extract<55:48>(v2831)
  t315 = extract<47:40>(v2831)
  t316 = extract<39:32>(v2831)
  t317 = extract<31:24>(v2831)
  t318 = extract<23:16>(v2831)
  t319 = extract<15:8>(v2831)
  t320 = extract<63:56>(v3385)
  t321 = extract<55:48>(v3385)
  t322 = extract<47:40>(v3385)
  t323 = extract<39:32>(v3385)
  t324 = extract<31:24>(v3385)
  t325 = extract<23:16>(v3385)
  t326 = extract<15:8>(v3385)
  t327 = extract<63:56>(v3404)
  t328 = extract<55:48>(v3404)
  t329 = extract<47:40>(v3404)
  t330 = extract<39:32>(v3404)
  t331 = extract<31:24>(v3404)
  t332 = extract<23:16>(v3404)
  t333 = extract<15:8>(v3404)
  t334 = extract<63:56>(v3896)
  t335 = extract<55:48>(v3896)
  t336 = extract<47:40>(v3896)
  t337 = extract<39:32>(v3896)
  t338 = extract<31:24>(v3896)
  t339 = extract<23:16>(v3896)
  t340 = extract<15:8>(v3896)
  t341 = extract<63:56>(v4331)
  t342 = extract<55:48>(v4331)
  t343 = extract<47:40>(v4331)
  t344 = extract<39:32>(v4331)
  t345 = extract<31:24>(v4331)
  t346 = extract<23:16>(v4331)
  t347 = extract<15:8>(v4331)
  t348 = extract<63:56>(v4344)
  t349 = extract<55:48>(v4344)
  t350 = extract<47:40>(v4344)
  t351 = extract<39:32>(v4344)
  t352 = extract<31:24>(v4344)
  t353 = extract<23:16>(v4344)
  t354 = extract<15:8>(v4344)
  t355 = extract<63:56>(v4357)
  t356 = extract<55:48>(v4357)
  t357 = extract<47:40>(v4357)
  t358 = extract<39:32>(v4357)
  t359 = extract<31:24>(v4357)
  t360 = extract<23:16>(v4357)
  t361 = extract<15:8>(v4357)
  t362 = extract<63:56>(v4396)
  t363 = extract<55:48>(v4396)
  t364 = extract<47:40>(v4396)
  t365 = extract<39:32>(v4396)
  t366 = extract<31:24>(v4396)
  t367 = extract<23:16>(v4396)
  t368 = extract<15:8>(v4396)
  t369 = extract<63:56>(v5906)
  t370 = extract<55:48>(v5906)
  t371 = extract<47:40>(v5906)
  t372 = extract<39:32>(v5906)
  t373 = extract<31:24>(v5906)
  t374 = extract<23:16>(v5906)
  t375 = extract<15:8>(v5906)
  t376 = extract<63:56>(v5973)
  t377 = extract<55:48>(v5973)
  t378 = extract<47:40>(v5973)
  t379 = extract<39:32>(v5973)
  t380 = extract<31:24>(v5973)
  t381 = extract<23:16>(v5973)
  t382 = extract<15:8>(v5973)
  t383 = extract<63:56>(v6086)
  t384 = extract<55:48>(v6086)
  t385 = extract<47:40>(v6086)
  t386 = extract<39:32>(v6086)
  t387 = extract<31:24>(v6086)
  t388 = extract<23:16>(v6086)
  t389 = extract<15:8>(v6086)
  t390 = extract<63:56>(v6164)
  t391 = extract<55:48>(v6164)
  t392 = extract<47:40>(v6164)
  t393 = extract<39:32>(v6164)
  t394 = extract<31:24>(v6164)
  t395 = extract<23:16>(v6164)
  t396 = extract<15:8>(v6164)
  t397 = extract<63:56>(v6591)
  t398 = extract<55:48>(v6591)
  t399 = extract<47:40>(v6591)
  t400 = extract<39:32>(v6591)
  t401 = extract<31:24>(v6591)
  t402 = extract<23:16>(v6591)
  t403 = extract<15:8>(v6591)
  t404 = extract<63:56>(v7171)
  t405 = extract<55:48>(v7171)
  t406 = extract<47:40>(v7171)
  t407 = extract<39:32>(v7171)
  t408 = extract<31:24>(v7171)
  t409 = extract<23:16>(v7171)
  t410 = extract<15:8>(v7171)
  t411 = extract<63:56>(v7211)
  t412 = extract<55:48>(v7211)
  t413 = extract<47:40>(v7211)
  t414 = extract<39:32>(v7211)
  t415 = extract<31:24>(v7211)
  t416 = extract<23:16>(v7211)
  t417 = extract<15:8>(v7211)
  t418 = extract<63:56>(v8178)
  t419 = extract<55:48>(v8178)
  t420 = extract<47:40>(v8178)
  t421 = extract<39:32>(v8178)
  t422 = extract<31:24>(v8178)
  t423 = extract<23:16>(v8178)
  t424 = extract<15:8>(v8178)
  t425 = extract<63:56>(v8191)
  t426 = extract<55:48>(v8191)
  t427 = extract<47:40>(v8191)
  t428 = extract<39:32>(v8191)
  t429 = extract<31:24>(v8191)
  t430 = extract<23:16>(v8191)
  t431 = extract<15:8>(v8191)
  t432 = extract<63:56>(v8204)
  t433 = extract<55:48>(v8204)
  t434 = extract<47:40>(v8204)
  t435 = extract<39:32>(v8204)
  t436 = extract<31:24>(v8204)
  t437 = extract<23:16>(v8204)
  t438 = extract<15:8>(v8204)
  t439 = extract<63:56>(v8217)
  t440 = extract<55:48>(v8217)
  t441 = extract<47:40>(v8217)
  t442 = extract<39:32>(v8217)
  t443 = extract<31:24>(v8217)
  t444 = extract<23:16>(v8217)
  t445 = extract<15:8>(v8217)
  t446 = extract<63:56>(v8243)
  t447 = extract<55:48>(v8243)
  t448 = extract<47:40>(v8243)
  t449 = extract<39:32>(v8243)
  t450 = extract<31:24>(v8243)
  t451 = extract<23:16>(v8243)
  t452 = extract<15:8>(v8243)
  t453 = extract<63:56>(v8256)
  t454 = extract<55:48>(v8256)
  t455 = extract<47:40>(v8256)
  t456 = extract<39:32>(v8256)
  t457 = extract<31:24>(v8256)
  t458 = extract<23:16>(v8256)
  t459 = extract<15:8>(v8256)
  t460 = extract<63:56>(v8269)
  t461 = extract<55:48>(v8269)
  t462 = extract<47:40>(v8269)
  t463 = extract<39:32>(v8269)
  t464 = extract<31:24>(v8269)
  t465 = extract<23:16>(v8269)
  t466 = extract<15:8>(v8269)
  t467 = (v9775 - v9782)
  t468 = extract<31:0>(v9799)
  t469 = (v9864 - v9871)
  t470 = extract<31:0>(v9888)
  t471 = ((v9886 == 1) ? 0x1 : 0x0)
  t472 = (v9951 - v9958)
  t473 = ((v9966 == 1) ? 0x1 : 0x0)
  t474 = extract<31:0>(v9970)
  t475 = (((v9886 == 1) ? 0x1 : 0x0) & ((v9797 == 1) ? 0x1 : 0x0))
  t476 = zext<?>(v9995)
  t477 = extract<63:56>(v10070)
  t478 = extract<55:48>(v10070)
  t479 = extract<47:40>(v10070)
  t480 = extract<39:32>(v10070)
  t481 = extract<31:24>(v10070)
  t482 = extract<23:16>(v10070)
  t483 = extract<15:8>(v10070)
  t484 = (v10272 - v10279)
  t485 = (v10344 - v10351)
  t486 = ((v10359 == 1) ? 0x1 : 0x0)
  t487 = (v10418 - v10425)
  t488 = ((v10433 == 1) ? 0x1 : 0x0)
  t489 = extract<63:56>(v10505)
  t490 = extract<55:48>(v10505)
  t491 = extract<47:40>(v10505)
  t492 = extract<39:32>(v10505)
  t493 = extract<31:24>(v10505)
  t494 = extract<23:16>(v10505)
  t495 = extract<15:8>(v10505)
  t496 = ((((v10359 == 1) ? 0x1 : 0x0) & ((v10287 == 1) ? 0x1 : 0x0)) & ((v10433 == 1) ? 0x1 : 0x0))
  t497 = zext<?>(v10597)
  t498 = extract<63:56>(v10715)
  t499 = extract<55:48>(v10715)
  t500 = extract<47:40>(v10715)
  t501 = extract<39:32>(v10715)
  t502 = extract<31:24>(v10715)
  t503 = extract<23:16>(v10715)
  t504 = extract<15:8>(v10715)
  t505 = extract<63:56>(v11313)
  t506 = extract<55:48>(v11313)
  t507 = extract<47:40>(v11313)
  t508 = extract<39:32>(v11313)
  t509 = extract<31:24>(v11313)
  t510 = extract<23:16>(v11313)
  t511 = extract<15:8>(v11313)
  t512 = (v11564 & extract<31:0>(v9970))
  t513 = extract<31:0>(v11621)
  t514 = (v11754 - 0x4049cc01)
  t515 = (v11757 - 0xbfb63707)
  t516 = (extract<31:0>(v11842) - 0x1)
  t517 = (v11849 - 0xffffffff)
  t518 = ((((v10433 == 1) ? 0x1 : 0x0) & ((v10359 == 1) ? 0x1 : 0x0)) & ((v10287 == 1) ? 0x1 : 0x0))
  t519 = zext<?>(v11919)
  t520 = (0x1c5beb8a - extract<31:0>(v11957))
  t521 = extract<31:0>(v11957)
  t522 = -(v11972)
  t523 = (0x16aaaeee - v11972)
  t524 = extract<31:0>(v11947)
  t525 = (v12007 - v11972)
  t526 = (v11972 + v11983)
  t527 = (v11998 - v11983)
  t528 = (v12010 - v11983)
  t529 = extract<31:24>(v12019)
  t530 = extract<23:16>(v12019)
  t531 = extract<15:8>(v12019)
  t532 = (0x7976b9d7 - extract<31:0>(v12091))
  t533 = extract<31:0>(v12091)
  t534 = -(v12113)
  t535 = (0xd65e5fd1 - v12113)
  t536 = (v12151 - v12131)
  t537 = (extract<31:0>(v12173) - v12113)
  t538 = (v12113 + v12131)
  t539 = (v12180 - v12131)
  t540 = extract<31:24>(v12189)
  t541 = extract<23:16>(v12189)
  t542 = extract<15:8>(v12189)
  t543 = extract<7:0>(v12189)
  t544 = concat(v12238, v12239, v12240, v12241, v12083, v12084, v12085, v12086, v2655, v2656, v2657, v2658, v2659, v2660, v2661, v2662)
  t545 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v6600, v6601, v6602, v6603, v6604, v6605, v6606, v6607)
  t546 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t547 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v11177, v11178, v11179, v11180, v11181, v11182, v11183, v11184)
  t548 = concat(v2450, v2451, v2452, v2453, v2454, v2455, v2456, v2457, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t549 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v6047, v6048, v6049, v6050, v6051, v6052, v6053, v6054)
  t550 = concat(v10823, v10824, v10825, v10826, v10827, v10828, v10829, v10830, v10812, v10813, v10814, v10815, v10816, v10817, v10818, v10819)
  t551 = extract<63:56>(v12492)
  t552 = extract<55:48>(v12492)
  t553 = extract<47:40>(v12492)
  t554 = extract<39:32>(v12492)
  t555 = extract<31:24>(v12492)
  t556 = extract<23:16>(v12492)
  t557 = extract<15:8>(v12492)
  t558 = (v14087 - v14094)
  t559 = (extract<31:0>(v14113) & extract<31:0>(v14036))
  t560 = extract<63:56>(v14585)
  t561 = extract<55:48>(v14585)
  t562 = extract<47:40>(v14585)
  t563 = extract<39:32>(v14585)
  t564 = extract<31:24>(v14585)
  t565 = extract<23:16>(v14585)
  t566 = extract<15:8>(v14585)
  t567 = extract<63:56>(v14651)
  t568 = extract<55:48>(v14651)
  t569 = extract<47:40>(v14651)
  t570 = extract<39:32>(v14651)
  t571 = extract<31:24>(v14651)
  t572 = extract<23:16>(v14651)
  t573 = extract<15:8>(v14651)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141d09590: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1423c3d25: mov rbp, rsp
    rbp = v2796;

    // 0x1423c3d2f: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x1423c3d3b: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x1423c3d47: mov r14, qword ptr [r12 + 0x1a8]
    r14 = v2757;

    // 0x1423c3d5c: mov r13, rax
    r13 = v2848;

    // 0x1423c3d69: sub r11, rcx
    r11 = t1;

    // 0x1423c3d79: mov rsi, rcx
    rsi = v2867;

    // 0x1423c3d7c: mov r10, rcx
    r10 = v2867;

    // 0x1423c3d7f: xor rsi, rax
    rsi = v2869;

    // 0x1423c3d86: mov rcx, rsi
    rcx = v2882;

    // 0x1423c3d8d: mov rdx, rsi
    rdx = v2882;

    // 0x1423c3daf: mov rsi, r10
    rsi = v2873;

    // 0x1423c3db2: xor r10, rdi
    r10 = v2924;

    // 0x1423c3db9: mov rcx, r10
    rcx = v2935;

    // 0x1423c3dc0: mov rbx, r10
    rbx = v2935;

    // 0x1423c3dc7: lea rax, [r11 + r8]
    rax = t2;

    // 0x1423c3dce: sub rax, r13
    rax = t3;

    // 0x1423c3e04: mov rdi, rsi
    rdi = v2926;

    // 0x1423c3e0b: xor rdi, rdx
    rdi = v3030;

    // 0x1423c3e12: mov rcx, rdi
    rcx = v3052;

    // 0x1423c3e19: mov r10, rdi
    r10 = v3052;

    // 0x1423c3e56: mov rdi, rsi
    rdi = v2926;

    // 0x1423c3e59: xor rdi, rdx
    rdi = v3137;

    // 0x1423c3e60: mov rcx, rdi
    rcx = v3148;

    // 0x1423c3e67: mov r10, rdi
    r10 = v3148;

    // 0x1423c3ea5: imul rax, rsi
    rax = v2966;

    // 0x1423c3ee5: mov r15, r14
    r15 = v2844;

    // 0x1423c3ef8: lea r10, [r11 + rdx]
    r10 = t4;

    // 0x1423c3f03: sub r10, r13
    r10 = t5;

    // 0x1423c3f06: mov rdi, rax
    rdi = v3244;

    // 0x1423c3f09: sub r10, rax
    r10 = t6;

    // 0x1423c3f1d: add rax, qword ptr [rbp - 0x30]
    rax = t7;

    // 0x1423c3f21: add rax, r13
    rax = t8;

    // 0x1423c3f2b: add rdi, rax
    rdi = t9;

    // 0x1423c3f67: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x1423c3f96: imul r8, rsi
    r8 = v3538;

    // 0x1423c3faa: add rax, r14
    rax = v3578;

    // 0x1423c3fbe: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x1423c3fe1: mov rdx, qword ptr [r12 + 0x1a0]
    rdx = v2742;

    // 0x1423c3fe9: mov rsi, r12
    rsi = v2673;

    // 0x1423c3ff6: mov rdi, rdx
    rdi = v3656;

    // 0x1423c4000: mov rcx, rdi
    rcx = v3671;

    // 0x1423c4007: mov rax, rdi
    rax = v3671;

    // 0x1423c401e: mov r15, rdx
    r15 = v3656;

    // 0x1423c4028: mov rcx, r15
    rcx = v3718;

    // 0x1423c402f: mov rdi, r15
    rdi = v3718;

    // 0x1423c404e: mov r14, rdx
    r14 = v3656;

    // 0x1423c4058: mov rcx, r14
    rcx = v3773;

    // 0x1423c405f: mov r13, r14
    r13 = v3773;

    // 0x1423c408a: mov r14, rdx
    r14 = v3656;

    // 0x1423c4094: mov rcx, r14
    rcx = v3840;

    // 0x1423c409b: mov r13, r14
    r13 = v3840;

    // 0x1423c40bc: add r11, qword ptr [r12 + 0x48]
    r11 = t10;

    // 0x1423c40fa: mov rcx, rdx
    rcx = v3968;

    // 0x1423c4101: mov r13, rdx
    r13 = v3968;

    // 0x1423c4127: mov rax, rdx
    rax = v4032;

    // 0x1423c4134: mov r12, qword ptr [rbp - 0x68]
    r12 = v2818;

    // 0x1423c4138: mov r15, r12
    r15 = v4038;

    // 0x1423c413b: xor r15, rdx
    r15 = v4036;

    // 0x1423c4142: mov rcx, r15
    rcx = v4049;

    // 0x1423c4149: mov rdi, r15
    rdi = v4049;

    // 0x1423c416b: mov r15, r12
    r15 = v4038;

    // 0x1423c416e: xor r15, r14
    r15 = v4107;

    // 0x1423c4175: mov rcx, r15
    rcx = v4118;

    // 0x1423c417c: mov rdx, r15
    rdx = v4118;

    // 0x1423c41a7: mov r15, r12
    r15 = v4038;

    // 0x1423c41aa: xor r15, rdi
    r15 = v4174;

    // 0x1423c41b1: mov rcx, r15
    rcx = v4185;

    // 0x1423c41b8: mov r13, r15
    r13 = v4185;

    // 0x1423c4201: mov r9, r12
    r9 = v4038;

    // 0x1423c4204: xor r9, r14
    r9 = v4267;

    // 0x1423c420b: mov rcx, r9
    rcx = v4278;

    // 0x1423c4212: mov r13, r9
    r13 = v4278;

    // 0x1423c4223: mov rax, qword ptr [rsi]
    rax = v2710;

    // 0x1423c422a: mov rax, qword ptr [rsi + 8]
    rax = v2048;

    // 0x1423c4235: mov rax, qword ptr [rsi + 0x30]
    rax = v2050;

    // 0x1423c4240: mov rax, qword ptr [rsi + 0x50]
    rax = v2054;

    // 0x1423c4267: mov rax, qword ptr [rsi + 0x170]
    rax = v2049;

    // 0x1423c4275: mov rax, qword ptr [rsi + 0x198]
    rax = v2729;

    // 0x1423c4283: mov rax, qword ptr [rbp - 0x28]
    rax = v3404;

    // 0x1423c42a9: mov r11, rcx
    r11 = v4478;

    // 0x1423c42b6: mov r9, r12
    r9 = v4038;

    // 0x1423c42b9: mov r14, r12
    r14 = v4038;

    // 0x1423c42bc: xor r9, rax
    r9 = v4482;

    // 0x1423c42c3: mov rcx, r9
    rcx = v4495;

    // 0x1423c42ca: mov r10, r9
    r10 = v4495;

    // 0x1423c42e5: sub r10, r8
    r10 = v4553;

    // 0x1423c42f9: add rdx, r8
    rdx = v4241;

    // 0x1423c4306: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2926;

    // 0x1423c430a: xor rsi, rax
    rsi = v4590;

    // 0x1423c4311: mov rcx, rsi
    rcx = v4601;

    // 0x1423c4318: mov rdi, rsi
    rdi = v4601;

    // 0x1423c4333: mov r12, qword ptr [rbp - 0x50]
    r12 = v3321;

    // 0x1423c434f: sub r15, rdx
    r15 = v4683;

    // 0x1423c4352: imul r15, rax
    r15 = v4685;

    // 0x1423c4356: mov rax, rdi
    rax = v4641;

    // 0x1423c4359: sub rax, rdx
    rax = v4697;

    // 0x1423c4369: mov r8, r14
    r8 = v4486;

    // 0x1423c436c: xor r8, rdi
    r8 = v4715;

    // 0x1423c4373: mov rcx, r8
    rcx = v4726;

    // 0x1423c437a: mov rsi, r8
    rsi = v4726;

    // 0x1423c4391: mov r9, rcx
    r9 = v4757;

    // 0x1423c43a5: mov r8, r14
    r8 = v4486;

    // 0x1423c43a8: xor r8, rdi
    r8 = v4778;

    // 0x1423c43af: mov rcx, r8
    rcx = v4789;

    // 0x1423c43b6: mov rax, r8
    rax = v4789;

    // 0x1423c43e1: mov r8, r14
    r8 = v4486;

    // 0x1423c43e4: xor r8, rsi
    r8 = v4845;

    // 0x1423c43eb: mov rcx, r8
    rcx = v4856;

    // 0x1423c43f2: mov rbx, r8
    rbx = v4856;

    // 0x1423c441c: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3237;

    // 0x1423c4427: imul r9, rcx
    r9 = v4765;

    // 0x1423c4443: mov r8, r14
    r8 = v4486;

    // 0x1423c4446: xor r8, rdi
    r8 = v4969;

    // 0x1423c444d: mov rcx, r8
    rcx = v4980;

    // 0x1423c4454: mov rbx, r8
    rbx = v4980;

    // 0x1423c4484: mov r11, rcx
    r11 = v5061;

    // 0x1423c4491: mov r8, r14
    r8 = v4486;

    // 0x1423c4494: xor r8, rdi
    r8 = v5065;

    // 0x1423c449b: mov rcx, r8
    rcx = v5076;

    // 0x1423c44a2: mov rbx, r8
    rbx = v5076;

    // 0x1423c44c1: sub rbx, rdx
    rbx = v5136;

    // 0x1423c44ed: add rax, rdx
    rax = v5192;

    // 0x1423c44f0: add rax, rdi
    rax = v5205;

    // 0x1423c450a: mov r9, r14
    r9 = v4486;

    // 0x1423c450d: mov rbx, r14
    rbx = v4486;

    // 0x1423c4510: xor rbx, r8
    rbx = v5231;

    // 0x1423c4517: mov rcx, rbx
    rcx = v5244;

    // 0x1423c451e: mov rax, rbx
    rax = v5244;

    // 0x1423c4535: xor r14, rbx
    r14 = v5280;

    // 0x1423c453c: mov rcx, r14
    rcx = v5289;

    // 0x1423c4543: mov r13, r14
    r13 = v5289;

    // 0x1423c4593: mov r14, r9
    r14 = v5233;

    // 0x1423c4596: xor r14, r8
    r14 = v5394;

    // 0x1423c459d: mov rcx, r14
    rcx = v5405;

    // 0x1423c45a4: mov rbx, r14
    rbx = v5405;

    // 0x1423c45b8: mov r13, qword ptr [rbp - 0x48]
    r13 = v3586;

    // 0x1423c45bc: mov r12, qword ptr [rbp - 0x40]
    r12 = v3637;

    // 0x1423c45f4: mov r11, r9
    r11 = v5233;

    // 0x1423c45f7: xor r11, r8
    r11 = v5504;

    // 0x1423c45fe: mov rcx, r11
    rcx = v5515;

    // 0x1423c4605: mov rbx, r11
    rbx = v5515;

    // 0x1423c463d: xor r9, r11
    r9 = v5590;

    // 0x1423c4644: mov rcx, r9
    rcx = v5599;

    // 0x1423c464b: mov r8, r9
    r8 = v5599;

    // 0x1423c4666: mov rax, r8
    rax = v5646;

    // 0x1423c4669: sub rax, rdx
    rax = v5664;

    // 0x1423c4676: sub rax, rdi
    rax = v5682;

    // 0x1423c4679: sub rax, r10
    rax = v5690;

    // 0x1423c4689: add rdx, qword ptr [rbp - 0x78]
    rdx = v4318;

    // 0x1423c4694: add rdx, rdi
    rdx = v5724;

    // 0x1423c4697: add rdx, r10
    rdx = v5732;

    // 0x1423c46ab: add rax, r9
    rax = v5750;

    // 0x1423c46ae: mov r15, rax
    r15 = v5762;

    // 0x1423c46bf: add rdi, qword ptr [rbp - 0x30]
    rdi = t11;

    // 0x1423c46c3: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3206;

    // 0x1423c46ca: or rcx, qword ptr [rbp - 0x130]
    rcx = v3001;

    // 0x1423c46db: mov r11, qword ptr [rbp - 0x50]
    r11 = v3321;

    // 0x1423c46e2: mov rax, rdi
    rax = v5785;

    // 0x1423c46e5: mov r8, qword ptr [rbp - 0xb8]
    r8 = v4331;

    // 0x1423c46ec: sub rax, r8
    rax = t12;

    // 0x1423c46ef: add rax, r10
    rax = t13;

    // 0x1423c46f2: or rcx, qword ptr [rbp - 0x120]
    rcx = v3108;

    // 0x1423c46fc: or rsi, qword ptr [rbp - 0x98]
    rsi = v5344;

    // 0x1423c470c: mov r13, qword ptr [rbp - 0x70]
    r13 = v4665;

    // 0x1423c4725: imul rdx, r8
    rdx = t14;

    // 0x1423c4729: sub rdx, rax
    rdx = v5882;

    // 0x1423c4730: add rdx, rax
    rdx = v5876;

    // 0x1423c4733: add rdx, r8
    rdx = v5815;

    // 0x1423c4743: mov r8, qword ptr [rbp - 0xc8]
    r8 = v4344;

    // 0x1423c474a: sub rax, r8
    rax = t15;

    // 0x1423c4757: add r9, rax
    r9 = t16;

    // 0x1423c4768: imul r11, r8
    r11 = t17;

    // 0x1423c476c: sub r11, r9
    r11 = v5949;

    // 0x1423c4773: add r11, r9
    r11 = v5943;

    // 0x1423c4776: add r11, r8
    r11 = v5923;

    // 0x1423c4779: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v3896;

    // 0x1423c4780: sub rbx, qword ptr [rbp - 0x118]
    rbx = t18;

    // 0x1423c4787: mov al, byte ptr [rbp - 1]
    rax = t19;

    // 0x1423c478a: or al, cl
    rax = t19;

    // 0x1423c4790: mov rax, qword ptr [rbp - 0x38]
    rax = v4927;

    // 0x1423c479a: mov r12, qword ptr [rbp - 0xa8]
    r12 = v5043;

    // 0x1423c47a8: mov r12, qword ptr [rbp - 0xd0]
    r12 = v3658;

    // 0x1423c47bd: setne dl
    rdx = t20;

    // 0x1423c47c0: or dl, cl
    rdx = t20;

    // 0x1423c47c8: or r9, rsi
    r9 = v6068;

    // 0x1423c47cb: imul r9, rbx
    r9 = v5983;

    // 0x1423c47cf: add r9, qword ptr [rbp - 0x128]
    r9 = t21;

    // 0x1423c47db: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4357;

    // 0x1423c47e2: sub rdi, rcx
    rdi = t22;

    // 0x1423c47e5: add rdi, r10
    rdi = t23;

    // 0x1423c47f6: imul r9, rcx
    r9 = t24;

    // 0x1423c47fa: sub r9, rdi
    r9 = v6129;

    // 0x1423c4805: add r9, rdi
    r9 = v6123;

    // 0x1423c4808: add r9, rcx
    r9 = v6105;

    // 0x1423c481e: mov r15, qword ptr [rbp - 0xc0]
    r15 = v4409;

    // 0x1423c4829: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2818;

    // 0x1423c482d: sub rdi, rcx
    rdi = v6189;

    // 0x1423c4835: sub r15, rcx
    r15 = v6187;

    // 0x1423c4838: sub r15, rdi
    r15 = v6207;

    // 0x1423c4840: add r15, rdi
    r15 = v6203;

    // 0x1423c484b: sub rcx, r15
    rcx = v6237;

    // 0x1423c4851: mov r9, r15
    r9 = v6249;

    // 0x1423c4858: add rdi, r9
    rdi = v6259;

    // 0x1423c485b: sub rcx, r9
    rcx = v6241;

    // 0x1423c485e: sub r15, r9
    r15 = v6249;

    // 0x1423c4865: add rdi, rcx
    rdi = v6287;

    // 0x1423c4868: sub r15, rcx
    r15 = v6279;

    // 0x1423c486b: or rsi, qword ptr [rbp - 0x10]
    rsi = v5107;

    // 0x1423c4873: add r15, rdi
    r15 = v6291;

    // 0x1423c4876: mov rax, qword ptr [rbp - 0xe0]
    rax = v4383;

    // 0x1423c488e: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v4370;

    // 0x1423c48d8: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3321;

    // 0x1423c48ea: or rax, rdi
    rax = v6456;

    // 0x1423c48f4: or rdx, rcx
    rdx = v6465;

    // 0x1423c48f7: add rax, qword ptr [rbp - 0x108]
    rax = v3452;

    // 0x1423c492a: mov r9, qword ptr [rbp - 0x100]
    r9 = v4396;

    // 0x1423c4931: sub rax, r9
    rax = t25;

    // 0x1423c493e: add rdx, rax
    rdx = t26;

    // 0x1423c494f: imul rax, r9
    rax = t27;

    // 0x1423c4953: sub rax, rdx
    rax = v6565;

    // 0x1423c4956: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5842;

    // 0x1423c495e: add rax, rdx
    rax = v6559;

    // 0x1423c4961: add rax, r9
    rax = v6539;

    // 0x1423c49d5: mov r15, qword ptr [rbp - 0x78]
    r15 = v4318;

    // 0x1423c4a93: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4078;

    // 0x1423c4aa5: add rax, rsi
    rax = v6991;

    // 0x1423c4aad: sub rsi, rax
    rsi = v6987;

    // 0x1423c4aba: add rdi, rsi
    rdi = v7013;

    // 0x1423c4abd: imul rdi, qword ptr [rbp - 0x70]
    rdi = v7015;

    // 0x1423c4ad6: imul r9, qword ptr [rbp - 0x38]
    r9 = v7041;

    // 0x1423c4af0: sub rsi, r8
    rsi = v7053;

    // 0x1423c4b04: add rdx, qword ptr [rbp - 0x148]
    rdx = v3614;

    // 0x1423c4b0b: add rdx, rax
    rdx = v7097;

    // 0x1423c4b14: add rdx, r8
    rdx = v7121;

    // 0x1423c4b17: add rdx, r10
    rdx = v7129;

    // 0x1423c4b32: pop rbp
    rbp = v2057;

    // 0x1426ba52a: mov rbp, rsp
    rbp = v7176;

    // 0x1426ba534: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x1426ba540: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x1426ba5ad: add rax, rdi
    rax = t28;

    // 0x1426ba5b7: sub rcx, rax
    rcx = t29;

    // 0x1426ba5c4: add r13, rcx
    r13 = t30;

    // 0x1426ba5dd: mov rsi, rdx
    rsi = v7372;

    // 0x1426ba5f8: mov rdx, r9
    rdx = v7198;

    // 0x1426ba5fb: sub rdx, rax
    rdx = t31;

    // 0x1426ba5fe: add rdx, rcx
    rdx = t32;

    // 0x1426ba601: sub rdx, r13
    rdx = v7417;

    // 0x1426ba60e: add rcx, rdx
    rcx = t33;

    // 0x1426ba611: add r13, rax
    r13 = v7323;

    // 0x1426ba614: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v6318;

    // 0x1426ba624: add r13, rcx
    r13 = v7443;

    // 0x1426ba62c: mov r15, rdx
    r15 = v7451;

    // 0x1426ba655: mov r12, r8
    r12 = v7521;

    // 0x1426ba667: add r12, rax
    r12 = v7545;

    // 0x1426ba671: mov r10, r14
    r10 = v7568;

    // 0x1426ba678: add r10, r12
    r10 = v7560;

    // 0x1426ba6b9: mov r11, rsi
    r11 = v7598;

    // 0x1426ba708: add rdx, rax
    rdx = v7787;

    // 0x1426ba70f: mov rax, qword ptr [rbp - 0x38]
    rax = v7451;

    // 0x1426ba71e: add rax, r8
    rax = v7803;

    // 0x1426ba721: add rax, rdx
    rax = v7795;

    // 0x1426ba728: add r14, rax
    r14 = v7831;

    // 0x1426ba732: mov rax, rsi
    rax = v7598;

    // 0x1426ba74c: mov rdx, rsi
    rdx = v7598;

    // 0x1426ba7b0: mov rax, rcx
    rax = v8084;

    // 0x1426ba7b3: mov rdx, qword ptr [rbp - 0x68]
    rdx = v7503;

    // 0x1426ba7dc: add rax, rcx
    rax = v8134;

    // 0x1426ba7e9: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6022;

    // 0x1426ba7fc: mov rdx, qword ptr [rcx]
    rdx = v5770;

    // 0x1426ba803: mov rdx, qword ptr [rcx + 8]
    rdx = v5906;

    // 0x1426ba80b: mov rdx, qword ptr [rcx + 0x48]
    rdx = v6086;

    // 0x1426ba813: mov rdx, qword ptr [rcx + 0x50]
    rdx = v6164;

    // 0x1426ba81b: mov rdx, qword ptr [rcx + 0x88]
    rdx = v2058;

    // 0x1426ba829: mov rdx, qword ptr [rcx + 0xc0]
    rdx = v2390;

    // 0x1426ba834: mov rdx, qword ptr [rcx + 0x100]
    rdx = v2055;

    // 0x1426ba842: mov rdx, qword ptr [rcx + 0x150]
    rdx = v2403;

    // 0x1426ba850: mov rdx, qword ptr [rcx + 0x158]
    rdx = v2059;

    // 0x1426ba88a: mov r12, qword ptr [rbp - 0x10]
    r12 = v7224;

    // 0x1426ba891: mov r15, qword ptr [rbp - 0x50]
    r15 = v7198;

    // 0x1426ba89f: mov rax, r13
    rax = v8325;

    // 0x1426ba8b2: mov rbx, qword ptr [rbp - 0x28]
    rbx = v7310;

    // 0x1426ba8bd: add rdi, rcx
    rdi = v8359;

    // 0x1426ba8cd: mov rcx, r13
    rcx = v8325;

    // 0x1426ba8e7: add rax, rdx
    rax = v8408;

    // 0x1426ba8f7: mov rcx, r13
    rcx = v8325;

    // 0x1426ba911: add r11, rdx
    r11 = v8457;

    // 0x1426ba921: mov rcx, r13
    rcx = v8325;

    // 0x1426ba93b: add r10, rdx
    r10 = v8506;

    // 0x1426ba94b: mov rcx, r13
    rcx = v8325;

    // 0x1426ba965: add r8, rdx
    r8 = v8555;

    // 0x1426ba97c: mov rcx, r13
    rcx = v8325;

    // 0x1426ba996: add r8, rdx
    r8 = v8615;

    // 0x1426ba9cb: mov r8, r9
    r8 = v8295;

    // 0x1426ba9d5: mov rcx, r8
    rcx = v8684;

    // 0x1426ba9dc: mov rbx, r8
    rbx = v8684;

    // 0x1426ba9e9: add r14, rdx
    r14 = v8713;

    // 0x1426ba9fa: mov r13, rbx
    r13 = v8747;

    // 0x1426baa07: mov r8, r9
    r8 = v8295;

    // 0x1426baa11: mov rcx, r8
    rcx = v8764;

    // 0x1426baa18: mov rsi, r8
    rsi = v8764;

    // 0x1426baa2c: mov r14, r9
    r14 = v8295;

    // 0x1426baa36: mov rcx, r14
    rcx = v8804;

    // 0x1426baa3d: mov r15, r14
    r15 = v8804;

    // 0x1426baa8b: mov r14, r9
    r14 = v8295;

    // 0x1426baa95: mov rcx, r14
    rcx = v8920;

    // 0x1426baa9c: mov r15, r14
    r15 = v8920;

    // 0x1426baad8: mov rcx, r9
    rcx = v9002;

    // 0x1426baadf: mov r14, r9
    r14 = v9002;

    // 0x1426bab3e: mov r8, rsi
    r8 = v9100;

    // 0x1426bab4b: mov rdi, rcx
    rdi = v9098;

    // 0x1426bab4e: mov r11, rcx
    r11 = v9098;

    // 0x1426bab51: xor rdi, rax
    rdi = v9104;

    // 0x1426bab58: mov rcx, rdi
    rcx = v9117;

    // 0x1426bab5f: mov rsi, rdi
    rsi = v9117;

    // 0x1426bab6c: mov r9, r8
    r9 = v9146;

    // 0x1426bab84: mov rdi, r11
    rdi = v9108;

    // 0x1426bab87: mov r14, r11
    r14 = v9108;

    // 0x1426bab8a: xor rdi, rax
    rdi = v9177;

    // 0x1426bab91: mov rcx, rdi
    rcx = v9190;

    // 0x1426bab98: mov r8, rdi
    r8 = v9190;

    // 0x1426babc6: sub rax, rdx
    rax = v9256;

    // 0x1426babc9: imul rax, rcx
    rax = v9258;

    // 0x1426babf4: mov r9, r11
    r9 = v9108;

    // 0x1426babf7: xor r9, r8
    r9 = v9306;

    // 0x1426babfe: mov rcx, r9
    rcx = v9317;

    // 0x1426bac05: mov r11, r9
    r11 = v9317;

    // 0x1426bac3e: mov r15, r14
    r15 = v9181;

    // 0x1426bac48: mov r11, r14
    r11 = v9181;

    // 0x1426bac4b: xor r11, r8
    r11 = v9400;

    // 0x1426bac52: mov rcx, r11
    rcx = v9424;

    // 0x1426bac59: mov r14, r11
    r14 = v9424;

    // 0x1426bac8d: mov r11, rcx
    r11 = v9502;

    // 0x1426bac9e: mov r8, r15
    r8 = v9402;

    // 0x1426baca1: xor r8, rdi
    r8 = v9522;

    // 0x1426baca8: mov rcx, r8
    rcx = v9533;

    // 0x1426bacaf: mov r9, r8
    r9 = v9533;

    // 0x1426bacca: add rax, rdx
    rax = v9266;

    // 0x1426baccd: mov rcx, r9
    rcx = v9573;

    // 0x1426bacee: mov r8, qword ptr [rbp - 0x30]
    r8 = v8178;

    // 0x1426bacf2: mov rdi, r8
    rdi = v9625;

    // 0x1426bacf5: xor rdi, rsi
    rdi = t34;

    // 0x1426bacf8: imul rdi, rsi
    rdi = t35;

    // 0x1426bacfc: mov rcx, rdi
    rcx = v9636;

    // 0x1426bacff: shr rcx, 0x3c
    rcx = t36;

    // 0x1426bad03: mov rdx, rdi
    rdx = v9636;

    // 0x1426bad06: shr rdx, 0x20
    rdx = t37;

    // 0x1426bad0a: shr rdx, cl
    rdx = t38;

    // 0x1426bad0d: add rbx, rax
    rbx = v9591;

    // 0x1426bad10: xor rdx, rdi
    rdx = t39;

    // 0x1426bad13: imul rdx, rsi
    rdx = t40;

    // 0x1426bad21: mov rsi, r8
    rsi = v9625;

    // 0x1426bad24: mov r11, r8
    r11 = v9625;

    // 0x1426bad27: xor rsi, rax
    rsi = t41;

    // 0x1426bad2a: imul rsi, rax
    rsi = t42;

    // 0x1426bad2e: mov rcx, rsi
    rcx = v9697;

    // 0x1426bad31: shr rcx, 0x3c
    rcx = t43;

    // 0x1426bad35: mov r8, rsi
    r8 = v9697;

    // 0x1426bad38: shr r8, 0x20
    r8 = t44;

    // 0x1426bad3c: shr r8, cl
    r8 = t45;

    // 0x1426bad3f: xor r8, rsi
    r8 = t46;

    // 0x1426bad42: imul r8, rax
    r8 = t47;

    // 0x1426bad6b: xor r8, rdx
    r8 = t48;

    // 0x1426bad7d: sete cl
    rcx = t49;

    // 0x1426bad80: mov edi, ecx
    rdi = t50;

    // 0x1426bad92: mov rsi, r11
    rsi = v9688;

    // 0x1426bad95: mov r15, r11
    r15 = v9688;

    // 0x1426bad98: xor rsi, rax
    rsi = t51;

    // 0x1426bad9b: imul rsi, rax
    rsi = t52;

    // 0x1426bad9f: mov rcx, rsi
    rcx = v9824;

    // 0x1426bada2: shr rcx, 0x3c
    rcx = t53;

    // 0x1426bada6: mov r8, rsi
    r8 = v9824;

    // 0x1426bada9: shr r8, 0x20
    r8 = t54;

    // 0x1426badad: shr r8, cl
    r8 = t55;

    // 0x1426badb0: xor r8, rsi
    r8 = t56;

    // 0x1426badb3: imul r8, rax
    r8 = t57;

    // 0x1426badb7: xor r8, rdx
    r8 = t58;

    // 0x1426badc9: sete cl
    rcx = t59;

    // 0x1426badcc: mov r11d, ecx
    r11 = t60;

    // 0x1426baddf: mov rsi, r15
    rsi = v9815;

    // 0x1426bade2: xor rsi, rax
    rsi = t61;

    // 0x1426bade5: imul rsi, rax
    rsi = t62;

    // 0x1426bade9: mov rcx, rsi
    rcx = v9911;

    // 0x1426badec: shr rcx, 0x3c
    rcx = t63;

    // 0x1426badf0: mov r8, rsi
    r8 = v9911;

    // 0x1426badf3: shr r8, 0x20
    r8 = t64;

    // 0x1426badf7: shr r8, cl
    r8 = t65;

    // 0x1426badfa: xor r8, rsi
    r8 = t66;

    // 0x1426badfd: imul r8, rax
    r8 = t67;

    // 0x1426bae01: xor r8, rdx
    r8 = t68;

    // 0x1426bae16: sete cl
    rcx = t69;

    // 0x1426bae1f: mov eax, r11d
    rax = t60;

    // 0x1426bae22: and al, dil
    rax = t70;

    // 0x1426bae28: movzx eax, al
    rax = t71;

    // 0x1426bae2d: mov r8, rcx
    r8 = v9999;

    // 0x1426bae41: mov rsi, r15
    rsi = v9815;

    // 0x1426bae44: xor rsi, rax
    rsi = t72;

    // 0x1426bae47: imul rsi, rax
    rsi = t73;

    // 0x1426bae4b: mov rcx, rsi
    rcx = v10030;

    // 0x1426bae4e: shr rcx, 0x3c
    rcx = t74;

    // 0x1426bae52: mov rdi, rsi
    rdi = v10030;

    // 0x1426bae55: shr rdi, 0x20
    rdi = t75;

    // 0x1426bae59: shr rdi, cl
    rdi = t76;

    // 0x1426bae5c: xor rdi, rsi
    rdi = t77;

    // 0x1426bae5f: imul rdi, rax
    rdi = t78;

    // 0x1426bae63: xor rdi, rdx
    rdi = t79;

    // 0x1426bae6d: mov rax, rdi
    rax = v10070;

    // 0x1426bae70: sub rax, rbx
    rax = t80;

    // 0x1426bae73: sub rax, r9
    rax = v10090;

    // 0x1426bae80: add rdx, rax
    rdx = t81;

    // 0x1426bae8d: mov r13, qword ptr [rbp - 0x18]
    r13 = v8204;

    // 0x1426bae91: mov rax, r13
    rax = v10118;

    // 0x1426bae94: xor rax, rsi
    rax = t82;

    // 0x1426bae97: imul rax, rsi
    rax = t83;

    // 0x1426bae9b: mov rcx, rax
    rcx = v10129;

    // 0x1426bae9e: shr rcx, 0x3c
    rcx = t84;

    // 0x1426baea2: mov r14, rax
    r14 = v10129;

    // 0x1426baea5: shr r14, 0x20
    r14 = t85;

    // 0x1426baea9: shr r14, cl
    r14 = t86;

    // 0x1426baeac: xor r14, rax
    r14 = t87;

    // 0x1426baeb9: mov r12, r13
    r12 = v10118;

    // 0x1426baebc: xor r12, r15
    r12 = t88;

    // 0x1426baebf: imul r12, r15
    r12 = t89;

    // 0x1426baec3: mov rcx, r12
    rcx = v10176;

    // 0x1426baec6: shr rcx, 0x3c
    rcx = t90;

    // 0x1426baeca: mov rax, r12
    rax = v10176;

    // 0x1426baecd: shr rax, 0x20
    rax = t91;

    // 0x1426baed1: shr rax, cl
    rax = t92;

    // 0x1426baed4: imul r14, rsi
    r14 = t93;

    // 0x1426baed8: xor rax, r12
    rax = t94;

    // 0x1426baedb: imul rax, r15
    rax = t95;

    // 0x1426baee3: mov r11, qword ptr [rbp - 0xc0]
    r11 = v7372;

    // 0x1426baef4: add rdi, rbx
    rdi = v9665;

    // 0x1426baf12: xor r14, rax
    r14 = t96;

    // 0x1426baf30: mov r15, r13
    r15 = v10118;

    // 0x1426baf33: xor r15, r14
    r15 = t97;

    // 0x1426baf36: imul r15, r14
    r15 = t98;

    // 0x1426baf3a: mov rcx, r15
    rcx = v10304;

    // 0x1426baf3d: shr rcx, 0x3c
    rcx = t99;

    // 0x1426baf41: mov r12, r15
    r12 = v10304;

    // 0x1426baf44: shr r12, 0x20
    r12 = t100;

    // 0x1426baf48: shr r12, cl
    r12 = t101;

    // 0x1426baf4b: xor r12, r15
    r12 = t102;

    // 0x1426baf4e: imul r12, r14
    r12 = t103;

    // 0x1426baf52: xor r12, rax
    r12 = t104;

    // 0x1426baf62: sete r8b
    r8 = t105;

    // 0x1426baf74: mov r15, r13
    r15 = v10118;

    // 0x1426baf77: xor r15, r14
    r15 = t106;

    // 0x1426baf7a: imul r15, r14
    r15 = t107;

    // 0x1426baf7e: mov rcx, r15
    rcx = v10378;

    // 0x1426baf81: shr rcx, 0x3c
    rcx = t108;

    // 0x1426baf85: mov r12, r15
    r12 = v10378;

    // 0x1426baf88: shr r12, 0x20
    r12 = t109;

    // 0x1426baf8c: shr r12, cl
    r12 = t110;

    // 0x1426baf8f: xor r12, r15
    r12 = t111;

    // 0x1426baf92: imul r12, r14
    r12 = t112;

    // 0x1426baf96: xor r12, rax
    r12 = t113;

    // 0x1426bafb8: sete r15b
    r15 = t114;

    // 0x1426bafca: xor r13, r10
    r13 = t115;

    // 0x1426bafcd: imul r13, r10
    r13 = t116;

    // 0x1426bafd1: mov rcx, r13
    rcx = v10465;

    // 0x1426bafd4: shr rcx, 0x3c
    rcx = t117;

    // 0x1426bafd8: mov r12, r13
    r12 = v10465;

    // 0x1426bafdb: shr r12, 0x20
    r12 = t118;

    // 0x1426bafdf: shr r12, cl
    r12 = t119;

    // 0x1426bafe2: xor r12, r13
    r12 = t120;

    // 0x1426bafe5: imul r12, r10
    r12 = t121;

    // 0x1426bafe9: xor r12, rax
    r12 = t122;

    // 0x1426baff3: mov rax, r12
    rax = v10505;

    // 0x1426baff6: sub rax, rbx
    rax = t123;

    // 0x1426baff9: sub rax, r9
    rax = v10525;

    // 0x1426baffc: sub rax, rdx
    rax = v10533;

    // 0x1426bafff: sub rax, rsi
    rax = v10541;

    // 0x1426bb00c: add rcx, rax
    rcx = t124;

    // 0x1426bb013: add rdi, rsi
    rdi = v10567;

    // 0x1426bb016: and r8b, byte ptr [rbp - 0x50]
    r8 = t125;

    // 0x1426bb01a: and r8b, r15b
    r8 = t126;

    // 0x1426bb01d: movzx eax, r8b
    rax = t127;

    // 0x1426bb028: mov rsi, rax
    rsi = v10601;

    // 0x1426bb03f: add rdi, rcx
    rdi = v10627;

    // 0x1426bb049: mov rcx, qword ptr [rbp - 0x80]
    rcx = v7899;

    // 0x1426bb051: mov rax, qword ptr [rbp - 0x90]
    rax = v7598;

    // 0x1426bb058: mov rdx, qword ptr [rbp - 0x30]
    rdx = v8178;

    // 0x1426bb05c: sub rax, rdx
    rax = t128;

    // 0x1426bb05f: add rax, rcx
    rax = v10667;

    // 0x1426bb062: mov r11, qword ptr [rbp - 0xd8]
    r11 = v10255;

    // 0x1426bb069: or rsi, r11
    rsi = v10683;

    // 0x1426bb077: add rax, rdx
    rax = v10665;

    // 0x1426bb07a: mov rcx, rax
    rcx = v10707;

    // 0x1426bb07d: mov rdx, qword ptr [rbp - 0x100]
    rdx = v9380;

    // 0x1426bb08b: mov r15, qword ptr [rbp - 0x78]
    r15 = v8191;

    // 0x1426bb08f: sub r15, qword ptr [rbp - 0x48]
    r15 = v10726;

    // 0x1426bb093: mov rax, qword ptr [rbp - 0x10]
    rax = v7224;

    // 0x1426bb09b: mov r13b, byte ptr [rbp - 0xa0]
    r13 = t129;

    // 0x1426bb0b6: mov rsi, qword ptr [rbp - 0x138]
    rsi = v8563;

    // 0x1426bb0cf: mov rsi, qword ptr [rbp - 0x130]
    rsi = v8623;

    // 0x1426bb0e8: mov rsi, qword ptr [rbp - 0x128]
    rsi = v8721;

    // 0x1426bb0f7: mov r9, qword ptr [rbp - 0x70]
    r9 = v6022;

    // 0x1426bb106: mov r8, qword ptr [rbp - 0xe8]
    r8 = v9999;

    // 0x1426bb10d: or r8, qword ptr [rbp - 0xf0]
    r8 = v9758;

    // 0x1426bb114: mov r14, qword ptr [rbp - 0x98]
    r14 = v8150;

    // 0x1426bb11b: mov rcx, qword ptr [rbp - 0x88]
    rcx = v8282;

    // 0x1426bb125: mov r10, qword ptr [rbp - 0x28]
    r10 = v9146;

    // 0x1426bb12d: add r14, rcx
    r14 = v10846;

    // 0x1426bb130: mov r12, qword ptr [rbp - 0x110]
    r12 = v9238;

    // 0x1426bb137: or r12, qword ptr [rbp - 0x40]
    r12 = v10870;

    // 0x1426bb145: mov rdx, qword ptr [rbp - 0x38]
    rdx = v7451;

    // 0x1426bb150: imul rsi, r12
    rsi = v10887;

    // 0x1426bb16c: add rax, rcx
    rax = v10905;

    // 0x1426bb16f: imul rax, r12
    rax = v10907;

    // 0x1426bb1ac: or r8, r11
    r8 = v10683;

    // 0x1426bb1af: or r8, qword ptr [rbp - 0xe0]
    r8 = v10601;

    // 0x1426bb1ba: or r8, rax
    r8 = v11022;

    // 0x1426bb1bd: mov rax, r15
    rax = v10728;

    // 0x1426bb1c4: add rax, qword ptr [rbp - 0x48]
    rax = v10437;

    // 0x1426bb1c8: mov rdi, r9
    rdi = v10809;

    // 0x1426bb1cf: mov rax, qword ptr [rbp - 0x18]
    rax = v8204;

    // 0x1426bb1d3: mov r13, qword ptr [rbp - 0x78]
    r13 = v10762;

    // 0x1426bb1d7: sub rax, r13
    rax = v11058;

    // 0x1426bb1de: add rax, r13
    rax = v11060;

    // 0x1426bb1e5: mov rax, qword ptr [rbp - 0x170]
    rax = v8217;

    // 0x1426bb1ec: mov r9, qword ptr [rbp - 0x150]
    r9 = v9181;

    // 0x1426bb1f3: sub rax, r9
    rax = v11093;

    // 0x1426bb1fa: add rax, r9
    rax = v11095;

    // 0x1426bb204: mov r9, qword ptr [rbp - 0xb0]
    r9 = v8084;

    // 0x1426bb215: add rax, rdx
    rax = v10960;

    // 0x1426bb218: sub r9, rdx
    r9 = v11140;

    // 0x1426bb223: add r9, rax
    r9 = v11148;

    // 0x1426bb22d: mov rax, qword ptr [rbp - 0x178]
    rax = v8243;

    // 0x1426bb234: mov r13, qword ptr [rbp - 0x80]
    r13 = v10779;

    // 0x1426bb238: sub rax, r13
    rax = v11187;

    // 0x1426bb23f: add rax, r13
    rax = v11189;

    // 0x1426bb249: mov rax, qword ptr [rbp - 0x180]
    rax = v8256;

    // 0x1426bb250: mov rcx, qword ptr [rbp - 0x158]
    rcx = v9068;

    // 0x1426bb257: sub rax, rcx
    rax = v11222;

    // 0x1426bb25e: add rax, rcx
    rax = v11224;

    // 0x1426bb268: mov rax, qword ptr [rbp - 0xa8]
    rax = v8269;

    // 0x1426bb26f: mov rcx, qword ptr [rbp - 0x160]
    rcx = v9083;

    // 0x1426bb276: sub rax, rcx
    rax = v11257;

    // 0x1426bb27d: add rax, rcx
    rax = v11259;

    // 0x1426bb291: add rcx, qword ptr [rbp - 0xb8]
    rcx = t130;

    // 0x1426bb2a2: mov rdx, qword ptr [rbp - 0x10]
    rdx = v7224;

    // 0x1426bb2a9: add rcx, rax
    rcx = t131;

    // 0x1426bb2b0: mov rax, qword ptr [rbp - 0x68]
    rax = v8230;

    // 0x1426bb2b4: mov r8, qword ptr [rbp - 0x20]
    r8 = v8165;

    // 0x1426bb342: mov rdx, qword ptr [rbp - 0x40]
    rdx = v9502;

    // 0x1426bb36f: mov r8d, dword ptr [rbp - 0xc8]
    r8 = t132;

    // 0x1426bb376: and r8d, dword ptr [rbp - 0xc4]
    r8 = t133;

    // 0x1426bb382: mov edi, dword ptr [rbp - 0xcc]
    rdi = t134;

    // 0x1426bb3a7: add r8, qword ptr [rbp - 0x140]
    r8 = t135;

    // 0x1426bb3b9: mov rsi, r14
    rsi = v11336;

    // 0x1426bb409: mov r9d, r8d
    r9 = t136;

    // 0x1426bb40c: sub r9d, r14d
    r9 = t137;

    // 0x1426bb40f: sub r9d, edx
    r9 = t138;

    // 0x1426bb412: sub r9d, r15d
    r9 = t138;

    // 0x1426bb43a: shr r8, 0x20
    r8 = t139;

    // 0x1426bb43e: sub r8d, r11d
    r8 = t140;

    // 0x1426bb441: sub r8d, r12d
    r8 = t141;

    // 0x1426bb444: sub r8d, r10d
    r8 = t141;

    // 0x1426bb461: mov al, byte ptr [rbp - 1]
    rax = t142;

    // 0x1426bb464: and al, byte ptr [rbp - 2]
    rax = t143;

    // 0x1426bb467: and al, byte ptr [rbp - 0x50]
    rax = t144;

    // 0x1426bb46a: movzx eax, al
    rax = t145;

    // 0x1426bb487: add rdx, qword ptr [rbp - 0x118]
    rdx = t146;

    // 0x1426bb493: mov rax, qword ptr [rbp - 0x38]
    rax = v11313;

    // 0x1426bb497: sub ecx, eax
    rcx = t147;

    // 0x1426bb49d: add ecx, eax
    rcx = t148;

    // 0x1426bb49f: mov rdi, qword ptr [rbp - 0x30]
    rdi = v10796;

    // 0x1426bb4a3: sub edi, ecx
    rdi = t149;

    // 0x1426bb4a5: imul edi, esi
    rdi = t149;

    // 0x1426bb4aa: sub esi, ecx
    rsi = t150;

    // 0x1426bb4ac: mov eax, edx
    rax = t151;

    // 0x1426bb4ae: sub eax, ecx
    rax = t152;

    // 0x1426bb4b0: add ecx, edi
    rcx = t153;

    // 0x1426bb4b2: sub esi, edi
    rsi = t154;

    // 0x1426bb4b4: sub eax, edi
    rax = t155;

    // 0x1426bb4bc: add ecx, esi
    rcx = t153;

    // 0x1426bb4be: sub eax, esi
    rax = t155;

    // 0x1426bb4c4: add eax, ecx
    rax = t153;

    // 0x1426bb4c6: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6022;

    // 0x1426bb4d0: mov rsi, qword ptr [rbp - 0x38]
    rsi = v11313;

    // 0x1426bb4d4: shr rsi, 0x20
    rsi = t156;

    // 0x1426bb4dd: sub eax, esi
    rax = t157;

    // 0x1426bb4e3: add eax, esi
    rax = t158;

    // 0x1426bb4e5: mov rcx, qword ptr [rbp - 0x30]
    rcx = v10796;

    // 0x1426bb4ed: sub ecx, eax
    rcx = t159;

    // 0x1426bb4ef: imul ecx, dword ptr [rbp - 0xa8]
    rcx = t159;

    // 0x1426bb4fa: sub ebx, eax
    rbx = t160;

    // 0x1426bb4fc: sub ebx, ecx
    rbx = t161;

    // 0x1426bb501: shr rdx, 0x20
    rdx = t162;

    // 0x1426bb505: sub edx, eax
    rdx = t163;

    // 0x1426bb507: add eax, ecx
    rax = t164;

    // 0x1426bb509: sub edx, ecx
    rdx = t165;

    // 0x1426bb50b: add eax, ebx
    rax = t164;

    // 0x1426bb50d: sub edx, ebx
    rdx = t165;

    // 0x1426bb513: add edx, eax
    rdx = t164;

    // 0x1426bb515: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6022;

    // 0x1426bb51f: mov rax, qword ptr [rbp - 0x58]
    rax = v11715;

    // 0x1426bb544: mov rax, qword ptr [rbp - 0x60]
    rax = v11419;

    // 0x1426bb548: mov rdx, qword ptr [rbp - 0x20]
    rdx = v11483;

    // 0x1426bb564: mov rax, qword ptr [rbp - 0x18]
    rax = v11462;

    // 0x1426bb572: mov r12, rcx
    r12 = v12235;

    // 0x1426bb58b: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v10964;

    // 0x1426bb592: mov rdi, qword ptr [rbp - 0x88]
    rdi = v10993;

    // 0x1426bb599: sub rcx, rdi
    rcx = v12376;

    // 0x1426bb5b1: sub rcx, rax
    rcx = v12380;

    // 0x1426bb5b4: mov rsi, rcx
    rsi = v12402;

    // 0x1426bb5cc: add rdx, qword ptr [rbp - 0x68]
    rdx = v8230;

    // 0x1426bb5d7: add rdx, rdi
    rdx = v12434;

    // 0x1426bb5da: add rdx, rax
    rdx = v12442;

    // 0x1426bb5dd: add rdx, rcx
    rdx = v12450;

    // 0x1426bb5fb: pop rbp
    rbp = v7171;

    // 0x14038d65a: mov rsp, r12
    rsp = v12360;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t166;
    zmm0 = t167;
    zmm0 = t168;
    zmm0 = t169;
    zmm0 = t170;
    zmm0 = t171;
    zmm0 = t172;

    // 0x14038d691: mov r12, rsp
    r12 = v13301;

    // 0x1400d2a6f: mov rbp, rsp
    rbp = v13393;

    // 0x1400d2a86: mov r8, qword ptr [r12 + 0x1a0]
    r8 = v13354;

    // 0x1400d2ab2: mov rdi, rsi
    rdi = v13452;

    // 0x1400d2ad9: mov r10, rcx
    r10 = v13485;

    // 0x1400d2ade: mov r9, rdx
    r9 = v13417;

    // 0x1400d2b0d: mov rbx, rdi
    rbx = v13454;

    // 0x1400d2b10: mov rdi, rax
    rdi = v13495;

    // 0x1400d2b13: mov rax, r9
    rax = v13497;

    // 0x1400d2b24: add rsi, rdi
    rsi = v13592;

    // 0x1400d2b27: add rax, rsi
    rax = v13596;

    // 0x1400d2b34: mov rdx, rax
    rdx = v13604;

    // 0x1400d2b44: mov rdi, rax
    rdi = v13604;

    // 0x1400d2b4a: add rdi, rdi
    rdi = v13627;

    // 0x1400d2b4d: add rcx, rax
    rcx = v13623;

    // 0x1400d2b50: mov r11, rcx
    r11 = v13642;

    // 0x1400d2b56: sub rcx, rdi
    rcx = v13642;

    // 0x1400d2b59: mov r9, rax
    r9 = v13604;

    // 0x1400d2b77: mov r10, qword ptr [r12 + 0xf8]
    r10 = v2053;

    // 0x1400d2ba1: mov rdx, r10
    rdx = v13721;

    // 0x1400d2ba4: xor rdx, rax
    rdx = t173;

    // 0x1400d2ba7: imul rdx, rax
    rdx = t174;

    // 0x1400d2bab: mov rcx, rdx
    rcx = v13780;

    // 0x1400d2bae: shr rcx, 0x3c
    rcx = t175;

    // 0x1400d2bb2: mov r11, rdx
    r11 = v13780;

    // 0x1400d2bb5: shr r11, 0x20
    r11 = t176;

    // 0x1400d2bb9: shr r11, cl
    r11 = t177;

    // 0x1400d2bc6: mov rdi, r10
    rdi = v13721;

    // 0x1400d2bc9: xor rdi, rsi
    rdi = t178;

    // 0x1400d2bcc: imul rdi, rsi
    rdi = t179;

    // 0x1400d2bd0: mov rcx, rdi
    rcx = v13820;

    // 0x1400d2bd3: shr rcx, 0x3c
    rcx = t180;

    // 0x1400d2bd7: mov r15, rdi
    r15 = v13820;

    // 0x1400d2bda: shr r15, 0x20
    r15 = t181;

    // 0x1400d2bde: shr r15, cl
    r15 = t182;

    // 0x1400d2be1: xor r11, rdx
    r11 = t183;

    // 0x1400d2be4: imul r11, rax
    r11 = t184;

    // 0x1400d2be8: xor r15, rdi
    r15 = t185;

    // 0x1400d2beb: imul r15, rsi
    r15 = t186;

    // 0x1400d2bef: xor r15, r11
    r15 = t187;

    // 0x1400d2bfc: add r14, r15
    r14 = t188;

    // 0x1400d2c09: mov rdx, r10
    rdx = v13721;

    // 0x1400d2c0c: xor rdx, rax
    rdx = t189;

    // 0x1400d2c0f: imul rdx, rax
    rdx = t190;

    // 0x1400d2c13: mov rcx, rdx
    rcx = v13899;

    // 0x1400d2c16: shr rcx, 0x3c
    rcx = t191;

    // 0x1400d2c1a: mov rsi, rdx
    rsi = v13899;

    // 0x1400d2c1d: shr rsi, 0x20
    rsi = t192;

    // 0x1400d2c21: shr rsi, cl
    rsi = t193;

    // 0x1400d2c24: xor rsi, rdx
    rsi = t194;

    // 0x1400d2c27: imul rsi, rax
    rsi = t195;

    // 0x1400d2c2b: xor rsi, r11
    rsi = t196;

    // 0x1400d2c38: xor rax, rsi
    rax = t197;

    // 0x1400d2c45: mov rsi, r10
    rsi = v13721;

    // 0x1400d2c48: xor rsi, rdx
    rsi = t198;

    // 0x1400d2c4b: imul rsi, rdx
    rsi = t199;

    // 0x1400d2c4f: mov rcx, rsi
    rcx = v13966;

    // 0x1400d2c52: shr rcx, 0x3c
    rcx = t200;

    // 0x1400d2c56: mov rdi, rsi
    rdi = v13966;

    // 0x1400d2c59: shr rdi, 0x20
    rdi = t201;

    // 0x1400d2c5d: shr rdi, cl
    rdi = t202;

    // 0x1400d2c60: xor rdi, rsi
    rdi = t203;

    // 0x1400d2c63: imul rdi, rdx
    rdi = t204;

    // 0x1400d2c67: xor rdi, r11
    rdi = t205;

    // 0x1400d2c74: xor rcx, rdi
    rcx = t206;

    // 0x1400d2c79: or rcx, rax
    rcx = t207;

    // 0x1400d2c7c: sete dl
    rdx = t208;

    // 0x1400d2c89: xor r10, rax
    r10 = t209;

    // 0x1400d2c8c: imul r10, rax
    r10 = t210;

    // 0x1400d2c90: mov rcx, r10
    rcx = v14047;

    // 0x1400d2c93: shr rcx, 0x3c
    rcx = t211;

    // 0x1400d2c97: mov rsi, r10
    rsi = v14047;

    // 0x1400d2c9a: shr rsi, 0x20
    rsi = t212;

    // 0x1400d2c9e: shr rsi, cl
    rsi = t213;

    // 0x1400d2ca1: xor rsi, r10
    rsi = t214;

    // 0x1400d2ca4: imul rsi, rax
    rsi = t215;

    // 0x1400d2ca8: xor rsi, r11
    rsi = t216;

    // 0x1400d2cc3: sete r10b
    r10 = t217;

    // 0x1400d2cc7: and r10d, edx
    r10 = t218;

    // 0x1400d2cd4: mov rsi, rax
    rsi = v14111;

    // 0x1400d2cd7: xor rsi, rdx
    rsi = v14123;

    // 0x1400d2cde: mov rcx, rsi
    rcx = v14134;

    // 0x1400d2ce5: mov r15, rsi
    r15 = v14134;

    // 0x1400d2cec: shr r15, cl
    r15 = v14149;

    // 0x1400d2cef: imul r10, r14
    r10 = t219;

    // 0x1400d2d04: mov rsi, rax
    rsi = v14111;

    // 0x1400d2d07: xor rsi, rdx
    rsi = v14178;

    // 0x1400d2d0e: mov rcx, rsi
    rcx = v14189;

    // 0x1400d2d15: mov rdi, rsi
    rdi = v14189;

    // 0x1400d2d40: mov rdi, rax
    rdi = v14111;

    // 0x1400d2d43: xor rdi, rdx
    rdi = v14245;

    // 0x1400d2d4a: mov rcx, rdi
    rcx = v14256;

    // 0x1400d2d51: mov r11, rdi
    r11 = v14256;

    // 0x1400d2d82: sub rdx, r10
    rdx = t220;

    // 0x1400d2d9a: mov r13, rax
    r13 = v14111;

    // 0x1400d2d9d: xor r13, rdi
    r13 = v14344;

    // 0x1400d2da4: mov rcx, r13
    rcx = v14355;

    // 0x1400d2dab: mov r11, r13
    r11 = v14355;

    // 0x1400d2de4: xor rax, rsi
    rax = v14439;

    // 0x1400d2deb: mov rcx, rax
    rcx = v14448;

    // 0x1400d2df2: mov r11, rax
    r11 = v14448;

    // 0x1400d2e06: sub r11, r10
    r11 = t221;

    // 0x1400d2e09: add r10, qword ptr [r12]
    r10 = t222;

    // 0x1400d2e0d: mov rax, qword ptr [r12 + 8]
    rax = v10715;

    // 0x1400d2e1a: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x1400d2e22: mov r15, qword ptr [r12 + 0x198]
    r15 = t223;

    // 0x1400d2e36: mov r8, qword ptr [rbp - 0x20]
    r8 = v13553;

    // 0x1400d2e45: sub r11, rdx
    r11 = v14495;

    // 0x1400d2e52: add rbx, r11
    rbx = t224;

    // 0x1400d2e55: add r10, rdx
    r10 = v14503;

    // 0x1400d2e62: add rdx, r10
    rdx = t225;

    // 0x1400d2e69: add rdx, rbx
    rdx = v14573;

    // 0x1400d2e6c: add rsi, rdx
    rsi = t226;

    // 0x1400d2e73: mov rdx, qword ptr [rbp - 0x18]
    rdx = v13419;

    // 0x1400d2e7c: sub rax, rdi
    rax = v14511;

    // 0x1400d2e85: or rdx, r13
    rdx = v14633;

    // 0x1400d2e88: imul rax, rdx
    rax = v14623;

    // 0x1400d2e8c: add rax, rdi
    rax = v14647;

    // 0x1400d2e94: mov rax, qword ptr [rbp - 0x28]
    rax = v13417;

    // 0x1400d2e9b: imul rax, rdx
    rax = v14672;

    // 0x1400d2eaa: or r13, r14
    r13 = v14314;

    // 0x1400d2ead: sub rcx, r15
    rcx = t227;

    // 0x1400d2eb4: add rcx, r15
    rcx = v14517;

    // 0x1400d2ed7: add rcx, rax
    rcx = v14747;

    // 0x1400d2eda: add rcx, rsi
    rcx = t228;

    // 0x1400d2ee1: pop rbp
    rbp = v12492;

    // 0x1403c52bb: mov rsp, r12
    rsp = v13310;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v14651;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5973;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = 0x0;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = 0x0;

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
    rax = v14684;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = 0x0;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v14722;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = 0x0;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = 0x0;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6591;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403c52cb: ret
    rsp = 0x7fff001ff310;

    // 0x1403c607c: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x60;
    *(uint64_t*)0x7fff001fee38 = 0x1403c6081;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t229;
    *(uint8_t*)0x7fff001fee4e = t230;
    *(uint8_t*)0x7fff001fee4d = t231;
    *(uint8_t*)0x7fff001fee4c = t232;
    *(uint8_t*)0x7fff001fee4b = t233;
    *(uint8_t*)0x7fff001fee4a = t234;
    *(uint8_t*)0x7fff001fee49 = t235;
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
    *(uint8_t*)0x7fff001fee77 = t236;
    *(uint8_t*)0x7fff001fee76 = t237;
    *(uint8_t*)0x7fff001fee75 = t238;
    *(uint8_t*)0x7fff001fee74 = t239;
    *(uint8_t*)0x7fff001fee73 = t240;
    *(uint8_t*)0x7fff001fee72 = t241;
    *(uint8_t*)0x7fff001fee71 = t242;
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
    *(uint8_t*)0x7fff001fee97 = t243;
    *(uint8_t*)0x7fff001fee96 = t244;
    *(uint8_t*)0x7fff001fee95 = t245;
    *(uint8_t*)0x7fff001fee94 = t246;
    *(uint8_t*)0x7fff001fee93 = t247;
    *(uint8_t*)0x7fff001fee92 = t248;
    *(uint8_t*)0x7fff001fee91 = t249;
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
    *(uint8_t*)0x7fff001feecf = t250;
    *(uint8_t*)0x7fff001feece = t251;
    *(uint8_t*)0x7fff001feecd = t252;
    *(uint8_t*)0x7fff001feecc = t253;
    *(uint8_t*)0x7fff001feecb = t254;
    *(uint8_t*)0x7fff001feeca = t255;
    *(uint8_t*)0x7fff001feec9 = t256;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t257;
    *(uint8_t*)0x7fff001fee26 = t258;
    *(uint8_t*)0x7fff001fee25 = t259;
    *(uint8_t*)0x7fff001fee24 = t260;
    *(uint8_t*)0x7fff001fee23 = t261;
    *(uint8_t*)0x7fff001fee22 = t262;
    *(uint8_t*)0x7fff001fee21 = t263;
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
    *(uint8_t*)0x7fff001fef2f = t264;
    *(uint8_t*)0x7fff001fef2e = t265;
    *(uint8_t*)0x7fff001fef2d = t266;
    *(uint8_t*)0x7fff001fef2c = t267;
    *(uint8_t*)0x7fff001fef2b = t268;
    *(uint8_t*)0x7fff001fef2a = t269;
    *(uint8_t*)0x7fff001fef29 = t270;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t271;
    *(uint8_t*)0x7fff001fef3e = t272;
    *(uint8_t*)0x7fff001fef3d = t273;
    *(uint8_t*)0x7fff001fef3c = t274;
    *(uint8_t*)0x7fff001fef3b = t275;
    *(uint8_t*)0x7fff001fef3a = t276;
    *(uint8_t*)0x7fff001fef39 = t277;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t278;
    *(uint8_t*)0x7fff001fef46 = t279;
    *(uint8_t*)0x7fff001fef45 = t280;
    *(uint8_t*)0x7fff001fef44 = t281;
    *(uint8_t*)0x7fff001fef43 = t282;
    *(uint8_t*)0x7fff001fef42 = t283;
    *(uint8_t*)0x7fff001fef41 = t284;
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
    *(uint8_t*)0x7fff001fef67 = t285;
    *(uint8_t*)0x7fff001fef66 = t286;
    *(uint8_t*)0x7fff001fef65 = t287;
    *(uint8_t*)0x7fff001fef64 = t288;
    *(uint8_t*)0x7fff001fef63 = t289;
    *(uint8_t*)0x7fff001fef62 = t290;
    *(uint8_t*)0x7fff001fef61 = t291;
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
    *(uint8_t*)0x7fff001fef97 = t292;
    *(uint8_t*)0x7fff001fef96 = t293;
    *(uint8_t*)0x7fff001fef95 = t294;
    *(uint8_t*)0x7fff001fef94 = t295;
    *(uint8_t*)0x7fff001fef93 = t296;
    *(uint8_t*)0x7fff001fef92 = t297;
    *(uint8_t*)0x7fff001fef91 = t298;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t299;
    *(uint8_t*)0x7fff001fef9e = t300;
    *(uint8_t*)0x7fff001fef9d = t301;
    *(uint8_t*)0x7fff001fef9c = t302;
    *(uint8_t*)0x7fff001fef9b = t303;
    *(uint8_t*)0x7fff001fef9a = t304;
    *(uint8_t*)0x7fff001fef99 = t305;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t306;
    *(uint8_t*)0x7fff001fefb6 = t307;
    *(uint8_t*)0x7fff001fefb5 = t308;
    *(uint8_t*)0x7fff001fefb4 = t309;
    *(uint8_t*)0x7fff001fefb3 = t310;
    *(uint8_t*)0x7fff001fefb2 = t311;
    *(uint8_t*)0x7fff001fefb1 = t312;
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

    // 0x1403c608b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141d095a1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141d095af: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141d095c1: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x141d095d6: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2757;

    // 0x1423c3d24: push rbp
    *(uint8_t*)0x7fff001fee37 = t285;
    *(uint8_t*)0x7fff001fee36 = t286;
    *(uint8_t*)0x7fff001fee35 = t287;
    *(uint8_t*)0x7fff001fee34 = t288;
    *(uint8_t*)0x7fff001fee33 = t289;
    *(uint8_t*)0x7fff001fee32 = t290;
    *(uint8_t*)0x7fff001fee31 = t291;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1423c3d37: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v2818;

    // 0x1423c3d43: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t313;
    *(uint8_t*)0x7fff001fee06 = t314;
    *(uint8_t*)0x7fff001fee05 = t315;
    *(uint8_t*)0x7fff001fee04 = t316;
    *(uint8_t*)0x7fff001fee03 = t317;
    *(uint8_t*)0x7fff001fee02 = t318;
    *(uint8_t*)0x7fff001fee01 = t319;
    *(uint64_t*)0x7fff001fee00 = v2831;

    // 0x1423c3dea: mov qword ptr [rbp - 0x130], rdi
    *(uint64_t*)0x7fff001fed00 = v3001;

    // 0x1423c3e07: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2926;

    // 0x1423c3e3c: mov qword ptr [rbp - 0x120], rdx
    *(uint64_t*)0x7fff001fed10 = v3108;

    // 0x1423c3e49: mov dword ptr [rbp - 0x1c], ecx
    *(uint32_t*)0x7fff001fee14 = 0x1;

    // 0x1423c3e8e: mov qword ptr [rbp - 0x110], rdx
    *(uint64_t*)0x7fff001fed20 = v3206;

    // 0x1423c3ea9: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3237;

    // 0x1423c3eb9: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xe7f570220802bb84;

    // 0x1423c3ec0: mov dword ptr [rbp - 0x18], edi
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x1423c3ecf: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x1be8e985fd89ed80;

    // 0x1423c3ed5: mov dword ptr [rbp - 0x14], edx
    *(uint32_t*)0x7fff001fee1c = 0x1;

    // 0x1423c3ee2: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x1be8e985fd89ed7f;

    // 0x1423c3efc: mov qword ptr [rbp - 0x118], r13
    *(uint64_t*)0x7fff001fed18 = v2855;

    // 0x1423c3f24: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t320;
    *(uint8_t*)0x7fff001fed0e = t321;
    *(uint8_t*)0x7fff001fed0d = t322;
    *(uint8_t*)0x7fff001fed0c = t323;
    *(uint8_t*)0x7fff001fed0b = t324;
    *(uint8_t*)0x7fff001fed0a = t325;
    *(uint8_t*)0x7fff001fed09 = t326;
    *(uint64_t*)0x7fff001fed08 = v3385;

    // 0x1423c3f2e: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t327;
    *(uint8_t*)0x7fff001fee0e = t328;
    *(uint8_t*)0x7fff001fee0d = t329;
    *(uint8_t*)0x7fff001fee0c = t330;
    *(uint8_t*)0x7fff001fee0b = t331;
    *(uint8_t*)0x7fff001fee0a = t332;
    *(uint8_t*)0x7fff001fee09 = t333;
    *(uint64_t*)0x7fff001fee08 = v3404;

    // 0x1423c3f3f: mov qword ptr [rbp - 0x140], rax
    *(uint64_t*)0x7fff001fecf0 = v3425;

    // 0x1423c3f55: mov qword ptr [rbp - 0x108], r9
    *(uint64_t*)0x7fff001fed28 = v3452;

    // 0x1423c3f60: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v3471;

    // 0x1423c3f8c: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v3321;

    // 0x1423c3fad: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3586;

    // 0x1423c3fc6: mov qword ptr [rbp - 0x148], rdx
    *(uint64_t*)0x7fff001fece8 = v3614;

    // 0x1423c3fdd: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3637;

    // 0x1423c40c1: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = t334;
    *(uint8_t*)0x7fff001fed3e = t335;
    *(uint8_t*)0x7fff001fed3d = t336;
    *(uint8_t*)0x7fff001fed3c = t337;
    *(uint8_t*)0x7fff001fed3b = t338;
    *(uint8_t*)0x7fff001fed3a = t339;
    *(uint8_t*)0x7fff001fed39 = t340;
    *(uint64_t*)0x7fff001fed38 = v3896;

    // 0x1423c40cb: mov qword ptr [rbp - 0x138], rax
    *(uint64_t*)0x7fff001fecf8 = v3915;

    // 0x1423c4121: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x7d29c311010e4b5;

    // 0x1423c4156: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v4078;

    // 0x1423c421c: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v3658;

    // 0x1423c4226: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v4318;

    // 0x1423c422e: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t341;
    *(uint8_t*)0x7fff001fed7e = t342;
    *(uint8_t*)0x7fff001fed7d = t343;
    *(uint8_t*)0x7fff001fed7c = t344;
    *(uint8_t*)0x7fff001fed7b = t345;
    *(uint8_t*)0x7fff001fed7a = t346;
    *(uint8_t*)0x7fff001fed79 = t347;
    *(uint64_t*)0x7fff001fed78 = v4331;

    // 0x1423c4239: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t348;
    *(uint8_t*)0x7fff001fed6e = t349;
    *(uint8_t*)0x7fff001fed6d = t350;
    *(uint8_t*)0x7fff001fed6c = t351;
    *(uint8_t*)0x7fff001fed6b = t352;
    *(uint8_t*)0x7fff001fed6a = t353;
    *(uint8_t*)0x7fff001fed69 = t354;
    *(uint64_t*)0x7fff001fed68 = v4344;

    // 0x1423c4244: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t355;
    *(uint8_t*)0x7fff001fed5e = t356;
    *(uint8_t*)0x7fff001fed5d = t357;
    *(uint8_t*)0x7fff001fed5c = t358;
    *(uint8_t*)0x7fff001fed5b = t359;
    *(uint8_t*)0x7fff001fed5a = t360;
    *(uint8_t*)0x7fff001fed59 = t361;
    *(uint64_t*)0x7fff001fed58 = v4357;

    // 0x1423c4252: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v4370;

    // 0x1423c4260: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v4383;

    // 0x1423c426e: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t362;
    *(uint8_t*)0x7fff001fed36 = t363;
    *(uint8_t*)0x7fff001fed35 = t364;
    *(uint8_t*)0x7fff001fed34 = t365;
    *(uint8_t*)0x7fff001fed33 = t366;
    *(uint8_t*)0x7fff001fed32 = t367;
    *(uint8_t*)0x7fff001fed31 = t368;
    *(uint64_t*)0x7fff001fed30 = v4396;

    // 0x1423c427c: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v4409;

    // 0x1423c4287: movdqu xmmword ptr [r10 + rax], xmm0
    *(uint128_t*)0x7fff001fecd0 = 0x0;

    // 0x1423c42a3: cmp r13, rax
    *(bytes<0>*)<sym> = 0x9edbae82c449b25b;

    // 0x1423c42d7: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v4524;

    // 0x1423c432c: mov qword ptr [rbp - 0xf0], rdi
    *(uint64_t*)0x7fff001fed40 = v4641;

    // 0x1423c4341: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v4665;

    // 0x1423c4423: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4927;

    // 0x1423c442e: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v4949;

    // 0x1423c447a: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v5043;

    // 0x1423c44b3: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v5107;

    // 0x1423c44c7: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v4945;

    // 0x1423c44e6: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v5192;

    // 0x1423c4565: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v5344;

    // 0x1423c457f: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xe0d6e2b7ee4daf7d;

    // 0x1423c4586: mov dword ptr [rbp - 0x5c], esi
    *(uint32_t*)0x7fff001fedd4 = 0x0;

    // 0x1423c45c0: mov qword ptr [rcx + r13], r12
    *(uint64_t*)0x7fff001fecd0 = v5438;

    // 0x1423c45e0: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xcb010d118e002304;

    // 0x1423c4623: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xd527841ba4886965;

    // 0x1423c462e: mov dword ptr [rbp - 0x54], ebx
    *(uint32_t*)0x7fff001feddc = 0x0;

    // 0x1423c4662: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v5646;

    // 0x1423c46b1: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v5762;

    // 0x1423c47af: mov qword ptr [r12], r15
    *(uint64_t*)0x7fff001fee40 = v5770;

    // 0x1423c47b3: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t369;
    *(uint8_t*)0x7fff001fee4e = t370;
    *(uint8_t*)0x7fff001fee4d = t371;
    *(uint8_t*)0x7fff001fee4c = t372;
    *(uint8_t*)0x7fff001fee4b = t373;
    *(uint8_t*)0x7fff001fee4a = t374;
    *(uint8_t*)0x7fff001fee49 = t375;
    *(uint64_t*)0x7fff001fee48 = v5906;

    // 0x1423c47b8: mov qword ptr [r12 + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t376;
    *(uint8_t*)0x7fff001fee76 = t377;
    *(uint8_t*)0x7fff001fee75 = t378;
    *(uint8_t*)0x7fff001fee74 = t379;
    *(uint8_t*)0x7fff001fee73 = t380;
    *(uint8_t*)0x7fff001fee72 = t381;
    *(uint8_t*)0x7fff001fee71 = t382;
    *(uint64_t*)0x7fff001fee70 = v5973;

    // 0x1423c47d6: mov qword ptr [r12 + 0x48], r9
    *(uint8_t*)0x7fff001fee8f = t383;
    *(uint8_t*)0x7fff001fee8e = t384;
    *(uint8_t*)0x7fff001fee8d = t385;
    *(uint8_t*)0x7fff001fee8c = t386;
    *(uint8_t*)0x7fff001fee8b = t387;
    *(uint8_t*)0x7fff001fee8a = t388;
    *(uint8_t*)0x7fff001fee89 = t389;
    *(uint64_t*)0x7fff001fee88 = v6086;

    // 0x1423c4801: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v5842;

    // 0x1423c480b: mov qword ptr [r12 + 0x50], r9
    *(uint8_t*)0x7fff001fee97 = t390;
    *(uint8_t*)0x7fff001fee96 = t391;
    *(uint8_t*)0x7fff001fee95 = t392;
    *(uint8_t*)0x7fff001fee94 = t393;
    *(uint8_t*)0x7fff001fee93 = t394;
    *(uint8_t*)0x7fff001fee92 = t395;
    *(uint8_t*)0x7fff001fee91 = t396;
    *(uint64_t*)0x7fff001fee90 = v6164;

    // 0x1423c4905: mov qword ptr [r12 + 0xf0], r15
    *(uint64_t*)0x7fff001fef30 = v6318;

    // 0x1423c490d: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v6481;

    // 0x1423c4915: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v6489;

    // 0x1423c4964: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t397;
    *(uint8_t*)0x7fff001fefb6 = t398;
    *(uint8_t*)0x7fff001fefb5 = t399;
    *(uint8_t*)0x7fff001fefb4 = t400;
    *(uint8_t*)0x7fff001fefb3 = t401;
    *(uint8_t*)0x7fff001fefb2 = t402;
    *(uint8_t*)0x7fff001fefb1 = t403;
    *(uint64_t*)0x7fff001fefb0 = v6591;

    // 0x1423c4a81: mov dword ptr [r12 + 0x1b4], esi
    *(uint8_t*)0x7fff001feff7 = 0x2c;
    *(uint8_t*)0x7fff001feff6 = 0xce;
    *(uint8_t*)0x7fff001feff5 = 0x2d;
    *(uint8_t*)0x7fff001feff4 = 0xf3;
    *(uint32_t*)0x7fff001feff4 = 0x2cce2df3;

    // 0x1426ba529: push rbp
    *(uint8_t*)0x7fff001fee37 = t404;
    *(uint8_t*)0x7fff001fee36 = t405;
    *(uint8_t*)0x7fff001fee35 = t406;
    *(uint8_t*)0x7fff001fee34 = t407;
    *(uint8_t*)0x7fff001fee33 = t408;
    *(uint8_t*)0x7fff001fee32 = t409;
    *(uint8_t*)0x7fff001fee31 = t410;
    *(uint64_t*)0x7fff001fee30 = v7171;

    // 0x1426ba53c: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xf0;
    *(uint64_t*)0x7fff001fede0 = v7198;

    // 0x1426ba548: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t411;
    *(uint8_t*)0x7fff001fed7e = t412;
    *(uint8_t*)0x7fff001fed7d = t413;
    *(uint8_t*)0x7fff001fed7c = t414;
    *(uint8_t*)0x7fff001fed7b = t415;
    *(uint8_t*)0x7fff001fed7a = t416;
    *(uint8_t*)0x7fff001fed79 = t417;
    *(uint64_t*)0x7fff001fed78 = v7211;

    // 0x1426ba570: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xf8787b345c1cda6a;

    // 0x1426ba576: mov dword ptr [rbp - 0x58], edx
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x1426ba585: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x89db154f4298b3c;

    // 0x1426ba58b: mov dword ptr [rbp - 0x60], ebx
    *(uint32_t*)0x7fff001fedd0 = 0x1;

    // 0x1426ba598: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x89db154f4298b3b;

    // 0x1426ba5a9: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v7310;

    // 0x1426ba5d7: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xd10ba2df36ceac94;

    // 0x1426ba5e0: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v7372;

    // 0x1426ba5f4: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x32;
    *(uint8_t*)0x7fff001fee26 = 0x10;
    *(uint8_t*)0x7fff001fee25 = 0x9b;
    *(uint8_t*)0x7fff001fee24 = 0x3e;
    *(uint64_t*)0x7fff001fee20 = v7224;

    // 0x1426ba61c: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v7451;

    // 0x1426ba646: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v7503;

    // 0x1426ba651: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v6022;

    // 0x1426ba663: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v7545;

    // 0x1426ba6c5: mov dword ptr [rbp - 0x20], ecx
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x1426ba6d5: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426ba6db: cmp eax, edi
    *(bytes<0>*)<sym> = 0x384751;

    // 0x1426ba72b: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v7598;

    // 0x1426ba73b: cmp qword ptr [rbp - 0x18], r12
    *(bytes<0>*)<sym> = v7545;

    // 0x1426ba742: cmp rsi, r12
    *(bytes<0>*)<sym> = v7598;

    // 0x1426ba748: mov qword ptr [rbp - 0x80], rbx
    *(uint64_t*)0x7fff001fedb0 = v7899;

    // 0x1426ba76d: test r10d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426ba77b: cmp edi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426ba787: cmp r11d, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = 0xf9e92;

    // 0x1426ba7a9: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v8084;

    // 0x1426ba7f5: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v8150;

    // 0x1426ba7ff: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v8165;

    // 0x1426ba807: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t418;
    *(uint8_t*)0x7fff001fee06 = t419;
    *(uint8_t*)0x7fff001fee05 = t420;
    *(uint8_t*)0x7fff001fee04 = t421;
    *(uint8_t*)0x7fff001fee03 = t422;
    *(uint8_t*)0x7fff001fee02 = t423;
    *(uint8_t*)0x7fff001fee01 = t424;
    *(uint64_t*)0x7fff001fee00 = v8178;

    // 0x1426ba80f: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t425;
    *(uint8_t*)0x7fff001fedbe = t426;
    *(uint8_t*)0x7fff001fedbd = t427;
    *(uint8_t*)0x7fff001fedbc = t428;
    *(uint8_t*)0x7fff001fedbb = t429;
    *(uint8_t*)0x7fff001fedba = t430;
    *(uint8_t*)0x7fff001fedb9 = t431;
    *(uint64_t*)0x7fff001fedb8 = v8191;

    // 0x1426ba817: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t432;
    *(uint8_t*)0x7fff001fee1e = t433;
    *(uint8_t*)0x7fff001fee1d = t434;
    *(uint8_t*)0x7fff001fee1c = t435;
    *(uint8_t*)0x7fff001fee1b = t436;
    *(uint8_t*)0x7fff001fee1a = t437;
    *(uint8_t*)0x7fff001fee19 = t438;
    *(uint64_t*)0x7fff001fee18 = v8204;

    // 0x1426ba822: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = t439;
    *(uint8_t*)0x7fff001fecc6 = t440;
    *(uint8_t*)0x7fff001fecc5 = t441;
    *(uint8_t*)0x7fff001fecc4 = t442;
    *(uint8_t*)0x7fff001fecc3 = t443;
    *(uint8_t*)0x7fff001fecc2 = t444;
    *(uint8_t*)0x7fff001fecc1 = t445;
    *(uint64_t*)0x7fff001fecc0 = v8217;

    // 0x1426ba830: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x40;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x3d;
    *(uint64_t*)0x7fff001fedc8 = v8230;

    // 0x1426ba83b: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = t446;
    *(uint8_t*)0x7fff001fecbe = t447;
    *(uint8_t*)0x7fff001fecbd = t448;
    *(uint8_t*)0x7fff001fecbc = t449;
    *(uint8_t*)0x7fff001fecbb = t450;
    *(uint8_t*)0x7fff001fecba = t451;
    *(uint8_t*)0x7fff001fecb9 = t452;
    *(uint64_t*)0x7fff001fecb8 = v8243;

    // 0x1426ba849: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = t453;
    *(uint8_t*)0x7fff001fecb6 = t454;
    *(uint8_t*)0x7fff001fecb5 = t455;
    *(uint8_t*)0x7fff001fecb4 = t456;
    *(uint8_t*)0x7fff001fecb3 = t457;
    *(uint8_t*)0x7fff001fecb2 = t458;
    *(uint8_t*)0x7fff001fecb1 = t459;
    *(uint64_t*)0x7fff001fecb0 = v8256;

    // 0x1426ba857: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t460;
    *(uint8_t*)0x7fff001fed8e = t461;
    *(uint8_t*)0x7fff001fed8d = t462;
    *(uint8_t*)0x7fff001fed8c = t463;
    *(uint8_t*)0x7fff001fed8b = t464;
    *(uint8_t*)0x7fff001fed8a = t465;
    *(uint8_t*)0x7fff001fed89 = t466;
    *(uint64_t*)0x7fff001fed88 = v8269;

    // 0x1426ba864: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v8282;

    // 0x1426ba87c: mov qword ptr [rcx + r13], rax
    *(uint8_t*)0x1e7 = 0x0;
    *(uint8_t*)0x1e6 = 0x0;
    *(uint8_t*)0x1e5 = 0x0;
    *(uint8_t*)0x1e4 = 0x0;
    *(uint8_t*)0x1e3 = 0x0;
    *(uint8_t*)0x1e2 = 0x0;
    *(uint8_t*)0x1e1 = 0x0;
    *(uint64_t*)0x1e0 = v8138;

    // 0x1426ba968: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = 0xff;
    *(uint8_t*)0x7fff001fecfe = 0x7b;
    *(uint8_t*)0x7fff001fecfd = 0x2b;
    *(uint8_t*)0x7fff001fecfc = 0x5b;
    *(uint8_t*)0x7fff001fecfb = 0x4b;
    *(uint8_t*)0x7fff001fecfa = 0x5b;
    *(uint8_t*)0x7fff001fecf9 = 0xc;
    *(uint64_t*)0x7fff001fecf8 = v8563;

    // 0x1426ba999: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0x28;
    *(uint8_t*)0x7fff001fed06 = 0xb3;
    *(uint8_t*)0x7fff001fed05 = 0xad;
    *(uint8_t*)0x7fff001fed04 = 0x47;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x15;
    *(uint8_t*)0x7fff001fed01 = 0xa7;
    *(uint64_t*)0x7fff001fed00 = v8623;

    // 0x1426ba9ec: mov qword ptr [rbp - 0x128], r14
    *(uint8_t*)0x7fff001fed0f = 0x6b;
    *(uint8_t*)0x7fff001fed0e = 0xe0;
    *(uint8_t*)0x7fff001fed0d = 0x13;
    *(uint8_t*)0x7fff001fed0c = 0x14;
    *(uint8_t*)0x7fff001fed0b = 0x3b;
    *(uint8_t*)0x7fff001fed0a = 0x35;
    *(uint8_t*)0x7fff001fed09 = 0x8f;
    *(uint64_t*)0x7fff001fed08 = v8721;

    // 0x1426baa58: mov qword ptr [rbp - 0x168], r13
    *(uint8_t*)0x7fff001feccf = 0x32;
    *(uint8_t*)0x7fff001fecce = 0xb5;
    *(uint8_t*)0x7fff001feccd = 0xd9;
    *(uint8_t*)0x7fff001feccc = 0x34;
    *(uint8_t*)0x7fff001feccb = 0x99;
    *(uint8_t*)0x7fff001fecca = 0x5b;
    *(uint8_t*)0x7fff001fecc9 = 0x7e;
    *(uint64_t*)0x7fff001fecc8 = v8855;

    // 0x1426baa7b: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x1c67c46cbd7b9d22;

    // 0x1426baabd: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xde7393be5328db02;

    // 0x1426baaff: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x702a65d74ad043ca;

    // 0x1426bab10: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v9068;

    // 0x1426bab25: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v9083;

    // 0x1426bab6f: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v9146;

    // 0x1426babb5: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v9238;

    // 0x1426babdf: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x1f;
    *(uint8_t*)0x7fff001fed2e = 0x9f;
    *(uint8_t*)0x7fff001fed2d = 0x1e;
    *(uint8_t*)0x7fff001fed2c = 0x95;
    *(uint8_t*)0x7fff001fed2b = 0xab;
    *(uint8_t*)0x7fff001fed2a = 0x4a;
    *(uint8_t*)0x7fff001fed29 = 0x58;
    *(uint64_t*)0x7fff001fed28 = v9286;

    // 0x1426bac2a: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0xbb;
    *(uint8_t*)0x7fff001fed36 = 0xac;
    *(uint8_t*)0x7fff001fed35 = 0x49;
    *(uint8_t*)0x7fff001fed34 = 0x44;
    *(uint8_t*)0x7fff001fed33 = 0xba;
    *(uint8_t*)0x7fff001fed32 = 0x1a;
    *(uint8_t*)0x7fff001fed31 = 0x29;
    *(uint64_t*)0x7fff001fed30 = v9380;

    // 0x1426bac41: mov qword ptr [rbp - 0x150], r14
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v9181;

    // 0x1426bac7a: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0xc0;
    *(uint8_t*)0x7fff001fed3e = 0x82;
    *(uint8_t*)0x7fff001fed3d = 0xbd;
    *(uint8_t*)0x7fff001fed3c = 0xcb;
    *(uint8_t*)0x7fff001fed3b = 0x7;
    *(uint8_t*)0x7fff001fed3a = 0x8c;
    *(uint8_t*)0x7fff001fed39 = 0x76;
    *(uint64_t*)0x7fff001fed38 = v9473;

    // 0x1426bac90: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v9502;

    // 0x1426bacc3: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = 0x8e;
    *(uint8_t*)0x7fff001fecee = 0xf9;
    *(uint8_t*)0x7fff001feced = 0xee;
    *(uint8_t*)0x7fff001fecec = 0xf6;
    *(uint8_t*)0x7fff001feceb = 0x90;
    *(uint8_t*)0x7fff001fecea = 0x60;
    *(uint8_t*)0x7fff001fece9 = 0x1a;
    *(uint64_t*)0x7fff001fece8 = v9573;

    // 0x1426bad60: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v9758;

    // 0x1426bad7a: cmp r8, rax
    *(bytes<0>*)<sym> = t467;

    // 0x1426bad80: mov edi, ecx
    *(bytes<0>*)<sym> = t468;

    // 0x1426bad82: mov dword ptr [rbp - 0xc8], ecx
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint32_t*)0x7fff001fed68 = t468;

    // 0x1426badc6: cmp r8, rax
    *(bytes<0>*)<sym> = t469;

    // 0x1426badcc: mov r11d, ecx
    *(bytes<0>*)<sym> = t470;

    // 0x1426badcf: mov dword ptr [rbp - 0xcc], ecx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = t471;
    *(uint32_t*)0x7fff001fed64 = t470;

    // 0x1426bae0e: cmp r8, rax
    *(bytes<0>*)<sym> = t472;

    // 0x1426bae19: mov dword ptr [rbp - 0xc4], ecx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = t473;
    *(uint32_t*)0x7fff001fed6c = t474;

    // 0x1426bae28: movzx eax, al
    *(bytes<0>*)<sym> = t475;
    *(bytes<0>*)<sym> = t476;

    // 0x1426bae30: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v9999;

    // 0x1426bae66: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = t477;
    *(uint8_t*)0x7fff001fecf6 = t478;
    *(uint8_t*)0x7fff001fecf5 = t479;
    *(uint8_t*)0x7fff001fecf4 = t480;
    *(uint8_t*)0x7fff001fecf3 = t481;
    *(uint8_t*)0x7fff001fecf2 = t482;
    *(uint8_t*)0x7fff001fecf1 = t483;
    *(uint64_t*)0x7fff001fecf0 = v10070;

    // 0x1426baf07: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v10255;

    // 0x1426baf1f: cmp r14, rcx
    *(bytes<0>*)<sym> = t484;

    // 0x1426baf5f: cmp r12, rcx
    *(bytes<0>*)<sym> = t485;

    // 0x1426baf66: mov byte ptr [rbp - 2], r8b
    *(uint8_t*)0x7fff001fee2e = t486;
    *(uint8_t*)0x7fff001fee2e = t486;

    // 0x1426bafa3: cmp r12, rcx
    *(bytes<0>*)<sym> = t487;

    // 0x1426bafb4: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v10437;

    // 0x1426bafbc: mov byte ptr [rbp - 1], r15b
    *(uint8_t*)0x7fff001fee2f = t488;
    *(uint8_t*)0x7fff001fee2f = t488;

    // 0x1426bafec: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = t489;
    *(uint8_t*)0x7fff001fed1e = t490;
    *(uint8_t*)0x7fff001fed1d = t491;
    *(uint8_t*)0x7fff001fed1c = t492;
    *(uint8_t*)0x7fff001fed1b = t493;
    *(uint8_t*)0x7fff001fed1a = t494;
    *(uint8_t*)0x7fff001fed19 = t495;
    *(uint64_t*)0x7fff001fed18 = v10505;

    // 0x1426bb01d: movzx eax, r8b
    *(bytes<0>*)<sym> = t496;
    *(bytes<0>*)<sym> = t497;

    // 0x1426bb02b: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v10601;

    // 0x1426bb042: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0xc0;
    *(uint8_t*)0x7fff001fed16 = 0xaa;
    *(uint8_t*)0x7fff001fed15 = 0x7b;
    *(uint8_t*)0x7fff001fed14 = 0xb0;
    *(uint8_t*)0x7fff001fed13 = 0xf1;
    *(uint8_t*)0x7fff001fed12 = 0x81;
    *(uint8_t*)0x7fff001fed11 = 0x27;
    *(uint64_t*)0x7fff001fed10 = v10635;

    // 0x1426bb06c: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v10685;

    // 0x1426bb0c1: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v10762;

    // 0x1426bb0da: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v10779;

    // 0x1426bb0f3: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v10796;

    // 0x1426bb0fb: mov qword ptr [r9], rdi
    *(uint8_t*)0x7fff001fee47 = 0xc0;
    *(uint8_t*)0x7fff001fee46 = 0xaa;
    *(uint8_t*)0x7fff001fee45 = 0x7b;
    *(uint8_t*)0x7fff001fee44 = 0xb0;
    *(uint8_t*)0x7fff001fee43 = 0xf1;
    *(uint8_t*)0x7fff001fee42 = 0x81;
    *(uint8_t*)0x7fff001fee41 = 0x27;
    *(uint64_t*)0x7fff001fee40 = v10635;

    // 0x1426bb0fe: mov qword ptr [r9 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t498;
    *(uint8_t*)0x7fff001fee4e = t499;
    *(uint8_t*)0x7fff001fee4d = t500;
    *(uint8_t*)0x7fff001fee4c = t501;
    *(uint8_t*)0x7fff001fee4b = t502;
    *(uint8_t*)0x7fff001fee4a = t503;
    *(uint8_t*)0x7fff001fee49 = t504;
    *(uint64_t*)0x7fff001fee48 = v10715;

    // 0x1426bb173: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x61;
    *(uint8_t*)0x7fff001fed9e = 0xa3;
    *(uint8_t*)0x7fff001fed9d = 0x29;
    *(uint8_t*)0x7fff001fed9c = 0x51;
    *(uint8_t*)0x7fff001fed9b = 0x63;
    *(uint8_t*)0x7fff001fed9a = 0x4f;
    *(uint8_t*)0x7fff001fed99 = 0x83;
    *(uint64_t*)0x7fff001fed98 = v10915;

    // 0x1426bb18d: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x9e;
    *(uint8_t*)0x7fff001fed96 = 0x5c;
    *(uint8_t*)0x7fff001fed95 = 0xd6;
    *(uint8_t*)0x7fff001fed94 = 0xae;
    *(uint8_t*)0x7fff001fed93 = 0x9c;
    *(uint8_t*)0x7fff001fed92 = 0xb0;
    *(uint8_t*)0x7fff001fed91 = 0x7c;
    *(uint64_t*)0x7fff001fed90 = v10964;

    // 0x1426bb1a5: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v10993;

    // 0x1426bb1cb: mov qword ptr [r9 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v11037;

    // 0x1426bb1e1: mov qword ptr [r9 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v11074;

    // 0x1426bb1fd: mov qword ptr [rdi + 0x88], rax
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v11109;

    // 0x1426bb226: mov qword ptr [rdi + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v11168;

    // 0x1426bb242: mov qword ptr [rdi + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint64_t*)0x7fff001fef40 = v11203;

    // 0x1426bb261: mov qword ptr [rdi + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v11238;

    // 0x1426bb280: mov qword ptr [rdi + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v11273;

    // 0x1426bb2ac: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t505;
    *(uint8_t*)0x7fff001fedfe = t506;
    *(uint8_t*)0x7fff001fedfd = t507;
    *(uint8_t*)0x7fff001fedfc = t508;
    *(uint8_t*)0x7fff001fedfb = t509;
    *(uint8_t*)0x7fff001fedfa = t510;
    *(uint8_t*)0x7fff001fedf9 = t511;
    *(uint64_t*)0x7fff001fedf8 = v11313;

    // 0x1426bb2dd: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0xae;
    *(uint8_t*)0x7fff001fed7e = 0x58;
    *(uint8_t*)0x7fff001fed7d = 0x5b;
    *(uint8_t*)0x7fff001fed7c = 0xa5;
    *(uint8_t*)0x7fff001fed7b = 0x23;
    *(uint8_t*)0x7fff001fed7a = 0xbe;
    *(uint8_t*)0x7fff001fed79 = 0x80;
    *(uint64_t*)0x7fff001fed78 = v11358;

    // 0x1426bb31d: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0xf5;
    *(uint8_t*)0x7fff001fedd2 = 0xe3;
    *(uint8_t*)0x7fff001fedd1 = 0xd0;
    *(uint64_t*)0x7fff001fedd0 = v11419;

    // 0x1426bb33e: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0xb7;
    *(uint8_t*)0x7fff001fee1e = 0x70;
    *(uint8_t*)0x7fff001fee1d = 0xdb;
    *(uint8_t*)0x7fff001fee1c = 0x9f;
    *(uint8_t*)0x7fff001fee1b = 0xba;
    *(uint8_t*)0x7fff001fee1a = 0x79;
    *(uint8_t*)0x7fff001fee19 = 0x71;
    *(uint64_t*)0x7fff001fee18 = v11462;

    // 0x1426bb34a: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v11483;

    // 0x1426bb35b: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v11517;

    // 0x1426bb36f: mov r8d, dword ptr [rbp - 0xc8]
    *(bytes<0>*)<sym> = t468;

    // 0x1426bb376: and r8d, dword ptr [rbp - 0xc4]
    *(bytes<0>*)<sym> = t512;

    // 0x1426bb382: mov edi, dword ptr [rbp - 0xcc]
    *(bytes<0>*)<sym> = t470;

    // 0x1426bb3bc: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = 0x28;
    *(uint8_t*)0x7fff001fed86 = 0xe;
    *(uint8_t*)0x7fff001fed85 = 0xf5;
    *(uint8_t*)0x7fff001fed84 = 0xe8;
    *(uint8_t*)0x7fff001fed83 = 0x4f;
    *(uint8_t*)0x7fff001fed82 = 0x21;
    *(uint8_t*)0x7fff001fed81 = 0xe5;
    *(uint64_t*)0x7fff001fed80 = v11336;

    // 0x1426bb3f4: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0xbf;
    *(uint8_t*)0x7fff001fedda = 0xb6;
    *(uint8_t*)0x7fff001fedd9 = 0x37;
    *(uint64_t*)0x7fff001fedd8 = v11715;

    // 0x1426bb409: mov r9d, r8d
    *(bytes<0>*)<sym> = t513;

    // 0x1426bb40c: sub r9d, r14d
    *(bytes<0>*)<sym> = t514;

    // 0x1426bb40f: sub r9d, edx
    *(bytes<0>*)<sym> = t515;

    // 0x1426bb426: mov dword ptr [rbp - 0xa8], ecx
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x1;

    // 0x1426bb43e: sub r8d, r11d
    *(bytes<0>*)<sym> = t516;

    // 0x1426bb441: sub r8d, r12d
    *(bytes<0>*)<sym> = t517;

    // 0x1426bb44d: mov dword ptr [rbp - 0x40], edi
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x1426bb46a: movzx eax, al
    *(bytes<0>*)<sym> = t518;
    *(bytes<0>*)<sym> = t519;

    // 0x1426bb473: mov dword ptr [rbp - 0x10], eax
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x1426bb497: sub ecx, eax
    *(bytes<0>*)<sym> = t520;

    // 0x1426bb49d: add ecx, eax
    *(bytes<0>*)<sym> = t521;

    // 0x1426bb4a3: sub edi, ecx
    *(bytes<0>*)<sym> = t522;

    // 0x1426bb4aa: sub esi, ecx
    *(bytes<0>*)<sym> = t523;

    // 0x1426bb4ac: mov eax, edx
    *(bytes<0>*)<sym> = t524;

    // 0x1426bb4ae: sub eax, ecx
    *(bytes<0>*)<sym> = t525;

    // 0x1426bb4b0: add ecx, edi
    *(bytes<0>*)<sym> = t526;

    // 0x1426bb4b2: sub esi, edi
    *(bytes<0>*)<sym> = t527;

    // 0x1426bb4b4: sub eax, edi
    *(bytes<0>*)<sym> = t528;

    // 0x1426bb4ca: mov dword ptr [rcx + 0x198], eax
    *(uint8_t*)0x7fff001fefdb = t529;
    *(uint8_t*)0x7fff001fefda = t530;
    *(uint8_t*)0x7fff001fefd9 = t531;
    *(uint32_t*)0x7fff001fefd8 = v12019;

    // 0x1426bb4dd: sub eax, esi
    *(bytes<0>*)<sym> = t532;

    // 0x1426bb4e3: add eax, esi
    *(bytes<0>*)<sym> = t533;

    // 0x1426bb4ed: sub ecx, eax
    *(bytes<0>*)<sym> = t534;

    // 0x1426bb4fa: sub ebx, eax
    *(bytes<0>*)<sym> = t535;

    // 0x1426bb4fc: sub ebx, ecx
    *(bytes<0>*)<sym> = t536;

    // 0x1426bb505: sub edx, eax
    *(bytes<0>*)<sym> = t537;

    // 0x1426bb507: add eax, ecx
    *(bytes<0>*)<sym> = t538;

    // 0x1426bb509: sub edx, ecx
    *(bytes<0>*)<sym> = t539;

    // 0x1426bb519: mov dword ptr [rcx + 0x19c], edx
    *(uint8_t*)0x7fff001fefdf = t540;
    *(uint8_t*)0x7fff001fefde = t541;
    *(uint8_t*)0x7fff001fefdd = t542;
    *(uint8_t*)0x7fff001fefdc = t543;
    *(uint32_t*)0x7fff001fefdc = v12189;

    // 0x1426bb52c: mov dword ptr [rcx + 0x1a0], r9d
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x3;
    *(uint32_t*)0x7fff001fefe0 = 0x308;

    // 0x1426bb53d: mov dword ptr [rcx + 0x1a4], r8d
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint32_t*)0x7fff001fefe4 = 0x0;

    // 0x1426bb553: mov dword ptr [rcx + 0x1a8], eax
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x45;
    *(uint8_t*)0x7fff001fefe9 = 0xd4;
    *(uint32_t*)0x7fff001fefe8 = 0x4045d4eb;

    // 0x1426bb55d: mov dword ptr [rcx + 0x1ac], r13d
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint32_t*)0x7fff001fefec = 0x1;

    // 0x1426bb56c: mov dword ptr [rcx + 0x1b0], eax
    *(uint8_t*)0x7fff001feff3 = 0xb7;
    *(uint8_t*)0x7fff001feff2 = 0x70;
    *(uint8_t*)0x7fff001feff1 = 0xdb;
    *(uint8_t*)0x7fff001feff0 = 0x9f;
    *(uint32_t*)0x7fff001feff0 = 0xb770db9f;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v12496;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t544;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff2e7 = v12238;
    *(uint8_t*)0x7fff001ff2e6 = v12239;
    *(uint8_t*)0x7fff001ff2e5 = v12240;
    *(uint8_t*)0x7fff001ff2e4 = v12241;
    *(uint8_t*)0x7fff001ff2e3 = v12083;
    *(uint8_t*)0x7fff001ff2e2 = v12084;
    *(uint8_t*)0x7fff001ff2e1 = v12085;
    *(uint8_t*)0x7fff001ff2e0 = v12086;
    *(uint8_t*)0x7fff001ff2df = v2655;
    *(uint8_t*)0x7fff001ff2de = v2656;
    *(uint8_t*)0x7fff001ff2dd = v2657;
    *(uint8_t*)0x7fff001ff2dc = v2658;
    *(uint8_t*)0x7fff001ff2db = v2659;
    *(uint8_t*)0x7fff001ff2da = v2660;
    *(uint8_t*)0x7fff001ff2d9 = v2661;
    *(uint128_t*)0x7fff001ff2d8 = v12522;
    *(uint8_t*)0x7fff001ff2d7 = 0x0;
    *(uint8_t*)0x7fff001ff2d6 = 0x0;
    *(uint8_t*)0x7fff001ff2d5 = 0x0;
    *(uint8_t*)0x7fff001ff2d4 = 0x0;
    *(uint8_t*)0x7fff001ff2d3 = 0x0;
    *(uint8_t*)0x7fff001ff2d2 = 0x0;
    *(uint8_t*)0x7fff001ff2d1 = 0x0;
    *(uint8_t*)0x7fff001ff2d0 = 0x0;
    *(uint8_t*)0x7fff001ff2cf = 0x0;
    *(uint8_t*)0x7fff001ff2ce = 0x0;
    *(uint8_t*)0x7fff001ff2cd = 0x0;
    *(uint8_t*)0x7fff001ff2cc = 0x0;
    *(uint8_t*)0x7fff001ff2cb = 0x0;
    *(uint8_t*)0x7fff001ff2ca = 0x0;
    *(uint8_t*)0x7fff001ff2c9 = 0x0;
    *(uint128_t*)0x7fff001ff2c8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t545;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff2c7 = v2644;
    *(uint8_t*)0x7fff001ff2c6 = v2645;
    *(uint8_t*)0x7fff001ff2c5 = v2646;
    *(uint8_t*)0x7fff001ff2c4 = v2647;
    *(uint8_t*)0x7fff001ff2c3 = v2648;
    *(uint8_t*)0x7fff001ff2c2 = v2649;
    *(uint8_t*)0x7fff001ff2c1 = v2650;
    *(uint8_t*)0x7fff001ff2c0 = v2651;
    *(uint8_t*)0x7fff001ff2bf = v6600;
    *(uint8_t*)0x7fff001ff2be = v6601;
    *(uint8_t*)0x7fff001ff2bd = v6602;
    *(uint8_t*)0x7fff001ff2bc = v6603;
    *(uint8_t*)0x7fff001ff2bb = v6604;
    *(uint8_t*)0x7fff001ff2ba = v6605;
    *(uint8_t*)0x7fff001ff2b9 = v6606;
    *(uint128_t*)0x7fff001ff2b8 = v12583;
    *(uint8_t*)0x7fff001ff2b7 = 0x0;
    *(uint8_t*)0x7fff001ff2b6 = 0x0;
    *(uint8_t*)0x7fff001ff2b5 = 0x0;
    *(uint8_t*)0x7fff001ff2b4 = 0x0;
    *(uint8_t*)0x7fff001ff2b3 = 0x0;
    *(uint8_t*)0x7fff001ff2b2 = 0x0;
    *(uint8_t*)0x7fff001ff2b1 = 0x0;
    *(uint8_t*)0x7fff001ff2b0 = 0x0;
    *(uint8_t*)0x7fff001ff2af = 0x0;
    *(uint8_t*)0x7fff001ff2ae = 0x0;
    *(uint8_t*)0x7fff001ff2ad = 0x0;
    *(uint8_t*)0x7fff001ff2ac = 0x0;
    *(uint8_t*)0x7fff001ff2ab = 0x0;
    *(uint8_t*)0x7fff001ff2aa = 0x0;
    *(uint8_t*)0x7fff001ff2a9 = 0x0;
    *(uint128_t*)0x7fff001ff2a8 = 0x0;
    *(uint8_t*)0x7fff001ff2a7 = 0x0;
    *(uint8_t*)0x7fff001ff2a6 = 0x0;
    *(uint8_t*)0x7fff001ff2a5 = 0x0;
    *(uint8_t*)0x7fff001ff2a4 = 0x0;
    *(uint8_t*)0x7fff001ff2a3 = 0x0;
    *(uint8_t*)0x7fff001ff2a2 = 0x0;
    *(uint8_t*)0x7fff001ff2a1 = 0x0;
    *(uint8_t*)0x7fff001ff2a0 = 0x0;
    *(uint8_t*)0x7fff001ff29f = 0x0;
    *(uint8_t*)0x7fff001ff29e = 0x0;
    *(uint8_t*)0x7fff001ff29d = 0x0;
    *(uint8_t*)0x7fff001ff29c = 0x0;
    *(uint8_t*)0x7fff001ff29b = 0x0;
    *(uint8_t*)0x7fff001ff29a = 0x0;
    *(uint8_t*)0x7fff001ff299 = 0x0;
    *(uint128_t*)0x7fff001ff298 = 0x0;
    *(uint8_t*)0x7fff001ff297 = 0x0;
    *(uint8_t*)0x7fff001ff296 = 0x0;
    *(uint8_t*)0x7fff001ff295 = 0x0;
    *(uint8_t*)0x7fff001ff294 = 0x0;
    *(uint8_t*)0x7fff001ff293 = 0x0;
    *(uint8_t*)0x7fff001ff292 = 0x0;
    *(uint8_t*)0x7fff001ff291 = 0x0;
    *(uint8_t*)0x7fff001ff290 = 0x0;
    *(uint8_t*)0x7fff001ff28f = 0x0;
    *(uint8_t*)0x7fff001ff28e = 0x0;
    *(uint8_t*)0x7fff001ff28d = 0x0;
    *(uint8_t*)0x7fff001ff28c = 0x0;
    *(uint8_t*)0x7fff001ff28b = 0x0;
    *(uint8_t*)0x7fff001ff28a = 0x0;
    *(uint8_t*)0x7fff001ff289 = 0x0;
    *(uint128_t*)0x7fff001ff288 = 0x0;
    *(uint8_t*)0x7fff001ff287 = 0x0;
    *(uint8_t*)0x7fff001ff286 = 0x0;
    *(uint8_t*)0x7fff001ff285 = 0x0;
    *(uint8_t*)0x7fff001ff284 = 0x0;
    *(uint8_t*)0x7fff001ff283 = 0x0;
    *(uint8_t*)0x7fff001ff282 = 0x0;
    *(uint8_t*)0x7fff001ff281 = 0x0;
    *(uint8_t*)0x7fff001ff280 = 0x0;
    *(uint8_t*)0x7fff001ff27f = 0x0;
    *(uint8_t*)0x7fff001ff27e = 0x0;
    *(uint8_t*)0x7fff001ff27d = 0x0;
    *(uint8_t*)0x7fff001ff27c = 0x0;
    *(uint8_t*)0x7fff001ff27b = 0x0;
    *(uint8_t*)0x7fff001ff27a = 0x0;
    *(uint8_t*)0x7fff001ff279 = 0x0;
    *(uint128_t*)0x7fff001ff278 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t546;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff277 = v2535;
    *(uint8_t*)0x7fff001ff276 = v2536;
    *(uint8_t*)0x7fff001ff275 = v2537;
    *(uint8_t*)0x7fff001ff274 = v2538;
    *(uint8_t*)0x7fff001ff273 = v2539;
    *(uint8_t*)0x7fff001ff272 = v2540;
    *(uint8_t*)0x7fff001ff271 = v2541;
    *(uint8_t*)0x7fff001ff270 = v2542;
    *(uint8_t*)0x7fff001ff26f = v2524;
    *(uint8_t*)0x7fff001ff26e = v2525;
    *(uint8_t*)0x7fff001ff26d = v2526;
    *(uint8_t*)0x7fff001ff26c = v2527;
    *(uint8_t*)0x7fff001ff26b = v2528;
    *(uint8_t*)0x7fff001ff26a = v2529;
    *(uint8_t*)0x7fff001ff269 = v2530;
    *(uint128_t*)0x7fff001ff268 = v12734;
    *(uint8_t*)0x7fff001ff267 = 0x0;
    *(uint8_t*)0x7fff001ff266 = 0x0;
    *(uint8_t*)0x7fff001ff265 = 0x0;
    *(uint8_t*)0x7fff001ff264 = 0x0;
    *(uint8_t*)0x7fff001ff263 = 0x0;
    *(uint8_t*)0x7fff001ff262 = 0x0;
    *(uint8_t*)0x7fff001ff261 = 0x0;
    *(uint8_t*)0x7fff001ff260 = 0x0;
    *(uint8_t*)0x7fff001ff25f = 0x0;
    *(uint8_t*)0x7fff001ff25e = 0x0;
    *(uint8_t*)0x7fff001ff25d = 0x0;
    *(uint8_t*)0x7fff001ff25c = 0x0;
    *(uint8_t*)0x7fff001ff25b = 0x0;
    *(uint8_t*)0x7fff001ff25a = 0x0;
    *(uint8_t*)0x7fff001ff259 = 0x0;
    *(uint128_t*)0x7fff001ff258 = 0x0;
    *(uint8_t*)0x7fff001ff257 = 0x0;
    *(uint8_t*)0x7fff001ff256 = 0x0;
    *(uint8_t*)0x7fff001ff255 = 0x0;
    *(uint8_t*)0x7fff001ff254 = 0x0;
    *(uint8_t*)0x7fff001ff253 = 0x0;
    *(uint8_t*)0x7fff001ff252 = 0x0;
    *(uint8_t*)0x7fff001ff251 = 0x0;
    *(uint8_t*)0x7fff001ff250 = 0x0;
    *(uint8_t*)0x7fff001ff24f = 0x0;
    *(uint8_t*)0x7fff001ff24e = 0x0;
    *(uint8_t*)0x7fff001ff24d = 0x0;
    *(uint8_t*)0x7fff001ff24c = 0x0;
    *(uint8_t*)0x7fff001ff24b = 0x0;
    *(uint8_t*)0x7fff001ff24a = 0x0;
    *(uint8_t*)0x7fff001ff249 = 0x0;
    *(uint128_t*)0x7fff001ff248 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t547;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff247 = v2472;
    *(uint8_t*)0x7fff001ff246 = v2473;
    *(uint8_t*)0x7fff001ff245 = v2474;
    *(uint8_t*)0x7fff001ff244 = v2475;
    *(uint8_t*)0x7fff001ff243 = v2476;
    *(uint8_t*)0x7fff001ff242 = v2477;
    *(uint8_t*)0x7fff001ff241 = v2478;
    *(uint8_t*)0x7fff001ff240 = v2479;
    *(uint8_t*)0x7fff001ff23f = v11177;
    *(uint8_t*)0x7fff001ff23e = v11178;
    *(uint8_t*)0x7fff001ff23d = v11179;
    *(uint8_t*)0x7fff001ff23c = v11180;
    *(uint8_t*)0x7fff001ff23b = v11181;
    *(uint8_t*)0x7fff001ff23a = v11182;
    *(uint8_t*)0x7fff001ff239 = v11183;
    *(uint128_t*)0x7fff001ff238 = v12825;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t548;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff237 = v2450;
    *(uint8_t*)0x7fff001ff236 = v2451;
    *(uint8_t*)0x7fff001ff235 = v2452;
    *(uint8_t*)0x7fff001ff234 = v2453;
    *(uint8_t*)0x7fff001ff233 = v2454;
    *(uint8_t*)0x7fff001ff232 = v2455;
    *(uint8_t*)0x7fff001ff231 = v2456;
    *(uint8_t*)0x7fff001ff230 = v2457;
    *(uint8_t*)0x7fff001ff22f = v2431;
    *(uint8_t*)0x7fff001ff22e = v2432;
    *(uint8_t*)0x7fff001ff22d = v2433;
    *(uint8_t*)0x7fff001ff22c = v2434;
    *(uint8_t*)0x7fff001ff22b = v2435;
    *(uint8_t*)0x7fff001ff22a = v2436;
    *(uint8_t*)0x7fff001ff229 = v2437;
    *(uint128_t*)0x7fff001ff228 = v12856;
    *(uint8_t*)0x7fff001ff227 = 0x0;
    *(uint8_t*)0x7fff001ff226 = 0x0;
    *(uint8_t*)0x7fff001ff225 = 0x0;
    *(uint8_t*)0x7fff001ff224 = 0x0;
    *(uint8_t*)0x7fff001ff223 = 0x0;
    *(uint8_t*)0x7fff001ff222 = 0x0;
    *(uint8_t*)0x7fff001ff221 = 0x0;
    *(uint8_t*)0x7fff001ff220 = 0x0;
    *(uint8_t*)0x7fff001ff21f = 0x0;
    *(uint8_t*)0x7fff001ff21e = 0x0;
    *(uint8_t*)0x7fff001ff21d = 0x0;
    *(uint8_t*)0x7fff001ff21c = 0x0;
    *(uint8_t*)0x7fff001ff21b = 0x0;
    *(uint8_t*)0x7fff001ff21a = 0x0;
    *(uint8_t*)0x7fff001ff219 = 0x0;
    *(uint128_t*)0x7fff001ff218 = 0x0;
    *(uint8_t*)0x7fff001ff217 = 0x0;
    *(uint8_t*)0x7fff001ff216 = 0x0;
    *(uint8_t*)0x7fff001ff215 = 0x0;
    *(uint8_t*)0x7fff001ff214 = 0x0;
    *(uint8_t*)0x7fff001ff213 = 0x0;
    *(uint8_t*)0x7fff001ff212 = 0x0;
    *(uint8_t*)0x7fff001ff211 = 0x0;
    *(uint8_t*)0x7fff001ff210 = 0x0;
    *(uint8_t*)0x7fff001ff20f = 0x0;
    *(uint8_t*)0x7fff001ff20e = 0x0;
    *(uint8_t*)0x7fff001ff20d = 0x0;
    *(uint8_t*)0x7fff001ff20c = 0x1;
    *(uint8_t*)0x7fff001ff20b = 0x40;
    *(uint8_t*)0x7fff001ff20a = 0x0;
    *(uint8_t*)0x7fff001ff209 = 0x3d;
    *(uint128_t*)0x7fff001ff208 = 0x140003dc3;
    *(uint8_t*)0x7fff001ff207 = 0x0;
    *(uint8_t*)0x7fff001ff206 = 0x0;
    *(uint8_t*)0x7fff001ff205 = 0x0;
    *(uint8_t*)0x7fff001ff204 = 0x0;
    *(uint8_t*)0x7fff001ff203 = 0x0;
    *(uint8_t*)0x7fff001ff202 = 0x0;
    *(uint8_t*)0x7fff001ff201 = 0x0;
    *(uint8_t*)0x7fff001ff200 = 0x0;
    *(uint8_t*)0x7fff001ff1ff = 0x0;
    *(uint8_t*)0x7fff001ff1fe = 0x0;
    *(uint8_t*)0x7fff001ff1fd = 0x0;
    *(uint8_t*)0x7fff001ff1fc = 0x0;
    *(uint8_t*)0x7fff001ff1fb = 0x0;
    *(uint8_t*)0x7fff001ff1fa = 0x0;
    *(uint8_t*)0x7fff001ff1f9 = 0x0;
    *(uint128_t*)0x7fff001ff1f8 = 0x0;
    *(uint8_t*)0x7fff001ff1f7 = 0x0;
    *(uint8_t*)0x7fff001ff1f6 = 0x0;
    *(uint8_t*)0x7fff001ff1f5 = 0x7f;
    *(uint8_t*)0x7fff001ff1f4 = 0xff;
    *(uint8_t*)0x7fff001ff1f3 = 0x0;
    *(uint8_t*)0x7fff001ff1f2 = 0x1f;
    *(uint8_t*)0x7fff001ff1f1 = 0xf0;
    *(uint8_t*)0x7fff001ff1f0 = 0x0;
    *(uint8_t*)0x7fff001ff1ef = 0x0;
    *(uint8_t*)0x7fff001ff1ee = 0x0;
    *(uint8_t*)0x7fff001ff1ed = 0x0;
    *(uint8_t*)0x7fff001ff1ec = 0x0;
    *(uint8_t*)0x7fff001ff1eb = 0x0;
    *(uint8_t*)0x7fff001ff1ea = 0x0;
    *(uint8_t*)0x7fff001ff1e9 = 0x0;
    *(uint128_t*)0x7fff001ff1e8 = 0x7fff001ff0000000000000000000;
    *(uint8_t*)0x7fff001ff1e7 = 0x0;
    *(uint8_t*)0x7fff001ff1e6 = 0x0;
    *(uint8_t*)0x7fff001ff1e5 = 0x0;
    *(uint8_t*)0x7fff001ff1e4 = 0x0;
    *(uint8_t*)0x7fff001ff1e3 = 0x0;
    *(uint8_t*)0x7fff001ff1e2 = 0x0;
    *(uint8_t*)0x7fff001ff1e1 = 0x0;
    *(uint8_t*)0x7fff001ff1e0 = 0x0;
    *(uint8_t*)0x7fff001ff1df = 0x0;
    *(uint8_t*)0x7fff001ff1de = 0x0;
    *(uint8_t*)0x7fff001ff1dd = 0x0;
    *(uint8_t*)0x7fff001ff1dc = 0x0;
    *(uint8_t*)0x7fff001ff1db = 0x0;
    *(uint8_t*)0x7fff001ff1da = 0x0;
    *(uint8_t*)0x7fff001ff1d9 = 0x0;
    *(uint128_t*)0x7fff001ff1d8 = 0x2;
    *(uint8_t*)0x7fff001ff1d7 = 0x0;
    *(uint8_t*)0x7fff001ff1d6 = 0x0;
    *(uint8_t*)0x7fff001ff1d5 = 0x0;
    *(uint8_t*)0x7fff001ff1d4 = 0x0;
    *(uint8_t*)0x7fff001ff1d3 = 0x0;
    *(uint8_t*)0x7fff001ff1d2 = 0x0;
    *(uint8_t*)0x7fff001ff1d1 = 0x0;
    *(uint8_t*)0x7fff001ff1d0 = 0x0;
    *(uint8_t*)0x7fff001ff1cf = 0x0;
    *(uint8_t*)0x7fff001ff1ce = 0x0;
    *(uint8_t*)0x7fff001ff1cd = 0x0;
    *(uint8_t*)0x7fff001ff1cc = 0x0;
    *(uint8_t*)0x7fff001ff1cb = 0x0;
    *(uint8_t*)0x7fff001ff1ca = 0x0;
    *(uint8_t*)0x7fff001ff1c9 = 0x0;
    *(uint128_t*)0x7fff001ff1c8 = 0x0;
    *(uint8_t*)0x7fff001ff1c7 = 0x0;
    *(uint8_t*)0x7fff001ff1c6 = 0x0;
    *(uint8_t*)0x7fff001ff1c5 = 0x0;
    *(uint8_t*)0x7fff001ff1c4 = 0x0;
    *(uint8_t*)0x7fff001ff1c3 = 0x0;
    *(uint8_t*)0x7fff001ff1c2 = 0x0;
    *(uint8_t*)0x7fff001ff1c1 = 0x0;
    *(uint8_t*)0x7fff001ff1c0 = 0x0;
    *(uint8_t*)0x7fff001ff1bf = 0x0;
    *(uint8_t*)0x7fff001ff1be = 0x0;
    *(uint8_t*)0x7fff001ff1bd = 0x0;
    *(uint8_t*)0x7fff001ff1bc = 0x0;
    *(uint8_t*)0x7fff001ff1bb = 0x0;
    *(uint8_t*)0x7fff001ff1ba = 0x0;
    *(uint8_t*)0x7fff001ff1b9 = 0x0;
    *(uint128_t*)0x7fff001ff1b8 = 0x0;
    *(uint8_t*)0x7fff001ff1b7 = 0x0;
    *(uint8_t*)0x7fff001ff1b6 = 0x0;
    *(uint8_t*)0x7fff001ff1b5 = 0x0;
    *(uint8_t*)0x7fff001ff1b4 = 0x0;
    *(uint8_t*)0x7fff001ff1b3 = 0x0;
    *(uint8_t*)0x7fff001ff1b2 = 0x0;
    *(uint8_t*)0x7fff001ff1b1 = 0x0;
    *(uint8_t*)0x7fff001ff1b0 = 0x0;
    *(uint8_t*)0x7fff001ff1af = 0x0;
    *(uint8_t*)0x7fff001ff1ae = 0x0;
    *(uint8_t*)0x7fff001ff1ad = 0x0;
    *(uint8_t*)0x7fff001ff1ac = 0x0;
    *(uint8_t*)0x7fff001ff1ab = 0x0;
    *(uint8_t*)0x7fff001ff1aa = 0x0;
    *(uint8_t*)0x7fff001ff1a9 = 0x0;
    *(uint128_t*)0x7fff001ff1a8 = 0x0;
    *(uint8_t*)0x7fff001ff1a7 = 0x0;
    *(uint8_t*)0x7fff001ff1a6 = 0x0;
    *(uint8_t*)0x7fff001ff1a5 = 0x0;
    *(uint8_t*)0x7fff001ff1a4 = 0x0;
    *(uint8_t*)0x7fff001ff1a3 = 0x0;
    *(uint8_t*)0x7fff001ff1a2 = 0x0;
    *(uint8_t*)0x7fff001ff1a1 = 0x0;
    *(uint8_t*)0x7fff001ff1a0 = 0x0;
    *(uint8_t*)0x7fff001ff19f = 0x0;
    *(uint8_t*)0x7fff001ff19e = 0x0;
    *(uint8_t*)0x7fff001ff19d = 0x0;
    *(uint8_t*)0x7fff001ff19c = 0x0;
    *(uint8_t*)0x7fff001ff19b = 0x0;
    *(uint8_t*)0x7fff001ff19a = 0x0;
    *(uint8_t*)0x7fff001ff199 = 0x0;
    *(uint128_t*)0x7fff001ff198 = 0x0;
    *(uint8_t*)0x7fff001ff197 = 0x0;
    *(uint8_t*)0x7fff001ff196 = 0x0;
    *(uint8_t*)0x7fff001ff195 = 0x0;
    *(uint8_t*)0x7fff001ff194 = 0x0;
    *(uint8_t*)0x7fff001ff193 = 0x0;
    *(uint8_t*)0x7fff001ff192 = 0x0;
    *(uint8_t*)0x7fff001ff191 = 0x0;
    *(uint8_t*)0x7fff001ff190 = 0x0;
    *(uint8_t*)0x7fff001ff18f = 0x0;
    *(uint8_t*)0x7fff001ff18e = 0x0;
    *(uint8_t*)0x7fff001ff18d = 0x0;
    *(uint8_t*)0x7fff001ff18c = 0x0;
    *(uint8_t*)0x7fff001ff18b = 0x0;
    *(uint8_t*)0x7fff001ff18a = 0x0;
    *(uint8_t*)0x7fff001ff189 = 0x0;
    *(uint128_t*)0x7fff001ff188 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t549;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff187 = v2143;
    *(uint8_t*)0x7fff001ff186 = v2144;
    *(uint8_t*)0x7fff001ff185 = v2145;
    *(uint8_t*)0x7fff001ff184 = v2146;
    *(uint8_t*)0x7fff001ff183 = v2147;
    *(uint8_t*)0x7fff001ff182 = v2148;
    *(uint8_t*)0x7fff001ff181 = v2149;
    *(uint8_t*)0x7fff001ff180 = v2150;
    *(uint8_t*)0x7fff001ff17f = v6047;
    *(uint8_t*)0x7fff001ff17e = v6048;
    *(uint8_t*)0x7fff001ff17d = v6049;
    *(uint8_t*)0x7fff001ff17c = v6050;
    *(uint8_t*)0x7fff001ff17b = v6051;
    *(uint8_t*)0x7fff001ff17a = v6052;
    *(uint8_t*)0x7fff001ff179 = v6053;
    *(uint128_t*)0x7fff001ff178 = v13187;
    *(uint8_t*)0x7fff001ff177 = 0x0;
    *(uint8_t*)0x7fff001ff176 = 0x0;
    *(uint8_t*)0x7fff001ff175 = 0x0;
    *(uint8_t*)0x7fff001ff174 = 0x0;
    *(uint8_t*)0x7fff001ff173 = 0x0;
    *(uint8_t*)0x7fff001ff172 = 0x0;
    *(uint8_t*)0x7fff001ff171 = 0x0;
    *(uint8_t*)0x7fff001ff170 = 0x0;
    *(uint8_t*)0x7fff001ff16f = 0x0;
    *(uint8_t*)0x7fff001ff16e = 0x0;
    *(uint8_t*)0x7fff001ff16d = 0x0;
    *(uint8_t*)0x7fff001ff16c = 0x0;
    *(uint8_t*)0x7fff001ff16b = 0x0;
    *(uint8_t*)0x7fff001ff16a = 0x0;
    *(uint8_t*)0x7fff001ff169 = 0x0;
    *(uint128_t*)0x7fff001ff168 = 0x0;
    *(uint8_t*)0x7fff001ff167 = 0x0;
    *(uint8_t*)0x7fff001ff166 = 0x0;
    *(uint8_t*)0x7fff001ff165 = 0x0;
    *(uint8_t*)0x7fff001ff164 = 0x0;
    *(uint8_t*)0x7fff001ff163 = 0x0;
    *(uint8_t*)0x7fff001ff162 = 0x0;
    *(uint8_t*)0x7fff001ff161 = 0x0;
    *(uint8_t*)0x7fff001ff160 = 0x0;
    *(uint8_t*)0x7fff001ff15f = 0x0;
    *(uint8_t*)0x7fff001ff15e = 0x0;
    *(uint8_t*)0x7fff001ff15d = 0x0;
    *(uint8_t*)0x7fff001ff15c = 0x0;
    *(uint8_t*)0x7fff001ff15b = 0x0;
    *(uint8_t*)0x7fff001ff15a = 0x0;
    *(uint8_t*)0x7fff001ff159 = 0x0;
    *(uint128_t*)0x7fff001ff158 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t550;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff157 = v10823;
    *(uint8_t*)0x7fff001ff156 = v10824;
    *(uint8_t*)0x7fff001ff155 = v10825;
    *(uint8_t*)0x7fff001ff154 = v10826;
    *(uint8_t*)0x7fff001ff153 = v10827;
    *(uint8_t*)0x7fff001ff152 = v10828;
    *(uint8_t*)0x7fff001ff151 = v10829;
    *(uint8_t*)0x7fff001ff14f = v10812;
    *(uint8_t*)0x7fff001ff14e = v10813;
    *(uint8_t*)0x7fff001ff14d = v10814;
    *(uint8_t*)0x7fff001ff14c = v10815;
    *(uint8_t*)0x7fff001ff14b = v10816;
    *(uint8_t*)0x7fff001ff14a = v10817;
    *(uint8_t*)0x7fff001ff149 = v10818;
    *(uint128_t*)0x7fff001ff148 = v13278;

    // 0x14227178f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001ff148 = v13333;

    // 0x1422717a0: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff2ef = 0x95;
    *(uint8_t*)0x7fff001ff2ee = 0xee;
    *(uint8_t*)0x7fff001ff2ed = 0xce;
    *(uint8_t*)0x7fff001ff2ec = 0x9c;
    *(uint8_t*)0x7fff001ff2eb = 0x35;
    *(uint8_t*)0x7fff001ff2ea = 0x2a;
    *(uint8_t*)0x7fff001ff2e9 = 0xea;
    *(uint64_t*)0x7fff001ff2e8 = v13354;

    // 0x1400d2a6e: push rbp
    *(uint8_t*)0x7fff001ff137 = t551;
    *(uint8_t*)0x7fff001ff136 = t552;
    *(uint8_t*)0x7fff001ff135 = t553;
    *(uint8_t*)0x7fff001ff134 = t554;
    *(uint8_t*)0x7fff001ff133 = t555;
    *(uint8_t*)0x7fff001ff132 = t556;
    *(uint8_t*)0x7fff001ff131 = t557;
    *(uint64_t*)0x7fff001ff130 = v12492;

    // 0x1400d2a98: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xf976683f7d8dfa2d;

    // 0x1400d2a9b: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001ff12f = 0x1;

    // 0x1400d2aab: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xf976683f7d8dfa2e;

    // 0x1400d2ae1: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001ff10f = 0x0;
    *(uint8_t*)0x7fff001ff10e = 0x0;
    *(uint8_t*)0x7fff001ff10d = 0x0;
    *(uint8_t*)0x7fff001ff10c = 0x0;
    *(uint8_t*)0x7fff001ff10b = 0x0;
    *(uint8_t*)0x7fff001ff10a = 0x0;
    *(uint8_t*)0x7fff001ff109 = 0x0;
    *(uint64_t*)0x7fff001ff108 = v13417;

    // 0x1400d2af8: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001ff11f = 0x95;
    *(uint8_t*)0x7fff001ff11e = 0xee;
    *(uint8_t*)0x7fff001ff11d = 0xce;
    *(uint8_t*)0x7fff001ff11c = 0x9c;
    *(uint8_t*)0x7fff001ff11b = 0x35;
    *(uint8_t*)0x7fff001ff11a = 0x2a;
    *(uint8_t*)0x7fff001ff119 = 0xea;
    *(uint64_t*)0x7fff001ff118 = v13419;

    // 0x1400d2b09: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001ff117 = 0x0;
    *(uint8_t*)0x7fff001ff116 = 0x0;
    *(uint8_t*)0x7fff001ff115 = 0x0;
    *(uint8_t*)0x7fff001ff114 = 0x0;
    *(uint8_t*)0x7fff001ff113 = 0x0;
    *(uint8_t*)0x7fff001ff112 = 0x0;
    *(uint8_t*)0x7fff001ff111 = 0x0;
    *(uint64_t*)0x7fff001ff110 = v13553;

    // 0x1400d2b6e: cmp rcx, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400d2b7f: cmp r11, rdx
    *(bytes<0>*)<sym> = v13652;

    // 0x1400d2cb8: cmp rsi, rax
    *(bytes<0>*)<sym> = t558;

    // 0x1400d2cc7: and r10d, edx
    *(bytes<0>*)<sym> = t559;

    // 0x1400d2dbf: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001ff127 = 0x0;
    *(uint8_t*)0x7fff001ff126 = 0x0;
    *(uint8_t*)0x7fff001ff125 = 0x0;
    *(uint8_t*)0x7fff001ff124 = 0x0;
    *(uint8_t*)0x7fff001ff123 = 0x0;
    *(uint8_t*)0x7fff001ff122 = 0x0;
    *(uint8_t*)0x7fff001ff121 = 0x0;
    *(uint64_t*)0x7fff001ff120 = v14395;

    // 0x1400d2dd3: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xa848bd8eb29fdea6;

    // 0x1400d2e3a: mov qword ptr [r8 + rbx], r9
    *(uint8_t*)0x7fff001ff107 = 0xd7;
    *(uint8_t*)0x7fff001ff106 = 0xff;
    *(uint8_t*)0x7fff001ff105 = 0xbe;
    *(uint8_t*)0x7fff001ff104 = 0x32;
    *(uint8_t*)0x7fff001ff103 = 0x15;
    *(uint8_t*)0x7fff001ff102 = 0x90;
    *(uint8_t*)0x7fff001ff101 = 0xb5;
    *(uint64_t*)0x7fff001ff100 = v13762;

    // 0x1400d2e6f: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001ff14f = t560;
    *(uint8_t*)0x7fff001ff14e = t561;
    *(uint8_t*)0x7fff001ff14d = t562;
    *(uint8_t*)0x7fff001ff14c = t563;
    *(uint8_t*)0x7fff001ff14b = t564;
    *(uint8_t*)0x7fff001ff14a = t565;
    *(uint8_t*)0x7fff001ff149 = t566;
    *(uint64_t*)0x7fff001ff148 = v14585;

    // 0x1400d2e8f: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001ff157 = t567;
    *(uint8_t*)0x7fff001ff156 = t568;
    *(uint8_t*)0x7fff001ff155 = t569;
    *(uint8_t*)0x7fff001ff154 = t570;
    *(uint8_t*)0x7fff001ff153 = t571;
    *(uint8_t*)0x7fff001ff152 = t572;
    *(uint8_t*)0x7fff001ff151 = t573;
    *(uint64_t*)0x7fff001ff150 = v14651;

    // 0x1400d2ea2: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001ff23f = 0x0;
    *(uint8_t*)0x7fff001ff23e = 0x0;
    *(uint8_t*)0x7fff001ff23d = 0x0;
    *(uint8_t*)0x7fff001ff23c = 0x0;
    *(uint8_t*)0x7fff001ff23b = 0x0;
    *(uint8_t*)0x7fff001ff23a = 0x0;
    *(uint8_t*)0x7fff001ff239 = 0x0;
    *(uint64_t*)0x7fff001ff238 = v14684;

    // 0x1400d2eb7: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001ff26f = v12526;
    *(uint8_t*)0x7fff001ff26e = v12527;
    *(uint8_t*)0x7fff001ff26d = v12528;
    *(uint8_t*)0x7fff001ff26c = v12529;
    *(uint8_t*)0x7fff001ff26b = v12530;
    *(uint8_t*)0x7fff001ff26a = v12531;
    *(uint8_t*)0x7fff001ff269 = v12532;
    *(uint64_t*)0x7fff001ff268 = v14722;

    // 0x1403c52be: call 0x14038d18e
    *(uint8_t*)0x7fff001ff147 = 0x0;
    *(uint8_t*)0x7fff001ff146 = 0x0;
    *(uint8_t*)0x7fff001ff145 = 0x0;
    *(uint8_t*)0x7fff001ff144 = 0x1;
    *(uint8_t*)0x7fff001ff143 = 0x40;
    *(uint8_t*)0x7fff001ff142 = 0x3c;
    *(uint8_t*)0x7fff001ff141 = 0x52;
    *(uint64_t*)0x7fff001ff140 = 0x1403c52c3;
```
