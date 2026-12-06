# Devirtualized pseudocode — chain driver_1404401dc

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404401dc` |
| seed | `0x5548372400cc7d68` |
| insns_emulated | `4000` |
| expected_insns | `3918` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140227283` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3465 |
| raw mem_writes | 3432 |
| stmts after lifting | 6897 |
| constant-only writes before fold | 4623 |
| constant-only writes after fold  | 4623 |
| byte-stores coalesced | 373 |
| stmts killed by DCE | 3463 |
| CSE duplicate RHS avoided | 132 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.15 |

## Final register state (meta.final_regs)

```
   rax = 0xde428ad4ef783800
   rcx = 0x9
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb0
   rip = 0x140227286
```

## CSE common sub-expressions

```
    t1 = (v2857 - v2833)
    t2 = (v2880 + v2859)
    t3 = (v3461 - v3463)
    t4 = (v2880 + v3465)
    t5 = (v2850 + v3463)
    t6 = (v3497 + v3505)
    t7 = (v4972 + v4964)
    t8 = (v3465 - v4953)
    t9 = (v4994 + v4960)
   t10 = (0x1c + v4854)
   t11 = (v5012 & v5010)
   t12 = (v4854 >> 0x21)
   t13 = zext<?>(v5042)
   t14 = (v5043 << 0x21)
   t15 = (v5051 | v5014)
   t16 = (v4964 - v5065)
   t17 = (v5067 + v5058)
   t18 = (v5075 - v5023)
   t19 = (v4953 + v5065)
   t20 = (v5002 - v5023)
   t21 = (v5118 + v5023)
   t22 = (v5187 - v5058)
   t23 = (v5212 * v4815)
   t24 = zext<?>(v5227)
   t25 = zext<?>(v5252)
   t26 = zext<?>(v5255)
   t27 = zext<?>(v5263)
   t28 = zext<?>(v5271)
   t29 = zext<?>(v5301)
   t30 = zext<?>(v5315)
   t31 = zext<?>(v5325)
   t32 = zext<?>(v5386)
   t33 = zext<?>(v5410)
   t34 = zext<?>(v5418)
   t35 = zext<?>(v5426)
   t36 = zext<?>(v5443)
   t37 = zext<?>(v5446)
   t38 = concat(extract<63:8>(v5326), 0x0)
   t39 = concat(extract<63:8>(v5411), 0x0)
   t40 = concat(extract<63:8>(v5447), extract<7:0>(v5446))
   t41 = zext<?>(v5584)
   t42 = zext<?>(v5587)
   t43 = zext<?>(v5637)
   t44 = zext<?>(v5645)
   t45 = (v6600 * v4815)
   t46 = (v6606 + v5214)
   t47 = (v6691 * v6671)
   t48 = (0x14 + v6888)
   t49 = (v6890 & v6892)
   t50 = (v6901 >> 0x24)
   t51 = zext<?>(v6920)
   t52 = (v6921 << 0x24)
   t53 = (v6942 | v6894)
   t54 = (v6956 * v6949)
   t55 = (v6982 * v6949)
   t56 = (v7002 * v6903)
   t57 = (v6903 + v6994)
   t58 = (v7004 + v6994)
   t59 = (v7016 - v7026)
   t60 = (v7008 - v7026)
   t61 = (v7026 + v6974)
   t62 = (v7518 * v7520)
   t63 = (v7520 + v7514)
   t64 = (v7522 + v7514)
   t65 = (v7508 + v7551)
   t66 = (v7534 - v7551)
   t67 = (v7526 - v7551)
   t68 = (v7658 + v2833)
   t69 = (v7660 + v7626)
   t70 = zext<?>(v7781)
   t71 = zext<?>(v7784)
   t72 = zext<?>(v7811)
   t73 = (v7668 >> 0x20)
   t74 = zext<?>(v7964)
   t75 = zext<?>(v7990)
   t76 = (v8573 - v8569)
   t77 = (v8569 ^ v8747)
   t78 = (v8751 * v8747)
   t79 = (v8762 >> 0x3c)
   t80 = (v8771 >> 0x20)
   t81 = (v8773 >> (zext<64>(extract<7:0>(v8764)) & 0x3f))
   t82 = (v8780 ^ v8758)
   t83 = (v8798 ^ v8796)
   t84 = (v8802 * v8796)
   t85 = (v8813 >> 0x3c)
   t86 = (v8822 >> 0x20)
   t87 = (v8824 >> (zext<64>(extract<7:0>(v8815)) & 0x3f))
   t88 = (v8794 * v8747)
   t89 = (v8831 ^ v8809)
   t90 = (v8842 * v8796)
   t91 = (v8849 ^ v8838)
   t92 = (v8860 ^ v8853)
   t93 = concat(0x0, ((v8874 == 0) ? 0x1 : 0x0))
   t94 = (v8891 ^ v8889)
   t95 = (v8904 * v8889)
   t96 = (v8915 >> 0x3c)
   t97 = (v8924 >> 0x20)
   t98 = (v8926 >> (zext<64>(extract<7:0>(v8917)) & 0x3f))
   t99 = (v8933 ^ v8911)
  t100 = (v8940 * v8889)
  t101 = (v8947 ^ v8838)
  t102 = (v8969 ^ v8951)
  t103 = concat(0x0, ((v8983 == 0) ? 0x1 : 0x0))
  t104 = (v9000 ^ v8998)
  t105 = (v9002 * v8998)
  t106 = (v9013 >> 0x3c)
  t107 = (v9022 >> 0x20)
  t108 = (v9024 >> (zext<64>(extract<7:0>(v9015)) & 0x3f))
  t109 = (v9031 ^ v9009)
  t110 = (v9038 * v8998)
  t111 = (v9045 ^ v8838)
  t112 = (v9056 ^ v9049)
  t113 = concat(0x0, ((v9070 == 0) ? 0x1 : 0x0))
  t114 = (v9083 | v8887)
  t115 = (v8996 | v9399)
  t116 = (v9464 | v9446)
  t117 = (v9478 * v9471)
  t118 = (v9524 + v9480)
  t119 = (v9534 * v2051)
  t120 = (v12838 >> 0x2)
  t121 = zext<?>(v12866)
  t122 = zext<?>(v12926)
  t123 = zext<?>(v12978)
  t124 = zext<?>(v13072)
  t125 = zext<?>(v13089)
  t126 = zext<?>(v13101)
  t127 = zext<?>(v13109)
  t128 = zext<?>(v13118)
  t129 = zext<?>(v13127)
  t130 = zext<?>(v13136)
  t131 = zext<?>(v13145)
  t132 = zext<?>(v13154)
  t133 = zext<?>(v13162)
  t134 = concat(extract<63:16>(v13004), extract<15:0>(v12926))
  t135 = zext<?>(v13204)
  t136 = zext<?>(v13207)
  t137 = zext<?>(v13215)
  t138 = concat(0x0, (((~(v13232) & ~(v13236)) == 1) ? 0x1 : 0x0))
  t139 = zext<?>(v13261)
  t140 = concat(extract<63:16>(v13004), (extract<15:0>(v12926) + zext<?>(v13242)))
  t141 = zext<?>(v13272)
  t142 = zext<?>(v13281)
  t143 = zext<?>(v13289)
  t144 = zext<?>(v13292)
  t145 = (v13333 - v13028)
  t146 = (v13335 + v13326)
  t147 = (v13351 + v13343)
  t148 = concat(extract<63:8>(v13163), 0x1)
  t149 = (v14376 - v14374)
  t150 = (v14378 + v14399)
  t151 = (v14348 - v14374)
  t152 = (v14399 + v14419)
  t153 = (v14438 - v14415)
  t154 = (v14367 + v14374)
  t155 = (v14454 + v14415)
  t156 = (v14462 + v14470)
  t157 = zext<?>(v14881)
  t158 = zext<?>(v14889)
  t159 = zext<?>(v14914)
  t160 = zext<?>(v14925)
  t161 = zext<?>(v15126)
  t162 = zext<?>(v15173)
  t163 = zext<?>(v15188)
  t164 = concat(extract<63:16>(v16135), extract<15:0>(v12926))
  t165 = zext<?>(v16163)
  t166 = concat(extract<63:16>(v16164), extract<15:0>(v12926))
  t167 = zext<?>(v16304)
  t168 = zext<?>(v16317)
  t169 = zext<?>(v16338)
  t170 = zext<?>(v16346)
  t171 = zext<?>(v16349)
  t172 = concat(extract<63:16>(v16350), (extract<15:0>(v16349) + zext<?>(v16361)))
  t173 = concat(extract<63:16>(v16305), (extract<15:0>(v12926) + zext<?>(v16377)))
  t174 = zext<?>(v16391)
  t175 = (v16421 + v16413)
  t176 = (v16413 + v14419)
  t177 = (v16431 - v16441)
  t178 = (v16404 + v9916)
  t179 = (v16459 + v16453)
  t180 = (v16509 + v16455)
  t181 = zext<?>(v16653)
  t182 = (v17391 | v8869)
  t183 = (v17393 | v9065)
  t184 = concat(0x0, ((v17463 == 1) ? 0x1 : 0x0))
  t185 = (v17473 ^ v17469)
  t186 = (v17475 * v17469)
  t187 = (v17486 >> 0x3c)
  t188 = (v17495 >> 0x20)
  t189 = (v17497 >> (zext<64>(extract<7:0>(v17488)) & 0x3f))
  t190 = zext<?>(v17511)
  t191 = (v17504 ^ v17482)
  t192 = (v17519 * v17469)
  t193 = (v17526 ^ v8838)
  t194 = (v17548 - v17383)
  t195 = (v17550 - v17447)
  t196 = (v17606 + v17558)
  t197 = (v17608 * v17512)
  t198 = (v17447 + v17645)
  t199 = (v17649 + v17383)
  t200 = (v17667 - v17645)
  t201 = (v17683 - v17651)
  t202 = (v17675 - v17693)
  t203 = (v17705 + v17697)
  t204 = (v17651 + v9838)
  t205 = (v17715 + v17693)
  t206 = (v17723 + v17735)
  t207 = (v17764 - v17471)
  t208 = (v17792 * v17766)
  t209 = (v17471 + v17810)
  t210 = (v18126 - v17814)
  t211 = (v18160 + v18151)
  t212 = (v18176 - v17810)
  t213 = (v18158 + v18186)
  t214 = (v18178 - v18186)
  t215 = zext<?>(v18680)
  t216 = zext<?>(v18688)
  t217 = zext<?>(v18707)
  t218 = zext<?>(v18718)
  t219 = zext<?>(v18802)
  t220 = zext<?>(v18985)
  t221 = zext<?>(v19032)
  t222 = zext<?>(v19051)
  t223 = zext<?>(v19066)
  t224 = zext<?>(v19324)
  t225 = zext<?>(v20658)
  t226 = zext<?>(v20783)
  t227 = zext<?>(v20891)
  t228 = zext<?>(v20920)
  t229 = zext<?>(v20929)
  t230 = zext<?>(v20937)
  t231 = zext<?>(v20940)
  t232 = concat(0x0, (((~(v20968) & ~(v20972)) == 1) ? 0x1 : 0x0))
  t233 = zext<?>(v20978)
  t234 = zext<?>(v20987)
  t235 = (v20988 << 0x1d)
  t236 = (v20964 | v20998)
  t237 = zext<?>(v21025)
  t238 = zext<?>(v21040)
  t239 = zext<?>(v21540)
  t240 = concat(extract<63:8>(v21538), 0x0)
  t241 = concat(extract<63:8>(v21541), 0x1)
  t242 = concat(extract<63:8>(v21541), (((~(v21586) & ~(v21590)) == 1) ? 0x1 : 0x0))
  t243 = concat(0x0, (((~(v21586) & ~(v21590)) == 1) ? 0x1 : 0x0))
  t244 = concat(0x0, ((v21730 == 1) ? 0x1 : 0x0))
  t245 = concat(0x0, ((((~(v20968) & ~(v20972)) == 1) ? 0x1 : 0x0) & ((v21730 == 1) ? 0x1 : 0x0)))
  t246 = concat(0x0, (((~(v21745) & ~(v21749)) == 1) ? 0x1 : 0x0))
  t247 = concat(0x0, ((((~(v21745) & ~(v21749)) == 1) ? 0x1 : 0x0) | ((((~(v20968) & ~(v20972)) == 1) ? 0x1 : 0x0) & ((v21730 == 1) ? 0x1 : 0x0))))
  t248 = concat(0x0, ((((~(v21586) & ~(v21590)) == 1) ? 0x1 : 0x0) + zext<?>(v21860)))
  t249 = concat(0x0, (((((~(v21586) & ~(v21590)) == 1) ? 0x1 : 0x0) + zext<?>(v21860)) - ((((~(v21745) & ~(v21749)) == 1) ? 0x1 : 0x0) | ((((~(v20968) & ~(v20972)) == 1) ? 0x1 : 0x0) & ((v21730 == 1) ? 0x1 : 0x0)))))
  t250 = zext<?>(v21883)
  t251 = (v21884 << 0x3a)
  t252 = (v21895 & v21893)
  t253 = (v21897 | v21886)
  t254 = (v22033 * v22031)
  t255 = (v22035 - v22039)
  t256 = (v22055 - v22039)
  t257 = (v22059 - v22051)
  t258 = (v22075 + v22067)
  t259 = (v22087 + v22051)
  t260 = (v22099 * v22039)
  t261 = (v22039 + v22091)
  t262 = (v22101 - v22091)
  t263 = -(v22121)
  t264 = (v22105 + v22135)
  t265 = (v22113 - v22135)
  t266 = (v22123 - v22135)
  t267 = (v22147 * v22163)
  t268 = (v22139 + v22165)
  t269 = (v22155 - v22165)
  t270 = (v22187 + v22169)
  t271 = (v22311 * v22163)
  t272 = (v22295 + v22319)
  t273 = (v22303 - v22319)
  t274 = (v22339 + v22323)
  t275 = (v23000 - v22998)
  t276 = (v23002 + v22991)
  t277 = (v23018 - v22998)
  t278 = (v23028 * v23020)
  t279 = (v23010 - v23030)
  t280 = (v23042 + v23034)
  t281 = (v22998 + v23030)
  t282 = (v23020 - v23030)
  t283 = (v23056 + v23052)
  t284 = (v23064 - v23052)
  t285 = concat(extract<63:8>(v23052), 0x1)
  t286 = zext<?>(v23213)
  t287 = zext<?>(v23218)
  t288 = zext<?>(v23297)
  t289 = zext<?>(v23302)
  t290 = zext<?>(v23359)
  t291 = zext<?>(v23364)
  t292 = zext<?>(v23414)
  t293 = zext<?>(v23419)
  t294 = (v23437 + v17530)
  t295 = zext<?>(v23474)
  t296 = zext<?>(v23477)
  t297 = zext<?>(v23486)
  t298 = zext<?>(v23495)
  t299 = zext<?>(v23500)
  t300 = zext<?>(v23509)
  t301 = (v23445 >> 0x20)
  t302 = zext<?>(v23564)
  t303 = zext<?>(v23573)
  t304 = zext<?>(v23582)
  t305 = zext<?>(v23587)
  t306 = zext<?>(v23596)
  t307 = (v23824 * v22880)
  t308 = (v23814 - v23832)
  t309 = (v23844 + v23836)
  t310 = (v23876 + v23832)
  t311 = (v23884 + v23854)
  t312 = (v23902 + v23900)
  t313 = (v23904 + v17745)
  t314 = (v24084 * v24082)
  t315 = (v24090 >> 0x20)
  t316 = (v24099 >> 0x3c)
  t317 = (v24092 >> (zext<64>(extract<7:0>(v24101)) & 0x3f))
  t318 = (v24086 ^ v24108)
  t319 = (v24128 * v24082)
  t320 = (v24135 ^ v24080)
  t321 = extract<63:56>(v2048)
  t322 = extract<55:48>(v2048)
  t323 = extract<47:40>(v2048)
  t324 = extract<39:32>(v2048)
  t325 = extract<31:24>(v2048)
  t326 = extract<23:16>(v2048)
  t327 = extract<15:8>(v2048)
  t328 = extract<63:56>(v2050)
  t329 = extract<55:48>(v2050)
  t330 = extract<47:40>(v2050)
  t331 = extract<39:32>(v2050)
  t332 = extract<31:24>(v2050)
  t333 = extract<23:16>(v2050)
  t334 = extract<15:8>(v2050)
  t335 = extract<63:56>(v2054)
  t336 = extract<55:48>(v2054)
  t337 = extract<47:40>(v2054)
  t338 = extract<39:32>(v2054)
  t339 = extract<31:24>(v2054)
  t340 = extract<23:16>(v2054)
  t341 = extract<15:8>(v2054)
  t342 = extract<63:56>(v2058)
  t343 = extract<55:48>(v2058)
  t344 = extract<47:40>(v2058)
  t345 = extract<39:32>(v2058)
  t346 = extract<31:24>(v2058)
  t347 = extract<23:16>(v2058)
  t348 = extract<15:8>(v2058)
  t349 = extract<63:56>(v2056)
  t350 = extract<55:48>(v2056)
  t351 = extract<47:40>(v2056)
  t352 = extract<39:32>(v2056)
  t353 = extract<31:24>(v2056)
  t354 = extract<23:16>(v2056)
  t355 = extract<15:8>(v2056)
  t356 = extract<63:56>(v2051)
  t357 = extract<55:48>(v2051)
  t358 = extract<47:40>(v2051)
  t359 = extract<39:32>(v2051)
  t360 = extract<31:24>(v2051)
  t361 = extract<23:16>(v2051)
  t362 = extract<15:8>(v2051)
  t363 = extract<63:56>(v2053)
  t364 = extract<55:48>(v2053)
  t365 = extract<47:40>(v2053)
  t366 = extract<39:32>(v2053)
  t367 = extract<31:24>(v2053)
  t368 = extract<23:16>(v2053)
  t369 = extract<15:8>(v2053)
  t370 = extract<63:56>(v2055)
  t371 = extract<55:48>(v2055)
  t372 = extract<47:40>(v2055)
  t373 = extract<39:32>(v2055)
  t374 = extract<31:24>(v2055)
  t375 = extract<23:16>(v2055)
  t376 = extract<15:8>(v2055)
  t377 = extract<63:56>(v2057)
  t378 = extract<55:48>(v2057)
  t379 = extract<47:40>(v2057)
  t380 = extract<39:32>(v2057)
  t381 = extract<31:24>(v2057)
  t382 = extract<23:16>(v2057)
  t383 = extract<15:8>(v2057)
  t384 = extract<63:56>(v2403)
  t385 = extract<55:48>(v2403)
  t386 = extract<47:40>(v2403)
  t387 = extract<39:32>(v2403)
  t388 = extract<31:24>(v2403)
  t389 = extract<23:16>(v2403)
  t390 = extract<15:8>(v2403)
  t391 = extract<63:56>(v2059)
  t392 = extract<55:48>(v2059)
  t393 = extract<47:40>(v2059)
  t394 = extract<39:32>(v2059)
  t395 = extract<31:24>(v2059)
  t396 = extract<23:16>(v2059)
  t397 = extract<15:8>(v2059)
  t398 = extract<63:56>(v2049)
  t399 = extract<55:48>(v2049)
  t400 = extract<47:40>(v2049)
  t401 = extract<39:32>(v2049)
  t402 = extract<31:24>(v2049)
  t403 = extract<23:16>(v2049)
  t404 = extract<15:8>(v2049)
  t405 = extract<63:56>(v2833)
  t406 = extract<55:48>(v2833)
  t407 = extract<47:40>(v2833)
  t408 = extract<39:32>(v2833)
  t409 = extract<31:24>(v2833)
  t410 = extract<23:16>(v2833)
  t411 = extract<15:8>(v2833)
  t412 = extract<63:56>(v2859)
  t413 = extract<55:48>(v2859)
  t414 = extract<47:40>(v2859)
  t415 = extract<39:32>(v2859)
  t416 = extract<31:24>(v2859)
  t417 = extract<23:16>(v2859)
  t418 = extract<15:8>(v2859)
  t419 = extract<63:56>(v3509)
  t420 = extract<55:48>(v3509)
  t421 = extract<47:40>(v3509)
  t422 = extract<39:32>(v3509)
  t423 = extract<31:24>(v3509)
  t424 = extract<23:16>(v3509)
  t425 = extract<15:8>(v3509)
  t426 = extract<63:56>(v4744)
  t427 = extract<55:48>(v4744)
  t428 = extract<47:40>(v4744)
  t429 = extract<39:32>(v4744)
  t430 = extract<31:24>(v4744)
  t431 = extract<23:16>(v4744)
  t432 = extract<15:8>(v4744)
  t433 = extract<63:56>(v4802)
  t434 = extract<55:48>(v4802)
  t435 = extract<47:40>(v4802)
  t436 = extract<39:32>(v4802)
  t437 = extract<31:24>(v4802)
  t438 = extract<23:16>(v4802)
  t439 = extract<15:8>(v4802)
  t440 = extract<63:56>(v4815)
  t441 = extract<55:48>(v4815)
  t442 = extract<47:40>(v4815)
  t443 = extract<39:32>(v4815)
  t444 = extract<31:24>(v4815)
  t445 = extract<23:16>(v4815)
  t446 = extract<15:8>(v4815)
  t447 = extract<63:56>(v4828)
  t448 = extract<55:48>(v4828)
  t449 = extract<47:40>(v4828)
  t450 = extract<39:32>(v4828)
  t451 = extract<31:24>(v4828)
  t452 = extract<23:16>(v4828)
  t453 = extract<15:8>(v4828)
  t454 = extract<63:56>(v4856)
  t455 = extract<55:48>(v4856)
  t456 = extract<47:40>(v4856)
  t457 = extract<39:32>(v4856)
  t458 = extract<31:24>(v4856)
  t459 = extract<23:16>(v4856)
  t460 = extract<15:8>(v4856)
  t461 = extract<63:56>(v4869)
  t462 = extract<55:48>(v4869)
  t463 = extract<47:40>(v4869)
  t464 = extract<39:32>(v4869)
  t465 = extract<31:24>(v4869)
  t466 = extract<23:16>(v4869)
  t467 = extract<15:8>(v4869)
  t468 = (v5014 - 0x1c)
  t469 = (extract<31:0>(v5027) + zext<?>(v5036))
  t470 = extract<63:56>(v5058)
  t471 = extract<55:48>(v5058)
  t472 = extract<47:40>(v5058)
  t473 = extract<39:32>(v5058)
  t474 = extract<31:24>(v5058)
  t475 = extract<23:16>(v5058)
  t476 = extract<15:8>(v5058)
  t477 = extract<63:56>(v5197)
  t478 = extract<55:48>(v5197)
  t479 = extract<47:40>(v5197)
  t480 = extract<39:32>(v5197)
  t481 = extract<31:24>(v5197)
  t482 = extract<23:16>(v5197)
  t483 = extract<15:8>(v5197)
  t484 = extract<31:0>(v5214)
  t485 = (v5252 & 0x7fff)
  t486 = (v5227 & 0x7fff)
  t487 = extract<63:56>(v5214)
  t488 = extract<55:48>(v5214)
  t489 = extract<47:40>(v5214)
  t490 = extract<39:32>(v5214)
  t491 = extract<31:24>(v5214)
  t492 = extract<23:16>(v5214)
  t493 = extract<15:8>(v5214)
  t494 = (v5301 >> 0xf)
  t495 = (v5315 & 0x7fff)
  t496 = (0x7fff & v5315)
  t497 = (v5315 << 0xf)
  t498 = (v5418 | v5271)
  t499 = (v5443 >> 0x1e)
  t500 = extract<7:0>(v5446)
  t501 = zext<?>(v5583)
  t502 = (v5584 << 0x1e)
  t503 = (v5426 & 0x3fffffff)
  t504 = (v5637 | v5587)
  t505 = extract<31:24>(v5645)
  t506 = extract<23:16>(v5645)
  t507 = extract<15:8>(v5645)
  t508 = extract<7:0>(v5645)
  t509 = (v6894 - 0x14)
  t510 = (extract<31:0>(v6905) + zext<?>(v6914))
  t511 = extract<63:56>(v6592)
  t512 = extract<55:48>(v6592)
  t513 = extract<47:40>(v6592)
  t514 = extract<39:32>(v6592)
  t515 = extract<31:24>(v6592)
  t516 = extract<23:16>(v6592)
  t517 = extract<15:8>(v6592)
  t518 = extract<63:56>(v6610)
  t519 = extract<55:48>(v6610)
  t520 = extract<47:40>(v6610)
  t521 = extract<39:32>(v6610)
  t522 = extract<31:24>(v6610)
  t523 = extract<23:16>(v6610)
  t524 = extract<15:8>(v6610)
  t525 = extract<63:56>(v6737)
  t526 = extract<55:48>(v6737)
  t527 = extract<47:40>(v6737)
  t528 = extract<39:32>(v6737)
  t529 = extract<31:24>(v6737)
  t530 = extract<23:16>(v6737)
  t531 = extract<15:8>(v6737)
  t532 = extract<63:56>(v7422)
  t533 = extract<55:48>(v7422)
  t534 = extract<47:40>(v7422)
  t535 = extract<39:32>(v7422)
  t536 = extract<31:24>(v7422)
  t537 = extract<23:16>(v7422)
  t538 = extract<15:8>(v7422)
  t539 = extract<63:56>(v7087)
  t540 = extract<55:48>(v7087)
  t541 = extract<47:40>(v7087)
  t542 = extract<39:32>(v7087)
  t543 = extract<31:24>(v7087)
  t544 = extract<23:16>(v7087)
  t545 = extract<15:8>(v7087)
  t546 = extract<63:56>(v7603)
  t547 = extract<55:48>(v7603)
  t548 = extract<47:40>(v7603)
  t549 = extract<39:32>(v7603)
  t550 = extract<31:24>(v7603)
  t551 = extract<23:16>(v7603)
  t552 = extract<15:8>(v7603)
  t553 = extract<31:0>(v7668)
  t554 = (v7781 - 0x4f9cc82b)
  t555 = (v7784 - 0x2dda35a4)
  t556 = (extract<31:0>(v7957) - 0xef1182b2)
  t557 = (v7964 - 0xf9feb2f0)
  t558 = extract<63:56>(v8540)
  t559 = extract<55:48>(v8540)
  t560 = extract<47:40>(v8540)
  t561 = extract<39:32>(v8540)
  t562 = extract<31:24>(v8540)
  t563 = extract<23:16>(v8540)
  t564 = extract<15:8>(v8540)
  t565 = extract<63:56>(v8869)
  t566 = extract<55:48>(v8869)
  t567 = extract<47:40>(v8869)
  t568 = extract<39:32>(v8869)
  t569 = extract<31:24>(v8869)
  t570 = extract<23:16>(v8869)
  t571 = extract<15:8>(v8869)
  t572 = extract<63:56>(v8800)
  t573 = extract<55:48>(v8800)
  t574 = extract<47:40>(v8800)
  t575 = extract<39:32>(v8800)
  t576 = extract<31:24>(v8800)
  t577 = extract<23:16>(v8800)
  t578 = extract<15:8>(v8800)
  t579 = extract<63:56>(v8838)
  t580 = extract<55:48>(v8838)
  t581 = extract<47:40>(v8838)
  t582 = extract<39:32>(v8838)
  t583 = extract<31:24>(v8838)
  t584 = extract<23:16>(v8838)
  t585 = extract<15:8>(v8838)
  t586 = extract<63:56>(v8978)
  t587 = extract<55:48>(v8978)
  t588 = extract<47:40>(v8978)
  t589 = extract<39:32>(v8978)
  t590 = extract<31:24>(v8978)
  t591 = extract<23:16>(v8978)
  t592 = extract<15:8>(v8978)
  t593 = extract<63:56>(v9065)
  t594 = extract<55:48>(v9065)
  t595 = extract<47:40>(v9065)
  t596 = extract<39:32>(v9065)
  t597 = extract<31:24>(v9065)
  t598 = extract<23:16>(v9065)
  t599 = extract<15:8>(v9065)
  t600 = extract<63:56>(v9598)
  t601 = extract<55:48>(v9598)
  t602 = extract<47:40>(v9598)
  t603 = extract<39:32>(v9598)
  t604 = extract<31:24>(v9598)
  t605 = extract<23:16>(v9598)
  t606 = extract<15:8>(v9598)
  t607 = extract<63:56>(v9851)
  t608 = extract<55:48>(v9851)
  t609 = extract<47:40>(v9851)
  t610 = extract<39:32>(v9851)
  t611 = extract<31:24>(v9851)
  t612 = extract<23:16>(v9851)
  t613 = extract<15:8>(v9851)
  t614 = extract<63:56>(v9864)
  t615 = extract<55:48>(v9864)
  t616 = extract<47:40>(v9864)
  t617 = extract<39:32>(v9864)
  t618 = extract<31:24>(v9864)
  t619 = extract<23:16>(v9864)
  t620 = extract<15:8>(v9864)
  t621 = extract<63:56>(v9916)
  t622 = extract<55:48>(v9916)
  t623 = extract<47:40>(v9916)
  t624 = extract<39:32>(v9916)
  t625 = extract<31:24>(v9916)
  t626 = extract<23:16>(v9916)
  t627 = extract<15:8>(v9916)
  t628 = extract<63:56>(v9942)
  t629 = extract<55:48>(v9942)
  t630 = extract<47:40>(v9942)
  t631 = extract<39:32>(v9942)
  t632 = extract<31:24>(v9942)
  t633 = extract<23:16>(v9942)
  t634 = extract<15:8>(v9942)
  t635 = extract<63:56>(v9955)
  t636 = extract<55:48>(v9955)
  t637 = extract<47:40>(v9955)
  t638 = extract<39:32>(v9955)
  t639 = extract<31:24>(v9955)
  t640 = extract<23:16>(v9955)
  t641 = extract<15:8>(v9955)
  t642 = extract<63:56>(v9968)
  t643 = extract<55:48>(v9968)
  t644 = extract<47:40>(v9968)
  t645 = extract<39:32>(v9968)
  t646 = extract<31:24>(v9968)
  t647 = extract<23:16>(v9968)
  t648 = extract<15:8>(v9968)
  t649 = (extract<31:0>(v12840) * 0xff06ff1f)
  t650 = (v12866 >> 0x11)
  t651 = extract<63:56>(v12927)
  t652 = extract<55:48>(v12927)
  t653 = extract<47:40>(v12927)
  t654 = extract<39:32>(v12927)
  t655 = extract<31:24>(v12926)
  t656 = extract<23:16>(v12926)
  t657 = extract<15:8>(v12926)
  t658 = extract<63:56>(v12867)
  t659 = extract<55:48>(v12867)
  t660 = extract<47:40>(v12867)
  t661 = extract<39:32>(v12867)
  t662 = extract<31:24>(v12866)
  t663 = extract<23:16>(v12866)
  t664 = extract<15:8>(v12866)
  t665 = (v12866 >> 0x10)
  t666 = extract<31:24>(v12978)
  t667 = extract<23:16>(v12978)
  t668 = extract<15:8>(v12978)
  t669 = (v12866 & 0x1ffff)
  t670 = extract<31:24>(v13072)
  t671 = extract<23:16>(v13072)
  t672 = extract<15:8>(v13072)
  t673 = (v12866 & 0x3e3c)
  t674 = (v13101 + v13101)
  t675 = (0x3e3c + v12866)
  t676 = -(v13109)
  t677 = (v13127 + v12866)
  t678 = (v13136 + 0x3e3c)
  t679 = (v13118 & 0x1ffff)
  t680 = extract<31:0>(v13196)
  t681 = (v13204 & 0x3efc)
  t682 = (v13145 & 0x1ffff)
  t683 = (v13215 - v13162)
  t684 = (v13162 - v13154)
  t685 = extract<31:0>((v13238 + (v13208 * 0x2)))
  t686 = (extract<31:0>(v13264) - v13261)
  t687 = (v13272 << 0x11)
  t688 = extract<31:0>((v13282 + v13216))
  t689 = (v13289 + 0x7df80000)
  t690 = extract<31:24>(v13292)
  t691 = extract<23:16>(v13292)
  t692 = extract<15:8>(v13292)
  t693 = extract<63:56>(v13363)
  t694 = extract<55:48>(v13363)
  t695 = extract<47:40>(v13363)
  t696 = extract<39:32>(v13363)
  t697 = extract<31:24>(v13363)
  t698 = extract<23:16>(v13363)
  t699 = extract<15:8>(v13363)
  t700 = extract<63:56>(v14378)
  t701 = extract<55:48>(v14378)
  t702 = extract<47:40>(v14378)
  t703 = extract<39:32>(v14378)
  t704 = extract<31:24>(v14378)
  t705 = extract<23:16>(v14378)
  t706 = extract<15:8>(v14378)
  t707 = extract<63:56>(v14419)
  t708 = extract<55:48>(v14419)
  t709 = extract<47:40>(v14419)
  t710 = extract<39:32>(v14419)
  t711 = extract<31:24>(v14419)
  t712 = extract<23:16>(v14419)
  t713 = extract<15:8>(v14419)
  t714 = extract<63:56>(v14474)
  t715 = extract<55:48>(v14474)
  t716 = extract<47:40>(v14474)
  t717 = extract<39:32>(v14474)
  t718 = extract<31:24>(v14474)
  t719 = extract<23:16>(v14474)
  t720 = extract<15:8>(v14474)
  t721 = (v12866 & 0x7fffde26)
  t722 = (v14881 + v14881)
  t723 = (v12866 + 0x1de26)
  t724 = (v14914 - v14889)
  t725 = extract<63:56>(v14926)
  t726 = extract<55:48>(v14926)
  t727 = extract<47:40>(v14926)
  t728 = extract<39:32>(v14926)
  t729 = extract<31:24>(v14925)
  t730 = extract<23:16>(v14925)
  t731 = extract<15:8>(v14925)
  t732 = extract<31:24>(v15126)
  t733 = extract<23:16>(v15126)
  t734 = extract<15:8>(v15126)
  t735 = extract<31:24>(v15173)
  t736 = extract<23:16>(v15173)
  t737 = extract<15:8>(v15173)
  t738 = (v14914 & 0x1ffff)
  t739 = extract<31:24>(v15188)
  t740 = extract<23:16>(v15188)
  t741 = extract<15:8>(v15188)
  t742 = extract<31:0>(v16153)
  t743 = extract<31:0>(v16182)
  t744 = (v14925 & 0x1ffff)
  t745 = extract<63:56>(v16318)
  t746 = extract<55:48>(v16318)
  t747 = extract<47:40>(v16318)
  t748 = extract<39:32>(v16318)
  t749 = extract<31:24>(v16317)
  t750 = extract<23:16>(v16317)
  t751 = extract<15:8>(v16317)
  t752 = (v15173 >> 0x10)
  t753 = extract<31:0>((v16339 + (v16305 * 0x2)))
  t754 = (v16346 & 0x50bb)
  t755 = (v15188 - v16317)
  t756 = (v15188 - v15173)
  t757 = (extract<31:0>(v16383) - extract<31:0>(v16367))
  t758 = extract<63:56>(v16517)
  t759 = extract<55:48>(v16517)
  t760 = extract<47:40>(v16517)
  t761 = extract<39:32>(v16517)
  t762 = extract<31:24>(v16517)
  t763 = extract<23:16>(v16517)
  t764 = extract<15:8>(v16517)
  t765 = (v16391 << 0x11)
  t766 = extract<63:56>(v16654)
  t767 = extract<55:48>(v16654)
  t768 = extract<47:40>(v16654)
  t769 = extract<39:32>(v16654)
  t770 = extract<31:24>(v16653)
  t771 = extract<23:16>(v16653)
  t772 = extract<15:8>(v16653)
  t773 = (extract<31:0>(v17467) & 0x1)
  t774 = extract<63:56>(v17530)
  t775 = extract<55:48>(v17530)
  t776 = extract<47:40>(v17530)
  t777 = extract<39:32>(v17530)
  t778 = extract<31:24>(v17530)
  t779 = extract<23:16>(v17530)
  t780 = extract<15:8>(v17530)
  t781 = extract<63:56>(v17512)
  t782 = extract<55:48>(v17512)
  t783 = extract<47:40>(v17512)
  t784 = extract<39:32>(v17512)
  t785 = extract<31:24>(v17511)
  t786 = extract<23:16>(v17511)
  t787 = extract<15:8>(v17511)
  t788 = extract<63:56>(v17745)
  t789 = extract<55:48>(v17745)
  t790 = extract<47:40>(v17745)
  t791 = extract<39:32>(v17745)
  t792 = extract<31:24>(v17745)
  t793 = extract<23:16>(v17745)
  t794 = extract<15:8>(v17745)
  t795 = extract<63:56>(v17792)
  t796 = extract<55:48>(v17792)
  t797 = extract<47:40>(v17792)
  t798 = extract<39:32>(v17792)
  t799 = extract<63:56>(v18210)
  t800 = extract<55:48>(v18210)
  t801 = extract<47:40>(v18210)
  t802 = extract<39:32>(v18210)
  t803 = extract<31:24>(v18210)
  t804 = extract<23:16>(v18210)
  t805 = extract<15:8>(v18210)
  t806 = (v12866 & 0xbbde26)
  t807 = (v18680 + v18680)
  t808 = (v12866 + 0x10bbde26)
  t809 = (v18707 - v18688)
  t810 = (v12866 & 0x1fffffff)
  t811 = extract<31:24>(v18802)
  t812 = extract<23:16>(v18802)
  t813 = extract<15:8>(v18802)
  t814 = extract<31:24>(v18985)
  t815 = extract<23:16>(v18985)
  t816 = extract<15:8>(v18985)
  t817 = extract<63:56>(v19033)
  t818 = extract<55:48>(v19033)
  t819 = extract<47:40>(v19033)
  t820 = extract<39:32>(v19033)
  t821 = extract<31:24>(v19032)
  t822 = extract<23:16>(v19032)
  t823 = extract<15:8>(v19032)
  t824 = (v18707 & 0x1fffffff)
  t825 = extract<31:24>(v19051)
  t826 = extract<23:16>(v19051)
  t827 = extract<15:8>(v19051)
  t828 = (v18718 & 0x1fffffff)
  t829 = extract<63:56>(v19067)
  t830 = extract<55:48>(v19067)
  t831 = extract<47:40>(v19067)
  t832 = extract<39:32>(v19067)
  t833 = extract<31:24>(v19066)
  t834 = extract<23:16>(v19066)
  t835 = extract<15:8>(v19066)
  t836 = (v12866 >> 0x1d)
  t837 = extract<63:56>(v19325)
  t838 = extract<55:48>(v19325)
  t839 = extract<47:40>(v19325)
  t840 = extract<39:32>(v19325)
  t841 = extract<31:24>(v19324)
  t842 = extract<23:16>(v19324)
  t843 = extract<15:8>(v19324)
  t844 = (v19324 & 0x1fffffff)
  t845 = extract<31:24>(v20658)
  t846 = extract<23:16>(v20658)
  t847 = extract<15:8>(v20658)
  t848 = extract<7:0>(v20658)
  t849 = (v12866 >> 0x1c)
  t850 = extract<31:24>(v20891)
  t851 = extract<23:16>(v20891)
  t852 = extract<15:8>(v20891)
  t853 = (v19051 - v19032)
  t854 = ((v19324 + 0x2) + zext<?>(v20912))
  t855 = (v19032 >> 0x1c)
  t856 = extract<31:0>((v20930 + (v20881 * 0x2)))
  t857 = (v20937 & 0x5)
  t858 = extract<31:24>(v20940)
  t859 = extract<23:16>(v20940)
  t860 = extract<15:8>(v20940)
  t861 = (v19066 - v19051)
  t862 = (v20920 - extract<31:0>(v20974))
  t863 = (v20978 - v20940)
  t864 = extract<63:56>(v21005)
  t865 = extract<55:48>(v21005)
  t866 = extract<47:40>(v21005)
  t867 = extract<39:32>(v21005)
  t868 = extract<31:24>(v21005)
  t869 = extract<23:16>(v21005)
  t870 = extract<15:8>(v21005)
  t871 = (v20920 & 0x1fffffff)
  t872 = extract<31:24>(v21025)
  t873 = extract<23:16>(v21025)
  t874 = extract<15:8>(v21025)
  t875 = (v20987 & 0x1fffffff)
  t876 = extract<31:24>(v21040)
  t877 = extract<23:16>(v21040)
  t878 = extract<15:8>(v21040)
  t879 = extract<31:0>((0x50ba0000 + (v21538 + v21536)))
  t880 = extract<31:24>((0x50ba0000 + (v21538 + v21536)))
  t881 = extract<23:16>((0x50ba0000 + (v21538 + v21536)))
  t882 = extract<15:8>((0x50ba0000 + (v21538 + v21536)))
  t883 = (v19324 - v20658)
  t884 = extract<31:24>((v20940 + extract<31:0>(v20974)))
  t885 = extract<23:16>((v20940 + extract<31:0>(v20974)))
  t886 = extract<15:8>((v20940 + extract<31:0>(v20974)))
  t887 = (v20940 + extract<31:0>(v20974))
  t888 = (v21040 - v21025)
  t889 = (v21025 - v20891)
  t890 = (((((~(v21586) & ~(v21590)) == 1) ? 0x1 : 0x0) + zext<?>(v21860)) - ((((~(v21745) & ~(v21749)) == 1) ? 0x1 : 0x0) | ((((~(v20968) & ~(v20972)) == 1) ? 0x1 : 0x0) & ((v21730 == 1) ? 0x1 : 0x0))))
  t891 = zext<?>(v21882)
  t892 = extract<63:56>(v22676)
  t893 = extract<55:48>(v22676)
  t894 = extract<47:40>(v22676)
  t895 = extract<39:32>(v22676)
  t896 = extract<31:24>(v22676)
  t897 = extract<23:16>(v22676)
  t898 = extract<15:8>(v22676)
  t899 = extract<63:56>(v22689)
  t900 = extract<55:48>(v22689)
  t901 = extract<47:40>(v22689)
  t902 = extract<39:32>(v22689)
  t903 = extract<31:24>(v22689)
  t904 = extract<23:16>(v22689)
  t905 = extract<15:8>(v22689)
  t906 = extract<63:56>(v22191)
  t907 = extract<55:48>(v22191)
  t908 = extract<47:40>(v22191)
  t909 = extract<39:32>(v22191)
  t910 = extract<31:24>(v22191)
  t911 = extract<23:16>(v22191)
  t912 = extract<15:8>(v22191)
  t913 = extract<63:56>(v22713)
  t914 = extract<55:48>(v22713)
  t915 = extract<47:40>(v22713)
  t916 = extract<39:32>(v22713)
  t917 = extract<31:24>(v22713)
  t918 = extract<23:16>(v22713)
  t919 = extract<15:8>(v22713)
  t920 = extract<63:56>(v22343)
  t921 = extract<55:48>(v22343)
  t922 = extract<47:40>(v22343)
  t923 = extract<39:32>(v22343)
  t924 = extract<31:24>(v22343)
  t925 = extract<23:16>(v22343)
  t926 = extract<15:8>(v22343)
  t927 = extract<63:56>(v23092)
  t928 = extract<55:48>(v23092)
  t929 = extract<47:40>(v23092)
  t930 = extract<39:32>(v23092)
  t931 = extract<31:24>(v23092)
  t932 = extract<23:16>(v23092)
  t933 = extract<15:8>(v23092)
  t934 = (0xcb9acd46 * v17511)
  t935 = (v23213 + 0xd8c36414)
  t936 = extract<31:24>(v23218)
  t937 = extract<23:16>(v23218)
  t938 = extract<15:8>(v23218)
  t939 = (0x869822eb * v17511)
  t940 = (v23297 + 0x5d6a7272)
  t941 = extract<31:24>(v23302)
  t942 = extract<23:16>(v23302)
  t943 = extract<15:8>(v23302)
  t944 = extract<7:0>(v23302)
  t945 = (0x1222aebd * v17511)
  t946 = (v23359 + 0xbf2e1542)
  t947 = extract<31:24>(v23364)
  t948 = extract<23:16>(v23364)
  t949 = extract<15:8>(v23364)
  t950 = (0x4e530772 * v17511)
  t951 = (v23414 + 0xc149b739)
  t952 = extract<31:24>(v23419)
  t953 = extract<23:16>(v23419)
  t954 = extract<15:8>(v23419)
  t955 = extract<7:0>(v23419)
  t956 = extract<31:0>(v23445)
  t957 = (v23474 - 0xe4cb1b0d)
  t958 = (v23477 - 0x5e2eddd0)
  t959 = (v23486 * v17511)
  t960 = (v23495 + 0x5e2eddd0)
  t961 = (v23500 + 0xe4cb1b0d)
  t962 = extract<31:24>(v23509)
  t963 = extract<23:16>(v23509)
  t964 = extract<15:8>(v23509)
  t965 = (extract<31:0>(v23557) - 0x7ef4d9a3)
  t966 = (v23564 - 0x7917ed01)
  t967 = (v23573 * v17511)
  t968 = (v23582 + 0x7917ed01)
  t969 = (v23587 + 0x7ef4d9a3)
  t970 = extract<31:24>(v23596)
  t971 = extract<23:16>(v23596)
  t972 = extract<15:8>(v23596)
  t973 = extract<7:0>(v23596)
  t974 = extract<63:56>(v23958)
  t975 = extract<55:48>(v23958)
  t976 = extract<47:40>(v23958)
  t977 = extract<39:32>(v23958)
  t978 = extract<31:24>(v23958)
  t979 = extract<23:16>(v23958)
  t980 = extract<15:8>(v23958)
  t981 = extract<63:56>(v23966)
  t982 = extract<55:48>(v23966)
  t983 = extract<47:40>(v23966)
  t984 = extract<39:32>(v23966)
  t985 = extract<31:24>(v23966)
  t986 = extract<23:16>(v23966)
  t987 = extract<15:8>(v23966)
  t988 = extract<63:56>(v23998)
  t989 = extract<55:48>(v23998)
  t990 = extract<47:40>(v23998)
  t991 = extract<39:32>(v23998)
  t992 = extract<31:24>(v23998)
  t993 = extract<23:16>(v23998)
  t994 = extract<15:8>(v23998)
  t995 = -(v24115)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1402186c0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14223861a: mov rbp, rsp
    rbp = v2796;

    // 0x142238629: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x142238635: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x142238641: mov rax, qword ptr [r12 + 0x1a8]
    rax = v2757;

    // 0x14223865d: sub r13, rdi
    r13 = t1;

    // 0x1422386ab: lea rcx, [r8 + r9]
    rcx = v2907;

    // 0x1422386af: add r9, r8
    r9 = v2907;

    // 0x1422386b5: mov r10, r8
    r10 = v2907;

    // 0x142238726: mov r15, r9
    r15 = v3059;

    // 0x142238730: mov rcx, r15
    rcx = v3114;

    // 0x142238737: mov r10, r15
    r10 = v3114;

    // 0x142238755: mov r14, r9
    r14 = v3059;

    // 0x14223875f: mov rcx, r14
    rcx = v3172;

    // 0x142238766: mov r15, r14
    r15 = v3172;

    // 0x142238791: mov r15, r9
    r15 = v3059;

    // 0x14223879b: mov rcx, r15
    rcx = v3239;

    // 0x1422387a6: mov r12, r15
    r12 = v3239;

    // 0x1422387d8: mov rcx, r9
    rcx = v3315;

    // 0x1422387df: mov r12, r9
    r12 = v3315;

    // 0x142238813: lea rcx, [rdi + r13]
    rcx = t2;

    // 0x142238837: mov r8, r9
    r8 = v3446;

    // 0x142238848: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2833;

    // 0x14223884c: sub r9, rsi
    r9 = t3;

    // 0x14223884f: add rdi, r9
    rdi = t4;

    // 0x142238852: sub rdi, rcx
    rdi = v3473;

    // 0x142238855: add rdx, rsi
    rdx = t5;

    // 0x142238858: add rdx, rcx
    rdx = v3489;

    // 0x14223885b: imul rdi, r8
    rdi = v3481;

    // 0x14223885f: add rdx, rdi
    rdx = t6;

    // 0x142238873: mov r11, rax
    r11 = v2846;

    // 0x142238890: mov r13, rdi
    r13 = v3566;

    // 0x1422388b7: mov rax, qword ptr [rbp - 0x10]
    rax = v2818;

    // 0x1422388bb: mov r8, rax
    r8 = v3613;

    // 0x1422388c5: mov rcx, r8
    rcx = v3624;

    // 0x1422388cc: mov rdx, r8
    rdx = v3624;

    // 0x1422388e7: mov r8, rax
    r8 = v3613;

    // 0x1422388f1: mov rcx, r8
    rcx = v3675;

    // 0x1422388f8: mov r10, r8
    r10 = v3675;

    // 0x142238923: mov rbx, rax
    rbx = v3613;

    // 0x14223892d: mov rcx, rbx
    rcx = v3742;

    // 0x142238934: mov r8, rbx
    r8 = v3742;

    // 0x142238956: mov rbx, rax
    rbx = v3613;

    // 0x142238960: mov rcx, rbx
    rcx = v3811;

    // 0x142238967: mov r14, rbx
    r14 = v3811;

    // 0x1422389a3: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2673;

    // 0x1422389a7: mov rdx, qword ptr [rcx + 0x1a0]
    rdx = v2742;

    // 0x1422389b8: mov r8, rdx
    r8 = v3903;

    // 0x1422389c2: mov rcx, r8
    rcx = v3916;

    // 0x1422389c9: mov r10, r8
    r10 = v3916;

    // 0x1422389dd: mov r12, rdx
    r12 = v3903;

    // 0x1422389e7: mov rcx, r12
    rcx = v3956;

    // 0x1422389ee: mov rsi, r12
    rsi = v3956;

    // 0x142238a0d: mov rax, qword ptr [rbp - 0x60]
    rax = v3598;

    // 0x142238a37: mov r14, rdx
    r14 = v3903;

    // 0x142238a41: mov rcx, r14
    rcx = v4073;

    // 0x142238a48: mov r12, r14
    r12 = v4073;

    // 0x142238a7e: mov r12, rdx
    r12 = v3903;

    // 0x142238a88: mov rcx, r12
    rcx = v4161;

    // 0x142238a8f: mov r13, r12
    r13 = v4161;

    // 0x142238acf: mov r12, rdx
    r12 = v3903;

    // 0x142238ad9: mov rcx, r12
    rcx = v4261;

    // 0x142238ae0: mov r14, r12
    r14 = v4261;

    // 0x142238af4: mov r13, rdx
    r13 = v3903;

    // 0x142238afe: mov rcx, r13
    rcx = v4301;

    // 0x142238b05: mov r8, r13
    r8 = v4301;

    // 0x142238b3d: mov r14, rdx
    r14 = v3903;

    // 0x142238b4e: mov rcx, r14
    rcx = v4397;

    // 0x142238b55: mov r12, r14
    r12 = v4397;

    // 0x142238b8f: mov rcx, rdx
    rcx = v4469;

    // 0x142238b96: mov r12, rdx
    r12 = v4469;

    // 0x142238bf9: or rcx, rdi
    rcx = v4613;

    // 0x142238c00: or r8, r15
    r8 = v3547;

    // 0x142238c03: or r8, qword ptr [rbp - 0x48]
    r8 = v4640;

    // 0x142238c07: mov rsi, rcx
    rsi = v4626;

    // 0x142238c11: or r8, rcx
    r8 = v4647;

    // 0x142238c1e: imul rcx, r8
    rcx = v4674;

    // 0x142238c33: or r8, rsi
    r8 = v4690;

    // 0x142238c47: imul rcx, r8
    rcx = v4710;

    // 0x142238c62: imul rcx, r8
    rcx = v4726;

    // 0x142238c73: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2673;

    // 0x142238c77: imul rdx, qword ptr [rcx + 0xf8]
    rdx = v2053;

    // 0x142238ca4: mov rdx, qword ptr [rcx]
    rdx = v2710;

    // 0x142238cae: mov rdx, qword ptr [rcx + 8]
    rdx = v2048;

    // 0x142238cb9: mov r14, qword ptr [rcx + 0x30]
    r14 = v2050;

    // 0x142238cc4: mov rdx, qword ptr [rcx + 0x50]
    rdx = v2054;

    // 0x142238ccf: mov rdx, qword ptr [rcx + 0xc0]
    rdx = v2390;

    // 0x142238cdd: mov r10, qword ptr [rcx + 0xe8]
    r10 = v2051;

    // 0x142238ce4: mov rdx, qword ptr [rcx + 0x158]
    rdx = v2059;

    // 0x142238cf2: mov rdx, qword ptr [rcx + 0x170]
    rdx = v2049;

    // 0x142238d0a: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3509;

    // 0x142238d19: sub rdx, rcx
    rdx = v4888;

    // 0x142238d1c: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3412;

    // 0x142238d2b: mov rsi, r12
    rsi = v4904;

    // 0x142238d2e: sub rsi, rcx
    rsi = v4906;

    // 0x142238d31: add rcx, rdx
    rcx = v4900;

    // 0x142238d34: sub rsi, rdx
    rsi = v4908;

    // 0x142238d37: mov r13, qword ptr [rbp - 0xb8]
    r13 = v3446;

    // 0x142238d3e: imul rsi, r13
    rsi = v4924;

    // 0x142238d63: mov rdx, rsi
    rdx = v4960;

    // 0x142238d69: mov r11, qword ptr [rbp - 0x20]
    r11 = v2859;

    // 0x142238d6d: add r11, rdx
    r11 = t7;

    // 0x142238d74: sub r9, rcx
    r9 = t8;

    // 0x142238d77: sub r9, r11
    r9 = v4986;

    // 0x142238d7a: add r9, rsi
    r9 = t9;

    // 0x142238d7d: lea rsi, [r10 + 0x1c]
    rsi = t10;

    // 0x142238d8b: and rdi, rsi
    rdi = t11;

    // 0x142238d8e: mov rsi, r9
    rsi = v5002;

    // 0x142238d91: imul rsi, r13
    rsi = v5021;

    // 0x142238d95: shr r10, 0x21
    r10 = t12;

    // 0x142238d9d: adc r10d, 0
    r10 = t13;

    // 0x142238da1: shl r10, 0x21
    r10 = t14;

    // 0x142238da5: or r10, rdi
    r10 = t15;

    // 0x142238da8: mov rax, qword ptr [rbp - 0x68]
    rax = v2833;

    // 0x142238dac: sub rdx, rax
    rdx = t16;

    // 0x142238daf: add rdx, r10
    rdx = t17;

    // 0x142238db9: sub rdx, rsi
    rdx = t18;

    // 0x142238dbc: sub rdx, r11
    rdx = v5094;

    // 0x142238dbf: add rcx, rax
    rcx = t19;

    // 0x142238dc2: add rcx, r11
    rcx = v5110;

    // 0x142238dc5: sub r9, rsi
    r9 = t20;

    // 0x142238dc8: add rcx, rsi
    rcx = t21;

    // 0x142238dd0: sub r9, rdx
    r9 = v5126;

    // 0x142238dd3: add rcx, rdx
    rcx = v5134;

    // 0x142238dd6: mov r11, qword ptr [rbp - 0x60]
    r11 = v3598;

    // 0x142238dde: add rcx, r9
    rcx = v5154;

    // 0x142238dee: or r15, r11
    r15 = v3547;

    // 0x142238df1: mov rax, r12
    rax = v4904;

    // 0x142238df4: sub rax, r10
    rax = t22;

    // 0x142238df7: imul rax, r15
    rax = v5189;

    // 0x142238e0c: imul rbx, r14
    rbx = t23;

    // 0x142238e14: lea r9d, [rcx + rbx]
    r9 = t24;

    // 0x142238e18: mov rdi, rcx
    rdi = v5178;

    // 0x142238e1b: mov r14d, r9d
    r14 = t24;

    // 0x142238e1e: sub r9d, eax
    r9 = t24;

    // 0x142238e21: sub r9d, eax
    r9 = t24;

    // 0x142238e29: mov esi, ebx
    rsi = t25;

    // 0x142238e2b: and esi, ecx
    rsi = t26;

    // 0x142238e2d: and r14d, ecx
    r14 = t27;

    // 0x142238e30: and r9d, ecx
    r9 = t28;

    // 0x142238e36: mov r15, rdi
    r15 = v5230;

    // 0x142238e41: mov r10d, ebx
    r10 = t29;

    // 0x142238e4b: shr r10d, 0xf
    r10 = t30;

    // 0x142238e4f: lea r11d, [r8 + r10]
    r11 = t30;

    // 0x142238e53: and r10d, ecx
    r10 = t31;

    // 0x142238e6e: add r11d, edx
    r11 = t30;

    // 0x142238e71: mov r12d, r11d
    r12 = t30;

    // 0x142238e74: and r12d, ecx
    r12 = t32;

    // 0x142238e77: sub r11d, edi
    r11 = t30;

    // 0x142238e7a: sub r11d, esi
    r11 = t30;

    // 0x142238e7d: and ecx, r11d
    rcx = t33;

    // 0x142238e80: shl r11d, 0xf
    r11 = t34;

    // 0x142238e84: or r11d, r9d
    r11 = t35;

    // 0x142238e8e: mov r9d, ebx
    r9 = t36;

    // 0x142238e91: shr r9d, 0x1e
    r9 = t37;

    // 0x142238e9c: seta r10b
    r10 = t38;

    // 0x142238eb8: seta cl
    rcx = t39;

    // 0x142238ed2: add r9b, r14b
    r9 = t40;

    // 0x142238ed5: add r9b, dl
    r9 = t40;

    // 0x142238ed8: sub r9b, sil
    r9 = t40;

    // 0x142238edb: movzx eax, r9b
    rax = t41;

    // 0x142238edf: shl eax, 0x1e
    rax = t42;

    // 0x142238eec: mov r9, qword ptr [rbp - 0x38]
    r9 = v2820;

    // 0x142238ef0: mov rdi, r9
    rdi = v5597;

    // 0x142238ef3: xor rdi, rsi
    rdi = v5595;

    // 0x142238efa: mov rcx, rdi
    rcx = v5608;

    // 0x142238f01: mov rdx, rdi
    rdx = v5608;

    // 0x142238f0b: and r11d, 0x3fffffff
    r11 = t43;

    // 0x142238f12: or r11d, eax
    r11 = t44;

    // 0x142238f20: mov rax, r9
    rax = v5597;

    // 0x142238f2d: xor rax, rsi
    rax = v5673;

    // 0x142238f34: mov rcx, rax
    rcx = v5682;

    // 0x142238f3b: mov r14, rax
    r14 = v5682;

    // 0x142238f66: mov rdi, r9
    rdi = v5597;

    // 0x142238f69: xor rdi, rsi
    rdi = v5738;

    // 0x142238f70: mov rcx, rdi
    rcx = v5749;

    // 0x142238f77: mov rdx, rdi
    rdx = v5749;

    // 0x142238f95: mov rdi, r9
    rdi = v5597;

    // 0x142238f98: xor rdi, rsi
    rdi = v5796;

    // 0x142238f9f: mov rcx, rdi
    rcx = v5807;

    // 0x142238fa6: mov r8, rdi
    r8 = v5807;

    // 0x142238fe1: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3412;

    // 0x142238fe5: mov rdi, rsi
    rdi = v5881;

    // 0x142238ff3: mov r11, r13
    r11 = v4932;

    // 0x142238ff9: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3537;

    // 0x142239022: add r8, rbx
    r8 = v5923;

    // 0x14223902c: imul r8, rdx
    r8 = v5925;

    // 0x142239030: mov r12, r8
    r12 = v5946;

    // 0x142239042: mov r8, rdx
    r8 = v5977;

    // 0x142239045: mov rax, rsi
    rax = v5881;

    // 0x14223906f: mov rdx, r9
    rdx = v5597;

    // 0x142239072: mov rsi, r9
    rsi = v5597;

    // 0x142239075: xor rdx, rax
    rdx = v6015;

    // 0x14223907c: mov rcx, rdx
    rcx = v6028;

    // 0x142239083: mov r9, rdx
    r9 = v6028;

    // 0x14223909b: mov rsi, r8
    rsi = v5979;

    // 0x1422390c6: mov rax, qword ptr [rbp - 0x10]
    rax = v2818;

    // 0x1422390ca: mov r9, rax
    r9 = v6113;

    // 0x1422390e3: add r9, r15
    r9 = v6121;

    // 0x1422390e6: add r15, rax
    r15 = v6113;

    // 0x1422390fa: mov rcx, rax
    rcx = v6160;

    // 0x142239101: mov r14, rax
    r14 = v6160;

    // 0x142239120: mov rax, qword ptr [rbp - 0x70]
    rax = v3566;

    // 0x142239127: sub rbx, r10
    rbx = v6207;

    // 0x142239145: sub r14, r8
    r14 = v6271;

    // 0x14223915e: mov rdi, rbx
    rdi = v6236;

    // 0x142239161: sub rdi, r14
    rdi = v6303;

    // 0x14223916e: mov r11, qword ptr [rbp - 0x108]
    r11 = v3903;

    // 0x14223917c: mov rsi, r11
    rsi = v6324;

    // 0x142239183: mov rdx, r11
    rdx = v6324;

    // 0x1422391ae: sub rbx, r8
    rbx = v6394;

    // 0x1422391b1: sub rbx, rax
    rbx = v6402;

    // 0x1422391bc: sub rbx, rcx
    rbx = v6410;

    // 0x1422391cc: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v5885;

    // 0x1422391d3: add rdx, qword ptr [rbp - 0x88]
    rdx = v4789;

    // 0x1422391e1: add rdx, r10
    rdx = v6450;

    // 0x1422391e4: add rdx, r14
    rdx = v6458;

    // 0x1422391e7: add rdx, rcx
    rdx = v6466;

    // 0x1422391ff: add rcx, rax
    rcx = v6484;

    // 0x142239210: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4938;

    // 0x142239229: add rdx, qword ptr [rbp - 0xe8]
    rdx = v4802;

    // 0x142239230: mov r12, qword ptr [rbp - 0x10]
    r12 = v6254;

    // 0x142239234: mov r8, r12
    r8 = v6537;

    // 0x142239237: mov r11, qword ptr [rbp - 0x20]
    r11 = v5933;

    // 0x14223923b: or r8, r11
    r8 = v6541;

    // 0x14223923e: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4007;

    // 0x142239242: or r8, rcx
    r8 = v6543;

    // 0x142239245: mov rbx, qword ptr [rbp - 0x100]
    rbx = v4626;

    // 0x14223924c: or r8, rbx
    r8 = v6552;

    // 0x14223924f: mov r10, qword ptr [rbp - 0x38]
    r10 = v6065;

    // 0x142239253: or r8, r10
    r8 = v6561;

    // 0x142239256: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3412;

    // 0x14223925a: mov r14, rsi
    r14 = v6577;

    // 0x14223925d: or r14, r8
    r14 = v6570;

    // 0x142239260: imul r14, rdx
    r14 = v6529;

    // 0x142239264: add r14, rax
    r14 = v6588;

    // 0x142239271: imul rdi, qword ptr [rbp - 0xc8]
    rdi = t45;

    // 0x142239279: imul rdi, qword ptr [rbp - 0xf8]
    rdi = v6602;

    // 0x142239281: add rdi, qword ptr [rbp - 0xc0]
    rdi = t46;

    // 0x14223929b: add rax, r9
    rax = v6624;

    // 0x14223929e: sub r15, r9
    r15 = v6143;

    // 0x1422392a1: imul r15, r8
    r15 = v6636;

    // 0x1422392a5: add r15, rax
    r15 = v6644;

    // 0x1422392ac: mov r9, r12
    r9 = v6537;

    // 0x1422392af: mov rax, r12
    rax = v6537;

    // 0x1422392b2: mov r8, qword ptr [rbp - 0xf0]
    r8 = v4828;

    // 0x1422392cb: add rdx, r8
    rdx = v6671;

    // 0x1422392d8: imul rsi, r8
    rsi = t47;

    // 0x1422392ea: add rsi, r15
    rsi = v6693;

    // 0x1422392f1: mov r12, rcx
    r12 = v6550;

    // 0x1422392f4: add rdx, rsi
    rdx = v6683;

    // 0x1422392f7: sub r15, rsi
    r15 = v6699;

    // 0x1422392fe: add r15, rdx
    r15 = v6717;

    // 0x14223930b: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v5983;

    // 0x142239324: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6000;

    // 0x142239328: add rcx, rax
    rcx = v6755;

    // 0x14223932b: add r13, rax
    r13 = v6755;

    // 0x14223932e: mov rax, r10
    rax = v6568;

    // 0x142239331: or rax, r11
    rax = v6541;

    // 0x142239334: mov rsi, rcx
    rsi = v6761;

    // 0x142239337: mov r10, rcx
    r10 = v6761;

    // 0x14223933e: mov r8, r12
    r8 = v6715;

    // 0x142239341: mov r11, r12
    r11 = v6715;

    // 0x142239344: or r8, r9
    r8 = v6667;

    // 0x142239347: mov rcx, r9
    rcx = v6667;

    // 0x14223934a: sub r13, rsi
    r13 = v6769;

    // 0x142239351: mov r12, qword ptr [rbp - 0x140]
    r12 = v2924;

    // 0x142239358: add rdx, r12
    rdx = v6819;

    // 0x14223935b: add rdx, rsi
    rdx = v6790;

    // 0x14223935e: mov r8, r10
    r8 = v6788;

    // 0x142239361: sub r8, rsi
    r8 = v6837;

    // 0x142239364: add rdx, r13
    rdx = v6815;

    // 0x142239367: sub r8, r13
    r8 = v6839;

    // 0x14223936e: mov r13, rbx
    r13 = v6559;

    // 0x142239371: add r8, rdx
    r8 = v6847;

    // 0x142239378: mov r8, qword ptr [rbp - 0x110]
    r8 = v4856;

    // 0x14223937f: lea rdx, [r8 + 0x14]
    rdx = t48;

    // 0x14223938d: and rdx, rsi
    rdx = t49;

    // 0x142239390: mov rsi, r8
    rsi = v6888;

    // 0x142239393: mov r10, r8
    r10 = v6888;

    // 0x142239396: shr rsi, 0x24
    rsi = t50;

    // 0x14223939e: adc esi, 0
    rsi = t51;

    // 0x1422393a1: mov r8, qword ptr [rbp - 0xe0]
    r8 = v5058;

    // 0x1422393a8: mov r9, qword ptr [rbp - 0xd8]
    r9 = v5197;

    // 0x1422393af: mov ebx, dword ptr [rbp - 0x74]
    rbx = t44;

    // 0x1422393b6: shl rsi, 0x24
    rsi = t52;

    // 0x1422393ba: or rsi, rdx
    rsi = t53;

    // 0x1422393c7: imul r8, rsi
    r8 = t54;

    // 0x1422393cb: mov r9, qword ptr [rbp - 0x28]
    r9 = v3412;

    // 0x1422393e1: add rdx, r8
    rdx = v6958;

    // 0x1422393ee: imul r8, rsi
    r8 = t55;

    // 0x142239400: add rsi, r8
    rsi = v6984;

    // 0x14223940d: imul r9, r10
    r9 = t56;

    // 0x142239411: add r10, rsi
    r10 = t57;

    // 0x142239414: add r9, rsi
    r9 = t58;

    // 0x142239417: mov r8, r10
    r8 = v7008;

    // 0x14223941a: imul r8, rax
    r8 = v7024;

    // 0x14223941e: sub r9, r8
    r9 = t59;

    // 0x142239421: sub r10, r8
    r10 = t60;

    // 0x142239424: add r8, rdx
    r8 = t61;

    // 0x14223942b: sub r10, r9
    r10 = v7038;

    // 0x14223942e: add r8, r9
    r8 = v7046;

    // 0x142239431: mov rcx, r13
    rcx = v6867;

    // 0x142239434: or rcx, r11
    rcx = v6796;

    // 0x14223943b: add r8, r10
    r8 = v7066;

    // 0x142239443: mov r10, r12
    r10 = v6819;

    // 0x142239456: mov r13, r12
    r13 = v6819;

    // 0x1422394c1: mov rdx, rsi
    rdx = v7276;

    // 0x1422394cc: mov r10, rdx
    r10 = v7298;

    // 0x1422394ec: mov r12, qword ptr [rbp - 0x50]
    r12 = v2673;

    // 0x1422394f0: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6496;

    // 0x142239502: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6648;

    // 0x142239510: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6869;

    // 0x14223951c: mov rsi, qword ptr [rbp - 0x128]
    rsi = v4744;

    // 0x14223952b: mov rsi, qword ptr [rbp - 0x120]
    rsi = v4759;

    // 0x14223953a: mov rsi, qword ptr [rbp - 0x118]
    rsi = v4774;

    // 0x14223958b: mov r8, qword ptr [rbp - 0x130]
    r8 = v4869;

    // 0x142239592: imul rsi, r8
    rsi = t62;

    // 0x142239596: add r8, rdi
    r8 = t63;

    // 0x142239599: add rsi, rdi
    rsi = t64;

    // 0x14223959c: mov r11, qword ptr [rbp - 0x28]
    r11 = v3412;

    // 0x1422395a0: or rax, r11
    rax = v6779;

    // 0x1422395a3: imul rax, r8
    rax = v7526;

    // 0x1422395a7: add rdx, rax
    rdx = t65;

    // 0x1422395aa: sub rsi, rax
    rsi = t66;

    // 0x1422395ad: sub r8, rax
    r8 = t67;

    // 0x1422395b5: add rdx, rsi
    rdx = v7555;

    // 0x1422395b8: sub r8, rsi
    r8 = v7571;

    // 0x1422395bf: add r8, rdx
    r8 = v7583;

    // 0x1422395d4: mov rax, qword ptr [rbp - 0x80]
    rax = v3537;

    // 0x1422395e2: mov r15, qword ptr [rbp - 0x70]
    r15 = v3566;

    // 0x1422395f7: add rdx, qword ptr [rbp - 0x68]
    rdx = t68;

    // 0x1422395fb: add rdx, rsi
    rdx = t69;

    // 0x142239617: mov r13, qword ptr [rbp - 0x88]
    r13 = v4789;

    // 0x142239645: mov rcx, r11
    rcx = v7542;

    // 0x142239658: mov rax, qword ptr [rbp - 0x20]
    rax = v5933;

    // 0x142239660: mov ebx, edx
    rbx = t70;

    // 0x142239662: sub ebx, r10d
    rbx = t71;

    // 0x14223966e: sub ebx, r11d
    rbx = t72;

    // 0x142239684: sub ebx, r11d
    rbx = t72;

    // 0x14223969b: mov r10, qword ptr [rbp - 0x50]
    r10 = v2673;

    // 0x1422396b5: mov r14, rcx
    r14 = v7751;

    // 0x1422396c8: shr rdx, 0x20
    rdx = t73;

    // 0x1422396cc: sub edx, r8d
    rdx = t74;

    // 0x1422396da: sub edx, r9d
    rdx = t75;

    // 0x1422396e9: mov r9, r15
    r9 = v7644;

    // 0x1422396f3: sub edx, r8d
    rdx = t75;

    // 0x142239706: mov rcx, r10
    rcx = v7898;

    // 0x142239710: mov r10, qword ptr [rbp - 0x138]
    r10 = v4841;

    // 0x142239727: mov r8, r15
    r8 = v7644;

    // 0x142239777: mov r12, rcx
    r12 = v8079;

    // 0x1422397fa: add rax, rcx
    rax = v8332;

    // 0x1422397fd: imul rax, qword ptr [rbp - 0x20]
    rax = v8334;

    // 0x142239817: sub rcx, rdx
    rcx = v8346;

    // 0x14223982c: sub rcx, rsi
    rcx = v8368;

    // 0x142239841: sub rcx, rdi
    rcx = v8390;

    // 0x142239859: sub rcx, r8
    rcx = v8412;

    // 0x142239871: mov rcx, r11
    rcx = v8324;

    // 0x142239874: add rcx, r10
    rcx = v8088;

    // 0x14223987a: add rcx, rdx
    rcx = v8466;

    // 0x14223987d: add rcx, rsi
    rcx = v8474;

    // 0x142239880: add rcx, rdi
    rcx = v8482;

    // 0x142239883: add rcx, r8
    rcx = v8490;

    // 0x142239886: add rcx, r9
    rcx = v8498;

    // 0x1422398a1: pop rbp
    rbp = v2057;

    // 0x140d91513: mov rbp, rsp
    rbp = v8545;

    // 0x140d9151d: mov r15, r12
    r15 = v8212;

    // 0x140d91520: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x140d91537: sub rax, rsi
    rax = t76;

    // 0x140d9154c: mov rbx, rdx
    rbx = v8600;

    // 0x140d91568: mov rdi, rdx
    rdi = v8632;

    // 0x140d915aa: imul rax, rcx
    rax = v8575;

    // 0x140d915c0: mov r12, rdx
    r12 = v8743;

    // 0x140d915cd: mov r8, rsi
    r8 = v8569;

    // 0x140d915d0: xor rsi, rdx
    rsi = t77;

    // 0x140d915d3: imul rsi, rdx
    rsi = t78;

    // 0x140d915d7: mov rcx, rsi
    rcx = v8758;

    // 0x140d915da: shr rcx, 0x3c
    rcx = t79;

    // 0x140d915de: mov rdi, rsi
    rdi = v8758;

    // 0x140d915e1: shr rdi, 0x20
    rdi = t80;

    // 0x140d915e5: shr rdi, cl
    rdi = t81;

    // 0x140d915e8: xor rdi, rsi
    rdi = t82;

    // 0x140d915eb: mov r10, rdi
    r10 = v8787;

    // 0x140d915f8: mov rdi, r8
    rdi = v8749;

    // 0x140d915fb: mov r9, r8
    r9 = v8749;

    // 0x140d915fe: xor rdi, rsi
    rdi = t83;

    // 0x140d91601: imul rdi, rsi
    rdi = t84;

    // 0x140d91605: mov rcx, rdi
    rcx = v8809;

    // 0x140d91608: shr rcx, 0x3c
    rcx = t85;

    // 0x140d9160c: mov r8, rdi
    r8 = v8809;

    // 0x140d9160f: shr r8, 0x20
    r8 = t86;

    // 0x140d91613: shr r8, cl
    r8 = t87;

    // 0x140d91616: imul r10, rdx
    r10 = t88;

    // 0x140d9161a: xor r8, rdi
    r8 = t89;

    // 0x140d9161d: imul r8, rsi
    r8 = t90;

    // 0x140d91621: xor r8, r10
    r8 = t91;

    // 0x140d91630: xor rcx, r8
    rcx = t92;

    // 0x140d9163a: setne dl
    rdx = t93;

    // 0x140d91647: mov rdi, r9
    rdi = v8800;

    // 0x140d9164e: xor rdi, rsi
    rdi = t94;

    // 0x140d91651: imul rdi, rsi
    rdi = t95;

    // 0x140d91655: mov rcx, rdi
    rcx = v8911;

    // 0x140d91658: shr rcx, 0x3c
    rcx = t96;

    // 0x140d9165c: mov r8, rdi
    r8 = v8911;

    // 0x140d9165f: shr r8, 0x20
    r8 = t97;

    // 0x140d91663: shr r8, cl
    r8 = t98;

    // 0x140d91666: xor r8, rdi
    r8 = t99;

    // 0x140d91669: imul r8, rsi
    r8 = t100;

    // 0x140d9166d: xor r8, r10
    r8 = t101;

    // 0x140d91683: xor rcx, r8
    rcx = t102;

    // 0x140d9168d: setne sil
    rsi = t103;

    // 0x140d9169b: mov r8, r9
    r8 = v8800;

    // 0x140d9169e: xor r8, rdi
    r8 = t104;

    // 0x140d916a1: imul r8, rdi
    r8 = t105;

    // 0x140d916a5: mov rcx, r8
    rcx = v9009;

    // 0x140d916a8: shr rcx, 0x3c
    rcx = t106;

    // 0x140d916ac: mov r9, r8
    r9 = v9009;

    // 0x140d916af: shr r9, 0x20
    r9 = t107;

    // 0x140d916b3: shr r9, cl
    r9 = t108;

    // 0x140d916b6: xor r9, r8
    r9 = t109;

    // 0x140d916b9: imul r9, rdi
    r9 = t110;

    // 0x140d916bd: xor r9, r10
    r9 = t111;

    // 0x140d916cc: xor rcx, r9
    rcx = t112;

    // 0x140d916d6: setne dil
    rdi = t113;

    // 0x140d916da: mov r14, qword ptr [r15 + 0xf0]
    r14 = v7409;

    // 0x140d916eb: mov r9, r14
    r9 = v9085;

    // 0x140d916ee: xor r9, r8
    r9 = v9087;

    // 0x140d916f5: mov rcx, r9
    rcx = v9098;

    // 0x140d916fc: mov r10, r9
    r10 = v9098;

    // 0x140d9170d: mov r11, r10
    r11 = v9134;

    // 0x140d9171a: mov r10, r14
    r10 = v9085;

    // 0x140d9171d: xor r10, r9
    r10 = v9140;

    // 0x140d91724: mov rcx, r10
    rcx = v9151;

    // 0x140d9172b: mov r8, r10
    r8 = v9151;

    // 0x140d9173f: mov r13, r11
    r13 = v9138;

    // 0x140d9174c: mov r10, r14
    r10 = v9085;

    // 0x140d9174f: xor r10, r9
    r10 = v9200;

    // 0x140d91756: mov rcx, r10
    rcx = v9211;

    // 0x140d9175d: mov r11, r10
    r11 = v9211;

    // 0x140d9179f: mov r10, r14
    r10 = v9085;

    // 0x140d917a2: xor r10, r9
    r10 = v9294;

    // 0x140d917a9: mov rcx, r10
    rcx = v9305;

    // 0x140d917b0: mov r11, r10
    r11 = v9305;

    // 0x140d917d8: mov r11, qword ptr [rbp - 0x1a0]
    r11 = v8571;

    // 0x140d917ec: or rdi, rdx
    rdi = t114;

    // 0x140d917ef: or rsi, rdi
    rsi = t115;

    // 0x140d91806: mov rcx, r10
    rcx = v9413;

    // 0x140d91809: or rcx, rdx
    rcx = v9431;

    // 0x140d91813: or rsi, rbx
    rsi = v9406;

    // 0x140d91816: or rsi, rcx
    rsi = t116;

    // 0x140d91823: imul rdx, rsi
    rdx = t117;

    // 0x140d91831: mov r8, r14
    r8 = v9085;

    // 0x140d91834: xor r8, rsi
    r8 = v9484;

    // 0x140d9183b: mov rcx, r8
    rcx = v9495;

    // 0x140d91842: mov rdi, r8
    rdi = v9495;

    // 0x140d91856: add rcx, rdx
    rcx = t118;

    // 0x140d91859: mov r9, rcx
    r9 = v9526;

    // 0x140d9186d: mov rsi, r14
    rsi = v9085;

    // 0x140d91870: xor rsi, rdx
    rsi = v9547;

    // 0x140d91877: mov rcx, rsi
    rcx = v9558;

    // 0x140d9187e: mov r8, rsi
    r8 = v9558;

    // 0x140d9188f: imul r9, qword ptr [r15 + 0xe8]
    r9 = t119;

    // 0x140d918ab: mov r12, r11
    r12 = v9374;

    // 0x140d918be: mov r10, r8
    r10 = v9594;

    // 0x140d918df: mov r8, r14
    r8 = v9085;

    // 0x140d918e2: xor r8, rdi
    r8 = v9662;

    // 0x140d918e9: mov rcx, r8
    rcx = v9673;

    // 0x140d918f0: mov r9, r8
    r9 = v9673;

    // 0x140d918f7: shr r9, cl
    r9 = v9688;

    // 0x140d91904: mov rbx, r10
    rbx = v9641;

    // 0x140d9192b: mov r9, r14
    r9 = v9085;

    // 0x140d9192e: xor r9, r8
    r9 = v9752;

    // 0x140d91935: mov rcx, r9
    rcx = v9763;

    // 0x140d9193c: mov r10, r9
    r10 = v9763;

    // 0x140d91966: mov rcx, qword ptr [r15]
    rcx = v7350;

    // 0x140d91970: mov rcx, qword ptr [r15 + 8]
    rcx = v6592;

    // 0x140d9197b: mov rcx, qword ptr [r15 + 0x30]
    rcx = v6610;

    // 0x140d91986: mov rcx, qword ptr [r15 + 0x48]
    rcx = v7385;

    // 0x140d91991: mov rcx, qword ptr [r15 + 0xa8]
    rcx = v2315;

    // 0x140d9199c: mov rcx, qword ptr [r15 + 0xc0]
    rcx = v2390;

    // 0x140d919aa: mov rcx, qword ptr [r15 + 0x120]
    rcx = v2057;

    // 0x140d919b8: mov rcx, qword ptr [r15 + 0x128]
    rcx = v7448;

    // 0x140d919c6: mov rcx, qword ptr [r15 + 0x150]
    rcx = v2403;

    // 0x140d919d4: mov rcx, qword ptr [r15 + 0x158]
    rcx = v7087;

    // 0x140d919e2: mov rcx, qword ptr [r15 + 0x170]
    rcx = v7603;

    // 0x140d91a19: mov rcx, qword ptr [rbp - 0x68]
    rcx = v8800;

    // 0x140d91a24: mov r8, r11
    r8 = v9660;

    // 0x140d91a38: imul rax, r8
    rax = v10049;

    // 0x140d91a4c: mov r13, qword ptr [rbp - 0x10]
    r13 = v8709;

    // 0x140d91a50: imul rdx, r13
    rdx = v10065;

    // 0x140d91a89: imul rdx, r8
    rdx = v10129;

    // 0x140d91a96: imul rcx, r13
    rcx = v10143;

    // 0x140d91acf: imul rdx, r8
    rdx = v10205;

    // 0x140d91adc: imul rcx, r13
    rcx = v10219;

    // 0x140d91b12: imul rdx, r8
    rdx = v10281;

    // 0x140d91b1f: imul rcx, r13
    rcx = v10295;

    // 0x140d91b58: imul rdx, r8
    rdx = v10357;

    // 0x140d91b65: imul rcx, r13
    rcx = v10371;

    // 0x140d91b9e: imul rdx, r8
    rdx = v10433;

    // 0x140d91bab: imul rcx, r13
    rcx = v10447;

    // 0x140d91bdd: mov rdx, r10
    rdx = v10047;

    // 0x140d91be0: sub rdx, r14
    rdx = v10509;

    // 0x140d91be3: imul rdx, r8
    rdx = v10511;

    // 0x140d91be7: mov rsi, r9
    rsi = v10055;

    // 0x140d91bea: sub rsi, r14
    rsi = v10523;

    // 0x140d91bf0: add rdx, r14
    rdx = v10519;

    // 0x140d91bf3: imul rsi, r13
    rsi = v10533;

    // 0x140d91c0e: mov r10, r14
    r10 = v9085;

    // 0x140d91c3c: or r11, rdi
    r11 = v10573;

    // 0x140d91c42: mov rdi, r14
    rdi = v9085;

    // 0x140d91c55: mov r9, rdi
    r9 = v10674;

    // 0x140d91c77: or r11, rcx
    r11 = v10734;

    // 0x140d91c84: imul rax, r8
    rax = v10750;

    // 0x140d91c8f: mov rcx, r8
    rcx = v10040;

    // 0x140d91ca6: mov rax, r13
    rax = v10081;

    // 0x140d91ca9: imul r15, r13
    r15 = v10796;

    // 0x140d91cd8: mov r8, rdi
    r8 = v10862;

    // 0x140d91cdf: or r12, r8
    r12 = v10838;

    // 0x140d91cfa: or r12, rdx
    r12 = v10913;

    // 0x140d91cfd: mov r9, qword ptr [rbp - 0xf8]
    r9 = v10173;

    // 0x140d91d07: mov r13, qword ptr [rbp - 0x160]
    r13 = v10097;

    // 0x140d91d2d: imul rdx, rcx
    rdx = v10969;

    // 0x140d91d45: imul rcx, rax
    rcx = v11002;

    // 0x140d91d60: mov rax, r13
    rax = v10931;

    // 0x140d91e0a: mov rax, qword ptr [rbp - 0x88]
    rax = v10758;

    // 0x140d91e26: mov r8, qword ptr [rbp - 0x158]
    r8 = v9085;

    // 0x140d91e40: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v10582;

    // 0x140d91e49: mov rsi, rcx
    rsi = v11383;

    // 0x140d91e50: or rdi, rsi
    rdi = v11357;

    // 0x140d91e75: or rdi, rax
    rdi = v11442;

    // 0x140d91e78: mov r14, rdi
    r14 = v11449;

    // 0x140d91e7b: mov rsi, r8
    rsi = v11351;

    // 0x140d91ebe: mov r9, rdi
    r9 = v11544;

    // 0x140d91ec1: mov r13, qword ptr [rbp - 0x70]
    r13 = v10249;

    // 0x140d91ee5: imul rbx, qword ptr [rbp - 0xb8]
    rbx = v11604;

    // 0x140d91f01: imul r11, qword ptr [rbp - 0x10]
    r11 = v11637;

    // 0x140d91f7e: mov r9, qword ptr [rbp - 0x98]
    r9 = v10977;

    // 0x140d91f96: mov rax, qword ptr [rbp - 0x78]
    rax = v11273;

    // 0x140d91fbd: mov r9, qword ptr [rbp - 0x158]
    r9 = v9085;

    // 0x140d91fc4: mov rsi, r9
    rsi = v11905;

    // 0x140d92044: mov rcx, qword ptr [rbp - 0x30]
    rcx = v11751;

    // 0x140d92059: mov rcx, qword ptr [rbp - 0x18]
    rcx = v11010;

    // 0x140d9205d: mov rdx, qword ptr [rbp - 0x228]
    rdx = v11826;

    // 0x140d92086: mov r12, qword ptr [rbp - 0xf0]
    r12 = v10582;

    // 0x140d92099: or rdx, rax
    rdx = v12199;

    // 0x140d920a1: mov rax, qword ptr [rbp - 8]
    rax = v10674;

    // 0x140d920bb: or rdx, rax
    rdx = v12278;

    // 0x140d920be: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v10401;

    // 0x140d920c7: mov rax, qword ptr [rbp - 0xb0]
    rax = v10325;

    // 0x140d920d5: mov r8, rdi
    r8 = v12292;

    // 0x140d920d8: mov rdi, rax
    rdi = v12296;

    // 0x140d920e5: mov r9, rcx
    r9 = v12331;

    // 0x140d920f4: mov r14, rcx
    r14 = v12353;

    // 0x140d920fe: mov rbx, r8
    rbx = v12315;

    // 0x140d9210d: mov r10, rdi
    r10 = v12317;

    // 0x140d92136: imul r8, qword ptr [rbp - 0xb8]
    r8 = v12437;

    // 0x140d9214b: imul rdi, qword ptr [rbp - 0x10]
    rdi = v12459;

    // 0x140d9219f: mov r9, qword ptr [rbp - 0x148]
    r9 = v11456;

    // 0x140d921a6: mov r14, qword ptr [rbp - 0x238]
    r14 = v11612;

    // 0x140d921b7: mov rax, qword ptr [rbp - 0x30]
    rax = v12119;

    // 0x140d921da: mov r11, qword ptr [rbp - 0x38]
    r11 = v11645;

    // 0x140d92201: mov rax, qword ptr [rbp - 0x158]
    rax = v9085;

    // 0x140d9221e: mov rsi, rdx
    rsi = v12771;

    // 0x140d92225: or rax, rsi
    rax = v12747;

    // 0x140d9224a: or rax, rcx
    rax = v12824;

    // 0x140d9224d: mov rdi, qword ptr [rbp - 0x68]
    rdi = v8800;

    // 0x140d92251: shr rdi, 2
    rdi = t120;

    // 0x140d92255: mov r12, qword ptr [rbp - 0x1a0]
    r12 = v8571;

    // 0x140d9226b: imul edi, ecx
    rdi = t121;

    // 0x140d9226e: mov rcx, qword ptr [rbp - 0x80]
    rcx = v10477;

    // 0x140d92278: lea esi, [rcx + rdi]
    rsi = t121;

    // 0x140d9227b: mov r11d, esi
    r11 = t121;

    // 0x140d9227e: sub esi, edx
    rsi = t121;

    // 0x140d92285: mov r10, rdx
    r10 = v12904;

    // 0x140d9228f: mov edx, edi
    rdx = t121;

    // 0x140d92291: shr edx, 0x11
    rdx = t122;

    // 0x140d92294: mov r9, rdx
    r9 = v12927;

    // 0x140d922a9: mov edx, edi
    rdx = t121;

    // 0x140d922ab: mov r8, rdi
    r8 = v12867;

    // 0x140d922b2: shr edx, 0x10
    rdx = t123;

    // 0x140d922bf: lea edx, [r10 + r9]
    rdx = t122;

    // 0x140d922c3: sub edx, edi
    rdx = t122;

    // 0x140d922cf: mov r10, qword ptr [rbp - 0xb8]
    r10 = v10040;

    // 0x140d922d6: imul rdi, r10
    rdi = v13014;

    // 0x140d922e1: mov r13, r15
    r13 = v13028;

    // 0x140d922ea: imul r13, qword ptr [rbp - 0x10]
    r13 = v13040;

    // 0x140d922fe: mov ebx, r8d
    rbx = t121;

    // 0x140d92301: and ebx, ecx
    rbx = t124;

    // 0x140d92303: mov r9d, ebx
    r9 = t124;

    // 0x140d9230c: and r11d, ecx
    r11 = t125;

    // 0x140d92314: mov r8d, esi
    r8 = t121;

    // 0x140d92317: and r8d, ebx
    r8 = t126;

    // 0x140d9231a: add r8d, r8d
    r8 = t127;

    // 0x140d9231d: add ebx, esi
    rbx = t128;

    // 0x140d9231f: neg r8d
    r8 = t129;

    // 0x140d92322: add r8d, esi
    r8 = t130;

    // 0x140d92325: add r8d, 0x3e3c
    r8 = t131;

    // 0x140d9232c: and esi, ecx
    rsi = t132;

    // 0x140d9232e: and ebx, ecx
    rbx = t133;

    // 0x140d92339: adc dx, 0
    rdx = t134;

    // 0x140d92340: sbb dx, 0
    rdx = t134;

    // 0x140d92344: mov ecx, edx
    rcx = t135;

    // 0x140d92346: and ecx, 0x3efc
    rcx = t136;

    // 0x140d9234c: and r8d, r14d
    r8 = t137;

    // 0x140d92355: seta r9b
    r9 = t138;

    // 0x140d92363: lea eax, [r9 + rcx*2]
    rax = t139;

    // 0x140d92367: adc dx, 0
    rdx = t140;

    // 0x140d9236b: sub edx, eax
    rdx = t141;

    // 0x140d9236d: shl edx, 0x11
    rdx = t142;

    // 0x140d92370: lea eax, [rdx + r8]
    rax = t143;

    // 0x140d92374: add eax, 0x7df80000
    rax = t144;

    // 0x140d92389: mov rcx, r12
    rcx = v12847;

    // 0x140d923a3: mov rsi, qword ptr [rbp - 0x1b8]
    rsi = v9916;

    // 0x140d923aa: sub rsi, r15
    rsi = t145;

    // 0x140d923ad: add rsi, rax
    rsi = t146;

    // 0x140d923ba: add rax, rsi
    rax = t147;

    // 0x140d923bd: mov r12, qword ptr [rbp - 0x28]
    r12 = v8745;

    // 0x140d923c1: imul rax, r12
    rax = v13353;

    // 0x140d923c9: mov r11, qword ptr [rbp - 0x158]
    r11 = v9085;

    // 0x140d923e3: mov r9, qword ptr [rbp - 0xf0]
    r9 = v10582;

    // 0x140d923ed: mov rdi, r9
    rdi = v13410;

    // 0x140d923f4: or rsi, rdi
    rsi = v13384;

    // 0x140d923fe: sete bl
    rbx = t148;

    // 0x140d9241a: or rsi, rax
    rsi = v13469;

    // 0x140d9242a: imul rdi, r10
    rdi = v13485;

    // 0x140d92431: imul rdi, qword ptr [rbp - 0x258]
    rdi = v13505;

    // 0x140d92439: mov rsi, qword ptr [rbp - 0x48]
    rsi = v9890;

    // 0x140d9244a: mov rdx, rcx
    rdx = v13310;

    // 0x140d92453: mov r8, rsi
    r8 = v13519;

    // 0x140d9247d: imul rsi, qword ptr [rbp - 0x50]
    rsi = v13558;

    // 0x140d9249c: mov r10, rcx
    r10 = v13626;

    // 0x140d924a4: mov r8, r11
    r8 = v13378;

    // 0x140d924aa: mov r15, r11
    r15 = v13378;

    // 0x140d924bb: mov rax, rsi
    rax = v13663;

    // 0x140d924c9: mov r14, rdi
    r14 = v13676;

    // 0x140d924d7: add r14, rbx
    r14 = v13689;

    // 0x140d924da: mov r9, r14
    r9 = v13693;

    // 0x140d924dd: add r14, rax
    r14 = v13669;

    // 0x140d924fc: mov rax, r11
    rax = v13378;

    // 0x140d9250d: imul r10, r12
    r10 = v13634;

    // 0x140d92563: mov r12, r8
    r12 = v13811;

    // 0x140d92574: mov r11, qword ptr [rbp - 0x18]
    r11 = v13248;

    // 0x140d92578: mov edx, dword ptr [rbp - 0x148]
    rdx = t144;

    // 0x140d92649: imul rcx, qword ptr [rbp - 0x50]
    rcx = v14250;

    // 0x140d92658: mov r8, qword ptr [rbp - 0x1a0]
    r8 = v8571;

    // 0x140d9267c: imul rsi, qword ptr [rbp - 0x28]
    rsi = v14299;

    // 0x140d926a2: mov rax, qword ptr [rbp - 0x38]
    rax = v13363;

    // 0x140d926be: mov rdx, qword ptr [rbp - 0x1b8]
    rdx = v9916;

    // 0x140d926cc: sub rcx, rdx
    rcx = t149;

    // 0x140d926e3: add rcx, rax
    rcx = t150;

    // 0x140d926e6: imul rcx, qword ptr [rbp - 0xb8]
    rcx = v14407;

    // 0x140d926ee: sub rsi, rdx
    rsi = t151;

    // 0x140d926f8: add rax, rsi
    rax = t152;

    // 0x140d926fb: sub rax, rcx
    rax = t153;

    // 0x140d926fe: add rdi, rdx
    rdi = t154;

    // 0x140d92701: add rdi, rcx
    rdi = t155;

    // 0x140d92704: imul rax, qword ptr [rbp - 0x10]
    rax = v14446;

    // 0x140d92709: add rdi, rax
    rdi = t156;

    // 0x140d92713: mov rdx, qword ptr [rbp - 0x70]
    rdx = v10249;

    // 0x140d92719: mov rsi, qword ptr [rbp - 0x160]
    rsi = v10097;

    // 0x140d92724: mov r12, qword ptr [rbp - 0xa8]
    r12 = v10401;

    // 0x140d9272b: mov r10, qword ptr [rbp - 0x80]
    r10 = v10477;

    // 0x140d92737: mov r15, qword ptr [rbp - 0xb0]
    r15 = v10325;

    // 0x140d92773: mov r14, qword ptr [rbp - 0xf8]
    r14 = v10173;

    // 0x140d927c2: mov r14, qword ptr [rbp - 0x150]
    r14 = v11552;

    // 0x140d927db: mov r14, qword ptr [rbp - 0x30]
    r14 = v12867;

    // 0x140d927df: lea ecx, [rbx + r14]
    rcx = t121;

    // 0x140d927e3: sub ecx, r9d
    rcx = t121;

    // 0x140d927f3: mov r9d, ecx
    r9 = t121;

    // 0x140d927f6: sub r9d, ebx
    r9 = t121;

    // 0x140d927f9: mov r15d, r9d
    r15 = t121;

    // 0x140d927fc: and r9d, 0x7fffde26
    r9 = t157;

    // 0x140d92803: add r9d, r9d
    r9 = t158;

    // 0x140d92808: add ebx, ecx
    rbx = t121;

    // 0x140d9280a: add ebx, 0x1de26
    rbx = t159;

    // 0x140d92810: mov r12d, ebx
    r12 = t159;

    // 0x140d92813: sub ebx, r9d
    rbx = t160;

    // 0x140d92825: mov rsi, qword ptr [rbp - 0x60]
    rsi = v11790;

    // 0x140d92833: mov r9, qword ptr [rbp - 0xa0]
    r9 = v11128;

    // 0x140d9284f: mov r8, qword ptr [rbp - 0x178]
    r8 = v14586;

    // 0x140d92866: mov r11, qword ptr [rbp - 0x28]
    r11 = v14688;

    // 0x140d92874: mov r11, qword ptr [rbp - 0x48]
    r11 = v14739;

    // 0x140d92882: mov r11, qword ptr [rbp - 8]
    r11 = v14802;

    // 0x140d9288d: and ecx, ebx
    rcx = t161;

    // 0x140d928a5: and r15d, ebx
    r15 = t162;

    // 0x140d928af: and r12d, ebx
    r12 = t163;

    // 0x140d928bf: mov rbx, qword ptr [rbp - 0x1f8]
    rbx = v12904;

    // 0x140d928eb: mov r12, rax
    r12 = v15268;

    // 0x140d928f7: mov rdi, r8
    rdi = v15012;

    // 0x140d92912: mov rdx, r13
    rdx = v15026;

    // 0x140d9291f: mov r13, qword ptr [rbp - 0x60]
    r13 = v14956;

    // 0x140d92954: mov rcx, rax
    rcx = v15419;

    // 0x140d92960: mov r9, qword ptr [rbp - 0x28]
    r9 = v15044;

    // 0x140d929a4: mov rdx, qword ptr [rbp - 0x48]
    rdx = v15076;

    // 0x140d929b4: mov rax, qword ptr [rbp - 0x20]
    rax = v12353;

    // 0x140d92a11: mov rax, r13
    rax = v15478;

    // 0x140d92a5e: mov r13, qword ptr [rbp - 0x198]
    r13 = v12927;

    // 0x140d92a65: add r13d, dword ptr [rbp - 0x98]
    r13 = t122;

    // 0x140d92a6c: add r13d, r14d
    r13 = t122;

    // 0x140d92a78: mov r11, qword ptr [rbp - 0xa0]
    r11 = v15215;

    // 0x140d92a7f: mov r8, qword ptr [rbp - 0xc0]
    r8 = v15268;

    // 0x140d92a8c: mov rcx, qword ptr [rbp - 8]
    rcx = v15108;

    // 0x140d92aa3: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v15419;

    // 0x140d92ae2: add r13d, r8d
    r13 = t122;

    // 0x140d92ae5: sub r13d, ebx
    r13 = t122;

    // 0x140d92ae8: add r13d, r11d
    r13 = t122;

    // 0x140d92aeb: add r13d, r9d
    r13 = t122;

    // 0x140d92aee: sub r13d, dword ptr [rbp - 0x118]
    r13 = t122;

    // 0x140d92af5: sub r13d, dword ptr [rbp - 0x54]
    r13 = t122;

    // 0x140d92af9: add r13d, esi
    r13 = t122;

    // 0x140d92afc: sub r13d, edx
    r13 = t122;

    // 0x140d92aff: sub r13d, r15d
    r13 = t122;

    // 0x140d92b02: add r13d, edi
    r13 = t122;

    // 0x140d92b0b: sub r13d, r8d
    r13 = t122;

    // 0x140d92b11: sub r13d, ebx
    r13 = t122;

    // 0x140d92b17: add r13d, edi
    r13 = t122;

    // 0x140d92b1a: sub r13d, r10d
    r13 = t122;

    // 0x140d92b1d: sub r13d, r12d
    r13 = t122;

    // 0x140d92b20: mov ecx, dword ptr [rbp - 0x170]
    rcx = t161;

    // 0x140d92b2c: adc r13w, 0
    r13 = t164;

    // 0x140d92b35: sub r13d, r11d
    r13 = t165;

    // 0x140d92b38: mov edx, dword ptr [rbp - 0x178]
    rdx = t162;

    // 0x140d92b40: sbb r13w, ax
    r13 = t166;

    // 0x140d92b71: mov rax, qword ptr [rbp - 0x40]
    rax = v15155;

    // 0x140d92b82: sub r13d, eax
    r13 = t167;

    // 0x140d92b85: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v14926;

    // 0x140d92b91: and ecx, eax
    rcx = t168;

    // 0x140d92b9a: mov eax, edx
    rax = t162;

    // 0x140d92b9c: shr eax, 0x10
    rax = t169;

    // 0x140d92b9f: lea eax, [rax + r13*2]
    rax = t170;

    // 0x140d92ba3: and eax, 0x50bb
    rax = t171;

    // 0x140d92ba8: mov esi, dword ptr [rbp - 0x180]
    rsi = t163;

    // 0x140d92bb0: adc ax, 0
    rax = t172;

    // 0x140d92bb6: adc r13w, 0
    r13 = t173;

    // 0x140d92bbb: sub r13d, eax
    r13 = t174;

    // 0x140d92bc8: mov r15, qword ptr [rbp - 0x1a0]
    r15 = v8571;

    // 0x140d92bdf: mov rcx, qword ptr [rbp - 0x1f0]
    rcx = v14378;

    // 0x140d92be6: add rcx, rax
    rcx = t175;

    // 0x140d92be9: add rax, qword ptr [rbp - 0x1e8]
    rax = t176;

    // 0x140d92bf0: mov r14, qword ptr [rbp - 0xb8]
    r14 = v10040;

    // 0x140d92bf7: imul rcx, r14
    rcx = v16423;

    // 0x140d92bfb: sub rax, rcx
    rax = t177;

    // 0x140d92bfe: mov r9, rcx
    r9 = v16441;

    // 0x140d92c01: imul rax, qword ptr [rbp - 0x10]
    rax = v16445;

    // 0x140d92c06: add r10, qword ptr [rbp - 0x1b8]
    r10 = t178;

    // 0x140d92c17: mov rdi, qword ptr [rbp - 0x158]
    rdi = v9085;

    // 0x140d92c1e: mov rsi, rdi
    rsi = v16469;

    // 0x140d92c21: xor rsi, rdx
    rsi = v16467;

    // 0x140d92c28: mov rcx, rsi
    rcx = v16480;

    // 0x140d92c2f: mov r8, rsi
    r8 = v16480;

    // 0x140d92c39: add r10, r9
    r10 = t179;

    // 0x140d92c3c: add r10, rax
    r10 = t180;

    // 0x140d92c4d: mov r10, r8
    r10 = v16543;

    // 0x140d92c5a: mov rsi, rdi
    rsi = v16469;

    // 0x140d92c5d: mov r11, rdi
    r11 = v16469;

    // 0x140d92c60: xor rsi, rax
    rsi = v16549;

    // 0x140d92c67: mov rcx, rsi
    rcx = v16562;

    // 0x140d92c6e: mov rdx, rsi
    rdx = v16562;

    // 0x140d92c82: mov r8, r11
    r8 = v16553;

    // 0x140d92c85: xor r8, rdi
    r8 = v16591;

    // 0x140d92c8c: mov rcx, r8
    rcx = v16602;

    // 0x140d92c93: mov r9, r8
    r9 = v16602;

    // 0x140d92cab: shl r13d, 0x11
    r13 = t181;

    // 0x140d92cfd: mov r8, r11
    r8 = v16553;

    // 0x140d92d00: xor r8, rdi
    r8 = v16750;

    // 0x140d92d07: mov rcx, r8
    rcx = v16761;

    // 0x140d92d0e: mov r9, r8
    r9 = v16761;

    // 0x140d92d3f: mov r9, r11
    r9 = v16553;

    // 0x140d92d42: xor r9, r8
    r9 = v16827;

    // 0x140d92d49: mov rcx, r9
    rcx = v16838;

    // 0x140d92d50: mov r10, r9
    r10 = v16838;

    // 0x140d92d78: mov r10, rdx
    r10 = v16909;

    // 0x140d92d85: mov r9, qword ptr [rbp - 0x90]
    r9 = v9877;

    // 0x140d92d8c: mov r8, r9
    r8 = v16915;

    // 0x140d92d96: mov rcx, r8
    rcx = v16926;

    // 0x140d92d9d: mov rdx, r8
    rdx = v16926;

    // 0x140d92dc2: mov rdi, r9
    rdi = v16915;

    // 0x140d92dcc: mov rcx, rdi
    rcx = v16995;

    // 0x140d92dd3: mov r8, rdi
    r8 = v16995;

    // 0x140d92e0b: mov rdi, r9
    rdi = v16915;

    // 0x140d92e15: mov rcx, rdi
    rcx = v17073;

    // 0x140d92e1c: mov r8, rdi
    r8 = v17073;

    // 0x140d92e52: mov r8, r9
    r8 = v16915;

    // 0x140d92e5c: mov rcx, r8
    rcx = v17147;

    // 0x140d92e63: mov rdi, r8
    rdi = v17147;

    // 0x140d92e9c: mov rdi, r11
    rdi = v16553;

    // 0x140d92e9f: xor rdi, rsi
    rdi = v17219;

    // 0x140d92ea6: mov rcx, rdi
    rcx = v17230;

    // 0x140d92ead: mov r8, rdi
    r8 = v17230;

    // 0x140d92ece: mov rsi, qword ptr [rbp - 0x258]
    rsi = v8664;

    // 0x140d92ee2: sub rcx, rax
    rcx = v17304;

    // 0x140d92eec: imul rcx, rdx
    rcx = v17306;

    // 0x140d92ef0: add rcx, rax
    rcx = v17327;

    // 0x140d92ef3: mov rdx, r8
    rdx = v17270;

    // 0x140d92f06: mov rdx, r14
    rdx = v16439;

    // 0x140d92f16: add rax, rcx
    rax = v17331;

    // 0x140d92f19: mov rsi, qword ptr [rbp - 0x138]
    rsi = v8978;

    // 0x140d92f20: or rsi, qword ptr [rbp - 0x1b0]
    rsi = t182;

    // 0x140d92f27: mov rcx, r15
    rcx = v16402;

    // 0x140d92f37: mov r8, qword ptr [rbp - 0x50]
    r8 = v8632;

    // 0x140d92f52: imul rdx, rcx
    rdx = v17439;

    // 0x140d92f58: or rsi, qword ptr [rbp - 0xd8]
    rsi = t183;

    // 0x140d92f5f: sete cl
    rcx = t184;

    // 0x140d92f62: mov r10, rcx
    r10 = v17465;

    // 0x140d92f6f: mov r12, qword ptr [rbp - 0x68]
    r12 = v8800;

    // 0x140d92f73: mov rdi, r12
    rdi = v17471;

    // 0x140d92f76: xor rdi, rsi
    rdi = t185;

    // 0x140d92f79: imul rdi, rsi
    rdi = t186;

    // 0x140d92f7d: mov rcx, rdi
    rcx = v17482;

    // 0x140d92f80: shr rcx, 0x3c
    rcx = t187;

    // 0x140d92f84: mov r9, rdi
    r9 = v17482;

    // 0x140d92f87: shr r9, 0x20
    r9 = t188;

    // 0x140d92f8b: shr r9, cl
    r9 = t189;

    // 0x140d92f8e: and r10d, r8d
    r10 = t190;

    // 0x140d92f91: xor r9, rdi
    r9 = t191;

    // 0x140d92f94: imul r9, rsi
    r9 = t192;

    // 0x140d92f98: xor r9, qword ptr [rbp - 0x140]
    r9 = t193;

    // 0x140d92fa6: mov rsi, r9
    rsi = v17530;

    // 0x140d92fa9: sub rsi, rax
    rsi = t194;

    // 0x140d92fac: sub rsi, rdx
    rsi = t195;

    // 0x140d92fb9: mov r9, r11
    r9 = v16553;

    // 0x140d92fbc: xor r9, r8
    r9 = v17566;

    // 0x140d92fc3: mov rcx, r9
    rcx = v17577;

    // 0x140d92fca: mov rdi, r9
    rdi = v17577;

    // 0x140d92fde: add rcx, rsi
    rcx = t196;

    // 0x140d92ff6: imul rcx, r10
    rcx = t197;

    // 0x140d92ffa: lea rsi, [rdx + rcx]
    rsi = t198;

    // 0x140d92ffe: add rsi, rax
    rsi = t199;

    // 0x140d93007: sub rdi, rcx
    rdi = t200;

    // 0x140d93014: sub rax, rsi
    rax = t201;

    // 0x140d93017: imul rax, qword ptr [rbp - 0x248]
    rax = v17685;

    // 0x140d9301f: sub rdi, rax
    rdi = t202;

    // 0x140d9302c: add rcx, rdi
    rcx = t203;

    // 0x140d9302f: add rsi, qword ptr [rbp - 0x280]
    rsi = t204;

    // 0x140d93036: add rsi, rax
    rsi = t205;

    // 0x140d9304b: add rsi, rax
    rsi = t206;

    // 0x140d9304e: add rsi, rcx
    rsi = v17737;

    // 0x140d93055: mov r13, qword ptr [rbp - 0x240]
    r13 = v9851;

    // 0x140d9305c: sub r13, r12
    r13 = t207;

    // 0x140d9305f: mov rax, qword ptr [rbp - 0xc8]
    rax = v8600;

    // 0x140d93070: or r14, r10
    r14 = v17512;

    // 0x140d9307a: imul r14, r13
    r14 = t208;

    // 0x140d9307e: add r12, r14
    r12 = t209;

    // 0x140d93081: mov r11, qword ptr [rbp - 0x148]
    r11 = v14352;

    // 0x140d930b6: mov r8, r11
    r8 = v17822;

    // 0x140d930bd: mov rdx, r11
    rdx = v17822;

    // 0x140d930fd: mov rax, r11
    rax = v17822;

    // 0x140d9315f: mov rdx, r12
    rdx = v17814;

    // 0x140d93162: sub rsi, r12
    rsi = t210;

    // 0x140d93165: add rsi, rcx
    rsi = t211;

    // 0x140d93168: mov rcx, r13
    rcx = v17766;

    // 0x140d9316b: sub rcx, r14
    rcx = t212;

    // 0x140d9316e: imul rsi, qword ptr [rbp - 0x248]
    rsi = v18168;

    // 0x140d93176: add rdx, rsi
    rdx = t213;

    // 0x140d93179: sub rcx, rsi
    rcx = t214;

    // 0x140d93184: add rcx, rdx
    rcx = v18190;

    // 0x140d9318e: mov r11, qword ptr [rbp - 0xa8]
    r11 = v10401;

    // 0x140d93198: mov rax, qword ptr [rbp - 0x160]
    rax = v10097;

    // 0x140d931a8: mov rdi, qword ptr [rbp - 0x70]
    rdi = v10249;

    // 0x140d931e6: mov r15, qword ptr [rbp - 0xb0]
    r15 = v10325;

    // 0x140d931f1: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v10173;

    // 0x140d931f8: mov r12, qword ptr [rbp - 0x80]
    r12 = v10477;

    // 0x140d9322d: mov r14, r15
    r14 = v18339;

    // 0x140d93269: mov rcx, qword ptr [rbp - 0x30]
    rcx = v12867;

    // 0x140d9326d: mov r15d, ecx
    r15 = t121;

    // 0x140d93270: sub r15d, r13d
    r15 = t121;

    // 0x140d93273: add r15d, ebx
    r15 = t121;

    // 0x140d93276: sub r15d, r8d
    r15 = t121;

    // 0x140d93279: sub r15d, edx
    r15 = t121;

    // 0x140d9327c: sub r15d, r9d
    r15 = t121;

    // 0x140d9328a: sub r15d, eax
    r15 = t121;

    // 0x140d93299: mov eax, r15d
    rax = t121;

    // 0x140d9329c: sub eax, esi
    rax = t121;

    // 0x140d9329e: mov r9d, eax
    r9 = t121;

    // 0x140d932a1: and eax, 0xbbde26
    rax = t215;

    // 0x140d932a6: add eax, eax
    rax = t216;

    // 0x140d932aa: lea edx, [r15 + rsi]
    rdx = t121;

    // 0x140d932ae: add edx, 0x10bbde26
    rdx = t217;

    // 0x140d932b4: mov esi, edx
    rsi = t217;

    // 0x140d932b6: sub edx, eax
    rdx = t218;

    // 0x140d932db: mov rdi, qword ptr [rbp - 0x80]
    rdi = v10477;

    // 0x140d932e6: mov ebx, ecx
    rbx = t121;

    // 0x140d932e8: and ebx, eax
    rbx = t219;

    // 0x140d932f0: mov rcx, qword ptr [rbp - 0x10]
    rcx = v18294;

    // 0x140d93300: mov rcx, qword ptr [rbp - 0x18]
    rcx = v18383;

    // 0x140d9331b: mov rcx, qword ptr [rbp - 0x40]
    rcx = v18426;

    // 0x140d9332b: mov rcx, qword ptr [rbp - 0x20]
    rcx = v18479;

    // 0x140d9333f: mov rcx, qword ptr [rbp - 8]
    rcx = v18543;

    // 0x140d93349: mov ecx, r15d
    rcx = t121;

    // 0x140d9334c: and ecx, eax
    rcx = t220;

    // 0x140d93368: and r9d, eax
    r9 = t221;

    // 0x140d93372: and esi, eax
    rsi = t222;

    // 0x140d9337a: and edx, eax
    rdx = t223;

    // 0x140d93380: mov rax, qword ptr [rbp - 0x70]
    rax = v10249;

    // 0x140d93396: mov r15, rax
    r15 = v19109;

    // 0x140d933a0: mov rax, qword ptr [rbp - 0x160]
    rax = v10097;

    // 0x140d933ac: mov r8, rcx
    r8 = v19133;

    // 0x140d933bf: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v10325;

    // 0x140d933c9: mov rbx, rcx
    rbx = v19175;

    // 0x140d933d3: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v10173;

    // 0x140d93406: mov r9, r11
    r9 = v19259;

    // 0x140d93427: mov rcx, qword ptr [rbp - 0x30]
    rcx = v12867;

    // 0x140d9342b: shr ecx, 0x1d
    rcx = t224;

    // 0x140d93437: mov rdx, qword ptr [rbp - 0x10]
    rdx = v18819;

    // 0x140d93451: mov r14, rdx
    r14 = v19350;

    // 0x140d93457: mov rdx, rcx
    rdx = v19388;

    // 0x140d93477: mov r10, qword ptr [rbp - 0x18]
    r10 = v18851;

    // 0x140d93485: mov r11, qword ptr [rbp - 0x70]
    r11 = v10249;

    // 0x140d934a1: mov rdi, rbx
    rdi = v19500;

    // 0x140d934f4: mov r11, qword ptr [rbp - 0x40]
    r11 = v18899;

    // 0x140d934fe: mov rdi, rcx
    rdi = v19633;

    // 0x140d9351d: mov r12, qword ptr [rbp - 0x80]
    r12 = v10477;

    // 0x140d9352c: mov r8, qword ptr [rbp - 0x50]
    r8 = v19450;

    // 0x140d9354f: mov r12, rdx
    r12 = v19735;

    // 0x140d9356c: mov r15, qword ptr [rbp - 0x20]
    r15 = v18931;

    // 0x140d9359e: mov r8, qword ptr [rbp - 0x150]
    r8 = v19293;

    // 0x140d935ab: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v10325;

    // 0x140d935b5: mov r14, r11
    r14 = v19623;

    // 0x140d935bc: mov r11, qword ptr [rbp - 0xa0]
    r11 = v19388;

    // 0x140d935c6: mov rsi, qword ptr [rbp - 0x68]
    rsi = v19420;

    // 0x140d935f5: mov r14, rbx
    r14 = v19964;

    // 0x140d93631: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v10173;

    // 0x140d93646: mov rdx, qword ptr [rbp - 0x28]
    rdx = v19197;

    // 0x140d9365c: mov r13, r11
    r13 = v19890;

    // 0x140d93667: mov r10, qword ptr [rbp - 0x10]
    r10 = v19603;

    // 0x140d93682: mov r12, qword ptr [rbp - 0xd8]
    r12 = v19823;

    // 0x140d936aa: mov r15, rdx
    r15 = v20241;

    // 0x140d936af: mov ecx, dword ptr [rbp - 0x1e0]
    rcx = t219;

    // 0x140d936de: mov r11, qword ptr [rbp - 0x1c8]
    r11 = v20088;

    // 0x140d936f2: mov r9, qword ptr [rbp - 0xc8]
    r9 = v19795;

    // 0x140d936ff: mov rax, qword ptr [rbp - 8]
    rax = v18965;

    // 0x140d9370c: mov r14, r15
    r14 = v20248;

    // 0x140d93716: mov r8, qword ptr [rbp - 0x80]
    r8 = v20046;

    // 0x140d9373b: mov rax, qword ptr [rbp - 0x1b0]
    rax = v19325;

    // 0x140d93742: mov r10, qword ptr [rbp - 0xd0]
    r10 = v19568;

    // 0x140d93749: add eax, r10d
    rax = t224;

    // 0x140d9374c: add eax, edx
    rax = t224;

    // 0x140d9374e: sub eax, r13d
    rax = t224;

    // 0x140d93751: add eax, r11d
    rax = t224;

    // 0x140d93754: add eax, esi
    rax = t224;

    // 0x140d93756: sub eax, dword ptr [rbp - 0x1d8]
    rax = t224;

    // 0x140d9377f: sub eax, dword ptr [rbp - 0x50]
    rax = t224;

    // 0x140d93782: mov rdx, qword ptr [rbp - 0x10]
    rdx = v19603;

    // 0x140d93786: add eax, edx
    rax = t224;

    // 0x140d93788: mov r15, qword ptr [rbp - 0x70]
    r15 = v19635;

    // 0x140d9378c: sub eax, r15d
    rax = t224;

    // 0x140d9378f: mov r11, qword ptr [rbp - 0x1d0]
    r11 = v19742;

    // 0x140d93796: sub eax, r11d
    rax = t224;

    // 0x140d93799: add eax, r9d
    rax = t224;

    // 0x140d9379c: sub eax, r12d
    rax = t224;

    // 0x140d9379f: sub eax, dword ptr [rbp - 0x90]
    rax = t224;

    // 0x140d937a8: add eax, ebx
    rax = t224;

    // 0x140d937aa: mov r9, qword ptr [rbp - 0x80]
    r9 = v20046;

    // 0x140d937ae: sub eax, r9d
    rax = t224;

    // 0x140d937b1: sub eax, r14d
    rax = t224;

    // 0x140d937b4: add eax, dword ptr [rbp - 0xb0]
    rax = t224;

    // 0x140d937bd: sub eax, esi
    rax = t224;

    // 0x140d937bf: sub eax, edi
    rax = t224;

    // 0x140d937c1: mov r8d, eax
    r8 = t224;

    // 0x140d937c4: and r8d, r13d
    r8 = t225;

    // 0x140d937d1: mov r14, qword ptr [rbp - 0x168]
    r14 = v19033;

    // 0x140d937f5: mov r10, qword ptr [rbp - 0xc8]
    r10 = v19795;

    // 0x140d93813: mov r11, qword ptr [rbp - 0x30]
    r11 = v12867;

    // 0x140d93817: shr r11d, 0x1c
    r11 = t226;

    // 0x140d9381b: mov rbx, qword ptr [rbp - 0x138]
    rbx = v19014;

    // 0x140d9383a: sub eax, r8d
    rax = t224;

    // 0x140d93854: sub eax, edx
    rax = t224;

    // 0x140d93856: mov edx, eax
    rdx = t224;

    // 0x140d93858: and edx, ebx
    rdx = t227;

    // 0x140d93860: mov r11, r14
    r11 = v20680;

    // 0x140d93863: mov r14d, dword ptr [rbp - 0xc0]
    r14 = t222;

    // 0x140d9386d: mov r13d, eax
    r13 = t224;

    // 0x140d93870: adc r13d, 2
    r13 = t228;

    // 0x140d93874: shr r11d, 0x1c
    r11 = t229;

    // 0x140d93878: lea eax, [r11 + rax*2]
    rax = t230;

    // 0x140d9387c: and eax, 5
    rax = t231;

    // 0x140d9387f: mov esi, eax
    rsi = t231;

    // 0x140d93889: mov rax, qword ptr [rbp - 0x48]
    rax = v19067;

    // 0x140d93890: seta bl
    rbx = t232;

    // 0x140d93893: mov edx, r13d
    rdx = t228;

    // 0x140d93896: sub r13d, ebx
    r13 = t233;

    // 0x140d93899: sub r13d, esi
    r13 = t234;

    // 0x140d9389c: mov esi, r13d
    rsi = t234;

    // 0x140d9389f: shl r13, 0x1d
    r13 = t235;

    // 0x140d938a3: or rax, r13
    rax = t236;

    // 0x140d938af: and edx, eax
    rdx = t237;

    // 0x140d938b7: and esi, eax
    rsi = t238;

    // 0x140d938bf: mov r12, qword ptr [rbp - 0x170]
    r12 = v19479;

    // 0x140d938fb: mov rsi, qword ptr [rbp - 0x1f8]
    rsi = v19089;

    // 0x140d9392b: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v19388;

    // 0x140d93948: mov r13, qword ptr [rbp - 0x228]
    r13 = v13597;

    // 0x140d9394f: mov r14, qword ptr [rbp - 0x2a8]
    r14 = v13778;

    // 0x140d93956: mov r12, qword ptr [rbp - 0x298]
    r12 = v14329;

    // 0x140d93969: mov rdx, qword ptr [rbp - 0x50]
    rdx = v19450;

    // 0x140d93981: mov r8, qword ptr [rbp - 0x68]
    r8 = v19420;

    // 0x140d93985: mov rdi, qword ptr [rbp - 0x290]
    rdi = v19707;

    // 0x140d939b2: mov r11, qword ptr [rbp - 0x10]
    r11 = v19603;

    // 0x140d939b6: mov r8, qword ptr [rbp - 0x150]
    r8 = v19943;

    // 0x140d939e9: mov rsi, qword ptr [rbp - 0x70]
    rsi = v19635;

    // 0x140d93a2d: mov r12, qword ptr [rbp - 0xd8]
    r12 = v19823;

    // 0x140d93a4e: mov rsi, qword ptr [rbp - 0x1e0]
    rsi = v20419;

    // 0x140d93a6f: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v16318;

    // 0x140d93a76: mov r8, qword ptr [rbp - 0x198]
    r8 = v16654;

    // 0x140d93a7d: lea esi, [r8 + rsi + 0x50ba0000]
    rsi = t239;

    // 0x140d93a85: seta r8b
    r8 = t240;

    // 0x140d93a93: mov r14, qword ptr [rbp - 0x2a0]
    r14 = v14474;

    // 0x140d93aa2: sete sil
    rsi = t241;

    // 0x140d93aa6: mov rdi, qword ptr [rbp - 0x80]
    rdi = v20046;

    // 0x140d93ab0: mov r8d, dword ptr [rbp - 0x10c]
    r8 = t225;

    // 0x140d93abe: seta sil
    rsi = t242;

    // 0x140d93ad8: or r14b, sil
    r14 = t243;

    // 0x140d93ae8: sete sil
    rsi = t241;

    // 0x140d93af6: mov eax, dword ptr [rbp - 0x90]
    rax = t227;

    // 0x140d93b0c: mov r8, qword ptr [rbp - 0x208]
    r8 = v16517;

    // 0x140d93b39: sete cl
    rcx = t244;

    // 0x140d93b3c: and bl, cl
    rbx = t245;

    // 0x140d93b3e: mov r10d, dword ptr [rbp - 0xc0]
    r10 = t237;

    // 0x140d93b4c: seta cl
    rcx = t246;

    // 0x140d93b4f: or cl, bl
    rcx = t247;

    // 0x140d93b7e: add dl, cl
    rdx = t247;

    // 0x140d93b83: adc sil, r14b
    rsi = t248;

    // 0x140d93b86: sub sil, dl
    rsi = t249;

    // 0x140d93b89: movzx eax, sil
    rax = t250;

    // 0x140d93b8d: shl rax, 0x3a
    rax = t251;

    // 0x140d93b9b: mov r11, qword ptr [rbp - 0x48]
    r11 = v21005;

    // 0x140d93b9f: and r11, rcx
    r11 = t252;

    // 0x140d93ba2: or r11, rax
    r11 = t253;

    // 0x140d93baf: mov r10, qword ptr [rbp - 0x158]
    r10 = v9085;

    // 0x140d93bb6: mov rsi, r10
    rsi = v21913;

    // 0x140d93bb9: xor rsi, rax
    rsi = v21911;

    // 0x140d93bc0: mov rcx, rsi
    rcx = v21924;

    // 0x140d93bc7: mov rdx, rsi
    rdx = v21924;

    // 0x140d93bdb: mov r8, r10
    r8 = v21913;

    // 0x140d93bde: xor r8, rdi
    r8 = v21953;

    // 0x140d93be5: mov rcx, r8
    rcx = v21964;

    // 0x140d93bec: mov r9, r8
    r9 = v21964;

    // 0x140d93c1e: mov rsi, r11
    rsi = v21904;

    // 0x140d93c21: imul rsi, rax
    rsi = t254;

    // 0x140d93c25: mov rdi, qword ptr [rbp - 0x2c0]
    rdi = v9864;

    // 0x140d93c2c: sub rsi, rdi
    rsi = t255;

    // 0x140d93c2f: mov r8, qword ptr [rbp - 0x60]
    r8 = v17314;

    // 0x140d93c33: imul rsi, r8
    rsi = v22041;

    // 0x140d93c3b: sub rax, rdi
    rax = t256;

    // 0x140d93c3e: sub rax, rsi
    rax = t257;

    // 0x140d93c4b: add rdx, rax
    rdx = t258;

    // 0x140d93c4e: mov r11, qword ptr [rbp - 0xb8]
    r11 = v17361;

    // 0x140d93c55: imul rdx, r11
    rdx = v22077;

    // 0x140d93c59: add rdx, rsi
    rdx = t259;

    // 0x140d93c66: imul rsi, rdi
    rsi = t260;

    // 0x140d93c6a: add rdi, rdx
    rdi = t261;

    // 0x140d93c6d: sub rsi, rdx
    rsi = t262;

    // 0x140d93c70: mov rax, rdx
    rax = v22091;

    // 0x140d93c73: neg rax
    rax = t263;

    // 0x140d93c76: mov rdx, rax
    rdx = v22123;

    // 0x140d93c79: mov r9, qword ptr [rbp - 0xe8]
    r9 = v17419;

    // 0x140d93c80: imul rdx, r9
    rdx = v22131;

    // 0x140d93c84: add rdi, rdx
    rdi = t264;

    // 0x140d93c87: sub rsi, rdx
    rsi = t265;

    // 0x140d93c8a: sub rax, rdx
    rax = t266;

    // 0x140d93c8d: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v17512;

    // 0x140d93c94: imul rsi, rbx
    rsi = t267;

    // 0x140d93c98: add rdi, rsi
    rdi = t268;

    // 0x140d93c9b: sub rax, rsi
    rax = t269;

    // 0x140d93c9e: mov r14, qword ptr [rbp - 0x278]
    r14 = v9446;

    // 0x140d93ca5: imul rax, r14
    rax = v22177;

    // 0x140d93ca9: add rax, rdi
    rax = t270;

    // 0x140d93cc4: sub rdi, r10
    rdi = v22205;

    // 0x140d93cc7: imul rdi, r8
    rdi = v22207;

    // 0x140d93ccb: lea rdx, [rdi + r10]
    rdx = v22215;

    // 0x140d93cdf: imul rcx, r11
    rcx = v22231;

    // 0x140d93cec: mov rsi, rcx
    rsi = v22259;

    // 0x140d93cef: sub rsi, r10
    rsi = v22267;

    // 0x140d93cf2: add rsi, qword ptr [rbp - 0x230]
    rsi = v14222;

    // 0x140d93d07: imul rsi, r9
    rsi = v22277;

    // 0x140d93d0b: add rdx, rsi
    rdx = v22291;

    // 0x140d93d11: add rdi, rcx
    rdi = v22303;

    // 0x140d93d14: imul rdi, rbx
    rdi = t271;

    // 0x140d93d18: add rdx, rdi
    rdx = t272;

    // 0x140d93d1b: sub rcx, rdi
    rcx = t273;

    // 0x140d93d1e: imul rcx, r14
    rcx = v22331;

    // 0x140d93d22: add rcx, rdx
    rcx = t274;

    // 0x140d93d2a: mov rdi, qword ptr [rbp - 0x2b8]
    rdi = v10959;

    // 0x140d93d38: mov r9, rdi
    r9 = v22353;

    // 0x140d93d7e: mov r12, qword ptr [rbp - 0xf8]
    r12 = v20061;

    // 0x140d93d8c: mov r13, qword ptr [rbp - 0x78]
    r13 = v19133;

    // 0x140d93d93: mov r14, qword ptr [rbp - 0x28]
    r14 = v19197;

    // 0x140d93dcd: or rdx, r8
    rdx = v22431;

    // 0x140d93e02: mov r12, qword ptr [rbp - 0x2b0]
    r12 = v8567;

    // 0x140d93e09: mov r8, qword ptr [rbp - 0x38]
    r8 = v17745;

    // 0x140d93e11: mov r8, qword ptr [rbp - 0x240]
    r8 = v18210;

    // 0x140d93e22: mov rax, qword ptr [rbp - 0x2d0]
    rax = v9598;

    // 0x140d93e51: or rdx, rax
    rdx = v22747;

    // 0x140d93e66: mov rdx, qword ptr [rbp - 0x2c8]
    rdx = v9929;

    // 0x140d93e6d: sub rcx, rdx
    rcx = v22774;

    // 0x140d93e70: imul rcx, qword ptr [rbp - 0x60]
    rcx = v22780;

    // 0x140d93e7c: mov r14, qword ptr [rbp - 0xb8]
    r14 = v17361;

    // 0x140d93e83: imul rax, r14
    rax = v22796;

    // 0x140d93e98: add rdx, rax
    rdx = v22810;

    // 0x140d93e9b: sub rcx, rax
    rcx = v22820;

    // 0x140d93ea1: mov rsi, rax
    rsi = v22840;

    // 0x140d93ea4: mov r15, qword ptr [rbp - 0xe8]
    r15 = v17419;

    // 0x140d93eaf: add rdx, rsi
    rdx = v22852;

    // 0x140d93eb2: sub rcx, rsi
    rcx = v22832;

    // 0x140d93eb5: sub rax, rsi
    rax = v22840;

    // 0x140d93eb8: mov r11, qword ptr [rbp - 0xe0]
    r11 = v17512;

    // 0x140d93ec3: add rdx, rcx
    rdx = v22882;

    // 0x140d93ec6: sub rax, rcx
    rax = v22872;

    // 0x140d93ec9: mov r13, qword ptr [rbp - 0x278]
    r13 = v9446;

    // 0x140d93ed4: add rax, rdx
    rax = v22886;

    // 0x140d93eeb: mov rcx, qword ptr [rbp - 0x2d8]
    rcx = v9942;

    // 0x140d93ef2: mov rsi, qword ptr [rbp - 0x148]
    rsi = v14352;

    // 0x140d93ef9: sub rcx, rsi
    rcx = v22936;

    // 0x140d93f02: mov rdx, qword ptr [rbp - 0x250]
    rdx = v9413;

    // 0x140d93f09: or rax, rdx
    rax = v22957;

    // 0x140d93f10: add rax, rsi
    rax = v22938;

    // 0x140d93f2c: mov rcx, qword ptr [rbp - 0x2e0]
    rcx = v9955;

    // 0x140d93f33: mov rdi, qword ptr [rbp - 0x1b8]
    rdi = v9916;

    // 0x140d93f3a: sub rdi, rcx
    rdi = t275;

    // 0x140d93f3d: add rdi, rax
    rdi = t276;

    // 0x140d93f40: mov rsi, qword ptr [rbp - 0x2e8]
    rsi = v9968;

    // 0x140d93f47: sub rsi, rcx
    rsi = t277;

    // 0x140d93f4a: mov r8, qword ptr [rbp - 0x188]
    r8 = v17792;

    // 0x140d93f51: imul r8, rsi
    r8 = t278;

    // 0x140d93f55: sub rdi, r8
    rdi = t279;

    // 0x140d93f62: add rax, rdi
    rax = t280;

    // 0x140d93f65: imul rax, qword ptr [rbp - 0x248]
    rax = v23044;

    // 0x140d93f6d: add rcx, r8
    rcx = t281;

    // 0x140d93f70: sub rsi, r8
    rsi = t282;

    // 0x140d93f73: add rcx, rax
    rcx = t283;

    // 0x140d93f76: sub rsi, rax
    rsi = t284;

    // 0x140d93f7d: add rsi, rcx
    rsi = v23072;

    // 0x140d93f88: mov al, byte ptr [rbp - 0x124]
    rax = t285;

    // 0x140d93f8e: or al, byte ptr [rbp - 0x128]
    rax = t285;

    // 0x140d93f94: or al, byte ptr [rbp - 0x12c]
    rax = t285;

    // 0x140d93f9a: and al, byte ptr [rbp - 0x258]
    rax = t285;

    // 0x140d93faa: mov r8, qword ptr [rbp - 0x280]
    r8 = v9838;

    // 0x140d93fbc: mov r10, qword ptr [rbp - 0x218]
    r10 = v16955;

    // 0x140d93fe4: imul edi, r11d
    rdi = t286;

    // 0x140d93fe8: add edi, esi
    rdi = t287;

    // 0x140d93ff6: mov rdi, qword ptr [rbp - 0x2f0]
    rdi = v9990;

    // 0x140d9401a: imul esi, r11d
    rsi = t288;

    // 0x140d9401e: add esi, edx
    rsi = t289;

    // 0x140d94028: mov rsi, rdi
    rsi = v23241;

    // 0x140d94042: imul esi, r11d
    rsi = t290;

    // 0x140d94046: add esi, edx
    rsi = t291;

    // 0x140d94055: mov r9, qword ptr [rbp - 0x2f8]
    r9 = v10003;

    // 0x140d9406c: imul esi, r11d
    rsi = t292;

    // 0x140d94070: add esi, edx
    rsi = t293;

    // 0x140d94087: add rsi, qword ptr [rbp - 0x210]
    rsi = t294;

    // 0x140d9409d: mov edi, esi
    rdi = t295;

    // 0x140d9409f: sub edi, r9d
    rdi = t296;

    // 0x140d940a2: sub edi, edx
    rdi = t297;

    // 0x140d940a4: imul edi, r11d
    rdi = t298;

    // 0x140d940a8: add edi, edx
    rdi = t299;

    // 0x140d940aa: add edi, r9d
    rdi = t300;

    // 0x140d940d3: shr rsi, 0x20
    rsi = t301;

    // 0x140d940d7: sub esi, edx
    rsi = t302;

    // 0x140d940d9: sub esi, edi
    rsi = t303;

    // 0x140d940db: imul esi, r11d
    rsi = t304;

    // 0x140d940df: add esi, edi
    rsi = t305;

    // 0x140d940e1: add esi, edx
    rsi = t306;

    // 0x140d94168: mov rdx, qword ptr [rbp - 0x60]
    rdx = v17314;

    // 0x140d9416c: or rdx, r14
    rdx = v23767;

    // 0x140d94179: add rcx, rax
    rcx = v23776;

    // 0x140d9417c: imul rdx, rcx
    rdx = v23778;

    // 0x140d94183: mov rdi, rdx
    rdi = v23786;

    // 0x140d94193: imul rcx, r15
    rcx = v23802;

    // 0x140d941a7: imul rdx, r11
    rdx = t307;

    // 0x140d941ab: sub rax, rdx
    rax = t308;

    // 0x140d941b8: add rsi, rax
    rsi = t309;

    // 0x140d941bb: imul rsi, r13
    rsi = v23846;

    // 0x140d941bf: mov rax, r8
    rax = v23757;

    // 0x140d941c2: add rax, qword ptr [rbp - 0x288]
    rax = v9903;

    // 0x140d941cf: add rax, rdx
    rax = t310;

    // 0x140d941d2: add rax, rsi
    rax = t311;

    // 0x140d941d5: mov rcx, rax
    rcx = v23892;

    // 0x140d941e2: add rax, rcx
    rax = t312;

    // 0x140d941e5: add rax, qword ptr [rbp - 0x38]
    rax = t313;

    // 0x140d941f0: pop rbp
    rbp = v8540;

    // 0x1404258d4: mov rsp, r12
    rsp = v22674;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v22689;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v22191;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7385;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6737;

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
    r9 = v22713;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v22343;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7422;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v7435;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v22908;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v22970;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7087;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v23092;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140227248: sub rsp, 0x28
    rsp = 0x7fff001fefb0;

    // 0x14022724c: mov rax, rcx
    rax = v23946;

    // 0x14022724f: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x140227259: mov rbx, rcx
    rbx = v23946;

    // 0x14022725c: imul rbx, r8
    rbx = t314;

    // 0x140227260: mov r9, rbx
    r9 = v24086;

    // 0x140227263: shr r9, 0x20
    r9 = t315;

    // 0x140227267: mov rcx, rbx
    rcx = v24086;

    // 0x14022726a: shr rcx, 0x3c
    rcx = t316;

    // 0x14022726e: shr r9, cl
    r9 = t317;

    // 0x140227271: mov rsi, rdx
    rsi = v24002;

    // 0x140227274: mov rdx, qword ptr [rdx]
    rdx = 0x0;

    // 0x14022727c: xor rbx, r9
    rbx = t318;

    // 0x14022727f: imul rbx, r8
    rbx = t319;

    // 0x140227283: xor rbx, rax
    rbx = t320;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t321;
    *(uint8_t*)0x7fff001fee4e = t322;
    *(uint8_t*)0x7fff001fee4d = t323;
    *(uint8_t*)0x7fff001fee4c = t324;
    *(uint8_t*)0x7fff001fee4b = t325;
    *(uint8_t*)0x7fff001fee4a = t326;
    *(uint8_t*)0x7fff001fee49 = t327;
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
    *(uint8_t*)0x7fff001fee77 = t328;
    *(uint8_t*)0x7fff001fee76 = t329;
    *(uint8_t*)0x7fff001fee75 = t330;
    *(uint8_t*)0x7fff001fee74 = t331;
    *(uint8_t*)0x7fff001fee73 = t332;
    *(uint8_t*)0x7fff001fee72 = t333;
    *(uint8_t*)0x7fff001fee71 = t334;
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
    *(uint8_t*)0x7fff001fee97 = t335;
    *(uint8_t*)0x7fff001fee96 = t336;
    *(uint8_t*)0x7fff001fee95 = t337;
    *(uint8_t*)0x7fff001fee94 = t338;
    *(uint8_t*)0x7fff001fee93 = t339;
    *(uint8_t*)0x7fff001fee92 = t340;
    *(uint8_t*)0x7fff001fee91 = t341;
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
    *(uint8_t*)0x7fff001feecf = t342;
    *(uint8_t*)0x7fff001feece = t343;
    *(uint8_t*)0x7fff001feecd = t344;
    *(uint8_t*)0x7fff001feecc = t345;
    *(uint8_t*)0x7fff001feecb = t346;
    *(uint8_t*)0x7fff001feeca = t347;
    *(uint8_t*)0x7fff001feec9 = t348;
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
    *(uint8_t*)0x7fff001fee27 = t349;
    *(uint8_t*)0x7fff001fee26 = t350;
    *(uint8_t*)0x7fff001fee25 = t351;
    *(uint8_t*)0x7fff001fee24 = t352;
    *(uint8_t*)0x7fff001fee23 = t353;
    *(uint8_t*)0x7fff001fee22 = t354;
    *(uint8_t*)0x7fff001fee21 = t355;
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
    *(uint8_t*)0x7fff001fef2f = t356;
    *(uint8_t*)0x7fff001fef2e = t357;
    *(uint8_t*)0x7fff001fef2d = t358;
    *(uint8_t*)0x7fff001fef2c = t359;
    *(uint8_t*)0x7fff001fef2b = t360;
    *(uint8_t*)0x7fff001fef2a = t361;
    *(uint8_t*)0x7fff001fef29 = t362;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t363;
    *(uint8_t*)0x7fff001fef3e = t364;
    *(uint8_t*)0x7fff001fef3d = t365;
    *(uint8_t*)0x7fff001fef3c = t366;
    *(uint8_t*)0x7fff001fef3b = t367;
    *(uint8_t*)0x7fff001fef3a = t368;
    *(uint8_t*)0x7fff001fef39 = t369;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t370;
    *(uint8_t*)0x7fff001fef46 = t371;
    *(uint8_t*)0x7fff001fef45 = t372;
    *(uint8_t*)0x7fff001fef44 = t373;
    *(uint8_t*)0x7fff001fef43 = t374;
    *(uint8_t*)0x7fff001fef42 = t375;
    *(uint8_t*)0x7fff001fef41 = t376;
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
    *(uint8_t*)0x7fff001fef67 = t377;
    *(uint8_t*)0x7fff001fef66 = t378;
    *(uint8_t*)0x7fff001fef65 = t379;
    *(uint8_t*)0x7fff001fef64 = t380;
    *(uint8_t*)0x7fff001fef63 = t381;
    *(uint8_t*)0x7fff001fef62 = t382;
    *(uint8_t*)0x7fff001fef61 = t383;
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
    *(uint8_t*)0x7fff001fef97 = t384;
    *(uint8_t*)0x7fff001fef96 = t385;
    *(uint8_t*)0x7fff001fef95 = t386;
    *(uint8_t*)0x7fff001fef94 = t387;
    *(uint8_t*)0x7fff001fef93 = t388;
    *(uint8_t*)0x7fff001fef92 = t389;
    *(uint8_t*)0x7fff001fef91 = t390;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t391;
    *(uint8_t*)0x7fff001fef9e = t392;
    *(uint8_t*)0x7fff001fef9d = t393;
    *(uint8_t*)0x7fff001fef9c = t394;
    *(uint8_t*)0x7fff001fef9b = t395;
    *(uint8_t*)0x7fff001fef9a = t396;
    *(uint8_t*)0x7fff001fef99 = t397;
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
    *(uint8_t*)0x7fff001fefb7 = t398;
    *(uint8_t*)0x7fff001fefb6 = t399;
    *(uint8_t*)0x7fff001fefb5 = t400;
    *(uint8_t*)0x7fff001fefb4 = t401;
    *(uint8_t*)0x7fff001fefb3 = t402;
    *(uint8_t*)0x7fff001fefb2 = t403;
    *(uint8_t*)0x7fff001fefb1 = t404;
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

    // 0x1404401f3: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1402186d1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1402186df: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1402186f1: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x140218706: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2757;

    // 0x142238619: push rbp
    *(uint8_t*)0x7fff001fee37 = t377;
    *(uint8_t*)0x7fff001fee36 = t378;
    *(uint8_t*)0x7fff001fee35 = t379;
    *(uint8_t*)0x7fff001fee34 = t380;
    *(uint8_t*)0x7fff001fee33 = t381;
    *(uint8_t*)0x7fff001fee32 = t382;
    *(uint8_t*)0x7fff001fee31 = t383;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142238631: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v2820;

    // 0x14223863d: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t405;
    *(uint8_t*)0x7fff001fedce = t406;
    *(uint8_t*)0x7fff001fedcd = t407;
    *(uint8_t*)0x7fff001fedcc = t408;
    *(uint8_t*)0x7fff001fedcb = t409;
    *(uint8_t*)0x7fff001fedca = t410;
    *(uint8_t*)0x7fff001fedc9 = t411;
    *(uint64_t*)0x7fff001fedc8 = v2833;

    // 0x142238660: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = t412;
    *(uint8_t*)0x7fff001fee16 = t413;
    *(uint8_t*)0x7fff001fee15 = t414;
    *(uint8_t*)0x7fff001fee14 = t415;
    *(uint8_t*)0x7fff001fee13 = t416;
    *(uint8_t*)0x7fff001fee12 = t417;
    *(uint8_t*)0x7fff001fee11 = t418;
    *(uint64_t*)0x7fff001fee10 = v2859;

    // 0x14223868f: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v2818;

    // 0x1422386a1: mov qword ptr [rbp - 0x140], rcx
    *(uint64_t*)0x7fff001fecf0 = v2924;

    // 0x1422386cf: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422386d9: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1422387a2: mov qword ptr [rbp - 0x50], r12
    *(uint64_t*)0x7fff001fede0 = v2673;

    // 0x14223881b: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3412;

    // 0x142238830: cmp rax, r8
    *(bytes<0>*)<sym> = 0x1c1841e9ca0c90ca;

    // 0x14223883a: mov qword ptr [rbp - 0xb8], r9
    *(uint64_t*)0x7fff001fed78 = v3446;

    // 0x142238862: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t419;
    *(uint8_t*)0x7fff001fee1e = t420;
    *(uint8_t*)0x7fff001fee1d = t421;
    *(uint8_t*)0x7fff001fee1c = t422;
    *(uint8_t*)0x7fff001fee1b = t423;
    *(uint8_t*)0x7fff001fee1a = t424;
    *(uint8_t*)0x7fff001fee19 = t425;
    *(uint64_t*)0x7fff001fee18 = v3509;

    // 0x142238876: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xe59c05d5645134a5;

    // 0x142238889: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xe59c05d5645134a6;

    // 0x142238893: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v3566;

    // 0x1422388a3: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xd2a1e2dbbc55ba58;

    // 0x1422388a9: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v3598;

    // 0x142238948: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3660;

    // 0x142238a09: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4007;

    // 0x142238a26: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xf510061afb2feddb;

    // 0x142238a5c: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v4003;

    // 0x142238a6d: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x89a769570a988189;

    // 0x142238ab0: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xacd1ee2a8f7027ed;

    // 0x142238b2a: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xec2aa041bd8cd58d;

    // 0x142238b40: mov qword ptr [rbp - 0x108], rdx
    *(uint64_t*)0x7fff001fed28 = v3903;

    // 0x142238b73: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xcb7d034ae1cfd079;

    // 0x142238bb9: cmp r12, r8
    *(bytes<0>*)<sym> = 0x2714f6370e6b5b3d;

    // 0x142238bc4: mov qword ptr [rbp - 0x80], r11
    *(uint64_t*)0x7fff001fedb0 = v3537;

    // 0x142238be7: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v4595;

    // 0x142238bf2: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v4613;

    // 0x142238c0a: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4626;

    // 0x142238c36: mov qword ptr [rbp - 0xf8], r8
    *(uint64_t*)0x7fff001fed38 = v4692;

    // 0x142238c7f: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t426;
    *(uint8_t*)0x7fff001fed0e = t427;
    *(uint8_t*)0x7fff001fed0d = t428;
    *(uint8_t*)0x7fff001fed0c = t429;
    *(uint8_t*)0x7fff001fed0b = t430;
    *(uint8_t*)0x7fff001fed0a = t431;
    *(uint8_t*)0x7fff001fed09 = t432;
    *(uint64_t*)0x7fff001fed08 = v4744;

    // 0x142238c8e: mov qword ptr [rbp - 0x120], rdi
    *(uint64_t*)0x7fff001fed10 = v4759;

    // 0x142238c9d: mov qword ptr [rbp - 0x118], rsi
    *(uint64_t*)0x7fff001fed18 = v4774;

    // 0x142238ca7: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v4789;

    // 0x142238cb2: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t433;
    *(uint8_t*)0x7fff001fed4e = t434;
    *(uint8_t*)0x7fff001fed4d = t435;
    *(uint8_t*)0x7fff001fed4c = t436;
    *(uint8_t*)0x7fff001fed4b = t437;
    *(uint8_t*)0x7fff001fed4a = t438;
    *(uint8_t*)0x7fff001fed49 = t439;
    *(uint64_t*)0x7fff001fed48 = v4802;

    // 0x142238cbd: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = t440;
    *(uint8_t*)0x7fff001fed6e = t441;
    *(uint8_t*)0x7fff001fed6d = t442;
    *(uint8_t*)0x7fff001fed6c = t443;
    *(uint8_t*)0x7fff001fed6b = t444;
    *(uint8_t*)0x7fff001fed6a = t445;
    *(uint8_t*)0x7fff001fed69 = t446;
    *(uint64_t*)0x7fff001fed68 = v4815;

    // 0x142238cc8: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t447;
    *(uint8_t*)0x7fff001fed46 = t448;
    *(uint8_t*)0x7fff001fed45 = t449;
    *(uint8_t*)0x7fff001fed44 = t450;
    *(uint8_t*)0x7fff001fed43 = t451;
    *(uint8_t*)0x7fff001fed42 = t452;
    *(uint8_t*)0x7fff001fed41 = t453;
    *(uint64_t*)0x7fff001fed40 = v4828;

    // 0x142238cd6: mov qword ptr [rbp - 0x138], rdx
    *(uint64_t*)0x7fff001fecf8 = v4841;

    // 0x142238ceb: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t454;
    *(uint8_t*)0x7fff001fed26 = t455;
    *(uint8_t*)0x7fff001fed25 = t456;
    *(uint8_t*)0x7fff001fed24 = t457;
    *(uint8_t*)0x7fff001fed23 = t458;
    *(uint8_t*)0x7fff001fed22 = t459;
    *(uint8_t*)0x7fff001fed21 = t460;
    *(uint64_t*)0x7fff001fed20 = v4856;

    // 0x142238cf9: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t461;
    *(uint8_t*)0x7fff001fed06 = t462;
    *(uint8_t*)0x7fff001fed05 = t463;
    *(uint8_t*)0x7fff001fed04 = t464;
    *(uint8_t*)0x7fff001fed03 = t465;
    *(uint8_t*)0x7fff001fed02 = t466;
    *(uint8_t*)0x7fff001fed01 = t467;
    *(uint64_t*)0x7fff001fed00 = v4869;

    // 0x142238d45: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v4938;

    // 0x142238d99: cmp rdi, 0x1c
    *(bytes<0>*)<sym> = t468;

    // 0x142238d9d: adc r10d, 0
    *(bytes<0>*)<sym> = t469;

    // 0x142238db2: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = t470;
    *(uint8_t*)0x7fff001fed56 = t471;
    *(uint8_t*)0x7fff001fed55 = t472;
    *(uint8_t*)0x7fff001fed54 = t473;
    *(uint8_t*)0x7fff001fed53 = t474;
    *(uint8_t*)0x7fff001fed52 = t475;
    *(uint8_t*)0x7fff001fed51 = t476;
    *(uint64_t*)0x7fff001fed50 = v5058;

    // 0x142238dfb: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t477;
    *(uint8_t*)0x7fff001fed5e = t478;
    *(uint8_t*)0x7fff001fed5d = t479;
    *(uint8_t*)0x7fff001fed5c = t480;
    *(uint8_t*)0x7fff001fed5b = t481;
    *(uint8_t*)0x7fff001fed5a = t482;
    *(uint8_t*)0x7fff001fed59 = t483;
    *(uint64_t*)0x7fff001fed58 = v5197;

    // 0x142238e14: lea r9d, [rcx + rbx]
    *(bytes<0>*)<sym> = t484;

    // 0x142238e29: mov esi, ebx
    *(bytes<0>*)<sym> = t484;

    // 0x142238e2b: and esi, ecx
    *(bytes<0>*)<sym> = t485;

    // 0x142238e2d: and r14d, ecx
    *(bytes<0>*)<sym> = t486;

    // 0x142238e30: and r9d, ecx
    *(bytes<0>*)<sym> = t486;

    // 0x142238e39: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v5230;

    // 0x142238e41: mov r10d, ebx
    *(bytes<0>*)<sym> = t484;

    // 0x142238e44: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = t487;
    *(uint8_t*)0x7fff001fed76 = t488;
    *(uint8_t*)0x7fff001fed75 = t489;
    *(uint8_t*)0x7fff001fed74 = t490;
    *(uint8_t*)0x7fff001fed73 = t491;
    *(uint8_t*)0x7fff001fed72 = t492;
    *(uint8_t*)0x7fff001fed71 = t493;
    *(uint64_t*)0x7fff001fed70 = v5214;

    // 0x142238e4b: shr r10d, 0xf
    *(bytes<0>*)<sym> = t494;

    // 0x142238e53: and r10d, ecx
    *(bytes<0>*)<sym> = t495;

    // 0x142238e5d: cmp si, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142238e66: cmp r9w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142238e74: and r12d, ecx
    *(bytes<0>*)<sym> = t495;

    // 0x142238e7d: and ecx, r11d
    *(bytes<0>*)<sym> = t496;

    // 0x142238e80: shl r11d, 0xf
    *(bytes<0>*)<sym> = t497;

    // 0x142238e84: or r11d, r9d
    *(bytes<0>*)<sym> = t498;

    // 0x142238e8e: mov r9d, ebx
    *(bytes<0>*)<sym> = t484;

    // 0x142238e91: shr r9d, 0x1e
    *(bytes<0>*)<sym> = t499;

    // 0x142238e98: cmp r10w, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142238ea3: test r8d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142238eb4: cmp cx, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142238ebf: test edi, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142238edb: movzx eax, r9b
    *(bytes<0>*)<sym> = t500;
    *(bytes<0>*)<sym> = t501;

    // 0x142238edf: shl eax, 0x1e
    *(bytes<0>*)<sym> = t502;

    // 0x142238f0b: and r11d, 0x3fffffff
    *(bytes<0>*)<sym> = t503;

    // 0x142238f12: or r11d, eax
    *(bytes<0>*)<sym> = t504;

    // 0x142238f15: mov dword ptr [rbp - 0x74], r11d
    *(uint8_t*)0x7fff001fedbf = t505;
    *(uint8_t*)0x7fff001fedbe = t506;
    *(uint8_t*)0x7fff001fedbd = t507;
    *(uint8_t*)0x7fff001fedbc = t508;
    *(uint32_t*)0x7fff001fedbc = v5645;

    // 0x142238fec: mov qword ptr [rbp - 0xb0], rdi
    *(uint64_t*)0x7fff001fed80 = v5885;

    // 0x142239028: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v5933;

    // 0x142239033: mov qword ptr [rbp - 0xa0], r8
    *(uint64_t*)0x7fff001fed90 = v5946;

    // 0x14223904c: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v5983;

    // 0x142239061: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v6000;

    // 0x1422390a1: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v6065;

    // 0x14223913a: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6254;

    // 0x1422391a7: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddb = 0x87;
    *(uint8_t*)0x7fff001fedda = 0xfe;
    *(uint8_t*)0x7fff001fedd9 = 0xf;
    *(uint64_t*)0x7fff001fedd8 = v6376;

    // 0x142239202: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v6496;

    // 0x1422392a8: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v6648;

    // 0x142239374: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v6869;

    // 0x14223939a: cmp rdx, 0x14
    *(bytes<0>*)<sym> = t509;

    // 0x14223939e: adc esi, 0
    *(bytes<0>*)<sym> = t510;

    // 0x1422393b2: mov dword ptr [r9 + r8], ebx
    *(uint8_t*)0x7fff001fece3 = t505;
    *(uint8_t*)0x7fff001fece2 = t506;
    *(uint8_t*)0x7fff001fece1 = t507;
    *(uint32_t*)0x7fff001fece0 = v5645;

    // 0x142239465: cmp si, r9w
    *(bytes<0>*)<sym> = 0xc001;

    // 0x14223947e: cmp r10w, bx
    *(bytes<0>*)<sym> = 0xc001;

    // 0x1422394e9: cmp r12, rsi
    *(bytes<0>*)<sym> = 0xfffffffc00100000;

    // 0x1422394f4: mov qword ptr [r12], rsi
    *(uint64_t*)0x7fff001fee40 = v7350;

    // 0x1422394f8: mov qword ptr [r12 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t511;
    *(uint8_t*)0x7fff001fee4e = t512;
    *(uint8_t*)0x7fff001fee4d = t513;
    *(uint8_t*)0x7fff001fee4c = t514;
    *(uint8_t*)0x7fff001fee4b = t515;
    *(uint8_t*)0x7fff001fee4a = t516;
    *(uint8_t*)0x7fff001fee49 = t517;
    *(uint64_t*)0x7fff001fee48 = v6592;

    // 0x1422394fd: mov qword ptr [r12 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t518;
    *(uint8_t*)0x7fff001fee76 = t519;
    *(uint8_t*)0x7fff001fee75 = t520;
    *(uint8_t*)0x7fff001fee74 = t521;
    *(uint8_t*)0x7fff001fee73 = t522;
    *(uint8_t*)0x7fff001fee72 = t523;
    *(uint8_t*)0x7fff001fee71 = t524;
    *(uint64_t*)0x7fff001fee70 = v6610;

    // 0x142239506: mov qword ptr [r12 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7385;

    // 0x14223950b: mov qword ptr [r12 + 0x50], r15
    *(uint8_t*)0x7fff001fee97 = t525;
    *(uint8_t*)0x7fff001fee96 = t526;
    *(uint8_t*)0x7fff001fee95 = t527;
    *(uint8_t*)0x7fff001fee94 = t528;
    *(uint8_t*)0x7fff001fee93 = t529;
    *(uint8_t*)0x7fff001fee92 = t530;
    *(uint8_t*)0x7fff001fee91 = t531;
    *(uint64_t*)0x7fff001fee90 = v6737;

    // 0x142239514: mov qword ptr [r12 + 0xf0], rsi
    *(uint64_t*)0x7fff001fef30 = v7409;

    // 0x142239523: mov qword ptr [r12 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t532;
    *(uint8_t*)0x7fff001fef3e = t533;
    *(uint8_t*)0x7fff001fef3d = t534;
    *(uint8_t*)0x7fff001fef3c = t535;
    *(uint8_t*)0x7fff001fef3b = t536;
    *(uint8_t*)0x7fff001fef3a = t537;
    *(uint8_t*)0x7fff001fef39 = t538;
    *(uint64_t*)0x7fff001fef38 = v7422;

    // 0x142239532: mov qword ptr [r12 + 0x108], rsi
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v7435;

    // 0x142239541: mov qword ptr [r12 + 0x128], rsi
    *(uint64_t*)0x7fff001fef68 = v7448;

    // 0x142239549: mov qword ptr [r12 + 0x158], r8
    *(uint8_t*)0x7fff001fef9f = t539;
    *(uint8_t*)0x7fff001fef9e = t540;
    *(uint8_t*)0x7fff001fef9d = t541;
    *(uint8_t*)0x7fff001fef9c = t542;
    *(uint8_t*)0x7fff001fef9b = t543;
    *(uint8_t*)0x7fff001fef9a = t544;
    *(uint8_t*)0x7fff001fef99 = t545;
    *(uint64_t*)0x7fff001fef98 = v7087;

    // 0x142239555: cmp rbx, r9
    *(bytes<0>*)<sym> = 0x3ffec0000;

    // 0x1422395c2: mov qword ptr [r12 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t546;
    *(uint8_t*)0x7fff001fefb6 = t547;
    *(uint8_t*)0x7fff001fefb5 = t548;
    *(uint8_t*)0x7fff001fefb4 = t549;
    *(uint8_t*)0x7fff001fefb3 = t550;
    *(uint8_t*)0x7fff001fefb2 = t551;
    *(uint8_t*)0x7fff001fefb1 = t552;
    *(uint64_t*)0x7fff001fefb0 = v7603;

    // 0x142239660: mov ebx, edx
    *(bytes<0>*)<sym> = t553;

    // 0x142239662: sub ebx, r10d
    *(bytes<0>*)<sym> = t554;

    // 0x14223966e: sub ebx, r11d
    *(bytes<0>*)<sym> = t555;

    // 0x1422396cc: sub edx, r8d
    *(bytes<0>*)<sym> = t556;

    // 0x1422396da: sub edx, r9d
    *(bytes<0>*)<sym> = t557;

    // 0x140d91512: push rbp
    *(uint8_t*)0x7fff001fee37 = t558;
    *(uint8_t*)0x7fff001fee36 = t559;
    *(uint8_t*)0x7fff001fee35 = t560;
    *(uint8_t*)0x7fff001fee34 = t561;
    *(uint8_t*)0x7fff001fee33 = t562;
    *(uint8_t*)0x7fff001fee32 = t563;
    *(uint8_t*)0x7fff001fee31 = t564;
    *(uint64_t*)0x7fff001fee30 = v8540;

    // 0x140d91546: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x42ab07e0ce566aad;

    // 0x140d9154f: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v8600;

    // 0x140d91562: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x42ab07e0ce566aae;

    // 0x140d9156b: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v8632;

    // 0x140d9157b: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x71beb579a56650a2;

    // 0x140d91581: mov qword ptr [rbp - 0x258], rdx
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v8664;

    // 0x140d91592: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x71beb579a56650a1;

    // 0x140d91595: mov qword ptr [rbp - 0x1a0], r8
    *(uint8_t*)0x7fff001fec97 = 0xd4;
    *(uint8_t*)0x7fff001fec96 = 0x3c;
    *(uint8_t*)0x7fff001fec95 = 0x4d;
    *(uint8_t*)0x7fff001fec94 = 0x53;
    *(uint8_t*)0x7fff001fec93 = 0x46;
    *(uint8_t*)0x7fff001fec92 = 0xa2;
    *(uint8_t*)0x7fff001fec91 = 0x98;
    *(uint64_t*)0x7fff001fec90 = v8571;

    // 0x140d915a6: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v8709;

    // 0x140d915ba: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x6cb587906f92964;

    // 0x140d91633: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = t565;
    *(uint8_t*)0x7fff001fec86 = t566;
    *(uint8_t*)0x7fff001fec85 = t567;
    *(uint8_t*)0x7fff001fec84 = t568;
    *(uint8_t*)0x7fff001fec83 = t569;
    *(uint8_t*)0x7fff001fec82 = t570;
    *(uint8_t*)0x7fff001fec81 = t571;
    *(uint64_t*)0x7fff001fec80 = v8869;

    // 0x140d9164a: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = t572;
    *(uint8_t*)0x7fff001fedce = t573;
    *(uint8_t*)0x7fff001fedcd = t574;
    *(uint8_t*)0x7fff001fedcc = t575;
    *(uint8_t*)0x7fff001fedcb = t576;
    *(uint8_t*)0x7fff001fedca = t577;
    *(uint8_t*)0x7fff001fedc9 = t578;
    *(uint64_t*)0x7fff001fedc8 = v8800;

    // 0x140d91670: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = t579;
    *(uint8_t*)0x7fff001fecf6 = t580;
    *(uint8_t*)0x7fff001fecf5 = t581;
    *(uint8_t*)0x7fff001fecf4 = t582;
    *(uint8_t*)0x7fff001fecf3 = t583;
    *(uint8_t*)0x7fff001fecf2 = t584;
    *(uint8_t*)0x7fff001fecf1 = t585;
    *(uint64_t*)0x7fff001fecf0 = v8838;

    // 0x140d91686: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t586;
    *(uint8_t*)0x7fff001fecfe = t587;
    *(uint8_t*)0x7fff001fecfd = t588;
    *(uint8_t*)0x7fff001fecfc = t589;
    *(uint8_t*)0x7fff001fecfb = t590;
    *(uint8_t*)0x7fff001fecfa = t591;
    *(uint8_t*)0x7fff001fecf9 = t592;
    *(uint64_t*)0x7fff001fecf8 = v8978;

    // 0x140d916cf: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t593;
    *(uint8_t*)0x7fff001fed5e = t594;
    *(uint8_t*)0x7fff001fed5d = t595;
    *(uint8_t*)0x7fff001fed5c = t596;
    *(uint8_t*)0x7fff001fed5b = t597;
    *(uint8_t*)0x7fff001fed5a = t598;
    *(uint8_t*)0x7fff001fed59 = t599;
    *(uint64_t*)0x7fff001fed58 = v9065;

    // 0x140d9177e: mov qword ptr [rbp - 0xd0], r13
    *(uint64_t*)0x7fff001fed60 = v9198;

    // 0x140d917d1: mov qword ptr [rbp - 0x28], r12
    *(uint64_t*)0x7fff001fee08 = v8745;

    // 0x140d917f5: mov qword ptr [rbp - 0x250], r10
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v9413;

    // 0x140d917ff: mov qword ptr [rbp - 0x248], rdx
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v9431;

    // 0x140d9180c: mov qword ptr [rbp - 0x278], rcx
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v9446;

    // 0x140d91897: mov qword ptr [rbp - 0x2d0], r9
    *(uint8_t*)0x7fff001feb67 = t600;
    *(uint8_t*)0x7fff001feb66 = t601;
    *(uint8_t*)0x7fff001feb65 = t602;
    *(uint8_t*)0x7fff001feb64 = t603;
    *(uint8_t*)0x7fff001feb63 = t604;
    *(uint8_t*)0x7fff001feb62 = t605;
    *(uint8_t*)0x7fff001feb61 = t606;
    *(uint64_t*)0x7fff001feb60 = v9598;

    // 0x140d918ce: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d91907: mov qword ptr [rbp - 0x1a8], r10
    *(uint8_t*)0x7fff001fec8f = 0xf3;
    *(uint8_t*)0x7fff001fec8e = 0xcd;
    *(uint8_t*)0x7fff001fec8d = 0x88;
    *(uint8_t*)0x7fff001fec8c = 0xcc;
    *(uint64_t*)0x7fff001fec88 = v9641;

    // 0x140d9191a: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d9195c: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d9195f: mov qword ptr [rbp - 0x2b0], r15
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x7f;
    *(uint8_t*)0x7fff001feb84 = 0xff;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x1f;
    *(uint8_t*)0x7fff001feb81 = 0xee;
    *(uint64_t*)0x7fff001feb80 = v8567;

    // 0x140d91969: mov qword ptr [rbp - 0x280], rcx
    *(uint8_t*)0x7fff001febb7 = 0xcc;
    *(uint8_t*)0x7fff001febb6 = 0x94;
    *(uint8_t*)0x7fff001febb5 = 0x12;
    *(uint8_t*)0x7fff001febb4 = 0x77;
    *(uint8_t*)0x7fff001febb3 = 0x20;
    *(uint8_t*)0x7fff001febb2 = 0x6;
    *(uint8_t*)0x7fff001febb1 = 0x97;
    *(uint64_t*)0x7fff001febb0 = v9838;

    // 0x140d91974: mov qword ptr [rbp - 0x240], rcx
    *(uint8_t*)0x7fff001febf7 = t607;
    *(uint8_t*)0x7fff001febf6 = t608;
    *(uint8_t*)0x7fff001febf5 = t609;
    *(uint8_t*)0x7fff001febf4 = t610;
    *(uint8_t*)0x7fff001febf3 = t611;
    *(uint8_t*)0x7fff001febf2 = t612;
    *(uint8_t*)0x7fff001febf1 = t613;
    *(uint64_t*)0x7fff001febf0 = v9851;

    // 0x140d9197f: mov qword ptr [rbp - 0x2c0], rcx
    *(uint8_t*)0x7fff001feb77 = t614;
    *(uint8_t*)0x7fff001feb76 = t615;
    *(uint8_t*)0x7fff001feb75 = t616;
    *(uint8_t*)0x7fff001feb74 = t617;
    *(uint8_t*)0x7fff001feb73 = t618;
    *(uint8_t*)0x7fff001feb72 = t619;
    *(uint8_t*)0x7fff001feb71 = t620;
    *(uint64_t*)0x7fff001feb70 = v9864;

    // 0x140d9198a: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v9877;

    // 0x140d91998: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v9890;

    // 0x140d919a3: mov qword ptr [rbp - 0x288], rcx
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x1;
    *(uint8_t*)0x7fff001febab = 0x40;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x3d;
    *(uint64_t*)0x7fff001feba8 = v9903;

    // 0x140d919b1: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = t621;
    *(uint8_t*)0x7fff001fec7e = t622;
    *(uint8_t*)0x7fff001fec7d = t623;
    *(uint8_t*)0x7fff001fec7c = t624;
    *(uint8_t*)0x7fff001fec7b = t625;
    *(uint8_t*)0x7fff001fec7a = t626;
    *(uint8_t*)0x7fff001fec79 = t627;
    *(uint64_t*)0x7fff001fec78 = v9916;

    // 0x140d919bf: mov qword ptr [rbp - 0x2c8], rcx
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v9929;

    // 0x140d919cd: mov qword ptr [rbp - 0x2d8], rcx
    *(uint8_t*)0x7fff001feb5f = t628;
    *(uint8_t*)0x7fff001feb5e = t629;
    *(uint8_t*)0x7fff001feb5d = t630;
    *(uint8_t*)0x7fff001feb5c = t631;
    *(uint8_t*)0x7fff001feb5b = t632;
    *(uint8_t*)0x7fff001feb5a = t633;
    *(uint8_t*)0x7fff001feb59 = t634;
    *(uint64_t*)0x7fff001feb58 = v9942;

    // 0x140d919db: mov qword ptr [rbp - 0x2e0], rcx
    *(uint8_t*)0x7fff001feb57 = t635;
    *(uint8_t*)0x7fff001feb56 = t636;
    *(uint8_t*)0x7fff001feb55 = t637;
    *(uint8_t*)0x7fff001feb54 = t638;
    *(uint8_t*)0x7fff001feb53 = t639;
    *(uint8_t*)0x7fff001feb52 = t640;
    *(uint8_t*)0x7fff001feb51 = t641;
    *(uint64_t*)0x7fff001feb50 = v9955;

    // 0x140d919e9: mov qword ptr [rbp - 0x2e8], rcx
    *(uint8_t*)0x7fff001feb4f = t642;
    *(uint8_t*)0x7fff001feb4e = t643;
    *(uint8_t*)0x7fff001feb4d = t644;
    *(uint8_t*)0x7fff001feb4c = t645;
    *(uint8_t*)0x7fff001feb4b = t646;
    *(uint8_t*)0x7fff001feb4a = t647;
    *(uint8_t*)0x7fff001feb49 = t648;
    *(uint64_t*)0x7fff001feb48 = v9968;

    // 0x140d919f7: mov dword ptr [rbp - 0x270], ecx
    *(uint8_t*)0x7fff001febc3 = 0x7d;
    *(uint8_t*)0x7fff001febc2 = 0x76;
    *(uint8_t*)0x7fff001febc1 = 0xfd;
    *(uint8_t*)0x7fff001febc0 = 0xcf;
    *(uint32_t*)0x7fff001febc0 = 0x7d76fdcf;

    // 0x140d91a04: mov qword ptr [rbp - 0x2f0], rcx
    *(uint8_t*)0x7fff001feb47 = 0x80;
    *(uint8_t*)0x7fff001feb46 = 0x2f;
    *(uint8_t*)0x7fff001feb45 = 0x93;
    *(uint8_t*)0x7fff001feb44 = 0xd7;
    *(uint8_t*)0x7fff001feb43 = 0xe9;
    *(uint8_t*)0x7fff001feb42 = 0x10;
    *(uint8_t*)0x7fff001feb41 = 0x35;
    *(uint64_t*)0x7fff001feb40 = v9990;

    // 0x140d91a12: mov qword ptr [rbp - 0x2f8], rcx
    *(uint8_t*)0x7fff001feb3f = 0xe4;
    *(uint8_t*)0x7fff001feb3e = 0xcb;
    *(uint8_t*)0x7fff001feb3d = 0x1b;
    *(uint8_t*)0x7fff001feb3c = 0xd;
    *(uint8_t*)0x7fff001feb3b = 0x46;
    *(uint8_t*)0x7fff001feb3a = 0x98;
    *(uint8_t*)0x7fff001feb39 = 0x54;
    *(uint64_t*)0x7fff001feb38 = v10003;

    // 0x140d91a1d: mov qword ptr [rax + rcx], r14
    *(uint64_t*)0x7fff001fed28 = v9085;

    // 0x140d91a64: mov qword ptr [rbp - 0x160], rax
    *(uint64_t*)0x7fff001fecd0 = v10097;

    // 0x140d91aaa: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v10173;

    // 0x140d91af0: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v10249;

    // 0x140d91b33: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v10325;

    // 0x140d91b79: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v10401;

    // 0x140d91bbf: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v10477;

    // 0x140d91c01: mov dword ptr [rbp - 0x198], eax
    *(uint32_t*)0x7fff001fec98 = 0x0;

    // 0x140d91c26: cmp r11d, eax
    *(bytes<0>*)<sym> = 0x8;

    // 0x140d91c2c: mov qword ptr [rbp - 0xf0], r10
    *(uint64_t*)0x7fff001fed40 = v10582;

    // 0x140d91c45: mov qword ptr [rbp - 0x158], r14
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v9085;

    // 0x140d91c50: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d91c58: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v10674;

    // 0x140d91c5f: mov qword ptr [rsi + rdx], rcx
    *(uint8_t*)0x7fff001fed2f = 0x31;
    *(uint8_t*)0x7fff001fed2e = 0x19;
    *(uint8_t*)0x7fff001fed2d = 0x3b;
    *(uint8_t*)0x7fff001fed2c = 0x71;
    *(uint64_t*)0x7fff001fed28 = v10501;

    // 0x140d91c88: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint64_t*)0x7fff001feda8 = v10758;

    // 0x140d91c92: mov qword ptr [rbp - 0xb8], r8
    *(uint64_t*)0x7fff001fed78 = v10040;

    // 0x140d91ccd: cmp r12d, 0xc
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d91ce2: test edi, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d91d1a: mov dword ptr [rbp - 0x26c], edi
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint32_t*)0x7fff001febc4 = 0x0;

    // 0x140d91d31: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v10977;

    // 0x140d91d49: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v11010;

    // 0x140d91d8b: mov qword ptr [rbp - 0x2b8], r10
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint64_t*)0x7fff001feb78 = v10959;

    // 0x140d91d9d: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v11128;

    // 0x140d91da9: mov dword ptr [rbp - 0xe0], ecx
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x140d91db6: mov dword ptr [rbp - 0x220], r14d
    *(uint32_t*)0x7fff001fec10 = 0x0;

    // 0x140d91dc9: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d91dd0: cmp edx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d91dfd: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v11273;

    // 0x140d91e01: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d91e08: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x16d07;

    // 0x140d91e3a: cmp edi, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d91e53: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d91eb1: mov dword ptr [rbp - 0x230], ebx
    *(uint32_t*)0x7fff001fec00 = 0x0;

    // 0x140d91edb: mov qword ptr [rbp - 0x148], r14
    *(uint64_t*)0x7fff001fece8 = v11456;

    // 0x140d91eed: mov qword ptr [rbp - 0x238], rbx
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x7f;
    *(uint8_t*)0x7fff001febfc = 0xff;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x1f;
    *(uint8_t*)0x7fff001febf9 = 0xed;
    *(uint64_t*)0x7fff001febf8 = v11612;

    // 0x140d91f06: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v11645;

    // 0x140d91f13: mov qword ptr [rbp - 0x150], r9
    *(uint64_t*)0x7fff001fece0 = v11552;

    // 0x140d91f32: mov dword ptr [rbp - 0x12c], ebx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint32_t*)0x7fff001fed04 = 0x0;

    // 0x140d91f55: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v11751;

    // 0x140d91f72: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v11790;

    // 0x140d91f76: cmp eax, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d91f88: mov qword ptr [rbp - 0x228], r9
    *(uint64_t*)0x7fff001fec08 = v11826;

    // 0x140d91f8f: cmp eax, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d91fe0: cmp dword ptr [rbp - 0x230], r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d91ff9: cmp r14d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d92018: mov dword ptr [rbp - 0x218], ecx
    *(uint32_t*)0x7fff001fec18 = 0x0;

    // 0x140d92031: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint64_t*)0x7fff001fed98 = v12018;

    // 0x140d9204f: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v12119;

    // 0x140d92053: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d92068: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x1f966;

    // 0x140d92080: cmp edx, dword ptr [rbp - 0x198]
    *(bytes<0>*)<sym> = 0x14;

    // 0x140d9209e: cmp ecx, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d920e8: mov qword ptr [rbp - 0x180], rcx
    *(uint64_t*)0x7fff001fecb0 = v12331;

    // 0x140d920f7: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v12353;

    // 0x140d92104: mov dword ptr [rbp - 0x124], ecx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint32_t*)0x7fff001fed0c = 0x0;

    // 0x140d92124: mov dword ptr [rbp - 0x210], ecx
    *(uint32_t*)0x7fff001fec20 = 0x0;

    // 0x140d9215c: mov dword ptr [rbp - 0x120], r9d
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint32_t*)0x7fff001fed10 = 0x0;

    // 0x140d92198: cmp eax, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d921b1: cmp eax, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d921d3: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d921e2: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x2f87;

    // 0x140d92214: cmp eax, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d92228: test edx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d9226b: imul edi, ecx
    *(bytes<0>*)<sym> = t649;

    // 0x140d92288: mov qword ptr [rbp - 0x1f8], rdx
    *(uint64_t*)0x7fff001fec38 = v12904;

    // 0x140d92291: shr edx, 0x11
    *(bytes<0>*)<sym> = t650;

    // 0x140d92297: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = t651;
    *(uint8_t*)0x7fff001fec9e = t652;
    *(uint8_t*)0x7fff001fec9d = t653;
    *(uint8_t*)0x7fff001fec9c = t654;
    *(uint8_t*)0x7fff001fec9b = t655;
    *(uint8_t*)0x7fff001fec9a = t656;
    *(uint8_t*)0x7fff001fec99 = t657;
    *(uint64_t*)0x7fff001fec98 = v12927;

    // 0x140d922a3: mov dword ptr [rbp - 0x200], ebx
    *(uint32_t*)0x7fff001fec30 = 0x0;

    // 0x140d922ae: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t658;
    *(uint8_t*)0x7fff001fee06 = t659;
    *(uint8_t*)0x7fff001fee05 = t660;
    *(uint8_t*)0x7fff001fee04 = t661;
    *(uint8_t*)0x7fff001fee03 = t662;
    *(uint8_t*)0x7fff001fee02 = t663;
    *(uint8_t*)0x7fff001fee01 = t664;
    *(uint64_t*)0x7fff001fee00 = v12867;

    // 0x140d922b2: shr edx, 0x10
    *(bytes<0>*)<sym> = t665;

    // 0x140d922b5: mov dword ptr [rbp - 0x128], edx
    *(uint8_t*)0x7fff001fed0b = t666;
    *(uint8_t*)0x7fff001fed0a = t667;
    *(uint8_t*)0x7fff001fed09 = t668;
    *(uint32_t*)0x7fff001fed08 = v12978;

    // 0x140d92301: and ebx, ecx
    *(bytes<0>*)<sym> = t669;

    // 0x140d92306: mov dword ptr [rbp - 0x208], ebx
    *(uint8_t*)0x7fff001fec2b = t670;
    *(uint8_t*)0x7fff001fec2a = t671;
    *(uint8_t*)0x7fff001fec29 = t672;
    *(uint32_t*)0x7fff001fec28 = v13072;

    // 0x140d9230c: and r11d, ecx
    *(bytes<0>*)<sym> = t669;

    // 0x140d92317: and r8d, ebx
    *(bytes<0>*)<sym> = t673;

    // 0x140d9231a: add r8d, r8d
    *(bytes<0>*)<sym> = t674;

    // 0x140d9231d: add ebx, esi
    *(bytes<0>*)<sym> = t675;

    // 0x140d9231f: neg r8d
    *(bytes<0>*)<sym> = t676;

    // 0x140d92322: add r8d, esi
    *(bytes<0>*)<sym> = t677;

    // 0x140d92325: add r8d, 0x3e3c
    *(bytes<0>*)<sym> = t678;

    // 0x140d9232c: and esi, ecx
    *(bytes<0>*)<sym> = t669;

    // 0x140d9232e: and ebx, ecx
    *(bytes<0>*)<sym> = t679;

    // 0x140d92336: cmp r11d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d9233d: cmp r11d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d92344: mov ecx, edx
    *(bytes<0>*)<sym> = t680;

    // 0x140d92346: and ecx, 0x3efc
    *(bytes<0>*)<sym> = t681;

    // 0x140d9234c: and r8d, r14d
    *(bytes<0>*)<sym> = t682;

    // 0x140d92352: cmp r8d, ebx
    *(bytes<0>*)<sym> = t683;

    // 0x140d92359: cmp ebx, esi
    *(bytes<0>*)<sym> = t684;

    // 0x140d9235f: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v13248;

    // 0x140d92363: lea eax, [r9 + rcx*2]
    *(bytes<0>*)<sym> = t685;

    // 0x140d9236b: sub edx, eax
    *(bytes<0>*)<sym> = t686;

    // 0x140d9236d: shl edx, 0x11
    *(bytes<0>*)<sym> = t687;

    // 0x140d92370: lea eax, [rdx + r8]
    *(bytes<0>*)<sym> = t688;

    // 0x140d92374: add eax, 0x7df80000
    *(bytes<0>*)<sym> = t689;

    // 0x140d92379: mov dword ptr [rbp - 0x148], eax
    *(uint8_t*)0x7fff001feceb = t690;
    *(uint8_t*)0x7fff001fecea = t691;
    *(uint8_t*)0x7fff001fece9 = t692;
    *(uint32_t*)0x7fff001fece8 = v13292;

    // 0x140d9238c: cmp r12, rax
    *(bytes<0>*)<sym> = 0x6cb587906f92963;

    // 0x140d923c5: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t693;
    *(uint8_t*)0x7fff001fedfe = t694;
    *(uint8_t*)0x7fff001fedfd = t695;
    *(uint8_t*)0x7fff001fedfc = t696;
    *(uint8_t*)0x7fff001fedfb = t697;
    *(uint8_t*)0x7fff001fedfa = t698;
    *(uint8_t*)0x7fff001fedf9 = t699;
    *(uint64_t*)0x7fff001fedf8 = v13363;

    // 0x140d923dd: cmp esi, 0x1c
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d923f7: test r9d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d92485: mov qword ptr [rbp - 0x228], rcx
    *(uint8_t*)0x7fff001fec0f = 0x23;
    *(uint8_t*)0x7fff001fec0e = 0xd7;
    *(uint8_t*)0x7fff001fec0d = 0x4;
    *(uint8_t*)0x7fff001fec0c = 0xda;
    *(uint8_t*)0x7fff001fec0b = 0xb;
    *(uint8_t*)0x7fff001fec0a = 0x80;
    *(uint8_t*)0x7fff001fec09 = 0x8;
    *(uint64_t*)0x7fff001fec08 = v13597;

    // 0x140d92511: mov qword ptr [rbp - 0x2a8], r10
    *(uint8_t*)0x7fff001feb8f = 0xdc;
    *(uint8_t*)0x7fff001feb8e = 0x29;
    *(uint8_t*)0x7fff001feb8d = 0x7b;
    *(uint8_t*)0x7fff001feb8c = 0x24;
    *(uint8_t*)0x7fff001feb8b = 0xf4;
    *(uint8_t*)0x7fff001feb8a = 0x9f;
    *(uint8_t*)0x7fff001feb89 = 0xe7;
    *(uint64_t*)0x7fff001feb88 = v13778;

    // 0x140d9256d: cmp rbx, r9
    *(bytes<0>*)<sym> = v13689;

    // 0x140d9257e: mov dword ptr [r13 + r11], edx
    *(uint8_t*)0x7fff001fed2b = t690;
    *(uint8_t*)0x7fff001fed2a = t691;
    *(uint8_t*)0x7fff001fed29 = t692;
    *(uint32_t*)0x7fff001fed28 = v13292;

    // 0x140d92583: cmp r8, r9
    *(bytes<0>*)<sym> = v13811;

    // 0x140d92598: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0x6edfb6;

    // 0x140d925a4: cmp esi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d925e9: cmp r15d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d925f9: test r8d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d9260d: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x1b2e182;

    // 0x140d92632: mov qword ptr [rbp - 0x230], rax
    *(uint8_t*)0x7fff001fec07 = 0x45;
    *(uint8_t*)0x7fff001fec06 = 0x8b;
    *(uint8_t*)0x7fff001fec05 = 0x65;
    *(uint8_t*)0x7fff001fec04 = 0xc3;
    *(uint8_t*)0x7fff001fec03 = 0x4;
    *(uint8_t*)0x7fff001fec02 = 0x6e;
    *(uint8_t*)0x7fff001fec01 = 0xdf;
    *(uint64_t*)0x7fff001fec00 = v14222;

    // 0x140d92694: mov qword ptr [rbp - 0x298], rax
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x1;
    *(uint8_t*)0x7fff001feb9b = 0x40;
    *(uint8_t*)0x7fff001feb9a = 0x22;
    *(uint8_t*)0x7fff001feb99 = 0x72;
    *(uint64_t*)0x7fff001feb98 = v14329;

    // 0x140d926aa: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v14352;

    // 0x140d926cf: mov qword ptr [rbp - 0x1f0], rcx
    *(uint8_t*)0x7fff001fec47 = t700;
    *(uint8_t*)0x7fff001fec46 = t701;
    *(uint8_t*)0x7fff001fec45 = t702;
    *(uint8_t*)0x7fff001fec44 = t703;
    *(uint8_t*)0x7fff001fec43 = t704;
    *(uint8_t*)0x7fff001fec42 = t705;
    *(uint8_t*)0x7fff001fec41 = t706;
    *(uint64_t*)0x7fff001fec40 = v14378;

    // 0x140d926f1: mov qword ptr [rbp - 0x1e8], rsi
    *(uint8_t*)0x7fff001fec4f = t707;
    *(uint8_t*)0x7fff001fec4e = t708;
    *(uint8_t*)0x7fff001fec4d = t709;
    *(uint8_t*)0x7fff001fec4c = t710;
    *(uint8_t*)0x7fff001fec4b = t711;
    *(uint8_t*)0x7fff001fec4a = t712;
    *(uint8_t*)0x7fff001fec49 = t713;
    *(uint64_t*)0x7fff001fec48 = v14419;

    // 0x140d9270c: mov qword ptr [rbp - 0x2a0], rdi
    *(uint8_t*)0x7fff001feb97 = t714;
    *(uint8_t*)0x7fff001feb96 = t715;
    *(uint8_t*)0x7fff001feb95 = t716;
    *(uint8_t*)0x7fff001feb94 = t717;
    *(uint8_t*)0x7fff001feb93 = t718;
    *(uint8_t*)0x7fff001feb92 = t719;
    *(uint8_t*)0x7fff001feb91 = t720;
    *(uint64_t*)0x7fff001feb90 = v14474;

    // 0x140d9275d: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v14586;

    // 0x140d9279e: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v14688;

    // 0x140d927b0: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v14739;

    // 0x140d927d1: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v14802;

    // 0x140d927fc: and r9d, 0x7fffde26
    *(bytes<0>*)<sym> = t721;

    // 0x140d92803: add r9d, r9d
    *(bytes<0>*)<sym> = t722;

    // 0x140d9280a: add ebx, 0x1de26
    *(bytes<0>*)<sym> = t723;

    // 0x140d92813: sub ebx, r9d
    *(bytes<0>*)<sym> = t724;

    // 0x140d92816: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = t725;
    *(uint8_t*)0x7fff001fed46 = t726;
    *(uint8_t*)0x7fff001fed45 = t727;
    *(uint8_t*)0x7fff001fed44 = t728;
    *(uint8_t*)0x7fff001fed43 = t729;
    *(uint8_t*)0x7fff001fed42 = t730;
    *(uint8_t*)0x7fff001fed41 = t731;
    *(uint64_t*)0x7fff001fed40 = v14926;

    // 0x140d9282f: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v14956;

    // 0x140d9286d: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v15044;

    // 0x140d9287b: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v15076;

    // 0x140d92889: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v15108;

    // 0x140d9288d: and ecx, ebx
    *(bytes<0>*)<sym> = t669;

    // 0x140d9288f: mov dword ptr [rbp - 0x170], ecx
    *(uint8_t*)0x7fff001fecc3 = t732;
    *(uint8_t*)0x7fff001fecc2 = t733;
    *(uint8_t*)0x7fff001fecc1 = t734;
    *(uint32_t*)0x7fff001fecc0 = v15126;

    // 0x140d928a1: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v15155;

    // 0x140d928a5: and r15d, ebx
    *(bytes<0>*)<sym> = t669;

    // 0x140d928a8: mov dword ptr [rbp - 0x178], r15d
    *(uint8_t*)0x7fff001fecbb = t735;
    *(uint8_t*)0x7fff001fecba = t736;
    *(uint8_t*)0x7fff001fecb9 = t737;
    *(uint32_t*)0x7fff001fecb8 = v15173;

    // 0x140d928af: and r12d, ebx
    *(bytes<0>*)<sym> = t738;

    // 0x140d928b2: mov dword ptr [rbp - 0x180], r12d
    *(uint8_t*)0x7fff001fecb3 = t739;
    *(uint8_t*)0x7fff001fecb2 = t740;
    *(uint8_t*)0x7fff001fecb1 = t741;
    *(uint32_t*)0x7fff001fecb0 = v15188;

    // 0x140d928c9: mov qword ptr [rbp - 0xa0], r9
    *(uint64_t*)0x7fff001fed90 = v15215;

    // 0x140d928d3: cmp dword ptr [rbp - 0xe8], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d928e2: cmp dword ptr [rbp - 0xc0], edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d928ee: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v15268;

    // 0x140d928fa: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d92901: cmp dword ptr [rbp - 0x54], esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d9290a: mov dword ptr [rbp - 0xe8], edx
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x140d92915: cmp edx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d9294a: cmp dword ptr [rbp - 0x120], r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d92957: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v15419;

    // 0x140d92964: cmp r9d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d92993: cmp dword ptr [rbp - 0x190], esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d9299c: mov dword ptr [rbp - 0x190], eax
    *(uint32_t*)0x7fff001feca0 = 0x0;

    // 0x140d929a8: cmp edx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d929cf: mov dword ptr [rbp - 0x78], r10d
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x140d929d9: mov dword ptr [rbp - 0x188], r12d
    *(uint32_t*)0x7fff001feca8 = 0x0;

    // 0x140d929ed: mov dword ptr [rbp - 0x60], eax
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x140d929f9: cmp dword ptr [rbp - 0x12c], r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d92a03: mov dword ptr [rbp - 0x28], eax
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x140d92a08: cmp dword ptr [rbp - 8], esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d92a40: mov dword ptr [rbp - 0x38], edi
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x140d92a54: cmp dword ptr [rbp - 0x40], r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d92a5b: mov dword ptr [rbp - 0x48], eax
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x140d92b26: cmp ecx, dword ptr [rbp - 0x208]
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d92b35: sub r13d, r11d
    *(bytes<0>*)<sym> = t742;

    // 0x140d92b3e: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d92b82: sub r13d, eax
    *(bytes<0>*)<sym> = t743;

    // 0x140d92b91: and ecx, eax
    *(bytes<0>*)<sym> = t744;

    // 0x140d92b93: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t745;
    *(uint8_t*)0x7fff001fed46 = t746;
    *(uint8_t*)0x7fff001fed45 = t747;
    *(uint8_t*)0x7fff001fed44 = t748;
    *(uint8_t*)0x7fff001fed43 = t749;
    *(uint8_t*)0x7fff001fed42 = t750;
    *(uint8_t*)0x7fff001fed41 = t751;
    *(uint64_t*)0x7fff001fed40 = v16318;

    // 0x140d92b9c: shr eax, 0x10
    *(bytes<0>*)<sym> = t752;

    // 0x140d92b9f: lea eax, [rax + r13*2]
    *(bytes<0>*)<sym> = t753;

    // 0x140d92ba3: and eax, 0x50bb
    *(bytes<0>*)<sym> = t754;

    // 0x140d92bae: cmp esi, ecx
    *(bytes<0>*)<sym> = t755;

    // 0x140d92bb4: cmp esi, edx
    *(bytes<0>*)<sym> = t756;

    // 0x140d92bbb: sub r13d, eax
    *(bytes<0>*)<sym> = t757;

    // 0x140d92c3f: mov qword ptr [rbp - 0x208], r10
    *(uint8_t*)0x7fff001fec2f = t758;
    *(uint8_t*)0x7fff001fec2e = t759;
    *(uint8_t*)0x7fff001fec2d = t760;
    *(uint8_t*)0x7fff001fec2c = t761;
    *(uint8_t*)0x7fff001fec2b = t762;
    *(uint8_t*)0x7fff001fec2a = t763;
    *(uint8_t*)0x7fff001fec29 = t764;
    *(uint64_t*)0x7fff001fec28 = v16517;

    // 0x140d92cab: shl r13d, 0x11
    *(bytes<0>*)<sym> = t765;

    // 0x140d92caf: mov qword ptr [rbp - 0x198], r13
    *(uint8_t*)0x7fff001fec9f = t766;
    *(uint8_t*)0x7fff001fec9e = t767;
    *(uint8_t*)0x7fff001fec9d = t768;
    *(uint8_t*)0x7fff001fec9c = t769;
    *(uint8_t*)0x7fff001fec9b = t770;
    *(uint8_t*)0x7fff001fec9a = t771;
    *(uint8_t*)0x7fff001fec99 = t772;
    *(uint64_t*)0x7fff001fec98 = v16654;

    // 0x140d92cc3: mov dword ptr [rbp - 0x54], eax
    *(uint8_t*)0x7fff001feddf = 0xd5;
    *(uint8_t*)0x7fff001fedde = 0xa0;
    *(uint8_t*)0x7fff001feddd = 0xbc;
    *(uint8_t*)0x7fff001feddc = 0x2;
    *(uint32_t*)0x7fff001feddc = 0xd5a0bc02;

    // 0x140d92cc9: mov qword ptr [rbp - 0x220], r10
    *(uint8_t*)0x7fff001fec17 = 0xf;
    *(uint8_t*)0x7fff001fec16 = 0xa0;
    *(uint8_t*)0x7fff001fec15 = 0x41;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0xbb;
    *(uint8_t*)0x7fff001fec12 = 0xa0;
    *(uint8_t*)0x7fff001fec11 = 0x50;
    *(uint64_t*)0x7fff001fec10 = v16696;

    // 0x140d92cec: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x609d0f037c51d2e7;

    // 0x140d92d2e: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x3d4466f01942f788;

    // 0x140d92d72: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x3f2299ba1667181c;

    // 0x140d92daa: mov qword ptr [rbp - 0x218], r10
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v16955;

    // 0x140d92df5: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xc3a0a6fe51cd0db6;

    // 0x140d92e3a: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x35d2f42fdfc06d11;

    // 0x140d92e41: mov byte ptr [rbp - 0x12c], r10b
    *(uint8_t*)0x7fff001fed04 = 0x1;

    // 0x140d92e86: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xe3c4be7f6324d758;

    // 0x140d92e8c: mov byte ptr [rbp - 0x124], bl
    *(uint8_t*)0x7fff001fed0c = 0x1;

    // 0x140d92ec5: mov qword ptr [rbp - 0x190], r8
    *(uint8_t*)0x7fff001feca7 = 0x38;
    *(uint8_t*)0x7fff001feca6 = 0x61;
    *(uint8_t*)0x7fff001feca5 = 0xbe;
    *(uint8_t*)0x7fff001feca4 = 0xcd;
    *(uint8_t*)0x7fff001feca3 = 0x8b;
    *(uint8_t*)0x7fff001feca2 = 0xce;
    *(uint8_t*)0x7fff001feca1 = 0x4d;
    *(uint64_t*)0x7fff001feca0 = v17270;

    // 0x140d92ee8: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v17314;

    // 0x140d92f0b: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v17361;

    // 0x140d92f3e: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v17419;

    // 0x140d92f8e: and r10d, r8d
    *(bytes<0>*)<sym> = t773;

    // 0x140d92f9f: mov qword ptr [rbp - 0x210], r9
    *(uint8_t*)0x7fff001fec27 = t774;
    *(uint8_t*)0x7fff001fec26 = t775;
    *(uint8_t*)0x7fff001fec25 = t776;
    *(uint8_t*)0x7fff001fec24 = t777;
    *(uint8_t*)0x7fff001fec23 = t778;
    *(uint8_t*)0x7fff001fec22 = t779;
    *(uint8_t*)0x7fff001fec21 = t780;
    *(uint64_t*)0x7fff001fec20 = v17530;

    // 0x140d92fef: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = t781;
    *(uint8_t*)0x7fff001fed56 = t782;
    *(uint8_t*)0x7fff001fed55 = t783;
    *(uint8_t*)0x7fff001fed54 = t784;
    *(uint8_t*)0x7fff001fed53 = t785;
    *(uint8_t*)0x7fff001fed52 = t786;
    *(uint8_t*)0x7fff001fed51 = t787;
    *(uint64_t*)0x7fff001fed50 = v17512;

    // 0x140d93051: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t788;
    *(uint8_t*)0x7fff001fedfe = t789;
    *(uint8_t*)0x7fff001fedfd = t790;
    *(uint8_t*)0x7fff001fedfc = t791;
    *(uint8_t*)0x7fff001fedfb = t792;
    *(uint8_t*)0x7fff001fedfa = t793;
    *(uint8_t*)0x7fff001fedf9 = t794;
    *(uint64_t*)0x7fff001fedf8 = v17745;

    // 0x140d93073: mov qword ptr [rbp - 0x188], r14
    *(uint8_t*)0x7fff001fecaf = t795;
    *(uint8_t*)0x7fff001fecae = t796;
    *(uint8_t*)0x7fff001fecad = t797;
    *(uint8_t*)0x7fff001fecac = t798;
    *(uint8_t*)0x7fff001fecab = t785;
    *(uint8_t*)0x7fff001fecaa = t786;
    *(uint8_t*)0x7fff001feca9 = t787;
    *(uint64_t*)0x7fff001feca8 = v17792;

    // 0x140d930cc: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d930d4: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d9310c: test r8d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d9311a: cmp ebx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93128: test edx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93134: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93187: mov qword ptr [rbp - 0x240], rcx
    *(uint8_t*)0x7fff001febf7 = t799;
    *(uint8_t*)0x7fff001febf6 = t800;
    *(uint8_t*)0x7fff001febf5 = t801;
    *(uint8_t*)0x7fff001febf4 = t802;
    *(uint8_t*)0x7fff001febf3 = t803;
    *(uint8_t*)0x7fff001febf2 = t804;
    *(uint8_t*)0x7fff001febf1 = t805;
    *(uint64_t*)0x7fff001febf0 = v18210;

    // 0x140d931d0: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v18294;

    // 0x140d93211: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v18383;

    // 0x140d93226: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v18426;

    // 0x140d93242: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v18479;

    // 0x140d9325f: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v18543;

    // 0x140d932a1: and eax, 0xbbde26
    *(bytes<0>*)<sym> = t806;

    // 0x140d932a6: add eax, eax
    *(bytes<0>*)<sym> = t807;

    // 0x140d932ae: add edx, 0x10bbde26
    *(bytes<0>*)<sym> = t808;

    // 0x140d932b6: sub edx, eax
    *(bytes<0>*)<sym> = t809;

    // 0x140d932ce: and dword ptr [rbp - 0x50], eax
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x140d932d5: mov dword ptr [rbp - 0x130], ebx
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint32_t*)0x7fff001fed00 = 0x0;

    // 0x140d932e3: mov dword ptr [rbp - 0x68], ebx
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x140d932e8: and ebx, eax
    *(bytes<0>*)<sym> = t810;

    // 0x140d932ea: mov dword ptr [rbp - 0x1e0], ebx
    *(uint8_t*)0x7fff001fec53 = t811;
    *(uint8_t*)0x7fff001fec52 = t812;
    *(uint8_t*)0x7fff001fec51 = t813;
    *(uint32_t*)0x7fff001fec50 = v18802;

    // 0x140d932f6: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v18819;

    // 0x140d932fa: and dword ptr [rbp - 0xd0], eax
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x140d93306: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint64_t*)0x7fff001fee18 = v18851;

    // 0x140d93315: and dword ptr [rbp - 0xc8], eax
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x140d93321: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v18899;

    // 0x140d93325: and dword ptr [rbp - 0xd8], eax
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x140d93331: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v18931;

    // 0x140d93345: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint64_t*)0x7fff001fee28 = v18965;

    // 0x140d9334c: and ecx, eax
    *(bytes<0>*)<sym> = t810;

    // 0x140d9334e: mov dword ptr [rbp - 0x140], ecx
    *(uint8_t*)0x7fff001fecf3 = t814;
    *(uint8_t*)0x7fff001fecf2 = t815;
    *(uint8_t*)0x7fff001fecf1 = t816;
    *(uint32_t*)0x7fff001fecf0 = v18985;

    // 0x140d93361: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v19014;

    // 0x140d93368: and r9d, eax
    *(bytes<0>*)<sym> = t810;

    // 0x140d9336b: mov qword ptr [rbp - 0x168], r9
    *(uint8_t*)0x7fff001feccf = t817;
    *(uint8_t*)0x7fff001fecce = t818;
    *(uint8_t*)0x7fff001feccd = t819;
    *(uint8_t*)0x7fff001feccc = t820;
    *(uint8_t*)0x7fff001feccb = t821;
    *(uint8_t*)0x7fff001fecca = t822;
    *(uint8_t*)0x7fff001fecc9 = t823;
    *(uint64_t*)0x7fff001fecc8 = v19033;

    // 0x140d93372: and esi, eax
    *(bytes<0>*)<sym> = t824;

    // 0x140d93374: mov dword ptr [rbp - 0xc0], esi
    *(uint8_t*)0x7fff001fed73 = t825;
    *(uint8_t*)0x7fff001fed72 = t826;
    *(uint8_t*)0x7fff001fed71 = t827;
    *(uint32_t*)0x7fff001fed70 = v19051;

    // 0x140d9337a: and edx, eax
    *(bytes<0>*)<sym> = t828;

    // 0x140d9337c: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t829;
    *(uint8_t*)0x7fff001fedee = t830;
    *(uint8_t*)0x7fff001feded = t831;
    *(uint8_t*)0x7fff001fedec = t832;
    *(uint8_t*)0x7fff001fedeb = t833;
    *(uint8_t*)0x7fff001fedea = t834;
    *(uint8_t*)0x7fff001fede9 = t835;
    *(uint64_t*)0x7fff001fede8 = v19067;

    // 0x140d93389: mov qword ptr [rbp - 0x1f8], rsi
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v19089;

    // 0x140d93399: mov qword ptr [rbp - 0x1f0], rax
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v19109;

    // 0x140d933af: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v19133;

    // 0x140d933b8: mov qword ptr [rbp - 0x200], rdx
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v19155;

    // 0x140d933cc: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v19175;

    // 0x140d933dd: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v19197;

    // 0x140d933e8: cmp r14d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d933f6: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v19241;

    // 0x140d93409: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint64_t*)0x7fff001fed88 = v19259;

    // 0x140d9341c: mov qword ptr [rbp - 0x150], rcx
    *(uint64_t*)0x7fff001fece0 = v19293;

    // 0x140d9342b: shr ecx, 0x1d
    *(bytes<0>*)<sym> = t836;

    // 0x140d9342e: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = t837;
    *(uint8_t*)0x7fff001fec86 = t838;
    *(uint8_t*)0x7fff001fec85 = t839;
    *(uint8_t*)0x7fff001fec84 = t840;
    *(uint8_t*)0x7fff001fec83 = t841;
    *(uint8_t*)0x7fff001fec82 = t842;
    *(uint8_t*)0x7fff001fec81 = t843;
    *(uint64_t*)0x7fff001fec80 = v19325;

    // 0x140d93441: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93446: mov dword ptr [rbp - 0x1a8], ecx
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint32_t*)0x7fff001fec88 = 0x0;

    // 0x140d9344e: cmp edx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d9345a: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v19388;

    // 0x140d9346a: cmp dword ptr [rbp - 0x68], r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93471: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v19420;

    // 0x140d9347b: cmp r10d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93481: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v19450;

    // 0x140d93494: mov qword ptr [rbp - 0x170], rdi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v19479;

    // 0x140d934a6: mov qword ptr [rbp - 0x1e8], rdi
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v19504;

    // 0x140d934af: mov dword ptr [rbp - 0x11c], ecx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint32_t*)0x7fff001fed14 = 0x0;

    // 0x140d934c5: mov dword ptr [rbp - 0x178], ecx
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint32_t*)0x7fff001fecb8 = 0x0;

    // 0x140d934d6: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v19568;

    // 0x140d934e5: cmp dword ptr [rbp - 0x90], esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d934ee: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v19603;

    // 0x140d934f8: cmp r11d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93534: mov qword ptr [rbp - 0x1d8], r9
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint64_t*)0x7fff001fec58 = v19534;

    // 0x140d9353e: mov qword ptr [rbp - 0x290], r15
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v19707;

    // 0x140d93545: mov dword ptr [rbp - 0x18], ebx
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x140d93559: mov dword ptr [rbp - 0x264], ecx
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint32_t*)0x7fff001febcc = 0x0;

    // 0x140d93564: mov dword ptr [rbp - 0x118], ecx
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint32_t*)0x7fff001fed18 = 0x0;

    // 0x140d93577: cmp r15d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d9357d: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v19795;

    // 0x140d93586: cmp r15d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d9358c: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v19823;

    // 0x140d935d0: mov qword ptr [rbp - 0x1d0], r12
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v19742;

    // 0x140d935db: mov dword ptr [rbp - 0xa8], ebx
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x140d935e1: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v19635;

    // 0x140d935e8: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v19943;

    // 0x140d935ff: mov dword ptr [rbp - 0x260], ecx
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint8_t*)0x7fff001febd0 = 0x0;
    *(uint32_t*)0x7fff001febd0 = 0x0;

    // 0x140d9360a: mov dword ptr [rbp - 0x268], ecx
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint8_t*)0x7fff001febc8 = 0x0;
    *(uint32_t*)0x7fff001febc8 = 0x0;

    // 0x140d93618: cmp dword ptr [rbp - 0x114], ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93621: mov dword ptr [rbp - 0x40], ecx
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x140d93626: cmp dword ptr [rbp - 8], r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d9362d: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v20046;

    // 0x140d9363b: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v20061;

    // 0x140d9364c: mov qword ptr [rbp - 0x1c8], rdx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint64_t*)0x7fff001fec68 = v20088;

    // 0x140d9367c: mov dword ptr [rbp - 0x25c], edx
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint32_t*)0x7fff001febd4 = 0x0;

    // 0x140d93689: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v19971;

    // 0x140d93694: mov dword ptr [rbp - 0x114], edx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint32_t*)0x7fff001fed1c = 0x0;

    // 0x140d936a2: mov dword ptr [rbp - 0x110], eax
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint32_t*)0x7fff001fed20 = 0x0;

    // 0x140d936b5: cmp ecx, dword ptr [rbp - 0x140]
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d936be: mov dword ptr [rbp - 0xb0], eax
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x140d936c6: cmp dword ptr [rbp - 0x138], ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d936cf: mov dword ptr [rbp - 0x20], eax
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x140d9370f: mov qword ptr [rbp - 0x1c0], r15
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v20248;

    // 0x140d9371e: mov dword ptr [rbp - 8], ebx
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x140d9372e: mov qword ptr [rbp - 0x1e0], r15
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v20419;

    // 0x140d93764: mov dword ptr [rbp - 0x1d8], r8d
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint32_t*)0x7fff001fec58 = 0x0;

    // 0x140d93770: mov dword ptr [rbp - 0x88], esi
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x140d937c4: and r8d, r13d
    *(bytes<0>*)<sym> = t844;

    // 0x140d937c7: mov dword ptr [rbp - 0x10c], r8d
    *(uint8_t*)0x7fff001fed27 = t845;
    *(uint8_t*)0x7fff001fed26 = t846;
    *(uint8_t*)0x7fff001fed25 = t847;
    *(uint8_t*)0x7fff001fed24 = t848;
    *(uint32_t*)0x7fff001fed24 = v20658;

    // 0x140d937d8: cmp r14d, dword ptr [rbp - 0x140]
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d937e3: mov dword ptr [rbp - 0x140], r8d
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint32_t*)0x7fff001fecf0 = 0x0;

    // 0x140d93817: shr r11d, 0x1c
    *(bytes<0>*)<sym> = t849;

    // 0x140d93827: mov dword ptr [rbp - 0x30], edi
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x140d93844: mov dword ptr [rbp - 0x1c0], esi
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint32_t*)0x7fff001fec70 = 0x0;

    // 0x140d9384e: mov dword ptr [rbp - 0x1d0], esi
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint32_t*)0x7fff001fec60 = 0x0;

    // 0x140d93858: and edx, ebx
    *(bytes<0>*)<sym> = t844;

    // 0x140d9385a: mov dword ptr [rbp - 0x90], edx
    *(uint8_t*)0x7fff001feda3 = t850;
    *(uint8_t*)0x7fff001feda2 = t851;
    *(uint8_t*)0x7fff001feda1 = t852;
    *(uint32_t*)0x7fff001feda0 = v20891;

    // 0x140d9386a: cmp r14d, r11d
    *(bytes<0>*)<sym> = t853;

    // 0x140d93870: adc r13d, 2
    *(bytes<0>*)<sym> = t854;

    // 0x140d93874: shr r11d, 0x1c
    *(bytes<0>*)<sym> = t855;

    // 0x140d93878: lea eax, [r11 + rax*2]
    *(bytes<0>*)<sym> = t856;

    // 0x140d9387c: and eax, 5
    *(bytes<0>*)<sym> = t857;

    // 0x140d93881: mov dword ptr [rbp - 0x168], eax
    *(uint8_t*)0x7fff001feccb = t858;
    *(uint8_t*)0x7fff001fecca = t859;
    *(uint8_t*)0x7fff001fecc9 = t860;
    *(uint32_t*)0x7fff001fecc8 = v20940;

    // 0x140d9388d: cmp eax, r14d
    *(bytes<0>*)<sym> = t861;

    // 0x140d93896: sub r13d, ebx
    *(bytes<0>*)<sym> = t862;

    // 0x140d93899: sub r13d, esi
    *(bytes<0>*)<sym> = t863;

    // 0x140d938a6: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t864;
    *(uint8_t*)0x7fff001fedee = t865;
    *(uint8_t*)0x7fff001feded = t866;
    *(uint8_t*)0x7fff001fedec = t867;
    *(uint8_t*)0x7fff001fedeb = t868;
    *(uint8_t*)0x7fff001fedea = t869;
    *(uint8_t*)0x7fff001fede9 = t870;
    *(uint64_t*)0x7fff001fede8 = v21005;

    // 0x140d938af: and edx, eax
    *(bytes<0>*)<sym> = t871;

    // 0x140d938b1: mov dword ptr [rbp - 0xc0], edx
    *(uint8_t*)0x7fff001fed73 = t872;
    *(uint8_t*)0x7fff001fed72 = t873;
    *(uint8_t*)0x7fff001fed71 = t874;
    *(uint32_t*)0x7fff001fed70 = v21025;

    // 0x140d938b7: and esi, eax
    *(bytes<0>*)<sym> = t875;

    // 0x140d938b9: mov dword ptr [rbp - 0x1c8], esi
    *(uint8_t*)0x7fff001fec6b = t876;
    *(uint8_t*)0x7fff001fec6a = t877;
    *(uint8_t*)0x7fff001fec69 = t878;
    *(uint32_t*)0x7fff001fec68 = v21040;

    // 0x140d938c6: cmp dword ptr [rbp - 0x1f0], r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d938e6: mov dword ptr [rbp - 0x98], edx
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x140d938f2: cmp dword ptr [rbp - 0x178], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93916: cmp dword ptr [rbp - 0x1e8], r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93920: cmp dword ptr [rbp - 0x11c], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93938: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v21171;

    // 0x140d9393f: cmp dword ptr [rbp - 0x118], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d9395d: mov qword ptr [r14 + r13], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x22;
    *(uint8_t*)0x7fff001ff009 = 0x72;
    *(uint64_t*)0x7fff001ff008 = v21203;

    // 0x140d93961: cmp dword ptr [rbp - 0x18], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93978: cmp dword ptr [rbp - 0x200], esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d9398f: test edi, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d9399f: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v21282;

    // 0x140d939a9: cmp dword ptr [rbp - 0x180], edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d939c0: test r8d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d939d1: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v21340;

    // 0x140d939d5: cmp dword ptr [rbp - 0x268], esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d939de: cmp dword ptr [rbp - 0xa8], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d939f3: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v21387;

    // 0x140d93a11: cmp r8d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93a1b: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93a22: cmp dword ptr [rbp - 0x114], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93a40: cmp dword ptr [rbp - 0xd0], eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93a58: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93a68: cmp dword ptr [rbp - 0x88], r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93a7d: lea esi, [r8 + rsi + 0x50ba0000]
    *(bytes<0>*)<sym> = t879;

    // 0x140d93a9a: mov dword ptr [r15 + r14], esi
    *(uint8_t*)0x7fff001fed2b = t880;
    *(uint8_t*)0x7fff001fed2a = t881;
    *(uint8_t*)0x7fff001fed29 = t882;
    *(uint32_t*)0x7fff001fed28 = v21540;

    // 0x140d93a9e: cmp dword ptr [rbp - 8], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93ab7: cmp dword ptr [rbp - 0x1b0], r8d
    *(bytes<0>*)<sym> = t883;

    // 0x140d93acc: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93adb: cmp dword ptr [rbp - 0x1d0], eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93ae4: cmp dword ptr [rbp - 0x30], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93afc: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93b17: mov dword ptr [rsi + r8], r10d
    *(uint8_t*)0x7fff001fed2b = 0xd5;
    *(uint8_t*)0x7fff001fed2a = 0xa0;
    *(uint8_t*)0x7fff001fed29 = 0xbc;
    *(uint32_t*)0x7fff001fed28 = 0xd5a0bc02;

    // 0x140d93b22: add dword ptr [rbp - 0x138], r8d
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint32_t*)0x7fff001fecf8 = 0x0;

    // 0x140d93b33: add dword ptr [rbp - 0x168], ebx
    *(uint8_t*)0x7fff001feccb = t884;
    *(uint8_t*)0x7fff001fecca = t885;
    *(uint8_t*)0x7fff001fecc9 = t886;
    *(uint32_t*)0x7fff001fecc8 = t887;

    // 0x140d93b45: cmp dword ptr [rbp - 0x1c8], r10d
    *(bytes<0>*)<sym> = t888;

    // 0x140d93b80: cmp r10d, eax
    *(bytes<0>*)<sym> = t889;

    // 0x140d93b89: movzx eax, sil
    *(bytes<0>*)<sym> = t890;
    *(bytes<0>*)<sym> = t891;

    // 0x140d93d71: cmp dword ptr [rbp - 0x130], edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93da3: cmp r10d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93dac: cmp r8d, r10d
    *(bytes<0>*)<sym> = 0x3556d07;

    // 0x140d93dbc: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93dd0: cmp r14d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93dd7: test r13d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93de4: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93df8: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93dff: cmp r10d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93e0d: mov qword ptr [r12], r8
    *(uint8_t*)0x7fff001fee47 = t892;
    *(uint8_t*)0x7fff001fee46 = t893;
    *(uint8_t*)0x7fff001fee45 = t894;
    *(uint8_t*)0x7fff001fee44 = t895;
    *(uint8_t*)0x7fff001fee43 = t896;
    *(uint8_t*)0x7fff001fee42 = t897;
    *(uint8_t*)0x7fff001fee41 = t898;
    *(uint64_t*)0x7fff001fee40 = v22676;

    // 0x140d93e18: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t899;
    *(uint8_t*)0x7fff001fee4e = t900;
    *(uint8_t*)0x7fff001fee4d = t901;
    *(uint8_t*)0x7fff001fee4c = t902;
    *(uint8_t*)0x7fff001fee4b = t903;
    *(uint8_t*)0x7fff001fee4a = t904;
    *(uint8_t*)0x7fff001fee49 = t905;
    *(uint64_t*)0x7fff001fee48 = v22689;

    // 0x140d93e1d: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t906;
    *(uint8_t*)0x7fff001fee76 = t907;
    *(uint8_t*)0x7fff001fee75 = t908;
    *(uint8_t*)0x7fff001fee74 = t909;
    *(uint8_t*)0x7fff001fee73 = t910;
    *(uint8_t*)0x7fff001fee72 = t911;
    *(uint8_t*)0x7fff001fee71 = t912;
    *(uint64_t*)0x7fff001fee70 = v22191;

    // 0x140d93e29: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t913;
    *(uint8_t*)0x7fff001fef2e = t914;
    *(uint8_t*)0x7fff001fef2d = t915;
    *(uint8_t*)0x7fff001fef2c = t916;
    *(uint8_t*)0x7fff001fef2b = t917;
    *(uint8_t*)0x7fff001fef2a = t918;
    *(uint8_t*)0x7fff001fef29 = t919;
    *(uint64_t*)0x7fff001fef28 = v22713;

    // 0x140d93e31: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t920;
    *(uint8_t*)0x7fff001fef36 = t921;
    *(uint8_t*)0x7fff001fef35 = t922;
    *(uint8_t*)0x7fff001fef34 = t923;
    *(uint8_t*)0x7fff001fef33 = t924;
    *(uint8_t*)0x7fff001fef32 = t925;
    *(uint8_t*)0x7fff001fef31 = t926;
    *(uint64_t*)0x7fff001fef30 = v22343;

    // 0x140d93ed7: mov qword ptr [r12 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v22908;

    // 0x140d93f13: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v22970;

    // 0x140d93f80: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t927;
    *(uint8_t*)0x7fff001fefb6 = t928;
    *(uint8_t*)0x7fff001fefb5 = t929;
    *(uint8_t*)0x7fff001fefb4 = t930;
    *(uint8_t*)0x7fff001fefb3 = t931;
    *(uint8_t*)0x7fff001fefb2 = t932;
    *(uint8_t*)0x7fff001fefb1 = t933;
    *(uint64_t*)0x7fff001fefb0 = v23092;

    // 0x140d93fe4: imul edi, r11d
    *(bytes<0>*)<sym> = t934;

    // 0x140d93fe8: add edi, esi
    *(bytes<0>*)<sym> = t935;

    // 0x140d93fea: mov dword ptr [r12 + 0x198], edi
    *(uint8_t*)0x7fff001fefdb = t936;
    *(uint8_t*)0x7fff001fefda = t937;
    *(uint8_t*)0x7fff001fefd9 = t938;
    *(uint32_t*)0x7fff001fefd8 = v23218;

    // 0x140d9401a: imul esi, r11d
    *(bytes<0>*)<sym> = t939;

    // 0x140d9401e: add esi, edx
    *(bytes<0>*)<sym> = t940;

    // 0x140d94020: mov dword ptr [r12 + 0x19c], esi
    *(uint8_t*)0x7fff001fefdf = t941;
    *(uint8_t*)0x7fff001fefde = t942;
    *(uint8_t*)0x7fff001fefdd = t943;
    *(uint8_t*)0x7fff001fefdc = t944;
    *(uint32_t*)0x7fff001fefdc = v23302;

    // 0x140d94042: imul esi, r11d
    *(bytes<0>*)<sym> = t945;

    // 0x140d94046: add esi, edx
    *(bytes<0>*)<sym> = t946;

    // 0x140d94048: mov dword ptr [r12 + 0x1a0], esi
    *(uint8_t*)0x7fff001fefe3 = t947;
    *(uint8_t*)0x7fff001fefe2 = t948;
    *(uint8_t*)0x7fff001fefe1 = t949;
    *(uint32_t*)0x7fff001fefe0 = v23364;

    // 0x140d9406c: imul esi, r11d
    *(bytes<0>*)<sym> = t950;

    // 0x140d94070: add esi, edx
    *(bytes<0>*)<sym> = t951;

    // 0x140d94072: mov dword ptr [r12 + 0x1a4], esi
    *(uint8_t*)0x7fff001fefe7 = t952;
    *(uint8_t*)0x7fff001fefe6 = t953;
    *(uint8_t*)0x7fff001fefe5 = t954;
    *(uint8_t*)0x7fff001fefe4 = t955;
    *(uint32_t*)0x7fff001fefe4 = v23419;

    // 0x140d9409d: mov edi, esi
    *(bytes<0>*)<sym> = t956;

    // 0x140d9409f: sub edi, r9d
    *(bytes<0>*)<sym> = t957;

    // 0x140d940a2: sub edi, edx
    *(bytes<0>*)<sym> = t958;

    // 0x140d940a4: imul edi, r11d
    *(bytes<0>*)<sym> = t959;

    // 0x140d940a8: add edi, edx
    *(bytes<0>*)<sym> = t960;

    // 0x140d940aa: add edi, r9d
    *(bytes<0>*)<sym> = t961;

    // 0x140d940ad: mov dword ptr [r12 + 0x1a8], edi
    *(uint8_t*)0x7fff001fefeb = t962;
    *(uint8_t*)0x7fff001fefea = t963;
    *(uint8_t*)0x7fff001fefe9 = t964;
    *(uint32_t*)0x7fff001fefe8 = v23509;

    // 0x140d940d7: sub esi, edx
    *(bytes<0>*)<sym> = t965;

    // 0x140d940d9: sub esi, edi
    *(bytes<0>*)<sym> = t966;

    // 0x140d940db: imul esi, r11d
    *(bytes<0>*)<sym> = t967;

    // 0x140d940df: add esi, edi
    *(bytes<0>*)<sym> = t968;

    // 0x140d940e1: add esi, edx
    *(bytes<0>*)<sym> = t969;

    // 0x140d940e3: mov dword ptr [r12 + 0x1ac], esi
    *(uint8_t*)0x7fff001fefef = t970;
    *(uint8_t*)0x7fff001fefee = t971;
    *(uint8_t*)0x7fff001fefed = t972;
    *(uint8_t*)0x7fff001fefec = t973;
    *(uint32_t*)0x7fff001fefec = v23596;

    // 0x140d94125: mov dword ptr [r12 + 0x1b0], edi
    *(uint32_t*)0x7fff001feff0 = 0x89b9b7c9;

    // 0x140d9413d: mov dword ptr [r12 + 0x1b4], eax
    *(uint32_t*)0x7fff001feff4 = 0x32454d71;

    // 0x1404258d7: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x58;
    *(uint64_t*)0x7fff001fee38 = 0x1404258dc;

    // 0x1404258e4: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x58;
    *(uint64_t*)0x7fff001feff8 = 0x1404258e8;

    // 0x140227243: push r14
    *(uint8_t*)0x7fff001feff7 = t974;
    *(uint8_t*)0x7fff001feff6 = t975;
    *(uint8_t*)0x7fff001feff5 = t976;
    *(uint8_t*)0x7fff001feff4 = t977;
    *(uint8_t*)0x7fff001feff3 = t978;
    *(uint8_t*)0x7fff001feff2 = t979;
    *(uint8_t*)0x7fff001feff1 = t980;
    *(uint64_t*)0x7fff001feff0 = v23958;

    // 0x140227245: push rsi
    *(uint8_t*)0x7fff001fefef = t981;
    *(uint8_t*)0x7fff001fefee = t982;
    *(uint8_t*)0x7fff001fefed = t983;
    *(uint8_t*)0x7fff001fefec = t984;
    *(uint8_t*)0x7fff001fefeb = t985;
    *(uint8_t*)0x7fff001fefea = t986;
    *(uint8_t*)0x7fff001fefe9 = t987;
    *(uint64_t*)0x7fff001fefe8 = v23966;

    // 0x140227246: push rdi
    *(uint8_t*)0x7fff001fefe7 = t988;
    *(uint8_t*)0x7fff001fefe6 = t989;
    *(uint8_t*)0x7fff001fefe5 = t990;
    *(uint8_t*)0x7fff001fefe4 = t991;
    *(uint8_t*)0x7fff001fefe3 = t992;
    *(uint8_t*)0x7fff001fefe2 = t993;
    *(uint8_t*)0x7fff001fefe1 = t994;
    *(uint64_t*)0x7fff001fefe0 = v23998;

    // 0x140227247: push rbx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v23996;

    // 0x140227277: cmp rdx, rsi
    *(bytes<0>*)<sym> = t995;
```
