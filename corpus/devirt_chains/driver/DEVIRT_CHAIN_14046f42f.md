# Devirtualized pseudocode — chain driver_14046f42f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14046f42f` |
| seed | `0x142cc2827fe4173d` |
| insns_emulated | `4000` |
| expected_insns | `1836` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x7ef24d32e412f01a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2015 |
| raw mem_writes | 7394 |
| stmts after lifting | 6559 |
| constant-only writes before fold | 4059 |
| constant-only writes after fold  | 4059 |
| byte-stores coalesced | 468 |
| stmts killed by DCE | 3000 |
| CSE duplicate RHS avoided | 88 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.00 |

## Final register state (meta.final_regs)

```
   rax = 0x107df725c1f9f68a
   rcx = 0xcfa930bc9245252e
   rdx = 0x0
   r12 = 0x7fff001feec4
   r13 = 0x2000000
   rsp = 0x7fff001fedf8
   rip = 0x7ef24d32e412f01c
```

## CSE common sub-expressions

```
    t1 = (v3560 - v3203)
    t2 = (v3570 - v3553)
    t3 = (v3580 + v3572)
    t4 = (v3553 + v3203)
    t5 = (v3691 - v3684)
    t6 = (v3701 + v3693)
    t7 = (v3684 + v3203)
    t8 = (v3562 - v3754)
    t9 = (v3769 + v3761)
   t10 = (v3754 + v3203)
   t11 = (v3897 * v3203)
   t12 = (v3903 * v3244)
   t13 = zext<?>(v3911)
   t14 = zext<?>(v3914)
   t15 = zext<?>(v3922)
   t16 = zext<?>(v3927)
   t17 = (v3935 >> 0x1d)
   t18 = (v3968 >> 0x1d)
   t19 = zext<?>(v3977)
   t20 = zext<?>(v3980)
   t21 = concat(0x0, (((~(v3997) & ~(v4001)) == 1) ? 0x1 : 0x0))
   t22 = zext<?>(v4005)
   t23 = zext<?>(v4008)
   t24 = (v4009 << 0x1d)
   t25 = (v3928 | v4019)
   t26 = zext<?>(v4033)
   t27 = (v3905 >> 0x3a)
   t28 = (v3899 >> 0x3a)
   t29 = concat(extract<63:8>(v4041), (extract<7:0>(v4041) + extract<7:0>(v4048)))
   t30 = concat(extract<63:8>(v3981), (((~(v4076) & ~(v4080)) == 1) ? 0x1 : 0x0))
   t31 = concat(extract<63:8>(v3813), ((v4102 == 1) ? 0x1 : 0x0))
   t32 = concat(0x0, ((((~(v3997) & ~(v4001)) == 1) ? 0x1 : 0x0) & ((v4102 == 1) ? 0x1 : 0x0)))
   t33 = concat(0x0, (((((~(v3997) & ~(v4001)) == 1) ? 0x1 : 0x0) & ((v4102 == 1) ? 0x1 : 0x0)) | (((~(v4076) & ~(v4080)) == 1) ? 0x1 : 0x0)))
   t34 = concat(0x0, ((((((~(v3997) & ~(v4001)) == 1) ? 0x1 : 0x0) & ((v4102 == 1) ? 0x1 : 0x0)) | (((~(v4076) & ~(v4080)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v4041) + extract<7:0>(v4048))))
   t35 = zext<?>(v4129)
   t36 = (v4130 << 0x3a)
   t37 = (v4026 & v4139)
   t38 = (v4141 | v4132)
   t39 = (v4289 - v4148)
   t40 = zext<?>(v5266)
   t41 = zext<?>(v5271)
   t42 = (v5279 * v3175)
   t43 = zext<?>(v5285)
   t44 = zext<?>(v5288)
   t45 = zext<?>(v5296)
   t46 = zext<?>(v5299)
   t47 = zext<?>(v5308)
   t48 = (v5316 >> 0x1d)
   t49 = zext<?>(v5325)
   t50 = zext<?>(v5328)
   t51 = (v5336 >> 0x1d)
   t52 = concat(0x0, (((~(v5354) & ~(v5358)) == 1) ? 0x1 : 0x0))
   t53 = zext<?>(v5362)
   t54 = zext<?>(v5371)
   t55 = zext<?>(v5374)
   t56 = zext<?>(v5390)
   t57 = (v5391 << 0x1d)
   t58 = (v5309 | v5401)
   t59 = zext<?>(v5415)
   t60 = (v5264 >> 0x3a)
   t61 = (v5281 >> 0x3a)
   t62 = concat(extract<63:8>(v5430), ((extract<7:0>(v5430) + extract<7:0>(v5423)) + zext<?>(v5439)))
   t63 = concat(0x6000000004, (((~(v5468) & ~(v5472)) == 1) ? 0x1 : 0x0))
   t64 = concat(extract<63:8>(v5416), ((v5481 == 1) ? 0x1 : 0x0))
   t65 = concat(0x0, ((((~(v5354) & ~(v5358)) == 1) ? 0x1 : 0x0) & ((v5481 == 1) ? 0x1 : 0x0)))
   t66 = concat(0x0, (((((~(v5354) & ~(v5358)) == 1) ? 0x1 : 0x0) & ((v5481 == 1) ? 0x1 : 0x0)) | (((~(v5468) & ~(v5472)) == 1) ? 0x1 : 0x0)))
   t67 = concat(0x0, ((((((~(v5354) & ~(v5358)) == 1) ? 0x1 : 0x0) & ((v5481 == 1) ? 0x1 : 0x0)) | (((~(v5468) & ~(v5472)) == 1) ? 0x1 : 0x0)) + ((extract<7:0>(v5430) + extract<7:0>(v5423)) + zext<?>(v5439))))
   t68 = zext<?>(v5508)
   t69 = (v5509 << 0x3a)
   t70 = (v5408 & v5518)
   t71 = (v5520 - v5527)
   t72 = (v5529 + v5511)
   t73 = (v7012 ^ v7008)
   t74 = (v7014 * v7008)
   t75 = (v7025 >> 0x3c)
   t76 = (v7034 >> 0x20)
   t77 = (v7036 >> (zext<64>(extract<7:0>(v7027)) & 0x3f))
   t78 = (v7052 ^ v7050)
   t79 = (v7054 * v7050)
   t80 = (v7065 >> 0x3c)
   t81 = (v7074 >> 0x20)
   t82 = (v7076 >> (zext<64>(extract<7:0>(v7067)) & 0x3f))
   t83 = (v7043 ^ v7021)
   t84 = (v7090 * v7008)
   t85 = (v7083 ^ v7061)
   t86 = (v7101 * v7050)
   t87 = (v7097 ^ v7108)
   t88 = (v7119 ^ v7112)
   t89 = (v7010 ^ v7128)
   t90 = (v7132 * v7128)
   t91 = (v7143 >> 0x3c)
   t92 = (v7152 >> 0x20)
   t93 = (v7154 >> (zext<64>(extract<7:0>(v7145)) & 0x3f))
   t94 = (v7161 ^ v7139)
   t95 = (v7168 * v7128)
   t96 = (v7175 ^ v7108)
   t97 = (v7208 ^ v7201)
   t98 = concat(0x0, ((v7222 == 1) ? 0x1 : 0x0))
   t99 = (v7235 ^ v7233)
  t100 = (v7237 * v7233)
  t101 = (v7248 >> 0x3c)
  t102 = (v7257 >> 0x20)
  t103 = (v7259 >> (zext<64>(extract<7:0>(v7250)) & 0x3f))
  t104 = (v7266 ^ v7244)
  t105 = (v7273 * v7233)
  t106 = (v7280 ^ v7108)
  t107 = (v7291 ^ v7284)
  t108 = (v7293 | v7121)
  t109 = (v7217 | v7300)
  t110 = concat(0x0, ((v7330 == 0) ? 0x1 : 0x0))
  t111 = (v7518 ^ v7514)
  t112 = (v7520 * v7514)
  t113 = (v7531 >> 0x3c)
  t114 = (v7540 >> 0x20)
  t115 = (v7542 >> (zext<64>(extract<7:0>(v7533)) & 0x3f))
  t116 = (v7549 ^ v7527)
  t117 = (v7565 ^ v7563)
  t118 = (v7567 * v7563)
  t119 = (v7578 >> 0x3c)
  t120 = (v7587 >> 0x20)
  t121 = (v7589 >> (zext<64>(extract<7:0>(v7580)) & 0x3f))
  t122 = (v7556 * v7514)
  t123 = (v7596 ^ v7574)
  t124 = (v7607 * v7563)
  t125 = (v7603 ^ v7614)
  t126 = concat(0x0, ((v7668 == 1) ? 0x1 : 0x0))
  t127 = (v7685 ^ v7683)
  t128 = (v7687 * v7683)
  t129 = (v7698 >> 0x3c)
  t130 = (v7707 >> 0x20)
  t131 = (v7709 >> (zext<64>(extract<7:0>(v7700)) & 0x3f))
  t132 = (v7716 ^ v7694)
  t133 = (v7723 * v7683)
  t134 = (v7730 ^ v7614)
  t135 = concat(0x0, ((v7749 == 1) ? 0x1 : 0x0))
  t136 = (v7759 ^ v7757)
  t137 = (v7761 * v7757)
  t138 = (v7772 >> 0x3c)
  t139 = (v7781 >> 0x20)
  t140 = (v7783 >> (zext<64>(extract<7:0>(v7774)) & 0x3f))
  t141 = (v7790 ^ v7768)
  t142 = (v7797 * v7757)
  t143 = zext<?>(v7808)
  t144 = concat(extract<63:8>(v7809), (((v7668 == 1) ? 0x1 : 0x0) & ((v7749 == 1) ? 0x1 : 0x0)))
  t145 = concat(extract<63:8>(v7809), 0x0)
  t146 = (v7804 ^ v7614)
  t147 = concat(0x0, ((v7847 == 1) ? 0x1 : 0x0))
  t148 = zext<?>(v7857)
  t149 = (v7516 ^ v7867)
  t150 = (v7869 * v7867)
  t151 = (v7880 >> 0x3c)
  t152 = (v7889 >> 0x20)
  t153 = (v7891 >> (zext<64>(extract<7:0>(v7882)) & 0x3f))
  t154 = (v7898 ^ v7876)
  t155 = (v7905 * v7867)
  t156 = (v7912 ^ v7614)
  t157 = (v7968 + v7960)
  t158 = (v8137 + v8145)
  t159 = (v8147 - v8076)
  t160 = (v8149 - v8067)
  t161 = (v8276 * v8145)
  t162 = (v8278 + v8137)
  t163 = (v8282 - v8076)
  t164 = (v8290 - v8067)
  t165 = (v8455 + v8453)
  t166 = (v8457 - v8076)
  t167 = (v8479 * v8453)
  t168 = (v8496 * v8453)
  t169 = (v8455 + v8502)
  t170 = (v8504 - v8076)
  t171 = (v8498 + v8455)
  t172 = (v8455 + v8481)
  t173 = (v8530 - v8076)
  t174 = (v8522 - v8076)
  t175 = concat(0x0, ((v8707 == 1) ? 0x1 : 0x0))
  t176 = zext<?>(v8711)
  t177 = zext<?>(v8714)
  t178 = zext<?>(v8753)
  t179 = zext<?>(v8763)
  t180 = (v8802 * v8784)
  t181 = (v8808 + v8804)
  t182 = (v8810 * v3147)
  t183 = (v8853 * v8502)
  t184 = (v8896 * v8898)
  t185 = -(v9241)
  t186 = (v9737 - v9717)
  t187 = (v9866 * v3244)
  t188 = zext<?>(v9885)
  t189 = zext<?>(v9888)
  t190 = zext<?>(v9898)
  t191 = zext<?>(v9901)
  t192 = zext<?>(v10193)
  t193 = zext<?>(v10205)
  t194 = zext<?>(v10215)
  t195 = zext<?>(v10224)
  t196 = zext<?>(v10232)
  t197 = zext<?>(v10252)
  t198 = zext<?>(v10261)
  t199 = zext<?>(v10269)
  t200 = zext<?>(v10280)
  t201 = zext<?>(v10290)
  t202 = zext<?>(v10302)
  t203 = zext<?>(v10310)
  t204 = zext<?>(v10331)
  t205 = zext<?>(v10341)
  t206 = zext<?>(v10378)
  t207 = zext<?>(v10417)
  t208 = zext<?>(v10438)
  t209 = (v10447 >> 0x1c)
  t210 = zext<?>(v10456)
  t211 = zext<?>(v10466)
  t212 = zext<?>(v10478)
  t213 = zext<?>(v10501)
  t214 = zext<?>(v10522)
  t215 = zext<?>(v10534)
  t216 = zext<?>(v10542)
  t217 = zext<?>(v10550)
  t218 = zext<?>(v10564)
  t219 = zext<?>(v10599)
  t220 = zext<?>(v10611)
  t221 = zext<?>(v10632)
  t222 = zext<?>(v10640)
  t223 = zext<?>(v10656)
  t224 = concat(0x0, (((~(v10673) & ~(v10677)) == 1) ? 0x1 : 0x0))
  t225 = concat(0x0, (((~(v10697) & ~(v10701)) == 1) ? 0x1 : 0x0))
  t226 = zext<?>(v10705)
  t227 = zext<?>(v10715)
  t228 = zext<?>(v10726)
  t229 = zext<?>(v10729)
  t230 = zext<?>(v10732)
  t231 = zext<?>(v10741)
  t232 = zext<?>(v10761)
  t233 = zext<?>(v10770)
  t234 = zext<?>(v10779)
  t235 = zext<?>(v10788)
  t236 = zext<?>(v10799)
  t237 = zext<?>(v10811)
  t238 = zext<?>(v10821)
  t239 = zext<?>(v10828)
  t240 = zext<?>(v10843)
  t241 = zext<?>(v10862)
  t242 = zext<?>(v10872)
  t243 = zext<?>(v10877)
  t244 = zext<?>(v10893)
  t245 = zext<?>(v10904)
  t246 = zext<?>(v10912)
  t247 = zext<?>(v10922)
  t248 = zext<?>(v10930)
  t249 = zext<?>(v10939)
  t250 = zext<?>(v10949)
  t251 = concat(0x0, (((~(v10977) & ~(v10981)) == 1) ? 0x1 : 0x0))
  t252 = zext<?>(v10994)
  t253 = zext<?>(v11016)
  t254 = zext<?>(v11033)
  t255 = concat(0x0, (((~(v11050) & ~(v11054)) == 1) ? 0x1 : 0x0))
  t256 = zext<?>(v11066)
  t257 = (v11086 >> 0x38)
  t258 = zext<?>(v11095)
  t259 = zext<?>(v11102)
  t260 = zext<?>(v11118)
  t261 = zext<?>(v11132)
  t262 = zext<?>(v11153)
  t263 = zext<?>(v11172)
  t264 = zext<?>(v11182)
  t265 = zext<?>(v11202)
  t266 = zext<?>(v11215)
  t267 = concat(0x0, (((~(v11234) & ~(v11238)) == 1) ? 0x1 : 0x0))
  t268 = zext<?>(v11242)
  t269 = zext<?>(v11251)
  t270 = concat(0x0, (((~(v11268) & ~(v11272)) == 1) ? 0x1 : 0x0))
  t271 = zext<?>(v11278)
  t272 = zext<?>(v11287)
  t273 = concat(0x0, (((~(v11304) & ~(v11308)) == 1) ? 0x1 : 0x0))
  t274 = zext<?>(v11312)
  t275 = zext<?>(v11321)
  t276 = zext<?>(v11330)
  t277 = zext<?>(v11339)
  t278 = zext<?>(v11348)
  t279 = zext<?>(v11357)
  t280 = concat(0x0, (((~(v11374) & ~(v11378)) == 1) ? 0x1 : 0x0))
  t281 = concat(0x0, (((~(v11391) & ~(v11395)) == 1) ? 0x1 : 0x0))
  t282 = zext<?>(v11435)
  t283 = zext<?>(v11444)
  t284 = zext<?>(v11455)
  t285 = zext<?>(v11464)
  t286 = zext<?>(v11473)
  t287 = zext<?>(v11482)
  t288 = zext<?>(v11491)
  t289 = zext<?>(v11500)
  t290 = zext<?>(v11517)
  t291 = zext<?>(v11526)
  t292 = zext<?>(v11535)
  t293 = zext<?>(v11544)
  t294 = zext<?>(v11553)
  t295 = zext<?>(v11563)
  t296 = zext<?>(v11568)
  t297 = zext<?>(v11573)
  t298 = zext<?>(v11581)
  t299 = zext<?>(v11594)
  t300 = zext<?>(v11604)
  t301 = zext<?>(v11613)
  t302 = (v11605 << 0x1d)
  t303 = (v11628 | v11621)
  t304 = concat(extract<63:8>(v11569), (extract<7:0>((v11566 + (v11564 * 0x4))) >> 0x2))
  t305 = concat(extract<63:8>(v11569), ((extract<7:0>((v11566 + (v11564 * 0x4))) >> 0x2) + v4063))
  t306 = concat(extract<63:8>(v11621), ((v11657 == 1) ? 0x1 : 0x0))
  t307 = zext<?>(v11661)
  t308 = concat(extract<63:8>(v11662), ((((~(v10977) & ~(v10981)) == 1) ? 0x1 : 0x0) & ((v11657 == 1) ? 0x1 : 0x0)))
  t309 = concat(extract<63:8>(v11811), (((~(v11673) & ~(v11677)) == 1) ? 0x1 : 0x0))
  t310 = concat(extract<63:8>(v11811), ((((~(v11673) & ~(v11677)) == 1) ? 0x1 : 0x0) | ((((~(v10977) & ~(v10981)) == 1) ? 0x1 : 0x0) & ((v11657 == 1) ? 0x1 : 0x0))))
  t311 = concat(extract<63:8>(v11811), (((((~(v11673) & ~(v11677)) == 1) ? 0x1 : 0x0) | ((((~(v10977) & ~(v10981)) == 1) ? 0x1 : 0x0) & ((v11657 == 1) ? 0x1 : 0x0))) + ((extract<7:0>((v11566 + (v11564 * 0x4))) >> 0x2) + v4063)))
  t312 = (v11843 & v11841)
  t313 = zext<?>(v11853)
  t314 = (v11854 << 0x3a)
  t315 = (v11845 | v11856)
  t316 = (v11906 - v11863)
  t317 = (v11916 + v11863)
  t318 = (v11939 * v3244)
  t319 = (v11941 * v8784)
  t320 = (v11945 + v9868)
  t321 = zext<?>(v12021)
  t322 = concat(extract<63:8>(v12022), (((v7847 == 1) ? 0x1 : 0x0) & ((v7749 == 1) ? 0x1 : 0x0)))
  t323 = concat(extract<63:8>(v12022), 0x0)
  t324 = (v12154 * v12156)
  t325 = (v12156 - v12162)
  t326 = (v12188 - v12178)
  t327 = -(v12178)
  t328 = (v12158 - v12178)
  t329 = (v12461 + v7916)
  t330 = zext<?>(v13556)
  t331 = zext<?>(v13709)
  t332 = zext<?>(v13938)
  t333 = zext<?>(v13977)
  t334 = zext<?>(v14054)
  t335 = zext<?>(v14169)
  t336 = zext<?>(v14208)
  t337 = zext<?>(v14247)
  t338 = (v14602 ^ v14588)
  t339 = zext<?>(v15707)
  t340 = zext<?>(v16088)
  t341 = zext<?>(v16127)
  t342 = zext<?>(v16318)
  t343 = zext<?>(v16395)
  t344 = (v16705 ^ v16553)
  t345 = (v16771 ^ v16553)
  t346 = (v16810 ^ v16553)
  t347 = (v17034 * v17032)
  t348 = (v17040 >> 0x20)
  t349 = (v17049 >> 0x3c)
  t350 = (v17042 >> (zext<64>(extract<7:0>(v17051)) & 0x3f))
  t351 = (v17058 ^ v17036)
  t352 = (v17065 * v17032)
  t353 = (v17072 ^ v17030)
  t354 = (v17083 * v17076)
  t355 = (v17089 ^ v17030)
  t356 = (v17091 ^ v17085)
  t357 = (v17105 * v17076)
  t358 = (v17111 ^ v17107)
  t359 = (v17120 * v17076)
  t360 = (v17126 - v17122)
  t361 = extract<63:56>(v2048)
  t362 = extract<55:48>(v2048)
  t363 = extract<47:40>(v2048)
  t364 = extract<39:32>(v2048)
  t365 = extract<31:24>(v2048)
  t366 = extract<23:16>(v2048)
  t367 = extract<15:8>(v2048)
  t368 = extract<63:56>(v2050)
  t369 = extract<55:48>(v2050)
  t370 = extract<47:40>(v2050)
  t371 = extract<39:32>(v2050)
  t372 = extract<31:24>(v2050)
  t373 = extract<23:16>(v2050)
  t374 = extract<15:8>(v2050)
  t375 = extract<63:56>(v2054)
  t376 = extract<55:48>(v2054)
  t377 = extract<47:40>(v2054)
  t378 = extract<39:32>(v2054)
  t379 = extract<31:24>(v2054)
  t380 = extract<23:16>(v2054)
  t381 = extract<15:8>(v2054)
  t382 = extract<63:56>(v2058)
  t383 = extract<55:48>(v2058)
  t384 = extract<47:40>(v2058)
  t385 = extract<39:32>(v2058)
  t386 = extract<31:24>(v2058)
  t387 = extract<23:16>(v2058)
  t388 = extract<15:8>(v2058)
  t389 = extract<63:56>(v2056)
  t390 = extract<55:48>(v2056)
  t391 = extract<47:40>(v2056)
  t392 = extract<39:32>(v2056)
  t393 = extract<31:24>(v2056)
  t394 = extract<23:16>(v2056)
  t395 = extract<15:8>(v2056)
  t396 = extract<63:56>(v2051)
  t397 = extract<55:48>(v2051)
  t398 = extract<47:40>(v2051)
  t399 = extract<39:32>(v2051)
  t400 = extract<31:24>(v2051)
  t401 = extract<23:16>(v2051)
  t402 = extract<15:8>(v2051)
  t403 = extract<63:56>(v2053)
  t404 = extract<55:48>(v2053)
  t405 = extract<47:40>(v2053)
  t406 = extract<39:32>(v2053)
  t407 = extract<31:24>(v2053)
  t408 = extract<23:16>(v2053)
  t409 = extract<15:8>(v2053)
  t410 = extract<63:56>(v2055)
  t411 = extract<55:48>(v2055)
  t412 = extract<47:40>(v2055)
  t413 = extract<39:32>(v2055)
  t414 = extract<31:24>(v2055)
  t415 = extract<23:16>(v2055)
  t416 = extract<15:8>(v2055)
  t417 = extract<63:56>(v2057)
  t418 = extract<55:48>(v2057)
  t419 = extract<47:40>(v2057)
  t420 = extract<39:32>(v2057)
  t421 = extract<31:24>(v2057)
  t422 = extract<23:16>(v2057)
  t423 = extract<15:8>(v2057)
  t424 = extract<63:56>(v2403)
  t425 = extract<55:48>(v2403)
  t426 = extract<47:40>(v2403)
  t427 = extract<39:32>(v2403)
  t428 = extract<31:24>(v2403)
  t429 = extract<23:16>(v2403)
  t430 = extract<15:8>(v2403)
  t431 = extract<63:56>(v2059)
  t432 = extract<55:48>(v2059)
  t433 = extract<47:40>(v2059)
  t434 = extract<39:32>(v2059)
  t435 = extract<31:24>(v2059)
  t436 = extract<23:16>(v2059)
  t437 = extract<15:8>(v2059)
  t438 = extract<63:56>(v2049)
  t439 = extract<55:48>(v2049)
  t440 = extract<47:40>(v2049)
  t441 = extract<39:32>(v2049)
  t442 = extract<31:24>(v2049)
  t443 = extract<23:16>(v2049)
  t444 = extract<15:8>(v2049)
  t445 = extract<63:56>(v3090)
  t446 = extract<55:48>(v3090)
  t447 = extract<47:40>(v3090)
  t448 = extract<39:32>(v3090)
  t449 = extract<31:24>(v3090)
  t450 = extract<23:16>(v3090)
  t451 = extract<15:8>(v3090)
  t452 = extract<63:56>(v3120)
  t453 = extract<55:48>(v3120)
  t454 = extract<47:40>(v3120)
  t455 = extract<39:32>(v3120)
  t456 = extract<31:24>(v3120)
  t457 = extract<23:16>(v3120)
  t458 = extract<15:8>(v3120)
  t459 = extract<63:56>(v3162)
  t460 = extract<55:48>(v3162)
  t461 = extract<47:40>(v3162)
  t462 = extract<39:32>(v3162)
  t463 = extract<31:24>(v3162)
  t464 = extract<23:16>(v3162)
  t465 = extract<15:8>(v3162)
  t466 = extract<63:56>(v3175)
  t467 = extract<55:48>(v3175)
  t468 = extract<47:40>(v3175)
  t469 = extract<39:32>(v3175)
  t470 = extract<31:24>(v3175)
  t471 = extract<23:16>(v3175)
  t472 = extract<15:8>(v3175)
  t473 = extract<63:56>(v3190)
  t474 = extract<55:48>(v3190)
  t475 = extract<47:40>(v3190)
  t476 = extract<39:32>(v3190)
  t477 = extract<31:24>(v3190)
  t478 = extract<23:16>(v3190)
  t479 = extract<15:8>(v3190)
  t480 = extract<63:56>(v3205)
  t481 = extract<55:48>(v3205)
  t482 = extract<47:40>(v3205)
  t483 = extract<39:32>(v3205)
  t484 = extract<31:24>(v3205)
  t485 = extract<23:16>(v3205)
  t486 = extract<15:8>(v3205)
  t487 = extract<63:56>(v3218)
  t488 = extract<55:48>(v3218)
  t489 = extract<47:40>(v3218)
  t490 = extract<39:32>(v3218)
  t491 = extract<31:24>(v3218)
  t492 = extract<23:16>(v3218)
  t493 = extract<15:8>(v3218)
  t494 = extract<63:56>(v3231)
  t495 = extract<55:48>(v3231)
  t496 = extract<47:40>(v3231)
  t497 = extract<39:32>(v3231)
  t498 = extract<31:24>(v3231)
  t499 = extract<23:16>(v3231)
  t500 = extract<15:8>(v3231)
  t501 = extract<63:56>(v3272)
  t502 = extract<55:48>(v3272)
  t503 = extract<47:40>(v3272)
  t504 = extract<39:32>(v3272)
  t505 = extract<31:24>(v3272)
  t506 = extract<23:16>(v3272)
  t507 = extract<15:8>(v3272)
  t508 = extract<31:24>(v3244)
  t509 = extract<23:16>(v3244)
  t510 = extract<15:8>(v3244)
  t511 = extract<7:0>(v3244)
  t512 = extract<31:0>(v3244)
  t513 = extract<63:56>(v3244)
  t514 = extract<55:48>(v3244)
  t515 = extract<47:40>(v3244)
  t516 = extract<39:32>(v3244)
  t517 = extract<63:56>(v3203)
  t518 = extract<55:48>(v3203)
  t519 = extract<47:40>(v3203)
  t520 = extract<39:32>(v3203)
  t521 = extract<31:24>(v3203)
  t522 = extract<23:16>(v3203)
  t523 = extract<15:8>(v3203)
  t524 = extract<31:0>(v3905)
  t525 = (v3911 & 0x1ffffffc)
  t526 = extract<31:0>((v3905 + v3899))
  t527 = (v3922 & 0x1fffffff)
  t528 = extract<63:56>(v3899)
  t529 = extract<55:48>(v3899)
  t530 = extract<47:40>(v3899)
  t531 = extract<39:32>(v3899)
  t532 = extract<31:24>(v3899)
  t533 = extract<23:16>(v3899)
  t534 = extract<15:8>(v3899)
  t535 = extract<63:56>(v3948)
  t536 = extract<55:48>(v3948)
  t537 = extract<47:40>(v3948)
  t538 = extract<39:32>(v3948)
  t539 = extract<31:24>(v3948)
  t540 = extract<23:16>(v3948)
  t541 = extract<15:8>(v3948)
  t542 = extract<31:0>(v3970)
  t543 = (v3977 & 0x1fffffff)
  t544 = (v3914 - v3927)
  t545 = extract<31:0>((v4003 + v3955))
  t546 = (extract<31:0>(v3970) + v4005)
  t547 = (v4008 & 0x1fffffff)
  t548 = extract<63:56>(v4048)
  t549 = extract<55:48>(v4048)
  t550 = extract<47:40>(v4048)
  t551 = extract<39:32>(v4048)
  t552 = extract<31:24>(v4048)
  t553 = extract<23:16>(v4048)
  t554 = extract<15:8>(v4048)
  t555 = (v3980 - v4033)
  t556 = (v4005 & 0x1fffffff)
  t557 = ((((((~(v3997) & ~(v4001)) == 1) ? 0x1 : 0x0) & ((v4102 == 1) ? 0x1 : 0x0)) | (((~(v4076) & ~(v4080)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v4041) + extract<7:0>(v4048)))
  t558 = zext<?>(v4128)
  t559 = extract<63:56>(v4231)
  t560 = extract<55:48>(v4231)
  t561 = extract<47:40>(v4231)
  t562 = extract<39:32>(v4231)
  t563 = extract<31:24>(v4231)
  t564 = extract<23:16>(v4231)
  t565 = extract<15:8>(v4231)
  t566 = extract<31:0>(v5264)
  t567 = (v5266 & 0x1fffffff)
  t568 = extract<31:0>((v5281 + v5264))
  t569 = (v5285 & 0x1fffffff)
  t570 = extract<31:0>((v5264 + v5281))
  t571 = (v5296 + 0x8)
  t572 = (v5299 & 0x1fffffff)
  t573 = extract<31:0>(v5318)
  t574 = (v5325 & 0x1fffffff)
  t575 = (v5271 - v5288)
  t576 = (extract<31:0>(v5338) + extract<31:0>(v5360))
  t577 = extract<31:0>((v5363 + v5318))
  t578 = (v5371 & 0x1fffffff)
  t579 = (v5308 - v5288)
  t580 = ((extract<31:0>(v5318) + v5362) + zext<?>(v5384))
  t581 = (v5390 & 0x1fffffff)
  t582 = (v5415 - v5374)
  t583 = (v5328 - v5374)
  t584 = (v5362 & 0x1fffffff)
  t585 = ((((((~(v5354) & ~(v5358)) == 1) ? 0x1 : 0x0) & ((v5481 == 1) ? 0x1 : 0x0)) | (((~(v5468) & ~(v5472)) == 1) ? 0x1 : 0x0)) + ((extract<7:0>(v5430) + extract<7:0>(v5423)) + zext<?>(v5439)))
  t586 = zext<?>(v5507)
  t587 = extract<31:0>(v7224)
  t588 = extract<63:56>(v7300)
  t589 = extract<55:48>(v7300)
  t590 = extract<47:40>(v7300)
  t591 = extract<39:32>(v7300)
  t592 = extract<31:24>(v7300)
  t593 = extract<23:16>(v7300)
  t594 = extract<15:8>(v7300)
  t595 = (v7646 - v7653)
  t596 = (v7734 - v7741)
  t597 = ((v7749 == 1) ? 0x1 : 0x0)
  t598 = extract<31:0>(v7670)
  t599 = (v7825 - v7832)
  t600 = extract<31:0>(v7855)
  t601 = extract<63:56>(v7916)
  t602 = extract<55:48>(v7916)
  t603 = extract<47:40>(v7916)
  t604 = extract<39:32>(v7916)
  t605 = extract<31:24>(v7916)
  t606 = extract<23:16>(v7916)
  t607 = extract<15:8>(v7916)
  t608 = extract<63:56>(v8481)
  t609 = extract<55:48>(v8481)
  t610 = extract<47:40>(v8481)
  t611 = extract<39:32>(v8481)
  t612 = extract<31:24>(v8481)
  t613 = extract<23:16>(v8481)
  t614 = extract<15:8>(v8481)
  t615 = (v8711 & extract<31:0>(v8709))
  t616 = (v8714 | 0x1)
  t617 = (0x1 & v8753)
  t618 = extract<63:56>(v8784)
  t619 = extract<55:48>(v8784)
  t620 = extract<47:40>(v8784)
  t621 = extract<39:32>(v8784)
  t622 = extract<31:24>(v8763)
  t623 = extract<23:16>(v8763)
  t624 = extract<15:8>(v8763)
  t625 = extract<63:56>(v8818)
  t626 = extract<55:48>(v8818)
  t627 = extract<47:40>(v8818)
  t628 = extract<39:32>(v8818)
  t629 = extract<31:24>(v8818)
  t630 = extract<23:16>(v8818)
  t631 = extract<15:8>(v8818)
  t632 = extract<63:56>(v8877)
  t633 = extract<55:48>(v8877)
  t634 = extract<47:40>(v8877)
  t635 = extract<39:32>(v8877)
  t636 = extract<31:24>(v8877)
  t637 = extract<23:16>(v8877)
  t638 = extract<15:8>(v8877)
  t639 = extract<63:56>(v8908)
  t640 = extract<55:48>(v8908)
  t641 = extract<47:40>(v8908)
  t642 = extract<39:32>(v8908)
  t643 = extract<31:24>(v8908)
  t644 = extract<23:16>(v8908)
  t645 = extract<15:8>(v8908)
  t646 = extract<63:56>(v9437)
  t647 = extract<55:48>(v9437)
  t648 = extract<47:40>(v9437)
  t649 = extract<39:32>(v9437)
  t650 = extract<31:24>(v9437)
  t651 = extract<23:16>(v9437)
  t652 = extract<15:8>(v9437)
  t653 = extract<63:56>(v9785)
  t654 = extract<55:48>(v9785)
  t655 = extract<47:40>(v9785)
  t656 = extract<39:32>(v9785)
  t657 = extract<31:24>(v9785)
  t658 = extract<23:16>(v9785)
  t659 = extract<15:8>(v9785)
  t660 = extract<63:56>(v9847)
  t661 = extract<55:48>(v9847)
  t662 = extract<47:40>(v9847)
  t663 = extract<39:32>(v9847)
  t664 = extract<31:24>(v9847)
  t665 = extract<23:16>(v9847)
  t666 = extract<15:8>(v9847)
  t667 = extract<63:56>(v9868)
  t668 = extract<55:48>(v9868)
  t669 = extract<47:40>(v9868)
  t670 = extract<39:32>(v9868)
  t671 = extract<31:24>(v9868)
  t672 = extract<23:16>(v9868)
  t673 = extract<15:8>(v9868)
  t674 = extract<31:0>(v9868)
  t675 = (v9885 & 0xfffc000)
  t676 = (v9898 & 0x3fff)
  t677 = (0x3d0c * v9901)
  t678 = extract<31:24>(v10193)
  t679 = extract<23:16>(v10193)
  t680 = extract<15:8>(v10193)
  t681 = (v9888 >> 0xe)
  t682 = (0x3d0c * v10205)
  t683 = (v10215 << 0xe)
  t684 = (v10224 + v10193)
  t685 = (0x2262 * v9901)
  t686 = (v10252 << 0xe)
  t687 = (v10261 + v10232)
  t688 = (v10232 & 0xfffffff)
  t689 = (v10269 & 0xfffffff)
  t690 = (v10269 & 0x3fff)
  t691 = (v10302 << 0x2)
  t692 = extract<63:56>(v10311)
  t693 = extract<55:48>(v10311)
  t694 = extract<47:40>(v10311)
  t695 = extract<39:32>(v10311)
  t696 = extract<31:24>(v10310)
  t697 = extract<23:16>(v10310)
  t698 = extract<15:8>(v10310)
  t699 = (v10269 & 0x3ffc000)
  t700 = (v10290 >> 0x1a)
  t701 = extract<63:56>(v10342)
  t702 = extract<55:48>(v10342)
  t703 = extract<47:40>(v10342)
  t704 = extract<39:32>(v10342)
  t705 = extract<31:24>(v10341)
  t706 = extract<23:16>(v10341)
  t707 = extract<15:8>(v10341)
  t708 = extract<31:24>(v10205)
  t709 = extract<23:16>(v10205)
  t710 = extract<15:8>(v10205)
  t711 = extract<7:0>(v10205)
  t712 = (0x2262 * v10205)
  t713 = (0x2e7f * v9901)
  t714 = extract<31:24>(v9901)
  t715 = extract<23:16>(v9901)
  t716 = extract<15:8>(v9901)
  t717 = extract<7:0>(v9901)
  t718 = extract<31:24>(v10417)
  t719 = extract<23:16>(v10417)
  t720 = extract<15:8>(v10417)
  t721 = (v10378 + v10417)
  t722 = (0xfffc000 & extract<31:0>(v10449))
  t723 = (extract<31:0>(v10449) & 0x3fff)
  t724 = (0x3d0c * v10466)
  t725 = extract<31:24>(v10478)
  t726 = extract<23:16>(v10478)
  t727 = extract<15:8>(v10478)
  t728 = extract<63:56>(v10467)
  t729 = extract<55:48>(v10467)
  t730 = extract<47:40>(v10467)
  t731 = extract<39:32>(v10467)
  t732 = extract<31:24>(v10466)
  t733 = extract<23:16>(v10466)
  t734 = extract<15:8>(v10466)
  t735 = (v10252 >> 0xe)
  t736 = extract<63:56>(v10502)
  t737 = extract<55:48>(v10502)
  t738 = extract<47:40>(v10502)
  t739 = extract<39:32>(v10502)
  t740 = extract<31:24>(v10501)
  t741 = extract<23:16>(v10501)
  t742 = extract<15:8>(v10501)
  t743 = (0x2e7f * v10205)
  t744 = extract<31:24>(v10522)
  t745 = extract<23:16>(v10522)
  t746 = extract<15:8>(v10522)
  t747 = (v10522 << 0xe)
  t748 = (v10215 >> 0xe)
  t749 = (0x2262 * v10466)
  t750 = extract<31:24>(v10550)
  t751 = extract<23:16>(v10550)
  t752 = extract<15:8>(v10550)
  t753 = extract<7:0>(v10550)
  t754 = (v10550 << 0xe)
  t755 = extract<63:56>(v10565)
  t756 = extract<55:48>(v10565)
  t757 = extract<47:40>(v10565)
  t758 = extract<39:32>(v10565)
  t759 = extract<31:24>(v10564)
  t760 = extract<23:16>(v10564)
  t761 = extract<15:8>(v10564)
  t762 = (0x35b3 * v9901)
  t763 = extract<31:24>(v10599)
  t764 = extract<23:16>(v10599)
  t765 = extract<15:8>(v10599)
  t766 = (v10599 << 0xe)
  t767 = extract<63:56>(v10612)
  t768 = extract<55:48>(v10612)
  t769 = extract<47:40>(v10612)
  t770 = extract<39:32>(v10612)
  t771 = extract<31:24>(v10611)
  t772 = extract<23:16>(v10611)
  t773 = extract<15:8>(v10611)
  t774 = (v10456 >> 0xe)
  t775 = (0x3d0c * v10632)
  t776 = extract<31:24>(v10640)
  t777 = extract<23:16>(v10640)
  t778 = extract<15:8>(v10640)
  t779 = extract<7:0>(v10640)
  t780 = (v10640 << 0xe)
  t781 = (v10193 - v10280)
  t782 = (((~(v10673) & ~(v10677)) == 1) ? 0x1 : 0x0)
  t783 = extract<31:0>(v10679)
  t784 = (v10280 - v10290)
  t785 = extract<31:0>(v10703)
  t786 = (((~(v10697) & ~(v10701)) == 1) ? 0x1 : 0x0)
  t787 = (v10656 + v10478)
  t788 = extract<31:0>((v10716 + v10724))
  t789 = extract<31:0>((v10543 + v10565))
  t790 = (v10729 + v10726)
  t791 = (v10438 + v10534)
  t792 = extract<63:56>(v10742)
  t793 = extract<55:48>(v10742)
  t794 = extract<47:40>(v10742)
  t795 = extract<39:32>(v10742)
  t796 = extract<31:24>(v10741)
  t797 = extract<23:16>(v10741)
  t798 = extract<15:8>(v10741)
  t799 = (v10732 + v10741)
  t800 = (v10761 + v10611)
  t801 = (v10770 + extract<31:0>(v10679))
  t802 = (v10779 + v10705)
  t803 = (0x3fff & v10788)
  t804 = (v10788 & 0x3ffc000)
  t805 = extract<31:0>((v10819 + (v10332 * 0x4)))
  t806 = (v10715 & 0xfffffff)
  t807 = extract<31:24>(v10828)
  t808 = extract<23:16>(v10828)
  t809 = extract<15:8>(v10828)
  t810 = (v10788 & 0xfffffff)
  t811 = extract<31:24>(v10843)
  t812 = extract<23:16>(v10843)
  t813 = extract<15:8>(v10843)
  t814 = extract<7:0>(v10843)
  t815 = (v10799 << 0x2)
  t816 = extract<31:0>((v10863 + (v10812 * 0x4)))
  t817 = (v10341 | v10872)
  t818 = (v10821 - v10310)
  t819 = (v10877 + zext<?>(v10887))
  t820 = (v10893 << 0x1c)
  t821 = (v10904 | v10821)
  t822 = (0x1ffffffc & v10912)
  t823 = (v10912 + extract<31:0>(v3899))
  t824 = (v10893 & 0xfffffff)
  t825 = (v10930 & 0x1fffffff)
  t826 = extract<63:56>(v10950)
  t827 = extract<55:48>(v10950)
  t828 = extract<47:40>(v10950)
  t829 = extract<39:32>(v10950)
  t830 = extract<31:24>(v10949)
  t831 = extract<23:16>(v10949)
  t832 = extract<15:8>(v10949)
  t833 = (v10922 - v10949)
  t834 = extract<31:0>(v10983)
  t835 = (extract<31:0>(v10992) + extract<31:0>(v10983))
  t836 = extract<63:56>(v10995)
  t837 = extract<55:48>(v10995)
  t838 = extract<47:40>(v10995)
  t839 = extract<39:32>(v10995)
  t840 = extract<31:24>(v10994)
  t841 = extract<23:16>(v10994)
  t842 = extract<15:8>(v10994)
  t843 = (v10939 >> 0x1)
  t844 = extract<31:24>(v11016)
  t845 = extract<23:16>(v11016)
  t846 = extract<15:8>(v11016)
  t847 = (v10843 >> 0x1a)
  t848 = (v10872 - v10939)
  t849 = (v10872 - v10862)
  t850 = ((extract<31:0>(v11056) + v11033) + zext<?>(v11060))
  t851 = extract<63:56>(v11067)
  t852 = extract<55:48>(v11067)
  t853 = extract<47:40>(v11067)
  t854 = extract<39:32>(v11067)
  t855 = extract<31:24>(v11066)
  t856 = extract<23:16>(v11066)
  t857 = extract<15:8>(v11066)
  t858 = (extract<31:0>(v11088) * 0x3d0c)
  t859 = (v10466 * 0x2e7f)
  t860 = extract<63:56>(v11103)
  t861 = extract<55:48>(v11103)
  t862 = extract<47:40>(v11103)
  t863 = extract<39:32>(v11103)
  t864 = extract<31:24>(v11102)
  t865 = extract<23:16>(v11102)
  t866 = extract<15:8>(v11102)
  t867 = (v10632 * 0x2262)
  t868 = extract<31:24>(v11118)
  t869 = extract<23:16>(v11118)
  t870 = extract<15:8>(v11118)
  t871 = (0x35b3 * v10205)
  t872 = extract<31:24>(v11132)
  t873 = extract<23:16>(v11132)
  t874 = extract<15:8>(v11132)
  t875 = (0x8f * v9901)
  t876 = extract<31:24>((v10522 >> 0xe))
  t877 = extract<23:16>((v10522 >> 0xe))
  t878 = extract<15:8>((v10522 >> 0xe))
  t879 = (v10522 >> 0xe)
  t880 = (v10640 >> 0xe)
  t881 = (v10550 >> 0xe)
  t882 = extract<31:24>((v10599 >> 0xe))
  t883 = extract<23:16>((v10599 >> 0xe))
  t884 = extract<15:8>((v10599 >> 0xe))
  t885 = (v10599 >> 0xe)
  t886 = (v10534 + v10417)
  t887 = (v11202 & 0xfffffff)
  t888 = (v10478 - v10828)
  t889 = (v10715 + v10564)
  t890 = (v11242 & 0xfffffff)
  t891 = (v10828 - v11251)
  t892 = (v11202 + v10611)
  t893 = (v11278 & 0xfffffff)
  t894 = (v11215 - v11287)
  t895 = (v10542 + v10501)
  t896 = (v11312 + v10741)
  t897 = (v11321 + v10611)
  t898 = (v11330 + extract<31:0>(v10679))
  t899 = (v11339 + extract<31:0>(v10703))
  t900 = (v11348 & 0xfffffff)
  t901 = (v11287 - v11357)
  t902 = (v11251 - v10843)
  t903 = (v11118 + v11095)
  t904 = (v11435 + v11102)
  t905 = (v11153 + v11132)
  t906 = (v11455 + v11444)
  t907 = (v11182 + v11172)
  t908 = (v11473 + (v10522 >> 0xe))
  t909 = (v11482 + v11464)
  t910 = (v11491 + (v10599 >> 0xe))
  t911 = (v11215 - v10417)
  t912 = ((extract<31:0>(v11240) + v11500) + zext<?>(v11511))
  t913 = (v11517 + extract<31:0>(v11274))
  t914 = (v11526 + extract<31:0>(v11310))
  t915 = (v11535 + extract<31:0>(v11380))
  t916 = (v11544 + extract<31:0>(v11414))
  t917 = extract<7:0>(v11553)
  t918 = zext<?>(v11562)
  t919 = extract<31:0>((v11566 + (v11564 * 0x4)))
  t920 = (v11568 << 0x1b)
  t921 = (v11573 + v11016)
  t922 = (v11581 & 0x1fffffff)
  t923 = (v11581 + v10994)
  t924 = (0x1fffffff & v11604)
  t925 = (v10994 & 0x1fffffff)
  t926 = (v11594 - v11613)
  t927 = extract<63:56>(v11720)
  t928 = extract<55:48>(v11720)
  t929 = extract<47:40>(v11720)
  t930 = extract<39:32>(v11720)
  t931 = extract<31:24>(v11720)
  t932 = extract<23:16>(v11720)
  t933 = extract<15:8>(v11720)
  t934 = extract<63:56>(v11733)
  t935 = extract<55:48>(v11733)
  t936 = extract<47:40>(v11733)
  t937 = extract<39:32>(v11733)
  t938 = extract<31:24>(v11733)
  t939 = extract<23:16>(v11733)
  t940 = extract<15:8>(v11733)
  t941 = extract<63:56>(v11746)
  t942 = extract<55:48>(v11746)
  t943 = extract<47:40>(v11746)
  t944 = extract<39:32>(v11746)
  t945 = extract<31:24>(v11746)
  t946 = extract<23:16>(v11746)
  t947 = extract<15:8>(v11746)
  t948 = extract<63:56>(v11772)
  t949 = extract<55:48>(v11772)
  t950 = extract<47:40>(v11772)
  t951 = extract<39:32>(v11772)
  t952 = extract<31:24>(v11772)
  t953 = extract<23:16>(v11772)
  t954 = extract<15:8>(v11772)
  t955 = extract<63:56>(v11798)
  t956 = extract<55:48>(v11798)
  t957 = extract<47:40>(v11798)
  t958 = extract<39:32>(v11798)
  t959 = extract<31:24>(v11798)
  t960 = extract<23:16>(v11798)
  t961 = extract<15:8>(v11798)
  t962 = extract<63:56>(v11811)
  t963 = extract<55:48>(v11811)
  t964 = extract<47:40>(v11811)
  t965 = extract<39:32>(v11811)
  t966 = extract<31:24>(v11811)
  t967 = extract<23:16>(v11811)
  t968 = extract<15:8>(v11811)
  t969 = (((((~(v11673) & ~(v11677)) == 1) ? 0x1 : 0x0) | ((((~(v10977) & ~(v10981)) == 1) ? 0x1 : 0x0) & ((v11657 == 1) ? 0x1 : 0x0))) + ((extract<7:0>((v11566 + (v11564 * 0x4))) >> 0x2) + v4063))
  t970 = zext<?>(v11852)
  t971 = extract<63:56>(v11920)
  t972 = extract<55:48>(v11920)
  t973 = extract<47:40>(v11920)
  t974 = extract<39:32>(v11920)
  t975 = extract<31:24>(v11920)
  t976 = extract<23:16>(v11920)
  t977 = extract<15:8>(v11920)
  t978 = extract<63:56>(v11949)
  t979 = extract<55:48>(v11949)
  t980 = extract<47:40>(v11949)
  t981 = extract<39:32>(v11949)
  t982 = extract<31:24>(v11949)
  t983 = extract<23:16>(v11949)
  t984 = extract<15:8>(v11949)
  t985 = extract<63:56>(v12361)
  t986 = extract<55:48>(v12361)
  t987 = extract<47:40>(v12361)
  t988 = extract<39:32>(v12361)
  t989 = extract<31:24>(v12361)
  t990 = extract<23:16>(v12361)
  t991 = extract<15:8>(v12361)
  t992 = extract<63:56>(v12469)
  t993 = extract<55:48>(v12469)
  t994 = extract<47:40>(v12469)
  t995 = extract<39:32>(v12469)
  t996 = extract<31:24>(v12469)
  t997 = extract<23:16>(v12469)
  t998 = extract<15:8>(v12469)
  t999 = extract<63:56>(v12634)
  t1000 = extract<55:48>(v12634)
  t1001 = extract<47:40>(v12634)
  t1002 = extract<39:32>(v12634)
  t1003 = extract<31:24>(v12634)
  t1004 = extract<23:16>(v12634)
  t1005 = extract<15:8>(v12634)
  t1006 = extract<63:56>(v12636)
  t1007 = extract<55:48>(v12636)
  t1008 = extract<47:40>(v12636)
  t1009 = extract<39:32>(v12636)
  t1010 = extract<31:24>(v12636)
  t1011 = extract<23:16>(v12636)
  t1012 = extract<15:8>(v12636)
  t1013 = extract<63:56>(v12644)
  t1014 = extract<55:48>(v12644)
  t1015 = extract<47:40>(v12644)
  t1016 = extract<39:32>(v12644)
  t1017 = extract<31:24>(v12644)
  t1018 = extract<23:16>(v12644)
  t1019 = extract<15:8>(v12644)
  t1020 = extract<63:56>(v12674)
  t1021 = extract<55:48>(v12674)
  t1022 = extract<47:40>(v12674)
  t1023 = extract<39:32>(v12674)
  t1024 = extract<31:24>(v12674)
  t1025 = extract<23:16>(v12674)
  t1026 = extract<15:8>(v12674)
  t1027 = extract<63:56>(v12654)
  t1028 = extract<55:48>(v12654)
  t1029 = extract<47:40>(v12654)
  t1030 = extract<39:32>(v12654)
  t1031 = extract<31:24>(v12654)
  t1032 = extract<23:16>(v12654)
  t1033 = extract<15:8>(v12654)
  t1034 = extract<63:56>(v12658)
  t1035 = extract<55:48>(v12658)
  t1036 = extract<47:40>(v12658)
  t1037 = extract<39:32>(v12658)
  t1038 = extract<31:24>(v12658)
  t1039 = extract<23:16>(v12658)
  t1040 = extract<15:8>(v12658)
  t1041 = extract<63:56>(v12660)
  t1042 = extract<55:48>(v12660)
  t1043 = extract<47:40>(v12660)
  t1044 = extract<39:32>(v12660)
  t1045 = extract<31:24>(v12660)
  t1046 = extract<23:16>(v12660)
  t1047 = extract<15:8>(v12660)
  t1048 = extract<63:56>(v12666)
  t1049 = extract<55:48>(v12666)
  t1050 = extract<47:40>(v12666)
  t1051 = extract<39:32>(v12666)
  t1052 = extract<31:24>(v12666)
  t1053 = extract<23:16>(v12666)
  t1054 = extract<15:8>(v12666)
  t1055 = extract<63:56>(v13046)
  t1056 = extract<55:48>(v13046)
  t1057 = extract<47:40>(v13046)
  t1058 = extract<39:32>(v13046)
  t1059 = extract<31:24>(v13046)
  t1060 = extract<23:16>(v13046)
  t1061 = extract<15:8>(v13046)
  t1062 = extract<63:56>(v12676)
  t1063 = extract<55:48>(v12676)
  t1064 = extract<47:40>(v12676)
  t1065 = extract<39:32>(v12676)
  t1066 = extract<31:24>(v12676)
  t1067 = extract<23:16>(v12676)
  t1068 = extract<15:8>(v12676)
  t1069 = extract<63:56>(v12680)
  t1070 = extract<55:48>(v12680)
  t1071 = extract<47:40>(v12680)
  t1072 = extract<39:32>(v12680)
  t1073 = extract<31:24>(v12680)
  t1074 = extract<23:16>(v12680)
  t1075 = extract<15:8>(v12680)
  t1076 = concat(v12808, v12809, v12810, v12811, v12812, v12813, v12814, v12815, v12797, v12798, v12799, v12800, v12801, v12802, v12803, v12804)
  t1077 = concat(v12914, v12915, v12916, v12917, v12918, v12919, v12920, v12921, v12876, v12877, v12878, v12879, v12880, v12881, v12882, v12883)
  t1078 = concat(v13104, v13105, v13106, v13107, v13108, v13109, v13110, v13111, v13093, v13094, v13095, v13096, v13097, v13098, v13099, v13100)
  t1079 = concat(v13126, v13127, v13128, v13129, v13130, v13131, v13132, v13133, v13115, v13116, v13117, v13118, v13119, v13120, v13121, v13122)
  t1080 = concat(v13167, v13168, v13169, v13170, v13171, v13172, v13173, v13174, v13148, v13149, v13150, v13151, v13152, v13153, v13154, v13155)
  t1081 = concat(v13227, v13228, v13229, v13230, v13231, v13232, v13233, v13234, v13208, v13209, v13210, v13211, v13212, v13213, v13214, v13215)
  t1082 = concat(v13257, v13258, v13259, v13260, v13261, v13262, v13263, v13264, v13238, v13239, v13240, v13241, v13242, v13243, v13244, v13245)
  t1083 = concat(v13268, v13269, v13270, v13271, v13272, v13273, v13274, v13275, v13249, v13250, v13251, v13252, v13253, v13254, v13255, v13256)
  t1084 = extract<63:56>(v14391)
  t1085 = extract<55:48>(v14391)
  t1086 = extract<47:40>(v14391)
  t1087 = extract<39:32>(v14391)
  t1088 = extract<31:24>(v14391)
  t1089 = extract<23:16>(v14391)
  t1090 = extract<15:8>(v14391)
  t1091 = extract<63:56>(v14383)
  t1092 = extract<55:48>(v14383)
  t1093 = extract<47:40>(v14383)
  t1094 = extract<39:32>(v14383)
  t1095 = extract<31:24>(v14383)
  t1096 = extract<23:16>(v14383)
  t1097 = extract<15:8>(v14383)
  t1098 = extract<63:56>(v14385)
  t1099 = extract<55:48>(v14385)
  t1100 = extract<47:40>(v14385)
  t1101 = extract<39:32>(v14385)
  t1102 = extract<31:24>(v14385)
  t1103 = extract<23:16>(v14385)
  t1104 = extract<15:8>(v14385)
  t1105 = extract<63:56>(v14395)
  t1106 = extract<55:48>(v14395)
  t1107 = extract<47:40>(v14395)
  t1108 = extract<39:32>(v14395)
  t1109 = extract<31:24>(v14395)
  t1110 = extract<23:16>(v14395)
  t1111 = extract<15:8>(v14395)
  t1112 = extract<63:56>(v14393)
  t1113 = extract<55:48>(v14393)
  t1114 = extract<47:40>(v14393)
  t1115 = extract<39:32>(v14393)
  t1116 = extract<31:24>(v14393)
  t1117 = extract<23:16>(v14393)
  t1118 = extract<15:8>(v14393)
  t1119 = extract<63:56>(v14651)
  t1120 = extract<55:48>(v14651)
  t1121 = extract<47:40>(v14651)
  t1122 = extract<39:32>(v14651)
  t1123 = extract<31:24>(v14651)
  t1124 = extract<23:16>(v14651)
  t1125 = extract<15:8>(v14651)
  t1126 = extract<63:56>(v14734)
  t1127 = extract<55:48>(v14734)
  t1128 = extract<47:40>(v14734)
  t1129 = extract<39:32>(v14734)
  t1130 = extract<31:24>(v14734)
  t1131 = extract<23:16>(v14734)
  t1132 = extract<15:8>(v14734)
  t1133 = extract<63:56>(v14785)
  t1134 = extract<55:48>(v14785)
  t1135 = extract<47:40>(v14785)
  t1136 = extract<39:32>(v14785)
  t1137 = extract<31:24>(v14785)
  t1138 = extract<23:16>(v14785)
  t1139 = extract<15:8>(v14785)
  t1140 = extract<63:56>(v14787)
  t1141 = extract<55:48>(v14787)
  t1142 = extract<47:40>(v14787)
  t1143 = extract<39:32>(v14787)
  t1144 = extract<31:24>(v14787)
  t1145 = extract<23:16>(v14787)
  t1146 = extract<15:8>(v14787)
  t1147 = extract<63:56>(v14825)
  t1148 = extract<55:48>(v14825)
  t1149 = extract<47:40>(v14825)
  t1150 = extract<39:32>(v14825)
  t1151 = extract<31:24>(v14825)
  t1152 = extract<23:16>(v14825)
  t1153 = extract<15:8>(v14825)
  t1154 = extract<63:56>(v14805)
  t1155 = extract<55:48>(v14805)
  t1156 = extract<47:40>(v14805)
  t1157 = extract<39:32>(v14805)
  t1158 = extract<31:24>(v14805)
  t1159 = extract<23:16>(v14805)
  t1160 = extract<15:8>(v14805)
  t1161 = extract<63:56>(v14809)
  t1162 = extract<55:48>(v14809)
  t1163 = extract<47:40>(v14809)
  t1164 = extract<39:32>(v14809)
  t1165 = extract<31:24>(v14809)
  t1166 = extract<23:16>(v14809)
  t1167 = extract<15:8>(v14809)
  t1168 = extract<63:56>(v14811)
  t1169 = extract<55:48>(v14811)
  t1170 = extract<47:40>(v14811)
  t1171 = extract<39:32>(v14811)
  t1172 = extract<31:24>(v14811)
  t1173 = extract<23:16>(v14811)
  t1174 = extract<15:8>(v14811)
  t1175 = extract<63:56>(v15197)
  t1176 = extract<55:48>(v15197)
  t1177 = extract<47:40>(v15197)
  t1178 = extract<39:32>(v15197)
  t1179 = extract<31:24>(v15197)
  t1180 = extract<23:16>(v15197)
  t1181 = extract<15:8>(v15197)
  t1182 = extract<63:56>(v14831)
  t1183 = extract<55:48>(v14831)
  t1184 = extract<47:40>(v14831)
  t1185 = extract<39:32>(v14831)
  t1186 = extract<31:24>(v14831)
  t1187 = extract<23:16>(v14831)
  t1188 = extract<15:8>(v14831)
  t1189 = concat(v14959, v14960, v14961, v14962, v14963, v14964, v14965, v14966, v14948, v14949, v14950, v14951, v14952, v14953, v14954, v14955)
  t1190 = concat(v15255, v15256, v15257, v15258, v15259, v15260, v15261, v15262, v15244, v15245, v15246, v15247, v15248, v15249, v15250, v15251)
  t1191 = concat(v15277, v15278, v15279, v15280, v15281, v15282, v15283, v15284, v15266, v15267, v15268, v15269, v15270, v15271, v15272, v15273)
  t1192 = concat(v15378, v15379, v15380, v15381, v15382, v15383, v15384, v15385, v15359, v15360, v15361, v15362, v15363, v15364, v15365, v15366)
  t1193 = concat(v15419, v15420, v15421, v15422, v15423, v15424, v15425, v15426, v15400, v15401, v15402, v15403, v15404, v15405, v15406, v15407)
  t1194 = extract<63:56>(v16545)
  t1195 = extract<55:48>(v16545)
  t1196 = extract<47:40>(v16545)
  t1197 = extract<39:32>(v16545)
  t1198 = extract<31:24>(v16545)
  t1199 = extract<23:16>(v16545)
  t1200 = extract<15:8>(v16545)
  t1201 = extract<63:56>(v16535)
  t1202 = extract<55:48>(v16535)
  t1203 = extract<47:40>(v16535)
  t1204 = extract<39:32>(v16535)
  t1205 = extract<31:24>(v16535)
  t1206 = extract<23:16>(v16535)
  t1207 = extract<15:8>(v16535)
  t1208 = extract<63:56>(v16543)
  t1209 = extract<55:48>(v16543)
  t1210 = extract<47:40>(v16543)
  t1211 = extract<39:32>(v16543)
  t1212 = extract<31:24>(v16543)
  t1213 = extract<23:16>(v16543)
  t1214 = extract<15:8>(v16543)
  t1215 = extract<63:56>(v16533)
  t1216 = extract<55:48>(v16533)
  t1217 = extract<47:40>(v16533)
  t1218 = extract<39:32>(v16533)
  t1219 = extract<31:24>(v16533)
  t1220 = extract<23:16>(v16533)
  t1221 = extract<15:8>(v16533)
  t1222 = extract<63:56>(v16549)
  t1223 = extract<55:48>(v16549)
  t1224 = extract<47:40>(v16549)
  t1225 = extract<39:32>(v16549)
  t1226 = extract<31:24>(v16549)
  t1227 = extract<23:16>(v16549)
  t1228 = extract<15:8>(v16549)
  t1229 = extract<63:56>(v16707)
  t1230 = extract<55:48>(v16707)
  t1231 = extract<47:40>(v16707)
  t1232 = extract<39:32>(v16707)
  t1233 = extract<31:24>(v16707)
  t1234 = extract<23:16>(v16707)
  t1235 = extract<15:8>(v16707)
  t1236 = extract<63:56>(v16773)
  t1237 = extract<55:48>(v16773)
  t1238 = extract<47:40>(v16773)
  t1239 = extract<39:32>(v16773)
  t1240 = extract<31:24>(v16773)
  t1241 = extract<23:16>(v16773)
  t1242 = extract<15:8>(v16773)
  t1243 = extract<63:56>(v16812)
  t1244 = extract<55:48>(v16812)
  t1245 = extract<47:40>(v16812)
  t1246 = extract<39:32>(v16812)
  t1247 = extract<31:24>(v16812)
  t1248 = extract<23:16>(v16812)
  t1249 = extract<15:8>(v16812)
  t1250 = extract<63:56>(v16846)
  t1251 = extract<55:48>(v16846)
  t1252 = extract<47:40>(v16846)
  t1253 = extract<39:32>(v16846)
  t1254 = extract<31:24>(v16846)
  t1255 = extract<23:16>(v16846)
  t1256 = extract<15:8>(v16846)
  t1257 = extract<63:56>(v16956)
  t1258 = extract<55:48>(v16956)
  t1259 = extract<47:40>(v16956)
  t1260 = extract<39:32>(v16956)
  t1261 = extract<31:24>(v16956)
  t1262 = extract<23:16>(v16956)
  t1263 = extract<15:8>(v16956)
  t1264 = extract<7:0>(v17122)
  t1265 = (0x2 * extract<7:0>(v17122))
  t1266 = (0x3 * extract<7:0>(v17122))
  t1267 = (0x4 * extract<7:0>(v17122))
  t1268 = (0x5 * extract<7:0>(v17122))
  t1269 = (0x6 * extract<7:0>(v17122))
  t1270 = (0x7 * extract<7:0>(v17122))
  t1271 = (0x8 * extract<7:0>(v17122))
  t1272 = (0x9 * extract<7:0>(v17122))
  t1273 = (0xa * extract<7:0>(v17122))
  t1274 = (0xb * extract<7:0>(v17122))
  t1275 = (0xc * extract<7:0>(v17122))
  t1276 = (0xd * extract<7:0>(v17122))
  t1277 = (0xe * extract<7:0>(v17122))
  t1278 = (0xf * extract<7:0>(v17122))
  t1279 = (0x10 * extract<7:0>(v17122))
  t1280 = (0x11 * extract<7:0>(v17122))
  t1281 = (0x12 * extract<7:0>(v17122))
  t1282 = (0x13 * extract<7:0>(v17122))
  t1283 = (0x14 * extract<7:0>(v17122))
  t1284 = (0x15 * extract<7:0>(v17122))
  t1285 = (0x16 * extract<7:0>(v17122))
  t1286 = (0x17 * extract<7:0>(v17122))
  t1287 = (0x18 * extract<7:0>(v17122))
  t1288 = (0x19 * extract<7:0>(v17122))
  t1289 = (0x1a * extract<7:0>(v17122))
  t1290 = (0x1b * extract<7:0>(v17122))
  t1291 = (0x1c * extract<7:0>(v17122))
  t1292 = (0x1d * extract<7:0>(v17122))
  t1293 = (0x1e * extract<7:0>(v17122))
  t1294 = (0x1f * extract<7:0>(v17122))
  t1295 = (0x20 * extract<7:0>(v17122))
  t1296 = (0x21 * extract<7:0>(v17122))
  t1297 = (0x22 * extract<7:0>(v17122))
  t1298 = (0x23 * extract<7:0>(v17122))
  t1299 = (0x24 * extract<7:0>(v17122))
  t1300 = (0x25 * extract<7:0>(v17122))
  t1301 = (0x26 * extract<7:0>(v17122))
  t1302 = (0x27 * extract<7:0>(v17122))
  t1303 = (0x28 * extract<7:0>(v17122))
  t1304 = (0x29 * extract<7:0>(v17122))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142a14bc8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142ba124f: mov rbp, rsp
    rbp = v2770;

    // 0x142ba1259: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2390;

    // 0x142ba1261: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x142ba1288: mov r10, rcx
    r10 = v2822;

    // 0x142ba128b: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x142ba129e: mov rax, rcx
    rax = v2839;

    // 0x142ba12a1: mov r14, rcx
    r14 = v2839;

    // 0x142ba12a7: mov rcx, rax
    rcx = v2845;

    // 0x142ba12c1: add rdx, rsi
    rdx = v2877;

    // 0x142ba1308: add rsi, rdi
    rsi = v2925;

    // 0x142ba130b: add rsi, r9
    rsi = v2957;

    // 0x142ba131f: mov r8, rsi
    r8 = v2979;

    // 0x142ba133f: mov r8, qword ptr [r12]
    r8 = v2710;

    // 0x142ba1351: mov rdi, qword ptr [r12 + 8]
    rdi = v2048;

    // 0x142ba1370: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x142ba1395: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x142ba139e: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x142ba13aa: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x142ba13b2: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x142ba13c1: mov r9, qword ptr [r12 + 0xf8]
    r9 = v2053;

    // 0x142ba13c9: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x142ba13d8: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x142ba13e7: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x142ba13f3: mov r8, qword ptr [r12 + 0x158]
    r8 = v2059;

    // 0x142ba1419: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x142ba144a: mov rcx, r14
    rcx = v2843;

    // 0x142ba14ae: add rdx, rsi
    rdx = v3440;

    // 0x142ba14d3: mov rdx, rax
    rdx = v2845;

    // 0x142ba14f4: add rcx, rsi
    rcx = v3531;

    // 0x142ba1512: mov rcx, r14
    rcx = v2843;

    // 0x142ba1515: sub rcx, r9
    rcx = t1;

    // 0x142ba1518: mov rsi, rcx
    rsi = v3562;

    // 0x142ba151b: sub rsi, rdx
    rsi = t2;

    // 0x142ba1528: add rdi, rsi
    rdi = t3;

    // 0x142ba152f: add rdx, r9
    rdx = t4;

    // 0x142ba1532: add rdx, rdi
    rdx = v3594;

    // 0x142ba1567: add rdx, rsi
    rdx = v3662;

    // 0x142ba1586: mov rdx, rcx
    rdx = v3562;

    // 0x142ba1589: sub rdx, rax
    rdx = t5;

    // 0x142ba1596: add rsi, rdx
    rsi = t6;

    // 0x142ba159d: add rax, r9
    rax = t7;

    // 0x142ba15a0: add rax, rsi
    rax = v3715;

    // 0x142ba15bf: sub rcx, rsi
    rcx = t8;

    // 0x142ba15cc: add rax, rcx
    rax = t9;

    // 0x142ba15da: add rsi, r9
    rsi = t10;

    // 0x142ba15e1: add rsi, rax
    rsi = v3794;

    // 0x142ba15fe: mov rax, rbx
    rax = v3188;

    // 0x142ba1626: imul rcx, r9
    rcx = t11;

    // 0x142ba1634: imul r9, r8
    r9 = t12;

    // 0x142ba163d: mov r10d, r9d
    r10 = t13;

    // 0x142ba1640: and r10d, eax
    r10 = t14;

    // 0x142ba1643: lea edx, [r9 + rcx]
    rdx = t15;

    // 0x142ba164d: and edx, r15d
    rdx = t16;

    // 0x142ba1650: mov rax, rcx
    rax = v3899;

    // 0x142ba165a: shr rax, 0x1d
    rax = t17;

    // 0x142ba165e: mov r8, rax
    r8 = v3948;

    // 0x142ba1668: mov r11, r9
    r11 = v3905;

    // 0x142ba166b: shr r11, 0x1d
    r11 = t18;

    // 0x142ba166f: mov ebx, r11d
    rbx = t19;

    // 0x142ba1672: and ebx, r15d
    rbx = t20;

    // 0x142ba167a: seta al
    rax = t21;

    // 0x142ba167d: lea r10d, [rax + r8]
    r10 = t22;

    // 0x142ba1681: add r11d, r10d
    r11 = t23;

    // 0x142ba1684: mov r14d, r11d
    r14 = t23;

    // 0x142ba1687: shl r11, 0x1d
    r11 = t24;

    // 0x142ba168b: or rdx, r11
    rdx = t25;

    // 0x142ba168e: and r14d, r15d
    r14 = t26;

    // 0x142ba1691: shr r9, 0x3a
    r9 = t27;

    // 0x142ba1695: shr rcx, 0x3a
    rcx = t28;

    // 0x142ba16a0: add r9b, cl
    r9 = t29;

    // 0x142ba16a6: seta bl
    rbx = t30;

    // 0x142ba16be: sete sil
    rsi = t31;

    // 0x142ba16c2: and al, sil
    rax = t32;

    // 0x142ba16c5: or al, bl
    rax = t33;

    // 0x142ba16c7: add al, r9b
    rax = t34;

    // 0x142ba16ca: movzx eax, al
    rax = t35;

    // 0x142ba16cd: shl rax, 0x3a
    rax = t36;

    // 0x142ba16db: and rdx, rcx
    rdx = t37;

    // 0x142ba16de: or rdx, rax
    rdx = t38;

    // 0x142ba1704: mov rdi, rcx
    rdi = v4186;

    // 0x142ba1727: mov rax, qword ptr [rbp - 0x48]
    rax = v3162;

    // 0x142ba172b: mov rbx, qword ptr [rbp - 0x20]
    rbx = v3147;

    // 0x142ba172f: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3880;

    // 0x142ba1746: mov r15, r13
    r15 = v2794;

    // 0x142ba1753: mov rax, rcx
    rax = v4267;

    // 0x142ba1756: or rax, rdi
    rax = v4280;

    // 0x142ba1760: sub rcx, rdx
    rcx = t39;

    // 0x142ba1763: imul rcx, rax
    rcx = v4291;

    // 0x142ba177f: mov r9, qword ptr [rbp - 0x38]
    r9 = v3188;

    // 0x142ba1783: mov rdx, r9
    rdx = v4316;

    // 0x142ba17ae: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3861;

    // 0x142ba17c2: mov r14, rdx
    r14 = v4389;

    // 0x142ba17c5: mov r13, rdx
    r13 = v4389;

    // 0x142ba183f: mov rdx, rsi
    rdx = v4591;

    // 0x142ba1842: mov r11, rsi
    r11 = v4591;

    // 0x142ba184c: mov rcx, rdx
    rcx = v4611;

    // 0x142ba1853: mov r8, rdx
    r8 = v4611;

    // 0x142ba1867: mov rdi, r11
    rdi = v4602;

    // 0x142ba1871: mov rcx, rdi
    rcx = v4651;

    // 0x142ba187f: mov r12, rdi
    r12 = v4651;

    // 0x142ba18ca: mov rdx, r11
    rdx = v4602;

    // 0x142ba18d8: mov rcx, rdx
    rcx = v4790;

    // 0x142ba18df: mov rsi, rdx
    rsi = v4790;

    // 0x142ba18f0: mov r12, r8
    r12 = v4698;

    // 0x142ba192b: mov rdx, r11
    rdx = v4602;

    // 0x142ba1935: mov rcx, rdx
    rcx = v4909;

    // 0x142ba193c: mov rsi, rdx
    rsi = v4909;

    // 0x142ba199b: mov rax, r11
    rax = v5032;

    // 0x142ba19a1: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4359;

    // 0x142ba19a8: mov rsi, r14
    rsi = v4401;

    // 0x142ba19ab: sub rax, r14
    rax = v5052;

    // 0x142ba19ae: add rax, r10
    rax = v5062;

    // 0x142ba19b1: mov r14, r13
    r14 = v4399;

    // 0x142ba19b4: sub r14, rsi
    r14 = v5078;

    // 0x142ba19cb: add rsi, rdi
    rsi = v5090;

    // 0x142ba19d1: mov rdi, qword ptr [rbp - 0x98]
    rdi = v4218;

    // 0x142ba19dc: sub r14, rax
    r14 = v5080;

    // 0x142ba19df: add rsi, rax
    rsi = v5117;

    // 0x142ba19f0: mov r13, r15
    r13 = v4265;

    // 0x142ba1a10: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3842;

    // 0x142ba1a17: mov rdx, rcx
    rdx = v5190;

    // 0x142ba1a47: add r10, rcx
    r10 = v5221;

    // 0x142ba1a4a: mov r9, qword ptr [rbp - 0x60]
    r9 = v3231;

    // 0x142ba1a4e: mov edi, r9d
    rdi = t40;

    // 0x142ba1a57: and edi, r15d
    rdi = t41;

    // 0x142ba1a64: imul rdx, qword ptr [rbp - 0x50]
    rdx = t42;

    // 0x142ba1a69: lea esi, [rdx + r9]
    rsi = t43;

    // 0x142ba1a6d: and esi, r15d
    rsi = t44;

    // 0x142ba1a70: lea ebx, [r9 + rdx]
    rbx = t45;

    // 0x142ba1a74: add ebx, 8
    rbx = t46;

    // 0x142ba1a77: and ebx, r15d
    rbx = t47;

    // 0x142ba1a7a: mov rax, r9
    rax = v5264;

    // 0x142ba1a7d: shr rax, 0x1d
    rax = t48;

    // 0x142ba1a81: mov r8d, eax
    r8 = t49;

    // 0x142ba1a84: and r8d, r15d
    r8 = t50;

    // 0x142ba1a87: mov r12, rdx
    r12 = v5281;

    // 0x142ba1a8a: shr r12, 0x1d
    r12 = t51;

    // 0x142ba1a92: seta cl
    rcx = t52;

    // 0x142ba1a95: add r12d, ecx
    r12 = t53;

    // 0x142ba1a98: lea edi, [r12 + rax]
    rdi = t54;

    // 0x142ba1a9c: and edi, r15d
    rdi = t55;

    // 0x142ba1aa1: adc eax, r12d
    rax = t56;

    // 0x142ba1aa4: mov esi, eax
    rsi = t56;

    // 0x142ba1aa6: shl rax, 0x1d
    rax = t57;

    // 0x142ba1aaa: or rbx, rax
    rbx = t58;

    // 0x142ba1aad: and esi, r15d
    rsi = t59;

    // 0x142ba1ab0: shr r9, 0x3a
    r9 = t60;

    // 0x142ba1ab4: shr rdx, 0x3a
    rdx = t61;

    // 0x142ba1aba: adc dl, r9b
    rdx = t62;

    // 0x142ba1abd: mov rax, qword ptr [rbp - 0x10]
    rax = v5139;

    // 0x142ba1ac8: seta al
    rax = t63;

    // 0x142ba1ad2: sete sil
    rsi = t64;

    // 0x142ba1ad6: and cl, sil
    rcx = t65;

    // 0x142ba1ad9: or cl, al
    rcx = t66;

    // 0x142ba1adb: add cl, dl
    rcx = t67;

    // 0x142ba1add: movzx eax, cl
    rax = t68;

    // 0x142ba1ae0: shl rax, 0x3a
    rax = t69;

    // 0x142ba1aee: and rbx, rcx
    rbx = t70;

    // 0x142ba1af8: sub rbx, r8
    rbx = t71;

    // 0x142ba1afb: add rbx, rax
    rbx = t72;

    // 0x142ba1afe: mov r15, qword ptr [rbp - 0x190]
    r15 = v2792;

    // 0x142ba1b05: mov rax, r15
    rax = v5545;

    // 0x142ba1b32: mov r12, qword ptr [rbp - 0x28]
    r12 = v5006;

    // 0x142ba1b3a: add rdx, rdi
    rdx = v5586;

    // 0x142ba1b3d: mov r9, qword ptr [rbp - 0x98]
    r9 = v4218;

    // 0x142ba1b48: mov r10, rdx
    r10 = v5610;

    // 0x142ba1b58: mov rcx, r15
    rcx = v5545;

    // 0x142ba1b61: sub rdx, r10
    rdx = v5635;

    // 0x142ba1b96: add rax, rdi
    rax = v5586;

    // 0x142ba1ba9: mov rdi, qword ptr [rbp - 0x90]
    rdi = v4186;

    // 0x142ba1bb4: mov rcx, r8
    rcx = v5527;

    // 0x142ba1bc2: add r10, r8
    r10 = v5527;

    // 0x142ba1bd0: add rcx, rax
    rcx = v5734;

    // 0x142ba1bda: sub rdx, rax
    rdx = v5720;

    // 0x142ba1bea: mov r14, rax
    r14 = v5801;

    // 0x142ba1bfa: mov r10, qword ptr [rbp - 0x18]
    r10 = v4359;

    // 0x142ba1c2c: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v2824;

    // 0x142ba1c3b: mov r8, qword ptr [rbp - 0x38]
    r8 = v3188;

    // 0x142ba1c45: sub r11, rax
    r11 = v5887;

    // 0x142ba1c48: add r11, rdx
    r11 = v5895;

    // 0x142ba1c58: mov rdx, r10
    rdx = v5820;

    // 0x142ba1c5b: add rdx, rax
    rdx = v5920;

    // 0x142ba1c65: sub rcx, r11
    rcx = v5930;

    // 0x142ba1c75: mov rbx, rdx
    rbx = v5952;

    // 0x142ba1c78: mov rcx, qword ptr [rbp - 0x128]
    rcx = v5090;

    // 0x142ba1c82: add rcx, rax
    rcx = v5964;

    // 0x142ba1c85: add rcx, r11
    rcx = v5972;

    // 0x142ba1c99: mov r12, r13
    r12 = v5160;

    // 0x142ba1cc0: add rax, rcx
    rax = v6003;

    // 0x142ba1cf4: sub rcx, rsi
    rcx = v6089;

    // 0x142ba1d07: add rax, rsi
    rax = v6115;

    // 0x142ba1d17: mov r9, rcx
    r9 = v6133;

    // 0x142ba1d1a: mov r11, rdi
    r11 = v5728;

    // 0x142ba1d2b: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2826;

    // 0x142ba1d2f: mov rsi, rdi
    rsi = v6151;

    // 0x142ba1d32: xor rsi, rax
    rsi = v6149;

    // 0x142ba1d39: mov rcx, rsi
    rcx = v6162;

    // 0x142ba1d40: mov r8, rsi
    r8 = v6162;

    // 0x142ba1d4a: add r9, rdx
    r9 = v6141;

    // 0x142ba1d65: mov rdx, rdi
    rdx = v6151;

    // 0x142ba1d68: mov r10, rdi
    r10 = v6151;

    // 0x142ba1d6b: xor rdx, rax
    rdx = v6221;

    // 0x142ba1d72: mov rcx, rdx
    rcx = v6234;

    // 0x142ba1d79: mov r9, rdx
    r9 = v6234;

    // 0x142ba1d90: xor rdi, rsi
    rdi = v6270;

    // 0x142ba1d97: mov rcx, rdi
    rcx = v6279;

    // 0x142ba1d9e: mov rdx, rdi
    rdx = v6279;

    // 0x142ba1dc0: mov rsi, r10
    rsi = v6225;

    // 0x142ba1dc3: xor rsi, rax
    rsi = v6330;

    // 0x142ba1dca: mov rcx, rsi
    rcx = v6341;

    // 0x142ba1dd1: mov rdi, rsi
    rdi = v6341;

    // 0x142ba1dd8: shr rdi, cl
    rdi = v6356;

    // 0x142ba1dff: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5653;

    // 0x142ba1e4a: mov rsi, r10
    rsi = v6225;

    // 0x142ba1e4d: xor rsi, rdx
    rsi = v6497;

    // 0x142ba1e54: mov rcx, rsi
    rcx = v6508;

    // 0x142ba1e5b: mov rdi, rsi
    rdi = v6508;

    // 0x142ba1e81: mov rdi, rdx
    rdi = v6572;

    // 0x142ba1e8e: mov rsi, r10
    rsi = v6225;

    // 0x142ba1e91: xor rsi, rdx
    rsi = v6576;

    // 0x142ba1e98: mov rcx, rsi
    rcx = v6587;

    // 0x142ba1e9f: mov r9, rsi
    r9 = v6587;

    // 0x142ba1eab: mov r14, rdi
    r14 = v6616;

    // 0x142ba1ec3: mov rsi, r10
    rsi = v6225;

    // 0x142ba1ec6: xor rsi, rdx
    rsi = v6647;

    // 0x142ba1ecd: mov rcx, rsi
    rcx = v6658;

    // 0x142ba1ed4: mov rdi, rsi
    rdi = v6658;

    // 0x142ba1eff: mov rdi, r10
    rdi = v6225;

    // 0x142ba1f02: xor rdi, rsi
    rdi = v6714;

    // 0x142ba1f09: mov rcx, rdi
    rcx = v6725;

    // 0x142ba1f10: mov rdx, rdi
    rdx = v6725;

    // 0x142ba1f17: shr rdx, cl
    rdx = v6740;

    // 0x142ba1f2e: mov rdi, r10
    rdi = v6225;

    // 0x142ba1f31: mov rbx, r10
    rbx = v6225;

    // 0x142ba1f34: xor rdi, rsi
    rdi = v6772;

    // 0x142ba1f3b: mov rcx, rdi
    rcx = v6785;

    // 0x142ba1f42: mov r11, rdi
    r11 = v6785;

    // 0x142ba1f81: mov r15, qword ptr [rbp - 0xa0]
    r15 = v2824;

    // 0x142ba1f99: sub r11, rax
    r11 = v6894;

    // 0x142ba1fb4: mov rsi, rbx
    rsi = v6776;

    // 0x142ba1fb7: xor rsi, rdx
    rsi = v6924;

    // 0x142ba1fbe: mov rcx, rsi
    rcx = v6935;

    // 0x142ba1fc5: mov rdi, rsi
    rdi = v6935;

    // 0x142ba1fd9: add r11, rax
    r11 = v6857;

    // 0x142ba1fdc: sub rdi, r11
    rdi = v6975;

    // 0x142ba1ff6: mov rsi, qword ptr [rbp - 0x178]
    rsi = v3218;

    // 0x142ba1ffd: mov rdi, rsi
    rdi = v7010;

    // 0x142ba2000: xor rdi, rbx
    rdi = t73;

    // 0x142ba2003: imul rdi, rbx
    rdi = t74;

    // 0x142ba2007: mov rcx, rdi
    rcx = v7021;

    // 0x142ba200a: shr rcx, 0x3c
    rcx = t75;

    // 0x142ba200e: mov rdx, rdi
    rdx = v7021;

    // 0x142ba2011: shr rdx, 0x20
    rdx = t76;

    // 0x142ba2015: shr rdx, cl
    rdx = t77;

    // 0x142ba2022: mov r9, rsi
    r9 = v7010;

    // 0x142ba2025: xor r9, r8
    r9 = t78;

    // 0x142ba2028: imul r9, r8
    r9 = t79;

    // 0x142ba202c: mov rcx, r9
    rcx = v7061;

    // 0x142ba202f: shr rcx, 0x3c
    rcx = t80;

    // 0x142ba2033: mov rax, r9
    rax = v7061;

    // 0x142ba2036: shr rax, 0x20
    rax = t81;

    // 0x142ba203a: shr rax, cl
    rax = t82;

    // 0x142ba203d: xor rdx, rdi
    rdx = t83;

    // 0x142ba2040: imul rdx, rbx
    rdx = t84;

    // 0x142ba2044: xor rax, r9
    rax = t85;

    // 0x142ba2047: imul rax, r8
    rax = t86;

    // 0x142ba204b: xor rdx, rax
    rdx = t87;

    // 0x142ba2058: xor rbx, rdx
    rbx = t88;

    // 0x142ba2065: mov r8, rsi
    r8 = v7010;

    // 0x142ba2068: xor rsi, rdx
    rsi = t89;

    // 0x142ba206b: imul rsi, rdx
    rsi = t90;

    // 0x142ba206f: mov rcx, rsi
    rcx = v7139;

    // 0x142ba2072: shr rcx, 0x3c
    rcx = t91;

    // 0x142ba2076: mov rdi, rsi
    rdi = v7139;

    // 0x142ba2079: shr rdi, 0x20
    rdi = t92;

    // 0x142ba207d: shr rdi, cl
    rdi = t93;

    // 0x142ba2080: xor rdi, rsi
    rdi = t94;

    // 0x142ba2083: imul rdi, rdx
    rdi = t95;

    // 0x142ba2095: xor rdi, rax
    rdi = t96;

    // 0x142ba20a4: xor rdx, rdi
    rdx = t97;

    // 0x142ba20a7: sete cl
    rcx = t98;

    // 0x142ba20ba: mov rdi, r8
    rdi = v7130;

    // 0x142ba20bd: xor rdi, rsi
    rdi = t99;

    // 0x142ba20c0: imul rdi, rsi
    rdi = t100;

    // 0x142ba20c4: mov rcx, rdi
    rcx = v7244;

    // 0x142ba20c7: shr rcx, 0x3c
    rcx = t101;

    // 0x142ba20cb: mov r8, rdi
    r8 = v7244;

    // 0x142ba20ce: shr r8, 0x20
    r8 = t102;

    // 0x142ba20d2: shr r8, cl
    r8 = t103;

    // 0x142ba20d5: xor r8, rdi
    r8 = t104;

    // 0x142ba20d8: imul r8, rsi
    r8 = t105;

    // 0x142ba20dc: xor r8, rax
    r8 = t106;

    // 0x142ba20e9: xor rax, r8
    rax = t107;

    // 0x142ba20ec: or rax, rbx
    rax = t108;

    // 0x142ba20f8: or rdx, rax
    rdx = t109;

    // 0x142ba20fb: setne sil
    rsi = t110;

    // 0x142ba20ff: add r13, r11
    r13 = v6982;

    // 0x142ba210c: mov rax, qword ptr [rbp - 0x68]
    rax = v4602;

    // 0x142ba2117: mov rcx, rax
    rcx = v7353;

    // 0x142ba211e: mov r8, rax
    r8 = v7353;

    // 0x142ba2133: mov rax, qword ptr [rbp - 0x98]
    rax = v4218;

    // 0x142ba213a: mov rcx, rsi
    rcx = v7332;

    // 0x142ba214d: sub rsi, r13
    rsi = v7422;

    // 0x142ba215f: sub r8, rcx
    r8 = v7393;

    // 0x142ba2172: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5006;

    // 0x142ba2180: sub rcx, rdi
    rcx = v7464;

    // 0x142ba218d: add r11, rcx
    r11 = v7504;

    // 0x142ba219a: mov r9, qword ptr [rbp - 0x60]
    r9 = v3231;

    // 0x142ba219e: mov rbx, r9
    rbx = v7516;

    // 0x142ba21a1: xor rbx, r8
    rbx = t111;

    // 0x142ba21a4: imul rbx, r8
    rbx = t112;

    // 0x142ba21a8: mov rcx, rbx
    rcx = v7527;

    // 0x142ba21ab: shr rcx, 0x3c
    rcx = t113;

    // 0x142ba21af: mov rdx, rbx
    rdx = v7527;

    // 0x142ba21b2: shr rdx, 0x20
    rdx = t114;

    // 0x142ba21b6: shr rdx, cl
    rdx = t115;

    // 0x142ba21b9: xor rdx, rbx
    rdx = t116;

    // 0x142ba21c6: mov r15, r9
    r15 = v7516;

    // 0x142ba21c9: xor r15, r14
    r15 = t117;

    // 0x142ba21cc: imul r15, r14
    r15 = t118;

    // 0x142ba21d0: mov rcx, r15
    rcx = v7574;

    // 0x142ba21d3: shr rcx, 0x3c
    rcx = t119;

    // 0x142ba21d7: mov rbx, r15
    rbx = v7574;

    // 0x142ba21da: shr rbx, 0x20
    rbx = t120;

    // 0x142ba21de: shr rbx, cl
    rbx = t121;

    // 0x142ba21e1: imul rdx, r8
    rdx = t122;

    // 0x142ba21e5: xor rbx, r15
    rbx = t123;

    // 0x142ba21e8: imul rbx, r14
    rbx = t124;

    // 0x142ba21ef: mov r15, qword ptr [rbp - 0x90]
    r15 = v4186;

    // 0x142ba2204: xor rdx, rbx
    rdx = t125;

    // 0x142ba2216: sete al
    rax = t126;

    // 0x142ba222a: mov r8, r9
    r8 = v7516;

    // 0x142ba222d: xor r8, rdx
    r8 = t127;

    // 0x142ba2230: imul r8, rdx
    r8 = t128;

    // 0x142ba2234: mov rcx, r8
    rcx = v7694;

    // 0x142ba2237: shr rcx, 0x3c
    rcx = t129;

    // 0x142ba223b: mov r14, r8
    r14 = v7694;

    // 0x142ba223e: shr r14, 0x20
    r14 = t130;

    // 0x142ba2242: shr r14, cl
    r14 = t131;

    // 0x142ba2245: xor r14, r8
    r14 = t132;

    // 0x142ba2248: imul r14, rdx
    r14 = t133;

    // 0x142ba224c: xor r14, rbx
    r14 = t134;

    // 0x142ba225c: sete r10b
    r10 = t135;

    // 0x142ba226e: mov r8, r9
    r8 = v7516;

    // 0x142ba2271: xor r8, rdx
    r8 = t136;

    // 0x142ba2274: imul r8, rdx
    r8 = t137;

    // 0x142ba2278: mov rcx, r8
    rcx = v7768;

    // 0x142ba227b: shr rcx, 0x3c
    rcx = t138;

    // 0x142ba227f: mov r14, r8
    r14 = v7768;

    // 0x142ba2282: shr r14, 0x20
    r14 = t139;

    // 0x142ba2286: shr r14, cl
    r14 = t140;

    // 0x142ba2289: xor r14, r8
    r14 = t141;

    // 0x142ba228c: imul r14, rdx
    r14 = t142;

    // 0x142ba2290: mov r12d, eax
    r12 = t143;

    // 0x142ba2293: and r12b, r10b
    r12 = t144;

    // 0x142ba2296: and r12b, r15b
    r12 = t145;

    // 0x142ba2299: xor r14, rbx
    r14 = t146;

    // 0x142ba22ab: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v5749;

    // 0x142ba22b2: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6408;

    // 0x142ba22ba: sete al
    rax = t147;

    // 0x142ba22bd: mov r14d, eax
    r14 = t148;

    // 0x142ba22d0: xor r9, r8
    r9 = t149;

    // 0x142ba22d3: imul r9, r8
    r9 = t150;

    // 0x142ba22d7: mov rcx, r9
    rcx = v7876;

    // 0x142ba22da: shr rcx, 0x3c
    rcx = t151;

    // 0x142ba22de: mov rax, r9
    rax = v7876;

    // 0x142ba22e1: shr rax, 0x20
    rax = t152;

    // 0x142ba22e5: shr rax, cl
    rax = t153;

    // 0x142ba22e8: xor rax, r9
    rax = t154;

    // 0x142ba22eb: imul rax, r8
    rax = t155;

    // 0x142ba22ef: xor rax, rbx
    rax = t156;

    // 0x142ba22f9: mov rcx, rax
    rcx = v7916;

    // 0x142ba22fc: sub rcx, r13
    rcx = v7934;

    // 0x142ba22ff: sub rcx, rsi
    rcx = v7936;

    // 0x142ba2302: sub rcx, rdi
    rcx = v7944;

    // 0x142ba2305: sub rcx, r11
    rcx = v7952;

    // 0x142ba2312: add r8, rcx
    r8 = t157;

    // 0x142ba2315: add r13, qword ptr [rbp - 0x1c0]
    r13 = v3062;

    // 0x142ba231c: add r13, rsi
    r13 = v7978;

    // 0x142ba231f: add r13, rdi
    r13 = v7986;

    // 0x142ba2322: add r13, r11
    r13 = v7994;

    // 0x142ba2341: add rax, r8
    rax = v8012;

    // 0x142ba2352: mov rax, qword ptr [rbp - 0x120]
    rax = v5160;

    // 0x142ba2366: mov r13, qword ptr [rbp - 0x38]
    r13 = v3188;

    // 0x142ba237e: mov r15, qword ptr [rbp - 0x78]
    r15 = v6616;

    // 0x142ba2386: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6876;

    // 0x142ba238a: or rcx, qword ptr [rbp - 0x180]
    rcx = v7179;

    // 0x142ba2395: mov rsi, qword ptr [rbp - 0x68]
    rsi = v7404;

    // 0x142ba2399: or rsi, rcx
    rsi = v8108;

    // 0x142ba23a6: sub rbx, r8
    rbx = v8135;

    // 0x142ba23a9: mov r12, qword ptr [rbp - 0xf0]
    r12 = v3090;

    // 0x142ba23b0: lea r10, [rbx + r12]
    r10 = t158;

    // 0x142ba23b4: sub r10, r13
    r10 = t159;

    // 0x142ba23b7: sub r10, rdi
    r10 = t160;

    // 0x142ba23c0: mov r9, rax
    r9 = v8065;

    // 0x142ba23c9: mov r14, rdx
    r14 = v7853;

    // 0x142ba23d3: mov r11, rdx
    r11 = v7853;

    // 0x142ba23d9: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3842;

    // 0x142ba23e3: sub rdx, r10
    rdx = v8220;

    // 0x142ba23e6: add r11, rdx
    r11 = v8228;

    // 0x142ba23f5: add r14, rdx
    r14 = v8228;

    // 0x142ba2402: imul rcx, r12
    rcx = t161;

    // 0x142ba2406: add rcx, rbx
    rcx = t162;

    // 0x142ba2409: sub rcx, r13
    rcx = t163;

    // 0x142ba240c: sub rcx, rdi
    rcx = t164;

    // 0x142ba2412: add rdi, r8
    rdi = v8306;

    // 0x142ba2415: sub rcx, r10
    rcx = v8298;

    // 0x142ba2418: add rdi, r10
    rdi = v8314;

    // 0x142ba241b: mov r9, qword ptr [rbp - 0x28]
    r9 = v7474;

    // 0x142ba2423: sub r14, r11
    r14 = v8268;

    // 0x142ba2426: sub rcx, r11
    rcx = v8322;

    // 0x142ba2429: add rdi, r11
    rdi = v8330;

    // 0x142ba242c: mov r12, qword ptr [rbp - 0x70]
    r12 = v7629;

    // 0x142ba2434: sub rcx, r14
    rcx = v8352;

    // 0x142ba2437: add rdi, r14
    rdi = v8360;

    // 0x142ba2447: mov rdx, qword ptr [rbp - 0x10]
    rdx = v8022;

    // 0x142ba244f: add rax, rcx
    rax = v8392;

    // 0x142ba247f: mov r8, qword ptr [rbp - 0x108]
    r8 = v3120;

    // 0x142ba2486: mov r10, qword ptr [rbp - 0x100]
    r10 = v3330;

    // 0x142ba248d: lea rdi, [r10 + r8]
    rdi = t165;

    // 0x142ba2491: sub rdi, r13
    rdi = t166;

    // 0x142ba2494: sub rdi, rax
    rdi = v8459;

    // 0x142ba24a5: imul rcx, r8
    rcx = t167;

    // 0x142ba24b7: imul rsi, r8
    rsi = t168;

    // 0x142ba24bb: mov r14, qword ptr [rbp - 0x48]
    r14 = v3162;

    // 0x142ba24bf: lea r8, [r10 + r14]
    r8 = t169;

    // 0x142ba24c3: sub r8, r13
    r8 = t170;

    // 0x142ba24c6: sub r8, rax
    r8 = v8506;

    // 0x142ba24c9: add rsi, r10
    rsi = t171;

    // 0x142ba24cc: add r10, rcx
    r10 = t172;

    // 0x142ba24cf: sub r10, r13
    r10 = t173;

    // 0x142ba24d2: sub r10, rax
    r10 = v8538;

    // 0x142ba24d5: sub rsi, r13
    rsi = t174;

    // 0x142ba24d8: sub rsi, rax
    rsi = v8554;

    // 0x142ba24db: add rax, qword ptr [rbp - 0x110]
    rax = v3371;

    // 0x142ba24e2: sub r8, rdi
    r8 = v8514;

    // 0x142ba24e5: sub r10, rdi
    r10 = v8546;

    // 0x142ba24e8: sub rsi, rdi
    rsi = v8562;

    // 0x142ba24eb: add rax, rdi
    rax = v8570;

    // 0x142ba24f2: sub r10, r8
    r10 = v8586;

    // 0x142ba24f5: sub rsi, r8
    rsi = v8594;

    // 0x142ba24f8: add rax, r8
    rax = v8602;

    // 0x142ba24ff: sub rsi, r10
    rsi = v8622;

    // 0x142ba2502: mov r8, rax
    r8 = v8630;

    // 0x142ba2505: add r8, r10
    r8 = v8650;

    // 0x142ba250c: add r8, rsi
    r8 = v8652;

    // 0x142ba2516: mov rsi, rdx
    rsi = v8400;

    // 0x142ba2519: or rsi, r12
    rsi = v8368;

    // 0x142ba251c: mov r8, rsi
    r8 = v8685;

    // 0x142ba2529: sete sil
    rsi = t175;

    // 0x142ba252d: mov ecx, dword ptr [rbp - 0xc8]
    rcx = t176;

    // 0x142ba2533: and ecx, esi
    rcx = t177;

    // 0x142ba2535: mov rax, qword ptr [rbp - 0x1a8]
    rax = v4744;

    // 0x142ba2542: mov rsi, qword ptr [rbp - 0x1a0]
    rsi = v4874;

    // 0x142ba254b: mov rsi, qword ptr [rbp - 0x188]
    rsi = v4267;

    // 0x142ba2557: mov eax, ecx
    rax = t177;

    // 0x142ba2559: or eax, esi
    rax = t178;

    // 0x142ba255e: and esi, eax
    rsi = t179;

    // 0x142ba2560: mov r9, r8
    r9 = v8692;

    // 0x142ba256a: or rsi, r8
    rsi = v8764;

    // 0x142ba257e: imul rax, rsi
    rax = t180;

    // 0x142ba258c: add rsi, rax
    rsi = t181;

    // 0x142ba258f: imul rsi, qword ptr [rbp - 0x20]
    rsi = t182;

    // 0x142ba259b: mov rax, r12
    rax = v8368;

    // 0x142ba25b0: add rsi, r14
    rsi = v8502;

    // 0x142ba25bd: imul rdi, r14
    rdi = t183;

    // 0x142ba25cf: add r8, rdi
    r8 = v8855;

    // 0x142ba25d6: add r8, rsi
    r8 = v8845;

    // 0x142ba25ea: mov rax, qword ptr [rbp - 0x50]
    rax = v3175;

    // 0x142ba25ee: imul rsi, rax
    rsi = t184;

    // 0x142ba25f6: add rsi, rax
    rsi = v8898;

    // 0x142ba2612: add rax, r13
    rax = v8076;

    // 0x142ba261c: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v7853;

    // 0x142ba262e: mov rax, rdx
    rax = v8956;

    // 0x142ba2699: or rdi, rdx
    rdi = v9100;

    // 0x142ba26f7: mov r15, qword ptr [rbp - 0x88]
    r15 = v3190;

    // 0x142ba26fe: sub rdi, r15
    rdi = t185;

    // 0x142ba2701: add rdi, r11
    rdi = v9243;

    // 0x142ba2708: or rcx, rdx
    rcx = v9100;

    // 0x142ba270e: mov r12, qword ptr [rbp - 0x28]
    r12 = v7474;

    // 0x142ba2741: mov rdx, r15
    rdx = v9241;

    // 0x142ba2744: sub rcx, r15
    rcx = t185;

    // 0x142ba2747: add rcx, rax
    rcx = v9377;

    // 0x142ba274a: sub rcx, rdi
    rcx = v9385;

    // 0x142ba274d: mov r13, qword ptr [rbp - 0x70]
    r13 = v7629;

    // 0x142ba2755: add rcx, rdi
    rcx = v9283;

    // 0x142ba2758: add rdx, rcx
    rdx = v9375;

    // 0x142ba275e: mov rbx, qword ptr [rbp - 0x10]
    rbx = v8022;

    // 0x142ba2766: add rcx, rdx
    rcx = v9415;

    // 0x142ba277a: mov rax, qword ptr [rbp - 0x58]
    rax = v2826;

    // 0x142ba278c: add rax, rsi
    rax = v9464;

    // 0x142ba278f: mov r9, qword ptr [rbp - 0xe0]
    r9 = v5190;

    // 0x142ba2799: mov rdx, qword ptr [rbp - 0x18]
    rdx = v8108;

    // 0x142ba279d: or rdx, qword ptr [rbp - 0x78]
    rdx = v6616;

    // 0x142ba27a5: add r11, r9
    r11 = v9474;

    // 0x142ba27a8: sub r11, rdx
    r11 = v9497;

    // 0x142ba27ae: mov r10, qword ptr [rbp - 0x68]
    r10 = v7404;

    // 0x142ba27c0: mov rcx, qword ptr [rbp - 0x120]
    rcx = v5160;

    // 0x142ba27cd: sub rdi, rdx
    rdi = v9538;

    // 0x142ba27d0: sub rdi, r11
    rdi = v9546;

    // 0x142ba27f4: sub rdi, rdx
    rdi = v9581;

    // 0x142ba27f7: sub rdi, r11
    rdi = v9593;

    // 0x142ba27fa: sub rdi, rsi
    rdi = v9601;

    // 0x142ba280a: add r11, rdx
    r11 = v9493;

    // 0x142ba280d: sub rax, r11
    rax = v9476;

    // 0x142ba2810: add r11, qword ptr [rbp - 0xe8]
    r11 = v5221;

    // 0x142ba2817: sub rax, rsi
    rax = v9635;

    // 0x142ba281a: add r11, rsi
    r11 = v9643;

    // 0x142ba2821: sub rax, r8
    rax = v9651;

    // 0x142ba2824: add r11, r8
    r11 = v9659;

    // 0x142ba282b: add r11, rax
    r11 = v9679;

    // 0x142ba2835: or r12, r10
    r12 = v9521;

    // 0x142ba2838: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3203;

    // 0x142ba284e: add rsi, rdx
    rsi = v9717;

    // 0x142ba2851: mov rdi, qword ptr [rbp - 0x30]
    rdi = v8481;

    // 0x142ba2855: sub rdi, rdx
    rdi = t186;

    // 0x142ba2866: add rdi, rdx
    rdi = v9739;

    // 0x142ba286d: add rsi, rdi
    rsi = v9729;

    // 0x142ba2870: sub rdx, rdi
    rdx = v9749;

    // 0x142ba2877: add rdx, rsi
    rdx = v9765;

    // 0x142ba2888: mov rcx, qword ptr [rbp - 0x1b8]
    rcx = v3205;

    // 0x142ba288f: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v5736;

    // 0x142ba2896: sub rcx, rdx
    rcx = v9815;

    // 0x142ba289f: or rax, rbx
    rax = v9829;

    // 0x142ba28a2: imul rax, rcx
    rax = v9819;

    // 0x142ba28a6: add rax, rdx
    rax = v9843;

    // 0x142ba28ba: imul rax, qword ptr [rbp - 0x1b0]
    rax = t187;

    // 0x142ba28cb: mov r11d, eax
    r11 = t188;

    // 0x142ba28ce: and r11d, ecx
    r11 = t189;

    // 0x142ba28d6: mov ecx, eax
    rcx = t190;

    // 0x142ba28d8: and ecx, edx
    rcx = t191;

    // 0x142ba28e0: mov ebx, ecx
    rbx = t191;

    // 0x142ba28ed: mov rdi, qword ptr [rbp - 0x130]
    rdi = v4430;

    // 0x142ba28fb: mov rdx, rcx
    rdx = v9944;

    // 0x142ba2909: or rdi, rdx
    rdi = v9963;

    // 0x142ba2913: sbb rax, rax
    rax = v9985;

    // 0x142ba291d: or rdi, rax
    rdi = v10002;

    // 0x142ba292a: mov rsi, rdi
    rsi = v10009;

    // 0x142ba293b: mov rcx, rsi
    rcx = v10038;

    // 0x142ba2942: mov rdx, rsi
    rdx = v10038;

    // 0x142ba2960: mov rcx, rdi
    rcx = v10083;

    // 0x142ba2967: mov r8, rdi
    r8 = v10083;

    // 0x142ba296e: shr r8, cl
    r8 = v10098;

    // 0x142ba29b5: imul eax, ebx
    rax = t192;

    // 0x142ba29be: shr r11d, 0xe
    r11 = t193;

    // 0x142ba29c5: imul r14d, r11d
    r14 = t194;

    // 0x142ba29c9: mov r15d, r11d
    r15 = t193;

    // 0x142ba29cc: mov r12d, r14d
    r12 = t194;

    // 0x142ba29cf: shl r12d, 0xe
    r12 = t195;

    // 0x142ba29d3: add r12d, eax
    r12 = t196;

    // 0x142ba29e0: imul edi, ebx
    rdi = t197;

    // 0x142ba29e3: mov eax, ebx
    rax = t191;

    // 0x142ba29e5: mov r13d, edi
    r13 = t197;

    // 0x142ba29e8: shl r13d, 0xe
    r13 = t198;

    // 0x142ba29ec: add r13d, r12d
    r13 = t199;

    // 0x142ba29f4: and r12d, ecx
    r12 = t200;

    // 0x142ba29f7: mov r8d, r13d
    r8 = t199;

    // 0x142ba29fa: and r8d, ecx
    r8 = t201;

    // 0x142ba29fd: mov ecx, r13d
    rcx = t199;

    // 0x142ba2a05: and ecx, ebx
    rcx = t202;

    // 0x142ba2a07: shl ecx, 2
    rcx = t203;

    // 0x142ba2a16: and r13d, ecx
    r13 = t204;

    // 0x142ba2a19: mov ecx, r8d
    rcx = t201;

    // 0x142ba2a1c: shr ecx, 0x1a
    rcx = t205;

    // 0x142ba2a2d: mov ecx, r15d
    rcx = t193;

    // 0x142ba2a37: imul r9d, r15d
    r9 = t206;

    // 0x142ba2a3b: mov r15, r10
    r15 = v10145;

    // 0x142ba2a50: imul esi, eax
    rsi = t207;

    // 0x142ba2a53: mov ebx, eax
    rbx = t191;

    // 0x142ba2a5e: add r9d, esi
    r9 = t208;

    // 0x142ba2a61: mov r10, qword ptr [rbp - 0x38]
    r10 = v9868;

    // 0x142ba2a65: shr r10, 0x1c
    r10 = t209;

    // 0x142ba2a69: and edx, r10d
    rdx = t210;

    // 0x142ba2a71: and r10d, eax
    r10 = t211;

    // 0x142ba2a79: imul esi, r10d
    rsi = t212;

    // 0x142ba2a84: shr edi, 0xe
    rdi = t213;

    // 0x142ba2a8e: imul esi, ecx
    rsi = t214;

    // 0x142ba2a94: shl esi, 0xe
    rsi = t215;

    // 0x142ba2a97: shr r14d, 0xe
    r14 = t216;

    // 0x142ba2a9b: imul r11d, r10d
    r11 = t217;

    // 0x142ba2aa6: mov edi, r11d
    rdi = t217;

    // 0x142ba2aa9: shl edi, 0xe
    rdi = t218;

    // 0x142ba2abc: imul ecx, ebx
    rcx = t219;

    // 0x142ba2ac5: shl ecx, 0xe
    rcx = t220;

    // 0x142ba2ac8: mov r11, rcx
    r11 = v10612;

    // 0x142ba2ad2: shr edx, 0xe
    rdx = t221;

    // 0x142ba2ad5: imul eax, edx
    rax = t222;

    // 0x142ba2ade: mov ecx, edx
    rcx = t221;

    // 0x142ba2ae0: mov edx, eax
    rdx = t222;

    // 0x142ba2ae2: shl edx, 0xe
    rdx = t223;

    // 0x142ba2aee: seta al
    rax = t224;

    // 0x142ba2afc: seta bl
    rbx = t225;

    // 0x142ba2aff: mov r10d, ebx
    r10 = t226;

    // 0x142ba2b08: add edx, dword ptr [rbp - 0x40]
    rdx = t227;

    // 0x142ba2b0b: mov r8, qword ptr [rbp - 0x80]
    r8 = v10502;

    // 0x142ba2b0f: lea ebx, [rdx + r8]
    rbx = t228;

    // 0x142ba2b13: lea r8d, [r14 + rdi]
    r8 = t229;

    // 0x142ba2b17: add r8d, ebx
    r8 = t230;

    // 0x142ba2b1a: add r9d, esi
    r9 = t231;

    // 0x142ba2b24: add r8d, r9d
    r8 = t232;

    // 0x142ba2b27: add r8d, r11d
    r8 = t233;

    // 0x142ba2b2a: add r8d, eax
    r8 = t234;

    // 0x142ba2b2d: add r8d, r10d
    r8 = t235;

    // 0x142ba2b35: and ebx, r8d
    rbx = t236;

    // 0x142ba2b38: mov eax, r8d
    rax = t235;

    // 0x142ba2b40: and r8d, edi
    r8 = t237;

    // 0x142ba2b43: mov r9, qword ptr [rbp - 0xb0]
    r9 = v10311;

    // 0x142ba2b4a: lea r12d, [r9 + r13*4]
    r12 = t238;

    // 0x142ba2b4e: mov edi, edx
    rdi = t227;

    // 0x142ba2b56: and edi, r13d
    rdi = t239;

    // 0x142ba2b5f: and eax, r13d
    rax = t240;

    // 0x142ba2b62: mov r10d, eax
    r10 = t240;

    // 0x142ba2b70: shl ebx, 2
    rbx = t241;

    // 0x142ba2b73: mov r13, rbx
    r13 = v10863;

    // 0x142ba2b76: lea ebx, [rbx + r8*4]
    rbx = t242;

    // 0x142ba2b7a: mov rdi, qword ptr [rbp - 0x48]
    rdi = v10342;

    // 0x142ba2b7e: or edi, ebx
    rdi = t243;

    // 0x142ba2b83: adc edi, 0
    rdi = t244;

    // 0x142ba2b86: mov r8d, edi
    r8 = t244;

    // 0x142ba2b89: shl edi, 0x1c
    rdi = t245;

    // 0x142ba2b8c: or edi, r12d
    rdi = t246;

    // 0x142ba2b95: and r11d, edi
    r11 = t247;

    // 0x142ba2b98: add edi, dword ptr [rbp - 0x118]
    rdi = t248;

    // 0x142ba2b9e: and r8d, eax
    r8 = t249;

    // 0x142ba2ba7: and edi, r12d
    rdi = t250;

    // 0x142ba2bb3: seta al
    rax = t251;

    // 0x142ba2bbc: mov r11, qword ptr [rbp - 0x138]
    r11 = v3948;

    // 0x142ba2bc3: add r11d, eax
    r11 = t252;

    // 0x142ba2bcd: mov eax, r8d
    rax = t249;

    // 0x142ba2bd0: shr eax, 1
    rax = t253;

    // 0x142ba2bd8: mov r11d, r10d
    r11 = t240;

    // 0x142ba2bdb: shr r11d, 0x1a
    r11 = t254;

    // 0x142ba2be4: seta al
    rax = t255;

    // 0x142ba2bea: adc eax, r11d
    rax = t256;

    // 0x142ba2bf4: mov r8, qword ptr [rbp - 0x38]
    r8 = v9868;

    // 0x142ba2bf8: shr r8, 0x38
    r8 = t257;

    // 0x142ba2bfc: imul r8d, dword ptr [rbp - 8]
    r8 = t258;

    // 0x142ba2c01: mov rax, qword ptr [rbp - 0x50]
    rax = v10467;

    // 0x142ba2c05: imul eax, r15d
    rax = t259;

    // 0x142ba2c0d: imul ecx, dword ptr [rbp - 0x150]
    rcx = t260;

    // 0x142ba2c1a: imul eax, dword ptr [rbp - 0x158]
    rax = t261;

    // 0x142ba2c24: mov r15, qword ptr [rbp - 0x1e8]
    r15 = v10145;

    // 0x142ba2c2f: imul r15d, dword ptr [rbp - 0x154]
    r15 = t262;

    // 0x142ba2c3b: mov r9d, dword ptr [rbp - 0x144]
    r9 = t222;

    // 0x142ba2c42: shr r9d, 0xe
    r9 = t263;

    // 0x142ba2c46: mov ecx, dword ptr [rbp - 0x15c]
    rcx = t217;

    // 0x142ba2c4c: shr ecx, 0xe
    rcx = t264;

    // 0x142ba2c56: add esi, dword ptr [rbp - 0x30]
    rsi = t265;

    // 0x142ba2c59: mov r11d, esi
    r11 = t265;

    // 0x142ba2c61: and r11d, ebx
    r11 = t266;

    // 0x142ba2c66: mov eax, dword ptr [rbp - 0x140]
    rax = t239;

    // 0x142ba2c6f: seta dil
    rdi = t267;

    // 0x142ba2c73: add edx, dword ptr [rbp - 0x1d8]
    rdx = t268;

    // 0x142ba2c79: and edx, ebx
    rdx = t269;

    // 0x142ba2c80: seta r12b
    r12 = t270;

    // 0x142ba2c84: mov rax, qword ptr [rbp - 0x1d0]
    rax = v10612;

    // 0x142ba2c8b: add esi, eax
    rsi = t271;

    // 0x142ba2c8d: and esi, ebx
    rsi = t272;

    // 0x142ba2c95: seta r10b
    r10 = t273;

    // 0x142ba2c99: add r14d, dword ptr [rbp - 0x80]
    r14 = t274;

    // 0x142ba2c9d: add r14d, dword ptr [rbp - 0xa8]
    r14 = t275;

    // 0x142ba2ca4: add r14d, eax
    r14 = t276;

    // 0x142ba2ca7: add r14d, dword ptr [rbp - 0x14c]
    r14 = t277;

    // 0x142ba2cae: add r14d, dword ptr [rbp - 0x148]
    r14 = t278;

    // 0x142ba2cb5: and r14d, ebx
    r14 = t279;

    // 0x142ba2cbd: seta bl
    rbx = t280;

    // 0x142ba2cc8: mov rdx, qword ptr [rbp - 0x218]
    rdx = v5772;

    // 0x142ba2ccf: mov rsi, qword ptr [rbp - 0x200]
    rsi = v6423;

    // 0x142ba2cde: seta al
    rax = t281;

    // 0x142ba2ce1: mov rdx, qword ptr [rbp - 0x128]
    rdx = v5980;

    // 0x142ba2ce8: mov rsi, qword ptr [rbp - 0x210]
    rsi = v6191;

    // 0x142ba2cef: mov r13, qword ptr [rbp - 0x208]
    r13 = v6438;

    // 0x142ba2cfb: mov edx, dword ptr [rbp - 8]
    rdx = t260;

    // 0x142ba2cfe: add edx, r8d
    rdx = t282;

    // 0x142ba2d01: add edx, dword ptr [rbp - 0x50]
    rdx = t283;

    // 0x142ba2d04: mov rsi, r15
    rsi = v11154;

    // 0x142ba2d07: add esi, dword ptr [rbp - 0x20]
    rsi = t284;

    // 0x142ba2d0a: add esi, edx
    rsi = t285;

    // 0x142ba2d0c: add ecx, r9d
    rcx = t286;

    // 0x142ba2d0f: add ecx, dword ptr [rbp - 0x58]
    rcx = t287;

    // 0x142ba2d12: add ecx, esi
    rcx = t288;

    // 0x142ba2d14: add ecx, dword ptr [rbp - 0x88]
    rcx = t289;

    // 0x142ba2d1e: adc edi, ecx
    rdi = t290;

    // 0x142ba2d20: add edi, r12d
    rdi = t291;

    // 0x142ba2d23: add edi, r10d
    rdi = t292;

    // 0x142ba2d26: add edi, ebx
    rdi = t293;

    // 0x142ba2d28: add edi, eax
    rdi = t294;

    // 0x142ba2d2a: movzx eax, dil
    rax = t295;

    // 0x142ba2d2e: mov rcx, qword ptr [rbp - 0x1e0]
    rcx = v11067;

    // 0x142ba2d35: lea eax, [rcx + rax*4]
    rax = t296;

    // 0x142ba2d38: mov edx, eax
    rdx = t296;

    // 0x142ba2d3a: shl edx, 0x1b
    rdx = t297;

    // 0x142ba2d3d: add edx, dword ptr [rbp - 0xb0]
    rdx = t298;

    // 0x142ba2d43: mov edi, edx
    rdi = t298;

    // 0x142ba2d4a: and edi, esi
    rdi = t299;

    // 0x142ba2d4c: mov r8, qword ptr [rbp - 0x138]
    r8 = v10995;

    // 0x142ba2d53: add edx, r8d
    rdx = t300;

    // 0x142ba2d56: and esi, edx
    rsi = t301;

    // 0x142ba2d58: shl rdx, 0x1d
    rdx = t302;

    // 0x142ba2d5c: mov r9, qword ptr [rbp - 0x48]
    r9 = v10950;

    // 0x142ba2d60: or r9, rdx
    r9 = t303;

    // 0x142ba2d63: shr al, 2
    rax = t304;

    // 0x142ba2d66: add al, byte ptr [rbp - 0x230]
    rax = t305;

    // 0x142ba2d73: sete dl
    rdx = t306;

    // 0x142ba2d76: mov ebx, dword ptr [rbp - 0x118]
    rbx = t307;

    // 0x142ba2d7c: and bl, dl
    rbx = t308;

    // 0x142ba2d80: mov r12, qword ptr [rbp - 0x228]
    r12 = v2673;

    // 0x142ba2d87: mov rcx, qword ptr [rbp - 0x60]
    rcx = v8044;

    // 0x142ba2d8f: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v8406;

    // 0x142ba2d9b: mov rdx, qword ptr [rbp - 0x108]
    rdx = v8664;

    // 0x142ba2da7: mov rdx, qword ptr [rbp - 0x100]
    rdx = v8818;

    // 0x142ba2db3: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v8877;

    // 0x142ba2dbf: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v8908;

    // 0x142ba2dce: mov rdx, qword ptr [rbp - 0x1f0]
    rdx = v8937;

    // 0x142ba2ddd: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v9437;

    // 0x142ba2dec: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v9691;

    // 0x142ba2dfb: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v9785;

    // 0x142ba2e0a: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v9847;

    // 0x142ba2e19: seta dl
    rdx = t309;

    // 0x142ba2e1c: or dl, bl
    rdx = t310;

    // 0x142ba2e1e: add dl, al
    rdx = t311;

    // 0x142ba2e2a: mov rcx, r9
    rcx = v11630;

    // 0x142ba2e2d: and rcx, rax
    rcx = t312;

    // 0x142ba2e30: movzx eax, dl
    rax = t313;

    // 0x142ba2e33: shl rax, 0x3a
    rax = t314;

    // 0x142ba2e37: or rcx, rax
    rcx = t315;

    // 0x142ba2e3a: mov rax, qword ptr [rbp - 0xf8]
    rax = v8692;

    // 0x142ba2e41: or rax, qword ptr [rbp - 0x188]
    rax = v4267;

    // 0x142ba2e4f: mov rdx, rax
    rdx = v11879;

    // 0x142ba2e52: mov rax, qword ptr [rbp - 0x1a0]
    rax = v4874;

    // 0x142ba2e63: mov rdx, rax
    rdx = v11897;

    // 0x142ba2e66: mov rax, qword ptr [rbp - 0x178]
    rax = v3218;

    // 0x142ba2e6d: sub rax, rcx
    rax = t316;

    // 0x142ba2e70: imul rax, rdx
    rax = v11908;

    // 0x142ba2e74: add rax, rcx
    rax = t317;

    // 0x142ba2e89: imul rax, qword ptr [rbp - 0x1b0]
    rax = t318;

    // 0x142ba2e91: imul rax, qword ptr [rbp - 0x110]
    rax = t319;

    // 0x142ba2e99: add rax, qword ptr [rbp - 0x38]
    rax = t320;

    // 0x142ba2eaf: mov r9, qword ptr [rbp - 0x238]
    r9 = v3259;

    // 0x142ba2ebe: mov r8, qword ptr [rbp - 0x240]
    r8 = v3246;

    // 0x142ba2ec8: mov rax, qword ptr [rbp - 0xa0]
    rax = v2824;

    // 0x142ba2ecf: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4186;

    // 0x142ba2ee7: mov eax, dword ptr [rbp - 0x160]
    rax = t321;

    // 0x142ba2eed: and al, byte ptr [rbp - 1]
    rax = t322;

    // 0x142ba2ef0: and al, dl
    rax = t323;

    // 0x142ba2ef5: mov rax, qword ptr [rbp - 0x1f8]
    rax = v7670;

    // 0x142ba2f18: mov r10, qword ptr [rbp - 0x68]
    r10 = v7404;

    // 0x142ba2f23: mov rsi, rax
    rsi = v12090;

    // 0x142ba2f2d: add rdx, r8
    rdx = v12104;

    // 0x142ba2f30: add rax, rcx
    rax = v11970;

    // 0x142ba2f33: adc rdx, rdi
    rdx = v11982;

    // 0x142ba2f50: mov rdx, qword ptr [rbp - 0x248]
    rdx = v3272;

    // 0x142ba2f57: imul rax, rdx
    rax = t324;

    // 0x142ba2f5b: mov rcx, qword ptr [rbp - 0x1b8]
    rcx = v3205;

    // 0x142ba2f62: sub rdx, rcx
    rdx = t325;

    // 0x142ba2f65: mov r9, qword ptr [rbp - 0x18]
    r9 = v8108;

    // 0x142ba2f6d: add rdx, rcx
    rdx = v12162;

    // 0x142ba2f82: mov r11, qword ptr [rbp - 0x78]
    r11 = v6616;

    // 0x142ba2f86: mov rcx, r11
    rcx = v12192;

    // 0x142ba2fa1: add r8, r11
    r8 = v12202;

    // 0x142ba2fa8: sub rdi, rdx
    rdi = t326;

    // 0x142ba2fab: mov rsi, r10
    rsi = v12074;

    // 0x142ba2fb2: mov r9, qword ptr [rbp - 0x40]
    r9 = v11401;

    // 0x142ba2fb6: sub r9, rdx
    r9 = t327;

    // 0x142ba2fb9: sub r9, rdi
    r9 = v12232;

    // 0x142ba2fbc: mov r13, r9
    r13 = v12240;

    // 0x142ba2fcd: sub r11, r8
    r11 = v12198;

    // 0x142ba2fd0: add r9, r11
    r9 = v12250;

    // 0x142ba2fd7: sub r11, r9
    r11 = v12256;

    // 0x142ba2fe4: add r10, r11
    r10 = v12284;

    // 0x142ba2fe7: mov rbx, r11
    rbx = v12276;

    // 0x142ba2fea: mov r11, qword ptr [rbp - 0x28]
    r11 = v7474;

    // 0x142ba2ff2: mov r15, qword ptr [rbp - 0x70]
    r15 = v7629;

    // 0x142ba2ff6: or r11, r15
    r11 = v12302;

    // 0x142ba2ffd: sub rax, rdx
    rax = t328;

    // 0x142ba3000: add rdx, rdi
    rdx = v12178;

    // 0x142ba3003: sub rax, rdi
    rax = v12315;

    // 0x142ba3006: add rdx, r11
    rdx = v12323;

    // 0x142ba3009: sub rax, r11
    rax = v12331;

    // 0x142ba300c: mov r11, qword ptr [rbp - 0x10]
    r11 = v8022;

    // 0x142ba3014: add rax, rdx
    rax = v12339;

    // 0x142ba3029: mov rdx, qword ptr [rbp - 0x220]
    rdx = v6453;

    // 0x142ba3037: mov rsi, qword ptr [rbp - 0x1c0]
    rsi = v3062;

    // 0x142ba3041: add rdx, rax
    rdx = v12398;

    // 0x142ba3051: mov rdi, rdx
    rdi = v12406;

    // 0x142ba3065: add rdx, rax
    rdx = v12428;

    // 0x142ba307d: add rax, qword ptr [rbp - 0xd0]
    rax = t329;

    // 0x142ba308c: sub rbx, r10
    rbx = v12294;

    // 0x142ba3099: add rax, rbx
    rax = v12496;

    // 0x142ba30a0: sub rbx, rax
    rbx = v12488;

    // 0x142ba30ad: add rdx, rbx
    rdx = v12518;

    // 0x142ba30b4: add rcx, qword ptr [rbp - 0x190]
    rcx = v2792;

    // 0x142ba30bb: add rcx, r8
    rcx = v12532;

    // 0x142ba30be: add rcx, r9
    rcx = v12540;

    // 0x142ba30c1: add rcx, r10
    rcx = v12548;

    // 0x142ba30c4: add rcx, rax
    rcx = v12556;

    // 0x142ba30c7: add rcx, rdx
    rcx = v12564;

    // 0x142ba30e2: pop rbp
    rbp = v2057;

    // 0x1403da68c: mov rsp, r12
    rsp = v11679;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11694;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11707;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v11720;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v11733;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v11746;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v11772;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v11785;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v11798;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v11811;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v11920;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v11949;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v12361;

    // 0x14038d2f8: pop rax
    rax = v12656;

    // 0x14038d313: pop rax
    rax = v12924;

    // 0x14038d3d5: pop rbx
    rbx = v12674;

    // 0x14038d3d6: pop rax
    rax = v12971;

    // 0x14021fee5: mov rax, qword ptr [r12 + 0xb8]
    rax = v13033;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v13349;

    // 0x14038efcd: mov rsp, r12
    rsp = v13316;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t330;
    zmm0 = t331;
    zmm0 = t332;
    zmm0 = t333;
    zmm0 = t334;
    zmm0 = t335;
    zmm0 = t336;
    zmm0 = t337;

    // 0x14038f004: mov r12, rsp
    r12 = v13389;

    // 0x140ed4ee1: mov rdx, qword ptr [r12 + 0x48]
    rdx = v12636;

    // 0x140ed4ee6: mov rsi, qword ptr [r12 + 0x80]
    rsi = v12644;

    // 0x140ed4efe: mov r8, qword ptr [r12 + 0x118]
    r8 = v12666;

    // 0x140ed4f06: mov r9, qword ptr [r12 + 0x148]
    r9 = v13046;

    // 0x140ed4f0e: mov r10, qword ptr [r12 + 0x150]
    r10 = v12676;

    // 0x14042d442: mov rbp, qword ptr [r12 + 0x190]
    rbp = v14519;

    // 0x140080a06: mov rbp, rsp
    rbp = v14558;

    // 0x140080a0a: mov r8, qword ptr [r12 + 0xa0]
    r8 = v14489;

    // 0x140080a1a: mov rcx, qword ptr [r12 + 0x168]
    rcx = v12680;

    // 0x140080a22: mov rdx, qword ptr [r12 + 0x190]
    rdx = v14543;

    // 0x140080a3f: xor rsi, rcx
    rsi = t338;

    // 0x140080a59: cmove r11, r8
    r11 = v14592;

    // 0x140080a5d: cmovne r10, qword ptr [r12]
    r10 = v14621;

    // 0x140080a67: mov rbx, qword ptr [r12 + 0x80]
    rbx = v12644;

    // 0x140080a6f: cmove rbx, r8
    rbx = v14641;

    // 0x140080a73: cmovne rdx, qword ptr [r12 + 0xe8]
    rdx = v14590;

    // 0x140080a7c: mov r14, qword ptr [r12 + 0x148]
    r14 = v13046;

    // 0x140080a84: cmove r14, rcx
    r14 = v14588;

    // 0x140080a91: cmovne r9, r8
    r9 = v14664;

    // 0x140080ac2: cmovne rsi, rcx
    rsi = v14604;

    // 0x140080ace: cmovne rax, rdi
    rax = v14613;

    // 0x140080ad6: pop rbp
    rbp = v14541;

    // 0x1403fe230: mov rsp, r12
    rsp = v14362;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v14639;

    // 0x14038d3e8: mov r8, qword ptr [rsp + 0x30]
    r8 = v14666;

    // 0x14038d3f3: mov r12, qword ptr [rsp + 0x48]
    r12 = v12634;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v12636;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v14645;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v12654;

    // 0x14038d43f: mov rax, qword ptr [rsp + 0xf0]
    rax = v14647;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v12658;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v12660;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v14452;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v14651;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v14734;

    // 0x14038d2f8: pop rax
    rax = v14807;

    // 0x14038d313: pop rax
    rax = v15075;

    // 0x14038d3d5: pop rbx
    rbx = v14825;

    // 0x14038d3d6: pop rax
    rax = v15122;

    // 0x14189ddb2: mov rax, qword ptr [r12 + 0xb8]
    rax = v15184;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v15500;

    // 0x14038efcd: mov rsp, r12
    rsp = v15467;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t339;
    zmm0 = t340;
    zmm0 = t341;
    zmm0 = t342;
    zmm0 = t343;

    // 0x14038f004: mov r12, rsp
    r12 = v15540;

    // 0x141d0f858: mov r8, qword ptr [r12 + 0x40]
    r8 = v14785;

    // 0x141d0f85d: mov r9, qword ptr [r12 + 0x48]
    r9 = v14787;

    // 0x141d0f87a: mov r11, qword ptr [r12 + 0xf0]
    r11 = v14809;

    // 0x141d0f882: mov rbx, qword ptr [r12 + 0xf8]
    rbx = v14811;

    // 0x141d0f892: mov r15, qword ptr [r12 + 0x148]
    r15 = v15197;

    // 0x141d0f8a2: mov rdx, qword ptr [r12 + 0x168]
    rdx = v14831;

    // 0x141d0f8fe: xor rsi, rdx
    rsi = t344;

    // 0x141d0f943: xor rsi, rdx
    rsi = t345;

    // 0x141d0f964: xor rcx, rdx
    rcx = t346;

    // 0x14130e962: mov rax, qword ptr [r12 + 0xa0]
    rax = v16736;

    // 0x14130e97a: mov rsi, qword ptr [r12 + 0x148]
    rsi = v16812;

    // 0x14045d391: mov rsp, r12
    rsp = v16510;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v16846;

    // 0x14038d3dd: movups xmm2, xmmword ptr [rsp + 0x10]
    zmm2 = 0x0;

    // 0x14038d3e2: movups xmm12, xmmword ptr [rsp + 0x20]
    zmm12 = 0x0;

    // 0x14038d3ed: movups xmm9, xmmword ptr [rsp + 0x38]
    zmm9 = 0x0;

    // 0x14038d3f3: mov r12, qword ptr [rsp + 0x48]
    r12 = v16692;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v16707;

    // 0x14038d3fd: movups xmm3, xmmword ptr [rsp + 0x58]
    zmm3 = 0x0;

    // 0x14038d402: movups xmm8, xmmword ptr [rsp + 0x68]
    zmm8 = 0x0;

    // 0x14038d408: movups xmm5, xmmword ptr [rsp + 0x78]
    zmm5 = 0x0;

    // 0x14038d415: movups xmm15, xmmword ptr [rsp + 0x98]
    zmm15 = 0x0;

    // 0x14038d41e: movups xmm7, xmmword ptr [rsp + 0xb0]
    zmm7 = 0x0;

    // 0x14038d426: movups xmm14, xmmword ptr [rsp + 0xc8]
    zmm14 = 0x0;

    // 0x14038d42f: movups xmm6, xmmword ptr [rsp + 0xd8]
    zmm6 = 0x0;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v14805;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = 0x2000000;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v16773;

    // 0x14038d457: mov r11, qword ptr [rsp + 0x108]
    r11 = 0x0;

    // 0x14038d45f: movups xmm11, xmmword ptr [rsp + 0x110]
    zmm11 = 0x0;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v16791;

    // 0x14038d470: mov r10, qword ptr [rsp + 0x128]
    r10 = 0x0;

    // 0x14038d478: movups xmm4, xmmword ptr [rsp + 0x130]
    zmm4 = 0x0;

    // 0x14038d480: movups xmm10, xmmword ptr [rsp + 0x140]
    zmm10 = 0x0;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v16812;

    // 0x14038d499: movups xmm0, xmmword ptr [rsp + 0x160]
    zmm0 = 0x454741500000000000000001;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v16844;

    // 0x14038d4a9: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x14038d4b1: movups xmm13, xmmword ptr [rsp + 0x188]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v16962;

    // 0x1401b0888: mov rdi, rcx
    rdi = v16906;

    // 0x1401b0895: mov rdx, rcx
    rdx = v16906;

    // 0x1401b0898: imul rdx, rax
    rdx = t347;

    // 0x1401b089c: mov rbx, rdx
    rbx = v17036;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t348;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v17036;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t349;

    // 0x1401b08aa: shr rbx, cl
    rbx = t350;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t351;

    // 0x1401b08b0: imul rbx, rax
    rbx = t352;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t353;

    // 0x1401b08c1: imul rax, rbx
    rax = t354;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t355;

    // 0x1401b08d2: xor rcx, rax
    rcx = t356;

    // 0x1401b08df: imul rax, rbx
    rax = t357;

    // 0x1401b08ed: xor r8, rax
    r8 = t358;

    // 0x1401b08fa: imul rax, rbx
    rax = t359;

    // 0x1401b0905: sub r9, rax
    r9 = t360;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fedf8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t361;
    *(uint8_t*)0x7fff001fee4e = t362;
    *(uint8_t*)0x7fff001fee4d = t363;
    *(uint8_t*)0x7fff001fee4c = t364;
    *(uint8_t*)0x7fff001fee4b = t365;
    *(uint8_t*)0x7fff001fee4a = t366;
    *(uint8_t*)0x7fff001fee49 = t367;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t368;
    *(uint8_t*)0x7fff001fee76 = t369;
    *(uint8_t*)0x7fff001fee75 = t370;
    *(uint8_t*)0x7fff001fee74 = t371;
    *(uint8_t*)0x7fff001fee73 = t372;
    *(uint8_t*)0x7fff001fee72 = t373;
    *(uint8_t*)0x7fff001fee71 = t374;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t375;
    *(uint8_t*)0x7fff001fee96 = t376;
    *(uint8_t*)0x7fff001fee95 = t377;
    *(uint8_t*)0x7fff001fee94 = t378;
    *(uint8_t*)0x7fff001fee93 = t379;
    *(uint8_t*)0x7fff001fee92 = t380;
    *(uint8_t*)0x7fff001fee91 = t381;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t382;
    *(uint8_t*)0x7fff001feece = t383;
    *(uint8_t*)0x7fff001feecd = t384;
    *(uint8_t*)0x7fff001feecc = t385;
    *(uint8_t*)0x7fff001feecb = t386;
    *(uint8_t*)0x7fff001feeca = t387;
    *(uint8_t*)0x7fff001feec9 = t388;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t389;
    *(uint8_t*)0x7fff001fee26 = t390;
    *(uint8_t*)0x7fff001fee25 = t391;
    *(uint8_t*)0x7fff001fee24 = t392;
    *(uint8_t*)0x7fff001fee23 = t393;
    *(uint8_t*)0x7fff001fee22 = t394;
    *(uint8_t*)0x7fff001fee21 = t395;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t396;
    *(uint8_t*)0x7fff001fef2e = t397;
    *(uint8_t*)0x7fff001fef2d = t398;
    *(uint8_t*)0x7fff001fef2c = t399;
    *(uint8_t*)0x7fff001fef2b = t400;
    *(uint8_t*)0x7fff001fef2a = t401;
    *(uint8_t*)0x7fff001fef29 = t402;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t403;
    *(uint8_t*)0x7fff001fef3e = t404;
    *(uint8_t*)0x7fff001fef3d = t405;
    *(uint8_t*)0x7fff001fef3c = t406;
    *(uint8_t*)0x7fff001fef3b = t407;
    *(uint8_t*)0x7fff001fef3a = t408;
    *(uint8_t*)0x7fff001fef39 = t409;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t410;
    *(uint8_t*)0x7fff001fef46 = t411;
    *(uint8_t*)0x7fff001fef45 = t412;
    *(uint8_t*)0x7fff001fef44 = t413;
    *(uint8_t*)0x7fff001fef43 = t414;
    *(uint8_t*)0x7fff001fef42 = t415;
    *(uint8_t*)0x7fff001fef41 = t416;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t417;
    *(uint8_t*)0x7fff001fef66 = t418;
    *(uint8_t*)0x7fff001fef65 = t419;
    *(uint8_t*)0x7fff001fef64 = t420;
    *(uint8_t*)0x7fff001fef63 = t421;
    *(uint8_t*)0x7fff001fef62 = t422;
    *(uint8_t*)0x7fff001fef61 = t423;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t424;
    *(uint8_t*)0x7fff001fef96 = t425;
    *(uint8_t*)0x7fff001fef95 = t426;
    *(uint8_t*)0x7fff001fef94 = t427;
    *(uint8_t*)0x7fff001fef93 = t428;
    *(uint8_t*)0x7fff001fef92 = t429;
    *(uint8_t*)0x7fff001fef91 = t430;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t431;
    *(uint8_t*)0x7fff001fef9e = t432;
    *(uint8_t*)0x7fff001fef9d = t433;
    *(uint8_t*)0x7fff001fef9c = t434;
    *(uint8_t*)0x7fff001fef9b = t435;
    *(uint8_t*)0x7fff001fef9a = t436;
    *(uint8_t*)0x7fff001fef99 = t437;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t438;
    *(uint8_t*)0x7fff001fefb6 = t439;
    *(uint8_t*)0x7fff001fefb5 = t440;
    *(uint8_t*)0x7fff001fefb4 = t441;
    *(uint8_t*)0x7fff001fefb3 = t442;
    *(uint8_t*)0x7fff001fefb2 = t443;
    *(uint8_t*)0x7fff001fefb1 = t444;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14046f446: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142a14bd9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142a14bea: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142ba124e: push rbp
    *(uint8_t*)0x7fff001fee37 = t417;
    *(uint8_t*)0x7fff001fee36 = t418;
    *(uint8_t*)0x7fff001fee35 = t419;
    *(uint8_t*)0x7fff001fee34 = t420;
    *(uint8_t*)0x7fff001fee33 = t421;
    *(uint8_t*)0x7fff001fee32 = t422;
    *(uint8_t*)0x7fff001fee31 = t423;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142ba1282: cmp r13, rax
    *(bytes<0>*)<sym> = 0xeaff3d3e377a1be4;

    // 0x142ba1293: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v2826;

    // 0x142ba132c: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x3c34b6;

    // 0x142ba1343: mov qword ptr [rbp - 0x1c0], r8
    *(uint8_t*)0x7fff001fec77 = 0x3c;
    *(uint8_t*)0x7fff001fec76 = 0xf6;
    *(uint8_t*)0x7fff001fec75 = 0xad;
    *(uint8_t*)0x7fff001fec74 = 0xc;
    *(uint8_t*)0x7fff001fec73 = 0x7a;
    *(uint8_t*)0x7fff001fec72 = 0xdc;
    *(uint8_t*)0x7fff001fec71 = 0x1f;
    *(uint64_t*)0x7fff001fec70 = v3062;

    // 0x142ba134e: cmp edi, r9d
    *(bytes<0>*)<sym> = 0x12f123;

    // 0x142ba1356: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t445;
    *(uint8_t*)0x7fff001fed46 = t446;
    *(uint8_t*)0x7fff001fed45 = t447;
    *(uint8_t*)0x7fff001fed44 = t448;
    *(uint8_t*)0x7fff001fed43 = t449;
    *(uint8_t*)0x7fff001fed42 = t450;
    *(uint8_t*)0x7fff001fed41 = t451;
    *(uint64_t*)0x7fff001fed40 = v3090;

    // 0x142ba1375: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t452;
    *(uint8_t*)0x7fff001fed2e = t453;
    *(uint8_t*)0x7fff001fed2d = t454;
    *(uint8_t*)0x7fff001fed2c = t455;
    *(uint8_t*)0x7fff001fed2b = t456;
    *(uint8_t*)0x7fff001fed2a = t457;
    *(uint8_t*)0x7fff001fed29 = t458;
    *(uint64_t*)0x7fff001fed28 = v3120;

    // 0x142ba1388: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3147;

    // 0x142ba139a: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t459;
    *(uint8_t*)0x7fff001fedee = t460;
    *(uint8_t*)0x7fff001feded = t461;
    *(uint8_t*)0x7fff001fedec = t462;
    *(uint8_t*)0x7fff001fedeb = t463;
    *(uint8_t*)0x7fff001fedea = t464;
    *(uint8_t*)0x7fff001fede9 = t465;
    *(uint64_t*)0x7fff001fede8 = v3162;

    // 0x142ba13a6: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t466;
    *(uint8_t*)0x7fff001fede6 = t467;
    *(uint8_t*)0x7fff001fede5 = t468;
    *(uint8_t*)0x7fff001fede4 = t469;
    *(uint8_t*)0x7fff001fede3 = t470;
    *(uint8_t*)0x7fff001fede2 = t471;
    *(uint8_t*)0x7fff001fede1 = t472;
    *(uint64_t*)0x7fff001fede0 = v3175;

    // 0x142ba13ba: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t473;
    *(uint8_t*)0x7fff001fedae = t474;
    *(uint8_t*)0x7fff001fedad = t475;
    *(uint8_t*)0x7fff001fedac = t476;
    *(uint8_t*)0x7fff001fedab = t477;
    *(uint8_t*)0x7fff001fedaa = t478;
    *(uint8_t*)0x7fff001feda9 = t479;
    *(uint64_t*)0x7fff001feda8 = v3190;

    // 0x142ba13d1: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = t480;
    *(uint8_t*)0x7fff001fec7e = t481;
    *(uint8_t*)0x7fff001fec7d = t482;
    *(uint8_t*)0x7fff001fec7c = t483;
    *(uint8_t*)0x7fff001fec7b = t484;
    *(uint8_t*)0x7fff001fec7a = t485;
    *(uint8_t*)0x7fff001fec79 = t486;
    *(uint64_t*)0x7fff001fec78 = v3205;

    // 0x142ba13e0: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t487;
    *(uint8_t*)0x7fff001fecbe = t488;
    *(uint8_t*)0x7fff001fecbd = t489;
    *(uint8_t*)0x7fff001fecbc = t490;
    *(uint8_t*)0x7fff001fecbb = t491;
    *(uint8_t*)0x7fff001fecba = t492;
    *(uint8_t*)0x7fff001fecb9 = t493;
    *(uint64_t*)0x7fff001fecb8 = v3218;

    // 0x142ba13ef: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t494;
    *(uint8_t*)0x7fff001fedd6 = t495;
    *(uint8_t*)0x7fff001fedd5 = t496;
    *(uint8_t*)0x7fff001fedd4 = t497;
    *(uint8_t*)0x7fff001fedd3 = t498;
    *(uint8_t*)0x7fff001fedd2 = t499;
    *(uint8_t*)0x7fff001fedd1 = t500;
    *(uint64_t*)0x7fff001fedd0 = v3231;

    // 0x142ba1403: mov qword ptr [rbp - 0x240], rcx
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v3246;

    // 0x142ba1412: mov qword ptr [rbp - 0x238], rcx
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v3259;

    // 0x142ba1421: mov qword ptr [rbp - 0x248], rcx
    *(uint8_t*)0x7fff001febef = t501;
    *(uint8_t*)0x7fff001febee = t502;
    *(uint8_t*)0x7fff001febed = t503;
    *(uint8_t*)0x7fff001febec = t504;
    *(uint8_t*)0x7fff001febeb = t505;
    *(uint8_t*)0x7fff001febea = t506;
    *(uint8_t*)0x7fff001febe9 = t507;
    *(uint64_t*)0x7fff001febe8 = v3272;

    // 0x142ba1432: mov qword ptr [rcx + rdx], rdi
    *(uint8_t*)0x140329167 = 0xd5;
    *(uint8_t*)0x140329166 = 0x79;
    *(uint8_t*)0x140329165 = 0x94;
    *(uint8_t*)0x140329164 = 0xbc;
    *(uint8_t*)0x140329163 = 0x48;
    *(uint8_t*)0x140329162 = 0xfc;
    *(uint8_t*)0x140329161 = 0x34;
    *(uint64_t*)0x140329160 = v3140;

    // 0x142ba1443: mov qword ptr [rbp - 0xf8], r11
    *(uint64_t*)0x7fff001fed38 = v3300;

    // 0x142ba145d: mov qword ptr [rbp - 0x100], rdx
    *(uint64_t*)0x7fff001fed30 = v3330;

    // 0x142ba147b: mov qword ptr [rbp - 0x110], rdi
    *(uint64_t*)0x7fff001fed20 = v3371;

    // 0x142ba1482: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001ff12f = 0x0;
    *(uint8_t*)0x7fff001ff12e = 0x0;
    *(uint8_t*)0x7fff001ff12d = 0x0;
    *(uint8_t*)0x7fff001ff12c = 0x0;
    *(uint8_t*)0x7fff001ff12b = 0x0;
    *(uint8_t*)0x7fff001ff12a = 0x0;
    *(uint8_t*)0x7fff001ff129 = 0x0;
    *(uint8_t*)0x7fff001ff128 = 0x0;
    *(uint8_t*)0x7fff001ff127 = 0x0;
    *(uint8_t*)0x7fff001ff126 = 0x0;
    *(uint8_t*)0x7fff001ff125 = 0x0;
    *(uint8_t*)0x7fff001ff124 = 0x0;
    *(uint8_t*)0x7fff001ff123 = 0x0;
    *(uint8_t*)0x7fff001ff122 = 0x0;
    *(uint8_t*)0x7fff001ff121 = 0x0;
    *(uint128_t*)0x7fff001ff120 = 0x0;

    // 0x142ba14aa: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v3188;

    // 0x142ba14bb: mov dword ptr [rcx + rdx], r8d
    *(uint8_t*)0x7fff001ff133 = t508;
    *(uint8_t*)0x7fff001ff132 = t509;
    *(uint8_t*)0x7fff001ff131 = t510;
    *(uint8_t*)0x7fff001ff130 = t511;
    *(uint32_t*)0x7fff001ff130 = t512;

    // 0x142ba14bf: mov qword ptr [rbp - 0x1b0], r8
    *(uint8_t*)0x7fff001fec87 = t513;
    *(uint8_t*)0x7fff001fec86 = t514;
    *(uint8_t*)0x7fff001fec85 = t515;
    *(uint8_t*)0x7fff001fec84 = t516;
    *(uint8_t*)0x7fff001fec83 = t508;
    *(uint8_t*)0x7fff001fec82 = t509;
    *(uint8_t*)0x7fff001fec81 = t510;
    *(uint64_t*)0x7fff001fec80 = v3244;

    // 0x142ba14ea: mov qword ptr [rbp - 0x190], r15
    *(uint64_t*)0x7fff001feca0 = v2792;

    // 0x142ba153f: movups xmmword ptr [rsi + rdx], xmm0
    *(uint8_t*)0xffffffffffffffef = 0xff;
    *(uint8_t*)0xffffffffffffffee = 0x8d;
    *(uint8_t*)0xffffffffffffffed = 0x45;
    *(uint8_t*)0xffffffffffffffec = 0xd3;
    *(uint8_t*)0xffffffffffffffeb = 0x8b;
    *(uint8_t*)0xffffffffffffffea = 0xc9;
    *(uint8_t*)0xffffffffffffffe9 = 0x33;
    *(uint8_t*)0xffffffffffffffe8 = 0x45;
    *(uint8_t*)0xffffffffffffffe7 = 0x80;
    *(uint8_t*)0xffffffffffffffe6 = 0x0;
    *(uint8_t*)0xffffffffffffffe5 = 0x0;
    *(uint8_t*)0xffffffffffffffe4 = 0x0;
    *(uint8_t*)0xffffffffffffffe3 = 0x0;
    *(uint8_t*)0xffffffffffffffe2 = 0x0;
    *(uint8_t*)0xffffffffffffffe1 = 0x0;
    *(uint128_t*)0xffffffffffffffe0 = 0xff8d45d38bc933458000000000000007;

    // 0x142ba15ad: movdqu xmmword ptr [rdx + rax], xmm0
    *(uint8_t*)0xffffffffffffffdf = 0x0;
    *(uint8_t*)0xffffffffffffffde = 0x0;
    *(uint8_t*)0xffffffffffffffdd = 0x0;
    *(uint8_t*)0xffffffffffffffdc = 0x0;
    *(uint8_t*)0xffffffffffffffdb = 0x45;
    *(uint8_t*)0xffffffffffffffda = 0x47;
    *(uint8_t*)0xffffffffffffffd9 = 0x41;
    *(uint8_t*)0xffffffffffffffd8 = 0x50;
    *(uint8_t*)0xffffffffffffffd7 = 0x0;
    *(uint8_t*)0xffffffffffffffd6 = 0x0;
    *(uint8_t*)0xffffffffffffffd5 = 0x0;
    *(uint8_t*)0xffffffffffffffd4 = 0x0;
    *(uint8_t*)0xffffffffffffffd3 = 0x0;
    *(uint8_t*)0xffffffffffffffd2 = 0x0;
    *(uint8_t*)0xffffffffffffffd1 = 0x0;
    *(uint128_t*)0xffffffffffffffd0 = 0x454741500000000000000001;

    // 0x142ba15cf: mov qword ptr [rbp - 0xa0], r10
    *(uint64_t*)0x7fff001fed90 = v2824;

    // 0x142ba15dd: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t517;
    *(uint8_t*)0x7fff001fedf6 = t518;
    *(uint8_t*)0x7fff001fedf5 = t519;
    *(uint8_t*)0x7fff001fedf4 = t520;
    *(uint8_t*)0x7fff001fedf3 = t521;
    *(uint8_t*)0x7fff001fedf2 = t522;
    *(uint8_t*)0x7fff001fedf1 = t523;
    *(uint64_t*)0x7fff001fedf0 = v3203;

    // 0x142ba1604: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3842;

    // 0x142ba160c: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v3861;

    // 0x142ba1614: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v3880;

    // 0x142ba163d: mov r10d, r9d
    *(bytes<0>*)<sym> = t524;

    // 0x142ba1640: and r10d, eax
    *(bytes<0>*)<sym> = t525;

    // 0x142ba1643: lea edx, [r9 + rcx]
    *(bytes<0>*)<sym> = t526;

    // 0x142ba164d: and edx, r15d
    *(bytes<0>*)<sym> = t527;

    // 0x142ba1653: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t528;
    *(uint8_t*)0x7fff001fed1e = t529;
    *(uint8_t*)0x7fff001fed1d = t530;
    *(uint8_t*)0x7fff001fed1c = t531;
    *(uint8_t*)0x7fff001fed1b = t532;
    *(uint8_t*)0x7fff001fed1a = t533;
    *(uint8_t*)0x7fff001fed19 = t534;
    *(uint64_t*)0x7fff001fed18 = v3899;

    // 0x142ba1661: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t535;
    *(uint8_t*)0x7fff001fecfe = t536;
    *(uint8_t*)0x7fff001fecfd = t537;
    *(uint8_t*)0x7fff001fecfc = t538;
    *(uint8_t*)0x7fff001fecfb = t539;
    *(uint8_t*)0x7fff001fecfa = t540;
    *(uint8_t*)0x7fff001fecf9 = t541;
    *(uint64_t*)0x7fff001fecf8 = v3948;

    // 0x142ba166f: mov ebx, r11d
    *(bytes<0>*)<sym> = t542;

    // 0x142ba1672: and ebx, r15d
    *(bytes<0>*)<sym> = t543;

    // 0x142ba1677: cmp r10d, edx
    *(bytes<0>*)<sym> = t544;

    // 0x142ba167d: lea r10d, [rax + r8]
    *(bytes<0>*)<sym> = t545;

    // 0x142ba1681: add r11d, r10d
    *(bytes<0>*)<sym> = t546;

    // 0x142ba168e: and r14d, r15d
    *(bytes<0>*)<sym> = t547;

    // 0x142ba1699: mov qword ptr [rbp - 0x230], rcx
    *(uint8_t*)0x7fff001fec07 = t548;
    *(uint8_t*)0x7fff001fec06 = t549;
    *(uint8_t*)0x7fff001fec05 = t550;
    *(uint8_t*)0x7fff001fec04 = t551;
    *(uint8_t*)0x7fff001fec03 = t552;
    *(uint8_t*)0x7fff001fec02 = t553;
    *(uint8_t*)0x7fff001fec01 = t554;
    *(uint64_t*)0x7fff001fec00 = v4048;

    // 0x142ba16a3: cmp ebx, r14d
    *(bytes<0>*)<sym> = t555;

    // 0x142ba16b3: mov qword ptr [r11 + rsi], rdi
    *(uint8_t*)0xfffffffffffffff7 = 0x0;
    *(uint8_t*)0xfffffffffffffff6 = 0x0;
    *(uint8_t*)0xfffffffffffffff5 = 0xff;
    *(uint8_t*)0xfffffffffffffff4 = 0xff;
    *(uint8_t*)0xfffffffffffffff3 = 0xff;
    *(uint8_t*)0xfffffffffffffff2 = 0xff;
    *(uint8_t*)0xfffffffffffffff1 = 0xff;
    *(uint64_t*)0xfffffffffffffff0 = v3832;

    // 0x142ba16b7: test r10d, 0x1fffffff
    *(bytes<0>*)<sym> = t556;

    // 0x142ba16ca: movzx eax, al
    *(bytes<0>*)<sym> = t557;
    *(bytes<0>*)<sym> = t558;

    // 0x142ba16eb: cmp r13, rax
    *(bytes<0>*)<sym> = 0x34095cd0f2d2edf3;

    // 0x142ba16fe: cmp r13, rax
    *(bytes<0>*)<sym> = 0x34095cd0f2d2edf4;

    // 0x142ba1707: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v4186;

    // 0x142ba171a: cmp r13, rax
    *(bytes<0>*)<sym> = 0x5d23ebf4c53efb5c;

    // 0x142ba1720: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v4218;

    // 0x142ba1733: mov qword ptr [rcx + rbx], rax
    *(uint8_t*)0x600000000407 = t559;
    *(uint8_t*)0x600000000406 = t560;
    *(uint8_t*)0x600000000405 = t561;
    *(uint8_t*)0x600000000404 = t562;
    *(uint8_t*)0x600000000403 = t563;
    *(uint8_t*)0x600000000402 = t564;
    *(uint8_t*)0x600000000401 = t565;
    *(uint64_t*)0x600000000400 = v4231;

    // 0x142ba1743: cmp r13, rax
    *(bytes<0>*)<sym> = 0x5d23ebf4c53efb5b;

    // 0x142ba174c: mov qword ptr [rbp - 0x188], rcx
    *(uint64_t*)0x7fff001feca8 = v4267;

    // 0x142ba1789: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v4320;

    // 0x142ba17aa: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4359;

    // 0x142ba17dc: mov qword ptr [rbp - 0x130], rcx
    *(uint64_t*)0x7fff001fed00 = v4430;

    // 0x142ba17f2: cmp dx, 4
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ba17f9: cmp dx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ba1809: cmp cx, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ba1878: mov qword ptr [rbp - 0x228], r12
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x7f;
    *(uint8_t*)0x7fff001fec0c = 0xff;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x1f;
    *(uint8_t*)0x7fff001fec09 = 0xee;
    *(uint64_t*)0x7fff001fec08 = v2673;

    // 0x142ba18a8: cmp r12, rax
    *(bytes<0>*)<sym> = 0xa0d7f5c1c6f07551;

    // 0x142ba18ae: mov qword ptr [rbp - 0x1a8], rdx
    *(uint64_t*)0x7fff001fec88 = v4744;

    // 0x142ba18ba: mov dword ptr [rbp - 0x168], ecx
    *(uint32_t*)0x7fff001fecc8 = 0x0;

    // 0x142ba18cd: mov qword ptr [rbp - 0x68], r11
    *(uint64_t*)0x7fff001fedc8 = v4602;

    // 0x142ba18f3: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v4698;

    // 0x142ba1908: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xb24ceeecaae315f4;

    // 0x142ba190e: mov qword ptr [rbp - 0x1a0], rdx
    *(uint64_t*)0x7fff001fec90 = v4874;

    // 0x142ba191b: mov dword ptr [rbp - 0x16c], ecx
    *(uint32_t*)0x7fff001fecc4 = 0x0;

    // 0x142ba1961: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xf96e0b523406c838;

    // 0x142ba1967: mov qword ptr [rbp - 0x198], rcx
    *(uint64_t*)0x7fff001fec98 = v4982;

    // 0x142ba1976: mov dword ptr [rbp - 0x164], eax
    *(uint32_t*)0x7fff001feccc = 0x0;

    // 0x142ba197e: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v5006;

    // 0x142ba19c4: mov qword ptr [rbp - 0x128], rdi
    *(uint64_t*)0x7fff001fed08 = v5090;

    // 0x142ba19e2: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v5139;

    // 0x142ba1a1a: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v5190;

    // 0x142ba1a31: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v5221;

    // 0x142ba1a4e: mov edi, r9d
    *(bytes<0>*)<sym> = t566;

    // 0x142ba1a57: and edi, r15d
    *(bytes<0>*)<sym> = t567;

    // 0x142ba1a69: lea esi, [rdx + r9]
    *(bytes<0>*)<sym> = t568;

    // 0x142ba1a6d: and esi, r15d
    *(bytes<0>*)<sym> = t569;

    // 0x142ba1a70: lea ebx, [r9 + rdx]
    *(bytes<0>*)<sym> = t570;

    // 0x142ba1a74: add ebx, 8
    *(bytes<0>*)<sym> = t571;

    // 0x142ba1a77: and ebx, r15d
    *(bytes<0>*)<sym> = t572;

    // 0x142ba1a81: mov r8d, eax
    *(bytes<0>*)<sym> = t573;

    // 0x142ba1a84: and r8d, r15d
    *(bytes<0>*)<sym> = t574;

    // 0x142ba1a90: cmp edi, esi
    *(bytes<0>*)<sym> = t575;

    // 0x142ba1a95: add r12d, ecx
    *(bytes<0>*)<sym> = t576;

    // 0x142ba1a98: lea edi, [r12 + rax]
    *(bytes<0>*)<sym> = t577;

    // 0x142ba1a9c: and edi, r15d
    *(bytes<0>*)<sym> = t578;

    // 0x142ba1a9f: cmp ebx, esi
    *(bytes<0>*)<sym> = t579;

    // 0x142ba1aa1: adc eax, r12d
    *(bytes<0>*)<sym> = t580;

    // 0x142ba1aad: and esi, r15d
    *(bytes<0>*)<sym> = t581;

    // 0x142ba1ab8: cmp esi, edi
    *(bytes<0>*)<sym> = t582;

    // 0x142ba1ac1: mov qword ptr [r14 + rax], r10
    *(uint8_t*)0x60000000040f = 0x0;
    *(uint8_t*)0x60000000040e = 0x0;
    *(uint8_t*)0x60000000040d = 0x7f;
    *(uint8_t*)0x60000000040c = 0xff;
    *(uint8_t*)0x60000000040b = 0x0;
    *(uint8_t*)0x60000000040a = 0x1f;
    *(uint8_t*)0x600000000409 = 0xf0;
    *(uint64_t*)0x600000000408 = v5256;

    // 0x142ba1ac5: cmp r8d, edi
    *(bytes<0>*)<sym> = t583;

    // 0x142ba1acb: test r12d, 0x1fffffff
    *(bytes<0>*)<sym> = t584;

    // 0x142ba1add: movzx eax, cl
    *(bytes<0>*)<sym> = t585;
    *(bytes<0>*)<sym> = t586;

    // 0x142ba1b71: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v5653;

    // 0x142ba1bbb: mov qword ptr [rbp - 0xd8], rsi
    *(uint64_t*)0x7fff001fed58 = v5736;

    // 0x142ba1bc5: mov qword ptr [rbp - 0xd0], r10
    *(uint64_t*)0x7fff001fed60 = v5749;

    // 0x142ba1bd3: mov qword ptr [rbp - 0x218], rcx
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x7f;
    *(uint8_t*)0x7fff001fec1c = 0xff;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x1f;
    *(uint8_t*)0x7fff001fec19 = 0xeb;
    *(uint64_t*)0x7fff001fec18 = v5772;

    // 0x142ba1c88: mov qword ptr [rbp - 0x128], rcx
    *(uint64_t*)0x7fff001fed08 = v5980;

    // 0x142ba1d4d: mov qword ptr [rbp - 0x210], r9
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x1;
    *(uint8_t*)0x7fff001fec23 = 0x40;
    *(uint8_t*)0x7fff001fec22 = 0x22;
    *(uint8_t*)0x7fff001fec21 = 0x94;
    *(uint64_t*)0x7fff001fec20 = v6191;

    // 0x142ba1e07: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v6408;

    // 0x142ba1e0f: mov qword ptr [rbp - 0x200], r14
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v6423;

    // 0x142ba1e1a: mov qword ptr [rbp - 0x208], rbx
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v6438;

    // 0x142ba1e24: mov qword ptr [rbp - 0x220], r8
    *(uint8_t*)0x7fff001fec17 = 0x7a;
    *(uint8_t*)0x7fff001fec16 = 0x75;
    *(uint8_t*)0x7fff001fec15 = 0x17;
    *(uint8_t*)0x7fff001fec14 = 0x30;
    *(uint8_t*)0x7fff001fec13 = 0xf0;
    *(uint8_t*)0x7fff001fec12 = 0xfe;
    *(uint8_t*)0x7fff001fec11 = 0x7e;
    *(uint64_t*)0x7fff001fec10 = v6453;

    // 0x142ba1e7b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x792323e471cbb26e;

    // 0x142ba1eae: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v6616;

    // 0x142ba1f7a: mov qword ptr [rbp - 0x120], r13
    *(uint64_t*)0x7fff001fed10 = v5160;

    // 0x142ba1f8b: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v6876;

    // 0x142ba208a: mov qword ptr [rbp - 0x180], r10
    *(uint64_t*)0x7fff001fecb0 = v7179;

    // 0x142ba20aa: mov dword ptr [rbp - 0xc8], ecx
    *(uint32_t*)0x7fff001fed68 = t587;

    // 0x142ba20ef: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t588;
    *(uint8_t*)0x7fff001fed76 = t589;
    *(uint8_t*)0x7fff001fed75 = t590;
    *(uint8_t*)0x7fff001fed74 = t591;
    *(uint8_t*)0x7fff001fed73 = t592;
    *(uint8_t*)0x7fff001fed72 = t593;
    *(uint8_t*)0x7fff001fed71 = t594;
    *(uint64_t*)0x7fff001fed70 = v7300;

    // 0x142ba213f: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v7404;

    // 0x142ba2178: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v7474;

    // 0x142ba21fc: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v7629;

    // 0x142ba2213: cmp rdx, rcx
    *(bytes<0>*)<sym> = t595;

    // 0x142ba2219: mov qword ptr [rbp - 0x1f8], rax
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v7670;

    // 0x142ba2259: cmp r14, rcx
    *(bytes<0>*)<sym> = t596;

    // 0x142ba2260: mov byte ptr [rbp - 1], r10b
    *(uint8_t*)0x7fff001fee2f = t597;
    *(uint8_t*)0x7fff001fee2f = t597;

    // 0x142ba2290: mov r12d, eax
    *(bytes<0>*)<sym> = t598;

    // 0x142ba22a8: cmp r14, rcx
    *(bytes<0>*)<sym> = t599;

    // 0x142ba22bd: mov r14d, eax
    *(bytes<0>*)<sym> = t600;

    // 0x142ba22c0: mov dword ptr [rbp - 0x160], eax
    *(uint32_t*)0x7fff001fecd0 = t600;

    // 0x142ba22f2: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t601;
    *(uint8_t*)0x7fff001fed66 = t602;
    *(uint8_t*)0x7fff001fed65 = t603;
    *(uint8_t*)0x7fff001fed64 = t604;
    *(uint8_t*)0x7fff001fed63 = t605;
    *(uint8_t*)0x7fff001fed62 = t606;
    *(uint8_t*)0x7fff001fed61 = t607;
    *(uint64_t*)0x7fff001fed60 = v7916;

    // 0x142ba2339: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v8022;

    // 0x142ba2344: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v8044;

    // 0x142ba2391: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v8108;

    // 0x142ba23cc: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v7853;

    // 0x142ba2452: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v8406;

    // 0x142ba24a9: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t608;
    *(uint8_t*)0x7fff001fee06 = t609;
    *(uint8_t*)0x7fff001fee05 = t610;
    *(uint8_t*)0x7fff001fee04 = t611;
    *(uint8_t*)0x7fff001fee03 = t612;
    *(uint8_t*)0x7fff001fee02 = t613;
    *(uint8_t*)0x7fff001fee01 = t614;
    *(uint64_t*)0x7fff001fee00 = v8481;

    // 0x142ba250f: mov qword ptr [rbp - 0x108], r8
    *(uint64_t*)0x7fff001fed28 = v8664;

    // 0x142ba2521: cmp qword ptr [rbp - 0xc0], 0
    *(bytes<0>*)<sym> = v7300;

    // 0x142ba252d: mov ecx, dword ptr [rbp - 0xc8]
    *(bytes<0>*)<sym> = t587;

    // 0x142ba2533: and ecx, esi
    *(bytes<0>*)<sym> = t615;

    // 0x142ba2559: or eax, esi
    *(bytes<0>*)<sym> = t616;

    // 0x142ba255e: and esi, eax
    *(bytes<0>*)<sym> = t617;

    // 0x142ba2563: mov qword ptr [rbp - 0xf8], r8
    *(uint64_t*)0x7fff001fed38 = v8692;

    // 0x142ba256d: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t618;
    *(uint8_t*)0x7fff001fed26 = t619;
    *(uint8_t*)0x7fff001fed25 = t620;
    *(uint8_t*)0x7fff001fed24 = t621;
    *(uint8_t*)0x7fff001fed23 = t622;
    *(uint8_t*)0x7fff001fed22 = t623;
    *(uint8_t*)0x7fff001fed21 = t624;
    *(uint64_t*)0x7fff001fed20 = v8784;

    // 0x142ba2594: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t625;
    *(uint8_t*)0x7fff001fed36 = t626;
    *(uint8_t*)0x7fff001fed35 = t627;
    *(uint8_t*)0x7fff001fed34 = t628;
    *(uint8_t*)0x7fff001fed33 = t629;
    *(uint8_t*)0x7fff001fed32 = t630;
    *(uint8_t*)0x7fff001fed31 = t631;
    *(uint64_t*)0x7fff001fed30 = v8818;

    // 0x142ba25d9: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t632;
    *(uint8_t*)0x7fff001fed6e = t633;
    *(uint8_t*)0x7fff001fed6d = t634;
    *(uint8_t*)0x7fff001fed6c = t635;
    *(uint8_t*)0x7fff001fed6b = t636;
    *(uint8_t*)0x7fff001fed6a = t637;
    *(uint8_t*)0x7fff001fed69 = t638;
    *(uint64_t*)0x7fff001fed68 = v8877;

    // 0x142ba25f9: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t639;
    *(uint8_t*)0x7fff001fed76 = t640;
    *(uint8_t*)0x7fff001fed75 = t641;
    *(uint8_t*)0x7fff001fed74 = t642;
    *(uint8_t*)0x7fff001fed73 = t643;
    *(uint8_t*)0x7fff001fed72 = t644;
    *(uint8_t*)0x7fff001fed71 = t645;
    *(uint64_t*)0x7fff001fed70 = v8908;

    // 0x142ba2615: mov qword ptr [rbp - 0x1f0], rax
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x7f;
    *(uint8_t*)0x7fff001fec44 = 0xff;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x1f;
    *(uint8_t*)0x7fff001fec41 = 0xf0;
    *(uint64_t*)0x7fff001fec40 = v8937;

    // 0x142ba2655: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ba2665: cmp edi, r10d
    *(bytes<0>*)<sym> = 0xe0000001;

    // 0x142ba26a0: test r15d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ba26b4: cmp r15d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ba26be: cmp r14d, r15d
    *(bytes<0>*)<sym> = 0xfff80001;

    // 0x142ba26ce: test r14d, 0x1ff80001
    *(bytes<0>*)<sym> = 0x1ff80001;

    // 0x142ba271c: cmp r10d, eax
    *(bytes<0>*)<sym> = 0xfff80001;

    // 0x142ba2722: test ebx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x7ffff;

    // 0x142ba2730: cmp eax, esi
    *(bytes<0>*)<sym> = 0x7ffff;

    // 0x142ba2769: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t646;
    *(uint8_t*)0x7fff001fed7e = t647;
    *(uint8_t*)0x7fff001fed7d = t648;
    *(uint8_t*)0x7fff001fed7c = t649;
    *(uint8_t*)0x7fff001fed7b = t650;
    *(uint8_t*)0x7fff001fed7a = t651;
    *(uint8_t*)0x7fff001fed79 = t652;
    *(uint64_t*)0x7fff001fed78 = v9437;

    // 0x142ba282e: mov qword ptr [rbp - 0xe8], r11
    *(uint64_t*)0x7fff001fed48 = v9691;

    // 0x142ba287a: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t653;
    *(uint8_t*)0x7fff001fed56 = t654;
    *(uint8_t*)0x7fff001fed55 = t655;
    *(uint8_t*)0x7fff001fed54 = t656;
    *(uint8_t*)0x7fff001fed53 = t657;
    *(uint8_t*)0x7fff001fed52 = t658;
    *(uint8_t*)0x7fff001fed51 = t659;
    *(uint64_t*)0x7fff001fed50 = v9785;

    // 0x142ba28a9: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t660;
    *(uint8_t*)0x7fff001fed5e = t661;
    *(uint8_t*)0x7fff001fed5d = t662;
    *(uint8_t*)0x7fff001fed5c = t663;
    *(uint8_t*)0x7fff001fed5b = t664;
    *(uint8_t*)0x7fff001fed5a = t665;
    *(uint8_t*)0x7fff001fed59 = t666;
    *(uint64_t*)0x7fff001fed58 = v9847;

    // 0x142ba28c2: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t667;
    *(uint8_t*)0x7fff001fedfe = t668;
    *(uint8_t*)0x7fff001fedfd = t669;
    *(uint8_t*)0x7fff001fedfc = t670;
    *(uint8_t*)0x7fff001fedfb = t671;
    *(uint8_t*)0x7fff001fedfa = t672;
    *(uint8_t*)0x7fff001fedf9 = t673;
    *(uint64_t*)0x7fff001fedf8 = v9868;

    // 0x142ba28cb: mov r11d, eax
    *(bytes<0>*)<sym> = t674;

    // 0x142ba28ce: and r11d, ecx
    *(bytes<0>*)<sym> = t675;

    // 0x142ba28d6: mov ecx, eax
    *(bytes<0>*)<sym> = t674;

    // 0x142ba28d8: and ecx, edx
    *(bytes<0>*)<sym> = t676;

    // 0x142ba28e7: cmp ecx, 4
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ba28f4: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ba290c: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ba292d: mov qword ptr [rbp - 0x130], rdi
    *(uint64_t*)0x7fff001fed00 = v10009;

    // 0x142ba29a6: mov qword ptr [rbp - 0x1e8], r10
    *(uint8_t*)0x7fff001fec4f = 0x8f;
    *(uint8_t*)0x7fff001fec4e = 0xd6;
    *(uint8_t*)0x7fff001fec4d = 0xce;
    *(uint8_t*)0x7fff001fec4c = 0xe7;
    *(uint8_t*)0x7fff001fec4b = 0xf8;
    *(uint8_t*)0x7fff001fec4a = 0x98;
    *(uint8_t*)0x7fff001fec49 = 0xbd;
    *(uint64_t*)0x7fff001fec48 = v10145;

    // 0x142ba29b5: imul eax, ebx
    *(bytes<0>*)<sym> = t677;

    // 0x142ba29b8: mov dword ptr [rbp - 0xa8], eax
    *(uint8_t*)0x7fff001fed8b = t678;
    *(uint8_t*)0x7fff001fed8a = t679;
    *(uint8_t*)0x7fff001fed89 = t680;
    *(uint32_t*)0x7fff001fed88 = v10193;

    // 0x142ba29be: shr r11d, 0xe
    *(bytes<0>*)<sym> = t681;

    // 0x142ba29c5: imul r14d, r11d
    *(bytes<0>*)<sym> = t682;

    // 0x142ba29cf: shl r12d, 0xe
    *(bytes<0>*)<sym> = t683;

    // 0x142ba29d3: add r12d, eax
    *(bytes<0>*)<sym> = t684;

    // 0x142ba29e0: imul edi, ebx
    *(bytes<0>*)<sym> = t685;

    // 0x142ba29e8: shl r13d, 0xe
    *(bytes<0>*)<sym> = t686;

    // 0x142ba29ec: add r13d, r12d
    *(bytes<0>*)<sym> = t687;

    // 0x142ba29f4: and r12d, ecx
    *(bytes<0>*)<sym> = t688;

    // 0x142ba29fa: and r8d, ecx
    *(bytes<0>*)<sym> = t689;

    // 0x142ba2a05: and ecx, ebx
    *(bytes<0>*)<sym> = t690;

    // 0x142ba2a07: shl ecx, 2
    *(bytes<0>*)<sym> = t691;

    // 0x142ba2a0a: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t692;
    *(uint8_t*)0x7fff001fed86 = t693;
    *(uint8_t*)0x7fff001fed85 = t694;
    *(uint8_t*)0x7fff001fed84 = t695;
    *(uint8_t*)0x7fff001fed83 = t696;
    *(uint8_t*)0x7fff001fed82 = t697;
    *(uint8_t*)0x7fff001fed81 = t698;
    *(uint64_t*)0x7fff001fed80 = v10311;

    // 0x142ba2a16: and r13d, ecx
    *(bytes<0>*)<sym> = t699;

    // 0x142ba2a1c: shr ecx, 0x1a
    *(bytes<0>*)<sym> = t700;

    // 0x142ba2a1f: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t701;
    *(uint8_t*)0x7fff001fedee = t702;
    *(uint8_t*)0x7fff001feded = t703;
    *(uint8_t*)0x7fff001fedec = t704;
    *(uint8_t*)0x7fff001fedeb = t705;
    *(uint8_t*)0x7fff001fedea = t706;
    *(uint8_t*)0x7fff001fede9 = t707;
    *(uint64_t*)0x7fff001fede8 = v10342;

    // 0x142ba2a26: mov dword ptr [rbp - 0x150], r11d
    *(uint32_t*)0x7fff001fece0 = 0x2262;

    // 0x142ba2a30: mov dword ptr [rbp - 0x158], r15d
    *(uint8_t*)0x7fff001fecdb = t708;
    *(uint8_t*)0x7fff001fecda = t709;
    *(uint8_t*)0x7fff001fecd9 = t710;
    *(uint8_t*)0x7fff001fecd8 = t711;
    *(uint32_t*)0x7fff001fecd8 = v10205;

    // 0x142ba2a37: imul r9d, r15d
    *(bytes<0>*)<sym> = t712;

    // 0x142ba2a50: imul esi, eax
    *(bytes<0>*)<sym> = t713;

    // 0x142ba2a55: mov dword ptr [rbp - 0x154], eax
    *(uint8_t*)0x7fff001fecdf = t714;
    *(uint8_t*)0x7fff001fecde = t715;
    *(uint8_t*)0x7fff001fecdd = t716;
    *(uint8_t*)0x7fff001fecdc = t717;
    *(uint32_t*)0x7fff001fecdc = v9901;

    // 0x142ba2a5b: mov dword ptr [rbp - 0x30], esi
    *(uint8_t*)0x7fff001fee03 = t718;
    *(uint8_t*)0x7fff001fee02 = t719;
    *(uint8_t*)0x7fff001fee01 = t720;
    *(uint32_t*)0x7fff001fee00 = v10417;

    // 0x142ba2a5e: add r9d, esi
    *(bytes<0>*)<sym> = t721;

    // 0x142ba2a69: and edx, r10d
    *(bytes<0>*)<sym> = t722;

    // 0x142ba2a71: and r10d, eax
    *(bytes<0>*)<sym> = t723;

    // 0x142ba2a79: imul esi, r10d
    *(bytes<0>*)<sym> = t724;

    // 0x142ba2a7d: mov dword ptr [rbp - 0x40], esi
    *(uint8_t*)0x7fff001fedf3 = t725;
    *(uint8_t*)0x7fff001fedf2 = t726;
    *(uint8_t*)0x7fff001fedf1 = t727;
    *(uint32_t*)0x7fff001fedf0 = v10478;

    // 0x142ba2a80: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t728;
    *(uint8_t*)0x7fff001fede6 = t729;
    *(uint8_t*)0x7fff001fede5 = t730;
    *(uint8_t*)0x7fff001fede4 = t731;
    *(uint8_t*)0x7fff001fede3 = t732;
    *(uint8_t*)0x7fff001fede2 = t733;
    *(uint8_t*)0x7fff001fede1 = t734;
    *(uint64_t*)0x7fff001fede0 = v10467;

    // 0x142ba2a84: shr edi, 0xe
    *(bytes<0>*)<sym> = t735;

    // 0x142ba2a87: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t736;
    *(uint8_t*)0x7fff001fedb6 = t737;
    *(uint8_t*)0x7fff001fedb5 = t738;
    *(uint8_t*)0x7fff001fedb4 = t739;
    *(uint8_t*)0x7fff001fedb3 = t740;
    *(uint8_t*)0x7fff001fedb2 = t741;
    *(uint8_t*)0x7fff001fedb1 = t742;
    *(uint64_t*)0x7fff001fedb0 = v10502;

    // 0x142ba2a8e: imul esi, ecx
    *(bytes<0>*)<sym> = t743;

    // 0x142ba2a91: mov dword ptr [rbp - 0x58], esi
    *(uint8_t*)0x7fff001feddb = t744;
    *(uint8_t*)0x7fff001fedda = t745;
    *(uint8_t*)0x7fff001fedd9 = t746;
    *(uint32_t*)0x7fff001fedd8 = v10522;

    // 0x142ba2a94: shl esi, 0xe
    *(bytes<0>*)<sym> = t747;

    // 0x142ba2a97: shr r14d, 0xe
    *(bytes<0>*)<sym> = t748;

    // 0x142ba2a9b: imul r11d, r10d
    *(bytes<0>*)<sym> = t749;

    // 0x142ba2a9f: mov dword ptr [rbp - 0x15c], r11d
    *(uint8_t*)0x7fff001fecd7 = t750;
    *(uint8_t*)0x7fff001fecd6 = t751;
    *(uint8_t*)0x7fff001fecd5 = t752;
    *(uint8_t*)0x7fff001fecd4 = t753;
    *(uint32_t*)0x7fff001fecd4 = v10550;

    // 0x142ba2aa9: shl edi, 0xe
    *(bytes<0>*)<sym> = t754;

    // 0x142ba2aac: mov qword ptr [rbp - 0x1d8], rdi
    *(uint8_t*)0x7fff001fec5f = t755;
    *(uint8_t*)0x7fff001fec5e = t756;
    *(uint8_t*)0x7fff001fec5d = t757;
    *(uint8_t*)0x7fff001fec5c = t758;
    *(uint8_t*)0x7fff001fec5b = t759;
    *(uint8_t*)0x7fff001fec5a = t760;
    *(uint8_t*)0x7fff001fec59 = t761;
    *(uint64_t*)0x7fff001fec58 = v10565;

    // 0x142ba2abc: imul ecx, ebx
    *(bytes<0>*)<sym> = t762;

    // 0x142ba2abf: mov dword ptr [rbp - 0x88], ecx
    *(uint8_t*)0x7fff001fedab = t763;
    *(uint8_t*)0x7fff001fedaa = t764;
    *(uint8_t*)0x7fff001feda9 = t765;
    *(uint32_t*)0x7fff001feda8 = v10599;

    // 0x142ba2ac5: shl ecx, 0xe
    *(bytes<0>*)<sym> = t766;

    // 0x142ba2acb: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = t767;
    *(uint8_t*)0x7fff001fec66 = t768;
    *(uint8_t*)0x7fff001fec65 = t769;
    *(uint8_t*)0x7fff001fec64 = t770;
    *(uint8_t*)0x7fff001fec63 = t771;
    *(uint8_t*)0x7fff001fec62 = t772;
    *(uint8_t*)0x7fff001fec61 = t773;
    *(uint64_t*)0x7fff001fec60 = v10612;

    // 0x142ba2ad2: shr edx, 0xe
    *(bytes<0>*)<sym> = t774;

    // 0x142ba2ad5: imul eax, edx
    *(bytes<0>*)<sym> = t775;

    // 0x142ba2ad8: mov dword ptr [rbp - 0x144], eax
    *(uint8_t*)0x7fff001fecef = t776;
    *(uint8_t*)0x7fff001fecee = t777;
    *(uint8_t*)0x7fff001feced = t778;
    *(uint8_t*)0x7fff001fecec = t779;
    *(uint32_t*)0x7fff001fecec = v10640;

    // 0x142ba2ae2: shl edx, 0xe
    *(bytes<0>*)<sym> = t780;

    // 0x142ba2ae7: cmp dword ptr [rbp - 0xa8], r12d
    *(bytes<0>*)<sym> = t781;

    // 0x142ba2af1: mov dword ptr [rbp - 0x14c], eax
    *(uint8_t*)0x7fff001fece4 = t782;
    *(uint32_t*)0x7fff001fece4 = t783;

    // 0x142ba2af9: cmp r12d, r8d
    *(bytes<0>*)<sym> = t784;

    // 0x142ba2aff: mov r10d, ebx
    *(bytes<0>*)<sym> = t785;

    // 0x142ba2b02: mov dword ptr [rbp - 0x148], ebx
    *(uint8_t*)0x7fff001fece8 = t786;
    *(uint32_t*)0x7fff001fece8 = t785;

    // 0x142ba2b08: add edx, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t787;

    // 0x142ba2b0f: lea ebx, [rdx + r8]
    *(bytes<0>*)<sym> = t788;

    // 0x142ba2b13: lea r8d, [r14 + rdi]
    *(bytes<0>*)<sym> = t789;

    // 0x142ba2b17: add r8d, ebx
    *(bytes<0>*)<sym> = t790;

    // 0x142ba2b1a: add r9d, esi
    *(bytes<0>*)<sym> = t791;

    // 0x142ba2b1d: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = t792;
    *(uint8_t*)0x7fff001fed8e = t793;
    *(uint8_t*)0x7fff001fed8d = t794;
    *(uint8_t*)0x7fff001fed8c = t795;
    *(uint8_t*)0x7fff001fed8b = t796;
    *(uint8_t*)0x7fff001fed8a = t797;
    *(uint8_t*)0x7fff001fed89 = t798;
    *(uint64_t*)0x7fff001fed88 = v10742;

    // 0x142ba2b24: add r8d, r9d
    *(bytes<0>*)<sym> = t799;

    // 0x142ba2b27: add r8d, r11d
    *(bytes<0>*)<sym> = t800;

    // 0x142ba2b2a: add r8d, eax
    *(bytes<0>*)<sym> = t801;

    // 0x142ba2b2d: add r8d, r10d
    *(bytes<0>*)<sym> = t802;

    // 0x142ba2b35: and ebx, r8d
    *(bytes<0>*)<sym> = t803;

    // 0x142ba2b40: and r8d, edi
    *(bytes<0>*)<sym> = t804;

    // 0x142ba2b4a: lea r12d, [r9 + r13*4]
    *(bytes<0>*)<sym> = t805;

    // 0x142ba2b56: and edi, r13d
    *(bytes<0>*)<sym> = t806;

    // 0x142ba2b59: mov dword ptr [rbp - 0x140], edi
    *(uint8_t*)0x7fff001fecf3 = t807;
    *(uint8_t*)0x7fff001fecf2 = t808;
    *(uint8_t*)0x7fff001fecf1 = t809;
    *(uint32_t*)0x7fff001fecf0 = v10828;

    // 0x142ba2b5f: and eax, r13d
    *(bytes<0>*)<sym> = t810;

    // 0x142ba2b65: mov dword ptr [rbp - 0x13c], eax
    *(uint8_t*)0x7fff001fecf7 = t811;
    *(uint8_t*)0x7fff001fecf6 = t812;
    *(uint8_t*)0x7fff001fecf5 = t813;
    *(uint8_t*)0x7fff001fecf4 = t814;
    *(uint32_t*)0x7fff001fecf4 = v10843;

    // 0x142ba2b70: shl ebx, 2
    *(bytes<0>*)<sym> = t815;

    // 0x142ba2b76: lea ebx, [rbx + r8*4]
    *(bytes<0>*)<sym> = t816;

    // 0x142ba2b7e: or edi, ebx
    *(bytes<0>*)<sym> = t817;

    // 0x142ba2b80: cmp r12d, r9d
    *(bytes<0>*)<sym> = t818;

    // 0x142ba2b83: adc edi, 0
    *(bytes<0>*)<sym> = t819;

    // 0x142ba2b89: shl edi, 0x1c
    *(bytes<0>*)<sym> = t820;

    // 0x142ba2b8c: or edi, r12d
    *(bytes<0>*)<sym> = t821;

    // 0x142ba2b95: and r11d, edi
    *(bytes<0>*)<sym> = t822;

    // 0x142ba2b98: add edi, dword ptr [rbp - 0x118]
    *(bytes<0>*)<sym> = t823;

    // 0x142ba2b9e: and r8d, eax
    *(bytes<0>*)<sym> = t824;

    // 0x142ba2ba7: and edi, r12d
    *(bytes<0>*)<sym> = t825;

    // 0x142ba2baa: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t826;
    *(uint8_t*)0x7fff001fedee = t827;
    *(uint8_t*)0x7fff001feded = t828;
    *(uint8_t*)0x7fff001fedec = t829;
    *(uint8_t*)0x7fff001fedeb = t830;
    *(uint8_t*)0x7fff001fedea = t831;
    *(uint8_t*)0x7fff001fede9 = t832;
    *(uint64_t*)0x7fff001fede8 = v10950;

    // 0x142ba2bb0: cmp r11d, edi
    *(bytes<0>*)<sym> = t833;

    // 0x142ba2bb6: mov dword ptr [rbp - 0x118], eax
    *(uint32_t*)0x7fff001fed18 = t834;

    // 0x142ba2bc3: add r11d, eax
    *(bytes<0>*)<sym> = t835;

    // 0x142ba2bc6: mov qword ptr [rbp - 0x138], r11
    *(uint8_t*)0x7fff001fecff = t836;
    *(uint8_t*)0x7fff001fecfe = t837;
    *(uint8_t*)0x7fff001fecfd = t838;
    *(uint8_t*)0x7fff001fecfc = t839;
    *(uint8_t*)0x7fff001fecfb = t840;
    *(uint8_t*)0x7fff001fecfa = t841;
    *(uint8_t*)0x7fff001fecf9 = t842;
    *(uint64_t*)0x7fff001fecf8 = v10995;

    // 0x142ba2bd0: shr eax, 1
    *(bytes<0>*)<sym> = t843;

    // 0x142ba2bd2: mov dword ptr [rbp - 0xb0], eax
    *(uint8_t*)0x7fff001fed83 = t844;
    *(uint8_t*)0x7fff001fed82 = t845;
    *(uint8_t*)0x7fff001fed81 = t846;
    *(uint32_t*)0x7fff001fed80 = v11016;

    // 0x142ba2bdb: shr r11d, 0x1a
    *(bytes<0>*)<sym> = t847;

    // 0x142ba2be1: cmp ebx, r8d
    *(bytes<0>*)<sym> = t848;

    // 0x142ba2be7: cmp ebx, r13d
    *(bytes<0>*)<sym> = t849;

    // 0x142ba2bea: adc eax, r11d
    *(bytes<0>*)<sym> = t850;

    // 0x142ba2bed: mov qword ptr [rbp - 0x1e0], rax
    *(uint8_t*)0x7fff001fec57 = t851;
    *(uint8_t*)0x7fff001fec56 = t852;
    *(uint8_t*)0x7fff001fec55 = t853;
    *(uint8_t*)0x7fff001fec54 = t854;
    *(uint8_t*)0x7fff001fec53 = t855;
    *(uint8_t*)0x7fff001fec52 = t856;
    *(uint8_t*)0x7fff001fec51 = t857;
    *(uint64_t*)0x7fff001fec50 = v11067;

    // 0x142ba2bfc: imul r8d, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t858;

    // 0x142ba2c05: imul eax, r15d
    *(bytes<0>*)<sym> = t859;

    // 0x142ba2c09: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t860;
    *(uint8_t*)0x7fff001fede6 = t861;
    *(uint8_t*)0x7fff001fede5 = t862;
    *(uint8_t*)0x7fff001fede4 = t863;
    *(uint8_t*)0x7fff001fede3 = t864;
    *(uint8_t*)0x7fff001fede2 = t865;
    *(uint8_t*)0x7fff001fede1 = t866;
    *(uint64_t*)0x7fff001fede0 = v11103;

    // 0x142ba2c0d: imul ecx, dword ptr [rbp - 0x150]
    *(bytes<0>*)<sym> = t867;

    // 0x142ba2c14: mov dword ptr [rbp - 8], ecx
    *(uint8_t*)0x7fff001fee2b = t868;
    *(uint8_t*)0x7fff001fee2a = t869;
    *(uint8_t*)0x7fff001fee29 = t870;
    *(uint32_t*)0x7fff001fee28 = v11118;

    // 0x142ba2c1a: imul eax, dword ptr [rbp - 0x158]
    *(bytes<0>*)<sym> = t871;

    // 0x142ba2c21: mov dword ptr [rbp - 0x20], eax
    *(uint8_t*)0x7fff001fee13 = t872;
    *(uint8_t*)0x7fff001fee12 = t873;
    *(uint8_t*)0x7fff001fee11 = t874;
    *(uint32_t*)0x7fff001fee10 = v11132;

    // 0x142ba2c2f: imul r15d, dword ptr [rbp - 0x154]
    *(bytes<0>*)<sym> = t875;

    // 0x142ba2c37: shr dword ptr [rbp - 0x58], 0xe
    *(uint8_t*)0x7fff001feddb = t876;
    *(uint8_t*)0x7fff001fedda = t877;
    *(uint8_t*)0x7fff001fedd9 = t878;
    *(uint32_t*)0x7fff001fedd8 = t879;

    // 0x142ba2c42: shr r9d, 0xe
    *(bytes<0>*)<sym> = t880;

    // 0x142ba2c4c: shr ecx, 0xe
    *(bytes<0>*)<sym> = t881;

    // 0x142ba2c4f: shr dword ptr [rbp - 0x88], 0xe
    *(uint8_t*)0x7fff001fedab = t882;
    *(uint8_t*)0x7fff001fedaa = t883;
    *(uint8_t*)0x7fff001feda9 = t884;
    *(uint32_t*)0x7fff001feda8 = t885;

    // 0x142ba2c56: add esi, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t886;

    // 0x142ba2c61: and r11d, ebx
    *(bytes<0>*)<sym> = t887;

    // 0x142ba2c6c: cmp dword ptr [rbp - 0x40], eax
    *(bytes<0>*)<sym> = t888;

    // 0x142ba2c73: add edx, dword ptr [rbp - 0x1d8]
    *(bytes<0>*)<sym> = t889;

    // 0x142ba2c79: and edx, ebx
    *(bytes<0>*)<sym> = t890;

    // 0x142ba2c7e: cmp eax, edx
    *(bytes<0>*)<sym> = t891;

    // 0x142ba2c8b: add esi, eax
    *(bytes<0>*)<sym> = t892;

    // 0x142ba2c8d: and esi, ebx
    *(bytes<0>*)<sym> = t893;

    // 0x142ba2c92: cmp r11d, esi
    *(bytes<0>*)<sym> = t894;

    // 0x142ba2c99: add r14d, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t895;

    // 0x142ba2c9d: add r14d, dword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = t896;

    // 0x142ba2ca4: add r14d, eax
    *(bytes<0>*)<sym> = t897;

    // 0x142ba2ca7: add r14d, dword ptr [rbp - 0x14c]
    *(bytes<0>*)<sym> = t898;

    // 0x142ba2cae: add r14d, dword ptr [rbp - 0x148]
    *(bytes<0>*)<sym> = t899;

    // 0x142ba2cb5: and r14d, ebx
    *(bytes<0>*)<sym> = t900;

    // 0x142ba2cba: cmp esi, r14d
    *(bytes<0>*)<sym> = t901;

    // 0x142ba2cc2: cmp edx, dword ptr [rbp - 0x13c]
    *(bytes<0>*)<sym> = t902;

    // 0x142ba2cda: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v11401;

    // 0x142ba2cf6: mov qword ptr [r13 + rdx], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x22;
    *(uint8_t*)0x7fff001ff009 = 0x94;
    *(uint64_t*)0x7fff001ff008 = v11418;

    // 0x142ba2cfe: add edx, r8d
    *(bytes<0>*)<sym> = t903;

    // 0x142ba2d01: add edx, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t904;

    // 0x142ba2d07: add esi, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t905;

    // 0x142ba2d0a: add esi, edx
    *(bytes<0>*)<sym> = t906;

    // 0x142ba2d0c: add ecx, r9d
    *(bytes<0>*)<sym> = t907;

    // 0x142ba2d0f: add ecx, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t908;

    // 0x142ba2d12: add ecx, esi
    *(bytes<0>*)<sym> = t909;

    // 0x142ba2d14: add ecx, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = t910;

    // 0x142ba2d1a: cmp r11d, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t911;

    // 0x142ba2d1e: adc edi, ecx
    *(bytes<0>*)<sym> = t912;

    // 0x142ba2d20: add edi, r12d
    *(bytes<0>*)<sym> = t913;

    // 0x142ba2d23: add edi, r10d
    *(bytes<0>*)<sym> = t914;

    // 0x142ba2d26: add edi, ebx
    *(bytes<0>*)<sym> = t915;

    // 0x142ba2d28: add edi, eax
    *(bytes<0>*)<sym> = t916;

    // 0x142ba2d2a: movzx eax, dil
    *(bytes<0>*)<sym> = t917;
    *(bytes<0>*)<sym> = t918;

    // 0x142ba2d35: lea eax, [rcx + rax*4]
    *(bytes<0>*)<sym> = t919;

    // 0x142ba2d3a: shl edx, 0x1b
    *(bytes<0>*)<sym> = t920;

    // 0x142ba2d3d: add edx, dword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t921;

    // 0x142ba2d4a: and edi, esi
    *(bytes<0>*)<sym> = t922;

    // 0x142ba2d53: add edx, r8d
    *(bytes<0>*)<sym> = t923;

    // 0x142ba2d56: and esi, edx
    *(bytes<0>*)<sym> = t924;

    // 0x142ba2d6c: test r8d, 0x1fffffff
    *(bytes<0>*)<sym> = t925;

    // 0x142ba2d76: mov ebx, dword ptr [rbp - 0x118]
    *(bytes<0>*)<sym> = t834;

    // 0x142ba2d7e: cmp edi, esi
    *(bytes<0>*)<sym> = t926;

    // 0x142ba2d8b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v11681;

    // 0x142ba2d96: mov qword ptr [r12 + 8], rdx
    *(uint64_t*)0x7fff001fee48 = v11694;

    // 0x142ba2da2: mov qword ptr [r12 + 0x30], rdx
    *(uint64_t*)0x7fff001fee70 = v11707;

    // 0x142ba2dae: mov qword ptr [r12 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = t927;
    *(uint8_t*)0x7fff001fee8e = t928;
    *(uint8_t*)0x7fff001fee8d = t929;
    *(uint8_t*)0x7fff001fee8c = t930;
    *(uint8_t*)0x7fff001fee8b = t931;
    *(uint8_t*)0x7fff001fee8a = t932;
    *(uint8_t*)0x7fff001fee89 = t933;
    *(uint64_t*)0x7fff001fee88 = v11720;

    // 0x142ba2dba: mov qword ptr [r12 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t934;
    *(uint8_t*)0x7fff001fee96 = t935;
    *(uint8_t*)0x7fff001fee95 = t936;
    *(uint8_t*)0x7fff001fee94 = t937;
    *(uint8_t*)0x7fff001fee93 = t938;
    *(uint8_t*)0x7fff001fee92 = t939;
    *(uint8_t*)0x7fff001fee91 = t940;
    *(uint64_t*)0x7fff001fee90 = v11733;

    // 0x142ba2dc6: mov qword ptr [r12 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t941;
    *(uint8_t*)0x7fff001feece = t942;
    *(uint8_t*)0x7fff001feecd = t943;
    *(uint8_t*)0x7fff001feecc = t944;
    *(uint8_t*)0x7fff001feecb = t945;
    *(uint8_t*)0x7fff001feeca = t946;
    *(uint8_t*)0x7fff001feec9 = t947;
    *(uint64_t*)0x7fff001feec8 = v11746;

    // 0x142ba2dd5: mov qword ptr [r12 + 0xa8], rdx
    *(uint64_t*)0x7fff001feee8 = v11759;

    // 0x142ba2de4: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t948;
    *(uint8_t*)0x7fff001fef2e = t949;
    *(uint8_t*)0x7fff001fef2d = t950;
    *(uint8_t*)0x7fff001fef2c = t951;
    *(uint8_t*)0x7fff001fef2b = t952;
    *(uint8_t*)0x7fff001fef2a = t953;
    *(uint8_t*)0x7fff001fef29 = t954;
    *(uint64_t*)0x7fff001fef28 = v11772;

    // 0x142ba2df3: mov qword ptr [r12 + 0xf0], rdx
    *(uint64_t*)0x7fff001fef30 = v11785;

    // 0x142ba2e02: mov qword ptr [r12 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t955;
    *(uint8_t*)0x7fff001fef3e = t956;
    *(uint8_t*)0x7fff001fef3d = t957;
    *(uint8_t*)0x7fff001fef3c = t958;
    *(uint8_t*)0x7fff001fef3b = t959;
    *(uint8_t*)0x7fff001fef3a = t960;
    *(uint8_t*)0x7fff001fef39 = t961;
    *(uint64_t*)0x7fff001fef38 = v11798;

    // 0x142ba2e11: mov qword ptr [r12 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t962;
    *(uint8_t*)0x7fff001fef46 = t963;
    *(uint8_t*)0x7fff001fef45 = t964;
    *(uint8_t*)0x7fff001fef44 = t965;
    *(uint8_t*)0x7fff001fef43 = t966;
    *(uint8_t*)0x7fff001fef42 = t967;
    *(uint8_t*)0x7fff001fef41 = t968;
    *(uint64_t*)0x7fff001fef40 = v11811;

    // 0x142ba2e30: movzx eax, dl
    *(bytes<0>*)<sym> = t969;
    *(bytes<0>*)<sym> = t970;

    // 0x142ba2e77: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t971;
    *(uint8_t*)0x7fff001fef66 = t972;
    *(uint8_t*)0x7fff001fef65 = t973;
    *(uint8_t*)0x7fff001fef64 = t974;
    *(uint8_t*)0x7fff001fef63 = t975;
    *(uint8_t*)0x7fff001fef62 = t976;
    *(uint8_t*)0x7fff001fef61 = t977;
    *(uint64_t*)0x7fff001fef60 = v11920;

    // 0x142ba2e9d: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t978;
    *(uint8_t*)0x7fff001fef9e = t979;
    *(uint8_t*)0x7fff001fef9d = t980;
    *(uint8_t*)0x7fff001fef9c = t981;
    *(uint8_t*)0x7fff001fef9b = t982;
    *(uint8_t*)0x7fff001fef9a = t983;
    *(uint8_t*)0x7fff001fef99 = t984;
    *(uint64_t*)0x7fff001fef98 = v11949;

    // 0x142ba2ee7: mov eax, dword ptr [rbp - 0x160]
    *(bytes<0>*)<sym> = t600;

    // 0x142ba2f36: mov qword ptr [r12 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v12124;

    // 0x142ba2f3e: mov qword ptr [r12 + 0x160], rax
    *(uint64_t*)0x7fff001fefa0 = v12116;

    // 0x142ba3017: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t985;
    *(uint8_t*)0x7fff001fefb6 = t986;
    *(uint8_t*)0x7fff001fefb5 = t987;
    *(uint8_t*)0x7fff001fefb4 = t988;
    *(uint8_t*)0x7fff001fefb3 = t989;
    *(uint8_t*)0x7fff001fefb2 = t990;
    *(uint8_t*)0x7fff001fefb1 = t991;
    *(uint64_t*)0x7fff001fefb0 = v12361;

    // 0x142ba3068: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v12440;

    // 0x142ba3084: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t992;
    *(uint8_t*)0x7fff001fefe6 = t993;
    *(uint8_t*)0x7fff001fefe5 = t994;
    *(uint8_t*)0x7fff001fefe4 = t995;
    *(uint8_t*)0x7fff001fefe3 = t996;
    *(uint8_t*)0x7fff001fefe2 = t997;
    *(uint8_t*)0x7fff001fefe1 = t998;
    *(uint64_t*)0x7fff001fefe0 = v12469;

    // 0x1403da69c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xa6;
    *(uint64_t*)0x7fff001feff8 = 0x1403da6a0;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint64_t*)0x7fff001fee38 = v12624;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint64_t*)0x7fff001fee60 = v12630;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint8_t*)0x7fff001fee7f = t999;
    *(uint8_t*)0x7fff001fee7e = t1000;
    *(uint8_t*)0x7fff001fee7d = t1001;
    *(uint8_t*)0x7fff001fee7c = t1002;
    *(uint8_t*)0x7fff001fee7b = t1003;
    *(uint8_t*)0x7fff001fee7a = t1004;
    *(uint8_t*)0x7fff001fee79 = t1005;
    *(uint64_t*)0x7fff001fee78 = v12634;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fee87 = t1006;
    *(uint8_t*)0x7fff001fee86 = t1007;
    *(uint8_t*)0x7fff001fee85 = t1008;
    *(uint8_t*)0x7fff001fee84 = t1009;
    *(uint8_t*)0x7fff001fee83 = t1010;
    *(uint8_t*)0x7fff001fee82 = t1011;
    *(uint8_t*)0x7fff001fee81 = t1012;
    *(uint64_t*)0x7fff001fee80 = v12636;

    // 0x14038d2d5: movups xmmword ptr [rsp + 0x58], xmm3
    *(uint128_t*)0x7fff001fee88 = 0x0;

    // 0x14038d2da: movups xmmword ptr [rsp + 0x68], xmm8
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001feebf = t1013;
    *(uint8_t*)0x7fff001feebe = t1014;
    *(uint8_t*)0x7fff001feebd = t1015;
    *(uint8_t*)0x7fff001feebc = t1016;
    *(uint8_t*)0x7fff001feebb = t1017;
    *(uint8_t*)0x7fff001feeba = t1018;
    *(uint8_t*)0x7fff001feeb9 = t1019;
    *(uint64_t*)0x7fff001feeb8 = v12644;

    // 0x14038d2ed: push rax
    *(uint64_t*)0x7fff001fee28 = v12656;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001feec0 = v12910;

    // 0x14038d302: push rax
    *(uint64_t*)0x7fff001fee28 = v12924;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001feed8 = v12958;

    // 0x14038d314: movups xmmword ptr [rsp + 0xb0], xmm7
    *(uint128_t*)0x7fff001feee0 = 0x0;

    // 0x14038d3bb: push rax
    *(uint64_t*)0x7fff001fee20 = v12971;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fee1f = t1020;
    *(uint8_t*)0x7fff001fee1e = t1021;
    *(uint8_t*)0x7fff001fee1d = t1022;
    *(uint8_t*)0x7fff001fee1c = t1023;
    *(uint8_t*)0x7fff001fee1b = t1024;
    *(uint8_t*)0x7fff001fee1a = t1025;
    *(uint8_t*)0x7fff001fee19 = t1026;
    *(uint64_t*)0x7fff001fee18 = v12674;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001feef0 = v13033;

    // 0x14038d321: movups xmmword ptr [rsp + 0xc8], xmm14
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x14038d32a: movups xmmword ptr [rsp + 0xd8], xmm6
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint8_t*)0x7fff001fef10 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fef1f = t1027;
    *(uint8_t*)0x7fff001fef1e = t1028;
    *(uint8_t*)0x7fff001fef1d = t1029;
    *(uint8_t*)0x7fff001fef1c = t1030;
    *(uint8_t*)0x7fff001fef1b = t1031;
    *(uint8_t*)0x7fff001fef1a = t1032;
    *(uint8_t*)0x7fff001fef19 = t1033;
    *(uint64_t*)0x7fff001fef18 = v12654;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x7f;
    *(uint8_t*)0x7fff001fef24 = 0xff;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x1f;
    *(uint8_t*)0x7fff001fef21 = 0xf0;
    *(uint64_t*)0x7fff001fef20 = v13049;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fef2f = t1034;
    *(uint8_t*)0x7fff001fef2e = t1035;
    *(uint8_t*)0x7fff001fef2d = t1036;
    *(uint8_t*)0x7fff001fef2c = t1037;
    *(uint8_t*)0x7fff001fef2b = t1038;
    *(uint8_t*)0x7fff001fef2a = t1039;
    *(uint8_t*)0x7fff001fef29 = t1040;
    *(uint64_t*)0x7fff001fef28 = v12658;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fef37 = t1041;
    *(uint8_t*)0x7fff001fef36 = t1042;
    *(uint8_t*)0x7fff001fef35 = t1043;
    *(uint8_t*)0x7fff001fef34 = t1044;
    *(uint8_t*)0x7fff001fef33 = t1045;
    *(uint8_t*)0x7fff001fef32 = t1046;
    *(uint8_t*)0x7fff001fef31 = t1047;
    *(uint64_t*)0x7fff001fef30 = v12660;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v12662;

    // 0x14038d35a: movups xmmword ptr [rsp + 0x110], xmm11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fef57 = t1048;
    *(uint8_t*)0x7fff001fef56 = t1049;
    *(uint8_t*)0x7fff001fef55 = t1050;
    *(uint8_t*)0x7fff001fef54 = t1051;
    *(uint8_t*)0x7fff001fef53 = t1052;
    *(uint8_t*)0x7fff001fef52 = t1053;
    *(uint8_t*)0x7fff001fef51 = t1054;
    *(uint64_t*)0x7fff001fef50 = v12666;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint64_t*)0x7fff001fef58 = v12668;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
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

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fef87 = t1055;
    *(uint8_t*)0x7fff001fef86 = t1056;
    *(uint8_t*)0x7fff001fef85 = t1057;
    *(uint8_t*)0x7fff001fef84 = t1058;
    *(uint8_t*)0x7fff001fef83 = t1059;
    *(uint8_t*)0x7fff001fef82 = t1060;
    *(uint8_t*)0x7fff001fef81 = t1061;
    *(uint64_t*)0x7fff001fef80 = v13046;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001fef8f = t1062;
    *(uint8_t*)0x7fff001fef8e = t1063;
    *(uint8_t*)0x7fff001fef8d = t1064;
    *(uint8_t*)0x7fff001fef8c = t1065;
    *(uint8_t*)0x7fff001fef8b = t1066;
    *(uint8_t*)0x7fff001fef8a = t1067;
    *(uint8_t*)0x7fff001fef89 = t1068;
    *(uint64_t*)0x7fff001fef88 = v12676;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x45;
    *(uint8_t*)0x7fff001fef9a = 0x47;
    *(uint8_t*)0x7fff001fef99 = 0x41;
    *(uint128_t*)0x7fff001fef90 = 0x454741500000000000000001;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001fefa7 = t1069;
    *(uint8_t*)0x7fff001fefa6 = t1070;
    *(uint8_t*)0x7fff001fefa5 = t1071;
    *(uint8_t*)0x7fff001fefa4 = t1072;
    *(uint8_t*)0x7fff001fefa3 = t1073;
    *(uint8_t*)0x7fff001fefa2 = t1074;
    *(uint8_t*)0x7fff001fefa1 = t1075;
    *(uint64_t*)0x7fff001fefa0 = v12680;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x0;

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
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

    // 0x14021feed: mov qword ptr [r12 + 0x190], 0xffffffffffffff18
    *(uint8_t*)0x7fff001fefcf = 0xff;
    *(uint8_t*)0x7fff001fefce = 0xff;
    *(uint8_t*)0x7fff001fefcd = 0xff;
    *(uint8_t*)0x7fff001fefcc = 0xff;
    *(uint8_t*)0x7fff001fefcb = 0xff;
    *(uint8_t*)0x7fff001fefca = 0xff;
    *(uint8_t*)0x7fff001fefc9 = 0xff;
    *(uint64_t*)0x7fff001fefc8 = 0xffffffffffffff18;

    // 0x14021ff00: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd0 = v13349;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v13371;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1076;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed9f = v12808;
    *(uint8_t*)0x7fff001fed9e = v12809;
    *(uint8_t*)0x7fff001fed9d = v12810;
    *(uint8_t*)0x7fff001fed9c = v12811;
    *(uint8_t*)0x7fff001fed9b = v12812;
    *(uint8_t*)0x7fff001fed9a = v12813;
    *(uint8_t*)0x7fff001fed99 = v12814;
    *(uint8_t*)0x7fff001fed97 = v12797;
    *(uint8_t*)0x7fff001fed96 = v12798;
    *(uint8_t*)0x7fff001fed95 = v12799;
    *(uint8_t*)0x7fff001fed94 = v12800;
    *(uint8_t*)0x7fff001fed93 = v12801;
    *(uint8_t*)0x7fff001fed92 = v12802;
    *(uint8_t*)0x7fff001fed91 = v12803;
    *(uint128_t*)0x7fff001fed90 = v13556;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1077;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feddf = v12914;
    *(uint8_t*)0x7fff001fedde = v12915;
    *(uint8_t*)0x7fff001feddd = v12916;
    *(uint8_t*)0x7fff001feddc = v12917;
    *(uint8_t*)0x7fff001feddb = v12918;
    *(uint8_t*)0x7fff001fedda = v12919;
    *(uint8_t*)0x7fff001fedd9 = v12920;
    *(uint8_t*)0x7fff001fedd7 = v12876;
    *(uint8_t*)0x7fff001fedd6 = v12877;
    *(uint8_t*)0x7fff001fedd5 = v12878;
    *(uint8_t*)0x7fff001fedd4 = v12879;
    *(uint8_t*)0x7fff001fedd3 = v12880;
    *(uint8_t*)0x7fff001fedd2 = v12881;
    *(uint8_t*)0x7fff001fedd1 = v12882;
    *(uint128_t*)0x7fff001fedd0 = v13709;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;
    *(bytes<0>*)<sym> = 0xffffffffffffff10;
    *(bytes<0>*)<sym> = 0xffffffffffffff20;
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee10 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee20 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1078;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee3f = v13104;
    *(uint8_t*)0x7fff001fee3e = v13105;
    *(uint8_t*)0x7fff001fee3d = v13106;
    *(uint8_t*)0x7fff001fee3c = v13107;
    *(uint8_t*)0x7fff001fee3b = v13108;
    *(uint8_t*)0x7fff001fee3a = v13109;
    *(uint8_t*)0x7fff001fee39 = v13110;
    *(uint8_t*)0x7fff001fee37 = v13093;
    *(uint8_t*)0x7fff001fee36 = v13094;
    *(uint8_t*)0x7fff001fee35 = v13095;
    *(uint8_t*)0x7fff001fee34 = v13096;
    *(uint8_t*)0x7fff001fee33 = v13097;
    *(uint8_t*)0x7fff001fee32 = v13098;
    *(uint8_t*)0x7fff001fee31 = v13099;
    *(uint128_t*)0x7fff001fee30 = v13938;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1079;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee4f = v13126;
    *(uint8_t*)0x7fff001fee4e = v13127;
    *(uint8_t*)0x7fff001fee4d = v13128;
    *(uint8_t*)0x7fff001fee4c = v13129;
    *(uint8_t*)0x7fff001fee4b = v13130;
    *(uint8_t*)0x7fff001fee4a = v13131;
    *(uint8_t*)0x7fff001fee49 = v13132;
    *(uint8_t*)0x7fff001fee47 = v13115;
    *(uint8_t*)0x7fff001fee46 = v13116;
    *(uint8_t*)0x7fff001fee45 = v13117;
    *(uint8_t*)0x7fff001fee44 = v13118;
    *(uint8_t*)0x7fff001fee43 = v13119;
    *(uint8_t*)0x7fff001fee42 = v13120;
    *(uint8_t*)0x7fff001fee41 = v13121;
    *(uint128_t*)0x7fff001fee40 = v13977;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1080;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee6f = v13167;
    *(uint8_t*)0x7fff001fee6e = v13168;
    *(uint8_t*)0x7fff001fee6d = v13169;
    *(uint8_t*)0x7fff001fee6c = v13170;
    *(uint8_t*)0x7fff001fee6b = v13171;
    *(uint8_t*)0x7fff001fee6a = v13172;
    *(uint8_t*)0x7fff001fee69 = v13173;
    *(uint8_t*)0x7fff001fee67 = v13148;
    *(uint8_t*)0x7fff001fee66 = v13149;
    *(uint8_t*)0x7fff001fee65 = v13150;
    *(uint8_t*)0x7fff001fee64 = v13151;
    *(uint8_t*)0x7fff001fee63 = v13152;
    *(uint8_t*)0x7fff001fee62 = v13153;
    *(uint8_t*)0x7fff001fee61 = v13154;
    *(uint128_t*)0x7fff001fee60 = v14054;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1081;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee9f = v13227;
    *(uint8_t*)0x7fff001fee9e = v13228;
    *(uint8_t*)0x7fff001fee9d = v13229;
    *(uint8_t*)0x7fff001fee9c = v13230;
    *(uint8_t*)0x7fff001fee9b = v13231;
    *(uint8_t*)0x7fff001fee9a = v13232;
    *(uint8_t*)0x7fff001fee99 = v13233;
    *(uint8_t*)0x7fff001fee97 = v13208;
    *(uint8_t*)0x7fff001fee96 = v13209;
    *(uint8_t*)0x7fff001fee95 = v13210;
    *(uint8_t*)0x7fff001fee94 = v13211;
    *(uint8_t*)0x7fff001fee93 = v13212;
    *(uint8_t*)0x7fff001fee92 = v13213;
    *(uint8_t*)0x7fff001fee91 = v13214;
    *(uint128_t*)0x7fff001fee90 = v14169;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1082;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeaf = v13257;
    *(uint8_t*)0x7fff001feeae = v13258;
    *(uint8_t*)0x7fff001feead = v13259;
    *(uint8_t*)0x7fff001feeac = v13260;
    *(uint8_t*)0x7fff001feeab = v13261;
    *(uint8_t*)0x7fff001feeaa = v13262;
    *(uint8_t*)0x7fff001feea9 = v13263;
    *(uint8_t*)0x7fff001feea7 = v13238;
    *(uint8_t*)0x7fff001feea6 = v13239;
    *(uint8_t*)0x7fff001feea5 = v13240;
    *(uint8_t*)0x7fff001feea4 = v13241;
    *(uint8_t*)0x7fff001feea3 = v13242;
    *(uint8_t*)0x7fff001feea2 = v13243;
    *(uint8_t*)0x7fff001feea1 = v13244;
    *(uint128_t*)0x7fff001feea0 = v14208;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1083;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feebf = v13268;
    *(uint8_t*)0x7fff001feebe = v13269;
    *(uint8_t*)0x7fff001feebd = v13270;
    *(uint8_t*)0x7fff001feebc = v13271;
    *(uint8_t*)0x7fff001feebb = v13272;
    *(uint8_t*)0x7fff001feeba = v13273;
    *(uint8_t*)0x7fff001feeb9 = v13274;
    *(uint8_t*)0x7fff001feeb7 = v13249;
    *(uint8_t*)0x7fff001feeb6 = v13250;
    *(uint8_t*)0x7fff001feeb5 = v13251;
    *(uint8_t*)0x7fff001feeb4 = v13252;
    *(uint8_t*)0x7fff001feeb3 = v13253;
    *(uint8_t*)0x7fff001feeb2 = v13254;
    *(uint8_t*)0x7fff001feeb1 = v13255;
    *(uint128_t*)0x7fff001feeb0 = v14247;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed4f16: mov qword ptr [rdi - 8], r8
    *(uint8_t*)0x7fff001feff7 = t1084;
    *(uint8_t*)0x7fff001feff6 = t1085;
    *(uint8_t*)0x7fff001feff5 = t1086;
    *(uint8_t*)0x7fff001feff4 = t1087;
    *(uint8_t*)0x7fff001feff3 = t1088;
    *(uint8_t*)0x7fff001feff2 = t1089;
    *(uint8_t*)0x7fff001feff1 = t1090;
    *(uint64_t*)0x7fff001feff0 = v14391;

    // 0x140ed4f1a: mov qword ptr [rdi - 0x10], rdx
    *(uint8_t*)0x7fff001fefef = t1091;
    *(uint8_t*)0x7fff001fefee = t1092;
    *(uint8_t*)0x7fff001fefed = t1093;
    *(uint8_t*)0x7fff001fefec = t1094;
    *(uint8_t*)0x7fff001fefeb = t1095;
    *(uint8_t*)0x7fff001fefea = t1096;
    *(uint8_t*)0x7fff001fefe9 = t1097;
    *(uint64_t*)0x7fff001fefe8 = v14383;

    // 0x140ed4f1e: mov qword ptr [rdi - 0x18], rsi
    *(uint8_t*)0x7fff001fefe7 = t1098;
    *(uint8_t*)0x7fff001fefe6 = t1099;
    *(uint8_t*)0x7fff001fefe5 = t1100;
    *(uint8_t*)0x7fff001fefe4 = t1101;
    *(uint8_t*)0x7fff001fefe3 = t1102;
    *(uint8_t*)0x7fff001fefe2 = t1103;
    *(uint8_t*)0x7fff001fefe1 = t1104;
    *(uint64_t*)0x7fff001fefe0 = v14385;

    // 0x140ed4f22: mov qword ptr [rdi - 0x20], r10
    *(uint8_t*)0x7fff001fefdf = t1105;
    *(uint8_t*)0x7fff001fefde = t1106;
    *(uint8_t*)0x7fff001fefdd = t1107;
    *(uint8_t*)0x7fff001fefdc = t1108;
    *(uint8_t*)0x7fff001fefdb = t1109;
    *(uint8_t*)0x7fff001fefda = t1110;
    *(uint8_t*)0x7fff001fefd9 = t1111;
    *(uint64_t*)0x7fff001fefd8 = v14395;

    // 0x140ed4f26: mov qword ptr [rdi - 0x28], r9
    *(uint8_t*)0x7fff001fefd7 = t1112;
    *(uint8_t*)0x7fff001fefd6 = t1113;
    *(uint8_t*)0x7fff001fefd5 = t1114;
    *(uint8_t*)0x7fff001fefd4 = t1115;
    *(uint8_t*)0x7fff001fefd3 = t1116;
    *(uint8_t*)0x7fff001fefd2 = t1117;
    *(uint8_t*)0x7fff001fefd1 = t1118;
    *(uint64_t*)0x7fff001fefd0 = v14393;

    // 0x140ed4f2e: mov qword ptr [rdi - 0x68], rcx
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x7f;
    *(uint8_t*)0x7fff001fef94 = 0xff;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x1f;
    *(uint8_t*)0x7fff001fef91 = 0xf0;
    *(uint64_t*)0x7fff001fef90 = v14381;

    // 0x140ed4f36: mov qword ptr [rdi - 0x70], 0xeacc227
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0xe;
    *(uint8_t*)0x7fff001fef8a = 0xac;
    *(uint8_t*)0x7fff001fef89 = 0xc2;
    *(uint64_t*)0x7fff001fef88 = 0xeacc227;

    // 0x140ed4f3e: mov qword ptr [rax + 0x373f55], rcx
    *(uint64_t*)0x140377d18 = v14465;

    // 0x140ed4f4c: mov qword ptr [r12 + 0xa0], rdi
    *(uint64_t*)0x7fff001fedf0 = v14489;

    // 0x140ed4f54: mov qword ptr [r12 + 0x118], rdx
    *(uint64_t*)0x7fff001fee68 = v14452;

    // 0x140ed4f63: mov qword ptr [r12 + 0x190], rcx
    *(uint64_t*)0x7fff001feee0 = v14519;

    // 0x14042d44e: mov qword ptr [r12 + 0x190], rax
    *(uint64_t*)0x7fff001feee0 = v14543;

    // 0x140080a05: push rbp
    *(uint64_t*)0x7fff001fed40 = v14541;

    // 0x140080a09: push rax
    *(uint64_t*)0x7fff001fed38 = v14543;

    // 0x140080a52: test dl, 0xfe
    *(bytes<0>*)<sym> = 0x0;

    // 0x140080a88: mov qword ptr [r11], r9
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x1;
    *(uint8_t*)0x7fff001fef1b = 0x40;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0xf7;
    *(uint64_t*)0x7fff001fef18 = v14600;

    // 0x140080a95: mov qword ptr [r12], r10
    *(uint64_t*)0x7fff001fed50 = v14639;

    // 0x140080a99: mov qword ptr [r12 + 0x28], r9
    *(uint64_t*)0x7fff001fed78 = v14666;

    // 0x140080a9e: mov qword ptr [r12 + 0x80], rbx
    *(uint64_t*)0x7fff001fedd0 = v14645;

    // 0x140080aa6: mov qword ptr [r12 + 0xe8], rdx
    *(uint64_t*)0x7fff001fee38 = v14647;

    // 0x140080aae: mov qword ptr [r12 + 0x148], r14
    *(uint8_t*)0x7fff001fee9f = t1119;
    *(uint8_t*)0x7fff001fee9e = t1120;
    *(uint8_t*)0x7fff001fee9d = t1121;
    *(uint8_t*)0x7fff001fee9c = t1122;
    *(uint8_t*)0x7fff001fee9b = t1123;
    *(uint8_t*)0x7fff001fee9a = t1124;
    *(uint8_t*)0x7fff001fee99 = t1125;
    *(uint64_t*)0x7fff001fee98 = v14651;

    // 0x140080ac6: mov qword ptr [r12 + 0x168], rsi
    *(uint8_t*)0x7fff001feebf = t1126;
    *(uint8_t*)0x7fff001feebe = t1127;
    *(uint8_t*)0x7fff001feebd = t1128;
    *(uint8_t*)0x7fff001feebc = t1129;
    *(uint8_t*)0x7fff001feebb = t1130;
    *(uint8_t*)0x7fff001feeba = t1131;
    *(uint8_t*)0x7fff001feeb9 = t1132;
    *(uint64_t*)0x7fff001feeb8 = v14734;

    // 0x1403fe240: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x1;
    *(uint8_t*)0x7fff001fef0b = 0x40;
    *(uint8_t*)0x7fff001fef0a = 0x3f;
    *(uint8_t*)0x7fff001fef09 = 0xe2;
    *(uint64_t*)0x7fff001fef08 = 0x1403fe244;

    // 0x14042044d: call 0x14038d2b0
    *(uint64_t*)0x7fff001fed40 = 0x140420452;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint64_t*)0x7fff001fed48 = v14775;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint64_t*)0x7fff001fed70 = v14781;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint128_t*)0x7fff001fed78 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint8_t*)0x7fff001fed8f = t1133;
    *(uint8_t*)0x7fff001fed8e = t1134;
    *(uint8_t*)0x7fff001fed8d = t1135;
    *(uint8_t*)0x7fff001fed8c = t1136;
    *(uint8_t*)0x7fff001fed8b = t1137;
    *(uint8_t*)0x7fff001fed8a = t1138;
    *(uint8_t*)0x7fff001fed89 = t1139;
    *(uint64_t*)0x7fff001fed88 = v14785;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fed97 = t1140;
    *(uint8_t*)0x7fff001fed96 = t1141;
    *(uint8_t*)0x7fff001fed95 = t1142;
    *(uint8_t*)0x7fff001fed94 = t1143;
    *(uint8_t*)0x7fff001fed93 = t1144;
    *(uint8_t*)0x7fff001fed92 = t1145;
    *(uint8_t*)0x7fff001fed91 = t1146;
    *(uint64_t*)0x7fff001fed90 = v14787;

    // 0x14038d2d5: movups xmmword ptr [rsp + 0x58], xmm3
    *(uint128_t*)0x7fff001fed98 = 0x0;

    // 0x14038d2da: movups xmmword ptr [rsp + 0x68], xmm8
    *(uint128_t*)0x7fff001feda8 = 0x0;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001fedb8 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint64_t*)0x7fff001fedc8 = v14795;

    // 0x14038d2ed: push rax
    *(uint64_t*)0x7fff001fed38 = v14807;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001fedd0 = v15061;

    // 0x14038d2f9: movups xmmword ptr [rsp + 0x98], xmm15
    *(uint128_t*)0x7fff001fedd8 = 0x0;

    // 0x14038d302: push rax
    *(uint64_t*)0x7fff001fed38 = v15075;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001fede8 = v15109;

    // 0x14038d31c: call 0x14038d3bb
    *(uint64_t*)0x7fff001fed38 = 0x14038d321;

    // 0x14038d3bb: push rax
    *(uint64_t*)0x7fff001fed30 = v15122;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fed2f = t1147;
    *(uint8_t*)0x7fff001fed2e = t1148;
    *(uint8_t*)0x7fff001fed2d = t1149;
    *(uint8_t*)0x7fff001fed2c = t1150;
    *(uint8_t*)0x7fff001fed2b = t1151;
    *(uint8_t*)0x7fff001fed2a = t1152;
    *(uint8_t*)0x7fff001fed29 = t1153;
    *(uint64_t*)0x7fff001fed28 = v14825;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001fee00 = v15184;

    // 0x14038d321: movups xmmword ptr [rsp + 0xc8], xmm14
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint128_t*)0x7fff001fee08 = 0x0;

    // 0x14038d32a: movups xmmword ptr [rsp + 0xd8], xmm6
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint128_t*)0x7fff001fee18 = 0x0;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fee2f = t1154;
    *(uint8_t*)0x7fff001fee2e = t1155;
    *(uint8_t*)0x7fff001fee2d = t1156;
    *(uint8_t*)0x7fff001fee2c = t1157;
    *(uint8_t*)0x7fff001fee2b = t1158;
    *(uint8_t*)0x7fff001fee2a = t1159;
    *(uint8_t*)0x7fff001fee29 = t1160;
    *(uint64_t*)0x7fff001fee28 = v14805;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint64_t*)0x7fff001fee30 = v15200;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fee3f = t1161;
    *(uint8_t*)0x7fff001fee3e = t1162;
    *(uint8_t*)0x7fff001fee3d = t1163;
    *(uint8_t*)0x7fff001fee3c = t1164;
    *(uint8_t*)0x7fff001fee3b = t1165;
    *(uint8_t*)0x7fff001fee3a = t1166;
    *(uint8_t*)0x7fff001fee39 = t1167;
    *(uint64_t*)0x7fff001fee38 = v14809;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fee47 = t1168;
    *(uint8_t*)0x7fff001fee46 = t1169;
    *(uint8_t*)0x7fff001fee45 = t1170;
    *(uint8_t*)0x7fff001fee44 = t1171;
    *(uint8_t*)0x7fff001fee43 = t1172;
    *(uint8_t*)0x7fff001fee42 = t1173;
    *(uint8_t*)0x7fff001fee41 = t1174;
    *(uint64_t*)0x7fff001fee40 = v14811;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fee48 = v14813;

    // 0x14038d35a: movups xmmword ptr [rsp + 0x110], xmm11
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

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x7f;
    *(uint8_t*)0x7fff001fee64 = 0xff;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x1f;
    *(uint8_t*)0x7fff001fee61 = 0xef;
    *(uint64_t*)0x7fff001fee60 = v14817;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint64_t*)0x7fff001fee68 = v14819;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint128_t*)0x7fff001fee70 = 0x0;

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fee97 = t1175;
    *(uint8_t*)0x7fff001fee96 = t1176;
    *(uint8_t*)0x7fff001fee95 = t1177;
    *(uint8_t*)0x7fff001fee94 = t1178;
    *(uint8_t*)0x7fff001fee93 = t1179;
    *(uint8_t*)0x7fff001fee92 = t1180;
    *(uint8_t*)0x7fff001fee91 = t1181;
    *(uint64_t*)0x7fff001fee90 = v15197;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint64_t*)0x7fff001fee98 = v14827;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint128_t*)0x7fff001feea0 = 0x454741500000000000000001;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001feeb7 = t1182;
    *(uint8_t*)0x7fff001feeb6 = t1183;
    *(uint8_t*)0x7fff001feeb5 = t1184;
    *(uint8_t*)0x7fff001feeb4 = t1185;
    *(uint8_t*)0x7fff001feeb3 = t1186;
    *(uint8_t*)0x7fff001feeb2 = t1187;
    *(uint8_t*)0x7fff001feeb1 = t1188;
    *(uint64_t*)0x7fff001feeb0 = v14831;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x14189ddcd: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001feee0 = v15500;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v15522;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint128_t*)0x7fff001fec80 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint128_t*)0x7fff001fec90 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint128_t*)0x7fff001feca0 = 0xb0000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint128_t*)0x7fff001fecb0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1189;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feccf = v14959;
    *(uint8_t*)0x7fff001fecce = v14960;
    *(uint8_t*)0x7fff001feccd = v14961;
    *(uint8_t*)0x7fff001feccc = v14962;
    *(uint8_t*)0x7fff001feccb = v14963;
    *(uint8_t*)0x7fff001fecca = v14964;
    *(uint8_t*)0x7fff001fecc9 = v14965;
    *(uint8_t*)0x7fff001fecc7 = v14948;
    *(uint8_t*)0x7fff001fecc6 = v14949;
    *(uint8_t*)0x7fff001fecc5 = v14950;
    *(uint8_t*)0x7fff001fecc4 = v14951;
    *(uint8_t*)0x7fff001fecc3 = v14952;
    *(uint8_t*)0x7fff001fecc2 = v14953;
    *(uint8_t*)0x7fff001fecc1 = v14954;
    *(uint128_t*)0x7fff001fecc0 = v15707;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint8_t*)0x7fff001fecd8 = 0x0;
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint128_t*)0x7fff001fecd0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint8_t*)0x7fff001fece8 = 0x0;
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint128_t*)0x7fff001fece0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint128_t*)0x7fff001fecf0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint128_t*)0x7fff001fed00 = 0x1200007fff001ff120;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint128_t*)0x7fff001fed10 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint128_t*)0x7fff001fed20 = 0x7fff001fef08;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x3d;
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint128_t*)0x7fff001fed30 = 0x140003dc30000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint128_t*)0x7fff001fed40 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint128_t*)0x7fff001fed50 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1190;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed6f = v15255;
    *(uint8_t*)0x7fff001fed6e = v15256;
    *(uint8_t*)0x7fff001fed6d = v15257;
    *(uint8_t*)0x7fff001fed6c = v15258;
    *(uint8_t*)0x7fff001fed6b = v15259;
    *(uint8_t*)0x7fff001fed6a = v15260;
    *(uint8_t*)0x7fff001fed69 = v15261;
    *(uint8_t*)0x7fff001fed67 = v15244;
    *(uint8_t*)0x7fff001fed66 = v15245;
    *(uint8_t*)0x7fff001fed65 = v15246;
    *(uint8_t*)0x7fff001fed64 = v15247;
    *(uint8_t*)0x7fff001fed63 = v15248;
    *(uint8_t*)0x7fff001fed62 = v15249;
    *(uint8_t*)0x7fff001fed61 = v15250;
    *(uint128_t*)0x7fff001fed60 = v16088;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1191;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed7f = v15277;
    *(uint8_t*)0x7fff001fed7e = v15278;
    *(uint8_t*)0x7fff001fed7d = v15279;
    *(uint8_t*)0x7fff001fed7c = v15280;
    *(uint8_t*)0x7fff001fed7b = v15281;
    *(uint8_t*)0x7fff001fed7a = v15282;
    *(uint8_t*)0x7fff001fed79 = v15283;
    *(uint8_t*)0x7fff001fed77 = v15266;
    *(uint8_t*)0x7fff001fed76 = v15267;
    *(uint8_t*)0x7fff001fed75 = v15268;
    *(uint8_t*)0x7fff001fed74 = v15269;
    *(uint8_t*)0x7fff001fed73 = v15270;
    *(uint8_t*)0x7fff001fed72 = v15271;
    *(uint8_t*)0x7fff001fed71 = v15272;
    *(uint128_t*)0x7fff001fed70 = v16127;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint128_t*)0x7fff001fed80 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint128_t*)0x7fff001fed90 = 0x7fff001fef900000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint128_t*)0x7fff001feda0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint128_t*)0x7fff001fedb0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1192;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedcf = v15378;
    *(uint8_t*)0x7fff001fedce = v15379;
    *(uint8_t*)0x7fff001fedcd = v15380;
    *(uint8_t*)0x7fff001fedcc = v15381;
    *(uint8_t*)0x7fff001fedcb = v15382;
    *(uint8_t*)0x7fff001fedca = v15383;
    *(uint8_t*)0x7fff001fedc9 = v15384;
    *(uint8_t*)0x7fff001fedc7 = v15359;
    *(uint8_t*)0x7fff001fedc6 = v15360;
    *(uint8_t*)0x7fff001fedc5 = v15361;
    *(uint8_t*)0x7fff001fedc4 = v15362;
    *(uint8_t*)0x7fff001fedc3 = v15363;
    *(uint8_t*)0x7fff001fedc2 = v15364;
    *(uint8_t*)0x7fff001fedc1 = v15365;
    *(uint128_t*)0x7fff001fedc0 = v16318;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint128_t*)0x7fff001fedd0 = 0x10000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1193;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedef = v15419;
    *(uint8_t*)0x7fff001fedee = v15420;
    *(uint8_t*)0x7fff001feded = v15421;
    *(uint8_t*)0x7fff001fedec = v15422;
    *(uint8_t*)0x7fff001fedeb = v15423;
    *(uint8_t*)0x7fff001fedea = v15424;
    *(uint8_t*)0x7fff001fede9 = v15425;
    *(uint8_t*)0x7fff001fede7 = v15400;
    *(uint8_t*)0x7fff001fede6 = v15401;
    *(uint8_t*)0x7fff001fede5 = v15402;
    *(uint8_t*)0x7fff001fede4 = v15403;
    *(uint8_t*)0x7fff001fede3 = v15404;
    *(uint8_t*)0x7fff001fede2 = v15405;
    *(uint8_t*)0x7fff001fede1 = v15406;
    *(uint128_t*)0x7fff001fede0 = v16395;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint128_t*)0x7fff001fedf0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint128_t*)0x7fff001fee00 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d0f8aa: mov qword ptr [rcx - 8], r14
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xef;
    *(uint64_t*)0x7fff001fef00 = v16547;

    // 0x141d0f8ae: mov qword ptr [rcx - 0x10], rbx
    *(uint8_t*)0x7fff001feeff = t1194;
    *(uint8_t*)0x7fff001feefe = t1195;
    *(uint8_t*)0x7fff001feefd = t1196;
    *(uint8_t*)0x7fff001feefc = t1197;
    *(uint8_t*)0x7fff001feefb = t1198;
    *(uint8_t*)0x7fff001feefa = t1199;
    *(uint8_t*)0x7fff001feef9 = t1200;
    *(uint64_t*)0x7fff001feef8 = v16545;

    // 0x141d0f8b2: mov qword ptr [rcx - 0x18], r9
    *(uint8_t*)0x7fff001feef7 = t1201;
    *(uint8_t*)0x7fff001feef6 = t1202;
    *(uint8_t*)0x7fff001feef5 = t1203;
    *(uint8_t*)0x7fff001feef4 = t1204;
    *(uint8_t*)0x7fff001feef3 = t1205;
    *(uint8_t*)0x7fff001feef2 = t1206;
    *(uint8_t*)0x7fff001feef1 = t1207;
    *(uint64_t*)0x7fff001feef0 = v16535;

    // 0x141d0f8b6: mov qword ptr [rcx - 0x20], r11
    *(uint8_t*)0x7fff001feeef = t1208;
    *(uint8_t*)0x7fff001feeee = t1209;
    *(uint8_t*)0x7fff001feeed = t1210;
    *(uint8_t*)0x7fff001feeec = t1211;
    *(uint8_t*)0x7fff001feeeb = t1212;
    *(uint8_t*)0x7fff001feeea = t1213;
    *(uint8_t*)0x7fff001feee9 = t1214;
    *(uint64_t*)0x7fff001feee8 = v16543;

    // 0x141d0f8ba: mov qword ptr [rcx - 0x28], r8
    *(uint8_t*)0x7fff001feee7 = t1215;
    *(uint8_t*)0x7fff001feee6 = t1216;
    *(uint8_t*)0x7fff001feee5 = t1217;
    *(uint8_t*)0x7fff001feee4 = t1218;
    *(uint8_t*)0x7fff001feee3 = t1219;
    *(uint8_t*)0x7fff001feee2 = t1220;
    *(uint8_t*)0x7fff001feee1 = t1221;
    *(uint64_t*)0x7fff001feee0 = v16533;

    // 0x141d0f8be: mov qword ptr [rcx - 0x30], r10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x7f;
    *(uint8_t*)0x7fff001feedc = 0xff;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x1f;
    *(uint8_t*)0x7fff001feed9 = 0xf1;
    *(uint64_t*)0x7fff001feed8 = v16537;

    // 0x141d0f8c2: mov qword ptr [rcx - 0x38], r13
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v16551;

    // 0x141d0f8c6: mov qword ptr [rcx - 0x40], r15
    *(uint8_t*)0x7fff001feecf = t1222;
    *(uint8_t*)0x7fff001feece = t1223;
    *(uint8_t*)0x7fff001feecd = t1224;
    *(uint8_t*)0x7fff001feecc = t1225;
    *(uint8_t*)0x7fff001feecb = t1226;
    *(uint8_t*)0x7fff001feeca = t1227;
    *(uint8_t*)0x7fff001feec9 = t1228;
    *(uint64_t*)0x7fff001feec8 = v16549;

    // 0x141d0f8ca: mov qword ptr [rcx - 0x68], rsi
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint64_t*)0x7fff001feea0 = v16529;

    // 0x141d0f8ce: mov dword ptr [rcx - 0x60], edi
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint32_t*)0x7fff001feea8 = 0xb;

    // 0x141d0f8d5: mov qword ptr [rcx - 0x70], 0xeacde35
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0xe;
    *(uint8_t*)0x7fff001fee9a = 0xac;
    *(uint8_t*)0x7fff001fee99 = 0xde;
    *(uint64_t*)0x7fff001fee98 = 0xeacde35;

    // 0x141d0f8dd: mov qword ptr [rax + 0x373f55], rsi
    *(uint8_t*)0x140377d1f = 0x0;
    *(uint8_t*)0x140377d1e = 0x0;
    *(uint8_t*)0x140377d1d = 0x7f;
    *(uint8_t*)0x140377d1c = 0xff;
    *(uint8_t*)0x140377d1b = 0x0;
    *(uint8_t*)0x140377d1a = 0x1f;
    *(uint8_t*)0x140377d19 = 0xee;
    *(uint64_t*)0x140377d18 = v16661;

    // 0x141d0f8e4: mov dword ptr [rcx - 0x4c], 0x1000
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x10;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint32_t*)0x7fff001feebc = 0x1000;

    // 0x141d0f8ef: mov qword ptr [r12 + 0x40], rsi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x7f;
    *(uint8_t*)0x7fff001fecc4 = 0xff;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x1f;
    *(uint8_t*)0x7fff001fecc1 = 0xee;
    *(uint64_t*)0x7fff001fecc0 = v16692;

    // 0x141d0f901: mov qword ptr [r12 + 0x48], rsi
    *(uint8_t*)0x7fff001feccf = t1229;
    *(uint8_t*)0x7fff001fecce = t1230;
    *(uint8_t*)0x7fff001feccd = t1231;
    *(uint8_t*)0x7fff001feccc = t1232;
    *(uint8_t*)0x7fff001feccb = t1233;
    *(uint8_t*)0x7fff001fecca = t1234;
    *(uint8_t*)0x7fff001fecc9 = t1235;
    *(uint64_t*)0x7fff001fecc8 = v16707;

    // 0x141d0f906: mov qword ptr [r12 + 0x80], 0
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = 0x0;

    // 0x141d0f919: mov qword ptr [r12 + 0xa0], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v16736;

    // 0x141d0f921: mov qword ptr [r12 + 0xe8], 0x1000
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x10;
    *(uint64_t*)0x7fff001fed68 = 0x1000;

    // 0x141d0f92d: mov qword ptr [r12 + 0xf0], 0x2000000
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x2;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = 0x2000000;

    // 0x141d0f946: mov qword ptr [r12 + 0xf8], rsi
    *(uint8_t*)0x7fff001fed7f = t1236;
    *(uint8_t*)0x7fff001fed7e = t1237;
    *(uint8_t*)0x7fff001fed7d = t1238;
    *(uint8_t*)0x7fff001fed7c = t1239;
    *(uint8_t*)0x7fff001fed7b = t1240;
    *(uint8_t*)0x7fff001fed7a = t1241;
    *(uint8_t*)0x7fff001fed79 = t1242;
    *(uint64_t*)0x7fff001fed78 = v16773;

    // 0x141d0f952: mov qword ptr [r12 + 0x118], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v16791;

    // 0x141d0f967: mov qword ptr [r12 + 0x148], rcx
    *(uint8_t*)0x7fff001fedcf = t1243;
    *(uint8_t*)0x7fff001fedce = t1244;
    *(uint8_t*)0x7fff001fedcd = t1245;
    *(uint8_t*)0x7fff001fedcc = t1246;
    *(uint8_t*)0x7fff001fedcb = t1247;
    *(uint8_t*)0x7fff001fedca = t1248;
    *(uint8_t*)0x7fff001fedc9 = t1249;
    *(uint64_t*)0x7fff001fedc8 = v16812;

    // 0x14130e989: mov qword ptr [rax + 8], rdi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x1;
    *(uint8_t*)0x7fff001fee4b = 0x40;
    *(uint8_t*)0x7fff001fee4a = 0x1b;
    *(uint8_t*)0x7fff001fee49 = 0x8;
    *(uint64_t*)0x7fff001fee48 = v16848;

    // 0x14130e98d: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fec87 = t1250;
    *(uint8_t*)0x7fff001fec86 = t1251;
    *(uint8_t*)0x7fff001fec85 = t1252;
    *(uint8_t*)0x7fff001fec84 = t1253;
    *(uint8_t*)0x7fff001fec83 = t1254;
    *(uint8_t*)0x7fff001fec82 = t1255;
    *(uint8_t*)0x7fff001fec81 = t1256;
    *(uint64_t*)0x7fff001fec80 = v16846;

    // 0x14130e991: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x10;
    *(uint64_t*)0x7fff001fede8 = v16844;

    // 0x14045d394: call 0x14038d3d8
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x1;
    *(uint8_t*)0x7fff001fec7b = 0x40;
    *(uint8_t*)0x7fff001fec7a = 0x45;
    *(uint8_t*)0x7fff001fec79 = 0xd3;
    *(uint64_t*)0x7fff001fec78 = 0x14045d399;

    // 0x14045d3a1: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0xd3;
    *(uint64_t*)0x7fff001fee38 = 0x14045d3a5;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint64_t*)0x7fff001fee30 = v16926;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v16958;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fee27 = t1257;
    *(uint8_t*)0x7fff001fee26 = t1258;
    *(uint8_t*)0x7fff001fee25 = t1259;
    *(uint8_t*)0x7fff001fee24 = t1260;
    *(uint8_t*)0x7fff001fee23 = t1261;
    *(uint8_t*)0x7fff001fee22 = t1262;
    *(uint8_t*)0x7fff001fee21 = t1263;
    *(uint64_t*)0x7fff001fee20 = v16956;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x1;
    *(uint8_t*)0x7fff001fedfb = 0x40;
    *(uint8_t*)0x7fff001fedfa = 0x1b;
    *(uint8_t*)0x7fff001fedf9 = 0x9;
    *(uint64_t*)0x7fff001fedf8 = 0x1401b090d;

    // 0x7ef24d32e412e4a8: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1264;
    *(uint8_t*)0x107df725c1f9f68a = t1264;

    // 0x7ef24d32e412e4aa: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1265;
    *(uint8_t*)0x107df725c1f9f68a = t1265;

    // 0x7ef24d32e412e4ac: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1266;
    *(uint8_t*)0x107df725c1f9f68a = t1266;

    // 0x7ef24d32e412e4ae: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1267;
    *(uint8_t*)0x107df725c1f9f68a = t1267;

    // 0x7ef24d32e412e4b0: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1268;
    *(uint8_t*)0x107df725c1f9f68a = t1268;

    // 0x7ef24d32e412e4b2: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1269;
    *(uint8_t*)0x107df725c1f9f68a = t1269;

    // 0x7ef24d32e412e4b4: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1270;
    *(uint8_t*)0x107df725c1f9f68a = t1270;

    // 0x7ef24d32e412e4b6: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1271;
    *(uint8_t*)0x107df725c1f9f68a = t1271;

    // 0x7ef24d32e412e4b8: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1272;
    *(uint8_t*)0x107df725c1f9f68a = t1272;

    // 0x7ef24d32e412e4ba: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1273;
    *(uint8_t*)0x107df725c1f9f68a = t1273;

    // 0x7ef24d32e412e4bc: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1274;
    *(uint8_t*)0x107df725c1f9f68a = t1274;

    // 0x7ef24d32e412e4be: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1275;
    *(uint8_t*)0x107df725c1f9f68a = t1275;

    // 0x7ef24d32e412e4c0: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1276;
    *(uint8_t*)0x107df725c1f9f68a = t1276;

    // 0x7ef24d32e412e4c2: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1277;
    *(uint8_t*)0x107df725c1f9f68a = t1277;

    // 0x7ef24d32e412e4c4: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1278;
    *(uint8_t*)0x107df725c1f9f68a = t1278;

    // 0x7ef24d32e412e4c6: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1279;
    *(uint8_t*)0x107df725c1f9f68a = t1279;

    // 0x7ef24d32e412e4c8: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1280;
    *(uint8_t*)0x107df725c1f9f68a = t1280;

    // 0x7ef24d32e412e4ca: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1281;
    *(uint8_t*)0x107df725c1f9f68a = t1281;

    // 0x7ef24d32e412e4cc: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1282;
    *(uint8_t*)0x107df725c1f9f68a = t1282;

    // 0x7ef24d32e412e4ce: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1283;
    *(uint8_t*)0x107df725c1f9f68a = t1283;

    // 0x7ef24d32e412e4d0: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1284;
    *(uint8_t*)0x107df725c1f9f68a = t1284;

    // 0x7ef24d32e412e4d2: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1285;
    *(uint8_t*)0x107df725c1f9f68a = t1285;

    // 0x7ef24d32e412e4d4: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1286;
    *(uint8_t*)0x107df725c1f9f68a = t1286;

    // 0x7ef24d32e412e4d6: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1287;
    *(uint8_t*)0x107df725c1f9f68a = t1287;

    // 0x7ef24d32e412e4d8: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1288;
    *(uint8_t*)0x107df725c1f9f68a = t1288;

    // 0x7ef24d32e412e4da: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1289;
    *(uint8_t*)0x107df725c1f9f68a = t1289;

    // 0x7ef24d32e412e4dc: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1290;
    *(uint8_t*)0x107df725c1f9f68a = t1290;

    // 0x7ef24d32e412e4de: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1291;
    *(uint8_t*)0x107df725c1f9f68a = t1291;

    // 0x7ef24d32e412e4e0: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1292;
    *(uint8_t*)0x107df725c1f9f68a = t1292;

    // 0x7ef24d32e412e4e2: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1293;
    *(uint8_t*)0x107df725c1f9f68a = t1293;

    // 0x7ef24d32e412e4e4: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1294;
    *(uint8_t*)0x107df725c1f9f68a = t1294;

    // 0x7ef24d32e412e4e6: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1295;
    *(uint8_t*)0x107df725c1f9f68a = t1295;

    // 0x7ef24d32e412e4e8: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1296;
    *(uint8_t*)0x107df725c1f9f68a = t1296;

    // 0x7ef24d32e412e4ea: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1297;
    *(uint8_t*)0x107df725c1f9f68a = t1297;

    // 0x7ef24d32e412e4ec: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1298;
    *(uint8_t*)0x107df725c1f9f68a = t1298;

    // 0x7ef24d32e412e4ee: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1299;
    *(uint8_t*)0x107df725c1f9f68a = t1299;

    // 0x7ef24d32e412e4f0: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1300;
    *(uint8_t*)0x107df725c1f9f68a = t1300;

    // 0x7ef24d32e412e4f2: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1301;
    *(uint8_t*)0x107df725c1f9f68a = t1301;

    // 0x7ef24d32e412e4f4: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1302;
    *(uint8_t*)0x107df725c1f9f68a = t1302;

    // 0x7ef24d32e412e4f6: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1303;
    *(uint8_t*)0x107df725c1f9f68a = t1303;

    // 0x7ef24d32e412e4f8: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1304;
    *(uint8_t*)0x107df725c1f9f68a = t1304;
```
